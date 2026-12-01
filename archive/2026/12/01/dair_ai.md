# 🐦 @dair_ai

## 📅 December 01, 2026

> 2 post(s) archived.

---

### 🕐 22:01 UTC · @dair_ai

> Super interesting paper showing that LLMs can rewrite their own weights. (bookmark it) You might have heard of weight-space programming, where a frontier model can edit the weights of a much smaller one. In this work, the LLM edits itself. They call it self-rewriting. This is promising, as I feel like this way of learning is more natural for continual learning or RSI loops. But that remains to be tested. They show that a 27B language model edited its own weights and became 6.6 points more accurate on 490 problems it had never seen. The model gets its weights, graded answers, and the ability to run itself. It finds the cause of a failure and edits the weights behind it, with no gradients and no training run. It submits an edit only when its own tests support it. Over its first eight sessions, accuracy only went up. The gain stays in the weights, so it adds no cost per answer, and the setup needs one GPU for a few hours. It also repaired a damaged copy of itself. Working only from text math problems, it found the corrupted matrix and rewrote it, lifting six image benchmarks from 7% to 70% without reading the undamaged weights. The ability depends on scale. The 2B model made no edits, and the 4B and 9B models broke themselves. The 27B model compared its hidden states on answers that finished against answers that ran out of tokens, then weakened the direction that separated them. https://arxiv.org/abs/2611.21885 Chat with Paper: https://academy.dair.ai/papers/language-models-can-rewrite-their-own-weights-2611.21885

![Super interesting paper showing that LLMs can rewrite their own weights. (bookmark it) You might have heard of weight-space programming, where a frontier model can edit the weights of a much smaller o](../../../../assets/images/2026/12/01/2127885729447706962-1.png)

🔗 [View original post](https://x.com/omarsar0/status/2127885729447706962)

---

### 🕐 19:26 UTC · @dair_ai

> A great paper for understanding why self-improving memory systems degrade over time. Typically, in each round, the loop evaluates the system to find failed questions, edits the memory to fix them, and keeps the edits that seem to help. Researchers checked whether each of those steps works as intended. It turns out none of them fully does. First, the evaluation is unreliable. If you score the same system twice without changing anything, a different set of questions fails each time. At least half of the improvements the loop accepted were no larger than this random variation. Second, edits cause new failures. The parts of memory an edit changes are used by many questions, so fixing one question often breaks another. Edits aimed at the step with the most errors raise the score more often, but they do not break fewer questions. Third, the gains do not add up over rounds. In later rounds, the number of questions an edit fixes drops to about the level of random variation, while the questions it broke stay broken. Adding verified feedback, repair rounds, and paired acceptance to MemPro raises held-out accuracy by about 3 to 5 points with much lower run-to-run variance. https://arxiv.org/abs/2611.39847 Chat with Paper: https://academy.dair.ai/papers/where-self-evolving-memory-systems-lose-their-gains-failure-modes-of-the-evoluti-2611.39847

![A great paper for understanding why self-improving memory systems degrade over time. Typically, in each round, the loop evaluates the system to find failed questions, edits the memory to fix them, and](../../../../assets/images/2026/12/01/2127846702988370116-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2127846702988370116)

---
