---
title: "using option liquidity metrics"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-11-19T12:21:31.128Z"
url: "https://moontower.substack.com/p/using-option-liquidity-metrics"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2592
---

# using option liquidity metrics

Friends,

We spent the last couple months upgrading our moontower.ai backend. This has allowed us to expand our vol analytics coverage from ~400 tickers to over 3,000. This is much more fun as it unlocks a much larger universe for analysis and even doing things like computing implied and realized correlation for SPX and its sub-sectors.

[![](images/bb52488380af845d.png)](https://substackcdn.com/image/fetch/$s_!ZgaC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd92100a9-6d33-4aff-90be-55f46b4c476d_2685x694.png)

![](images/cf45baa196555851.png)

Our analytics have a highly cross-sectional lens. For example, our Trade Ideas classifier sorts names into Buy Vol, Sell Vol, Buy Calendar, Sell Calendar according to features of a name’s vol surface, accounting not just for how they sit in their own history but ***relative*** to whatever list of names you have populated.

Because the analytics are so watchlist-based, we provide filters for sectors, themes, whether a name has earnings in the next X weeks, as well as a **liquidity filter.** The liquidity filter is important because names with unreliable vol surfaces will contaminate cross-sectional comparison.

Before the upgrade, we maintained 3 liquidity tiers, brilliantly named High, Medium, Low. Membership in a tier depends on how wide the typical bid/ask is in vega points for a name’s 1-month ATM options. With ~3,300 tickers on the platform, we need a finer grading of tiers. With just 3 tiers, you get a situation where WMT or JPM are considered low liquidity, but so is some turd that trades 500 options a day.

As I studied the options market to come up with a finer tiering with coherent cut-offs, I found a treasure of observations, ranging from expected to highly surprising. This post will cover:

1. what we’re measuring
2. the new tiers and why we drew them where we did
3. observations along the way (and my theories for why they exist)
4. screens you can build yourself to go looking for trade ideas

Our AI agent can pull option chain endpoints to return daily volume and open interest for every strike and expiry. If you prefer your own agent it’s as simple as toggling our connector for the MCP server: [moontower.ai/data](https://moontower.ai/data)

**I use Claude + voice mode to talk through ideas in the car with access to our options data!**

## what we’re measuring

**Width**

1. Look at options between 0.35 and 0.50 delta with about 30 DTE.
2. Measure the bid-ask in vol points (width in dollars divided by vega) and express it as a share of implied vol.
3. Sample it through the trading day instead of at 4:00 PM, when markets are at their widest, and take the median over a week. SPY comes out at 0.4%. AAPL 3.9%, MSFT 7.3%, WMT 12%. Some tiny biotech nobody trades, 80%+.

**Volume (ADV)**

Average contracts traded per day over the last 20 sessions.

**Open interest (OI)**

Contracts outstanding.

Important to understand:

1. OI is published as of the prior close, so a trade that prints on Tuesday shows up in OI on Wednesday. KBE traded 40,000 Jan 2028 62 puts on Oct 14, and the OI appeared on Oct 15, on a day with 3 contracts of volume.
2. OI has no direction. It tells you a position exists, but nothing about who the buyers/sellers are.

**Turnover**

Volume divided by OI. The median name in our universe trades about 3% of its open interest a day, but the market as a whole turns over much faster, about 12% a day, because volume is concentrated in a small number of names.

**Line**

One strike, one expiry, one side (call or put). Most of the interesting stuff happens at the line level.

## the new tiers, and why we drew them here

Start with where the volume is. Line every name up from tightest to widest and add up the option volume as you go.

[![](images/4a6d89a34e253f5b.png)](https://substackcdn.com/image/fetch/$s_!2nU1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F023a47b5-81d5-4c77-a854-7061e9cd4843_1920x1120.png)

The solid line is the market. The dashed line is the ticker list.

* SPY alone is 17% of all option volume. SPY, QQQ and SPX together are about 37%.
* Half of all option volume trades in 15 names, every one of them tighter than 2.4%.
* 90% trades in names tighter than 15%. 95% in names tighter than about 21%.
* The last 5% of volume is spread across about 2,200 names. That’s two-thirds of the universe. In Amazon-as-bookseller speak, this is the “long tail”.

Understanding how volume is distributed is important because we want the liquidity grades to be fine where the bulk of trading actually occurs.

We settled on five graded tiers and an overflow:

[![](images/c55a633e4d57b340.png)](https://substackcdn.com/image/fetch/$s_!Ivsq!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2deb093f-3b1e-43a2-bd5c-506527d499fe_1920x736.png)

(Another 115 names don’t have enough quotes near the money to rate. This can be totally illiquid names or stocks with very low prices where the gap between strikes is a large percentage of the spot price.)

How did we settle on those tiers?

**Where the overflow starts**

20% is a nice round number where the volume peters out. Tiers 1 through 5 hold 95% of all contracts. It’s also about where you land if you start from activity instead. Names right at 10,000 contracts a day, or 100,000 open interest, average 18–20% wide. Everything past 20% goes in one bucket.

**How fine to slice**

We looked at grading in 1-point steps at the top. The volume supports it (SPY, QQQ and SPX really are in a class of their own), but a tier with four names feels like an exception more than a filter. The grades we chose ensure at least 20 names and at least 7.5% of all volume.

**Where to put the cuts**

The bands get wider as you move out: 3 points, 3, 3, 5, then 6 to follow volume, which thins out as width rises. An even ladder (4, 8, 12, 16, 20) is easier to remember but isn’t data-driven. It lumps AAPL and GOOGL in with SPY while wasting a whole tier on the 16–20% names, which carry under 4% of volume.

**FYI**

1. The cutoffs are fixed widths, not percentiles, so a tier means the same thing on a quiet week and an FOMC week. If spreads widen everywhere, names drop a tier, which is what you’d want. We will backfill tiers and expose them to the API/MCP so you can see how names move in and out of liquidity tiers through time.
2. Width is measured as a share of implied vol, which flatters high-vol names and punishes low-vol ones. HYG is an edge case that lands in Tier 6 despite being liquid because its implied vol is tiny, so a one-tick spread is a big share of it.

Which brings us to some fun questions around the relationship of market width, volume, and open interest. We expect tight markets to be correlated with high open interest and volume, so what is going on when they aren’t and ***what could that mean?***

## what we saw while exploring the data

#### activity is concentrated, and width tracks it

[![](images/13660a8b74a878b8.png)](https://substackcdn.com/image/fetch/$s_!_zXp!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F381ffa86-b0e8-4cde-b1bd-8cc9fb6ddca5_2400x1184.png)

This is expected.

Concentration looks the same if we measure by volume instead of market width, confirming the distribution of liquidity (and even though those visuals don’t ensure that it’s the same names, they pretty much are.) The top 100 names by volume account for 85% of all contracts traded. The top 500, 97%. The other ~2,800 share 3%.

Markets get tighter as activity rises, steeply at first. Past about 3,000 contracts a day it flattens: from there to 30,000 a day the median sits around 15–20% and the dots spread across a 3–5x range (mostly between Tiers 4 and 5). A lot of names, but not a lot of volume.

### volume and OI [mostly] move together

[![](images/ec08ec9f60626201.png)](https://substackcdn.com/image/fetch/$s_!QkmK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F13149e23-ed08-423e-8672-9a92d98c7738_1920x1376.png)

Volume and open interest line up remarkably well across the universe (correlation 0.94 in logs). What do we think is going on when they don’t?

Let’s separate into categories.

#### **Volume far above OI**

Case 1: The prevalence of 0DTE.

SPY trades 66% of its open interest every day!

QQQ 60%, NDX 57%, SPX 40%.

The options expire the same day, so they do not affect OI. These are also the tightest markets we measure.

Case 2: small caps with something going on **🚨**

JANX turns over 16% of its OI a day, and its OI is 2.4x what it was a month ago. WGS: 19%, OI up 2.2x. Only 42% of JANX’s open interest and 30% of WGS’s was sitting on the same lines a month earlier. That’s fresh positioning.

#### **OI far above volume**

Consider a couple of names.

EWC has 407,000 contracts open, and on a typical day it trades about 120.

KBE has 217,000 open and also trades about 125 on a typical day.

Over the past year, their average daily volume is much higher, about 3,400 and 2,100, which tells you the volume is chunky, not steady. If we break the OI down by line, it looks nothing like a liquid name. AAPL's biggest line holds 1.6% of its open interest. In these names:

1. the biggest line holds 14% to 43%
2. the top five hold half to all of it
3. 3% to 99% was sitting on the same lines a month ago.

The obvious next question is “When did these chunks arrive?”

**EWC examination**

EWC's history looks like one institution managing a long-dated put hedge.

On September 16, 2025, with the ETF around $50, 30,000 Jan 2027 34 puts closed and 30,000 Jan 2027 40 puts opened the same day.

A week later, 69,000 of those Jan 2027 34s traded, open interest in them fell by 56,000, and 69,000 Jan 2028 35 puts opened. That's a roll, out one year.

On May 8, 2026, with EWC at $58, 48,000 each of the Dec 2027 40 and 35 puts traded, almost all of it opening.

Today EWC's OI is 86% puts, led by those Dec 2027 lines with the ETF at 60.

**KBE examination**

The regional bank ETF looks like the same kind of book.

On January 7, 2026, with KBE at $62, 30,000 Jan 2027 59 puts and 30,000 Jan 2027 53 puts traded and both became new open interest the next morning, along with 19,500 June 2026 56 puts.

On March 6, it was 30,000 each of the Jan 2028 55 and 40 puts. On October 14, it was 40,000 Jan 2028 62 puts and 20,000 Jan 2028 45 puts, all new.

In between, April brought 25,000-lot trades in the Jan 2028 65 calls and some of those same puts, partly opening and partly closing, complicating the picture.

KBE's OI is now 90% puts, two-thirds of it dated past mid-2027.

I would assume that sizeable, chunky hedges like these trade “by appointment”. The order is likely controlled by a broker who is close to the client and who shops it to a small number of market makers who compete on price to win the deal. The market makers who compete for the flow likely have a decent idea of when the customer is likely to roll and of course the delta impact of the trade, which they will anticipate as it starts getting quoted. The list of market makers who get the “show” is small because only a subset of market makers a) deal in single stock options and b) are in the business of warehousing otherwise illiquid risk. You can think of these market makers in a heads-up poker game with the client. The flow isn’t toxic; it’s almost certainly a hedge. So the market maker is in the position of being the house at a high-limit table. They aren’t worried about card-counting but must still have the capital to bank the risk.

But these volume and open interest characteristics can help you track down corners of the option market where illiquidity and edge will be found in tandem.

Other examples where the OI exceeds volume:

**Zombie OI**

ARBE trades at $0.44, and 43% of its open interest is the $4 call expiring this week. Those calls traded in May with the stock around $1.

In EH, BZAI and ARBE, 84% to 98% of the OI is so far out of the money the delta rounds to zero.

**New listings**

A name that just listed options has OI building from zero. Turnover numbers (volume / OI) will run hot until the options market ages. The market will also look tighter than the OI would predict. Easy examples are SPCX and what will likely be the case for the upcoming ANT option listings.

### who quotes tighter or wider than their activity suggests

[![](images/1d16f1940103a069.png)](https://substackcdn.com/image/fetch/$s_!E9e9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc8a43344-c233-4eea-9f90-337b7c6f59dd_1760x1440.png)

In this simple plot, volume and OI explain about 40% of the variation in width.

But volume and OI will understate liquidity (i.e., market tightness) in cases where equity options are not the primary vol market. For example, gold, silver, Treasury futures, and commodities tend to have highly liquid futures options markets, and the equity options for their ETF analogs have a pathetic fraction of the outstanding vega and OI but retain tight markets.

SLV quotes 2.0% wide when its activity says 7.6%. GLD 2.7% vs 7.3%, TLT 1.9% vs 6.5%, IEF 4.4% vs 11.2%.

From here it gets tricky. The rest of the futures trackers don’t seem to sit on the line. DBC, WEAT and SCO are about 3x wider than predicted, as is TMF, the 3x Treasury fund. But from experience (as a commodity vol trader I did a lot of RV trading between ETF and futures options of the same asset), I can tell you that even if a CORN quote looks wide, your fill will be very close to the fair vol, which was determined in the highly liquid futures options market. There are enough market makers with their sights set on both markets to keep the arb tight.

## what to look for

**1. Lumpy volume**

Compare a name’s average daily option volume over the past year to its median day.

*How to read it:* When the average is 10x the median (or let data drive the cutoff), the volume comes in big blocks rather than a steady flow. By tracking down what and when the spiky volume occurred, you can, at the very least, score a view of a short-handed or heads-up poker match.

**2. Large opening trades.** Find lines where one day’s volume is a big share of the name’s total that day, and the next day’s OI rises by most of that volume.

This is a view of NVDA options expiring in 2027. The blue font highlights names where volume > OI.

[![](images/c5c15a2d54ef3aea.png)](https://substackcdn.com/image/fetch/$s_!F322!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fde83464e-3ec2-47e0-b0c5-d8a368e5b25f_2049x700.png)

NVDA 11/16 via moontower.ai

*Pro tip:* If two lines trade in the same size on the same day and both land as new OI, it’s probably a package.

**3. Following trades**

For names that are NOT in the highest tiers, you can really form a picture if you track positions over time. Take a print from screen #2 and watch that line’s OI every day afterward.

If OI drops in one line while a later expiry or another strike in the same expiry builds by the same amount on the same day, this is likely a roll, which tells you the holder still wants the exposure (EWC’s puts).

**4. Tighter or wider than activity suggests.** Measure each name’s bid-ask in vol points as a share of implied vol, then compare it to names with similar volume and open interest.

Tighter than activity predicts means the primary market is elsewhere (e.g., a futures market, a sibling ETF, a home listing in the case of ADRs).

Wider than activity suggests is probably a sign of a small number of chunky customers. Good place to poke your nose. See #1.

Stay groovy

☮️

---

*Data notes: published Moontower universe as of 11/16/26.*
