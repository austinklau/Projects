---
title: "deducing the market-maker's fair value"
subtitle: "On getting better option execution"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-10-30T11:27:26.127Z"
url: "https://moontower.substack.com/p/deducing-the-market-makers-fair-value"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 1810
---

# deducing the market-maker's fair value

*On getting better option execution*

Friends,

A question I got in the moontower.ai Discord:

***Execution question — when I have a combination position on like a straddle with wings and I decide to close it out early IB’s bid/ask and prices on the combination are often complete nonsense because of the wings being 0.01 or worthless with no clear bid/ask prices. Do people just manually calculate the limit price it should be — or do you click and sell out of the straddle part leg by leg? Basically what’s the elegant way to exit a position like this?***

This is an incredibly practical question. Allow me to generalize it in different words:

*How do I trade a package of options where the market widths of the legs obscures the fair price of the total package?*

I’m going to walk through an example to show you how to do this. In doing so, you’ll see that NOT understanding this process makes you a meal for market-makers. Let’s make you less delicious.

---

### The setup

On Monday, 10/27/25, I pulled up the GLD option chain for the Oct 31 expiry. The stock mid-market was $368.18.

Let’s say I want to buy a $50-wide call fly. I’ll pick the 317/367/417 call fly. The proportions for this recipe:

+1 317 call

-2 367 calls

+1 417 call

`💡The most this spread can be worth is $50 which occurs if the stock expires at the body of the butterfly — $367. The least it can be worth is $0 which occurs outside of $317 and $417. The value of the butterfly at expiry falls dollar for dollar as the stock goes from $50 towards the wings. So if the stock expires $367, the fly is worth $50, if the stock expires $375, the fly is worth $42 or $8 less than its maximum value, and so forth.`

With the stock trading $368.18, the $367 strike is close to at-the-money while the 317 and 417 calls are deep in-the-money and deep out-of-the-money, respectively.

This is a screenshot from IBKR. You can see from the annotations where I selected the specific strikes to display:

[![](images/af364c8a96422eb9.png)](https://substackcdn.com/image/fetch/$s_!flgC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2809ba48-49dd-4cc1-abd2-ea6fd9803b68_1437x640.png)

The columns and coloring are all customized. The Moontower Montage. Trademark pending. Just kidding, feel free to cop it.

These are the bid/asks for each of the strikes and the market widths explicitly stated.

**Strike Bid Ask Width**

317 50.80 52.05 1.25

367 5.15 5.35 .20

417 .02 .07 .05

First of all, what’s the implied bid/ask of the butterfly based on the NBBO of the legs?

Butterfly bid = 317 call bid - 2 x 367 call offer + 417 call bid

Butterfly bid = 50.8 -2 x 5.35 + .02 = **$40.12**

Let’s compute the screen offer.

Butterfly offer = 317 call offer - 2 x 367 call bid + 417 call offer

Butterfly offer = 52.05 - 2 x 5.15 + .05 = **$41.80**

The butterfly market***,*** if you trade bid to offer on every leg, is therefore:

***$40.12 - $41.80***

Notice that the market width of the fly, $1.68, is approximately the sum of the market widths of the legs, accounting for the proportion you must trade:

1.25 + 2 x .20 + .05 = $1.70

The butterfly mid-market is $40.96

*This 1-minute tutorial on how to build a complex order in IBKR, add it to your Quote Panel so you can see the package’s NBBO and route the order directly to the exchange’s complex order book (COB) where market-makers can compete to improve the bid or offer vs the incredibly wide NBBO:*

This brings us to the heart of the original question:

***If you are a buyer, what do you bid?***

Mid-market of $40.96 *might* be far from fair value since it’s an artifact of the wide 317 call market. We need to estimate our own fair value based on the displayed market to know a reasonable limit to bid. Which means deriving an estimate of fair value for each of the 3 legs.

We will tackle each leg in turn.

For readability, here’s the relevant data from the screenshot above, highlighting our 3 strikes:

[![](images/85ec37f37d904fa6.png)](https://substackcdn.com/image/fetch/$s_!8QxS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1c59b4c4-46d5-4c11-a242-982ca3b1e2fa_1150x724.png)

#### **367 call**

With the stock trading $368.18, the 367 call is in-the-money and therefore the higher delta option on the strike.

In general, we want to use the implied vols from the out-of-the-money option because they tend to have tighter markets as they need less padding for delta risk that market-makers incur when getting hit/lifted. In this case, the 367 call and put are both .20 wide. But we still stick to our rule — we use the OTM option IV to price the ITM option.

We see that the 367 put is 28.9% IV. We see that the 367 call is marked at $5.25, corresponding to 29% IV. We want to price the call with a 28.9% IV or .10 vol points lower. Since the vega on that strike is $.154 we should lower our estimate of the call to $5.235.

***367 call = $5.235***

While we are roughly at-the-money let’s also compute the implied funding rate based on the cost-of-carry. We will need this later.

💡For a refresher on the process, see ***[implying the cost of carry in options](https://moontower.substack.com/p/implying-the-cost-of-carry-in-options)***

*367 combo = fair value of 367 call - fair value of 367 put = 5.235 - 3.80 = **1.435***

*GLD synthetic future = 367 strike + 367 combo = 367 + 1.435 = **368.435***

*cost of carry (aka R/C or reversal/conversion) = synthetic future - stock price = 368.435 - 368.18 =* .255

[![](images/d7e822712afdd796.png)](https://substackcdn.com/image/fetch/$s_!O_tb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faa0110f6-0469-4fbd-9df1-128d7837d664_858x241.png)

Solving for r [with this calculator](https://www.moontower.ai/tools-and-games/implied-yield-calculator):

implied rate = **6.34%**

[This rate is higher than SOFR which means IF you could sell the call, buy the put and buy the stock you could make some quasi-riskless profit. I interpret this scenario as the calls are leaned higher than puts or the options market is pricing vs the stock offer rather than mid-market. The calls need to be about 8 cents lower relative to the put to imply a rate closer to SOFR or about 4.24%. The high rate is not the object of this post, but it does make me wonder what rates IBKR uses to back out its implied vols. I would expect the call IV to be much higher than the put IV if you use SOFR rates.]

Anyway, we are going with the 367 call being worth $5.235

#### **417 call**

You’d think we can simply trust the mid-market of this teeny call since the market is tight-ish, but what do you notice?

[![](images/2ae92ac972ea5f99.png)](https://substackcdn.com/image/fetch/$s_!tV87!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa9be5635-c111-4cdf-a54a-8467f86a0b4d_571x625.png)

The 417 call is marked at .05 rounding up from a mid of .045. But the 415 call which is a lower strike is offered at .05 which places an upper bound on the 417 call at .05 since you’d happily leg the 415/417 call spread for 0, the least it can be worth.

This no-arbitrage logic is basic trader hygiene for parsing strikes. Eyeballing the chain, I’d estimate the 417 call is worth .04.

`💡Option numeracy: Since our butterfly recipe only calls for 1 417 call the penny difference only changes our fair value for the butterfly by a penny, whereas any difference in our estimate of the 367 call (ie the body of the fly) influences the butterfly fair value by 2x.`

So far:

***367 call = $5.235***

***417 call = $.04***

On to the final option…

#### 317 call

This is the widest call market. The bid-ask is:

$50.80 - $52.05

But look at the put on the same strike:

.02-.05

We can use a fair value of .04 for the put, then put-call parity to compute the call.

🎮[Put-call parity game](https://www.moontower.ai/tools-and-games/put-call-parity-game)

***Call = Intrinsic Value + put + cost of carry***

Let’s start with the hardest part.

**Cost of carry = K-Ke⁻ʳᵗ**

t = DTE as fraction of a year = 4/365

r (from above) = 6.34%

cost of carry = 317 -317e^(-6.34% \* 4 / 365) = $.22

Back to put-call parity…

Call = (S-K) + put + cost of carry

Call = 368.18 - 317 + .04 + .22 = **$51.44**

#### **Pricing the butterfly**

We have all the ingredients.

Butterfly = 317 call - 2 x 367 call + 417 call = 51.44 - 2 x 5.235 +.04 = **$41.01**

Using our understanding of:

1. cost of carry
2. put-call parity
3. that OTM options are tighter and more reliable indicators of fair vols

we were able to estimate that the butterfly is worth about $41.01

### **Using this knowledge to execute**

Based on the NBBO of the legs, the butterfly market is:

*$40.12 - $41.80 with a mid-market of $40.96*

We estimate the butterfly to be worth $41.01 based on the liquid pieces of the chain and some logic. This estimate of course is endogenous to the markets the streamers made. It wasn’t a fair value based on some external analysis of the stock or anything else. Another way to say this is ***we deduced what the market maker’s fair value might be.***

Without stepping through our process, we are left to trust the mid-market of $40.96.

If we deduced correctly, here’s what to expect:

* If you bid $40.96, you won’t get filled. In fact, if you bid 5 cents through mid to $41.01, you won’t get filled. How high do you have to bid? Hard to say. If the most aggressive market maker needs 2 cents of edge per contract to trade, you are going to need to bid $41.09 or 8\* cents higher than fair value and 13 cents higher than mid-market.

  + \*There are 4 contracts per fly
* If you are a seller, you will get filled closer to mid-market since mid is “leaned” lower than fair value. You might get filled at $40.93

By deducing the option market-maker’s fair value, you can handicap how aggressive you need to be or when to expect a fill.

The most important reason to come up with a fair value is that you don’t blindly [bid/offer] into a [high/low] market. Earlier this year when I bought COIN straddles, I was wary of bidding into a wide market, so I used all these same ideas to figure out what straddle corresponds to a fair mid-vol (~66.5%) so I knew what I could bid given I was willing to pay up to say 67% vol.

I explained it all here:

### Wrapping up

Recapping:

* We used no-arbitrage logic to bound OTM option values to get a better estimate than mid-market
* We computed implied rates so we could take advantage of put-call parity to price deep ITM options based on a tight market in the OTM option of the same strike
* By pricing all the legs we estimated the package value, which is otherwise obscured by the sum of market widths on all the individual ingredients

In the process, you practiced many option concepts, bringing you closer to “seeing” like a trader.

***In practice, you increase your chance at buying at the lowest price a market-maker is willing to sell at and vice versa which is a robust definition of “best execution”.***

Stay groovy

☮️
