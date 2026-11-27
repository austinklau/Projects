---
title: "The price of a halted stock"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-05-22T11:31:16.403Z"
url: "https://moontower.substack.com/p/the-price-of-a-halted-stock"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 1498
---

# The price of a halted stock

Friends,

Last Thursday’s post called back the theme of when “[derivatives become the underlying](https://moontowermeta.com/if-they-ban-short-selling-derivatives-become-the-underlying/)”. We dove into how cotton options become the futures market when the circuit breakers kick in and [how those “synthetics” are priced](https://moontower.substack.com/p/how-i-sold-cotton-at-an-all-time).

This week we explore the case where index futures, ETFs and by inheritance any derivative on those names become the

*When a stock is halted, the premium or discount to any ETFs holding that stock computed using the halted stock’s “last” price before the halt implies the price the stock will open when it resumes trading. These situations were common during the dot-com heyday when stocks would be halted intra-day on pending news announcements.*

We will start with a numerical example of “implying” a halted stock’s price. From that process, we discover surprising features of how indices are constructed and priced.

### Constructing an Index

The SPX is an example of a market-cap weighted index. Larger companies get more weight.

Let’s construct a cap-weighted index with 4 hypothetical companies: A,B,C,D

1. The index is initialized on a snapshot date based on the market cap of each company.

   💡***Market cap** = share price x shares outstanding*

   *💡**Weight =*** market cap of *each* company / *total* market cap
2. To initialize the index to a desired level or price we divide the total market cap by a suprisingly-unfancy-word: the **divisor**. This is an arbitrary number that makes the initial index level whatever we want to set it to.

Here’s our index set to an initial index level of 100:

[![](images/e6700ad6a452077f.png)](https://substackcdn.com/image/fetch/$s_!GnAW!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbc8d3eef-1122-41d7-977c-aa5f8754928c_940x349.png)

#### **Basic mechanics to be aware of**

As stocks prices move around…

1. the **index weights change** as stocks’ market caps grow/shrink relative to the others
2. The divisor doesn’t change UNTIL there is a corporate action such as a merger, split, stock dividend (although cash dividends don’t affect divisors). In other words, **actions that change the** ***shares outstanding*** **affect the** ***divisor*****; price changes do not.**

It’s common for indices to be rebalanced 1 or more times per year. This re-syncs the weights to be in proportion to market cap as well as incorporating index add/deletes.

💡Note that add/deletes do NOT need to be executed during rebalances and can be announced and implemented off the regular rebalance schedule.

#### “Impact”

If stock B which has a 44.3% weight goes up 1% while we hold all the other stocks constant, the index will go up 44.3% \* 1% = .443% or 44 bps.

Another way to think of the “delta” of an index to a stock is its ***impact***. I don’t think this is a universal finance term but it’s what I was taught.

*Impact is the change in the index for a $1 change in a component stock’s price.*

If stock B goes up $1, the index will go up by $.59.

You can double check that by noticing that $1 is a 1.33% move in stock B.   
  
1.33% \* 44.3% = .59%  
  
The impact definition directly:

***impact = shares outstanding / divisor***

[![](images/eb45f333c51bfc42.png)](https://substackcdn.com/image/fetch/$s_!4qnE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6a252040-d9f8-49a9-8f40-72d978b25737_1186x306.png)

### Implying the price of a halted stock

In 2000, I worked as an assistant trader for SIG on the mezzanine of the AMEX where lots of ETFs were traded on the floor in the early 2000s. Not the options…the ETFs themselves. I stood next to SPY, BBH, and QQQ posts. These were large rings with many market makers. The ETFs were like a nickel wide back then.

Crazy, I know. Don’t forget to tip your friendly HFT shop before you shut down for the day.

I feel like stocks would get halted for news intraday constantly back in the dot com era. I found myself standing in the middle of the price discovery for those halts.

[![](images/67467a220f5432ad.png)](https://substackcdn.com/image/fetch/$s_!Zr7z!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3809c3a0-3ca7-4983-bf97-1c45f24ea5e4_966x1186.png)

snippet of a ChatGPT response

If YHOO was halted for “news pending” then you could look at QQQ to back out its implied price.

Your index computation or published NAV (as index arbitrageurs we computed our own NAVs, this was part of my job description when I was SPY clerk) is based on the last sale of all the basket constituents. This includes all the stocks that are actively trading as well **as the stale print from the halted stock**. This means the NAV is stale as well.

**Scenario:**

YHOO last sale before the halt: $38

YHOO “impact” measure in QQQ: $.60

QQQ NAV: $44

QQQ current mid price: $46.25

*Where is YHOO stock price implied?*

YHOO stale price + [QQQ premium/discount] / impact

= $38 + (46.25 - 44)/ .60

= $41.75 or up nearly 10%

This is just another example of a derivative, in this case an ETF, being the price discovery method for an underlying that is not trading.

**🍭Bonus example: A way to short a stock you can’t borrow**

Buy the stocks in basket in their correct proportion minus the hard to borrow name and sell the corresponding index future.

It’s not very efficient and you still inherit the hard-to-borrow rate because it will be proportionally internalized into the index future’s price but it is an example of how to use a combination of trades to access the one you can’t.

[You might say “why would I even consider this if I still inherit the borrow rate?” but the you might not be able to even locate a borrow. That said, if you’re going to pay through the nose to borrow, the options market will be a more direct way use a derivative to synthesize the underlying. I’m just pointing out the Lego bricks available.]

### Extension: Other type of indices

The primacy of SPY means most investors are familiar with cap-weighted indices.

Let’s contrast cap-weighted indices with other construction styles.

**Price-weighted index**

The Dow Jones Industrial Average is a price-weighted index. The highest price stocks in the index have the greatest weight.

It gets mocked because price is arbitrary. You can split or reverse-split a stock to set any price level you want.

No “proper” investor would look at the Dow, that’s for people who own physical stock certificates isn’t it?

Well SPY has performed much better over long time horizons. This is just a look at 5 years. But the correlation generally north of .90 so it’s perfectly fine to look at the Dow to get snapshot of what the market has done recently.

[![](images/376b71cc316b6745.png)](https://substackcdn.com/image/fetch/$s_!uH8A!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Facaba09b-c7b2-4cb8-80de-47352202312f_2379x1255.png)

I haven’t examined the periods where the correlation dips sharply but one way you could test for if the weighting scheme is the culprit or the fact that you are comparing a 500 stock index to a 30 stock basket would be to construct a cap-weighted 30 of Dow components to see to what extent, if any, the correlation plunges would be mitigated. If they are not significantly affected, then the fact that you are comparing a narrow index to a broad one is driving most of the disparity, not the price vs cap weighting design.

**Equal dollar weighted index**

I also clerked a number of option posts that referenced equal-dollar weighted indices such as XBD, XOI, XNG, XMI. Equal-dollar weighted indices are what they sound like — each component has the same weight at construction. They are intermittently rebalanced back to equal weighting.

Almost all major indices have an equal-weighted version today. For example, RSP is the equal-weight version of SPY. Part of the allure is diversification if you think the cap-weighted index is too top heavy (FAANG, Mag7, etc), but [this comparison of SPY vs RSP](https://www.composer.trade/etf-comparisons/RSP-SPY) says we’re parsing shades of green.

Since impact is index share quantity/divisor and all the stocks have equal-weight this means the lowest priced stocks in an equal-weight index have the highest impact. They create the largest price change in the index per $1 move. Of course $1 means more to a low dollar stock so it’s not counterintuitive but a more important observation is that since all the stocks have the same weight, the drivers of the index are the most volatile names. [As opposed to a cap-weighted index where a small but volatile company’s influence on the index is rate-limited by its share count in the index].

**Commodity Indices**

I used ChatGPT to generate a summary of the 3 major commodity indices. Note the difference in their weighting schematic.

[![](images/0d513ebac2b75270.png)](https://substackcdn.com/image/fetch/$s_!282v!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdad7d709-196a-4b8f-b06c-7a803140f9fb_1066x571.png)

Note that the RICI or Rodgers index was constructed by famous investor and Soros apprentice Jim Rodgers. He’s led an interesting life, traveling some routes by motorcycle that have never been done. As I learned from this [older interview](https://podcasts.apple.com/us/podcast/crazy-commodity-cycles-and-cross-continent/id1497570451?i=1000511597860), Jim created the index as a solution to his own problem — he wanted to invest in the coming bull market in commodities and found existing indices to be poorly constructed for his desire to passively ride a coming wave. At the turn of the century, he foresaw China’s massive growth as they opened up. His actions mirrored his beliefs — he moved his family to China and bet big on commodities.

He also timed the roll to front-run the Goldman roll — a fact I enjoy most because he didn’t hide the reason. Respect.

Stay groovy

☮️
