# 🐦 @omarsar0

## 📅 December 03, 2026

> 9 post(s) archived.

---

### 🕐 21:48 UTC · @omarsar0

> Exciting announcement from @ElevenLabs. In my experience with voice agents, three big issues stand out: trust, memory, and cost. @mati gave this great talk on how they are addressing these problems. Another exciting detail is the engine that routes simple requests to cheap models and complex ones, like refunds, to frontier models. To make AI useful, it needs to interact with people the way we interact with each other. At ElevenLabs Summit NYC, @Mati explained what’s required: agents that communicate naturally, understand context, and collaborate seamlessly with people. Watch the full keynote.

🔗 [View original post](https://x.com/omarsar0/status/2128607206891241945)

---

### 🕐 21:12 UTC · @omarsar0

> Try it here: https://github.com/KylonAI/self-driving-growth

![Try it here: https://github.com/KylonAI/self-driving-growth](../../../../assets/images/2026/12/03/2128598306456474068-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2128598306456474068)

---

### 🕐 19:03 UTC · @omarsar0

> To add to this, I think both compression and compaction will be extremely hard to fully eliminate. And I don&apos;t think we need to get rid of them. There will be problems where these capabilities are useful. They look like limitations because they are core to the experience we get with agents today. If we develop better architectures, I argue these capabilities might still be useful downstream—perhaps as tools for retrieval or otherwise.

🔗 [View original post](https://x.com/omarsar0/status/2128565904220774688)

---

### 🕐 18:59 UTC · @omarsar0

> Recommended read. But I&apos;m not sure I would go so far as to call this a &quot;bitter lesson for agent memory&quot;. There is no denying that improvements in model capabilities have unlocked incredible performance in agentic search, which is why direct search over uncompressed logs works in the scoped experiment. I think this is useful in some scenarios and not applicable across industrial retrieval problems. For instance, I use this type of search and memory system for agent-to-agent communication. I have found it extremely useful to let my agent search the message logs of other related agent sessions (all backed by SQL). For other use cases—research, wikis, graphs, and structured data—compressed layers work better. When it comes to memory, the effectiveness of the system you use depends on the application and domain. There really hasn&apos;t been a generalized system that just works for all use cases. I think different types of memory systems, like domain-specific harnesses, will need to exist. Also, today&apos;s memory benchmark results aren&apos;t something I would use to determine whether one memory system is better than another. Results on FrontierMemory (instead of just testing recall, test memory quality and how it transfers to new tasks) might be interesting to see (not sure if they exist already). Public benchmarks are a useful signal, but to test the real feasibility of a memory system, you need to run your own evals with your own data. I also think latency is where many of these specialized memory systems shine, and you want that in many consumer-facing applications. As with everything in retrieval (I&apos;ve been doing this since my PhD way over a decade ago), I have learned that hybrid systems are typically the best. The essay actually proposes something along these lines (a cache and an index layered over the raw log). I wrote about the bitter lesson for agent memory. We show that an agent running SQL queries on its own event logs achieves SOTA on all major memory benchmarks, and scales with model intelligence. We also found that dreaming doesn&apos;t add meaningful gains over raw logs as models ge…

🔗 [View original post](https://x.com/omarsar0/status/2128564903094940014)

---

### 🕐 18:21 UTC · @omarsar0

> We need harder benchmarks for enterprise AI. Company knowledge is really messy. Docs go stale, teams contradict each other, and the right answer often depends on who is asking. Enterprise evals should be testing for that. Love that @codos_ai is using this as motivation to push for better benchmarks on enterprise context retrieval. Bullish on company brains. Introducing Argus: #1 company brain on the EnterpriseRAG benchmark with 99.2% accuracy over 512k files. From now on, we need new benchmarks to measure enterprise context retrieval.

🔗 [View original post](https://x.com/omarsar0/status/2128555272415420511)

---

### 🕐 17:49 UTC · @omarsar0

> Intent modeling really pushes the boundaries of AI experiences. @magicX_ai just released Intent-1, a new class of model that suggests what the user will say next while they type. It&apos;s grounded in the app&apos;s real data, so it suggests only what the app can actually do. This matters because every clarifying turn costs latency and tokens. If the request is complete before you hit enter, the agent can just act. Today we are launching the first Intent Model that unlocks the next wave of assistants: Real-time assistants Today&apos;s assistants are often *slower* at completing multi-step tasks (like commerce, travel, food). Now, add Intent-1 to make assistants faster, and save token costs!

🔗 [View original post](https://x.com/omarsar0/status/2128547067543101644)

---

### 🕐 17:41 UTC · @omarsar0

> ShellBench is nice to follow. They just added 7 more models, and the top looks super tight. GPT-6 Astra is at 62.5%, with Claude Fable 5.2 and GPT-6.1 Sol within about a point. These everyday-task tests reveal gaps in agents. Great work by @parsewaveai, @openclaw, and @kaggle. Following last week’s ShellBench release, we’ve added 7 models: now 19 across five agent harnesses and 84,600 attempts. Everyday tasks are still hard. GPT-6 Astra leads at 62.5%, Claude Fable 5.2 and GPT-6.1 Sol are within 1pt and very closely followed with Gemini&apos;s Carbon. 🧵

🔗 [View original post](https://x.com/omarsar0/status/2128545228244005236)

---

### 🕐 15:28 UTC · @omarsar0

> Great paper from NVIDIA on open multimodal retrieval models. Nemotron 3.5 Embed and Rerank come in 8B and 1B sizes. The multimodal embedder adds document-image retrieval while keeping its text embeddings unchanged, so existing text indexes still work. The 1B models come from the 8B teachers through retrieval-aware pruning and distillation. The family reports state-of-the-art results on RTEB, on ViDoRe v3 among single-vector retrievers, and on the ViDoRe v3.1 reranking evaluation. In their agentic retrieval tests, adding the reranker raised accuracy and lowered the agent&apos;s token usage. The weights allow commercial use. If your agent reads too many irrelevant chunks, add a reranker before you switch to a larger model. https://arxiv.org/abs/2612.02850 Chat with Paper: https://academy.dair.ai/papers/nemotron-3-5-embed-and-rerank-open-state-of-the-art-models-for-multimodal-and-mu-2612.02850

![Great paper from NVIDIA on open multimodal retrieval models. Nemotron 3.5 Embed and Rerank come in 8B and 1B sizes. The multimodal embedder adds document-image retrieval while keeping its text embeddi](../../../../assets/images/2026/12/03/2128511582653317476-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2128511582653317476)

---

### 🕐 14:37 UTC · @omarsar0

> Don’t outsource your understanding and thinking to agents. Especially when you are learning. I delegate a lot to my agents. Early on, I made the mistake of trying to automate everything. Now I stay hands-on when I&apos;m learning, coding, or researching. @gakkuai, an AI learning coach for kids, imagines a future where handing every decision to AI is the rational choice. Kids will grow up with that option. I hope they keep saying, &quot;Stop. I&apos;m thinking.&quot; Everyone’s racing to build AGI. What happens after we win? 《ALLOW》— a short film by https://Gakku.ai

🔗 [View original post](https://x.com/omarsar0/status/2128498746879045815)

---
