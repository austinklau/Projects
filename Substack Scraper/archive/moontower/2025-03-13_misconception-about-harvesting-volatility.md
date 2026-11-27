---
title: "misconception about harvesting volatility"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-03-13T11:47:42.077Z"
url: "https://moontower.substack.com/p/misconception-about-harvesting-volatility"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 1050
---

# misconception about harvesting volatility

Friends,

A few things today:

1. addressing a misconception
2. practical trade riffing
3. another spreadsheet tool

### 1. A misconception about gamma-scalping

The final boss of all risk management is position sizing. Whether it’s owning tails, using stops, or hedging with anti-correlated assets it’s all managing your net exposure either locally or to a scenario based on shocking the portfolio.

That’s all delta-hedging to “scalp your gamma is”.

“But Kris, don’t I need to scalp the gamma to isolate the vol of an option trade?”

Technically, no.

By hedging your delta at various time intervals or as your position size breaches a threshold, you are first and foremost reducing market exposure risk. **You do this because you don’t want directional p/l variance to swamp the vol-driven reason for doing the trade. A byproduct of this is your hedges “sample the vol”.** If you hedge on the close every day and the market always comes back to unchanged after having large intraday ranges, you will sample a zero volatility. If you hedged intra-day you will sample a much higher volatility.

There’s no escaping the reality — **every option trader experiences their own realized vol** regardless of what the close-to-close volatility says unless they hedge close-to-close. If you benchmark realized volatility as close-to-close, you could think of your sampling as ‘volatility tracking error’ even though there is no “single volatility”.

Your hedges might sample the vol, but the intent is to cut risk, ie manage position size. You can appreciate this by considering the opposite extreme — you do option trades for volatility driven reasons but you never hedge.

What happens?

You are still trading vol. **The expirations are the moments when you “sample” vol.** The realized vol you experience is point-to-point volatility over longer stretches of time. It’s just hedging on a long interval.

You avoid that strategy not because it doesn’t isolate vol, but because it does so with unacceptable error bars. Remember, hedging is always a cost. It’s the price you pay to reduce p/l variance. If it was anything but that, then you’d have edge on your hedges and you should probably forget the options altogether and just trade deltas like a normal person.

There’s an important implication to this.

You can just trade vol without delta-hedging. To do that, you can just trade much smaller such that the error bars are acceptable. You could still do attribution as if you hedged daily to deduce whether you were doing a good job picking vol longs and shorts, but your actual results will have significant tracking error. If you are a retail trader you don’t have anyone to answer to other than your own tolerance. In [Retail Option Trading](https://moontower.substack.com/p/the-book-for-retail-option-traders), Euan explains how he trades straddles and doesn’t delta hedge. He’s not crazy. He’s just trading smaller than he would if he hedged assuming a constant risk tolerance between the 2 possible approaches.

It’s also my approach. I don’t delta hedge my PA. When I put trades on, I make sure I’m comfortable with the notional underlying dollars not just the premium.

If you run a vol business, you want to maximize throughput on your edge to maximize ROI on what you’re good at. This will prescribe delta-hedging. That’s an efficient business decision to give the stakeholders the product they want, even if it costs you expectancy (again hedging is always a cost). But it’s a misconception to believe that you must delta hedge to isolate vol. It’s just that you’ve decided the cost to cut the variance is worth it.

In sum:

* you are trading vol when you trade options regardless of whether you delta hedge
* hedging is to reduce p/l variance
* a byproduct of that hedging is reducing the tracking error to some platonic notion of realized vol (like close-to-close)
* if the tracking error is tolerable, you can accept more variance, but trade smaller

In a related note, Andy [posted](https://x.com/dampedspring/status/1899939624853635350):

[![](images/49f614fe5ef5b4e6.png)](https://substackcdn.com/image/fetch/$s_!Uhwv!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe244daf6-b6b3-4a05-b3bd-c3df7e01275e_664x565.png)

I’d buy size on that. I wouldn’t consider hedging until I got at least 6 figures of volume on my hedge. But regardless of whether I hedge, I am trading vol.

### Related links:

*🔗**Risk Depends On The Resolution*** ([5 min read](https://blog.moontower.ai/risk-depends-on-the-resolution/))

This one has implications for long term investing.

*🔗**Volatility Depends On The Resolution*** ([8 min read](https://blog.moontower.ai/volatility-depends-on-the-resolution/))

How sampling affect the relationship to realized volatility

*🔗**the option market's point spread*** ([12 min read](https://blog.moontower.ai/the-option-markets-point-spread-part-2/))

This extends the concept to show that there are “multiple VRPs” and their interaction tells depends on momentum vs chop

---

### 2. Riffing on practical trade topics

*Topics on this livestream*

*Trade: I have some downside ammo because the April IBIT puts I bought last week. Using that ammo to sell more front week puts*

*1. rebalancing (silver and why I'm not keen to rebalance out of long bonds)*

*2. the prospect of further downside (keeping an eye on oil downside to bet on more weakness)*

*3. APP call spreads as a levered way to buy the snapback (and why they don't really look that attractive despite the payoff odds) 4. Converting strikes into standard devs to get a sense of proportion*

In this video I use moontower.ai analytics for:

1. *Discussing Citrini's [top trades for 2025](https://www.citriniresearch.com/p/25-trades-for-2025), as a backdrop for interesting vols in the the home builders sector, Disney and Comcast.*
2. *Disney shows potential for short calendars*
3. *CCI have high volatility premiums worth exploring.*
4. *XLE has held up well compared to the overall market and it's deferred vols might be attractive buys for a "catch up" trade if there's a second leg down*
5. *How the vol scanner tells you what strike vols are doing today and if it is a nice entry for your trade*
6. *The relationship between calendar spreads and vol changes -- the meaning of sqrt(time) scaling in terms of price*

I’ve gotten a lot of requests for that spreadsheet. You can find it below.

### 3. The position shock spreadsheet from the video

As usual, open the sheet, save a copy and have fun.

[![](images/107668d550f9a4d3.png)](https://substackcdn.com/image/fetch/$s_!uiKK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff72e19a4-0cf1-452a-897a-6c28a141babc_695x478.png)

Download and Save:

💾*[Moontower Scenarios](https://1drv.ms/x/c/91ff547124291e31/EeoUsvNE4mtIuzVxnlQSWwcB-FPcjzv37x_9QhNRyP7Waw?e=ANIdVd)*

Note: You only have to enter values on the ‘Master’ tab. The other tabs just do work. If you put a scenario date after any of the expiry dates it will give errors (which is the correct behavior).

Stay groovy

☯️
