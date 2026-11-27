---
title: "when vertical spreads are traps"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-10-02T11:49:22.210Z"
url: "https://moontower.substack.com/p/when-vertical-spreads-are-traps"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 2577
---

# when vertical spreads are traps

Friends,

Vertical spreads in highly skewed markets are tricky little devils.

I explain why in this short clip.

If you prefer reading and **emphasis** instead of audio and intonation, I got you covered:

*VIX call spreads always look cheap. If VIX is at 15, the market views the 30 strike and the 31 strike as essentially the same option. Yes, they’re a dollar apart, but if you get there, they’re both exploding. A cheap call spread reflects the fact that these two options are basically indistinguishable.*

***If the VIX rises, that call spread doesn’t behave as if it has much delta—it’s frustrating. If you buy an upside call spread in VIX, the only way you’re going to really get paid is if you hold it through expiration and we finish above 30.** **On a mark-to-market basis, it never gets very juicy.** You’ll buy the call spread for a nickel, watch the VIX future go to 27, and the spread is still only worth 20 cents. You expect it to be worth 40 cents, but it’s only 20. That’s because as the future rises, call skew is also ripping higher.*

*The same thing happens in natural gas. Upside call spreads look cheap, but they don’t perform when the market rallies. Distributionally, cheap call spreads are equivalent to expensive put spreads. What’s an expensive put spread saying? That the most likely home for the asset is lower. That’s exactly how VIX operates. The skew in VIX says, “Yes, VIX is 16, but it’s probably going to settle at 13.” There’s no money in betting on 13 because it’s already baked into the surface.*

*Similarly, the market will happily sell you the 30–31 call spread because it assumes VIX isn’t going to expire above 30. Expensive call skew is bearish. Think about GME: when GME call skew rips higher, the stock is rallying, but call spreads get really cheap. The market is effectively telling you the most likely outcome is that the stock goes lower. It’s a meme stock, it’s a short squeeze—the most probable scenario is much lower prices.*

***Skew isn’t exactly contrary—it doesn’t mean people are buying calls because they think the stock is going down. It’s more that they’re buying calls instead of stock because they don’t want hard delta exposure. They suspect the asset is probably going down, but there’s some chance it goes much higher. That’s why they buy calls rather than the stock.***

I think the best examples of this dynamic are highly skewed underlyings such as:

* winter nat gas
* assets that moon when the market is stressed, but since the world hasn’t ended yet, they are expected to revert. Think oil during Middle East tensions or VIX.
* Meme names during a pump. The price makes no sense, but there’s no limit to arbitrage on the upside so it can do whatever it wants before reliably heading lower.

As a commodity option trader, I’m deeply familiar with these distributions because commodities are vulnerable to short-term squeezes. Physical delivery is an abrupt reminder that prices must converge to reality. You either close your short or be ready to rent a truck.

I’ve written about strongly skewed distributions in nat gas in the context of H/J or the [widowmaker](https://blog.moontower.ai/what-the-widowmaker-can-teach-us-about-trade-prospecting-and-fools-gold/). I talked about the [cotton squeeze](https://blog.moontower.ai/how-i-sold-cotton-at-an-all-time-high/) of 2011. In 2021, the r/WSB apes channeled the Hunt Brothers by locking arms and ripping silver higher. In the 3 business day stretch from the close of Wednesday, Jan 27 to Monday Feb 1, they took SLV up 15%, from $23.42 to $26.76

15% \* √(251/3) = 137% annualized vol

Considering SLV is normally around 30% vol, the apes had a successful coup. For a moment, anyway. 2/3 of the gain was wiped out on day 4 as the CME jacked margin requirements and, well, welcome to commodities. They’re not magic beans like low-float single-name paper.

I remember feeling quite frustrated that week. First of all, I was short a token amount of vol, but even small size is painful when implied vol shoots up 40 points. There’s a saying that vega wounds but gamma kills. This has not been my career experience and that was not a fun vol move. But you can’t waste time feeling bad. Chaos usually points to opportunity.

Usually.

Ugh.

More than the p/l hickey, this is what bothered the most — the market did an outstanding job of pricing the vol surface. I knew the apes barked up the wrong tree. Silver was going to go right back down but shorting it outright meant unacceptable path risk.

Instead, I looked at any number of put spreads that bet on mean reversion back to the $24.50 or $25 area. What I discovered was they had barely budged. Despite the stock being up 15% the vols roofed but the lower strike vols lagged considerably (put skew was smashed, while call skew popped). So the 27 and 26 puts were much higher vol than the 24s and 25s, making the put spreads expensive (and by option algebra, the call spreads cheap).

The market was offering barely more than even money on the stock falling 15%. That was basically the market’s base case. No point in betting on mean reversion. My instinct was fully baked into the surface.

Futures options markets are annoyingly smart (between a single CLOB and lower capital and regulatory requirements, the barriers to entry are lower in commodity options).

[See *[What Equity Option Traders Can Learn From Commodity Options](https://blog.moontower.ai/what-equity-option-traders-can-learn-from-commodity-options/)*]

If we circle back to my VIX options comments in the video, we can use option data from earlier this year to zoom in on how vertical spreads can be traps.

Let’s rewind to “Liberation Day”

Heading into the market close on April 2, 2025, VXX, the ETF that tracks the prompt VIX future, was trading about $50.

Just porting the pre-squeeze scenario in SLV I referenced earlier, when SLV was $23.42, the 24/26 call spread represented the 1-month .25 standard deviation/1.25 standard deviation call spread. My complaint is that the just OTM 1-standard deviation wide call spread (and by put/call parity, the put spread) barely moved.

What would be the equivalent 1-month call spread for VXX.

Using an at-the-money vol of 72% [we can use this formula](https://blog.moontower.ai/using-log-returns-and-volatility-to-normalize-strike-distances/) to compute the strike for a given standard deviation:

![](images/dff9364ec047dee5.png)

While Fed Funds was in the 4% range in April, I presume VXX doesn’t pay a short rebate so let’s call r zero.

S = $49.98

σ = 72%

t= √(1/12)

So for the .25 and 1.25 standard deviation strikes we get:

![](images/f23f2bd861fb0775.png)

Those exact strikes don’t exist. Let’s look at the closest call spread.

The May 2nd expiry has 29 DTE by the close of April 2nd. We find the **52.50/65 call spread**.

Let’s look at the call spread’s delta using a vanilla options model using the market’s implied vols (snapshot near the market close) on Thursday and Friday of that week when VXX had large up moves.

![](images/8e3c924b4acb68e8.png)

The call spread started at $1.88 with a .255 delta. You’d expect the spread to rally $.255 for each dollar increase in VXX.

`💡What about the gamma of the spread?`

`The spread started with .015 gamma. Meaning in a $1 move the spread delta should have went to .27. But a few things happen. First, we moved >$12 at which point the spread had no gamma anymore. So it starts with positive gamma, but it went away. But what the fact that even starts with positive gamma is going to make our finding even more shocking to a long call spread holder!`

What actually happened?

VXX went from $49.98 to $62.47 and the call spread “only” increased $4.70. It’s realized delta can be computed from the generic definition of delta:  
  
*change in option price per change in stock price*

Substitute *call spread price* for *option price*.

($4.70-$1.88) / ($62.47 - $49.98) = .226

The realized delta fell .029 deltas short of the model delta of .255

On April 4th, VXX rallied almost ANOTHER $12.50!

The call spread totally underperforms. On the April 3rd move, the call spread made $2.82.

The April 4th move was the same size, the model said the call spread delta was **even higher** than it was on April 3rd, and this time the call spread only makes $2.50.

The shortfall is .062 deltas!

Let me be blunt.

I did not cherry-pick these numbers. I thought back to the clip in the beginning and thought, I should demonstrate what I mean when I say the vertical spread’s mark-to-market underperforms and why choosing them really requires seeing them as a bet on where we will be on expiration and not in the interim. You are just trading delta, but with the wrong size. You’re not making as much as you thought you would on the move, but this was also predictable. That’s how I can say things like “VIX call spreads underperform their deltas”. I know, and now you know this is how it works.

The advanced discussion of this requires models that adjust deltas for spot/vol correlation. It’s overkill for casual option users and table stakes for vol traders running big option portfolios. The compromise is this field knowledge I’m sharing.

***When you buy a vertical spread where you short the skewed leg (in the SPX this would be buying a put spread where you sell the further OTM option), you should expect the spread to experience a smaller delta than the model suggests, especially when the move is sharp.***

It’s instructive to think about what’s happening in theoretical terms. Vol broadly went up 20 points on each of those trading days.

In this case, your 52.50 call went ITM. If you raise the vol of an ITM option, its delta goes from a higher number towards .50 because the higher vol means it’s less certain to be ITM.

Meanwhile, as vol increases, the OTM 65-call’s delta moves towards .50 from something lower because higher vol means it’s more likely to go far north of the strike.

Increasing vol pushes all deltas towards .50, which in turn narrows the delta of the call spread, which is just one option minus another.

`💡At extreme vol, like infinity, options go to arbitrage bounds and all calls will actually go back up towards 1.00. I’ve talked about arbitrage bounds a bunch of times before. I’ll leave you to think about what the upper bound of a call is and why that means it has a 1.00 delta. And if that’s the case, what’s the delta of any call spread?`

#### A sense of proportion on the delta underperformance

To anticipate the reader who wonders, “Eh, I still made money on the call spreads who cares about the delta shortfall?”, let’s check in with the delta-neutral vol trader who showed up with a knife (model deltas) to a gun fight (an understanding of vanna or how deltas change with respect to vol).

`💡On vanna`

`I have a reflexive distaste for this word for the same childish reasons teens say “I liked a band before they got famous”. Vanna is about spot/vol correlation and woven into every strand of a vol trader’s DNA. Understanding it is the key to trading path not terminal value. At the same time, with my Neanderthal floor background, even coming from SIG meant I never heard anybody use this word until the last few years where I’m now rolling my eyes at a concept that is no doubt important but treated like Solomon’s Key to profits.`

This is the same long call spread position but hedged to be delta-neutral using vanilla model deltas (ie deltas that overestimate how the spread will perform).

![](images/606a28c40eadbb70.png)

Losing $.36 on a delta-neutral call spread in a game where vol traders are vying for a penny of edge is a disaster. I don’t have words for $.76.

This gives you a sense of just how important a couple model deltas means to a giant vol book trading hundreds of names and strikes. And just how significant the delta underperformance really is.

That you can go “well I still made money on my long call spread” is a hint at how much loose change of edge gets falls between the couch cushions because people accept winning “not enough” when they’re right, but when they lose, there’s no such solace. The market-maker’s edge is subtle. It hides in small losses that people don’t even notice. If it announced itself boldly, people would stop trading just as they know enough not to borrow money at 20% rates. Something about shearing a sheep many times vs skinning it only once.

#### Vega

To round out our understanding, let’s look at the vega of the long call spread on each day.

![](images/46cdf969791114d1.png)

The outright vega flips from long to short as VXX rallied and the spot price was closer to your short 65 strike than your long 52.50 strike.

Being short 2 cents of vega doesn’t seem like much. In a normal name like SPY, where vol doesn’t rip around much, it’s probably just a 1 standard deviation error bar on your vol p/l. But VXX vol popped 40 points in 2 days.

But here’s the rub…if VXX falls, vol likely falls and you would have gotten longer vega as the spot price would be further from your short strike. In other words, you are structurally getting short vol in the cases where vol rallies and long it when it’s falling. In other words, your position has negative vanna just as it’s possible to have negative gamma. It’s just that your *sensitivity* to vol (ie vega) is changing with respect to the stock price instead of your *sensitivity* to the stock price (delta).

If you are long the skewed option and short the ATM option, you’d be *long* vanna. Remember how the cost of gamma is theta. Well, the cost of vanna is the differential in vol points that you pay to be long the skewed option.

#### Wrapping up

Cheap vertical spreads because of wide vol differentials are a hint that spot/vol correlations in a name are significant. It’s not free money for a vol trader. It’s not a discount you can outrun if you plan to trade path. If you bought it for a bargain, you will sell it at a bargain if you try to close it.

And if you hold it to expiration, your subject to the terminal distribution. Like SLV you often find out just why the call spread is so cheap. The name isn’t going to expire up near the short strike.

Manage your expectations based on what you are trying to capture with a particular trade expression.

**Post-mortem**

On May 2nd, VXX expired $61.01. The call spread expired at $7.51. You would have more than tripled your money.

[If you recall, I bought May VIX futures after Liberation Day because of what I considered an overly steep discount in the VIX futures curve relative to spot VIX. Being long this call spread because you expect VXX which was holding May VIX to “roll up” the curve would have been another way to express the long, but I also didn’t have the intention of holding it that long as I thought the future was an attractive pair with buying the ES futures.]

Stay groovy

☮️
