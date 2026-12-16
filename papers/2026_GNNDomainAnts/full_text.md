# Full Text: Contact reliability and adaptive allocation in simulated ant colonies

> Extracted from `gnn-domain-ants.pdf`

---

## Page 1

Contact reliability and adaptive allocation in
simulated ant colonies
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247915

## Page 2

1
Work backlog after active removal
Figure 1: The local-cue policies accumulated less unfinished work than the age-only policy.

## Page 3

2
Activation after worker removal
Figure 2: Only the age-only policy activated reserve workers after inactive-worker removal.
2

## Page 4

3
Work in first ten follow-up ticks
Figure 3: The threshold and inferred policies kept pace with the shared sham throughput after active-worker removal.
3

## Page 5

4
Task switches after sham
Figure 4: Age-only scheduling switched workers even when sham handling removed nobody.
4

## Page 6

Contents
1
Work backlog after active removal
1
2
Activation after worker removal
2
3
Work in first ten follow-up ticks
3
4
Task switches after sham
4
5
Abstract
7
6
Introduction
7
6.1
Contact reliability and changing travel opportunities . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
8
7.1
Demand, workflow and removal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Mark lineage and allocation policy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Earlier local recruitment control
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.4
Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8
Results
9
8.1
Colony task scores and pressure recovery . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Earlier removal and repeated-contact controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Interpretation of the original control
10
10 Two linked experiments
11
10.1 Encounter frequency and mark reliability during reserve activation . . . . . . . . . . . . . . . . . . . .
11
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Trail-mediated allocation following an obstruction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
11.1 Study I. Encounter quality and reserve activation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
11.2 Study II. Trail allocation after route disruption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
12 Prospective replication and sensitivity
15
12.1 Encounter quality and reserve activation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
12.2 Trail allocation after route disruption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13 Exploratory sensitivity of the comparisons
16
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
13.2 Task cost saved . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.3 Resource loss avoided
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.6 Distinguishing available workers from informative encounters
. . . . . . . . . . . . . . . . . . . . . . .
18
14 Reproduction and interpretation
19
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
5

## Page 7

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
How does an ant colony respond when available signals become unreliable? We studied two synthetic problems,
allocating workers after removals and choosing routes after a trail becomes obsolete. In a preregistered replication
with 512 fresh paired worlds per study, weighting contact marks by reliability saved 0.06072 task and movement cost
units under stress (paired standard error 0.00752). Inspecting a route saved 0.5837 resource units per tick (0.00095).
Returning to sparser encounters changed the value of weighting marks only slightly. Faster trail decay reduced the
benefit of inspection by allowing obsolete signals to fade sooner. The contrast motivates separate measurements of
encounter opportunities and information quality. Colony-level recovery alone cannot reveal which cues an individual
worker used.
6
Introduction
Worker-removal experiments motivate a specific account of inactivity as reserve labor. Charbonneau, Sasaki and
Dornhaus investigated whether inactive ants take on work after active workers are removed [Charbonneau et al.,
2017]. Their data archive records endpoints that can be used to align later computational studies with observations
[Charbonneau et al., 2018]. In a simulation, the pre-removal history can be shared exactly across arms while the
post-removal controller changes.
Encounter rates have been associated with entry into midden work in harvester ants [Gordon and Mehdiabadi,
1999]. The rate of contacts and the content carried by contacts can both guide a worker. A burst of copied marks
may produce many contacts about unchanged evidence, and a plausible account of reallocation must distinguish
repetition from independent observations. Bayesian local-observation models have been used to organize simulated
ant decisions [Friedman et al., 2021]. Here a common allocation rule consumes beliefs produced by several different
encounter policies.
The study asks whether lineage improves both state recovery and physical reallocation. It includes a controlled
permutation of marks to isolate informational content at fixed contact counts, a count-only control, and a same-
checkpoint sham. Task membership, queue service and return to reserve are recorded separately, because a worker
assignment is not itself evidence of work completed.
6.1
Contact reliability and changing travel opportunities
Worker-removal experiments document that inactive workers can join active tasks after a disturbance [Charbonneau
et al., 2017]. Encounter-rate experiments connect local contacts to the initiation of work [Gordon and Mehdiabadi,
1999]. Together these findings motivate separating how often an ant receives a signal from how useful its content
is. The reserve experiment holds the removal and demand draws shared between policies and changes how each
channel’s marks enter the allocation belief. In the paired runs the calibrated policy improves the mean primary score
in all three settings, with a smaller difference under stress than under the mechanism condition. The experiment
stipulates known channel quality. It cannot distinguish whether an ant learns reliability, detects channel identity
directly, or relies on another correlate of task demand.
The trail experiment shifts the question from reserve labor to allocation between routes after obstruction. Fresh
private inspections supplement persistent trail evidence, while modeled deposition is shared rather than driven by
each tested policy. Its mean advantage grows under the specified obstruction. This pattern could reflect the age
of the trail signal or a broader preference for exploration during disturbance. A discriminating field design would
manipulate trail persistence and route yield independently, hold encounter opportunities constant, and observe
individual switching alongside service at the colony level. Crossing worker removal with independently varied contact
information would test whether the same reliability response generalizes across the two tasks.
6.2
Two questions for independent validation
Does calibrating contact marks improve reserve activation across encounter rates and worker removals? Can fresh
inspections reduce the cost of following persistent trails when a route deteriorates?
Each question has its own
observation process, score, recovery endpoint and independent generator. The original control provides a separate
point of reference.
7

## Page 9

7
Methods
7.1
Demand, workflow and removal
Two zones independently transition between low and high task pressure. Given pressure, the number of arrivals in
a tick is binomial over five opportunities with probabilities 0.18 and 0.69. The development transition probabilities
are 0.16 for low to high and 0.77 for high to high. The held-out generator uses longer expected high bursts, more
duplication, lower mark accuracy, and changed capacities for two workers. The policy filter retains the development
law. Exogenous capacity and readiness, task arrivals, queue noise and encounter marks are shared across policies.
Definition 1 (Reserve worker and assignment). A reserve worker is on the active roster but assigned to neither
task zone. Activation places a reserve worker in a task zone after one movement tick. Service requires that work is
available and the worker is ready.
By Definition 1, staﬀing and completed tasks are distinct. Eight workers have heterogeneous capacities by task and
initially occupy two tasks and the reserve pool. The first seven ticks use common fixed starting positions. At tick
seven two active workers are removed before observations and movement, and the same removal applies across policy
arms. The sham replay retains the original roster. Workers can travel between tasks or return to reserve, and a
moving worker supplies no service that tick. Each task serves available work up to the total capacity of its ready
workers.
𝐹𝑖𝑡= min(𝑄𝑖𝑡+ 𝐴𝑖𝑡, 𝐶𝑖𝑡),
𝑄𝑖,𝑡+1 = 𝑄𝑖𝑡+ 𝐴𝑖𝑡−𝐹𝑖𝑡.
(1)
The retained queues, service counts and arrival totals are checked against eq. 1 from the shared checkpoint through
the end of the run.
7.2
Mark lineage and allocation policy
One or two sources contact each zone per tick, independently of hidden task pressure. A source with mark accuracy
𝛼carries a single noisy high or low reading and emits one or three exact packets. The policy receives these messages
and a noisy clipped queue cue. It models the mark likelihood separately and uses the queue cue in the movement
rule to avoid treating a policy-affected queue as an independent observation of latent pressure.
𝑏𝑡(𝑠) ∝𝑏−
𝑡(𝑠) ∏
ℓ∈ℒ𝑡
𝑃(𝑀ℓ𝑡= 𝑚ℓ𝑡∣𝑠).
(2)
The lineage arm uses one factor per distinct source in eq. 2.
Packet counting uses one factor per packet.
The
frequency arm keeps the count and no mark likelihood because the count is independent of pressure by design. The
shuffled arm permutes labels within each task and multiplicity stratum after the checkpoint, preserving every per-tick
contact count, packet ancestry and the marginal packet histogram. It uses the same lineage inference with these
reassigned labels.
The allocation rule evaluates one worker relocation at a time against staying put. It forecasts available work from the
noisy cue and filtered arrivals and trades predicted shortage against active staﬀing and moving. Surviving workers
may retain their roles or move, and no removed worker can reenter.
The score is task backlog summed across
ticks plus 0.65 per move and 0.22 per active worker-tick. Recovery measures pressure Brier loss, and a secondary
descriptive measure records the first three-tick window attaining 80% of pre-removal work rate. Incomplete recovery
remains censored at the horizon.
Proposition 1 (Exact copies preserve the posterior).
If the likelihood of an exact-copy tuple equals the
likelihood of its first mark in every state, then a positive-probability tuple and the original mark yield the same
posterior.
The domain Lean file proves Proposition 1 by equality of likelihood and predictive normalizers and proves conservation
of queue mass in eq. 1. The paired experiment uses 64 development and 128 held-out colony worlds. Standard errors
are computed from colony-level paired score differences.
8

## Page 10

7.3
Earlier local recruitment control
Proposition 2 (A copied quiet label can trigger recruitment without adding information). An exact
copy of a binary effort label leaves its likelihood ratio unchanged. With queue cue two, one quiet label or a known
copy of it gives a high-need probability of 3/5. Treating the copy as independent yields 9/13. The authored switching
threshold of 0.65 lies between these scores.
7.4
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
Colony task scores and pressure recovery
On held-out colonies the lineage rule averages 111.98 credits, compared with 113.42 under packet counting and 125.16
when frequency provides no independent state information. The paired differences are −1.44 credits (standard error
1.73) and −13.18 credits (standard error 1.50), respectively. Development lineage-minus-packet cost is −0.45 credits
(standard error 1.10). Against packet counting the result is compatible with a small difference in queue-and-movement
cost despite a stronger change in demand recovery.
The lineage rule reduces held-out Brier loss from 0.19583 to 0.14712, a paired reduction of 0.04871 (standard error
0.00269). In the same worlds it averages 15.40 moves versus 15.83 for packet counting, while the policies complete
93.96 and 94.09 tasks. The average recorded work-rate recovery occurs at 3.74 ticks under lineage versus 3.70 under
packet counting. The score improvement is not an increase in throughput or an acceleration of this recovery endpoint.
Shuffling task marks while preserving contacts raises the mean lineage score from 111.98 to 117.13, a paired differ-
ence of 5.15 credits (standard error 1.84) favoring intact labels. Under sham removal, lineage scores 78.20 credits.
Removing active workers therefore increases mean cost under the lineage controller by 33.78 credits (standard error
3.94). The two arms share the complete checkpoint before the roster changes, and their mark-based Brier scores
agree because the same marks drive the pressure likelihood.
In the exact-copy microcase three high packets from one source yield posterior 0.8 at a fair prior, exactly as one
packet would. An independently checked queue starts with three waiting tasks, receives four, and retains two after
five completions.
8.2
Earlier removal and repeated-contact controls
The earlier single-queue and focused packet comparisons preserved explicit controls for removal and source duplication.
The following panels report those earlier contrasts on their authored fixtures, using backlog rather than the combined
score.
9

## Page 11

Figure 5: Each bar counts matched series with unequal total backlog after removing active workers.
Figure 6: Mean packet-minus-source backlog contrast after subtracting the sham contrast, across 16 matched removal
histories.
9
Interpretation of the original control
Lineage improves the estimated task regime more consistently than colony cost. A move incurs a loss of immediate
service, and even correct pressure estimates may leave a shortage when worker skill or readiness limits the response.
In this design demand-independent contact counts make it possible to attribute the shuffle contrast to mark content
at fixed frequency. In actual colonies contact counts may themselves convey information, and workers may have
incomplete cues about ancestry.
The held-out worlds vary regime persistence, worker skill, duplication and mark reliability together. Colony means
confound those shifts. The controller observes assignments across tasks and walks a single planned relocation each
tick. A decentralized colony may respond asynchronously to local contact and activity, and the current model uses
fixed skill profiles rather than learning them. The work-rate recovery window is demand-limited and starts at three
ticks by definition, so waiting or low arrivals can move it even if worker response did not improve.
An empirical evaluation would use the archived removal observations for timing and pre-removal activity status
10

## Page 12

[Charbonneau et al., 2018]. To test the mark mechanism prospectively, track task entry and completion separately,
retain contact direction and source IDs, and timestamp queues and work availability. Freeze recruitment predictions
before post-removal observations, hold out complete colonies, and report uncertainty over colonies. Matching the
archive’s observed task endpoints is a separate step from measuring or manipulating mark lineage.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Encounter frequency and mark reliability during reserve activation
Encounter rate can inform task allocation in harvester ants [Gordon and Mehdiabadi, 1999]. Removal experiments
also show that inactive workers can replace active workers [Charbonneau et al., 2017]. We ask whether the reliability
of encounter marks predicts useful reserve deployment after worker removal when encounter frequency varies indepen-
dently. The original colony simulation addresses evidence copied from a common source. Here each opportunity can
generate at most one independent mark, allowing the reliability question to be examined without duplicate evidence.
At each tick, one of two tasks receives three units of work and the other receives one. A symmetric two-state chain
governs the identity of the busier task. Each detected contact emits a binary mark through either a strong or a weak
channel. The colony observes the emitted marks, their channel calibrations and local service capacity. It has no
direct observation of the arrival state or future work. With mark 𝑚𝑗and correct-label probability 𝑎𝑗, the calibrated
assignment sends the reserve to the task favored by the sign of
∑
𝑗
(2𝑚𝑗−1) log
𝑎𝑗
1 −𝑎𝑗
.
(4)
The comparator gives each mark one vote. Both retain the previous assignment at a tie. Unfinished work carries
forward after service, and switching carries a fixed charge.
Each simulated demand history supplies a fully crossed sparse or dense contact process, a cleaner or noisier weak
channel, and an active-removal or sham checkpoint. The eight cells use matched opportunity draws. The primary
score averages backlog plus deployment cost across cells and ticks. Early recovery averages backlog over four ticks
starting at the checkpoint. We predict the largest calibration benefit when meaningful strong marks coexist with
abundant weak marks near chance and service deficits make incorrect deployment costly. Very sparse encounters can
leave both rules without enough evidence.
The model assumes calibrated channel classes and pools the reserve’s action into one assignment. Validation would
combine individual encounter records with the archived worker-removal trajectories [Charbonneau et al., 2018]. In-
dependent annotations would distinguish mark type and subsequent task activity, with repeat contacts clustered
by worker pair. Calibration would use separate colonies from the evaluation set. A blinded scorer would compare
task-specific recovery after sham and active removal while reporting contact-rate strata and uncertainty in channel
reliability.
10.1.1
Paired estimates
The comparator is equal marks. The proposed rule is calibrated marks. The score measures task ticks plus deployment
cost per tick, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last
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
0.6957
0.5922
-0.1035
0.02661
3
Mechanism
128
0.9976
0.7249
-0.2727
0.02139
0
Stress
128
6.573
6.529
-0.04409
0.0154
0
11

## Page 13

Under stress the mean favors the proposed rule. The proposed rule improves the score in 102 stress worlds and
worsens it in 26. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Mean
backlog over the first four ticks from the removal or sham checkpoint. Its stress means are 2.642 for the comparator
and 2.597 for the proposal.
Two task queues, a pooled reserve and known channel calibration idealize individual behavior.
10.2
Trail-mediated allocation following an obstruction
A persistent trail can direct workers toward a consistently rewarding route. After an obstruction, the same trail
can encourage continued allocation to a route whose yield has declined. This study asks whether giving current
route inspections weight alongside trail intensity reduces lost collection during a temporary obstruction. It models a
foraging choice between two routes, with resource yield as the outcome rather than service of an internal task queue.
One route starts with higher expected yield, with its identity randomized by seed. At a fixed checkpoint its expected
yield drops temporarily, allowing the alternative to become more productive. Standardized sentinel trips deposit a
signal after each tick. For route 𝑖, the trail observed at the following tick follows
𝜏𝑖,𝑡+1 = 𝜌𝜏𝑖,𝑡+ (1 −𝜌)𝑦𝑖,𝑡,
(5)
where 𝑦𝑖,𝑡is the route’s expected resource yield and 𝜌is the persistence of the previous trail. The policies can see the
current trail and noisy inspection signals but have no access to true yield or the remaining duration of the disruption.
The trail policy chooses the strongest trail. The inspection policy also weights the current noisy inspections. Both
send the same fixed cohort and face the same obstruction and inspection errors.
The score is expected yield foregone relative to allocating the cohort to the more productive route each tick. The
recovery score restricts this comparison to the first six ticks of the obstruction.
Strong trail persistence should
increase the interval during which a trail points toward the poorer route. An inspection signal should help most
during that interval when the yield difference exceeds the error of an inspection. High inspection error could also
cause unnecessary switching before or after the obstruction.
Standardized deposition holds trail history fixed across the comparisons. Natural trails change as recruited foragers
take the route, which can create reinforcing feedback omitted here. Validation would randomly assign an obstruction
to one of two otherwise matched food routes. Independent measurements would track trail strength, recent return
loads, route traﬀic and time to renewed collection. Retention and inspection error would be estimated on separate
trials. The held-out test would compare resource collection in the first six observation intervals and assess whether
deposition feedback explains deviations from the prediction.
10.2.1
Paired estimates
The comparator is trail following. The proposed rule is inspection blend. The score measures resource units foregone
per tick, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last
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
0.1089
0.03348
-0.07545
0.002018
0
Mechanism
128
0.2232
0.02656
-0.1967
0.002177
0
Stress
128
0.5946
0.007324
-0.5873
0.001548
0
Under stress the mean favors the proposed rule. The proposed rule improves the score in 128 stress worlds and
worsens it in 0. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Mean
opportunity loss in the first six ticks following the obstruction. Its stress means are 1.25 for the comparator and
0.03092 for the proposal.
Controlled trail deposition omits feedback between each policy’s recruitment and pheromone.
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
Reserve
0.8919
0.7915
−0.2286
0.02021
Trail
0.9923
0.9923
0.3907
0.002042
13

## Page 15

The reserve cost contrast shrinks under joint stress. On the separate four-tick recovery endpoint with two workers
removed, the mean development gain was 0.9375 for chance-level weak marks and 0.1328 for marks with accuracy
0.73.
The trail comparison illustrates why the frequency of wins alone is incomplete.
Inspection blending wins
on every held-out seed in both settings, yet its advantage grows after obstruction. A field comparison would need
route-specific yields and encounter identities measured before each allocation.
JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
Calibration reduced cost in both settings. Its advantage narrowed as contact rate, reliability and removals changed
together. The benefit of independent inspection grew when a persistent trail outlasted the route it described. In the
following table, study I measures task and movement cost and study II measures resource loss per tick. A positive
gain favors the proposed policy. Each row has 512 paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.2372
0.01093
429
5
78
I ⋅stress
0.05851
0.007205
394
8
110
II ⋅mechanism
0.1907
0.001235
512
0
0
II ⋅stress
0.5811
0.001076
512
0
0
11.1
Study I. Encounter quality and reserve activation
After experimental removal of active workers, previously inactive workers increased their activity and colonies main-
tained aggregate activity levels [Charbonneau et al., 2017]. The synthetic queues separate two possible contributors
to recovery, the amount of replacement labor available and the quality of information used to direct it. The removal
study alone cannot identify the assumed reliability of a contact mark.
The independent simulation draws the initial priority from the stationary distribution of the symmetric chain. Sep-
arate random streams govern changes of priority, detection, channel identity and mark errors. A given opportunity
can therefore be followed across all eight conditions without changing its underlying mark error. An independent
evaluator accumulates arrivals minus service for each task and subtracts the lowest cumulative value reached so far,
including zero. This recovers the waiting work even when surplus capacity cannot be carried forward. Movement
charges enter only after the backlog has been reconstructed.
The development diagnostic holds weak-channel fidelity at either 0.50 or 0.73 and removes zero, two or three active
workers per task. It averages the four-tick recovery gain across the two contact rates within a colony. With no
removal, each task already has enough service to clear its largest arrival.
Any backlog in that condition would
indicate a scoring error.
An empirical comparison would estimate channel fidelity from encounters labeled independently of subsequent re-
cruitment. Whole colonies would be held out, and sham and removal periods would share the same observation
cadence. Unequal task durations could violate the assumed equivalence between a worker and one unit of service.
Stress changed the mean gain by -0.1787 (paired SE 0.01105). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was mean backlog over the first four ticks from the removal
or sham checkpoint. Its proposed-minus-comparator contrast was -0.1105 under the mechanism and -0.04736 under
stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.7682 to 0.767.
11.2
Study II. Trail allocation after route disruption
Moving a feeder elicited increased pheromone deposition from ants that experienced the change [Czaczkes and Heinze,
2015]. Our obstruction changes route yield while keeping deposition independent of the allocation policy. This isolates
14

## Page 16

the contribution of fresh inspections, although recruitment that alters the subsequent trail could shorten or prolong
the observed recovery.
A rectangular reduction in yield has a calculable effect on the trail. During the obstruction, the depression equals
the yield drop multiplied by one minus the retention factor raised to the number of completed disrupted trips. After
reopening, the accumulated depression decays geometrically. The independent generator evaluates this expression at
each decision time. In particular, the first choice after obstruction still sees the original trail. A separate observation
stream supplies each route’s private inspection error.
The independent evaluator multiplies the yield gap by the number of foragers sent to the poorer route. This makes
a tie costless and exposes the fraction of choices that lose resources. On development draws we cross two retention
values with three obstruction depths, including zero. The six-tick contrast measures the value of a faster response,
conditional on trail dynamics held common across the two arms.
For a field test, estimate decay from time series following a pause in deposition and estimate inspection error from
independently weighed loads. Reserve complete route pairs for evaluation. Measure the latency of the first change
in traﬀic and cumulative load loss separately. Feedback between deposition and recruitment would require a new
model of the trail.
Stress changed the mean gain by 0.3904 (paired SE 0.001159). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was mean opportunity loss in the first six ticks following the
obstruction. Its proposed-minus-comparator contrast was -0.6622 under the mechanism and -1.189 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.9981 to 0.9961.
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
Encounter quality and reserve activation
Does restoring the sparse encounter rate improve reserve allocation under worker loss?
The diagnostic changes
sparse from 0.15 to 0.28. We measure gain in task ticks plus deployment cost per tick.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.2302 (0.01144)
418
4
90
3
Stress
0.06072 (0.00752)
381
5
126
5
Restored
0.07028 (0.006174)
403
17
92
17
Stress minus mechanism was −0.1695 (0.01133). Restoration minus stress was 0.009565 (0.00625). The recovery
endpoint was mean backlog over the first four ticks from the removal or sham checkpoint.
Its stress difference,
proposed minus baseline, was −0.052 (0.00718).
15

## Page 17

Restoring the sparse encounter rate changed the stress advantage only modestly. Event frequency and the fidelity of
each mark remain separate explanations. A contact count alone cannot identify how much reserve allocation should
change.
Decision boundary. At a single queue update, assigning reserve capacity to a queue removes the smaller of its
positive unmet load and the reserve. A switch pays at that tick only if this relief exceeds the relief forgone at the
other queue plus the switching charge.
12.2
Trail allocation after route disruption
Does faster decay of obsolete evidence reduce the value of paid inspection? The diagnostic changes retention from
0.93 to 0.83. We measure gain in resource units foregone per tick.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.1922 (0.001229)
512
0
0
0
Stress
0.5837 (0.00095)
512
0
0
0
Restored
0.3722 (0.0007154)
512
0
0
0
Stress minus mechanism was 0.3916 (0.001254). Restoration minus stress was −0.2116 (0.0006262). The recovery
endpoint was mean opportunity loss in the first six ticks following the obstruction. Its stress difference, proposed
minus baseline, was −1.2 (0.004414).
Shortening trail persistence reduced the gain from fresh inspection. A faster loss of obsolete trail information gives
the uninformed policy a way to recover even without paying for a new signal.
Decision boundary. Moving foragers from the poorer route to the richer one reduces one-interval regret by the
number moved times the yield gap. Equal yields make different allocations score identically.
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
16

## Page 18

13.2
Task cost saved
Does contact density matter as much after losing fewer active workers?
The proposal calibrated_marks competes with equal_marks. Gain is measured in task ticks plus deployment cost
per tick. The two gain columns vary removal.
Sparse
Original 3, gain (SE)
Alternate 2, gain (SE)
0.15
0.060719 (0.0075203)
0.31273 (0.018044)
0.1825
0.062637 (0.0072095)
0.32081 (0.017099)
0.215
0.067322 (0.0064177)
0.33151 (0.016198)
0.2475
0.07151 (0.006263)
0.35431 (0.016075)
0.28
0.070284 (0.0061737)
0.36098 (0.016758)
The original endpoint change was 0.0095654 (0.0062502). The alternative change was 0.048252 (0.013702). Their
paired interaction was 0.038686 (0.010148) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 512 and the pair of scores for 505. The gain changed for 492 labels. The winning
policy switched strictly for 103. A policy output can include a probability even when the terminal action stays the
same.
Restoring encounters helps more after two active workers are removed.
With three removals the gain peaks at
the penultimate rate, and 103 labels reverse the preferred policy between endpoints. The aggregate slope hides
heterogeneity in task queues and available labor.
13.3
Resource loss avoided
Does faster trail decay matter when private inspections are less reliable?
The proposal inspection_blend competes with trail_following. Gain is measured in resource units foregone per
tick. The two gain columns vary probe_noise.
Retention
Original 0.12, gain (SE)
Alternate 0.25, gain (SE)
0.93
0.58374 (0.00095002)
0.46346 (0.0031093)
0.905
0.50334 (0.00086166)
0.38605 (0.0030962)
0.88
0.4601 (0.00080717)
0.34772 (0.0031101)
0.855
0.37167 (0.00074625)
0.2634 (0.0030937)
0.83
0.37218 (0.00071542)
0.26986 (0.0030264)
The original endpoint change was -0.21157 (0.00062619). The alternative change was -0.19359 (0.0017538). Their
paired interaction was 0.017972 (0.0018912) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for
512 labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The
winning policy switched strictly for 0. A policy output can include a probability even when the terminal action stays
the same.
Faster decay reduces the value of blending inspections into trail following under both noise levels. The largest step
toward faster decay produces a small rebound at the end of both profiles. The interaction concerns the benefit of
inspecting, without identifying the physical decay rate of any real trail.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
17

## Page 19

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
299
None possible
Stress
103
None possible
Restored
159
None possible
The deployment score advantage can disappear after 103 selected omissions under stress, compared with 299 in the
mechanism setting. By contrast, each of the 512 paired resource trajectories favors the proposal in every setting of
the second study. Even a single retained pair preserves the direction of that score comparison.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Distinguishing available workers from informative encounters
Colony activity can recover after active workers are removed as previously inactive workers begin working [Charbon-
neau et al., 2017]. That aggregate recovery leaves open how the next task was chosen. A worker near a vacant task
may encounter more relevant marks and take up the task sooner even if it gives every mark equal weight. Spatial
opportunity can then mimic sensitivity to reliability.
Use independently annotated trajectories to compare two predictions on colonies withheld from model fitting. A
proximity model predicts activation from location and time spent near vacant tasks. A second model also uses the
history of contacts available before activation. Match workers on baseline activity and opportunity to encounter
marks. Score the time to the first sustained task change as well as the colony backlog. If mark history adds no
predictive value within matched opportunities, the reliability interpretation loses support.
Trail following poses a related ambiguity. Ants can adjust pheromone deposition when conditions change [Czaczkes
and Heinze, 2015]. A trail that disappears quickly may reflect reduced replenishment as well as chemical decay. Com-
pare route choices after naturally recorded obstructions with predictions based on separately estimated deposition
and persistence. Hold out entire obstruction events. Measure early losses and later route occupancy independently.
A model with adaptive deposition and no paid inspection that predicts both trajectories as well as the inspection
model would weaken the case for attributing the simulated gain to private information.
18

## Page 20

14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for packets from the mean for lineage within matched worlds.
The endpoints measure simulation credits per colony. The ordered ledgers retain ties and the scores of the alternative
policies. Apparent differences across the opening figures and this comparison may reflect different environments or
different outcome definitions.
Figure 8: Mean simulation credits per colony across the held-out worlds. Lower values are preferred. The first two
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
The GNN graph binds parameters and routes observations. Python operators implement the dynamics. For potential
future readings, the policy enforces timed access. A valid graph alone cannot establish that timing is correct.
Run sh run.sh full to replay the controls and both studies. The identities in formal/Paired.lean have a separate
Lean check. Implementation fidelity and empirical validity require additional evidence.
19

## Page 21

14.4
Posterior replay
The paired inference record (evidence/inference.json) preserves the arm order, phase counts, predictive probabil-
ities and seed-level shift summaries. The shared implementation uses the Python standard library. The distribution
includes separately audited JAX and RxInfer runs, together with their software versions and numerical tolerances.
Run sh run.sh inference primary --sample historical and repeat with second.
14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address reflected service and lost yield nonnegative. The ontology bridge resolves the
hidden state, observation and action roles. Outcome denotes the evaluator output in the executable study graph.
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
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Daniel Charbonneau, Takao Sasaki, and Anna Dornhaus. Who needs ‘lazy’ workers? inactive workers act as a
‘reserve’ labor force replacing active workers, but inactive workers are not replaced when they are removed. PLOS
ONE, 12(9):e0184074, 2017. doi: 10.1371/journal.pone.0184074. URL https://journals.plos.org/plosone/article?id
=10.1371/journal.pone.0184074.
Daniel Charbonneau, Takao Sasaki, and Anna Dornhaus. Data from: Who needs ‘lazy’ workers? inactive workers
act as a ‘reserve’ labor force replacing active workers, but inactive workers are not replaced when they are removed,
2018. URL https://datadryad.org/dataset/doi:10.5061/dryad.77110.
Tomer J. Czaczkes and Jürgen Heinze. Ants adjust their pheromone deposition to a changing environment and their
probability of making errors. Proceedings of the Royal Society B: Biological Sciences, 282(1810):20150679, 2015.
doi: 10.1098/rspb.2015.0679.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
Daniel Ari Friedman, Alec Tschantz, Maxwell J. D. Ramstead, Karl Friston, and Axel Constant. Active Inferants:
An active inference framework for ant colony behavior. Frontiers in Behavioral Neuroscience, 15:647732, 2021. doi:
10.3389/fnbeh.2021.647732. URL https://www.frontiersin.org/journals/behavioral-neuroscience/articles/10.3389/
fnbeh.2021.647732/full.
Deborah M. Gordon and Natasha J. Mehdiabadi. Encounter rate and task allocation in harvester ants. Behavioral
Ecology and Sociobiology, 45(5):370–377, 1999. doi: 10.1007/s002650050573.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
21


---
*Extraction method: pymupdf*
