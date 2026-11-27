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

[![](images/309ace4352017ba9.png)](https://substackcdn.com/image/fetch/$s_!7W2N!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F161e62ee-36b8-409a-b9bd-7e0df6105b57_1664x824.png)

* May, June, August, and November are now the clear relative-vol peaks. Feb earnings are not important as the May and Aug earnings are capturing the bulk of the year’s revenue recognition.
* September, which looked like a peak in the rolling version, drops to a trough. It was borrowing August’s earnings move through the sliding window. Once you measure September’s own returns, it’s quiet.
* The late-year volatility surge now concentrates in November, an earnings month, where the rolling method showed strong effects in December.

[![](images/12e43b7dedea3862.png)](https://substackcdn.com/image/fetch/$s_!DBtk!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F74bd1a1b-8cf8-489b-a934-938cb8d231b7_2624x824.png)

* August is now the single largest effect size, the only month exceeding the “medium” threshold. June is close.
* September flips to a quiet month once you stop smearing.
* The scatter plot confirms it’s not one wild year: August dots are consistently elevated across the sample. All 3 of these charts are controlling for IWM.

A few more charts just to round it out:

[![](images/b3df8b03fe2678dd.png)](https://substackcdn.com/image/fetch/$s_!0q-4!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F807029cf-2179-4c3e-ab35-3fbaa579fb0b_2144x824.png)

[![](images/a41e48235edc1095.png)](https://substackcdn.com/image/fetch/$s_!j9ZJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fde2e574f-f967-4d72-86c8-4a375e88fad9_1718x704.png)

[![](images/3bd40ac3efbc0941.png)](https://substackcdn.com/image/fetch/$s_!dnWh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F35ab48ea-7db1-4b3b-b26d-31c4c774aded_1721x704.png)

The updated notebook is here: 👉 [HRB Seasonality Study](https://github.com/Kris-SF/public_projects/blob/main/hrb_seasonality_study.ipynb)

Thanks again to Vivek for the feedback. Vivek was one of the senior quants at SIG when I was there. He’s also a chess genius if you’re into that.

Stay groovy

☮️
