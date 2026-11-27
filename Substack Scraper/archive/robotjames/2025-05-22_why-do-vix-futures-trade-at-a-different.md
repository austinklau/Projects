---
title: "why do vix futures trade at a different price to the vix index?"
authors: "robot james"
publication: "robotjames"
date: "2025-05-22T08:56:11.605Z"
url: "https://robotjames.substack.com/p/why-do-vix-futures-trade-at-a-different"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 1204
---

# why do vix futures trade at a different price to the vix index?

> ***why do vix futures trade at different prices to vix?***

derivatives can be complicated, but the answer to this question is not.

if you understand how the market prices risk then you'll know a lot without needing to know a lot.

let's walk through it...

pull up a chart of the vix index.

[![](images/2d0d22972a708e2d.jpeg)](https://substackcdn.com/image/fetch/$s_!_NiK!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd6d7e514-28b0-4430-b536-0bbb7212205a_680x306.jpeg)

if you're an experienced trader, you'll recognize immediately that this is not a thing you can trade.

> *why?*

cos it wouldn't look like that if people could trade it.

cos, just by eyeballing the time series chart, you can tell vix is very predictable:

* it stays about the same in the short term
* but if it's low it's more likely to go up
* and if it's high it's more likely to go down
* it has a floor under which it's unlikely to go lower.

[![](images/87901d8e62e95062.jpeg)](https://substackcdn.com/image/fetch/$s_!RcvP!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6fdbf392-c7a6-4218-bdd1-a26c602f3116_680x348.jpeg)

so trading it would be really easy.

* you'd buy it when it was very low
* you'd sell when it was higher

trading real instruments ain't that easy.

if everyone who can look at a chart thinks it's gonna go up, there will nobody to sell it cheap.

[![](images/be543055a2f9315f.jpeg)](https://substackcdn.com/image/fetch/$s_!-V0E!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdee1bf0e-fc63-4e51-9f06-0fc5503d9468_680x352.jpeg)

so we come toimportant point 1: ***vix is a calculation. it's not a real thing you can trade***

that's why the chart looks like that.

[![](images/22478182fbe90709.jpeg)](https://substackcdn.com/image/fetch/$s_!7P6L!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F78592d5b-e72c-43c2-8aba-013bb733cce3_680x348.jpeg)

we'll discuss what vix actually is in a sec.

but let's keep pretending we can trade it cos i have another important point to make.

look at the vix chart again and pretend you can trade it.

> *which trade would be easier?*
>
> * *long when it's low?*
> * *short when it's high?*

the long is easier, right?

vix essentially never goes below 9 - but it can spike to very large values.

[![](images/9847f07f85d51c24.jpeg)](https://substackcdn.com/image/fetch/$s_!tQHR!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4a5fa62c-4209-4253-92ef-856b8e0db434_680x348.jpeg)

so you, as imaginary trader of untradeable indices, would rather long vix when it's low than short vix when it's high.

and you'd be happier sizing the long bigger.

cos you're relatively confident that vix isn't going to go much lower than 9.

[![](images/204dcd9d6238ee1a.jpeg)](https://substackcdn.com/image/fetch/$s_!0NSN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0c77fb0b-744e-445c-bb8f-5c178bb0a5d4_680x348.jpeg)

but who knows how high vix could go on a spike?

if you were shorting vix that could cause you a lot of pain for you and your broker.

important point 2: **if you could trade vix you'd rather buy it than sell it.**

*(what might this imply about the price of tradable vix bets?)*

[![](images/ff19b73ce1623c7d.jpeg)](https://substackcdn.com/image/fetch/$s_!kFUU!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f513f31-701c-444c-bfc0-35339c412e83_680x348.jpeg)

> *probably time to explain what vix actually is, eh?*

we're gonna hand-wave this a bit, cos it's not actually that crucial to the main question here.

and we don't wanna get lost in the weeds.

but we're traders, not neanderthals. so - here comes the science bit...

[![](images/f4a43ff6807fe764.png)](https://substackcdn.com/image/fetch/$s_!jMpp!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F936f4a55-931d-4eee-80b0-91d37b26829f_680x383.png)

vix is an index calculation from the cboe designed to estimate the option market's expectation of the "volatility" of spx over the next 30 days

![](images/46c16e386b34c127.png)

*how do they calculate it?*

they get all spx option contracts, expiring in 30 days.

(assume they exist.)

then they ask *"what would the variance of spx returns need to be over the next 30 days to justify these prices (if we expect that spx only goes up, on average, by the risk-free rate?)"*

[![](images/fe28707a3378c445.jpeg)](https://substackcdn.com/image/fetch/$s_!TPwc!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F689bf145-414a-4bed-bfb2-58061707c9bd_680x338.jpeg)

then they take the square root of that to get a number that looks like volatility.

> *nerd aside: technically vix estimates return variance expectations, scaled to look like volatility. this is one reason it is biased higher than spx vol, as we'll touch on later.*

now, a lot was glossed over there.

but we don't need to have much more than a good insight into risk preferences to understand why tradeable vix derivatives trade at different prices to the vix index.

**so let's introduce ourselves to vix futures.**

a vix futures contract is basically a bet on the future value of the vix index.

consider the vix futures contract that expires on 19th october 2021.

at expiry, that contract will be worth $1,000 x the vix index.

*(the $1,000 is called the contract size - it's arbitrary.)*

[![](images/2f3faac086a30d27.jpeg)](https://substackcdn.com/image/fetch/$s_!yb10!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F22d00b2b-3964-4571-82d7-438313c23b57_680x298.jpeg)

the vix future contract is quoted in vix terms.

so, if you long the october vix future at 20, the nominal value of your position is 20 x $1k = $20k

on 19th october expiry, if the vix index is at 21 - then the nominal value of your position is $21k

you made $1k

[![](images/a795f4b0ec46824b.jpeg)](https://substackcdn.com/image/fetch/$s_!XY9Y!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9adeec7e-9142-4647-a826-4d8f83bd47b8_680x304.jpeg)

**stay with me...**

[![](images/790ec15dba1dc33c.png)](https://substackcdn.com/image/fetch/$s_!i_um!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F91ea19cf-39d4-484e-beb2-d80b8bc29da9_680x406.png)

i know that was boring, but i thought that detail was important to cover.

from now on we're just going to talk about prices in vix terms.

the important thing is this...

we know the price of the vix future will converge with the value of the vix index at expiry.

and we know we can't trade vix, so there's no arb trade between index and futures.

**so there's no invisible force tethering the vix futures to the** ***current*** **vix index value.**

[![](images/b83243de77991f29.jpeg)](https://substackcdn.com/image/fetch/$s_!-CnZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6653d5c2-c044-4ec3-8ce3-3e79819d99ac_680x303.jpeg)

**so vix futures are really just bets on the** ***future*** **value of vix.**

*and what do we recall about vix from earlier?*

1. it's predictable
2. if we *could* trade it, we'd rather be long than short.

so we would expect these 2 things to be represented in the vix futures price.

.﻿..

let's go back in time to illustrate this.

it's 3rd jan 2018. vix closes at 9.2 - the lowest close ever.

the jan vix futures expire in 15 days, what price do they trade at?

[![](images/778cc3f3e210ea53.jpeg)](https://substackcdn.com/image/fetch/$s_!MHxN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F56e401ca-f2d4-4a8a-a9f3-40a9facdbb4b_680x350.jpeg)

consider that, for them to trade, a buyer and seller must both be happy to trade at that price.

*would you be happy to buy jan vix futures at 9.2?*

hell yeah you would!

vix is more likely to go higher, not lower.

and it's unlikely to go much lower, but it could go a lot higher!

long at 9.2 would be a nice positive expectation bet with limited downside and huge potential upside.

[![](images/e288341cfe1f9cd3.jpeg)](https://substackcdn.com/image/fetch/$s_!n_98!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F878eee96-e86b-415d-80a1-9e089c56f9c1_680x350.jpeg)

*would you be happy to sell jan vix futures at 9.2?*

hell no you would not!

vix is more likely to go higher, not lower.

and it's unlikely to go much lower, but it could go a lot higher!

shorting at 9.2 would be a negative expectation bet with huge potential downside and very limited upside.

[![](images/d2f0c8d5ffde28eb.jpeg)](https://substackcdn.com/image/fetch/$s_!zfCz!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc9e51da9-4b0e-403a-a566-0dc138cb3260_680x350.jpeg)

for vix futures to trade, we need a price that both buyers and sellers are happy with.

* buying at 9.2 is very attractive
* selling at 9.2 is very unattractive

so:

* unhappy sellers demand a premium - they want a higher price.
* and happy buyers are willing to pay it.

**so we'd expect the jan vix futures to be trading higher than 9.2**

l﻿et's check if this actually happened...

go to

http://vixcentral.com

and click "historical prices" and go back to 3rd jan '18.

the jan futures contract, expiring in 15 days, is priced at 10.7 - which is 1.5 points higher than the vix index.

[![](images/e1bd263193b515e9.png)](https://substackcdn.com/image/fetch/$s_!r7C9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fac68f2bc-9c77-441f-97e7-ad836f1b6b79_680x375.png)

sellers were only prepared to sell at a premium cos the bet was so unattractive.

buyers were prepared to meet them there cos the bet was so attractive.

everyone knows vix is more likely to go up from a super low print.

and everyone prefers high upside/low downside bets.

.﻿..

**the difference between the futures price and the index is called the "basis".**

it consists mostly of two components:

1. rational market expectation of predictable future changes in vix
2. a premium sellers demand for taking on exposures with low upside & high downside.

.﻿..

i﻿n the next article, i discuss how you can apply these concepts to a systematic carry trade.

.﻿..

b﻿eep...boop.
