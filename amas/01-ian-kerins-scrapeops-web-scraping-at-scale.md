---
ama: 1
title: Web Scraping at Scale with Ian Kerins of ScrapeOps
guests:
- reddit: ian_k93
  name: Ian Kerins
  company: ScrapeOps
  role: CEO & Co-Founder
date: '2026-06-09'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/
article: null
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- cloudflare
- anti-bot-systems
- fingerprinting-tls-http2
- captchas
- scaling-and-infrastructure
- monitoring-and-data-quality
- scraping-business-and-careers
questions_answered: 15
---

# AMA #1: Web Scraping at Scale with Ian Kerins of ScrapeOps

**Guests:** Ian Kerins (CEO & Co-Founder, ScrapeOps)  
**Date:** 2026-06-09 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Cloudflare](../topics/cloudflare.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [CAPTCHAs](../topics/captchas.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> This file is the cleaned source transcript. The AMA Insights analysis on [scrapeops.io/blog](https://scrapeops.io/blog/) is coming soon.

**Credit:** answers by Ian Kerins (ScrapeOps), from **Web Scraping Insider AMA #1** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What is THE metric you end up trusting most when you are trying to estimate real production cost?](#q-oql7iio)
2. [Would love a breakdown of Cloudflare bypassing too.](#q-oql9ent)
3. [The monitoring side would be interesting.](#q-oqlbzn3)
4. [(Question removed) The most money s to be selling shovels to the market...which in the case of web scraping is selling proxy services, CAPTCHA solvers, data…](#q-oqpcsqk)
5. [Do you ever do any full page loads in your scrape workflows?](#q-oqqnwxm)
6. [Maybe I'm missing something, but how do you know a site actually needs residential proxies?](#q-oqt3c28)
7. [What’s the smartest way to validate a scraping-based startup before investing heavily in infrastructure?](#q-oqt7owm)
8. [Your most successful scraping startup.](#q-oqtb0pf)
9. [What's the single biggest mistake you see people make when choosing a proxy provider, and how do you actually benchmark them without…](#q-oqtblj0)
10. [Note from Ian Kerins: Cloudflare questions are coming up here and in DMs constantly, so we will definitely cover it.](#q-oqs84b0)
11. [Any chance you'll cover open-source tools that still hold up against protected sites?](#q-oqsjh7l)
12. [Whats your go-to strategy for dealing with CAPTCHAs these days?](#q-oqt1p32)
13. [This will be a basic question for you, but how can you tell if a website actually requires a browser to scrape?](#q-oqt4vqx)
14. [How do you know that trial traffic is not getting a cleaner pool than paid traffic?](#q-oqtbwy2)
15. [Tell us about your infrastructure, how do you manage everything, when did you start, how long did it take you for the infra to hold, I…](#q-oqtcbtw)

---

<a id="q-oql7iio"></a>
## What is THE metric you end up trusting most when you are trying to estimate real production cost?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

Ian, thanks for hosting this. Just curious how you evaluate proxy vendors when pricing models are completely different. Some charge per GB, some per request, some bundle features.

What is THE metric you end up trusting most when you are trying to estimate real production cost?

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt2ho4/)

The biggest mistake people make is comparing proxy providers purely on their published pricing. In reality, pricing often varies by target domain, enabled features, and how much data you actually consume.

We start by benchmarking against the specific target website we're trying to scrape. For each provider, we test all relevant configurations and feature combinations, such as residential proxies, JS rendering, sticky sessions, and any other options that could impact performance or cost.

Raw success rates aren't enough either. We validate the responses and measure both success rate and latency. From that, we calculate what we call the average time to a successful validated response per concurrent thread, which gives a much more realistic view of production performance as it accounts for latency and concurrency limits of each provider.

Once we have performance data, we normalize the pricing. Whether a provider charges per GB, per request, or through some bundled model doesn't really matter. We convert everything into a common business metric:

"What would it cost to successfully scrape 100,000 or 1,000,000 pages from this specific website?"

That's the metric I trust most. Not cost per GB or cost per request, but cost per successful page retrieved at the target scale.

We have internal tooling that allows us to do this quickly, but we recently launched a public proxy tester that does this for you: <https://scrapeops.io/proxy-providers/tester/>

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqm7kyz/)

Good questions

One thing we'll probably spend time on is why the success rate alone can be a misleading metric. I've seen providers with higher sticker prices end up cheaper because fewer retries, less engineering time, and better consistency.

The benchmark design matters almost as much as the provider.

**Community member:**

Do you track cost per successful request as the primary KPI or do you include downstream costs too?

Things like retries, browser time, storage, queue growth, etc.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt2pur/)

As we are focused solely on the page retrieval step (i.e. proxies) etc. we focus on the cost per successful response which incorporates the false positive rates of the proxy providers, browser costs, etc. But doesn't look at storage and data processing.

---

<a id="q-oql9ent"></a>
## Would love a breakdown of Cloudflare bypassing too.

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Cloudflare, Choosing & benchmarking proxy providers*

**Asker:**

Would love a breakdown of Cloudflare bypassing too.

Every tutorial seems to say something different and half of them stop working by the time i try them.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt3hld/)

Good question...I ended up testing the main approaches myself and the results were pretty different from what most tutorials claim. Full results here: <https://scrapeops.io/web-scraping-playbook/how-to-bypass-cloudflare/>

Longer answer, is that the best cloudflare bypass depends heavily on your use case as websites can use different cloudflare settings and implement it in combination with other anti-bot measures that change the bypass performance.

TLDR: The best one stop solution for bypassing Cloudflare is usine a Smart Proxy API which takes care of the bypassing for you. However, the performance and cost of each provider will change per domain so you still need to find the one that gives the best price-to-performance.

🥇 Smart Proxy APIs
 → 100% domain coverage (20/20)
 → ~97% avg success rate

🥈 TLS Impersonation (curl_cffi)
 → 80% domain coverage (16/20)
 → Works well when fingerprinting is the main check

🥉 Browser APIs
 → ~60% domain coverage (combined providers)
 → ~32–54% avg success depending on provider

Everything else
⚠️ Cloudflare solvers → ~55% coverage
 ⚠️ Fortified headless browsers → ~35% coverage
 💀 Cached pages → ~10% coverage
 💀 Origin IP bypass → 0% coverage

**Asker:**

As someone building portfolio scrapers, would using Smart Proxy APIs be seen as overkill or a positive? is it enough to show I can benchmark providers like you did here?

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt8nu7/)

Personally, (some might say I'm biased) but I would go with a Smart Proxy API first so that I can quickly validate the economic viability of the scrapers & by extension the project I am building. Then once I know it works and people will pay for it, then I would look at reducing the costs by maybe finding cheaper alternatives.

There is no point wasting time trying to manually bypassing a anti-bot, only for the project to fail because scraping the data isn't profitable.

---

<a id="q-oqlbzn3"></a>
## The monitoring side would be interesting.

*Topics: Monitoring, maintenance & data quality*

**Asker:**

The monitoring side would be interesting. A scraper failing is obvious. A scraper quietly returning bad data for 3 weeks is the nightmareee scenario.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt427a/)

This is the hardest problem in web scraping to solve as it is very easy to miss a scraper returning incorrect data.

We sometimes see this with websites returning different data for pricing, etc. based on the location of the IP being used, and it is often days or weeks before the end user notices the issue.

I haven't seen an easy solution to this yet, as it requires a system that knows what the data should be like then compares the extracted data to it to identify any anomalies. The best solutions to this have been to create moving averages or historical data comparisons of previous data and flag any data that doesn't match this trend for manual review.

---

<a id="q-oqpcsqk"></a>
## (Question removed) The most money s to be selling shovels to the market...which in the case of web scraping is selling proxy services, CAPTCHA solvers, data…

*Topics: CAPTCHAs, Scraping businesses, careers & the market*

**Community member:**

_[Question removed from Reddit]_

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt55hm/)

The most money s to be selling shovels to the market...which in the case of web scraping is selling proxy services, CAPTCHA solvers, data extraction APIs. Newest trend is managed browser APIs.

Either above, or it comes down to what you do with the data. Companies like SEMRush, Ahrefs, JungleScout, etc. are all massive and their business is built on scraped data.

So I would either focus on selling the shovels for other web scrapers, or build a SAAS product on top of scraped data.

---

<a id="q-oqqnwxm"></a>
## Do you ever do any full page loads in your scrape workflows?

*Topics: Monitoring, maintenance & data quality*

**Asker:**

Hey Ian! Might have missed the boat here..

Do you ever do any full page loads in your scrape workflows? Or have any connections with people who do?

I accidentally (did this as a workaround for a streaming product) built a middleware that can drastically reduce bandwidth consumption for full page loads via proxy services and want to find someone to validate the idea with, see if it has any legs.

eBay for example, I've been able to conservatively get a 65% reduction in full page bandwidth consumption, but can get it up to 75ish with some more aggressive rules and up to 90% reduction on some sites.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt4ltr/)

Is the middleware library specific or can it be used with any headless browser, etc? What is the middleware blocking?

Most people scraping at scale plus using pay per GB proxies would do something like this already. Especially if using a browser to scrape the page. Can do simple things like don't load CSS, images, etc. but when targeting specific domains can exclude specific network requests.

---

<a id="q-oqt3c28"></a>
## Maybe I'm missing something, but how do you know a site actually needs residential proxies?

*Topics: Residential, ISP & mobile proxies, Choosing & benchmarking proxy providers, Scaling & infrastructure*

**Asker:**

Maybe I'm missing something, but how do you know a site actually needs residential proxies? Many, many many users default to - just buy residentials; whenever requests start failing.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt67oo/)

The only sure-fire way is to test it with different proxy options and see how they perform.

But a quick test to see if it is possible to scrape a website at scale with residential proxies is to see if the Proxy APIs are getting good performance without residential proxies enabled.

If you are able to scrape a website with a Proxy API like ScraperAPI, Scrapingbee, Zyte, etc. at the 1 API credit level (or Tier 1 / 2 with Zyte) then you know that if done right you can scrape that website at scale without residentials. Because Proxy APIs never have residentials enabled on their lowest tiers. They are using datacenter proxies.

You can quickly see this by using the <https://scrapeops.io/proxy-providers/tester/>

---

<a id="q-oqt7owm"></a>
## What’s the smartest way to validate a scraping-based startup before investing heavily in infrastructure?

*Topics: Scaling & infrastructure, Monitoring, maintenance & data quality, Choosing & benchmarking proxy providers*

**Asker:**

**What’s the smartest way to validate a scraping-based startup before investing heavily in infrastructure?**

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtqa5c/)

Two parts:
1. Most important, validate that people will pay for the end service/product. The best way to know this is people are already paying for this product elsewhere. Otherwise, acquire a test case of data and see if the product is valuable enough with this data that people will pay for it.

2. Determine how much will is cost to scrape this data at the scale you need. This is easier now as Proxy API pricing is more predictable than before. Note: if you need data from behind logins then it will be difficult + very expensive to scrape this at scale.

---

<a id="q-oqtb0pf"></a>
## Your most successful scraping startup.

*Topics: Scraping businesses, careers & the market, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

From ProxyEngineering:

Your most successful scraping startup. What went down, what mistakes you did the first time and what would you suggest for the rest of us in our scraping tasks/ journeys etc

<https://www.reddit.com/r/ProxyEngineering/comments/1u0wadf/comment/oqmcngu/>

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtfqt5/)

My most successful and only scraping startup has been ScrapeOps. Previously, I spent over 3 years working with Zyte and ScraperAPI so I understood the industry, what users wanted, would pay for and where there were gaps in the market.

I had a frontrow seat to the growing complexity of finding the best proxies with the growing surge in anti-bot usage. It was from this point that we saw the gap in the market for a Proxy Aggregator that would take the hassle out of finding the best + cheapest proxy for your use case, so we built it.

Like I mentioned in this answer...
<https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt55hm/>
I would either focus on selling shovels to web scrapers or build a SAAS business using scraped data. In between (writing scrapers, etc) there is huge competition and AI is going to upend this market.

However, AI can never replace the need for scrapers to bypass anti-bots and access websites, or build businesses based on the scraped data. So I would focus on these

---

<a id="q-oqtblj0"></a>
## What's the single biggest mistake you see people make when choosing a proxy provider, and how do you actually benchmark them without…

*Topics: TLS, HTTP/2 & browser fingerprinting, Choosing & benchmarking proxy providers*

**Asker:**

From ProxyEngineering:

1. What's the single biggest mistake you see people make when choosing a proxy provider, and how do you actually benchmark them without getting manipulated by trial traffic that's treated differently than paid traffic?

2. How much has TLS/JA3 fingerprinting actually changed your infrastructure decisions, and is cycling proxies still the right instinct or are people solving the wrong problem?

https://www.reddit.com/r/ProxyEngineering/comments/1u0wadf/comment/oqlcg35/

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtmtrt/)

1. The biggest mistake we see is people, trusting the proxy providers marketing claims and not actually running comprehensive tests across multiple providers.

Around manipulation, I've answered this here: <https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtgx8k/>

2. TLS/JA3 fingerprinting is becoming much more common, but there are some good libraries out there that make it easier to implement on normal HTTP requests without having to resort to headless browsers. Proxies are becoming less of a factor in successful scraping, with TLS/JA3/browser fingerprinting and making sure all the fingerprints are consistent becoming increasingly important.

Since we are a aggregator, we don't go into the weeds much of optimizing fingerprint systems. Instead, we focus on finding the proxy providers who offer the best performance at the lowest costs (which indirectly is evaulating how good they are at developing good fingerprinting systems).

---

<a id="q-oqs84b0"></a>
## Note from Ian Kerins: Cloudflare questions are coming up here and in DMs constantly, so we will definitely cover it.

*Topics: Cloudflare, TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqs84b0/)

Cloudflare questions are coming up here and in DMs constantly, so we will definitely cover it.

The short version is that there usually isn't a universal bypass.

What works depends heavily on the target, traffic patterns, browser fingerprinting requirements, and how much operational complexity you're willing to accept. Will share real data.

**Community member:**

This is probably my biggest confusion atm; People talk about cloudflare like it's one feature you turn off instead of a bunch of different protections.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt5847/)

Answered above <https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt3hld/>

> **Referenced answer — Ian Kerins (ScrapeOps):**
>
> Good question...I ended up testing the main approaches myself and the results were pretty different from what most tutorials claim. Full results here: <https://scrapeops.io/web-scraping-playbook/how-to-bypass-cloudflare/>
>
> Longer answer, is that the best cloudflare bypass depends heavily on your use case as websites can use different cloudflare settings and implement it in combination with other anti-bot measures that change the bypass performance.
>
> TLDR: The best one stop solution for bypassing Cloudflare is usine a Smart Proxy API which takes care of the bypassing for you. However, the performance and cost of each provider will change per domain so you still need to find the one that gives the best price-to-performance.
>
> 🥇 Smart Proxy APIs
>  → 100% domain coverage (20/20)
>  → ~97% avg success rate
>
> 🥈 TLS Impersonation (curl_cffi)
>  → 80% domain coverage (16/20)
>  → Works well when fingerprinting is the main check
>
> 🥉 Browser APIs
>  → ~60% domain coverage (combined providers)
>  → ~32–54% avg success depending on provider
>
> Everything else
> ⚠️ Cloudflare solvers → ~55% coverage
>  ⚠️ Fortified headless browsers → ~35% coverage
>  💀 Cached pages → ~10% coverage
>  💀 Origin IP bypass → 0% coverage

---

<a id="q-oqsjh7l"></a>
## Any chance you'll cover open-source tools that still hold up against protected sites?

**Asker:**

Any chance you'll cover open-source tools that still hold up against protected sites?

Feels flat to me :|

every recommendation list contains projects that haven't been updated in forever or just AI slop code.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt87wn/)

I know the pain.

It's on my todo list to start testing the latest open source projects that promise to help with bypassing anti-bots, but unfortunately I haven't gotten around to it yet.

Some of the ones I'm intrigued by are:
<https://github.com/rayobyte-data/rayobrowse> - works well at low volumes, but had issues scaling it up
<https://github.com/0xMassi/webclaw>
<https://github.com/arman-bd/chromiumfish>
<https://github.com/h4ckf0r0day/obscura>
<https://github.com/CloakHQ/CloakBrowser>

---

<a id="q-oqt1p32"></a>
## Whats your go-to strategy for dealing with CAPTCHAs these days?

*Topics: CAPTCHAs*

**Asker:**

u/ian_k93 Whats your go-to strategy for dealing with CAPTCHAs these days?

There are so many options now; fingerprint management, proxy APIs, CAPTCHA-solving services, browser automation, etc.

I want to ask, how you decide which approach is worth using versus me trying my worst to overengineer the solution.

Thank you for this AMA.

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt6fn1/)

The first thing I'd figure out is *why* the CAPTCHA is showing up.

A lot of people jump straight to solving CAPTCHAs, but in many cases that's treating the symptom rather than the cause. If the CAPTCHA is only appearing occasionally, it's usually because the site thinks your traffic doesn't look like a real user.

In those situations, I'd focus on reducing the likelihood of triggering it in the first place:

* Use clean, reliable IPs.
* Make sure your browser fingerprint looks realistic.
* Follow normal user navigation patterns instead of jumping straight to target pages.
* Reuse valid cookies and session data where appropriate.
* Add sensible delays between actions instead of hammering endpoints.

For most production scraping projects, preventing the challenge is usually cheaper and more reliable than solving thousands of CAPTCHAs.

If the CAPTCHA is always present.. signup forms, login flows, contact forms, etc… then you generally need to solve it.

The common options are:

* CAPTCHA solving services like Anti-Captcha, 2Captcha, and similar providers.
* Open-source solvers, which can work for simpler CAPTCHA types but tend to struggle as complexity increases.
* Browser automation or agent-based approaches where a real browser handles the interaction.

The details also depend heavily on the CAPTCHA itself. Solving a basic image CAPTCHA is very different from dealing with reCAPTCHA, hCaptcha, Cloudflare Turnstile, or audio challenges.

In general, the rule is:

Avoid the CAPTCHA if possible. Solve it only when you have to.

---

<a id="q-oqt4vqx"></a>
## This will be a basic question for you, but how can you tell if a website actually requires a browser to scrape?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

This will be a basic question for you, but u/ian_k93 how can you tell if a website actually requires a browser to scrape?

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtncyb/)

very similar to this answer: <https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqt67oo/>

If a website requires a browser to bypass the anti-bots, the proxy providers won't be charging 1 API credit to scrape it. They will be charging 5-10 credits.

If you need a browser because the data doesn't show otherwise, then you can view the page without JS rendering and can see what data is available.

---

<a id="q-oqtbwy2"></a>
## How do you know that trial traffic is not getting a cleaner pool than paid traffic?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

From ProxyEngineering:

how do you know that trial traffic is not getting a cleaner pool than paid traffic?
I'd benchmark with the same URLs after upgrading,then compare bad rows and geo misses. Byteful or any provider would survive that second week-test too.

https://www.reddit.com/r/ProxyEngineering/comments/1u0wadf/comment/oqrl888/

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqtgx8k/)

Ultimately, there is no way to know this unless you test both. We can't see what proxy pools or settings the provider is using on free vs paid traffic, we can only see the end result.

In our case for benchmarking, we work around this issue by sending all our benchmarking traffic through our production accounts with the providers so the benchmarking is done using their paid pools.

If the provider wanted to skew the results, they would need to put all our traffic through their best pools to improve their benchmark results (which might be too costly for them) as they have no way of knowing which traffic we are using to benchmark or not.

We also use real large scale production data across billions of requests each month in our benchmarks when we have the data is available. Ensuring the benchmark results are actually valid at scale.

You can test proxy providers with our system here: <https://scrapeops.io/proxy-providers/tester/>

---

<a id="q-oqtcbtw"></a>
## Tell us about your infrastructure, how do you manage everything, when did you start, how long did it take you for the infra to hold, I…

*Topics: Scaling & infrastructure*

**Asker:**

From ProxyEngineering:

Tell us about your infrastructure, how do you manage everything, when did you start, how long did it take you for the infra to hold, I mean, the amount of time you needed to "babysit" proxies, retries, rotations, fingerprint, behavior etc

https://www.reddit.com/r/ProxyEngineering/comments/1u0wadf/comment/oqn2ckz/

**Ian Kerins (ScrapeOps)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/comment/oqteqxf/)

At the start we had a lot of stability and scaling problems, but since ScrapeOps is nearly 5 years old now our infrastructure is quite mature and stable. Haven't had any serious or medium issues in over a year.

We had a advantage, in that I had spent over 3 years working at Zyte and ScraperAPI so I could learn from their design decisions and mistakes. Which made our infrastructure rollout smoother.

Our production system is built on Golang, with heavy use of Redis and then a Postgres DB.

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Ian Kerins (ScrapeOps), Web Scraping Insider AMA #1: "Web Scraping at Scale with Ian Kerins of ScrapeOps" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-06-09). https://www.reddit.com/r/WebScrapingInsider/comments/1u0vmdf/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
