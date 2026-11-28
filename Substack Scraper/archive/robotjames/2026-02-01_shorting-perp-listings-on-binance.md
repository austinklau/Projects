---
title: "shorting perp listings on binance"
subtitle: "what a wonderful industry. the future of finance!"
authors: "robot james"
publication: "robotjames"
date: "2026-02-01T03:44:49.999Z"
url: "https://robotjames.substack.com/p/shorting-perp-listings-on-binance"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2540
---

# shorting perp listings on binance

*what a wonderful industry. the future of finance!*

what happens immediately after a new perp is listed on binance?

well, on average they go very down.

the chart below shows the mean cumulative return path of all new binance perp listings on or after 2021.

basically, it’s the path that the “average” perp takes after listing.

[![](images/680bd7ec192b43c6.png)](images/645c5e8d4a238263.png)

the average perp:

* goes very down in the days immediately after listing
* continues going down over the next ~100 days

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

> ***why?***

in crypto, many third parties *(early investors, advisors, strategic partners, other fake email jobs)* are given token deals at a significant discount to the public price. market makers are often loaned tokens to provide liquidity too.

these people find themselves long a free or discounted token that they often don’t have a bullish opinion about.

so as soon as they can offset their directional risk by selling a perp, they will do it each and every time.

this creates immediate selling pressure in the days after the listing.

. . .

> ***there’s an easy short trade here right?***

well, kinda.

this *looks* like an easy trade. but shorting vaporware magic internet money derivatives requires care.

. . .

in this article, i’m going to show you how a naive approach to trading this *kinda* works, but is strewn with blow up risk.

and then i’m going to show you how we can make a few dead-simple modifications to:

* dramatically improve strategy performance
* mitigate the chances of getting blown the feck out.

[![](images/46128a92adf50e8d.png)](images/409558a2b6e3c15b.png)

it’s a very simple trade that requires zero math and very little attention.

you can trade it with a potato.

it worked well in the past and it will likely continue to make money as long as scammy token deals are a thing.

[![](images/2c71e9653fa24d6e.png)](images/9d18c77e3934a3e1.png)

in total the strategy would have made over $40,000 betting $1,000 on each new listing that passes certain criteria.

the average dollar short exposure in this simulation was about $5k.

and it bet on 280 new listings.

. . .

we focus on the following elements:

* managing blow up risk with simple rules to trim positions
* controlling more mundane risks with simple rebalancing rules
* minimizing trading costs
* a simple rule to find the listings that are likely to get hammered, without having to know anything about the token or its deals.

  [![](images/2c15e26b9a04e5d0.png)](images/37d52e4a80653201.png)

. . .

**one issue is that you can’t actually trade the chart above.**

that’s the return of a bunch of listings that happen at different times, aggregated by the time since the listing date and then compounded.

clearly, that’s untradeable for a few reasons.

**first**, you can’t manipulate time like that. regardless of what this guy says.

[![Three months on tret 0.1%](images/20a868b1aa5cdd7a.jpeg "Three months on tret 0.1%")](images/8cd9aac3e3b336e7.jpeg)

**second**, that’s the average return of a bunch of perp returns compounded like a single instrument. you definitely can’t do that either. all the perp returns compound individually.

**third**, that chart shows the cumulative return *(price change + funding accrual)* of being ***long*** the (average) perp.

we’re going to want to short these perps, and:

* longs get bigger as you make money / shorts get smaller you make money
* longs get smaller you lose money / shorts get bigger you lose money.

so all the compounding looks different to that if you are short. so the pnl from price change *(and the rebalancing pnl does too if you’re rebalancing.)*

. . .

so we really need a simulation that takes all this into account.

here’s a simple simulation:

* short $1k of each new perp at 0UTC after the listing date
* hold each position for 30 days and then close it in full.

[![](images/28f3d7f3c511be2c.png)](images/1cc1f1e77da3ce23.png)

it would have made money *(which is good.)*

but it would have made money in janky risky way.

that performance doesn’t really justify the blow up risk from a simple approach like this.

. . .

the main issue is that **your shorts get massive and risky if the perp moons.**

recall:

* longs get smaller as you lose money
* **shorts get bigger as you lose money.**

so you can end up taking significantly more risk than you intended to in certain symbols.

this is the biggest problem.

but you also end up taking more risk in the trades that are doing worse. and crypto tends to be a bit trendy. *(this is a way smaller problem.)*

. . .

the solution to this is simple: **you have to trade to stop your shorts becoming too big.**

you wanted $1k exposure to each short.

if it grows to $1.1k you’re probably ok with that. you don’t want to trade *(and pay the associated costs)* if you don’t have to.

but if it grows to over $1.2k, you’re now taking a fair bit more risk than you wanted.

when that happens, **do the smallest trade you can to trim the position to an acceptable** **size.**

so, if the perp goes up and you notice that your short exposure is now $1.25k, you want to buy $50 dollars worth of the perp to trim your exposure back to your maximum acceptable size of $1.2k.

that looks like this:

[![](images/b75684b63124958f.png)](images/d4c2f5b6ced91acc.png)

. . .

now, the next day, it’s basically 50/50 as to whether you’re going to have to do this again.

. . .

maybe you make money on the short and your exposure reduces further towards the exposure you wanted.

there’s nothing to do then.

[![](images/888463205d7480f6.png)](images/d05b22a46556bc98.png)

. . .

maybe the perp keeps going up and you lose on the short. in this case, you just have to do the same thing again.

buy some perp to trim your short position to $1.2k

[![](images/a2f45f3dd10dd715.png)](images/d451b010f6e5c6c0.png)

. . .

trading little and often like this might seem expensive, but it’s the most cost-efficient thing.

**you pay for the amount you trade, not how often you do it.**

. . .

we can simulate the impact doing this would have on the past performance of the strategy:

* short $1k of each new perp at 0UTC after the listing date
* if your exposure in a symbol ever grows to >$1.2k, trim it back to $1.2k the next day
* hold each position for 30 days and then close it in full.

that’s the green line here. *(the red line is the original strategy of putting on each short and leaving it alone.)*

[![](images/4e2b939a2daa5373.png)](images/ad52566aa3dbad7a.png)

unsurprisingly, things look a little better when we control our risk.

we’re also greatly reducing the chances that we get totally rekt if something we’re short **really moons** in the future.

. . .

we can also do this on the other side. **but we have to be a little more careful.**

our winning trades are getting smaller and smaller as they make money.

so we’re taking less risk than we want to in our best trades.

. . .

we do a similar thing.

we set a minimum acceptable exposure, say $8k. then if any position shrinks to below that, we add to shorts to make our exposure $8k again.

now things look like this:

[![](images/e5abbdcd130a1757.png)](images/d0cc01d0b554c7f7.png)

that also improved things a little bit.

[![](images/69516c92f015b21d.png)](images/b3a7c98004724708.png)

not much - cos these trades are short and don’t usually have time to shrink or grow that much. but a little bit.

the effect is a little more marked if we tighten the bands a bit.

here’s rebalancing when we deviate from target by +/- 10%

[![](images/47caaf47c539b916.png)](images/a164d489cfc56763.png)

. . .

**we have to be careful adding to shorts in this crap.**

adding to winning shorts blindly like this might *possibly* be a reasonable risk to take for long-only large cap stocks or some similar boomer shit.

but, if you do that shorting trash crypto perps, you’re running the risk of getting embarrassingly rekt on short positions in perps that actually got btfo.

. . .

here’s an example:

[uprise](https://www.theblock.co/post/156031/uprise-lost-99-of-client-funds-while-shorting-luna-during-its-price-crash), a korean bucket shop algorithmic investment manager *(or something like that)* managed to blow up client funds shorting the terra (luna) crash.

[![](images/7b12f7f7aa7c1b29.png)](images/ceded3ab8a1aba5e.png)

> *how on earth?*

well, **when it’s already crashed 99% (or whatever) it’s now a completely different asset.**

if you were short $1,000 of luna at $100 and now the price is $1, then you made $990.

and the $1,000 short you put on is now only a $10 short position.

*“that’s meaningless now,”* you say. *“i still think this is going to zero but i now have very little upside left in the trade. i should add to my short.”*

and that’s ok to an extent. but the very last thing you want to do is short more luna to make it a $1,000 position again.

you absolutely can’t be doing that with this kind of trash.

if you do, all it takes is a move from $1 to $2 to erase all the profit you made shorting it from $100 to $1.

[![](images/2240da0f28d39a9b.png)](images/d4ae2f6a4acf1b78.png)

this is how those korean bots blew up: blindly doing what we just tried here. adding to shorts to hold a constant dollar short exposure, even after an enormous crash.

it only took a tiny bounce (in price terms) to blow them out.

. . .

we need to not take this risk.

a simple way to manage this is to simply not add to positions that have drawn down more than a certain amount from your entry price.

**if the perp has decreased more than 80%, say, simply do not keep adding to shorts.**

. . .

> ***should we be blindly shorting every listing? can’t we do a bit better than that?***

yeah we can.

now we have a reasonable broad base strategy, we can think a little bit about how to find the best listings to short.

. . .

really, we’re looking for trash vaporware where a large amount of token deals have been done.

when third parties, who are long a free or discounted token that they have no bullish opinion about, discover a way to offset their directional risk by selling a perp, they will do it each and every time.

this creates immediate selling pressure in the days after the listing.

. . .

we’d ideally want to find out for which listings this is likely to be the case.

but that requires knowing things about projects and tokens and token deals.

sounds like a lot of work.

. . .

so, instead, we can try to proxy it by looking at how the perp trades immediately after listing.

here’s a histogram of the returns of a new perp from its listing to 0UTC the following day.

[![](images/4ac215dc93d68981.png)](images/ba8d69caa66ceccd.png)

* the mean return on the first day of listing is positive
* some perps move **big** on listing
* more outliers on the upside than downside.

. . .

we’re really looking for perps that get sold as soon as shorting liquidity is available.

so a simple way to look at this might be **“did the perp go immediately down on listing?”**

here we recreate the path the average perp takes 1 to 100 days after listing, conditional on whether the perp went up or down on the first day.

[![](images/13d61ade958bc77e.png)](images/9922d2ffe1d7654a.png)

the dumb proxy works!

the stuff that went down in the first day of trading is way more likely to keep going down a lot.

. . .

**if we choose only to short perps that went down in the first day of trading, we can:**

* improve the performance of the strategy
* take less risk.

. . .

adding this one simple rule dramatically improves things.

we get similar total returns, better risk-adjusted performance, and we take less risk.

[![](images/bec3634f5ec326b3.png)](images/74396b6b3763e7db.png)

. . .

finally, we can improve this strategy in another way.

**in this strategy we are only ever short.**

that makes it harder for us to make money when the general market is down, even if there’s price-insensitive selling pressure in these names.

so it makes sense to hedge our short exposure with a long position in liquid large cap crypto which is unlikely to be subject to these pressures.

. . .

there are simple ways to do this and there are complicated ways to do it.

as usual, we’re going to do the simple dumb thing that only requires you to be able to add some numbers together.

* add up the total dollar exposure you have short at the end of the day
* hold a long position in bitcoin equal to your dollar short *(within a +/- 10% band - i’ll explain shortly)*

i know it’s a dirty hedge but i wanna keep things simple for you.

. . .

here’s what it looks like:

[![](images/d9d7952d4b42588d.png)](images/f3d47f2c8e257f0d.png)

now it looks like a very good use of your risk capital.

. . .

> ***tell me more about the hedging bands***

if you hedge to exactly the total dollar amount of your shorts every day then you are going to be rebalancing your btc hedge every day.

that’s a bad idea because:

* trading costs you money every time you do it
* your hedge is kinda crappy and dirty anyway.

so you want to take a similar approach as you did with rebalancing the shorts.

if your total short exposure is $10k and you have a $9.5k position in btc, then that’s probably fine. don’t do anything.

if your total short exposure is $10k and you have a $8k long position in btc, then you probably want to add to your btc long. again, doing the smallest trade that gets you to your closest acceptable hedge.

in the simulation i used +/10% bands.

so in this case, assuming a $10k total short position, if your btc exposure is:

* between $9k and $11k, leave it alone.
* less than $9k, buy enough bitcoin to make it $9k
* more than $11k, sell enough bitcoin to make it $11k

and when you add a new trade, or take one off, add or reduce your hedge to the edge of the relevant hedging band.

. . .

that looks like this:

[![](images/5d34e0118d56a9c8.png)](images/04c7df732c77e186.png)

note that, if you’re trading fixed dollar size for each new trade then your exposure is going to fluctuate quite a bit over time because sometimes there are lots of new listings and sometimes there are not.

your total dollar short exposure in the simulation looks like this, for example:

[![](images/b4b0c24c90d5eae2.png)](images/5e9f5aa5155c45a0.png)

you could smooth this out if you wanted to.

i don’t think i would.

you can work out how to do that yourself if you want to.

. . .

**so there you have it.**

a very simple trade that requires zero math and very little attention.

and worked well in the past.

and will likely continue to make money as long as scammy token deals are a thing.

. . .

## summary of trade

* **for every new perp listing on binance:**

  + if it went up in it’s first day of trading, do nothing
  + if it went down in it’s first day of trading, initiate an $x short
  + trade an equivalent dollar amount of bitcoin long to dirty hedge your short exposure
* **at the end of each day:**

  + keep track of the dollar exposure of your positions at the end of each day. if a position is:

    - between 0.9x and 1.1x, then do nothing
    - < 0.9x, then add to short to target 0.9x exposure unless the price has reduced > 80% from your entry price, in which case leave it alone and don’t add.
    - > 1.1x, then reduce the short to target 1.1x exposure
  + if there are any short positions that you have had on for 30 days or more, close them
  + add up the total dollar exposure of your short positions and compare to the dollar exposure of your btc long position. if:

    - btc\_exposure < (short\_exposure \* 0.9) then add to your btc position in an amount that takes it to 0.9 x short\_exposure
    - btc\_exposure > (short\_exposure \* 1.1) then reduce your btc position in an amount that takes it to 1.1 x short\_exposure.

. . .

that’s it.

it’s a good trade, sir.

and it’s incredibly feckin’ simple.

. . .

much love.

. . .

beep . . . boop.
