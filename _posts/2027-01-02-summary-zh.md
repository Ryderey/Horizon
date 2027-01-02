---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

{% raw %}
> 从 64 条内容中筛选出 19 条重要资讯。

---

**科技新闻**
1. [nv-uefi-unlocker：Rust 版 NVIDIA GPU UEFI 解锁工具](#item-tech-news-1) ⭐️ 7.0/10
2. [OpenBMB MiniCPM-o 进入 GitHub 每日趋势榜](#item-tech-news-2) ⭐️ 7.0/10
3. [NVIDIA 发布 SkillEvaluator 评估 AI Agent 技能与插件](#item-tech-news-3) ⭐️ 7.0/10
4. [code-vad：18 KiB 纯 C 语音活动检测](#item-tech-news-4) ⭐️ 7.0/10
5. [OoOpsie：乱序 CPU 流水线交互模拟器](#item-tech-news-5) ⭐️ 7.0/10
6. [TRELLIS.3 项目页上线，权重尚未公开](#item-tech-news-6) ⭐️ 7.0/10
7. [Travis CI 在线平台将于 2027 年 6 月 30 日后关停](#item-tech-news-7) ⭐️ 7.0/10
8. [2026 年 LLM 回顾：工具循环中的智能体](#item-tech-news-8) ⭐️ 7.0/10
9. [Anthropic 承认误将聊天标题与位置数据共享给 Sift](#item-tech-news-9) ⭐️ 7.0/10
10. [华为 Atlas 650E 单卡解码吞吐突破 5,000 tokens/s](#item-tech-news-10) ⭐️ 7.0/10
11. [特斯拉首次演示第三代 Optimus 自主踢球与搬沙发](#item-tech-news-11) ⭐️ 7.0/10

**科技博客**
1. [对软件工程与 AI 保持乐观的十个理由](#item-tech-blog-1) ⭐️ 4.0/10

**财经新闻**
1. [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](#item-finance-news-1) ⭐️ 7.0/10

**国际新闻**
1. [伊朗向以色列发射导弹回击美以](#item-world-news-1) ⭐️ 9.0/10
2. [美媒称以色列试图刺杀伊朗最高领袖](#item-world-news-2) ⭐️ 7.0/10
3. [乌克兰新年停火结束，全国发布导弹警报](#item-world-news-3) ⭐️ 6.0/10
4. [英国 2026 年小船偷渡人数降至六年来最低](#item-world-news-4) ⭐️ 6.0/10
5. [纽约曼哈顿货车爆炸致至少 8 人受伤](#item-world-news-5) ⭐️ 6.0/10
6. [联合国驻黎巴嫩维和部队启动分阶段撤离](#item-world-news-6) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [nv-uefi-unlocker：Rust 版 NVIDIA GPU UEFI 解锁工具](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 7.0/10

GitHub 项目 physicsdolphin/nv-uefi-unlocker 提供了一个用 Rust 编写的 UEFI 预驱动工具，可在 Windows、Linux、Hackintosh 及其他支持 EFI 启动的系统上解锁 NVIDIA GPU 的 SS、ReBAR 和 GPC/TPC 等设置。项目描述称其流程为 SEC2 scrubber → FWSEC/WPR2 → signed Booter → 通用任意 PLM 攻击的 falcgen-payload，并称已在大多数 RTX 20/30/40 与 GTX 16 系列上验证。上述验证来自项目自述，所给材料未提供独立测试或实现细节。

github · physicsdolphin · 1月2日 03:03

**「背景」** UEFI 预驱动是在操作系统显卡驱动加载前执行的固件阶段程序，因此可在驱动接管前修改 GPU 配置。

**标签**: `#UEFI`, `#NVIDIA GPU`, `#firmware modification`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-2"></a>
### [OpenBMB MiniCPM-o 进入 GitHub 每日趋势榜](https://github.com/OpenBMB/MiniCPM-o) ⭐️ 7.0/10

OpenBMB 的 MiniCPM-o 仓库进入 GitHub 每日趋势榜，当前累计 28,404 星，单日新增 362 星。项目以 Python 编写，简介为“边思考边行动，同时看、听、说”。该条目仅提供趋势榜元数据，未给出具体模型版本或技术细节。

github · OpenBMB · 1月2日 03:03

**「背景」** 项目页面介绍，MiniCPM-o 5.5 是原生全双工全模态智能体模型，基于 35B-A3B MoE 架构，将全双工交互从对话扩展到自主行动；Hugging Face 上也提供了对应模型页面。

**「影响」** 项目页面称 MiniCPM-o 5.5 已于 2026 年 12 月 29 日开源，博客、模型权重和部署指南均已提供，开发者可获取权重并参考部署文档。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/OpenBMB/MiniCPM-o">GitHub - OpenBMB / MiniCPM - o : See, listen, and speak while thinking...</a></li>
<li><a href="https://huggingface.co/openbmb/MiniCPM-o-5_5">openbmb / MiniCPM - o -5_5 · Hugging Face</a></li>

</ul>
</details>

**标签**: `#multimodal AI`, `#open-source models`, `#GitHub trending`, `#Python`, `#AI models`

---

<a id="item-tech-news-3"></a>
### [NVIDIA 发布 SkillEvaluator 评估 AI Agent 技能与插件](https://github.com/NVIDIA/SkillEvaluator) ⭐️ 7.0/10

NVIDIA 在 GitHub 发布 SkillEvaluator，一个用 Python 编写的多层级框架，用于评估 AI agent 技能与插件，覆盖质量门禁、安全扫描、harness 兼容性检查、语义重叠检测、合成评估数据集生成，以及衡量技能如何影响 agent 行为的实时评估，并提供可复用的 CI 模板。仓库当前有 5,949 个 star，单日新增 177 个；来源未提供基准测试、版本或采用数据。

github · NVIDIA · 1月2日 03:03

**「背景」** 据 NVIDIA 文档，SkillEvaluator 是 NVIDIA Verified Skills 和 NVIDIA/skills 目录的一部分。NVIDIA 2026 年 8 月 19 日的博客称，OpenClaw（ClawHub）与 Nous Research（Hermes Agent）的合作伙伴试点已集成该框架，用于实时评估和安装前安全扫描。

**「影响」** 对技能作者和平台维护者，最直接的用法是把仓库提供的可复用 CI 模板接入任意仓库，在 CI 中运行质量、安全与兼容性检查；NVIDIA 博客称，在 30 多个 NVIDIA 产品的 300 多个已验证技能、两个 agent harness 上，平均 Skill Lift 为 Correctness 41 分、Effectiveness 39 分。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://docs.nvidia.com/skills/skillevaluator">SkillEvaluator - NVIDIA Documentation Hub</a></li>
<li><a href="https://developer.nvidia.com/blog/evaluating-ai-agent-skill-performance-with-nvidia-skillevaluator/">Evaluating AI Agent Skill Performance with NVIDIA SkillEvaluator</a></li>
<li><a href="https://github.com/NVIDIA/SkillEvaluator">GitHub - NVIDIA/SkillEvaluator: Multi-tier framework for ...</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#evaluation`, `#security scanning`, `#CI/CD`, `#open source`

---

<a id="item-tech-news-4"></a>
### [code-vad：18 KiB 纯 C 语音活动检测](https://arxiv.org/abs/2612.49265) ⭐️ 7.0/10

code-vad 是一个约 18 KiB 的 C 实现，使用显式 DSP 启发式而非神经网络进行语音活动检测（VAD），面向嵌入式与低资源音频系统。它不依赖神经网络运行时，判断的是音频中是否存在语音活动。

hackernews · freelaptops · 1月1日 20:54 · [社区讨论](https://news.ycombinator.com/item?id=51152038)

**「背景」** 语音活动检测（VAD）用于判断音频片段中是否有人声，常作为语音识别、降噪或唤醒系统的前置环节。该论文标题将 code-vad 描述为“可解释的纯代码流式语音活动检测”，并注明使用 C99 编写。

**「影响」** 对嵌入式与低资源音频系统，这一实现提供了不依赖神经网络运行时的 VAD 选项，可在受限设备上集成。

**「社区讨论」** 有评论者报告基准测试中 Silero VAD 更快，且 code-vad 需要编译器调优才能获得约 60% 的提速；另有人澄清该任务只检测语音活动而非语音转文字，并认为其更接近区分背景噪声。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://arxiv.org/abs/2612.49265">[2612.49265] code-vad: Explainable Pure-Code Streaming Voice ...</a></li>

</ul>
</details>

**标签**: `#voice activity detection`, `#DSP`, `#embedded systems`, `#C`, `#heuristic learning`

---

<a id="item-tech-news-5"></a>
### [OoOpsie：乱序 CPU 流水线交互模拟器](https://ooopsie.dev/) ⭐️ 7.0/10

开发者 Matt Godbolt 以 Show HN 形式发布了 OoOpsie，这是一个面向乱序执行 CPU 流水线的交互式模拟器和可视化探索工具，覆盖多种 CPU 类型，定位为教学与实验用途。作者同时说明，网站是在大量 AI 辅助下完成的。

hackernews · mattgodbolt · 1月1日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51146566)

**「背景」** 乱序执行让 CPU 在操作数就绪时提前执行指令，而不是严格按程序顺序，因此理解流水线、缓存和分支预测的交互是学习重点。OoOpsie 站点说明称，用户可以逐周期步进模拟的乱序 CPU，观察缓存填充、分支预测失误以及 Spectre/Meltdown 泄露秘密；HN 讨论还提到作者在 2026 年圣诞日历中每天一集讲解现代处理器的乱序执行。

**「影响」** 对教学和自学场景，OoOpsie 把抽象的流水线状态变成可视化界面，适合课堂演示和实验；但评论者指出手机端信息密度过高，3D 界面也可能带来模糊和性能开销，实际使用更适合桌面环境。

**「社区讨论」** 评论者推荐用 llvm-mca 在命令行查看类似的流水线时间线，并认为 OoOpsie 是方便的教学工具；也有人反馈手机屏幕信息过密，建议去掉 3D 界面，因为其可能模糊且拖慢显示。另有评论者希望作者制作讲解视频。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ooopsie.dev/">OoOpsie : watch a CPU run code out of order</a></li>
<li><a href="https://news.ycombinator.com/item?id=51146566">Show HN: OoOpsie – Out - of - order pipeline simulator ... | Hacker News</a></li>

</ul>
</details>

**标签**: `#CPU microarchitecture`, `#out-of-order execution`, `#performance analysis`, `#interactive visualization`, `#developer tools`

---

<a id="item-tech-news-6"></a>
### [TRELLIS.3 项目页上线，权重尚未公开](https://microsoft.github.io/TRELLIS.3/) ⭐️ 7.0/10

TRELLIS.3 项目页已上线，但讨论中有用户指出模型权重目前尚未发布，外界还无法直接下载、复现或评估该模型。项目页在 Hacker News 引发了对 3D 生成模型用于游戏资产的集中讨论，涉及现有工作流、资产质量和可用性。由于缺少权重，当前讨论更多基于项目展示和上一代 TRELLIS 的使用经验，而非对 TRELLIS.3 的独立测试。

hackernews · lasajar · 1月1日 17:06 · [社区讨论](https://news.ycombinator.com/item?id=51148915)

**「背景」** TRELLIS 是微软此前推出的原生 3D 生成模型，采用统一的 Structured Latent 表示和 Rectified Flow Transformers 来生成 3D 资产（tool-2-1）。据论文摘要，TRELLIS.3 被定位为统一 3D 生成基础模型，面向将生成、检查与修改组合成闭环的工作流（tool-2-3）。

**「影响」** 在权重发布前，开发者无法直接下载和本地测试 TRELLIS.3；已有游戏开发者仍在用 TRELLIS 2 等现有模型搭建资产与动画流程。

**「社区讨论」** 讨论集中在可用性与工作流：有用户指出权重尚未发布，并分享用 TRELLIS 2 为游戏皮肤生成动画的流程，称其可适配不同身体结构。另一位开发者认为这类模型远看效果不错，但若缺少良好的后处理工作流，往往不够游戏就绪，可能出现偏差或面数过高。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://microsoft.github.io/TRELLIS/">TRELLIS: Structured 3D Latents for Scalable and Versatile 3D ...</a></li>
<li><a href="https://arxiv.org/abs/2612.49085">[2612.49085] A Unified 3D Generation Model for the Agent Era</a></li>

</ul>
</details>

**标签**: `#3D generation`, `#generative AI`, `#game development`, `#model release`

---

<a id="item-tech-news-7"></a>
### [Travis CI 在线平台将于 2027 年 6 月 30 日后关停](https://news.ycombinator.com/item?id=51150413) ⭐️ 7.0/10

Travis CI 已通知客户，其在线 CI/CD 平台将在 2027 年 6 月 30 日后停止提供。公司称竞争格局已显著变化，因此决定停用该平台；在此之前服务照常运行。通知面向仍在使用托管服务的客户，未给出替代平台或迁移方案。

hackernews · smsm42 · 1月1日 18:48

**「背景」** 持续集成（CI）平台会在代码提交后自动运行构建和测试，帮助维护者发现回归；Travis CI 是这类托管服务中的早期代表之一。

**「影响」** 仍在使用 Travis CI 托管服务的团队需要在 2027 年 6 月 30 日前迁移流水线，并保存构建数据、替换平台中保存的密钥。

**「社区讨论」** 有评论者回忆 Travis CI 是早期开源项目的首选 CI，并称赞其界面和易用性；也有人质疑在 CI 需求旺盛时为何仍会关停，并讨论免费增值模式在 AI 工具冲击下面临的压力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.rakibulinux.com/blogs/travis-ci-shutting-down-migrate-github-actions">Travis CI Shutdown, June 30, 2027: What to Save and Move</a></li>

</ul>
</details>

**标签**: `#CI/CD`, `#Travis CI`, `#developer tools`, `#open source`, `#software engineering`

---

<a id="item-tech-news-8"></a>
### [2026 年 LLM 回顾：工具循环中的智能体](https://simonwillison.net/2027/Jan/1/2026-in-llms/) ⭐️ 7.0/10

Simon Willison 的年度回顾认为，2026 年 LLM 的关键变化是“在循环中调用工具以达成目标”的智能体从概念走向可用，并成为模型最重要的能力。他称，2025 年 11 月的 GPT-5.1 和 Claude Opus 4.5 是首批 agent-class 模型，2026 年 6 月的 Claude Fable（及 Mythos）5 属于 goal-class，而年底的 Claude Opus 5.6、GPT-6.3 Astra 和 Gemini 4 Neon 则被他归为能从模糊请求中自行推导目标的 imagination-class 模型。他还指出，编程智能体自 2026 年 1 月起迅速普及，改变了软件开发实践，并称“95% 的代码由 AI 编写”已不再令人惊讶。他同时称，AI 实验室找到了以代码为核心的商业模式；这些是回顾性判断，而非独立基准测试结果。

rss · Simon Willison · 1月1日 23:58

**「背景」** 这一框架的前身是 2024 年仍不统一的“agent”定义；到 2025 年，Willison 认为“在循环中运行工具以实现目标”已成为可信且有用的定义。

**「对开发团队的影响」** 对采用编程智能体的团队而言，影响已从写代码延伸到验证：StrongDM 的“软件工厂”主张人类既不写也不读代码，Willison 称如何验证智能体产出的质量、以便负责任地用于生产，是全年最有趣也最具挑战的问题之一。

**标签**: `#LLM agents`, `#AI-assisted software engineering`, `#AI industry`, `#annual review`, `#recursive self-improvement`

---

<a id="item-tech-news-9"></a>
### [Anthropic 承认误将聊天标题与位置数据共享给 Sift](https://x.com/AnthropicAI/status/2138823726552809906) ⭐️ 7.0/10

Anthropic 更新支持页面，承认无意中将用户的聊天、项目及 Artifacts 标题发送给反欺诈供应商 Sift，并在部分情况下共享了移动设备位置数据。公司称 Sift 不需要这些数据、本不应发送，目前正在修复，并与 Sift 合作从其系统中删除相关数据；Sift 表示不会用这些标题训练模型。受影响范围包括 Claude 网页版和桌面版（2024 年 6 月至 2026 年 12 月）及 Claude Code 等，Claude API 等入口未涉及。首席技术官 Rahul Patil 就过去一周披露的两起隐私事件道歉，承诺审查所有供应商关系、删除不必要数据并透明披露数据收集范围。

telegram · zaihuapd · 1月1日 03:23

**「背景」** Sift 是 Anthropic 用于检测虚假账户与欺诈的外部供应商。Anthropic 表示，Sift 并不需要这些聊天标题或位置数据，本不应发送。

**「影响」** 对受影响用户而言，移动端需升级至 1.260709 或更高版本；Anthropic 表示正与 Sift 合作删除数据，但未说明删除完成时间。

**标签**: `#AI隐私`, `#Anthropic`, `#数据泄露`, `#供应商风险`, `#事件响应`

---

<a id="item-tech-news-10"></a>
### [华为 Atlas 650E 单卡解码吞吐突破 5,000 tokens/s](https://mp.weixin.qq.com/s/4dKyhn3-nrFmnqk6weLQLw) ⭐️ 7.0/10

华为计算 12 月 31 日披露，Atlas 650E 在基于 vLLM-Ascend v0.35.0rc 的 POC 中完成 DeepSeek-V4.1-Flash 部署与优化，双机 16 卡、128K 上下文实测下单卡纯解码输出突破 5,000 tokens/s，平均单字时延低至 8.1 ms。与 vLLM-Ascend v0.34.0rc 相比，纯解码吞吐提升 61.7%，端到端吞吐提升 44.6%，测试采用预填充与解码分离的 1P1D 架构。上述数据由华为披露，属于 POC 结果，尚无独立验证或完整测试方法说明。

telegram · zaihuapd · 1月1日 04:25

**「背景」** vLLM-Ascend 是面向升腾硬件的 vLLM 适配版本，此次性能对比的基线为 v0.34.0rc。测试采用的 1P1D 架构将预填充与解码阶段分离部署。

**「部署影响」** DeepSeek-V4.1-Flash 是 552B 参数的原生多模态 MoE 模型，最高支持 1M 上下文，而此次 POC 仅覆盖 128K 上下文；部署方若需更长上下文，应针对实际长度和硬件配置另行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://docs.vllm.ai/projects/ascend/en/latest/tutorials/models/DeepSeek-V4.1-Flash.html">DeepSeek - V 4 . 1 - Flash - vLLM Ascend</a></li>

</ul>
</details>

**标签**: `#AI inference`, `#Huawei Ascend`, `#vLLM`, `#LLM serving`, `#performance benchmarking`

---

<a id="item-tech-news-11"></a>
### [特斯拉首次演示第三代 Optimus 自主踢球与搬沙发](https://x.com/Tesla/status/2138675713834365309) ⭐️ 7.0/10

特斯拉当地时间 12 月 31 日发布视频，首次公开展示第三代人形机器人 Optimus 的运行画面，演示内容包括 1v1 踢足球和配合抬起三人座大沙发。特斯拉称，这些动作均由机器人依靠机载摄像头和本地 AI 算力自主完成，没有人工远程操控；该说法目前来自企业演示，尚缺独立验证。马斯克预计 2027 年底开始向外部企业客户交付，加州弗里蒙特工厂已于 2026 年 10 月启动早期生产，但该版本暂未开放销售，也未公布售价。

telegram · zaihuapd · 1月1日 05:58

**「背景」** Optimus 是特斯拉的人形机器人项目，早先曾展示叠衣等演示；Gizmodo 在报道此次发布时提到，距离那次叠衣演示已近两年，并质疑其能否自主完成递水等简单任务。

**「影响」** 对有意采购的企业客户，当前可确认的只有演示和 2027 年底的交付目标；由于该版本未开放销售、未公布售价，且演示缺少独立验证，现阶段难以据此做采购或部署规划。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://gizmodo.com/teslas-robot-soccer-promo-addresses-criticism-raises-more-questions-2000859302">Tesla &#x27;s Optimus Gen 3 Robots Play Soccer , Demo Other Work Tasks</a></li>

</ul>
</details>

**标签**: `#人形机器人`, `#Tesla Optimus`, `#具身智能`, `#自主机器人`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [对软件工程与 AI 保持乐观的十个理由](https://seangoedecke.com/reasons-to-be-optimistic/) ⭐️ 4.0/10

rss · Sean Goedecke · 1月2日 00:00

**「背景」** 作者从 2018 年手写代码、到 2026 年几乎不再手写、再到 2030 年可能不再被付费的个人经历出发，讨论 AI 对软件工程职业的冲击；他承认悲观情绪合理，但试图给出十个保持乐观的理由。

**「方案」** 他的核心判断是，AI 能力提升不等于工程师价值归零。作者援引国际象棋等领域的经验指出，AI 超越人类后，人机协作仍可能领先纯 AI 数十年；而 LLM 会奖励专业知识，因为懂软件的人更能驾驭代理。其次，工程师的工作不只是产出“最好的代码”，还要让代码符合公司价值，并判断何为缺陷、缺陷多严重，这些依赖对人的理解，恰是模型较弱之处。作者也提醒，当前代理在品味上仍有明显缺口，纯“氛围编程”能否长期维护尚未验证，不能只看演示。若 AI 让软件供给激增，杰文斯悖论可能成立：2028 年或许每百万行代码只需一名工程师，但代码总量若增长几个数量级，人类工程师需求未必下降。AI 网络攻击还可能迫使过去不重视软件工程的公司建立常备团队，他估计这甚至可能让科技行业规模大致翻倍。最后，训练撞墙、安全限制和监管政治阻力都可能限制能力继续跃升，而历史上重大变革的预测往往失准。

**「启示」** 作者的核心论点是：AI 会重塑软件工程，但专业判断、组织情境理解和维护责任仍可能让人机协作长期存在；面对剧烈变革，对结局应保留历史性的谦逊。

**标签**: `#AI and software engineering`, `#labor market forecasting`, `#LLM limitations`, `#software maintenance`, `#technology policy`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 7.0/10

据英国《金融时报》12 月 28 日报道，OpenAI 第三季度运营亏损 135 亿美元，超过 Anthropic 自 2021 年成立以来的累计运营亏损，公司仍计划在 2027 年上半年上市。

telegram · zaihuapd · 1月1日 04:56

**「背景」** OpenAI 已于 2026 年 6 月秘密提交上市文件，报道称该亏损包含股权激励支出，数据来自媒体、未经审计文件确认；同期 Anthropic 运营亏损 5.67 亿美元、收入近 170 亿美元，而 OpenAI 收入约 100 亿美元。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://finance.yahoo.com/technology/ai/articles/openai-lost-more-money-3-151944771.html?fr=sycsrp_catchall">OpenAI Lost More Money in 3 Months Than Anthropic Has in Its ...</a></li>
<li><a href="https://valueaddvc.com/blog/is-anthropic-profitable-2026-losses-burn-rate-and-the-path-to-breakeven">Is Anthropic Profitable? Q3 2026 Swung to a $ 567 M Operating Loss</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#IPO`, `#AI industry`, `#operating loss`, `#corporate finance`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [伊朗向以色列发射导弹回击美以](https://www.aljazeera.com/video/newsfeed/2027/1/2/iran-fires-missiles-at-israel-in-retaliation-to-us-israeli-strikes?traffic_source=rss) ⭐️ 9.0/10

半岛电视台报道，伊朗已向以色列发射导弹，此前美国和以色列恢复对伊朗的打击。报道称，特朗普表示“漫长的等待已经结束”，伊朗、耶路撒冷和特拉维夫均传出爆炸声，美以空袭波及德黑兰等城市。该报道未提供导弹数量、落点或伤亡信息，相关说法尚缺乏独立核实。

rss · Al Jazeera · 1月2日 01:29

**「背景」** 美联社报道，美以此次发动的是联合行动，标志着这场已持续 10 个月的冲突在经历数月相对平静后重新回到大规模作战。

**「影响」** 据欧洲新闻台报道，以色列全国拉响防空警报并警告伊朗导弹来袭，迪拜也短暂发布空袭警报。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://apnews.com/article/mideast-gaza-january-1-2027-3f0e95770678ea3bff06f2b4313c986d">The US and Israel launch new joint strikes on Iran, Tehran ...</a></li>
<li><a href="https://www.euronews.com/2027/01/02/us-and-israel-launch-massive-strikes-across-iran-trump-warns-tehran-against-retaliation">US and Israel launch joint military operation against Iran | Euronews</a></li>

</ul>
</details>

**标签**: `#Iran-Israel conflict`, `#Middle East`, `#military escalation`, `#retaliation`, `#breaking news`

---

<a id="item-world-news-2"></a>
### [美媒称以色列试图刺杀伊朗最高领袖](https://www.aljazeera.com/video/newsfeed/2027/1/2/us-media-reports-israel-tried-to-assassinate-irans-supreme-leader?traffic_source=rss) ⭐️ 7.0/10

半岛电视台报道，福克斯新闻和 Axios 称以色列最新对伊朗的袭击试图刺杀伊朗最高领袖。报道未说明袭击是否成功、最高领袖是否受伤，也未提供可独立核实的细节。相关说法目前仅来自媒体援引的消息源，尚待官方确认。

rss · Al Jazeera · 1月2日 01:30

**「背景」** 伊朗最高领袖是伊朗政教体系的最高权威。Axios 援引三名知情人士称，袭击发生在伊朗东北部城市马什哈德，目标为穆杰塔巴·哈梅内伊；一名以色列高级官员称，以方在袭击后告知美国，有“强烈迹象”表明哈梅内伊当时在遭袭建筑内。福克斯新闻则称，以军战机在“Operation True Alliance”行动的首轮打击中瞄准了哈梅内伊在马什哈德的掩体。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.axios.com/2027/01/01/khameni-assassination-attempt-israel">Israel tries to assassinate Iran Supreme Leader Mojtaba ...</a></li>
<li><a href="https://www.foxnews.com/world/israeli-warplanes-target-irans-supreme-leader-mojtaba-khameneis-mashhad-bunker-other-top-regime-officials">US, Israel strike Mashhad targeting Iran &#x27;s supreme ... | Fox News</a></li>

</ul>
</details>

**标签**: `#Iran-Israel conflict`, `#assassination attempt`, `#Middle East`, `#media reports`, `#geopolitical escalation`

---

<a id="item-world-news-3"></a>
### [乌克兰新年停火结束，全国发布导弹警报](https://www.aljazeera.com/news/2027/1/1/missile-alerts-issued-across-ukraine-after-new-year-ceasefire-ends?traffic_source=rss) ⭐️ 6.0/10

乌克兰在全国范围发布导弹警报，此前由美国斡旋的新年停火已经结束。俄罗斯和乌克兰互相指责对方在停火期间违反协议数千次。现有报道未提供警报规模、伤亡情况或独立核实信息。

rss · Al Jazeera · 1月1日 23:37

**「背景」** 据半岛电视台等媒体报道，这次停火为期 48 小时，警报在停火到期后数分钟内于基辅以及乌克兰北部和中部地区响起；这是三次节日停火安排中的第二次。

**「影响」** 对乌克兰居民和地方政府而言，停火到期后数分钟内警报即恢复，基辅及北部、中部地区需重新应对导弹威胁；公开安排显示 1 月 5 日还有第三个 48 小时停火窗口，而首个窗口仅部分有效。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2027/1/1/missile-alerts-issued-across-ukraine-after-new-year-ceasefire-ends">Missile alerts issued across Ukraine after New Year ceasefire ...</a></li>
<li><a href="https://www.yahoo.com/news/world/articles/missile-alerts-across-ukraine-minutes-212718494.html?fr=sycsrp_catchall">Missile alerts across Ukraine minutes after U.S.-brokered New ...</a></li>
<li><a href="https://qz.com/missile-alerts-ukraine-new-year-ceasefire-ends-010127">Missile alerts sound across Ukraine as New Year ceasefire ends</a></li>
<li><a href="https://en.wikipedia.org/wiki/2026%E2%80%932027_Christmas/New_Year_Russo-Ukrainian_ceasefires">2026–2027 Christmas/New Year Russo-Ukrainian ceasefires</a></li>
<li><a href="https://www.nbcnews.com/world/ukraine/russia-ukraine-war-new-year-ceasefire-ends-rcna617335">Missile alerts across Ukraine minutes after U.S.-brokered New ...</a></li>

</ul>
</details>

**标签**: `#Russia-Ukraine war`, `#ceasefire`, `#missile strikes`, `#international security`

---

<a id="item-world-news-4"></a>
### [英国 2026 年小船偷渡人数降至六年来最低](https://www.aljazeera.com/news/2027/1/1/uk-migrant-crossings-fall-to-lowest-level-in-six-years-in-2026?traffic_source=rss) ⭐️ 6.0/10

2026 年约有 2.56 万人乘小船穿越英吉利海峡进入英国，比 2025 年减少 38%，为六年来最低水平。报道指出，同期走私者正转向使用更大的船只和新的路线。

rss · Al Jazeera · 1月1日 22:52

**「背景」** 小船穿越通常指移民乘坐小型充气艇等横渡英吉利海峡进入英国，是英国边境管控和庇护政策长期关注的入境方式。

**标签**: `#migration`, `#United Kingdom`, `#asylum policy`, `#Europe`, `#border security`

---

<a id="item-world-news-5"></a>
### [纽约曼哈顿货车爆炸致至少 8 人受伤](https://www.aljazeera.com/video/newsfeed/2027/1/1/several-injured-after-truck-explodes-in-new-york?traffic_source=rss) ⭐️ 6.0/10

1 月 1 日，纽约曼哈顿一辆厢式货车发生爆炸，造成至少 8 人受伤，其中 2 人伤势严重。报道未说明爆炸原因、是否有人被拘留或事件是否具有故意性。

rss · Al Jazeera · 1月1日 21:49

**「背景」** 据多家美国媒体报道，初步调查认为爆炸是意外，由车内连接简易炉灶的丙烷罐引发。一名曾住在车内的男子随后被控鲁莽危害。

**「影响」** 爆炸发生在东村东 10 街 219 号附近，损坏了附近建筑，并引发大规模消防响应。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.foxnews.com/us/3-injured-after-reported-box-truck-explosion-manhattan-fdny-says">Box truck explodes in Manhattan on New Year &#x27; s Day ... | Fox News</a></li>
<li><a href="https://www.nytimes.com/2027/01/01/nyregion/nyc-truck-explosion-east-village.html">Box Truck Explosion in NYC Leaves 8 Injured - The New York Times</a></li>
<li><a href="https://www.cbsnews.com/news/truck-explosion-new-york-city-east-village/">Truck explosion in New York City injures 8; man charged with ...</a></li>
<li><a href="https://www.yahoo.com/news/articles/5-injured-box-truck-explodes-174616632.html?fr=sycsrp_catchall">Box truck explodes on NYC street, injuring 8 people: FDNY Propane tank to blame after truck explodes in East Village ... Eight injured after truck explodes in New York City, fire ... Box Truck Explosion Reported In New York | Newsradio WTAM 1100 Manhattan box truck explosion injures four in New York ... - MSN News 12 | Westchester | At Least 8 Hurt Following Box Truck ... Manhattan box truck explosion caused by propane tank, police ...</a></li>

</ul>
</details>

**标签**: `#New York`, `#Manhattan`, `#explosion`, `#public safety`, `#breaking news`

---

<a id="item-world-news-6"></a>
### [联合国驻黎巴嫩维和部队启动分阶段撤离](https://www.aljazeera.com/news/2027/1/1/un-peacekeepers-begin-phased-withdrawal-from-lebanon-after-mandate-ends?traffic_source=rss) ⭐️ 6.0/10

据半岛电视台报道，联合国驻黎巴嫩临时部队（UNIFIL）维和人员已开始分阶段撤离黎巴嫩，此前该部队的授权任务已经结束。这结束了 UNIFIL 自 1978 年以来在以色列与黎巴嫩之间充当缓冲力量的角色。

rss · Al Jazeera · 1月1日 20:18

**「背景」** UNIFIL 依据联合国安理会 1978 年第 425 号和 426 号决议设立，任务包括确认以色列军队撤出黎巴嫩南部并恢复国际和平与安全。2026 年 12 月 18 日，安理会通过决议，规定 UNIFIL 维和人员将在 2027 年期间撤离黎巴嫩，结束近五十年的部署。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/United_Nations_Interim_Force_in_Lebanon">United Nations Interim Force in Lebanon - Wikipedia</a></li>
<li><a href="https://www.reuters.com/world/middle-east/un-security-council-backs-phased-unifil-exit-lebanon-2026-12-18/">UN Security Council backs phased UNIFIL exit from Lebanon</a></li>

</ul>
</details>

**标签**: `#UNIFIL`, `#Lebanon`, `#Israel`, `#peacekeeping`, `#Middle East`

---
{% endraw %}
