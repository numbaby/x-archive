# 🐦 @dair_ai

## 📅 December 30, 2026

> 1 post(s) archived.

---

### 🕐 15:35 UTC · @dair_ai

> AWS shared how they route requests across 1,289 sub-agents in AWS Support. Their training-free router lets Claude Haiku 4.5 match Opus 4.8&apos;s routing accuracy at about 8% of Opus&apos;s cost. The pipeline has three stages. Semantic search pulls candidates, a cross-encoder reranks them, and the LLM picks from the shortlist. Everything uses off-the-shelf models with no fine-tuning. The most useful finding is how many candidate sub-agents to show the LLM. Haiku 4.5 picks most accurately from a shortlist of 100 to 200. At 1,000 shuffled candidates, its recall falls to 65%. Opus 4.8 stays mostly flat from 50 to 1,000. Sorting candidates by relevance limits the drop for the smaller model. On the public AgentSearchBench with 9,759 agents, the same approach matches a fine-tuned retriever. If you route across hundreds of sub-agents with a small model, keep the shortlist under 200 and spend your effort on retrieval recall. Paper: https://arxiv.org/abs/2612.45484 Chat with Paper: https://academy.dair.ai/papers/how-many-agents-can-an-llm-route-over-accuracy-latency-and-cost-in-a-production-2612.45484

![AWS shared how they route requests across 1,289 sub-agents in AWS Support. Their training-free router lets Claude Haiku 4.5 match Opus 4.8&apos;s routing accuracy at about 8% of Opus&apos;s cost. The ](../../../../assets/images/2026/12/30/2138297818075009290-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2138297818075009290)

---
