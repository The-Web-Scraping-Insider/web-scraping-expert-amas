---
ama: 11
title: Bypassing Anti-Bot Systems with Ibrahim El Khalil Mlata, Anti-Bot Reverse Engineer
guests:
- reddit: mltibra
  name: Ibrahim El Khalil Mlata
  company: Freelance
  role: Web scraping / anti-bot engineer
date: '2026-10-01'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/
article: https://scrapeops.io/blog/why-diagnosis-beats-more-stealth/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- cloudflare
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- captchas
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
- mobile-apps-and-hidden-apis
- scraping-business-and-careers
questions_answered: 30
---

# AMA #11: Bypassing Anti-Bot Systems with Ibrahim El Khalil Mlata, Anti-Bot Reverse Engineer

**Guests:** Ibrahim El Khalil Mlata  
**Date:** 2026-10-01 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Cloudflare](../topics/cloudflare.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Mobile apps & hidden APIs](../topics/mobile-apps-and-hidden-apis.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/why-diagnosis-beats-more-stealth/). This file is the cleaned source transcript.

**Credit:** answers by Ibrahim El Khalil Mlata, from **Web Scraping Insider AMA #11** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [Behavioral simulation matters, but not as much as people think, and not everywhere most anti-bot systems don't even look at behavior, It…](#q-pbtxy3s)
2. [For example when you reverse akamai sensor data, and fake it with your own requests. How long it takes you to reverse?](#q-pbukg6b)
3. [What actually costs us money is a scraper coming back "successful" with a price matched to the wrong variant (500ml vs 1L, bundle vs single…](#q-pbx31ew)
4. [So Ibrahim when does randomizing your TLS/JA3 fingerprint actually become the detection signal itself?](#q-pc42a6y)
5. [I've watched a lot of effort go into mouse curves and typing jitter.](#q-pc54d1m)
6. [When do you go for the reverse engineering a bot manager?](#q-pbujoon)
7. [When a browser scraper keeps getting captchas, how do you decide whether a solver is worth adding or whether you need to fix the session…](#q-pc4iuq6)
8. [Has AI changed how quickly you can reverse engineer a new website or mobile app?](#q-pcrtg04)
9. [Do you have an example of a scraper that appeared to be working but was producing incorrect or incomplete data?](#q-pczg9um)
10. [Where should one look for savings first?](#q-pczmxz5)
11. [With all the proxies, unblockers, browser services and AI scraping tools available now what problem do you still often have to solve…](#q-pd1yl68)
12. [If we watched you work on a new scraping project today, which tools would we see you use that weren't part of your workflow a few years ago?](#q-pck849k)
13. [Will have some questions by tomorrow.](#q-pcyzvre)
14. [What small tools have quietly become part of the daily workflow over the last year?](#q-pczh17t)
15. [How do you approach debugging these blocks and maintaining a decent success rate over time?](#q-pd0mowt)
16. [Which techniques/knowledge would you say are essential for someone just learning how to reverse modern anti-bot client-side scripts?](#q-pd4r1ai)
17. [What started consuming the team's time at that scale that wasn't a issue when the operation was smaller?](#q-pd62ip5)
18. [When do YOU decide to reverse engineer a site, app, or anti-bot system instead of continuing to tune proxies and browser automation?](#q-pd0nc2d)
19. [If the client receives no HTTP response, how can we correlate a Chrome NetLog entry with an edge request when there is no response request…](#q-pd5b27a)
20. [Have you seen "AI made one engineer 10x" thumbnail claims on Twitter, Youtube?](#q-pd5nfc5)
21. [So for the agents you're building aragog that ian mentioned, what kinds of scraper failures can they reliably diagnose and repair today?](#q-pd5xo37)
22. [What do you investigate first, and what determines your initial approach?](#q-pd5yfgs)
23. [Which makes sense to me. What important costs does that leave out?](#q-pd62cz5)
24. [Question](#q-pd62sqy)
25. [What common advice about avoiding blocks do you now think is overstated?](#q-pd63lcv)
26. [Do you use AI tools to reverse engineer, for example sensrodata payload, i was thinking it’s going to soooo easy to reverse and deobfuscate…](#q-pd650h5)
27. [Across the different anti-bot systems you've dealt with, what makes one protected target manageable in-house and another one a constant…](#q-pd65br6)
28. [Any cool ideas you have planned for Jev with Antibots or Webscraping. True/False on Self repairing?](#q-pd6bl76)
29. [Mate, once you have something working against Akamai vs Cloudflare vs datadome vs Imperva, roughly how long before it breaks?](#q-pccyes1)
30. [A 403 alone doesnt really tell you what triggered it, could be the IP, request rate, TLS fingerprint, headers, cookies, browser…](#q-pcrv4zj)

---

<a id="q-pbtxy3s"></a>
## Behavioral simulation matters, but not as much as people think, and not everywhere most anti-bot systems don't even look at behavior, It…

*Topics: Scaling & infrastructure, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

good topic. one thing id love Ibrahim to address is whether behavioral simulation actually matters at scale or if most blocks come down to fingerprint mismatches before any behavior is even evaluated

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd607kc/)

behavioral simulation matters, but not as much as people think, and not everywhere most anti-bot systems don't even look at behavior, It usually shows up only in the more advanced challenges, like reCAPTCHA v3 Enterprise

---

<a id="q-pbukg6b"></a>
## For example when you reverse akamai sensor data, and fake it with your own requests. How long it takes you to reverse?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

For example when you reverse akamai sensor data, and fake it with your own requests.

How long it takes you to reverse? Days, weeks?

Even if you reverse it, how do you inject it while scraping, do you launch it with a browser instance with JS injection to override the obfuscated JS and VM coming with akamai?

Or is there anyway to do it just with curl_cffi or similar?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd671wl/)

sometimes it takes weeks, even more. anti-bots are getting a lot harder to reverse these days

for injection it depends. sometimes its just a simple js injection, sometimes you need a javascript engine to execute the script, no need for a whole browser, and in that case you can pair it with something like curl_cffi for the requests. other times you need to architect the whole solution properly so its easier to inject the sensor data and integrate it with the rest of the scraping system

---

<a id="q-pbx31ew"></a>
## What actually costs us money is a scraper coming back "successful" with a price matched to the wrong variant (500ml vs 1L, bundle vs single…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Monitoring, maintenance & data quality*

**Asker:**

We run competitor pricing across 6 marketplaces, roughly ~18K SKUs a week, and honestly the anti-bot side is the always boring part for me, we know within an hour if a proxy pool died. What actually costs us money is a scraper coming back "successful" with a price matched to the wrong variant (500ml vs 1L, bundle vs single unit, refurb vs new) and nobody catching it until margin looks off two weeks later

On your 100K-reviews-a-month pipeline same shape of problem?

What broke more often for you, the anti-bot layer or matching duplicate/near-duplicate listings across platforms?

Thankyou team for another AMA.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd649if/)

i see two things here. first, it sounds like a deduplication and validation pipeline is missing. you need to build one on top of something like pydantic, with extra metrics and log collection, plus a better monitoring and alerting system so you catch every detail about your scraping, wrong variants, bundles, refurb vs new etc. the good news is this part is fully in your control

the anti-bot side is different, its out of your control and needs continuous debugging and improvement no matter how good your setup is

**Asker:**

Makes sense, thanks. our setup is very scraper-centric and almost no real validation layer on top.

We log HTTP errors and proxy failures, but not "price jumped 80% vs last week" or "duplicate ASINs for same EAN".

If you had to keep it simple, would you start with schema validation only (pydantic), or add domain rules like price / pack-size sanity checks from day one?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe04gtv/)

Id do both from day one, but keep the domain rules simple. pydantic alone only tells you the data has the right shape, it wont catch a 1l price matched to a 500ml product, and thats exactly what costs you money

so start with schema validation plus a few basic rules, like price change vs last week above a threshold, pack size or variant mismatch, and duplicates for the same ean. flag them instead of dropping them, review what gets flagged, and add more rules over time based on what you actually find

---

<a id="q-pc42a6y"></a>
## So Ibrahim when does randomizing your TLS/JA3 fingerprint actually become the detection signal itself?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Okay this genuinely confused me. I read that rotating your TLS/JA3 fingerprint helps you avoid getting flagged, so I tried switching fingerprints every few requests on a small scraper I'm learning on. It got blocked *faster* than when I just left it on one fingerprint the whole time and didn't touch anything.

Someone in a Discord said "randomizing without a reason looks weirder than not randomizing at all" but couldn't really explain why, and I didn't want to just accept that without understanding it.

**So Ibrahim when does randomizing your TLS/JA3 fingerprint actually become the detection signal itself?** Like is there a wrong way to randomize that's worse than not doing it, and if so how would a beginner even notice that's whats happening instead of just thinking "guess this site is just strict" ?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd67g0r/)

remember this "too much stealth is a signal in itself". real users dont change their tls fingerprint every few requests, it stays the same for the whole session because its tied to their browser and os. so when the same ip or cookies show up with a new fingerprint every few requests, thats something no real browser does and you stand out more than if you did nothing

---

<a id="q-pc54d1m"></a>
## I've watched a lot of effort go into mouse curves and typing jitter.

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots, Residential, ISP & mobile proxies*

**Asker:**

I've watched a lot of effort go into mouse curves and typing jitter. Then the run gets flagged anyway, and when you trace it back, the account or IP was already burned before the first click.

Part of that is structural. A plain HTTP request to a JSON endpoint carries no mouse or keyboard signal at all. The defender only sees the IP and its ASN, the TLS and HTTP/2 fingerprint, and whatever cookie or account history comes with it. Behavior only counts where a sensor script actually runs in the page, like Akamai's sensor payload or reCAPTCHA v3's score.

So is mouse and keyboard simulation mostly wasted effort compared to account, device and IP reputation? Or is it measurable risk reduction on the targets that really collect it?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd67wou/)

for now it matters less than ip reputation and the other fingerprints like device, identity and browser. so yes most of the time the run is lost before behavior is even checked

what helps is detecting what kind of security system youre facing first. a regular anti-bot cares mostly about ip, tls and fingerprints, while anti-fraud systems give a lot more weight to biometrics and human behavior. once you know which one youre dealing with you know where to put your effort, and on anti-fraud targets behavior simulation is real risk reduction not wasted time

---

<a id="q-pbujoon"></a>
## When do you go for the reverse engineering a bot manager?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Choosing & benchmarking proxy providers*

**Asker:**

When do you go for the reverse engineering a bot manager?

Everyone knows that a good proxy, FP and behavioral stuff brings success rate but still only 1% go for the reverse engineering.

How do you do it, i mean when you start to think “ok, let’s go reverse it” ?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd60xbj/)

for me deciding to reverse engineer a bot manager is more of a business decision than a technical one. the question isn't "can i reverse it?" but "is it worth reversing?"

the main thing i look at is how stable the system is. if a bot manager stays the same for a long time then reverse engineering pays off, you do the hard work once and then you can generate valid tokens or payloads without a browser which is faster cheaper and scales way better

if the system changes all the time its usually not worth it. google SearchGuard is a good example, they push new versions constantly so anything you reverse breaks fast and you have to start over. you end up maintaining it forever instead of actually collecting data. in that case a solid setup with good proxies clean fingerprints and a real browser is the smarter move even if it costs more per request

---

<a id="q-pc4iuq6"></a>
## When a browser scraper keeps getting captchas, how do you decide whether a solver is worth adding or whether you need to fix the session…

*Topics: CAPTCHAs*

**Asker:**

when a browser scraper keeps getting captchas, how do you decide whether a solver is worth adding or whether you need to fix the session setup first? curious what you look at beyond solve rate — especially when a challenge gets accepted but the next request immediately triggers another one. where do you start debugging that?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd63att/)

it depends on the captcha youre dealing with. each one is sensitive to different things, some care about human behavior, some detect chrome extensions, some lean heavily on browser fingerprinting. with experience you build a basic knowledge of what each captcha looks at, and that tells you where to start

from there you can improve things at the browser level and the human behavior level first. then when it comes to the solver you decide which approach to use, either a solver chrome extension or building your own flow where you get the solution from the solver and submit it yourself with realistic mouse movement

i usually prefer the second option because solver extensions are detectable, and anti-bot engineers actively reverse engineer the solutions these solver services use, so relying on them out of the box can get you flagged even when the captcha itself is solved

---

<a id="q-pcrtg04"></a>
## Has AI changed how quickly you can reverse engineer a new website or mobile app?

*Topics: Mobile apps & hidden APIs, AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

still trying to build actual skills here, not just get answers handed to me. so genuinely asking, not rhetorical:

1. Has AI changed how quickly you can reverse engineer a new website or mobile app? Where does it save you real investigation time, and where do you still have to work things out yourself?
2. Can you walk through a recent investigation where AI helped you find the answer faster, or confidently sent you in the wrong direction?

appreciate you doing these, learning more from this sub than from any course I paid for lol

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd68lrq/)

1. yes, but mostly for an experienced engineer who knows how to use it and combine it with other tools, pentesting and re tools like frida, jadx etc. it saves me a lot of time on the investigation side. but llms dont have the knowledge that comes from real experience, so you still need the human intuition part, the gut feeling that tells you where to look
2. a recent one was reversing a mobile app using jadx, burp suite mcp and claude code. it helped me investigate the app and quickly identify which protections it was using, root detection, magisk detection, ssl pinning etc

---

<a id="q-pczg9um"></a>
## Do you have an example of a scraper that appeared to be working but was producing incorrect or incomplete data?

**Asker:**

When working for a company, whose decision is based on data, the scenario that actually worries me is a report that looks completely normal and is wrong, because that's the one that reaches a leadership review before anyone catches it.

Do you have an example of a scraper that appeared to be working but was producing incorrect or incomplete data? How was it discovered, and what do you now check to catch that kind of failure??

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd62pch/)

from my experience the best way to catch this is to compare the scraped data with whats actually live on the website. you can do it manually from time to time as a data quality check, just pick a random sample and verify it against the site. if you can automate this check even better, that way you catch the problem before it ever reaches a report

---

<a id="q-pczmxz5"></a>
## Where should one look for savings first?

*Topics: Scraping businesses, careers & the market*

**Asker:**

Consider a small team that is spending too much to scrape a handful of difficult sites. Where should one look for savings first? Which cost-cutting ideas tend to create more work than they save? It will be great to have your perspective on this, since you have been freelancer yourself, you must have thoughts on where the client could save money.

My test for any tool is: does it save enough hours a month to cover its own fee. Half the "savings" I have tried just moved the work somewhere else, either its manual cleaning or hiring people off upwork/freelancer to do a quick one.

**Asker:**

Hope u/mltibra you circle back to this.

Because I know many small teams burning $$ on cheap/quick scrapers

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdtaj6s/)

i think the best place to start is understanding your scraping setup really well. that means doing an audit, collect all your performance data and analyze it. how many sources do you have?, which tools are you using the most?, are there scrapers running on a browser that could switch to pure http?, are some scrapers using residential proxies when datacenter ones would work just fine? ....and so on

collect as much data as you can, analyze it, and where youre not sure, run AB tests before changing anything. you can do this once and then repeat it once a year or so, kind of like a KYC but for your scraping project. most of the savings usually come from there, not from switching to a cheaper tool

---

<a id="q-pd1yl68"></a>
## With all the proxies, unblockers, browser services and AI scraping tools available now what problem do you still often have to solve…

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Welcome to our subreddit Ibrahim!

With all the proxies, unblockers, browser services and AI scraping tools available now what problem do you still often have to solve yourself that the market doesn't do or charges too much for? Like what do you wish the market handled better?

Have you ever concluded that a target was technically scrapable but not worth the cost or ongoing maintenance? What led you to that decision?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdtbhzt/)

1. i think the main problem now is that clients often dont know which solution is the best fit for their problem. there are so many tools out there, so vendors should focus more on understanding the clients business needs and requirements, not just the technical ones. that saves a lot of time and helps build the right solution from the start instead of adapting later
2. yes, sometimes it just makes more sense to look for a ready dataset or an official api instead of building and maintaining a hard scraper for that specific source. if the data already exists somewhere for a reasonable price, fighting the anti-bot every week isnt worth it

---

<a id="q-pck849k"></a>
## If we watched you work on a new scraping project today, which tools would we see you use that weren't part of your workflow a few years ago?

**Asker:**

If we watched you work on a new scraping project today, which tools would we see you use that weren't part of your workflow a few years ago? Which have made the biggest difference, and for what tasks?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd63t9s/)

you would definitely see claude code, along with some mcps, skills and tools ive set up around it. its made the biggest difference in site analysis and discovery, debugging, and actually building the scraper, all of that is way faster and easier now than it was a few years ago

---

<a id="q-pcyzvre"></a>
## Will have some questions by tomorrow.

**Asker:**

Will have some questions by tomorrow.

**Asker:**

Any buy decision I bring to leadership needs cost per success, or it's a brand comparison and not a real decision. You have the skills to build custom approaches for difficult targets. I don’t; I rely on engineers.

When do you still choose a web scraping API or unblocker, and when do you keep the work in-house? If you have time, can you please take us through one target where you made that choice?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdtkevd/)

you're right, cost per success is what matters. i usually go with third party solution when building the scraper would take too long and the client needs the data right away. i dont want the client waiting while i figure out a hard target

then in the background i build my own scraper and compare the cost with the API i'm using. if in house turns out cheaper and stable i switch to it, if not i keep the API. i don't have one specific target in mind but thats the process i usually follow, start with the api for speed, then move to whatever is the most cost effective long term

---

<a id="q-pczh17t"></a>
## What small tools have quietly become part of the daily workflow over the last year?

*Topics: Cloudflare, AI agents, LLMs & AI-powered scraping*

**Asker:**

I ask this every-time, related to the recent changes around Google Search URLs and Cloudflare's handling of different types of automated crawlers.

Googles [`google.com/goto`](http://google.com/goto) changes have already required search/data providers to adjust how they extract and normalize destination URLs. Cloudflare has also been separating Search, Agent and Training crawler activity rather than treating all automated traffic the same.

It makes me curious about the less obvious tooling around all of this.

**What small tools have quietly become part of the daily workflow over the last year?**

**Could be an open-source repo, Chrome extension, API, browser utility, bookmarklet, debugging tool, anything really, even a cool script in your arsenal.**

Anything that helped with faster debugging, fewer failed requests, better data completeness, shorter investigation time, whatever showed up in the numbers.

That random little tool that end up saving an hour every week.

Would be great to hear from you u/mltibra

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdtlmjw/)

it depends on what im debugging, but the biggest one for me this year is integrating claude code into my workflow. it saved me a lot of time on investigation, debugging and building scrapers

---

<a id="q-pd0mowt"></a>
## How do you approach debugging these blocks and maintaining a decent success rate over time?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Stealth & headless browsers*

**Asker:**

Hey,  I've been struggling with Akamai on a few airline websites lately. The blocking is so aggressive that sometimes even normal browsing on my local machine throws errors.

I've tried Playwright, Patchright, Camoufox, and a few other approaches, but nothing seems to work consistently.

I'm fairly new to dealing with advanced anti bot systems so I'm curious how others are handling this in production. How do you approach debugging these blocks and maintaining a decent success rate over time?

Would really appreciate any insights or pointers.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdtms09/)

sometimes its not only akamai. big companies like airlines usually have their own security team, and akamai is just one piece of their anti-bot stack along with captchas and other tools, all orchestrated together. thats what makes it hard

strategically, sometimes i jump to the mobile app instead of wasting time on the browser. if thats not possible, then investigate the anti-bot really well and understand what signals its collecting from your side. the more you know about what theyre collecting, the better bypass approach you can build

---

<a id="q-pd4r1ai"></a>
## Which techniques/knowledge would you say are essential for someone just learning how to reverse modern anti-bot client-side scripts?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Mobile apps & hidden APIs*

**Asker:**

Hey, I have a few questions about reverse engineering specifically:
1. Which techniques/knowledge would you say are essential for someone just learning how to reverse modern anti-bot client-side scripts? (AST, assembly, etc.)
2. What tools do you use to reverse JavaScript scripts with VM obfuscation and anti-debugging? And for reversing mobile apps?
3. How do you leverage AI to do the reversing for you? Which parts does it solve, and where does it fail?

Thanks for the AMA!

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe025rt/)

1. start with javascript itself, how browsers work, http and tls. then ast manipulation with something like babel, thats the main skill for cleaning obfuscated js. for custom vms you need to understand how interpreters and bytecode work, thats where some low level knowledge helps. and patience, a lot of it is just reading code for hours
2. for javascript, browser devtools with breakpoints and local overrides, babel for deobfuscation, and burp suite to intercept and replay requests. for mobile apps, jadx to read the code, frida to hook functions at runtime, burp suite for traffic, and ghidra when the logic is in native libraries
3. i use claude code mostly for the boring parts, cleaning and renaming obfuscated code, explaining functions, writing frida scripts or babel transforms faster, and identifying which protections an app uses. it fails on custom vms and anything that needs real understanding of the whole flow, and it can be confidently wrong, so you still need to verify everything yourself

---

<a id="q-pd62ip5"></a>
## What started consuming the team's time at that scale that wasn't a issue when the operation was smaller?

*Topics: Monitoring, maintenance & data quality*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd62ip5/)

I have worked with developers and teams maintaining a handful to thousands of scrapers in production, and maintenance can quickly become a bigger time sink than developing more scrapers.

From your experience as you've worked with fleets of hundreds of scrapers. What started consuming the team's time at that scale that wasn't a issue when the operation was smaller? How did you approach this?

And now with AI, have you seen changes in the burden of maintenance? How would you approach it today?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe01b5j/)

what consumed the most time at scale was debugging. a lot of the time we didnt have enough information around the bug to know what to fix quickly

what helped was collecting as many metrics as possible and having better logging. now with ai and mcps connected to grafana, loki or any other monitoring stack, debugging got a lot faster, the ai can go through the logs and metrics with you and point you to the problem much quicker

---

<a id="q-pd0nc2d"></a>
## When do YOU decide to reverse engineer a site, app, or anti-bot system instead of continuing to tune proxies and browser automation?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Stealth & headless browsers*

**Asker:**

When do YOU decide to reverse engineer a site, app, or anti-bot system instead of continuing to tune proxies and browser automation? What makes that investment worthwhile?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd66oc5/)

answered something similar here, check my reply to u/[community member] <https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd60xbj/>

short version, its a business decision more than a technical one. if the anti-bot is stable and the volume is high enough, reversing pays off. if the vendor pushes updates all the time, you end up maintaining it forever so proxies and browser automation is the smarter move

---

<a id="q-pd5b27a"></a>
## If the client receives no HTTP response, how can we correlate a Chrome NetLog entry with an edge request when there is no response request…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

If the client receives no HTTP response, how can we correlate a Chrome NetLog entry with an edge request when there is no response request ID?” Akamai documents edge diagnostics using reference codes or global request numbers, but those may not be available in this case.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe02gm0/)

haven't faced this exact case myself, but without a reference number id try matching on timestamp, client ip and source port, edge ip and SNI hostname. that should be enough to find the connection in the edge logs. if anyone has done this in practice id love to hear how

---

<a id="q-pd5nfc5"></a>
## Have you seen "AI made one engineer 10x" thumbnail claims on Twitter, Youtube?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Hi. Have you seen "AI made one engineer 10x" thumbnail claims on Twitter, Youtube? I have. Those claims or videos never survive a day with a real dependency tree IMHO.

Compared with a few years ago, can one engineer now build and maintain substantially more scrapers? What has become faster, and what remains just as labor-intensive?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdu2jqv/)

yes those claims are mostly hype. ai made me faster, but not 10x

building scrapers is a lot faster now, investigation, writing the code, debugging, parsing. but maintenance is still the hard part, sites change, anti-bots update, data breaks silently. that stays just as labor intensive and still needs a human who knows what hes doing

---

<a id="q-pd5xo37"></a>
## So for the agents you're building aragog that ian mentioned, what kinds of scraper failures can they reliably diagnose and repair today?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

so for the agents you're building aragog that ian mentioned, what kinds of scraper failures can they reliably diagnose and repair today? Which fixes still need an engineer to review the output?

**Asker:**

Any idea when we can see/test aragog again?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd61l6g/)

no date yet to be honest. from my experience so far the agent needs to specialize in one niche first before it can scale. for example focus only on ecommerce scraping, cover all the use cases there, the anti-bots ecommerce sites use, the common parsing patterns etc. once the agent is really the best in that field then we can move to the next one

**Asker:**

How will you measure agent "best in that field"; success rate, coverage of edge cases, or manual review load dropping? or something else?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe03d5l/)

a mix of all of them honestly. success rate and data accuracy on a fixed set of test sites first, then coverage of edge cases in that niche. but the one i care about most is manual review load dropping, if engineers need to step in less and less, thats the real sign the agent is getting good

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd61een/)

aragog is still a work in progress honestly. right now im focused on building domain specific data so the agent gets more accurate at detecting bugs, categorizing them and fixing them, and it keeps improving over time by learning from its own fixes through reinforcement learning

for the engineer side, human reasoning is still better in my opinion. it really depends on the engineers experience, someone who has dealt with a lot of websites and use cases can debug and fix things way faster than any agent right now

**Asker:**

Thats what I see when mentoring my juniors: pattern recognition from many broken sites is the real multiplier.

To me it feels like the near-term sweet spot is: engineer does root-cause on new failure types, aragog*(hopefully)* learns that pattern and handles the repeats.

Is that how you imagine it? agent as "recurring incident handler" while humans crack the genuinely new classes of failures?

Just excited.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pe043qv/)

yes thats pretty much how i imagine it. aragog learns and takes care of the repeats. over time the agent covers more and more, and humans focus on the genuinely new problems. glad youre excited about it

---

<a id="q-pd5yfgs"></a>
## What do you investigate first, and what determines your initial approach?

*Topics: TLS, HTTP/2 & browser fingerprinting, Monitoring, maintenance & data quality*

**Asker:**

When you're given a difficult new website and a defined dataset to collect. What do you investigate first, and what determines your initial approach?

What can you usually tell early on about whether a target will be cheap to maintain or an ongoing engineering headache?

Whenever I get a client asking for a quote, basically a fixed monthly rate.I manually profile the target client fully, my margin in % lives or dies on what I find in that first hour. I learned this in a hard way.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd62cmv/)

this one really comes down to experience. what helps a lot is building a decision tree for your scraping projects, basically a funnel you walk every new site through until you land on the best tech stack and approach

it goes something like this. start with website analysis, then first discovery, send a few curl requests and if it works mimic it in python. if it doesnt, figure out why, is it tls fingerprinting, browser fingerprinting, js rendering etc and keep going down the funnel

then you classify each website by different attributes like difficulty, anti-bot vendor, js rendering, how often the site changes and so on. next time you get a new website you walk it through the same pipeline, build a profile for it, and from that profile you get a pretty solid cost estimate

---

<a id="q-pd62cz5"></a>
## Which makes sense to me. What important costs does that leave out?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

Hello Ibrahim, I have often seen people comparing an API's price per request against their own proxy and browser bills. Which makes sense to me.

What important costs does that leave out?

What do you use as the real measure of cost?

Thanks for joining.

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd6bjj1/)

I think scale is the key here. a lot of companies don't want to build their whole solution on a scraping API because once they scale, the cost gets high fast and they become dependent on that provider. so some of them keep most of the work in house and only send the hardest targets to a scraping api

---

<a id="q-pd62sqy"></a>
## Question

**Asker:**

From r/ProxyEngineering:
[reddit.com/r/ProxyEngineering/…/how_to_bypass_antibot_systems_when_web_scraping](https://www.reddit.com/r/ProxyEngineering/comments/1wu0sx6/how_to_bypass_antibot_systems_when_web_scraping/)

**Asker:**

Do you think that AI scrapers, will replace traditional scraping anytime soon?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd6bvoa/)

yes and no. AI will change the way we build scrapers, its already happening. but an ai scraper that reasons and parses the data on its own every time, i don't think businesses want to take that risk. hallucinations are still a real problem, and you don't want your data quality depending on an ai that can make a wrong call without anyone noticing

---

<a id="q-pd63lcv"></a>
## What common advice about avoiding blocks do you now think is overstated?

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Hello r/WebScrapingInsider, Hello Ibrahim. Hello everyone.

Really grateful for you joining. I have one question based on your experience and a year focused on anti-bot R&D. Your experience i s really impressive. My question is, what common advice about avoiding blocks do you now think is overstated? What mattered more than you initially expected it to be?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd6cahj/)

1. overstated, i think people overspend on proxies. sometimes we just put more money and effort into better proxies when the real problem is the browser fingerprint or the way were scraping. same with mouse movement and behavior simulation, a lot of effort goes there while most blocks happen way before behavior is even checked. and randomizing fingerprints too much, too much stealth becomes a signal itself
2. what mattered more than i expected is consistency. keeping everything aligned for the whole session, tls, headers, user agent, browser profile, and ip all telling the same story. a clean consistent setup with a decent ip beats a perfect proxy with a messy fingerprint

---

<a id="q-pd650h5"></a>
## Do you use AI tools to reverse engineer, for example sensrodata payload, i was thinking it’s going to soooo easy to reverse and deobfuscate…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

It was kind of hard to reverse enginer the obfuscates JS for example Akamai source, and its custom VM.

Do you use AI tools to reverse engineer, for example sensro_data payload, i was thinking it’s going to soooo easy to reverse and deobfuscate then understand all of it, what you think of it, if AI could solve these stuff, anyone would easily reverse engineer those, so where is the security going?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd69do0/)

nice question. right now you can see that claude for example is restricting tasks related to security, so even with AI its getting harder, you still need the knowledge yourself first. AI can help you clean up and read obfuscated code faster but it wont understand a custom VM like Akamai for you

what i see in the near future is premium LLM models trained specifically for this kind of work, and at the same time anti-bot vendors will use ai to make their obfuscation harder. so security isnt going anywhere, it just becomes ai on both sides

---

<a id="q-pd65br6"></a>
## Across the different anti-bot systems you've dealt with, what makes one protected target manageable in-house and another one a constant…

*Topics: Choosing & benchmarking proxy providers, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Across the different anti-bot systems you've dealt with, what makes one protected target manageable in-house and another one a constant battle? Are there cases where you'd immediately look for a specialist provider like a web scraping api or unblocker instead of trying to deal with it inhouse?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd6azzm/)

some companies prefer to keep all their scraping in house for better control, less dependency on third parties, and sometimes for competitive reasons too

when a website is super hard and the in-house cost gets high, thats usually when it makes sense to test an unblocker. but unblockers are expensive too, so in the end its the business logic that decides.if the data is worth more than what you would pay per request through the unblocker then go for it, if not keep fighting in house or rethink if you really need that target

---

<a id="q-pd6bl76"></a>
## Any cool ideas you have planned for Jev with Antibots or Webscraping. True/False on Self repairing?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Any cool ideas you have planned for Jev with Antibots or Webscraping. True/False on Self repairing? Anything you are working on? I will be sending you Linkedin Request too..

Please do share.

THANKS

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdu2syi/)

yes, im working on something with both jev and laya on the anti-bot classification side. send me the request and keep watching

---

<a id="q-pccyes1"></a>
## Mate, once you have something working against Akamai vs Cloudflare vs datadome vs Imperva, roughly how long before it breaks?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Mate, once you have something working against Akamai vs Cloudflare vs datadome vs Imperva, roughly how long before it breaks? Days, weeks, months?

**Asker:**

And what usually triggers it: the vendor pushing an update, the site owner tightening their settings, or our own volume getting noticed?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pd66dw0/)

it usually lasts weeks or months, depends on the anti-bot. and what triggers it most of the time is the vendor pushing an update

---

<a id="q-pcrv4zj"></a>
## A 403 alone doesnt really tell you what triggered it, could be the IP, request rate, TLS fingerprint, headers, cookies, browser…

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

a 403 alone doesnt really tell you what triggered it, could be the IP, request rate, TLS fingerprint, headers, cookies, browser environment, or prior session behaviour, so a production scraper's success rate suddenly falls, how do you work out what actually changed before replacing the proxies or rewriting the scraper?
could you give us a real example where the obvious diagnosis was wrong?

**Ibrahim El Khalil Mlata (anti-bot engineer)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pdu5t2j/)

i treat it like a decision tree, isolate variables one by one , most people jump straight to replacing proxies, but in my experience its often the fingerprint or the scraping behavior

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Thursday, October 1, at 10:30 AM GMT+3][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/comment/pbso3qk/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Ibrahim El Khalil Mlata, Web Scraping Insider AMA #11: "Bypassing Anti-Bot Systems with Ibrahim El Khalil Mlata, Anti-Bot Reverse Engineer" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-10-01). https://www.reddit.com/r/WebScrapingInsider/comments/1wp6d08/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
