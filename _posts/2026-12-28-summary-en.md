---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 71 items, 25 important content pieces were selected

---

**Technology News**
1. [OpenSSH 10.7 ships security fixes and initial cryptography response](#item-tech-news-1) ⭐️ 8.0/10
2. [China's First AI Law Draft Submitted for Initial Review](#item-tech-news-2) ⭐️ 8.0/10
3. [Critical Cacti flaw allows unauthenticated admin creation under nginx](#item-tech-news-3) ⭐️ 8.0/10
4. [agent-wechat: Rust WeChat client for CLI, API, and AI agents](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU Trends on GitHub for LLM-Ready Document Conversion](#item-tech-news-5) ⭐️ 7.0/10
6. [Anthropic Shuts Down Hidden Claude Desktop Device Check](#item-tech-news-6) ⭐️ 7.0/10
7. [M4 Max Linux benchmark claims up to 2.8× macOS battery life](#item-tech-news-7) ⭐️ 7.0/10
8. [Ansible Galaxy outage passes 24 hours with no recovery ETA](#item-tech-news-8) ⭐️ 7.0/10
9. [Japan Exempts No-Seat Autonomous Vehicles From Steering Wheels and Pedals](#item-tech-news-9) ⭐️ 7.0/10
10. [China Warns of Windows Trojan Targeting AI Developer Credentials](#item-tech-news-10) ⭐️ 7.0/10
11. [Unitree open-sources Dex5-S pen-spinning and vision teleoperation skills](#item-tech-news-11) ⭐️ 7.0/10

**Technology Blog**
1. [Serving MAGI-2: MoE Diffusion at Day Zero](#item-tech-blog-1) ⭐️ 8.0/10
2. [vLLM Ascend: From Vendor Forks to Native Plugins](#item-tech-blog-2) ⭐️ 8.0/10

**Financial News**
1. [CNBC's 2026 market review: AI rally, oil shock and Fed rate hikes](#item-finance-news-1) ⭐️ 8.0/10

**World News**
1. [US Strikes on Cuba Follow Months of Oil Blockade and Warnings](#item-world-news-1) ⭐️ 9.0/10
2. [Cuba Cuts Diplomatic Ties With US After Havana Attack](#item-world-news-2) ⭐️ 8.0/10
3. [Airlines halt Cuba flights after US strikes and FAA restrictions](#item-world-news-3) ⭐️ 7.0/10
4. [Cuban officials denounce reported US strike and assert readiness](#item-world-news-4) ⭐️ 7.0/10
5. [Cubans in Miami Celebrate US Strikes on Cuba](#item-world-news-5) ⭐️ 7.0/10
6. [Displaced Darfur mothers sell children’s malnutrition paste for basic needs](#item-world-news-6) ⭐️ 6.0/10
7. [US lawmakers accuse Trump of bypassing Congress on Cuba strike](#item-world-news-7) ⭐️ 6.0/10
8. [Six injured in shooting at California Sikh temple](#item-world-news-8) ⭐️ 6.0/10
9. [Protesters demolish Awami League office in Dhaka with excavator](#item-world-news-9) ⭐️ 6.0/10
10. [Bangladesh Denies Sheikh Hasina Entry on First Return Attempt Since 2024 Exile](#item-world-news-10) ⭐️ 6.0/10
11. [China Warns of Countermeasures Over Proposed US AI Chip Restrictions](#item-world-news-11) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 ships security fixes and initial cryptography response](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 is available with what the project calls an unprecedented number of bug fixes, including some with security impact. The release notes say more changes were committed in the 2.5 months since 10.6 than in all of 2025, and that 10.7 is the project's initial response to growing uncertainty around classical cryptography, especially finite-field and 256-bit-prime elliptic-curve cryptography.

hackernews · hellcow · Dec 28, 13:41 · [Discussion](https://news.ycombinator.com/item?id=51087429)

**「Background」** OpenSSH is the SSH client and server suite used across virtually every Linux and BSD system, and 10.7 arrives after a period in which the project received a large number of security bug reports.

**「Community discussion」** Commenters focused on practical cryptography and deployment: one asked whether returning to ECDSA reintroduces nonce-reuse risk and what RNG guidance operators should follow, while another noted that Ed448 remains unsupported in classic and hybrid modes. A separate commenter argued that more frequent upstream releases may not reach users faster because Debian stable still carries older OpenSSH CVEs marked not urgent, and another said removing compression will be painful.

<details><summary>References</summary>
<ul>
<li><a href="https://fosswire.org/news/openssh-107-ships-security-fixes-as-ai-assisted-bug-reports">OpenSSH 10.7 ships security fixes as AI-assisted bug reports ...</a></li>

</ul>
</details>

**Tags**: `#OpenSSH`, `#security`, `#cryptography`, `#open source`, `#release notes`

---

<a id="item-tech-news-2"></a>
### [China's First AI Law Draft Submitted for Initial Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

China's first AI law draft, the Artificial Intelligence Law of the People's Republic of China \(Draft\), was submitted on December 28 for initial review by the 26th session of the 14th NPC Standing Committee. The draft contains 6 chapters and 81 articles covering AI development, governance, and international cooperation, while leaving institutional room for sector-specific applications. It calls for an AI coordination mechanism, a full-lifecycle safety-risk prevention system, tiered and classified governance, and a dynamically adaptive regulatory system, and it sets legal liability for failures to meet safety obligations that cause risks or serious consequences.

telegram · zaihuapd · Dec 28, 08:18

**「Background」** The text is only at the initial-review stage and has not been adopted, and its detailed provisions and implementing rules have not been publicly released, so the obligations it describes remain proposals rather than enforceable requirements.

**「Impact」** If adopted, the draft would require AI developers and providers to operate under tiered classification and lifecycle risk controls, with legal liability for safety failures; until the final text and implementing rules are published, companies cannot treat specific compliance requirements as settled.

**Tags**: `#人工智能立法`, `#中国政策`, `#AI治理`, `#风险监管`, `#合规`

---

<a id="item-tech-news-3"></a>
### [Critical Cacti flaw allows unauthenticated admin creation under nginx](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti versions 1.2.0 through 1.2.31 are affected by a CVSS 9.8 authentication bypass that lets an unauthenticated attacker create a permanent administrator account when nginx forwards requests to PHP-FPM without first checking that the requested file exists. No fixed release is available, and public proof-of-concept code has been published, although no in-the-wild exploitation has been confirmed. The issue is tracked as GHSA-qpc4-4j9q-wc9g and has no CVE identifier.

telegram · zaihuapd · Dec 28, 13:57

**「Background」** The bypass depends on the nginx-to-PHP-FPM handoff: when nginx passes a request to PHP-FPM without verifying that the target file exists, PHP-FPM can process a path that reaches Cacti's PHP code. Security write-ups describe this configuration condition as the prerequisite for the unauthenticated administrator-account creation.

**「Impact」** Affected operators need to restrict access, add a file-existence check to the PHP location or set cgi.fix\_pathinfo=0, and audit administrator accounts and SNMP strings, because no fixed release is available.

<details><summary>References</summary>
<ul>
<li><a href="https://ethiack.com/info-hub/cve-explained/ghsa-qpc4-4j9q-wc9g">GHSA-qpc4-4j9q-wc9g (Cacti auth bypass) explained | Ethiack</a></li>
<li><a href="https://threatseye.io/blog/cacti-auth-bypass-on-misconfigured-nginx-lets-anyone-create-an-admin-account-wit">Critical Cacti Flaw Enables Unauthenticated Admin Creation</a></li>
<li><a href="https://phoenix.security/cacti-authentication-bypass-ghsa-qpc4-4j9q-wc9g/">Cacti Authentication Bypass (GHSA-qpc4-4j9q-wc9g ...</a></li>

</ul>
</details>

**Tags**: `#安全漏洞`, `#Cacti`, `#nginx`, `#PHP-FPM`, `#网络监控`

---

<a id="item-tech-news-4"></a>
### [agent-wechat: Rust WeChat client for CLI, API, and AI agents](https://github.com/thisnick/agent-wechat) ⭐️ 7.0/10

thisnick/agent-wechat, an open-source Rust alternative WeChat client, is trending on GitHub with 3,302 total stars and 873 added today. The repository advertises desktop, command-line, API, and AI-agent \(OpenClaw\) access to WeChat. The supplied listing provides no release version, compatibility details, or independent performance evidence.

github · thisnick · Dec 28, 17:30

**「Background」** The project's documentation describes running a WeChat account on a server without the WeChat app, reading chats and sending messages or files from the command line, or building integrations on an HTTP API. Its repository also lists modules for Linux profile I/O, call sessions, media and sticker utilities, and embedding the wx serve backend inside a Rust binary.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/thisnick/agent-wechat">GitHub - thisnick / agent - wechat : Open source WeChat client ...</a></li>
<li><a href="https://thisnick.github.io/agent-wechat/">agent - wechat | agent - wechat</a></li>

</ul>
</details>

**Tags**: `#open-source`, `#WeChat`, `#AI agents`, `#Rust`, `#API`

---

<a id="item-tech-news-5"></a>
### [MinerU Trends on GitHub for LLM-Ready Document Conversion](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU, a Python repository from opendatalab, appeared on GitHub's daily trending list with 88,049 total stars and 1,076 stars added that day. The project converts complex documents such as PDFs and Office files into LLM-ready Markdown or JSON for agentic workflows.

github · opendatalab · Dec 28, 17:30

**「Background」** Document parsing is a common preprocessing step for retrieval-augmented generation and agent workflows: PDFs and Office files often contain layouts, tables, and formatting that must be converted into structured text before an LLM can use them.

**Tags**: `#document parsing`, `#LLM workflows`, `#open source`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-6"></a>
### [Anthropic Shuts Down Hidden Claude Desktop Device Check](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic has acknowledged and shut down “Umber Finch,” a device-check module in Claude Desktop that an offline Windows test showed performing 153 system queries and producing a 136-field report covering hardware identifiers, proxy and listening ports, keyboard/mouse activity, Secure Boot and TPM status, VM indicators, and detection of port 7890 for Clash-like proxy kernels. Anthropic said the check ran for some Claude Desktop accounts to identify account farms and resellers, did not read chat content, and would be described further if adopted into anti-abuse systems. A separate Claude Code collection path reportedly includes account ID, working directory, and Git branch; the supplied evidence does not establish the “trojan” characterization in the item title.

hackernews · stefan\_ · Dec 28, 02:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Background」** Claude Desktop is Anthropic’s desktop client for its Claude models. Cybernews reports that a developer who reverse-engineered the app found an encrypted 256 KB binary called “Umber Finch” that waited for a command, scanned the computer, and sent a report back to Anthropic.

**「Impact」** Users and developers who want to audit the client cannot verify the module’s behavior from the local install alone, because the binary is encrypted and its activation and reporting are server-gated; they must rely on Anthropic’s account of what the check collected. Anthropic’s shutdown limits current exposure but does not by itself establish what data was sent during the test.

**「Community Discussion」** Commenters focused less on whether the reported data was malicious than on the design: one said the encrypted binary and server-delivered key made network inspection ineffective, while another argued that any coding agent with shell access and a third-party inference provider is effectively a remote-access tool. Others said the episode had damaged their trust in Anthropic.

<details><summary>References</summary>
<ul>
<li><a href="https://cybernews.com/security/anthropic-claude-desktop-umber-finch-tracking/">Claude Desktop device-scanning module sparks spyware claims ...</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#privacy`, `#Claude Desktop`, `#software transparency`, `#Hacker News discussion`

---

<a id="item-tech-news-7"></a>
### [M4 Max Linux benchmark claims up to 2.8× macOS battery life](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

A benchmark report claims Linux on an M4 Max MacBook can deliver up to 2.8× the battery life of macOS, with idle power of 2.56W versus 4.78W and estimated idle runtimes of 39h versus 21h. The report attributes the lower idle draw to zero GPU wakeups for a static desktop and background work running on efficiency cores. Those figures come with caveats: tests used low brightness and 12-second samples, so the result is a single-source claim rather than independently verified performance.

hackernews · cwaffles · Dec 28, 00:56 · [Discussion](https://news.ycombinator.com/item?id=51080048)

**「Background」** Linux on Apple Silicon depends on separate kernel and driver support, and a recent external write-up describes high power consumption and degraded battery life as the earlier trade-off compared with macOS.

**「Impact」** If the idle figures hold under normal use, Linux-on-Apple-Silicon users could see substantially longer unplugged runtime, but the low-brightness, 12-second methodology means developers should reproduce the test under their own workloads before relying on the 2.8× figure.

**「Community discussion」** Commenters treated the result as promising but conditional: one argued that if the numbers hold, Linux on a MacBook would be the strongest developer-laptop option, while another raised Apple's Rosetta-only hardware TSO restriction as a separate reason Linux could unlock capabilities. The author's comment supplied the 2.56W versus 4.78W idle figures and repeated the low-brightness, 12-second caveat.

<details><summary>References</summary>
<ul>
<li><a href="https://techtreesolution.com/en/blog/m4-max-linux-battery-efficiency-breakthrough">M4 Max on Linux: How Apple Silicon Achieves 2.8x Battery Life</a></li>

</ul>
</details>

**Tags**: `#Linux on Apple Silicon`, `#power management`, `#battery life`, `#M4 Max`, `#benchmarking`

---

<a id="item-tech-news-8"></a>
### [Ansible Galaxy outage passes 24 hours with no recovery ETA](https://status.ansible.community/) ⭐️ 7.0/10

Ansible Galaxy, the free community site for Ansible automation content, has been down for more than 24 hours amid a security incident, with no estimated recovery time. The Ansible Community Team says it is investigating, has activated incident response procedures, and is taking containment measures. The site is currently down for maintenance.

hackernews · geerlingguy · Dec 28, 00:46 · [Discussion](https://news.ycombinator.com/item?id=51079983)

**「Background」** The community-maintained Ansible status page, which states it is not an official Red Hat status page, opened an incident at 16:30 UTC on 26 December 2026 after recording an HTTP 503 from galaxy.ansible.com. A later update marked 28 December 2026 at 14:20 UTC said community leadership took Galaxy offline as a containment measure.

**「Impact」** Organizations whose automation pipelines fetch Ansible collections from Galaxy lose that distribution path until service returns, and the absence of an ETA prevents scheduling a return to normal.

**「Community discussion」** A former Ansible Galaxy tech lead said the outage was unusual because the team previously had holiday on-call coverage, while noting he left Red Hat in July 2025 and does not know whether the policy changed. Another commenter argued that taking a widely used automation distribution platform offline is preferable if compromise is suspected, though better communication would help; a separate comment claimed Galaxy was compromised on 7 December and urged checking collections downloaded afterward.

<details><summary>References</summary>
<ul>
<li><a href="https://status.ansible.community/">Ansible Community Status</a></li>
<li><a href="https://www.kbytechnologies.com/news-security/ansible-galaxy-down-since-26-december-2026-no-eta-git-install-workaround">Ansible Galaxy Down Since 26 December: No ETA, What to Do</a></li>
<li><a href="https://brandefense.io/security-news/ansible-community-galaxy-outage/">Ansible Community Galaxy Outage: Response - Brandefense</a></li>

</ul>
</details>

**Tags**: `#Ansible`, `#security incident`, `#outage`, `#open source`, `#DevOps`

---

<a id="item-tech-news-9"></a>
### [Japan Exempts No-Seat Autonomous Vehicles From Steering Wheels and Pedals](https://claypier.com/mlit-driverless-vehicle-safety-standards) ⭐️ 7.0/10

Japan's Ministry of Land, Infrastructure, Transport and Tourism revised its vehicle safety standards on December 25, effective December 27, to exempt autonomous vehicles without a driver's seat from requirements for steering wheels, pedals and rearview mirrors. The exemption applies only when manual driving is limited to 6 km/h or less. Relief from crash occupant-protection standards is limited to driverless trucks; passenger cars and buses must still comply. The revision also adopts UN Level 3 and Level 4 autonomous-driving standards, requiring safety no lower than a capable and careful human driver, with compliance from January 30, 2027 for new models and September 1, 2028 for models continuing production.

telegram · zaihuapd · Dec 28, 02:34

**「Background」** Japan's road-vehicle safety standards are structured around conventional driver controls, so a vehicle without a driver's seat requires explicit exemptions from equipment rules. The December 25 revision supplies that route and adds UN Level 3/4 system requirements covering vehicle safety, manufacturer management and post-market monitoring.

**「Impact」** Developers of driverless trucks gain the broadest relief, since they can combine the control-equipment exemption with the occupant-protection exemption. Driverless passenger cars and buses can omit conventional controls but must still meet crash-protection standards.

<details><summary>References</summary>
<ul>
<li><a href="https://www.mlit.go.jp/report/press/jidosha10_hh_000367.html">国土交通省｜報道資料｜我が国が主導した世界初の自動運転システムの...</a></li>
<li><a href="https://media.huroc.org/articles/mlit-driverless-vehicle-safety-standards-un-r185/">運転席のない自動運転車を、保安基準が正面から扱う。国交省が12月27...</a></li>
<li><a href="https://www.trucknews.biz/article/s122836/">国土交通省／レベル4自動運転の国際基準を国内導入「運転席なし車両」...</a></li>

</ul>
</details>

**Tags**: `#autonomous driving`, `#vehicle safety regulation`, `#Japan`, `#UN Level 3/4`, `#driverless vehicles`

---

<a id="item-tech-news-10"></a>
### [China Warns of Windows Trojan Targeting AI Developer Credentials](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

China's National Computer Virus Emergency Response Center and the National Engineering Laboratory for Computer Virus Prevention and Control Technology reported finding a Windows trojan aimed at AI development environments. The malware disguises itself as a Windows system service, uses delayed sleep and anti-debugging to evade detection, and runs seven mining programs across more than 30 cryptocurrencies while consuming CPU and GPU resources. It also steals saved credentials from Claude Code, Cursor IDE, Telegram, Discord, and 18 browsers, which the report says could lead to sensitive-data leaks and financial loss. The notice did not disclose how many systems were affected or how the malware is distributed.

telegram · zaihuapd · Dec 28, 06:00

**「Background」** The finding was published in a December 28, 2026 warning report from CVERC and the National Engineering Laboratory for Computer Virus Prevention and Control Technology, which said the analysis was conducted through the National Computer Virus Collaborative Analysis Platform.

**「Impact」** Developers using Claude Code or Cursor on Windows should treat credentials saved in those tools, Telegram, Discord, and browsers as potentially exposed and watch for unexplained CPU or GPU load, because the reported trojan persists as a system service and mines in the background.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cverc.org.cn/head/zhaiyao/news20261228-fhxmmbd.htm">关于针对人工智能开发环境的复合型木马病毒攻击活动的预警报告</a></li>
<li><a href="https://m.gmw.cn/2026-12/28/content_1304599060.htm">我国境内发现针对人工智能开发环境的木马病毒</a></li>

</ul>
</details>

**Tags**: `#AI安全`, `#恶意软件`, `#凭据窃取`, `#开发者工具`, `#挖矿木马`

---

<a id="item-tech-news-11"></a>
### [Unitree open-sources Dex5-S pen-spinning and vision teleoperation skills](https://x.com/UnitreeRobotics/status/2137506962111955271) ⭐️ 7.0/10

Unitree announced on December 28 that it has fully open-sourced two Dex5-S dexterous-hand skills—pen spinning and vision-based teleoperation—with code hosted in two GitHub repositories. In the demonstrated teleoperation setup, a camera captures a hand skeleton and maps it in real time to the 22-DoF robotic hand, with 2–3 ms device feedback latency and support for calibration, pause, recording, and camera switching. Unitree describes the skills as easy to use and effective, but the announcement provides no repository links, benchmarks, or implementation details.

telegram · zaihuapd · Dec 28, 13:37

**「Background」** External coverage dates an open-source Dex5-S pen-spinning release to December 18, describing a 22-joint right hand trained to spin a 250 mm pen using reinforcement learning and the SuperMimic world-model pipeline. The current announcement covers both pen spinning and vision-based teleoperation.

<details><summary>References</summary>
<ul>
<li><a href="https://www.robotlar.org/en/news/unitree-dex5-s-insansi-robot-eli-kalem-cevirme">Unitree Dex5-S Humanoid Robot Hand Pen Spinning Code</a></li>
<li><a href="https://github.com/unitreerobotics/unitree_dex5s_pen_spin">GitHub - unitreerobotics/unitree_dex5s_pen_spin: Dexterous ...</a></li>

</ul>
</details>

**Tags**: `#robotics`, `#open source`, `#dexterous manipulation`, `#teleoperation`, `#computer vision`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [Serving MAGI-2: MoE Diffusion at Day Zero](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · Dec 29, 00:00

**「Background」** MAGI-2 is a 482B-parameter diffusion transformer that denoises video and stereo audio jointly, so serving it requires holding enormous routed-expert weights while also handling very long attention sequences.

**「Solution」** vLLM-Omni's day-zero support shards the 36 MoE layers by routing head: with eight-way Ulysses, each worker owns two of 16 heads and their 512 experts, exchanging activations before expert selection and after reduction so each all-to-all carries one 512-element vector per head per token. FlashInfer groups token rows by expert; switching routed experts from BF16 to NVFP4 cut peak GPU memory from 173.42 to 89.41 GiB \(48.4%\) on eight B300s, while generation time moved only from 113.36 to 111.58 seconds—a difference the authors caution is not a repeatable speedup from one run, with RGB error rising to 7.23. Sol-Attn approximates selected video blocks while keeping audio, text and reference blocks dense, reaching 3.55× over dense attention at 93,795 tokens on RTX PRO 6000, though tested only at operator level. For offload, interleaving resident and streamed layers hid most weight copies, but on H100 Sol-Attn left 6.25% of prefetches late on a four-second clip even as server time fell from 62.16 to 39.81 seconds. On B200, raising resident layers from 8 to 22 cut per-step traffic 43.6% but shortened the 40-layer pass by only 16.9 ms while adding 608.7 ms of initial copies. Optimized builds reduced mean latency 8.0% on eight B300s and 19.8% on four, but changed decoder layout and placement, so the GPU-count comparison is not isolated.

**「Takeaway」** The report's central lesson is that MAGI-2 serving is governed by coupled tradeoffs among expert precision, attention approximation, and prefetch overlap, not by any single optimization; its measurements are candidly limited by single-run timings, uncontrolled comparisons, and unmeasured audio quality.

**Tags**: `#MoE serving`, `#diffusion models`, `#GPU memory optimization`, `#quantization`, `#distributed inference`

---

<a id="item-tech-blog-2"></a>
### [vLLM Ascend: From Vendor Forks to Native Plugins](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 8.0/10

rss · vLLM Blog · Dec 28, 00:00

**「Background」** The Ascend team recounts that vLLM Ascend began as an out-of-tree Python plugin intended to run Ascend NPUs without maintaining a lagging vendor fork or scattering device-specific branches through vLLM core. The challenge was to add NPU-specific execution while preserving the standard vLLM serving experience and keeping pace with upstream releases.

**「Solution」** The authors describe a layered plugin architecture: Python entry points discover NPUPlatform and register subprocess-wide extensions, while hooks at the operator, layer, KV-cache, and graph levels let Ascend supply fused CANN kernels and custom layouts without editing shared model files. @CustomOp.register\_oot swaps in Ascend operator subclasses at construction time, PluggableLayer replaces composite blocks such as MLA wrappers to fuse across submodule boundaries, and the Triton Dispatcher rebinds kernel references by identity outside nn.Module. For KV cache, pluggable dtype handlers, heterogeneous KVCacheSpec descriptors, and AscendKVCacheConfigBuilder encode Ascend-specific page formats, sharding, and placement, while ACLGraph wrappers provide static graph replay. To ship Day-0 models, the team uses governed temporary patches and out-of-tree ModelRegistry entries, then upstreams stable hooks; CI combines static interface analysis on upstream PRs with dual-baseline tests against a pinned release and verified main. The authors say Model Runner V2 still needs data-readiness and synchronization contracts, particularly around speculative decoding.

**「Takeaway」** The team's broader conclusion is that hardware backends can stay close to upstream by co-designing narrow, reusable extension points and retiring temporary patches as those hooks mature, though runner synchronization contracts remain unfinished.

**Tags**: `#vLLM`, `#hardware plugins`, `#Ascend NPU`, `#KV cache`, `#CI compatibility`

---

## Financial News

<a id="item-finance-news-1"></a>
### [CNBC's 2026 market review: AI rally, oil shock and Fed rate hikes](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC's year-end review of 2026 says the S&amp;P 500 rose more than 20% from its March low to a record close of 7,818.93 on Oct. 6, then entered a correction in November, while the Federal Reserve raised rates twice to a 4.00%-4.25% range.

rss · CNBC Finance · Dec 28, 16:16

**「Background」** The Strait of Hormuz normally carries about 20 million barrels of oil a day and a fifth of global liquefied natural gas, so the Iran war's disruption to shipping there affected global energy supplies.

**「Impact」** U.S. gasoline prices were $3.35 a gallon by Christmas Eve, 50 cents higher than a year earlier, according to AAA, after the Iran war disrupted oil routes.

<details><summary>References</summary>
<ul>
<li><a href="https://thedailyenergy.com/strait-of-hormuz-oil-flows/">What Happens When the Strait of Hormuz Closes? | TDE</a></li>

</ul>
</details>

**Tags**: `#AI stocks`, `#Federal Reserve`, `#oil shock`, `#market volatility`, `#IPOs`

---

## World News

<a id="item-world-news-1"></a>
### [US Strikes on Cuba Follow Months of Oil Blockade and Warnings](https://www.aljazeera.com/news/2026/12/28/how-months-of-oil-blockades-rhetoric-preceded-the-us-strikes-on-cuba?traffic_source=rss) ⭐️ 9.0/10

Al Jazeera reports that US strikes on Cuba were preceded by months of oil blockades and repeated warnings from President Trump, who called Cuba a "failed state" and hinted at military action during 2026. The supplied excerpt does not specify the strikes' scale, casualties, targets, or official confirmation.

rss · Al Jazeera · Dec 28, 14:33

**「Background」** The confrontation escalated from a fuel blockade imposed in January 2026, which a Wikipedia entry describes as causing an ongoing fuel shortage and an economic and humanitarian crisis in Cuba. On January 30, the Trump administration threatened tariffs on countries that sell or provide oil to Cuba, according to a New York Times timeline.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_fuel_blockade_on_Cuba">2026 United States fuel blockade on Cuba - Wikipedia</a></li>
<li><a href="https://www.nytimes.com/2026/12/28/world/americas/trump-cuba-pressure-oil.html">Key Moments Leading to the U.S. Strike on Cuba</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#military strikes`, `#oil blockade`, `#geopolitics`, `#Trump administration`

---

<a id="item-world-news-2"></a>
### [Cuba Cuts Diplomatic Ties With US After Havana Attack](https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks?traffic_source=rss) ⭐️ 8.0/10

Cuba cut diplomatic ties with the United States after President Miguel Díaz-Canel said a US attack on Havana injured one person and called it "completely unjustified." Díaz-Canel vowed that Cuba would respond forcefully to any further US attacks. The supplied report gives no further details on the attack or any US confirmation.

rss · Al Jazeera · Dec 28, 13:03

**「Background」** Axios reported that President Trump authorized the airstrikes on Havana. CNN reported that Trump declined to set a deadline for Cuba's government to leave power or face additional military action, pointing to the ongoing US war with Iran.

**「Impact」** The break removes the diplomatic channel restored on July 20, 2015, after relations had been severed in 1961 during the Cold War.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">Cuba latest: US attacks Cuba with airstrikes on Havana ... | CNN Politics</a></li>
<li><a href="https://www.axios.com/2026/12/28/cuba-us-airstrikes-havana-president-response">Cuba&#x27;s president condemns U.S. strikes, warns of military ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Cuba%E2%80%93United_States_relations">Cuba – United States relations - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Cuba-US relations`, `#diplomacy`, `#military escalation`, `#Latin America`, `#breaking news`

---

<a id="item-world-news-3"></a>
### [Airlines halt Cuba flights after US strikes and FAA restrictions](https://www.aljazeera.com/economy/2026/12/28/major-airlines-halt-flights-to-cuba-after-us-air-strikes?traffic_source=rss) ⭐️ 7.0/10

Major airlines have suspended flights to Cuba and are rerouting around Cuban airspace after US air strikes and the FAA's extension of airspace restrictions, Al Jazeera reported. The report does not specify how many carriers or flights are affected, or how long the restrictions will last. It provides no independent confirmation of the strikes beyond the headline and one-sentence summary.

rss · Al Jazeera · Dec 28, 17:12

**「Background」** The FAA closed Cuban airspace to US commercial flights on December 28 after Washington said it had launched a "precision strike" targeting Cuba's drone and missile program \(tool-1-1\). CBS News reported that President Donald Trump announced the strike as aimed at eliminating the country's "offensive drone and missile program" \(tool-1-2\).

**「Impact」** American Airlines, which has the most Cuban routes, canceled its flights to and from Cuba on December 28 after the airspace closure and began rerouting affected services \(tool-2-1, tool-2-2\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/28/cuba-flights-halted-after-us-attack.html">FAA bars U . S . commercial flights from Cuban airspace after attack...</a></li>
<li><a href="https://www.cbsnews.com/miami/live-updates/cuba-military-strike-updates-south-florida-reactions/">Live updates on U . S . military action in Cuba : What&#x27;s next and how is...</a></li>
<li><a href="https://www.traveldailynews.com/aviation/cuba-airspace-restrictions-airlines/">Cuba airspace restrictions disrupt airline operations</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#US military action`, `#aviation disruption`, `#airspace restrictions`, `#geopolitics`

---

<a id="item-world-news-4"></a>
### [Cuban officials denounce reported US strike and assert readiness](https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know?traffic_source=rss) ⭐️ 7.0/10

Cuban officials denounced a reported US strike on Cuba as unjustified and said their military was ready to repel aggression and defend sovereignty. The item provides no corroborating detail on targets, scale, casualties, or US confirmation.

rss · Al Jazeera · Dec 28, 15:22

**「Background」** External reports describe the action as a US Southern Command operation carried out by F-35 jets against a military facility and naval shipyard in Havana Harbor, with Al Jazeera reporting 32 strikes. The US reportedly said it destroyed drone and missile sites that posed a threat.

**「Impact」** The strikes drew criticism from some US officials; Senate Democratic Leader Chuck Schumer said he was not consulted about the planned attack.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_strike_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | Donald... | Al Jazeera</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba">US strikes Cuba live: Trump claims Havana attack... | Al Jazeera</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**Tags**: `#geopolitics`, `#US-Cuba relations`, `#military strike`, `#international security`, `#breaking news`

---

<a id="item-world-news-5"></a>
### [Cubans in Miami Celebrate US Strikes on Cuba](https://www.aljazeera.com/video/newsfeed/2026/12/28/cubans-in-miami-celebrate-us-strikes-on-cuba?traffic_source=rss) ⭐️ 7.0/10

Al Jazeera reported on December 28, 2026, that Cubans in Miami celebrated US strikes on Cuba. The item consists only of a headline and provides no details on the strikes, their scale, or the nature of the celebrations.

rss · Al Jazeera · Dec 28, 14:45

**「Background」** CNN reported that US President Donald Trump announced strikes on the Cuban capital on December 28, 2026, and geolocated a photo showing smoke rising over Havana Port. Al Jazeera reported that Cuba cut diplomatic ties with the US after the attack and warned it would respond forcefully to any further strikes.

**「Impact」** The Guardian reported that police in Miami's Little Havana closed roads to contain crowds celebrating the strike.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">Cuba latest: US attacks Cuba with airstrikes on Havana... | CNN Politics</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks">Cuba cuts diplomatic ties with US after attack, vows to... | Al Jazeera</a></li>
<li><a href="https://www.theguardian.com/us-news/2026/dec/28/cuban-americans-miami-strike-reaction">Cuban Americans in Miami hail Trump and celebrate US strikes on ...</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#US foreign policy`, `#military strikes`, `#diaspora reaction`, `#geopolitics`

---

<a id="item-world-news-6"></a>
### [Displaced Darfur mothers sell children’s malnutrition paste for basic needs](https://www.aljazeera.com/features/2026/12/28/displaced-darfur-mothers-sell-childrens-food-paste-to-cover-family-needs?traffic_source=rss) ⭐️ 6.0/10

In a Sudanese displacement camp, destitute mothers are dividing and selling prescribed malnutrition paste to buy basic household items, Al Jazeera reports. The practice reflects acute food insecurity and gaps in assistance for displaced families in Darfur.

rss · Al Jazeera · Dec 28, 16:58

**「Background」** Sudan’s civil war, which began in 2023, has caused mass civilian displacement and a humanitarian crisis. On December 7, 2026, Doctors Without Borders reported that hunger, conflict, soaring inflation and aid cuts were worsening malnutrition in Darfur and eastern Chad as food became increasingly unaffordable.

**「Impact」** Because the paste is prescribed to treat malnutrition, selling it means some of the therapeutic food intended for children is used to fund basic household purchases instead.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sudanese_civil_war_%282023%E2%80%93present%29">Sudanese civil war (2023–present) - Wikipedia</a></li>
<li><a href="https://www.doctorswithoutborders.ca/sudan-hunger-and-conflict-drive-displacement-as-drought-and-aid-cuts-worsen-malnutrition/">Sudan: Hunger and conflict drive displacement as drought and ...</a></li>

</ul>
</details>

**Tags**: `#Sudan`, `#Darfur`, `#humanitarian crisis`, `#displacement`, `#food insecurity`

---

<a id="item-world-news-7"></a>
### [US lawmakers accuse Trump of bypassing Congress on Cuba strike](https://www.aljazeera.com/news/2026/12/28/us-congress-reacts-to-trumps-military-attack-on-cuba?traffic_source=rss) ⭐️ 6.0/10

Democratic US lawmakers accused President Trump of bypassing Congress, escalating tensions and dragging the United States into another conflict through a military attack on Cuba, according to an Al Jazeera report. The item provides no further detail on the attack, casualties, official confirmation or international response, and the claim is not corroborated in the supplied content.

rss · Al Jazeera · Dec 28, 16:39

**「Background」** The congressional criticism follows external reports that the United States struck Cuban military facilities and a naval shipyard in Havana Harbor on December 28, 2026, with Trump saying the strike was meant to eliminate Cuba's drone and missile program.

**「Impact」** The strike drew condemnation from the UN chief and world leaders, who called it a violation of international law, while Trump dismissed those allegations and hinted at possible further US attacks, The Guardian reported. Al Jazeera's live coverage reported 32 strikes on Havana's port and a military site as condemnation poured in.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | Donald... | Al Jazeera</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/trump-says-us-launched-strike-against-cuba">Trump says US launched strike against Cuba | News | Al Jazeera</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Trump hints at possible further US attacks on Cuba ... | The Guardian</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba">US strikes Cuba live: Trump claims Havana attack... | Al Jazeera</a></li>

</ul>
</details>

**Tags**: `#US foreign policy`, `#Cuba`, `#US Congress`, `#military conflict`, `#geopolitics`

---

<a id="item-world-news-8"></a>
### [Six injured in shooting at California Sikh temple](https://www.aljazeera.com/video/newsfeed/2026/12/28/sikh-temple-shooting-in-california-leaves-multiple-injured?traffic_source=rss) ⭐️ 6.0/10

Six people were injured in a shooting at a Sikh temple in California’s San Joaquin County, Al Jazeera reported. The brief report did not provide a motive, fatality count, or suspect details.

rss · Al Jazeera · Dec 28, 14:19

**「Background」** A 2012 shooting at a Sikh temple in Oak Creek, Wisconsin, killed six people and injured four, according to a Wikipedia timeline. In the current case, authorities believe the Sunday, Dec. 27 shooting in Northern California was targeted and said other possible suspects were being considered; the severity of the victims’ injuries was not immediately available.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Timeline_of_terrorist_attacks_in_the_United_States">Timeline of terrorist attacks in the United States - Wikipedia</a></li>
<li><a href="https://www.nytimes.com/2026/12/27/us/california-sikh-temple-shooting-french-camp.html">6 People Are Injured in Shooting at Sikh Temple in California</a></li>
<li><a href="https://www.usatoday.com/story/news/nation/2026/12/27/sikh-temple-shooting-california--live/93392823007/">Suspect detained after Sikh temple shooting leaves multiple ...</a></li>

</ul>
</details>

**Tags**: `#United States`, `#California`, `#Gun violence`, `#Sikh community`, `#Societal developments`

---

<a id="item-world-news-9"></a>
### [Protesters demolish Awami League office in Dhaka with excavator](https://www.aljazeera.com/video/newsfeed/2026/12/28/protesters-demolish-party-office-of-ousted-bangladeshi-pm-sheikh-hasina?traffic_source=rss) ⭐️ 6.0/10

Protesters in Dhaka used an excavator to demolish an office of the Awami League, the party of ousted former prime minister Sheikh Hasina, Al Jazeera reported on December 28, 2026. The report does not identify the protesters, say whether anyone was injured, or indicate whether authorities intervened. It presents the demolition as part of continuing unrest after Hasina's 2024 ouster.

rss · Al Jazeera · Dec 28, 14:11

**「Background」** Sheikh Hasina was removed as Bangladesh's prime minister in 2024 after a mass uprising, and the Awami League has faced sustained public anger since then. The item frames the Dhaka demolition as a continuation of that unrest rather than a new, separate dispute.

**「Impact」** The Awami League is banned in Bangladesh, so the demolition removes a physical office of a party already barred from formal political activity; the brief report does not say whether the site was in active use or whether police responded.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Awami_League">Awami League - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Bangladesh`, `#Sheikh Hasina`, `#Awami League`, `#political unrest`, `#South Asia`

---

<a id="item-world-news-10"></a>
### [Bangladesh Denies Sheikh Hasina Entry on First Return Attempt Since 2024 Exile](https://www.aljazeera.com/news/2026/12/28/sheikh-hasina-denied-entry-into-bangladesh-in-first-attempt-since-2024-exile?traffic_source=rss) ⭐️ 6.0/10

Bangladesh refused Sheikh Hasina entry on 28 December 2026, blocking the ousted former prime minister's first attempted return since she went into exile in 2024. Hasina, who faces a death sentence, said she would try again next month.

rss · Al Jazeera · Dec 28, 14:06

**「Background」** Hasina served as Bangladesh's prime minister from 2009 until she resigned in 2024, after an earlier term from 1996 to 2001. On 28 December 2026, she attempted to enter from India through the Petrapole land border in West Bengal, in her first public appearance in two years.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sheikh_Hasina">Sheikh Hasina - Wikipedia</a></li>
<li><a href="https://www.thehindu.com/news/international/sheikh-hasina-return-to-bangladesh-awami-league-west-bengal-border-protests-celebrations-live-updates-december-28-2026/article71863153.ece">Denied entry to Bangladesh , Sheikh Hasina says she will attempt ...</a></li>

</ul>
</details>

**Tags**: `#Bangladesh politics`, `#Sheikh Hasina`, `#exile`, `#political transition`, `#South Asia`

---

<a id="item-world-news-11"></a>
### [China Warns of Countermeasures Over Proposed US AI Chip Restrictions](https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions?traffic_source=rss) ⭐️ 6.0/10

China warned it would take “resolute countermeasures” if the United States proceeds with proposed restrictions on AI chip exports, according to Al Jazeera. The report did not specify the scope, timing, or status of the proposed US rules.

rss · Al Jazeera · Dec 28, 13:11

**「Background」** The warning follows the US Senate’s passage of export-control legislation in December 2026; Reuters reported the bill would require Washington to reject export licenses for the most powerful AI chips if they are to be sold to companies operating in China. The Guardian identified the measure as the AI Overwatch Act, which would restrict advanced AI chip exports to China and other countries deemed of concern.

**「Impact」** For Chinese AI companies, the proposed bill would add a licensing barrier on top of existing US restrictions that already bar direct access to the most advanced AI chips, NPR reported.

<details><summary>References</summary>
<ul>
<li><a href="https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/">How a new US bill aims to limit chip access for China&#x27;s AI ...</a></li>
<li><a href="https://www.theguardian.com/us-news/2026/dec/20/senate-passes-chip-export-control-bill-nvidia">US Senate passes export-control bill amid Nvidia concerns</a></li>
<li><a href="https://www.reuters.com/legal/government/us-senate-passes-export-control-legislation-amid-nvidia-concerns-2026-12-20/">US Senate passes export-control legislation amid Nvidia ...</a></li>
<li><a href="https://www.npr.org/2026/12/22/g-s1-160810/china-warns-of-countermeasures-if-u-s-enacts-congress-ai-export-controls">China warns of countermeasures if U.S. enacts Congress&#x27; AI ...</a></li>

</ul>
</details>

**Tags**: `#US-China relations`, `#AI chip export controls`, `#semiconductors`, `#geopolitics`, `#trade policy`

---
{% endraw %}
