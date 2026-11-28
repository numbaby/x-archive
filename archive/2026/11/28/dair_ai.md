# 🐦 @dair_ai

## 📅 November 28, 2026

> 3 post(s) archived.

---

### 🕐 17:13 UTC · @dair_ai

> Great paper from Microsoft and colleagues on looped language models. Recently, looped language models are making a comeback. And for a good reason. A looped model can train on its own deeper outputs and improve without labels or a correctness filter. A looped model runs the same block several times per token. They retrofit OLMo-2-1B with a shared recurrent block and look at what the extra passes do. Passes two to four mostly redistribute probability among tokens that already ranked high after pass one. So they take the four-pass continuations and train the shared block to produce them in a single pass. They call this preference write-back. Against a non-recurrent control matched for mid-training data and token budget, the updated models win on all six math benchmarks, with mean relative gains of up to 46.2%. On GSM8K, using the updated block only on passes two through four recovers nearly the whole four-pass gain. https://arxiv.org/abs/2611.33468 Chat with Paper: https://academy.dair.ai/papers/learning-from-recurrence-internalizing-depth-induced-preferences-in-looped-langu-2611.33468

![Great paper from Microsoft and colleagues on looped language models. Recently, looped language models are making a comeback. And for a good reason. A looped model can train on its own deeper outputs a](../../../../assets/images/2026/11/28/2126726244066898203-1.png)

🔗 [View original post](https://x.com/omarsar0/status/2126726244066898203)

---

### 🕐 17:11 UTC · @dair_ai

> Intriguing paper on leveraging world models to make RL unnecessary. Do agents still need RL when they can read the simulator&apos;s source code? Researchers find that, in many cases, they don&apos;t. (bookmark it) A coding agent reads the environment&apos;s source code, writes a control policy as a program, and refines it with online feedback or offline data. There is no task-specific RL training. They test it on SMAC, MPE, MiniGrid, Box2D, D4RL, and BabyAI, against QMIX, MAPPO, DQN, PPO, and DreamerV3 trained for 2M to 10M environment steps. The synthesized policies match or beat those baselines with far fewer interactions. On D4RL maze2d-umaze, the agent&apos;s policy scores 154.0, against 94.7 for CQL. In some tasks, a working policy comes directly from the source code with zero trial and error. Policies written without source access do worse, so reading the dynamics is what produces the gain. https://arxiv.org/abs/2611.34656 Chat with Paper: https://academy.dair.ai/papers/do-we-still-need-reinforcement-learning-when-we-can-read-the-world-model-2611.34656

![Intriguing paper on leveraging world models to make RL unnecessary. Do agents still need RL when they can read the simulator&apos;s source code? Researchers find that, in many cases, they don&apos;t. ](../../../../assets/images/2026/11/28/2126725685175783663-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2126725685175783663)

---

### 🕐 15:35 UTC · @dair_ai

> The world version is cooking. My agent swarm has been working on it for 12+ hours already. Close to a quarter billion tokens have been used so far. Hope my subscriptions don&apos;t give in. It&apos;s still working on the design and interaction. It&apos;s kind of mind-blowing to see how much open data there is to create complex worlds like this. So many interesting things I have observed from the agent swarms (on the message board) as they build it out. I&apos;ve noticed that using a DESIGN.md has worked quite well for the UI/design parts. If all goes well, I will try to get it online once it&apos;s done. If there is interest, I will also share a few more thoughts on building things with this complexity with agent swarms. I am also very interested in pushing this for a simulation-type game. Or maybe I would just leave it for someone else to do it. Sharing more soon. Media I asked Claude to populate a Civilization-style game map with real data from the US. Opus 5.5 downloaded and parse a ton of public data and 7 hours and 45K lines of code later... it works :) - 31 real data sources including Census, BEA, BLS, EIA, NOAA, USGS, DoD, NPS, FAA, FEMA,…

🔗 [View original post](https://x.com/omarsar0/status/2126701463078347225)

---
