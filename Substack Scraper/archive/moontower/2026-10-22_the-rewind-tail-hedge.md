---
title: "the “rewind” tail hedge"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-10-22T11:39:33.091Z"
url: "https://moontower.substack.com/p/the-rewind-tail-hedge"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2452
---

# the “rewind” tail hedge

Friends,

Last week’s *[2 risk premiums that work together](https://moontower.substack.com/p/2-risk-premiums-that-work-together)* spelled out the reasoning, risk, and sizing of my TIPs+oil trade.

I didn’t consider the trade in terms of any momentum characteristics, but one leg is a falling knife, and the other keeps making new highs. The risk portion for both the components of the trade and the total portfolio relies on estimates of volatility both now and as the future leg ages.

The issue with volatility is that it’s an incomplete description of risk. It’s a sampled standard deviation which has both practical and philosophical shortcomings.

The practical drawback is that there are many standard deviations. Do we sample daily, weekly, or monthly returns? Do we consider ranges? Are the variations correlated with the price level? These are practical questions you are forced to contend with once you start looking at data. The good news is that an ensemble of approaches, for example, just averaging a bunch of volatilities from different sampling windows will give a number that’s strongly correlated with any particular measure you choose *once you’ve accepted that a sampled measure of deviation is useful.*

**The zoo of volatilities**

The reason to see this from so many angles is that for high-volume options trading, the difference between 26% vol and 27% vol is an edge. The number of ways to measure vol leads to disagreement. By measuring vols in different ways, you hope to triangulate a better estimate than the one set by the marginal price taker who may not be thinking about vol at all, but it also clues you in on why another vol-aware player might disagree with you.

1. [Risk Depends On The Resolution](https://moontower.substack.com/p/risk-depends-on-the-resolution) (Jan 7, 2024)
2. [Thinking in N not T](https://moontower.substack.com/p/thinking-in-n-not-t) (Jan 10, 2024): autocorrelation, which comes up 24 times in this one
3. [Volatility Depends On The Resolution](https://moontower.substack.com/p/volatility-depends-on-the-resolution) (Aug 22, 2024)
4. [The option market’s point spread](https://moontower.substack.com/p/the-option-markets-point-spread) (Oct 24, 2024): part 1, VRP as a point spread
5. [The option market’s point spread part 2](https://moontower.substack.com/p/the-option-markets-point-spread-part) (Oct 31, 2024): how the VRP changes with sampling frequency
6. [Misconception about harvesting volatility](https://moontower.substack.com/p/misconception-about-harvesting-volatility) (Mar 13, 2025)
7. [The 2 vectors of volatility scaling](https://moontower.substack.com/p/the-2-vectors-of-volatility-scaling) (May 8, 2025): how autocorrelation understates vol
8. [Options on Levered ETFs Part 2](https://moontower.substack.com/p/options-on-levered-etfs-part-2) (Oct 23, 2025): has a section on path dependence and time resolution
9. [The Coastline Paradox in Financial Markets](https://moontower.substack.com/p/the-coastline-paradox-in-financial) (Dec 11, 2025)
10. [How a high implied vol can be cheap](https://moontower.substack.com/p/how-a-high-implied-vol-can-be-cheap) (Mar 5, 2026)
11. [Hurst](https://moontower.substack.com/p/hurst) (Jun 11, 2026)

The philosophical drawback to volatility is that it’s but one feature or moment of a distribution. Standard deviation is a useless summary of risk to Taleb’s turkey. The hazard for an oil long is not as sharply discontinuous as Thanksgiving is for gobblers, but it doesn’t feel smooth either. The sharp oil rally is due to the war with Iran, an event that comes with a switch. What if we just stop fighting? From the barrel’s perspective, what if 2026 just un-happens?

We don’t use volatility to price tails.

*From [Pigs on the Wing: vol tells us nothing about extreme moves](https://moontowermeta.com/pigs-on-the-wing-vol-tells-us-nothing-about-extreme-moves):*

*See the table mapping ATM vol relationship to the likelihood of ~10% selloff in a Black-Scholes world:*

[![](images/1fc834a77e3c65b3.png)](https://substackcdn.com/image/fetch/$s_!d-df!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F526b20d8-95b8-49d7-b510-4ffba2fbbad0_725x406.png)

*But a lesson that is far more important jumps out:*

***Implied volatility—the second moment of the return distribution—has almost no direct connection to the probability of catastrophic price moves!***

*Look how likely a 1-month 10% selloff is as a function of implied vol. If vol is 15% instead of 12% such a sell-off is 4x as likely and if it’s 18% instead of 12% it’s 10x as likely.*

*Just think of VIX…it can easily be 12 or 18, right? But what you should really take away from that is that volatility tells us very little about the tails.*

So how can we think about risk beyond just volatility?

I’ll walk you through the logic I used to identify, price and size a tail hedge for this portfolio.

### The rewind

How much do various expressions of oil drop to go back to pre-war levels:

[![](images/dc6c2f17a40905ad.png)](https://substackcdn.com/image/fetch/$s_!EppG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F153494b4-d3c8-470b-836f-ea85ab16df45_2400x770.png)

WTI for Dec 2026 delivery spent time as a 12 -month future, 11-month future, 10-month future, and so on until now, when it has about a month til expiry.

Meanwhile, the continuous front-month future, which is the closest contract to spot oil, is up the most.

Finally, XLE, a basket of energy stocks is up the least.

[![](images/86e47e521c3ca8d9.png)](https://substackcdn.com/image/fetch/$s_!Hmdc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe30458ee-c470-43dc-b0cc-f05d06240942_2348x1146.png)

WTI futures Dec 2026 via IBKR

We are going to think about a tail hedge not from a volatility perspective but from a jump perspective. How is a rewind priced?

Energy stocks are a convenient place to look for an oil hedge for 2 reasons:

1. XLE options are liquid enough and cheap to trade just as options on oil futures are.
2. XLE doesn’t suffer from the underlying changing. When you buy a 1-year option on oil futures, you are buying an option on an underlying that has a changing nature. A 12-month future behaves differently from a 1-month future. Let’s not contaminate our tail hedge with roll effects.

But before using XLE as a stand-in for oil, check how closely it actually follows oil.

Four checks, using daily closes since Jan 1.

**1. Day to day, XLE follows oil only loosely.**

The correlation between XLE’s and USO’s daily returns is 0.62. Correlation tells you how much two things move together but in units of standard deviation. We use beta to transform correlation to percent moves because it scales by the name’s own volatility.

beta = correlation × (XLE vol ÷ USO vol) = 0.62 × (23.1% ÷ 54.3%) = **0.26**

So, on a day USO moves 5%, XLE typically moves 1.3%.

[![](images/1b4793887c5bcb20.png)](https://substackcdn.com/image/fetch/$s_!v7_u!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F97b2c7b5-bae1-481f-8554-761d70b5cc4b_2400x1536.png)

Square the correlation and you get the share of XLE’s daily moves that oil explains: 0.62² = 0.38. Oil explains 38% of XLE’s vol.

Correlation and idio math review: *[From CAPM To Hedging](https://moontowermeta.com/from-capm-to-hedging/)*

**2. XLE’s behavior if we strip out oil**

XLE is a stock fund, so you’d expect it to rise when the S&P rises generally, but logically, we suspect oil companies’ gains are not something the wider economy celebrates. Since broad stock indices include oil our suspicion is not easily confirmed. After all, oil and SPY and QQQ and IWM are all up a healthy amount in 2026.

We need a closer look.

To check, take the oil out of XLE and see what’s left:

1. Each week, predict XLE’s move from oil alone: predicted move = 0.24 × USO’s move. (0.24 is the weekly beta, same idea as above, just sampling weekly.)
2. Subtract the prediction from what XLE actually did. The leftover gap is unexplained by oil.
3. For example, if USO is up 10% for the week, the prediction is XLE +2.4%. XLE actually rose 4%. The leftover is +1.6%.
4. Line up all the weekly leftovers next to SPY’s weekly moves and measure the correlation.

[![](images/d91466efc7247184.png)](https://substackcdn.com/image/fetch/$s_!owyM!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9057da2d-91d6-4b7d-a54f-9d1a772bb20f_2400x1536.png)

The remaining correlation is **−0.44**. It’s only 41 weeks, but with oil stripped out, XLE tends to fall in weeks the market rises. I don’t know if it’s an overreach to call it rotation, but money seems to be passing hands between energy and everything else.

[The most profitable trader I know of in 2026 saw a slightly more nuanced version of what was happening early on and nailed the second-order lead-lag effect. I feel like I’m merely showing up at the scene to take the report, but this individual saw it from very little data and reasoned their way to the right strategy.]

**3. The oil link is tighter than the daily numbers suggest**

The XLE vs oil beta is not as weak as daily sampling indicates. This validates our intuition that XLE and oil are in fact strongly linked.

We can see this from 2 angles:

1. Vol by horizon.

XLE’s daily moves understate its vol.

**23.1%** daily

**24.5%** weekly

**25.7%** monthly

Higher vol at longer horizons reflects autocorrelation, trend, drift, whatever term you want. (The monthly number rests on just 10 months ofc.)

2. Total move.

Compare the whole move since Jan 1:

* XLE: ln(67.20 ÷ 44.71) = 41%
* USO: 78%
* Ratio: 0.41 ÷ 0.78 = **0.52**

That’s double the daily beta of 0.26. Over the full year, XLE has captured about half of oil’s move~~,~~ not a just quarter.

**4. XLE tracks the back of the oil curve**

USO holds front-month futures. Instead, compare XLE to the contract that was a year out on Jan 1, CL Dec 26 (~$57 then, $93.97 now):

* CL Dec 26: ln(93.97 ÷ 57) = 0.50
* XLE ÷ CL Dec 26: 0.41 ÷ 0.50 = **0.82**

An oil company is worth what it earns over many years, so next month’s oil price matters less to it than where oil settles over the next few years. This supports the case for using XLE as a proxy hedge for the Dec2027 oil futures I bought.

In sum:

[![](images/f90cafa7b03cd07a.png)](https://substackcdn.com/image/fetch/$s_!A0Ts!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F72fdf8bb-4085-48c7-885e-d9edb36eb052_2400x1230.png)

**What this means for the hedge**

XLE is part long-dated oil, part rotation trade. Rewinding means XLE −33.5% and 12-month oil −39%. Close enough that XLE puts struck near the rewind level are a reasonable stand-in for “2026 un-happens in deferred oil,” even if it doesn’t track oil short term.

### The screen

Using the moontower.ai [Verticals workflow](https://moontower.ai/blog/introducing-verticals-workflow), I filtered for a −1.5 SD move to December 2027 (corresponds to XLE falling **−34.2%**), which represents the “rewind”.

[![](images/1c9bcd21adf28451.png)](https://substackcdn.com/image/fetch/$s_!Yj6M!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd09b6b51-50e2-4304-8a62-8b3b3a3e26cb_2139x581.png)

The screen’s XLE pick is the **45/44.5 put spread**: 0.04 for a 0.50-wide spread, an **11.5×** payout. Tied with COP for the richest on the list. For reference, SPY’s 610/605 pays 8.4x, IWM’s 200/195 pays 10.1x.

#### The market up close

I used moontower.ai’s IBKR connector (this is still in testing, so not rolled out to everyone) in our agent to get a current quote for the XLE 45/44.5 put spread.

[![](images/3dcdcaba720bac37.png)](https://substackcdn.com/image/fetch/$s_!g_gf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe572e5e4-c40f-4baf-8a8b-da299562679a_896x954.png)

* 45 put: 0.48 bid / 0.56 ask, 30,401 open interest
* 44.5 put: 0.44 bid / 0.61 ask, **36** open interest
* Spread quote when RFQ’d: **0.00 bid / 0.12 ask**

Both strikes carry about 27% implied vol, so fair value for the spread is a few cents. The legs are just wide.

So what’s it actually worth?

### Pricing the spread

The leg quotes are too wide to price from, but we can estimate a value for the spread from scratch. Assume flat skew (the same vol at both strikes since they are so close together) and run Black-Scholes on the forward:

* Forward: $69.75. Backed out of the option prices themselves: call minus put at the same strike, at the 60 and 67.5 strikes.
* Time: 431 days, 1.18 years.
* Vol: about 27%. That’s the market’s vol out at these strikes, and it prices the 45 put at 0.485, right inside its 0.48 / 0.56 market. The 45 put is about a 5-delta put.

[![](images/5043cb0a51d593c3.png)](https://substackcdn.com/image/fetch/$s_!GQWI!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb8a815bb-2c22-40b0-a444-9871c3ee5752_2400x992.png)

At 27% vol the spread is worth **0.043**.

Notice how little the vol assumption matters. Move vol 2 points and the 45 put alone changes by about 0.14 (0.07 per point). The spread changes by about 0.01 (0.005 per point). The long 45 and short 44.5 cancel almost all the vega. Which also means the spread is immune to implied skew levels.

[![](images/551f466cf8078ac1.png)](https://substackcdn.com/image/fetch/$s_!nrlW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fef3dfddd-284f-4a16-b72f-c0014c9cc7cf_1730x1023.png)

XLE’s 10-delta put skew is only around the 20th percentile of its history. Not shocking since energy is in a spot-up, vol-up regime, so the market expects a selloff to come with *lower* vol, not higher. This departure from the typical inverse spot-vol correlation keeps downside puts from carrying much too much of a premium. Near-zero vega means the spread’s price is simply about the odds of XLE giving back the year.

**How it actually traded**

Built from the individual legs, the market was **−0.13 bid / 0.12 ask**. That’s 0.25 wide on a spread that can only ever pay 0.50. Useless. When I asked for a quote on the spread itself, it came back **0 bid / 0.12 ask**. So the offer didn’t budge from the legs, but the bid tightened to 0.0. Lovely.

I bet that counts as price improvement. Thanks for fulfilling the obligation in exchange for your [market maker privilege](https://moontower.substack.com/p/market-maker-privilege).

The published Moontower Fair Value for the spread was **0.04,** matching the simple option pricing exercise output.

Moontower Fair Values for spreads come from local curve fitting logic.

I bid 0.03 and got nothing. Then I got filled at **0.04**.

(Although I paid .005 commission per leg or .05 net for the spread, which materially changes the payout to .46/.05 or 9.2-1. Being on the other side of a market-maker reminds you that market-making is a good business pretty quickly, especially if you have any sense of proportion.)

Feel free to price the spread in any option calculator, using one vol for both strikes anywhere in the range of IVs around those strikes, and you get somewhere between 0.032 and 0.042.

### The position

[![](images/58290699f79b4dfa.png)](https://substackcdn.com/image/fetch/$s_!LdmZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7fc5e5b1-4a92-4cee-86f8-367f29b11212_2400x954.png)

200 spreads cost $800. At exactly the rewind, $5,800. Below $44.50, $10,000.

Against my oil leg ($80k of Dec 27, 1.07 contracts, paired with $320k of TIPs for equal risk): assuming Dec 27 started the year near $57, about where Dec 26 was, a rewind costs the leg about $18,750. The spreads cover about 31% of that at exactly the rewind and 53% at full payout.

The spreads offer a healthy payout, especially compared to what put spreads across the market offer and tail insurance against a portfolio already has a healthy risk/reward (as explicated in last week’s post…also the reward is understated because I treated the oil leg as full notional when, in reality, you only need to post a ~10% margin).

### Takeaways

1. **Using a “rewind” of a bipolar scenario is a clean way to pick a strike.** Using sampled volatility to handicap extreme moves will underestimate extreme moves or, more accurately, don’t tell you anything about extreme moves. The eyeball check of syncing price moves to what changed in the world (oil went up >50% because of war) is a conservative override of “vol predicts an X% chance we drop by Y%”.
2. **Hedges have basis risk.** XLE is half oil, half rotation right now, but daily betas probably undersell how much it moves with oil over longer windows.
3. **Payout ratios and mid markets are garbage-in, garbage-out problems.** Triangulating a fair value by understanding how sensitive your option pricing is to assumptions can help you execute better when the quotes are wide.

A word on taxes:

* XLE options are not Section 1256: gains and losses are short-term in a taxable account. You’re probably going to lose your premium on the hedge so most of the time this helps.
* Oil futures are 1256 contract so while you enjoy 60/40 tax treatment, you are taxed on a mark-to-market basis based on p/l on 12/31/2026
* Bonds held in a non-taxable account

Stay groovy

☮️
