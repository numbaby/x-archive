# 🐦 @rasbt

## 📅 December 12, 2026

> 2 post(s) archived.

---

### 🕐 15:41 UTC · @rasbt

> I was curious how much latency the extra passes add, so I just tested this on my DGX Spark with vLLM. With a 4,096-token prompt, I got the following decoding speeds. 1 pass: 68.0 tokens/s 2 passes: 48.6 tokens/s 3 passes: 37.8 tokens/s Note that the default is 3 passes. Even with the additional latency, the model still feels snappy enough to use locally at those 37.8 tokens/s.

🔗 [View original post](https://x.com/rasbt/status/2131776486914814394)

---

### 🕐 00:28 UTC · @rasbt

> Nice! Base model releases are rarer than we want them to be. (PS: This one happens to be a looped transformer). From the model card: - 24 layers; the middle 12 run 3 times with shared weights (48 layer applications per token) - Mixture-of-Experts (MoE), 8 of 128 experts per token - hybrid local/global attention - 26.4B total, 5.4B active (3.4B with a single pass; each extra loop adds ~1.0B) - ~20GB checkpoint in NVFP4/MXFP8, runs on a single DGX Spark Since it&apos;s the checkpoint before SFT and RL, it&apos;s maybe a nice testbed for research interested in looking at how much of the looping benefit is already there after pre-training vs. what post-training adds. Below the architecture drawing I posted a few weeks ago (the base model shares the same design). We’re releasing Inkling 2 Mini Base to enable open research into how model character and alignment are shaped by training. Available on Tinker and @huggingface. https://thinkingmachines.ai/news/inkling-2-mini-base/

![Nice! Base model releases are rarer than we want them to be. (PS: This one happens to be a looped transformer). From the model card: - 24 layers; the middle 12 run 3 times with shared weights (48 laye](../../../../assets/images/2026/12/12/2131546655342362767-1.jpg)

🔗 [View original post](https://x.com/rasbt/status/2131546655342362767)

---
