---
title: "building a better bitcoin allocation"
subtitle: "what if money gets real weird?"
authors: "robot james"
publication: "robotjames"
date: "2026-11-06T03:20:08.196Z"
url: "https://robotjames.substack.com/p/building-a-better-bitcoin-allocation"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2744
---

# building a better bitcoin allocation

*what if money gets real weird?*

good day friends.

market sold off a lot yesterday. ugh. hope you’re doing ok.

[![](images/71a414290032fb95.png)](https://substackcdn.com/image/fetch/$s_!8M6u!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3a745ce1-d7bd-4291-a039-cb489380986c_1244x784.png)

as you know, i’ll very rarely tell you to panic.

but be prepared to if you have to.

and if you didn’t read this before this recent rout, read it now.

. . .

i have a bunch more tradfi trades i used to do that i want to share with you.

i’ve 90% written them up. and this lack of completion is causing me anxiety now.

so i’m gonna finish that and share them with you over the next couple of days.

so sorry in advance if you feel i’m spamming your inbox. it’s time to clean house.

. . .

**today, tho, we’re going to talk about why you might want to hold an allocation to bitcoin in your investments.**

we’ll talk about how bitcoin is volatile and hard to manage.

then we’ll “build a better bitcoin” which you can use as a diversifier using:

* dynamic risk sizing
* combining it with a similar diversifying asset
* a slow low-turnover defensive trend rule.

[![a better bitcoin allocation](images/79d9814dedafc20c.svg "a better bitcoin allocation")](https://substackcdn.com/image/fetch/$s_!B1Dg!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F05846594-7505-474c-acff-b039e41e5589_800x440.svg)

then at the end, i’ll give you a colab notebook so you can do it yourself if you want.

. . .

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

## building a better bitcoin allocation

many people want to own a little bitcoin.

not necessarily because they think it’s gonna replace every currency on earth, or make them disgustingly rich, though sometimes that.

. . . but also because they want a small position in a thing that is very **different** from stocks, bonds, property and their job.

. . .

***it’s a good “what if money gets weird” bet.***

most of our wealth is tied up in the normal financial system:

* companies making profits that they distribute to shareholders
* banks working
* governments paying their bills
* central banks keeping control of how tight or loose money should be

**bitcoin is a different kind of bet.**

**. . .**

bitcoin is a speculative, sparce digital asset.

and it’s likely to behave slightly differently to other assets when people are stressing themselves about things like:

* **inflation risk** - “cash buys less stuff so investors may want an asset whose supply is restricted”
* **fiat-currency debasement** - central banks can expand the money supply, but the issuance of bitcoin is set in stone
* **monetary-policy risk** - sudden changes in interest rates, liquidity or confidence in policy makers can really hurt traditional asset classes like stocks and bonds and property.
* **systemic risk** - banking stress, sovereign-debt worries, capital controls, or other financial plumbing feck-ups.

. . .

the fact that bitcoin is likely to behave ***differently*** to these risks than traditional asset classes is a good reason to hold some.

there’s no promise that bitcoin will hedge these risks for you. just that it might behave differently when everything else is shitting the bed.

in fact, bitcoin often trades like a very aggressive risk asset.

so the idea isn’t *“buy bitcoin and forget about risk.”*

it is **“maybe keep a small, well-controlled allocation to bitcoin, because it doesn’t depend on the same economic and monetary story as the majority of your other wealth.”**

that’s a reasonable thing to want.

. . .

but bitcoin comes with an annoying feature.

* it can go up a lot.
* and it can go down a lot.
* very quickly.

this is not really an article about predicting bitcoin moves.

**it is an article about owning bitcoin, along with traditional investments, in a non-stupid way.**

. . .

* we’re going to start with the obvious thing - don’t own too much of it.
* then we’ll make the size of your position respond to how jumpy bitcoin has recently been
* then we’ll combine it with another asset with similar economic sensitivities to diversify our risk
* then we’ll give bitcoin a slow boring timing rule to try to skip the choppiest times
* then we’ll put together a very simple low turnover trade which can you can use as a “better” bitcoin allocation to “hedge” against weird monetary situations or chaos.

. . .

**bitcoin’s historical return has been insane.**

it’s early growth was explosive.

$1 in bitcoin held from the start of 2016 would have become about $180 by the end of october 2026.

that’s a 61.5% annualised return.

that is not normal.

and you can see why people keep coming back to it.

[![](images/08a4d6ddea4a6d0d.png)](https://substackcdn.com/image/fetch/$s_!rfK-!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbdac126e-b0e7-4a57-86fb-8e6982731a49_798x439.png)

. . .

bitcoin really did compound at an eye-watering rate over the last ten years.

but the line only really looks neat cos we’ve squished the y-axis with the power of logarithms.

. . .

on a normal scale, bitcoin looks much more like what it feels like to own.

[![](images/913d022ce4d88e11.png)](https://substackcdn.com/image/fetch/$s_!xxol!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa8c917b-66d2-4a75-924f-3d197a11a319_803x630.png)

* huge runs up.
* big collapses down.
* then another big run up.

if you held it over the last 10 years, your biggest peak-to-trough drawdown would have been almost 90%

that’s the kind of drawdown that turns even the most committed “hodler” into a short-term seller.

**because losing 90% of your money feels fkin awful.**

. . .

you might completely right about bitcoin in the long run and still be unable to hold the position in the short run.

that’s the real problem.

**we don’t experience long-run average returns.**

we experience whatever horrible bit of the path happens next!

. . .

> ***okay, so what do we do?***

i’ll tell ya…

. . .

## first, just own less bitcoin

the first, and most important, solution is spectacularly unsexy.

instead of holding all our money into bitcoin, put some of it in bitcoin and leave the rest in cash.

for example, we might hold 30% of our money in bitcoin and 70% of it in cash (and rebalance back to those weights each week.)

the result is a much more usable-looking equity curve.

[![](images/4051e315adef0732.png)](https://substackcdn.com/image/fetch/$s_!I_kH!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe7ca0b9a-91aa-45b2-98cf-d6134502a2ec_793x632.png)

this 30% bitcoin / 70% cash sleeve compounded at 21% a year, with 20% volatility and a 37% max drawdown.

still pretty wild. but no longer completely unhinged!

. . .

this is what position sizing does.

it doesn’t make bitcoin “safe.”

it makes the amount of bitcoin risk in the portfolio smaller.

. . .

but there’s another problem hiding here.

**a fixed 30% bitcoin / 70% cash allocation is not a fixed amount of risk.**

* when bitcoin gets more volatile, that same dollar position gets much more dangerous
* when bitcoin calms tf down, that same dollar position gets less dangerous.

you can see that here. here’s the rolling realised volatility of that fixed 30/70 allocation.

[![](images/95aeb627f9a65906.png)](https://substackcdn.com/image/fetch/$s_!32rj!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F13d51e46-e068-455e-b683-667c6e012f68_799x456.png)

that fixed weight allocation had 60 day rolling annualised vol as low as 6% and as high as 43%.

its median was 17%, so it’s far calmer than 100% bitcoin.

but it ain’t stable.

**with a fixed allocation, we have controlled the average amount of risk - but not the risk we are taking right now.**

so...

**. . .**

## **second, give the allocation a risk budget**

**(instead of a fixed % allocation)**

instead of saying:

> *always own 30% bitcoin*

we say:

> *try to take about 20% portfolio volatility from bitcoin*

. . .

once a week (or once a month), look at how volatile bitcoin has been over the last 60 days.

if bitcoin has been going nuts recently, own less of it.

if bitcoin has been calm recently, own more of it.

. . .

let’s say we want 20% portfolio volatility from bitcoin.

* if recent volatility is 40%, we want to hold 50% bitcoin exposure
* if recent volatility is 20%, we want to hold 100% bitcoin exposure.

this is sometimes called **volatility targeting.**

and, if we do this, we can smooth out the volatility of our holdings.

[![](images/1be053f9beb7262f.png)](https://substackcdn.com/image/fetch/$s_!DTBh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F327aa2a9-7351-462d-a1f8-d9c11f9fff39_821x455.png)

the grey line shows the 60 day realised vol of the static 30/70 allocation - *see how it drifts away from the 20 vol target?*

the grey line shows the 60 day realised vol of the volatility targeted allocation - *see how it oscillates noisily around the 20 vol target and doesn’t drift?*

it doesn’t pin realised volatility to exactly 20%, of course. it only has a backwards looking estimate of vol and vol can move violently.

but it puts about 65% of rolling 60 day windows in the 15-25 vol band, vs only 48% for the bitcoin/cash mix.

. . .

[![](images/2e45b71a88db6489.png)](https://substackcdn.com/image/fetch/$s_!phxN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa6c4272-e1d8-449f-ab9f-052e38a9526b_802x633.png)

the blue line shows the volatility targeted bitcoin allocation.

the grey line shows the static 30/70 allocation.

**risk control changes the path and smooths risk. it doesn’t magically remove risk.**

. . .

> ***what can we do next?***

we can let another asset with similar sensitivities do some of the work whilst diversifying our risk.

and we can take advantage of bitcoins inefficiency to add a slow timing rule to reduce our bitcoin allocation when conditions look bad.

. . .

## third, let gold do some of the work

gold is an old monetary asset.

people have treated it as a store of value for a very long time.

bitcoin is a newer more speculative digital asset.

neither thing is always going to save you from every bad outcome.

but both are likely to behave slightly differently to risk assets when people are freaking out about inflation, currency debasement or other monetary shenanigans, or other systemic risk.

. . .

you might think of gold as bitcoin’s sensible older brother.

it ain’t really.

gold does weird shit too.

and neither asset is a reliable hedge against every economic bad thing that can happen.

but they are different enough that it’s worth sharing your risk budget for “weird monetary stuff” between the two assets.

. . .

bitcoin is much more volatile than gold.

and we want a roughly even split of volatility risk, not capital, in each asset.

so every week:

* estimate recent bitcoin and gold volatility, plus how much they have been moving together
* scale each asset to contribute roughly equal volatility to the portfolio
* scale the whole thing up or down to a 20% volatility target *(or whatever you choose)*

. . .

so, if bitcoin vol is 80% and gold vol is 16%, the starting equal risk mix is about 17% bitcoin and 83% gold.

then you’d scale that little mixture to your total risk budget for weird monetary stuff.

here’s what the allocations would have looked like over time, targeting 20 vol. (i’ve used gld as the gold proxy here.)

[![](images/a062794ebe708f89.png)](https://substackcdn.com/image/fetch/$s_!ow35!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff682d76c-95a0-4836-970e-e6a72c58a6d1_802x455.png)

so our question here becomes:

> ***if we are willing to take about 20% risk, is there a more efficient way to spend that risk budget than bitcoin alone?***

[![](images/5e46ac4ecd8451d7.png)](https://substackcdn.com/image/fetch/$s_!widj!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F74c45333-363f-4c2f-b7ea-c3d3aceb7dc1_790x463.png)

[![](images/cfc5b64f4cede217.png)](https://substackcdn.com/image/fetch/$s_!Of6L!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe2530950-7df3-496f-8fa2-a37776b741f9_823x633.png)

* the bitcoin/gold sleeve returned 29.5% with a 1.27 sharpe ratio.
* the bitcoin only sleeve returned 24.4% with a 1.08 sharpe ratio.

. . .

the diversified sleeve’s max dd was still 39%.

which is a useful reminder than **diversification is not a promise that the scary part goes away.**

we’re just trying to build an allocation that might help us in certain situations concerning monetary shenanigans, and avoid getting all of our risk from the same thing at the same time.

. . .

> what else can we do?

. . .

## fourth, add an (optional) defensive trend rule for bitcoin

the bitcoin/gold sleeve is better diversified.

but it will still own bitcoin through an ugly downtrend.

that’s ok.

often we can’t do much about that.

but sometimes we can.

bitcoin tends to show weak trend effects.

so we can try a really simple trend rule like this:

* compare bitcoin’s price today with its price 365 calendar days ago
* if that 12 month return is positive, keep the normal bitcoin allocation
* if it is zero or negative, hold only 25% of the normal bitcoin allocation.

[![](images/3d67d233c9d27d1b.png)](https://substackcdn.com/image/fetch/$s_!MZly!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F849f5499-2f2a-4d7c-8b20-1f801e4f2fb0_813x450.png)

[![](images/ac93912bff8d6e35.png)](https://substackcdn.com/image/fetch/$s_!JYTm!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fabca05e2-f9fc-4b64-9669-633532274599_789x622.png)

historically that trend rule:

* reduced the max drawdown from 39% to 32%
* improved full-sample sharpe ratio for 1.27 to 1.33
* increased cagr from 29% to 31%

. . .

that’s not spectacular. and certainly not a reason to get carried away.

there are only 11 state changes, so the sample is certainly not large enough for us declare that we’ve solved bitcoin timing.

but we know bitcoin has tended to trend and this is a reasonable simple slow trend implementation.

. . .

there are other signals that you could use to time a bitcoin position:

* volume expansion
* short term reversal
* funding
* sentiment / flows

but these would increase turnover and turn a passive allocation into an active one.

so we ain’t gonna do that here.

. . .

> ***ok but how would you actually trade this?***

everything we’ve looked at so far ignored trading costs.

lets put some costs in and discuss how you’d actually trade it.

* for bitcoin, we’ll assume 15bp cost to trade each side
* for gld, we’ll assume 2bp cost to trade each side

. . .

[![](images/f9b126f8d4f61c02.png)](https://substackcdn.com/image/fetch/$s_!ughn!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F11077cae-f520-4eb5-b60d-89800e373721_793x597.png)

costs reduce the total CAGR by 28bp.

that’s not a lot.

but we should **always** try to reduce trading costs.

one way to do this is to make decisions less often. for example, we might decide to only make trade decisions monthly.

[![](images/17013e39c5e7ffe6.png)](https://substackcdn.com/image/fetch/$s_!WozS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F941d113d-6fb1-4741-a21a-1ad72c50477b_797x624.png)

that reduces our annual turnover by half and reduces the cost from 21bp to 12bp a year.

it also happened to have higher returns.

don’t get excited by that.

that’s just random.

. . .

making decisions less often is one way to reduce our trading costs. but it’s far from the best way.

we trade because we want to keep volatility in line and because we want to reduce risk in a bitcoin downtrend.

really, we don’t want to trade every week or every month. **we want to trade only when we have to.**

we don’t want to be making small adjustments to positions every week or month.

. . .

we can do this with a **no-trade zone.**

let’s say you look at the end of the week and the model wants you to hold $1,000 of bitcoin.

* do nothing whilst the actual position is between $900 and $1,100
* if the position is below $900, buy only enough to get back to $900
* if the position is above $1,100, sell only enough to get back to $1,100

and do the same for gold.

that is a 10% no-trade zone around each weekly target.

[![](images/d6af944bf8fff9d2.png)](https://substackcdn.com/image/fetch/$s_!cRJl!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Face3f7bb-41db-478a-8034-7f87ad909d20_810x637.png)

this 10% no-trade zone reduces turnover and trading costs by more than half.

that makes sense.

now we’re still being dynamic to changing volatility conditions and trend conditions, but we’re only trading when we really have to.

. . .

btw there’s nothing magic about that 10% range.

there’s just a balance to be made between the fact that wider bands reduce the cost drag, but worsen the tracking of the portfolio. and tighter bands increase the cost drag, but increase the tracking of the portfolio.

[![](images/43c8d174d02f4990.png)](https://substackcdn.com/image/fetch/$s_!Fj6C!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb871372d-82e9-423e-836c-f1e30541599d_812x577.png)

i picked 10% here because it removes half the trading cost whilst still tracking our weights pretty well.

a wider band would historically have done better - but that’s just luck. we shouldn’t let our risk run wild just because it happened to be lucky in a backtest.

. . .

so that’s it.

. . .

## the final trade

* use bitcoin and gold *(gld, gc futures, cfds or even some crypto wrapper)*, sized so they contribute roughly equal estimated risk
* scale the sleeve to the volatility you want (we used 20vol here)
* cut bitcoin to 25% of its normal allocation when its 12-month return is not positive
* make trade decisions weekly
* use a 10% no-trade zone when trading to target *(and only trade to the closest edge of the zone)*

. . .

it’s a more robust approach to a simple bitcoin / cash mix. and it performed better over the last 10 years.

more importantly we turned a raw bitcoin holding into something with:

* a defined risk budget
* a second diversifying source of risk
* a defensive slow trend mode
* a reasonable cost-aware trading plan.

. . .

it’s still risky though.

it still had a 32% drawdown at 20 vol.

but it’s a much more sensible way to own bitcoin than buying a huge pile and hoping you can stomach another brutal drawdown.

. . .

## colab notebook trade helper

codex and i created a colab notebook to help if you want to do this trade.

<https://colab.research.google.com/drive/1dtEGIO62dXIYqXx-jihLVnXzni8Uv7UR?usp=sharing>

you enter the parameters you want:

[![](images/6067cbf61b5a0683.png)](https://substackcdn.com/image/fetch/$s_!DaVL!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd0a14ce3-71d9-4ddb-a3d3-f57a9f5b3495_790x544.png)

and it will pull yahoo finance data and output the calculations and required exposures:

[![](images/c176484c602096c9.png)](https://substackcdn.com/image/fetch/$s_!9ZcW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff046ff5d-f49e-41d1-a88b-15eaa6b56ccd_557x721.png)

you can then enter your actual positions and prices you’re about to execute at and it will output a trade blotter for you *(and check that you are not executing at bad prices.)*

[![](images/ee64c5326f2fad84.png)](https://substackcdn.com/image/fetch/$s_!WrYK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9fccb7fb-af48-43e7-b224-d10572b5262b_1287x441.png)

. . .

that’s it for today.

much love as always.

. . .

beep . . . boop
