---
ama: 15
title: Where Do Residential Proxies Come From? with Jason Grad of Massive
guests:
- reddit: codeninja23
  name: Jason Grad
  company: Massive
  role: Co-Founder & CEO
date: '2026-10-29'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/
article: https://scrapeops.io/blog/where-residential-proxies-really-come-from/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- ai-agents-and-llms
- scaling-and-infrastructure
- legal-and-compliance
- scraping-business-and-careers
questions_answered: 22
---

# AMA #15: Where Do Residential Proxies Come From? with Jason Grad of Massive

**Guests:** Jason Grad (Co-Founder & CEO, Massive)  
**Date:** 2026-10-29 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Legal & compliance](../topics/legal-and-compliance.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/where-residential-proxies-really-come-from/). This file is the cleaned source transcript.

**Credit:** answers by Jason Grad (Massive), from **Web Scraping Insider AMA #15** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [Curious how you actually audit consent when SDKs get bundled into third-party apps.](#q-19rqqaj3beyas)
2. [Marketing makes all of it sound easy, so where does it actually hurt?](#q-19rs0nd0c5pgh)
3. [Did the industry actually change how it sources ips or did the marketing just move on?](#q-19rtihk5nfggz)
4. [When a provider says "all our users explicitly opted in", who exactly is the user in that sentence?](#q-19rtqbk0rwkrk)
5. [What genuinely has to stay confidential in residential proxy sourcing, and what could providers disclose without hurting their business?](#q-19rtrckmlapep)
6. [So, there are hundreds of proxy brands. How many genuinely independent supply networks sit underneath them?](#q-19rtsggs7nn6r)
7. [What I can't see from outside is how much of the network it represents. Are these programmes usually the main source of supply?](#q-19rtt4aitgjl1)
8. [How close are we to real independent verification of sourcing?](#q-19rttpda6usyq)
9. [Residential proxy is basically somebody's home internet being used by a company they never met, right?](#q-19rtue5o8p7vn)
10. [Every vendor deck we get now says "infrastructure for AI agents". What has actually changed underneath that positioning?](#q-19rtvk4ywcnxc)
11. [If websites start giving recognised agents a direct route in, does that grow the residential proxy market or remove some of the need for it?](#q-19rtvlic9lp9f)
12. [What are the three questions you ask next?](#q-19rtwiz0sp3xe)
13. [A bit of a non standard question but who do you think could greatly reduce the residential proxy supply?](#q-19rtx7oxd6gwz)
14. [To kick things off, I'd love to start with a quick one from me: How did you end up building a residential network?](#q-19rty7prpnnkw)
15. [What separates a good provider from a good marketing team?](#q-19rtz8scrnj8h)
16. [Where does most residential proxy supply actually come from today?](#q-19ru0rq7bk7xc)
17. [If a partner app gets suspended or terminated, as you described, what happens to the exits it was supplying?](#q-19ru1xg7j23ac)
18. [When I look at residential proxy plans, they all say things like millions of real IPs, but i honestly don't know where those… Whose devices are they?](#q-19rn9eeizr1nk)
19. [So basically what I'm asking is, is sketchy ipv4 leasing providers the most common source compared to companies tricking people into…](#q-19rnerfcp8j6q)
20. [Massive lets you pick a device type (mobile, common or tv), so what does the pool actually look like?](#q-19roelgdq5yjk)
21. [Can you give one concrete job where an ISP proxy is clearly better than residential, and one where targeting by ASN fixed a real problem?](#q-19rork82rzoyq)
22. [How do you choose which exit serves my request, and what stops a node from being used too heavily, or by two customers on the same target?](#q-19rq97hjrmrl1)

---

<a id="q-19rqqaj3beyas"></a>
## Curious how you actually audit consent when SDKs get bundled into third-party apps.

*Topics: Residential, ISP & mobile proxies*

**Asker:**

curious how you actually audit consent when SDKs get bundled into third-party apps. it feels like once you're a step removed from the end user, verifying what they truly opted into gets pretty murky

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtynrp56fc0/)

Before the SDK goes live in a partner app we review the build: consent screen text, equal Accept/Skip buttons, nothing pre-selected, app works if the user declines, opt-out works immediately, and the SDK doesn’t start before consent (including after a reboot).

We also require the partner’s terms and privacy policy to describe the program. Builds that fail don’t ship until fixed.

Then, we monitor those apps and suspend or terminate if they violate our policies.

---

<a id="q-19rs0nd0c5pgh"></a>
## Marketing makes all of it sound easy, so where does it actually hurt?

*Topics: Scraping businesses, careers & the market*

**Asker:**

Marketing makes all of it sound easy, so where does it actually hurt? If you strip the marketing away, what is genuinely hard to build in your business?

The proxy technology, getting distribution through apps, persuading people to participate, keeping devices available, or acquiring supply in the right countries?

Which part do outsiders consistently underestimate?

**Asker:**

The part I would stress test is defensibility?

Say a competitor approaches the same app partners next quarter with a better deal.

What stops them, and what makes that supply defensible?

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtym8i2y90j/)

The moat is distribution. We only use heavily vetted 3rd party partners. Our core focus is in  our own apps we build and distribute or apps who are exclusive partners.

It's true a competitor can approach one of our partners, which is why we do not disclose partner names but defensibility is in controlling our own apps and our own distribution channels.

---

<a id="q-19rtihk5nfggz"></a>
## Did the industry actually change how it sources ips or did the marketing just move on?

*Topics: Scraping businesses, careers & the market, Choosing & benchmarking proxy providers, Legal & compliance*

**Asker:**

hey boss, full disclosure first, we sell proxies so i have skin in this one :D

2 separate things. first, a few years ago everybody competed on how many millions of ips they had, and now every homepage says 100% ethically sourced, which i can verify about as well as i could verify the pool number. did the industry actually change how it sources ips or did the marketing just move on? do customers really evaluate these claims, or do price and success rate still decide who gets the deal?

**Asker:**

second, have you ever seen a customer reject a cheaper or better performing provider because of its sourcing? or does that basically never happen? my bet is it basically never happens, prove me wrong lol

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtybw4557vm/)

It used to never happen.
Now, since it carries infrastructure and legal risks, it is starting to happen more. For example, questionnaires about sourcing are getting longer.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtya7vys2zm/)

The industry doesn't seem to have changed, just the marketing message.

On the other hand, our message never changed. We, at Massive, started the "100% ethically sourced" message, and everyone copied it.

We've been compliant and gotten consent from day 1.

---

<a id="q-19rtqbk0rwkrk"></a>
## When a provider says "all our users explicitly opted in", who exactly is the user in that sentence?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

I want to be careful with the wording here, because "opt-in" carries a lot of weight in provider marketing and I may be reading it too narrowly.

When a provider says "all our users explicitly opted in", who exactly is the user in that sentence? The person whose connection carries the requests, the app developer who integrated an SDK, a device manufacturer, an upstream supplier? Where do providers stretch the meaning of opt-in, and what should that claim actually guarantee?

A related case I would like your view on. Someone agrees to share "unused device resources" but would not recognise that their connection is being sold as a residential proxy. Would you consider that informed consent?

Thank you for taking the time with this one.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtyprezh7ok/)

The user in this case is the person who downloaded an app with our SDK inside, saw our consent screen and consented to our bandwidth sharing offer.

Our consent language is explicitly clear about what resources are used and for which purpose, you can see full examples at <https://www.joinmassive.com/consent>

**Asker:**

Checked. 🙏 With my privacy/compliance lens, that is a real step up from the usual buried EULA clause. My lingering concern is how clearly "pages for AI" and "traffic for third parties" land with non-technical users. The checklist is strong; still is there any comprehension testing or audit done with users that they actually saw and accepted these specific uses? not just clicked through the text.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru2wpmb6giq/)

This is a very challenging question. We're limited by the screen space we can show the user during installation, so we link to more detailed EULAs, Privacy Policies, and other relevant technical information.

Our consent process started with AppEsteem for certifications of our Windows applications; since they don't do anything beyond Windows right now, we applied the same standards to other platforms (including smaller-screen devices).

We also created the consent and FAQ pages for our end users to help educate them as much as possible. Our strongest defense is that users can disable or clean-uninstall at any time without hindrance, and nothing is left on their device afterward.

---

<a id="q-19rtrckmlapep"></a>
## What genuinely has to stay confidential in residential proxy sourcing, and what could providers disclose without hurting their business?

*Topics: Residential, ISP & mobile proxies, Scraping businesses, careers & the market*

**Asker:**

*"Our sourcing is ethical, but we cannot tell you where it comes from"* is a sentence I would read 3x times. What genuinely has to stay confidential in residential proxy sourcing, and what could providers disclose without hurting their business?

At what point does "commercial sensitivity" become a convenient excuse?

**Asker:**

Second question, and apologies for splitting it. Without naming individual partners, could providers publish a breakdown by acquisition channel, device type or share sourced directly? Is there a good reason that is not standard practice? I suspect the answer can be more of : it depends, but I would love to hear what it depends on.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1svut2hwg/)

**What has to stay private?**

Partner app names, per-app volumes and payouts, and anything granular enough to fingerprint. Publish those and anti-bot vendors block the app while competitors outbid you for the partner.

**What doesn’t?**

The consent screen, what users get in return, how opt-out works, what’s collected, who audited what, and how many customers you reject. We publish that last one. None of it helps a competitor or a detector.

**When it becomes an excuse?**

When the withheld item wouldn’t help anyone poach a partner or block an IP, but it’s still secret.

**The breakdown?**

Ranges by channel, device type and direct-sourced share, published quarterly, would be safe. It isn’t standard because:

* There are no shared definitions
* Nobody audits the numbers
* The direct-sourced figure would expose who’s reselling someone else’s pool

That’s why we push for shared standards. Until something requires disclosure, “trust us” stays the default.

---

<a id="q-19rtsggs7nn6r"></a>
## So, there are hundreds of proxy brands. How many genuinely independent supply networks sit underneath them?

*Topics: AI agents, LLMs & AI-powered scraping, Scaling & infrastructure*

**Asker:**

We pull public reviews and app-store complaints into one place so support can spot recurring issues before the queue floods. Last year we added a second provider "for redundancy", and then both of them went bad on the same review site in the same week. Agents ended up working off old numbers for days.

So, there are hundreds of proxy brands. How many genuinely independent supply networks sit underneath them? If I buy from three providers for redundancy, could I be buying the same supply three times? How much can a customer actually find out about that from the outside?

And does shared supply always mean shared problems? Could two providers using many of the same IPs still perform and recover differently? Or maybe I am overthinking this, just call me out.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtzv9rrx4io/)

**How many genuinely independent supply networks?**

I believe less than 10 and if you want a supplier who doesn't mix or aggregate pools, it's even less. We may be the only ones at Massive.

**You didn't ask but implied, how to vet?**

You should ask "What share of your supply comes from your own apps, partner apps, and third-party suppliers?" You can also add terms to the contract around the supply needing to be directly from the provider. More here: <https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtza4tkh89u/>

**And does shared supply always mean shared problems? Could two providers using many of the same IPs still perform and recover differently?**

Different suppliers can have their own SDKs, so even if applied across the same IPs, behave wildly differently. Further, sharing an IP between two pools/providers doesn't necessarily mean anything bad happened. For example, one user could have installed an app from two different providers.

---

<a id="q-19rtt4aitgjl1"></a>
## What I can't see from outside is how much of the network it represents. Are these programmes usually the main source of supply?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Providers often point to a bandwidth sharing app where people knowingly earn rewards. That is easy to understand. What I can't see from outside is how much of the network it represents.

* Are these programmes usually the main source of supply?
* Or can they be a reassuring shop window for a much larger network acquired through other channels?
* What could a provider disclose to show how much of its network actually comes through the programmes it advertises?

Share of delivered traffic, with logs behind it, is what I would want to see. A percentage with no records behind it is just a claim.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtzmcvfrkm8/)

Fair questions.

* **Are these programmes usually the main source of supply?**

I cannot verify but I doubt it.

* **Or can they be a reassuring shop window for a much larger network acquired through other channels?**

I agree that's possible and plausible.

* **What could a provider disclose to show how much of its network actually comes through the programmes it advertises?**

I think I answered it here: <https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtza4tkh89u/>

**Share of delivered traffic, with logs behind it, is what I would want to see. A percentage with no records behind it is just a claim.**

Off the top of my head, a few problems I could see with that:

* Privacy problems in collecting data on users
* Commercial problems with sharing traffic of partners who may have NDAs

---

<a id="q-19rttpda6usyq"></a>
## How close are we to real independent verification of sourcing?

*Topics: Scraping businesses, careers & the market, Legal & compliance*

**Asker:**

Buyers get certifications and compliance badges, which in my world looks like a green build with zero tests behind it.. I can't tell whether anyone checked how the underlying devices entered the network.

How close are we to real independent verification of sourcing? What can be verified today, and what is still just "trust us"?

And what would a credible audit need to look at to show the claims cover the whole network, not a sample? Who sets and enforces that standard, and what stops it becoming another badge providers pay to put on the homepage?

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtzz4f6rspx/)

Unfortunately, no industry standards exist yet; the Anti-Malware Test Standards Organization (AMTSO) is developing a standardized test framework.  Some issues include what counts as a good idea versus what is legal or ethical across jurisdictions.

Massive has a public paper being disseminated to help enable an Industry standard, including what can/should be tested.  So the best thing for now isn't a "trust us," since that never works, but to look at who is trying to establish standards and making that public, as well as the industry organizations they support and participate in.

For example, I'm CEO of Massive, and one of the only CEOs in the industry who talks about this stuff, despite way bigger competitors (with plenty of comms budget) who could be more outspoken.

---

<a id="q-19rtue5o8p7vn"></a>
## Residential proxy is basically somebody's home internet being used by a company they never met, right?

*Topics: Residential, ISP & mobile proxies, Scraping businesses, careers & the market*

**Asker:**

ok I'll be honest, I got a bit lost reading about this. Residential proxy is basically somebody's home internet being used by a company they never met, right? So when a business pays for it, where does the money go?

Who gets paid between the person sharing their connection, the app developer, the network operator and any resellers? Does the person get actual money, or app features, or fewer ads, or sometimes nothing they would call pay?

And are the app partners paid per install, per active device, or for the bandwidth actually used? Does that change how they go after users? Just trying to follow one dollar from the buyer all the way down.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtz6fypedcz/)

**Here is the flow of access and money:**

User gets either a reward (ad-free experience, new features) or direct payment

Their device becomes a part of the network

Used by clients who pay the resi proxy company / network operator

Who then either pays the SDK partners or users directly

**Here is a diagram, if that helps:**

https://preview.redd.it/19m12conqeyh1.png?width=1076&format=png&auto=webp&s=af7f2205cb4db8bc50aca31d01e53adaa81d5130

**Are the app partners paid per install, per active device, or for the bandwidth actually used?**

Any of those. Depends on how the companies and app partners do business.

**Asker:**

If that's roughly right. Do you see any version of this where the person at home can easily see: "I shared X GB, earned Y, heres what my IP was used for"? App devs are getting the real payday, not the person whose router does the work.

As a small business owner, that kind of simple, itemized view is the difference between something I will recommend and something I wil l tell friends to avoid. Thanks for your answer though.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1bo2lspb9/)

It's a reasonable suggestion that we kick around here. It depends on the trade the user is making.

**I shared X GB, earned Y.**

Bandwidth-sharing apps like this exist, and we've tested some in the past, though they haven't been very popular. Users tend to want free stuff and don't look at it. We are creatures of convenience, which is why most of us have agreed to ridiculously invasive data and advertising terms for years for the most popular services on the internet.

We do have lots of our own apps and I want to bring this one back, so perhaps we will prioritize.

**heres what my IP was used for**

This is harder because it breaks the commercial terms of most partners that generate the revenue to pay for any of this. While we don't show exactly what IPs are used for, we are very clear about what they **cannot** be used for: <https://www.joinmassive.com/blocked-destinations>

---

<a id="q-19rtvk4ywcnxc"></a>
## Every vendor deck we get now says "infrastructure for AI agents". What has actually changed underneath that positioning?

*Topics: AI agents, LLMs & AI-powered scraping, Scaling & infrastructure*

**Asker:**

Hola Jason, I have one confusion. Every vendor deck we get now says "infrastructure for AI agents". What has actually changed underneath that positioning? Are AI customers asking for something meaningfully different from traditional scraping customers?

TIA

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtyykfg2gir/)

Not really but I think pre-AI, no one really understood web scraping or proxies. Now it's coming to the fore. So the new vocab makes it easier for more people to understand.

---

<a id="q-19rtvlic9lp9f"></a>
## If websites start giving recognised agents a direct route in, does that grow the residential proxy market or remove some of the need for it?

*Topics: Residential, ISP & mobile proxies, AI agents, LLMs & AI-powered scraping*

**Asker:**

Another q. from my team side. If websites start giving recognised agents a direct route in, does that grow the residential proxy market or remove some of the need for it? And what would have to change about the web for residential proxies to become substantially less necessary, do you see any realistic movement in that direction?

Gracias!

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtzet6ula1x/)

Some thoughts:

1. Sites expose info through easy-to-use APIs
2. Recognized agents a direct route could help but you still might need the resi proxies to act as a form of last meter edge CDN

The way I see it, is the web wasn't built for machines and humans want machines to do web tasks for them more than ever before. So I can't see a way they go away. But I'd like to see an accepted path or "right way" that is generally agreed upon to enable this legitimate form of monetization for users and app developers, and key web technology needed by most companies.

---

<a id="q-19rtwiz0sp3xe"></a>
## What are the three questions you ask next?

*Topics: Legal & compliance*

**Asker:**

Scenario: a salesperson has just told me everything is ethically sourced, fully opted in and compliant. This is going into a vendor risk file, so I would like to ask it properly.

1. What are the three questions you ask next?
2. What evidence would satisfy you, and which answer sounds reassuring but tells you nothing?
3. If the provider buys some of its supply from third parties, what should it be able to demonstrate about those suppliers, and where does its own accountability begin and end?

I am tempted to turn the answers into a standard RFP section, so plain wording is welcome.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtza4tkh89u/)

**1. *Four follow-ups**

* Show the consent screen a device owner sees for each platform.
* What must every supply partner agree to and show before joining?
* What do you block, and what happens when someone reports abuse or opts out?
* What share of your supply comes from your own apps, partner apps, and third-party suppliers?

**2. Evidence**

* Consent screen wording
* The partner requirements
* A SOC 2 report or similar third-party audit, with scope stated
* Written policies: acceptable use, blocked ports and destinations, abuse handling

Reassuring but empty:

* “Ethically sourced,” “fully opted in,” “compliant”
* “We vet our partners” with nothing behind it
* “Certified” with no scope

**3. Third-party supply**

It should be able to show:

* A written standard every partner must meet
* Contracts that require it
* That it can suspend a partner directly

**Asker:**

Marketing cries; compliance quietly updates the checklist.

This gives me actual fields I can ask vendors to fill: what data they log, how long they retain it, and who signs off internally.

Cheers!

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru12hm54qhu/)

That's exactly right. You can also ask for reps and warranties in their DPAs.

---

<a id="q-19rtx7oxd6gwz"></a>
## A bit of a non standard question but who do you think could greatly reduce the residential proxy supply?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Welcome to the sub Jason!

A bit of a non standard question but who do you think could greatly reduce the residential proxy supply?

Who has the most power to reshape the market between app stores, ISPs, device manufacturers, security companies or regulators?

What decision by one of those groups would cause the biggest disruption? I'm interested in where you think the industry is actually most vulnerable today

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1loqk09id/)

The answer is always the platforms and operating systems. We saw that play out with Google Play on Android and earlier this year with WebOS and Tizen.

---

<a id="q-19rty7prpnnkw"></a>
## To kick things off, I'd love to start with a quick one from me: How did you end up building a residential network?

*Topics: Residential, ISP & mobile proxies, Choosing & benchmarking proxy providers*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rty7prpnnkw/)

Welcome to the AMA, u/codeninja23! Thanks for taking the time to join us today.

Most people buying residential proxies only ever see the product side: pool size, success rates, a price per GB. You see the other side, where the IPs actually come from, which makes this a good chance to get past the homepage version.

The community has already come in with plenty of questions on sourcing, consent, pricing and who really owns the supply, so feel free to pick whichever ones you find most interesting.

To kick things off, I'd love to start with a quick one from me:

**How did you end up building a residential network?** After Cheerful Giving, what pulled you into the supply side of this market, and what surprised you most once you were running it?

Looking forward to hearing your perspective and seeing where the community takes the discussion!

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtyhr8q6omc/)

My co-founder, Brian Kennish, was OG Google, then left Google to build pro-privacy products, including Disconnect. He then built a number of apps, with millions of users, including AdBlock Fast. He couldn't monetize (nor did he want to) with ads and paywalls, which don't make sense for apps/products with lots of free alternatives.

The origin of Massive was an SDK so people could pay and developers could make money online without ads or paywalls. This was directly to solve Brian's own problem. We saw we could monetize spare computing resources, like idle CPU, GPU, storage, bandwidth, etc.

After years of experimenting, we finally landed on bandwidth and a residential IP address as the valuable resource we could sell using our edge network of commodity, non-persistent hardware.

---

<a id="q-19rtz8scrnj8h"></a>
## What separates a good provider from a good marketing team?

*Topics: Scraping businesses, careers & the market, Residential, ISP & mobile proxies*

**Asker:**

Hey Hey Hey.. THANKS FOR AMA! Jason love what you are doing with Massive with sdk integration. Thanks for making the web more open. Btw, i treat the proxy as one box in the middle of a workflow: request goes in, page comes out. When the output goes weird I can never tell if the box is the problem, and every provider says the box has clean IPs, ethical sourcing and excellent success rates.

**So what actually separates a good provider from a good marketing team?** How much is the underlying supply, and how much is what they do with it *(scoring, filtering, traffic allocation, session management)*? Where would you look first?

Last bit i promise. can excellent filtering and network management make up for mediocre supply, or is there a ceiling you simply cant engineer your way past?

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru070sg4t2b/)

**What separates a good provider from a good marketing team?**

Well, first I'd ask if the provider can answer the questions from a prior response to see how they build their network:

<https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtza4tkh89u/>

Ultimately, there is so much marketing nonsense in this industry, you have to test providers and see what their performance is and how responsive and accurate their support is in order to know which to work with.

**Can excellent filtering and network management make up for mediocre supply?**

I'd say that the tech in the middle can do a lot of work. Ultimately, it's really specific to the requirements of your use case. Feel free to reach out privately via LinkedIn or X and share more details that you might not want to share here.

---

<a id="q-19ru0rq7bk7xc"></a>
## Where does most residential proxy supply actually come from today?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Interesting AMA, While reading my answer here I noticed I still can't picture the bigger split.

Where does most residential proxy supply actually come from today? Is it bandwidth sharing apps, SDKs inside mobile and smart TV apps, device makers, deals with ISPs, or something else? Even a rough ranking would help me a lot, I keep finding blogs that say different things.

What would surprise people who buy proxies but have never seen the supply side?

And has the mix changed over the last few years? Are there ways of getting devices that used to be big but are getting harder now?

Thanks again, this thread is teaching me more than the any docs can ever do

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1h5i8mjhg/)

**Where supply comes from (rough industry estimate; nobody publishes audited numbers):**

1. SDKs inside desktop, mobile and smart TV apps. The bulk of it.
2. Bandwidth-sharing “earn” apps.
3. Providers’ own apps.

---

<a id="q-19ru1xg7j23ac"></a>
## If a partner app gets suspended or terminated, as you described, what happens to the exits it was supplying?

*Topics: Choosing & benchmarking proxy providers*

**Asker:**

Jason you said earlier here that the way to know a provider is to test it and look at the performance, so I am asking this from reporting sid.

If a partner app gets suspended or terminated, as you described, what happens to the exits it was supplying?
Does that capacity just disappear from the pool overnight, and would a customer ever be told? What worries me is the quiet change. Same plan, same price per GB, but the country or device mix underneath shifts for a week and my success rate drops with no line in a changelog. **What would you tell an analyst to log from day one, so they can spot a supply change in their own data before it shows up in a stakeholder report?**

That connects to cost, which is the part leadership actually asks me so I keep price per GB next to cost per usable record for each provider, and the expensive GB did not always give the cheaper record. So when is a more expensive gigabyte buying something real (supply, vetting, performance), and when is it branding or another intermediary’s margin? When is the cheap option perfectly adequate? And does responsible sourcing necessarily cost more, or can it also become a convenient justification for a premium?

Then my usual hobby question, I like to ask this to pick cool things for my arsenal. Since sourcing questionnaires are getting longer, and that AMTSO is working on a test framework for this market. Vetting a provider must be turning into a workflow of its own.

**What small tools have quietly become part of your daily workflow over the last year?** Open-source repos, Chrome extensions, bookmarklets, a script in your arsenal, anything. Maybe something you use to check an exit IP, compare two providers or spot-check a pool. And which ones made a measurable difference? Faster debugging, fewer failed requests, shorter investigation time.

Doesnt have to be proxy or scraping related at all. Just the random little tool that saves an hour a week is usually more interesting than the big names.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru2hzrctcf6/)

**If the partner app gets suspended or terminated, what happens to the exits it was supplying?**

They are removed from the network. If it could impact performance, we would tell the affected clients.

**Cheap vs expensive?**

You have to test and make that determination. But you should deeply question the provenance of supply with a price that is "too good to be true."

**Does responsibly sourcing cost more?**

100% costs more and is way harder. There is a huge difference between offering awesome apps and paying for marketing/distribution or paying SDK partners vs. botnetting users.

When you do things the right way, you have to pay for each user in one way or another. Botnet operators don't care; they are getting paid for using the network as a whole.

**Tools I use?**

We have tons of agents working in various workflows across the company and have also built our own proprietary tools that boost efficiency, like a team map tool I built to help our remote-first team understand where everyone is, and an LLM Knowledge Base we use to have AI/agent-integrated SOPs across the org.

---

<a id="q-19rn9eeizr1nk"></a>
## When I look at residential proxy plans, they all say things like millions of real IPs, but i honestly don't know where those… Whose devices are they?

*Topics: Residential, ISP & mobile proxies, Legal & compliance*

**Asker:**

Hi Jason, thanks for doing this! sorry if this is a basic one.

When I look at residential proxy plans, they all say things like millions of real IPs, but i honestly don't know where those IPs come from. Whose devices are they? And do those people actually know their connection is being used?

**For someone just starting out, how can I tell if a residential proxy network is sourced properly, and what should I look for before choosing one?**

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru0d4go62w4/)

Good questions. I think I answered pretty thoroughly in another thread. Here is the link:

<https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19rtza4tkh89u/>

> **Referenced answer — Jason Grad (Massive):**
>
> **1. *Four follow-ups**
>
> * Show the consent screen a device owner sees for each platform.
> * What must every supply partner agree to and show before joining?
> * What do you block, and what happens when someone reports abuse or opts out?
> * What share of your supply comes from your own apps, partner apps, and third-party suppliers?
>
> **2. Evidence**
>
> * Consent screen wording
> * The partner requirements
> * A SOC 2 report or similar third-party audit, with scope stated
> * Written policies: acceptable use, blocked ports and destinations, abuse handling
>
> Reassuring but empty:
>
> * “Ethically sourced,” “fully opted in,” “compliant”
> * “We vet our partners” with nothing behind it
> * “Certified” with no scope
>
> **3. Third-party supply**
>
> It should be able to show:
>
> * A written standard every partner must meet
> * Contracts that require it
> * That it can suspend a partner directly

---

<a id="q-19rnerfcp8j6q"></a>
## So basically what I'm asking is, is sketchy ipv4 leasing providers the most common source compared to companies tricking people into…

*Topics: Residential, ISP & mobile proxies*

**Asker:**

I heard there's a company called Web logic that sells ipv4 space and people abuse it to set any geo locations they want like the ipv4 space leasing space is prone to massive abuse and a lot of this is how residential proxy's get created like yeah some companies have subsidiary company's that have a special tos that has people sharing bandwidth like we seen in the past with hola VPN browser extension being a sister company to luminati or bright networks whatever it's called now. So basically what I'm asking is, is sketchy ipv4 leasing providers the most common source compared to companies tricking people into sharing their residential IPS with these sketchy bandwidth sharing agreements?

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru0kf9ila1x/)

It sounds like you're conflating two different things. **Static residential proxies** rather than **rotating residential proxies**.

IPv4 leasing is for a different type of product, called either data center proxies or ISP proxies (aka static residential proxies), where they get assigned to a data center, with or without bandwidth provided by a major ISP.

In the old days, it used to be the case that some proxy providers sold these as "rotating residential proxies" that were supposed to come from real people's consented devices, and would mix them in.

I don't believe that works anymore, as anti-bot tech has evolved. This predates Massive a little. Not sure the prevalence now.

---

<a id="q-19roelgdq5yjk"></a>
## Massive lets you pick a device type (mobile, common or tv), so what does the pool actually look like?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Hey Jason, a curious one from the data side. Massive lets you pick a device type (mobile, common or tv), so what does the pool actually look like? Roughly what share of US exits fall in each? What counts as a tv node, and does common include TV or only the rest? Does success or session stability change by type? And when would you tell someone to pick type-tv, or avoid it? Do any targets treat TV or mobile exits differently from common ones? If exact numbers are too much to share, even a rough split works.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1ewf1afxc/)

**What counts as a TV node?**

A smart TV running an app with our SDK that received the user's consent to share their bandwidth. Common is desktop only, so TVs sit in their own pool.

**Does success or stability change by type?**

The type changes the exit, not your request, but the devices behave differently:

* TVs tend to stay plugged in and online on home Wi-Fi for long stretches, which usually suits longer sticky sessions.
* Mobile devices sleep and switch networks more often, so sessions tend to be shorter.
* Desktop (common) is the sensible default for most work.

**When to pick TV?**

When session length and stable home-broadband exits matter more than pool size.

**When to avoid TV?**

When you need the widest rotation, or narrow city-level geo where a smaller pool runs thin.

**Do targets treat them differently?**

Sites mostly judge the IP, its ASN and your own fingerprint, not the device behind the exit.

**Asker:**

So my Netflix box is now a data center. Do you expose any metrics so buyers can actually see average session duration by node type over time?

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru3ceo2arkz/)

**Do you expose any metrics so buyers can actually see average session duration by node type over time?**

Average session duration depends on the user, but average active time per day per device can be as follows:

* Smart TVs can be active up to 18 hours per day
* Desktop computers can be active around 9-10 hours per day
* Mobile devices can be active around 6-7 hours per day

**Asker:**

Thanks for that breakdown, TV = longlived sticky, mobile = flaky rotation.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru35e4dvc4i/)

Mobile not as flaky as you would think. But hard to predict.

---

<a id="q-19rork82rzoyq"></a>
## Can you give one concrete job where an ISP proxy is clearly better than residential, and one where targeting by ASN fixed a real problem?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Hi Jason, I will try to make sense of my question here, we track competitor prices on marketplace pages, and a while back a cheaper EU-heavy pool won our generic bench , then Amazon started treating the traffic like its a datacenter traffic. So got a week of stale SKUs cost more than the savings.

Since then i look at ASN, not just country. Can you give one concrete job where an ISP proxy is clearly better than residential, and one where targeting by ASN fixed a real problem?

How is ISP supply built, and how is it different from the SDK devices? And for a logged in account that has to stay stable for a month, which of the three would you pick?

Thanks, really appreciate you participating in AMAs.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru0zg503485/)

**Can you give one concrete job where an ISP proxy is clearly better than residential, and one where targeting by ASN fixed a real problem?**

If you need the same IP without rotation to persist long-term, ISP would generally be a better fit. You will see why in the answer to your next question.

**How is ISP supply built, and how is it different from the SDK devices? And for a logged in account that has to stay stable for a month, which of the three would you pick?**

ISP proxies, aka static residential proxies, are IP addresses that are assigned to a data center with a line hooked up to an ISP provider. This is not a person's device. It somewhat mimics a real device bc it is an IP connected to an ISP, like a user would have, but there is no actual user device.

Residential proxies, aka rotating residential proxies, are IP addresses from real user devices that have (in our case) opted in to share their IP address and bandwidth in exchange for a reward or payment from one of our own apps or an app partner.

For really long-persisting workflows, ISP would generally make sense. For resembling human devices and activity as much as possible, residential typically better.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru1idt7jhus/)

**Update:** you can get longer sessions from rotating residential proxies, for example, by targeting TVs. Feel free to reach out privately.

---

<a id="q-19rq97hjrmrl1"></a>
## How do you choose which exit serves my request, and what stops a node from being used too heavily, or by two customers on the same target?

*Topics: Residential, ISP & mobile proxies*

**Asker:**

Two exits in the same pool can both be online and still be useless against one target. How do you choose which exit serves my request, and what stops a node from being used too heavily, or by two customers on the same target?

Also, how often do your IPs show up in proxy-detection feeds like synthient or proxydetect, and what happens when they do? And how long does a node rest after heavy use? At 10x traffic this is usually where the problems start for us.

**Jason Grad (Massive)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/comment/19ru21jqpwt29/)

Routing and load logic is the one area we don’t publish in detail. It’s the same reason we keep partner names private: a public map of how exits get picked is a map for detection vendors and for anyone trying to game the pool.

What I can say:

**Exit choice:** you control geo, device type and sticky sessions (up to 24 hours on the same exit). “Useless IP” is a bit of a misleading idea on a residential pool that constantly rotates. You can have the cleanest IP on the network and still get caught with a bad fingerprint. More often than not, the block is about the request, not the exit.

**Detection feeds:** every residential network appears in them to some degree, since that’s what they’re built for. What matters is how fast a flagged IP stops hurting your requests, and whether the customer who burned it gets dealt with. We vet customers carefully because abusive traffic is what lands IPs in those feeds in the first place.

**At 10x:** a sudden 10x on one target is the fastest way to burn a pool. Ramp gradually, spread across geos and sessions, and the pool holds up much better.

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Jason Grad (Massive), Web Scraping Insider AMA #15: "Where Do Residential Proxies Come From? with Jason Grad of Massive" (r/WebScrapingInsider, 2026-10-29). https://www.reddit.com/r/WebScrapingInsider/comments/1xf9hdj/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
