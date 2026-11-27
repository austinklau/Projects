---
title: "additional thoughts on the risk-reward of option collars"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-08-18T13:28:05.399Z"
url: "https://moontower.substack.com/p/additional-thoughts-on-the-risk-reward"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 1243
---

# additional thoughts on the risk-reward of option collars

Friends,

I know this is an off-cycle post but I just want to add a couple of important insights as a brief follow-up to last week’s *[the risk-reward of option collars](https://moontower.substack.com/p/the-risk-reward-of-option-collars).*

As a reminder, that piece starts with a highly intuitive (ie what actual investors think about) measure of an option collar’s risk-reward and the aspects of the vol surface which push it up or down. The point is to marry the vol lens with the price lens people use to actually make an investing decision.

And for those of us who don’t want to think too hard when looking at pictures, I also include a section on chart craft.

Let’s roll…

## A sense of proportion around skew and vol sensitivities

Originally, showed the effect of turning various dials one unit at a time to isolate the price impact on risk-reward.

For the vol dial: **Doubling vol from 20 to 40 moved risk-reward from 1.41 to 2.00.**

For the skew dial: **Going from index skew to single-stock skew moved it about as far the other way.**

By putting those dials side by side, I risked making you think these moves were equally likely or similar in magnitude. But a natural question would be “What if doubling volatility is a four-standard-deviation event and the skew move is a two?”

**A sense of proportion**

You might recognize the general thinking here from the post *[a sense of proportion around skew](https://moontowermeta.com/a-sense-of-proportion-around-skew/)*. It’s a useful way to think for many reasons but especially when everyone shoves metrics in your face without quantifying if the range of a variable means anything material or actionable. It’s not helpful if the inter-quartile range of some metric is captured by the bid-ask spread either directly or in the phantom bid-ask (the slippage you might expect if you tried to trade the metric in size)

To make a fairer comparison, here’s the same analysis with everything measured against how much the vol and skew actually change.

**Method for estimating sensitivity**

* Four years of the twelve-month collar on SPY, QQQ, IWM, GLD and TLT
* Price each one at 20 vol with no carry, keeping only its own skew shape
* Shock it by its own history
* Re-price the collar
* Measure the change

**A worked example with SPY**

1. **Measure what the surface has done.** Over four years**,** SPY’s twelve-month ATM vol has a median of 16.2% and its normalized skew a median of +45%. One standard deviation of each: **2.0 vol points** and **4.9 skew points**.
2. **Standardize.** Price SPY as a 20-vol, $100 stock with no carry, keeping its own skew shape. A +45% skew puts the put at 1.2252× the ATM vol and the call at 0.7748× — so on a 20 vol, a **24.50 put against a 15.50 call**.
3. **Move one thing at a time.**

   [![](images/5614b6f157618d98.png)](https://substackcdn.com/image/fetch/$s_!tZ7I!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F063027df-682e-49d6-8c84-ddd3b52f7845_1042x706.png)

When vol rises, both wings widen *together*. The put strike drops from 88.04 to 87.15 and the call strike rises from 111.32 to 112.67. Deeper floor, further cap. The two effects largely offset, no real effect on risk-reward.

When skew steepens, the wings move in *opposite* directions. The put you’re buying gets more expensive and the call you’re selling gets cheaper, so both halves of the trade get worse at once.

### Observations

[![Two panels, five ETFs each. Left: change in risk-reward from a one standard deviation move in normalized skew and in ATM vol. Right: floating bars showing how far risk-reward travelled across each parameter's full four-year observed range.](images/1a7bffa8a6c45a5c.png "Two panels, five ETFs each. Left: change in risk-reward from a one standard deviation move in normalized skew and in ATM vol. Right: floating bars showing how far risk-reward travelled across each parameter's full four-year observed range.")](https://substackcdn.com/image/fetch/$s_!Yslj!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8af5bf12-9032-473c-a466-0c6b177f54b2_2190x840.png)

Left, how muh a normal move changes the risk-reward. Right, the full four-year range of each parameter, converted into risk-reward.

#### 1) A normal move in skew has a larger impact than changes in IV

One standard deviation of twelve-month ATM vol runs 1.5 to 2.9 points. This represents vol-of-vol. Meanwhile, a 1 standard deviation change in normalized skew is 4.0 to 6.6 points depending on the name. Trace the changes through an option model and you see that the variation in vol is worth **+0.02 to +0.08** of risk-reward while skew is worth **−0.05 to −0.10**.

* Skew is the bigger lever in all five names
* More vol helps a collar slightly, but more skew hurts it more.

#### 2) Predictably, at the extremes, the risk-reward of a collar can move substantially, but it doesn’t in SPY

The right panel takes each parameter’s full four-year range rather than a typical move. Vol’s whole observed range is worth about a fifth of a turn on the equity ETFs. For example, SPY spans −0.03 to +0.10 across a vol history that ran 13.3% to 25.5%.

This is 8/17/26 and despite 1-year SPY puts being relatively low and calls being relatively high, the juice never gets worth the squeeze. The r:r is still roughly what it always is over the past several years.

[![](images/caa9b06a7df0e241.png)](https://substackcdn.com/image/fetch/$s_!b9Jc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5cb9abd2-53df-4201-86b9-55560c62bbbb_1998x663.png)

moontower.ai

That said, overall, skew has a wider sweep of value to influence r:r.

Calling back to our time series, IWM skew spans −0.21 to +0.18. And TLT, whose normalized skew crossed from −.25 to +.28 over the four years, spans a risk-reward range of **−0.43 to +0.66**, more than a full turn from one parameter, on a collar whose base case is 1.34.

#### 3) How much does risk-reward move?

[![](images/7ea573284158fb10.png)](https://substackcdn.com/image/fetch/$s_!XQr7!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F14debc1a-15da-4404-92a1-282b83809133_1129x460.png)

We already hinted at this, but SPY spends half its life inside a band a quarter of a turn wide. Equity indices in general don’t exhibit a lot of variation with respect to the risk-reward of collars compared to bonds and gold.

I’ll let you draw your own conclusions about what this means for diversification and also the conjoined ideas that:

1. Whether you should pay for active management depends on manager dispersion within an asset class ([see the chart on Mauboussin page 29](https://ejvanalytics.com/wp-content/uploads/2018/08/2017.01.04-Credit-Suisse.pdf))
2. What makes something worth trading in the first place

### Technique: Rotating 3 dimensions in one picture

A short aside on chart craft.

A scatterplot with a color channel carries three variables at once, which sacrifices some detail relative to a 3-dimensional chart but I think gains way more in readability.

Below are four years of the twelve-month collar on five liquid ETFs, with vol and skew as the axes and risk-reward as the color. Green is that ticker’s best quartile, orange its worst.

[![Five scatter panels, one per ETF, with ATM implied vol on the horizontal axis and normalized skew on the vertical, dots colored green for the name's best quartile of risk-reward, grey for the middle half and orange for the worst quartile.](images/a62d95eb2e5a1d29.png "Five scatter panels, one per ETF, with ATM implied vol on the horizontal axis and normalized skew on the vertical, dots colored green for the name's best quartile of risk-reward, grey for the middle half and orange for the worst quartile.")](https://substackcdn.com/image/fetch/$s_!tHZC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08c8093f-2e31-4aa7-aad9-b195ff96d038_2175x1350.png)

Quartiles are each name’s own, so green means a good collar *for that ticker* — GLD’s worst quartile still beats SPY’s best

[It’s not the point of this post but I often say that skew flattens as vol increases and vice versa in SPY. It’s very clear in that chart. While we like to measure normalized skew percentiles, skew levels are not independent of IV, so it would be more insightful to condition skew percentiles on vol regimes if you’re trying to really pinpoint abnormal readings.]

Quartiles are specific to each name so green means an attractive risk-reward for the ticker but it hides the fact that GLD’s worst quartile of r:r is still better than SPY’s best quartile!

We need to rotate the axes and color code to see that.

Using the same data, we shift risk-reward to the vertical axis and skew becomes the color.

[![Five scatter panels, one per ETF, with ATM implied vol on the horizontal axis and risk-reward on the vertical, dots colored green for the name's flattest quartile of skew, grey for the middle half and orange for the steepest quartile.](images/829f26830ffeddea.png "Five scatter panels, one per ETF, with ATM implied vol on the horizontal axis and risk-reward on the vertical, dots colored green for the name's flattest quartile of skew, grey for the middle half and orange for the steepest quartile.")](https://substackcdn.com/image/fetch/$s_!u4CS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9af39762-0484-42f5-ae1c-b1bfbec92fb6_2175x1350.png)

Green is the flattest quartile of that ticker’s own skew, orange the steepest.

Now the question “what does skew do, holding vol roughly still” is just *how far above the orange does the green sit at the same place on the x-axis*. In four of five panels it floats clean above, everywhere along the range.

**Chart practice**

I’m a fan of getting comfortable with a small number of chart types, and I’m especially partial to scatterplots. Once you’ve practiced reading a few dozen colored scatterplots, you see conditional relationships with greater ease. The axes carry what you want to reason *along*, the color carries what you want to filter *across*. Swapping variables around is like shuffling Scrabble tiles as you hunt for the best move.

### 

Stay groovy

☮️
