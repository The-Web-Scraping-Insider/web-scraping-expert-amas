---
ama: 12
title: Is Web Scraping Legal? with Professor Eric Goldman
guests:
- reddit: ericgoldmanmv
  name: Eric Goldman
  company: Santa Clara University School of Law
  role: Professor
date: '2026-10-09'
reddit: https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/
article: https://scrapeops.io/blog/is-web-scraping-legal-lessons-from-eric-goldman/
topics:
- proxy-providers-and-benchmarking
- residential-and-mobile-proxies
- anti-bot-systems
- stealth-and-headless-browsers
- captchas
- ai-agents-and-llms
- legal-and-compliance
- scraping-business-and-careers
questions_answered: 25
---

# AMA #12: Is Web Scraping Legal? with Professor Eric Goldman

**Guests:** Eric Goldman (Professor, Santa Clara University School of Law)  
**Date:** 2026-10-09 · **Source:** [r/WebScrapingInsider thread](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/)  
**Topics:** [Choosing & benchmarking proxy providers](../topics/proxy-providers-and-benchmarking.md), [Residential, ISP & mobile proxies](../topics/residential-and-mobile-proxies.md), [Akamai, DataDome, Kasada, Imperva & other anti-bots](../topics/anti-bot-systems.md), [Stealth & headless browsers](../topics/stealth-and-headless-browsers.md), [CAPTCHAs](../topics/captchas.md), [AI agents, LLMs & AI-powered scraping](../topics/ai-agents-and-llms.md), [Legal & compliance](../topics/legal-and-compliance.md), [Scraping businesses, careers & the market](../topics/scraping-business-and-careers.md)

> 📖 **Read the analysis:** [AMA Insights article on scrapeops.io](https://scrapeops.io/blog/is-web-scraping-legal-lessons-from-eric-goldman/). This file is the cleaned source transcript.

**Credit:** answers by Eric Goldman (Santa Clara University School of Law), from **Web Scraping Insider AMA #12** on [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/), hosted by [ScrapeOps](https://scrapeops.io). If you quote or reuse these answers, credit the guest by name and link to the AMA ([citation below](#how-to-cite)).

Community members are anonymised as *Asker* (the person who asked) or *Community member*. Each expert answer links back to the original Reddit comment.

## Questions

1. [What can a website do to meaningfully strengthen its legal protection against scraping?](#q-pegfasy)
2. [When is a scraper actually bound by a website's anti-scraping terms?](#q-petcxxk)
3. [Eric, say we're a startup planning to scrape e-commerce sites for product… If you were reviewing that project, what would you ask us first?](#q-petynov)
4. [Note from Eric Goldman: Introduction Part 1: Hi everyone, and thanks for joining this Reddit AMA on web scraping!](#q-pew90ii)
5. [What if I scrape a few thousand public listing pages and combine them into a tidy open dataset for a side project?](#q-pe6tkqp)
6. [If a website sends you a cease-and-desist letter, does the letter itself change the legality of continuing to scrape?](#q-peg1r84)
7. [If I give an AI agent permission to use my account to retrieve information or make a purchase I could make manually, whose permission…](#q-penn74p)
8. [Note from Eric Goldman: Introduction Part 2: Part of why I find the topic so fascinating is that I have complicated feelings about scraping from a policy…](#q-pew941m)
9. [Note from Eric Goldman: Introduction Part 3: As for the law of scraping, it’s a mess, especially the trespass to chattels doctrines (I summarize them as “TTC”).](#q-pew98lt)
10. [Note from Eric Goldman: Introduction Part 4: For my students, I summarize the law of scraping with the following… If it’s so ubiquitous, it must be clearly legal…right?](#q-pew9chj)
11. [What are the first five questions you ask, in order?](#q-pdytmtn)
12. [Judge said Google's bot check plausibly is one, because it tells humans… For a site that wants bots out, where's the line between asking and blocking?](#q-pe6dswd)
13. [What does each one reveal about that, and which is harder for the defendant to answer?](#q-pe7ai24)
14. [Can I legally scrape and store publicly available Personally Identifiable Information (PII) such as a phone number listed in a public…](#q-peaxz1p)
15. [How does Reddits legal approach differ from Google?](#q-peeip6f)
16. [In broad terms, which parts of US web scraping law are reasonably settled now, and which important questions remain unresolved?](#q-pekszhx)
17. [What would the website need to establish to bring a viable DMCA anti-circumvention claim?](#q-pem1xnk)
18. [A lot of scraping techniques are treated as routine engineering decisions: Rotating IPs or using residential proxies Changing browser…](#q-pese1px)
19. [What did LinkedIn vs hiQ case actually establish and how has the legal landscape evolved since that decision?](#q-petj56b)
20. [Where do you keep up with new decisions yourself?](#q-pewc4vr)
21. [Does that move the risk off the buyer in any real way, or do we just inherit it with less visibility?](#q-pewg757)
22. [Another question Most proxy providers and web scraping APIs take the position that they're simply… But how accurate is that from a legal perspective?](#q-pewl91e)
23. [Just realized, I don't belong to this AMA, just want to say Hi to Eric Goldman, going to read your Emojis and The Law 🔨 , ❤️🫶](#q-pewqyoe)
24. [When students, journalists or companies come to you about scraping, whats the question you hear most?](#q-pex01ra)
25. [Does the legal analysis materially change based on things such as: authenticated vs unauthenticated access honoring or bypassing technical…](#q-pe93l71)

---

<a id="q-pegfasy"></a>
## What can a website do to meaningfully strengthen its legal protection against scraping?

*Topics: Legal & compliance*

**Asker:**

Curious about this from the as website owner's side.

what can a website do to meaningfully strengthen its legal protection against scraping?

Does putting data behind a login and requiring explicit acceptance of terms make a big difference?

And how does that compare with leaving the data public but adding a CAPTCHA or anti-bot system?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewcf5r/)

Most of my points address how scrapers can scrape, but it’s good to consider this from the other side too. A reminder that none of this is legal advice!

Websites that want to thwart scraping should rely primarily on technological efforts, not legal ones. In other words, technology is your first and main line of defense.

Legal enforcement might be a secondary line of defense, but (1) you can’t sue all of the scrapers, (2) you may not be to each the worst offenders, especially if they are not in the US, and (3) lawsuits are costly, not certain to win, attract unwanted publicity, and time-consuming (both in terms of managerial attention and the chronological time from filing to resolution).

I’m not a technologist, so I would rely on me for credible guidance on that aspect. But some of the things I would think about include:

1) How much of the good stuff can be put behind registration walls? This has obvious marketing implications, so don’t be surprised if the marketing team isn’t excited about the technology options.

2) Using rate limiting software for the registered accounts + screening to look for scrapers spreading out the load across multiple accounts.

Some of the other standard technology tactics, like IP address blocking and CAPTCHAs, create a cat-and-mouse game. The scrapers will innovate past most of those, so they are only likely to work for some time or against lazy scrapers.

From a legal standpoint, I would evaluate the value of the following steps:

* Adding anti-scraping terms to the TOS. But those terms are likely to work only against scrapers who actually agree to the terms in a properly formed TOS.

* Add other anti-scraping statements throughout the service, like in the footer. They may not be legally effective, but the legal goal is to make it so that the scraper can’t argue that they didn’t know their scraping was unwanted.

* Offer an API with restricted access that can be turned off for abusers. The API allows the site to claim that they have a legal option to access the data and also allows for controlled access. However, if the API has a charge greater than its actual costs, it undermines the service’s argument that they really care about some laudable policy goal like protecting users’ data. Instead, it looks like they are in the API business and profiting off the data, in which case their anti-scraping efforts look like anti-competitor efforts and not an effort to achieve some lofty social benefit.

* Think about how to control the data when its delivered to licensees or other syndicators. If third party customers/licensees have your good stuff, the scrapers can hit their sites instead of you, so all of your industrial-grade anti-scraping efforts might have no practical effect. This is basically the Reddit/Google/SerpApi battles.

* Add anti-scraping restrictions to the robots.txt. Can’t hurt, might help.

* Don’t just block scrapers—send them C&D letters too. Again, the goal is to take away their ability to argue that they didn’t know their scraping was unwanted.

I’m sure there are many other potential steps to consider if I were to spend more time thinking about this.

 All of these technological and legal steps sound like a lot of work. Is it cost-justified?

Another topic I would want to discuss with the executives: how much of a threat are scrapers, really? Are they merely annoying, or are they undermining our franchise? If they are merely annoying, it might be worth taking some light technology steps and ignoring the legal side altogether.

**Asker:**

Coming from a security operations, I think the biggest hidden dependency in your advice is logging. All the measures you listed.. logins, rate limits, anti‑scraping clauses, C&Ds.. are far more effective if you can reconstruct exactly what happened: which IPs, which accounts, which referrers, which user‑agents, what volume over what time.

In practice almost all orgs under‑invest in that layer, then jump straight to CAPTCHAs and expensive anti‑bot tooling. That often creates user friction without giving the security or legal teams better evidence or control. Now after your answer, If I were advising a website owner worried about scraping, I'd tell them to start by instrumenting and retaining good logs, define what "unacceptable" scraping actually looks like in their context, and only then layer on the registration walls and IP‑level controls you mentioned.

Thanks Prof. it really cleared my mind. Thanks everyone for hosting such AMA for redditors for free.

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewq09s/)

Great points. Thanks for weighing in and participating in the AMA!

---

<a id="q-petcxxk"></a>
## When is a scraper actually bound by a website's anti-scraping terms?

*Topics: Legal & compliance*

**Asker:**

Hello everyone, When is a scraper actually bound by a website's anti-scraping terms?

Lots of sites prohibit automated access in their terms, but a scraper might never create an account or explicitly agree to anything. How different is that from scraping after accepting terms during signup? Also, does a restriction in robots.txt have any separate legal significance?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewasig/)

When a scraper is bound by a TOS or other scraping terms is one of the great unknowns/unteachable areas of the law of scraping. Some outer boundaries:

Scenario A: If a scraper (1) creates an account, (2) runs the scraping through that account, (3) as part of the account formation process agrees to the TOS in a way the law recognizes, and (4) the TOS restricts scraping, then odds are high that scraping would be a breach of contract.

The TOS restrictions might also support other claims, including CFAA and other TTC doctrines. Post-Van Buren, we’re not sure.

Scenario B: If the service merely presents its anti-scraping terms in a “browsewrap” that isn’t legally effective, it’s possible or even likely that courts will disregard those terms entirely.

Courts generally have not accepted robots.txt instructions as legally binding. However, if a site can show that the scraper consulted the robots.txt file and “knew” that its scraper was unwelcome, a court might say that the scraper no longer was authorized to use the servers for TTC purposes. Or, this might just be a theoretical risk because courts haven’t yet confirmed that. We’re not sure.

---

<a id="q-petynov"></a>
## Eric, say we're a startup planning to scrape e-commerce sites for product… If you were reviewing that project, what would you ask us first?

*Topics: Legal & compliance*

**Asker:**

Another one, Great. Eric, say we're a startup planning to scrape e-commerce sites for product information, prices and availability.

If you were reviewing that project, what would you ask us first?

Is there a useful framework for working through the legal risks and figuring out which issues need closer attention?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewa7go/)

My standard reminder: there’s no legal advice being provided in this discussion.

My introductory post #4 lays out the big, broad framework. You have navigate the TTC, copyright, and contracts doctrines at minimum. Each of those is a baroque and byzantine inquiry.

If I were advising a new scraping campaign, some of the questions I would ask:

* Is the scraped website likely to notice our scraping?

* Does the scraped website syndicate its data, and if so, are there other potential scraping targets we might consider? (either to balance the server load/remain unnoticed, or as a backup if the primary target cuts us off)

* Does the target have an API, and would it be better to use the API rather than scraping?

* Regardless of whether it has an API, is there a circumstance where we might be better off striking a custom licensing/data access deal with the target rather than scraping? For example, if we had a data access deal, might the data be fresher or require less cleaning?

Notice how few of my questions dive deeply into the arcanity of the law of scraping. Once we start digging into that, we’re not going to get very comforting or satisfactory answers.

---

<a id="q-pew90ii"></a>
## Note from Eric Goldman: Introduction Part 1: Hi everyone, and thanks for joining this Reddit AMA on web scraping!

*Topics: Legal & compliance*

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew90ii/)

Introduction Part 1:

Hi everyone, and thanks for joining this Reddit AMA on web scraping! I thought it would be helpful to start with some introductory remarks.

First, and most importantly, a reminder about the ground rule. Nothing in this AMA constitutes legal advice. I will discuss some general legal principles, but I can’t opine how those principles apply to your circumstances. Further, many of the topics we’re going to discuss are contested, and everyone has different tolerances for legal risk. Before you make any decisions, you need to talk with a lawyer about how the law applies to your circumstance and what level of legal risk you’re willing to accept.

 Also, as Ian mentioned, I am focused on US law. The rules outside the US could look quite different!

Some background about me: I am an OG Internet Law expert. I got my first email account in 1991, published my first Internet Law paper in 1993, started practicing Internet Law in 1994, and started teaching an Internet Law course in 1996—a course I still teach today, 30 years later. I have been a full-time law professor since 2002.

As an Internet Law expert who formed his intellectual identity in the 1990s, I still approach Internet Law as a generalist, which was the norm back then. I don’t focus on any one topic of Internet Law. Instead, I still track and pay attention to dozens of Internet Law topics. The scraping/trespass to chattels doctrines are just a subset of my overall portfolio of interests. You can see my academic writings at <https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=332758> Some of my other scholarly priorities include liability for user-generated content (UGC)/Section 230, online trademark law, and emoji law. My forthcoming book project will be about the Internet’s pro-social benefits and how legal regulation jeopardizes those benefits.

Despite my generalist orientation, I find the law of scraping especially interesting. I got my first client question about scraping probably around 1997. When I was in-house, scraping was an evergreen topic. I routinely test on scraping in my Internet Law course. For example, this year’s midterm was based on Vox Marketing Group v. Prodigy Promos, 556 F. Supp. 3d 1280 (2021), https://www.govinfo.gov/content/pkg/USCOURTS-utd-2_18-cv-00632/pdf/USCOURTS-utd-2_18-cv-00632-5.pdf.

---

<a id="q-pe6tkqp"></a>
## What if I scrape a few thousand public listing pages and combine them into a tidy open dataset for a side project?

*Topics: Legal & compliance*

**Asker:**

Hello Eric! What if I scrape a few thousand public listing pages and combine them into a tidy open dataset for a side project?

Each fact (price, availability) is free to use, I get that, but I keep reading that a whole catalogue can still be protectable.

Where does collecting lots of facts turn into copying a compilation?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewjdte/)

A reminder that I can't give legal advice. Copyright law can protect the compilation of non-copyrightable data when the data publiisher selects, arranges, or coordinates the data in a way that creates a new expression. For scrapers, compilation copyrights usually aren't that hard to avoid because any new arrangement of the data doesn't violate it.

---

<a id="q-peg1r84"></a>
## If a website sends you a cease-and-desist letter, does the letter itself change the legality of continuing to scrape?

*Topics: Legal & compliance*

**Asker:**

If a website sends you a cease-and-desist letter, does the letter itself change the legality of continuing to scrape?

Assume you're still collecting exactly the same pages, available to anyone without a login; which is something i notice everybody is asking here. Does being directly told to stop create additional legal exposure, or does it mainly put you on notice of claims the website could already bring?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewp3xg/)

A C&D letter is essentially the sender's dream outcome. It should have no legal effect because it might be based on legal asssessments that have no bearing to reality.

However, C&D letters have been held to tell the recipients that they are no longer welcome on the sender's servers for TTC purposes (the Power Venture cases). As a result, they are a very powerful tool for withdrawing any implied permission that the recipient might have otherwise had to engage the server.

In Van Buren, the Supreme Court implied in a footnote that TOSes might not act as ways of withdrawing any implied consent. If that were true, then C&D letters (the sender's wish list) should not have more legal effect than a mutually-agreed-upon TOS. So one possibility is that the power of C&Ds has gone down post-Van Buren. That would make the most sense to me--if Van Buren did in fact conclude that TOSes don't delimit access. Until then, a C&D recipient most likely "knows" they have been told not to come back.

---

<a id="q-penn74p"></a>
## If I give an AI agent permission to use my account to retrieve information or make a purchase I could make manually, whose permission…

*Topics: Legal & compliance, AI agents, LLMs & AI-powered scraping*

**Asker:**

Each AMA gets better and better. Loving the questions the community is asking here, could never have thought of the problems people face when scaling scraping infra. Plus i never knew there are dedicated and respected lawyers for this niche. I am sure the webscraping niche is underrated.

My question is regarding AI Agent Permissions.

If I give an AI agent permission to use my account to retrieve information or make a purchase I could make manually, whose permission controls it? Mine, the platform's, or both? I'm especially curious about situations where the platform permits the human action but prohibits doing the same thing through automation.

Thanks u/ian_k93 and u/ericgoldmanmv for this opportunity.

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewcnpc/)

This is basically the Amazon v. Perplexity lawsuit, which has been vexing the courts. As you may recall, the lower court blocked Perplexity but the appellate court lifted that block. <https://blog.ericgoldman.org/archives/2026/08/ninth-circuit-lifts-restrictions-on-agentic-ai-accessing-amazon.htm>

I don’t consider the Ninth Circuit’s ruling the final word in this matter. Amazon has other legal claims beyond the CFAA, and other courts might reach a different conclusion about who is really in the driver’s seat. Plus, Amazon can always make countermoves to technologically block or control Comet, so a legal win doesn’t necessarily translate into business success.

From my perspective as a professor, I’m troubled and confused by Amazon’s moves. I’m troubled by any efforts to take technology out of the hands of consumers. If consumers prefer the Perplexity experience to navigating Amazon, we should generally encourage that from a policy standpoint. I’m also confused because the Perplexity’s risks to Amazon’s business aren’t obvious to me, so I don’t understand the business case for the crackdown.

**Asker:**

So the verdict is: "its complicated, lawyer up."

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewmqro/)

Haha, these are evergreen answers from law professors LOL

**Asker:**

Plain English for the non-lawyers 😅 if I tell my AI assistant to book something on a site that says "no bots", did I break the rules or did the assistant? Does it matter if I'm watching it happen?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewplcp/)

The short answer is: we don't know. Maybe the user broke the rules. Maybe the assistant broke the rules. Maybe both broke the rules. Maybe neither. Either way, the site could block the assistant or terminate the user's account, and that would make the legal question irrelevant.

---

<a id="q-pew941m"></a>
## Note from Eric Goldman: Introduction Part 2: Part of why I find the topic so fascinating is that I have complicated feelings about scraping from a policy…

*Topics: Legal & compliance*

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew941m/)

Introduction Part 2:

Part of why I find the topic so fascinating is that I have complicated feelings about scraping from a policy standpoint.

On the one hand, I believe property owners should generally have the ability to decide how their property is used. Scraping can involve unwanted and unconsented uses of a property owner’s property, in ways that can be pernicious.

On the other hand, I believe in access to information. (My mom was a librarian). To the extent that scraping enables better insights, better knowledge, and stronger markets, it’s a social benefit.

Furthermore, the Internet succeeded in part because of its seamless, low-friction, low-transactions-cost navigation. To keep that architecture, browsing the Internet should be a permission-less experience. Anti-scraping doctrines threaten to convert web browsing into a permissioned experience, where there are checkpoints at every site’s perimeter and permission is needed for access. Those technological and barriers threaten to undermine the Internet’s navigability and utility, in ways that will disadvantage all of us.

[Note: Trespass to chattels doctrines are just one way that services can impose permissioned access into web navigation. Copyright law is another. Yet another is the online age authentication mandates sweeping the globe. For more on my opposition to age authentication mandates, see [https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5208739](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5208739) An obvious point: if age authentication checkpoints become ubiquitous in the Internet, that will have major impacts on scraping because most content will live behind age authentication walls].

I have never fully written up my complicated thoughts about these topics, but this piece will give you a sense of my thinking. <https://blog.ericgoldman.org/archives/2013/04/rethinking_onli.htm>

Here’s how I frame some policy considerations of scraping for students:

On the plus side: Scraping can enable services that create significant social benefits, such as search engines, price comparison bots, and AI modelbuilding. Also, anti-scraping efforts are frequently anti-competitive, i.e., an intent to manufacture or maintain monopolies. In particular, anti-scraping tactics can represent an attempt to obtain IP-like rights, even if the service doesn’t qualify for IP protection. You can see some of these dynamics in the Register.com v. Verio case, where Register.com was using contracts and trespass to chattels to protect non-copyrightable material (WHOIS registrant contact info) to preserve its first-mover-advantage control over that contact information.

On the minus side, scraping can look like a DOS attack (intentionally or not). It can facilitate massive copying, including possibly copyright infringements. And scraping can be a massive invasion of consumer privacy.

So, from a policy standpoint, is scraping a good or bad thing? ¿Por qué no los dos?: Or, to put it into legalese, “it depends.”

---

<a id="q-pew98lt"></a>
## Note from Eric Goldman: Introduction Part 3: As for the law of scraping, it’s a mess, especially the trespass to chattels doctrines (I summarize them as “TTC”).

*Topics: Legal & compliance*

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew98lt/)

Introduction Part 3:

As for the law of scraping, it’s a mess, especially the trespass to chattels doctrines (I summarize them as “TTC”). For about two decades, I taught the Intel v. Hamidi and [Register.com](http://Register.com) v. Verio cases. Around 2024, I felt like those cases no longer reflected the current legal state, so I regretfully took them out of my Internet Law casebook. [For more on the casebook, see [https://blog.ericgoldman.org/archives/2026/07/announcing-the-2026-edition-of-my-internet-law-casebook.htm](https://blog.ericgoldman.org/archives/2026/07/announcing-the-2026-edition-of-my-internet-law-casebook.htm)] I have not yet found a good replacement case to add to the casebook, so my casebook coverage of the topic is now adrift. I now teach the X v. Bright Data ruling (the first one granting the motion to dismiss) and it’s not very satisfying. Because there is no good single case or set of cases to teach the topic, and because the law is so unsettled, I tell my students that the topic has become “unteachable.” You can imagine how much they like hearing that LOL.

I teach students to run through a four-step process to determine if/how trespass to chattels applies:

*Step 1*: does the plaintiff own the affected chattel? Usually, the chattel is the servers or other physical hardware that is used to run the server and connect it to the Internet. The trespass to chattels doctrines are a good illustration of the interplay between the law of physical space and activities taking place in a virtual environment. Students sometimes struggle to wrap their heads around the distinctions between tangible items (i.e., “chattel”) and intangible things, such as data or online accounts, which may be protected by other legal doctrines (copyright or other IP) but don’t legally qualify as the “chattel.”

*Step 2*: did the defendant “use” the chattel? Usually, sending or receiving packets from a server qualifies.

*Step 3*: was the defendant’s use “unauthorized”? The law might presume that a server owner impliedly permits ordinary Internet traffic merely by making the choice to connect to the open Internet. How can the server owners remove this implied permission? This is one of the areas that is unteachable. There is no clear answer to how a server owner can structure this dialogue with Internet users. Some of the possible tools that a server owner MIGHT be able to use to remove any implied authorization to use their chattel:

* TOSes

* C&D letters

* Technical access controls like registration walls and IP address blocking

* Signals such as robot exclusion headers

But, none of these mechanisms are guaranteed to work. This is an area of doctrinal chaos. I’m sure we’ll spend some time discussing if and when those efforts are effective. In general, for each bullet, I have more questions than answers.

*Step 4*: did the defendant’s unauthorized use create legally recognizable harm? This is also an unteachable aspect because, again, I typically have more questions than answers about what harm will suffice. The court’s flip-flop in the X v. Bright Data case is a good example of how unpredictable this topic is.

---

<a id="q-pew9chj"></a>
## Note from Eric Goldman: Introduction Part 4: For my students, I summarize the law of scraping with the following… If it’s so ubiquitous, it must be clearly legal…right?

*Topics: Legal & compliance*

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew9chj/)

Introduction Part 4:

For my students, I summarize the law of scraping with the following tagline: “Scraping is ubiquitous but not clearly legal.” This breaks my students’ brains. If it’s so ubiquitous, it must be clearly legal…right?

In order for a scraping campaign to be legal, we have to navigate ALL of the following doctrines:

* Trespass to chattels. I tell my students that they should always discuss all three of these doctrines  as a troika:

- Federal statutes, especially the Computer Fraud and Abuse Act (CFAA).

- State statutes, such as the state computer crime laws. Here in California, we focus on Cal. Penal Code 502.

- Common law trespass to chattels, such as the Hamidi and Bright Data cases.

* Copyright law (106). I spend some time explaining why ordinary web browsing might be copyright infringement because copyrighted material necessarily is downloaded into the browser’s RAM. The students really don’t like that discussion LOL. If web browsing is infringement, then scraping would be as well. In addition to the initial downloading, scrapers might encounter further 106 trouble with republishing some or all of the scraped material.

* Copyright law DMCA (1201/1202). I don’t cover this angle in class yet because it’s too underdeveloped and chaotic, but I’m sure we’ll spend some time on 1201 today. To give you a preview, the 1201 rulings to date break my brain, and I have more questions than answers.

* Contracts. Many TOSes contain anti-scraping provisions, but it’s not clear if the TOSes are properly formed. In my Internet Law course, we spend a full 2 weeks discussing TOS formation. The law evolved a lot in the 2025 decisions in Chabolla and Godun in the 9th Circuit.

There may be other legal doctrines raised by scraping, such as trademarks and privacy rights.

So here’s why I say that scraping is not clearly legal. In order for a scraping campaign to be permissible, it must survive each and every one of the doctrines enumerated above. If the campaign fails any one of the doctrines, it’s not legal and the scraper can face significant consequences (including, in some cases, criminal liability). It is daunting to build a scraping campaign that can successfully navigate so many legal doctrines perfectly.

* * *

My apologies for such a long-winded introduction (although, I remind you that I’m a law professor, so loquaciousness isn’t really that surprising, is it?) The law of scraping is so complicated and multi-faceted that it’s easy for the discussion to go down rabbitholes or for conversants to talk past each other. I hope this intro provides some helpful structure and context for my more detailed comments.

Thanks again for engaging with the AMA. A blanket apology in advance for all of the times I answer “it depends,” “I don’t know,” or “that’s a good question.” And in all cases, don’t take my word as the final one—talk with your lawyer if you are making any decisions!

---

<a id="q-pdytmtn"></a>
## What are the first five questions you ask, in order?

**Asker:**

Say a team brings you a new scraping project. What are the first five questions you ask, in order?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewi2jq/)

I partially answered this in another answer. There, I wrote (not in order):

"If I were advising a new scraping campaign, some of the questions I would ask:

* Is the scraped website likely to notice our scraping?

* Does the scraped website syndicate its data, and if so, are there other potential scraping targets we might consider? (either to balance the server load/remain unnoticed, or as a backup if the primary target cuts us off)

* Does the target have an API, and would it be better to use the API rather than scraping?

* Regardless of whether it has an API, is there a circumstance where we might be better off striking a custom licensing/data access deal with the target rather than scraping? For example, if we had a data access deal, might the data be fresher or require less cleaning?"

Only 4 questions, but the answers to those four questions should be enough to foster the needed conversations internally.

---

<a id="q-pe6dswd"></a>
## Judge said Google's bot check plausibly is one, because it tells humans… For a site that wants bots out, where's the line between asking and blocking?

*Topics: Legal & compliance*

**Asker:**

*Ziff Davis v. OpenAI* said robots.txt is a "keep off the grass" sign, not an access control under DMCA 1201(a). Then in *Reddit v. SerpApi*, another S.D.N.Y. judge said Google's bot check plausibly is one, because it tells humans from bots (that case is still at the motion-to-dismiss stage).

**For a site that wants bots out, where's the line between asking and blocking?**

After *Ziff Davis* you wrote that using 1201(a) against scraping "feels overreaching" :) Is it turning into the new CFAA for scraping anyway?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewrjjl/)

I remain deeply troubled by the early interpretations of 1201 in the AI context. The courts are turning 1201 into a general anti-trepass tool that it was never designed to be. For that reason, I remain hopeful that cooler heads will prevail on further proceedings in the pending cases, perhaps on appeal.

I posted elsewhere about how the best way to keep bots out is technological, not legal. The site should emphasize technological controls, some of which may trigger stronger legal controls when it comes time to sue.

Signals like robots.txt are low-cost, low-efficacy measures. A more effective anti-bot strategy requires much greater foresight and investment on both the technical and legal sides.

---

<a id="q-pe7ai24"></a>
## What does each one reveal about that, and which is harder for the defendant to answer?

*Topics: Legal & compliance*

**Asker:**

My question for Eric is: Google and Reddit both sued SerpApi, but they take different approaches to technical access controls, public information and the DMCA. To me, each approach implies a different view of what the platform thinks it can actually prove.. What does each one reveal about that, and which is harder for the defendant to answer?
Thanks r/WebScrapingInsider and Eric, for hosting this GOAT AMA.

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewcuzy/)

I reread both of those opinions preparing for the AMA and it absolutely made my head hurt. I honestly think the courts don’t yet fully understand the technology, and I’m sure they don’t fully understand the policy implications of a broad 1201 interpretation.

Also, it was very surprising to see Google lose the initial ruling given that it has extremely smart and talented lawyers. I think Google will be able to revive the lawsuit by repleading its case.

As a result, I think these cases are too early to draw any major lessons.

(I note the irony of critiquing Reddit in a Reddit AMA).

---

<a id="q-peaxz1p"></a>
## Can I legally scrape and store publicly available Personally Identifiable Information (PII) such as a phone number listed in a public…

*Topics: Legal & compliance*

**Asker:**

Hey Eric, thanks for doing this! I have a few questions I've been keeping for a few months:

1. Can I legally scrape and store publicly available Personally Identifiable Information (PII) such as a phone number listed in a public marketplace without violating privacy laws? Are there restrictions on how long I can keep or use this data?

2. If a website prohibits scraping behind login in its ToS, what are the legal risks of doing so anyway? Could using multiple accounts to bypass restrictions increase those risks?

3. If I scrape data from a social media platform, does GDPR require me to identify and handle users from the EU differently, even if their data is publicly visible?

4. How do you see scraping laws evolving as large-scale scraping becomes more common? Do you expect stricter regulations or enforcement in the coming years?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewux30/)

A reminder that I cannot give legal advice.

1. This question would require giving legal advice to even begin to answer. There are so many potentially applicable privacy laws! I note that are also a growing number of anti-doxxing laws that could apply here too.

2. The most important "risk" is that it becomes easier for the website to block the accounts, so any investments made in setting up the accounts or configuring the scraper could be mooted more quickly. Assuming the TOS was properly formed, then the legal risks will include TOS breach of contract, but maybe many other legal doctrines as well. Using multiple accounts might increase some risks: (1) there may be additional TOS restrictions on multiple accounts, (2) the use of multiple accounts may increase the overall technological load imposed on the site, and (3) if the additional accounts are created after the site said to quit it, that might be further evidence of a disregard for the property owner's wishes.

3. This is also a legal advice question. My first question is whether the GDPR even governs the scraper as a matter of jurisdiction.

4. As I mentioned in my introductory remarks, scraping has been going on for decades, so I don't think of it as something new or novel or growing in importance. Having said that, the AI phenomenon has put everything in a blender. There are so many lawsuits! Plus, the regulators, the public, and possibly the courts are anti-AI. That means that adverse or even draconian rules could be designed to stop the AI scrapers but could impact everyone. In my introductory remarks, I also flagged the age authentication mandates as a potentially major development for scraping because it will move a lot of content behind registration walls for reasons having nothing to do with scraping.

**Asker:**

I appreciate the reply!

I found it very hard to form actionable questions without it being actually legal advice, so I understand that you're unable to delve into some aspects further.

Just to clarify question 3, doesn't GDPR (and similar regulations) cover the data of any citizens who reside within those jurisdictions, regardless of where the scraper is from?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewyp0h/)

That is the position of the EU government. That does not mean it's a correct statement of the law. Ultimately, to enforce the law, the EU would have to reach outside its borders, and other countries may or may not be willing to let them do so.

---

<a id="q-peeip6f"></a>
## How does Reddits legal approach differ from Google?

*Topics: Legal & compliance, Scraping businesses, careers & the market*

**Asker:**

Hey. I am here more interested in your take on Reddit's case involving SerpApi and the other defendants.

How does Reddits legal approach differ from Google? And what, if anything, should a smaller scraping business take away from the arguments or rulings so far?

Thanks

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/peww7q0/)

Reddit's filings made its copyright interests clearer than Google did, which explains the dichotomous outcomes. Google should be able to fix that in future filings.

I don't put a lot of stock in the rulings yet. They are preliminary and haven't been reviewed by an appeals court. But they are chilling in the sense that they highlight how 1201 could be the anti-scraping doctrine to end all other anti-scraping doctrines. Not only would 1201 lack some of the limiting principles that curb the reach of other applicable doctrines, but it would be difficult or impossible for scrapers to design around 1201. This reinforces my point from my introductory remarks about how different entities will have different risk tolerances when it comes to scraping. 1201 is a difficult-to-quantify risk right now.

---

<a id="q-pekszhx"></a>
## In broad terms, which parts of US web scraping law are reasonably settled now, and which important questions remain unresolved?

*Topics: Legal & compliance*

**Asker:**

In broad terms, which parts of **US web scraping law are reasonably settled now**, and which important questions remain unresolved? From the outside, the whole thing to me still feel like a gray area despite the number of cases. Are there common situations where you can give a fairly clear answer?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewfaqn/)

You do recognize the irony of asking a law professor for clear answers, yes? 🤣

As I mentioned in my introductory remarks, the entire topic has become unteachable, so I would say there are a limited number of resolved issues and most key issues are unresolved. It's not unusual to feel like a legal topic is filled with gray areas, but here, I think the gray areas are more numerous and more foundational than in many other areas of the law.

Some top questions I consider unresolved:

* does a TOS restriction support TTC claims? (the unresolved footnote from Van Buren)

* how does a scraper "know" what's authorized and what isn't? What are the effects of IP address blocks, C&D letters, robots.txt?

* what kinds of harms suffered by a targeted website will be recognized by the law? For example, can a website claim that its users' loss of privacy supports the website's claim?

* the question asked earlier about who is in control of the scraper from a legal standpoint? (The Amazon/Perplexity issue)

* are there any circumstances where a scraper can obtain a legal order requiring the target website not to block their scraping? (the LinkedIn/hiQ issue)

* what are the implications of new efforts like Cloudflare's service to monetize AI scraping?

* what are the implications of offering an API to the scraped target's overall legal arguments?

* are we going to end up with a legal regime where all browsing (not just scraping) needs affirmative permission, rather than relying on some default implied permission?

As you can see, law proifessors have many questions and few answers LOL.

---

<a id="q-pem1xnk"></a>
## What would the website need to establish to bring a viable DMCA anti-circumvention claim?

*Topics: Akamai, DataDome, Kasada, Imperva & other anti-bots, Legal & compliance*

**Asker:**

Suppose I bypass an anti-bot system to collect prices from a page that also contains copyrighted descriptions and images, but my scraper only extracts the prices. What would the website need to establish to bring a viable DMCA anti-circumvention claim? Does only collecting facts make a difference?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewnopp/)

1201 is a hot mess right now, so we're still getting answers to your question. The short answer is that extracting only the uncopyrightable prices would not change the 1201 analysis at all because there are other copyrightable elements on the page that the anti-bot system is nominally "controlling access" to. For now, this is essentially the lesson from the Google v. SerpApi and Reddit v. SerpApi cases. It was only when Google didn't show it had ANY copyrightable interests in the scraped pages that the court dismissed its claim. (I'm sure Google will fix that in future filings). I don't think those rulings are the final word--the law is going to keep developing.

---

<a id="q-pese1px"></a>
## A lot of scraping techniques are treated as routine engineering decisions: Rotating IPs or using residential proxies Changing browser…

*Topics: Legal & compliance, CAPTCHAs, Stealth & headless browsers*

**Asker:**

A lot of scraping techniques are treated as routine engineering decisions:

* Rotating IPs or using residential proxies
* Changing browser fingerprints
* Solving CAPTCHAs
* Bypassing anti-bot checks

Can any of these increase legal risk even when the underlying data is publicly visible? What separates an ordinary workaround from a legally significant bypass?
Like a headless Playwright browser with a patched fingerprint hits a page with no challenge at all.

**Is that legally different from the same run against a page behind a CAPTCHA?**

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewb55t/)

The short answer is “we don’t know.” In general, the law may overlay the technological cat-and-mouse game, but it might not.

For example, even if the scraper routes around technological blocks, for TTC purposes, there still has to be legally recognizable harm. No harm, no TTC.

IP address blocks are also unclear. If a targeted site blocks IP addresses, does the scraper even know? And do the IP address blocks mean the scraper can’t scrape from unblocked addresses? We’re not sure.

Traditionally, CAPTCHAs were not considered to have much legal consequence. They were only a technological barrier, not a legal one. But now, could they be an anti-circumvention device for 1201 purposes? I’m not sure.

Note: if the scraper publicly touts its ability to technologically defeat any anti-scraping measures, that public touting could be introduced to the court as evidence that (1) the scraper is in fact circumventing the technology, and (2) the scraper knew that its access to the chattel wasn’t authorized. This is a dilemma for commercial scrapers because its customers may only be interested in transacting with them if, in fact, they can get around the technological blocks.

**Asker:**

Most technical teams I work with anchor their risk thinking around mechanisms (CAPTCHA, IP blocks, fingerprint checks) instead of consequences.

Seeing TTC as hinging on *legally recognizable harm* nudges the conversation toward concrete impacts:  are we degrading service, interfering with infrastructure, or appropriating something that courts treat as protectable?

Thanks it maps out for us and your warning about public touting of circumvention. In the scraping world, sales and docs often brag about "bypassing any bot detection," "undetectable browser fingerprints," etc. From my QA lens, that is just describing robustness; from a litigation lens, it sounds like a confession plus mens rea.

If you were setting policy for a commercial scraper, would you go as far as banning that style of marketing entirely, or is it enough to rephrase around reliability ("high success rate under normal load") and avoid explicit "we defeat your access controls" language?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewkdo2/)

I can't provide legal advice, but I can say that all marketing of commercial scrapers should be carefully vetted by a knowledgeable attorney who understands both marketing law and the substantive law of scraping for the exact reasons you specify. All of that marketing is evidentiary gold to an adversary. Plus, a judge may not understand scraping, but they do understand marketing that suggests surreptitious activity or subterfuge of property owners' desires, and they tend not to respond well to it.

---

<a id="q-petj56b"></a>
## What did LinkedIn vs hiQ case actually establish and how has the legal landscape evolved since that decision?

*Topics: Legal & compliance*

**Asker:**

Hello Eric! Welcome to r/WebScrapingInsider.

I'm sure you've see that the LinkedIn vs hiQ still gets cited as the main case defining what is and isn't legal in web scraping but since then other cases have explored contracts, copyright preemption, DMCA anti-circumvention and other legal theories.

What did LinkedIn vs hiQ case actually establish and how has the legal landscape evolved since that decision?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew9o6m/)

Personally, I don’t think the LinkedIn v. hiQ case has a particularly impactful legacy for two reasons:

1) Despite some intermediate hiQ-favorable rulings, hiQ lost in the end on the contract breach. <https://blog.ericgoldman.org/archives/2022/12/as-everyone-expected-years-ago-hiqs-cfaa-wins-dont-mean-it-can-freely-scrape-hiq-v-linkedin-guest-blog-post-part-1-of-2.htm> So the case was not a winner for hiQ, which makes it hard to celebrate as a pro-scraping victory.

2) We have not seen a lot of other courts adopt the same kind of “must-carry” injunction that the court initially imposed on LinkedIn, and I don’t think we will see many if any courts impose such an injunction in the future. It was an anomalous ruling at the time and seems to be an jurisprudential island/dead end.

Some of the key changes in the intervening years:

* The Van Buren case gave us the first Supreme Court CFAA ruling, which has implications for this ruling.

* The emergence of the AI litigation, which has dramatically increased the volume of anti-scraping litigation.

* The weaponization of 17 USC 1201, which threatens to become the anti-scraping legal tool of choice and swallow up all of the other legal doctrines.

---

<a id="q-pewc4vr"></a>
## Where do you keep up with new decisions yourself?

*Topics: Legal & compliance*

**Asker:**

Hi Prof. Goldman, thanks for joining, really appreciate it. I never looked into the legal side of scraping, but internet law in general has always interested me. Stuff like crypto scams and free speech online, and also what X has been doing, like making the API paid so a lot of small apps and researchers got cut off, putting fines for scraping in its terms, and companies suing Bright Data over it. As someone who likes creating things, I can't tell where the line is between a platform protecting its stuff and shutting everybody else out. It's just a hobby for me, I'm not trying to go pro, and I never knew where to begin. Where do you keep up with new decisions yourself? Any blogs like yours, YouTube channels, or communities for people who are into this?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewgp0y/)

Thanks for coming to the AMA! The short answer is that it's tricky to keep up with the developments in this area because they cover such a wide range of Internet Law and now AI law. Also, the legal developments are not flagged as scraping legal cases, so sometimes it takes a little work to even spot the universe of relevant and interesting cases.

Still, this is a pet topic of mine, so we are covering this issue as best we can on the blog. See <https://blog.ericgoldman.org/archives/category/trespass-to-chattels> Obviously, this subreddit is another important resource. I also use a lot of alerts in Westlaw, Lexis, Bloomberg Law, Justia, and other tools to surface interesting developments, but I'm an academic and I'm willing to wade through a lot of irrelevant material to find the good stuff. I'm sure AI tools could also be helpful here but I haven't built any myself.

---

<a id="q-pewg757"></a>
## Does that move the risk off the buyer in any real way, or do we just inherit it with less visibility?

*Topics: Legal & compliance*

**Asker:**

What i see is that most of the legal talk is about scraping directly. In prod we usually do not.

We call a scraping API like SerpApi or buy a dataset, and treat the vendor as a dependency. Does that move the risk off the buyer in any real way, or do we just inherit it with less visibility? And what breaks first if the supplier gets a takedown or a lawsuit: the data we already loaded, or just the feed going forward? Trying to figure out what we should verify before assuming the supplier has covered the legal side.

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewmgaq/)

Well, SerpApi is being put through the legal wringer right now, and its API client Perplexity is a co-defendant of the Reddit lawsuit. So "hiding" behind a third-party API may not change the analysis much,

In contrast, buying data from a third-party vendor can look quite different legally. The data vendor may face greater legal risk, but the buyer doesn't necessarily share that risk equally. For example, a C&D to the vendor may not restrict the customer's data usage. So yes, there are some good reasons to outsource to a third-party vendor.

However, (1) data from the data vendor may not be as fresh, (2) the price will reflect the data vendor's profit, (3) the data may or may not need additional cleaning or integation, (4) the data vendor may get blocked, so you're back to square 1, and (5) some claims, especially regarding any copyrighted materials provided by the data vendor, may pose the same risk to the customer as the vendor face.

Also, though the TTC doctrines generally don't have a notion of "contributory" liability, a court could also take note if a customer "induced" the vendor to break the law.

FWIW, I would never assume the "supplier has covered the legal side." As the customer, you may not care if they get sued out of existence, but I would never trust their representations that they are legally in the clear.

---

<a id="q-pewl91e"></a>
## Another question Most proxy providers and web scraping APIs take the position that they're simply… But how accurate is that from a legal perspective?

*Topics: Legal & compliance, Choosing & benchmarking proxy providers*

**Ian Kerins (ScrapeOps, host)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewl91e/)

Another question

Most proxy providers and web scraping APIs take the position that they're simply providing a tool, and that the legal responsibility for how it's used falls on the end customer.

But how accurate is that from a legal perspective?

Where does the line fall between providing general-purpose scraping infrastructure and becoming legally liable for what customers do with it?

How much protection do their Terms of Service and liability disclaimers actually provide, particularly when their services are actively enabling customers to bypass anti-scraping protections?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewyc24/)

In other answers, I talked a little about this issue of "who" is doing the scraping. This is a pretty venerable issue. In my Internet Law course, I cover the Ticketmaster v. RMG case from 2007: <https://blog.ericgoldman.org/archives/2007/10/ticketmaster_wi.htm> Even way back then, the court didn't buy the argument that the legal blame should fall only on the customer.

It's impossible to draw the line when a proxy provider assumes legal liability alongside the customer. Maybe it's better to start with the presumption that both are equally legally liable?

The provisions of the TOS between proxy providers and their customers may allocate financial responsibility between the two of them (such as through an indemnity), but odds are low that the TOS will help either party defend themselves in litigation from third party scraping targets. The courts will be much more interested in who actually did what, not in how the contract describes their relationship,

---

<a id="q-pewqyoe"></a>
## Just realized, I don't belong to this AMA, just want to say Hi to Eric Goldman, going to read your Emojis and The Law 🔨 , ❤️🫶

*Topics: Legal & compliance*

**Asker:**

Just realized, I don't belong to this AMA, just want to say Hi to Eric Goldman, going to read your Emojis and The Law 🔨 , <https://digitalcommons.law.uw.edu/cgi/viewcontent.cgi>

❤️🫶

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewwv3r/)

Thanks for reading. Emoji law remains a perennial crowd favorite. You can keep up with my emoji law blogging at <https://blog.ericgoldman.org/archives/category/emojis>

---

<a id="q-pex01ra"></a>
## When students, journalists or companies come to you about scraping, whats the question you hear most?

**Asker:**

I normally ask guests about their favorite open-source repos, but that doesnt fit this AMA, so SKIPPED.

Plus its last minute.

My quick question is: **When students, journalists or companies come to you about scraping, whats the question you hear most? And what do you wish they asked instead?**

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pex1q5c/)

I think the question I probably get the most is: "I'm trying to access uncopyrighted or public data, how/why can a server owner stop me from doing so?"

I wish others would ask more about the future of a permissioned Internet and what steps we can take to avoid it.

---

<a id="q-pe93l71"></a>
## Does the legal analysis materially change based on things such as: authenticated vs unauthenticated access honoring or bypassing technical…

*Topics: Legal & compliance, Residential, ISP & mobile proxies*

**Asker:**

I’d be interested in how you’d separate legal risk at the infrastructure-selection stage.

Suppose a business is choosing proxies for collecting publicly accessible data. Does the legal analysis materially change based on things such as:

* authenticated vs unauthenticated access
* honoring or bypassing technical access controls
* residential vs datacenter routing
* geographic routing
* contractual terms attached to an account

In other words, are there infrastructure choices that should be treated as legal/compliance constraints before any scraping performance testing begins?

**Eric Goldman (Santa Clara University School of Law)** · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pewhlyr/)

I've never made that kind of vendor selection myself, so the short answer is "I don't know." I would never rely on any vendor promises that their tools are legally safe, and I would be skeptical of any vendor promises that you won't get blocked. In other words, caveat emptor.

Ultimately, if the proxies work and you proceed undetected, then let the good times roll. But once you get detected, then legal consequences could follow regardless of how the proxy is architected.

---

## Questions without an expert answer

Asked during the AMA but not answered by a guest. Useful for future AMAs and content.

- View in your timezone: [This Friday, October 9, at 11:00 AM PT][1] [1]: · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pdygt2v/)
- Could you introduce yourself to the community? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/pew7wdl/)
- For example my town puts recordings of their city council meetings online via a third party service (sometimes… Can those recordings be scraped? · [source](https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/comment/peyovmv/)

---

## How to cite

Credit the guest by name and the source AMA, with a link:

```text
Eric Goldman (Santa Clara University School of Law), Web Scraping Insider AMA #12: "Is Web Scraping Legal? with Professor Eric Goldman" (r/WebScrapingInsider, hosted by ScrapeOps, 2026-10-09). https://www.reddit.com/r/WebScrapingInsider/comments/1wy07fq/
```

To cite a single answer, use the `credit` field for that question in [`data/qa.jsonl`](../data/qa.jsonl), which links the exact Reddit comment thread.
