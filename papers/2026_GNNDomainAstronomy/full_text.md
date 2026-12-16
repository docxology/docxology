# Full Text: Transient follow-up and population inference under selective observation

> Extracted from `gnn-domain-astronomy.pdf`

---

## Page 1

Transient follow-up and population
inference under selective observation
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247908

## Page 2

1
Class-balanced log loss
Figure 1: The score averages slow- and fast-class losses with equal weight across the matched worlds.

## Page 3

2
Recall of the fast class
Figure 2: The recall calculation uses the same fast sources for each policy and counts every terminal classification.
2

## Page 4

3
Sources without an attempt
Figure 3: This metric counts sources whose visibility closed before the policy attempted an exposure.
3

## Page 5

4
Exposure time used
Figure 4: Every policy has the same budget ceiling and pays for attempted exposures with missing results.
4

## Page 6

Contents
1
Class-balanced log loss
1
2
Recall of the fast class
2
3
Sources without an attempt
3
4
Exposure time used
4
5
Abstract
7
6
Introduction
7
6.1
Actionable measurements and representative follow-up . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
8
7.1
Source and acquisition model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Deadlines and policy families
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Retry under shared weather . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Earlier fixed-template experiment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8
Results
9
8.1
Deadline decisions under persistent weather . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Earlier controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Interpretation of the original control
10
10 Two linked experiments
11
10.1 Contingent telescope scheduling with delayed releases
. . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Estimating transient prevalence from selected spectra
. . . . . . . . . . . . . . . . . . . . . . . . . . .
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
11.1 Study I. Scheduling with delayed photometry . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
11.2 Study II. Transient prevalence under spectroscopic selection . . . . . . . . . . . . . . . . . . . . . . . .
14
12 Prospective replication and sensitivity
15
12.1 Scheduling with delayed photometry . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
12.2 Transient prevalence under spectroscopic selection
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13 Exploratory sensitivity of the comparisons
16
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.2 Queue loss avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.3 Prevalence error avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.6 A useful spectrum for an object can be a poor sample of the sky
. . . . . . . . . . . . . . . . . . . . .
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
A spectrum can resolve the class of one transient and still leave the survey with a biased estimate of class prevalence.
We compared contingent and rolling exposure schedules, then examined inference under selective spectroscopy. The
preregistered replication used 512 fresh synthetic pairs per study. Under tight deadlines the scheduling policies tied
on every queue, even after earlier release of observations. In the survey model, correcting for selective follow-up
reduced squared prevalence error by 0.006412 under stress (paired standard error 0.0009172). Increasing coverage
of faint events increased the estimated advantage of the correction. The scheduling result concerns decisions that
remained available within a finite queue. The survey result depends on the probability of obtaining a class label
across the target population.
6
Introduction
Sparse early photometry can admit several combinations of light-curve phase, brightness, color and decline rate. A
decision to revisit one target consumes a window in which another target might expire scientifically. Prior work has
used uncertainty or information criteria to prioritize spectroscopic follow-up [Astudillo et al., 2020]. The PLAsTiCC
metric work examines probabilistic scores for imbalanced transient classes and varying scientific priorities [Malz et al.,
2019]. Here the requested follow-up is additional photometry, and the terminal action is to classify or abstain before
a source-specific deadline.
Target-of-opportunity plans can adapt after earlier telescope observations [Almualla et al., 2020]. When bad weather
persists, a fixed single-visit outage probability is insuﬀicient to predict the value of waiting for a retry. Censored
nondetections also constrain flux, unlike an exposure lost to weather. A no-exposure window and a pending exposure
produce neither a flux likelihood nor a weather reading.
The generative study measures these distinctions in a single queue. It compares four acquisition rules that use the
same source and weather beliefs but differ in which future decisions they plan. The earlier three-source template
experiment remains a control for visibility and deadline changes. Its balanced class losses and expected information
use different objectives from the present classification cost.
6.1
Actionable measurements and representative follow-up
Information-based prioritization has been proposed for choosing spectroscopic follow-up [Astudillo et al., 2020],
while target-of-opportunity research studies schedules that adapt as observations arrive [Almualla et al., 2020]. The
scheduling experiment evaluates a narrower question for photometry. It holds the outcome channel and terminal
objective fixed while changing whether the scheduler values later contingent actions and report releases. Development
and stress scores tie. The mechanism experiment changes the initial choice in 78 of 128 worlds. Each arm books
229 exposures.
The realized loss difference is 0.00781 with paired standard error 0.0327.
The tested deadlines
and action caps may leave too little actionable flexibility for planning ahead, or the chosen scenarios may make
immediate and future-aware values favor the same exposures. Equality of recorded scores alone cannot distinguish
those explanations.
The prevalence experiment instead treats the follow-up selector as a sampling mechanism. It compares the classified
spectroscopic sample with inverse inclusion weighting under a calibrated selection function. The weighted estimator
has lower mean loss in the two held-out conditions, and a higher mean loss in development. This pattern is compatible
with a bias reduction offset by increased variance when the selection distortion is small. The PLAsTiCC metric
work emphasizes how transient evaluation depends on the scientific objective and class composition [Malz et al.,
2019]. A discriminating validation would replay timestamped telescope logs across a wider range of release windows,
and independently randomize a small audit sample of faint candidates. The latter would allow separate checks of
propensity calibration and the population fraction inferred from weighted labels.
6.2
Two questions for independent validation
When do contingent and rolling schedules diverge under exposure caps and release deadlines? Can calibrated follow-
up propensities recover the rapid-transient population fraction? Each question has its own observation process, score,
recovery endpoint and independent generator. The original control provides a separate point of reference.
7

## Page 9

7
Methods
7.1
Source and acquisition model
Two sources have independent priors on rapid or slow fading, two phases, two amplitudes and two color offsets. The
Cartesian grid contains 16 latent states per source. Given class 𝑘, phase 𝜙, amplitude 𝑎and color 𝑐, the two band
means are 𝑎exp[−𝛾𝑘(𝑡+ 𝜙+ 0.35𝑖)](1 ± (𝛿𝑘+ 𝑐)) for target 𝑖. The decline rates are 0.62 and 0.14 per window.
A Gaussian channel with standard deviation 0.14 is binned by band-specific detection and separation thresholds.
Integration below the lower threshold is the censored likelihood, and two bins retain detected flux information.
A single latent weather state is shared by both targets. On each step it remains unchanged with probability 𝜌and
otherwise refreshes from a clear prior 𝜋. The scheduler uses 𝜋= 0.73 and 𝜌= 0.58 throughout. In held-out worlds
those quantities are 0.65 and 0.80, with greater weight on phase offset one and low amplitudes. The generating
weather path is shared across policies. A visited source produces a weather outage or clear photometry. An idle
window changes only the weather predictive belief. A record from window 𝑡is released before decisions in window
𝑡+ 1.
𝑞𝑡+1 = 𝜌𝑞+
𝑡+ (1 −𝜌)𝜋,
𝑝+
𝑖(𝜃) =
𝑝−
𝑖(𝜃)𝐾𝑡,𝑏(𝑦∣𝜃)
∑𝜃′ 𝑝−
𝑖(𝜃′)𝐾𝑡,𝑏(𝑦∣𝜃′).
(1)
Here 𝑞+
𝑡is one after any clear measurement, zero after an outage, and the weather forecast itself after an idle window.
The source update occurs only on a released clear record. Other sources retain their current class and nuisance
beliefs.
7.2
Deadlines and policy families
Definition 1 (Latest scored observing window). A source’s decision window is the last clock at which the
scheduler can incorporate a released observation before issuing its class or abstention.
Under Definition 1, sources close at windows 2 and 4. There are four exposure windows indexed 0 through 3, and an
exposure is feasible only if its release can meet the source deadline. At most one source-band pair fits per window
and each world allows two exposures costing 0.025 loss units apiece. A deadline decision has realized loss one for
error, zero for a correct label, and 0.32 for abstention. The posterior Bayes risk 𝑅𝑖is the lower of 0.32 and one minus
the largest class probability.
𝑉𝑡(𝑏, 𝑞, 𝑟) = ∑
𝑖∶𝑑𝑖=𝑡
𝑅𝑖(𝑏𝑖) + min
𝑎∈𝒜𝑡(𝑟) [𝑐(𝑎) + 𝔼𝑜∣𝑏,𝑞,𝑎[𝑉𝑡+1(𝑏′, 𝑞′, 𝑟−𝑐𝑟(𝑎))]] .
(2)
The fixed rule commits the lowest-risk action sequence at the start.
The myopic rule minimizes the immediate
expected Bayes risk for open sources plus one exposure charge. The rolling rule reoptimizes an action sequence after
each release. The contingent rule solves eq. 2, allowing future choices to vary by every reachable released outcome.
Mean score adds both deadline losses and exposure fees. Recovery is mean class log loss across both sources, including
abstentions. Each paired standard error uses variation at the whole-world level across 64 development and 128 held-
out worlds.
7.3
Retry under shared weather
Proposition 1 (Clear probability after an outage). At a positive-probability first outage, the next visit is clear
with probability (1 −𝜌)𝜋. If the retry and fallback differ only when the next visit is clear, their conditional value
difference is (1 −𝜌)𝜋times their clear-branch difference. Choosing the better feasible continuation cannot lower that
conditional value.
For Proposition 1, the shared-shock law formalized in the domain Lean file gives the normalized clear probability
after an outage. The file also proves nonnegative conditional option value when the fallback remains available. If the
first visit failed, a repeat can succeed only when the weather refreshes and the new draw is clear.
8

## Page 10

7.4
Earlier fixed-template experiment
Proposition 2 (Retry advantage under a shared outage). The two fixed branch rules differ in their information
only when the first visit fails and the second is clear. At unchanged marginal failure probability, their contrast is the
independent-failure contrast multiplied by 1 −𝜌.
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
Deadline decisions under persistent weather
Held-out mean decision loss plus exposure cost is 0.44531 for the fixed schedule, 0.49156 for myopic acquisition, and
0.43938 for both rolling and contingent planning. Rolling and contingency select identical exposures and deadline
decisions in all held-out worlds. The paired cost difference is zero with zero sample standard error, and the devel-
opment sample also gives zero difference. Under the assumed model both policies have expected risk 0.34812. The
equality concerns this action tree with two exposures, so sampling uncertainty alone does not explain the observed
tie.
All four policies average two exposures per held-out world. Rolling and contingent planning average 0.875 abstentions
per source pair, compared with 0.820 for the fixed rule and 0.672 for the myopic rule. Their lower cost relative to the
myopic rule reflects the value of where and when exposures and abstentions occur at this loss scale. Mean held-out
log loss per source is 0.44737 for rolling and contingent, 0.46780 for fixed, and 0.51999 for myopic. The paired scores
and the raw weather and censoring counts come from each rule’s matched world.
An independent conditional calculation takes clear frequency 0.75 and persistence 0.60. The next-clear probability
after an outage is 0.30. Improving the clear-branch value from 0.20 to 0.50 has conditional value 0.09. This establishes
a possible local gain, while the best complete rolling and contingent plans in the main cadence agree.
8.2
Earlier controls
In the fixed-template pilot, the equal-spend deadline advantage changed sign after omitting one world. The plot
retains that influence calculation for comparison with the whole-world evaluation above.
9

## Page 11

Figure 5: The largest and smallest omission contrasts show that one world reverses the deadline advantage.
The prior expected-information study varies the last viable window for a short-lived target. Additional opportunities
can change the benefit of contingency under its information objective and photometry templates.
Figure 6: Fully contingent minus rolling-plan expected class information. All sources have equal weight and the
ceiling is 15 exposure minutes.
9
Interpretation of the original control
The main cadence gives rolling replanning and full contingency enough flexibility to choose the same policy despite
correlated weather and uncertain source properties. The contrast with myopic scheduling shows that planning ahead
can help even when explicitly planning future branches adds no value. A value for the single retry branch and equality
of two overall scheduling policies can both occur because the former holds the rest of the decision pattern fixed.
The synthetic grid, categorical flux bins and weather model make exact planning feasible. Real weather can vary by
field and telescope, and cloudy conditions can produce partially usable measurements. Costs for a wrong rapid or
slow classification may differ, and alert streams have more source varieties and time windows. This study uses equal
target losses and a specified abstention cost. It cannot establish recall for rare transients under operational weather
or class priors.
10

## Page 12

An empirical replay should freeze catalog and alert versions, observability windows, processing delays and the target
deadlines before releasing each observation to the scheduler. Use time-ordered observations and hold out nights or
fields to preserve shared weather dependence. Retain nonrequests, pending visits, outages and clear nondetections
as distinct records. Evaluate decision loss, coverage and class-wise calibration with whole observing runs as the
uncertainty units.
Comparing unexecuted exposures will require a validated observation model or an approved
randomized allocation of spare follow-up slots.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Contingent telescope scheduling with delayed releases
A follow-up queue can commit scarce exposures before it knows which measurements will return in time. We ask
when the first observing choice changes if the telescope plans for those contingencies. A finite simulator contains
two independent transient classes, one telescope, and four observing slots. The sources have separate classification
deadlines. A paid exposure returns a binary photometric indicator in clear weather. Conditional on class, source, and
slot, exposure errors are independent. In the stress setting, the photometric indicator becomes less discriminating
with age. The weather process either retains its current state or redraws from the stationary clear fraction.
Pr(𝑊𝑡+1 = 1 ∣𝑊𝑡= 𝑤) = 𝜌𝑤+ (1 −𝜌)𝜋
(4)
For a source with posterior class probability 𝑞, the terminal decision incurs the least expected loss among either
classification and abstention, namely min(𝑞, 1 −𝑞, 𝑐𝑎) for abstention loss 𝑐𝑎.
Both planners observe the current
weather and condition on acquired measurements whose release clock has elapsed. The planner knows the release
delay and drops options whose releases would miss a deadline. The rolling arm optimizes an open-loop schedule,
executes its first choice, and recalculates at the next slot. The contingent arm evaluates decision branches for future
weather and releases before selecting the current exposure. Both arms pay the same cost per exposure and obey the
same cap.
The comparison uses matched classes, weather paths and potential measurements. A single-exposure development
condition limits the use of contingent retries.
The mechanism condition allows a second exposure.
The stress
condition increases weather persistence and release lag while tightening the early deadline. We expect the additional
exposure to reveal more policy differences, while long lags and tight deadlines should narrow the set of actionable
branches.
The simulation estimates realized loss and posterior error under calibrated channels.
For empirical
validation, independently calibrate release delays and class-conditional photometry on earlier seasons, then evaluate
fixed-cap policies against chronological logs from held-out objects and nights. Weather outages and failed releases
must remain in the denominator. [Almualla et al., 2020]
10.1.1
Paired estimates
The comparator is rolling.
The proposed rule is contingent.
The score measures classification, abstention and
exposure loss per queue, with lower scores preferred. The difference subtracts the comparator from the proposed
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
0.4268
0.4268
0
0
64
Mechanism
128
0.4454
0.4532
0.007812
0.03269
66
Stress
128
0.4684
0.4684
0
0
128
All realized scores coincide under stress. The proposed rule improves the score in 0 stress worlds and worsens it in 0.
Stored decision records differ in 0 worlds. The recovery measure is defined as follows. Mean absolute posterior error
at the two classification deadlines. Its stress means are 0.4155 for the comparator and 0.4155 for the proposal.
11

## Page 13

Two sources and a calibrated symmetric binary photometric channel omit class-dependent censoring.
10.2
Estimating transient prevalence from selected spectra
Spectroscopic samples support class labels for a subset of a survey’s detections. Their class proportions can differ
from those of the detected population when follow-up favors bright sources and classification completeness varies by
type. This simulation asks whether external calibration of both selection factors recovers the rapid-transient fraction
in a new field. The target population is the field’s detected transients. This population quantity serves a different
scientific goal from class-probability scoring in the PLAsTiCC challenge [Malz et al., 2019]. The simulator generates
rapid or slow classes and bright or faint strata conditional on each class. Each object independently enters the
spectroscopic sample with a calibrated inclusion probability (pi_{kb}) for its class (k) and brightness stratum (b).̂
𝜃= ∑𝑏𝑁1𝑏/𝜋1𝑏
∑𝑘,𝑏𝑁𝑘𝑏/𝜋𝑘𝑏
(5)
The policy sees (N_{kb}), the counts with released spectroscopic labels. The weighted estimate divides each cell
count by its inclusion probability before forming a fraction. The baseline computes the rapid fraction directly from the
same spectra. Both use the same fixed fallback when a field yields zero spectra. The shared target is the generating
prevalence under squared error, and the recovery diagnostic compares the estimate with the realized fraction in the
complete simulated field.
The development law makes the selected fraction representative in expectation by equating the two brightness mixes
and removing the class penalty. The mechanistic contrast introduces class-dependent brightness and lower rapid-
source completeness. The stress condition reduces the probability of obtaining a faint spectrum to test whether sparse,
high-weight observations offset the correction. Inverse inclusion weights recover each population cell in expectation
under positive calibrated inclusion. The ratio of those corrected totals can retain finite-sample bias and increasing
variance in sparse fields.
An empirical validation would estimate inclusion on a separate, probability-sampled follow-up subset, including failed
targets, then freeze that calibration before comparing estimates on held-out survey fields. A small adjudicated sample
of faint sources could directly test whether the extrapolation is supported at the lower completeness boundary. The
simulation assumes exact class labels and independent selection after stratification.
10.2.1
Paired estimates
The comparator is spectroscopic fraction.
The proposed rule is weighted fraction.
The score measures squared
prevalence error per survey field, with lower scores preferred. The difference subtracts the comparator from the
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
0.002298
0.002605
0.0003071
0.0002337
0
Mechanism
128
0.008609
0.00364
-0.004969
0.0007477
0
Stress
128
0.02213
0.01613
-0.006
0.001938
3
Under stress the mean favors the proposed rule. The proposed rule improves the score in 102 stress worlds and
worsens it in 23. Stored decision records differ in 125 worlds. The recovery measure is defined as follows. Absolute
error against the realized full-field rapid-transient fraction. Its stress means are 0.149 for the comparator and 0.1004
for the proposal.
The joint selection function is treated as independently calibrated and classification is noiseless.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
12

## Page 14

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
Schedule
0.2192
0.001938
0.007812
0.03243
Prevalence
0.7761
0.7914
0.001031
0.001794
Every stressed scheduling pair ties. The apparent scheduling disadvantage in the first sample disappears under stress.
Full enumeration below reverses the original ranking under the mechanism law. It offers no evidence that contin-
gent scheduling improves the stress outcome. Selection correction retains a positive average benefit for population
13

## Page 15

inference. That contrast depends on the inclusion model for faint sources, which requires independent completeness
measurements.
JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
Enumerating all possible scheduling histories puts the expected saving at just 0.000231 per queue.
Population
estimation remains sensitive to the completeness model for faint objects. In the following table, study I measures
classification and exposure loss and study II measures squared prevalence error. A positive gain favors the proposed
policy. Each row has 512 paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.02588
0.01368
101
323
88
I ⋅stress
0
0
0
512
0
II ⋅mechanism
0.00655
0.0003013
440
0
72
II ⋅stress
0.006155
0.00099
420
2
90
11.1
Study I. Scheduling with delayed photometry
The Zwicky Transient Facility scheduler assigns targets to observing blocks over a night and controls exposure counts
and filter changes [Bellm et al., 2019]. The present model holds telescope logistics fixed and asks how a measurement
released between decisions changes expected classification loss. Scheduling gains here are expressed in that loss, so
they do not imply a higher survey speed.
Four class assignments, sixteen weather paths and 256 potential reading arrays give 16,384 histories per setting.
Summing their probabilities as rational numbers yields unit mass. The validation applies the implemented policies
with their existing numerical tie rules and weighs the resulting costs exactly. Neither scheduler receives unreleased
photometry.
For the mechanism setting, population losses are 0.43869305 for rolling and 0.43846246 for contingent scheduling.
The contingent saving of 0.00023059 reverses the observed disadvantage in the historical sample. Its probability of
improving the outcome is 0.17395 and its probability of worsening it is 0.19809. Larger favorable changes compensate
for their lower frequency. In development and stress the full decision records agree on every history. Under these
discrete laws the probability of a win in either condition is zero, even when a fitted model assigns positive predictive
mass to an unseen win.
A prospective telescope comparison should log forecast revisions, release times and missed exposures.
Hold out
observing nights and evaluate both schedules against a separately calibrated weather and detection model before
requesting a randomized allocation of time.
Stress changed the mean gain by -0.02588 (paired SE 0.01368). The complete policy outputs differed in 393 mechanism
worlds and 0 stress worlds. The recovery endpoint was mean absolute posterior error at the two classification deadlines.
Its proposed-minus-comparator contrast was -0.0112 under the mechanism and 0 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.0004873 to 0.0009728. Both positive estimates come entirely from smoothing. No stress win or loss was observed.
11.2
Study II. Transient prevalence under spectroscopic selection
Horvitz and Thompson showed how unequal inclusion probabilities enter estimation of population totals [Horvitz
and Thompson, 1952]. Here the rapid and overall counts are estimated separately and divided. The denominator is
random, so unbiased estimation of either total does not guarantee an unbiased ratio or accurate interval coverage.
A joint multinomial generator draws class, brightness and inclusion together for each object. The primary quadratic
loss concerns the generating prevalence. The recovery diagnostic concerns the realized class fraction in the field,
which fluctuates around that prevalence even under full follow-up.
14

## Page 16

A sensitivity check multiplies the assumed eﬀiciency for rapid objects by 0.6, 1 or 1.4 without changing the underlying
fields. For each of 64 development fields it also computes a nominal 95 percent normal interval for the generating
prevalence using the linearized inverse-probability ratio and zero weight for objects lacking spectra. All fields support
an interval. With correct eﬀiciency the interval covers the generating value in 59 of 64 mechanism fields and 36 of 64
stress fields. A rare class with large weights can be absent from the spectroscopic sample. The estimated variance can
then be misleadingly small. These frequencies diagnose the approximation over a limited development experiment.
A calibration program would assign some faint objects to deeper follow-up independently of the routine selection
process. Compare estimated eﬀiciency by brightness and class, then measure bias and coverage across independently
observed sky regions.
Stress changed the mean gain by -0.0003953 (paired SE 0.0009295). The complete policy outputs differed in 512
mechanism worlds and 510 stress worlds. The recovery endpoint was absolute error against the realized full-field
rapid-transient fraction. Its proposed-minus-comparator contrast was -0.05454 under the mechanism and -0.04165
under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.8189 to 0.8175.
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
Scheduling with delayed photometry
Can earlier release restore the contingent scheduling advantage when observation deadlines are tight? The diagnostic
changes release_delay from 2 to 1. We measure gain in classification, abstention and exposure loss per queue.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
−0.01172 (0.01226)
76
335
101
222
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
Stress minus mechanism was 0.01172 (0.01226). Restoration minus stress was 0 (0). The recovery endpoint was
mean absolute posterior error at the two classification deadlines. Its stress difference, proposed minus baseline, was
0 (0).
Restoring the release delay alone left the stress comparison tied. Decay, weather persistence and the early deadline
remained in force. The ranking in the mechanism sample is also sensitive to which rare histories were drawn.
Decision boundary. For one target with equal prior odds and a timely symmetric reading, classifying from that
reading beats abstention exactly when the reading error probability plus the exposure cost falls below the abstention
loss. This comparison assumes a free exposure slot.
15

## Page 17

12.2
Transient prevalence under spectroscopic selection
How sensitive is population recovery to sparse follow-up of faint events? The diagnostic changes faint_follow from
0.07 to 0.34. We measure gain in squared prevalence error per survey field.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.006378 (0.0003162)
431
0
81
0
Stress
0.006412 (0.0009172)
433
4
75
0
Restored
0.01227 (0.0004028)
461
0
51
0
Stress minus mechanism was 3.421e−05 (0.0008635).
Restoration minus stress was 0.005858 (0.0008402).
The
recovery endpoint was absolute error against the realized full-field rapid-transient fraction.
Its stress difference,
proposed minus baseline, was −0.04237 (0.003226).
Improving faint-source coverage increased the advantage of weighting in the realized fields. A follow-up design should
record the entire eligibility set because the observed fraction alone does not identify the missing population.
Decision boundary. For two ordered prevalence estimates, the larger has lower squared error when population
prevalence exceeds their midpoint.
Absolute error against the realized field uses the field fraction at that same
boundary, so the two criteria can rank estimates differently.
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
Queue loss avoided
Does allowing just one exposure reveal a scheduling difference?
The proposal contingent competes with rolling. Gain is measured in classification, abstention and exposure loss
per queue. The two gain columns vary capacity.
Release delay
Original 2, gain (SE)
Alternate 1, gain (SE)
2
0 (0)
0 (0)
1
0 (0)
0 (0)
16

## Page 18

The original endpoint change was 0 (0). The alternative change was 0 (0). Their paired interaction was 0 (0) in the
same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 366
labels, the pair of policy outputs for 12 and the pair of scores for 12. The gain changed for 0 labels. The winning
policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the
same.
Earlier delivery changes 366 observation records at capacity two. Twelve labels change their arm scores, with the same
change in each arm. In every cell, enumerating 16,384 weather, class and photometry paths gives zero probability
of different policy records. This tie is structural within the tested laws. Integer release times admit only the two
endpoints.
13.3
Prevalence error avoided
Can broader faint follow-up compensate for class-dependent detection?
The proposal weighted_fraction competes with spectroscopic_fraction. Gain is measured in squared prevalence
error per survey field. The two gain columns vary rapid_efficiency.
Faint follow
Original 0.5, gain (SE)
Alternate 0.7, gain (SE)
0.07
0.0064124 (0.00091717)
0.0041894 (0.0007269)
0.1375
0.012677 (0.00059147)
0.0081121 (0.0004628)
0.205
0.013035 (0.00049805)
0.0078875 (0.00039719)
0.2725
0.012891 (0.0004216)
0.0072409 (0.00033831)
0.34
0.01227 (0.0004028)
0.0063782 (0.00031619)
The original endpoint change was 0.0058579 (0.00084018). The alternative change was 0.0021888 (0.00065719). Their
paired interaction was -0.0036691 (0.00058523) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The winning
policy switched strictly for 84. A policy output can include a probability even when the terminal action stays the
same.
The gain from weighting peaks inside the sampled grid in both eﬀiciency settings. Bringing more faint objects into
follow-up improves access but also changes the composition of the selected sample. The peak shifts from 0.205 to
0.1375 on this grid. These sampled maxima do not estimate an optimal survey policy.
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
13.5
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
17

## Page 19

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
7
301
Stress
0
130
Restored
0
383
In the first mechanism setting, deleting six selected pairs reduces the baseline’s lead to about 1.1e−19 per remaining
pair.
Exact arithmetic on the stored binary values requires a seventh omission to erase it.
The survey estima-
tor’s mechanism advantage survives any 300 omissions. These counts describe the recorded sample and distinguish
numerical residue from a meaningful performance margin.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
A useful spectrum for an object can be a poor sample of the sky
A classification program can direct spectroscopy to objects whose labels are especially informative [Astudillo et al.,
2020]. A prevalence survey needs to account for the objects that such a rule rarely selects. The distinction appears
sharply here. The stressed queue supplied no paired separation between the schedulers, while a sampling correction
reduced error in the estimated class fraction. The queue result places no restriction on the size of the survey bias.
Two explanations for the scheduling ties are worth separating. A deadline can leave only one feasible continuation,
or several continuations can survive while all available reports favor the same one. In a future replay, log the feasible
actions immediately before each decision and the time at which each exposure became informative. Freeze a set of
nights before tuning the policy. Count branches where an alternative action was feasible and a different observation
could have changed its ranking. Earlier reports should matter principally in those branches.
For prevalence, reserve a small probability sample for spectroscopy across brightness strata and record both targeting
and successful classification. A targeted object with an unusable spectrum creates a second selection stage. Compare
the weighted survey estimate with the reserved sample on held-out fields, reporting the largest weights and field-to-
field variability. The inclusion argument requires positive probabilities [Horvitz and Thompson, 1952]. A stratum
with no chance of classification calls for bounds or a narrower target population. Persistent bias among well-covered
strata would challenge the assumed selection model.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for rolling from the mean for contingent within matched
worlds. The endpoints measure decision loss per pair of sources. The ordered ledgers retain ties and the scores of
the alternative policies. Apparent differences across the opening figures and this comparison may reflect different
environments or different outcome definitions.
18

## Page 20

Figure 8: Mean decision loss per pair of sources across the held-out worlds. Lower values are preferred. The first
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
The additional Lean checks address last usable exposure and selection recovers mass. The ontology bridge resolves
the hidden state, observation and action roles. Outcome denotes the evaluator output in the executable study graph.
The ontology bridge leaves that role undeclared.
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
Mouza Almualla, Michael W. Coughlin, Shreya Anand, Khalid Alqassimi, Nidhal Guessoum, and Leo P. Singer.
Dynamic scheduling: Target of opportunity observations of gravitational wave events. Monthly Notices of the
Royal Astronomical Society, 495(4):4366–4371, 2020. doi: 10.1093/mnras/staa1498.
Javiera Astudillo, Pavlos Protopapas, Karim Pichara, and Pablo Huijse. An information theory approach on deciding
spectroscopic follow-ups. The Astronomical Journal, 159(1):16, 2020. doi: 10.3847/1538-3881/ab557d.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
Eric C. Bellm, Shrinivas R. Kulkarni, Tom Barlow, Ulrich Feindt, Matthew J. Graham, Ariel Goobar, Thomas
Kupfer, Chow-Choong Ngeow, Peter Nugent, Eran Ofek, Thomas A. Prince, Reed Riddle, Richard Walters, and
Quan-Zhi Ye. The Zwicky Transient Facility: Surveys and scheduler. Publications of the Astronomical Society of
the Pacific, 131:068003, 2019. doi: 10.1088/1538-3873/ab0c2a.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
D. G. Horvitz and D. J. Thompson. A generalization of sampling without replacement from a finite universe. Journal
of the American Statistical Association, 47(260):663–685, 1952. doi: 10.1080/01621459.1952.10483446.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
A. I. Malz, R. Hložek, T. Allam, A. Bahmanyar, R. Biswas, M. Dai, L. Galbany, E. E. O. Ishida, S. W. Jha,
D. O. Jones, R. Kessler, M. Lochner, A. A. Mahabal, K. S. Mandel, J. R. Martínez-Galarza, J. D. McEwen,
D. Muthukrishna, G. Narayan, H. Peiris, C. M. Peters, K. Ponder, and C. N. Setzer. The photometric LSST
astronomical time-series classification challenge PLAsTiCC: Selection of a performance metric for classification
probabilities balancing diverse science goals. The Astronomical Journal, 158(5):171, 2019. doi: 10.3847/1538-
3881/ab3a2f.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
21


---
*Extraction method: pymupdf*
