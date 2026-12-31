---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 76 items, 24 important content pieces were selected

---

**Technology News**
1. [Fingerprinting Terminal Emulators Through Crafted Escape Sequences](#item-tech-news-1) ⭐️ 8.0/10
2. [U.S. Agencies Urge Faster Post-Quantum Migration as NIST Sets 2027 Cutoff](#item-tech-news-2) ⭐️ 8.0/10
3. [agent-sprite-forge expands agent skills to browser-playable 2D games](#item-tech-news-3) ⭐️ 7.0/10
4. [OpenBMB's VoxCPM2 TTS Repository Trends on GitHub](#item-tech-news-4) ⭐️ 7.0/10
5. [MinerU Listed on GitHub Trending With 403 Daily Stars](#item-tech-news-5) ⭐️ 7.0/10
6. [nv-uefi-unlocker claims UEFI-level NVIDIA GPU core unlocking](#item-tech-news-6) ⭐️ 7.0/10
7. [NIST outlines post-quantum migration and RSA/ECC deprecation timelines](#item-tech-news-7) ⭐️ 7.0/10
8. [Ladybird releases Windows alpha for its independent browser engine](#item-tech-news-8) ⭐️ 7.0/10
9. [USB-C Complexity, Cable Capabilities, and Compliance Failures](#item-tech-news-9) ⭐️ 7.0/10
10. [Xiaomi Releases Xiaomi-Robotics-2 Embodied Model, Claims 20-Hour Factory Operation](#item-tech-news-10) ⭐️ 7.0/10

**Financial News**
1. [Fed minutes signal more rate hikes, with some officials open to 50-basis-point moves](#item-finance-news-1) ⭐️ 9.0/10
2. [China Regulator Issues Ten Rules on Food-Delivery Platform Subsidies](#item-finance-news-2) ⭐️ 9.0/10
3. [China Regulators Inspect BYD, Seres Over Supplier Payment Terms](#item-finance-news-3) ⭐️ 8.0/10

**World News**
1. [More Tankers Reportedly Burn After Hormuz Mine Strikes](#item-world-news-1) ⭐️ 8.0/10
2. [Al Jazeera cameraman Eltayib Hassan killed in eastern Sudan drone strike](#item-world-news-2) ⭐️ 7.0/10
3. [Cuban Leaders Rally Against Reported US Attack on Havana](#item-world-news-3) ⭐️ 7.0/10
4. [Israeli Strike in Tripoli Is First in Northern Lebanon Since June](#item-world-news-4) ⭐️ 7.0/10
5. [Kremlin Says New Ukraine Peace Talks Could Begin in January](#item-world-news-5) ⭐️ 7.0/10
6. [Guterres Praises UNIFIL as Lebanon Peacekeeping Mandate Ends](#item-world-news-6) ⭐️ 6.0/10
7. [Papua riots kill at least 62 as leaders call for peace talks](#item-world-news-7) ⭐️ 6.0/10
8. [UN Urges Action on Detention of Cuban Opposition Leader](#item-world-news-8) ⭐️ 6.0/10
9. [Record-breaking winter storm batters California, affecting millions](#item-world-news-9) ⭐️ 6.0/10
10. [Sudan Presents UN With Evidence of Ethiopia-Linked Drone Attacks](#item-world-news-10) ⭐️ 6.0/10
11. [Greece to Enforce Under-15 Social Media Ban From January 1](#item-world-news-11) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Fingerprinting Terminal Emulators Through Crafted Escape Sequences](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 8.0/10

A 40C3 conference talk examines how much identifying information terminal emulators leak when they receive several kilobytes of carefully crafted escape sequences. The talk focuses on fingerprinting rather than code execution, and it is aimed at terminal and systems developers.

hackernews · ryan-c · Dec 30, 13:37 · [Discussion](https://news.ycombinator.com/item?id=51118740)

**「Background」** Terminal escape sequences have a long history of security issues: PK Safe ANSI blocked keyboard-remapping attacks in the 1990s, and HD Moore's 2003 "Terminal Emulator Security Issues" paper covered command injection via window-title answerbacks. This talk shifts the focus from code execution to information leaks.

**「Community Discussion」** Commenters reported that terminal emulators can be identified through unique Unicode width measurements and cursor-position-report response latency, and one described using font detection to render ASCII-art exports more accurately. Another argued that automatic detection via heuristics is unreliable and a privacy concern, preferring to show users output and ask what they see.

<details><summary>References</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/fingerprinting-the-terminally-online-lies-damned-l/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>
<li><a href="https://events.ccc.de/congress/2026/hub/event/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>

</ul>
</details>

**Tags**: `#terminal emulators`, `#fingerprinting`, `#privacy`, `#escape sequences`, `#security`

---

<a id="item-tech-news-2"></a>
### [U.S. Agencies Urge Faster Post-Quantum Migration as NIST Sets 2027 Cutoff](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

On December 30, five U.S. government agencies, including the NSA, issued a joint statement calling for faster migration to post-quantum cryptography. NIST updated its guidance the same day: elliptic-curve algorithms smaller than 384 bits are now deprecated and will be disallowed after December 31, 2027. The statement identifies DSA, deprecated Diffie-Hellman groups and pairing-based cryptography as the most vulnerable and requiring immediate mitigation, while RSA and similar algorithms are deprecated after the end of 2028 and proposed for full disallowance after the end of 2032.

telegram · zaihuapd · Dec 31, 01:54

**「Background」** Elliptic-curve cryptography is a public-key approach based on the algebraic structure of elliptic curves over finite fields.

**「Impact」** Organizations still relying on P-256, Ed25519 or other sub-384-bit elliptic-curve algorithms need to inventory dependencies and schedule replacements before the end-2027 cutoff; RSA users face a later deprecation after 2028 and a proposed full prohibition after 2032.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Elliptic-curve_cryptography">Elliptic - curve cryptography - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#后量子密码`, `#NIST`, `#密码学标准`, `#网络安全`, `#软件迁移`

---

<a id="item-tech-news-3"></a>
### [agent-sprite-forge expands agent skills to browser-playable 2D games](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 7.0/10

0x0funky/agent-sprite-forge, a Python repository, is trending on GitHub with 14,957 total stars and 2,326 stars added today. Its description says its agent skills turn a request into 2D game art—characters, moves, and maps—and now into whole games playable in the browser. The listing provides no implementation details or independent verification of the generated games.

github · 0x0funky · Dec 31, 03:23

**「Background」** A December 21 catalog listing described agent-sprite-forge as skills for Claude Code, Codex, and Grok that turn a master still into character action animations for games. The current description broadens that scope to maps and complete browser-playable games.

<details><summary>References</summary>
<ul>
<li><a href="https://github.day/resources/agent-sprite-forge">agent - sprite - forge : Agent Skill for generating… | github .day</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#game development`, `#2D art`, `#Python`, `#open source`

---

<a id="item-tech-news-4"></a>
### [OpenBMB's VoxCPM2 TTS Repository Trends on GitHub](https://github.com/OpenBMB/VoxCPM) ⭐️ 7.0/10

OpenBMB's VoxCPM repository is trending on GitHub as a Python implementation of VoxCPM2, a tokenizer-free text-to-speech system for multilingual speech generation, voice design, and voice cloning. The listing reports 46,823 total stars and 495 stars added today, but provides no benchmarks, license terms, or installation details.

github · OpenBMB · Dec 31, 03:23

**「Background」** VoxCPM2 is described as the project's latest major release: a 2B-parameter tokenizer-free TTS model trained on more than 2 million hours of multilingual speech. It supports 30 languages, voice design from text descriptions, controllable voice cloning, and 48 kHz output, and is listed under the Apache 2.0 license.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/OpenBMB/VoxCPM">OpenBMB / VoxCPM : VoxCPM 2 : Tokenizer - Free TTS for Multilingual ...</a></li>
<li><a href="https://explainx.ai/blog/voxcpm2-tokenizer-free-tts-multilingual-voice-cloning-2026">VoxCPM 2 : The 2B Parameter Tokenizer - Free TTS ... | explainx.ai Blog</a></li>
<li><a href="https://tokenstack.smoldev.com/posts/voxcpm2/">VoxCPM 2 : 2B tokenizer - free TTS in 30 languages · token_stack</a></li>

</ul>
</details>

**Tags**: `#text-to-speech`, `#open-source`, `#multilingual`, `#voice-cloning`, `#Python`

---

<a id="item-tech-news-5"></a>
### [MinerU Listed on GitHub Trending With 403 Daily Stars](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU, an open-source Python tool from opendatalab, appeared on GitHub's daily trending list with 403 stars added that day and 89,865 total stars. The repository describes it as converting complex PDFs and Office documents into LLM-ready Markdown or JSON for agentic workflows. The listing provides no version number, release notes, benchmarks, or compatibility details, so it documents visibility rather than a newly shipped capability.

github · opendatalab · Dec 31, 03:23

**「Background」** Document-parsing tools are used in retrieval-augmented generation and agent pipelines to turn source files into structured text that models can consume. PDFs and Office documents can carry layouts, tables, and formulas that simple text extraction may lose, which is the problem MinerU's description targets.

**「Impact」** Developers considering MinerU for RAG or agent pipelines would need to consult the repository documentation for supported formats and output behavior; the trending listing itself provides only a high-level description and star counts.

**Tags**: `#open-source`, `#document-parsing`, `#LLM workflows`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-6"></a>
### [nv-uefi-unlocker claims UEFI-level NVIDIA GPU core unlocking](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 7.0/10

The GitHub project physicsdolphin/nv-uefi-unlocker, a Rust-based UEFI pre-driver, claims to unlock NVIDIA GPU features including Resizable BAR and GPC/TPC configuration on most RTX 20/30/40 and GTX 16 series cards. Community reports cited by the source say an RTX 4050 laptop gains 20% more cores, reaching 3,072, with about a 13% benchmark increase, while RTX 4080 and RTX 4090 cards reach higher core counts; these results are not independently verified. The tool modifies temporary registers during UEFI, requires Secure Boot adjustments, does not change memory specifications or bypass physical fuses, and returns the GPU to stock state after power loss.

github · physicsdolphin · Dec 31, 03:23

**「Background」** A UEFI pre-driver runs before the operating system's GPU driver, allowing register-level changes to be applied before the driver enumerates the hardware. The project documents a chain of SEC2 scrubber, FWSEC/WPR2, signed Booter, and falcgen-payload stages, and targets Windows, Linux, Hackintosh, and other EFI-bootable systems.

**「Impact」** Users should not expect an unlocked RTX 4050 laptop to match an RTX 4060: Tom's Hardware notes that the RTX 4060 has the same core count but a wider memory bus, so performance is not comparable. The source also says the tool requires Secure Boot changes and leaves memory specifications and physical fuses unchanged, limiting what the unlock can deliver.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/physicsdolphin/nv-uefi-unlocker">physicsdolphin / nv - uefi - unlocker : UEFI pre-driver NVIDIA GPU ...</a></li>
<li><a href="https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/README.en.md">nv - uefi - unlocker /README.en.md at main...</a></li>
<li><a href="https://www.tomshardware.com/pc-components/gpus/free-tool-unlocks-disabled-cuda-cores-on-rtx-40-series-gpus-without-a-vbios-flash-rtx-4080-hits-rtx-4080-super-core-count-while-rtx-4050-laptop-gains-20-percent-more-cores">Free tool unlocks disabled CUDA cores on RTX ... | Tom&#x27;s Hardware</a></li>

</ul>
</details>

**Tags**: `#UEFI`, `#NVIDIA GPU`, `#firmware security`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-7"></a>
### [NIST outlines post-quantum migration and RSA/ECC deprecation timelines](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST's Cryptographic Algorithm Transitions project page outlines post-quantum migration and deprecation timelines for cryptographic algorithms. Commenters quote the page as setting a deprecation date after December 31, 2028, for RSA and elliptic-curve cryptography on P-384 and larger curves, and describe the timelines as more aggressive than moving to larger curves alone.

hackernews · jacobedawson · Dec 30, 22:47 · [Discussion](https://news.ycombinator.com/item?id=51125724)

**「Background」** NIST's cryptographic transitions project is where the agency approves algorithms, key sizes, and parameters for specific uses and sets the dates when that approval ends \(tool-1-1\). External guidance has described NIST's RSA/ECC deprecation deadline as 2030, framing the change as a multi-year migration rather than an immediate cutoff \(tool-1-2\).

**「Impact」** Organizations that rely on RSA or P-384+ elliptic-curve cryptography will need to inventory where those algorithms are used and plan replacements before the quoted deprecation date, including in systems such as SSH keys and JWTs.

**「Community discussion」** Commenters disagreed over urgency: one called the quoted post-2028 deprecation timeline too slow for the current pace, while another said the page adds little beyond last month and speculated that a more concrete announcement would come in mid-January. Others asked for practical guidance on SSH keys and JWTs, and one speculated that the trigger was a classical attack on 256-bit elliptic-curve cryptography rather than a quantum-computer breakthrough.

<details><summary>References</summary>
<ul>
<li><a href="https://csrc.nist.gov/projects/crypto-transitions">Cryptographic Algorithm Transitions | CSRC</a></li>
<li><a href="https://www.sectigo.com/blog/nist-move-towards-post-quantum-cryptography-pqc">Prepare for NIST &#x27;s Post - Quantum Cryptography ... | Sectigo® Official</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#NIST standards`, `#cryptographic migration`, `#security engineering`, `#deprecation timelines`

---

<a id="item-tech-news-8"></a>
### [Ladybird releases Windows alpha for its independent browser engine](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

Windows users can now try an alpha build of Ladybird, the independent browser engine built outside the Chromium family. The release is an early alpha, so it is intended for testing rather than as a stable everyday browser.

hackernews · frabjoused · Dec 30, 16:50 · [Discussion](https://news.ycombinator.com/item?id=51120999)

**「Background」** Ladybird is an open-source browser engine built from scratch by a nonprofit, rather than a Chromium derivative. Its official alpha had been limited to macOS and Linux, with an unofficial repository building the existing Windows port for users who did not want to set up a build environment.

**「Impact」** Windows users can now try the engine through an official alpha, but the project warns that alpha software will crash sometimes and some websites will not work, so it is not yet a drop-in replacement for everyday browsing.

**「Community discussion」** Commenters see embedding as a promising use case: one reports using Ladybird as a render backend and expects Electron- or Tauri-like projects, while another found some canvas-heavy sites and a WASM instrument slower than Chrome on macOS. Others reported memory use ranging from 112 MB on an empty start to about 1.5 GB with several heavy sites, with memory dropping after tabs were closed.

<details><summary>References</summary>
<ul>
<li><a href="https://ladybird.org/index">Ladybird GitHub - ElRobaMichis/ladybird-browser-windows: Unofficial ... Releases · LadybirdBrowser/ladybird · GitHub Ladybird 2026.53.0: Windows x64 Web Browser Alpha - xerj.org Ladybird Browser – Independent Open-Source Web Browser Ladybird releases its independent browser for Windows as an ...</a></li>
<li><a href="https://github.com/ElRobaMichis/ladybird-browser-windows">GitHub - ElRobaMichis/ladybird-browser-windows: Unofficial ...</a></li>
<li><a href="https://github.com/LadybirdBrowser/ladybird">GitHub - LadybirdBrowser/ ladybird : Truly independent web browser</a></li>
<li><a href="https://ladybird.org/">Ladybird is a truly independent web browser , backed by a non -profit.</a></li>

</ul>
</details>

**Tags**: `#browser engines`, `#Ladybird`, `#open source`, `#Windows`, `#web platform`

---

<a id="item-tech-news-9"></a>
### [USB-C Complexity, Cable Capabilities, and Compliance Failures](https://chuck.is/usb-c/) ⭐️ 7.0/10

A technical deep-dive examines USB-C's complexity and compatibility failures, including cable capabilities and Power Delivery compliance pitfalls. It is a practical explainer for hardware and systems readers rather than a new standard or product announcement.

hackernews · speckx · Dec 30, 17:21 · [Discussion](https://news.ycombinator.com/item?id=51121362)

**「Background」** USB-C Power Delivery depends on the configuration channel \(CC\) line: a supply expects a specific pull-down before it provides 5 V, and higher voltages are negotiated digitally. PD can negotiate 5 V, 9 V, 15 V, or 20 V depending on what the connected device requests.

**「Community Discussion」** Commenters disagree on the payoff: one argues USB-C replaced obvious physical incompatibility with silent failures, while another reports that cheap USB-C devices often fail to charge from PD-compliant chargers and suggests a USB-A-to-USB-C workaround. Others recommend whatcable and usbeehive/usbee for inspecting cable capabilities, and one asks whether a compliance registry exists.

<details><summary>References</summary>
<ul>
<li><a href="https://www.lideraccessories.com/press/usb-c-charging-issues-why-small-devices-fail-with-c-to-c-cables/">USB - C Charging Issues: Why Small Devices Fail with C-to-C Cable</a></li>
<li><a href="https://hackaday.com/2023/01/04/all-about-usb-c-resistors-and-emarkers/">All About USB - C : Resistors And Emarkers | Hackaday</a></li>

</ul>
</details>

**Tags**: `#USB-C`, `#hardware standards`, `#power delivery`, `#cables`, `#consumer electronics`

---

<a id="item-tech-news-10"></a>
### [Xiaomi Releases Xiaomi-Robotics-2 Embodied Model, Claims 20-Hour Factory Operation](https://t.cj.sina.com.cn/articles/view/5953466493/162dab07d06101j00g) ⭐️ 7.0/10

Xiaomi has released Xiaomi-Robotics-2, an embodied model it calls China's first "out-of-the-box" model for real-world scenarios. The company reports 78.1% average task progress and 54.2% success across 48 open-task evaluations, and says two robots running the model worked autonomously for 20 hours at a Xiaomi auto factory bin-unpacking station, folding 3,294 bins. Xiaomi also claims one-fifth of the fine-tuning data matches the previous generation's full-data performance and says it plans to open-source the model and offer an API; these are vendor claims without independent verification or release details.

telegram · zaihuapd · Dec 30, 11:40

**「Background」** Embodied models are designed to turn sensor input and task instructions into physical robot actions, making real-world deployment a harder test than benchmark scores alone.

**「Impact」** For robotics developers, Xiaomi's planned open-source release and API could eventually allow testing outside its factory, but the announcement provides no release date, license, or API terms, so teams cannot yet plan integration around it.

**Tags**: `#具身智能`, `#机器人`, `#小米`, `#模型发布`, `#工业部署`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Fed minutes signal more rate hikes, with some officials open to 50-basis-point moves](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 9.0/10

Almost all Federal Reserve officials judged that further interest-rate increases would likely be appropriate, and a couple saw merit in a 50-basis-point move, though the Dec. 8-9 meeting settled on a 25-basis-point increase that took the benchmark rate to a range of 4% to 4.25%, minutes released Wednesday showed.

rss · CNBC Finance · Dec 30, 19:43

**「Background」** The Fed has been trying to bring inflation back to its 2% target, but officials said progress had stalled and inflation had run above that goal for nearly six years.

**「Impact」** Further increases would raise borrowing costs for households and businesses, and a few officials noted that a sufficiently restrictive stance could soften the labor market.

**Tags**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#inflation`, `#FOMC minutes`

---

<a id="item-finance-news-2"></a>
### [China Regulator Issues Ten Rules on Food-Delivery Platform Subsidies](https://content-static.cctvnews.cctv.com/snow-book/index.html?item_id=7818677859660477132&amp;amp;channelId=1215) ⭐️ 9.0/10

China's State Administration for Market Regulation issued ten rules on December 30, 2026, barring food-delivery platforms from forcing merchants or riders to bear subsidy costs and requiring platforms to publish subsidy rules at least seven days in advance.

telegram · zaihuapd · Dec 30, 12:53

**「Background」** The regulator opened a public consultation on a draft of the rules on June 17, 2026, citing subsidy and price wars that it said squeezed merchants, riders and consumers.

<details><summary>References</summary>
<ul>
<li><a href="https://www.samr.gov.cn/xw/zj/art/2026/art_a5745c4dd7124ac697521f345418cc5d.html">市场监管总局就《外卖平台补贴行为 规范十条》公开征求意见</a></li>

</ul>
</details>

**Tags**: `#平台经济监管`, `#外卖补贴`, `#反垄断`, `#骑手权益`, `#市场监管总局`

---

<a id="item-finance-news-3"></a>
### [China Regulators Inspect BYD, Seres Over Supplier Payment Terms](https://www.cls.cn/detail/2577259) ⭐️ 8.0/10

China's industry and market regulators visited BYD, Seres, SAIC, Sunwoda and CALB to inspect how they pay suppliers and urged compliance with rules on payments to small and medium-sized enterprises. The Ministry of Industry and Information Technology said it will set up a regular supervision mechanism covering company reporting, expert review and public disclosure of payment practices at automakers and battery makers.

telegram · zaihuapd · Dec 30, 10:01

**「Background」** The inspections follow a revised regulation effective June 1, 2025, which requires large companies to pay suppliers generally within 60 days of delivery unless a contract sets another reasonable term, and a June 2025 pledge by 17 major automakers to keep supplier payment terms within 60 days.

<details><summary>References</summary>
<ul>
<li><a href="https://www.sohu.com/a/875994530_121303821">《保障中小企业款项支付条例》2025年6月1日起施行</a></li>
<li><a href="https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_17513333f77d471da3e483464ba697c1.html">工业和信息化部相关负责人就《关于推动汽车企业规范供应商账款支付 优...</a></li>

</ul>
</details>

**Tags**: `#汽车产业`, `#动力电池`, `#账款支付`, `#中小企业`, `#监管政策`

---

## World News

<a id="item-world-news-1"></a>
### [More Tankers Reportedly Burn After Hormuz Mine Strikes](https://www.aljazeera.com/news/liveblog/2026/12/31/iran-war-live-more-tankers-catch-fire-after-hitting-strait-of-hormuz-mines?traffic_source=rss) ⭐️ 8.0/10

More tankers reportedly caught fire after hitting mines in the Strait of Hormuz, Al Jazeera reported, without specifying how many vessels were involved or independently confirming the cause. The liveblog also said Trump was preparing to meet his team on Iran combat.

rss · Al Jazeera · Dec 31, 00:00

**「Background」** On 23 December, Iran's IRGC said three oil tankers exploded and caught fire after hitting sea mines in the Strait of Hormuz \(tool-1-1\). A 30 December Al Jazeera liveblog reported Tehran saying five tankers were ablaze \(tool-1-2\).

**「Impact」** For oil shippers, the reported strikes occur amid a wider disruption: Wikipedia's account of the 2026 Strait of Hormuz crisis says traffic through the waterway has been largely blocked by Iran since 28 February 2026 \(tool-3-1\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.euronews.com/2026/12/23/irgc-says-three-tankers-exploded-after-hitting-mines-in-hormuz">IRGC says three tankers exploded after hitting mines in Hormuz</a></li>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/30/iran-war-live-trump-says-tehran-desperate-for-deal-yemen-fighting-rages">Iran war live: Tehran says 5 tankers ablaze, slams S Korea’s Hormuz ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Iran`, `#Strait of Hormuz`, `#maritime security`, `#oil shipping`, `#US-Iran tensions`

---

<a id="item-world-news-2"></a>
### [Al Jazeera cameraman Eltayib Hassan killed in eastern Sudan drone strike](https://www.aljazeera.com/news/2026/12/31/al-jazeera-cameraman-killed-in-drone-strike-on-hotel-in-eastern-sudan?traffic_source=rss) ⭐️ 7.0/10

Al Jazeera cameraman Eltayib Hassan was killed in a drone strike in eastern Sudan, the network reported. Al Jazeera correspondent Hiba Morgan said Hassan was killed in a second drone strike as colleagues tried to evacuate him.

rss · Al Jazeera · Dec 31, 00:40

**「Background」** Al Jazeera's homepage highlighted that drones caused the most confirmed civilian deaths in 2026, alongside a humanitarian crisis in which 33.7 million people need aid.

**「Impact」** For journalists and civilians in Sudan, the killing adds to a documented pattern of drone strikes on civilian objects; the UN Human Rights Office reported in November 2026 that it had documented at least 39 drone strikes on markets, 20 on civilian vehicles, 17 on fuel tankers and depots, and 16 on health facilities in the first half of 2026.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/">Breaking News, World News and Video from Al Jazeera</a></li>
<li><a href="https://www.ohchr.org/en/press-releases/2026/11/sudan-un-report-details-deadly-civilian-impact-surge-drone-strikes">Sudan: UN report details deadly civilian impact of surge in ...</a></li>

</ul>
</details>

**Tags**: `#Sudan conflict`, `#press freedom`, `#drone strikes`, `#journalist safety`

---

<a id="item-world-news-3"></a>
### [Cuban Leaders Rally Against Reported US Attack on Havana](https://www.aljazeera.com/news-analysis/2026/12/30/how-are-cubans-reacting-to-the-us-attack-on-havana?traffic_source=rss) ⭐️ 7.0/10

Cuban leaders are rallying against reported US attacks and calling for unity as uncertainty lingers over Havana, according to a brief Al Jazeera analysis. The item does not provide details on the attack's scale, independent confirmation, casualties, or diplomatic consequences.

rss · Al Jazeera · Dec 30, 22:42

**「Background」** On December 28, 2026, the United States launched an attack targeting Cuban military facilities and naval shipyards in Havana Harbor, conducted by US Southern Command, according to Wikipedia. Al Jazeera reported that the strikes hit a military facility and a naval shipyard in Havana, with the US claiming to have destroyed drone and missile sites that posed a threat to the United States.

**「Impact」** Cuba's foreign minister said Havana is suspending diplomatic relations with Washington and halting all cooperation on deportations following the US strikes, POLITICO reported.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_United_States_attack_on_Cuba">2026 United States attack on Cuba - Wikipedia</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | US - Cuba ... | Al Jazeera</a></li>
<li><a href="https://www.politico.com/news/2026/12/28/cuba-suspends-diplomatic-relations-with-the-us-01228251">Cuba suspends diplomatic relations with the US - POLITICO</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#US-Cuba relations`, `#military conflict`, `#international reaction`, `#geopolitics`

---

<a id="item-world-news-4"></a>
### [Israeli Strike in Tripoli Is First in Northern Lebanon Since June](https://www.aljazeera.com/news/2026/12/30/israeli-strike-in-tripoli-marks-first-attack-in-northern-lebanon-since-june?traffic_source=rss) ⭐️ 7.0/10

An Israeli drone struck a Syrian passenger bus in northern Lebanon on December 30, the first Israeli attack in the area since June, according to Al Jazeera. Israel's military said the bus was carrying an arms shipment for Hezbollah, while the Lebanese army said no weapons were found. The report did not include casualty figures or independent verification of either account.

rss · Al Jazeera · Dec 30, 20:40

**「Background」** The strike occurred during the war in Lebanon that began on 2 March 2026 between Israel and Hezbollah, with Israel invading parts of Lebanon, according to Wikipedia's account.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Lebanon_war">2026 Lebanon war - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Israel-Hezbollah`, `#Lebanon`, `#Middle East conflict`, `#Military strikes`, `#Regional security`

---

<a id="item-world-news-5"></a>
### [Kremlin Says New Ukraine Peace Talks Could Begin in January](https://www.aljazeera.com/news/2026/12/30/new-ukraine-peace-talks-possible-in-january-kremlin-says?traffic_source=rss) ⭐️ 7.0/10

The Kremlin said new Ukraine peace talks could take place in January after President Vladimir Putin told President Donald Trump by phone that he wants a "comprehensive" settlement rather than a pause. The statement signaled willingness rather than a concrete breakthrough: no ceasefire, agreed framework, date, venue, or participant list was announced.

rss · Al Jazeera · Dec 30, 20:26

**「Background」** Peace talks to end the war have taken place in several rounds since Russia's full-scale invasion in February 2022, following the earlier Minsk agreements.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Peace_negotiations_in_the_Russo-Ukrainian_war_%282022%E2%80%93present%29">Peace negotiations in the Russo- Ukrainian war... - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Ukraine war`, `#Russia-Ukraine diplomacy`, `#Trump-Putin call`, `#peace negotiations`, `#geopolitics`

---

<a id="item-world-news-6"></a>
### [Guterres Praises UNIFIL as Lebanon Peacekeeping Mandate Ends](https://www.aljazeera.com/news/2026/12/31/guterres-praises-unifil-mission-in-lebanon-as-peacekeepers-mandate-ends?traffic_source=rss) ⭐️ 6.0/10

The United Nations Interim Force in Lebanon \(UNIFIL\) has reached the end of its mandate, and UN Secretary-General António Guterres praised the peacekeeping mission. Despite the mandate ending, the force is set to complete its withdrawal from Lebanon by the end of 2027.

rss · Al Jazeera · Dec 31, 03:03

**「Background」** UNIFIL has been deployed in southern Lebanon for nearly half a century, and its mandate was set to expire on 31 December 2026, the mission confirmed in November. In December, Lebanon cautiously welcomed a UN resolution on a phased peacekeeper withdrawal, with Salam writing on social media that it addressed several of Lebanon's demands.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/18/lebanon-cautiously-welcomes-un-resolution-on-phased-peacekeeper-withdrawal">Lebanon cautiously welcomes UN resolution on phased... | Al Jazeera</a></li>
<li><a href="https://breakinghour.blog/article/unifil-begin-withdrawal-lebanon-mandate-ends">UNIFIL to Begin Withdrawal as Lebanon Mandate Ends</a></li>

</ul>
</details>

**Tags**: `#UNIFIL`, `#Lebanon`, `#UN peacekeeping`, `#Middle East`, `#Israel-Lebanon border`

---

<a id="item-world-news-7"></a>
### [Papua riots kill at least 62 as leaders call for peace talks](https://www.aljazeera.com/news/2026/12/31/indonesias-papua-trapped-in-a-spiral-of-violence-decades-after-dutch-rule?traffic_source=rss) ⭐️ 6.0/10

Riots in Indonesia’s Papua region have reportedly killed at least 62 people, and Papuan leaders are calling for peace talks. The report frames the violence as part of a conflict dating to the end of Dutch colonial rule, without detailing the actors involved or the proposed talks.

rss · Al Jazeera · Dec 31, 02:33

**「Background」** The riots followed a 1 December confrontation in Southeast Sulawesi between pro-independence Papuan students, a pro-Indonesian mob and security forces that left two students dead, according to Wikipedia and ABC reporting. Protests spread across several Papua regions after a WhatsApp voice note circulated claiming that 18 Papuans had died, a rumour that helped trigger the unrest.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Papua_riots">2026 Papua riots - Wikipedia</a></li>
<li><a href="https://www.abc.net.au/news/2026-12-12/papua-forgotten-independence-war-on-australia-doorstep/107484492">Papua a &#x27;ticking time bomb&#x27; as riots erupt amid independence...</a></li>
<li><a href="https://www.thejakartapost.com/indonesia/2026/12/04/at-least-62-killed-in-papua-riots-since-tuesday">At least 62 killed in Papua riots since Tuesday... - The Jakarta Post</a></li>

</ul>
</details>

**Tags**: `#Papua conflict`, `#Indonesia`, `#humanitarian crisis`, `#peace talks`, `#regional security`

---

<a id="item-world-news-8"></a>
### [UN Urges Action on Detention of Cuban Opposition Leader](https://www.aljazeera.com/news/2026/12/31/un-calls-for-urgent-action-over-cuba-opposition-leaders-detention?traffic_source=rss) ⭐️ 6.0/10

The United Nations has called for urgent action over the detention of a Cuban opposition leader. Rights groups report a surge in arrests and surveillance of dissidents under the Cuban government following U.S. strikes on the country. The source does not identify the detained leader, give the detention date, or quantify the reported arrests.

rss · Al Jazeera · Dec 31, 01:25

**「Background」** The UN appeal follows a U.S. airstrike on Cuba on Monday and a UN Security Council emergency meeting requested by Cuba on Tuesday, where members condemned the attack. The United States was described as diplomatically isolated at that session, with allies and other powers demanding evidence to justify the bombing.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/29/world/americas/us-trump-cuba-strikes-un-security-council.html">World Leaders Condemn U . S . Strike on Cuba but Show Little Will to...</a></li>
<li><a href="https://news.cgtn.com/news/2026-12-30/UN-Security-Council-holds-emergency-meeting-on-Cuba-1ThOwiNMMJa/p.html">US strikes on Cuba draw condemnation at UNSC emergency... - CGTN</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/29/us-isolated-un-security-council-condemn-attack-cuba-trump">US isolated as UN security council members condemn attack on Cuba</a></li>

</ul>
</details>

**Tags**: `#Cuba`, `#human rights`, `#United Nations`, `#political detention`, `#US-Cuba relations`

---

<a id="item-world-news-9"></a>
### [Record-breaking winter storm batters California, affecting millions](https://www.aljazeera.com/video/newsfeed/2026/12/31/california-hit-with-record-breaking-storm-impacting-millions?traffic_source=rss) ⭐️ 6.0/10

A powerful, record-breaking winter storm is battering California with blizzards and flash floods, affecting millions of people, according to Al Jazeera. The video newsfeed item did not include casualty figures, damage estimates, or details of the official response.

rss · Al Jazeera · Dec 31, 00:30

**「Background」** Forecasters had warned that a major winter storm tied to an atmospheric river would cross the United States and threaten California with heavy rain, snow and flash flooding \(tool-1-3\). Al Jazeera's fuller report said more than 80 cm \(2.6 feet\) of snow fell in 12 hours at one ski resort, while rising floodwaters forced evacuations elsewhere \(tool-1-2\).

**「Impact」** Governor Newsom warned that saturated ground, heavy rainfall and strong winds raise the risk of flooding, debris flows, downed trees, power outages and significant infrastructure damage, and directed a 24/7 state response \(tool-3-3\). Weather.com reported the storms could have life-threatening impacts into the new year \(tool-3-2\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/video/newsfeed/2026/12/31/california-hit-with-record-breaking-storm-impacting-millions">California hit with record breaking storm , impacting millions | Weather</a></li>
<li><a href="https://en.as.com/latest_news/what-is-an-atmospheric-river-major-storm-threatens-california-where-heavy-rain-snow-and-flash-flooding-could-hit-this-week-f202612-n/">What is an atmospheric river? Major storm threatens California ...</a></li>
<li><a href="https://weather.com/2026/12/30/storms/severe/liveblogs/blinding-snow-pounding-rain-from-atmospheric-river-batter-california">Monster storms slam CA with rain, winds, floods and snow</a></li>
<li><a href="https://www.gov.ca.gov/2026/12/28/governor-newsom-warns-californians-of-dangerous-storms-directs-24-7-state-response/">Governor Newsom warns Californians of dangerous storms ...</a></li>

</ul>
</details>

**Tags**: `#extreme weather`, `#California`, `#natural disaster`, `#infrastructure`

---

<a id="item-world-news-10"></a>
### [Sudan Presents UN With Evidence of Ethiopia-Linked Drone Attacks](https://www.aljazeera.com/video/newsfeed/2026/12/30/30-12-clip-sudan-accuses-ethiopia-rsf-attacks?traffic_source=rss) ⭐️ 6.0/10

Sudan’s foreign minister accused Ethiopia of allowing its territory to be used for attacks and presented evidence to the United Nations, according to Al Jazeera. The supplied account does not detail the evidence, casualties, or Ethiopia’s response.

rss · Al Jazeera · Dec 30, 21:48

**「Background」** Sudan had already lodged complaints with the UN Security Council and the African Union’s Peace and Security Council in early November 2026 over deadly drone attacks, Al Jazeera reported. Sudanese officials said they had documented 70 attacks between February and October 2026 involving 187 drones and hundreds of casualties.

**「Impact」** Ethiopia denies the allegation, according to The National, so the UN presentation remains an accusation rather than a verified finding. The National also reported that drones accounted for nearly 73% of the 2,230 verified civilian deaths in Sudan between January and October.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/video/newsfeed/2026/12/30/30-12-clip-sudan-accuses-ethiopia-rsf-attacks">Sudan presents UN with evidence of drone attacks from Ethiopia Sudan files complaints against Ethiopia with UN over deadly ... Sudan Files Drone Complaint Against Ethiopia at UN and ... Sudan Documents 70 Drone Attacks from Ethiopia Targeting ... RSF Drone Strikes on Sudanese Infrastructure and Accusations ... Security Council LIVE: Drones, displacement and a widening ... UN Security Council to hold emergency talks as Sudan accuses ...</a></li>
<li><a href="https://www.aljazeera.com/news/2026/11/2/sudan-files-complaints-against-ethiopia-with-un-over-deadly-drone-spree">Sudan files complaints against Ethiopia with UN over deadly ...</a></li>
<li><a href="https://www.thenationalnews.com/news/mena/2026/12/14/sudans-military-says-rsf-drones-attacked-khartoum-causing-casualties-and-damage/">Sudan &#x27;s military says RSF drones attacked Khartoum, causing...</a></li>

</ul>
</details>

**Tags**: `#Sudan`, `#Ethiopia`, `#drone attacks`, `#UN diplomacy`, `#regional conflict`

---

<a id="item-world-news-11"></a>
### [Greece to Enforce Under-15 Social Media Ban From January 1](https://www.aljazeera.com/news/2026/12/30/greece-to-enforce-social-media-ban-for-under-15s-from-january-1?traffic_source=rss) ⭐️ 6.0/10

Greece will begin enforcing a social media ban for children under 15 on January 1, Al Jazeera reports. The report places Greece alongside Australia, the UK, Italy, France and Norway, which it says have adopted or announced similar bans; it does not detail enforcement mechanisms, covered platforms or penalties.

rss · Al Jazeera · Dec 30, 20:35

**「Background」** Reuters reported on October 23, 2026, that Greece's parliament had approved the under-15 social media ban amid concerns over children's health and safety. Reporting on the rollout says age verification will be required on major platforms.

<details><summary>References</summary>
<ul>
<li><a href="https://www.straitstimes.com/world/europe/greece-to-enforce-social-media-ban-for-children-from-jan-1">Greece to enforce social media ban for children from Jan 1</a></li>
<li><a href="https://www.reuters.com/legal/litigation/greece-passes-social-media-ban-children-under-15-2026-10-23/">Greece passes social media ban for children under 15 | Reuters</a></li>

</ul>
</details>

**Tags**: `#social media regulation`, `#youth online safety`, `#Greece`, `#digital policy`, `#international comparison`

---
{% endraw %}
