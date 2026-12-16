# Full Text: Experimental identification under incomplete compliance and confounding

> Extracted from `gnn-domain-causal-discovery.pdf`

---

## Page 1

Experimental identification under
incomplete compliance and confounding
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247923

## Page 2

1
Conditioning versus setting Y
Figure 1: Setting the middle node changes the chain prediction while the fork retains its causal response.

## Page 3

2
Expected terminal uncertainty
Figure 2: Greedy and two-step search attain the same expected entropy under the fixture prior.
2

## Page 4

3
Held-out interventional loss
Figure 3: The predictive comparison scores interventions across all three known graph classes.
3

## Page 5

4
Directed graph errors
Figure 4: Directed edge errors count both an added and a removed arrow when its direction reverses.
4

## Page 6

Contents
1
Conditioning versus setting Y
1
2
Expected terminal uncertainty
2
3
Held-out interventional loss
3
4
Directed graph errors
4
5
Abstract
7
6
Observational ambiguity and experimental design
7
6.1
Intervention completion and identification from assignment
. . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
8
7.1
Joint structural model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Budget and policies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Indistinguishability and a separating readout
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Earlier audit control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8
Results
9
8.1
Exact design and paired outcomes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Earlier fixed-schedule controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Interpretation and limits
10
10 Two linked experiments
11
10.1 Audit quality and partial compliance in graph discovery . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Randomized encouragement with incomplete receipt
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
11 Independent validation
14
11.1 Study I. Audit-conditioned causal discovery . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
11.2 Study II. Encouragement under latent confounding . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
12 Prospective replication and sensitivity
15
12.1 Audit-conditioned causal discovery . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
12.2 Encouragement under latent confounding
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13 Exploratory sensitivity of the comparisons
16
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.2 Graph error avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.3 Squared effect error avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.6 When a better measurement and a better instrument diverge
. . . . . . . . . . . . . . . . . . . . . . .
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
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
5

## Page 7

14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.6 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.7 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.8 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6

## Page 8

5
Abstract
A record of compliance can change a graph probability without changing the selected graph. A weak instrument
can appear advantageous when a competing estimate is severely biased. We examined both phenomena in separate
preregistered synthetic studies with 512 fresh paired worlds each. Under stress, conditioning on the audit yielded an
estimated gain of −0.01758 (paired standard error 0.01691), indicating higher graph classification loss. The estimated
direction reversed when audit accuracy improved. The encouragement rule reduced squared effect error by 0.2514
(0.00306) under weak encouragement and confounding. Removing outcome confounding reversed the ranking while
the first stage stayed weak. The results distinguish recovery of a homogeneous effect under stated assumptions from
the value of a particular estimator, including the rule used when the first stage is small.
6
Observational ambiguity and experimental design
Two causal graphs can induce the same distribution for measured variables until an investigator changes a mechanism.
Structural intervention models formalize such changes by replacing a selected factor [Pearl, 1995]. Interventional
Markov equivalence characterizes how ideal experiments can refine observational equivalence [Hauser and Bühlmann,
2012]. The chain and fork studied here agree under passive observation exactly, including their raw joint distribution.
The collider supplies a third candidate that can differ passively.
Expected information is a classical acquisition criterion [Lindley, 1956]. In this study the design criterion instead
places a direct cost on graph mistakes and query acquisition. The available experiments return only a projection
of each trial. An assignment may fail, and seeing the assigned value is not equivalent to witnessing success. The
parameter controlling that distinction persists across trials, so public evidence can change both graph odds and
expectations about future compliance.
Hard and soft interventions preserve different features of original mechanisms [Eberhardt and Scheines, 2007]. Iden-
tification under general interventions depends on which experiments shift which invariances [Yang et al., 2018]. Here
a failed attempt is an unchanged observational draw, while a successful attempt sets a single target; a paid audit
is a calibrated but fallible success bit under the development law. This unified campaign extends the earlier fixed
two-trial controls by making acquisition, auditing and stopping decisions on a single budget.
6.1
Intervention completion and identification from assignment
Work on equivalence under interventions shows why intervening can distinguish structures that observational distri-
butions leave unresolved [Hauser and Bühlmann, 2012] [Yang et al., 2018]. The graph experiment adopts a restricted
chain and fork where an attempted assignment changes the public readout only when it completes and the fork is
operative. The trial budget is fixed. The proposed policy uses a noisy audit to weight completion evidence, while
the marginal policy pools the same readouts. Conditioning improves paired graph decisions under development and
mechanism settings and loses that advantage under weak, miscalibrated audits. The policy retains its development
calibration in both held-out settings. The mechanism setting already changes compliance and audit reliability. Stress
bundles reduced compliance with declining audit accuracy, so either could contribute to the loss of benefit.
The encouragement experiment uses assignment to estimate a homogeneous treatment effect when receipt is con-
founded. The distinction between observed association and a change induced by intervention follows the causal-
diagram perspective [Pearl, 1995].
Instrumental estimation improves the mean squared error in the confounded
replay settings, while removing the common cause of receipt and outcome makes the as-treated contrast more com-
petitive. Precision under weak encouragement and bias under violated exclusion remain rival explanations for errors
in a real experiment. A discriminating design would independently vary encouragement strength and audit calibra-
tion, obtain adjudicated receipt for a validation sample, and include an external estimate from randomized receipt.
That would allow separate tests of the graph likelihood, first-stage error, and the exclusion assumption.
6.2
Two questions for independent validation
When does conditioning on an imperfect compliance audit improve graph recovery? When does randomized encour-
agement recover a causal effect more accurately than treatment association? Each question has its own observation
process, score, recovery endpoint and independent generator.
The original control provides a separate point of
reference.
7

## Page 9

7
Methods
7.1
Joint structural model
The chain is 𝑋→𝑌→𝑍, the fork is 𝑋←𝑌→𝑍, and the collider is 𝑋→𝑌←𝑍. Root nodes are fair. In chain
and fork, each child agrees with its parent with probability 𝑞. In the collider, 𝑃(𝑌= 1) conditional on zero, one
or two positive parents is 1 −𝑞, 1/2 or 𝑞. The factor 𝑞takes two values, 0.68 and 0.84, in the fitted model. Both
parameters are drawn once for the campaign.
Definition 1 (Campaign-level compliance). A campaign’s compliance rate is the conditional probability that an
attempted manipulation succeeds on a given trial. It is fixed through the campaign, and successes have independent
draws conditional on that rate.
The fitted law in Definition 1 gives 𝜂equal mass at 0.30 and 0.84.
For each attempted assignment set the target to one if success 𝑆occurs. Otherwise the original structural factors
remain. Passive observation releases 𝑋, 𝑌. An attempt on 𝑌releases only 𝑋, and an attempt on 𝑋or 𝑍releases
only 𝑌. The optional audit bit 𝐵agrees with true success with probability 0.83 under the fitted model. Audits
preserve the base observation projection. The public likelihood sums over omitted nodes and effective assignment.
𝐾𝑎(𝑜∣𝐺, 𝑞, 𝜂) = ∑
𝑥,𝑦,𝑧,𝑠
𝑃(𝑠∣𝜂, 𝑎)𝑃(𝑥, 𝑦, 𝑧∣𝐺, 𝑞, 𝑎, 𝑠)𝑃(𝑜∣𝑥, 𝑦, 𝑧, 𝑠, 𝑎).
(1)
The investigator normalizes the joint posterior over 12 combinations after each released readout. Shared compliance
makes outcomes dependent when marginalized over campaigns. The held-out generator changes graph weights, latent
strength and compliance values, and audit accuracy drops to 0.70. Inference continues to use the calibrated scenario
likelihood.
7.2
Budget and policies
Observation, unaudited intervention, and audited intervention cost one, two and three credits. A five-credit cap
permits an unaudited and audited attempt in the same campaign. The loss adds 0.003 per credit spent to a binary
graph mistake. With belief 𝑏and remaining credits 𝑟, the stopping loss is one minus the largest graph marginal.
𝑉(𝑏, 𝑟) = min (1 −max
𝑔
𝑏(𝑔), min
𝑎∶𝑐𝑎≤𝑟[0.003𝑐𝑎+ ∑
𝑜
𝐾𝑎(𝑜∣𝑏)𝑉(𝑏𝑎,𝑜, 𝑟−𝑐𝑎)]) .
(2)
Random chooses uniformly over feasible paid actions until it runs out of credits. Greedy evaluates only one more
query before stop and reevaluates after receipt. Adaptive solves eq. 2 over every reachable result. Masked adaptive
solves the same problem with audited actions removed. Policies are matched on per-trial node, compliance and audit
uniforms, kept in the evaluator world. Recovery uses graph log loss even when a rule stops without using its full
ceiling. We evaluate 64 development and 128 held-out campaigns, with paired standard errors across campaigns.
7.3
Indistinguishability and a separating readout
Proposition 1 (Public history under equal kernels). If two worlds have equal public outcome kernels at every
history and next action, then applying the same stochastic policy gives the same probability to every finite public
history in both worlds. Including stop as a terminal action gives the same law of public stopping histories.
Multiplying the policy probability and the public observation probability at each step yields the history law. Induction
over the suﬀix proves Proposition 1 in the domain Lean file. For a known matched pair of mechanisms, passive 𝑋, 𝑌
agrees across the chain and fork. The theorem requires conditional kernels to agree given the whole history when a
campaign shares unknown parameters.
Proposition 2 (A partial separating intervention). After a 𝑌= 1 attempt, 𝑃(𝑋= 1) is one half in the chain
and (1 −𝜂)/2 + 𝜂𝑞in the fork. Thus the X-only readout permits separation whenever 𝜂> 0 and 𝑞> 1/2.
The gap proved in Proposition 2 is 𝜂(𝑞−1/2). It vanishes at zero compliance or zero fork effect. At a fair audit
accuracy the audit multiplies all graph likelihoods by the same factor and preserves the posterior.
8

## Page 10

7.4
Earlier audit control
Proposition 3 (A chance-level audit preserves graph probabilities). When the audit independently flips
each true success bit with probability one half, appending their readings leaves the graph posterior and minimum
classification risk unchanged at positive evidence.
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
(3)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
Exact design and paired outcomes
The one-step policy begins by attempting to set X, with expected one-query-and-stop risk 0.56320. Exact adaptive
design begins by attempting to set Y and has full-campaign risk 0.55092 under the fitted law. The masked adaptive
value is 0.55183, so audit access improves the assumed-law optimum by 0.00091. When greedy reevaluates after each
observed result, its full-campaign risk is 0.55176.
Held-out mean score is 0.56969 for greedy, 0.61511 for adaptive, 0.58963 for masked adaptive, and 0.63219 for random.
The paired adaptive-minus-greedy difference is +0.04542 (standard error 0.05959), and the development estimate is
+0.02947 (standard error 0.07374). These differences are imprecise. The development exact design improves its
planned decision tree, while the sampled campaign comparisons do not establish an improvement in realized cost or
a general benefit from auditing.
Greedy uses five credits and adaptive averages 4.52 in the held-out campaigns. Greedy audits in all 128 held-out
campaigns, compared with 87 adaptive audit uses. Held-out mean graph log loss is 1.06172 for greedy and 1.08665
for adaptive. Changing audit error, compliance and the mechanism prior together prevents attributing the realized
contrast to any single shift.
In the independent witness, compliance 0.6 and fork strength 0.8 yield an X-marginal gap of 0.18 under the Y attempt.
The passive gap is zero. At a chance-level audit, renormalizing after its common factor leaves the graph posterior
unchanged.
8.2
Earlier fixed-schedule controls
A prior sensitivity analysis measured which passive histories changed the first action under fixed mechanisms. The
two-trial readout comparison measured what additional nodes and an exact success bit could provide under a fixed
schedule. Both use the earlier evidence and distinct cost assumptions.
9

## Page 11

Figure 5: A changed first action is weighted by the probability of its passive history under that prior.
Figure 6: Lowest exact two-trial error across fixed schedules. The intervention success probability is hidden and
shared within each pair. +a denotes a recorded success indicator.
9
Interpretation and limits
A separating experiment can be identifiable in principle and still have low practical value at limited compliance and
budget. Audit value can come from distinguishing graph mechanisms indirectly through better interpretation of a
failed or successful experiment. That makes audit quality relevant to transfer. The assumed-law optimum uses an
audit on one branch, while the shifted evaluation gives neither a precise adaptive advantage nor an observed gain
from audit access relative to masked adaptive planning.
The candidate mechanism set assumes that failed manipulation leaves the old regime unchanged and omits unmea-
sured common causes. Audits can have asymmetric or graph-dependent errors, and a successful assignment may
change collateral mechanisms. The history proof addresses equality of observable kernels for the available experi-
ment family. It gives no claim of identifiability under arbitrary interventions or against out-of-family graphs [Yang
10

## Page 12

et al., 2018].
An empirical evaluation would predefine target actions, authorized success measurements and observable readouts in
a system with independently known topology or well-validated interventions. Latent compliance and audit accuracy
should be estimated on separate calibration campaigns, with imperfect assignment attempts retained. Freeze candi-
date mechanisms and stopping loss before deploying each policy. Compare whole campaigns at a common ceiling
and report spend, edge recovery, posterior calibration, and held-out predictive performance alongside discrete graph
errors.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Audit quality and partial compliance in graph discovery
A soft intervention can leave two causal structures diﬀicult to distinguish when investigators cannot tell which
assignments were completed. The earlier campaign model purchases noisy audit bits along with partial readouts.
Here the intervention target and trial count are fixed so that conditioning on audit information can be evaluated
without simultaneous changes to a query schedule. The comparison uses a chain and a fork with equal prior probability
and a binary response recorded after each attempt to set the shared node.
Let 𝐺= 1 denote the fork, 𝐶= 1 denote completion, and 𝛾denote the increase in the response probability for a
completed assignment under the fork. The public response 𝑋and binary audit 𝐴satisfy
Pr(𝑋= 1 ∣𝐺, 𝐶) = 1
2 + 𝛾𝐺𝐶,
Pr(𝐴= 𝐶∣𝐶) = 𝑞.
(4)
The audits are independent of the response given graph and completion. The graph and completion indicators are
reserved for evaluation. Both policies see the intervention readouts and use the same nominal completion probability.
The response-only policy marginalizes completion without the audit. The audit-conditioned policy substitutes the
posterior completion probability given the audit in each graph likelihood. Both select the graph with larger posterior
probability under an equal prior.
The matched development and evaluation campaigns draw a single graph per campaign. One evaluation condition
combines lower completion with better audit quality. The stress condition reduces both completion and true audit
accuracy relative to the planning model. Conditional likelihoods should concentrate useful response evidence among
trials that likely completed, although a misspecified audit can overstate separation. Direction errors and Brier loss
distinguish graph choice from calibrated belief.
This finite model assumes graph-invariant compliance and a symmetric audit channel. A pilot with recorded adher-
ence would estimate false positive and false negative rates separately using blinded adjudication. A preregistered
evaluation would then freeze the fitted channel and compare graph recovery and calibration in benchmark systems
with known intervention targets and mechanism directions. The two-graph comparison makes no identification claim
beyond that setting.
10.1.1
Paired estimates
The comparator is marginal readout. The proposed rule is audit conditioned. The score measures graph misclassi-
fication loss per campaign, with lower scores preferred. The difference subtracts the comparator from the proposed
rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
0.2188
0.1094
-0.1094
0.04519
55
Mechanism
128
0.2422
0.1562
-0.08594
0.04003
101
Stress
128
0.3281
0.3359
0.007812
0.04223
99
11

## Page 13

The stress contrast is imprecise relative to its distance from zero. The proposed rule improves the score in 14 stress
worlds and worsens it in 15. Stored decision records differ in 128 worlds. The recovery measure is defined as follows.
Brier loss for the posterior probability of a fork. Its stress means are 0.23 for the comparator and 0.2436 for the
proposal.
The two graph candidates and independent Bernoulli trials omit richer mechanisms.
10.2
Randomized encouragement with incomplete receipt
The graph comparison leaves open a distinct question about estimating an effect. When treatment receipt depends
on a liability that also affects the outcome, the observed treatment contrast combines causal response and differences
in liability. Randomized encouragement changes treatment propensity while preserving the assignment groups’ ex-
pected liability. The model compares an as-treated contrast with an instrumental estimate from the same balanced
experiment.
Each participant has a binary latent liability 𝑈, a randomized assignment 𝑍, a recorded receipt 𝐷, and a recorded
binary outcome 𝑌. The assignment shifts the probability of receipt. Liability shifts both receipt and the outcome
risk. A homogeneous effect 𝜏enters the outcome mean on the risk-difference scale, and assignment influences the
outcome only through receipt. Under those assumptions the population contrasts obey
𝔼[𝑌∣𝑍= 1] −𝔼[𝑌∣𝑍= 0] = 𝜏(𝔼[𝐷∣𝑍= 1] −𝔼[𝐷∣𝑍= 0]).
(5)
The two policies observe the same assignment, receipt, and outcome records. The as-treated estimator compares
observed outcome means by receipt. The instrumental estimator divides the observed assignment contrast in outcomes
by the corresponding contrast in receipt. The intended rule returns zero below a predeclared first-stage cutoff (see
the corrected boundary analysis below) and clips estimates to the possible risk-difference range. The evaluator uses
the simulated effect to compute squared and absolute errors.
Matched worlds expose the bias and variance tradeoff. Eliminating liability from the outcome removes the shared
cause of receipt and response, which should favor the more precise as-treated contrast. The weak-encouragement
stress condition preserves confounding while raising instrumental sampling error and triggering the first-stage rule
more often. The sign and magnitude of the effect are generated before assignment outcomes and remain hidden from
both policies.
The exclusion restriction and homogeneous additive effect hold by construction. For empirical validation, randomized
encouragement data with measured adherence could support a preregistered comparison of first-stage strength and
assignment effects. Negative-control outcomes could assess direct assignment pathways, and a benchmark intervention
with independent randomized receipt could provide a reference effect. Weak-instrument uncertainty and plausible
exclusion failures should be reported separately in that evaluation.
10.2.1
Paired estimates
The comparator is as treated. The proposed rule is assignment instrument. The score measures squared effect error
per sample, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last
column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
0.1746
0.007958
-0.1666
0.003653
0
Mechanism
128
0.0009635
0.0079
0.006936
0.0008869
0
Stress
128
0.3088
0.04623
-0.2626
0.005354
0
Under stress the mean favors the proposed rule. The proposed rule improves the score in 127 stress worlds and
worsens it in 1. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Absolute
error in the homogeneous treatment effect. Its stress means are 0.555 for the comparator and 0.1809 for the proposal.
Instrument exclusion, random assignment, and a constant treatment effect hold by construction.
12

## Page 14

10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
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
(6)
Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the
mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights
and cannot capture outcomes absent from the simulations.
Study
Mechanism
Stress
Shift
SD
Graph
0.1485
0.1105
−0.09375
0.04852
Effect
0.166
0.9845
0.2695
0.005391
13

## Page 15

The encouragement estimator reverses its ranking as common causes strengthen and the first stage weakens. The
joint change cannot identify which mechanism drives the reversal.
The separate development diagnostic crosses
first-stage strength and confounding at fixed sample size and reports results by cutoff. The graph audit loses much
of its advantage as the observation law shifts.
JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
A mismatched audit model reversed the graph comparison under stress. The encouragement estimate benefited from
confounding in its comparator, yet a constant zero estimate remained a demanding control. In the following table,
study I measures graph classification error and study II measures mean squared effect error. A positive gain favors
the proposed policy. Each row has 512 paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.08789
0.01671
61
435
16
I ⋅stress
-0.04102
0.01706
28
435
49
II ⋅mechanism
-0.007313
0.0005492
112
1
399
II ⋅stress
0.2471
0.003596
500
0
12
11.1
Study I. Audit-conditioned causal discovery
Yang, Katcoff and Uhler characterize which graph distinctions are identifiable under general interventions [Yang
et al., 2018]. Here the candidate graphs and response laws are specified in advance. The remaining question concerns
the effect of imperfectly observed completion on classification and posterior calibration within that restricted family.
Each trial has eight possible combinations of receipt, audit and response. The validation simulator constructs their
joint probabilities and draws one cell per attempt. A second calculation integrates out receipt, groups the observable
pairs into four categories and sums the Brier loss over all multinomial counts. This gives a population reference for
the implemented posterior under the specified law.
Crossing compliance of 0.22 and 0.40 with audit accuracy of 0.58 and 0.94 separates declining compliance from
a noisier audit.
At the lowest pair the fixed model gives expected Brier loss 0.291, compared with 0.225 if the
investigator knows both channel parameters. At the highest pair the corresponding risks are 0.130 and 0.126. The
larger gap in the first comparison measures a cost of misspecification conditional on this two-graph family.
A
measured audit could also depend on the response after conditioning on receipt, violating the likelihood used here.
A prospective replication should estimate the channel on adjudicated attempts and hold out entire campaigns. Com-
pare predicted graph probabilities with known directions and separately inspect audit errors stratified by response.
Stress changed the mean gain by -0.1289 (paired SE 0.02276). The probability or graph label differed in every world.
The selected graph changed in 77 of 512 worlds under each setting. The recovery endpoint was Brier loss for the
posterior probability of a fork.
Its proposed-minus-comparator contrast was -0.06223 under the mechanism and
0.01854 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.0552 to 0.05571.
11.2
Study II. Encouragement under latent confounding
Staiger and Stock analyze the behavior of instrumental-variable procedures as the instrument becomes weakly associ-
ated with the endogenous predictor [Staiger and Stock, 1994]. In the balanced experiment here, the observed receipt
contrast can fall near zero and amplify noise in the outcome contrast. Clipping and fallback change the sampling
distribution further, so the risk comparison applies to the complete decision rule.
The threshold operates on counts. With 450 assignments per group a difference of exactly 45 receipts qualifies at
the 0.10 cutoff. Subtracting rounded proportions rejected that boundary on historical stress seeds 60005, 60019 and
14

## Page 16

60096. Rational comparison restores these cases. Twelve checks span differences of 44, 45 and 46 at four initial
receipt counts.
The corrected stress replay returns zero in 34 of 128 samples, down from 37. Mean squared error rises from 0.04623
to 0.04786. Conditional on acceptance it is 0.05070. Since every simulated effect has magnitude 0.20, the constant
zero predictor attains 0.04000 across the entire sample. Frequent fallback can therefore conceal weak identification.
The conditional error describes a selected subset and cannot establish the benefit of accepting a marginal sample.
On the fresh stress sample, squared error averaged 0.29868 for association and 0.05162 for encouragement. The zero
rule again attained 0.04. This ranking is specific to the stipulated effect magnitude.
An independent generator samples the joint liability, receipt and outcome law within assignment groups. Varying
encouragement strength, outcome confounding and the cutoff tests the sensitivity of the fallback frequency and estima-
tion risk. For empirical assessment, freeze the rule before observing responses, retain every assignment denominator
and report weak-instrument uncertainty and negative controls alongside the estimate.
Stress changed the mean gain by 0.2544 (paired SE 0.003638). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was absolute error in the homogeneous treatment effect. Its
proposed-minus-comparator contrast was 0.04552 under the mechanism and -0.3602 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.9747 to 0.9728.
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
(7)
The effect in eq. 7 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
12.1
Audit-conditioned causal discovery
Does improving the compliance audit alter posterior recovery before graph decisions change? The diagnostic changes
accuracy from 0.58 to 0.94. We measure gain in graph misclassification loss per campaign.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.07617 (0.01727)
60
431
21
431
Stress
−0.01758 (0.01691)
33
437
42
437
Restored
0.08984 (0.01934)
74
410
28
410
Stress minus mechanism was −0.09375 (0.0219).
Restoration minus stress was 0.1074 (0.02557).
The recovery
endpoint was brier loss for the posterior probability of a fork. Its stress difference, proposed minus baseline, was
0.01441 (0.008496).
Restoring audit accuracy moved the gain from slightly negative to positive. Many distinct outputs incur the same
classification loss. Probabilistic recovery and the final graph choice answer different questions here.
15

## Page 17

Decision boundary. Under a fixed fork probability, the excess expected Brier loss is the squared distance from
that probability. Forecasts on the same side of the decision threshold can give identical classifications and different
Brier losses.
12.2
Encouragement under latent confounding
Does removing outcome confounding eliminate the benefit of encouragement when the first stage remains weak? The
diagnostic changes outcome_confounding from 0.72 to 0.0. We measure gain in squared effect error per sample.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
−0.007354 (0.0004825)
90
0
422
0
Stress
0.2514 (0.00306)
505
0
7
0
Restored
−0.05004 (0.003389)
34
0
478
0
Stress minus mechanism was 0.2588 (0.003126). Restoration minus stress was −0.3015 (0.004412). The recovery
endpoint was absolute error in the homogeneous treatment effect. Its stress difference, proposed minus baseline, was
−0.3646 (0.005407).
Removing outcome confounding reversed the ranking while encouragement stayed weak. The advantage under stress
therefore depends on the competing estimate being biased enough to compensate for the instrument’s sampling
variability.
Decision boundary. With 450 observations per arm, a receipt-count gap of 45 reaches the one-tenth first-stage
cutoff exactly. When the ratio is admitted and unclipped, it beats the zero fallback in squared error exactly when it
has the same strict sign as the effect and less than twice its magnitude.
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
(8)
The interaction in eq. 8 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
13.2
Graph error avoided
Does calibrating assumed compliance change the value of a better audit?
The proposal audit_conditioned competes with marginal_readout. Gain is measured in graph misclassification
loss per campaign. The two gain columns vary model_compliance.
16

## Page 18

Accuracy
Original 0.62, gain (SE)
Alternate 0.22, gain (SE)
0.58
-0.017578 (0.016913)
-0.025391 (0.021829)
0.67
-0.033203 (0.018385)
-0.025391 (0.023838)
0.76
0.021484 (0.017351)
0.042969 (0.021863)
0.85
0.037109 (0.019383)
0.060547 (0.022216)
0.94
0.089844 (0.019341)
0.091797 (0.022689)
The original endpoint change was 0.10742 (0.025572). The alternative change was 0.11719 (0.030095). Their paired
interaction was 0.0097656 (0.027989) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for
512 labels, the pair of policy outputs for 512 and the pair of scores for 291. The gain changed for 162 labels. The
winning policy switched strictly for 5. A policy output can include a probability even when the terminal action stays
the same.
Better audit accuracy first lowers and then raises the advantage of conditioning on compliance. Both settings cross
from negative to positive between 0.67 and 0.76. A changed posterior can preserve the final graph choice, so the
posterior record alone overstates decision sensitivity.
13.3
Squared effect error avoided
Does a stronger encouragement contrast change sensitivity to outcome confounding?
The proposal assignment_instrument competes with as_treated. Gain is measured in squared effect error per
sample. The two gain columns vary first_stage.
Outcome confounding
Original 0.12, gain (SE)
Alternate 0.22, gain (SE)
0.72
0.25145 (0.0030599)
0.27302 (0.0024043)
0.54
0.11969 (0.0031618)
0.14533 (0.0022919)
0.36
0.025077 (0.0031949)
0.054517 (0.00199)
0.18
-0.029779 (0.0031571)
-0.0031 (0.0019569)
0.0
-0.050039 (0.0033888)
-0.02047 (0.0015805)
The original endpoint change was -0.30149 (0.0044117). The alternative change was -0.29349 (0.0025549). Their
paired interaction was 0.007996 (0.0038957) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The winning
policy switched strictly for 475. A policy output can include a probability even when the terminal action stays the
same.
Reducing outcome confounding moves the advantage of the assignment instrument through zero even with stronger
encouragement. In the original context, 475 labels reverse the better estimator between endpoints. The greater
variance of an instrumental estimate matters when confounding bias is small.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
13.4
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(9)
The equivalence in eq. 9 follows by testing zero and allowing arbitrarily large weights.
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
(10)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 10 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
39
289
Stress
9
494
Restored
46
434
The baseline’s advantage for graph classification under stress can disappear after nine targeted omissions.
The
proposal’s stress advantage for effect estimation survives any 493 omissions. Weighting recovery loss more heavily
cannot reverse either ranking because the respective leading arm also has the lower mean recovery loss.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
When a better measurement and a better instrument diverge
An audit changes what the analyst can infer about an attempted intervention. It need not change the intervention
itself [Eberhardt and Scheines, 2007]. In the stressed graph experiment, every equal-score pair had different recorded
outputs. This makes the probability assigned to the true graph an especially useful companion to the winning graph.
A threshold can hide a change in confidence, and a wrong audit model can make that confidence unwarranted.
A prospective diagnostic would reserve trials with independently observed completion. Calibrate the audit on earlier
trials and score predicted probabilities and graph choices separately in later blocks. Compare an audit with errors
that depend on the assigned target against one with a single error rate. A gain confined to the latter simulation
would weaken any claim that marginal accuracy alone predicts the value of auditing.
The encouragement experiment scores error against a homogeneous effect.
With heterogeneous effects, random
assignment, exclusion, monotonicity and a nonzero first stage can instead identify an average for compliers [Angrist
et al., 1996]. Changing that target would change the meaning of recovery. In a follow-up simulation, vary uptake
and outcome confounding independently while retaining the principal strata and their potential outcomes for scoring.
Report the assignment effect, the first stage, the frequency of fallback and the error among admitted ratios alongside
unconditional error. If the apparent advantage survives only because the fallback suppresses unstable ratios, attribute
it to the complete decision rule.
A successful comparison under those conditions cannot validate the exclusion
restriction in an observational application.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for greedy from the mean for adaptive within matched worlds.
The endpoints measure graph decision loss plus query cost per campaign. The ordered ledgers retain ties and the
scores of the alternative policies. Apparent differences across the opening figures and this comparison may reflect
different environments or different outcome definitions.
18

## Page 20

Figure 8: Mean graph decision loss plus query cost per campaign across the held-out worlds. Lower values are
preferred. The first two rows form the paired comparison.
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
The GNN graph binds parameters and routes observations. Python operators implement the dynamics. For potential
future readings, the policy enforces timed access. A valid graph alone cannot establish that timing is correct.
Run sh run.sh full to replay the controls and both studies. The identities in formal/Paired.lean have a separate
Lean check. Implementation fidelity and empirical validity require additional evidence.
14.4
Posterior replay
The paired inference record (evidence/inference.json) preserves the arm order, phase counts, predictive probabil-
ities and seed-level shift summaries. The shared implementation uses the Python standard library. The distribution
includes separately audited JAX and RxInfer runs, together with their software versions and numerical tolerances.
Run sh run.sh inference primary --sample historical and repeat with second.
19

## Page 21

14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address uninformative readout, inclusive tenth and fallback error. The ontology bridge
resolves the hidden state, observation and action roles. Outcome denotes the evaluator output in the executable
study graph. The ontology bridge leaves that role undeclared.
14.6
Public protocol and evidence
Access the public repository. The paper uses simulated observations. The original controls, independent validation
and prospective replication have different draw records and must be analyzed separately. Results include ties and
adverse comparisons. The DOI on the cover identifies this preprint. The public repository retains a dated copy of
the original reservation.
The registration commit fixes both protocols. Run sh run.sh round verify --all to regenerate the public paired
ledgers. Select --sample registered for posterior inference. A separate JAX replay checks actions against the
reference policy. RxInfer fits the decisive and conditional rates for each setting. A conditional rate with no decisive
outcomes retains its prior.
14.7
Sensitivity analysis and source access
Use the versioned source to reproduce the figures. The exploratory directory records the additional analysis. The
formal checks separate calculations on recorded scores from conditional statements proved in Lean.
The earlier
experiments retain their own labels, protocols and numerical checks.
14.8
Authorship and AI assistance
Daniel Ari Friedman is the named author. Codex and Sol assisted with code, numerical analysis, formalization,
literature review, figures and writing. This is a preprint. The computational checks do not constitute independent
peer review.
20

## Page 22

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Joshua D. Angrist, Guido W. Imbens, and Donald B. Rubin. Identification of causal effects using instrumental
variables. Journal of the American Statistical Association, 91(434):444–455, 1996. doi: 10.1080/01621459.1996.10
476902.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Frederick Eberhardt and Richard Scheines. Interventions and causal inference. Philosophy of Science, 74(5):981–995,
2007. doi: 10.1086/525638.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
Alain Hauser and Peter Bühlmann.
Characterization and greedy learning of interventional Markov equivalence
classes of directed acyclic graphs. Journal of Machine Learning Research, 13(79):2409–2464, 2012. URL https:
//jmlr.org/papers/v13/hauser12a.html.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Dennis V. Lindley. On a measure of the information provided by an experiment. The Annals of Mathematical
Statistics, 27(4):986–1005, 1956. doi: 10.1214/aoms/1177728069.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Judea Pearl. Causal diagrams for empirical research. Biometrika, 82(4):669–688, 1995. doi: 10.1093/biomet/82.4.669.
Douglas Staiger and James H. Stock. Instrumental variables regression with weak instruments. Technical Working
Paper 0151, National Bureau of Economic Research, 1994. URL https://www.nber.org/papers/t0151.
Karren Yang, Abigail Katcoff, and Caroline Uhler. Characterizing and learning equivalence classes of causal DAGs
under interventions. In Proceedings of the 35th International Conference on Machine Learning, volume 80 of
Proceedings of Machine Learning Research, pages 5541–5550, 2018. URL https://proceedings.mlr.press/v80/yang
18a.html.
21


---
*Extraction method: pymupdf*
