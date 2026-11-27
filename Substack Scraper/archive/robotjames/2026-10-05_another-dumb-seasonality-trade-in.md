---
title: "another dumb seasonality trade in gold"
subtitle: "a case study in idiots and pussies"
authors: "robot james"
publication: "robotjames"
date: "2026-10-05T21:04:00.062Z"
url: "https://robotjames.substack.com/p/another-dumb-seasonality-trade-in"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2282
---

# another dumb seasonality trade in gold

*a case study in idiots and pussies*

gm gm

in the last article, we looked at a simple turn of the month seasonality trade in bonds.

here’s another one. a day of the week effect in gold.

. . .

look at this chart. it shows the close-to-close returns of gld (the gold etf) for each week day:

[![](images/02948309059844ea.png)](https://substackcdn.com/image/fetch/$s_!4evU!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4c73224a-c809-4fe9-90ea-bc7e27008ffe_667x359.png)

. . .

**historically, gold has been strongest on friday.**

buying thursday’s close and selling friday’s close would have made about 10 basis points per trade after trading costs.

that’s 0.1%

that’s small enough to sound boring.

but it’s also large enough to get curious about where it might come from.

. . .

historically, if you’d done the dumb mechanical trade of getting long gld every friday you’d have made money.

[![](images/e531c110d4f287a7.png)](https://substackcdn.com/image/fetch/$s_!dFVj!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F736a05f6-ac82-4301-bead-8b6529f76439_767x526.png)

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

but trading something you’ve made no effort to understand is kinda dumb.

and trading every single week is expensive.

**and it’s extra dumb to take an expensive trade you don’t understand at all!**

. . .

so, like we did in the last article, we're going to dig into this to see if we can understand the **cause of the effect.**

if we can gain an understanding of the flows that might cause this effect, we gain confidence in the anomaly, and we can design a better trading strategy to exploit it.

we’ll end up finding that, if we’re pickier about the trades we take, and we size up into the best trades, we can take less risk and improve our returns

[![](images/8e43f348c2615101.png)](https://substackcdn.com/image/fetch/$s_!L9CE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcceadaf6-62f0-48e3-b6eb-337c0357cc89_767x384.png)

. . .

> ***what might be the cause of this effect then?***

well, it goes without saying that friday isn’t the cause of this effect.

a friday can’t put a buy order into the market.

people do that!

**so we need to ask what traders might repeatedly do around this time of the week.**

**. . .**

i like to think that tradable dislocations tend to be created by traders who are either being:

* idiots, or
* pussies.

. . .

**both idiots and pussies hate holding risk over the weekend.**

news keeps happening whilst most markets people use to manage their positions are closed. this can be scary.

if you *(a potential pussy)* are already nervous about your portfolio, you might want to buy some protection before markets close.

and buying gold is one possible place that you *(a potential idiot)* might try to do this.

somehow who is short gold might also decide they’d rather close some of their position than carry it through the weekend. *(not really idiotic, maybe a little bit pussy.)*

. . .

this gives us two potential causes for this effect:

* **demand for insurance** over the weekend
* **short covering** before the weekend.

. . .

another potential suspect is **payrolls.**

gold tends to move a lot around economic news and the us employment report often comes out on friday.

it’s possible that “weekend demand” is an elaborate story about these scheduled announcements.

this isn’t necessarily an idiot or pussy thing - so it’s way less likely we would see this if this were a tradeable dislocation. but we should try to discount everything we can.

. . .

> ***so how do we know what causes it?***

well, we can’t.

but we can ask **“what would we expect to see in the data in each case?”** and we can go look in the data for it.

. . .

if the insurance story matters, the friday effect should be stronger when markets already look nervous.

if short covering matters, it should be stronger the more people are short.

*(and if either of these flows temporarily push the price up, we would expect at least some of that pressure to unwind over the weekend.)*

and if payrolls cause it, we’d expect to see returns conditionally higher over payroll release fridays.

. . .

**now we have some things we can try to break.**

to test the first, we need a definition of “markets are nervous” that doesn’t require us to read a thousand headlines and decide how scared we feel.

we’re going to use the same simple definition of “risk off” (nervous) throughout the article:

* vix is above its median over the last 252 trading sessions, OR
* spy has fallen at least 1% over the last five sessions.

vix measures expected stock market variance. comparing it with its own recent history gives us a rough sense of whether the stock market is unusually jumpy. the spy condition also catches a recent stock market selloff.

either condition is enough. “risk on” means neither condition is true.

to proxy the likelihood of short covering we just look at whether gld’s five session return in negative: “gold weakness”

these definitions are deliberately simple. we’re just trying to describe a fairly regular situation in which the market might be nervous or short covering might be more likely.

. . .

now, let’s categorize the market state using thursday’s completed prices and look at the return the following friday.

[![](images/56407cd79b66f569.png)](https://substackcdn.com/image/fetch/$s_!vZGb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff3652117-f8a5-416a-b6f5-aebf21c271c0_652x311.png)

the average friday return goes from about 10 basis points to about 17bp in risk-off conditions. adding recent gold weakness gets it to 18bp.

this is promising.

. . .

now we need to address a real-world problem.

you can’t wait for thursday’s spy and vix values, calculate your signal, and then travel back in time to buy gold at thursday’s closing price!

daily bar data makes this a very easy mistake to make.

for something tradeable, we need to use data from the last completed session before thursday.

so we read the data on wednesday’s close, calculate the signal, and simulate placing the trade on thursday.

here’s what that looks like.

[![](images/fde36dbf104be0e8.png)](https://substackcdn.com/image/fetch/$s_!Wj2x!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6fc61be8-f3f7-4d87-a2fe-996a5e5db0b1_666x310.png)

the simple risk-off filter survives. 15.6 basis points per trade after assumed costs, across 509 trades.

every missed friday averaged only 3.7 basis points.

. . .

> ***what if we’ve just discovered that gold does well when stocks look scary, and this has nothing to do with friday?***

excellent question.

if this is the case, the same signal should help on other weekdays too. let’s look at that.

[![](images/a23d4926bddb0112.png)](https://substackcdn.com/image/fetch/$s_!Rt2c!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F24855a20-7237-42bc-b0ec-9af2928dfcc5_683x358.png)

but we don’t see that at all.

the risk-off pattern is concentrated on friday.

that’s consistent with something happening before the weekend.

**it doesn’t prove what’s happening, or who the buyers are, but it fits the pattern we would expect.**

. . .

we can do better than guessing how many people are short than just looking at the 5 day gld return.

. . .

the cftc’s commitments of traders reports tell us how much gold future exposure different types of traders have.

we’ll use the comex gold futures-only report and its managed money category, which includes funds and commodity trading advisers.

we take their reported short contracts and divide by the total open interest. that gives us an estimate of speculative short positioning relative to the size of the market *(spread positions are not included.)*

[![](images/625b9e0921a7fd41.png)](https://substackcdn.com/image/fetch/$s_!Bf2X!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3f17a9fa-0757-419d-b73e-bb055959ba7a_561x291.png)

the idea is straightforward. **more existing shorts might mean more potential buyers deciding they don’t want to stay short over the weekend.**

. . .

there’s another timing trap though. the normal report describes tuesday’s positions, but it arrives on friday afternoon.

so a thursday trade will require us to look at positions nine days ago. this is far from ideal!

[![](images/0d289b11c5d4a52b.png)](https://substackcdn.com/image/fetch/$s_!HNYi!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F074419e5-c52a-405f-8c77-9bc8ee8a2e12_682x381.png)

risk off fridays averaged 12, 10 and 27.6 basis points as we move from the least to most short positioning.

the difference between the highest and lowest groups is 16 basis point. its uncertainty interval goes from -8 to +44 - so that leaves us room to consider that this might still be useful.

but we also have to accept that there isn’t a relationship here. it’s possible (maybe likely) that we’re just observing noise from nine days ago.

the cot report gives us a better way to investigate short covering. but it still doesn’t give us certainty that short covering *causes* the fridayeffect.

. . .

so there’s a second question we can ask ourselves:

> ***did reported shorts actually decline around those fridays?***

for this check, we do something kinda dirty (as usual!)

we compare positions from one report date to the next (normally tuesday to tuesday) and then look back at the friday inside that interval. this comparison includes both risk on and risk off events.

be aware that this uses information learned afterwards. it can help us understand what’s going on - but it can’t be used for trading.

we’re just tryin’ to gain understanding of the effect here.

[![](images/3c328ceb6263c63a.png)](https://substackcdn.com/image/fetch/$s_!49in!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fac2ea409-81a2-45c1-be06-30b5d32f5b20_673x305.png)

in weeks when managed money shorts declined, friday averaged about 17bp. when shorts stayed flat or rose, it averaged 2.8bp.

that sounds really helpful until we look at other days.

in those same declining short weeks, the other weekdays averaged 18.6bp a day. when shorts stayed flat or rose, they averaged -13.0

the effect is consistent throughout the week.

so this doesn’t isolate something special happening on friday.

weekly position changes cannot tell us which day the trades occurred, or whether rising prices prompted shorts to cover.

. . .

the cot report gives us a better way to investigate short covering. it still doesn’t tell us that short covering ***causes*** the friday effect.

. . .

that leaves us with a trading question: **“could short positioning help us decide how much to buy?”**

the less crowded groups sill had positive average returns. and throwing those trades away entirely might be asking too much of a noisy (but economically sensible) predictor.

we’ll come back to this...

. . .

> ***what about payrolls?***

another obvious suspect is **payrolls.**

gold tends to move a lot around economic news and the us employment report often comes out on friday.

it’s possible that “weekend demand” is an elaborate story about these scheduled announcements.

so, i matched the trades against the actual employment report dates in the bls archive.

excluding those release fridays takes the risk off trade’s average from 16bp to 18pm.

the payroll fridays themselves averaged only 5.6bp.

**so payroll release days probably don’t explain the result in this sample.**

. . .

so far we’ve looked at everything in aggregate over the whole period of available data.

that’s a good place to start but not enough.

markets are dynamic. they adapt. if an obvious anomaly exists in the market, it will eventually die. cos people like us will front run it out of the market.

this one is pretty bleedin’ obvious to anyone who can use excel or pandas or type shit into claude these days.

so we would expect it the effect to have decayed, i think.

[![](images/5d49ea16cb7f1ce6.png)](https://substackcdn.com/image/fetch/$s_!HkU4!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F68e5b478-6b83-4017-a3aa-a99973426fdf_705x356.png)

unfortunately, it has.

from 2006 to 2014, the average trade made 24.2 basis points after assumed costs.

from 2015 onward, it made 8.9bp.

we might not like this - but it’s gonna happen.

if anything, this decay is a point in favor of this having been a real anomaly.

. . .

> ***will this anomaly persist look enough that we can still make money from it?***

ultimately, we can’t know.

we see clear evidence of the effect.

we have plausible reasons why it might have existed, supported by what we see in the data.

we see evidence of decay in the effect and it doesn’t *look* dead yet.

**and, ultimately, we are gamblers.**

we can’t ever be sure of anything. we weigh up the evidence and then we throw money at the effect in the best way we can.

all of these things will stop working eventually. but if you throw money at enough ideas like this *(there are plenty in this newsletter)* then it’s unlikely they’ll all stop working at the same time!

. . .

> ***so what should the trade look like?***

you could just throw money at the gld etf (or gold futures) every thursday close and take it off before the weekend.

but you’ll paying costs to take trades without much edge if you do that.

i think we have shown that we can identify the environments in which the trade is likely to do better.

**and therefore we can try to only take the trades where we’re likely to have the most edge.**

. . .

here’s what i would do.

**first**, only trade during the “risk off” condition we identified.

**second**, make the trade bigger when managed money shorts (from the cot report) are at least 10% of the open interest.

. . .

## the trade

here are the mechanical trade rules:

* check that both thursday and friday are scheduled trading sessions. if either is closed, skip the week.
* before thursday’s close, calculate the risk off condition

  + if vix is above its 252 day median, or spy’s five session return is -1% or less, take the trade
  + if not, stay in cash
* divide managed money short contracts by total open interest in the cftc disagregated futures only report for comex gold, code 088691

  + if below 10% trade a regular sized long (1.5x equity in gld in the backtest)
  + if above 10% trade a larger long (3x equity in gld in the backtest)
* enter a long position in gld or gold futures on thursday close
* close at the end of trading on friday.

. . .

here’s a daily simulation trading gld at 1.5x to 3x equity, dependent on the cot report:

[![](images/b3dc2c18b40464c4.png)](https://substackcdn.com/image/fetch/$s_!F1nN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F542a0628-23d8-4b64-9189-1cd265742850_768x480.png)

. . .

this trade isn’t going to make you rich *(it’s not in the market that much, and it’s eventually going to die.)*

but stacking a lot of these kind of things together can.

and i’ll keep sharing all the ones i know.

. . .

much love.

. . .

beep . . .boop.
