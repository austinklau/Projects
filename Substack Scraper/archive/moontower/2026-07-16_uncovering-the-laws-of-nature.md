---
title: "uncovering the laws of nature"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2026-07-16T11:32:06.322Z"
url: "https://moontower.substack.com/p/uncovering-the-laws-of-nature"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 4384
---

# uncovering the laws of nature

Friends,

In 2025, Taleb gave a lecture at the Ron Paul Institute whatever that is. Taleb wrote up his notes.

***The World in Which We Live*** | [12 min read](https://nntaleb.substack.com/p/the-world-in-which-we-live)

You’re welcome to enjoy the 7 major points he discusses but I latched onto comment 2 under the heading: **DYNAMICS AND MISUNDERSTANDING OF HISTORICAL PROCESSES**.

I’ll weave the quotes:

*The second point is our difficulty in grasping dynamics, particularly in geopolitics, because historians and statisticians view history differently. My specialty is in stochastic processes (sort of), so I see history as a dynamic process, not a static textbook description…*

*Both GDP and its rate of growth can fool one in projecting future states; but errors from ignoring growth differentials can be monstrous owing to their compounding.*

Taleb describes his specialty as *stochastic processes.*

As an option trader, hearing another option trader say this, I just nod. I wouldn’t describe this as my specialty because that would be an insult to anyone who actually studied stochastics formally, but surviving in options stimulates at least an intuitive comprehension of random processes.

I’d like to say that this comprehension gracefully ports to “understanding the world”, the subject of his lecture, but speaking strictly for myself, I doubt my recognition of the critical variables of metaphysics and their scaling laws is especially penetrating. Still I believe that serious engagement with both trading and investing alerts one to the existence of scaling laws even if those laws are indifferent to your awareness of them and certainly without a care to your ability to describe their roots.

You may not be a scientist or engineer whose work demands fluency in scaling laws, but simply developing the habit to wonder what mathematical principle governs how a phenomenon unfolds might protect you from plausible-sounding narratives that are ultimately ignorant of how reality works. In that spirit, we are going to discuss a book that is not only deeply enlightening but also offers a perfect surface to show how you can learn as you’ve always wanted.

The book was an absolute victorious recommendation from a moontower reader:

***Scale**The Universal Laws of Growth, Innovation, Sustainability, and the Pace of Life in Organisms, Cities, Economies, and Companies*

It was written by theoretical physicist Geoffrey West, resident faculty member and former president of the Sante Fe Institute, and founder of the high-energy physics group at Los Alamos National Laboratory.

The book is not academic. It’s meant for a lay audience to relay the fascinating scaling laws that scientists have uncovered both historically and at SFI. West’s career has been focused on fundamental science, making the underlying mathematics of growth and decay in classic disciplines as well as the relatively young field of complexity a natural extension of West’s interests.

This post starts with explicit knowledge. I’ll share what I learned from the book. It’s not a comprehensive review or detailed outline, but the stuff I want to internalize.

#### Why this book is so interesting: duality

As a matter of introduction, it’s customary to tease you with why you should care. I doubt this material needs that. It’s more than satisfying. It’s wondrous to see mathematics as nature’s grammar. The equations are connected to the physical in the same manner that onomatopoeia words could have been nothing else.

The equations that anchor all the scaling laws in the book are power functions. We talked about a power function recently in *[hurst](https://moontower.substack.com/p/hurst)* which describes a the range of random process grows with respect to its time and magnitude. While the Hurst exponent’s use orignated in hydraulics its application has expanded to everywhere stochastic process are found including quant finance.

The general form of a power function is **f(x)=kx**. In the case of hurst we replace x with h and use it as a measure of mean-reversion vs trend. If a price path’s range scales more slowly than its volatility would predict we call that reversion. The power function is the star of *Scale* and I will write more in the future of its application to options. In that sense, this post also serves as a **power**ful general primer.

Quit groaning, let’s get back to the book.

Rather than risk lulling you into a sense that Scale’s lessons are a list of facts, I’ll point to a duality that traces its way throughout the book that doesn’t register at its theme, but I find interesting because it tangles with “why”. You can think of the duality as two-way street.

**Direction one: physical reality → scaling laws**

Physical constraints such as how fluid moves through a tube, how surface area grows slower than volume, or how a network has to reach every cell *force* the exponents into existence. The 3/4 in Kleiber’s law isn’t an accident but explicitly determined by a fractal geometric network filling a 3D body. It’s hard to learn about this without your mind wandering to markets and wondering if a power function like the [square root law](https://moontower.substack.com/p/square-root-law) (exponent of 1/2) is rooted in deeper than “well, it empirically replicates across markets and geographies”. Which brings us to the next mechanic…

**Direction two: scaling laws → predicting reality**

Once the exponent exists, you can run it the other way. You don’t need to know anything about a city’s history, mayor, or culture but feed in its population and a 1.15 exponent predicts its wages, patents, crime, and road length (subject to some error; these are not perfect fits). The law makes surprisingly strong forecasts independent of variations in cities’ idiosyncratic qualities.

Sometimes you only get the forecast. I highlighted this in the text because it’s unsatisfying like the square root law of market impact.

> *Page 78: “interesting because it means we know the scaling properties which can allow us to handicap a prediction but we don’t know the mechanics.”*

Rayleigh can tell you the sky scatters as 1/wavelength⁴ from pure dimensional reasoning without explaining the mechanism. Mandelbrot could measure a coastline’s fractal dimension without a theory of why it has that value.

The most compelling laws furnish both because the scaling exponent is simultaneously a *consequence* of physical structure and a *tool* for prediction. When they do (biology’s networks), you get something close to a real theory. When they don’t (markets, coastlines), you’ve discovered a predictive regularity floating free of its mechanism.

The recurring thrill of the book is watching messy physical reality collapse into a single clean number, and then watching that number turn around and predict the world. So many measurable features of organisms, cities, and companies are set by **size**, and the relationship between size and almost everything else is a **power law** (conveniently a straight line on a log-log plot whose slope is the exponent). The general dynamic exists across so many domains (cells, roads, balance sheets) reinforcing our attraction to patterns.

While all of this explains my *appreciative* reasons for recommending Scale, it’s time to get to the instrumental reasons. There’s a lot of cool things to learn!

---

### Moontower notes on *Scale*

#### Power laws

A power law is `y = x`a

* Plot it on log-log axes and you get a straight line whose slope is the exponent `a`. Convenient to run linear regression on log-log data.

The defining property of a power law is **scale invariance**. If you multiply the input by some factor at any scale and the output multiplies by a fixed factor, **no matter where you started.**

> *Page 92: “if the mass is increased by any arbitrary factor at any scale (100, in the example), then the metabolic rate increases by the same factor (32...) no matter what the value of the initial mass is, that is, whether it’s that of a mouse, cat, cow, or whale.”*

This is NOT a property of exponentials. Consider compounding in investing, which is an exponential function. At a 10% interest rate money doubles roughly every 7 years. Now multiply the input. Going from 7 years to 14 takes you from 2x your money to 4x, a factor of 2. Going from 14 to 28 takes you from 4x to 16x, a factor of 4. Same multiplication of the input but a different answer **depending on where you started.** T

#### Sublinear scaling creates economies of scale in biology

**Kleiber’s law:** metabolic rate scales as **mass^(3/4).**

“4 orders of magnitude in mass buys only 3 orders of magnitude in metabolism”

> *Page 92: “if the size of an animal is doubled it doesn’t need 100 percent more energy to sustain it; it needs only about 75 percent more — thereby saving approximately 25 percent with each doubling.”*

The canonical example is that elephants are ~10,000x heavier than rats (4 orders of magnitude) but burn only ~1,000x the energy (3 orders). Ratio of 3:4 in the powers of ten. An elephant’s cells run at about a tenth the rate of a rat’s which is *why* big animals live longer, mature slower, and have slower hearts. The pace of life slows systematically with size.

> *Page 28: “Small creatures live life in the fast lane while large ones move ponderously, though more efficiently, through life.”*

The magic number is **4**, showing up as quarter-powers across 50+ biological scaling laws. Double a mammal’s mass and every timescale (lifespan, time to maturity) stretches ~25%, every rate (heart rate) drops ~25%.

#### The physical origin of the exponents: space-filling networks

We have a puzzle.

Why are the exponents always simple multiples of 1/4? And why is it so universal with mammals, birds, fish, plants, cells, all obeying the same law across 27 orders of magnitude?

West’s answer is that the exponents don’t come from biology at all. They come from the **geometry and physics of the networks** that distribute energy and resources, and those networks obey three constraints regardless of what they’re built from (tubes, fibers, or diffusion pathways).

**The three network postulates** (Page 284):

> *“the generic geometric and dynamical properties of biological networks that underlie quarter-power allometric scaling are: (1) they are space filling...; (2) the terminal units... are invariant within a given design...; and (3) the networks have evolved to be approximately optimal.”*

**(1) Space-filling.** The network has to reach everywhere. Every cell needs servicing, so the branching tubes must penetrate the entire volume of the body.

> *Page 112: “the tentacles of the network have to extend everywhere throughout the system that it is serving.”*

**(2) Invariant terminal units.** The endpoints — capillaries, mitochondria, cells — are roughly the same size in a mouse and a blue whale. Evolution reuses them as ready-made building blocks and just rescales the network above them. The same logic shows up in cities: the electrical outlets and water faucets in a fifty-story tower in Shanghai are basically the same as the ones in your house (Page 114).

**(3) Optimization.** Natural selection has tuned the network so the energy the heart spends pushing blood is minimized. This leaves maximum energy for reproduction (Page 115). This isn’t unique to biology; it’s the same *principle of least action* that underlies Newton, Maxwell, and quantum mechanics. Nature minimizes.

**But why 3/4 and not 2/3?**

A smooth, ordinary 3D object has its surfaces (where exchange happens) scale with a 2/3 exponent relative to volume. But a network optimized to be “maximally space-filling” crinkles its exchange surfaces until they behave like a higher dimension. A fractal line crinkly enough acts like an area; a fractal area crinkly enough acts like a volume. The network gains one *effective* extra dimension.

> *Page 130: “natural selection has taken advantage of the mathematical marvels of fractal networks to optimize their distribution of energy so that organisms operate as if they were in four dimensions, rather than the canonical three. In this sense the ubiquitous number four is actually 3 + 1.”*

So the magic 4 is **3 spatial dimensions + 1 fractal dimension from the network**. Quarter-powers fall out of that geometry.

**The washing-machine intuition for the extra dimension** (Page 152, one of the best passages in the book): stuff a washing machine with crumpled sheets. Sheets are basically 2D (area). Double the machine’s linear size and you’d naively expect 4x the sheets (area scales as 2²). But because you *crumple* them to fill the whole tub, you actually fit 8× as many — they fill the volume, scaling as 2³. The crumpling turned a 2D object into something that scales like a 3D one. The wrinkle sizes even follow a power-law distribution (a few big creases, many tiny ones). That’s exactly what biological networks do: crumple a 2D exchange surface so hard it fills a 3D volume, gaining an effective dimension.

> *Page 154: “Fractal geometry has literally given life an added dimension.”*

These patterns re-emerge through the book. A real physical constraint (a network must fill space, end in fixed-size units, and minimize energy) produces a specific exponent (3/4). Once you have the exponent, growth, lifespan, heart rate, and aging all follow.

The same idea reappears in cities. Physical road/cable networks filling urban space drive the 0.85 infrastructure exponent, while social networks (people connecting) drive the 1.15 output exponent. The physics changes yet the logic of “structure determines exponent” remains.

**Supporting hardware** (the engineering that makes the network work):

* **Area-preserving branching** (Page 120): blood vessels branch so the daughter tubes’ cross-sections sum to the parent’s — radii shrink by exactly √2 each branch. This kills wave reflections so the heart isn’t pumping against itself (*impedance matching* — the same principle behind power grids, loudspeakers, the bones in your middle ear, and the gel they smear on you for an ultrasound). Da Vinci already knew the tree version: trunk cross-section = sum of all the branch cross-sections.
* **AC→DC transition in your arteries** (Page 124): blood leaves the heart as a pulsatile wave (AC), but viscous drag damps it as it goes down the network until it’s steady flow (DC) in the capillaries. That’s why you feel a pulse only in big arteries.
* **Minimum and maximum mammal sizes**: the smallest mammal (Etruscan shrew, ~2 g, heart at 1,000+ bpm) is set by the point where pulsatile waves can still propagate through the first branchings (Page 156). The largest (~100 kg, blue whale territory) is set by the *maximal Krogh radius* — how far oxygen can diffuse from a capillary before cells starve (Page 160). Godzilla fails on both the Galileo strength limit and the oxygen-diffusion limit.

#### Why growth stops

Direct consequence of the 3/4 exponent. Double the size → cells double → maintenance energy needed doubles (×2). But metabolic supply only scales as 2^(3/4) = 1.68. Supply can’t keep up with maintenance, the surplus available for growth shrinks to zero, and you stop growing even though you keep eating.

> *Page 166: “the increase in the number of supply units (the capillaries) cannot keep up with the demands from the increase in the number of customers (the cells).”*

Sublinear scaling → bounded, sigmoidal growth → stable adult size → eventual death.

You can see this as a master dynamic of biology. A network’s physical structure (direction one) hands you an exponent that then predicts the shape of a growth curve and the existence of death (direction two).

#### The geometry underneath (Galileo)

The original “physics produces an exponent” story, 400 years early. Volume grows faster than area. Scale a thing up by linear factor `L`: area goes as `L^2`, volume (and weight) as `L^3`. So weight outruns strength as size increases.

> *Page 42: make a building or tree 10× taller keeping shape — weight to support goes up 1,000× (10³) but strength of the supporting pillar only 100× (10²). Safety margin drops to a tenth.*

Galileo in common language: *“a small dog could probably carry on his back two or three dogs of his own size; but I believe that a horse could not carry even one of his own size.”* (Page 42)

**Strength scales as weight^(2/3).** Confirmed empirically: Lietzke plotted 1956 Olympic weightlifting totals against body weight, got a slope of 0.675 vs. the predicted 2/3 = 0.667. A clean case of the prediction direction working.

**Same 3/2 logic everywhere:** one order of magnitude in area = 1.5 orders in volume. The **Richter scale** runs on this — every 1.0 increase in amplitude = √1000 ≈ 31.6× the energy; a 2.0 jump = 1,000× the energy.

**Drug dosing** is an area problem, not a volume problem. The infamous LSD-and-the-elephant case: dosing by body weight killed Tusko. The right dose scales as weight^(2/3) — a few milligrams, not hundreds.

**BMI is broken** for the same reason as anyone who lifts knows. It assumes weight ∝ height², but Galileo says weight should go as height³. So BMI over-diagnoses tall people as overweight. The Ponderal index (weight/height³) has the right conceptual basis.

#### Fractals and the coastline problem

This is an example of prediction *without* understanding the mechanism. Richardson’s accident: coastline length *grows* as you measure it with a finer ruler, instead of converging. Plot length vs. resolution on log-log → straight line → power law. The slope measures “crinkliness.”

[See my investing version: *[The Coastline Paradox in Financial Markets](https://moontower.substack.com/p/the-coastline-paradox-in-financial)*]

> *Page 139: double the resolution and the west coast of Britain’s measured length grows ~25%; Norway’s grows over 50%.*

Mandelbrot’s **fractal dimension = power-law slope + 1.** South African coast ≈ 1.02 (nearly smooth), Norway ≈ 1.52 (very crinkly). A line crinkly enough to fill an area has fractal dimension 2. Note, however, Mandelbrot showed little interest in why coastlines have the dimensions they do. He had the measuring tool but not the mechanism. Sounds like a trader. “You wanna make money or you wanna be right?”

Fractals show up in markets too: cotton futures charts look statistically the same whether you’re looking at an hour or five years, self-similar across timescales, quantified by an exponent. (Predictive only in a coarse-grained, average sense — not for individual stocks. This is the seed of econophysics.)

Healthy hearts have *high* fractal dimension (spiky, variable EKGs). Dangerously sick hearts go smooth with a fractal dimension near 1. Variability = resilience. The same theme extends metaphorically to companies, cities, and ecosystems: diversity and the capacity to fluctuate is what makes a system robust.

#### Superlinear scaling: cities

Cities flip biology’s sign. Physical infrastructure (roads, cables, gas stations) scales **sublinearly at ~0.85** for economy of scale, ~15% savings per capita with each doubling, for the same space-filling-network reason as biology. But socioeconomic output (wages, wealth, patents, *and* crime, disease, pollution) scales **superlinearly at ~1.15**, driven by *social* networks rather than physical ones.

> *Page 277: “doubling the size of a city not only increases wages, wealth, and innovation by approximately 15 percent per capita but also increases the amount of crime, pollution, and disease to the same degree. ... the good, the bad, and the ugly come together hand in glove.”*

If you know a US city’s size and you can predict ~80–90% of its wages, patents, road length, AIDS cases, violent crime, number of restaurants. Size determines most of it independent of mayor, history, or culture!

The mechanism is social connectivity. Links between people scale superlinearly because the number of possible interactions in a group of N is roughly N²/2. More people → disproportionately more connections → more output of every kind. The physical city fills space sublinearly; the social city connects superlinearly.

[The difference in exponents between physical and social mechanics is yet another curiosity if you are interested in markets.]

**Superlinear scaling → faster-than-exponential (superexponential) growth → finite-time singularities.** Where biology is bounded and slows down, cities are open-ended and accelerate.

[The last chapters of the book are terrific at arguing both sides of things like singularity and longevity from the perspective of scaling laws and what the exponents might depend on. The book was published 10 years ago so it must have felt a bit different to talk about them then.]

#### Companies sit in the middle

Many company metrics scale **sublinearly like organisms**, not superlinearly like cities, so companies behave more like organisms, dominated by economies of scale rather than innovation. Their effective metabolic rate (sales vs. employees) comes out roughly **linear** (slope ≈ 1), with expenses starting sublinear then turning linear as the firm grows. Linear scaling mathematically gives exponential growth, which is what every company chases. But the organism-like dynamics mean most companies mature, stagnate, and die.

> *Page 33: “Half of all the companies in any given cohort of U.S. publicly traded companies disappear within ten years, and a scant few make it to fifty.”*

Cities almost never die; companies and organisms do. The difference is diversity. Cities keep adding new kinds of jobs and businesses as they grow; companies narrow their product space and pile on bureaucracy. Note also that the *spread* around the scaling line grows as evolutionary time shrinks: organisms fit tightest (billions of years of tuning), cities looser, companies loosest.

#### Some uncategorized gems

**Zipf’s law** (Page 310): word frequency is inversely proportional to rank. The most common word appears ~2x as often as the 2nd, 3x as often as the 3rd. Same form fits city-size distributions. Power law with exponent ≈ −1. Nobody has a fully agreed-upon explanation for why it’s so universal.

**The mobility symmetry** (Page 341): visits to a location obey an inverse-square law in distance × frequency. Park Street example: 1,600 people visit from 4 km once a month; from 8 km (2x) only 1/4 as many (400); from 20 km (5x) only 1/25 as many (64). And distance × frequency is conserved: visiting from 4 km five times a month gives the same count (64) as visiting from 20 km once a month. **If distance × frequency is held constant, the number of visitors is constant.**

**Temperature is exponential, not power-law** (Page 175): metabolic rate scales *exponentially* with temperature because chemical reaction rates do. Every 10°C doubles the rate of living. A 2°C rise in ambient temperature → 20–30% change in growth and mortality rates across all of life. This is the climate-change kicker.

**Dimensionless numbers** (Pages 74–77): ratios that don’t depend on your choice of units (Froude number `v²/L`, π, Reynolds-type ratios). Match the dimensionless number and a model ship predicts the real ship which is the entire basis of scale-model engineering. Rayleigh’s similitude argument gets “why is the sky blue” — scattering goes as 1/wavelength⁴ from pure dimensional reasoning, no mechanism required.

---

## A preview of Part 2

I want to back for moment to this section:

***Kleiber’s law:** metabolic rate scales as **mass^(3/4).***

*“4 orders of magnitude in mass buys only 3 orders of magnitude in metabolism”*

When I read that line in the book I felt dumb. I never thought to interpret the exponent this way. It makes sense. Think of y = x ^ (1/2) which we use all the time in options to scale option prices through time assuming constant vol. If a 1 month-straddle is worth $4 then a 4-month straddle of the same vol is worth not 4x more but 4^(1/2) or 2x more, so $8. It’s sublinear scaling for a multiplicative factor.

If we increase time by 100x (say the difference between a 3-day straddle and a 1-year straddle) then time has increased by 2 orders of magnitude, but the straddle will only increase by 1. A 3-day straddle that could be $2 is probably typical for a name that has a 1-year straddle around $20.

Y is increasing by 1 order of magnitude for a 2 order magnitude increase in X because the exponent of the power scaling is 1/2.

To harp on it from another angle, when you take the log of a value you reducing its interpretation to what order of magnitude it resides.

Log(100) = 2

Log(1,000,000) = 6

So when you take the log-log transformation of a power function…

Log(y) = .5 Log(x)  
  
… the exponent becomes the slope of a line that can be interpreted as:

order of magnitude in Y = .5 \* order of magnitude in X

So if X increases 4 orders of magnitude, Y increase 2 order of magnitude.

If the exponent was 3/4 like it is in Kleiber’s law, then a 4 order of magnitude increase in X gets us 3 orders of magnitude increase in Y.

Despite the exponent being .75 instead of .50, it means a whole extra order of magnitude. If options scaled by time^(3/4) instead of time^(1/2) it has a massive difference in prices! This is why a hurst exponent of .5 is vastly different than .6

We are used to linear functions because we practice them a zillion times a day without thinking of it. The price in the grocery store is per pound not pound-squared.

Exponents trip us up.

When we were in Europe this summer walking past a realtor’s window you’d see a 500 square meter villa for €1.5mm. I’d ask my kid what’s the price per square foot knowing full well his first guess was going to be €1k per square foot.

[You may want to pause here to consider what hint you’d give so he’d realize the mistake without just giving him the answer.]

It’s not till I told him to imagine that the house is 50 meters by 10 meters that he realized that 500 square meters needs to be multiplied by 3 twice (so 32) to get to square feet.

This book was an invitation to practice exponent interpretation. Power functions, exponential functions, and logs feel just as important as linear functions and basic multiply and divide operations but the intuition is so much more taxing because we don’t get as many opportunities to practice.

(It’s a bit ironic that many of the people who read moontower would also be the first to say “speak for yourself, I do exponents in my sleep” which I totally respect. In fact, thank you for reading me despite my apparent innumeracy.)

I’ll follow-up this post with a Part 2 where we:

1. compile lots of exponential machinery
2. talk about self-learning these days with a goal of becoming far more proficient at math interpretation by addressing our gaps.

Til then, you know the drill…

Stay groovy

☮️
