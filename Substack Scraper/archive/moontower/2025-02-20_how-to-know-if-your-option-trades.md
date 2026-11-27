---
title: "how to know if your option trades are actually profitable"
subtitle: "p/l decomp video walk-thru"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-02-20T13:02:33.302Z"
url: "https://moontower.substack.com/p/how-to-know-if-your-option-trades"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 624
---

# how to know if your option trades are actually profitable

*p/l decomp video walk-thru*

Friends,

Yesterday I gave a 60 minute response to a moontower user who asked:

> *"I was immediately correct on the directional component of the trade, I'm not too sure if I was correct on the volatility component. How do I determine/assess this?"*

I love the question because it internalizes something we say here ad nauseum:

**Options are always about vol!**

The key is that volatility p/l is decomposed into:

* realized vol p/l (gamma vs theta)
* implied vol p/l (vega)

By separating volatility p/l from directional p/l we do the same thing as investors who look at their performance relative to a benchmark. If you are winning consistently on option direction but losing on vol p/l you would want to know that. It means using options is actually costing you money and you want to upgrade your vol lens.

“Decomposing vol p/l” is sounds about as fun as a root canal. If you know nothing about the topic it raises the “complexity sells” red flag. If you know a bit more, it sound like trapdoor to even more horrible phrases like “Taylor expansion”.

I want to close the gap between how many people use options and how many of them actually understand at least conceptually what vol p/l means. It’s as important to options as designating beta and alpha is for investors.

So the 60-minute answer came in the form of a video. Forget symbols, let’s breathe our ways thru this nice and slow.

The video steps thru simulations to deconstruct p/l assuming you hedge your long or short gamma daily. These steps are as simple as understanding that if you own 5,000 shares of stock and it goes up $2 you make $10k.

In the process you will learn, by osmosis, lots of hard-to-come concepts like how a floating skew model works or why everyone samples their own realized vol and how that impacts their own personal p/l.

For paid subs, you can have a copy of the sheet below. Tinkering with this is probably the best way to internalize how option p/l actually works!

[All of this logic gets extended to portfolios if you are at a vol shop, but understanding how it works on a single delta-hedged strike is a great entry point. And remember, you can simulate a straddle as a single call or put as explained in the video. 1 straddle is equivalent to 2 outright calls or puts.]

If you prefer reading over tinkering with a sheet or watching videos, this material been heavily covered in these posts:

* *[Connecting Vol Surfaces to Option P&L](https://blog.moontower.ai/connecting-vol-surfaces-to-option-p-l/)*
* *[Dynamic Hedging and Option P&L Decomposition](https://blog.moontower.ai/dynamic-hedging-option-p-l-decomposition/)*
* *[A Winner That's Really a Loser](https://blog.moontower.ai/a-winner-thats-really-a-loser/)*
* *[Options Are Always About Vol](https://blog.moontower.ai/options-are-always-about-vol/)*

I will make appreciating and understanding vol p/l as commonplace as knowing what a benchmark is dammit.

Let’s make not fooling ourselves great again.

![](images/67d243348e6b5c42.png)

Same workbook as last week but with a new tab and some extra VBA behind the scenes. Again, it’s view only but you can save a copy for yourself and do what you like from there.

1. When you click the link it the link will open in your browser.
2. ***Download a Copy***. (see pic)

[![](images/ac1f654fce15c8b2.png)](https://substackcdn.com/image/fetch/$s_!Mo8x!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcda63312-a0e0-4ed7-965d-e8da53655845_426x309.png)

Enjoy:

***[Moontower Option Chain](https://1drv.ms/x/c/91ff547124291e31/EXehmbHlbINPp47eBdPI0qMBaFaAyntm050F0ko5w8RPkQ?e=WjYxRA)***

A few user notes:

✔️When you enter the **Ticker** cell to change the symbol the workbook calculation switches to manual. When you update the cell it toggles back to automatic.

(Putting in a little speed bump was was the only way I could stop the charts from breaking as the new market data spills in populating the named ranges).   
  
In general, recalcs and toggling calcs fixes things.

✔️Where user inputs can go in the sheet:

[![](images/432c6b4abf4307bf.png)](https://substackcdn.com/image/fetch/$s_!K3Gu!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa4d93b62-b716-4017-8767-585a1e578a37_602x816.png)

Stay groovy

☮️
