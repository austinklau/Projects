---
title: "Eagle-eyed chart reader"
subtitle: "Moontower Munchies #98"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2025-02-12T13:11:29.992Z"
url: "https://moontower.substack.com/p/eagle-eyed-chart-reader"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1058
---

# Eagle-eyed chart reader

*Moontower Munchies #98*

Friends,

Benn [posted](https://x.com/bennpeifert/status/1887748965204160943) a great question:

[![](images/4267fda3c15c33ad.png)](https://substackcdn.com/image/fetch/$s_!estE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F10d78eb5-c319-4a17-99de-e1a8779fb66e_609x607.png)

First, there are many responses in the thread that bring up terrific points regarding how taxes and transaction costs would treat these strategies very differently. Those were the caveats I thought of too.

But there is a glaring issue that’s very hard to spot. It did not pop out to me nor many others.

Try to find it yourself.

---

Alright, I’ll hand it off to [Nick](https://x.com/dollarsanddata/status/1887851573868478603), one of the few who saw it right away:

[![](images/ea24c76784d1173c.png)](https://substackcdn.com/image/fetch/$s_!NEJt!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1f80e2ce-4f11-42a7-8fe0-1166d0995cef_408x1037.png)

What’s tricky about this comes back to what Benn says…it’s not an intentional chart crime. We probably get fooled by this all the time. As Nick and Benn explain in the thread, the trick is to use log scaling on the y-axis because we are dealing with a compounding (ie exponential) process.

Let’s do that.

**Step 1:** Extract the returns at annual intervals using [plotdigitizer](https://plotdigitizer.com/app).

I pasted the chart in the app, labeled the axes, and simply click on a date in early January each year. The app returns the x and y coordinates for export. (It’s tedious because I had to do it for each line separately but I think you can buy the software and it will auto-trace it.)

[![](images/26ad4493a36bfa73.png)](https://substackcdn.com/image/fetch/$s_!bXXD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa9d49b18-bcb8-4216-8dee-96181eacff5a_1292x731.png)

**Step 2:** Chart in Excel

I simply charted the tables starting from the start of 1998 when the lines were about to start diverging (I re-denominated all the data back to the start of 1998). Here you can see both the 1998-2023 chart on the original Y-axis and on a log Y (base 10) axis:

The log scaling reveals that the early lead of the call overwriting-strategy does not widen over time as the original chart suggests. In other words, all the gains were in the beginning.

[![](images/6ff240e4a3c46870.png)](https://substackcdn.com/image/fetch/$s_!Ok6q!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f72d1f7-150d-4870-8fe4-bf6a0990bbfa_960x891.png)

This is not surprising to option traders. Vol selling has been wildly in vogue since the current millennium became a teenager. The asset management world noticed that it performed well and then created a ton of product based on those results.

Using the same data, here’s a rolling 5-year CAGR which shows the story. The yellow section is the outperformance/underperformance of call-selling vs buy-and-hold.

[![](images/50622c022bba9814.png)](https://substackcdn.com/image/fetch/$s_!7Ww3!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F228435bb-1b6f-4565-b722-ddbbeddef676_960x413.png)

The broader lesson: your eyes will be more trustworthy, if you plot compounded returns with log scaling.

#### 💡Learn more

* ***Chart Crimes*** ([2 min read](https://moontowermeta.com/chart-crimes/))
* ***Getting Comfortable With Log Charts*** [(3 min read](https://blog.moontower.ai/getting-comfortable-with-log-charts/))

---

Matt Zeigler promoted this barstool chat between the 3 of us:

*You need to see [@KrisAbdelmessih](https://x.com/KrisAbdelmessih) meet [@morganranstrom](https://x.com/morganranstrom) for the first time, because you have to hear them go deep on why it matters for adults (and especially parents) to show up as "switched on" in the world today. my plea to watch below, but hey, NEW JUST PRESS RECORD OUT NOW*

We chat histories, family, music, and just perspective. Matt is an amazing enabler. He’s is doing the most fun pods in finance. They're more *Smartless* or *Hot Ones* than investing interviews.

From the YT description:

*Join host Matt Zeigler as he brings together two fascinating minds from the world of finance who've carved unique paths beyond the trading desk. Kris Abdelmessih (former SIG trader turned writer and founder of Moontower.ai) and Morgan Ranstrom (wealth advisor and frontman of Stone Arch Rivals) explore what it means to live authentically while building a life of purpose.*

*This wide-ranging conversation starts with their contrasting personalities - Kris, the gregarious New Jersey native turned Californian who thrives on human connection, and Morgan, the contemplative North Dakotan turned Minnesotan who needs space to process and create. Their discussion weaves through formative musical influences (from 80s hair metal to Warren Haynes), the challenges of performing despite their different comfort levels with the spotlight, and how they're intentionally showing their children what it means to be "switched on" and engaged with life.*

*The heart of their conversation centers on authenticity and purpose. Kris shares his philosophy of being the same person in every context, while Morgan explores how different "masks" might actually lead to deeper truth. Both men offer profound insights on parenting, the tension between preserving innocence and preparing children for reality, and the importance of helping kids find paths that truly match who they are.*

*Through stories of trading floors, music stages, client meetings, and family moments, they illustrate how success in finance can coexist with creative pursuits and meaningful relationships. This isn't just another conversation about markets or money - it's an honest exploration of building a life that honors both professional excellence and personal fulfillment. Whether you're in finance, interested in personal growth, or simply curious about how others navigate life's big questions, this episode offers valuable perspectives on living authentically in an increasingly complex world.*

* [[00:00:00](https://www.youtube.com/watch?v=cB8y-8_IZds&t=0s)] Opening and introductions
* [[00:06:54](https://www.youtube.com/watch?v=cB8y-8_IZds&t=414s)] Introvert vs Extrovert: Understanding personality types
* [[00:11:41](https://www.youtube.com/watch?v=cB8y-8_IZds&t=701s)] Growing up in different environments - New Jersey vs North Dakota
* [[00:17:21](https://www.youtube.com/watch?v=cB8y-8_IZds&t=1041s)] Early musical influences and gateway bands
* [[00:25:43](https://www.youtube.com/watch?v=cB8y-8_IZds&t=1543s)] Finding identity through music and performance
* [[00:32:14](https://www.youtube.com/watch?v=cB8y-8_IZds&t=1934s)] The importance of showing up for your kids
* [[00:41:28](https://www.youtube.com/watch?v=cB8y-8_IZds&t=2488s)] Career paths and finding authenticity in work
* [[00:52:24](https://www.youtube.com/watch?v=cB8y-8_IZds&t=3144s)] Different masks vs being the same person everywhere
* [[01:01:04](https://www.youtube.com/watch?v=cB8y-8_IZds&t=3664s)] The challenge of compartmentalization
* [[01:11:13](https://www.youtube.com/watch?v=cB8y-8_IZds&t=4273s)] Living with purpose while building a business
* [[01:19:15](https://www.youtube.com/watch?v=cB8y-8_IZds&t=4755s)] Music as a bridge to connection and expression
* [[01:29:07](https://www.youtube.com/watch?v=cB8y-8_IZds&t=5347s)] Parenting philosophy and preparing kids for the future
* [[01:35:38](https://www.youtube.com/watch?v=cB8y-8_IZds&t=5738s)] The gift of creative expression
* [[01:42:01](https://www.youtube.com/watch?v=cB8y-8_IZds&t=6121s)] Connecting through shared experiences

Stay Groovy

☮️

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

[Get 20% off a group subscription](https://moontower.substack.com/subscribe?group=true&coupon=78864131&utm_content=149362687)
