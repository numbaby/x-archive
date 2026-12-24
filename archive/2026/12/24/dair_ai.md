# 🐦 @dair_ai

## 📅 December 24, 2026

> 1 post(s) archived.

---

### 🕐 17:36 UTC · @dair_ai

> New paper from AWS on why self-evolving agents keep their bad skills. Suppose an agent saves a skill with harmful advice and only uses it on a few tasks. The judge is slightly optimistic, so the skill&apos;s measured harm stays near zero and the library keeps it. The authors call this skill lock-in. Sparse use, optimistic feedback, and changes in routing combine to keep a harmful skill&apos;s measured effect too small to trigger removal. Their fix is PAWL. It randomly withholds each skill on some of the tasks where it would be used, so every skill has a task-matched control. Removal and admission use confidence bounds that stay valid when the library is checked repeatedly. In one optimistic-feedback setting, PAWL retires 16 of 18 planted harmful skills. The success-count baseline retires 2. On coding skills from a synthesis loop, PAWL admits 15 of 18 helpful candidates and none of 18 harmful ones. Normalizing success counts by usage does not fix the baseline. If your agent writes its own skills, give it a removal policy that compares each skill against a control. Paper: https://arxiv.org/abs/2612.38463 Chat with Paper: https://academy.dair.ai/papers/skill-lock-in-silent-retirement-failures-in-self-evolving-llm-skill-libraries-2612.38463

![New paper from AWS on why self-evolving agents keep their bad skills. Suppose an agent saves a skill with harmful advice and only uses it on a few tasks. The judge is slightly optimistic, so the skill](../../../../assets/images/2026/12/24/2136153941369135542-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2136153941369135542)

---
