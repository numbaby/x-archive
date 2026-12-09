# 🐦 @dair_ai

## 📅 December 09, 2026

> 5 post(s) archived.

---

### 🕐 22:47 UTC · @dair_ai

> Interesting paper combining harness optimizations and decision models to cut the cost of a production coding agent. They report that a production coding agent finished a real-world benchmark 65% faster than Claude Code on Opus, passing every test. XON measured where the savings came from. The harness controls most of the token bill. Each call&apos;s prompt grows with the previous call&apos;s output (thinking included) and by 0.39 to 0.49 tokens per character of tool output. The authors split harness levers into two kinds. Optimizations are fixed rules like cache layout and digests of tool output. Decisions come from a small model that picks tools, search results, effort level, and model. With the model and tasks held fixed, optimizations cut a twelve-turn session by 51% on Claude Opus 5.5 and 28% on Sonnet 5.5. Dropping effort from high to medium cut cost by 17% to 40%. All decisions together cost under 0.1% of a session. Paper: https://arxiv.org/abs/2612.11850 Chat with Paper: https://academy.dair.ai/papers/where-the-tokens-go-decision-models-and-harness-optimizations-in-a-production-co-2612.11850

![Interesting paper combining harness optimizations and decision models to cut the cost of a production coding agent. They report that a production coding agent finished a real-world benchmark 65% faste](../../../../assets/images/2026/12/09/2130796388065910893-1.png)

🔗 [View original post](https://x.com/dair_ai/status/2130796388065910893)

---

### 🕐 16:27 UTC · @dair_ai

> One of the findings I find particularly interesting: Our minimal 0.5M-parameter cosine head performs on par with a 27M-parameter joint-schema head, while taking half the inference time. We systematically compared five readout architectures under a controlled setup, keeping the backbone, training data, recipe and seed fixed. This raises an interesting question: how much complexity do decision models actually need in their readout architectures? Our new work with @omarsar0: https://x.com/i/article/2130671586915082240

🔗 [View original post](https://x.com/RitvikRastogi19/status/2130700933571170729)

---

### 🕐 15:57 UTC · @dair_ai

> If you see anyone shout &quot;evals are dead&quot;, be extremely careful of what you are being sold. Evals are notoriously hard for a reason. LLMs aren&apos;t great at judging complex, real-world information. That requires painful iteration and domain expertise. Human-in-the-loop is critical to ensure the quality of evals. I have been building automation loops for evals over the past couple of years, and I can assure you this is a very hard problem for agents and LLMs, unlike other types of automations. But it&apos;s not just LLM judges (evaluators) that are the problem. You also find lots of biases and issues regarding metrics, dataset composition, etc when using agents for evals. LLM agents are extremely &quot;dumb&quot; at this stuff. Issues compound as data complexity increases. Don&apos;t get me wrong. I would love more automation too. But with evals, you simply cannot afford poor judgment and failures. Evals directly affect your product and users&apos; experience. So be extremely careful about relying on automated loops claiming to generate and maintain evals on your behalf.

🔗 [View original post](https://x.com/omarsar0/status/2130693415792742404)

---

### 🕐 14:40 UTC · @dair_ai

> Introducing our new research (with a recipe) for building effective decision models. In collaboration with @RitvikRastogi19 and @omarsar0. https://x.com/i/article/2130671586915082240

🔗 [View original post](https://x.com/dair_ai/status/2130673921343230361)

---

### 🕐 14:22 UTC · @dair_ai

> Great paper from CMU. This is a great application for small language models. They train small models to orchestrate their own exploration across parallel agents. As a chain of thought gets longer, more of its compute goes to refining approaches it already tried. The authors call this exploration contraction. Multi-agent orchestration should help, since an orchestrator can pick distinct directions and send them to parallel workers. In practice, current LLMs make poor orchestrators. They solve the problem themselves, propose redundant directions, and stop early; scaling the model does not change this. LOrE trains the orchestrator in two stages: &gt; Midtraining on synthetic rollouts teaches good orchestration behavior. Multi-turn RL with an exploration bonus then improves it. &gt; Workers send back short summaries, so the orchestrator&apos;s context grows slowly. The 9B and 27B orchestrators keep improving as test-time compute passes 1M tokens on research-level math, computer science, and science benchmarks, including FrontierScience Olympiad and HLE-Diamond. Orchestration is a skill a model has to be trained for. A bigger base model doesn&apos;t provide this capability out of the box. Paper: https://arxiv.org/abs/2612.13552 Chat with Paper: https://academy.dair.ai/papers/training-language-models-to-orchestrate-their-own-exploration-2612.13552

![Great paper from CMU. This is a great application for small language models. They train small models to orchestrate their own exploration across parallel agents. As a chain of thought gets longer, mor](../../../../assets/images/2026/12/09/2130669300935790985-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2130669300935790985)

---
