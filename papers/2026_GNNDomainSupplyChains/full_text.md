# Full Text: The value of demand reports and substitution in inventory control

> Extracted from `gnn-domain-supply-chains.pdf`

---

## Page 1

The value of demand reports and
substitution in inventory control
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247896

## Page 2

1
Factory order amplification
Figure 1: Factory orders were most variable relative to demand under the adaptive forecast.

## Page 3

2
Evaluated inventory costs
Figure 2: Base stock incurred the lowest cost alongside a lower immediate fill rate.
2

## Page 4

3
Immediate retailer fill
Figure 3: The belief policies filled nearly all customer units within their request week.
3

## Page 5

4
Peak retailer backlog
Figure 4: The largest retailer deficits by week were higher under base stock.
4

## Page 6

Contents
1
Factory order amplification
1
2
Evaluated inventory costs
2
3
Immediate retailer fill
3
4
Peak retailer backlog
4
5
Abstract
7
6
Introduction
7
6.1
Report freshness and physical flexibility under supply constraints . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
8
7.1
World and release clocks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Ledger and intervention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Policies and estimands . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Earlier fixed-coverage purchase experiment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8
Results
9
8.1
Stochastic chain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Earlier controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Interpretation of the original control
10
10 Two linked experiments
11
10.1 Buying demand information before the order cutoff . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Perishable stocking with a flexible substitute
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
11 Independent validation
14
11.1 Study I. Report timing against the replenishment clock
. . . . . . . . . . . . . . . . . . . . . . . . . .
14
11.2 Study II. Expiry and substitution in replenishment . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
12 Prospective replication and sensitivity
15
12.1 Report timing against the replenishment clock
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
12.2 Expiry and substitution in replenishment
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13 Exploratory sensitivity of the comparisons
16
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.2 Order cost saved . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.3 Waste and shortage cost saved
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.6 Locating the point where information loses value . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
14 Reproduction and interpretation
18
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
14.4 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
5

## Page 7

14.5 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.6 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.7 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6

## Page 8

5
Abstract
A forecast can change an order only while a useful delivery remains possible. A substitute can avert a lost sale only
while suitable stock remains. We tested these constraints in two synthetic inventory models using a preregistered
replication of 512 fresh paired worlds per study. Under stress both policy comparisons tied on every world, and their
recorded outputs also coincided. Shortening the delivery lead time in the timing model and raising acceptance of
substitutes in the perishable inventory model preserved the ties. In the mechanism setting, waiting for information
lost more often than it won despite a small positive estimate of mean cost saving. The two scoring summaries answer
different operational questions. The observed ties constrain explanations based on a single parameter and leave
combinations of delivery slack, stock and capacity to be tested.
6
Introduction
A burst of replenishment orders can reflect retail demand, stock rebuilding, or a delayed response to a previous
shortage.
These signals are endogenous once each desk chooses an order based on its recent queue and stock.
The bullwhip literature identifies demand-signal processing, batching, rationing and price variation as sources of
upstream amplification [Lee et al., 1997]. Distribution-game experiments examined ordering behavior and information
availability under delays [Sterman, 1989, Croson and Donohue, 2006]. Controlled numerical agents make it possible
to replay the same customer shocks while changing ordering rules [Xiao, 2009].
Forecast changes, replenishment delays and demand sharing can all affect upstream order volatility [Chen et al., 2000].
The previous deterministic lead-time experiment fixes inventory-position coverage and separates changes in receipts
from changes in ordering. Here the chain faces random stocking opportunities as well as demand variation. The
study asks when downstream demand information is worth buying, compared first with a periodic policy at equal
fees and then with no-report rules under the same physical conditions. The retail report has a known generation
time. A demand filter uses that timestamp even though payment and release occur later.
The primary comparison uses a single service-adjusted cost at a common price. We inspect immediate fulfillment and
recovery of the hidden demand regime separately. This design distinguishes a controller that forecasts the demand
regime well from one that serves customers well while moving goods through four separate queues.
6.1
Report freshness and physical flexibility under supply constraints
The bullwhip literature describes demand-signal processing as a source of upstream amplification [Lee et al., 1997],
and work on simple supply chains links forecasting, information, and lead times to order variance [Chen et al., 2000].
The report-timing study holds the stocking action fixed in form and shifts the snapshot toward the last feasible order.
Its mean gain in the mechanism condition reverses the development comparison, and the stresses yield a tie. A newer
snapshot may more closely track the demand state or simply be available in fewer actionable situations. The result
does not identify which effect dominates across real operational calendars.
The stocking study addresses a different source of resilience. A flexible product can substitute for a preferred product,
but overstock can expire and customers may refuse the substitute. The paired proposal helps under the mechanism
setting and ties in the other reported settings. The gain could reflect improved service through substitution or the
model’s specific joint stocking heuristic and expiry accounting. A discriminating experiment would vary report age
and release independently of supplier delays in a controlled replay, then cross expiry pressure with a randomized offer
of substitution at fixed stock. Recording fill rates, refusals, leftovers, and actual order times would identify whether
either mechanism improves service through better forecasts or through a larger set of feasible ways to fulfill demand.
6.2
Two questions for independent validation
Does buying a report at the latest actionable snapshot reduce stock imbalance? Can stocking a flexible substitute
reduce lost sales without increasing expiry costs? Each question has its own observation process, score, recovery
endpoint and independent generator. The original control provides a separate point of reference.
7

## Page 9

7
Methods
7.1
World and release clocks
A 36-week chain connects retailer, wholesaler, distributor and factory. Each starts with 12 shelf units, zero backlog
and zero outstanding orders. Retail state 𝐷𝑡follows a two-state Markov chain, started low before the first week,
and retail arrivals are binomial draws with nine trials and probability 0.28 or 0.70 given the state. Development
transition probabilities for entering or remaining high are 0.15 and 0.84. The held-out generator uses 0.24 and 0.78,
lower capacity, and more frequent two-week transit. The filters keep the development law. Independent address-
keyed draws fix potential capacity and transit by lane and week so that changes in past actions cannot advance an
exogenous random stream.
Each week receipts enter stock first. Orders from the previous week enter the supply queue. Each desk fills the
oldest requirement first up to stock and the week’s lane capacity, and dispatch goes into one- or two-week transit.
Customer sales leave the chain and external production enters it. The replenishment order is placed after fulfillment.
A paid report requested at 𝑡records whether customer demand at 𝑡−2 reached five units and becomes available at
𝑡+ 1. Only the retailer sees original demand. Each upstream desk sees its local orders and released reports. The
binomial law provides report likelihood 𝐿𝑧(𝐷𝑠) at the recorded week 𝑠.
𝑏+
𝑠(𝑑) =
𝑏−
𝑠(𝑑)𝐿𝑧(𝑑)
∑𝑒𝑏−𝑠(𝑒)𝐿𝑧(𝑒),
𝑏𝑡= 𝑏+
𝑠𝑃𝑡−𝑠.
(1)
A downstream order affects the EWMA and can trigger a purchase. It never enters the retail report likelihood in
eq. 1. Report availability fixes when the belief can change.
7.2
Ledger and intervention
Definition 1 (Inventory position). Shelf stock 𝑆plus inbound commitments 𝐶minus outbound backlog 𝐵is the
inventory position. Commitments partition into requests awaiting transmission, orders queued at the supplier, and
physical goods in transit.
Using Definition 1, if receipts are 𝑅, fill is 𝐹, new downstream requests are 𝐷, local orders are 𝑄, and supplier-
confirmed cancellations are 𝐾, the signed ledger increments by 𝑄−𝐾−𝐷.
(𝑆+ 𝑅−𝐹) + (𝐶−𝑅+ 𝑄−𝐾) −(𝐵+ 𝐷−𝐹) = (𝑆+ 𝐶−𝐵) + 𝑄−𝐾−𝐷.
(2)
Proposition 1 (Receipt and fulfillment invariance under fixed obligations). If initial positions, downstream
request streams, cancellation streams and order-up-to targets agree, physical receipt and fulfillment timing cancel
from the position recursion and orders agree by induction. A controller using receipt-dependent targets need not
satisfy the premise.
The Lean file proves eq. 2 and commitment balance across the three disjoint ledger components. The simulation uses
firm orders (𝐾= 0) and checks both per-stage commitment balances and global material conservation on every tick.
Capacity and transit may change physical service at the same position.
7.3
Policies and estimands
All rules cap replenishment at ten items per week. Base stock targets a position of 16. The bounded EWMA uses
weight 0.28 with forecasts clipped to [1, 8], and targets four plus 2.65 times its local forecast. Upstream report policies
blend 45% of that local forecast with 55% of the filtered retail mean before setting the target. The periodic arm buys
every fourth eligible week. The adaptive arm buys when the high-state probability lies in [0.27, 0.73] and the new
order departs from the previous EWMA by at least two units. Both policies cap purchases at eight per upstream
desk and exclude reports that would arrive after the horizon.
𝐽= 0.24 ∑
𝑡,𝑖
𝑆𝑡𝑖+ 2 ∑
𝑡
𝐵𝑡,0 + 0.65 ∑
𝑡,𝑖>0
𝐵𝑡𝑖+ 1.75 𝑁miss + 𝑁buy.
(3)
8

## Page 10

Immediate misses count demand not filled in its request week. Recovery of demand state is measured by a Brier
loss on upstream probabilities. We use 64 development worlds and 128 separately seeded held-out worlds, with one
paired contrast per entire chain. Standard errors use the sample variation of the differences across chains.
7.4
Earlier fixed-coverage purchase experiment
Proposition 2 (Equal fees across purchase phases). For phase 𝑝in {0, 1, 2, 3}, purchases occur in week 5+𝑝+4𝑏
for block index 0 ≤𝑏< 12. Each phase gives 12 distinct purchase weeks, all allowing delivery by week 53. The
three upstream desks pay for 36 reports under every phase, so the observed difference in total cost between two paid
phases equals the difference in their operating costs.
7.5
Independent simulation protocol
The validation protocol separates the aims, data-generating mechanisms, estimands, methods and performance mea-
sures [Morris et al., 2019]. A second implementation draws each world. Both policies receive the same admissible
observations. A second evaluator reconstructs charges and recovery from the realized decisions. The experiment
shares model assumptions and policy definitions with the earlier study.
Let 𝑔𝑖𝑐be the score gain for world 𝑖in condition 𝑐, oriented so a benefit is positive. Each label is reused across the
mechanism and stress conditions. The unit of uncertainty is the paired world. For 𝑛= 512 we estimate the change
in effect and its Monte Carlo variance by
𝑑𝑖= 𝑔𝑖,𝑆−𝑔𝑖,𝑀,̂
Δ = 1
𝑛
𝑛
∑
𝑖=1
𝑑𝑖,̂
Var(̂Δ) = ∑
𝑛
𝑖=1(𝑑𝑖−̂ Δ)2
𝑛(𝑛−1)
.
(4)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
Stochastic chain
Adaptive buying lowers mean cost from 871.44 to 863.99 in development and from 1049.11 to 1042.12 on held-out
chains. The paired adaptive-minus-periodic effects are −7.45 credits (standard error 3.43) and −6.99 credits (standard
error 2.82), respectively. Both rules average exactly 24 purchases per chain in both sets. On held-out chains they fill
76.85 and 76.90 customer items immediately, respectively. The contrast therefore measures rearranging purchases
under this high-utilization budget, with a small change in average service.
Base stock averages 503.02 credits and 108.27 immediate units on held-out chains. EWMA averages 1195.09 credits
and 69.68 immediate units. Thus the adaptive report timing improves the matched reporting rule while the simpler
control yields the best service and cost in this fixture. The held-out high-state Brier losses are 0.25227 for periodic
and 0.24979 for adaptive reporting, a paired difference of −0.00248 (standard error 0.00149). Selective reporting is
only one component of the replenishment decision.
The receipt microcase starts at position 8+7−3 = 12. Four receipts leave 12+3−3 = 12. A separate observed-state
microcase reweights a fair prior by high and low likelihoods 0.75 and 0.25, then predicts the current week after one
transition to yield a high-state probability of 0.65.
8.2
Earlier controls
The original deterministic and matched demand fixtures provide controls for amplification and inventory-position
effects. In that earlier study, free reports still added a mean 147.5 credits under the observed purchase schedule. The
next figure uses the same recorded decisions at several prices.
9

## Page 11

Figure 5: The observed reporting schedule costs more on average even at a zero report price.
When target coverage and message clocks were fixed, varying the physical lead time changed fill and costs while
preserving orders in the earlier fixture, as predicted by Proposition 1. The stochastic chain adds separate capacity
and demand shocks to this baseline.
Figure 6: Mean report-access minus masked-report cost at fixed target coverage. Each difference pairs identical
customer demand. Positive values favor masking.
9
Interpretation of the original control
The adaptive-versus-periodic comparison isolates timing among reporting policies with similar fulfillment and equal
purchase counts. The much better outcomes of base stock change the operational interpretation. A more timely
report does not guarantee that an estimate blended into a local policy produces a good upstream replenishment target.
Immediate fulfillment and a transparent component breakdown are necessary to interpret any credit advantage. The
current Brier loss evaluates only the inferred high-demand regime.
The position proof assumes consistent counting of commitments and the same target and requirement paths when
comparing order sequences. Real supply chains may forecast from observed delivery delays, revise promises, substitute
10

## Page 12

across stock-keeping units, expedite orders, or cancel from multiple queues. The stochastic fixture has one item,
calibrated threshold emissions and synthetic credits. Capacity and demand shifts occur together in the held-out
scenario, so the observed difference cannot attribute sensitivity to one shift alone.
An empirical validation would log generation, receipt and publication times for retail demand, replenishment requests
and status changes before reconstructing each desk’s information set. A split by facility and future calendar period
should freeze forecast and control settings and check ledger closure independently.
Where purchase timing can
be randomized within a budget, compare matched-cost schedules prospectively using fill, backlog age and physical
inventory as separate outcomes. Calibrate the fee, holding and service weights from the corresponding units before
using the credit objective for a real replenishment decision.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Buying demand information before the order cutoff
A paid demand report is useful only when the replenishment decision can still act on it. This experiment isolates
the timing constraint in a single commitment with a physical lead time. Demand at the service deadline follows a
two-state Markov process with symmetric transitions. A report is a noisy snapshot of the regime at purchase. It is
released after a separate reporting lag. The buyer may place a low or high replenishment order at the last feasible
clock. A late order cannot fill deadline demand. Both arms choose whether to pay for one report using its forecast
reduction in expected inventory loss before the signal is observed.
Pr(𝐻𝐷= 1 ∣𝑅𝑠= 𝑟) = 1
2 + (2𝑟−1)(𝑎−1
2)(2𝜌−1)𝐷−𝑠
(5)
Here 𝑎is report accuracy, 𝜌is regime persistence, and 𝐷−𝑠is the age of a snapshot at service. The opening arm
can buy at clock zero. The deadline arm can buy at the latest snapshot whose release is still actionable. Both see
only purchased, released reports when ordering, and estimate the terminal demand regime using the same known
law. Their loss combines holding cost, shortage cost, and the report fee. The recovery diagnostic counts the physical
inventory mismatch at the deadline.
We compare paired demand paths and potential report errors under a development lead time, a shorter lead time
that opens space for fresher snapshots, and a stress setting in which report and material delays consume the purchase
window. The latest usable report should have greater forecast value under positive persistence, conditional on its
arriving in time. Purchase fees and asymmetric costs can leave both arms with the same optimal stock order or make
both decline a purchase. The single commitment removes upstream behavioral feedback, so the result does not identify
a network-wide inventory effect. A field study would timestamp report orders, release, replenishment commitment,
receipt and actual demand, then preregister a randomized purchase-timing comparison across comparable order
cycles. [Lee et al., 1997]
10.1.1
Paired estimates
The comparator is opening report. The proposed rule is deadline report. The score measures inventory and report
cost per replenishment episode, with lower scores preferred.
The difference subtracts the comparator from the
proposed rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
8.125
8.969
0.8438
2.21
0
Mechanism
128
9.219
8.031
-1.188
1.467
0
Stress
128
9.688
9.688
0
0
128
11

## Page 13

All realized scores coincide under stress. The proposed rule improves the score in 0 stress worlds and worsens it in
0. Stored decision records differ in 0 worlds. The recovery measure is defined as follows. Absolute unit mismatch at
the service deadline. Its stress means are 4.844 for the comparator and 4.844 for the proposal.
One stockkeeping item, one ordering deadline and known regime persistence omit multi-echelon feedback.
10.2
Perishable stocking with a flexible substitute
When customers accept a substitute, shared capacity can make one product more valuable than its own sales forecast
suggests. This experiment compares a substitution-aware order with a model that treats the products independently
while observing the same realized shelf inventory. A shop opens with two products and fresh units arrive before
demand. Stock from the prior day expires at closing after first-in-first-out consumption. New unsold units can carry
over for one day. One product can substitute for the other’s unfilled requests after its own customers are served. The
environment draws daily demand spikes and a day-level acceptance condition independently.
𝑆= 𝐴min{(𝐷1 −𝐼1)+, (𝐼2 −𝐷2)+}
(6)
Here (A) indicates acceptance, (D_i) is requested demand, and (I_i) is available opening stock following the replen-
ishment. Accepted substitutions reduce both preferred-product shortages and leftover substitute stock by (S). Both
policies choose integer orders under the same shelf capacity and minimize expected one-day cost. Both assign costs
to unmet requests, purchases, expiring stock, and fresh carryover. On the last day, fresh leftovers incur disposal cost.
The substitution-aware rule includes the acceptance probability in its forecasts. The comparison rule assumes zero
substitution in its forecasts while the simulated consumers retain the same substitution behavior across arms.
We pair shops by demand and acceptance draws. The mechanism setting has substantial substitution acceptance,
while the stress condition makes substitution less reliable and couples that change with tighter shelf capacity, more
demand spikes and higher disposal cost. The expected benefit is therefore conditional on the spare substitute stock
remaining available after native demand. We report cost and the number of requests left unserved after substitution.
A field comparison would obtain opening inventory and expiration age by unit, attempted purchases by preferred
item, accepted substitutions and disposals, then freeze forecast laws on previous stores before testing matched
replenishment cycles. Because the policy uses a single-day objective, it can sacrifice future service for lower current
expected cost.
10.2.1
Paired estimates
The comparator is separate stock. The proposed rule is substitution stock. The score measures total cost per shop
episode, including ordering and carrying charges, with lower scores preferred. The difference subtracts the comparator
from the proposed rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
72.53
72.53
0
0
64
Mechanism
128
75.18
61.28
-13.9
1.568
0
Stress
128
72.09
72.09
0
0
128
All realized scores coincide under stress. The proposed rule improves the score in 0 stress worlds and worsens it in
0. Stored decision records differ in 0 worlds. The recovery measure is defined as follows. Units left unserved after
actual substitution. Its stress means are 7.125 for the comparator and 7.125 for the proposal.
Zero replenishment lead time and an exogenous all-or-none substitution event omit customer learning.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
12

## Page 14

Figure 7: Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard
errors either side of each mean. Panels use different units.
10.4
How the advantage changes under stress
A score improvement counts as a win. We estimate the chance of a decisive pair and, conditional on a difference,
the chance of a win. Both probabilities have independent symmetric beta priors with half-unit shapes. The table
gives the posterior predictive probability of a win in a fresh simulation under each setting. When every pair ties, the
conditional win probability stays at its prior.
For the magnitude comparison we orient each score difference 𝑔so positive favors the proposal. We keep the same
seed label 𝑖across the two settings and calculate
𝑠𝑖= 𝑔𝑖,stress −𝑔𝑖,mechanism.
(7)
Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the
mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights
and cannot capture outcomes absent from the simulations.
Study
Mechanism
Stress
Shift
SD
Reports
0.3436
0.001938
−1.188
1.456
Substitution
0.7761
0.001938
−13.9
1.556
Both stress comparisons tie throughout. The first experiment loses its actionable timing window. In the second,
lower substitution acceptance and more spikes leave the tested order rules with identical scores. The latter finding
concerns these arms and costs only. Logs of unmet demand and refused substitutions would help distinguish genuine
agreement from sales censored at stockout.
13

## Page 15

JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
The benefit of a later report vanished at the ordering deadline. Substitution reduced lost sales, but the increase in
terminal waste exceeded the reduction in ordinary expiry. In the following table, study I measures inventory and
report cost and study II measures total shop cost. A positive gain favors the proposed policy. Each row has 512
paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
1.793
0.6997
175
0
337
I ⋅stress
0
0
0
512
0
II ⋅mechanism
11.26
0.8818
370
0
142
II ⋅stress
0
0
0
512
0
11.1
Study I. Report timing against the replenishment clock
Lee, So and Tang connect the value of sharing demand information to serial dependence in demand in a two-level
supply chain [Lee et al., 2000]. Here persistence determines how quickly a report loses predictive value. Pricing
each report and imposing a final ordering time isolate the conditions under which that information can change one
replenishment decision.
The validation generator starts with the demand regime at service and samples earlier states backward. This works
because the symmetric two-state chain starts at stationarity and is reversible. Separately generated report errors are
applied after reconstructing the path. The evaluator prices stock remaining after service, counts requests left unmet
and checks whether each purchased report could arrive before commitment.
A separate calculation conditions on each report value and propagates the distribution of service demand one transi-
tion at a time. Holding persistence at 0.92 and lead time at two slots, the expected saving from the deadline policy
declines from 1.983 to 1.105 cost units as reporting lag increases from one to two slots. The comparison includes
the option to decline purchase. When lead time plus lag equals the service deadline, clock zero is the only available
snapshot. Consequently both arms face the same decision for every signal.
A procurement trial would randomize the timing offer within matched product and supplier groups. Record late
arrivals, declined reports and attempted purchases to distinguish a narrow decision window from low information
quality.
Stress changed the mean gain by -1.793 (paired SE 0.6997). The complete policy outputs differed in 512 mechanism
worlds and 0 stress worlds. The recovery endpoint was absolute unit mismatch at the service deadline. Its proposed-
minus-comparator contrast was -2.07 under the mechanism and 0 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.0004873 to 0.0009728. Both positive estimates come entirely from smoothing. No stress win or loss was observed.
11.2
Study II. Expiry and substitution in replenishment
Bassok, Anupindi and Akella analyze allocation across products with downward substitution in a single selling period
[Bassok et al., 1999].
The simulated shop permits one direction of substitution subject to customer acceptance.
Carrying fresh units into the next day links successive orders, making the distinction between ordinary expiry and
terminal write-off consequential.
The accounting check tracks individual units in arrival order.
Each purchased unit must leave through a sale,
ordinary expiry or disposal at the study horizon. On the original 128 mechanism paths the substitution policy leaves
4.156 fewer requests unmet per shop (paired standard error 0.324), while disposal rises by 0.789 units (0.151). The
distinction between disposal and expiry changes the interpretation. Ordinary expiry falls by 0.602 units but the
terminal write-off increases by 1.391.
14

## Page 16

On the 512 fresh mechanism paths, total disposal rose by 0.9531 units per shop (paired SE 0.07478). Ordinary expiry
fell by 0.5215 units while terminal disposal rose by 1.475. The stopping rule therefore affects the answer to the waste
question.
On the original paths, shortage charges fall by 16.625 cost units and carry charges fall by 1.819. Additional orders
cost 2.967 and disposal costs increase by 1.578. The net saving of 13.898 therefore comes with more terminal stock.
Under the study’s disposal convention the joint objective fails despite the lower total cost. A reachability check
enumerates both demand levels and both acceptance states at every reachable paired inventory. In development and
stress both policies issue the same orders throughout.
A shop trial should measure attempted purchases and accepted substitutions separately, track cohorts beyond the
nominal endpoint and compare terminal disposal with realized salvage. This would test whether the apparent waste
increase survives a rolling horizon.
Stress changed the mean gain by -11.26 (paired SE 0.8818). The complete policy outputs differed in 512 mechanism
worlds and 0 stress worlds. The recovery endpoint was units left unserved after actual substitution. Its proposed-
minus-comparator contrast was -3.594 under the mechanism and 0 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.0004873 to 0.0009728. Both positive estimates come entirely from smoothing. No stress win or loss was observed.
12
Prospective replication and sensitivity
We committed each protocol and the executable scoring rules to the public repository before drawing any labels for
this replication. We used 512 fresh labels per study. Each label defines a matched comparison under the mechanism
and stress settings. A diagnostic run restores one factor in the stress setting to its mechanism value. It shares that
label and contributes no extra independent observation.
The primary estimate is the mean gain under stress. A positive gain favors the proposed policy in the study’s own
units. Write 𝑔𝑖(𝑠) for the signed gain on label 𝑖in setting 𝑠. If 𝑟restores a single factor of the stress setting 𝑠, the
paired sensitivity estimate and its Monte Carlo standard error are
𝑑𝑖= 𝑔𝑖(𝑟) −𝑔𝑖(𝑠),̄
𝑑= 1
𝑛∑
𝑖
𝑑𝑖,
SE(̄𝑑) = √∑𝑖(𝑑𝑖−̄ 𝑑)2
𝑛(𝑛−1)
.
(8)
The effect in eq. 8 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
12.1
Report timing against the replenishment clock
Is replenishment lead time alone suﬀicient to reopen the ordering decision? The diagnostic changes lead from 5 to
2. We measure gain in inventory and report cost per replenishment episode.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.6992 (0.7481)
174
0
338
0
Stress
0 (0)
0
512
0
0
Restored
0 (0)
0
512
0
0
Stress minus mechanism was −0.6992 (0.7481). Restoration minus stress was 0 (0). The recovery endpoint was
absolute unit mismatch at the service deadline. Its stress difference, proposed minus baseline, was 0 (0).
Shortening the lead time left the policy scores tied under stress. The remaining observation lag still limits how late
information can be used. Lead time in isolation fails to explain the earlier advantage of waiting.
Decision boundary. For equal prior odds, a symmetric report on terminal demand and on-time orders restricted
to four or fourteen units, a report costing one unit pays exactly above 64 percent accuracy. This threshold assumes
holding and shortage costs of two and three per unit.
15

## Page 17

12.2
Expiry and substitution in replenishment
Does higher substitution acceptance restore the tradeoff between shortages and disposal? The diagnostic changes
acceptance from 0.18 to 0.8. We measure gain in lost-sales and waste cost per shop episode.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
10.9 (0.849)
347
0
165
0
Stress
0 (0)
0
512
0
0
Restored
0 (0)
0
512
0
0
Stress minus mechanism was −10.9 (0.849). Restoration minus stress was 0 (0). The recovery endpoint was units
left unserved after actual substitution. Its stress difference, proposed minus baseline, was 0 (0).
Raising acceptance alone did not separate the replenishment policies. Capacity, demand and disposal costs remained
at their stressed values. This is a useful negative result for explanations based on substitution willingness alone.
Decision boundary. At fixed demand, fewer lost requests lower total cost only if the shortage saving net of ordering
costs exceeds extra carrying costs and the combined purchase and disposal costs of additional waste, including
terminal stock.
12.3
Limits of the comparison
The two studies use different labels. The three settings within a study reuse labels, and the paired errors preserve
this dependence. The restoration changes one parameter at the stressed values of all others. Its effect can differ at
another point in the model. The Lean results establish conditional statements. The matching executable checks test
their boundaries on constructed examples. Neither step establishes that the assumed data-generating process holds
in the field.
13
Exploratory sensitivity of the comparisons
We chose the following diagnostics after examining the registered outcomes. All calculations reuse the public labels.
The comparisons describe what happens inside the simulators and supply no independent replication.
13.1
Changing two assumptions together
Write 𝑔𝑖(𝑎, 𝑏) for the oriented gain on label 𝑖. The registered parameter moves from the stressed value 𝑎0 to the
restored value 𝑎1. We repeat that comparison after changing a second parameter from 𝑏0 to 𝑏1. For each label we
calculate
𝐼𝑖= [𝑔𝑖(𝑎1, 𝑏1) −𝑔𝑖(𝑎0, 𝑏1)] −[𝑔𝑖(𝑎1, 𝑏0) −𝑔𝑖(𝑎0, 𝑏0)].
(9)
The interaction in eq. 9 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
13.2
Order cost saved
Does shorter lead time become valuable when demand regimes last longer?
The proposal deadline_report competes with opening_report. Gain is measured in inventory and report cost per
replenishment episode. The two gain columns vary persistence.
Lead
Original 0.78, gain (SE)
Alternate 0.92, gain (SE)
5
0 (0)
0 (0)
4
0 (0)
0 (0)
3
0 (0)
-0.58984 (0.75621)
16

## Page 18

Lead
Original 0.78, gain (SE)
Alternate 0.92, gain (SE)
2
0 (0)
0.50391 (0.71229)
The original endpoint change was 0 (0). The alternative change was 0.50391 (0.71229). Their paired interaction was
0.50391 (0.71229) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 512 and the pair of scores for 0. The gain changed for 0 labels. The winning
policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the
same.
Under stress, shorter lead times move the recorded order time without changing either score. With persistence 0.92,
gains at lead times three and two have finite-law expectations of 0.36846 and 1.10531 cost units.
The sampled
three-period mean has the opposite sign. A noisy estimate can obscure the value of a purchasable report.
13.3
Waste and shortage cost saved
Does one extra inventory slot unlock a different substitution order?
The proposal substitution_stock competes with separate_stock. Gain is measured in lost-sales and waste cost
per shop episode. The two gain columns vary capacity.
Acceptance
Original 7, gain (SE)
Alternate 8, gain (SE)
0.18
0 (0)
0 (0)
0.335
0 (0)
0 (0)
0.49
0 (0)
0 (0)
0.645
0 (0)
0 (0)
0.8
0 (0)
0 (0)
The original endpoint change was 0 (0). The alternative change was 0 (0). Their paired interaction was 0 (0) in the
same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 0 and the pair of scores for 0. The gain changed for 0 labels. The winning policy
switched strictly for 0. A policy output can include a probability even when the terminal action stays the same.
Demand realizations respond to acceptance, yet the policies always place the same orders. Enumeration found zero
unequal reachable order states in all ten cells. Increasing capacity by one slot alone fails to create a difference under
the stressed demand and waste assumptions. A follow-up should vary the waste charge and spike law jointly.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
13.4
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(10)
The equivalence in eq. 10 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
17

## Page 19

13.5
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(11)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 11 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
19
179
Stress
0
0
Restored
0
0
In the mechanism setting the order policy’s advantage can disappear after removing 19 selected episodes.
The
substitution policy’s advantage requires 179 omissions to erase. Under stress and after restoration both studies tie
on the mean cost and recovery contrasts. Those ties alone do not identify how the underlying actions differed.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Locating the point where information loses value
In a two-level supply chain, serial dependence in demand can make sharing a demand history particularly valuable
[Lee et al., 2000].
In the present deadline model even an informative forecast may arrive too late to affect an
admissible order. The stressed timing comparison returned equal scores and equal recorded outputs throughout.
The substitution comparison did the same after acceptance increased. These observations narrow the explanation.
Neither set of ties requires different orders whose costs happened to cancel.
The first comparison also illustrates why the frequency of winning matters alongside the mean. In the mechanism
setting the proposed policy lost more often than it won, yet its mean saving was positive and smaller than its standard
error. A few expensive shortages could dominate many small report charges. A cost decomposition by order deadline,
fee and shortage would test this explanation directly.
For a field study, reserve later store-weeks and reconstruct which replenishments could still reach the shelf at every
report time. For the substitution question, index eligible alternatives by remaining shelf life and record declined
offers as well as accepted ones. A sale of a substitute cannot reveal the requests that were lost. Separate the effect of
having a feasible alternative from willingness to accept it [Bassok et al., 1999]. In a prospective replay, vary delivery
slack at unchanged forecast quality and vary shelf capacity at unchanged acceptance. If actions still coincide when
earlier information and spare capacity create genuine choice, the constraint explanation needs revision.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for periodic from the mean for adaptive within matched
worlds.
The endpoints measure simulation credits per chain.
The ordered ledgers retain ties and the scores of
the alternative policies. Apparent differences across the opening figures and this comparison may reflect different
environments or different outcome definitions.
18

## Page 20

Figure 8: Mean simulation credits per chain across the held-out worlds. Lower values are preferred. The first two
rows form the paired comparison.
14.2
Evidence and proof scope
Use Python 3.14 or 3.15 from the repository root. Run sh run.sh quick for receipt integrity and two world replays.
Run sh run.sh evidence to evaluate both environments and the earlier controls. The independent examples and
proposed field checks are documented in docs/generative.md. The paired contrasts and their denominators are
stored in evidence/generative.json. Join the two trial files on phase and seed. Each scenario defines a controlled
population. The results cannot estimate variability across choices of simulator.
The versioned GNN reader [Friedman, 2026b], ontology export [Active Inference Institute, 2023] and finite-law rou-
tines [Friedman, 2026a] are authenticated locally. The round-trip check binds the numerical settings and declared
roles in models/v2.gnn.md to the experiment. A valid graph can still omit a causal dependency. The Lean module
formal/Domain.lean states the assumptions of the mathematical results. Its proofs cover the stated identities and
implications. Simulation accuracy, implementation fidelity and correspondence with observations require separate
checks.
The separate comparison of experiments [Blackwell, 1953] prices a degraded report for logarithmic prediction. Its
units are nats. Policy rankings under other losses require their own evaluation. The companion guide gives the
derivations and the separate proofs. The implementation of each control remains in this repository. A local rendering
environment and the separate proof environment are required only for those additional checks.
14.3
Replaying the paired studies
Run sh run.sh full, then sh run.sh inference primary --sample historical and repeat with second. The
timing tests check which paid reports can reach the order cutoff. See evidence/inference.json for predictive
probabilities and paired shifts, formal/Paired.lean for the conditional identities, and the companion for JAX and
RxInfer checks.
14.4
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address latest snapshot, inventory partition and waste contrast. The ontology bridge
resolves the hidden state, observation and action roles. Outcome denotes the evaluator output in the executable
19

## Page 21

study graph. The ontology bridge leaves that role undeclared.
14.5
Public protocol and evidence
Access the public repository. The paper uses simulated observations. The original controls, independent validation
and prospective replication have different draw records and must be analyzed separately. Results include ties and
adverse comparisons. The DOI on the cover identifies this preprint. The public repository retains a dated copy of
the original reservation.
The registration commit fixes both protocols. Run sh run.sh round verify --all to regenerate the public paired
ledgers. Select --sample registered for posterior inference. A separate JAX replay checks actions against the
reference policy. RxInfer fits the decisive and conditional rates for each setting. A conditional rate with no decisive
outcomes retains its prior.
14.6
Sensitivity analysis and source access
Use the versioned source to reproduce the figures. The exploratory directory records the additional analysis. The
formal checks separate calculations on recorded scores from conditional statements proved in Lean.
The earlier
experiments retain their own labels, protocols and numerical checks.
14.7
Authorship and AI assistance
Daniel Ari Friedman is the named author. Codex and Sol assisted with code, numerical analysis, formalization,
literature review, figures and writing. This is a preprint. The computational checks do not constitute independent
peer review.
20

## Page 22

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
Yehuda Bassok, Ravi Anupindi, and Ram Akella. Single-period multiproduct inventory models with substitution.
Operations Research, 47(4):632–642, 1999. doi: 10.1287/opre.47.4.632.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Frank Chen, Zvi Drezner, Jennifer K. Ryan, and David Simchi-Levi. Quantifying the bullwhip effect in a simple
supply chain: The impact of forecasting, lead times, and information. Management Science, 46(3):436–443, 2000.
doi: 10.1287/mnsc.46.3.436.12069.
Rachel Croson and Karen Donohue. Behavioral causes of the bullwhip effect and the observed value of inventory
information. Management Science, 52(3):323–336, 2006. doi: 10.1287/mnsc.1050.0436.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Hau L. Lee, V. Padmanabhan, and Seungjin Whang. Information distortion in a supply chain: The bullwhip effect.
Management Science, 43(4):546–558, 1997. doi: 10.1287/mnsc.43.4.546.
Hau L. Lee, Kut C. So, and Christopher S. Tang. The value of information sharing in a two-level supply chain.
Management Science, 46(5):626–643, 2000. doi: 10.1287/mnsc.46.5.626.12047.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
John D. Sterman. Modeling managerial behavior: Misperceptions of feedback in a dynamic decision making experi-
ment. Management Science, 35(3):321–339, 1989. doi: 10.1287/mnsc.35.3.321.
Qinwen Xiao. Optimizing beer distribution game order policy using numerical simulations. Master’s thesis, Mas-
sachusetts Institute of Technology, 2009. URL https://hdl.handle.net/1721.1/55081.
21


---
*Extraction method: pymupdf*
