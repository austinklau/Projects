---
title: "recreating vix from strips of spx options"
subtitle: "time for something boring but important"
authors: "robot james"
publication: "robotjames"
date: "2026-11-26T02:54:10.719Z"
url: "https://robotjames.substack.com/p/recreating-vix-from-strips-of-spx"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 2534
---

# recreating vix from strips of spx options

*time for something boring but important*

good day!

before i traded crypto, i traded spx volatility and vix derivatives. mostly vix.

despite being a high-profile market, vix derivatives still trade quite inefficiently at times.

allow me to re-use this picture to illustrate why.

[![](images/2c1f72ca116f5f91.png)](https://substackcdn.com/image/fetch/$s_!L0rN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc1e8e0ea-4533-4bba-8b33-12c0d55827e6_1135x841.png)

...

in the previous article, i showed you that, if you want to trade vix, **you need a calendar.**

in fact, we showed that just having a calendar was enough to find edge in vx futures.

[![Image](images/b617cc3363de877b.png "Image")](https://substackcdn.com/image/fetch/$s_!6Wug!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe18518f8-81a5-4ac2-af11-5c687331e023_542x393.png)

. . .

but for anything more complicated, you really **need to understand what the damn thing is.**

we did this handwavingly in the last article - but the only real way to understand it is to recreate it yourself.

that’s what this article is about.

. . .

you know that vix is the 100 x the square root of option implied 30 calendar day spx variance.

***but how is that calculated, and what is the intuition of that calculation?***

. . .

you can find details of the calculation from the cboe docs [here](https://cdn.cboe.com/resources/indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf) and [here](https://cdn.cboe.com/resources/indices/governance/Cboe_Volatility_Index_Mathematics_Methodology.pdf).

but those docs ain’t gonna help you understand the intuition of why.

and the example calculation was wrong, last time i checked.

. . .

so i’m going to explain it simply for you.

it’s not going to lead you to any grand insight about edge. but it’s essential to understand if you’re gonna trade this stuff.

later, we’ll extend this idea to modelling vx futures, which will lead to some edge. but that’s for another time.

we shall walk before we run.

a colab notebook containing the full calculation is available here: <https://colab.research.google.com/drive/1fiRCTmFAh1xdhK9MbAAbbgokGqI8zuNU?usp=sharing>

. . .

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

## the short version of the vix calculation

at a high-level, the vix calculation is this:

* take a broad strip of spx option quotes, expiring closest to 30 calendar days away (puts below the market, calls above)

  + turn each of those prices into a tiny piece of **implied variance**
  + add the pieces up
* take the strip of spx option quotes next closest to 30 calendar days away and repeat the above.
* blend the two expiry dates so the answer is exactly 30 calendar days long
* take the square root and multiply by 100.

![](images/d40b629b9a745971.png)

. . .

that’s it.

the rest of the article is just us being careful and explicit about each box, and understanding the intuition of why it works.

. . .

## step 1 - identify the option expirations we need

ordinary spot vix is trying to describe the next 30 calendar days.

that means exactly 30 calendar days, **measured in minutes.**

you’re really really unlikely to find a listed option expiring at exactly the right moment.

so vix finds one valid expiry **before** the 30-day target and one valid **expiry** after it, calculates a variance number from each strip, and then blends the two numbers.

. . .

**lets take vix on 21 october 2024 at 15:15 central time as our example.**

first, we need to find our exact 30 calendar target.

that’s 43,200 minutes away: 20th november 15:15 central time.

. . .

second, we need to find the two closest **eligible** spx option expiries that straddle the 30 calendar day point.

> ***which spx options are eligible?***

standard monthly morning-expiring spx options and friday afternoon-expiring spxw weekly options.

*(weeklies are not used if they share the standard monthly expiration date)*

. . .

the closest expiration date before our target is 15 november. there’s a monthly spx expiration on that morning at 8:30ct, 35,595 minutes away. *(we don’t count the afternoon spxw expiration, even tho it’s closer.)*

the closest expiration after our target is the friday 22 november weekly spxw expiration at 15:00ct, 46,065 minutes away.

here’s the timeline:

![](images/e5ea6e7d49b1cfd0.png)

and a summary:

![](images/58620b12eae5c8e1.png)

. . .

## step 2 - some annoying interest rate interpolation

the time value of money is important when we’re looking at things that happen in the future.

money today is worth more to us than money in the future - cos we can earn interest on it.

so we’re going to need to do some discounting in our calculation.

the cboe vix methodology has a specific and slightly annoying way of doing this.

it’s boring, and not that important honestly, but you gotta know about it.

the calculation uses the us treasury cmt curve - which you can find [here](https://home.treasury.gov/system/files/276/yield-curve-rates-1990-2024.csv):

![](images/b22d4ffe8c85128e.png)

. . .

for our monday example, the last treasury curve that was known was friday 18 oct 2024.

cboe measures the curve maturity from that curve date to each of our expiry dates:

* 28 days for the near term
* 35 days for the next term.

it doesn’t care about minutes. everything is done in integer days from the last available treasury curve date.

so there are two different time measurements in the vix calculation, for different jobs.

which is kinda annoying. but it is what cboe says it is.

[![](images/c9f683c0713ed1d2.png)](https://substackcdn.com/image/fetch/$s_!wd8Z!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1b319f96-f588-4132-b8c2-2f9036f87875_791x256.png)

. . .

so, if we looked up the treasury cmt rates on monday 21 october, it would have looked like this:

![](images/899bad6135e74738.png)

*(if treasury reports a 4 month point, we ignore it)*

. . .

treasury only gives us rates at certain points, not every possible expiry date. it gives us a 30 day rate and a 60 day rate, but doesn’t give us the 28 and 35 day rates we need.

so cboe draws a smooth curve through the rates. this is **interpolation** - a way of reading between the published rates.

for each gap between the two treasury maturities:

```
 Sᵢ(d) = aᵢ + bᵢ(d − dᵢ) + cᵢ(d − dᵢ)² + qᵢ(d − dᵢ)³
```

this is called a **cubic spline**. it’s just a smooth curve between two points.

it ends up looking like this.

[![](images/24011c2baf719660.png)](https://substackcdn.com/image/fetch/$s_!Jm_m!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe337d751-94ac-40fb-b818-19ee208ab456_813x348.png)

cboe clamps the spline to a permitted corridor to stop the spline being kinky.

that’s not enormously interesting so i won’t explain it here. it’s implemented in the example notebook.

. . .

> ***but wait! how could that spline extend before 30 days*** **when we don’t have an observation before that?**

we extend the 30 to 60 curve backwards in time and then clamp it to a corridor based on later yields that are higher or lower than the 1-month yield, or the 1 month yield itself if there aren’t any in one direction *(the usual case.)*

![](images/1209a1237c33f1e9.png)

again this isn’t enormously interesting. it’s implemented in the notebook.

**the only thing you need to do is we put smooth lines through th se treasury curve and read off the rate for the appropriate terms.**

. . .

the spline and bounds give a **bond-equivalent yield**, or bey.

that is the treasury’s quote convention. it’s a nominal annual rate written as two six-month compounding period.

for the vix formula we need a continuously compounded rate.

**for the near-term horizon:**

```
BEY = 4.926667% = 0.0492666667 
APY = (1 + BEY / 2)² − 1 = (1 + 0.0492666667 / 2)² − 1 = 4.987347% 
R = ln(1 + APY) = 2 × ln(1 + BEY / 2) = 4.866965%
```

![](images/f277b9fd44234d1b.png)

**for the next-term horizon:**

```
BEY = 4.902726% = 0.0490272585 
APY = (1 + BEY / 2)² − 1 = (1 + 0.0490272585 / 2)² − 1 = 4.962818% 
R = ln(1 + APY) = 2 × ln(1 + BEY / 2) = 4.843598%
```

![](images/2a318b77d2324c9d.png)

we’ll need these two R numbers shortly for our option-implied forward calculation and the variance calculation for each option strip.

but first. . .

## step 3 - choose the strikes for each expiry

we do the following bit twice: once for the near expiry and once for the next expiry.

we want to select:

* calls at strikes above the spx forward price
* puts at strikes below the spx forward price.

> ***cool. but what’s the spx forward price mean?***

the spx forward price is an spx level specific to an expiry date.

it answers:

***“what delivery level can we agree today for spx exposure at this expiry, such that the contract is worth zero when we enter it?***“

it’s today’s spx level, **carried forward** to the expiry date. we add the cost of financing the stocks in the index and subtract the dividends received from the stocks.

```
with known cash dividends: F₀,T = (S₀ − PV₀[dividends paid before T]) × e^(r×T) 

if dividends are represented by a continuous yield q: F₀,T = S₀ × e^((r − q)×T)
```

* `F` is the spx forward price
* `S₀` is cash SPX now.
* `r` is the financing rate for the horizon.

financing pushes the forward price **up** cos cash tied up in the stocks could otherwise earn interest *(or, equivalently, a borrowed purchase costs interest.)*

dividends push the forward price **down** cos the stock owner collects them before expiry.

. . .

[![](images/56fc9e58a0eac36e.png)](https://substackcdn.com/image/fetch/$s_!lSil!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F34162633-2a2d-48b4-b1a3-692150e590b1_806x491.png)

. . .

we don’t have to do this ourselves!

we can infer it from options prices, which automatically include the funding and dividend economics.

we take a call and a put with the same strike on the expiration we care about.

if we buy the call and sell the put, at expiry, their payoff is a straight line.

[![](images/b38101485fa93d68.png)](https://substackcdn.com/image/fetch/$s_!QTdC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2f7bbe38-0c4d-4668-a0ff-b223cf139e72_823x442.png)

this has the same payoff as a forward struck at k.

so the price of the combo tell us where the fair forward k should be.

```
C − P = e^(−R×T) × (F − K) 
F = K + e^(R×T) × (C − P)
```

the option prices do all the work for us. we don’t need to make a dividend forecast. the option market does it all for us.

. . .

here’s exactly how we do it:

* for each listed strike with a valid non-crossed call and put quote, calculate the both bid/ask midpoints
* calculate the absolute gap between them: |call\_mid - put\_mid|
* choose the pair with the smallest gap

  + if there is a tie, use the lower strike
* call that selected strike K\*, then use the put call parity to calculate F using the equation above
* after that, find K0, the highest listed strike at of below K.

> ***why look for the smallest gap?***

cos at the true forward, the call and put are worth the same.

in reality they will never match perfectly, so we take the closest available pair. K\* is a practical forward-atm proxy.

[![](images/5cabea5cd92e67ab.png)](https://substackcdn.com/image/fetch/$s_!NGDR!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Febeb05d0-26f5-4f08-bdb9-a2650ebc1781_809x451.png)

![](images/e55368b1836eca1f.png)

. . .

the actual calcs for this example:

```
near: F = 5,875 + 1.0033014733 × (89.45 − 89.60) = 5,875 − 0.1505 = 5,874.8495 
next: F = 5,880 + 1.0042540831 × (99.55 − 100.75) = 5,880 − 1.2051 = 5,878.7949
```

in both rows, the put is more expensive than the call at K\*. so C-P is negative and the option-implied forward F ends up a bit below K\*.

. . .

now we can select the options we care about.

we pick:

* calls and puts at K0
* puts below K0
* calls above K0.

. . .

we walk away from K0 one strike at a time in both directions.

the strikes we include in the calculation must have a non-zero bid and ask.

* if one side is zero, that strike is skipped.
* after two consecutive zero-sided strikes, we give up and don’t look any further out.

. . .

## step 4 - turn each strip into implied variance

this is the important bit.

each option contributes a little bit to the implied variance calculation.

handwavingly, each options contribution is:

* its midpoint price
* multiplied by how much strike space it represents
* divided by the square of the strike.

add this up over all our options and we get implied variance.

. . .

> ***but why? wtf does that represent?!***

well. . . we want a portfolio of options that has exposure to **variance**.

a single option does not pay variance.

a single option has a kinky linear payoff:

* a call pays nothing below its strike, then pays one point for each index point move above it
* a put pays nothing above its strike, then pays one point for each index point move below it

**put a bunch of differently struck options together, in different weights, and we can basically make any weird payoff we like.**

. . .

we don’t want something weird.

**we want a log-shaped payoff.**

specifically we want:

```
g(Sₜ) = 2 × [ Sₜ / 100 − 1 − ln(Sₜ / 100) ]
```

here st is the index at expiry.

this curve is zero at 100 and bends upwards on either side.

near 100, if the market moves by a fraction x, it is approximately x2

* a 1% move gives roughly 0.0001
* a 2% move gives roughly 0.0004

. . .

lemme show you what doesn’t work first.

if we held each of those options in equal quantity, then we make a portfolio whose payoff is proportional to the number of points spx moves.

that ain’t what we want.

we want a variance-replicating log shaped payoff. so we need more curvature at lower levels.

this means we need to weight the lower strike options higher, so that their **payoff bends more sharply at lower index levels.**

. . .

the log payoff curve’s second derivative *(a measure of how quickly it gets bendier)* is 2 / S2

to build that bend out of options, we need to buy 2 / K2 options, struck at every possible price point.

because strikes are discrete, we need to buy 2 ΔK / S2 options at each strike, whereΔK is the amount of strike space represented by an option *(half the distance between the strikes immediately above and below the strike.)*

*. . .*

this animation shows how weighting the options in the strip in inverse proportion to the square of their strike achieves the log shaped payoff we are after.

> ***is this really sensitive to changes in implied variance?***

yeah.

the 1/K2 weighted portfolio has flat sensitivity to changes in implied variance at a wide range of index prices. which is exactly what we want.

[![](images/15aee866122c7903.png)](https://substackcdn.com/image/fetch/$s_!Uhbx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8a368b02-0e7a-4f34-a0a3-9a21368d8316_804x470.png)

*(it fecks out on the tails cos our example has no strikes beyond 70 and 130)*

. . .

so now we know how to weight the options to get our implied variance.

in the real calculation, strikes are unevenly spaced, rates are not zero and the forward sits between listed strikes.

so we need to do some discounting and the final forward correction.

the full calculation is:

```
σ² = (2/T) × Σ [ ΔKᵢ / Kᵢ² × e^(R×T) × Q(Kᵢ) ] − (1/T) × (F/K0 − 1)²
```

the final forward correction is tiny.

*it just tidies up the fact that exchange-listed strikes come in discrete jumps, rather than being perfectly continuous.*

*. . .*

we do this for both our expiries.

. . .

## step 5 - combine our two variances into 30 calendar day variance

now we have two annualised variance answers.

we need to get a 30 day estimate out of these.

![](images/d54f764fb39fbf12.png)

```
W₃₀ = 0.2736389685 × 0.0022388657 + 0.7263610315 × 0.0029806221 = 0.0027776487 
30-day annualised variance = W₃₀ × 525,600 / 43,200 = 0.0337947257
```

[![](images/cf25655e93256bcc.png)](https://substackcdn.com/image/fetch/$s_!RO7Y!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa16d0435-d501-48a4-b94e-34d9917a743d_801x525.png)

. . .

then we convert this to a vix like value by taking the square root *(to convert to a volatility-like number)* and multiplying by 100.

```
VIX-like value = 100 × √0.0337947257 = 18.3833418
```

. . .

> ***did we get the same number as cboe released on 21 october 2024 15:15?***

yeah pretty close.

cboe’s published number was 18.37.

. . .

> ***why’s it slightly different?***

* cboe uses c1-only quotes. we used opra nnbo
* some of the quotes we used would have been stale
* we haven’t completely applied all cboe’s quote and index-level filtering.

. . .

## calculation notebook

<https://colab.research.google.com/drive/1fiRCTmFAh1xdhK9MbAAbbgokGqI8zuNU?usp=sharing>

. . .

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

if you’ve followed this, you should understand intuitively how the vix calculation works and understand all the wrinkles.

you’re not really going to get any edge insight out of this. but it’s essential to know if you’re going to trade vix derivatives.

. . .

in a later post, we’ll model vx futures.

there is some edge to be had in doing that.

. . .

hope you learned something if you got down here!

. . .

much love

beep. . . boop
