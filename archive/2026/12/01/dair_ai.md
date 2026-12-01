# 🐦 @dair_ai

## 📅 December 01, 2026

> 1 post(s) archived.

---

### 🕐 19:26 UTC · @dair_ai

> A great paper for understanding why self-improving memory systems degrade over time. Typically, in each round, the loop evaluates the system to find failed questions, edits the memory to fix them, and keeps the edits that seem to help. Researchers checked whether each of those steps works as intended. It turns out none of them fully does. First, the evaluation is unreliable. If you score the same system twice without changing anything, a different set of questions fails each time. At least half of the improvements the loop accepted were no larger than this random variation. Second, edits cause new failures. The parts of memory an edit changes are used by many questions, so fixing one question often breaks another. Edits aimed at the step with the most errors raise the score more often, but they do not break fewer questions. Third, the gains do not add up over rounds. In later rounds, the number of questions an edit fixes drops to about the level of random variation, while the questions it broke stay broken. Adding verified feedback, repair rounds, and paired acceptance to MemPro raises held-out accuracy by about 3 to 5 points with much lower run-to-run variance. https://arxiv.org/abs/2611.39847 Chat with Paper: https://academy.dair.ai/papers/where-self-evolving-memory-systems-lose-their-gains-failure-modes-of-the-evoluti-2611.39847

![A great paper for understanding why self-improving memory systems degrade over time. Typically, in each round, the loop evaluates the system to find failed questions, edits the memory to fix them, and](../../../../assets/images/2026/12/01/2127846702988370116-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2127846702988370116)

---
