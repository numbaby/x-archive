# 🐦 @rasbt

## 📅 December 24, 2026

> 1 post(s) archived.

---

### 🕐 14:16 UTC · @rasbt

> Merry Christmas! There&apos;s lots to be grateful for this year. For instance, we just got 3 great open-weight LLMs in recent weeks that run super well locally. Muse, for example, even exceeds the not-so-long-ago Fable 5 on some of them (e.g., AutomationBench-AA, DeepSWE 1.1, and some others) Interestingly, they also follow 3 different attention paradigms: - Nemotron: 23 Mamba-2 + 6 global attention - Qwen4: 30 Gated DeltaNet + 10 sparse attention - Muse Glimmer: 39 sliding-window + 13 global attention Benchmark performance and real-world everyday performance are different beasts, but I can say they all work relatively well (a huge leap from last year). Hardware-wise, I ran some comparisons on llama. cpp (see below). Of course, there are tricks to make it faster (more quantization of the main model from 4 to 2 bits, quantization of the KV cache, more this and that), but overall, the takeaway is they all run well on non-crazy consumer hardware setups (here: DGX Spark in my case). Anyways, lots of progress, and lots to play with!

![Merry Christmas! There&apos;s lots to be grateful for this year. For instance, we just got 3 great open-weight LLMs in recent weeks that run super well locally. Muse, for example, even exceeds the not](../../../../assets/images/2026/12/24/2136103602318148023-1.jpg)

🔗 [View original post](https://x.com/rasbt/status/2136103602318148023)

---
