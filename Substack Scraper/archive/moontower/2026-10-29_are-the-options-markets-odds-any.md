---
title: "are the options market's odds any good?"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-10-29T11:32:32.362Z"
url: "https://moontower.substack.com/p/are-the-options-markets-odds-any"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 3070
---

# are the options market's odds any good?

Friends,

We recently introduced the [Verticals workflow](https://moontower.ai/blog/introducing-verticals-workflow), a screener for directional traders. You pick an expiry and a move measured in standard deviations (say +1 SD), and for every name on your watchlist, it finds the tightest vertical spread that is fully in the money if the stock gets there.

[![](images/9b3bfa9cc1c80200.png)](https://substackcdn.com/image/fetch/$s_!C27_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe090cf5d-fa5e-4d61-bb97-24e869e2464d_2083x889.png)

The tool is convenient because the move is sized by each name's own vol, so a 1 SD rally in SPY and a 1 SD rally in TSLA are apples to apples. The price it shows is a Moontower fair value computed from a smoothed mark that lives inside the bid-ask. The screener sorts by `Payout`. For example, a 1-point spread that costs 20 cents pays 4 to 1 if the stock hits the target.

**What do we expect the payout to be for a 1 SD rally?**

A 1-standard-deviation move or bigger happens about 32% of the time, split between the two tails. Therefore, a move of at least +1σ to the upside happens about 16% of the time.

If stock prices are lognormally distributed, then the fair payout on the spread is 84 to 16, or about **5.25 to 1**.

If we invert the payout, we get an implied risk-neutral probability. A spread costing 20 cents on a $1 width is the market pricing about a 20% chance of the spread expiring in-the-money. If you thought the probability was greater than 20%, then the spread can be a compelling buy.

Coming up with your own probability for a stock doing X is your personal quest, just like handicapping sports teams’ win probabilities is the ongoing work of a speculator. But just like point spreads in sports, where the obvious question is how well point spreads and moneylines map to outcomes, the question for the vertical spreads is:

***How well do implied probabilities map to where the stock expires?***

We ran the Verticals screen back through history. For every spread, we compared the probability the market priced with what it actually paid at expiration.

**About the study**

We examine 42,500 spreads across 434 stocks and ETFs, using monthly expirations from February 2022 through September 2026, all priced with the same fair value the tool uses. Most of that sample is recent since our coverage has been growing over the years.

**How well did market probabilities predict reality?**

Besides the results of this study, stepping through the method and design choices will be illuminating for those setting out to tackle similar research questions.

Below the line:

* how to turn a vertical’s price into a market-implied probability and score it against what the spread actually paid
* backtest traps
* the reason for and effect of shrinking sample sizes
* why it’s easy to conflate risk premiums
* understanding the market-maker’s edge
* how no-arbitrage pricing creates opportunity for risk-takers
* how a large edge in prediction market and binary bets compares to investing in SPY

## how the study works

Let’s start with a worked example of estimating implied probability since this same procedure is repeated 42,500 times.

[![](images/7cab9bf101a668c6.png)](https://substackcdn.com/image/fetch/$s_!LtWM!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3be4627f-a6db-4224-ab56-493313fc48bd_2256x1668.png)

On March 19, 2025, SPY was 569.22 with 30 days to April expiration. Implied vol was about 17.3%, which makes a 1 standard deviation (SD) move over 30 days about 5%.

A 1 SD drop places SPY near 541.

[![](images/35818b79fbbd6333.png)](https://substackcdn.com/image/fetch/$s_!eWQ-!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F45c10033-d0c8-4b42-9a76-4f942065ecf5_2256x1490.png)

The 543/542 put spread pays $1 if SPY finishes below 542. Its fair value was 15.6 cents, so the market's probability of SPY finishing below 542 was **15.6%**. Expressed as odds, that's 84.4/15.6, or about 5.4-1 against.

In this case, SPY closed April 17 at 526.41 (the monthly expiry that contained “Liberation Day”), so the spread paid the full dollar. This single sample of “market forecast”\* vs outcome will become the core loop for tabulating results.

\*Risk-neutral probabilities are not actually forecasts, but a study like this offers insight into just how calibrated or not those probabilities are to reality.

## Setting up

[![](images/a4844acd4460bfd6.png)](https://substackcdn.com/image/fetch/$s_!XtzY!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faa9795dd-9eb5-460a-987b-e17c20f7aa83_2256x1592.png)

A few design choices:

**Fair value vs mid**

Raw option mids are noisy, so we ran the study using 2 spread prices:

1. The Moontower fair value from the Verticals tool, which reflects a best-guess as to what price the spread might actually trade for.
2. The “ask” price, which is what you'd pay if you lifted the offer.

**The score**

For each spread, the market’s probability = price ÷ max payout. Compare that to what the spread paid at expiration, as a fraction of max payout. The gap is in cents per $1 of max payout, **which is the same as percentage points of probability**. A +4¢ gap means a spread priced at 25¢ paid back 29¢ on average. As a return on the premium you paid, that’s about +16% (4 ÷ 25). Where we quote returns later, they’re returns on premium (I’m not generally a fan of looking at option results as return on premium for the same reason that Universa’s performance reporting is nails on a chalkboard.)

**The dividend trap**

Most historical stock price series are dividend-adjusted, which means past prices get scaled down so a total-return chart looks right.

[Not so fun fact: Google Finance return charts don’t do this and therefore misrepresent returns for dividend-paying stocks and ETFs.]

Option strikes are not adjusted for regular dividends, so you don’t want to use adjusted-price series to determine whether a strike was in or out of the money.

We settle every spread on the official unadjusted close and cross-check it against the stock price stored with the option chain itself.

**Splits**

Splits and reverse splits do adjust strikes. They are relatively infrequent, so we drop any name-month with a split or reverse split between entry and expiration. That removed 47 name-months (188 spreads), about 0.4% of the sample.

## What did we learn?

#### the market's odds were close

[![](images/f1d2167e817b646a.png)](https://substackcdn.com/image/fetch/$s_!nI51!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F240019d6-8651-4242-b5d7-37d08c1d1eb2_2256x950.png)

Across all four bets, priced and paid landed within 1 to 4 cents or percentage points of each other. There's a bit of bias towards rallies even net of using forwards, but the market is doing a (discouragingly?) decent job of pricing these spreads.

Actually, the Black-Scholes lognormal distribution assumption is doing a good job of pricing these spreads. To see this better, we need to answer a more glaring question first.

***Why is a 1 SD spread priced at 25% when we’d expect about 16%?***

A stock finishing more than 1 SD up is roughly a 1-in-6 event, about 16%. But the tool doesn’t bet on exactly that point. It buys the *tightest listed spread that pays in full at the target, so both strikes sit inside the 1 SD line*.

For the 1 SD call spreads, the short strike landed at a median of +0.89 SD and the long strike at +0.61 SD. The spread effectively pays around its midpoint, about 0.75 SD out, and finishing beyond that is closer to a 1-in-4 event.

**A plain no-skew Black-Scholes model prices these same spreads at 25.5% on average, and the market charged 25.3%.**

The mismatch between the probability at 1 SD from the tool’s pricing and what we expect from the model is an artifact of how coarse the listed strike grid is:

* Fine grids (strikes less than 0.15 SD apart, like SPY): priced at 17%, paid 22%.
* Medium grids (0.15–0.3 SD apart): priced at 21%, paid 25%.
* Wider grids (0.3–0.6 SD apart): priced at 28%, paid 31%.
* Coarse grids (more than 0.6 SD apart): priced at 43%, paid 47%.

SPY’s 1 SD call spreads were priced at ~15%, in line with the B-S model. The 25% average includes all the names where a one-strike gap is most of a standard deviation, for example, a $40 stock with $5 strikes.

#### Learning to see

I’m going to wax on a bit about LLMs for a moment. LLMs are amazing. This study wouldn’t have happened if it wasn’t trivial to have Claude + Moontower MCP whip it up. But a lot of the things I’m presenting are the result of me knowing what to ask it. Noticing that 25% doesn’t sound right for a 1 SD move made me push back on the LLM, and that interrogation surfaced the coarse grid problem.

The coarse grid and other “real world” problems are the norm, not an exception. Doing research effectively requires having expectations whose violation leads either to a novel insight or a flaw in your study design. I am a bit tedious in explaining these details rather than just presenting the findings (I think the shorter tl;dr would travel faster among readers) because I think this approach serves readers who care more deeply, which is better for me in the long run.

I have 2 more puzzles to investigate before we move on to the next lesson.

*Why is the range of what these spreads are worth by expiration so wide around their realized fair value?*

First of all, you’d need to notice that those 95% ranges are wide.

Remember that we normalized every spread to be a bet that pays somewhere between $0 and $1. If we pretend it’s all or nothing: $1 with probability p, or zero with probability 1-p, we can use the binomial definition of standard deviation:

√(p × (1 − p))

p is ~25% for the normalized spreads in our sample

√(.25 × .75) = √.1875 = 43¢

With 10,000 independent bets, the uncertainty on the average is 43¢ / √10,000 ≈ 0.4¢

The 95% range (ie 2 sigma) should be about ±0.8¢

But our 95% ranges are closer to 10¢ wide. And by that same √n math, the call spreads’ ~4¢ edge sits about 10 standard errors from zero. Are the call spreads therefore cheap in a statistically significant way?

What’s the problem?

The 10,000 spreads are NOT 10,000 independent bets. When the market rips, the call spreads pay together and when it dumps, the put spreads pay together. A far more conservative sample size would be to assume all the stocks are perfectly correlated so that your sample size collapses to 56, the number of months in the study.

If we average each month’s spreads into one number such that the bets look more binary as a cohort with call spreads paying in up months and expiring to zero in down months we see a lot of volatility in the average payoff with a standard deviation of about 17¢. With only 56 months, our overall average is uncertain by about 17¢ / √56 ≈ 2.3¢. A 95% range is 2 standard deviations in each direction or about 4.6¢ below the average and 4.6¢ above it, for a range exceeding 9¢ and much closer to our observed spread volatility over the entire sample.

Flip a fair coin 56 times and anywhere from 21 to 35 heads is normal (2 standard dev range), 37% to 63%. A coin weighted 55/45, similar to the advantage we witness on the call spreads, does not qualify as a statistical signal, so 56 months is not enough data when the performance of the spreads is correlated.

**The value of inversion**

Whenever you notice the standard deviation of a sample being much larger than what you’d expect using √n scaling, you should suspect a positive correlation in the data. Your samples are not independent.

*What to make of the upward bias suggesting that call spreads are “underpriced”?*

Option prices hang off a forward, derived from the risk-free rate (less dividends) because that is the risk-neutral no-arbitrage price. If the forward was higher than that price, you’d buy the stock with borrowed money and sell the forward (this is known as a “conversion”). If the forward price was too low relative to the risk-neutral price, you’d do a “reversal”, where you buy the forward, short the stock, collect interest on the short proceeds then deliver the stock at expiry pocketing the difference between the interest you collected on the short proceeds and the premium you paid for the forward (a premium that was smaller than it should have been).

Empirically, stocks don’t drift at the risk-free rate but have earned an equity risk premium in excess of T-bill returns. A price built on the risk-neutral forward would structurally price call spreads a touch cheap and put spreads a touch rich. The options market is like a baserunner caught in a rundown between second and third. The third baseman represents giving up an arbitrage and the second baseman is giving away a call spread that backtests too low.

As for the market’s tailwind, stocks finished an average of 0.6% a month above where the forward said they would, call it 7% a year over T-bills. As a sanity check, that’s in line with the generous ERP we’ve come to expect in recent years.

Let’s slide every forward up by an extra 0.6% over the life of a 30-day option, and reprice. A higher forward makes put spreads at the same strikes cheaper, and the call spreads pricier. But the spreads’ value at expiry doesn’t change, as it still depends on where the stock price lands.

→ Put spreads: the gap disappears.

* The 1 SD put spread was priced at 25.1¢ and paid 23.5¢, a 1.6¢ loss. Repriced at 22.9¢, the same 23.5¢ payout is a 0.6¢ win!
* The ½ SD put goes from −2.2¢ to +0.4¢.

→ Call spreads: about half the gap goes away.

* The 1 SD call goes from +4.1¢ to +1.9¢.
* The ½ SD call goes from +3.5¢ to +0.9¢.

To make the call gap disappear entirely, you need about 12% a year of extra drift, and at that point the put spreads are very cheap.

This should make you question to what extent any option strategy you get pitched is actually conflating some option risk premium with an equity risk premium. For Halloween I’m gonna be the ERP dressed up as option alpha.

It never hurts to brush up on this topic, as it explains how the quest for riskless arbitrage profits creates opportunity for investors looking to earn a risk premium.

👽*[Real World vs Risk-Neutral Worlds](https://notion.moontowermeta.com/real-world-vs-risk-neutral-worlds)*

#### what’s paying for those market makers’ fancy apartments

[![](images/8afcce9109b5b68c.png)](https://substackcdn.com/image/fetch/$s_!S0Vf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F68d141a4-f3ca-4d39-8469-b00a4d97df70_2256x950.png)

This is an extreme thing to present, but if we price the same bets at the ask, then the expectancy of almost all the trades is terrible. Just be aware that the tolls can eat a large portion of any perceived advantage even if they are “just a penny”. Plus exchange and clearing fees on two legs can easily eat a full cent and that assumes your broker is free.

## a sense of proportion compared to regular investing

Say you found a 1 SD call spread, priced at 25¢, paying back 29¢ on average. It pays $1 or nothing, so we can size it with Kelly.

You risk 25.3¢ to win 74.7¢. Odds b = 74.7 / 25.3 = 2.95 to 1

Edge = pb − q = .294 × 2.95 − .706 = .867 − .706 = 16%

Kelly f\* = edge / odds = .16 / 2.95 = 5.5% of your bankroll

**Another way to represent Kelly**

f\* = p − q/b = .294 − .706/2.95 = .294 − .239 = .055

So you earn 16% a month, but only on 5.5% of your money. On the whole bankroll:

5.5% × 16% = 0.9% a month expected

To compound that, we recognize that a winning month multiplies your bankroll by 1.162 (5.5% staked at 2.95-to-1). A losing month multiplies it by .945 (you lose the 5.5% stake). You win 29.4% of the time, so your typical monthly multiplier:

1.162^.294 × .945^.706 = 1.0043

That’s 0.43% a month, or 1.0043¹² ≈ 5.3% a year. You’re earning a 16% edge, but only on 5.5% of your money, and you lose that stake 7 months out of 10.

**How does this look versus investing in SPY?**

Let’s call SPY’s risk premium 7% a year over T-bills with 16% vol.

Vol drag equals half the variance:

→ ½ × 16% × 16% = ½ × .0256 = .0128

We deduct that from SPY’s arithmetic return to estimate the compounded (ie geometric) return:

.07 − .0128 = **5.7% a year**

The spread’s best case, at full Kelly, is 5.3%.

And this comparison isn’t even fair to SPY, because full Kelly on the spread is a bumpier ride. So let’s line them up at the same risk.

SPY swings your bankroll about 16% ÷ √12 = **4.6% a month**

For the spread we compute the variance first as the sum of squared deviations.

Remember, each $1 staked on the spread either wins $2.95 or loses $1. On average it makes .294 × 2.95 − .706 × 1 = **+.161** (the 16% edge).

To get the volatility, take how far each outcome sits from that average, square it, weight it by how often it happens, add them up, and take the square root:

→ win: 2.95 − .161 = 2.789, squared = 7.78, times .294 = 2.29

→ lose: −1 − .161 = −1.161, squared = 1.35, times .706 = .95

→ variance = 2.29 + .95 = 3.24, so standard deviation = √3.24 = 1.80 = **180% a month**

To match SPY’s 4.6% a month, set:

f × 180% = 4.6%, so **f = 2.6% of your bankroll** or about half-Kelly

[Notice that full Kelly on the spread would then be similar to running 2x leverage on SPY]

**building a gambling sense of proportion**

If you full-Kelly bet a 4 percentage point advantage on a 25 percentage point binary or prediction market contract, it’s about the same risk as double levered SPY

**How the spread profits compound at half Kelly on the 4 percentage point advantage**

* winning month multiplies the bankroll by 1 + (2.6% × 2.95) = **1.076**
* losing month by 1 − 2.6% = **.974**

Growth = 1.076^.294 × .974^.706 = 1.0031 a month, or 1.0031¹² ≈ **3.8% a year**

Same risk, and SPY compounds at 5.7% while the spread compounds at 3.8%. Measured as edge per unit of risk, the spread’s Sharpe ratio is about 0.31 a year (16% ÷ 1.80 = .089 a month, times √12) against SPY’s 0.44 (7% ÷ 16%).

A 16% edge every month sounds like a lot more than 7% a year but growth is penalized by the square of volatility.

## Wrapping up

* Despite being set by risk-neutral, no-arbitrage pricing, option prices aren’t far off from empirical payoffs.
* Edge in an options backtest might be an artifact of direction. Be aware of hidden directional bias in results.
* Impressive sample sizes shrink quickly when trials are correlated.
* The bid/ask can easily be bigger than the mispricing. To use sports bettor terms, you need to beat not only the spread (valuation) but the vig.
* Volatile bets are heavily penalized by compounding arithmetic.

Stay groovy

☮️
