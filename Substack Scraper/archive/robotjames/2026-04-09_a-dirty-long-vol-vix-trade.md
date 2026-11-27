---
title: "a dirty long vol vix trade"
subtitle: "america, hell yeah!"
authors: "robot james"
publication: "robotjames"
date: "2026-04-09T12:38:09.014Z"
url: "https://robotjames.substack.com/p/a-dirty-long-vol-vix-trade"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 884
---

# a dirty long vol vix trade

*america, hell yeah!*

hi!

allow me a brief interlude from sports gambling content...

**today i’m going to show you a dirty long vol trade in vix futures or etps.**

it takes advantage of sticky customer positioning and dumb tourist trading in vix products.

[![](images/7adb3e3650b5c20f.png)](https://substackcdn.com/image/fetch/$s_!vCGh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0be589fb-9ef7-4a61-afc7-99112aab0a0e_1107x559.png)

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

lopsided positioning can lead to predictable under or over-reaction effects that we can exploit.

[![](images/b11a98e3e7079312.png)](https://substackcdn.com/image/fetch/$s_!JTcZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F626be261-7f7d-4c58-8289-334b7b667610_1157x786.png)

one place that this can play out is in vix futures (and ETPs.)

vix futures are a lot of fun because:

* they are volatile and positively skewed
* customer positioning tends to be concentrated on one side, and sticky
* which can lead to tradeable inefficiencies. . . .

*. . . as we are about to see.*

[![](images/08fd2fc5551b7717.png)](https://substackcdn.com/image/fetch/$s_!cTgS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F87b184bb-8c75-4f11-9675-f3f6c215fd01_831x531.png)

this trade revolves around a simple core idea, which is summarized by this fine piece of art:

[![](images/2c1f72ca116f5f91.png)](https://substackcdn.com/image/fetch/$s_!L0rN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc1e8e0ea-4533-4bba-8b33-12c0d55827e6_1135x841.png)

the vix complex, despite being relatively high profile, sure attracts a lot of dumb trading.

in particular, when really bad unexpected stuff happens, vix futures often trade too cheap.

there are a few reasons why this is the case but one of the most compelling is ***“idiots love systematically slamming vix futures esp on an uptick of vol.”***

[![](images/ab1639bb3e733463.png)](https://substackcdn.com/image/fetch/$s_!sMKs!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5c464357-100f-4d07-9484-2384b4840277_1127x515.png)

we can quantify this by using spx options to determine whether vix futures look cheap or not. *(it’s all spx vol at the end of the day innit.)*

[![](images/c31cfe95fee72837.png)](https://substackcdn.com/image/fetch/$s_!rRiD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F72615845-d1ea-4f4f-aaa7-1f6848f33ca5_486x371.png)

and we are going to turn this into a dead simple long volatility trade that gets long vix futures or etps when they look super cheap.

[![](images/7adb3e3650b5c20f.png)](https://substackcdn.com/image/fetch/$s_!vCGh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0be589fb-9ef7-4a61-afc7-99112aab0a0e_1107x559.png)

you can get 20% off an annual subscription to this esteemed newsletter here: <https://robotjames.substack.com/8d04d3e1>

. . .

there are precise ways to do replicate vix futures prices from spx and vix options prices *(you can google for vix futures replication or vix-spx basis if you wanna do this properly.)*

but we’re not going to do all that work.

**we’re going to something simple and disgustingly dirty instead.**

we’re going to use the easily available VIX3M index to determine whether 30 day VIX futures look too cheap.

with hands waving everywhere and finger very much in air, think of:

* VIX3M like *“the market price of spx vol over the next 90 days”*
* VX30 (vix futures expiring in 30 days) like *“the market price of spx vol from 30 days from now to 60 days from now.”*

visually, it looks like this:

[![](images/2fe0ea9cf2fb669a.png)](https://substackcdn.com/image/fetch/$s_!zXQM!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5ea9ba81-ca99-4663-98c7-1311f96f71ef_987x420.png)

> ***isn’t this a terribly biased shitty comparison tho?***

yeah it is.

it’s an awful slutty comparison.

but it’s gonna be good enough.

we’re going to standardize it against its own history. and we just want a very simple way of asking ***“do vix futures look extremely cheap right now?”***

this is dirty af.

but it’s good enough.

trust me. i’m a doctor.

. . .

so here’s what we’re gonna do.

we’re going to take the log of the 30 day constant maturity vix futures price divided by the vix3m level.

[![](images/41a7be063ca621e4.png)](https://substackcdn.com/image/fetch/$s_!L1m4!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2f5e7643-8389-4a08-b372-2ed3a0a6fe10_681x350.png)

then we’re going to standardize this by taking the zscore over a 252 day (1 year) lookback.

effectively we are take the 252 day mean away from each observation and divide by the 252 day standard deviation.

[![](images/2fb45c5f4ab8f4c9.png)](https://substackcdn.com/image/fetch/$s_!nY_q!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4b73d74b-1849-4336-8192-350ef330489b_689x341.png)

the number we get tells us how many standard deviations the current value of log(vx30/vix3m) is from it’s 252 day mean.

now we do a dirty sort to see if this metric of “vix futures cheapness” is predictive of vix futures returns.

we:

* take all daily observations of our metric
* sort them all into deciles

  + the 10% “cheapest days” (lowest zscore of log(vx30/vix3m) go in decile 1
  + the 10% “richest days” (highest zscore of log(vx30/vixm3m) go into decile 10
* then we group by the decile
* and plot the mean next day log returns for being long vx30 for each decile group.

[![](images/9aacb1a226a5e7df.png)](https://substackcdn.com/image/fetch/$s_!5f2R!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9b7d7293-62c4-4e5d-b066-f1d667fdb00b_970x507.png)

clearly there is some signal here!

when vix futures look really cheap, their future returns are very positive.

when they look really rich, their future returns are the most negative.

this holds up even if we lag it by one whole day.

[![](images/d2cf0efedd448bd2.png)](https://substackcdn.com/image/fetch/$s_!iyE9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Feb0eea84-c43e-4748-affc-0f44b244e830_930x468.png)

. . .

so now we have the basis for a very simple dirty trade.

let’s just get long vix futures when the zscore of log(vx30/vix3m) goes belong some threshold. (and close it when it’s not anymore.)

[![](images/58af4e9e0f937830.png)](https://substackcdn.com/image/fetch/$s_!QvNc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcb15c50b-de4a-4772-b988-ed2365fac70e_1157x563.png)

a dirty simulation looks like this.

[![](images/45608e929ab4c1d3.png)](https://substackcdn.com/image/fetch/$s_!Caoc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F072660c5-a0f7-4926-aa15-fd9c3d7cba72_958x491.png)

it makes money.

and a cutoff of about -1.25 to -1.75 seems reasonable.

it holds up very well if you wait a whole day before acting on the signal.

[![](images/dea3ecd759cc15e5.png)](https://substackcdn.com/image/fetch/$s_!EHhd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0acc0a83-b4e9-478a-ba2d-c6ef8d100fa9_955x488.png)

so there you are.

a very simple, very dirty long volatility trade in vix futures or ETPs

. . .

* take log(vx30 / vix3m)
* take the 252 day zscore
* get long when it’s < ~ -1.5
* close when it’s not anymore.

. . .

**this is not a precise idea.**

good trades aren’t, generally.

* vix futures are more likely to get dislocated than more liquid spx options prices
* in particular, they sometimes seem to get depressed due to:

  + sticky lopsided customer positioning
  + price-insensitive vol selling on rips
  + other reasons?

there’s no precision in implementation.

any reasonable implementation of “long when VIX futures look cheap compared to SPX option implied vols” can be expected to yield equivalent results.

this is a just a very simple dirty implementation of that idea.

you can trade it using vix futures or the vix etps (like vixy, uvxy etc).

. . .

love you.

beep . . . boop.
