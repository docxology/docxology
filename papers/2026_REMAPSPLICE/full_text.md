# Full Text: REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint

> Extracted from `REMAP-SPLICE.pdf`

---

## Page 1

DOCXOLOGY     /     MIRAGE
METHODS COMPANION 02
REMAP
+ SPLICE
Replay and intervention
at a shared checkpoint
Daniel Ari Friedman
Active Inference Institute  ·  ORCID 0000-0001-6232-9096
Version 1.0.0  ·  24 December 2026  ·  License CC-BY-4.0
https://github.com/docxology/MIRAGE
ARCHIVAL IDENTIFIERS
Concept DOI
10.5281/zenodo.25615072
Version DOI
10.5281/zenodo.25615073
Cite for the series
Cite for exact files
ABOUT THIS PUBLICATION
A formal methods companion on movement budgets, feasible allocation, direction, optimizer memory, state- and parameter-level
interventions, and exact replay controls.
SUGGESTED CITATION
Friedman, D. A. (2026). REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint (Version 1.0.0) [Publication]. Zenodo.
https://doi.org/10.5281/zenodo.25615072
KEYWORDS
cognitive maps · perceptual aliasing · clone-structured graphs · spherical optimization · mirror descent · natural gradient · replay interventions · reproducibility
REMAP + SPLICE  ·  movement, direction and optimizer state  ·  methods companion
METHODS COMPANION 02  /  1.0.0

## Page 2

MIRAGE
GRAPHICAL ABSTRACT
METHODS
Where should movement go?
Each action and source clone defines one row of next-state probabilities. Two optimizers may
change the same total mass but put it in different places.
01     Swap two decisions separately
Illustration with three rows and four destinations. Bar length is movement.
Starting policy
1
2
3
New allocation
1
2
3
New direction
1
2
3
Each large dot marks the destination receiving mass in this simplified example.
02     Repeat the choices during training
Start from the logit policy. Change either component to the root choice, or change both. The four
cells show gains in active-clone recovery relative to the all-logit policy.
Logit direction
Root direction
Logit allocation
Baseline
+13.65 pp
Root allocation
−5.89 pp
+14.74 pp
The effect of allocation changes with direction. Switching to root allocation changes the score by
−5.89 points under logit direction but +1.09 under root direction. The combination matters.
03     Return to a common checkpoint
SPLICE holds probabilities, inputs and selected optimizer history fixed. A branch estimates an
immediate effect. Repeated policies also change the states seen later.
Historical evidence   /   Five layouts and five paired seeds   /   pp = percentage points
02   /   ABSTRACT

## Page 3

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
REMAP and SPLICE
Where should probability move?
Replay Experiments on Movement Allocation Policies and State and Parameter-Level Interventions for Causal
Experiments
Daniel Ari Friedman, Active Inference Institute · ORCID 0000-0001-6232-9096
Version 1.0.0 · 2026-12-24 · DOI 10.5281/zenodo.25615072 · https://github.com/docxology/MIRAGE ·
License CC-BY-4.0
Suppose two transition learners start with identical probabilities. One soon spends its updates changing fre-
quently used rows. The other pushes more strongly toward alternatives that currently have tiny probabilities.
A difference in final performance could arise from which rows changed, what happened inside each row, or
how these choices interacted with training history [1], [2].
REMAP records movement and changes its allocation. SPLICE creates branches at the same checkpoint and
varies specified parts of the update. Together they let us compare a single decision with the consequences
of applying a policy repeatedly. The design is an intervention analysis on finite optimizer trajectories, not an
identification proof of a unique latent graph: clone permutations and observationally equivalent hidden-state
refinements can leave all observed likelihoods unchanged [3], [4].
What the replay tape contains
For a finite proposal 𝑞starting at a probability row 𝑝, define the movement budget and normalized direction
𝑏= 1
2 ∑
𝑖
|𝑞𝑖−𝑝𝑖|,
𝑑= (𝑞−𝑝)/𝑏
when 𝑏> 0.
(0.1)
The tape stores the nonnegative scalar 𝑏for every step, action, observed symbol and source clone. It records
how far a row moved, leaving the recipient responsible for its direction. Zero movement supplies no identifiable
direction. TV budgets are a coarse summary of a row: two proposals can share 𝑏yet move mass toward
different destinations, which is precisely why allocation and direction must be varied separately [5], [6].
What stays fixed
In the central replay experiment the recipient is always a signed-root learner. A second optimizer estimates
distances using logit updates. Using a separate donor trajectory rather than the recipient trajectory changed
archived recovery by 14.37 percentage points. This comparison concerns the transfer of a budget policy
between trajectories. The donor’s row budgets are not an intrinsic constant of the world: they depend on the
donor’s probability table, gradient and Adam moments, all of which evolve along a different path [7], [8].
The original study motivated the audit. The experiments described here are independent extensions. Their
evidence lives in the MIRAGE history bundle. The companion paper reports the historical endpoints, prospec-
tive 65-world protocol and limits of interpretation; this document specifies the intervention machinery and its
feasibility conditions.
Formal scope of the interventions
An optimizer step in either coordinate chart can be factored into (i) a row allocation vector 𝑎∈ℝ𝐴×𝐾×𝐾
≥0
specifying how much TV each row receives, and (ii) a unit-TV direction 𝑑per row. Let 𝑇(𝑎)𝑖denote the
proposed probability table when row 𝑖moves by allocated amount 𝑎𝑖in direction 𝑑𝑖. A replay experiment
fixes the direction map or the allocation source while varying the other. Because 𝑇(𝑎) is generally nonlinear
in the step, and because rows share normalization and moment state, the resulting factors are not independent
additive components. The factorial decomposition in the flagship report is therefore an arithmetic summary
over complete trajectories, not a structural equation with manipulable independent causes [9].
Definition 0.1. A replay intervention is a map from a recipient path (𝑝𝑡, 𝑚𝑡, 𝑣𝑡)𝑇
𝑡=1 and a budget source ℬ
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
3

## Page 4

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
to a new path (̃𝑝𝑡,̃ 𝑚𝑡,̃ 𝑣𝑡)𝑇
𝑡=1, where at each step the recipient keeps its coordinate chart and direction but
replaces its row budgets by 𝑏𝑡(ℬ). The source ℬmay be the recipient’s own proposal (live), an independently
trained path (donor), or a relabeled or delayed version of either. A causal contrast is the difference in a
pre-specified endpoint between two choices of ℬwith all other inputs held fixed at the divergence point.
Keywords: cognitive maps · perceptual aliasing · spherical optimization · mirror descent · replay interventions
· causal mediation · feasibility constraints · reproducibility
How a replay intervention changes a row
Schematic. The recipient keeps its direction. Only the requested distance comes from the donor.
Donor
Measure distance
Tape
Index by row and time
Recipient
Use its own direction
Outcome
Rescore the map
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
4

## Page 5

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
1 Feasibility before interpretation
1.1 A common checkpoint
Store the pre-update probabilities, parameter coordinates, moments, optimizer age, schedule position and
batch identity. A branch starts with the same training example. Resetting moments restarts bias correction
while the learning-rate schedule continues at the original step [7], [10].
Compare allocation from logits or roots with each of the two probability directions. Compute each finite
proposal before imposing constraints. The sign of a stored root coordinate matters because a root and its
negative encode the same probability but require reflected momentum to preserve future dynamics.
1.2 How much of a proposal is feasible?
For a row direction 𝑑with zero sum and unit total variation, the largest nonnegative step is the standard simplex
trust-region capacity
𝑐(𝑝, 𝑑) = min
𝑖∶𝑑𝑖<0
𝑝𝑖
−𝑑𝑖
.
(1.1)
Proposition 1.1. Let 𝑝∈Δ𝐾−1 and let 𝑑have zero sum and unit total variation. Then 𝑝+ 𝑎𝑑∈Δ𝐾−1 for
every 𝑎∈[0, 𝑐(𝑝, 𝑑)], and 𝑝+ 𝑎𝑑∉Δ𝐾−1 for every 𝑎> 𝑐(𝑝, 𝑑). The boundary value 𝑐(𝑝, 𝑑) is attained
by at least one coordinate 𝑖with 𝑑𝑖< 0 whenever 𝑑has a negative component.
The proposition is immediate from linearity of the simplex constraints: sums remain one because ∑𝑖𝑑𝑖= 0,
and nonnegativity holds exactly until the first coordinate reaches zero. It also shows why a common capacity
across two directions gives the largest shared step inside the intersection of two row-wise trust regions. When
𝑑𝑖≥0 for all 𝑖, the feasible step is unbounded above, but a zero-sum unit-TV direction with nonnegative
coordinates must be identically zero; hence every nontrivial row policy has a finite capacity.
If either proposal has negligible movement, omit that row from both direction comparisons. Use the smaller
capacity across directions, reserve numerical slack and redistribute the remaining requested budget over eligi-
ble rows. A constrained logit control can therefore differ from ordinary Adam [9], [11]. The capacity depends
on the current probability table, so a row that is feasible early in training can become infeasible later.
The repeated replay arms use a separate row-rate solver. It seeks a specified movement along a root update,
whose achievable distance can depend on the step length nonlinearly. Report departures from target amounts
directly rather than treating every completed trajectory as a successful match. A matched budget only bounds
the total mass moved; it does not fix which destinations receive or lose that mass.
Rule
Mean error %
Missed rows
Replay
0.0020
212
Live
0.0002
26
Joint TV
0.0019
161
Donor base
1.2482
22,160
Repaired base
0.0000
3
Archived replay diagnostics. A miss exceeds 10−10 TV in a row. Error is the sum of absolute row shortfalls
and excesses divided by total requested movement, averaged over fits.
Repair directs unmet movement to rows with spare capacity. It simultaneously improves total matching and
alters allocation. The original and repaired contrasts should be read together. Neither is a controlled test of
clone identity: changing which row receives mass changes that row’s future gradient, moment updates and
posterior beliefs, so downstream differences can compound even when the one-step proposal is held as close
as possible.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
5

## Page 6

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
1.3 Coupling and matching
A common feasible set can be imposed by choosing the lower of the two row capacities and redistributing the
deficit. This preserves the total requested movement, but it changes the profile of both learners; it is not a pure
“same step” intervention. In contrast, fixing one proposal and solving for a rate along the other’s parameter
direction avoids importing a distant sign pattern into a barely changed row. We report both chord and rate
constructions because they realize different finite transformations with the same local derivative at small steps
[12], [13].
Each candidate has a limit on how far it can move
Illustrative TV distances. The shared amount is bounded by the shorter feasible proposal.
First proposal
0.08
Second proposal
0.05
Shared distance
0.05
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
6

## Page 7

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
2 Which clone gets the budget?
Two runs can learn similar transition structure while numbering their clones differently. To keep the amount
distribution fixed, restrict each reassignment to a permutation of clones sharing an observed symbol. Apply
the same permutation across actions. This is a symmetry of an aliased clone graph: relabeling clones within
one observation class leaves every observable trajectory distribution unchanged [1], [4].
Let 𝑏𝑎𝑗be the donor amount for action 𝑎and clone 𝑗. Rescale the live requests 𝑟to the donor total. For each
observed symbol minimize
min
𝜋∈𝔖(𝑚𝑦)
𝑚𝑦
∑
𝑖=1
𝐴
∑
𝑎=1
∣𝑟𝑎𝑖−𝑏𝑎,𝜋(𝑖)∣,
(2.1)
where 𝑚𝑦is the number of clones emitting symbol 𝑦and 𝔖(𝑚𝑦) is the symmetric group on those clones.
The assignment uses the current recipient state. A successful match therefore shows the value of targeting
rows with live requests. It does not independently establish which clones represent the same physical place,
nor prove that a permutation chosen from training requests will generalize to new environments.
Solving Eq. (2.1) is a small finite assignment problem for the clone counts in the benchmark; we evaluate
it directly. Separate per-action ranking is a cheaper relaxation that can disagree across actions even when
the same latent correspondence is intended. Because the donor and recipient tables index rows differently,
any index-based replay inevitably confounds clone numbering with mathematical direction; we therefore treat
live-budget recomputation as the primary control and donor playback as the lower-bound baseline [11], [14].
2.1 Archived stress tests
Allocation
Recovery %
Mass %
Loss, bits
Fixed random
70.59
44.49
0.2075
Usage
83.77
57.88
0.1617
Posterior
79.34
49.94
0.1862
True pose
78.97
49.96
0.1864
Donor lag
76.52
49.99
0.1848
Live tape lag
84.12
59.04
0.1544
Online lag
87.95
71.20
0.1332
Live in window
90.21
74.22
0.1272
Replay in window
88.81
73.06
0.1302
The identity controls use a random permutation, clone occupancy, posterior overlap or true pose conditioning.
The last is an oracle diagnostic. The two saved tapes and the online feedback queue are delayed by 32 updates.
The window covers updates 101 through 500.
Separate rank matching abandons cross-action consistency. A fixed random reassignment tests sensitivity to
recipient identity. Delays can push a fit off its original trajectory and thereby change all later gradient and
moment estimates [8]. The presence of a delay effect alone cannot isolate the information carried by time.
The oracle true-pose control provides an upper bound on what exact identity information could buy, but it is
not a learner available in the benchmark.
2.2 Interpretation boundary
The key distinction is between a suﬀicient control and a deployable rule. A joint assignment using current
requests and feedback can reduce average loss by choosing a different permutation for each action; that is
evidence that index alignment matters, not evidence that a new online algorithm can infer physical clone
identity without labels. The informed permutation depends on training-time posterior usage and changes with
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
7

## Page 8

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
the trajectory, so its advantage should be understood as an adaptive allocation diagnostic rather than a claim
about identifiability.
Identity information alone leaves much of the gap open
Active recovery relative to direct replay. Joint assignment uses the recipient’s current requests.
Pose labels
+3.17 pp
Posterior alignment
+3.54 pp
Usage ranking
+7.97 pp
Joint assignment
+15.22 pp
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
8

## Page 9

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
3 What does the optimizer remember?
At every update, independently choose the probability base 𝑃, current gradient 𝐺and pre-update moments
𝐻from donor or recipient. The two source histories continue on their own paths. Only the temporary budget
calculator mixes the inputs. The recipient still updates its own root moments.
A complete three-factor design has eight combinations. Write 𝑓(𝑆) for final recovery when the inputs in 𝑆
come from the recipient and all remaining inputs come from the donor. The conditional effect of switching
factor 𝑖given the already recipient-sourced set 𝑆is 𝑓(𝑆∪{𝑖}) −𝑓(𝑆). Averaging that effect over the six
switch orders divides shared interactions among terms:̄
𝜏𝑖= 1
6 ∑
𝜋∈𝔖3
[𝑓(𝑆𝜋∪{𝑖}) −𝑓(𝑆𝜋)] .
(3.1)
This is the Shapley-value formula for three factors; for a three-factor system it is an exact decomposition of
𝑓({𝑃, 𝐺, 𝐻}) −𝑓(∅) into order-averaged marginals, but the value function itself is estimated by stochastic
optimization endpoints rather than known exactly [7], [9].
Input
Original, pp
Repaired, pp
Base table
+11.17
+10.91
Gradient
+1.94
+2.07
History
+1.26
+1.39
Percentage points of active-clone recovery. Repair changes the combination of donor base with recipient
gradient and history. The contributions sum to the live-minus-replay difference before rounding.
3.1 Check the mechanism against three alternatives
Incorrect playback. Compare final-table hashes after replaying a known successful trajectory’s own recorded
requests. Agreement checks the recording and deterministic playback path. This is also why the exact self-
playback control is a positive control for infrastructure rather than an independent estimate of method quality
[2].
Different optimizer age. Separate a complete reset from borrowing only the first or second moment. Maintain
the original schedule index. A reset also changes the bias-correction denominator [7], [10]. A moving average
with stale estimates is not equivalent to a fresh optimizer with the same learning rate, especially at small
effective step sizes.
A moving denominator. Inspect the distribution of active clones and decode every true pose–action pair
using independent calibration walks. A small difference in active-clone recovery can conceal a much larger
change in correct probability mass. The fixed-pair score is a proper predictive mass quantity [15], whereas
active-clone recovery changes its denominator with the model’s decoded support.
The original comparisons share trajectories and evaluation streams. The switch orders are arithmetic transfor-
mations of those measurements. They do not provide independent experimental repetitions. We therefore use
them to diagnose which trajectory state carries the replayed information, not to assign population-level causal
shares to unobserved mechanisms [8], [11].
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
9

## Page 10

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
The estimated effect of memory depends on what else changes
Historical active recovery. First and last denote when the recipient history replaces donor history.
History switched first
−1.65 pp
History switched last
+0.99 pp
First moment
+1.53 pp
Second moment
−0.54 pp
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
10

## Page 11

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
4 A test in logit coordinates
The earlier interventions changed the input to Adam or exchanged entire directions. This test modifies a logit
direction after moment estimation [2]. For a supported row of width 𝐾, let 𝑢be the bias-corrected Adam
descent direction. Define
𝑤𝑖= clip((𝐾𝑝𝑖)−1/2, 1
4, 4) ,
𝑧′
𝑖= 𝑧𝑖+ 𝜂𝑡𝑤𝑖(𝑢𝑖−∑
𝑗
𝑝𝑗𝑢𝑗) .
(4.1)
The update stores logits and ordinary logit moments. The probability-weighted centering removes offsets
before coordinate-wise rescaling. Smaller probabilities receive larger multipliers until clipping. This can am-
plify noise as well as useful evidence, and it changes the input direction after Adam’s adaptive normalization,
so it should be viewed as a new preconditioned optimizer rather than an approximation to logits or roots in
the small-step limit [7], [11].
4.1 Falsification tests
1. Compare native and unit-weight updates. With constant weights, centering changes only a shared logit
offset.
2. Shuffle weights within each row. This keeps their distribution and removes systematic pairing with
current probabilities.
3. Match total TV to the logit schedule. Check realized movement before crediting a direction change; a
nominal schedule is not evidence that the solver attained its target [5], [16].
4. At shared checkpoints constrain each row to a common feasible distance. Compare with native logits,
shuffled weighting, a square-root signal supplied before Adam and a root proposal. The shared state
removes trajectory divergence for one step, though it does not remove differences in stored optimizer
moments [12], [13].
5. Evaluate repeated policies on worlds excluded from development. Report correct successor mass, inde-
pendent predictive loss, coverage and numerical failures. The held-out design fixes 48 worlds per track
and five paired seeds per world; multi-seed averages are descriptive conditional on that roster [2].
4.2 Audit trail
The flagship report contains the live run inventory. Full slot inventory describes the records available to the
generator. The evidence index identifies the exact historical inputs and the digest of submitted rows. Use the
accompanying study protocols to distinguish a frozen local design from an exploratory follow-up.
The relevant archived records are the replay endpoint table, movement diagnostics and switch-order effects in
the isolate study, together with the policy contrasts in the branch study. The original authors’ files remain a
separate source. The historical implementations are treated as fixed software artifacts: numerical trajectories
can depend on compiler contraction, CPU architecture and library versions, so cross-environment readings
are comparisons of complete runs rather than bitwise replications [8], [14].
Why the direction and distance can change together
Scale factor for an entry with probability p in a row of length m. Values are clipped to [0.25, 4].
mp = 0.01
mp = 0.1
mp = 1
mp = 10
mp = 100
1x
4x
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
11

## Page 12

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
5 When a swap is unavailable
A checkpoint test can ask whether one allocation is better than another only if the alternative moves mass to
different rows. The feasibility filter itself can make that comparison impossible. This is a selection problem,
not merely missing data: the comparisons that remain available are those for which both directions had positive
capacity at that checkpoint [8], [9].
5.1 Which pairs qualify?
Within each action and observed symbol, keep source clones with positive capacity under both directions. Pair
neighboring clones after sorting by usage, then run a separate comparison in index order. Accept a swap only
if each row can absorb the other’s amount. The total must be preserved and the entire list of amounts must
remain a permutation. Failure of either check invalidates the run.
Formally, let 𝑐𝑖(𝑑) be the capacity in Eq. (1.1) for row 𝑖and direction 𝑑, and let 𝑏𝑖be the requested amount.
For a candidate pair (𝑖, 𝑗) swapped in direction 𝑑, feasibility requires
𝑏𝑗≤𝑐𝑖(𝑑),
𝑏𝑖≤𝑐𝑗(𝑑),
∑
𝑖
𝑏𝑖unchanged,
(5.1)
together with normalization of every row. If no pair satisfies these inequalities, the checkpoint is blocked
and its exchange effect is undefined rather than zero. Mixing blocked checkpoints into a zero-effect reference
would bias the comparison toward the null.
5.2 Scheduled comparisons in the development room
Each seed has two teachers, six checkpoints and two pairing rules. The checkpoints follow 10, 50, 200, 500,
1,000 and 1,500 updates. The table counts comparison settings for five seeds of the same room (rooms-80-
5-0). A setting can contain many candidate pairs.
Track
Plan
Measured
Blocked
No pairs
Equal
Missing
Symbolic
120
119
1
0
0
0
Visual
120
111
9
0
0
0
Measured means the intervention changed the allocation. Blocked means pairs existed but no exchange met
both capacities. No pairs means the eligible rows formed no candidate pair. Equal means the feasible swaps
left the allocation unchanged. Missing means this snapshot has no classification, including older records
without support diagnostics.
5.3 What changed in the audit
The original probe stopped when no swap qualified. The revised probe keeps those settings and leaves the
effect blank. Treating them as zero would combine an untested hypothesis with evidence of no detectable
difference. The continuation probe also accepts a finite zero rate when the matching solver chooses a stationary
step. Negative, malformed and nonfinite rates still fail validation.
For a measured exchange, subtract the original loss from the loss after swapping the row budgets. Average the
two directional differences. Positive values favor the original assignment. Effects among measured exchanges
apply only to the eligible checkpoints. Changing eligibility across training can change that population. This is
a local diagnostic of budget targeting; it does not establish that a particular clone corresponds to a physical pose
across runs, because clone identities are only defined up to the graph’s observation-preserving symmetries [1],
[4].
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
12

## Page 13

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
A feasible pair must pass both distance checks
Illustration. Each requested distance must fit inside the other row’s capacity. An empty test has no score.
Feasible
Request
0.07
Capacity
0.09
Unavailable
Request
0.07
Capacity
0.05
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
13

## Page 14

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
6 Synthesis of intervention results
6.1 The replay gap across layouts
The central empirical contrast in this companion is whether the requested movement of a row should be trans-
ferred from a different trajectory or recomputed on the receiving trajectory. Across the five historical layouts
and five paired seeds, direct donor replay recovered 75.80% of active clones, whereas computing logit bud-
gets along the recipient’s own path recovered 90.17%; joint within-symbol reassignment of donor amounts
reached 91.02%. The following table repeats the endpoint summary from the flagship report so that the method
definitions and evidence can be read together.
Allocation
Recovery %
Mass %
Loss, bits
Native logits
76.69
56.85
0.1842
Donor replay
75.80
48.18
0.1937
Live
90.17
76.27
0.1247
Live tape
90.17
76.27
0.1247
Joint TV match
91.02
76.77
0.1243
Separate ranking
89.35
72.12
0.1313
Archived symbolic results from the five-layout study. Recovery weights active clones; mass weights every true
pose and action pair equally; loss is independent predictive loss in bits per observation. Separate ranking
uses a different permutation per action, while joint assignment couples actions. The live-tape row is an exact
playback control, not independent evidence.
Two features of the table matter for interpretation. First, the live-tape row matches the live calculation exactly:
replaying a trajectory’s own recorded budgets reproduces it, which validates the tape and deterministic play-
back machinery. Second, the gap between donor replay and live calculation is 14.37 percentage points, and
25 of 25 paired runs favor live; the direction is consistent even though individual seed magnitudes vary. Joint
reassignment improves average recovery over live calculation by a smaller amount and uses the recipient’s
current requests, so it should be read as an upper-bound diagnostic rather than a deployable algorithm.
6.2 Allocation and direction across layouts
The repeated hybrid experiment crosses the source of row allocation with the source of within-row direction.
The main factorial contrast in the flagship report gives a mean direction effect of +17.14 points and a mean
allocation effect of -2.40 points, with an interaction of +6.99 points under the common-feasibility rule.
Allocation
Logit dir. %
Root dir. %
Gain, pp
Logit
77.31
90.96
13.65
Root
71.42
92.05
20.63
Accuracy means for the four hybrid policies. The first letter names the allocation source (L for logits, R for
roots) and the second the direction source. Imposing a common feasible set changes the proposals, so the
extremes are constrained hybrids rather than unmodified native optimizers.
The pattern explains why a single scalar description of “amount of movement” is insuﬀicient. At the same
aggregate movement budget, changing the within-row direction produces a larger and more consistent recovery
gain than changing row allocation, while early single-step effects can favor the opposite sign [11], [16]. The
interpretation is consistent with the row-level Fisher geometry: the probability map determines how a unit
ambient change is converted into row mass, and adaptive moments determine how far that row can travel.
Neither factor is a nuisance parameter to be averaged away.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
14

## Page 15

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
6.3 Input histories and optimizer memory
Input
Original, pp
Repaired, pp
Base table
+11.17
+10.91
Gradient
+1.94
+2.07
History
+1.26
+1.39
Order-averaged marginal contributions when the probability base, current gradient and pre-update moments
are switched independently from donor to recipient. The repaired column redistributes unmet movement for
the donor-base-only condition.
The probability base dominates the average decomposition, but the three terms are not additive mechanisms:
each marginal averages over a different evolving trajectory and the values sum only because the endpoint
difference is linear in the table entries [7], [9]. The archives’ exact playback checks and common-checkpoint
experiments in the flagship report are therefore essential: they show that the gap is not explained by an incorrect
recording, a reset optimizer age, or a moving active-clone denominator. Delayed tapes and identity controls
further show that timing and clone labeling carry information, but neither recovers the full live advantage on
its own [1], [4].
6.4 Scope
All quantitative statements in this companion are summaries of the preserved historical five-layout study and
its exact controls. They are conditional on those layouts, five training seeds, the published evaluation walks
and the archived algorithms. They do not estimate a population average over arbitrary aliased graphs and do
not replace the prospective 65-world protocol of the flagship report [2].
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
15

## Page 16

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
7 Discussion, limitations and availability
7.1 What the intervention programme adds
The companion methods isolate three decisions that are entangled in any end-to-end comparison of optimizers
for aliased transition models. The first is the distribution of movement across rows (allocation); the second
is the direction of probability change within a row; the third is the optimizer state that determines both under
Adam [7], [10]. REMAP makes these decisions separately manipulable by recording per-row TV budgets and
replaying them on a common support. SPLICE branches at a shared checkpoint so that a single update can
be varied while probabilities, minibatch and selected moments remain fixed. Together they turn an optimizer
comparison into a sequence of bounded counterfactual tests [9], [11].
The most reproducible finding is not that a particular sign trick is universally superior, but that budget transfer
is state dependent. A budget computed on one learner’s probability table and moments is not a portable
property of the world; it encodes the donor’s confidence, occupancy and numerical history. Recomputing that
budget on the recipient’s own trajectory raises active-clone recovery by 14.37 points in the historical study and
also improves fresh-pair mass and held-out loss. The probability base accounts for the largest order-averaged
contribution among the three calculator inputs, with gradient and moment history contributing smaller but
non-zero shares. That pattern is consistent with both the Fisher-geometric view of softmax rows and the
empirical attenuation of gradients at small probabilities [11], [17].
7.2 Limitations of causal and statistical inference
The intervention tests are repeated measurements on shared layouts, training seeds and evaluation walks. They
are not independent samples from a population of rooms, and the reported sign tests or order averages quantify
sensitivity conditional on the archived design [8], [14]. A replay budget changes the row’s future gradient
and moments even when the one-step target is matched; therefore allocation and direction can interact with
subsequent belief updates. The coupled row-rate controls hold one notion of distance fixed but can drive two
learners to different states, so a reversal between them does not by itself rank local directions at a common state.
The flagship report’s common-checkpoint factorial and hybrid-policy experiments address that gap directly
[2].
Feasibility filters introduce selection: a pair can be exchanged only when both directions have enough capacity,
and an unavailable exchange must remain blank rather than become a zero effect. More generally, the mirror-
descent interpretation is local to a single row and a single step. Global optimization on a product of simplices
has a row-occupancy-weighted metric and can couple rows through latent-state inference [9], [13]. Numerical
precision adds a further boundary: probabilities can round to zero in float64, roots can cross zero, and compiler
contraction or floating-point order can alter long trajectories [12]. The continuation diagnostics preserve these
failures and do not replace them with successful endpoints.
7.3 Open methodological problems
A useful next generation of replay experiments would vary the observation model and topology as experi-
mental factors rather than fixing five hand-constructed layouts: fewer symbols, repeated motifs, stochastic
transitions, rare doors, action noise and non-stationary policies [3]. Budgets could be predicted online from
the learner’s own current state instead of copied from a donor; feasibility could be enforced by a differentiable
mirror step or a trust-region solver; and the causal effect of within-row direction could be measured at fixed
states across multiple optimizers, including natural-gradient and Riemannian variants [5], [12], [13]. On the
modeling side, jointly learned visual encoders [18] and richer clone-graph priors [1], [4] are natural extensions,
provided that evaluation keeps calibration, test and goal banks separate.
7.4 Reproducibility, code and data availability
The public repository https://github.com/docxology/MIRAGE contains the complete Python and C++
source, protocol definitions, tests, manuscript sources, analysis scripts and release artifacts. This compan-
ion is archived with version DOI 10.5281/zenodo.25615073 and concept DOI 10.5281/zenodo.25615072; the
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
16

## Page 17

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
flagship report and the verified 65-world evidence package are linked from the same repository. The histor-
ical five-layout tables, replay endpoints, movement diagnostics and branch records are distributed with the
evidence bundle and can be rebuilt without retraining using the commands in the project README. The
verified local campaign is preserved separately with its qualification receipt, independent readback, failure
records and post-qualification continuations; no cloud receipt is claimed.
7.5 Author contributions, funding and competing interests
Conceptualization, software, formal analysis, investigation, data curation, visualization, writing and project
administration: Daniel Ari Friedman. No external funding was received and the author declares no competing
interests. No human participants or animal experiments were involved. The authors of the original spherical
learning study and the open-source scientific software stack are acknowledged as external inputs and infras-
tructure; responsibility for the audit and its interpretations remains the author’s.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
17

## Page 18

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
8 Reproducibility notes
This companion uses the same evidence tree, historical verification hashes and release provenance as the
flagship report. The historical replay endpoints are converted from archived matrices by deterministic scripts;
no model is refitted to select a contrast. The complete archive, including the original code and data records,
is retained as an external source and is not redistributed as if it were authored here.
References
[1]
D. George, R. V. Rikhye, N. Gothoskar, J. S. Guntupalli, A. Dedieu, and M. Lázaro-Gredilla, “Clone-
structured graph representations enable flexible learning and vicarious evaluation of cognitive maps,”
Nature Communications, vol. 12, p. 2392, 2021, doi: 10.1038/s41467-021-22559-5.
[2]
M. Lázaro-Gredilla, T. Miconi, Y. Zheng, W. Sun, and D. George, “Latent credit assignment: Gradient
descent on the sphere learns plannable cognitive maps under strong aliasing,” The Stacks, 2026, doi:
10.82153/8n6a-3y34.
[3]
L. R. Rabiner, “A tutorial on hidden markov models and selected applications in speech recognition,”
Proceedings of the IEEE, vol. 77, no. 2, pp. 257–286, 1989, doi: 10.1109/5.18626.
[4]
R. V. Raju, J. S. Guntupalli, G. Zhou, C. Wendelken, M. Lázaro-Gredilla, and D. George, “Space is
a latent sequence: A theory of the hippocampus,” Science Advances, vol. 10, no. 31, p. eadm8470,
2024, doi: 10.1126/sciadv.adm8470.
[5]
J. Kivinen and M. K. Warmuth, “Exponentiated gradient versus gradient descent for linear predictors,”
Information and Computation, vol. 132, no. 1, pp. 1–63, 1997, doi: 10.1006/inco.1996.2612.
[6]
E. Amid and M. K. Warmuth, “Reparameterizing mirror descent as gradient descent,” in Advances in
neural information processing systems (NeurIPS), 2020. Available: https://proceedings.neurips.cc/p
aper_files/paper/2020/file/604b37ea63ea51fa5fb3d8a89ec056e6-Paper.pdf
[7]
D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in International conference
on learning representations (ICLR), 2015. Available: https://arxiv.org/abs/1412.6980
[8]
O. Cappé, “Online EM algorithm for hidden markov models,” Journal of Computational and Graphi-
cal Statistics, vol. 20, no. 3, pp. 728–749, 2011, doi: 10.1198/jcgs.2011.09109.
[9]
G. Montúfar, J. Rauh, and N. Ay, “On the fisher metric of conditional probability polytopes,” Entropy,
vol. 16, no. 6, pp. 3207–3233, 2014, doi: 10.3390/e16063207.
[10]
S. J. Reddi, S. Kale, and S. Kumar, “On the convergence of adam and beyond,” in International con-
ference on learning representations (ICLR), 2018. Available: https://arxiv.org/abs/1904.09237
[11]
S. Amari, “Natural gradient works eﬀiciently in learning,” Neural Computation, vol. 10, no. 2, pp.
251–276, 1998, doi: 10.1162/089976698300017746.
[12]
S. Bonnabel, “Stochastic gradient descent on riemannian manifolds,” IEEE Transactions on Automatic
Control, vol. 58, no. 11, pp. 2211–2224, 2013, doi: 10.1109/TAC.2013.2254619.
[13]
P.-A. Absil, R. Mahony, and R. Sepulchre, Optimization algorithms on matrix manifolds. Princeton,
NJ: Princeton University Press, 2008.
[14]
I. B. Collings, V. Krishnamurthy, and J. B. Moore, “On-line identification of hidden markov models
via recursive prediction error techniques,” IEEE Transactions on Signal Processing, vol. 42, no. 12,
pp. 3535–3539, 1994, doi: 10.1109/78.340791.
[15]
T. Gneiting and A. E. Raftery, “Strictly proper scoring rules, prediction, and estimation,” Jour-
nal of the American Statistical Association, vol.
102, no.
477, pp.
359–378, 2007, doi:
10.1198/016214506000001437.
[16]
A. Beck and M. Teboulle, “Mirror descent and nonlinear projected subgradient methods for convex
optimization,” Operations Research Letters, vol. 31, no. 3, pp. 167–175, 2003, doi: 10.1016/S0167-
6377(02)00231-6.
[17]
J. Mei, C. Xiao, B. Dai, L. Li, C. Szepesvári, and D. Schuurmans, “Escaping the gravitational pull of
softmax,” in Advances in neural information processing systems (NeurIPS), 2020. Available: https://
proceedings.neurips.cc/paper_files/paper/2020/file/f1cf2a082126bf02de0b307778ce73a7-Paper.pdf
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
18

## Page 19

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
[18]
A. Nikzad et al., “Differentiable clone-structured causal graphs for end-to-end cognitive map learning
from image sequences,” arXiv preprint arXiv:2607.12382, 2026, Available: https://arxiv.org/abs/26
07.12382
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
19


---
*Extraction method: pymupdf*
