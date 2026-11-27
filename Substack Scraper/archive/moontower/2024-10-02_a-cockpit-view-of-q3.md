---
title: "A Cockpit View Of Q3"
subtitle: "Moontower Munchies #82"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-10-02T12:03:27.651Z"
url: "https://moontower.substack.com/p/a-cockpit-view-of-q3"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 981
---

# A Cockpit View Of Q3

*Moontower Munchies #82*

Friends,

[![](images/d5587a3f08681117.png)](https://substackcdn.com/image/fetch/$s_!8D3J!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F41e53333-f3d1-41f9-ba06-5e21438d4b6a_2214x693.png)

moontower cockpit

I recently built this cockpit view to see what’s going on in markets. I’ll be iterating on it as well as creating a page to incorporate my portfolio so I can do some high level bucketing by asset class, vol weights, and portfolio correlation. It won’t take much to get it to a suitable template for the personal account.

I’ll probably add proxy benchmarks to mimic private fund holdings that hold public securities. However, there won’t be accounting for angel investments. I hold them at cost on the spreadsheet and at 0 in my brain regardless of their “valuation”. If anything hits, I figure my kids will thank me one day. If not, and I trained them well, they’ll drag me over the foregone beta return. They own a lookback option on our sense of guilt. That goes beyond finances I’m sure.

We’ll talk about the cockpit view briefly before using it to describe Q3.

**1) Columns Worth Clarifying**

1. **Change**: Logreturn (%) from the previous close (current data).
2. **Closing Vol Snapshot**: Implied volatility as of T-1, includes:

   * **30d IV**: Implied volatility for the next 30 days.
   * **90d IV**: Implied volatility for the next 90 days.
   * **30d VRP**: (Forward-looking 30d implied volatility) / (1 month realized vol) - 1
3. **Return Z-Score**: Normalized asset return based on implied volatility from a week, month, or quarter ago.
4. **30d IV Change**: Change in 1-month constant maturity IV over the past week, month, quarter
5. **Returns (weekly, monthly, quarterly)**: Asset returns for the specified periods,
6. **RV (Realized Volatility)**: Annualized historical volatility calculated using daily log returns. Monthly RV is computed using 21 days of data for example.
7. **Lagged VRP**: Ratio of realized volatility that transpired compared to implied volatility from a month or quarter ago for example.
8. **Correlation to SPY**: return correlation for specified lookback
9. **Beta to SPY**: computed as realized vol ratio x correlation for lookback

#### 

#### 2) Some insights from the cockpit view

* 30d IV is up across the board on weekly, monthly, and quarterly time frames despite asset return also being up everywhere except oil.   
    
  I bought oil and sold stocks back on 9/11/24 when it seemed like a nice rebalance entry. I was wrong on the oil vol sale, but right on direction…I synthetically sold puts in oil vs selling railroad shares (CP)…see *[commodity kamikaze](https://moontower.substack.com/p/commodity-kamikaze)*

[![](images/99e714b41a122d41.png)](https://substackcdn.com/image/fetch/$s_!kM0g!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff2af26eb-dea7-4719-a766-91f48070521d_2400x1240.png)

* Short vol did well last week (see lagged VRP) in US index and sector index. It got WRECKED in China ETFs with weekly return Z-scores greater than 3 standard deviations (Return Z-Score column).
* Quarterly returns in SPY and IWM were close to 1 standard deviation (return / implied vol from 3 months ago). QQQ flattish as gains in TSLA, AAPL, META were washed by flat or losing results in semis, MSFT, AMZN.
* Bonds unsurprisingly had a strong quarter with rates falling *but the lagged VRP showed vol was overpriced*.
* The euro, yen, and gold all rallied strongly against the dollar this past quarter. BTC was flat.
* XLU (utilities) were the strongest SPX sector but utilities have bond-like properties so they seemed to inherit both the stock and bond rally. Their trailing correlation is low being pulled in opposite directions by SPY and TLT.
* The trailing 3 month realized vol performed well compared to how implieds were priced in late June. The August 5th chaos made its mark.

While I got the USO vol trade wrong, the GLD short vol idea carried well.

I threw [this](https://x.com/KrisAbdelmessih/thread/1841155406300921965) on Twitter yesterday:

*The discomfort of short vol (this might have something to do with why it often pays):*

*On 8/16, I wrote about the GLD Nov 232 ATM call looking fat over 17% IV*

*The call was ~$9.40*

*Shorts have made nearly $2 on delta-hedged basis*

*But notice what's uncomfortable...*

[![Image](images/3f0103bc740b3f08.png "Image")](https://substackcdn.com/image/fetch/$s_!XZ47!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fec0f1a0a-d96a-4f79-966c-e908b7b84cf3_680x536.png)

*GLD is up nearly 5% since then (as of 9/30)*

*Strike vol did come in hard and stay subdued for about a month after I wrote the post.*

*It's recovered recently but the strike vega is much smaller with over a month elapsing & the call being .81d (not ATM anymore)*

#### 3) Using Excel to pull stock data

A 1-minute video:

Lots of fields:

[![Click Insert Data to View a List](images/cc67b149b84f34fb.png "Click Insert Data to View a List")](https://substackcdn.com/image/fetch/$s_!2Ckg!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fde381dc0-3ca4-45fc-9e99-d48e9e6c993f_523x624.png)

[via Howtogeek.com](https://www.howtogeek.com/703580/how-to-use-the-built-in-stocks-feature-in-microsoft-excel/)

There’s even a [stockhistory() function](https://www.xelplus.com/excel-stockhistory-function/).

---

I hope the cockpit view inspires your own ideas. We will be bringing a very similar version to [moontower.ai](https://www.moontower.ai/)

If you use options already, definitely check it out. It’s option trader goggles. Vol traders already understand the lens but if you are a directional or fundamental trader who is even curious about options the [Primer](https://moontower.substack.com/p/primer-conclusion-bringing-it-all) and [Mission Plan](https://moontower.substack.com/p/recapping-the-mission-plan) docs offer surgical ways to expressing your views. And if the cockpit is any indication, option metrics alone are useful for thinking about risk and opportunity even if you don’t trade options.

That’s the premise of *[Option Analytics For All](https://blog.moontower.ai/option-analytics-for-all/)*.

Some headings from that post:

#### *Option Surfaces As A Unique Source of Market Intel*

* *The typical use of option analytics*
* *Intelligence from options markets*
* *A Brief Detour into the World of Indicators*
* *Option analytics as indicators for non-option users*

Stay Groovy

☮️

---

[Refer a friend](https://moontower.substack.com/leaderboard?&referrer_token=156rf&utm_source=post)

---

### **Need help analyzing a business, investment or career decision?**

Book a call with me.

It's $500 for 60 minutes. Let's work through your problem together. If you're not satisfied, you get a refund.

Let me know what you want to discuss and I’ll give you a straight answer on whether I can be helpful before we chat.

I started doing these in early 2022 by accident via inbound inquiries from readers. So I hung out a shingle through the Substack Meetings beta. You can see how I’ve helped others:

*[📲Book A Meeting](https://notion.moontowermeta.com/book-a-meeting)*

---

#### **Moontower On The Web**

📡*[All Moontower Meta Blog Posts](https://notion.moontowermeta.com/all-moontower-meta-blog-posts)*👤*[About Me](https://notion.moontowermeta.com/about-me)*

***Specific Moontower Projects***🧀*[MoontowerMoney](https://moontowermoney.com/)*👽*[MoontowerQuant](https://moontowerquant.com/)  
🌟[Affirmations and North Stars](https://notion.moontowermeta.com/affirmations-and-north-stars)  
🧠[Moontower Brain-Plug In](https://notion.moontowermeta.com/moontower-brain-plug-in)*

***Curations**  
✒️[Moontower’s Favorite Posts By Others](https://notion.moontowermeta.com/moontowers-favorite-posts-by-others)  
🔖[Guides To Reading I Enjoyed](https://notion.moontowermeta.com/guides-to-reading-i-enjoyed)  
🛋️[Investment Blogs I Read](https://notion.moontowermeta.com/investment-blogs-i-read)  
📚[Book Ideas for Kids](https://notion.moontowermeta.com/book-ideas-for-kids)*

***Fun***

*🎙️[Moontower Music](https://notion.moontowermeta.com/moontower-music)  
🍸[Moontower Cocktails](https://notion.moontowermeta.com/moontower-cocktails)  
[🎲Moontower Boardgaming](https://notion.moontowermeta.com/moontower-boardgaming)*

### **Upgrades**

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=149362687)
