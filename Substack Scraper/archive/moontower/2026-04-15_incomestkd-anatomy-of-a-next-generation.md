---
title: "IncomeSTKd: Anatomy of a Next-Generation Options-Income ETF"
subtitle: "A Third-Party Review of ISBG and ISSB"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-04-15T12:40:44.846Z"
url: "https://moontower.substack.com/p/incomestkd-anatomy-of-a-next-generation"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 6466
---

# IncomeSTKd: Anatomy of a Next-Generation Options-Income ETF

*A Third-Party Review of ISBG and ISSB*

Friends,

This week’s post is a change of pace.

**Preamble**

I’ve been a fan of Corey Hoffstein’s Return Stacked ETF idea because it’s the public version of what private funds already do: leverage plus diversification with the cost of leverage inherited in the most efficient way possible from the derivatives market.

ETFs are intrinsically interesting to me. They’re a transparent, tradable, optionable, handy piece of IRS technology. They’re also the first thing I ever traded when I started in the industry back when they were brand new (SPY on the floor of the AMEX. I’m old.)

Modern ETFs are increasingly colliding with my little corner.

Devin Anderson and Zed Francis of Convexitas are option traders who manage investments for private clients but were brought on to sub-advise what I consider to be the next-generation of option ETFs, combining the inherent advantages of the structure with discretion and risk-management.

Given my background in options trading and my practice of breaking things down as far as they can be, at least responsibly (a lot of misunderstanding of options comes from incentives to hawk them with the zeal of sugary cereal marketers), they’ve asked me to review their recent ETF launches. Communicating what I see as the features, drivers, and risks of the funds may better align investors seeking the goals of these funds.

The regulatory backdrop for the explosion of levered and option-based ETFs in the last 5 years. These ETFs emerge from the intersection of trends unlocked by evolved risk-based regulation on capital use and ramping option liquidity. This is a deeply interesting space, and I expect you’ll learn a lot from this dive, so let’s get started.

*This analysis was commissioned and compensated by Convexitas. The author retained full editorial control.*[1]

---

## 1. Options Are Eating the World

2020 cleaved our collective memories into two eras. Before and after COVID. If you are in a conversation and refer to “pre-COVID,” you summon a severed timeline in the listener’s mind. Like the end of a broken train track.

The rift sliced through the core of culture, politics, and economics. Practitioners in every field can point to abrupt changes in their industry. The industry I call home is no different: derivatives trading broadly, and options especially. Reddit’s r/WSB turned “iron condor” and “gamma squeeze” into household vocabulary. “The Wheel” became a YouTube genre and “Dealer gamma” would flash into CNBC chyrons. Options went from investing arcana to something your cousin asks about at Thanksgiving.

![](images/a3948df64beba04c.jpeg)

Figure 1. Google Trends search interest for “iron condor,” 2004 to present. The post-2020 step change is permanent. Source: Google Trends.

The data reflects this. Single-stock option volume has roughly doubled since 2019, and zero-day-to-expiry options now account for a meaningful share of total S&P 500 option activity. While Reddit got its “15 minutes”, a durable shift was underway for long-term investors as multiple forces converged in a hypergrowth moment for the asset management industry.

1. The relentless migration from mutual funds to ETFs, which are more tax-efficient and intraday tradable.
2. The growing use of options as the building blocks of fund design.[2]
3. A regulatory framework that conveniently kept pace with the innovation via SEC rules 18f-4 and 6c-11, which accelerated the process for launching derivatives-based ETFs, replacing the old case-by-case exemptive order process. More importantly, the rules measured leverage through a VaR-based risk framework rather than a crude notional limit, sizing the risk of derivatives positions based on their actual market behavior. This made room for funds that use options efficiently rather than penalizing them for gross notional that overstates the economic exposure.[3]

![](images/a3e193abdf8ef487.jpeg)

Figure 2. Total annual options contract volume, 1973–2025. Volume has more than tripled since 2015, with every year since 2020 setting a new record. On track for 15.2 billion contracts in 2025. Source: Cboe, OCC

[![](images/47f4e73e96eafd2b.jpeg)](https://substackcdn.com/image/fetch/$s_!R4PP!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1e10448c-3a00-495c-95c8-8c4f8520335a_580x246.jpeg)

Figure 3. Average daily options volume by product type, 2016–2025. Note the explosive growth in FLEX options (dark bar, left axis): 10-year annual growth of 32.5%, from 84K daily contracts in 2016 to 1.4M in 2025. Source: Cboe

The resulting product landscape is broader than most investors realize. JEPI, the behemoth, manages over $40 billion by selling equity-linked notes that mimic a covered call strategy on the S&P 500.[4] BOXX uses box spreads to replicate T-bill returns with more favorable tax treatment, and has gathered roughly $9 billion in barely two years.[5] On the long-options side, Cambria’s TAIL buys out-of-the-money puts on the S&P 500 as a dedicated tail-hedge allocation.[6] Buffered ETFs use FLEX options to create defined-outcome payoffs with capped upside and limited downside. The entire options-based ETF category held $112 billion across 151 funds at year-end 2025, with $39 billion in net inflows during the year alone.

A pattern emerges in this landscape: the products that sell options have attracted far more capital than the products that buy them. JEPI’s $40+ billion dwarfs TAIL’s $160 million. The reason is straightforward. Selling options produces income, which advisors can point to in client reports. Buying options produces protection, which shows up as a cost until the day you need it. The higher hit rates you’d expect from betting against unlikely events are an easy sell for the “income” story.

The case for selling options, the justification behind the story, has validity. The volatility risk premium is real and well-documented.[7] Options, on average, cost more than the volatility that materializes over their lifetimes. But the first generation of products designed to harvest this premium operationalized it bluntly: sell calls at a fixed strike on a fixed schedule, collect the premium, repeat. The approach embedded assumptions that do not necessarily hold if the approach becomes popular. Among them: that the VRP exists continuously, at roughly constant magnitude, and that the trade would continue to work as well at $112 billion in AUM as it did at $1 billion.

That last assumption deserves scrutiny. When options-income ETFs collectively hold over $100 billion, the trade approaches consensus. Consensus option-selling has a specific failure mode: execution shortfall that is hard to observe directly. When large, predictable flows enter the market at known times and known strikes, dealers adjust their pricing before the trade arrives. The option may transact at “mid,” but mid itself has already moved. The table has been set for the guest.[8]

Markets are not physics problems in which observed relationships are natural constants, like gravity or boiling points. They are biological ecosystems stimulating both predator and prey to adapt in an adversarial game. If 100% of investors decide to sell options because they were historically overpriced, then options will clear at prices that are cheap enough to attract buyers, which in turn alters the risk/reward proposition the market offers. Adaptation itself is the only reliable constant.

Competitive pressures guarantee that an organism that capitalizes on an advantage only to become large, predictable, and exposed becomes an easier target for emerging species whose variations blend the incumbent’s advantages with agility.

The cycles of innovation in business and markets are but an instance of the timeless metaphor of biology. Investing products inherit their need for flexibility from the very nature of their goal to outperform the naive version of their implementation. Transparency and scale mean being predictable. In many contexts, those are positive attributes, but in investing, where bids and offers can ruin even the best ideas executed naively, they tip over into liabilities. A flexible fund mandate and manager is the appropriate response to this undeniable reality.

---

## 2. The Next Generation of Option-Based Funds

I’ve followed my friends Corey Hoffstein and the management of Resolve’s work with the Return Stacked® suite since its inception. With the additional flexibility afforded by SEC’s comprehensive 18f-4 rule overhaul, they are constructing efficient portfolios of standard exposures with leverage using the same techniques institutional managers have long employed in private or proprietary funds. The entire Return Stacked® brand is a home for funds that share the same vision.

Quantify Funds is an advisor founded by ETF veteran David Dziekanski. Their STKd funds are a natural fit on the Return Stacked® platform. Quantify started with BTGD, a futures-based ETF delivering 200% Bitcoin-plus-Gold exposure. The fund offers a turnkey solution to individual investors struggling to maintain a levered portfolio of bitcoin and gold in the face of tax inefficiency, operational burden, and a punitive cost of leverage.

The BTGD solution rests on institutional advantages in funding, legal wrapper, and margin relief. To even consider an option-based approach, they would need not only this pre-existing layer of financial innovation, but an expertise in volatility pricing and trading as a compelling alternative to a crowded slate of predictably formulaic “strike selling” funds.

The necessity for deep option experience kindled a partnership with registered managers Zed Francis and Devin Anderson whose firm Convexitas has been running volatility-based strategies privately for years. With Convexitas as a subadvisor, Quantify brings institutional derivatives knowledge into a public fund wrapper.

We will examine their first funds ISBG and ISSB.[9]

## Overview

![](images/cd530d5071485cb5.png)

A succinct description of the funds is “two assets with an income overlay”. The first two launches both include Bitcoin because the cryptocurrency’s elevated implied volatility provides an unusually rich VRP surface, but the architecture accommodates any sufficiently liquid pair.[10]

---

## 3. Strategy Mechanics

The fund holds two simultaneous positions per dollar invested. The first is a long exposure, 100% notional in each of two underlying assets, achieved through deep in-the-money FLEX call options with tenors of 3 to 18 months.[11] The second is a short options overlay: calls up to 100% notional and puts up to 50% notional, in tenors of 1 to 180 days.

The long FLEX calls serve as the leverage mechanism. Because a deep ITM call behaves nearly identically to owning the underlying (delta approaches 1.0), the fund gains full asset exposure without holding the asset directly but via option premium. The financing cost is embedded in the option’s extrinsic value, effectively borrowing at the market-maker’s rate.[12]

The short overlay is the “income” engine. **Unlike first-generation covered call funds that sell a fixed strike at a fixed tenor on a fixed schedule, the overlay here is managed actively across three dimensions of the vol surface: the implied-to-realized relationship, skew, and term structure.** Strikes, tenors, and notional sizing are all discretionary variables adjusted up to 500 times per year. This active discretion is simultaneously the product’s core appeal and its principal risk: it introduces the possibility of outperformance or underperformance versus a hypothetical benchmark that would borrow to own 2x units of gold + BTC rebalanced daily.

The strategy employs standard listed options on the short side and FLEX options on the long side. FLEX options retain the credit quality of listed options as they are cleared by the OCC but permit key customizations across strikes and expiration dates. Most critically, FLEX options are eligible for so-called “heartbeat” transactions within the ETF wrapper, allowing the fund to legally avoid realizing gains as rolls are treated “in-kind”.[13]

---

## 4. Where the Return Comes From

The total return decomposes into seven components, each with distinct drivers:

**Asset Returns − Financing Cost + VRP Harvesting + Rebalancing Bonus + Tax Optionality − Transaction Costs − Management Fees**

#### 4a. Asset Returns

The dominant return driver is the performance of the two underlying assets on 200% notional. For ISBG, Gold and Bitcoin. For ISSB, US Stocks and Bitcoin.

#### 4b. Financing Cost

Instead of borrowing cash to fund the assets, exposure is acquired through the purchase of call options. The cost of 2x exposure is embedded in the extrinsic value of the in-the-money (ITM) FLEX calls. This cost is in-line with Treasury yields of corresponding maturity, with the chance to be materially lower when the underlying shares are hard-to-borrow (HTB). In general, the embedded financing cost rises and falls with US interest rates.

By comparison, daily-reset leveraged ETFs (TQQQ, BITX) also pay funding costs for leverage via the swaps which back their returns. The cost of borrowing in the swaps is part of the issuing bank’s margin which is not visible to the end users of their ETFs. I’d expect it’s a competitive business to act as the swap supplier, so I don’t expect the cost to be egregious, but it is opaque while the embedded cost from options can be inferred from the option surface.[14]

In general, futures offer competitive funding but are less tax-efficient in a fund wrapper.[15] The deep ITM FLEX call is arguably the most efficient leverage instrument available in a registered fund structure.

#### 4c. Variance Risk Premium (VRP) Harvesting

The core income engine. The fund sells short-dated options across the vol surfaces of both underlying assets, collecting premium that, in expectation, exceed the cost of the volatility that materializes. Expectation is not a guarantee, and its magnitude varies significantly over time.

The charts below via moontower.ai illustrate this variation using one year of data for GLD and IBIT.[16]

[![](images/2460f913db7b6845.jpeg)](https://substackcdn.com/image/fetch/$s_!O7j1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F326c5e45-cb11-468d-9b41-606af3bac0fb_580x375.jpeg)

Figure 4. IBIT: Realized volatility percentile (x-axis) plotted against the volatility risk premium (y-axis). The fattest premiums cluster in the lower-left, not the upper-right.

[![](images/c715a5647d6e8268.jpeg)](https://substackcdn.com/image/fetch/$s_!4TCm!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7b663298-42cb-4ad5-a8f6-8d228c095d45_580x374.jpeg)

Figure 5. GLD: Same construction. Gold’s vol surface is more compressed, offering thinner but more consistent premium.

The counterintuitive finding: the fattest VRP does not coincide with the highest realized volatility. In fact, when volatility is high, the VRP is often negative with the premium actually inverted! The possibility that it is best to sell volatility when it is low and therefore the risk/reward negatively skewed is evidence that the option market has an emergent intelligence about how to price mean reversion. It is a canvas for judgment.

The time series below lags the implied measure so that the 1-month realized volatility is compared to what was implied a month earlier. Implied volatility is typically, although not always, overpriced.

![](images/d859478768d16d2d.jpeg)

Figure 6. IBIT: 30-day implied vol (lagged 30 days) versus 30-day realized vol. Gaps where RV exceeds IV are periods of negative VRP.

![](images/e70aad199fb86d54.jpeg)

Figure 7. GLD: Same construction. More stable, fewer extended periods of negative VRP.

#### 4d. Rebalancing Bonus

When a portfolio holds two volatile, uncorrelated assets and rebalances systematically to target weights, a mathematical return component emerges that a buy-and-hold portfolio does not capture.[17]

The intuition connects to Parrondo’s paradox.[18] Volatility drags down each individual asset’s median outcome (the geometric return lags the arithmetic return by approximately half the variance or σ²/2). Systematic rebalancing between uncorrelated assets partially recovers this drag. For a sense of proportion, if the average volatility of the two assets is 30%, the individual vol drag is approximately 0.30²/2 = 4.5%. This provides a rough upper bound of the “rebalancing bonus” during a favorable low correlation environment. It’s a subtle structural long-volatility position embedded within a strategy that is otherwise short gamma through the income overlay.

#### 4e. Tax Optionality

FLEX options’ eligibility for “heartbeat” transactions creates an opportunity for tax alpha that is absent from futures or listed options.[13] The managers can use a heartbeat transaction with an “authorized participant” (AP) to roll a winning position without incurring a realized gain, yet elect to liquidate losing positions to realize a loss. These losses create a tax credit to offset gains that accumulate on profitable expired positions.

Tax loss harvesting at large is a widely studied strategy. Vanguard’s 2024 research places the annual value of traditional tax-loss harvesting at 0.47% to 1.27% depending on investor profile.[19] The lower bound, roughly 50 basis points, is a conservative baseline for this fund. The heartbeat mechanism available within the ETF wrapper may push the effective tax alpha higher than what traditional TLH achieves, because it permits gain deferral that individual investors cannot replicate.

Like the rebalancing bonus, tax optionality is structurally long volatility: more vol produces more dispersion in lot-level P&L, allowing more harvesting opportunities.

#### 4f. Transaction Costs and Fees

Five hundred annual rebalances is not free. Each involves paying at least half the bid-ask spread both FLEX and listed options. Like any fund that has turnover, handicapping slippage and trading costs incurred below the expense ratio fee is an educated guess. We will do that later in the paper as a deduction from back-of-the-envelope estimates of trading profits.

On fees: the management fee should be evaluated per unit of exposure. Because the fund provides 200% gross exposure per dollar invested, the effective fee per unit of risk is half the stated expense ratio. The relevant comparison is the all-in cost of replication, not the basis points on the fact sheet.[20]

A 200% levered ETF looks favorable on this basis, especially when you consider that a covered call ETF, which sells a .25 delta call on average, is charging an expense ratio on approximately 75% exposure effectively inflating the effective fee to 1.33x (i.e. 1/.75) per unit of risk.

---

## 5. Volatility Trading as a Craft

Most investors spend their analytical energy discerning whether an underlying security is correctly priced and treat the options as fairly priced. The volatility or “vol” trader inverts this logic. The underlying is assumed to be fairly priced, especially if it’s liquid, and the trader’s labor is devoted to the question of whether the *options* are fairly priced.

All inputs to an option’s theoretical value are directly observable except for the future realized volatility. Just as directional investors have quantitative and qualitative tools for discerning what is relatively cheap or rich, vol traders compare options along, across and between volatility surfaces looking for relative buys and sells.

Vol traders study flows, measure realized asset movements, and monitor anomalous option pricing for skew and term structure which reflect relative supply and demand for bullish or bearish exposures (skew) across time (calendar spreads).[21] Vol traders are the “active managers” of the options world, providing liquidity to option users with a directional or hedging motivation but ultimately less fixated on whether they are buying or selling the “right” level of volatility.

First-generation products sell a fixed strike at a fixed tenor and accept whatever VRP prevails at that time. They are passively trying to collect a risk premium in a formulaic way with minimal, if any, adjustment for market conditions or the volatility surface. Convexitas applies discretion, taking the posture of “risk managers, not strike sellers.”

#### 5a. Competitive Positioning

To be a serious contender as a value-added, modern investment fund on the Return Stacked platform, the bar on the basics alone is high. Tax alpha in an ETF wrapper, institutional funding costs, and efficient capital use to minimize fees per unit of risk. Check, check, check.

Quantify and Convexitas are looking to overshoot even this standard.

In traditional stock picking, investors have adopted the case for “passive.” Index and chill to collect the equity risk premium. It is fair to wonder if this thinking should be extended to options.

Having spent over 20 years as a proprietary vol trader, the opportunity to trade options with an edge is self-evident. This is not to say it’s easy, but surrendering to naive approaches feels even worse than just giving up. This stands in sharp relief to my generally positive view of passive approaches in liquid equity investing.

David Swensen’s framework for considering the surface area of skill applies here.[22] Active management tends to add value when there is sufficient dispersion in outcomes for skill to manifest.

[![](images/e4e9ab5b85a67104.jpeg)](https://substackcdn.com/image/fetch/$s_!rVBk!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4ce00fdc-aed9-4aec-bc7c-56489d13a4d1_580x362.jpeg)

Figure 8. Manager return dispersion by asset class (source: Cambridge Associates). Wider bars indicate more surface area for skill.

The institutional vol world has already answered this question implicitly. The Eurekahedge volatility indices split vol strategies into four distinct categories: Short Volatility, Long Volatility, Relative Value, and Tail Risk.[23] These indices were created because investors needed benchmarks that measure distinct volatility-based strategies, acknowledging that treating “selling options” as a monolithic trade was analytically meaningless. Short vol behaves like credit carry. Long vol behaves like insurance. Relative value behaves like market-neutral alpha. Lumping them together would be like benchmarking a long/short equity fund against the S&P 500.

This heterogeneity is the first argument for active management. The VRP is not a standing premium like a coupon. It moves around. The scatter charts in Section 4 (Figures 4–7) are the visual evidence: there are extended periods where selling options loses money relative to realized vol. A mechanical seller absorbs these periods. An active manager can reduce exposure, shift to different strikes or tenors, or move to a different point on the surface entirely.

The second argument is structural. Passive option selling is harder to execute well than passive stock indexing, and this is underappreciated. In equities, you can accumulate a position slowly without moving the market, and your exposure stays stable once you own it. Options break both properties. Large predictable flows at known strikes and tenors are easily spotted and front-run by dealers (the “table set for the guest” from Section 1). And unlike a stock position that sits still, an option’s exposure profile changes continuously as time passes and the underlying moves. Delta, gamma, vega, theta: all of them drift between one rebalancing event and the next. A position that was delta-neutral at entry can become a meaningful directional bet by the following morning. Managing an options book requires continuous attention in a way that holding an equity index does not. **The instrument itself is inherently active.**

Convexitas operates across at least three of the four Eurekahedge categories simultaneously: short vol (the income overlay), relative value (calendar spread structure, skew trades, term structure optimization), and implicitly long vol (the LEAPS and the rebalancing/tax components). Calling it an “income fund” for marketing purposes understates what is actually closer to a multi-strategy volatility book packaged in an ETF wrapper.

#### 5b. Risk Management

Convexitas manages risk through a layered framework across three lenses. The first is spot delta: each underlying is managed to a target of 100 (full synthetic exposure), with a close-of-day tolerance band of 80 to 120. The second is a T+1 realized P&L analysis, asking what the portfolio would earn or lose in a ±1 standard deviation move over the next trading day. The third is a shock risk assessment for ±3 standard deviation moves.

For the uninitiated in options, it’s worth pointing out that this T+1 realized P&L lens is implicitly gamma-aware in a way that spot delta alone is not: the shock scenarios naturally capture the nonlinearity of the short option positions. The per-asset gamma figures Convexitas tracks (approximately −35 delta per 1% move in SPY, −25 in GLD, −15 in IBIT) reflect the expected delta shift in a move of that magnitude given the current portfolio composition while the thresholds define tolerances which limit how far the fund’s exposure can differ from its average mandate of 200% in the event of inevitable market gaps.

---

## 6. Subtleties Worth Noting

A collection of non-obvious attributes for ISBG and ISSB:

**The rebalancing bonus as a short-gamma cushion.** The rebalancing bonus accrues most in environments of high volatility and low cross-asset correlation, precisely where the short gamma component is under the most stress. In choppy, range-bound markets, both the rebalancing bonus and VRP harvest operate at their best. In trending markets, the rebalancing bonus fades, but delta management becomes simpler. The worst environment is a sudden gap, where short gamma takes its full toll and the internal hedges provide no offset.

**Time spreads and term structure.** The fund’s structure is, at its core, a long calendar spread: long the back month (LEAPS), short the front (the overlay). Calendar spreads are a strategy for capturing VRP that uses longer-dated options to potentially hedge the downside of short gamma. The risk is that a steeply positive term structure can negate the VRP edge: if back-month IV is significantly higher than front-month IV, rolling the long position becomes expensive enough to erode profits from the short position.[24] The value of discretion is the ability to pick entry points on the curve rather than accepting whatever slope the calendar offers.

**FLEX market quality and scalability.** From my own experience as a liquidity provider to buffered ETFs that use FLEX options for exposure construction, the FLEX market is tight, competitively priced, and operationally efficient.[25] This is likely more true today as the CBOE reports record FLEX volumes as institutional demand for customized payoffs continues to grow.[21] FLEX options also carry a structural scalability advantage over swaps. Since a swap is a bilateral agreement, if the bank on the other side decides it doesn’t want more than X notional of exposure, you simply can’t get it. FLEX options, by contrast, are exchange-traded and centrally cleared through the OCC, so capacity scales with the market rather than with a single bank’s risk appetite.

---

## 7. What You Have to Believe

The case for any investment product reduces to a set of assumptions. For ISBG and ISSB, you need to believe:

**Return stacking works as capital efficiency.** The premise that $1 can responsibly hold $2 of exposure is the basis of futures-based overlay strategies, risk parity, and most institutional portfolio construction. Whether the specific overlay (short options on volatile assets) introduces risks that undermine the capital efficiency argument depends on the quality of the risk management discussed above.

**Fees should be evaluated per unit of exposure.** If you accept this framing, the expense ratio is effectively halved. An easy way to understand this is to realize that for any given exposure to these investments, you only need to allocate half that amount to these funds.

**Volatility trading is a skill surface, not merely a carry trade.**[26] Swensen’s framework suggests that active management adds value where return dispersion between managers is wide. If vol trading belongs on the high-dispersion end of the spectrum, the active fee is justified. If it is a commoditized carry trade with narrow dispersion, a passive approach that was not quite predictable nor market-moving would suffice.

**Investors should target after-tax returns.** There are 2 components to the tax alpha.

1. The optionality from “heartbeat” transactions is a boost to net returns regardless of asset performance.
2. Systematic rebalancing between two volatile, uncorrelated assets at the frequency this fund executes generates a mathematically grounded return component that a buy-and-hold investor does not receive.

Neither of these tax features can be replicated outside the ETF wrapper.

---

## 8. Grounding the Numbers

Convexitas targets 18–24% combined annual income from the short overlay. We can use napkin math to sanity check the range.

A useful starting point is the straddle approximation: a straddle is worth approximately 0.8 × σ × √T × S.[27]

Assume average asset volatility of 30%. This makes a one-year straddle worth approximately 24% of spot. But a one-year option has very little gamma or theta; its value is driven almost entirely by vega, not by the daily realized vol that VRP harvesting depends on. This is the tenor they tend to be *long*, not short.

The short options are typically 1 week to 1 month in tenor, where gamma and theta are concentrated.

* A one-month straddle is worth approximately 24% / √12 ≈ 7% of spot. If VRP averages 20% of that premium, the per-period edge is about 1.4%, compounding to roughly 17% annualized over 12 monthly cycles.
* A one-week straddle: 24% / √52 ≈ 3.5% of spot; at 20% VRP, the edge is about 0.7% per week, or approximately 36% annualized.

If VRP averages 10% rather than 20%, halve these figures. If the fund sizes at one option’s worth of notional rather than a full straddle, halve again. The plausible range is approximately 5–35% annual VRP income, depending on: average VRP magnitude, average vol of the short assets, and sizing discipline.

I estimate that the fund’s typical net gamma duration, after accounting for the long LEAPS, is probably equivalent to approximately one month. This would peg realistic VRP income closer to the high teens, consistent with the lower end of the 18–24% target.

#### Slippage

The napkin math above is gross of execution costs. As a rough estimate, assume uniform slippage of ½ volatility point per trade on a 30% vol asset. The VRP of 20% on a straddle that is 24% of spot equates to 4.8% points of gross edge. Half a point of slippage per trade cuts the edge down to 4.3% or 1.24% per month (ie 4.3%/√12).

That’s 15% per year of expected VRP returns after trading costs per year, assuming a 20% risk premium on average.

This is the price of the flexibility that makes the rest of the strategy possible. Five hundred rebalances per year means 500 bid-ask crosses, but it also means 500 opportunities to adjust positioning based on real-time surface conditions. The cost is real, the question is whether the discretion it buys is worth more than what it costs.

---

## Conclusion

Before evaluating whether the active management adds value, it is worth establishing the lower bar: does the fund’s structure alone justify consideration, even before the vol overlay?

A reasonable investor might ask: why not skip the fund and simply buy $1 of IBIT and $1 of GLD on margin for every $1 of capital? The null position isolates what the wrapper contributes. The answer is a list of specific disadvantages that accumulate. Margin interest at most brokerages runs 5–10%+, well above the rate embedded in the fund’s FLEX calls. There is no VRP income to offset the carry cost. There is no systematic rebalancing to target weights, so no rebalancing bonus accrues. There is no heartbeat mechanism for tax-efficient gain deferral, so every rebalancing event in a taxable account is a taxable event. The investor bears the operational burden of managing a margin account, including the risk of margin calls in drawdowns. And the entire structure is exposed to the broker’s discretion on maintenance requirements, introducing asymmetrical vulnerability to path (you only get tapped at the worst times).

The fund clears this bar easily. Cheaper leverage, the rebalancing bonus, tax optionality via heartbeat, and professional risk management. The fee per unit of risk is negligible compared to the scale of the savings. The structural advantages alone make the case. Everything above them is upside.

The analytical threads in this review then converge on a higher claim. The VRP scatter evidence shows that premium harvesting is conditional, not standing, which rewards active surface reading over mechanical selling. The Swenson framework, in conjunction with the dispersion of performance of vol index components exemplified by Eurekahedge categories, offers a criterion and case for believing that active management can add value in a domain as complex as volatility trading.

ISBG and ISSB assemble concepts with individually strong theoretical and empirical support into a single, actively managed product delivered in an ETF wrapper.

Where this is genuinely a step forward: the integration of multiple return drivers into one vehicle, the efficiency of FLEX-based leverage, active surface management, and the structural tax advantages of the wrapper. Where questions remain: the path-dependent risk of running short convexity at 2x exposure through a multi-day drawdown, the degree to which the risk framework has been tested in a genuine vol regime shift, and whether the 18–24% income target reflects median expectations or favorable-scenario projections.

For an investor looking for dual levered exposure, the decision gate hinges on 2 considerations.

1. Sound product architecture
2. The possibility of alpha on the vol trading side with a VRP lens

Whether the operators can consistently execute across vol regimes remains the open question. However, the prospect presents as a cherry on top of superior product design which should handily cover the fee.

*— Kris, Moontower*

---

# Notes

[1] See Disclosures below

[2] As of year-end 2025, options-income ETFs held $112 billion across 151 funds, with $39 billion in net inflows during 2025 alone. The broader options ETF category (including buffer, leveraged, and income) reached $203 billion across 314 funds. Sources: ETF.com 2026 Awards; BestETF.net.

[3] SEC Rule 18f-4 (adopted October 2020, compliance August 2022) provides a unified derivatives framework for registered funds. Rule 6c-11 (2019) standardized ETF launches without individual exemptive orders. Together they created the regulatory infrastructure for the current wave of options-based ETFs, with an effective 200% leverage cap for new products.

[4] JEPI AUM approximately $41-44 billion as of early 2026. Sources: TipRanks; MutualFunds.com.

[5] Alpha Architect 1-3 Month Box ETF (BOXX). AUM approximately $9 billion as of early 2026. Uses box spreads on SPY to synthetically replicate T-bill returns with favorable tax treatment. Source: Alpha Architect; Yahoo Finance.

[6] Cambria Tail Risk ETF (TAIL). AUM approximately $160 million. Buys OTM put options on the S&P 500 funded by a Treasury portfolio. Source: Cambria Funds; Yahoo Finance.

[7] Carr, P. and Wu, L. (2009), ‘Variance Risk Premiums,’ Review of Financial Studies 22(3): 1311-1341.

[8] When large, predictable option flows enter the market at known times and strikes, market makers adjust pricing in advance. The option may trade at ‘mid,’ but mid itself has been moved.

[9] ISBG and ISSB are part of the Return Stacked ETF family, sub-advised by Convexitas under the STKd brand license from Newfound Research and ReSolve Asset Management. Fund administration by Quantify Funds; distribution by Foreside Fund Services, LLC.

[10] Convexitas targets 18-24% combined annual income yield across both underlying assets. The gap vs. typical single-asset VRP (~6-9%) reflects: two vol surfaces harvested simultaneously, actively managed notional sizing, and opportunistic tenor/strike selection.

[11] FLEX (FLexible EXchange) options are exchange-listed on the CBOE with customizable strikes, expiries, and exercise styles. They clear through OCC, eliminating counterparty risk while offering bespoke terms typically associated with OTC instruments. FLEX volume reached a record 4.1 million contracts in early 2026 (source: CBOE).

[12] A deep ITM call implicitly embeds a forward price. The difference between intrinsic and market value reflects financing at the market-maker’s rate, typically lower than margin rates. In practice, the rate reflects the risk-free rate from the yield curve, though it can be materially lower when the underlying shares are hard to borrow. See also: moontowermeta.com/implying-the-cost-of-carry-in-options/

[13] Heartbeat transactions allow ETFs to distribute appreciated securities to authorized participants in-kind, resetting cost basis without realizing taxable gains. FLEX options are eligible for this treatment. Futures are not: they are Section 1256 contracts subject to mandatory annual mark-to-market and require a Cayman subsidiary (CFC) blocker to satisfy the RIC 90% qualifying income test. See Cohen & Co, ‘How Blocker Entities Can Help RICs Expand Their Portfolios,’ Feb 2024.

[14] See moontower.ai/tools-and-games/leveraged-etf-simulator for interactive demonstration of vol drag mechanics.

[15] Futures offer competitive funding rates but are subject to Section 1256 mark-to-market treatment, which forces annual gain recognition regardless of whether positions are closed. In a fund structure, futures also require a Cayman CFC subsidiary blocker to satisfy the RIC 90% qualifying income test, adding structural complexity. Neither of these constraints applies to FLEX equity/ETF options. See Cohen & Co (2024) and 26 U.S.C. § 1256.

[16] Charts from moontower.ai. IV is 30-day, 50-delta implied volatility. RV is 30-day realized volatility. In the time series charts, IV is lagged 30 days to align implied vol at time of hypothetical sale with the realized vol that followed.

[17] Stutzer, M. (2010), ‘Is the Parrondo Paradox a Paradox?’ Presentation, Dalhousie University. Available at: https://leeds-faculty.colorado.edu/stutzer/Presentations/HalifaxConferencePresentation2010.pdf

[18] Parrondo’s paradox: two individually losing strategies can produce a winning outcome when alternated. In portfolio rebalancing, systematic selling of winners and buying of losers captures a mathematical bonus from mean-reversion in volatile, uncorrelated assets.

[19] Vanguard (2024), ‘Tax-loss harvesting: Why a personalized approach is important.’ The study finds TLH alpha of 0.47-1.27% annually, with the primary driver being reinvestment of tax savings.

[20] For a discussion of how professional investors should think about fee evaluation, see moontowermeta.com/do-professional-investors-understand-fees/

[21] CBOE Macro Volatility Digest, March 23, 2026. GLD skew steepened to 1-year high; FLEX option volume reached record 4.1 million contracts. Available at: https://go.cboe.com/l/77532/2026-03-23/fq7cfr/77532/1774273194L5BsP2eP/Macro\_Volatility\_Digest\_Mar23.pdf

[22] Mauboussin, M.J. and Callahan, D. (2015), ‘Understanding Skill: A Paradox.’ Based on a presentation at the Portfolio Construction Forum. Available at: https://obj.portfolioconstructionforum.edu.au/articles\_perspectives/PortfolioConstruction-Forum\_Understanding-skill-a-paradox.pdf

[23] Eurekahedge Volatility Hedge Fund Indices. The four canonical benchmarks (Short Volatility, Long Volatility, Relative Value, Tail Risk) were created because investors needed benchmarks that measure distinct volatility-based strategies. Methodology at: eurekahedge.com/indices/hedge-fund-index-methodology

[24] See moontower.ai/tools-and-games/calendar-spread-simulator for interactive demonstration.

[25] Disclosure: the author has direct experience as a liquidity provider to buffered ETFs that use FLEX options for exposure construction.

[26] Chart based on Andy Rachleff, ‘You Can’t Get Access to the Best Alternative Assets,’ Wealthfront, Feb 5, 2015; data from Cambridge Associates.

[27] The straddle approximation (straddle ~= 0.8 x sigma x sqrt(T) x S) is standard vol trader shorthand. Derivation at moontower.ai/the-mad-straddle.

[28] Cboe (2025), ‘The State of the Options Industry: 2025.’ Volume and FLEX data from Cboe Data Shop and Cboe LiveVol. https://www.cboe.com/insights/posts/the-state-of-the-options-industry-2025/

---

# Disclosures

This testimonial/endorsement is provided by an independent organization not affiliated with Convexitas or Quantify Funds. Testimonials reflect the personal opinions and experiences of the individuals who provided them and may not be representative of all clients. The reviewer is not a client or investor of Convexitas or Quantify Funds.

Testimonials, endorsements, or third-party rankings nor recognitions by unaffiliated rating services, publications, or media should be construed by a client or prospective client as a guarantee that the client will experience a certain level of results.

Cash compensation in the form of a flat fee was provided in connection with obtaining or promoting this testimonials/endorsement. As a result of this compensation, there is a potential conflict of interest, as the organization providing the testimonials had a financial incentive to provide favorable feedback. While compensation was paid to Kris Abdelmessih for the review, no editorial control was exercised by Convexitas or Quantify Funds beyond clarification of factual matters about the funds and their strategies.

This content is provided for informational and educational purposes only and should not be considered investment advice or a recommendation to buy or sell any security. Investing involves risk, including the potential loss of principal. Investors should consider a fund’s investment objectives, risks, charges, and expenses carefully before investing.

Additional information regarding compensation, methodology, and applicable date ranges is available upon request.

---

**Investors should consider the investment objectives, risks, charges, and expenses carefully before investing. For a prospectus with this and other information about the Funds, please click [here](https://docs.quantifyfunds.com/J9uMnfi6Cnn?_gl=1*z5wt97*_gcl_aw*R0NMLjE3NzQ5ODM2OTkuQ2owS0NRanc0YTNPQmhDSEFSSXNBQ2hhcUpQTVRpRXJBejhFcm1PamVHTWFfVFltY2NnYnNlTlB5ZUNPTEV5eUtNNjZud2hPUlU0cHdTa2FBbFRiRUFMd193Y0I.*_gcl_au*OTU2MjI2ODgwLjE3NzI0ODAyNjI.) or call 844 599-9888. Read the prospectus or summary prospectus carefully before investing.**

Investing involves risk. Principal loss is possible.

Distributed by Foreside Fund Services, LLC.

Find full holdings details and to learn more about ISSB and ISBG at [https://quantifyfundsetfs.com](https://www.quantifyfundsetfs.com/)

**VaR:** Value At Risk is a statistical measure used to quantify the maximum potential loss in value of a portfolio over a defined period for a given confidence interval

**Vega:** measures an option’s sensitivity to changes in the implied volatility (IV)

**Theta:** measures the rate of which an option’s price decreases as its expiration date approaches

**Gamma:** measuring the rate of change in an option’s delta for a $1 move in the underlying asset
