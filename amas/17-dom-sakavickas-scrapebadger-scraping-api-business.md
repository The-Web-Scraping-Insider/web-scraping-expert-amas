---
ama: 17
title: Why Build Another Web Scraping API? with Dom Sakavickas and Casper of ScrapeBadger
guests:
- reddit: scrapebadger
  name: Dom Sakavickas
  company: ScrapeBadger
  role: Co-Founder
- reddit: Vel-Tas-Pats
  name: Casper
  company: ScrapeBadger
  role: Co-Founder
date: '2026-11-27'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/
article: https://scrapeops.io/blog/why-build-a-web-scraping-api-now/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- captchas
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
- scraping-business-and-careers
questions_answered: 21
---

# AMA #17: Why Build Another Web Scraping API? with Dom Sakavickas and Casper of ScrapeBadger

**Guests:** Dom Sakavickas (Co-Founder, ScrapeBadger), Casper (Co-Founder, ScrapeBadger)  
**Date:** 2026-11-27 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/why-build-a-web-scraping-api-now/). This file is the cleaned source transcript.

**Credit:** answers by Dom Sakavickas (ScrapeBadger) and Casper (ScrapeBadger), from **Web Scraping Insider AMA #17** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What's the monthly request volume where maintaining an in-house headless browser fleet actually becomes cheaper than paying a managed API…](#q-19t2kavqd5tsx)
2. [How hard has it been to get your first customers?](#q-19t9n5s92y9lx)
3. [For anyone who hasn't come across ScrapeBadger yet, can you tell us a bit about yourself and what you've built?](#q-19t9u4i5f54ww)
4. [How is the shift toward AI agents changing your traffic patterns compared to traditional cron-job scraping?](#q-19t2pwpolbme9)
5. [When a customer brings you a difficult site, how far does your usual setup get you before it becomes a site you have to support…](#q-19t61m5nyzsx1)
6. [What has been harder so far, building a product people can rely on, or getting people to find it and give it a shot?](#q-19t9bfaliftwh)
7. [So I do pricing and stock monitoring for an online store half my week goes on fixing a feed that broke overnight, a promo that changed or a…](#q-19t9mtk7qe5uo)
8. [How much experience did you have running scrapers and proxy infrastructure in production before starting ScrapeBadger??](#q-19t2vbqpyvt43)
9. [How do you price difficult targets when retries and proxy costs can vary a lot?](#q-19t4qvqidfx9g)
10. [Which proxy providers have you had the best experience with in production? Is there a clear winner for datacenter or residential?](#q-19t7q0ktmxd7l)
11. [What did you focus on first to get the word out about ScrapeBadger?](#q-19t998hneyuxs)
12. [So I was messing with a headless browser the other week (hobby project) and hmm, how much of your work is actually managing browser…](#q-19t9uy9om30gw)
13. [What has changed most since you started, either in what customers want or in how hard it is to keep sites working?](#q-19t9va4057rc3)
14. [Curious how you price failed requests vs retries, credits burning on empty 200 responses always stings most](#q-19t9wg6yqi4v7)
15. [What is the rough split between requests you can handle with plain HTTP and a datacenter proxy, requests that need residential proxies, and…](#q-19t4m5u7pwffo)
16. [Which anti-bot setups give your team the most ongoing work?](#q-19t8csqbkform)
17. [How is your team dealing with scraping Google, considering the “poisoned” SERPs situation. What does it to differently to tackle the issue?](#q-19t9ucvu1expg)
18. [How are you running browsers in production?](#q-19t9vrtkcpzc2)
19. [Or do you rely mostly on third party providers for now?](#q-19t9w5kmcinfm)
20. [Did you try a few setups before settling on one?](#q-19t9y3qqw36eb)
21. [Are customers who relied on that API already coming to you for a replacement, and what do they ask for first?](#q-19t9yl1l8vrxf)

---

<a id="q-19t2kavqd5tsx"></a>
## What's the monthly request volume where maintaining an in-house headless browser fleet actually becomes cheaper than paying a managed API…

*Topics: Stealth & headless browsers*

**Asker:**

The build vs buy threshold is what Id like to hear more about. What's the monthly request volume where maintaining an in-house headless browser fleet actually becomes cheaper than paying a managed API markup, factoring in dev time?

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9wstu2ctnl/)

Casper can go deeper on the infra side, but from the money side, here's how I'd look at it:

Proxies cost the same whether you build or buy. Actually more if you build, because providers like us buy GBs in bulk. So the markup you're paying is mostly for maintenance

Rough math, say a managed API charges you $1 per 1k/req. At 1M requests a month that's $1k. One engineer who keeps a headless fleet alive costs $5-10k a month, and that's before servers and proxies. So under ~5-10M requests a month, buying wins almost every time

Above that it depends on the targets, not the volume. For easy sites with no real anti bot - build it, it gets cheap fast. For hard targets like Google or social, I'd still buy, because the fix cost there never ends

And at that volume nobody should pay list price. Talk to the provider, custom deals are lower than what you see on pricing pages:)

---

<a id="q-19t9n5s92y9lx"></a>
## How hard has it been to get your first customers?

*Topics: Scraping businesses, careers & the market, AI agents, LLMs & AI-powered scraping*

**Asker:**

Welcome Dom and Casper!

I've got a few questions :)

How hard has it been to get your first customers? Which has been your most useful/ reliable source of new customers?

Who is actually signing up and sticking around? Is it mostly people who already do web scraping, people building AI agents, or teams buying their first web scraping API?

Would you say your parsed data API endpoints are more popular than your standard HTML api endpoint?

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9vg5e63bj9/)

thanks Joe! The very first customers were easier than they should've been, because we started with twitter data on apify and there was already demand, people just weren't happy with what they had. We only had to be stable and affordable. The hard part came later, when we launched our platform went wider than twitter and had to win people one by one

most reliable source back then was reddit, now it’is outbound on linkedin. I went deeper on this under u/[community member] question

As we joke, our ICP is VC funded startups building data backed tools. They have unlimited budgets, they scale fast and they don't ask many questions about pricing haha

In general our everyday customers are doing rank tracking, social listening, price monitoring and LLM visibility tracking. It's mostly companies that already scrape and are tired of maintaining it, plus more and more AI agent builders coming through our MCP

Parsed endpoints, without a question. Most of our usage is the dedicated APIs, and the general HTML scraper is a small slice. People don't want to parse, they want JSON they can use

---

<a id="q-19t9u4i5f54ww"></a>
## For anyone who hasn't come across ScrapeBadger yet, can you tell us a bit about yourself and what you've built?

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9u4i5f54ww/)

Hey Dom, Hey Casper, welcome to r/WebScrapingInsider! Great to have you here.

For anyone who hasn't come across ScrapeBadger yet, can you tell us a bit about yourself and what you've built?

The thing I'm most curious about is why you decided to build another web scraping API. There were already plenty of providers out there, and a lot of them had been around for years. What did you think they weren't doing well enough to make it worth building your own?

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9ufjvivbqd/)

Hello, Ian and eveyone watching! My name is Casper, I am Software Engineer coming from Lithuania currently working on e-commerce startup where we scrape a lot of ecommerce stores during my day and also leading engineering at our ScrapeBadger ventures! :) My academic background in Software Engineering also included web-scraping topics - I tried writing mass-scale web crawler and run it in Azure cloud.

What comes to starting ScrapeBager - it actually lines up perfectly with major AI frontier lab improvements somewhere at the end of 2025 when we saw that new models can not only perform code autocomplete, but instead act like virtual colleagues and perform entire stack of tasks. Then we thought that we are no longer limited to gathering budgets, hiring big engineering team when essentially we have such powerful tool in our hands! Also, maybe a bit of naive enthusiasm aswell :)

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9uoewd9naa/)

Hey u/ian_k93 , thanks for having us! 🦡

Sorry for the corporate account (it's Dom), my personal one is banned. I'll share the reason under u/[community member] question above haha 👆

So in short, ScrapeBadger is a web scraping API with 50+ ready scrapers that return clean JSON. We mainly focus on specific targets rather than a generic scraper, but we do have that as well

Casper answered more on the technical side of why we decided to build it, but for me it was more about seeing the quality of other scrapers. How can such a bad quality service do 1M ARR and be profitable? So there was some youth maximalism that we can do better haha

---

<a id="q-19t2pwpolbme9"></a>
## How is the shift toward AI agents changing your traffic patterns compared to traditional cron-job scraping?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

how is the shift toward AI agents changing your traffic patterns compared to traditional cron-job scraping? I imagine agent-driven requests are way burstier and much more sensitive to response times since a user is usually waiting on the prompt.

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9w50csf9r6/)

We are definitely trying to prepare and optimize for agentic AI future (or at some degree presence, haha) - this definitely requires sub-second latencies where possible so agents are not on-hold.

We've shipped our MCP server and constantly observe scraping volumes through it vs API and MCP based traffic is still at 1-3% vs. 97% coming from our APIs.

We think this is generally because agents generally doesn't generate this much scraping volume as integrated solutions requiring API access, but we see MCP traffic slowly climbing and more and more users started using it with different AI agents.

Now we also try to bring our presence on every possible agentic data provider solution - like Apify, we observe a lot of traffic coming from these platforms, however, it's still hard to tell if that traffic is purely agentic, or yet traditional cron-based scraping schedules generate those.

---

<a id="q-19t61m5nyzsx1"></a>
## When a customer brings you a difficult site, how far does your usual setup get you before it becomes a site you have to support…

*Topics: Residential, ISP & mobile proxies, CAPTCHAs, Choosing & benchmarking proxy providers*

**Asker:**

When a customer brings you a difficult site, how far does your usual setup get you before it becomes a site you have to support separately.... I assume there is a point where it stops being generic.

**Asker:**

And how much of that infrastructure did you build yourselves, and what do you buy from other providers? Well, who owns the failure when a bought piece breaks is what I really want to know

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9uspn3bkf4/)

Hey, u/[community member] , great questions!

We do run Grafana dashboards collecting logs from our Generic Web Scraping API and aggregate by target origins. When we see some raising trends, we usually decide to try optimizing for that specific origin. This usually results in writing Dedicated Scraper API for that target because we do want to return structured JSON data for our clients so they don't have to work on parsing HTML themselves, we do also save on latencies and proxy traffic bandwidth this way. It is especially important for us to optimize for network traffic because we are billed by our residential proxy providers.

Sometimes it's just our marketing department when they come back after ahrefs, semrush research on some keywords trending in specific markets like South Korea (this was the way how we added Naver Dedicated Scraper API)

What comes to infrastructure - we host and build on bare metal dedicated servers, we try to outsource as little as possible this way saving as much costs as possible. However there are like things we cannot avoid outsourcing:

- Email sending (resend);
- Different types of HTTP proxies (residential, DC) from different vendors to keep our pool as big and diverse as possible;
- Patched stealth browser (custom developed version);
- Captcha solver tokens (when really needed);

---

<a id="q-19t9bfaliftwh"></a>
## What has been harder so far, building a product people can rely on, or getting people to find it and give it a shot?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Well, what has been harder so far, building a product people can rely on, or getting people to find it and give it a shot? And what has been the biggest challenge for you personally, I guess. In my experience clients tend to underestimate the maintenance side though

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9v1fdp79ya/)

Anyone can build a scraper now, until it breaks. And then there are guys like u/vel-tas-pats who can really maintain and fix it

Since I'm not from the technical side, for me the hardest part was of course finding people in the beginning. What really helped is that we have a really good product, so almost every test in the early stages became a paying customer

Now the game has changed a bit for us. As bigger players get to know us, we target bigger companies, which come with a lot of requirements, and the most painful one is pricing. So now the biggest pain in the ass is big companies asking for a price lower than what we pay for proxies. Even though they're happy with our quality, we can't do it

---

<a id="q-19t9mtk7qe5uo"></a>
## So I do pricing and stock monitoring for an online store half my week goes on fixing a feed that broke overnight, a promo that changed or a…

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Ok so I do pricing and stock monitoring for an online store
half my week goes on fixing a feed that broke overnight, a promo that changed or a page layout that moved
so this part of your setup is what I'm most curious about
Which of the data APIs was hardest to get working and which one still eats the most time to keep running?

Are those the ones that make the most money or are the simpler ones more profitable per hour of upkeep. Not asking for numbers, just which ones is actually worth the maintenance, from where I sit margin matters more than coverage

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9v5lhj1fdv/)

respect, you're living the exact pain we sell lol

for now, the hardest to keep running is Google for sure, as it's doing everything to stop companies from scraping it.. check the active SerpApi vs Google lawsuit:<https://www.seroundtable.com/google-loses-again-against-serpapi-42508.html>

Also social media. Facebook and instagram are implementing new anti bot detection, and reddit and twitter recently joined the club as well

Ecommerce is the most chill per hour I would say

Money wise, the ones that make the most money are also the ones that eat the most time. And you're right that margin matters more than coverage. That's why we price every API separately, based on what it costs us to run. If one doesn't pay for its upkeep, it gets repriced or paused

**Asker:**

On ecommerce being chill per hour, that's only true once the HTML lands cleanly.

Our biggest hidden cost is human: checking if two retailers really sell the same product, not just similar titles. We're starting to lean on AI product matching, with JEV. But one wrong pair still wreck the comparison.

Would you ever bundle something like "matched offers per SKU" on top of PDP scraping, or is that already way past where you want to sit?

Thanks as always.

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9yapgbpjqa/)

I feel this pain of yours as I have to deal with exact same things on my daily job which is ecommerce-shipping startup where we scrape many US retailers. Matching products is huge problem where AI technologies like recent JEV TypeOne model can help, however it costs at large scale...

In ScrapeBadger we currently have not roadmap plans for such aggregated solutions as we are simple data infra provider. Your use case is more what people and teams build on top of our data.

---

<a id="q-19t2vbqpyvt43"></a>
## How much experience did you have running scrapers and proxy infrastructure in production before starting ScrapeBadger??

*Topics: Stealth & headless browsers, Scaling & infrastructure, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Hi Dom!! How much experience did you have running scrapers and proxy infrastructure in production before starting ScrapeBadger??

What did you have to learn on the job, and what did you think would be easier than it turned out to be? asking rn because im trying to Figure out what to learn first

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9vl8h0xee8/)

Hi u/[community member] , my experience with running scrapers & proxy infrastructure started in university when I was writing my final thesis on mass-scale web crawler. Later in my professional software engineering work career I continue scraping mostly ecommerce targets where I gained most of the industry knowledge on how usually sites protect themselves and which proxies works where.

If I could suggest you the learning path I would say you must always stay "hungry" and curious :)

1) Learn the foundations: TCP/IP, networking, how browser engines work and render content you see, different types of proxies, how they differ in terms of network layers, pricing, effectiveness (data-center vs residential, mobile ones)

2) Constantly scan github for new interesting repositories in web-scraping space: new trending open-source HTTP clients tailored for scraping (curl_cffi, httpcloak, etc..), patched browsers & their libraries (Patchright, Playwright, Camoufox, Cloakbrowser), the most interesting ones for me - people trying to reverse engineer custom bytecode Virtual Machines that anti-bot vendors like Akamai employs.

3) Participate in online & live conferences - I can especially recommend OxyCon which happens every year and bring web-scraping industry experts (legal, engineering, leadership) from entire world.

Also, what is your primary goal for learning web scraping? Do you want to find the first related daily job or start your own company/tool? Learning path essentially depends on your goal :)

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9uvf9wp25f/)

Hey! Personally, not much. Back in 2021, Casper and I run a crypto signals tool that scraped twitter, that was my first real touch with scraping, but I never went deep on the infra side

so probably u/vel-tas-pats can answer this

---

<a id="q-19t4qvqidfx9g"></a>
## How do you price difficult targets when retries and proxy costs can vary a lot?

*Topics: Monitoring, maintenance & data quality, Scaling & infrastructure*

**Asker:**

I'm with ScrapeBeaver, so I'm curious about a few things from another provider's perspective:

1. How do you price difficult targets when retries and proxy costs can vary a lot? Do you absorb the extra cost, charge different rates, or limit how much work a request can trigger?

2. What counts as a successful, billable Google request for you? If the response is valid JSON but has missing results or unusable links, is the customer still charged? How do you handle disputes about data quality?

3. What made your first paying customers choose ScrapeBadger over established providers? Did their reasons match what you originally thought would make the product different?

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9uayli8gf4/)

I love how animals run this market, but I still don't know why haha

1. This one is hard, and we still haven't found a solution that makes everyone happy. Right now every API has its own credit price, based on what it actually costs us to get a successful result there. That makes it super complicated for first time users to understand, since everyone wants a price per 1k requests. As an example in october proxy prices jumped and we had to reprice every API by its margin instead of one flat increase. Not fun, but now every API pays for itself
2. Like everyone, we got hit by the goto update. We charged for any 200 response, so if there was a goto link, the client was charged as well. This past week we've been doing fine with goto, looks like we found a solution, at least for now.. The goat the myth the legend u/vel-tas-pats haha
3. A little bit of a backstory, so we started as a Twitter scraper on Apify, and a few months later launched our own platform, Twitter only at first. A lot of companies switched to us from Bright Data and other big names, mainly because of quality. It was stable data at a fair price. We also put a lot of effort into customer support. We're a small team and we use AI a lot, so when something breaks or someone asks for a feature, it's usually live in days

---

<a id="q-19t7q0ktmxd7l"></a>
## Which proxy providers have you had the best experience with in production? Is there a clear winner for datacenter or residential?

*Topics: Choosing & benchmarking proxy providers, Residential, ISP & mobile proxies*

**Asker:**

Dom Capser, thanks for joining AMA, i am in proxies as well, so do take my bias into account :D.

which proxy providers have you had the best experience with in production, is there a clear winner for datacenter or residential on price and reliability, or does it just depend on the workload.

so 2 separate things really, who held up, and whether anyone wins outright, and yeah i know the answer is probably it depends

thanks

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9uz6m6n2n8/)

Our strategy is to have as many providers and as big a pool as possible, because every target works best with a different setup, and we use AI to rotate and optimize them. So there's no clear winner, it really depends on the target. We mainly rely on resis, but we also have datacenters for simple ones

On price, we've set an average we can pay per GB per month. That means we can pay more for the quality ones and try to squeeze the price on the cheaper ones

Also, I don't want to mention any names because I don't want my inbox to explode haha

**Asker:**

the per-GB budget idea is interesting, feels close to how we think internally as well.

do you segment that by target class at all, or one blended ceiling for everything and let the AI route?

my worry when i tried something similar was that the "cheap but fine" suppliers quietly soaked up too much traffic until a target changed and everything broke at once, maybe i'm just being dumb here lol.

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9xm8tfwvmq/)

It's one blended average across our resi providers, we don't set a separate ceiling per target class. The AI routes inside that, and we watch the cost per API to see where the money actually goes

on the "cheap but fine" risk, what saves us is monitoring. We run test requests on our endpoints all the time, so when a target changes we usually see it fast

how the AI actually splits traffic between suppliers is a question for u/vel-tas-pats, he'll explain it better than me

---

<a id="q-19t998hneyuxs"></a>
## What did you focus on first to get the word out about ScrapeBadger?

*Topics: Scraping businesses, careers & the market*

**Asker:**

hey Dom, quick one from another builder.

what did you focus on first to get the word out about ScrapeBadger?

and what has worked best for getting paying customers?

ngl the stuff that went nowhere is the part i most want to hear, soooo much time gets saved by knowing what to skip

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9utadbzj8l/)

When I was starting to get our first customers, I was so tired of those X and Reddit posts saying you should focus on where your customers hang out and so on. But it's actually true, and now I'm saying the same thing, so sorry for another generic answer haha

Basically we started on apify as a twitter scraper, so the first users came from there before we even had our own platform

After that, Reddit was the one that moved the needle. I was posting in scraping subs, answering people, ngl spamming a bit, and that's why my personal super quality reddit account got banned. And then 10+ more that I bought.. 😃

Now the biggest source of revenue is outbound on Linkedin, and my organic linkedin posts work great too. Basically it's a combination, you connect with people, do outbound and post at the same time. It works great, but you need to be cringe on Linkedin, that's the price

What went nowhere: cold email with "AI personalized" openers. Offering free sample datasets didn't work either, everyone offers that. Broad search ads were way too expensive for us, a signup cost more than it's worth to us at this stage. And SEO is slow, months before you see anything, so start it early

---

<a id="q-19t9uy9om30gw"></a>
## So I was messing with a headless browser the other week (hobby project) and hmm, how much of your work is actually managing browser…

*Topics: Stealth & headless browsers*

**Asker:**

So I was messing with a headless browser the other week (hobby project) and hmm, how much of your work is actually managing browser sessions?

Do you reuse them across requests, mostly start fresh, or keep a pool around? What do you save by reusing them, and how much extra work does that create? ok thats kinda two questions, anyway curious

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9xeliijbj4/)

1) We rely on external vendor for patched Chrome (at C++ levels). We expect it to ship new versions every week with ongoing Google Chrome updates (which became super frequent past months).

2) We run the fleet of 1) browsers on bare-metal servers on our server provider, load-balance between. We keep instances opened to save on startup costs, yet track long-running ones and kill and relaunch them to prevent unavoidable memory leaks piling up over time. we also keep browser profiles for some requests where needed to keep requests consistent.

3) The fleet we use - we set its settings to imitate real desktop (virtual display), make sure it doesn't leak underlying Linux OS anywhere (WebGL, GPU, performance API, fonts)

---

<a id="q-19t9va4057rc3"></a>
## What has changed most since you started, either in what customers want or in how hard it is to keep sites working?

*Topics: Scraping businesses, careers & the market*

**Asker:**

You have been live nearly a year now... GREAT.

What has changed most since you started, either in what customers want or in how hard it is to keep sites working?

Would any of that change what you build first if you were starting today? imo year one is where the roadmap gets rewritten anyway.

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9vz1ncvcx0/)

Tbh we never had a big plan. It started as a side hustle, selling twitter data on apify. A few months later we launched our own platform, just with twitter, and the rest is history

A lot has changed actually, and all of it to the harder side. Many new competitors came in, and sites are getting harder to scrape. So if I had to start from the beginning now, I probably wouldn't do it. I'd look for alternatives. You can still find some interesting opportunities, and we're exploring a few on the side as well. Same scraping niche, just not pure APIs, since those also come with legal risk

---

<a id="q-19t9wg6yqi4v7"></a>
## Curious how you price failed requests vs retries, credits burning on empty 200 responses always stings most

*Topics: Choosing & benchmarking proxy providers, Scaling & infrastructure*

**Asker:**

From LinkedIn:  [linkedin.com/feed/update/urn:li:activity:7531391507925360640](https://www.linkedin.com/feed/update/urn:li:activity:7531391507925360640/)

curious how you price failed requests vs retries, credits burning on empty 200 responses always stings most

**Dom Sakavickas (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9x48vqc8bo/)

We don't charge for failed requests, and retries are on us, you only pay for a successful result

The tricky one is a 200 with poisoned results. We can't always spot those right away, so at first they get billed. Then the process is simple: the customer sends us a support ticket, we check the logs, see how many requests were affected, refund those credits and fix it so it doesn't happen again

---

<a id="q-19t4m5u7pwffo"></a>
## What is the rough split between requests you can handle with plain HTTP and a datacenter proxy, requests that need residential proxies, and…

*Topics: TLS, HTTP/2 & browser fingerprinting, Residential, ISP & mobile proxies, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

sorry if this is basic, i was going to ask something smarter but...

what is the rough split between requests you can handle with plain HTTP and a datacenter proxy, requests that need residential proxies, and requests that need a browser?

and does that split look very different for your dedicated data APIs? idk maybe its probly obvious

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9v7gbsz4tc/)

This generally depends on specific target, there is no universal split formula. We always apply such mental thought model when guiding our AI agent pipelines to implement new scrapers:

1) Start with basics - run on cheapest shared DC proxies with bare HTTP client (of course you have to use HTTP clients dedicated for web-scraping, we can recommend two opensource ones: curl_cffi (curl-impersonate) and httpcloak which have latest browser versions presets for TLS/network stack consistency with what real browsers send.

2) If 1) fails, we investigate failure space - whether it's just proxies or some sort of browser sampling. If it's just proxies quality we try to run on residential proxies that our vendors provide and check for results. if it still fails, we invest time to analyze if there are some browser fingerprints being sampled (anti-bot solution applied like Cloudflare, Akamai, Kasada, PerimeterX or any other) - then we usually try to perform initial render with our stealth patched browsers to get valid browser fingerprints, cookies and for subsequent requests, if possible, reuse those with simple HTTP client. 80% cases pages unlocks with such approach.

3) only if all above fails we do employ full browser-based scraping  + residential proxies and CAPTCHA solvers, but we try to avoid and delay this at any cost because it brings massive compute costs and limits scalability, this also increases our proxy usage bills...

---

<a id="q-19t8csqbkform"></a>
## Which anti-bot setups give your team the most ongoing work?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

u/vel-tas-pats which anti-bot setups give your team the most ongoing work? Can two sites on the same vendor be miles apart in how hard they are to support? What makes one a recurring headache?

**Asker:**

My guess is the per-vendor part carries over and the per-site config is where the hours go. curious if that matches what you see, or if the vendor update cadence hurts more

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9vx6gf76ed/)

Great questions!

I would say biggest problems come from the ones which protect themselves with multiple anti-bot vendors. Cloudflare + DataDome solution is pretty common. We observe that anti-bot vendors ship SDK browser sampling updates multiple times a week and their detection vectors improved massively - it's getting seriously hard to patch/fake those. This is the reason we are currently outsourcing custom patched browser solution which patches these detection vectors at source code level (essentially close-sourced C++ patches).

We hope to be able to deploy and maintain our own custom browser engine in the future, especially with the power of AI engineering, however, currently, that's another big research area which drags too much effort, so we skip for now.

Answeing about same anti-bot vendor on different sites - yes, exactly that as target site usually configures the strictness levels it wants to be applied in the dashboards of these anti-bot vendor solutions. More strict configuration = less scrapers, but more false positives impacting real customers so as we see many avoid too-strict configurations which makes our job easier...

The hardest configuration to battle is: network check (proxy quality checks) + browser sensors (Akamai, DataDome, Cloudflare, others...) + AI behaviour analysis on request patterns.

**Asker:**

Thanks for answering u/Vel-Tas-Pats . closed-source C++ patch route makes sense for now, but i think its brutal too to keep in sync.

u/scrapebadger just curious how you budget engineer-hours vs proxy burn on those Cloudflare+DataDome stacks, does one dominate? If you do that.

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9xzlfbuntu/)

Yep, we rely on the vendor which keeps those patches in-sync on weekly basis for now, however we do have worries what happens when/if they leave the market. We don't believe in the future of open-source in this area (like Camoufox) if they keep patches opensource. You either have to maintain in-house solution and patch yourself or find reliable vendor to outsource this burden. We prefer the second approach for now.

---

<a id="q-19t9ucvu1expg"></a>
## How is your team dealing with scraping Google, considering the “poisoned” SERPs situation. What does it to differently to tackle the issue?

*Topics: Scraping businesses, careers & the market, AI agents, LLMs & AI-powered scraping, Monitoring, maintenance & data quality*

**Asker:**

From r/ProxyEngineering/

1. How is your team dealing with scraping Google, considering the “poisoned” SERPs situation. What does it to differently to tackle the issue? Or do you also struggle with receiving correct information just the same as the competitors in the market?

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9wlmhxv411/)

Yes, Google currently is super hostile towards AI agents and scrapers, we are facing these issues:

- poisoned SERP results - generally to reliably track and measure % you need to collect and store massive amount of historical results data for various keywords. The broader historical set - the better accuracy you can estimate the % of your returned queries are poisoned. The bad thing is that you have to update this historical set because rankings are constantly changing and old set becomes unreliable over time.

- goto redirect urls - this is tough, we observed that since November 18, Google applied timed-delays enforcing. Generally you can resolve 1-3 urls for any search result and with more asked you get exponentially raising timed delays 4-8-16-32 seconds. This reduces scraping speed massively. If delayed URLs are not problem, this seems to be not that big of an issue, but if speed is essential, you must find some shortcuts that avoids goto urls alltogether (we see almost all SERP API providers currently struggling with this. SerpApi somehow solved this issue, however, we are not sure how. What we observed is that Google returns direct URLs when using signed-in accounts.

- banning a lot of residential proxy vendors IP - google is especially hostile towards proxies. You have to keep huge, clean residential pools to scrape Google SERP at massive scale.

Also we get reports that Google might have launched A/B tests for restricting SERP results for 2,3,4 pages for logged-in sessions only. Our prediction is: Google in 2027 will close the doors for anonymous users like other platforms already do (X, Reddit, Facebook, Instagram).

**Asker:**

2. My question will probably not be as typical as you would expect, but how do you compete against already well established scraping providers. Especially now, that whole scraping scene is shifting towards web search apis, how do you make it work?

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9wvllruskk/)

1) Super fast support times & maintenance: our clients can expect to be answered minutes after support issue raised, we try to minimize incident-to-solution time with the AI help as much as possible.

2) Price - offer competitive, below avergate market price for Scraping APIs - we do not have massive amount of employees and entire departments generating no direct revenue (HR, legal, etc..) so we can offer lower prices, yet remain profitable. We do always try to get the best possible proxy rates from our vendors as proxies are main cost level deciding if your API rates bring some profit margin or not...

3) Research & find niche scraper targets that have not-too-big competition, yet shows some good volumes on tracking tools (Ahrefs, Semrush) or Apify marketplace. We've build Naver Scraper API this way.

4) Always be one-step ahead with current agentic AI developments - ship the system which is fully agent-ready, provide all AI tools: MCP servers, CLI tools, SDKs for every major programming language. Launch on every API marketplace & agentic platform.

**Asker:**

3. Why build and sell yet another scraper in this already oversaturated market, especially with having platforms like apify to choose from already premade solutions or github for same already premade solutions with a more DIY touch. I’m just trying to understand how can one stand out from the crowd. Friendlier pricing? Better customer support? How do you guys stand out?

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9x7fo6lvz8/)

You would be really suprised how fragmented this web-scraping market is - even with such a big players like Apify, Bright Data, Oxylabs, there are more space for smaller players :) Essentially because people always think that they can make scraper solution in-house for themselves (like you mentioned - find a lib on github, use it, that's it). It works on small scale if all you need is some simple, static target. But take hostile target like Google and you will end up in situation where you are battling its updates daily instead focusing on your primary business problem.

Businesses are not looking for just scrapers built, they are looking for reliable solutions to which they could outsource and not worry anymore about maintenance which is primary cost driver.  They expect almost-immediate response, indicent management. What happens if you run a business and your data acquisition solution breaks midnight? Let's say you rely on some third party Apify actor which is developed by indie-hacker dev. Response could take several days or even more... You want your workflow fixed in hours.

Businesses outsource ownership and expect responsibility and accountability from you as a vendor. They agree to be billed because of these reasons, not just because "you bring scraper API for them". It's a multi-dimensional problem.

---

<a id="q-19t9vrtkcpzc2"></a>
## How are you running browsers in production?

*Topics: Stealth & headless browsers*

**Asker:**

Welcome to WSI guys..

u/vel-tas-pats how are you running browsers in production? Once you had real traffic, what turned out to cost the most, and what change made the biggest difference to cost/request?

Memory/CPU or bandwidth, curious which one it was. Asking because that is where our bill goes rn

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9xkdjp3t45/)

Hi, u/[community member] , thanks!

Glad to be in this community.

We run the fleet of custom patched Chromium browsers and load-balance between them. We do run them on our bare metal servers (3x dedicated servers, Kubernetes cluster).

We always make sure that browser-based scraping is used only if essential and unavoidable. Generally if it is enough to generate initial browser fingerprints and cookies & reuse them with HTTP clients - we prefer that solution. We observe this works 90% of the time.

Memory/CPU is not that big of an issue, however, proxy bandwidth for residential IPs costs us an arm and a leg... Especially if used through our browsers fleet (we try to block unneeded third party API calls and asset loading like CSS, images, fonts)

---

<a id="q-19t9w5kmcinfm"></a>
## Or do you rely mostly on third party providers for now?

*Topics: CAPTCHAs*

**Asker:**

Hey guys, do you develop & maintain your own captcha solvers for certain targets, or do you rely mostly on third party providers for now? At your size which is more cost/time wise....

(same situation as outsourcing patched browsers)

I suppose is investing more in stealth, triggering less challenges and use third party for the rest

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9xodu2pgrl/)

1) We started with third party Captcha solver solutions, yet we saw that we lose profit margins when using them, so we decided to switch to in-house solvers where possible - this helped a lot, we do use AI voice/image based solving where possible making sure solving through valid browser session which is also being sampled by these captcha services.

2) Patched browsers - still outsource them, paying monthly license fees as developing in-house solution would cost us too many time & money at our current stage.

---

<a id="q-19t9y3qqw36eb"></a>
## Did you try a few setups before settling on one?

*Topics: Stealth & headless browsers*

**Asker:**

u/ScrapeBadger so browser are you running under the hood... did you try a few setups before settling on one? curious which one held up best in prod. ugh every headless setup i tried was fine for a week and then got real bad.. with account bans, + free headache per account.

also whats with all this YC flowing towards browser based projects?

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9yutp04c9w/)

We tried all major open-source solutions like Patchright + Chrome, Camoufox, Cloakbrowser public, but none of them held against browser updates + anti-bot vendors, because their teams are constantly scanning the space (github) and monitoring patches, fixing their solutions to time and spot them.

We lean towards reliable vendor which provides custom closed-source patches and ships patches browsers regularly to keep with latest Chrome versions.

We thought about developing our in-house solution (that is exactly what your mentioned YC companies does pairing these tools with AI agents to browse the web) - but that's just another level of engineering effort which we cannot afford at our current scale. You essentially have to hire entire team of C++ capable engineers who fully understands browser engine internals and also are AI-native users. There are not a lot of such people in market and their work hour cost a lot. Although you can be sure that almost all bigger scraping companies have such interal teams and develop their own browser solutions with their own properietary patches :)

---

<a id="q-19t9yl1l8vrxf"></a>
## Are customers who relied on that API already coming to you for a replacement, and what do they ask for first?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

One thing from reporting side. Reddit said it would retire RSS on 13 Nov and end the public data API in March 2027, and Dom you said social listening is one of your everyday use cases. **Are customers who relied on that API already coming to you for a replacement, and what do they ask for first?**

**Asker:**

Then my usual hobby question, I ask this every time. Reddit closing the API and Amazon naming 99 crawlers and agents in robots.txt (third-party count) makes me think data access keeps changing. u/vel-tas-pats **what small tools or hacks quietly became part of your daily workflow lately?**

1. a repo or extension, 2. a debugging trick, or a bookmarklet, anything really, doesnt have to be scraping. I saw curl_cffi, httpcloak and Camoufox in your earlier answer so just curious what sits next to them. Did any of it make a difference in the numbers, like faster debugging or fewer failed requests?

🙌

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9zefsmtsf6/)

1) employ yourself with AI agents which are not too restrictive in web-scraping area: Moonshot Kimi models, [Z.AI](http://Z.AI) GLM (Chinese ones, said to be distilled from western AI frontier models) - Claude and Codex models treat scraping questions as cybersecurity ones and very much often refuse to answer or downgrade to simpler model versions like Opus 4.8 which are nerfed and dumb... Always prompt pretending you are doing academic project 😆

2) Analyze your network traffic with sites like <https://tools.peet.ws/> hitting from your setups, also use <https://www.mitmproxy.org/> for proxying requests, <https://powhttp.com/> - inspect real wire traffic and compare against stock browser traffic, find gaps and patch them

3) Latest versions of modern web-scraping http clients: curl-cffi, httpcloak.

4) Follow all major people in web-scraping space in Linkedin: Pierluigi Vinciguerra, <https://www.linkedin.com/in/skilbeck/> to name a few, but there are  many more more. Keep updated on what they post - you have to stay in the loop in the space which is changing so frequently.

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9zqsbd2qed/)

The sad reality is that the highest demand asks and prospects are for targets which are closing - and unfortunately often the answer is that you as a scraping API cannot move forward due to legal implications. The general trend for 2026-2027: biggest platforms are closing doors behind logged-in sessions as they already gathered major people share, they see no problems to demand logging in anymore (from their revenue perspective) and they can surely employ their legal teams to monitor the space for the actors which try to break their closed doors.

**Casper (ScrapeBadger)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t9zswihbig1/)

first and most importantly this is because those platforms see frontier AI labs as their most hostile enemies (Anthropic, OpenAI) coming for their data to train models.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Friday, November 27, at 3:00 PM UTC][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/comment/19t2h4vv8x4wy/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Dom Sakavickas (ScrapeBadger) and Casper (ScrapeBadger), Web Scraping Insider AMA #17: "Why Build Another Web Scraping API? with Dom Sakavickas and Casper of ScrapeBadger" (r/WebScrapingInsider, 2026-11-27). https://www.reddit.com/r/WebScrapingInsider/comments/1y3gh1m/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
