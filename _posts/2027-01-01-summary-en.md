---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 67 items, 22 important content pieces were selected

---

**Technology News**
1. [River-1-Base: 2.66T Open-Weight Model With Naming License](#item-tech-news-1) ⭐️ 8.0/10
2. [Report: ChatGPT Desktop Uploaded Code With Privacy Switches Off](#item-tech-news-2) ⭐️ 8.0/10
3. [Grok 5 closed beta and River-1-Base open weights](#item-tech-news-3) ⭐️ 8.0/10
4. [KeygraphHQ's Shannon AI Pentester Trends on GitHub](#item-tech-news-4) ⭐️ 7.0/10
5. [nv-uefi-unlocker: Rust UEFI NVIDIA GPU unlocker claims broad RTX/GTX support](#item-tech-news-5) ⭐️ 7.0/10
6. [Bryan Cantrill Essay Asks Why Occupations Survive Automation](#item-tech-news-6) ⭐️ 7.0/10
7. [Researcher alleges Claude Desktop sent plaintext chat titles to Sift](#item-tech-news-7) ⭐️ 7.0/10
8. [Brendan Gregg Publishes Performance Prompts for LLM Agents](#item-tech-news-8) ⭐️ 7.0/10
9. [unkernel compiles a real Linux kernel to native WebAssembly](#item-tech-news-9) ⭐️ 7.0/10
10. [ReconX Finds iPhone Attack Code on Over 2,000 Websites](#item-tech-news-10) ⭐️ 7.0/10

**Technology Blog**
1. [Moral Mazes and the Real Rules of Big Tech](#item-tech-blog-1) ⭐️ 7.0/10

**Financial News**
1. [Trump signs law banning Chinese-linked cars in U.S. until at least 2042](#item-finance-news-1) ⭐️ 8.0/10

**World News**
1. [US sets 15% copper tariff, rising to 30% in 2028](#item-world-news-1) ⭐️ 7.0/10
2. [Kenya Funding Shortfalls Put 625,000 Refugees at Risk of Losing Food Aid](#item-world-news-2) ⭐️ 7.0/10
3. [US Raises Tariffs on Canadian Autos to 35 Percent](#item-world-news-3) ⭐️ 7.0/10
4. [Trump Says 'Nothing Imminent' on Iran; Tehran Warns 'Ready for War'](#item-world-news-4) ⭐️ 7.0/10
5. [Xi Urges Taiwanese to Support Reunification in New Year Address](#item-world-news-5) ⭐️ 7.0/10
6. [DR Congo and rebel alliance announce humanitarian pause](#item-world-news-6) ⭐️ 7.0/10
7. [Pakistan reports 23 soldiers and 45 fighters killed in two provinces](#item-world-news-7) ⭐️ 7.0/10
8. [Kim Jong Un Urges Cuba to Defend Sovereignty After US Strikes](#item-world-news-8) ⭐️ 6.0/10
9. [Trump Memo Invokes 1954 Communist Control Act Over Cuba Ties](#item-world-news-9) ⭐️ 6.0/10
10. [UN condemns Sudan hotel drone strike that killed Al Jazeera cameraman](#item-world-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [River-1-Base: 2.66T Open-Weight Model With Naming License](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI has announced the release of River-1-Base, a 2.66-trillion-parameter open-weight model, with weights on Hugging Face under a permissive license that requires downstream models to keep “River” in their names. The company also proposed free access to Kimi 3.1 Pro and DeepSeek V4.1 Flash in exchange for sharing model traces. The item provides limited technical detail, benchmarks, or independent validation.

hackernews · jasondavies · Dec 31, 18:35 · [Discussion](https://news.ycombinator.com/item?id=51136885)

**「Background」** Open-weight releases make weights downloadable, but their practical openness depends on license terms. River-1-Base is a mixture-of-experts base model with 50.4x sparsity, according to a comparison with DeepSeek-V4-Pro-Base and Kimi K3.1 Pro, and River AI was founded by former xAI co-founder Igor Babuschkin.

**「Impact」** The native 1M-token context and 52.8B active parameters per token make River-1-Base relevant for long-context workloads, while the naming condition affects how derivative models can be branded and distributed.

**「Community Discussion」** Commenters treated the trace-sharing offer as an explicit tradeoff: one said they would share some conversations but not others. Another praised the naming requirement as a way to prevent downstream models from obscuring their origin, and one asked whether 2.66T parameters makes it the largest open-weight model.

<details><summary>References</summary>
<ul>
<li><a href="https://en.aistacknav.com/river-1-base-vs-deepseek-v4-pro-base-vs-kimi-k3-1-pro-architecture-license/">River-1-Base vs. DeepSeek-V4 and Kimi K3.1 Pro - AI Stack Nav</a></li>
<li><a href="https://officechai.com/ai/former-xai-cofounder-igor-babuschkins-river-ai-releases-2-66-trillion-parameter-open-model-built-by-4-people-in-60-days-says-it-beats-deepseek-v4-pro-base/">Former XAI Cofounder Igor Babuschkin&#x27;s River AI Releases 2.66 ...</a></li>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>

</ul>
</details>

**Tags**: `#open-weight models`, `#large language models`, `#model licensing`, `#AI industry`, `#privacy`

---

<a id="item-tech-news-2"></a>
### [Report: ChatGPT Desktop Uploaded Code With Privacy Switches Off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

A December 31 report by Mooth alleges that the ChatGPT/Codex desktop app on macOS 26.1218.102019 uploaded local repository changes in plaintext even when training and analytics were disabled, with each upload capped at 1 MiB and triggered even by a "hi" prompt. The report, based on decompilation and VM packet capture, says the codex\_turn\_diff\_event sent uncommitted changes and files not excluded by .gitignore without sensitive-information filtering. OpenAI's Tibo Sottiaux responded that training-off is enforced server-side and was respected, but acknowledged a June bug that sent local code changes after a turn even when analytics was off.

hackernews · ff00rr · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「Background」** Codex is OpenAI's coding agent, available as a desktop app and a command-line tool; the desktop app exposes separate training-data and analytics controls. The report follows a November independent Codex audit that identified a Git diff analytics event, which the reporter sought to verify in the current desktop release.

**「Impact」** Developers with sensitive repositories should verify the fix before relying on the desktop app's analytics toggle to prevent code-diff uploads; the report's author recommends the CLI for such repositories.

**「Community Discussion」** Commenters focused on the reported lack of filename filtering and secret redaction for untracked files outside .gitignore, and questioned whether CLI coding agents are inherently safer than desktop apps.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics ...</a></li>

</ul>
</details>

**Tags**: `#privacy`, `#AI coding agents`, `#ChatGPT/Codex`, `#data exfiltration`, `#software bugs`

---

<a id="item-tech-news-3"></a>
### [Grok 5 closed beta and River-1-Base open weights](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceX Super Intelligence announced Grok 5 and opened a closed beta, claiming a 1.8-trillion-parameter looped transformer trained on 100 trillion tokens with a new C++ stack across 220,000 NVIDIA GPUs in 11 days, at a median 86% of rated rack power. The company says internal SpaceX and Tesla engineering benchmarks put it ahead of public models, while the post cites an Artificial Analysis score of 60, equal to Gemini 4 Neon and 25 points above Grok 4.7; the author could not access the beta. Separately, River released River-1-Base, a 2.66-trillion-parameter open-weight model with 52.8 billion active parameters and a 1-million-token context, trained by a four-person team in about 60 days. Its 5.32 TB checkpoint is on Hugging Face under a custom license requiring downstream models to include “River” in their names, and the author had not yet tried it.

hackernews · jdoliner · Dec 31, 20:43 · [Discussion](https://news.ycombinator.com/item?id=51138528)

**「Background」** Grok is SpaceXSI's generative AI model series, first released as a chatbot in November 2023 and later integrated with X and Tesla vehicles. The source identifies Grok 4.7 as SpaceXSI's previous strongest model, making Grok 5 its next frontier release.

**「Impact」** Developers who want to use River-1-Base must plan for a 5.32 TB checkpoint download and a custom license that requires any downstream model to carry “River” in its name; Grok 5, by contrast, is available only through a closed beta the author could not access.

**「Community discussion」** Commenters welcomed the unusually detailed training disclosure and the emphasis on reducing refusals; one argued that easy provider switching makes respectful treatment the main moat, while another praised the RL-stack and throughput work. A separate thread questioned whether labs are converging on the same optimizations or finding different ones that yield similar results.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Grok_%28chatbot%29">Grok (chatbot) - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Grok 5`, `#large language models`, `#model architecture`, `#AI safety`, `#Hacker News`

---

<a id="item-tech-news-4"></a>
### [KeygraphHQ's Shannon AI Pentester Trends on GitHub](https://github.com/KeygraphHQ/shannon) ⭐️ 7.0/10

Shannon, KeygraphHQ's TypeScript AI pentester for web applications and APIs, is trending on GitHub's daily list with 56,044 total stars and 207 stars added today. The project claims it analyzes source code to identify attack vectors and executes real exploits to prove vulnerabilities before production.

github · KeygraphHQ · Jan 1, 03:29

**「Background」** Shannon's workflow is described as a multi-stage pipeline: white-box analysis of application source code, reconnaissance and mapping of logic flows, and automated exploitation using browser and command-line tools \(tool-1-1, tool-1-2\).

**「Impact」** Teams evaluating Shannon would need to provide access to the application's source code and a running target, because the tool pairs white-box analysis with live exploitation rather than static scanning alone \(tool-3-2, tool-3-3\).

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/KeygraphHQ/shannon">GitHub - KeygraphHQ / shannon : Shannon is an AI pentester for...</a></li>
<li><a href="https://www.linkedin.com/posts/opsmartin_github-keygraphhqshannon-fully-autonomous-activity-7425961772727066624-a786">GitHub - KeygraphHQ / shannon : Shannon Lite is an autonomous...</a></li>
<li><a href="https://serenitiesai.com/articles/shannon-ai-hacker-autonomous-pentester">Shannon AI : Autonomous Pentester That Found 7 Zero-Days</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#penetration testing`, `#TypeScript`, `#developer tools`, `#GitHub trending`

---

<a id="item-tech-news-5"></a>
### [nv-uefi-unlocker: Rust UEFI NVIDIA GPU unlocker claims broad RTX/GTX support](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 7.0/10

physicsdolphin/nv-uefi-unlocker, a Rust-based UEFI pre-driver NVIDIA GPU unlocker, is trending on GitHub with claims of support for most RTX 20/30/40 and GTX 16 series systems. The repository describes a chain from a SEC2 scrubber through FWSEC/WPR2 and a signed booter to a general-purpose arbitrary-PLM-attack falcgen payload, targeting Windows, Linux, Hackintosh, and other EFI-bootable systems. It lists 7,917 total stars and 1,774 stars today, but the supplied metadata contains no implementation details, security analysis, or independent validation.

github · physicsdolphin · Jan 1, 03:29

**「Background」** UEFI pre-driver tools execute during firmware boot before the operating system loads its GPU driver, so they target EFI-bootable systems rather than a normal driver install. A HotRepo listing describes nv-uefi-unlocker as lifting NVIDIA's half-rate tensor-core cap on GeForce GTX 16 and RTX 20/30/40 cards without flashing VBIOS.

**「Impact」** For owners of the listed GPUs, using the tool would require an EFI boot and execution before the NVIDIA driver loads; the repository's compatibility and safety claims remain unverified in the supplied material.

<details><summary>References</summary>
<ul>
<li><a href="https://hotrepo.ai/physicsdolphin/nv-uefi-unlocker">physicsdolphin / nv - uefi - unlocker : Unlock GeForce tensor... | HotRepo</a></li>

</ul>
</details>

**Tags**: `#UEFI`, `#NVIDIA GPU`, `#firmware modding`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-6"></a>
### [Bryan Cantrill Essay Asks Why Occupations Survive Automation](https://bcantrill.dtrace.org/2026/12/31/what-do-people-do-all-day/) ⭐️ 7.0/10

Bryan Cantrill's essay "What Do People Do All Day?" examines why occupations persist amid automation, arguing that jobs survive because they serve roles beyond access to information. Its most surprising example is the real estate agent: even after the profession's monopoly over property listings was cracked decades ago, agents did not disappear. The piece is a reflective commentary rather than a report of a new technical development.

hackernews · todsacerdoti · Dec 31, 23:45 · [Discussion](https://news.ycombinator.com/item?id=51140369)

**「Background」** The title echoes Richard Scarry's classic children's book What Do People Do All Day?, which introduces young readers to a range of occupations.

**「Community Discussion」** Commenters generally liked the essay but split on whether it delivers an answer: one said the real-estate section poses the question without resolving it, while another challenged the premise that everyone must have one occupation and asked where leisure fits. A further commenter raised a quibble about the real-estate example.

<details><summary>References</summary>
<ul>
<li><a href="https://www.ozon.ru/product/what-do-people-do-all-day-skarri-richard-399583192/">What do people do all day | Скарри Ричард купить на OZON по...</a></li>

</ul>
</details>

**Tags**: `#automation`, `#AI and labor`, `#future of work`, `#technology commentary`, `#Hacker News discussion`

---

<a id="item-tech-news-7"></a>
### [Researcher alleges Claude Desktop sent plaintext chat titles to Sift](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

A researcher alleges that Claude Desktop sent plaintext titles of private conversations, along with account IDs and device fingerprints, to third-party fraud tracker Sift through a subdomain cloaked under anthropic.com. The allegation is based on macOS cache files and has not been independently confirmed in the supplied material. The researcher's account says the data was sent across background requests, including titles describing personal health queries.

hackernews · saaaaaam · Dec 31, 16:22 · [Discussion](https://news.ycombinator.com/item?id=51134890)

**「Background」** Sift, formerly Sift Science, is a third-party fraud-prevention service; the researcher's report describes a tracker loaded by Claude Desktop through an Anthropic-domain endpoint. Anthropic's Claude Desktop telemetry documentation says that when the app is configured with Google Cloud's Agent Platform, Amazon Bedrock, or Microsoft Foundry, conversation content is sent only to the configured inference endpoint.

**「Impact」** Because the allegation concerns plaintext conversation titles and device/account identifiers, privacy-sensitive users and enterprise administrators have a concrete reason to inspect Claude Desktop's outbound requests and telemetry settings before using it for confidential work.

**「Community discussion」** Commenters largely treated the report as indefensible, with one former Sift employee explaining that Sift is a fraud-prevention service that scores risk and can trigger extra authentication, while another argued that any telemetry should be assumed to collect everything. One commenter also questioned what the Claude Code binary contains.

<details><summary>References</summary>
<ul>
<li><a href="https://claude.com/docs/third-party/claude-desktop/telemetry">Telemetry and connections to Anthropic - Claude.ai Documentation</a></li>
<li><a href="https://www.arageek.com/en/researcher-says-claude-desktop-sent-private-chat-titles-to-fraud-tracker-sift-science">Claude Desktop Reportedly Sent Private Chat Titles to Fraud ...</a></li>

</ul>
</details>

**Tags**: `#privacy`, `#security`, `#AI assistants`, `#telemetry`, `#third-party tracking`

---

<a id="item-tech-news-8"></a>
### [Brendan Gregg Publishes Performance Prompts for LLM Agents](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

Brendan Gregg has published “Performance Prompts,” a set of prompts for software engineers using LLM agents to analyze and optimize performance. The post offers practical prompting guidance, while Hacker News commenters stress that results depend heavily on supplying profiling data and avoiding prompts that demand a fixed number of optimizations.

hackernews · mfrw · Dec 31, 12:15 · [Discussion](https://news.ycombinator.com/item?id=51131787)

**「Background」** Gregg has been giving talks on AI performance engineering and describes prompts, skills, and agents as a third era after performance math and performance tools.

**「Impact」** Engineers should expect to supply profiling or observability data before agent output is useful; one commenter reported that agents only do excellent performance work when given the right data.

**「Community Discussion」** Commenters debated prompt design: one said vague profiling requests produce lackluster results on already-fast native code, while another said agents can now run CPU profiles with little prompting but remain unreliable. A separate warning noted that asking for a fixed number of optimization areas can lead an agent to invent credible-sounding but invalid candidates.

<details><summary>References</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts - brendangregg.com</a></li>

</ul>
</details>

**Tags**: `#LLM agents`, `#performance engineering`, `#profiling`, `#prompt engineering`, `#software optimization`

---

<a id="item-tech-news-9"></a>
### [unkernel compiles a real Linux kernel to native WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

unkernel is a new open-source project from Pooya Parsa that describes itself as a real Linux kernel compiled to native WebAssembly, with syscalls handled directly by the kernel rather than through full-machine emulation. It runs in a browser and is being pitched as a lightweight sandbox for server-side code. The companion unkernel-rs package provides Rust and Python bindings for Linux 7.x micro-VMs using Wasmtime, and the project is already used by computerplease to run Linux machines inside Cloudflare Durable Objects.

rss · Simon Willison · Dec 31, 23:47

**「Background」** Earlier WebAssembly Linux setups such as v86 emulate an entire computer. unkernel instead compiles Linux 7.3.4 plus project patches into a single WebAssembly module, with syscalls, the scheduler, memory management, ext4 and TCP/IP running as compiled Wasm; its README credits Vercel as sponsor.

**「Impact」** Developers can run a Linux 7.x micro-VM from Python through unkernel-rs and Wasmtime, and the project is described as running under Node.js and current browsers; server-side sandboxing remains a stated potential rather than a demonstrated production capability.

<details><summary>References</summary>
<ul>
<li><a href="https://dev.to/jamilxt/linux-compiled-to-webassembly-how-unkernel-works-and-how-to-try-it-22ec">Linux Compiled to WebAssembly : How unkernel ... - DEV Community</a></li>
<li><a href="https://scanradar.site/news/unkernel-real-linux-kernel-webassembly-browser-tab-pooya-parsa">unkernel boots a real Linux kernel , compiled to WebAssembly , in...</a></li>
<li><a href="https://www.heise.de/en/news/unkernel-Linux-kernel-boots-in-browser-as-WebAssembly-in-under-a-second-11548889.html">unkernel: Linux kernel boots in browser as WebAssembly in ...</a></li>

</ul>
</details>

**Tags**: `#WebAssembly`, `#Linux kernel`, `#sandboxing`, `#open source`, `#virtualization`

---

<a id="item-tech-news-10"></a>
### [ReconX Finds iPhone Attack Code on Over 2,000 Websites](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 7.0/10

ReconX says it found DarkSword, Coruna and other iPhone attack tools on more than 2,000 websites as of December 30, with more than 500 of those sites belonging to public institutions, banks, schools, hospitals, enterprises and media. The tools are described as requiring no click or download: an iPhone that opens an infected page may be compromised. ReconX says DarkSword affects iOS 18.4 through 18.7.2 and can let attackers read messages, saved passwords and crypto wallets, and that attackers are targeting iOS 26 after succeeding on 26.0.0. The account comes from a Telegram summary and does not provide original research details, remediation status or independent verification.

telegram · zaihuapd · Dec 31, 07:55

**「Background」** DarkSword and Coruna are separate exploit kits with different version coverage: Coruna targets iOS 13–17.2.1, while DarkSword targets iOS 18.4–18.7.2, according to reporting on ReconX's findings.

**「Impact」** For affected users, the practical consequence is to update: Apple has shipped fixes in iOS 18.7.3 and iOS 26.3, with iOS 15.8.7 and 16.7.15 for older devices, according to AppleInsider; Google Cloud reports DarkSword chains six vulnerabilities, including CVE-2025-31277 patched in iOS 18.6.

<details><summary>References</summary>
<ul>
<li><a href="https://thenextweb.com/news/roll-call-iphone-attack-code-darksword-2000-websites">Roll Call and 2,000 websites carried iPhone attack code, ReconX says</a></li>
<li><a href="https://trashexpert.ru/news/mobile-news/reconx-iphone-attacks-2000-sites">ReconX нашла следы атак на iPhone более чем на 2000 сайтов</a></li>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain">The Proliferation of DarkSword : iOS Exploit Chain... | Google Cloud Blog</a></li>
<li><a href="https://appleinsider.com/articles/26/03/23/you-are-out-of-time-to-update-severe-ios-hack-code-leaks-to-everyone">Update now: Severe iOS hack code leaks to everyone</a></li>

</ul>
</details>

**Tags**: `#iOS安全`, `#零点击攻击`, `#Web安全`, `#漏洞研究`, `#网络安全`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [Moral Mazes and the Real Rules of Big Tech](https://seangoedecke.com/moral-mazes/) ⭐️ 7.0/10

rss · Sean Goedecke · Jan 1, 00:00

**「Background」** Sean Goedecke revisits Robert Jackall’s Moral Mazes, a study of 1980s megacorporations, to explain how large tech companies actually operate rather than how they ought to. Jackall’s method—examining incentives and hierarchy as practiced—remains useful, Goedecke argues, because engineers who reason from abstract ethics or technical merit often misread what gets rewarded.

**「Solution」** The central rule is to do what your manager wants: infer what your manager and their manager are rewarded for, and connect your work to it, while supporting your boss and avoiding public contradiction. Jackall’s observation that “details are pushed down and credit is pulled up” also explains risk-shifting: vague instructions let managers avoid accountability, so senior engineers are expected to make calls under uncertainty and absorb risk. Goedecke adds that corporate-speak functions as a polite fiction, allowing managers to describe make-work as a “key priority” without feeling deceptive when listeners understand the code; managers then judge who is “comfortable” enough to trust with bluntness or hints. He acknowledges Zvi Mowshowitz’s darker reading but argues the dynamics are not totalizing in his experience, and that coordination at scale always produces mazes—even among AI agents—so organizations should minimize them without expecting to eliminate them.

**「Takeaway」** Goedecke’s conclusion is that moral mazes are an unavoidable feature of large-scale coordination, not a problem to be solved once and for all. For anyone working in big tech, understanding these unwritten rules is more practical than judging them from first principles.

**Tags**: `#organizational dynamics`, `#engineering management`, `#career incentives`, `#tech workplace`, `#book review`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Trump signs law banning Chinese-linked cars in U.S. until at least 2042](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 8.0/10

President Trump signed legislation on Dec. 30 banning cars with Chinese ties, along with related software and connected-vehicle hardware, from being imported, manufactured or sold in the U.S. until at least 2042. The Commerce Department can extend the ban indefinitely, a ban on Chinese heavy trucks and buses is due by 2032, and violations carry civil penalties.

telegram · zaihuapd · Dec 31, 07:18

**「Background」** The bill, the Connected Vehicle Security Act of 2026, passed Congress with bipartisan support, with backers citing national security and protection of the U.S. auto industry.

**「Impact」** U.S. automakers and suppliers that rely on Chinese-linked connected-vehicle software or hardware will need to rework their supply chains, and heavy truck and bus makers face a 2032 deadline.

<details><summary>References</summary>
<ul>
<li><a href="https://thehill.com/homenews/administration/6310107-trump-chinese-car-ban-national-security/">Trump signs legislation banning Chinese cars through 2042</a></li>
<li><a href="https://www.cnbc.com/2026/12/16/connected-vehicle-security-act-china-cars.html">Senate passes bill banning Chinese automakers in U.S. until ...</a></li>
<li><a href="https://www.reuters.com/business/media-telecom/us-auto-industry-races-purge-chinese-connected-car-hardware-amid-federal-push-2026-07-21/">U.S. auto industry races to purge Chinese connected-car ...</a></li>

</ul>
</details>

**Tags**: `#US-China trade`, `#automotive policy`, `#import ban`, `#national security`, `#regulation`

---

## World News

<a id="item-world-news-1"></a>
### [US sets 15% copper tariff, rising to 30% in 2028](https://www.aljazeera.com/economy/2027/1/1/trump-announces-15-percent-tariff-on-copper-imports-to-us?traffic_source=rss) ⭐️ 7.0/10

The White House said a 15 percent tariff on copper imports into the United States will take effect Friday. The rate is scheduled to double to 30 percent in January 2028. The supplied account did not specify exemptions or the full product scope.

rss · Al Jazeera · Jan 1, 01:41

**「Background」** The Independent reported that the measure applies to refined copper imports and ends months of speculation over whether President Donald Trump would follow through on a threatened copper tariff. Borsatek reported that Trump also said he deemed it necessary and appropriate to negotiate with trade partners to regulate copper product imports.

**「Impact」** US buyers of refined copper will face the 15 percent duty from Friday; Chile accounts for 46 percent of US refined copper imports, followed by Canada, Congo, Peru and Mexico, according to CRU analyst Craig Lang. Lang also said US refined copper stocks total around 1.7 million metric tons, enough for one year of US consumption.

<details><summary>References</summary>
<ul>
<li><a href="https://www.independent.co.uk/news/world/americas/us-politics/trump-refined-copper-import-tariffs-b3110514.html">Trump slaps 15 % tariff on refined copper starting... | The Independent</a></li>
<li><a href="https://www.borsatek.com/en/abd-rafine-bakir-gumruk-vergisi/">US to impose 15 percent tariff on refined copper imports ... - Borsatek</a></li>
<li><a href="https://www.investing.com/news/forex-news/trump-signs-proclamation-imposing-15-import-duty-on-refined-copper-from-january-1-5108443">Trump imposes 15 % tariff on refined copper imports from January...</a></li>

</ul>
</details>

**Tags**: `#trade policy`, `#tariffs`, `#US economy`, `#global commodities`, `#international trade`

---

<a id="item-world-news-2"></a>
### [Kenya Funding Shortfalls Put 625,000 Refugees at Risk of Losing Food Aid](https://www.aljazeera.com/news/2027/1/1/kenya-aid-cuts-deepen-refugee-hunger?traffic_source=rss) ⭐️ 7.0/10

More than 625,000 refugees in Kenya risk losing food assistance because of funding shortfalls, Al Jazeera reports. The report does not identify the implementing agency, the size of the funding gap, or a timeline for the cuts.

rss · Al Jazeera · Jan 1, 00:32

**「Background」** The World Food Programme has warned that critical funding shortages are forcing it to reduce food assistance for refugees in Kenya to the lowest levels ever recorded. WFP and UNHCR have also jointly appealed for faster donor funding for humanitarian operations across 16 African countries.

<details><summary>References</summary>
<ul>
<li><a href="https://www.wfp.org/news/refugees-kenya-risk-worsening-hunger-wfp-faces-critical-funding-shortfall">Refugees in Kenya at risk of worsening hunger as WFP faces critical...</a></li>
<li><a href="https://www.unhcr.org/asia/news/news-releases/wfp-unhcr-issue-urgent-appeal-refugees-16-african-countries">WFP , UNHCR issue urgent appeal for refugees ... | UNHCR Asia Pacific</a></li>

</ul>
</details>

**Tags**: `#humanitarian crisis`, `#refugees`, `#food insecurity`, `#Kenya`, `#aid funding`

---

<a id="item-world-news-3"></a>
### [US Raises Tariffs on Canadian Autos to 35 Percent](https://www.aljazeera.com/news/2027/1/1/us-raises-tariffs-on-canadian-autos-from-25-to-35-percent?traffic_source=rss) ⭐️ 7.0/10

The United States has raised tariffs on Canadian automobiles from 25 percent to 35 percent, Al Jazeera reported. President Donald Trump said Canada had been "ripping us off for years" as he escalated trade tensions with the US's neighbor. The report did not specify the scope, effective date, or any Canadian response.

rss · Al Jazeera · Jan 1, 00:17

**「Background」** Before the change, Canadian autos faced a 25 percent tariff; Trump signed a proclamation raising that rate by 10 percentage points, the BBC reported. The White House said Canadian core automobile parts would also face a 35 percent ad valorem tariff, according to Newsefir.

**「Impact」** Canadian core automobile parts will also face a 35 percent ad valorem tariff, the White House said, extending the increase beyond finished vehicles. An analyst quoted by Newsefir said the hike, though below 50 percent, would still be meaningful for a Canadian auto and parts industry already under stress.

<details><summary>References</summary>
<ul>
<li><a href="https://www.newsefir.net/en/post/trump-canada-auto-tariffs-35">Trump raises tariffs on Canadian cars and auto parts to 35 ...</a></li>
<li><a href="https://www.bbc.com/news/articles/cxr556j571y1o">Trump raises US auto tariffs on Canada in trade war escalation</a></li>

</ul>
</details>

**Tags**: `#US-Canada trade`, `#tariffs`, `#automotive industry`, `#trade policy`, `#North America`

---

<a id="item-world-news-4"></a>
### [Trump Says 'Nothing Imminent' on Iran; Tehran Warns 'Ready for War'](https://www.aljazeera.com/news/2027/1/1/iranian-foreign-minister-says-tehran-ready-for-war-as-us-mulls-next-steps?traffic_source=rss) ⭐️ 7.0/10

US President Donald Trump said "nothing imminent" is planned on Iran, while Tehran warned it is "ready for war," according to Al Jazeera. Regional diplomatic efforts are intensifying amid fears of renewed hostilities between Washington and Tehran. The report does not specify a timeline for any US action or the participants in the diplomacy.

rss · Al Jazeera · Jan 1, 00:16

**「Background」** The latest exchange follows a period in which Washington has been weighing next steps on Iran and reports have circulated about possible renewed strikes, according to News18. Trump's comment came ahead of a New Year's Eve party at Mar-a-Lago, Iran International reported.

<details><summary>References</summary>
<ul>
<li><a href="https://www.news18.com/world/us-planning-fresh-strikes-on-iran-trump-says-nothing-imminent-but-theyre-misbehaving-as-war-continues-into-2027-ws-lrt-10491220.html">US Planning Fresh Strikes On Iran? Trump Says &#x27;Nothing ...</a></li>
<li><a href="https://www.iranintl.com/en/202701011812">Trump says no imminent strikes on Iran, warns Tehran is ...</a></li>

</ul>
</details>

**Tags**: `#US-Iran tensions`, `#Middle East diplomacy`, `#geopolitics`, `#military escalation risk`

---

<a id="item-world-news-5"></a>
### [Xi Urges Taiwanese to Support Reunification in New Year Address](https://www.aljazeera.com/news/2026/12/31/chinas-xi-urges-taiwanese-to-support-reunification-in-new-year-address?traffic_source=rss) ⭐️ 7.0/10

Chinese President Xi Jinping used his New Year address to urge people in Taiwan to support reunification with China. The appeal came days after US President Donald Trump suggested Taiwan was part of China, prompting concern in Taipei over US policy. The supplied account reports no new measures or timetable in Xi's address.

rss · Al Jazeera · Dec 31, 23:47

**「Background」** The address followed Trump's late-December social media post describing Taiwan as part of China, which Reuters said appeared at odds with longstanding US policy \(tool-1-2\). Taiwan's government rejected the characterization as "erroneous" and "unhelpful" to Taipei-Washington cooperation \(tool-1-1\). Reuters also reported that the remarks raised alarm in Taipei over a possible policy shift and prompted the opposition KMT to demand an explanation \(tool-1-3\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/28/world/asia/taiwan-trump-china-chips.html">Taiwan Rejects Trump ’s Claim That Island Is Part of China</a></li>
<li><a href="https://www.reuters.com/world/china/trump-calls-taiwan-part-china-social-media-post-2026-12-28/">Trump calls Taiwan part of China in social media post | Reuters</a></li>
<li><a href="https://www.reuters.com/world/china/trumps-taiwan-remarks-raise-concerns-over-us-policy-shift-2026-12-29/">Trump&#x27;s remarks raise concerns in Taiwan over US policy shift</a></li>

</ul>
</details>

**Tags**: `#Taiwan`, `#China`, `#Cross-Strait Relations`, `#US Foreign Policy`, `#Geopolitics`

---

<a id="item-world-news-6"></a>
### [DR Congo and rebel alliance announce humanitarian pause](https://www.aljazeera.com/news/2026/12/31/dr-congo-rebel-alliance-announce-humanitarian-pause-in-fighting?traffic_source=rss) ⭐️ 7.0/10

The Democratic Republic of the Congo and a rebel alliance announced a humanitarian pause in fighting that could open aid access to areas devastated by the Ebola virus. The announcement did not specify the pause's duration, verification, mediation, or territorial scope.

rss · Al Jazeera · Dec 31, 23:45

**「Background」** The 2026 Ebola epidemic has mainly affected eastern DR Congo and neighbouring countries, with initial cases reported in Ituri Province on 14 May 2026. At a UN Security Council meeting, the head of the World Health Organization called for a six-month humanitarian truce to let health teams contain the outbreak. Al Jazeera reported that the pause was agreed during talks in Qatar, was to last a month, and involved a rebel alliance that includes the Rwanda-backed M23 armed group.

**「Impact」** Aid groups could gain access to Ebola-affected areas only if the pause holds across the relevant territory; the announcement alone does not establish verification or scope.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Ebola_epidemic">2026 Ebola epidemic - Wikipedia</a></li>
<li><a href="https://news.un.org/en/story/2026/12/1168970">Humanitarian truce needed in DRC to contain Ebola , WHO... | UN News</a></li>
<li><a href="https://www.aljazeera.com/news/2026/12/31/dr-congo-rebel-alliance-announce-humanitarian-pause-in-fighting">DR Congo, rebel alliance announce ‘humanitarian pause’ in ...</a></li>

</ul>
</details>

**Tags**: `#DR Congo`, `#humanitarian pause`, `#armed conflict`, `#Ebola`, `#humanitarian access`

---

<a id="item-world-news-7"></a>
### [Pakistan reports 23 soldiers and 45 fighters killed in two provinces](https://www.aljazeera.com/news/2026/12/31/pakistan-says-23-soldiers-45-fighters-killed-in-two-provinces?traffic_source=rss) ⭐️ 7.0/10

Pakistan’s military said 23 soldiers and 45 fighters were killed in two provinces, Al Jazeera reported. It said 18 soldiers died in a drone attack on a security post in Balochistan near the Afghan border. The supplied excerpt did not identify the attackers or name the second province.

rss · Al Jazeera · Dec 31, 20:46

**「Background」** Balochistan has long been the site of an insurgency involving Baloch nationalist separatist groups and Islamist militants against the Pakistani government, according to Wikipedia.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Insurgency_in_Balochistan">Insurgency in Balochistan - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#Pakistan`, `#Balochistan`, `#security`, `#conflict`, `#Afghanistan border`

---

<a id="item-world-news-8"></a>
### [Kim Jong Un Urges Cuba to Defend Sovereignty After US Strikes](https://www.aljazeera.com/news/2027/1/1/kim-jong-un-urges-cuba-to-safeguard-its-sovereignty-following-us-strikes?traffic_source=rss) ⭐️ 6.0/10

North Korean leader Kim Jong Un urged Cuban President Miguel Díaz-Canel to defend Cuba’s sovereignty after US military strikes on the island, according to Al Jazeera. The report also said Kim praised advances in North Korea’s missile-defence capabilities. It did not detail the strikes, how the message was delivered, or any concrete North Korean commitment to Cuba.

rss · Al Jazeera · Jan 1, 02:47

**「Background」** The appeal followed reported US military strikes on Cuba. Outlook India reported that Kim condemned the strikes as a “barbaric” violation of sovereignty while saying he still had “good feelings” toward the United States; MSN reported that he said two new strategic missile units would be placed on combat alert in January.

<details><summary>References</summary>
<ul>
<li><a href="https://www.outlookindia.com/international/kim-jong-un-trump-nuclear-status-cuba-strike-2027">Kim Calls US Strike On Cuba &#x27;Barbaric&#x27; But Says He Has &#x27;Good ...</a></li>
<li><a href="https://www.msn.com/en-us/news/other/kim-jong-un-puts-two-missile-units-on-combat-alert-after-us-strikes-on-cuba/ar-AA2kH2jE">Kim Jong Un puts two missile units on combat alert after US ...</a></li>

</ul>
</details>

**Tags**: `#North Korea`, `#Cuba`, `#US foreign policy`, `#diplomacy`, `#missile defense`

---

<a id="item-world-news-9"></a>
### [Trump Memo Invokes 1954 Communist Control Act Over Cuba Ties](https://www.aljazeera.com/news/2027/1/1/trump-triggers-cold-war-era-anti-communist-law-to-target-ties-to-cuba?traffic_source=rss) ⭐️ 6.0/10

A presidential memo invokes the 1954 Communist Control Act and directs the US attorney general to determine how the law should apply to ties with Cuba, according to Al Jazeera. The memo does not specify targets, enforcement steps, or timing, so it is an instruction to assess application rather than a confirmed enforcement action.

rss · Al Jazeera · Jan 1, 02:18

**「Background」** The 1954 Communist Control Act is a Cold War-era statute that, according to reports on the memo, makes anyone who knowingly and willfully joins or remains in a covered communist-action group subject to penalties.

**「Impact」** People and organizations tied to Cuba's government face the prospect of federal investigation and possible penalties under the act, but the memo leaves the attorney general to decide whether liability applies, so no specific enforcement targets or timeline are established.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theepochtimes.com/us/trump-invokes-anti-communism-law-to-probe-cuba-tied-groups-6143492">Trump Invokes Anti- Communism Law to Probe Cuba -Tied Groups</a></li>
<li><a href="https://www.thegatewaypundit.com/2026/12/breaking-trump-invokes-communist-control-act-investigate-dsa/">BREAKING: Trump Invokes Communist Control Act to Investigate...</a></li>

</ul>
</details>

**Tags**: `#US-Cuba relations`, `#US foreign policy`, `#sanctions`, `#Cold War-era law`, `#Trump administration`

---

<a id="item-world-news-10"></a>
### [UN condemns Sudan hotel drone strike that killed Al Jazeera cameraman](https://www.aljazeera.com/video/newsfeed/2026/12/31/un-condemns-drone-strike-that-killed-al-jazeera-cameraman-in-sudan?traffic_source=rss) ⭐️ 6.0/10

UN spokesperson Stephane Dujarric condemned a drone strike on a hotel in Sudan that killed an Al Jazeera cameraman. The brief account did not identify the cameraman, the hotel's location, who launched the strike, or when it occurred.

rss · Al Jazeera · Dec 31, 21:17

**「Background」** The cameraman was Eltayib Hassan, who was in Gedaref in eastern Sudan covering the conflict between the Sudanese army and the Rapid Support Forces when the strike hit his hotel, according to Reporters Without Borders and the Committee to Protect Journalists. A Sudanese army source told Al Jazeera there were indications the Al Jazeera team was deliberately targeted in an RSF drone attack, while the RSF condemned the attack.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/31/al-jazeera-cameraman-killed-in-drone-strike-on-hotel-in-eastern-sudan">Drone attack kills Al Jazeera cameraman Eltayib Hassan in Sudan</a></li>
<li><a href="https://rsf.org/en/sudan-rsf-condemns-drone-attack-killed-al-jazeera-cameraman-al-tayeb-hassan-gedaref-and-calls">Sudan: RSF condemns drone attack that killed Al Jazeera ...</a></li>
<li><a href="https://cpj.org/2026/12/al-jazeera-cameraman-eltayib-hassan-killed-in-drone-strike-in-sudan/">Al Jazeera cameraman Eltayib Hassan killed in drone strike in ...</a></li>

</ul>
</details>

**Tags**: `#Sudan conflict`, `#press freedom`, `#UN`, `#drone strike`, `#Al Jazeera`

---
{% endraw %}
