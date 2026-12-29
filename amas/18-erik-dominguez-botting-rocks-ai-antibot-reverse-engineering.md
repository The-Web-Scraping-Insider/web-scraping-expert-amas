---
ama: 18
title: The Industrialization of Anti-Bot Reverse Engineering with AI, with Erik Dominguez
guests:
- reddit: Many-Departure-7791
  name: Erik Dominguez
  company: botting.rocks
  role: Anti-bot security researcher
date: '2026-12-10'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/
article: https://scrapeops.io/blog/anti-bot-reverse-engineering-industrialized/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- cloudflare
- anti-bot-systems
- fingerprinting-tls-http2
- captchas
- ai-agents-and-llms
- scaling-and-infrastructure
- monitoring-and-data-quality
- scraping-business-and-careers
questions_answered: 21
---

# AMA #18: The Industrialization of Anti-Bot Reverse Engineering with AI, with Erik Dominguez

**Guests:** Erik Dominguez (Anti-bot security researcher, botting.rocks)  
**Date:** 2026-12-10 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Cloudflare](../topics/cloudflare.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [TLS, HTTP/2 & browser fingerprinting](../topics/fingerprinting-tls-http2.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Scaling & infrastructure](../topics/scaling-and-infrastructure.md), [Monitoring, maintenance & data quality](../topics/monitoring-and-data-quality.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/anti-bot-reverse-engineering-industrialized/). This file is the cleaned source transcript.

**Credit:** answers by Erik Dominguez (botting.rocks), from **Web Scraping Insider AMA #18** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [How good is AI actually getting at deobfuscating client-side JS?](#q-19to8rnd4laf9)
2. [So I keep seeing people say they get less anti-bot enforcement over HTTP/3, have you actually seen that yourself?](#q-19twtpds8wiyp)
3. [What can they realistically take on now that would have been a nightmare two years ago....and what is still about as slow and painful as it…](#q-19tx9nsmywlq8)
4. [When it comes to dynamic VM rotation where opcodes change every few hours, can an agent pipeline actually adapt fast enough to keep a…](#q-19tmfiksurksg)
5. [Who is getting more out of AI right now, scrapers or anti-bot vendors?](#q-19trg8cpyl4hs)
6. [If this AMA happens again in two years, what do you think will have changed most about how anti-bots work?](#q-19tupts79jq4j)
7. [I have never really tried reverse engineering an anti-bot myself, it always looked like a load of work and honestly i didnt know enough to…](#q-19tuwx7q6icxx)
8. [This might be a dumb one, but as i understand it anti-bot companies get paid to keep bots out.](#q-19twwng61ntvm)
9. [So if AI is making a lot of reverse engineering pretty routine now, what should a Junior person actually spend time learning rn??](#q-19tx6qcaon37o)
10. [Do you see it becoming a real constraint for ordinary web scraping, or is it mostly going to matter for stuff like checkout?](#q-19tx9mrtrivpg)
11. [Eric, whats the biggest change you are seeing in the anti-bot market right now?](#q-19txb6cku5zb5)
12. [Where do the coding agents usually hallucinate the worst during a reverse engineering run?](#q-19tkd9hyo70u9)
13. [On my side the repairs cost more than the original build ever did. Is that increasingly true for anti-bot work too?](#q-19tt2lyjwrev6)
14. [I test open source stealth stacks pretty much daily so do have my biases into account ;).](#q-19tunnkk7w9oi)
15. [Say a service gives you back a cookie and charges per solve, how well does that hold up in practice and when is it worth paying for vs…](#q-19tv0zkab40si)
16. [What does your reverse engineering process look like?](#q-19tvflmjy00ec)
17. [Do you believe there is such a thing as „anti-ai“ obfuscation?](#q-19tvwryrylyio)
18. [I think this is a bigger deal for the open web than people realize — I've written up the standards + legislative push, and simple actions…](#q-19twcr73lqi9x)
19. [Erik, so i tinker with this stuff on the side and my own setup for reading messy JS… - What is in your regular reverse engineering setup these days?](#q-19twg5b6747wg)
20. [What parts of reverse engineering are becoming routine with AI, and where do you still need an expert to check the result?](#q-19twoq04inls3)
21. [Can you describe your testing environment, how do you set yourself up for reverse engineering?](#q-19txa90abnc3o)

---

<a id="q-19to8rnd4laf9"></a>
## How good is AI actually getting at deobfuscating client-side JS?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

How good is AI actually getting at deobfuscating client-side JS? I mean past the easy stuff. renamed variables and string arrays are one thing, a custom bytecode VM is thst other.

**Asker:**

If it is making a real dent there, is it still worth paying a team to build and maintain a custom VM? Curious where the line sits between what AI handles in ordinary obfuscated JS and what still takes serious work, the gap looks big to me but i only see my own targets

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx6pp2pvf9c/)

Absolutely. If I were on the defensive side, I would still invest in building and maintaining a sophisticated VM, but I would approach it from a completely different perspective today.

I think there needs to be a much greater emphasis on polymorphism. Having a highly sophisticated VM whose underlying architecture remains relatively static is becoming less economically attractive. Once someone has invested the time to understand that architecture, a significant portion of that research can be reused.

Historically, the complexity of a VM was enough to create a significant barrier to entry because reverse engineering required substantial human labor. That assumption is increasingly being challenged by AI.

If you're spending months developing something that an experienced reverse engineer can understand with a few hundred dollars in AI subscriptions, you really need to reconsider the economics of that investment.

That doesn't mean abandoning obfuscation or custom VMs. It means changing how you measure their effectiveness. How much time are you buying? How much does it cost you to maintain that advantage? And are those resources producing more defensive value than they would elsewhere?

Longer term, I think we're going to see a greater emphasis on signals that are fundamentally harder to fabricate, such as hardware-backed device attestation, cryptographically verifiable claims, and established identity and reputation.

There's a fundamental difference between making a signal difficult to understand and making it difficult to reproduce. Obfuscation primarily addresses the former. I think the latter is where increasingly valuable defensive capabilities will emerge.

Of course, attestation isn't a silver bullet either. A genuine device can still be used for abusive automation. You still need behavioral analysis, server-side intelligence, and historical context to make meaningful decisions.

Personally, I'd still invest in a sophisticated VM, but the last thing I'd want as an anti-bot vendor is for my competitive advantage to depend on someone not being able to figure out what the fuck my JavaScript does. Especially given where AI is heading.

I don't think obfuscation is dead. I just think defenders need to be a lot more critical about what they're getting in return for all that engineering effort. If you're still making those investments based on what reverse engineering looked like five years ago, you're probably solving yesterday's problem.

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx6okj1ph4w/)

AI is surprisingly good at it, even when you're dealing with custom JavaScript VMs. But I think a big part of my success came from having reversed anti-bot systems by hand long before AI coding agents became a thing. I already knew what I was looking for and what needed to be done.

You can't just throw an obfuscated script at an agent and say, "Reverse this and tell me what it does." You need enough domain knowledge to break the problem down into smaller pieces and, more importantly, know whether the results you're getting back are actually correct.

Opus has easily been the most capable model I've worked with for this kind of research. It's like having an A+ senior engineer who understands almost everything you throw at him but occasionally refuses to do his job on moral grounds.

I experienced this firsthand with Shape. There were parts of the research that Opus refused to assist with, but when it came to understanding the VM, execution tracing, and program semantics, it performed considerably better than OpenAI's models and DeepSeek in my experience.

There were probably three or four occasions during the Shape project where Opus generated an entire cybersecurity assessment of what I was doing and then refused to continue. In the beginning, I used to argue with it. By the time I was getting close to finishing Shape, I was just like, "Alright, no problem. Thank you very much for your service," and I'd close the session.

As much as I like Opus and think it's an incredibly capable coding model, it honestly became exhausting. I felt like I was constantly walking on eggshells. Is it going to complain about this? Is it going to refuse to work? Is my account going to get flagged? At some point, I just got tired of having to think about all that while trying to get my research done.

I'm pretty model-agnostic. When I'm deep into a project, I'll usually have three or four different coding harnesses running at the same time. Claude Code, Codex, DeepSeek's harness, OpenCode, and occasionally CommandCode.

I cycle through subscriptions depending on my workload. When I'm not working on anything particularly demanding, I'll downgrade to the regular $20 plans, maybe keep a $100 subscription, and cancel whatever I'm not using. When I'm deep into another research project, I'll start adding subscriptions again. There's no point in paying hundreds of dollars a month for inference capacity you're barely using.

The only API I use directly is DeepSeek, and even then I'm pretty careful with it. You can rack up a surprisingly large bill if you start outsourcing everything to DeepSeek just because it's cheap and fast.

Eventually, I'd like to move toward something like Pi and have more control over my own harness rather than relying entirely on the mainstream coding harnesses.

Every time I start a new project, I like to experiment with my setup. A considerable amount of my time at the beginning of a project is actually spent figuring out what tools I want to use, how I want to structure my environment, and what I want to do differently this time around.

A lot of that is just me brainstorming with AI over voice, pasting GitHub repositories, throwing ideas at Codex, taking its responses to Opus and asking what it thinks, and going back and forth until I've broken everything down to an absurd level of detail.

Horrible practice sometimes, I know. It's something I'm actively trying to fix. I have a bad habit of endlessly optimizing how I'm going to work instead of just getting to work. Ironically, my obsession with efficiency sometimes makes me incredibly inefficient.

It also gets a little weird when you've been locked into a project for days on end. You start getting sucked into this endless AI feedback loop. At one point during the Shape project, I remember thinking to myself, "Holy shit, I've spent more time talking to AI than I've spent talking to actual human beings."

My setup is still relatively bare-bones. I have a few skills, but I think a lot of the hype around elaborate agent configurations is overrated. Understanding the strengths, weaknesses, and limitations of the models you're working with is far more valuable.

What's interesting about doing cybersecurity research right now is that sometimes the biggest source of friction isn't even the intelligence of the model anymore. It's wondering whether the damn thing is going to do the work, refuse halfway through, get your account flagged, or inadvertently sabotage hours of progress.

---

<a id="q-19twtpds8wiyp"></a>
## So I keep seeing people say they get less anti-bot enforcement over HTTP/3, have you actually seen that yourself?

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots, Residential, ISP & mobile proxies*

**Asker:**

Welcome to the sub Erik!

So I keep seeing people say they get less anti-bot enforcement over HTTP/3, have you actually seen that yourself? If there is a gap, is it mostly a rollout thing that closes once vendors catch up, and how would you test it so the protocol is the only thing that changes, same IP and same session?

A lot of residential IP providers out there still only make their requests through TCP and I'm wondering if switching to providers who use UDP would be better?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4mt5aj4lc4/)

I haven't done enough testing around HTTP/3 to give you a definitive answer. I'd recommend reaching out to my former coworker, <https://peet.ws>. He's much more knowledgeable in this area and would be a better person to answer this question.

---

<a id="q-19tx9nsmywlq8"></a>
## What can they realistically take on now that would have been a nightmare two years ago....and what is still about as slow and painful as it…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

Say one good engineer picks up a new anti-bot to reverse today. What can they
realistically take on now that would have been a nightmare two years ago....and what is still about as slow and painful as it was back then? And which models and versions are you basing that on? I would guess the answer shifts a lot between them. l assume it is always a big jump on the easy targets. Maybe not always, but often, and the gains I would trust are the ones that hold up on a hard target, past the demo

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4muib6598l/)

One of the biggest improvements for me has been the reduction in context switching between low-level implementation details and higher-level reasoning. You can delegate a lot of the tedious work now and concentrate more on the bigger picture.

The challenge is having proper guardrails, evals and verification mechanisms in place, especially when dealing with harder targets. You need to be able to independently verify that the work is correct and that you're actually making progress.

I also think a lot of it is coming down to economics now. Reverse engineering at this pace can get pretty expensive. You have to spend a considerable amount on inference to remain competitive with others operating at the same speed.

I've primarily been using Claude Code and Codex for orchestration and DeepSeek for some of the delegated workloads.

The bottleneck is increasingly shifting from how much work an individual engineer can do manually to how effectively they can orchestrate, verify and finance that work.

---

<a id="q-19tmfiksurksg"></a>
## When it comes to dynamic VM rotation where opcodes change every few hours, can an agent pipeline actually adapt fast enough to keep a…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

When it comes to dynamic VM rotation where opcodes change every few hours, can an agent pipeline actually adapt fast enough to keep a solver live in production, or is it still mostly an offline research aid

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx6xwpf943p/)

This is actually where I think the industrialization of reverse engineering gets particularly interesting.

Back in the day, you were heavily dependent on humans. Every time an anti-bot vendor pushed an update, someone had to go back, figure out what changed, and update the implementation. Now a considerable amount of that work can be handled by agents.

The thing is, anti-bot vendors aren't reinventing their entire architecture every few hours. Take Cloudflare, for example. In my experience, most changes are incremental, and a significant portion of your previous research remains applicable.Except for the most reason ones.

It's when they introduce a major architectural change that things get interesting again and you need considerably more human involvement.

What I find even more interesting is where this could eventually go. I wouldn't be surprised if we started seeing smaller, specialized models trained specifically for anti-bot research such as their scripts and sdks. Why pay for frontier-level intelligence every time you need to investigate something relatively narrow and repetitive?

Now, if you're on the defensive side and you're still operating under the assumption that reverse engineering requires the same amount of time, money, and human labor that it did a few years ago, you're probably cooked.

I'd be taking a really hard look at my own engineering pipeline. How quickly can we ship changes? How quickly can we evaluate whether those changes are actually effective? How much defensive value are we getting out of all this additional complexity?

Of course, both sides have access to AI, and defenders still have access to data and intelligence that reverse engineers don't. But having access to AI and being able to effectively integrate it into your engineering processes are two completely different things.

Ultimately, I think we're moving away from a competition between individual reverse engineers and defense engineers toward a competition between the engineering pipelines on both sides. How quickly, reliably, and economically those pipelines can operate is going to matter a hell of a lot more moving forward.

---

<a id="q-19trg8cpyl4hs"></a>
## Who is getting more out of AI right now, scrapers or anti-bot vendors?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots, Monitoring, maintenance & data quality*

**Asker:**

Hi Erik and everyone, I am posting this early, as I might not be able to make it on AMA day.

Who is getting more out of AI right now, scrapers or anti-bot vendors. I would assume it speeds up some of the research and maintenance on the scraping side.... but the vendor teams have access to the same tools and can build, test and ship changes faster.

And are those gains roughly cancelling each other out, or is one side pulling ahead? Well, maybe too early to say, but I would like to hear what you actually see

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx6zxu2qjnm/)

I think you're assuming everyone is playing on a level playing field and moving at the same pace, which isn't necessarily the case.

A lot of these anti-bot companies have been around for years. Their infrastructure, CI/CD pipelines, and engineering processes were built way before AI coding agents were a thing. Just because their engineers have access to Claude doesn't mean they can suddenly ship changes ten times faster.

There's a pretty big difference between some guy starting a project from scratch with Claude and an engineer at an established anti-bot company who has to deal with legacy code, internal policies, approvals, and all the bureaucracy that comes with it. One can spend the entire weekend rewriting his shit without having to answer to anybody.

That doesn't mean defenders are losing, though. They still have years of data and intelligence that you can't just replicate with AI. But right now, I think individuals and smaller teams are getting a lot more mileage out of AI simply because they have less shit slowing them down and less bullshit to deal with.

---

<a id="q-19tupts79jq4j"></a>
## If this AMA happens again in two years, what do you think will have changed most about how anti-bots work?

*Topics: TLS, HTTP/2 & browser fingerprinting, Akamai, DataDome, Kasada, Imperva & other anti-bots, Choosing & benchmarking proxy providers*

**Asker:**

Prediction question, so please mark which parts you already see happening and which parts are a guess (I promise not to hold you to the guesses :D ). If this AMA happens again in two years, what do you think will have changed most about how anti-bots work?

Do browser fingerprints still matter as much, or does more of the decision move to behavior, reputation, or something else? And is anything getting a lot of hype right now that you do not see moving things much? umm... that is a lot of questions from my side, FWIW the guess parts are the fun ones

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx76pjul6v4/)

Over the next two years, I think we're going to see a lot more companies bring things in-house, whether that's their own solvers, browser patches, or more of their execution stack. I think browsers will become increasingly commoditized, access to reputable proxy networks will become more restrictive, and we'll see much stricter KYC across infrastructure providers.

If you really think about browser fingerprinting, there's only so much surface area to work with at any given time. Obviously, Chrome introduces new APIs and things change, but it's not like there's an endless supply of meaningful new signals. A lot of what historically gave companies an advantage was simply the amount of research required. AI is bringing down that cost significantly, so I wouldn't be surprised if a lot of these browser implementations eventually converge in terms of capabilities.

But when people talk about beating an anti-bot, what exactly are they beating? Browser fingerprinting is only one piece of the puzzle. You have TLS, TCP, IP reputation, behavioral analysis, session history, identity, and a bunch of other stuff that goes into making a decision. And that decision isn't necessarily static either.

With client-side JavaScript, you at least have visibility into what the script is collecting. What happens on the server, how those signals are correlated, and how much weight is assigned to each of them is another story. Unless you have visibility into the server-side logic, a lot of your conclusions are ultimately educated guesses.

That's why I think identity, reputation, behavioral analysis, and device attestation are going to become increasingly important. We're already seeing the industry move in that direction. If I had to put a rough number on it, I'd predict that those capabilities will account for 80% of the defensive value, with traditional fingerprinting and browser-level stealth detection accounting for the remaining 20%. Obviously, I'm not claiming that's the actual distribution today, but that's where I see things heading.

As far as what's overhyped, probably generic web scraping. I think demand for web data will continue growing, but that doesn't necessarily mean the margins on extracting it will. You're already seeing proxy providers move up the stack and offer scraping services themselves. Now you're competing with the same companies you're buying your infrastructure from.

If everybody can scrape the same shit, including your own infrastructure provider, where exactly is your competitive advantage?

---

<a id="q-19tuwx7q6icxx"></a>
## I have never really tried reverse engineering an anti-bot myself, it always looked like a load of work and honestly i didnt know enough to…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

Hi Erik, thanks for doing this!

i have never really tried reverse engineering an anti-bot myself, it always looked like a load of work and honestly i didnt know enough to tell if it was worth the hassle haha

how long does a typical job take, how much of that is your own time, and what do you spend on tools? and do those numbers swing massively depending on the site or the anti-bot? idk maybe its probly different every time

**Community member:**

Nice one above.. also when is it actually worth learning this in-house when a scraping API already handles it for you?? like what would make you say ok yes go learn it, and what makes it a waste of time. dont wanna sink weeks into something that ends up a dead end soooo

Even in the last AMA, Dom or Casper said something along the lines of.. its not straightforward to do it inhouse, but its worth it because it will be much more reliable..

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7a5q44hz9/)

I wish I had a crystal ball, man. I think it's worth understanding how all this stuff works, even if you don't end up building it yourself. Some people build everything in-house, some duct-tape a bunch of open-source projects together with Claude, and others are perfectly happy paying for an API or plugging in an MCP server. It really depends on what you're trying to do and how much time and money you're willing to throw at it.

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx79fkknbwl/)

It varies quite a bit depending on the anti-bot, your experience, and what you're actually trying to accomplish.

Before AI, some of my research projects would drag on for months or even years. Shape is a particularly good example because it was an older research project that I essentially revitalized with AI. Once I picked it back up, some of the hardest parts of the project took me roughly two weeks.

Granted, I wasn't starting from zero. I already had years of experience reversing anti-bot systems and a considerable amount of previous research to build on.

In terms of expenses, my setup during that project was roughly:

* $100–$150 in DeepSeek API usage.
* $200 Claude Max subscription for Claude Code.
* $200 ChatGPT Pro subscription for Codex.
* Two OpenCode subscriptions and three CommandCode subscriptions, in the $5–$10 range each.

So roughly $525–$600 in subscriptions and API usage. Nothing particularly extravagant considering the amount of engineering work that was being done.

The interesting thing is that once you've reversed a handful of anti-bot systems, you start noticing how much they have in common. The implementations vary in complexity, but you're not necessarily learning an entirely new discipline every time.

When I'm really locked into a project, I can easily spend eight hours a day working with agents. I'm writing considerably less code by hand, but I'm still actively involved in the research and engineering decisions.

My biggest problem nowadays is that things that used to keep me intellectually stimulated for weeks can now be accomplished relatively quickly. So I just end up looking for increasingly ridiculous shit to work on.

---

<a id="q-19twwng61ntvm"></a>
## This might be a dumb one, but as i understand it anti-bot companies get paid to keep bots out.

*Topics: Scraping businesses, careers & the market, Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

this might be a dumb one,

but as i understand it anti-bot companies get paid to keep bots out. is there really money in helping a shop let certain bots in and if there is who ends up paying for it, the shop or the bot company or somebody else

every new tool is another monthly fee for a small business so i want to know whos paying before i get excited

I missed the last AMA, Thanks for at-least announcing it in advance on newsletter.

Cheers.

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4mw3v2fabk/)

Not a dumb question at all. Take a look at Foil, which just launched. They're already playing both sides of the market, offense and defense. I think we'll see more companies moving in this direction.

Historically, anti-bot vendors have been paid to prevent losses. Now there's an opportunity to monetize the other side of that equation.

If an agent represents a consumer with purchasing intent, blocking that agent potentially means losing revenue.

As for who pays, I don't necessarily think it has to be the merchant. Agent providers could pay for trusted access, payment networks could monetize the transactions, and security vendors could introduce performance-based pricing.

I think the real opportunity for anti-bot companies is going from protecting revenue to also facilitating it.

I'm actually exploring some of these economic incentives in an essay I'm currently writing.

---

<a id="q-19tx6qcaon37o"></a>
## So if AI is making a lot of reverse engineering pretty routine now, what should a Junior person actually spend time learning rn??

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Hi Erik!! so if AI is making a lot of reverse engineering pretty routine now, what should a Junior person actually spend time learning rn??

Like which parts can i just let the AI do, and which parts do i still need to really Understand before i can tell if what it gave me is right?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4mwzy97t35/)

Honestly, I don't have a great answer to this because it's increasingly difficult for me to put myself in the shoes of someone starting from scratch today.

I think a lot of the next generation of engineers will be self-taught through LLMs. Your LLM will essentially become your teacher, and I don't really see people learning the same way I did anymore.

There are also more and more agent skills specifically designed for reverse engineering. One thing I'd recommend is exploring those skills and reverse engineering repositories on GitHub. From there, you can extrapolate which concepts and technical topics are worth studying and use LLMs to guide you through them.

Honestly, it's difficult to give someone a definitive roadmap when the way we acquire and apply technical knowledge is changing so rapidly.

---

<a id="q-19tx9mrtrivpg"></a>
## Do you see it becoming a real constraint for ordinary web scraping, or is it mostly going to matter for stuff like checkout?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots, Scaling & infrastructure*

**Asker:**

hmm Web Bot Auth keeps coming up, sites giving signed agents better access. Do you see it becoming a real constraint for ordinary web scraping, or is it mostly going to matter for stuff like checkout?

Oh and one more thing, what would have to happen for signing to actually change who gets access to public pages? The part I worry about is public pages ending up behind a signature and... well, you know

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4mxivt9fk5/)

I've always been somewhat skeptical of Web Bot Auth becoming a universal standard for accessing the web. I think the biggest problem is the misalignment of economic incentives.

Smaller agent platforms have a strong incentive to partner with anti-bot vendors because enterprise customers value stability, verifiable identity and contractual guarantees. Having these agreements in place makes it considerably easier to sell reliable access as an enterprise feature.

Anti-bot vendors benefit from these partnerships as well. It gives them another product to sell, strengthens their position within existing infrastructure and allows them to participate in the growing agent economy.

But for larger consumer agent platforms with significant mass-market adoption, the incentives are very different. Why would they want to make general-purpose browsing dependent on another company's authorization infrastructure?

I think Web Bot Auth has a much stronger proposition for transactional workflows like checkout, where identity and trust have measurable economic value. I'm far more skeptical of it becoming a universal requirement for accessing public information.

The technology isn't necessarily the problem. The incentives between the parties involved are fundamentally misaligned.

---

<a id="q-19txb6cku5zb5"></a>
## Eric, whats the biggest change you are seeing in the anti-bot market right now?

*Topics: Scraping businesses, careers & the market, Akamai, DataDome, Kasada, Imperva & other anti-bots, AI agents, LLMs & AI-powered scraping*

**Asker:**

Sorry stuck with reddit age verification prompts.

Eric, whats the biggest change you are seeing in the anti-bot market right now? Vendors have traditionally been paid to keep automation out. Is there a real business in helping merchants let certain bots in? imo that only works if somebody can show a merchant the revenue, so if there is one, who ends up getting paid for it

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4my8wt68zm/)

I think anti-bot vendors are realizing there's money to be made on both sides. Why limit yourself to preventing fraud when you can also facilitate transactions?

The merchant doesn't necessarily have to be the one paying. Agent platforms, payment networks and anti-bot vendors all have an economic incentive to make legitimate automation work.

But you're right. If you can't demonstrate incremental revenue to the merchant, what's the incentive for them to adopt another solution?

What interests me is how companies that weren't traditionally competitors are now going after the same economic opportunities. I'm actually exploring this in an essay I'm writing right now.

---

<a id="q-19tkd9hyo70u9"></a>
## Where do the coding agents usually hallucinate the worst during a reverse engineering run?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

where do the coding agents usually hallucinate the worst during a reverse engineering run? i'd imagine custom bitwise math or weird control flow flattening tricks them into making confident assumptions about state that just aren't true

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7gz4or668/)

Funny enough, this lines up almost exactly with where I've experienced the most hallucinations.

I've always taken the longer route when reverse engineering anti-bot JavaScript. Deobfuscation is usually my first step. Before AI, I used to write all the AST transformations by hand. I prefer working with a cleaner representation of the code rather than trying to reason about everything in its obfuscated form.

The two areas where I've experienced the most hallucinations are identifying cryptographic algorithms and tracing complex JavaScript VMs.

Is this MurmurHash3? Is it SHA-256? Are they using ChaCha20, AES, or some custom XOR-based scheme? An agent will sometimes confidently identify an algorithm based on a few familiar patterns, even though the actual implementation behaves differently. I've had multiple agents independently analyze the same code, only to discover that they were all confidently wrong. Apparently, consensus doesn't always mean correctness.

VM tracing was probably where I burned the most tokens and spent the most time correcting agents. When you're dealing with a sufficiently complex VM, you really need to understand its architecture and execution semantics yourself. Agents will make assumptions about the execution state, instruction behavior, or control flow that sound perfectly reasonable until you look at the actual trace.

The frustrating part is that they'll sometimes spend hours engineering a solution around an incorrect assumption rather than questioning the assumption itself. I've seen agents write an entire implementation, add tests, congratulate themselves on passing those tests, and then discover that we were testing the wrong behavior all along.

The number of times I've gone absolutely ballistic on my agents is embarrassing. "What the fuck are you doing? Do you think I'm fucking retarded or something, dude? Come on." There's something particularly infuriating about watching an agent burn through your tokens, confidently announce that it has solved the problem, and then realizing you're further away from the solution than when you started.

I've always considered myself pretty good at spotting bullshit, but these agents are some of the best bullshitters I've ever encountered. Never in a million years did I think I'd spend my evenings arguing with a terminal.

Funny enough, when it comes to individual browser signals, I rarely encounter these problems. The models probably know more about browser APIs than I do at this point.

I'm not babysitting agents all day, though. It's really in those particular areas that I have to be locked in. For most of the other engineering work, I admittedly become a glorified MITM proxy between agents. One writes the code, another reviews it, and I sit there drinking my coffee while watching random YouTube videos on my other monitor lol.

---

<a id="q-19tt2lyjwrev6"></a>
## On my side the repairs cost more than the original build ever did. Is that increasingly true for anti-bot work too?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

getting a scraper working once is the easy bit, the annoying part is going back every time something change. on my side the repairs cost more than the original build ever did. is that increasingly true for anti-bot work too? has AI made the first reverse engineering quick enough that keeping a solver reliable is where most of the effort goes now

Thanks u/Many-Departure-7791 and u/ian_k93

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7hqz605xh/)

I think AI has made maintenance just as easy as the initial reversing, if not easier. It really depends on the anti-bot. Some push updates constantly, some are reactive, and others follow a more planned release cycle. Occasionally they'll do a major architectural overhaul, but most changes aren't that significant. If you've been reversing the same anti-bot for a few years, a lot of the work has already been done.

Ironically, one of the bigger challenges moving forward might not even be the complexity of the updates themselves, but how restrictive frontier models become when it comes to anti-bot research.

---

<a id="q-19tunnkk7w9oi"></a>
## I test open source stealth stacks pretty much daily so do have my biases into account ;).

*Topics: AI agents, LLMs & AI-powered scraping, Scaling & infrastructure*

**Asker:**

hey Erik, i test open source stealth stacks pretty much daily so do have my biases into account ;).

is open source stealth still viable if you need it to work reliably, i imagine vendors can test against the popular public libraries pretty easily, especially now.

so 2 separate things really, does that push serious teams toward **running their own stack or paying for a commercial one**, and do the public projects still keep up or not

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7lzwjppfo/)

Nowadays, people are looking for a complete solution that their agents can just pick up and use. They're not necessarily interested in understanding what makes a browser stealthy. They'll look at the README, see what the project claims to support, and decide whether it's good enough for their use case.

I'd imagine most developers would prefer a decent open-source solution over paying for a closed-source browser. If they're going to pay, they'd probably rather pay for managed infrastructure and not have to worry about maintaining it themselves.

But for companies where reliable web access is critical to the business, I think we're going to see more of them hiring for that expertise directly and bringing the engineering in-house. They want someone who can work within their security policies, engineering practices, existing infrastructure, and have access to their internal data.

I honestly think it's becoming easier to get hired as a full-time employee for that expertise than it is to sell stealth as a standalone service.

As for whether open-source projects can keep up, I think they absolutely can. If you look at the ecosystem right now, a lot of these projects borrow heavily from one another. With AI, it's become ridiculously easy to study existing projects and incorporate ideas from them.

Whenever I'm starting a new project, I'll have Claude Code or Codex look for existing projects on GitHub and evaluate their approaches. Sometimes I'll spend hours doing this and end up borrowing ideas from several different projects. I don't know how efficient that is, but I admittedly spend a lot of time doing it.

I've actually been starring more repos than ever while barely reading any READMEs lol.

---

<a id="q-19tv0zkab40si"></a>
## Say a service gives you back a cookie and charges per solve, how well does that hold up in practice and when is it worth paying for vs…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, CAPTCHAs, Cloudflare*

**Asker:**

Yo!

say a service gives you back a cookie and charges per solve, how well does that hold up in practice and when is it worth paying for vs doing the work in-house?

what im most curious about is what i would still have to own once i plug one in, idontknow how much of the pain just stays on my side

ngl paid solvers look tempting for an MVP.

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7nabyisqs/)

It really depends on the anti-bot and the mechanism you're dealing with. Shape uses site-specific headers (`x-<site-id>-a`, `x-<site-id>-b`, `x-<site-id>-c`, etc.), Cloudflare uses the `cf_clearance` cookie, and other systems have different types of challenges.

The cookie approach makes sense when you're dealing with a relatively binary challenge where you receive some proof that you've passed it. But not every anti-bot operates on a simple pass-or-block basis. You still have behavioral analysis, session management, network reputation, and continuous server-side scoring. Passing a challenge doesn't necessarily mean the anti-bot trusts you.

For an MVP, I can understand why paying for a solver is attractive. Otherwise, you're taking on the research and maintenance costs yourself.

Personally, I've never been particularly interested in running a solver business that's open to the public. Beyond the technical side, you have to worry about who your customers are, what they're using your service for, KYC, abuse prevention, and potential liability. Nah bro, I'm good off that.

---

<a id="q-19tvflmjy00ec"></a>
## What does your reverse engineering process look like?

*Topics: AI agents, LLMs & AI-powered scraping*

**Asker:**

What does your reverse engineering process look like? What are your most used tools? How do you structure things and keep track of findings?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7qwemfabk/)

As I mentioned in another answer, I'm pretty model-agnostic. I generally use coding harnesses in their bare-bones form. I'm not particularly loyal to any of them, and I think it makes more economic sense to maintain multiple subscriptions than to rely entirely on API usage.

A lot of the time, I'll use Codex or Claude Code as my manager or orchestrator, with other coding agents handling the implementation. Those workers are typically running DeepSeek through OpenCode, CommandCode, or occasionally the DeepSeek API.

I have them communicate through a relatively simple goal bus. I don't need every agent to have frontier-level intelligence. Different models have different strengths, costs, and limitations.

I typically maintain two separate repositories. One contains whatever I'm actually building, whether that's a deobfuscator, a disassembler, or a tracing tool. The other is essentially my research and orchestration environment.

When you're working with multiple agents for days or weeks, you end up generating an insane amount of shit. Research notes, Markdown files, logs, session histories, diagnostic scripts, experimental artifacts, temporary workspaces, etc.

A lot of that stuff is disposable, some of it is worth keeping, and very little of it belongs in the actual engineering repository. I'd rather keep the two separate than constantly have to clean up whatever the agents are polluting my project with.

Disk space has also become a surprisingly annoying problem for me, especially when working with Rust. Between multiple workspaces, compilation artifacts, debug builds, and incremental compilation caches, these agents will absolutely eat through your disk space.

My CPU is also frequently sitting at 100% utilization because I have multiple agents compiling, running tests, and doing their own experiments simultaneously.

Everyone talks about inference costs and tokens, but eventually you're dealing with good old-fashioned CPU, memory, and disk pressure.

I've gotten to the point where I sometimes have an agent dedicated to monitoring and cleaning up disk space. Apparently, managing an AI engineering team also involves hiring an AI janitor lol.

As far as keeping track of findings, I try to retain the research that's actually valuable so agents aren't repeatedly burning tokens rediscovering shit we already figured out three days ago.

Keeping that research organized and separating verified findings from speculation is probably more important to me than having some elaborate orchestration framework. The orchestration itself can be pretty damn simple.

---

<a id="q-19tvwryrylyio"></a>
## Do you believe there is such a thing as „anti-ai“ obfuscation?

**Asker:**

Hey erik, peet here.
Do you believe there is such a thing as „anti-ai“ obfuscation?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7ttrlhq83/)

I think you can make obfuscation more expensive for AI to reverse, but I don't think you can make it AI-proof.

What I'd find particularly interesting is seeing anti-bot vendors experiment with specialized inference hardware. Look at what Taalas did with Llama 3.1 8B, generating upwards of 15,000 tokens per second. Imagine what defenders could eventually do with that kind of inference speed and models specifically trained for defensive code generation.

Obviously, generating code quickly and generating effective protections are two different things, but it's interesting to think about how that could change the economics on the defensive side.

At the end of the day, we're still playing the same cat-and-mouse game. AI just changes how fast and how economically both sides can play it.

---

<a id="q-19twcr73lqi9x"></a>
## I think this is a bigger deal for the open web than people realize — I've written up the standards + legislative push, and simple actions…

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, TLS, HTTP/2 & browser fingerprinting*

**Asker:**

Hey Erik — so glad you're doing this AMA, looking forward to this! My read is that fingerprinting has become an arms race the detection side can't win on its own, so the effort is shifting to the network and identity layer — the checks that happen *before* a site even serves the obfuscated sensor a scraper would reverse-engineer. Through standards groups like the IETF, bot blockers and browser makers are collaborating to change the plumbing of the internet so a visitor can present a cryptographic token that attests it's "human or an authorized bot." The risk is that any browser that doesn't present one gets treated as a bot by default. In parallel, legislation is moving fast to fine "stealth" bots. My worry is the bar for what counts as a punishable "stealth bot" is drawn broad enough to sweep in legitimate, beneficial scrapers. I think this is a bigger deal for the open web than people realize — I've written up the standards + legislative push, and simple actions people can take, here: [http://openweb.mckenna.nyc](http://openweb.mckenna.nyc/) My question is -- how much do you know about the new tech strategy underpinning the new internet plaumbing being hashed out?  How soon do you think it will affect anti-bot work and stealth scraping?  And do you think the WAF vendor strategy of fingerprinting the actual browser request (from ~monthly firefox/chrome/chromium releases) will change how custom browser spoofing is architected?  Best, Sarah

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx7vzb3ipds/)

Hey Sarah! Glad to see you here. I definitely agree with you. As I mentioned in another reply, I think we're going to see a significant migration of value away from traditional fingerprinting and toward trust, identity, behavioral analysis, and device attestation.

If I had to put a rough number on it, I'd say those capabilities will eventually account for 80% of the defensive value, with traditional fingerprinting and stealth detection accounting for the remaining 20%.

The challenge is distinguishing legitimate automation from abuse without compromising the openness of the web. Everyone seems to be talking about the technical side of this, but I think the regulatory side could end up having just as much of an impact, if not more.

Glad you're bringing attention to it!

---

<a id="q-19twg5b6747wg"></a>
## Erik, so i tinker with this stuff on the side and my own setup for reading messy JS… - What is in your regular reverse engineering setup these days?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

okay Erik, so i tinker with this stuff on the side and my own setup for reading messy JS is basically a beautifier and a lot of console.log (works, at least for me).

- What is in your regular reverse engineering setup these days?

- What do you use to read messy JS and check you have understood it properly?

- Any open-source tools you use all the time, or newer ones you would put on the must-have list?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx8ub1wwmx0/)

Nothing wrong with a beautifier and console.log lol.

I covered my agent setup in another reply, but when it comes to JavaScript itself, I still use Chrome DevTools and Node.js for running isolated experiments. For AST work, I've largely moved away from Babel and now use Oxc in Rust.

I've always preferred deobfuscating JavaScript before attempting to understand it. Before AI, I would write all my AST transformations by hand. Nowadays, agents handle a lot of that work, and I've been building most of my own research tooling in Rust.

As far as verifying my understanding, I put a lot more trust in actual execution traces and experimental results than whatever explanation an agent gives me. Having three different models agree on something doesn't necessarily mean any of them are right.

I don't really have a universal list of must-have tools. My setup changes depending on what I'm researching. Sometimes the tooling I end up building is more interesting to me than the thing I originally set out to reverse engineer.

---

<a id="q-19twoq04inls3"></a>
## What parts of reverse engineering are becoming routine with AI, and where do you still need an expert to check the result?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

What parts of reverse engineering are becoming pretty routine with AI now... and where do you still need someone who really knows their stuff to steer it, make sense of what comes back, and tell whether its actually right? the output always LOOKS right, thats what worries me.. ugh

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx8rygkg4qr/)

I touched on this in another reply, but a lot of the engineering work surrounding reverse engineering has become pretty routine with AI. Writing AST transformations, building research tooling, documenting findings, etc.

Where you still need experience is knowing what questions to ask and whether the answers you're getting make any fucking sense.

I've had multiple agents agree on something, produce an implementation, write tests for it, and still be completely wrong. The tests passed because they were testing their own incorrect assumptions.

That's probably the most dangerous part. The less familiar you are with the subject matter, the more impressive the output looks.

---

<a id="q-19txa90abnc3o"></a>
## Can you describe your testing environment, how do you set yourself up for reverse engineering?

*Topics: AI agents, LLMs & AI-powered scraping, Akamai, DataDome, Kasada, Imperva & other anti-bots*

**Asker:**

Can you describe your testing environment, how do you set yourself up for reverse engineering?

**Erik Dominguez (botting.rocks)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19u4mxuuargu8/)

I'm currently doing most of my research on a MacBook Pro with 48GB of RAM. I've moved a lot of my tooling to Rust and use Oxc for most of my AST work.

I spend a lot of time reversing different protection mechanisms, whether they're client-side or server-side. I genuinely enjoy figuring out how things work, understanding the different flows and piecing everything together. I use mitmproxy, Charles Proxy, Wireshark and browser DevTools quite a bit.

On the AI side, I've been using Claude Code, Codex and DeepSeek. I try not to be too loyal to any particular harness. With every new project, I'm constantly experimenting with different tools, models and setups.

That's one of the liberties I give myself when doing independent research. I like having that flexibility.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- Does that push serious teams toward their own stack or a paid one, or do the public projects still keep up reliably? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx0pv7g4umb/)
- For anyone who hasn't come across your work before, could you give us a quick intro? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tx984ukxwqr/)
- I mean if two solver providers both say they are "reliable", what would you actually measure over a few weeks to tell which one is doing… · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19twtgcob5tkw/)
- View in your timezone: [This Thursday, December 10, at 10:00 AM PST][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/comment/19tkblrp13nr5/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Erik Dominguez (botting.rocks), Web Scraping Insider AMA #18: "The Industrialization of Anti-Bot Reverse Engineering with AI, with Erik Dominguez" (r/WebScrapingInsider, 2026-12-10). https://www.reddit.com/r/WebScrapingInsider/comments/1ybsf4v/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
