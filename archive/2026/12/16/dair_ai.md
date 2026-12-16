# 🐦 @dair_ai

## 📅 December 16, 2026

> 2 post(s) archived.

---

### 🕐 16:01 UTC · @dair_ai

> Stop tuning agent harnesses by hand, folks! IBM Research and MIT propose AnchorOpt, which learns small controllers at specific decision points in a harness. This helps with the failures that keep coming back in production agents, like bad tool calls, stale memory writes, and weak error recovery, without patching the harness by hand each time. On BFCL with MiniMax, it raised strict test success from 42.7% to 46.7%, while a self-editing harness baseline kept the original harness. The method traces each remaining failure back to the decision that caused it, such as a tool call, a memory write, or an error recovery step. At that point, it searches for a local policy using only the signals available there. If the search stalls, it adds new signals. Accepted controllers are installed one at a time. Failures are mined again after each one, and downstream task success judges every candidate. On AppWorld with Granite 4.1-30B, a learned controller added 3.3 points of task goal completion. The controllers also combined with GEPA prompt optimization for extra gains on two hosts. Paper: https://arxiv.org/abs/2612.25069 Chat with Paper: https://academy.dair.ai/papers/anchoropt-structured-runtime-optimization-in-agent-harnesses-2612.25069

![Stop tuning agent harnesses by hand, folks! IBM Research and MIT propose AnchorOpt, which learns small controllers at specific decision points in a harness. This helps with the failures that keep comi](../../../../assets/images/2026/12/16/2133230986125332589-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2133230986125332589)

---

### 🕐 15:16 UTC · @dair_ai

> Signed this without hesitation. Open models are essential for liberty and safety. They are also key to achieving the right kind of progress with open science. CALL TO ACTION: 𝗦𝗶𝗴𝗻 𝘁𝗼𝗱𝗮𝘆. My friends, we can’t sit idly by while the TRACE Act threatens open models and free speech. Andrew Ng, Ion Stoica, DHH, Sebastian Raschka, Eric S. Raymond and I along with others have signed @open_intel_fdn’s letter to protect open models and…

🔗 [View original post](https://x.com/omarsar0/status/2133219748905406576)

---
