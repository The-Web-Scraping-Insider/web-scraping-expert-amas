---
ama: 19
title: 'Layered Scraping: How We Crawl and Chunk Thousands of Websites at Scale Without
  Getting Blocked with Kevin Kirchhoff of noord'
guests:
- reddit: kevin-ki
  name: Kevin Kirchhoff
  company: noord
  role: Managing Director
date: '2026-12-14'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/
article: https://scrapeops.io/blog/layered-web-scraping-architecture/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- ai-agents-and-llms
- scaling-and-infrastructure
- scraping-business-and-careers
questions_answered: 23
---

# AMA #19: Layered Scraping: How We Crawl and Chunk Thousands of Websites at Scale Without Getting Blocked with Kevin Kirchhoff of noord

**Guests:** Kevin Kirchhoff (Managing Director, noord)  
**Date:** 2026-12-14 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/layered-web-scraping-architecture/). This file is the cleaned source transcript.

**Credit:** answers by Kevin Kirchhoff (noord), from **Web Scraping Insider AMA #19** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [Are you validating against an expected shape per site before a page counts as good, or is it more of a length and element-count heuristic?](#q-19u3jknievm1t)
2. [Does it use each available scraping API (waterfall scraping) until it succeds scraping the target url?](#q-19u3nr6bulen4)
3. [So does your setup remember what a domain needed last time?](#q-19u58znry4sis)
4. [Without asking for a recipe: which layer usually clears it, how many attempts and roughly how long per page?](#q-19u5l0wxbldnp)
5. [Once you escalate a domain to a heavier layer, do you cache that routing decision for the rest of the crawl on that host, or does every…](#q-19u67xb1y8vhd)
6. [Also, when a page that failed on one layer clears with a fresh IP, is the earlier failure usually the address or the browser fingerprint?](#q-19u6eehu094ki)
7. [Ugh retries are where my test runs go to die... So how patient is your setup?](#q-19u7e6l7q3p0i)
8. [Your Camoufox step changes the browser and the IP at the same time, so how do you know which one saved the page?](#q-19u7sxht1vyw5)
9. [How much more does a page cost you if it goes all the way to the visible browser vs clearing first go?](#q-19u8wix4ym5ia)
10. [What’s your vision on Google scraping after a turbulent 2026?](#q-19u92n6gq97c1)
11. [How do you decide a page is done loading when every site is different?](#q-19u98ifsq0rxh)
12. [If somebody was building this from scratch and could only set up two of your layers at the start, which two would you tell them to pick?](#q-19u99jxpnl1t1)
13. [Can you tell before you crawl whether a site is going to be easy or hard?](#q-19u9bjvsfbjoj)
14. [If I am understanding chunking right, and what handles each part, a library, your own rules or a model?](#q-19u9ej48hiwrl)
15. [These are your clients' own sites, so do you ever just ask them to allowlist the crawler?](#q-19u94nt6q6cmd)
16. [Zued runs each prompt 10 times and re-checks weekly, so when something moves, how do you decide whether it is a real change to tell a…](#q-19u9h9n8ex8ir)
17. [For anyone who has not come across you yet, can you give us a quick intro: what noord and zued do, and where the crawling fits in?](#q-19u9ipayoomed)
18. [Does the setup decide escalation per target or based on the failure rate per request?](#q-19u9je0p1o2g3)
19. [Do you also log the case where the crawler gets nothing, not just less?](#q-19u9jn0kv7bz6)
20. [How much of this is generic and how much is tuned per site?](#q-19u9lr041tyzl)
21. [Out of every 1,000 pages, how many clear on the first CloakBrowser go, and how many need a later layer?](#q-19u9nuog2ukx0)
22. [The design choice I keep poking at is that every page starts on a stealth browser behind residential proxies.](#q-19u70qzzi5en9)
23. [One guest here a few weeks back said the public builds of CloakBrowser and Camoufox didnt hold up for them, and now CloakBrowser wants a…](#q-19u9kl9hn8l0g)

---

<a id="q-19u3jknievm1t"></a>
## Are you validating against an expected shape per site before a page counts as good, or is it more of a length and element-count heuristic?

**Asker:**

The part I'd most like to hear about is how you detect soft blocks. A lot of escalation logic keys off status codes, but the nastier failures are 200s serving a challenge page or a stripped-down listing, and those slide straight into the chunks unless something catches them. Are you validating against an expected shape per site before a page counts as good, or is it more of a length and element-count heuristic?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9nubarc86a/)

Closer to your second option. No expected shape per site, that doesn't hold up when every client site is different. We stack a few checks:

1. The status the browser really ended on. Some sites answer 200, then reload into a 403, and the crawler still reports 200. Before we caught that, 9 of 20 reads on our hardest test site were a refusal page saved as content.
2. Known challenge signs, like Cloudflare's cf-mitigated header or a challenge script.
3. Too little text, plus typical block phrases on short pages.
4. The page against its own last week. After a big drop in words we read it a second time. If the two reads don't agree, we try again the same day, and the old version only stays if that never settles.

Where we're still weak: a stripped-down listing on the very first crawl. Enough text, no challenge, nothing to compare with. If you have a good trick for that one, I'm all ears.

---

<a id="q-19u3nr6bulen4"></a>
## Does it use each available scraping API (waterfall scraping) until it succeds scraping the target url?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

Couldn't figure out how the Web Scraping aggregator works. Does it use each available scraping API (w**aterfall scraping**) until it succeds scraping the target url? I've tried to scrape a difficult page and it couldn't do it

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9nydi1w19f/)

How the aggregator picks its APIs is one for u/ian_k93, that's his product.

We built our own crawler, and the idea is pretty close to your waterfall: start with the cheap try, and if the page fails, the next layer takes over. Only that we don't go through different scraping APIs, we go through different IPs and browsers.

We built it ourselves because we need the control. We want to know which layer read a page and why one failed, and we need every page the same way every week, as a visitor sees it and as an agent without JavaScript sees it. If you just need the content of a page, an API is a lot less work.

What kind of page was it? Then I can tell you which layer I'd try.

---

<a id="q-19u58znry4sis"></a>
## So does your setup remember what a domain needed last time?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

Defences change without anyone announcing it, that much I can tell you from the other side of the logs. So does your setup remember what a domain needed last time? If a site needed the visible browser last week, where does it start this week?

And what tells you something new went up over the weekend (Friday night, it is always Friday night), a drop in success rate, a new challenge type or chunk counts falling off?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9nt17v9t9f/)

Friday night, always haha

It starts from the first layer again every week. We store which layer read each page, but as a record, the crawler doesn't act on it. Defences also get relaxed, and a first try costs only seconds.

What tells us something changed:

1. Pages moving to a later layer than last week.
2. The reason a page failed. We separate refused, too little text, redirected, gone and unreachable.
3. Text falling off. If a page suddenly loses a big part of its words, we read it a second time. If both reads agree, the client really cut the text and we take the new version. If they don't, it was a bad read and we try again.

The third one catches the quiet cases. Number 1 I still look up by hand, there is no automatic alert on it.

---

<a id="q-19u5l0wxbldnp"></a>
## Without asking for a recipe: which layer usually clears it, how many attempts and roughly how long per page?

*Topics: Stealth & headless browsers*

**Asker:**

[mobile.de](http://mobile.de) gets named as one of the hard ones. without asking for a recipe: which layer usually clears it, how many attempts and roughly how long per page?

a guest here had two US car listing sites that only came back on Firefox, so im curious if that matches what you see?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9lkb0m59wg/)

Matches what we see. [mobile.de](http://mobile.de) is our benchmark, we use it to check how good our crawler is. Camoufox clears it, and Camoufox is built on Firefox.

It usually gets the page on the first attempt, our Chromium based first layer almost never does. The price is time: a page takes more than twice as long as a normal one.

I wouldn't turn that into "Firefox beats Chromium" in general. On the other 8 sites in our test both worked, and Chromium was faster.

**Asker:**

Interesting thst it's not Firefox everywhere, just this and a couple of others.

Matches what we see when an antibot quietly tunes on Firefox traffic first, then backports checks to Chromium.

Have you ever diffed TLS + HTTP/2 from both layers on [mobile.de](http://mobile.de) to see where it's actually branching?

Also what makes teh difference there in the end: the engine, the visible window or the pacing? pacing is the bit people skip.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9n2u23821s/)

No, we never diffed TLS and HTTP/2. So I can tell you which browser gets through there, but not at which check it splits.

What we can say about your three:

**Window:** not it. We ran the Chromium one with and without a visible window, and it got the page in 1 of 12 visits either way.

**Engine:** the biggest difference we see. Same proxy provider, same hour, and Firefox gets through where Chromium doesn't. But we only tested one Firefox build, so it could also be how Camoufox builds its fingerprint and not Firefox itself.

**Pacing:** you're right, it matters, but only once the browser is good enough. Camoufox often gets a 403 on the first request too. Wait a bit, reload in the same session, and the page was there in 12 of 13 cases. With Chromium, waiting didn't help at all.

Have you diffed it yourself? Would love to know where it branches.

---

<a id="q-19u67xb1y8vhd"></a>
## Once you escalate a domain to a heavier layer, do you cache that routing decision for the rest of the crawl on that host, or does every…

**Asker:**

Once you escalate a domain to a heavier layer, do you cache that routing decision for the rest of the crawl on that host, or does every single URL start from the bottom layer again

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9nf5tqbn1d/)

Every URL starts at the bottom again. We save which layer read each page, but we don't route on it.

In zued almost everything clears on the first layer, so a cache would save us a few seconds on very few pages. And it can go wrong in the expensive direction: one bad IP, and the whole domain runs on the heavy layer.

The one thing we do remember within a crawl is hopeless hosts. If one page used up all its retries, the other pages of that host get far fewer.

If most of your targets are hard ones, I would cache it, with an expiry.

---

<a id="q-19u6eehu094ki"></a>
## Also, when a page that failed on one layer clears with a fresh IP, is the earlier failure usually the address or the browser fingerprint?

*Topics: TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure*

**Asker:**

Curious what the cost split looks like across those four layers. The visible-browser retry is usually where the per-page price jumps, so the blended cost is mostly set by how often pages fall through to the last layer. Also, when a page that failed on one layer clears with a fresh IP, is the earlier failure usually the address or the browser fingerprint? That changes which layer should come first.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9ne6wi6fs4/)

You're right that the fall-through rate sets the blended cost. The thousands of websites are from my work at noord and before that, and I don't have a clean split per layer for those. For zued I do: almost every client page loads on the first layer, a few need a fresh IP, and the heavier layers hardly ever run. So the blended cost is basically the first layer, around a cent of proxy traffic per page.

If a page clears with a fresh IP, it was the address or a short rate limit, since the browser is exactly the same. We see it inside one run too: one page loads, the next few fail, then ten load again. A fingerprint block would fail them all.

On the really hard sites it flips and the browser decides. So fresh IP first because it's the cheapest try, then change the browser.

---

<a id="q-19u7e6l7q3p0i"></a>
## Ugh retries are where my test runs go to die... So how patient is your setup?

*Topics: Scaling & infrastructure*

**Asker:**

ugh retries are where my test runs go to die... so how patient is your setup? How much delay between attempts, max attempts, and when do you give up and mark a page dead?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9n69jg9t2c/)

I feel you. The trick for us was to stop treating all failures the same:

* A 404 is dead right away, no retries.
* Blocked: one quick try with a fresh IP, then a different browser, then a limited number of visits with a new IP and a few seconds between them. Waiting longer on the same setup rarely helped us, changing something did.
* Just slow: one patient read with a lot more waiting time.

If one page of a site used up all its retries, the other pages of that site get far fewer. That alone saves a lot of wasted time.

Still nothing? We leave the site alone and come back later, first after minutes, then after hours. After that we stop and a human gets an alert.

---

<a id="q-19u7sxht1vyw5"></a>
## Your Camoufox step changes the browser and the IP at the same time, so how do you know which one saved the page?

*Topics: Stealth & headless browsers*

**Asker:**

hey u/kevin-ki , your Camoufox step changes the browser and the IP at the same time, so how do you know which one saved the page? have you ever tried another browser on the same IP that just failed?

thanks boss

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9lt3gftpwg/)

Good catch, from a single page we can't know. And no, we never ran the clean test with another browser on the exact IP that just failed.

What we do have is a hard site we use to check how good our crawler is. There CloakBrowser got a new IP on every visit, up to 20 per page, and read 3 to 7 of 17 pages. Camoufox, same proxy provider, read 16 and 17 of 17. If the IP was the problem, 20 fresh ones should have fixed it. So on that site it's the browser.

On normal client sites it's the other way around: same browser, new IP, page loads.

Your test is a good one though, I'll put it on the list.

**Asker:**

nice, that hard-site harness is exactly the kind of calibration i was hoping you had hidden somewhere.

on that example your numbers really do scream "browser", 3-7 /17 vs 16-17/17 with the same proxy is pretty unambiiguous.

where it gets spicy is the normal sites where ip swap fixes it, because then you can start to estimate how much of the global fail rate is ip vs stack per target class.

if you ever log it as (site, layer, browser, ip) -> success/fail, publish that histogram, it would save this sub so many arguments lol

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9nody5suox/)

Haha, it probably would.

We're halfway there. For every page we save which layer read it, and the reason if it failed. What's missing is every failed try in between. And whenever we change the browser, we change the IP too, so our data can't split the two yet.

For the histogram I'd start with our hard test sites. Once we've run your test with the second browser on the same IP, I'm happy to share what came out.

---

<a id="q-19u8wix4ym5ia"></a>
## How much more does a page cost you if it goes all the way to the visible browser vs clearing first go?

**Asker:**

Heyy..

The money side is what i want… ngl.

How much more does a page cost you if it goes all the way to the visible browser vs clearing first go? even a rough guide would be really interesting

And do you block images and fonts to save proxy GB, or does that get you noticed?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9n5gdhpaow/)

Rough guide, from a test on 9 sites:

* First go: about 1 cent of proxy traffic per page.
* Camoufox: same proxy cost, but more than twice the time and a lot more memory, because every page gets its own browser.
* Visible browser: about 3 times as long on a good day, 10 times on a bad one, and twice the proxy traffic per page that really came back.

So the money is mostly in time and failed attempts. That is also why we kicked out the visible browser last week: it was the most expensive layer and read nothing the others didn't.

Images and fonts: yes, blocking them gets you noticed. We tried it in very early tests and got blocked more often. I don't have the exact numbers from back then anymore, but a real browser that never fetches a single image just looks odd.

So we load everything and only drop the images later, when we clean the text. At about 1 cent a page, saving those GB isn't worth losing the page.

---

<a id="q-19u92n6gq97c1"></a>
## What’s your vision on Google scraping after a turbulent 2026?

**Asker:**

What’s your vision on Google scraping after a turbulent 2026?
What’s your prediction for the scraping industry as a whole in 2027?
What do you think will be the next hardest challenge?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9laqhi2q8z/)

**Google:** being blocked was the easy part. Since September, Google sends scrapers a normal-looking page with swapped results. So getting a page is no longer enough, you have to check if it's what a real user sees. I don't expect that to get easier. And I think Google will push AI Mode more and more as the default, so the classic result list will matter less anyway.

**2027:** the AI engines close up too. Grok, Perplexity and Copilot all did it within 6 months this year, with tighter bot defenses or a login wall. If ChatGPT is next, a lot of people will have to move to the API.

**Hardest challenge:** exactly that move. The API answer is not the answer a user sees. No shopping cards, no maps, no follow-up forms, and you decide yourself how many searches it runs. Guess differently than OpenAI does for its users, and you measure different answers than your customers get.

I don't have a solution for this yet. What would you prefer for an engine you can't scrape: no data at all, or API data with its limits?

---

<a id="q-19u98ifsq0rxh"></a>
## How do you decide a page is done loading when every site is different?

**Asker:**

So my little crawler keeps grabbing pages before half the stuff has shown up (very scientific fix so far: sleep 5 seconds).

How do you decide a page is done loading when every site is different?

Do you scroll, click open tabs and “load more”, or just take what is there after x seconds?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9l6ef37lgh/)

Haha, our first layer is not that far from your sleep 5. Page loaded, scroll down once, wait a short moment, take it.

The difference is what comes after: we check if there is enough text. Only pages that come back too thin get the patient version, which waits for the network to go quiet and then for real text to show up.

Don't make "network idle" a hard condition. A third of our test sites never went idle, so every attempt just sat there until the timeout.

We scroll and click the cookie banner away. We don't click tabs or "load more". Tab content is often in the HTML already, "load more" content we miss.

---

<a id="q-19u99jxpnl1t1"></a>
## If somebody was building this from scratch and could only set up two of your layers at the start, which two would you tell them to pick?

*Topics: Stealth & headless browsers*

**Asker:**

sorry if this is a beginner one Kevin!! if somebody was building this from scratch and could only set up two of your layers at the start, which two would you tell them to pick? and is there one you added later that you wish you had from day one?

idk i always think i need the whole thing before anything works haha

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9jdcb0cyu8/)

Not a beginner question at all!

1. A stealth browser behind residential proxies.
2. The exact same thing again with a fresh IP.

In a recent three week window in zued those two read every client page that actually existed. So no, you don't need the whole thing before anything works haha

You need more once you hit a really hard site. We keep one as a test, and there the first two get almost nothing. So my third layer would be Camoufox, a different browser. It's the one that gets through there.

What I wish I had from day one is boring: saving which layer read each page. That showed us that two other layers, one of them the visible browser, hadn't read a single client page in three weeks, so we deleted them last week. With Camoufox in the chain, our last test still got 25 of 25 pages, including hard sites that aren't our clients.

---

<a id="q-19u9bjvsfbjoj"></a>
## Can you tell before you crawl whether a site is going to be easy or hard?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

every time we sign a new client the first thing my boss asks is how long until their site data is ready,and I never have a real answer.

can you tell before you crawl whether a site is going to be easy or hard? and what do the hard ones have in common, a certain bot protection, a certain CMS, or something else? like country??

TIA

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9jqlut9ug4/)

Not reliably from the outside. I'd crawl 5 to 10 pages of different types first. That takes a minute or two and gives your boss a real answer.

The name of the bot protection tells you less than you'd think. One client site on Akamai: 50 of 50 pages on the first try. One of the toughest sites we know is also on Akamai, and it refuses our first layer almost every time. We see the same with Cloudflare: for some clients we have access to the settings, and there are huge differences from one to the next. What matters is how strict the site has set it.

Country: yes, that one matters. We know from clients that they block crawlers from outside their own country. So we use a proxy in the client's country, and the browser's language and timezone match it. It's all about the fingerprint: a German IP with an English browser on US time looks odd.

CMS: no pattern I could back with data.

How long it takes really depends on how you crawl. A plain HTTP crawl can get you thousands of pages in a minute, if the site lets you. With a full browser it's a matter of seconds per page, so a normal site is done in minutes. Hard pages take a few times longer, because they need more attempts.

For zued we need the browser version. But for agency clients where the HTTP version is enough and we're allowlisted, we use an approach similar to OpenSpider (openspider.de). It's free and open source, so I recommend looking into that.

**Asker:**

Thank you, this gives me something concrete to tell him next kickoff instead of shrugging and hoping.

If I block out 10-15 minutes for a 5-10 page probe, that's basically my "reality check" window,right?

Do you log those first attempts per domain somewhere, or is it more ad-hoc for each new client?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9o09y3z6n8/)

Exactly, 10 to 15 minutes is plenty. Just mix the page types: homepage, category, product, blog post. And if a lot depends on it, run it again another day. We had a client site where almost every page failed on the first try, and a week later all of them went through.

In zued it's logged automatically. For every page we save which layer read it, and if it failed, why. In the agency most crawls are one-off projects for a very specific task, so there's not much to log. But if we crawl different pages regularly, we log it there too.

Even a simple sheet helps: domain, date, pages tried, pages that came back, what blocked you. After ten clients you have your own numbers for your boss.

---

<a id="q-19u9ej48hiwrl"></a>
## If I am understanding chunking right, and what handles each part, a library, your own rules or a model?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

Thank you kevin-ki for joining. I like what you are doing with zued.

So we feed our help articles into a support bot, and cookie banners and menu text kept ending up in its answers.

What do you strip out before chunking.. if I am understanding chunking right, and what handles each part, a library, your own rules or a model? And has your cleaner ever thrown away the actual important bit? that happened to us once, pretty annoying, right?

So, basically the cleaning steps before chunking, the tool behind each, and real content the cleaner has wrongly removed.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9j5qfq4u3l/)

Thank you! And yes, you understand chunking right.

We clean before chunking, in two steps:

1. Our own rules, with BeautifulSoup, drop scripts, styles, nav, footer, menus and sidebars, plus anything with cookie, consent or gdpr in its class or id.
2. Crawl4AI turns what's left into Markdown.

No model in there, because in zued we need the exact document. If a model rewrites one sentence, we'd compare the AI answers with text that isn't on the client's page, and report changes that never happened.

**For your support bot** it can make sense to clean with a model. You need clean answers, and nobody checks if every word matches the original page. I'd let it decide which blocks to drop and keep the rest of the text untouched, so it can't invent anything in your help articles. And keep the raw HTML, then you can fix a bad cleaning without crawling again.

Back to zued: after the cleaning we chunk by tokens. From our own research we know that ChatGPT reads pages in passages too, and published tests show Gemini goes even smaller and picks single sentences. So zued wants to look at a page in a similar way. That lets us match a prompt to the right chunk and compare the client's text with the AI answer to that same prompt. For a support bot you don't need to copy that part.

And yes, it has thrown away the important bit. We dropped the whole header element, and 10 of 390 pages had their H1 in there. An "overlay removal" option also once ate about 99% of the text on some pages.

For your bot: check if your cookie rule is case sensitive. Ours was, missed Cookiebot, and a 2,350 word cookie declaration ended up in the content.

---

<a id="q-19u94nt6q6cmd"></a>
## These are your clients' own sites, so do you ever just ask them to allowlist the crawler?

*Topics: Scraping businesses, careers & the market*

**Asker:**

These are your clients' own sites, so do you ever just ask them to allowlist the crawler?
Is that a realistic ask, or does it die somewhere between marketing and whoever runs the hosting?
Not sure if that makes sense, but it seems like the cheapest layer of all.

**Asker:**

Have you found a client blocking AI crawlers without knowing it?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9j7wb6xaw5/)

Yes. In most cases it's not the whole crawler though. We find that they block elements that should be accessible.

Whether they also block crawlers they shouldn't is part of a log file analysis. There you see which AI crawlers really came by and what answer they got.

For a quick first hint, zued requests the same page as a normal browser and as the AI crawlers. On one site the browser got through and all 10 AI crawlers were blocked. But big CDNs verify the real GPTBot by its IP, so the logs are the proof.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9j78qwwnl0/)

Makes total sense. Allowlisting is the cheapest layer of all, and if you can get it, you should do it.

In the agency we do this with bigger clients. Some of them already have an allowlist for specific user agents, then we just use that. Or they allowlist our server IP.

But you guessed right where it dies. From agency work we know it can be hard to get through IT. So we decided not to require it for zued. Clients should see results directly, without waiting for a ticket in somebody else's queue.

---

<a id="q-19u9h9n8ex8ir"></a>
## Zued runs each prompt 10 times and re-checks weekly, so when something moves, how do you decide whether it is a real change to tell a…

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

I mean, the search engines/LLMs  can answer differently on Tuesday than they did on Monday. zued runs each prompt 10 times and re-checks weekly, so when something moves, how do you decide whether it is a real change to tell a client about or just noise?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9ligqmmvkw/)

That's why we ask 10 times. One answer tells you nothing, 10 give you a number you can rely on.

What changes between the runs is mostly which brands get mentioned and which pages get cited. So that's what we count over all 10. The angle of the answer stays pretty much the same. That's why we only compare the client's page with one random answer out of the 10.

How much of a move is noise? We tested that with ChatGPT in October: 60 prompts, two rounds of 10 runs on the same day. In 92% of cases a brand's count moved by 2 or less out of 10. 4 or more only happened in about 3%. So going from 4 of 10 to 5 of 10 is nothing, going from 1 to 8 is real.

In zued every rate gets a confidence range. If last week's number is still inside it, we don't show it as a change. And before I'd tell a client it's a trend, I want to see it hold for more than one week.

---

<a id="q-19u9ipayoomed"></a>
## For anyone who has not come across you yet, can you give us a quick intro: what noord and zued do, and where the crawling fits in?

*Topics: Stealth & headless browsers*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9ipayoomed/)

Hey Kevin, welcome to r/WebScrapingInsider! Great to have you here.

For anyone who has not come across you yet, can you give us a quick intro: what noord and zued do, and where the crawling fits in?

You mention chunking a lot, and plenty of people here will not have met the term. Can you explain to our community what chunking is in web scraping, and why a crawl needs it?

I know you have already told me before but to set the scene, could you walk us through one URL, from the moment it joins the queue to the chunks you end up with. Which parts run for every page, and which only kick in when something fails?

Ian

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9j0bzyf5gi/)

Hey Ian, thanks for having me!

noord is an agency for answer engine optimization: we help B2B and e-commerce brands show up in the answers of ChatGPT, Gemini and co. zued is the tool we built for it. Every week it asks the AI engines the questions a brand's customers ask, and compares the answers with the brand's own pages. For that we need the pages exactly as they are, so everything starts with the crawl.

**Chunking** means cutting a page into smaller passages, so each one covers one thing.

We do it because the AI engines do it. When ChatGPT searches the web, it cuts the pages it finds into passages and scores each one against the question. The best passage decides how well the whole page scores.

So we cut our clients' pages in a similar way. Then we can take a question, find the passage that should answer it, and check how well it holds up against what the AI engines really answer. If somebody asks about the price, we look at the pricing passage and leave the other 3,000 words out.

**One URL, start to end. This runs for every page:**

1. A stealth browser (CloakBrowser) opens it through a residential IP in the site's country, closes the cookie banner, scrolls down and waits a moment.
2. We check if we really got the page, or a block page, or half of it.
3. We clean it (menu, footer and cookie texts go out), turn it into Markdown and cut it into chunks.
4. Each chunk gets matched with the questions it could answer.

This only runs when step 2 says no:

1. Same browser, fresh IP.
2. Camoufox, a different browser with its own IP, if the site refused us.
3. CloakBrowser again, with a new IP on every visit.
4. For pages that are just slow: one patient read with a lot more waiting time, then Camoufox again.
5. Still nothing: we leave the site alone and try again later.

Small update to the intro post: the visible browser at the end is gone since last week. It didn't read anything the other layers couldn't.

Most pages never see the second list. In zued's last measured three weeks, 97% were done after the first try.

---

<a id="q-19u9je0p1o2g3"></a>
## Does the setup decide escalation per target or based on the failure rate per request?

*Topics: Scaling & infrastructure, Stealth & headless browsers, Residential, ISP & mobile proxies*

**Asker:**

From r/ProxyEngineering/ :

1. Before any of the proxy layers get involved, I’d want to know how much of the crawl is discovery versus fetching. On a few sites I’ve worked with, most of the blocked requests came from link-walking nav menus when the sitemap already listed the same URLs in one request. Checking sitemap coverage and robots.txt crawl-delay before escalating can cut how many requests a block-prone site ever sees.

**Asker:**

2. The word that stands out to me in the title is “layered.” In my experience the layers that matter are usually proxy tier escalation (datacenter first, residential only for hosts that block it, mobile for the stubborn ones) and per-domain backoff, more than the chunking itself. Curious whether the setup decides escalation per target or based on the failure rate per request.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9kf13c47l1/)

Neither, it's per page. Each URL starts on the first layer and only moves up if its own read failed. There is no failure rate that moves a whole domain. The one thing we do per host: if a page used up all its retries, the other pages of that host get fewer.

Some sites let the first pages through and block you later. We don't pin those to a heavier layer either, because the block can be gone by the next crawl. One client site refused our first layer on 16 of 17 pages. A fresh IP got all 16, and a week later all 17 went through on the first try. For a crawl with thousands of pages I'd switch to the layer that works in the middle of the crawl, and start at the bottom again next time.

We also escalate the other way around from you. The proxy stays residential from the start, and what changes is the IP first and then the browser. At our volume that's about 1 cent per page, so a datacenter tier wouldn't save much. With a lot more pages I'd look at your order again.

**Asker:**

3. how do you handle state and session persistence when escalating between different browser engines? seems like switching fingerprints mid-session on the same target would trigger more behavioural flags than just rotating the IP.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9kfg1ypzs4/)

We don't carry anything over. When a page moves up a layer, it starts as a completely new visitor: new browser, no cookies, new IP. So the site never sees one session that suddenly changes its fingerprint.

Within a visit on the harder layers it's the opposite, there the IP and the browser stay the same until the page is read. Some sites refuse the first request of a new session and let the same session in on a reload, so switching too early would cost you the page.

**Asker:**

4. How do you decide a page “failed”? Hard blocks are easy but what about the 200s that come back with a stripped page of half the content missing? What about those?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9kv88yhl5t/)

A page failed when we can't trust the text, no matter what the status code says.

For half pages we compare with last week. If the word count suddenly jumps or drops a lot, we load the page again. Same result twice: the page really changed. Two different results: one of them is broken, so we keep last week's version and try again later.

And the shorter one isn't always the broken one. One client page went back and forth between 2,800 and 5,000 words, week after week. The long version was wrong, a cookie text had slipped into the content.

The weak spot is the first crawl, because there is no last week yet. We're building one more check for that right now. A model reads every page anyway to understand what it's about, so it will also tell us if this is the real page or just an error or "please wait" page. A half page that looks normal can still slip through.

**Asker:**

5. The chunking half of the title is the part I’d want more detail on. When I did something similar for a docs-site index, splitting by fixed token windows meant one small upstream edit shifted every chunk after it, so the re-crawl diff looked like a full rewrite and we re-embedded far more than we needed. Splitting on heading boundaries and checking Last-Modified or ETag before refetching cut our refresh volume a lot, and that saved more requests than any proxy tuning did.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9kvxpcqjxd/)

Same lesson here. We split at the headings, and tokens are only the upper limit for long sections. So a small edit stays in its own section.

Before we chunk anything, we compare the cleaned text of the page with last week's. Nothing changed means no new chunks and no new embeddings. If something changed, we redo that one page.

We compare the cleaned text because the raw HTML changes on every request. Last-Modified and ETag we don't use: we want to see the rendered page every week anyway, also to know if it still loads. For a docs index I'd do it exactly like you.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9k826ts6zo/)

In zued it's all fetching. The client picks the pages that matter, so we start with a fixed list of URLs and don't walk any links. That keeps it at a small number of requests per site and week.

In our day to day work we have fewer and fewer discovery crawls to do in general. When we do a full site crawl, I'm with you: sitemap first, and only walk links to find what the sitemap is missing. In the agency we do those with plain HTTP requests where the client has allowlisted us. No browser, no proxy layers, just fast. OpenSpider (openspider.de) works in a similar way: it takes a sitemap or a URL list, or walks the links, and only renders JavaScript if you turn that on.

---

<a id="q-19u9jn0kv7bz6"></a>
## Do you also log the case where the crawler gets nothing, not just less?

**Asker:**

From LinkedIn - Vladimir Fedorov - Co-founder & CTO @ ShelfSignal

Two views is the right check. When we ran ours on our own site, the problem wasn’t JavaScript: in one run an assistant couldn’t open the site at all, then described companies with similar names.

Do you also log the case where the crawler gets nothing, not just less?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9lqv9xwrc0/)

Yes, and we treat it as its own case. If we get nothing, we save the reason: refused, gone, redirected, too little text or not reachable. "The site said no" and "our proxy failed" are two different things, otherwise you'd send the client looking for a problem they don't have.

We also request the page as the AI crawlers, next to a normal browser. If the browser gets in and they don't, the client sees that.

Your example with the similar names is a good one. From the outside it looks like a content problem, and the real reason is that nobody could open the page.

---

<a id="q-19u9lr041tyzl"></a>
## How much of this is generic and how much is tuned per site?

**Asker:**

How much of this is generic and how much is tuned per site?

With thousands of different sites I assume some need their own rules? Roughly how many?

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9n3uluzl2c/)

In zued: zero. There's not a single rule in the crawler for one specific site. Every site goes through the same layers, and the only things that change are the country and the language.

What we do have is rules for tools that thousands of sites share, like the big cookie banners. Handle one of them once and it works everywhere.

When a site fails, I don't want to write a fix for that site. I want to know what's missing in the chain, because the next site will have the same problem. That's how Camoufox got in: one really tough site, and now every site can use it.

In the agency it's different. Those are mostly one-off projects with a very specific task, so there we do write things just for that one site

---

<a id="q-19u9nuog2ukx0"></a>
## Out of every 1,000 pages, how many clear on the first CloakBrowser go, and how many need a later layer?

*Topics: Stealth & headless browsers*

**Asker:**

hi u/kevin-ki, heres thing I keep wondering after your 97% on the first try: out of every 1,000 pages, how many clear on the first CloakBrowser go, and how many only get through on 1) the fresh IP, 2. Camoufox, 3) the second CloakBrowser turn, or the last patient retries? And how many never make it at all.

Even a rough split would help, because each layer is cost line somebody has to justify in a report.

Then my usual hobby question, I ask this every time. I saw cloakbrowser, camoufox, crawl4aI, Beautifulsoup and Openspider in your earlier answers , and Rust browsers like Obscura keep showing up in 2026 repo lists, so just curious what sits next to them. **What small tools or hacks quietly became part of your daily workflow lately?**

1. a repo or extension, 2. a debugging trick, or - a bookmarklet, anything really, doesnt have to be scraping. Did any of it make a difference in the numbers, like faster debugging or fewer failed pages?

Thankyou r/WebScrapingInsider for organising this AMA.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9o43b0gx28/)

**The split:** for client pages it's almost all first layer. Nearly everything that's left only needs a fresh IP. Camoufox and the layers after it hardly ever run there, they are for the really hard sites. And what never makes it is mostly pages that don't exist anymore.

For the report that's actually good news: a layer that doesn't run costs nothing. You only pay for the heavy ones on the pages that need them.

**Obscura:** we tested it in November. It ignored the proxy we set per page and went out with our server's IP, without any error. We need every crawl to come from the client's country, so it was out. That was version 0.2.6, maybe it's fixed by now.

**Debugging trick:** exactly because of that, check which IP you really come out of and which browser really opened the page. Both can go wrong without any error message.

**Daily workflow:** Claude Code in Orca, so several agents can work in parallel, each in its own copy of the code. And Beads, a small issue tracker the agents read and write themselves, so they don't do the same work twice. I don't have a number for it, but I wouldn't want to go back.

---

<a id="q-19u70qzzi5en9"></a>
## The design choice I keep poking at is that every page starts on a stealth browser behind residential proxies.

*Topics: Stealth & headless browsers*

**Asker:**

The design choice I keep poking at is that every page starts on a stealth browser behind residential proxies. And that is a pricey first move.... well, maybe not at your volume.

**Asker:**

Why not try plain HTTP first and climb from there?

And if page volume went up tenfold, would the first layer still look the same? I can think of reasons (rendered text for the chunks, one code path) but I would like yours, ranked.

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9n8ixzwb4x/)

Fair poke! If you only want the content, plain HTTP is fine in most cases, and it's definitely faster and cheaper. We use it ourselves for scraping jobs in the agency.

zued needs something else. Ranked:

1. We want three versions of every page: what a real visitor sees, what an agent without JavaScript sees, and what a browser agent sees. One browser read gives us all three. HTTP only gives us the second.
2. It runs automatically, every week, with nobody watching. So it has to be bulletproof. On 9 tougher test sites, plain HTTP from our server was refused by 8.
3. One path keeps the weeks comparable. If the method changes, the text changes, and it looks like the client edited the page.

Ten times the volume: still a browser first. I'd test dropping the proxy for easy sites before I'd drop the browser.

---

<a id="q-19u9kl9hn8l0g"></a>
## One guest here a few weeks back said the public builds of CloakBrowser and Camoufox didnt hold up for them, and now CloakBrowser wants a…

*Topics: Stealth & headless browsers*

**Asker:**

ok this one is killing me!!! one guest here a few weeks back said the public builds of CloakBrowser and Camoufox didnt hold up for them, and now CloakBrowser wants a license key AND Camoufox just got renamed Camoucat??

do you run free or paid builds, how do you pin versions, and what did the last upgrade break? pls tell me its manageable

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9l52my4tb7/)

Haha, it's manageable, I promise.

**Builds:** CloakBrowser paid, Camoufox the free open source one. For our sites both hold up.

**Pins:** exact versions, never "latest". Camoufox gets its own Python environment, because it needs a different Playwright version. Installed next to our other browser, it broke that one. The rename to Camoucat doesn't change anything for us today. We stay on our pinned version and switch once we've tested the new package.

**What broke:** exactly that license key. An automatic update put the new CloakBrowser version on our staging server overnight, and staging had no key. The nasty part: nothing crashed. The crawler quietly fell back to a normal browser, and our test still passed. Production never got that version.

So now the test also checks which browser really opened the page. That's the one thing I'd copy.

**Asker:**

yesss ok but which of the two needed more babysitting this year, and why??

**Kevin Kirchhoff (noord)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9lphj6pbad/)

CloakBrowser, clearly. But it's not really a fair fight: it opens every single page, so every little problem shows up there first. And Camoufox only joined in November.

With CloakBrowser most of it wasn't even about the websites. It was everything around it: license, updates, two crawlers unpacking the same new version at the same time and one deleting it while the other was starting it.

Camoufox needed its babysitting in the first two days. We shared one browser between several pages, and a really tough site kept giving us its waiting page. Since every page gets its own browser, it's been pretty quiet.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Thursday, December 17, at 4:00 PM CET][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u2gl822l201/)
- Looking forward to this one. · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u2k9x45ftd0/)
- Avengers premiere today / attend AMA? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u99x3mfbof7/)
- What is actually different the second time, new IP, new fingerprint seed, headed, longer waits, or just time passing? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/comment/19u9o2nk0g6zo/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Kevin Kirchhoff (noord), Web Scraping Insider AMA #19: "Layered Scraping: How We Crawl and Chunk Thousands of Websites at Scale Without Getting Blocked with Kevin Kirchhoff of noord" (r/WebScrapingInsider, 2026-12-14). https://www.reddit.com/r/WebScrapingInsider/comments/1yjyan4/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
