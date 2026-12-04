# 🐦 @rasbt

## 📅 December 04, 2026

> 3 post(s) archived.

---

### 🕐 19:02 UTC · @rasbt

> Follow-up number 2: Note that most of that 12 GB the 20B n-gram table, and we could outsource it to the SSD without incurring a big token/sec penalty. I just tried that via the --lazy-mode on setting in llama.cpp.

![Follow-up number 2: Note that most of that 12 GB the 20B n-gram table, and we could outsource it to the SSD without incurring a big token/sec penalty. I just tried that via the --lazy-mode on setting ](../../../../assets/images/2026/12/04/2128927958647926911-1.jpg)

🔗 [View original post](https://x.com/rasbt/status/2128927958647926911)

---

### 🕐 16:31 UTC · @rasbt

> Another interesting follow-up tidbit: Concretely, when comparing Qwen3.8-35B-A3B (no n-gram) with Qwen4-35B-A3B, the latter uses about 12 GB more memory.

![Another interesting follow-up tidbit: Concretely, when comparing Qwen3.8-35B-A3B (no n-gram) with Qwen4-35B-A3B, the latter uses about 12 GB more memory.](../../../../assets/images/2026/12/04/2128889828884250926-1.png)

🔗 [View original post](https://x.com/rasbt/status/2128889828884250926)

---

### 🕐 15:40 UTC · @rasbt

> Good morning, Qwen4! What a week! Like Qwen3.6-35B-A3B, Qwen4 uses Gated DeltaNet in 30 of its 40 layers. In the other 10, Qwen4 moved from full gated attention to Qwen Sparse Attention (QSA). Sure, Qwen3.8-Flash-Next used this architecture design previously, but Qwen4 now brings that more experimental design to a nice, compact 35B model (down from 125B in Flash-Next). Btw the 35B may be a bit misleading as it uses a 20B n-gram table and you get about 55B for the core and embeddings. I just ran Qwen4 and the good old dense Qwen3.8-27B on my DGX Spark using llama.cpp for some comparisons (8K context, and 4-bit Q4_K_M weights): - Qwen4 generated about 55 tokens/s versus 11.5 for Qwen3.8-27B. That’s 4.8x as fast. - It processed prompts 2.5x as fast. - Peak RAM was 32.5 GB for Qwen4 and 20.2 GB for Qwen3.8-27B. Qwen4-35B-A3B has only been out a day, but it might be my next daily driver when it comes to local models on the DGX Spark.

![Good morning, Qwen4! What a week! Like Qwen3.6-35B-A3B, Qwen4 uses Gated DeltaNet in 30 of its 40 layers. In the other 10, Qwen4 moved from full gated attention to Qwen Sparse Attention (QSA). Sure, Q](../../../../assets/images/2026/12/04/2128877203689521377-1.jpg)

🔗 [View original post](https://x.com/rasbt/status/2128877203689521377)

---
