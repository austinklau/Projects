---
title: "the futures premium cell"
subtitle: "Moontower #325"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-08-23T11:52:42.088Z"
url: "https://moontower.substack.com/p/the-futures-premium-cell"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1514
---

# the futures premium cell

*Moontower #325*

In this issue:

* for when the world slows down
* family investing webinar
* futures premium cell

---

Friends,

I’m in Vegas with friends to see GnR this weekend. 36 hours of noise bookended by 1-hour flights of peaceful purification in the form of flight reading.

Most of what I read on the regular is work-related and instrumental. I save appreciative reading for when the world slows down. Flights are a reliable example of such a time.

Here is both a short article and a long one for when you’re in the mood to actually read every word.

***The Real Meaning of the “Road Less Taken”*** | [2 min read](https://davidepstein.substack.com/p/what-youre-getting-wrong-about-the)

I love this message and agree with the author about it being the one we need. It’s also the message I closed last year’s trading bootcamp [talk](https://moontower.substack.com/p/a-talk-i-gave-at-a-quant-bootcamp) with, so I’m biased.

***Letter from Wendell: How a poet and farmer and a guitarist and teacher connected across time and space***| [36 min read](https://easyreadernews.com/wendell-berry-pat-dietz)

A friend of my wife who reads my stuff sent her this to pass along to me. There is no summarizing an article like this. It would completely miss the point. That’s why I recommend reading it when you are in the mood to read every word. The friend has a good read on me (or my aspirational self anyway).

---

## **Money Angle**

This summer I scheduled a lab to help kids in the [Investment Beginnings Class](https://notion.moontowermeta.com/investment-beginnings-course) buy their first portfolios.

I scheduled the lab during market hours so I could help with the execution. Between vacations and camps, a lot of kids were unable to make the lab, so it turned into rolling office hours. I ended up doing 8 sessions, sometimes just with one student on Zoom (one of the kids called from sleepaway camp!)

Parents sat in on some of these. Word spread, so I ended up getting a bunch of students who didn’t come to the 5-week course, but the parents are friends, so I put together a super abbreviated version of the course.

Actually, it wasn’t really a review because that’s hard to have people engage with if they never went through the course in the first place. It evolved into a spiel that overlapped with key ideas from the course. I’ve done it a bunch of times now so it’s more like a 2-hour seminar.

The whole experience makes me wanna try something.

Let’s do a “family investing webinar” where a kid and their parent(s)/guardian(s) join a Zoom call that I host.

2 hours in one shot is too long. We’ll break it up into 2 1-hour sessions.

But let’s not put the cart before the horse. Let’s see if there’s interest.

***There won’t be any charge for it, but I will limit it to paid subs to this newsletter.***

## **Money Angle For Masochists**

First, a heads-up that Thursday’s *[using tick data for spot-vol correlations](https://moontower.substack.com/p/using-tick-data-for-spot-vol-correlations)* was enough masochism that I was told to back off:

[![](images/8ab6bab02f853996.jpeg)](https://substackcdn.com/image/fetch/$s_!Jcv2!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3d17545e-97ad-4cb2-8752-ef770d4dd48f_523x679.jpeg)

On to today’s masochism...

#### The futures-premium cell

Back in my SIG days, every trader had a cell on their spreadsheet showing the SPUs (the name for SPX futures back in the day; it’s derived from the September symbol) premium or discount to the “cash”.

**A little background**

The cash is the SPX index price based on its components’ spot prices. You can compute the index value from the stock bids, and that would be the “SPX cash bid”. You can do this for the offer as well. The average of the bid and offer is SPX mid-market.

Futures contracts, based on no-arbitrage pricing, have a fair value based on what you gain or give up by owning the future instead of the cash basket. Since you save the interest on the cash it would cost to own the basket but forgo any dividends you would have received that offset the drop in the shares when they are paid the futures are valued as

SPX + (interest - dividends)

The interest and dividends are estimated from today until the futures’ expiry date.

Assume:

SPX cash mid market: 7,800

RFR = 3.5%

annual dividend yield =1.5%

t = 1 year

The 1-year future fair value is approximately 7800e(3.5% - 1.5%)\*1 = 7957.57

The basis between the future and the cash index was known as the EFP (“exchange for physical”). In our example, it equals 157.57

If the future was trading 7977.57, we’d say “the futures are trading over”. In this case, it would be 20 points or about 25 bps rich as a percent of the cash index.

This is an arbitrageable difference as a trading firm can sell the future, buy all the components, and book a theoretical profit that will become a real profit if their carry assumptions hold true. As a market-maker on the floor, I was not involved in index arbitrage this directly (although most of my clerking experience was much closer to these strategies).

[![S&P Futures and Fair Value. | The Blue Collar Investor](images/6f9d6b20177cc488.jpeg "S&P Futures and Fair Value. | The Blue Collar Investor")](https://substackcdn.com/image/fetch/$s_!1sR1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc0be96f4-fef9-4b7e-9e07-e1cbd83da855_507x293.jpeg)

You have probably seen this kind of graphic on CNBC

The futures are more liquid than the cash index so the basket price lags. If systematic bullish news hits the tape, you cross the tiny bid/ask on the futures. In fact, the ES or e-mini future actually leads the big SPUs, so ES was used for computing the premium or discount.

All of the market-makers had a cell on the spreadsheet on their handheld tablets that showed the futures’ premium/discount to fair value (FV = cash index + EFP). Those premiums or discounts were typically small, 10 bps or less, as the market bounced around. But huge news could catapult the futures 300 bps before much of the basket could blink. As you can imagine, index arbs get very uneven fills on the baskets they try to execute to close the gap. That’s because everyone making markets has not only pulled their stock offers, but lifting resting customer offers, often several levels through the NBBO that was posted a split second ago.

You can beta-weight the “amount over” or premium the futures are trading to estimate a new fair value for the stock. If the stock you trade has a 1.2 beta, then you might think its new fair value is 3.6% higher than the pre-news price if the futures are trading at a 3% premium. Of course, beta is just a statistical quantity so you have a confidence interval around the beta, which is pretty much life as a market maker. Futures are trading 300 bps over, what’s your 2-way on XYZ stock? Maybe I’m “2% over” bid, offered “4% over”. Then, you’d need to be quick to remember what bids and offers on the option chain are resting that you should race to lift (all the calls should increase by their delta \* your beta-weighted change in fair value) and hit (all the puts will decrease by the same factor and this is not even considering the effect of gamma).

Today, all the quotes being streamed by traders will get pulled while they simultaneously blast all the resting orders in a flash, but this process happened a bit more at human speed 30 years ago (although you still weren’t gonna beat the floor...the competition for the resting orders would be market-maker on market-maker).

I’m mostly sharing this because it’s fun for the stragglers who read this far into the masochists section, but it’s worth mentioning the context that made me think of it.

This phenomenon sometimes leads to anti-data or an interpretation of data that is exactly the opposite of the typical inference.

Why?

If a contract or security trades on the offer, the assumption is generally that “paper” (trader language for customers) is buying and the market-maker is selling. But in the example above, the market-makers are the aggressors because they know the market is much higher than last sale. They are lifting calls and hitting puts, so your read on flow sentiment is exactly the opposite of a normal market condition.

Just another example of reality having a surprising amount of detail.

---

**Moontower Weekly Recap**

* [additional thoughts on the risk-reward of option collars](https://moontower.substack.com/p/additional-thoughts-on-the-risk-reward)
* [simple pleasures](https://moontower.substack.com/p/simple-pleasures)
* [using tick data for spot-vol correlations](https://moontower.substack.com/p/using-tick-data-for-spot-vol-correlations)

---

[Advertise at the Moontower](https://moontower.substack.com/p/advertise-at-the-moontower)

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
🔖[Guides To Reading I Enjoyed](https://notion.moontowermeta.com/guides-to-reading-i-enjoyed)*🤖*[Resources to Get More Out of AI](https://notion.moontowermeta.com/resources-to-get-more-out-of-ai)  
🛋️[Investment Blogs I Read](https://notion.moontowermeta.com/investment-blogs-i-read)  
📚[Book Ideas for Kids](https://notion.moontowermeta.com/book-ideas-for-kids)*

***Fun***

*🎙️[Moontower Music](https://notion.moontowermeta.com/moontower-music)  
🍸[Moontower Cocktails](https://notion.moontowermeta.com/moontower-cocktails)  
[🎲Moontower Boardgaming](https://notion.moontowermeta.com/moontower-boardgaming)*

### **Upgrades**

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=189334194)
