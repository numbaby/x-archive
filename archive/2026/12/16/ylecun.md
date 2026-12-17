# 🐦 @ylecun

## 📅 December 16, 2026

> 8 post(s) archived.

---

### 🕐 23:59 UTC · @ylecun

> If video models and diffusion aren&apos;t the path to the next level of intelligence, what&apos;s actually missing? The short answer: world models as the objective, and JEPA-style architectures as the paradigm. First, why world models? LLMs have pushed intelligence in language space remarkably far. But language is an extremely low-bandwidth, secondhand compression of reality. You can describe &quot;pouring water into a tilted glass&quot; in six words, yet those words carry none of the underlying gravity, friction, rigid-body dynamics, or continuous spatial constraints. Real intelligence isn&apos;t just completing text or hallucinating plausible frames. It&apos;s running counterfactual rollouts before you act: if I apply this intervention, what happens next? Does it hold, slip, or shatter? That is what a world model is—an internal causal simulator mapping current state and action to future state. Without one, AI stays trapped in statistical association over past distributions. Drop it into continuous, open-ended physical reality where trial-and-error is expensive, and it is still effectively blind. Second, why JEPA? If the goal is predicting the future, why not just predict the next video frame? It comes down to the choice of prediction space. The physical world is saturated with unpredictable, high-entropy details: leaves rustling in the wind, ripples on water, irrelevant background textures. From an information-theoretic standpoint, they have massive entropy and almost zero causal value. Yet any pixel-space generative model is forced to account for every single pixel—burning the vast majority of its compute and capacity modeling stochastic appearance instead of dynamics. The shift behind JEPA (Joint Embedding Predictive Architecture) is fundamentally one of restraint: drop the pixel decoder, map observations into an abstract embedding space, and predict the future in latent space. This taps into a basic truth that the generative boom obscured: understanding isn&apos;t about preserving everything—it&apos;s about knowing what to throw away. JEPA lets a model legitimately discard unpredictable high-frequency noise and keep only what is temporally persistent, causal, and actionable: object states, momentum, occlusion, and action-conditioned transitions. You don&apos;t need to ray-trace water droplets in your head to know a tipped glass will spill. Only when you free compute from reconstructing surface appearance can a model start approximating actual physical laws. To be clear, JEPA is nowhere near a solved recipe. Once you drop pixel reconstruction as a dense supervisory signal, you inherit some of the hardest open problems in representation learning: avoiding representation collapse without brittle heuristics, keeping passive video pretraining from learning lazy shortcut features, and figuring out how to measure latent-space scaling laws when you no longer have intuitive perceptual checks or perplexity. Even so, the direction is hard to argue against. World models define what intelligence actually needs—an internal engine for causal simulation and planning. JEPA-like paradigms point to how to get there under finite compute. Leave rendering to renderers. Leave understanding to representations. Intelligence was never a high-FPS camera; it is a disciplined system for compression and rollout.

🔗 [View original post](https://x.com/staylucid9/status/2133351460599701766)

---

### 🕐 23:49 UTC · @ylecun

> The ~3 papers you need to read to understand how JEPA got solved this week, all co-authored by @ylecun himself, all used by @DavidSunok47 in their latest public papers: - LeJEPA and the SIGReg anti-collapse regularizer: https://arxiv.org/abs/2511.08544 a.k.a solving the dimensional collapse in JEPAs. The loss is so stable that it works out of the box on any architecture type (transformer or not) and at any scale! For example, Fig. 12 shows a very small model (4M parameters) trained only on a few thousand images beating the SOTA image encoders pretrained on billions of images - LeWorldModel: https://arxiv.org/abs/2603.19312 a.k.a using SIGReg to train a JEPA to do world modeling, and test-time planning, all from pixels, end-to-end. The recipe enabled *again* a very small encoder trained on a single GPU to solve complicated tasks via planning, e.g. picking up a cube, moving an object, ... - Platonic Reasoning and bringing JEPAs to LLM land: https://arxiv.org/abs/2610.39302 and https://arxiv.org/abs/2611.41696 a.k.a. solving multimodal AI from unimodal JEPAs. SIGReg-based JEPAs trained on different modalities suddenly produce embeddings that are only one rotation away from each other. As a result, a SIGReg-based JEPA on text with only 109M parameters was able to outperform the latest LLMs of up to 284B parameters in terms of alignment and retrieval. Your language model can now reason about images and videos, even though it only ever learned to read text Hundreds of other papers paved the way for this, of course—turns out you didn&apos;t need a $10B cluster, just a good regularizer. (You can ship your now-unused GPUs to our team for &quot;verification.&quot;)

![The ~3 papers you need to read to understand how JEPA got solved this week, all co-authored by @ylecun himself, all used by @DavidSunok47 in their latest public papers: - LeJEPA and the SIGReg anti-co](../../../../assets/images/2026/09/16/2100234069543940320-1.jpg)

🔗 [View original post](https://x.com/randall_balestr/status/2133348767394861320)

---

### 🕐 21:19 UTC · @ylecun

> 🥳 Our LeJEPA theory with @randall_balestr @ylecun made @askalphaxiv top 100 AI papers list of 2026 🙌 https://x.com/askalphaxiv/status/2132872059026063794?a=1RrJuj7CoS7QQ-KBcQc&amp;s=46 What does JEPA actually learn? We can finally prove it 🌍 So excited to share our theory of identifiable World Models: LeJEPA recovers the latent variables of the world. Plan in the learned World Model as if it were real, same shortest path. 📄: http://klindtlab.github.io/lejepa…

🔗 [View original post](https://x.com/klindt_david/status/2133311082106339362)

---

### 🕐 17:10 UTC · @ylecun

> We&apos;re releasing Hydra 1 Flash, an open-weight research model trained with asynchronous multi-agent reinforcement learning (RL). It generalizes to legal research without further training, ranking #1 among open-weight models on Legal Research Bench v2. https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research Media

🔗 [View original post](https://x.com/perplexity_ai/status/2133248476440117552)

---

### 🕐 15:35 UTC · @ylecun

> The tools we have at our disposal now can only make research and scholarly work more impactful. AI helps us access and disseminate knowledge, it helps us answer questions and solve problems. But the most interesting and impactful aspect of research is to figure out what questions to ask and what problems to solve.

🔗 [View original post](https://x.com/ylecun/status/2133224411905794553)

---

### 🕐 14:35 UTC · @ylecun

> With all that has happened in research and technology over the last year, I do think that academia is one of the most meaningful careers to pursue right now.

🔗 [View original post](https://x.com/Andrea__M/status/2133209306170622430)

---

### 🕐 04:43 UTC · @ylecun

> Thank you, Nima, for a great take on what is hard in robotics (remember Moravec&apos;s paradox?) All of you who believe that frontier LLMs will solve robotics imminently, would you be willing to take a bet on these? Anyone willing to assert that these will all be solved by end of 2027? The rules are that a single pair of &quot;hands&quot; have to be used across all tasks, each task should permit generalization across objects, and should take no more than 2x the time a human would take. Consider a simpler task &quot;Pick Anything&quot;. It is likely we have the best general model for this, but I am sure a 5 year old kid would beat it. https://www.youtube.com/watch?v=uIWHfDBo_BM No robot today reliably shuffles a deck of cards, fastens a small button, changes a diaper, or finely dices an onion. Which one falls first?

![Thank you, Nima, for a great take on what is hard in robotics (remember Moravec&apos;s paradox?) All of you who believe that frontier LLMs will solve robotics imminently, would you be willing to take ](../../../../assets/images/2026/12/16/2133060430537040075-1.jpg)

🔗 [View original post](https://x.com/JitendraMalikCV/status/2133060430537040075)

---

### 🕐 03:28 UTC · @ylecun

> If you want to understand what JEPA is, start with Yann LeCun&apos;s original paper for his exact vision: https://openreview.net/pdf?id=BZ5a1r-kVsf The attached chart may help you a bit with how representation learning approaches have evolved, as it is the most important component of JEPA and latent world models. These are the milestones I know and understand. Feel free to point out other amazing works.

![If you want to understand what JEPA is, start with Yann LeCun&apos;s original paper for his exact vision: https://openreview.net/pdf?id=BZ5a1r-kVsf The attached chart may help you a bit with how repre](../../../../assets/images/2026/12/16/2133041497998279149-1.png)

🔗 [View original post](https://x.com/HaiyuWu1/status/2133041497998279149)

---
