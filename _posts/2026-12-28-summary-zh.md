---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 67 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [Agent Sprite Forge 新增浏览器可玩完整游戏生成](#item-tech-news-1) ⭐️ 7.0/10
2. [Claude 桌面版被曝设备检查，Anthropic 称已关闭](#item-tech-news-2) ⭐️ 7.0/10

**国际新闻**
1. [美国打击古巴：半岛电视台图解](#item-world-news-1) ⭐️ 8.0/10
2. [塞尔维亚选出学生支持的反腐总统](#item-world-news-2) ⭐️ 8.0/10
3. [特朗普称美国对古巴发动打击，摧毁哈瓦那军事设施](#item-world-news-3) ⭐️ 8.0/10
4. [也门战事升级，消费与企业受冲击](#item-world-news-4) ⭐️ 6.0/10
5. [孟加拉国前总理哈西娜抵达印度边境](#item-world-news-5) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Agent Sprite Forge 新增浏览器可玩完整游戏生成](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 7.0/10

0x0funky 的 Python 项目 Agent Sprite Forge 在 GitHub 日榜走红，项目描述称其 Agent 技能已从生成角色、动作和地图等 2D 游戏美术，扩展到生成可在浏览器中游玩的完整游戏。仓库当前显示 9,948 个星标，单日新增 1,490 个。现有条目未提供生成游戏的技术栈、浏览器兼容性、导出格式或具体使用条件，因此“可在浏览器游玩”目前是项目方的功能描述，而非独立验证的结果。

github · 0x0funky · 12月28日 11:41

**「背景」** 该项目此前的公开定位是从提示词生成 2D 精灵表、透明 PNG 帧和动画 GIF 的 Agent 技能。项目页面关于 0.4 的预告还称，在 0.4 之前，角色动画需要从图像生成表中裁出帧，或手工制作单段动画。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/0x0funky/agent-sprite-forge">GitHub - 0 x 0 funky / agent - sprite - forge : Agent skills that turn a request...</a></li>
<li><a href="https://githubsignals.io/repo/0x0funky/agent-sprite-forge/">agent - sprite - forge by 0 x 0 funky — GitHub Signals</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#game development`, `#procedural generation`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-2"></a>
### [Claude 桌面版被曝设备检查，Anthropic 称已关闭](https://x.com/WildVariable01/status/2137028909870858703) ⭐️ 7.0/10

有报告称，Anthropic 的 Claude Desktop 内置名为 Umber Finch 的设备检查模块，在 Windows 版离线测试中执行了 153 次系统查询，并生成含 136 个字段的报告。该模块被指收集系统语言与时区、设备唯一标识、硬件信息、代理与监听端口、键鼠操作、安全启动与 TPM 状态及虚拟机特征，还会检测 7890 端口以判断是否使用 Clash 等代理内核；Claude Code 命令行版另有采集账号 ID、工作目录和 Git 分支等信息的逻辑。Anthropic 承认这是一项针对部分 Claude Desktop 账号的测试，目的是识别账号农场和转售 Claude 访问权限者，并称测试没有读取聊天内容、现已关闭。

telegram · zaihuapd · 12月28日 03:28

**「背景」** 设备指纹与反滥用检查通常通过读取硬件标识、系统配置和网络代理设置来识别批量注册或转售账号；这类检查若未向用户披露，容易引发隐私争议。据 The Next Web 和 Neowin 报道，开发者发现该检查可上报大量 Windows PC 细节，Anthropic 称其用于识别转售者，但未说明具体收集了哪些数据。

**「影响」** 对使用 Windows 版 Claude Desktop 的用户而言，此次报告意味着客户端可能在未明确告知的情况下读取硬件标识、代理端口及 TPM/安全启动状态；Anthropic 表示测试已关闭，但公开说明只列出了部分数据类别，未给出完整字段清单。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic">Anthropic turns off a hidden Claude check that scanned some ...</a></li>
<li><a href="https://www.neowin.net/news/claude-desktop-quietly-ran-hidden-system-checks-on-users-pcs/">Claude Desktop quietly ran hidden system checks on users&#x27; PCs</a></li>

</ul>
</details>

**标签**: `#AI privacy`, `#Claude Desktop`, `#telemetry`, `#security`, `#Anthropic`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [美国打击古巴：半岛电视台图解](https://www.aljazeera.com/news/2026/12/28/us-strikes-cuba-the-caribbean-island-explained-in-maps-and-charts?traffic_source=rss) ⭐️ 8.0/10

半岛电视台发布了一篇解释性报道，在据报美国对哈瓦那发动打击后，梳理古巴的人口、经济、领导层以及其与华盛顿的长期对立。报道以地图和图表形式呈现这些内容，但所给摘要未提供打击的具体细节或独立核实。

rss · Al Jazeera · 12月28日 09:50

**「背景」** 据维基百科条目，美国南方司令部于 2026 年 12 月 28 日对哈瓦那港的军事设施和海军船厂发动攻击；特朗普和赫格塞思在社交媒体上称，行动旨在摧毁古巴的进攻性无人机和导弹能力。CNN 报道赫格塞思称 F-35 隐身战机实施了打击，卫报报道特朗普宣布精准打击成功并发出警告。

**「影响」** CNN 报道称，哈瓦那一处古巴海军基地仓库在打击后冒出浓烟，显示古巴海军设施直接受到波及；卫报报道特朗普在宣布行动成功的同时发出警告。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/cuba-attack-trump-administration">US launches ‘precision strike’ against Cuba, Trump says</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#US foreign policy`, `#Caribbean`, `#military conflict`, `#explainer`

---

<a id="item-world-news-2"></a>
### [塞尔维亚选出学生支持的反腐总统](https://www.aljazeera.com/news/2026/12/28/political-earthquake-serbia-elects-student-backed-professor-as-president?traffic_source=rss) ⭐️ 8.0/10

塞尔维亚选举反腐候选人、教授拉多米尔·萨伊契奇（Radomir Saicic）为总统，结束了亚历山大·武契奇（Aleksandar Vucic）的长期执政。萨伊契奇的竞选获得学生支持，但报道未提供得票率、投票率或就职时间等细节。

rss · Al Jazeera · 12月28日 07:51

**「背景」** 据维基百科条目，此次选举提前举行，因为武契奇于 2026 年 9 月 27 日在第二个任期结束前辞职。巴尔干洞察称，萨伊契奇是政治新人，得到在议会选举中获胜的“学生名单”支持。

**「影响」** 路透社报道，主要反对党抵制了此次总统选举；这意味着萨伊契奇的胜选是在主要反对力量缺席的情况下取得的。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Serbian_presidential_election">2026 Serbian presidential election - Wikipedia</a></li>
<li><a href="https://balkaninsight.com/2026/12/28/radomir-saicic-wins-serbias-presidency-by-landslide-cementing-student-lists-rule/bi">Radomir Saicic Wins Serbia&#x27;s Presidency by Landslide ...</a></li>
<li><a href="https://www.reuters.com/world/serbia-choose-president-vote-overshadowed-by-deadly-munitions-plant-explosion-2026-12-26/">Serbia&#x27;s Saicic wins presidential vote | Reuters</a></li>

</ul>
</details>

**标签**: `#Serbia`, `#elections`, `#Balkans`, `#anticorruption`, `#political transition`

---

<a id="item-world-news-3"></a>
### [特朗普称美国对古巴发动打击，摧毁哈瓦那军事设施](https://www.aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba?traffic_source=rss) ⭐️ 8.0/10

美国总统特朗普表示，美国已对古巴发动打击，摧毁了古巴首都哈瓦那的一处军事设施和一座海军造船厂。半岛电视台的简短报道仅援引特朗普的说法，未提供独立确认、打击规模或伤亡信息。克里姆林宫一名助手将此次打击称为“前所未有”。

rss · Al Jazeera · 12月28日 07:14

**「背景」** 在袭击发生前，古巴已于 12 月 21 日因美国侦察飞行增加而加强军事防御；古巴总统迪亚斯-卡内尔在袭击后称其以“虚假”借口进行，并称古巴军队处于战备状态。特朗普则在“真实社交”平台声明中称，他指示美军打击古巴的进攻性无人机和导弹项目。

**「影响」** 克里姆林宫将此次打击称为“无端侵略行为”，并警告这一敌对行动可能以某种方式影响美俄关系。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/live/c3y0xv8jlpgwt">US attacks Cuba , Trump says, &#x27;destroying&#x27; military facility in Havana ....</a></li>
<li><a href="https://www.thejournal.ie/trump-us-military-strike-cuba-7270179-Dec2026/">Trump says US military has launched a strike on Cuba and...</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Cuban soldiers ‘combat ready’, says country’s president, as Trump ...</a></li>
<li><a href="https://www.reuters.com/world/americas/kremlin-calls-us-strike-cuba-an-unprovoked-act-aggression-that-may-hurt-us-2026-12-28/">Kremlin calls US strike on Cuba an &#x27;unprovoked act of ...</a></li>
<li><a href="https://www.timeslive.co.za/news/world/2026-12-28-kremlin-calls-us-strike-on-cuba-unprovoked-act-of-aggression/">Kremlin calls US strike on Cuba ‘unprovoked act of aggression’</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strike`, `#Havana`, `#Trump administration`, `#breaking news`

---

<a id="item-world-news-4"></a>
### [也门战事升级，消费与企业受冲击](https://www.aljazeera.com/features/2026/12/28/as-yemens-war-escalates-consumers-cut-spending-and-businesses-suffer?traffic_source=rss) ⭐️ 6.0/10

半岛电视台 12 月 28 日报道，也门战事升级与经济困难正使许多人的购买力崩溃，基本商品和服务变得难以负担。报道称，消费者因此削减开支，企业也受到冲击。

rss · Al Jazeera · 12月28日 10:15

**「背景」** 世界银行 12 月 16 日发布的《也门经济监测》指出，冲突重燃正在加深经济收缩，并加剧企业和家庭长期承受的压力。据维基百科相关条目，2026 年 9 月 3 日，胡塞武装对沙特支持的总统领导委员会发动攻势。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Yemen_offensives">2026 Yemen offensives - Wikipedia</a></li>
<li><a href="https://www.worldbank.org/en/news/press-release/2026/12/16/renewed-conflict-deepens-economic-strain-in-yemen">Renewed Conflict Deepens Economic Strain in Yemen</a></li>

</ul>
</details>

**标签**: `#Yemen`, `#War and Conflict`, `#Humanitarian Crisis`, `#Middle East Economy`, `#Consumer Spending`

---

<a id="item-world-news-5"></a>
### [孟加拉国前总理哈西娜抵达印度边境](https://www.aljazeera.com/video/newsfeed/2026/12/28/former-bangladeshi-prime-minister-sheikh-hasina-arrives-at-india-border?traffic_source=rss) ⭐️ 6.0/10

据半岛电视台视频报道，孟加拉国前总理谢赫·哈西娜已抵达印度边境。该报道未提供她抵达的具体口岸、时间或后续安排等细节。

rss · Al Jazeera · 12月28日 07:11

**「背景」** 据《卫报》和法国 24 电视台报道，哈西娜在 2024 年学生主导的起义推翻其政府后逃往印度，并面临死刑判决；她此次抵达印孟边境的佩特拉波莱—贝纳波莱口岸，计划返回孟加拉国。半岛电视台报道称，若她回国将面临立即逮捕。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/world/2026/dec/28/sheikh-hasina-arrives-india-bangladesh-border-return">Sheikh Hasina arrives at India border as ousted... | The Guardian</a></li>
<li><a href="https://www.france24.com/en/asia-pacific/20261228-ousted-bangladesh-pm-hasina-arrives-at-india-border-ahead-of-planned-return-home">Ousted Bangladesh PM Hasina arrives at India border ... - France 24</a></li>
<li><a href="https://www.aljazeera.com/video/newsfeed/2026/12/28/former-bangladeshi-prime-minister-sheikh-hasina-arrives-at-india-border">Former Bangladeshi Prime Minister Sheikh Hasina arrives at India ...</a></li>

</ul>
</details>

**标签**: `#Bangladesh politics`, `#South Asia`, `#Sheikh Hasina`, `#India-Bangladesh relations`

---
{% endraw %}
