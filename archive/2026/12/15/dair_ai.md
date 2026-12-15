# 🐦 @dair_ai

## 📅 December 15, 2026

> 2 post(s) archived.

---

### 🕐 16:16 UTC · @dair_ai

> Stop underestimating custom harnesses, folks! Great work from Google proposing a custom harness for prompt optimization with coding agents. They gave it an off-the-shelf coding agent file and shell tools, then asked it to improve a prompt. Without limits, it overfit to training traces and copied training entities, including personal data, into the prompt. Specialized optimizers like MIPROv2, TextGrad and GEPA overran evaluation budgets and wrote prompts of up to 2,329 words. PS-Harness adds three gates around the agent. The first limits prompt length. The second screens each edit on a small paired batch of failing and passing items. The third runs a sequential validation race that drops weak edits early. Across HotpotQA, IFBench, and PUPA, and ten models from four families, it matched or beat the specialized optimizers with zero budget overruns. On IFBench, it beat all of them at every budget, and its prompts stayed around 35 to 113 words. The coding agent did the optimization, and the harness prevented overfitting and data leakage. Paper: https://arxiv.org/abs/2612.22663 Chat with Paper: https://academy.dair.ai/papers/do-we-need-specialized-prompt-optimizers-anymore-a-prompt-harness-for-turning-co-2612.22663

![Stop underestimating custom harnesses, folks! Great work from Google proposing a custom harness for prompt optimization with coding agents. They gave it an off-the-shelf coding agent file and shell to](../../../../assets/images/2026/12/15/2132872318292816006-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2132872318292816006)

---

### 🕐 15:20 UTC · @dair_ai

> Fascinating paper from Google DeepMind and colleagues. They tested how 34 LLMs decide which entities have minds, and whether that drives their moral judgments. Interestingly, they report that a model&apos;s sense of who has a mind shapes who it thinks deserves moral care. They seem to focus more on whether something can think and act than on whether it can feel. This matters more than you think because these models are being used to help make decisions about people, animals, and AI. So a model that undervalues feeling could give less weight to beings that suffer but don&apos;t plan, like animals or infants. Using a classic human survey on mind perception, they found that LLMs reproduce the human map, weighting agency more than experience. The same structure appears in hidden states whenever an entity is mentioned, even for a neutral prompt like &quot;Think about {entity}&quot;. In other words, how much mind a model attributes to an entity predicts how it judges that entity morally. https://arxiv.org/abs/2612.19509 Chat with Paper: https://academy.dair.ai/papers/mind-and-moral-status-attribution-in-large-language-models-2612.19509

![Fascinating paper from Google DeepMind and colleagues. They tested how 34 LLMs decide which entities have minds, and whether that drives their moral judgments. Interestingly, they report that a model&](../../../../assets/images/2026/12/15/2132858225422971027-1.jpg)

🔗 [View original post](https://x.com/omarsar0/status/2132858225422971027)

---
