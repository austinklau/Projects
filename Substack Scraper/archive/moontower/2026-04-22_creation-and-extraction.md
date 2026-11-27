---
title: "creation and extraction"
subtitle: "Moontower Munchies #150"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-04-22T12:48:59.274Z"
url: "https://moontower.substack.com/p/creation-and-extraction"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1369
---

# creation and extraction

*Moontower Munchies #150*

Friends,

I’ll open with a thought that could probably just be a tweet on the limitation of markets.

I forget where I heard it, but it’s the idea that in capitalism, your wealth is a measure of “fucks given”. Did you give people what they want?

Ok. This isn’t wrong in the same way it’s not wrong to say ice cream comes from cows. It just leaves a lot out.

The 2 economic ideas that muddy the picture are consumer surplus and externalities. Consumer surplus lies on a spectrum depending on how competitive or monopolistic a particular market is. It’s not enough to create value to get paid, you have to also extract the value. If you’re in finance, how many underperforming asset gatherers do you know that would blow away the celebrity net worth of some of your favorite artists, musicians, authors, or actors. The value created vs extracted channel is very lossy.

The mediation of value created vs extracted is also downstream of rules, some of which are extremely sharp divides. Think of college athletes. They’ve always created tremendous value for their universities and alumni, but one day the most they can get is a scholarship and the next they can sign 7-figure NILs. Many of these athletes who don’t end up going pro are earning more in college than they ever will in their jobs later in life. Their value didn’t change. But their bargaining position did once their upside was allowed to float.

Finally, there are externalities. There’s a lot of rich Lee Garner Jrs out there. Or how about this one:

[![](images/a384293a4e32c97b.png)](https://substackcdn.com/image/fetch/$s_!SMPN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2463f488-dd56-4a05-ac93-aa2a355bfadc_804x1278.png)

If you want a spicy example, just remember that a decent portion of the population would put pharma companies producing vaccines on this list.

Finally, you have businesses that derive the bulk of their income from a small percentage of their customers. The ~~addicts~~ power users. From Zynga-like game companies, to modern versions of casinos ranging from brokerages, exchanges, and even card companies like Panini. I’m sure TB12 is getting into a great business that’s gonna make him even richer. You can decide if every dollar made in his life created the same amount of value.

On that note, we go to some munchies without a hint of irony.

***How to lose 170k in 95 minutes** |* [4 min read](https://news.delphimarkets.com/p/how-to-lose-170k-in-95-minutes)

Interesting one. The Kalshi market-maker mispriced the parlay, but then continued selling over many trades. I’m left to infer there was no alert to a human or no human responded to the alert that says you've been lifted X times in Y seconds, which I'd think is still a protection MMs code into their systems

***[Sports Betting for Profit 2a: Handicapping](https://robotjames.substack.com/p/sports-betting-for-profit-2a-handicapping)*** | [15 min read](https://robotjames.substack.com/p/sports-betting-for-profit-2a-handicapping)

Robot James builds a soccer handicapping model from scratch: expected goals, probability estimation, backtesting. The process is illuminating, although he admits this won’t beat the market. It maps cleanly onto how any systematic trader should think about edge discovery.

---

## One last time on risk-neutral arbitrage

I’m going to take a final look at *[how to get arbed with perfect information](https://moontowermeta.com/how-to-get-arbed-with-perfect-information/).*

A reader asked:

***How did I get to the 8/15 hedge ratio?***

It came from Prof Costa’s setup:

*A stock is 50/50 to go to $150 (up) or $75 (down) from $100. What is the no-arbitrage price of a 110-strike call on a one-period binomial?*

*p̂ = (100 − 75) / (150 − 75) = 1/3*

*Call value = 1/3 × $40 + 2/3 × $0 = $13.33*

*Delta = (40 − 0) / (150 − 75) = 8/15 of a contract*

Let’s take this apart.

#### **Risk-neutral probability of stock going up**

*p̂* is the risk-neutral probability of the stock going up.

How do we get that intuitively?

Start with the payoffs:

* Up\_payoff = 1.5x
* Dn\_payoff = .75x

The risk-neutral probability is the one that makes the stock price fairly priced given the possible payoffs. In other words, if you buy the stock, the expected return is 0. It must satisfy this equation:

*p̂ (*Up\_payoff) - (1-*p̂* ) (Dn\_payoff) = 0

Solve for *p̂*:

*p̂ (*Up\_payoff) - Dn\_payoff + *p̂*(Dn\_payoff) = 0

*p̂ (*Up\_payoff + Dn\_payoff) = Dn\_payoff

*p̂ =*  Dn\_payoff / *(*Up\_payoff + Dn\_payoff)

Concisely stated:

*p̂ = d/(u + d)*

*p̂*  = .75/(1.5+.75)

*p̂ =* 1/3

When in doubt, you can always set up the expected value equation and solve the algebra. You don’t have to memorize a formula.

But you can also put on your gambler goggles.

If something pays 2-1 odds like a money line of +200 or a prediction market trading at 33, then the implied risk-neutral probability is 1/3.

If you buy this stock, you risk $25 to make $50.

Just remember the intuitive odds to probability converter:

***x-to-y odds = y / (x + y) probability***

2 to 1 odds = 1/(2+1) = 1/3

**This is just symbols for “If I get paid 2-1 when I win, then I must win 1 out of 3 times for this to be fair”**

You can practice some more in these posts:

* *[the arbitrage reflex is more profitable than the opinion reflex](https://moontowermeta.com/the-arbitrage-reflex-is-more-profitable-than-the-opinion-reflex/)*
* *[Binary Straddle Example Based On The 2016 Election](https://moontowermeta.com/binary-straddle-example-based-on-the-2016-election/)*

#### **The hedge ratio**

Back to the original example…if you’re short one call, you buy 8/15 of a share to be delta-neutral. The numerator is the spread in the call’s payoff across the two states ($40 vs $0). The denominator is the spread in the stock’s payoff ($150 vs $75).

Delta is just ***option change over stock change***. How much the derivative moves for a move in the underlying.

The formula in terms of return:

delta = (C\_up - C-down) / S (Up\_payoff - Dn\_payoff)

delta of the 110 call= (40 - 0) / 100(1.5-.75) = 40/75 = 8/15 = .533

#### **Relative value**

To reinforce the main point of Prof Costa’s talk, risk-neutral probabilities are enough to make money if you can find an inconsistency between option prices and the underlying. The real-world probability doesn’t matter in a relative framework.

By understanding the distribution of the stock, we were able to compute a delta for any contract. That distribution implies some probability embedded in the underlying. This is not the same as the real-world probability, which is decreed to be 50/50.

Professor Costa showed that if you buy the stock which was underpriced (**although you didn’t know that because you computed it must be fair with a 1/3 probability of going up)** as a hedge on the call delta, then if someone paid anymore than the risk-neutral fair value of the call, even if they paid less than what the real-world implied probability price is, the dealer makes free money!

Work through the logic for a bunch of strikes and this is what you get if you sell the calls at the risk-neutral fair value (green) or real-world fair value (purple).

![](images/5619bd775baec325.png)

The dealer always wins against the real-world probability!

It is also true that the call buyer who pays some price between risk-neutral and real-world has positive expectancy but they don’t have an arbitrage.

So who loses?

The people selling the stock at $100 when the real-world probability is that it’s 50/50 to be 150 or 75. The stock should be $112.50.

**Learn more:**

🔗 Kellogg [lecture notes](https://www.kellogg.northwestern.edu/faculty/hagerty/ftp/Emp_Investments/Lectures/OptionPricing_EMP69.pdf) that walks through exactly this kind of binomial pricing and hedging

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
