---
title: "Numeracy Injection"
subtitle: "Moontower Munchies #48"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-01-24T16:13:39.221Z"
url: "https://moontower.substack.com/p/numeracy-injection"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 877
---

# Numeracy Injection

*Moontower Munchies #48*

Friends,

Some fun math stuff today all inspired by discussions I’ve seen online in the past week.

### Another Monty Hall Explanation

I saw a discussion online recently about the Monty Hall Problem. It was a debate about the best way to explain the solution. If you need a refresher on the problem and the solutions I wrote this a while back: [The Monty Hall Problem Is More Than A Game](https://moontowermeta.com/the-monty-hall-problem-is-more-than-a-game/)*.*

Many people are familiar with 99 or 1,000,000 doors explanation. I think this explanation is easier to grok after you’ve been given a more probability based explanation. The value of the 99 doors version is it highlights the beating heart of the problem — the host knows where the goats are!

Anyway, the discussion prompted me to draw out a solution I haven’t seen laid out this way before. It uses tree thinking (big surprise right?).

[![](https://substackcdn.com/image/fetch/$s_!N2zf!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F527a78bc-9e99-4258-9b45-100e5a6706f8_975x580.png)](https://substackcdn.com/image/fetch/$s_!N2zf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F527a78bc-9e99-4258-9b45-100e5a6706f8_975x580.png)

### X² and its neighbors

What’s bigger:

20 x 20 or 19 x 21?

And is your answer generally true.

This is the same as asking, what’s bigger:

X² or (x-1)(x+1)?

Somewhere in your mental library, there’s a dusty text probably wedged between the book called “Polynomial” and the volume named “Completing the Square” that will remind you that (x-1)(x+1) = X² - 1

Which means your answer generalizes:

400 > 399

X² > X² - 1

So just knowing what 20² is means you immediately know what 18 x 22 is 396, X²-4.

The sandwiches around “20” continue down the squares:

17x 23 = 400 - *9*

16 x 24 = 400 - *16*

15 x 25 = 400 - *25*

Et cetera

### Clever Polling

This is [neat](https://twitter.com/ByrneHobart/status/1748865168828674187):

[![](https://substackcdn.com/image/fetch/$s_!LpDo!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faace8fdb-53a9-4d36-bfbd-d2b6fba5d158_454x634.png)](https://substackcdn.com/image/fetch/$s_!LpDo!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faace8fdb-53a9-4d36-bfbd-d2b6fba5d158_454x634.png)

I posted that I remembered reading about a sampling technique a long time ago for how to poll for things that people wouldn't answer truthfully (ie “Have you cheated on a test/spouse/taxes?”).

[@LoneSands](https://twitter.com/LoneSands/status/1748872449062514801) recognized what I was referring to:

> *The version I saw had you flip a coin twice before answering an agree/disagree question. If first flip was heads then answer honestly; on tails use the 2nd coin flip to decide.*

Ah yes, that was it. So how do you use this tree math to infer the “true” response rate assuming people follow the rules?

This is how I solved it….I just used some real numbers.

Suppose n = 1000 and I had 550 agree.

I expect that 250 are “agree” and 250 are “disagree” because of the second coin flip.

That means 300 people actually agreed.

The *true agree* rate then is 300/(200 disagrees + 300 agrees) = **60%**

LoneSands gave the general formula:

*True agree* rate = 2\*(*observed agree* rate) - .5

That’s friggin’ tight. I like that.

I wanted to bridge the general solution to mine for validation. This is a great opportunity to demonstrate how to use GPT for self-tutoring.

I gave GPT the general formula and then prompted:

[![](https://substackcdn.com/image/fetch/$s_!LP4o!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F48eb38bd-12cc-4272-8022-bc83f480bd57_566x847.png)](https://substackcdn.com/image/fetch/$s_!LP4o!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F48eb38bd-12cc-4272-8022-bc83f480bd57_566x847.png)

I needed to push a bit more because the bridge wasn’t complete. Luckily, GPT never gets tired of my tediousness.

[![](https://substackcdn.com/image/fetch/$s_!nccn!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe30a6659-f25e-42a4-94c1-cfd890717582_547x658.png)](https://substackcdn.com/image/fetch/$s_!nccn!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe30a6659-f25e-42a4-94c1-cfd890717582_547x658.png)

---

I’ll tell you a secret.

I’m taking Algebra 2 on Khan Academy right now. These notes remind me what has been refreshed or reinforced (I’m about 2/3 finished with the course):

[![](https://substackcdn.com/image/fetch/$s_!rsZ2!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbdd971ac-47aa-49b6-a9ea-4f00b4d1c38c_480x522.png)](https://substackcdn.com/image/fetch/$s_!rsZ2!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbdd971ac-47aa-49b6-a9ea-4f00b4d1c38c_480x522.png)

My plan is to re-do all my HS math through Calc BC and then assess what math I want to learn for the first time after that. It’s really different to take math as an adult because:

a) There’s no deadlines so the stress is gone

b) I actually care beyond a test score

c) Re-learning math after you’ve spent 20 years doing math at work (usually through heuristics and shortcuts passed down), you naturally try to draw connections between the math class examples and the problems in your field. For example, deriving the geometric series in Algebra 2 is synergistic with thinking about compounding problems. But the first time I took Algebra 2 I surely could care less about how much total distance a monkey swinging from a branch with a starting arc length of 50 ft who loses 15% per swing covers after 5 swings.

Math scratches the same itch as NY Times puzzle games for me, which is to say I don’t need an instrumental reason to do it. But it’s also a convenient discovery to hear one of the the late Charlie Munger’s big pieces of [advice](https://moontowermeta.com/the-goats-parting-wisdom/) (amongst many amazing bits of advice) to be “pay attention in HS math”.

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

### **Upgrades**

[Subscribe now](https://moontower.substack.com/subscribe?)

[Give a gift subscription](https://moontower.substack.com/subscribe?&gift=true)

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131)
