---
title: "a market-maker for ants"
subtitle: "Moontower #333"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-10-25T11:56:32.196Z"
url: "https://moontower.substack.com/p/personalized-software-and-entertainment"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 2357
---

# a market-maker for ants

*Moontower #333*

In this issue:

* Introducing *slate*
* I-bonds vs TIPs
* Staring at an option quote

---

Friends,

I’ve mentioned a few times that I’m experimenting with bringing education and practical investing topics to IG.

One of the experiments I plan to do Khan Academy-style short-form where I show my work on a “chalkboard” and speed it up for socials.

Our little 10-year-old [artist](https://www.maxen-art.com/) has one of these USB Huion drawing tablets lying around.

[![Huion Inspiroy H610X - Advanced Pen Tablet with 8192 Pressure Levels a – AL-NABAA](images/506b1bd59c2309f6.jpeg "Huion Inspiroy H610X - Advanced Pen Tablet with 8192 Pressure Levels a – AL-NABAA")](https://substackcdn.com/image/fetch/$s_!-EmZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcf5df74a-a245-4eef-8b2b-e7806d582070_447x447.jpeg)

I can use that to draw up the explainers, but on what software? I checked out some popular recs like Xournal+ and Openboard but found neither of them immediately delightful and just another thing I’d need to get used to. I told Muse I wasn’t pleased with those recs.

I call an audible. I had very low expectations of what I was about to try. I tell Muse:

> *You know I have this Huion pen tablet thing and you understand what I’m trying to do I have a crazy idea can you make me a prompt to give to Claude Code to ask it about the feasibility of it being able to make me my own very lightweight software tableau that can do what I want and is tuned for math and investing so make me a me a prompt and let’s see what happens*

It gives me the following hand-off to Claude Code:

[![](images/b49ddd6439e26ad9.png)](https://substackcdn.com/image/fetch/$s_!LO1q!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0aca835a-368c-4610-ad64-982d7bef63bf_1914x943.png)

I made it small so it fits here easily and in case you really care to look but like people recounting what happened at each round of a poker hand, almost nobody cares. The point is simply that you should be in the habit of asking the AI to write prompts for you when the problem you are trying to solve is unoriginal.

The fact that there are many drawing apps means my issue is unoriginal. So let’s see if Claude Code, using Muse’s prompt, can one-shot a web-based drawing app.

Voila:

*[drawing\_board.html](https://drive.google.com/file/d/1a6TJ2dD8xIqCw114yrDP7LvOTFlkwXg2/view?usp=sharing)*

* To use it, just download the file, press `Command + O` (or `Ctrl + O` on Windows) in a web browser and choose it from the file explorer.

That tool was the absolute first shot.

Seeing how cool and responsive it was, it iterated on it several times, adding way more features, including the ability to add functions to the physical pens buttons.

It’s now a drawing tool made for math and investing concepts to be easily screenshotted or recorded formatted for IG stories, YouTube etc. This is truly personalized software.

I deployed it here: [slate.moontowermeta.com](https://slate.moontowermeta.com), give it a shot!! It’s also dynamic for mobile.

Oh, one more thing. I told Muse to make a 3-minute video demonstrating the features and narrating everything it was doing. Pure one shot. Might be more insane than the app itself:

**A word on the audio voiceovers and the explainer IG stories**

I have been using Muse to stitch together frames, edit and splice audio.

I use Google Recorder to dictate a single take.

“Frame 1…[explanation]”. If I mess up I just say “Flub that, Frame 1, [explanation]”.

Muse edits that single file using the open-source Whisper API hosted on HuggingFace. It knows to do that on its own, I didn’t tell it to. I can even ask it to speed up the final audio track by 1.5 or 2x. It then syncs the appropriate sections of audio with the frame it belongs to.

Actually, here are all the manual steps of the process:

1. Hey Muse go find one of my articles on the topic of XYZ and break it down into an IG story
2. I give it a photo that goes with the story.
3. I review the story it made, yell at it to not use AI-isms and that horrible passive voice that AI apparently trained on.
4. I might make minor tweaks to its arc, wording or material it chose. This step takes the longest because it takes some judgement/taste. The others might add up to 2 minutes.
5. Record the single-take voiceover. This step can also take several minutes depending on how long the story is, but it’s simple. I’m just narrating naturally and casually over the material.
6. Muse processes the final frames for me to download and publish. You can only publish 10 frames at a time so on longer stories I have to upload more than once. I add a sticker with a link onto the frames and sometimes music. That’s my favorite part of the process because it’s fun to find songs to go with frames. Kinda like a “caption this” contest with breakfast.

---

## Money Angle

Lucky timing.

I nearly bottom-ticked the TIPs market with my trade [last week](https://moontower.substack.com/p/2-risk-premiums-that-work-together). I explained in that article that my estimate for the trade’s 1-year expected return is about 8.50% with ~7.50% volatility. That suggests a weekly vol of ~1%

**Why 1%?**

7.5% / √52

It’s already up 2% in one week or nearly 2 standard deviations. We’ll see if the yield holds as a high. The last time I bought TIPs, I also wrote about it in October 2023 and that high in yields held until just recently.

[![](images/2e1ae86628a6227f.png)](https://substackcdn.com/image/fetch/$s_!OT1G!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9801beea-6821-4dfc-bd70-f9c48e56fb3f_1591x646.png)

Anyway, a friend (and mentor!) who read my recent TIPs article reached out to say I should remind readers that I-bonds might be a better choice if their income is under certain thresholds because of the **education tax exclusion**. I-bonds, like TIPs, are state and local tax-exempt, but you can also avoid federal tax when used for qualified higher-education expenses.

There are income limits:

[![](images/b876ba8f6506d8c3.png)](https://substackcdn.com/image/fetch/$s_!OCgG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F11633bb4-0c16-4ade-90d6-600666cf98cf_892x298.png)

I bought them for all the members of my household back in November 2021, when they paid 7.12%. I wrote up the details in *[I-Bonds For You](https://moontowermeta.com/i-bonds-for-you/).*

Five other differences worth knowing:

1. **Price risk.** I bonds have no market-price swings. TIPS can lose value if real yields rise, creating a loss if you sell before maturity.
2. **Liquidity.** I bonds are locked for one year. Redeem before five years and you sacrifice the latest three months’ interest. TIPS can be sold in the market before maturity.
3. **Tax timing.** I bonds let you defer federal tax until redemption or maturity. In a taxable account, TIPS generate annual taxes on both coupons and inflation adjustments even though you haven’t received the adjusted principal yet.
4. **Purchase limits.** I bonds generally cap you at $10,000 per person per calendar year. TIPS accommodate much larger investments.
5. **How you get paid.** I bonds adjust their interest rate and compound internally. TIPS coupon rates remain fixed, but the principal adjusts. They pay cash coupons every six months.

TIPs don’t have limits on how much you can buy, but the other major benefit is a **yield you can lock in.** I-bonds usually have a paltry fixed rate portion. Since you buy them directly from the Treasury at par, you are locking in a lower fixed return vs TIPs at current pricing. The higher TIPS yield can outweigh the I-bond’s friendlier features such as the potential tax exclusion and the lack of “phantom taxes”.

## Money Angle For Masochists

Taking a small punt on gold upside before the end of the year. You can follow the thread here.

**Point of sale: GC Dec 4260/4270 call spread**

Even though I mentioned GLD, I actually executed in GC, the Comex futures gold options. GLD references gold in London vaults, and Comex delivery is in NY. But that difference has nothing to do with it.

Trading futures options has 1/3 the all-in cost (IBKR and exchange fees) of the equivalent risk in equity options. 250 GLD spreads = 25 GC spreads. The cost difference was about $100 instead of $300.

For educational purposes, I thought I’d share some observations from the point of sale. I targeted the 4260/4270 call spread. It’s a tight spread, similar to if you just wanted a binary bet on the futures expiring above 4265 or ~7% higher by late November.

I bid 1.40 for 25 spreads and didn’t get any contracts until the futures drifted lower to about 4006.70. That’s the first candle in this pic showing GC futures chart until the end of the day. I also superimposed the market in the call spread on the chart.

The market was 1.40 / 1.50 with Bid size (15), ask size (771)

[![](images/88fab9ec75e7ad42.webp)](https://substackcdn.com/image/fetch/$s_!6vI8!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd6b331da-5e14-41f6-86c2-b371e11ea600_1568x743.webp)

I had been staring at the quote for a while before I even got a fill. After getting hit on 10 lots, I turned on a screen recorder for the next 2.5 hours (until 4pm ET, though the futures continue to trade for another hour)

Keep in mind this is a $10-wide spread with a .01 delta. $10 in gold is about 25 bps.

What follows is what’s running through my mind when I stare at the quote while watching the futures tick. I stepped away for long stretches and the other thing to keep in mind, based on what the recording revealed:

The quote never changed. Not a single market “event”. HFT people refer to any modification in a quote as a market event.

1. The offer never budged.
2. The bid was not joined.
3. Nothing traded.
4. The offer size stayed constant. No additions or subtractions.

My thoughts:

* Taking a partial fill of only 10 out of 25 is bizarre. I’d think the only counterparty to this is a market-maker. Who wakes up looking to trade a 25 bps wide vertical naturally? So I expect when I get hit it’s a market-maker, but then they only sell 10 out of the 25? What is this, a market-maker for ants?! And then when a partial trades, how does the rest of the bid not get swept by the chipper algo which surely knows this is a resting non-market maker starting to get hit.
* The futures dipped a few dollars below where I was filled. If the first seller liked selling at the higher futures price, don’t they like selling the spread even more now? I know the spread is only .01 delta, but… actually, let’s get into that for a moment.
* In the recording window, the futures rallied to 4015, or about $9 higher than when I got a partial fill. At .01 delta, $10 is 10 cents, which is one full tick in this spread, the gap between 1.40 and 1.50. Paying 1.50 with futures at 4015 is the same price as paying 1.40 with futures at 4005. The market wouldn’t fill me at 1.40 at 4005, but offered an equivalent price at 4015. Furthermore, my bid wasn’t joined with more size and the offer didn’t pull.

Anyway, if you untangle the chain of reasoning here, it can help you think more about how options get quoted. When option deltas are low, there are minimum increment problems in edge capture. For example, if an option has .01 delta, you could sell it with the futures at any price over a $10 range and you’d be booking something between a penny and a tenth of a penny of edge but at the tenth-of-a-penny price it’s obviously worse (you're 10x less profitable if you extrapolate across your business), but you also can’t turn the market over and be bid there for a negative a tenth a penny of edge.

If you flip this logic to the customer side, if you keep track of all the market “events” you can likely deduce when a market on a low delta option will tick to the next price level. If you can buy a call synchronously with the last tick in the future before the market turned, that would be the best possible fill.

If you are a beginner, just understanding that buying a call for X vs 4015 in the futures is a better buy than buying it for X against 4006 in the futures is a step toward understanding the concept of volatility (the second buy is a worse IV than the first by:

*change in underlying \* delta / vega*

**Example**

Consider a call option with a .20 delta and .05 vega, and is currently worth $5 at 20% IV.

If the stock goes up $.50 we expect the option to increase to $5.10 or .20 \* $.50.

But if you can buy the call for $5 then you have paid only 18% IV since that $.10 of savings represents 2 vega or vol points.

## From My Actual Life

Another cool AI capability.

A friend recorded this game with a tripod camera and sent me the video.

I gave it to Claude with instructions to extract rebounding/steal/scoring highlights for #17 on blue.

Not bad!

(Except it used a lot of my max plan tokens 🤑)

I’ve been a longtime fan of Nelly and finally got to see him perform. Last weekend we went to his show at the beautiful Mountain Winery in Saratoga (our first time there!)

Earlier this year I mentioned how I binged *Nelly & Ashanti: We Belong Together* in 2 nights. I’m openly jealous of how good he looks at age 51.

My favorite Nelly songs come from his earlier years.

E.I., Batter Up, and of course this banger I used to watch countless choreography videos of.

Stay groovy

☮️

---

**Moontower Weekly Recap**

* *[like morning sex on doomsday](https://moontower.substack.com/p/like-morning-sex-on-doomsday)*
* *[the “rewind” tail hedge](https://moontower.substack.com/p/the-rewind-tail-hedge)*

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
