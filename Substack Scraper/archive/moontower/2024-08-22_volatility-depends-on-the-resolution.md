---
title: "Volatility Depends On The Resolution"
subtitle: "How realized volatility depends on sampling frequency"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-08-22T12:55:07.867Z"
url: "https://moontower.substack.com/p/volatility-depends-on-the-resolution"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1819
---

# Volatility Depends On The Resolution

*How realized volatility depends on sampling frequency*

Friends,

Today we jump into another large learning post including a chart book and commentary.

In this document, you will:

* learn to compute realized volatility
* appreciate the difference between the sampling window and lookback
* learn to annualize realized volatility
* examine market data to see how realized volatility varies with the sampling period

[bong rip]

Let’s cook…

I was able to fit the whole post except the chartbooks in the body of this email but here’s the link to the full post. It’s better formatted and colored there. Again, the chartbook is too large for substack.

#### **🔎*****[Volatility Depends On The Resolution](https://resources.moontower.ai/volatility-depends-on-the-resolution)***

## **Introduction**

These short posts explain the relevant computations. If you have ever computed a standard deviation, you are 99% of the way there.

➕**Computing Realized Volatility**

It’s common to compute realized volatility or the standard deviation of returns.

[![notion image](images/3fb6d8bd185ab968.png "notion image")](https://substackcdn.com/image/fetch/$s_!sNRC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc4eeb308-2c56-4a40-b55f-48e6006b58f6_2000x1695.png)

* The formula commonly uses daily closing prices (ie daily returns). That’s the **1** in the formula. However, we can sample the volatility using longer windows. If you chose **5** instead of 1 you are “*sampling the volatility **weekly instead of daily***”.

* **N** represents the lookback. The larger the **N** the larger the sample size.

* Since volatility is only sampled on business days:

  + a lookback that samples the vol *weekly* will have an N of about 52 in a year while a lookback that samples the vol *daily* will have 251 samples in a year
  + the longer your sampling period, the smaller the sample size for a given lookback

**A word on μ in the realized volatility formula**It is not uncommon for traders to discard μ which is equivalent to setting it to zero. The easiest way to appreciate why is to imagine a stock whose logreturn is exactly 2% per day. The daily deviation from the mean logreturn of +2% would be 0, in turn, rendering the realized volatility measure zero! If a stock went up (or down) 2% per day and we concluded that volatility is zero, then it’s fair to say the measure is broken. By “de-trending” the formula by ignoring μ, you get a less biased measure. In practice, this matters less over shorter lookbacks where the “drift” is a smaller component of the volatility. If your lookback periods are long, the drift becomes significant. If the SP500 has an annual drift of +9% with a standard deviation is 16% the drift is a substantial portion of the volatility. The impact is an order of magnitude smaller for shorter lookbacks. On a daily basis the drift is 3 bps while the volatility is 100 bps.

🗓️**Annualizing Realized Volatility**

To be repetitive, take note of the two time periods involved:

1. The **sampling** window This can be daily, weekly, monthly, annual returns. It can even be a return based on ***tick*** vols (hourly, minutely…)

2. The **lookback** period This is how far back in time we are sampling returns

For example, we can sample:

* daily returns for the past month or year

* hourly returns for the past day or week

The **lookback** determined the sample size.

The **sampling** window determines our **annualization factor**.

![notion image](images/85b7a7f776f6a2ad.png "notion image")

💡**Annualization factor examples**

* **daily** = √251

* **weekly** = √52

* **monthly** = √12

* **hourly** = √(251 x 6.5) = √1631.5

\*You can go crazy with this if you want. There are days when the markets close early, the number of periods varies with leap years or what day of the week January 1 falls on. But maintain a sense of proportion. Any error do to these differences will be swamped by the fact that all implied vols and realized vols are imperfect measures because time itself is linear while event or voltime is not. See *[⏳Understanding Variance Time](https://resources.moontower.ai/understanding-variance-time)*

You simply cannot exhaust how deep you can get into this. Where you draw the line depends on your strategy. 99.5% of strategies are robust to the approximations above.

Now we compute realized volatilities on actual historical prices to see what we can learn.

## **Data Exploration**

#### **Setup**

Since we want to compare the effect of sampling period on realized volatility we will keep the lookback period constant.

As a reminder, if we computed daily volatility for the past 6 months:

* the sampling period is daily or 1 day

* the lookback is 6 months

We call this *“6-month realized sampled daily”*

Since volatility tends to “cluster” (low vol periods follow low vol periods and high vol periods tend to follow high vol periods), option markets for short or even medium terms maturities will give more weight to recent realized volatility. If you were pricing a 3-year option then you’d be more inclined to examine longer a longer lookback which smooths out the sharper peaks and valleys.

**This idea is echoed in the concept of a “vol cone”**

[![via Colin Bennett’s Volatility Trading](images/d32aa596803014d0.png "via Colin Bennett’s Volatility Trading")](https://substackcdn.com/image/fetch/$s_!9elJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F86b8477c-11bc-47c4-8628-c9aaaf354c28_2000x2061.png)

via Colin Bennett’s *[Volatility Trading](https://notion.moontowermeta.com/vol-cone-shows-how-realized-is-more-volatile-than-implied)*

[![GLD Vol cone on 8/21/24 (courtesy of moontower.ai)](images/6cb63403b8035f76.png "GLD Vol cone on 8/21/24 (courtesy of moontower.ai)")](https://substackcdn.com/image/fetch/$s_!DZVE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd610657f-e00e-454c-97b3-b639e6092c63_2000x1333.png)

GLD Vol cone on 8/21/24 (courtesy of moontower.ai)

For our data exploration, we will

1. use constant lookback of 40 business days which is close to 2 months worth of trading days. We call this *“**40-day vol**”* .

2. sample the vol using daily, 2 day, 5d , 10d, and 20d windows.

   1. This maps to ***40-day vol*** being computed from samples of the following quantities respectively:

      * daily (n = 40)
      * 2 day (n = 20)
      * 5d (n = 8)
      * 10d (n=4)
      * 20d (n =2)

3. compute ***40-day vol*** for each business day from 1/2/2013 until 8/16/2024 (>11.5 years)

#### **Example using AAPL**

Let’s step through an example with **AAPL.**

1. We compute the realized vol for the 40 day lookback at with carious sampling windows.

   1. In the snippet below, we also compute the ratio vols from each sampling period to the realized vol computed from daily samples

      [![notion image](images/7c4e370c7e1871b4.png "notion image")](https://substackcdn.com/image/fetch/$s_!Z3BR!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbb7c444f-03ef-4cac-a8f5-043e7e63ca5c_2000x1143.png)

2. Scatterplot the ratio of 40-day realized vol sampled at different frequencies vs 40-day realized vol sampled daily

   1. A point on the **black dotted line** means the 40-day vol sampled daily was the same as the 40-day vol at the respective frequency
   2. If a point is above the line, the vol sampled at a slower frequency is higher than the vol sampled daily (you might interpret this as a market that was trending. For example if a market went up 1% per day, then the daily vol would be about 16% but the 5d vol would be approximately 5% x √52 or 36%!
   3. The regressions show that vol sampled at slower frequencies is lower than vol sampled at a higher frequency.

      [![notion image](images/937d85310e1d394d.png "notion image")](https://substackcdn.com/image/fetch/$s_!FnGd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0ddc9309-a54a-4247-b956-bb02de3d4dcd_2000x1218.png)

3. Compute the aggregate stats for over 11.5 years There are 2 observations worth noting:

   1. The longer the sampling period, the lower the vol for the same 40-day lookback

      [![notion image](images/6b5ae99709fad166.png "notion image")](https://substackcdn.com/image/fetch/$s_!ics9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F696f2dfe-b329-4e52-bf19-427f3b7b9e90_2000x581.png)
   2. The standard deviation of that ratio grows with the sampling period. If sampling periods for the same lookback differ greatly there will be more variation in the measured realized vols relative to each other! The variation in the ratio by sampling period is easily seen with box-and-whisker charts

      [![notion image](images/6ad35658465c6084.png "notion image")](https://substackcdn.com/image/fetch/$s_!edJc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F62cf95fa-0f48-409f-b7bd-6c56aebec980_2000x1221.png)

**[See the [main post](https://resources.moontower.ai/volatility-depends-on-the-resolution) for Chartbooks for various tickers]**

## **Concluding thoughts**

The most general results applied to every symbol:

* For a given lookback, less frequently sampled vol for a given lookback is biased lower. This echoes an earlier post ***[Risk Depends on the Resolution](https://blog.moontower.ai/risk-depends-on-the-resolution/)***

* However, in every case, the slower the sampling frequency (ie every 4 weeks instead of every 1 week), the more volatile the realized vol itself is compared to the daily sampled vol.

These results reinforce an intuitive idea: the longer your sampling period, the smaller the sample size for a given lookback, therefore:

> ***The more frequently you sample vol the faster you converge on a better estimate of the volatility***

If you only looked at annual returns it would take many years to get a sense of how volatile an asset or strategy is. **This is also why evaluating investment managers on monthly returns is dangerous.** It hides the risk.

Assorted observations:

* Periods when less frequently sampled vol give us a **higher** realized vol indicate trending (long option player will have wish they hedged less frequently or on a lower delta and vice versa!)

* Option traders think in straddles for shorter dated options but in vol for longer dated vols. Vol-thinking prompts you to ask “will this thing move X% per day” for the next year vs can this stock move 5% in a month. There’s a puzzle embedded in this revelation — the long gamma trader will conclude they should hedge daily to “capture” the higher vol, but a non-option trader may conclude that this is an argument for mean reversion on shorter time scales.

* An interesting scenario to filter for would a situation where **realized volatility sampled slowly (ie weekly) was higher than higher frequency sampled vol for the same look back.**

  + Like the earlier example of a stock that goes up 1% a day (16% realized vol sampled daily) vs >30% vol sampled weekly.
  + The reasoning here is: if the vol market is more focused on higher frequency sampled vol to price options it might underprice implied volatility.
  + I used the [moontower.ai](http://moontower.ai/) backend to filter for scenarios in a few names where monthly realized vol sampled every 3 days was higher than monthly realized vol sampled daily. I called the ratio “Trend Premium” so I filtered for situations where it was > 1.

    - I then filtered again where the options were cheap — a VRP < 1 (the RV in VRP coming from daily samples, making this analysis conservative)

This was an example from QQQ over the last 2 years.

*The left chart highlights VRP < 1 AND “Trend premium” > 1*

[![notion image](images/bb2dcf5ed73c8abb.png "notion image")](https://substackcdn.com/image/fetch/$s_!iXCs!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff85dc786-f289-4226-8159-21f27f546dc7_2000x592.png)

*The right chart shows how the lagged VRP a month later (so what is the ratio of IV today divided by the realized vol that was eventually realized)*

The realized vol underperformed the IV more than it usually does. So much for that. (I actually toggled through a bunch of names in this way but just eyeballing I couldn’t see a bias one way or the other. A sample of 2 years plus using overlapping data as it’s rolling windows is not exactly a proper study on this idea. The overlapping windows is not an issue for the general study earlier in the post which really just tries to understand the relationship of RV sampled at different frequencies for the same lookback. Overlapping windows does shrink your sample size if you are mining for a signal as I was flailing with this “Trend Premium” filter)

* Finally, here’s a summary table of the 40-day realized vol sampled daily for the past 11.5 years from our studies:

  [![notion image](images/93117420f1a9d5af.png "notion image")](https://substackcdn.com/image/fetch/$s_!eezw!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb7b7c405-e82e-4097-9604-d9e0fee221d6_2000x1752.png)

☮️

Stay groovy

---

If you got this far, you are a paying sub. It’s super appreciated and makes it easier to justify writing these long posts.

**You can help moontower grow by referring even 1 person.**

Use the affiliate link from this button and you accumulate credit towards comps:

[Refer a friend](https://moontower.substack.com/leaderboard?&referrer_token=156rf&utm_source=post)

Just copy and paste this to your friend:  
  
***Yo you should check this moontower substack out…it’s a total brain upgrade and most of the material is 100% free (although I pay because the paywalled stuff blue meth)***  
  
 And there’s always these other upgrades if they suit:

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=147985648)
