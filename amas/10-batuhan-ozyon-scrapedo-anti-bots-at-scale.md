---
ama: 10
title: Scraping Difficult Websites at Scale with the Scrape.do Team
guests:
- reddit: batuhanzyn
  name: Batuhan Özyön
  company: Scrape.do
  role: Founder
- reddit: scrape-do
  name: Scrape.do team
  company: Scrape.do
- reddit: mertbekci
  name: Mert B.
  company: Scrape.do
  role: Lead Software Engineer
- reddit: raifpy
  name: Raif Tekin
  company: Scrape.do
  role: R&D Engineer
- reddit: zfcsoftware
  name: Muhammet Derviş Aygan
  company: Scrape.do
  role: R&D Engineer
- reddit: bootlegDonDraper
  name: Selman Gokce
  company: Scrape.do
  role: Head of Marketing
date: '2026-09-22'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/
article: https://scrapeops.io/blog/inside-web-scraping-api-10-billion-pages-a-month/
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
- legal-and-compliance
- mobile-apps-and-hidden-apis
- scraping-business-and-careers
questions_answered: 29
---

# AMA #10: Scraping Difficult Websites at Scale with the Scrape.do Team

**Guests:** Batuhan Özyön (Founder, Scrape.do), Scrape.do team (Scrape.do), Mert B. (Lead Software Engineer, Scrape.do), Raif Tekin (R&D Engineer, Scrape.do), Muhammet Derviş Aygan (R&D Engineer, Scrape.do), Selman Gokce (Head of Marketing, Scrape.do)  
**Date:** 2026-09-22 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Cloudflare](../topics/cloudflare.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Legal & compliance](../topics/legal-and-compliance.md), [Mobile apps & hidden APIs](../topics/mobile-apps-and-hidden-apis.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/inside-web-scraping-api-10-billion-pages-a-month/). This file is the cleaned source transcript.

**Credit:** answers by Batuhan Özyön (Scrape.do), Scrape.do team (Scrape.do), Mert B. (Scrape.do), Raif Tekin (Scrape.do), Muhammet Derviş Aygan (Scrape.do) and Selman Gokce (Scrape.do), from **Web Scraping Insider AMA #10** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What is your approach to new google updates related to SERP?](#q-pbc32yu)
2. [When you are working with one website, it's easy to treat every request as its own little experiment: try a proxy, change a… But at your scale?](#q-pbb79lq)
3. [Do you see your customers, or in general, people reaching for residential proxies or browsers too quickly?](#q-pbbfx5d)
4. [At the same time, constantly changing those signals could create inconsistencies of its own. What you see across Scrape.do traffic?](#q-pbbj0rf)
5. [Are difficult websites normally unlocked through one major technical breakthrough, or through many small improvements across proxies, TLS…](#q-pbbysvd)
6. [I'm wondering if the real advantage of a large scraping API is not one secret bypass, but being able to diagnose a blocked… Is that how you see it?](#q-pbc6675)
7. [While Cloudflare is easier to bypass (my observation due to availability of open source bypassers) why other wafs require more effort to…](#q-pbcifc6)
8. [We operate a separate process to bring Chromium much closer to Chrome level.](#q-pbdlohf)
9. [Hello Ladies and Gentleman What does it actually take to run headless browsers at Scrape.do's scale?](#q-pbicw41)
10. [If another company had access to the same proxy providers, browsers and CAPTCHA-solving services, what would they still be missing?](#q-pbietor)
11. [For a non-engineering marketing-ops person, is feeding that into automated client rank/SERP reporting realistic without a developer owning…](#q-pbifjx0)
12. [What internal tooling have you built to evaluate different combinations of proxy networks, locations, headers, TLS profiles, browser…](#q-pbih6h7)
13. [How do your systems distinguish between those signals and identify the likely cause, rather than just rotating variables until something…](#q-pbiiz2j)
14. [Where do you draw the line between normal request optimization and actually reverse engineering an anti-bot system from a risk and…](#q-pbikukm)
15. [How has anti-bot protection changed over the last three to five years?](#q-pbim0xb)
16. [Can you take us behind the scenes of what happens when a customer gives you a new website that is failing?](#q-pbin3nb)
17. [How often does a site actually need a browser, versus getting the HTTP side right with the proxy, headers, TLS fingerprint and cookies ?](#q-pbioxq8)
18. [When scraping data behind an authentication wall using a single static IP address, what architectural and operational considerations should…](#q-pbiqdmt)
19. [For any auth/non-auth scraping, which approach is safer and more reliable: DOM scraping or API-based scraping?](#q-pbiqh5g)
20. [Roughly what percentage of your traffic still works with a basic one-credit request, and how has that changed over the last few years?](#q-pbiqntr)
21. [Is there an anti-bot technique that looks sophisticated but is usually easier to bypass than people think??](#q-pbis4sh)
22. [Honestly, I think this is one of the first things customers should ask a scraping provider, even before asking about pricing.](#q-pbitizk)
23. [For anyone unfamiliar with Scrape.do, can you introduce the team, explain what you have built and tell us what types of scraping problems…](#q-pbivgfz)
24. [How much comes down to the proxy itself versus headers and TLS fingerprints, browser rendering, and session or cookie management?](#q-pbivim3)
25. [It is the technical knowledge and internal tooling that allow you to diagnose a blocked target, test different approaches and… Is that how you see it?](#q-pbivkrn)
26. [Is it important to create a successful session once and then reuse its cookies, IP and browser identity across many requests?](#q-pbivvk7)
27. [Are you seeing more websites use "soft blocks" instead of obvious CAPTCHA pages or 403 responses?](#q-pbiwz73)
28. [For example, if several unrelated sites start showing the same failure pattern, can you usually apply what you've learned from one target…](#q-pbj2fd7)
29. [Great. What's the refresh reality on those, though?](#q-pbj5857)

---

<a id="q-pbc32yu"></a>
## What is your approach to new google updates related to SERP?

*Topics: Scraping businesses, careers & the market*

**Asker:**

What is your approach to new google updates related to SERP?

**Selman Gokce (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbcesck/)

hey, Selman here *head of marketing @ SDO* and also run product marketing on all SERP products.

we've launched our ready APIs this year, which includes Google SERP, and we picked the most challenging time ever probably to do it and **we like challenges** :)

we've recently summarized the crazy year of [Google v. Scrapers timeline](https://lnkd.in/p/d2i6UN_J) btw and it seems that Google is investing a significant amount of resources to make it harder to scrape SERP, and its other properties too.

they're not going to back off, ***and so won't we***. they scrape the entire web everyday and use it to build products that we use by paying or by being exposed to hundreds of ads every day.

to catch the new updates and respond effectively and quickly, we regularly run sets of queries on different devices across different countries, to measure uptime and also compare output. sometimes a field disappearing/appearing on a certain device in a certain country can also be an early test rollout by Google, so we sometimes have the time to be ready for it.

for pipeline breaking crucial elements or content, we always have backup bypass and extraction solutions too

**Asker:**

Thank you Selman,

Btw how do you really handled the cost and timing issues, you may already know that we have to spend one more request per URL to resolve “/goto”

Thats costly and hard.

Yeah it may work with logged in sessions but thats not the solution when it comes to large scale data.

**Scrape.do team (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbjbalc/)

[SDO resolves all links without extra costs](https://scrape.do/documentation/google-scraper-api/search/search/#resolving-redirect-links-resolvegoto), just pass `resolveGoto:true` on your SERP request :)

---

<a id="q-pbb79lq"></a>
## When you are working with one website, it's easy to treat every request as its own little experiment: try a proxy, change a… But at your scale?

*Topics: TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

For u/scrape-do

When you are working with one website, it's easy to treat every request as its own little experiment: try a proxy, change a header, use a browser, retry, and see what happens.

But at your scale?

You're maybe seeing the same targets and failure patterns over and over again?

It makes me wonder whether the system can actually learn from those observations rather than starting from scratch every time. If one approach consistently works for a particular target, you'd expect that history to become useful for the next request.

Are you guys solving each request independently, or is it learning from the aggregate results of millions of requests?

For example, if a particular combination of proxy network, fingerprint, browser and session consistently works on one target, does that become part of a target-level strategy that is reused across future requests?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbdysl2/)

Yes, the situation is quite different at our scale.

Internally, we have a custom machine learning system trained around nearly 10,000 different techniques. We use it to continuously optimize parallel requests and determine which combinations work best for a particular target.

The important part is that we do not start from scratch every time a domain changes. For each domain, we continuously track its behavior and have internal systems that can immediately apply our full set of reverse-engineering techniques when the dynamics change.

This lets us quickly identify successful approaches, filter out the ones that do not work, and route traffic through the most appropriate infrastructure and locations. It is also a major reason why we can react quickly when a bypass breaks or a customer runs into a new issue.

There is an important nuance, though. Sending millions of requests to a website does not automatically mean that we can learn everything about its anti-bot system from that traffic.

Website behavior can change significantly over time. You can sometimes send billions of requests to one site without seeing a particular issue, while another site can start blocking you after only a few hundred requests. Traffic distribution, request patterns, infrastructure, and the way requests are mixed with normal user traffic all matter.

So I would not say that aggregate traffic volume directly translates into better anti-bot bypass strategies in every case. The value comes more from the telemetry and outcomes we collect, combined with the ability to test and apply our reverse-engineering methods quickly.

And yes, when a particular session, fingerprint, or browser fingerprint consistently performs well, we reuse that information.

The goal is not to create a fingerprint that works once. The goal is to create traffic that naturally blends into the legitimate traffic of the target.

Think about it this way: if you have a single request coming from a fingerprint that has never appeared anywhere else, a firewall has a much easier job identifying it as anomalous.

The real challenge is not simply generating a “good” fingerprint. It is being part of the crowd. :)

---

<a id="q-pbbfx5d"></a>
## Do you see your customers, or in general, people reaching for residential proxies or browsers too quickly?

*Topics: Scaling & infrastructure, Residential, ISP & mobile proxies*

**Asker:**

**Do you see your customers, or in general, people reaching for residential proxies or browsers too quickly? What is the most common piece of infrastructure people use unnecessarily?**

**Scrape.do team (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbild2i/)

Unfortunately, I'd say the most unnecessary infrastructure we see users reaching for is the browsers.

A lot of beginner scrapers make the mistake of approaching the solution just like a human would. They want their bot to go inside the website, open the category, pick the first product, scrape the price above the add-to-cart button, go back, do more.

Hours wasted...

But your spiders and bots don't have the limitations that you have, they can process raw data quicker than your browser can render the page some of the time. You need to understand how the website populates its content, and then access the same backend structure. It's going to be less resource intensive on both you AND the website you are scraping.

Among our customers we see the same pattern, a lot of users enable Scrape.do's `render` parameter for data they can already access with standard HTTP requests. Using a browser in those cases is a real waste of both proxy and CPU resources.

---

<a id="q-pbbj0rf"></a>
## At the same time, constantly changing those signals could create inconsistencies of its own. What you see across Scrape.do traffic?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Cloudflare's current bot-detection docs make it pretty clear that detection is moving beyond simple IP reputation: its systems look at headers, session characteristics and browser signals, while its newer JA4 intelligence can correlate a fingerprint across different IPs, networks and sites. So, Now, proxy rotation is becoming a much smaller piece of the puzzle than it used to be. If the IP changes but the TLS fingerprint, headers, cookies, browser characteristics and request behavior continue to identify the same client, the new IP doesn't necessarily buy you much. At the same time, constantly changing those signals could create inconsistencies of its own.

u/batuhanzyn what you see across [Scrape.do](http://Scrape.do) traffic? how important has maintaining a consistent client/session identity become compared with simply rotating IPs? Are there still many difficult targets where a fresh IP is the main thing that matters, or are successful scrapers increasingly having to keep the IP, TLS/browser fingerprint, headers, cookies and behavior coherent across a session?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbdsbej/)

Proxy quality is still extremely valuable. It has not become irrelevant.

But today, I would say the IP is only one piece of a much larger puzzle. Modern firewalls can evaluate dozens of signals around the session and determine whether the traffic actually looks like a real end-user experience.

Cloudflare is a good example. Their Bot Management uses headers, session characteristics and browser signals, while JA4 can correlate TLS fingerprints across different IPs and networks. Their newer systems also look at inter-request behavior and customer-specific traffic patterns.

From what we see, there are still targets where IP reputation makes a huge difference. But on harder targets, the real engineering challenge is increasingly around browser fingerprinting, cookie management and session consistency.

And simply rotating everything is not necessarily better either. If every request has a different IP, fingerprint, cookies and behavior, the traffic can actually become less realistic.

So I would put it this way: the proxy gives you the identity, but the browser fingerprint, cookies, session and behavior make that identity believable.

The goal is not just to rotate IPs. It is to blend into the crowd. :)

**Asker:**

So what do you think the next big shift could be? What technical development could anti-bot companies introduce that would create a serious problem for services like Scrape.do? Is there anything on the horizon that would genuinely concern you?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj1vkk/)

Honestly, predicting the next step is very difficult. The anti-bot space changes so quickly that anything we expect today can look completely different a year from now.

What we do see is that blocking based on simple actions or individual signals is becoming less useful. The focus is shifting more towards identifying the browser and the user behind the requests.

So I expect more work around browser fingerprints, user-level signals and the consistency of the entire browsing journey.

That is probably the part that keeps things interesting for us :)

---

<a id="q-pbbysvd"></a>
## Are difficult websites normally unlocked through one major technical breakthrough, or through many small improvements across proxies, TLS…

*Topics: TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure*

**Asker:**

Are difficult websites normally unlocked through one major technical breakthrough, or through many small improvements across proxies, TLS, headers, sessions, retries and browser behaviour?
What does a real production solution typically look like behind the scenes?

**Muhammet Derviş Aygan (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbis5e3/)

Hello,

Dervis here, from R&D.

Since [Scrape.do](http://Scrape.do) provides solutions at very high volume for countless targets, and since the measures each target has in place are different, it is not possible to offer one definitive solution. When a solution is needed, our engineers carry out a manual review of the target and apply the appropriate solution. During this manual review, it is often enough for our engineers to open the target once and see what a real user encounters while the page loads in order to understand the problem. The TLS, browser and similar infrastructure you mentioned come into play at this step. At this stage, the solution to be used is tuned specifically for the target by our engineers. A real production solution looks like a configuration written by our engineers.

We have a massive pool of solutions. Alongside this pool, we also have our own in-house solutions in every area. We also need to keep every solution constantly up to date and keep checking it. To answer your question: yes, we build custom solutions by making many specific adjustments across many areas. We continuously update and monitor these solutions. We never rely on a single solution, and we diversify our solutions at every stage.

To give a short example: when our engineer detects that a target analyzes mouse movement, they enable the RealAction PlayWithBrowser action, which is also available to our customers (https://scrape.do/documentation/headless-browser/browser-interactions/#realaction). However, for another site that doesn't analyze mouse movement, this isn't necessary.

---

<a id="q-pbc6675"></a>
## I'm wondering if the real advantage of a large scraping API is not one secret bypass, but being able to diagnose a blocked… Is that how you see it?

**Asker:**

I'm wondering if the real advantage of a large scraping API is not one secret bypass, but being able to diagnose a blocked target and find a reliable solution much faster than an individual scraping team could.

Is that how you see it? Where does Scrape.do's real technical advantage come from?

**Scrape.do team (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbirz1e/)

yeah, being after one secret bypass, although occurs, is not the day-to-day

we route billions of requests every day. we have to make use of millions of IPs and hundreds of bypass methods to minimize our risk of failure and downtime.

if another team tried to do what we do using "one secret bypass", that wouldn't be a secret for more than a few days, with visible bot traffic coming from/through/using the same way.

our real advantage is that we manage a **pool** of bypass solutions for different industries, domains, and WAFs, and we manage it with the top devs in the game 🤘

---

<a id="q-pbcifc6"></a>
## While Cloudflare is easier to bypass (my observation due to availability of open source bypassers) why other wafs require more effort to…

*Topics: Cloudflare*

**Asker:**

While Cloudflare is easier to bypass (my observation due to availability of open source bypassers) why other wafs require more effort to bypass? What wafs would you prefer to go with if you would be sysadmin?

**Raif Tekin (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbitwyo/)

Raif here, R&D engineer @ Scrape.do. Cloudflare is not "can not detect bots as much as others". It is all about customer priorities. Cloudflare policies --by default-- wants the smallest possible percentage of false positive detections. Blocking real end-users are side-effect of aggresive waf rule enforcing. Blocking end-user by false-positive mean lose of money/traffic which may not acceptable by all of their customers.  [newline(2)].  I personally would use Cloudflare if the sensitivity level of service is enough low. To admit, Cloudflare does provide very friendly dev-tools.

---

<a id="q-pbdlohf"></a>
## We operate a separate process to bring Chromium much closer to Chrome level.

*Topics: Stealth & headless browsers*

**Asker:**

First, thanks u/ian_k93, u/batuhanzyn, and u/bootlegDonDraper, for joining the AMA and taking the time to answer questions here. .

I've been trying to understand where the browser part of scraping actually gets complicated.

A recent study tested [10,000 websites with different browser configurations](https://arxiv.org/abs/2606.14525) and found that Chromium headless had a 15% soft-block rate. That. Surprised me. because I used to think the main difference was basically "headless vs normal Chrome." It looks like there are a lot more signals involved now, and some of them are probably quite expensive to reproduce consistently.

Theres also been a lot of work recently around browser fingerprinting and automation detection, so just curious how much of this is actually happening at the browser-build level versus configuration.

How customized are the browsers you use for difficult targets?

Are you mostly configuring standard Chromium, patching things at a lower level, or maintaining custom browser builds? And once you get into that level of customization, what have you learned about making browser requests faster and cheaper without creating more signals that make the browser easier to identify?

also really interested in where you draw the line between "we configured Chromium properly" and "we basically have our own browser infrastructure"?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj6b3t/)

We operate a separate process to bring Chromium much closer to Chrome level.

Chromium is the browser core, while Chrome is the product built on top of it. If you expose a vanilla Chromium environment, it is relatively easy to identify.

For difficult targets, we work at a much lower level. Changing fingerprints with JavaScript only gets you so far. :)

The goal is not just to configure Chromium correctly. We need to produce fingerprints and browser behavior that are consistent with real Chrome.

At that point, the line between “configured Chromium” and “our own browser infrastructure” starts to disappear.

---

<a id="q-pbicw41"></a>
## Hello Ladies and Gentleman What does it actually take to run headless browsers at Scrape.do's scale?

*Topics: Stealth & headless browsers, TLS, HTTP/2 & browser fingerprinting, Monitoring, maintenance & data quality*

**Asker:**

Hello Ladies and Gentleman

What does it actually take to run headless browsers at Scrape.do's scale?

Do you launch fresh browsers, reuse isolated contexts or maintain warm sessions?

What are the biggest operational problems: CPU, memory, crashes, startup time, fingerprint consistency or pages that never finish loading?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj6ff8/)

The biggest challenge is CPU cost.

At our scale, CPU is one of the largest items on our cloud infrastructure bill. More CPU also directly improves response latency and gives us cleaner isolation between browser contexts.

So the trade-off is pretty straightforward: more compute gives us better latency, stability, and isolation, but it also becomes one of the highest operational costs.

---

<a id="q-pbietor"></a>
## If another company had access to the same proxy providers, browsers and CAPTCHA-solving services, what would they still be missing?

*Topics: Scaling & infrastructure, Choosing & benchmarking proxy providers*

**Asker:**

If another company had access to the same proxy providers, browsers and CAPTCHA-solving services, what would they still be missing?

What's the hardest part of [Scrape.do](http://Scrape.do) to actually reproduce? Is there some capability that only gets harder to copy once you're running it at scale?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj6tkx/)

I want to be transparent :)

Even if we open-sourced all of Scrape.do’s infrastructure and code repositories, operating it reliably at scale would still be extremely difficult.

The hardest part is the operation and maintenance. While you are sleeping, the people maintaining a firewall can change their detection, and suddenly your traffic starts getting blocked. You need a team that continuously detects, investigates, adapts, and deploys fixes.

We also have to continuously track at least 5 major WAF ecosystems and maintain strong support for roughly 10 of them. Many more systems exist beyond those.

Then there is the physical cost: proxies, servers, CPU, browser infrastructure, and the engineering required to adapt everything as targets change.

I'd say the real moat is the feedback loop. Traffic generates signals, our internal tools turn those signals into information, engineers turn that information into changes, and those changes go back into the system.

At a small scale, scraping is mostly a technical problem. At our scale, it becomes a continuous systems and operations problem.

---

<a id="q-pbifjx0"></a>
## For a non-engineering marketing-ops person, is feeding that into automated client rank/SERP reporting realistic without a developer owning…

*Topics: Scraping businesses, careers & the market, Monitoring, maintenance & data quality, AI agents, LLMs & AI-powered scraping*

**Asker:**

I am from marketing as well.

My weekly grind is compiling SERP visibility and competitor rank reports across clients by hand.

Selman, you run product marketing on the Ready SERP APIs and say ~$29 gets around 25K Google results.

For a non-engineering marketing-ops person, is feeding that into automated client rank/SERP reporting realistic without a developer owning it, and what is the honest maintenance load every time Google reshuffles the SERP layout?

**Asker:**

Another q. from my team side. As AI answers replace blue links, marketers now care whether an LLM ***cites*** them, not just where they rank. How are you actually using scraped SERP and AI-answer data to measure and influence LLM citation share.. and is "GEO monitoring" a real product wedge for Scrape.do yet, or still an internal research experiment?

TIA

**Selman Gokce (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbipgn0/)

SDO has a SERP API with AIO, a Gemini API, and a ChatGPT API: all of which provide full content from any result page that these search/AI engines give you. So you get access to all sources used, source links, rankings, and the actual results.

the ChatGPT API alone when it launched was a lifesaver for me. small project I've built as someone who owns the SEO/GEO channels:

1. find the top keywords in any field i want
2. straight up paste these keywords to chatGPT, like "best newspaper UK" with huge volume
3. extract all the citations and sources, ones I intend to take over
4. also extract the search queries initiated during research by GPT
5. run these search queries, analyze top ranking pages vs cited ones
6. and finally, cover these different search queries with new URLs that have the characteristics of cited domains vs the pages that didn't get cited

helps you grab numerous low hanging fruits that have huge conversion potential from users already considering buying. all these different channels we provide our users who focus on GEO monitoring give them to ability to grab real-time data and help other brands navigate GEO

**Selman Gokce (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbincze/)

someone who's a non-technical person and someone who's not a developer aren't the same, but honestly today, someone who's technical enough with the power of CC or GPT, can become a developer that can accomplish small to medium scale tasks with ease.

that's me, and you.

the SDO SERP API takes care of almost all the scraping work;

1. **proxies,**
2. **bypass,**
3. **parsing,**
4. and **scale.**

***the four horsemen of the Scrapocalypse*** (trademark pending bcz. i just coined this but will definitely reuse in the near future)

these are the **big scale** tasks that tend to require actual experience building such systems as a dev. but since these are handled, it's significantly easy, at least it was for me, to build pipelines that helped me populate my reports. so to answer your #1 question, I'm going to say yes, it is a realistic thing to do, i do it every Monday

and if any of these big scale tasks break at any time, it is not only our job but our pleasure and pride to resolve issues with no to minimal downtime.

and answering your #2 question, for you, the maintenance cost is $0, if you are using a SERP API, like Scrape.do's

**Asker:**

Knowing you're handling the Scrapocalypse bits is exactly what I was kinda hoping. Where I still get nervous is the boring reality: when Google injects a new SERP block or changes markup, what symptoms would I actually see on my side (empty rows, misaligned rankings, failed calls), and what is the expected turnaround time before your side adapts and our weekly reports can be trustworthy again?

Cheers

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj741p/)

I saw a technical question, so I wanted to answer it directly. :)

We have agentic systems for this. When Google changes something, our systems can automatically generate a PR and push it into our development pipeline.

There is a huge operation behind the scenes that is not visible to customers. In many cases, the only manual step left is the production deployment.

With our team online roughly 20 hours a day, the response time can be very short. So ideally, you should see the issue only briefly, rather than spending days waiting for us to adapt.

---

<a id="q-pbih6h7"></a>
## What internal tooling have you built to evaluate different combinations of proxy networks, locations, headers, TLS profiles, browser…

*Topics: TLS, HTTP/2 & browser fingerprinting, Monitoring, maintenance & data quality*

**Asker:**

What internal tooling have you built to evaluate different combinations of proxy networks, locations, headers, TLS profiles, browser fingerprints, cookies and request behaviour?

How much of that testing is automated today, and how do you decide when a configuration is reliable enough to promote into production?

I'm also curious how you think about the engineering cost of testing the long tail of possible configurations.

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj95hr/)

A lot of this is automated.

We have internal tooling that tests combinations of proxies, locations, request parameters, browser characteristics, sessions, and target behavior. These systems generate signals that feed our core infrastructure.

We do not try to test every possible combination. That search space is effectively infinite. We focus on the configurations that matter for the target and use automated test cases to validate them before production.

The hard part is not only testing a configuration once. It is continuously testing it as targets and their detection systems change.

At our scale, the feedback loop between automated testing, internal tooling, and the engineering team is probably more valuable than any individual proxy or fingerprint.

---

<a id="q-pbiiz2j"></a>
## How do your systems distinguish between those signals and identify the likely cause, rather than just rotating variables until something…

*Topics: TLS, HTTP/2 & browser fingerprinting, Mobile apps & hidden APIs*

**Asker:**

A 403 alone doesn't really tell you what triggered the block it could be the IP, request rate, TLS fingerprint, headers, cookies, browser environment, or prior session behaviour. How do your systems distinguish between those signals and identify the likely cause, rather than just rotating variables until something works?

**Raif Tekin (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj76pe/)

Hello. Raif from R&D.

Finding the real cause of a block is tricky because it depends on what you're actually targeting—standard web pages, backend microservices, mobile APIs, GraphQL or maybe even tech from 20 years ago.

For standard web targets:
If your HTTP client is solid (correct TLS fingerprinting, headers, etc.), you instantly rule out transport-layer blocks. From there, it’s mostly about reading the telemetry. The response body, status codes, and set-cookie headers usually tell you right away if it's an IP geo-block, a missing session, or rate-limiting.

For backend and mobile endpoints:
Things get much complicated than just solving a JS challenge. Mobile and backend APIs often have custom request signatures, strict session checks, and internal rules that sometimes even block regular users. I could say sysadmins do not like when they see untrackable traffic to their endpoints.

Automated systems are great for detecting patterns on web targets, but when it comes to complex backend APIs under heavy load, pure automation eventually hits a wall. That’s where our team and AI-driven monitoring come in. We don't just randomly rotate proxies until something works: we actively analyze the drop-offs and tune the pipeline, whether a customer is running a few hundred requests or scaling to millions a day.

---

<a id="q-pbikukm"></a>
## Where do you draw the line between normal request optimization and actually reverse engineering an anti-bot system from a risk and…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Legal & compliance, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Where do you draw the line between normal request optimization and actually reverse engineering an anti-bot system from a risk and compliance perspective?

How often can a target reasonably be handled through proxy, fingerprint and session configuration, and at what point does analyzing JavaScript challenges, tokens or lower-level protocols create a materially different legal or governance question?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbirq5w/)

For us, the key distinction is authorization.

Most targets can be handled through proxy, ASN, fingerprint, session, and request configuration. That is normal request optimization.

The line changes when the goal becomes defeating an access control or accessing data that the customer is not authorized to access.

We can analyze JavaScript, tokens, and network protocols to understand how a public application works, but we keep clear boundaries around authentication, authorization, and private data.

The question is not simply “Can we bypass it?” It is “Are we authorized to access it, and is this approach consistent with that authorization?”

---

<a id="q-pbim0xb"></a>
## How has anti-bot protection changed over the last three to five years?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

How has anti-bot protection changed over the last three to five years?

As someone still learning this stuff, I'm trying to understand whether websites are actually adopting more sophisticated protection, or if the bigger change is that existing systems are just getting better at connecting behaviour across different requests and sessions.

**Raif Tekin (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj7bc1/)

Hello. Raif from R&D.
We are playing cat-mouse game and both sides are getting evolved every day. AI caused hundereds of new open-source libraries to bypass common wafs and even though these libraries are also in radar of waf-side research & development team, they can't yet directly block 100% all of these open-source solutions. The main factor here is false positive detections which are not acceptable for most of the businesses. --Biggest cloudflare outage was due to automatic threat detection system update. These systems are designed to block bots, however they supposed to let human get in: If human can't get in; business lose money. It is mostly better for business to allow some percatange of bots rathen than lose money & traffic.

---

<a id="q-pbin3nb"></a>
## Can you take us behind the scenes of what happens when a customer gives you a new website that is failing?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Can you take us behind the scenes of what happens when a customer gives you a new website that is failing?
What do you test first, how do you narrow down the cause, and what separates a target you can solve in an hour from one that takes days or weeks?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbira2q/)

When a customer gives us a new website that is failing, we do not start by changing random things and hoping something works.

We first reproduce the exact request and establish a baseline. Then we break the problem down layer by layer: DNS, TLS, IP reputation, ASN, HTTP behavior, headers, cookies, sessions, JavaScript execution, browser signals, and finally the site’s anti-bot and security logic.

The key is to identify where the request stops looking like a legitimate user session.

Once we know that, we change one variable at a time and test again. This lets us quickly determine whether the problem comes from the network, the session, the browser environment, or the target’s detection system.

Some targets take an hour because the failure has a clear technical cause. Others take days or weeks because the target combines multiple detection layers and continuously changes its behavior.

The hardest targets are rarely about finding a better proxy. They are about reproducing enough of the real user journey that the entire request lifecycle looks legitimate.

That is also why our reverse-engineering work is not just about making a request succeed once. We need to understand *why* it succeeds, make it reliable at scale, and keep it working when the target changes

**Asker:**

Would be great to see this turned into a public checklist someday; it probably cut a lot of noise from "your API is broken" style tickets.

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj1dh0/)

I will add it to our backlog :) At least maybe we can make a public version of it.

---

<a id="q-pbioxq8"></a>
## How often does a site actually need a browser, versus getting the HTTP side right with the proxy, headers, TLS fingerprint and cookies ?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting, Monitoring, maintenance & data quality*

**Asker:**

Guys, a friend sent me Datadomes [latest report](https://datadome.co/threat-research/state-of-bot-and-agent-security-report-2026-key-takeaways/) the other day and I had to double-check the number because **70.9% of the bad-bot traffic they saw was scraping traffic.** Damn. That is a lot.

It made me wonder if we are overusing browsers for scraping. How often does a site actually need a browser, versus getting the HTTP side right with the proxy, headers, TLS fingerprint and cookies ?

Especially now that anti-bot systems seem to care more about what a session does over time, rather than just where the request came from.

At what point does a browser become genuinely necessary in your experience?

Thanks for the AMA WSI.

**Raif Tekin (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj7p3z/)

Hello. Raif here from R&D.

Using a browser is the equivalent of being an automated end-user and acts as a proof-of-concept showing that the target's "black box" is solvable. Once an automated browser achieves that initial bypass, it opens a window of opportunity to decide your long-term strategy: do you continue running full browsers, optimize them via network/resource blocking, or reverse-engineer a browserless HTTP approach?

If a target webpage has "soft rules"—for instance, granting access to specific geolocations based on a high enough HTTP client score—using that HTTP pathway should definitely be considered. It is by far the cheapest and fastest option available. However, these types of soft rules rarely hold up under heavy request volume or large-scale customer load.

A browserless HTTP solution is obviously ideal for execution speed—provided it lasts long enough. But whenever target websites or WAFs push backend updates, reverse-engineered HTTP signatures tend to break, demanding continuous maintenance, beside not-happy customers due to the outage.

This is where leveraging a full end-user browser becomes a major long-term advantage: you bypass the need for constant reverse engineering. Backend developers and WAFs cannot afford to block legitimate end-users, and by operating through a real browser, you align yourself directly with that safe traffic profile.

Regarding session duration (session over time):
The strategy here revolves around deciding whether to maintain long-lived sessions or continuously rotate short-lived  sessions.

While a long-lived session paired with accurate client-side telemetry and request logs can remain valid longer, real end-user behavior on that specific target must be evaluated first. If the target is designed for quick "find-and-abandon" interactions (e.g., simple lookup tools or price checks), there is no need to engineer complex, expensive long-lived sessions: short-lived sessions will mirror real human traffic already.

---

<a id="q-pbiqdmt"></a>
## When scraping data behind an authentication wall using a single static IP address, what architectural and operational considerations should…

*Topics: TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure, Monitoring, maintenance & data quality*

**Asker:**

**When scraping data behind an authentication wall using a single static IP address, what architectural and operational considerations should be followed to maintain account stability and avoid triggering security systems or account banned?**

Specifically:

* How should session management be handled (cookies, tokens, refresh cycles)?
* What request patterns are considered healthy for an authenticated user session?
* How should scraping frequency, concurrency, delays and human like behaviour be designed?
* What browser/environment signals should be considered (headers, user-agent consistency, browser fingerprint, etc.)?
* How can we differentiate between normal user activity and automation from the platform's perspective?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj878v/)

This is a use case we do not support.

Scraping behind an authentication wall is fundamentally different from public web scraping. The infrastructure, security requirements, and operational cost are much higher.

There can also be a clear Terms of Service issue, depending on the platform and the type of access involved.

For those reasons, we do not design scraping systems around authenticated accounts. Our focus is on public web data and use cases where the access model is clear.

---

<a id="q-pbiqh5g"></a>
## For any auth/non-auth scraping, which approach is safer and more reliable: DOM scraping or API-based scraping?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

**For any auth/non-auth scraping, which approach is safer and more reliable: DOM scraping or API-based scraping?**

I want to understand:

* When should API scraping be preferred?
* When is browser/DOM scraping necessary?
* Pros and cons of both for scalability and maintenance

**Scrape.do team (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbivg0q/)

API scraping is much safer because it has cleaner data most of the time and it is reliable because it breaks less (because there are way less reasons to change the working backend of a website.

You should prefer it **whenever** you have the chance. It's also going to cost a whole lot less.

some websites will be static so you can scrape DOM, on some websites content you want will need to be rendered because the content you want is behind JS.

API scraping has all the pros (speed, reliability, data quality) and browser scraping has all the cons (expensive, slow, unreliable)

---

<a id="q-pbiqntr"></a>
## Roughly what percentage of your traffic still works with a basic one-credit request, and how has that changed over the last few years?

*Topics: Scaling & infrastructure, Monitoring, maintenance & data quality*

**Asker:**

For a small business, the basic request is still what I'd want to use whenever possible. Once you start needing more infrastructure just to get the same data, the cost and maintenance can add up pretty quickly.

Roughly what percentage of your traffic still works with a basic one-credit request, and how has that changed over the last few years? Is the jump to more expensive requests happening on most sites, or mainly the harder ones?

**Raif Tekin (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbix9ha/)

Hello. Raif from R&D. Roughly 25% of our total load still works with basic (datacenter) pool. As you mentioned; once customers require stable data, we have to switch to better quality proxies for long term stability. Thus let's our customers make their financal plans healthier than unexpected cost increase in the middle of the term. However I could say one of our biggest traffic source is still using datacenter pool with the minimum possible cost and we are able to make millions of requests per day for our customers. This is possible due to policies of our target. Sharp example would be Google search. Google search always had a market, which is way more expensive nowadays. Google started to strict their firewall rules further and infrastructure costs increased instantly.

---

<a id="q-pbis4sh"></a>
## Is there an anti-bot technique that looks sophisticated but is usually easier to bypass than people think??

*Topics: Scaling & infrastructure, Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Is there an anti-bot technique that looks sophisticated but is usually easier to bypass than people think?? Conversely, what appears simple but causes serious problems at scale?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj8el4/)

The first one that comes to mind is ASN blocking. It can look extremely simple, but it can block an entire data center network very quickly.

Data center proxies are also easier to identify when their network characteristics remain consistent. Blocking at the ASN level is a different story because the blast radius can be much larger.

The opposite is definitely browser-based scraping. It looks simple because a few requests can work perfectly. But once you scale it, CPU costs, concurrency, session isolation, fingerprint consistency, crashes, and latency can become serious problems very quickly.

---

<a id="q-pbitizk"></a>
## Honestly, I think this is one of the first things customers should ask a scraping provider, even before asking about pricing.

*Topics: Cloudflare*

**Asker:**

From r/ProxyEngineering:
[reddit.com/r/ProxyEngineering/…/pbbnlsl](https://www.reddit.com/r/ProxyEngineering/comments/1wn1r1i/comment/pbbnlsl/)

**Asker:**

Always wondered how each provider does this, so when a client comes to you and says "our scraper stopped working," what's your triage process before you go troubleshooting the user's setup/code?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj07y0/)

Honestly, I think this is one of the first things customers should ask a scraping provider, even before asking about pricing.

For us, this is where a lot of the difference starts.

We already monitor customer traffic in the background. We use both automated systems and people to check accounts every day. If we see something going wrong, we usually start looking into it before the customer even notices.

So if someone has to come to us and say “my scraper stopped working”, we actually see that as a failure on our side.

When they do reach out, they can talk directly to our engineering team 24/7. There is no customer success layer in between. We look at their traffic, figure out where things are breaking, and start working on the scraping side.

Most of the time, we do not even need to see their code. We can usually find the problem from the traffic itself, reproduce it, test different approaches and fix it from our side.

I think this is also a big part of why we received an industry award for support in 2025. Our support is basically engineers working directly with engineers.

**Asker:**

Noice, here are my questions:

- Do you maintain separate bypass logic per Cloudflare version and config, or is there a way to build something that adapts automatically as the new changes come out?
- At million of pages a month, how often are you rewriting bypasses because a target changed something, vs how often things just keep working?
- What's your proxy evaluation process look like? Do you have a scoring system or something?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj4gow/)

We do not track Cloudflare versions and build a bypass for each one. We build systems that behave like real browsers and real users.

For example, when Chrome moves from 150 to 151, there can be subtle changes that we miss. Cloudflare can then detect those differences. We have thousands of test cases before every change, but we accept that something will eventually get through.

When that happens, we investigate how we were detected and fix the underlying behavior. We focus less on “what did Cloudflare change?” and more on “does this actually look like a real user?”

**Asker:**

Regarding Cloudflare, since it isn't the same everywhere. Is there a provider that's more consistent site to site, or are they all this inconsistent? Because more and more I think about it, everyone is struggling with Cloudflare

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj4u5d/)

I think almost every serious vendor struggles with Cloudflare to some extent. The difference is mostly in how they approach it.

We try to make the traffic behave like a real browser first, rather than optimize around a specific Cloudflare configuration.

On some of the hardest Cloudflare-protected sites we handle, we run millions of requests with roughly 1–3 second response times across multiple domains. At that scale, consistency comes less from a “Cloudflare bypass” and more from how realistic and stable the entire browser/request stack is.

---

<a id="q-pbivgfz"></a>
## For anyone unfamiliar with Scrape.do, can you introduce the team, explain what you have built and tell us what types of scraping problems…

*Topics: Scaling & infrastructure*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbivgfz/)

Hey everyone, Ian here.

Really excited to welcome the Scrape.do team to the AMA.

We route a significant amount of traffic through Scrape.do inside ScrapeOps, and they have consistently been one of our strongest providers. We know the team well, and they are deeply technical, genuinely understand web scraping and have built some excellent infrastructure.

I’m looking forward to getting beyond the usual feature-level discussion and learning what actually happens behind the scenes when scraping billions of pages across thousands of different websites.

For anyone unfamiliar with Scrape.do, can you introduce the team, explain what you have built and tell us what types of scraping problems you primarily solve?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbiyryg/)

Hi everyone, and hi Ian!

I am Batu, founder of Scrape.do. I've worked in web scraping and reverse engineering for many years, and I've been building Scrape.do since 2020.

Really happy to be here. It is going to be a fun day talking about what happens behind the scenes :) I already see some great questions coming in.

We have been working together for years, so it is genuinely great to see that you also recognize the quality of what we have built.

Our team has handled all kinds of scraping challenges over the years, so we will try to give detailed, honest answers and dive deep into the technical side wherever we can today.

---

<a id="q-pbivim3"></a>
## How much comes down to the proxy itself versus headers and TLS fingerprints, browser rendering, and session or cookie management?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbivim3/)

I am curious how you would break down what it takes to scrape difficult websites today.

How much comes down to the proxy itself versus headers and TLS fingerprints, browser rendering, and session or cookie management?

Has the hardest part shifted away from sending independent, stateless requests and toward maintaining state across chains of requests, with valid cookies, consistent identities and healthy browser sessions?

Which layers matter most in practice, and which ones get more credit than they deserve?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj51cx/)

I think the industry has clearly shifted toward session continuity.

Proxy quality still matters, but it is only one part of the picture now. Session history has become one of the strongest signals: cookies, identity consistency, request patterns, and how a session behaves over time.

A relatively small set of a few thousand difficult domains drives a huge part of the industry. What happens on those sites tends to become the blueprint for how others evolve.

So yes, the hardest part is increasingly less about sending a good individual request and more about maintaining a healthy, consistent identity across a chain of requests.

---

<a id="q-pbivkrn"></a>
## It is the technical knowledge and internal tooling that allow you to diagnose a blocked target, test different approaches and… Is that how you see it?

*Topics: Scaling & infrastructure*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbivkrn/)

My suspicion is that the real advantage of a large scraping API is not one secret bypass, proxy pool or browser configuration.

It is the **technical knowledge and internal tooling that allow you to diagnose a blocked target**, test different approaches and find a reliable solution much faster and more cheaply than an individual scraping team could.

Is that how you see it? What is Scrape.do’s real technical advantage when it comes to scraping thousands of protected websites efficiently, reliably and at scale? What have you built internally that would be difficult for someone outside the company to replicate?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj5squ/)

I think the biggest advantage is our team. We built internal tools around our team’s know-how, and those tools continuously generate signals that feed our core systems.

When WAF techniques evolve, our advantage is how quickly we can understand what changed and implement a new approach. At thousands of domains and millions or billions of requests, this becomes as much an organizational problem as a technical one.

But if I had to pick one technology that is genuinely difficult to replicate, it is this: more than 99% of our requests work without a browser.

We can reproduce capabilities that normally require browser rendering without actually running the browser. That gives us a major advantage in speed, performance, and cost.

We do have really high-quality browser infrastructure internally, but the real advantage is how rarely we actually need to use it. If you need to use a browser for scraping, you're probably wrong :)

---

<a id="q-pbivvk7"></a>
## Is it important to create a successful session once and then reuse its cookies, IP and browser identity across many requests?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Monitoring, maintenance & data quality*

**Asker:**

is it important to create a successful session once and then reuse its cookies, IP and browser identity across many requests?

Do you maintain pools of validated sessions for difficult targets? and how do you identify when a previously successful session has been flagged or is no longer useful?

Thanx

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj1mqq/)

Yes, for some domains this is definitely useful.

For difficult WAFs, we can create sessions that have been browsed in a way that looks like a real user session, then keep them ready for requests. This is a fairly common approach for some of the more difficult targets.

The tricky part is not just creating a session. It is creating the right combination of IP, browser identity, cookies and session behavior that actually makes sense together. Automating that reliably requires quite a bit of reverse engineering.

As for knowing when a session is no longer useful, the simplest signal is usually the WAF itself. If that session starts getting blocked or challenged, we know it has lost its value and can retire it.

---

<a id="q-pbiwz73"></a>
## Are you seeing more websites use "soft blocks" instead of obvious CAPTCHA pages or 403 responses?

*Topics: CAPTCHAs*

**Asker:**

Are you seeing more websites use "soft blocks" instead of obvious CAPTCHA pages or 403 responses?
I mean things like requiring JavaScript unnecessarily, reducing results per page, hiding links behind redirects, omitting some records or quietly returning a degraded version of the page. How common is this becoming?

**Asker:**

How do you distinguish between a legitimate variation in the page and a deliberately degraded response intended for automated traffic?

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj0ovg/)

We are also building some newer systems around AI-based response validation. For example, we can send the raw response through a small language model to verify whether the content actually looks like a valid response.

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj0mvo/)

Yes, absolutely. We are seeing more of this.

A full block or a JavaScript challenge is actually quite easy for us to detect. The harder cases are when the response looks successful but the content is quietly degraded.

For example, if a page returns 5 records instead of 10, some links disappear, or the site returns a slightly different version of the page, our automated checks might not always catch it immediately.

That is where things usually move to manual investigation. We look at the response size, headers, content and other signals to understand what changed.

These cases can be difficult to detect, but they are usually easy to fix once we understand what the website is doing. In many cases, we can identify and resolve them within a few minutes.

---

<a id="q-pbj2fd7"></a>
## For example, if several unrelated sites start showing the same failure pattern, can you usually apply what you've learned from one target…

*Topics: Choosing & benchmarking proxy providers, Scaling & infrastructure*

**Asker:**

The interesting part of operating at that scale is probably the amount of data you get about the scraping process itself.

Once you're dealing with billions of requests across different sites, patterns should start showing up that wouldn't be visible from a single scraper. Changes in success rate, response codes, latency, session lifetime, incomplete results, etc.

That makes me wonder how much of what you've learned is **actually reusable.**

For example, if several unrelated sites start showing the same failure pattern, can you usually apply what you've learned from one target to another? Or does each site end up having its own set of rules once you look closely enough?

**Asker:**

Then the anti-bot side is interesting for the same reason.

Two sites can use the same provider but have very different behaviour, soo the vendor name probably does not tell the whole story

* What are the hardest setups you're seeing currently, and what actually makes them difficult?
* Would you measure that mainly through request success rate, latency, CAPTCHA frequency, session lifetime, or something closer to data quality?

**Mert B. (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj8pw4/)

We keep a close eye on all the factors you mentioned. Since [Scrape.do](http://Scrape.do) currently uses a credit-based pricing model rather than bandwidth-based pricing, bandwidth consumption per request is also important to us. We monitor and optimise it using these metrics to keep performance and efficiency high. 👍

**Asker:**

Now, this is my last question, and its my hobby question in these AMAs. You know about the recent changes around Google Search URLs and Cloudflare's handling of different types of automated crawlers make this even more interesting.

Googles [`google.com/goto`](http://google.com/goto) changes have already required search/data providers to adjust how they extract and normalize destination URLs. Cloudflare has also been separating Search, Agent and Training crawler activity rather than treating all automated traffic the same.

It makes me curious about the less obvious tooling around all of this.

**What small tools have quietly become part of the daily workflow over the last year?**

**Could be an open-source repo, Chrome extension, API, browser utility, bookmarklet, debugging tool, anything really.**

And which ones actually made a measurable difference? Faster debugging, fewer failed requests, better data completeness, shorter investigation time, whatever showed up in the numbers.

**Those random little tools that end up saving an hour every week are usually more interesting than the big tools everyone already knows about.**

Would be great to hear from the whole team on this one too. u/scrape-do, u/batuhanzyn, u/mertbekci, u/raifpy, u/zfcsoftware , u/bootlegDonDraper .

**What open-source projects or small utilities have made it into your regular workflow lately?**

**Mert B. (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj84m2/)

Our use of open-source tools is actually quite limited. For security and operational reasons, we build most of our debugging and testing tools in-house around our own requirements, and naturally, we don't make many of them public.

One example we can share publicly is <https://scrapeman.app>, which is one of the tools we've built for scraping-related workflows.

**Mert B. (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj7m22/)

Mert here, Team Lead at Scrape.do. 👋

At this scale, we can definitely identify patterns that would be much harder to notice when working with a single scraper or target.

Some of what we learn is reusable. For example, when multiple domains show similar changes in success rates, response codes, latency, or CAPTCHA behavior, our experience with one target can help us diagnose another much faster.

However, even when different websites use the same WAF provider, their configurations and parameters can be very different. So there isn't always a solution that can simply be copied from one domain to another.

In practice, we reuse the knowledge and techniques we've gained across billions of requests, but we still analyze each domain individually and apply a domain-specific solution when necessary.

---

<a id="q-pbj5857"></a>
## Great. What's the refresh reality on those, though?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Hey, Ready Scraper APIs are what caught my eye; Google Trends, Maps, News all returning parsed JSON is a nice shortcut. Great. What's the refresh reality on those, though? Am I getting live data at request time, or is anything cached server-side? For time-series experiments the update cadence completely changes what I can build.

And when a target changes their layout, does the parsed-JSON endpoint break silently or do you version the schema? To me Nothing kills a dataset faster than a field quietly going null.

**Batuhan Özyön (Scrape.do)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbj8p75/)

For the Ready Scraper APIs, the goal is to return data from the target at request time rather than serve a stale cached dataset.

When a target changes its layout, we do not want the API to silently return broken or partially parsed data. Our internal systems detect these changes and can automatically generate a PR for the parsing logic. The remaining step is often just the production deployment.

The bigger point is that there is a large operation behind these APIs. We monitor the targets, detect changes, adapt the parsers, and keep the output stable.

For time-series work, I would still treat the response as a point-in-time snapshot rather than assume that the source itself updates on a fixed schedule.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- And I think to myself... · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbbllud/)
- View in your timezone: [Wednesday, September 23 at 10:30 AM GMT+3][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pb4ft2q/)
- How you bypass linux environment detections at scale and when the bot captcha provider enforces gpu based detection, I have written gpu… · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/comment/pbksb7t/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Batuhan Özyön (Scrape.do), Scrape.do team (Scrape.do), Mert B. (Scrape.do), Raif Tekin (Scrape.do), Muhammet Derviş Aygan (Scrape.do) and Selman Gokce (Scrape.do), Web Scraping Insider AMA #10: "Scraping Difficult Websites at Scale with the Scrape.do Team" (r/WebScrapingInsider, 2026-09-22). https://www.reddit.com/r/WebScrapingInsider/comments/1wm6hz9/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
