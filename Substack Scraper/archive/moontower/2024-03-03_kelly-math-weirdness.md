---
title: "Kelly Math Weirdness"
subtitle: "Moontower #219"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-03-03T17:53:08.888Z"
url: "https://moontower.substack.com/p/kelly-math-weirdness"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1714
---

# Kelly Math Weirdness

*Moontower #219*

Friends,

This week I’ll share 2 posts that grabbed my attention.

***🔗For The Person Who Has Everything*** ([Tom Morgan](https://whatsimportant.substack.com/p/for-the-person-who-has-everything?utm_source=share&utm_medium=android&r=156rf&triedRedirect=true))

This is a solid article reminiscent of much of Tom’s writing which I regularly read. But I want to point to a specific bit:

> *Any of science’s most transformational insights are closely associated with visionary states. Felix Hoffmann's synthesis of aspirin was influenced by a dream of white willow bark. James Watson's dream of a spiral staircase played a role in the discovery of the double helix structure of DNA. Dmitri Mendeleev's arrangement of elements in the periodic table came to him in a dream. Most people think their best ideas come from their own brains, but true visionaries know they come from somewhere else.*

This quote recalls observations from folks who know a thing or two about creativity.

* In *[The Third Eye](https://moontower.substack.com/p/the-third-eye)*, I note how much emphasis Rory Sutherland and Rick Rubin put on the idea that “**artistic breakthroughs have no sense of proportion**.”
* In *[The Virus With No Vaccine](https://moontowermeta.com/the-virus-with-no-vaccine/)*, I explain how the late Cormac McCarthy in his article *[The Kekulé Problem](https://nautil.us/the-kekul-problem-236574/?ref=thediff.co)*makes the controversial claim that language is more of a bug than something we were destined for. The clue to this was the origin of all great breakthroughs in mathematics — they weren’t at the end of some chain of logic but arrived as visions. The metaphor of constructed logic getting in the way of our felt insights runs through all of these pieces.   
    
  [In the *Virus* link, I relate that idea to how psychedelics are used in therapy, at least according to a Swedish psychologist I met last summer).   
    
  [I have more to say on the topic of creativity inception in a longer piece I’m noodling on. As always, don’t hold your breath on timing]

***🔗A Map Is Not A Blueprint: Why Fixing Nature Fails*** ([Nat Eliason](https://blog.nateliason.com/p/map-not-a-blueprint))

*Ozempic, Fertilizer, Lobotomies, and the dangers of hubris*

You’ve heard the expression “the map is not the territory” as a warning about the dangers of extrapolating from compressed representations of reality (ie models). This article is an admonition in the same vein but also fresh and worth a read because it uses the fractal quality of nature’s shapes to make the distinction between building something from a blueprint versus attempting to mimic a portion of a complex system without respecting the whole. A coastline is not a simple geometric shape like a square or circle. It cannot be precisely measured. It is a fractal, an infinitely complex shape where you would have to drill down to the atomic level to get a precise measure of it and maybe not even then.

I’ll get you started with Nat’s metaphor but go the main piece where the argument is concisely and effectively communicated into a model for how you can quickly classify new innovations as either “fertilizer” or “airplanes”.

> *Drawing a map then becomes a question of how precisely you want to represent it, and how much space you have on the map to do that representation. If the island needs to fit into a 1-inch diagram, you will have to sacrifice considerably more precision than you would if it were fitting into a 10-inch or 10-foot drawing.*
>
> *A map of a coastline can approach accuracy; it can get infinitely close to accurately representing the coastline, but it can never fully represent it. **There is an infinite amount of subtle detail that the map will have to leave out**.*
>
> *This doesn’t matter for normal navigational purposes. It will still help you find the beach, even if it’s only 90% precise. But imagine you had to rebuild the coastline from the map. Now the precision matters quite a lot! The more precise you measure the coastline, the more accurate your reconstruction will be. But here’s the important part: **you can never successfully map the coastline well enough to accurately rebuild it.***

---

## Money Angle

We started talking about Kelly criterion a [couple weeks ago](https://moontower.substack.com/p/getting-paid-to-flip-million-dollar). As you play with the ideas yourself, I’ll point out 2 subtleties. One here and another below in the Masochism section.

**Edge/Odds**  
  
I posted a [couple ways](https://moontowerquant.com/kelly-criterion-resources#cb738831b9874025bcb34f43ebb99338) to express the Kelly formula. Because it’s easy to remember, I prefer the simple expression *edge/odds.*

![](https://substackcdn.com/image/fetch/$s_!A2sd!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faff4f8c1-5469-426c-a75a-bb8a645b39a9_333x145.png)

If you use this version too, let me offer some user notes.

1. It only works when there’s a possibility of loss  
     
   This is a technicality but consider the following bet:  
     
   A stock is $100 and you believe it is 90% to worth $100 and 10% to be worth $300.   
     
   The expected arithmetic return is therefore **20%** (.90 x 100 + .10 x $300 minus your $100 investment)  
     
   The odds or *percent return when you win* is 200%  
     
   f\* = Edge/odds = 20/200 = 10%   
     
   With this version of the formula…

   ![](https://substackcdn.com/image/fetch/$s_!az1A!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fffdeb8ba-a9bd-475c-b157-5be0b173eec2_525x174.png)

   …you get a divide by zero error. Which is nature’s way of saying “Bruh, you can’t lose with this proposition you should bet 100% why you asking a calculator.”
2. The second user note for using *edge/odds* is noticing a a counterintuitive idea:

   *For a given level of edge, the optimal Kelly fraction to bet **decreases** as you get better odds (ie the denominator increases).*Kelly has a preference for high win rates, an attribute that always arrives with negative skew.   
     
   We’ll address this in the next section.

## Money Angle For Masochists

**Bias towards negatively skewed bets**

Consider 2 bets:

1. A 10% chance of getting paid 10-to-1, 90% chance of losing my bet  
     
   The expectancy is straightforward. If you start with $10 and play 10x betting $1 on each trial you will lose $9, and your last dollar will get you paid $10 leaving you with $11 total. A 10% total return or 10% arithmetic expectancy.   
     
   Using the [spreadsheet](https://docs.google.com/spreadsheets/d/1-nbI64qWBrtHpseOjhLQqP75kBstNxjYE2yIVJ_TPQg/edit#gid=0):

   ![](https://substackcdn.com/image/fetch/$s_!aDIL!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F708d02dc-4949-425c-b339-022288b3034e_247x141.png)

   The prescribed Kelly fraction is to bet **1%** of your capital on this proposition.   
     
   This is a positively skewed bet. You lose most of the time, but win a large amount occasionally.   
     
   Let’s look at a negatively skewed bet with the same 10% expectancy.
2. A 90% chance of getting paid 22.22%, 10% chance of losing my bet  
     
   Again, we start with $10 and bet $1 each time. You will earn $.22 9x or $2 and lose a dollar on the 10th trial. Once again you’re net profit is $1 or a 10% expected return.   
     
   But look what calculator spits out:

   ![](https://substackcdn.com/image/fetch/$s_!4AlX!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F868609b3-186c-49ef-a814-d14ce628893b_246x138.png)

   The expectancy is the same but now Kelly wants you to bet nearly 1/2 your bankroll.

My intuition is that Kelly conclusions are loaded on volatility as opposed to higher order moments of a distribution. I’ve discussed this many times but to find the links I asked [MoontowerGPT](https://app.moontower.ai/chat):

[![](https://substackcdn.com/image/fetch/$s_!1mLL!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Facf1c5c7-d26c-4d58-bcd2-895717d8ba89_546x868.png)](https://substackcdn.com/image/fetch/$s_!1mLL!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Facf1c5c7-d26c-4d58-bcd2-895717d8ba89_546x868.png)

The first link of the responses is the most relevant (it’s embedded in the second link as well):

***🔗[Lessons From A Skewed Coin](https://moontowerquant.com/lessons-from-a-skewed-coin)***

Kelly’s bias towards negatively skewed bets is already understood:

![](https://substackcdn.com/image/fetch/$s_!eZTR!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa6a05b7-9a6e-4b21-976b-7b143ba0429a_480x231.png)

[tweet link](https://x.com/darjohn25/status/1207128973068496902?s=20)

And here you have Euan’s adjustment:

***🔗[The Kelly Criterion and Option Trading](https://taltoncm.blogspot.com/2017/10/the-kelly-criterion-and-option-trading.html)***

[Euan needs no boost from me but I’ll add that his book *Positional Option Trading* was terrific. My notes [here](https://notion.moontowermeta.com/positional-option-trading-by-sinclair)]

In real-life, almost nobody is aggressive enough to bet full Kelly (at least amongst those who would consider using Kelly in the first place). Half or quarter Kelly is more common and Euan’s adjustment will lower the prescribed full Kelly amount even further in the presence of strong negative skew.

This bit from *[Fortune’s Formula](https://notion.moontowermeta.com/fortunes-formula-on-the-kelly-criterion)* is instructive:

> *A Kelly's bettor’s wealth is more volatile than the Dow or S&P 500 have historically been. In an infinite series of serial Kelly bets, the chance of your bankroll ever dipping down to half its original size is 50%.   
>   
> A similar rule holds for any fraction 1/n. The chance of ever dipping to 1/3 of your original bankroll is 1/3. The chance of being reduced to 1% of your bankroll is 1%.   
>   
> Any way you slice it the Kelly bettor spends a lot of time being less wealthy than he was.  
>   
> A Kelly bettor has a 1/3 chance of halving the bankroll before doubling it. - The half Kelly bettor has only a 1/9 chance of halving before doubling.   
>   
> **The half Kelly bettor halves risk but cuts expected return by one 1/4**.*

* If you have gotten this far, you’ll probably [enjoy these poll questions](https://x.com/KrisAbdelmessih/status/1764107152615186898?s=20) which strike at a lack of strict risk ordering and transitivity in comparing propositions.

* I’m done writing about Kelly and my current take is when faced with a bet whose properties lend themselves to the formula I’d like to see what it prescribes to get a ballpark for the upper bound of how much to bet. The ultimate choice of sizing would incorporate my instincts about the shape of the payoff and personal comfort.
* I’ve shared my summary of the Haghani bet sizing study and the overwhelming conclusion is people, including economists and grad students, instincts are quite poor on bet sizing. Just acquiring the knowledge that Kelly exists would help a reader recruit their “System 2 thinking” even if the details are foggy. This was a widely read post:  
    
  🔗***[Bet Sizing Is Not Intuitive](https://moontowermeta.com/bet-sizing-is-not-intuitive/)***

---

This week [the beta for moontower.ai opens to a portion of the waitlist](https://x.com/KrisAbdelmessih/status/1762899858019733876?s=20).

Tomorrow, we will also start dripping the second and final unit of the Primer which is an implementation manual that accompanies the conceptual framework.

Here’s a short bridge between the 2 units:

* ***[Intro To The Funnel Process](https://moontower.substack.com/p/primer-7-intro-to-the-funnel-process)***

---

## A quote to start your week

![](https://substackcdn.com/image/fetch/$s_!TRey!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2515fbb8-7488-449b-af53-984738386477_484x174.png)

[tweet link](https://x.com/neuranne/status/1761127797047624020?s=20)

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

[Subscribe now](https://moontower.substack.com/subscribe?)

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131)
