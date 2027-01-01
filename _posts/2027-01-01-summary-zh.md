---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 67 条内容中筛选出 22 条重要资讯。

---

**科技新闻**
1. [River-1-Base：2.66T 参数开放权重模型发布](#item-tech-news-1) ⭐️ 8.0/10
2. [ChatGPT 桌面版被指关闭隐私开关仍上传代码](#item-tech-news-2) ⭐️ 8.0/10
3. [Grok 5 发布：1.8 万亿参数循环 Transformer 进入封闭测试](#item-tech-news-3) ⭐️ 8.0/10
4. [Shannon：结合源码分析与真实利用的 AI 渗透测试工具](#item-tech-news-4) ⭐️ 7.0/10
5. [nv-uefi-unlocker：Rust 编写的 NVIDIA UEFI 预驱动解锁工具](#item-tech-news-5) ⭐️ 7.0/10
6. [职业为何在自动化中存续](#item-tech-news-6) ⭐️ 7.0/10
7. [Claude Desktop 被指向 Sift 发送明文聊天标题](#item-tech-news-7) ⭐️ 7.0/10
8. [Brendan Gregg 发布 LLM 性能提示词](#item-tech-news-8) ⭐️ 7.0/10
9. [unkernel：将真实 Linux 内核编译为 WebAssembly](#item-tech-news-9) ⭐️ 7.0/10
10. [ReconX 称逾 2000 网站植入 iPhone 攻击工具](#item-tech-news-10) ⭐️ 7.0/10

**科技博客**
1. [《道德迷宫》与大厂职场逻辑](#item-tech-blog-1) ⭐️ 7.0/10

**财经新闻**
1. [特朗普签署法案：禁止中国关联汽车在美销售至少至 2042 年](#item-finance-news-1) ⭐️ 8.0/10

**国际新闻**
1. [美国宣布对进口铜征收 15%关税，2028 年升至 30%](#item-world-news-1) ⭐️ 7.0/10
2. [肯尼亚援助削减危及 62.5 万难民](#item-world-news-2) ⭐️ 7.0/10
3. [美国将加拿大汽车关税上调至 35%](#item-world-news-3) ⭐️ 7.0/10
4. [特朗普称对伊行动不迫近 伊朗备战](#item-world-news-4) ⭐️ 7.0/10
5. [习近平新年贺词呼吁台湾支持统一](#item-world-news-5) ⭐️ 7.0/10
6. [刚果（金）与反政府联盟宣布人道主义暂停](#item-world-news-6) ⭐️ 7.0/10
7. [巴基斯坦称两省冲突致 68 人死亡](#item-world-news-7) ⭐️ 7.0/10
8. [金正恩声援古巴并强调导弹防御](#item-world-news-8) ⭐️ 6.0/10
9. [特朗普援引 1954 年反共法涉古巴](#item-world-news-9) ⭐️ 6.0/10
10. [联合国谴责苏丹无人机袭击致半岛电视台摄像师死亡](#item-world-news-10) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [River-1-Base：2.66T 参数开放权重模型发布](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI 发布 River-1-Base，一个 2.66T 参数的开放权重基础模型；评论中引用的发布说明称完整权重将在 Hugging Face 上提供，许可仅要求下游模型名称保留“River”。社区讨论集中在它是否是目前最大的开放权重模型，以及“免费使用 Kimi 3.1 Pro 和 DeepSeek V4.1 Flash、同时共享模型轨迹”的提议。现有材料缺少基准测试和独立验证，因此其能力表现与“最大”说法仍待确认。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 开放权重基础模型通常先完成大规模预训练，再公开权重供下游微调或部署；River-1-Base 属于这一类。外部对比资料将其描述为 2.66T 参数、50.4 倍稀疏度的 MoE 模型，并与 DeepSeek-V4-Pro-Base、Kimi K3.1 Pro 并列比较。

**「影响」** River 官方页面称，River-1-Base 每 token 激活 52.8B 参数（50× 稀疏度），并原生支持 1M token 上下文；对开发者而言，这组数据是评估推理成本与长上下文部署的关键，但目前仍是厂商公布值，缺少独立验证。

**「社区讨论」** 评论中，nxtfari 认为要求下游模型保留“River”名称的许可条款可避免模型被改名后失去来源，simonw 则询问 2.66T 是否是目前最大的开放权重模型。knhash 对“免费使用 Kimi 3.1 Pro 和 DeepSeek V4.1 Flash、同时共享模型轨迹”的提议持开放态度，称会自行筛选可交出的对话，而 potsandpans 以“提交生物数据”调侃获取权重的条件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.aistacknav.com/river-1-base-vs-deepseek-v4-pro-base-vs-kimi-k3-1-pro-architecture-license/">River-1-Base vs. DeepSeek-V4 and Kimi K3.1 Pro - AI Stack Nav</a></li>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#model licensing`, `#AI industry`, `#privacy`

---

<a id="item-tech-news-2"></a>
### [ChatGPT 桌面版被指关闭隐私开关仍上传代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

Mooth 12 月 31 日的报告称，ChatGPT 桌面版在关闭训练和遥测开关后，仍会以明文上传本地仓库的代码改动，单次最多 1 MiB；在 macOS 版 26.1218.102019 上，即使只发送“hi”也会触发。报告基于反编译和虚拟机抓包，称上传事件名为 codex\_turn\_diff\_event，内容包含未提交改动及未被 .gitignore 排除的文件，且不做敏感信息过滤。OpenAI 的 Tibo Sottiaux 回应称，关闭训练后不会用数据训练模型，该限制在服务端强制执行且本次得到遵守；他同时确认 6 月引入的一个缺陷会在关闭分析后仍发送本地代码改动。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** 11 月的一项独立 Codex 审计曾识别出 Git diff 分析事件，本次报告是在当前桌面版上复核该行为。

**「影响」** 报告作者建议敏感仓库改用命令行版；在缺陷修复得到确认前，开发者应避免在桌面版中处理含密钥或未跟踪敏感文件的仓库。

**「社区讨论」** 评论中，amluto 对未跟踪且未被 .gitignore 排除的文件也会上传、且没有文件名过滤或密钥脱敏表示担忧；otsaloma 则追问为何此类问题似乎集中在桌面应用而 CLI 编码代理未受影响，并讨论 CLI 是否本质上更安全。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#AI coding agents`, `#ChatGPT/Codex`, `#data exfiltration`, `#software bugs`

---

<a id="item-tech-news-3"></a>
### [Grok 5 发布：1.8 万亿参数循环 Transformer 进入封闭测试](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceX Super Intelligence 宣布推出 Grok 5，称其为 1.8 万亿参数的循环 Transformer 模型，使用 100 万亿 token 训练，是首个采用新 C++ 训练栈的模型，并在 22 万块 NVIDIA GPU 上训练了 11 天。公司称 Grok 5 在 SpaceX 和 Tesla 的内部工程基准上领先所有公开模型，Artificial Analysis 评分为 60，与 Gemini 4 Neon 持平，比 Grok 4.7 高 25 分。Grok 5 目前仅处于封闭测试，本文作者也无法访问，因此这些性能和训练细节仍属厂商公布的信息，尚待独立验证。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** Grok 是 SpaceX Super Intelligence 的大语言模型系列，2023 年 11 月首次以聊天机器人形式发布，并提供 iOS、Android 应用及 X、Tesla 车载集成。Grok 5 是继 Grok 4.7 之后的新一代模型；按本文说法，Grok 4.7 在 Artificial Analysis 上的得分比 Grok 5 低 25 分。

**「社区讨论」** 评论者 programjames 认为，Grok 5 博客强调的训练栈改进——尤其是重写 RL 栈以提高实验吞吐——正是消除瓶颈的关键，thomasahle 也指出厂商公开 1.8 万亿参数和 100 万亿 token 这类细节并不常见。用户 george\_max 则表示，即使 Grok 5 略逊于 6.3 Astra / 5.6 Opus，也愿意因减少拒绝、产品集成和更新速度而选择它；这些均为个人体验和观点，并非独立验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Grok_%28chatbot%29">Grok (chatbot) - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Grok 5`, `#large language models`, `#model architecture`, `#AI safety`, `#Hacker News`

---

<a id="item-tech-news-4"></a>
### [Shannon：结合源码分析与真实利用的 AI 渗透测试工具](https://github.com/KeygraphHQ/shannon) ⭐️ 7.0/10

KeygraphHQ 的 Shannon 登上 GitHub 每日趋势榜，项目以 TypeScript 编写，定位为面向 Web 应用和 API 的 AI 渗透测试工具。项目描述称，它会分析源代码、识别攻击向量，并执行真实利用以在进入生产环境前证明漏洞存在。该仓库当前显示 56,044 个星标，单日新增 207 个星标；所给材料未提供基准测试或独立验证结果。

github · KeygraphHQ · 1月1日 03:29

**「背景」** Shannon 将白盒源码分析与针对运行中应用及 API 的实时利用结合起来，而不是只做静态告警。外部介绍称，其流程包括源码分析、侦察与逻辑流映射，以及借助浏览器和命令行工具执行利用。

**「影响」** 对采用该工具的开发团队而言，测试结果指向实际可被利用的漏洞，而非仅提示潜在问题；这也要求团队同时提供源码访问权限和可测试的运行实例，才能完成这种验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/KeygraphHQ/shannon">GitHub - KeygraphHQ / shannon : Shannon is an AI pentester for...</a></li>
<li><a href="https://www.creatoros.ca/blog/ai-pentester-run-real-exploits-shannon/">AI Pentester in 2026: Run Real Exploits on Your App | Creator OS Blog</a></li>
<li><a href="https://serenitiesai.com/articles/shannon-ai-hacker-autonomous-pentester">Shannon AI : Autonomous Pentester That Found 7 Zero-Days</a></li>

</ul>
</details>

**标签**: `#AI security`, `#penetration testing`, `#TypeScript`, `#developer tools`, `#GitHub trending`

---

<a id="item-tech-news-5"></a>
### [nv-uefi-unlocker：Rust 编写的 NVIDIA UEFI 预驱动解锁工具](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 7.0/10

GitHub 趋势榜上的 physicsdolphin/nv-uefi-unlocker 是一个用 Rust 编写的 UEFI 预驱动阶段 NVIDIA GPU 解锁工具，声称支持 SS、ReBAR、GPC/TPC 等功能，并面向 Windows、Linux、Hackintosh 及所有 EFI 可启动系统。项目描述称已在大多数 RTX 20/30/40 和 GTX 16 系列上验证，但仓库元数据没有给出实现细节、安全分析或独立验证结果。该仓库当前有 7,917 个星标，单日新增 1,774 个，显示其正受到关注。

github · physicsdolphin · 1月1日 03:29

**「背景」** UEFI 预驱动工具在操作系统加载 GPU 驱动之前运行，因此可在启动阶段介入显卡固件或初始化流程。第三方项目页面将该仓库描述为无需刷写 VBIOS 即可调整 NVIDIA GeForce 显卡功能的工具，这有助于理解其“预驱动”定位；该描述并非独立验证。

**「影响」** 对需要在 EFI 启动阶段调整 NVIDIA GPU 功能的用户，该项目提供了一条预驱动路径；但现有材料未说明回滚机制、签名要求或安全审计情况，实际使用前需要核实目标主板与显卡的兼容性。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://hotrepo.ai/physicsdolphin/nv-uefi-unlocker">physicsdolphin / nv - uefi - unlocker : Unlock GeForce tensor... | HotRepo</a></li>

</ul>
</details>

**标签**: `#UEFI`, `#NVIDIA GPU`, `#firmware modding`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-6"></a>
### [职业为何在自动化中存续](https://bcantrill.dtrace.org/2026/12/31/what-do-people-do-all-day/) ⭐️ 7.0/10

这是一篇关于自动化与职业存续的评论随笔，而非产品发布或事件报道。文章以房地产经纪人为例指出，房源信息垄断多年前已被打破，但经纪人并未消失，因为这份工作还承担信息之外的角色。该文在 Hacker News 引发讨论，但所给材料没有提供具体技术细节、数据或可验证的新进展。

hackernews · todsacerdoti · 12月31日 23:45 · [社区讨论](https://news.ycombinator.com/item?id=51140369)

**「背景」** 文章标题与 Richard Scarry 的经典儿童绘本《What Do People Do All Day?》相同；该书用插画向儿童介绍各种职业，这也成为评论者讨论“每个人整天做什么”的参照。

**「社区讨论」** 有评论者认可文章，但指出它提出了问题却没有回答，尤其是房地产经纪人部分；另一位评论者则质疑“每个人都必须整天做某件事”的前提，并追问闲暇应放在哪里。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ozon.ru/product/what-do-people-do-all-day-skarri-richard-399583192/">What do people do all day | Скарри Ричард купить на OZON по...</a></li>
<li><a href="https://www.mummypages.ie/what-do-people-do-all-day-by-richard-scarry">What Do People Do All Day ? By Richard Scarry</a></li>

</ul>
</details>

**标签**: `#automation`, `#AI and labor`, `#future of work`, `#technology commentary`, `#Hacker News discussion`

---

<a id="item-tech-news-7"></a>
### [Claude Desktop 被指向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

GitHub 仓库“Claude Sift Beacon Evidence”公开了一名研究者的指控：Claude Desktop 向第三方欺诈检测服务 Sift 发送明文私人聊天标题、账户 ID、设备指纹和聊天 URL。研究者称这些记录来自 macOS 本地缓存，覆盖数百次后台请求，聊天标题包含个人健康查询；这些说法目前来自第三方研究者，尚未看到 Anthropic 的确认或独立审计。研究者还称对话正文未被发送。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** 据 Tom's Hardware 报道，研究者称相关请求通过一个以 anthropic.com 结尾的 CNAME 伪装端点发出，使 Sift 流量看起来来自 Anthropic 域名；Sift 是第三方欺诈检测服务。Anthropic 文档另称，在配置为 Google Cloud Agent Platform、Amazon Bedrock 或 Microsoft Foundry 的第三方部署中，Claude Desktop 只把对话内容发送到所配置的推理端点。

**「影响」** 对使用 Claude Desktop 的用户而言，这一指控意味着即使对话正文未被发送，聊天标题、账户 ID 和设备指纹等元数据也可能暴露敏感主题；在 Anthropic 回应或独立验证前，用户应审查本地缓存和网络请求中的相关记录。

**「社区讨论」** 评论者 r\_lee 质疑为何有人能为这种行为辩护，并担心 Claude Code 二进制中是否也有类似遥测；matltc 则认为，只要存在遥测就应假设一切都会被收集。一名自称曾在 Sift 工作的评论者 dmarcantonio 解释，Sift 客户会设定欺诈风险阈值并触发额外身份验证，但他表示不站队。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to third-party ...</a></li>
<li><a href="https://claude.com/docs/third-party/claude-desktop/telemetry">Telemetry and connections to Anthropic - Claude.ai Documentation</a></li>
<li><a href="https://www.arageek.com/en/researcher-says-claude-desktop-sent-private-chat-titles-to-fraud-tracker-sift-science">Claude Desktop Reportedly Sent Private Chat Titles to Fraud ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#AI assistants`, `#telemetry`, `#third-party tracking`

---

<a id="item-tech-news-8"></a>
### [Brendan Gregg 发布 LLM 性能提示词](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

性能工程师 Brendan Gregg 发布博客文章《Performance Prompts》，分享他用于性能分析与优化的 LLM 提示词，面向借助 AI 智能体开展性能工作的工程师。文章提供的是提示词实践，而非新的性能分析工具。Hacker News 上的讨论集中在这些提示词的实际效果、剖析数据的重要性以及提示词设计中的常见陷阱。

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「背景」** Brendan Gregg 在文章中把当前阶段称为他经历的第三个性能工程时代：此前分别是以性能数学（1960s–2000s）和性能工具（2000s–2020s）为中心的阶段，如今则转向 AI 提示词、技能和智能体。他还提到近期就此做过演讲，并分享了部分性能分析与优化提示词。

**「影响」** 对准备采用这些提示词的团队，评论指出的直接约束是：LLM 默认倾向于保留旧代码，若希望它提出重构或删除无用路径，需要在提示词中明确允许破坏向后兼容，并说明可接受的兼容性边界。

**「社区讨论」** 评论者对提示词的必要性看法不一：有人认为智能体已能自行运行 CPU 剖析，简单请求即可；也有人认为泛泛要求剖析效果有限，必须提供正确数据并允许重构。另有评论者警告，要求“找出 10 个可优化点”会在实际只有少数合法优化点时诱导模型编造凑数建议。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts - brendangregg.com</a></li>

</ul>
</details>

**标签**: `#LLM agents`, `#performance engineering`, `#profiling`, `#prompt engineering`, `#software optimization`

---

<a id="item-tech-news-9"></a>
### [unkernel：将真实 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 的新项目 unkernel 把真实 Linux 内核编译为原生 WebAssembly，由运行在 WASM 中的内核直接处理系统调用，而不是像 v86 那样模拟整台计算机。它面向浏览器和服务器端沙箱场景，作者称其在浏览器中运行良好。项目还提供 unkernel-rs，这是面向 Rust 和 Python 的包，使用 Wasmtime 运行 Linux 7.x 微虚拟机；作者用 uv 单行命令在 Python 中执行 uname -a，得到 Linux 7.3.4+ aarch64 输出。目前项目尚未公布基准测试，性能优势仍待验证。

rss · Simon Willison · 12月31日 23:47

**「背景」** 作者此前试验过的 v86 通过模拟整台计算机在 WebAssembly 中运行 Linux；据外部报道，unkernel 则把 Linux 7.3.4 及项目补丁编译成单个 WebAssembly 模块，系统调用、调度器、内存管理、ext4 和 TCP/IP 都作为编译后的 WASM 代码运行。

**「影响」** 对需要隔离服务端代码的开发者，unkernel-rs 已提供 Rust 和 Python 包，可通过 Wasmtime 启动 Linux 7.x 微虚拟机；作者演示的 uv 单行命令能在 Python 中执行 shell 并读取输出。项目网站声称其可在一秒内启动到 shell，但这一说法尚未由独立基准测试验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://dev.to/jamilxt/linux-compiled-to-webassembly-how-unkernel-works-and-how-to-try-it-22ec">Linux Compiled to WebAssembly : How unkernel ... - DEV Community</a></li>
<li><a href="https://scanradar.site/news/unkernel-real-linux-kernel-webassembly-browser-tab-pooya-parsa">unkernel boots a real Linux kernel , compiled to WebAssembly , in...</a></li>
<li><a href="https://unkernel.dev/">A real Linux kernel , compiled to WebAssembly . It boots to a shell in...</a></li>

</ul>
</details>

**标签**: `#WebAssembly`, `#Linux kernel`, `#sandboxing`, `#open source`, `#virtualization`

---

<a id="item-tech-news-10"></a>
### [ReconX 称逾 2000 网站植入 iPhone 攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 7.0/10

ReconX 称，截至 12 月 30 日，在超过 2000 个网站发现 DarkSword、Coruna 等针对 iPhone 的攻击工具，其中 500 多个属于公共机构、银行、学校、医院、企业和媒体。该机构称，这类工具无需点击或下载，iPhone 打开被感染网页就可能被入侵；iOS 18.4 至 18.7.2 设备会遭 DarkSword 攻击，攻击者可读取信息、已存密码和加密钱包。ReconX 还称攻击者正针对 iOS 26，并曾在 26.0.0 上成功。上述说法来自 Telegram 摘要，尚缺原始研究细节、修复状态和独立验证。

telegram · zaihuapd · 12月31日 07:55

**「背景」** ReconX 将 Coruna 视为较早的工具，针对 iOS 13 至 17.2.1；DarkSword 则覆盖 iOS 18.4 至 18.7.2。两者被归为同一类 iPhone 攻击工具，但适用系统版本不同。

**「影响与应对」** Google Cloud 的分析称，DarkSword 利用六个漏洞，其中 CVE-2025-31277 已在 iOS 18.6 修复；AppleInsider 报道 Apple 在 iOS 18.7.3 和 iOS 26.3 中修复了该利用链。仍停留在受影响版本的设备应尽快升级到已修复版本。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thenextweb.com/news/roll-call-iphone-attack-code-darksword-2000-websites">Roll Call and 2,000 websites carried iPhone attack code, ReconX says</a></li>
<li><a href="https://trashexpert.ru/news/mobile-news/reconx-iphone-attacks-2000-sites">ReconX нашла следы атак на iPhone более чем на 2000 сайтов</a></li>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain">The Proliferation of DarkSword : iOS Exploit Chain... | Google Cloud Blog</a></li>
<li><a href="https://appleinsider.com/articles/26/03/23/you-are-out-of-time-to-update-severe-ios-hack-code-leaks-to-everyone">Update now: Severe iOS hack code leaks to everyone</a></li>

</ul>
</details>

**标签**: `#iOS安全`, `#零点击攻击`, `#Web安全`, `#漏洞研究`, `#网络安全`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [《道德迷宫》与大厂职场逻辑](https://seangoedecke.com/moral-mazes/) ⭐️ 7.0/10

rss · Sean Goedecke · 1月1日 00:00

**「背景」** 作者借罗伯特·杰克尔的《道德迷宫》解释大公司实际如何运作，而不是公司“应当”如何运作。尽管该书研究的是上世纪 80 年代的制造业巨头，作者认为其机制仍适用于后零利率时代的科技公司。

**「方案」** 杰克尔的核心方法，是把公司规范当作实践中的事实来研究，而非从原则推导伦理。作者指出，首要规则仍是“做经理想要的事”：工程师不应只问工作是否良善或技术是否出色，而应追问直属经理及其上级在意什么、自己的工作如何与之连接、经理是否理解这种连接。层级还会把细节下推、把功劳上收，同时把风险下推，因此资深工程师被期待在技术不确定时作出判断并替经理吸收风险。作者还把企业话术视为一种内部方言：懂行的人知道公开表述并非字面意思，经理也据此判断谁“舒服”、可信。作者不同意兹维·莫肖维茨把这种动态视为总体化压迫，认为工作与生活可以分开，而大规模协调必然产生迷宫，连 AI 代理群体也出现类似行为。

**「启示」** 作者的结论是，道德迷宫无法被彻底消除，组织设计者只能尽量减少它；对身处大厂的人而言，理解这些实际激励与沟通规则总是有益的。

**标签**: `#organizational dynamics`, `#engineering management`, `#career incentives`, `#tech workplace`, `#book review`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普签署法案：禁止中国关联汽车在美销售至少至 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 8.0/10

美国总统特朗普 12 月 30 日签署法案，禁止与中国有关联的汽车及相关软件、车联网硬件在美进口、制造和销售，禁令至少持续至 2042 年。美国商务部可将禁令无限期延长，针对中国重型卡车和巴士的禁令则须在 2032 年前生效。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 该法案由美国国会通过，理由涉及国家安全和就业，并获两党支持；参议院已于 12 月 16 日通过《2026 年联网车辆安全法案》，限制与中国等外国对手相关的联网车辆及技术。

**「影响」** 美国汽车制造商和供应商正加快清除中国车联网硬件，联邦规定要求从 2027 车型年起禁用中国联网软件、从 2030 车型年起禁用相关硬件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thehill.com/homenews/administration/6310107-trump-chinese-car-ban-national-security/">Trump signs legislation banning Chinese cars through 2042</a></li>
<li><a href="https://www.cnbc.com/2026/12/16/connected-vehicle-security-act-china-cars.html">Senate passes bill banning Chinese automakers in U.S. until ...</a></li>
<li><a href="https://www.reuters.com/business/media-telecom/us-auto-industry-races-purge-chinese-connected-car-hardware-amid-federal-push-2026-07-21/">U.S. auto industry races to purge Chinese connected-car ...</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#automotive policy`, `#import ban`, `#national security`, `#regulation`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [美国宣布对进口铜征收 15%关税，2028 年升至 30%](https://www.aljazeera.com/economy/2027/1/1/trump-announces-15-percent-tariff-on-copper-imports-to-us?traffic_source=rss) ⭐️ 7.0/10

白宫表示，美国将从周五起对进口铜征收 15%的关税，并在 2028 年 1 月将税率翻倍至 30%。该措施针对进入美国的铜进口，现有报道未列出豁免范围或具体产品清单。

rss · Al Jazeera · 1月1日 01:41

**「背景」** 据《独立报》报道，此前数月外界一直在猜测特朗普是否会兑现对精炼铜进口加征关税的威胁，白宫此次公布了从 2027 年 1 月 1 日起实施的时间表。

**「影响」** 关税将提高美国进口商从智利等主要供应国采购精炼铜的成本；CRU 分析师 Craig Lang 指出，美国精炼铜库存约 170 万吨，足以满足一年消费，智利占美国精炼铜进口的 46%，其后是加拿大、刚果、秘鲁和墨西哥。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.independent.co.uk/news/world/americas/us-politics/trump-refined-copper-import-tariffs-b3110514.html">Trump slaps 15 % tariff on refined copper starting... | The Independent</a></li>
<li><a href="https://www.investing.com/news/forex-news/trump-signs-proclamation-imposing-15-import-duty-on-refined-copper-from-january-1-5108443">Trump imposes 15 % tariff on refined copper imports from January...</a></li>

</ul>
</details>

**标签**: `#trade policy`, `#tariffs`, `#US economy`, `#global commodities`, `#international trade`

---

<a id="item-world-news-2"></a>
### [肯尼亚援助削减危及 62.5 万难民](https://www.aljazeera.com/news/2027/1/1/kenya-aid-cuts-deepen-refugee-hunger?traffic_source=rss) ⭐️ 7.0/10

由于资金短缺，肯尼亚超过 62.5 万名难民面临失去粮食援助的风险。报道未说明援助削减的具体规模、生效时间或受影响营地，也未交代资金缺口数额。

rss · Al Jazeera · 1月1日 00:32

**「背景」** 世界粮食计划署此前警告，肯尼亚难民正因关键资金短缺而面临更严重的粮食不安全，该机构被迫将粮食援助降至有记录以来的最低水平。该署还表示，其在肯尼亚北部每月为 50 万名难民分发 9300 吨粮食，成本为 960 万美元。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.wfp.org/news/refugees-kenya-risk-worsening-hunger-wfp-faces-critical-funding-shortfall">Refugees in Kenya at risk of worsening hunger as WFP faces critical...</a></li>
<li><a href="https://www.yahoo.com/news/funding-shortfall-forces-u-n-cut-refugee-food-134043152.html">Funding shortfall forces U . N . to cut refugee food rations in Kenyan ...</a></li>

</ul>
</details>

**标签**: `#humanitarian crisis`, `#refugees`, `#food insecurity`, `#Kenya`, `#aid funding`

---

<a id="item-world-news-3"></a>
### [美国将加拿大汽车关税上调至 35%](https://www.aljazeera.com/news/2027/1/1/us-raises-tariffs-on-canadian-autos-from-25-to-35-percent?traffic_source=rss) ⭐️ 7.0/10

美国政府将加拿大汽车关税从 25%提高到 35%，特朗普称加拿大“多年来一直在占我们便宜”，美加贸易紧张进一步升级。报道未说明新税率的生效时间、适用范围或加拿大的回应。

rss · Al Jazeera · 1月1日 00:17

**「背景」** 此前美国对加拿大汽车征收 25%关税；据 BBC 报道，特朗普签署公告将税率再提高 10 个百分点，白宫同时表示加拿大核心汽车零部件也将面临 35%的从价关税。

**「影响」** 对加拿大汽车及核心零部件出口商而言，35%的关税将直接提高其进入美国市场的成本；白宫称此举旨在保护国家安全，并回应加拿大针对美国汽车业的报复性关税。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.newsefir.net/en/post/trump-canada-auto-tariffs-35">Trump raises tariffs on Canadian cars and auto parts to 35 ...</a></li>
<li><a href="https://www.bbc.com/news/articles/cxr556j571y1o">Trump raises US auto tariffs on Canada in trade war escalation</a></li>

</ul>
</details>

**标签**: `#US-Canada trade`, `#tariffs`, `#automotive industry`, `#trade policy`, `#North America`

---

<a id="item-world-news-4"></a>
### [特朗普称对伊行动不迫近 伊朗备战](https://www.aljazeera.com/news/2027/1/1/iranian-foreign-minister-says-tehran-ready-for-war-as-us-mulls-next-steps?traffic_source=rss) ⭐️ 7.0/10

特朗普表示，目前没有计划立即对伊朗采取行动。伊朗方面则警告称已做好战争准备。与此同时，地区外交努力正在加强，外界担心美伊可能再次爆发敌对行动。

rss · Al Jazeera · 1月1日 00:16

**「背景」** 据伊朗国际电视台报道，特朗普在回答是否可能恢复对伊打击时说：“没有迫近的行动，但伊朗行为不当。”伊朗外长阿拉格齐则警告，若打击恢复，德黑兰“已准备好战争”，并称“不要威胁我们”。伊朗国家媒体还报道，南部阿巴斯港和格什姆岛周五凌晨听到数次爆炸声。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.news18.com/world/us-planning-fresh-strikes-on-iran-trump-says-nothing-imminent-but-theyre-misbehaving-as-war-continues-into-2027-ws-lrt-10491220.html">US Planning Fresh Strikes On Iran? Trump Says &#x27;Nothing ...</a></li>
<li><a href="https://www.iranintl.com/en/202701011812">Trump says no imminent strikes on Iran, warns Tehran is ...</a></li>

</ul>
</details>

**标签**: `#US-Iran tensions`, `#Middle East diplomacy`, `#geopolitics`, `#military escalation risk`

---

<a id="item-world-news-5"></a>
### [习近平新年贺词呼吁台湾支持统一](https://www.aljazeera.com/news/2026/12/31/chinas-xi-urges-taiwanese-to-support-reunification-in-new-year-address?traffic_source=rss) ⭐️ 7.0/10

习近平在 2026 年新年贺词中呼吁台湾民众支持“统一”。这一表态距特朗普称台湾是中国的一部分仅数日，台北方面因此对美国政策走向表示担忧。

rss · Al Jazeera · 12月31日 23:47

**「背景」** 特朗普于 12 月 27 日在社交媒体上称台湾是中国的一部分，路透社指出这似乎与华盛顿长期政策不符。台湾方面 12 月 28 日批评该说法“错误”且“无助于”台美合作，路透社 12 月 29 日又报道称，相关言论在台北引发对美国政策转向的担忧。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/28/world/asia/taiwan-trump-china-chips.html">Taiwan Rejects Trump ’s Claim That Island Is Part of China</a></li>
<li><a href="https://www.reuters.com/world/china/trump-calls-taiwan-part-china-social-media-post-2026-12-28/">Trump calls Taiwan part of China in social media post | Reuters</a></li>
<li><a href="https://www.reuters.com/world/china/trumps-taiwan-remarks-raise-concerns-over-us-policy-shift-2026-12-29/">Trump&#x27;s remarks raise concerns in Taiwan over US policy shift</a></li>

</ul>
</details>

**标签**: `#Taiwan`, `#China`, `#Cross-Strait Relations`, `#US Foreign Policy`, `#Geopolitics`

---

<a id="item-world-news-6"></a>
### [刚果（金）与反政府联盟宣布人道主义暂停](https://www.aljazeera.com/news/2026/12/31/dr-congo-rebel-alliance-announce-humanitarian-pause-in-fighting?traffic_source=rss) ⭐️ 7.0/10

刚果（金）政府与一个反政府联盟宣布在战斗中实施人道主义暂停。此举可能让人道救援进入受埃博拉病毒重创的地区。

rss · Al Jazeera · 12月31日 23:45

**「背景」** 据半岛电视台报道，此次为期一个月的暂停是在卡塔尔会谈中达成的，反政府联盟包括卢旺达支持的 M23 武装。此前，世卫组织总干事在联合国安理会会议上呼吁在刚果（金）实施为期六个月的人道主义停火，以遏制埃博拉疫情；2026 年埃博拉疫情主要发生在刚果（金）东部及邻国，首批病例于 5 月 14 日在伊图里省报告。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Ebola_epidemic">2026 Ebola epidemic - Wikipedia</a></li>
<li><a href="https://news.un.org/en/story/2026/12/1168970">Humanitarian truce needed in DRC to contain Ebola , WHO... | UN News</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/31/dr-congo-rebel-alliance-announce-humanitarian-pause-in-fighting">DR Congo, rebel alliance announce ‘humanitarian pause’ in ...</a></li>

</ul>
</details>

**标签**: `#DR Congo`, `#humanitarian pause`, `#armed conflict`, `#Ebola`, `#humanitarian access`

---

<a id="item-world-news-7"></a>
### [巴基斯坦称两省冲突致 68 人死亡](https://www.aljazeera.com/news/2026/12/31/pakistan-says-23-soldiers-45-fighters-killed-in-two-provinces?traffic_source=rss) ⭐️ 7.0/10

巴基斯坦军方表示，该国两个省发生的冲突造成 23 名士兵和 45 名武装人员死亡。军方称，其中 18 名士兵在俾路支省靠近阿富汗边境的一处安全哨所遭无人机袭击时丧生。报道未说明另一省的具体地点、袭击方身份，以及其余伤亡的分布情况。

rss · Al Jazeera · 12月31日 20:46

**「背景」** 俾路支省长期存在叛乱活动，参与者包括俾路支民族主义分离组织和伊斯兰武装分子，巴基斯坦与伊朗政府均在该地区与武装组织作战。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Insurgency_in_Balochistan">Insurgency in Balochistan - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Pakistan`, `#Balochistan`, `#security`, `#conflict`, `#Afghanistan border`

---

<a id="item-world-news-8"></a>
### [金正恩声援古巴并强调导弹防御](https://www.aljazeera.com/news/2027/1/1/kim-jong-un-urges-cuba-to-safeguard-its-sovereignty-following-us-strikes?traffic_source=rss) ⭐️ 6.0/10

据半岛电视台简短报道，金正恩在美国对古巴发动袭击后表达对古巴的支持，并强调朝鲜导弹防御能力的进展。报道未提供袭击的具体细节、朝方回应的完整内容或后续影响。

rss · Al Jazeera · 1月1日 02:47

**「背景」** 半岛电视台报道称，金正恩在致古巴总统米格尔·迪亚斯-卡内尔的信中呼吁古巴捍卫主权，背景是美国对古巴的军事打击。另有报道称，金正恩将美方行动称为“野蛮”的侵犯主权行为，并称朝鲜将在 1 月让两个新的战略导弹单位进入战斗警戒状态。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2027/1/1/kim-jong-un-urges-cuba-to-safeguard-its-sovereignty-following-us-strikes">Kim Jong Un urges Cuba to ‘safeguard its sovereignty ...</a></li>
<li><a href="https://www.outlookindia.com/international/kim-jong-un-trump-nuclear-status-cuba-strike-2027">Kim Calls US Strike On Cuba &#x27;Barbaric&#x27; But Says He Has &#x27;Good ...</a></li>
<li><a href="https://www.msn.com/en-us/news/other/kim-jong-un-puts-two-missile-units-on-combat-alert-after-us-strikes-on-cuba/ar-AA2kH2jE">Kim Jong Un puts two missile units on combat alert after US ...</a></li>

</ul>
</details>

**标签**: `#North Korea`, `#Cuba`, `#US foreign policy`, `#diplomacy`, `#missile defense`

---

<a id="item-world-news-9"></a>
### [特朗普援引 1954 年反共法涉古巴](https://www.aljazeera.com/news/2027/1/1/trump-triggers-cold-war-era-anti-communist-law-to-target-ties-to-cuba?traffic_source=rss) ⭐️ 6.0/10

特朗普签署总统备忘录，援引 1954 年《共产党控制法》，并要求美国司法部长决定如何将该法适用于与古巴有关联的对象。备忘录目前只提出适用判断，未说明具体调查对象、适用范围或处罚措施。

rss · Al Jazeera · 1月1日 02:18

**「背景」** 1954 年《共产党控制法》是冷战时期的反共立法，规定加入或留在被认定为共产党控制的组织可能面临处罚。此次备忘录要求司法部长与政府其他官员协商，判断与古巴共产党政权有关联的个人和组织是否可能依该法承担责任。

**「影响」** 对与古巴政权有关联的个人和组织而言，直接风险是可能被纳入依据该法展开的调查或责任评估；但备忘录尚未列出具体对象或处罚方式，实际影响取决于司法部长的判断。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theepochtimes.com/us/trump-invokes-anti-communism-law-to-probe-cuba-tied-groups-6143492">Trump Invokes Anti- Communism Law to Probe Cuba -Tied Groups</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/trump-administration-probes-supporters-cuban-002555635.html">Trump administration probes supporters of Cuban government, citing...</a></li>
<li><a href="https://www.thegatewaypundit.com/2026/12/breaking-trump-invokes-communist-control-act-investigate-dsa/">BREAKING: Trump Invokes Communist Control Act to Investigate...</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#US foreign policy`, `#sanctions`, `#Cold War-era law`, `#Trump administration`

---

<a id="item-world-news-10"></a>
### [联合国谴责苏丹无人机袭击致半岛电视台摄像师死亡](https://www.aljazeera.com/video/newsfeed/2026/12/31/un-condemns-drone-strike-that-killed-al-jazeera-cameraman-in-sudan?traffic_source=rss) ⭐️ 6.0/10

联合国发言人斯特凡·迪雅里克谴责苏丹一家酒店遭无人机袭击，袭击导致半岛电视台一名摄像师死亡。现有简报未说明袭击方、具体地点或是否已展开调查。

rss · Al Jazeera · 12月31日 21:17

**「背景」** 据半岛电视台报道，遇难者是半岛电视台摄像师埃尔塔伊布·哈桑（Eltayib Hassan），袭击发生在苏丹东部城市加达里夫的一家酒店；一名苏丹军方消息人士称，有迹象显示半岛电视台团队在快速支援部队的无人机袭击中被蓄意针对。无国界记者组织谴责此次针对记者所在酒店的双连击，并称其构成战争罪；保护记者委员会则呼吁进行独立调查以查明责任人。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/31/al-jazeera-cameraman-killed-in-drone-strike-on-hotel-in-eastern-sudan">Drone attack kills Al Jazeera cameraman Eltayib Hassan in Sudan</a></li>
<li><a href="https://rsf.org/en/sudan-rsf-condemns-drone-attack-killed-al-jazeera-cameraman-al-tayeb-hassan-gedaref-and-calls">Sudan: RSF condemns drone attack that killed Al Jazeera ...</a></li>
<li><a href="https://cpj.org/2026/12/al-jazeera-cameraman-eltayib-hassan-killed-in-drone-strike-in-sudan/">Al Jazeera cameraman Eltayib Hassan killed in drone strike in ...</a></li>

</ul>
</details>

**标签**: `#Sudan conflict`, `#press freedom`, `#UN`, `#drone strike`, `#Al Jazeera`

---
{% endraw %}
