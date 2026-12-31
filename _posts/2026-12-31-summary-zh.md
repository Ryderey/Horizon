---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 76 条内容中筛选出 24 条重要资讯。

---

**科技新闻**
1. [40C3 演讲：终端转义序列指纹识别](#item-tech-news-1) ⭐️ 8.0/10
2. [NIST 设 2027 年禁用期限，美五机构呼吁后量子迁移](#item-tech-news-2) ⭐️ 8.0/10
3. [agent-sprite-forge：Agent 技能生成可玩 2D 网页游戏](#item-tech-news-3) ⭐️ 7.0/10
4. [OpenBMB VoxCPM2 无分词器多语言 TTS 登上趋势榜](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU 登上 GitHub 每日趋势榜](#item-tech-news-5) ⭐️ 7.0/10
6. [nv-uefi-unlocker 声称解锁 NVIDIA GPU 屏蔽核心](#item-tech-news-6) ⭐️ 7.0/10
7. [NIST 密码算法过渡与弃用时间表](#item-tech-news-7) ⭐️ 7.0/10
8. [Ladybird 独立浏览器引擎推出 Windows alpha](#item-tech-news-8) ⭐️ 7.0/10
9. [USB-C 的复杂性与兼容性故障](#item-tech-news-9) ⭐️ 7.0/10
10. [小米发布 Xiaomi-Robotics-2 具身模型](#item-tech-news-10) ⭐️ 7.0/10

**财经新闻**
1. [美联储纪要显示多数官员预计进一步加息](#item-finance-news-1) ⭐️ 9.0/10
2. [市场监管总局发布外卖补贴规范十条](#item-finance-news-2) ⭐️ 9.0/10
3. [两部门赴比亚迪、赛力斯等企业督导优化账期管理](#item-finance-news-3) ⭐️ 8.0/10

**国际新闻**
1. [霍尔木兹海峡更多油轮触雷起火](#item-world-news-1) ⭐️ 8.0/10
2. [半岛电视台摄像师在苏丹无人机袭击中身亡](#item-world-news-2) ⭐️ 7.0/10
3. [古巴领导人谴责美国袭击呼吁团结](#item-world-news-3) ⭐️ 7.0/10
4. [以军空袭的黎波里，为 6 月以来首次袭击黎巴嫩北部](#item-world-news-4) ⭐️ 7.0/10
5. [克宫称乌克兰和平谈判或于 1 月举行](#item-world-news-5) ⭐️ 7.0/10
6. [联黎部队授权结束，古特雷斯赞扬](#item-world-news-6) ⭐️ 6.0/10
7. [印尼巴布亚骚乱致至少 62 死，领导人呼吁和谈](#item-world-news-7) ⭐️ 6.0/10
8. [联合国呼吁紧急行动应对古巴反对派领袖被拘](#item-world-news-8) ⭐️ 6.0/10
9. [破纪录冬季风暴袭击加州，数百万人受影响](#item-world-news-9) ⭐️ 6.0/10
10. [苏丹向联合国提交埃塞无人机袭击证据](#item-world-news-10) ⭐️ 6.0/10
11. [希腊 1 月 1 日起执行 15 岁以下社交媒体禁令](#item-world-news-11) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [40C3 演讲：终端转义序列指纹识别](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 8.0/10

在 40C3 大会上，一场题为“Fingerprinting the Terminally Online”的演讲探讨终端模拟器在接收精心构造的转义序列时会泄露多少可识别信息。演讲结合社区中的指纹识别技术案例和使用场景，讨论终端指纹识别。现有材料未提供具体泄露指标或独立实测结果。

hackernews · ryan-c · 12月30日 13:37 · [社区讨论](https://news.ycombinator.com/item?id=51118740)

**「背景」** 终端转义序列的安全问题由来已久：大会页面介绍，PK Safe ANSI 在 20 世纪 90 年代阻止了键盘重映射攻击，HD Moore 2003 年的论文则重点讨论了通过窗口标题应答实施命令注入。此次演讲把关注点从代码执行转向信息泄露。

**「影响」** 对终端和系统开发者而言，不可信程序输出中的转义序列可能被用来区分终端软件；在需要隐藏客户端环境的场景中，应评估应答类转义序列带来的暴露面。

**「社区讨论」** 评论者 jquast 报告可用 Unicode 宽度测量和光标位置报告延迟识别终端，icecheese 则给出字体检测帮助 ASCII 艺术编辑器准确导出 PNG/GIF 的实际用例；nuc1e0n 认为依赖不可靠启发式自动检测本身是隐私侵入，主张直接询问用户。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/fingerprinting-the-terminally-online-lies-damned-l/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>
<li><a href="https://events.ccc.de/congress/2026/hub/event/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>

</ul>
</details>

**标签**: `#terminal emulators`, `#fingerprinting`, `#privacy`, `#escape sequences`, `#security`

---

<a id="item-tech-news-2"></a>
### [NIST 设 2027 年禁用期限，美五机构呼吁后量子迁移](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美国国家安全局等五家机构于 12 月 30 日发布联合声明，呼吁加速向后量子密码迁移；NIST 同日更新指南，将小于 384 位的椭圆曲线算法列为已弃用，并规定 2027 年 12 月 31 日后禁用。指南点名 DSA、已弃用的 Diffie-Hellman 组、配对密码以及 P-256、Ed25519 等椭圆曲线算法，称前三类最脆弱、需立即缓解。RSA 等算法将在 2028 年底后弃用，2032 年底后拟全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 椭圆曲线密码（ECC）是基于有限域上椭圆曲线代数结构的公钥密码方法，P-256、Ed25519 等常用算法属于这一类别。

**「影响」** 使用 P-256、Ed25519 等小于 384 位椭圆曲线算法的组织需在 2027 年底前完成替换或升级，否则将不符合更新后的 NIST 指南；DSA、已弃用 Diffie-Hellman 组和配对密码则需立即采取缓解措施。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Elliptic-curve_cryptography">Elliptic - curve cryptography - Wikipedia</a></li>

</ul>
</details>

**标签**: `#后量子密码`, `#NIST`, `#密码学标准`, `#网络安全`, `#软件迁移`

---

<a id="item-tech-news-3"></a>
### [agent-sprite-forge：Agent 技能生成可玩 2D 网页游戏](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 7.0/10

GitHub 上的 Python 项目 0x0funky/agent-sprite-forge 提供一组 agent 技能，可把请求转成 2D 游戏角色、动作和地图，并已扩展到可直接在浏览器游玩的完整游戏。项目当前累计 14,957 星，单日新增 2,326 星；所给材料未说明具体版本、支持范围或生成质量。

github · 0x0funky · 12月31日 03:23

**「背景」** 据第三方目录 github.day 的记录，该项目为 Claude Code、Codex 和 Grok 提供技能，可把一张主图转成游戏角色的动作动画。项目演示片还称，片中的场景、女主角、Boss、装备和特效均由 ASF 制作。

**「影响」** 对需要快速制作 2D 游戏原型的开发者，该项目把角色、动作、地图和浏览器可玩游戏放在同一套 agent 技能中；但材料未说明导出格式、引擎兼容性或生成质量，实际采用前需要验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/0x0funky/agent-sprite-forge">GitHub - 0 x 0 funky / agent - sprite - forge : Agent skills that turn a request...</a></li>
<li><a href="https://github.day/resources/agent-sprite-forge">agent - sprite - forge : Agent Skill for generating… | github .day</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#game development`, `#2D art`, `#Python`, `#open source`

---

<a id="item-tech-news-4"></a>
### [OpenBMB VoxCPM2 无分词器多语言 TTS 登上趋势榜](https://github.com/OpenBMB/VoxCPM) ⭐️ 7.0/10

OpenBMB 的 VoxCPM 仓库登上 GitHub 每日趋势榜，项目定位为无分词器的多语言语音生成 TTS，并提供创意音色设计与逼真声音克隆。仓库使用 Python，当前显示 46,823 个星标，单日新增 495 个。所给趋势条目未列出模型规模、支持语言数量或基准测试结果。

github · OpenBMB · 12月31日 03:23

**「背景」** 据项目页面介绍，VoxCPM2 是 2B 参数的无分词器 TTS 模型，基于超过 200 万小时多语言语音数据训练，支持 30 种语言、音色设计、可控声音克隆和 48kHz 输出，并以 Apache 2.0 开源。另有介绍称其采用扩散-自回归骨干，支持九种中文方言，并可从 16kHz 参考音频生成 48kHz 输出。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/OpenBMB/VoxCPM">OpenBMB / VoxCPM : VoxCPM 2 : Tokenizer - Free TTS for Multilingual ...</a></li>
<li><a href="https://explainx.ai/blog/voxcpm2-tokenizer-free-tts-multilingual-voice-cloning-2026">VoxCPM 2 : The 2B Parameter Tokenizer - Free TTS ... | explainx.ai Blog</a></li>
<li><a href="https://tokenstack.smoldev.com/posts/voxcpm2/">VoxCPM 2 : 2B tokenizer - free TTS in 30 languages · token_stack</a></li>

</ul>
</details>

**标签**: `#text-to-speech`, `#open-source`, `#multilingual`, `#voice-cloning`, `#Python`

---

<a id="item-tech-news-5"></a>
### [MinerU 登上 GitHub 每日趋势榜](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

开源项目 MinerU 登上 GitHub 每日趋势榜。该项目使用 Python 编写，可将 PDF、Office 等复杂文档转换为供大模型使用的 Markdown 或 JSON，面向 Agentic 工作流。榜单显示其累计获得 89,865 个 stars，单日新增 403 个。

github · opendatalab · 12月31日 03:23

**「背景」** 复杂文档通常包含版式、表格等结构，直接输入大模型前往往需要先解析并转换为结构化文本。MinerU 的定位正是把这类文档整理成 Markdown 或 JSON，以便用于检索增强生成和智能体流程。

**标签**: `#open-source`, `#document-parsing`, `#LLM workflows`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-6"></a>
### [nv-uefi-unlocker 声称解锁 NVIDIA GPU 屏蔽核心](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 7.0/10

GitHub 项目 physicsdolphin/nv-uefi-unlocker 发布了一个 Rust 编写的 UEFI 预驱动工具，声称可在启动阶段解锁 NVIDIA GPU 的 Resizable BAR、GPC/TPC 等被屏蔽功能，并称已在多数 RTX 20/30/40 与 GTX 16 系列上验证，面向 Windows、Linux、Hackintosh 及所有 EFI 可启动系统。随附摘要援引 Tom's Hardware 的社区测试称，RTX 4050 移动版核心数增加 20% 至 3072 个、跑分提升 13%，RTX 4080 可解锁至 4080 Super 的核心规模，RTX 4090 核心数增至 16896 个。该工具通过修改 UEFI 阶段的临时寄存器唤醒软屏蔽计算单元，无需硬件改卡或刷写 VBIOS，断电后恢复原厂状态，但无法绕过物理熔断，显存规格不变，且需调整安全启动设置。上述兼容性与性能说法来自项目描述和社区摘要，尚未独立验证。

github · physicsdolphin · 12月31日 03:23

**「背景」** UEFI 预驱动是在操作系统显卡驱动加载前执行的固件阶段程序；该项目利用这一阶段运行 Rust 编写的工具，按 README 描述依次经过 SEC2 scrubber、FWSEC/WPR2、签名 Booter 和 falcgen-payload 来修改 GPU 状态。其目标是在不刷写 VBIOS 的前提下，于启动时改变 Resizable BAR、GPC/TPC 等配置。

**「影响」** 对希望提升算力的用户，解锁后的核心数并不等同于整卡性能：Tom's Hardware 指出 RTX 4060 移动版与解锁后的芯片核心数相同，但显存位宽更宽，因此性能不能直接比较；同时该工具需调整安全启动，且断电后解锁状态消失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/physicsdolphin/nv-uefi-unlocker">physicsdolphin / nv - uefi - unlocker : UEFI pre-driver NVIDIA GPU ...</a></li>
<li><a href="https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/README.en.md">nv - uefi - unlocker /README.en.md at main...</a></li>
<li><a href="https://www.tomshardware.com/pc-components/gpus/free-tool-unlocks-disabled-cuda-cores-on-rtx-40-series-gpus-without-a-vbios-flash-rtx-4080-hits-rtx-4080-super-core-count-while-rtx-4050-laptop-gains-20-percent-more-cores">Free tool unlocks disabled CUDA cores on RTX ... | Tom&#x27;s Hardware</a></li>

</ul>
</details>

**标签**: `#UEFI`, `#NVIDIA GPU`, `#firmware security`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-7"></a>
### [NIST 密码算法过渡与弃用时间表](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST 的“密码算法过渡”项目页面集中列出后量子迁移和传统算法弃用时间表，面向需要规划密码升级的安全工程团队。有评论者引用页面称，2028 年 12 月 31 日之后，RSA 以及 P-384 及以上曲线的椭圆曲线密码将被弃用。评论者认为，这一时间表要求系统完全转向后量子算法，而不仅是采用更大的曲线。当前条目未附页面正文，具体条款仍需以 NIST 原页为准。

hackernews · jacobedawson · 12月30日 22:47 · [社区讨论](https://news.ycombinator.com/item?id=51125724)

**「背景」** NIST 通过批准密码算法、密钥长度和参数，并设定批准终止日期来管理密码标准。此次项目页把后量子迁移与传统算法弃用放在同一时间框架下，供组织规划过渡。

**「影响」** 对仍使用 RSA/ECC 的开发和运维团队，2028 年底的弃用节点意味着需要盘点 SSH 密钥、JWT 签名等依赖并安排替代算法；评论中已有读者询问当前应使用哪些算法，说明具体迁移指引仍是实际障碍。

**「社区讨论」** 评论区的核心分歧是时间表是否足够紧迫：有评论者认为 2028 年底才弃用 RSA/ECC 仍然太慢，也有人认为页面相较上月唯一显著变化是要求完全后量子化而非仅增大曲线。另有评论猜测 256 位 EC 的突破可能来自经典攻击，并借迁移窗口推动后量子算法；也有读者直接询问 SSH 密钥和 JWT 应使用什么算法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://csrc.nist.gov/projects/crypto-transitions">Cryptographic Algorithm Transitions | CSRC</a></li>

</ul>
</details>

**标签**: `#post-quantum cryptography`, `#NIST standards`, `#cryptographic migration`, `#security engineering`, `#deprecation timelines`

---

<a id="item-tech-news-8"></a>
### [Ladybird 独立浏览器引擎推出 Windows alpha](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

Ladybird 这一独立浏览器引擎现已推出 Windows alpha 版，Windows 用户可以直接试用其自研引擎。此次发布把这一非 Chromium 选项带到了 Windows 平台，为关注浏览器引擎多样性的用户提供了新的试用对象。

hackernews · frabjoused · 12月30日 16:50 · [社区讨论](https://news.ycombinator.com/item?id=51120999)

**「背景」** Ladybird 是由非营利组织从零开发的独立开源浏览器引擎。此前官方 alpha 仅提供 macOS 和 Linux 版本，Windows 原生移植虽已存在于源码中，但用户需要借助非官方仓库自行构建。

**「影响」** Windows 开发者现在可以在本地测试这一非 Chromium 引擎的网页兼容性；官方说明 alpha 版仍会出现部分网站无法使用和偶发崩溃，测试时应准备报告问题。

**「社区讨论」** 有评论者认为 Ladybird 是首个适合嵌入的非 Chromium 引擎，并预期会出现 Electron/Tauri 类集成；也有 macOS 用户报告高强度 canvas 和 WASM 乐器场景比 Chrome 略慢，但认为从零实现已很出色。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ladybird.org/index">Ladybird GitHub - ElRobaMichis/ladybird-browser-windows: Unofficial ... Releases · LadybirdBrowser/ladybird · GitHub Ladybird 2026.53.0: Windows x64 Web Browser Alpha - xerj.org Ladybird Browser – Independent Open-Source Web Browser Ladybird releases its independent browser for Windows as an ...</a></li>
<li><a href="https://github.com/ElRobaMichis/ladybird-browser-windows">GitHub - ElRobaMichis/ladybird-browser-windows: Unofficial ...</a></li>
<li><a href="https://github.com/LadybirdBrowser/ladybird">GitHub - LadybirdBrowser/ ladybird : Truly independent web browser</a></li>

</ul>
</details>

**标签**: `#browser engines`, `#Ladybird`, `#open source`, `#Windows`, `#web platform`

---

<a id="item-tech-news-9"></a>
### [USB-C 的复杂性与兼容性故障](https://chuck.is/usb-c/) ⭐️ 7.0/10

一篇技术长文探讨了 USB-C 的复杂性和兼容性故障：接口形状统一后，线缆、端口与供电协议的能力差异仍会造成静默失败，用户往往难以判断问题出在线缆、端口还是设备。社区讨论补充了部分廉价 USB-C 设备无法从合规 PD 充电器取电的案例，并推荐了用于识别线缆能力的诊断工具。

hackernews · speckx · 12月30日 17:21 · [社区讨论](https://news.ycombinator.com/item?id=51121362)

**「背景」** 据 Hackaday 的说明，USB-C 供电端通常要先在 CC 线上检测到特定下拉电阻才提供 5V，更高电压则需通过 Power Delivery 数字协商；另一份资料也指出，PD 可动态协商 5V、9V、15V 或 20V。线缆或设备在 CC 配置上的差异因此会直接影响能否正常充电。

**「社区讨论」** 有评论者认为 USB-C 只是把明显的物理不兼容变成了更难定位的静默失败；另有用户报告，部分廉价 USB-C 设备无法从合规 PD 充电器充电，只能用 USB-A 转 USB-C 线变通。还有用户推荐 macOS 的 whatcable 和 Linux 的 usbeehive 来查看已插入线缆的能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.lideraccessories.com/press/usb-c-charging-issues-why-small-devices-fail-with-c-to-c-cables/">USB - C Charging Issues: Why Small Devices Fail with C-to-C Cable</a></li>
<li><a href="https://hackaday.com/2023/01/04/all-about-usb-c-resistors-and-emarkers/">All About USB - C : Resistors And Emarkers | Hackaday</a></li>

</ul>
</details>

**标签**: `#USB-C`, `#hardware standards`, `#power delivery`, `#cables`, `#consumer electronics`

---

<a id="item-tech-news-10"></a>
### [小米发布 Xiaomi-Robotics-2 具身模型](https://t.cj.sina.com.cn/articles/view/5953466493/162dab07d06101j00g) ⭐️ 7.0/10

小米发布具身模型 Xiaomi-Robotics-2，称其为国内首个“真实场景开箱即用”的具身模型。小米宣称该模型在 48 项开放任务评测中取得 78.1% 的平均任务进度和 54.2% 的成功率，并在小米汽车工厂拆料箱工位驱动两台机器人连续自主作业 20 小时、折叠 3,294 个料箱。小米还称，使用五分之一微调数据即可达到上一代使用全量数据的表现，并计划开源模型、提供 API 服务。上述评测与工厂数据均为小米公布，尚无独立验证信息。

telegram · zaihuapd · 12月30日 11:40

**「背景」** 具身模型把感知、决策与机器人动作控制结合起来，目标是让机器人在真实环境中直接执行任务。开放任务评测和工厂连续作业分别用于观察模型的泛化能力与长时间运行稳定性，但厂商自报结果仍需独立复现。

**「影响」** 对开发者和工厂用户而言，模型能否实际接入取决于后续公布的开源许可、权重、API 条件及部署要求；这些信息目前尚未披露，现阶段只能参考小米公布的评测和工厂数据。

**标签**: `#具身智能`, `#机器人`, `#小米`, `#模型发布`, `#工业部署`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储纪要显示多数官员预计进一步加息](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 9.0/10

周三公布的美联储 12 月 8 日至 9 日会议纪要显示，几乎所有与会官员预计基准利率还需进一步上调，部分官员认为若通胀未能令人信服地朝 2%回落，加息 50 个基点也可能合适。该次会议已将联邦基金利率目标区间上调至 4%-4.25%，会议公布的利率预测显示 2027 年至少还会加息两次。

rss · CNBC Finance · 12月30日 19:43

**「背景」** 美联储的通胀目标为 2%，但纪要称通胀已近六年高于该目标，多数官员认为向目标回落的进展已经停滞。

**「影响」** 若后续加息落地，信用卡、汽车贷款和浮动利率房贷等与政策利率挂钩的借款成本可能上升，企业融资成本也会增加。

**标签**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#inflation`, `#FOMC minutes`

---

<a id="item-finance-news-2"></a>
### [市场监管总局发布外卖补贴规范十条](https://content-static.cctvnews.cctv.com/snow-book/index.html?item_id=7818677859660477132&amp;amp;channelId=1215) ⭐️ 9.0/10

市场监管总局 12 月 30 日发布《外卖平台补贴行为规范十条》，明确平台不得强制或变相强制商家参加补贴，也不得要求商家、骑手承担补贴成本；开展补贴须至少提前 7 日公开补贴金额、类型和起止时间等规则。

telegram · zaihuapd · 12月30日 12:53

**「背景」** 市场监管总局曾于 2026 年 6 月 17 日就《外卖平台补贴行为规范十条（征求意见稿）》公开征求意见，征求意见截至 7 月 17 日。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.samr.gov.cn/xw/zj/art/2026/art_a5745c4dd7124ac697521f345418cc5d.html">市场监管总局就《外卖平台补贴行为 规范十条》公开征求意见</a></li>

</ul>
</details>

**标签**: `#平台经济监管`, `#外卖补贴`, `#反垄断`, `#骑手权益`, `#市场监管总局`

---

<a id="item-finance-news-3"></a>
### [两部门赴比亚迪、赛力斯等企业督导优化账期管理](https://www.cls.cn/detail/2577259) ⭐️ 8.0/10

工信部会同市场监管总局近期赴比亚迪、赛力斯等汽车及动力电池企业现场督导优化账期管理，检查货款支付方式和实际付款周期，督促落实《保障中小企业款项支付条例》。工信部表示，下一步将建立监督检查机制，按“企业报送、专班核查、专家评议、公开发布”的思路开展汽车、动力电池企业账款支付情况调研评估。

telegram · zaihuapd · 12月30日 10:01

**「背景」** 修订后的《保障中小企业款项支付条例》自 2025 年 6 月 1 日起施行，规定大型企业应自货物、工程、服务交付之日起 60 日内付款，合同另有约定的须合理约定并及时支付，且不得强制中小企业接受商业汇票等非现金支付方式变相延长账期。2025 年 6 月，17 家重点汽车企业公开承诺供应商账期不超过 60 天；工信部 2026 年 9 月表示，重点车企平均账期已有效缩短，但部分供应商获得感不强。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sohu.com/a/875994530_121303821">《保障中小企业款项支付条例》2025年6月1日起施行</a></li>
<li><a href="https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_17513333f77d471da3e483464ba697c1.html">工业和信息化部相关负责人就《关于推动汽车企业规范供应商账款支付 优...</a></li>

</ul>
</details>

**标签**: `#汽车产业`, `#动力电池`, `#账款支付`, `#中小企业`, `#监管政策`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [霍尔木兹海峡更多油轮触雷起火](https://www.aljazeera.com/news/liveblog/2026/12/31/iran-war-live-more-tankers-catch-fire-after-hitting-strait-of-hormuz-mines?traffic_source=rss) ⭐️ 8.0/10

半岛电视台 12 月 31 日的直播报道称，又有更多油轮在霍尔木兹海峡触雷后起火；报道同时称，美国总统特朗普正准备与团队会面讨论对伊朗的军事行动。该报道未给出新增油轮的数量、船名、船籍或伤亡信息，也未提供独立核实。上述说法目前仅来自该直播报道的摘要，细节有限。

rss · Al Jazeera · 12月31日 00:00

**「背景」** 此前，半岛电视台 12 月 30 日的直播报道称，德黑兰方面表示已有 5 艘油轮起火，美方则称摧毁了一架伊朗海上无人机。12 月 23 日，伊朗革命卫队称 3 艘油轮在霍尔木兹海峡触雷后爆炸起火。

**「影响」** 对油轮运营商而言，据维基百科“2026 年霍尔木兹海峡危机”条目，自 2026 年 2 月 28 日美国与以色列对伊朗发动空袭以来，伊朗基本封锁了这条全球能源贸易要道，海峡航运流量因此受到严重限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/23/irgc-says-three-tankers-exploded-after-hitting-mines-in-hormuz">IRGC says three tankers exploded after hitting mines in Hormuz</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/30/iran-war-live-trump-says-tehran-desperate-for-deal-yemen-fighting-rages">Iran war live: Tehran says 5 tankers ablaze, slams S Korea’s Hormuz ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Iran`, `#Strait of Hormuz`, `#maritime security`, `#oil shipping`, `#US-Iran tensions`

---

<a id="item-world-news-2"></a>
### [半岛电视台摄像师在苏丹无人机袭击中身亡](https://www.aljazeera.com/news/2026/12/31/al-jazeera-cameraman-killed-in-drone-strike-on-hotel-in-eastern-sudan?traffic_source=rss) ⭐️ 7.0/10

半岛电视台称，其摄像师埃尔塔伊布·哈桑在苏丹东部的一次无人机袭击中身亡，当时同事正试图将他撤离。该台记者希巴·摩根表示，哈桑是在撤离过程中遭第二次无人机袭击身亡。报道未说明袭击由谁发动，也未提供更多细节。

rss · Al Jazeera · 12月31日 00:40

**「背景」** 半岛电视台网站 2026 年的一则报道称，无人机造成的已确认平民死亡人数最多，苏丹有 3370 万人需要援助。

**「影响」** 联合国人权办公室 2026 年 11 月发布的报告记录，2026 年上半年苏丹至少有 39 次无人机袭击针对市场、20 次针对民用车辆、17 次针对油罐车和仓库、16 次针对医疗设施。对在苏丹工作的记者和救援人员而言，这意味着撤离行动也可能遭遇二次打击，需要额外评估无人机风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/">Breaking News, World News and Video from Al Jazeera</a></li>
<li><a href="https://www.ohchr.org/en/press-releases/2026/11/sudan-un-report-details-deadly-civilian-impact-surge-drone-strikes">Sudan: UN report details deadly civilian impact of surge in ...</a></li>

</ul>
</details>

**标签**: `#Sudan conflict`, `#press freedom`, `#drone strikes`, `#journalist safety`

---

<a id="item-world-news-3"></a>
### [古巴领导人谴责美国袭击呼吁团结](https://www.aljazeera.com/news-analysis/2026/12/30/how-are-cubans-reacting-to-the-us-attack-on-havana?traffic_source=rss) ⭐️ 7.0/10

据半岛电视台 12 月 30 日的一篇分析，古巴领导人正号召反对所称的美国袭击，并在哈瓦那的不确定性中呼吁团结。该分析未提供袭击规模、伤亡、独立确认或外交后果等细节。

rss · Al Jazeera · 12月30日 22:42

**「背景」** 据半岛电视台 12 月 28 日报道，美国袭击了哈瓦那的一处军事设施和海军造船厂，并声称摧毁了威胁美国的无人机和导弹阵地。维基百科条目称，此次袭击由美国南方司令部实施，目标包括哈瓦那港的军事设施和海军造船厂。

**「影响」** 据 POLITICO 报道，古巴外长在袭击后宣布哈瓦那暂停与美国的外交关系，并停止所有驱逐合作，使双边外交沟通和遣返安排中断。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | US - Cuba ... | Al Jazeera</a></li>
<li><a href="https://www.politico.com/news/2026/12/28/cuba-suspends-diplomatic-relations-with-the-us-01228251">Cuba suspends diplomatic relations with the US - POLITICO</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#US-Cuba relations`, `#military conflict`, `#international reaction`, `#geopolitics`

---

<a id="item-world-news-4"></a>
### [以军空袭的黎波里，为 6 月以来首次袭击黎巴嫩北部](https://www.aljazeera.com/news/2026/12/30/israeli-strike-in-tripoli-marks-first-attack-in-northern-lebanon-since-june?traffic_source=rss) ⭐️ 7.0/10

12 月 30 日，以色列无人机在黎巴嫩北部城市的黎波里袭击一辆叙利亚客运巴士，这是自 6 月以来以军首次袭击黎巴嫩北部。以军称目标是运往真主党的武器运输，但黎巴嫩军方表示在检查中未发现武器。报道未提供伤亡细节，双方说法存在分歧。

rss · Al Jazeera · 12月30日 20:40

**「背景」** 据维基百科相关条目，自 2026 年 3 月 2 日起，以色列与真主党在黎巴嫩持续交战，以军进入黎巴嫩部分地区，这是双方冲突的再次升级。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Lebanon_war">2026 Lebanon war - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Israel-Hezbollah`, `#Lebanon`, `#Middle East conflict`, `#Military strikes`, `#Regional security`

---

<a id="item-world-news-5"></a>
### [克宫称乌克兰和平谈判或于 1 月举行](https://www.aljazeera.com/news/2026/12/30/new-ukraine-peace-talks-possible-in-january-kremlin-says?traffic_source=rss) ⭐️ 7.0/10

克里姆林宫表示，新一轮乌克兰和平谈判可能在 1 月举行。俄方称，普京在与特朗普通电话时表示，他希望达成“全面”解决方案，而不仅仅是暂停冲突。报道未提及已达成停火、协议框架或具体会谈日期。

rss · Al Jazeera · 12月30日 20:26

**「背景」** 自 2022 年 2 月俄罗斯全面入侵乌克兰以来，双方已进行多轮和平谈判，此前还有 2014 年至 2022 年顿巴斯战争期间的明斯克协议。据 Meduza 报道，俄总统助理乌沙科夫称美方代表将参加会谈，乌克兰尚未就此置评。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Peace_negotiations_in_the_Russo-Ukrainian_war_%282022%E2%80%93present%29">Peace negotiations in the Russo- Ukrainian war... - Wikipedia</a></li>
<li><a href="https://meduza.io/en/news/2026/12/30/kremlin-announces-new-round-of-ukraine-peace-talks-in-january-after-putin-calls-trump">Kremlin announces new round of Ukraine peace talks in January ...</a></li>

</ul>
</details>

**标签**: `#Ukraine war`, `#Russia-Ukraine diplomacy`, `#Trump-Putin call`, `#peace negotiations`, `#geopolitics`

---

<a id="item-world-news-6"></a>
### [联黎部队授权结束，古特雷斯赞扬](https://www.aljazeera.com/news/2026/12/31/guterres-praises-unifil-mission-in-lebanon-as-peacekeepers-mandate-ends?traffic_source=rss) ⭐️ 6.0/10

联合国秘书长古特雷斯对联黎部队（UNIFIL）在黎巴嫩的任务表示赞扬，该部队的授权现已结束。联黎部队仍将在 2027 年底前完成从黎巴嫩的撤离。

rss · Al Jazeera · 12月31日 03:03

**「背景」** 联黎部队的部署已持续近半个世纪，其授权原定于 2026 年 12 月 31 日到期；任务方在 2026 年 11 月确认将随授权到期开始撤离。2026 年 12 月中旬，黎巴嫩对联合国关于分阶段撤军的决议表示谨慎欢迎，称该决议回应了黎方多项要求。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/18/lebanon-cautiously-welcomes-un-resolution-on-phased-peacekeeper-withdrawal">Lebanon cautiously welcomes UN resolution on phased... | Al Jazeera</a></li>
<li><a href="https://breakinghour.blog/article/unifil-begin-withdrawal-lebanon-mandate-ends">UNIFIL to Begin Withdrawal as Lebanon Mandate Ends</a></li>

</ul>
</details>

**标签**: `#UNIFIL`, `#Lebanon`, `#UN peacekeeping`, `#Middle East`, `#Israel-Lebanon border`

---

<a id="item-world-news-7"></a>
### [印尼巴布亚骚乱致至少 62 死，领导人呼吁和谈](https://www.aljazeera.com/news/2026/12/31/indonesias-papua-trapped-in-a-spiral-of-violence-decades-after-dutch-rule?traffic_source=rss) ⭐️ 6.0/10

印度尼西亚巴布亚地区发生的骚乱已造成至少 62 人死亡，巴布亚领导人随后呼吁举行和平谈判，以结束这场可追溯至荷兰殖民统治结束的冲突。报道未提供骚乱的具体时间线、涉事方或和谈提议的细节。

rss · Al Jazeera · 12月31日 02:33

**「背景」** 据公开资料，这轮骚乱源于 12 月 1 日在东南苏拉威西省发生的一场对峙：支持独立的巴布亚学生、亲印尼人群与印尼安全部队发生冲突，两名学生死亡。随后，一条声称 18 名巴布亚人死亡的 WhatsApp 语音信息在巴布亚传播，抗议活动由此演变为多个地区的骚乱。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Papua_riots">2026 Papua riots - Wikipedia</a></li>
<li><a href="https://www.abc.net.au/news/2026-12-12/papua-forgotten-independence-war-on-australia-doorstep/107484492">Papua a &#x27;ticking time bomb&#x27; as riots erupt amid independence...</a></li>
<li><a href="https://www.thejakartapost.com/indonesia/2026/12/04/at-least-62-killed-in-papua-riots-since-tuesday">At least 62 killed in Papua riots since Tuesday... - The Jakarta Post</a></li>

</ul>
</details>

**标签**: `#Papua conflict`, `#Indonesia`, `#humanitarian crisis`, `#peace talks`, `#regional security`

---

<a id="item-world-news-8"></a>
### [联合国呼吁紧急行动应对古巴反对派领袖被拘](https://www.aljazeera.com/news/2026/12/31/un-calls-for-urgent-action-over-cuba-opposition-leaders-detention?traffic_source=rss) ⭐️ 6.0/10

联合国呼吁就古巴一名反对派领导人被拘留采取“紧急行动”。此前美国发动空袭，人权组织报告称古巴政府随后加大了对异见人士的逮捕和监控。

rss · Al Jazeera · 12月31日 01:25

**「背景」** 据《卫报》报道，在联合国安理会紧急会议上，美国因对古巴的袭击受到多国谴责，被指违反国际法。《纽约时报》报道称，此次会议由古巴在周一美国空袭后请求召开。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/29/world/americas/us-trump-cuba-strikes-un-security-council.html">World Leaders Condemn U . S . Strike on Cuba but Show Little Will to...</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/29/us-isolated-un-security-council-condemn-attack-cuba-trump">US isolated as UN security council members condemn attack on Cuba</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#human rights`, `#United Nations`, `#political detention`, `#US-Cuba relations`

---

<a id="item-world-news-9"></a>
### [破纪录冬季风暴袭击加州，数百万人受影响](https://www.aljazeera.com/video/newsfeed/2026/12/31/california-hit-with-record-breaking-storm-impacting-millions?traffic_source=rss) ⭐️ 6.0/10

一场被半岛电视台称为破纪录的冬季风暴正在袭击加利福尼亚州，带来暴风雪和山洪，影响数百万人。报道目前只给出风暴类型和受影响规模，没有提供伤亡、损失或官方应对细节。

rss · Al Jazeera · 12月31日 00:30

**「背景」** 气象报道称，一个大型冬季风暴系统正横跨美国大片地区，从西海岸到东海岸影响数百万人，加州预计出现强降雨、降雪和山洪。

**「影响」** 加州州长纽森已警告居民注意危险风暴，并指示州政府启动 24 小时应急响应；州政府指出，饱和土壤、强降雨和强风会增加洪水、泥石流、树木倒伏、停电和重大基础设施损坏的风险，山区暴风雪还可能使部分社区长时间与外界隔绝。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.as.com/latest_news/what-is-an-atmospheric-river-major-storm-threatens-california-where-heavy-rain-snow-and-flash-flooding-could-hit-this-week-f202612-n/">What is an atmospheric river? Major storm threatens California ...</a></li>
<li><a href="https://www.gov.ca.gov/2026/12/28/governor-newsom-warns-californians-of-dangerous-storms-directs-24-7-state-response/">Governor Newsom warns Californians of dangerous storms ...</a></li>

</ul>
</details>

**标签**: `#extreme weather`, `#California`, `#natural disaster`, `#infrastructure`

---

<a id="item-world-news-10"></a>
### [苏丹向联合国提交埃塞无人机袭击证据](https://www.aljazeera.com/video/newsfeed/2026/12/30/30-12-clip-sudan-accuses-ethiopia-rsf-attacks?traffic_source=rss) ⭐️ 6.0/10

苏丹外交部长 12 月 30 日向联合国提交证据，指控埃塞俄比亚允许其领土被用于发动袭击。现有报道未说明证据的具体内容、伤亡数字或埃塞俄比亚的正式回应。

rss · Al Jazeera · 12月30日 21:48

**「背景」** 此前，苏丹已于 11 月 2 日就一系列致命无人机袭击向联合国安理会和非洲联盟和平与安全理事会提出申诉。苏丹政府还称，2 月至 10 月记录了 70 次袭击、涉及 187 架无人机，造成数百人伤亡。

**「影响」** 对苏丹平民而言，无人机袭击的威胁仍然具体：据 12 月 14 日报道，无人机占 1 月至 10 月核实的 2,230 名平民死亡中的近 73%。苏丹的申诉能否推动安理会采取行动尚不明朗，埃塞俄比亚否认允许无人机从其领土发射。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/video/newsfeed/2026/12/30/30-12-clip-sudan-accuses-ethiopia-rsf-attacks">Sudan presents UN with evidence of drone attacks from Ethiopia Sudan files complaints against Ethiopia with UN over deadly ... Sudan Files Drone Complaint Against Ethiopia at UN and ... Sudan Documents 70 Drone Attacks from Ethiopia Targeting ... RSF Drone Strikes on Sudanese Infrastructure and Accusations ... Security Council LIVE: Drones, displacement and a widening ... UN Security Council to hold emergency talks as Sudan accuses ...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/11/2/sudan-files-complaints-against-ethiopia-with-un-over-deadly-drone-spree">Sudan files complaints against Ethiopia with UN over deadly ...</a></li>
<li><a href="https://www.thenationalnews.com/news/mena/2026/12/14/sudans-military-says-rsf-drones-attacked-khartoum-causing-casualties-and-damage/">Sudan &#x27;s military says RSF drones attacked Khartoum, causing...</a></li>

</ul>
</details>

**标签**: `#Sudan`, `#Ethiopia`, `#drone attacks`, `#UN diplomacy`, `#regional conflict`

---

<a id="item-world-news-11"></a>
### [希腊 1 月 1 日起执行 15 岁以下社交媒体禁令](https://www.aljazeera.com/news/2026/12/30/greece-to-enforce-social-media-ban-for-under-15s-from-january-1?traffic_source=rss) ⭐️ 6.0/10

希腊将从 1 月 1 日起对 15 岁以下人群执行社交媒体禁令。此举使希腊加入澳大利亚、英国、意大利、法国和挪威等已通过或宣布类似限制的国家行列。现有报道未说明禁令的执行范围、年龄核验方式或处罚措施。

rss · Al Jazeera · 12月30日 20:35

**「背景」** 路透社 2026 年 10 月 23 日报道，希腊议会通过法案，禁止 15 岁以下儿童使用社交媒体平台。The Next Web 报道称，该禁令按出生年份执行，并称其为欧盟首例；《海峡时报》报道称，主要平台将需要年龄验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.straitstimes.com/world/europe/greece-to-enforce-social-media-ban-for-children-from-jan-1">Greece to enforce social media ban for children from Jan 1</a></li>
<li><a href="https://www.reuters.com/legal/litigation/greece-passes-social-media-ban-children-under-15-2026-10-23/">Greece passes social media ban for children under 15 | Reuters</a></li>
<li><a href="https://thenextweb.com/news/greece-social-media-ban-under-15-starts-1-january">Greece’s under-15 social media ban starts on 1 January, a ...</a></li>

</ul>
</details>

**标签**: `#social media regulation`, `#youth online safety`, `#Greece`, `#digital policy`, `#international comparison`

---
{% endraw %}
