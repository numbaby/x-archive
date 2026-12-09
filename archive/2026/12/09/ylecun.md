# 🐦 @ylecun

## 📅 December 09, 2026

> 4 post(s) archived.

---

### 🕐 15:48 UTC · @ylecun

> Model-based planning (Adjoint state method) goes back to the late 1950/early 1960s, MPC (which includes updating the model online) to the 1970s. This predates modern formulations of RL by at least a decade. There is no learned &quot;reward model&quot; or &quot;critic&quot; in these formulations. The energy function can be engineered. So no RL whatsoever. Now, learning a value function or critic is RL-like. But if you already have a good world model making predictions in representation space, the value function is merely a tiny task-specific projection head on top of your world model encoder. That&apos;s why I claim that RL is &quot;the cherry on the cake&quot; and its use can be minimal. Ultimately, planning must be hierarchical (with a hierarchical WM) to be efficient and use gradient-based optimization (see our paper on H-JEPA). Planning is *not* sample inefficient, on the contrary it is very sample efficient, allowing to solve unknown problems zero shot. It also generalizes much more widely than task-specific policies. Planning (particularly non-hierarchical) is *compute inefficient*. But there are easy ways to accelerate it using &quot;amortized inference&quot; (which amounts to training task-dependent, goal-conditioned policies to predict the results of planning).

🔗 [View original post](https://x.com/ylecun/status/2130691139577508131)

---

### 🕐 15:36 UTC · @ylecun

> For people who said that I claimed to never be wrong, here are a few examples where I was wrong: 1. until about 2005, I though unsupervised (or self-supervised) learning was too ill-defined to be useful. I was wrong, and completely changed my mind about this, in part because dataset started to get bigger. You have to realize that image recognition benchmarks at the time, like Caltech-101, had only 3000 training samples! 2. After 2005, I thought we would need layer-wise unsupervised pre-training to train very deep networks. My students and I worked on sparse auto-encoders to do so. We had some success. But in the end, you can train very deep networks if you use ReLU instead of tanh, and you can train even deeper networks if you use residual connections (that came in 2015 and was a surprise). 3. Until about 2021, I thought we could do self-supervised learning from video using latent-variable generative architecture (doing pixel prediction). I completely changed my mind in 2021 after noticing that the best SSL methods for images were using joint embedding and no reconstruction. There was a big project at FAIR to do image and video SSL by pixel reconstruction (Masked Auto-Encoder, which is a type of denoising AE). Simultaneously, there were methods like PIRL, DeepCluster, MOCO, and later DINO, MSN, and others, which were all joint embedding architectures, and were both faster and better than all the generative architectures. Once we discovered infomax methods like Barlow Twins and VICReg, switching to non-generative architectures like JEPA became an obvious good bet. Things like I-JEPA, V-JEPA, LeWM, etc followed.

🔗 [View original post](https://x.com/ylecun/status/2130687989885878733)

---

### 🕐 12:19 UTC · @ylecun

> Come check out our poster tomorrow in Sydney 10am-1pm #S4615 We added ImageNet experiments, 2^12 dim latent spaces and a bunch of cool ablations https://neurips.cc/virtual/2026/poster/152207 @randall_balestr @ylecun 🙏 What does JEPA actually learn? We can finally prove it 🌍 So excited to share our theory of identifiable World Models: LeJEPA recovers the latent variables of the world. Plan in the learned World Model as if it were real, same shortest path. 📄: http://klindtlab.github.io/lejepa…

🔗 [View original post](https://x.com/klindt_david/status/2130638463095705822)

---

### 🕐 11:10 UTC · @ylecun

> We&apos;re very happy to release Universal Brain Model 🧠 A single foundation model to scale with human brain activity: trained on &gt;100k hours of EEG, MEG, intracranial, fMRI &amp; fNIRS recordings, it ranks first on every device of NeuralBench. 🔍 Demo: https://aidemos.atmeta.com/universal-brain/ 📄 Paper: https://github.com/facebookresearch/universal-brain/blob/main/paper/universal_brain_model.pdf 💻 Code: https://github.com/facebookresearch/universal-brain 🤗 Weights: https://huggingface.co/facebook/universal-brain-base 📊 Benchmark: https://github.com/facebookresearch/neuroai/tree/main/neuralbench-repo 🧵Thread:👇 Media

🔗 [View original post](https://x.com/JeanRemiKing/status/2130621090518974743)

---
