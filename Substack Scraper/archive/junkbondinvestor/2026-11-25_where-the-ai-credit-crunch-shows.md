---
title: "Where the AI Credit Crunch Shows Up First"
subtitle: "An interview on mid-market neocloud financing, rising deposits and the GPU rental rates lenders are counting on"
authors: "junkbondinvestor"
publication: "junkbondinvestor"
date: "2026-11-25T13:22:04.158Z"
url: "https://www.junkbondinvestor.com/p/where-the-ai-credit-crunch-shows"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 3354
---

# Where the AI Credit Crunch Shows Up First

*An interview on mid-market neocloud financing, rising deposits and the GPU rental rates lenders are counting on*

This week, I have a special feature with Stanley Lee, Chief Product Officer at [Liquid Compute](https://liquidcompute.com/), which runs a marketplace for GPU capacity and an index that tracks GPU rental prices.

Most of the debate about AI financing in credit has focused on the top of the market, the hyperscalers issuing IG bonds and the largest neoclouds with public debt. Below them sit roughly 250 smaller operators that own about $19bn of GPUs. They finance them 1 or 2 clusters at a time with customer deposits and private credit loans, and their customers are mostly venture-backed AI companies. Neither the operators nor their customers can tap public markets, which makes this the part of the market where tighter funding shows up first.

According to Stanley, demand for compute is holding up, but financing isn’t. Loans that priced at 10-13% 2 months ago are pricing at 15-18% now, if they get done at all, and lenders are advancing less against the hardware. Operators that can’t put in their own equity are struggling to close deals, and some are turning to short-term rescue financing.

The point I’d stress for lenders is about GPU rental rates, which are often cited as proof that AI demand is fine. Part of the strength in those rates comes from buyers paying more because they can’t fund a deposit. Lenders are also leaning on those same rates when they assume they can take back the GPUs and re-let them if an operator fails. If financing stress is helping hold rental rates up, those recoveries are less solid than they look. There have not yet been any repossessions or re-lets at scale, so that assumption hasn’t been tested.

Below is our conversation, lightly edited for clarity and flow.

---

JunkBondInvestor is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

---

## The landscape

#### 1. How would you describe the mid-market neocloud space today? Roughly how many operators, how big, and how are they typically financed?

The mid-market neocloud space includes a long tail of operators below the biggest, well-known names. They serve buyers and run anywhere from one cluster to several thousand GPUs. Their customers include large inference platforms and AI startups of many shapes and sizes on 1 to 3 year contracts.

Most of the middle market finances its clusters 1 or 2 at a time. The typical stack is a 20-30% customer prepayment, a thin (or sometimes no) piece of sponsor equity to further lower LTV, and then a senior term loan or equipment lease from asset-backed lenders and private credit for the remainder. That last piece usually funds on delivery of equipment. It goes without saying, but none of these operators have access to public markets given their size, scale and offtake profile, despite financing the same hardware that the largest operators run.

[![](images/102206837af1f1b7.png)](images/d8fb153831d400f5.png)

The true count of mid-market neoclouds is ambiguous, but I would estimate it at roughly ~250 operators, each running around 1,000 GPUs on average. Finger in the air, that comes out to some $19bn of hardware and ~$5bn a year of rental revenue, or about 1/5th of the roughly $25bn of neocloud revenue estimated for 2026.

#### 2. Where are you seeing the most stress, and what’s driving it?

In the middle market, quite frankly everywhere in the capital structure. It has been well documented that usage and demand are completely fine. The stress is unequivocally in financing at the moment, specifically on the credit side, with all of the compute buyers still raising VC rounds every few months. Rental rates on all 3 Nvidia generations on our Liquid Compute Index remain robust, as you can see below. What’s hard to find is capital at multiple stages of these deals.

[![](images/6b16d9e0384ccea2.png)](images/c7294f7eec73beca.png)

This starts even before delivery. Suppliers need cash before shipping equipment, and most term lenders fund at delivery, so there is a need for working capital or bridge financing. Not only are these bridges becoming scarce, but the takeout capital behind them (the term loan) is also getting scarcer and more expensive. Term loans for offtakers that cleared in the 10-13% context just 2 months ago are clearing at 15-18% now, if at all, and require lower advance rates.

The issue is that most mid-market neoclouds have been using their customer deposits to lower the LTV of these projects without putting in their own equity. Many of these startup neoclouds don’t have the equity capital. With lenders requiring lower advance rates, there is limited ability to push more of the financing burden onto mid-market customers. That’s because customers in the middle market, unlike CoreWeave’s IG-rated customers, rely on expensive and limited venture equity for their prepayments.

The solution will be these mid-market neoclouds putting in their own equity to lower advance rates and get financings across the line. The neoclouds that are well-capitalized enough to do this will succeed, and those that are not will struggle. To put it simply, in mid-market neoclouds, access to equity increasingly means access to debt.

This is squeezing the inference company buyers too. They are routinely being asked for higher and higher prepayments so their neoclouds can get financed, while rental rates are still going up and contracts are getting pricier. All of this is happening against a backdrop of growing questions about Nvidia’s ongoing support for operators.

---

## Pricing and prepayments

#### 3. Rental prices and prepayments are moving higher. What’s behind that, and who benefits versus gets squeezed?

Both spot and contract prices are going higher, but one of the key drivers is commonly misunderstood. Part of what drives prices is demand, and that is unequivocally true. But an important piece people miss is that these prices also bake in the buyer’s cost of capital.

Look at who pays spot. A lot of small and midsize AI companies pay about $7.50 an hour on demand for a B300 because they have no alternative. Either they can’t get a long contract, because the neocloud can no longer get financed with them as the offtaker, or they can’t fund the deposit a long contract requires.

You can see it across the whole curve. The same chip might rent for roughly $4.00 on a 3-year contract, $5.15 on 2 years, $6.50 on 1 year and $7.20 monthly. The embedded cost of capital is even more pronounced when you hold the term constant. Just in the past week, we have seen multiple instances where the same 3-year contract trades at either $4.30 with a 30% deposit or $5.50+ with no down payment. So a meaningful part of what looks like a high price is a function of cost of capital. Hardware costs are also rising, which plays a well-documented part.

Prepayments are rising for a different reason. Higher deposits are essentially moving the cost of capital from operators to buyers. Every dollar a customer puts up front is a dollar the lender doesn’t have to advance, so loan-to-value comes down and the deal becomes financeable. CoreWeave is doing the same thing at the top of the market, asking IG customers for more up front and getting rewarded for it. In the middle market, it is less a choice than a condition of getting the loan at all. Most of the inference buyers I talk to were putting no money down a little over a year ago, 20% earlier this year, and are now being asked for 40-50%.

Well-capitalized buyers with cash or a cheaper cost of capital benefit, because they can take the low end of the curve. So do operators with real equity to contribute to these deals, or the ability to raise more. The squeeze is on venture-backed buyers who have to pay spot or pay up to avoid the deposit, and on thinly capitalized operators whose customers can’t fund one and who don’t have their own equity to push deals across the line. The gap between what larger operators and mid-market operators can charge and collect up front is wide and actively widening, and it comes down to credit more than price.

#### 4. How thin is the spot market, and what would it take for rates to break?

Fairly thin, although not as thin as the largest operators’ numbers would imply, since they sell almost everything (mid to high 90s percent) on multi-year contracts. Spot is still very much the minority of traded capacity, even in the middle market. Keep in mind that the buyers of spot are often the ones who can’t get a long contract or fund a large deposit, so spot clears at the margin.

This resembles other commodity markets. In oil, natural gas and iron ore, for example, most of the volume trades on term contracts, while smaller spot markets show the marginal price.

A number of things could cause rates to break. Any supply shock, whether from older contracts rolling off, delayed capacity hitting the market, or capacity being redirected by legislation and export rules, would move spot prices. On the other side, credit and the difficulty of getting capacity financed could keep new capacity from coming online at all. Who is building most aggressively matters, and so does their cost of capital. Take SpaceX. If it is the marginal supplier of compute next year and also has the cheapest cost of capital (it issued bonds at an 8.5% yield), that could weigh on spot pricing. Demand-side liquidity matters as well. If venture funding slows to the point where compute buyers can’t keep bidding, that would also put downward pressure on rates.

---

## Credit

#### 5. Where is middle market GPU credit clearing today on rates, advance rates and tenor, and how has that changed over the past year?

These deals are bespoke but increasingly standardizing. We recently formed a syndicate with 2 private credit firms, K8 and Unity, to work on syndicating and standardizing middle-market GPU loans as much as we can. Below is where we are seeing various credit structures clear in the middle market. All of these have moved ~200-300bps wider in the last 2 months, following public credit.

[![](images/4c84e9ce35c909da.png)](images/c9a9786646117917.png)

#### 6. How are lenders underwriting differently now, particularly operator versus offtaker credit?

This has changed drastically over the past year. Even 6 months ago, lenders were mostly underwriting the offtaker and its creditworthiness, along with the economics of the contract. If the customer was good and the DSCR was ~1.25-1.3x, distinguishing between operators was not a large factor at all.

In the past several months, operators have arguably come to be underwritten more than offtakers, because lenders have already diligenced the same few offtakers that keep showing up over and over again. Take-or-pay agreements are only as good as the customer’s payment, and the customer only has to pay if the operator maintains uptime and honors its SLAs. More and more in my conversations with lenders I hear something along the lines of, “Yeah, I know this offtaker, inference company XYZ, I’ve already written loans with them as the offtaker this year. Tell me about the neocloud. Who are they, how experienced are they, and how do I know they can deliver and run the cluster?”

There is still a heavy amount of offtaker underwriting that goes into this, particularly as the ecosystem evolves so fast and new players come in. The biggest variables there are capitalization (how much has been raised and how recently) and quality of revenue. The closer you get to compute purchases being funded by revenue rather than by the last venture round, the more bankable you become.

[![](images/c2668396136c64a1.png)](images/e0108a39e7270c7b.png)

#### 7. What do the rescue and bridge financings you’re seeing look like?

As the ecosystem gets increasingly stressed, there is a specific situation that is getting more common by the week. A neocloud signs a customer, uses that customer’s prepayment to pay the hardware deposit, and the balance is due on a fixed date with no takeout yet. Whether it knows it or not, the neocloud is essentially short a private credit loan at whatever the market rate turns out to be. Over the summer that was ~12-13%.

Takeout is hard to come by, the drop-dead date from the OEM approaches, and the capital is needed in short order. Bridge lenders step in and pay the supplier directly, take a lien on the purchase orders, deposits, hardware and customer contracts, and get repaid with takeout capital in 3-6 months. Returns in this situation are high because, quite frankly, capital is scarce, the clock is short, and there are so many financing opportunities. The more stressed the deal, the tighter the cash controls and the more real the path to owning the equipment.

Those are the more stressed deals. Others have takeout financing lined up and just need the bridge. Same structure, just a lower yield, because having takeout in place massively de-risks the financing.

#### 8. When an operator can’t refinance, how does that tend to play out? How much of the value sits in the GPUs versus the contracts?

There are a few different outcomes. First, lenders could agree to extend at a higher price. Second, the purchase order or cluster gets sold to a better-capitalized operator or to opportunistic investors. In just the past 2 weeks, 5 different people have approached me asking to see these opportunities so they can bid, ranging from better-capitalized neoclouds to hedge funds and financial institutions. Third, and most likely, the lender takes ownership of the hardware and uses a remarketing agent to run and re-let the capacity.

Today, most of the value sits in the GPUs because rental rates support them. It is often more profitable for a lender to re-let defaulted capacity at new market rates than to keep it at the rate in the original offtake contract, which is why this opportunity is so compelling to distressed and opportunistic credit.

#### 9. When an operator defaults, what needs to be in the documents for a lender to actually take and re-let the capacity, and how often is that missing today?

A lien on the hardware is the bare minimum, and every deal has one. Beyond that, GPU clusters only have value while they sit in a data center, serve a paying customer and have someone operating the machines, so there are several more documents lenders need to look out for.

1. **Control of the borrower.** This usually takes the form of a pledge of the equity of the SPV that holds the hardware and contracts, which makes it easy for a lender to take control if necessary without anything being transferred.
2. **The customer (offtaker) contract.** It has to be assignable to the lender or a successor operator without fresh consent, and it should not terminate just because the operator is insolvent. Ideally, the customer signs a direct agreement acknowledging the lender and agreeing to keep paying. The flip side, which is equally important, protects the offtaker. This is a non-disturbance agreement signed by the lender, which means that if the lender steps in, it will keep serving the customer under the same contract as long as the customer keeps paying.
3. **Use of the data center.** The hardware in these deals often sits in someone else’s building, since many middle market neoclouds don’t own the data centers they use. Lenders need step-in rights to the colocation and power agreements, access to the site itself, and subordination of the landlord’s own liens.
4. **Operation of the equipment.** Everything above can be worked out and still be useless if there is no one to keep the machines on and running. That is why a named backup servicer or operator is so important. It should be named at closing, with access credentials and network configurations held in escrow and software licenses and warranties that transfer.
5. **Handling of customer prepayments.** The documents should clearly state whether the customer’s prepayment credits survive a step-in.

In the middle market today, there is limited but growing standardization. Every deal has hardware liens and most have contract assignability. The rest is case by case, with vital protections missing in many deals. There also have not yet been any actual repossessions or re-lets of fleets at scale.

---

## The Opportunity

#### 10. Where do you see the best opportunities for credit and distressed investors?

I think the pre-delivery bridge financings are incredibly compelling for opportunistic credit, particularly with others leaning out of the GPU financing market. You are senior, secured on brand-new hardware at a discount to cost, and there is already a customer contract signed. These are 3-6 month facilities. The bridges with takeout capital in place are interesting in the 9-14% flat context, but I think the more stressed bridges with no takeout in place are even more compelling. Those are 1.1x minimum MOIC structures over a maximum of 6 months. For the lender, there are 2 outcomes. You either make your 10+ points or you take the hardware at a discount to cost (60% usually), and that hardware can be remarketed at higher rates within days. We see a steady flow of these every week, and I expect to see more.

The second is senior term debt with signed offtakers for contracted clusters. The same loans that were pricing at 10-13% with a 70% advance rate are now pricing at 15-18% with a lower advance rate. They are longer duration than the bridges, usually 3-3.5 years and fully amortizing, but a lot of the investors we speak with prefer the duration.

#### 11. Is there anything you think the public market is missing about this space?

There are 3 general misconceptions I find myself running into fairly regularly.

1. **First**, the recent rallies in the large operators after Nvidia’s and CoreWeave’s earnings are a bad sign for the middle market over the medium term, not a good one. CoreWeave was explicitly rewarded by public markets for going back up market to IG offtakers and charging higher prepayments. Nvidia’s results were very strong, but its support for smaller operators is expected to decrease rather than increase. Everything from capital to chips to the best customers is beginning to concentrate at the top, and that puts the middle market in a more precarious spot, which is why we keep seeing these financing opportunities.
2. **Second**, spot compute is as much a measure of the buyer’s cost of capital as it is a sign of demand.
3. **Third**, over the longer horizon we are all investing on, residual value will be a function of demand for re-let capacity. That will depend on the cost of capital and on growing evidence that AI productivity is bleeding into the overall economy, so customers can fund compute from revenue rather than equity. Anthropic, for example, has made that jump over the past year, going from compute contracts at 250% of revenue a year ago to 50% today.

For anyone in the tech and Silicon Valley ecosystem reading this, I continue to stress that this is not a purely bearish story. Buildouts have always had credit cycles, and this is the first one in this new asset class. As the economic growth from this technology continues to materialize and more buyers can finance compute purchases out of revenue, the financial infrastructure to support the asset class will be there.

For those on the opportunistic credit side, this is when the interesting opportunities with the right structuring start to surface, and when most of the market leans out, borrowers increasingly become price takers.

---

*Stanley Lee is Chief Product Officer at [Liquid Compute](https://liquidcompute.com/). Before joining Liquid Compute earlier this year, he spent 5 years trading HY bonds and CDS at Barclays and then worked on the buyside, most recently trading HY and distressed credit at Point72. He recently joined Bloomberg’s Odd Lots to discuss [AI’s credit crunch moment](https://www.bloomberg.com/news/audio/2026-11-19/odd-lots-ai-s-credit-crunch-moment-podcast). Liquid Compute’s GPU Offtaker Credit Map, which will be updated before year end, can be found [here](https://liquidcompute.com/insights/gpu-offtaker-credit-map).*
