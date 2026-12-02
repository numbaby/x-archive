# 🐦 @dair_ai

## 📅 December 02, 2026

> 4 post(s) archived.

---

### 🕐 21:11 UTC · @dair_ai

> Highly recommended read. You might want to pay close attention to agent management as a scaling axis for agent teams and swarms. I have been exploring the same in my own work on collective intelligence and agent swarms. From a collaboration and organization point of view, it turns out agents might come with the same limitations as humans (e.g., finite attention); coordination can be expensive at scale; and judgments can be noisy and compound on every interaction. Great work shedding light on some interesting questions I have been exploring myself. I also think agents are an interesting abstraction to test out cheaply how to build and test new org structures that could be impactful in the agentic era in collaboration with human expertise. We found that human management science can multiply the performance of AI agents too. Example: simple changes to how agents are organized more than doubled a GPT-6.1 Sol swarm&apos;s solve rate on frontier math problems. 35% → 78%. Introducing Agent Management Science 🧵

🔗 [View original post](https://x.com/omarsar0/status/2128235639829045605)

---

### 🕐 16:51 UTC · @dair_ai

> Are we over-engineering decision heads? We ran a controlled comparison of five readout architectures, keeping the backbone, training data, recipe and seed fixed. A few interesting findings: → All five readouts achieved 81.3–82.0% in-domain accuracy. → A 0.5M-parameter cosine head matched a 27M-parameter joint-schema head, with half the inference time. → Processing multiple questions in a single prompt was 1.6× faster at inference and 2.5× faster during training. The bigger takeaway: the backbone matters more than the complexity of the decision head. Grateful to @omarsar0 for collaborating on this work! Excited to introduce our new paper on decision models. I&apos;ve been fascinated by the rapid adoption and widespread application of decision models like Jev. But we still know little about how to build them efficiently. In collaboration with @RitvikRastogi19, we compare decision mod…

🔗 [View original post](https://x.com/RitvikRastogi19/status/2128170151988338789)

---

### 🕐 15:25 UTC · @dair_ai

> Intriguing paper from Microsoft. (bookmark it) They look closely at how much an agent harness should decide on the model&apos;s behalf. With frontier models, the answer is very little. Don&apos;t underestimate the power of a minimal agent harness. Freehand gives the model a shell, its own memory, and a cost meter. The model decides everything else, including its workflow, its timeouts, and what to keep in context. With frontier models, Freehand beats each model&apos;s own harness (Codex, Claude Code, and Gemini CLI) in all 11 settings. It scores 5.1 points higher on average at 49% lower cost, and the other harnesses take 17-62% longer on the same tasks. There is no fixed prompt workflow, tool suite, or compaction threshold. Every one of those presets is a decision made before the model sees the task. With lower-tier models, the first-party harnesses win again. So the right amount of scaffolding depends on the model you run. https://arxiv.org/abs/2612.02442 Chat with Paper: https://academy.dair.ai/papers/freehand-the-bitter-lesson-comes-to-agent-harnesses-2612.02442

![Intriguing paper from Microsoft. (bookmark it) They look closely at how much an agent harness should decide on the model&apos;s behalf. With frontier models, the answer is very little. Don&apos;t unde](../../../../assets/images/2026/12/02/2128148440840544678-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2128148440840544678)

---

### 🕐 15:12 UTC · @dair_ai

> Excited to introduce our new paper on decision models. I&apos;ve been fascinated by the rapid adoption and widespread application of decision models like Jev. But we still know little about how to build them efficiently. In collaboration with @RitvikRastogi19, we compare decision model architectures and training recipes in a single controlled setup to see what works— and what doesn&apos;t. We found that the head barely matters. The backbone matters most. Decision models read a text and answer structured questions about it (yes/no checks, choices among options, graded scores) with a small readout on top of a language model. We trained five published readouts on the same backbone, the same 15 public English sources, and the same recipe. On Qwen3-0.6B, all five fall between 81.3% and 82.0% in-domain. We were impressed to see that a 0.5M-parameter cosine head matches a 27M-parameter head at half its inference time. Asking all of a text&apos;s questions in one prompt matches one prompt per question in accuracy, with 1.6x faster inference and 2.5x faster training. Moving from Qwen3-0.6B to Qwen3-4B adds 4 points in-domain and 11 points on held-out sources. Base, instruct, and thinking checkpoints of the same model tie. A 27B model built on these findings reaches 90.0% on DecideBench. Our takeaway: if you build decision models, spend your effort on the backbone and keep the head minimal. We will keep exploring decision models, so reach out if you have questions. Paper: https://arxiv.org/abs/2611.15592 Chat with Paper: https://academy.dair.ai/papers/small-heads-strong-decisions-a-controlled-study-of-typed-decision-models-2611.15592

![Excited to introduce our new paper on decision models. I&apos;ve been fascinated by the rapid adoption and widespread application of decision models like Jev. But we still know little about how to bui](../../../../assets/images/2026/12/02/2128145167756697732-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2128145167756697732)

---
