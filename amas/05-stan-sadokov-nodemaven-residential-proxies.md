---
ama: 5
title: How to Choose a Residential Proxy Provider with Stan Sadokov of NodeMaven
guests:
- reddit: StanSadokov
  name: Stan Sadokov
  company: NodeMaven
date: '2026-08-19'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/
article: https://scrapeops.io/blog/what-proxy-providers-dont-tell-you-about-residential-proxies/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- ai-agents-and-llms
- scaling-and-infrastructure
- legal-and-compliance
- scraping-business-and-careers
questions_answered: 27
---

# AMA #5: How to Choose a Residential Proxy Provider with Stan Sadokov of NodeMaven

**Guests:** Stan Sadokov (NodeMaven)  
**Date:** 2026-08-19 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Legal & compliance](../topics/legal-and-compliance.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/what-proxy-providers-dont-tell-you-about-residential-proxies/). This file is the cleaned source transcript.

**Credit:** answers by Stan Sadokov (NodeMaven), from **Web Scraping Insider AMA #5** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What did you learn from building Multilogin/working around browser fingerprinting that convinced you the proxy layer itself needed to be…](#q-p3pi7zq)
2. [If a customer needs to scrape a particular country at high concurrency, what information should they ask a proxy provider for to determine…](#q-p4ddm66)
3. [With sites increasingly looking at IP reputation, browser fingerprints, TLS fingerprints and user behavior together, how important do you…](#q-p3vznq6)
4. [What's the one metric or claim proxy companies love putting on their homepage that, in your opinion, customers give way too much importance…](#q-p4fyymi)
5. [Where do you think NodeMaven genuinely beats larger providers, and where do the larger providers still have an advantage?](#q-p4muujr)
6. [To kick things off, I’d like to give you some space to introduce yourself and NodeMaven in your own words: What led you to start NodeMaven…](#q-p4s6z07)
7. [So when you guys talk about filtering for "IP quality", what are you actually looking at before deciding an IP is good enough to put in the…](#q-p4ehlef)
8. [LG Smart TVs), I'm curious to know where does NodeMaven get their pools?](#q-p4s60el)
9. [If this continues, bots will generate more web traffic than humans, are we approaching a point where the internets infrastructure is being…](#q-p4s8su5)
10. [I'd focus less on pool size and more on the success rate against your actual target sites.](#q-p3t8lv5)
11. [BowserUse AMA was the best..](#q-p4g2nvo)
12. [What documentation should a company keep for scraping projects: source, purpose, approval, retention, vendor, proxy setup, and risk review?](#q-p4km2s2)
13. [What changes in the proxy infrastructure when the "user" is an AI agent running thousands of browser sessions?](#q-p4roqid)
14. [So if you had to bet on one thing that will fundamentally change web scraping infrastructure over the next five years, what would you bet…](#q-p4rrte1)
15. [When you say an IP is "clean," what does clean actually mean?](#q-p4rur0n)
16. [(Question removed) The nocode point applies here too, because when a provider gets worse you rarely see "proxy failure" in your logs, you see weird downstream…](#q-p4ruvj8)
17. [When proxy companies say they have their "own network," what does that actually mean technically?](#q-p4s392g)
18. [How much of the proxy industry operates on negotiated pricing rather than published pricing?](#q-p4s469m)
19. [Is there a point where rotating too aggressively actually hurts success rates because the target expects the same IP/session combination to…](#q-p4s5c2g)
20. [Helo Ian and Stan, From NodeMaven's data, which types of websites are currently the hardest to scrape reliably with residential proxies?](#q-p4s5rcu)
21. [The residential proxy market has changed a lot.](#q-p4s6mnp)
22. [(Question removed) Log why a request failed, not just that it failed, and break it down per target and per country.](#q-p4s7d94)
23. [Do you think the future of scraping will be hybrid, where AI is used to figure out how to scrape a site, but a cheaper traditional scraper…](#q-p4s9i2f)
24. [Why do success rates swing so much depending on the target site?](#q-p4sa0wn)
25. [What are your thoughts on the ethics of proxy sourcing and their increasing use for fraud?](#q-p4sa2oh)
26. [(Question removed) The best one is that we thought our ip quality filtering was an innovation.](#q-p4sad4g)
27. [What are your top favs Open-Source repos, general tools, chrome plugins that you use regularly?](#q-p4seahd)

---

<a id="q-p3pi7zq"></a>
## What did you learn from building Multilogin/working around browser fingerprinting that convinced you the proxy layer itself needed to be…

*Topics: Stealth & headless browsers, Choosing & benchmarking proxy providers, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hello Stan, Thanks for AMA. i was just checking your linkedin profile. You went from the world of anti-detect browsers and multi-accounting into proxy infrastructure.. What did you learn from building Multilogin/working around browser fingerprinting that convinced you the proxy layer itself needed to be rebuilt?

**Asker:**

Do you guys maintain a historical reputation score for each IP, or is your filtering primarily based on its current state??

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m3dqa/)

Thanks for the question, boss.

The IP layer itself is what most websites with anti-bot look at first when analyzing visitors. The browser comes after that, and if you have a bad IP, your whole anti-fingerprinting arsenal falls apart. Since we want to empower scraping and internet marketing, we can't focus only on browsers. During my time at Multilogin we recommended a few proxy providers, but none of the available solutions on the market did what our users asked for. Every time there were issues with anti-bot, we ended up analyzing the proxy provider being used. So we saw an open problem, IP quality isn't actually checked by proxy companies, and we went ahead and built our own proxy service, with blackjack and, you know what [(c) Bender].

For IP quality at NodeMaven, we combine multiple reputation databases with our own honeypot network, so no single provider's bias or false positives skew the result. Every signal feeds an internal scoring system where each source carries a dynamic weight, adjusted regularly based on real performance. And because the database updates in real time rather than monthly or yearly, every connection to a NodeMaven proxy gets a live quality check against current data. So bad IPs get filtered continuously, not periodically.

**Asker:**

thanks this connects the dots for me b/w "perfect" fingerprints and random failures in our browser tests. As a QA i want to say, the real-time scoring is interesting.. do you expose any of that per-request, e.g. a quality score header we could log and correlate with scraper/test failures over time?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s25uk/)

we do not expose any quality score headers, but that is a very interesting idea! we might be able to add this quickly

**Community member:**

There is another layer between looking up a bad IP at the connection level and browser runtime fingerprinting. Technically it is before the IP lookup:)

You can block a known TLS signature or imperfect headers at the connection level, before browser even gets any JS back. And you get to do that without performing expensive IP reputation database lookups. Because these signatures are very easy to calculate and known in advance, like how part of the sig will look for curl, postman, all kinds of python libraries. You don't need to care about IP reputation, because you know the requests didn't come from a browser anyways and you can block it immediately for lowest latency and maximum compute savings.

And the best part, this is entirely in the domain of the on who is using the proxy. Proxy provider got nothing to do with this setup, and yet often gets the blame for "bad IPs".

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4skyeb/)

why not simply render a browser in this case?

**Community member:**

Hi i have been using your service for about 6 months now and i really enjoy your service but you please give me a massive discount on my next purchase as my bandwidth is almost finished

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s28pl/)

thank you for the kind words! I build Nodemaven with all my heart. please reach out to our support to discuss potential options :)

---

<a id="q-p4ddm66"></a>
## If a customer needs to scrape a particular country at high concurrency, what information should they ask a proxy provider for to determine…

*Topics: Choosing & benchmarking proxy providers, Residential, ISP & mobile proxies*

**Asker:**

If a customer needs to scrape a particular country at high concurrency, what information should they ask a proxy provider for to determine whether the pool is actually large enough for their workload?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m44be/)

Honestly, asking is not going to get you far. Providers will tell you whatever gets you to start a trial. Plenty of them lie about IP quality, about latency, about pool size.

So don't ask. Make a test. DYOR as they say. Take trials from three or four providers and benchmark them yourself.

First thing to check is IP density in the country you actually need, not globally. You want at least 50 to 100 thousand unique IPs in that specific country. Second, pull a few thousand IPs out of their network and push them through the available reputation databases. That gives you a real glimpse of what you are buying.

Watch out for unlimited providers that don't charge per traffic. Quality there is often bad, because the sourcing is cheap and somebody has to pay for it somewhere.

And then go with providers that have been around long enough to be stable. A big pool that falls apart in month two is not a big pool.

**Asker:**

In practice, have you seen any correlation between a provider being willing to expose these kinds of
density/reputation tests and their long-term stability?

Or do even the good ones still mostly hide behind pool-size marketing until you push them?

Either way, Liked the "don't ask, test" mindset.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s2hrd/)

yes, there is a correlation, and the tell is not whether they publish the numbers but how they react when you ask. providers who know their own supply will hand you a trial and let you run the density and reputation checks yourself, because they have already run them. the ones who deflect to pool size and case studies usually do not know what is in their pool either, because they are reselling upstream supply they never audited, and that is the same group that tends to get into trouble later.

almost nobody leads with it though, us included, because the market rewards the big number on the homepage.

**Asker:**

That last part is pretty telling. If buyers keep comparing the headline IP count, I guess it's hard for providers to lead with the less flashy stuff even if that's what actually matters.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4sbj67/)

from marketing perspective you have use as much flashy stuff as possible, unfortunately. we plan to redo the messaging on our website regarding IP count, instead we just want to show a live map of IP density

---

<a id="q-p3vznq6"></a>
## With sites increasingly looking at IP reputation, browser fingerprints, TLS fingerprints and user behavior together, how important do you…

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots, Residential, ISP & mobile proxies*

**Asker:**

I work on support ops, so I am always looking at ways to automate the repetitive stuff without creating more work for the team. One thing i noticed is that some browser-based automations work perfectly for a while, then suddenly start failing even though nothing obvious changed in the workflow.

It got me wondering how much of that is actually happening below the browser level.

With sites increasingly looking at IP reputation, browser fingerprints, TLS fingerprints and user behavior together, **how important do you think proxies will remain as anti-bot systems get more sophisticated? Is there a point where having a good proxy just isnt enough anymore?**

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m50p3/)

Anti-bot is getting harder everywhere at once. Look at Google right now. Almost nobody is scraping it above 50 percent success. The reason is that Google got very good at spotting residential IPs. That used to be the whole point of residential, real users sit behind those addresses so blocking them costs you real traffic. Google decided it can afford that cost. Mobile still holds up better, because one mobile IP can be shared by a lot of users at the same time, so blocking it hits too many innocent people.

So to your actual question, a good proxy was never enough on its own. It just used to be the piece that mattered most. Now IP reputation, browser fingerprint, TLS fingerprint and behavior all get scored together, and you need every one of them to line up. Fix the proxy and leave a bad TLS signature, you still get blocked. Fix everything except the IP, you still get blocked.

That's why the market is so fragmented. Most scraping APIs are just scraping under a nicer name, and they're unstable for exactly this reason. The only ones that deliver reliably are the ones that picked a specific target and solved that one puzzle properly.

And it's only going one direction. Everybody wants data, everybody wants it cheaper, and websites want to give away less of it, because data is the thing worth owning now.

**Asker:**

Ahh.. For a team that doesn’t have in-house scraping experts? whats the most pragmatic move: lean on a target-specific API where it exists, or invest early in observability around success/fail reasons so we can swap proxy / browser pieces without guesswork?

Feels like the email deliverability stack all over again..

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s30ew/)

the deliverability comparison is true, but the "no in-house experts" part matters less than it used to. the open source anti-bot stack is genuinely good now, camoufox and the patched chromium drivers handle most of the fingerprint work for you, and claude code is very strong at writing and fixing scrapers, i use it daily myself.

so a support ops team can realistically build and maintain something decent without hiring a scraping engineer. what i would still do first is the observability, log why a request failed and not just that it failed, captcha versus block page versus empty result versus wrong region, plus which ip and session type, because that survives every swap you make later. then buy a target-specific api only for the genuinely hard targets like google, and DYI the easy 80 percent.

---

<a id="q-p4fyymi"></a>
## What's the one metric or claim proxy companies love putting on their homepage that, in your opinion, customers give way too much importance…

**Asker:**

This might be a slightly annoying question for someone selling proxies, but I've learned to be pretty suspicious of the headline numbers vendors put on their websites.

In RevOps, you see it all the time. "100M contacts", "95% accurate enrichment", whatever.. Sounds great until you actually put the data into your CRM and sales starts asking why half the accounts are wrong or outdated.

Curious if the proxy industry has its own version of that.

**What's the one metric or claim proxy companies love putting on their homepage that, in your opinion, customers give way too much importance to?**

And what would you look at instead if you were the buyer?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m5kl6/)

Not annoying at all, it's exactly the same game in our industry, and the number everyone puts on the homepage is pool size, so you get "150M IPs" everywhere you look and nobody can verify any of it. It's your 100M contacts, basically. The number nobody asks about is how many of those IPs are actually in the country you need and still clean, which is the only thing that decides whether your job runs or dies at 3am.

So if I were buying I would not ask, because every provider will tell you whatever gets you into a trial, and I would just take trials from three or four of them and check it myself. I would look at unique IPs in my target country and not the global number, and I would want to see at least 50 to 100 thousand there, and then I would pull a few thousand IPs out of their network and push them through the reputation databases to see what I am actually paying for. That's your version of loading the data into the CRM before sales gets to it.

And I would be careful with the unlimited plans that don't charge per traffic, because somebody is always paying for those IPs, and if it isn't you then it's coming out of the quality.

---

<a id="q-p4muujr"></a>
## Where do you think NodeMaven genuinely beats larger providers, and where do the larger providers still have an advantage?

*Topics: Scaling & infrastructure*

**Asker:**

Thanks Ian and Stan for hosting this.

**Where do you think NodeMaven genuinely beats larger providers, and where do the larger providers still have an advantage?**

TIA

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4myssp/)

Where we beat them is IP quality per gigabyte, because our filtering runs live at connection time rather than on a monthly refresh, so you burn less traffic on dead IPs and you get a human who actually debugs with you instead of a ticket queue. Specifically for scraping of hard targets we also help big scrapers cut costs on EC20 and browser initialization costs since the IP come pre-filtered. Where the big players still win is raw scale and coverage, since they have more IPs in more places and they are further along on the enterprise side of things. If you need every long tail country at huge concurrency they are the safer call, and if you care about how clean the IPs are and want someone to answer you, that would be where we shine.

---

<a id="q-p4s6z07"></a>
## To kick things off, I’d like to give you some space to introduce yourself and NodeMaven in your own words: What led you to start NodeMaven…

*Topics: Residential, ISP & mobile proxies, Choosing & benchmarking proxy providers, Scraping businesses, careers & the market*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s6z07/)

First off, I’d like to officially welcome u/StanSadokov  to the AMA. It’s great to have you here!

I’ve been following you across LinkedIn and other channels for a while, and I’ve always appreciated your insights into the residential proxy market.

To kick things off, I’d like to give you some space to introduce yourself and NodeMaven in your own words:

* What led you to start NodeMaven, especially in such a competitive industry?
* What do you believe NodeMaven does differently from other residential proxy providers?
* If I’m a developer using web scraping in my workflows, why should I try NodeMaven rather than one of the more established providers?
* Are there any common problems with residential proxies that you specifically built NodeMaven to solve?

And finally, what is one thing about NodeMaven that you think people often overlook or don’t fully understand?

Looking forward to hearing the story behind it!

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s7lmw/)

thanks for the kind words, and happy to be here.

the short version of how this started is that i spent years in anti-fingerprinting at multilogin. we were solving the browser layer, and we kept getting the same complaint, which was that everything is configured correctly and the site still blocks me. every time we dug into one of those cases we ended up at the proxy issue. so we recommended providers to our users, and none of them did what people actually needed. the ip layer is the first thing most anti-bot systems look at, before your browser gets a chance to matter, and nobody was checking whether the ip they handed you was any good. that seemed like an open problem, so we went and built our own proxy service.

what we do differently is that our product is really the filtering layer, not the pool. most of the industry checks ip reputation on a refresh cycle, monthly in a lot of cases. we combine several reputation sources with our own honeypot network, weight each source by how well it actually predicts blocks rather than treating them as equal, and run the check live at the moment you connect. an ip that scored fine last week can be burned today, so historical scoring does not really help you.

for a developer the practical argument is quality per gigabyte. you are not paying for a pool number, you are paying for how much of your traffic turns into usable responses, and you burn less of it retrying on dead ips. and if something breaks you get a person who will actually debug it with you instead of a ticket queue. against the big established players, they win on raw scale and long tail country coverage, and if you need every obscure geo at massive concurrency they are the safer call. i would rather be honest about that than pretend otherwise.

the problem we specifically built for is the one where you cannot tell whose fault the failure is. you change your headers, you change your browser, you swap providers, and you are guessing the whole time because nothing tells you the ip was dirty before you used it. that is the guessing we tried to remove.

and the thing people overlook is that ip quality is not a property of the ip. it is a score some system assigns it at a moment in time, and every site scores differently. an address that is perfectly fine on a marketplace can be dead on google. so there is no universally clean residential ip, only ips that are clean enough right now for the target you actually care about. once that clicks, most of the marketing in this industry stops working on you.

---

<a id="q-p4ehlef"></a>
## So when you guys talk about filtering for "IP quality", what are you actually looking at before deciding an IP is good enough to put in the…

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Me spending lotttt of time looking at competitor prices and marketplace listings, and honestly, sometimes you don't even know where the bad data started. Could be a wrong product match, could be a promo price, could be stock issues... or maybe the scraper just wasn't getting consistent results in the first place.

So when you guys talk about filtering for "IP quality", what are you actually looking at before deciding an IP is good enough to put in the pool? Not asking for the secret sauce obviously. Just curious what makes one residential IP something you'd trust for collecting data and another one that you threw out.

**Asker:**

Also can an IP be "high quality" for one website but "low quality" for another??

If so, is there really such a thing as a universally clean residential IP?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m7vqj/)

Wrong product match is your parser, not the proxy. But inconsistent results can absolutely be the IP, and in price scraping it shows up as the same URL quietly returning a regional variant or a promo view, and nothing in your pipeline flags that as an error.

On the filtering, no single database tells you an IP is clean, so we pull from several reputation sources plus our own honeypots, and each source gets a weight that we adjust based on how well it actually predicts blocks. Then we check live at connection time instead of once a month like most of the industry, because an IP that was fine last week can be burned today.

And yes, an IP can be fine on a marketplace and dead on Google, because every site scores reputation on its own terms. There is no universally clean residential IP, only ones that are clean enough right now for the target you care about.

---

<a id="q-p4s60el"></a>
## LG Smart TVs), I'm curious to know where does NodeMaven get their pools?

*Topics: Residential, ISP & mobile proxies, Choosing & benchmarking proxy providers*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s60el/)

Hey u/StanSadokov Given the recent news about how proxy providers are sourcing their IPs (NetNut, LG Smart TVs), I'm curious to know where does NodeMaven get their pools? How much user consent do users actually give to have their IPs used?

Also, where do you think the industry is going over the next year or two. Will transparent and verifiable IP sourcing become a big competitive advantage?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s70tz/)

as i said up, most of our pool comes from upstream partner networks and a part is our own. so the honest answer on consent is that for the majority of the pool i am relying on my suppliers' consent flows rather than my own screens, and what i can control is who i buy from, what i require of them contractually, and what i drop when it does not hold up.

what we ask for is opt in with a visible disclosure, a working opt out, and a named app or partner behind the supply. suppliers who cannot answer those questions do not stay suppliers. i am not going to sit here and tell you i personally watched every consent screen, because nobody in this industry can honestly say that about a peered pool.

on where it is going, yes, i think sourcing becomes the main competitive line over the next couple of years. netnut and the smart tv sdk stories are not one offs, they are the start of buyers actually asking, and enterprise procurement is already asking. my read is that the market consolidates, some of the third party heavy players do not survive the scrutiny, and supply gets tighter rather than cheaper. that is why we are tightening supplier requirements now rather than after somebody makes us.

---

<a id="q-p4s8su5"></a>
## If this continues, bots will generate more web traffic than humans, are we approaching a point where the internets infrastructure is being…

*Topics: Choosing & benchmarking proxy providers, Akamai, DataDome, Kasada, Imperva & other anti-bots, Scaling & infrastructure*

**Asker:**

Sadokov. jave you heard about Dead Internet Theory, kinda scifi but I feel its too real now.. CRM reporting 80% open rate is never true on our end. I usually cut that score in half 2 times.

If this continues, bots will generate more web traffic than humans, are we approaching a point where the internets infrastructure is being designed primarily around machine-to-machine interaction rather than human browsing?

--

Then, Separately, We all have seen this, anti-bot systems become more sophisticated, and it will continue being so.

Do you think proxy providers will eventually need to specialize by target type?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4sbep8/)

the open rate case is a good example, and it is not even hostile bots doing it. security scanners open every link before your recipient does, and apple's mail privacy protection for example prefetches images whether anyone read the email or not. so half your "engagement" is machines already. cutting the number twice is about right - at least to my understanding of things

on where infrastructure is heading, i think it is already happening but not in a dystopian way. my bet is that by 2035 all data ends up programmatically accessible, because everybody needs data, everybody needs it cheaper, and fighting an anti-bot system to read a public price is friction the market eventually prices out. the sites that are worth reading will expose machine paths on purpose, and the current arms race is what the transition period looks like. dead internet theory is the pessimistic framing of the same trend.

I think it splits by layer rather than everyone specializing. scraping apis already specialize by target and they have to, because google or a big marketplace is a full time job for a dedicated team, and the ones that try to be general are the unstable ones. but at the proxy layer i think specializing per target is the wrong move, because the moment you tune a pool for one site you are building a fragmented product that serves a handful of use cases well and everyone else badly.

---

<a id="q-p3t8lv5"></a>
## I'd focus less on pool size and more on the success rate against your actual target sites.

*Topics: Residential, ISP & mobile proxies, Choosing & benchmarking proxy providers*

**Asker:**

I'd focus less on pool size and more on the success rate against your actual target sites. A huge residential pool isn't very useful if a significant portion of the IPs already have poor reputation or perform badly against a specific target.

It's also worth testing rotation versus sticky sessions separately. For scraping, that often depends on how strongly the target ties together IP, cookies, fingerprint, and behavior within a session

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m8go6/)

Agreed on pool size, and rotation versus sticky is a real test that people skip. Where I dont agree is on optimizing for success rate against one specific target, because the moment you do that as a provider you are building a fragmented product, one solution for Google, another for a marketplace, another for the next site, and you end up serving a handful of use cases well and everybody else badly. As a residential proxy provider we are trying to do the opposite, get the IP quality high enough that it holds up regardless of the target, because that is how you help most people instead of a few.

**Community member:**

How many of the "but muh IP quality" cries are actually stemming from being blocked due to using the wrong ssl client, wrong headers, wrong order, not replicating all the xhr calls frontend makes? Proxy sellers want you to think it's all about IP when it stopped being a long time ago.

IPs get laundered all the time, there is no such thing as reliable IP history anymore.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m935a/)

Honest answer, I do not know, and neither does anyone who gives you a percentage, because from what we see when we dig into actual failures it lands roughly even between the IP and the browser stack, and you only find that out case by case.

You are right that there is no reliable IP history, IPs get recycled and laundered constantly, but that is an argument for how we do it rather than against it, because IP quality is not a property of the IP, it lives in whatever system is scoring it at that moment. So we do not keep a history, we pull from several reputation sources plus our own honeypots, weight each by how well it predicts blocks, and check live at connection time instead of once a month.

Where I disagree is "it stopped being about IP", because it stopped being only about IP, and a bad one still kills you before your perfect TLS stack gets a chance to do anything.

---

<a id="q-p4g2nvo"></a>
## BowserUse AMA was the best..

*Topics: Residential, ISP & mobile proxies*

**Asker:**

BowserUse AMA was the best.. Will have some questions later today..

**Asker:**

u/StanSadokov

What do you think is currently overpriced in the proxy market? And what is actually underpriced?

And, Is being a reseller actually a problem if the underlying network is good? Orr is the bigger issue whether the reseller has control over quality, routing, support and abuse management?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s3jkd/)

small plans are the overpriced part, and yes that includes ours, we charge market rate there too. the reason is that acquiring a node has a real cost, so pricing has to work at the bottom of the ladder for the business to survive. on the big terabyte plans though you get very close to the actual cost of acquiring the devices and proxy nodes, and margins there are thin across pretty much every company, so that end is not where anyone is getting rich - they kind of just get volume

on the reseller question, classification in this industry is honestly meaningless. the big name providers all have their own pool and also connect to other providers' pools through partnerships, so are they resellers or not? nobody applies the label consistently and the categorization is skewed. what actually matters is your second framing, whether the company controls quality, routing, support and abuse handling, because that is what you experience as a user. if the filtering is real and someone picks up when your job breaks, the org chart behind the ips is not your problem.

**Asker:**

So, where does NodeMaven sit in the supply chain?

Which parts of your proxy infrastructure do you control directly, and which parts depend on third-party networks or suppliers?

If that's giving a lot out, then at-least, "How many?" instead of "Which"

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s68a5/)

fair question, and i will answer it honestly. most of our pool comes from third party suppliers, and a substantial chunk is our own. i am not going to give you an exact percentage, sorry

the reason is a deliberate bet. our focus is the ip layer, the thing that scores and filters ips before they ever reach you, and if we spent the same years building sdks and chasing device installs we would still never out-acquire the big guys on raw supply. so we partner for the supply and put our work where we can actually be better than them.

what we control directly is everything from the gateway inward, the filtering and scoring, which ips get into the pool and which get dropped, routing, sticky sessions, the api, abuse handling and support. plus which suppliers we buy from and on what terms, which is the biggest quality lever we have, because we drop supply that does not hold up.

and as i said earlier, the reseller label does not mean much in this industry, since the big first party names peer in each other's pools too. what matters is who controls quality, routing, support and abuse handling.

---

<a id="q-p4km2s2"></a>
## What documentation should a company keep for scraping projects: source, purpose, approval, retention, vendor, proxy setup, and risk review?

*Topics: Legal & compliance, Choosing & benchmarking proxy providers, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

1. What documentation should a company keep for scraping projects: source, purpose, approval, retention, vendor, proxy setup, and risk review?

2. Can you explain what makes your quality filter meaningfully different from simply checking an IP against third-party fraud/blacklist databases?

3. How should compliance teams evaluate vendors that claim high scraping success but are vague about data sourcing, proxies, or anti-bot methods?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4m9hra/)

1. your list already covers most of it, and the ones that actually matter when something goes wrong are what you collected, from where, why, who approved it, how long you keep it, and whether personal data was involved. I am not a lawyer, so that is how I see customers doing it and not legal advice.

2. a blacklist check tells you what one vendor thought about an IP at some point in the past, and every database carries its own bias and false positives, so we combine several of them with our own honeypots, weight each by how well it predicts blocks, and check live at connection time instead of refreshing monthly. Same ingredients anyone can buy, the difference is the weighting and the fact that it is current rather than historical.

3. the vagueness is your answer, so ask how the IPs are sourced, whether the people behind them consented and can opt out, and who the upstream suppliers are. And never take a success rate without asking against which sites, at what concurrency, and over what period, because a number with no target attached means nothing.

**Asker:**

Something I wish 🙏 more teams internalized above. When a vendor wont get specific on IP sourcing, consent, opt-out mechanisms, and upstream suppliers, usually flag them as "high governance friction" regardless of their claimed success rate.

Those are exactly the areas data protection officers and security reviewers focus on, so hand-wavy answers just move the pain downstream.

Also the suggestion to always pin success rates to targets, concurrency, and time window is great for expectations management too. We've had teams bring in a "98% success" vendor, then only to discover that number was from low-stress targets at low volume. I am now tempted to turn your checklist into a standard RFP section: sourcing + consent + upstreams + context-rich performance numbers **or we dont proceed**.

Also, I recently posted a thread on the legal side of web scraping and would genuinely be interested in your take. If you get a chance to comment on it, that would be awesome; especially given the points you've raised here

<https://www.reddit.com/r/WebScrapingInsider/comments/1vlcwxq/is_web_scraping_legal_looking_for_an_uptodate/>

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s3u5m/)

high governance friction is a good way to put it, and the 98% story is a classic one haha, because that number is almost always from easy targets at low volume and nobody ever asks which targets. def no-one is getting such rates on scraping the big G. thanks for the thread, I will have a read!

---

<a id="q-p4roqid"></a>
## What changes in the proxy infrastructure when the "user" is an AI agent running thousands of browser sessions?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

You may already know this Stan, that AI agents are turning traditional scraping into autonomous browser interaction. What changes in the proxy infrastructure when the "user" is an AI agent running thousands of browser sessions?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s4isv/)

I could talk about this one for hours, i also launched Nextbrowser last year (and then closed the project this year) which was an ai agent for browser automation, so here is my honest opinion about this.

AI is great for building and repairing scrapers, anyone can vibe code (claude + open source anti-detect enginge: obscura, camofoux, etc) one now and it will work at reasonable volume. what does not work is putting the model in the request path. if the agent has to load a page and reason over it to produce structured data, you pay in tokens and latency on every single request, and at hundreds of millions of requests a month that math never closes. even locally, the compute is the same problem -- its gonna be expensive on millions of reqs. if the layout changes daily you are paying for repairs daily, hourly is worse.

and the agent demand is real but smaller than the hype suggests, because most people have not adopted agents yet, and a lot of the ones who tried came away thinking they are unreliable. we do see agent traffic on our side and it is growing, but it is not the market yet. yes agents needs access to the web, and proxies + browser or scraping API is the best option but there is hardly any demand here.

---

<a id="q-p4rrte1"></a>
## So if you had to bet on one thing that will fundamentally change web scraping infrastructure over the next five years, what would you bet…

*Topics: AI agents, LLMs & AI-powered scraping, Scaling & infrastructure, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

I've been learning Python and playing around with small scraping projects, and one thing I'm still trying to understand is where all of this is actually heading

Right now I am at the stage where I can build something that works, kinda, but then I start reading about proxies, browser automation, AI agents, anti-bot systems, infrastructure, bla, bleh, and suddenly it feels like theres a whole other world beyond the basic scraper.

So if you had to bet on **one thing** that will fundamentally change web scraping infrastructure over the next five years, what would you bet on?

Not necessarily the most hyped thing. Just the shift you genuinely think will change how people build and run scrapers.

Also, really appreciate u/ian_k93 and u/StanSadokov for co-hosting this AMA. Honestly, I have not seen something quite like this before, where people can just ask directly and get perspectives from people actually working in the space. Looking forward to reading through the answers.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s4r18/)

my bet is that by 2035 all data becomes programmatically accessible, and i think it is inevitable. everybody needs data, everybody needs it cheaper, and the current situation where you fight an anti-bot system to read a public price is just friction that the market eventually prices out. it does not mean scraping disappears, it means the hard part moves from getting the page to knowing what is worth collecting and whether you can trust it.

and do not let the depth scare you off, that whole other world you are describing only opens up once you hit real volume against real targets. a working stable scraper is the actual milestone. the rest of it, proxies, fingerprints, agents, is just the stack you add when something breaks at scale, and you learn each layer at the moment it starts costing you.

**Asker:**

Hey again, that the web will become fully programmatically accessible by 2035? LOVING IT. If another Covid doesn't kill us.

What do you think are the biggest changes that actually need to happen for that to become realistic? ? Also, if the web does become fully accessible, how do you see that changing in terms of proxy business, without betting.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4sdevv/)

haha, assuming we make it that far.

three things have to change for it to be realistic. first, the economics have to flip for the site owner, so that serving a machine becomes cheaper or more profitable than blocking it. right now blocking is basically free and serving costs bandwidth, and until someone can bill for access nobody has a reason to open access to the website fully. second is identity, because a site cannot serve agents differently if it cannot tell which agent (bot or AI) it is talking to, and that is exactly the layer cloudflare for example is racing to own with agent access and wallets. third, liability has to get clearer, since most companies block not because they mind the traffic but because their lawyers cannot tell them what happens if they do not -- most of them just say to block bots

and none of that removes the incentive to hide data. the sites with genuinely valuable data will keep it closed on purpose, because owning data nobody else has is the whole advantage for a business to grow. so what i expect is a split web, open machine paths for the commodity stuff and harder walls around the valuable stuff.

for the proxy business that means the ip layer stops being about getting in and becomes about verification. if you have five sources offering the same data and each one might be feeding you a different price depending on who it thinks you are, the question stops being can i fetch this and becomes a simple financial decision. that is where i think the value moves, and it is the direction we are pointed.

also i said 2030 on linkedin and 2035 here, so pick whichever one makes me look better in five years. :D

---

<a id="q-p4rur0n"></a>
## When you say an IP is "clean," what does clean actually mean?

**Asker:**

Heyy.

When you say an IP is "clean," what does clean actually mean?

What kind of signals go into that decision?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s4x1f/)

hello sir. clean is not a property of the ip, it is a score that some system assigns it at a moment in time, so the honest definition is "not currently flagged by the systems that matter for your target". the signals are things like whether the address shows up in fraud and abuse databases, whether it looks like datacenter or hosting range rather than a real isp, what the asn and geo say, and whether it has been hitting our honeypots. the IP is only clean in the eyes of a specific IP database and they have a lot biases.

we pull from several reputation sources instead of one, because each has its own bias and false positives, and we weight them by how well they actually predict blocks. and we check at connection time, not on a monthly refresh, since an ip that scored fine last week can be burned today.

---

<a id="q-p4ruvj8"></a>
## (Question removed) The nocode point applies here too, because when a provider gets worse you rarely see "proxy failure" in your logs, you see weird downstream…

*Topics: Scraping businesses, careers & the market, Choosing & benchmarking proxy providers*

**Community member:**

_[Question removed from Reddit]_

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s54yx/)

the nocode point applies here too, because when a provider gets worse you rarely see "proxy failure" in your logs, you see weird downstream behavior and you spend two days in airtable before you look at the IP themsevles

on whether reputation commoditizes, partly yes. anyone can buy the same third party databases, so that layer is already a commodity. actually proxies have been a commodity for the last 5 years now. what does not commoditize is what you do with them, which sources you weight and how, whether you run your own honeypots, and whether you check live at connection time or refresh once a month like most of the industry. and the supply side is going the other way entirely, sourcing is getting harder and more scrutinized, so genuinely clean pools are getting rarer rather than more common. i think that gap widens over the next few years, not narrows.

on telling real quality from good marketing, you cannot from the outside, so do not try. take trials from three or four providers and test them yourself, look at unique ips in the country you actually need rather than the global pool number, and pull a few thousand ips off their network and run them through the reputation databases. then run your real workload and log why requests fail rather than just that they failed. the marketing story and the benchmark disagree pretty quickly. DYOR is really your only solution here if you want to do things the right way.

---

<a id="q-p4s392g"></a>
## When proxy companies say they have their "own network," what does that actually mean technically?

*Topics: Residential, ISP & mobile proxies, Scaling & infrastructure*

**Asker:**

For u/StanSadokov

When proxy companies say they have their "own network," what does that actually mean technically? Does it mean they own the IP supply, operate the SDK that collects the IPs, operate the proxy infrastructure, or simply have a direct commercial relationship with the source?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s5i8o/)

when a company says own network, what it technically means is that they built their own sdk and got it onto devices. usually that happens in one of two ways, either they run a consumer app that pays people to share their connection, or they go to app developers on android, tv boxes and desktop software and pay them to bundle the sdk. so yes, they own the collection layer and the infrastructure, not just a commercial relationship.

but that is only part of the picture, because almost every provider that did build its own supply also partners with other providers on top of it. so the honest version is that a slice of the pool is truly theirs and the rest is peered in, and the industry uses the same phrase for both. there is no agreed definition, which is why the label tells you very little.

and do not take anyone's word for it, including mine. take a trial, collect a few thousand unique ips, and cross reference them against other providers' pools. if the same addresses show up in three networks you already know what you are looking at. proxyway also publishes pool analysis that is useful for this.

---

<a id="q-p4s469m"></a>
## How much of the proxy industry operates on negotiated pricing rather than published pricing?

**Asker:**

People are asking for discounts here, makes me wonder. How much of the proxy industry operates on negotiated pricing rather than published pricing?

If two customers with similar usage approach the same provider, can they realistically end up paying very different prices?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s5ri0/)

yes, and i am not going to pretend otherwise. published pricing is basically the list price for small plans, and anything at real volume is negotiated. two customers with similar usage can absolutely end up at different rates, because one asked and one did not, or one came in through a competitor's quote and one came in cold.

the context is that demand for data is growing faster than the supply of good ips, so there is a real fight over price at the top end and the proxy bill is a serious line item for any company scraping at scale. margins on the big terabyte plans are thin across the industry, so there is a floor. above that floor it is sales, and in sales not everyone gets treated identically. we try to be fair about it, but i am not going to tell you it is all beautiful and equal, because it is not.

---

<a id="q-p4s5c2g"></a>
## Is there a point where rotating too aggressively actually hurts success rates because the target expects the same IP/session combination to…

*Topics: Residential, ISP & mobile proxies*

**Asker:**

One thing I'd be interested to hear about is the tradeoff between rotation and sticky sessions in real-world scraping.

Is there a point where rotating too aggressively actually hurts success rates because the target expects the same IP/session combination to persist for a while? Or is that mostly target-specific?

Feels like this is one of those things that's easy to get wrong even with a good proxy pool.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s6gwa/)

yes, rotating too aggressively absolutely hurts, and it is one of the most common self inflicted mitakes i see. the target is not scoring your ip in isolation, it is scoring the combination of ip, cookies, tls fingerprint and behavior over a session, so if your cookie stays the same while your exit ip changes three times in ten seconds, that is a signal no real user produces. you just told them you are a bot with a clean ip.

the honest answer to "is it target specific" is yes, but not randomly so. it tracks how much state the site keeps. a static page with no session, no login and no cart is happy to be hit from a different ip every request, and rotating hard there is fine and cheaper. anything with a session, a login, a cart, a search flow or a multi step checkout expects continuity, and there you want one ip for the whole journey.

and the detail i would add is that the whole market has drifted toward sticky sessions lately. the reason is that on the valuable targets you rarely just pull raw html anymore, you render a real browser, and then every subresource, xhr call and api request has to come out of the same ip as the page itself. one page view can be fifty requests. if those leak across different exits it looks broken in a way no anti-bot system needs to think hard about. so as more scraping moves to full browsers, sticky becomes the default and pure rotation becomes the special case for cheap static targets. i expect that to keep going

---

<a id="q-p4s5rcu"></a>
## Helo Ian and Stan, From NodeMaven's data, which types of websites are currently the hardest to scrape reliably with residential proxies?

*Topics: Residential, ISP & mobile proxies, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

**Helo Ian and Stan, From NodeMaven's data, which types of websites are currently the hardest to scrape reliably with residential proxies?**

**Are there particular anti-bot systems where you've seen a major change in the last 12-18 months?**

**🙌**

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s7cm0/)

hey boss. google is a big problem right now. with the absolute best configuration and a lot of compute behind it you are looking at around 50 percent success on resi proxies, and nobody in the market has a real solution to that at the moment. the shift is that google got very good at identifying residential ranges, which used to be the whole point of residential proxies

after that, the asian marketplaces. shopee and lazada are brutal because they run their own proprietary detection rather than an off the shelf vendor stack, so there is no shared playbook and very little public research to lean on.

and then business registry sites, where the data itself is the product they sell. those are protected deliberately and expensively, and they behave differently from commercial anti-bot because they are not trying to balance user experience against blocking, they are just trying to stop you.

---

<a id="q-p4s6mnp"></a>
## The residential proxy market has changed a lot.

*Topics: Residential, ISP & mobile proxies*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s6mnp/)

The residential proxy market has changed a lot. With the explosion in demand for AI, increased scrutiny of IP sourcing + usage, and growing challenges in scraping protected sites.

I'm curious for your take on where you think the residential proxy market is going from an end-user and provider standpoint, especially given how competitive it is.

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s795m/)

my read is that supply gets tighter, not cheaper. demand for data is growing fast and the supply of genuinely well sourced ips is not growing at the same rate, so the squeeze is on the sourcing side rather than the selling side - there is def a shortage of supply incomming soon or is already there

 netnut and the smart tv sdk stories are the beginning of that, not the end, and i think some of the players who scaled on unaudited third party supply do not survive the next round of scrutiny. that means consolidation, and the ones left standing are the ones who can actually answer where their ips come from.

for providers, that shifts the game from pool size to two things, sourcing you can defend and quality you can prove. and enterprise buyers are starting to ask procurement grade questions, so certifications and audit trails stop being optional at the top end.

for end users, prices at the top of the market probably do not fall much, because margins on big terabyte plans are already thin. what you should get instead is more honesty, since buyers are finally asking the questions that force it. and the practical advice does not change, benchmark against your own targets, ask where the ips come from, and do not trust a homepage number.

the counterweight is that anti-bot keeps getting harder at the same time, so the value of a clean ip goes up while clean ips get scarcer. that is the whole market in one sentence lol

---

<a id="q-p4s7d94"></a>
## (Question removed) Log why a request failed, not just that it failed, and break it down per target and per country.

*Topics: Choosing & benchmarking proxy providers*

**Community member:**

_[Question removed from Reddit]_

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4s7urq/)

log why a request failed, not just that it failed, and break it down per target and per country. captcha, block page, empty result, wrong region and timeout are five different problems, and one global success rate hides all of them. then watch cost per successful record instead of cost per gigabyte, because that is where bad ips actually show up. with that you can see whether the provider or your own stack is the problem, and you stop switching every few weeks.

---

<a id="q-p4s9i2f"></a>
## Do you think the future of scraping will be hybrid, where AI is used to figure out how to scrape a site, but a cheaper traditional scraper…

*Topics: AI agents, LLMs & AI-powered scraping, Stealth & headless browsers*

**Asker:**

I think Stan you will have a very practical answer here. Because of your experience in all this. AI agents make browser automation look much easier, but browser sessions are still expensive compared with HTTP requests. Do you think the future of scraping will be hybrid, where AI is used to figure out *how* to scrape a site, but a cheaper traditional scraper handles the actual scale?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4sbtu6/)

yes, and honestly that is already how the good teams do it. AI is excellent at building the scraper and repairing it when a layout changes, and terrible as a component inside the request path. if the model has to load a page and reason over it to produce structured data, you pay tokens and latency on every single request, and at hundreds of millions of requests a month that math never closes. running it locally does not save you, it just moves the cost to compute.

so use AI at design time, and a cheap Deterministic scraper at run time in prod. the model figures out the structure once, writes the selectors or better yet finds the underlying api call, and then plain http does the volume. i built Nextbrowser then closed it, an ai agent for browser automation, and the same lessons held there.

the point really here is that the economics depend on how often the target changes. daily layout changes mean daily repair cost, and hourly changes mean the whole model breaks down, so on the most hostile targets you end up paying for a lot of ai regardless. and full browsers are not going away, since the valuable sites need rendering and consistent sessions rather than raw html. so the real hybrid is three tiers, ai to build and fix, browsers where you have no choice, http everywhere else.

---

<a id="q-p4sa0wn"></a>
## Why do success rates swing so much depending on the target site?

*Topics: Scaling & infrastructure, Residential, ISP & mobile proxies, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

From **r/ProxyEngineering:**

- Why do success rates swing so much depending on the target site? Is it always because of their anti-bot measures?

- How do providers catch and pull bad IPs out of the pool before they burn through customer requests? Is this mostly automated or is there manual review too if there is any.

- At scale, what breaks first when you're running large scraping jobs through proxies? Bandwidth, concurrency limits, something else

- Where do you see residential proxy infra heading in the next couple years, especially with more sites taking on bot traffic?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4sc6k6/)

- not always anti-bot, though usually. every site scores reputation on its own terms and weighs it against fingerprint and behavior differently, so the same ip can be fine on a marketplace and dead on google (the recent Google example) the rest is your own stack, tls client, header order, xhr calls you never replicated, and rotating mid-session on a site that expects continuity. when we dig into customer failures it lands roughly even between the ip and everything above it.

- automated, and it has to be, because manual review does not survive contact with the volume.

- almost never bandwidth. usually it is concurrency against the pool in the specific country you need, because your global pool number is irrelevant and the geo you actually want is much smaller. after that, sticky session capacity, since long sessions hold ips and you cannot recycle them fast. and the quiet one, your own retry logic, which turns a small block rate into a traffic amplifier and burns your budget without failing loudly. also at really high scale a success rate of 60-70% is usually a very good result btw.

- supply gets tighter rather than cheaper. sourcing IPs and its scrutiny is real now and some of the players who scaled on unaudited third party supply will not survive it, so consolidation and shortage of supply will follow. sticky sessions become the default as more scraping moves to full browsers and agents. and clean ips get scarcer while anti-bot keeps getting harder, so the value of a good one goes up

---

<a id="q-p4sa2oh"></a>
## What are your thoughts on the ethics of proxy sourcing and their increasing use for fraud?

*Topics: Residential, ISP & mobile proxies, Scraping businesses, careers & the market*

**Asker:**

From r/ProxyEngineering:

What are your thoughts on the ethics of proxy sourcing and their increasing use for fraud? I find that a lot of providers prohibit certain functionalities and site use to counteract fraud, but this comes at the cost of hurting legitimate use cases like alternate account purposes who may need access to payment gateaways. Is this a justified tradeoff in your mind?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4scieq/)

2 separate things here, and i would keep them separate.

on sourcing ethics, my position is that the supply chain is the part that actually matters and the industry has been sloppy about it. netnut and the smart tv sdk stories are what happens when nobody asks questions and just prints cash. we buy from upstream partners + develop our own pool with full control of the consent flow, so what we control is who i buy from, what i require of them, and what i drop when it does not hold up. that is where the ethical weight sits, not in the abstract.

with domain restrictions, yes, i think the tradeoff is justified, and i say that as someone who loses revenue to it. blocking financial and payment infrastructure costs us real money and it is still the right call, because the harm on the other side lands on individual people rather than on a company's margins, and because a pool that gets used for payment fraud becomes a burned pool very fast. so it is not even purely principle, the upside of business point the same way.

the honest part is that restrictions do catch legitimate users. that is real and i am not going to pretend otherwise. but the specific example you gave, multiple accounts reaching payment gateways from residential ips, is exactly the pattern fraud looks like from the outside, and there is no filter that lets that through while catching the bad version.

---

<a id="q-p4sad4g"></a>
## (Question removed) The best one is that we thought our ip quality filtering was an innovation.

*Topics: Scaling & infrastructure, Residential, ISP & mobile proxies*

**Community member:**

_[Question removed from Reddit]_

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4shd5t/)

the best one is that we thought our ip quality filtering was an innovation. we built it, and allowed us to grow so fast 3 years, then we started working closely with real scraping companies and found out that most of the serious ones already had their own version of the IP quality filter. that was humbling haha. the thing we thought was our invention turned out to be a common thing for anyone operating at scale.

what actually changed was how i understood what we do distrubution and the future of our product. big scraping teams can build their own filtering, but they do not have to, and everyone below that tier cannot build it at all due to its complexity. so what we really do is take something enterprise teams build in house and make it available to smb customers as infrastructure. the hard part was making it work at low lat for everybody at once, queuing and renewing session ips and scoring them on the fly without the check itself becoming the bottleneck for speed and operation.

the other assumption that shifted is what people are actually anxious about. it is not access, it is truth. the recurring question is not can i get this data, it is can i trust the number i got. is this price real, is this crm record still accurate. that is a different problem from fetching a page, and it is the direction we are heading (more coming soon)

---

<a id="q-p4seahd"></a>
## What are your top favs Open-Source repos, general tools, chrome plugins that you use regularly?

*Topics: AI agents, LLMs & AI-powered scraping, Scraping businesses, careers & the market*

**Asker:**

Not related to this AMA or even NodeMaven, we don't get opportunity to ask in lot of AMAs

1. what are your top favs Open-Source repos, general tools, chrome plugins that you use regularly? It can unrelated to WebScraping or Proxies in general.

2. Any advice to someone launching an open source project? Or a company wanting to do a hybrid open source + paid solution approach?

**Stan Sadokov (NodeMaven)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p4skj3v/)

1. I use TG, Claude, Hermes, standard business tools. For scraping repos my favs are: Patchright and Zendriver - those that work like production enterprise grade browser stacks (daily tests). Obscura, Camofoux also okay, but lately they became worse.

2. On open source and github, my honest take is that it is a great marketing channel and you will fail at it if that is your only reason your doing it. It will only work if the code is good, and good code is a lot of engineering human efforts and AI tokens. Simple wrappesr around your own api has value and works, but fails to get traction within the dev community which is the whole point of Github.

For the hybrid model, the split has to follow a real line rather than a feature list you crippled on purpose. Give away what a single developer runs on their laptop and charge for what a company runs in production, which is INFRA. If your paid tier is the free tier with a limit removed, people know it cmooon.

We are building this out ourselves right now, sponsoring other OSS projects and putting together our own benchmarking and proxy tools that will go public soon. We want it to come from a position of the code being genuinely useful first, marketing second, because everyone can tell the difference anyway.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- When youre comparing providers what actually matters more, the pool size or the quality of individual IPs? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/19snafcac6sm8/)
- View in your timezone: [This Thursday, August 20, at 10:30 AM GMT+3][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p3pgnnf/)
- Question for stan: when you filter for quality, are you scoring the address history or the traffic pattern the customer runs through it? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p526kss/)
- Tbh the thing that trips most people up isnt picking a provider, its not having a proper testing framework to evaluate them against their… · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/comment/p6ja9b7/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Stan Sadokov (NodeMaven), Web Scraping Insider AMA #5: "How to Choose a Residential Proxy Provider with Stan Sadokov of NodeMaven" (r/WebScrapingInsider, 2026-08-19). https://www.reddit.com/r/WebScrapingInsider/comments/1vogw82/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
