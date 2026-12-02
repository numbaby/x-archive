# 🐦 @swyx

## 📅 December 01, 2026

> 5 post(s) archived.

---

### 🕐 22:05 UTC · @swyx

> reasons why your app is slow Across full-stack AI/media apps (especially edge/serverless ones like this), performance issues almost always fall into **8 recurring patterns**: ### 1. Over-eager code splitting (&quot;click-time waterfalls&quot;) - **Symptom:** Tiny dialogs or tabs (`4–10 KB`) wrapped in `React.lazy` with no preloading show a spinner on click. Worse, if the chunk imports CSS, the bundler gates JS evaluation on CSS load — turning a click into a multi-step network waterfall. - **Rule of thumb:** Only lazy-load genuinely heavy routes/libraries (editors, charts, PDF/canvas engines), and preload them on hover/focus. Bundle small interactive dialogs statically. ### 2. Auth &amp; DB middleware taxing every byte - **Symptom:** Putting Worker auth (`run_worker_first`), crypto JWT verification, and a DB lookup in front of every JS chunk, image, and MP4 `206 Range` scrub chunk multiplies latency 50× on media-heavy screens. - **Rule of thumb:** Cache verified JWT claims briefly in-isolate (clamped to `exp`), cache immutable `id → storageKey` lookups in an in-isolate LRU, and push static hashed assets to immutable browser caching. ### 3. Treating immutable media as mutable - **Symptom:** Defaulting to `private, no-cache` out of security caution forces `304` revalidations on every reload, scroll, and video seek. - **Rule of thumb:** Separate *privacy* (`private`, `Vary: Cookie` — never shared-CDN cached) from *freshness* (`max-age=..., immutable` on completed outputs and `?v=&lt;rev&gt;` versioned URLs). ### 4. Startup fan-out &amp; accidental reactive polling loops - **Symptom:** Mounting a page fires 6–10 independent `useEffect` calls; active-item polling re-fetches entire list endpoints instead of just the active ID; derived hooks (like a badge count keyed on `items.length`) accidentally re-fire on every background page load. - **Rule of thumb:** Collapse initial boot into one batched `/api/bootstrap` call, poll only active IDs at higher frequency, and keep pagination state decoupled from live-delta watchers. ### 5. Background traffic starving foreground interactions - **Symptom:** Eager full-history pagination, unbounded `for` loops of `fetch()`, or `&lt;video preload=&quot;metadata&quot;&gt;` inside thumbnail strips saturate the same origin&apos;s connection pool and main thread right when the user clicks something. - **Rule of thumb:** Pause or throttle background sync while active jobs or modals are open, cap concurrency (e.g. 3–4) + batch state updates, never mount `&lt;video&gt;` for thumbnails, and use `content-visibility: auto` + `decoding=&quot;async&quot;` on long grids. ### 6. Serial I/O &amp; cold starts inside AI/inference pipelines - **Symptom:** Uploading inputs in a sequential `for` loop, awaiting DB writes on every stream progress tick, paying durable Workflow checkpoint overhead for no-op steps, and waiting until *Submit* to boot a cold browser/sandbox/model container. - **Rule of thumb:** Parallelize independent prep reads/uploads, batch DB writes, throttle non-critical progress writes, fold idempotent steps, and **pre-warm heavy infrastructure on user intent** (e.g. focusing the composer). ### 7. Re-paying multimodal/extraction costs on the hot path - **Symptom:** Reading megabytes from object storage, base64-encoding, and sending full images to a vision model on every generation instead of once. - **Rule of thumb:** Extract structured text descriptors asynchronously on upload/import (`waitUntil`), so generation-time inference runs on a fast text-only path. ### 8. Missing perceived-performance scaffolding - **Symptom:** Even a 300ms API feels slow if every reload shows a blank spinner, every toggle freezes until the server responds, images pop in with layout shift, and long AI jobs hide intermediate output until 100%. - **Rule of thumb:** - **Stale-while-revalidate caches** (`localStorage` for boot, module memory for dialogs) → 0 ms repeat opens. - **Optimistic UI** with rollback on toggles, deletes, and submits. - **Progressive output** (surface 50% previews / streamed tokens immediately). - **Known dimensions + skeletons + ±2 prefetching** in galleries, lightboxes, and swipe stacks.

🔗 [View original post](https://x.com/swyx/status/2127886875285463080)

---

### 🕐 20:45 UTC · @swyx

> anyway here&apos;s GDM on Gemini 4 posttraining https://x.com/latentspacepod/status/2127866374819332408 podcast plug! 🆕 Post-Training for Gemini 4: Neon, Hydrogen, Carbon, Decisions! @melvinjohnsonp (VP Post-Training for Gemini) and @osanseviero (DX Lead) from @GoogleDeepMind join us to explain how they locked in to make Gemini 4 the best frontier model GDM has ever produced: • Why turning up …

🔗 [View original post](https://x.com/swyx/status/2127866793515688334)

---

### 🕐 20:44 UTC · @swyx

> 🆕 Post-Training for Gemini 4: Neon, Hydrogen, Carbon, Decisions! @melvinjohnsonp (VP Post-Training for Gemini) and @osanseviero (DX Lead) from @GoogleDeepMind join us to explain how they locked in to make Gemini 4 the best frontier model GDM has ever produced: • Why turning up model effort can lower the score • How DeepMind grades multi-day tasks like a code reviewer • What feedback from 100,000+ internal Antigravity users changes • Where Carbon and Hydrogen fit, plus a look at Neon in Blender Full episode ↓ https://youtu.be/RxhG9QCs7bI with @vibhusapra! Media

🔗 [View original post](https://x.com/latentspacepod/status/2127866374819332408)

---

### 🕐 19:47 UTC · @swyx

> ok i know im kind of late to the bandwagon but holy shit gemini neon is the best performance engineer i&apos;ve ever seen. fast, knowledgeable, comprehensive. 2 prompts: - &quot;find speed issues&quot; - &quot;fix for perf and perceived perf&quot; and its basically unlimited for $200/mo lol. only gripe i have is CUA is still kinda ass compared to Codex

![ok i know im kind of late to the bandwagon but holy shit gemini neon is the best performance engineer i&apos;ve ever seen. fast, knowledgeable, comprehensive. 2 prompts: - &quot;find speed issues&quot](../../../../assets/images/2026/12/01/2127851987467444559-1.jpg)

🔗 [View original post](https://x.com/swyx/status/2127851987467444559)

---

### 🕐 04:49 UTC · @swyx

> 4 years of chatgpt. i remember exactly where i was and what i was wearing. “low key research preview” my ass today we launched ChatGPT. try talking with it here: http://chat.openai.com

🔗 [View original post](https://x.com/swyx/status/2127626224759714115)

---
