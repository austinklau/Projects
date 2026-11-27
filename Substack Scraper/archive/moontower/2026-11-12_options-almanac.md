---
title: "Options Almanac"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-11-12T13:32:34.446Z"
url: "https://moontower.substack.com/p/options-almanac"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2397
---

# Options Almanac

Friends,

It’s been nearly 5 years since I started offering [paid calls](https://notion.moontowermeta.com/book-a-meeting). When I first put the shingle up I expected a lot of trading-related questions. After years of doing these (I get about 1 per week), I’ve been surprised that only about a quarter of them are about investing or trading.

Most people call about career advice or just for an impartial opinion about a life decision. I did not expect that, but it’s been a privilege to be asked and I also enjoy a wider perspective on life from being invited to listen to these private quandaries, which I hope reflects back constructively when I write. It’s aspirational, but it would be an accomplishment for my words to be so helpful that they would save someone a phone call by generalizing and addressing common problems.

Of the investing questions, a recurring reason for phone calls this year has been investors, usually institutions or advisors, seeking guidance on how to think about collars to protect low basis positions.

Many of the Workflow tools we built this year were responses to such questions. How do I know if the price of a collar, which determines its reward:risk, is a “good deal”?

You can read about those tools here:

* *[Workflows](https://moontower.ai/blog/workflows)*
* *[Introducing Verticals Workflow](https://moontower.ai/blog/introducing-verticals-workflow)*

These are far more powerful now that we have thousands of tickers.

That’s not the only fun we can have with lots of tickers!

With all these tickers (and more on the way, we expect to have 3,500 stocks and ETFs by Thanksgiving), I decided to run a mass study that would create a frame of reference for the price of vertical spreads and collars. The study has an “option almanac” flavor, just like a Farmer’s Almanac would give you a sense of proportion for rainfall amounts in various locations. The options almanac provides “off-the-top-of-your-head” knowledge for “Is this 1-year collar cheap?” or “Are put spreads expensive generally now?”

These are not backtests, outcomes, or trade ideas. Just what two structures cost and pay across about 1,600 names since 2022, and where today sits in that history. The data is sliced and diced across asset classes as well as index/ETF vs single stocks.

It’s a collection of charts, and like a Farmer’s or sports almanac, you should walk away from this with straight-up knowledge and a sense of proportion (which, by the way, will enable you to situate the odds on bets in the financial world with propositions elsewhere. This is a worthy exercise in general numeracy). This should be an even richer experience than a generic almanac as I’ve woven explanatory and educational commentary between visuals.

## Collars

We will focus on **1-year collars.**

**Structure:** own the asset, buy a put, sell a call. Where are the floor and cap, and what’s the reward:risk? This mimics the same calculation we sort on in the moontower.ai Collars Workflow where it’s assumed you buy the 25-delta put and sell the 25-delta call.

**Why every collar here is 25 delta:** A natural way to describe a collar is in percent, ie “a 10% floor”, but that’s the wrong way to compare collars **across** assets.

A 10% floor on TLT, about 14 vol, is 0.75 standard deviations down but a 10% floor on an 80-vol stock is 0.13 standard deviations down. Percent moneyness means something very different depending on how volatile the asset is. Delta is strongly correlated to standard deviation and therefore a sensible way to compare across assets. For reference, the .25d option is about .6 to .8 standard deviations away from the forward price.

### Anatomy of a collar

[![](images/e360fd6af4d9f50f.png)](https://substackcdn.com/image/fetch/$s_!xI64!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F734b2fba-ca6e-4212-8040-1378da03eb8e_2256x1340.png)

SPY on Nov 6: the floor is 8.9% down, the cap is 14.9% up, and you pay 1.7% of the price for the collar.

* Worst case: the 8.9% drop plus the 1.7% you paid = −10.6%.
* Best case: the 14.9% rise minus the 1.7% you paid = +13.2%.
* Reward:risk is 13.2 ÷ 10.6 = 1.25 to 1.

### Reward:risk across the market

[![](images/f29483364bffaf7b.png)](https://substackcdn.com/image/fetch/$s_!BH59!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F821f2c35-0c5d-4cc9-83d1-53eaa07201a5_2256x1782.png)

18,841 1-year collars on 1,388 names, every month-end since January 2022 (~5 years).

**Median Reward:Risk**

Broad asset

* Benchmark ETFs (eg SPY, QQQ, IWM, etc) 1.4 to 1
* Bonds 1.4 to 1
* Commodities 2.5 to 1
* Metals and crypto ETFs about 3.2 to 1

Stocks

* Single stocks under 30 vol 1.5 to 1
* Single stocks 30–45 vol 2.1 to 1
* Single stocks 45–70 vol 2.8 to 1
* Single stocks above 70 vol 4.7 to 1

Today (black dot) sits above the median in every stock bucket and in benchmark and sector ETFs.

### Where the floor and the cap are

[![](images/bc5b4e3dd64a0bd7.png)](https://substackcdn.com/image/fetch/$s_!PwAn!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fadc8ddf5-a2be-4e2e-b64d-b2046b09023e_2256x1564.png)

For the same delta, you see different ranges.

* The floor is 8% to 17% down in every bucket.
* The cap runs from +10% on bonds and +17% on benchmarks to +139% on 70+ vol stocks.

### How the reward:risk of collars varies with option features

[![](images/75740e28934d1fc2.png)](https://substackcdn.com/image/fetch/$s_!Deej!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3b084e54-463f-4e58-84ba-d9f48659b564_2256x1766.png)

You’ll recall from *[Lessons From The .50 Delta Option](https://moontowermeta.com/lessons-from-the-50-delta-option/)* that because returns compound (ie a stock can rise 150% but only fall 100%), the 25-delta call sits further away than the 25-delta put, and more so as vol rises.

A vanilla BSM model with no skew makes 1-year collars:

* 1.3 to 1 at 16 vol
* 2.3 at 46 vol
* 5.2 at 90 vol.

By “pushing out” the .25 delta call strike, implied vol creates a lot of profit surface beneath the strike you sell.

#### The rest is carry and skew

* **GLD: 2.8 vs BSM of 1.5.** The carry in gold creates a measurement artifact. Gold pays no yield, so its forward sits about a year of interest above the price. The strikes are set around that forward, **so measured from today’s price** the cap looks longer and the floor shorter. Measured from the forward, it’s about 1.6, very similar to BSM. In the app, we chose to measure from spot because investors typically think that way. If investors thought in terms of forwards, they’d implicitly be using a discount rate set at the risk-free rate. You could debate this ad nauseam, so we measured from spot since it’s more natural for most investors.
* **TLT: 1.2 vs 1.25.** The coupon roughly offsets the rate, so it approximates BSM.
* **SPY: 1.25 vs 1.34.** The 25-delta put trades at 23 vol and the call at 15, and the extra put premium more than offsets the carry.

**Another example of how the measure uses today’s price, not the forward**

Reward:risk here is measured from today’s price, the same way the Collars Workflow shows it. It counts the price move only. Two things are left out: the dividends you collect, and the interest you give up by having your money in the asset instead of in cash.

Options don’t leave them out because they’re priced off the forward using a year of interest less dividends. This means carry moves the strikes.

For example, say HYG is $100, yielding about 6%, with cash paying 4%.

* The forward is about $98: $100, plus $4 of interest, minus $6 of coupons.
* The 25-delta strikes are set around that $98 forward. Say the put is at $89 and the call at $109. Ignore the small net premium.
* Measured from today’s price, you can lose $11 and make $9. That’s 9 ÷ 11 = 0.8 to 1.
* Add the $6 of coupons you collect. You can lose $11 − $6 = $5 and make $9 + $6 = $15. That’s 3 to 1.
* Subtract the $4 you could have earned in cash. You can lose $5 + $4 = $9 and make $15 − $4 = $11. That’s 1.2 to 1, which is what you get if you measure from the forward.

If you expect an asset to return 6% and cash pays 4%, the real reward for owning it is 2%.

Gold, as explained earlier, has no yield, so its forward sits above today’s price. The spot measure flatters the collar (2.8 to 1) while it’s only a reward:risk of 1.6 from the forward.

The choice to use spot makes high-yield assets look worse than they are and no-yield assets look better.

### Collars since 2022

[![](images/53da968d913cf465.png)](https://substackcdn.com/image/fetch/$s_!W6oF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F331dd878-5046-45c6-9c45-a2f5a7df6b2e_2256x1524.png)

The red dashed line is the BSM reward:risk.

* SPY has ranged from 0.67 to 1.89. Today’s 1.25 is right at its median of 1.27.
* TLT ranged from 0.90 to 2.07.
* GLD peaked at 6.7 to 1 in May 2024, mostly from carry: rates were above 5% while gold’s vol was only about 14. Rich call skew added much of the rest. It is ~2.8 today.

## Verticals

We will focus on 30-day, 1 standard deviation (1 SD) verticals.

**Structure**: a narrow spread that pays in full on a 1 SD move. What does it pay?

In a vanilla BSM world with no skew, finishing beyond 1 SD is a ~15.9% event. A spread that pays $1 on that move should cost about 16 cents and pay 84.1 ÷ 15.9 = 5.3 to 1.

### What a 1 SD vertical pays

[![](images/e2175c41469b0d0c.png)](https://substackcdn.com/image/fetch/$s_!8xMQ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcc0099ee-ab67-49d1-9d91-8ef629e66ee3_2256x1604.png)

* SPY pays ~6.2 to 1 on both sides. The market prices a one-month 1 SD index move at ~14%, not 16%.
* Single stocks pay ~4.3 to 4.8 to 1. Part of that is strike spacing. With $5 strikes, the spread sits at or just inside the 1 SD line, so it pays off more often and costs more.

### Priced against BSM

[![](images/826e20291717c148.png)](https://substackcdn.com/image/fetch/$s_!3tvB!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fab32c250-1dbc-4fed-a8c9-f6921cec47e4_2256x1826.png)

54,855 30-day spreads on 1,610 names since February 2022. To strip out strike spacing, we compare each spread to the same two strikes priced with vanilla BSM (no skew).

**Cost as % of BSM Price**

Benchmark ETFs

* Put spreads about 86%
* Call spreads about 99%

Single stocks

* Put spreads 90% to 95%
* Call spreads 98% to 101%

Index puts are expensive because of skew, but the lower-strike put you sell is even more expensive, so the put spread is cheaper than BSM predicts.

### SPY, month by month

[![](images/9aa9132689bb2768.png)](https://substackcdn.com/image/fetch/$s_!OFRW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F01e6a0dc-5a81-4e79-a21c-1967cb571180_2256x1498.png)

* SPY’s 1 SD spreads have usually paid more than the BSM 5.3 to 1: in 40 of 58 months on the call side and 46 of 58 on the put side.
* The put side is steady, ranging from 4.8 to 6.9. The call side ranges from 3.1 to 8.8 but is jumpy because these spreads only cost 10 to 20 cents so a penny is a notable difference when turned into a payoff ratio.
* Today’s put spread pays 6.3 to 1, near the top of its range.

## Today in context

For each structure, we ask whether it pays more or less per dollar at risk than usual for that name. We rank each name against its own history since 2022, then take the median name in each bucket.

[![](images/da6355cbd0e48a40.png)](https://substackcdn.com/image/fetch/$s_!07F9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb86f221c-4233-499b-8d33-39097c65d0b1_2256x1668.png)

* **Single stocks:** collars pay more than usual (89th percentile). Call spreads pay about the usual (49th). Put spreads pay less than usual (15th). Until you internalize what it means for put skew to be depressed, this won’t be obvious, but the attractive reward-to-risk on collars and the expensive put spreads are being driven by that same phenomenon. Just as elevated put skew makes put spreads cheap, depressed put skew makes them expensive. But it also makes the collars cheap. The pricing is consistent.
* **Benchmark ETFs:** about usual on all three.

1. Skew is flat, so puts are cheap next to calls while the put spread you buy doesn’t capture an especially fat skew premium on the leg you sell.
2. Vol is high, which lifts collar ratios on its own.

[![](images/17475a1371a5ec83.png)](https://substackcdn.com/image/fetch/$s_!xemK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff7c2721e-2f7f-4c25-b2d5-c55716fad8ed_2256x1544.png)

The median single stock’s collar pays 2.6 to 1, the highest of the period. Its skew is near the flattest of the period and its put spread pays the least.

[![](images/fba37aa1d82e9732.png)](https://substackcdn.com/image/fetch/$s_!ODh7!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7c89ee06-f468-42f5-8a66-3221933162cb_2256x3260.png)

* **SPY:** collar about usual. Its 1 SD put spread pays more than in 94% of past months.
* **NVDA and TSLA:** skew near the top of their own range, so their collars pay less than usual.
* **XLK, XLE, META and NFLX:** collars are attractive as their reward:risk is near the top of their own range.
* **AAPL:** its 1 SD put spread pays the least it has since 2022.

## What to take away

* Compare collars at the same delta, not the same percent.
* Big collar ratios are mostly driven by fat vols.
* A 1 SD spread on SPY pays ~6 to 1 against the BSM 5.3. **If you combine this observation with everything I’ve taught about vertical spreads and distributions, you will see how it all makes sense. The SPX has fatter tails and a higher peak (ie more small moves) than a Gaussian curve predicts. If the shoulder-sized moves are less likely, that** ***should*** **be reflected in better odds on vertical spreads that pay in the 1 SD range.**
* Today, stock collars pay more than usual because skew is flat and vol is high. Stock put spreads pay less because skew is flat.

Stay groovy

☮️

---

#### Appendix: Where the numbers come from

**Data:** Moontower end-of-day option chains. Collars at every month-end from Jan 2022 to Nov 6, 2026. Verticals at each monthly expiration from Feb 2022 to Nov 2026, priced about 30 days before expiration (the latest on Oct 22, 2026).

**Collars:** the Collars Workflow’s screener logic, priced at the mid, expirations 300 to 450 days out. Kept only if the stock trades at $5 or more, both legs are 20 to 30 delta, each leg’s bid/ask is under 50% of its mid, and the quoted deltas are consistent with the strikes and vols.

**Verticals:** the Verticals Workflow’s Moontower Fair Value. Kept only if both strikes are out of the money and no more than half a standard deviation apart, the forward is within 5% of the price, and buying at the ask costs no more than twice fair value.

**BSM baseline**: a vanilla lognormal model at each name’s own at-the-money vol, no skew. For verticals, it uses each name’s actual forward, so carry is included and the gap is skew. For collars, it assumes zero carry: the forward is set equal to today’s price, so the gap is carry plus skew. This is to match the convention of the reward:risk being measured from the spot price as discussed in the post.

**Buckets:** ETFs assigned by hand. Leveraged, inverse, covered-call, volatility, cash-like and closed-end funds are left out. Stocks grouped by their own implied vol.

**Today vs history:** each name needs 24 months of clean quotes. Collars are scaled to a 365-day expiry; spread payouts are for strikes exactly on the 1 SD line.
