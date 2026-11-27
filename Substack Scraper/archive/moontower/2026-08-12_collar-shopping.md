---
title: "collar shopping"
subtitle: "Moontower Munchies #163"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-08-12T11:29:02.424Z"
url: "https://moontower.substack.com/p/collar-shopping"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1330
---

# collar shopping

*Moontower Munchies #163*

Friends,

First thing…

My last post, *the sound of inevitability*, traveled far, with tens of thousands of reads across all channels. Not all the posts I spend a lot of time on do that, so thanks to everyone who read it.

Panoptica picked it up and formatted it much nicer than I did. You can check it out [here](https://www.panoptica.com/the-sound-of-inevitability/). Matt called me to ask about the process for writing it. If you’re interested in that kind of thing and an extremely off-the-cuff (ie me being totally unpolished) discussion, here ya go:

Moving on.

At the end of July, Dean Curnutt [tweeted](https://x.com/Alpha_Ex_LLC/status/2082788196052619310):

[![](images/3867ff2e5a73eb11.png)](https://substackcdn.com/image/fetch/$s_!IpZF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F16cb8a12-9a27-4742-8a29-953cbcc7a0fd_589x939.png)

The thread should sound familiar. Weeks earlier, Dean tweeted about SNDK vols presenting attractive collar pricing for hedgers.

From *[high implied vol can work for or against you](https://moontowermeta.com/high-implied-vol-can-work-for-or-against-you/)*?:

> *The high vol is a gift to the natural holders. Millennial employees can lock in their unborn grandkids’ inheritance.*
>
> *A non-technical way to appreciate how high vol creates this opportunity in upside call vs downside put differentials: Imagine a stock starts at $100. It gets to $125. From $125 to $150 is only 20%. But if the stock fell to $75 the distance from $75 to $50 is 33%. Both $50 and $150 are 50% from the initial price, but in a compounding sense 150 is much “closer” to the starting value than $50. The higher the vol the less “distance” a fixed dollar move represents. As implied vol increases OTM calls grow faster in value than OTM puts. This is the source of the attractive pricing you see in the risk reversal (ie option collar).*

That pricing falls out of the risk-neutral world that rests on “no-arbitrage” assumptions. In fact, the lognormal return process, described in the quote without ever using the word “lognormal”, is only one of many assumptions. The forward price of the stock is also assumed to be a function of the risk-free rate, which pushes the price that the options are based on higher than the spot price. This, of course, pushes up calls and puts down by their respective deltas. These assumptions conspire to make calls look quite expensive relative to puts to someone comparing the risk-reward of options intuitively.

Intuition would likely lead to very different prices, but present an arbitrage in the process because you live in *[the real world not the risk-neutral world](https://notion.moontowermeta.com/real-world-vs-risk-neutral-worlds)*.

A few examples from that post:

* Warren Buffett sells the long-dated puts because he believes the no-arbitrage assumption of the risk-free rate underestimates real-world forward prices. The option trader he faces is quite content to buy those puts since they are looking for an easy flip in the vol market.
* FX carry. The speculator holds the future for the risky but generous profit the risk-neutral price creates. The derivatives trader is content to make a penny of arbitrage profit.

This is an admittedly mind-bending state of affairs, but it creates disagreement because of different horizons. This is the basis for trade!

The collars (also known as *risk reversals* or *fences* depending on the trading floor you grew up on) are another example of risk-neutral assumptions presenting wacky prices to those who don’t require arbitrage to trade.

The arbitrageur prices the collar like a contractor bidding a job. The daily hedges are materials and labor. The replication price is a manufacturing cost. Call it $500 per square foot. But the client trading the collar is looking at the finished house represented by the payoff of where the stock lands. They are happy to pay $500/ sq ft if the final product is worth $800/ft. The derivatives trader is not underwriting the final value but operating a cost plus business. They have no view on the value of the final product. It’s literally none of their business.

If you want to tangle with this deeper, you are welcome to revisit *[how to get arbed with perfect information (again)](https://moontowermeta.com/how-to-get-arbed-with-perfect-information-again/)* but take heart that you aren’t alone if you struggle with the idea of no-arbitrage replication. I always say it’s the “bridge of asses” for finance.

**Collar Shopping**

Dean’s tweets highlighted stocks where the calls you overwrite can finance a fairly high strike put, creating an attractive hedge and therefore risk-reward to a long position.

Consider an example where you buy a $100 stock and a 1-year 20% out-of-the-money put while selling a 1-year 40% out-of-the-money call at the same price as the put. In other words, a “zero-cost” collar. The most you can lose is 20% in the case where the stock tanks. Your upside is capped at 40% before your shares would be called away. If you think the stock has a symmetrical distribution where it’s going up or going down are the same probability this looks like a good bet because you are getting 2-1 odds.

If the collar costs $2 or 2% of the stock price, we can roll that into the basis (so $102). Now you are risking 22% to make 38%, a risk reward (R:R) of 1.73 to 1.

This is a snapshot from the Moontower Collars Workflow on 8/11/26 for options with about 3 months to expiry.

[![](images/46f8783f8a720e46.png)](https://substackcdn.com/image/fetch/$s_!ujh7!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb2ab4816-e2a2-4b22-aa78-395b4221f0ca_2143x715.png)

Every row on the screen prices the package of buying the .25 delta put, selling the .25 delta call, and buying the stock.

You can restrict your universe to certain sectors and re-sort. You can filter for stocks a certain threshold above their moving average or stocks that are strongly correlated to each other to hunt for the best bang for your buck for a given beta, or just any number of screens to narrow your candidates.

**A thread for the masochists**

The strikes here are delta-defined, so the vol gap between names is already baked in. You could imagine beta-adjusting the strikes to go a step further (although you’d need to use the API/MCP).

[Beta](https://moontowermeta.com/from-capm-to-hedging/) is correlation times the vol ratio. So if correlation < 1.0, beta-adjusting pulls the call strike in toward at-the-money. You’re short that call in a collar, so a nearer strike prints fatter making the risk-reward look better. But it’s a trade-off. The result comes from truncating idiosyncratic upside that is not captured in beta.

Defensive-minded investors should take note (as Dean clearly has). The multi-year highs in deferred interest rates (pushes up forward prices) and the fact that high-flying stocks that have made concentrated investors quite rich are also relatively high-volatility presents those of us in the real (not risk-neutral) world an attractive menu of hedges.

**A final puzzle for the masochists**

Collared stock has the same hockey stock diagram as owning a call spread of the same strikes but the total cost will vary by some amount. How much is the amount and why? The hint lies in put-call parity. Solving this should feel like a puzzle and is a step on the “bridge of asses”.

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
