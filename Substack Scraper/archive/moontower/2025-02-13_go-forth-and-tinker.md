---
title: "Go forth and tinker"
subtitle: "The Moontower Option Chain spreadsheet"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-02-13T13:03:37.715Z"
url: "https://moontower.substack.com/p/go-forth-and-tinker"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 866
---

# Go forth and tinker

*The Moontower Option Chain spreadsheet*

Friends,

In last week’s video, I explained a bunch of topics using something I’ll call the ***Moontower Option Chain*** spreadsheet.

I cleaned up a touch and paying subs can download their own copy below.

A few notes on usage:

* The copy online is read-only but just save a copy and then you have it. I may modify the online one when and if I feel like it.
* The red boxes in the screencap are for user inputs. When in doubt, that neon blue font is for user input.

[![](images/ea12cab142beac3d.png)](https://substackcdn.com/image/fetch/$s_!E-oy!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6e706113-7b20-457c-be8a-30da3a055d0a_934x970.png)

[![](images/9fe9df0184a771e3.png)](https://substackcdn.com/image/fetch/$s_!qx8n!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7f437c70-1dc9-4bf8-b87d-d1d204ac80d1_531x357.png)

A few charts you’ll find:

[![](images/17415304a5cc017a.png)](https://substackcdn.com/image/fetch/$s_!EkYY!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F22619103-d49a-48cf-9629-7f53d15ae032_859x403.png)

[![](images/5261ec946806653f.png)](https://substackcdn.com/image/fetch/$s_!Dig-!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F32f230a1-ae4d-42c3-a819-78be6213c704_1117x831.png)

If you open the VBA editor you’ll find a bunch of functions and scripts. Some are formulas like vega or Black-Scholes some are scripts that re-scale charts when you double-click them. Some aren’t even used but just kinda useful if you’re into VBA stuff.

I included the second tab called Gamma which I used to give the velocity-acceleration physics intuition to computing gamma p/l. Just something educational, it has no influence on the main Option Chain tab.

Keep in mind, this is not a piece of software. It’s just a spreadsheet that is useful and fun. When I first got into the business I didn’t know how to use Excel. But I had to use it daily in my clerical responsibilities in support of the SPY ETF trading post. Within a month, I asked my boss, the legend Reggie Browne, if it would be ok if I re-wrote the spreadsheet from scratch since I was the one using it all the time while he was in the pit. He said it would be a great use of time because it would improve my nitty-gritty understanding of the ETF but make me more adept at Excel.

I was wizard at Excel within 3 months of joining SIG. I built interactive sheets for the rest of my career (my Parallax front ends behaved like software and were probably overkill but I’m a bit OCD about them). Being so proficient in Excel in the time I was coming up was a small superpower. I was useful to others and more importantly myself because I could spin up tools to test ideas, do simulations, and build monitors without needing to fight for dev resources.

All of this is of course quaint today. Time comes for us all. I was in a high percentile at computers, at least “for a trader”, when I started and now I’m just trying to keep my head above water. But I still think that tinkering is the best way to build intuition outside of actually trading (doing both is best naturally!). And I don’t care if you tinker in Excel or an actual coding language, but tinker.

To that end, I hope this sheet helps.

And if you want a simple idea to tinker with, try the following exercise:

1. Set the parameters for a vol curve in the sheet. Mess around with it a bit to see the curve change shape. When you’re comfortable move on to step 2.
2. Keeping the ATM vol fixed, just change the -1 standard deviation put skew so it pushes the vol at that strike up a full point. So for example, if the ATF vol is 50% and the -1 st dev put is 54%, raise the skew until the put at that strike is 55%.
3. See how the ATF / -1 st dev put spread value changes. You could have guess from looking at the vega on the -1 st dev put but just prove it to yourself. But this is bridging the abstract idea of “skew is increasing” to how does the put spread change in value. Also note how the corresponding call spread on the same strike changes in value. What do you notice?
4. Observe how the implied distribution chart changes. Hell, jack the put skew up to a ridiculous level, what happens to the **upside** of the distribution? Would you have guessed that?

There’s no substitute for getting your hands dirty. I won’t explain how everything works here but you can trace the formulas thru the cells. That’s how you learn.

It’s guaranteed that scaling stuff will fail in some way. There’s minimal error-handling in the sheet. It’s not a sheet I have used day in and day out so, it’s a week old. So if something breaks figure out how to fix it. The LLMs are amazing at Excel. Give it a screenshot and ask it how to make the sheet do what you want. It’s so much easier to learn today.

Come to think of it, that goes for options too. That video is called *years worth of education in 90 minutes*. It’s free. Eggs and toilet paper might be roofed, but when it comes to learning stuff, moontower got you. Like costco hot dogs for option knowledge.

On that note, the spreadsheet is behind the paywall. womp womp.

Again, it’s view only but you can save a copy for yourself and do what you like from there.

1. When you click the link it the link will open in your browser.
2. ***Download a Copy***. (see pic)

[![](images/ac1f654fce15c8b2.png)](https://substackcdn.com/image/fetch/$s_!Mo8x!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcda63312-a0e0-4ed7-965d-e8da53655845_426x309.png)

Enjoy:

***[Moontower Option Chain](https://1drv.ms/x/c/91ff547124291e31/EXehmbHlbINPp47eBdPI0qMBaFaAyntm050F0ko5w8RPkQ?e=WjYxRA)***

Stay groovy

☮️
