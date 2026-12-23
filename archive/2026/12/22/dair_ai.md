# 🐦 @dair_ai

## 📅 December 22, 2026

> 4 post(s) archived.

---

### 🕐 21:31 UTC · @dair_ai

> Fascinating paper on continual learning. MidBrain trains a small LoRA adapter while the model serves requests. The basic idea is that the adapter learns a document that repeats in every request, such as a long set of instructions. Once it learns that document, the model can answer without including it in the prompt. Deeper dive: Each request runs with the document in context. Inside attention, the model also computes the output with the document tokens masked. The difference between the two is what the document adds. A ridge regression fits the adapter to that difference. No labels are needed here. Then it uses a fused kernel to answer the request and updates the adapter in the same forward pass. That costs about 4% more compute than plain inference on vLLM. After about 50 requests, the adapter has learned the document. From then on, the model answers using the adapter, and the document is removed from the prompt. This means each request processes fewer tokens, making serving 26.6% to 46.9% cheaper than keeping the document cached in the prompt. On three classification tasks with Mistral-7B, the adapter alone reached 81.6% accuracy. The document in context scored 81.9%. The extra compute was paid back 3 requests after the switch. The adapter uses about 80 MiB of memory. An 8K-token document takes about 1 GiB of KV cache. This is continual learning from the requests a model already answers in production. It needs no separate training pipeline. The method fits text that is sent with every request, such as system prompts and AGENTS.md files. The model could learn that text once and then answer without reprocessing it on every call. Paper: http://arxiv.org/abs/2612.26372 Blog: http://midbrain.ai/blog/online-context-distillation What if the same forward pass that answers a question could also teach the model? Introducing Online Context Distillation, our latest research at MidBrain AI. We developed a method that allows a model to internalise recurring context while answering requests, learning a LoRA ada…

![Fascinating paper on continual learning. MidBrain trains a small LoRA adapter while the model serves requests. The basic idea is that the adapter learns a document that repeats in every request, such ](../../../../assets/images/2026/12/22/2135488441454297387-1.png)

🔗 [View original post](https://x.com/omarsar0/status/2135488441454297387)

---

### 🕐 18:15 UTC · @dair_ai

> Learn to build evals, folks! The biggest leverage right now is spending time building evals and growing your intelligence stack around them. With careful integration (R&amp;D, CI/CD, monitoring), you quickly realize how central evals are to fixing issues and unlocking more AI capabilities. Evals are actually a great strategy to build your business around. It pushes you to think more deeply about your business&apos;s internal and external aspects. The other option is to keep blindly chasing frontier models, but we all know that&apos;s unsustainable. After building many evals over the past couple of months, it&apos;s clear we have had truly groundbreaking AI models (closed and open) for some time now. Public benchmarks only show a glimpse of what&apos;s possible. Building evals on your own traces is where you start to see the real value of AI models today. Start with something specific (a feature or a workflow) and grow from there. But evals aren&apos;t just for now. They will be key to unlocking and reaping the benefits of RSI when it does arrive (not too long now).

🔗 [View original post](https://x.com/omarsar0/status/2135439115772653692)

---

### 🕐 15:01 UTC · @dair_ai

> Great paper on self-evolving agent harnesses. (bookmark it) They use behavior rubrics to guide harness evolution. This helps decouple behavioral objectives from concrete harness implementations across prompts, memory, tools, and middleware. They keep the model fixed, and the harness around it improves through a four-step loop: - run the agent and collect failures - write a behavioral rubric that says what the agent should do and when - edit prompts, memory, tools, or middleware to satisfy the rubric - store the evidence, rubric, and edit in a shared memory for later rounds The rubric describes the behavior and leaves the implementation open, so one rubric can guide edits in several harness components. On SWE-bench Verified, rubric-guided harness evolution reaches 76.73% with GLM-5 and 75.80% with MiniMax-M2.5. On AppWorld, it reaches 93.52% with GPT-5. It beats prior harness-evolution and experience-based methods on both. Rubrics found on SWE-bench Verified also transferred to AppWorld. Paper: https://arxiv.org/abs/2612.33053 Chat with Paper: https://academy.dair.ai/papers/from-failures-to-evolution-behavioral-rubrics-for-self-evolving-agent-harnesses-2612.33053

![Great paper on self-evolving agent harnesses. (bookmark it) They use behavior rubrics to guide harness evolution. This helps decouple behavioral objectives from concrete harness implementations across](../../../../assets/images/2026/12/22/2135390206685831473-1.png)

🔗 [View original post](https://x.com/dair_ai/status/2135390206685831473)

---

### 🕐 14:35 UTC · @dair_ai

> NVIDIA released Skill2Env, a pipeline that turns public Agent Skills into RL environments. This is nice. Seems you can take public skills and convert them into RL environments. They show that with 150 RL steps, Qwen-3.8 27B gains 9.0 points on Terminal-Bench 2.1. Agent Skills already describe tasks people want automated, along with the workflow and often a success check. The pipeline filters 3.4k crawled Skills and builds 8k executable terminal environments across 13 domains. Each environment has programmatic tests and rubrics taken from its source Skill. On S2EBench, a hand-verified private benchmark of real agent use cases, the gain is 7.1 points. After training, the model&apos;s behavior on similar problems also matches the original Skills more closely. The corpus, the SkillHub index, and S2EBench are released. Paper: https://arxiv.org/abs/2612.31936 Chat with Paper: https://academy.dair.ai/papers/skill2env-reinforcing-agents-with-collective-skills-2612.31936

![NVIDIA released Skill2Env, a pipeline that turns public Agent Skills into RL environments. This is nice. Seems you can take public skills and convert them into RL environments. They show that with 150](../../../../assets/images/2026/12/22/2135383615899128261-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2135383615899128261)

---
