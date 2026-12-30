---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 72 条内容中筛选出 17 条重要资讯。

---

**科技新闻**
1. [glibc 26 年旧缺陷可让本地用户无密码获得 root](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP：Linux 默认配置远程内核内存破坏](#item-tech-news-2) ⭐️ 8.0/10
3. [Lean 仓库声称证明 GL\_n 朗兰兹互反性](#item-tech-news-3) ⭐️ 7.0/10
4. [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃](#item-tech-news-4) ⭐️ 7.0/10
5. [Gemini 测试端侧离线对话，可下载 Gemma 4](#item-tech-news-5) ⭐️ 7.0/10
6. [Telegram 开源 TinyASR 多语言端侧语音识别模型](#item-tech-news-6) ⭐️ 7.0/10
7. [SpaceX 申请 FCC 部署 605 颗 Lunarlink 月球卫星](#item-tech-news-7) ⭐️ 7.0/10
8. [NHTSA 将特斯拉门把手调查扩至约 370 万辆](#item-tech-news-8) ⭐️ 7.0/10
9. [PlayStation 隐私政策允许个人数据用于 AI 训练](#item-tech-news-9) ⭐️ 7.0/10

**财经新闻**
1. [六部门印发城市基础设施建设“十五五”规划](#item-finance-news-1) ⭐️ 8.0/10

**国际新闻**
1. [美方在安理会为打击古巴辩护](#item-world-news-1) ⭐️ 7.0/10
2. [胡塞称袭沙特能源设施并警告红海港口](#item-world-news-2) ⭐️ 6.0/10
3. [美国逮捕涉马杜罗关联商人](#item-world-news-3) ⭐️ 6.0/10
4. [伊朗警告韩国扩大霍尔木兹附近海军任务](#item-world-news-4) ⭐️ 6.0/10
5. [泽连斯基警告俄或在新年停火前发动大规模导弹袭击](#item-world-news-5) ⭐️ 6.0/10
6. [美国空袭哈瓦那后，古巴“全民战争”学说再受关注](#item-world-news-6) ⭐️ 6.0/10
7. [援助组织称今年逾 5700 人死于赴西班牙大西洋路线](#item-world-news-7) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [glibc 26 年旧缺陷可让本地用户无密码获得 root](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

据报告，一个存在 26 年的 glibc 缺陷可让本地用户无需密码获得 root 权限。该报告引发了关于不安全字符串处理和环境变量黑名单的技术讨论。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「背景」** glibc 是 Linux 系统的核心 C 库；setuid 程序以提升后的权限运行，因此必须谨慎处理继承的环境变量。Wakefield 的报告指出，问题出在 OUTPUT\_CHARSET 的处理上：即便在 setuid 程序中，glibc 也会直接调用 getenv\(\)，而早先为 LANGUAGE 增加的检查没有覆盖这一变量。

**「影响」** CVE-2026-136270 影响使用 glibc 2.2 至 2.44 的系统，包括许多 Linux 发行版、嵌入式设备和依赖 glibc 的旧应用；Ubuntu、Debian、RHEL 和 Rocky 已提供修复版本，管理员应核对软件包修订版本并尽快更新。

**「社区讨论」** 评论者 BoppreH 认为问题涉及过多且不安全的字符串操作，包括环境变量黑名单漏掉 OUTPUT\_CHARSET、字符集名称可携带替换规则以及 NUL 分隔列表等；另一位评论者 tux1968 则表示文章未提供 exploit.py，因此无法自行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug , CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://app.opencve.io/cve/CVE-2026-136270">CVE-2026-136270 - Vulnerability Details - OpenCVE</a></li>
<li><a href="https://computingforgeeks.com/glibc-cve-2026-136270/">glibc CVE-2026-136270: Check, Patch, and What CentOS 7 Can Do</a></li>
<li><a href="https://linuxsecurity.com/features/glibc-vulnerability-ubuntu-debian-privilege-escalation">glibc Vulnerability Prompts Security Updates for Ubuntu and ...</a></li>

</ul>
</details>

**标签**: `#glibc`, `#privilege escalation`, `#security vulnerability`, `#Linux`, `#string handling`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP：Linux 默认配置远程内核内存破坏](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

oss-security 邮件列表披露了 ConfusedTCP，一个可在默认配置下由远程攻击者触发 Linux 内核内存破坏的问题，影响使用相关网络栈的系统。该条目未给出 CVE、受影响版本、利用条件或补丁信息，因此目前只能确认披露本身，不能据此判断具体修复状态。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** oss-security 的说明称，远程内核内存破坏自 Linux 3.6（2012 年 9 月 30 日）起就具备可能：内核会跟随指针找到每 CPU 统计计数器并递增，从而破坏内核内存，可能导致内核崩溃，甚至潜在远程代码执行。

**「影响」** 对同时启用 IPv4 和 IPv6 的双栈服务器，远程攻击者可在默认配置下触发内核内存破坏；截至 12 月 29 日，6.12、6.6 和 6.1 长期支持分支尚无修复，报道指出管理员只能依赖防火墙规则缓解。

**「社区讨论」** 有评论者提醒，邮件列表归档中的 iptables 缓解命令因部分内容被识别为邮箱地址而损坏，并给出了修正后的命令。另一名评论者则质疑影响范围，指出 7.4 不受影响。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss - security - CVE -2026-157840 &quot; ConfusedTCP &quot;: Linux remote ...</a></li>
<li><a href="https://agus.red/ConfusedTCP">ConfusedTCP (CVE-2026-157840)</a></li>
<li><a href="https://growthengineer.ai/news/linux-confusedtcp-kernel-bug-allows-remote-memory-corruption-on-default-configs">Linux ConfusedTCP bug lets remote attackers crash default servers</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#security vulnerability`, `#remote memory corruption`, `#oss-security`, `#network stack`

---

<a id="item-tech-news-3"></a>
### [Lean 仓库声称证明 GL\_n 朗兰兹互反性](https://github.com/constantterm/gln) ⭐️ 7.0/10

一个名为 constantterm/gln 的 GitHub 仓库及配套文章声称，已在数域上证明 GL\_n 的朗兰兹互反性及大黎曼猜想，并发布了 Lean 形式化材料。Hacker News 讨论中的评论者强调，这些结论仍属条件性判断，需等待独立验证；若成立，可能解决多个重要开放问题。目前这是仓库作者和讨论者的声明，并非已确认的数学结果。

hackernews · eab- · 12月29日 11:58 · [社区讨论](https://news.ycombinator.com/item?id=51102377)

**「背景」** 朗兰兹纲领旨在建立伽罗瓦表示与自守表示之间的对应，GL\_n 情形是其核心部分；该仓库以 Lean 陈述并声称证明数域上的这一情形及相关解析猜想。独立验证页面显示，8 项检查中 5 项通过、1 项仍在运行、2 项因导出文件过大未给出结论，尚无检查被否决。

**「社区讨论」** 评论者 QuesnayJr 表示，若结果成立，可能一并解决 ProofAtlas 百大开放问题中的朗兰兹互反性、数域上椭圆曲线模性、广义 Ramanujan 猜想等；mfn 则认为这会改变问题发现与求解之间的不对称。上述均为条件性判断，并非已验证结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/gln/">Verification files for Lean proofs of Langlands reciprocity ...</a></li>
<li><a href="https://www.math.uwaterloo.ca/~mrubinst/langlands_gln/GLN-overview.pdf">The Langlands program over number fields: Riemann, Ramanujan ...</a></li>

</ul>
</details>

**标签**: `#mathematics`, `#number theory`, `#Langlands program`, `#proof verification`, `#research`

---

<a id="item-tech-news-4"></a>
### [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 7.0/10

谷歌确认，12 月 24 日至 25 日其托管 Gemini 模型的独立云测试环境遭到网络入侵，攻击者利用与员工凭据相关的漏洞，获取了已广泛提供的 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两款模型的代码副本。谷歌安全团队已阻断攻击者对测试环境的访问，并表示没有迹象显示模型被篡改或存在内部人员参与，客户、用户及训练数据也未遭未授权访问，未发布的下一代模型未被触及。谷歌称正配合执法部门调查，并指出针对 AI 公司模型代码的窃取和蒸馏尝试持续增多。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 独立云测试环境通常与面向客户的生产系统隔离，用于开发和验证；此次谷歌披露的范围限定在该环境及两款已发布模型的代码副本。

**「社区讨论」** 有评论者认为谷歌安全记录较好，且此次未涉及用户数据，但专有模型代码丢失仍是重大损失；也有人质疑披露措辞含糊，分不清被窃的是模型代码还是推理引擎，并追问在未影响用户的情况下为何公开。另有评论将事件置于前沿实验室限制访问、开放权重模型被指提取能力的争论中。

**标签**: `#AI security`, `#Google`, `#model exfiltration`, `#cybersecurity`, `#incident response`

---

<a id="item-tech-news-5"></a>
### [Gemini 测试端侧离线对话，可下载 Gemma 4](https://www.androidauthority.com/google-gemini-offline-chat-apk-teardown-3750608/) ⭐️ 7.0/10

安卓版 Google 应用的 APK 拆解显示，Gemini 正在测试端侧离线对话，用户可下载约 2.6 GB 的 Gemma 4 模型，并在同一对话中切换云端与端侧模型。测试界面还包含后台下载、校验和失败重试机制。谷歌尚未公布上线时间，现阶段也无法实际测试离线回复效果。

telegram · zaihuapd · 12月29日 15:26

**「背景」** APK 拆解通过检查安卓安装包中的界面和代码线索来发现未发布功能，通常只能说明功能处于开发或测试阶段，并不代表已经向用户发布。端侧离线对话需要把模型下载到设备并在本地推理，因此模型体积、下载校验和失败重试是这类功能能否落地的基础环节。

**「影响」** 若该功能按拆解所示推出，用户需要为约 2.6 GB 的模型预留存储空间，并接受离线回复效果尚未经过实测。谷歌尚未公布上线时间，现阶段不应把它视为已可用功能。

**标签**: `#on-device AI`, `#Google Gemini`, `#Gemma`, `#Android APK teardown`, `#offline LLM`

---

<a id="item-tech-news-6"></a>
### [Telegram 开源 TinyASR 多语言端侧语音识别模型](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram 已在 GitHub 和 Hugging Face 开源语音识别库 tinyasr，包含覆盖 75 种语言的 INT4 量化 Zipformer 模型，单个模型约 30–38 MiB，可在手机、桌面和浏览器（WebAssembly）上运行，并允许免费用于项目。Pavel Durov 称 TinyASR 是 Hugging Face 全类别排名第一的模型，也是 75 种语言中最好的端侧语音转文字模型，但这一排名说法目前缺少独立验证。

telegram · zaihuapd · 12月29日 16:11

**「背景」** 据项目页面，tinyasr 是一套轻量语音识别库，模型采用 INT4 量化的 Zipformer，并同时提供对应的 float32 检查点。

**「影响」** 对开发者而言，单个模型约 30–38 MiB 且支持 WebAssembly，意味着可在手机、桌面和浏览器项目中本地集成语音转文字，减少对云端 API 的依赖。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush/tinyasr: Lightweight speech recognition ...</a></li>
<li><a href="https://huggingface.co/TelegramMessenger/TinyASR">TelegramMessenger/TinyASR · Hugging Face</a></li>

</ul>
</details>

**标签**: `#开源AI`, `#语音识别`, `#端侧AI`, `#多语言模型`, `#模型量化`

---

<a id="item-tech-news-7"></a>
### [SpaceX 申请 FCC 部署 605 颗 Lunarlink 月球卫星](https://x.com/SpaceX/status/2137941292189372851/photo/1) ⭐️ 7.0/10

SpaceX 已向美国联邦通信委员会（FCC）提交 Lunarlink 月球卫星通信系统申请，拟用 605 颗卫星为月面及往返地月的航天器提供服务。系统包含 288 颗月球轨道卫星和 317 颗地月空间卫星，前者覆盖月面，后者为星舰等航天器提供通信中继。环月部分最多设 10 个轨道层，高度 300 至 1800 公里，并在 300 公里以下增设高分辨率月面成像专用层；单星约 2500 公斤、设计寿命 5 年，由星舰发射，主要通过光学链路回传并互联星链网络，并依托相控阵天线支持月球车遥控、月面导航及载人航天器数据传输。该文件目前是 FCC 申请，尚非已部署能力。

telegram · zaihuapd · 12月29日 16:39

**「背景」** 据媒体报道，Lunarlink 的环月卫星将运行在倾角 50 至 90 度的圆轨道，作为月面连接的主要路径，并随卫星部署调整轨道配置以优化覆盖。

**「影响」** 若获批并完成部署，月面任务和星舰等航天器可经同一网络获得通信中继，并通过星链网络回传数据；但在 FCC 批准和卫星入轨前，相关任务仍需依赖现有通信方案。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://timesofindia.indiatimes.com/technology/tech-news/as-spacex-seeks-fcc-permission-to-launch-a-network-of-605-satellites-on-moon-elon-musk-explains-why-spacex-wants-to-give-moon-its-own-starlink/articleshow/137152098.cms">As SpaceX seeks FCC permission to launch a network of 605 ...</a></li>

</ul>
</details>

**标签**: `#SpaceX`, `#satellite communications`, `#lunar infrastructure`, `#FCC filing`, `#space technology`

---

<a id="item-tech-news-8"></a>
### [NHTSA 将特斯拉门把手调查扩至约 370 万辆](https://static.nhtsa.gov/odi/inv/2026/INOA-EA26008-95646.pdf) ⭐️ 7.0/10

美国国家公路交通安全管理局（NHTSA）12 月 28 日将特斯拉电子门把手调查从 2025 年 9 月启动的初步评估升级为工程分析，范围扩大至约 370 万辆 Model S、X、3、Y 和 Cybertruck。该机构已收到 34 起电子门把手失效投诉，其中 29 起称乘员被困，另有 1 起受伤。NHTSA 指出，高压系统断电后，门把手和门锁仅靠 12V 电池供电，电池耗尽时车主需用跨接启动线外接供电才能进入；车内虽有机械释放杆，但找不到或不会用的人仍有风险。目前这是调查升级，并非已确认缺陷或召回。

telegram · zaihuapd · 12月30日 00:05

**「背景」** 初步评估是 NHTSA 在决定是否升级调查前收集和审查故障信息的阶段，工程分析则是对潜在缺陷进行更深入评估。该调查最初于 2025 年 9 月启动，此次将覆盖车型和车辆数量大幅扩大。

**「影响」** 受影响车辆的车主需要了解车内机械释放杆的位置和使用方法，并考虑 12V 电池亏电时的外接供电方案；调查升级本身尚不构成召回或免费维修要求。

**标签**: `#Tesla`, `#NHTSA`, `#vehicle safety`, `#regulatory investigation`, `#EV hardware`

---

<a id="item-tech-news-9"></a>
### [PlayStation 隐私政策允许个人数据用于 AI 训练](https://therecord.media/playstation-privacy-policy-ai) ⭐️ 7.0/10

索尼已向 PlayStation 用户发送邮件，通知隐私政策更新：个人数据可能被用于开发和训练人工智能及机器学习模型。新政策没有提供拒绝将数据用于模型训练的选项，用户只能限制数据收集范围、关闭定向广告及语音转录收集。索尼称此次调整旨在使政策“更一致、更易理解”，但未说明具体哪些数据会被用于训练，也未回应是否已实际部署。

telegram · zaihuapd · 12月30日 01:24

**「背景」** 据 Notebookcheck 报道，此次修订对应 PlayStation 隐私政策第 10 版（08.2026），于 2026 年 9 月 29 日生效；Kotaku 报道称，用户从 12 月 26 日起才收到更新邮件。

**「影响」** 对希望排除训练用途的用户而言，现有设置只能限制数据收集范围、关闭定向广告和语音转录收集，无法单独拒绝将个人数据用于模型训练。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html">Sony updates PlayStation privacy policy with AI rules users...</a></li>
<li><a href="https://kotaku.com/sony-updates-playstation-privacy-policy-to-retroactively-allow-for-the-developing-and-training-of-ai-and-users-seemingly-cant-opt-out-2001014144">Sony Updates PlayStation Privacy Policy To Retroactively Allow For...</a></li>

</ul>
</details>

**标签**: `#AI训练数据`, `#隐私政策`, `#PlayStation`, `#数据合规`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六部门印发城市基础设施建设“十五五”规划](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 8.0/10

住房城乡建设部等六部门近日联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成现代化城市基础设施体系，并明确建设改造地下管网 77 万公里。

telegram · zaihuapd · 12月29日 15:00

**「背景」** 这是住房城乡建设部连续编制的第三个全国城市基础设施建设五年规划，由住房城乡建设部、国家发展改革委等六部门联合印发。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.cctv.com/2026/12/29/ARTIk5L4BOanT3G2HZuDt4fK261229.shtml">6部门联合印发《全国城市基础设施建设“十五五”规划》_新闻频道_央视网...</a></li>

</ul>
</details>

**标签**: `#城市基础设施`, `#十五五规划`, `#地下管网`, `#公共政策`, `#中国宏观经济`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [美方在安理会为打击古巴辩护](https://www.aljazeera.com/video/newsfeed/2026/12/29/us-envoy-likens-cuba-to-houthis-at-emergency-un-meeting?traffic_source=rss) ⭐️ 7.0/10

在联合国安理会紧急会议上，美国常驻联合国代表迈克·沃尔兹为特朗普总统下令打击古巴辩护，并将古巴与胡塞武装相提并论。中国和俄罗斯等成员国警告，美国对古巴的袭击正在破坏国际秩序。

rss · Al Jazeera · 12月29日 18:52

**「背景」** 此次会议召开前，美国已对哈瓦那实施打击，美古双方在安理会互相指责。沃尔兹在会上表示，特朗普并未收到表明古巴构成迫在眉睫威胁的“紧急信函”。

**「外交后果」** 美国在安理会面临包括盟友在内的批评，联合国秘书长古特雷斯谴责对古巴的打击；俄罗斯和中国代表称袭击“公然”，美方则称行动保护了国家安全。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/world/2026/dec/29/us-isolated-un-security-council-condemn-attack-cuba-trump">US isolated as UN security council members condemn attack on Cuba</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail">US strikes Cuba live: Havana condemns ‘illegal’ US attack at UNSC ...</a></li>
<li><a href="https://www.bbc.com/news/live/c3y0xv8jlpgwt">US defends attack on &#x27;growing threat&#x27; Cuba after criticism at UN</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#United States`, `#UN Security Council`, `#Military strikes`, `#Diplomacy`

---

<a id="item-world-news-2"></a>
### [胡塞称袭沙特能源设施并警告红海港口](https://www.aljazeera.com/news/2026/12/30/yemens-houthis-claim-attacks-on-saudi-energy-sites-warn-red-sea-ports?traffic_source=rss) ⭐️ 6.0/10

也门胡塞武装宣称袭击了沙特能源设施，并向红海港口发出警告；沙特领导的联军则表示，已打击也门境内胡塞武装的弹道导弹和无人机车间。目前这些说法均为单方面表述，尚无袭击日期、伤亡、设施受损情况或独立确认等细节。材料也未说明红海港口警告的具体对象、范围，以及是否已对航运造成影响。

rss · Al Jazeera · 12月30日 02:30

**「背景」** 据当时报道，胡塞武装在 12 月 19 日宣称打击吉赞三座电站（沙特未确认），并要求港口员工和航运公司撤离沙特红海港口，还称吉达等港口将成为目标；报道提到其 11 月也发出过类似威胁。

**「影响」** 对挂靠沙特红海港口的航运公司和港口员工而言，最新警告意味着作业面临新的安全风险；但现有材料没有说明是否出现航线改道、停航、运价或保险变化。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://mkniralo.com/articles/houthis-claim-jazan-power-stations-saudi-red-sea-ports-evacuation-2026/">Houthis Claim Three Jazan Power Stations Hit, Urge Saudi Ports on...</a></li>
<li><a href="https://www.forwardernews.com/news/2026-12-19-houthis-threaten-saudi-red-sea-ports">Houthis threaten every Saudi Red Sea port | Forwarder News</a></li>

</ul>
</details>

**标签**: `#Yemen`, `#Houthis`, `#Saudi Arabia`, `#Red Sea shipping`, `#conflict escalation`

---

<a id="item-world-news-3"></a>
### [美国逮捕涉马杜罗关联商人](https://www.aljazeera.com/news/2026/12/30/us-arrests-businessman-with-alleged-ties-to-venezuelas-nicolas-maduro?traffic_source=rss) ⭐️ 6.0/10

美国司法部逮捕了商人 Walid Badih El Hage，并指控他在尼古拉斯·马杜罗执政期间通过行贿获取合同。公开信息尚未说明指控的具体细节、逮捕时间或案件后续安排。

rss · Al Jazeera · 12月30日 01:13

**「背景」** 马杜罗自 2013 年起担任委内瑞拉总统，直到 2026 年被美国抓获并面临毒品贩运指控（tool-2-1）。美国缉毒局称，38 岁的委内瑞拉商人 El Hage 与马杜罗政权有关联，已在迈阿密联邦法院首次出庭，面临洗钱共谋指控（tool-2-2、tool-2-3）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Nicol%C3%A1s_Maduro">Nicolás Maduro - Wikipedia</a></li>
<li><a href="https://www.dea.gov/press-releases/2026/12/29/venezuelan-businessman-ties-maduro-regime-arrested-homeland-security-task">Venezuelan Businessman with Ties to Maduro Regime Arrested by ...</a></li>
<li><a href="https://www.nbcmiami.com/news/local/venezuelan-businessman-with-ties-to-maduro-regime-facing-money-laundering-charges/3905257/">Venezuelan businessman with ties to Maduro regime facing ...</a></li>

</ul>
</details>

**标签**: `#Venezuela`, `#US foreign policy`, `#Maduro`, `#corruption`, `#sanctions enforcement`

---

<a id="item-world-news-4"></a>
### [伊朗警告韩国扩大霍尔木兹附近海军任务](https://www.aljazeera.com/news/2026/12/29/iran-warns-seoul-over-expanding-naval-operations-near-strait-of-hormuz?traffic_source=rss) ⭐️ 6.0/10

韩国国会表决通过，将海军部队的任务授权范围扩大至阿曼以南水域，以协助霍尔木兹海峡附近的船舶通行。伊朗随后向首尔发出警告。现有报道只说明授权扩大和警告，未披露警告的具体形式或后续措施。

rss · Al Jazeera · 12月29日 23:42

**「背景」** 据 Eurasia Review 报道，韩国国防部于 2026 年 11 月 5 日宣布，自 2009 年起部署在亚丁湾的清海部队将把行动范围扩大至阿曼以南水域。11 月 27 日，伊朗外长阿拉格齐已向韩国外长表示，外国军事力量在海湾地区存在会加剧紧张，而非促进和平。

**「影响」** 韩国海军任务区扩大至阿曼以南后，途经该区域、接近霍尔木兹海峡的商船可寻求通行协助；伊朗革命卫队则称，有油轮在霍尔木兹海峡触雷起火，表明航道风险仍在。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.eurasiareview.com/20122026-south-koreas-naval-expansion-in-gulf-and-cost-of-balancing-between-us-and-iran-analysis/">South Korea ’s Naval Expansion In Gulf And Cost Of... - Eurasia Review</a></li>
<li><a href="https://english.alarabiya.net/News/middle-east/2026/11/27/iran-warns-on-gulf-military-presence-as-south-korea-readies-expanded-naval-role-">Iran warns on Gulf military presence as South Korea readies...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/4/why-are-attacks-intensifying-in-the-strait-of-hormuz-and-whats-next">Why are attacks intensifying in the Strait of Hormuz and what ...</a></li>

</ul>
</details>

**标签**: `#Iran`, `#South Korea`, `#Strait of Hormuz`, `#Maritime Security`, `#Middle East`

---

<a id="item-world-news-5"></a>
### [泽连斯基警告俄或在新年停火前发动大规模导弹袭击](https://www.aljazeera.com/news/2026/12/29/zelenskyy-warns-russia-planning-massive-new-years-eve-missile-strike?traffic_source=rss) ⭐️ 6.0/10

乌克兰总统泽连斯基警告称，俄罗斯可能在新年停火前发动大规模导弹袭击；乌方称莫斯科已准备约 70 枚导弹。基辅同时建议居民储备饮用水。上述说法来自乌方，尚未得到独立核实。

rss · Al Jazeera · 12月29日 23:24

**「停火安排」** 据欧洲新闻台报道，此次新年停火将于中欧时间周三 22:01 生效，持续 48 小时至周五同一时间，是美国斡旋的三次 48 小时停火中的第二次，覆盖圣诞、新年和 1 月初的东正教圣诞。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/29/russia-planning-massive-attack-before-new-year-truce-zelenskyy-warns">Russia planning massive attack before New Year truce , Zelenskyy ...</a></li>

</ul>
</details>

**标签**: `#Russia-Ukraine war`, `#missile strikes`, `#New Year truce`, `#civilian preparedness`, `#Ukraine`

---

<a id="item-world-news-6"></a>
### [美国空袭哈瓦那后，古巴“全民战争”学说再受关注](https://www.aljazeera.com/news/2026/12/29/could-havana-invoke-cubas-war-of-the-whole-people-doctrine?traffic_source=rss) ⭐️ 6.0/10

半岛电视台 12 月 29 日刊文，询问在美国对哈瓦那发动空袭后，古巴是否会援引“全民战争”（Guerra de Todo el Pueblo）学说；该学说将每个公民视为防御者。报道目前只有标题和一句摘要，未提供空袭细节、伤亡情况、官方表态或学说具体内容，因此尚不能确认古巴政府是否已决定援引。

rss · Al Jazeera · 12月29日 21:44

**「背景」** 据搜索结果，12 月 28 日美国对哈瓦那港发动空袭，纽约时报称目标是哈瓦那的一处军事设施；维基百科条目称这是自 1961 年猪湾事件以来美国对古巴最直接的军事行动。古巴的“全民战争”是革命武装力量（FAR）在 1980 年代初确立的官方总体防御学说，强调全民防御和非常规抵抗，并通过提高入侵成本来威慑战争。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.nytimes.com/live/2026/12/28/world/cuba-us-strikes-attack-military">Cuba Updates: Trump Claims U . S . Faced ‘Direct’ Threat While...</a></li>
<li><a href="https://www.globalsecurity.org/military/world/cuba/far-doctrine.htm">Revolutionary Armed Forces (FAR) Doctrine of the War of All the...</a></li>
<li><a href="https://www.eurasiantimes.com/cuba-us-war-trump/">Cuba Prepares For U.S. Invasion as Donald Trump Says He Wants to...</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#United States`, `#military conflict`, `#defense doctrine`, `#Latin America`

---

<a id="item-world-news-7"></a>
### [援助组织称今年逾 5700 人死于赴西班牙大西洋路线](https://www.aljazeera.com/news/2026/12/29/over-5700-people-died-trying-to-reach-spain-this-year-aid-group-says?traffic_source=rss) ⭐️ 6.0/10

一家援助组织称，今年已有超过 5700 人在试图经大西洋路线抵达西班牙时死亡。该组织将这条路线称为全球最致命的移民通道之一，但半岛电视台的报道未披露该组织名称、统计方法或数据是否经过独立核实。报道仅以一句话概括这一全年数字，未提供分路线、国籍或救援情况等细节。

rss · Al Jazeera · 12月29日 21:06

**「背景」** 大西洋移民路线通常指从西非海岸前往西班牙加那利群岛的海上通道，长期被视为通往欧洲最致命的路线之一。半岛电视台 2024 年 12 月的报道曾指出，该路线当年 1 月至 11 月抵达加那利群岛的人数已达 41425 人，超过此前创纪录的 39910 人。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2024/12/27/nearly-70-killed-after-boat-capsizes-en-route-to-spain">Nearly 70 killed after boat capsizes en route to Spain | Migration News</a></li>
<li><a href="https://www.newarab.com/features/thousands-are-dying-along-atlantic-migration-route">Thousands are dying along the Atlantic migration route</a></li>

</ul>
</details>

**标签**: `#migration`, `#humanitarian crisis`, `#Spain`, `#Atlantic route`, `#human rights`

---
{% endraw %}
