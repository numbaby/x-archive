# 🐦 @ylecun

## 📅 December 18, 2026

> 5 post(s) archived.

---

### 🕐 18:52 UTC · @ylecun

> Too many people are RTing and discussing this paper, apparently without opening it, so I have to respond. You can make ANY lossy representation look useless by constructing a downstream task around the information it discards. 28 pages, Lean 4 verification, ZERO training experiments. https://arxiv.org/abs/2612.26987 The construction is simple. Take two independent variables, make one slightly more predictable than the other, constrain the embedding to one dimension, and evaluate exclusively on the less predictable variable. The paper proves that every global optimum discards that variable. The mathematical result is correct, but the gap between what is formally established and what is being inferred about JEPAs is substantial. The evaluation also misses a fundamental motivation behind general-purpose representations and world models: generalization across a space of downstream tasks. Evaluating a representation on a single, deliberately misaligned task tells us very little about its overall utility. See e.g. https://openreview.net/pdf?id=NhYAjAAdQT https://arxiv.org/abs/2507.09871 This is a beautiful example of what I think will become increasingly common in research. With AI assisting mathematical derivations and Lean 4 verifying proofs, producing mathematically correct theorems is becoming increasingly easy. The real challenge is formulating conjectures whose resolution actually teaches us something nontrivial about the problem we care about. Mathematical correctness and scientific relevance are two very different things.

![Too many people are RTing and discussing this paper, apparently without opening it, so I have to respond. You can make ANY lossy representation look useless by constructing a downstream task around th](../../../../assets/images/2026/09/16/2100234069543940320-1.jpg)

🔗 [View original post](https://x.com/randall_balestr/status/2133998738184011891)

---

### 🕐 16:26 UTC · @ylecun

> 🚨 @ClemDelangue: &quot;There&apos;s always been a lot of lobbying, political lobbying from the frontier labs, but also from other Big Tech against open source AI.&quot; &quot;Dario has been vocal about what he thinks about open source AI.&quot; America innovation wins when open source thrives. Media

🔗 [View original post](https://x.com/innovationcncl/status/2133962027068727764)

---

### 🕐 14:30 UTC · @ylecun

> 整理了AI三巨头之一杨立昆（Yann LeCun）的人生经历，发现很多有意思的细节。 这些照片中，第一张拍在他满26岁的那个夏天，最后一张拍于今年12月12日，他66岁。 有意思的是，两张照片里都有机器学习专家迈克尔·乔丹（ Michael I. Jordan）。 中间还有一张更有趣的照片。1993年，耶路撒冷老城，一群科学家在罗马主题晚宴上演了场“决斗”。杨立昆戴着头盔举盾，乔丹拿着弯刀朝他刺过去。 33年后，两个人在巴黎又当面杠上了。这次争的是，AI做决策时，光追求最优解到底够不够。 &gt; 1960年7月8日，杨立昆出生在法国巴黎北郊的Soisy-sous-Montmorency。父亲是航空工程师，爱做航模。 1968年法国大罢工，父亲待在家里，给车和船做起了遥控装置。 &gt; 他小时候想当古生物学家，好奇人类的智能究竟是怎么演化出来的。跟家人在巴黎看了《2001太空漫游》，又迷上了电影里那台会说话的计算机HAL 9000。 &gt; 1978年，进入巴黎高等电子与电工技术工程师学院（ESIEE Paris），学集成电路设计和应用数学。 &gt; 1980年，读到乔姆斯基和皮亚杰关于儿童如何学会语言的辩论，第一次听说感知器。每周三下午没课，他就去法国国家信息与自动化研究所的图书馆翻论文。 &gt; 1983年拿到工程师文凭。次年，在巴黎第六大学取得人工智能与模式识别方向的研究文凭，还去施乐帕克研究中心实习了一个月。 &gt; 1985年2月，24岁的杨立昆在法国莱苏什介绍了自己训练多层神经网络的方法。当时他还不知道，辛顿也在做类似的研究。 同年6月，辛顿在巴黎做完报告，身边围了近50个人。杨立昆想上去搭话，挤不进去。突然听见辛顿问主办方，认不认识一个叫杨立昆的人。原来辛顿已经读过他的法文论文。 &gt; 1986年，辛顿邀他到卡内基·梅隆大学参加暑校，两人和乔丹组了个研究小组。为什么拉上乔丹？杨立昆在自传里说，因为乔丹的法语比自己的英语好。 一天吃晚饭，大家开了瓶杨立昆带来的波尔多红酒。辛顿说自己明年要去多伦多大学，问他愿不愿意一起去。 &gt; 1987年6月，杨立昆拄着拐杖完成了计算机博士答辩。两个月前，为了试验沙滩帆船的新推进方式，他把脚踝弄伤了。 那年夏天，他带着妻子和一岁的孩子去了多伦多，跟辛顿做博士后。 年底，他在麦吉尔大学做报告。台下一名硕士生追着问，怎样改造神经网络，才能处理语音和文字这样的序列？杨立昆记住了他的名字，约书亚·本吉奥。 &gt; 1988年10月，加入美国贝尔实验室。受日本学者福岛邦彦的新认知机（Neocognitron）启发，杨立昆和同事用反向传播训练卷积神经网络。 &gt; 1989年，他们拿美国邮政提供的手写邮编做实验。数字“2”写在格子左边还是右边，机器都可以用同一套参数去找那道弧线。这就是卷积网络里的权重共享。 &gt; 1993年，他和同事用两个共享参数的网络，分别提取两次签名的特征，再比较两者有多像。这是孪生神经网络的早期应用。 &gt; 1996年，出任AT&amp;T实验室图像处理研究部负责人。6月起，他们参与开发的支票金额识别系统在美国多家银行投入使用，每天读数百万张支票。 &gt; 1998年，杨立昆和Léon Bottou、本吉奥、Patrick Haffner发表论文，详细介绍了LeNet-5。很多人入门深度学习时跑的第一个数据集MNIST，6万张训练图、1万张测试图，也写在这篇论文里。 同年，他还参与开发了DjVu。以前在网上下过老书扫描版的朋友，应该对这个文件后缀有印象。 &gt; 2002年转入NEC研究院，次年到纽约大学库朗研究所当教授。他和同事给一辆越野小车装上摄像头，记录人看到什么路况、怎么打方向，再让神经网络学着开。这个项目叫DAVE。 &gt; 2004年，辛顿牵头的加拿大高等研究院神经计算项目启动，杨立昆和本吉奥都参与其中。2006年，他又和同事写了篇能量模型教程，讲怎样让机器从多个可能的答案里选出更合理的那个。 &gt; 2012年，AlexNet拿下ImageNet冠军，Top-5错误率15.3%，第二名26.2%。论文上有三个名字，Alex Krizhevsky、Ilya Sutskever和辛顿。 研究了二十多年卷积网络的杨立昆，心情有点复杂。他后来跟《麻省理工科技评论》说，从某种程度上说，这项成果本该出自自己的实验室。 &gt; 2013年，出任纽约大学数据科学中心首任主任，和本吉奥共同主持首届ICLR。12月，加入Facebook，创办人工智能研究院FAIR，同时保留纽约大学教职。 &gt; 2015年，杨立昆、本吉奥和辛顿在《自然》发表综述《深度学习》。11月，杨立昆在台上给一款应用看了张照片。猫在闻什么？香蕉。香蕉什么颜色？绿色。应用都答对了。 &gt; 2016年2月，杨立昆在法兰西公学院发表就职演讲，主题是深度学习如何改变人工智能。 &gt; 2017年7月4日，他到上海交大演讲，第一张PPT先给自己正了个名。中文就叫“杨立昆”。同年，他当选美国国家工程院院士。 &gt; 2018年，杨立昆转任Facebook首席AI科学家。 &gt; 2019年6月15日，旧金山。杨立昆、辛顿、本吉奥一起领走了2018年度图灵奖。当年挤在人群外的博士生、台上的主讲人、在麦吉尔大学追着提问的硕士生，站到了一起。 &gt; 2020年，他在印度讲自监督学习。机器能不能直接从看到、听到的东西里学习，少依赖人给它标答案？ &gt; 2021年，当选美国国家科学院院士，次年当选法国科学院外籍院士。 &gt; 2022年6月，杨立昆发表《通往自主机器智能之路》，提出联合嵌入预测架构JEPA。他一直觉得，光靠预测下一个词，机器很难学会预判自己一个动作会给现实世界带来什么变化。 机器人把水杯往桌沿推，得能预判再推一点杯子就会掉下去，水会洒。至于每滴水往哪儿飞，用不着全部算出来。他想让机器学会分辨，哪些细节可以忽略，哪些后果必须提前想到。 &gt; 2023年，Meta团队公布I-JEPA，让模型根据图片可见的部分，预测被遮住部分的特征。2024年，V-JEPA把这个办法用到了视频上。 &gt; 2025年6月，团队公布V-JEPA 2。他们先用超过100万小时的互联网视频做预训练，再用不到62小时的机器人视频训练动作预测模型。在两间新实验室里，机械臂能对照目标图片，规划怎样抓取和摆放物品。 &gt; 2025年底，杨立昆离开工作了12年的Meta，联合创办AMI Labs，自己担任执行董事长，CEO由Alex LeBrun出任。 &gt; 2026年3月10日，AMI Labs宣布完成10.3亿美元融资，押注世界模型。8月，杨立昆又和Shaun Johnson、Oriol Vinyals一起推出投资基金224 Ventures。 &gt; 2026年12月12日，巴黎。杨立昆说，自己做视频预测做了20年，头15年大部分时候都在失败。 翻回第一张合影，杨立昆在自传里提到，那年暑校野餐，乔丹抱着吉他，给大家唱了一首法国歌手乔治·布拉桑的歌。 年轻时认识的朋友，过了40年，还能坐在你旁边，当着一屋子人，一起争论AI发展路线，或许这是那一代AI学者的“浪漫”。 把镜头慢慢转向礼堂另一侧。AI 有线索推测房间大致怎么延伸，至于还没入镜的人长什么样，画面里就没有足够的信息了。杨立昆用这个例子解释，为什么他想让 AI 在「表征空间」里学习预测。 这是他在苏黎世联邦理工讲世界模型和 JEPA 的一场完整讲座。约 59 分钟，主线可以从六个问题看起。 1. 为什么要从现实中学？ 人和动物遇到新情况时，往往用很少的试错就能适应。他以婴儿从观察中形成对物体恒存和重力的预期为例，说明视觉经验里包含大量物理信息。他希望 AI 能从连续的感知信号和交互中学到这些规律。 2. 世界模型怎么用于规划？ 给模型一个当前状态和几组候选动…

![整理了AI三巨头之一杨立昆（Yann LeCun）的人生经历，发现很多有意思的细节。 这些照片中，第一张拍在他满26岁的那个夏天，最后一张拍于今年12月12日，他66岁。 有意思的是，两张照片里都有机器学习专家迈克尔·乔丹（ Michael I. Jordan）。 中间还有一张更有趣的照片。1993年，耶路撒冷老城，一群科学家在罗马主题晚宴上演了场“决斗”。杨立昆戴着头盔举盾，乔丹拿着弯刀朝他刺过](../../../../assets/images/2026/12/18/2133932962286845973-1.jpg)

🔗 [View original post](https://x.com/0xMaxs/status/2133932962286845973)

---

### 🕐 08:27 UTC · @ylecun

> If you&apos;re feeling down about ICLR results, remember that in 2012, @ylecun withdrew a paper from CVPR and emailed the program chair: &quot;The scores are so low, and the reviews so ridiculous, that I don’t know how to begin writing a rebuttal without insulting the reviewers.&quot; he even said he&apos;s giving up on CV conferences. Then the paper was accepted at ICML that same year. So just keep up the good work because it can really happen to anyone Full email and reviews: https://cwyalpha.wordpress.com/2012/02/14/thought-this-was-cool-cvpr2012%E6%9C%80%E5%8B%87%E7%8C%9B%E7%9A%84rebuttal/ Guardian Article mentioning it from the chair POV: https://www.theguardian.com/news/ng-interactive/2025/sep/16/song-chun-zhu-why-one-of-the-worlds-most-brilliant-ai-scientists-left-the-us-for-china The paper: https://arxiv.org/abs/1202.2160

![If you&apos;re feeling down about ICLR results, remember that in 2012, @ylecun withdrew a paper from CVPR and emailed the program chair: &quot;The scores are so low, and the reviews so ridiculous, tha](../../../../assets/images/2026/12/18/2133841527851864098-1.png)

🔗 [View original post](https://x.com/SimonGoodman_/status/2133841527851864098)

---

### 🕐 00:35 UTC · @ylecun

> Over 350 JEPA papers dropped in 2026 – it&apos;a 5x more than all previous years combined since 2022. Driven heavily by @ylecun, @randall_balestr, and the broader world-model community, here are the breakthroughs that actually pushed JEPA forward: ▪️ LeJEPA replaced fragile heuristics with SIGReg ▪️ LeWorldModel plans 48x faster from raw pixels ▪️ H-JEPA for hierarchical subgoals ▪️ LeHami uses 1830s Hamiltonian physics for 64% higher accuracy ▪️ AdaJEPA updates weights on the fly ▪️ Slow SVReg for city mapping without GPS ▪️ Counterfactual World Models introduced &quot;what if&quot; residual reuse ▪️ VLA-JEPA hits 97.2% robot success on &lt;1% data ▪️ RoboJEPA scales predictors to 8B params for 12 robots ▪️ DeepJEPA uses extra compute passes at moments of contact ▪️ JEPA-Anything expands prediction to bio, molecules &amp; weather ▪️ V-JEPA 2.1 adds dense loss for fine spatial geometry We put together a full-year guide on JEPA: the 2026 boom, what sparked it, a breakdown of each remarkable model, and what 2026 leaves for 2027: https://www.turingpost.com/p/jepa-world-models-2026

![Over 350 JEPA papers dropped in 2026 – it&apos;a 5x more than all previous years combined since 2022. Driven heavily by @ylecun, @randall_balestr, and the broader world-model community, here are the b](../../../../assets/images/2026/12/18/2133722878369788343-1.jpg)

🔗 [View original post](https://x.com/TheTuringPost/status/2133722878369788343)

---
