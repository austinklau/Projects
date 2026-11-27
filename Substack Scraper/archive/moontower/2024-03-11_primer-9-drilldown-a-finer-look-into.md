---
title: "Primer #9: Drilldown: A Finer Look Into Option Surfaces"
subtitle: "Implementation Unit #3"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-03-11T16:30:51.008Z"
url: "https://moontower.substack.com/p/primer-9-drilldown-a-finer-look-into"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 884
---

# Primer #9: Drilldown: A Finer Look Into Option Surfaces

*Implementation Unit #3*

*As [promised](https://moontower.substack.com/p/announcing-moontowerai), moontower.ai includes a primer which is being dripped 1 post a week right here on substack.*

Sign up to get early access [here](https://moontower.ai/).

---

The moontower.ai Primer is divided into 2 units: ***Conceptual*** and ***Implementation***.

To review, the **Conceptual Unit** which includes:

* *[Primer #1: Introduction](https://moontower.substack.com/p/primer-1-introduction)*
* *[Primer #2: The Nature Of Options](https://moontower.substack.com/p/primer-2-the-nature-of-options)*
* *[Primer #3: The Nature Of Edge](https://moontower.substack.com/p/primer-3-the-nature-of-edge)*
* *[Primer #4: Measurement Not Prediction](https://moontower.substack.com/p/primer-4-measurement-not-prediction)*
* *[Primer #5: Destination vs Path](https://moontower.substack.com/p/primer-5-destination-vs-path)*
* *[Primer #6: Prospecting Funnels](https://moontower.substack.com/p/primer-6-prospecting-funnels)*

The ***Implementation Unit*** thus far:

* *[Primer #7: Intro To The Funnel Process](https://moontower.substack.com/p/primer-7-intro-to-the-funnel-process)*
* *[Primer #8: Top of the Funnel: Cross-Sectional Fair Value](https://moontower.substack.com/p/primer-8-top-of-the-funnel-cross)*

---

# Drilldown: A Finer Look Into Option Surfaces

The top-of-funnel tools will narrow your prospects to a short list of names where you have a strong inclination of:

1. which assets to target
2. whether to be a net buyer or seller of options in the name
3. roughly where on the term structure you want to trade
4. roughly where on the skew you want to trade

Now it’s time to refine the exact maturity and delta range you want to target. For that, we turn to the suite of tools known as *Tickers*.

If the shopping list of assets you are targeting is related you may want to diversify and do the same trades across all of them OR you may want to trade them against each other. Either way, the *Pairs* tool allows you to make direct comparisons.

You are now drilling down into the suite of mid-funnel tools!

[![](https://substackcdn.com/image/fetch/$s_!inxn!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0e294dab-9ad1-4fc0-9a1e-7c4ed71d052d_346x368.png)](https://substackcdn.com/image/fetch/$s_!inxn!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0e294dab-9ad1-4fc0-9a1e-7c4ed71d052d_346x368.png)

Zeroing in on specifics!

Let’s take a tour.

# Tickers tools

Visit ***[Tickers](https://app.moontower.ai/tickers/BTC)*** to zoom in on a single name

#### **Term Structure & Forward IV Matrix**

While the Dashboard tool provides a low-resolution sense of whether the short or longer-dated tenors are relatively cheap/expensive, the term structure tool plots constant maturity IV (y-axis) against the time to expiry (x-axis).

[![](https://substackcdn.com/image/fetch/$s_!kkdJ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F62588f30-1ec6-4e46-a8a5-818288b16659_2118x832.png)](https://substackcdn.com/image/fetch/$s_!kkdJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F62588f30-1ec6-4e46-a8a5-818288b16659_2118x832.png)

SPY term structure at 12/15/2023

The forward IV matrix uses specific maturities to display every pair-wise forward IV.

[![](https://substackcdn.com/image/fetch/$s_!HkEW!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9de62f35-3ac9-4d74-888f-8e5f355d81a2_1149x406.png)](https://substackcdn.com/image/fetch/$s_!HkEW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9de62f35-3ac9-4d74-888f-8e5f355d81a2_1149x406.png)

BTC implied forward vol matrix on 12/15/2023

#### **Volatility Cone**

A volatility cone is a graphical tool to analyze the historical volatility of an underlying asset over different time frames. The cone plots volatility on the y-axis and the time to expiry on the x-axis.

* The cone is widest for shorter realized volatility windows reflecting the extreme impacts of large moves or a few unusually quiet days on short term realized volatility.
* The narrower section of the cone reflects the tendency of realized volatility to revert to a narrower range of possibilities when volatility is sampled over long periods.

By overlaying the term structure of implied volatility on the cone we can get a quick sense of whether the IV is statistically high or low compared to how the asset has moved over a similar time period.

[![](https://substackcdn.com/image/fetch/$s_!r8Sv!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f55aff6-d75f-41c6-b6c9-4f0a824e0463_698x320.png)](https://substackcdn.com/image/fetch/$s_!r8Sv!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f55aff6-d75f-41c6-b6c9-4f0a824e0463_698x320.png)

XHB vol cone for nearly 2 years of realized vol history as of 11/26/23

The blue line is the IV term structure. The other lines report realized volatility statistics for various time windows.

#### **Skew**

The top-of-funnel *Skew* tool displays the current level of normalized skew and percentile for the 10 delta and 25d calls and puts respectively.

The *Ticker* skew view offers a time series view. The user can select:

* ***Constant maturity*** chooses the closest maturity to the desired term
* ***Lookback period*** for the time series

[![](https://substackcdn.com/image/fetch/$s_!748T!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F47402bdd-a899-4955-b7cf-44165da74519_804x386.png)](https://substackcdn.com/image/fetch/$s_!748T!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F47402bdd-a899-4955-b7cf-44165da74519_804x386.png)

SPY skew time series as of 2/25/24

#### **Volatility scanner**

This tool mimics the *Top-of Funnel Volatility Scanner* but for a single name only. This allows the user to get a more granular look at fixed strike implied volatility changes per:

* **Specific maturity**
* **Delta bucket**: the tool finds the option closest to the 90 delta, 80d, 70d, etc to montor the vol change

The user can still select whether they prefer to see the changes:

* normalized by root(time) to a specific maturity
* in click or ratio terms

![](https://substackcdn.com/image/fetch/$s_!uzK2!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb073359a-97bb-4ff9-a8ca-aa186388fe82_1623x350.png)

IWM fixed strike changes on the morning of 2/26/24

#### **RV percentile vs VRP scatter**

This chart is the same as the [REAL](https://app.moontower.ai/real-vol) chart but for a single name’s history. It allows the user to see where the VRP has been for various percentiles of realized vol historically.

In the chart below we can see that that the SPY VRP is elevated when realized vol is in a low percentile. This is typical. This type of “cloud” chart makes it easy to see when pricing is unusual.

For example, on the right side of the chart we can see that the VRP was elevated even at high levels of VRP which we don’t expect. If you hover over those dots you can see they are the dates that lined up to the Silicon Valley Bank crisis dates in March 2023. High realized vol AND even higher implied volatility? That’s what systemic risk looks like in the options market!

[![](https://substackcdn.com/image/fetch/$s_!OakZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0cd56f51-9afa-4372-950a-ac926c56fa64_611x425.png)](https://substackcdn.com/image/fetch/$s_!OakZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0cd56f51-9afa-4372-950a-ac926c56fa64_611x425.png)

---

# **Pairs tools**

Visit ***[Pairs](https://app.moontower.ai/compare)*** to directly compare to names.

#### **Term Structure**

This tool displays 2 term structures on the same chart.

The user selects a ***normalize*** term (ie 60 days). Every point on the term structure is then divided by the 60 day IV allowing the user to see the term structures on the same Y-axis to compare relative steepness.

[![](https://substackcdn.com/image/fetch/$s_!3OA0!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa5c12fd0-7707-4ea8-9cc2-a0c53f5e675a_816x387.png)](https://substackcdn.com/image/fetch/$s_!3OA0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa5c12fd0-7707-4ea8-9cc2-a0c53f5e675a_816x387.png)

XLE vs XOP relative terms structures on 2/23/24

#### **Pair IV Scatter**

This tool allows the user to compare the IV of 2 names for a given constant maturity tenors.

* The user is able to select a **constant maturity** to compare.
* The scatterplot is color-coded by days to bring attention to various regimes.
* The lines represent the median as well as 25th and 75th percentiles of the IV ratios.

[![](https://substackcdn.com/image/fetch/$s_!9r9z!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb7b6222c-64bf-4fe7-972e-2e70c2b7b51e_865x566.png)](https://substackcdn.com/image/fetch/$s_!9r9z!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb7b6222c-64bf-4fe7-972e-2e70c2b7b51e_865x566.png)

Historical scatterplot of 30 day IVs for XLE and XOP as of 2/25/24

---

## References

* *[Colin Bennett on Vol Cones](https://notion.moontowermeta.com/vol-cone-shows-how-realized-is-more-volatile-than-implied)*
* *[Colin Bennett on Comparing Term Structures](https://notion.moontowermeta.com/comparing-term-structures)*
