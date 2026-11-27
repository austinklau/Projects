---
title: "a complete guide to betting for profit 2b - dissecting a handicapping model"
subtitle: "what can we learn about our model from market odds?"
authors: "robot james"
publication: "robotjames"
date: "2026-04-04T23:51:18.351Z"
url: "https://robotjames.substack.com/p/a-complete-guide-to-betting-for-profit"
audience: "only_paid"
access: "full"
type: "newsletter"
wordcount: 3101
---

# a complete guide to betting for profit 2b - dissecting a handicapping model

*what can we learn about our model from market odds?*

hi again!

this is the second part of “part 2” of **a complete guide to sports betting for profit.**

here’s the gameplan for the series:

* **part 1** - [intro: chance, probability and edge](https://robotjames.substack.com/p/a-complete-guide-to-sports-betting)
* **part 2 -** handicapping and betting angles

  + 2a - [handicapping](https://robotjames.substack.com/p/sports-betting-for-profit-2a-handicapping)
  + 2b - **dissecting a handicapping model** ← you are here
* **part 3** - trading less efficient markets by pricing them against more efficient markets
* **part 4** - the dynamics of in-play soccer markets
* **part 5** - a statistical model for trading in-play soccer markets
* **part 6** - betting angles on in-play markets

. . .

one way to get edge in betting markets is to try to **predict the probability of game outcomes better than the market** *(sometimes called “handicapping.”)*

**it’s an incredibly hard way to get edge.**

and i don’t recommend you doing it - there are far easier ways to make money betting sports!

but it’s a really good way to introduce the analytical process for any sports betting data analysis you want to do.

i think so anyway. so we’re starting there...

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

## what we’ve done so far

in the previous article, we built a model that estimates expected goals from historic scoring rates and league averages, and turns those into probabilities of a:

* home win
* draw
* away win.

if we can find value in our probabilities vs the market odds, then we can find profitable bets.

in theory.

here’s the first article:

. . .

it got really long.

so we skipped some important steps, and jumped straight to simulating whether betting on our model would have made money.

*(spoiler: it would not!)*

so now we’re gonna do the work properly.

**we’re going to use the betting market odds to try to work out when our model is wrong.**

we’ll ask the questions:

* are our probabilities **better** than the market’s probabilities? (lmao)
* in what ways do our probabilities **differ** from the market?
* what does this tell us we need to **improve** in our model?

. . .

## are our probabilities better than the market’s?

to test this we’re going to compare:

* what our model thought
* what the betting market thought
* what actually happened

then we score both the model and the market based on **how much probability they gave to the outcome that occurred.**

. . .

we’re going to measure this in two ways.

the first you’ve seen before: **log-likelihood.**

this measures *“did we assign high probability to what actually happened?”*

*the second is the **brier score.***

*this measures: “how close were our probabilities to reality overall?”*

both are useful, for different reasons.

***. . .***

you can find all the code for the first part of this article here: <https://colab.research.google.com/drive/1B0sDPPUUMEtz7LbZRdsh4u5hYUm7iHlQ?usp=sharing>

. . .

### **log-likelihood**

let’s start with log-likelihood.

we want to answer the following question: *“when the real result happens, how much probability did our model give it?”*

we do this for both:

* our model
* the market

then we compare them.

. . .

first, **we make sure we are comparing like with like.**

for each game, we need all of the following on the same row:

* the home team
* the away team
* the final score
* our model probability of:

  + home win
  + draw
  + away win
* the market odds for:

  + home win
  + draw
  + away win

**one row = one game, with both sets of probabilities and the actual result.**

**. . .**

second, we **convert the market odds into probabilities.**

the bookmaker gives us odds, not probabilities.

we can convert these to raw implied probabilities by taking one divided by the decimal odds. let’s use my favorite game example. . .

![](images/bc8df3744fc50cf6.png)

you’ll notice that those probabilities don’t sum to 100%.

in a fair market, these ***should*** sum to 100% because these are the only three outcomes that could possibly occur.

they don’t add to 100% because bookmakers build in margin so that they can make money.

the extra 1.4% here is the bookmaker’s margin. this is called the **overround**. and it’s not fixed.

the simplest way to remove this is to normalize the raw implied probabilities by dividing each one by their total.

in this example, we’d divide each by 101.4%.

![](images/3f93a5f4c9ac4f98.png)

to summarize the process:

* bookmaker odds can be turned into probabilities by taking one divided by the odds
* but those probabilities will add up to more than 100%, because the bookmaker includes a margin
* to remove that margin, divide each implied probability by the total of all three
* that rescales them so they add to 100% and gives you fair implied outcome probabilities.

in pseudocode python slop:

```
# raw implied probabilities
q_home = 1.0 / odds_home
q_draw = 1.0 / odds_draw
q_away = 1.0 / odds_away

total = q_home + q_draw + q_away

# overround-removed probabilities
p_home = q_home / total
p_draw = q_draw / total
p_away = q_away / total
```

> *i’m going to use this method for the examples in this article because it’s simple.*
>
> *but it’s not the best way to do it, especially in this case, because bookmakers don’t distribute margin evenly.*
>
> *you’ll find that, on average, you’ll lose a lot more money blindly betting longshots than you would blindly betting favorites.*
>
> *that’s because bookmakers concentrate their margin there (cos it hurts them more.)*
>
> *so in adjusting in a naive way like this we have:*
>
> * *overestimated the probability of the underdog winning*
> * *slightly overestimated the probability of a draw*
> * *underestimated the probability of the favorite winning.*
>
> *google “shin method” for a more enlightened approach to this adjustment, especially in heavily skewed markets like our example.*

. . .

**once we’ve converted bookmaker odds and removed the margin, we have the market’s probability estimate for each game.**

. . .

the next step is to turn the actual result into a simple indicator.

for each game, only one of three things can happen:

* home win
* draw
* away win

so we create three columns:

* `actual_home_win`
* `actual_draw`
* `actual_away_win`

for each game, one of these will be 1 and the other two will be 0.

for example:

* if the home team wins:

  + `actual_home_win = 1`
  + `actual_draw = 0`
  + `actual_away_win = 0`

this lets us cleanly pick out the probability of the outcome that actually happened.

. . .

next, we want **pick the outcome that actually happened.**

suppose our model says:

* home win = 50%
* draw = 25%
* away win = 25%

and the match ends in a draw.

then, for this match, the only probability that matters for log-likelihood is:

> draw = 25%

because that is the probability our model gave to what actually happened.

we do the same for the market.

. . .

next, we take the **natural log of that probability.**

we don’t use the raw probability. we take its natural log.

if the model gave probability p to the outcome that actually happened, the score for that match is `log(p)`

> *why do we do this?*

because log-likelihood punishes models a lot when they say the outcome that happened was very unlikely.

that is what we want.

for example:

* if a model gives the true outcome 50%, that is pretty good
* if it gives it 2%, that is very bad

the log captures that properly.

. . .

now we **repeat this for every game**

we do this for every game:

* look at what happened
* take the model probability of that outcome
* take the log
* store the result

then do exactly the same for the market.

so at the end, every match has:

* one model log-likelihood score
* one market log-likelihood score

. . .

and finally, **we take the average of the scores across all games.**

this gives us:

* average model log-likelihood
* average market log-likelihood

**higher is better.**

or, since these are negative numbers: ***less negative is better!***

that means the model or market is assigning more probability to the outcomes that actually occur.

. . .

in a simple formula:

`ll = I(home).log(p(home)) + I(draw).log(p(draw)) + I(away).log(p(away))`

where:

* `I(home)​` is 1 if the home team won, otherwise 0
* `I(draw)​` is 1 if it was a draw, otherwise 0
* `I(away)​` is 1 if the away team won, otherwise 0

because only one of those indicators is 1, this just picks out the log of the probability of the outcome that actually happened.

. . .

log-likelihood is really just asking:

> *when the real result happened, did we say that result was likely or unlikely?*

if we often assign high probability to the results that really happen, our log-likelihood will be better.

if we often say the real result was unlikely, our log-likelihood will be worse.

this is a better test than simply asking “did we pick the winner?” cos it rewards:

* getting the right answer
* being confident when justified
* being honest about uncertainty

for example, saying:

* home win 40%
* draw 30%
* away win 30%

is better than just saying:

* “home win”

cos betting models are about probabilities, not just guesses.

. . .

our second metric is the **brier score**

this answers a related, but slightly different question to log-likelihood: **“*****how close were our probabilities to what actually happened?”***

to calculate this, we prepare our data in exactly the same way.

then, for every ***possible*** ***outcome***, we compare:

* what we predicted
* what actually happened

model says:

* home win = 0.50
* draw = 0.25
* away win = 0.25

actual result = draw → (0, 1, 0)

and we calculate the error for each outcome as: `(predicted_probability - actual outcome)`²

in this example:

* home: (0.50 − 0)² = 0.25
* draw: (0.25 − 1)² = 0.5625
* away: (0.25 − 0)² = 0.0625

. . .

finally, we add them all together

`0.25 + 0.5625 + 0.0625 = 0.875`

this gives us the brier score for that game.

...

we do this over all games in the season and take the average. this gives us the:

* average model brier score
* average market brier score

**lower is better.**

because the brier score measures ***“how far away are our probabilities from reality?”***

* if we say something is very likely and it happens, this is good (low error)
* if we say something is very likely and it doesn’t happen, this is bad (high error)
* if we are unsure (e.g. 33%, 33%, 33%), this is ok (medium error)

the brier score rewards two things:

* being **correct**

  + if we give high probability to what happens, we get a low error
* being **well calibrated**

  + if we say something is 20%, it should happen about 20% of the time.

. . .

> ***how does that differ from log-likelihood though?***

log-likelihood heavily punishes saying something is “almost impossible” when it happens.

brier score measures overall accuracy more smoothly.

both are useful.

. . .

here’s the result we get from our model and the market for the 24/25 english premier league season:

`model vs market  
----------------  
matches used : 380  
average model log-likelihood : -1.0081  
average market log-likelihood : -0.9706  
model implied percentage : 36.49 %  
market implied percentage : 37.89 %  
difference (model - market) : -0.0375`

`average model brier score : 0.6043  
average market brier score : 0.5789  
difference (model - market) : 0.0254`

`. . .`

after converting the average log-likelihood back into ordinary probability terms:

* our model assigned 36.5% probability to the outcome that actually happened, on average,
* the market assigned about 37.9%.

. . .

the market also has a lower brier score than our model.

so the market’s probabilities are closer to reality than our model’s.

the market is better calibrated.

. . .

**it’s clear the market is better than us! (surprise, surprise.)**

the gap might look small, because it’s a **significant difference.**

in sports betting probability models, small differences matter enormously. edge is tiny.

**we don’t have an edge on the market with this simple model, even before the bookmaker margin is applied.**

> *why?*

well, cos our model is a bit shit!

our model is crazy simple. it only uses:

* past goals
* a basic poisson assumption.

the market, on the other hand, includes:

* team news
* injuries
* lineups
* public information
* better models

so it’s not surprising that the market is more accurate.

our model has real predictive power - but it’s not as good as the betting market.

. . .

> ***well, can we make it better then?***

yeah we can.

we already gleaned some insight into where it goes wrong.

**but we can get more insight by looking at how our predictions differ from those of the market.**

so far we’ve answered *“is the market better?”*

now we want to answer: “where is the market better?”

that’s where insight for how to improve the model *(and potentially future edge)* comes from.

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

. . .

## in what ways do our probabilities **differ** from the market?

we want to look at:

> ***when our model disagrees with the market, what actually happens?***

this will tell us:

* where our model is wrong
* where the market is right
* what we need to fix

. . .

in the next section, we compare our predictions to those of the market (and reality!)

this lets us see when and how we are wrong.

and tells us what we need to improve.

[![](images/7fd60eca753a44b3.png)](https://substackcdn.com/image/fetch/$s_!0DAJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7b092c5e-b651-44a1-b47a-adae8cde4f9c_800x521.png)

we’ll investigate this from lots of different directions, and produce a gameplan for improving the model, **prioritizing the easiest things that will make a big difference.**

you can get 20% off an annual subscription to this newsletter with this link: <https://robotjames.substack.com/cfa69622>

. . .

all the code from this section can be found here: <https://colab.research.google.com/drive/13cZB5yFXUxBokCH-ZuJhGUwLHQM7r5KH?usp=sharing>

we define “edge”: `edge = p(model) - p(market)`

example (home win):

* model = 0.55
* market = 0.50
* edge = +0.05

this means:

> our model thinks home win is more likely than the market does

. . .

#### model, market fit by edge

we sort games into ten buckets by how big the disagreement of our model and the market is.

each bucket contains games we think have similar edge.

for each bucket we calculate:

* average model probability
* average market probability
* actual outcome frequency

so each point answers:

> *“in matches like this, what did the model think, what did the market think, and what actually happened?”*

[![](images/7fd60eca753a44b3.png)](https://substackcdn.com/image/fetch/$s_!0DAJ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7b092c5e-b651-44a1-b47a-adae8cde4f9c_800x521.png)

the market (green line) matches reality (blue line) much better than our model (orange line.)

when our model disagrees with the market, the market is usually right.

our model:

* works quite well when we match the market *(unsurprisingly!)*
* severely underestimates strong home teams *(left hand side)*
* severely overestimates weak home teams *(right hand side)*

everything is getting pulled into the middle.

we clearly need to increase the dispersion (spread) of our predictions, either by:

* reducing shrinkage *(lowering the PRIOR\_MATCHES parameter in our model)*
* modeling home and away team strengths separately
* adding non-linear scaling, if we have to, to stretch extremes.

*be patient, we’ll get to this...*

. . .

#### model, market fit by predicted strength

next we do the same thing but, instead of grouping by edge, we group by the goal differential we are predicting.

[![](images/8b4d56ca7fec0804.png)](https://substackcdn.com/image/fetch/$s_!zFUN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F13bce155-f445-4ee5-9b56-26ac24970409_1017x596.png)

again we see the market closer to reality, especially on the left hand side.

. . .

**total goals by model, market total expected goals**

next we’re interested in whether we are over or underestimating the total number of goals in a game.

this can help us uncover structural biases in our model.

we compare:

* what our model thinks total goals will be
* what the market implies total goals will be
* what actually happens

for all games in the season.

> *(backing out market expected total goals from odds isn’t straightforward. i’ll explain this in a future article when we talk about in-play soccer matches. for now, just trust me.)*

then we plot:

* the model’s (or market’s) expected total goals on the x-axis
* the actual or implied goals on the y-axis.

[![](images/3d2ab2521ed24d80.png)](https://substackcdn.com/image/fetch/$s_!r9wO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f7bf0b4-f121-4fbf-b2d1-3337d7491d50_994x598.png)

again, the market fits reality much better than our model.

we overestimate goals, especially when we expect lots of goals.

and we underestimate goals a little, when we expect few *(though we fit the market better on that side.)*

in reality, total goals are more stable than both the model and the market assume.

. . .

#### model, market probability of draw

next we compare:

* what our model thinks the probability of a draw is
* what the market thinks
* what actually happens

and plot:

* model draw probability on the x-axis
* the observed rate of draws, or model or market probability on the y-axis

[![](images/d585979e30379465.png)](https://substackcdn.com/image/fetch/$s_!YPgr!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0dd9bfdc-b7bd-4f44-8569-0ee49cfcd601_1020x581.png)

generally we see that draws are noisy.

the actual draws (green line):

* jump around a lot
* don’t follow a smooth pattern.

**draws are inherently unpredictable.**

this is normal - draws are the hardest outcome to model.

. . .

both the model and the market are quite similar.

the orange (model) and green (market) lines:

* are very close to each other
* move up gradually as expected.

**the model is not wildly different from the market here.**

draw probabilities are noisy and had to predict, but the market handles them slightly better than our model.

. . .

## so what have we learned?

we built a simple model based on expected goals and compared it to the market.

the key result is that **the model has real signal, but the market is better.**

this isn’t good enough.

not only do we have to beat the market. we have to beat it by more than the margin bookmakers add *(or the spread or fees if on an exchange.)*

the main gaps in our model:

* we overestimate total goals, especially in high-scoring games
* we underestimate strong teams and overestimate weak teams
* we don’t handle extremes well - the model is too conservative
* we don’t model draws well *(a known limitation of poisson models)*
* we are missing real-world information:

  + the model only uses:

    - past goals
  + the market incorporates:

    - injuries
    - lineups
    - form
    - intensity of goal scoring chances
    - team news.

. . .

## so what should we improve?

first, we should **fix total goal levels** to bring expected goals closer to reality.

this is the highest impact fix.

we can do this by:

* rescaling our expected goals estimate
* calibrating against actual total goals
* anchoring to league averages

. . .

next, we need to **increase the dispersion** of our estimates.

we need to give strong teams stronger expected goals estimates and weak teams weaker ones.

we can do this by:

* reducing (or removing) the shrinkage we apply
* adding a “burn-in” period at the start of the season where we make no predictions
* modeling team home and team away as two separate teams
* applying scaling to goal differences
* allowing more spread in our expected goal estimates

. . .

next, we can **improve the calibration** of the model, aligning probabilities better with what actually happens, by:

* post-processing probabilities
* calibrating against historical outcomes
* adjusting tail behavior.

. . .

to get something truly tradeable, we’d need to add better inputs, such as:

* intensity / expected goal (xG) data *(from understat or similar)*
* team strength ratings *(beating a weaker team is less impressive than beating a stronger team)*
* recent form

but, in reality, you shouldn’t be doing this at all.

so we're be focusing on the process of getting a better model fit with just goals data.

and then verifying the model out-of-sample on lower league teams.

. . .

that’s for the next article. . .

. . .

love you.

beep . . . boop
