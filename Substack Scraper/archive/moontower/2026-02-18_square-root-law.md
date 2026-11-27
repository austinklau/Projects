---
title: "square root law"
subtitle: "Moontower Munchies #143"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-02-18T13:25:16.938Z"
url: "https://moontower.substack.com/p/square-root-law"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 672
---

# square root law

*Moontower Munchies #143*

Friends,

Since I’ve been discussing how to compute end-of-day flows from levered ETFs I figured I’ll share the appendix from last week’s paid post where I show how you could think about moving from *how much needs to be rebalanced* to *how much it might move the market.*

From the quant sensei [Bouchaud](https://bouchaud.substack.com/p/the-square-root-law-of-market-impact):

**The Square-Root Law of Market Impact**

> *The square-root law for price impact is arguably one of the most fascinating robust empirical regularities discovered in the last 30 years. It states that when executing a buy (sell) “metaorder” of total size Q, sliced and diced into N child orders of size q=Q/N, the price on average moves up (down) by an amount proportional to sqrt(Q).*
>
> *Price impact is, remarkably, found to be approximately independent of both N and of the total time T needed to achieve full execution.*
>
> *In other words, **provided the participation rate is not too large, average price impact only depends on the total volume traded Q, and barely on execution schedule**.  
>   
> Such a square-root dependence, and its apparent universality across a wide variety of markets is surprising and non-intuitive.*

In *[levered silver flows](https://blog.moontower.ai/levered-silver-flows/)*, I showed how to compute the market imbalance. If we make an assumption about what percentage of the day’s volume will trade in the period of the rebalance, we can estimate a market impact.

I’m not an expert on this. I implemented a simple formula, but because it’s trivial to compute the imbalance, the real game is the Keynes Beauty contest of handicapping how much impact is already in the price because of pre-positioning. I do not address this, but the unconditioned impact estimate is at least interesting to derive a sense of proportion.

The simple model:

[![](images/71f350e8d03dbc80.png)](https://substackcdn.com/image/fetch/$s_!OvJb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb5940e90-be4a-4c14-9e74-a30fc6e763ba_889x399.png)

Implemented:

[![](images/e625d385db0ebcc8.png)](https://substackcdn.com/image/fetch/$s_!0NcA!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0fe72eea-9a4b-4070-b4ab-e496f2ea39e5_1651x619.png)

---

🧩Random fun bit…the square root law happens to do a fantastic job of handling “slippage” in the game I’m designing. Players will exactly what it’s like to get edge on a trade (or get hosed by negative edge!)

Screenshot of a playable prototype below. Just started playtesting. This version is really just the game’s stock engine. I have an option add-on but the prototype is in Excel but want to get the stock part dialed in before playtesting that.

[![](images/7ae22644df1f742d.png)](https://substackcdn.com/image/fetch/$s_!5Oe7!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fed22a89f-b326-4ed9-8f81-3fd5199fbcf6_2410x1050.png)

---

### Your regular reminder that focus is cleansing.

This is from Derek Sivers’ 2021 banger: ***[Here’s how to live: Master something.](https://sive.rs/htl08)***

> *Mastery is the best goal because the rich can’t buy it, the impatient can’t rush it, the privileged can’t inherit it, and nobody can steal it.  
> You can only earn it through hard work.  
> Mastery is the ultimate status.*
>
> *Striving makes you happy.  
> Pursuit is the opposite of depression.  
> People at the end of their life, who said they were the happiest with their life, were the ones who had spent the most time in the flow of fascinating work.*
>
> *Concentrating all of your life’s force on one thing gives you incredible power.  
> Sunlight won’t catch a stick on fire.  
> But if you use a magnifying glass to focus the sunlight on one spot, it will.  
> Mastery needs your full focused attention.*

Stay groovy

☮️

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

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=168110336)
