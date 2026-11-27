---
ama: 2
title: Clean Web Data for AI with Massii, Creator of WebClaw
guests:
- reddit: 0xMassii
  name: Massii
  company: WebClaw
  role: Creator
date: '2026-07-14'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/
article: null
topics:
- residential-and-mobile-proxies
- anti-bot-systems
- stealth-and-headless-browsers
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
- legal-and-compliance
- mobile-apps-and-hidden-apis
questions_answered: 17
---

# AMA #2: Clean Web Data for AI with Massii, Creator of WebClaw

**Guests:** Massii (Creator, WebClaw)  
**Date:** 2026-07-14 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/)  
**Topics:** [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Legal & compliance](../topics/legal-and-compliance.md), [Mobile apps & hidden APIs](../topics/mobile-apps-and-hidden-apis.md)

> This file is the cleaned source transcript. The AMA Insights analysis on [scrapeops.io/blog](https://scrapeops.io/blog/) is coming soon.

**Credit:** answers by Massii (WebClaw), from **Web Scraping Insider AMA #2** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [So you know many websites doesn't block scraping attempt right away but starts serving subtlyy wrong data instead of, i have… But how do you catch it?](#q-oxffqbz)
2. [Webclaw is a very interesting project, so I would love to give you some space to pitch it. What exactly is Webclaw?](#q-oxfqdm1)
3. [How do you audit what you're actually buying?](#q-oxfnoho)
4. [One thing I'm still not sure about though: When you're evaluating a new website, how long do you spend looking for hidden APIs or JSON…](#q-oxexu5e)
5. [Webclaw has experienced massive star growth on Github, did you have a particular strategy to grow it?](#q-oxfcn02)
6. [We should do this often, Will add questions in a minute.](#q-oxfeff6)
7. [What do you think the future of web scraping will look like in 2-3 years down the line?](#q-oxfm503)
8. [What are your plans for the future of the project?](#q-oxfpo3t)
9. [Why did you build WebClaw when there were numerous existing projects out there like Firecrawl, Crawl4AI, etc.?](#q-oxf8qga)
10. [Thankyou both for hosting this. Who is WebClaw built for?](#q-oxfayt9)
11. [I'd be very interested to know what are your future plans for the project and do you have any other projects in the works for the web…](#q-oxfo6gm)
12. [Why Rust specifically for WebClaw over something like Go or Python with C bindings?](#q-oxfqsd4)
13. [Is there any widely accepted belief in the scraping / agent industry that you believe is wrong?](#q-oxfqsor)
14. [Since you're not using a headless browser, how do you handle sites that check for canvas/WebGL fingerprints or run JS-based bot challenges…](#q-oxfqv9k)
15. [Would you consider this to be an alternative to Exa, Tavily, Linkup, you, firecrawl or even brave web search APIs?](#q-oxfqxp7)
16. [(Question removed) The biggest shift is the transition from manual to rule-based autonomous, AI-driven data agents.](#q-oxfrku8)
17. [What's the most expensive mistake you've seen in a scraping bill?](#q-oxft5h6)

---

<a id="q-oxffqbz"></a>
## So you know many websites doesn't block scraping attempt right away but starts serving subtlyy wrong data instead of, i have… But how do you catch it?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

So you know many websites doesn't block scraping attempt right away but starts serving subtlyy wrong data instead of, i have few methods.. but how do you catch it?

Like for validation beyond "did we get a 200."

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfoue0/)

Hi, this is a good question, because tools usually don’t check the response content, so they serve to you a successful response just because they see a 200 status code but the website serves to you a challenge to solve. I handled this checking each response content, mapping all the biggest provider challenges response.

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfvgmw/)

u/0xMassii nails it. Start logging + diffing full response bodies and build your own catalog of challenge signatures per provider.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfxj7d/)

Yeah, also because we can find online the 80% of the most common challenges responses

---

<a id="q-oxfqdm1"></a>
## Webclaw is a very interesting project, so I would love to give you some space to pitch it. What exactly is Webclaw?

*Topics: AI agents, LLMs & AI-powered scraping*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqdm1/)

Webclaw is a very interesting project, so I would love to give you some space to pitch it.

What exactly is Webclaw?
Why should a developer creating scrapers consider giving it a try?
Who is the ideal user / use case for it?
Why should I use it over the alternatives? Vibe coding a scraper or using a another AI based solution (Firecrawl, etc.)

Anything else you think is relevant.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfrl12/)

Webclaw is the web scraper API for AI agents
Imo the web scraping field could be interesting for any developer, because help us to understand really how web works and how interact with it, in addition will challenge us with a lot of difficulties that helps the growth of a dev
The ideal user for me is someone who simply needs a reliable and faster tool that can help him to get a lot of data without thinking about possible challenges etc
Tools like Firecrawl atm have way more integration than us, so you should use them if you care about it. But if you want something faster, that is rapidly growing you should definitely use webclaw.

---

<a id="q-oxfnoho"></a>
## How do you audit what you're actually buying?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

A lot of "residential" proxy pools are just recycled datacenter IPs or IPs from SDK-bundled apps. How do you audit what you're actually buying?

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfpdjq/)

this is very difficult and the latest challenge for proxy users. There are tools out there to verify the locations, etc. of the residential IPs but right now I haven't seen any way to verify that the owner of the IP address has actually opted in for it to be used.

right now, the best option is to get your residential proxies from providers who clearly say how + where their IPs come from. But we are still very much in the "trust me bro" stage of IP consent verification

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfpmdo/)

Hi, good question. At the moment, I have trusted providers that I’ve been using since I started. This it’s up to you, but you should always check what you are buying, running benchmarks on proxies

**Asker:**

That's a Fair point. Benchmarks help with performance, but consent transparency is the harder part.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfxk8r/)

Yeah, you need to trust your provider ahahah

---

<a id="q-oxexu5e"></a>
## One thing I'm still not sure about though: When you're evaluating a new website, how long do you spend looking for hidden APIs or JSON…

*Topics: Mobile apps & hidden APIs, Stealth & headless browsers*

**Asker:**

Thanks for doing another AMA, Ian.

I asked you in the last AMA about how to tell whether a website actually requires a browser to scrape, and your answer about checking what data is available without JS rendering and using proxy/API pricing as a signal was really helpful.

One thing I'm still not sure about though:

**When you're evaluating a new website, how long do you spend looking for hidden APIs or JSON endpoints before deciding to just use a browser?**

As a beginner I feel like I sometimes spend hours digging through network requests because I dont want to "give up" and use Playwright, but then I'm never sure if that's actually the right trade-off.

Do you have a rule of thumb for when to stop investigating and move on to a browser-based approach?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfo19s/)

This one is my first approach usually imo it’s always better looking for a hidden api or JSON endpoint that can return better data to you instead of getting plain html from the website. If you are a beginner I suggest you to continue in this way, the time will make you better

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfwk2n/)

So, it starts with "can I get a clean JSON/API view of this?" and only reaches for full browser automation when you've clearly hit a wall (auth, heavy JS, anti-bot, etc.).

Thanks Massii

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfxdci/)

Yeah, we could also go deep on this and explain how to use tool like burp or charles

---

<a id="q-oxfcn02"></a>
## Webclaw has experienced massive star growth on Github, did you have a particular strategy to grow it?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

u/0xMassii webclaw has experienced massive star growth on Github, did you have a particular strategy to grow it? Any advice to others looking to launch open source projects?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfnk1o/)

Hi, I followed a simple plan, to start I posted the repo in the communities like this that I know are interested in the topic. Then I continued to make X post regarding updates and I opened PR in awesome lists and similar to create backlinks. Luckily for me the repo was also reposted on X from big pages that helped me a lot to grow

**Asker:**

thanks for breaking it down so simply.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxg0gsw/)

now, my next step is to continue also to publish the OSS way more to become a standard scraping tool in the industry

---

<a id="q-oxfeff6"></a>
## We should do this often, Will add questions in a minute.

**Asker:**

We should do this often, Will add questions in a minute.

**Asker:**

Other than your own products, which open-source repo you use often which interacts with AI, and Webscraping?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfonq6/)

I don’t use so many repo oss that interact with AI related to webscraping, just a few oss tls

**Asker:**

What is the biggest technical / UX challenges that still need to be resolved with WebClaw or any of your other launches?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfokrk/)

Hi, for me atm the biggest challenge is the adoption actually, I would like to onboard more users and power users because from my pov the tool is pretty valid and I need to increase the adoption.

---

<a id="q-oxfm503"></a>
## What do you think the future of web scraping will look like in 2-3 years down the line?

*Topics: AI agents, LLMs & AI-powered scraping, Stealth & headless browsers, Scaling & infrastructure*

**Asker:**

What do you think the future of web scraping will look like in 2-3 years down the line? Will everything revolve around browser automation, AI extraction, etc.?  Then 10 years out.. does scraping still exist as a discipline, or does it get absorbed into agent infrastructure and data licensing deals?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfp3lb/)

Hi, this is a really interesting question. Imo in 2-3 years we will see only AI agents to scrape the web, for this reason the websites should be adapted to help crawlers to get data in a faster and more reliable way. Imo the webscraping will be a thing also in 10 years, because the data business is so big that can’t simple die and a lot of website will always try to block crawler and scraper like us will always try to get in :)

---

<a id="q-oxfpo3t"></a>
## What are your plans for the future of the project?

**Asker:**

What are your plans for the future of the project?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqu3n/)

Hi, I would like to make webclaw a standard for the scraping industry in the AI space

---

<a id="q-oxf8qga"></a>
## Why did you build WebClaw when there were numerous existing projects out there like Firecrawl, Crawl4AI, etc.?

*Topics: Legal & compliance, Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

u/0xMassii Why did you build WebClaw when there were numerous existing projects out there like Firecrawl, Crawl4AI, etc.? what makes it different?

u/ian_k93 and u/0xMassii, both..

**What’s the hardest website type to scrape reliably today?**

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfoyh1/)

re your question: **What’s the hardest website type to scrape reliably today?**

websites where it is easy for them to move their content behind logins like social media sites, etc. When a website starts doing this it severly complicates scraping compared to public pages. Even if the website still shows the page to the public without a login, at the first sign of a issue the website just sends the scraper to the login screen effectively blocking the scraper.

It is possible to scrape behind logins, but very hard to do it reliably at scale because you need to manage lots of user accounts on top of the usual IP and fingerprints. Plus, the legal risks are much higher when you scrape behind logins as you have explicitedly agreed to the T&Cs when you created the account. Most successful scraping lawsuits involve people scraping behind logins.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfpf97/)

I always suggest to scrape behind a login using own credentials or cookie session, I can’t explicitly say to violate TOS of a website and we should always respect that, but if you really want the data on that website that is behind a login wall, you need to have access to that content with your own acc

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfo7tg/)

The answer is pretty simple, I came from a field where speed matters, so I cannot rely on tools that use browser emulation to get data, on websites where a plain HTTP request works better.

Atm the hardest challenge that I face was to bypass Akamai on POST requests.

---

<a id="q-oxfayt9"></a>
## Thankyou both for hosting this. Who is WebClaw built for?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

Great.. Thankyou both for hosting this. My question is, Who is WebClaw built for? Who should consider using it and why?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfoh3m/)

Hi, Webclaw is built for all the people who want to skip the hard part of building a scraping tool and want to dive in to work as soon as they can. People who are building using RAG, people who want to add in their pipeline a way to scrape information from websites, people who want to monitoring competitors etc

---

<a id="q-oxfo6gm"></a>
## I'd be very interested to know what are your future plans for the project and do you have any other projects in the works for the web…

*Topics: AI agents, LLMs & AI-powered scraping*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfo6gm/)

u/0xMassii congrats on the success of Webclaw. I'd be very interested to know what are your future plans for the project and do you have any other projects in the works for the web scraping community?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqkp9/)

Thanks, at the moment I’m focusing on the distribution because I believe the product is pretty stable and good. I always look for improvement and consistency every day working on it.
I also would like to contribute more on the webscraping community helping beginners to find their path in this awesome world

---

<a id="q-oxfqsd4"></a>
## Why Rust specifically for WebClaw over something like Go or Python with C bindings?

*Topics: AI agents, LLMs & AI-powered scraping*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqsd4/)

Questions from r/ProxyEngineering

<https://www.reddit.com/r/ProxyEngineering/comments/1uva93b/comment/ox9stf8/>

* Why Rust specifically for WebClaw over something like Go or Python with C bindings? Was it a performance call, a memory safety call, or just personal preference?
* How does WebClaw handle sites that fingerprint at the TLS/JA3 level, or is that left entirely to whatever proxy layer someone plugs in front of it?
* When you say "clean, structured data for AI applications," what's actually happening on the backend? Is there a schema inference step or is structure something the user has to define upfront?
* For agents that need to hit the same site repeatedly across a session, does WebClaw do any caching so you're not re-scraping the same page every time the agent "thinks" it needs fresh info?
* How do you deal with hallucinated or malformed URLs coming from an LLM agent that's deciding where to scrape next? Any failsaifes there or is that on the dev to handle?
* What makes WebClaw stand out from the competitors in the market? What does WebClaw do better than others and why should I or someone else choose this solution over others?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfsk6y/)

I chose RUST because my benchmark was the best score, the second option was GO, also because Golang has a major developed ecosystem for web scraping.

We are using a TLS made buy a very skilled guy, the repo is fully OSS https://github.com/0x676e67/wreq.
I think in the future webclaw will have its own proprietary TLS. Atm as solo dev is kinda hard for me to focus on both

For clean data I mean, webclaw strips all the noise stuff from a website by default, or the user can also setup custom options to remove from the results data that he doesn’t want

Yeah we do caching by default, but you can force a no cache response just putting in the options of the request

All the urls that the agent get automatically are from the response itself, they cannot hallucinate

Webclaw is different because is faster and doesn’t rely on browser emulation

---

<a id="q-oxfqsor"></a>
## Is there any widely accepted belief in the scraping / agent industry that you believe is wrong?

*Topics: Monitoring, maintenance & data quality, AI agents, LLMs & AI-powered scraping*

**Asker:**

Is there any widely accepted belief in the scraping / agent industry that you believe is wrong?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfsob5/)

I really don’t know, because I always talk with devs who are pretty aligned with my thoughts on this point

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxg1lxi/)

Once you're past a few hobby crawlers, the hard parts are monitoring, alerting, silent failures, and schema drift.

Too many stacks have zero observability and then blame proxies when the DOM changed three weeks ago.

---

<a id="q-oxfqv9k"></a>
## Since you're not using a headless browser, how do you handle sites that check for canvas/WebGL fingerprints or run JS-based bot challenges…

*Topics: AI agents, LLMs & AI-powered scraping, Monitoring, maintenance & data quality*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqv9k/)

From r/ProxyEnginnering
<https://www.reddit.com/r/ProxyEngineering/comments/1uva93b/comment/oxfc3f4/>

1. What's the most difficult site you've had to get WebClaw working against, the one that made you rethink your whole setup, or rather architecture.
2. Since you're not using a headless browser, how do you handle sites that check for canvas/WebGL fingerprints or run JS-based bot challenges before serving content at all? Is that purely out of scope, or does WebClaw fall back to something else there?
3. For the `extract` tool that does structured JSON extraction via an LLM provider chain (Ollama → OpenAI → Anthropic), how do you handle schema validation when the LLM's output doesn't cleanly match the requested schema? Retry with a stricter prompt, or what?
4. The `diff` and `brand` extraction tools feel like they're oriented less at classic scraping and more towards competitive monitoring and design operations. Was that a deliberate expansion of the target market or did those features come out of a specific use case someone requested?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfwlht/)

The hardest challenge was on a datadome protected website for italian real estate

We actually have as a last hope a real Chrome browser rendering, but we used it in 2% of cases based on 70k requests. I’m rendering js and challenges fetching them or using QUICKJS

If the output doesn’t match the requested schema the model will fallback on the best results possible

I think the monitoring pov could be really interesting for the classic dev who does web scraping. I came from a field where the monitoring was paying really good money just to have data in the exactly moment they went live

---

<a id="q-oxfqxp7"></a>
## Would you consider this to be an alternative to Exa, Tavily, Linkup, you, firecrawl or even brave web search APIs?

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfqxp7/)

From r/ProxyEngineering

<https://www.reddit.com/r/ProxyEngineering/comments/1uva93b/comment/ox9xlop/>

Would you consider this to be an alternative to Exa, Tavily, Linkup, you, firecrawl or even brave web search APIs?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfssjf/)

We currently support a search and deep research feature that imo works better than Tavily but I didn’t advertise so much so atm is not so used. I hope to push more in the near future

---

<a id="q-oxfrku8"></a>
## (Question removed) The biggest shift is the transition from manual to rule-based autonomous, AI-driven data agents.

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Community member:**

_[Question removed from Reddit]_

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxg1dvy/)

1. The biggest shift is the transition from manual to rule-based autonomous, AI-driven data agents. Instead of writing the code when the website layout is changed, developers are now working on machine learning models to adapt the real-time changes.
2. Now companies are using LLMs to extract unstructured HTML instead of scraping data from a fixed schema.
3. Detection systems like DataDome and Kasada have moved from rule-based blocking to ML models trained on behaviors such as mouse movements, paths, timing patterns, mouse speed, and fingerprints.
4. From the rise of AI from web to API infrastructure, now you don’t need to scrape anymore; you call an endpoint, and you get clean markdown or JSON.
5. AI companies are paying for the large-scale web data to train the models. The demand is reshaping the market.
6. Websites are also increasing their anti-bot protection and fingerprinting to escape web scraping.

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfto88/)

All the scraping tools now should be made for AI agents

---

<a id="q-oxft5h6"></a>
## What's the most expensive mistake you've seen in a scraping bill?

*Topics: Scaling & infrastructure*

**Asker:**

IMHO this is the best AMA.

What's the most expensive mistake you've seen in a scraping bill?

Like where the money actually leaks?

retries, browser overhead, premium domains, bandwidth?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxftvxf/)

Imo a lot of people waste so much money on proxy providers and useless solver

**Asker:**

hmm.. but proxies providers are important in scarping.. without them, scraping isn't possible.. what would you recommend?

**Massii (WebClaw)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfviv8/)

When I said waste I mean on scammer providers, I Always suggest to try different ones until you get the right one

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxfzg4n/)

The scariest bills for me were from broken workflows: headless browser everywhere, infinite retries on a blocked domain, no per-domain budgets.

If you just cap retries, separate exploration from harvesting, and watch cost-per-success instead of raw request counts, 80% of the leak disappears.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- As someone who hasn't used scraping, how do i find use cases? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxg871r/)
- Do you treat anti-bot challenges and captchas as a separate fallback layer, or is that logic built directly into the agent/tooling? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/comment/oxr15fk/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Massii (WebClaw), Web Scraping Insider AMA #2: "Clean Web Data for AI with Massii, Creator of WebClaw" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-07-14). https://www.reddit.com/r/WebScrapingInsider/comments/1uva6fi/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
