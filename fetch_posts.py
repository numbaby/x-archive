#!/usr/bin/env python3
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent

# Current date: 2026-12-27. Posts since 2026-12-27 00:00:00 UTC.
# UPDATE THIS BEFORE EACH RUN
CUTOFF = datetime(2026, 12, 27, 0, 0, 0, tzinfo=timezone.utc)

PROFILES_URL = "https://raw.githubusercontent.com/numbaby/profile_list_on_x/main/profiles.json"

def fetch_profiles():
    """Fetch active profiles from remote JSON."""
    try:
        req = urllib.request.Request(
            PROFILES_URL,
            headers={"User-Agent": "Mozilla/5.0 X-Archive/1.0"}
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        
        # Extract usernames from active profiles (strip @ prefix)
        profiles = []
        for p in data.get("profiles", []):
            if p.get("active", True):
                name = p.get("name", "")
                if name.startswith("@"):
                    name = name[1:]
                profiles.append(name)
        
        print(f"Fetched {len(profiles)} active profiles from remote", file=sys.stderr)
        return profiles
    except Exception as e:
        print(f"ERROR fetching profiles: {e}", file=sys.stderr)
        # Fallback to hardcoded list
        return [
            "elonmusk", "Fiction_1m", "_Regret_x", "Turbo_clips", "Alphafiles1",
            "theendeavorpath", "alone_boy_010", "Wise1Philosophy", "Letstalk246",
            "LimitlessLif3", "voidfeels_1", "Unlockyourlife_"
        ]

MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds, multiplied by attempt number for backoff

def fetch_feed(username):
    """Fetch Atom feed from fxtwitter with retry + fallback mirrors."""
    primary_url = f"https://fxtwitter.com/{username}/feed.atom.xml"
    fallback_urls = [
        f"https://fixupx.com/{username}/feed.atom.xml",
        f"https://vxtwitter.com/{username}/feed.atom.xml",
    ]
    urls = [primary_url] + fallback_urls

    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        for url in urls:
            try:
                req = urllib.request.Request(
                    url,
                    headers={"User-Agent": "Mozilla/5.0 X-Archive/1.0"}
                )
                with urllib.request.urlopen(req, timeout=30) as resp:
                    if attempt > 1 or url != primary_url:
                        print(f"  {username}: recovered via {url} (attempt {attempt})", file=sys.stderr)
                    return resp.read()
            except urllib.error.HTTPError as e:
                last_error = f"HTTP {e.code}"
                # 404/403 on a mirror means the endpoint doesn't exist there; don't retry mirrors
                if e.code in (404, 403) and url != primary_url:
                    continue
                break  # break mirror loop, retry primary on next attempt
            except Exception as e:
                last_error = str(e)
                continue
        if attempt < MAX_RETRIES:
            time.sleep(RETRY_DELAY * attempt)

    print(f"ERROR fetching {username}: {last_error} (retried {MAX_RETRIES}x)", file=sys.stderr)
    return None

def parse_atom_feed(xml_data, username):
    """Parse Atom feed and extract posts since cutoff."""
    if not xml_data:
        return []
    
    try:
        root = ET.fromstring(xml_data)
    except ET.ParseError as e:
        print(f"ERROR parsing XML for {username}: {e}", file=sys.stderr)
        return []
    
    # Atom namespace
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    
    posts = []
    for entry in root.findall("atom:entry", ns):
        # Get published date
        published_elem = entry.find("atom:published", ns)
        updated_elem = entry.find("atom:updated", ns)
        
        pub_str = published_elem.text if published_elem is not None else None
        if not pub_str:
            pub_str = updated_elem.text if updated_elem is not None else None
        
        if not pub_str:
            continue
        
        # Parse date
        try:
            published = datetime.fromisoformat(pub_str.replace("Z", "+00:00"))
            if published.tzinfo is None:
                published = published.replace(tzinfo=timezone.utc)
            else:
                published = published.astimezone(timezone.utc)
        except ValueError:
            continue
        
        # Filter by cutoff
        if published < CUTOFF:
            continue
        
        # Get post ID from link
        link_elem = entry.find("atom:link[@rel='alternate']", ns)
        post_url = link_elem.get("href") if link_elem is not None else ""
        
        # Extract post ID from URL
        post_id_match = re.search(r"/status/(\d+)", post_url)
        post_id = post_id_match.group(1) if post_id_match else ""
        
        # Get content
        content_elem = entry.find("atom:content", ns)
        content_html = content_elem.text if content_elem is not None else ""
        
        # Extract text from HTML (simple approach)
        content_text = re.sub(r"<[^>]+>", "", content_html)
        content_text = re.sub(r"&nbsp;", " ", content_text)
        content_text = re.sub(r"&", "&", content_text)
        content_text = re.sub(r"<", "<", content_text)
        content_text = re.sub(r">", ">", content_text)
        content_text = re.sub(r"\s+", " ", content_text).strip()
        
        # Get media URLs
        media = []
        for link in entry.findall("atom:link[@rel='enclosure']", ns):
            media_url = link.get("href")
            media_type = link.get("type", "")
            if media_url:
                m_type = "image"
                if "video" in media_type:
                    m_type = "video"
                elif "gif" in media_type:
                    m_type = "gif"
                media.append({
                    "type": m_type,
                    "source_url": media_url
                })
        
        # Build post object
        post = {
            "id": post_id,
            "platform": "x",
            "account": {
                "username": username
            },
            "published_at": published.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "content": content_text,
            "url": post_url,
            "media": media,
            "metadata": {
                "collected_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "collector": "hermes"
            }
        }
        
        posts.append(post)
    
    return posts

def main():
    # Fetch profiles from remote
    profiles = fetch_profiles()
    
    all_posts = []
    
    for username in profiles:
        print(f"Fetching {username}...", file=sys.stderr)
        xml_data = fetch_feed(username)
        posts = parse_atom_feed(xml_data, username)
        print(f"  Found {len(posts)} new posts", file=sys.stderr)
        all_posts.extend(posts)
    
    # Write to incoming directory
    incoming_dir = ROOT / "incoming"
    incoming_dir.mkdir(exist_ok=True)
    
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    output_file = incoming_dir / f"posts_{timestamp}.json"
    
    with output_file.open("w", encoding="utf-8") as f:
        json.dump(all_posts, f, ensure_ascii=False, indent=2)
    
    print(f"\nWritten {len(all_posts)} posts to {output_file}", file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())