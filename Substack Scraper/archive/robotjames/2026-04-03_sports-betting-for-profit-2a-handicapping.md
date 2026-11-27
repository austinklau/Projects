---
title: "sports betting for profit 2a -  handicapping "
subtitle: "predicting outcome probabilities better than the market"
authors: "robot james"
publication: "robotjames"
date: "2026-04-03T05:28:20.755Z"
url: "https://robotjames.substack.com/p/sports-betting-for-profit-2a-handicapping"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 4858
---

# sports betting for profit 2a -  handicapping 

*predicting outcome probabilities better than the market*

g’day!

happy easter (nearly!)

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

this is the first part of “part 2” of a complete guide to sports betting for profit.

we’re going to discuss how to get an edge by trying to predict outcome probabilities better than the market, and betting when we have edge.

here’s the gameplan for the series:

* **part 1** - intro: chance, probability and edge
* **part 2 - handicapping and betting angles** ← you are here
* **part 3** - trading less efficient markets by pricing them against more efficient markets
* **part 4** - the dynamics of in-play soccer markets
* **part 5** - a statistical model for trading in-play soccer markets
* **part 6** - betting angles on in-play markets

you can find part 1 here:

. . .

# predicting outcome probabilities better than the market

let’s say the market is offering the following decimal odds on macclesfield vs crystal palace.

* macclesfield win: 18
* draw: 9
* crystal palace win: 1.18

we can convert these to raw implied probabilities by taking one divided by the decimal odds.

![](images/bc8df3744fc50cf6.png)

the market is implying a 6% chance that macclesfield will win.

to have an edge here you really need two things:

* you need a good reason why the chance of macclesfield winning is probably greater than 6%
* you need to have a good reason why the market has underestimated it.

the market is super efficient.

**the market is better at this than you.**

if you don’t have a good reason why ***you*** know something the market doesn’t, then you probably don’t have edge.

. . .

for example, let’s say you were staying at the same hotel as the crystal palace players and you observed a bunch of them looking sick and pale and running to the bathroom after breakfast.

you check the odds for the game, and they’ve barely moved.

well, now you know something the rest of the market doesn’t yet.

now you have both:

* a good reason to think the chances of a macclesfield win will be much higher
* a good reason why the market hasn’t taken this into account yet.

. . .

* you know the chance of macclesfield winning might be closer to 10% than 6%
* you know the general market doesn’t know this
* so if you can buy a 10% chance for 6%, you have ~4% edge in the bet
* you’re still probably going to lose the bet *(if you hold to expiration)*
* but if you keep taking bets like this you’ll accrue ~4% profit over the long run for each bet you take.

. . .

**if you don’t have something like looks like this, you can assume you don’t have edge. you can confidently assume the market knows better than you.**

. . .

one way you can get edge like this is in **identifying and modeling factors** that the market tends to **under-appreciate.**

this used to be easy. but now it is hard.

for example, american football markets used to massively underestimate the effect of weather in sporting outcomes - especially points totals.

if you included weather data in a simple predictive model, you could beat these markets.

betting markets also used to undervalue:

* late lineup changes *(esp key players being out)*
* injuries *(esp to key players)*
* player rotations
* player fatigue
* travel disadvantage
* match data that was hard to obtain *(such as the intensity and quality of creating scoring chances in soccer)*

they don’t really anymore. betting markets are really efficient now.

**so you shouldn’t really try to do this.**

you might have a chance in markets with less attention such as:

* lower leagues
* women’s sports
* youth competitions
* obscure prop markets.

but it’s still a lot of effort and there are probably better bets available elsewhere *(we’ll get to those in future articles.)*

. . .

**we’re still going to go through the process though**, because it lays the foundation for analysis you will need to do. . . well, anything betting related.

we’ll use soccer as our example cos it’s my favorite *(and the market i have most experience with.)*

. . .

## part 2a - modeling soccer

in a soccer game:

* teams create chances
* but the timing of those chances is uncertain
* and whether those chances turn into goals is also uncertain.

. . .

a strong team like crystal palace creates more chances and converts them to goals more efficiently than a weaker team like macclesfield.

so over time they score **more often**.

> *the timing of goals is random, but better teams have a higher chance of scoring at any moment.*

think of goals as “random events happening over time.”

and, instead of thinking “palace will score 2 goals by the end of the game”, think “palace are expected to score at a **faster rate**”

meaning, if we got in our time machine and replayed the game many times, palace would score more goals on average.

. . .

we can summarize it like this:

* the soccer game is like two clocks ticking
* each team has its own clock
* when the clock “ticks”, that team scores a goal
* palace’s clock ticks faster
* macclesfield’s clock ticks slower
* **but the exact timing of the ticks is random.**

. . .

> ***soccer is not deterministic. it is probabilistic. better teams don’t always win. they just win more often because they generate goals at a higher random rate.***

. . .

so to model a soccer game we can:

* estimate the number of goals team a is expected to score in a game
* estimate the number of goals team b is expected to score in a game
* assume goals follow a simple random process
* calculate the probability of each team scoring 0 to 10 goals
* aggregate this into the probability of all possible scorelines that could occur
* aggregate that into the probability of a win, draw or loss.

. . .

we can model this with a **poisson model.**

a poisson model simply states *“if events happen randomly over time at a steady rate, we can predict how many are expected to happen.”*

in our soccer game:

* “events” = goals
* “rate” = how good the team is at scoring goals

this fits our soccer game quite well because:

* goals are pretty **rare** *(most matches have 0 - 3 goals per game)*
* goals are **roughly independent** *(only approximately true - teams that are ahead tend to become more defensive - but true enough for this)*
* goals occur at **unpredictable times**, spread across the match.

. . .

**if we can estimate the rate at which each team scores goals, we can predict outcome probabilities.**

once we know how fast each team’s “goal clock” ticks, we can calculate:

* the probability macclesfield scores 0,1,2,3. . .10 goals
* the probability palace scores 0,1,2,3. . .10 goals

then we can combine the potential outcomes and their likelihood to get:

* the probability of a macclesfield win
* the probability of a draw
* the probability of a loss

. . .

> ***ok, cool, show me how to do it***

ok ok.

the first thing we have to do is build estimate the rate at which each team is likely to score goals in a game.

. . .

### step 1 - estimate the expected goals for each team

there are simple and complicated ways to do this.

we’re going use a simple way - similar to what bookmakers would have used back in the 90s.

it’s gonna be shit.

but that’s not the point here.

**the point is to show you the process and the analytics you need to tell whether you have done a good job.**

cos you’ll use a similar process in all your betting analysis.

. . .

we’re going to take two seasons of english premier league games.

and we’ll break each team’s performance into two components:

* attack strength *(how good they are at scoring)*
* defense strength *(how good they at preventing goals)*

we’ll create two metrics:

* `attack_strength = avg_goals_scored / league_average`
* `defense_strength = avg_goals_conceded / league_average`

those will give us a number with the following interpretation:

* < 1 means the team is weaker than average
* > 1 means the team is stronger than average.

we’ll then multiply that with the average goals scored in a game in the league.

* `expected_goals = league_average_goals * attack_strength * defense_strength`

then we’ll frig that to take into account that home teams tend to score more and concede less:

* for home team:

  + `adjusted_expected_goals = expected_goals * (league_average_home_goals / league_average_away_goals)`
* for away team:

  + `adjusted_expected_goals = expected_goals * (league_average_away_goals / league_average_home_goals)`

then our job is simply to convert those expected goals into probabilities using our poisson model.

. . .

the code to do this can be found here: <https://colab.research.google.com/drive/17GAI9DaIJ4NxHG_asBr-iq6WaZezeqEj?usp=sharing>

but read the rest of the article before you dive in there.

the intuition is more important than the method.

. . .

first, we get final score and average bookmaker odds data for the english premier league 23/24 and 24/25 seasons from football-data.co.uk

that looks like this:

[![](images/d2eee45b229717a7.png)](https://substackcdn.com/image/fetch/$s_!vhyd!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbd0cb1c0-5588-43ba-a42d-a1f00197154c_881x375.png)

. . .

then, we use the first season to calculate the following, by averaging values over all games in the season:

* `average home goals`
* `average away goals`
* `average total goals`
* `average home advantage (avg home goals / avg away goals)`
* `average away advantage (avg away goals / avg home goals)`

these are the baselines from which we apply adjustments to calculate expected goals for each team.

`Baseline from season 1  
league_home_goals_avg : 1.8  
league_away_goals_avg : 1.479  
league_neutral_goals_avg: 1.639  
home_adv_multiplier : 1.098  
away_adv_multiplier : 0.902`

on average a team scored 1.6 goals a game, 1.1x if playing at home and 0.9x if playing away from home.

. . .

next, we walk through the second season and calculate a rolling attack strength and defense strength.

these are calculated only from games played before the current game. *(early in the season, when we don’t have much history, these are shrunk towards league averages.)*

the result is a table that looks like this:

![](images/a17ae639f83c9f1a.png)

we have appended our goals estimates to each row.

here is how the expected home goals progressed throughout the season for four teams:

[![](images/87bb9126744cc7ed.png)](https://substackcdn.com/image/fetch/$s_!G6BY!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe25f3063-a03b-4832-a6e7-99d017323585_1218x580.png)

it’s tight at the start because we have no data, so we’re heavily shrunk towards the averages from the previous season.

then we see divergence of the better and worse teams.

you can find all the code for this here: <https://colab.research.google.com/drive/17GAI9DaIJ4NxHG_asBr-iq6WaZezeqEj?usp=sharing>

. . .

we haven’t calculated outcome probabilities yet, but we can already start to ask some questions of how good (bad!) this model is.

a good model should do three things:

* predict the right number of goals on average (calibration)
* rank games correctly from “likely home win” to “likely away win”
* assign higher expected goals to matches that actually have more goals.

*we’ll go through them in order. . .*

. . .

#### **calibration**

when our model says “1.5 expected goals”, do teams actually score ~1.5 goals?

a very simple way to do this is a simple scatterplot.

plot:

* every game as a point
* home (or away) goals on the y-axis
* expected goals (from our model) on the x-axis
* a line fit
* a y = x diagonal, for reference

we want:

* slope ~ +1
* intercept ~ 0
* no systematic biases

. . .

here’s what it looks like for home goals:

[![](images/47a0315dffcb921e.png)](https://substackcdn.com/image/fetch/$s_!8b9s!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc0313cb8-97bd-4790-a98c-72db1efba9e3_852x528.png)

. . .

our model clearly has some predictive power - the blue line goes up and to the right. teams we expect to score more do, on average, score more.

but it’s conservative. it underestimates strong teams and overestimates weak teams. it pulls everything towards the average.

this is usually the case with naive models like this.

the model has signal, but it compresses extremes.

it knows who is better, but not by enough.

. . .

#### **quantile plots**

scatterplots are messy tools when our y-axis output is discrete like this. a better approach is to do some aggregation.

a good approach is to:

* bucket `expected_goals_home_adj` (and `expected_goals_away_adj`) into ranges *(we’ll use deciles)*
* for each bucket, calculate:

  + mean actual goals, and plot it on the y-axis
  + mean predicted xG, and plot it on the x-axis

again we’re looking for:

* points to lie close to the diagonal
* no systematic bias (though we know we’re gonna see it!)

here’s what the results look like for home and away games in our model:

`Home calibration:  
 bin mean_pred mean_actual n  
0 (0.58, 1.113] 0.941 0.921 38  
1 (1.113, 1.266] 1.183 0.895 38  
2 (1.266, 1.371] 1.311 1.316 38  
3 (1.371, 1.47] 1.416 1.789 38  
4 (1.47, 1.548] 1.514 1.263 38  
5 (1.548, 1.628] 1.587 1.711 38  
6 (1.628, 1.728] 1.676 1.921 38  
7 (1.728, 1.845] 1.785 1.526 38  
8 (1.845, 2.124] 1.978 1.816 38  
9 (2.124, 3.285] 2.430 1.974 38  
  
Away calibration:  
 bin mean_pred mean_actual n  
0 (0.548, 0.878] 0.777 0.895 38  
1 (0.878, 1.004] 0.940 1.211 38  
2 (1.004, 1.105] 1.059 1.053 38  
3 (1.105, 1.195] 1.152 1.237 38  
4 (1.195, 1.297] 1.242 1.342 38  
5 (1.297, 1.365] 1.331 1.447 38  
6 (1.365, 1.476] 1.416 1.711 38  
7 (1.476, 1.566] 1.505 1.395 38  
8 (1.566, 1.721] 1.630 1.474 38  
9 (1.721, 2.55] 1.937 2.447 38`

[![](images/9750a692058bddad.png)](https://substackcdn.com/image/fetch/$s_!SiXa!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F99c53e51-33fb-48af-ae48-c16d1286951d_790x790.png)

as before, the model clearly ranks games correctly.

* the model is noisy but has an overall upward trend.
* the away side of the model is more stable
* the home side has more variance *(which is common)*
* the model is better in the middle than at the extremes
* the away model is too conservative on strong away teams

generally it’s pretty well calibrated in the bulk of the games, with problems mainly in the tails.

already we can tell that the model is good at ranking things, but it’s not going to be good enough for pricing bets.

. . .

#### **rank / sorting power**

one of the most important things we want to see is if higher **differences** in expected goals between the teams leads to higher score differentials. cos this is the thing we’re basically trying to trade.

to do this we:

* sort matches by `pred_dff` (expected home goals - expected away goals)
* bucket them into declies
* plot the actual goal difference against the mean `pred_diff` for each decile

[![](images/6f41a0f06c6bdc30.png)](https://substackcdn.com/image/fetch/$s_!GVOR!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fff589bff-161d-4239-8b51-253255a2921d_1015x584.png)

this chart compares what our model *thinks should happen* vs what actually happens:

* x-axis = what our model predicts (home goals − away goals)
* y-axis = what actually happens on average

each point is a group of matches with similar predictions.

if the model was perfect, all orange points would sit on a straight diagonal line.

in reality:

* the line slopes upwards (this is good!)
* but it’s flatter than the diagonal (this is important!)

this means that:

* when the model says the home team is stronger, they *do* tend to win by more
* but the model:

  + **underestimates strong teams**
  + **overestimates weak teams**

**the model knows who is better, but it’s not as good at telling by how much.**

. . .

another view we can get is by looking at match results, instead of the score.

we do the same thing, but plot the share of matches with each of the three outcomes on the y-axis instead.

[![](images/e2b72b04d0d43830.png)](https://substackcdn.com/image/fetch/$s_!CK__!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2f11a3e4-1110-4be4-941d-70763a71332e_650x410.png)

this chart shows how match results change as the model’s prediction changes.

* x-axis = how strong the home team is *(according to the model)*
* y-axis = share of matches

each bar shows:

* blue = away wins
* orange = draws
* green = home wins

moving from left to right:

* far left → model things away team is stronger
* middle → teams are evenly matched
* far right → model thinks home team is stronger

and we see:

* on the left: mostly away wins
* in the middle: more draws
* on the right: mostly home wins

as the model predicts a bigger advantage for the home team, the actual outcomes shift from away wins to draw to home wins.

the model captures real signal. when it predicts a stronger team, that team tends to perform better. but it underestimates how strong the strongest teams are, and how weak the weakest teams are.

. . .

#### **mean poisson log-likelihood: a single metric of fit**

our model is saying something like: *“in this game, i think the home time will score about 1.6 goals, and the away team about 1.0 goals”*

from that it also implies:

* 0 goals is possible
* 1 goal is likely
* 3+ goals is less likely
* etc.

so, for every game, our model is secretly **assigning probabilities to every possible number of goals a team could score.**

so, when the actual result is, say, 2-1...

. . .the question becomes *“did my model think 2-1 was likely, or unlikely?”*

. . .

if our model estimated:

* 2.1 expected goals for the home team
* 0.9 expected goals for the away team

then:

* 2 goals for the home team was fairly likely
* 1 goal for the away team was fairly likely

and the result 2-1 **fits our model well.**

. . .

if our model estimated:

* 0.8 expected goals for the home team
* 0.7 expected goals for the away team

then:

* 2 goals for the home team was unlikely
* 1 goal for the away team was unlikely

and the result 2-1 **does not fit our model well.**

. . .

when we calculate the **poisson log-likelihood** we, for every game:

* look at what actually happened (e.g. 2-1)
* ask “what probability did my model assign to that exact outcome?”
* convert that into a score
* average over all games.

log-likelihood is how often our model says **“yeah, that result would be feasible.”**

if our model regularly says “yep, that scoreline was quite plausible”, then we get a high log-likelihood.

if our model regularly says “wow, that result seemed very unlikely”, then we get a lower log-likelihood.

so we’re not just checking *“did the model get the right result?”*, we’re checking *“did the model assign the right probabilities to everything?”*

> ***poisson log-likelihood measures how often the model assigns high probability to the scores that actually happen — i.e. how consistent the model’s probability estimates are with reality.***

. . .

```
# score how much probability the model gave to the actual goals scored
log_lik = (
  poisson.logpmf(results["FTHG"], results["expected_goals_home_adj"]) +
  poisson.logpmf(results["FTAG"], results["expected_goals_away_adj"])
).mean()
```

we get the following result:

`average log-likelihood: -3.007`

this is saying: “on average the score that happened had probability ~ exp(3.007)”

`np.exp(-3.007) ≈ 0.049`

**so our model assigns ~5% probability to the exact scoreline, on average.**

don’t interpret this as “5% accuracy” or “the model is wrong 95% of the time”.

that’s not what it means.

it means *“how much probability mass did you place on the correct outcome?”*

. . .

> ***is 5% good or bad? sounds really bad!***

it’s okay.

getting exact soccer scorelines right is **rare!**

even a very good model will assign small probabilities.

5% isn’t “bad” because:

* there are many possible scorelines
* probability is spread across all of them.

5% is a solid starting point but clearly improvable. we can see from the plots that there are systematic biases we can improve!

**so think of the 5% of a benchmark to beat, as we iterate on the model, not a number to judge in isolation.**

**. . .**

typical ranges you might expect *(pulled out of thin air by me based on vibes and what i can remember!)*

![](images/7fad71db06c081be.png)

. . .

so we might say we have a reasonable basic model.

but, even without verifying yet, **we know this isn’t going to be anywhere near good enough to beat the market.**

let’s prove that to ourselves first, then we’ll work through some iterative improvements to the model.

*don’t get too excited - we’re never going to come up with something that beats the market for english premier league football! i just want to show you the process of iterating on statistical models!*

once again*,* you can find all the code for all this here: <https://colab.research.google.com/drive/17GAI9DaIJ4NxHG_asBr-iq6WaZezeqEj?usp=sharing>

. . .

### step 2 - estimate the expected goals for each team

the final step of our model is to convert our expected goals estimates into probabilities of a win / loss / draw outcome.

at this point we already have:

* xG(h) - expected goals for the home team
* xG(a) - expected goals for the away team

now we want to answer:

***“given these expected goals, how likely is each match outcome?”***

we’ll follow these steps:

* a) treat goals as random
* b) turn expected goals into probabilities for each team scoring every possible number of goals
* c) combine the two teams to get a probability for each possible score
* d) sum the scoreline probabilities into the probability of a win, loss or draw outcome.

. . .

### a) treat goals as random

we assume that the actual goals scored is random, but centered around our expected goal expectation.

we model this using the poisson distribution.

**G ~ Poisson(xG)**

`where:`

* G is the number of goals ***actually*** scored in a full game
* xG is the average ***expected*** number of goals in a game
* ~ indicates that the number of goals is **random** but we’re modelling the goal count as a poisson distribution where xG is the average.
* Poisson(xG) is a poisson distribution describing how many times a goal happens over a fixed period. **it’s not one number. it’s a probability distribution** over all possible goal counts.

the simple intuition of this is as follows:

> *if a team is expected to score 1.5 goals, they won’t score exactly 1.5. (not least cos that’s impossible!)*
>
> *sometimes they’ll score 0, sometimes 1, sometimes 2 - but in a predictable way for which we can estimate the probabilities.”*

. . .

### b) turn expected goals into probabilities for each team scoring every possible number of goals

for each team, we can now calculate:

* probability of scoring 0 goals: P(G = 0)
* probability of scoring 1 goal: P(G = 1)
* probability of scoring 2 goals: P(G = 2)
* etc: P(G = n)

. . .

for example, if we have:

* home teams expected goals = 1.6
* away teams expected goals = 1.0

then we can get the probability of each team scoring 0 to 10 goals like this:

```
import numpy as np
import pandas as pd
from scipy.stats import poisson
import matplotlib.pyplot as plt

example_xg_home = 1.60
example_xg_away = 1.00
max_goals = 10

goals = np.arange(max_goals + 1)

# calculate probability of each team scoring 0 to 10 goals

home_goal_probs = poisson.pmf(goals, mu=example_xg_home)
away_goal_probs = poisson.pmf(goals, mu=example_xg_away)

goal_prob_table = pd.DataFrame({
    "goals": goals,
    "P_home_scores_n": home_goal_probs,
    "P_away_scores_n": away_goal_probs,
})

print("Probability of scoring exactly n goals")
print(goal_prob_table.round(4))
```

`Probability of scoring exactly n goals`

`goals P_home_scores_n P_away_scores_n  
0 0 0.2019 0.3679  
1 1 0.3230 0.3679  
2 2 0.2584 0.1839  
3 3 0.1378 0.0613  
4 4 0.0551 0.0153  
5 5 0.0176 0.0031  
6 6 0.0047 0.0005  
7 7 0.0011 0.0001  
8 8 0.0002 0.0000  
9 9 0.0000 0.0000  
10 10 0.0000 0.0000`

[![](images/b2148190aaa21866.png)](https://substackcdn.com/image/fetch/$s_!O9R0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9fb3dde0-1ef5-4382-8e4a-1cb4b5ccf73f_1003x598.png)

. . .

### c) combine the two teams to get a probability for each possible score

we now assume the teams score independently from each other at the rate we estimated.

then, for every plausible scoreline (i.e. 0-0 up to 10-10) we combine the probabilities we calculated above to get the probability of that scoreline occurring.

`P(home scores i, away scores j) = P(G(h) = i) x (P(G(a) = j)`

for example the probability of a 2-1 scoreline would be:

`P(2,1) = P(G(h) = 2) x P(G(a) = 1)`

. . .

we do this for all reasonable scorelines, i.e.:

* 0–0, 0–1, 0–2, … 0-10
* 1–0, 1–1, 1–2, … 1-10
* 2–0, 2–1, 2–2, … 2-10
* . . .
* 10-0, 10-1, 10-2, … 10-10

which gives us a full table of probabilities for every feasible scoreline.

. . .

for our example, for which:

* home teams expected goals = 1.6
* away teams expected goals = 1.0

this looks like this. . .

```
# outer product gives scoreline probability matrix
# rows = home goals, columns = away goals
score_matrix = np.outer(home_goal_probs, away_goal_probs)

# sum regions of the matrix
home_win_prob = np.tril(score_matrix, k=-1).sum()   # row > col
draw_prob     = np.trace(score_matrix)              # row == col
away_win_prob = np.triu(score_matrix, k=1).sum()    # row < col

total_matrix_prob = score_matrix.sum()
```

[![](images/174ebe6bd8e7ee32.png)](https://substackcdn.com/image/fetch/$s_!qz1Z!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faa4e1ce9-e902-4479-8d39-63fca659b004_764x602.png)

the most likely scorelines for the game:

`home_goals away_goals probability`

`1 1 0.1188`

`1 0 0.1188`

`2 0 0.0951`

`2 1 0.0951`

`0 0 0.0743`

. . .

### d) convert scorelines probabilities into match outcome probabilities

now we group those scorelines for each match outcome and sum the probabilities.

. . .

#### home win probability

`P(home win) = P(G(h) > G(a))`

sum all the cases where the home score > away score.

. . .

#### draw probability

`P(home win) = P(G(h) = G(a))`

sum all the cases where the home score is equal to the away score.

. . .

#### home win probability

`P(home win) = P(G(h) < G(a))`

sum all the cases where the home score < away score.

. . .

effectively we are summing the probabilities in these regions of our score matrix:

[![](images/ab9f97929cac4f63.png)](https://substackcdn.com/image/fetch/$s_!0kkY!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0b4fe539-37dd-497d-9a7a-543a6f99d381_714x536.png)

. . .

for our example, for which:

* home teams expected goals = 1.6
* away teams expected goals = 1.0

this looks like:

```
# Home win = home goals > away goals
home_win_prob = np.tril(score_matrix, k=-1).sum()

# Draw = home goals == away goals
draw_prob = np.trace(score_matrix)

# Away win = home goals < away goals
away_win_prob = np.triu(score_matrix, k=1).sum()
```

[![](images/e6d80fd5a122399c.png)](https://substackcdn.com/image/fetch/$s_!V3Xx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1cb709e8-d329-483a-871a-8ca33dd0bdc0_803x489.png)

. . .

what we’re really doing in summary:

`P(home win) = P(Poisson(xG(h)) > Poisson(xG(a)))`

`P(draw) = P(Poisson(xG(h)) = Poisson(xG(a)))`

`P(away win) = P(Poisson(xG(h)) > Poisson(xG(a)))`

. . .

**we turn expected goals into a full distribution of possible scorelines using a poisson model, then we add up those scorelines to get home win, draw, away win probabilities.**

in very plain english, just in case you haven’t got it already!

for each team separately we ask:

* what is the chance they score 0?
* what is the chance they score 1?
* what is the change they score 2?
* . . .
* what is the chance they score 10?

then we combine those distributions to get the probability of each scoreline:

* what is the chance of 0-0?
* what is the chance of 1-0?
* what is the chance of 2-0?
* . . .
* what is the chance of 8-10
* what is the chance of 9-10
* what is the chance of 10-10?

then we add up the scoreline probabilities into outcome probabilities:

* **home win** = all scorelines where home goals > away goals
* **draw** = all scorelines where home goals = away goals
* **away win** = all scorelines where home goals < away goals

. . .

now we have a complete “handicapping” model to calculate the fair probability of a home win, draw, or loss for a soccer game.

it’s not a very sophisticated one, but it is one!

the code lives here: <https://colab.research.google.com/drive/17GAI9DaIJ4NxHG_asBr-iq6WaZezeqEj?usp=sharing>

our next job is to see how good it is. . .

. . .

### step 3 - does trading this model make money?

*(lmao of course not - but let’s quantify how much we’d lose!)*

now, what we ***should*** be doing right now is investigating exactly how our model probabilities differ from those of the market.

but i’ve gotta draw this article to a close.

**so we’re going to jump right to the end of the process.**

and we’re going to do something similar to a backtest, to see how betting our model against the market would have performed.

*(i.e. how much money would we have lost betting this shitty model!)*

. . .

we are going to simulate taking every bet where our model’s fair odds are better than the bookmaker’s offered odds.

we can convert the probabilities from our model into fair odds like this:

`fair_odds = 1 / p(model)`

then we take a bet if `bookmaker_odds > fair_odds`

which is equivalent to:

`p(model) > 1 / bookmaker_odds`

. . .

for example, suppose:

* our model says home win probability = 0.5
* bookmaker offers odds = 2.2

then:

* our fair odds are 1 / 0.5 = 2.00
* bookmaker is offering 2.20

that is a value bet (if our model is any good.)

. . .

the expected value of any one bet tells us how much we expect to win or lose, over the long run, for every 1 unit bet.

we can calculate it like this:

`EV = model_probability x bookmaker_odds - 1`

in this case:

EV = 0.5 x 2.2 - 1 = +0.1

so, for every one unit bet, we expect to make +0.1 units profit. (10% ROI per bet)

> ***EV is both “units per bet” and “percentage edge”***

. . .

we simulate flat betting (1 unit per bet) on every bet where we think we have value. but only on the single best bet in each game.

in summary:

> for each game, we calculate the expected value of betting the home win, draw, and away win using our model probabilities and the actual quoted odds.
>
> then place a 1 unit bet only when the expected value is positive, and only on the single best bet in each match.

. . .

it looks like this:

`best positive-EV bet only  
-------------------------------------  
Total bets : 352  
Total PnL : -33.58  
ROI : -9.5%`

[![](images/82f2a3a8557a7f1c.png)](https://substackcdn.com/image/fetch/$s_!1RtZ!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F543d9979-d57f-4374-90b8-89dd0e8492e1_991x588.png)

eh not the best.

but we didn’t expect it to be.

**however much work we put into this, we’re highly unlikely to beat the market on the english premier league.**

and we didn’t really put much work in at all.

again, you can find all the code here: <https://colab.research.google.com/drive/17GAI9DaIJ4NxHG_asBr-iq6WaZezeqEj?usp=sharing>

. . .

we might possibly be able to carve out an edge doing this in low league games, or youth or women’s soccer.

but that’s still gonna be hard.

lots of people have much better models than this, even in niche markets.

so if you want to do this, you’re going to need to put some work in. you’re going to need a better model than this, even in small niche markets.

i don’t think that’s a good use of your time when better opportunities exist.

but i’m still going to show you how to make this model better in the next article, because i want to show you the process of validating and iterating on statistical models.

. . .

**then we’ll talk about the stuff i think you should actually concentrate on.**

. . .

see you next time.

lots of love.

. . .

beep . . . boop

rj's trading for dickheads is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.
