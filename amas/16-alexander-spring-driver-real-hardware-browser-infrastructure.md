---
ama: 16
title: Can Real Hardware Beat Anti-Bot Systems? with Alexander Spring of Driver
guests:
- reddit: Extreme-Monk3399
  name: Alexander Spring
  company: Driver
  role: Founder
date: '2026-11-04'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/
article: null
topics:
- residential-and-mobile-proxies
- anti-bot-systems
- fingerprinting-tls-http2
- stealth-and-headless-browsers
- captchas
- ai-agents-and-llms
- scaling-and-infrastructure
- legal-and-compliance
- mobile-apps-and-hidden-apis
questions_answered: 9
---

# AMA #16: Can Real Hardware Beat Anti-Bot Systems? with Alexander Spring of Driver

**Guests:** Alexander Spring (Founder, Driver)  
**Date:** 2026-11-04 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/)  
**Topics:** [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Legal & compliance](../topics/legal-and-compliance.md), [Mobile apps & hidden APIs](../topics/mobile-apps-and-hidden-apis.md)

> This file is the cleaned source transcript. The AMA Insights analysis on [scrapeops.io/blog](https://scrapeops.io/blog/) is coming soon.

**Credit:** answers by Alexander Spring (Driver), from **Web Scraping Insider AMA #16** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [Is there anything a normal website can observe about a consumer computer that you fundamentally cannot reproduce in software?](#q-19s106i12i1ky)
2. [What can Playwright, Puppeteer or an AI agent still do that gives the automation away?](#q-19s46fa3milc5)
3. [Say you run a patched Chromium browser the obvious automation flags are handled and you use a decent residential… What still gives that setup away?](#q-19s4jow58v3b6)
4. [Do you actually need a whole consumer PC for this, or just the right GPU and software environment?](#q-19s2t4bdekfpd)
5. [What stops an anti-bot company from buying access to your service, studying the environment and learning to recognise it?](#q-19s48blliu8w4)
6. [Do you think software-based browser stealth will still be enough for most scraping workloads in a few years, or will genuine devices and…](#q-19s5831bqjvyc)
7. [First off, could you tell us a bit about Driver.dev, what it does and who you're building it for?](#q-19s5a86qk5a4g)
8. [How much of the improvement from your infra comes from the hardware and how much from the network?](#q-19s5bc37baxdu)
9. [Do we use RAM too?](#q-19s5c3amo14sh)

---

<a id="q-19s106i12i1ky"></a>
## Is there anything a normal website can observe about a consumer computer that you fundamentally cannot reproduce in software?

*Topics: TLS, HTTP/2 & browser fingerprinting, Stealth & headless browsers, Scaling & infrastructure*

**Asker:**

Is there anything a normal website can observe about a consumer computer that you fundamentally cannot reproduce in software?

Putting hardware attestation aside for a moment, could a sufficiently well engineered browser on server infrastructure look equivalent? Or are there specific checks where software spoofing hits a hard limit?

For the things that are technically possible to reproduce, what usually makes that approach impractical: runtime overhead, engineering effort, keeping outputs consistent, or patches breaking after updates?

Thanks r/WebScrapingInsider and Alexander, for hosting this AMA.

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5dpmhv4ps4/)

Technically everything can be reproduced by software. This includes hardware attestation, though we're talking about HSM/TEEs that are magnitudes more difficult to crack.

The main reasons for impracticality are patches breaking, compliance, and cost at scale. LLMs have accelerated how quickly someone can build software to present itself as real to a site.

If you're considering anything below, it can become impractical.

- Things breaking for hours - days on end
- Large orgs plan to use your product, do they want to be associated with compliance risk of faking to bypass or sketchy IP addresses?
- Is it really cheaper at scale if you're burning billions of tokens weekly to keep things running at a likely lower success rate than real devices?

---

<a id="q-19s46fa3milc5"></a>
## What can Playwright, Puppeteer or an AI agent still do that gives the automation away?

*Topics: Stealth & headless browsers, AI agents, LLMs & AI-powered scraping*

**Asker:**

Hola Alexander, I have one confusion with this.

Suppose I automate Chrome on my own Windows PC over my home connection. The browser, hardware and IP are all legitimate. What can Playwright, Puppeteer or an AI agent still do that gives the automation away?

Is the bigger issue how the framework controls the browser, how individual actions are executed, or the overall behaviour of the session?

TIA

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5e1ez0gltu/)

Generally speaking, automation is always software, with the exception of touch machines (usually for mobile, still rare).

These frameworks mentioned aren't built for stealth. Antibot vendors build detection vectors from patterns they notice like Runtime.enable. A normal user isn't sending that.

Everything can be exploited. The goal for stealth should be something minimal. That means the events it's firing, the actions used, etc. Then if it's still getting caught out, you can humanize further from there. Start with a clean slate.

Nice thing is it's software, give it to an LLM, iterate with some good instructions, you'll likely find success.

---

<a id="q-19s4jow58v3b6"></a>
## Say you run a patched Chromium browser the obvious automation flags are handled and you use a decent residential… What still gives that setup away?

*Topics: Stealth & headless browsers, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Welcome to the sub Alexander!

Some questions on patched browsers:

1. Say you run a patched Chromium browser the obvious automation flags are handled and you use a decent residential proxy. What still gives that setup away?
2. Can you give a couple of concrete examples of leaks that survive typical stealth patches especially ones developers would not find by checking navigator properties?
3. Could you walk through one of those examples from detection to fix? What does the website measure, why does the patched browser return something suspicious, and where in the stack do you correct it?

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5fq9hfnuro/)

1. The fact that it's patched is the problem. Especially if it's a public project, those are being reviewed weekly by antibot researchers. Those patches are in essence lies, so when an site updates to catch more lies, you might get pushed past that risk score to where they block/challenge. Could also get detected on the automation/framework side.

2. The easiest by far is webgl and canvas. Automations rarely use real gpus, nonetheless consumer grade ones. So if you do a dynamic/live rendering challenge those pixels aren't going to match.

3. From what we do at Driver, not really. We don't fake details. But you could check the github issues of any public patched browser and likely find plenty of cases reported by users and the PR of fixes.

---

<a id="q-19s2t4bdekfpd"></a>
## Do you actually need a whole consumer PC for this, or just the right GPU and software environment?

*Topics: TLS, HTTP/2 & browser fingerprinting, Stealth & headless browsers, Scaling & infrastructure*

**Asker:**

getting my questions raaidy

**Asker:**

Okay so do you actually need a whole consumer PC for this, or just the right GPU and software environment?

Like could a server CPU paired with a consumer GPU and Windows give a convincing browser environment?? Curious which parts matter to what a website can see and which are mostly irrelevant 😅

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5d2d8dm4qt/)

The locale, operating system, and gpu portion of hardware are the most important. So yes, what you mentioned would likely have good success.

---

<a id="q-19s48blliu8w4"></a>
## What stops an anti-bot company from buying access to your service, studying the environment and learning to recognise it?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting, Scaling & infrastructure*

**Asker:**

Hello Alexander, Hello Ian,

Alex, What stops an anti-bot company from buying access to your service, studying the environment and learning to recognise it?

I can see why real hardware removes some inconsistencies. But the fleet could still have common configurations and automated traffic patterns.

1. What becomes more durable with your approach?
2. What still needs regular maintenance?

Thanks for joining.

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5ecwiejpms/)

Nothing stops them, they actively do. The goal is to continue diversifying hardware as we expand and innovate with hardware-backed solutions that offer variance to fingerprints like GPU-over-IP.

Our environments are nearly identical to if you bought a computer from best buy, plugged it in at home, and launched a fresh Google Chrome. So that makes it more difficult to fingerprint exactly, though definitely not impossible, but they're probably going to get a lot of false positives if actively blocking.

Most of our maintenance is relating to hardware, operating systems. Constantly improving on how we handle things like an unexpected Windows or gpu driver update, etc.

**Asker:**

About surprise windows/gpu updates is what scares risk teams. If a patch subtly shifts rendering or timing outputs, the environment we documented in our DPIA is now wrong.

Do you pin versions and roll updates in waves, with a changelog, or is it more "best effort" right now?

Thanks again.

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5f5bc9idmo/)

I'd say best effort at keeping things pinned. Constant work catching cases where it isn't. Maintenance making sure things are up to date.

If a version change hits us, it's usually not a problem relating to web access, since many real users probably just got that update as well, more so whether it blew up the infrastructure.

---

<a id="q-19s5831bqjvyc"></a>
## Do you think software-based browser stealth will still be enough for most scraping workloads in a few years, or will genuine devices and…

*Topics: Stealth & headless browsers, Akamai, DataDome, Kasada, Imperva & other anti-bots, CAPTCHAs, Mobile apps & hidden APIs*

**Asker:**

Do you think software-based browser stealth will still be enough for most scraping workloads in a few years, or will genuine devices and hardware-backed verification become much more important? What are you already seeing deployed that points in that direction?

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5c1465ch39/)

Software stays enough for most workloads. But hard sites are moving and a smaller part of the web will start asking for proof from a real device.

It’s already starting. reCAPTCHA can now show flagged traffic a QR code to scan with a verified phone.

**Asker:**

Splitting this one because the second part is a different kind of question.

Where do you draw the line between restrictions in native mobile apps and things that could realistically become common on the web? And please mark which parts of your answer are observed and which are predictions, I would like to tell them apart.

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5c729garnl/)

Observed: apps can require a verified device through Play Integrity and App Attest. A redirect to device level is trivial, but can block real users.

Prediction: sites won’t check every page with expensive tactics. They will ask for device proof at risky moments like signup and checkout.

---

<a id="q-19s5a86qk5a4g"></a>
## First off, could you tell us a bit about Driver.dev, what it does and who you're building it for?

*Topics: Scaling & infrastructure, Legal & compliance*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5a86qk5a4g/)

Hey Alexander, great to have you here! Excited to dig into what you've been building.

First off, could you tell us a bit about [Driver.dev](http://Driver.dev), what it does and who you're building it for?

I'm also really curious about the tech behind it. You've written about running browsers on real consumer hardware and people's own devices. How have you put that together? How much runs on hardware you own versus users' devices? And how do you get people involved and get access to those devices?

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5ctqbcurgj/)

Hey Ian, thanks for having me!

Driver is a browser infrastructure platform. In simple terms, we run a ton Google Chrome browsers on fleets consumer grade hardware.

Developers can build agents or automations that runs on the browsers. It's for anyone who (1) doesn't want to deal with stealth (2) needs a compliant solution that does not fake anything, yet works.

As for the tech, nowadays everything runs on our own device fleets in numerous datacenters. There are three components:

(1) Fleets of consumer devices running real operating systems (Windows, Android)
(2) ISP partnerships so traffic egresses from a compliant reputable network
(3) An orchestration system from running tons of browsers at scale

Together these form the Driver platform and we bake it into a single API anyone can use.

---

<a id="q-19s5bc37baxdu"></a>
## How much of the improvement from your infra comes from the hardware and how much from the network?

*Topics: TLS, HTTP/2 & browser fingerprinting, Residential, ISP & mobile proxies, Scaling & infrastructure*

**Asker:**

hey alexander, proxy guy here so take my bias into account lol

how much of the improvement from your infra comes from the hardware and how much from the network? have you compared the same browser environment over different networks, or different browser environments over the same network? eventually how much of what gets sold as "*browser stealth*" is really just better ip reputation or routing

also, if the browser runs in one country and the proxy exits in another, which inconsistencies actually matter? real users use vpns and travel too, so where does an unusual setup turn into a real detection signal?

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5eq9v15d39/)

In most scenarios, the device fingerprint matters more, it's simply the easier side to know whether a visit is blatant automation traffic.

IP addresses are nonetheless very important, but even network fingerprints are a big tell, like if your TCP fingerprint matches the device OS.

To sum it up, it's mostly fingerprints and whether a visit is coherent on all levels. If you're still getting blocked after that, probably the IP address itself.

---

<a id="q-19s5c3amo14sh"></a>
## Do we use RAM too?

**Asker:**

do we use RAM too? is it sam altman approved? does he hate you too?

https://preview.redd.it/oq3orifa6ozh1.jpeg?width=426&format=pjpg&auto=webp&s=4ce8eb7fa8d51891dcd3b0eebb3440cda8c4a8e4

**Alexander Spring (Driver)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5ev5c7cy2q/)

Since all our RAM is being used in a datacenter, he must approve. But if you run it locally, you're inefficient and selfish!

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- If hardware is the differentiator, it will be interesting to hear about the day-to-day headaches too: device churn, monitoring, abuse… · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s0pldxj7bt1/)
- If a fingerprint value looks wrong, overriding the JavaScript API seems like… But what if that leaves other parts of the environment contradicting it? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s4lmvh64l8g/)
- View in your timezone: [This Thursday, November 5, at 4:30 PM EST][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s0msymfrp1f/)
- When a website fingerprints a browser, how much of what it sees comes from the browser itself, and how much comes from the OS, the graphics… · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s2g1vbbfr7o/)
- For someone already running that kind of setup, what would you change first to improve access to protected sites? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s2mhwhikxvn/)
- What differences can a website still observe between one of those environments and Chrome running directly on a normal Windows PC? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s45cafq3wqp/)
- If you were building a browser fleet from scratch today, what would your actual stack look like? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s599jorswhu/)
- What happens to an active job when someone closes their laptop, changes networks or starts using most of the machine's resources? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s5fitrcy0ea/)
- So maybe a basic question: which hardware or OS signals have you actually seen anti-bot systems block on, not just collect? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/comment/19s75d07snwxx/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Alexander Spring (Driver), Web Scraping Insider AMA #16: "Can Real Hardware Beat Anti-Bot Systems? with Alexander Spring of Driver" (r/WebScrapingInsider, 2026-11-04). https://www.reddit.com/r/WebScrapingInsider/comments/1xlqcp4/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
