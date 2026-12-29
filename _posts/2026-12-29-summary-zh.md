---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 71 条内容中筛选出 26 条重要资讯。

---

**科技新闻**
1. [OpenSSH 10.7 发布：大量安全修复与后量子迁移起步](#item-tech-news-1) ⭐️ 8.0/10
2. [Ansible Galaxy 官方注册表被曝重大入侵](#item-tech-news-2) ⭐️ 8.0/10
3. [Cacti 严重漏洞：特定 nginx 配置可免登录建管理员](#item-tech-news-3) ⭐️ 8.0/10
4. [agent-wechat：Rust 微信客户端替代方案登上趋势榜](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU 登上 GitHub 每日趋势榜](#item-tech-news-5) ⭐️ 7.0/10
6. [40C3 演讲：入侵 Starlink 用户终端](#item-tech-news-6) ⭐️ 7.0/10
7. [Linux man-pages 因资金不足停止维护](#item-tech-news-7) ⭐️ 7.0/10
8. [Claude Desktop 隐藏设备检查自查工具](#item-tech-news-8) ⭐️ 7.0/10
9. [中国发现针对 AI 开发环境的 Windows 木马](#item-tech-news-9) ⭐️ 7.0/10
10. [中国首部人工智能法草案提请人大初审](#item-tech-news-10) ⭐️ 7.0/10
11. [摩尔线程发布十万卡夸娥 3.0](#item-tech-news-11) ⭐️ 7.0/10

**科技博客**
1. [vLLM-Omni 首日支持 482B MAGI-2 MoE 扩散模型](#item-tech-blog-1) ⭐️ 8.0/10
2. [vime v0.4.0：跨硬件的高效可靠 RL 训练](#item-tech-blog-2) ⭐️ 8.0/10

**财经新闻**
1. [CNBC 年度回顾：2026 年华尔街在 AI 热潮与油价冲击中震荡](#item-finance-news-1) ⭐️ 7.0/10

**国际新闻**
1. [古巴宣布与美国断交，称不会在压力下让步](#item-world-news-1) ⭐️ 9.0/10
2. [苏丹边境战事致数千人逃离](#item-world-news-2) ⭐️ 7.0/10
3. [加沙战争死亡人数升至 7.5 万](#item-world-news-3) ⭐️ 7.0/10
4. [专家称美打击古巴违反国内国际法](#item-world-news-4) ⭐️ 7.0/10
5. [苏丹宣布埃塞俄比亚为“侵略国”](#item-world-news-5) ⭐️ 7.0/10
6. [亚洲股市上涨，未受美国打击古巴影响](#item-world-news-6) ⭐️ 6.0/10
7. [南澳维州发布灾难性林火风险警告](#item-world-news-7) ⭐️ 6.0/10
8. [伊朗狱中英国夫妇绝食求国际援助](#item-world-news-8) ⭐️ 6.0/10
9. [扎姆法拉选举集会前袭击致至少 21 死](#item-world-news-9) ⭐️ 6.0/10
10. [特朗普为古巴军事打击辩护并援引门罗主义](#item-world-news-10) ⭐️ 6.0/10
11. [加州锡克教寺庙遭针对性袭击 1 死 5 伤](#item-world-news-11) ⭐️ 6.0/10
12. [泰国最高法院暂停 25 名参议员职务](#item-world-news-12) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 发布：大量安全修复与后量子迁移起步](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布，发布说明称该版本包含空前数量的缺陷修复，其中一些具有安全影响；在 10.6 到 10.7 之间的 2.5 个月里，提交的变更数量超过了整个 2025 年。该版本也被项目描述为对经典密码学日益增长的不确定性的初步回应，尤其涉及有限域密码学和 256 位素数域上的椭圆曲线密码学。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 10.7 将 ECDSA P-384 设为默认密钥类型，并加入后量子签名选项，作为向后量子密码迁移的一部分。项目表示，其重点是尽快推动这一迁移，以应对有限域和 256 位素数域椭圆曲线等经典密码学面临的不确定性。

**「影响」** 由于该版本修复中包含具有安全影响的缺陷，运行 OpenSSH 的运维方应优先评估升级。

**「社区讨论」** 有评论者欢迎在该层移除压缩，认为这符合关注点分离，并指出压缩与加密的交互曾带来密码学风险；另一些评论则关注后量子部署路径（如 Ubuntu 24.04 的 openssh-pq PPA）以及 ECDSA nonce 重用和系统随机数初始化等运维问题。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lwn.net/Articles/1116736/">OpenSSH 10.7 released - lwn.net</a></li>
<li><a href="https://vinish.dev/openssh-10-7-released-post-quantum-p384">OpenSSH 10.7 Released With P-384 Default Keys and Many ...</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#security`, `#cryptography`, `#post-quantum`, `#open-source`

---

<a id="item-tech-news-2"></a>
### [Ansible Galaxy 官方注册表被曝重大入侵](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

据报，Ansible 官方 Galaxy 注册表发生重大安全入侵，使用该注册表下载 collection 或 role 的用户面临供应链风险。现有信息不足以确认完整技术细节、受影响范围或缓解措施。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Lava 研究团队称，攻击者利用零日漏洞入侵了 Ansible Galaxy 的生产基础设施，并于 12 月 26 日向 Red Hat 产品安全团队报告；另一份分析称入侵可追溯至 12 月 7 日，并涉及 1,026 个 collection 版本。Ansible Galaxy 项目已确认发生安全事件，注册表自 12 月 26 日起离线。

**「影响」** 第三方分析称，攻击者上传内容针对 Galaxy 凭据和用户的 GitHub OAuth token，并核验了 1,026 个 collection 版本；已从 Galaxy 安装 collection 或 role 的团队应检查暴露情况，并在注册表离线期间准备替代安装方式。

**「社区讨论」** 有评论者强调，自 12 月 7 日以来从 Galaxy 下载过 collection 的组织应核验完整性，并称已把检查已安装 collection/role 的方法转到 Ansible 论坛；另一名评论者则表示会重新考虑自托管服务并收紧 VPN 暴露面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://securityboulevard.com/2026/12/lava-uncovers-major-breach-of-ansibles-official-registry-raising-software-supply-chain-risks/">Lava Uncovers Major Breach of Ansible’s Official Registry ...</a></li>
<li><a href="https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure">Ansible Galaxy Compromise: What We Verified Across 1,026 ...</a></li>
<li><a href="https://www.kbytechnologies.com/news-security/ansible-galaxy-down-since-26-december-2026-no-eta-git-install-workaround">Ansible Galaxy Security Incident: What Is Confirmed, What to ...</a></li>
<li><a href="https://www.stephane-robert.info/en/post/ansible-galaxy-compromised/">Ansible Galaxy breach: what we know and how to check your ...</a></li>

</ul>
</details>

**标签**: `#supply chain security`, `#Ansible Galaxy`, `#open source security`, `#package registry`, `#incident response`

---

<a id="item-tech-news-3"></a>
### [Cacti 严重漏洞：特定 nginx 配置可免登录建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 网络监控工具存在严重漏洞：当 nginx 未先检查文件是否存在就把请求交给 PHP-FPM 时，攻击者无需登录即可创建永久管理员账户。公告列出 1.2.0 至 1.2.31 受影响，评分 9.8，目前尚无修复版本，概念验证代码已公开。研究人员在实验室复现，并称三种配置可阻止攻击；目前没有确认的在野攻击，也尚无 CVE 编号，以 GHSA-qpc4-4j9q-wc9g 跟踪。建议限制访问、为 PHP 位置添加文件存在检查或设置 cgi.fix\_pathinfo=0，并审查账户与 SNMP 字符串。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 官方安全公告 GHSA-qpc4-4j9q-wc9g 指出，问题出现在 Cacti 1.2.31 或 develop 运行于 nginx 与 PHP-FPM 之后、且 nginx 不检查所请求 PHP 文件是否存在的部署中。在这一条件下，未登录者可以打开任意页面并创建永久管理员账户。

**「影响」** 在修复版本发布前，暴露于受影响配置的运维人员需要立即限制访问并调整 nginx/PHP 配置，同时审查管理员账户和 SNMP 字符串，以排查可能被创建的持久账户或泄露的敏感配置。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g">Cacti 1.2.31 and develop: a stranger without a login creates ...</a></li>

</ul>
</details>

**标签**: `#Cacti`, `#security vulnerability`, `#nginx`, `#PHP-FPM`, `#network monitoring`

---

<a id="item-tech-news-4"></a>
### [agent-wechat：Rust 微信客户端替代方案登上趋势榜](https://github.com/thisnick/agent-wechat) ⭐️ 7.0/10

thisnick/agent-wechat 登上 GitHub 每日趋势榜，仓库以 Rust 编写，描述为面向桌面、CLI、API 和 AI 代理（OpenClaw）的开源微信客户端替代方案。页面显示其累计 4,026 个星标、单日新增 841 个，但所给信息未说明版本号、发布状态或维护活跃度。

github · thisnick · 12月29日 04:33

**「背景」** 根据项目文档，agent-wechat 可在服务器上运行微信账号而无需安装微信应用，并支持通过命令行读取聊天、发送消息和文件，或通过 HTTP API 构建集成，也可让 OpenClaw 代理代为回复（tool-1-2）。仓库还列出 Linux profile I/O、通话会话/Opus/PCM 以及媒体和表情工具等模块（tool-1-1）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/thisnick/agent-wechat">GitHub - thisnick / agent - wechat : Open source WeChat client...</a></li>
<li><a href="https://thisnick.github.io/agent-wechat/">agent - wechat | agent - wechat</a></li>

</ul>
</details>

**标签**: `#WeChat`, `#AI agents`, `#Rust`, `#open source`, `#API integration`

---

<a id="item-tech-news-5"></a>
### [MinerU 登上 GitHub 每日趋势榜](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU 出现在 GitHub 每日趋势榜中，项目定位是把复杂 PDF 和 Office 文档转换为可供 LLM 使用的 Markdown/JSON，服务于智能体工作流。榜单快照显示该项目使用 Python 编写，总星标 88,524，今日新增 1,071。该条目没有提供新版本、性能基准或发布日期信息，因此只能确认其当前受到关注，不能据此判断具体功能更新。

github · opendatalab · 12月29日 04:33

**「背景」** 根据项目页面，MinerU 除提取文本外，还支持表格、公式和图片提取，可对扫描件和文档图片做 OCR，并支持分段读取长文档及标注原始页码或内容块。官方文档还列出 WebUI、本地批量转换、Python SDK 和 HTTP API 等使用方式；Hugging Face 上的 MinerU 2.5-Pro-2605-1.2B 模型页则称其在 5 个表格基准上领先。

**「影响」** 对下游 LLM 应用开发者，MinerU 的设计目标是把 PDF、图片和 Office 文件统一转为 Markdown/JSON，供后续检索或智能体流程使用；外部评测页面 docuocr.com 称其在 32 个工具中排名第二，但该排名并非本次 GitHub 榜单条目提供。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/opendatalab/MinerU">opendatalab / MinerU : Transforms complex documents like PDFs and...</a></li>
<li><a href="https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B">opendatalab / MinerU 2.5-Pro-2605-1.2B · Hugging Face</a></li>
<li><a href="https://opendatalab.github.io/MinerU/">MinerU - MinerU</a></li>
<li><a href="https://blog.brightcoding.dev/2026/06/03/stop-wasting-hours-on-pdf-parsing-mineru-is-the-secret-weapon-top-ai-teams-use">Stop Wasting Hours on PDF Parsing ! MinerU Is the... - BrightCoding</a></li>
<li><a href="https://docuocr.com/mineru">MinerU GitHub Install, API Limits and OCR Accuracy</a></li>

</ul>
</details>

**标签**: `#document parsing`, `#LLM data pipelines`, `#open source`, `#Python`, `#agentic workflows`

---

<a id="item-tech-news-6"></a>
### [40C3 演讲：入侵 Starlink 用户终端](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

在 40C3 大会上，一场题为《A SpaceX Odyssey: Hacking the Starlink User Terminal》的演讲讨论了对 Starlink 用户终端的入侵研究；Hacker News 评论称 SpaceX 在报告当天修复了相关 TFTP 守护进程并支付 10 万美元赏金。评论还称 SpaceX 派两名学生前往雷德蒙德，用 PAC、MDWE 和 seccomp 加固其余软件栈，但这些细节来自社区评论，演讲页面本身未确认。

hackernews · ersinesen · 12月28日 13:07 · [社区讨论](https://news.ycombinator.com/item?id=51086990)

**「背景」** 根据 40C3 活动页面，Starlink 用户终端（俗称 Dish）是接入卫星星座的入口，SpaceX 广泛使用带硬件支持客户端凭据的 mTLS 来阻止未授权设备连接。

**「影响」** 一份研究简报指出，该利用需要直接网络访问 Starlink 用户终端，可通过以太网或处于旁路模式的自带路由器实现；因此能接触终端本地网络的人需要把终端管理接口视为高价值攻击面，而不是任意互联网用户都能直接触及。

**「社区讨论」** 评论者 george\_max 将 SpaceX 的响应与多数 IoT 和路由器厂商对比，称后者往往九个月后才回复初始邮件；walrus01 指出视频约 34:30 处提到 TFTP 守护进程在报告当天修复，solyin 则质疑为何先告知 SpaceX 而不是乌克兰方面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal - 40C3</a></li>
<li><a href="https://fahrplan.events.ccc.de/congress/2026/fahrplan/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal</a></li>
<li><a href="https://gerfalk.com/briefs/hacking-the-starlink-user-terminal/">Hacking the Starlink User Terminal · Gerfalk</a></li>

</ul>
</details>

**标签**: `#security research`, `#Starlink`, `#hardware hacking`, `#vulnerability disclosure`, `#embedded systems`

---

<a id="item-tech-news-7"></a>
### [Linux man-pages 因资金不足停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 7.0/10

Linux man-pages 项目因资金短缺不再维护，项目长期维护者已退出。该项目是内核与 libc 接口的权威文档，邮件列表公告确认了这一变化。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** 据 StartupHub.ai 报道，Alejandro Colomar 已按与企业赞助方的协议维护该项目两年，因资金不再覆盖工作而宣布暂时、无限期停止 man-pages 和 shadow 项目的工作。Hacker News 讨论还提到，Michael Kerrisk 曾在 2004 至 2021 年维护 Linux man-pages，之后将项目交接。

**「影响」** 依赖 man-pages 查阅系统调用和 libc 接口的开发者与系统管理员将失去持续更新的权威参考，新增或变更接口的文档可能滞后。

**「社区讨论」** Hacker News 讨论中，有评论认为文档工程岗位受 AI 冲击最大，也有实践者报告用 Claude 生成文档质量参差、仍需大量人工指导；另有评论回顾 Michael Kerrisk 在 2004 至 2021 年维护该项目，认为交接后再次失去维护者是重大损失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>
<li><a href="https://www.startuphub.ai/ai-news/technology/2026/man-pages-dies-of-a-funding-model-not-neglect">Man-pages dies of a funding model, not neglect | StartupHub.ai</a></li>

</ul>
</details>

**标签**: `#linux`, `#open-source`, `#documentation`, `#maintenance`, `#funding`

---

<a id="item-tech-news-8"></a>
### [Claude Desktop 隐藏设备检查自查工具](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 7.0/10

GitHub 项目 Umber-Finch-check 提供了一种检查方式，用于确认 Claude Desktop 的隐藏设备检查是否曾在用户电脑上运行。该项目面向关注遥测和隐私透明度的 Claude Desktop 用户。现有材料未说明其检测原理、支持的系统版本或结果解读方式。

hackernews · prototo3 · 12月28日 20:36 · [社区讨论](https://news.ycombinator.com/item?id=51093851)

**「背景」** 据该 GitHub 项目说明，2026 年 12 月 LiteLoaderCC 在 Claude Desktop 中发现名为 Umber Finch 的加密模块，Anthropic 服务器可在用户登录后解锁它（tool-1-2）。随后 Anthropic 禁用了该组件；报道称它可生成包含 136 个字段的报告，涉及硬件标识、TPM 与 Secure Boot 状态、代理和端口数据以及键鼠输入计数，但公司尚未说明实际收集了哪些数据及如何使用（tool-1-3）。

**「社区讨论」** 评论区对这类隐藏检查的争议集中在披露与合法性：有评论认为未在隐私政策中提及可能违法，也有人反问这与普通应用的回连遥测有何不同。另有用户主张应公开检查步骤和受影响路径，而不是只提供需要自行审查代码的脚本。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/LayoutXML/Umber-Finch-check">GitHub - LayoutXML/Umber-Finch-check: Check whether Claude ...</a></li>
<li><a href="https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html">Anthropic disables hidden Claude Desktop device-inspection ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#telemetry`, `#Claude Desktop`, `#security`, `#AI desktop apps`

---

<a id="item-tech-news-9"></a>
### [中国发现针对 AI 开发环境的 Windows 木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

国家计算机病毒应急处理中心等机构近日通报，境内发现针对 Windows 平台人工智能开发环境的木马病毒。该病毒伪装成 Windows 系统服务长期驻留后台，利用 CPU 和 GPU 算力恶意“挖矿”，可运行 7 款挖矿程序、挖掘 30 余个币种。它还会窃取 Claude Code、Cursor IDE 等 AI 编程助手、Telegram 和 Discord 等即时通信软件以及 18 款浏览器中保存的登录凭据，可能造成敏感信息泄露和经济损失。

telegram · zaihuapd · 12月28日 06:00

**「发现背景」** 据央视网报道，此次发现由国家计算机病毒应急处理中心与计算机病毒防治技术国家工程实验室依托国家计算机病毒协同分析平台完成。

**「影响与应对」** 使用 Claude Code、Cursor IDE 等工具或在这些终端上登录 Telegram、Discord 及浏览器的用户，应排查 Windows 设备是否被植入伪装系统服务，并更换可能已泄露的登录凭据。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://m.gmw.cn/2026-12/28/content_1304599060.htm">我国境内发现针对人工智能开发环境的木马病毒</a></li>

</ul>
</details>

**标签**: `#AI security`, `#malware`, `#credential theft`, `#cryptojacking`, `#Windows`

---

<a id="item-tech-news-10"></a>
### [中国首部人工智能法草案提请人大初审](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议，草案共 6 章 81 条，覆盖人工智能发展、治理和国际合作，并为各行业应用预留制度空间。草案要求建立人工智能协调机制、覆盖全生命周期的安全风险防治体系，以及分级分类治理和动态适应监管体系，并对不履行安全义务、导致安全风险或严重后果的行为规定法律责任。目前草案仅处于初次审议阶段，最终条款和生效安排尚未确定。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 这部草案是中国首部人工智能法，目前仅进入全国人大常委会初次审议；按照立法程序，法律草案通常还需经过后续审议和修改，才能提交表决。

**「影响」** 对在中国开发或部署人工智能的企业和开发者而言，草案提出的分级分类治理和全生命周期风险防治意味着合规义务可能随系统风险等级而变化；外部报道称草案拟区分禁止性实践、高风险系统、透明度风险系统和低风险系统并分别配置监管措施，但具体分类标准和义务仍待后续审议确定。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://babl.ai/chinas-national-peoples-congress-proposes-comprehensive-ai-law-to-support-national-development/">China ’s National People’s Congress Proposes Comprehensive AI Law ...</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`

---

<a id="item-tech-news-11"></a>
### [摩尔线程发布十万卡夸娥 3.0](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

12 月 29 日，摩尔线程在 MUSA 开发者大会·2026 上发布夸娥 3.0 十万卡超级智算集群，面向 10 万亿参数以上 AI 训练，官方标称 AI 算力 240 EFLOPS、系统内存 25PB、存储 350PB。该集群采用十万卡单体液冷超节点设计，官方称运行稳定性 95%以上、系统功率 185MW。摩尔线程同时发布 AI 训练套件，包含训练诊断工具 KUAE Insight 和性能仿真工具 SimuMax，并支持强化学习常用框架；上述性能与稳定性数据均为厂商口径，尚待独立验证。

telegram · zaihuapd · 12月29日 04:22

**「背景」** 十万卡级 AI 集群需要把大量加速卡、系统内存和存储组织成统一资源池，同时控制功耗与散热，才能支撑超大规模模型训练。夸娥 3.0 正是面向这一规模设计的液冷超节点集群。

**「影响」** 对运营商和云厂商而言，夸娥 3.0 的十万卡规模、240 EFLOPS 算力和 95%以上稳定性将成为智算集采比选时的参考参数；但相关数据目前均为官方标称，后续验收条款和独立测试结果更关键。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sohu.com/a/1121277644_128075">摩尔线程发布夸娥3.0十万卡集群，AI算力达240 EFLOPS</a></li>
<li><a href="https://www.163.com/dy/article/LFAGMGCD0556I485.html">摩尔线程发布夸娥3.0十万卡超级智算集群：支持10万亿参数AI训练|算法|...</a></li>

</ul>
</details>

**标签**: `#AI基础设施`, `#GPU集群`, `#摩尔线程`, `#大模型训练`, `#液冷超节点`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM-Omni 首日支持 482B MAGI-2 MoE 扩散模型](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** MAGI-2 是 Sand.ai 的 482B 参数扩散 Transformer，可同时生成视频与立体声；其 36 个 MoE 层、每层 4096 个路由专家和长序列稠密注意力，使显存、通信与延迟成为服务化瓶颈。

**「方案」** 作者报告，vLLM-Omni 按路由头切分专家：每个头从 256 个专家中选 8 个，八路 Ulysses 下每个 worker 持有两个头及其 512 个专家；在专家选择前做 all-to-all、归约后再做一次，使每 token 每头每方向只传一个 512 维向量。FlashInfer 将 token 按专家分组并批量矩阵乘；在八张 B300 的同一十秒提示上，BF16 换 NVFP4 后峰值显存由 173.42 降至 89.41 GiB，时间仅从 113.36 变为 111.58 秒，但 RGB 误差从 1.44 升至 7.23；每种配置只计时一次，作者不认为 1.78 秒加速可复现，也未评分音频或唇同步。Sol-Attn 以 64 token 块估计重要性，对音频、文本和参考 token 所在块保持双向稠密；在 93,795 token 的算子测试中，RTX PRO 6000 与 RTX 5090 分别获得 3.55× 和 3.31× 加速。作者还报告了 B300 延迟优化（八卡 131.12→120.57 秒，四卡 306.87→246.03 秒，但布局随卡数变化）以及 Ascend 950 上的 EagleQBSA 与融合 MHMoE。

**「启示」** 作者认为，按路由头切分、通信与精度优化及多模态块稠密保留的稀疏注意力，使超大规模 MoE 扩散模型首日即可分布式服务；但显存收益、画质损失和端到端加速仍需可重复、受控的基准验证。

**标签**: `#MoE diffusion`, `#vLLM-Omni`, `#quantization`, `#distributed inference`, `#performance benchmarking`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：跨硬件的高效可靠 RL 训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在异步强化学习训练中，rollout 与训练并行，但请求调度、权重同步和长序列重算会随集群扩大成为瓶颈，vime v0.4.0 旨在提升跨硬件训练的效率与可靠性。

**「方案」** 作者将完全异步 rollout 扩展到多节点：Ray 节点并行调度、评分和过滤，全局调度器汇总样本组，PipelineRL 在权重同步时暂停解码并保留请求状态与 KV 缓存。在 2×16 NPU、Qwen3.5-35B-A3B 的 GRPO 测试中，单步 rollout 从 451.65 秒降至 383.24 秒（−15.15%），端到端吞吐从 5,576 升至 6,648 token/s（+19.22%）。权重更新接入 vLLM 原生 Weight Transfer，并用稀疏增量同步：各 Megatron worker 按位比较本地分片快照，只发送变化值和索引；Qwen3-30B-A3B 上平均载荷从 56.87 GiB 降至 0.38 GiB（−99.33%），同步时间从 31.63 秒降至 12.58 秒（−60.2%），且输出与完整检查点一致。在线投机解码让 DSpark/EAGLE3 草稿模型随策略更新，在 8 GPU、30 轮 GRPO 中，DSpark 将 rollout 提速 2.02 倍、完整训练步提速 1.21 倍。作者还加入 Weight Checker、Trace Replay 等一致性诊断与故障恢复机制，并原生支持 Ascend NPU、改进 ROCm。

**「启示」** 这些结果表明，把调度、权重传输和草稿模型更新解耦并针对稀疏性优化，可在保持权重同步一致性的前提下显著缩短 RL 训练循环；但文中数据来自作者选定模型与硬件，跨平台收益仍需独立验证。

**标签**: `#reinforcement learning`, `#vLLM`, `#weight synchronization`, `#speculative decoding`, `#distributed training`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [CNBC 年度回顾：2026 年华尔街在 AI 热潮与油价冲击中震荡](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 7.0/10

CNBC 的年度回顾显示，2026 年华尔街在 AI 投资热潮与伊朗战争引发的油价冲击之间大幅波动，标普 500 从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，但 11 月出现回调。美联储在 9 月实施 2023 年以来首次加息，12 月再次加息，将基准利率区间提高至 4.00%至 4.25%。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 伊朗战争于 2 月底爆发后，霍尔木兹海峡航运基本受阻；该海峡平时承担全球逾 20%的石油贸易，供应中断因此推高油价并重新引发通胀担忧。

**「影响」** 美国汽油价格在 3 月底升至每加仑 3.98 美元，高于 2 月底的 2.98 美元；到平安夜回落至 3.35 美元，但仍比一年前高 50 美分，直接影响驾车家庭。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Iran_war_fuel_crisis">2026 Iran war fuel crisis - Wikipedia</a></li>

</ul>
</details>

**标签**: `#US equities`, `#AI investment`, `#Federal Reserve`, `#Oil markets`, `#Bitcoin`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [古巴宣布与美国断交，称不会在压力下让步](https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail?traffic_source=rss) ⭐️ 9.0/10

古巴在美国空袭后宣布与美国断绝外交关系，总统米格尔·迪亚斯-卡内尔表示，尽管面临压力，古巴政府不会作出让步。古巴外长布鲁诺·罗德里格斯还表示，古巴领导人不会离开该岛。

rss · Al Jazeera · 12月29日 00:00

**「背景」** 据外部报道，美国于 12 月 28 日对哈瓦那港的军事设施和海军船厂发动空袭。迪亚斯-卡内尔称此次袭击“有限但完全无理”，造成一人受伤，并誓言对任何进一步侵略作出有力回应；罗德里格斯随后宣布古巴与美国断交，并暂停与美国在驱逐航班上的合作。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks">Cuba cuts diplomatic ties with US after attack, vows to... | Al Jazeera</a></li>
<li><a href="https://news.antiwar.com/2026/12/28/cuba-cuts-diplomatic-ties-with-us-suspends-deportation-flights-in-response-to-us-airstrikes/">Cuba Cuts Diplomatic Ties With US , Suspends Deportation Flights in...</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#Military conflict`, `#Diplomacy`, `#Geopolitics`

---

<a id="item-world-news-2"></a>
### [苏丹边境战事致数千人逃离](https://www.aljazeera.com/news/2026/12/29/thousands-flee-sudan-border-fighting-as-ethiopia-tensions-rise?traffic_source=rss) ⭐️ 7.0/10

数千人因苏丹边境地区的战斗逃离家园，苏丹与埃塞俄比亚之间的紧张关系升级。联合国秘书长警告，如果苏丹、埃塞俄比亚及地区大国不停止敌对行动，将产生“毁灭性后果”。报道未提供伤亡数字、具体地点或外交细节，因此冲突规模和责任归属尚无法确认。

rss · Al Jazeera · 12月29日 02:11

**「背景」** 据半岛电视台 12 月 27 日报道，苏丹东部加达里夫州靠近埃塞俄比亚边境的苏丹军队与快速支援部队战斗升级，数千人被迫逃离家园。同日，苏丹以跨境袭击指控为由宣布埃塞俄比亚为“侵略国”，外界担忧持续近四年的苏丹内战可能进一步外溢。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/27/thousands-flee-sudans-gallabat-as-army-rsf-battle-near-ethiopia-border">Sudan declares Ethiopia an aggressor state as thousands flee ...</a></li>
<li><a href="https://www.euronews.com/2026/12/27/sudan-declares-ethiopia-an-aggressor-state-over-alleged-cross-border-attacks">Sudan declares Ethiopia an ‘aggressor state’ over alleged... | Euronews</a></li>

</ul>
</details>

**标签**: `#Sudan conflict`, `#Ethiopia tensions`, `#humanitarian displacement`, `#UN diplomacy`, `#regional security`

---

<a id="item-world-news-3"></a>
### [加沙战争死亡人数升至 7.5 万](https://www.aljazeera.com/video/newsfeed/2026/12/28/75000-palestinians-killed-in-israels-genocidal-war-on-gaza?traffic_source=rss) ⭐️ 7.0/10

半岛电视台报道，随着安瓦尔·阿布·拉亚拉（Anwar Abu Rayala）被杀，自 2023 年 10 月以来在以色列对加沙的战争中死亡的巴勒斯坦人达到 7.5 万。该报道将这场战争称为“种族灭绝战争”，但这条简短消息没有说明死亡数字的统计来源或核实方式。

rss · Al Jazeera · 12月28日 21:59

**「背景」** 这一累计数字由加沙卫生部门发布；半岛电视台在相关报道中称，阿布·拉亚拉是该部门记录的第 7.5 万名死者，并称他是一名卫生工作者。此前公开汇编的伤亡记录显示，加沙战争死亡人数已超过 7.4 万。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Casualties_of_the_Gaza_war">Casualties of the Gaza war - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/israeli-attacks-on-gaza-kill-one-person-as-hospital-generators-fail">Death toll in Israel’s genocidal war on Gaza rises to 75 , 000 | Al Jazeera</a></li>
<li><a href="https://www.gulf-times.com/article/741062/region/gaza-war-death-toll-reaches-75000-health-ministry">Gaza war death toll reaches 75,000: health ministry - Gulf Times</a></li>

</ul>
</details>

**标签**: `#Gaza war`, `#Israel-Palestine`, `#humanitarian crisis`, `#conflict casualties`, `#Al Jazeera`

---

<a id="item-world-news-4"></a>
### [专家称美打击古巴违反国内国际法](https://www.aljazeera.com/news/2026/12/28/experts-say-us-strike-on-cuba-violates-domestic-and-international-law?traffic_source=rss) ⭐️ 7.0/10

国际法专家和国会民主党人回应据报的美国对古巴打击，指其违反国内法和国际法。民主党人誓言采取行动，专家呼吁国际社会予以谴责。

rss · Al Jazeera · 12月28日 20:02

**「背景」** 据维基百科条目，12 月 28 日美国对哈瓦那港发动空袭，此前美国对古巴实施了长达一年的燃料封锁，造成广泛经济和人道危机；该条目称这是自 1961 年猪湾事件以来美国对古巴最直接的军事行动。

**「影响」** 国会两党议员批评此次空袭，“八人帮”中的民主党人称事先未获简报，特朗普政府则反驳违法指控，显示行动在国会通报和合法性上存在争议。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/experts-say-us-strike-on-cuba-violates-domestic-and-international-law">Experts say US strike on Cuba violates domestic and ...</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/cuba-military-strike-us-congress-reaction">‘Gang of eight’ Democrats say they were not briefed on Cuba ...</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strike`, `#international law`, `#US Congress`, `#geopolitics`

---

<a id="item-world-news-5"></a>
### [苏丹宣布埃塞俄比亚为“侵略国”](https://www.aljazeera.com/video/newsfeed/2026/12/28/why-is-sudan-accusing-ethiopia-of-supporting-the-rsf?traffic_source=rss) ⭐️ 7.0/10

苏丹宣布埃塞俄比亚为“侵略国”，指控其协助 RSF 发动跨境袭击。这一认定使苏丹与埃塞俄比亚围绕苏丹冲突的争端公开升级。

rss · Al Jazeera · 12月28日 19:57

**「背景」** 苏丹外交部指控埃塞俄比亚进行军事干预，并向 RSF 提供军事和后勤支持，称对加达里夫州部分地区的袭击从埃塞俄比亚领土发起。边境战斗已导致数千人逃离，埃塞俄比亚边境城镇梅特马居民也报告因炮击和交火逃离，外界担忧苏丹冲突出现新战线。

**「影响」** 埃塞俄比亚否认袭击从其领土发起，并表示对边境冲突升级感到担忧，这意味着苏丹的“侵略国”认定目前是单方面指控，双方尚未形成共同说法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/27/thousands-flee-sudans-gallabat-as-army-rsf-battle-near-ethiopia-border">Sudan declares Ethiopia an aggressor state as... | Al Jazeera</a></li>
<li><a href="https://www.euronews.com/2026/12/27/sudan-declares-ethiopia-an-aggressor-state-over-alleged-cross-border-attacks">Sudan declares Ethiopia an ‘ aggressor state ’ over... | Euronews</a></li>
<li><a href="https://www.rfi.fr/en/africa/20261228-mon-8am-sudan-declares-ethiopia-aggressor-state-calls-for-emergency-un-meetingy">Sudan declares Ethiopia &#x27;aggressor state&#x27;, calls for ... - RFI</a></li>
<li><a href="https://www.reuters.com/world/africa/ethiopia-calls-sudan-border-conflict-alarming-denies-attacks-came-its-territory-2026-12-26/">Ethiopia calls Sudan border conflict alarming, denies ...</a></li>

</ul>
</details>

**标签**: `#Sudan conflict`, `#Ethiopia`, `#RSF`, `#regional diplomacy`, `#cross-border security`

---

<a id="item-world-news-6"></a>
### [亚洲股市上涨，未受美国打击古巴影响](https://www.aljazeera.com/economy/2026/12/29/asias-stock-markets-climb-shrugging-off-us-strikes-on-cuba?traffic_source=rss) ⭐️ 6.0/10

12 月 29 日，日本、韩国、台湾和香港股市上涨，投资者似乎未受美国打击古巴的影响。报道称，市场选择忽略袭击可能带来的冲击，但未说明上涨的具体驱动因素。报道也没有提供袭击的细节、规模或外交后果。

rss · Al Jazeera · 12月29日 02:30

**「背景」** 据外部资料，美国于 2026 年 12 月 28 日对古巴哈瓦那港的军事设施和海军船厂发动袭击，属于当年美国对古巴燃料封锁的一部分。古巴方面谴责这是“帝国主义侵略”，多国也作出反应。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.chinadaily.com.cn/world/special_coverage/6b324696e4b03ebf851a4d06">US military strike on Cuba - Chinadaily.com.cn</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail">US strikes Cuba live: Havana slams imperial aggression... | Al Jazeera</a></li>

</ul>
</details>

**标签**: `#US-Cuba tensions`, `#global markets`, `#Asia-Pacific equities`, `#geopolitics`

---

<a id="item-world-news-7"></a>
### [南澳维州发布灾难性林火风险警告](https://www.aljazeera.com/news/2026/12/29/southern-australia-warned-of-catastrophic-bushfire-risk?traffic_source=rss) ⭐️ 6.0/10

澳大利亚当局警告，维多利亚州和南澳大利亚州部分地区面临灾难性林火风险，高温和强风正在推高火险。相关地区已实施全面禁火。这是风险预警，并非已经发生重大火灾。

rss · Al Jazeera · 12月29日 00:56

**「背景」** 在澳大利亚的火险评级中，“灾难性”为最高级别；南澳 CFS 在 12 月 28 日发布的禁火与火险评级通告中建议居民执行丛林火灾生存计划，并称即使准备充分、建造良好且有防护的房屋在火灾中也可能不安全，应于当晚或次日清晨离开。据《卫报》报道，南澳与维州边境地区预计周二出现灾难性火险，气象局将高温、强风、干燥空气和高燃料载量列为促成因素。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/environment/2026/dec/29/fire-victoria-south-australia-catastrophic-danger-hot-windy-conditions">Catastrophic fire danger in Victoria and South Australia as...</a></li>
<li><a href="https://cfs.sa.gov.au/news-media/media/media-releases/cfs-fire-ban-and-fire-danger-rating-issued-28-december-2026-at-334-pm/">CFS Fire Ban and Fire Danger Rating issued 28 December 2026 ...</a></li>

</ul>
</details>

**标签**: `#Australia`, `#bushfires`, `#extreme weather`, `#public safety`

---

<a id="item-world-news-8"></a>
### [伊朗狱中英国夫妇绝食求国际援助](https://www.aljazeera.com/news/2026/12/28/british-couple-imprisoned-in-iran-plead-for-international-help?traffic_source=rss) ⭐️ 6.0/10

被关押在伊朗埃温监狱的英国夫妇克雷格·福尔曼和林赛·福尔曼正在绝食，并呼吁各国政府和国际机构帮助争取获释。报道未提供绝食开始时间、两人健康状况或相关政府回应等细节。

rss · Al Jazeera · 12月28日 23:34

**「背景」** 据公开资料，这对英国夫妇于 2025 年 1 月因间谍指控在伊朗被拘留，德黑兰革命法院于 2026 年 2 月 19 日判处两人各 10 年监禁，他们否认相关指控。另有报道称，林赛·福尔曼此前从卡尔恰克监狱转至埃温监狱，报道提到狱友死亡和绝食事件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Detention_of_Craig_and_Lindsay_Foreman">Detention of Craig and Lindsay Foreman - Wikipedia</a></li>
<li><a href="https://www.bbc.com/news/articles/clyznz0g700o">British detainee in Iran moved after prison deaths and hunger strikes</a></li>

</ul>
</details>

**标签**: `#Iran`, `#United Kingdom`, `#political prisoners`, `#human rights`, `#diplomacy`

---

<a id="item-world-news-9"></a>
### [扎姆法拉选举集会前袭击致至少 21 死](https://www.aljazeera.com/news/2026/12/28/gunmen-kill-at-least-21-in-nigerias-northwest-ahead-of-election-rally?traffic_source=rss) ⭐️ 6.0/10

据半岛电视台报道，尼日利亚西北部扎姆法拉州在一场选举集会前发生枪手袭击，造成至少 21 人死亡。报道称，近期该州一系列袭击已造成数十人死亡。现有报道未说明袭击者身份、袭击具体时间或选举集会的后续安排。

rss · Al Jazeera · 12月28日 23:01

**「背景」** 据 Voice of Emirates 12 月 23 日报道，12 月 22 日扎姆法拉州和尼日尔州的两起袭击造成至少 24 人死亡、40 多人被绑架，其中包括婚礼宾客，时间同样在选举前。

**「影响」** 对扎姆法拉州选民和竞选组织者而言，集会前发生致命袭击意味着参加政治活动和前往投票站的安全风险上升；《The Conversation》指出，尼日利亚北部的长期叛乱和匪盗活动持续威胁选民抵达投票站的能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.voiceofemirates.com/en/news/2026/12/23/gunmen-kill-24-people-and-abduct-more-than-40-including-wedding-guests-in-northern-nigeria/">Gunmen kill 24 and abduct more than 40 in northern Nigeria</a></li>
<li><a href="https://theconversation.com/nigerias-2027-elections-three-urgent-steps-to-protect-voters-and-electoral-integrity-297565">Nigeria ’s 2027 elections : three urgent steps to protect voters and...</a></li>

</ul>
</details>

**标签**: `#Nigeria`, `#Zamfara`, `#election security`, `#armed attacks`, `#West Africa`

---

<a id="item-world-news-10"></a>
### [特朗普为古巴军事打击辩护并援引门罗主义](https://www.aljazeera.com/news/2026/12/28/five-key-takeaways-from-donald-trumps-speech-about-the-us-strikes-in-cuba?traffic_source=rss) ⭐️ 6.0/10

半岛电视台报道，美国总统特朗普 12 月 28 日发表讲话，为美国对古巴的军事打击辩护，称其是国土安全所必需，并援引门罗主义主张美国在西半球的地区主导地位。所给材料只有一句摘要，未提供打击范围、伤亡、官方确认或国际反应等细节，相关说法尚无法从现有证据独立核实。

rss · Al Jazeera · 12月28日 21:57

**「背景」** 据维基百科相关条目，2026 年 12 月 28 日的行动针对哈瓦那港的古巴军事设施和海军船厂，属于 2026 年美国对古巴燃料封锁的一部分。据 NPR 报道，门罗和西奥多·罗斯福塑造了为美国干预拉美及其他地区提供理由的政策传统，特朗普此次援引门罗主义为其行动辩护。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.delawarepublic.org/npr-headlines/2026-12-28/trump-invokes-the-monroe-doctrine-to-justify-attacking-cuba-heres-its-history">Trump invokes the Monroe Doctrine to justify attacking Cuba ...</a></li>

</ul>
</details>

**标签**: `#geopolitics`, `#US foreign policy`, `#Cuba`, `#Monroe Doctrine`, `#military strikes`

---

<a id="item-world-news-11"></a>
### [加州锡克教寺庙遭针对性袭击 1 死 5 伤](https://www.aljazeera.com/news/2026/12/28/six-injured-in-targeted-attack-at-a-sikh-temple-in-california?traffic_source=rss) ⭐️ 6.0/10

美国加利福尼亚州弗伦奇坎普当局表示，当地一座锡克教寺庙发生枪击，被定性为“针对性”袭击，造成 1 人死亡、5 人受伤。当局称事件是孤立的，目前公共安全没有持续威胁。

rss · Al Jazeera · 12月28日 20:28

**「背景」** 据《纽约时报》报道，美国此前发生过针对锡克教社区的致命暴力事件：2012 年威斯康星州奥克里克一座锡克教寺庙的枪击造成 7 人死亡；2018 年加州中央谷地两名锡克教男子在数日内先后遭袭，其中一人是 71 岁的曼特卡居民。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/27/us/california-sikh-temple-shooting-french-camp.html">6 People Are Injured in Shooting at Sikh Temple in California</a></li>

</ul>
</details>

**标签**: `#United States`, `#gun violence`, `#religious targeting`, `#California`, `#public safety`

---

<a id="item-world-news-12"></a>
### [泰国最高法院暂停 25 名参议员职务](https://www.aljazeera.com/news/2026/12/28/thailands-supreme-court-suspends-25-senators-in-alleged-vote-rigging-case?traffic_source=rss) ⭐️ 6.0/10

泰国最高法院暂停了 25 名现任参议员的职务。选举委员会指控 77 人合谋在 2024 年参议院选举中买票并操纵投票结果。最高法院是在选举委员会提出指控后采取这一措施的。

rss · Al Jazeera · 12月28日 18:41

**「背景」** 争议源于 2024 年泰国参议院选举。选举委员会指称 77 人合谋买票和操纵投票结果，并将案件提交最高法院；维基百科时事门户将此事列为该次选举丑闻的一部分。

**「影响」** 被停职的 25 名参议员须暂停履行参议员职务，但在法院裁决前仍保留席位；在 77 名被指者中，另有 36 人是落选候选人，1 人已因虚假申报指控失去参议员身份。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Portal:Current_events">Portal:Current events - Wikipedia</a></li>
<li><a href="https://www.thaipbsworld.com/politics/574920">25 sitting senators suspended over Senate ... | Thai PBS World</a></li>
<li><a href="https://nypost.com/2026/12/28/world-news/thai-court-suspends-25-senators-in-vote-manipulation-case/">Thai court suspends 25 senators in vote manipulation case</a></li>

</ul>
</details>

**标签**: `#Thailand politics`, `#election integrity`, `#judiciary`, `#Southeast Asia`, `#corruption allegations`

---
{% endraw %}
