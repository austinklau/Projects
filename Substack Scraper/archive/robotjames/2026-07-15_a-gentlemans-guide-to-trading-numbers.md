---
title: "a gentleman's guide to trading numbers days"
subtitle: "moar theta"
authors: "robot james"
publication: "robotjames"
date: "2026-07-15T15:26:38.889Z"
url: "https://robotjames.substack.com/p/a-gentlemans-guide-to-trading-numbers"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 949
---

# a gentleman's guide to trading numbers days

*moar theta*

gm gm

most of the times asset prices are about as likely to go down as they are to go up.

most things it’s possible to know and trade on legally are known and traded on by others.

so asset prices usually exist in a kinda noisy drifty equilibrium.

. . .

important new information does appear though. and unexpected bad news tends make number go down more than unexpected good news tends to make number go up.

that’s basically taleb’s whole schitck. and he’s not wrong. it’s just that it’s well known and uninteresting.

what is interesting, if you are a trader, is that there are certain events where we know unexpected news is going to be released.

numbers days.

stuff like fomc, cpi, nfp.

around these events, the distribution of asset returns starts looking very different to the normal case.

. . .

in the normal case expected next day returns look like a skewed bell curve.

around numbers days it’s like there’s three different distributions conditional on what actually happens.

the most likely case is that nothing interesting happens.

you know the meme.

[![Nothing Ever Happens' - by Chris Alexander](images/5acc27511d204dc0.jpg "Nothing Ever Happens' - by Chris Alexander")](https://substackcdn.com/image/fetch/$s_!EH_N!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F64563ffb-ecd3-49bb-a43b-0a4ffb0b72a3_511x284.heic)

but it’s also possible that something unexpectedly good happens.

and it’s also possible that something unexpectedly bad happens.

. . .

to illustrate the dynamics, let’s pretend that we know what these probabilities are and what the impacts on the SPX price.

- expected “nothing ever happens” (80% chance) - SPX worth $4000

- bearish (10% chance) - SPX worth $3500

- bullish (10% chance) - SPX worth $4100

![](images/b643c608829cb2e3.png)

> *if we’re right about this, where should spx be trading right now?*

it should be trading at the price at which we wouldn’t be expected to make any money long or short.

this is the expected value of SPX, which we calculate as the sum of (probability \* SPX value) for all outcomes.

![](images/f5eecd9410355bd7.png)

so, SPX should be trading at $3,960

which is \*below\* the fair value of SPX if the expected outcome realizes.

if we get the outcome everyone expects, then the price should go up - in this case.

that’s not a mispricing. that’s rational market re-pricing based on realized outcomes.

![](images/693e4c5fb99bb19d.png)

the reason this happens is that the unexpected bad outcome is usually worse than the unexpected good outcome.

and collapse of the bearish probability to 0% causes our expectation to increase.

[![](images/90b7ac52064b7382.png)](https://substackcdn.com/image/fetch/$s_!sGF9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F26b85349-bc38-49ab-968d-d7ead9a37902_670x279.png)

the fact that the bad outcome is so scary leads to lots of traders to reach for protection over these days by buying options.

and when there is fear based demand, there is usually a good trade to be had by selling to those people.

selling event volatility (selling options over the event) is a pretty commmon, crowded trade in equities.

i’m going to show you a less crowded, possibly more lucrative trade in treasury options.

. . .

treasury vol is usually quite low.

the ten year treasury 1 month option is rarely higher than 4% volatility.

but there are three reliable occasions where this breaks down.

* the first is fomc, which happens 8 times a year.
* the other two are cpi and nfp (the unemployment report) which happen monthly.

during these times, the vol in front expirations can exceed 20% (in an asset class that usually sits at 4 vol)

it’s certainly possible that treasuries can realize that vol in response to economic data releases.

but through data analysis we can see that this doesn’t usually happen.

the volatility that actually gets realised tends to be much lower than where it is bid up to prior to these economic releases.

. . .

there are two ways to trade this.

for retail traders, you can access treasury trading through an etf known called tlt.

cpi and nfp numbers are released an hour before market open on their monthly release dates.

you want as little exposure to any other macro events as possible, so the best time to put on this trade is to short front expiry tlt vol right before the market close the prior day.

closing the trade is easy. when the market opens, enjoy your vega profits and buy back your short options.

you’re certainly welcome to ride the trade the rest of the day as well, but your edge is in the event, not the entire day.

. . .

for fomc, this trade is even easier because you don’t have to wear overnight risk. it’s released in the afternoon, and then the fed chair gives a press conference.

some vol usually comes out with the initial release, but you want to ride the trade until the conference ends.

> **tldr: put the trade on 15 minutes before the release, take it off about an hour later when the press conference ends.**

. . .

if you can trade options on futures, you have even more edge with cpi and nfp.

you don’t need to wear overnight risk because the treasury derivatives market is open 23 hours a day.

the straddle in the front expirations is often bid up in price overnight.

the best time to sell is often between 7am est and right before 8:30am est when the number is released. then you can close your position within 15 minutes of the release.

. . .

> ***but i’m afraid of naked options shorts. how do i hedge this out?***

the time spread is your friend here.

buy a longer out expiration, say about 60 days out, and short that front expiration. if such a high vol is realized that the front short is a loss, that 60 day option will barely decay and actually goes bid in vol space off unexpected movement.

. . .

> ***which strike should i sell?***

just sell the at the money straddle. this is a pure vol trade and we want the most vol exposure.

we have no edge in direction. we’re just trying to maximize expected value.

. . .

have fun. love you.

beep . . . boop.
