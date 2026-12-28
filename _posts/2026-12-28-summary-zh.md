---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 71 条内容中筛选出 25 条重要资讯。

---

**科技新闻**
1. [OpenSSH 10.7 发布：大量安全修复与经典密码学初步回应](#item-tech-news-1) ⭐️ 8.0/10
2. [人工智能法草案首次提请人大审议](#item-tech-news-2) ⭐️ 8.0/10
3. [Cacti 严重漏洞：特定 nginx 配置可免登录创建管理员](#item-tech-news-3) ⭐️ 8.0/10
4. [Rust 微信客户端替代项目 agent-wechat 登上 GitHub 日榜](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU 登上 GitHub 日榜：将复杂文档转为 LLM 可用格式](#item-tech-news-5) ⭐️ 7.0/10
6. [Anthropic 确认 Claude Desktop 加密设备检查模块并已关闭](#item-tech-news-6) ⭐️ 7.0/10
7. [M4 Max 运行 Linux 续航最高为 macOS 的 2.8 倍](#item-tech-news-7) ⭐️ 7.0/10
8. [Ansible Galaxy 因安全事件宕机超 24 小时](#item-tech-news-8) ⭐️ 7.0/10
9. [日本放宽无驾驶座自动驾驶车标准](#item-tech-news-9) ⭐️ 7.0/10
10. [中国发现针对 Windows AI 开发环境的窃密挖矿木马](#item-tech-news-10) ⭐️ 7.0/10
11. [宇树开源 Dex5-S 转笔与视觉遥操作技能](#item-tech-news-11) ⭐️ 7.0/10

**科技博客**
1. [MAGI-2 在 vLLM-Omni 上的首日支持](#item-tech-blog-1) ⭐️ 8.0/10
2. [vLLM Ascend：从分支到原生插件](#item-tech-blog-2) ⭐️ 8.0/10

**财经新闻**
1. [2026 年美股回顾：AI 热潮降温、油价冲击与美联储加息](#item-finance-news-1) ⭐️ 8.0/10

**国际新闻**
1. [美国打击古巴，此前数月石油封锁与警告](#item-world-news-1) ⭐️ 9.0/10
2. [古巴宣布与美国断交并誓言回应](#item-world-news-2) ⭐️ 8.0/10
3. [美空袭古巴后多家航司停飞绕行](#item-world-news-3) ⭐️ 7.0/10
4. [古巴官员谴责美国袭击并称已做好防御准备](#item-world-news-4) ⭐️ 7.0/10
5. [迈阿密古巴裔庆祝美国打击古巴](#item-world-news-5) ⭐️ 7.0/10
6. [苏丹流离失所母亲出售儿童营养糊](#item-world-news-6) ⭐️ 6.0/10
7. [民主党议员批评特朗普对古巴动武](#item-world-news-7) ⭐️ 6.0/10
8. [美国加州锡克教寺庙枪击致六人受伤](#item-world-news-8) ⭐️ 6.0/10
9. [抗议者拆毁哈西娜政党达卡办公室](#item-world-news-9) ⭐️ 6.0/10
10. [哈西娜流亡后首次回国被拒](#item-world-news-10) ⭐️ 6.0/10
11. [中国警告反制美国拟议 AI 芯片出口限制](#item-world-news-11) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 发布：大量安全修复与经典密码学初步回应](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布，面向运维人员和软件工程师，包含数量空前的缺陷修复，其中部分具有安全影响。发布说明称，在 10.6 到 10.7 之间的 2.5 个月里提交的变更量超过 2025 年全年。该版本也是 OpenSSH 项目对经典密码学不确定性上升的初步回应，重点关注有限域密码学和 256 位素数域椭圆曲线密码学。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 是 Linux 和 BSD 系统广泛使用的 SSH 客户端与服务器套件。10.7 发布前，项目在 10.6 之后收到大量安全缺陷报告；发布说明还列出 sshd 在部分禁用 PAM 的 Linux 构建中可被利用的密码认证绕过问题，并称根因在 sshd 之外但可在 sshd 中规避。

**「社区讨论」** 评论者关注实际部署与密码学细节：有人询问回归 ECDSA 后是否需担心 nonce 重用，并建议检查虚拟机随机数源等运维指引；也有人指出仍不支持 Ed448，且移除压缩会带来不便。另有评论认为更频繁发布未必让修复更快到达用户，因为 Debian stable 仍将 10.4/10.5/10.6 已修复的 CVE 标记为“不紧急”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">OpenSSH: Release Notes</a></li>
<li><a href="https://fosswire.org/news/openssh-107-ships-security-fixes-as-ai-assisted-bug-reports">OpenSSH 10.7 ships security fixes as AI-assisted bug reports ...</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#security`, `#cryptography`, `#open source`, `#release notes`

---

<a id="item-tech-news-2"></a>
### [人工智能法草案首次提请人大审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

12 月 28 日，《中华人民共和国人工智能法（草案）》首次提请十四届全国人大常委会第二十六次会议审议。草案共 6 章 81 条，拟建立人工智能协调机制、覆盖全生命周期的安全风险防治体系，以及分级分类治理和动态适应监管体系，并对不履行安全义务、导致安全风险或严重后果的行为规定法律责任。草案同时为各行业应用发展预留制度空间，但目前仅为初次审议，具体条款和执行细则尚未公开。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 全国人大常委会初次审议是法律草案进入立法程序后的第一轮审议，草案通常还需经过修改、再次审议和表决，才能成为正式法律。

**「影响」** 草案在要求全生命周期风险防治和分级分类监管的同时，明确为各行业应用发展预留制度空间；对人工智能企业而言，合规准备需覆盖从研发到部署运行的全过程，但具体义务和处罚标准仍待草案全文及后续审议明确。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cn.chinadaily.com.cn/a/202612/28/WS6b31f9c5e4b0e14252fd38fc.html">人 工 智 能 法 草 案 提请全 国 人 大常委会会议初次审议 - 中 国 日报网</a></li>

</ul>
</details>

**标签**: `#人工智能立法`, `#中国政策`, `#AI治理`, `#风险监管`, `#合规`

---

<a id="item-tech-news-3"></a>
### [Cacti 严重漏洞：特定 nginx 配置可免登录创建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 网络监控工具被披露一个 CVSS 9.8 的免登录漏洞，影响 1.2.0 至 1.2.31；在 nginx 未先检查文件是否存在就将请求交给 PHP-FPM 的配置下，攻击者可创建永久管理员账户。公告称尚无修复版本，概念验证代码已公开，目前没有确认的攻击，也尚无 CVE 编号，以 GHSA-qpc4-4j9q-wc9g 跟踪。研究人员已在实验室复现，并列出三种可阻止攻击的配置。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 是网络监控工具，其 Web 界面通常由 nginx 将请求转交 PHP-FPM 处理；外部分析将该问题归类为无需登录的认证绕过。若 nginx 在转发前不检查目标文件是否存在，PHP-FPM 可能按路径信息解析到其他 PHP 脚本，使未登录请求进入本应受保护的处理逻辑。

**「影响与处置」** 在受影响配置下，攻击者可创建永久管理员账户，因此公告建议限制访问、为 PHP 位置添加文件存在检查或设置 cgi.fix\_pathinfo=0，并审查账户与 SNMP 字符串。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ethiack.com/info-hub/cve-explained/ghsa-qpc4-4j9q-wc9g">GHSA-qpc4-4j9q-wc9g (Cacti auth bypass) explained | Ethiack</a></li>

</ul>
</details>

**标签**: `#安全漏洞`, `#Cacti`, `#nginx`, `#PHP-FPM`, `#网络监控`

---

<a id="item-tech-news-4"></a>
### [Rust 微信客户端替代项目 agent-wechat 登上 GitHub 日榜](https://github.com/thisnick/agent-wechat) ⭐️ 7.0/10

thisnick/agent-wechat 登上 GitHub 日榜，仓库当前显示 3,302 个星标，单日新增 873 个。项目使用 Rust 编写，仓库描述将其定位为面向桌面、命令行、API 和 AI 代理（OpenClaw）的开源微信客户端替代方案。上述数据来自 GitHub 趋势页，仓库描述未给出具体版本或发布说明。

github · thisnick · 12月28日 17:30

**「背景」** 根据项目文档，agent-wechat 旨在让微信账号在服务器上运行而无需微信应用，用户可通过命令行读取聊天、发送消息和文件，或基于 HTTP API 构建集成。其 OpenClaw 通道插件通过 Xvfb 中的微信桌面端轮询未读会话，再经 OpenClaw 运行时解析路由并派发回复。项目还提供 wechat-hub，可将完整的 wx serve 后端嵌入自有 Rust 二进制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/thisnick/agent-wechat">GitHub - thisnick / agent - wechat : Open source WeChat client ...</a></li>
<li><a href="https://thisnick.github.io/agent-wechat/">agent - wechat | agent - wechat</a></li>
<li><a href="https://www.npmjs.com/package/@agent-wechat/wechat">agent - wechat / wechat - npm</a></li>

</ul>
</details>

**标签**: `#open-source`, `#WeChat`, `#AI agents`, `#Rust`, `#API`

---

<a id="item-tech-news-5"></a>
### [MinerU 登上 GitHub 日榜：将复杂文档转为 LLM 可用格式](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

开源 Python 项目 opendatalab/MinerU 出现在 GitHub 每日趋势榜，该项目可将 PDF、Office 等复杂文档转换为供 LLM 和 Agentic 工作流使用的 Markdown/JSON。榜单显示其累计获得 88,049 个 Star，当日新增 1,076 个 Star。该条目反映的是项目热度，而非新版本发布或功能变更。

github · opendatalab · 12月28日 17:30

**「背景」** 在检索增强生成和智能体工作流中，模型通常需要结构化的 Markdown 或 JSON 文本，而复杂 PDF 和 Office 文档的版式、表格与多栏内容会增加解析难度。MinerU 的定位正是把这类文档转换为 LLM 可直接处理的格式。

**标签**: `#document parsing`, `#LLM workflows`, `#open source`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-6"></a>
### [Anthropic 确认 Claude Desktop 加密设备检查模块并已关闭](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 已确认 Claude Desktop 中曾包含名为 Umber Finch 的设备检查模块，并称该模块仅针对部分账号进行测试，用于识别账号农场和转售 Claude 访问权限的行为，且没有读取聊天内容，目前测试已关闭。离线测试显示，Windows 版该模块执行了 153 次系统查询并生成含 136 个字段的报告，涉及设备唯一标识、硬件、代理与监听端口、键鼠操作、安全启动与 TPM 状态、虚拟机特征，并检测 7890 端口是否运行 Clash 等代理内核。Claude Code 命令行版另有采集账号 ID、工作目录和 Git 分支等信息的逻辑；所谓“木马”的说法尚未得到独立技术分析证实。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 据 CyberNews 报道，一名开发者逆向分析 Claude Desktop 后发现名为 Umber Finch 的加密二进制文件，它会等待指令、扫描电脑并将报告回传 Anthropic。Data Studios 的报道称，Anthropic 将该模块描述为识别账号农场和转售者的测试，并称其未读取聊天内容。

**「影响」** 对使用 Claude Desktop 的用户而言，该模块已被关闭，但事件表明桌面客户端可能在未公开说明的情况下执行系统级查询；Anthropic 表示若未来将其纳入防滥用机制会进一步说明工作方式。使用 Claude Code 命令行版的开发者还需注意其另有采集账号 ID、工作目录和 Git 分支的逻辑。

**「社区讨论」** 有评论者指出，该模块以 255 KB 加密二进制随应用分发，本地没有解密密钥，且可由服务端开启并回传加密报告，即使检查网络流量也无法查看内容，认为这种分发方式本身值得质疑。另有评论者将风险扩展到 Claude Code 等连接第三方推理服务的工具，认为其具备完整 shell 权限，安全性取决于推理提供方是否可信。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cybernews.com/security/anthropic-claude-desktop-umber-finch-tracking/">Claude Desktop device-scanning module sparks spyware claims ...</a></li>
<li><a href="https://www.datastudios.org/post/anthropic-turns-off-umber-finch-device-check-claude-desktop">Anthropic turns off Umber Finch device check in Claude ...</a></li>

</ul>
</details>

**标签**: `#AI security`, `#privacy`, `#Claude Desktop`, `#software transparency`, `#Hacker News discussion`

---

<a id="item-tech-news-7"></a>
### [M4 Max 运行 Linux 续航最高为 macOS 的 2.8 倍](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

一份基准测试报告称，在 M4 Max MacBook 上运行 Linux 的续航最高可达 macOS 的 2.8 倍，空闲功耗也明显更低。报告作者给出的数据是 Linux 空闲功耗 2.56W、macOS 4.78W，对应约 39 小时与 21 小时的空闲续航，并称静态桌面下 GPU 唤醒为零、后台任务运行在能效核上。该结果来自单一来源，测试使用低亮度且仅采集 12 秒样本，因此应视为带条件的初步测量，而非已独立验证的结论。

hackernews · cwaffles · 12月28日 00:56 · [社区讨论](https://news.ycombinator.com/item?id=51080048)

**「背景」** 在 Apple Silicon 上运行 Linux 过去常伴随较高功耗和明显缩短的续航；外部报道将此次改善归因于针对 16 英寸 MacBook Pro M4 Max 的开源内核优化，使空闲功耗降至约 2.38W。

**「影响」** 对希望在 M4 Max MacBook 上以 Linux 作为主力开发环境的用户，这份报告提供了续航可能大幅优于 macOS 的具体数据点，但低亮度和 12 秒采样意味着实际全天续航仍需按自身负载复测。

**「社区讨论」** 评论者 kbuck 认为若数据成立，Linux 版 MacBook 会是更强的开发者笔记本；cwaffles 则补充了 2.56W 对 4.78W 的空闲功耗数据，并再次强调低亮度和 12 秒采样的限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://techtreesolution.com/en/blog/m4-max-linux-battery-efficiency-breakthrough">M4 Max on Linux: How Apple Silicon Achieves 2.8x Battery Life</a></li>

</ul>
</details>

**标签**: `#Linux on Apple Silicon`, `#power management`, `#battery life`, `#M4 Max`, `#benchmarking`

---

<a id="item-tech-news-8"></a>
### [Ansible Galaxy 因安全事件宕机超 24 小时](https://status.ansible.community/) ⭐️ 7.0/10

Ansible Galaxy 已持续宕机超过 24 小时，社区团队称正在调查一起安全事件，并已启动事件响应和遏制措施，目前没有恢复时间表。Ansible 社区团队的 John “Gundalow” Barker 表示，galaxy.ansible.com 因维护下线，社区领导层已知悉相关安全事件。该站点是 Ansible 自动化内容的重要分发平台，此次中断影响依赖其获取内容的用户。

hackernews · geerlingguy · 12月28日 00:46 · [社区讨论](https://news.ycombinator.com/item?id=51079983)

**「背景」** Ansible Galaxy 是 Ansible 社区用于分发自动化内容的站点；其状态页由社区维护，并明确不是 Red Hat 官方状态页。状态页记录的事件于 2026 年 12 月 26 日开启，显示 galaxy.ansible.com 返回 HTTP 503；Brandefense 的报道称，社区领导层在 12 月 28 日的更新中表示已将 Galaxy 下线作为遏制措施。

**「影响」** 依赖 Galaxy 获取 Ansible 自动化内容的用户和团队在恢复前无法从该站点下载内容，且因没有恢复时间表，难以安排后续获取或更新计划。

**「社区讨论」** 前 Ansible Galaxy 团队技术负责人 newswangerd 认为，Red Hat 在 12 月 23 日至新年期间的全公司停摆使此时发生故障尤其棘手，但按他离职前的做法仍应有人待命；他同时说明自己 2025 年 7 月已离职，不了解政策是否变化。另有评论者认为，在怀疑存在问题时让广泛使用的自动化分发平台下线是合理的安全取舍，但沟通可以更好；也有人声称 Galaxy 于 12 月 7 日遭入侵、此后下载的集合应检查，这一说法尚未得到独立证实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://status.ansible.community/">Ansible Community Status</a></li>
<li><a href="https://www.kbytechnologies.com/news-security/ansible-galaxy-down-since-26-december-2026-no-eta-git-install-workaround">Ansible Galaxy Down Since 26 December: No ETA, What to Do</a></li>
<li><a href="https://brandefense.io/security-news/ansible-community-galaxy-outage/">Ansible Community Galaxy Outage: Response - Brandefense</a></li>

</ul>
</details>

**标签**: `#Ansible`, `#security incident`, `#outage`, `#open source`, `#DevOps`

---

<a id="item-tech-news-9"></a>
### [日本放宽无驾驶座自动驾驶车标准](https://claypier.com/mlit-driverless-vehicle-safety-standards) ⭐️ 7.0/10

日本国土交通省修订车辆安全标准，自 12 月 27 日起，对不设驾驶座的自动驾驶车免除方向盘、踏板和后视镜等要求，但豁免仅限手动驾驶速度不超过每小时 6 公里的车辆；碰撞乘员保护标准的豁免只适用于无驾驶座货车，乘用车和巴士仍须达标。修订同时引入联合国 3 级、4 级自动驾驶国际标准，要求安全性不低于具备能力且谨慎的人类驾驶员，新型车从 2027 年 1 月 30 日起适用，继续生产车型从 2028 年 9 月 1 日起适用。

telegram · zaihuapd · 12月28日 02:34

**「背景」** 联合国已制定 3 级、4 级自动驾驶系统国际标准，日本此次修订将其技术要求纳入国内《道路运送车辆保安基准》，涵盖车辆安全、制造商管理体制以及投放市场后的监测等。

**「影响」** 对车企而言，无驾驶座车辆可不再安装方向盘、踏板和后视镜，但手动驾驶速度被限制在每小时 6 公里以内；无驾驶座乘用车和巴士仍须满足碰撞乘员保护标准，只有无驾驶座货车获豁免。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.trucknews.biz/article/s122836/">国土交通省／レベル4自动运転の国际基准を国内导入「运転席なし车両」...</a></li>

</ul>
</details>

**标签**: `#autonomous driving`, `#vehicle safety regulation`, `#Japan`, `#UN Level 3/4`, `#driverless vehicles`

---

<a id="item-tech-news-10"></a>
### [中国发现针对 Windows AI 开发环境的窃密挖矿木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构近日通报，境内发现一款针对 Windows 平台人工智能开发环境的木马病毒。该病毒伪装成 Windows 系统服务长期驻留后台，通过延时休眠、反调试等手段规避检测，可运行 7 款挖矿程序、挖掘 30 余个币种，并窃取 Claude Code、Cursor IDE、Telegram、Discord 及 18 款浏览器中保存的登录凭据。通报称，这可能造成敏感信息泄露和经济损失。

telegram · zaihuapd · 12月28日 06:00

**「背景」** 国家计算机病毒应急处理中心与计算机病毒防治技术国家工程实验室依托国家计算机病毒协同分析平台开展监测，并于 12 月 28 日发布预警报告。

**「影响」** 对使用 Claude Code、Cursor 等工具的 Windows 开发者而言，若设备曾感染，保存在这些应用和浏览器中的登录凭据可能已泄露，应更换相关凭据并检查异常的 CPU/GPU 占用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cverc.org.cn/head/zhaiyao/news20261228-fhxmmbd.htm">关于针对人工智能开发环境的复合型木马病毒攻击活动的预警报告</a></li>
<li><a href="https://m.gmw.cn/2026-12/28/content_1304599060.htm">我国境内发现针对人工智能开发环境的木马病毒</a></li>

</ul>
</details>

**标签**: `#AI安全`, `#恶意软件`, `#凭据窃取`, `#开发者工具`, `#挖矿木马`

---

<a id="item-tech-news-11"></a>
### [宇树开源 Dex5-S 转笔与视觉遥操作技能](https://x.com/UnitreeRobotics/status/2137506962111955271) ⭐️ 7.0/10

12 月 28 日，宇树宣布已完全开源 Dex5-S 灵巧手的转笔和视觉遥操作两项技能，代码分别放在两个 GitHub 仓库中。根据演示画面，视觉遥操作可用摄像头捕捉手部骨架并实时映射到 22 自由度机械手，设备反馈延迟为 2 至 3 毫秒，并支持校准、暂停、录制和切换摄像头。宇树称这些技能上手简单、效果不错，但现有材料未给出仓库链接或基准测试结果。

telegram · zaihuapd · 12月28日 13:37

**「背景」** 转笔技能建立在 SuperMimic 的世界模型强化学习流程上：该流程从 GPU 加速的 Isaac Lab 和 Newton 仿真中学习运动与手—笔接触，用于优化策略。外部资料显示，相关 unitree\_dex5s\_pen\_spin 仓库已于 12 月 18 日开源，训练对象是 22 关节的 Dex5-S 右手转动 250 毫米的笔。

**「影响」** Dex5-S 每只手为 22 自由度，因此这套视觉遥操作示例直接对应完整 22 自由度手型；使用该手型的开发者可参考其手部骨架到关节的映射，以及校准、暂停、录制和切换摄像头流程。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.robotlar.org/en/news/unitree-dex5-s-insansi-robot-eli-kalem-cevirme">Unitree Dex5-S Humanoid Robot Hand Pen Spinning Code</a></li>
<li><a href="https://github.com/unitreerobotics/unitree_dex5s_pen_spin">GitHub - unitreerobotics/unitree_dex5s_pen_spin: Dexterous ...</a></li>
<li><a href="https://www.unitree.com/mobile/Dex5-S/">Dex5-S Dexterous Hand 22 DoF per hand. Effortless dexterity ...</a></li>
<li><a href="https://shop.unitree.com/products/unitree-g1-%E5%89%AF%E6%9C%AC">Unitree Dex5-S Dexterous Hand – UnitreeRobotics</a></li>

</ul>
</details>

**标签**: `#robotics`, `#open source`, `#dexterous manipulation`, `#teleoperation`, `#computer vision`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [MAGI-2 在 vLLM-Omni 上的首日支持](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** MAGI-2 是 Sand.ai 的 482B 参数扩散 Transformer，可联合生成视频与立体声；其 36 个 MoE 层仅路由专家权重就达 864 GiB，720p 视频的稠密注意力每头还需评估约 514 亿个 token 对，显存与延迟因此成为服务化瓶颈。

**「方案」** vLLM-Omni 将 16 个路由头按头切到 8 个 Ulysses worker，每个 worker 独占 2 个头及 512 个专家；在专家选择前和归约后各做一次 all-to-all，使每 token 每头每方向只传一个 512 维向量。FlashInfer 按专家聚合 token 行并批量矩阵乘，配合 MXFP8/NVFP4 量化路由专家：在 8 张 B300 的同一 10 秒咖啡馆请求上，峰值显存从 BF16 的 173.42 GiB 降至 NVFP4 的 89.41 GiB（48.4%），生成时间仅从 113.36 秒变为 111.58 秒；作者强调只测一次，不能视为可复现的 1.78 秒加速，且 RGB 误差从 1.44 升至 7.23，音频与口型未评分。Sol-Attn 用 64-token 块摘要近似部分视频交互，同时保持音频、文本和参考块稠密，在 93,795 token 算子测试中于 RTX PRO 6000/5090 上加速 3.55×/3.31×，但 B300 视频基准仍用稠密注意力。DLO 将部分层常驻、其余层流式预取并与计算重叠；4 张 B300 上 28 层常驻、12 层流式时每步每 GPU 复制 71.61 GiB，匹配到的 92 次复制均按时完成，但 H100 上 Sol-Attn 使 6.25% 预取未及时完成，累计等待平均 180 ms，服务器时间仍从 62.16 秒降至 39.81 秒。B300 离线优化在 8 卡上把三组中位数均值从 131.12 秒降至 120.57 秒（8.0%），4 卡从 306.87 秒降至 246.03 秒（19.8%），但布局随卡数改变，不能单独归因于 GPU 翻倍。

**「启示」** 作者的核心结论是：MAGI-2 的服务化收益来自专家切分、量化、通信与卸载的协同设计，显存节省显著，但延迟提升依赖负载且常以输出变化为代价；单次计时、算子级测试和未评分的音频质量意味着这些结果仍需端到端验证。

**标签**: `#MoE serving`, `#diffusion models`, `#GPU memory optimization`, `#quantization`, `#distributed inference`

---

<a id="item-tech-blog-2"></a>
### [vLLM Ascend：从分支到原生插件](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 8.0/10

rss · vLLM Blog · 12月28日 00:00

**「背景」** vLLM Ascend 最初的目标是让升腾 NPU 原生运行 vLLM，避免维护滞后的厂商分支或在核心代码中散布设备判断。但早期整块替换 Worker、AttentionBackend 的做法，在需要为单个算子加速或支持前沿模型时，仍会因复制上游模型文件或分叉 runner 而重新积累维护债务。

**「方案」** 为此，团队与社区把扩展点下沉到更窄的边界：通过 entry\_points 完成平台发现与子进程扩展，用 CustomOp.register\_oot 在构造期替换算子并重排 FRACTAL\_NZ 权重，用 PluggableLayer 融合 MLA 等多算子模块，并以 Triton Dispatcher 按对象身份重绑定 gumbel\_sample 等非 nn.Module 内核。KV 缓存则通过可插拔 dtype 处理器、异构 KVCacheSpec 和 AscendKVCacheConfigBuilder 描述多组件页、稀疏索引与主机/设备放置，静态图由 BreakableACLGraphWrapper 和 UpdatableGraph 实现免编译捕获与原地刷新。例如 MMEncoderAttention 统一后，Qwen2.5-VL 等数十个视觉和音频模型文件可共享同一 NPU 实现，旧 monkey-patch 得以删除。临时补丁按加载阶段集中管理并记录退役计划；Day-0 模型先以 ModelRegistry 外置孵化，稳定后再与 \#sig-extensible-hardware 共同上游化。CI 侧用静态 AST 接口分析检查上游 PR，并以固定版本和上游 main 双基线运行 NPU 测试。

**「启示」** 作者认为，硬件后端要兼顾 Day-0 交付与长期收敛，关键不是分叉，而是把临时适配限制在可退役的补丁中，并持续把稳定模式沉淀为上游可复用的窄接口与数据就绪契约。Model Runner V2 的同步时序契约仍是待解问题。

**标签**: `#vLLM`, `#hardware plugins`, `#Ascend NPU`, `#KV cache`, `#CI compatibility`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [2026 年美股回顾：AI 热潮降温、油价冲击与美联储加息](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC 的年终回顾显示，2026 年华尔街在 AI 热潮推动下先创纪录后回落，标普 500 指数从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，11 月出现明显下跌。

rss · CNBC Finance · 12月28日 16:16

**「背景」** 2026 年 2 月底爆发的伊朗战争使霍尔木兹海峡航运量自战争开始至 12 月 20 日下降近 96%，而该海峡通常承担全球约五分之一液化天然气和约 2000 万桶/日石油运输。

**「影响」** 油价冲击把美国汽油价格从 2 月底的每加仑 2.98 美元推高至 3 月底的 3.98 美元，年底回落至 3.35 美元，仍比一年前高 50 美分，直接增加车主支出。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thedailyenergy.com/strait-of-hormuz-oil-flows/">What Happens When the Strait of Hormuz Closes? | TDE</a></li>

</ul>
</details>

**标签**: `#AI stocks`, `#Federal Reserve`, `#oil shock`, `#market volatility`, `#IPOs`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [美国打击古巴，此前数月石油封锁与警告](https://www.aljazeera.com/news/2026/12/28/how-months-of-oil-blockades-rhetoric-preceded-the-us-strikes-on-cuba?traffic_source=rss) ⭐️ 9.0/10

半岛电视台报道，美国对古巴发动了军事打击，而在此前数月，美国实施了石油封锁，特朗普多次称古巴为“失败国家”并暗示可能采取军事行动。报道将此次打击置于持续数月的施压与封锁背景之下，但所给内容未提供打击规模、伤亡或美方正式确认等细节。

rss · Al Jazeera · 12月28日 14:33

**「背景」** 据维基百科条目，2026 年古巴危机始于 1 月美国对古巴实施燃料封锁，导致燃料短缺并引发经济和人道主义危机；《纽约时报》的时间线则称，1 月 30 日特朗普政府威胁对向古巴出售或提供石油的国家加征关税。这些措施显示，在打击报道出现前，美方已通过燃料封锁和关税威胁向古巴施压。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_fuel_blockade_on_Cuba">2026 United States fuel blockade on Cuba - Wikipedia</a></li>
<li><a href="https://www.nytimes.com/2026/12/28/world/americas/trump-cuba-pressure-oil.html">Key Moments Leading to the U.S. Strike on Cuba</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strikes`, `#oil blockade`, `#geopolitics`, `#Trump administration`

---

<a id="item-world-news-2"></a>
### [古巴宣布与美国断交并誓言回应](https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks?traffic_source=rss) ⭐️ 8.0/10

古巴总统米格尔·迪亚斯-卡内尔称，美国对哈瓦那的袭击“完全没有正当理由”，造成一人受伤；据半岛电视台报道，古巴已宣布切断与美国的外交关系，并誓言对任何进一步袭击作出强力回应。报道未提供袭击的更多细节，也未说明是否有独立核实。

rss · Al Jazeera · 12月28日 13:03

**「背景」** 据 Axios 同日报道，古巴是在美国总统特朗普授权对哈瓦那实施空袭后宣布断交的；迪亚斯-卡内尔表示将采取一切合法措施自卫，但希望“防止军事升级”。CNN 同日直播报道称，特朗普在被问及古巴政权离开权力的期限或面临进一步军事行动时未给出期限，并提到美国与伊朗已持续 11 个月的战争。

**「影响」** 断交使两国自 2015 年 7 月 20 日恢复的外交关系再次中断；加勒比共同体（CARICOM）已在 12 月 27 日提出斡旋，试图避免美国对古巴的军事行动升级。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">Cuba latest: US attacks Cuba with airstrikes on Havana ... | CNN Politics</a></li>
<li><a href="https://www.axios.com/2026/12/28/cuba-us-airstrikes-havana-president-response">Cuba&#x27;s president condemns U.S. strikes, warns of military ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Cuba%E2%80%93United_States_relations">Cuba – United States relations - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/27/caricom-offers-to-mediate-between-cuba-and-the-us-amid-rising-tensions">CARICOM offers to mediate between Cuba and the US ... | Al Jazeera</a></li>

</ul>
</details>

**标签**: `#Cuba-US relations`, `#diplomacy`, `#military escalation`, `#Latin America`, `#breaking news`

---

<a id="item-world-news-3"></a>
### [美空袭古巴后多家航司停飞绕行](https://www.aljazeera.com/economy/2026/12/28/major-airlines-halt-flights-to-cuba-after-us-air-strikes?traffic_source=rss) ⭐️ 7.0/10

在美国对古巴发动空袭、美国联邦航空管理局延长古巴空域限制后，多家主要航空公司已暂停飞往古巴的航班，并改道避开古巴领空。报道未提供停飞规模、持续时间或航空公司完整名单。

rss · Al Jazeera · 12月28日 17:12

**「背景」** 美国联邦航空管理局在美方宣布对古巴实施“精确打击”后，将古巴空域对商业航班关闭；美方称打击目标是古巴的无人机和导弹项目。

**「影响」** 拥有最多古巴航线的美国航空（American Airlines）在空域关闭后取消了当日往返古巴的航班，并开始改道受限制影响的航线。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/28/cuba-flights-halted-after-us-attack.html">FAA bars U . S . commercial flights from Cuban airspace after attack...</a></li>
<li><a href="https://www.cbsnews.com/miami/live-updates/cuba-military-strike-updates-south-florida-reactions/">Live updates on U . S . military action in Cuba : What&#x27;s next and how is...</a></li>
<li><a href="https://www.traveldailynews.com/aviation/cuba-airspace-restrictions-airlines/">Cuba airspace restrictions disrupt airline operations</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#US military action`, `#aviation disruption`, `#airspace restrictions`, `#geopolitics`

---

<a id="item-world-news-4"></a>
### [古巴官员谴责美国袭击并称已做好防御准备](https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know?traffic_source=rss) ⭐️ 7.0/10

古巴官员谴责美国发动的袭击，称其毫无正当理由，并表示古巴军队已做好击退侵略、捍卫主权的准备。该报道未提供袭击目标、规模、伤亡或美方确认等细节，因此袭击本身仍缺乏独立佐证。

rss · Al Jazeera · 12月28日 15:22

**「背景」** 据半岛电视台同日报道，美方袭击了哈瓦那的一处军事设施和海军造船厂，并称摧毁了对其构成威胁的无人机和导弹设施；另一篇实时报道称，美军战机对哈瓦那港口和军事地点实施了 32 次打击。

**「影响」** 美国国内出现跨党派质疑，参议院民主党领袖舒默批评此次空袭，并称未就计划中的袭击征询他。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | Donald... | Al Jazeera</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba">US strikes Cuba live: Trump claims Havana attack... | Al Jazeera</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**标签**: `#geopolitics`, `#US-Cuba relations`, `#military strike`, `#international security`, `#breaking news`

---

<a id="item-world-news-5"></a>
### [迈阿密古巴裔庆祝美国打击古巴](https://www.aljazeera.com/video/newsfeed/2026/12/28/cubans-in-miami-celebrate-us-strikes-on-cuba?traffic_source=rss) ⭐️ 7.0/10

半岛电视台报道称，迈阿密的古巴裔人士庆祝美国对古巴发动打击。该报道仅提供标题，未说明打击的具体目标、规模、时间或美方确认情况，也未提供庆祝活动的细节。

rss · Al Jazeera · 12月28日 14:45

**「背景」** 据 CNN 报道，美国总统特朗普于 12 月 28 日宣布对古巴首都发动打击，哈瓦那港可见浓烟。半岛电视台同日报道，古巴随后宣布与美国断交，并警告将对任何进一步攻击作出武力回应。

**「影响」** 迈阿密小哈瓦那的古巴流亡社区上街庆祝，警方被迫封闭道路以控制人群。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">Cuba latest: US attacks Cuba with airstrikes on Havana... | CNN Politics</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks">Cuba cuts diplomatic ties with US after attack, vows to... | Al Jazeera</a></li>
<li><a href="https://www.theguardian.com/us-news/2026/dec/28/cuban-americans-miami-strike-reaction">Cuban Americans in Miami hail Trump and celebrate US strikes on ...</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#US foreign policy`, `#military strikes`, `#diaspora reaction`, `#geopolitics`

---

<a id="item-world-news-6"></a>
### [苏丹流离失所母亲出售儿童营养糊](https://www.aljazeera.com/features/2026/12/28/displaced-darfur-mothers-sell-childrens-food-paste-to-cover-family-needs?traffic_source=rss) ⭐️ 6.0/10

在苏丹达尔富尔的一处流离失所者营地，贫困的母亲们将开给儿童的营养不良治疗糊拆分后出售，以购买基本生活用品。报道显示，这些家庭因流离失所和物资匮乏而难以满足基本需求，只能通过出售部分儿童治疗食品来换取现金。

rss · Al Jazeera · 12月28日 16:58

**「背景」** 自 2023 年爆发的苏丹内战已造成大规模平民流离失所和人道主义危机。无国界医生组织在 2026 年 12 月 7 日指出，冲突、饥饿、通胀和援助削减正推动达尔富尔及乍得东部营养不良加剧，食品价格越来越难以负担。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sudanese_civil_war_%282023%E2%80%93present%29">Sudanese civil war (2023–present) - Wikipedia</a></li>
<li><a href="https://www.doctorswithoutborders.ca/sudan-hunger-and-conflict-drive-displacement-as-drought-and-aid-cuts-worsen-malnutrition/">Sudan: Hunger and conflict drive displacement as drought and ...</a></li>

</ul>
</details>

**标签**: `#Sudan`, `#Darfur`, `#humanitarian crisis`, `#displacement`, `#food insecurity`

---

<a id="item-world-news-7"></a>
### [民主党议员批评特朗普对古巴动武](https://www.aljazeera.com/news/2026/12/28/us-congress-reacts-to-trumps-military-attack-on-cuba?traffic_source=rss) ⭐️ 6.0/10

美国国会民主党议员公开批评总统特朗普对古巴发动军事攻击，指其绕过国会、加剧紧张局势，并将美国拖入又一场冲突。现有报道未提供袭击范围、伤亡、官方确认或国际反应等细节，相关说法仍缺乏进一步佐证。

rss · Al Jazeera · 12月28日 16:39

**「背景」** 据维基百科相关条目，美国于 2026 年 12 月 28 日对哈瓦那港的古巴军事设施和海军造船厂发动袭击。半岛电视台同日报道，特朗普称此次打击旨在“消除”古巴的无人机和导弹项目，并称美方摧毁了威胁美国的无人机和导弹阵地。

**「影响」** 联合国秘书长及多国领导人谴责此次袭击违反国际法，特朗普则否认相关指控；这使美国与联合国及多国政府在外交层面出现公开对立。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | Donald... | Al Jazeera</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba">Trump says US launched strike against Cuba | News | Al Jazeera</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Trump hints at possible further US attacks on Cuba ... | The Guardian</a></li>

</ul>
</details>

**标签**: `#US foreign policy`, `#Cuba`, `#US Congress`, `#military conflict`, `#geopolitics`

---

<a id="item-world-news-8"></a>
### [美国加州锡克教寺庙枪击致六人受伤](https://www.aljazeera.com/video/newsfeed/2026/12/28/sikh-temple-shooting-in-california-leaves-multiple-injured?traffic_source=rss) ⭐️ 6.0/10

美国加利福尼亚州圣华金县一座锡克教寺庙发生枪击事件，造成六人受伤。半岛电视台的简短报道未说明枪手动机、是否有人死亡或嫌疑人情况。

rss · Al Jazeera · 12月28日 14:19

**「已知细节」** 据《纽约时报》和《今日美国》报道，枪击发生在 12 月 27 日（周日），当局认为这是一起有针对性的袭击，至少六人被送往医院，伤情严重程度当时尚不清楚，并提到可能有其他嫌疑人。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/27/us/california-sikh-temple-shooting-french-camp.html">6 People Are Injured in Shooting at Sikh Temple in California</a></li>
<li><a href="https://www.usatoday.com/story/news/nation/2026/12/27/sikh-temple-shooting-california--live/93392823007/">Suspect detained after Sikh temple shooting leaves multiple ...</a></li>

</ul>
</details>

**标签**: `#United States`, `#California`, `#Gun violence`, `#Sikh community`, `#Societal developments`

---

<a id="item-world-news-9"></a>
### [抗议者拆毁哈西娜政党达卡办公室](https://www.aljazeera.com/video/newsfeed/2026/12/28/protesters-demolish-party-office-of-ousted-bangladeshi-pm-sheikh-hasina?traffic_source=rss) ⭐️ 6.0/10

在孟加拉国首都达卡，抗议者使用挖掘机拆毁了一处人民联盟办公室。该党是被罢免的前总理谢赫·哈西娜所属的政党，此次破坏发生在 2024 年大规模抗议后的持续动荡中。报道未说明事件的具体日期、是否有人受伤或被捕。

rss · Al Jazeera · 12月28日 14:11

**「背景」** 2024 年，孟加拉国爆发大规模抗议并导致时任总理谢赫·哈西娜下台。她领导的人民联盟由此成为持续政治动荡和公众愤怒的焦点。

**「影响」** 维基百科条目显示，人民联盟在孟加拉国已被取缔；此次达卡办公室遭拆毁意味着该党失去一处实体办公场所，其公开组织活动面临直接限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Awami_League">Awami League - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Bangladesh`, `#Sheikh Hasina`, `#Awami League`, `#political unrest`, `#South Asia`

---

<a id="item-world-news-10"></a>
### [哈西娜流亡后首次回国被拒](https://www.aljazeera.com/news/2026/12/28/sheikh-hasina-denied-entry-into-bangladesh-in-first-attempt-since-2024-exile?traffic_source=rss) ⭐️ 6.0/10

孟加拉国前总理谢赫·哈西娜在 2024 年流亡后首次尝试回国时被拒绝入境，她表示将于下月再次尝试。哈西娜目前面临死刑判决。

rss · Al Jazeera · 12月28日 14:06

**「背景」** 哈西娜曾于 1996 年至 2001 年及 2009 年至 2024 年两度出任孟加拉国总理，2024 年辞职后流亡印度。据《卫报》和《印度教徒报》报道，她于 12 月 28 日经印度西孟加拉邦的佩特拉波莱陆路口岸尝试入境，这是她两年来首次公开露面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sheikh_Hasina">Sheikh Hasina - Wikipedia</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/ousted-prime-minister-sheikh-hasina-denied-entry-into-bangladesh">Ousted prime minister Sheikh Hasina denied entry into Bangladesh</a></li>
<li><a href="https://www.thehindu.com/news/international/sheikh-hasina-return-to-bangladesh-awami-league-west-bengal-border-protests-celebrations-live-updates-december-28-2026/article71863153.ece">Denied entry to Bangladesh , Sheikh Hasina says she will attempt ...</a></li>

</ul>
</details>

**标签**: `#Bangladesh politics`, `#Sheikh Hasina`, `#exile`, `#political transition`, `#South Asia`

---

<a id="item-world-news-11"></a>
### [中国警告反制美国拟议 AI 芯片出口限制](https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions?traffic_source=rss) ⭐️ 6.0/10

中国警告称，如果美国实施拟议中的 AI 芯片出口限制，中方将采取“坚决反制措施”。公开报道未说明拟议规则的具体范围、生效时间或涉及芯片型号，因此这仍是对潜在政策的警告，而非已实施措施。

rss · Al Jazeera · 12月28日 13:11

**「背景」** 此前，美国参议院于 12 月 20 日通过一项出口管制法案；路透社 12 月 21 日报道称，该法案将要求华盛顿拒绝向在中国运营的公司发放用于出口最强大 AI 芯片的许可证。

**「影响」** 若该法案生效，在中国运营的企业将无法获得最强大 AI 芯片的出口许可；现有美国限制已禁止中国直接获得最先进 AI 芯片，拟议立法是在此基础上进一步收紧。北京表示将采取反制措施保护本国企业。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/">How a new US bill aims to limit chip access for China&#x27;s AI ...</a></li>
<li><a href="https://www.theguardian.com/us-news/2026/dec/20/senate-passes-chip-export-control-bill-nvidia">US Senate passes export-control bill amid Nvidia concerns</a></li>
<li><a href="https://www.reuters.com/legal/government/us-senate-passes-export-control-legislation-amid-nvidia-concerns-2026-12-20/">US Senate passes export-control legislation amid Nvidia ...</a></li>
<li><a href="https://apnews.com/article/china-us-restrictions-chips-ai-nvidia-29ab5417399aa13a38c2d23db64baa0e">China warns of countermeasures if US proceeds with AI export ...</a></li>
<li><a href="https://www.npr.org/2026/12/22/g-s1-160810/china-warns-of-countermeasures-if-u-s-enacts-congress-ai-export-controls">China warns of countermeasures if U.S. enacts Congress&#x27; AI ...</a></li>

</ul>
</details>

**标签**: `#US-China relations`, `#AI chip export controls`, `#semiconductors`, `#geopolitics`, `#trade policy`

---
{% endraw %}
