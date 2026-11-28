---
ama: 13
title: Bypassing DataDome, Akamai, Incapsula and Kasada with Patrick van den Bosch
  of Hyper Solutions
guests:
- reddit: justhyped_dev
  name: Patrick van den Bosch
  company: Hyper Solutions
  role: Founder
date: '2026-10-16'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/
article: https://scrapeops.io/blog/bypassing-datadome-akamai-incapsula-kasada/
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
questions_answered: 28
---

# AMA #13: Bypassing DataDome, Akamai, Incapsula and Kasada with Patrick van den Bosch of Hyper Solutions

**Guests:** Patrick van den Bosch (Founder, Hyper Solutions)  
**Date:** 2026-10-16 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Cloudflare](../topics/cloudflare.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Legal & compliance](../topics/legal-and-compliance.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/bypassing-datadome-akamai-incapsula-kasada/). This file is the cleaned source transcript.

**Credit:** answers by Patrick van den Bosch (Hyper Solutions), from **Web Scraping Insider AMA #13** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [For a tiny NGO crawler, is that a real path to being let in, or is it designed for big AI companies with legal teams?](#q-pggsh3r)
2. [Could you walk through how you approach reverse engineering an unfamiliar anti-bot, without revealing a working bypass?](#q-pgxam5l)
3. [Instead of fighting them, how often does asking the site owner for an allowlist, API access or verified status actually work?](#q-pgguhn2)
4. [Thinking about a data product where the data is hard to get because it sits behind one of these four, so the difficulty is the… Is that a real moat?](#q-pgn5wz3)
5. [Over the next 12 months, what are the three most likely reasons a working setup goes dark for days, in order of likelihood?](#q-pgn8777)
6. [For someone starting today, which of those is a waste of time against Akamai or DataDome, and what's the one thing the tutorials never…](#q-pguq6dv)
7. [I live in browsers all day, so: if these systems are checking whether you're running a legitimate browser, how can you satisfy those checks…](#q-pgx3tcb)
8. [Say you've built a reliable solution for one Akamai-protected website. How much of that work carries over to another site using Akamai?](#q-pgxpned)
9. [When a stable scraper suddenly starts failing, how do you distinguish a vendor-wide update from one site tightening its settings or your…](#q-pgy0rlr)
10. [Interesting that you're covering several systems at once.](#q-pgntlv9)
11. [Have you encountered anything similar on your end?](#q-pgoal7v)
12. [How far could something like that realistically get with a modern anti-bot: understanding the scripts, building an initial implementation…](#q-pgyvvtw)
13. [How do you stay ahead of vendor updates when they push changes that break your bypasses, especially as more vendors are starting to use…](#q-pgyx3nj)
14. [Incapsula and kasada difficult in different ways?](#q-ph1sgw1)
15. [What is a common belief about anti-bot systems that you think leads developers badly astray?](#q-ph1wr88)
16. [Can one solve establish a session that supports lots of data requests, or do some targets require fresh work on almost every request?](#q-ph1yhrw)
17. [Before spending a week reverse engineering a protection, what's the smallest investigation that tells you whether it's promising?](#q-ph20odh)
18. [Do you think every client-side anti-bot protection is bypassable in principle, or are there checks that genuinely force you back to a real…](#q-ph24emq)
19. [Is there a similar trap with browserless bypasses, where optimising too closely for one observed setup makes the solution brittle?](#q-ph26bkf)
20. [Can a widely used solver develop its own detectable fingerprint?](#q-ph2a8d6)
21. [How do you reverse JS VMs that has integrity checks?](#q-ph2nrdk)
22. [One thing I would personally love to hear about whenever you get to it: what has changed the most in the last year or so, and what do…](#q-ph2nulf)
23. [I have a workflow question 🙂 Like for a difficultt protected website, you can use an unblocker that returns the HTML, a managed browser, a…](#q-ph2rq87)
24. [Do you need to understand an entire anti-bot script to build a reliable solution, or is identifying a few critical parts often enough?](#q-ph2siiy)
25. [What does it actually look like for a bypass?](#q-ph2wevg)
26. [Is it mainly success rate and response codes, or things like session lifetime, how many requests a cookie survives, latency, challenge…](#q-ph2xlwt)
27. [How do you decide on which key, values in headers to keep, if we aren't using a browser user agent should we omit some keys, is it decided…](#q-ph2xvoj)
28. [DataDome, because of their flow detection, explained in another reply.](#q-ph2y4qr)

---

<a id="q-pggsh3r"></a>
## For a tiny NGO crawler, is that a real path to being let in, or is it designed for big AI companies with legal teams?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Cloudflare, Legal & compliance*

**Asker:**

Signed bots (Web Bot Auth) are starting to be supported by Akamai, DataDome and Cloudflare. For a tiny NGO crawler, is that a real path to being let in, or is it designed for big AI companies with legal teams? Who decides who gets verified?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2m5nl/)

I am not that deep into Web Bot Auth but I'll comment from what I do know:

Web Bot Auth is just a message signature that gets sent with the request. You can easily implement this yourself, but it only solves identity, not permission.

The vendor now knows who you are, and they can decide whether to block you or not. It's definitely worth a shot, but keep in mind that the site can still deny you access even if you've identified yourself.

**Asker:**

If you ever see real-world cases where signed bots are granted friendlier rate limits or special policies, please come back here, I would love to hear about them. We don't get much of AMAs from people like you. THANKS.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2ydwz/)

Will do!

---

<a id="q-pgxam5l"></a>
## Could you walk through how you approach reverse engineering an unfamiliar anti-bot, without revealing a working bypass?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Thank you so much for doing this. 🙏 You Rock! 🤟

Could you walk through how you approach reverse engineering an unfamiliar anti-bot, without revealing a working bypass?

I'm really interested in the investigation itself: where you start, which tools you use, and what usually takes the most time.

Are we generally talking days, weeks, or longer to get something reliable?
What makes that timeline vary so much?

Thanks again!

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2pqfy/)

Our usual workflow is like this:

1. **Observe before reading code.** Record a clean browser session and map which requests set which cookies/tokens, and which requests depend on them. You want the dependency chain before you open a single script.
2. **Find what's actually enforced.** Strip things away and see what breaks. A lot of collected data turns out not to matter on a given site; some matters a lot.
3. **Then the script.** Modern sensor scripts are obfuscated, and some run their own bytecode VM. Most of the time goes into deobfuscation and tooling (AST transforms, sometimes writing a disassembler for the VM) so the script becomes readable at all, and into building that so it survives the next build, not just today's.
4. **Validate against real traffic,** diff your output against the browser until there is no diff, then run it at volume, because some checks only show up statistically.

We usually write decrypters for browser payloads before writing our own generator. This gives us context about what our browser sends, and makes writing the generator easier.

Regarding the time it takes, it really depends on the complexity of the antibot. We have a lot of internal tooling that helps us speed up the process, and some tedious tasks can now be offloaded to LLMs which speeds it up a lot too.

Most of the time is usually spent testing, understanding how the antibot updates and how to maintain it at scale.

**Asker:**

Thanks a ton for this breakdown.

I've mostly approached scraping problems by jumping into the JS, and your order makes it obvious why thats backwards: if I dont even know which requests depend on which cookies or tokens, I'm just getting lost in obfuscation for no reason.

The idea of explicitly mapping the dependency chain first feels like something I can apply even on much simpler targets.

Can't imagine how you balance building something that survives the next build with not overengineering. When you talk about writing your own decrypters and disassemblers, are you usually aiming for a generic tool that works across many targets from the same vendor, or is it mostly bespoke per site/version and you just accept that as part of the cost?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2x80l/)

The decrypters and decompilers are always site-agnostic, a vendor ships the same logic to all sites.

---

<a id="q-pgguhn2"></a>
## Instead of fighting them, how often does asking the site owner for an allowlist, API access or verified status actually work?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

We pull data from vendor portals that sit behind these systems for our support tools.

Instead of fighting them, how often does asking the site owner for an allowlist, API access or verified status actually work?

Can someone approach it like that, how long does it take, and is it easier than engineering around it?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2mnyz/)

Most sites protected by Akamai, Datadome, Incapsula or Kasada are already aware that they have a bot issue. They also have the budget to combat it; these vendors are not cheap.

Big companies like this are usually hard to get in contact with and ask for whitelists. While we do have clients with direct access to some of the sites they need data from, it's a lengthy process and only really works if you're an established company yourself.

**Asker:**

we are often the "small vendor" pulling data from much bigger portals, so sounds like the realistic play is: ship something resilient around the anti-bot, and quietly work on relationships in the background instead of promising an allowlist timeline.

If you had to ballpark, are we talking months or "could easily slip into a year+" for those rare approvals?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2xegb/)

Yeah that's the right play!

It depends on how well connected you are. If you can get yourself in a room with the right people, it could speed up the process a lot. Big companies require a lot of back and forth before something happens, I wouldn't rule out a year or more for some.

---

<a id="q-pgn5wz3"></a>
## Thinking about a data product where the data is hard to get because it sits behind one of these four, so the difficulty is the… Is that a real moat?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, CAPTCHAs, AI agents, LLMs & AI-powered scraping*

**Asker:**

Hi Patrick.. thinking about a data product where the data is hard to get because it sits behind one of these four, so the difficulty is the moat. Is that a real moat? How long before a competitor with a solver API has the same data, and which of the four keeps people out the longest in your experience? Thanks for joining AMA.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2n8hr/)

The difficulty of access is a weak moat, and it's becoming weaker.

The engineering barrier has dropped significantly. We published a demo in which Claude Code built a full, request-based scraper for Etihad (Incapsula reese84 with PoW and a seven-request flow) from a single prompt in approximately 16 minutes with no human edits whatsoever: hypersolutions.co/blog/claude-code-plugin-ai-scraping. Anyone with a solver API and a few hours to spare can obtain data from most targets.

What actually stays defensible?

1. **Reliability over time**. Getting data once is easy; getting it every hour for a year, through script updates, Chrome releases, and proxy changes, is the real challenge.
2. **Coverage and history**. A competitor can only scrape data from today, not from the last two years.
3. **It's what you do with it that matters**. This involves cleaning, matching and normalising data from different sources, as well as creating the final product.

Which vendor keeps people out for the longest time? DataDome. Writing request-based scrapers is a tedious process, and DataDome is really good at detecting small inconsistencies in your request flow and headers. These are hard to debug, and will only get you a 403 error on the actual protected endpoint. The mistake could be in any of the five to 10+ requests that happened before the protected request.

**Asker:**

Ah, the coverage/history thingy feels like the most realistic moat for solo builders like me. Do you usually start storing absolutely everything from day one (even pre-MRR), or do you wait for some traction before paying the bill for long-term storage on high-volume targets? Thank you for your answer above.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2xkhw/)

We don't scrape at scale ourselves. However, storing data is cheap nowadays so you might as well store it from the start, depending on how useful historical data is in your context / use case.

---

<a id="q-pgn8777"></a>
## Over the next 12 months, what are the three most likely reasons a working setup goes dark for days, in order of likelihood?

*Topics: TLS, HTTP/2 & browser fingerprinting, Choosing & benchmarking proxy providers*

**Asker:**

I need a risk register line for a product that depends on protected data.. Over the next 12 months, what are the three most likely reasons a working setup goes dark for days, in order of likelihood? A vendor change, a browser or platform change (Chrome reshuffling TLS extensions in 2023 broke a lot of people), a proxy supply shock (IPIDEA going down in January), something else?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2o2na/)

Regarding your vendor changes, it depends on what you use to bypass the vendors. At Hyper Solutions we update same day and often even same hour. If you are maintaining a vendor bypass yourself, or using a provider with a slower update timeline, it can block you a lot.

My order of likelihood:

1. Not keeping up to date with chrome releases. For example using an old User-Agent that no real user is on anymore. Or not keeping up to date with header changes, like the `priority` header a that was added a while ago or the `image/jxl` that was added to the `accept` header for normal resources in Chrome V155.
2. Mismatch between TLS and Chrome version, as you mentioned in 2023 with the reshuffling of TLS extension order. We still see this mistake being made sometimes because randomizing the order is an opt-in feature in most TLS clients, you can select the ClientHello without enabling random TLS extension order.
3. Saturating a proxy pool. Believe it or not, but especially on sites that only have traffic from small countries (think a Japanese airline for example), you can actually saturate a proxy provider's pool for that specific country if you must use that country to connect to the site. This depends on your scale though. And this is usually a gradual degradation, while chrome / TLS mismatches would be instant.

**Early warning vs overnight:** Chrome = calendar warning. Proxies = metric warning (if you're watching per-provider success rates). Vendor/site config = overnight.

---

<a id="q-pguq6dv"></a>
## For someone starting today, which of those is a waste of time against Akamai or DataDome, and what's the one thing the tutorials never…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hi Patrick, thanks for doing this!

Pretty much every tutorial I find says the same things: change the User-Agent, add more headers, rotate proxies, maybe use a stealth plugin.

For someone starting today, which of those is a waste of time against Akamai or DataDome, and what's the one thing the tutorials never mention that actually decides whether a request gets through?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2oy91/)

Against Akamai or DataDome:

* **Changing the User-Agent:** mostly useless on its own. Header order and the TLS handshake identify your client regardless of what the UA says. If you change the UA, `sec-ch-ua` and `sec-ch-ua-platform` must match it exactly, or you've made things worse. You want to look like a real human, which almost always have Chrome on auto-update, so rotating between older User-Agent versions does more harm than good.
* **Adding more headers:** often actively harmful. Copying headers from DevTools gives you alphabetised, normalised headers (and "Disable cache" adds two headers real users never send). Adding client hints the site didn't ask for is one of the top DataDome block causes. The fix is never "more headers", it's the *right* headers in the *right order*.
* **Rotating proxies:** wrong when done per request. Anything that generates a payload or cookie is tied to an IP. Use sticky sessions and rotate between sessions.
* **Stealth plugins:** they patch the obvious JS leaks, but they're playing catch-up against vendors whose whole job is finding the next leak.

Tutorials rarely mention TLS fingerprinting and header order of your client, while it's the first thing these vendors check for. It'll get you blocked before you could even send the sensor data or solve the interstitial challenge.

We are primarily focused on request based solutions. Browsers is a different story, and even the commercial (paid) stealth browsers struggle a lot with Akamai and DataDome on some sites.

For more info: <https://hypersolutions.co/blog/bypass-akamai-without-headless-browser> and <https://hypersolutions.co/blog/bypass-datadome-without-headless-browser>

---

<a id="q-pgx3tcb"></a>
## I live in browsers all day, so: if these systems are checking whether you're running a legitimate browser, how can you satisfy those checks…

*Topics: Stealth & headless browsers, Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hello Patrick. The "without a browser" part is what interests me most. I live in browsers all day, so: if these systems are checking whether you're running a legitimate browser, how can you satisfy those checks without one? At a conceptual level, are you reproducing browser behaviour, generating the outputs the anti-bot expects, or running selected parts of its code?

And do you still use browsers during research and testing?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2p7dz/)

Conceptually: generating the outputs the anti-bot expects. We don't sandbox or use browsers while generating the payloads.

A headless browser runs the vendor's script and produces the right data as a side effect. A request-based setup skips running it and produces the data the script *would* have produced, for a specific, consistent device profile. Since the server can only judge what you send it, if every value you send is what a real Chrome on a real device would send, there's nothing left to tell you apart.

That requires understanding what the script collects and how it encodes it, so you're always working from the exact script bytes the page served, because those change constantly (DataDome ships daily builds). Some pieces, like proof-of-work challenges, are just computation and get computed rather than modelled.

And yes, browsers are a big part of research. A clean Chrome profile recorded through a proxy (we use powhttp) is the ground truth for everything: header order, TLS, the request sequence. Browsers also remain the right tool for some jobs: long-lived logged-in sessions and very state-heavy flows.

**Asker:**

Using a clean Chrome trace as the reference for header order, TLS, and sequence lines up with how I treat Playwright traces for flaky test debugging.

Do you see more real-world breakage from protocol/fingerprint drift (Chrome, HTTP/2, proxies) or from the vendors changing what their scripts collect and encode? Trying to prioritise what to monitor first.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph337dd/)

Well we see both. But a vendor update is something we handle internally. The most common problems are coming from fingerprint drift and mistakes in the request-based flows.

Unless you've REd the scripts yourself, the vendor changes can't be monitored easily.

---

<a id="q-pgxpned"></a>
## Say you've built a reliable solution for one Akamai-protected website. How much of that work carries over to another site using Akamai?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Say you've built a reliable solution for one Akamai-protected website. How much of that work carries over to another site using Akamai?

Asking because we monitor many different retailers.

I'm trying to understand how much is solving the vendor's underlying system versus dealing with individual versions, configurations and site-specific protections.

When does a second domain become essentially a new investigation?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2pxg1/)

What carries over: the vendor's system. Same sensor format, same cookie mechanics (`_abck`, `bm_sz`), same challenge types. If your solution generates valid sensor data for one Akamai site, the core works on others.

What's per-site:

* **Which challenges are enforced.** Many sites run sensor + SBSD, some add sec-cpt (which has three providers: crypto, behavioral, adaptive), some have pixel. And pixel script being present doesn't mean pixel is enforced.
* **Flow details:** some sites don't use the `~0~` indicator in `_abck`, some invalidate the cookie after N requests, some after specific protected actions.
* **Strictness:** IP reputation thresholds and how aggressively a session gets re-challenged.
* **The site's own stuff** layered on top (custom tokens, other vendors on the API, e.g. Etihad had Akamai on the site and Incapsula reese84 on the API).

When does the second domain become a new investigation? When it enforces a challenge type you haven't handled, or has its own app-level tokens.

**Asker:**

If i understand you right, i hope i did, that once you have paid the upfront tax of generating valid Akamai sensor data, new domains are cheap *until* they either introduce a challenge type you haven't implemented or bolt on their own app-level tokens. Things like stricter IP thresholds, shorter cookie lifetimes, or different `_abck` flow variants are annoying, but they're "tuning and monitoring" rather than fresh R&D.

With multi-retailer monitoring thats a big deal, because it means we can budget most new Akamai sites as incremental work, and only flag a subset as "new investigation" when we detect unfamiliar challenges or custom tokens on key flows (e.g. search, PDP, cart).

If you were in my seat, would you operationalize this with some kind of intake checklist? I'm imagining:

1) enumerate which challenges are actually enforced on critical paths,
2) test cookie behavior under normal browsing patterns (product list → PDP → add to cart),
3) look for extra tokens or second vendors on APIs. If that triage passes without surprises, we treat the site as "reuse core"; if not, we plan for deeper investigation and more fragile uptime.

Any other quick checks to add before telling stakeholders "Guys, this one is going to be expensive to keep stable"? Or we go Elons way, Add it first, then tell?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph32zx4/)

If we're talking about akamai specifically, request-based. You can generalize your handling for the challenges by using a 'middleware' in your TLS client that detects the challenge. Configure default ways to bootstrap the sensor data + sbsd solves on first page access etc.

Then most of the akamai handling is automatically sorted once you add a new site.

The rest of your check list makes sense yeah.

---

<a id="q-pgy0rlr"></a>
## When a stable scraper suddenly starts failing, how do you distinguish a vendor-wide update from one site tightening its settings or your…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

when a stable scraper suddenly starts failing, how do you distinguish a vendor-wide update from one site tightening its settings or your own sessions going bad? curious what evidence you’d want in the first bug report. a concrete example of something that looked like an anti-bot update but turned out to be an integration issue would be useful.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2qi9o/)

We have a lot of ways to differentiate between a vendor update and a site specific issue internally.

When a user comes to us, we almost always know directly if this is related to a vendor update or if it's an implementation issue on their end.

The evidence we ask from users in a support ticket is always a .HAR file that records the requests they make to the site. That's the source of truth for anything that comes after, and we can analyze it for mistakes in headers / flow.

Pretty much anything that results in a block on a protected endpoint looks like an anti-bot update from the user's perspective. Often it's an integration issue. We cover a lot of frequently made mistakes here: <https://docs.hypersolutions.co/request-based-basics/header-order#common-pitfalls-to-avoid>

---

<a id="q-pgntlv9"></a>
## Interesting that you're covering several systems at once.

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting, Residential, ISP & mobile proxies*

**Asker:**

Interesting that you're covering several systems at once. In practice, the challenge is often less about the anti-bot vendor itself and more about the combination of fingerprint, IP reputation, cookies, and session behavior. The same stack can work fine on one site and fail on another

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2o5vm/)

Agreed, and that's the core of how these systems work: they judge the whole session, not one request. The TLS fingerprint, header order, client hints, IP, cookies and the sensor payload all have to describe the same browser. One small contradiction (a UA that says Chrome 155 with `sec-ch-ua` from 154, or high-entropy client hints the site never asked for) is often enough.

That's also why "works on site A, fails on site B" with the same stack is usually configuration: site B enforces a challenge mode or a check site A leaves passive.

---

<a id="q-pgoal7v"></a>
## Have you encountered anything similar on your end?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Choosing & benchmarking proxy providers, Residential, ISP & mobile proxies*

**Asker:**

Hi Patrick, I’m reverse-engineering Akamai myself, and I’ve also tried Hyper’s Akamai solution. I wanted to ask if you’ve ever encountered a situation where the success rate drops dramatically when using proxies. Often, after running for a while, it seems like the entire proxy pool has been blacklisted, and requests start failing across the board. I’m not sure how they manage to do this, especially since direct connections can still get through without any issues.
Have you encountered anything similar on your end?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2oi5x/)

One of the reasons is listed here: <https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2o2na/>

Another reason could be that trhe pool is genuinely burned, you would have to find a better proxy provider that has a larger pool or higher quality IPs. These vendors all require high quality residential proxies, not datacenter proxies etc.

You should really verify if your flow still works on a local IP that works in browser, because we often see that Akamai specifically will take a while to cluster your traffic and then you get blocked, which is usually related to the sensors / headers / flow, not the IPs.

---

<a id="q-pgyvvtw"></a>
## How far could something like that realistically get with a modern anti-bot: understanding the scripts, building an initial implementation…

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Hey Patrick! Welcome to r/WebScrapingInsider, its great to have you with us!

I'm sure you've seen all the hype recently about REA (https://github.com/morluto/rea) It's getting a lot of attention for connecting AI agents to reverse-engineering tools. How far could something like that realistically get with a modern anti-bot: understanding the scripts, building an initial implementation, or repairing one after an update? Where would you expect it to hit a wall?

Have you guys played around with it and seen if it could be a part of your day to day workflows?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2s2c4/)

Thanks for having me!

For context, REA is an MCP server that connects an agent to Hopper/Ghidra/IDA for native code, does static analysis of JS/Electron apps (modules, imports, source maps), and can observe websites and read HAR captures. It's a good general toolbox.

Against a modern anti-bot:

* **Understanding the flow:** very good. Mapping which request sets which cookie, which script is loaded where, what the dependency chain looks like from a HAR. Agents are genuinely great at this already. Our own Claude Code plugin built a full request-based Etihad scraper (reese84 + PoW, 7 requests) from one prompt, and that's mostly this kind of work. Our plugin does this with the powhttp MCP to read requests from the wire, which is a similar approach to what REA can do on HAR captures, without having to export the HAR itself.
* **Understanding the scripts:** this is where it hits the wall. The interesting parts of these scripts are heavily obfuscated, and several vendors run their logic in a custom bytecode VM. A generic JS analyser recovers structure, not semantics: you get "there's a giant interpreter loop here", not "this opcode reads `navigator.webdriver` and mixes it into the payload". Getting through that needs purpose-built deobfuscation and a lifter for that specific VM, and the scripts are also big enough that dumping them into a context window doesn't work.
* **Initial implementation:** only as good as the understanding. And the only oracle is the server: an agent can produce something that looks right and gets a 403 with no explanation why.
* **Repairing after an update:** this is where agents are most useful, *if* you already have the deobfuscated baseline. Diffing two deobfuscated builds and patching the delta is a well-scoped task. Doing it on raw obfuscated output isn't.

So for initial explorations it's great, for building a complete API for a specific antibot you're going to need a lot more.

FWIW, REA is just a wrapper around MCPs that have existed for a long time. Connecting your agents to Hopper, IDA, Ghidra etc has been a thing for quite some time now.

---

<a id="q-pgyx3nj"></a>
## How do you stay ahead of vendor updates when they push changes that break your bypasses, especially as more vendors are starting to use…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Monitoring, maintenance & data quality*

**Asker:**

Hey Patrick,

How do you stay ahead of vendor updates when they push changes that break your bypasses, especially as more vendors are starting to use daily builds? Also, what does your monitoring look like to identify new builds?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2se0h/)

Without going into too much detail about our internal processes, we have monitors setup that alert for antibot updates. Developers on call for breaking updates, that are then usually resolved within the hour.

When it comes to daily builds, a vendor like DataDome does this, but they only rotate dynamic values. Once you make a parser for that, a daily update requires no manual intervention anymore.

---

<a id="q-ph1sgw1"></a>
## Incapsula and kasada difficult in different ways?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

hey patrick, from a reverse engineer's perspective, what makes akamai, datadome, incapsula and kasada difficult in different ways?

is the hardest one to understand initially also the hardest one to keep working against, or is that a different ranking lol

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2t0hr/)

I like to compare them based on different criteria.

For example, an antibot can excel at different things:

1. **Obfuscation**: A complicated virtual machine (VM) or JavaScript (JS) obfuscation can make it difficult to reverse engineer or maintain new versions of the scripts.
2. **Signals**: Some antibots have good classifiers on their servers that detect even the slightest inconsistency in the signals they collect. Some antibots either barely collect any signals or simply don't check for them.
3. **Dynamicness**: Antibots that make it hard to parse dynamic values are more difficult to achieve stable performance with than those that ship static scripts that barely rotate.

For example: Kasada has good obfuscation with their VM, but their signals are poor and easy to scale.

An antibot that gets these three things right is the hardest to bypass.

Flow detection is a separate topic that deserves some thought; DataDome is really good at this. As well as payloads generated by the antibots, they keep track of the requests you send to the target site. For example, a mistake in header order can result in you being blocked.

---

<a id="q-ph1wr88"></a>
## What is a common belief about anti-bot systems that you think leads developers badly astray?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

What is a common belief about anti-bot systems that you think leads developers badly astray? One assumption I'm curious about: if a request succeeds, does that mean the anti-bot considers it a legitimate browser?

Or can automation be recognised but still allowed through?

How would a developer tell whether they have built something robust, or are simply benefiting from permissive enforcement?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2tqw0/)

The biggest one is exactly what you're asking about. 'It returned 200, so I'm in.'

A successful response indicates that the site did not block the request. It doesn't tell you that the anti-bot system thinks you're a browser. Here are some reasons why:

1. **Enforcement isn't always active**. Sites can run challenges passively, scoring without blocking. The presence of Akamai's pixel script on a page doesn't mean pixel enforcement is active. SBSD has passive and enforced modes.
2. **Enforcement is often per endpoint**. Browsing product pages with a weak session is fine, but the same session is blocked when searching, adding items to the basket or logging in.
3. **Blocking can be delayed**. Some sites invalidate the _abck cookie after a certain number of requests or after certain actions have been performed. You may appear to function correctly for 20 requests, for example, and then fail.
4. **Thresholds differ**. Traffic that is flagged on one site may be allowed on another with looser settings.

So, yes, automated traffic can be recognised and still be allowed through until the site tightens a setting, causing your "working" setup to fail overnight.

It's difficult for a developer to tell if what they have built is robust or simply benefits from permissive enforcement. These problems usually only become apparent when a site has accumulated enough data to block you or tighten the rules on the endpoint you're trying to reach. This is usually a good thing though, as it allows you to improve your processes and access the site again while appearing more like a browser than you did before.

---

<a id="q-ph1yhrw"></a>
## Can one solve establish a session that supports lots of data requests, or do some targets require fresh work on almost every request?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Scaling & infrastructure, CAPTCHAs*

**Asker:**

I'd like to understand the economics of a solver versus an unblocker. A price per solve and a price per returned page aren't necessarily comparable. Can one solve establish a session that supports lots of data requests, or do some targets require fresh work on almost every request? I also assume reusing sensor data isn't necessarily the same as reusing the resulting cookie. Could you walk through an example of when the solver approach becomes cheaper, including proxies, retries and maintenance?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2ujpd/)

Right, they're not comparable per unit, and the conversion rate is "how many data requests does one solve buy you", which varies a lot by target.

One solve produces a cookie, and that cookie carries many requests until it's invalidated. Akamai can invalidate after protected actions or N requests depending on the site, reese84 needs renewing roughly every 15 minutes. One solve can easily cover tens or hundreds of page requests.

Solvers usually win on bandwidth. Residential proxies are billed per GB. A browser downloads every image, font and script; a request-based client downloads the HTML or JSON you want. We worked on research with SOAX and measured 4.0 GB vs 178 MB per 1,000 Kasada-protected searches (browser vs request-based), roughly 22x less proxy traffic, and 5 sessions x 100 searches ran on one bootstrap with no block. Source: <https://soax.com/blog/residential-proxy-bandwidth-browser-vs-request-based>

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2uniq/)

To add to this, an unblocker would make sense when your volume is too low to justify spending time writing a request based scraper for the target site.

Anything done at scale, request-based will always be cheaper than unblocker APIs.

**Asker:**

If time allows, I have another confusion from a systems standpoint. its a pretty different architecture: push as much work as possible into a lightweight, request-oriented tier, and treat browsers as a research/debugging tool rather than the main workhorse.

What I'm still trying to map is where this architecture starts failing as you scale domains and edge cases? For example, do you maintain per-domain policies describing expected session longevity and bandwidth profile, and automatically flag domains where actual behaviour deviates.. say, cookies suddenly invalidated after a handful of requests, or bandwidth per 1,000 successful pages doubling in a week? That kind of early warning system feels essential if a company is building a data product whose gross margin silently depends on "solves amortize well" staying true across dozens of targets. Anyways, Still loved this AMA and your Insights on it. Best.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph341tn/)

Thanks! Yes, that’s exactly what I’d build. We don’t scrape at scale ourselves, but the customers who do it well have a per-domain baseline and alert on deviation.

The single most useful number is solves per 1,000 successful pages / actions. It folds session lifetime, requests per cookie and retries into one figure, and it’s the one your margin actually depends on. Next to it, bytes per 1,000 successful pages for the proxy side. If either jumps, something changed, even if your success rate still looks fine.

Where it starts failing as you add domains isn’t usually the anti-bot side, since that generalises well per vendor. It’s the site-specific parts: app-level tokens, flows that change when the site ships a redesign, and the long tail of sites whose session behaviour needs its own tuning. That cost grows per domain, so the baseline alerting is what keeps it manageable.

---

<a id="q-ph20odh"></a>
## Before spending a week reverse engineering a protection, what's the smallest investigation that tells you whether it's promising?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Simple question.

Before spending a week reverse engineering a protection, what's the smallest investigation that tells you whether it's promising?

What would make you stop and pick a different route?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2uuad/)

It depends on why you're reverse engineering a protection system. We only start a project when we know there's demand for it with our clients, which means it will always be promising.

If it's for a personal project / internal solver, I would suggest looking at how complicated the scripts look like after some initial deobfuscation passes. It's not reliable though, antibots are full of surprises as you work through them.

---

<a id="q-ph24emq"></a>
## Do you think every client-side anti-bot protection is bypassable in principle, or are there checks that genuinely force you back to a real…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Do you think every client-side anti-bot protection is bypassable in principle, or are there checks that genuinely force you back to a real browser or another approach? In practice, how often is "we can't bypass this" really "we can't do it reliably at an acceptable cost"?

I'd be interested in where you draw that line.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2v2e3/)

In principle, anything that runs purely client-side, yes: the client controls every input the check sees, so with enough understanding you can produce the outputs a real browser would.

What genuinely changes the picture is when the decision doesn't rest only on what your client computes:

* **Server-side signals:** IP reputation, how an account behaves over weeks, cross-session patterns. You can't compute your way out of a burned IP or an account with a bad history.
* **Hardware-backed attestation:** on mobile (Play Integrity, App Attest) the device vouches for itself with keys you don't control. That's a different category from a JS check.
* **Stateful, long-lived sessions:** not impossible, but sometimes a real browser is just the more sensible tool. You can do a hybrid, still use a browser but replace the payloads it would generate with ones from a bypass API: <https://github.com/Hyper-Solutions/hyper-sdk-playwright>

And yes, most of the time "we can't bypass this" really means "we can't do it reliably at an acceptable cost." The line for me is reliability under updates: if it takes a week to get working and breaks every few days, then the answer is effectively no, even if it technically works.

---

<a id="q-ph26bkf"></a>
## Is there a similar trap with browserless bypasses, where optimising too closely for one observed setup makes the solution brittle?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

A recurring theme in scraping: adding more fingerprint tweaks can create inconsistencies and make a client less believable. Is there a similar trap with browserless bypasses, where optimising too closely for one observed setup makes the solution brittle?

What separates a robust method from one that only works under very specific conditions?

And what do you test before deciding it's ready for production rather than just working in a demo?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2vfry/)

Yes, same trap, maybe worse, because a browserless setup has no real browser to fall back on when you guess wrong.

Classic overfitting:

* **Hardcoding values from one capture:** client hints, a script path, a sensor field. It works until the site rotates the path or the capture turns out to be polluted, example: <https://hypersolutions.co/blog/datadome-browser-sessions>
* **Caching the script instead of using what the page served.** Will get you blocked on almost all antibots. Most scripts are dynamic nowadays.
* **Randomising to look diverse.** Random values that no real device would produce together are worse than one consistent profile.

Robust looks like: everything derived from what the site served in *this* session, every value consistent with one real device profile, and nothing assumed that isn't verified against a real browser capture.

Before production I'd want:

1. Several sites using the same vendor with different configs, not just the one you built against.
2. Days of runtime across at least one script update.

---

<a id="q-ph2a8d6"></a>
## Can a widely used solver develop its own detectable fingerprint?

*Topics: TLS, HTTP/2 & browser fingerprinting, Choosing & benchmarking proxy providers, CAPTCHAs*

**Asker:**

Can a widely used solver develop its own detectable fingerprint?
If lots of unrelated customers rely on the same implementation, could patterns in its outputs make them identifiable as a group?

I wonder whether that is a meaningful risk with shared infrastructure, and how a customer could assess it from the outside.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2vutv/)

Yes, it's a real risk.

If a solver emits outputs from a small, fixed set of device profiles, or has any field that's constant where real browsers vary, then all its customers form a cluster, and a vendor only has to find that cluster once. The defence is making the output population look like the real browser population: lots of real device profiles, consistency within each one, and not inventing values. Randomness isn't the fix, randomness is a fingerprint on its own.

This is usually the difference between a good and bad bypass provider. One will work for a small demo and break when you scale, the other one will keep working 24/7 regardless of scale.

If you're sure it's nothing within your own setup (IPs, requests, header order) then the only way to assess it from the outside is compare the success rate between using multiple providers. If one provider has much higher success rate than the other, you know it can't be a problem with your setup.

---

<a id="q-ph2nrdk"></a>
## How do you reverse JS VMs that has integrity checks?

**Asker:**

How do you reverse JS VMs that has integrity checks?
For example the check that the source code is modified (e.g adding console log or formatting it with prettier)

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2u6bx/)

Those checks are usually bundled into the signals, so they don't matter too much during decompilation. They only matter when you try to sandbox the script, which isn't something we do personally.

**Community member:**

Does this mean you only do static analysis, and never dynamic?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2yk9v/)

We rarely do dynamic analysis. Dynamic analysis for VMs is mostly black box testing used to check which signals are collected within the VM, which isn't really helpful when your goal is to fully reverse it anyways.

---

<a id="q-ph2nulf"></a>
## One thing I would personally love to hear about whenever you get to it: what has changed the most in the last year or so, and what do…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2nulf/)

Welcome to the AMA, u/justhyped_dev! Thanks for taking the time to join us today.

Akamai, DataDome, Incapsula and Kasada are the names that come up whenever someone in this sub asks why a scraper that worked yesterday is blocked today, and most of what gets said about them is guesswork. It's rare to have someone here who works against all four every day, so I'm looking forward to getting past the blog-post version.

I can see the community has already come in with some great questions, so I'll leave the floor to them. Start wherever you like, Patrick, and pick the ones you find most interesting.

One thing I would personally love to hear about whenever you get to it: **what has changed the most in the last year or so, and what do people outside the field still get wrong?**

Looking forward to hearing your perspective and seeing where the community takes the discussion!

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2wmy8/)

Thanks for having me, and thanks to everyone for the questions so far, there are some really good ones in here. I’ll work through them over the day.

**What changed the most:** in the last year we’ve seen anti-bots increase the frequency of their updates a lot, most likely the result of LLM-powered engineering on their end.

They’ve also moved to much more dynamic scripts, which makes writing payload generators for them harder. You have to parse everything that is dynamic in order to generate the same values a browser would generate for that same script. Almost all anti-bots started out with static scripts that only rotated when they added a signal. Nowadays, every vendor we support either ships a dynamic script per request or has a pool of scripts that’s rotated constantly. Individually small, but anything built against a snapshot goes stale fast. Getting a bypass working once matters much less now than having the tooling to keep up with it.

AI cuts the other way too. Agents have made the integration side dramatically easier: we had Claude Code build a full airline scraper (Incapsula with PoW, a 7-request flow) from a single prompt in about 16 minutes. And vendors are now building for a web where a lot of legitimate traffic is automated, which is where things like Web Bot Auth and verified agents come from.

**What people outside the field still get wrong:**

* **That it’s about headers and the User-Agent.** Most blocks happen on things you can’t see in DevTools: the TLS handshake, header order, an IP that changed mid-session, client hints that contradict the payload.
* **That a 200 means you’re accepted.** Plenty of setups are just being tolerated by a loosely configured site, and they break the day that site tightens a setting.
* **That you need a headless browser.** For most data collection you don’t. You need to send exactly what a browser would send, which is a different problem and usually a lot cheaper to run.
* **That it’s solved once.** It’s a maintenance problem, not a puzzle. The interesting engineering is in staying working, not in getting working.

---

<a id="q-ph2rq87"></a>
## I have a workflow question 🙂 Like for a difficultt protected website, you can use an unblocker that returns the HTML, a managed browser, a…

*Topics: CAPTCHAs, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Hello everyone! Hello u/justhyped_dev! I have a workflow question 🙂
Like for a difficultt protected website, you can use an unblocker that returns the HTML, a managed browser, a specialised solver like Hypersolutions, or reverse engineer it yourself.

**Asker:**

How can i choose or how would you choose between those options? What requirements make each the sensible choice, and when would you recommend a browser or end-to-end API over your own approach?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph33i2p/)

Mostly volume and how much engineering time you have:

* **Unblocker**: low volume, lots of different sites, no time to build per-site scrapers. Most expensive per page, cheapest in engineering time.
* **Managed browser**: logged-in accounts, long stateful sessions, heavy interaction. Or as a hybrid, a browser with payloads from a solver API.
* **Solver**: specific sites at scale. You build a request-based scraper once, and it’s much cheaper on proxy bandwidth and per request.
* **DIY reverse engineering**: only if keeping up with the vendors is something you want to own. Getting it working is the easy part; keeping up with daily builds and dynamic scripts is a full-time job.

I’d recommend a browser or an end-to-end API over our approach when the volume is too low to justify building a scraper, or when the flow depends on long-lived account state.

---

<a id="q-ph2siiy"></a>
## Do you need to understand an entire anti-bot script to build a reliable solution, or is identifying a few critical parts often enough?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hey hey, another AMA, GREAT, Btw patrick, do you need to understand an entire anti-bot script to build a reliable solution, or is identifying a few critical parts often enough? And where do less experienced reverse engineers spend too much time, and where do they take shortcuts that come back to bite them?? 🤔

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph2x10g/)

Ha, thanks!

To get something working, a few critical parts are often enough. To get something reliable, you need to know where every value in the payload comes from, especially the dynamic ones. The server can start checking any value at any time without telling you, so anything you copied without understanding is a block waiting to happen.

**Where people spend too much time:**

* **Deobfuscating by hand.** It’s gone on the next build. Nowadays you really need tooling in order to get something that's maintainable.
* **Perfecting the payload when the block is elsewhere.** A lot of “my sensor is wrong” is really TLS, header order or an IP change. Rule those out first.

**Shortcuts that bite:**

* **Hardcoding values from one capture**, or caching the script instead of using the one the page served.
* **Testing on one permissive site.** It works, they ship it, and the first strict site gets them blocked.

---

<a id="q-ph2wevg"></a>
## What does it actually look like for a bypass?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Welcome to the WebScrapingInsider Patrick I have a shelf life question kinda. What does it actually look like for a bypass? I mean the underlying method, not an individual cookie or token. Do approaches commonly survive weeks or months with small repairs, or can updates force a complete rethink?

Related to above, how much of the initial reverse engineering and ongoing adaptation is manual? Do you have systems that work out new logic, or does the automation mostly handle variations your engineers already understand?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph32iat/)

It depends a lot on the antibot. Last year november, Incapsula introduced a Virtual Machine that replaced their JS obfuscation. It took us 5 days to complete and get our API up and running again.

That's a rare case though, most updates are small and only require an hour or so to get working again with the right tooling / setup.

Initial RE nowadays is quicker because we have good tooling and LLMs can do a lot of tedious work that used to be manual.

For ongoing maintenance, we have some really good ways internally to minimize the time spent on updates, which I can't share here :)

---

<a id="q-ph2xlwt"></a>
## Is it mainly success rate and response codes, or things like session lifetime, how many requests a cookie survives, latency, challenge…

*Topics: Cloudflare, AI agents, LLMs & AI-powered scraping, Choosing & benchmarking proxy providers*

**Asker:**

Really enjoying the depth of the answers here.

One thing you said here stuck with me: **some checks only show up statistically once you run at volume.**

That makes me wonder what you actually watch. Is it mainly success rate and response codes, or things like session lifetime, how many requests a cookie survives, latency, challenge frequency, and how often a "200" turns out to be incomplete data? And what's the earliest number that tells you something has shifted before customers notice?

Then my usual hobby question, I ask this every time. It's related to the recent changes around Google Search URLs and Cloudflare's handling of different types of automated crawlers.

Google's [`google.com/goto`](http://google.com/goto) changes have already required search/data providers to adjust how they extract and normalize destination URLs. Cloudflare has also been separating Search, Agent and Training crawler activity rather than treating all automated traffic the same.

It makes me curious about the less obvious tooling around all of this.

**What small tools have quietly become part of your daily workflow over the last year?**

**Could be an open-source repo, Chrome extension, API, browser utility, bookmarklet, debugging tool, anything really, even a cool script in your arsenal.** I saw powhttp and the HAR workflow mentioned above, so just extremely curious what sits next to them.

And which ones actually made a measurable difference? Faster debugging, fewer failed requests, shorter investigation time, whatever showed up in the numbers.

That random little tool that ends up saving an hour every week is usually more interesting than the big tools everyone already knows about.

**Doesn't have to be scraping or proxy-related at all.**

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph322a9/)

You can go all out when it comes to monitoring, that also depends on the workload you're doing.

For an airline scraper, knowing how many searches you can do with a cookie, directly ties into the amount of solves required to scrape availability.

Things we usually recommend monitoring are session lifetime and requests per cookie.

Small tools:

* powhttp, for capturing and replaying traffic from a real browser.
* A TLS/HTTP2 fingerprint echo service, to check what your client actually sends.
* A plain diff tool, for comparing our requests against the browser capture. Boring but it finds most bugs.
* Claude Code with MCP for powhttp. The measurable difference is in tedious work: writing tooling and mapping flows that used to take hours.

---

<a id="q-ph2xvoj"></a>
## How do you decide on which key, values in headers to keep, if we aren't using a browser user agent should we omit some keys, is it decided…

**Asker:**

how do you decide on which key, values in headers to keep, if we aren't using a browser user agent should we omit some keys, is it decided by trial and error?

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph31m7f/)

Not trial and error: copy them from a real browser capture (not DevTools, it reorders them). Record the exact request type you’re sending, because a page navigation, a fetch and a script load all send different headers in a different order. Keep the same keys, values and order.

If you’re not using a browser UA, then you’re impersonating a different client, and you need to match that client exactly instead (e.g. a mobile app’s headers). Never mix: a non-browser UA with browser headers is a contradiction. Against these four vendors on websites, though, a non-browser client won’t get far.

---

<a id="q-ph2y4qr"></a>
## DataDome, because of their flow detection, explained in another reply.

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

From r/ProxyEngineering team:

[reddit.com/r/ProxyEngineering/…/how_to_bypass_datadome_akamai_incapsula_kasada](https://www.reddit.com/r/ProxyEngineering/comments/1x4ux5a/how_to_bypass_datadome_akamai_incapsula_kasada/)

**Asker:**

Questions are:

1. Which of akamai, datadome, incapsula or kasada has given you the most troubles?
2. Something I always wondered and never quite understood. So let's say there are two sites, both say datadome in the network tab, one works fine with simple requests and residential proxies, the other 403s me on the first sent request. Same proxies, same headers. Where's the logic here? Is it something configured per site-wide, like same anti-bot system, but something different on each site besides the same anti-bot? I honestly don't understand this

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph31i5r/)

1. DataDome, because of their flow detection, explained in another reply.
2. Same vendor, different configuration. Every site that buys DataDome sets up its own rules: which endpoints are protected, how strict the thresholds are, how much it trusts residential IPs, whether it challenges or blocks outright. The first site likely doesn’t protect that endpoint or runs loose settings. The second blocks on the very first request, which means it’s judging what it can see before any JS runs: your TLS fingerprint, header order and IP. If simple requests 403 immediately, fix the TLS client and header order first.

**Asker:**

Another question from them:

Since this is my top priority right now, and I've posted about my issue, I'm going to ask: Specifically for residential proxies, I keep getting blocked after a few requests on Datadome and Akamai sites. Do you rotate every request, or do you keep a sticky session more? I know constant rotation isn't an option either.

**Patrick van den Bosch (Hyper Solutions)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/ph31aw7/)

Sticky. Keep one IP for the whole session (the cookie jar, the payloads and the IP belong together), and rotate between sessions, never mid-session. When a session gets blocked, throw away the cookies too and start fresh on a new IP. Reusing cookies on a new IP is a common mistake.
That said, “blocked after a few requests” is usually not the proxy. On DataDome it’s often the flow: a header order mistake or an unexpected request somewhere earlier in the session, and the block only shows up on the protected endpoint. On Akamai some sites invalidate _abck after a set number of requests or after protected actions, so you need to re-solve rather than rotate. Quick test: run the same flow on your own home IP. If it still dies after a few requests, it’s your setup, not the proxies.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Friday, October 16, at 11:00 AM CEST][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/comment/pgfnbkn/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Patrick van den Bosch (Hyper Solutions), Web Scraping Insider AMA #13: "Bypassing DataDome, Akamai, Incapsula and Kasada with Patrick van den Bosch of Hyper Solutions" (r/WebScrapingInsider, 2026-10-16). https://www.reddit.com/r/WebScrapingInsider/comments/1x4ptqj/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
