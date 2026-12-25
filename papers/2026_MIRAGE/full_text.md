# Full Text: MIRAGE: Map Inference and Recovery in Aliased Graph Environments

> Extracted from `MIRAGE.pdf`

---

## Page 1

DOCXOLOGY     /     MIRAGE
RESEARCH REPORT 01
MIRAGE
Map inference and recovery
in aliased graph environments
Daniel Ari Friedman
Active Inference Institute  ·  ORCID 0000-0001-6232-9096
Version 1.0.0  ·  24 December 2026  ·  License CC-BY-4.0
https://github.com/docxology/MIRAGE
ARCHIVAL IDENTIFIERS
Concept DOI
10.5281/zenodo.25615069
Version DOI
10.5281/zenodo.25615070
Cite for the series
Cite for exact files
ABOUT THIS PUBLICATION
An independent audit and controlled experimental study of spherical transition coordinates, perceptual aliasing, optimization allocation and
cognitive-map inference.
SUGGESTED CITATION
Friedman, D. A. (2026). MIRAGE: Map Inference and Recovery in Aliased Graph Environments (Version 1.0.0) [Publication]. Zenodo.
https://doi.org/10.5281/zenodo.25615069
KEYWORDS
cognitive maps · perceptual aliasing · clone-structured graphs · spherical optimization · mirror descent · natural gradient · replay interventions · reproducibility
MIRAGE  ·  cognitive maps under perceptual aliasing  ·  open-source research
RESEARCH REPORT 01  /  1.0.0

## Page 2

MIRAGE
GRAPHICAL ABSTRACT
HISTORICAL STUDY
A replay gap in five layouts
If an optimizer moves the same amount, does it matter where that movement goes? We
replayed a logit learner’s row distances on a signed-root learner.
+14.37
percentage points recovered
Computing budgets on the current path improved
active-clone recovery in all 25 paired runs.
How large was the gain in each layout?
Active-clone recovery, live minus replay, in percentage points
0
5
10
15
20
25
Original
+15.18
Shuffled
+15.16
Partition
+13.77
Strip
+15.28
Ring
+12.45
One seed
Layout mean
Lines span the five observed seed values.
What closes the gap?
Jointly reassigning the donor distances across actions gained 15.22 points over direct replay. It used
the recipient’s current requests, so it could correct targeting even without recovering a unique identity
for each clone.
The five layouts share the same five seed labels. They are deliberate stress tests. A second score that
gives every pose and action equal weight answers a different question. Both scores are reported.
Read the original study
Independent reconstruction and intervention study
Historical evidence   /   Paired runs at 2,000 updates
01   /   ABSTRACT

## Page 3

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
MIRAGE
Map Inference and Recovery in Aliased Graph Environments
Optimization geometry, adaptive probability allocation and cognitive map learning under perceptual aliasing
Daniel Ari Friedman, Active Inference Institute · ORCID 0000-0001-6232-9096
Version 1.0.0 · 2026-12-24 · DOI 10.5281/zenodo.25615069 · https://github.com/docxology/MIRAGE ·
License CC-BY-4.0
A learner in a room with identical doors must remember how it arrived to tell them apart. Cognitive maps
in the brain similarly bind local views to latent positions and headings [1], [2], [3], while clone-structured
causal graphs (CSCGs) formalize this idea by assigning several hidden states, or clones, to one observation
[4], [5], [6]. Learning a transition map then requires an optimizer to specialize those clones even when several
hypotheses predict the same next view.
Our independent audit of the spherical learning study [7] asks which part of the update matters. We combine
the published archive, independent CPU replays, common-checkpoint interventions and a complete 65-world
benchmark to compare the distance a probability row moves with the direction it moves in. The formal analysis
separates three objects that are often conflated: the exact categorical likelihood, the coordinate chart used to
represent a row, and the finite optimizer step applied in that chart.
A replay experiment
Copying row distances from a separate logit run into a signed-root learner reduced active-clone recovery by
14.37 percentage points compared with calculating distances on that learner’s current path. Reassigning the
same requested amounts to better-matched rows improved recovery in 25 of 25 paired runs.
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
Archived symbolic results. Recovery weights active clones. Mass weights every true pose and action equally.
Loss is the independent prediction loss in bits per observation. Separate ranking allows a different permutation
for each action. Joint matching couples actions.
The live tape reproduces the live trajectory because it contains amounts from that very trajectory. This positive
control does not show how to obtain those amounts on an unfamiliar path.
Evidence boundary
The table summarizes an existing five-layout study whose unit of replication is the layout, not the individual
slot or replay. The expanded benchmark has a separate, audit-ready ledger in this report. Its status is Full
slot inventory. All estimates are conditional on the frozen worlds, seeds and evaluation walks; they are not a
claim about natural scenes, arbitrary aliasing structures or population-wide significance.
Keywords: cognitive maps · perceptual aliasing · clone-structured graphs · spherical optimization · mirror
descent · natural gradient · replay interventions · reproducibility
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
Can a different assignment rescue replay?
Change in active-clone recovery against direct replay. Each bar averages 25 paired runs.
Random reassignment
−5.21 pp
Pose assignment
+3.17 pp
Live calculation
+14.37 pp
Joint reassignment
+15.22 pp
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
1 What changes on the sphere?
A clone-structured graph associates every observation with a group of latent states, or clones [4], [5]. For
an inferred belief 𝑏over the current clones, an action 𝑎selects a transition matrix 𝑇(𝑎). Summing predicted
mass over the next observed group gives the observation likelihood; renormalizing within that group gives
the belief for the following step. This is the familiar hidden Markov filtering recursion [8], sharpened by the
requirement that different clones of the same symbol represent distinguishable futures.
1.1 The aliased filtering model
Let 𝑜(𝑐) denote the observation emitted by clone 𝑐, and let 𝒞(𝑦) = {𝑐∶𝑜(𝑐) = 𝑦}. For a sequence of
observations 𝑦1∶𝑇and actions 𝑎1∶𝑇given an initial symbol 𝑦1, the predictive recursion iŝ
𝑏𝑡(𝑗) = ∑
𝑖
𝑏𝑡−1(𝑖) 𝑇(𝑎𝑡)
𝑖𝑗
,
𝑍𝑡=
∑
𝑗∈𝒞(𝑦𝑡)̂
𝑏𝑡(𝑗),
𝑏𝑡(𝑗) =̂ 𝑏𝑡(𝑗)
𝑍𝑡
1{𝑜(𝑗) = 𝑦𝑡},
(1.1)
with 𝑏1 uniform on 𝒞(𝑦1) and 𝑍𝑡= 𝑃(𝑦𝑡∣𝑦1∶𝑡−1, 𝑎1∶𝑡). The full-sequence negative log-likelihood is
ℒseq(𝜃) = −
𝑇
∑
𝑡=2
log 𝑍𝑡(𝜃),
(1.2)
whereas the finite-window learner restarts beliefs on sampled chunks of length 32 and minimizes the average
chunk negative log-likelihood. The two objectives have different boundary terms and effective horizons even
when they share the same transition parameterization. Online EM and recursive prediction-error methods
make the same distinction in a different notation [9], [10].
Definition 1.1. A clone-structured aliased model consists of a finite clone set 𝒞with an observation map
𝑜∶𝒞→𝒴, a finite action set 𝒜, and row-stochastic transition matrices 𝑇(𝑎) ∈[0, 1]|𝒞|×|𝒞| for 𝑎∈𝒜.
A clone 𝑗is compatible with observation 𝑦when 𝑜(𝑗) = 𝑦; filtering follows Eq. (1.1) with 𝑏1 uniform on
𝒞(𝑦1). The model is observationally equivalent to another under any bijection of clones that preserves 𝑜and
the induced action-observation process.
This procedure lets two histories that end with the same view predict different successors. Several latent graphs
can also give similar likelihoods: splitting a hidden state into duplicate clones, or permuting clones within
a symbol, can leave every observable probability unchanged. That non-identifiability makes a prediction
score insuﬀicient to establish structural recovery, and it motivates evaluating fixed pose–action mass alongside
active-clone recovery.
1.2 A row-level calculation
For one action and source clone let 𝑝be the supported row, 𝑔its loss gradient and ℎ𝑖= 𝑔𝑖−∑𝑗𝑝𝑗𝑔𝑗the
centered gradient. Logits 𝑧and signed roots 𝑥encode the same row as
𝑝𝑖=
𝑒𝑧𝑖
∑𝑗𝑒𝑧𝑗,
𝑝𝑖= 𝑥2
𝑖
‖𝑥‖2.
(1.3)
For the signed-root chart on a row of norm 𝑟= ‖𝑥‖, differentiation gives the coordinate gradient and the
ambient row identities
𝜕𝐿
𝜕𝑧𝑖
= 𝑝𝑖ℎ𝑖,
𝜕𝐿
𝜕𝑥𝑖
= 2𝑥𝑖
𝑟2 ℎ𝑖,
𝑔𝑖= −𝜉𝑖
𝑝𝑖
,
(1.4)
where 𝜉denotes posterior-expected transition counts for the row and 𝑔is the gradient with respect to 𝑝on the
positive support.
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
Proposition 1.2. For a categorical row on its positive support, let 𝜉be posterior-expected counts, 𝐶= ∑𝑖𝜉𝑖,
𝑝the row and ℎ𝑖= 𝑔𝑖−∑𝑗𝑝𝑗𝑔𝑗. Then ℎ𝑖= 𝐶−𝜉𝑖/𝑝𝑖, −𝑝𝑖ℎ𝑖= 𝜉𝑖−𝐶𝑝𝑖, and the negative log-likelihood
gradient with respect to logits is 𝑝𝑖ℎ𝑖. With 𝑥𝑖unrestricted and 𝑝𝑖= 𝑥2
𝑖/ ∑𝑗𝑥2
𝑗, the coordinate gradient is
2𝑥𝑖ℎ𝑖/‖𝑥‖2 and is orthogonal to 𝑥.
The proof is the chain rule: 𝜕𝑝𝑗/𝜕𝑧𝑖= 𝑝𝑖(𝛿𝑖𝑗−𝑝𝑗), and 𝜕𝑝𝑗/𝜕𝑥𝑖= 2𝑥𝑖(𝛿𝑖𝑗−𝑝𝑗)/‖𝑥‖2, so contracting
with 𝑔yields Proposition 1.2. Its Fisher-geometric interpretation is equally direct. On the open orthant the
categorical Fisher metric for a row pulls back to the Euclidean metric on the sphere of radius 𝑟:
∑
𝑖
(𝑑𝑝𝑖)2
𝑝𝑖
= ∑
𝑖
(𝑑𝑥𝑖)2,
𝑝𝑖= 𝑥2
𝑖
‖𝑥‖2.
(1.5)
Proposition 1.3. For a row represented by 𝑝𝑖= 𝑥2
𝑖/‖𝑥‖2 with all 𝑥𝑖> 0 and fixed norm, the Fisher–Rao
line element ∑𝑖(𝑑𝑝𝑖)2/𝑝𝑖equals ∑𝑖𝑑𝑥2
𝑖in the ambient coordinates and ∑𝑖𝑑𝑢2
𝑖on the tangent sphere at
norm 2. At the boundary 𝑥𝑖= 0 the differential loses rank, so local curvature alone does not determine the
behavior of finite or adaptive steps.
This is a categorical metric per row. A joint transition model can weight rows by occupancy and couple them
through latent-state inference [11]; natural-gradient methods exploit the same Fisher geometry in statistical
learning [12]. If every state emits the same symbol, however, the observed sequence is constant under every
transition matrix: its Fisher information is zero while the interior row metric is nonzero. The distinction
matters when interpreting the title of the spherical study.
A rare destination attenuates the logit gradient more strongly than the signed-root gradient. Adam then divides
by a running estimate of gradient magnitude [13], and its finite-step behavior is not described by local curvature
alone [11], [14]. Consequently these derivatives, by themselves, cannot predict either the size or the direction
of a finite probability update.
1.3 What the audit adds
Squared spherical transition coordinates appeared in recursive hidden Markov model estimation decades ago:
Collings, Krishnamurthy and Moore estimated 𝑎(𝑖, 𝑗) = 𝑠(𝑖, 𝑗)2 with each transition row constrained to a
sphere, and Collings and Rydén developed a related maximum-likelihood gradient method [10], [15]. The
substitution 𝑢= 2𝑠makes the forward parameterization identical to Eq. (1.3). Earlier analyses also connect
reparameterization to mirror descent [16], study Hadamard and sphere parameterizations of the simplex [17],
and examine slow escape from small softmax probabilities [18]. Exponentiated gradient and mirror descent
provide the classical comparator flows [19], [20], while stochastic Riemannian optimization supplies the finite-
step background [21], [22].
The empirical question here is therefore narrower and sharper: under strong aliasing, with fixed data, support,
initialization and training budget, does an adaptive update in signed-root coordinates recover a more useful
transition graph than a matched logit update, and which part of the resulting difference is due to probability
allocation rather than within-row direction? The answer must respect the distinction between exact likelihood
[8], [9], coordinate geometry [10], [11], [12], optimizer dynamics [13], [14], and observable equivalence of
latent graphs [4], [5].
We preserve the published analysis, the independent historical experiments and the new benchmark as separate
records. The authors’ archive is an external input for reproducing published results [7]. The remainder of the
paper states the estimands and intervention definitions, reports the paired empirical results, documents the
prospective 65-world protocol, and confines interpretation to the frozen roster and the numerical experiments
actually performed.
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
The same starting probability need not imply the same step
Illustration with two outcomes. Hold the other coordinate fixed and add 0.1 to the first coordinate.
Start  0.01%
Logit
+0.001 pp
Root
+0.349 pp
Start  1%
Logit
+0.104 pp
Root
+1.222 pp
Start  10%
Logit
+0.937 pp
Root
+2.970 pp
Start  50%
Logit
+2.498 pp
Root
+3.411 pp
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
2 Related work and scholarly context
2.1 Aliasing, clone states and cognitive maps
Perceptual aliasing is the central obstacle in partially observable sequence models: different underlying states
produce the same observation, so a Markov model over observations alone cannot predict which successor
follows an action [8]. The CSCG framework addresses this by allowing several clone states to share an
emission and by learning transition structure through a likelihood-based objective [4]. Raju et al. extend
clone-structured latent-sequence models into a theory of hippocampal function [5], and recent differentiable
CSCGs learn visual encoders end to end rather than fixing a front end [6]. In neuroscience, place and grid
fields provide biological evidence for spatial representations that are not simple copies of sensory input [1],
[2], and the broader cognitive-map literature links such representations to flexible, inference-based behavior
beyond spatial navigation [3].
Our study does not claim to introduce clone states, spherical HMM parameterizations or cognitive-map plan-
ning. It asks a more specific optimization question inside this established modeling family: when observation
evidence is held fixed, can two coordinate choices induce measurably different recovered graphs, and can that
difference be attributed to the allocation of probability mass across rows or to the within-row direction of
movement?
2.2 Geometry and optimization on the simplex
The map 𝑝𝑖= 𝑥2
𝑖/ ∑𝑗𝑥2
𝑗turns the positive orthant of the sphere into the relative interior of a probability
simplex. It is closely related to the Hadamard parameterization used for constrained optimization [17] and
to squared spherical transition rows in recursive HMM identification [10], [15]. Proposition 1.3 is a row-
wise Fisher–Rao statement; conditional probability polytopes have a richer information geometry once shared
parameters across rows are taken into account [11]. Natural-gradient methods [12] and mirror-descent analyses
[16], [20] clarify why coordinate choices alter the geometry seen by a finite optimizer even when the forward
map is unchanged.
The dual scaling behavior of softmax is equally relevant. A tiny probability 𝑝𝑖multiplies the logit gradient
and its moments, slowing the escape of logits from low-probability regions [18]. Exponentiated gradient uses
multiplicative updates in probability space and has a long history in online prediction [19], while stochas-
tic Riemannian optimization gives conditions under which manifold steps track descent directions [21], [22].
Adam [13] and its convergence analyses [14] show that adaptive diagonal preconditioning can depart from or-
dinary gradient descent; the present audit measures those departures rather than assuming either convergence
or equivalence.
2.3 Estimation, planning and numerical dynamics
Online EM and recursive prediction-error methods update transition parameters from streaming observations
[9], [10], whereas the clone-graph studies use batch or minibatch training followed by a calibration and plan-
ning stage [4], [5]. The MIRAGE benchmark includes clone EM, online EM, exponentiated gradient, GRU
sequence models [23] and causal Transformers [24] as comparators, with proper scoring rules for probabilis-
tic forecasts [25]. This broader panel is descriptive: different learners are compared only on a common fixed
decoder and evaluation walk, and architectural differences are not isolated by a single optimizer contrast.
Finally, the historical bridge from local plasticity to macroscopic weight distributions illustrates why local
multiplicative rules need not yield simple global predictions [26]. We use that analogy only to motivate the
empirical separation of local gradient factors, optimizer memory and finite movement; the present experiments
do not measure synaptic plasticity or identify biological learning rules.
3 Positioning of this audit
The audit makes four bounded contributions. First, it records the direct historical precedent for spherical
squared transition coordinates and corrects any impression that the coordinate map itself is new [10], [15].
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
Second, it proves and numerically checks row-level identities that separate the ambient gradient, the logit
gradient and the Fisher metric [11], [12]. Third, it isolates finite movement, row allocation and within-row
direction through matched optimizers, shared checkpoints and replay budgets. Fourth, it preserves the em-
pirical boundary between archived symbolic results, development reruns, the complete 65-world benchmark
and the unfinished historical cloud snapshot; the companion report and evidence ledger retain the complete
accounting.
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
4 Distance, direction and causal contrasts
For each action and source clone, write 𝑝, 𝑞∈Δ𝐾−1 for the supported old and proposed destination distri-
butions. We measure movement by total variation (TV) and, as a sensitivity metric, by Hellinger distance. A
policy specifies both a row budget and a within-row direction, which we formalize as follows.
Definition 4.1. Let 𝑝∈Δ𝐾−1 be a supported probability row. An admissible finite-step policy is a map
𝑝↦𝑞∈Δ𝐾−1 whose row budget 𝑏= 𝑑TV(𝑝, 𝑞) and unit-TV direction 𝑑= (𝑞−𝑝)/𝑏satisfy 𝑑𝑖≥−𝑝𝑖/𝑏
whenever 𝑏> 0 (equivalently 𝑞≥0). A row-allocation policy selects the budgets 𝑏; a direction policy selects
the normalized vectors 𝑑. Two policies are movement-matched when they produce equal budgets for every
controlled row, and direction-matched when they produce equal 𝑑and equal budgets.
𝑑TV(𝑝, 𝑞) = 1
2 ∑
𝑖
|𝑞𝑖−𝑝𝑖|,
𝐻(𝑝, 𝑞) = 1
√
2
‖√𝑞−√𝑝‖2 .
(4.1)
TV bounds the mass transferred between destinations and is insensitive to small changes near zero; Hellinger
penalizes relative changes near the boundary. Both define bounded row budgets and can be matched across
optimizers. Equal mean TV permits very different allocations across rows, and equal allocation permits dif-
ferent directions within a row. The causal question is therefore not whether roots and logits differ, but which
decomposition of the finite update accounts for the difference.
4.1 The post-Adam operator
The prospective intervention in the benchmark modifies a logit direction after Adam has updated its moments
[7], [13]. For a supported row of width 𝐾, let 𝑢be the bias-corrected Adam descent direction and 𝑝the
current row. With a cosine learning-rate schedule 𝜂𝑡, the rescaled update is
𝑤𝑖= clip((𝐾𝑝𝑖)−1/2, 1
4, 4) ,
𝑧′
𝑖= 𝑧𝑖+ 𝜂𝑡𝑤𝑖(𝑢𝑖−∑
𝑗
𝑝𝑗𝑢𝑗) .
(4.2)
The probability-weighted centering removes a shared logit offset before coordinate-wise rescaling. Small
probabilities receive larger multipliers until clipping, which can amplify useful evidence but also noise. The
operator stores logits and ordinary logit moments; it changes neither the input gradient nor the moment recur-
sion. The matched-rescaling and shuffled-weight controls restore the native logit step’s mean TV or permute
weights within rows, so that movement magnitude and systematic pairing with 𝑝𝑖are separated. This is a local
finite-step intervention, not a claim that the continuous-time gradient flow differs between coordinates.
4.2 Symmetry, crossing and momentum
For each row let 𝑥be a signed-root vector, 𝑝𝑖= 𝑥2
𝑖/‖𝑥‖2 and 𝑚the first Adam moment. For any diagonal
sign matrix 𝐷= diag(±1), the transformation
𝑥↦𝐷𝑥,
𝑚↦𝐷𝑚,
𝑣↦𝑣
(4.3)
leaves 𝑝and the squared-gradient accumulator 𝑣unchanged. Adam’s next direction transforms by 𝐷and row
normalization commutes with 𝐷, so folding a negative coordinate to its positive magnitude while reflecting
the first moment is an exact change of representation. Folding without reflecting 𝑚, by contrast, changes
future steps. A sign crossing can therefore matter through its effect on optimizer memory even when the
instantaneous probability table is unchanged. We use this distinction to test whether stored signs or future
movement explain the empirical advantage.
4.3 Archived single-room interventions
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
Optimizer
Recovery %
Mass %
Native logits
77.52
58.72
Signed roots
99.95
99.94
Fold and reflect
99.95
99.94
Fold only
88.30
69.51
Mean TV roots
94.71
78.62
Row TV logits
77.55
58.27
Row TV roots
75.55
46.97
Each row averages the same five training seeds. The mean TV intervention follows the logit budget. Row TV
uses coupled feasible step lengths. These treatments constrain different aspects of the update.
The table compares native updates, sign-folded variants, mean-TV-matched roots and coupled row-TV rules
in one 80-pose development room. The paired learners start from the same matrices and minibatch streams,
but once their probabilities diverge, later gradients and moments differ. A matched aggregate budget therefore
does not hold the two trajectories at a common state. We report those contrasts as descriptions of complete
training rules, not as estimates of a pure local sign effect.
4.4 Repeated swaps across five layouts
At each step each hybrid computed both proposals on its own training path. The row allocation came from
one proposal and the normalized within-row change from the other. Feasibility is imposed through a common
capacity bound, described in the companion paper, so that a requested budget cannot move a destination
probability below zero.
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
The mean direction contrast was +17.14 points. The mean allocation contrast was -2.40 points. The interac-
tion was +6.99 points. Imposing common feasibility changes the proposals, so the first and last entries are
constrained hybrids rather than unmodified native optimizers.
The single-room row-matching reversal cannot, by itself, identify the better direction. The paired learners
rapidly reach different tables. A common checkpoint permits a local comparison before that divergence, and
decomposing a policy into allocation and direction at fixed checkpoints then reveals whether an effect that
survives long training is already visible in a single update.
4.5 Paired estimands and uncertainty
For a pair of arms (𝐴, 𝐵), world 𝑤and seed 𝑠, let Δ𝑤,𝑠(𝐴−𝐵) be the difference in the pre-specified score
on the evaluation walk. The reported world effect iŝ
Δ𝑤(𝐴−𝐵) = 1
5
4
∑
𝑠=0
Δ𝑤,𝑠(𝐴−𝐵),̂
Δ(𝐴−𝐵) = 1
𝑊
𝑊
∑
𝑤=1̂
Δ𝑤(𝐴−𝐵),
(4.4)
where 𝑊= 48 held-out worlds per observation track and seeds are paired across arms. Equally weighting
seeds within a world and worlds within a track keeps a layout from receiving more weight merely because it
retains more active clones or more evaluation pairs. We also inspect fixed pose–action mass, predictive loss,
localization and failure counts [25]. Exact paired sign tests and leave-one-world and leave-one-seed ranges
describe sensitivity; they are not substitutes for new layouts or independent replications.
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
What changes when matching moves from an average to every row?
Active recovery in percentage points. The red line matches the mean. The black line matches individual rows.
Original
+17.2
−2.0
Shuffled
+14.8
−1.2
Partition
+11.2
−4.7
Strip
+17.2
−1.2
Ring
+20.0
+3.9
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
5 How portable are replay budgets?
The original replay study holds the signed-root learner’s update rule fixed. A second optimizer supplies re-
quested movement for every source clone and action. The donor calculates it on another trajectory. The live
alternative calculates it on the recipient trajectory. This is a budget-transfer experiment: the recipient keeps
its own direction and receives a scalar row budget 𝑏𝑎,𝑖from either a donor vector 𝑏donor or its own current
proposal 𝑏live.
Layout
Replay %
Live %
Joint %
Gap, pp
Original
75.13
90.31
91.27
+15.18
Shuffled
83.02
98.18
97.88
+15.16
Partition
76.85
90.62
91.74
+13.77
Strip
75.04
90.32
91.03
+15.28
Ring
68.96
81.40
83.19
+12.45
Archived active-clone recovery. Each layout contributes five seeds. The final column subtracts donor replay
from live feedback before rounding. Joint matching uses one within-symbol assignment shared across actions.
5.1 Dissecting the gap
We exchanged three inputs to the movement calculator. The base probability table determines where a candi-
date update starts. The gradient provides current evidence. The two Adam moments summarize past evidence.
Every input can come from either trajectory. For a set of factors 𝑆taken from the recipient and the remaining
factors taken from the donor, let 𝑓(𝑆) be final recovery under the corresponding mixed calculation [9], [10].
The order-averaged marginal contribution of a factor 𝑖∈{𝑃, 𝐺, 𝐻} is
𝜏𝑖= 1
6 ∑
𝜋∈𝔖3
[𝑓(𝑆𝜋∪{𝑖}) −𝑓(𝑆𝜋)] ,
(5.1)
where 𝑆𝜋are the recipient factors already switched before 𝑖in permutation 𝜋. Averaging over all six orders
assigns shared interactions symmetrically; it is an arithmetic decomposition of the observed endpoints, not an
additive physical mechanism.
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
Contributions average the marginal switch across all six orders, in percentage points. The repaired analysis
redistributes unmet movement for the donor-base-only condition.
The base table accounts for the largest order-averaged change under this design. Its contribution includes
interactions with the evolving gradient and optimizer state. It cannot be read as a unique fraction caused
by physical clone misidentification. A clone permutation that leaves observable likelihoods unchanged is a
symmetry of the likelihood, so matching by index alone is not a test of semantic identity [4], [5]. The joint
assignment control uses the recipient’s current requests and therefore has access to feedback; it is a diagnostic
upper bound on how much better row targeting can look, not a deployable optimizer rule.
The archive contains 1,050 replay endpoints, including repeated fits. Their shared layouts, seeds and evaluation
walks rule out treating each row as an independent replicate. The companion paper reports controls for timing,
identity and numerical feasibility.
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
5.2 What the experiment identifies
Three conclusions survive the controls. First, copying row budgets across trajectories is systematically worse
than recomputing budgets on the receiving trajectory, and the gap is distributed across layouts with the same
sign. Second, the gap is not explained by a single scalar arithmetic factor: swapping the probability base,
the current gradient and the prior moments all change the result, with the base table contributing most under
this design. Third, much of the apparent advantage of a fixed coordinate system is an adaptive allocation
phenomenon: the same budget rule can move mass toward informative rows, but which rows are informative
changes as the learner’s beliefs and clone usage change. This reading is consistent with the row-wise Fisher-
geometric picture and with the softmax attenuation analysis of Mei et al. [11], [18], while leaving open how
much of the effect transfers to larger aliasing structures.
5.3 Relation to prior replay analyses
Replay studies in sequence learning typically distinguish what is replayed from how much is replayed. Here
the donor is not a fixed dataset of trajectories but an online Adam state computing normalized row budgets.
The four-way switch therefore resembles a counterfactual mediation analysis more than a standard ablation:
each endpoint is generated by a separate stochastic optimization run, and the interventions change later beliefs,
moments and data coverage. This is why the archived table averages across five layouts and five seeds and
why the companion paper adds common-checkpoint interventions in which the state is held fixed before the
one-step intervention [7].
The accent on adaptation also connects the CSCG results to mirror-descent and natural-gradient traditions
[12], [16], [20]. In those literatures, the geometry of the parameter space determines the direction of steepest
descent, while the step size controls how far the update travels. Our decomposition separates the budget (step
length) from the direction (normalized probability change), and it shows that the ranking of optimizers at a
fixed budget need not agree with their ranking under adaptive step sizes. The empirical tables should therefore
be read as statements about finite trajectories with specified schedules, not as universal claims about spherical
versus Euclidean geometry.
Switch the movement calculator from donor inputs to recipient inputs
Marginal effects averaged over six input orders. The unrounded values sum to the live recovery advantage.
Base probabilities
+10.91 pp
Current gradient
+2.07 pp
Moment history
+1.39 pp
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
6 Expanded benchmark protocol
6.1 Worlds and observation tracks
The design keeps the five historical worlds and adds rooms, mazes and directed graphs. Each family crosses
80 or 160 poses with five or ten observation symbols. Each combination contributes one development world
and four held-out worlds. We pair the symbolic and rendered tracks by world and seed.
A 32-by-32 pixel view shows local materials and visible portals. The shared encoder fits a twelve-component
projection and ten prototypes on development frames alone. A code can merge two wall colors or distin-
guish headings at a doorway. For every world the diagnostic record includes code occupancy and behavioral
equivalence classes. A bin with more than 32 poses exceeds the one-clone-per-pose capacity.
Topology and observation assignments both vary between the two aliasing levels. We use them as separate test
conditions. A comparison across levels does not isolate the causal effect of aliasing. All worlds are synthetic
finite-state systems, and every evaluation walk is a deterministic function of a fixed seed rather than a sample
from a natural-image distribution.
6.2 Comparisons and endpoints
The planned comparisons include softmax and signed-root Adam [10], [13], exponentiated gradient [19],
clone-graph expectation maximization and online EM [4], [9], a GRU [23] and a causal Transformer [24].
Training uses windows of 32 transitions and batches of 64. Training walks sample actions uniformly at ran-
dom. Predictors receive observations and actions. A separate diagnostic uses training poses to study clone
correspondence; this is an oracle diagnostic and is never available to a learner’s training loss. Some walks
can miss true poses even when they cover every observed transition block. Support is a learned property of
training data, not a guarantee that every evaluation transition has positive probability.
All models share tests of next-observation loss, three-step forecasting and localization with a symbol-
conditioned linear readout. The forecast integrates unseen intermediate observations. Neural predictors
receive no explicit-transition recovery score. Structural evaluation decodes clones using calibration data and
weights them using another walk; predictions are then scored on independent evaluation walks. Planning
evaluates navigation from a known pose using the decoded graph, which measures graph utility under a
supplied localization assumption rather than end-to-end visual navigation.
6.3 Prospective test and primary estimand
Let 𝑝post
𝑤,𝑠,𝑎,𝑥be the calibrated probability of the true successor pose summed over active destination clones for
source pose–action pair (𝑥, 𝑎) in world 𝑤and seed 𝑠. The primary outcome is the mean probability assigned
to the true successor over all pose–action pairs after 2,000 updates. Define the paired world-track effect
Δ(𝑘)
post−logit = 1
48
48
∑
𝑤=1
1
5
4
∑
𝑠=0
[ 1
3𝑃∑
𝑎,𝑥
𝑝post
𝑤,𝑠,𝑎,𝑥−1
3𝑃∑
𝑎,𝑥
𝑝logit
𝑤,𝑠,𝑎,𝑥] ,
(6.1)
where 𝑃is the number of poses in world 𝑤, the sum runs over poses 𝑥and actions 𝑎, and the evaluation walk
is fixed per world and seed. The hypothesis is Δpost−logit > 0 if post-Adam rescaling helps, and we report the
sign, magnitude, world counts and paired-seed denominators regardless of the observed direction.
The proposed method rescales the centered logit step after Adam has updated its moments as in Eq. (4.2).
The companion paper specifies the operator and its controls. Development runs guide implementation checks
and are never included in the held-out contrast. The held-out comparison averages paired seeds within each
world and then gives worlds equal weight within an observation track. Any comparison that loses a full seed
set must disclose the affected world count; failure rows remain in the ledger and receive no score [25].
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
6.4 Scope of inference
The 48 held-out worlds per track are fixed designs, not a random sample from a population of cognitive maps.
Seeds characterize training stochasticity conditional on those layouts. Consequently the paper emphasizes
paired effect sizes, signs and sensitivity ranges rather than treating individual slots, clones or poses as inde-
pendent replications. The broader scholarly framing connects the benchmark to aliased sequence models and
cognitive maps [4], [5], [8], but the formal estimand is deliberately narrower than a claim about biological or
natural-scene learning.
One benchmark, three roles for the layouts
Every square is one layout, with two observation tracks and five training seeds. The shaded set stays held out.
Historical
5
Development
12
Held out
48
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
7 What the new runs establish
7.1 Full slot inventory
Split
Planned
Complete
Failed
Absent
Historical
5,950
5,918
32
0
Development
14,280
14,261
19
0
Heldout
57,120
57,045
75
0
Counts refer to study slots. Complete includes reused references and checkpoint diagnostics. Failed counts
numerical failures. Absent includes unstarted slots, interrupted work and any records excluded from this
snapshot. Excluded fits with a short or unspecified horizon total 0. A slot count cannot serve as the number
of independent experimental units.
7.2 Prospective analysis
Paired change in correct successor mass, in percentage points. Each included world has all five paired seeds.
Positive changes favor rescaling. Native and TV compare ordinary and matched rescaling with logits. Shuffle
tests the placement of scales. TV shuffle repeats that test at matched movement. The planned denominator is
48 worlds per track.
Track / contrast
Worlds
Change
Positive
Symbolic / Native
48
-9.62
0
Symbolic / TV
48
-12.35
0
Symbolic / Shuffle
48
-11.57
0
Symbolic / TV shuffle
48
-12.26
0
Visual / Native
48
-7.63
0
Visual / TV
48
-9.74
0
Visual / Shuffle
48
-9.21
0
Visual / TV shuffle
48
-9.49
0
7.2.1
Additional held-out contrasts
The table below completes the pre-specified contrast set on the 48 held-out worlds per track from the veri-
fied local campaign. Entries are paired mean differences in correct-successor probability mass in percentage
points; positive values favor the named arm over ordinary logits. Every included world contributes all five
paired seeds. The EG denominator reflects three symbolic held-out fits that terminated with numerical failures;
no failed outcome is replaced by zero.
Track
Arm vs logits
Change (pp)
Positive worlds
Scored pairs
Failures
Symbolic
Post-Adam
rescaling
-9.62
0/48
240/240
0
Symbolic
Matched
post-Adam
-12.35
0/48
240/240
0
Symbolic
Shuffled
rescaling
+1.95
40/48
240/240
0
Symbolic
Matched
shuffled
-0.09
26/48
240/240
0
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
Track
Arm vs logits
Change (pp)
Positive worlds
Scored pairs
Failures
Symbolic
Square-root
signal to
logits
+17.25
48/48
240/240
0
Symbolic
Signed roots
+47.35
48/48
240/240
0
Symbolic
Clone EM
+28.25
48/48
240/240
0
Symbolic
Exponentiated
gradient
-35.87
0/47
237/240
3
Visual
Post-Adam
rescaling
-7.63
0/48
240/240
0
Visual
Matched
post-Adam
-9.74
0/48
240/240
0
Visual
Shuffled
rescaling
+1.59
43/48
240/240
0
Visual
Matched
shuffled
-0.25
20/48
240/240
0
Visual
Square-root
signal to
logits
+20.32
48/48
240/240
0
Visual
Signed roots
+45.93
48/48
240/240
0
Visual
Clone EM
+34.02
48/48
240/240
0
Visual
Exponentiated
gradient
-42.71
0/48
240/240
0
Source: verified local MIRAGE 1.0.0 campaign analysis (world_effects.csv, 48 held-out worlds per track,
five paired seeds per world). Control-arm failures remain in the inventory and receive no score.
7.2.2
Secondary endpoints
Correct-successor mass is the pre-specified primary endpoint, but a complete interpretation checks whether the
ranking depends on the scoring metric. For post-Adam rescaling, the direction is negative on every secondary
endpoint and track. Signed roots improve active-clone recovery, localization and predictive loss in both tracks.
Track
Contrast vs
logits
Active-clone
recovery (pp)
Localization (pp)
Next-observation
bits (lower better)
Three-step bits
(lower better)
Symbolic
Post-Adam
-7.68 (0/48)
-7.15 (0/48)
+0.0989 (48/48
worse)
+0.1922 (46/48
worse)
Symbolic
Signed roots
+35.34 (48/48)
+29.30 (48/48)
-0.3951 (0/48
worse)
-0.9673 (0/48
worse)
Visual
Post-Adam
-6.21 (0/48)
-5.10 (0/48)
+0.1181 (48/48
worse)
+0.2097 (48/48
worse)
Visual
Signed roots
+32.12 (48/48)
+28.86 (48/48)
-0.4088 (1/48
worse)
-0.9298 (1/48
worse)
Positive bit differences mean larger loss for the named arm; parenthetical counts give the number of worlds
in the indicated direction.
7.3 Limits of interpretation
A comparison of final recovery combines the immediate change with all subsequent learning. Checkpoint
interventions hold the starting state fixed but answer a shorter-horizon question [11], [12]. Both can change
sign across training stages. The distinction between local gradient geometry, adaptive preconditioning and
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
finite movement is therefore not a technicality: it determines whether a result is evidence about a coordinate
chart, an optimization algorithm or a particular schedule.
Equally weighted pose–action scores protect against a learner appearing better by retaining fewer active clones.
A decoder without calibration coverage can still score poorly even when predictions are good. The evaluation
should expose coverage, clone capacity, prediction loss and navigation success alongside structural recovery.
Non-identifiability remains: permuting clones within a symbol or duplicating a latent state can preserve ob-
servable likelihoods [4], [5]. Even an exact decoded graph is a predictive quotient of the latent process, not
proof of a unique hidden-state decomposition.
The images are synthetic. Their observation entropy and usable context differ from the symbolic task. Com-
pare learners within each track and report paired differences across representations; neither track establishes
performance on natural scenes, changed transition dynamics or biological tissue. The companion paper doc-
uments the intervention definitions, feasibility constraints and replay diagnostics. All empirical estimates are
conditional on the fixed 65-world roster, the frozen encoder and the published evaluation walks [7].
An endpoint has to pass four checks before it enters a final estimate
A completed schedule can still contain documented numerical failures. Missing outcomes stay visible.
01
Integrity
Match the world, inputs and engine to their frozen digests.
02
Support
Verify observation support and preserve unavailable exchanges.
03
Pairing
Compare the same track, world, training seed and horizon.
04
Aggregation
Summarize complete seeds inside each world before combining layouts.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
19

## Page 20

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
8 Development checks
Training used seeds 0–4 on the same 80-pose development room (rooms-80-5-0). Each entry below gives
the mean probability mass on the correct successor (%) after 2,000 updates.
Track
Logits
Rescaled
Matched
Matched shuffle
Roots
Symbolic
43.42
26.25
22.70
45.38
96.63
Visual
74.04
65.49
62.67
73.46
99.98
8.1 Paired changes within the room
Entries give the mean difference in percentage points, followed by the number of strictly positive differences
among five seeds. A missing partner removes that contrast for the track (n/a).
First rule minus second
Symbolic
Visual
Rescaled −logits
-17.17 (0/5)
-8.55 (0/5)
Matched rescaling −logits
-20.72 (0/5)
-11.37 (0/5)
Rescaled −shuffle
-18.70 (0/5)
-7.78 (0/5)
Matched rescaling −matched shuffle
-22.68 (0/5)
-10.79 (0/5)
Roots −logits
+53.21 (5/5)
+25.94 (5/5)
Matched roots −logits
+53.57 (5/5)
+25.93 (5/5)
Live −donor replay
+42.07 (5/5)
+21.63 (5/5)
Joint assignment −donor replay
+41.52 (5/5)
+22.31 (5/5)
LR −LL
+45.59 (5/5)
+24.99 (5/5)
RL −LL
-13.67 (0/5)
-10.59 (0/5)
LR −RL
+59.25 (5/5)
+35.58 (5/5)
Rescaling changes the logit direction after Adam. Matched rules target the native logit step’s mean TV. Shuf-
fling permutes the multipliers within rows. Joint assignment uses current requests to place donor amounts.
For repeated interventions, the first letter sets the allocation, the second the direction (L for logits, R for roots).
Relative to LL, LR changes direction and RL changes allocation. Their difference combines both changes and
all later trajectory divergence.
Scope. These five seeds measure variation in one room. They cannot establish performance on other layouts.
Changing the observation track can alter code occupancy, model size and the diﬀiculty of localization.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
20

## Page 21

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
9 Comparable prediction tasks
9.1 A shared baseline panel
Held-out worlds with full paired baselines. Results are conditional on successful training.
Learner
Worlds
Next
Third
Pose %
Symbolic / Logit
47
0.5299
1.0655
55.4
Symbolic / Root
47
0.1542
0.1361
84.7
Symbolic / EG
47
1.3018
2.0175
27.5
Symbolic / EM
47
0.2018
0.3087
73.4
Symbolic / GRU
47
0.4910
0.9298
55.6
Symbolic / Transformer
47
0.6201
1.3493
40.2
Visual / Logit
48
0.5618
1.0443
63.9
Visual / Root
48
0.1530
0.1144
92.8
Visual / EG
48
1.7147
2.5190
33.4
Visual / EM
48
0.1777
0.1854
86.6
Visual / GRU
48
0.4657
0.7406
72.4
Visual / Transformer
48
0.7050
1.3472
52.2
Only worlds with all six baselines at the planned horizon enter the panel for a given observation track. The
selection rule removes differences in which worlds contribute to each learner. It can still omit worlds that
proved diﬀicult for one learner. The full ledger retains numerical failures.
9.2 How to interpret the scores
Next is the average surprise of the next observation in bits. For an evaluation walk with predictionŝ 𝑝𝑡and
observations 𝑦𝑡+1, it is
𝐿next = −1
𝑁
𝑁
∑
𝑡=1
log2̂ 𝑝𝑡(𝑦𝑡+1 ∣ℎ𝑡, 𝑎𝑡+1),
(9.1)
where ℎ𝑡is the learner’s available history or finite window. Lower values indicate more probability on the
observed outcome. This is a proper scoring rule for probabilistic forecasts [25].
Third is surprise three actions ahead. It evaluates the final target while integrating over the two intermediate
observations; a model that depends on seeing each intermediate cue may predict well one step ahead and
poorly over this horizon. The forecast is a marginal likelihood over latent intermediate observations, not a
plug-in prediction using the true intermediate views.
Pose reports the percent of correctly decoded positions and headings, or graph states, using a calibrated linear
readout conditioned on the observed symbol. Localization performance depends on which states the calibra-
tion walk covers and whether the decoder uses training-only or test data; the benchmark fixes calibration and
evaluation walks so that the readout is not refit to the test trajectory. It measures how much state information
the chosen representation makes linearly accessible, not whether the representation is a unique map.
Neural hidden states and clone beliefs can both support these tasks [23], [24]. Only explicit transition models
enter the structural, navigation and row-intervention analyses. Low predictive loss does not by itself establish
that the learner recovered a graph suitable for planning: a predictive model can average over aliased states,
while a planner must represent the distinctions needed for counterfactual actions. Conversely, a graph can score
well on active-clone argmax accuracy while assigning little probability mass to the true successor, which is
why the benchmark reports fixed-pair mass and predictive loss alongside structural recovery.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
21

## Page 22

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
10 Discussion and conclusions
10.1 What the replication and interventions establish
The spherical learner is not a new coordinate system: squared spherical transition rows were already used for
recursive hidden Markov identification in the 1990s [10], [15], and the map from positive roots to the simplex
is closely related to mirror-descent reparameterizations and Hadamard parameterizations [16], [17]. What
the present work establishes is narrower and empirically sharper. Under a fixed aliased clone graph, matched
data, matched initialization and matched optimization budgets, the signed-root Adam update recovers the
transition graph far more reliably than ordinary softmax logits: the local 65-world campaign (48 held-out
worlds per track) gives +47.35 percentage points on symbolic observations and +45.93 points on visual
codes in correct-successor mass, with all 48/48 held-out worlds positive in each track and complete 240/240
paired-seed scoring. The same ranking appears in active-clone recovery, localization and next-observation
loss (the campaign results), so the result is not an artifact of the active-clone denominator.
The post-Adam rescaling intervention behaves differently. Rescaling a centered logit Adam direction after
the moment update lowers held-out successor mass by −9.62 points on symbolic worlds and −7.63 points
on visual worlds, with all 48 worlds in each track negative. TV-matched rescaling is worse still (−12.35 and
−9.74 points), while shuffling the multipliers within each row recovers a small positive mean (+1.95 and +1.59
points) that does not survive movement matching (−0.09 and −0.25 points). These contrasts imply that the sign
and magnitude of a finite update cannot be read off from the local derivative alone: the interaction between
the probability scale, the running second moment and the clipping rule [13], [14] reverses the local intuition
that larger steps toward rare destinations should help.
The replay and shared-checkpoint analyses explain why “movement” is not one quantity. Copying donor row
budgets to a signed-root recipient loses 14.37 points relative to recomputing budgets on the recipient’s own
trajectory in the historical five-layout study; joint reassignment recovers part of the gap by adapting row targets
to current requests. The three-factor input decomposition attributes the largest order-averaged contribution to
the probability base (+10.91 points repaired), with smaller contributions from the current gradient (+2.07) and
optimizer history (+1.39). These are descriptive Shapley-style averages of coupled trajectories, not additive
causal shares in a linear system [11], [12]. Their practical message is that a row budget is defined relative to
the state and optimizer history that produced it; transferring a scalar budget across learners silently transfers
a different optimization problem.
10.2 Relation to learning theory and information geometry
The row-level identities above connect three levels of description. The ambient gradient 𝑔𝑖= −𝜉𝑖/𝑝𝑖is
large on rare destinations when they receive expected count, the logit gradient 𝑝𝑖ℎ𝑖attenuates it by 𝑝𝑖, and
the squared-root chart has a Fisher metric equal to the ambient Euclidean metric on the positive orthant of
the sphere [11], [12]. That geometric fact alone does not predict which optimizer wins under Adam. A local
natural-gradient or Riemannian interpretation would require a metric-weighted step and an explicit treatment
of the boundary, whereas Adam uses a diagonal adaptive preconditioner plus bias correction [13], [21], [22].
Our results should therefore be read as evidence about finite adaptive trajectories in two charts, not as a theorem
that one chart is universally superior.
The softmax attenuation literature provides the complementary intuition [18]. A small probability suppresses
the logit gradient and its accumulated moments, whereas the root coordinates keep a larger signal for the same
expected-count evidence. Yet the post-Adam intervention shows that simply amplifying small-probability
components can hurt: the centered rescaling changes both the relative signal and the interaction with Adam’s
epsilon and momentum. The strong transfer of the square-root weighting to logits (+17.25 and +20.32 points
without changing the output map) supports the view that the signal entering the adaptive moments is a major
contributor, while the difference between ordinary logits and signed roots at matched movement shows that
the probability map and boundary behavior matter as well.
Non-identifiability limits all structural claims. A clone graph is defined only up to permutation of clones
within an observation symbol, and duplicating a hidden state while splitting its incoming mass can preserve
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
22

## Page 23

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
every observable likelihood [4], [5]. Exact active-clone recovery is therefore evidence of a useful predictive
quotient, not proof that the learned latent variables equal a unique physical state. The benchmark mitigates
this by fixing calibration and evaluation walks, reporting fixed pose–action mass, and including clone-EM,
neural sequence models and exact replay controls [9], [23], [24], [25]. None of those controls removes the
fundamental identifiability boundary.
10.3 Limitations
1. Fixed world roster. The 65 worlds span three synthetic families, two sizes, two observation alphabets
and two observation tracks, but they are finite designs rather than a random sample. The 48 held-out
worlds per track support conditional paired inference, not population-wide generalization to natural
scenes or arbitrary POMDPs.
2. Platform-conditioned numerics. The verified local campaign ran on Apple Silicon with a recorded
arm64/Clang/Python/Torch protocol. An earlier arithmetic study in this project showed that compiler
contraction and initial-matrix roundoff can shift signed-root endpoints by several percentage points
on identical inputs. Cross-platform readings are therefore comparisons of complete runs, not bitwise
replications, and local and cloud cells must not be spliced.
3. Control-arm failures.
The local campaign retained 126 direct numerical failures:
121 in the
logit_matched control and 5 in exponentiated gradient. The primary post, logit and root arms were
complete, but EG contrasts lose three symbolic pairs and its negative result must be read with that
denominator. Reverse-match and EG continuation diagnostics (121 and 5 verified runs) are exploratory
and never replace the frozen failures.
4. Evaluation supervision. The structural decoder uses calibration walks to label active clones, and the
navigation probe uses a known-pose planner. These are diagnostic scores of a learned graph, not end-
to-end visual localization or reinforcement-learning results.
5. Finite-step interventions. Common-checkpoint and replay interventions hold one aspect of an update
fixed at a moment, but subsequent gradients, moments, beliefs and clone identities diverge. They bound
mechanisms rather than identify immutable causal fractions.
6. Visual encoder. The visual track uses a frozen encoder fitted on development frames alone. End-to-end
differentiable CSCGs [6] and joint perceptual learning remain open comparisons.
10.4 Open questions
Four questions follow directly from the results. First, which boundary-aware parameterization best preserves
useful signal near zero without amplifying noise: a signed-root chart, a soft floor, a trust-region mirror step, or
a log-domain posterior gradient? Second, can the benefit of reconstructing row budgets on the learner’s own
trajectory be obtained without donor feedback, for example through an online predictor of row information?
Third, how does the allocation–direction decomposition change under stochastic transitions, non-uniform
action policies, rare doors or changing connectivity? Fourth, do the gains persist for larger worlds, longer
horizons and jointly trained visual encoders, where the computational and identifiability tradeoffs differ? A
prospective multi-layout study with nested layout and seed variation is the natural next step [3], [4].
10.5 Reproducibility and availability
The verified local campaign contains 650 cases and 77,350 terminal slots (120 development, 50 historical and
480 held-out cases across two tracks and five seeds). Strict verification, archive qualification and an indepen-
dent second-host readback passed; both archive manifests agree on all 70,855 common files. The source code,
tests, protocol generator, analysis scripts, evidence summary and release artifacts are available in the public
repository at https://github.com/docxology/MIRAGE, archived with version DOI 10.5281/zenodo.25615070
and concept DOI 10.5281/zenodo.25615069. The full campaign archive, per-cell receipts, logs and contin-
uation diagnostics remain preserved in the local evidence store and are summarized in the accompanying
evidence package.
The release can be checked directly from the repository with:
python scripts/compute.py verify /path/to/campaign
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
23

## Page 24

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
python scripts/qualify.py /path/to/campaign /path/to/delivery
The historical audit, original review claims, archived tables and release-candidate provenance remain separate
records; they are not pooled with the prospective campaign.
10.6 Author contributions, funding and competing interests
Conceptualization, software, formal analysis, investigation, data curation, visualization, writing and project
administration: Daniel Ari Friedman. The work received no external funding and the author declares no com-
peting interests. No human subjects or animal experiments were involved. The original spherical learning
study and its archive are cited as external evidence; the author thanks the developers of the open-source scien-
tific Python, C++ and TeX tools used to build and verify the benchmark. Any errors of interpretation remain
the author’s responsibility.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
24

## Page 25

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
11 Reproducibility and provenance
11.1 How to trace a result
Start with the independent Cognitive maps on the sphere audit. Sections 19–27 document displacement and
crossings, 28–36 describe shared checkpoints and 37–48 examine replay. Its claim ledger distinguishes claims
in the paper from proposed challenges. The original study’s web text, linked manuscript and experiment
archive are distinct versions; the audit treats the web version as authoritative for the claims it assesses [7].
The manuscript generator hashes five archived tables before reading them. The experiment tree binds the
historical cells to those hashes and records the supplied inventory separately. The local design commitment
remains frozen, with no outcome entered into it. No independent preregistration timestamp is claimed. His-
torical measurements, one-room development reruns and the prospective 65-world benchmark have separate
denominators and are never pooled into a single sample size.
The following command recomputes historical tables from saved data without retraining the models.
python scripts/z_generate_manuscript_variables.py --inspect E001
References
[1]
J. O’Keefe and J. Dostrovsky, “The hippocampus as a spatial map. Preliminary evidence from unit ac-
tivity in the freely-moving rat,” Brain Research, vol. 34, no. 1, pp. 171–175, 1971, doi: 10.1016/0006-
8993(71)90358-1.
[2]
E. I. Moser, E. Kropff, and M.-B. Moser, “Place cells, grid cells, and the brain’s spatial repre-
sentation system,” Annual Review of Neuroscience, vol. 31, pp. 69–89, 2008, doi: 10.1146/an-
nurev.neuro.31.061307.090723.
[3]
T. E. J. Behrens et al., “What is a cognitive map? Organizing knowledge for flexible behavior,” Neuron,
vol. 100, no. 2, pp. 490–509, 2018, doi: 10.1016/j.neuron.2018.10.002.
[4]
D. George, R. V. Rikhye, N. Gothoskar, J. S. Guntupalli, A. Dedieu, and M. Lázaro-Gredilla, “Clone-
structured graph representations enable flexible learning and vicarious evaluation of cognitive maps,”
Nature Communications, vol. 12, p. 2392, 2021, doi: 10.1038/s41467-021-22559-5.
[5]
R. V. Raju, J. S. Guntupalli, G. Zhou, C. Wendelken, M. Lázaro-Gredilla, and D. George, “Space is
a latent sequence: A theory of the hippocampus,” Science Advances, vol. 10, no. 31, p. eadm8470,
2024, doi: 10.1126/sciadv.adm8470.
[6]
A. Nikzad et al., “Differentiable clone-structured causal graphs for end-to-end cognitive map learning
from image sequences,” arXiv preprint arXiv:2607.12382, 2026, Available: https://arxiv.org/abs/26
07.12382
[7]
M. Lázaro-Gredilla, T. Miconi, Y. Zheng, W. Sun, and D. George, “Latent credit assignment: Gradient
descent on the sphere learns plannable cognitive maps under strong aliasing,” The Stacks, 2026, doi:
10.82153/8n6a-3y34.
[8]
L. R. Rabiner, “A tutorial on hidden markov models and selected applications in speech recognition,”
Proceedings of the IEEE, vol. 77, no. 2, pp. 257–286, 1989, doi: 10.1109/5.18626.
[9]
O. Cappé, “Online EM algorithm for hidden markov models,” Journal of Computational and Graphi-
cal Statistics, vol. 20, no. 3, pp. 728–749, 2011, doi: 10.1198/jcgs.2011.09109.
[10]
I. B. Collings, V. Krishnamurthy, and J. B. Moore, “On-line identification of hidden markov models
via recursive prediction error techniques,” IEEE Transactions on Signal Processing, vol. 42, no. 12,
pp. 3535–3539, 1994, doi: 10.1109/78.340791.
[11]
G. Montúfar, J. Rauh, and N. Ay, “On the fisher metric of conditional probability polytopes,” Entropy,
vol. 16, no. 6, pp. 3207–3233, 2014, doi: 10.3390/e16063207.
[12]
S. Amari, “Natural gradient works eﬀiciently in learning,” Neural Computation, vol. 10, no. 2, pp.
251–276, 1998, doi: 10.1162/089976698300017746.
[13]
D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in International conference
on learning representations (ICLR), 2015. Available: https://arxiv.org/abs/1412.6980
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
25

## Page 26

MIRAGE
COGNITIVE MAPS UNDER ALIASING
Version 1.0.0
[14]
S. J. Reddi, S. Kale, and S. Kumar, “On the convergence of adam and beyond,” in International con-
ference on learning representations (ICLR), 2018. Available: https://arxiv.org/abs/1904.09237
[15]
I. B. Collings and T. Rydén, “A new maximum likelihood gradient algorithm for on-line hidden markov
model identification,” in Proceedings of the IEEE international conference on acoustics, speech, and
signal processing (ICASSP), 1998, pp. 2261–2264. doi: 10.1109/ICASSP.1998.681599.
[16]
E. Amid and M. K. Warmuth, “Reparameterizing mirror descent as gradient descent,” in Advances in
neural information processing systems (NeurIPS), 2020. Available: https://proceedings.neurips.cc/p
aper_files/paper/2020/file/604b37ea63ea51fa5fb3d8a89ec056e6-Paper.pdf
[17]
Q. Li, D. McKenzie, and W. Yin, “From the simplex to the sphere: Faster constrained optimization
using the hadamard parametrization,” arXiv preprint arXiv:2112.05273, 2021, Available: https://arxi
v.org/abs/2112.05273
[18]
J. Mei, C. Xiao, B. Dai, L. Li, C. Szepesvári, and D. Schuurmans, “Escaping the gravitational pull of
softmax,” in Advances in neural information processing systems (NeurIPS), 2020. Available: https://
proceedings.neurips.cc/paper_files/paper/2020/file/f1cf2a082126bf02de0b307778ce73a7-Paper.pdf
[19]
J. Kivinen and M. K. Warmuth, “Exponentiated gradient versus gradient descent for linear predictors,”
Information and Computation, vol. 132, no. 1, pp. 1–63, 1997, doi: 10.1006/inco.1996.2612.
[20]
A. Beck and M. Teboulle, “Mirror descent and nonlinear projected subgradient methods for convex
optimization,” Operations Research Letters, vol. 31, no. 3, pp. 167–175, 2003, doi: 10.1016/S0167-
6377(02)00231-6.
[21]
P.-A. Absil, R. Mahony, and R. Sepulchre, Optimization algorithms on matrix manifolds. Princeton,
NJ: Princeton University Press, 2008.
[22]
S. Bonnabel, “Stochastic gradient descent on riemannian manifolds,” IEEE Transactions on Automatic
Control, vol. 58, no. 11, pp. 2211–2224, 2013, doi: 10.1109/TAC.2013.2254619.
[23]
J. Chung, C. Gulcehre, K. Cho, and Y. Bengio, “Empirical evaluation of gated recurrent neural net-
works on sequence modeling,” arXiv preprint arXiv:1412.3555, 2014, Available: https://arxiv.org/ab
s/1412.3555
[24]
A. Vaswani et al., “Attention is all you need,” in Advances in neural information processing systems
(NeurIPS), 2017. Available: https://arxiv.org/abs/1706.03762
[25]
T. Gneiting and A. E. Raftery, “Strictly proper scoring rules, prediction, and estimation,” Jour-
nal of the American Statistical Association, vol.
102, no.
477, pp.
359–378, 2007, doi:
10.1198/016214506000001437.
[26]
Y. Loewenstein, A. Kuras, and S. Rumpel, “Multiplicative dynamics underlie the emergence of the
log-normal distribution of spine sizes in the neocortex in vivo,” Journal of Neuroscience, vol. 31, no.
26, pp. 9481–9488, 2011, doi: 10.1523/JNEUROSCI.6130-10.2011.
Daniel Ari Friedman
/
Active Inference Institute
/
December 2026
26


---
*Extraction method: pymupdf*
