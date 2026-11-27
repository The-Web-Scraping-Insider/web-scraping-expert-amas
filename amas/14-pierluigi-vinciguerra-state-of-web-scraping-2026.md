---
ama: 14
title: The State of Web Scraping 2026 with Pierluigi Vinciguerra
guests:
- reddit: Pigik83
  name: Pierluigi Vinciguerra
  company: The Web Scraping Club / Data Boutique
  role: Founder
date: '2026-10-22'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/
article: https://scrapeops.io/blog/web-scraping-insights-from-pierluigi-of-the-web-scraping-club/
topics:
- anti-bot-systems
- stealth-and-headless-browsers
- captchas
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
- scraping-business-and-careers
questions_answered: 21
---

# AMA #14: The State of Web Scraping 2026 with Pierluigi Vinciguerra

**Guests:** Pierluigi Vinciguerra (Founder, The Web Scraping Club / Data Boutique)  
**Date:** 2026-10-22 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/)  
**Topics:** [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/web-scraping-insights-from-pierluigi-of-the-web-scraping-club/). This file is the cleaned source transcript.

**Credit:** answers by Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique), from **Web Scraping Insider AMA #14** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What does your team's AI stack look like for scraping work?](#q-19rgw64ac55yd)
2. [Now, with AI, for standard websites (not hyperprotected ones), we're talking about a couple of minutes per scraper.](#q-phnne0h)
3. [As an owner of a data marketplace covering several sources, have you developed a stack that is pretty plug and play across several…](#q-pho509o)
4. [Which field is the hardest to standardize across e-commerce sites: variants, price and currency, stock state, or matching the same product…](#q-phohhza)
5. [Are you using any form of self-healing scraper in your own businesses?](#q-19rgul1750m78)
6. [How is the market for ready-made web datasets changing?](#q-19rgyjyl2m6oy)
7. [Hope the AMA is treating you well we've had an explosion of scraping tools, browser apis, anti-bot solver apis, unlockers, more…](#q-19rh03r8sfqsh)
8. [So from what you've seen at Data Boutique, what do technically capable scrapers most often misunderstand about selling data?](#q-19rh3675zwmld)
9. [Before we get into the questions, could you introduce yourself and share a little about your background, what you're building at Data…](#q-19rh5s7nimbfk)
10. [Do you see the same transition happening in web scraping today?](#q-19rh7ciltx3kw)
11. [Pierluigi in the house.](#q-19rh8ixpag675)
12. [Hola Pierluigi, Do you see browser agents replacing conventional scraping workflows, or mainly enabling jobs that previously weren't worth…](#q-19rh8yomuk95t)
13. [If you compare web scraping today with two years ago, what has become dramatically easier, and what has actually become harder?](#q-19rh96yu9fa04)
14. [So how does a seller decide what one snapshot of a retailer is worth?](#q-phzbsgo)
15. [Just curious, if you had to recommend only three AI tools for web scraping today, which would you pick, and what would you use each one for?](#q-pi05a53)
16. [Across the teams and projects you see, where is AI delivering the biggest real improvement today?](#q-pi07yw5)
17. [Looking 2-3 years ahead, what do you think will change most about how web data is collected and delivered?](#q-pi0j2ms)
18. [Do people usually succeed at selling data on DataBoutique without historical data?](#q-19rggdjhf9aoy)
19. [Thanks for doing this AMA 🙌🏻 what do you think data and scraping API providers can be doing better going into 2027?](#q-19rh2t58flfmo)
20. [Where do you think these models can realistically work?](#q-19rh8ujtj31ic)
21. [Where does the expected number come from when a site doesn't show it clearly (category totals, the sitemap, last month's run)?](#q-19rh9l5tbobxf)

---

<a id="q-19rgw64ac55yd"></a>
## What does your team's AI stack look like for scraping work?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

Quick question about your own setup. :)

What does your team's AI stack look like for scraping work?

Are you using coding agents with browser access, MCP servers, internal tools, or something else?

Could you walk through a recent scraping task and explain where AI was involved and where an engineer still had to take over?

That last part is the one I care about most. :)

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh64zze8dph/)

I'm treating my AI stack as a newly hired dev. I've put all the best practices, standards, workflows, and tools docs in skills, and then, when something happens to the scrapers, AI should already know what to do.

If a scraper breaks, checks if it's an IP issue, a selector one or we just use better tools, in the right order.

Shameless plug here: since it's a recurring question, I'm working on a workshop to show up my setup and explain how to integrate AI in your scraping stack.

**Asker:**

You just triggered everyone's inner scraper by withholding the workshop URL? Can you share the registration link, date, pricing? anything? anything? 💫

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rhb3hy4d0tf/)

Still not decided anything, but will do it soon

---

<a id="q-phnne0h"></a>
## Now, with AI, for standard websites (not hyperprotected ones), we're talking about a couple of minutes per scraper.

**Asker:**

Perfect! Setting up my reminders so I can prepare  a whole list of questions about marketplace datasets vs rolling your own pipelines. Finally i can ask all the annoying nerd questions. Thanks as always

**Asker:**

u/Pigik83

1. When you roll your own scraper, how many hours a month does maintenance realistically cost per site, and whats your rule for deciding its cheaper to buy that data instead?
2. Whats the one cheap check you will never skip to catch a pipeline returning plausible but wrong data (null rates per field, row counts, price ranges), and would you run it on bought data too?
3. Do you keep the raw HTML for every run so you can reproduce a row later, and how do you stop the storage bill from getting out of hand? I keep buying SSDs.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7z8yf43fl/)

1) Now, with AI, for standard websites (not hyperprotected ones), we're talking about a couple of minutes per scraper. I'm making the average between the hour spent when it breaks and the number of months that the scraper doesn't break at all
2) On e-commerce data, it is quite simple: you have outliers in numbers like prices, so you can compare this extraction with its history, or similar ones, and check if prices are too low or too high. Same for the number of items. We also add a manual ground truth check of completeness for the extraction, so we know approximately how many items we're expecting from the extraction.
3) No it would be too much expensive for our use case and in e-commerce is not so critical to go back in time.

**Asker:**

Me rethinking my instinct to overbuild custom pipelines when a simpler, stable schema plus good refresh SLAs might be more valuable.

Jhow often you actually prune or kill underused datasets versus keeping them alive.. like "just in case."

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rhb4d4mzcrn/)

When people stop paying, we kill it

---

<a id="q-pho509o"></a>
## As an owner of a data marketplace covering several sources, have you developed a stack that is pretty plug and play across several…

*Topics: Scraping businesses, careers & the market, Monitoring, maintenance & data quality*

**Asker:**

1. As an owner of a data marketplace covering several sources, have you developed a stack that is pretty plug and play across several different data sources or do you still find each site needing its own custom solution?

2. For the data on the marketplace, have you seen an increase in demand with more people building apps or decrease with more people vibe-scraping?

3. Any general tips for someone trying to maintain 100+ different sources of scraped data?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh6uzf5kzfo/)

1) In our case, sellers upload their files directly via AWS S3, and buyers download from the platform or via S3.
2) We've seen a slightly growing demand for full datasets of a website (typically 500k+ records or more) that are not viable with AI tools. Our buyers don't typically have the skills or time to build scrapers by themselves, so even with AI, they would not write the code. They can use AI tools for smaller scrapes, which is where we're seeing less demand.
3) Standardize, Document, Best practices. And then create all the skills about processes and your documentation, so that an AI could help you.

---

<a id="q-phohhza"></a>
## Which field is the hardest to standardize across e-commerce sites: variants, price and currency, stock state, or matching the same product…

**Asker:**

Which field is the hardest to standardize across e-commerce sites: variants, price and currency, stock state, or matching the same product across sites? And what is the most common way data ends up labeled with the wrong country or region?

**Asker:**

Like, if I am designing my own schema from scratch, what should I avoid?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh74313ezc0/)

More than avoiding stuff, put automatic data quality controls in the pipeline

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh73egzlrhe/)

Nice one, and e-commerce data is trickier than it seems.
Matching the same product from different sites is definitely the most painful process, especially in industries where the original product code is not shown. In fashion, we needed to build our own internal tool and hire experts to do that by hand, assisted by AI. AI itself still cannot do it nowadays.

 Funny errors happen frequently: you download a price with its currency symbol $ or ¥: which is the right currency? Hong Kong Dollars, Canadian Dollars, USD, Mexican? Or Japanese yen, Korean won, or Chinese yuan?

---

<a id="q-19rgul1750m78"></a>
## Are you using any form of self-healing scraper in your own businesses?

**Asker:**

Are you using any form of self-healing scraper in your own businesses?

I've tried building a custom one and every repair made it a little more brittle, so would love to hear the actual setup: what detects a problem, what generates the fix, and how you check that the repaired scraper is returning the right data.

How much can you leave running unattended today?

Also thanks to u/Pigik83 and u/ian_k93 for doing this AMA. Always Learning.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh6othmuogw/)

Yes, I've built my AI stack that can self-heal scrapers. Well, not really self-heal; I want to be in the loop to understand what's going on, but that's my choice.
It required a couple of months of work because you need to translate all the best practices and workflows to skills, make the AI work almost deterministically on issues, build procedures, but it's worth the effort.

For the top 10% of websites with harder bot protection (Chinese e-commerces, etc.), you still need to work "manually" on them, because it's more an R&D work than a routinary fixing.

---

<a id="q-19rgyjyl2m6oy"></a>
## How is the market for ready-made web datasets changing?

*Topics: Scraping businesses, careers & the market*

**Asker:**

Hey, Data Boutique side question for Pier. **How is the market for ready-made web datasets changing?**

On one hand, AI makes it easier for companies to collect data themselves. On the other, it gives them more ways to use data and maybe more reasons to buy it. What if both are happening at once?

Which effect are you seeing more strongly? Are customers changing what they buy, or what they expect from a dataset?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh6b86cnihx/)

You know, datasets can be of different types; let's make some e-commerce examples:
- You may ask for Nike products from the Zalando website, so you get a few hundred records as a result. This is now almost solved by AI tools, so people rarely ask this on Databoutique (even if this still happens since AI Tools are not silver bullets).
- But if you want the full Zalando website, around 1M records, you need to write a fully working scraper; AI would be too expensive. So you can decide if you want to write it or buy the results directly if you don't want to spend time on this.

So I've seen a shift from more targeted requests to full-scope websites.

---

<a id="q-19rh03r8sfqsh"></a>
## Hope the AMA is treating you well we've had an explosion of scraping tools, browser apis, anti-bot solver apis, unlockers, more…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, CAPTCHAs*

**Asker:**

hey boss good morning, hope the AMA is treating you well

we've had an explosion of scraping tools, browser apis, anti-bot solver apis, unlockers, more sophisticated scraping apis, and on top of that raw proxy prices have come down a lot, so first thing, has all of that actually made scraping cheaper?

**Asker:**

and the 2nd thing, same question but the honest version. for a comparable dataset and level of reliability, is the total cost going up or down once you include engineering, maintenance and data validation?

where are you seeing the biggest changes?

my gut says proxies got cheaper and the bill just moved somewhere else lol

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh5zux9jlno/)

The engineering time, I think, is going down for most of the websites with no complex anti-bot solutions, but again, the bills for tools are going up instead.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh5y9q9qov8/)

Thanks for the question:
yes, there are a lot of scraping tools out there, but I didn't see the invoices going down. They just moved. You're using more proxies or more tools because more websites are protecting themselves. And new AI tools are enabling scraping you didn't want to do before because you didn't want to write some code for one-off or non-critical projects.

---

<a id="q-19rh3675zwmld"></a>
## So from what you've seen at Data Boutique, what do technically capable scrapers most often misunderstand about selling data?

*Topics: Scraping businesses, careers & the market, Monitoring, maintenance & data quality*

**Asker:**

HELLO Pierluigi. Hi Ian.

I think that being able to scrape a website doesn't necessarily mean you've got a dataset people will buy.

So from what you've seen at Data Boutique, what do technically capable scrapers most often misunderstand about selling data? If someone wanted to start today, how would you suggest they validate demand before investing months in collection??

Cheers. Keep these AMAs coming.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh86i5nmli8/)

You're right, just don't start if you don't have a validation from the market. At Databoutique, we have buyers who can post requests for websites they can't find on the platform, so answering these will lead to a sure sale.

---

<a id="q-19rh5s7nimbfk"></a>
## Before we get into the questions, could you introduce yourself and share a little about your background, what you're building at Data…

*Topics: Scraping businesses, careers & the market*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh5s7nimbfk/)

Welcome, Pierluigi! Really happy to have you joining us.

You're one of the most respected voices in web scraping, and through The Web Scraping Club and Data Boutique, you have a pretty unique perspective on both the technical side of the industry and the business of selling web data.

Before we get into the questions, could you introduce yourself and share a little about your background, what you're building at Data Boutique, and The Web Scraping Club?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh6j6gdyvkw/)

Jjust seen this.
Yes, I'm Pierluigi. I started working on scraping stuff at least 12 years ago when I founded my first web data company. It was a different game than today, so during these years I needed to study and adapt to the new challenges, and in this process, I've found out that there was no place where we could learn web scraping. So I started the Web Scraping Club newsletter 5 years ago, with the intention of sharing notes with other professionals. At the moment, I work at my company, Data Boutique, which is a marketplace for web data. Since a lot of us scrape what someone is already scraping somewhere else, we want to give the option to share datasets and monetize your work, and at the same time reduce the stress of scraping for other people.

---

<a id="q-19rh7ciltx3kw"></a>
## Do you see the same transition happening in web scraping today?

*Topics: Monitoring, maintenance & data quality, Scaling & infrastructure, Scraping businesses, careers & the market*

**Asker:**

Hey Pierluigi!

So build vs buy is always a big argument in web scraping. In other software markets we're seeing teams use AI to build internal tools where before they previously would have bought as SaaS tool. Do you see the same transition happening in web scraping today?

The traditional argument against building internally before was the development time, maintenance and infrastructure you'd have to manage. How much has AI changed that calculation and when would you still advise a company to buy a scraping service or dataset?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh89vkwft5s/)

No, depends on the use case. If you need a scrape of 500k+ rows from a website, using an external AI tool can be expensive, so you probably want to build in-house (or buy from Databoutique). But instead, if you need smaller extractions on a sparse website, well, a scraping API is the perfect match.

---

<a id="q-19rh8ixpag675"></a>
## Pierluigi in the house.

**Asker:**

🎉 Pierluigi in the house. 🎉

**Asker:**

What's the biggest gap between todays AI scraping tools and being able to say *"Collect this dataset, keep it updated, and tell me if anything goes wrong,"* then largely leave it alone?

Is it mostly accessing websites, understanding the data, verifying correctness, or something else?

From the QA side, verification looks like the hard part to me. A run can be green while the output is still wrong.

**What still needs the most human judgment?**

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh9yg36a3c5/)

Depends from the data type you’re collecting: understanding correctness of textual and unstructured data is hard. Numerical data is easier, by setting thresholds and controls.
The most complex challenge is understanding if the extraction is complete or not. Maybe you didn’t get any error but you scraped just 2000 items instead of 10000.
Here’s where you need to put in place manual checks on totals.

---

<a id="q-19rh8yomuk95t"></a>
## Hola Pierluigi, Do you see browser agents replacing conventional scraping workflows, or mainly enabling jobs that previously weren't worth…

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

Hola Pierluigi,

**Do you see browser agents replacing conventional scraping workflows, or mainly enabling jobs that previously weren't worth automating?**

For example, there's a big difference between collecting millions of product records repeatedly and navigating a handful of unfamiliar websites to complete a research task. Where have you seen agents genuinely earn their place in production?

TIA

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh9dn05q1yc/)

They’re different use cases: browser agent for interaction with websites, storing user’s sessions, small scraping tasks. Traditional scraping for massive data gathering, for creating larger datasets

---

<a id="q-19rh96yu9fa04"></a>
## If you compare web scraping today with two years ago, what has become dramatically easier, and what has actually become harder?

**Asker:**

As someone always learning, I honestly can't tell which parts of scraping got easier and which got harder, because every tutorial says something different.

If you compare web scraping today with two years ago, what has become dramatically easier, and what has actually become harder?

I'm interested in the whole process, from building the first scraper to keeping a large data pipeline running reliably. Sorry if that's too broad a question!

Bookmarking this thread, thanks a lot for doing the AMA.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh9hoyan9ep/)

What become harder is the antibot bypass, since they evolved from a couple of years to now.
What become easier is that there are many more tools available now and, with the help of AI, you can easily integrate them in your pipeline.

Keep in mind that reliability of data pipeline is made by data quality controls and best practices

---

<a id="q-phzbsgo"></a>
## So how does a seller decide what one snapshot of a retailer is worth?

*Topics: Scraping businesses, careers & the market*

**Asker:**

Hi Pierluigi, thanks a lot for doing this AMA, really appreciate you taking the time.

Where I'm coming from, I work in ops at a mid-size online retailer in Germany, so competitor prices, promos and stock changes are pretty much my daily job. We run our own pricing jobs on a few marketplaces and I spend lotttt of time checking whether the sheet is right, so I look at this more from the "what does the data actually cost me" side than the scraping side.

I was going through Data Boutique and what stood out is that it's raw data only, priced per download, and the seller sets the price. For a retailer snapshot I honestly have no idea what a normal number looks like.

So how does a seller decide what one snapshot of a retailer is worth? And where does a standard dataset stop being enough, say when you need a specific list of competitors on a specific refresh, so that custom scraping becomes the better answer?

One more thing. There, website owners are the seller? offering a feed so people stop scraping them? Does that actually happen? If a retailer offered me their own feed I will take it tomorrow, just wondering if anyone really does it.

Thanks again, appreciate the answers.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7bwr1ngpt/)

Thanks for the question: as you said, the price comes from the seller, but it varies (it's something not clear in the UX; we were discussing just yesterday about changes to that).
The price you see is per single snapshot, but if you want a weekly or a daily feed, the price for a snapshot is way lower, of course.

The idea behind the pricing of Databoutique is that we're scraping all the same websites, so let's say I'm a seller, and I'm already scraping Zalando for one of my customers outside Databoutique; I can also put a dataset on DBQ to add a revenue stream. The price should be lower than the cost of doing it by 0, so it's more convenient for a person who wants to scrape Zalando to buy instead of scraping it. It doesn't always happen, but you can ask for some price adjustments on the platform.

---

<a id="q-pi05a53"></a>
## Just curious, if you had to recommend only three AI tools for web scraping today, which would you pick, and what would you use each one for?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

Just curious, if you had to recommend only three AI tools for web scraping today, which would you pick, and what would you use each one for?

Could be coding tools, extraction tools, browser agents, debugging tools, whatever you've found genuinely useful. I'm particularly interested in anything that impressed you beyond the initial demo.
Pierluigi, thanks for taking the time to do this.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7g8oe809t/)

No, I cannot make names of commercial tools, but what I can recommend is:
- for broad scraping (many different websites, a few links per website), typically a news aggregator, use scraping API tools.
- for heavy scraping, use the standard stack (Scrapy, curl_cffi + a browser solution for harder websites) in case you're using Python

**Asker:**

If someone starting today as a solo, should we niche around one vertical's data, or one technical stack across many niches?? Really grateful for your answers here.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rhb6jpu85t1/)

I think focus on your stack, not a vertical

---

<a id="q-pi07yw5"></a>
## Across the teams and projects you see, where is AI delivering the biggest real improvement today?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

There's AI in almost every scraping product pitch now, but it's hard to tell how much has changed inside actual scraping operations. A demo working once tells me very little.

Across the teams and projects you see, where is AI delivering the biggest real improvement today? And where is adoption still mostly experimentation?

Specifically, what has survived production, not what looks good in a pitch.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7k9zjbv50/)

There are two main fields where AI is great:
- broad scraping (many websites, few records per each), like a news aggregator. In the old way, you needed a scraper for each source; now you can use these scraping APIs.
- maintenance or coding new scrapers: for basic to medium stuff, with the proper setup, AI reduced the hours spent on maintenance and creating new scrapers.

**Asker:**

Appreciate the thoughtful reply.
If matching is the real tarpit, it feels like most people underestimate ongoing label drift, especially across regions and currencies.
Do you see teams investing more in shared product IDs / graphs, or is everyone still reinventing their own brittle mapping layer per client?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh8incl3kv7/)

No one found a universal fix for this

---

<a id="q-pi0j2ms"></a>
## Looking 2-3 years ahead, what do you think will change most about how web data is collected and delivered?

*Topics: AI agents, LLMs & AI-powered scraping, Stealth & headless browsers, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Looking 2-3 years ahead, what do you think will change most about how web data is collected and delivered?

I'm still learning, and I keep reading about proxies, browser automation, AI agents and anti-bot systems all at once, so I will love to know which shift you think matters most atm.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7ni4ddpwi/)

Nice question, and I ask this myself very often. I don't have a strong opinion, but I think in the next three years we'll always talk about browser automation for agents rather than pure scraping, which will still be alive and in good health.

**Asker:**

Follow-up on that. If we get another AMA again in 2028 with you, what would we look back on as an obvious turning point? And what's one prediction about the future of scraping that you think the industry is getting wrong?

Also, thank you so much for doing this AMA, I really appreciate you taking the time. Honestly, it's privilege to be able to ask someone who actually works in this space directly.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh7sejwy06d/)

I think the major shift is not for scrapers but for anti-bot companies: now they have to distinguish legitimate agents from scrapers or fraudsters, and the line is very thin. So I'm expecting more advanced anti-bot solutions.

A wrong take, at the moment, is the size of the web traffic made by agents. I've seen working agents booking stuff on the web only on Twitter/X, but not production-grade deployments. We're just at the beginning of that. The rise of bot traffic on the web in the past months comes mainly from AI companies scraping the web as much as they can.

**Asker:**

Thanks for taking the time, this is super grounding.

Follow-up if you don't mind: for a total newbie marketplace seller, would you start with a tiny niche dataset and iterate with a few early buyers, or go broader and try to be "good enough" for more people from day one?

Trying to pick a first project that's ambitious but not delusional.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rhb87z9jgwz/)

Probably I would suggest finding datasets of websites related to the ones listed and not yet available

---

<a id="q-19rggdjhf9aoy"></a>
## Do people usually succeed at selling data on DataBoutique without historical data?

*Topics: Scraping businesses, careers & the market*

**Asker:**

Hey Pierluigi,

Do people usually succeed at selling data on DataBoutique without historical data? It's difficult to justify starting scraping a website before you know there's demand for the data, but there doesn't seem to be any demand for data without a long historical data. How does one even start without having to make a huge time (and often monetary) investment?

Also, is the podcast ever coming back? I always found it pretty insightful.

Thanks for doing this AMA!

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh81s9zq4pw/)

Well, you can post whatever you're already scraping for other paying customers, so you're just adding a revenue stream. Or you can create an account and wait for buyers to ask for websites. Of course, in this case, you should be able to answer quickly. Yesterday we had 5 bids for websites closed in less than one hour.

---

<a id="q-19rh2t58flfmo"></a>
## Thanks for doing this AMA 🙌🏻 what do you think data and scraping API providers can be doing better going into 2027?

**Asker:**

Hey Pierluigi, thanks for doing this AMA 🙌🏻

what do you think data and scraping API providers can be doing better going into 2027?

is there something you would like to see more of from the top brands?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh842ii4s4i/)

I'm using some scraping API providers for some projects in Databoutique, and I hope they can handle the pagination of a website better. When scraping a product catalog, most of them break when going from page 1 to page 2, because there are a lot of edge cases on these websites.

---

<a id="q-19rh8ujtj31ic"></a>
## Where do you think these models can realistically work?

**Asker:**

From r/ProxyEngineering:

[reddit.com/r/ProxyEngineering/…/…](https://www.reddit.com/r/ProxyEngineering/comments/1xat7ql/comment/19rh89tis6s4g/)

Where do you think these models can realistically work?

Do you expect them to become a meaningful part of web-data collection, or remain limited to particular types of content and buyers?

For what its worth, any practical answer over a doctrinal one.

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rh99m8m2iqr/)

Cannot see the first message, which model are you referring to?

---

<a id="q-19rh9l5tbobxf"></a>
## Where does the expected number come from when a site doesn't show it clearly (category totals, the sitemap, last month's run)?

**Asker:**

Truly enjoying the answers so far. One thing you said stuck with me: **you run a manual ground truth check of completeness, so you know roughly how many items to expect from an extraction.**

That is the part I will love to understand better. Where does the expected number come from when a site doesn't show it clearly (category totals, the sitemap, last month's run)? And how much drift from that number do you tolerate before a human looks at it?

My worry is always the report that looks completely normal and is wrong, because that is the one that reaches a leadership review before anyone catches it. Since you don't keep the raw HTML, what can you show a client when they ask why a number changed last month?

**Asker:**

Then, how you read the scraping vs anti-bot arms race right now. Scrapers have better tools, but sites have better defenses too.

**Is the hard part still figuring out how to get through, or is it more about whether you can do it reliably at a cost that makes the project worth it?** Has that balance shifted over the last couple of years?

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rha69zths2s/)

And yes, the hard part is finding the tradeoff between reliability and costs

**Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/19rha4x135bok/)

Depends from the website, not always applicable. On ecommerce is easy, you can use the totals by category or by brand. Then yes you can compare numbers to historical trend and see if you’re close enough.

In our case, they don’t ask to go back in time, we store the data and draw trends but if the data was wrong, we delete it

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Thursday, October 22, at 11:00 AM CEST][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/comment/phnm10v/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Pierluigi Vinciguerra (The Web Scraping Club / Data Boutique), Web Scraping Insider AMA #14: "The State of Web Scraping 2026 with Pierluigi Vinciguerra" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-10-22). https://www.reddit.com/r/WebScrapingInsider/comments/1x9qz6c/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
