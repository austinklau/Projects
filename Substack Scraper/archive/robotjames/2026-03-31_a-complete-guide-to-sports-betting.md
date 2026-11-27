---
title: "a complete guide to sports betting for profit - part 1"
subtitle: "chance, probability and edge."
authors: "robot james"
publication: "robotjames"
date: "2026-03-31T23:29:48.812Z"
url: "https://robotjames.substack.com/p/a-complete-guide-to-sports-betting"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1602
---

# a complete guide to sports betting for profit - part 1

*chance, probability and edge.*

gm gm

many of y’all are interested in sports betting for profit.

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

especially now platforms like polymarket make it possible to trade in and out of positions like financial markets.

doing this is hard.

but i’ve learned a few things that can help you.

i used to trade sports markets on betfair and fixed-odds bookmakers using statistical models back in the day.

and i’m gonna share some knowledge with you.

> *most of the examples are from soccer or tennis markets - because that’s what i know - but the concepts are applicable to any sports markets...*

. . .

honestly, betting sports markets is probably not a good use of your time. you should probably go outside instead.

but i wouldn’t listen to my advice and neither would most of you.

so, allow me to humbly present a series of articles covering everything you need to know to get started betting sports profitably.

we’ll build the core intuition you need, walk through real edges, develop models in python, and lay out clear trading processes for in-play exchange markets.

. . .

here’s the gameplan:

* **part 1** - intro: chance, probability and edge
* **part 2** - handicapping and betting angles
* **part 3** - trading less efficient markets by pricing them against more efficient markets
* **part 4** - the dynamics of in-play soccer markets
* **part 5** - a statistical model for trading in-play soccer markets
* **part 6** - betting angles on in-play markets

. . .

this is part 1. and it covers the basics of how you need to think about betting sports.

we’re gonna discuss:

* chance, probability and edge
* why sports betting is hard
* three ways you can make money doing it
* why you should concentrate on the easiest one first (betting angles)

. . .

# chance, probability, and edge

consider a single bet on a soccer game.

macclesfield, a non-league team (i.e. bad), recently played crystal palace, a strong premier league side, in the fa cup.

you, for reasons only known to yourself, think macclesfield is going to win.

i offer you “evens” on the bet.

you accept.

you give me $100.

* if you’re right, i give you $200 back — you make $100 profit.
* if you’re wrong, i keep your $100 — you lose $100.

. . .

macclesfield wins 2-1!

you make $100!

well done.

*are you a genius? were you **right** to take the bet?*

**of course not - that was a terrible bet!**

. . .

you got lucky. you were not smart.

macclesfield are a far worse team than palace. the chance of them winning was really low. and i only gave you evens on the bet!

keep making bets at unfavorable odds like that and you’re going to lose all your money very quickly.

. . .

luck plays an enormous role in sporting outcomes.

the best team wins more than the worst team, on average.

but teams get lucky. teams get unlucky.

anything can happen in a single soccer game.

> **we can’t infer anything about whether we were right to bet from the outcome of a single sports game.**

. . .

**whether a bet is good or not depends on whether the payout you are getting for it compares favorably with the chance of the outcome occurring.**

*lemme explain more clearly...*

. . .

imagine we have a time machine that lets us rewind time and make macclsfield play crystal palace in the fa cup on the same day, with the same players 100 times.

in each game different unpredictable things happen.

the results of the 100 games would probably look something like this:

* 5 macclesfield wins
* 10 draws
* 85 crystal palace wins

assuming i’m right about this *(even though i made those numbers up!)* then, if you’d taken my bet on every one of those 100 replayed games, you’d have a lost a total of $9,000. or $90 a game.

![](images/115a2d9b2976766a.png)

this gives us insight into the long run expectation of the bet.

it’s clear you took a dumb bet and got lucky.

that can work out for a single bet. or a few bets.

but, over the long run, all your good and bad luck is going to net out, and you’ll be left with the actual expectation of losing $90 on average for each bet.

**you’re sure to lose money in the long run if you take bets at bad prices.**

. . .

> ***so what was a fair payout for the bet?***

a “fair” bet is one where the profit on a macclesfield win leaves you breaking even in the long run if you keep taking it.

i.e. the profit you would need to make on a macclesfield win, for the bet to be “fair”, is the amount where you would neither make nor lose money over the long run if you kept taking the bet.

. . .

you wagered $100.

if the result is a draw or a crystal palace win, then you’ll lose your stake. you’ll lose $100.

*but what would your profit need to be on a win to make the long term expectation of the bet zero?*

[![](images/1659343164b31c56.png)](https://substackcdn.com/image/fetch/$s_!3YNf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1afc5825-c7b3-4a0b-8bc8-0db54e0432ce_1537x473.png)

the answer is $1,900.

![](images/b101b19dd98363e5.png)

so, for the bet to be fair, i should have given you $2,000 back ($1,900 plus your $100 stake) on a macclesfield win.

$100 was waaaaaaay too low!

**if you want to make money gambling, you should only bet when you are reasonably certain the odds are in your favor.**

in this case that means that you should have only accepted a payout greater than $2,000 for your $100 bet.

. . .

**the fair price of a bet depends directly (and only) on the probability of it paying out.**

in this case, we’re assuming the true probability of a macclesfield win was 5%.

![](images/9ee2cf8f9e17e78a.png)

bookmakers and venues express the odds or price or payout of a bet in different ways.

but they all directly *imply* *a probability* of the bet paying out.

here you can see the dollar profit from a bet as a function of the probability of the outcome you bet on occurring.

[![](images/ccd1ae6849b15c8f.png)](https://substackcdn.com/image/fetch/$s_!aCNy!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc679527d-4056-47f3-9bfa-7cd6389ee022_1008x511.png)

for a bet with an implied probability of paying out of 5%, the “odds” might be expressed like this.

![](images/d1cc7b49330c017c.png)

> *the way the prediction markets do this is intuitively nice because they are quoted in the probability of the thing actually occurring. which is how you should think about a bet.*
>
> *the lower the price (implied probability) the more you’ll get paid out if you win. (but the less likely you are to win.)*

. . .

**successful betting happens over the long run.**

if you can take lots of bets where the actual chance of the thing happening is greater than the implied probability from the odds you’re getting, then you’ll make money.

if you can’t then you won’t.

. . .

**some examples:**

if you’re getting “evens” on a bet then that implies the market thinks there is a 50% chance of the thing happening.

* if the fair probability of the thing happening is > 50% then you have some edge.
* if the fair probability of the thing happening is < 50% then you do not.

if you’re getting odds of 19/1 (or 20 in decimal odds, or +1900 on a moneyline, or $0.05 on polymarket) then that implies the market thinks there is a 5% chance of the thing happening.

* if the fair probability of the thing happening is > 5% then you have some edge.
* if the fair probability of the thing happening is < 5% then you do not.

. . .

**conceptually, this is all you need to do.**

practically, it is hard.

cos you can never know what the “fair probability” of a thing happening is. you have to infer it from the past. or estimate it from liquid betting markets and apply it elsewhere.

worry not though. i will help you with this.

. . .

betting sports is just like trading. you gotta buy too cheap and sell too rich.

if you manage to do that consistently and not bet too big, you will make money over the long run.

. . .

**there are three main ways we can try to do this successfully.**

1. we could use **unique data and skil**l to try to model true market outcomes better the market *(sometimes called “handicapping”)*
2. we could use a **more liquid market to price a less liquid market** *(like how you might price a financial derivative)*
3. you can look for **“angles”** - times or events during which the market tends to be wrong, on average *(these are things you can exploit without a statistical model)*

*the first is really really hard, unless you already know a lot about some niche sport.*

*the second is feasible but you’re going to need some time, some data, maybe some statistical models, and some technology.*

*the third is easiest to exploit without a lot of those things. that’s certainly where you should start.*

. . .

i’m going to show you how to do all these things.

in the next article, we’re going to cover handicapping and trading angles.

then we’ll work through more reliable ideas which are arbitrage-like in that we allow the betting markets to do the hard work of “knowing things about sports” for us.

we’ll gain intuition on the dynamics of in-play markets, build some statistical models in python, and present a framework of how you could improve on those models them to build something really effective if you had the time and energy.

finally, we’ll discuss some in-play betting angles that you can trade, without any kind of statistical model, kinda like an event trade in stocks.

. . .

much love

. . .

beep . . . boop.

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.
