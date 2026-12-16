# Full Text: Replication design under cohort overlap and selective disclosure

> Extracted from `gnn-domain-replication-design.pdf`

---

## Page 1

Replication design under cohort overlap and
selective disclosure
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247847

## Page 2

1
Alpha forecast variance
Figure 1: With known overlap, each new-cohort option reduces alpha’s target-effect variance more than reanalysis.

## Page 3

2
Predictive log loss
Figure 2: The policies yield different average predictive losses on the same ten simulated worlds.
2

## Page 4

3
Coverage of 90% intervals
Figure 3: Marginal interval coverage averages over three claims within each of ten simulated worlds.
3

## Page 5

4
Predictive loss at equal spend
Figure 4: Three reanalyses and one fresh alpha sample each cost three budget units, and both use covariance-aware
inference.
4

## Page 6

Contents
1
Alpha forecast variance
1
2
Predictive log loss
2
3
Coverage of 90% intervals
3
4
Predictive loss at equal spend
4
5
Abstract
7
6
Introduction
7
6.1
Dependent evidence and selective availability
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
Methods
8
7.1
Paid studies with overlap and a delivery clock . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Effects, evidence, and allocation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.3
Design objective
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.4
Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.5
Sensitivity to omitting paired worlds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.6
Partial sharing and the value of a changed decision . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.7
Comparing budgets on a common reference scale . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.8
An exact variance floor under reuse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.9
What is a second measurement worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.10 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8
Results
12
8.1
Contingent purchases under delivery disruption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.2
Which evidence reduces alpha’s target variance?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.3
Matched outcomes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
Sensitivity to assumed cohort dependence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.5
A budget frontier and the cost of an incorrect covariance . . . . . . . . . . . . . . . . . . . . . . . . . .
14
8.6
Shared sampling error survives higher report counts
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
8.7
Optional sensing control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9
Interpretation of the original control
15
10 Two linked experiments
16
10.1 The value of an overlap audit under a funding deadline . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.2 Selective disclosure in registered multisite replication . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
11 Independent validation
19
11.1 Study I. Priced and delayed overlap audits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
11.2 Study II. Registry-aware multisite replication . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
12 Prospective replication and sensitivity
20
12.1 Priced and delayed overlap audits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
12.2 Registry-aware multisite replication . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13 Exploratory sensitivity of the comparisons
21
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.2 Overlap audit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
5

## Page 7

13.3 Missing site reports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
13.6 Two kinds of uncertainty in a registry
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14 Reproduction and interpretation
23
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.6 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.7 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.8 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
6

## Page 8

5
Abstract
A registry can expose overlap between samples and show which sites have yet to report. We tested the value of
purchasing an overlap audit and of using an absent report as evidence in two synthetic funding problems. Each
preregistered comparison used 512 fresh paired worlds. Under stress, every funding comparison tied even when the
audit arrived sooner. Accounting for selective disclosure gained 0.4504 utility units per multisite replication (paired
standard error 0.02791) when negative results were scarce. When negative results became easier to observe, the same
model retained its earlier assumptions and the estimated advantage changed sign. Faster delivery cannot help a
policy that still makes the same choice. Using silence as evidence requires a reporting model that remains calibrated
when disclosure practices change.
6
Introduction
A funding commitment fixes the sequence of purchases. A contingent policy can use observed study outcomes or
provenance to choose what follows. We compare these policies under one terminal deployment objective and one
budget, with a separate calendar deadline. A finite posterior over overlap and effects makes the value of branching
calculable, while earlier Gaussian controls establish how overlap can change a posterior without changing any report’s
marginal precision.
A reviewer may agree with each reported standard error while doubting how much sampling error two papers share.
That disagreement can alter which study receives funding. A change of plan alone does not tell us whether the stakes
are large. The competing plans may have nearly equal value. We therefore compare both the selected studies and
the expected benefit forgone under a common valuation.
A report may add precision to a measurement without adding independent evidence about the population. Two
papers can use the same people, records, sites, or batches, and a technically improved reanalysis can still inherit
their common sampling error. Meta-analysis methods explicitly addressing dependent estimates show why shared
sources can matter for the conclusions drawn from a body of evidence [Cheung, 2019]. In a funding decision, that
dependence can also change which prospective study has the highest value. An audit trail needs both the effect
estimates and the provenance that determines which errors can recur.
Replication selection has been treated as a decision under scarce resources and incomplete knowledge [Isager et al.,
2023]. We specialize that decision to a claim with an intended target setting. A reanalysis changes study-level
precision. A new source sample can break a cohort dependency. A target-context study additionally measures the
deviation between the source and intended setting. A funder can use these differences to decide whether to purchase
an estimate and where to collect it. Work pooling expert forecasts alongside completed replication outcomes provides
a setting for assessing real forecasts [Gordon et al., 2021]. Assessing funding alternatives also requires accounting for
the outcomes that the observed funding decision leaves missing. The benchmark uses simulation so its evaluator can
hold comparable counterfactual outcomes while each policy acts on the same type of public information.
The first aim is to demonstrate when an estimate adds little information because its sample is shared. The second
is to show how this dependence enters a replayable comparison of study allocations. We compare covariance-aware
fixed and replanning policies with a baseline that treats distinct cohort contributions as independent while retaining
the same marginal measurement variances and the same claim and lab structure. We also compare specific purchases
at the same spend. A paired influence analysis asks how many simulated worlds would have to be omitted for a
mean log-loss ranking to tie or reverse. This isolates some consequences of pooling and allocation, while the synthetic
design leaves real-world variance estimation and selection mechanisms for separate evaluation.
The value-of-sample-information formulation compares optimal terminal decisions after a study with those available
before it [Raiffa and Schlaifer, 1961, sec. 5.8]. Here the funder faces an integer ceiling and a menu of discrete study
costs. Increasing the ceiling can admit a different kind of evidence, so the expected benefit of an additional budget
unit may depend on which actions become feasible. We compare that increment with reference-valued losses from
ignoring cohort overlaps on the same historical records.
The allocation comparison also raises a question about measurement. When report count and individual precision
match, how much uncertainty can additional analysis remove from the same cohort? A scalar control isolates the
shared-variance term before pricing studies in the full decision model.
7

## Page 9

6.1
Dependent evidence and selective availability
Nonindependent estimates are an established concern in meta-analysis [Cheung, 2019], and replication allocation
has been framed as a decision under scarce resources [Isager et al., 2023]. The funding experiment asks whether a
purchase that resolves cohort overlap is worth its price and delay. Both arms use covariance-aware beliefs and observe
the historical report. Only the proposal can learn overlap before choosing a single replication source. The matched
replays favor the proposal in the zero-price mechanism condition, favor the fixed arm on the development mean, and
tie when the audit leaves no time for a study. Both realized contrasts are smaller than their paired standard errors.
Exact enumeration gives positive ex ante gains of 0.0076 in development and 0.0070584 in the mechanism setting.
The sampled sign alone cannot establish that buying the audit is suboptimal. The coupled changes in audit price,
timing, and prevalence leave their separate sensitivity open.
The multisite experiment shifts from dependence between reports to selective availability of sites.
The registry
likelihood improves the mean utility when reporting depends on the sign, and agrees with the available-site policy
under equal disclosure. This difference could be altered by between-site dependence or by an outcome model that
misses variation across site tracks. A prospective discriminant would obtain verified participant-level overlap, fully
registered site lists, and dated dispositions, with outcomes independently recovered from a random subset of otherwise
missing sites. These measurements would separate the value of changing procurement from the value of correcting
missing evidence for the same deployment decision.
6.2
Two questions for independent validation
When is an overlap audit worth buying before selecting a replication source? Does modeling the disclosure pattern
of registered sites improve generalization decisions? Each question has its own observation process, score, recovery
endpoint and independent generator. The original control provides a separate point of reference.
7
Methods
7.1
Paid studies with overlap and a delivery clock
The new process has two binary target effects 𝜃𝑖∈{−1, +1}, two independent symmetric historical cohort shocks
𝑍𝑖∈{−1, +1}, and a common overlap fraction 𝑤∈{0, 1/2, 1}. The prior is uniform on the 48 latent worlds. Each
observed historical report has its own conditional Bernoulli draw. A reanalysis shares the same claim’s old cohort
shock, with strength scaled by 𝑤. For a report that arrives,
Pr(𝑌𝑖= 1 ∣𝜃𝑖, 𝑍𝑖, 𝑤) = 1
2 + 𝜆𝑖𝜃𝑖+ 0.20 𝑐𝑖(𝑤)𝑍𝑖.
(1)
In eq. 1, 𝑐𝑖is one for the historical report, 𝑤for reanalysis and zero for the fresh and direct-target studies. Sensitivity
𝜆𝑖is 0.18, 0.28 or 0.44 for historical or reanalysis, fresh, or direct target, respectively. An optional provenance audit
reports the correct overlap category with probability 0.8 and each other category with probability 0.1. Prospective
outcome draws are independent conditional on the latent world. Shared shocks therefore create dependence after
marginalizing over that world.
The funder has four credits and four calendar ticks. Reanalysis, fresh sampling and direct target studies charge one,
two and three credits. Their durations are one, two and two ticks in development. The held-out regime increases
missing-result probabilities and adds a tick to the target duration. Missingness is independent of the latent world
and separately observed. Purchases are sequential and a candidate purchase is feasible only if it can resolve by the
deadline. Each charged credit subtracts 0.025 from utility. Deployment on a claim pays 𝜃𝑖−0.2 and withholding
pays zero. Deployment uses the posterior mean with threshold 0.2. The secondary score is the terminal mean Brier
loss over the two positive effects.
The fixed rule chooses the best feasible schedule before receiving any prospective result. Replanning recomputes that
fixed problem after each reveal. The contingent policy enumerates branches at every public history and chooses the
highest expected utility, with stopping included. Independence is a supplementary baseline that omits shared cohort
loadings. All rules face the same charged actions, missingness and calendar. Development uses seeds 1000–1063.
Held-out evaluation uses 50000–50127 under the prespecified disrupted-delivery profile. Standard errors use paired
world differences.
8

## Page 10

Proposition 1 (The value of conditioning a continuation). A balanced two-point cohort shock leaves the
single-report marginal fixed and makes the covariance of the historical and reuse indicators proportional to overlap.
In a binary branch with identical options and charges, choosing the better continuation on each branch weakly
dominates precommitting to either.
Lean checks both identities in Proposition 1. The branching inequality concerns expected utility. The finite program
implements it recursively on the full observation support, including missing results. Realized sample averages can
differ from the expected ordering.
7.2
Effects, evidence, and allocation
For claim 𝑐, let 𝜃𝑐be the source effect and 𝛿𝑐its change in the named target context. The estimand is the lab- and
cohort-free target effect 𝑇𝑐= 𝜃𝑐+ 𝛿𝑐. An estimate 𝑌𝑖for claim 𝑐(𝑖) in laboratory ℓ(𝑖) obeys
𝑌𝑖= 𝜃𝑐(𝑖) + 𝐼𝑖𝛿𝑐(𝑖) + 𝑏ℓ(𝑖) + ∑
𝑘
𝑍𝑖𝑘𝑢𝑘+ 𝜖𝑖,
(2)
where 𝐼𝑖indicates that study 𝑖took place in the target context, 𝑏is a lab offset, 𝑍is the study-by-cohort incidence
matrix, and 𝑢is a cohort offset. All offsets and residuals have independent, centered Gaussian priors. The global
claim effects have fixture-specified means and variances.
Conditional on the source effects, transfer offsets and
laboratory effects, the estimate covariance is
𝑅= 𝑍diag(𝑣)𝑍⊤+ diag(𝑟),
(3)
where 𝑣and 𝑟are cohort and residual variances in squared standardized-effect units. For any vector 𝑎, the cohort
term contributes ∑𝑘𝑣𝑘(𝑎⊤𝑍)2
𝑘. Positive residual variances make the sum positive definite. The independent baseline
discards the off-diagonal entries of this term and retains its diagonal. Its study marginals therefore start with the
same stated measurement variances.
If 𝐾is the marginal covariance of estimates after adding the prior contribution of claim, transfer, and lab effects,
and 𝑞𝑐is their cross-covariance with 𝑇𝑐, standard Gaussian conditioning yields
𝑚𝑐= 𝔼[𝑇𝑐] + 𝑞⊤
𝑐𝐾−1(𝑦−𝔼[𝑌]),
𝑠2
𝑐= Var(𝑇𝑐) −𝑞⊤
𝑐𝐾−1𝑞𝑐.
(4)
The calculation uses linear solves, and it deduplicates reports by evidence ID before conditioning. The fixture has
three claims, two labs, three cohorts, two contexts, and four initial estimates. Two alpha papers use the original
cohort. The archive also has estimates from two claims, so a cohort offset can couple forecasts across claims. The
only prospective fresh cohort can fund at most one new-sample or target-context action. A reanalysis costs one unit,
a source replication costs three, a target assessment costs four, and stopping costs zero under the six-unit ceiling.
7.3
Design objective
A terminal deployment yields 𝑇𝑐−𝜏, with 𝜏= 0.2 standardized effects. Forgoing deployment yields zero. Thus the
decision is to deploy when the public posterior mean exceeds 𝜏. For a proposed subset 𝐴, Gaussian conditioning
determines the post-study variance 𝑠2
𝑐,𝐴before values are observed. The prospective posterior mean 𝑀𝑐,𝐴is Gaussian
with mean 𝑚𝑐and variance 𝑠2
𝑐−𝑠2
𝑐,𝐴. The score for the proposed design is
𝑉(𝐴) = ∑
𝑐
{𝔼[(𝑀𝑐,𝐴−𝜏)+] −(𝑚𝑐−𝜏)+} .
(5)
The decision rule maximizes this expected utility gain over feasible subsets. Cost enters the feasibility rule. A fixed
policy commits to the chosen subset after seeing the historical estimates.
The adaptive policy executes its first
lexicographically ordered action, observes the selected outcome, and solves the remaining open-loop problem again.
This replanning objective is a finite collection of subset searches. A decision tree optimized jointly over every possible
intermediate outcome would have a different objective.
9

## Page 11

7.4
Evaluation
The replay scores marginal Gaussian negative log density of 𝑇𝑐in nats and checks equal-tailed 90% intervals. De-
ployment regret is max(𝑇𝑐−𝜏, 0) −𝑑𝑐(𝑇𝑐−𝜏), where 𝑑𝑐is the terminal deployment indicator. Claim-level scores are
averaged within a simulator world. Ten worlds generated from seeds 0 through 9 share historical observations and
potential outcomes across policies. The fixed-spend comparison also uses these ten worlds and holds the inference
rule constant. Paired uncertainty is the sample standard deviation of world-level differences divided by the square
root of the number of worlds. This is descriptive Monte Carlo uncertainty for the fixture. Seed 17 is a separate
reproducibility example.
7.5
Sensitivity to omitting paired worlds
We compare log loss at equal spend by subtracting the right-hand design’s per-claim log loss from the left-hand
design’s value in the same world. Negative differences favor the left-hand design. We count the worlds favoring
each side or tied, and recalculate the mean over the nine retained pairs after omitting each world once. We then
enumerate omission sets in increasing size, keeping at least one paired world. The minimum is the first size at which
any set brings the remaining mean to zero or reverses its sign. Each deletion removes the same seed from both
designs, preserving their common observations, potential outcomes and realized budget. This statistic measures how
strongly particular worlds influence the pilot ranking in nats per claim.
7.6
Partial sharing and the value of a changed decision
We isolate uncertainty about cohort dependence by fixing each published estimate and its marginal measurement
variance. Let 𝐶= 𝑍diag(𝑣)𝑍⊤and let 𝐷𝐶retain only its diagonal. For a shared fraction 𝑤the planner uses
𝑅𝑤= 𝑤𝐶+ (1 −𝑤)𝐷𝐶+ diag(𝑟),
0 ≤𝑤≤1.
(6)
Each study retains its own residual error and gains an independent contribution equal to the unshared portion of
its cohort variance. The same transformation applies to historical and proposed observations. This preserves all
diagonal entries. The covariance remains positive definite because the cohort terms are positive semidefinite and
every residual variance is positive. The parameter represents a fraction of cohort error variance, with no implied
estimate of the proportion of shared participants.
We enumerate fixed plans at sharing fractions from zero through one in steps of one quarter. For each historical
record ℎ, let 𝐴𝑤(ℎ) maximize the prospective value computed under 𝑅𝑤. We then price the initial purchases under
the fixture model with full sharing.
𝐿𝑤(ℎ) = 𝑉1(𝐴1(ℎ) ∣ℎ) −𝑉1(𝐴𝑤(ℎ) ∣ℎ).
(7)
The loss is nonnegative up to numerical tie tolerance. It sums expected deployment benefits over claims in standard-
ized effect units. It isolates the allocation step by applying the same reference updating rule after either purchase.
It therefore differs from realized per-claim deployment regret and from the log loss of a misspecified forecast.
7.7
Comparing budgets on a common reference scale
Definition 1 (Budget frontier and allocation regret). For a ceiling 𝑏and observed record ℎ, let 𝒜𝑏contain
each feasible fixed set of purchases, including the empty set. The reference frontier is the greatest value of 𝑉1(𝐴∣ℎ)
over 𝐴∈𝒜𝑏with full cohort sharing. Allocation regret is the difference between this frontier and the reference value
of the set selected under the assumed sharing fraction 𝑤.
Writing 𝐴𝑏,𝑤(ℎ) for the chosen set, the two contrasts derived from Definition 1 are
𝐹𝑏(ℎ) = max
𝐴∈𝒜𝑏
𝑉1(𝐴∣ℎ),
𝐿𝑏,𝑤(ℎ) = 𝐹𝑏(ℎ) −𝑉1(𝐴𝑏,𝑤(ℎ) ∣ℎ),
𝐼𝑏(ℎ) = 𝐹𝑏(ℎ) −𝐹𝑏−1(ℎ).
(8)
Proposition 2 (A higher ceiling expands choice). The reference frontier is weakly increasing and its allocation
regret is nonnegative in exact arithmetic.
10

## Page 12

Proof. For 𝑏′ ≥𝑏, every set costing at most 𝑏satisfies the ceiling 𝑏′ and the same fresh-cohort constraint. Hence
𝒜𝑏⊆𝒜𝑏′ and maximizing the same function over the larger set cannot reduce its value. The misspecified planner
still selects a member of 𝒜𝑏. Its full-sharing valuation is therefore bounded by 𝐹𝑏(ℎ). Nested feasible sets impose
neither nested maximizing sets nor diminishing increments.
We evaluate eq. 8 at ceilings zero through six and sharing fractions 0, 0.5 and 1 using 48 histories from seeds 32 through
79. For each history and fraction we enumerate feasible subsets once, score each set using the prospective Gaussian
value, and filter the menu at each ceiling. At every ceiling both planners value the same feasible action set using
historical estimates with the same marginal measurement variances. The evaluator then prices both selected plans
under full sharing. Standard errors summarize matched history-level scores or contrasts as their sample standard
deviation divided by
√
48. The two measurements have a common utility scale. Increments measure the expected
benefit of relaxing the ceiling. Regret measures the opportunity cost of choosing under a different covariance at a
given ceiling.
7.8
An exact variance floor under reuse
A scalar control removes the laboratory and context-transfer terms and starts from a unit prior variance. It com-
pares 𝑛Gaussian measurements of one effect when the cohort component with variance 𝑐is shared across them or
independently drawn for each. Each row retains the same marginal noise 𝑐+ 𝑟and independent residual variance
𝑟. The sample mean is suﬀicient in this exchangeable normal design. Its noise variance is 𝑐+ 𝑟/𝑛under reuse and
(𝑐+ 𝑟)/𝑛across distinct cohorts. Adding precisions gives the posterior variance for mean noise 𝑠.
𝑉(𝑠) =
𝑠
1 + 𝑠.
(9)
Proposition 3 (Irreducible uncertainty under cohort reuse). With positive 𝑐and 𝑟and 𝑛> 1, 𝑉(𝑐+ 𝑟/𝑛) >
𝑉(𝑐) and 𝑉(𝑐+ 𝑟/𝑛) > 𝑉((𝑐+ 𝑟)/𝑛). The inequalities hold for a unit-variance prior and the model in eq. 9.
By Proposition 3, increasing the number of reports with reused samples can reduce independent residual noise while
leaving a positive variance floor. We check the exact suﬀicient-mean calculation against the production Gaussian
posterior for 𝑛in {1, 2, 4, 8, 16} and three shared-private variance pairs. The one-report arm controls for any change
in marginal precision. These design rows are outside the fixed funding menu and carry no study costs.
7.9
What is a second measurement worth?
The state denotes transfer of one claim. A second analysis of shared data can duplicate evidence. The two channels
omit covariance between multiple claims and the allocation of a common budget.
We use an auxiliary binary model to separate the value of deciding when to read from the value of a particular
domain policy. The first opportunity uses the repeat channel conditional on the original positive signal. The last
uses the fresh channel. The state persists. An unavailable report is observed, whereas skipping yields no signal. Let
𝑏be the predicted probability of the first state at the final opportunity, 𝐻binary entropy in nats and 𝑐the price of
the final reading. If 𝑏𝑦denotes the posterior after observing 𝑦, the minimum expected terminal loss is
𝑉(𝑏) = min
⎧
{
⎨
{
⎩
𝐻(𝑏), 𝑐+
∑
𝑦∶𝑝(𝑦)>0
𝑝(𝑦)𝐻(𝑏𝑦)
⎫
}
⎬
}
⎭
.
(10)
We compare buying the first reading with skipping it, adding the first fee only on purchase. We integrate over all
possible reports and propagate each posterior through the transition before evaluating 𝑉. A fixed schedule commits
to both decisions at the outset. Independent enumeration of hidden paths checks the solution for every fee pair.
Both fees scale together from zero through eight times their base values.
7.10
Independent simulation protocol
The validation protocol separates the aims, data-generating mechanisms, estimands, methods and performance mea-
sures [Morris et al., 2019]. A second implementation draws each world. Both policies receive the same admissible
observations. A second evaluator reconstructs charges and recovery from the realized decisions. The experiment
shares model assumptions and policy definitions with the earlier study.
11

## Page 13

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
(11)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
No policy bought a provenance audit in either regime. The fixed covariance-aware and independence rules earned
identical deployment utility in each matched world, although their probability scores differed. The available audit
has a price and an observation model, but these runs cannot attribute a gain to its use.
8.1
Contingent purchases under delivery disruption
The gap is the mean utility of the contingent policy minus that of the best fixed policy. Parentheses give the paired
standard error.
Regime
Worlds
Best fixed
Replanning
Contingent
Gap (SE)
Standard
delivery
64
0.43789
0.43086
0.39453
−0.04336
(0.03649)
Disrupted
delivery
128
0.33848
0.33848
0.34141
+0.00293
(0.03221)
The scores are realized net deployment utilities. In the two-negative development history, the best fixed plan buys
a direct target study. Its expected value is 0.10135. The contingent plan begins with reanalysis and attains 0.13027
under the specified likelihood. The continuation differs between its two reports. Across held-out worlds, the average
terminal Brier score was 0.15042 for fixed allocation and 0.15760 for contingent allocation. Deployment utility and
Brier loss credit different outcomes.
At fixed positive effect, half overlap leaves the reuse report’s positive marginal probability at 0.68. Its covariance
with the historical report is 0.02. A known missing report has zero total-variation effect on the posterior in this
model. These checks distinguish study informativeness from delivery.
8.2
Which evidence reduces alpha’s target variance?
The initial six-unit problem has 53 feasible subsets, including stopping. Using covariance-aware inference, the alpha
forecast variance after the four historical estimates was 0.3675 squared effect units. Adding a reanalysis of the original
cohort reduced it to 0.3581, an independent source sample reduced it to 0.2927, and an assessment in the target
context reduced it to 0.1684. The gains are conditional on the specified observation precisions, cohort memberships,
and prior. The target study reduces both population and transfer uncertainty, whereas the source study measures
the source effect and can improve inference about shared nuisance offsets.
8.3
Matched outcomes
All three policies spent six units in every pilot world. The first three rows report their marginal forecast and decision
scores. The last two rows compare predetermined designs at three units with identical covariance-aware inference.
Lower log loss and deployment regret are favorable. Coverage is the observed fraction of claims in their nominal 90%
intervals.
12

## Page 14

Design or policy
Spend
Log loss (nats per
claim)
90% coverage
Deployment regret
(effect units per
claim)
Independent pooling
6
0.801
0.833
0.092
Covariance-aware
fixed
6
0.715
0.867
0.071
Covariance-aware
adaptive
6
0.790
0.867
0.083
Three reanalyses
3
0.986
0.867
0.166
One fresh alpha
study
3
0.912
0.833
0.127
The paired fixed-minus-independent log-loss difference was −0.086 nats per claim with a world-level standard error
of 0.060. Adaptive-minus-fixed was +0.075 with a standard error of 0.058. The three-unit fresh-minus-reanalysis
difference was −0.074 with a standard error of 0.069. The fresh sample directed the three-unit budget to one claim,
while the reanalyses spread that budget across the claim set. The observed scores measure the consequences of these
specific allocations for this sample of worlds.
Each row subtracts the right design’s log loss from the left’s. We report the range of mean differences after omitting
one world at a time, in nats per claim. The last column gives the fewest deletions that erase the lead.
Contrast
Left wins
Omit one world
Deletions
Fixed minus independent
6 of 10
−0.113 to −0.041
3
Adaptive minus fixed
3 of 10
0.033 to 0.087
2
Fresh minus reanalysis
5 of 10
−0.105 to −0.041
3
The adaptive and fixed rules tied in five worlds. The fixed rule’s mean advantage over adaptive reversed when we
omitted seeds 0 and 4, giving adaptive-minus-fixed log loss of −0.0108 nats per claim among the other eight worlds.
No single omission changed any contrast’s sign. The fresh sample won only half the worlds, so its lower mean loss
reflects the magnitude of its better forecasts in those worlds.
In the seed 17 replay, the adaptive policy reanalyzed beta, reanalyzed alpha, and assessed alpha in the target context
before stopping. Its terminal alpha forecast mean was −0.655 and its interval was [−1.318, 0.009]. The independent
scorer recovered the mean log loss of 0.665502219696 within the declared 10−12 numerical tolerance.
Seed 17’s
selected studies, forecasts, and scores are recorded under replay in evidence/pilot.json. The pilot contrasts and
fixed-spend alternatives are under pilot and equal_spend.
8.4
Sensitivity to assumed cohort dependence
Ignoring shared cohort error changed 7 of 10 fixed plans. Retaining three quarters of the shared variance changed 2.
The mean reference loss at zero sharing was 0.007838 effect units. The table uses the same ten published histories
for each weight. The alpha variance depends on the observation design alone. Losses are expected effects summed
across claims before aggregating across histories.
Shared fraction
Alpha variance
Plans changed
Mean loss
Maximum loss
0
0.326339
7
0.007838
0.032304
0.25
0.338615
5
0.004097
0.026259
0.50
0.349414
3
0.000891
0.008366
0.75
0.358984
2
0.000580
0.005703
1
0.367518
0
0
0
In the largest loss at zero sharing, seed 4, the diagonal planner purchased reanalyses of alpha and gamma plus a
target study of beta. The reference planner kept the gamma reanalysis, substituted a beta reanalysis and allocated
the target study to alpha. Both spent six units. The following influence plot refers to the separate paired comparison
of realized log loss.
13

## Page 15

8.5
A budget frontier and the cost of an incorrect covariance
Ceiling
Reference value
Gain from previous
ceiling (SE)
Regret, zero sharing
(SE)
Plans changed, zero
sharing
0
0.00000
—
0.00000 (0.00000)
0
1
0.02898
0.02898 (0.00309)
0.00212 (0.00077)
12
2
0.04307
0.01409 (0.00205)
0.00163 (0.00053)
18
3
0.06359
0.02052 (0.00263)
0.00853 (0.00233)
17
4
0.12221
0.05862 (0.00179)
0.00622 (0.00211)
11
5
0.13723
0.01502 (0.00230)
0.00522 (0.00161)
16
6
0.14398
0.00675 (0.00110)
0.00677 (0.00186)
19
Values sum expected deployment gains across claims in standardized effect units. They average over 48 matched
histories.
Regret peaked at ceiling three even though the most plans changed at ceiling six.
At budget three,
restoring half of the shared error reduced mean reference regret by 0.00603 effect units (paired SE 0.00218). The
largest incremental value was at ceiling four, the first at which a target-context study is affordable.
Example 1 (A larger budget can replace earlier purchases). In seed 32, the full-sharing planner selected
three reanalyses at ceiling three. At ceiling four it selected a single assessment of gamma in the target context. This
is a comparison of two fixed commitments on the same history.
The substitution in Example 1 is compatible with the larger frontier value in Proposition 2. The per-history actions,
costs and valuations are retained in the extension evidence.
8.6
Shared sampling error survives higher report counts
For unit shared and residual noise variance, the two designs agreed with a single report at variance 2/3. At sixteen
reports the numerical matrix calculation agreed with the exact scalar variances 17/33 for one reused cohort and 1/9
for distinct cohorts, in squared effect units. The reused-cohort floor is 1/2. With shared noise variance two and
residual variance one, the sixteen-report comparison was 33/49 versus 3/19. Both designs used the same per-report
marginal variance within each comparison. The matrix and scalar calculations agreed over all tested counts and
variance pairs.
8.7
Optional sensing control
At the base fees the best fixed schedule scored 0.531387 nats and the conditional rule scored 0.531387 nats. The
largest reduction on the fee grid was 0.000429 nats at a multiplier of 2. These scores concern prediction of the binary
state under the specified channels. They cannot be converted to the domain outcome.
14

## Page 16

Figure 5: Fewer necessary deletions indicate a ranking that depends more on particular paired fixture worlds.
Figure 6: Mean reference allocation regret from ignoring cohort dependence, by budget ceiling, across 48 matched
histories.
9
Interpretation of the original control
The finite tree makes the option to branch explicit. The two-negative history has a positive expected difference under
the specified model. The two sampled comparisons show limited precision about average realized improvement and
expose how the procurement objective can differ from predictive Brier loss. The comparison with replanning also
separates optimizing a contingent policy at the first purchase from rebuilding a fixed schedule after the purchase.
Shared samples can preserve a large uncertainty component even when reports have matching marginal precision.
The older Gaussian design held those precisions fixed and found that a changed portfolio sometimes sacrificed little
utility. The new experiment extends that mechanism to partial overlap and audit decisions. Its uniformly distributed
15

## Page 17

overlap regimes, binary effects and state-independent missingness are modeling assumptions. The example values do
not establish a real audit price or the optimal distribution of empirical funds.
A validation study should freeze cohort provenance, overlap definitions, protocol dates and access costs before observ-
ing study outcomes. Holding out whole cohort families would test posterior calibration with and without an audit,
while a pilot with randomized follow-up offers could estimate selection and delivery.
Evaluating actual funding
counterfactuals requires observed decision variation or an explicit identification strategy. Predictive and allocation
outcomes should remain on their own declared scales.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
The value of an overlap audit under a funding deadline
Replications that reuse a historical cohort can repeat the same cohort disturbance. Reuse is cheaper than fresh
recruitment, which creates a decision problem when the extent of overlap is unknown. The parent funding study
models uncertain overlap and report delivery. This experiment isolates the price and time consequences of learning
whether the next report would reuse the historical disturbance. Either arm can fund one report or stop after seeing
the historical result.
The historical binary report depends on a latent signed effect 𝜃and symmetric cohort shock 𝑆. A reuse report has
probability 1/2+𝑏𝜃+𝜆𝑂𝑆, where 𝑂indicates cohort overlap. A fresh report uses a different effect sensitivity and an
independent draw without the shock. The overlap audit perfectly classifies 𝑂after a paid delay. The policy computes
the exact expected terminal value of each source under the finite model, including the option to decline deployment.
If 𝑉(𝑎, 𝑜) gives the expected net value of source 𝑎with known overlap 𝑜, then the post-audit planning value is
𝔼𝑂∣𝐻[ max
𝑎∈𝒜(𝑑−𝑡) 𝑉(𝑎, 𝑂)] −𝑐,
(12)
where 𝐻is the historical report, 𝑑is the deadline, 𝑡is the audit delay, and 𝑐is the audit charge. The fixed-source
arm integrates over overlap and selects a source before any audit is released. Both arms choose deployment after
whatever report their schedule purchases.
Matched worlds vary overlap prevalence and price. A delay that consumes the deadline prevents an audit from
informing replication. The conditional option should be valuable when the preferred source differs across overlap
states and the audit remains affordable and timely. Realized net deployment utility and effect-sign Brier loss capture
complementary aspects of the decision.
The binary overlap state and exact audit idealize participant linkage. Empirical validation could use pooled trials
with audited participant identifiers and logged recruitment timelines. An out-of-sample replay would compare real-
ized sourcing costs, posterior calibration, and decision regret against an audited full-information benchmark while
propagating uncertainty from unresolved linkages.
10.1.1
Paired estimates
The comparator is fixed source. The proposed rule is priced audit. The score measures net deployment utility per
funding decision, with higher scores preferred. The difference subtracts the comparator from the proposed rule. The
last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
0.01844
-0.006641
-0.02508
0.0324
33
Mechanism
128
-0.01719
0.0007031
0.01789
0.02156
109
Stress
128
-0.01719
-0.01719
0
0
128
16

## Page 18

All realized scores coincide under stress. The proposed rule improves the score in 0 stress worlds and worsens it in 0.
Stored decision records differ in 0 worlds. The recovery measure is defined as follows. Brier loss on the sign of the
true deployment effect. Its stress means are 0.2109 for the comparator and 0.2109 for the proposal.
Binary evidence and an exact overlap audit simplify actual procurement and reporting.
10.2
Selective disclosure in registered multisite replication
A multisite replication can produce an apparently persuasive record when positive sites report more often than
negative sites. A complete registry exposes the set of missing reports, even when their outcomes remain unavailable.
This experiment compares decision policies that condition on the pattern of disclosure or analyze only the reports
that arrive. Both policies use the same site registry and binary outcomes, so the contrast depends on how missingness
enters the likelihood.
The population effect takes one of two signs before any reports are generated. Sites are conditionally independent
given this sign, and a public site track changes the magnitude of the response signal. For track 𝑗, let 𝜋𝑗(𝜃) be
the chance of a positive local result and let 𝜌𝑗,+ and 𝜌𝑗,−describe disclosure for positive and negative results. An
unreported site has likelihood
𝐿𝑗(missing ∣𝜃) = 𝜋𝑗(𝜃)(1 −𝜌𝑗,+) + (1 −𝜋𝑗(𝜃))(1 −𝜌𝑗,−).
(13)
The registry policy applies this likelihood to missing records and uses the observed outcome and disclosure probabil-
ities for reported records. The available-site policy uses only the outcome likelihood for each delivered report. Both
compare the expected effect with the same deployment threshold. The evaluator measures deployment utility and
calibration against the sampled population sign.
Matched settings include equal disclosure rates, under which missingness contributes a common factor to the exact
likelihood. A stress setting lowers negative disclosure relative to the nominal registry model and makes one site track
less informative. Modeling registry omissions should reduce upward bias when disclosure is calibrated. Calibration
drift may weaken that gain because the true local outcomes at missing sites remain unavailable.
The simulator assumes a complete registry and a simple two-track structure. An empirical benchmark would assemble
preregistered multisite protocols with dates, registered sites, report dispositions, and an independently obtained full
set of outcomes. Disclosure models could be fitted on earlier projects and evaluated on later projects, including a
prespecified outcome-stratified sensitivity analysis for sites that never supply independently recoverable results.
10.2.1
Paired estimates
The comparator is available site only. The proposed rule is registry likelihood. The score measures net deployment
utility per multisite replication, with higher scores preferred. The difference subtracts the comparator from the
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
0.1594
0.3578
0.1984
0.06844
46
Mechanism
128
0.2871
0.2871
0
0
128
Stress
128
-0.2234
0.2625
0.4859
0.05812
60
Under stress the mean favors the proposed rule. The proposed rule improves the score in 60 stress worlds and worsens
it in 8. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Brier loss for the
sign of the population effect. Its stress means are 0.4081 for the comparator and 0.07853 for the proposal.
All sites are registered and conditionally independent given the population effect.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
17

## Page 19

every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
Figure 7: Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard
errors either side of each mean. Panels use separate scales.
10.4
How the advantage changes under stress
A score improvement counts as a win. We estimate the chance of a decisive pair and, conditional on a difference,
the chance of a win. Both probabilities have independent symmetric beta priors with half-unit shapes. The table
gives the posterior predictive probability of a win in a fresh simulation under each setting. When every pair ties, the
conditional win probability stays at its prior.
For the magnitude comparison we orient each score difference 𝑔so positive favors the proposal. We keep the same
seed label 𝑖across the two settings and calculate
𝑠𝑖= 𝑔𝑖,stress −𝑔𝑖,mechanism.
(14)
Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the
mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights
and cannot capture outcomes absent from the simulations.
Study
Mechanism
Stress
Shift
SD
Audit
0.1172
0.001938
−0.01789
0.02139
Registry
0.001938
0.4656
0.4859
0.05766
In the stress setting, the overlap audit and its comparator tie throughout. A registry can still change a deployment
decision when some sites withhold results. The registry study ties throughout the mechanism setting and separates
18

## Page 20

under stress. An external check would need a sampling frame that retains silent sites and a record of when each
report became accessible.
JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
Delay can remove every actionable audit branch. Registry information matters when the chance of disclosure depends
on the result. In the following table, study I measures net funding utility and study II measures net deployment
utility. A positive gain favors the proposed policy. Each row has 512 paired comparisons. SE denotes the Monte
Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.01664
0.01063
74
420
18
I ⋅stress
0
0
0
512
0
II ⋅mechanism
0
0
0
512
0
II ⋅stress
0.349
0.02795
182
294
36
11.1
Study I. Priced and delayed overlap audits
Lin and Sullivan show how shared participants induce dependence among study estimates and develop a method
for combining such estimates [Lin and Sullivan, 2009]. The binary disturbance here represents one consequence of
shared recruitment. A funder can pay to learn whether the next report shares this disturbance before committing
to a replication source.
An independent generator samples the joint distribution over 64 combinations of effect sign, cohort shock, overlap,
historical result and the two potential reports. Some assignments have zero mass. The evaluator reconstructs audit
fees and source prices from the choices, checks whether reports meet the deadline and then charges for the chosen
investigation even if deployment is declined.
Integrating the implemented decisions over the full distribution gives mean development utility 0.01088 for fixed
procurement and 0.01848 with the audit option. In the mechanism setting these utilities are 0.01060 and 0.01766.
In stress each is 0.01060 because the delayed audit leaves no time for another source. Price and delay interact. At
the development overlap rate and a fee of 0.005, increasing the delay from one to two slots lowers the expected gain
from 0.00760 to 0.00230.
To evaluate this mechanism in practice, obtain overlap classifications independently of the funding decision, record
recruitment lead times and assess the cost and accuracy of the audit itself. Compare decisions across randomized
offers of earlier audit access and reserve later cohorts for evaluation.
Stress changed the mean gain by -0.01664 (paired SE 0.01063). The complete policy outputs differed in 245 mechanism
worlds and 0 stress worlds. The recovery endpoint was Brier loss on the sign of the true deployment effect. Its
proposed-minus-comparator contrast was 0.001244 under the mechanism and 0 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.0004873 to 0.0009728. Both positive estimates come entirely from smoothing. No stress win or loss was observed.
11.2
Study II. Registry-aware multisite replication
Andrews and Kasy use systematic replications or collections of studies to identify publication probabilities that depend
on results [Andrews and Kasy, 2017]. This simulation supplies nominal disclosure probabilities and a complete list
of registered sites. Varying the supplied rates tests how errors in external calibration affect a deployment decision,
leaving identification of those rates as a separate empirical task.
The simulator draws a joint outcome and disclosure cell separately for each registered site. For the analytic check,
group the seven sites in each track by counts of positive reports, negative reports and missing reports. Each track
19

## Page 21

has 36 possible count triples, producing 1,296 combinations per effect sign. Weighting the associated decisions by
their multinomial probabilities gives expected utility and Brier loss over the registered population.
Under outcome-independent disclosure the missing report contributes the same factor under either sign. This factor
cancels in the odds. Both rules select the same action throughout the mechanism setting. In stress they disagree with
probability 0.460 and the registry likelihood gains 0.405 utility units on average. That result depends on the assumed
reporting process. A separate calculation varies actual and assumed negative disclosure probabilities between 0.13
and 0.30 at fixed heterogeneity.
A registry study could draw a random audit sample of missing reports and obtain their outcomes before fitting
track-specific reporting rates. Validate on a later registration cohort and quantify sensitivity to unsuccessful audits
and omission of entire sites.
Stress changed the mean gain by 0.349 (paired SE 0.02795). Both policies returned identical outputs under the
mechanism. In stress the posterior or the decision differed in 511 worlds, including 218 changes in deployment. The
recovery endpoint was Brier loss for the sign of the population effect. Its proposed-minus-comparator contrast was
-1.437e-18 under the mechanism and -0.2293 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.3549 to 0.3544.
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
(15)
The effect in eq. 15 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
12.1
Priced and delayed overlap audits
Can quicker audit delivery alter the allocation even with audit fees fixed? The diagnostic changes audit_delay from
3 to 1. We measure gain in net deployment utility per funding decision.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
−0.005254 (0.01396)
69
411
32
175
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
Stress minus mechanism was 0.005254 (0.01396). Restoration minus stress was 0 (0). The recovery endpoint was
brier loss on the sign of the true deployment effect. Its stress difference, proposed minus baseline, was 0 (0).
The stress sample gave no evidence that pricing the audit affected terminal utility. Shortening the delay alone left
every score tied. With price and overlap still at their stressed values, this comparison cannot attribute the tie to the
delivery deadline.
20

## Page 22

Decision boundary. For a fixed source and a feasible final audit with two deployment actions, buying the audit
strictly improves optimal expected utility exactly when each fixed action’s total regret across reports exceeds the
audit fee. This comparison holds later purchase options fixed.
12.2
Registry-aware multisite replication
Does visibility of negative findings improve recovery when the decision rule still expects selective disclosure? The
diagnostic changes publish_negative from 0.13 to 0.9. We measure gain in net deployment utility per multisite
replication.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0 (0)
0
512
0
369
Stress
0.4504 (0.02791)
219
268
25
268
Restored
−0.02129 (0.01066)
9
478
25
452
Stress minus mechanism was 0.4504 (0.02791).
Restoration minus stress was −0.4717 (0.02776).
The recovery
endpoint was brier loss for the sign of the population effect. Its stress difference, proposed minus baseline, was
−0.2835 (0.01705).
The registry model benefited when negative results were hardest to see. Restoring their reporting rate while retaining
the policy assumptions removed that advantage. A more complete registry can expose a misspecified selection model.
Decision boundary. Within one disclosure track, a missing result is more likely under a negative effect than a
positive effect if positive findings are more common under the positive effect and more likely to be published. Equal
reporting rates erase this evidence.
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
(16)
The interaction in eq. 16 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
13.2
Overlap audit
Does faster audit delivery matter when the audit is free?
The proposal priced_audit competes with fixed_source. Gain is measured in net deployment utility per funding
decision. The two gain columns vary audit_price.
21

## Page 23

Audit delay
Original 0.07, gain (SE)
Alternate 0.0, gain (SE)
3
0 (0)
0 (0)
2
0 (0)
0 (0)
1
0 (0)
0.0021094 (0.0070203)
The original endpoint change was 0 (0). The alternative change was 0.0021094 (0.0070203). Their paired interaction
was 0.0021094 (0.0070203) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 0
labels, the pair of policy outputs for 0 and the pair of scores for 0. The gain changed for 0 labels. The winning policy
switched strictly for 0. A policy output can include a probability even when the terminal action stays the same.
Shorter waits alone leave the paid audit unused. With no fee and a one-period wait, the policies emit different records
on 270 labels. Enumerating the 64 potential paths gives an expected gain of 0.003114 utility units there and zero at
the other five cells. The simulation estimate is small beside its sampling error.
13.3
Missing site reports
Does a policy assuming nearly complete disclosure survive selective reporting?
The proposal registry_likelihood competes with available_site_only. Gain is measured in net deployment
utility per multisite replication. The two gain columns vary policy_publish_negative.
Publish negative
Original 0.3, gain (SE)
Alternate 0.9, gain (SE)
0.13
0.45039 (0.027912)
0.11064 (0.015217)
0.3225
0.25508 (0.025202)
0.079199 (0.013132)
0.515
0.090137 (0.020356)
0.034277 (0.0090188)
0.7075
0.0047852 (0.015432)
0.0074219 (0.007006)
0.9
-0.021289 (0.01066)
0.002832 (0.0035854)
The original endpoint change was -0.47168 (0.027759). The alternative change was -0.10781 (0.015672). Their paired
interaction was 0.36387 (0.026153) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for
504 labels, the pair of policy outputs for 504 and the pair of scores for 264. The gain changed for 254 labels. The
winning policy switched strictly for 0. A policy output can include a probability even when the terminal action stays
the same.
At the original assumed disclosure rate the registry rule goes from a substantial advantage to a small disadvantage
as negative findings become observable. A rule expecting 90% disclosure has a much flatter profile. The registry
likelihood is sensitive to its reporting assumptions even with the same realized site outcomes.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
13.4
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(17)
The equivalence in eq. 17 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
22

## Page 24

13.5
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(18)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 18 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
3
0
Stress
0
201
Restored
0
13
In the first mechanism setting, three targeted omissions suﬀice to erase the baseline’s net utility lead. Both stressed
policies and their restored versions tie on the two means. In the second study, the proposal’s stress advantage requires
201 omissions to erase, while the restored baseline advantage requires 13. The mechanism score ties and its recovery
difference of about −1.43e−18 is numerically negligible.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Two kinds of uncertainty in a registry
An overlap audit matters only if its answer can change the funding choice enough to cover its fee. Disclosure creates
a separate identification problem. Andrews and Kasy use systematic replications or distributions across studies to
learn how publication depends on results [Andrews and Kasy, 2017]. The simulated decision maker instead receives
a reporting model. The reversal after negative reports become more visible shows the cost of keeping that model
fixed when reporting changes. It supplies no estimate of the actual selection process.
A useful audit would start with a prospective roster of eligible sites, including sites that never submit a result. Record
recruitment overlap, completion dates, disclosure dates and the decision deadline separately. An unfinished study
and a completed but undisclosed study produce the same public silence. Obtaining completion status independently
makes it possible to test a competing administrative-delay model without inferring the sign of a missing result from
its absence.
Before opening later outcomes, freeze the audit price, the forecast for each site and the rule that turns a forecast into
a funding choice. Compare overlap information delivered on time with the same information deliberately masked in
a retrospective replay. Evaluate the reporting model on a later registration cohort using independently recovered
outcomes. Reject the proposed value of silence if it disappears among completed studies after accounting for reporting
delay. If missing outcomes cannot be recovered, report the range of decisions under both extreme sign assignments
and identify choices that remain unresolved.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for fixed from the mean for adaptive within matched worlds.
The endpoints measure net deployment utility per world. The ordered ledgers retain ties and the scores of the alterna-
tive policies. Apparent differences across the opening figures and this comparison may reflect different environments
or different outcome definitions.
23

## Page 25

Figure 8: Mean net deployment utility per world across the held-out worlds. Higher values are preferred. The first
two rows form the paired comparison.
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
24

## Page 26

14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address audit deadline and random disclosure. The ontology bridge resolves the hidden
state, observation and action roles. Outcome denotes the evaluator output in the executable study graph. The
ontology bridge leaves that role undeclared.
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
25

## Page 27

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Isaiah Andrews and Maximilian Kasy. Identification of and correction for publication bias. Working Paper 23298,
National Bureau of Economic Research, 2017.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Mike W.-L. Cheung. A guide to conducting a meta-analysis with non-independent effect sizes. Neuropsychology
Review, 29(4):387–396, 2019. doi: 10.1007/s11065-019-09415-6.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
Michael Gordon, Domenico Viganola, Anna Dreber, Magnus Johannesson, and Thomas Pfeiffer.
Predicting
replicability—analysis of survey and prediction market data from large-scale forecasting projects. PLOS ONE,
16(4):e0248780, 2021. doi: 10.1371/journal.pone.0248780.
Peder Mortvedt Isager, Robbie C. M. van Aert, Štěpán Bahník, Mark J. Brandt, K. Andrew DeSoto, Roger Giner-
Sorolla, Joachim I. Krueger, Marco Perugini, Ivan Ropovik, Anna E. van ’t Veer, Marek Vranka, and Daniël
Lakens. Deciding what to replicate: A decision model for replication study selection under resource and knowledge
constraints. Psychological Methods, 28(2):438–451, 2023. doi: 10.1037/met0000438.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Dan-Yu Lin and Patrick F. Sullivan. Meta-analysis of genome-wide association studies with overlapping subjects.
American Journal of Human Genetics, 85(6):862–872, 2009. doi: 10.1016/j.ajhg.2009.11.001.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Howard Raiffa and Robert Schlaifer. Applied Statistical Decision Theory. Division of Research, Graduate School of
Business Administration, Harvard University, Boston, 1961. URL https://gwern.net/doc/statistics/decision/1961-
raiffa-appliedstatisticaldecisiontheory.pdf.
26


---
*Extraction method: pymupdf*
