---
title: "a cleaner way to compute seasonal vol"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-03-20T12:24:48.422Z"
url: "https://moontower.substack.com/p/a-cleaner-way-to-compute-seasonal"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 344
---

# a cleaner way to compute seasonal vol

Friends,

[Vivek](https://x.com/VivekVRao1) emailed me a simple question after reading yesterday’s *[does revenue seasonality translate to vol seasonality?](https://moontower.substack.com/p/does-revenue-seasonality-translate)* post:

`Why not just compute volatility from the daily returns within each calendar month instead of using a trailing 20-day window?`

Um, well, eh. I don’t know. I guess just had a blind spot. I think of rolling realized vol instinctively. But for a seasonality study, it has a problem I already flagged in the post: a big earnings move in August gets recounted ~20 times as the window slides over it, smearing that vol into September.

It’s just unnecessary. So I added a section to the notebook that computes calendar-month realized vol directly: take each month’s daily log returns, compute √(mean(r²)) × √252, and you get one clean RV number per month per year without overlap.

### Did the calendar month realized vol (CMRV) method change the story?

The earnings effects and their seasonal patterns does look sharper.

[![](images/309ace4352017ba9.png)](images/45f6cf124e158adb.png)

* May, June, August, and November are now the clear relative-vol peaks. Feb earnings are not important as the May and Aug earnings are capturing the bulk of the year’s revenue recognition.
* September, which looked like a peak in the rolling version, drops to a trough. It was borrowing August’s earnings move through the sliding window. Once you measure September’s own returns, it’s quiet.
* The late-year volatility surge now concentrates in November, an earnings month, where the rolling method showed strong effects in December.

[![](images/12e43b7dedea3862.png)](images/91dcb6180638b21e.png)

* August is now the single largest effect size, the only month exceeding the “medium” threshold. June is close.
* September flips to a quiet month once you stop smearing.
* The scatter plot confirms it’s not one wild year: August dots are consistently elevated across the sample. All 3 of these charts are controlling for IWM.

A few more charts just to round it out:

[![](images/b3df8b03fe2678dd.png)](images/797a612c58419891.png)

[![](images/a41e48235edc1095.png)](images/4f6d5b420e04ed95.png)

[![](images/3bd40ac3efbc0941.png)](images/fea72d136cfef63e.png)

The updated notebook is here: 👉 [HRB Seasonality Study](https://github.com/Kris-SF/public_projects/blob/main/hrb_seasonality_study.ipynb)

Thanks again to Vivek for the feedback. Vivek was one of the senior quants at SIG when I was there. He’s also a chess genius if you’re into that.

Stay groovy

☮️
