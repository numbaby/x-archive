# 🐦 @omarsar0

## 📅 November 30, 2026

> 11 post(s) archived.

---

### 🕐 21:20 UTC · @omarsar0

> I have my research agent doing some deeper digging into the literature to see if there are any interesting results that could offer new insights. Overall, I think it&apos;s a great discussion because most of the posts I have seen on the topic are hand-wavy, to say the least, and rarely discuss the cost-related aspects and trade-offs.

🔗 [View original post](https://x.com/omarsar0/status/2127513165336637815)

---

### 🕐 21:12 UTC · @omarsar0

> @martin_casado This one is probably relevant to the cost of agent swarm posts you&apos;ve been sharing. - Coordination slows swarms down. Smaller agent teams do tend to keep coordination cheap. - The most efficient swarms behave like Monte Carlo search over the solution space. Well, at least from the research and public material I&apos;ve seen - Cost grows faster than linearly, and it&apos;s unclear whether swarms are Pareto optimal. I think a lot of what you said here is spot on: https://x.com/martin_casado/status/2126908201111334948?s=20 OK, so my tl;dr on this discussion thread. The literature is actually pretty mixed on the results. However: - if you need to optimize along a single dimension (e.g. wall clock time, or cost) it&apos;s a useful tool - cost is nearly always super linear - wall clock time speedup is gen…

🔗 [View original post](https://x.com/omarsar0/status/2127511178033471848)

---

### 🕐 20:42 UTC · @omarsar0

> Pro-tip for our friends at @AnthropicAI .@travisk talked about this on the podcast. He described the difference between being &quot;so competitive&quot; and being &quot;anti-competitive&quot; A few quotes: “Sometimes the monopoly emerges because the company is so competitive. Sometimes the monopoly emerges because the company is anti-com…

🔗 [View original post](https://x.com/travisk/status/2127503541178900762)

---

### 🕐 20:29 UTC · @omarsar0

> If you are looking to understand how you can better scale with agent swarms, I think this is a great paper on the topic. It argues that test-time compute scales better with parallel agents, which, imo, is still largely underexplored. There is also a lot of debate about whether to run many independent agents or one large team of collaborating agents. This work suggests that instead of scaling up one big agent team, you should split the same budget into small teams with a verifier. This verifier is one of the workhorses of agent swarms. This work finds a good option. Split the budget into many small teams, run them in parallel, and keep the best team&apos;s verified result. With a 27B model and 100 agents, ten teams of ten beat 100 independent agents on 10 of 12 long-horizon tasks, including GPU kernels, formal proofs, and exploit development. They also beat a single team of 100 on all four tasks where it was run. At equal dollar cost, they beat a frontier model on half the tasks. They show that a simple statistical model explains why this works. Independent agents have a low average score, and one big team produces a single result with no variance to exploit. Many small teams combine a high average with many draws. Paper: https://arxiv.org/abs/2611.09798 Chat with Paper: https://academy.dair.ai/papers/test-time-compute-scales-better-with-parallel-agent-teams-2611.09798

![If you are looking to understand how you can better scale with agent swarms, I think this is a great paper on the topic. It argues that test-time compute scales better with parallel agents, which, imo](../../../../assets/images/2026/11/30/2127500300059824341-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2127500300059824341)

---

### 🕐 19:52 UTC · @omarsar0

> Longer tasks are where robot control gets really interesting to me. Getting a humanoid to complete a multi-step task is extremely hard. Embo&apos;s first model, Cortex, is a multimodal transformer with 35B dense parameters built for long-horizon humanoid control. Its real-world task success rates follow a scaling law across a 400x compute range. Thrilled to announce Cortex, our first model at @EmboAI! 🧠🚀 Cortex is the world&apos;s largest humanoid brain. It controls humanoids to perform long-horizon tasks through motor actions.

![Longer tasks are where robot control gets really interesting to me. Getting a humanoid to complete a multi-step task is extremely hard. Embo&apos;s first model, Cortex, is a multimodal transformer wit](../../../../assets/images/2026/11/30/2127490861063889322-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2127490861063889322)

---

### 🕐 18:04 UTC · @omarsar0

> I like this direction as it focuses heavily on reliability and monitoring. As coding agents use more developer tools, teams need to know where they get stuck. @lightsagehq says agents failed in 44% of 71,746 runs. It helps teams find those failures and get specific fixes. Your next user isn&apos;t human. We ran coding agents on developer tools 71,746 times. They failed 44% of the time. Today we&apos;re launching @lightsagehq: see where agents fail on your product, and get the exact fix.

🔗 [View original post](https://x.com/omarsar0/status/2127463815587492328)

---

### 🕐 17:20 UTC · @omarsar0

> Nobody wants a stranger piloting a robot inside their mom&apos;s house. Care at home is the most important problem home robots can solve, but it only works with autonomy people can trust. Rhem is building Rhosie around that idea. I think it&apos;s the right bet. Companies are selling human labor disguised as robots. Meet Rhosie, the world&apos;s first autonomous care robot. If a human ever pilots Rhosie, she&apos;s yours for free.

🔗 [View original post](https://x.com/omarsar0/status/2127452615319445765)

---

### 🕐 16:59 UTC · @omarsar0

> Verification is all you need! I find it refreshing to see more focus on software robustness through formal verification. In the age of agents, it makes sense that many codebases are porting to Rust. But the language shouldn&apos;t matter; a lot needs rewriting now. In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss https://github.com/finiteloop/truss. Traditional programming languages were designed for the ergonomics of human a…

🔗 [View original post](https://x.com/omarsar0/status/2127447408451965369)

---

### 🕐 15:49 UTC · @omarsar0

> What does an AI agent actually do when you give it a research problem, a working solution, and up to 12 hours to experiment? REE is a benchmark that lets you follow those decisions. On one time-series task, GPT-6.1 Sol beat the expert method within an hour. Its biggest gain came hours later, when it noticed that some values kept repeating. Comparing the jumps between those values helped lift its score on unseen data from 35.8 to 54.6. Can AI agents already beat human expert methods on real research problems?​ Today we’re releasing REE, a Scientific Research Entrance Exam for AI Agents. It covers 100 open-ended problems across 23 scientific domains. Agents start with a working solution and have up to 12 hours …

🔗 [View original post](https://x.com/omarsar0/status/2127429725228241114)

---

### 🕐 15:03 UTC · @omarsar0

> Finally, someone is working seriously on this problem. There are three levels of AI privacy. The first is a promise that no one will look at your data. The second is a chip that can keep that promise. The third is encryption, so nobody can read your data, not even the provider. Bel-0 is the first LLM at the third level. Your prompt and the answer stay encrypted the whole time, even while the model works on them. It&apos;s a research preview today. Real-time is on the roadmap for 2027. Four years ago today, ChatGPT launched, and AI started reading everything we type. Today we’re releasing Bel-0, a research preview of the first end-to-end encrypted LLM. Your prompt and the answer stay encrypted the entire time, even while the model works on them. Nobody but you…

🔗 [View original post](https://x.com/omarsar0/status/2127418202783191303)

---

### 🕐 14:16 UTC · @omarsar0

> RL post-training a 7B model now fits on one consumer GPU. Exciting to see RL becoming more and more accessible. This work presents PocketRL and trains a competitive 7B model with RLVR on a single RTX 5090 in under 8 hours for $4.71—less than 9% of the cost of comparable models. Memory use normally prevents this. PocketRL cuts it by 84% at 7B with two changes. First, each layer&apos;s gradient and optimizer state are projected onto a small basis fitted to that layer&apos;s input activations by a QR factorization. This basis keeps much more of the gradient than the random projections used before. Second, weights stay in 16-bit, with half an extra byte per weight to store the rounding error, so small updates are not lost. The same 16-bit weights are used for inference, which saves more memory. A 27B model trains on four GPUs, with a step cost more than 77% below similar codebases, and no CPU offloading. The code is open-source, so a single researcher can run RLVR ablations at 7B on one card. https://arxiv.org/abs/2611.37942 Chat with Paper: https://academy.dair.ai/papers/pocketrl-training-a-7b-language-model-with-reinforcement-learning-on-one-rtx-509-2611.37942

![RL post-training a 7B model now fits on one consumer GPU. Exciting to see RL becoming more and more accessible. This work presents PocketRL and trains a competitive 7B model with RLVR on a single RTX ](../../../../assets/images/2026/11/30/2127406301357691022-1.jpg)

🔗 [View original post](https://x.com/dair_ai/status/2127406301357691022)

---
