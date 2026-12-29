---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 71 items, 26 important content pieces were selected

---

**Technology News**
1. [OpenSSH 10.7 released with large security and cryptography update](#item-tech-news-1) ⭐️ 8.0/10
2. [Reported Ansible Galaxy breach prompts supply-chain verification concerns](#item-tech-news-2) ⭐️ 8.0/10
3. [Cacti critical flaw allows admin creation under specific nginx config](#item-tech-news-3) ⭐️ 8.0/10
4. [agent-wechat: Rust WeChat client for CLI, API, and AI agents](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU Trends on GitHub for LLM-Ready PDF and Office Parsing](#item-tech-news-5) ⭐️ 7.0/10
6. [CCC Talk: Hacking the Starlink User Terminal and SpaceX's Response](#item-tech-news-6) ⭐️ 7.0/10
7. [Linux man-pages project stops maintenance over funding shortfall](#item-tech-news-7) ⭐️ 7.0/10
8. [Umber-Finch-check Detects Claude Desktop's Hidden Device Check](#item-tech-news-8) ⭐️ 7.0/10
9. [China Warns of Windows Malware Targeting AI Development Environments](#item-tech-news-9) ⭐️ 7.0/10
10. [China's First AI Law Draft Submitted for Initial NPC Review](#item-tech-news-10) ⭐️ 7.0/10
11. [Moore Threads launches KUAE 3.0 100,000-card AI training cluster](#item-tech-news-11) ⭐️ 7.0/10

**Technology Blog**
1. [Day-0 vLLM-Omni Support for MAGI-2, a 482B MoE Diffusion Model](#item-tech-blog-1) ⭐️ 8.0/10
2. [vime v0.4.0: Faster, More Reliable RL Training Across Hardware](#item-tech-blog-2) ⭐️ 8.0/10

**Financial News**
1. [CNBC 2026 review: S&amp;P 500 record, Fed rate hikes and oil disruption](#item-finance-news-1) ⭐️ 7.0/10

**World News**
1. [Cuba Cuts US Ties After Air Strike, Vows No Concessions](#item-world-news-1) ⭐️ 9.0/10
2. [Thousands flee Sudan-Ethiopia border fighting as UN warns of escalation](#item-world-news-2) ⭐️ 7.0/10
3. [Gaza war death toll reaches 75,000, Al Jazeera reports](#item-world-news-3) ⭐️ 7.0/10
4. [Experts and Democrats Say US Strike on Cuba Violates Law](#item-world-news-4) ⭐️ 7.0/10
5. [Sudan Declares Ethiopia an Aggressor State Over RSF Attacks](#item-world-news-5) ⭐️ 7.0/10
6. [Asian Stocks Rise Despite US Strikes on Cuba](#item-world-news-6) ⭐️ 6.0/10
7. [Southern Australia warned of catastrophic bushfire risk as fire bans take effect](#item-world-news-7) ⭐️ 6.0/10
8. [British Couple on Hunger Strike in Iran's Evin Prison Appeal for Help](#item-world-news-8) ⭐️ 6.0/10
9. [Gunmen kill at least 21 in Zamfara ahead of election rally](#item-world-news-9) ⭐️ 6.0/10
10. [Trump defends Cuba strikes and invokes Monroe Doctrine](#item-world-news-10) ⭐️ 6.0/10
11. [One Killed, Five Injured in Targeted Attack at California Sikh Temple](#item-world-news-11) ⭐️ 6.0/10
12. [Thailand’s Supreme Court Suspends 25 Senators in Alleged Vote-Rigging Case](#item-world-news-12) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 released with large security and cryptography update](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 has been released, and the project says it contains an unprecedented number of bug fixes, including some with security impact. The release notes say more changes were committed in the 2.5 months between OpenSSH 10.6 and 10.7 than in all of 2025. The project also describes 10.7 as its initial response to growing uncertainty about classical cryptography, especially finite-field cryptography and elliptic-curve cryptography in 256-bit prime fields.

hackernews · hellcow · Dec 28, 13:41 · [Discussion](https://news.ycombinator.com/item?id=51087429)

**「Background」** OpenSSH is the widely deployed implementation of the SSH protocol for encrypted remote login and file transfer. The 10.7 release follows 10.6, and LWN reports that the project frames it as an initial response to uncertainty about classical finite-field and 256-bit elliptic-curve cryptography and aims to facilitate a move to post-quantum cryptography.

**「Impact」** Operators running OpenSSH 10.6 or earlier should plan to test the release before upgrading, because the project says the 2.5-month interval contained more commits than all of 2025 and includes security-impacting fixes.

**「Community discussion」** Commenters welcomed the apparent removal of compression at the SSH layer as a separation-of-concerns and cryptographic improvement, while others pointed to Ubuntu's post-quantum OpenSSH PPA and asked about ECDSA nonce-reuse risks and a minimal modern OpenSSH configuration.

<details><summary>References</summary>
<ul>
<li><a href="https://lwn.net/Articles/1116736/">OpenSSH 10.7 released - lwn.net</a></li>

</ul>
</details>

**Tags**: `#OpenSSH`, `#security`, `#cryptography`, `#post-quantum`, `#open-source`

---

<a id="item-tech-news-2"></a>
### [Reported Ansible Galaxy breach prompts supply-chain verification concerns](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

A reported breach of Ansible Galaxy, Ansible's official registry for collections and roles, has raised urgent supply-chain security concerns for users who downloaded packages. The available report does not provide full technical details of the compromise or confirm which artifacts were affected. The incident raises integrity-verification and incident-response concerns for organizations that rely on Galaxy-distributed automation code.

hackernews · geerlingguy · Dec 28, 17:00 · [Discussion](https://news.ycombinator.com/item?id=51090466)

**「Background」** Lava Research said it discovered on December 26, 2026 that an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy's production infrastructure and reported the finding to Red Hat Product Security the same day. The project has confirmed a security incident and Galaxy has been offline since December 26, while Lava's claim of a December 7 break-in is a claim rather than a confirmed timeline.

**「Impact」** Organizations that downloaded collections or roles from Galaxy, directly or through a mirror or cache, should check installed artifacts and verify their integrity; StepSecurity said it recovered attacker uploads targeting Galaxy credentials and users' GitHub OAuth tokens and verified 1,026 collection versions published in the compromise window. Because Galaxy has been offline since December 26, teams may also need workarounds to install or update collections.

**「Community discussion」** One commenter urged organizations that downloaded collections since December 7 to verify integrity and said a guide for checking installed collections, versions, paths, sources, and dates was cross-posted to the Ansible forum. Another argued package-manager repositories are currently the highest-risk target and said they were reconsidering exposing self-hosted services without a VPN.

<details><summary>References</summary>
<ul>
<li><a href="https://securityboulevard.com/2026/12/lava-uncovers-major-breach-of-ansibles-official-registry-raising-software-supply-chain-risks/">Lava Uncovers Major Breach of Ansible’s Official Registry ...</a></li>
<li><a href="https://www.kbytechnologies.com/news-security/ansible-galaxy-down-since-26-december-2026-no-eta-git-install-workaround">Ansible Galaxy Security Incident: What Is Confirmed, What to ...</a></li>
<li><a href="https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure">Ansible Galaxy Compromise: What We Verified Across 1,026 ...</a></li>
<li><a href="https://www.stephane-robert.info/en/post/ansible-galaxy-compromised/">Ansible Galaxy breach: what we know and how to check your ...</a></li>

</ul>
</details>

**Tags**: `#supply chain security`, `#Ansible Galaxy`, `#open source security`, `#package registry`, `#incident response`

---

<a id="item-tech-news-3"></a>
### [Cacti critical flaw allows admin creation under specific nginx config](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti versions 1.2.0 through 1.2.31 are affected by a critical authentication bypass \(CVSS 9.8\) that lets an unauthenticated attacker create a permanent administrator account when nginx passes PHP requests to PHP-FPM without first checking that the requested file exists. No fixed release or CVE identifier is available; the issue is tracked as GHSA-qpc4-4j9q-wc9g, and public proof-of-concept code has been released. No in-the-wild exploitation has been confirmed.

telegram · zaihuapd · Dec 28, 13:57

**「Background」** Cacti is a network monitoring tool, and the vendor's GitHub advisory, GHSA-qpc4-4j9q-wc9g, describes the issue as an authentication bypass. The advisory says the bypass occurs when Cacti runs behind nginx with PHP-FPM and nginx does not check that the requested PHP file exists before forwarding the request.

**「Impact」** Affected operators should restrict access to Cacti, add a file-existence check to the PHP location, or set cgi.fix\_pathinfo=0, then review administrator accounts and SNMP strings for unauthorized changes.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g">Cacti 1.2.31 and develop: a stranger without a login creates ...</a></li>

</ul>
</details>

**Tags**: `#Cacti`, `#security vulnerability`, `#nginx`, `#PHP-FPM`, `#network monitoring`

---

<a id="item-tech-news-4"></a>
### [agent-wechat: Rust WeChat client for CLI, API, and AI agents](https://github.com/thisnick/agent-wechat) ⭐️ 7.0/10

thisnick/agent-wechat is trending on GitHub's daily list as an open-source Rust WeChat client alternative for desktop, CLI, API, and AI-agent use. The repository has 4,026 total stars, including 841 added today, and its description names OpenClaw as the AI-agent integration. The listing does not provide release notes, compatibility details, or maintenance information.

github · thisnick · Dec 29, 04:33

**「Background」** The project's documentation describes running a WeChat account on a server without the WeChat app, with command-line and HTTP API access for reading chats and sending messages or files. The repository also lists profile, call-session, and media/sticker utilities.

**「Impact」** Developers evaluating WeChat automation have an open-source Rust client to assess, but the supplied listing does not establish production readiness, compatibility, or maintenance status.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/thisnick/agent-wechat">GitHub - thisnick / agent - wechat : Open source WeChat client...</a></li>
<li><a href="https://thisnick.github.io/agent-wechat/">agent - wechat | agent - wechat</a></li>

</ul>
</details>

**Tags**: `#WeChat`, `#AI agents`, `#Rust`, `#open source`, `#API integration`

---

<a id="item-tech-news-5"></a>
### [MinerU Trends on GitHub for LLM-Ready PDF and Office Parsing](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU, OpenDataLab's open-source Python document parser, appeared on GitHub's daily trending list with 88,524 total stars and 1,071 stars added that day, drawing attention from developers building LLM and agentic workflows. The project converts complex PDFs and Office documents into Markdown or JSON. The listing provides no release notes, benchmarks, or version details.

github · opendatalab · Dec 29, 04:33

**「Background」** Document parsing is the prerequisite step that turns PDFs, scans, and Office files into text and structured elements that downstream LLM or agent pipelines can search and cite. MinerU's project page says it runs OCR on scans and document images, extracts text, tables, formulas, and figures, and can cite the original page or block.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/opendatalab/MinerU">opendatalab / MinerU : Transforms complex documents like PDFs and...</a></li>

</ul>
</details>

**Tags**: `#document parsing`, `#LLM data pipelines`, `#open source`, `#Python`, `#agentic workflows`

---

<a id="item-tech-news-6"></a>
### [CCC Talk: Hacking the Starlink User Terminal and SpaceX's Response](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

At 40C3, researchers presented "A SpaceX Odyssey: Hacking the Starlink User Terminal," a security deep-dive into the dish. Hacker News commenters report that SpaceX fixed the reported TFTP daemon on the same calendar day, paid a $100,000 bounty, and flew two students to Redmond to harden the remaining stack with PAC, MDWE, and seccomp. The item is a link-only conference listing, so the patch and bounty details are community-reported rather than independently confirmed in the source.

hackernews · ersinesen · Dec 28, 13:07 · [Discussion](https://news.ycombinator.com/item?id=51086990)

**「Background」** The Starlink User Terminal, commonly called the Dish, is the entry point into the satellite constellation; SpaceX uses mTLS with hardware-backed client credentials to prevent unauthorized devices from connecting.

**「Impact」** A write-up of the research states that exploitation requires direct network access to the terminal via Ethernet or through the supplied router in bypass mode, making local network access a prerequisite.

**「Community Discussion」** Commenters praised SpaceX's response, citing the same-day TFTP daemon fix, the $100,000 payout, and the Redmond hardening work with PAC, MDWE, and seccomp. A separate commenter questioned why the researchers disclosed to SpaceX rather than Ukrainian authorities.

<details><summary>References</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal - 40C3</a></li>
<li><a href="https://gerfalk.com/briefs/hacking-the-starlink-user-terminal/">Hacking the Starlink User Terminal · Gerfalk</a></li>

</ul>
</details>

**Tags**: `#security research`, `#Starlink`, `#hardware hacking`, `#vulnerability disclosure`, `#embedded systems`

---

<a id="item-tech-news-7"></a>
### [Linux man-pages project stops maintenance over funding shortfall](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 7.0/10

The Linux man-pages project, the canonical documentation for kernel and libc interfaces, is no longer being maintained because of a funding shortfall. The change affects developers and system administrators who rely on man pages for interface details. The pages will no longer receive the maintenance updates that had kept them aligned with kernel and libc changes.

hackernews · LawnGnome · Dec 28, 20:16 · [Discussion](https://news.ycombinator.com/item?id=51093501)

**「Background」** Alejandro Colomar had maintained the project for two years under an agreement with corporate sponsors, according to StartupHub.ai, and said he was stopping work on man-pages and the shadow project temporarily and indefinitely because the funding no longer covered the job.

**「Impact」** Developers and system administrators who use man pages to check kernel and libc interfaces can no longer expect those pages to be updated for new or changed behavior.

**「Community discussion」** Commenters debated whether AI can replace documentation work: one reported that a Claude-assisted documentation project produced a mix of useful material and errors and required more human guidance, while another argued that documentation roles have been hit hard by AI-driven layoffs. Others highlighted Michael Kerrisk's 2004–2021 stewardship and called the project's subsequent handover a major loss.

<details><summary>References</summary>
<ul>
<li><a href="https://www.startuphub.ai/ai-news/technology/2026/man-pages-dies-of-a-funding-model-not-neglect">Man-pages dies of a funding model, not neglect | StartupHub.ai</a></li>

</ul>
</details>

**Tags**: `#linux`, `#open-source`, `#documentation`, `#maintenance`, `#funding`

---

<a id="item-tech-news-8"></a>
### [Umber-Finch-check Detects Claude Desktop's Hidden Device Check](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 7.0/10

A GitHub project called Umber-Finch-check lets Claude Desktop users check whether the app's hidden device check executed on their computer. The tool is aimed at users seeking to verify local execution of a component that has raised telemetry and privacy concerns. The available item does not describe the check's implementation or output.

hackernews · prototo3 · Dec 28, 20:36 · [Discussion](https://news.ycombinator.com/item?id=51093851)

**「Background」** In December 2026, LiteLoaderCC found an encrypted module called Umber Finch inside Claude Desktop that Anthropic's servers could unlock after sign-in, according to the project's README. Anthropic has since disabled the component, which reports said could generate a 136-field report covering hardware identifiers, TPM and Secure Boot status, proxy and port data, and keyboard and mouse input tallies; the company had not clarified what data was actually collected.

**「Community Discussion」** Commenters disagreed over whether the hidden check is uniquely problematic: one called it likely illegal because it was not disclosed in the privacy policy, while others argued it resembles ordinary call-home telemetry and OS-level data collection. Another suggested that such checks should be documented as manual steps rather than distributed as a downloadable script.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/LayoutXML/Umber-Finch-check">GitHub - LayoutXML/Umber-Finch-check: Check whether Claude ...</a></li>
<li><a href="https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html">Anthropic disables hidden Claude Desktop device-inspection ...</a></li>

</ul>
</details>

**Tags**: `#privacy`, `#telemetry`, `#Claude Desktop`, `#security`, `#AI desktop apps`

---

<a id="item-tech-news-9"></a>
### [China Warns of Windows Malware Targeting AI Development Environments](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

Chinese security agencies reported Windows malware targeting AI development environments in the country. The trojan disguises itself as a Windows system service, remains resident in the background, and uses delayed sleep and anti-debugging techniques to evade detection. It can run seven mining programs across more than 30 cryptocurrencies and steal saved credentials from Claude Code, Cursor IDE, Telegram, Discord, and 18 browsers. The agencies warned of possible sensitive-information leaks and financial losses.

telegram · zaihuapd · Dec 28, 06:00

**「Background」** The warning came from China's National Computer Virus Emergency Response Center and the National Engineering Laboratory for Computer Virus Prevention and Control Technology, which identified the sample through the National Computer Virus Collaborative Analysis Platform.

**「Impact」** Windows developers who use Claude Code, Cursor IDE, Telegram, Discord, or the affected browsers face potential exposure of saved login credentials, while the mining component can consume local CPU and GPU resources.

<details><summary>References</summary>
<ul>
<li><a href="https://m.gmw.cn/2026-12/28/content_1304599060.htm">我国境内发现针对人工智能开发环境的木马病毒</a></li>
<li><a href="https://www.toutiao.com/article/7724217485536379430/">国家计算机病毒应急处理中心预警：我国境内发现针对AI开发环境的木马...</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#malware`, `#credential theft`, `#cryptojacking`, `#Windows`

---

<a id="item-tech-news-10"></a>
### [China's First AI Law Draft Submitted for Initial NPC Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

China's first national AI law draft was submitted on Dec. 28 for initial review by the 26th session of the 14th NPC Standing Committee. The draft has 6 chapters and 81 articles covering AI development, governance and international cooperation, while leaving institutional room for sector-specific applications. It calls for a coordination mechanism, full-lifecycle safety-risk prevention, tiered and classified governance, a dynamically adaptive regulatory system, and legal liability for failures that cause safety risks or serious consequences. The text is only at first reading and has not been adopted.

telegram · zaihuapd · Dec 28, 08:18

**「Background」** Chinese financial media described the first reading as a key step in foundational AI legislation. The draft is at the initial-review stage, so its provisions are not yet final.

**「Impact」** Companies deploying AI in China would face a tiered compliance framework if the draft becomes law; a third-party summary says it proposes four categories—prohibited practices, high-risk systems, transparency-risk systems and low-risk systems—each with different regulatory measures. Because the text is only at first reading, those categories and obligations could still change.

<details><summary>References</summary>
<ul>
<li><a href="https://wallstreetcn.com/articles/3789073">华 尔街见闻早餐FM-Radio | 2026 年12月29日 - 华 尔街见闻</a></li>
<li><a href="https://babl.ai/chinas-national-peoples-congress-proposes-comprehensive-ai-law-to-support-national-development/">China ’s National People’s Congress Proposes Comprehensive AI Law ...</a></li>

</ul>
</details>

**Tags**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`

---

<a id="item-tech-news-11"></a>
### [Moore Threads launches KUAE 3.0 100,000-card AI training cluster](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

At its MUSA Developer Conference 2026 on December 29, Moore Threads launched the KUAE 3.0 100,000-card supercomputing cluster, which it says can support AI training for models above 10 trillion parameters. The company lists 240 EFLOPS of AI compute, 25PB of system memory, and 350PB of storage, using a 100,000-card single liquid-cooled supernode design. Moore Threads also announced an AI training suite that includes the KUAE Insight diagnostic tool and SimuMax performance simulator and supports common reinforcement-learning frameworks. The claimed above-95% stability and 185MW system power are vendor specifications and have not yet been independently verified.

telegram · zaihuapd · Dec 29, 04:22

**「Background」** Training models with trillions of parameters requires distributing work across many accelerators while supplying enough memory, storage, and cooling. A 100,000-card cluster is therefore a system-integration and operations challenge, not just a GPU-count specification.

**「Impact」** For organizations evaluating the cluster, the 240 EFLOPS and above-95% stability figures remain vendor specifications, so acceptance testing and independent validation of sustained training performance will be the practical gate before deployment. Operator intelligent-computing procurement acceptance terms are a likely next checkpoint for such verification.

<details><summary>References</summary>
<ul>
<li><a href="https://www.sohu.com/a/1121277644_128075">摩尔线程发布夸娥3.0十万卡集群，AI算力达240 EFLOPS</a></li>
<li><a href="https://www.163.com/dy/article/LFAGMGCD0556I485.html">摩尔线程发布夸娥3.0十万卡超级智算集群：支持10万亿参数AI训练|算法|...</a></li>

</ul>
</details>

**Tags**: `#AI基础设施`, `#GPU集群`, `#摩尔线程`, `#大模型训练`, `#液冷超节点`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [Day-0 vLLM-Omni Support for MAGI-2, a 482B MoE Diffusion Model](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · Dec 29, 00:00

**「Background」** MAGI-2 is Sand.ai’s 482B-parameter diffusion transformer that denoises video and stereo audio jointly, but its 36 MoE layers hold 864 GiB of routed weights, making serving a memory and communication problem.

**「Solution」** vLLM-Omni shards the 16 routing heads across eight workers, each owning two heads and their 512 experts, and uses all-to-all exchanges before expert selection and after reduction so each token sends only one 512-element vector per head in each direction. FlashInfer groups token rows by expert and batches the matrix multiplications; switching routed experts from BF16 to NVFP4 cut peak GPU memory from 173.42 to 89.41 GiB, while generation time moved only from 113.36 to 111.58 seconds. The authors caution that each configuration was timed once, so the 1.78-second difference is not a repeatable speedup, and they did not score audio quality or lip sync. For attention, Sol-Attn approximates most video-video interactions with block summaries while keeping audio, text and reference blocks dense, reaching 3.55× over dense FlashAttention-2 at 93,795 tokens on an RTX PRO 6000, though only at operator level. Offload experiments on H100 and B200 showed prefetch stalls and modest per-step gains from extra resident layers, and the four- versus eight-GPU comparison changed decoder layout and weight placement, so it does not isolate GPU-count scaling.

**「Takeaway」** The authors present day-zero support as a systems co-design problem: expert sharding and communication layout, precision, and sparse attention must be tuned together, and their measurements are explicitly early and scoped.

**Tags**: `#MoE diffusion`, `#vLLM-Omni`, `#quantization`, `#distributed inference`, `#performance benchmarking`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0: Faster, More Reliable RL Training Across Hardware](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 8.0/10

rss · vLLM Blog · Dec 29, 00:00

**「Background」** Reinforcement learning training alternates policy updates with rollout generation, and as models and clusters grow, weight synchronization, rollout scheduling, and train-rollout mismatches can dominate cost and undermine reliability. vime v0.4.0 targets these bottlenecks while extending the workflow to more accelerators.

**「Solution」** The release distributes fully asynchronous rollout across Ray nodes: workers pull tasks on demand, a global scheduler assembles batches from completed sample groups, and PipelineRL pauses decoding during weight sync while retaining request state and KV cache. The authors report that on 2×16 NPUs \(16 actor, 16 rollout\) with Qwen3.5-35B-A3B, this cut rollout time per step by 15.15% and raised end-to-end throughput by 19.22% over a single-worker baseline. For disaggregated training, sparse delta synchronization snapshots each Megatron worker’s shards and sends only changed values and indices; on Qwen3-30B-A3B it reduced payload from 56.87 GiB to 0.38 GiB and sync time from 31.63 s to 12.58 s, with outputs verified identical to a full checkpoint, though transfers are currently unpacked. Online DSpark and EAGLE3 draft models adapt during RL, delivering 2.02×/1.83× rollout speedups and 1.21×/1.13× full-step speedups. New Weight Checker and Trace Replay tools diagnose consistency issues, while request resumption, engine recovery, and checkpoint rollback improve fault tolerance; native Ascend NPU support and ROCm fixes broaden hardware coverage.

**「Takeaway」** The release shows that RL training efficiency depends as much on coordinating rollout, weight transfer, and recovery as on raw model compute, and that these gains can be carried across hardware backends.

**Tags**: `#reinforcement learning`, `#vLLM`, `#weight synchronization`, `#speculative decoding`, `#distributed training`

---

## Financial News

<a id="item-finance-news-1"></a>
### [CNBC 2026 review: S&amp;P 500 record, Fed rate hikes and oil disruption](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 7.0/10

CNBC's year-end review of 2026 said the S&amp;P 500 rose more than 20% from its March low to a record close of 7,818.93 on Oct. 6 before a November correction, while the Federal Reserve raised its benchmark overnight lending rate twice, to 4.00%–4.25%.

rss · CNBC Finance · Dec 28, 17:31

**「Background」** The Iran war that began in late February largely blocked the Strait of Hormuz, a route carrying more than 20% of world oil trade, and CNBC said U.S. gasoline rose to $3.98 a gallon by late March from $2.98 in late February.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Iran_war_fuel_crisis">2026 Iran war fuel crisis - Wikipedia</a></li>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#US equities`, `#AI investment`, `#Federal Reserve`, `#Oil markets`, `#Bitcoin`

---

## World News

<a id="item-world-news-1"></a>
### [Cuba Cuts US Ties After Air Strike, Vows No Concessions](https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail?traffic_source=rss) ⭐️ 9.0/10

Cuba has cut diplomatic ties with the United States following a US air strike, with President Miguel Díaz-Canel saying his government will not make concessions under pressure. Foreign Minister Bruno Rodríguez also said Cuba's leaders will not leave the island.

rss · Al Jazeera · Dec 29, 00:00

**「Background」** The US attack on December 28 targeted Cuban military facilities and naval shipyards in Havana Harbor \(tool-1-1\). Díaz-Canel said one person was injured in what he called a "limited but completely unjustified" attack and vowed a forceful response to any further aggression \(tool-1-2\). Alongside cutting diplomatic relations, Foreign Minister Bruno Rodríguez announced that Cuba was halting cooperation on deportations from the United States \(tool-1-3\).

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks">Cuba cuts diplomatic ties with US after attack, vows to... | Al Jazeera</a></li>
<li><a href="https://news.antiwar.com/2026/12/28/cuba-cuts-diplomatic-ties-with-us-suspends-deportation-flights-in-response-to-us-airstrikes/">Cuba Cuts Diplomatic Ties With US , Suspends Deportation Flights in...</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#Military conflict`, `#Diplomacy`, `#Geopolitics`

---

<a id="item-world-news-2"></a>
### [Thousands flee Sudan-Ethiopia border fighting as UN warns of escalation](https://www.aljazeera.com/news/2026/12/29/thousands-flee-sudan-border-fighting-as-ethiopia-tensions-rise?traffic_source=rss) ⭐️ 7.0/10

Thousands of people are fleeing fighting along Sudan's border with Ethiopia as tensions between the two countries rise, Al Jazeera reported. The UN secretary-general warned of "devastating consequences" if Sudan, Ethiopia and regional powers fail to end hostilities. The report did not provide casualty figures, specific locations or diplomatic details.

rss · Al Jazeera · Dec 29, 02:11

**「Background」** Sudan's civil war, which began in 2023, pits the army against the paramilitary Rapid Support Forces and has spread to the eastern state of Gadarif near the Ethiopian border. On 27 December, Al Jazeera reported thousands fleeing Gallabat as the army and RSF battled near the border, and Sudan declared Ethiopia an "aggressor state" over alleged cross-border attacks.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sudanese_civil_war_%282023%E2%80%93present%29">Sudanese civil war (2023–present) - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/27/thousands-flee-sudans-gallabat-as-army-rsf-battle-near-ethiopia-border">Sudan declares Ethiopia an aggressor state as thousands flee ...</a></li>
<li><a href="https://www.euronews.com/2026/12/27/sudan-declares-ethiopia-an-aggressor-state-over-alleged-cross-border-attacks">Sudan declares Ethiopia an ‘aggressor state’ over alleged... | Euronews</a></li>

</ul>
</details>

**Tags**: `#Sudan conflict`, `#Ethiopia tensions`, `#humanitarian displacement`, `#UN diplomacy`, `#regional security`

---

<a id="item-world-news-3"></a>
### [Gaza war death toll reaches 75,000, Al Jazeera reports](https://www.aljazeera.com/video/newsfeed/2026/12/28/75000-palestinians-killed-in-israels-genocidal-war-on-gaza?traffic_source=rss) ⭐️ 7.0/10

Al Jazeera reports that the death toll in Israel’s war on Gaza has reached 75,000 Palestinians since October 2023, after the killing of Anwar Abu Rayala. The report is a brief casualty update and does not provide a breakdown of the figure or further details of the killing.

rss · Al Jazeera · Dec 28, 21:59

**「Background」** Al Jazeera’s report attributes the 75,000 figure to Gaza’s health ministry, which recorded Abu Rayala as the 75,000th death. A Wikipedia summary of casualty tracking notes that the toll had previously passed 74,000.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Casualties_of_the_Gaza_war">Casualties of the Gaza war - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/israeli-attacks-on-gaza-kill-one-person-as-hospital-generators-fail">Death toll in Israel’s genocidal war on Gaza rises to 75 , 000 | Al Jazeera</a></li>

</ul>
</details>

**Tags**: `#Gaza war`, `#Israel-Palestine`, `#humanitarian crisis`, `#conflict casualties`, `#Al Jazeera`

---

<a id="item-world-news-4"></a>
### [Experts and Democrats Say US Strike on Cuba Violates Law](https://www.aljazeera.com/news/2026/12/28/experts-say-us-strike-on-cuba-violates-domestic-and-international-law?traffic_source=rss) ⭐️ 7.0/10

International law experts and congressional Democrats say a reported US airstrike on Havana Harbor in Cuba on December 28 violated domestic and international law, and Democrats vowed action in response. The supplied report does not detail the strike's scale, casualties, or official confirmation.

rss · Al Jazeera · Dec 28, 20:02

**「Background」** The strike followed a year-long US fuel blockade of Cuba that caused a widespread economic and humanitarian crisis, and it was the most direct US military action against the island since the 1961 Bay of Pigs invasion, according to a Wikipedia account.

**「Impact」** The "Gang of Eight" Democrats said they were not briefed on the strike, and lawmakers from both parties criticized the early-morning attack, setting up a congressional notification and oversight dispute.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/28/cuba-military-strike-us-congress-reaction">‘Gang of eight’ Democrats say they were not briefed on Cuba ...</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#military strike`, `#international law`, `#US Congress`, `#geopolitics`

---

<a id="item-world-news-5"></a>
### [Sudan Declares Ethiopia an Aggressor State Over RSF Attacks](https://www.aljazeera.com/video/newsfeed/2026/12/28/why-is-sudan-accusing-ethiopia-of-supporting-the-rsf?traffic_source=rss) ⭐️ 7.0/10

Sudan has declared Ethiopia an aggressor state, accusing it of facilitating cross-border attacks by the Rapid Support Forces \(RSF\). The item does not specify the evidence behind the accusation or Ethiopia's response.

rss · Al Jazeera · Dec 28, 19:57

**「Background」** The declaration came as fighting between Sudan's army and the RSF escalated near the Ethiopian border, with thousands fleeing Gallabat and residents in Ethiopia's Metema reporting shelling and clashes. Sudan's Foreign Ministry alleged that attacks on parts of Gadarif state were launched from Ethiopian territory and accused Ethiopia of military and logistical support for the RSF.

**「Impact」** Ethiopia has denied that the attacks came from its territory, leaving the two governments in a direct dispute over the facts of the border fighting.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/27/thousands-flee-sudans-gallabat-as-army-rsf-battle-near-ethiopia-border">Sudan declares Ethiopia an aggressor state as... | Al Jazeera</a></li>
<li><a href="https://www.euronews.com/2026/12/27/sudan-declares-ethiopia-an-aggressor-state-over-alleged-cross-border-attacks">Sudan declares Ethiopia an ‘ aggressor state ’ over... | Euronews</a></li>
<li><a href="https://www.rfi.fr/en/africa/20261228-mon-8am-sudan-declares-ethiopia-aggressor-state-calls-for-emergency-un-meetingy">Sudan declares Ethiopia &#x27;aggressor state&#x27;, calls for ... - RFI</a></li>
<li><a href="https://www.reuters.com/world/africa/ethiopia-calls-sudan-border-conflict-alarming-denies-attacks-came-its-territory-2026-12-26/">Ethiopia calls Sudan border conflict alarming, denies ...</a></li>

</ul>
</details>

**Tags**: `#Sudan conflict`, `#Ethiopia`, `#RSF`, `#regional diplomacy`, `#cross-border security`

---

<a id="item-world-news-6"></a>
### [Asian Stocks Rise Despite US Strikes on Cuba](https://www.aljazeera.com/economy/2026/12/29/asias-stock-markets-climb-shrugging-off-us-strikes-on-cuba?traffic_source=rss) ⭐️ 6.0/10

Stock markets in Japan, South Korea, Taiwan and Hong Kong rose on December 29, with investors appearing to look past the market fallout from US strikes on Cuba. The source reports the direction of the moves but gives no index levels, percentage gains or sector detail.

rss · Al Jazeera · Dec 29, 02:30

**「Context」** The US attack on December 28 targeted Cuban military facilities and naval shipyards in Havana Harbor and was part of a 2026 US fuel blockade on Cuba, according to an external account. Al Jazeera's live coverage reported that Havana condemned the strikes as "imperial aggression" and vowed to prevail.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail">US strikes Cuba live: Havana slams imperial aggression... | Al Jazeera</a></li>

</ul>
</details>

**Tags**: `#US-Cuba tensions`, `#global markets`, `#Asia-Pacific equities`, `#geopolitics`

---

<a id="item-world-news-7"></a>
### [Southern Australia warned of catastrophic bushfire risk as fire bans take effect](https://www.aljazeera.com/news/2026/12/29/southern-australia-warned-of-catastrophic-bushfire-risk?traffic_source=rss) ⭐️ 6.0/10

Australian authorities have warned of catastrophic bushfire risk across parts of Victoria and South Australia, with total fire bans in force as heat and strong winds raise the danger. The warning covers a risk forecast, not a reported fire or evacuation.

rss · Al Jazeera · Dec 29, 00:56

**「Background」** Australia's fire danger ratings include a "catastrophic" category, under which the Country Fire Service warns that even well-prepared, well-constructed and defended homes may not be safe and advises residents to leave that night or early the next morning. The CFS issued its fire ban and fire danger rating notice on 28 December, as the Bureau of Meteorology cited hot, windy weather, dry air and high fuel loads.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theguardian.com/environment/2026/dec/29/fire-victoria-south-australia-catastrophic-danger-hot-windy-conditions">Catastrophic fire danger in Victoria and South Australia as...</a></li>
<li><a href="https://cfs.sa.gov.au/news-media/media/media-releases/cfs-fire-ban-and-fire-danger-rating-issued-28-december-2026-at-334-pm/">CFS Fire Ban and Fire Danger Rating issued 28 December 2026 ...</a></li>

</ul>
</details>

**Tags**: `#Australia`, `#bushfires`, `#extreme weather`, `#public safety`

---

<a id="item-world-news-8"></a>
### [British Couple on Hunger Strike in Iran's Evin Prison Appeal for Help](https://www.aljazeera.com/news/2026/12/28/british-couple-imprisoned-in-iran-plead-for-international-help?traffic_source=rss) ⭐️ 6.0/10

Craig and Lindsay Foreman, a British couple imprisoned in Iran's Evin Prison, are on hunger strike and have appealed to governments and international bodies to help secure their release, Al Jazeera reports. The report gives no further details on the strike's duration, their condition, or any official response.

rss · Al Jazeera · Dec 28, 23:34

**「Background」** The couple was detained in January 2025 on espionage charges they deny, and a Tehran Revolutionary Court sentenced them to 10 years in prison on 19 February 2026, according to Wikipedia. The BBC reported that Lindsay Foreman was transferred from Qarchak Prison to Evin after fellow inmates died and hunger strikes occurred.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Detention_of_Craig_and_Lindsay_Foreman">Detention of Craig and Lindsay Foreman - Wikipedia</a></li>
<li><a href="https://www.bbc.com/news/articles/clyznz0g700o">British detainee in Iran moved after prison deaths and hunger strikes</a></li>

</ul>
</details>

**Tags**: `#Iran`, `#United Kingdom`, `#political prisoners`, `#human rights`, `#diplomacy`

---

<a id="item-world-news-9"></a>
### [Gunmen kill at least 21 in Zamfara ahead of election rally](https://www.aljazeera.com/news/2026/12/28/gunmen-kill-at-least-21-in-nigerias-northwest-ahead-of-election-rally?traffic_source=rss) ⭐️ 6.0/10

Gunmen killed at least 21 people in Zamfara State in northwest Nigeria ahead of an election rally, Al Jazeera reported. The outlet described the killings as part of a wave of recent attacks in the state that has killed dozens.

rss · Al Jazeera · Dec 28, 23:01

**「Background」** The attack follows a December 22, 2026, assault just before the general elections in which armed gangs killed at least 24 people and abducted more than 40, including wedding guests, in Zamfara and Niger states, according to Voice of Emirates.

**「Impact」** For voters in Zamfara, the violence adds to a documented threat to participation: a November 2026 Punch report said bandits had threatened to stop the 2027 elections in some communities, and SARI Global's October 2026 security overview ranked Zamfara as Nigeria's most incident-dense state.

<details><summary>References</summary>
<ul>
<li><a href="https://www.voiceofemirates.com/en/news/2026/12/23/gunmen-kill-24-people-and-abduct-more-than-40-including-wedding-guests-in-northern-nigeria/">Gunmen kill 24 and abduct more than 40 in northern Nigeria</a></li>
<li><a href="https://punchng.com/bandits-threaten-to-stop-2027-elections-in-zamfara-communities/">Bandits threaten to stop 2027 elections in Zamfara communities</a></li>

</ul>
</details>

**Tags**: `#Nigeria`, `#Zamfara`, `#election security`, `#armed attacks`, `#West Africa`

---

<a id="item-world-news-10"></a>
### [Trump defends Cuba strikes and invokes Monroe Doctrine](https://www.aljazeera.com/news/2026/12/28/five-key-takeaways-from-donald-trumps-speech-about-the-us-strikes-in-cuba?traffic_source=rss) ⭐️ 6.0/10

Donald Trump gave a speech defending US strikes in Cuba and invoking the Monroe Doctrine to assert regional dominance, according to Al Jazeera. He characterized the strikes as necessary for homeland security. The supplied report provides only a brief summary and does not detail the strikes' scope, casualties, or international reaction.

rss · Al Jazeera · Dec 28, 21:57

**「Background」** The Monroe Doctrine is a US foreign policy position that, as NPR describes, was shaped by James Monroe and Theodore Roosevelt and rationalizes US intervention in Latin America and elsewhere. NPR adds that Trump has brought that idea to a whole new level.

<details><summary>References</summary>
<ul>
<li><a href="https://www.delawarepublic.org/npr-headlines/2026-12-28/trump-invokes-the-monroe-doctrine-to-justify-attacking-cuba-heres-its-history">Trump invokes the Monroe Doctrine to justify attacking Cuba ...</a></li>

</ul>
</details>

**Tags**: `#geopolitics`, `#US foreign policy`, `#Cuba`, `#Monroe Doctrine`, `#military strikes`

---

<a id="item-world-news-11"></a>
### [One Killed, Five Injured in Targeted Attack at California Sikh Temple](https://www.aljazeera.com/news/2026/12/28/six-injured-in-targeted-attack-at-a-sikh-temple-in-california?traffic_source=rss) ⭐️ 6.0/10

One person was killed and five others were injured in what authorities described as a targeted attack at a Sikh temple in French Camp, California, Al Jazeera reported. Authorities said the incident was isolated and that there was no ongoing threat to public safety.

rss · Al Jazeera · Dec 28, 20:28

**「Background」** The attack follows earlier violence against Sikh communities in the United States. The New York Times noted that seven people were killed in a 2012 shooting at a Sikh temple in Oak Creek, Wisconsin, and that two Sikh men were assaulted in California's Central Valley in 2018.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/27/us/california-sikh-temple-shooting-french-camp.html">6 People Are Injured in Shooting at Sikh Temple in California</a></li>

</ul>
</details>

**Tags**: `#United States`, `#gun violence`, `#religious targeting`, `#California`, `#public safety`

---

<a id="item-world-news-12"></a>
### [Thailand’s Supreme Court Suspends 25 Senators in Alleged Vote-Rigging Case](https://www.aljazeera.com/news/2026/12/28/thailands-supreme-court-suspends-25-senators-in-alleged-vote-rigging-case?traffic_source=rss) ⭐️ 6.0/10

Thailand’s Supreme Court suspended 25 senators amid Election Commission allegations that 77 people colluded to buy and rig votes in the 2024 Senate election. The supplied account does not specify how long the suspensions will last or what legal step follows.

rss · Al Jazeera · Dec 28, 18:41

**「Background」** The suspension is an interim measure taken on an Election Commission petition, with a ruling on the allegations still pending, according to a Wikipedia current-events entry.

**「Impact」** The Senate is Thailand’s upper house, with members indirectly elected by candidates from 20 professional and social groups for five-year terms. The suspensions remove 25 sitting senators from legislative duties while they retain their seats pending a verdict; Thai PBS World reported that the 77 people named include 25 serving senators, 36 failed candidates, and one person who has already lost Senate status over a separate false-declaration allegation.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Portal:Current_events">Portal:Current events - Wikipedia</a></li>
<li><a href="https://en.wikipedia.org/wiki/Senate_of_Thailand">Senate of Thailand - Wikipedia</a></li>
<li><a href="https://www.thaipbsworld.com/politics/574920">25 sitting senators suspended over Senate ... | Thai PBS World</a></li>
<li><a href="https://nypost.com/2026/12/28/world-news/thai-court-suspends-25-senators-in-vote-manipulation-case/">Thai court suspends 25 senators in vote manipulation case</a></li>

</ul>
</details>

**Tags**: `#Thailand politics`, `#election integrity`, `#judiciary`, `#Southeast Asia`, `#corruption allegations`

---
{% endraw %}
