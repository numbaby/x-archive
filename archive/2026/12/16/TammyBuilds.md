# 🐦 @TammyBuilds

## 📅 December 16, 2026

> 2 post(s) archived.

---

### 🕐 13:45 UTC · @TammyBuilds

> https://github.com/PopostAI/popost 仓库地址

![https://github.com/PopostAI/popost 仓库地址](../../../../assets/images/2026/12/16/2133196769852789025-1.jpg)

🔗 [View original post](https://x.com/TammyBuilds/status/2133196769852789025)

---

### 🕐 13:45 UTC · @TammyBuilds

> 没开剪辑软件，一分钱没花，我今天用代码自动跑出了一条 30 秒的竖屏中文短视频。 以前做这种带动画和配音的讲解视频，最磨人的就两件事：自己剪太耗时间，拿 AI 生成视频又像抽卡，画面动不动就糊，改一个字还得整条重来。 跑完今天这一条，我最大的感受是：用代码做视频，终于把「抽卡碰运气」变成了「像改文档一样改视频」。模板一旦定好，以后换个链接就能出新片，一个人做内容可以把时间省下来想选题和观点。 怎么用（完整 SOP，装好后直接指挥 AI 出片）： 第一步：安装并接入 AI 工具 终端运行：npm install -g popost &amp;&amp; popost install 它会自动把 Skill 装进你的 AI 编程工具（Claude Code / Antigravity 等）。 第二步：直接给 AI 下这句指令出片 用 popost 给 [GitHub 仓库链接] 做一条 30 秒 9:16 竖屏中文短视频，带中文口播和字幕，用本地 HTML+GSAP 免费渲染，不花付费额度，导完抽帧验收。 发完这句，AI 会在后台自动跑完 5 步： 1. popost video doctor 查本地渲染环境。 2. popost video source 扒仓库官方 Logo、配色和页面截图。 3. 写 5 个网页动画镜头，配本地中文口播和对齐字幕（避坑：装中文字体报错别死磕，让它直接用电脑自带微软雅黑）。 4. popost video preflight 查错、popost video render 出片，再跑 popost video look --unseen 自动截 5 张分镜图验收。我这次靠这步揪出 3 处字幕多挂孤字，改成单行重导，没动的镜头直接吃缓存。 5. 想手调细节，跑 popost video preview --edit . 开本地预览，还能一键导剪映草稿。 下面这条 30 秒成片就是这套 SOP 直接跑出来的。 Media

🔗 [View original post](https://x.com/TammyBuilds/status/2133196766858113388)

---
