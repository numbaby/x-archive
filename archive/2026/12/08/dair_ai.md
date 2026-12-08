# 🐦 @dair_ai

## 📅 December 08, 2026

> 4 post(s) archived.

---

### 🕐 17:47 UTC · @dair_ai

> I gave an AI model 3Blue1Brown clips and asked it to learn the style. I was surprised by the results. I tested whether the model could learn styles and use them to generate personal animated explainers on any AI topic. Polished technical animation is slow to make by hand. A model that can learn a visual style by watching can then write and render new videos on its own. That makes explainers far cheaper for anyone who teaches technical ideas. I ran this workflow with Step 5 from @StepFun_ai inside the Pi harness. Step 5 watched the video along with its narration. From that, it wrote its own style guide. It described how color carries meaning, how text and math appear on screen, and how objects move and transform. It also rewatched specific moments to study the motion and wrote down ten animation techniques. Then it built this RAG explainer end to end. It wrote the script and generated the narration with ElevenLabs. The animation code is Manim with LaTeX for the math, and every scene is timed to the voice. It also reviews its own work. Step 5 sends each render back through its video input, critiques it like a viewer, and fixes what it finds. Two rounds of this caught colliding labels, leftover objects, and crossing lines. The setup is small. Pi is the harness, and Step 5 runs at high reasoning. The tools are Manim, LaTeX, ffmpeg, and ElevenLabs. The build took about 22 minutes of autonomous work and 103 agent turns. It cost $1.51 in API usage. A few things I learned along the way. Chunking decides what the model sees. Long clips turn into a handful of stills. Short clips let it follow the motion. Long sessions stay cheap. Most of the input is cached context at $0.10 per million tokens, which keeps a 100-turn build under two dollars. This is exciting because I do see myself generating many of these visual explainers for myself. To be clear, the whole workflow (from learning the style to the animation) can be improved with more effort. There is a lot to squeeze from this model. A human review still helps. I spotted a corner label that clashed with the scene titles and removed it. Again, it helps to iterate back and forth with the model to improve the little things. This is one of the most fun experiments I have run in a while. Next, I want to turn new research papers into explainers with the same pipeline. Media

🔗 [View original post](https://x.com/omarsar0/status/2130358570642444510)

---

### 🕐 15:40 UTC · @dair_ai

> Recommended read. Super exciting work with big implications for scientific discovery. It&apos;s another example of why I believe verification is AI&apos;s next frontier. The use of Lean here is fascinating. Advanced AI can combine known physical laws into new mechanisms, and every combination is formally checked for mathematical soundness. We&apos;re seeing the same trend in math and software engineering. A new age of AI-powered scientific discovery is among us. Anyone can generate ideas cheaply, but which ones can you trust? That&apos;s where verification comes in. Pay extra attention to this space. A new research breakthrough in my lab at MIT: we built an AI that turns scientific discovery into a LEGO game. It brings the transition from open-ended AI reasoning to formal, Lean-checked mathematical reasoning into the physical sciences and engineering, opening up a new scalin…

🔗 [View original post](https://x.com/omarsar0/status/2130326590886211966)

---

### 🕐 14:52 UTC · @dair_ai

> Brilliant paper from Sakana AI. They get coding agents to write physics simulators from data. Machine learning can fit physical measurements, but the result is usually a network that predicts without explaining anything. AutoSim searches for complete simulation programs instead. Coding agents write a program, run it, compare it with measurements, and revise it. The authors call this programmatic regression. Among the learned methods they compared, AutoSim had the lowest median prediction error on 9 of 20 physical datasets. A manual audit of three generated solvers identified the physical terms and numerical schemes each one implements. So a scientist can read, edit, and version the result like hand-written simulation code. In interviews, 13 scientists said they would trust such models only after checking physical plausibility, tracking versions, and testing on independent data. Paper: https://arxiv.org/abs/2612.11280 Chat with Paper: https://academy.dair.ai/papers/programmatic-discovery-of-physical-dynamics-2612.11280

![Brilliant paper from Sakana AI. They get coding agents to write physics simulators from data. Machine learning can fit physical measurements, but the result is usually a network that predicts without ](../../../../assets/images/2026/12/08/2130314464327295462-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2130314464327295462)

---

### 🕐 14:48 UTC · @dair_ai

> If you put safety rules in AGENTS.md, your coding agent may still break them while the rule sits in its context. Researchers at Hanyang University tested this in OpenClaw, where tool calls run on real repositories, over 1,138 paired runs with gpt-oss-120b. A rule in AGENTS.md was broken in 38% of runs. A rule stated earlier in the chat, about 27.4k tokens back, was broken in 33% of runs. The same rule, restated just before the task, was broken in under 2% of runs. Compaction made it worse. Violations rose to 49% and then 84%, close to the 90% seen with no rule at all. In several runs, the agent restated the rule and then broke it. The authors release Chaperone, a 4B model that labels each proposed tool call ALLOW, ASK, or BLOCK outside the agent&apos;s conversation. In a paired test, it cut violating runs from 11 to 2 out of 20. https://arxiv.org/abs/2612.09551 Chat with Paper: https://academy.dair.ai/papers/i-told-you-not-to-coding-agents-break-owner-rules-they-can-still-see-2612.09551

![If you put safety rules in AGENTS.md, your coding agent may still break them while the rule sits in its context. Researchers at Hanyang University tested this in OpenClaw, where tool calls run on real](../../../../assets/images/2026/12/08/2130313457052655873-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2130313457052655873)

---
