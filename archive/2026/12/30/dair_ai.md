# 🐦 @dair_ai

## 📅 December 30, 2026

> 2 post(s) archived.

---

### 🕐 19:30 UTC · @dair_ai

> Stop letting your coding harness guess what happened when a tool call is interrupted. This is a common issue you find in coding harnesses today. This work takes a closer look and tests 15 coding-agent harnesses by stopping, crashing, and timing out tool calls mid-run. The harnesses misreported the call in 144 of 226 scenarios. The usual failure is a harness that drops the started call during recovery, or reports a generic error without checking state. The command often keeps running in the background. The model reads the error, believes the call failed, and runs it again. That matters when the call deploys a service, charges a paid API or sends an email. The authors propose one rule. Keep every started call in history, and report only what the harness actually knows. Their fix keeps call records through recovery and replaces unsupported errors with a message saying the outcome is unknown and suggesting checking state. Across five harnesses and five model families, repeated actions dropped from 203 of 315 runs to 11 of 314. Paper: https://arxiv.org/abs/2612.46686 Chat with Paper: https://academy.dair.ai/papers/tell-only-what-you-know-an-empirical-study-of-how-coding-agent-harnesses-report-2612.46686

![Stop letting your coding harness guess what happened when a tool call is interrupted. This is a common issue you find in coding harnesses today. This work takes a closer look and tests 15 coding-agent](../../../../assets/images/2026/12/30/2138356970478571847-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2138356970478571847)

---

### 🕐 15:35 UTC · @dair_ai

> AWS shared how they route requests across 1,289 sub-agents in AWS Support. Their training-free router lets Claude Haiku 4.5 match Opus 4.8&apos;s routing accuracy at about 8% of Opus&apos;s cost. The pipeline has three stages. Semantic search pulls candidates, a cross-encoder reranks them, and the LLM picks from the shortlist. Everything uses off-the-shelf models with no fine-tuning. The most useful finding is how many candidate sub-agents to show the LLM. Haiku 4.5 picks most accurately from a shortlist of 100 to 200. At 1,000 shuffled candidates, its recall falls to 65%. Opus 4.8 stays mostly flat from 50 to 1,000. Sorting candidates by relevance limits the drop for the smaller model. On the public AgentSearchBench with 9,759 agents, the same approach matches a fine-tuned retriever. If you route across hundreds of sub-agents with a small model, keep the shortlist under 200 and spend your effort on retrieval recall. Paper: https://arxiv.org/abs/2612.45484 Chat with Paper: https://academy.dair.ai/papers/how-many-agents-can-an-llm-route-over-accuracy-latency-and-cost-in-a-production-2612.45484

![AWS shared how they route requests across 1,289 sub-agents in AWS Support. Their training-free router lets Claude Haiku 4.5 match Opus 4.8&apos;s routing accuracy at about 8% of Opus&apos;s cost. The ](../../../../assets/images/2026/12/30/2138297818075009290-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2138297818075009290)

---
