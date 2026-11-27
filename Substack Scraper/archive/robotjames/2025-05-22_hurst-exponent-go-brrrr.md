---
title: "\"hurst exponent go brrrr\""
subtitle: "are your assumptions about persistence reasonable?"
authors: "robot james"
publication: "robotjames"
date: "2025-05-22T08:46:42.256Z"
url: "https://robotjames.substack.com/p/hurst-exponent-go-brrrr"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 775
---

# "hurst exponent go brrrr"

*are your assumptions about persistence reasonable?*

[Subscribe now](https://robotjames.substack.com/subscribe?)

traders often implicitly assume recent conditions will persist - without checking whether that's likely to be true.

you really need to understand the assumptions you are making, and whether they are reasonable.

here are some examples and a simple analytical approach...

...

> *"i want to find an asset with characteristics X*
>
> *"so I'm going to look for stuff which showed these characteristics in the recent past - and I'll hope it carries on having them for a while."*

sometimes this is reasonable. sometimes it is wishful thinking.

how do we tell?

.﻿..

***here's an example of something we know is persistent - volatility.***

> *"i want to find a low volatility stock - so I'm going to look for stocks which have been low vol this year"*

is this reasonable, or wishful thinking? Let's see...

we look at Russell 1000 constituents since 1999.

we estimate vol as the sd of close-to-close log returns \* sqrt(252) for each stock, each year.

[![](images/cd6b149e7b1785cb.png)](https://substackcdn.com/image/fetch/$s_!ebXq!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb2e5e24c-7df3-40cf-9789-eca8f69c9264_538x302.png)

we create a scatterplot. a point for each stock for each year.

vol on the y-axis and its vol the previous year on x-axis.

[![](images/27b94e4516e015c9.png)](https://substackcdn.com/image/fetch/$s_!FA4_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F83d8adff-18ad-4f83-87f6-c0c3470ee595_442x439.png)

there's a clear relationship. The assumption WAS reasonable

stocks with higher vol last year are more likely to have higher vol this year.

stocks with lower vol last year are more likely to have lower vol this year.

i put a green arrow on the chart, just in case you're confused.

[![](images/e78e1fba05282eb3.png)](https://substackcdn.com/image/fetch/$s_!vhkH!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F07f2e5ce-a312-420d-955e-49f29a0d3286_442x439.png)

.﻿..

**here's an example of something less likely to be persistent - returns.**

> *"i want to find a stock that goes up next year - so i'm going to look for stocks which went up this year?"*

is that reasonable, or wishful thinking?

are returns persistent over that horizon?

[![](images/746648fc9f1d8798.png)](https://substackcdn.com/image/fetch/$s_!pLfG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F52a40314-4934-4b47-91dd-d33c2ceba4ed_792x446.png)

same procedure... we calculate annual returns for each stock. then we scatterplot.

each point is an annual observation for one stock.

annual returns on the y-axis. annual returns the previous year on the x-axis.

[![](images/245b5b919ee5b90d.png)](https://substackcdn.com/image/fetch/$s_!nPVe!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F16eaaef3-dd85-4b78-bf46-f943e56d0714_439x425.png)

it's not such a reasonable assumption to be making.

most assets lack clear and obvious persistence of returns. (also referred to as "trend").

To make trend-following work will require some skill. you can't generally assume the stuff that went up will carry on going up.

[![](images/931095d315b5c17a.png)](https://substackcdn.com/image/fetch/$s_!6ach!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff602724e-3068-411f-b355-b066a2c8c62f_439x425.png)

.﻿..

***here's another example of a very ambitious thing people sometimes try - persistence of certain time-series behaviour***

"i want to trade mean-reversion on some stocks (explicitly in the underlying or implicitly via options)

"hurst exponent quantifies mean-reversion/memory (kinda)

"so I'm going to look for stocks with low Hurst exponent"

reasonable assumption or wishful thinking?

[![](images/daf268cca71a6168.png)](https://substackcdn.com/image/fetch/$s_!zZwf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd465e9c8-8bfc-4c60-bc5e-1e2b91421854_344x317.png)

same procedure...

first "hurst Exponent Go brrrr" over daily log returns for each stock each year.

*(btw - there's probably some sample size bias in that simple function - but all my samples are the same size everywhere, so it'll be similar everywhere)*

[![](images/b05ecfc1e96a33b3.png)](https://substackcdn.com/image/fetch/$s_!lcgE!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0d88b768-dad7-4e23-840d-7dddc070f457_470x413.png)

now scatterplot.

each point an observation for a stock for a year. (no overlaps)

hurst exponent on the y-axis. Hurst exponent last year on the x-axis.

[![](images/16257fec480960ed.png)](https://substackcdn.com/image/fetch/$s_!eWUZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F23c42f1c-c12a-4291-8533-3ae605b4c384_441x430.png)

there's no real evidence of any kind of persistence here.

a stock with a low hurst exponent last year isn't more likely to have a low hurst exponent next year.

the assumption of persistence - at least generally and at this timescale - would be unreasonable.

screening for mean-reversion candidates on the basis of past estimations of hurst exponent alone probably isn't a good idea.

you knew that already, of course...

market prices are highly efficient and returns are dominated by noise.

would you expect moves to revert all the time? probably not right? at least when you've filtered for bid/ask bounce. you need to think about the causal mechanism. when would flows distort price significantly such that it tends to subsequently revert? these are the questions you want to obsess about, not time series stats stuff.

.﻿..

***does this mean that "data-mining/screening for past time series characteristics" is worthless?***

no - i do some of it (not often tho)

but it does mean you need to *carefully identify the assumptions you are making* and do your best to ensure they are reasonable.

remember our most useful tools as a trader are:

* economic intuition
* simple data analysis

never forget the first...

an understanding of the structural constraints / pressures that would *cause* the price behavior you are interested in is more valuable than trying to observe it directly in the past time-series.

of course, being able to do both is ideal... but we can't always get what we want.

the most important lesson:

> ***Identify all the assumptions you're making and test whether they are reasonable.***

don't bullshit yourself.

beep...boop

---

Thanks for reading RJ's things that make money! Subscribe for free to receive new posts and support my work.
