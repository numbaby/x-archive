# 🐦 @dair_ai

## 📅 December 28, 2026

> 2 post(s) archived.

---

### 🕐 16:15 UTC · @dair_ai

> Brilliant practical paper from AWS on what verifiers should tell writing agents. When a verifier catches a wrong number in an agent&apos;s draft, what should it send back? A flag saying the number is wrong, or the correct number itself? This work tested this on twelve emissions reports. They kept each draft and its sources fixed and changed only the feedback a Qwen writing agent received. One version got a flag with repair advice. Another got the correct value, computed by a reusable calculation program. A third got the value plus a short diagnosis of the mistake. Flags with repair advice fixed 0 of 35 errors. The correct value alone fixed 33. Value plus diagnosis fixed all 35. Calculation programs written for one report also worked on others. Across eight new country pairs, the writer reported all six requested values correctly in 94 of 96 revisions. Turning the feedback into general writing instructions did not consistently improve later tasks. The gain came from keeping the calculation available while the writer revised. Paper: https://arxiv.org/abs/2612.40515 Chat with Paper: https://academy.dair.ai/papers/from-flags-to-fixes-what-should-verifiers-tell-llm-writing-agents-2612.40515

![Brilliant practical paper from AWS on what verifiers should tell writing agents. When a verifier catches a wrong number in an agent&apos;s draft, what should it send back? A flag saying the number is ](../../../../assets/images/2026/12/28/2137583110653169903-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2137583110653169903)

---

### 🕐 15:51 UTC · @dair_ai

> Great paper on evolving harnesses for general agents. The framework has three stages: - Evolve: Five modules (prompt, plan, tool, memory, and compaction) are revised per task in a bounded cycle of generate, analyze, and evolve. - Scale: More than 1,000 open-source MCP services become over 10,000 verifiable tasks. - Internalize: Passing traces from the evolved harnesses train one general agent with SFT. Harness evolution raises the share of training tasks solved from 52.4% to 79.5%. Static retries with four attempts reach 47.8%. Median turns drop from 40 to 24. On DeepSeek-V4.1-Flash, adding evolution to a ReAct agent improves AutomationBench by 6.33 points and MCPMark Verified by 5.51. Fine-tuned on the evolved traces, Qwen3.6-27B scores 62.92 on SkillsBench. The same model trained on static pass@4 traces scores 49.26. If you generate agent training data, an evolved harness solves hard tasks that plain retries miss, and those traces make better SFT data. Paper: https://arxiv.org/abs/2612.41368 Chat with Paper: https://academy.dair.ai/papers/rsi-galaxy-evolve-scale-and-internalize-harness-for-general-agents-2612.41368

![Great paper on evolving harnesses for general agents. The framework has three stages: - Evolve: Five modules (prompt, plan, tool, memory, and compaction) are revised per task in a bounded cycle of gen](../../../../assets/images/2026/12/28/2137577068804379119-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2137577068804379119)

---
