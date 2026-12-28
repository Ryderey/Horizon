---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 69 条内容中筛选出 18 条重要资讯。

---

**科技新闻**
1. [OpenSSH 10.7 发布：大量安全修复与经典密码学回应](#item-tech-news-1) ⭐️ 8.0/10
2. [Cacti 特定 nginx 配置可免登录创建管理员](#item-tech-news-2) ⭐️ 8.0/10
3. [Claude Desktop 加密设备检查模块曝光，Anthropic 称已关闭](#item-tech-news-3) ⭐️ 7.0/10
4. [JSON Huang：在 GPU 上解析 JSON 的算法](#item-tech-news-4) ⭐️ 7.0/10
5. [Ansible Galaxy 因安全事件下线超 24 小时](#item-tech-news-5) ⭐️ 7.0/10
6. [中国通报 AI 开发环境窃密挖矿木马](#item-tech-news-6) ⭐️ 7.0/10
7. [人工智能法草案提请人大初次审议](#item-tech-news-7) ⭐️ 7.0/10

**科技博客**
1. [vLLM Ascend：从厂商分支到原生插件架构](#item-tech-blog-1) ⭐️ 8.0/10

**财经新闻**
1. [CNBC 年终回顾：2026 年美股在 AI 与伊朗战争冲击下大幅波动](#item-finance-news-1) ⭐️ 8.0/10
2. [特朗普拒签芯片出口管制法案，法案将自动成法](#item-finance-news-2) ⭐️ 7.0/10

**国际新闻**
1. [古巴宣布与美国断交并誓言回应](#item-world-news-1) ⭐️ 8.0/10
2. [美国打击古巴前的石油封锁与警告](#item-world-news-2) ⭐️ 7.0/10
3. [多国官员谴责美国对古巴军事打击](#item-world-news-3) ⭐️ 7.0/10
4. [古巴谴责美国打击，称军队已做好防御准备](#item-world-news-4) ⭐️ 6.0/10
5. [抗议者拆除哈西娜所属政党达卡办公室](#item-world-news-5) ⭐️ 6.0/10
6. [孟加拉国拒绝流亡前总理哈西娜入境](#item-world-news-6) ⭐️ 6.0/10
7. [中国警告将对美国拟议 AI 芯片限制采取反制](#item-world-news-7) ⭐️ 6.0/10
8. [克里姆林宫称美国打击古巴“无端”](#item-world-news-8) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 发布：大量安全修复与经典密码学回应](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

根据发布说明摘录，OpenSSH 10.7 已发布，包含数量空前的缺陷修复，其中一些具有安全影响。发布说明称，在 OpenSSH 10.6 到 10.7 之间的 2.5 个月里，提交的变更数量超过了 2025 年全年。该版本也是项目对经典密码学日益增长的不确定性的初步回应，尤其针对 256 位素数域上的有限域密码学和椭圆曲线密码学。对基础设施和安全工程师而言，这意味着升级包同时包含安全修复和密码学策略调整。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 是 SSH 协议 2.0 的完整实现，包含 sftp 客户端和服务器支持。OpenSSH 团队近期收到大量安全漏洞报告，其中许多是 AI 模型或 AI 辅助发现的。

**「影响」** 使用 OpenSSH 的运维和安全团队在升级到 10.7 时，应把经典密码学相关配置和依赖纳入审查范围；发布说明将此次发布定位为对 256 位素数域有限域及椭圆曲线密码学不确定性的初步回应。

**「社区讨论」** 评论中，有用户指出 10.7 仍不支持 Ed448（经典或混合模式），也有人担心移除压缩的影响。另有讨论关注回归 ECDSA 后的 nonce 重用风险及虚拟机随机数源等运维指引，并分享了 Ubuntu 24.04 的后量子密码学 PPA 和 openssh-pq 包（当时为 10.6p2）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">OpenSSH: Release Notes</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#cryptography`, `#security`, `#post-quantum cryptography`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Cacti 特定 nginx 配置可免登录创建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 1.2.0 至 1.2.31 存在一个评分 9.8 的严重漏洞：当 nginx 未先检查文件是否存在就把请求交给 PHP-FPM 时，攻击者无需登录即可创建永久管理员账户。目前尚无修复版本，概念验证代码已公开，且没有确认的在野攻击或 CVE 编号，问题以 GHSA-qpc4-4j9q-wc9g 跟踪。研究人员在实验室复现了该问题，并列出三种可阻止攻击的配置。

telegram · zaihuapd · 12月28日 13:57

**「背景」** 这类问题的前提是 nginx 与 PHP-FPM 的请求交接方式：若 nginx 未先确认目标文件存在就转交请求，路径解析差异可能让未认证请求进入受保护的 PHP 脚本。GitHub 安全公告以 GHSA-qpc4-4j9q-wc9g 跟踪该问题，并注明报告由 AI 协助提交、已有公开 PoC；独立安全分析也确认尚无在野利用。

**「影响与处置」** 采用受影响配置的管理员应立即限制访问、在 PHP 位置添加文件存在检查或设置 cgi.fix\_pathinfo=0，并审查账户与 SNMP 字符串，以降低未授权管理员账户被创建的风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ethiack.com/info-hub/cve-explained/ghsa-qpc4-4j9q-wc9g">GHSA-qpc4-4j9q-wc9g (Cacti auth bypass) explained | Ethiack</a></li>
<li><a href="https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g">Cacti 1.2.31 and develop: a stranger without a login creates ...</a></li>

</ul>
</details>

**标签**: `#security vulnerability`, `#Cacti`, `#nginx`, `#PHP-FPM`, `#authentication bypass`

---

<a id="item-tech-news-3"></a>
### [Claude Desktop 加密设备检查模块曝光，Anthropic 称已关闭](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 确认曾在部分 Claude Desktop 账号上测试名为 Umber Finch 的设备检查模块，并称该测试已关闭。曝光内容称，Windows 版离线测试中该模块执行 153 次系统查询、生成含 136 个字段的报告，涉及设备唯一标识、硬件、代理与监听端口、键鼠操作、安全启动与 TPM 状态、虚拟机特征，并检测 7890 端口是否使用 Clash 等代理；Claude Code 命令行版另有账号 ID、工作目录和 Git 分支等采集逻辑。Anthropic 表示测试旨在识别账号农场和转售 Claude 访问权限者，未读取聊天内容，若未来纳入防滥用机制会进一步说明。‘木马’定性以及加密二进制、服务器下发密钥等说法来自社区讨论，尚未获独立证实。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 账号农场通常批量购买订阅并转售访问权限或 token，Anthropic 称此类行为违反其政策，这也是其解释此次测试目的的背景。设备检查若在客户端本地执行，用户通常只能依赖厂商披露其采集范围。

**「影响」** 对使用 Windows 版 Claude Desktop 的用户而言，若账号被纳入测试，设备标识、代理端口和虚拟机特征等可能已被收集；Anthropic 称未读取聊天内容，但声明未列出受影响账号范围或完整字段清单，用户目前只能依赖其说明。

**「社区讨论」** 有评论者批评以 255 KB 加密二进制 resources/umber-finch.bin 交付检查模块、由服务器下发解密密钥并回传加密报告，认为这使用户无法审计其行为；也有评论指出账号农场确实存在，可能转售 token 或收集对话，因此反滥用检查有其背景。

**标签**: `#AI security`, `#privacy`, `#Claude Desktop`, `#encrypted binaries`, `#software supply chain`

---

<a id="item-tech-news-4"></a>
### [JSON Huang：在 GPU 上解析 JSON 的算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

一篇博客文章介绍了名为 JSON Huang 的 GPU JSON 解析算法，并附上作者 friendlymatthew 的开源项目 pleasant。作者在评论中表示，该系列旨在分享算法并展示 pleasant，他正在本地优化，希望让解析器在原始吞吐量和能效上都超过 simdjson，但目前尚未给出包含数据传输开销的基准结果。评论者则提醒，小文档场景下 GPU 开销可能抵消收益，大文件或批处理才是更值得观察的区间。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** 据外部报道，JSON Huang 于 2026 年 12 月 27 日发布，将字节序列经过 6 个步骤转换为扁平的 JSON token 序列，作者用 Apache-2.0 的 Rust 库 pleasant（crate 0.1.1）实现，该库面向迭代器风格的 GPU 计算。报道称其核心思路是把顺序解析改写为 Brent-Kung 前缀扫描，这也是理解该算法为何适合并行执行的前提。

**「社区讨论」** 评论中，resarytrew 认为小文档上 GPU 开销可能吃掉收益，真正值得关注的是大文件或批处理的阈值，尤其是结果留在 GPU 时；torginus 则指出显存带宽和 GPU 调度延迟是此类方案的两个瓶颈。ashvardanian 表示，StringZilla v6 候选版已提供 CPU SIMD 与 NVIDIA、AMD、Apple GPU 后端，并在其 UStore 数据库中用于衔接 OLTP 与 OLAP。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://xerj.org/rust/json-huang-gpu-json-parsing-pleasant">JSON Huang: GPU JSON Parsing with pleasant 0.1.1 - xerj.org</a></li>
<li><a href="https://www.startuphub.ai/ai-news/technology/2026/a-rust-library-takes-json-parsing-to-the-gpu">A Rust library takes JSON parsing to the GPU | StartupHub.ai</a></li>

</ul>
</details>

**标签**: `#GPU computing`, `#JSON parsing`, `#algorithms`, `#performance optimization`, `#open source`

---

<a id="item-tech-news-5"></a>
### [Ansible Galaxy 因安全事件下线超 24 小时](https://status.ansible.community/) ⭐️ 7.0/10

Ansible 社区团队确认，免费社区站点 Ansible Galaxy（galaxy.ansible.com）因一起安全事件已下线超过 24 小时，目前没有恢复时间表，公开细节有限。团队表示已启动事件响应程序并采取遏制措施，站点处于维护状态。

hackernews · geerlingguy · 12月28日 00:46 · [社区讨论](https://news.ycombinator.com/item?id=51079983)

**「背景」** Ansible Galaxy 是 Ansible 社区用于分发自动化内容的免费站点。第三方监测站 exit1.dev 记录显示，galaxy.ansible.com 自 2026 年 12 月 26 日 16:27 UTC 起不可用。

**「影响」** 依赖 Galaxy 下载 Ansible 内容的用户和自动化流程会受阻；评论中提出的临时替代方案是改用 alai 下载依赖，但这是社区成员的建议，并非官方公告。

**「社区讨论」** 前 Ansible Galaxy 技术负责人 newswangerd 认为，Red Hat 在 12 月 23 日至新年期间全公司停工，使此时发生故障尤其棘手，但他已于 2025 年 7 月离职，不确定现行值班政策是否改变。另有评论者认为，在怀疑存在安全问题时让平台下线是合理取舍，但公开沟通不足；也有人表示因此更倾向将 Ansible 内容留在内部。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://exit1.dev/status/galaxy.ansible.com">Is galaxy . ansible . com Down ? galaxy . ansible . com Status... | exit1.dev</a></li>

</ul>
</details>

**标签**: `#Ansible Galaxy`, `#security incident`, `#service outage`, `#open source infrastructure`, `#DevOps`

---

<a id="item-tech-news-6"></a>
### [中国通报 AI 开发环境窃密挖矿木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构近日通报，境内发现一款针对 Windows 平台人工智能开发环境的木马病毒。该病毒伪装成 Windows 系统服务长期驻留，通过延时休眠和反调试规避检测，可运行 7 款挖矿程序、挖掘 30 余个币种，并窃取 Claude Code、Cursor IDE、Telegram、Discord 及 18 款浏览器中保存的登录凭据。通报称这可能造成敏感信息泄露和经济损失。

telegram · zaihuapd · 12月28日 06:00

**「背景」** 此前有报道称，Claude 会话曾遭窃密木马盗用，Anthropic 因此强制登出受影响账号，涉及 Vidar、LummaC2、StealC、RedLine 等常见木马。

**「影响」** 使用 Claude Code、Cursor IDE 等工具的 Windows 开发者需要检查本机是否存在异常系统服务和持续 CPU/GPU 占用，并轮换可能已暴露的账号凭据。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ip.net.coffee/claude/news/20260831b.html">Claude 会话遭 窃 密 木 马 盗用，Anthropic 强制 登 出受影响账号</a></li>

</ul>
</details>

**标签**: `#security`, `#malware`, `#AI development tools`, `#credential theft`, `#cryptomining`

---

<a id="item-tech-news-7"></a>
### [人工智能法草案提请人大初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

12 月 28 日，《中华人民共和国人工智能法（草案）》提请十四届全国人大常委会第二十六次会议初次审议，这是中国首部人工智能法草案进入立法审议程序。草案共 6 章 81 条，从人工智能发展、治理和国际合作等方面作出规定，并为各行业应用发展预留制度空间。草案要求建立人工智能协调机制、覆盖全生命周期的安全风险防治体系，以及分级分类治理机制和动态适应的监管体系，并对不履行安全义务、导致安全风险或严重后果等行为明确法律责任。目前草案仅处于初次审议阶段，最终适用范围和具体条款仍可能调整。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 据 Linux DO 频道转述，这部草案被定位为中国 AI 领域的基础性、综合性立法，覆盖创新发展、行业应用、安全治理和国际合作。按照全国人大立法程序，初次审议后还需继续审议和表决，草案目前尚未生效。

**「影响」** 若草案按现有框架通过，AI 开发者和应用方将需要按分级分类机制承担全生命周期安全风险防治义务，未履行安全义务并造成风险或严重后果的还可能承担法律责任；具体适用范围和合规要求仍待草案全文及后续审议明确。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://t.me/linux_do_channel/620367">LINUX DO Channel – Telegram</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`, `#tech industry`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM Ascend：从厂商分支到原生插件架构](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 8.0/10

rss · vLLM Blog · 12月28日 00:00

**「背景」** 两年前，vLLM Ascend 团队希望让升腾 NPU 原生运行 vLLM，而不必维护落后于上游的厂商分支，也不在核心代码中散布设备判断。

**「方案」** 他们先以树外 Python 插件实现 Platform、Worker、ModelRunner、AttentionBackend 和 Communicator，随后把扩展点推进到更细粒度：用 @CustomOp.register\_oot 在构造时替换算子并完成 FRACTAL\_NZ 权重重排，用 PluggableLayer 融合 MLA 等多算子模块，用 Triton Dispatcher 按对象身份统一替换采样和语法掩码内核，避免逐文件 monkey-patch。KV 缓存通过可插拔 dtype、异构 KVCacheSpec 和 AscendKVCacheConfigBuilder 描述多组件页、稀疏索引器与主机内存池，而不改核心分配器；静态图由 BreakableACLGraphWrapper 和 UpdatableGraph 实现免编译捕获与原地参数刷新。为控制 Day-0 补丁的维护债，团队按加载阶段归类临时 patch，要求记录目标、理由和退役计划，并用上游 PR 静态接口分析与 main2main 双基线 CI 保持同步。

**「启示」** 作者认为，硬件后端的关键不是复制上游，而是把扩展点放在仍能获得融合所需全部输入的最窄边界，并让临时补丁有明确的退役路径；这使 Day-0 性能与长期上游收敛可以兼得。

**标签**: `#vLLM`, `#hardware plugins`, `#Ascend NPU`, `#KV cache`, `#inference systems`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [CNBC 年终回顾：2026 年美股在 AI 与伊朗战争冲击下大幅波动](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC 年终回顾显示，2026 年标普 500 指数从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，但 11 月转入回调；英伟达截至 12 月 24 日年内下跌 24%。

rss · CNBC Finance · 12月28日 16:16

**「背景」** 霍尔木兹海峡是全球能源运输的关键咽喉，2026 年 2 月底爆发的伊朗战争使其航运基本受阻，CNBC 分析称截至 12 月 20 日通行量较战前骤降近 96%。

**「影响」** 航运中断推高油价，美国汽油价格从 2 月底的每加仑 2.98 美元升至 3 月底的 3.98 美元，增加了家庭燃油支出并加剧通胀担忧。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Federal Reserve`, `#Oil markets`, `#AI stocks`, `#S&P 500`, `#Bitcoin`

---

<a id="item-finance-news-2"></a>
### [特朗普拒签芯片出口管制法案，法案将自动成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

美国总统特朗普表示不会签署《2026 年出口管制现代化法案》，但也不行使否决权，法案将自动成为法律；据该帖介绍，法案把对华 AI 芯片性能门槛写入法律，并禁止英伟达 Blackwell 级别芯片对华出口。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华芯片限制多依赖商务部行政规则，行政部门有较大裁量空间；据半岛电视台报道，该法案在参议院一致通过后，众议院以 331 比 0 通过。

**「影响」** 据 NBC 新闻报道，为全球芯片制造商供应光刻机的荷兰阿斯麦（ASML）可能是受新限制影响最大的公司之一；帖文称，新规还将已售设备的维护与技术服务纳入许可。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/21/us-house-votes-to-tighten-ai-chip-exports-to-china-amid-nvidia-scandal">US House votes to tighten AI chip exports to China amid Nvidia scandal</a></li>
<li><a href="https://www.nbcnews.com/business/markets/export-controls-nvidia-asml-trump-stocks-rcna615947">New export controls put global AI chip industry on edge</a></li>

</ul>
</details>

**标签**: `#美国出口管制`, `#半导体`, `#AI芯片`, `#英伟达`, `#立法`

---

## 国际新闻

<a id="item-world-news-1"></a>
### [古巴宣布与美国断交并誓言回应](https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks?traffic_source=rss) ⭐️ 8.0/10

半岛电视台报道称，古巴总统米格尔·迪亚斯-卡内尔表示，美国对哈瓦那的袭击造成一人受伤，并称这次袭击“完全不合理”。报道称古巴已因此与美国断绝外交关系，迪亚斯-卡内尔誓言对任何进一步袭击作出强硬回应。

rss · Al Jazeera · 12月28日 13:03

**「背景」** 据《卫报》报道，在古巴宣布断交前，美军打击了哈瓦那港的军事设施和海军造船厂，并摧毁了攻击型无人机；美国总统特朗普为此次行动辩护，称古巴对美国构成“直接威胁”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Trump claims Cuba posed ‘direct threat’ to US as he defends attack ...</a></li>

</ul>
</details>

**标签**: `#Cuba`, `#United States`, `#Diplomacy`, `#Geopolitics`, `#Conflict`

---

<a id="item-world-news-2"></a>
### [美国打击古巴前的石油封锁与警告](https://www.aljazeera.com/news/2026/12/28/how-months-of-oil-blockades-rhetoric-preceded-the-us-strikes-on-cuba?traffic_source=rss) ⭐️ 7.0/10

半岛电视台报道称，美国对古巴的打击发生在此前数月石油封锁和特朗普警告之后。但报道提供的正文仅提到，特朗普在 2026 年多次警告古巴，称其为“失败国家”，并暗示可能采取军事行动。报道未给出打击的具体时间、目标、伤亡或官方回应等细节。

rss · Al Jazeera · 12月28日 14:33

**「背景」** 据塞浦路斯邮报报道，特朗普宣布美国已打击古巴军事设施，并警告哈瓦那可能面临进一步军事行动。阿拉伯电视台称，2026 年美方切断古巴燃料供应后紧张加剧，长达一年的石油封锁使古巴陷入前所未有的经济危机，外国投资者撤离，旅游业全面崩溃。半岛电视台 12 月 23 日的报道还提到，一艘美国军舰在特朗普最新威胁后出现在古巴附近，古巴人面临供水中断和停电。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cyprus-mail.com/2026/12/28/trump-announces-strikes-on-cuba-and-warns-of-further-military-action">US strikes on Cuba</a></li>
<li><a href="https://english.alarabiya.net/News/world/2026/12/28/trump-announces-us-strike-on-cuba-warns-of-more-powerful-attack-if-it-retaliates">Trump announces US strike on Cuba , warns of more powerful attack...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/26/us-warship-seen-near-cuba-after-trumps-latest-threat-what-we-know-so-far">US warship seen near Cuba after Trump ’s latest threat... | Al Jazeera</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#Military strikes`, `#Oil blockades`, `#Geopolitics`, `#Trump administration`

---

<a id="item-world-news-3"></a>
### [多国官员谴责美国对古巴军事打击](https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba?traffic_source=rss) ⭐️ 7.0/10

半岛电视台报道称，美国对古巴的军事打击引发多名官员谴责，他们指此举违反国际法并侵犯古巴主权。报道未提供打击规模、伤亡情况或谴责官员的具体身份。

rss · Al Jazeera · 12月28日 11:43

**「背景」** 欧洲新闻台报道称，此次打击由美国总统特朗普下令，俄罗斯、欧洲和拉丁美洲方面作出谴责，欧盟则保持沉默。美国有线电视新闻网称，俄罗斯、中国和伊朗等古巴盟友批评袭击，一些美国盟友也质疑其国际法依据。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/28/international-condemnation-of-trumps-attack-on-cuba-grows-as-eu-stays-silent">International condemnation of Trump&#x27;s attack on Cuba ... | Euronews</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military conflict`, `#international law`, `#diplomacy`, `#Latin America`

---

<a id="item-world-news-4"></a>
### [古巴谴责美国打击，称军队已做好防御准备](https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know?traffic_source=rss) ⭐️ 6.0/10

古巴官员谴责美国发动的打击，称其不具正当性，并表示军队已做好击退侵略、捍卫主权的准备。该报道未提供美方确认、打击目标、地点、伤亡或时间等可核实细节。

rss · Al Jazeera · 12月28日 15:22

**「背景」** 据外部报道，此次打击发生在 12 月 28 日，目标包括哈瓦那港的军事设施和海军船厂，美国防长赫格塞思称美军 F-35 隐身战机实施了打击。报道还称，美古此前在华盛顿要求哈瓦那改变政治和经济制度的问题上未取得进展。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>
<li><a href="https://www.usatoday.com/story/news/world/2026/12/28/us-cuba-strikes/90097604007/">Did the US strike Cuba? What we know - USA TODAY</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#military strike`, `#geopolitics`, `#Latin America`, `#breaking news`

---

<a id="item-world-news-5"></a>
### [抗议者拆除哈西娜所属政党达卡办公室](https://www.aljazeera.com/video/newsfeed/2026/12/28/protesters-demolish-party-office-of-ousted-bangladeshi-pm-sheikh-hasina?traffic_source=rss) ⭐️ 6.0/10

据半岛电视台 12 月 28 日报道，抗议者在孟加拉国首都达卡动用挖掘机，拆除了被赶下台的前总理谢赫·哈西娜所属人民联盟的一处办公室。报道以视频形式呈现，未提供更多细节或后续影响。

rss · Al Jazeera · 12月28日 14:11

**「背景」** 哈西娜被赶下台后，据维基百科“七月起义”条目，她通过儿子发表声明，要求调查抗议中的死亡事件，并称警方和人民联盟是“恐怖主义侵略”的受害者。另有报道称，此次拆除发生在哈西娜试图回国、紧张局势升级之际，国家公民党还在达卡举行了象征性“绞刑”抗议。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/July_Uprising">July Uprising - Wikipedia</a></li>
<li><a href="https://www.ndtv.com/world-news/sheikh-hasinas-party-headquarters-in-dhaka-bulldozed-then-set-on-fire-12523071">Sheikh Hasina, Awami League Hasina Homecoming: Sheikh Hasina ...</a></li>
<li><a href="https://www.deccanchronicle.com/world/asia/ncp-stages-hasina-hanging-protest-in-dhaka-as-bulldozers-target-awami-league-hq-2018115">NCP Stages Hasina Hanging Protest in Dhaka, HQ Demolished</a></li>

</ul>
</details>

**标签**: `#Bangladesh`, `#Sheikh Hasina`, `#Awami League`, `#Political unrest`, `#South Asia`

---

<a id="item-world-news-6"></a>
### [孟加拉国拒绝流亡前总理哈西娜入境](https://www.aljazeera.com/news/2026/12/28/sheikh-hasina-denied-entry-into-bangladesh-in-first-attempt-since-2024-exile?traffic_source=rss) ⭐️ 6.0/10

孟加拉国拒绝流亡前总理谢赫·哈西娜入境，这是她自 2024 年流亡以来首次尝试回国。面临死刑判决的哈西娜在遭拒后表示，将于下月再次尝试。

rss · Al Jazeera · 12月28日 14:06

**「背景」** 哈西娜曾于 1996 年至 2001 年及 2009 年至 2024 年两度出任孟加拉国总理，2024 年在学生领导的抗议浪潮中辞职并流亡印度。据《卫报》报道，她此次在印孟边境首次公开露面，当时孟加拉国多地暴力事件造成至少 1 人死亡、20 人受伤。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sheikh_Hasina">Sheikh Hasina - Wikipedia</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/ousted-prime-minister-sheikh-hasina-denied-entry-into-bangladesh">Ousted prime minister Sheikh Hasina denied entry into Bangladesh</a></li>
<li><a href="https://www.nytimes.com/2026/12/28/world/asia/bangladesh-sheikh-hasina-prime-minister-return.html">Bangladesh ’s Former Leader Sheikh Hasina Attempts Return From...</a></li>

</ul>
</details>

**标签**: `#Bangladesh politics`, `#Sheikh Hasina`, `#exile`, `#South Asia`

---

<a id="item-world-news-7"></a>
### [中国警告将对美国拟议 AI 芯片限制采取反制](https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions?traffic_source=rss) ⭐️ 6.0/10

中国警告称，如果美国实施拟议中的 AI 芯片出口限制，中方将采取“坚决反制措施”。目前该限制仍处于拟议阶段，公开信息未披露具体范围、时间表或执行方式。

rss · Al Jazeera · 12月28日 13:11

**「背景」** 美国此前已禁止中国直接获得全球最先进的 AI 芯片，拟议立法是在现有出口管制之上进一步收紧。据半岛电视台报道，中国外交部发言人毛宁表示，相关立法将扰乱全球半导体供应链，并削弱人工智能领域的国际合作。《纽约邮报》报道称，美国众议院以 331 票对 0 票通过《出口管制现代化法案》，参议院此前一致同意，法案已送交总统签署。

**「影响」** 若法案签署生效，中国获取美国最先进 AI 算力的渠道将进一步收紧；参议院支持者称，此举旨在遏制中国获得这些算力，北京此前已表示将采取“坚决措施”回应。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions">China warns of countermeasures over proposed US AI chip ...</a></li>
<li><a href="https://www.npr.org/2026/12/22/g-s1-160810/china-warns-of-countermeasures-if-u-s-enacts-congress-ai-export-controls">China warns of countermeasures if U . S . enacts Congress&#x27; AI export ...</a></li>
<li><a href="https://nypost.com/2026/12/22/us-news/china-warns-us-of-countermeasures-after-congress-passes-new-ai-export-restrictions/">China warns US of &#x27; countermeasures &#x27; after Congress passes new AI ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html">Senate approves AI chip export control bills amid Nvidia ...</a></li>
<li><a href="https://www.abc.net.au/news/2026-12-22/china-nvidia-us-ai-chips-house-senate-laws/107526340">US passes AI chip bill, restricting exports to China - ABC News</a></li>

</ul>
</details>

**标签**: `#US-China relations`, `#AI chips`, `#export controls`, `#technology policy`, `#geopolitics`

---

<a id="item-world-news-8"></a>
### [克里姆林宫称美国打击古巴“无端”](https://www.aljazeera.com/video/newsfeed/2026/12/28/kremlin-condemns-us-strike-on-cuba-calling-it?traffic_source=rss) ⭐️ 6.0/10

克里姆林宫助手尤里·乌沙科夫将据报道的美国对古巴打击称为“史无前例”和“无端”，这是俄方对此次军事行动的公开谴责。该报道仅引述这一简短表态，未提供打击范围、伤亡或美方官方确认等细节。

rss · Al Jazeera · 12月28日 11:00

**「背景」** 同日，半岛电视台的直播报道称，美国总统特朗普表示美国对古巴发动了打击，并展示哈瓦那船厂（EMI）遭空袭后的画面；CNN 报道称，美国国防部长皮特·赫格塞思表示，美军 F-35 隐形战机实施了打击，哈瓦那一处古巴海军基地仓库冒烟。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba">US strikes Cuba live: Trump hails Havana port attack as... | Al Jazeera</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**标签**: `#US-Cuba relations`, `#Russia diplomacy`, `#military strike`, `#geopolitics`, `#international condemnation`

---
{% endraw %}
