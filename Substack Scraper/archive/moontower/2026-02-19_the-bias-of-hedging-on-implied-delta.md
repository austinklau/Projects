---
title: "the bias of hedging on implied delta"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-02-19T12:24:26.742Z"
url: "https://moontower.substack.com/p/the-bias-of-hedging-on-implied-delta"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 3053
---

# the bias of hedging on implied delta

Friends,

### Tweets

Before we get to today’s meat, here are 2 threads spurred by oil’s advance yesterday.

### Delta is God

If you’re reading a Thursday Moontower, “you’ve heard the expression vega wounds but gamma kills.” It’s not quite so cut-and-dry. My pushback to that trope is the recent article *[vega’s finishing move](https://moontower.substack.com/p/vegas-finishing-move).* However, I’m sympathetic to “gamma kills” mantra. The running joke I’ve used to say on the desk has a similar energy:

> *“delta is the only greek”*

I wouldn’t take this literally, the joke is bowing to the idea that if you have your hard deltas, ie your shares, pointing in the right direction, you tend to win. The Freudian reading of that statement is I’d rather be good at directional trading than a vol monk.

Today, we give delta its due. Delta is god.

[![](images/4730d8bc8420d9f7.png)](https://substackcdn.com/image/fetch/$s_!2l_h!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8e340531-79c7-40aa-8eae-49b71793bbd2_1024x1024.png)

No matter what you think it is, you never quite understand it. The best we can do is understand how it will harm or help us based on the thing we can’t know in advance, but know will affect our p/l — **path**.

While I’ve been meaning to write about this for awhile, this paraphrased question from a moontower user, bumped this post up the editorial queue:

**“I’m backtesting delta-hedged straddles and I’m worried the vol I use to compute my hedge delta is ‘wrong.’ Does the choice of hedge vol bias my P&L, and if so, how?”**

Pull up a chair, young Padawan.

I’m going to offer 3 perspectives.

1. The quant answer.
2. The quant who speaks “trader” answer
3. The Moontower treatment

Finally, we’ll see how this idea applies to traders and investors who try to structure an options-like payoff to a trade without using options at all.

So much trader mindshare is fixated on delta-hedging for the same reason we are never happy with the quantity we trade in hindsight. The goal here is to create enough clarity that you can not only make better ex-ante decisions but make your peace with them regardless of the outcome.

Onwards.

### The Quant Perspective

We’ll start with the mathematical approach. This is not my wheelhouse, so I’ll save my words for later sections, but if you can’t wait to curl up with notation, then this post is for you (h/t to the Moontower Discord where it surfaced).

I couldn’t help but print the acknowledgements section below. I don’t know stochastic calculus, but I suspect the people involved in this paper might.

***[Which Free Lunch Would You Like Today, Sir?: Delta Hedging, Volatility Arbitrage and Optimal Portfolios](https://spekulant.com.pl/article/Delta%20Hedging/Which%20Free%20Lunch%20Would%20You%20Like%20TodaySir%20DeltaHedgingVolatility.pdf)*** by Paul Wilmott & Riaz Ahmad

**ABSTRACT**

`In this paper we examine the statistical properties of the profit to be made from hedging vanilla options that are mispriced by the market and/or hedged using a delta based on different volatilities. We derive formulas for the expected profit and the variance of profit for single options and for portfolios of options on the same underlying. We suggest several ways to choose optimal portfolios.`

**ACKNOWLEDGMENTS**

`We would like to thank Hyungsok Ahn and Ed Thorp for their input on the practical application of our results and on portfolio optimization and Peter Carr for his encyclopedic knowledge of the literature.`

### A Quant Who Talks Like A Trader

The next perspective is a bridge. In the incomparable book, *[Financial Hacking](https://notion.moontowermeta.com/on-hedging-to-model-forecast-delta-vs-implied-delta)*, quant Philip Maymin breaks things down in terms that your common option flow trader will understand.

**On hedging to model (forecast) delta vs implied delta**

*The short-form intuition is this: you bought a call and hedged it. So you are betting on higher volatility. When volatility ends up higher, even if only for random reasons, you benefit, and when it ends up lower, you lose.  
  
That intuition continues to hold even if you hedge at the wrong vol. If, for example, the true vol is 30 but you hedge to 20, **you are just introducing noise. The slope between your P&L and the realized vol is still positive, but not as sharply defined.***

Philip brings in the practical concerns of, well, having an employer to answer to who doesn’t like loud “noise”.

*If you want to minimize your mark-to-market P&L, you may choose to hedge to the market even if you think the market volatility is wrong.*  
*How do you trade-off these two risks, the mark-to-market risk versus the at-maturity risk? Ultimately, you probably will decide based on the maturity of the option you are hedging*.

* *If the option will expire in a month or two, you will almost surely be able to weather any intermittent mark-to-market volatility, so you will lean towards hedging to model.*
* *If the option will expire in many years, you will likely lean towards hedging to market, at least until the expiry gets closer.*

*And what do people do in practice? They hedge their bets on how to hedge. One common rule of thumb is to hedge halfway between the model and the market delta. Then you’re never exactly hedged, but you’re never too far away either.*

*The inability to hedge perfectly continuously impacts your trading by introducing random risk. **This risk decreases if you hedge more frequently, but only as fast as the square root. Therefore, if you want to halve your risk, you have to hedge four times as often**.*

This is a fantastic observation to give a sense of proportion:

***Noise from hedging a one-year option on a daily basis instead of continuously is about the same as one volatility point.** If you make one volatility point in expected profit and the standard deviation of your profit is one volatility point, then your Sharpe ratio is about one.*

And remember…*the risk from not hedging continuously can be diversified away.*

His final point here echoes what I wrote in *[a misconception about harvesting volatility](https://moontowermeta.com/misconception-about-harvesting-volatility/)*.

Which brings us to…

### The Moontower Treatment

The original paraphrased question once again:

**“I’m backtesting delta-hedged straddles and I’m worried the vol I use to compute my hedge delta is ‘wrong.’ Does the choice of hedge vol bias my P&L, and if so, how?”**

My dead-leg-on-the-toilet response:

*Here’s the quick answer...the vol that generates your delta introduces bias that you discover after the fact but you can understand how the bias is correlated to your p/l in different scenarios.*

*For example, if you are long vol and the stock trends, you will wish you hedged on whatever delta was the “lowest” of the reasonable options you could have chosen from...so if the option is ITM you will have wanted to hedge deltas on a high vol, but if it was OTM you will have wish you hedged on a low vol!*

*I’ve never done this, but you could create a little cheatsheet matrix with:*

* *option ITM or OTM*
* *market trends or chops*
* *preferred vol i wish i would have hedged on = “high” or “low”*

*By comparing that matrix to your strategy you can see which biases cause you to double down on your implicit exposure vs hedge it (for example, if you are long ITM options and vol expands in a trending market you will hedge on that desirable light delta...but you are already winning on vega so maybe this codependancy is too much “doubling” down which hurts extra if you were short that option)*

Of course, I had to make the cheatsheet now that I got a moment to focus on the question. To start, I fed my response to Claude and it whipped something up. I did have to re-work some of its understanding.

[These are Gell-Mann amnesia moments, where it stumbles on things you know well, and wonder about what it tells you in domains you are less equipped to discern.]

Let’s begin with the cheatsheet, memorialized at <https://delta-hedging.moontowermeta.com/>:

[![](images/cdcb966f49e35dc1.png)](https://substackcdn.com/image/fetch/$s_!ioW_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F305eed15-1fcc-45fc-bbb4-c4d1e1343077_751x1282.png)

The sheet is self-explanatory, but there are biases we can anticipate. It’s what I referred to as “the doubling-down” in my response to the reader.

Suppose you follow the rule:

#### **“Hedge On Implied Delta”**

**IF**:

[You buy an **OTM** option because you think IV < forecasted realized]

**AND:**

[Your vol signal is correct]

**THEN:**

[Your hedge ratios will be “light”…I buy OTM calls and sell too few shares]

**THEREFORE:**

If we ***trend***, **you will make “extra” p/l** beyond the fact that you bought underpriced volatility. This is “doubling-down”.

If we ***chop***, **you will make less gamma scalping p/l** than you would have with a heavier delta. The forgone p/l will be buffered by the fact that you were right on the vol being cheap.

In this case, hedging on the delta of the implied vol, is doubling down on your vol forecast in the event that we trend, and offsetting some p/l in the event that we chop.

💡**Your choice of delta to hedge on begs you to wonder if a high realized vol forecast is more likely to coincide with trend or chop.**

---

Most of the time, options embed a risk premium above the realized vol.

[The bridge between this idea and making money on selling options sways wildly and has a few missing planks. Many have died trying to find the treasure on the other side so take it easy Indiana Jones.]

That said, it’s understandable if you never want to buy an option. But sometimes you want an option like exposure, just like you might want an insurance policy. You want protection against a high-impact event even if you don’t think it will happen.

I discuss this in the Moontower community, where I prefer to hold BTC exposure as options rather than as a hard delta allocation (I actually use a blended approach, but the reasons aren’t germane to this post).

I pick my spots when I buy the options. My most recent call purchases feel validating because I thought the vol was cheap, so despite losing on direction, they were much better buys than the counterfactual of owning hard deltas.

[Welcome to vol trader cope. This is literally what life is like as a vol trader. I lost money but made the right decision. Yay. You only hope that your career lasts long enough to realize the sum of all the right decisions. The alternative of just guessing in a high-variance game and trying to get lucky is good too. If we focus on survivors. And we do. This is America after all.]

But what if you wanted to replicate the call exposure without actually buying the calls?

### Replicating a Call When You Think It’s Overpriced

The closest neighbor to the term “portfolio insurance” in a database of vector embedding is “1987” (Did I put those fancy words in the right sequence? Who cares, you get the joke).

Don’t let that taint your mood going into this next section. You know that I know about that history. Calm down, we’ll extract the fruit from *replication* and point out the poison you can’t eat.

Step-by-step here.

You want BTC call exposure. You look at the options and think they’re overpriced. So you decide to skip the call and instead *replicate* it dynamically.

How?

You will be delta hedging in reverse. You're assuming the posture of someone who sold a call and now needs to replicate it. An option market-maker who sells you a call must go out and manufacture it. If they can manufacture it for less than the price they sold it, they make a profit.

In this case, you are taking the role of call buyer, but instead of buying the call, you are going to try to manufacture it yourself, just like the market maker would have if you bought a call from them.

Mechanically, you’ll hold ***some*** BTC, ***intermittently*** ***rebalancing*** your position as spot moves, synthetically tracing the call’s payoff without paying the upfront premium.

How much is ***some***?

You look up the delta of the call you would have bought, and you hold that much BTC.

How does ***intermittently rebalance*** work?

As BTC rises, delta increases, you buy more. As BTC falls, delta decreases, you sell some. You’re manufacturing the call’s convex payoff with a series of linear trades.

How ***often***?

How often does a market-maker hedge? This is the question we’ve tackled many times. It’s a trade-off between the “noise” Maymin alludes to as you sample volatility. If you are a market-maker hedging a short option and the market trends, you’ll wish you hedged often (sampling a lower vol than experience from point-to-point).

If it chops, you’ll wish you hedged weekly, sampling a much lower vol than the daily ranges suggest. Both you and the market-maker face the same problem. You are both trying to manufacture an option whereby each time you trade you “sample” a realized volatility. The more you sample, the closer you get to the real vol. The less you sample, the more likely your replication strategy will differ from the real vol and you could get lucky or unlucky to the platonic (and non-existent) continuous vol.

The cost of this replication comes from the adjustments. To replicate a call, you buy more as the market rallies because the option for the strike you’re trying to mimic increases. You sell as the market falls. You are always buying high and selling low. The sum of those round-trips *is* your premium. You’re just paying it in installments instead of upfront. If you think these installments net of all transaction and slippage costs would exceed the call premium, you should just buy the call.

To feel good about this strategy, you’re rooting for the options to have been overpriced. If realized vol comes in lower than implied, your rebalancing costs less than the call premium would have. You built the same payoff for cheaper.

To determine how much stock you need to buy, you’re computing your delta at *some* vol, and that choice determines whether your delta is heavy or light. If you hedge at a high vol (say, the implied you think is too rich), you’re holding more BTC than you “should” — heavy delta. If you hedge at a lower vol (your realized estimate), you’re holding less — light delta.

**The cheatsheet as an aid to your hedging strategy**

The sheet has the posture of someone long an option, who by replicating is manufacturing an equivalent short option. They paid a premium upfront, but hope the sum of their gamma scalp stream exceeds the premium they paid. In other words, their replication posture is the opposite of yours. You are trying to replicate a long option because you think it will cost less than actually buying a call.

So you invert the logic of the sheet!

**If BTC chops** you want a **light delta**. Fewer round-trips means less friction eating into the savings you’re generating by not paying the full premium. If you are right about the IV being overpriced but you hedged using the implied delta, then you will suffer a bit because your delta will have been heavy. But this will partially offset the profitable decision to not buy the call outright. If you hedge on your “model” delta (ie the vol based on your realized forecast), then you are doubling down on your prediction that the vol is cheap in the event we chop.

Again, the idea of vol and its coincidence with trending or chopping is lurking beneath but now you are aware of it.

### Restriking Your Synthetic Call

Say BTC has run from 70k to 90k. You’ve been replicating a 100k-strike call, but you want to “roll” it up, taking profit and starting fresh with a 130k-strike call.

You can just look up the 130k call at your chosen vol and adjust the delta to match. That will result in monetizing some of your BTC as the 130k call will have a lower delta than the 100k call.

Notice that if you don’t roll your 100k call is closer to ATM with the spot BTC now up to 90k. It has more gamma than your old deep ITM 90k call. More gamma means your rebalancing is more frequent and more costly. You’re “long” a more expensive option. There’s no free lunch. If you substitute your replicated call for a real call, that call’s theta will reflect the higher rebalancing costs you tried to avoid.

So….

### What Makes You Wish You’d Just Bought The Call?

This question strikes at the heart of the Black-Scholes assumption of continuity.

Gaps.

The call buyer pays implied vol upfront and owns the path, for better or worse, for the duration of its life. If a stock gaps up 20% over the weekend, the call captures the full move. The gamma which you prepaid for, ensures your delta adjusts automatically.

The synthetic call you tried to manufacture missed buying deltas in the gap. You are not as long as you should be and to make it up you need to buy all your shortfall deltas up 12% as opposed to prices along the way.

Hard optionality is valuable and impossible to replicate. This is why Option Market Maker 101 class teaches you that the only way to hedge an OTM option is with another OTM option. Nobody knows what the SPX down 25% put is actually worth.\* You can reason about a relatively tight put spread only because the error is bounded in proportion to the risk you know you are taking beforehand.

(Although we can reason that it commands a premium and likely trades for more than its actuarial value which is not really known. It’s all a bit circular. And you are still left to contend with the fact that the people, as a category, who buy those teenies know a lot more about vol trading than you. There is no non-vol trader buying that option. Also, this paragraph was written in invisible ink to reveal the VIX basis traders on the mailing list.)

Portfolio insurance failed because it was crowded thus blowing up the cost of put replication by feeding on itself. Meanwhile, the owners of the actual puts went on to start the trading firms you know of today.

Stay groovy

☮️
