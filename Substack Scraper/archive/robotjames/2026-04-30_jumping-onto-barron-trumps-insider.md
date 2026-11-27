---
title: "jumping onto barron trump's insider trading crimes"
subtitle: "not sure this is ethical, but it's profitable"
authors: "robot james"
publication: "robotjames"
date: "2026-04-30T12:03:48.912Z"
url: "https://robotjames.substack.com/p/jumping-onto-barron-trumps-insider"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 882
---

# jumping onto barron trump's insider trading crimes

*not sure this is ethical, but it's profitable*

if you were barron trump and you wanted to do an insider trading, you would likely do it in the least regulated market possible.

we all know that crypto markets are a cesspit of crime, so that’s a good place to look for signs.

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

in this article i show you a simple strategy which compares crypto to tradfi markets to hunt for signs of insider trading, and then jumps on the crime bandwagon using the upro leveraged spx etf.

. . .

[![](images/ddb688c34802d4ca.png)](https://substackcdn.com/image/fetch/$s_!aqQF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F78451944-c567-479a-8a4f-23658a147b84_895x451.png)

over the course of the current trump presidency you would have made almost $25k profit betting $10k a trade.

you’d have taken 23 trades and 16 of them would have been winners.

. . .

*for the next 3 days, you can get 20% off an annual subscription to this email newsletter here: <https://robotjames.substack.com/barrontrump>*

. . .

the idea here is that if you were going to do an insider trading, you would likely do it in the least regulated market possible.

we’re going to look at bitcoin.

the idea is simple:

* compare yesterday’s bitcoin move to the us equity market moves over the same period
* if the bitcoin moves is relatively high, this suggests something fishy might be going on *(people bidding up the crime token more than expected!)*
* so buy upro (3x leveraged spx etf) on the close and hold for a day.

. . .

first, we need to work out what is an anomalous positive move in btc vs the stock market.

we’re going to use the nasdaq to do our comparison because btc behaves more like tech/growth than the broader market.

to do the comparison we:

* see how much bitcoin moved
* see how much the nasdaq moved
* adjust for the fact bitcoin usually moves more

. . .

for the adjustment we need to answer:

> ***“if the nasdaq moves x%, how much does bitcoin usually move?”***

how much it moves is called the **beta.**

we get the daily close-to-close returns of the qqq etf, which tracks the nasdaq 100 index.

then we get calculate daily bitcoin returns that align with stock market close (i.e. from 4pm → 4pm)

then we regress the aligned bitcoin returns on the qqq returns.

the slope is the “beta” of bitcoin to qqq.

here i’ve estimated it on a rolling basis using 40 days of returns with the following shortcut:

```
beta = covariance(BTC_returns, QQQ_returns) / variance(QQQ_returns)
```

[![](images/31e5f4b7d03deb93.png)](https://substackcdn.com/image/fetch/$s_!vhIk!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe851e17f-85f8-4eb9-96ca-8eeae1ddeeb7_1006x462.png)

> *currently, if qqq moves a certain amount, then we expect btc to move 1.5x more than that.*

. . .

now that we know how bitcoin usually moves compared to qqq, we can:

* work out what bitcoin *should* have done (based on the qqq move)
* compare it to what it *actually* did
* measure how unusual that difference is.

the expected bitcoin move is the beta multiplied by the qqq return.

```
expected_btc_move = beta * QQQ_return

so if:
beta = 1.5
QQQ_return = +1%

expected_btc_move = 1.5 x 1% = +1.5%
```

we can now compare that to what bitcoin actually did.

we call this the residual.

```
residual = actual_btc_move - expected_btc_move

example:
actual_btc_move = +2.5%
expected_btc_move = +1.5%

residual = +1%
```

* a positive residual means that btc was stronger than expected
* a negative residual means that btc was weaker than expeceted
* zero means that the btc move was exactly what we expected

[![](images/3a460ad2da36a4f8.png)](https://substackcdn.com/image/fetch/$s_!j3YK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5adce9ae-6e14-4062-becd-b311a480d9b5_1062x472.png)

next we ask *“is this difference big or small compared to normal?”*

we do this by take the zscore of the residual over the previous 20 days.

```
residual_zscore = residual / stddev(residual)

(the mean of the residual should be zero)
```

this tells how many standard deviations away from “normal” the btc move is vs qqq:

* +2 very strong (unusual)
* +1 somewhat strong
* 0 normal
* -1 somewhat weak
* -2 very weak (unusual)

[![](images/489e05eb9c1b9e71.png)](https://substackcdn.com/image/fetch/$s_!7_4F!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F688d0187-acd7-489b-ad04-ba6108e6e459_999x450.png)

. . .

we’re interested in the cases where btc is anomalously strong vs what we’d normally expect.

that’s when we think insiders might be bidding up bitcoin to do something sus.

we’ll define that condition as zscore >= 1.5 so we get a few trades

[![](images/e6fbf5c139bc65db.png)](https://substackcdn.com/image/fetch/$s_!yON4!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5023d4e0-5e52-4140-b92c-c9ff947313f6_768x423.png)

. . .

we can simulate what it would be like holding until upro long until the next day’s close when the zscore of the residual is 1.5 or higher.

[![](images/e4d08d92753dcf3d.png)](https://substackcdn.com/image/fetch/$s_!NALJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4c4a04d4-124c-4903-948d-97e8a4075cb4_895x451.png)

a simple idea and a simple trade.

**go long global risk when the crime token goes up more than it usually would the previous day.**

it’s worth pointing out that there’s nothing precise about this. of course, btc can have anomalous returns vs qqq for all kinds of legitimate reasons that have nothing to do with insider trading.

it’s just likely it will if there is large scale political insider trading in btc going on too.

in trading we can never be precise. we’re just chucking shit in roughly the right direction and hoping more of it sticks than doesn’t.

. . .

the process:

* calculate btc and qqq daily returns, aligning the btc returns with equity close *(4pm equity close the previous day → 4pm equity close today)*
* estimate the beta of btc to qqq using recent aligned returns *(i used 40 days)*

  + `beta = covariance(BTC_returns, QQQ_returns) / variance(QQQ_returns)`
* calculate the residual

  + `residual = btc_return - (beta x qqq_return)`
* standardize with zscore over a lookback *(i used 20 days)*

  + `z = residual / sddev(residual)`
* if `z >= +1.5,` go long $10k upro on the equity market close
* close the next day if z < +1.5, otherwise keep it on.

. . .

love you.

beep . . . boop
