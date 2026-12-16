# 🐦 @ylecun

## 📅 December 15, 2026

> 12 post(s) archived.

---

### 🕐 21:19 UTC · @ylecun

> CALL TO ACTION: 𝗦𝗶𝗴𝗻 𝘁𝗼𝗱𝗮𝘆. My friends, we can’t sit idly by while the TRACE Act threatens open models and free speech. Andrew Ng, Ion Stoica, DHH, Sebastian Raschka, Eric S. Raymond and I along with others have signed @open_intel_fdn’s letter to protect open models and freedom of speech. https://openintelligence.foundation/protect-open-models/

🔗 [View original post](https://x.com/matthew_d_white/status/2132948665946005574)

---

### 🕐 20:18 UTC · @ylecun

> 把镜头慢慢转向礼堂另一侧。AI 有线索推测房间大致怎么延伸，至于还没入镜的人长什么样，画面里就没有足够的信息了。杨立昆用这个例子解释，为什么他想让 AI 在「表征空间」里学习预测。 这是他在苏黎世联邦理工讲世界模型和 JEPA 的一场完整讲座。约 59 分钟，主线可以从六个问题看起。 1. 为什么要从现实中学？ 人和动物遇到新情况时，往往用很少的试错就能适应。他以婴儿从观察中形成对物体恒存和重力的预期为例，说明视觉经验里包含大量物理信息。他希望 AI 能从连续的感知信号和交互中学到这些规律。 2. 世界模型怎么用于规划？ 给模型一个当前状态和几组候选动作，让它预测每组动作的后果。系统再按任务目标和安全约束给结果打分，选出更合适的动作序列。远期规划还要分层。像从纽约去巴黎，先定下去机场、搭飞机，再处理叫车、下楼这些细节。 3. JEPA 到底在预测什么？ JEPA 是「联合嵌入预测架构」。它把当前观察和目标观察分别编码，再用当前表征预测目标表征。做行动规划时，预测器还可以接收候选动作。礼堂布局、物体运动可以保留在表征里，观众长相这类无从推知的细节可以舍去。杨立昆还用能量模型解释，怎样给多个可能结果打分。 4. 怎么防止模型走捷径？ 如果所有画面都被编码成同一个向量，预测误差也能很小。这就是「表征坍塌」。他介绍了两种应对思路：用较慢更新的目标编码器做蒸馏，或者通过 SIGReg 约束表征的分布，让不同输入保有区分度。 5. 实验里看到了什么？ 球在空中凭空消失时，V-JEPA 的内部预测误差明显上升。V-JEPA 2.1 学到的表征还能用于单张图像的深度估计。讲座也展示了在简单环境里用世界模型规划动作的例子。 ETH Zürich 官方全片：https://www.youtube.com/watch?v=72Xj8k5WQX4 Media 一颗球滚到马路上，司机会想到孩子可能追出来，于是提前减速。而路边每片树叶怎么动，司机不需要预测。 这是杨立坤（Yann LeCun）用来解释世界模型的例子。他关心的是，AI 能不能从经验里学到这种判断，在行动之前先预判后果。 🟡GPT 有价值，但语言流畅只是智能的一部分。 杨立坤认可大语言模型在写作、知识检索和语言推理上的价值。他衡量机器智能时，还看四项能力：理解物理世界、维持长期记忆、推理和规划。尤其重要的是，遇到没见过的情况，系统能不能很快找到办法。 🟡机器需要从观察和行动中学习。 人和动物在与环境互动时，会逐渐学会物体怎么运动、自己的动作会带…

🔗 [View original post](https://x.com/0xMaxs/status/2132933211906822567)

---

### 🕐 14:00 UTC · @ylecun

> The internet can answer almost any question you type. The physical world never could. Until today, with Atlas Ask. Media

🔗 [View original post](https://x.com/ZMGreenb/status/2132838233574899758)

---

### 🕐 13:16 UTC · @ylecun

> 9.5M people just discovered JEPA overnight. I am glad to see this huge mindshare boost. I am excited by the potential of JEPA (and more generally about non LLM based architectures). It&apos;s definitely a path worth exploring. For many reasons, it&apos;s not only about the path to &quot;real human like intelligence&quot; whatever it means, or about better efficiency etc. Another big reason to explore seriously that path is Safety. Specialization is good for that. As well as simpler architectures, instead of giant black boxes that keep increasing in complexity over time, and makes it harder and harder to audit them / verify them. I am looking forward to see the results of the first production grade JEPA models. And it seems that the JEPA space is much more open source aligned. Maybe it wont stay like this and it&apos;s just because of the lack of commercial incentives so far. We&apos;ll see. But the strongest advocate of JEPA, Yann LeCun, is quite an open source maxi and fighting quite a lot against gatekeeping of intelligence. I disagree with him wrt the existential loss of control risks with frontier LLMs, but I am very much supportive about fighting concentration of power. If there is a path that has less natural tension between p(doom) and p(Orwell), there is immense value in exploring it seriously. Anyway, JEPA is cool, promising and exciting. For those interested and following me for a while you probably have noticed that I have been cooking many JEPA projects for the past year: - LeWorldModel in pure Rust, matching PyTorch to 1e-4 - JEPA building blocks in Rust - JEPA from scratch in 10 notebooks - a harness to benchmark world-model planning loops - WMCP: open specs so any planner can query any world model - plain-English constraints for planning, no LLM in the loop - a world model&apos;s surprise as an early verdict on robot rollouts - provable rollouts, checked on a CPU - federated JEPA training (Lensemble) - JEPAs where the actions are code edits (CodeLeWM) and DNA edits (GenoLeWM) Go JEPA!

🔗 [View original post](https://x.com/AbdelStark/status/2132827027065507883)

---

### 🕐 08:18 UTC · @ylecun

> If you pan a camera across a room, could AI predict what comes into view? It might predict that people are sitting in seats. Predicting exactly what each person looks like is a different problem. At our AI Frontiers Summit in Paris, Turing Award winner @ylecun, executive chairman of AMI Labs, used that example to explain the idea behind Joint Embedding Predictive Architecture (JEPA). By learning an abstract representation of a scene, a model can make predictions about its broader structure without having to predict every pixel. Watch in full: https://youtu.be/ZtYVXLhw778 #MBZUAI #WorldModels #JEPA #EurIPS2026 Media

🔗 [View original post](https://x.com/mbzuai/status/2132752196026736651)

---

### 🕐 06:12 UTC · @ylecun

> 一颗球滚到马路上，司机会想到孩子可能追出来，于是提前减速。而路边每片树叶怎么动，司机不需要预测。 这是杨立坤（Yann LeCun）用来解释世界模型的例子。他关心的是，AI 能不能从经验里学到这种判断，在行动之前先预判后果。 🟡GPT 有价值，但语言流畅只是智能的一部分。 杨立坤认可大语言模型在写作、知识检索和语言推理上的价值。他衡量机器智能时，还看四项能力：理解物理世界、维持长期记忆、推理和规划。尤其重要的是，遇到没见过的情况，系统能不能很快找到办法。 🟡机器需要从观察和行动中学习。 人和动物在与环境互动时，会逐渐学会物体怎么运动、自己的动作会带来什么变化。杨立坤提出的 JEPA 路线，希望机器也能从视频等数据中学习抽象表征，抓住可预测的变化，略过难以预判的细节。 🟡世界模型预测后果，规划器据此选择行动。 系统先推演几种做法各会带来什么结果，再按任务目标和安全约束挑出合适的行动顺序。在杨立坤和 Pascale Fung 的设想里，语言模型仍然负责沟通、检索和语言推理，世界模型与规划机制则为自主行动提供依据。 Media “我已经彻底解决了JEPA。一个新的时代——多模态时代——即将到来。我会开源。” 12月13日，孙俊涵发出了这条声明。他此前到底在研究什么？ GAIR SG于12月1日发布了他本人一场约40分钟的分享，讲的是INTACT、SADL，以及他对JEPA未来方向的判断。 🟡世界模型要会行动，不能每次都靠昂贵搜索。 他此前研究的JEPA世界模型，往往需要搜索大量候选动作，才能找到通往目标的方案。INTACT尝试把逆向求解学进模型，让它根据当前状态和目标直接给出动作，同时强化动作的目标导向。 🟡棘手的问题，是模型可能在内部悄悄“坍塌”。 在联合训练中，他们发…

🔗 [View original post](https://x.com/0xMaxs/status/2132720308599865749)

---

### 🕐 05:30 UTC · @ylecun

> Yann LeCun认为，我们之所以会被LLM蒙蔽，是因为他们善于操纵语言，而我们却将这种能力与智力联系起来 但语言流利并不代表智力水平高 自20世纪50年代以来，每一代人工智能专家都声称他们的技术是通往人类水平人工智能的捷径。但所有人都错了 Media

🔗 [View original post](https://x.com/Fred834567/status/2132709739268309055)

---

### 🕐 04:07 UTC · @ylecun

> 深度学习里有一个听起来很数学、细想却极其浪漫的前提：流形假说（Manifold Hypothesis） 如果只用一句话概括，它说的是：现实世界的数据虽然身处极其庞大的高维空间，但真正有意义的数据，全都蜷缩在一个极低维的光滑几何表面上 一张高清画面虽然身处数百万维的像素空间，但现实世界真正有意义的状态，全都蜷缩在一个极低维的光滑曲面上。之所以如此，是因为物理定律在暴力砍掉自由度——表面上是几百万个像素在变化，背后真正驱动世界的内在变量（位置、速度、受力、材质），可能只有寥寥几十个 JEPA 的利用了这个几何直觉。 JEPA 直接把观测映射到潜空间，沿着低维流形本身去预测未来。它不关心下一秒某片树叶偏了几个像素，只关心流形上真正决定演化的因果变量。不可预测的高维噪声被自然过滤，算力全部用来贴合世界底层的动力学结构 直接学习现实栖居的那张隐秘曲面，剥离噪音，在低维流形上自由行走

🔗 [View original post](https://x.com/staylucid9/status/2132688878448595083)

---

### 🕐 03:44 UTC · @ylecun

> Open weight models are free speech Open weight models are free speech

🔗 [View original post](https://x.com/TaliaRinger/status/2132683134470672391)

---

### 🕐 02:30 UTC · @ylecun

> I sat down with Hugging Face CEO @ClementDelangue to discuss open vs. closed source AI, the US–China race, and why the big AI labs are lobbying against open source. We also cover the OpenAI agent cyberattack on Hugging Face, how concentrated AI computing power is becoming, and why owning your own intelligence matters. YouTube: https://youtu.be/P3CZ583NtDc?si=7RQYSpp2l752CKrh Apple: https://podcasts.apple.com/us/podcast/nobody-is-talking-about-this-ai-risk-clement-delangue/id1434060078?i=1000807511929 Spotify: https://open.spotify.com/episode/65jj1BUFErGnREt4GGeOW6?si=WvFwdPlRSBqcENoLGDL1YA TIMESTAMPS: 0:00 - Intro 1:16 - Open vs. closed source AI 3:00 - Why China leads in open source AI 5:39 - Avoiding an AI war with China 7:39 - Do closed labs want open source to fail? 9:15 - Why local &amp; private AI matters 12:25 - OpenAI’s agents attacked Hugging Face 14:38 - When AI models override your system prompts 17:39 - Transparency &amp; AI virtue signaling 23:14 - Should open source AI require KYC? 24:52 - The danger of AI power concentration 28:14 - How Hugging Face works &amp; the Nvidia deal 31:35 - Clement’s personal AI stack 33:35 - How to support open source AI Media

🔗 [View original post](https://x.com/APompliano/status/2132664489229058249)

---

### 🕐 00:45 UTC · @ylecun

> Full video on &quot;Futurology and Berggruen Institute&quot; YouTube channel, https://www.youtube.com/watch?v=h1G0MHt6xH0

![Full video on &quot;Futurology and Berggruen Institute&quot; YouTube channel, https://www.youtube.com/watch?v=h1G0MHt6xH0](../../../../assets/images/2026/12/15/2132638017802076391-1.jpg)

🔗 [View original post](https://x.com/rohanpaul_ai/status/2132638017802076391)

---

### 🕐 00:45 UTC · @ylecun

> No AI will ever be neutral, so the only fix is diversity. - Yann LeCun ( @ylecun ) &quot;Every newspaper is going to have some bias in the way they talk about things. And so there is no fix for this. You&apos;re never going to have a completely neutral system. And so the only fix is diversity. You&apos;re not going to get diversity unless you have a free foundation model on top of which people can train diverse models.&quot; --- Full video on &quot;Futurology and Berggruen Institute&quot; YouTube channel, (link in comment) Media

🔗 [View original post](https://x.com/rohanpaul_ai/status/2132638017068102131)

---
