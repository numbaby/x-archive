# 🐦 @dair_ai

## 📅 November 30, 2026

> 3 post(s) archived.

---

### 🕐 20:31 UTC · @dair_ai

> Great paper on how test-time compute scales better with agent teams. If you are looking to understand how you can better scale with agent swarms, I think this is a great paper on the topic. It argues that test-time compute scales better with parallel agents, which, imo, is still largely underexplored. There is also a lot of debate about whether t…

🔗 [View original post](https://x.com/dair_ai/status/2127500899421655428)

---

### 🕐 18:19 UTC · @dair_ai

> Axiom just announced a Lean-verified proof of the generalized Ramanujan-Petersson Conjecture, covering every weight k ≥ 2, every level, and every character. @axiommathai’s formalization went quickly because its AI system, Axiom Prover, built on the Stacks Project and Weil conjecture libraries it had already formalized, while Lean&apos;s kernel checked every step. Really cool to see. I also like that the theorem statement is in its own small file. Anyone can run Lean&apos;s comparator and check the proof against it. Yesterday, we announced the proof of Extended Riemann Hypothesis for totally real and CM fields. Today we publish a Lean verified proof of the generalized Ramanujan-Petersson Conjecture - a new route. Predicted by Ramanujan in 1916, this is a landmark result in number theory.

🔗 [View original post](https://x.com/omarsar0/status/2127467601219719473)

---

### 🕐 14:38 UTC · @dair_ai

> Super interesting paper from Meta and colleagues on RSI. Memory is one of the hardest open problems for AI agents. Can an agent improve how it learns to manage its own memory? This work introduces MemRSI, a framework in which a memory manager and the harness that trains it improve together. Memory policies are usually trained with RL inside a harness designed in advance. As the policy improves, its failure modes change, and the fixed harness keeps organizing feedback for the old ones. MemRSI first trains a memory manager with SFT and a state-conditioned GRPO variant. Then the manager diagnoses its own failures, edits the harness that structures its interaction and feedback, and retrains. A revision is kept only if the next round of learning improves memory utility. A policy trained only on Mem-Gallery improves over its untrained manager in all seven unseen settings, by up to 11.3 points. The gains hold for 4B, 9B, and 27B managers, and with GPT and Claude as the answer models. MemRSI raises the average judge score by 8.6 points over the strongest baseline on three multimodal long-term memory benchmarks. https://arxiv.org/abs/2611.36706 Chat with Paper: https://academy.dair.ai/papers/memrsi-learning-self-improving-memory-agents-via-recursive-policy-harness-evolut-2611.36706

![Super interesting paper from Meta and colleagues on RSI. Memory is one of the hardest open problems for AI agents. Can an agent improve how it learns to manage its own memory? This work introduces Mem](../../../../assets/images/2026/11/30/2127411837423751468-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2127411837423751468)

---
