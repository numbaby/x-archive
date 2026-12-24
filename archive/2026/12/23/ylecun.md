# 🐦 @ylecun

## 📅 December 23, 2026

> 6 post(s) archived.

---

### 🕐 20:57 UTC · @ylecun

> METR: &quot;We used the same agents that we think are scary liars to build our entire report.&quot; And people take these overpaid, hyperventilating lunatics seriously. Dark times.

![METR: &quot;We used the same agents that we think are scary liars to build our entire report.&quot; And people take these overpaid, hyperventilating lunatics seriously. Dark times.](../../../../assets/images/2026/12/23/2135842135060689165-1.jpg)

🔗 [View original post](https://x.com/beenwrekt/status/2135842135060689165)

---

### 🕐 19:13 UTC · @ylecun

> Training and encoder to produce representations of input samples without reconstruction (AKA joint embedding architectures),and without supervision, is a very, very old idea. There are numerous ways to do this. The mostly differ by how they prevent representation collapse. The old Hérault-Jutten method (1986) finds a linear transform that produces independent variables. A zillion methods followed under the name ICA (Independent Component Analysis), some allowing to train non-linear encoders. Many of them are based on maximizing some measure of information content of the representations, often by minimizing redundancy between variables. Becker and Hinton (1990, 1992) proposed to maximize some measure of mutual information between the outputs of the two encoders. This simultaneously maximizes information content of the two encoders&apos; representations while making them essentially equal (no predictor). Schmidhuber&apos;s PMAX (1992) is inspired by Becker and Hinton and maximizes information by minimizing some form of redundancy (or mutual predictability) between variables. It&apos;s one idea among many that never quite panned out. There is no JEPA-style predictor in PMAX. The predictors in PMAX exist to predict one component of the representation vector from the other. Those predictions errors are MAXIMIZED. In JEPA, the prediction error between the representations produced by the two encoders is MINIMIZED. There are many, many ways to measure information content of representations so as to maximize it to prevent collapse. My own work on Siamese networks (1993, 2005, 2006) proposed to use sample-contrastive methods for this. Such methods are still used to this day. The recent revival of interest in joint embedding was caused by the discovery that various non-contrastive information maximization strategies do work at scale. JEPA is merely an ar hitecture for asymmetric prediction (i.e. with a predictor). It MINIMIZES the prediction error between the representations of one encoder, and the representation of the other encoder after going through the predictor. JEPA can use various strategies to maximize the information content of the representations, including Barlow Twins, VICReg, SIGReg, SVReg, StopGrad+EMA, and many others. JEPA is a class of architectures. Any number of regularizers can be used to prevent representation collapse. PMAX is just one such regularizer among DOZENS. And one that is not particularly scalable and that no one has touched in 24 years. So no, PMAX is not JEPA. PMAX is merely one particular technique to reduce redundancy between components of a representation, which is one particular way to maximize the information content of a representation. There are literally DOZENS. Most of them are better and more scalable. - Schmidhuber did not &quot;invent JEPA&quot; (PMAX doesn&apos;t have a prediction error minimization term, which is the basis of JEPA). - He did not invent information maximization for joint embedding (that would be Hérault and Jutten, Becker and Hinton, and the non-linear ICA crowd). - He did not invent redundancy minimization either (that would be Horace Barlow in 1959, 1961 and 1989, also Ralph Linsker 1986, 1988).

🔗 [View original post](https://x.com/ylecun/status/2135816114085204176)

---

### 🕐 16:55 UTC · @ylecun

> [1/n] Maybe attention is not all we need! 😉 Super excited to share our new paper with Chaohao Yang and Jin Hong Moon! Enjoy — Happy Holidays! 🎄 With ❤️ from academia 😊

![[1/n] Maybe attention is not all we need! 😉 Super excited to share our new paper with Chaohao Yang and Jin Hong Moon! Enjoy — Happy Holidays! 🎄 With ❤️ from academia 😊](../../../../assets/images/2026/12/23/2135781267665039820-1.jpg)

🔗 [View original post](https://x.com/anand_bhattad/status/2135781267665039820)

---

### 🕐 15:01 UTC · @ylecun

> The complete open-source JEPA solution is here! JEPA for the whole life science cycle! DNA-&gt;RNA-&gt;Protein-&gt;Cell-&gt;Tissue DNA: https://github.com/WeiminWu2000/Genome_JEPA RNA: https://github.com/WeiminWu2000/RNA-JEPA Protein: https://github.com/WeiminWu2000/ProtMotion-JEPA Cell: https://github.com/WeiminWu2000/VC-JEPA Tissue: https://github.com/WeiminWu2000/Tissue-JEPA Blog DNA: https://weiminwu2000.github.io/blog/genome-jepa.html RNA: https://weiminwu2000.github.io/blog/rna-jepa.html Protein: https://weiminwu2000.github.io/blog/protmotion-jepa.html Cell: https://weiminwu2000.github.io/blog/cell-jepa.html Tissue: https://weiminwu2000.github.io/blog/tissue-jepa.html Technical report coming soon! @ylecun Media 18M 500~1000simdata sim2real results. The one-shot demonstration videos of multiple repeated operations can be accessed at https://roboparty.github.io/INTACT-Zero/

🔗 [View original post](https://x.com/WeiminWu1199089/status/2135752553346248928)

---

### 🕐 13:53 UTC · @ylecun

> Meet Roll-JEPA, an end-to-end JEPA that learns compact representations of the world for robot manipulation! 96.7% LIBERO 86.1% LIBERO-Plus 86.3%/83.7% RoboTwin 2.0, 91.7% Meta-World 64.3% DexJoCo. https://teee000.github.io/Roll-JEPA/

![Meet Roll-JEPA, an end-to-end JEPA that learns compact representations of the world for robot manipulation! 96.7% LIBERO 86.1% LIBERO-Plus 86.3%/83.7% RoboTwin 2.0, 91.7% Meta-World 64.3% DexJoCo. htt](../../../../assets/images/2026/12/23/2135735476380381533-1.jpg)

🔗 [View original post](https://x.com/teee0w0/status/2135735476380381533)

---

### 🕐 02:15 UTC · @ylecun

> Yann LeCun (@ylecun ) : the AI extinction fears of Geoffrey Hinton and Yoshua Bengio are &quot;nonsense&quot;. &quot;The idea that necessarily if you are smarter, by whatever definition you have, you&apos;re going to dominate or destroy or extinguish smart entities, which some very prominent Canadian scientists that are friends of mine have been claiming, that&apos;s also nonsense.&quot; &quot;I&apos;m talking about Geoff Hinton and Yoshua Bengio, obviously. It&apos;s nonsense because a virus is way stupider than you and can still kill you. Intelligence is not the be all and end all criterion of superiority or dominance or anything like that.&quot; &quot;The phrase artificial general intelligence makes no sense because human intelligence is very highly specialized. We get the impression that human intelligence is general, but really it&apos;s not.&quot; ---- Full video on &quot;MAIN Conference&quot; YouTube channel, (link in comment) Media Geoffrey Hinton, Nobel-winning AI pioneer: AI can design a virus, and a company on the web will mail it back to you in a test tube &quot;You can use an AI to design a sequence for a virus. So it&apos;s just a sequence of little bits, and you produce something with those little bits in tha…

🔗 [View original post](https://x.com/rohanpaul_ai/status/2135559769117143543)

---
