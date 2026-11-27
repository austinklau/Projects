---
title: "a complete \"temu\" pairs trading strategy in crypto"
subtitle: "sometimes you really can keep it simple"
authors: "robot james"
publication: "robotjames"
date: "2025-12-17T22:14:18.067Z"
url: "https://robotjames.substack.com/p/a-complete-temu-pairs-trading-strategy"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 5306
---

# a complete "temu" pairs trading strategy in crypto

*sometimes you really can keep it simple*

hi friend,

in my last post i wrote about pairs trading.

one of the lessons is that **very simple pairs trading can work if you can find the right kind of inefficient market to play in.**

. . .

crypto is a young, fragmented, inefficient market, with easy access to enough leverage to kill yourself.

so it’s a good place to play these simple games.

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

**today i’m going to show you how to run a portfolio of simple pairs trades in crypto perps.**

[![](images/2723c7e4e0440968.png)](https://substackcdn.com/image/fetch/$s_!UWNS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd1855d67-e480-4051-858c-054551c71fe8_802x791.png)

like everything i share, it’s going to be very straightforward.

i’m not going to ask you to do anything cerebral or difficult.

i’m going to show you exactly how i arrived at it.

and exactly how to do the trade.

. . .

i’ll:

* show you the full process
* give you all the tools you need
* provide you a list of pairs to paste straight into tradingview
* give you regular updates

. . .

first, you should read the original post here. this would be very long and boring if i repeat myself!

. . .

i know you skimmed it though. so here are the key points again.

. . .

**1/ things that are “basically the same” tend to move in similar ways**

if we track the relative price paths of two assets that are “basically" the same”, they’ll wiggle together like this most of the time.

[![Image](images/e5af7cf27a3a2371.png "Image")](https://substackcdn.com/image/fetch/$s_!VUSX!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5ea77b84-b3a4-43a7-a2d7-357d4728964c_679x273.png)

**2/ sometimes the prices of two things that are “basically the same” will diverge.**

[![Image](images/052cf2349bba2b24.png "Image")](https://substackcdn.com/image/fetch/$s_!Umm_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8565c63c-84c5-4dde-9a1b-53752bea6e7e_680x323.png)

when we are doing a pair trade, we are looking to bet on that converging.

but that’s only the best case scenario.

. . .

there are three main reasons why this divergence might appear, and only one of them is good:

**reason 1 - a technical effect (price-insensitive trading) temporarily distorted the price of one of the assets**

this is easy to understand in crypto.

big forced or price-insensitive trades often make a mess of crypto charts.

things like liquidations, fat fingers, and big lazy twaps will often push price temporarily away from where it would otherwise be.

[![](images/81c3aae1b09bed46.png)](https://substackcdn.com/image/fetch/$s_!dOiP!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F53488a1c-a3ba-403d-b209-389f373f9ddc_1059x440.png)

because this is just a technical effect based on nothing but someone doing some forced or dumb trading, we’d expect this divergence to revert when traders come in to close it.

this is tradeable. like this:

[![](images/10209ab7243a7b96.png)](https://substackcdn.com/image/fetch/$s_!VZWm!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6fa8fff4-3ff1-43b6-91c3-cf93023923b1_969x465.png)

**reason 2 - informed trading (or sustained market manipulation)**

the second reason the divergence might have happened is not tradeable.

this is “someone knows something” and means that move you observed in one of the assets is genuine and ain’t gonna revert anytime soon.

[![](images/01908cfbfadca75a.png)](https://substackcdn.com/image/fetch/$s_!Z3Aq!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F76380d83-9e77-4d5f-995a-3a2770f5baec_452x242.png)

in grown up markets, it’s usually someone reacting to information and repricing one of the assets higher (or lower) for rational reasons.

in crypto, it can be *“someone is implementing a campaign of price manipulation”.*

to you, a wannabe pairs trader, both things look the same.

if you bet on convergence, you’re gonna be wrong.

**reason 3 - your comparison was bad and it looked like a divergence when it wasn’t**

the final reason is that you thought there was a divergence when there wasn’t.

this happens when you are comparing price moves in a naive way.

predictable stuff that you haven’t modelled bites you on the ass, causing false positives that won’t revert.

[![](images/404590b2259ff1a9.png)](https://substackcdn.com/image/fetch/$s_!HvpB!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcd308edd-ff08-463a-8292-a873f7b2afae_821x653.png)

. . .

when we look to do pairs trades, we want to find pairs of assets where divergences are:

1. easily identified with a simple model *(so we can minimize “reason 3 - bad model” errors, even if we keep it simple stupid)*
2. more likely to be caused by *“reason 1 - technical effect that reverts”* than *“reason 2 - informed trading or crime”*

this mostly comes down to:

1. picking two things that are “basically the same”
2. picking boring ass names: *dinosaur coins and “serious” (sic) projects*

. . .

let’s run through a crypto pairs trading strategy.

we’ll cover:

1. **universe selection**

   1. **vibes-based brainstorming**
   2. **eyefecking relationships and spreads**
   3. **finger-in-air simulation**
   4. **selecting a trading universe**

      1. practical considerations
      2. pair candidate exclusion
      3. portfolio considerations
2. **designing the trading process.**
3. **trading it live.**

. . .

## 1) Universe Selection

**by far the most important thing with a simple “temu” pair trading model, is pair selection.**

either a pair of assets is gonna noisily diverge and converge in a tradeable way, or it ain’t.

**no amount of math smarts or execution skill is gonna make an effect appear that don’t exist.**

we can do “universe selection” in a quantified systematic way. i do that in the models i built for hypertrend.xyz

or we can do it by vibes and by eyefucking spreads and backtests.

that’s what we’re going to do here today. then we’ll build on it together to create smarter solutions in the future.

slow and careful, always.

. . .

## 1a) vibes based brainstorming

[![](images/9e6ad7f716e5020b.png)](https://substackcdn.com/image/fetch/$s_!2hgE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa01b4254-1c24-491c-b842-d12e30dadf4e_803x806.png)

our first mission is to come up with some places or themes in which you might find pairs of assets that are:

* very similar (reducing *“reason 3 - shit model”* errors)
* boring (reducing *“reason 2 - informed trading and crime”* errors)

. . .

if you’re struggling to think of things, ask a friend, or ask the AI, or go on one of those websites that categorizes coins into “sectors”.

. . .

remember...

we are trying to ***minimize***:

* reason 2 - informed trading, insider flows and crime
* reason 3 - false divergences from comparing unlike assets in a naive way

and we are trying to ***maximize***:

* “basically the same thing”-ness
* boring, dinosaur-ish, slow-moving fundamentals
* high liquidity & stable markets
* perp support on major exchanges.

. . .

i came up with these themes. . .

. . .

**theme 1 - dex / amm infrastructure**

amm tokens are kinda boring and have similar cash flow structures and user bases. some of them are literally basically the same code.

pairs:

* uniusdt.p / sushiusdt.p
* crvusdt.p / 1inchusdt.p
* uniusdt.p / 1inchusdt.p
* crvusdt.p / fxsusdt.p

. . .

#### theme 2 - l2 scaling

these are “rollups” with similar drivers, competing on scaling for ethereum.

reason 2 (informed trading and crimes) errors could come from grant news or weird treasury actions.

pairs:

* opusdt.p / polusdt.p
* arbusdt.p / polusdt.p

. . .

#### theme 3 - money markets / lending protocols

booooring. slow-moving, risk-premium driven, all have similar mechanics.

reason 2 errors would mostly come from governance and treasury stuff.

pairs:

* aaveusdt.p / compusdt.p
* compusdt.p / mkrusdt.p

. . .

#### theme 4 - not-too-exciting perp dexes

less hypey perp dexes

pairs:

* dydxusdt.p / gmxusdt.p
* gmxusdt.p / perpusdt.p
* perpusdt.p / dydxusdt.p

. . .

**theme 5 - stablecoin infrastructure tokens**

slow, boring, cash-flow driven, under-the-radar, non-retail facing stuff.

pairs:

* ldousdt.p / perpusdt.p
* rplusdt.p / fxsusdt.p

. . .

**theme 6 - bridges**

hard to get too excited about bridges. everyone hates bridges.

pairs:

* axlusdt.p / lptusdt.p
* axlusdt.p / runeusdt.p
* lptusdt.p / runeusdt.p

. . .

#### theme 7 - oracle networks

yawn.

pairs:

* linkusdt.p / bandusdt.p

. . .

#### **theme 8 - privacy / security**

neckbeard shit.

pairs:

* xmrusdt.p / zecusdt.p

. . .

#### theme 9 - non-evm smart contract infrastructure

don’t wanna be at a party with these guys.

pairs:

* adausdt.p / algousdt.p
* algousdt.p / atomusdt.p

. . .

**theme 10 - gaming infrastructure (not gaming tokens)**

maybe this stuff is a little bit exciting. but it’s the infrastructure, not the gaming token themselves.

pairs:

* imxusdt.p / galausdt.p
* imxusdt.p / sandusdt.p
* galausdt.p / sandusdt.p
* sandust.p / manausdt.p

. . .

ok, that’s more than enough.

i stuck it all in a tradingview watchlist, colour coded by theme.

[![](images/238a131a8ef3649e.png)](https://substackcdn.com/image/fetch/$s_!iOOb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F98207192-441a-4733-872a-19186ca25b9d_446x813.png)

the color coding is not just to look pretty. i want to look for similarities within and across themes. and, eventually, i want to assemble a balanced portfolio from some of this stuff.

. . .

## 1b) eyefecking relationships and spreads

[![](images/2a2bd693ab7b8439.png)](https://substackcdn.com/image/fetch/$s_!QdWy!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F32dbfed2-8ae2-480a-aca3-b15f37446254_802x794.png)

next, we want to deal with “reason 3 - bad model” problems.

we want to check whether the relationships between the perps we’ve vibe-brainstormed actually look stable enough and similar enough for us to trade with a simple dumb “temu” pairs trading model.

once again, we can do this in tradingview, if we’re creative enough.

i’ll do it for you here.

for each theme we identified, we are interested in:

1. are the volatilities of the assets roughly similar?
2. are their betas to the market *(let’s use btc)* roughly similar?
3. are their correlations stable enough?
4. how volatile is the spread itself? does it look wide enough to trade?

. . .

first, i need to pick a timescale to look at.

> *always start with the simplest thing. make a quick sensible decision and hold it constant for a while. plenty of time to iterate later if we want to.*

i’ll just pick something that makes intuitive sense.

then, later, i’ll look at how stable the effects are if we look at different timescales.

**in crypto, everything tends to happen faster than in stocks.**

so i’m going to choose to look at:

* 1 hour bars
* a bollinger band of 120 bars (which is 5 days)

. . .

for each pair i look at, my screen is going to look like this, and i’m going to look over various time horizons to assess stability (this is a zoomed in view):

[![](images/9f968d8ad8fa044c.png)](https://substackcdn.com/image/fetch/$s_!TsD-!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9867cb00-cda5-44a0-98d3-d23f9c2e5d72_1008x701.png)

when i’m doing this, i’m thinking about similarities and differences within and across my trade themes, as well as the viability of each of the pair candidates themselves

i’m not doing this in a precise way. everything is noisy af. i’m just looking for big obvious patterns.

. . .

i went through all pairs in all my themes.

looking for patterns. seeing what looks “basically the same” and what doesn’t. looking to see how “tradeable” the spread looks.

i’m not going to bore you by going through them one by one - so here are a couple.

. . .

#### **eyefecking example 1 - uni and sushi**

on the chart, i’ve annotated what i was thinking about when i looked at our first pair candidate: **uniswap and sushiswap.**

> *sushi is literally a fork of uniswap. sushi is smaller, but they’re both core amm’s with similarish volumes. they should be “basically the same”.*
>
> *we might expect any large persistent “reason 2” divergences to come from governance handbag dramas or whale rotations.*

[![](images/0cf99ffb36b23133.png)](https://substackcdn.com/image/fetch/$s_!Btwd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9e0d4e9e-3a37-4f6d-bdb1-ecb5a62a8ced_908x632.png)

. . .

#### eyefecking example 2 - aave and compound

i expected this one to look better than it does. shows what i know.

as far as i know these have nearly identical business models.

but the chart shows their time series characteristics to be more unstable and more differentiated than uni/sushi.

[![](images/52410ee50a5efa0f.png)](https://substackcdn.com/image/fetch/$s_!LN09!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F45bc0d6d-d2ef-4c65-99d1-976def66f552_784x775.png)

we’d be introducing “reason 3 - bad model” errors if we traded this as a simple equal weighted ratio of prices.

if we decided to look at this, we’d want to weight the aave leg smaller than the comp leg.

but it doesn’t really look that promising, from this view.

i want stuff that is really forgiving. stuff we could trade really badly, with a simple model, and still make money.

this one feels a little more hard basket for our “temu” pairs trading strategy.

. . .

i went through the whole list - which was boring but important. and i noted some general observations, and highlighted the pairs i wanted to look into further.

. . .

## 1c) finger-in-air simulation

[![](images/aca637e394070202.png)](https://substackcdn.com/image/fetch/$s_!ikg-!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fde05747a-f6db-4803-b8e8-a04c02d3fac8_802x801.png)

having done all that boring work and given myself some context, i was now in a position where i wanted to look at some simulations for some of the pairs i like.

and i also wanted to look at simulations of pairs i liked less. because it would give me confidence in the validity of all this stuff if the crappy looking ones don’t hold up as well as the ones i liked.

don’t underestimate how important this is.

simulation might not be the most direct and precise way to investigate the extent to which reason 2 and reason 3 effects might be hurting us - but it certainly is a way.

if our simulation looks like ass, it’s likely our divergences are dominated by these effects to such an extent that it will be hard to trade a pair.

we don’t need to overthink things too much.

not today, anyway.

> *just don’t believe these simulations.*
>
> *they’re just a tool to give us context and information.*
>
> *they’re not “proving” anything.*
>
> *they’re just another source of information which we can weigh up to make decisions.*

. . .

i created the following tradingview strategy to simulate these perps trades.

<https://www.tradingview.com/script/bmRZwxAv-rj-temu-pair-trade/>

[![](images/2c83f644bb6c2159.png)](https://substackcdn.com/image/fetch/$s_!H-5W!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fce784828-3813-4177-ae66-9ea1e36e471f_1080x1109.png)

they are very finger-in-air simulations.

necessarily so, due to how tradingview treats ratio charts.

but they’re good enough for our purposes today.

you can read about the limitations at the tradingview strategy link.

. . .

most things i liked from my eyefecking made *some* money if i assumed i could trade for free.

not necessarily in a nice smooth pretty way.

but they all made money in the sims.

the stuff i didn’t like so much held up worse. which was encouraging. but still, most of it made money, albeit in an unattractive kinda way at times.

. . .

here are some examples.

. . .

#### simulation example 1 - uni / sushi

[![](images/84eed65862fbd622.png)](https://substackcdn.com/image/fetch/$s_!DfKO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7b93a4cf-e64f-4133-958f-0b6ca4dc940d_1082x1106.png)

this is uni / sushi.

trading our simple strategy, on a simple ratio of prices spread, with our default parameters, would have realised an annualised daily sharpe ratio of 1.3, before costs. and 73% of trades would have been winners.

. . .

#### simulation example 2 - aave / comp

as i suspected from my eyefecking of the spread and the statistical characteristics of the two assets, aave / comp would have performed significantly worse.

[![](images/f8a3f8d52818e1b4.png)](https://substackcdn.com/image/fetch/$s_!xPTd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F12a31bb1-b3da-4895-81b0-39bbae36dd4c_1080x1116.png)

it is pleasing and confidence boosting when evidence all aligns in the same direction.

this might be a plausible pair to be trading, but not with our simple static “temu” model.

i will exclude this pair, even though it seemed like the perfect pair to me, because of the following evidence:

* **eyefecking evidence** - the statistical properties of the assets are substantially different and the relationship between them more unstable than other similar pairs)
* **simulation evidence** - the simulation looks like ass.

it’s worth noting that i would exclude this pair, even if the statistical properties of the assets looked similar and stable.

this isn’t “selection bias” or “overfitting” or whatever the nerds like to say. **trading something that doesn’t work is just dumb.**

. . .

i won’t bore you with all the simulations but here are some general things that were interesting.

. . .

everything in the following themes looked pretty good:

* dex / amm infrastructure
* l2 scaling
* stablecoin infrastructure
* non-evm smart contract infrastructure
* gaming infrasturcture

these themes were a little more mixed:

* not-too-exciting perp dexes
* oracle networks
* privacy / security

these themes didn’t really work out in the way i wanted them to:

* money markets / lending protocols
* bridges

. . .

you can read patterns into anything.

but it does seem like the more boring a thing appears and the fewer retail eyeballs are on the token, the better the naive convergence trade seems to work.

some tentative evidence that i’m not entirely full of it.

. . .

there was also a fairly clear relationship between between eyefecking vibes and simulation performance.

the stuff i thought probably wouldn’t work, due to the increased instability of the relationship of the statistical properties of the pairs, generally didn’t.

. . .

here are some things that simulated particularly well:

#### arb / pol **from the l2 scaling theme**

[![](images/a1e1263fbca842c6.png)](https://substackcdn.com/image/fetch/$s_!JRmw!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb2a29196-cb62-43c3-9c8b-b3a2403a29ed_1081x1104.png)

#### **sand / mana from the gaming infrastructure theme**

[![](images/a7c3730aee96157d.png)](https://substackcdn.com/image/fetch/$s_!XV_c!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd419e8fe-dcef-4781-9040-66f62c54ea4b_1081x1052.png)

. . .

so things looked pretty good and most of the evidence was aligning in roughly the right direction - which is always promising.

but we can’t trade for free, as those simulations assume.

and we’re trading relatively fast here.

we need to see if our finger-in-air sims survive trading costs.

once again, we’re going to fudge this too.

i’m going to assume it costs us 0.06% to round-trip a trade and fudge 0.03% as commission into the strategy properties.

[![](images/74a36ebb92f968dd.png)](https://substackcdn.com/image/fetch/$s_!L6Yc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd64aacb6-599b-44cb-912d-42db3c12e809_485x541.png)

here’s that last simulation with those cost assumptions

[![](images/c020d9591d44bef2.png)](https://substackcdn.com/image/fetch/$s_!iK1d!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F715b9c81-0293-4d52-9512-ab1b6190a6aa_1079x1043.png)

it survived very well.

sharpe ratio dropped below 2 cos, well it would, wouldn’t it?

but it looks really good.

here’s a more mediocre performing pair (uni / sushi) with the same cost assumptions.

[![](images/66b4f82d828c9c71.png)](https://substackcdn.com/image/fetch/$s_!JZo_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2a58d432-646c-4de1-b646-b3325eeead35_1080x1048.png)

again, it holds up well.

and it does at higher cost estimates too.

. . .

so i’m happy i have more than enough pairs that are boring enough to avoid reason 2 errors and “basically the same” enough to avoid reason 3 errors.

so i can throw out anything that looks like it might possibly be too hard.

. . .

## 1d) selecting a trading universe

[![](images/41249b4c2d770956.png)](https://substackcdn.com/image/fetch/$s_!uBX0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1e3ac21e-e4b2-44df-bbcb-2f5e418da91e_802x791.png)

now, armed with a bunch more information, it is time to select a trading universe.

. . .

**i) first, some practical considerations**. these are important because i want this to be as easy as possible for you to trade this by hand, if you want to:

* we want to trade a few pairs, but not too many that it becomes hard to do by hand. about 5 seems right to start.
* we don’t want multiple pairs with the same ticker in, because that gets harder to track when positions are offsetting each other and you have to close a trade.

. . .

**ii) second, pair candidate exclusion.** i want to exclude anything that looks hard.

i want to exclude:

* pairs with unstable and/or dissimilar time series properties. *(bad model problems)*
* pairs where the spread looks too tight to give us enough wiggle room to be a bit wrong *(cos we know we’re gonna be wrong even on the most unforgiving pairs)*
* pairs where the backtest looks like ass *(cos that suggests informed trading or bad model problems)*
* pairs where the recent backtest pnl looks like ass, especially if it coincides with a break in time series similarity.

> *having done tons of analysis on this stuff for less “temu” models, i can tell you that convergence trading returns tend to be pretty “autocorrelated”. bad performance tends to follow bad performance. and the opposite is also true.*
>
> *this is why we’ll also stop trading shit that hasn’t been working pretty quick. (can always pick it up again.)*

. . .

iii) third, **portfolio considerations.** we want a relatively balanced set of exposures.

one of our themes may backtest really well, but we don’t want our portfolio to be dominated by lots of pairs in a given theme.

we don’t want our portfolio to be lopsided.

ideally we would have a roughly equal number of pairs across all themes - and downweight pairs in themes that are very similar.

. . .

ok. god, i’ve probably talked enough.

now i’m just gonna tell you the 5 pairs i arrived at.

> *you are more than welcome to pick more pairs than this.*
>
> *theoretically, that would help, because a relationship breaking will hurt you less. and diversification is always good.*
>
> *but you also need to be able to manage everything.*
>
> *and managing things is harder work than you think - even for something dead simple like this.*

. . .

**1) uni / sushi** - dex / amm infrastructure

[![](images/9760702649079144.png)](https://substackcdn.com/image/fetch/$s_!Q0os!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc3ace8ea-a38e-48c1-93f8-735bc2baf90d_1075x1051.png)

**2) crv / fxs** - *dex/amm infrastructure*

[![](images/4563be2d0a5796c2.png)](https://substackcdn.com/image/fetch/$s_!Z0Fn!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff1b93802-3f7e-499b-b0cd-52fd60e9a834_1074x1046.png)

> *the dex / amm infrastructure theme all worked consistently well (and was my favourite theme conceptually) so i took the liberty of including two pairs from that basket.*

**3) arb / pol** - *l2 scaling*

[![](images/187be62fa9e8a8ae.png)](https://substackcdn.com/image/fetch/$s_!5iW3!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa1af70c9-02f5-426c-9c55-ee693ddbedbb_1076x1044.png)

**4) ada / algo** - *non-evm smart contract infrastructure*

[![](images/825875b19ab1d994.png)](https://substackcdn.com/image/fetch/$s_!gksC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F61ed74f9-c688-4d57-98f4-ec81ea19c52a_1078x1109.png)

**5) sand / mana** - *gaming infrastructure*

[![](images/e095c9fc0e5239c5.png)](https://substackcdn.com/image/fetch/$s_!gNzi!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa295409d-994a-4b82-9024-7c66d0e1f608_1076x1042.png)

. . .

these spreads have pretty similar volatilities.

so, to keep things simple, you could just equal dollar weight every pair - and that would fine.

i probably wouldn’t though, because:

* although we’ve tried to spread across themes, two of them (uni/sushi and crv/fxs) are somewhat similar
* crv / fxs is the most volatile spread and sand / mana is the least volatile spread.

so by eyeball and by vibes i would suggest the following multipliers for weighting the pairs.

![](images/9d991ee906b0b5a6.png)

you’re a grown up, i’ll let you work out your own sizing and risk tolerances.

but i might, for example, do something like this...

* uni/sushi at $7,500 per side
* crv/fxs at $5,600 per side
* arb/pol at $10,000 per side
* ada/algo at $10,000 per side
* sand/mana at $15,000 per side.

. . .

we can simulate what trading this portfolio might have looked like in the past.

but first, **understand that all portfolio simulations are bullshit.**

this is especially true in this instance.

a key part of pair selection was *“did the simulation look good”.*

this is totally reasonable.

there’s a lot of evidence that pnl from a carefully constructed simulation of a sensible convergence trade is a pretty good predictor of your pnl from trading it in the immediate future.

i have run the numbers at scale.

but it’s ***only*** a predictor. an indication.

. . .

we know **for sure** that these pairs made money in the simulation period.

we are **uncertain** about the future. it’s a bet.

and we even know for sure that, eventually, these pairs trades will break down. we will see that eventually in the simulations. we will probably see that in the time series characteristics of the pair too.

we weigh up the evidence, do our best to make smart decisions, then we take our bets.

**we are taking a bet that the behaviors we observe in these pairs will hold up long enough that we make some money.**

i wasn’t very careful here. but i have done careful walk-forward analysis when building more complex convergence trading models. i am confident this is a reasonable bet.

> *we’ll go through that kind of analysis together in the future.*
>
> *for now, trust me, i guess.*
>
> *or don’t. i’m not your dad.*
>
> *well, probably not.)*

. . .

**trading is in inherently uncertain business**. we do our best, then we roll the dice.

and the bets we take today aren’t set in stone. all this stuff is gonna break eventually.

so we keep looking out for new themes, new ideas, new pairs and we retire the ones that ain’t working anymore. trading is a dynamic thing. it never stops. it’s never set in stone. this is a version 1 of this idea.

the work never stops.

we’ll do the work together.

. . .

so, now i’ve made you listen to that lecture, here is our (very finger-in-air) portfolio simulation.

[![](images/70a741c74cd3a8ad.png)](https://substackcdn.com/image/fetch/$s_!M-l0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbd9b18d8-113a-418a-b558-fa8240849843_960x720.png)

it looks extremely good.

but it bloody well should do cos we know all the components worked in the past.

*(sorry for beating a dead horse here but it’s really important to understand!)*

. . .

## 2) Designing the trading process

as in the previous post, the actual trading process is straightforward.

we just do it on more pairs.

for each pair we do the simple pair trade:

* if the spread closes above the bollinger band, and you’re not already in a trade:

  + buy $x of the first leg
  + sell $x of the second leg
* if the spread closes below the bollinger band, and you’re not already in trade:

  + sell $x of the first leg
  + buy $x of the second leg
* if you’re in a trade and the spread touches the moving average:

  + close out the trade.

here’s what it looks like from the long and the short side. *(copied from my previous post about reits, so ignore the tickers.)*

[![](images/0df632102487f40e.png)](https://substackcdn.com/image/fetch/$s_!FCOW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffef4343d-38d0-4506-9129-cf6499ddab0a_895x615.png)

long trade

[![](images/fd322ec25557bd0d.png)](https://substackcdn.com/image/fetch/$s_!fw1K!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd7ec68c4-b80d-42c5-a9ad-6e1651f2d238_844x583.png)

short trade

because some spreads are more volatile and some more similar than others, $x might be a different number for each spread.

here are my suggested multipliers for your values of $X. (in case you forgot!)

![](images/9d991ee906b0b5a6.png)

. . .

## 3) Trading it live

[![](images/115b4c8721e88681.png)](https://substackcdn.com/image/fetch/$s_!kDCO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F14a6bd05-b620-4bbf-9502-92bed72e50cd_802x791.png)

add the following spreads to a watchlist on tradingview and add the strategy [“rj’s temu perp pair trade”](https://www.tradingview.com/script/VGfJvZgg-rj-s-temu-perp-pair-trade/) to your chart.

* uniusdt.p/sushiusdt.p
* crvusdt.p/fxsusdt.p
* arbusdt.p/polusdt.p
* adausdt.p/algousdt.p
* sandusdt.p/manausdt.p

. . .

your job is simply to:

* watch for price to pop above the bollinger band if you’re not in a trade.
* watch for price to cross the moving average if you are in a trade.

and do the trades i’ve explained above.

. . .

as in the previous post, you can add alerts to your charts like this:

[![](images/ab5556a56b304d8f.png)](https://substackcdn.com/image/fetch/$s_!r2uy!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0f2beb12-b03c-40f2-b6b9-bd03b4d7fcec_476x463.png)

. . .

the “standard” approach for executing a spread trade like this is to:

* place an attractive limit order for the leg you think is less liquid and harder to get into
* when filled, place a market order to fill your “easier” leg.

we’ll discuss your various options and trade-offs for executing perp spread trades in a future conversation.

for now, i’ll leave execution of the actual trades to your discretion.

. . .

## trading for dickheads

i hope i’ve shown that, if you select the right market, you can get away with doing very simple things to make money.

this is why this substack is called “trading for dickheads.”

this is really the simplest possible implementation of an idea like this.

but sometimes that is all you need.

i’ve built similar models to this for hypertrend.xyz.

they might be more complex, more adaptive, and trade many more instruments. . .

. . . but they are based on exactly the same key ideas.

. . . and they harness exactly the same effects *(maximizing reason 1 divergences and minimizing reasons 2 and 3.)*

in the future we will discuss how we can incorporate some more simple ideas to make a convergence trading strategy that is more cost-efficient, more adaptive, and more systematic in pair selection.

but we don’t start there on day 1.

on day 1 we do the simplest thing that is reasonable, likely to make money, and gets us in the market.

. . .

## everything changes, nothing stays the same

nothing is ever set in stone.

markets are constantly changing.

these pair relationships will all eventually break down, or become untradeably illiquid.

so we will need to be on the lookout for this.

and we will need to be on the lookout for better opportunities to slot into our portfolio.

we can also iteratively improve the selection process and trading process, based on simple solutions to the ideas presented above.

this is what trading looks like.

we will do it together.

we can talk about it in chat and i will send you updates.

. . .

much love.

. . .

beep . . . boop

## tradingview code

here’s the tradingview strategy code.

`//@version=6`

`// RJ Perp Pair Reversion Strategy`

`// v1.2.1 - remove USDT translation; report Strategy Tester-aligned metrics only`

`strategy(`

`“rj’s temu perp pair trade”,`

`overlay = true,`

`initial_capital = 100000,`

`pyramiding = 1,`

`default_qty_type = strategy.percent_of_equity,`

`default_qty_value = 10,`

`margin_long = 1,`

`margin_short = 1`

`)`

`//-------------------------------------------------------------------------`

`// Inputs`

`//-------------------------------------------------------------------------`

`bbLength = input.int(20, “BB lookback length”, minval = 1)`

`bbMult = input.float(2.0, “BB std-dev multiplier”, step = 0.1)`

`useCloseCross = input.bool(true, “Require close to cross band”)`

`useTimeStop = input.bool(false, “Use time stop?”)`

`maxBarsInTrade = input.int(5, “Max bars in trade (time stop)”, minval = 1)`

`useStopLoss = input.bool(false, “Use stop loss?”)`

`stopLossPct = input.float(2.0, “Stop loss %”, step = 0.1, minval = 0.1)`

`startDate = input.time(timestamp(”2010-01-01T00:00:00”), “Start date”)`

`showClosePnl = input.bool(true, “Show close PnL labels?”)`

`//-------------------------------------------------------------------------`

`// Bollinger Bands`

`//-------------------------------------------------------------------------`

`basis = ta.sma(close, bbLength)`

`dev = ta.stdev(close, bbLength)`

`upper = basis + bbMult * dev`

`lower = basis - bbMult * dev`

`plot(basis, “BB basis”, color = color.orange, display = display.pane + display.price_scale)`

`uPlot = plot(upper, “Upper BB”, color = color.blue, display = display.pane + display.price_scale)`

`lPlot = plot(lower, “Lower BB”, color = color.blue, display = display.pane + display.price_scale)`

`fill(uPlot, lPlot, color = color.new(color.blue, 90))`

`//-------------------------------------------------------------------------`

`// Entry signals (bar N, trades fill on bar N+1 open)`

`//-------------------------------------------------------------------------`

`longSig_close = ta.crossunder(close, lower)`

`shortSig_close = ta.crossover(close, upper)`

`longSig_range = close[1] >= lower[1] and low < lower`

`shortSig_range = close[1] <= upper[1] and high > upper`

`longSig_raw = useCloseCross ? longSig_close : longSig_range`

`shortSig_raw = useCloseCross ? shortSig_close : shortSig_range`

`canTrade = time >= startDate`

`longSig = longSig_raw and canTrade`

`shortSig = shortSig_raw and canTrade`

`//-------------------------------------------------------------------------`

`// Exit signals (MA cross)`

`//-------------------------------------------------------------------------`

`maCrossSig_raw = ta.cross(close, basis)`

`//-------------------------------------------------------------------------`

`// Position state and markers`

`//-------------------------------------------------------------------------`

`inPos = strategy.position_size != 0`

`wasInPos = strategy.position_size[1] != 0`

`showLongSig = longSig and not inPos and not wasInPos`

`showShortSig = shortSig and not inPos and not wasInPos`

`plotshape(showLongSig, title=”Long entry signal”, style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text=”L”, display=display.pane)`

`plotshape(showShortSig, title=”Short entry signal”, style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text=”S”, display=display.pane)`

`//-------------------------------------------------------------------------`

`// Entries`

`//-------------------------------------------------------------------------`

`if not inPos and longSig`

`strategy.entry(”Open long”, strategy.long)`

`if not inPos and shortSig`

`strategy.entry(”Open short”, strategy.short)`

`//-------------------------------------------------------------------------`

`// Time stop`

`//-------------------------------------------------------------------------`

`var int entryBarIndex = na`

`if inPos and not wasInPos`

`entryBarIndex := bar_index`

`if not inPos and wasInPos`

`entryBarIndex := na`

`barsInTrade = inPos and not na(entryBarIndex) ? (bar_index - entryBarIndex + 1) : 0`

`timeExitSig_raw = useTimeStop and inPos and barsInTrade >= maxBarsInTrade`

`//-------------------------------------------------------------------------`

`// Stop loss (price-based)`

`//-------------------------------------------------------------------------`

`entryPriceNow = strategy.position_avg_price`

`stopExitLong_raw = useStopLoss and inPos and strategy.position_size > 0 and low <= entryPriceNow * (1.0 - stopLossPct / 100.0)`

`stopExitShort_raw = useStopLoss and inPos and strategy.position_size < 0 and high >= entryPriceNow * (1.0 + stopLossPct / 100.0)`

`//-------------------------------------------------------------------------`

`// Exit classification and markers`

`//-------------------------------------------------------------------------`

`maExitLong_raw = inPos and strategy.position_size > 0 and maCrossSig_raw`

`maExitShort_raw = inPos and strategy.position_size < 0 and maCrossSig_raw`

`tsExitLong = timeExitSig_raw and strategy.position_size > 0`

`tsExitShort = timeExitSig_raw and strategy.position_size < 0`

`slExitLong = stopExitLong_raw`

`slExitShort = stopExitShort_raw`

`exitSignal_raw = maExitLong_raw or maExitShort_raw or tsExitLong or tsExitShort or slExitLong or slExitShort`

`plotshape(maExitLong_raw, title=”Close (MA) long”, style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text=”C”, display=display.pane)`

`plotshape(maExitShort_raw, title=”Close (MA) short”, style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text=”C”, display=display.pane)`

`plotshape(tsExitLong, title=”Time stop long”, style=shape.triangledown, location=location.abovebar, color=color.orange, size=size.tiny, text=”TS”, display=display.pane)`

`plotshape(tsExitShort, title=”Time stop short”, style=shape.triangleup, location=location.belowbar, color=color.orange, size=size.tiny, text=”TS”, display=display.pane)`

`plotshape(slExitLong, title=”Stop loss long”, style=shape.triangledown, location=location.abovebar, color=color.fuchsia, size=size.tiny, text=”SL”, display=display.pane)`

`plotshape(slExitShort, title=”Stop loss short”, style=shape.triangleup, location=location.belowbar, color=color.fuchsia, size=size.tiny, text=”SL”, display=display.pane)`

`//-------------------------------------------------------------------------`

`// Execute exits`

`//-------------------------------------------------------------------------`

`if exitSignal_raw`

`if strategy.position_size > 0`

`strategy.close(”Open long”, comment=”Close long”)`

`else if strategy.position_size < 0`

`strategy.close(”Open short”, comment=”Close short”)`

`//-------------------------------------------------------------------------`

`// Optional: Close labels with *pre-cost* PnL%`

`//-------------------------------------------------------------------------`

`justClosedLong = (strategy.position_size == 0 and strategy.position_size[1] > 0)`

`justClosedShort = (strategy.position_size == 0 and strategy.position_size[1] < 0)`

`pnlY = ta.lowest(low, 500)`

`if showClosePnl and justClosedLong`

`ep = strategy.position_avg_price[1]`

`xp = open`

`grossPct = (xp / ep - 1.0) * 100.0`

`txt = “Close long\n” + str.tostring(grossPct, “#.##”) + “%”`

`col = grossPct >= 0 ? color.new(color.lime, 0) : color.new(color.red, 0)`

`label.new(bar_index, pnlY, txt, style=label.style_label_down, color=col, textcolor=color.white, yloc=yloc.price)`

`if showClosePnl and justClosedShort`

`ep = strategy.position_avg_price[1]`

`xp = open`

`grossPct = (ep / xp - 1.0) * 100.0`

`txt = “Close short\n” + str.tostring(grossPct, “#.##”) + “%”`

`col = grossPct >= 0 ? color.new(color.lime, 0) : color.new(color.red, 0)`

`label.new(bar_index, pnlY, txt, style=label.style_label_down, color=col, textcolor=color.white, yloc=yloc.price)`

`//-------------------------------------------------------------------------`

`// Running-return state for Sharpe (per-bar returns; Strategy Tester-aligned)`

`//-------------------------------------------------------------------------`

`tfSec = timeframe.in_seconds(timeframe.period)`

`barsPerDay = tfSec > 0 ? (86400.0 / tfSec) : na`

`barsPerYear = 365.0 * barsPerDay`

`var float eqPrev = na`

`var float sumRet = 0.0`

`var float sumSqRet = 0.0`

`var int nRet = 0`

`eqNow = strategy.initial_capital + strategy.netprofit`

`retBar = (na(eqPrev) or eqPrev == 0) ? na : (eqNow / eqPrev - 1.0)`

`if not na(retBar)`

`nRet += 1`

`sumRet += retBar`

`sumSqRet += retBar * retBar`

`eqPrev := eqNow`

`//-------------------------------------------------------------------------`

`// Summary table (Strategy Tester-aligned; quote/denom units only)`

`//-------------------------------------------------------------------------`

`showTable = input.bool(true, “Show summary table?”)`

`var table statsTbl = table.new(position.top_left, 2, 7, border_width=1)`

`if showTable`

`table.clear(statsTbl, 0, 0, 1, 6)`

`initCap = strategy.initial_capital`

`netPnl = strategy.netprofit`

`closed = strategy.closedtrades`

`wins = strategy.wintrades`

`totalPnlPct = initCap != 0 ? (netPnl / initCap) * 100.0 : na`

`winRatePct = closed > 0 ? (wins / closed) * 100.0 : na`

`avgTradePct = (closed > 0 and not na(totalPnlPct)) ? (totalPnlPct / closed) : na`

`meanRet = nRet > 1 ? (sumRet / nRet) : na`

`varRet = nRet > 1 ? (sumSqRet / nRet) - (meanRet * meanRet) : na`

`sdRet = (not na(varRet) and varRet > 0) ? math.sqrt(varRet) : na`

`sharpe = (not na(meanRet) and not na(sdRet) and sdRet != 0 and not na(barsPerYear)) ? (meanRet / sdRet) * math.sqrt(barsPerYear) : na`

`hdrBg = color.new(color.black, 0)`

`rowBg = color.new(color.black, 80)`

`txtC = color.white`

`table.cell(statsTbl, 0, 0, “Metric”, bgcolor=hdrBg, text_color=txtC)`

`table.cell(statsTbl, 1, 0, “Value”, bgcolor=hdrBg, text_color=txtC)`

`table.cell(statsTbl, 0, 1, “Total PnL (%)”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 1, na(totalPnlPct) ? “na” : str.tostring(totalPnlPct, “#.##”) + “%”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 0, 2, “Trades closed”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 2, str.tostring(closed), bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 0, 3, “Win rate (%)”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 3, na(winRatePct) ? “na” : str.tostring(winRatePct, “#.##”) + “%”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 0, 4, “Avg PnL/trade (%)”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 4, na(avgTradePct) ? “na” : str.tostring(avgTradePct, “#.##”) + “%”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 0, 5, “Sharpe ratio (ann.)”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 5, na(sharpe) ? “na” : str.tostring(sharpe, “#.##”), bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 0, 6, “PnL units”, bgcolor=rowBg, text_color=txtC)`

`table.cell(statsTbl, 1, 6, syminfo.currency, bgcolor=rowBg, text_color=txtC)`

`//-------------------------------------------------------------------------`

`// Normalized daily returns (dimensionless, comparable across pairs)`

`//-------------------------------------------------------------------------`

`bool isNewDay = ta.change(time(”D”)) != 0`

`var float eqDayStart = na`

`var float dailyRetNorm = na`

`eqToday = strategy.initial_capital + strategy.netprofit`

`if isNewDay`

`dailyRetNorm := na(eqDayStart) ? na : (eqToday - eqDayStart) / strategy.initial_capital`

`eqDayStart := eqToday`

`// Hidden plot for CSV export`

`plot(dailyRetNorm, title=”DAILY_RET_NORM”, display=display.none)`

`//-------------------------------------------------------------------------`

`// Signal-based alerts – fire on signals (not fills)`

`//-------------------------------------------------------------------------`

`// These booleans mark the bar *where the decision is made* (entry/exit),`

`// not the bar where the order actually fills.`

`newLongSignal = not inPos and longSig`

`newShortSignal = not inPos and shortSig`

`// Use position on previous bar to classify the close side reliably.`

`closeLongSignal = exitSignal_raw and strategy.position_size[1] > 0`

`closeShortSignal = exitSignal_raw and strategy.position_size[1] < 0`

`// Emit alerts once per bar close when signals occur`

`if barstate.isconfirmed`

`if newLongSignal`

`alert(”RJ_TEMU_PAIR_OPEN_LONG {{ticker}} {{interval}}”, alert.freq_once_per_bar_close)`

`if newShortSignal`

`alert(”RJ_TEMU_PAIR_OPEN_SHORT {{ticker}} {{interval}}”, alert.freq_once_per_bar_close)`

`if closeLongSignal`

`alert(”RJ_TEMU_PAIR_CLOSE_LONG {{ticker}} {{interval}}”, alert.freq_once_per_bar_close)`

`if closeShortSignal`

`alert(”RJ_TEMU_PAIR_CLOSE_SHORT {{ticker}} {{interval}}”, alert.freq_once_per_bar_close)`
