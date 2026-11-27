---
title: "Getting Comfortable With Log Charts"
subtitle: "Moontower Munchies #52"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-02-21T16:38:25.291Z"
url: "https://moontower.substack.com/p/getting-comfortable-with-log-charts"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 961
---

# Getting Comfortable With Log Charts

*Moontower Munchies #52*

Friends,

In Sunday’s *[Getting Paid To Flip Million Dollar Coins](https://moontower.substack.com/p/getting-paid-to-flip-million-dollar)*, I mentioned that exponential functions such as investment compounding are best displayed on a semi-log chart. Let’s do another example of that step-by-step for anyone that wants to learn or anyone who has struggled to teach it to someone else.

Suppose your wealth grows according to this compounding formula:

where:

a = starting wealth

r= compounding rate (ie 10%)

t = time in years

For our examples we just use a = 1, so our charts are “growth of a dollar”.

For rule of 72 fans, you know that at a 10% growth rate wealth doubles every 7 years.

**Wealth = (1.10)⁷ = 1.95**

[![](https://substackcdn.com/image/fetch/$s_!00KC!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F33ad4f18-eb25-4bdb-ba21-1ab9dd1a0f6d_492x469.png)](https://substackcdn.com/image/fetch/$s_!00KC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F33ad4f18-eb25-4bdb-ba21-1ab9dd1a0f6d_492x469.png)

If you started with $10,000 after 30 years you’d have about $175k.

This chart is not necessarily hard on the eyes, but the fact that time is the exponential variable is a clue that over long stretches an exponential chart is going to become low resolution.

Here’s a 90 cumulative return history for the SP500

[![](https://substackcdn.com/image/fetch/$s_!U7Ak!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcd7e633a-c672-4870-a553-8fa1dc29117b_698x549.png)](https://substackcdn.com/image/fetch/$s_!U7Ak!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcd7e633a-c672-4870-a553-8fa1dc29117b_698x549.png)

https://www.macrotrends.net/2324/sp-500-historical-chart-data[...](https://www.macrotrends.net/2324/sp-500-historical-chart-data)

2 observations:

* The later years where you are compounding on a larger base of wealth stretch the chart so the earlier years’ changes are invisible.
* The resolution of the chart and the ‘larger base effect’ obscure what you probably care about — how the rate of return is changing.

Here’s the log chart:

[![](https://substackcdn.com/image/fetch/$s_!iYWa!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F444325cb-3d00-4468-8322-6605ce232c90_699x543.png)](https://substackcdn.com/image/fetch/$s_!iYWa!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F444325cb-3d00-4468-8322-6605ce232c90_699x543.png)

The log chart now shows the resolution of zigs and zags in the early years by making the Y-axis distance between wealth levels of 10 and100 the same as 100 to 1,000 or 1,000 to 10,000.

To create our own log chart, we transform the wealth function:

**Wealth = a(1+r)ᵗ**

**Log(Wealth) = Log(a) + Log(1+r)ᵗ**

**Log(Wealth) = Log(a) + t \* Log(1+r)**

This fits the form of a line:

*Y = b + mX*

Set “starting wealth” to a = $1.

That reduces the equation to:

**Log(Wealth) = t \* Log(1+r)**

t, time, is our independent variable and Log(1+r) is a constant slope that depends on the rate of return.

Rule of 72 enjoyyyers know compounding at 10% for 7 years doubles wealth:

**Wealth = (1.10)⁷ = 2**

We take the log of both sides:

Log(Wealth) = Log(2) = 7 \* Log(1.10)

You can just use a calculator to see that log(2) rounds to .29 and slope of the log chart will be Log(1.10) = .041

To interpret the log chart we observe, if:

* Log (Wealth) = .29 that represents a doubling of wealth
* Log (Wealth) = 1 that represents a 10x increase in wealth aka an *order of magnitude increase*

Let’s now chart the wealth function as Log(Wealth):

[![](https://substackcdn.com/image/fetch/$s_!N4at!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fca9a6ac2-d5ef-495f-a29c-4c568bb4298c_771x1020.png)](https://substackcdn.com/image/fetch/$s_!N4at!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fca9a6ac2-d5ef-495f-a29c-4c568bb4298c_771x1020.png)

Note: each of the 10 series corresponds to a rate of return of 10%, 9%, 8% and so on. The middle series (purple) is 5% per year and the flattest line corresponds to 1% per year.

* If log (wealth) = .3, **wealth has approximately doubled**
* If log (wealth) = .48, **wealth has tripled**
* If log (wealth) = .7, **wealth has 5x**
* If log (wealth) = 1, **wealth has 10x**

Also note that at 10% growth per year we computed the slope of the log chart earlier to be Log(1.10) = .041.

And voila, it takes about 25 years (1/.04) to 10x your wealth, aka Log(Wealth) = 1, a whole order of magnitude.

Moving your eyes to the right along the line where Y=.3, to the light blue numbers. Those numbers represent a rate of return of 4%. You can see that it takes 4 extra years to get to the same level of wealth if you compound at 4% instead of 5%.

What you can generally observe is that earning 2% instead of 1%, is vastly more important than going from 9% ror to 10% ror. This idea is captured in the fact that 2% is double the rate of return of 1% and 10% is only 11% bigger than 9% but in practical terms it is a reminder that:

* a 1% difference in performance is a big deal
* taxes are a big deal
* fees are a big deal (“oh it’s just 1%”)
* inflation rates (and real returns) are a big deal
* but all these “big deals” matter more when the difference is a compounded rate of 2% vs 3% as opposed to 9% vs 10%

Here’s the chart zoomed in to holding periods of at least 10 years:

[![](https://substackcdn.com/image/fetch/$s_!KHkz!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7a738260-24a7-4041-95af-deb9c6f8c5cb_841x1090.png)](https://substackcdn.com/image/fetch/$s_!KHkz!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7a738260-24a7-4041-95af-deb9c6f8c5cb_841x1090.png)

At 5% per year, you’ll double wealth in 14 years. At 3% it will take almost a decade longer.

---

### **Fun Stuff**

Currently obsessed with this playlist:

These hilarious animations on Insta:

🛸***[Spaceskits](https://www.instagram.com/spaceskits/?hl=en)***

---

I added a referral program. Only took 5 years. Imagine all the the lost compounding.

[Refer a friend](https://moontower.substack.com/leaderboard?&referrer_token=25f01y&utm_source=post)

[![](https://substackcdn.com/image/fetch/$s_!fAYb!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F03d5f5e6-e0ef-4e19-bb92-0948c0232871_588x350.png)](https://substackcdn.com/image/fetch/$s_!fAYb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F03d5f5e6-e0ef-4e19-bb92-0948c0232871_588x350.png)

You can gift subs as well.

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

I’m regularly told by investors and traders that they share Moontower with junior employees. I have loads of messages saying that these posts have been recycled for internal education, resources and even as interview prep.

If you are a boss, hook your team up:

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131)

☮️

Stay Groovy

---

### **Need help analyzing a business, investment or career decision?**

Book a call with me.

It's $500 for 60 minutes. Let's work through your problem together. If you're not satisfied, you get a refund.

Let me know what you want to discuss and I’ll give you a straight answer on whether I can be helpful before we chat.

I started doing these in early 2022 by accident via inbound inquiries from readers. So I hung out a shingle through the Substack Meetings beta. You can see how I’ve helped others:

*[📲Book A Meeting](https://notion.moontowermeta.com/book-a-meeting)*

---

#### **Moontower On The Web**

📡*[All Moontower Meta Blog Posts](https://notion.moontowermeta.com/all-moontower-meta-blog-posts)  
[🌕Welcome Traveler](https://notion.moontowermeta.com/welcome-traveler)*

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

### 

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)
