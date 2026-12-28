---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 69 items, 18 important content pieces were selected

---

**Technology News**
1. [OpenSSH 10.7 ships security fixes and initial post-quantum response](#item-tech-news-1) ⭐️ 8.0/10
2. [Cacti 1.2.0–1.2.31 auth bypass allows admin creation on some nginx setups](#item-tech-news-2) ⭐️ 8.0/10
3. [Anthropic confirms and shuts down Claude Desktop device-check test](#item-tech-news-3) ⭐️ 7.0/10
4. [JSON Huang: parsing JSON on GPUs with prefix scans](#item-tech-news-4) ⭐️ 7.0/10
5. [Ansible Galaxy down over 24 hours after security incident](#item-tech-news-5) ⭐️ 7.0/10
6. [China reports Windows trojan stealing AI coding credentials, mining crypto](#item-tech-news-6) ⭐️ 7.0/10
7. [China Submits First AI Law Draft for Initial Review](#item-tech-news-7) ⭐️ 7.0/10

**Technology Blog**
1. [How vLLM Ascend Became a Native Hardware Plugin](#item-tech-blog-1) ⭐️ 8.0/10

**Financial News**
1. [CNBC review: 2026 markets hit by AI swings, oil disruption and Fed hikes](#item-finance-news-1) ⭐️ 8.0/10
2. [Trump won't sign chip export control bill, which becomes law without his signature](#item-finance-news-2) ⭐️ 7.0/10

**World News**
1. [Cuba Cuts US Diplomatic Ties After Havana Attack](#item-world-news-1) ⭐️ 8.0/10
2. [US strikes on Cuba followed months of oil blockades, Trump warnings](#item-world-news-2) ⭐️ 7.0/10
3. [Officials Condemn US Strikes on Cuba as Sovereignty Violation](#item-world-news-3) ⭐️ 7.0/10
4. [Cuban officials denounce US strike, assert military readiness](#item-world-news-4) ⭐️ 6.0/10
5. [Protesters demolish Awami League office in Dhaka](#item-world-news-5) ⭐️ 6.0/10
6. [Bangladesh Denies Sheikh Hasina Entry on First Return Attempt Since 2024](#item-world-news-6) ⭐️ 6.0/10
7. [China Warns of Countermeasures Over Proposed US AI Chip Restrictions](#item-world-news-7) ⭐️ 6.0/10
8. [Kremlin Condemns US Strikes on Cuba as ‘Unprecedented’ and ‘Unprovoked’](#item-world-news-8) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 ships security fixes and initial post-quantum response](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 is available for SSH operators and security engineers with what the release notes call an unprecedented number of bug fixes, some with security impact, plus an initial response to uncertainty around classical finite-field and 256-bit elliptic-curve cryptography. The project says more changes were committed in the 2.5 months between 10.6 and 10.7 than in all of 2025. The supplied excerpt does not detail the post-quantum mechanisms or the full fix list, so the cryptographic scope remains unspecified.

hackernews · hellcow · Dec 28, 13:41 · [Discussion](https://news.ycombinator.com/item?id=51087429)

**「Background」** OpenSSH is a complete SSH protocol 2.0 implementation with sftp client and server support, and its release notes say the team has recently received many security bug reports, many of them findings from AI models or made with AI assistance.

**「Impact」** Operators upgrading from 10.6 should review the release notes before rollout because the project says some fixes have security impact and commenters flag the removal of compression as a compatibility concern.

**「Community discussion」** Commenters noted that 10.7 still lacks Ed448 in classic and hybrid modes, asked whether a return to ECDSA reintroduces nonce-reuse risk and what operational guidance such as virtio-rng applies, and called compression removal disruptive. Another pointed to Ubuntu's post-quantum PPA and an openssh-pq package still at 10.6p2.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">OpenSSH: Release Notes</a></li>

</ul>
</details>

**Tags**: `#OpenSSH`, `#cryptography`, `#security`, `#post-quantum cryptography`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Cacti 1.2.0–1.2.31 auth bypass allows admin creation on some nginx setups](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti versions 1.2.0 through 1.2.31 are vulnerable to an unauthenticated authentication bypass that lets an attacker create a permanent administrator account when nginx forwards requests to PHP-FPM without first checking whether the requested file exists. The flaw is rated CVSS 9.8 and tracked as GHSA-qpc4-4j9q-wc9g; no fixed release or CVE number is available, and public proof-of-concept code exists. Researchers reproduced the issue in a lab and identified three configurations that block the attack, while no in-the-wild exploitation has been confirmed.

telegram · zaihuapd · Dec 28, 13:57

**「Background」** The bypass depends on how nginx hands requests to PHP-FPM: the affected setup forwards requests without first checking whether the requested file exists. The Cacti security advisory GHSA-qpc4-4j9q-wc9g documents the unauthenticated administrator-account creation issue for affected nginx and PHP-FPM deployments.

**「Impact」** Until a fix is available, administrators should restrict access to Cacti, add a file-existence check to PHP locations or set cgi.fix\_pathinfo=0, and audit existing accounts and SNMP strings for unauthorized changes.

<details><summary>References</summary>
<ul>
<li><a href="https://ethiack.com/info-hub/cve-explained/ghsa-qpc4-4j9q-wc9g">GHSA-qpc4-4j9q-wc9g (Cacti auth bypass) explained | Ethiack</a></li>
<li><a href="https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g">Cacti 1.2.31 and develop: a stranger without a login creates ...</a></li>

</ul>
</details>

**Tags**: `#security vulnerability`, `#Cacti`, `#nginx`, `#PHP-FPM`, `#authentication bypass`

---

<a id="item-tech-news-3"></a>
### [Anthropic confirms and shuts down Claude Desktop device-check test](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic has acknowledged a device-check test in Claude Desktop and says it has been shut down, after reports that the Windows app's Umber Finch module ran 153 system queries and built a 136-field report. The reported fields include hardware identifiers, system language and time zone, proxy and listening ports, Secure Boot and TPM status, VM indicators, and keyboard/mouse activity; the module also checked port 7890 for proxy software such as Clash. Anthropic said the test targeted some accounts to identify account farms and resale of Claude access, did not read chat content, and would explain any future anti-abuse use. A separate Claude Code CLI collection path reportedly includes account ID, working directory, and Git branch, while the "trojan" characterization remains unverified.

hackernews · stefan\_ · Dec 28, 02:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Background」** The findings were attributed to a LiteLoaderCC report, which described an encrypted device-checking module codenamed Umber Finch in Claude Desktop.

**「Impact」** Users who need to audit Claude Desktop's network behavior face a concrete limitation: according to a community description, the module's report was encrypted and the decryption key was released only after a server-side gate, so inspecting traffic would not reveal the payload.

**「Community Discussion」** Commenters focused on the encrypted, server-gated design: one described a 255 KB binary with no local decryption key and an encrypted report, while another argued that account farms are a real abuse problem that can justify anti-abuse checks. One commenter asked whether the module was an actual keylogger, but no commenter supplied confirmation.

<details><summary>References</summary>
<ul>
<li><a href="https://www.indiatoday.in/technology/news/story/anthropic-caught-secretly-checking-130-pc-details-on-claude-desktop-and-now-turns-it-off-3069816-2026-12-28">Anthropic caught secretly checking 130 PC details on Claude ...</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#privacy`, `#Claude Desktop`, `#encrypted binaries`, `#software supply chain`

---

<a id="item-tech-news-4"></a>
### [JSON Huang: parsing JSON on GPUs with prefix scans](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

JSON Huang is a newly published algorithm for parsing JSON on GPUs, presented with the author's open-source \`pleasant\` project. The author says he is working locally to make the parser outperform simdjson in raw throughput and energy efficiency, using \`graph.profile\(\)\` to inspect GPU time per stage, but no benchmark results are included in the discussion. The material is aimed at developers evaluating GPU-accelerated parsing rather than a shipped performance claim.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** JSON Huang is described as a six-step method that turns a byte sequence into a flat tape of JSON tokens, implemented with \`pleasant\`, an Apache-2.0 Rust library for iterator-style GPU computing \(crate version 0.1.1 at the time of the report\). The approach recasts sequential JSON parsing as a prefix scan using monoids and Brent-Kung scans, and the post is the first part of a planned series by \`pleasant\`'s author.

**「Impact」** For developers evaluating the approach, the practical threshold is document size and batching: commenters argue small documents are unlikely to benefit because transfer and scheduling overhead can consume the gains, while large files or batches may be more suitable if results remain on the GPU.

**「Community discussion」** Commenters debated whether GPU parsing pays off: one reported that StringZilla v6's release candidate has SIMD CPU and GPU backends for NVIDIA, AMD, and Apple GPUs and that he uses them in UStore to stage JSON documents for analytics, while others cited GPU memory-bandwidth limits and scheduling delays as bottlenecks.

<details><summary>References</summary>
<ul>
<li><a href="https://xerj.org/rust/json-huang-gpu-json-parsing-pleasant">JSON Huang: GPU JSON Parsing with pleasant 0.1.1 - xerj.org</a></li>
<li><a href="https://dev.to/korayyalcin/json-huang-turns-a-sequential-json-parser-into-a-prefix-scan-the-speed-question-is-still-open-2l5j">JSON Huang Turns a Sequential JSON Parser Into a Prefix Scan ...</a></li>
<li><a href="https://www.startuphub.ai/ai-news/technology/2026/a-rust-library-takes-json-parsing-to-the-gpu">A Rust library takes JSON parsing to the GPU | StartupHub.ai</a></li>

</ul>
</details>

**Tags**: `#GPU computing`, `#JSON parsing`, `#algorithms`, `#performance optimization`, `#open source`

---

<a id="item-tech-news-5"></a>
### [Ansible Galaxy down over 24 hours after security incident](https://status.ansible.community/) ⭐️ 7.0/10

Ansible Galaxy, the free community site for Ansible automations, has been down for more than 24 hours after the Ansible Community Team confirmed a security incident. The team said incident response procedures were activated and containment measures taken, but it has not published a recovery ETA or detailed what was affected. The outage leaves users without the normal Galaxy service while the investigation continues.

hackernews · geerlingguy · Dec 28, 00:46 · [Discussion](https://news.ycombinator.com/item?id=51079983)

**「Background」** Ansible Galaxy is the community site where Ansible users share and download automation content. A third-party uptime tracker recorded galaxy.ansible.com as down from 16:27 UTC on Dec. 26, consistent with the reported outage.

**「Impact」** The outage blocks normal dependency downloads from galaxy.ansible.com, and no official recovery timeline has been given; commenter geerlingguy suggested alai as a temporary alternative, saying it is maintained by an Ansible core maintainer.

**「Community discussion」** A former Ansible Galaxy tech lead said the outage was unusual because the team previously had holiday on-call coverage, though he did not know whether policy had changed since he left Red Hat in July 2025; he noted Red Hat's company-wide shutdown from Dec. 23 through New Year's. Another commenter argued that taking a widely used automation platform offline during a security incident is preferable to continuing service, while saying more communication would help.

<details><summary>References</summary>
<ul>
<li><a href="https://exit1.dev/status/galaxy.ansible.com">Is galaxy . ansible . com Down ? galaxy . ansible . com Status... | exit1.dev</a></li>

</ul>
</details>

**Tags**: `#Ansible Galaxy`, `#security incident`, `#service outage`, `#open source infrastructure`, `#DevOps`

---

<a id="item-tech-news-6"></a>
### [China reports Windows trojan stealing AI coding credentials, mining crypto](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

China's National Computer Virus Emergency Response Center and other institutions reported a Windows trojan targeting AI development environments. According to the technical analysis, the malware disguises itself as a Windows system service, uses delayed sleep and anti-debugging to evade detection, runs seven mining programs for more than 30 cryptocurrencies, and steals saved credentials from Claude Code, Cursor IDE, Telegram, Discord and 18 browsers. The report warns that the activity can expose sensitive information and cause financial loss.

telegram · zaihuapd · Dec 28, 06:00

**「Why it matters」** AI coding assistants and messaging apps commonly keep login tokens on the local machine so users do not need to reauthenticate for every session, making those stored credentials a target for infostealer malware. A prior report described Claude sessions being stolen by common infostealers and Anthropic forcing logouts of affected accounts.

**「Exposure and response」** For Windows developers using these tools, the reported credential theft means saved AI-assistant, messaging and browser logins may need to be rotated after a suspected infection, while hijacked CPU and GPU capacity can consume local resources and increase costs.

<details><summary>References</summary>
<ul>
<li><a href="https://ip.net.coffee/claude/news/20260831b.html">Claude 会话遭 窃 密 木 马 盗用，Anthropic 强制 登 出受影响账号</a></li>

</ul>
</details>

**Tags**: `#security`, `#malware`, `#AI development tools`, `#credential theft`, `#cryptomining`

---

<a id="item-tech-news-7"></a>
### [China Submits First AI Law Draft for Initial Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

China submitted its first comprehensive AI law draft to the NPC Standing Committee for initial review on December 28. The draft has 6 chapters and 81 articles covering AI development, governance and international cooperation, while leaving institutional space for sector-specific applications. It proposes a coordination mechanism, full-lifecycle safety risk prevention, tiered and classified governance, a dynamically adaptive regulatory system, and legal liability for safety failures that cause risk or serious consequences. Because this is only the first reading, the final scope and obligations remain uncertain.

telegram · zaihuapd · Dec 28, 08:18

**「Background」** Chinese media describe the draft as the country's first foundational, comprehensive AI legislation to enter legislative review, spanning innovation, industry applications, safety governance and international cooperation. It has only been submitted for initial review and is not yet enacted.

**「Impact」** AI developers and deployers would face obligations under the proposed tiered and classified governance and full-lifecycle safety risk prevention system, with legal liability for failures that create safety risks or serious consequences. Because the text is at first reading, companies should treat the classification criteria and compliance duties as provisional until the final law is adopted.

<details><summary>References</summary>
<ul>
<li><a href="https://t.me/linux_do_channel/620367">LINUX DO Channel – Telegram</a></li>

</ul>
</details>

**Tags**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`, `#tech industry`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [How vLLM Ascend Became a Native Hardware Plugin](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 8.0/10

rss · vLLM Blog · Dec 28, 00:00

**「Background」** vLLM Ascend set out to run Ascend NPUs natively without maintaining a lagging vendor fork or scattering device branches through vLLM core. After proving an out-of-tree plugin could boot, the team faced a harder problem: accelerating frontier models and hardware-specific kernels without duplicating upstream code or breaking as vLLM changed.

**「Solution」** The team's answer was to push extension points deeper into vLLM while keeping Ascend-specific runtime, kernels, and model definitions in vllm-ascend. Platform and general plugin entry points handle lazy NPU discovery and per-process setup; CustomOp.register\_oot swaps operator classes at construction for RoPE, quantized Linear, and shared multimodal attention; PluggableLayer fuses composite blocks such as DeepSeek/Kimi MLA; and the Triton Dispatcher rebinds non-module kernels by identity. For KV cache, pluggable dtype handlers, heterogeneous KVCacheSpec descriptors, and AscendKVCacheConfigBuilder let Ascend express FRACTAL\_NZ layouts, sparse indexer caches, and host/device placement without patching the core allocator. Static graph replay uses BreakableACLGraphWrapper and in-place UpdatableGraph updates, while temporary Day-0 patches are confined to vllm\_ascend/patch/ with documented retirement plans. To stay aligned, the team runs static interface analysis on upstream PRs and dual-baseline CI against both a pinned release and verified main.

**「Takeaway」** The broader lesson is that a hardware backend can ship Day-0 optimizations without becoming a fork if it combines narrow, upstream-owned hooks with disciplined patch governance and compatibility testing. The remaining open problem is expressing data-readiness and synchronization contracts for Model Runner V2.

**Tags**: `#vLLM`, `#hardware plugins`, `#Ascend NPU`, `#KV cache`, `#inference systems`

---

## Financial News

<a id="item-finance-news-1"></a>
### [CNBC review: 2026 markets hit by AI swings, oil disruption and Fed hikes](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC's year-end review said 2026 markets were shaped by an AI-led rally and correction, an Iran-war oil disruption and the Federal Reserve's return to rate hikes, which lifted its benchmark rate to a range of 4.00% to 4.25%.

rss · CNBC Finance · Dec 28, 16:16

**「Background」** The September increase was the Fed's first since 2023, and Chair Kevin Warsh said in December that inflation was too high and that bringing it down was the central bank's job.

**「Impact」** U.S. gasoline prices were $3.35 a gallon by Christmas Eve, 50 cents higher than a year earlier, according to AAA, leaving drivers with a higher fuel bill.

<details><summary>References</summary>
<ul>
<li><a href="https://www.reuters.com/business/fed-poised-unveil-rate-hike-updated-policymaker-projections-2026-12-09/">Fed raises rates, sees more hikes coming; Warsh says ...</a></li>

</ul>
</details>

**Tags**: `#Federal Reserve`, `#Oil markets`, `#AI stocks`, `#S&P 500`, `#Bitcoin`

---

<a id="item-finance-news-2"></a>
### [Trump won't sign chip export control bill, which becomes law without his signature](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

President Trump said he will not sign the Export Controls Modernization Act of 2026, calling it unnecessary and harmful to U.S.-China relations, but he will not veto it, so it becomes law without his signature, according to a Telegram post summarizing the bill. The post gives Jan. 1, 2027, as the effective date and says the law would write chip performance limits into statute while extending controls to remote computing and AI model distillation.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** The bill passed the Senate unanimously and the House by 331-0 before going to Trump, and it would replace some Commerce Department administrative rules with statutory chip-performance limits, according to Al Jazeera and the post.

**「Impact」** ASML, which supplies the lithography machines used to make advanced AI chips, is among the companies most exposed to the new export restrictions, according to NBC News.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/21/us-house-votes-to-tighten-ai-chip-exports-to-china-amid-nvidia-scandal">US House votes to tighten AI chip exports to China amid Nvidia scandal</a></li>
<li><a href="https://www.nbcnews.com/business/markets/export-controls-nvidia-asml-trump-stocks-rcna615947">New export controls put global AI chip industry on edge</a></li>

</ul>
</details>

**Tags**: `#美国出口管制`, `#半导体`, `#AI芯片`, `#英伟达`, `#立法`

---

## World News

<a id="item-world-news-1"></a>
### [Cuba Cuts US Diplomatic Ties After Havana Attack](https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks?traffic_source=rss) ⭐️ 8.0/10

Cuba has reportedly cut diplomatic ties with the United States after an attack on Havana that injured one person. President Miguel Díaz-Canel called the US attack "completely unjustified" and vowed a forceful response.

rss · Al Jazeera · Dec 28, 13:03

**「Background」** The rupture followed a US strike on Havana that President Donald Trump defended at a Mar-a-Lago press conference, saying Cuba posed a "direct threat." The Guardian reported that the operation hit a military facility and a naval shipyard in the Port of Havana and destroyed offensive drones.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/28/cuba-strike-attack-us-trump-administration-live-updates">Trump claims Cuba posed ‘direct threat’ to US as he defends attack ...</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#United States`, `#Diplomacy`, `#Geopolitics`, `#Conflict`

---

<a id="item-world-news-2"></a>
### [US strikes on Cuba followed months of oil blockades, Trump warnings](https://www.aljazeera.com/news/2026/12/28/how-months-of-oil-blockades-rhetoric-preceded-the-us-strikes-on-cuba?traffic_source=rss) ⭐️ 7.0/10

Al Jazeera reports that US strikes on Cuba were preceded by months of oil blockades and repeated warnings from President Trump, who called Cuba a "failed state" and hinted at military action throughout 2026. The supplied text provides no confirmation of the strikes, dates, targets, casualties, or official responses.

rss · Al Jazeera · Dec 28, 14:33

**「Background」** External reporting says Trump announced that the US had struck military facilities in Cuba and warned of further military action. It also says tensions intensified in 2026 after the US cut off Cuba's fuel supply, with a year-long oil blockade pushing Cuba into an economic crisis and prompting foreign investors to flee amid a collapse in tourism. A US warship was reported near Cuba in late December after Trump's latest threat, as Cubans faced water-service interruptions and blackouts.

<details><summary>References</summary>
<ul>
<li><a href="https://cyprus-mail.com/2026/12/28/trump-announces-strikes-on-cuba-and-warns-of-further-military-action">US strikes on Cuba</a></li>
<li><a href="https://english.alarabiya.net/News/world/2026/12/28/trump-announces-us-strike-on-cuba-warns-of-more-powerful-attack-if-it-retaliates">Trump announces US strike on Cuba , warns of more powerful attack...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/26/us-warship-seen-near-cuba-after-trumps-latest-threat-what-we-know-so-far">US warship seen near Cuba after Trump ’s latest threat... | Al Jazeera</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#Military strikes`, `#Oil blockades`, `#Geopolitics`, `#Trump administration`

---

<a id="item-world-news-3"></a>
### [Officials Condemn US Strikes on Cuba as Sovereignty Violation](https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba?traffic_source=rss) ⭐️ 7.0/10

Al Jazeera reports that several officials condemned US strikes on Cuba as a violation of international law and an attack on Cuban sovereignty. The report does not identify the officials, the scale of the strikes, or any casualties.

rss · Al Jazeera · Dec 28, 11:43

**「Background」** Euronews reported that the strike was ordered by US President Donald Trump and drew condemnation from Russia, Europe and Latin America. CNN reported that Russia, China and Iran condemned the attack, while some US allies also questioned its legality under international law.

<details><summary>References</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/28/international-condemnation-of-trumps-attack-on-cuba-grows-as-eu-stays-silent">International condemnation of Trump&#x27;s attack on Cuba ... | Euronews</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#military conflict`, `#international law`, `#diplomacy`, `#Latin America`

---

<a id="item-world-news-4"></a>
### [Cuban officials denounce US strike, assert military readiness](https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know?traffic_source=rss) ⭐️ 6.0/10

Cuban officials denounced a US strike as unjustified and asserted that their military was ready to repel aggression and defend sovereignty, according to Al Jazeera. The report provides no verified details on the strike itself—no US confirmation, target, location, casualties, timing, or stated rationale—so the event remains unconfirmed in the supplied material.

rss · Al Jazeera · Dec 28, 15:22

**「Background」** USA TODAY reports that the strikes come as Washington and Havana have failed to make progress on US demands that Cuba change its political and economic system.

<details><summary>References</summary>
<ul>
<li><a href="https://www.usatoday.com/story/news/world/2026/12/28/us-cuba-strikes/90097604007/">Did the US strike Cuba? What we know - USA TODAY</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#military strike`, `#geopolitics`, `#Latin America`, `#breaking news`

---

<a id="item-world-news-5"></a>
### [Protesters demolish Awami League office in Dhaka](https://www.aljazeera.com/video/newsfeed/2026/12/28/protesters-demolish-party-office-of-ousted-bangladeshi-pm-sheikh-hasina?traffic_source=rss) ⭐️ 6.0/10

Protesters used an excavator to demolish an Awami League office in Dhaka, according to Al Jazeera. The report frames the demolition as a follow-up to the ouster of former Bangladeshi Prime Minister Sheikh Hasina. The brief video report provides no casualty figures, arrests, or official response.

rss · Al Jazeera · Dec 28, 14:11

**「Background」** The demolition follows the July Uprising that ousted Hasina; in her first public statement since leaving power, she called for an investigation into deaths during the protests and said the police and the Awami League were victims of "terrorist aggression." Separate reports said tensions had escalated over her attempt to return and that the National Citizen Party staged a symbolic hanging of her as bulldozers targeted the party headquarters.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/July_Uprising">July Uprising - Wikipedia</a></li>
<li><a href="https://www.ndtv.com/world-news/sheikh-hasinas-party-headquarters-in-dhaka-bulldozed-then-set-on-fire-12523071">Sheikh Hasina, Awami League Hasina Homecoming: Sheikh Hasina ...</a></li>
<li><a href="https://www.deccanchronicle.com/world/asia/ncp-stages-hasina-hanging-protest-in-dhaka-as-bulldozers-target-awami-league-hq-2018115">NCP Stages Hasina Hanging Protest in Dhaka, HQ Demolished</a></li>

</ul>
</details>

**Tags**: `#Bangladesh`, `#Sheikh Hasina`, `#Awami League`, `#Political unrest`, `#South Asia`

---

<a id="item-world-news-6"></a>
### [Bangladesh Denies Sheikh Hasina Entry on First Return Attempt Since 2024](https://www.aljazeera.com/news/2026/12/28/sheikh-hasina-denied-entry-into-bangladesh-in-first-attempt-since-2024-exile?traffic_source=rss) ⭐️ 6.0/10

Bangladesh refused entry to exiled former Prime Minister Sheikh Hasina on her first attempted return since 2024, Al Jazeera reported. Hasina, who faces a death sentence, said she would try again next month.

rss · Al Jazeera · Dec 28, 14:06

**「Background」** Hasina served as Bangladesh's prime minister from 1996 to 2001 and again from 2009 until she resigned in 2024, after which she fled to India following a student-led revolution, according to Wikipedia and The New York Times.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Sheikh_Hasina">Sheikh Hasina - Wikipedia</a></li>
<li><a href="https://www.nytimes.com/2026/12/28/world/asia/bangladesh-sheikh-hasina-prime-minister-return.html">Bangladesh ’s Former Leader Sheikh Hasina Attempts Return From...</a></li>

</ul>
</details>

**Tags**: `#Bangladesh politics`, `#Sheikh Hasina`, `#exile`, `#South Asia`

---

<a id="item-world-news-7"></a>
### [China Warns of Countermeasures Over Proposed US AI Chip Restrictions](https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions?traffic_source=rss) ⭐️ 6.0/10

China has warned of "resolute countermeasures" if the United States implements proposed restrictions on AI chip exports. The warning concerns proposed restrictions rather than a confirmed policy change, and the available source gives no details on their scope, timing, or likely impact.

rss · Al Jazeera · Dec 28, 13:11

**「Background」** The warning comes amid existing US export restrictions that already bar China from directly receiving the world's most cutting-edge AI chips, according to NPR. The proposed law would add to those restrictions; the House approved the Export Controls Modernization Act 331-0 and sent it to President Trump after the Senate gave unanimous consent, the New York Post reported.

**「Impact」** For Chinese organizations, enactment would limit access to the most advanced American AI compute, the stated aim of the Senate-passed measures, according to CNBC.

<details><summary>References</summary>
<ul>
<li><a href="https://www.npr.org/2026/12/22/g-s1-160810/china-warns-of-countermeasures-if-u-s-enacts-congress-ai-export-controls">China warns of countermeasures if U . S . enacts Congress&#x27; AI export ...</a></li>
<li><a href="https://nypost.com/2026/12/22/us-news/china-warns-us-of-countermeasures-after-congress-passes-new-ai-export-restrictions/">China warns US of &#x27; countermeasures &#x27; after Congress passes new AI ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html">Senate approves AI chip export control bills amid Nvidia ...</a></li>

</ul>
</details>

**Tags**: `#US-China relations`, `#AI chips`, `#export controls`, `#technology policy`, `#geopolitics`

---

<a id="item-world-news-8"></a>
### [Kremlin Condemns US Strikes on Cuba as ‘Unprecedented’ and ‘Unprovoked’](https://www.aljazeera.com/video/newsfeed/2026/12/28/kremlin-condemns-us-strike-on-cuba-calling-it?traffic_source=rss) ⭐️ 6.0/10

Kremlin aide Yuri Ushakov condemned the US strikes on Cuba as “unprecedented” and “unprovoked,” Al Jazeera reported. The short video newsfeed item offered no further details on the strikes’ scope or casualties.

rss · Al Jazeera · Dec 28, 11:00

**「Background」** The remarks followed US strikes on Cuba on December 28, 2026: President Donald Trump said the United States attacked Cuba, and Defense Secretary Pete Hegseth said F-35 stealth jets carried out the strikes, according to Al Jazeera and CNN. Al Jazeera reported photos of rubble at Havana’s Shipyard, a military-industrial complex, while CNN reported smoke rising from a warehouse at a Cuban navy base in Havana.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba">US strikes Cuba live: Trump hails Havana port attack as... | Al Jazeera</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">What we know about the US strikes on Cuba | CNN Politics</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#Russia diplomacy`, `#military strike`, `#geopolitics`, `#international condemnation`

---
{% endraw %}
