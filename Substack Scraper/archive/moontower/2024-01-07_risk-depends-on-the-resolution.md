---
title: "Risk Depends On The Resolution"
subtitle: "Moontower #211"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-01-07T17:53:06.983Z"
url: "https://moontower.substack.com/p/risk-depends-on-the-resolution"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1482
---

# Risk Depends On The Resolution

*Moontower #211*

Friends,

For the first Sunday of the New Year I want to boost a brief and useful post for 2024:

***Harder Than It Looks*** (5 min read)  
Jared Dillian

A short and sweet line:

*I do not **react**, because I am not an animal.*

I did a [tweet](https://x.com/KrisAbdelmessih/status/1478409466181652480?s=20) version imbued with the same spirit almost exactly 2 years ago. Let’s call it Parking Lot Empathy:

[![](https://substackcdn.com/image/fetch/$s_!BLH8!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff6fdc4fd-b620-4dc2-9d48-c44f6bc10b73_453x334.png)](https://substackcdn.com/image/fetch/$s_!BLH8!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff6fdc4fd-b620-4dc2-9d48-c44f6bc10b73_453x334.png)

---

### Money Angle

I am disappointed with investing section of my last post *[Plane With Zits](https://moontower.substack.com/p/plane-with-zits-exhibit-42069)*. Let’s remediate the problem with it and see where we land.

Recapping:

**a) We recalled how volatility, a first order quantity, “drags” down median returns in a non-linear fashion**   
  
The volatility term drag is a squared term. This is same intuition can be appreciated from another angle — if you lose X% you need to gain back X/(1-X) which you can plot in your trusty TI-82 to see it’s non-linear.

* Lose 10% you need to make 11% to get back to even.
* Lose 33%, need to gain 50%.
* Lose 50%, need to gain 100%.
* Lose 75%, need to gain 300%

**b) I showed why the impact of large drawdowns have an outsize impact on CAGR**

My toy example assumed compounded returns of 9% for 19 years then 45% drawdown.

![](https://substackcdn.com/image/fetch/$s_!oAfX!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5bbbfe78-aced-41f4-8e63-305b9645b89d_571x194.png)

**c) In such an event you are roughly in the same place had you put 50% in stocks and 50% in bonds yielding 4%**

[![](https://substackcdn.com/image/fetch/$s_!1vbb!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe1315e93-201a-4a92-a6bf-f9f93b832111_299x297.png)](https://substackcdn.com/image/fetch/$s_!1vbb!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe1315e93-201a-4a92-a6bf-f9f93b832111_299x297.png)

As soon as I hit send I started to feel weird about it. I did something lazy. And the problem got worse because I got 3 messages from people saying it was one of the best things they’ve seen because it confirmed intuition but hadn’t seen it presented this way. But there’s a problem with it. In fact I told one of the readers to call me because I wanted to explain why this needed revision.

So as a mini-test, ask yourself what the problem is? (It’s not a tax thing either).

🤔

Ok, let’s just jump in to the thought process and the fix.

I originally picked 9% because I wanted a CAGR that our collective conscience would agree is a reasonable guess for what long-term equity index CAGR is.

The problem is I can’t use 9% for 19 out of 20 years because the 20 year CAGR needs to be about 9% **inclusive** of the drawdown! Our perception of what equities return includes all the terrible times already. I can’t just use that CAGR and then bolt on 45% drawdown.

Instead, I needed to:

1. Pick a number for those 19 years that was higher than the CAGR
2. Apply the 45% drawdown
3. **Make sure the resulting 20 year CAGR was 9%**

Once I got to that point I just looked up what SP500 monthly returns were going back to 1926 via <https://www.officialdata.org/us/stocks/s-p-500/1900> (The SP500 index didn’t exist then but since they base this on Robert Shiller’s work I’ll just assume the historical reconstitution is valid).

Using monthlies, the data set includes 1161 rolling 12-month returns. We find:

* Annual Simple (arithmetic) Return 11.4%
* Annual CAGR: 10.2%
* Annualized volatility: 15.4%
* .50% (ie 1 in 200) of these returns include a 12-month loss of 45% or greater

**In the last post I made the disaster year occur 1 out of 20, but historically the odds were much small than that measured at monthly resolution.**

I re-did the computation assuming that the typical year is an 11.4% return and allowed 2 variables to vary:

1. the disaster year return (R)
2. the probability of a disaster (p)

The formula in each cell is:

![](https://substackcdn.com/image/fetch/$s_!Ay45!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff3bdcf8b-feec-428d-b2ab-69acb371b707_258x60.png)

The table output:

(emphasis on cells with a roughly a 10.2% CAGR)

[![](https://substackcdn.com/image/fetch/$s_!-A58!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe898a4b9-095f-4577-9b04-afa59af7c630_913x299.png)](https://substackcdn.com/image/fetch/$s_!-A58!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe898a4b9-095f-4577-9b04-afa59af7c630_913x299.png)

This is not a stock simulation so the 11.4% assumed return can just be thought of as a compounded return net of the volatility. This isolates the effect of a 12-month drawdown of R for probability p just to see how sensitive the total CAGR is.

It’s not until a 45% disaster occurs in 1 in 50 to 1 in 200 years does it threaten to knock a full 1% off the CAGR.

This might make readers now rush to the other side of the boat…”hey it’s a great idea to put 100% in stocks”

But remember, the history of the US stock market is a small sample size. The true sample size requires looking at non-overlapping returns as opposed to rolling 12-month returns. Which means you get as many data points as you do years.

Plus it’s only the US.

Jared appears again (I’ve been reading him for a decade…his personal finance book comes out soon and this [tweet](https://x.com/dailydirtnap/status/1743394939524755619?s=20) is timely for this post):

[![](https://substackcdn.com/image/fetch/$s_!LNq2!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F38746b41-338f-48a7-99ec-0cae55406db4_459x884.png)](https://substackcdn.com/image/fetch/$s_!LNq2!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F38746b41-338f-48a7-99ec-0cae55406db4_459x884.png)

But let me add a mathematical point to the discussion…looking at monthly returns hides the emotional path as well as knowledge of the distribution.

Let me explain. Standard deviations are normalized measures. They are move sizes scaled to time.

The Socratic demonstration:

*Is it more likely for a stock index to fall 10% in 1 year or 1 day?*

That’s easy, in 1 year of course. But the return by itself is not normalized for time. It’s just a raw number…10%

Let’s ask this another way.

*Is it more likely for the stock market to fall 3 standard deviations in 1 day or in 1 year?*

You should now choose 1 day.

Think of it this way…in 1987 the stock market fell more than 20% in one day. I don’t know what SP500 volatility was leading up to the crash but I’d be surprised if the daily standard deviation was more than say 3%. That day would have been 7 standard deviations.

You have never seen a 1 year 7 standard deviation move.

Largest single day moves for the Dow:

[![](https://substackcdn.com/image/fetch/$s_!AAt_!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb331058d-2b7a-4e1f-9f25-ebd4e4b95cc6_595x552.png)](https://substackcdn.com/image/fetch/$s_!AAt_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb331058d-2b7a-4e1f-9f25-ebd4e4b95cc6_595x552.png)

Wikipedia

Using the overlapping data from earlier we find 3 **annual** standard deviation moves occurring .50% of the time (fatter than normal distribution) but some of these **daily** moves would be considered impossible.

**The shorter the sampling period, the fatter the tails.**

Or said otherwise:

**For a shorter time horizon, the 1% probability move will be** ***more*** **standard deviations than the longer time horizon. (You can see this implied in option surfaces as well)**

So if you look at returns at low resolution, you miss the experience. Even if you look at 2020 monthlies, it doesn’t seem anywhere near as significant as the feelings you had as an investor through it.

[![](https://substackcdn.com/image/fetch/$s_!Zhlo!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3a5a5793-fb84-4198-bfc1-535a9711377b_303x270.png)](https://substackcdn.com/image/fetch/$s_!Zhlo!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3a5a5793-fb84-4198-bfc1-535a9711377b_303x270.png)

**Summing up:**

* Using monthly and annual resolution, I overstated the risk.
* But risk depends on the resolution. If you are an investor and can avoid looking at your account, you actually witness less volatility (on a standard deviation basis)! This is an argument for ignoring path.

  [![](https://substackcdn.com/image/fetch/$s_!KlQH!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F287c4f69-89ab-4163-887c-67763ed94af5_1024x1024.png)](https://substackcdn.com/image/fetch/$s_!KlQH!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F287c4f69-89ab-4163-887c-67763ed94af5_1024x1024.png)

  *Calm In The Distance, Turbulence Up Close*
* The problem is there’s nothing about past US returns that indicate what the future holds. Assuming real returns (after-inflation) of 6% is aggressive.
* 100% stocks when your investing life is one draw from a 40-year series has more to do with faith than judgement.

---

### From My Actual Life

A few things I’ve been enjoying during the break.

* The morning puzzle routine with the kids. We do the suite of NY Times games: Wordle/Letterboxed/Connections/Mini as well as the [Set Daily Challenge](https://www.setgame.com/set/puzzle)
* We have been playing the Mafia (sometimes called Werewolf) social deduction game. There’s nothing to buy and I spiced it up with some GPT-enabled storytelling weaving in elements from real life. I wrote it up here:  
    
  *[Mafia: The Social Deduction Party Game](https://moontowermeta.com/mafia-the-social-deduction-party-game/)*
* A friend I met through my wife’s work is a musician and has my tastes totally dialed in. He turned me on to *King Gizzard and The Lizard Wizard, Khruangbin*, and he just struck again — he sent me Natural Child’s Be M’Guest record which I’ve been playing non-stop. From AllMusic:  
    
  *Natural Child are a trio whose good and greasy style is informed by Southern rock, vintage country-rock, laid-back Laurel Canyon sounds, '70s-style boogie, a dash of hard rock, and most likely a careful balance of liquor and bong hits*

* Finally for New Year’s Eve we had a chill night with the in-laws but decided to spice it up by trying something new…a Murder Mystery Dinner.   
    
  Here’s my guide:  
    
   ***[I Hosted A Murder Mystery Game For New Year’s Eve](https://moontowermeta.com/i-hosted-a-murder-mystery-game-for-new-years-eve/)***This is me as a pompous avant-garde movie director throwing a party in the Hollywood Hills to celebrate the the completion of the filming. With me is “Patty Field”, the costume designer who’s motive was fatal attraction apparently.

  [![](https://substackcdn.com/image/fetch/$s_!vP7S!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F65fe30d1-accb-4af4-9e3d-70c68f1d8120_380x564.png)](https://substackcdn.com/image/fetch/$s_!vP7S!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F65fe30d1-accb-4af4-9e3d-70c68f1d8120_380x564.png)

Stay groovy ☮️

---

**Moontower On The Web**

📡*[All Moontower Meta Blog Posts](https://notion.moontowermeta.com/all-moontower-meta-blog-posts)*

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
🎲[Moontower Boardgaming](https://notion.moontowermeta.com/moontower-boardgaming)*

**Ways To Support Moontower**

[Subscribe now](https://moontower.substack.com/subscribe?)

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131)
