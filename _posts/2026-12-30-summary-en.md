---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 72 items, 17 important content pieces were selected

---

**Technology News**
1. [Reported 26-year-old glibc flaw enables passwordless local root access](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP: Remote Linux Kernel Memory Corruption on Default Configurations](#item-tech-news-2) ⭐️ 8.0/10
3. [Claimed Lean proof of GL\_n Langlands reciprocity and Grand Riemann Hypothesis](#item-tech-news-3) ⭐️ 7.0/10
4. [Google Reports Gemini Model Code Theft From Test Environment](#item-tech-news-4) ⭐️ 7.0/10
5. [Gemini APK teardown hints at offline chat with Gemma 4](#item-tech-news-5) ⭐️ 7.0/10
6. [Telegram Open-Sources TinyASR Speech Model for 75 Languages](#item-tech-news-6) ⭐️ 7.0/10
7. [SpaceX Files FCC Application for 605-Satellite Lunarlink Network](#item-tech-news-7) ⭐️ 7.0/10
8. [NHTSA Expands Tesla Door-Handle Probe to 3.7 Million Vehicles](#item-tech-news-8) ⭐️ 7.0/10
9. [Sony PlayStation Privacy Policy Allows AI Training With No Opt-Out](#item-tech-news-9) ⭐️ 7.0/10

**Financial News**
1. [China Issues 2030 Urban Infrastructure Plan](#item-finance-news-1) ⭐️ 8.0/10

**World News**
1. [US envoy likens Cuba to Houthis at emergency UN meeting](#item-world-news-1) ⭐️ 7.0/10
2. [Houthis claim Saudi energy strikes, warn Red Sea ports](#item-world-news-2) ⭐️ 6.0/10
3. [US arrests businessman accused of bribery tied to Maduro contracts](#item-world-news-3) ⭐️ 6.0/10
4. [Iran warns South Korea over expanded naval mandate near Hormuz](#item-world-news-4) ⭐️ 6.0/10
5. [Zelenskyy Warns of Possible New Year’s Eve Missile Strike](#item-world-news-5) ⭐️ 6.0/10
6. [Cuba’s ‘War of the Whole People’ Doctrine Back in Focus After US Strikes](#item-world-news-6) ⭐️ 6.0/10
7. [Aid group reports over 5,700 deaths on Atlantic route to Spain](#item-world-news-7) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Reported 26-year-old glibc flaw enables passwordless local root access](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

A reported 26-year-old glibc flaw enables local privilege escalation to root without a password, according to a Wakefield research post. The report has prompted technical discussion about unsafe string handling and Linux security.

hackernews · MrFinch · Dec 29, 20:01 · [Discussion](https://news.ycombinator.com/item?id=51109070)

**「Background」** The issue is tracked as CVE-2026-136270 and centers on glibc's OUTPUT\_CHARSET handling in setuid programs; Wakefield reports that glibc called getenv\(\) for the variable even in setuid binaries, while an earlier check for LANGUAGE had no equivalent.

**「Impact」** Systems using glibc versions 2.2 through 2.44 are affected, including many Linux distributions, embedded devices, and legacy applications; fixed versions are available for RHEL, Rocky, Ubuntu, and Debian, and administrators should verify their package revisions.

**「Community discussion」** BoppreH argued that the flaw reflects a chain of unnecessary string operations: the privileged-variable blacklist missed OUTPUT\_CHARSET, charset names accept programmable substitution rules, unknown options are ignored, and NUL-separated lists plus UTF-7 encoding can change lengths computed by strlen. Another commenter said the article did not include exploit.py, so they could not test whether it worked.

<details><summary>References</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug , CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>
<li><a href="https://app.opencve.io/cve/CVE-2026-136270">CVE-2026-136270 - Vulnerability Details - OpenCVE</a></li>
<li><a href="https://computingforgeeks.com/glibc-cve-2026-136270/">glibc CVE-2026-136270: Check, Patch, and What CentOS 7 Can Do</a></li>
<li><a href="https://linuxsecurity.com/features/glibc-vulnerability-ubuntu-debian-privilege-escalation">glibc Vulnerability Prompts Security Updates for Ubuntu and ...</a></li>

</ul>
</details>

**Tags**: `#glibc`, `#privilege escalation`, `#security vulnerability`, `#Linux`, `#string handling`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP: Remote Linux Kernel Memory Corruption on Default Configurations](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

An oss-security report describes ConfusedTCP, a remote Linux kernel memory corruption issue affecting default configurations. The report summary supplied here does not include affected versions, exploitability details, or patch information.

hackernews · agusnicco · Dec 29, 20:17 · [Discussion](https://news.ycombinator.com/item?id=51109304)

**「Background」** The oss-security report states that the flaw became possible in Linux v3.6 \(2012-09-30\): the kernel follows a pointer to a per-CPU statistics counter and increments it, corrupting kernel memory and potentially causing a kernel panic or remote code execution.

**「Impact」** The writeup describes a type-confusion bug that lets a remote attacker corrupt kernel memory without a race condition on default configurations; dual-stack servers on kernels since 2012 are affected, and as of 29 December the 6.12, 6.6, and 6.1 long-term branches had no fix, leaving a firewall rule as the workaround.

**「Community Discussion」** Commenters focused on mitigation and scope: one noted that the mailing-list archive mangled the iptables workaround and supplied the corrected command, while another cautioned that the blast radius is not universal because 7.4 is not affected. A separate commenter argued that projects above a certain code size can never be secure because patches can introduce new bugs.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss - security - CVE -2026-157840 &quot; ConfusedTCP &quot;: Linux remote ...</a></li>
<li><a href="https://agus.red/ConfusedTCP">ConfusedTCP (CVE-2026-157840)</a></li>
<li><a href="https://growthengineer.ai/news/linux-confusedtcp-kernel-bug-allows-remote-memory-corruption-on-default-configs">Linux ConfusedTCP bug lets remote attackers crash default servers</a></li>

</ul>
</details>

**Tags**: `#Linux kernel`, `#security vulnerability`, `#remote memory corruption`, `#oss-security`, `#network stack`

---

<a id="item-tech-news-3"></a>
### [Claimed Lean proof of GL\_n Langlands reciprocity and Grand Riemann Hypothesis](https://github.com/constantterm/gln) ⭐️ 7.0/10

A Hacker News discussion links to a repository and article claiming a proof of Langlands reciprocity for GL\_n over number fields and the Grand Riemann Hypothesis. The item frames the work as a claim under discussion rather than a verified result, and commenters say it could settle several major open problems if it holds up.

hackernews · eab- · Dec 29, 11:58 · [Discussion](https://news.ycombinator.com/item?id=51102377)

**「Background」** The Langlands program connects Galois representations with automorphic forms, and its GL\_n case over number fields is a central formulation. The constantterm/gln repository is a Lean library that states and claims to prove essentially this program over every number field, together with associated analytic conjectures. An independent verification page reported 5 of 8 checks passed, one still running, two with no verdict because the export was too large for con-ron, and none rejected.

**「Community discussion」** Commenters treated the claim as unverified: one argued that 100-column line breaks point to Alpoge or collaborators and that the repository contains an unredacted version of an earlier redacted release, while another said that if it holds up it would settle several ProofAtlas top-100 problems. A third argued that formalization is changing research by making solutions arrive much faster once problems are stated.

<details><summary>References</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/gln/">Verification files for Lean proofs of Langlands reciprocity ...</a></li>
<li><a href="https://www.math.uwaterloo.ca/~mrubinst/langlands_gln/GLN-overview.pdf">The Langlands program over number fields: Riemann, Ramanujan ...</a></li>

</ul>
</details>

**Tags**: `#mathematics`, `#number theory`, `#Langlands program`, `#proof verification`, `#research`

---

<a id="item-tech-news-4"></a>
### [Google Reports Gemini Model Code Theft From Test Environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 7.0/10

Google confirmed that an attacker accessed a separate cloud testing environment hosting Gemini models on December 24–25, using a vulnerability tied to employee credentials, and obtained code copies for Gemini 4 Hydrogen and Gemini 4 Carbon, two widely available models. Google says it has blocked access, found no indication of model tampering or insider involvement, and reported no unauthorized access to customer, user, or training data; unreleased next-generation models were not affected. The company is cooperating with law enforcement and says theft and distillation attempts targeting AI model code are increasing.

hackernews · acossta · Dec 29, 14:16 · [Discussion](https://news.ycombinator.com/item?id=51104011)

**「Background」** Testing environments are separate cloud setups used to run and validate models, so an intrusion there can expose model code without necessarily reaching production customer data. Google's account distinguishes stolen code copies from model weights and from customer or training data, a distinction that affects how the scope of the incident is understood.

**「Community Discussion」** Commenters said the blog's wording was hard to parse, with one noting the apparent tension between “copies of code” and the statement that no other models were accessed and speculating that an inference engine may have been involved. Others questioned why Google publicized an incident with no reported user-data impact and debated whether open-weight labs benefit from extracting frontier models.

**Tags**: `#AI security`, `#Google`, `#model exfiltration`, `#cybersecurity`, `#incident response`

---

<a id="item-tech-news-5"></a>
### [Gemini APK teardown hints at offline chat with Gemma 4](https://www.androidauthority.com/google-gemini-offline-chat-apk-teardown-3750608/) ⭐️ 7.0/10

An Android APK teardown indicates that Google is testing offline chat in Gemini using a downloadable Gemma 4 model. The test interface lists a roughly 2.6 GB download and includes background downloading, checksum verification, and retry-on-failure handling, along with the ability to switch between cloud and on-device models in the same conversation. Google has not announced a launch date, and the offline response quality could not be tested.

telegram · zaihuapd · Dec 29, 15:26

**「Background」** Gemma is Google's family of open-weights models; a third-party page describes Gemma 4 as a 31B open-weights model, which is the model named in the teardown.

<details><summary>References</summary>
<ul>
<li><a href="https://gemma4.com/chat">Chat with Gemma 4 — gemma 4 .com</a></li>

</ul>
</details>

**Tags**: `#on-device AI`, `#Google Gemini`, `#Gemma`, `#Android APK teardown`, `#offline LLM`

---

<a id="item-tech-news-6"></a>
### [Telegram Open-Sources TinyASR Speech Model for 75 Languages](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram has open-sourced TinyASR, a speech-recognition library and set of INT4-quantized Zipformer models covering 75 languages, published on GitHub and Hugging Face. Each model is about 30–38 MiB and is intended to run on phones, desktops, and in browsers via WebAssembly, with free use in projects. Pavel Durov claimed TinyASR ranks first across all Hugging Face categories and is the best on-device speech-to-text model for those 75 languages; those rankings are vendor claims not independently verified in the source.

telegram · zaihuapd · Dec 29, 16:11

**「Background」** TinyASR is distributed as both a speech-recognition library and a collection of quantized INT4 Zipformer models, with corresponding float32 checkpoints also available. The project targets a small per-model download footprint so the same models can run on mobile, desktop, and browser WebAssembly targets.

**「Impact」** Developers can bundle a roughly 30–38 MiB model into mobile, desktop, or WebAssembly applications and use it free of charge in their own projects.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush/tinyasr: Lightweight speech recognition ...</a></li>
<li><a href="https://huggingface.co/TelegramMessenger/TinyASR">TelegramMessenger/TinyASR · Hugging Face</a></li>

</ul>
</details>

**Tags**: `#开源AI`, `#语音识别`, `#端侧AI`, `#多语言模型`, `#模型量化`

---

<a id="item-tech-news-7"></a>
### [SpaceX Files FCC Application for 605-Satellite Lunarlink Network](https://x.com/SpaceX/status/2137941292189372851/photo/1) ⭐️ 7.0/10

SpaceX has applied to the FCC to deploy Lunarlink, a 605-satellite lunar communications system intended to serve the lunar surface and spacecraft traveling between Earth and the Moon. The plan assigns 288 satellites to lunar orbit for surface coverage and 317 to cislunar space as relays for vehicles including Starship. Lunar-orbit satellites would occupy up to 10 shells between 300 and 1,800 km, plus a dedicated high-resolution imaging layer below 300 km; each satellite is about 2,500 kg with a five-year design life and would be launched by Starship. The system would use optical links to backhaul traffic and interconnect with Starlink, and phased-array antennas for rover teleoperation, lunar navigation and crewed-spacecraft data.

telegram · zaihuapd · Dec 29, 16:39

**「Background」** The FCC filing describes a network spanning lunar orbit and cislunar space for communications, navigation and imaging, with circular lunar orbits at 50–90° inclination serving as the primary surface-connectivity path and orbital configuration adjusted as satellites are deployed \(tool-2-1, tool-2-2\). It also proposes lunar positioning and timing services \(tool-2-3\).

**「Impact」** Lunar rovers and crewed spacecraft would use the proposed phased-array links for teleoperation, navigation and data transfer, with optical links carrying traffic back to Starlink; the capability remains contingent on FCC approval and Starship deployment.

<details><summary>References</summary>
<ul>
<li><a href="https://timesofindia.indiatimes.com/technology/tech-news/as-spacex-seeks-fcc-permission-to-launch-a-network-of-605-satellites-on-moon-elon-musk-explains-why-spacex-wants-to-give-moon-its-own-starlink/articleshow/137152098.cms">As SpaceX seeks FCC permission to launch a network of 605 ...</a></li>
<li><a href="https://www.youtube.com/watch?v=CyFn53OoxUU">SpaceX Just Filed for Internet on the Moon: Inside Lunarlink - YouTube</a></li>
<li><a href="https://www.zerohedge.com/technology/musks-next-frontier-spacex-files-plans-605-satellites-orbiting-moon">Musk&#x27;s Next Frontier: SpaceX Files Plans For 605 Satellites Orbiting...</a></li>

</ul>
</details>

**Tags**: `#SpaceX`, `#satellite communications`, `#lunar infrastructure`, `#FCC filing`, `#space technology`

---

<a id="item-tech-news-8"></a>
### [NHTSA Expands Tesla Door-Handle Probe to 3.7 Million Vehicles](https://static.nhtsa.gov/odi/inv/2026/INOA-EA26008-95646.pdf) ⭐️ 7.0/10

NHTSA opened an engineering analysis on Dec. 28, expanding its Tesla electronic door-handle investigation to about 3.7 million Model S, X, 3, Y and Cybertruck vehicles. The agency has received 34 complaints of handle failure, including 29 alleging trapped occupants and one injury. NHTSA says that after high-voltage power loss, handles and locks rely on the 12V battery, and a depleted battery may require external jump-start power to enter; an interior mechanical release exists but may be hard to find or use. This is an investigation, not a confirmed defect or recall.

telegram · zaihuapd · Dec 30, 00:05

**「Background」** NHTSA had opened a preliminary evaluation of the electronic door-handle issue in September 2025 before escalating it to this engineering analysis.

**Tags**: `#Tesla`, `#NHTSA`, `#vehicle safety`, `#regulatory investigation`, `#EV hardware`

---

<a id="item-tech-news-9"></a>
### [Sony PlayStation Privacy Policy Allows AI Training With No Opt-Out](https://therecord.media/playstation-privacy-policy-ai) ⭐️ 7.0/10

Sony has told PlayStation users that their personal data may be used to develop and train AI and machine-learning models under a privacy-policy update that took effect on September 29, 2026. The notice arrived by email only after Christmas, and the policy offers no way to opt out of model training; users can only limit data collection, disable targeted advertising, and turn off voice-transcription collection. Sony said the revision makes the policy “more consistent and easier to understand,” but did not identify which data would be used for training or say whether such training has been deployed.

telegram · zaihuapd · Dec 30, 01:24

**「Background」** The change is part of Sony Interactive Entertainment’s PlayStation Privacy Policy, listed as Version 10 \(08.2026\), which took effect on September 29, 2026. Account holders reportedly began receiving the updated-policy email on December 26, nearly three months after the effective date.

<details><summary>References</summary>
<ul>
<li><a href="https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html">Sony updates PlayStation privacy policy with AI rules users...</a></li>
<li><a href="https://kotaku.com/sony-updates-playstation-privacy-policy-to-retroactively-allow-for-the-developing-and-training-of-ai-and-users-seemingly-cant-opt-out-2001014144">Sony Updates PlayStation Privacy Policy To Retroactively Allow For...</a></li>

</ul>
</details>

**Tags**: `#AI训练数据`, `#隐私政策`, `#PlayStation`, `#数据合规`

---

## Financial News

<a id="item-finance-news-1"></a>
### [China Issues 2030 Urban Infrastructure Plan](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 8.0/10

China's Ministry of Housing and Urban-Rural Development and five other departments have issued a five-year plan for national urban infrastructure, targeting a basically modern system by 2030 and calling for 770,000 kilometers of underground pipe networks to be built or renovated.

telegram · zaihuapd · Dec 29, 15:00

**「Background」** CCTV reported that this is the third consecutive national five-year plan for urban infrastructure compiled by the Ministry of Housing and Urban-Rural Development.

<details><summary>References</summary>
<ul>
<li><a href="https://news.cctv.com/2026/12/29/ARTIk5L4BOanT3G2HZuDt4fK261229.shtml">6部门联合印发《全国城市基础设施建设“十五五”规划》_新闻频道_央视网...</a></li>

</ul>
</details>

**Tags**: `#城市基础设施`, `#十五五规划`, `#地下管网`, `#公共政策`, `#中国宏观经济`

---

## World News

<a id="item-world-news-1"></a>
### [US envoy likens Cuba to Houthis at emergency UN meeting](https://www.aljazeera.com/video/newsfeed/2026/12/29/us-envoy-likens-cuba-to-houthis-at-emergency-un-meeting?traffic_source=rss) ⭐️ 7.0/10

At an emergency UN Security Council meeting, US Ambassador Mike Waltz defended President Donald Trump's order for strikes on Cuba and likened Cuba to the Houthis. China and Russia were among members warning that the US attack was destabilizing the international order. The supplied account did not detail the strikes' targets, casualties, or the legal basis cited.

rss · Al Jazeera · Dec 29, 18:52

**「Background」** The emergency session followed US strikes in Cuba that Trump addressed at Mar-a-Lago on December 28, according to CNN's live coverage. At the council, UN Secretary-General António Guterres condemned the strikes as a violation, while Waltz said Trump did not have a 'red-hot letter' indicating an imminent threat from Cuba.

**「Diplomatic fallout」** The session left Washington defending the strikes before allies and rivals alike: BBC live coverage reported criticism from allies as well as Russia and China, and Russian and Chinese envoys called the attack 'brazen' while the US said the strikes protected national security.

<details><summary>References</summary>
<ul>
<li><a href="https://edition.cnn.com/2026/12/29/politics/live-news/us-cuba-strikes-fallout">Cuba strike latest: UN chief condemns US strikes as violation of...</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail">US strikes Cuba live: Havana condemns ‘illegal’ US attack at UNSC ...</a></li>
<li><a href="https://www.bbc.com/news/live/c3y0xv8jlpgwt">US defends attack on &#x27;growing threat&#x27; Cuba after criticism at UN</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#United States`, `#UN Security Council`, `#Military strikes`, `#Diplomacy`

---

<a id="item-world-news-2"></a>
### [Houthis claim Saudi energy strikes, warn Red Sea ports](https://www.aljazeera.com/news/2026/12/30/yemens-houthis-claim-attacks-on-saudi-energy-sites-warn-red-sea-ports?traffic_source=rss) ⭐️ 6.0/10

Yemen’s Houthis claimed attacks on Saudi energy sites and warned Red Sea ports, while the Saudi-led coalition said it struck Houthi ballistic missile and drone workshops inside Yemen. The source provides no dates, casualty figures, independent confirmation of the Houthi claims, or details on shipping disruption.

rss · Al Jazeera · Dec 30, 02:30

**「Background」** The warning follows Houthi claims on 19 December 2026 that three Jazan power stations had been struck—a claim Saudi Arabia had not confirmed—and threats that Jeddah and every other Saudi Red Sea port would be targets, with shipping lines told to withdraw; the group made a similar threat in November \(tool-2-1, tool-2-2\).

**「Impact」** The warning puts shipping lines and Red Sea port operators on notice that the Houthis consider those facilities targets, but the source does not say whether any services have been suspended or rerouted.

<details><summary>References</summary>
<ul>
<li><a href="https://mkniralo.com/articles/houthis-claim-jazan-power-stations-saudi-red-sea-ports-evacuation-2026/">Houthis Claim Three Jazan Power Stations Hit, Urge Saudi Ports on...</a></li>
<li><a href="https://www.forwardernews.com/news/2026-12-19-houthis-threaten-saudi-red-sea-ports">Houthis threaten every Saudi Red Sea port | Forwarder News</a></li>

</ul>
</details>

**Tags**: `#Yemen`, `#Houthis`, `#Saudi Arabia`, `#Red Sea shipping`, `#conflict escalation`

---

<a id="item-world-news-3"></a>
### [US arrests businessman accused of bribery tied to Maduro contracts](https://www.aljazeera.com/news/2026/12/30/us-arrests-businessman-with-alleged-ties-to-venezuelas-nicolas-maduro?traffic_source=rss) ⭐️ 6.0/10

The US Department of Justice has arrested businessman Walid Badih El Hage on allegations that he engaged in bribery to win contracts during Nicolás Maduro's tenure in Venezuela. The source provides no further details on the charges, timing, or court venue.

rss · Al Jazeera · Dec 30, 01:13

**「Background」** Nicolás Maduro served as Venezuela's president from 2013 until his capture by the United States in 2026 to face drug-trafficking charges, to which he pleaded not guilty, according to Wikipedia. The DEA said El Hage, 38, appeared in federal court in Miami on charges stemming from an alleged international money-laundering conspiracy and a scheme to corruptly exploit a Venezuelan public welfare program; NBC Miami reported the charge as conspiracy to launder monetary instruments.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Nicol%C3%A1s_Maduro">Nicolás Maduro - Wikipedia</a></li>
<li><a href="https://www.dea.gov/press-releases/2026/12/29/venezuelan-businessman-ties-maduro-regime-arrested-homeland-security-task">Venezuelan Businessman with Ties to Maduro Regime Arrested by ...</a></li>
<li><a href="https://www.nbcmiami.com/news/local/venezuelan-businessman-with-ties-to-maduro-regime-facing-money-laundering-charges/3905257/">Venezuelan businessman with ties to Maduro regime facing ...</a></li>

</ul>
</details>

**Tags**: `#Venezuela`, `#US foreign policy`, `#Maduro`, `#corruption`, `#sanctions enforcement`

---

<a id="item-world-news-4"></a>
### [Iran warns South Korea over expanded naval mandate near Hormuz](https://www.aljazeera.com/news/2026/12/29/iran-warns-seoul-over-expanding-naval-operations-near-strait-of-hormuz?traffic_source=rss) ⭐️ 6.0/10

South Korea's parliament voted to extend its naval unit's mandate to waters south of Oman so it can support ship transits near the Strait of Hormuz. Iran warned Seoul over the expansion, according to Al Jazeera. The report describes a legislative mandate extension and a diplomatic warning, not a new deployment or confirmed escalation.

rss · Al Jazeera · Dec 29, 23:42

**「Background」** South Korea's Cheonghae naval unit has been deployed in the Gulf of Aden since 2009, and on November 5, 2026, the Ministry of National Defense announced it would expand operations to waters south of Oman \(tool-2-2\). Iran's foreign minister, Abbas Araghchi, had told his South Korean counterpart that a foreign military presence in the Gulf would heighten tensions rather than contribute to peace as Seoul prepared the expansion \(tool-2-3\).

**「Impact」** The broader mandate means South Korean naval personnel will operate near a waterway where Iran's Islamic Revolutionary Guard Corps has reported oil tankers striking naval mines, a concrete risk for the unit and for commercial ships relying on its transit support \(tool-3-1\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.eurasiareview.com/20122026-south-koreas-naval-expansion-in-gulf-and-cost-of-balancing-between-us-and-iran-analysis/">South Korea ’s Naval Expansion In Gulf And Cost Of... - Eurasia Review</a></li>
<li><a href="https://english.alarabiya.net/News/middle-east/2026/11/27/iran-warns-on-gulf-military-presence-as-south-korea-readies-expanded-naval-role-">Iran warns on Gulf military presence as South Korea readies...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/4/why-are-attacks-intensifying-in-the-strait-of-hormuz-and-whats-next">Why are attacks intensifying in the Strait of Hormuz and what ...</a></li>

</ul>
</details>

**Tags**: `#Iran`, `#South Korea`, `#Strait of Hormuz`, `#Maritime Security`, `#Middle East`

---

<a id="item-world-news-5"></a>
### [Zelenskyy Warns of Possible New Year’s Eve Missile Strike](https://www.aljazeera.com/news/2026/12/29/zelenskyy-warns-russia-planning-massive-new-years-eve-missile-strike?traffic_source=rss) ⭐️ 6.0/10

Ukrainian President Volodymyr Zelenskyy warned that Russia has roughly 70 missiles prepared for a possible large-scale strike on New Year’s Eve, ahead of a planned New Year truce, according to Ukraine. Kyiv advised residents to stock up on water. The claim has not been independently verified, and the report provides no casualty figures or further diplomatic detail.

rss · Al Jazeera · Dec 29, 23:24

**「Background」** The warning comes ahead of the second of three US-brokered 48-hour ceasefires covering Christmas, New Year and Orthodox Christmas, according to Euronews. That truce is scheduled to take effect at 10:01 pm CET on Wednesday and last until the same time on Friday.

<details><summary>References</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/29/russia-planning-massive-attack-before-new-year-truce-zelenskyy-warns">Russia planning massive attack before New Year truce , Zelenskyy ...</a></li>

</ul>
</details>

**Tags**: `#Russia-Ukraine war`, `#missile strikes`, `#New Year truce`, `#civilian preparedness`, `#Ukraine`

---

<a id="item-world-news-6"></a>
### [Cuba’s ‘War of the Whole People’ Doctrine Back in Focus After US Strikes](https://www.aljazeera.com/news/2026/12/29/could-havana-invoke-cubas-war-of-the-whole-people-doctrine?traffic_source=rss) ⭐️ 6.0/10

Al Jazeera reports that after US strikes on Havana, Cuba’s “War of the Whole People” doctrine—which treats every citizen as a defender—is again at the centre of Cuban policy. The item provides no details on the strikes, casualties, official statements, or whether Havana has formally invoked the doctrine.

rss · Al Jazeera · Dec 29, 21:44

**「Background」** The doctrine, known in Spanish as Guerra de Todo el Pueblo, was established in the early 1980s by Cuba’s Revolutionary Armed Forces and emphasizes preparation for war as deterrence, combining conventional military capabilities with unconventional resistance. The current discussion follows US airstrikes on Havana Harbor on December 28, 2026, which Wikipedia describes as the most direct US military action against Cuba since the 1961 Bay of Pigs Invasion.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.globalsecurity.org/military/world/cuba/far-doctrine.htm">Revolutionary Armed Forces (FAR) Doctrine of the War of All the...</a></li>
<li><a href="https://www.eurasiantimes.com/cuba-us-war-trump/">Cuba Prepares For U.S. Invasion as Donald Trump Says He Wants to...</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#United States`, `#military conflict`, `#defense doctrine`, `#Latin America`

---

<a id="item-world-news-7"></a>
### [Aid group reports over 5,700 deaths on Atlantic route to Spain](https://www.aljazeera.com/news/2026/12/29/over-5700-people-died-trying-to-reach-spain-this-year-aid-group-says?traffic_source=rss) ⭐️ 6.0/10

An aid group reported that more than 5,700 people died this year while trying to reach Spain via the Atlantic migration route, Al Jazeera reported on December 29, 2026. The supplied account does not name the group or provide a methodology, a breakdown by nationality or route, or a comparison with previous years. The Atlantic crossing has long been one of the world's most lethal migration corridors.

rss · Al Jazeera · Dec 29, 21:06

**「Background」** The Atlantic route runs from the West African coast toward Spain's Canary Islands and has long been among the deadliest migration corridors to Europe. In 2024, arrivals on the route reached 41,425 in January-November, exceeding the previous record of 39,910.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2024/12/27/nearly-70-killed-after-boat-capsizes-en-route-to-spain">Nearly 70 killed after boat capsizes en route to Spain | Migration News</a></li>
<li><a href="https://www.newarab.com/features/thousands-are-dying-along-atlantic-migration-route">Thousands are dying along the Atlantic migration route</a></li>

</ul>
</details>

**Tags**: `#migration`, `#humanitarian crisis`, `#Spain`, `#Atlantic route`, `#human rights`

---
{% endraw %}
