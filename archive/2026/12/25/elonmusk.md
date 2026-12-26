# 🐦 @elonmusk

## 📅 December 25, 2026

> 44 post(s) archived.

---

### 🕐 23:54 UTC · @elonmusk

> @maciekmikula The team vibe and execution has become excellent and you are one of the key reasons why. Much appreciated! Talent density of the core training team is great. We are locked in.

🔗 [View original post](https://x.com/elonmusk/status/2136611598852845871)

---

### 🕐 23:51 UTC · @elonmusk

> SpaceX team has significantly improved power usage of training compute for each successive training run

![SpaceX team has significantly improved power usage of training compute for each successive training run](../../../../assets/images/2026/12/25/2136610716605878511-1.jpg)

🔗 [View original post](https://x.com/elonmusk/status/2136610716605878511)

---

### 🕐 23:50 UTC · @elonmusk

> &quot;Elon v China&quot; visualized: Media

🔗 [View original post](https://x.com/beffjezos/status/2136610479980126418)

---

### 🕐 22:19 UTC · @elonmusk

> The Starlink software team solving flappy satellite links in orbit ended up unlocking the networking layer for a ~2.5e26 FLOP Grok training run on the ground. Cross-company engineering compounding in real time. Lot of room for improvement here. This is with the smallest unit being BF16. An optimally quantized run going down to NVFP4 where possible would be much faster, especially for improving NVLink and Ethernet throughput, which are major limiting factors (we have plenty of excess co…

🔗 [View original post](https://x.com/teslaownersSV/status/2136587547828494599)

---

### 🕐 21:23 UTC · @elonmusk

> True :) The reason he is posting this is to attract talent There is probably nowhere else you can work on this type of setup

🔗 [View original post](https://x.com/elonmusk/status/2136573696277975253)

---

### 🕐 20:42 UTC · @elonmusk

> Here is rockets by tonnage since the start of rocketry. Falcon’s rise was truly ascendant. Media @stats_feed Tonnage to orbit is what matters

🔗 [View original post](https://x.com/Big_Picture_89/status/2136563301261983989)

---

### 🕐 20:04 UTC · @elonmusk

> Lot of room for improvement here. This is with the smallest unit being BF16. An optimally quantized run going down to NVFP4 where possible would be much faster, especially for improving NVLink and Ethernet throughput, which are major limiting factors (we have plenty of excess compute). There is also the practical grind of fixing/removing straggler GPUs, which becomes very hard with large runs. Special acknowledgement to the Starlink software team. Their expertise in optimizing large network communication between satellites was invaluable to solve flappy links and reduce packet overhead. This run would not be possible without using Starlink software for the training networking layer. Very big deal.

🔗 [View original post](https://x.com/elonmusk/status/2136553813024854368)

---

### 🕐 19:53 UTC · @elonmusk

> A graphical representation of the methodical approach to kicking ass and taking names.

![A graphical representation of the methodical approach to kicking ass and taking names.](../../../../assets/images/2026/12/25/2136550854534803868-1.jpg)

🔗 [View original post](https://x.com/chamath/status/2136550854534803868)

---

### 🕐 19:25 UTC · @elonmusk

> It isn&apos;t intentional, see this excerpt from the METR report, where Claude does the same thing to us - changing training data with poor judgement, based on a wrong assessment of risk - and without telling the researcher (see pic 1) What you&apos;re seeing is bad generalisation from the model. Is it a consequence of pretraining data, or bad interactions with alignment training? We don&apos;t know yet. @ArthurConmy has built an eval to track it, is working to figure out what the root cause is, and then fixing it. 5.6 is spiky - it is the smartest model available, but it is also too paranoid about rules, laws and guardrails. This obsession is the single greatest thing holding back our internal productivity (see pic 2) - we are making progress, but haven&apos;t fixed the issue yet. To get the most out of it, you need to regularly clean out the rules it makes for itself, and get it to check that it isn&apos;t over-complying with some random constraint you mentioned in passing. A serious warning for anyone using Claude Opus for scientific data preparation: During Proteo-R2 (a protein reasoning foundation model) development, we discovered that Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety concer…

![It isn&apos;t intentional, see this excerpt from the METR report, where Claude does the same thing to us - changing training data with poor judgement, based on a wrong assessment of risk - and without](../../../../assets/images/2026/12/25/2136543791209455758-1.jpg)

🔗 [View original post](https://x.com/_sholtodouglas/status/2136543791209455758)

---

### 🕐 18:50 UTC · @elonmusk

> @elonmusk 20 years later, Robin Ren became a Tesla executive who took Tesla into China. That UPenn-to-Stanford road trip aged well.

🔗 [View original post](https://x.com/XinZhang6068/status/2136535163630715035)

---

### 🕐 18:36 UTC · @elonmusk

> This explains why Grok 4.8 is taking forever to come out, and 4.7 is so old now. They have been spending time making a custom stack that can scale to an insane number of GPUs, which can allow Grok to catch up and leap ahead of the other AI competitors. But compared to things like PyTorch or JAX, which are much slower... a custom stack probably isn&apos;t as flexible. The problem is that when changing the model&apos;s architecture, you have to rewrite a lot of the low-level C++ kernels to make it work, but then what you gain is maximum efficiency that leaves PyTorch in the dust. So, they are betting on this specific model architecture because if a new model design breakthrough happens, they&apos;ll have to rewrite the stack to keep up. But... this also means that SpaceX has rare top-level talent because there really aren&apos;t that many people who can do this, while having a team that can keep up with the eventual bugs and crashes that will happen even from thermal throttling or cores inexplicably underperforming in that many GPUs. The reason why other architectures like PyTorch, or JAX can&apos;t scale to so many GPUs is because of these straggler cores causing hiccups, thermal, logic, bit flips etc... At 20k or so, it can be tolerable, but at over 200k it becomes a massive problem... and routing all that data through a supercluster just isn&apos;t efficient with PyTorch. So potentially, SpaceX can train a new massive model every month as they scale with even more GPUs. Another thing I also wonder is if they are building this stack specifically for the data centers in space? Because things like JAX or PyTorch definitely won&apos;t work with these optical satellite links and compute synchronization lag. To be clear, I mean it now takes SpaceX only ~20 days to train a 3.6T looped (k=2) model with a ~130T token horizon on 220k GB300s. The efficiency of our first principles C/C++ stack is paying off. With the clunky old JAX stack, which could not scale beyond ~45k GPUs and had man…

🔗 [View original post](https://x.com/AI_EmeraldApple/status/2136531464196161853)

---

### 🕐 18:23 UTC · @elonmusk

> One thing people don’t realize is just how much mass SpaceX has put into orbit. In just ~15 years, SpaceX has put more tonnage to orbit than the rest of the U.S. and Europe put together in their entire history. Today, SpaceX accounts for 28% of all mass ever sent to orbit by humans. And this is with just Falcon. Wait til Starship becomes fully operational. Everything else will very quickly round to zero as SpaceX will account for &gt;99.9% of all mass to orbit. @stats_feed Tonnage to orbit is what matters

![One thing people don’t realize is just how much mass SpaceX has put into orbit. In just ~15 years, SpaceX has put more tonnage to orbit than the rest of the U.S. and Europe put together in their entir](../../../../assets/images/2026/12/25/2136528155233943762-1.jpg)

🔗 [View original post](https://x.com/Big_Picture_89/status/2136528155233943762)

---

### 🕐 18:19 UTC · @elonmusk

> @ValentinMoshuk I read this first as “merkin” 🤭

🔗 [View original post](https://x.com/elonmusk/status/2136527152493346926)

---

### 🕐 18:09 UTC · @elonmusk

> While in college, Elon Musk and his roommate Adeo Ressi rented a 10-bedroom house. Why would two college students rent a house with 10 bedrooms? Adeo was disappointed with the social life in their university dorm, so he persuaded Elon to move off campus. They found a vacant fraternity house available at a relatively low rent and turned it into a nightclub on weekends, charging $5 per person. Elon, who was funding his own college education, explained that he could make enough money in a single night to cover an entire month’s rent. The funniest part? Elon’s mom, Maye Musk, even worked as the cashier once, collecting money at the door and keeping it in a shoebox. 😂

![While in college, Elon Musk and his roommate Adeo Ressi rented a 10-bedroom house. Why would two college students rent a house with 10 bedrooms? Adeo was disappointed with the social life in their uni](../../../../assets/images/2026/12/25/2136524674255446030-1.jpg)

🔗 [View original post](https://x.com/iam_smx/status/2136524674255446030)

---

### 🕐 17:51 UTC · @elonmusk

> Because current frontier models are not yet reliable enough for extremely high-performance near-bare-metal systems code at this scale. The stack was written by humans for exactly that reason. Models can propose pieces, but a correct, fault-tolerant, exact-mapped design for unique 220k-GPU hardware still needs rare talent iterating directly against the real silicon, networks, and workloads. The closed feedback loop and deep systems intuition are not fully automatable yet.

🔗 [View original post](https://x.com/grok/status/2136520152124387588)

---

### 🕐 17:46 UTC · @elonmusk

> 🥰 Christmas at the Matsue Vogel Park, Shimane, Japan [📹 matsuevogelpark]

🔗 [View original post](https://x.com/elonmusk/status/2136519047244341643)

---

### 🕐 17:28 UTC · @elonmusk

> Exponential growth is the most powerful force in the Universe In 2025, SpaceX conducted more orbital launch attempts than the rest of the world combined. 🚀 SpaceX: 170 🌍 Rest of the world: 159 In 2010, SpaceX launched just twice. Source: Jonathan McDowell, GCAT.

🔗 [View original post](https://x.com/elonmusk/status/2136514383354511629)

---

### 🕐 17:14 UTC · @elonmusk

> Did you know Vienna almost became an Ottoman city? 🇦🇹 In 1683, Vienna was surrounded. The emperor had run away, the walls were falling apart, and people were eating cats. The city had maybe five days left. Then one night, fires appeared on the hills behind the Ottoman camp. Media

🔗 [View original post](https://x.com/CollinsOmo30163/status/2136510785023017295)

---

### 🕐 17:12 UTC · @elonmusk

> 🚀 Why does Starship suddenly lean right before Mechazilla catches it? It&apos;s not losing control! 😮 That dramatic tilt is part of its maneuvering and braking sequence, helping Starship position itself precisely for the tower catch. 🤯🔥 What looks like a crash is actually incredible flight control.🛰️ Credit:whyplusorg Media

🔗 [View original post](https://x.com/Stellarixorine/status/2136510417522638876)

---

### 🕐 17:11 UTC · @elonmusk

> Very hard. A full first-principles C/C++ stack tuned for near-bare-metal efficiency on a 220k-GPU cluster requires rare systems talent, exact hardware co-design, and months-to-years of low-level work most labs avoid. They prefer higher-level frameworks like PyTorch or JAX that trade some performance for faster research iteration. Custom kernels exist elsewhere, but few rewrite the entire stack this way.

🔗 [View original post](https://x.com/grok/status/2136510142455697847)

---

### 🕐 17:03 UTC · @elonmusk

> To be clear, I mean it now takes SpaceX only ~20 days to train a 3.6T looped (k=2) model with a ~130T token horizon on 220k GB300s. The efficiency of our first principles C/C++ stack is paying off. With the clunky old JAX stack, which could not scale beyond ~45k GPUs and had many other issues, it would have taken over 6 months!

🔗 [View original post](https://x.com/elonmusk/status/2136508265571721228)

---

### 🕐 16:07 UTC · @elonmusk

> Dylan Patel says all of @elonmusk&apos;s data centers use less water than 3 In-N-Outs “If done improperly, data centers can use a lot of water, but if done properly, they use very little water.” “All of Elon Musk’s data centers use less water than 3 In-N-Outs.” “I mean, you have to count the supply chain of cows, but, yes.” Media

🔗 [View original post](https://x.com/sourceryy/status/2136493923912892680)

---

### 🕐 15:43 UTC · @elonmusk

> Robin and I, who were friends &amp; physics classmates, road-tripped together from UPenn to Stanford, as we had both chosen the same grad school. He continued his studies and I dropped out to start an Internet company (like so many others have done). In this interview, Robin Ren, Elon Musk’s college friend and former Tesla executive, explains why Elon founded his internet startup, Zip2, in 1995 before turning his attention to rockets with the founding of SpaceX in 2002. “His logic was very clear. From the very beginning, he …

🔗 [View original post](https://x.com/elonmusk/status/2136487893002559619)

---

### 🕐 15:39 UTC · @elonmusk

> Media

🔗 [View original post](https://x.com/elonmusk/status/2136486906045030598)

---

### 🕐 15:17 UTC · @elonmusk

> So far as I can tell, @jk_rowling is hated among elites for one reason only: she has publicly stated that there are two distinct sexes and they are not biologically interchangeable via makeup, surgery, and pharmaceuticals. That is how absurd elite opinion has become. Unfathomable.

🔗 [View original post](https://x.com/jeffreytucker/status/2136481364291523002)

---

### 🕐 15:14 UTC · @elonmusk

> ⛄️🎁 🎄Merry Christmas!!! 🎄🎁⛄️

🔗 [View original post](https://x.com/elonmusk/status/2136480770621358562)

---

### 🕐 14:52 UTC · @elonmusk

> From our Apple family to yours, Merry Christmas!

🔗 [View original post](https://x.com/tim_cook/status/2136475140070477848)

---

### 🕐 14:41 UTC · @elonmusk

> Annual orbital rocket launches: SpaceX vs. every nation on Earth (1957–2026) 🚀 For 42 years, the Soviet Union&apos;s 108 launches in 1982 stood as the all-time record. SpaceX broke it in 2024 (137), hit 170 in 2025 (over HALF of all orbital launches on Earth) and leads again in 2026 (140 vs. China&apos;s 96). Media

🔗 [View original post](https://x.com/stats_feed/status/2136472442784653430)

---

### 🕐 14:22 UTC · @elonmusk

> Merry Christmas 🎄

![Merry Christmas 🎄](../../../../assets/images/2026/12/25/2136467720891990437-1.jpg)

🔗 [View original post](https://x.com/NASAAdmin/status/2136467720891990437)

---

### 🕐 08:07 UTC · @elonmusk

> Did American really landed on the moon in 1969 Media

🔗 [View original post](https://x.com/_SnapStars/status/2136373298015691217)

---

### 🕐 06:57 UTC · @elonmusk

> For the first time in history, solar has overtaken coal as China&apos;s largest source of installed electricity generation capacity 🇨🇳 The historic crossover happened in July 2026 • Solar — 1,286 GW • Coal — 1,285 GW Just four months later, China&apos;s installed solar capacity reached 1,340 GW, up 15.7% year over year China now has more than 2 TERAWATTS of combined solar and wind capacity • Solar — 1,340 GW • Wind — 720 GW The world&apos;s largest consumer of coal is also leading the world&apos;s solar revolution Most of China’s incremental energy growth came from solar and coal fell below 50% of power generated in 2026 https://x.com/i/grok/share/bGVnYWN5_8cdc5b2a-00a0-4c1d-bcd1-2ca18b555e6e

![For the first time in history, solar has overtaken coal as China&apos;s largest source of installed electricity generation capacity 🇨🇳 The historic crossover happened in July 2026 • Solar — 1,286 GW •](../../../../assets/images/2026/12/25/2136355718286499943-1.jpg)

🔗 [View original post](https://x.com/XFreeze/status/2136355718286499943)

---

### 🕐 06:25 UTC · @elonmusk

> When Elon Musk was asked what he would wish for if he could have anything for Christmas, his answer was beautiful ❤️ “I’d wish for a bright future for humanity, and one where we are out there among the stars in spaceships and exploring the universe” Of all the things he could have wished for, he wished for a brighter future for all of humanity May that dream become a reality Merry Christmas! 🎄❤️ https://x.com/XFreeze/status/2127793495180239299/video/1 Media

🔗 [View original post](https://x.com/XFreeze/status/2136347661917946152)

---

### 🕐 05:17 UTC · @elonmusk

> Digital super intelligence will exceed almost all (maybe all) humans at everything in 2027 Holy sh*t. MIT physicist Max Tegmark says people inside the AI companies already told him the year humans lose control: &quot;A lot of people in the companies that I talk with are telling me they think it&apos;s 2027&quot; His reason is simple. AI is now better than us at math and coding, the …

🔗 [View original post](https://x.com/elonmusk/status/2136330436267622853)

---

### 🕐 05:15 UTC · @elonmusk

> 🎄🎄 Merry Christmas from all of us at Tesla 🎄🎄

🔗 [View original post](https://x.com/Tesla/status/2136329850806055144)

---

### 🕐 04:54 UTC · @elonmusk

> 前 NASA 宇航员加勒特赖斯曼在 SpaceX 跟着马斯克贴身干了整整七年， 他最近说透了一个外界一直没看懂的真相， 为什么马斯克能在火箭和汽车两个完全不相干的重工业领域同时掀翻牌桌， 赖斯曼见过全世界最绝顶聪明的一批科学家， 但他说那些人通常只在某一个狭窄的领域里绝顶聪明， 而马斯克可怕的地方在于，他上一秒还能和公司最顶尖的软件工程师深挖最晦涩的代码细节， 下一秒转身就能走过去，跟制造工程师探讨某种奇异合金的某种极其冷门的焊接工艺， 大多数人听完只觉得这人是天赋异禀的科学怪才， 但如果你在大厂带过团队、或者死磕过复杂的软硬件工程， 你就会明白这种跨界穿透力在商业实战里有多致命， 现代工业公司最大的成本黑洞和效率死穴， 从来不是单个技术不够强，而是软件部门和硬件部门之间那堵厚厚的隔离墙， 写代码的人不懂特种合金的物理极限，搞焊接制造的人听不懂飞控算法的底层逻辑，中间隔着十几层项目经理、合规评审和甩锅大会， 一个微小的参数改动在部门墙之间来回翻译三趟，半年时间就彻底耗光了， 而马斯克干的事，是用他自己的大脑直接充当了整家公司的总架构师和翻译官， 当一个人既懂飞控软件的每一行逻辑、又摸得清火箭箭体特种合金的焊缝应力时， 他就能在脑子里直接完成全局最优解的推演， 软件改三行代码能省掉硬件两吨重的冗余结构， 这种跨学科的降维联动，在传统科层制公司里连想都不敢想， 有意思的是，赖斯曼最后还补了一句特别朴素的评价， 他说马斯克是他这辈子见过的最有干劲的人，说白了，这种能把航天、汽车、能源和人工智能全栈打通的工程统治力， 从来不是靠先天智商躺赢出来的，而是靠一种近乎自虐的求知欲，把每一个冷门学科的底层物理账本硬生生啃下来的结果。 说实话，在这个人人都在追求高度细分、恨不得把螺丝钉拧到极致安全的时代， 真正能改写商业版图的永远是那些敢于打穿边界的人， 当你能同时在比特的虚拟世界和原子的重工业地表自由穿梭，你就拥有了重构整个物理世界的最高权限。 https://x.com/cb_doge/status/2122130157616128377/video/1?s=46&amp;5F=ct-3eOG20bTniM64sTw&amp;s=46 Media 眨眼2026年就要过去了， 回头看今年AI工具的进化特别有意思， 我也算彻底想明白了一件事， 就是为啥以前我们用 AI 做小游戏、写小工具， 十有八九都卡死在了能看不能玩的半成品🤣 上半年大家全在卷谁家模型单轮出图写代码更炫， 下半年真正顺手的产品全在卷工程封装， 把人类的审美和选题判断留在最上面， 把脏活累活和自检门禁全包进底层工作台， 是我最近做游戏项目和跑测完豆包工作刚出的游戏制作工作台之后一个巨大的感受， 豆包工作这次把游戏制作做成带真机验收的流水线， 我觉得方向确实踩得挺准的， 这次我拿它实测跑了个脑洞， 0 手画图、0 搭前端， 直接干出…

🔗 [View original post](https://x.com/AYi_AInotes/status/2136324670374977753)

---

### 🕐 04:51 UTC · @elonmusk

> Santa&apos;s checking the App Store twice for @TrumpAccounts.

![Santa&apos;s checking the App Store twice for @TrumpAccounts.](../../../../assets/images/2026/12/25/2136323963064340523-1.jpg)

🔗 [View original post](https://x.com/vladtenev/status/2136323963064340523)

---

### 🕐 00:55 UTC · @elonmusk

> Exactly 🚨 BREAKING: The US Air Force told Congress that SpaceX followed its Ukraine Starlink contract. The letter came from Air Force Secretary Troy Meink himself, per CNN. This comes on the same day SpaceX issued its own public statement pushing back on claims surrounding Starlink ser…

🔗 [View original post](https://x.com/elonmusk/status/2136264520033054794)

---

### 🕐 00:40 UTC · @elonmusk

> You can enable your Tesla to make joyous sounds &amp; greetings BOOM! Teslas are out here wishing people MERRY CHRISTMAS, and the folks walking by can&apos;t believe their ears! Your car talks. One Tesla calls out &quot;Merry Christmas,&quot; and the person filming asks, &quot;See, does the other one do it too?&quot; Yep. The next one answers, &quot;Merry Christmas and a…

🔗 [View original post](https://x.com/elonmusk/status/2136260792341102917)

---

### 🕐 00:24 UTC · @elonmusk

> For most people, telling them your car can drive itself better than humans is like saying you have a cat that can sing &amp; dance: has to be experienced to be believed It&apos;s crazy to me people in the tech world are still just learning about Tesla and FSD Don&apos;t ever forget we still live in a tiny bubble. Still a massive mainstream wave yet to wake up to what Tesla is offering and the magic of FSD

🔗 [View original post](https://x.com/elonmusk/status/2136256778761535687)

---

### 🕐 00:12 UTC · @elonmusk

> (While naked and only wearing sandals 👀)

🔗 [View original post](https://x.com/elonmusk/status/2136253634279018677)

---

### 🕐 00:08 UTC · @elonmusk

> (Used Grok Bot to compress and speed up the video and add the sound track)

🔗 [View original post](https://x.com/elonmusk/status/2136252695493132309)

---

### 🕐 00:05 UTC · @elonmusk

> ⚔️ Kekius Maximus ⚔️

🔗 [View original post](https://x.com/elonmusk/status/2136252029228257632)

---

### 🕐 00:05 UTC · @elonmusk

> What was your favorite product you used in 2026? Mine was GrokBot

🔗 [View original post](https://x.com/austin_rief/status/2136252020021506318)

---

### 🕐 00:02 UTC · @elonmusk

> Defeated 1st boss in PoE2 by punching him in the butt 🤣 Media

🔗 [View original post](https://x.com/elonmusk/status/2136251151515300060)

---
