# 🐦 @dair_ai

## 📅 December 13, 2026

> 2 post(s) archived.

---

### 🕐 19:42 UTC · @dair_ai

> Brilliant paper from MIT CSAIL on harness and model co-design. (bookmark it) An agent harness can only pass information to the model as text tokens. Context space is limited, so the harness has to cut. Long trajectories get summarized, subagents send back only their final answers, and retrieval returns only a few passages. Activation Contexts gives the harness a second way to pass information. Small trained sub-models turn that information into the model&apos;s internal representations and write it in directly as input embeddings, hidden-layer residuals, or KV pairs. The LLM stays frozen, and only these small sub-models are trained. The results on four workloads: - Retrieval QA matches or beats text accuracy with 9 to 19x fewer tokens. - On LongHealth, it matches the full corpus (79.5%) with 10x fewer tokens and reaches 81.5% with more training. Cartridges reach 69% at the same size. - Resuming a compacted agent trajectory keeps the full context&apos;s information and compacts 5.6x faster than text summaries. - Reading subagent trajectories as activations, an agent picks a correct run on 86.6% of mixed DeepMath problems, against about 77% for text synthesis. Harness design usually chooses which tokens to keep. Activation Contexts adds a second channel for everything that did not fit. Paper: https://arxiv.org/abs/2612.15697 Chat with Paper: https://academy.dair.ai/papers/harness-model-co-design-at-the-architectural-level-via-programmable-latent-conte-2612.15697

![Brilliant paper from MIT CSAIL on harness and model co-design. (bookmark it) An agent harness can only pass information to the model as text tokens. Context space is limited, so the harness has to cut](../../../../assets/images/2026/12/13/2132199382548394262-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2132199382548394262)

---

### 🕐 17:26 UTC · @dair_ai

> https://x.com/i/article/2132164112859770880

🔗 [View original post](https://x.com/dair_ai/status/2132165212530982962)

---
