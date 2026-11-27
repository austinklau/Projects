---
title: "surfing volatility"
subtitle: "Moontower #263"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-03-16T12:05:33.118Z"
url: "https://moontower.substack.com/p/surfing-volatility"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 2556
---

# surfing volatility

*Moontower #263*

Friends,

Market’s been pretty wacky so lots of yapping down below. I’ll keep it short up top here.

I have a lot of trips upcoming. Vegas with a few couples next weekend to celebrate a friend’s 50th and see Nate Bargatze. Texas for Spring Break. LA next month to take the kids to see AC/DC (little guy loves Angus as he should). 25 year Cornell reunion in early June before summer travel in Sorrento/Taormina/Malta for my cousin’s wedding and some add-ons.

Only a small part of it is on the touristy side so most of this article I’m going to share doesn’t really apply, but if you have some travel upcoming, this piece by Kevin Kelly has been making the rounds. A lot of unconventional advice, you’ll probably find something useful in it:

***50 Years of Travel Tips*** ([13 min read](https://kk.org/thetechnium/50-years-of-travel-tips/))  
by Kevin Kelly

---

### Money Angle

At the close of Friday, I was looking at far OTM gold put spreads.

With GLD at $275, the April 251/249 put spread is similar to a binary bet that GLD expires below $250 at expiry or about a 10% sell-off.\*

You get 39-1 odds.

[![](images/03bcf93d93817f93.png)](https://substackcdn.com/image/fetch/$s_!UV6C!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4fed9269-eabb-404c-ba9a-fc10b7cf5bf4_1527x895.png)

This is using market-based pricing, net of skew.

At-the-money vol is 16%.

Turns out 39-1 is about the right odds if we use 16% as a standard deviation. When I say “about right” I simply mean the gold left tail is basically conforming to an out-of-the-box Black Scholes distribution. I don’t mean B-S is “right” just that the put spread odds conform to what the B-S would say.

I wouldn’t expect that for SPX puts, but gold downside doesn’t have that much skew or tail fatness.

See the table mapping ATM vol relationship to the likelihood of ~10% selloff in a Black-Scholes world:

[![](images/cec6c73889563762.png)](https://substackcdn.com/image/fetch/$s_!ipJt!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F093834d1-686c-4115-8910-e87ebb6e5e3f_1575x883.png)

But a lesson that is far more important jumps out:

***Implied volatility—the second moment of the return distribution—has almost no direct connection to the probability of catastrophic price moves!***

Look how likely a 1-month 10% selloff is as a function of implied vol. If vol is 15% instead of 12% such a sell-off is 4x as likely and if it’s 18% instead of 12% it’s 10x as likely.

Just think of VIX…it can easily be 12 or 18, right? But what you should really take away from that is that volatility tells us very little about the tails.

#### **Option Pricing on the Wing**

A few things option traders learn early about pricing tails:

1. *At-the-money volatility tells you nothing about the true probability of large moves.*
2. *Tail risks are not just “scaled-up” versions of small market moves.*
3. *Historical data is almost useless for extreme events because of sample size is too small to build robust probability estimates.*

Instead, traders price tails based on…other tails.

Not backtests.

I invite you to keep your eyes open for sales pitches that pretend they know the likelihood of extreme moves and how they claim to know it. And if the sample sizes weren’t small enough, marketers might try to condition the probabilities — “when the market does X the probability of an extreme event does Y” which reduces the sample sizes even more. Godspeed with analysis that looks like that.

Inferring tail behavior from the meat of a distribution is so sensitive to small changes in volatility — so sensitive that it’s a clue that they’re not strongly related. I’m not making a math argument (I’m sure many readers could say what I’m saying formally). It’s a common sense observation that falls out of the volatility itself being volatile and sensitive to sampling.

The true odds of extreme moves are unknowable but there’s no reason to think they move increase an order of magnitude when VIX goes from 12 to 18, or for that matter, get cut by an order of magnitude when VIX falls from 18 to 12.

\*The concept explained in *[a deeper understanding of vertical spreads](https://blog.moontower.ai/a-deeper-understanding-of-vertical-spreads/)*

### Money Angle For Masochists

Friday’s IBIT options expiration played out about as well as I could have hoped.

[I discussed my trades in videos [here](https://youtu.be/p1MNnfw_Fbw) and [here](https://youtu.be/7fJGxc0f9T8) and [here](https://youtu.be/1oyyOH6xj6Y).]

Near Friday’s close, I sold my April 38 puts, closing out a trade where I benefitted from both implied volatility (IV) and skew dynamics.

When I entered the trade, it was a ratio calendar where I sold elevated near-term vol to buy 2x 6-week teeny puts.

Specifically:

On March 4th, I initially paid 61 vol for the April 38 puts and sold them at 63 at the Mar14 expiry, while the Mar14 48 puts I had sold at 64.5 vol saw their IV get crushed as they pinned near my short strike. The stock was $48.50 when I put the trades on and was trading $48.14 at expiry.

The **ratio trade** collected **$0.65** on the small leg upfront, the fronts expired worthless and then I closed out the larger short leg at **$0.40** per contract, yielding a total profit of **$1.45**. When I break down the attribution, I see a small win on IV (although the vega isn’t as meaningful as the gamma/theta battle on options of these tenor), a giant win on realized, a small loss on delta, and then the positive luck on path which is the short expiring at the strike. (I know, broken record, but: **Short where she lands, long where she ain’t.)**

[On Thursday I’ll publish the actual attribution. It contains a big lesson].

I want to zoom in on the experience broadly because it’s a classic experience of what vol trading looks like.

#### Surfing Volatility

Here's a breakdown of the past **10 days** of positioning:

1. **Initial Trade Setup:** I liked selling near-dated IBIT vol while buying extra **teeny** options in the second month for a calendar spread. I structured the trade with a delta bias so that if I was wrong on direction, my risk was tolerable, and I wouldn’t need to hedge aggressively.
2. **Volatility Spike & Adjustments:** A few days later, IBIT fell, and vol spiked even further. Since I had extra “units” from my ratio structure, I took advantage by selling additional front-month options into the vol pop, which still seemed rich.
3. **Reversal & Volatility Decline:** As IBIT recovered from the lows, IV dropped, and I naturally got **shorter vol** as it rallied away from my longs (April puts).
4. **Buying Vol on the Dip:** Mid-week, I bought more options (August teeny puts) because vol had declined, and **relative to the broader vol landscape (the moontower “blob”), IBIT was now looking cheap**.
5. **Capitalizing on Vol Compression:** Those fresh vol buys turned out to be the **best-performing IVs on the board** today, as vols continued to drop. Now, with vol even cheaper, I have the opportunity to **roll my April and August teeny puts into straddles on a premium-neutral basis**—for example, selling 8 units to buy 1 straddle (2 units). For now, I sold my long April teeny puts near the close as my March shorts expire or “go away” but still have my Auggies.

![](images/e808d95b499593a6.png)

The screenshot highlights the options I own...the IV performed relatively well as vol comes in overall on the rally. The puts benefit from 2 forces:

1. a rolling up the skew as they become further OTM
2. the moneyness itself getting further away becomes vol is declining. It’s obvious that a fixed strike is a further percentage away as the stock rallies but the subtle effect is **declining implied ATM vol means it’s yet even further away in standard deviation terms pushing it to an even steeper point in the skew.**

#### The wave never ends

You ride and ride. The beach never comes.

Looking ahead to next week, if vol continues to come in, I’ll **roll my deferred puts up**, especially if BTC vols cheapen relative to the broader vol landscape. But really, this is just about having a **game plan for everything**—something is always relatively high or low, and you just react to what the market gives you.

A common mistake is focusing too much on whether an option will ever “get there.” The reality? **Those deep OTM options that seem like obvious sales are always absolutely expensive.** But that doesn’t matter. **They’re almost like options on options—ammo. The owning the extra wings in this case allowed me to sell more weekly March options when they popped again because I owned what I like to call “the trap door”. My risk was capped. It’s always easy to dismiss OTM options as expensive because the mind says “that’ll never happen”. But that ignores the path of how market expectations and vols change as the underlying moves.**

If the options I’m long never get there, that’s fine. Because the game isn’t about binary outcomes; it’s about **surfing volatility.**

If you fixate on “I can’t buy that option because it’ll never get there,” you’re trapped in **directional mode.** The real game is **3D vol thinking.**

[If you don’t want to think dynamically about path and stay directional, vertical spreads are safest.]

---

Personal bit of commentary about the art of vol trading. Open to discussion on this because I’m curious how other option traders think:

“Surfing volatility” is the best way I can convey how I see vol trading. It feels closest to the essence. I guess I came into this paradigm because I never bothered to learn much about fundamentals or forming opinions. I never thought my ability to differentiate on that would have an ROI. Too competitive. Most people learn about trading from the realm of investing either in college, or their uncle who read Ben Graham, or CNBC. All of these sources suggest that you should compete to analyze if a stock will go up or down. It’s predicated on prediction and having better information.

That’s not what option trading feels like, at least how I practice. It’s “surfing with an alien”.

[![](images/6ebf7953cda14fb0.png)](https://substackcdn.com/image/fetch/$s_!jIru!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9105de7b-2813-4cca-8289-0501cade51d1_627x420.png)

The cover of Joe Satriani’s most popular album. It was released in 1987 and sold over a million copies.

It’s not how normie investors think with their religions like value investing or real estate for the long run or whatever.

It feels like atheism.\*\*

(Unfair comparison alert though: investing <> trading)

The world of option traders has many different styles, blending market context with vol understanding with various weights. Almost all my weight is on pure vol dynamics. Which is a pretty demented way to see. It usually requires holding my nose to make uncomfortable trades that disagree with my opinions if I allowed myself to indulge them.

But I think there’s something to that.

Opinions are mostly trash (although I’m grateful for them because that’s what makes others trade). They’re trash because to be successful with them they must be both out of consensus and correct which is, by definition, rare. Even further, **someone with worthy opinions must not only be out of consensus and correct, but bet huge on the few times when they will be correct since most of the time they will be losing a small amount (out of consensus trades are cheap but usually lose).** This is either the realm of genius or got lucky on one giant bet. Neither is a life strategy I’m eligible for or have the stomach for.

Vol trading on the other hand looks like a cushy version of life in the coal mines. Pick away. Process. Try not to die. When it goes well it feels like you are using the wave’s energy to push you forward while you carve minor adjustments, reflecting your style. It’s actually fun.

When it doesn’t, it’s usually because it’s a crowded day in the lineup without enough waves to go around. Everyone is focused on the one roller that comes in. If you don’t paddle to the exact spot, you miss it and the lulls between sets are looooong.

A last aside: there’s some weird real-world bleed from my way of seeing things. I have very little respect for most opinions. Not in a hateful way, just that “your thoughts are nothing more than entertaining curiosities wrapped around the insecurities that dotted your particular path to being wherever you are today”. I think the same of my own opinions. Notice how I usually call them biases. An area where I differ from a lot of traders I’ve known — I do yap a lot. Tens of thousands (sounds fancy like that eh?) see my ramblings. But traders know that words are confessions. Listen, say little. Everytime you open your mouth you give away info, just as every bid or offer leaks an opinion, and just as the lack of a bid or offer leaks a consensus.

[![](images/769e9d4f54f027a9.png)](https://substackcdn.com/image/fetch/$s_!zgRx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1a446d73-5312-4ce1-9881-94f28910915d_676x1036.png)

https://x.com/KrisAbdelmessih/status/1895944556962857039

\*\*This is an underappreciated aspect of SIG or Jane Street style training. It’s utter ego depletion. If you open your mouth it’s like placing a bid or offer. That environment makes you incredibly careful to respect opinions as tradeable bets. It’s not how most of the world operates. Imagine if every time a politician opened their mouth you can say “sold, how much you wanna bet on that?” 99% of statements in the world would disappear overnight. While most people will never go through an environment like I’m describing, you can get a taste if you ever go to one of Ricki’s [bootcamps](https://trading.camp/). She even refers to your statements as “claims”. It reminded me of training and of how lazy my thinking can be since being removed from that environment. It takes energy to override heuristics but parsing claims closely enough to be profitable requires higher res examination than the realm of “generally true” that heuristics import from.

One of my cranky opinions, discount freely, is that the asset management world is the vitamin industry. It sells placebos. If effectively hides behind beta and long feedback loops from which learning anything deeper than heuristics is either impossible or unincentivized.

The trading industry is the beneficiary. If the investing world shut its collective mouth and CNBC and all its media cousins were blacked out, there would be no prey, no trading, but also no liquidity. Alas, my uncranky response to myself: we are all free riders on the fact that overconfidence is a human birthright.

### **Videos this week**

Thursday 3/13/2025:

Tuesday 3/11/2025:

Monday 3/10/25:

---

### Fwiw

My favorite Satch tunes are [Ten Words](https://www.youtube.com/watch?v=j2OYsISc3eM&ab_channel=JoeSatriani-Topic) and [Come On Baby](https://www.youtube.com/watch?v=aw_OBfbh3tc&ab_channel=JoeSatriani-Topic) which was a love song to his wife.

Stay Groovy

☮️

---

**Moontower Weekly Recap**

* *[4 years removed — a reflection on my biggest bet](https://moontower.substack.com/p/4-years-removed-a-reflection-on-my)*
* *[a misconception about harvesting volatility](https://moontower.substack.com/p/misconception-about-harvesting-volatility)*

---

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
🔖[Guides To Reading I Enjoyed](https://notion.moontowermeta.com/guides-to-reading-i-enjoyed)  
🛋️[Investment Blogs I Read](https://notion.moontowermeta.com/investment-blogs-i-read)  
📚[Book Ideas for Kids](https://notion.moontowermeta.com/book-ideas-for-kids)*

***Fun***

*🎙️[Moontower Music](https://notion.moontowermeta.com/moontower-music)  
🍸[Moontower Cocktails](https://notion.moontowermeta.com/moontower-cocktails)  
[🎲Moontower Boardgaming](https://notion.moontowermeta.com/moontower-boardgaming)*

### **Upgrades**

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=147734423)
