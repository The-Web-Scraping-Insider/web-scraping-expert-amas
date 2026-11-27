---
ama: 6
title: Why Is My Scraper Getting Blocked? with Saksham Solanki, Creator of httpcloak
guests:
- reddit: sardanioss
  name: Saksham Solanki
  company: httpcloak
  role: Creator
date: '2026-08-27'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/
article: https://scrapeops.io/blog/why-browser-fingerprint-scrapers-get-blocked/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
questions_answered: 25
---

# AMA #6: Why Is My Scraper Getting Blocked? with Saksham Solanki, Creator of httpcloak

**Guests:** Saksham Solanki (Creator, httpcloak)  
**Date:** 2026-08-27 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/why-browser-fingerprint-scrapers-get-blocked/). This file is the cleaned source transcript.

**Credit:** answers by Saksham Solanki (httpcloak), from **Web Scraping Insider AMA #6** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [At what point should i think this might be a fingerprinting problem, rather than just rotating proxies or changing headers?](#q-p5jqqjf)
2. [Why does a scraper get blocked even when the HTTP request looks correct?](#q-p5jv57o)
3. [How much can having a more realistic HTTP/browser fingerprint reduce your dependence on expensive proxies?](#q-p5r4jj6)
4. [What made QUIC so much harder to get right?](#q-p5s83od)
5. [When a request gets blocked, is there any reliable way from the client side to tell whether you died at the tls handshake, at the h2 frame…](#q-p5sqpz4)
6. [How does httpcloak approach target sites where valid TLS signatures are instantly invalidated because the WAF forces a V8 runtime…](#q-p5nsu8f)
7. [What is the path that actually gets merged?](#q-p5rxl7m)
8. [When Chrome updates, how quickly can an accurate profile become stale, and how do you figure out what actually changed?](#q-p5yl3js)
9. [I build a lot of internal automation workflows, and one thing I've run into is how changing one component can quietly break something that…](#q-p5z5jg7)
10. [What did you believe about browser fingerprinting when you started HTTP Cloak that later turned out to be wrong?](#q-p5zagbu)
11. [As high-quality browser fingerprints become easier for any scraper to reproduce, do you expect TLS and HTTP/2 fingerprinting to become less…](#q-p5zdkeo)
12. [Before HttpCloak, what were you working on that pushed you deeper into reverse engineering and web scraping?](#q-p5zk2n0)
13. [What convinced you to incorporate HTTP/3 and QUIC support into HTTP Cloak?](#q-p665gxb)
14. [A lot of developers assume that if their User-Agent says Chrome and their JA3 or JA4 matches Chrome, their client is… How true/untrue is that?](#q-p665s08)
15. [What resources, tools, or rabbit holes would you recommend for someone who wants to go beyond basic web scraping and understand what's…](#q-p666zdq)
16. [Do you think the future is one incredibly sophisticated HTTP client that keeps emulating browsers better, or will anti-bot systems…](#q-p66bhz2)
17. [Firefox still doesn't do HTTP/3 in your presets, Safari feels secondary. Is that because nobody asks, or because those browsers are a pain?](#q-p66c5ak)
18. [Is there a specific pull request or some kind of contribution from the community?](#q-p66cuir)
19. [Do you think browser vendors and anti-bot vendors are heading toward a conflict here?](#q-p6620xt)
20. [What could be causing the blocking, and what are the recommended ways to reliably retrieve inventory data from the cart API without getting…](#q-p663kml)
21. [How much can a sophisticated target learn from the shape of a session: - packet timing, TLS records, request concurrency, connection reuse…](#q-p664j4z)
22. [To start us off, could you introduce yourself and tell us the story behind HTTP Cloak?](#q-p665c7z)
23. [What is the most misleading piece of advice commonly given to devops trying to avoid getting blocked?](#q-p667tn5)
24. [Is there a good breakdown anywhere of how Cloudflare scores a request?](#q-p66ajpv)
25. [When should someone use a tool like HttpCloak instead of Playwright or a real browser?](#q-p66gi8d)

---

<a id="q-p5jqqjf"></a>
## At what point should i think this might be a fingerprinting problem, rather than just rotating proxies or changing headers?

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

For example, I might build a small scraper using `requests` and it works fine at first. Then after some time, I start getting 403s or blocked responses. When I look for solutions, I see people suggesting different things: change the UserAgent, add more headers, rotate proxies, slow down requests, use a browser, etc..

As a beginner, I honestly wouldnt know where to start or how to figure out *what is actually causing the block*.

**At what point should i think this might be a fingerprinting problem, rather than just rotating proxies or changing headers? Is there a simple way you would diagnose this when we are still learning?**

Also, really appreciate you guys doing these AMAs regularly. As someone still learning web scraping, this stuff is honestly a goldmine. There are so many things I will probably never even know to look up or learn from tutorials otherwise

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661hqq/)

Whenever you start building a scraper, capture a HAR first. powhttp is my personal fav and dead easy to use, but Chrome's own network tab exports one too. Then read the full flow, strip the unnecessary stuff (telemetry reqs, garbage headers), and implement exactly what's left. That alone solves most issues.

Personally I don’t use requests at all, even though it's simpler, I just don’t want the scraper to break due to TLS issues and always directly start with httpcloak itself. Lastly on fingerprinting problem, httpcloak offers building your own presets, you can checkout - <https://httpcloak.dev/recipes/build-custom-chrome-from-tls-peet>, though here’s the thing, if you're on chrome-151 and making requests, it's unlikely they'll block the preset outright. It's usually your setup that gets blocked. If the proxy has low ASN spread, or already burnt ips or your way of doing reqs is too specific then anti bot’s ML model will flag it, you can use httpcloak’s warmup function or refresh to simulate real chrome behaviour. Also reuse IPs heavily. And if you're hitting a site with a proper anti-bot and never solving the challenge, you'll keep getting blocked regardless.

---

<a id="q-p5jv57o"></a>
## Why does a scraper get blocked even when the HTTP request looks correct?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

u/sardanioss Why does a scraper get blocked even when the HTTP request looks correct?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66it5s/)

some sites block all reqs, sometimes you don't even know chrome gets blocked too, instead of a block its more of a filter, for example akamai has invisible anti bot systems that check your browser, if you're using a tls client it'll fail immediately because it does not have a proper environment. There are many more things too, you'd have to be fully coherent in all ways to pass against anti bots, else it becomes a hard wall.

---

<a id="q-p5r4jj6"></a>
## How much can having a more realistic HTTP/browser fingerprint reduce your dependence on expensive proxies?

*Topics: TLS, HTTP/2 & browser fingerprinting, Residential, ISP & mobile proxies, Monitoring, maintenance & data quality*

**Asker:**

I'm curious about is the economics of this. Say one is monitoring thousands of product pages across different retailers. Residential proxies can get expensive pretty quickly, especially if one needs frequent refreshes.

How much can having a more realistic HTTP/browser fingerprint reduce your dependence on expensive proxies? Or is it usually a case where you still need both: good IP reputation and a convincing fingerprint?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661nbm/)

For scaled scraping, proxies are a must, what you can do to cut costs is generate fewer cookies through solving and get more re-fetches out of each one, if the site supports compression then use it. A realistic fingerprint keeps those cookies working longer and keeps you from getting detected when you're scraping continuously, but it won't get you away from proxies. Also maintain proper lifecycle, sometimes do refreshes and start by going to homepage and making the flow looking more realistic.

---

<a id="q-p5s83od"></a>
## What made QUIC so much harder to get right?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

HTTP/2 fingerprinting I kind of get. HTTP/3 still feels like a different sport. What made QUIC so much harder to get right?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661r5a/)

HTTP/3 was actually really hard, it's complex to deal with because it is fairly new, has less adoption (mostly anti bots point their infra to H3, most normal sites don’t) and also has less documentation. Thankfully Chrome's QUIC stack (quiche) is open source, so I had something to diff against rather than guessing. MASQUE, the proxy protocol for H3, was the genuinely hard part, and it was only thanks to a contributor sharing their H3 proxies that I could test and implement it.

**Asker:**

Leaning on quiche as a diff target makes sense, but it also makes me wonder about long‑term maintenance. Thankss

How do you track when Chromes QUIC behavior changes in ways that actually matter for fingerprinting, versus normal churn that's safe to ignore?

Feels like one of those moving targets where "it works today" doesn't guarantee much about six months from now.

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p666ue2/)

Of course its always a game of cat and mouse, there's always some sort of constant maintenance so that's something I'll be trying my best to keep up  with. I track changes with [tls3.peet.ws](http://tls3.peet.ws) and also via powhttp, sometimes if needed I use wireshark too as these tools overall cover all required  things. TLS is something that doesn't need to be "solved", it just needs to be coherent, and if the reimplementation matches behaviour from boringssl then its bound to work well.

---

<a id="q-p5sqpz4"></a>
## When a request gets blocked, is there any reliable way from the client side to tell whether you died at the tls handshake, at the h2 frame…

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

hey saksham. question on the ordering of the checks.

when a request gets blocked, is there any reliable way from the client side to tell whether you died at the tls handshake, at the h2 frame level, or after the site actually looked at your ip and headers? the failure looks identical from where the user sits, and that ambiguity is why people spend two days swapping proxies for a problem that was in their http client the whole time. anything in timing, response size or connection behavior that gives it away?

also curious how long a given ja3 stays good once impersonation tooling makes it popular so anti-bots block them. does mimicking chrome perfectly eventually become its own signal when too many clients share the exact same fingerprint?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661x5o/)

Hi Stan,

There are a lot of possible causes and it could be any of them. Best you can do is capture a HAR of your session, diff everything visible, and work from there. Httpcloak supports debugging with wireshark too - <https://httpcloak.dev/recipes/debug-with-wireshark>, you can use that or powhttp or something else for that. Once you’re done with that then check if the setup looks identical over multiple sessions, if you keep repeating a cycle of fetching a page and dropping the connection, that gets suspicious fast. Same if you generate a cookie and immediately fire a bunch of fetches with it. Anti-bots lock cookies per IP, so sharing them across sessions is a big no-no. httpcloak's fork feature (<https://httpcloak.dev/connection-lifecycle/fork>) handles this, it runs multiple requests over the same cookies and TLS tickets the way Chrome's tabs do (needs a sticky proxy so they all stay on one IP).

For JA3, there’s a slight misconception regarding this and profiles. JA3 rotates per connection because Chrome shuffles its extension order every handshake. JA4 stays stable across a whole Chrome build because it sorts the extension list before hashing, so the shuffling washes out. Read more about it here - <https://httpcloak.dev/fingerprinting/what-is-tls-fingerprinting>. Mimicking Chrome perfectly cannot be a signal, your Chrome and someone else's share the same signals only when you're on the same version and OS. What actually differs is behaviour, that’s hard to implement over a lot of connections. httpcloak gives you a few functions for that ([https://httpcloak.dev/connection-lifecycle](https://httpcloak.dev/connection-lifecycle/)) so you can vary yourself over a long-running connection.

---

<a id="q-p5nsu8f"></a>
## How does httpcloak approach target sites where valid TLS signatures are instantly invalidated because the WAF forces a V8 runtime…

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

While `httpcloak` handles TLS/JA4+ and HTTP/2 frame mimicry at the Go socket level, modern enterprise layers (e.g., Kasada, DataDome v3) heavily combine transport signals with dynamic client-side JS challenges. How does `httpcloak` approach target sites where valid TLS signatures are instantly invalidated because the WAF forces a V8 runtime evaluation (evaluating prototype integrity, Web Worker scope parity, or canvas baseline) before issuing session tokens?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661v4d/)

It doesn’t. httpcloak was built to tackle the TLS part. The challenges are far more complex and need browsers or solvers.  TLS is the first thing anti-bots grade. When you're up against them it's make or break, everything has to be coherent at once or you fail. Also, a correct TLS signature is never invalidated. Some WAF layers just enforce challenges by default and some don't.

---

<a id="q-p5rxl7m"></a>
## What is the path that actually gets merged?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hello Saksham, if i wanted to contribute, like a new browser capture, a binding fix.. what is the path that actually gets merged? What do you wish people sent you more of?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p661z5j/)

Hey! I'm really happy with the support httpcloak has been getting, and the PRs are usually high quality too. What I'd most like is people correcting the lib's behaviour to match Chrome, since there are definitely still edge cases I haven't covered. And more fingerprints would be good too. Anyone starting with httpcloak can learn about its architecture here - <https://httpcloak.dev/reference/architecture>.

**Asker:**

Cool.. would you be open to a tiny "Chrome parity checklist" in the repo so contributors know what to validate?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p666yo7/)

There are already a lot of sites that provide this checklist for free, some are closed source but are really good. Although that's something I'd pass for now.

---

<a id="q-p5yl3js"></a>
## When Chrome updates, how quickly can an accurate profile become stale, and how do you figure out what actually changed?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hello everyone

Q. When Chrome updates, how quickly can an accurate profile become stale, and how do you figure out what actually changed?

Also, thanks to u/ian_k93 + u/sardanioss for doing this AMA. These discussions are always a great learning resource for the community.

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p6621dm/)

Hey,

Easiest way to figure out if a profile is specifically getting blocked is to swap in one with a different JA4. So if chrome-151-windows is getting blocked, try chrome-146, or maybe chrome-133. If one of those goes through then it's likely the JA4 that got flagged. Then open your actual Chrome and hit the same endpoint, if that works fine too then it's not the profile at all, it's something else in your setup. It works as a test because JA4 is the part that stays constant across a whole Chrome build, so you're changing exactly the thing they'd be blocklisting and nothing else around it.

On going stale, it's the headers that date you first. The UA and sec-ch-ua brand list change every single version, so after 2-3 generations you're visibly behind. The TLS shape lasts much longer, Chrome doesn't reshape its ClientHello every release, which is why 143 through 149 all shared one JA4 until 150 added ML-DSA sigalgs. And if you mean profile becoming stale by heavy reuse then usually that's not the case, it's more about setup and your requests looking identical over multiple sessions.

I figure out what changed between versions by diffing captures of both H2 and H3, <https://tls.peet.ws/api/all> and powhttp for that. Mostly I'm looking at extension order and set, the cipher list, sigalgs, and for H3 the transport params and SETTINGS. I have some internal tools too for this.

**Asker:**

super clear, thanks for walking through the JA4 swap idea.

but how you manage this at scale? do you keep a small matrix of "known good" profiles per target, or just a global shortlist you rotate through when something starts failing?

Feels like having a standard playbook here would save a lot of "is it the client or the site" guesswork.

Or maybe I am overthiking.. just call me out.

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66gqxx/)

I run latest chrome as the default everywhere and only pin something different for a target once I've actually proven it needs it. The swap list is a diagnostic, not a runtime strategy. If you're rotating profiles per request you're back to changing identity mid session, which is the thing that gets you flagged in the first place.

So the playbook is basically a default profile, plus a note against the handful of targets that turned out to need something else and why. The why matters more than the profile, because when it breaks again you want to know what you were working around.

---

<a id="q-p5z5jg7"></a>
## I build a lot of internal automation workflows, and one thing I've run into is how changing one component can quietly break something that…

*Topics: TLS, HTTP/2 & browser fingerprinting, Choosing & benchmarking proxy providers*

**Asker:**

I build a lot of internal automation workflows, and one thing I've run into is how changing one component can quietly break something that was working perfectly before.

For eg., imagine you have a workflow that collects data from a website, sends it into Airtable or another internal system, and it's been running reliably for weeks. Then you switch proxy providers, maybe because of cost, coverage, or rate limits, and suddenly the same requests start failing or behaving inconsistently.

from the workflow side, its hard to know what actually changed. The automation logic is the same, the URLs are the same, and the HTTP client is the same. The only thing that changed was the proxy.

**If a workflow works fine with one proxy setup but suddenly becomes unreliable after switching providers, how do you figure out whether the problem is the proxy or the client itself?**

**Are there proxy-level differences that can quietly break an otherwise stable automation workflow? For example, can the proxy alter the TLS, HTTP/2, TCP, or QUIC characteristics that actually reach the destination?**

I am curiou s because from a non-networking background, its easy to think of a proxy as just "changing the IP," but I'm guessing there's potentially a lot more happening underneath.

Thanks

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p6623wq/)

If your new proxy has already burned ips, low ASN spread, or is a datacenter based then they can definitely get flagged. If the datacenter proxies are failing for you then you have no choice but to shift to residential proxies. A proxy can't change your TLS or HTTP/2. What it does change is the TCP/IP fingerprint, which is per OS, and through a proxy that's the exit node's OS rather than yours (<https://httpcloak.dev/fingerprinting/tcp-fingerprint>). That said, it's usually given the least weight when a connection gets graded. Most of it comes down to the IP's own score.

---

<a id="q-p5zagbu"></a>
## What did you believe about browser fingerprinting when you started HTTP Cloak that later turned out to be wrong?

*Topics: TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure*

**Asker:**

What did you believe about browser fingerprinting when you started HTTP Cloak that later turned out to be wrong?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p662599/)

I'd say it would be connection quality. I had thought if my connection matches 1:1 with Chrome on the wire then I cannot be blocked, but I learnt that the lifecycle of a connection matters just as much. And if you're scraping at scale then it matters more than ever, because anti-bots don't grade a single request, they grade what you're doing across the whole session. If you're doing the exact same thing every time after making the connection, same number of requests, same order, same pacing, same teardown, then the profile starts to become stale and you'd start getting blocks on the first request itself. Also I had thought proxy would be a magical solution, if I have millions of IPs then they can't catch me, I couldn't have been more wrong haha.

For the second one it's full JSON based TLS profile building, https://httpcloak.dev/reference/json-preset-spec. From the outside it's just "load a preset from a file", but underneath everything used to be hardcoded Go structs, so making it data driven meant reimplementing most of the core so that a JSON blob could express the same thing the built-in presets do, byte for byte. Took me around 2 months and I wasn't able to release a single update for the lib in that whole time.

ECH was the other tough one, there's a writeup here: https://httpcloak.dev/advanced-tls/ech. You end up building two ClientHellos, the real one encrypted inside the outer one, pulling the config out of a DNS HTTPS record, and still sending GREASE ECH when there's no config so you don't stand out by being the only client not doing it.

---

<a id="q-p5zdkeo"></a>
## As high-quality browser fingerprints become easier for any scraper to reproduce, do you expect TLS and HTTP/2 fingerprinting to become less…

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

For u/sardanioss

As high-quality browser fingerprints become easier for any scraper to reproduce, do you expect TLS and HTTP/2 fingerprinting to become less valuable to anti-bot systems? Where does detection move next: request sequences, resource-loading patterns, session history, interaction behavior, account reputation, or something else?

**Asker:**

What signal do you think will become the next major differentiator once transport impersonation is widely available?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p6627xc/)

I think the next move is IP grading and tagging, to stop large scale scraping. Anti bots are already making ip grading services and offering them - <https://blog.castle.io/were-unbundling-castle-and-ip-intelligence-is-the-first-piece/>.

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p6627fx/)

It'll never be less valuable to them. It's the cheapest check they have and they'll def keep grading you on it heavily. They've already moved on to connection lifecycle, behaviour and history (checkout - <https://httpcloak.dev/connection-lifecycle/session-save-restore> for maintaining session history and reusing it).

---

<a id="q-p5zk2n0"></a>
## Before HttpCloak, what were you working on that pushed you deeper into reverse engineering and web scraping?

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

1. Before HttpCloak, what were you working on that pushed you deeper into reverse engineering and web scraping?
2. Can an HTTP client realistically "bypass Cloudflare" or "bypass Akamai" in general, or is that the wrong way to think about it because different sites use completely different layers of protection?
3. What's the clearest example of a situation where HttpCloak will not help, no matter how good the TLS or HTTP fingerprint is?

🍻

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p6629t9/)

Love these questions.

1. I was working on a site protected by Cloudflare that was scoring on TLS. I tried other TLS libs but none of them had the latest Chrome version. I could've just fixed the UA and headers to match, but I was bored, so I started writing my own TLS library instead.
2. It's a part of the bypass, not the whole bypass, you still need to solve the challenge if they present any.
3. If a site enforces a challenge on an API endpoint and you're trying to hit it without solved cookies, httpcloak can't do anything for you. That doesn't mean it isn't helping, coherent TLS is still needed either way. The only cases where I'd call it genuinely useless are browser based scraping, or a site with no anti-bot at all.

---

<a id="q-p665gxb"></a>
## What convinced you to incorporate HTTP/3 and QUIC support into HTTP Cloak?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p665gxb/)

Most discussions about browser impersonation stop at TLS and HTTP/2, but HTTP Cloak also reproduces HTTP/3 and QUIC behavior.

What convinced you to incorporate HTTP/3 and QUIC support into HTTP Cloak?

How much are anti-bot systems actually evaluating HTTP/3 fingerprints today? What information is contained in a QUIC fingerprint, and what can it reveal that TLS and HTTP/2 fingerprints cannot?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66a526/)

In the initial days of httpcloak's development the support for H3 was not that great and my target site was explicitly blocking on it, that was the main reason to start with it.

On how much it's actually graded, anti bots point their own infra at H3 far more than normal sites do. Most sites you'd scrape don't even offer it. But the protection layer sitting in front of them often does, and that's the connection getting graded, so it matters more than the raw adoption numbers suggest.

As for what's in a QUIC fingerprint, it's more than people expect. Transport parameters are the big one, which ones you send, what values, and what order they're in. Chrome sends max_datagram_frame_size at 65536, google_connection_options set to ORIG, a greased parameter with a random id and length, and version_information where the entries move around between connections. Then above that there's the H3 layer, the SETTINGS frame and its values, a greased setting whose id and value are drawn independently, the GREASE frame on the control stream, PRIORITY_UPDATE per request, QPACK behaviour. Any one of those being off is visible.

Two things it gives away that TLS and H2 can't. First is session history. Chrome sends an initial_rtt transport parameter only on a resumed 0-RTT connection, and it carries an actual measured RTT from a previous one. That's a number on the wire making a claim about your past. Send it at the wrong time, or never send it, and you're saying something about yourself.

Second one is bigger. On TCP the kernel owns the transport, which is why you can't really control your TCP/IP fingerprint from userspace and why a proxy replaces it entirely. QUIC is userspace, so all of that moves into your code, packet sizes, padding, coalescing, how the Initial packet is laid out. Which means you can control it, but it's also yours to get wrong. QUIC didn't shrink the fingerprint surface, it moved it up into the application and made it bigger.

Every technical specific in there is from your own captures and the source checks we did, so you can defend all of it if someone digs. The 65536, the ORIG default, the greased setting drawn from two separate values, initial_rtt only on 0-RTT, all verified.

There's a lot more than people think and anything that mismatches makes the connection stand out, a few requests may pass on the small scale but as you do more requests the Anti-bot's ML model grading the reqs will look at it and will start blocking.

---

<a id="q-p665s08"></a>
## A lot of developers assume that if their User-Agent says Chrome and their JA3 or JA4 matches Chrome, their client is… How true/untrue is that?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

A lot of developers assume that if their User-Agent says Chrome and their JA3 or JA4 matches Chrome, their client is effectively indistinguishable from the real browser.

How true/untrue is that? If two clients produce the same JA3 or JA4 fingerprint what other differences can still reveal that the request has been automated?

Are there particular TLS details, HTTP frames, header patterns, or connection behaviors that common fingerprint-testing tools fail to show?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66c54a/)

Matching JA3/JA4 gets you past the cheapest check they run, and you do need it, but it's one moment out of a whole session.

First thing, JA4 sorts the extension list before hashing. So two clients with an identical JA4 can send their extensions in completely different orders, and real chrome reshuffles on every handshake. The hash can't see that. Same for what's inside the extensions, JA3 and JA4 hash which ones are present, not their contents.

Above TLS, the akamai H2 fingerprint is a snapshot of your first few frames, settings, window update, priority, pseudo header order. It says nothing about how you behave after that.

Best example I have is from my own library. My HPACK encoder was indexing headers differently to chrome, cookie and :authority in particular. Decoded headers came out identical, header order identical, so every fingerprint tool said perfect match. The bytes on the wire were different. Nothing would have caught it except diffing raw frames against a real chrome capture. Same category, my multipart boundary had the product name sitting in it for a while. No TLS or H2 tool is ever going to show you that.

So roughly what they miss: extension order and contents, HPACK representation, TLS record sizes, DATA frame sizing, flow control cadence, when you reset a stream, and per resource priorities, since a fingerprint endpoint only ever sees one request and grades it in isolation, basically you can advertise whatever you want, but if your bytes say something else then that's an easy check for antibot where the client would fail.

---

<a id="q-p666zdq"></a>
## What resources, tools, or rabbit holes would you recommend for someone who wants to go beyond basic web scraping and understand what's…

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Thanks Ian and Saksham for hosting this.

Saksham your work pretty deep in TLS, HTTP, QUIC, and browser fingerprinting. What resources, tools, or rabbit holes would you recommend for someone who wants to go beyond basic web scraping and understand what's actually happening underneath?

TIA

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66debn/)

The single most useful thing is wireshark with SSLKEYLOGFILE set. Chrome writes its keys out, wireshark decrypts, and suddenly you're reading real chrome traffic frame by frame instead of guessing at it. Do that, then run your own client against the same endpoint and diff the two.

Second, read the source. People don't realise the whole chrome stack is open. BoringSSL for TLS, google/quiche for QUIC and H3, and chromium's net/ directory for the HTTP layer. Almost everything I've had to figure out this year was answered by checking out one of those three instead of guessing.

Third, the RFCs are far more readable than people expect. 8446 for TLS 1.3, 9113 for H2, 9000 and 9114 for QUIC and H3, 7541 for HPACK, 8701 for GREASE. Skim them once and half the stuff fingerprinting tools show you stops being confusing. Use Claude to help you understand those and in a few weeks you'd have learnt mostly about how it all works underneath.

And the rabbit hole I'd actually recommend, take one single request and try to account for every byte in it. Why that extension, why that order, why that frame, why that size. It's slow and it's completely worth it. Use powhttp for looking at stuff easily.

---

<a id="q-p66bhz2"></a>
## Do you think the future is one incredibly sophisticated HTTP client that keeps emulating browsers better, or will anti-bot systems…

*Topics: Stealth & headless browsers, Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

I work a lot with antibots, ai models, have tried almost all, browseruse, browseract, cloakbrowser, and many more..

do you think the future is one incredibly sophisticated HTTP client that keeps emulating browsers better, or will anti-bot systems eventually force everyone back toward using actual browser engines?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66eslk/)

I mean they already have forced mostly to shift to a browser or a solver by introducing challenges that require a proper browser or an equivalent environment for them to run, then they grade based on the browser profile and the mouse and interaction telemetry. For some sites its laxed for some its not, you can use boringssl(nothing is more accurate than chrome's own tls lib of course) but still get blocked because if they are forcing you to run js scripts then you've no choice.

But that doesn't mean you're stuck with browser based scraping only, a lot of people build their own sandbox or fully reversed engineered solutions (requires a lot of skill btw) or you can go for services that provides solver payloads at scale and keep using a simple tls client on your end.

---

<a id="q-p66c5ak"></a>
## Firefox still doesn't do HTTP/3 in your presets, Safari feels secondary. Is that because nobody asks, or because those browsers are a pain?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Chrome is clearly first-class. Firefox still doesn't do HTTP/3 in your presets, Safari feels secondary. Is that because nobody asks, or because those browsers are a pain?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66cmms/)

I'm happy you asked this! Yes I focus on chrome more over other browsers, it is kinda pain to maintain profiles for so many browsers and they release a new version each month, its a lot of work to diff what changed, then build new preset for those, that was the reason I released custom TLS profile building so others can contribute easily or build and use their own. Apart from this tbh chrome is the most widely used browser, that's the one that'll scale, firefox will work but won't scale much against many anti bots, that is another reason I focus on chrome more as compared to others. I do have something coming which might help a lot with this, will release it soon.

**Asker:**

From a risk point of view, does over-indexing on Chrome worry you at all if Chrome's fingerprinting surface changes faster than the others? Curious if you see a future where Firefox/Safari are mainly there as. escape hatches.. for stubborn targets rather than equal citizens.

Also how much of HttpCloak is currently you versus outside contributors? And what's the hardest part about maintaining something that sits on top of constantly changing browsers and networking protocols?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66ifr7/)

On chrome, honestly no, and for a fairly boring reason. Chrome is most of the web's traffic, so being chrome is just being the majority. Reaching for firefox to get past a block moves you into a much smaller pool, which cuts both ways, you're less likely to be on a blocklist but you're far more visible individually. So they're not really escape hatches, they're there because some targets genuinely see mostly safari traffic and matching that is the correct call.

And chrome moving fastest is honestly why the project has any moat at all. If it sat still everyone would have caught up already.

On contributors, it's mostly me. The ones that landed have been good though.

Hardest part is the forks. httpcloak sits on six of them, utls, quic-go, net, http, qpack and udpbara. One chrome change can mean patching utls, tagging it, patching quic-go, tagging that, bumping both in go.mod, rebuilding the cgo layer, then updating the python, node and dotnet bindings. None of that is visible from outside, it just looks like a version bump, but that chain is most of the actual work.

Second hardest is you can't unit test "does this look like chrome". You need a real capture and a byte diff, so verification stays manual in a way most libraries never have to deal with.

---

<a id="q-p66cuir"></a>
## Is there a specific pull request or some kind of contribution from the community?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

With httpCloak.. Is there a specific pull request or some kind of contribution from the community? that genuinely surprised you?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66fevd/)

Not a specific pr, though what surprised me many times was the quality, people contributing are sharing proper test files, cases, what the fix or feature is for, proper naming pattern and easily to accept prs with even documentation of changelogs. Also more than prs the issues have been useful, people using httpcloak open issues with a lot of precontext and provide me enough material to work properly on it, some issues even shaped or correctly internals apis that would have caused problems later on for everyone.

---

<a id="q-p6620xt"></a>
## Do you think browser vendors and anti-bot vendors are heading toward a conflict here?

*Topics: AI agents, LLMs & AI-powered scraping, Stealth & headless browsers*

**Asker:**

Hi, Chrome itself is now adding more infrastructure for AI agents to inspect and interact with applications.

<https://developer.chrome.com/blog/devtools-for-agents-3p-tools>

Do you think browser vendors and anti-bot vendors are heading toward a conflict here?

On one side, browsers are making automation more capable. On the other, websites increasingly want to distinguish automated traffic from human traffic.

Could the browser eventually need an official concept of "trusted agent traffic" instead of every agent pretending to be a human?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66bj1a/)

Honestly not my forte, I work a layer below this and I don't have any real insight into where the vendors are heading. Though, the idea isn't hypothetical. Google tried "Web Environment Integrity" a couple of years back and it got killed pretty fast, and Apple's Private Access Tokens already do a version of it, attesting you're a real device without saying who you are. So the machinery kinda exists, the appetite is the problem.

The bit I'd question is the incentive. A declared agent lane only works if declaring gets you a better deal than pretending. Right now it's the opposite, you declare and you get rate limited, you pretend and you get through. Until that flips nobody opts in, and it doesn't flip until sites actually want agent traffic, which mostly they don't yet. So yeah, conflict for a while.

Google and other companies also have SEO crawlers that they use to scour sites, many ecommerce sites specifically give them content/page that they won't to any other client or visitor, many sites however don't implement checks against the IP to see if its a valid googlebot or someone spoofing it, that's kinda same with trusted agent traffic, even if companies implement it, its upto the site owners to verify it on their end and sluggishly whitelisting them gives others access to data easily.

**Asker:**

much appreciate with your insight/framing around incentives rather than just tech, that "declare vs pretend" tradeoff makes the whole idea feel much less inevitable and more like an economics problem. The Googlebot spoofing example is a great parallel, especially for people who only think in terms of headers and IPs.

On a more practical note, I am genuinely curious. what are your top favorite open‑source repos, general tools, or Chrome plugins you actually use day‑to‑day? **Totally fine** if they are unrelated to scraping or proxies.

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66h794/)

I use powhttp for har captures, I have my own chrome plugin to capture full session + mouse telemetry. I absolutely love patchright (OS repo) and pagpeters [tls.ws.me](http://tls.ws.me) has been really useful too. I also use AI heavily to save my time and do multiple things in parallel, mitmproxy is another really useful library I use from time to time for various stuff.

---

<a id="q-p663kml"></a>
## What could be causing the blocking, and what are the recommended ways to reliably retrieve inventory data from the cart API without getting…

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

I am scraping inventory data from Instamart, but the inventory information is available only through the cart API. The cart API is currently blocking my requests even though I am rotating headers and cookies.

What could be causing the blocking, and what are the recommended ways to reliably retrieve inventory data from the cart API without getting blocked?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p665fhk/)

Your rotation is probably what's causing it, but which way depends on where the cart identity lives.

First thing, capture a HAR of a normal browse and add to cart flow and see what the cart req actually carries that a cold browser wouldn't have. A cart has to be tied to something to persist, could be a login, a device id, a guest cart token or just a cookie. Whatever that thing is, that's your identity on that endpoint and it matters way more than your fingerprint does there.

Then it's one of two things. If the cart identity sits in the cookies and you're rotating cookies, you're making a brand new cart on every req, so it's a flood of cart creations with no browsing in front of them, pretty obvious. Or if it's a token you're keeping fixed while rotating headers and ips around it, then it's one identity showing up from a bunch of devices and locations at once, and that hits fraud rules instead of bot rules, those are stricter. Either way rotating harder makes it worse.

Also cart endpoints write, and write endpoints always get defended harder than read ones. Check what search, listing and product detail return in that same HAR, availability usually shows up there too and that path is way easier to work with.

Generally just keep one coherent identity per session, one fingerprint, one ip, one cookie jar, and let it age. Rotating the pieces separately is the most common way people make themselves more detectable instead of less.

---

<a id="q-p664j4z"></a>
## How much can a sophisticated target learn from the shape of a session: - packet timing, TLS records, request concurrency, connection reuse…

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Asker:**

We usually talk about fingerprinting as

"what does the client send during the handshake?"

But there is also fingerprinting based on how encrypted traffic behaves after that.

How much can a sophisticated target learn from the *shape* of a session:

- packet timing, TLS records, request concurrency, connection reuse, resource patterns, and so on?

Is there a point where a perfect initial fingerprint doesnt matter because the rest of the session gives the automation away?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66armn/)

Yes, I've spent most of my time tackling this only.

Some of it leaks without any decryption at all. TLS record lengths are cleartext in the header, and Go's stack ramps its record sizes as it sends. A real upload of mine looked like 3580 4766 5952 2174 9510 6918 11882 4546 14254 2174. That progression doesn't just say "not a browser",  it names your TLS stack.

The rest is worse, because the anti bot terminates TLS. They're the endpoint, so frame order, stream concurrency, window update cadence, when you reset a stream, whether you reuse the connection, all of it is plaintext to them. And the one nothing fixes is what you request next. A browser pulls fifty subresources after the html, a scraper stops. You can have a byte perfect hello and still be the only chrome on that site that's never fetched a favicon. So yeah the handshake is a gate, the session is a score. You need to pass the gate to get scored at all, but passing it perfectly doesn't save a bad score if your overall activity is "too small" or detectable over multiple sessions.

---

<a id="q-p665c7z"></a>
## To start us off, could you introduce yourself and tell us the story behind HTTP Cloak?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p665c7z/)

Hi Saksham, welcome to the AMA! It's great to have you here, and congratulations on the success of HTTPCloak so far.

To start us off, could you introduce yourself and tell us the story behind HTTP Cloak? What problem were you trying to solve, and where did the existing options such as curl_cffi, curl-impersonate, and other TLS clients fall short?

For developers discovering HTTP Cloak for the first time, what makes it different, what kinds of scraping problems is it best suited to solve, and why should someone try it instead of the alternatives?

And finally, what part of the project are you most proud of that people might miss from simply reading the README?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p669exq/)

Hey Ian, thanks for inviting me!

I'm Saksham Solanki, currently freelancing and working on a few other OS projects. I've always loved webscraping and automation, every project is a bit different and a challenge of its own. Started with python, picked up golang, js and a bit of c along the way.

httpcloak started because I was working on a site behind cloudflare that was scoring on TLS and running HTTP/3. At the time the H3 support wasn't really there in the open source libs, or what existed was closed source. So I started reimplementing chrome's TLS stack myself and it grew from there.

On the alternatives, I want to be fair here, curl_cffi and curl-impersonate are good and actively maintained. They've got H3 fingerprints, extension permutation, custom ja3 and akamai strings, a lot of ground is covered.

The difference is that they are request shaped, you set fingerprint options and fire a request. httpcloak is session shaped. You can warm a session up, fork it the way chrome forks tabs, refresh a connection, save the whole session state and restore it later. Because matching chrome for one handshake is actually the easy part now, everyone can do that. What gets blocked at scale is looking identical across a thousand sessions, and that's a lifecycle problem, not a handshake problem.

The other bit is depth. It's curl underneath for them, so you configure what curl exposes. httpcloak is go from the socket up, so things like per resource type stream priorities keyed on sec-fetch-dest, or pinning the HPACK representation per header name, are reachable. Small stuff, but it's the stuff that shows up when someone is grading you properly. So it's for large scale scraping, or sensitive flows where one missing header or a wrong header order gets you blocked.

The thing I'm most proud of, and you won't get it from the README, is full custom fingerprint generation from JSON. Not a bag of options, an entire browser described declaratively, and you build it from a capture yourself. Took me 2 months and the core had to be rewritten to be data driven. It's a power user feature, you need to understand TLS properly, so it's not for everyone. But it's the best thing the library does.

---

<a id="q-p667tn5"></a>
## What is the most misleading piece of advice commonly given to devops trying to avoid getting blocked?

*Topics: TLS, HTTP/2 & browser fingerprinting, Stealth & headless browsers, Scaling & infrastructure*

**Asker:**

SS. What is the most misleading piece of advice commonly given to devops trying to avoid getting blocked?

Is there anything the scraping industry treats as best practice that is ineffective or even actively makes traffic easier to detect?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66e7n4/)

A lot of newbies are told to just rotate UA, use a lot of profiles and try to change things around in headers and such to pass, but that's kinda flaky, most organic traffic comes from people with latest browser profiles, the goal is to blend in with those, not stick out by using some obscure 20 generation old chrome profile.

The problem is people rotate one dimension at a time. You rotate the UA but the TLS fingerprint stays put, so now you've got one JA4 claiming to be five different browsers, which is a much louder signal than just being one consistent wrong browser. Or you rotate IPs mid session while your cookies are bound to the old one. Or you rotate headers per request, when a real browser's headers don't change at all within a session.

Rotation only works if you rotate a whole identity at once, fingerprint, IP, cookies, headers, all of it together, and then let that identity live a while. Rotating the pieces separately manufactures a client that doesn't exist anywhere in the real world, and that's easier to spot than whatever you were trying to hide.

Second one, reaching straight for a browser. It does pass better and it handles solves, so it's not bad advice exactly. But people jump to it as step one when the problem was fixable at the HTTP layer, and then they're maintaining browser infra forever. At scale headless (even headful) has its own tells anyway, so you've taken on all that cost and still get caught, just later.

---

<a id="q-p66ajpv"></a>
## Is there a good breakdown anywhere of how Cloudflare scores a request?

*Topics: TLS, HTTP/2 & browser fingerprinting*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66ajpv/)

From ProxyEngineering:
<https://www.reddit.com/r/ProxyEngineering/comments/1vyq9zw/why_is_my_scraper_getting_blocked_ama_with_the/>

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66ale2/)

Is there a good breakdown anywhere of how Cloudflare scores a request? Everyone says it's multiple signals but nobody says which ones matter the most, I am struggling to find good info on this

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66fsbh/)

To be honest its a black box, we cannot know what they grade exactly on, you'd have to try and test several things to see it. What you can do best is diff between your request and how chrome makes it, what bytes differ and why, was something that was supposed to rotate is rotating? Is your ja3 matching with the cipher order? Those are all things you'd have to diff to see, using a proper client can help you save time in this but you'd have to check for headers and order of requests yourself.

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66anhd/)

Is there a meaningful difference between Chrome's TLS fingerprint and Firefox's, or is this one of those things people just talk about it with no real knowledge that doesn't matter much in practice?

When a site fingerprints my client, what are they actually looking at? Is it just headers or is there more going on?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66ggwr/)

They're completely different, not even close. From my own presets, the JA4 for chrome 151 starts t13d1516, firefox 148 starts t13d1717, safari 18 starts t13d2013. Those digits are cipher count and extension count, so chrome sends 15 ciphers and 16 extensions, firefox 17 and 17, safari 20 and 13. Different lists, different order, and everything after that differs too. Their H2 fingerprints don't match either.

They also behave differently, not just look different. Chrome reshuffles its extension order on every single handshake, safari doesn't. Chrome caps its H2 DATA frames at 16375 bytes to avoid an ugly split at the record layer, firefox and the webkit family just use the full 16384. So two clients that both "look like a browser" are still trivially separable. On what they're actually looking at, headers are the last and easiest layer, and they're the one everyone focuses on. Below that is your TLS handshake, which is the cheapest check they run so it usually goes first. Then your HTTP/2 frames, the settings you send, window sizes, priorities, pseudo header order. Then how you behave across the session. And underneath all of it your IP's reputation, which often matters more than the rest combined.

So headers are maybe the top fifth of it. If your headers are perfect and your handshake says python, they knew it before they read a single header.

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66aoca/)

Noice, another AMA, okay, here goes: is anti-bot detection going to get so good in the next few years that scraping without a full real browser becomes basically pointless?

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66g5se/)

Its pointless today too if the site is forcing js challenges. Some sites do some don't either you rent an api for solving the challenges on your end or you build a browser/RE'd solution yourself. But at the end of the day full request based scraping would go on like a cat and mouse game, I dont' see that ending soon.

---

<a id="q-p66gi8d"></a>
## When should someone use a tool like HttpCloak instead of Playwright or a real browser?

*Topics: Stealth & headless browsers, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

**When should someone use a tool like HttpCloak instead of Playwright or a real browser? And just as importantly, when is a browser still the only realistic option?**

**Saksham Solanki (httpcloak)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p66hyc5/)

It should be quite the opposite, try to use httpcloak (or any other tls lib) wherever possible, only go for a browser when absolutely necessary. When you want to do automation which has a lot of paths that its kinda hard to manage or an anti bot is present then browser is preferred, though even in that case you should try to have a hybrid system of doing solves with browsers and then use the cookies with a tls library to do further fetches, saves time and cost.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Thursday, August 27, at 10:30 AM GMT+3][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/comment/p5jn2v3/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Saksham Solanki (httpcloak), Web Scraping Insider AMA #6: "Why Is My Scraper Getting Blocked? with Saksham Solanki, Creator of httpcloak" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-08-27). https://www.reddit.com/r/WebScrapingInsider/comments/1vwtlyn/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
