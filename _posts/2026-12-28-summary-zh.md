---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 67 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [Rust 开源微信客户端 agent-wechat 提供 CLI、API 与 AI 代理接口](#item-tech-news-1) ⭐️ 7.0/10
2. [英伟达 AI 芯片占全球 EUV 产能升至 6–9%](#item-tech-news-2) ⭐️ 7.0/10
3. [CVERC 通报针对 AI 开发环境的 Windows 木马](#item-tech-news-3) ⭐️ 7.0/10

**国际新闻**
1. [美国打击哈瓦那后，半岛电视台图解古巴](#item-world-news-1) ⭐️ 8.0/10
2. [特朗普称美国打击古巴军事设施](#item-world-news-2) ⭐️ 8.0/10
3. [克宫谴责美国打击古巴为“无端”](#item-world-news-3) ⭐️ 7.0/10
4. [台湾驳斥特朗普称台湾属于中国](#item-world-news-4) ⭐️ 7.0/10
5. [也门战事升级：消费萎缩，企业受冲击](#item-world-news-5) ⭐️ 6.0/10
6. [美国打击后古巴上空出现烟雾和爆炸声](#item-world-news-6) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Rust 开源微信客户端 agent-wechat 提供 CLI、API 与 AI 代理接口](https://github.com/thisnick/agent-wechat) ⭐️ 7.0/10

GitHub 每日趋势榜收录了 thisnick/agent-wechat，这是一个用 Rust 编写的开源微信客户端替代方案，面向桌面、CLI、API 和 AI 代理（OpenClaw）场景。仓库当前显示 2,834 个星标，其中 1,183 个来自当天。所给条目未提供版本、维护状态、安全审计或合规说明，因此目前只能确认其定位和热度，不能据此判断实际可用性。

github · thisnick · 12月28日 11:41

**「背景」** 项目 GitHub 页面称，agent-wechat 以 Rust 直接与微信通信，不依赖 GUI 点击、无障碍抓取、VNC 容器或 Windows DLL/内存钩子。其文档还称，用户可在服务器上运行微信账号而无需安装微信应用，并通过命令行或 HTTP API 读取聊天、发送消息和文件。

**「影响」** 开发者可将 CLI、API 和 AI 代理接口用于微信自动化集成，但所给条目未提供维护状态、安全审计或合规说明，接入真实账号前需自行核实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/thisnick/agent-wechat">GitHub - thisnick/agent-wechat: Open source WeChat client ...</a></li>
<li><a href="https://thisnick.github.io/agent-wechat/">agent - wechat | agent - wechat</a></li>

</ul>
</details>

**标签**: `#open-source`, `#WeChat`, `#AI agents`, `#Rust`, `#developer tools`

---

<a id="item-tech-news-2"></a>
### [英伟达 AI 芯片占全球 EUV 产能升至 6–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 估算，英伟达 AI 芯片在 2026 年占用全球 EUV 光刻产能的 6–9%，高于 2023 年的约 1%。该机构给出的 2026 年区间为 5.8%–8.9%，2023 年为 0.6%–1.2%。这是 Epoch AI 的估算数据，并非独立实测结果。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** EUV 产能是先进 AI 芯片制造的上游约束；Epoch AI 在估算中把英伟达 AI 芯片的占用比例与全球 EUV 产能增长联系起来，并给出 2026 年 5.8%–8.9%、2023 年 0.6%–1.2%的区间。

**「影响」** 英伟达 AI 芯片占用全球 EUV 产能的比例上升，意味着其先进 AI 芯片的供给扩张将更直接受全球 EUV 光刻产能增长的限制。

**「社区讨论」** 有评论者认为，6–9%的份额低于预期，因为 5 纳米及更先进节点已广泛使用 EUV，智能手机 SoC、消费级 CPU/GPU 和部分 SSD 控制器都在占用 EUV 产能；另一名评论者则指出，EUV 设备仅由一家荷兰公司供应，构成供应链脆弱点。上述均为评论者观点，并非 Epoch AI 的结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://epoch.ai/data-insights/nvidia-euv-capacity-share">Nvidia&#x27;s AI chips use 6–9% of world EUV capacity, up from 1% ...</a></li>
<li><a href="https://shattered.io/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-estimate-dec-28/">Nvidia EUV Capacity: 6-9% of World Supply, Epoch AI</a></li>
<li><a href="https://daily.dev/posts/nvidia-s-ai-chips-use-6-9-of-world-euv-capacity-up-from-1-in-2023-7iuu6yqh0">Nvidia&#x27;s AI chips use 6–9% of world EUV capacity, up...</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#AI hardware`, `#EUV lithography`, `#supply chain`, `#Nvidia`

---

<a id="item-tech-news-3"></a>
### [CVERC 通报针对 AI 开发环境的 Windows 木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构通报，境内发现一款针对 Windows 平台人工智能开发环境的木马病毒。该病毒伪装成 Windows 系统服务，可长期驻留后台，利用 CPU 和 GPU 算力挖矿，并窃取 Claude Code、Cursor IDE、Telegram、Discord 及 18 款浏览器中保存的登录凭据。通报称其可运行 7 款挖矿程序、挖掘 30 余个币种，并通过延时休眠和反调试规避检测，可能造成敏感信息泄露和经济损失。

telegram · zaihuapd · 12月28日 06:00

**「背景」** AI 编程助手和浏览器会在本地保存登录凭据，开发机因此同时持有账号访问信息和可用于挖矿的 CPU/GPU 资源。此次通报的木马正是把凭据窃取与算力滥用结合在一起。

**「影响」** 使用 Claude Code、Cursor IDE、Telegram、Discord 或相关浏览器的用户，应把其中保存的登录凭据视为可能已泄露，并在排查后更换密码或令牌，同时检查主机是否存在异常 CPU/GPU 占用。

**标签**: `#AI security`, `#malware`, `#credential theft`, `#cryptojacking`, `#Windows`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [美国打击哈瓦那后，半岛电视台图解古巴](https://www.aljazeera.com/news/2026/12/28/us-strikes-cuba-the-caribbean-island-explained-in-maps-and-charts?traffic_source=rss) ⭐️ 8.0/10

半岛电视台发布了一篇地图与图表解释稿，背景是美国对哈瓦那发动打击的报道。文章称将梳理古巴的人口、经济、领导层以及其与华盛顿的长期争端。所给材料仅为导语，未说明打击规模、伤亡或官方回应。

rss · Al Jazeera · 12月28日 09:50

**「背景」** 据 CNN 报道，一名高级官员称美军打击了古巴境内存放导弹和无人机等进攻性武器的多处仓库，且打击从古巴领空外发起。特朗普称美方于 12 月 28 日发动“精确打击”，目的是摧毁古巴的进攻性武器。另有报道指出，早期消息没有官方伤亡数字，哈瓦那当时也未作出正式回应。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">Live updates: US attacks Cuba with ‘precision strikes ’ | CNN Politics</a></li>
<li><a href="https://uz.kursiv.media/en/2026-12-28/us-strikes-cuba-drones/">US strikes Cuba days before Trump loses the House</a></li>
<li><a href="https://www.globaltimes.cn/page/202612/1377044.shtml">Trump announces US strike on Cuba ; striking first... - Global Times</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strikes`, `#Caribbean geopolitics`, `#international security`, `#explainer`

---

<a id="item-world-news-2"></a>
### [特朗普称美国打击古巴军事设施](https://www.aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba?traffic_source=rss) ⭐️ 8.0/10

美国总统特朗普表示，美国已对古巴发动打击，并称袭击摧毁了古巴首都哈瓦那的一处军事设施和一座海军造船厂。该说法目前仅来自特朗普本人，尚无独立证实、伤亡数字或古巴官方确认，因此袭击的范围和后果仍不清楚。

rss · Al Jazeera · 12月28日 07:14

**「背景」** 据英国广播公司报道，特朗普称此次行动为“精确打击”，目标是哈瓦那港的军事设施和海军造船厂，并称摧毁了一处无人机设施；另据 thejournal.ie 报道，他表示已指示美军针对古巴的进攻性无人机和导弹项目。古巴总统米格尔·迪亚斯-卡内尔称袭击是在“虚假”借口下进行的，并称古巴军人处于战备状态；此前在 12 月 21 日，古巴已加强军事防御并报告美国侦察飞行增加。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/live/c3y0xv8jlpgwt">US attacks Cuba , Trump says, &#x27;destroying&#x27; military facility in Havana ....</a></li>
<li><a href="https://www.thejournal.ie/trump-us-military-strike-cuba-7270179-Dec2026/">Trump says US military has launched a strike on Cuba and...</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Cuban soldiers ‘combat ready’, says country’s president, as Trump ...</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strike`, `#geopolitical escalation`, `#Caribbean`, `#unconfirmed report`

---

<a id="item-world-news-3"></a>
### [克宫谴责美国打击古巴为“无端”](https://www.aljazeera.com/video/newsfeed/2026/12/28/kremlin-condemns-us-strike-on-cuba-calling-it?traffic_source=rss) ⭐️ 7.0/10

克里姆林宫助手尤里·乌沙科夫谴责美国对古巴的打击，称其“无端”且“前所未有”。报道称美国对古巴发动了打击，但现有材料未提供打击规模、伤亡或独立确认。

rss · Al Jazeera · 12月28日 11:00

**「背景」** 据澳大利亚广播公司报道，美国总统特朗普称美军对古巴发动了“精确打击”。在此之前，克里姆林宫长期指责美国对古巴施压，古巴也因美国侦察飞行增加而加强军事防御。

**「影响」** 特朗普称此次“精确打击”旨在“消除”古巴的无人机和导弹项目，并宣布行动成功；古巴相关军事项目成为直接打击目标，但打击效果及后续措施尚未得到独立核实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.abc.net.au/news/2026-12-28/trump-launches-a-precision-strike-against-cuba/107541404">Live: US launches &#x27;precision strike &#x27; against Cuba , Trump says</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Cuban soldiers ‘combat ready’, says... | The Guardian</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/cuba-attack-trump-administration">US launches ‘precision strike’ against Cuba, Trump says</a></li>

</ul>
</details>

**标签**: `#US-Cuba tensions`, `#Russia diplomacy`, `#geopolitics`, `#military strike`, `#breaking news`

---

<a id="item-world-news-4"></a>
### [台湾驳斥特朗普称台湾属于中国](https://www.aljazeera.com/news/2026/12/28/taiwan-rejects-erroneous-remarks-after-trump-post-calls-it-part-of-china?traffic_source=rss) ⭐️ 7.0/10

美国总统特朗普在社交媒体帖文中将台湾称为中国的一部分，台湾外事部门公开驳斥这一说法为“错误言论”。该部门强调台湾的身份与中国相分离，并称“台湾制造就是台湾制造”。

rss · Al Jazeera · 12月28日 09:06

**「背景」** 据路透社报道，特朗普于 12 月 27 日（周日）在社交媒体上称台湾是中国的一部分，这一说法似乎与美国的长期政策不符。半岛电视台的报道称，该评论出现在特朗普反对一项限制中国获取先进 AI 芯片的法案帖文中。《纽约时报》报道，台湾外事部门在回应中拒绝任何台湾属于中华人民共和国的说法，并指出中华人民共和国是 1949 年由共产党领导的大陆方面采用的名称。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/28/world/asia/taiwan-trump-china-chips.html">Taiwan Rejects Trump’s Claim that Island is Part of China</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/taiwan-rejects-erroneous-remarks-after-trump-post-calls-it-part-of-china">Taiwan rejects ‘erroneous remarks’ after Trump calls it part ...</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/trump-calls-taiwan-part-china-041359747.html?fr=sycsrp_catchall">Trump calls Taiwan part of China in social media post - Yahoo</a></li>

</ul>
</details>

**标签**: `#Taiwan`, `#US-China relations`, `#diplomacy`, `#cross-strait tensions`

---

<a id="item-world-news-5"></a>
### [也门战事升级：消费萎缩，企业受冲击](https://www.aljazeera.com/features/2026/12/28/as-yemens-war-escalates-consumers-cut-spending-and-businesses-suffer?traffic_source=rss) ⭐️ 6.0/10

半岛电视台报道，随着也门战事升级和经济压力加剧，民众购买力正在崩溃，基本商品和服务对许多人而言已难以负担。消费者被迫削减开支，企业也受到冲击。

rss · Al Jazeera · 12月28日 10:15

**「背景」** 据维基百科条目，2026 年 9 月 3 日，伊朗支持的胡塞武装（安萨尔真主）在也门内战持续之际，对沙特支持的总统领导委员会发动攻势。半岛电视台 12 月 24 日还报道，战争和经济困境正迫使也门儿童进入劳动力市场，成为家庭生计的依靠。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Yemen_offensives">2026 Yemen offensives - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/24/yemens-children-take-on-the-burden-of-feeding-families-as-war-rages">Yemen ’s children take on the burden of feeding families as war rages</a></li>

</ul>
</details>

**标签**: `#Yemen`, `#war`, `#economy`, `#humanitarian crisis`, `#Middle East`

---

<a id="item-world-news-6"></a>
### [美国打击后古巴上空出现烟雾和爆炸声](https://www.aljazeera.com/video/newsfeed/2026/12/28/smoke-rises-and-explosions-heard-above-cuba-after-us-strikes?traffic_source=rss) ⭐️ 6.0/10

半岛电视台视频新闻流 12 月 28 日发布的一段视频标题称，美国实施打击后，古巴上空升起烟雾并传出爆炸声。该条目仅提供标题，未说明打击目标、规模、伤亡情况或官方确认，也未提供可独立核实的细节。

rss · Al Jazeera · 12月28日 08:35

**「背景」** 外部报道补充了该视频条目未包含的细节：维基百科条目称，美国于 2026 年 12 月 28 日对哈瓦那港的军事设施和海军船厂发动攻击，由美国南方司令部执行，特朗普和赫格塞思在社交媒体上称目的是摧毁古巴的进攻性无人机和导弹能力。CNN 报道称，赫格塞思表示美军 F-35 隐形战机实施了打击，哈瓦那一处古巴海军基地仓库冒出浓烟。

**「影响」** 据《耶路撒冷邮报》报道，特朗普下令打击哈瓦那的海军目标，古巴首都的海军设施因此成为直接受影响对象；现有报道未说明港口航运或平民是否受到波及。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>
<li><a href="https://www.jpost.com/international/article-919554">Donald Trump orders strike on Cuba , targets navy sites in Havana</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strikes`, `#Caribbean`, `#breaking news`, `#geopolitical escalation`

---
{% endraw %}
