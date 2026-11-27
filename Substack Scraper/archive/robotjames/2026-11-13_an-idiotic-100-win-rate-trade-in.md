---
title: "an idiotic 100% win rate trade in vix futures spreads"
subtitle: "exploiting spx / vix calendar wrinkles with vx futures spreads"
authors: "robot james"
publication: "robotjames"
date: "2026-11-13T12:51:30.797Z"
url: "https://robotjames.substack.com/p/an-idiotic-100-win-rate-trade-in"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 4991
---

# an idiotic 100% win rate trade in vix futures spreads

*exploiting spx / vix calendar wrinkles with vx futures spreads*

hi friends,

in a precious article, i showed you a really stupid crypto trade.

the whole source of edge was that dumb crypto traders can’t understand how a rolling pnl calculation works.

. . .

### **vix traders are also stupid.**

*(we’ve discussed this before!)*

[![](images/2c1f72ca116f5f91.png)](https://substackcdn.com/image/fetch/$s_!L0rN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc1e8e0ea-4533-4bba-8b33-12c0d55827e6_1135x841.png)

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

**i’m going to show you a trade in vix futures and options that works because vix traders can’t count days.**

it only presents itself once a year at most - but would have made you money every single time you did it.

it’s also an excuse to teach you some things about vix, if you care.

here’s the simple version of the trade that i’m going to show you first - this just trades single a single vx futures 1 lot.

[![](images/3626e7738cba00a0.png)](https://substackcdn.com/image/fetch/$s_!kwOx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1ca27a0c-2ab6-457f-a423-be8520d4113f_694x398.png)

. . .

then i’ll show you how you can use:

* futures spreads to better isolate the effect and reduce your short volatility exposure
* out-of-the money vix call options to hedge against the risk of volmaggedon style blow ups.

[![](images/6d966845784589fe.png)](https://substackcdn.com/image/fetch/$s_!_C9q!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fac83245d-1af8-4628-83ec-fc21ac14bd12_542x393.png)

and i’ll give you all the trades you need to be make to exploit it, all the way out to 2040 *(or whenever it stops working cos, err, i just wrote about it.)*

lesssgo. . .

. . .

## **vix futures are not difficult to understand, but they are** ***complicated*****.**

so i’m going to have to go through a little theory. i’ll try to keep it light.

*if you already know this stuff, just scroll to the end for the trade.*

. . .

## what is vix?

handwavingly, it’s the option markets view on how volatile spx is going to be over the next 30 calendar days.

slightly more accurately, it’s the square root of expected spx return variance over the next 30 calendar days, interpolated from two strips of spx options quotes.

> **for these purposes, all you need to know is the the “30 calendar days” bit.**

. . .

## calendar effects in volatility and vix

volatility is basically the wiggliness of market moves.

and we need **time** for the market to move.

we can only estimate or forecast volatility over a certain **time horizon.**

if you plotted monthly realized “close-to-close” volatility of spy each month, you might expect that line represents the same thing all the time and is always comparable.

but it ain’t.

> ***why?***

* the market can’t move when it’s closed for the weekend

  + *and the move from the friday close to the monday open is typically far smaller than two days of regular weekday trading*
* weeks don’t fit cleanly into months, so a given month can have:

  + more or weekend closes in it, depending on what day of the month starts and ends
  + more of some weekdays than others in it, and some days of the week are expected to be more volatile than others
* and some months have trading holidays in them.

. . .

for example, **october 2024 contained 23 trading sessions** because:

* the month started and ended on a market open day so there were only 8 weekend days in the month
* there was no weekday market closure.

[![](images/350c1036e9a43b49.png)](https://substackcdn.com/image/fetch/$s_!_KNd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd2e00dac-94a0-4571-92ed-14cdc7fab820_420x457.png)

. . .

but **june 2024 only contained 19 trading sessions** because:

* the month started and ended on a market closed day so there were 10 weekend days in the month

there market was closed on the 19th for the “juneteenth” holiday.

[![](images/0ff86129093e0497.png)](https://substackcdn.com/image/fetch/$s_!OYkB!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6c85a08f-3801-4567-841b-686096a33035_414x458.png)

**if you want to trade volatility you need a calendar.**

. . .

## the vix index also shows predictable calendar effects

vix also shows predictable calendar effects.

cboe publishes vix during regular equity trading hours through to 4:15pm et.

there is no daily “settlement” value but the 4:15 end-of-session index value is popularly taken as an informal daily close.

the index itself is calculated as 100 x the square root of the annualised implied variance of spx over the next **30 calendar days** (43,200 minutes)

. . .

> *there’s very very very rarely an option expiry exactly 43,200 minutes away so it’s interpolated from two expiries straddling the 43,200 minute target.*
>
> *(i think the only exception is if there’s an eligible pm-settled friday spxw expiry. i know you don’t care, but i do.)*

. . .

because it’s a forward-looking **calendar** days window, the number of trading sessions inside the window changes with weekends, trading holidays, and weekday alignment.

here’s an animation to show you what i mean.

. . .

*see how the number of trading days in the 30 calendar day window changes as it starts or ends on a weekend?*

*see how the number of trading days in the window changes as holidays enter and exit the window?*

*see how the index becomes biased lower in december, when there are 3 market holidays in the window?*

*. . .*

* when there are more trading days in the forward-looking window, the vix index is biased upwards
* when there are fewer trading days in the forward-looking window, the vix index is biased downwards.

. . .

**that’s all you need to know about this for now. it gets interesting when we think about vix futures.**

. . .

## vix future prices do not show seasonality effects but the index they expire to does

you can’t trade vix. it’s just a number. it’s just an index.

**but you** ***can*** **trade** ***vix futures*****.**

i’m gonna assume you know roughly what a futures contract is. (ask claude if you don’t.)

but i really have to fill in you in on some important details about vix futures in particular.

> *if you already know this, skip ahead please. there’s not a lot i can do to stop this from being boring, unfortunately.*

. . .

let’s go through an example.

the vx/z6 contract was listed the cboe futures exchange (cfe) on monday 23rd march 2026.

here’s what that weird code means.

* vx means it’s cboe’s standard monthly vix future contract
* z means its the decemeer vx settlement month *(in futures month codes)*
* 6 means 2026 settlement
* so it’s the vx contract that settles in dec 2026.

![](images/2d9c06c8acdf7c14.png)

*the month codes can be confusing at first. here’s how you decode them:*

[![](images/7e31cbaacddb8929.png)](https://substackcdn.com/image/fetch/$s_!vWSt!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2fb296b5-8a85-4440-bf02-7dba69817d6d_1672x941.png)

. . .

vx/z6 is the december 2026 monthly vx future.

**that doesn’t mean it’s a bet on december 2026 spx vol. it ain’t.**

. . .

when a monthly vx future expires, it cash-settles to a **special opening quotation** of vix, called the **soq.**

this isn’t the number you see when you chart the vix index in the morning *(though it’s very close.)*

it’s a special one-off settlement calculation that happens especially for vx futures and option settlement. *(it’s published under the ticker vro.)*

cboe takes opening prices from a fixed strip of standard monthly morning-settled spx options *(many strikes, but all on the standard monthly spx expiration date 30 calendar days later)* in a special opening auction.

the vix formula then turns those option prices into an annualised volatile number:

> *100 x the square root of option implied variance.*

it’s the same calculation as we discussed above. the only difference is it’s calculated from special opening auction prices of a single strip of options on one expiration.

. . .

normally, vx futures are set up to settle exactly 30 calendar days *(43,200 minutes)* before the monthly friday morning spx option settlements.

**normally, vx settles on a wednesday morning, exactly 30 calendar days before the standard monthly spx options settle on the morning of the third friday of the following month.**

but there are always exceptions to everything.

**if you want to trade volatility you need to be creepily intimate with the trading calendar and any events.**

. . .

> ***a quick aside about vx and spx options settlement***
>
> *if either the normal vx settlement wednesday or the corresponding spx settlement friday is a cboe trading holiday, the dates move earlier.*
>
> *if the spx settlement is pulled forwards to thursday, then the vx future settlement is pulled forward to tuesday morning, preserving the “exactly 30 calendar day” forward variance window.*
>
> ***but spx won’t budge for vx.***
>
> *so, if the wednesday vx settlement falls on a cboe trading holiday:*
>
> * *the vx settlement gets pulled forward to tuesday morning*
> * *the spx options settlement doesn’t budge (stays on the third friday of the month)*
> * *the forward variance window becomes 31 calendar days.*
>
> *the june 2024 “juneteenth” holiday fell on the ideal wednesday settlement date for the vx/m4 contract, so settlement got moved forward to tuesday morning.*
>
> *more things can happen in a 31 calendar day window than a 30 calendar day one (even if the market is closed on the extra day) so this should bias the fair price of that contract slightly higher than normal.*
>
> *that contract is the only historical example of this.*
>
> ***you don’t have to worry about seeing this again until 2030, when the vx/m0 contract settlement will be pulled forward to tue 18 jun 2030.***

. . .

here's a calendar of the relevant events for the vx/z6 (dec 2026 vx) contract:

[![](images/906308164929bcf7.png)](https://substackcdn.com/image/fetch/$s_!O983!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1cc40128-d03a-4f19-8653-41296613bc5c_1026x565.png)

[![](images/8cf7b075735bcb6b.png)](https://substackcdn.com/image/fetch/$s_!Fi_w!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd02d3543-dac4-4cc5-90b2-53045c567cb7_1052x620.png)

* the vx/z6 contract settles in the morning of 16 november 2026
* the next standard monthly SPX settlement is friday 15 january 2027.
* there are exactly 30 calendar days between the morning vx settlement on 16 dec 2026 and the standard monthly spx options settlement on the morning of 15 jan 2027
* the final soq settlement value for vx/z6 will be calculated on the morning of 16 nov 2026, from the opening auction prices of options whose expiry is 15 jan 2027.

. . .

**so vx/z6 (dec 2026 vx) is not primarily a bet on spx volatility in december 2026!**

it’s a bet on what the option market’s implied view of spx volatility ***will be*** over the window from 16 december 2026 to 15 january 2027.

**it’s as much about january 2027 vol as it is about december 2026 vol.**

. . .

the vx/z6 contract was listed on the cboe futures exchange (cfe) on 23rd march 2026.

at that time the vix index was 26.15

the zx/z6 contract settled on its first day of trading at 23.68.

[![](images/3060dbf33f68f2cf.png)](https://substackcdn.com/image/fetch/$s_!40V1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4f112364-31cb-4f9f-a7aa-7fc83b6c413f_788x477.png)

> ***why the difference?***

mostly because of the iran/energy shock.

the iran war and general feckery surrounding middle eastern energy supplies had driven oil higher, made everyone worry about inflation. this had made people less confident that the fed was gonna ease.

the vix index prices volatility over the immediate next 30 calendar days - the part most sensitive to “what happens tonight and next week”

the later contracts are pricing **forward starting volatility.**

vx/z6 is pricing *“what is vix itself going to be on december 2026?”*

or *“what is spx vol gonna be in the last half of december and first half of the following january?”*.

you can see that here:

[![](images/c914d735412f37ca.png)](https://substackcdn.com/image/fetch/$s_!7h4f!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffdca622f-beca-4f22-8965-2d4a07aa7706_795x628.png)

vx/z6 is only sensitive to vol expectations between 16 dec - 15 jan.

it has no exposure at all to volatility over. 8 months prior to december 2026.

the important part thing to understand is that **vx futures are bets on forward-starting spx variance.**

what happens in the 8 months before the 16th dec vx/z6 settlement of vx/z6 on 16 dec is irrelevant to vx/z6, except to the extent it informs what volatility expectations might be ***on***16 dec**.**

8 months is a long time in the markets. that’s a lot of time for things to sort themselves out.

and they did indeed sort themselves out.

.

vx futures are bets on what the market expectation for 30 calendar day spx variance **will be** on the settlement day of the contract.

that’s the crucial thing.

**when you’re trading a vix future you’re only betting on what market expectations of spx variance will be in the 30 calendar days after that contract settles**

. . .

so now you understand that a vx future is sensitive only sensitive to forward starting spx variance expectations in the 30 calendar days following its settlement, **we can think about the weird calendar kinks that might result in the market mispricing the futures during their lifecycle.**

we need to look back at each individual vx contract that has been listed and isolate the 30 calendar day forward period following its settlement *(31 calendar days in the case of vx/m4.)*

and look for anomalies.

. . .

the first obvious thing is that, just like with calendar months, the 30 calendar day forward period can have a different number of trading days in it.

. . .

**vx/f4 (jan 2024) had 22 trading days in its forward window**

[![](images/23857c5e1ef13013.png)](https://substackcdn.com/image/fetch/$s_!t64c!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F64a0a624-06b5-49f9-bc46-570efdd0afab_516x580.png)

the only non-trading days were the 4 weekends.

*note: the settlement is on friday morning so the last (purple) day doesn’t count.*

. . .

**vx/k4 (mar 2024) had 21 trading days in its forward window**

[![](images/ace80de6971d95d8.png)](https://substackcdn.com/image/fetch/$s_!EB79!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F69ab514d-c2b3-466c-93f0-ba13debc901e_546x577.png)

non-trading days included:

* 4 weekends
* the good friday holiday

. . .

**vx/z0 (dec 2010) had 20 trading days in its forward window**

[![](images/b3cc5f01219d82a0.png)](https://substackcdn.com/image/fetch/$s_!UkGA!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa0327129-83a8-4304-b419-31d239f6cdf9_539x673.png)

non-trading days included:

* 4 weekends
* christmas day holiday
* martin luther king jr day in january

new year’s day fell on saturday this year so it wasn’t a market holiday.

. . .

**vx/z3 (dec 2023) had only 19 trading days in its forward window**

[![](images/74e0b4023a54eb41.png)](https://substackcdn.com/image/fetch/$s_!lyIW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6d1a04ee-c6cf-400d-9f5b-d1556269667a_543x740.png)

this is what happens when all three dec/jan holidays are observed on a weekday.

non-trading days included:

* 4 weekends
* christmas day holiday
* new year’s eve holiday in january
* martin luther king jr day in january

. . .

**vx/z6 (dec 2006) had only 18 trading days in its forward window!**

[![](images/fbd5ce08fda58279.png)](https://substackcdn.com/image/fetch/$s_!KP0y!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fde91c282-cc31-4670-8395-6f8165638ee8_535x726.png)

this was a unique situation *(which is likely to reoccur again sometime.)*

on 27 dec 2026 bush announced ford’s death. the day later a day of mourning was announced for 2nd jan.

this happened after the vx/z6 settlement had happened - so the market couldn’t possibly have taken this into account.

**for the purposes of pricing vx/z6 we should consider the vz/z6 (dec 2006) forward window to have had 19 trading days in it.**

. . .

most forward periods following vx settlement had 22, 21 or 20 trading days in them.

but 8of them had only 19 trading days.

[![](images/d1e832971fc06181.png)](https://substackcdn.com/image/fetch/$s_!as0F!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe6da1a9d-395c-4660-ba41-24462ee0e495_765x402.png)

these are all december expiring vx contracts, and this occurs when all three dec/jan holidays are observed.

. . .

as traders, when we see an extreme situation, we should ask ourselves:

> ***does the market price this correctly?***

most vix traders are morons.

and many traders have no idea how vx futures really work, or aren’t autistic enough to keep track of a good calendar.

it’s not unreasonable to think that the market might overlook the fact that there are 3 trading holidays in the 30 days following vx settlement.

it’s possible that vx/z contracts with only 19 trading sessions, they tend to trade rich.

to look at this we can aggregate prices from contracts, and see whether those z contracts tended to trade richer than other contracts vs their terminal settlement value.

here’s a visualization that’s useful for doing this kind of work.

we:

* get all historic vx futures contracts daily settlement values
* for each contract, for every day:

  + calculate the days until final settlement
  + look forward and calculate the premium (in %) that the vx future is trading against its final settlement value
* separate the vx contracts into two groups:

  + 19 trading days in the forward window
  + >= 20 trading days in the forward window
* for each group, aggregate all contracts by the number of weeks to final settlement
* plot the average premium that the contracts traded over the final settlement value of that contract by the number of weeks to expiration.

> *we aggregate into weeks, rather than days, because the fact that vx futures can settle on tuesday sometimes means we have very few observations on some days.*

[![](images/ad5cea3b9ccadafb.png)](https://substackcdn.com/image/fetch/$s_!c-eJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3a92302b-2c8d-464b-9c15-32f555a5d678_777x593.png)

**we see significantly more decay in the z contracts with only 19 trading days in their forward window (orange line) vs the average vx contract (blue line.)**

/

. . .

the picture becomes even more clear when we just isolate the z (december) contracts.

[![](images/5e90a27ff87c6212.png)](https://substackcdn.com/image/fetch/$s_!4Ljm!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1a1d45d0-e7c7-41ad-9a03-e086a70c5605_818x593.png)

again, we see significantly more decay in the z contracts with only 19 trading days in their forward window (orange line) vs the average vx/z contract (blue line.)

. . .

**it’s not a lot of observations - but there’s good evidence that the vx/z contract tends to trade rich before settlement when all three dec/jan trading holidays fall on a weekday.**

**and it makes sense too, if we’re willing to believe the tourists and macro traders that trade vix are a little slow.**

. . .

before we get onto the trade, there’s a few lessons here:

if you want to trade volatility you absolutely need to:

* **understand the derivative contracts and what they are sensitive to**
* **have a trading calendar** so you know what time period they are sensitive to and what events are expected during that period
* **understand what periods of the calendar are more or less volatile than others**.

and in certain edge cases *(3 trading holidays in a single 30 calendar day window)* there can be edge to be had in understanding the contracts and the calendar better than most market participants.

but only in a shitty market like vix.

. . .

## now, how do we exploit this?

well, what do we know?

we know:

* vx futures usually trade rich *(cos shorting them is scary and being long is comfy)*
* vx/z tends to trade ***especially*** rich on years when there are 3 trading holidays in dec/jan - because people are dumb.

**so the easy obvious trade is just:**

* **when there are 3 trading holidays in december and jan:**

  + **sell vx/z around 60 days to final settlement**
  + **hold the short until it settles.**

[![](images/3626e7738cba00a0.png)](https://substackcdn.com/image/fetch/$s_!kwOx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1ca27a0c-2ab6-457f-a423-be8520d4113f_694x398.png)

. . .

that’s nice and simple.

**and every historical trade would have been a winner.**

BUT:

* we haven’t really isolated the “z is expensive” effect

  + *it’s mostly a short volatility bet with a bit more wiggle room than usual*
* there were no serious vol blowups in the historical sample

  + these would kill the short vx/z position if they occurred - and, eventually, one will.

. . .

we can do something about both of these things.

. . .

over the next few weeks, i’ll be sharing the following trades:

* basket trades in leveraged etfs and commodity futures
* a relative value volatility trade within stock sectors
* vix trades (including the tools i used to used to trade vix)
* simple systematic crypto trades
* in-game sports betting

. . .

**you can get 30% off an annual subscription [here](https://robotjames.substack.com/vixoffer):**

[30% off an annual subscription](https://robotjames.substack.com/vixoffer)

. . .

next we’ll talk about how we make this a better, more robust trade, which better isolates the z contract overpricing, reduces our short volatility exposure, and hedges against volatility blow-ups. . .

. . .

ideally, we don’t want this trade to be just another way to be short volatility.

you can be short volatility anytime you want. you don’t need to

we ideally want to isolate the effect we are trying to trade: the “z is too rich” effect.

the cleanest way to do this is with a fly.

if we think z is expensive, we can:

* short 2 vx/z (december) contracts
* long 1 vx/x (november) contract
* long 1 vx/f (january) contract

[![](images/b2a1990dbd251032.png)](https://substackcdn.com/image/fetch/$s_!1NK_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4a529be4-8cf5-48cd-afe2-b93a6c31b0b8_547x256.png)

in this way, we remove most of the pure volatility exposure, and isolate the effect of the z contract being rich compared to its neighbor contracts.

. . .

the problem with this structure is that the front vx/f contract is going to expire about a month before we want to take the trade off.

so we would need to switch the trade to a calendar trade just before the vx/x (november) contract settles, by buying one more vx/f conract.

this makes the structure look like this:

* short 2 vx/z (december) contracts
* long 2 vx/f (january) contracts

  [![](images/0498fe3fee906f04.png)](https://substackcdn.com/image/fetch/$s_!eGiQ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb6040c65-df2f-43fb-8478-a0df747b527e_586x345.png)

. . .

**you can do that if you want, but i think it’s simpler and easier to use the calendar for the whole trade.**

you still reduce your short vol exposure and isolate the exposure to z being overpriced, just not as much as with the fly.

the trade would look like this:

* around 60 days before settlement of the vx/z contract, sell vx/z and buy vx/f in equal contract units
* let vx/z settle, then close vx/f in the market.

[![](images/988578a37c15874c.png)](https://substackcdn.com/image/fetch/$s_!oLYA!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faca607de-2834-4c30-9d9f-682cf828d542_702x404.png)

*in this simulation, i’ve assumed that vx/f is taken off at the close of the day, but you should sell it whenever you can,*

. . .

## what happens in a volatility blow up though?!

the long vx calendar is still a net short volatility position.

**we didn’t get hurt in the backtest, but it’s only a matter of time...**

a quick volmageddon type incident is still going to cause you pain.

think of the calendar as a relative value trade:

* you are short the unusually rich december vx/z contract
* you are long the *(prob fairly priced)* jan vx/f contract
* you profit if the front vx/z contract becomes less rich relative to the vx/f contract behind it.

your danger is a real market panic.

in a volatility shock, the front vx/z contract can jump much faster than the back vx/f contract. and your short vx/z leg can lose a far more than the pnl you expect from the calendar normalising.

. . .

**that’s why i think it can be worth adding out-of-the-money vix calls on the same expiry as vx/z.**

you’ll give up some pnl in good times. but it can save your ass if the shtf.

you don’t have to hedge ofc. i didn’t when i traded this - but i was trading actively and in front of the screen all day.

if you’re not, it can be worth doing.

. . .

**this is going to cost you, of course. hedges are useful, so they’re expensive.**

so you don’t want to protect against small moves - that’s gonna cost a fortune.

**you only really want to protect against face-ripping vix spikes.**

there’s no “right” way to do this. i think a good way to do this is to buy far out of the money vix call options, around 10 delta, in a ladder.

. . .

> ***how many vix calls should i buy and when?***

we need to think about the sensitivity of the calendar structure to shocks in vix.

a vx contract with 60 days to final settlement is a very different beast to a vx contract in its final trading day.

* a vx contract in its final trading day is literally about to settle to the next morning’s soq. so it is very sensitive to moves in vix
* a vx contract with 60 days till final settlement is a lot less sensitive. there’s plenty of time for things to settle down. and vix is heavily mean-reverting so it likely will.

**for a given move in vix, the 1 dte vx contract is going to move a lot more than the 60 dte contract.**

**. . .**

we can quantify this by:

* taking all of our vx contracts
* calculating the number of days till final settlement
* grouping them by the number of days till final settlement
* taking the beta of all those contracts moves at the dte with the move in vix on the same day.

this tells us how much a vx contract is expected to move, relative to vix, at a given tenor.

. . .

[![](images/cf0946fcf603efea.png)](https://substackcdn.com/image/fetch/$s_!3phK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3cb05dd9-45ba-4ed7-8db9-80085e4f74b5_902x379.png)

* with one day to final settlement, a vx future will move about 70-80% as much as vix.
* with 60 days to final settlement, a vx future will move about 25-40% as much as vix.

during the duration of the trade, the contract you are short will get about twice as sensitive to vix moves.

. . .

we can now look at the sensitivity of the consecutive month calendar structure in the same way.

[![](images/978b3b131fbd94de.png)](https://substackcdn.com/image/fetch/$s_!-TCh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffda22581-b6b5-4a7f-b74a-0c9d1d6493e2_899x384.png)

* with one day to final settlement of the contract you’re short, the long calendar will move about -25 to -35% as much as vix
* with 60 days to final settlement of the contract you’re short, the long calendar will move about -5 to -10% as much as vix

so the calendar gets about 4-5 times as sensitive to vix moves.

. . .

**this means that we want to hedge less in the early lifecycle of the trade, and hedge more as it reaches settlement.**

. . .

you’ll want to hedge with vix calls.

these have a $100 multiplier, whereas vx futures have a $1,000 multiplier.

so 10 in the money vix options completely cover a single vx future.

if the vx future loses -$x, then 10 in the money vix call options will make +$x on settlement.

. . .

so, to completely cover any 1 lot calendar losses with in-the-money options, we would need to hold approximately:

* 2 vix options between 60 and 20 days to final settlement
* 4 vix options from 20 days to final settlement

. . .

hedging is really expensive. so we want to choose strikes such that they’re relatively inexpensive and are only likely to expire in the money if something really catastrophic happens.

> ***we don’t mind losing money in trades. trading is all about being prepared to lose money.***
>
> ***we just want to not blow up in a huge vix spike.***

. . .

so, if you want to hedge the calendar, i suggest this hedging program.

* when you put the calendar on, buy one 10 delta vix call per lot of calendar you hold
* at ~40 days to settlement, buy another 10 delta vix call per lot of calendar you hold *(this will be a different strike)*
* at ~30 days to settlement, buy another 10 delta vix call per lot of calendar you hold *(a different strike again)*
* at ~20 days to settlement, buy another 10 delta vix call
* at ~10 days to settlement, buy another 10 delta vix call

. . .

> *you can’t be cute with buying far out of the money options. the spread is wide af, but it’s unlikely anyone is gonna sell them to you unless you lift the offer.*
>
> *hold your nose and pay the spread.*

. . .

you’ll end up with 6 calls on at the end of the trade, all at different strikes.

hold them to settlement with the vx/z contract.

they’ll likely expire worthless. that’s good. you paid for protection and you didn’t need it.

. . .

> ***how much would that protection have cost?***

[![](images/27d94286a7ac4b84.png)](https://substackcdn.com/image/fetch/$s_!Pek0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F750cad65-a6f3-4815-b982-b5aa2e641485_784x746.png)

with this hedging program, you would have paid -$7,230 in option premium and made $140,029 in total profits, trading a 10 lot vx calendar.

here’s the breakdown for closed hedged trades, held to settlement:

![](images/f203fbf0bb609f8b.png)

. . .

> ***but we were lucky in those trades. would it actually have protected us in a crazy situation like covid?***

yeah.

[![](images/96d76f6f277b5744.png)](https://substackcdn.com/image/fetch/$s_!p0qV!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0c50296d-e7c5-43e4-b059-f6118cbd8737_589x653.png)

we intentionally “over-hedged” the structure cos it’s unlikely all options would settle in the money.

in this particular, case they did. and you would have made money overall.

but don’t expect this, except in the most extreme case.

hedges aren’t magic. and we’re only trying to hedge a really extreme continued move here.

treat your hedges as a cost.

and expect to lose money sometimes.

. . .

> ***if vix really spikes is the 3 holiday vx/z trade really still on?***

good question.

when the market gets really stressed, the volatility of vx dwarf the initital return you expected from vx/z being too rich.

but that doesn’t mean the trade isn’t still on.

people ain’t doing complicated nuanced shit in a volatility event. they’re hustling to survive. it’s meatball surgery time.

so it’s quite possible that vx/z is still relatively rich, especially if it’s the front month and people are rushing to buy protection in any liquid form they can.

so you don’t necessarily need to rush to close the calendar just because vix has spiked.

. . .

## everything you need to trade this

. . .

#### the positions (historical and projected)

[![](images/ca20d92a36e9e90c.png)](https://substackcdn.com/image/fetch/$s_!tx-E!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4e9328b7-8564-457f-a834-8686fff15b13_361x251.png)

. . .

#### the orders you need to place

[![](images/2a23d25624432074.png)](https://substackcdn.com/image/fetch/$s_!28_Q!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7a49ed87-3104-4dd6-a626-44a8b422bbcd_706x376.png)

. . .

#### all historic vix contracts and the trading days in their forward window

<https://drive.google.com/file/d/1PNurwuKKGD_ethbGU1pYJj-KsQf_JpMa/view?usp=sharing>

. . .

woah, sorry.

that was really damn long.

it’s a very simple trade, but vix and vix futures are complicated.

i hope you learned something interesting.

. . .

lots of love,

beep . . . boop
