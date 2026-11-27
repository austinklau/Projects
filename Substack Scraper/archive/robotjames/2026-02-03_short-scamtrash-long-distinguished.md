---
title: "short scamtrash / long distinguished computer currencies"
subtitle: "a short investigation into crypotrash"
authors: "robot james"
publication: "robotjames"
date: "2026-02-03T04:25:45.333Z"
url: "https://robotjames.substack.com/p/short-scamtrash-long-distinguished"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 1485
---

# short scamtrash / long distinguished computer currencies

*a short investigation into crypotrash*

a good and easy and fairly low turnover trade that works in crypto is:

* shorting scammy trashperps
* longing large cap crypto against it

. . .

this is a bit like the “quality factor” in equities.

but it works better in crypto cos:

* everything is less efficient
* we are blessed with many opportunities to find crimey crap-perps.

. . .

much like the quality factor in equities, there is no precise way to quantify whether something is trash.

and the best approach is to find a whole bunch of proxies and jam ‘em together.

. . .

i’ll give you a quick, dead-simple example:

. . .

here’s one simple trashmetric, derived solely from trading volume.

we calculate the trashmetric over all perps trading on binance at the start of each week.

then we sort them into then buckets

* bucket 1 contains the most trashy stuff
* bucket 10 contains the least trashy stuff

finally, we plot the mean total volatility-adjusted log returns *(from price change + funding)* for each bucket over the following week.

[![](images/0b20ece5f15c49d5.png)](https://substackcdn.com/image/fetch/$s_!gdaj!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff8c03c92-e621-458c-9dc8-ca16e662b457_862x525.png)

we see:

* the trashier the thing, the worse the average returns
* the more distinguished the thing, the better the average returns.

consistent with what we see in stocks, but a little more obvious.

. . .

we can simulate what it would look like to trade naively.

each week we simply wanna be:

* be long the 1/3 of the universe that is least trashy
* be short the 1/3 of the universe that is most trashy

targeting each position to 2 vol (annualised)

[![](images/7a1d32ec32955f9e.png)](https://substackcdn.com/image/fetch/$s_!_I8h!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F70e841f0-a0e8-44df-bb47-8497218ee7e6_772x441.png)

. . .

it’s a very simple strategy that only requires you to trade once a week.

and you can easily improve it, with a little creativity, by adding more ways to estimate trashiness.

think about the kinds of things that would indicate “trashiness”:

* instability of various time series characteristics
* size
* liquidity
* etc.

and jam them all together into a single metric of trashiness to sort by *(or weight positions in proportion to.)*

. . .

you can also improve it by being a little smarter than this about portfolio turnover and trading costs.

. . .

allow me to elaborate on:

* what this simple example is
* how you would trade it
* how to be smart about minimizing trading costs in a very simple way
* how to look for other ways to quantify trashiness to improve the trade.

the main idea here is simple.

**trashy stuff has unstable characteristics.**

perps where the oi, or volume, or funding rate, or whatever, is flying around all over the place are likely trashier than those with more stable time series characteristics.

here, we simply look at the **volatility of changes in traded volume** over the previous week.

that’s literally all it is:

* calculate daily differences in log volume for the previous week:

  + `log(volume x close) - lag(log(volume x close))`
* calculate the standard deviation of log volume differences over the week
* sort all the assets by this metric

. . .

you could do this in excel if you’re a masochist.

or, you could even just do it by eyeballing charts and seeing what has the wiggliest volume if you’re even more of a masochist.

but you should probably write some code to do it for you. (or vibecode it.)

here’s roughly what it would like if you wrote it in pandas, for example:

. . .

> `import numpy as np`
>
> `import pandas as pd`
>
> `# assume you have a data frame (df) with the following columns:[’date’, ‘symbol’, ‘volume’, ‘close’]`
>
> `LOOKBACK = 7`
>
> `# ensure correct sorting`
>
> `df = df.sort_values([”symbol”, “date”]).copy()`
>
> `# 1. calculate log dollar volume`
>
> `df[”log_dvol”] = np.log(df[”volume”] * df[”close”])`
>
> `# 2. calc daily differences in log dollar volume`
>
> `df[”dlog_dvol”] = df.groupby(”symbol”)[”log_dvol”].diff(1)`
>
> `# 3. calc rolling weekly stdev of those differences`
>
> `df[”vol_dlog_dvol_week”] = (`
>
> `df.groupby(”symbol”)[”dlog_dvol”]`
>
> `.rolling(window=LOOKBACK, min_periods=LOOKBACK)`
>
> `.std()`
>
> `.reset_index(level=0, drop=True)`
>
> `)`
>
> `# 4. rank cross-sectionally by date`
>
> `df[”xs_rank”] = (`
>
> `df.groupby(”date”)[”vol_dlog_dvol_week”]`
>
> `.rank(method=”first”, ascending=True)`
>
> `)`

. . .

once you have a way to rank the perps *(or just eyeball for which ones volume looks most stable and most wiggly)* then you need to find a way of making sure

* making sure you’re long the least trashy stuff
* making sure you’re short the most trashy stuff

. . .

here’s the toy strategy i simulated:

[![](images/151f5dc200b09df1.png)](https://substackcdn.com/image/fetch/$s_!v8F0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc773a9d2-3530-442a-aa10-1db2cd8aa30e_730x442.png)

and here’s what that simulated strategy does:

**at the start of the first week:**

* long the 1/3 of the binance perp universe with the lowest volatility of log volume differences
* short the 1/3 with the highest volatility of log volume differences
* size each position to `strategy_equity x (0.2 / 20_day_volatility)`

**at the start of the each subsequent week:**

* take off any positions that no longer appear in the top or bottom 1/3
* add any new positions that have newly appeared in the top or bottom 1/3
* recalculate the target size of all positions: `strategy_equity x (0.2 / 20_day_volatility)`
* if your actual exposure of any position is deviates from your target size by more than +/- 10%, trade to rebalance back to `target_size x (1 +/- 10%)`

. . .

for details on that last point about rebalancing, read this:

. . .

if you try to replicate that, you’re going to be holding a lot of small positions, including a bunch of trash on the short side that is going to be a little time consuming to work into.

with a noisy slow feature like this, you *really do* want to ***diversify as much as you can***, and have a reasonably large number of positions long and short.

and because:

* you’re only trading once a week
* every position you have is going to be small. . .

. . .you can probably get away with trading a large universe of small positions.

maybe not the whole perp universe *(skip the stuff that barely trades at all)*, but close to it.

. . .

the trick is to not be robotic about it.

the simulation is robotic because i wanted to make my life easier. as soon as a perp falls out of the top or bottom 1/3, it’s removed in full and replaced in full with the one that replaced it.

that’s an expensive way of doing things.

it’s quite possible that perp jumps straight back into the top 1/3 in the next week and you’re gonna have to trade back into it.

so trading robotically like that is not really optimal.

instead you want to be:

* gently trading into new positions that come into your criteria
* gently trading out of new positions that fall out of your criteria

for background, read this:

. . .

to keep the example easy, let’s say you have a universe of 3 assets.

when you first rank them by trashiness, they look like this:

A: Least trashy

B: Middle trashy

C: Most trashy

so you:

* buy A to go long
* sell C to go short

. . .

next week, let’s say, it looks like this:

A. Middle trashy

B. Least trashy

C. Most trashy

now it’s obvious you want to keep your short well alone *(C is still the most trashy)* but you might not want to fully replace your long position in A with a long position in B.

instead you start:

* working out of your A short on small orders
* working into a C short on small orders

and maybe you decide that you stop at 50% because, who knows, A might look like the most trashy again next week and you’ll want to trade back into it again.

so, when you do your weekly trading you might end up with positions in all 3 names:

* 50% short A
* 50% short B
* 100% long C

. . .

you don’t have to keep a lot of records to do this.

just compare the exposures you have each week with the ones in the top/bottom third of your universe.

* if you have a position and it’s just outside the top/bottom third, start cutting it gently
* if you have no exposure *(or not full exposure)* to a position that’s in the top/bottom third, start putting it on *(or increasing size in it)*
* if a position you have flips from the top to the bottom third of the universe, you probably want to cut it in full.

. . .

> *you’re slowly trading:*
>
> * ***towards** the positions you like the most, but aren’t full-sized in*
> * ***away from** the positions you have, but don’t like as much.*

. . .

maybe it’ll take you an hour or to a week to:

* work into new positions
* work out of old positions
* add to positions that got too big
* cut positions that got too small

. . .

this is a bit more effort than other trades i’ve shared with you.

but this kind of trading is very doable by hand if you have the time.

in the near future, i’ll share a carry trade i used to do that looks a lot like this.

. . .

i’d recommend that you look for other things that look a bit like this. oi being very volatile, the funding rate being very volatile, sudden spiky moves etc.

you know what scamtrash looks like.

go forth and find trash.

. . .

much love

. . .

beep . . . boop
