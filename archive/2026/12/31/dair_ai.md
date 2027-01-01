# 🐦 @dair_ai

## 📅 December 31, 2026

> 4 post(s) archived.

---

### 🕐 23:45 UTC · @dair_ai

> Highly recommended read. As the post notes, there is an emerging economic asymmetry in AI-powered cyber ops. We shed some light on this with CyberWarBench. https://x.com/thoughtfullab/status/2135125705616916819?M5=qzdotl4wIJlSHF59PE4&amp;s=20 Great to see Microsoft recognizing @thoughtfullab&apos;s effort here. But the work is just getting started. Strong evals are crucial for measuring and understanding the economics, and for building intelligence and infrastructure around the capabilities of models and agents to defend. The bigger challenge is how do we equip every company with security capabilities in the age of AI. MAI Cyber 2 Flash is now in MDASH. Our focus is making sure going into 27, we continuously deliver models and model systems to defenders that let them stay ahead on the cost-to-outcome frontier! https://www.microsoft.com/en-us/security/blog/2026/12/31/changing-the-economics-of-a…

![Highly recommended read. As the post notes, there is an emerging economic asymmetry in AI-powered cyber ops. We shed some light on this with CyberWarBench. https://x.com/thoughtfullab/status/213512570](../../../../assets/images/2026/12/31/2138783658731266062-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2138783658731266062)

---

### 🕐 19:00 UTC · @dair_ai

> &quot;The entire project was done by a team of 4 at the company from scratch in 60 days.&quot; Nice little gift from River AI. New 2.66T open-weight model with a 1M-token context. Incredible efficiency! We&apos;re closing out 2026 with something BIG: Meet River-1-Base: a 2.66T-parameter open-weight model (52.8B active, 1M context) that we pretrained from scratch at River AI. It beats any other open model that we&apos;ve tested. In order to achieve this with a limited budget of 2,304 NVID…

🔗 [View original post](https://x.com/omarsar0/status/2138711801235959820)

---

### 🕐 15:17 UTC · @dair_ai

> Fascinating paper from Schmidhuber&apos;s Lab on recursive self-improvement. (bookmark it) Self-improving agent systems often make many copies of an agent, let each copy change itself, and keep the best one. The problem is that different copies learn different useful things. Keeping only the winner throws away the rest. Looped-RSI fixes this. Every so often, it combines what all the copies learned into one new agent. It does this in this way: - Agents branch and modify themselves as usual - Periodically, the system reads evidence from the whole population and builds one successor - The improver is consolidated separately, scored by the quality of the descendants it produces With Qwen and Gemini models across several interactive environments, it reached up to 9.9x higher best scores than HyperAgent at similar or lower inference cost. Consolidation also recovered progress from populations where every agent scored zero, and the improvers transferred to unseen environments. Paper: https://arxiv.org/abs/2612.47265 Chat with Paper: https://academy.dair.ai/papers/looped-rsi-when-the-consolidated-whole-is-greater-than-the-sum-of-its-parts-2612.47265

![Fascinating paper from Schmidhuber&apos;s Lab on recursive self-improvement. (bookmark it) Self-improving agent systems often make many copies of an agent, let each copy change itself, and keep the be](../../../../assets/images/2026/12/31/2138655676251746344-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2138655676251746344)

---

### 🕐 15:09 UTC · @dair_ai

> NVIDIA released Dory2.0, a 4B looped language model. Super exciting to see these fast iterations on looped language models. They say running the shared block four times instead of once lifts its average score across 13 benchmarks from 43.3 to 58.6. This is on par with a model that has almost 9x the parameters. Dory2.0 can send each token through the same set of layers up to four times. More passes use more compute and give better answers. This means you can choose the number of passes when you run the model, covering both a fast, cheap setting and a slower, more accurate one. Here is the best part: The model also teaches itself. In the last training stage, each loop setting learns to match the same model running one loop deeper, so no outside teacher model is needed. This raised the average score across all settings. The cheapest setting gained the most, with one loop going from 38.5 to 43.3. At four loops, outputs are 44% shorter, which offsets part of the extra compute. Two inference tricks keep all of this practical: - Last-loop KV caching keeps attention memory at its one-loop size. - Self-speculative decoding uses the cheap loop count to draft for the expensive one and reaches up to 1.78x the throughput. Weights are available in BF16, NVFP4, and GGUF. Paper: https://arxiv.org/abs/2612.47240 Chat with Paper: https://academy.dair.ai/papers/dory2-0-4b-a-looped-language-model-that-teaches-itself-2612.47240

![NVIDIA released Dory2.0, a 4B looped language model. Super exciting to see these fast iterations on looped language models. They say running the shared block four times instead of once lifts its avera](../../../../assets/images/2026/12/31/2138653662260146354-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2138653662260146354)

---
