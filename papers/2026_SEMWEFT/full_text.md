# Full Text: SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms

> Extracted from `SEMWEFT.pdf`

---

## Page 1

SEMWEFT
Semantic Embedding Maps With Explicit Fiber Terms
Daniel Ari Friedman
ORCID: 0000-0001-6232-9096
2026-12-06

## Page 2

Graphical abstract
What a semantic map measures
The synthetic lifts share a projected path. Their common occupation and current accompany different values of a readout along
fiber coordinate 1.
2

## Page 3

Graphical abstract
Lexical density and the decision across checkpoints
The earlier-material bat density is shown at 0.35 calibration SD. The middle panels follow component edits at the answer cue
of a separate battery. The lower panels compare 4 checkpoints on a battery of 8 nouns and on patches of the anchor state with
the clue first.
3

## Page 4

Graphical abstract
How to use the atlas
The software example maps held-out paths and attributes an aﬀine score. The lower panels give exact intervals for comparisons
between training objectives: the validation grammar test over 10 seeds and the endpoint controls over 48 seeds.
4

## Page 5

Contents
1
Abstract
7
2
What a semantic map can recover
7
2.1
From contexts to peaks . . . . . . . . . . . . . . .
7
2.2
From a hidden trajectory to a prediction . . . . .
8
2.3
What the experiments can test . . . . . . . . . . .
8
2.4
Reading a trajectory in both directions . . . . . .
10
3
From an ordered process to a semantic field
10
3.1
What carries the intensity? . . . . . . . . . . . . .
10
3.2
A chart and its fiber . . . . . . . . . . . . . . . . .
11
3.3
How many observations support a comparison?
.
11
3.4
Sampling units and field sensitivity
. . . . . . . .
13
3.5
A chart for one named decision
. . . . . . . . . .
13
3.6
Which variance preserves the decoder?
. . . . . .
15
4
The crossed answer-vocabulary battery
15
4.1
Separating the displayed answers from the scored
answers . . . . . . . . . . . . . . . . . . . . . . . .
15
4.2
Ambiguous words under crossed displays and read-
outs . . . . . . . . . . . . . . . . . . . . . . . . . .
17
4.3
Word geometry, answer tokens and fiber interven-
tions . . . . . . . . . . . . . . . . . . . . . . . . . .
18
5
A single token across semantic neighborhoods
18
5.1
Measuring the anchor and decision cue . . . . . .
18
5.2
What the discarded coordinates contribute . . . .
19
5.3
Occupation and semantic intensity in real prefixes
20
6
Following a semantic decision through depth
20
6.1
Observations and common coordinates
. . . . . .
20
6.2
A decision criterion for the fiber . . . . . . . . . .
21
6.3
Do robust peaks imply a reliable chart decision? .
21
6.4
Following a preference through the decoder . . . .
22
6.5
Peak survival across blocks and scales . . . . . . .
22
6.6
When the hidden fiber changes a decision . . . . .
23
6.7
Which semantic peaks survive a family deletion? .
23
7
Do semantic peaks transfer between decoders?
24
7.1
Matched terminal anchor densities . . . . . . . . .
25
7.2
Intervening on a residual and reading the final logits 25
7.3
Propagating a residual edit to the vocabulary head
26
7.4
Which peaks replicated, and which changed a de-
cision? . . . . . . . . . . . . . . . . . . . . . . . . .
26
8
Generalization across clue vocabularies and presen-
tation families
27
8.1
Moving the answer options after the anchor
. . .
27
8.2
Generalization across formats and lexical clues . .
28
8.3
Does a pretrained model respond to donor sense?
28
8.4
Specificity of a matched donor interchange . . . .
30
8.5
When a pair separates inside a single peak . . . .
30
8.6
From lexical separation to final choices . . . . . .
31
8.7
Replication on new anchors and continuation tokens 31
8.8
Where peaks emerge for new target tokens . . . .
32
8.9
Which prompt blocks support a pair of peaks? . .
32
8.10
Which detected peaks survive paired block deletion? 34
9
Focal anchors on new materials
34
9.1
Do the focal anchors replicate on new materials?
34
9.2
Do peaks and fiber effects recur for seal and bat?
35
9.3
Scaling a matched fiber edit
. . . . . . . . . . . .
35
9.4
How a matched fiber transfer changes with dose .
37
9.5
Separating the source of the format from the
source of the clue
. . . . . . . . . . . . . . . . . .
37
9.6
Format and clue origins across decoder depth
. .
38
9.7
When a measured dose grid misses a preference
change . . . . . . . . . . . . . . . . . . . . . . . . .
38
9.8
Fresh contexts and replacements at intermediate
layers . . . . . . . . . . . . . . . . . . . . . . . . .
39
9.9
Peak survival and donor controls on new contexts
40
9.10
Rotating the measured lexical plane . . . . . . . .
40
9.11
How the lexical field depends on viewing direction
41
9.12
Is the suﬀix response additive across chart and fiber? 41
9.13
Natural chart and fiber displacements through the
decoder . . . . . . . . . . . . . . . . . . . . . . . .
43
9.14
Which peaks exist in the lexical plane? . . . . . .
43
9.15
Modes of the smoothed lexical plane
. . . . . . .
45
9.16
Why additive terminal states can change the pre-
dicted winner . . . . . . . . . . . . . . . . . . . . .
45
9.17
Peak rules on identical states and additive predic-
tions by donor sense . . . . . . . . . . . . . . . . .
46
9.18
Does training stage account for the checkpoint dif-
ference? . . . . . . . . . . . . . . . . . . . . . . . .
46
9.19
Donor allocations by training stage and matched
training controls . . . . . . . . . . . . . . . . . . .
48
9.20
Checks that need raw residual states
. . . . . . .
48
9.21
Does the state at the word itself reach the answer?
49
9.22
Anchor-site and cue-site patching by depth . . . .
50
10 Teaching a decoder a fixed semantic chart
50
10.1
Corpus and paired intervention . . . . . . . . . . .
50
10.2
What transferred to held-out constructions . . . .
51
10.3
Field shaping across training . . . . . . . . . . . .
52
10.4
Replicating the training intervention across seeds
52
10.5
Replicating field training across seeds . . . . . . .
54
10.6
Swapping fibers between matched prompts after
training . . . . . . . . . . . . . . . . . . . . . . . .
54
10.7
Transporting a fiber between matched senses . . .
56
10.8
Paired training cohorts . . . . . . . . . . . . . . .
56
10.9
How seed cohorts change the estimated accuracy
gain . . . . . . . . . . . . . . . . . . . . . . . . . .
57
10.10
Does fitting the field also improve the answer? . .
57
10.11
Accuracy across the training budget . . . . . . . .
57
10.12
Does the training advantage travel to new gram-
mar frames?
. . . . . . . . . . . . . . . . . . . . .
58
10.13
How field training transfers to new grammar . . .
59
10.14
How much weight should the field receive during
training?
. . . . . . . . . . . . . . . . . . . . . . .
59
10.15
How auxiliary loss strength changes held accuracy
60
10.16
Which ingredients of the field objective matter? .
60
10.17
A loss weight chosen in advance on a validation
grammar
. . . . . . . . . . . . . . . . . . . . . . .
61
11 What the experiments identify
61
12 Scope, limits and access
62
12.1
What the measurements support . . . . . . . . . .
62
12.2
Code, data and materials . . . . . . . . . . . . . .
63
13 Mathematical appendix
63
13.1
Why a peak disappears . . . . . . . . . . . . . . .
63
13.2
When a rare mode survives . . . . . . . . . . . . .
64
13.3
Frames, transport and a compatibility test . . . .
64
13.4
Which geometric measurements survive a frame
change . . . . . . . . . . . . . . . . . . . . . . . . .
66
14 Worked applications:
changing the code that a
model subsequently reads
66
14.1
A two-decision intervention . . . . . . . . . . . . .
66
14.2
A history with actual code revisions . . . . . . . .
67
14.3
Edited environments and historical code
. . . . .
68
15 Supplementary material
68
15.1
Ontology and units
. . . . . . . . . . . . . . . . .
68
15.2
Sampling, map support and file edits . . . . . . .
71
15.3
Pretrained model measurements . . . . . . . . . .
72
15.4
Training objectives and paired seeds . . . . . . . .
74
15.5
Crossed vocabulary and intervention estimates . .
75
15.6
Fiber doses, peak replication and training confir-
mation
. . . . . . . . . . . . . . . . . . . . . . . .
76
15.7
Crossed materials, continuous dose intervals and
training budgets . . . . . . . . . . . . . . . . . . .
76
15.8
Fresh-context edits and planar sensitivity . . . . .
78
15.9
Training transfer across grammar frames . . . . .
79
15.10
Natural chart and fiber interventions
. . . . . . .
79
15.11
Planar density modes and their occupied basins .
80
15.12
Auxiliary field strength and grammar accuracy . .
81
5

## Page 6

15.13
Measured terminal normalization
. . . . . . . . .
82
15.14
Measurement sites and study index . . . . . . . .
82
15.15
Training stage, raw-state checks and training con-
trols . . . . . . . . . . . . . . . . . . . . . . . . . .
85
6

## Page 7

1
Abstract
For the ambiguous word bank, a 2-coordinate chart of Qwen3-0.6B states at the word identified the authored sense of 16 of 16
held-out uses, while the decoder at a later answer cue chose the designated topic word for 9 of them. SEMWEFT (Semantic
Embedding Maps With Explicit Fiber Terms) measures such discrepancies. It maps contextual states on calibration-fitted axes.
The fiber over a point of the chart holds every hidden state with those displayed coordinates; changing the part of a state outside
the chart moves it within its fiber. A peak rule asks whether held-out states form a separate prominent density maximum for
each sense along a chart axis. For a final normalized state and a specified token pair, the contribution of the off-chart part to
the log-odds is exact. For an earlier raw state, a donor edit replaces that part with another prompt’s and runs the remaining
decoder.
In an experiment on 8 nouns, the post-trained Qwen3-0.6B checkpoint and the base SmolLM2-135M checkpoint each received
8,192 raw completion prompts. On held-out formats and clues, 5 nouns retained sense-matched projected peaks in both check-
points under every specified omission. Each held comparison is a binary choice between the displayed answer words, and several
comparisons share a prefix. The intended displayed token won 1,574 of 2,048 such comparisons in Qwen and 1,331 in SmolLM2.
In a separate crossed-material experiment on seal and bat, 14 of 16 terminal fields passed the projected full-sample rule, 8 passed
the planar basin rule, and 2 of 16 planar fields kept a sense-matched pair under every format-and-clue omission. In a further
donor experiment on 1,024 fresh prompts per checkpoint, adding the separately normalized chart-only and fiber-only effects
predicted a different strict winner from the joint edit in 39 of 3,072 terminal donor cases, each within 0.0904 nats of a tie. On
that donor battery the base release of the post-trained checkpoint passed the same peak tests and showed opposing chart and
fiber allocations like those of the smaller base model. In decoders trained from 10 new matched seeds at several field weights,
the advantage of true over shuffled field labels took different point estimates on the original and the newly authored grammar
frames, and no step between adjacent weights changed it by an amount whose interval excluded zero. With the loss weight
fixed in advance on a validation grammar, field training exceeded shuffled-label training on newly authored frames that reuse
the training vocabulary by +5.50 percentage points averaged over training, with an exact interval from +2.72 to +8.39 over 10
further seeds. Together these measurements identify which conclusions depend on the chart, the wording of the alternatives, and
the decoder computation at the site of an intervention.
2
What a semantic map can recover
One selected prompt supplies the clue “the slugger prepared for a home run” before the word bat. At the later answer cue, a
2-dimensional chart of the Qwen3-0.6B state gives log-odds of +0.21 nats (natural-logarithm units) for animal relative to sport.
The part of the same state outside the chart contributes -2.57 nats relative to the training-mean fiber. Including it gives full
log-odds of -2.36 nats. The chart gives a preference for animal and the complete state gives a preference for sport sec. 6.5, tbl. 5.
The weights, prompt and vocabulary entries are identical in these readings. Which aspects of a decision can a semantic map
preserve?
2.1
From contexts to peaks
The premise that a word’s surroundings reveal its sense has a long empirical history. Schütze grouped occurrences by the vectors
of their surrounding contexts to discriminate senses without labeled training examples [Schütze, 1998]. The Word-in-Context
benchmark asks whether two uses of the same word share a meaning, giving a representation an external criterion for success
[Pilehvar and Camacho-Collados, 2019]. Supplying candidate senses changes that task and can improve judgments of same-word
usage [Zhou et al., 2026]. Our output measure specifies a pair of continuation tokens, whereas the benchmark asks whether a
pair of contextual uses shares a reading at its own granularity. Contextual language models supply a representation for each
occurrence at each layer. Their geometry also changes with depth, including the extent to which vectors concentrate in common
directions [Ethayarajh, 2019]. Reif and colleagues visualized the fine-grained geometry of word senses in BERT, and contextual
sense-vector methods assign a sense by comparing a usage with sense-specific representations [Reif et al., 2019, Loureiro and
Jorge, 2019]. Our anchor maps ask when such separation persists across smoothing widths and held-out materials, then relate
it to a later decoder decision. In our lexical study the anchor is the occurrence of the ambiguous word, and a disambiguating
clue precedes it. Zeng and colleagues study the complementary case, in which clarifying evidence arrives after the ambiguous
token. They trace how subsequent positions retrieve information from that token [Zeng et al., 2026]. Our decision cue comes
after the anchor, once the prompt has offered the candidate continuations. We can therefore change the order of those options
while preserving the entire prefix through the anchor. A change in preference under this manipulation identifies sensitivity to
information supplied downstream of the mapped word eq. 22.
An authored contrast assigns a sense in advance.
Haber and Poesio instead collected graded similarity and co-predication
judgments from people.
Some related interpretations occupied intermediate positions between an identical reading and an
unrelated meaning, and contextual embeddings recovered some distinctions more consistently than others [Haber and Poesio,
2021]. Usage-level judgments test the granularity imposed by an experimenter’s binary labels, and they can be collected even
when an inventory assigns discrete senses [Erk et al., 2009, Trott and Bergen, 2021]. A pair of peaks for an authored contrast
gives evidence about the selected readings and prompts, and the scope section states what it leaves open sec. 12.
A density peak summarizes where a set of contexts falls after projection and smoothing. Two populations with overlapping
coordinates can give a single peak even with unlimited samples.
Conversely, an isolated observation can form a peak at a
7

## Page 8

suﬀiciently narrow bandwidth. Silverman used bandwidth to investigate multimodality, and the mode tree of Minnotte and
Scott follows the locations of modes across smoothing scales [Silverman, 1981, Minnotte and Scott, 1993]. We add a linguistic
criterion to the geometric one. We ask whether the prominent maxima match the sense medians one to one and survive removal
of each held-out format and each held-out clue pair eq. 17. We also compare the senses within each format–clue pair. On the
Qwen map for bat, 16 of 16 paired shifts point in the calibration-defined direction. The number of prominent marginal maxima
at the registered bandwidth is 1 sec. 8, tbl. 8. A population construction shows that these outcomes are compatible Proposition
11. These two summaries preserve different information from the same observations.
A projection can also conceal distinctions already present within the display plane. We therefore compare marginal peaks along
calibrated directions with stationary points of the bivariate density itself. For a planar Gaussian mixture, finding a maximum
requires checking the gradient and curvature, and the sense labels provide an independent check on who occupies its basin.
Changing the viewing direction, changing the kernel width and removing a family of prompts answer different questions about
replication sec. 9.14.
2.2
From a hidden trajectory to a prediction
SEMWEFT tracks a sequence of hidden states through a specified chart. Occupation density measures how much sampled mass
falls per unit chart length or area. Semantic intensity averages a named score near each location, for example the log-odds of
animal against sport. Directed current weights each passage by its signed displacement and its clock. Reversing a path illustrates
why the clock belongs in the observation. The path spends the same time near each point while its current changes sign. The
experiment can follow successive tokens under fixed weights, one token through successive blocks, or fixed probes across training
checkpoints. Each choice defines what a displacement means. The measurements in this paper also differ in what they take as
input, and a table of measurement sites separates them before any result is quoted tbl. 41. Its rows after the anchor density
correspond, in order, to the frozen lens eq. 14, the additive residual eq. 13, the propagated donor effects eqns. 39, 23 and the
mixed difference eq. 34.
Definition 1 (Observation identity). An observation specifies the model and weights, input prefix, positional index, layer,
and readout. An experimental comparison also specifies which of these stayed fixed and which changed.
Proposition 1 (Orientation and occupation). Reversing a finite path while reversing its segment durations preserves every
smoothed occupation value and negates every smoothed current vector. Adding a curve in the kernel of a linear chart preserves
both displayed fields.
Even a fully directed path can have several lifts to hidden space Proposition 1 fig. 1. For an orthogonal chart, the fiber over one
location is the set of all hidden states with those displayed coordinates. If the readout is aﬀine in the measured state, its weight
in the perpendicular directions determines exactly how much the omitted component changes an answer. Its signed contribution
is observable in the opening example eqns. 4, 13. A geometric direction acquires a causal interpretation only under assumptions
about the representation and the intervention [Park et al., 2024]. A test at an intermediate layer holds the displayed coordinates
fixed and replaces the perpendicular component with one drawn from a matched donor Definition 8. The remaining blocks then
run, and both final token logits are measured. Equalizing the two edit lengths isolates sensitivity to their directions at that dose.
Makelov and colleagues showed that a subspace patch can activate a pathway that ordinarily has little influence. The resulting
contrast therefore measures the model’s response to this specified edit and donor population [Geiger et al., 2021, Makelov et al.,
2024, Zhang and Nanda, 2024]. Distributed alignment search learns a subspace by optimizing an interchange objective [Geiger
et al., 2024]. Our chart is chosen before the intervention from calibration geometry, so its downstream consequences can be
tested separately from how it was fitted.
The same distinction applies to interventions. Restoring the donor’s chart coordinates alone, its perpendicular residual alone,
and both together measures whether the contributions add on the output scale. Averaging the marginal contributions over the
possible orders gives an allocation with an explicit interaction term [Shapley, 1953, Sundararajan et al., 2020]. At the terminal
cut we can trace that interaction through the actual normalization and vocabulary head Proposition 14. At earlier cuts the
remaining blocks participate in the response. Recording both token logits preserves that difference in interpretation.
2.3
What the experiments can test
For a lexical audit, we fit each chart on calibration contexts and follow the same word through the model’s native layers. Clues
and presentation formats vary independently. Holding out both tests whether the observed separation transfers when the wording
and the form of the question both change. We then remove an entire held-out format together with an entire held-out clue and
repeat the peak measurement on the remaining contexts. This asks whether the observed shape depends on their joint coverage
sec. 8.9. Reversing the offered answers measures the stability of the decoder’s choice within each context. A fresh pair of words
tests transfer to different continuation tokens. The per-word comparison places the anchor peaks, paired order outcomes and
terminal donor effects side by side figs. 12, 13. Revisiting seal and bat with new contexts and new continuation tokens tests
whether their earlier peak patterns recur, then locates the decoder cuts at which a matched change to the fiber shifts the final
token margin sec. 9.1.
An answer token introduces a second measurement choice. Holtzman and colleagues showed how multiple acceptable expressions
can divide the probability assigned to a concept. Zhao and colleagues estimated answer preferences on content-free inputs and
used that estimate to recalibrate few-shot predictions [Holtzman et al., 2021, Zhao et al., 2021]. We retain the ordinary decoder
8

## Page 9

logits so a change of wording remains visible. Sclar and colleagues varied meaning-preserving prompt formats and found that
their rankings transferred weakly between models [Sclar et al., 2024]. In the larger lexical study, each anchor prefix leads to
several displays of candidate words. At every resulting cue we score all registered candidate pairs, including those absent from
the display. This separates a response to text the model read from a response to which vocabulary entries the analyst chose to
compare Definition 3.
For a training experiment, the field becomes an objective.
Small decoders start from paired initial weights, see the same
minibatches and receive ordinary, field-aligned, classifier or shuffled-target supervision. Differences on held-out prompts can
then be compared across seeds on the common corpus tbl. 18. For a historical trajectory, ordered revisions provide a clock,
while a prospective file-edit experiment supplies alternative future inputs that can actually be replayed. In each application the
investigator can name the unit being varied, the geometry held fixed and the observation that would contradict an interpretation
of the map eqns. 1, 3, tbl. 1.
An endpoint edit leaves a further question. Does a smaller step in the same direction produce the corresponding fraction of the
change in log odds? We test that question on new prompts by varying edit length within each matched recipient and comparing
its measured response with the straight line between its own endpoints eq. 27, fig. 16. A separate prospective cohort asks when
fitting a target field and improving continuation accuracy occur in the same training seed tbl. 22. The decoder edit changes an
inference-time state. The training comparison changes the objective used to learn the weights.
A discrepancy across prompt batteries raises a sharper experimental question.
Holding the chart fixed, can the same clues
produce different geometry when placed in another set of frames? We address it by crossing the source of each component and
retaining the prompt, paired responses and deletion outcomes for each cell sec. 9.5. A separate analysis recovers the entire
interval on which two matched terminal edits choose different words sec. 9.7. The training study uses the optimizer clock to ask
when a gain appears during learning sec. 10.11.
A missing peak has several possible explanations with different experimental consequences. A second viewing direction may
uncover separation hidden by the original projection; replacing the contexts may restore a peak across the original direction; and
neither observation establishes what a downstream token margin will do. We test these explanations by rotating a held lexical
cloud in a calibration-fitted plane, independently regenerating the prompt materials, and editing matched cue states before
replaying the remaining decoder blocks. The training experiment asks a related question at the level of the evaluation corpus:
does the advantage of a field objective transfer to newly authored grammar families? secs. 9.10, 9.8, tbl. 30
The paper is ordered by what a reader needs first.
The measurement model defines the fields, the chart and its fiber, the
units of replication and what a chart retains about a named decision sec. 3.3. The largest frozen-decoder experiment follows,
then the smaller studies that developed its instruments, then the studies of the focal anchors on new materials secs. 4, 9. The
focal-anchor chapter ends with comparisons of base releases against their post-trained successors in two model families, checks
that need raw states, and a test of whether the state at the ambiguous word reaches the answer secs. 9.18, 9.20, 9.21. The
training experiments form a single chapter across their cohorts and end with matched control objectives and a loss weight fixed
in advance on a validation grammar secs. 10, 10.16, 10.17. A discussion and a statement of scope close the main text secs. 11, 12.
A mathematical appendix holds the population example and the frame constructions, and a second appendix holds the code-edit
and repository-history applications secs. 13, 14.
9

## Page 10

2.4
Reading a trajectory in both directions
Figure 1: A and B follow the same 360 segments of a synthetic path in opposite orders. Color gives time spent per unit chart
area. White arrows show local signed current on the same scale. In C the traces read the first coordinate in forward and reverse
time. In D two distinct hidden paths share a projected footprint, traced by the dotted line.
3
From an ordered process to a semantic field
3.1
What carries the intensity?
Let ℎ𝑖∈ℝ𝑁denote a hidden state extracted at a specified token position, layer, and training checkpoint. Fix a chart 𝜋∶ℝ𝑁→
𝐵⊆ℝ𝑑, with 𝑑∈{1, 2}. The units of the color bar follow from the observation. Counting visits yields mass per unit chart
length or area. Averaging a separately defined score over visits yields units of that score. In a region with sparse visits the
second quantity can have large sampling uncertainty even when the plotted colors appear smooth. We label the two quantities
occupation density and semantic intensity throughout the figures.
For an interpolated hidden path ℎ∶[0, 𝑇] →ℝ𝑁, write 𝑏(𝑡) = 𝜋(ℎ(𝑡)). The probability of occupying a measurable region Ω and
the corresponding smoothed density are
𝜇𝑏(Ω) = 1
𝑇∫
𝑇
0
1Ω(𝑏(𝑡)) 𝑑𝑡,
𝜌ℓ(𝑢) = 1
𝑇∫
𝑇
0
𝐾ℓ(𝑢−𝑏(𝑡)) 𝑑𝑡.
(1)
Here 𝐾ℓis a normalized isotropic Gaussian of standard deviation ℓin chart units. Repeated visits and slow passages add dwell
mass in eq. 1. A corpus of unrelated prompts defines an empirical distribution over prompts; assigning a temporal order to those
prompts requires an additional sampling model. Token position, layer depth and optimizer step are three distinct orderings. A
fixed layer observed at successive prefixes supplies a token trajectory. Repeated checkpoints evaluated on the same probes supply
a learning trajectory.
The semantic intensity is a regression on the chart. For observations with chart locations 𝑏𝑖, scores 𝑠𝑖and nonnegative clock or
sampling weights 𝑎𝑖that sum to unity,
10

## Page 11

𝜌ℓ(𝑢) = ∑
𝑖
𝑎𝑖𝐾ℓ(𝑢−𝑏𝑖),̄
𝑠ℓ(𝑢) = ∑𝑖𝑎𝑖𝐾ℓ(𝑢−𝑏𝑖) 𝑠𝑖
𝜌ℓ(𝑢)
.
(2)
The second expression in eq. 2 is the Nadaraya–Watson local-constant estimator of the score given the chart location, with the
observation clock supplying the weights [Nadaraya, 1964, Watson, 1964]. The continuous-time version replaces the sums by
time integrals. With segment midpoints, each segment carries the mean of its endpoint scores. The denominator is the local
occupation weight and determines where an estimate has support. A Gaussian kernel is positive everywhere, so a masked cell
reports insuﬀicient support or numerical underflow. When the score is a log-odds,̄ 𝑠ℓis a local mean of pairwise log-odds. A mean
of log ratios generally differs from the log ratio of mean token probabilities. Uniform weight per prefix gives a longer passage
more influence. The passage-balanced alternative gives every passage the same total weight, divided equally among its prefixes.
A family-balanced weighting is the appropriate choice when the inferential target is a new family. Visit counts, within-passage
transitions and time-weighted midpoints are different discrete supports, and each displayed surface names its own. With per-axis
bandwidths the kernel is a product of Gaussians with a diagonal bandwidth matrix. It is isotropic in coordinates divided by
those bandwidths.
A directed companion of the heatmap weights each observation by velocity. For a differentiable path, its smoothed current and
divergence satisfy
𝐽ℓ(𝑢) = 1
𝑇∫
𝑇
0̇
𝑏(𝑡)𝐾ℓ(𝑢−𝑏(𝑡)) 𝑑𝑡,
∇⋅𝐽ℓ(𝑢) = 𝐾ℓ(𝑢−𝑏(0)) −𝐾ℓ(𝑢−𝑏(𝑇))
𝑇
.
(3)
The identity follows by differentiating the kernel along the path. It is a smoothed instance of the weak transport identity for
occupation measures [Lasserre et al., 2008]. Here the clock may index tokens or layers, so the identity describes an ordered path
without positing a physical dynamics for the model. An arrow in a current plot is a signed displacement per unit time per unit
chart volume. A local velocity estimate would be 𝐽ℓ/𝜌ℓunder a support mask and has different units. Neither is a transition
probability. For observations (𝑡𝑖, 𝑏𝑖) we evaluate the kernel at each segment midpoint. The masses for 𝜌ℓare Δ𝑡𝑖/𝑇and the
vector weights for 𝐽ℓare Δ𝑏𝑖/𝑇. The endpoint formula holds for the continuous definition; midpoint quadrature approximates
its divergence. Under 𝑏rev(𝑡) = 𝑏(𝑇−𝑡) the occupation is identical and the current changes sign. These identities also hold for
the sampled rule when the reversed path inherits the reversed segment durations. For a closed path, the endpoint terms cancel;
circulation can still be nonzero. If the path retraces itself with the same dwell measure, opposite currents can cancel as well. A
measured current therefore constrains direction while allowing multiple ordered histories.
3.2
A chart and its fiber
Take a linear chart with orthonormal columns 𝑉∈ℝ𝑁×𝑑and an orthonormal complement 𝑄. Its ambient projector is 𝑃= 𝑉𝑉⊤;
where several charts appear, a subscript on 𝑃names the rank, the cut or the fixed frame of its chart. Centering at the training
mean̄ ℎgives
𝑏= 𝑉⊤(ℎ−̄ ℎ),
𝑧= 𝑄⊤(ℎ−̄ ℎ),
ℎ=̄ ℎ+ 𝑉𝑏+ 𝑄𝑧.
(4)
All lifts of one point 𝑏lie on the aﬀine fiber̄ ℎ+𝑉𝑏+ker 𝑉⊤. Adding any curve 𝑄𝜂(𝑡) changes the hidden process while preserving
𝑏(𝑡) and every base-space quantity in eq. 1 and eq. 3. This is a constructive non-identifiability result. For principal component
analysis (PCA), large explained variance quantifies preserved second moment; its ordering contains no label-recovery objective.
Our 4-coordinate control puts label dependence into a low-variance axis, fits the chart on training observations, and evaluates
recognition on new draws.
3.3
How many observations support a comparison?
The examples in this section come from the single-token study, the training experiment and the edit fixtures, which are reported
in their own chapters secs. 5, 10, 14. The semantic map of the single-token study records 428 held-out prefixes. They belong to
16 passages in 4 authored families. Adjacent prefixes share most of their input, and two passages built from one template share
its syntax. Counting prefixes measures occupation with each observed visit weighted equally. Generalizing to a new template
requires replication across templates.
The unit changes again for the training intervention, where every checkpoint along a
seed’s trajectory inherits its initialization and training data. This distinction between observations and experimental replication
also arises in the design of field experiments [Hurlbert, 1984]. We retain each family, seed and edit fixture as a block in the
comparisons below.
For the bank probe, the counts of correct anchor probes, correct terminal decisions and held-out passages are reported here in
that order for each family (python comment 4/2/4, python doc 4/2/4, repair 4/3/4, request 4/2/4). The mean within-family
gap between anchor-probe accuracy and terminal-decision accuracy was 43.75 percentage points. Dropping one entire family
gives gaps from 41.67 to 50.00 points. These values compare two readouts at their specified token positions on the authored task.
For the python_doc family, the mean absolute hidden contribution to the cue log-odds was 1.048 nats on the leading axis and
1.462 nats on the plane. The finance-minus-geography readout has signed contributions, so loss of cancellation can increase an
individual residual.
11

## Page 12

3.3.1
Matched training runs and deterministic edit fixtures
For each comparison let 𝑑𝑔denote the candidate outcome minus the reference outcome on block 𝑔of the block set 𝐺. The
two-sided sign reference counts every assignment of signs to the observed magnitudes, including ties at the observed statistic,
𝑝± = 2−|𝐺| ∑
𝐺′⊆𝐺
1{∣∑
𝑔∈𝐺∖𝐺′
𝑑𝑔−∑
𝑔∈𝐺′
𝑑𝑔∣≥∣∑
𝑔∈𝐺
𝑑𝑔∣} .
(5)
The fraction in eq. 5 gives a null probability when the paired differences have a joint null distribution invariant to independent
sign changes, as under independent, symmetric, zero-centered differences [Winkler et al., 2014]. The experiments used fixed
arm definitions and evaluated both arms within each block. We report this fraction as a sensitivity reference conditional on the
observed magnitudes. A deletion range answers a separate question by recomputing the arithmetic mean after dropping each
block in turn. It measures dependence on the included blocks and has no nominal confidence level.
At step 1,024, the field-minus-ordinary difference in mean held-out continuation accuracy was 16.25 percentage points. Leaving
out each seed gave a range of 13.67 to 22.27 points. 4 of the 32 possible sign assignments gave an absolute contrast at least as
large. Against shuffled training, the mean difference was 2.50 points, with a deletion range of -0.78 to 9.38 and a sign reference
of 24/32. For the same field-minus-shuffled comparison, the difference was -0.316 in the field discrepancy eq. 37 and 0.073 nats in
all-token negative log likelihood. Directional agreement between target geometry, continuation accuracy and overall predictive
loss therefore depends on the endpoint. With 5 seeds, the two-sided reference has a minimum attainable fraction of 2/32 in the
absence of ties. The 12 recorded comparisons share runs and endpoints. We report all of them descriptively, with no multiplicity-
adjusted discovery claim. The source records’ seed-bootstrap intervals resample the same 5 whole pairs and also condition on
this corpus.
For the 12 edit fixtures, the apply-minus-suppress contrast used the same correct and foil letter within each pair. Its mean was
+0.0442 nats, with 1,282/4,096 sign assignments at least as extreme and a leave-one-fixture-out range of +0.0165 to +0.0585 nats.
Applying the first edit changed final contract failure to success in 2 fixtures and success to failure in 3. The paired difference in
success was thus −1/12. The finite fixture effects can be observed directly because both counterfactual files were evaluated. A
population statement about new repositories would need a sampling design covering those repositories.
3.3.2
One interval for each seed-level contrast
A percentile bootstrap of the |𝐺| paired differences resamples whole blocks with replacement and takes quantiles of the resampled
mean. Its target is a finite distribution over the |𝐺||𝐺| equally likely ordered resamples. Simulations with different random streams
print different endpoints for an identical contrast. We compute the distribution itself. For count differences on a common test
set the resampled sum lies on an integer lattice. Convolving the empirical distribution with itself |𝐺| times gives every attainable
mean an exact integer weight. For real-valued differences from at most 12 blocks we enumerate each multiplicity vector with its
multinomial weight. A cohort of seven seeds has 1,716 such vectors and a cohort of eight has 6,435.
Definition 2 (Exact percentile interval). Let Φ be the cumulative distribution of the resampled mean over all ordered
resamples of whole blocks. The interval at level 1 −𝛼has endpoints min{𝑥∶Φ(𝑥) ≥𝛼/2} and min{𝑥∶Φ(𝑥) ≥1 −𝛼/2}.
Every endpoint accuracy contrast between matched training arms uses Definition 2 at level 1 −𝛼= 0.95. Each is computed
from the paired correct-answer counts of its cohort and reused wherever that cohort appears tbls. 15, 18, 22. The seed-level
interchange effects in nats use the same definition tbl. 17. Removing simulation error leaves a larger approximation in place.
With few seeds the empirical distribution is a coarse substitute for the distribution of seeds, and percentile endpoints tend to
be too narrow [Hesterberg, 2015]. We show the individual seed differences beside each interval fig. 28. The update-integrated,
grammar-transfer and field-weight contrasts keep the seeded Monte Carlo percentile intervals of their registered analyses. Each
of those is printed from a single record.
Each uncertainty display has its own target. A seed contrast on a fixed corpus describes variation over initialization and minibatch
order under the specified training procedure. A crossed format-by-clue bootstrap reweights the observed formats and clue pairs
in a fixed coordinate frame. A deletion range has no nominal coverage. The sign reference is conditional on sign symmetry. The
seed lists and authored fixtures were fixed in advance and were never randomized. A percentile interval can exclude zero while a
Holm-adjusted sign reference stays large, because the interval and the reference use different distributions and only the reference
is adjusted for its family of tests tbl. 30.
3.3.3
Which portion of a heatmap has support from multiple families?
At location 𝑢normalize each held-out prefix’s Gaussian weight to 𝑤𝑖(𝑢). A family with many visits near 𝑢can contribute most
of the local mass. Summing weights within families gives a second, coarser concentration measure,
𝑤𝑔(𝑢) = ∑
𝑖∈𝑔
𝑤𝑖(𝑢),
𝑛eff,P(𝑢) =
1
∑𝑖𝑤𝑖(𝑢)2 ,
𝑛eff,F(𝑢) =
1
∑𝑔𝑤𝑔(𝑢)2 .
(6)
12

## Page 13

With equally weighted families, 𝑛eff,F equals their count. It approaches one when one family dominates. The effective counts in
eq. 6 describe the composition of kernel weights. Serial dependence remains within each prefix path. We retain cells with at least
5 effective prefixes, 2 effective families and at least 2% of the peak grid density. We used bandwidth multipliers of 0.14, 0.28,
0.56 relative to the training-prefix standard deviation on each retained axis. All widths share the same training-derived domain,
padded by 0.28 standard deviations at each end. All 2 grid resolutions use cell centers on that domain. We average squared
changes in local intensity over 4 whole-family deletions and over the originally supported cells, weighting cells by original density,
then take the square root. This reports instability in nats on the part of the map being interpreted.
At 81 cells per axis, bandwidth 0.28 supported 67.9% of the one-dimensional interval and 98.9% of its in-domain mass. On the
planar chart it supported 13.0% of the area and 89.5% of the mass. Corresponding family-deletion root-mean-square (RMS)
changes were 0.291 and 0.401 nats. Refining the grid from 41 to 81 cells per axis changed the reference planar area fraction by
0.27 percentage points.
Smoothing extends the influence of observed visits across more of the domain. A smooth color can coexist with little evidence
for extrapolation. The full bandwidth sweep gives both the supported area and its share of in-domain mass tbl. 3. The contrasts
and coverage measures appear together in fig. 2.
3.4
Sampling units and field sensitivity
Figure 2: Each panel uses its own replication unit. A joins pair-choice accuracy (circles) and centroid-probe accuracy (diamonds)
within each held-out family. B shows one endpoint accuracy difference per paired seed (5 per comparator), with a diamond at
the mean. C ranks the change in target log-odds after the first edit on 12 paired fixtures. D compares the fraction of supported
grid cells with the fraction of occupation mass they contain at 3 bandwidths on a 81-node-per-axis grid.
3.5
A chart for one named decision
Jolliffe gave regression examples in which a component with a small eigenvalue carries substantial predictive information [Jolliffe,
1982]. A decoder with known output weights lets us examine this distinction directly. The measurements here use the terminal
cue states of the single-token study sec. 5. The leading 2 principal components of the terminal cue retain 34.79% of training
variance. Whether they preserve the decoder’s distinction between finance and geography depends on where the contrast vector
points. We measured three quantities for each identifiable training-PCA cut. Let 𝑋hold the training states centered on their
13

## Page 14

training mean, 𝑃𝑑be the rank-𝑑orthogonal projector, and 𝑤be the difference of the two output-weight vectors. The first fraction
measures variation among states. The second measures the orientation of this particular readout. The third measures prediction
error relative to variation among the held-out logits.
𝜈𝑋
𝑑= ‖𝑋𝑃𝑑‖2
𝐹
‖𝑋‖2
𝐹
,
𝜈𝑤
𝑑= ‖𝑃𝑑𝑤‖2
‖𝑤‖2 ,
𝑅2
𝑑= 1 −
∑𝑖∈𝐻(𝑠𝑖−̂ 𝑠𝑖,𝑑)2
∑𝑖∈𝐻(𝑠𝑖−̄ 𝑠𝐻)2 .
(7)
Here 𝐻indexes the held-out cue states and 𝑠𝑖is the measured token logit difference. For prediction,̂ 𝑠𝑖,𝑑uses the training
intercept from the frozen head and the chart term from Proposition 6. The slope and intercept stay fixed throughout the sweep
in fig. 3. The first two fractions in eq. 7 are nondecreasing across nested PCA subspaces. Signed readout errors can cancel across
discarded coordinates, so the same monotonicity does not follow for the held-out coeﬀicient.
Proposition 2 (A suﬀicient axis for an aﬀine contrast). For a nonzero readout vector 𝑤, the coordinate along 𝑤/‖𝑤‖ and
the training intercept determine the entire aﬀine contrast of any final-normalized state.
Indeed, projecting a centered state onto that line preserves its inner product with 𝑤. This provides a positive control for the
algebra of Proposition 6. Its axis is chosen with the output weights in hand. It measures how economically this one decision can
be displayed.
Proposition 3 (Readout error at a fixed chart resolution).
For a square-integrable token contrast 𝑠and displayed
coordinate 𝑏, writē 𝑠(𝑏) = 𝔼[𝑠∣𝑏]. For every square-integrable chart reader 𝑔, expected squared error splits into conditional
variance and squared deviation from the conditional mean as in eq. 8.
𝔼[(𝑠−𝑔(𝑏))2] = 𝔼[Var(𝑠∣𝑏)] + 𝔼[(̄𝑠(𝑏) −𝑔(𝑏))2].
(8)
Expand the square after adding and subtractinḡ 𝑠(𝑏). Its cross term vanishes because 𝑠−̄ 𝑠(𝑏) has conditional mean zero given 𝑏.
The first term in eq. 8 measures variation among states sharing a displayed coordinate under the specified sampling distribution.
The second measures the cost of the chosen reader. Our fixed head restricted to PCA gives one such reader. Its empirical
error can include both terms, so that error alone cannot identify the best prediction attainable from the displayed coordinates
Proposition 3.
On the frozen Qwen3-0.6B capture, the first principal component explains 20.19% of training-state variance, contains 2.29%
of the squared readout norm and reaches held-out 𝑅2 = 0.821. The displayed plane’s score is 0.773. All 15 nonzero training
components together account for 4.38% of the squared readout norm and reach 0.750 on held-out families. The decoder-aligned
line carries 0.60% of training-state variance yet reproduces the measured held-out contrast with a root mean square error of
0.00000064 nats. The closure check uses finite-precision states and scores. These are descriptive results for 16 training and 16
held-out cues with a fixed vocabulary pair. They offer no basis for picking the best dimension on future prompts.
The reusable trajectory analysis also admits a different observation unit.
We passed all 831 captured prefix states through
its example profile, fitted the chart to 403 training prefixes, and evaluated 428 held-out prefixes across 16 separate paths. Its
planar prediction of the prefix contrast had held-out 𝑅2 = −0.039, where zero denotes prediction by the held-out mean in eq. 7.
Restoring the signed fiber gave a maximum absolute discrepancy of 0.000023 nats from the stored prefix readouts. The terminal-
cue result and this prefix result use different training observations and evaluation positions. They quantify the consequence of
declaring what a point on the heatmap represents.
The distinction has a precedent in representation comparison. Kornblith and colleagues show how a similarity measure’s invari-
ances constrain what can be learned from wide activations and few examples [Kornblith et al., 2019]. A single high-variance chart
can conflate the overall organization of a representation with an individual output function. Hewitt and Liang’s control tasks
test how much a trained probe can memorize [Hewitt and Liang, 2019]. Ravichander and colleagues exhibit features that probes
can extract even when a task does not require them [Ravichander et al., 2021]. Here the centroid probe reads the anchored word,
while the fixed vocabulary head acts later at the cue. The aligned line answers a question about that head. A causal claim
about the coordinates driving sense resolution earlier in the network would require interventions at those earlier positions and
measurements of their downstream consequences.
14

## Page 15

3.6
Which variance preserves the decoder?
Figure 3: A and B measure how much training-state variance and squared readout weight the leading principal axes capture. C
and D evaluate reconstruction on 16 held-out cues, using explained variance and root-mean-square logit error. Diamonds use a
single axis aligned to the known token contrast. The dashed baseline predicts the training mean on every cue. The readout axis
accounts for 0.60% of training variance and achieves a held-out error of 6.43e-07 nats.
4
The crossed answer-vocabulary battery
This frozen-decoder experiment places a geometric result, a displayed choice and an intervention on common material. It relies
on instruments that later chapters define in full. The peak rule asks whether the pooled density of held anchor states along a
calibration-fitted coordinate has a qualifying maximum for each sense, and whether that outcome survives the removal of prompt
blocks eq. 17, sec. 8.9. The option-order test reverses the offered answers within a fixed context eq. 22. The matched donor edit
replaces the off-chart component of a cue state with that of another prompt and runs the remaining decoder Definition 8.
4.1
Separating the displayed answers from the scored answers
Suppose a decoder favors the intended token in the pair flight and equipment after reading a context for bat. Replacing the
alternatives changes two things. The model reads different tokens after bat, and the evaluator compares different rows of its
vocabulary head. The replication of the focal anchors on new materials changed both at once sec. 9.1. The crossed study can
separate them by reading several token pairs at each answer cue. An alternative that was never offered still has a well-defined
next-token logit. Its score measures the decoder on that input, without presuming that it followed the instruction to choose a
listed answer.
Definition 3 (Displayed and scored token pairs). Fix the checkpoint, lexical prefix, intended sense and order of the two
senses. Let 𝐷𝑎𝑏be the final logit of the intended token minus that of the alternative from pair 𝑏when the prompt displays pair
𝑎. The diagonal measures performance on the offered answers. Moving along a row holds the full prompt fixed. Moving along a
column holds the scored vocabulary entries fixed.
For two registered pairs 𝑖and 𝑗, changing the display first passes through 𝐷𝑗𝑖, while changing the scoring rule first passes through
𝐷𝑖𝑗. Average the two paths. Write 𝑆𝑖𝑗for the contribution from changing the displayed text and 𝑊𝑖𝑗for the contribution from
changing the vocabulary contrast,
15

## Page 16

𝑆𝑖𝑗= 1
2[(𝐷𝑗𝑖−𝐷𝑖𝑖) + (𝐷𝑗𝑗−𝐷𝑖𝑗)],
𝑊𝑖𝑗= 1
2[(𝐷𝑖𝑗−𝐷𝑖𝑖) + (𝐷𝑗𝑗−𝐷𝑗𝑖)].
(9)
Proposition 4 (The interaction is a state and readout inner product). The two contributions sum to the observed
diagonal change. The difference between the two display effects equals the difference between the two readout effects. For an
aﬀine head this interaction is the inner product of the change in final normalized cue state and the change in signed readout
vector.
Let 𝑥𝑎be the final normalized cue state when pair 𝑎is displayed, and let 𝑤𝑏and 𝛽𝑏be the intended-minus-alternative head
vector and bias. Substituting 𝐷𝑎𝑏= 𝑤⊤
𝑏𝑥𝑎+ 𝛽𝑏into eq. 9 gives
𝐷𝑗𝑗−𝐷𝑖𝑖= 𝑆𝑖𝑗+ 𝑊𝑖𝑗,
𝜁𝑖𝑗= (𝐷𝑗𝑗−𝐷𝑖𝑗) −(𝐷𝑗𝑖−𝐷𝑖𝑖) = (𝑤𝑗−𝑤𝑖)⊤(𝑥𝑗−𝑥𝑖).
(10)
The mixed difference in eq. 10 measures how the choice of scored words changes the effect of editing the prompt. Equal diagonal
scores can hide a positive display contribution canceled by a negative readout contribution. Large individual contributions can
also cancel across contexts, which motivates reporting the mean absolute paired contributions alongside their signed means.
Writing Δ𝑥= 𝑥𝑗−𝑥𝑖, Δ𝑤= 𝑤𝑗−𝑤𝑖and Δ𝛽= 𝛽𝑗−𝛽𝑖, the allocations have the closed forms 𝑆𝑖𝑗=
1
2(𝑤𝑖+ 𝑤𝑗)⊤Δ𝑥and
𝑊𝑖𝑗= Δ𝑤⊤1
2(𝑥𝑖+ 𝑥𝑗) + Δ𝛽. Averaging the substitution orders holds the mean head vector fixed for the display term and the
mean state fixed for the readout term. This display and readout allocation differs from the exact chart and fiber decomposition
of one state in Proposition 6, which averages no substitution orders, and from the order-averaged chart and fiber allocation of
a donor edit in sec. 9.12. The algebra in Proposition 4 uses only four observed margins. It makes no assumption about how
the transformer computed its change in state. The terms have units of nats and can be compared across words in those units
even when their vocabulary vectors differ. Changing the scored pair is an analyst’s change to the measurement. Changing the
displayed pair is an intervention on the model’s text input [Holtzman et al., 2021, Sclar et al., 2024].
4.1.1
How many coordinates suﬀice for all the verbalizers?
Proposition 5 (Minimum dimension for simultaneous aﬀine readouts).
Let 𝑈have the signed vocabulary-weight
differences for a word as its columns, with one fixed bias per contrast. A linear chart 𝑉⊤𝑥determines every margin at every
head input 𝑥∈ℝ𝑁exactly if and only if the column space of 𝑈is contained in that of 𝑉. The smallest such chart has dimension
equal to the rank of 𝑈.
Two states have identical chart coordinates precisely when their difference lies in ker 𝑉⊤. Their margins agree on the entire fiber
precisely when this difference is also in ker 𝑈⊤. Taking orthogonal complements gives Proposition 5. An orthonormal basis of
the column space of 𝑈attains the bound. This extends the single-contrast construction in Proposition 2. For a nonzero 𝑈with
singular values in decreasing order, the smallest fraction of squared readout norm missed by any rank-two orthogonal projector
𝑃is
𝜂2 = min
𝑃
‖(𝐼𝑁−𝑃)𝑈‖2
𝐹
‖𝑈‖2
𝐹
=
∑𝑗>2 𝜎𝑗(𝑈)2
∑𝑗≥1 𝜎𝑗(𝑈)2 .
(11)
The minimizing plane spans the two leading left singular vectors [Eckart and Young, 1936]. In an exploratory weight-only audit
we read the registered token rows from each frozen vocabulary head, converted their stored binary values to exact rationals,
and formed the Gram matrix of the 4 differences for each word. The observed rank across 16 word–checkpoint combinations
was 4. Even the optimal plane in eq. 11 omitted 34.8% to 43.7% of the squared readout norm across panels. This constrains
the simultaneous reproduction of numerical margins for unrestricted head inputs. A lower-dimensional chart can still reproduce
choices, or approximate all margins closely on a restricted set of states. The reported fraction weights directions in feature space
equally and uses no prompt activations or corpus frequencies. It is the omitted weight energy of the best plane under a Euclidean
feature metric. It is neither the fraction of observed margin lost nor a lower bound on empirical error. A full rank is also the
expected outcome for generic contrasts, so the informative quantity is the magnitude of the residual spectrum.
The companion quantity uses the activations. For a fixed orthogonal projector 𝑃, a head input 𝑥centered at the calibration
center, and its second moment Σ about that center, the mean sum of squared errors of the frozen projected head is
𝔼‖𝑈⊤(𝐼𝑁−𝑃)𝑥‖2 = tr{𝑈⊤(𝐼𝑁−𝑃) Σ (𝐼𝑁−𝑃)𝑈} .
(12)
Using the calibration center keeps any shift of the evaluation mean inside Σ. The analysis package computes eq. 12 with per-
contrast error and sign agreement. The compact records hold chart coordinates and logits. Applying it needs head inputs,
which a later replay retained for the component battery sec. 9.20. Reduced-rank regression would give a fitted multivariate
comparator whose held-out loss complements the weight-only bound [Izenman, 1975]. On a finite roster a generic projection
distinguishes distinct states, and an unrestricted lookup decoder could then recover every margin. Predictive claims therefore
16

## Page 17

need a restricted reader and held-out evaluation. The rank here characterizes head-row differences for chosen verbalizers of a
single binary distinction. Multiway concept geometry requires a model of the relationships among categories [Park et al., 2025].
4.2
Ambiguous words under crossed displays and readouts
How often does a pair of word senses separate in a chart while the choice of answer words changes the model’s prediction? Each
frozen decoder read 8,192 distinct prompts for seal, bat, bank, crane, mouse, spring, trunk, club. For every sense-specific clue
in every format, the same prefix led to 4 pairs of answer tokens in both orders. The ambiguous noun preceded the options.
Tokenizer checks verified that every answer was one vocabulary token after every ending and that the tokens up through the
noun were identical across those endings. Tokenization at the answer boundary can change multiple-choice scores, which is why
the check covers the exact prefix extension of each offered continuation in each tokenizer [Sanz-Guerrero et al., 2025]. One prefix
therefore supplies one observation for the density analysis. Each of its endings supplies a separate question for the readout
analysis.
We fitted a separate chart per word, checkpoint and cut using calibration clues and formats. Their doubly held-out counterparts
supplied 32 anchor states per word. We applied the registered peak rule at every native layer eq. 17. After dropping one format,
one paired clue, or both, we refit the held density and recomputed the sense medians in the fixed calibration chart. At a terminal
bandwidth of 0.35 calibration standard deviations, 7 of 8 words met the rule in both checkpoints on the full sample. The rule
requires exactly two qualifying maxima of the pooled marginal density, matched to the two held sense medians. Requiring every
omission to retain that match left 5 words (seal, bat, bank, crane, spring). The layer profiles show where the full-sample and
deletion results diverge fig. 4, tbl. 19.
At each final answer cue we measured every registered vocabulary contrast, including pairs absent from the displayed choices.
Across 2,048 held-out questions per checkpoint, the intended displayed answer won 76.9% of the time in Qwen and 65.0% in
SmolLM2. These are 1,574 and 1,331 of 2,048 questions, a difference of 243 answers on identical questions. No margin was exactly
tied. Both checkpoints chose the intended token on 1,197 questions, Qwen alone on 377, SmolLM2 alone on 134 and neither on
340. Several endings share a prefix and several scored pairs share an ending, so these questions are repeated measurements of a
smaller set of model states. Changing the displayed and scored pair together reversed the winning sense in 864 of 3,072 matched
substitutions in Qwen and 921 of 3,072 in SmolLM2. Reversing only the order of the same two displayed words reversed the
winning sense in 21.1% and 33.5% of comparisons. Each count reuses clues and formats. It describes this finite panel.
Keeping marine/legal fixed across studies makes the transfer question more precise for seal. Qwen’s intended-answer count moved
from 60/64 to 42/64, and SmolLM2’s from 42/64 to 37/64. Of 4 study–checkpoint panels, 4 passed the terminal full and all
joint omission tests at the reference bandwidth. The two sets of counts compare different clues and formats at the same answer
vocabulary. Within the new roster, 511 of 2,048 identical questions produced opposite strict winners across checkpoints.
The off-diagonal logits locate the source of a changed margin eq. 9. Across all 6 substitutions per matched context and order,
changing the displayed words contributed a mean absolute 0.981 nats in Qwen and 1.216 in SmolLM2. Changing the scored
words contributed 2.353 and 1.926 nats, respectively. Absolute values are taken within each comparison before averaging. The
signed components add for each case.
Their mean magnitudes can exceed the magnitude of the resulting change when the
components pull in opposite directions.
We separately tested the hidden-state residual perpendicular to a fitted cue chart. This substudy crossed 2 held-out formats, 2
held-out clue pairs, 2 answer pairs, both senses and both orders. An unused held-out clue supplied matched same- and opposite-
sense donors Definition 8. The edits were designed to have equal length and preserve the chart coordinates. Across captures
the maximum relative length discrepancy was 9.1e-08 and the maximum scaled displacement along the chart axes was 1.4e-07.
We propagated each edit through the decoder and compared the intended margin for the offered answers. Across 256 matched
recipients per checkpoint, the mean opposite-minus-same margin was -0.391 nats at Qwen cut 21 and -0.406 at SmolLM2 cut 23.
At the terminal cut the means were -0.471 and -0.070. For bat, the late effects were -0.613 and -0.509 nats, compared with -0.536
and -0.423 in the replication on new materials sec. 9.1. For seal, the late means were +0.185 and -0.293 nats, compared with
-1.359 and +0.183 in the same replication. These transfers used new recipients, new donors and 2 displayed pairs. The omission
ranges describe the dependence on these sampled contexts fig. 4.
The answer pairs use related words with different frequencies, connotations and specificity. Their contrasts operationalize the
two intended senses in different ways. Within a displayed prompt the off-diagonal comparison isolates the analyst’s choice of
vocabulary rows. Swapping the displayed pair changes the model’s entire ensuing computation. A fiber intervention tests a
different question about the recorded answer-cue state. The experiment samples 2 fixed pretrained checkpoints, and repeated
local execution checks numerical reproducibility at those weights.
17

## Page 18

4.3
Word geometry, answer tokens and fiber interventions
Figure 4: A and D track the registered peak rule from the embedding to the last residual cut.
Each row is one word.
A
full-sample match can fail after a format or clue deletion. B and E compare the mean absolute contributions of the displayed
alternatives and the scored vocabulary to matched changes in the final margin. C and F show the signed opposite-sense minus
same-sense equal-length fiber effect in nats. Points mark full recipient means and lines span means after jointly omitting one
recipient format and one clue pair.
5
A single token across semantic neighborhoods
A tokenizer assigns the integer 6073 to the captured token for bank, which spans 5 characters in each passage. At the anchor,
a causal transformer has already read the preceding context. Its state can therefore depend on which sense a passage assigns
to the word. Studies of contextual representations have measured this dependence across layers and models [Ethayarajh, 2019].
Can a 2-coordinate chart recover that assigned sense? How much of a named prediction survives the projection?
5.1
Measuring the anchor and decision cue
We ran the Qwen/Qwen3-0.6B causal language model locally, with its tokenizer and weights fixed to revision c1899de [Qwen Team,
2025a]. Training and sampling were disabled. For each passage the recorded tokenizer options were chat templating disabled
and special-token insertion disabled. A causal forward pass supplied the post-normalization hidden vector at every prefix, with
1,024 coordinates after the model’s 28 transformer blocks. We recorded input token IDs and character spans, then verified that
the anchored occurrence corresponded to its declared single token. The input embedding row of token 6073 is constant across
passages. The recorded hidden states change through attention to preceding positions.
The corpus contains 32 authored contexts grouped into 8 families. Each family supplies 2 examples of each sense. The 4 training
families supplied 16 prose passages. The 16 held-out passages comprise 8 examples from 2 further prose families and 8 from
2 Python families. The Python pairs use the same function or comment structure with different domain terms. Whole-family
holdout limits the reuse of a frame with a different noun. The controlled pairing also narrows the scope of any generalization to
these deliberately separable senses.
Each passage ends in the same decision cue asking for the topic. We specified the alternative single-token continuations finance
and geography, before measuring the output. For each actual prompt, appending either string had to extend the prefix by exactly
its declared token ID. The probe of a sense uses the state at bank. The next-token decision uses the state at the end of the
appended cue, where the model has had access to the complete passage. We fit one PCA basis to training bank states and a
18

## Page 19

second to training cue states. Each basis serves its own measurement position. The prefix landscape uses the fixed bank chart
for every prefix, including held-out prefixes away from the word of interest.
5.2
What the discarded coordinates contribute
Let 𝑤be the difference between the two unembedding rows, 𝛽their bias difference, 𝑚the training-cue mean and 𝑃𝑑the orthogonal
projector onto the first 𝑑training-cue principal components. Write 𝑥for the cue state after the model’s final normalization, the
input of the vocabulary head; ℎis reserved for raw residuals. Because the vocabulary normalizer cancels in a probability ratio,
the conditional comparison can be decomposed exactly.
Proposition 6 (Signed decoder contribution of a fiber). For a linear vocabulary head, the log-odds of the two fixed tokens
split into an intercept, a chart contribution, and a signed residual.
𝐿(𝑥) = log
𝑝(finance ∣𝑥)
𝑝(geography ∣𝑥) = 𝛽+ 𝑤⊤̄𝑥+ 𝑤⊤𝑃𝑑(𝑥−̄ 𝑥) + 𝑤⊤(𝐼𝑁−𝑃𝑑)(𝑥−̄ 𝑥).
(13)
To obtain eq. 13, subtract the two logits and insert 𝑃𝑑+ (𝐼𝑁−𝑃𝑑) = 𝐼𝑁, the identity on ℝ𝑁. Becausē 𝑥is the training mean, the
fiber term is the deviation of 𝑤⊤(𝐼𝑁−𝑃𝑑)𝑥from its training mean, whose value the intercept carries. The final term is the part
of this particular decision that distinguishing states within the fiber can recover. Its sign can oppose the chart term. A large
residual norm alone says little about a decision if 𝑤is nearly orthogonal to that residual. Conversely, replacing 𝑤with another
token pair changes the measured intensity even with identical hidden states and chart coordinates. Relating a linear direction
to a causal intervention on a concept requires additional assumptions [Park et al., 2024].
The 2-coordinate nearest-training-centroid rule identified the annotated sense in 16 of 16 held-out bank occurrences. The model
preferred the designated topic token on 9 of 16 held-out terminal cues, including 5 of 8 prose and 4 of 8 code cases. The 2
candidates together received a mean of 0.0010 of the probability mass over the full vocabulary. Rankings of a first answer token
can disagree with the text an instruction-tuned system goes on to generate [Wang et al., 2024]. Word-sense performance can
also be assessed through definitions, explanations and examples [Meconi et al., 2025]. Our binary event concerns the specified
vocabulary entries on the raw prompt, and the reported gap may depend on that response format. These outcomes answer
different operational questions. The first measures recoverability by a trained chart reader. The second measures a constrained
comparison among candidates that share the full vocabulary with other continuations.
In the selected pair from the python_doc family, the anchor probe recovered 2 of 2 annotated senses. At the terminal cue the
full finance-minus-geography log-odds were +6.62 nats for the first sense and +4.19 for the second. For the latter prompt the
2-coordinate chart contributed −1.57 nats, the residual contributed +2.54, and the training-mean intercept contributed +3.22.
The sign of their sum determines the model’s binary preference.
We predicted full log-odds on held-out cues by retaining only the training intercept and chart contribution.
The held-out
coeﬀicient 1 −SSE/SST, one minus the ratio of the residual to the total sum of squares, was 0.821 on the leading axis and
0.773 on the displayed plane. PCA orders directions by training-state variance. Out-of-sample prediction of a particular readout
can worsen when an additional component changes the displayed contribution. On the displayed plane the absolute residual
contribution averaged 0.837 nats. Adding the signed residual back gave a maximum absolute discrepancy of 0.00000147 nats
from the actual full-vocabulary-head contrast over all 32 passages and the measured projection ranks.
The numerator and
denominator tokens, measurement position, split, and retained dimension are necessary parts of this result.
A distance-ranked check gives the scale of a near-collision. Among the 120 unordered held-out cue pairs, the median displayed
distance was 15.22. The closest pair differed by 0.07 nats in full log-odds. The second-closest pair, python_doc-1-finance and
repair-1-finance, lay 1.97 display units apart but differed by 1.49 nats. The absolute difference between their signed fiber
contributions was 1.69 nats. Proximity can coincide with predictive agreement or obscure a substantial change in the same
named contrast.
Across the 16 held-out passages there were 412 adjacent prefix transitions. At the zero of the first training anchor coordinate,
28 crossed from negative to nonnegative and 34 crossed back. Their net count was -6. Reversing the order within every passage
exchanged those counts. Each passage starts a fresh path, so a boundary between prompts contributes zero transitions. The
arrows in fig. 5 show the corresponding planar kernel current. White space in the conditional intensity map indicates insuﬀicient
support.
19

## Page 20

5.3
Occupation and semantic intensity in real prefixes
Figure 5: A and B locate 428 equally weighted prefixes from 16 held-out Qwen passages in the training bank-token chart. Arrows
summarize 412 within-passage transitions. Smoothing uses 0.28 training-prefix standard deviations per axis. B masks cells below
2% of peak density or 5 effective prefixes. The family-support table applies an additional effective-family criterion and uses a
separate mask.
C marginalizes over the vertical chart coordinate, giving density on the left scale and mean finance-minus-
geography log-odds on the right. In D each stem joins a chart prediction on the diagonal to the measured final cue log-odds. Its
signed height is the fiber contribution in nats.
6
Following a semantic decision through depth
The terminal analysis of bank fixes a layer and asks what a chart preserves. Here we fix a prompt and follow the representation
through the decoder. Each of 16 authored prompt families contains every contrast, both senses and 2 wording variants. The 8
training families determine the display coordinates. The other 8 families supply the evaluation prompts. A family includes all
its paired senses, variants and token contrasts when it is held out or deleted. The observation units in the new experiment are
therefore prompts within matched families, with repeated measurements along depth.
6.1
Observations and common coordinates
Definition 4 (Token-by-depth trajectory). For a fixed input tokenization, a trace assigns a residual state to each pair of
prefix position and completed decoder block. A token path fixes the block and varies the position. A depth path fixes the
position and varies the block.
Write ℎ𝑖𝑡𝑘for the residual state of prompt 𝑖at token 𝑡after 𝑘completed blocks. At 𝑘= 0 it is the embedding. For a token
pair (𝑎, 𝑏), apply the frozen model’s final normalization norm and its original vocabulary weights to each recorded state. The
resulting depth score is
𝑥𝑖𝑡𝑘= norm(ℎ𝑖𝑡𝑘),
𝑠𝑎𝑏
𝑖𝑡𝑘= (𝑤𝑎−𝑤𝑏)⊤𝑥𝑖𝑡𝑘+ 𝛽𝑎−𝛽𝑏.
(14)
At the last block eq. 14 is the deployed logit difference, checked separately against the complete vocabulary head. At earlier
blocks it is a diagnostic readout applied before the network’s remaining computation. Vocabulary-space analyses also follow how
20

## Page 21

feed-forward updates promote candidate predictions [Geva et al., 2022]. Belrose and colleagues showed that a translator fitted for
each layer can improve intermediate predictions [Belrose et al., 2023a]. Our frozen readout asks how the same decision direction
behaves along the path. Patchscopes uses a different operation, transplanting a representation into a new computation to inspect
what it encodes [Ghandeharioun et al., 2024]. Our early-layer scores measure a projection and do not perform a transplant.
We examine the state at the ambiguous anchor word and the state at the terminal decision cue separately. Lens scores always
use the corresponding normalized state. A layer-specific, training-only PCA reveals the local organization of the prompt cloud.
Its axes can rotate from one layer to another. For measuring actual motion we additionally use one terminal training frame 𝑃∗
per anchor or cue and contrast. For a given path the fraction of squared step length visible in that fixed display is
𝑀(𝑃∗) = ∑
𝐾
𝑘=1‖𝑃∗(𝑥𝑖𝑡𝑘−𝑥𝑖𝑡,𝑘−1)‖2
∑
𝐾
𝑘=1‖𝑥𝑖𝑡𝑘−𝑥𝑖𝑡,𝑘−1‖2
.
(15)
In eq. 15, 𝑃∗denotes the orthogonal projector and 𝐾the number of decoder blocks, and paths with zero total displacement
have no defined fraction. Distances between coordinates in successive independently fitted charts would include frame motion
in the numerator. The fixed frame removes that ambiguity. The token and depth views in the atlas implement the two slices in
Definition 4.
6.2
A decision criterion for the fiber
Definition 5 (Chart margin and signed fiber). Let 𝐴denote the training intercept plus the contribution retained by the
chart, and let 𝐹be the signed contribution of the complementary coordinates. The chart margin for the named pair is |𝐴| in
nats.
Proposition 7 (Strict preference reversal). For a pair with nonzero chart and full margins, adding the fiber reverses the
preferred token exactly when the fiber opposes the chart and exceeds its margin in magnitude.
For such a pair, multiplication of the signed scores gives
𝐴(𝐴+ 𝐹) < 0
⟺
sgn(𝐹) = −sgn(𝐴) and |𝐹| > |𝐴|.
(16)
Indeed, divide the left inequality by 𝐴2 to obtain 𝐹/𝐴< −1. This also proves the suﬀicient stability condition |𝐹| < |𝐴|. A large
reinforcing fiber can change the log-odds substantially without changing the preferred token. Exact ties are counted separately.
The implemented binary rule selects the first token for a nonnegative score, matching the ordered menu’s argmax. Exhaustively
summing the corrected and overturned predictions gives a second check on Proposition 7.
Corollary 1 (Accuracy balance). On any fixed labeled roster, and as a consequence of Proposition 7, the change in the
number of correct binary preferences is the number of initially wrong decisions corrected by the fiber minus the number of
initially correct decisions it overturns.
At the deployed endpoint 101/128 chart margins exceeded the absolute measured fiber. There were 0 ties. The count of strict
crossings was 11 under eq. 16. The change in held-out accuracy can be computed from the correction balance in Corollary 1.
This is a diagnostic computed after observing the full state. It does not provide an error certificate for an unobserved fiber.
6.3
Do robust peaks imply a reliable chart decision?
We pair an anchor map with its own terminal-cue readout at the same layer and contrast. The Gaussian density is evaluated
along the first training anchor principal component on 401 nodes within ±5 training standard deviations. We require exactly
two qualifying interior maxima of the pooled marginal density, each with prominence at least 6% of the peak density. The rule
fits no separate density for either sense. The held-out sense medians must be at least 0.50 training standard deviations apart.
Each sorted peak must lie within 0.65 standard deviations of its matched median. Let 𝐼(𝐺) denote this indicator for the full
evaluation roster 𝐺of families. Robust survival requires the original indicator and the indicator from each whole-family deletion,
𝑅𝑘,𝑐(ℓ) = 𝐼(𝐺) ∏
𝑔∈𝐺
𝐼(𝐺∖{𝑔}).
(17)
All deletions reuse the training frame, bandwidth and grid. A constant training chart has no scale for this test and is ineligible.
The matching rule excludes small oscillations unrelated to the sense medians. Chaudhuri and Marron studied the significance
of derivative signs over location and smoothing scale [Chaudhuri and Marron, 1999]. Genovese and colleagues separate mode
discovery from inference on Hessian eigenvalues by splitting the data [Genovese et al., 2016]. A population-level claim for our
crossed design would additionally need independent material blocks or a model for their sampling. Here prominence and whole-
family deletion measure descriptive stability, without simultaneous confidence bands for the modes. A surviving pair of modes
describes the density at the anchor. The decision criterion in eq. 16 measures the cue on the same prompts. The two criteria
need not coincide.
21

## Page 22

At the prespecified bandwidth of 0.35 training standard deviations, 104 eligible contrast-by-depth cells passed every deletion in
eq. 17. Within these cells, 363 of 3328 cue measurements changed preference after the signed fiber was restored. In the remaining
8 cells the corresponding count was 3 of 256. The observed block span for cells that failed the reference stability criterion was
1–3. The raw group comparison does not adjust for the distribution of depths. The same held-out prompt contributes at several
depths. These counts describe observed coexistence across the roster. The family-paired endpoint comparison below supplies
the sampling-unit sensitivity analysis. A density plot alone provides neither the output direction nor the sign of the residual
required to predict a reversal.
6.4
Following a preference through the decoder
Figure 6: A and B follow each named pair through 29 Qwen cuts on held-out families. The normalized vocabulary lens gives
intended-minus-foil margins in nats. Panel B reports the root-mean-square error of the training-fitted cue-plane chart. C follows
the mean cue state for each bank sense in a single final-layer frame. Dots are spaced 4 cuts apart. Circles mark the embedding
and diamonds mark the terminal mean. Faint points are individual terminal cue states. D counts disagreements per 32 prompts
under terminal charts of ranks 1 and 2. A leftward mark favors the chart and a rightward mark favors the full decoder on the
intended-token choice.
6.5
Peak survival across blocks and scales
At the reference bandwidth of 0.35 training standard deviations, 4 of 4 contrasts met the sense-associated peak criterion in
the held-out anchor projection after block 28. The peaks survived 32 of 32 single-family deletions across those contrasts. At
bandwidth 0.70, bank passed the peak association rule on the complete roster. It passed on 5 of 8 family deletions. At bandwidth
1.10, 4 endpoint profiles had a single detected maximum. The underlying activations, sensing position and held-out passages
are identical across these comparisons. At the input embedding, each matched anchor token has one fixed vector, so its within-
contrast training variance is zero and a bandwidth measured in its standard deviations is undefined. fig. 7 follows the emergence
and loss of the peak criterion through the observed depths.
The anchor-specific frame and the terminal-cue frame also read different parts of the process. Although the anchor can exhibit
separate sense-associated modes, early cue states can still assign the higher logit to the other continuation. At blocks 14, 21
and 28, the endpoint head agreed with the intended sense on 46.1%, 65.6% and 93.0% of held-out prompts, respectively. These
intermediate values describe the fixed early-exit diagnostic. Only the last score uses the completed forward pass.
22

## Page 23

For an entire cue trajectory, we also measured how much movement the endpoint chart can show. We projected every normalized
cue state into the same final-block training frame, summed squared Euclidean step lengths along each prompt’s depth path, and
divided by the corresponding sum in the full state space. The mean fraction across held-out cues ranged from 0.38% to 1.35%
across contrasts. This fixed-frame measurement describes motion across blocks. A chart fitted separately at every block answers
a different question about the distribution of prompts within that block.
6.6
When the hidden fiber changes a decision
Across 128 held-out cues, the full decoder favored the intended continuation 119 times and the projected head favored it 122
times. The fiber changed 11 signs, correcting 4 chart decisions and reversing 7 correct ones. The mean paired accuracy change
was -2.34 percentage points. Omitting one entire family moved the estimate from -3.57 to -1.79 points. Under independent
family sign reversals, 116 of 256 assignments were at least as extreme in absolute value (sign reference 0.453). These controlled
frames give limited evidence about a population-wide accuracy advantage. Together the candidates received a mean 5.08% of
vocabulary probability. The task measures preference within this named pair.
The cue following “the slugger prepared for a home run” gives a chart score of +0.21 nats for animal relative to sport. Its
fiber contributes -2.57 nats, giving full log-odds of -2.36. For crane in the context “a cable lifted a shipping container”, the
signed bird-minus-machine margin is -0.31 nats on the chart. The fiber adds +2.12 nats, giving +1.81 nats in the full state.
The held-out contrast summaries in tbl. 5 put these illustrations in the context of the complete panel. The final lens differed
from the independently evaluated full vocabulary head by at most 0.00000307 nats across all prompts. fig. 6 traces the relative
contributions through depth.
6.7
Which semantic peaks survive a family deletion?
Figure 7: Each cell combines a completed Qwen block and a smoothing width in training-anchor standard deviations. Color is
the fraction of 8 leave-one-family-out samples retaining exactly two prominent, sense-associated maxima. A ring marks a pass on
the full held-out set. Gray marks a cut with an unresolved training axis. Read horizontally to follow depth at fixed smoothing.
23

## Page 24

7
Do semantic peaks transfer between decoders?
We returned to the 4 original ambiguous words with a new set of contexts, then added bass (fish or music) and mouse (animal or
computer). For the same lexical anchor, contexts that favor different senses can yield separate modes in one decoder’s projection.
The replication question is whether another trained decoder separates the same senses when both encounter new ways of
presenting the evidence. We used the Qwen checkpoint from sec. 6 alongside the independently pretrained SmolLM2-135M base
model [Ben Allal et al., 2025]. The checkpoints differ in training stage as well as architecture. The card for Qwen/Qwen3-0.6B
lists pretraining and post-training, and its publisher separately releases Qwen/Qwen3-0.6B-Base [Qwen Team, 2025b]. HuggingF
aceTB/SmolLM2-135M is a base checkpoint with pretraining only [HuggingFaceTB, 2024]. Both received raw completion prompts
with the chat template disabled. Disabling the template changes the input serialization. The post-trained weights still enter
every forward pass. The pinned revisions are c1899de289a04d12100db370d81485cdf75e47ca and 93efa2f097d58c2a74874c7e
644dbc9b0cee75a2, each covering weights and tokenizer. A layer-wise study of English and Chinese homonyms across several
model families found no universally best depth for separating them [Ma et al., 2025]. Our cross-model criterion asks whether
sense-associated peaks recur under independently calibrated projections. The comparison holds the text, advertised choices and
family assignments fixed. Each tokenizer supplies its own token IDs, and each model supplies its own frame.
Definition 6 (Matched peak replication). A contrast replicates at a specified bandwidth and residual cut if both models
have exactly two suﬀiciently prominent maxima close to their respective held-out sense medians, and both retain a matched pair
after removal of every one of the same evaluation families. A third prominent maximum fails the criterion.
For each family 𝑔in the evaluation roster 𝐺, let 𝐼𝑚𝑐(𝐺′, ℓ) indicate that the registered peak-and-median rule succeeds in model
𝑚for contrast 𝑐, bandwidth ℓand family collection 𝐺′ ⊆𝐺. The paired criterion in Definition 6 is
𝑅𝑐(ℓ) = ∏
𝑚
[𝐼𝑚𝑐(𝐺, ℓ) ∏
𝑔∈𝐺
𝐼𝑚𝑐(𝐺∖{𝑔}, ℓ)] .
(18)
The anchor is the word in its disambiguating context, before the sentence listing the possible answers. At each cut we apply the
model’s final normalization to the raw anchor residual and fit its first principal component using only the training families for
that contrast. Bandwidth is expressed in training standard deviations along that axis. The detector evaluates 401 grid points
and requires prominence of 6% of peak density. Median matching allows 0.65 training standard deviations (SD) of location error
and requires 0.5 SD separation between the two medians. Orientation and dimensional scale may differ across models. Because
sense matching uses peak locations relative to the model’s own medians, a sign flip of the PCA axis leaves eq. 18 invariant. A
training axis with zero resolved variance has no test at that cut.
The protocol froze 12 families, 6 contrasts, both senses and 2 wording variants before capture. Both tokenizers accepted the
target continuations as single tokens for all 288 texts. Matched families enter the stability analysis as blocks. We enumerate
46,656 ordered family bootstrap samples at the primary bandwidth, allowing a family to appear more than once and using the
same draw for both models. A second control keeps every coordinate fixed and swaps the two sense labels together within any
subset of evaluation families (64 assignments). The first calculation measures sensitivity to the observed family mixture. The
second measures how often fixed modes could still be matched after the labels are changed. Neither distribution resamples
models or refits a training frame.
24

## Page 25

7.1
Matched terminal anchor densities
Figure 8: Each panel overlays terminal anchor densities for one word (24 held-out prompts per word and model). Within a word
and decoder, the axis is divided by its training standard deviation and oriented so the held-out median of the second registered
sense lies to the right.
This orientation is visual.
The signed gaps of the later lexical study use an orientation learned on
calibration prompts. Smoothing uses 0.35 training standard deviations. Open circles identify Qwen maxima and open diamonds
SmolLM2 maxima. All panels share the density scale. Horizontal positions refer to independently fitted model axes.
7.2
Intervening on a residual and reading the final logits
At the final cue position, the residual stream contains a contribution inside a fitted chart and a complementary vector.
A
diagnostic lens reads the current state with a fixed vocabulary head. An intervention asks a different experimental question.
How does the deployed decoder respond when a component is replaced here and every remaining block gets to process the change?
The choice of site, perturbation and output metric defines the experiment [Zhang and Nanda, 2024, Ghandeharioun et al., 2024].
Definition 7 (Propagated fiber effect). Fix a prompt, a residual cut, an edited position and a token pair. The propagated
effect is the change in the pair’s final logit difference when the rest of the decoder runs from the edited state. All earlier positions
at the cut retain their recorded values.
Let 𝐻𝑘be the whole sequence at cut 𝑘, ℎits cue row,̄ ℎ𝑘the training mean and 𝑃𝑘the orthogonal chart projector fitted in raw
cue-residual space. Write ℎ∥= 𝑃𝑘(ℎ−̄ ℎ𝑘) and ℎ⟂= (𝐼𝑁−𝑃𝑘)(ℎ−̄ ℎ𝑘). The mean-fiber clamp replaces ℎwith̄ ℎ𝑘+ ℎ∥. If 𝐿𝑚,𝑘
maps the sequence at that cut to the final pairwise logit difference including final normalization, the measured effect is
𝛿𝐹
𝑖𝑚𝑘= 𝐿𝑚,𝑘(𝐻𝑘[ℎ←̄ ℎ𝑘+ ℎ∥]) −𝐿𝑚,𝑘(𝐻𝑘).
(19)
The chart clamp retains ℎ⟂and removes ℎ∥. The sham leaves the residual unchanged. A seeded perturbation in the comple-
mentary subspace controls for edit magnitude. These arms resolve different questions. Chart and fiber have different ranks, the
norm control measures sensitivity to a chosen direction, and the sham measures numerical replay error. The normalization used
to draw anchor densities and the raw cue coordinates used for eq. 19 have separate training fits. Pair logit differences have a
common unit, the nat. An effect on this named pair need not change the highest logit across the vocabulary.
Proposition 8 (A suﬀicient margin for decision stability). Let 𝐷be the baseline signed final pair margin. Suppose the
downstream pair score, as a function of the edited row, has Lipschitz constant Λ on the segment connecting that row to its
replacement. The preferred member of the pair is preserved whenever |𝐷| > Λ‖Δℎ‖2.
25

## Page 26

The endpoint bound gives |𝛿| ≤Λ‖Δℎ‖2. With the strict inequality in Proposition 8, the interval of possible edited scores excludes
zero. A local linear lens could replace Λ with a directional derivative only after controlling the variation of that derivative along
the entire edit. We instead evaluate both endpoint scores directly. Subspace patching can activate ordinarily weak downstream
pathways, so the inference concerns this specific manipulation and these inputs [Makelov et al., 2024].
For a depth profile that does not count adjacent blocks as independent experiments, let 𝑎𝑚𝑔𝑘be the within-family mean absolute
logit shift at cut 𝑘. Over the measured cuts 𝑘0 < ⋯< 𝑘𝑛, with̃ 𝑘𝑗= 𝑘𝑗/𝐾𝑚the fraction of that model’s blocks completed,
integrating the observed polyline gives̄
𝑎𝑚𝑔=
𝑛
∑
𝑗=1
𝑎𝑚𝑔𝑘𝑗+ 𝑎𝑚𝑔𝑘𝑗−1
2
(̃𝑘𝑗−̃ 𝑘𝑗−1).
(20)
The result is measured in nats. We pair arm differences within family before averaging them and report the range after deleting
one family. The normalized axis makes the native depth spans comparable. It supplies no correspondence between learned
directions or individual blocks.
7.3
Propagating a residual edit to the vocabulary head
Figure 9: Each edit replaces a component of the answer cue after the indicated number of blocks. The remaining decoder then
produces the final logits on the same 144 held-out prompts. A and B show the mean absolute change in the two-token margin,
with a pointwise family-bootstrap band for the fiber clamp. C and D show the percentage preferring a different token. Panels
share a vertical scale within each row.
7.4
Which peaks replicated, and which changed a decision?
At the registered width of 0.35 training standard deviations, the terminal maps met Definition 6 on 4 of 4 repeated words and
2 of 2 new words. The matched peaks survived 72 of 72 individual model-by-contrast family deletions. At 1.10 SD, 12 of 12
terminal fields had a single detected maximum. The intermediate width probes dependence on the smoothing scale. tbl. 6 pairs
those geometric results with the effects of removing the raw cue fiber from the same model and contrast. fig. 8 gives the terminal
densities themselves.
Across contrasts, 44 of the 64 whole-family relabelings passed in both models. Sorting the two medians discards sense order, and
a family majority can preserve both medians. An exploratory signed check oriented the chart by the training sense difference
26

## Page 27

and compared opposite senses at matched evaluation wordings. The order agreed for 144 of 144 model–prompt pairs. When
evaluated one wording variant at a time the original density criterion survived all family deletions in 22 of 24 model–word–variant
cells. The families share a small repertoire of held-out clue clauses. These tests establish reproducibility for this balanced design.
They do not estimate the prevalence of these senses in ordinary text.
For the prospective perturbation, each of 34,560 edits produced actual final token logits. Complete-sequence hooks independently
checked 288 selected logits. The identity sham reversed 0 pair decisions. The common embedding cue gives a numerical replay
check. The largest checkpoint mean absolute final-margin change under the embedding fiber clamp was 0.000012 nats. Halfway
through Qwen (block 14) the mean absolute final-logit shift from fiber removal was 0.442 nats. At its terminal cut the shift was
1.158 nats and reversed 23 of 144 preferences. The corresponding SmolLM2 means were 0.184 at block 15 and 0.796 nats at
block 30, with 24 terminal reversals. Across cuts, the largest number of SmolLM2 reversals was 28, at cut 25. Ranking cuts by
binary reversals and by average displacement can therefore give different answers fig. 9.
For SmolLM2 at cut 25, the bat prompt in the bulletin format used the clue “a fielder caught the ball after the swing”. Its animal-
minus-sport margin changed from -0.381 to +0.370 nats, favoring animal. For Qwen at cut 14, the crane prompt in the translation
format used the clue “the rigger signaled the lift operator”. Its bird-minus-machine margin changed from +0.102 to -0.525 nats,
favoring machine. We take the first strict reversal in registered roster order at each selected cut. The individual-prompt atlas
exposes the intact and edited logits for every evaluation case.
For 2 of 2 checkpoints the fiber integral exceeded the norm control under every single-family deletion tbl. 7. Token preferences can
move in either direction. At the terminal cut the intact and fiber-clamped Qwen models respectively preferred the designated
answer in 138 and 127 cases.
For SmolLM2 the corresponding counts were 103 and 99 out of the same 144.
The systems
differ in width, tokenizer, depth, training data and training stage. Only Qwen was post-trained, and it was read without its
documented chat format. A later comparison with its base release and with the chat format addresses both points on a separate
battery sec. 9.18. These paired observations support a difference between the measured checkpoints under this edit. Isolating
an architectural cause would require independently controlled model training.
8
Generalization across clue vocabularies and presentation families
The matched-decoder study reused a small set of disambiguating clauses across presentation families sec. 7. A successful family
deletion could therefore leave the same lexical evidence in almost every remaining observation. In this experiment, 8 authored
formats crossed 96 distinct English clauses for 6 anchor words. Each word had 4 fitting clue pairs and 4 held-out clue pairs. A
clue pair consists of one concrete situation for each sense, for example, “a widow cashed her pension cheque” and “a kayaker
moored beside the estuary”. After removing the registered function words, the maximum number of shared lowercased word
types between fitting and held-out clauses for any anchor was 0. Inflectional relatives, shared meanings and overlapping subword
tokens remain possible. Both models saw the identical 1,536 input strings, including both permutations of the answer list.
Only the intersection of fitting formats and fitting clue pairs determined the chart.
We fitted the first principal direction
separately for each model, word and cut, after applying the model’s final normalization to the lexical-anchor state. Each lexical
context entered this fit once. The training sense means oriented the axis and the training coordinate standard deviation set its
units. Let 𝑏𝑓𝑐0 and 𝑏𝑓𝑐1 be the resulting anchor coordinates of the two senses at format 𝑓and clue pair 𝑐. The paired gap and
its mean over a set of formats ℱand clue pairs 𝒞are
𝑔𝑓𝑐= 𝑏𝑓𝑐1 −𝑏𝑓𝑐0,̄
𝑔=
1
|ℱ| |𝒞| ∑
𝑓∈ℱ
∑
𝑐∈𝒞
𝑔𝑓𝑐.
(21)
For each of the 4 format–clue conditions, we evaluated eq. 21 along with matched-pair concordance and the original peak criterion
at a bandwidth of 0.35 training SD. A robust match required exactly two sense-associated prominent maxima in the complete cell
and after removal of each single format and each single clue pair. Uncertainty in the terminal mean gap uses a crossed bootstrap
that resamples formats and clue pairs independently and retains every selected intersection [Owen, 2007]. The reported percentile
interval enumerates all 65,536 ordered draws from these observed levels with the chart fixed. We also flipped signs synchronously
over each format or, separately, over each clue pair. The two conditional references use different exchangeability assumptions.
Each has only 16 assignments, which limits its resolution.
Across the doubly held-out texts, 5 of the 6 words retained robust peaks in both models tbl. 8. Qwen’s bat coordinate had a
prominent-mode count of 1 at the registered scale. Its 16/16 matched sense gaps still agreed with the training direction, and the
mean gap was 1.36 SD (crossed bootstrap interval 1.00 to 1.78 SD). The SmolLM2 bat panel had 2 prominent modes and passed
the deletion criterion. Across all doubly held-out words, the oriented comparisons agreed with training in 96/96 Qwen pairs and
96/96 SmolLM2 pairs. Across terminal word-level gaps and checkpoints, the two-sided format and clue sign references were all
equal to 0.125. Within-context sense separation can therefore persist when smoothing yields a single maximum in the estimated
density. This statement concerns the finite, balanced set of English scenarios and presentation formats in the experiment fig. 10.
8.1
Moving the answer options after the anchor
Each lexical context was measured under both answer orders. This counterfactual targets an established sensitivity of multiple-
choice evaluations [Pezeshkpour and Hruschka, 2024]. At each decision cue we read the actual logits of the two token alternatives
27

## Page 28

in a fixed semantic order. Write 𝐷0 for the first-minus-second token logit difference when the first token is offered first, and 𝐷1
for the same difference with the options reversed. The order-averaged margin 𝐷+ and signed order displacement 𝐷−obey
𝐷+ = (𝐷0 + 𝐷1)/2,
𝐷−= (𝐷0 −𝐷1)/2,
𝐷0𝐷1 = 𝐷2
+ −𝐷2
−.
(22)
Proposition 9 (Strict option-order reversal). With nonzero margins in both option orders, the preferred semantic token
changes exactly when |𝐷−| > |𝐷+|. Equality puts at least one variant on a decision tie.
The identity in eq. 22 follows by multiplying 𝐷+ + 𝐷−and 𝐷+ −𝐷−. Qwen’s mean absolute first-to-second order shift on the
doubly held-out texts was 0.949 nats and its mean absolute order-averaged margin was 2.629 nats. The corresponding SmolLM2
values were 1.265 and 1.240 nats. Qwen favored the designated token on 348/384 inputs, and SmolLM2 on 290/384. Swapping
the list reversed 8/192 and 62/192 paired decisions, respectively. The maximum absolute difference between pre-list anchor
residuals under the two orders was 0.0 across the measured cuts. The ordering manipulation changes only text downstream of
the lexical anchor.
8.2
Generalization across formats and lexical clues
Figure 10: A and B give mean paired terminal sense gaps in training standard deviations. Fit uses calibration formats and clues.
Format, Clue and Both hold out the named factors. An outlined asterisk marks a failed peak or deletion check at width 0.35. C
follows the median gap across identifiable words, with the full word range shaded. In D the bar height is the percent reversing
when option order changes. The printed count is out of 192 matched prompts per cell.
8.3
Does a pretrained model respond to donor sense?
A fiber clamp moves the cue to its training-plane estimate. A matched donor experiment instead leaves the receiver’s chart
coordinates in place and substitutes a fiber observed in a different prompt. We used all 384 doubly held-out recipients from
the crossed lexical design. The chart for each model, anchor word and residual cut was fitted on the joint training families and
training clues. The receiver and both donors share the same family, anchor word and option order. For each receiver we visited
all 3 other held-out clue indices. Within each of those indices one donor preserves the receiver sense and one reverses it. This
gave 1,152 matched donor comparisons per model and cut. The design uses interchange interventions [Geiger et al., 2021] and
reports each manipulation at its own site, direction and measurement scale [Zhang and Nanda, 2024].
28

## Page 29

Definition 8 (Matched donor specificity). For a recipient, compare the final intended-token logit margin under two transfers
of the same component from the same alternative clue index. The two donors differ in sense. Negative specificity means the
opposite-sense transfer lowered the intended margin relative to the same-sense transfer.
Let 𝑃project onto the raw cue chart at the chosen cut and let 𝐵be 𝑃, 𝐼𝑁−𝑃or the identity 𝐼𝑁. For receiver cue 𝑟, donor cue
𝑑, and recipient-specific downstream score 𝐿𝑖, the paired final-logit effect for opposite and same donors 𝑑𝑜, 𝑑𝑠is
𝐷𝑖𝐵= 𝐿𝑖(𝑟+ 𝐵(𝑑𝑜−𝑟)) −𝐿𝑖(𝑟+ 𝐵(𝑑𝑠−𝑟)) .
(23)
Here 𝐿𝑖includes all later decoder blocks, the model’s terminal normalization and the original vocabulary head, with each prompt’s
earlier positions intact. We measured eq. 23 at 5 registered cuts including the embedding and the final raw cue. Identical cue
tokens at the embedding imply zero state displacement for these edits.
The primary test was the terminal natural fiber contrast. A secondary protocol fixed an equal-length comparison after a primary-
only computation had begun and before any outcome inspection. The 4 accepted augmented runs began after that protocol was
recorded. The earlier computation was excluded. For each donor let 𝑣𝑗= (𝐼𝑁−𝑃)(𝑑𝑗−𝑟), and set 𝑞= min(‖𝑣𝑜‖2, ‖𝑣𝑠‖2). Each
patch adds 𝑞𝑣𝑗/‖𝑣𝑗‖2 to the recipient, with zero displacement when 𝑞= 0. The recorded maximum relative discrepancy between
the realized pair of stored displacement lengths was 0.00000031 under the registered relative-error diagnostic. This control keeps
both edit directions and caps their magnitudes at the shorter observed displacement. Downstream sensitivities may vary with
direction and position [Makelov et al., 2024].
The pooled terminal equal-length fiber contrast was negative in 2 of 2 checkpoints. Word-level means were negative for 6 of 6
Qwen words and 2 of 6 SmolLM2 words. Deleting each family in turn gave ranges of -1.173 to -0.923 and -0.156 to +0.056 nats,
respectively; the SmolLM2 range includes zero. An exploratory joint deletion removed one family and one clue block together,
including every donor use. The equal-length effect was negative in 16 of 16 such deletions for Qwen and 12 for SmolLM2. In 2
of 2 checkpoints the terminal chart contrast was below the natural fiber contrast.
The smallest observed mean for the natural fiber contrast occurred at Qwen block 28 (-1.227 nats) and SmolLM2 block 23
(-0.170 nats) among the sampled cuts fig. 11. Terminal opposite-fiber transfers changed 20.1% of the 1,152 receiver–donor pair
preferences in Qwen and 12.2% in SmolLM2, each against its intact receiver. Same-sense transfers already changed 8.0% and
6.9%. A flip rate measures sensitivity to receiving another cue. The paired margin in tbl. 9 measures the additional specificity
to donor sense. Both measures depend on how the chart and the donor roster were chosen.
The word-level comparison in fig. 12 connects the lexical anchor to the later decision cue. For bat, SmolLM2 had 2 prominent
terminal modes and passed the deletion criterion. Swapping answer order changed 18 of 32 strict preferences. Its natural and
equal-length fiber specificities were +0.012 and +0.030 nats. For Qwen, the mode count was 1, the order-reversal count was 4 of
32, and the corresponding specificities were -0.673 and -0.616 nats. Each measurement uses the same held-out materials.
The archived counterfactuals contain 192,000 final token logits. Separate runs reproduced the output arrays and ordinary full-
sequence hooks independently checked 3,000 of the logits, with maximum discrepancy 0.000032. Terminal whole-state swaps
were also compared with every donor’s original unmodified head.
Proposition 10 (Sensitivity along a chart-preserving edit). For two equal-length fiber edits of size 𝑞> 0, the difference in
downstream margin is an integral of the downstream directional derivative along a segment entirely contained in one aﬀine fiber.
A rotation of the orthonormal basis spanning the same chart leaves both endpoints and the measured difference unchanged.
Writê 𝑣𝑜,̂ 𝑣𝑠for unit directions of the opposite- and same-sense edits at the recipient cue 𝑟. The segment joining their endpoints
is 𝑟(𝜉) = 𝑟+ 𝑞[̂𝑣𝑠+ 𝜉(̂𝑣𝑜−̂ 𝑣𝑠)]. Both directions lie in the kernel of the chart, so the chart is constant along the segment. With the
recipient’s other rows fixed and the downstream score continuously differentiable along the segment, the fundamental theorem
of calculus gives
𝐿𝑖(𝑟(1)) −𝐿𝑖(𝑟(0)) = 𝑞∫
1
0
∇𝐿𝑖(𝑟(𝜉))⊤(̂𝑣𝑜−̂ 𝑣𝑠) 𝑑𝜉.
(24)
For 𝑞= 0 the measured difference is zero. In eq. 24 only the gradient component perpendicular to the chart contributes. Rotating
the chart basis leaves its projector and the perpendicular displacements intact, proving the invariance in Proposition 10. Selecting
a different subspace can change each endpoint. An equal dose controls the length of the two edits while permitting the directions
to differ. The directional sensitivity can vary along the segment, particularly when normalizing a raw residual before readout.
The path identity is related to the completeness property of integrated gradients [Sundararajan et al., 2017]. Here the reported
measurement uses the two actual endpoint logits. Computing gradients or establishing that an edited state occurs under ordinary
prompting would require separate observations.
29

## Page 30

8.4
Specificity of a matched donor interchange
Figure 11: A and B give the mean final intended-minus-foil margin under opposite-sense minus same-sense natural fiber transfers,
by word and recipient cut. C and D pool 384 held-out recipients per model over 1,152 matched donor pairs per cut. Negative
values mean the opposite-sense donor suppresses the intended margin more. Shading spans single-format deletions of the natural
fiber estimate and dotted bounds span single-clue deletions. Both lower panels use the same vertical logit scale in nats.
8.5
When a pair separates inside a single peak
For each anchor the same held-out family and clue identify a matched pair of sense contexts. This pairing makes it possible to
ask whether a sense cue consistently moves the coordinate, even when the two sets of coordinates overlap. The distinction has
a simple population example.
Proposition 11 (Perfect paired ordering within a unimodal field). Let̄ 𝑏be Gaussian with variance 𝜎2. Define the
paired coordinates 𝑏−=̄ 𝑏−𝑎and 𝑏+ =̄ 𝑏+ 𝑎, with equal marginal weights. For 0 < 𝑎≤
√
𝜎2 + ℓ2, every paired difference is
positive and the marginal field smoothed with a Gaussian kernel of width ℓhas one mode.
Subtracting the coordinates gives 𝑏+ −𝑏−= 2𝑎for each realization. Marginalizing over the two senses gives the equally weighted
Gaussian mixture in eq. 45, translated by the mean of̄ 𝑏, whose stationary points satisfy eq. 46. Its unique maximum in the
stated range proves Proposition 11. The example explains how these two measurements can coexist. The empirical analysis
estimates its density directly from the observed anchor coordinates.
Qwen’s bat had a mode count of 1 at the reference width. The training-oriented paired gap was 1.36 training standard deviations,
with the expected direction in 16 of 16 pairs. Across words, an equal-length opposite-sense fiber transfer produced a lower terminal
intended-token margin in 6 of 6 Qwen contrasts and 2 of 6 SmolLM2 contrasts tbl. 10. The pooled SmolLM2 estimate ranged
from -0.156 to +0.056 nats after deleting one held-out family. A paired coordinate gap, a peak count and a response to a hidden-
state edit therefore answer empirically distinct questions. The design supports comparisons within each fitted chart, word and
model. It supplies 6 word-level observations for a proposed relation between map shape and donor specificity.
30

## Page 31

8.6
From lexical separation to final choices
Figure 12: Rows align the same words with format and clue held out together. A and D give terminal anchor gaps over 16
format–clue pairs. Whiskers are crossed-bootstrap 95% intervals. Filled dots pass the full and single-deletion peak checks at
0.35 training SD. B and E partition 32 contexts by whether the token choice was correct in both, one or neither option order. C
and F compare natural and equal-length fiber transfers at the terminal cue. Each point averages 192 opposite-minus-same donor
pairs per word. Whiskers span leave-one-format-out means. Negative values favor the intended token more under the same-sense
donor.
8.7
Replication on new anchors and continuation tokens
A separately registered panel extends the crossed design to seal (wildlife / document) and spring (season / hardware). Its 8 new
prompt formats and 32 new situation clauses yield 512 texts per checkpoint, including both option orders. Each continuation
occupies one token when appended to every prompt in both tokenizers.
Calibration examples alone determine each word’s
layer-specific first principal direction, its scale and its orientation. The 2 independent local runs per checkpoint supplied the
residual and final-logit replay checks. The atlas reports all 1,920 combinations of word, checkpoint, format/clue condition, native
cut and bandwidth.
On formats and clues held out together, 2 of 2 new words retained two terminal sense-associated modes in both checkpoints at
bandwidth 0.35, including each individual family and clue deletion. Pooling across words and checkpoints, 64 of 64 matched
clue–format pairs moved in the calibration-defined sense direction. The first cut of continuous two-mode detection is reported
for each anchor and checkpoint fig. 13. The corresponding depth ranges, terminal gaps and decision counts appear in tbl. 11.
Qwen changed its preference in 9 of 64 option-order pairs and SmolLM2 in 16 of 64. SmolLM2 preferred wildlife to document on
64 of 64 held-out seal texts. Across the balanced intended senses it chose the designated token on 32 of 64 texts. These results
extend the geometry and answer-order measurements to 2 additional words. The hidden-state interchange estimates in sec. 8.5
apply to the original donor panel.
31

## Page 32

8.8
Where peaks emerge for new target tokens
Figure 13: Each row holds out both format and clue for one word. The density panels plot the terminal anchor at width 0.35
training standard deviations. Baseline ticks are individual coordinates, offset vertically by sense. The dark sum has dots at its
prominent maxima. Upper-left counts give actual final-head preferences for the named token over its foil, including both option
orders. The right column follows signed gaps at every identifiable cut. Filled points indicate two peaks matched to the two sense
medians.
8.9
Which prompt blocks support a pair of peaks?
A peak can disappear when the smoothing width increases or when particular contexts leave the sample. The mode tree follows
density features over bandwidth, and the mode forest repeats that construction over perturbed samples [Minnotte and Scott,
1993, Minnotte et al., 1998].
Our question concerns named groups of prompts.
Does a word still meet the same two-peak
criterion if one held-out format and one held-out clue pair are both unavailable? We evaluated this sensitivity retrospectively on
the original lexical study and its fresh-word replication, across 1920 word–checkpoint–cut–width combinations. The full-sample
and single-factor results at the primary terminal bandwidth provide earlier checks against which to verify the calculation.
Definition 9 (Peak support under crossed deletions). Fix the model, word, native decoder cut, and bandwidth. Let
𝐼(𝒮) equal one when the anchor coordinates in retained sample 𝒮have exactly two qualifying maxima matched to the two sense
medians, and zero when the rule fails. If the calibration scale vanishes to numerical precision, the indicator is undefined.
The held-out sample 𝒮crosses a set of formats ℱwith paired clues 𝒞.
Each crossing contributes both senses once, before
alternative-order prompts diverge. Write 𝒮−𝑓,−𝑐for all observations whose format differs from 𝑓and whose clue differs from 𝑐.
At an eligible cut the fraction of joint deletions passing the rule is
𝑅ℱ𝒞=
1
|ℱ| |𝒞| ∑
𝑓∈ℱ
∑
𝑐∈𝒞
𝐼(𝒮−𝑓,−𝑐).
(25)
A joint deletion removes the entire row and column of the held-out crossing. From 16 paired observations it leaves 9 pairs, or
18 anchor observations. A format deletion leaves 12 pairs, and a single clue deletion leaves 12 pairs. We recompute the kernel
density, its relative prominence cutoff and both sense medians on each retained sample. The calibration chart, its center and
standard deviation, the evaluation grid, and the bandwidth in training units stay fixed. A word passes the strict criterion in
fig. 14 if the full sample, all 8 single-factor deletions and all 16 joint deletions pass. The sets overlap, so eq. 25 describes the
enumerated design. An uncertainty interval for a population of future formats or clues would require a sampling model for those
factors [Owen, 2007].
32

## Page 33

At the terminal cut and reference width of 0.35 training standard deviations, 7 of the 8 words of the original lexical study and
its fresh-word replication passed every check in both checkpoints; the crossed battery of sec. 4.2 is a separate design. Qwen’s full
bat sample failed the mode criterion, and 8 of its 16 joint deletions produced a two-peak match. Across all cuts and widths, 98
of the 982 combinations that passed the full and single-factor checks lost the match after at least one joint deletion. At width
0.7, the full SmolLM2 seal panel passed. Of 8 single omissions, 8 passed. Of 16 joint omissions, 15 passed. Failed format and
clue combinations were postcard / clue 6. These comparisons locate the contexts on which a geometric reading depends. The
option-order and donor experiments measure what reaches the decoder’s final decision fig. 12.
The precision of an average over this crossing depends on which levels can vary. To see why, consider a hypothetical population
of independently sampled formats and clue pairs for one fixed word. Let 𝑌𝑓𝑐= 𝜇+ 𝜙𝑓+ 𝜓𝑐+ 𝑒𝑓𝑐be a scalar per cell, averaged
over both senses and all registered answer conditions. Take the centered row, column and cell terms to be mutually independent,
with constant variances 𝜎2
𝜙, 𝜎2
𝜓, 𝜎2
𝑒within their respective collections and independence across levels. For 𝑛ℱformats crossed
with 𝑛𝒞clues,
Var(̄𝑌) =
𝜎2
𝜙
𝑛ℱ
+
𝜎2
𝜓
𝑛𝒞
+
𝜎2
𝑒
𝑛ℱ𝑛𝒞
.
(26)
Indeed, the mean contains the average of each distinct format effect once, each distinct clue effect once, and every cell residual
once. Repeating answer orders, scoring other vocabulary entries or replaying a deterministic decoder on the same cells adds no
independent level to either factor. The formula in eq. 26 is an illustration under explicit sampling assumptions. Our authored
materials define a finite population for the reported comparisons. Deletion ranges describe sensitivity to these particular levels.
A crossed bootstrap independently reweights the two sets of levels and retains their intersections, so the target population and
the interpretation of repeated sampling must be specified explicitly [Clark, 1973, Owen, 2007, Owen and Eckles, 2012].
33

## Page 34

8.10
Which detected peaks survive paired block deletion?
Figure 14: A and B give the joint deletions that retain two sense-matched terminal peaks out of 16, with darker cells showing
higher counts. × marks a full sample that fails the peak rule. The horizontal line separates the original and fresh word panels.
C and D count the 8 words at each native cut at width 0.35 training SD. Each full-sample match is classified by the first check
it fails, first the 8 single-factor deletions, then the 16 joint deletions. Hatching marks undefined calibration scale.
9
Focal anchors on new materials
The remaining frozen-decoder studies return to seal and bat with newly written prompts. They ask whether the peak outcomes
recur, how a matched fiber edit scales with its length, which change of material removes a peak, what a second chart coordinate
adds, and how chart and fiber edits combine under the final normalization. Each study has its own prompts and its own donors.
Counts from different batteries are reported side by side and are never pooled.
9.1
Do the focal anchors replicate on new materials?
The earlier terminal peak tests motivate a transfer question. Which peak matches and sensitivities to omission recur with fresh
contexts and answer tokens? We retained the focal words and their intended senses, then changed the contexts, presentation
formats and target continuations. The omitted formats and clues index different material in the two studies.
Each frozen checkpoint read 512 prompts across 8 formats. The target continuations for seal were marine and legal, and those
for bat were flight and equipment. Each continuation was a single vocabulary token in both models. 4 formats and 4 clue pairs
supplied calibration contexts. Their held-out counterparts were crossed with both senses and both orders of the alternatives.
We applied the frozen decoder’s final RMS normalization to each native anchor cut and fitted a word-specific first principal
direction using calibration prefixes. We measured the residual at the ambiguous word before the alternatives appeared and used
one observation per shared prefix. The primary terminal bandwidth was 0.35 calibration standard deviations. We repeated the
previously specified peak and block deletion tests at every native cut Definition 9 tbl. 12.
At the last answer cue, we fitted a separate cue chart on calibration prompts. A recipient kept its prefix, word, format and answer
order. A different held-out clue supplied one donor of each sense. At the same cut we replaced the component perpendicular to
the chart in the two donor directions, shortening both displacements to the smaller length. We ran the remaining blocks and
34

## Page 35

vocabulary head, recorded both final logits, and subtracted the same-sense intended margin from the opposite-sense margin for
the same recipient and donor clue. This pairing holds edit length and recipient context fixed. Final logit differences distinguish
a change in preference strength from a change in which continuation wins sec. 8.3, [Zhang and Nanda, 2024], tbl. 13.
At the registered terminal width, 4 of 4 fresh word–checkpoint combinations passed the full test and every omission. For Qwen’s
bat, the earlier full panel failed with 8 passing joint omissions. The fresh full panel passed with 16 passing joint omissions. At
the wider bandwidth of 0.70 SD, SmolLM2’s fresh seal panel passed. Passing single omissions numbered 4 of 8, and the joint
count changed from 15 to 8 of 16. At the intact answer cue, Qwen preferred the intended seal continuation on 60 of 64 prompts
and SmolLM2 on 42. For bat the corresponding counts were 38 and 36. The intact decision counts measure how often a sense
cue survives the rest of the computation.
At the late intervention cut (Qwen block 21 and SmolLM2 block 23), equal-length fiber transfer for bat changed the mean final
intended margin by -0.536 nats in Qwen and -0.423 in SmolLM2. For seal the corresponding estimates were -1.359 and +0.183.
The full-sample sign survived every joint omission in 4 of 4 word–checkpoint panels at that cut fig. 15. Panels retaining their sign
at the terminal cut: SmolLM2 bat. The SmolLM2 bat estimate was -0.298 nats. Qwen’s terminal bat estimate was -0.089 here
and -0.616 in the earlier panel. SmolLM2’s was +0.030 in that earlier panel. Changing the answer tokens changes the measured
vocabulary contrast, and changing the prompt text changes the sampled states and chart. The design identifies how the whole
result transfers to these materials. It supplies no separate estimate of those two changes.
9.2
Do peaks and fiber effects recur for seal and bat?
Figure 15: A and B count the joint format and clue omissions retaining two sense-matched terminal peaks out of 16. × marks a
full sample that misses the peak rule. C and D show how a fiber exchange at each measured cut changes the final intended-token
margin for fresh prompts. Each point subtracts the same-sense donor result from the opposite-sense result. Shading spans the
equal-length means after dropping one format and one clue pair together. Lines connect measured cuts. Negative values indicate
a smaller intended-token margin.
9.3
Scaling a matched fiber edit
How much of a full-strength edit must a decoder receive before its preferred continuation changes?
A successful endpoint
substitution gives little information about the path to that endpoint. Activation addition varies a residual-stream coeﬀicient to
control generation [Rimsky et al., 2024]. Patching studies show that the measured effect also depends on the intervention and
35

## Page 36

the response variable [Zhang and Nanda, 2024]. Here each recipient keeps its prompt, its cue position and its chart coordinates.
We vary only the length of the displacement toward an individual donor. We measure both final token logits at each sampled
length.
We registered seal and bat with fresh format–clue crossings and the token contrasts seal (creature/emblem, fur/wax) and bat
(cave/swing, night/wood).
Each checkpoint read 576 texts.
The crossing of unseen formats and unseen clues supplied 144
recipients per checkpoint. At the answer cue we fitted each chart exclusively on the calibration crossing. At cuts 14, 21, 28 in
Qwen and 15, 23, 30 in SmolLM2, a recipient received a same-sense or opposite-sense displacement from the same alternative
clue index. We removed its projection onto the cue chart, shortened both vectors to the smaller available length, and scaled both
by the dose. The edits used the registered fractions 0, 0.25, 0.5, 0.75, 1. The later blocks and final normalizer propagated every
edited state to the vocabulary head.
Definition 10 (Paired dose contrast and chord departure).
For recipient 𝑖and alternate clue 𝑗, let 𝑚𝑖𝑗𝑎(𝜉) be the
intended-minus-alternative logit after scaling donor direction 𝑎by dose 𝜉. Let 𝑜and 𝑠denote the opposite- and same-sense
directions. The contrast and its departure from endpoint interpolation are
𝐷𝑖𝑗(𝜉) = 𝑚𝑖𝑗𝑜(𝜉) −𝑚𝑖𝑗𝑠(𝜉),
𝐸𝑖𝑗(𝜉) = 𝐷𝑖𝑗(𝜉) −(1 −𝜉)𝐷𝑖𝑗(0) −𝜉𝐷𝑖𝑗(1).
(27)
At each dose we average 𝐷𝑖𝑗over matched recipient–clue pairs. We report both the mean signed 𝐸𝑖𝑗and the mean of its absolute
value. Opposing bends can cancel in the signed mean. A strict preference reversal requires opposite nonzero intended margins
for the arms at the same dose. A tie stays in the denominator and is recorded separately. Each joint omission removes a held
format and a held clue, including that clue wherever it served as a donor.
Proposition 12 (Curvature required by a chord departure). If a paired contrast 𝐷is twice continuously differentiable
on the closed dose interval, then for every interior dose 𝜉there is a dose 𝜉∗between the endpoints at which eq. 28 holds.
𝐸(𝜉) = −1
2𝜉(1 −𝜉)𝐷″(𝜉∗).
(28)
To see this, subtract the endpoint line from 𝐷(𝜉′), then subtract 𝐸(𝜉)𝜉′(1 −𝜉′)/[𝜉(1 −𝜉)]. The resulting function of 𝜉′ vanishes
at both endpoints and at 𝜉. Applying Rolle’s theorem twice gives the identity. A nonzero departure therefore supplies a lower
bound on the maximum absolute curvature along the contrast path.
A small value at the sampled doses leaves open what
happens between them. Integrated gradients instead decomposes a score change by accumulating derivatives along a specified
path [Sundararajan et al., 2017]. The observations here are finite changes in the output logits themselves.
Even at the last block a straight edit in the raw residual can give a curved logit response. For a terminal state ℎ, a fixed
displacement 𝑣, RMS scale vector 𝑔, head-row difference 𝑤, width 𝑁, stabilizer 𝜖and pair bias 𝛽, RMS normalization gives
𝑚(𝜉) = 𝛽+
(𝑤⊙𝑔)⊤(ℎ+ 𝜉𝑣)
√𝜖+ (‖ℎ‖2 + 2𝜉⟨ℎ, 𝑣⟩+ 𝜉2‖𝑣‖2)/𝑁
.
(29)
The numerator is aﬀine in the dose and its normalizing scale depends on the dose [Zhang and Sennrich, 2019]. Using the actual
head rows and terminal states, eq. 29 reconstructed 11,520 sampled target logits along 1,152 matched arm paths. The maximum
absolute errors were 0.0000276 nats in Qwen and 0.0000204 nats in SmolLM2. The terminal atlas evaluates the same formula
between observed doses. At earlier cuts the remaining attention and feed-forward blocks also act on the displacement. A bend
alone does not locate the operation that produced it.
At the terminal cut, the mean full-dose opposite-minus-same contrast in nats was SmolLM2 (seal +0.572, bat -0.042) and Qwen
(seal +0.184, bat -1.658). The largest sampled mean absolute departure was 0.045 nats (Qwen, seal, cut 14, dose 0.5). The signed
mean departure there was +0.006 nats. The full-dose contrast, omission range, largest sampled mean absolute departure and
arm-reversal count are given for every word and cut in tbl. 20. The atlas retains the sense-ordered logits behind each measured
contrast fig. 16.
With opposite-sense donors, 144 of 1,728 recipient–donor–cut curves reversed the intact winner at a sampled dose and 144 were
reversed at full dose. With same-sense donors, 126 of 1,728 recipient–donor–cut curves reversed the intact winner at a sampled
dose and 125 were reversed at full dose. Among curves returning to the intact winner by full dose, the smallest absolute intact
margin was 0.000068 nats. A strict reversal counts a crossing however close the intact state lies to a tie.
The anchor analysis used a single observation for each distinct pre-option prefix at each native cut. We oriented and scaled each
word’s axis on calibration states and reran the registered mode rule under material deletion. At 0.35 training SD, the full-sample
criterion passed for SmolLM2 bat and Qwen bat. At the same width, the full-sample criterion failed for SmolLM2 seal and Qwen
seal. The terminal full-sample decision matched the earlier measured decision in 2 of 4 checkpoint–word panels. The earlier and
fresh terminal decisions appear side by side in tbl. 21. They concern a lexical anchor measured before the model sees the answer
choices. The dose curves concern the later cue where the model assigns logits to those choices.
36

## Page 37

9.4
How a matched fiber transfer changes with dose
Figure 16: Checkpoint rows show how the final intended-token margin changes across 5 doses at 3 native cuts. In A, B, D and E,
each point is the matched opposite-minus-same donor mean. Shading spans the means after jointly omitting a held format and
a clue from both donor and recipient roles. C and F compare the observed effect with linear interpolation between each pair’s
endpoint effects. Open circles give the largest absolute mean departure over doses. Diamonds give the largest mean absolute
departure over doses. The gap between markers shows the influence of cancellation across pairs.
9.5
Separating the source of the format from the source of the clue
The dose experiment changed the prompt frame and the disambiguating clue together. A lost peak in that comparison could
arise from either change, their interaction, or the choice of calibration axes. To separate these possibilities we crossed formats
drawn from the earlier and later studies with clues drawn from the same sources. We refer to them as the replication and dose
collections, in that order. We kept the original models frozen. Each decoder read 4,608 distinct texts spanning seal and bat.
Every word and native cut used a shared chart fitted only on its calibration prefixes. This design measures the contribution
of the selected materials under that chart. A claim about human judgments of relatedness would require observations such as
graded judgments on controlled word-in-context pairs [Trott and Bergen, 2021].
Definition 11 (Interaction of fixed material origins). Let 𝜇𝑓𝑐be an equally weighted held-cell mean, where 𝑓labels
the format origin and 𝑐labels the clue origin. Subscripts E and L below denote the earlier and later sources. A format effect
conditional on clue origin is Δℱ(𝑐) = 𝜇L𝑐−𝜇E𝑐. The marginal format effect averages these conditional effects, and their difference
is the interaction.
Δℱ= 1
2{Δℱ(E) + Δℱ(L)},
Δℱ×𝒞= Δℱ(L) −Δℱ(E).
(30)
Exchanging the roles of format and clue gives the same interaction. This is a contrast among observed, deliberately selected
materials. Factorial designs can support randomization-based inference when the assignment and sampling assumptions apply
[Dasgupta et al., 2015]. Here we compute each registered comparison on the finite roster and repeat it after deleting a matched
format and clue slot across origins. Reusing the common calibration keeps a deletion from silently changing the measurement
axis. A mean sense gap estimates directional separation. The peak rule also requires qualifying interior maxima at the actual
smoothing width, so the gap and mode outcomes can differ.
At the lexical anchor, each held material cell supplies 18 unique prefixes per word. We fit each word’s chart using 72 calibration
prefixes. At the later cue, 1,152 held endings per decoder support the material comparison. Scoring every displayed pair against
every vocabulary gave 36,864 intact pairs of token logits across the checkpoints. The primary decision uses the vocabulary that
37

## Page 38

was displayed. Reversed option order gives another ending of the same prefix. seal failed only with later formats and later clues
in both checkpoints. bat passed on every material crossing in both checkpoints. tbl. 23, fig. 17
For the secondary centered decision, subtract the calibration mean token gap for the same displayed pair, scored pair and order.
With balanced senses this offset cancels in the mean intended margin. With raw token gaps 𝑦𝐴, 𝑦𝐵and a shared offset̄ 𝑦, the
centered intended gaps sum to (𝑦𝐴−̄ 𝑦) −(𝑦𝐵−̄ 𝑦) = 𝑦𝐴−𝑦𝐵. Strict winner counts can still change when either gap crosses the
decision threshold. We retain the raw logits so this diagnostic can be inspected independently of the model’s own choice. The
largest absolute material interaction in the intact intended margin occurred for Qwen bat, with a signed contrast of +0.238 nats
and joint omission estimates from -0.018 to +0.467 nats. tbls. 24, 25
At the terminal cue the intervention compares a same-sense and an opposite-sense donor under the same material crossing. Both
displacements have the same available fiber length, after removing their components along the calibrated cue chart. The terminal
normalization and vocabulary readout determine the edited logits. The held edits yielded 36,864 scored pairs across checkpoints.
For SmolLM2 bat, the paired terminal effect ranged from +0.897 to +1.177 nats on the displayed token pairs and from -0.645 to
-0.592 nats on the other scored pairs. The largest absolute material interaction in the paired terminal fiber effect occurred for
Qwen bat, with a signed contrast of -0.353 nats and joint omission estimates from -0.672 to +0.049 nats.
9.6
Format and clue origins across decoder depth
Figure 17: Rows identify the decoder and ambiguous word. R denotes material from the replication study and D material from
the dose study, with format before clue. A classifies the anchor peak match at 0.35 calibration SD before and after registered
format and clue omissions. B tracks the mean paired sense gap on the same calibrated axis in training SD. C compares changes
in the intact intended margin (diamonds) and the opposite-minus-same terminal fiber effect (open circles), scoring the displayed
pair. Lines span estimates after jointly omitting format and clue slots, removing the clue from both donor and recipient roles
for fiber effects.
9.7
When a measured dose grid misses a preference change
At the terminal cut the normalizing divisor in eq. 29 is shared by the candidate tokens and is positive. In the bias-free heads
used here, the winner consequently depends only on the aﬀine numerator gap. This permits a retrospective question about
38

## Page 39

the registered dose experiment. Over what fraction of each matched edit do the donor arms produce different token winners,
including fractions between the acquired forward passes?
Proposition 13 (Disagreement along two matched terminal edits). Suppose the token gap in each donor arm has the
form (𝑎+ 𝑐𝑗𝜉)/ rms𝑗(𝜉) with rms𝑗(𝜉) > 0. The arms share the recipient intercept 𝑎. Their region of strict disagreement over the
unit dose range is empty or a single interval, with ties excluded.
𝒲= {𝜉∈[0, 1] ∶(𝑎+ 𝑐𝑠𝜉)(𝑎+ 𝑐𝑜𝜉) < 0},
|𝒲| = ∫
1
0
𝜒𝒲(𝜉) 𝑑𝜉.
(31)
Here 𝜒𝒲is the indicator of strict disagreement. Each aﬀine gap can change sign only at its own root. With a nonzero common
initial gap, disagreement starts when the earlier in-range root changes an arm’s sign and ends if the other arm also changes
sign. With a zero common gap, the slopes determine both signs throughout the interior. An identically zero arm gives no strict
disagreement. This proof requires a positive divisor and equal token biases, or a bias-free head. A bias difference outside the
normalization introduces an additional dose-dependent term when the divisor is cleared.
We ordered the roots using exact rational representations of the archived floating-point coeﬀicients. The displayed boundaries are
rounded. The independent forward-pass winners agreed with the formula for 2,880 of 2,880 paired-arm decisions. Each decision
compares the winners of the two donor arms for one donor pair at one of the 5 sampled doses. Across 576 matched donor cases,
110 had a positive-length disagreement interval, and the registered acquisition grid missed 19 of those intervals tbl. 26. That is
17.3% of the positive-length intervals and 3.3% of all matched paths. A window length is a fraction of the chosen edit path. It
carries no sampling probability unless a distribution over doses has also been specified. At earlier layers the remaining nonlinear
decoder blocks preclude this aﬀine-root argument.
9.8
Fresh contexts and replacements at intermediate layers
Does the late fiber effect survive a change in every prompt family, contextual clue and answer vocabulary? We held the target
senses fixed and wrote 896 new texts per pretrained decoder. Each noun had 2 fresh token pairs and both printed orders. The
held evaluation crossed 3 unseen prompt formats with 4 unseen paired clues. We fitted lexical coordinates on calibration prefixes
and measured the same peak rule at every native cut. Repeated endings shared their lexical observation. 4 of 4 full terminal
panels passed. For seal, removing a format and clue together retained the match in 6 of 12 cases in Qwen3-0.6B and 12 in
SmolLM2-135M. The fresh wording restored a full-panel result that had failed in the later crossed materials sec. 9.5.
Definition 12 (Donor-arm contrast in receiver context). Let 𝐿𝑟,𝑘(ℎ) denote the final intended-minus-alternative logit
margin obtained by replacing the last cue state of receiver 𝑟at cut 𝑘with ℎand running the decoder suﬀix. For treatment 𝑎,
compare a source with the opposite intended sense to a source with the receiver’s sense.
𝐷𝑎
𝑟,𝑘= 𝐿𝑟,𝑘(ℎ𝑎
opp) −𝐿𝑟,𝑘(ℎ𝑎
same).
(32)
The fiber treatment removes the donor displacement along the calibration plane and gives the remaining directions equal length.
The whole-state treatment inserts the actual donor cue state at its natural length. Both run in the receiver context and output
the same pair of token scores. Their difference in effect size reflects changes in both direction and displacement length. It cannot
isolate a contribution from the displayed plane by subtraction. An identity replacement checks the hook. At the terminal cut the
whole-donor result can also be checked against the intact donor’s own logits, since no earlier recipient tokens enter the remaining
readout [Geiger et al., 2021, Makelov et al., 2024, Zhang and Nanda, 2024].
For Qwen3-0.6B bat, the mean fiber contrasts were +0.012, +0.074, -1.165, -3.353 nats from the earliest tested cut to the terminal
cut. At the terminal cut the matched arms chose opposite strict winners in 167 of 288 cases. A negative margin contrast measures
a reduction in the intended token’s advantage. Counting cases whose preference actually reverses gives a separate, decision-level
result tbl. 28, fig. 18.
39

## Page 40

9.9
Peak survival and donor controls on new contexts
Figure 18: Each row follows one decoder and word from its lexical anchor to its final answer.
A shows the anchor peak
decision at each native cut and bandwidth in calibration SD. Colors distinguish an undefined chart, a failed full panel, a pass
sensitive to omission, and a pass surviving every registered omission. B compares the mean opposite-minus-same donor effect
on the intended token margin after a length-matched fiber displacement (filled circles) or whole donor-state replacement (open
diamonds). Vertical lines span the means after jointly removing a format and a clue. C gives the fraction of matched comparisons
in which the two donor arms have strictly opposite final token winners. A change of margin alone need not reverse a winner.
9.10
Rotating the measured lexical plane
The leading principal coordinate maximizes calibration variance. It need not preserve the modal structure of a held sample.
The sensitivity of a fitted principal subspace to a change in the calibration covariance depends on its eigenvalue gap [Yu et al.,
2015]. Our evaluation deletions hold the fitted axes fixed, so they leave this source of chart uncertainty unmeasured. Projection
pursuit uses variation across views to find unexpected structure [Friedman and Tukey, 1974]. Here the earlier and later prompt
materials are fixed in advance. We sample the entire angular grid and retain every outcome so the reader can see how narrowly
any successful view is localized. This retrospective analysis reuses the anchor states from the crossed-material study sec. 9.5.
Definition 13 (Finite angular peak incidence). Let 𝑏contain the leading calibration principal scores divided by their
respective calibration standard deviations. For each unoriented line 𝑒𝜃, let 𝐼ℓ(𝑒⊤
𝜃𝑏) indicate that the held projection passes the
previous sense-matched peak rule at width ℓ. On the specified angular grid Θ, the incidence is̄
𝐼ℓ(Θ) =
1
card(Θ) ∑
𝜃∈Θ
𝐼ℓ(𝑒⊤
𝜃𝑏),
𝑒𝜃= (cos 𝜃, sin 𝜃)⊤.
(33)
Whitening sets the relative units of the principal coordinates.
Uniform angles in this plane generally weight the directions
differently from uniform angles before whitening. Each word and cut has its own fit. An unresolved calibration plane yields an
undefined result. We repeated the sweep after shifting the grid by 0.5 of an interval. As a separate description of the planar sense
clouds we computed the empirical energy contrast, twice the mean between-sense distance minus the within-sense mean distances
for the respective groups, including the diagonal zeros [Székely and Rizzo, 2013]. This quantity is invariant to an orthogonal
40

## Page 41

change of the whitened basis. It measures distributional separation, which can occur without distinct density maxima [Silverman,
1981].
At the published width of 0.35 calibration SD, the later-format, later-clue seal panel passed in 0 of 36 tested terminal directions in
each checkpoint. The bat material cells retained their matches in 19 to 24 directions. Rotating a single projection can therefore
remove a successful bat match, whereas the missing seal match survived the entire angular sensitivity check. The numerical
audit independently reconstructed 33,408 direction decisions. The supplement reports the shifted-grid sensitivity and the energy
contrast for every terminal cell tbl. 29, fig. 19.
9.11
How the lexical field depends on viewing direction
Figure 19: A shows the later-format, later-clue terminal field. Gray contours show an isotropic Gaussian density at the reference
bandwidth. Circles and triangles distinguish the senses in their registered order and lines join matched prefixes. Coordinate
scales use the calibration standard deviation of each principal score. B shows which sampled lines pass the sense-matched peak
rule (green) at the terminal cut. Codes give format and clue source, E for earlier and L for later. C shows the fraction passing
through depth, varying from dark purple for none to yellow for all. Gray marks an unresolved plane.
9.12
Is the suﬀix response additive across chart and fiber?
The previous matched transfer compared equal-length fiber edits with whole donor states at their observed lengths.
Their
difference combined the presence of a chart displacement with a change in the fiber displacement. To separate these quantities
we kept the recipient, donor and displacement fixed while switching each component on or off. Both models processed 1,024
newly written texts with fresh lexical contexts and answer contrasts. Calibration prefixes fit the anchor chart and a distinct cue
plane at every intervention cut. No held cue entered either fit. The full terminal peak rule passed in 4 of 4 word–model panels
at 0.35 calibration SD; 4 panels also passed every registered format and clue omission tbl. 32.
Definition 14 (Within-donor suﬀix interaction). For a raw receiver state ℎ, donor displacement 𝑑, and orthogonal cue
projector 𝑃, let 𝑑𝐶= 𝑃𝑑and 𝑑𝐹= 𝑑−𝑑𝐶. Write 𝑚(ℎ′) for the recipient-intended logit margin after resuming the decoder at
raw state ℎ′ with the receiver prefix fixed. The mixed difference compares the change from adding the chart displacement before
and after the fiber displacement.
41

## Page 42

Δ𝑚= 𝑚(ℎ+ 𝑑) −𝑚(ℎ+ 𝑑𝐶) −𝑚(ℎ+ 𝑑𝐹) + 𝑚(ℎ).
(34)
The same expression results when the components exchange roles. The mean marginal contribution of the chart across their
possible insertion orders is 𝑚(ℎ+ 𝑑𝐶) −𝑚(ℎ) + Δ𝑚/2. The corresponding fiber allocation is 𝑚(ℎ+ 𝑑𝐹) −𝑚(ℎ) + Δ𝑚/2. Their
sum recovers the observed whole-donor effect. This is the Shapley allocation for the set function defined by these interventions.
The mixed difference Δ𝑚is symmetric in chart and fiber. It measures how the marginal effect of adding a component changes
when the other component is already present. Reordering the additive state updates gives the same final state, so Δ𝑚records
non-additivity of the response and carries no information about a temporal order [Shapley, 1953, Sundararajan et al., 2020]. An
allocation can be negative. Each value depends on the fitted plane, chosen donor, receiver context, and output margin.
For each recipient, we evaluated both donor senses under each alternate held clue. For each recipient and alternative clue index,
we subtract the final intended margin after the same-sense donor edit from that after the opposite-sense donor edit, then average
those paired differences. The edit has a causal effect on the frozen computation. The donor’s assigned sense indexes a bundle
of naturally varying features, because a donor with a different authored sense also supplies a different clue text and a different
residual vector. In Qwen3-0.6B bat the signed interaction contrast was +0.001, -0.006, -0.031, +0.001 nats in order of increasing
cut. At the terminal cut, the average chart allocation was +0.061 nats, the fiber allocation -1.219, and the whole-donor contrast
-1.159. The signed interaction contrast was +0.001 across 384 matched comparisons; the opposite-sense donors alone had a
mean absolute interaction of 0.036 nats. The absolute summary retains interaction sizes that cancel in the signed contrast.
In SmolLM2-135M seal, chart and fiber allocations of -1.253 and +1.592 nats almost offset each other, yielding a whole-donor
contrast of +0.339 nats tbl. 33, fig. 20.
For a joint omission, deleting a clue removes its occurrences as both recipient and donor. Removing a format removes all cue
endings derived from it. The interval in the supplement spans these deterministic reductions. Across all tested cuts, the numerical
audit reconstructed 12,288 within-donor interaction cases from stored logits. Replacing a cue state while retaining its receiver
prefix is a controlled hybrid computation. Its gain in a final answer contrast does not directly estimate a change in human sense
judgments.
42

## Page 43

9.13
Natural chart and fiber displacements through the decoder
Figure 20: A shows lexical peak outcomes across calibration bandwidths (rows, in SD) and native cuts. Gray marks an undefined
chart, slate a failed full-panel match, amber an omission-sensitive match and green a match under every omission. B partitions
the opposite-minus-same whole-donor change into order-averaged chart and fiber allocations. C compares signed within-donor
interactions (solid) and their mean absolute sizes (dotted) for same-sense and opposite-sense donors. Interventions use each
donor’s natural component lengths; ticks show the measured native cuts.
9.14
Which peaks exist in the lexical plane?
Rotating a line through a cloud determines what its projected marginal looks like. A projection can superpose groups that
occupy different transverse positions.
To recover the stationary maxima of the full fitted surface, we revisited the crossed-
material coordinates from sec. 9.10. At each eligible cut, word and material cell, the equal-weight Gaussian kernel density used
the calibration-whitened plane and the original held prefixes. A density maximum and a basin associated with a word sense
are separate observations. Mean-shift ascent supplies a way to measure both [Carreira-Perpiñán, 2007, Carreira-Perpiñán and
Williams, 2003]. Modal clustering defines a cluster through attraction to a density mode [Chacón, 2015]. Here the fitted basins
are geometric objects, and association with an authored sense is an additional criterion evaluated on their occupants.
Definition 15 (Sense association of planar attraction basins). A strict modal candidate is a converged stationary point
with negative definite log-density Hessian under the specified tolerance. Start the Gaussian mean-shift iteration from each held
observation.
Its terminal maximum defines that observation’s basin.
A sense-matched pair requires exactly as many strict
maxima as senses, complete assignment of the observations, and a strict majority of each sense in a different basin.
Let 𝑟𝑖= (𝑏𝑖−𝑢)/ℓbe the standardized displacement from the query location 𝑢to observation 𝑖, and let 𝑤𝑖be its Gaussian kernel
weight normalized across the sample. Then the dimensionless local gradient and curvature are
ℓ∇log 𝜌ℓ(𝑢) = ∑
𝑖
𝑤𝑖𝑟𝑖,
ℓ∇(ℓ∇log 𝜌ℓ(𝑢)) = Cov𝑤(𝑟𝑖) −𝐼.
(35)
We traced 464 eligible cut–material fields at 0.35 calibration SD and varied the terminal bandwidth across 0.18, 0.35, 0.7, 1.1
SD. At the primary width, later-format, later-clue seal yielded 1 strict maximum in Qwen3-0.6B and 1 in SmolLM2-135M. Both
43

## Page 44

senses ascended to the same maximum. At 0.18 SD the same samples yielded 4 and 6 maxima respectively. On earlier-format,
earlier-clue bat, 19 and 22 projected directions passed the earlier rule. The full planar fields instead contained 4 and 3 maxima
because observations from the same sense reached multiple basins. Across material cells, 8 of 16 primary terminal fields supported
a sense-matched pair. Only 2 retained the pair after every matched format–clue omission fig. 21, tbl. 34.
The projected and planar rules can be compared on identical material. Both read the terminal cut of the same crossed-material
anchor states at 0.35 calibration SD. The projected rule acts on the first calibrated coordinate and matches prominent maxima to
sense medians. The planar rule acts on the calibrated plane and requires a majority basin for each sense. Of the 16 checkpoint–
word–origin cells, 14 passed the projected rule on the full sample and 8 passed the planar rule. 8 passed both, 6 passed the
projected rule alone and 2 passed neither (Qwen seal L/L and SmolLM2 seal L/L). No cell passed the planar rule while failing
the projected rule. In the 6 cells passing only the projected rule, the plane resolved 3 or 4 strict maxima at this width. Every
basin in these cells held prefixes of a single sense. The planar rule failed because prefixes sharing a sense were divided among
several maxima. For Qwen bat E/E the basin counts were 0/8, 0/1, 8/0 and 1/0. In those cells the planar search found several
maxima within one labeled sense. This is a different outcome from mixed senses or from a failure to replicate. The rules also
differ in their prominence, matching and curvature criteria, so this finite table cannot assign the difference to dimension alone
fig. 22, tbl. 35.
For 64 terminal fields, an independent quasi-Newton search refined maxima sampled on a 151-by-151 density grid and from the
observations. It recovered the same locations as the mean-shift search. A 27-degree rotation with a denser starting grid preserved
the locations after inverse rotation. A coarser 51-by-51 search, also supplemented by observation starts, missed candidates in 3
fields. Finite search can miss a narrow basin even when each reported maximum passes its local curvature check. The supplement
prints the specification of both detectors tbl. 43. Every count of maxima in this section therefore refers to maxima identified by
the specified search, and passing a local curvature check does not certify that all stationary maxima were enumerated [Genovese
et al., 2016]. The counts describe the selected bandwidth and empirical materials.
44

## Page 45

9.15
Modes of the smoothed lexical plane
Figure 21: A displays the terminal later-format, later-clue density at the reference width.
Circles and triangles mark the
registered senses and crosses mark strict maxima. The shading shows density from pale to dark on the shared scale. B reports
terminal counts as the kernel widens for each source of format and clue, with E for earlier and L for later.
Boxes identify
sense-matched pairs. C follows the count at the reference width along the native cuts. Gray marks unresolved charts; black dots
mark sense-matched pairs.
9.16
Why additive terminal states can change the predicted winner
At the terminal cut we can locate the source of a chart–fiber interaction in the actual readout.
Write 𝑚𝑗=̃ 𝑚𝑗𝛾𝑗for the
intended-minus-alternative logit at corner 𝑗, with 𝛾𝑗the reciprocal of its measured root-mean-square denominator. The gain of
the trained normalizer and the token-head contrast enter the numerator̃ 𝑚𝑗[Zhang and Sennrich, 2019]. Use subscripts 𝑟, 𝑐, 𝑓, 𝑤
for receiver, chart-only, fiber-only, and whole donor. The whole displacement is the sum of its projected components. The
token-head numerator is linear on that sum. Earlier interventions feed a nonlinear decoder suﬀix and require their own forwards.
Proposition 14 (Terminal interaction with measured normalization). For a fixed receiver, donor and token contrast,
let Δ denote the corner contrast (⋅)𝑤−(⋅)𝑐−(⋅)𝑓+ (⋅)𝑟of each corner quantity 𝑚,̃ 𝑚and 𝛾. The following identity retains a
finite-precision numerator closure term:
Δ𝑚=̃ 𝑚𝑟Δ𝛾+ (̃𝑚𝑐−̃ 𝑚𝑟)(𝛾𝑤−𝛾𝑐) + (̃𝑚𝑓−̃ 𝑚𝑟)(𝛾𝑤−𝛾𝑓) + 𝛾𝑤Δ̃𝑚.
(36)
Expanding the right side collects the coeﬀicient 𝛾𝑗at each numerator with the sign of its corner. If the observed corners share
an aﬀine numerator exactly, the closure term vanishes. The other terms can remain because the edited states have different
norms. A positive normalization preserves the sign at an individual corner. Adding the separately normalized margin changes
nevertheless predicts the wrong joint winner whenever 𝑚𝑐+ 𝑚𝑓−𝑚𝑟and 𝑚𝑤have opposite signs.
The predictor that fails here is the unallocated one. It adds the chart-only margin to the fiber-only margin and subtracts the
receiver margin. The order-averaged allocations of sec. 9.12 sum to the measured whole-donor change by construction and make
no such prediction. The disagreement occurred in 39 of 3,072 measured terminal donor cases. Same-sense donors supplied 10 of
1,536 cases and opposite-sense donors 29 of 1,536. SmolLM2 seal with opposite-sense donors contributed 16 of 384 even though
45

## Page 46

its signed mean interaction was +0.0000 nats. Reciprocal opposite-sense donor pairs exchange the mixed corners and reverse
the margin orientation at the terminal cut, so their signed interactions cancel. The mean absolute interaction in that panel was
0.0910 nats. The maximum absolute contribution of numerator closure was 0.000108 nats. Removing that contribution changed
0 observed winner signs. We compute the identity before averaging over donors, since large positive and negative interactions
can cancel. The supplement gives both signed means and mean absolute interactions tbl. 38.
A numerator control isolates the normalization. Adding the pre-normalization numerators,̃ 𝑚𝑐+̃ 𝑚𝑓−̃ 𝑚𝑟, predicted a strict
winner different from that of̃ 𝑚𝑤in 0 cases. The numerators here are reconstructed as the measured margin times the measured
root-mean-square scale of each edited state. With that definition eq. 36 is an algebraic identity, and the control verifies stored
arithmetic.
An independent check recomputes each numerator as a dot product of the raw edited state with the head-row
difference. It needs raw states and is reported for the component battery in sec. 9.20. The disagreeing cases lay between 0.0003
and 0.0904 nats from a tie on the nearer of the two compared margins, with a median of 0.0136 nats fig. 22, tbls. 39, 40.
9.17
Peak rules on identical states and additive predictions by donor sense
Figure 22: A classifies each terminal crossed-material cell at 0.35 calibration SD by the full-sample outcome of the projected
and planar peak rules. Rows give the checkpoint and noun. Columns give the format origin, then the clue origin (E = earlier,
L = later). Each cell names its outcome and counts the strict maxima found in the plane. B counts the terminal donor cases in
which adding the separately normalized chart-only and fiber-only margins predicted a different strict winner from the joint edit.
Every bar has a denominator of 384 cases. Solid bars use same-sense donors and hatched bars use opposite-sense donors.
9.18
Does training stage account for the checkpoint difference?
The two published checkpoints differ in training stage as well as size, tokenizer and data sec. 7. A comparison within one model
family removes most of those differences. We replayed the chart-and-fiber battery of sec. 9.12, unchanged, on Qwen/Qwen3-0.6B-
Base, the base release of the post-trained Qwen3-0.6B checkpoint. Both checkpoints share a vocabulary and read identical token
IDs for all 1,024 prompts. The study and its estimands were registered before any forward pass. The captures ran through the
registered capture function with the template disabled, without the offline launcher used for the published acquisitions tbl. 42.
The lexical peaks did not distinguish the checkpoints. All 6 of 6 word–checkpoint panels passed the projected peak rule on the
full sample and under every omission, including both panels of the base release tbl. 44. The displayed choice differed modestly.
On the 256 jointly held-out endings the intended token won 155 times in the post-trained checkpoint, 146 in its base release
and 119 in SmolLM2-135M. The mean intended margin was +0.405 nats after post-training and +0.194 before it, a mean base-
minus-post difference of -0.211 nats with a mean absolute difference of 1.121. Both chose the intended token on 112 endings, the
post-trained checkpoint alone on 43, the base release alone on 34 and neither on 67. The margins of the two checkpoints had a
correlation of 0.56 across endings.
The response to a donor edit differed more. For bat the post-trained checkpoint gave a whole-donor contrast of -1.159 nats,
allocated +0.061 to the chart and -1.219 to the fiber. Its base release gave -0.136 nats from a chart allocation of -1.217 and a
fiber allocation of +1.081. Opposing chart and fiber allocations of that kind were the pattern of SmolLM2-135M on this battery,
where the same word gave -0.897 and +0.979. For seal the base release again had the larger opposing allocations, -1.534 and
+0.895 nats against -0.592 and +0.131 after post-training fig. 23, tbl. 45. On this battery, then, the allocation pattern that
46

## Page 47

separated the published checkpoints also separates a base release from its post-trained successor. The comparison covers a single
pair of releases and a single battery of 2 words. It shows that this pair of releases differs in this way, without isolating training
stage from the other changes made during post-training. It does not show that size, tokenizer or data contribute nothing, and
the larger battery below locates most of the difference in displayed choices elsewhere.
The prompt interface mattered as well. We presented the same endings to the post-trained checkpoint through its chat template,
with the question in the user turn, an empty thinking block, and the answer cue prefilled in the assistant turn so that the scored
tokens keep their leading space. This scaffold was fixed after registration and before any outcome was inspected. The intended
token won 157 of 256 held endings, close to the raw-prompt count, and the mean margin rose to +0.770 nats. The agreement in
totals concealed a change in which endings were won. Both interfaces chose the intended token on 95 endings, the raw prompt
alone on 60, the chat format alone on 62 and neither on 39. The margins had a correlation of 0.09 across endings and a mean
absolute difference of 2.102 nats. A result stated for the raw completion interface therefore does not transfer to the documented
one without measurement.
The same comparison on the larger battery sharpens what training stage does and does not explain. We replayed the crossed
answer-vocabulary battery of sec. 4.2 on the base release, registered after the comparison above had been inspected. All 8 nouns
and all 2,048 held questions are those of the published study, and the replays of the 2 published checkpoints reproduced their
archived records byte for byte in 2 cases. The base release chose the intended token on 1,541 held questions, against 1,574 after
post-training and 1,331 for SmolLM2-135M. Both Qwen releases were correct on 1,365 questions, the post-trained release alone
on 209, the base release alone on 176 and neither on 298. Reversing the offered answers reversed the winning sense in 21.2%
of comparisons before post-training and 21.1% after it, against 33.5% for SmolLM2-135M. Training stage therefore accounts for
little of the difference in displayed choices between the published checkpoints on this battery. Most of that difference remains
between the two families, which differ in size, tokenizer, training data and depth.
The peaks again changed little. The same 7 nouns met the projected rule on the full sample in the base release as after post-
training, and 5 against 6 met it under every omission. The response to an equal-length fiber edit did change. At the terminal cut
the mean opposite-minus-same effect was -0.471 nats after post-training and +0.271 nats before it, against -0.070 for SmolLM2-
135M tbls. 51, 52. Across both batteries post-training left the full-sample peaks and most displayed choices of Qwen in place
while changing how the final margin responds to an edit of the off-chart component.
A second model family shows the same direction of change. We replayed both batteries, registered after the Qwen comparisons
had been inspected, on SmolLM2-135M-Instruct, which adds supervised fine-tuning and preference optimization to the SmolLM2-
135M base checkpoint and shares its tokenizer. The lexical peaks again passed on the component battery. Post-training again
shrank the opposing chart and fiber allocations: for seal they moved from -1.253 and +1.592 nats to -0.543 and +0.781, and
additive-prediction failures fell from 17 to 0. On the eight-noun battery the terminal fiber effect moved from -0.070 to -0.336
nats, in the same direction as in Qwen, while the held wins changed little, 1,331 against 1,300. Fewer nouns kept their peaks
under every omission after post-training, 3 against 6 tbls. 58, 59. Through its chat template the instruction-tuned checkpoint
won 142 of 256 held endings of the component battery. Two releases per family remain a small sample of training stages.
47

## Page 48

9.19
Donor allocations by training stage and matched training controls
Figure 23: A gives the opposite-minus-same donor contrast at the terminal cut for each checkpoint and word of the component
battery, with its order-averaged chart allocation (solid), fiber allocation (hatched) and their sum, the whole-donor contrast
(dotted).
Within each group the bars run from the post-trained checkpoint to its base release, then from the smaller base
checkpoint to its instruction-tuned release. Tick labels abbreviate post-trained as post. B gives endpoint differences in held-out
accuracy between matched training arms, including the plane classifier, across 48 seeds. Diamonds are means and segments are
exact percentile intervals over seeds. The dashed line marks no difference.
9.20
Checks that need raw residual states
The compact records hold chart coordinates, logits and scale factors. Several questions need the raw residual states and the head
rows, which the captures of sec. 9.18 retained for all 3 checkpoints.
Replay. Rerunning inference for the 2 published checkpoints reproduced the archived compact records of the component battery
in 2 of 2 cases byte for byte. The largest absolute difference in any array was 0.
Independent numerators. For every terminal donor case we rebuilt the edited states from raw cue residuals and the calibration
plane, and computed each numerator as the dot product of the raw state with the gain-weighted head-row difference eq. 36. Across
4,608 cases the resulting margins differed from the stored logit differences by at most 0.00006 nats. The independent margins
reproduced the stored count of strict disagreements between the joint edit and the additive prediction in 3 of 3 checkpoints,
50 cases in all. Adding the independent numerators before normalization predicted a different strict winner in 0 cases. The
disagreements therefore arise in the normalization and survive a computation that never multiplies a stored margin by a stored
scale.
Support of hybrid states. A chart-only or fiber-only edit produces a state that no prompt generated. At the terminal cut
these hybrids kept the norm of their receiver to within a factor of 1.123. The median distance from a hybrid to its nearest intact
cue state was between 0.40 and 0.97 times the typical spacing between neighboring intact states, depending on the checkpoint.
That nearest state is usually the receiver or the donor, at a distance equal to the chart displacement, which is why the chart-only
and fiber-only rows coincide tbl. 46. The hybrids lie near the cloud of intact states by this measure. Nearness in Euclidean
distance does not establish that a prompt could produce them.
Refitting the chart. Deleting evaluation material holds the fitted axis fixed. We also refitted the terminal anchor axis after
omitting each calibration format and each calibration clue in turn, with the evaluation material locked. All 48 of 48 refits passed
the projected peak rule under every omission.
The refitted axis turned by at most 15.4 degrees from the axis fitted on all
calibration material tbl. 47.
Error of a projected head. With head inputs available, eq. 12 can be evaluated. The principal plane of the calibration cue
states omitted at least 98.6% of the squared weight of the scored head rows. Read through that plane, the frozen head still
agreed in sign with the full margin on 63% to 100% of held endings, depending on the checkpoint, word and token pair. A single
direction joining the calibration sense means did worse on most panels, and the plane spanned by the head rows reproduced every
margin, as it must tbl. 48. The weight-energy fraction and the realized error answer different questions, as sec. 4.1 anticipated.
48

## Page 49

Fitted readers. The frozen head read through a chart is one reader among several. We fitted four others on the calibration cue
states and scored them on held formats, held clues and both. Each was tuned by omitting calibration formats in turn. A linear
fit on the principal plane coincided with the frozen head read through that plane, to within 0.002 nats of mean held error. This
is a property of principal coordinates, which are uncorrelated with each other and with the omitted directions on the calibration
states. A local-constant fit on the same plane had lower held error in 5 of 6 word–checkpoint panels. A ridge fit on the 16 leading
components had lower held error in 6 panels and agreed in sign with the full margin on 73% to 99% of jointly held endings. A
fit constrained to a single shared direction for both token pairs did better than the plane in 3 panels [Izenman, 1975], tbl. 53.
Much of the margin that a two-coordinate chart omits is therefore recoverable from a modest number of further calibration-fitted
coordinates. This comparison is retrospective.
9.21
Does the state at the word itself reach the answer?
Every earlier intervention edited the answer cue. A cue edit shows that the decision is sensitive to the state at a downstream
position. It does not show that the state at the ambiguous word contributes to that decision. We wrote a new battery of 512
prompts on seal and bat in which the disambiguating clue either precedes or follows the anchor sentence. The two orders contain
the same segments and were required to have the same token length in every tokenizer. For each prompt we replaced the residual
at one site with that of the matched prompt of the opposite sense, at the embedding and at a quarter, half, three quarters and
the full depth, and ran the rest of the decoder. The study was registered before capture on 4 checkpoints, after a mechanics
check on eight prompts of a single checkpoint that the registration records.
The design contains its own controls. At the embedding the anchor token is the same word in both senses. When the clue follows
the anchor, the prefix through the anchor is identical across senses. At the full depth the anchor’s state no longer reaches any
later position. In all three cases the anchor patch must leave the logits unchanged, and the largest absolute change observed was
0 nats.
When the clue preceded the anchor, replacing the anchor state with that of the opposite sense lowered the recipient’s intended
margin in every checkpoint. The largest mean change was -0.281 nats at 1/4 depth in the post-trained Qwen checkpoint, -0.249
at 1/4 depth in its base release, -0.269 at 3/4 depth in SmolLM2-135M and -0.140 at 3/4 depth in its instruction-tuned release.
These patches reversed the intact winner in 14, 28, 30 and 7 of 256 prompts respectively tbl. 56, fig. 24. Replacing the whole
residual at the word shifted the later margin in these prompts, so the state at the word carries sense information that reaches
the cue. The patch replaces chart and fiber together and does not separate them at the anchor.
The choices themselves were close to chance on this battery. With the clue first, the intended token won 130, 139, 128 and 120
of 256 prompts in the same four checkpoints tbl. 57. A causal contribution of the anchor state to the margin is compatible with
a weak overall preference, and the patching effect is a shift of the margin, not a change in accuracy. A whole-state patch of the
terminal cue reproduces the donor’s own logits Proposition 16, so its mean change is set by the donors’ margins rather than by
any site-specific mechanism.
49

## Page 50

9.22
Anchor-site and cue-site patching by depth
Figure 24: A gives the mean change in the recipient’s intended margin when the anchor state is replaced with that of the opposite
sense, with the clue before the anchor, at each relative depth of 4 checkpoints. B counts the prompts of 256 whose intact winner
reversed under those patches. C gives the same margin change for patches of the answer cue, with the clue before (solid) or after
(dashed) the anchor. With the clue after the anchor, every anchor patch left the logits unchanged, as the design requires.
10
Teaching a decoder a fixed semantic chart
Can an explicit training objective place meanings at requested coordinates, and does that placement transfer to new ways of
asking the same question? A controlled decoder lets us change the objective while holding its initialization, token stream, update
count, and evaluation prompts fixed. The clock here counts optimizer updates. At each saved step we score every probe against
the weights produced by that many parameter updates. Regneri and colleagues manipulate artificial homonyms and hypernyms
in the training language [Regneri et al., 2026]. We hold the training corpus fixed and manipulate supervision on a pair of hidden
coordinates, a complementary intervention on how ambiguity is represented.
10.1
Corpus and paired intervention
The annotated noun–continuation groups cover 4 target tokens. The groups are bank (shore and lender), crane (bird and hoist).
Each sense has 4 cues. The cues river, stream, water, and flood select shore. The cues credit, loan, mortgage, and cash select
lender. English prompts ask for an interpretation. Python snippets express the same choice as a dictionary value, a function
return, or an assignment inside a conditional. For example, reversing key order in the dictionary-record format tests whether
the learned cue survives a change in source layout.
The training set crosses 16 cue–sense pairs with 6 English and Python families, giving 96 sequences. The test set crosses the same
pairs with 4 held-out English and Python families, giving 64. Family holdout assesses transfer to new constructions over this
vocabulary. It gives no independent sample of new words, new domains, or native speakers’ judgments. Tokenization separates
words, punctuation and line breaks. The readout is the final prefix position immediately before the sense word. Every earlier
token is available to that position under causal masking.
The decoder has 2 pre-normalized Transformer blocks, 4 attention heads, width 128 and a 256-unit feed-forward layer [Vaswani
et al., 2017]. The model contains 281,656 parameters including the auxiliary head. After the last normalization, we retain
the coordinates 𝑥𝑗with one-based indices 𝑗∈{1, 2} as the chart 𝑏. The coordinate indices remain fixed across updates and
seeds. Their learned representations can differ between independently trained models. We put the target distributions for shore,
lender, bird, and hoist at (−1.5, −1.5), (−1.5, 1.5), (1.5, −1.5), (1.5, 1.5), respectively.
Each target 𝒬𝑐is an isotropic Gaussian
with standard deviation 0.35 on each axis. These locations prescribe an arrangement for the decoder to learn. Center loss is a
precedent for jointly supervising task performance and within-class feature geometry [Wen et al., 2016]. A fixed-center squared-
distance control would isolate how much the target distribution contributes beyond attraction to a location. That control is
reported with the class-arrangement controls in sec. 10.16.
Let 𝒫𝑐be the empirical chart distribution for class 𝑐in the set 𝒴of 4 classes, and 𝜅the Gaussian kernel with bandwidth 1.
We use squared maximum mean discrepancy (MMD), averaged over classes, to measure agreement with the specified field and
call it the field discrepancy [Gretton et al., 2012]. MMD has also served directly as a differentiable training objective for neural
networks [Li et al., 2015]. With 𝑏, 𝑏′ independent draws from 𝒫𝑐and̃ 𝑏,̃ 𝑏′ independent draws from 𝒬𝑐, the loss is
50

## Page 51

ℒ= 1
|𝒴| ∑
𝑐∈𝒴
[𝔼𝒫𝑐𝒫𝑐𝜅(𝑏, 𝑏′) −2𝔼𝒫𝑐𝒬𝑐𝜅(𝑏,̃ 𝑏) + 𝔼𝒬𝑐𝒬𝑐𝜅(̃𝑏,̃ 𝑏′)] .
(37)
We evaluate both target expectations in eq. 37 by Gaussian integration, which gives a differentiable target with no random
target draws. The within-class expectation is estimated by a V-statistic, the mean of 𝜅(𝑏𝑖, 𝑏𝑗) over all ordered pairs of a class’s
𝑛examples, self-pairs included. Writē 𝜅𝑈for the mean over the 𝑛(𝑛−1) ordered pairs of distinct examples, and ℓand 𝜎⋆for the
kernel bandwidth and the target standard deviation in a 𝑑-dimensional chart.
Proposition 15 (Self-pairs in the field discrepancy). For a kernel with unit diagonal, the V-statistic within-class term
equals 𝑛−1 + (1 −𝑛−1)̄ 𝜅𝑈, so the V-statistic exceeds the U-statistic discrepancy by (1 −̄ 𝜅𝑈)/𝑛≤𝑛−1. The self-pairs are constant,
so the V-statistic loss has the gradient of a U-statistic loss whose within-class term carries the weight 𝜔= 1 −𝑛−1. Among
isotropic Gaussian classes centered on their targets, the expected loss with within-class weight 𝜔is minimized at the target
spread when 𝜔= 1 and by a point mass at the center whenever 𝜔≤𝜔∗= (ℓ2/(ℓ2 + 𝜎2
⋆))
𝑑/2+1.
The identity separates the 𝑛diagonal terms, each equal to one. For a class with variance 𝜎2 on each axis, the expected loss
changes with 𝜎2 at a rate that has the sign of ((ℓ2 + 2𝜎2)/(ℓ2 + 𝜎2 + 𝜎2
⋆))
𝑑/2+1 −𝜔. That ratio increases with 𝜎2, equals 𝜔∗at
𝜎= 0 and equals one at 𝜎= 𝜎⋆, which gives both cases. Under the recorded settings 𝜔= 0.75 and 𝜔∗= 0.794. Each step samples
4 examples from each class with replacement, so a repeated example adds further constant pairs. Evaluation applies the same
estimator to every example of a split in every arm, 24 per class on training families and 16 on held-out families. Two reference
values frame the reported discrepancies. A class drawn from its own target has expected discrepancy 0.0082 at the training count
and 0.0123 at the held-out count, and a class concentrated at its center has 0.0215 at any count. Between two arms evaluated
on the held-out split, replacing the V-statistic with the U-statistic changes their paired difference by at most 0.0625, less than
either paired held-out difference reported below. A matched arm without self-pairs tests their role directly sec. 10.16.
The ordinary arm minimizes mean next-token cross-entropy over all non-padding targets.
The field arm adds 0.5ℒ.
The
classifier arm instead adds 0.5 times the cross-entropy of a learned 4-class linear readout of the full 128-dimensional state at
the same position. The shuffled arm uses the field loss with a fresh permutation of the 16 class assignments each step. Each
shuffle retains the class counts while disrupting their relationship to the examples. During evaluation all arms use the original
labels. The equal numerical loss weights compare these 4 specified recipes. Each auxiliary objective produces its own gradient
scale.
The original 5 seeds are 11, 23, 37, 53, 71, with 4 arms per seed. All 20 runs use a per-run CPU thread count of 1, float32
arithmetic, AdamW with learning rate 0.0008 and weight decay 0.01, and a gradient norm cap of 1. We save weights and evaluate
both splits at updates 0, 32, 128, 512, 1024. The 100 stored checkpoints reproduce all 200 split-level evaluations, including family
accuracies and class coordinates. Within each seed, the check that all arms started from identical initial tensors passed, and the
check that they followed identical minibatch schedules passed.
10.2
What transferred to held-out constructions
The field arm’s mean field discrepancy was 0.0200 on training families at the endpoint, near the point-mass reference rather than
the matched-target one. Its mean within-class standard deviation per chart axis was 0.085 on training families and 0.322 on
held-out families, against a target of 0.35. On training families its classes therefore contracted well inside the target spread, as
the self-pair weighting of Proposition 15 allows. Removing the self-pairs removed the contraction sec. 10.16. The ordinary arm,
which places no loss on the chart, had 0.348 on training families. The field arm’s mean held-out field discrepancies at successive
checkpoints were 1.1563, 0.8162, 0.7216, 0.4869, 0.4644. The whole-vocabulary decision at the sense position and the loss over
every token measure different outcomes tbl. 14. The curves and paired endpoint accuracies for all objectives appear in fig. 25.
The field-minus-ordinary difference in held-out field discrepancy was -0.661 and the difference in continuation accuracy was
16.25 percentage points. The field-minus-shuffled difference in field discrepancy was -0.316, with 4 of 5 paired seeds improving.
The mean accuracy difference against shuffled targets was 2.50 points, with a paired seed-bootstrap interval of [−11.88, 12.19]
points. Against the classifier it was 8.44 points, with an interval of [−7.81, 26.56]. The intervals enumerate the 3,125 possible
ordered with-replacement resamples of the 5 seed blocks. They describe initialization and minibatch variability conditional on
this common corpus. The shuffled comparison conditions on the use of the same field loss and changes its alignment with class
labels.
At update 128, the classifier attained 73.8% held-out continuation accuracy and the aligned field reached 64.4%. At update 1,024
the corresponding accuracies were 73.4% and 81.9%. The field arm’s mean all-token loss was 1.814 at update 32 and 2.455 at
update 1,024. A probe of the decision position and a loss averaged over the full sequence can register different changes under
the same update.
51

## Page 52

10.3
Field shaping across training
Figure 25: A–C track held-out field discrepancy, next-concept accuracy and per-token loss at the saved updates. Each curve
averages 5 matched initializations. The band is one between-seed standard deviation. Updates are spaced categorically. In D a
gray line follows one seed across the 4 objectives at update 1,024, allowing within-seed comparisons.
10.4
Replicating the training intervention across seeds
The original 5 initializations gave a field-minus-ordinary difference of +16.25 percentage points in held-out continuation accuracy.
We froze 7 additional seed IDs and the 2 primary comparisons before training. Each new seed generated a matched set of 4
interventions on the same corpus with identical starting tensors and minibatch sequences. We held the architecture, vocabulary,
data splits, target field, loss weights, optimizer, stopping rule and checkpoint schedule fixed. The 28 fits of the replication cohort
yielded 140 checkpoints. The reload recorded 280 exact split-level evaluations.
Definition 16 (Paired seed replication). A replication unit is one initialization together with its minibatch schedule and all
assigned training objectives. Its outcome is the difference in a prespecified held-out score between two objectives at the same
optimizer step.
Let 𝐺denote a seed cohort and acc𝑔,𝑎(𝜏) the continuation accuracy on the fixed evaluation corpus for seed 𝑔under objective 𝑎
at optimizer step 𝜏. We estimate the average paired contrast and its difference between cohorts aŝ
Δ𝐺(𝑎, 𝑏; 𝜏) =
1
|𝐺| ∑
𝑔∈𝐺
[acc𝑔,𝑎(𝜏) −acc𝑔,𝑏(𝜏)],̂
Δ𝐺new −̂ Δ𝐺old.
(38)
Here 𝐺new and 𝐺old denote the replication and original seed cohorts. In eq. 38, conditioning on the fixed corpus gives each seed
one vote regardless of how many tokens, prompts or checkpoints were scored. At the fixed endpoint of 1,024 updates we compared
field training with ordinary training and with shuffled targets. We evaluated each primary contrast against all within-seed sign
assignments and applied Holm’s step-down adjustment across the primary tests at familywise level 0.05 [Holm, 1979]. The sign
reference assumes joint invariance to independent sign changes under its null [Winkler et al., 2014]. The deterministic seed list
and fixed corpus delimit that inference. The 95% percentile intervals over whole seed blocks are computed exactly Definition 2.
52

## Page 53

In the replication cohort the field-minus-ordinary accuracy difference was +4.91 percentage points. For the field-minus-ordinary
comparison 5 seeds improved, 1 tied and 1 worsened. The ordinary and shuffled sign references counted 72/128 and 74/128
assignments at least as extreme as observed. The Holm-adjusted sign references were 1.00 and 1.00. Field training reduced held-
out field discrepancy relative to ordinary and shuffled training in 7 and 7 replication seeds respectively, with mean differences
-0.808 and -0.626. These secondary outcomes measure the geometric objective explicitly imposed during training. The original
and replication estimates appear in tbl. 15 and fig. 26.
10.4.1
Where the trained chart meets the readout
Each of the 140 newly trained checkpoints supplies 3 residual-stream cuts at the decision position, giving 420 checkpoint-depth
observations. The trace spans the embedding through the final contextual block. At each cut we applied that checkpoint’s final
normalization and vocabulary head. On intermediate states this is a diagnostic lens. At the last cut it is the decoder’s actual
computation, and its held-out mean margin and field discrepancy were checked against the independent checkpoint reload. The
comparison uses the signed margin of the annotated continuation over the alternative sense of the same noun, for example shore
and lender.
At each checkpoint and depth we centered states on its 96 training decision positions and split the logit margin into an intercept,
the contribution of the 2 designated channels and the contribution of the complementary channels. Field training explicitly
constrains those fixed coordinate indices at the final block. The realized features and decoder weights still evolve with training.
We measured each model in its own frame and averaged scalar summaries over matched seeds. Comparing coordinate vectors
directly between independently initialized models would require a separate alignment assumption.
The mean field discrepancy to the class-specific targets was 1.045 at the embedding and 0.354 at the final block. At that block the
complementary channels reversed the chart-only pair preference in 40.4% of decisions tbl. 16. The former comparison measures
how the target geometry develops through depth. The latter measures what the terminal chart preserves of the vocabulary head.
The binary contrast uses a matched alternative for each noun. The earlier replication accuracy compares the correct continuation
against the entire vocabulary.
53

## Page 54

10.5
Replicating field training across seeds
Figure 26: A and B follow held-out accuracy and field discrepancy at 5 saved updates, averaging the 7 paired seeds of the
replication cohort. C gives individual seed differences in final accuracy for field training minus each comparator. Circles identify
5 original seeds and squares the replication cohort. D displays the mean and a 95% whole-seed percentile interval for each cohort
and the 12 seeds combined. Positive differences favor field training.
10.6
Swapping fibers between matched prompts after training
The trained decoder permits a controlled test of Definition 7. We froze 8 additional initialization and minibatch seeds before
fitting the 4 original objectives. The corpus and training conditions follow sec. 10.4. With fresh weights, which information
can we transplant from a different prompt at the decision site and still change the deployed vocabulary head?
Interchange
interventions pair naturally occurring donor and recipient activations and test the resulting network output [Geiger et al., 2021].
For each of the 64 held-out recipients, the opposite-sense donor shares its prompt family, noun and cue ordinal. The control
donor shares the recipient’s sense and uses the next cue in the same list, cycling at the end. The opposite-sense and control
donors therefore differ in cue ordinal as well as sense. The later pretrained protocol matches the alternative clue index between
the donor senses eq. 23. The trained-model result reported here is a test of this original donor policy. At each cut we edit the
unnormalized residual of the single decision token. All other positions keep their recipient states, so a subsequent attention block
can still read the recipient’s original context. The projector 𝑃selects the 2 native coordinates on which the field training loss
acts after final normalization. With 𝑟the recipient site and 𝑑the matched donor site, the interchange operator is
𝑇𝐹(𝑟, 𝑑) = 𝑃𝑟+ (𝐼𝑁−𝑃)𝑑,
𝑇𝐶(𝑟, 𝑑) = 𝑃𝑑+ (𝐼𝑁−𝑃)𝑟.
(39)
We replay the remaining blocks, normalization and readout after each edit in eq. 39. The primary outcome for a seed is its
mean final target-minus-foil margin under opposite-sense fiber transfer minus the same margin under same-sense fiber transfer.
A negative value means the opposing donor weakened the recipient’s preference relative to the control donor. A separate change
of winner compares the edited and unedited models. Repeated edits of one checkpoint share a seed and the same held-out cases.
Proposition 16 (Terminal full-donor identity). If every operation after the edited cut acts separately at each position,
replacing the full decision-site residual with a matched donor’s residual yields the donor’s entire vocabulary-logit vector at that
54

## Page 55

position.
After the last block, the trained decoder applies the same deterministic normalization and aﬀine vocabulary head to each position.
Evaluating that composition at the donor residual proves Proposition 16. Across 160 checkpoints, the maximum absolute error
for this identity was 0.0 logits. The identity edit also gave a maximum error of 0.0. At the embedding cut, the paired donors
and recipients have identical decision tokens and positions. Their initial decision-site vectors therefore coincide. The maximum
observed vocabulary-logit error at this cut was 0.
For 8 of 8 seeds the opposite-sense fiber transfer gave a lower target margin than the same-sense control at all 2 contextualized
cuts. The paired interval over whole seeds is computed exactly Definition 2. Holm adjustment covers the 3 registered cut tests
under the within-seed sign-symmetry reference [Holm, 1979, Winkler et al., 2014]. The terminal flip rate in tbl. 17 localizes
a functional difference to this intervention on the trained coordinate complement. Its dimensionality, donor displacement and
semantic content all differ from the chart swap. A comparison of flip rates alone cannot assign the effect to semantic content per
coordinate.
The intervention profiles in fig. 27 show how donor effects vary across training updates and recipient sites.
The measured baseline and the opposite-donor fiber, chart and full swaps form a complete factorial design. If 𝑔𝑎𝑏is the final
target-minus-foil margin with chart source 𝑎and fiber source 𝑏(recipient or donor), their descriptive interaction is
𝜂(𝑟, 𝑑) = 𝑔𝑑𝑑−𝑔𝑑𝑟−𝑔𝑟𝑑+ 𝑔𝑟𝑟.
(40)
At the terminal cut, Proposition 16 makes the downstream map positionwise. Reversing a donor pair exchanges the chart and
fiber source labels and reverses the target-minus-foil orientation. Thus the two reciprocal interactions in eq. 40 sum to zero even
for a nonlinear normalization and head. The mean signed terminal interaction was 0.000 nats. Taking absolute values before
averaging gave 0.036 nats, with an individual maximum of 0.269. At earlier cuts, later attention can still read each original
prompt, so this cancellation need not hold. These post hoc factorial summaries reuse the measured edits and carry no additional
primary test.
The 32 fits of the interchange cohort reproduce the advantage over ordinary training. The advantage over shuffled training is
positive on average, but its interval includes zero. At the endpoint, the field-minus-reference difference in whole-vocabulary
held-out accuracy was +24.80 percentage points against ordinary training (paired 95% interval [+11.72, +37.30], Holm-adjusted
sign reference 0.0469), and +5.66 points against shuffled training ([-4.30, +17.77], Holm-adjusted sign reference 0.4922). The 2
prespecified accuracy comparisons have their own multiplicity adjustment. Independent reloads reproduced 320 train and held-
out evaluations. Across 2 complete suﬀix executions, the arrays of 11,182,080 vocabulary logits matched exactly. A separate
implementation inserted each edit into the model’s ordinary forward call with a hook and compared 11,182,080 final logits
with maximum discrepancy 0. The training and intervention contrasts condition on the fixed corpus, word-token vocabulary,
optimization schedule and donor policy.
55

## Page 56

10.7
Transporting a fiber between matched senses
Figure 27: A and B track mean absolute logit shifts and preference reversals for the displayed donor transfers in field-trained
decoders from 8 matched seeds at the last saved update. C follows the signed final-margin change from an opposite-sense fiber
donor through training at 3 recipient sites. D contrasts opposite- and same-sense fiber donors, using whole-seed 95% percentile
intervals. Negative values indicate a smaller intended-token margin for opposite-sense donors.
10.8
Paired training cohorts
The pretrained decoders above hold model weights fixed as language varies. We repeated the small-decoder experiment with 10
additional initializations, holding the training and evaluation corpus fixed as weights vary. The study crossed each seed with the
registered training arms (ordinary, field, classifier, shuffled). Within each seed all arms shared initial parameters and minibatch
schedules. Reloading all 200 checkpoints from 40 fits reproduced 400 train and held-out evaluations. A seed contributes one
endpoint difference on the common 64 evaluation prompts.
In the new cohort, a geometrically trained chart improved held-out field discrepancy for 10 seeds against ordinary training
and 10 against shuffled targets. For the 2 registered accuracy outcomes the mean field-minus-reference differences were +24.53
and +13.28 percentage points, with Holm-adjusted sign references of 0.0039 and 0.0391. The comparison includes each new seed
regardless of which arm won. The cohort means and paired intervals in tbl. 18 show how the difference varies across initializations.
The individual seed differences appear in fig. 28.
Proposition 17 (Exact paired sign counts on a common test set). Let 𝑑𝑗be the integer difference in correct-answer
counts of the 𝑗th seed for two arms evaluated on the same number of cases. With 𝑛0(0) = 1 and zeros elsewhere, the recursion
below counts every sign assignment producing total 𝑦, including repeated totals.
𝑛𝑗(𝑦) = 𝑛𝑗−1(𝑦−𝑑𝑗) + 𝑛𝑗−1(𝑦+ 𝑑𝑗).
(41)
Each assignment to the first 𝑗−1 seeds has precisely two extensions, which proves Proposition 17 by induction. A zero difference
doubles its multiplicity. Summing both tails at or beyond the observed absolute total gives the exact sign reference conditional
on sign symmetry. Integer arithmetic eliminates floating-point tie ambiguity. The coeﬀicient table accounts for 1,073,741,824
assignments in the pooled series.
Across all 30 seeds the ordinary and shuffled comparisons averaged +18.65 and +7.14 percentage points with one vote per seed.
Deleting each complete cohort in turn gave +15.70 to +22.83 and +4.06 to +8.29 points. These ranges describe the influence of
56

## Page 57

the collected seed batches. All batches reused the same test corpus. Inference across lexical materials requires a material-level
design. The crossed experiment varies authored clues and formats explicitly [Clark, 1973].
10.9
How seed cohorts change the estimated accuracy gain
Figure 28: A and B share an accuracy-gain scale. Dots are paired seed differences in percentage points, diamonds cohort means
and black segments 95% whole-seed percentile intervals. C omits each cohort in turn. Dashed lines mark the pooled means across
30 seeds. D conditions on the 10 new seeds and changes the held-out format. Small marks show each paired seed difference and
large diamonds their mean. Every seed was evaluated on the same 64 prompts.
10.10
Does fitting the field also improve the answer?
A smaller discrepancy between a learned state distribution and the target field can accompany a gain, a tie, or a loss in held-out
answer accuracy. We registered 8 previously unused training seeds and fitted the same objectives on the original synthetic corpus.
Within a seed, all arms share their initialization and example schedule. Each of the 32 fits contributes held-out measurements at
the registered checkpoints. We reopened 160 saved checkpoints and reproduced their training and test evaluations. This design
varies initialization and minibatch order across seeds while holding corpus and architecture fixed. Varying those other sources
of uncertainty would require another sampling design [Bouthillier et al., 2021].
At update 1024, the field objective changed accuracy by +18.36 percentage points relative to ordinary training and +9.38 points
relative to shuffled field labels on the 64 held-out examples. Against shuffled labels, 6 of 8 seeds had lower field discrepancy and
3 had both lower field discrepancy and strictly higher accuracy. This joint count compares geometry and prediction within the
same trained pair. Repeated checkpoints and prompt endings do not add independent training seeds.
The exact seed-level percentile interval estimates variation in the paired mean on this corpus Definition 2. The sign reference
conditions on the magnitudes of the paired count differences and assumes sign symmetry under the null.
We adjusted the
prespecified confirmation-cohort accuracy comparisons together using Holm’s procedure [Holm, 1979]. Their adjusted values
were 0.0156 and 0.0625, respectively. Pooling the historic and prospective cohorts with equal seed weights gave +7.61 percentage
points against shuffled labels across 38 distinct seeds tbl. 22.
10.11
Accuracy across the training budget
An endpoint accuracy comparison answers what a model achieved by the last saved update. A training-budget comparison gives
weight to earlier behavior as well. We registered 10 new seeds, the budget cohort, fitted 40 decoders to the same fixed corpus,
57

## Page 58

and independently reloaded 200 checkpoints. The recorded updates were 0, 32, 128, 512, 1,024. Each paired arm used the same
initial weights, minibatch schedule, and 64 held examples within its seed. This design follows the repeated-measure principle of
first defining a meaningful within-unit summary and then analyzing those summaries across independent units [Matthews et al.,
1990].
Definition 17 (Gain averaged over the update budget). Let 𝛿𝑖𝑗be a paired difference in the fraction of held examples
answered correctly by seed 𝑖at update 𝜏𝑗, for saved updates 𝜏0 < ⋯< 𝜏𝑛.
The normalized integral of its piecewise-linear
interpolant is
Γ𝑖=
∑
𝑛
𝑗=1(𝜏𝑗−𝜏𝑗−1)(𝛿𝑖,𝑗−1 + 𝛿𝑖𝑗)
2(𝜏𝑛−𝜏0)
.
(42)
A long gap between checkpoints contributes proportionally more weight than a short gap. The estimand averages the stipulated
interpolant over the registered update interval. It does not measure unobserved fluctuations between saved states. The sign
reference flips each seed’s entire paired trajectory together.
The percentile interval likewise resamples whole seeds.
Holm
adjustment covers the prespecified reference objectives.
Relative to ordinary and shuffled-label training, respectively, the field objective changed update-averaged accuracy by +13.21 and
+11.24 percentage points. The corresponding endpoint gains were +22.97 and +14.38 points. The adjusted sign-reference values
were 0.0547 and 0.0547. tbl. 27 includes the historical endpoint synthesis over 48 seeds. Only the budget cohort contributes to
the registered update-budget comparisons.
10.12
Does the training advantage travel to new grammar frames?
The previous cohort repeatedly evaluated the same held prompts.
This leaves open whether the field objective helped the
decoder learn the distinction between senses or merely helped on the selected test forms. We wrote 8 additional grammar frames
that recombine tokens already available to the model. Every frame appears with every original sense and lexical cue. English
constructions vary where the word and its disambiguating clue appear. Python constructions change dictionary nesting, equality
order, or the argument name in a definition. The registered training corpus stays fixed. The new panel contains 128 examples
and the legacy panel 64. The transfer question concerns syntactic recombination conditional on familiar cues.
Definition 18 (Paired change of a training advantage). Let Γlegacy
𝑖𝑟
and Γnew
𝑖𝑟
denote the normalized update-integral in
eq. 42 for field minus reference objective 𝑟within seed 𝑖, evaluated on the legacy and the new panel. Over the set 𝐺of matched
seeds, the mean change across materials is
𝑇𝑟=
∑𝑖∈𝐺(Γnew
𝑖𝑟
−Γlegacy
𝑖𝑟
)
|𝐺|
.
(43)
We fitted 40 small decoders from the 10 paired seeds of a new grammar-transfer cohort. Every saved state was evaluated on
both panels. A correct choice requires the intended continuation to win among all 52 vocabulary entries. The ordinary and
shuffled-label arms supply the registered references. Reopening 200 checkpoints and grouping the decision prefixes into batches
of exactly equal length reproduced all 38,400 winners. The largest absolute discrepancy in the target-versus-best-other margin
was 0.000011 nats.
On the new materials, the field objective raised budget-averaged accuracy by +11.52 percentage points against ordinary training
and +8.05 against shuffled labels. Relative to the same seeds on the legacy panel, the gains changed by +5.66 and +5.97 points,
respectively. The adjusted whole-seed sign probabilities were 0.1602 and 0.1602. The estimates are compatible with a field
advantage on the new grammar frames. Evidence that the advantage itself increased across panels is less decisive. Conditioning
on each grammar genre and omitting each new family in turn makes the material dependence directly inspectable fig. 29, tbls. 30,
31.
58

## Page 59

10.13
How field training transfers to new grammar
Figure 29: A and C trace full-vocabulary accuracy for field minus reference training on legacy and recombined frames. B and D
pair the corresponding budget-integrated gains within each of 10 seeds. Open squares mark legacy and circles mark new material.
E gives the gain for each family in percentage points. A heavy line separates the panels and fine lines separate the genres. The
material shift integrates over the same checkpoint spacing in each panel.
10.14
How much weight should the field receive during training?
An auxiliary field can improve prediction because its labels carry information or because an extra loss changes optimization.
Measuring only the gain over ordinary language modeling conflates these mechanisms. We trained on the fixed grammar corpus
with coeﬀicients 0.125, 0.5, 2. At each coeﬀicient we trained a decoder with correct field labels and another with labels shuffled
within the minibatch. A common ordinary decoder supplied the baseline for each seed. The 10 seeds of the weight cohort, distinct
from those of the grammar-transfer cohort in sec. 10.12, generated 70 training runs. The optimizer, initialization, minibatches
and update budget were paired. All checkpoints were scored on the same 64 legacy and 128 new grammar examples.
Definition 19 (Label-specific benefit at a training coeﬀicient). For seed 𝑖, coeﬀicient 𝜆and a fixed prompt panel, let Γ𝑖(𝜆)
denote the update-integrated accuracy with correct labels minus that with shuffled labels on that panel, using the interpolation
in eq. 42. For adjacent tested coeﬀicients 𝜆< 𝜆′, the paired change in that benefit is
ΔΓ(𝜆, 𝜆′) =
∑𝑖∈𝐺[Γ𝑖(𝜆′) −Γ𝑖(𝜆)]
|𝐺|
,
(44)
where 𝐺is the set of matched seeds. This difference tests the effect of increasing the strength assigned to correct geometry beyond
changes attributable to a shuffled objective at the same strength. Its interpretation is conditional on the specified geometry,
optimizer and prompt frames.
On the new panel, the label-specific accuracy gains were +1.62, +3.21, +7.50 percentage points in ascending coeﬀicient order.
The adjacent changes were +1.59 (-1.53 to +4.43) and +4.29 (-1.48 to +10.63) percentage points, with whole-seed percentile
intervals in parentheses and Holm-adjusted sign references 0.492 and 0.492, respectively. Both intervals include the null. The
legacy gains followed a different sequence, +6.19, -0.39, +6.57 percentage points. The observations support reporting the full
coeﬀicient curve by panel. They leave the choice of an optimal coeﬀicient unresolved. fig. 30, tbls. 36, 37
59

## Page 60

10.15
How auxiliary loss strength changes held accuracy
Figure 30: A shows update-integrated changes in held accuracy against the shared ordinary arm. Solid circles use true target
labels and dashed squares use shuffled labels.
Colors distinguish the held panels.
B subtracts the shuffled curve from the
true-label curve at the same coeﬀicient, with paired seed percentile intervals. C shows each seed’s change in that benefit under
adjacent coeﬀicients for the new grammar frames, with means and percentile intervals beneath the observations. D measures the
average terminal training-field discrepancy against the true targets in every arm.
10.16
Which ingredients of the field objective matter?
Field training supervises where states fall, and through the kernel it also weighs how they are spread. Two controls separate the
location from the rest of the objective. The fixed-center arm replaces the field loss with the squared distance of each chart state
from its class center, at the same loss weight. The arrangement arms keep the field loss and reassign the classes to the corners
of the target square. The assignments fall into three classes under the symmetries of the square, distinguished by which pairs of
classes lie on a diagonal, and we ran one representative of each. Every arm reused the decoder, corpus, optimizer, initial tensors
and minibatch stream of the archived arms for all 48 seeds of the earlier cohorts. The study was registered before training tbl. 42.
Rerunning the registered field arm reproduced the archived endpoint count of correct answers for 48 of 48 seeds, which confirms
the match to the archived arms. At update 1,024, the fixed-center arm scored -7.16 percentage points relative to field training,
with an exact interval Definition 2 from -11.65 to -2.51, and +12.34 points relative to ordinary training, from +7.03 to +17.45.
Attraction to a location accounts for a large part of the gain over ordinary training on this corpus, and the field loss adds to
it. The two losses differ in profile as well as in target: the kernel term’s pull on a state is bounded, while the squared distance
pulls harder the farther a state lies. In the 40 of these seeds whose archived evaluations record class spreads, the field arm’s
training-family classes had a mean standard deviation of 0.092 per axis and at most 0.131 in any seed, well inside the target of
0.35 Proposition 15. The addition is therefore not attributed to matching the target distribution. The alternative arrangements
differed from the registered one by +3.12 points, [-1.69, +7.88], and +0.16 points, [-5.31, +5.63]. Neither interval excludes zero
fig. 23, tbls. 49, 50.
These seeds share the corpus and the held-out cases of the earlier cohorts, so they add no new lexical material. A learned
classifier restricted to the chart coordinates adds parameters and changes the initial random stream, so it is tested separately
below.
A further arm tests a supervised bottleneck with no target geometry. A linear classifier of the class label read only the chart
60

## Page 61

coordinates and was trained jointly with the language-model loss at the registered weight.
Its weights were drawn from a
separate generator after the registered decoder was initialized, so every registered tensor started from the archived values. It
was registered after the controls above had been inspected. The arm reached 66.44% held accuracy, -17.61 points relative to
field training, [-23.60, -11.30], and +1.89 points relative to ordinary training, [-1.86, +5.63]. Its own classifier labeled 73.63% of
held states correctly from the chart coordinates. Making the classes linearly separable on the chart did not by itself improve the
continuation, whereas pulling states toward fixed centers did tbl. 54.
A last arm removes the self-pairs from the field loss. Its within-class term averages the kernel over distinct pairs of each minibatch
class only, a U-statistic, so the within-class term enters its gradient at full weight Proposition 15. It was registered after the
controls above and the contraction of the field arm’s training-family classes had been inspected. The registered field arm was
rerun beside it so that both recorded the class spread on the training split. Both arms started from the registered tensors and
read the registered minibatch stream for all 48 seeds, and the rerun field arm reproduced every archived endpoint count. At
update 1,024, the training-family classes of the arm without self-pairs had a mean standard deviation of 0.347 per axis, from
0.297 to 0.400 across seeds, against 0.091 for the registered arm and a target of 0.35. Its spread was the larger in 48 of 48 seeds.
The self-pairs therefore account for the contraction. Held-out accuracy was 79.49%. That is -4.56 points relative to the registered
field arm, from -8.33 to -0.68, +14.94 points relative to ordinary training, from +10.12 to +19.63, and +2.60 points relative to
the fixed-center arm, from -2.51 to +7.58 tbl. 55. A field loss that matched the target spread on training families kept most of
the gain over ordinary training. It lost part of the registered field arm’s advantage over a fixed center, so that part came with
the contraction the self-pairs allow.
10.17
A loss weight chosen in advance on a validation grammar
The field-weight study compared three coeﬀicients on a fixed pair of grammar panels and reported the comparison without
choosing a weight sec. 10.14. Here that study’s held grammar panel serves as a validation set. The registered rule takes the
sampled weight with the largest update-integrated true-minus-shuffled advantage on it. The advantages were +1.62 at 0.125,
+3.21 at 0.5, +7.50 at 2.0, in percentage points by weight, so the rule fixed the weight at 2. We then authored eight new frames
from the closed training vocabulary, four in English and four in Python, giving 128 test cases with the legacy cues. New cue
words were not possible without changing the vocabulary. Ordinary, field and shuffled arms were trained from 10 previously
unused seeds with matched initialization and minibatches, and the new frames were scored once.
On the new frames, field training exceeded shuffled-label training by +5.50 percentage points averaged over training, with an
exact interval from +2.72 to +8.39. The difference was positive in 9 of 10 seeds, with a sign reference of 0.0059. Against ordinary
training the advantage was +11.30 points, from +6.50 to +15.54. Both intervals follow Definition 2 and appear in tbl. 60. At
the last update the field-minus-shuffled difference was +6.17 points. This is the one training comparison in the paper whose
weight was fixed before its test data existed. The test frames reuse the training vocabulary and cues, so they test new syntax
rather than new lexical material.
11
What the experiments identify
For the synthetic path, all parameters of the observation are available. The density is invariant to reversing time. The signed
current distinguishes the direction of this path. In the Qwen3-0.6B experiment, the model gives access to a more stringent check.
We compared the sum of the chart contribution, the signed fiber residual, and the training intercept with the decoder log-odds.
This equality tests an observation model. Choosing a different token pair changes the direction being measured, even with the
same hidden states and the same chart.
The bank experiment illustrates the difference between a decodable feature and a prediction the decoder favors.
A nearest-
centroid classifier fitted on the training families correctly labels 16 of 16 held-out target occurrences. The measured decoder
options, taken at the later decision cue, jointly receive an average probability mass of 0.0010. The anchor map and cue scores
consequently concern different features of each passage. Deploying that finding as evidence that the model usually answers the
question correctly would require measuring the full set of acceptable responses. The choice of reading position matters as much
as the choice of projection.
The training intervention asks a different question. Fixing target densities and adding a differentiable field loss gives the optimizer
a direct way to arrange displayed states. The original field-minus-ordinary difference in held-out field discrepancy was -0.661.
Shuffled-target supervision changed endpoint continuation accuracy by +13.75 percentage points relative to ordinary training.
To isolate alignment from other effects of auxiliary regularization, we compare the aligned and shuffled objectives directly. The
original cohort gave a paired accuracy interval of [-11.88, 12.19] percentage points. The 4-cohort replication in tbl. 18 measures
how much this comparison varies with initialization on the common corpus.
The checkpoint comparisons sample the same
prompts and fixed readout axes throughout training, following the longitudinal logic of checkpoint studies [Biderman et al.,
2023]. A new model family or a new corpus would require new evidence. Matched controls on the archived seeds separate the
ingredients of the objective. Pulling states toward fixed class centers recovers much of the gain, the field loss adds to it without
reproducing the target spread on training families, the assignment of classes to corners shows no clear effect, and a classifier
restricted to the chart coordinates gives no gain over ordinary training sec. 10.16.
In the editing intervention, the persistent file is the channel through which the first action enters the next context. Comparing
readouts under deterministic replay checks the observation procedure.
Separate physical copies of each fixture supply the
61

## Page 62

counterfactual file states. Their source and prompt hashes link the two decisions. Historical source alone supplies neither the
alternative edit nor its consequences. In ecological models of niche construction, an organism’s action changes environmental
conditions that influence subsequent selection [Laland et al., 1999]. The experiment here instantiates the action–environment–
observation loop. Its two-decision horizon measures conditional behavior in a frozen decoder. Selection, inheritance, and weight
adaptation would each require a different intervention. Perdomo and colleagues formalize a related feedback between a predictor
and the distribution on which it is evaluated [Perdomo et al., 2020].
A donor experiment gives behavioral content to a displacement that the map conceals.
Amnesic probing removes linearly
decodable information about an annotated property from a representation and measures the resulting change in a model’s
behavior [Elazar et al., 2021].
LEACE [Belrose et al., 2023b] supplies a supervised linear-erasure baseline with an explicit
distortion criterion. A principal-component complement can retain several kinds of prompt information, so a donor substitution
there does not by itself establish selective removal of sense. Our matched test asks a different counterfactual question. It fixes
the receiver’s chart coordinate and substitutes the discarded cue component from one of two observed donors. Both donors
share the receiver’s format and option order. They differ in sense while using the same alternative clue index. The equal-length
comparison holds the size of the two displacements fixed eq. 23. A change in final margin therefore establishes sensitivity to
these directions at this cue and depth. The edited vector combines a receiver and a donor, so its frequency under ordinary
prompting remains unknown. By Euclidean distance such hybrids lie near intact states tbl. 46. A comparison within one model
family adds a constraint on interpretation. In Qwen a base release and its post-trained successor kept similar lexical peaks and
displayed choices, yet responded differently to the same edit of the off-chart component sec. 9.18. The second family shows the
same direction of change in that response, although fewer of its nouns kept their peaks after post-training. Sensitivity to an edit
is a property of the checkpoint as trained and need not follow the geometry that a chart displays. Patching the whole state at
the anchor shifted the later margin, so the state at the word, and not only the state at the cue, reaches the decision in these
prompts; the patch does not separate chart from fiber at the anchor sec. 9.21.
This distinction determines how to use the atlas. To ask where a word’s senses separate, inspect the anchor distribution across
bandwidths and repeat the comparison after withholding clue and format. To ask whether the separation predicts an answer,
read the token contrast at the later cue and reverse the options within the same context. To ask whether the omitted state
can change that answer, compare paired interventions after the remaining decoder blocks have run. Ribeiro and colleagues
distinguish invariance tests, which preserve an expected label, from tests that specify a direction of change [Ribeiro et al., 2020].
Here a reversed answer list preserves the intended sense. An opposite-sense donor supplies a proposed direction for a margin
change that can be tested against a same-sense donor. The matched outcomes in fig. 12 put these measurements on the same
words. Their disagreement identifies precisely which step from a plotted cluster to a behavioral claim needs further evidence.
12
Scope, limits and access
12.1
What the measurements support
The comparisons rest on choices that a reader should be able to vary. A chart is fitted under a Euclidean metric on the stated
coordinates, and a whitening or a reparameterization of the model changes the relative weight of directions. A peak is a property
of a projection, a bandwidth and a set of materials. The projected and planar rules gave different outcomes on identical anchor
states. In the cells that passed only the projected rule the plane held several maxima within one labeled sense, but the rules
also differ in their prominence, matching and curvature criteria, so the difference is not assigned to dimension alone tbl. 35. A
fixed-frame deletion tests dependence on the evaluation material while holding the fitted axes constant. Refitting the axes on
calibration subsets is a separate test, run for the component battery alone tbl. 47.
An intervention has a causal effect on the frozen computation that was run. The label attached to a donor indexes naturally
varying text and state, so a donor contrast measures sensitivity to that bundle at that site. A cue edit shows sensitivity at a
downstream position. Patching the lexical site itself, with clue position and length controlled, shows that the anchor state does
contribute to the later margin sec. 9.21. Equal displacement length does not guarantee equal endpoint norm or equal plausibility
of the hybrid state.
The evidence covers small sets of selected English nouns with single-token answer words, at most 8 in any one battery; 2 published
small checkpoints that differ in training stage as well as architecture, together with a base or instruction-tuned counterpart of
each; and authored prompt families. Re-evaluating a fixed prompt panel with new training seeds extends the evidence about
training variability and leaves generalization across lexical materials open. Comparisons of a base release with its post-trained
successor were run in two model families on two batteries sec. 9.18.
Independently authored or corpus-sampled uses and a
further model family would test these boundaries. They are outside the scope of this edition and are left to a later version. The
measurements are internal to the decoders: the authored materials assign each sense, and every outcome is a property of hidden
states or token scores. The study makes no comparison with human judgments of meaning, and its conclusions do not depend
on such a comparison. Whether the separations and margins follow the graded relatedness that people report for the same uses
is a separate empirical question [Haber and Poesio, 2021, Trott and Bergen, 2021].
The study index separates analyses fixed before their data from retrospective analyses, following the distinction that preregis-
tration is meant to preserve [Nosek et al., 2018], tbl. 42. Pooled endpoints across cohorts are secondary syntheses and carry no
confirmatory weight.
62

## Page 63

12.2
Code, data and materials
This edition describes release 0.20.0 of the analysis package. The release holds the installable wheel, the print, Word and offline
web editions, the interactive atlas, the compact study records under evidence/, the designs and registrations under data/, and
the scripts that rebuild each table and figure from those records. The repository and its release assets are private at the time of
writing. No public archive or persistent identifier has been assigned, and access is by request to the author. The code carries the
MIT License. The checkpoints are public at the pinned revisions of Qwen/Qwen3-0.6B and HuggingFaceTB/SmolLM2-135M given
in sec. 7. Full activations and training checkpoints are stored outside the repository. Software citation practice asks a paper to
cite the exact release that produced each result [Smith et al., 2016]. A versioned software reference should replace this paragraph
once an identifier exists.
Three levels of checking are kept distinct. The compact verifier recomputes summaries from the archived records. Independent
audits reimplement selected reductions from raw logits. Replaying inference needs the pinned snapshots. It was repeated for
the component battery, where both published checkpoints reproduced their archived records sec. 9.20.
The crossed answer-
vocabulary battery was replayed with the same result. The remaining batteries were not replayed. The cross-study counts in
the abstract are regenerated by scripts/claim_ledger.py and the shared seed intervals by scripts/seed_intervals.py, each
with a comparison mode against its archived record.
13
Mathematical appendix
The population example and the frame constructions here are positive controls with known answers. They support the measure-
ment model without entering any empirical count.
13.1
Why a peak disappears
Consider two equally weighted univariate Gaussians, both with variance 𝜎2, whose centers are −𝑎and +𝑎. Convolution with a
Gaussian of bandwidth ℓgives the same two centers and variance 𝜎2
ℓ= 𝜎2 + ℓ2. Writing 𝒩(𝑥; 𝜇, 𝜎2
ℓ) for the Gaussian density
with mean 𝜇and that variance gives
𝑝ℓ(𝑥) = 1
2𝒩(𝑥; 𝑎, 𝜎2
ℓ) + 1
2𝒩(𝑥; −𝑎, 𝜎2
ℓ) = exp[−(𝑥2 + 𝑎2)/(2𝜎2
ℓ)]
√
2𝜋𝜎ℓ
cosh(𝑎𝑥/𝜎2
ℓ).
(45)
At a stationary point the log derivative vanishes. Its fixed-point equation and the center curvature are
𝑥= 𝑎tanh(𝑎𝑥/𝜎2
ℓ),
𝑝″
ℓ(0) = 𝑝ℓ(0)𝑎2 −𝜎2
ℓ
𝜎4
ℓ
.
(46)
On the positive half-line the right-hand side of eq. 46 is increasing and strictly concave for 𝑎> 0, with initial slope 𝑎2/𝜎2
ℓand
finite asymptote 𝑎. Thus there are two distinct maxima exactly when 2𝑎> 2
√
𝜎2 + ℓ2. At equality there is one flat-topped
maximum at zero. For a Gaussian kernel density estimate (KDE) this boundary describes the expected estimator under this
population. Finite samples add fluctuations. Unequal masses move the critical separation and the maxima generally move away
from the component means. This equal-variance, equal-weight boundary is a special case of classical results on the modes of a
mixture of normal distributions [Behboodian, 1970]. Ray and Lindsay characterize critical points of broader Gaussian mixtures,
and Silverman treats bandwidth as a parameter governing empirical modality [Ray and Lindsay, 2005, Silverman, 1981].
A fitted density with parameters 𝜃, a reported point, and a counted mode answer three different questions. For observations 𝑥𝑖
and an estimated densitŷ 𝑝they can be written̂
𝜃∈arg max
𝜃
𝑛
∑
𝑖=1
log 𝑝𝜃(𝑥𝑖),̂
𝑥∈arg max
𝑥̂
𝑝(𝑥),
ℳ(̂𝑝) = {𝑥∶𝑥is a strict local maximum of̂ 𝑝}.
(47)
Reporting one global maximizer in eq. 47 discards the other modes by construction. Estimating a single Gaussian can absorb
multiple source populations into one wide component.
A bandwidth can merge modes even with unlimited data, as eq. 46
illustrates. With finite samples a rare component of mass 𝑤can be absent entirely with probability (1 −𝑤)𝑛under independent
draws. Finally, a two-component likelihood can converge to a stationary solution determined by initialization. In fixed-variance
Gaussian expectation–maximization (EM), equal means produce equal-shaped conditional densities. Both updated means then
equal the sample mean at every iteration. This invariant subspace provides an exact diagnostic initialization. The synthetic
fit also runs asymmetric starts and retains the best attained training likelihood. Jin and colleagues exhibit poor local optima
even for some well-separated mixtures with at least three components [Jin et al., 2016]. Our two-component coincident-start
control tests a specific invariant initialization. The common known variance prevents a component from concentrating on a single
observation; the fit still carries no proof of global optimality [Dempster et al., 1977].
The phase study treats the maxima of the underlying generating density as targets. A recovered sample must have the same
number of interior peaks, each with absolute prominence at least 0.005, and an order-preserving match within 0.6𝜎.
Both
63

## Page 64

requirements matter. An over-rough estimate can place small extra maxima near isolated samples; a broad fit can give plausible
validation likelihood while omitting a real mode. The eq. 46 boundary applies to the symmetric population slice. Other slices
use numerical maxima of the exact unequal-weight density. Pointwise binomial intervals describe replicate uncertainty in a fixed
cell; bandwidths share the same sampled observations.
At right-component mass 0.06, separation 5 standard deviations and kernel bandwidth 0.5 standard deviations, we generated 64
independent samples per size. The recovery denominator includes missing and extra modes. The location diagnostic conditions
on the subset with the correct count tbl. 2. Its recovery rates carry pointwise Wilson score intervals [Wilson, 1927]. Missing every
member of the rare component is a different event from failing to detect a mode whose members are present. At the smallest
sample size of 64, the probability of drawing no member is 0.019, while 29 of 64 samples recovered both modes. Most failures at
that size therefore occurred with rare-component members in the sample.
The recovery maps and rare-mode fits in fig. 31 show how sampling, bandwidth and initialization affect the recovered maxima.
13.2
When a rare mode survives
Figure 31: A–C give the fraction of 32 synthetic samples of 256 points, drawn from known mixtures, that recovered the population
peak count and locations within 0.6 standard deviations. The white dashed curve in A is the equal-mass smoothing boundary.
D and E reuse one sample with a 6% minor component. Narrow and broad kernel fits use widths 0.5 and 1.8. Likelihood fits
compare coincident initialization with the best of 12 starts. In F each contour is a fixed fraction of its own density maximum
and crosses locate the generating centers.
13.3
Frames, transport and a compatibility test
For a two-coordinate fiber use 𝑧𝑖at vertex 𝑖and an orthogonal transport 𝑈𝑖𝑗from vertex 𝑖to vertex 𝑗. Changing frames by
independent rotations 𝑂𝑖, 𝑂𝑗∈𝑆𝑂(2) transforms each local fiber and edge residual as
𝑧′
𝑖= 𝑂𝑖𝑧𝑖,
𝑈′
𝑖𝑗= 𝑂𝑗𝑈𝑖𝑗𝑂⊤
𝑖,
𝑧′
𝑗−𝑈′
𝑖𝑗𝑧′
𝑖= 𝑂𝑗(𝑧𝑗−𝑈𝑖𝑗𝑧𝑖).
(48)
The Euclidean residual norm survives the change of coordinates. Rotating a whole plot once tests only a single shared frame;
eq. 48 permits a different rotation at each vertex. In the smooth charted model 𝑈𝑖𝑗may discretize a chosen connection. The data
pipeline must define or estimate those maps before making claims about transport in an empirical model. Here the synthetic
example supplies the maps and checks covariance directly. Vector diffusion maps give an example in which local frame alignments
64

## Page 65

enter a data-dependent connection [Singer and Wu, 2012]. The aﬀine fibers of a single global projection are parallel translates
of its kernel, so independently chosen local frames are extra structure that an empirical pipeline would have to estimate. Gauge-
equivariant constructions likewise require an explicit group action and transformation law for the observables [Cohen et al.,
2019].
A cellular sheaf on a graph assigns a vector space to each vertex and edge, and a linear restriction map from each incident vertex
to its edge. A proposed family of local coordinates 𝑠= (𝑠𝑖) is globally compatible exactly when its oriented coboundary vanishes
on every edge. The energy below collects the squared discrepancies [Curry, 2014, Hansen and Ghrist, 2019].
(𝛿𝑠)𝑒∶𝑖→𝑗= 𝑅𝑗𝑒𝑠𝑗−𝑅𝑖𝑒𝑠𝑖,
ℰ(𝑠) = ∑
𝑒
‖(𝛿𝑠)𝑒‖2,
𝑠∈ker 𝛿⟺ℰ(𝑠) = 0.
(49)
For a triangle, choose vertex frames 𝑂𝑖and edge frames 𝐻𝑒with restrictions 𝑅𝑖𝑒= 𝐻𝑒𝑂⊤
𝑖. A shared physical vector 𝑏defines
local sections 𝑠𝑖= 𝑂𝑖𝑏. Multiplying out eq. 49 gives 𝐻𝑒𝑏−𝐻𝑒𝑏= 0 on every edge. A local perturbation at one vertex generates
equal-norm discrepancies on its two incident edges and zero on the opposite edge. Edge-frame rotations preserve all discrepancy
norms. This example specifies each stalk, map and gluing condition. Inferring such objects from a language model would require
independently justified overlapping observations and mappings between them.
For the synthetic lift we also reconstructed each physical fiber coordinate from its rotated representation and co-rotated a unit
linear readout. Across all 361 states, the largest reconstruction error was 2.22 × 10−16 and the largest scalar-readout error was
2.22 × 10−16. A frame-dependent change in the plotted coordinate can therefore coexist with agreement in a specified prediction.
The synthetic frame and projection controls appear together in fig. 32, including the overlap residuals after a local perturbation.
13.3.1
Which coordinate changes preserve a peak?
A rigid change of basis inside an orthogonal chart leaves its ambient projector unchanged. Reflecting a one-dimensional axis
reverses the ordering of the sense medians and of the peak locations together. A general change of coordinate also changes the
local unit of length. For a strictly increasing differentiable map 𝑦= 𝑔(𝑥) with 𝑔′(𝑥) > 0, the density of the same observations in
the new coordinate is
𝑝𝑌(𝑔(𝑥)) = 𝑝𝑋(𝑥)
𝑔′(𝑥) .
(50)
Take a standard normal coordinate and choose its own cumulative distribution as 𝑔. The change of variables in eq. 50 gives
a constant density throughout the open unit interval. Every observation retains its rank, while the original central maximum
disappears. For an aﬀine rescaling 𝑦= 𝑎𝑥+ 𝑐with 𝑎≠0, Gaussian smoothing commutes with the change if the bandwidth is
also multiplied by |𝑎|. The resulting density rescales by 1/|𝑎|. This preserves relative prominence, and it explains why we express
bandwidth in calibration standard deviations. Each layer uses its own calibrated coordinates. A comparison of peak counts
between layers consequently measures recurrence under the declared chart construction. Tracking a single density feature in a
common coordinate system would require an alignment between those charts.
The same issue arises when comparing models. For an invertible matrix 𝑇, replacing 𝑥by 𝑇𝑥and a readout vector 𝑤by 𝑇−⊤𝑤
preserves every dot product 𝑤⊤𝑥. A nonorthogonal 𝑇can nevertheless change distances and which principal component explains
the most variance. Roeder and colleagues derived linear identifiability under conditions on the model family and the diversity of
its outputs [Roeder et al., 2021]. Nielsen and colleagues bounded a representational dissimilarity by a distance built from model
logit differences [Nielsen et al., 2026]. Comparing a few selected token pairs over a fixed prompt panel supplies neither the full
output comparison nor the rank conditions for such a result. SEMWEFT therefore compares the recurrence of an operational
peak criterion across checkpoints. It fits each model’s chart in its own residual space.
65

## Page 66

13.4
Which geometric measurements survive a frame change
Figure 32: A and B follow the same synthetic hidden vector in two rotating coordinate frames. Its first component changes, but
its length agrees at each time. C gives the mismatch norm on each overlap after one local assignment is perturbed. D projects
600 held-out synthetic 4-coordinate examples onto training principal axes 1 and 3. Each marker shape is a class.
14
Worked applications: changing the code that a model subsequently reads
A model can change its future input without updating a weight. A code patch supplies a concrete intermediate object that can
be applied, withheld, or replayed before the next decision. In ecological niche construction, organisms modify environmental
conditions that may affect later selection [Laland et al., 1999]. Here the short causal chain is directly executable. A selected edit
changes a regular Python file, a fresh model call reads its checked contents, and a second edit determines whether the resulting
function passes a fixed contract. Performative prediction studies feedback between deployed decisions and later data distributions
[Perdomo et al., 2020]. Our intervention holds one model and one decision policy fixed while changing the file delivered to it.
14.1
A two-decision intervention
The 12 short Python functions compute 𝑓(𝑛) = 𝑎𝑛+ 𝛽. Visible input/output examples specify a target bias 𝛽⋆. At the first
decision the model chooses from authored source patches with signed bias changes of -1 and +1, using greedy next-token scores
for a bounded letter menu. We branch each case after recording this one common first choice. The apply arm uses the selected
patch, the suppress arm retains the initial file, and the scripted arms apply the prespecified changes. A replay independently
reconstructs the apply-arm prompt and scores it a second time.
Each fixture begins as an authored Python file in a new run directory. Each arm receives its own physical copy. Apply and
replay independently edit their copies, the suppress arm keeps the original bytes, and the scripted arms write their assigned
changes. We reread each file, check its exact authored form, and include those bytes in the second prompt. The second decision
receives fresh context containing the current file, the same examples, and the same ordered 5-action menu within a case. Token
counts matched across branches in 12 of 12 fixtures. Each action changes 𝛽by an integer from −2 through 2, yielding exactly
one available repair in 60 of 60 fixture–arm combinations. Menu order rotates across cases. We write the second edit, reread
the terminal file, verify its bytes, and execute the resulting authored function on 4 withheld inputs, −4, 1, 3, 7, and count success
66

## Page 67

only when every output matches the same target across arms. The model selects a prewritten action. Its raw text never enters
the interpreter.
Definition 20 (Paired action contrast). For each fixture, let 𝑦𝑖be the terminal action that would repair the applied state
and 𝑦′
𝑖the next entry in that menu, wrapping cyclically. Score that same ordered token pair in both the apply and suppress
arms.
Δ𝑖= log 𝑝(𝑦𝑖∣apply𝑖)
𝑝(𝑦′
𝑖∣apply𝑖) −log 𝑝(𝑦𝑖∣suppress𝑖)
𝑝(𝑦′
𝑖∣suppress𝑖).
(51)
Using Definition 20 avoids silently changing the outcome definition between the two terms of eq. 51. Separately, each arm’s
executable contract measures success against its own current file. The mean contrast was +0.044 nats. A Monte Carlo percentile
bootstrap with 5,000 resamples of the 12 paired fixtures, rather than the exact interval of Definition 2, gave a descriptive interval
of [−0.026, 0.126]. These fixtures share an arithmetic form. That interval summarizes sensitivity to their composition and carries
no population calibration for software projects.
1 of 12 greedy follow-up actions changed between apply and suppress. For the function named update, the target was 3𝑛+ 3 and
the initial file computed 3𝑛+ 4. The selected first patch changed the bias by +1. At the next decision the suppress arm selected
a bias change of +1 and the apply arm selected 0. The final programs computed 3𝑛+ 5 and 3𝑛+ 5, respectively. The withheld
contract outcomes were fail and fail. The maximum difference in replayed terminal option logits was 0. Across 12 initial files
and 60 branch files, the recorded observations from disk-backed and in-memory execution matched. The retained intermediate
and terminal files have individual SHA-256 identities. A changed choice and a repaired program are distinct endpoints. The
counts in tbl. 4 quantify the latter separately.
14.2
A history with actual code revisions
We next followed the public discover_projects function in docxology/template.
The immutable endpoints are commits
444e607e and ad0157b9. We selected every first-parent integration between them that changed infrastructure/project/disc
overy.py, in integration order, and extracted the exact top-level function without importing it. First-parent integrations form
a single observable history. Branching, merging and repository practice affect what that history preserves, so the unit here is an
observed integration event [Bird et al., 2009]. Anchors chosen for persistence across later revisions also condition the trajectory
on survival. From April 13, 2026 through November 10, 2026 (Pacific time), 12 module changes contained 7 distinct function
texts. 5 transitions repeated the previous function exactly. The private research bundle records each full commit and parent,
path blob ID, function SHA-256, and deduplicated text with upstream attribution. Starting source ⋅Ending source
The complete function used 523 to 859 Qwen3-0.6B tokens. All 12 snapshots shared 163 vocabulary IDs. A vocabulary intersection
cannot distinguish repeated occurrences of the same word. We therefore located contiguous 8-ID sequences that occurred exactly
once in each snapshot. Of 221 candidate sequences, a greedy pass in the first snapshot’s order selected 29 non-overlapping contexts
that preserved their order throughout. We fit a 2-coordinate PCA chart to the 29 final-token states from the first snapshot and
then held it fixed. Anchor existence was selected retrospectively across all revisions, so this panel describes surviving contexts.
The earliest revision supplies its geometry. When an implementation tail changes beyond those shared anchors, a separately
appended identical readout cue observes the complete function.
At the selected integration on May 28, the token IDs at the definition and loop readouts were 2390 and 2390, respectively.
Relative to the preceding integration, their 1,024-dimensional hidden states moved by 13.76 and 12.94 in Euclidean distance.
The common terminal readout moved 41.17, including a displayed displacement of 3.68 and an orthogonal displacement of 41.00.
These are perpendicular components, so their squares add. The early fixed-prefix readout had a maximum step distance of
0. Reprocessing an identical function independently gave a maximum absolute state-coordinate error of 0. Selected upstream
integration
A commit orders observations. Establishing improvement requires an external criterion, and attributing a patch requires in-
dependent authorship evidence.
With fixed model weights and tokenizer, these historical movements describe differences in
the model’s reading of publicly observed source.
The paired intervention has genuine alternate next states.
Keeping those
observations distinct makes it possible to use a real repository as a longitudinal example without attributing its history to the
experimental model. fig. 33 shows the paired edit outcomes alongside the historical readout and anchor distances.
67

## Page 68

14.3
Edited environments and historical code
Figure 33: A pairs the suppressed and applied first edit on each of 12 fixtures. The fixed-target log-odds use nats. B is the
fraction of fixtures solved under each edit policy, including 2 scripted controls and replay. C and D track Euclidean hidden-state
distance from the preceding observed revision at 4 named readouts and 29 shared anchors across 12 first-parent revisions. The
first revision is compared with itself.
15
Supplementary material
The tables collect definitions and measured outcomes for use alongside the article.
• Ontology and units (sec. 15.1)
• Sampling, map support and file edits (sec. 15.2)
• Pretrained model measurements (sec. 15.3)
• Training objectives and paired seeds (sec. 15.4)
• Crossed vocabulary and intervention estimates (sec. 15.5)
• Fiber doses, peak replication and training confirmation (sec. 15.6)
• Crossed materials, continuous dose intervals and training budgets (sec. 15.7)
• Fresh-context edits and planar sensitivity (sec. 15.8)
• Training transfer across grammar frames (sec. 15.9)
• Natural chart and fiber interventions (sec. 15.10)
• Planar density modes and their occupied basins (sec. 15.11)
• Auxiliary field strength and grammar accuracy (sec. 15.12)
• Measured terminal normalization (sec. 15.13)
• Measurement sites and study index (sec. 15.14)
• Training stage, raw-state checks and training controls (sec. 15.15)
15.1
Ontology and units
A hidden state has a token position, a model layer and a sampling unit. The clock can instead index a training update, an
edit decision or a code revision. The final column specifies the operation that gives each symbol its meaning. Bandwidths and
68

## Page 69

distances along a fitted axis are in units of that axis’s reference standard deviation, the coordinate standard deviation of the
sample that fitted it. Studies that fitted their charts on training states report training SD, and studies that fitted them on a
separate calibration split report calibration SD.
Table 1: Notation, units and measurement sites. Logit differences use natural logarithms (nats). Coordinates belong to the
fitted frame named in each experiment.
Symbol
Object
Domain or units
Operational meaning
ℎ, 𝑥
Hidden state and head input
Raw residual vector; the
same state after the final
normalization
One vector per observed
prefix; 𝑥is what the
vocabulary head reads
𝑉, 𝑃, 𝑏,̄ ℎ
Display frame, its projector,
point and center
Orthonormal columns 𝑉with
projector 𝑃= 𝑉𝑉⊤;
coordinates in model units; a
subscript on 𝑃names rank,
cut or fixed frame
Center on the training mean̄
ℎ, then project
𝐹𝑏
Aﬀine fiber
Inverse image of a fixed
display point
A residual specifies a
particular hidden lift within
the fiber
𝜌ℓ(𝑢)
Occupation density
Probability per unit length or
area
Normalized kernel estimate
at bandwidth ℓ
𝑠ℓ(𝑢)
Semantic intensity
Natural log-odds
Kernel average of a named
continuation contrast
𝐽ℓ(𝑢)
Directed current
Displacement per unit time
and chart volume
Kernel-weighted segment
displacement divided by total
duration
𝑎, 𝜎, ℓ
Mixture scale
Coordinates of the calibrated
field
Half the component
separation, within-component
SD, kernel SD
𝑂𝑖
Frame change
Orthogonal matrix on patch 𝑖
Change both coordinates and
readout coeﬀicients
𝑅𝑖𝑒
Restriction
Linear map into an overlap
space
Compare two incident
patches in a common stalk
𝛿𝑠
Gluing residual
Difference of restricted
measurements
Zero for a compatible
assignment
𝑡
Prefix position
Token index in a fixed input
Teacher-forced prefix with
exact token ID
𝜏
Training time
Completed optimizer updates
Same held-out probes at each
checkpoint
𝑗
Edit decision
Step in a prospective fixture
Current file, chosen patch,
updated file
𝑐
Historical revision
First-parent integration event
Frozen function source and
persistent token spans
𝜈𝑋
𝑑, 𝜈𝑤
𝑑
State variance and readout
alignment
Dimensionless fractions
Training-state energy and
squared readout norm
preserved by the same
projector
𝑅2
𝑑
Held-out coeﬀicient of
determination
Dimensionless, at most one
Evaluate the fixed chart
prediction against measured
decoder contrasts on held-out
cues
𝑑𝑔
Paired block difference
Natural units of the endpoint
Subtract the reference arm
within the same seed, family
or fixture
𝑛eff,F(𝑢)
Local family support
Effective number of prompt
families
Inverse concentration of the
normalized kernel mass
across families at a chart
location
ℎ𝑖𝑡𝑘
Residual state
Prompt × prefix ×
completed block
Embedding at depth zero,
residual output after
subsequent blocks
69

## Page 70

Symbol
Object
Domain or units
Operational meaning
norm, 𝑥𝑖𝑡𝑘
Final normalization and lens
state
Original normalized decoder
coordinates
Apply the same learned final
normalization at every
observed residual cut
𝐴, 𝐹
Chart score and fiber term
Pairwise log-odds in nats
Signed displayed estimate
including the intercept, and
its complementary
contribution
𝛽
Pair bias difference
Nats
Subtract the two
vocabulary-head biases of the
scored token pair
𝑃∗, 𝑀(𝑃∗)
Fixed frame and visible
motion
Orthogonal projector and
dimensionless fraction
Compare successive
normalized states in one
terminal training frame
𝑅𝑘,𝑐(ℓ)
Peak survival
Binary decision for a layer,
contrast and bandwidth
Require two sense-matched
prominent maxima before
and after every family
deletion
𝐼(𝒮), 𝑅ℱ𝒞
Peak detection and deletion
sensitivity
Binary decision and
dimensionless fraction,
undefined on a constant
calibration chart
Check a retained anchor
sample, then count the
fraction of format–clue
deletions that pass
𝐺, 𝑔, 𝑎
Block set, block and arm
Whole prompt families or
paired seeds
Delete or resample whole
blocks; keep each
initialization and minibatch
schedule together when
comparing objectives
𝐼𝑚𝑐(𝐺′, ℓ), 𝑅𝑐(ℓ)
Single-model and joint peak
criteria
Binary outcome on matched
family sets
Test each map within its own
frame and preserve the
pairing of model observations
𝐻𝑘[ℎ←𝑟]
Residual-row replacement
Sequence state at a
completed block
Change the cue row while
retaining the other positions
𝐿𝑚,𝑘, 𝛿𝐹
𝑖𝑚𝑘
Downstream score and
intervention effect
Final logit difference in nats
Run the remaining decoder
from the intact and edited
states̄
𝑎𝑚𝑔
Integrated absolute effect
Nats (average over the
dimensionless normalized
depth span)
Trapezoidal depth average
for one model and one
prompt family
𝑇𝐹, 𝑇𝐶
Matched donor operators
Edited raw cue residual
Exchange the fiber or the
chart between a donor and a
recipient
𝑏−, 𝑏+
Matched sense coordinates
One coordinate per sense on
the frozen training axis
Pair by prompt format and
clue index before
marginalizing
𝐷𝑖𝐵
Matched donor specificity
Final intended-token logit
difference in nats
Compare opposite and same
donor senses from one
alternative clue under the
same component transfer
𝑞
Paired fiber displacement
length
Euclidean norm in model
residual units
Scale both donor
displacements to the shorter
observed length
𝑛𝑗(𝑦)
Sign-assignment multiplicity
Integer count indexed by
signed total and number of
seeds
Propagate each assignment
to both signs of the next
paired count difference
𝐷𝑎𝑏
Displayed and scored margin
Final
intended-minus-alternative
logit, nats
Show pair a and score pair b
with word, sense, prefix and
sense order fixed
𝑆𝑖𝑗, 𝑊𝑖𝑗
Display and readout
contributions
Signed changes in margin,
nats
Average the two orders of
substitution from pair i to
pair j
𝜁𝑖𝑗
Display by readout
interaction
Difference of paired effects,
nats
Subtract the display effect at
the old scoring pair from that
at the new pair
70

## Page 71

Symbol
Object
Domain or units
Operational meaning
𝑛ℱ, 𝑛𝒞
Crossed material counts
Distinct formats and
within-word clue pairs
Average repeated sense and
answer conditions within
each cell
𝑈, 𝜂2
Multi-contrast readout and
omitted norm
Matrix of head-weight
differences and dimensionless
fraction
Find the best plane for the
vocabulary contrasts and
measure squared weight
norm outside it
𝜉, 𝑞
Dose and matched edit
length
Dimensionless fraction and
residual-state units
Multiply the common
available fiber length by the
dose in each donor direction
𝐷𝑖𝑗(𝜉), 𝐸𝑖𝑗(𝜉)
Paired contrast and chord
departure
Logit difference or
interpolation residual in nats
Keep recipient, alternate clue,
display, sense and cue fixed
across doses
𝑔, 𝜖
RMS gain and stabilizer
Learned featurewise gain and
stabilizer in squared-state
units
Apply the checkpoint’s final
normalizer before reading the
target vocabulary rows
𝜇𝑓𝑐, Δℱ×𝒞
Material cell mean and
interaction
Units of the selected outcome
Cross the format source with
the clue source on the same
calibrated chart
𝒲, |𝒲|
Disagreement interval and its
length
Unit-dose coordinate and
dimensionless fraction
Find where the strict token
winners differ between paired
donor arms
Γ𝑖
Mean gain over the optimizer
budget
Held-out accuracy fraction
Integrate paired checkpoint
differences linearly over the
saved update spacinḡ
𝐼ℓ(Θ)
Incidence of sense-matched
modes across viewing
directions
Fraction of sampled
unoriented lines
Project the calibrated planar
observations on each line and
count passing peak decisions
𝐷𝑎
𝑟,𝑘
Final margin difference
between paired donor arms
Nats
Run the same receiver suﬀix
for opposite-sense and
same-sense cue interventions
Θ
Grid of lexical viewing
directions
Angles in the whitened plane
The sensitivity grid offsets
each line from its primary
angle
𝑇𝑟
Change in field advantage
across evaluation panels
Difference of held-out
accuracy fractions
Subtract the legacy gain
from the new gain within
each seed, then average the
update-integrated contrasts
𝛾𝑗
Reciprocal terminal RMS at
intervention corner 𝑗
Inverse residual-stream units
Compute from the native
input norm and the
checkpoint normalization
constant̃
𝑚𝑗
Effective token-head
numerator
Nats times residual-stream
units
Multiply the observed token
margin by the measured
RMS denominator
Δ𝑚
Chart–fiber interaction
Natural-log odds (nats)
Whole donor minus chart
only minus fiber only plus
receiver, within a matched
donor
ℒ, 𝜅
Field loss and its kernel
Field discrepancy;
unit-diagonal Gaussian kernel
Average over classes the
discrepancy between the
empirical and target chart
distributions
𝜆
Auxiliary field weight
Loss conversion coeﬀicient
Scale the field discrepancy
before adding it to the token
loss
15.2
Sampling, map support and file edits
Independent draws supply the sampling units for the synthetic field. For the language-model field, several observed prefixes can
come from the same prompt family. The file-edit comparison instead follows each fixture through its counterfactual branches.
71

## Page 72

Table 2: Joint recovery of both population modes across 64 independent samples at each size. The rare component has mass
0.06 and separation 5 within-component standard deviations. At bandwidth 0.5, recovery requires the correct peak count and
both locations within 0.6 standard deviations of their population targets. The Wilson score interval is pointwise for each fixed
simulation setting. The median location error uses only samples with the correct peak count and takes the larger of their two
location errors.
Sample size
Both modes recovered
Pointwise Wilson inter
val
Correct count
Median larger location
error (SD)
64
29/64
0.34–0.57
46
0.40
128
45/64
0.58–0.80
59
0.38
256
44/64
0.57–0.79
58
0.35
512
56/64
0.77–0.94
59
0.22
1024
61/64
0.87–0.98
63
0.16
Table 3: Held-out Qwen3-0.6B prefix support on a planar grid of 81 cells per axis. Area weights each grid cell equally. In-domain
mass weights it by estimated density. The last column gives the density-weighted root-mean-square change in local intensity, in
nats, after deleting one whole prompt family at a time. The support rule uses eq. 6.
Bandwidth (training SD)
Supported area
Supported in-domain mass
Family-deletion RMS (nats)
0.14
6.1%
75.3%
0.468
0.28
13.0%
89.5%
0.401
0.56
24.5%
95.4%
0.323
Table 4: Executable contract success after the second edit, by the branch taken at the first decision. Each arm starts from the
same fixtures and uses the same frozen decoder. A fixture passes only if every withheld test input gives the target result. The
denominator counts complete fixtures in that branch.
Branch at decision one
Contracts passed at decision two
Complete fixtures
Apply the selected edit
2
12
Suppress the selected edit
3
12
Scripted increment
1
12
Scripted decrement
3
12
Independent replay of apply
2
12
15.3
Pretrained model measurements
The anchor map measures geometry at the ambiguous word. A later cue supplies the scores for the two named continuation
tokens. The Qwen depth study, the paired-decoder study and the crossed lexical panels each use their own held-out prompts
and training frames.
Table 5: Qwen terminal decision cues on held-out prompt families. Full and chart columns count correct pair preferences. The
chart uses 2 principal directions fitted on training families. The signed score is the logit for the first listed token minus the logit
for the second. The fiber RMS gives the typical magnitude of the complementary score in nats.
Anchor
Two continuation
tokens
Full correct
Chart correct
Held-out 𝑅2
Fiber RMS (nats)
bank
finance /
geography
29/32
32/32
0.882
1.13
bat
animal / sport
31/32
28/32
0.820
1.09
crane
bird / machine
27/32
31/32
0.871
1.05
pitch
music / baseball
32/32
31/32
0.874
1.25
72

## Page 73

Table 6: Terminal anchor peaks and cue interventions in Qwen and SmolLM2, in that order. The bootstrap column gives the
fraction of paired whole-family resamples passing the joint peak rule. Shift is the mean absolute change in the final pairwise logit
difference, in nats, after removing the cue fiber. Parentheses count changed preferences among held-out prompts for that word.
Anchor
Cohort
Peak counts at 0.7
SD
Joint bootstrap at
0.35 SD
Qwen shift (flips)
SmolLM2 shift
(flips)
Bank
repeat
2 / 2
100.00%
1.39 (0/24)
0.77 (1/24)
Bat
repeat
1 / 2
89.40%
1.38 (12/24)
0.99 (9/24)
Crane
repeat
2 / 2
100.00%
0.91 (3/24)
1.11 (6/24)
Pitch
repeat
2 / 1
100.00%
0.74 (0/24)
0.81 (2/24)
Bass
extension
2 / 1
99.46%
1.35 (3/24)
0.38 (3/24)
Mouse
extension
2 / 2
100.00%
1.18 (5/24)
0.71 (3/24)
Table 7: Mean absolute change in the final token-pair logit difference, averaged over normalized depth with the trapezoidal rule.
All estimates are in nats. The last column gives the range of the paired fiber-minus-norm-control mean after omitting each
held-out family in turn.
Decoder
Fiber
Chart
Norm control
Fiber minus norm
control
Delete-one range
Qwen3-0.6B
0.484
0.441
0.328
+0.155
+0.146 to +0.172
SmolLM2-135M
0.253
0.195
0.168
+0.085
+0.078 to +0.093
Table 8: Terminal peak recovery and answer-order sensitivity by format and clue split. Robust counts give the words that pass
the registered peak and deletion rule within each decoder. Flip counts compare two orders of the same alternatives on identical
base texts. The fitted-format, fitted-clue cell reuses the calibration prompts.
Format / clue
Qwen passes
SmolLM2 passes
Qwen order flips
SmolLM2 order flips
Fitted / fitted
6/6
6/6
11/192
75/192
New / fitted
6/6
6/6
5/192
50/192
Fitted / new
6/6
6/6
12/192
78/192
New / new
5/6
6/6
8/192
62/192
Table 9: Change in final intended-token margin, in nats, for an opposite-sense donor relative to a same-sense donor. Negative
values indicate greater suppression by the opposite-sense donor. The last columns give the range of terminal means after deleting
one entire format or one clue index. The latter removes that clue wherever it occurs as receiver or donor.
Decoder
Component
Midpoint (nats)
Terminal (nats)
Delete one family
Delete one clue
Qwen3-0.6B
Natural fiber
-0.020
-1.227
-1.359 to -1.052
-1.367 to -1.115
Qwen3-0.6B
Equal-length fiber
-0.011
-1.062
-1.173 to -0.923
-1.192 to -0.963
Qwen3-0.6B
Chart
-0.004
-3.637
-3.859 to -3.330
-3.699 to -3.522
Qwen3-0.6B
Whole state
-0.026
-4.864
-5.216 to -4.379
-5.055 to -4.693
SmolLM2-135M
Natural fiber
+0.013
-0.095
-0.197 to +0.046
-0.119 to -0.072
SmolLM2-135M
Equal-length fiber
+0.013
-0.066
-0.156 to +0.056
-0.077 to -0.055
SmolLM2-135M
Chart
-0.011
-1.775
-1.841 to -1.675
-1.809 to -1.746
SmolLM2-135M
Whole state
+0.002
-1.872
-2.040 to -1.630
-1.930 to -1.838
The original lexical crossing evaluated 6 anchors. For bat in its joint format and clue holdout, reversing the displayed continuations
changed 4 of 32 preferences in Qwen and 18 of 32 in SmolLM2. On these same recipients, the terminal equal-length fiber estimate
for opposite-sense minus same-sense donors was -0.616 and +0.030 nats, respectively. tbls. 8, 10
Table 10: Terminal anchor modes and donor specificity on the same doubly held-out prompts in Qwen and SmolLM2, in that
order. The last two columns give the mean opposite-minus-same donor change in the recipient’s intended-token margin, in nats.
The mode count uses the ambiguous anchor token. The transfer acts on the later answer cue.
Anchor
Modes
Natural fiber
Equal-length fiber
Bank
2 / 2
-1.12 / +0.08
-0.98 / +0.07
Bat
1 / 2
-0.67 / +0.01
-0.62 / +0.03
73

## Page 74

Anchor
Modes
Natural fiber
Equal-length fiber
Crane
2 / 2
-0.93 / +0.06
-0.78 / +0.05
Pitch
2 / 2
-1.39 / -0.68
-1.20 / -0.54
Bass
2 / 2
-1.26 / +0.04
-1.12 / +0.06
Mouse
2 / 2
-1.98 / -0.09
-1.68 / -0.07
Table 11: Doubly held-out results for the new continuation pairs. The terminal mean paired gap and its crossed format-by-clue
bootstrap interval use calibration standard deviations. Cuts give the uninterrupted run of sense-associated two-mode detections
ending at the final block, before deletion tests. Flips count base prompts whose preferred continuation changed after exchanging
the options. Correct counts each option ordering separately.
Checkpoint
Anchor
Gap [95%
interval]
Cuts
Order flips
Correct
Qwen
seal
2.08 [1.76, 2.34]
4–28
5/32
37/64
Qwen
spring
1.81 [1.69, 1.91]
1–28
4/32
56/64
SmolLM2
seal
1.83 [1.58, 2.09]
5–30
0/32
32/64
SmolLM2
spring
1.91 [1.76, 2.05]
5–30
16/32
46/64
Table 12: Terminal peak results for the repeated words. “Full” applies the two-sense mode rule to the intact held-out panel.
“Single” gives passing format and clue omissions over all single omissions. “Joint” gives passing format–clue omissions over all
joint omissions. Each width uses that study’s calibration scale. Fresh families and clues have different identities from their
predecessors.
Decoder
Word
Width (SD)
Prior full
Prior joint
Fresh full
Fresh single
Fresh joint
Qwen
seal
0.35
yes
16/16
yes
8/8
16/16
Qwen
seal
0.70
yes
16/16
yes
8/8
12/16
Qwen
bat
0.35
no
8/16
yes
8/8
16/16
Qwen
bat
0.70
no
0/16
no
0/8
0/16
SmolLM2
seal
0.35
yes
16/16
yes
8/8
16/16
SmolLM2
seal
0.70
yes
15/16
yes
4/8
8/16
SmolLM2
bat
0.35
yes
16/16
yes
8/8
16/16
SmolLM2
bat
0.70
yes
8/16
no
0/8
2/16
Table 13: Equal-length fiber transfer. At each native cut the entry is the mean final intended-minus-alternative margin under
opposite-sense transfer minus that under same-sense transfer, in nats. The last column counts terminal opposite-sense transfers
that change the intact preference, one observation per recipient and alternative donor clue.
Decoder
Word
Embedding
1/4 depth
1/2 depth
3/4 depth
Terminal
Flips
Qwen
seal
0.000
-0.012
-0.022
-1.359
-0.417
18/192
Qwen
bat
0.000
-0.024
-0.117
-0.536
-0.089
20/192
SmolLM2
seal
0.000
-0.015
+0.015
+0.183
+0.184
10/192
SmolLM2
bat
0.000
-0.006
+0.027
-0.423
-0.298
10/192
15.4
Training objectives and paired seeds
Each seed identifies the decoders that began with matching weights and minibatch schedules. Accuracy differences pair the
objectives within that seed. All 4 cohorts share the evaluation corpus.
Table 14: Mean held-out outcomes over 5 paired training seeds at update 1,024. Field discrepancy is the class-averaged squared
maximum mean discrepancy. Continuation accuracy scores the intended token at the decision site. Next-token negative log
likelihood averages nats over every non-padding token.
Training objective
Held-out field discrepancy
Held-out continuation accuracy
Held-out next-token NLL
Ordinary next-token
1.1250
65.6%
2.4380
Classifier auxiliary
1.1114
73.4%
2.3936
Shuffled field
0.7803
79.4%
2.3815
Class-aligned field
0.4644
81.9%
2.4549
74

## Page 75

Table 15: Field-minus-reference difference in held-out continuation accuracy at the endpoint, in percentage points. Each seed
supplies a difference against its paired reference arm. Intervals resample complete replication seeds. The pooled column weights
all 12 seeds equally. The replication cohort supplies the primary replication tests.
Accuracy contrast at
the endpoint
Original mean (pp)
Replication mean
(pp)
Replication paired interval
(pp)
Pooled mean (pp)
Field minus ordinary
+16.25
+4.91
[−10.94, +18.75]
+9.64
Field minus shuffled
+2.50
+3.35
[−7.14, +12.28]
+2.99
Table 16: Mean geometry and readout measurements over 7 field models of the replication cohort at the final update. Each
model contributes 64 held-out decisions at each residual cut. Removing the fiber retains the training intercept and the native
chart term.
Residual-stream cut
Held-out field discrepancy
Fiber RMS (nats)
Pair preferences reversed by
dropping the fiber (%)
Embedding
1.045
0.971
28.6
Block1
1.009
1.142
22.1
Block2
0.354
5.227
40.4
Table 17: Final predictions of field-trained models after 1,024 training updates.
Change gives the target-margin difference
between opposite- and same-sense fiber donors. Brackets give the percentile confidence interval across paired seeds. The last
columns count preference reversals relative to the intact recipient under an opposite-sense fiber or chart transfer.
Cut
Change (nats) [95%
CI]
Holm 𝑝
Fiber flips (%)
Chart flips (%)
Embedding
0.00 [0.00, 0.00]
1.0000
0.0
0.0
Block1
-0.97 [-1.33, -0.59]
0.0234
9.8
0.2
Block2
-5.79 [-7.86, -3.74]
0.0234
61.3
0.4
Table 18: Paired full-vocabulary accuracy differences for field training, in percentage points, at the final saved update. Each
interval resamples whole seeds within the named cohort. All 4 cohorts use the same objectives, architecture and evaluation
corpus.
Cohort
Seeds
Field minus ordinary (pp)
Field minus shuffled (pp)
Original
5
+16.25 [+3.75, +24.69]
+2.50 [−11.88, +12.19]
Replication
7
+4.91 [−10.94, +18.75]
+3.35 [−7.14, +12.28]
Interchange
8
+24.80 [+11.72, +37.30]
+5.66 [−4.30, +17.77]
Generalization
10
+24.53 [+15.31, +34.38]
+13.28 [+2.97, +22.97]
15.5
Crossed vocabulary and intervention estimates
Table 19: Each row uses the doubly held-out formats and clue pairs for one word. The first two outcome columns give the
terminal peak match at 0.35 calibration SD and the number of passing joint omissions. Intended wins count positive displayed-
pair margins across both senses, 4 vocabularies and both option orders. The final two columns give the mean opposite-minus-same
equal-length fiber effect in nats on the smaller intervention panel, at late and terminal cuts.
Decoder
Noun
Full peak
Joint passes
Intended wins
Late Δ
Final Δ
Qwen
seal
pass
16/16
171/256
+0.185
+0.747
Qwen
bat
pass
16/16
185/256
-0.613
-0.941
Qwen
bank
pass
16/16
205/256
-0.388
+0.018
Qwen
crane
pass
16/16
228/256
-1.268
+0.594
Qwen
mouse
pass
16/16
208/256
-1.164
-0.828
Qwen
spring
pass
16/16
214/256
+0.133
+0.264
Qwen
trunk
fail
0/16
174/256
+0.027
-2.230
Qwen
club
pass
12/16
189/256
-0.041
-1.395
SmolLM2
seal
pass
16/16
136/256
-0.293
+0.902
SmolLM2
bat
pass
16/16
153/256
-0.509
-0.107
75

## Page 76

Decoder
Noun
Full peak
Joint passes
Intended wins
Late Δ
Final Δ
SmolLM2
bank
pass
16/16
176/256
-0.330
-0.236
SmolLM2
crane
pass
16/16
171/256
-0.738
+0.320
SmolLM2
mouse
pass
12/16
175/256
-0.381
-0.292
SmolLM2
spring
pass
16/16
208/256
-0.358
+0.498
SmolLM2
trunk
fail
1/16
152/256
-0.144
-1.231
SmolLM2
club
pass
16/16
160/256
-0.501
-0.412
15.6
Fiber doses, peak replication and training confirmation
Table 20: Dose effects at the final answer cue. Full dose, joint omission ranges and departures are in nats. Full dose gives the
mean opposite-minus-same intended margin. Joint omissions drop a format and a clue from both recipient and donor roles. The
departure column takes the largest mean absolute individual departure over the sampled interior doses. Flips give strict opposite
signs between the arms at full dose, divided by all matched pairs.
Decoder
Word
Cut
Full dose
Joint range
Departure
Arm flips
SmolLM2
seal
15
-0.061
-0.079 to -0.046
0.003
6/144
SmolLM2
seal
23
-0.051
-0.117 to
+0.019
0.006
5/144
SmolLM2
seal
30
+0.572
+0.370 to
+0.788
0.004
16/144
SmolLM2
bat
15
-0.026
-0.039 to -0.004
0.002
1/144
SmolLM2
bat
23
-0.344
-0.517 to -0.161
0.008
6/144
SmolLM2
bat
30
-0.042
-0.371 to
+0.211
0.004
8/144
Qwen
seal
14
+0.123
+0.007 to
+0.335
0.045
9/144
Qwen
seal
21
+0.159
+0.066 to
+0.289
0.035
13/144
Qwen
seal
28
+0.184
-0.207 to
+0.604
0.011
22/144
Qwen
bat
14
-0.037
-0.131 to
+0.042
0.024
2/144
Qwen
bat
21
-0.667
-0.934 to -0.310
0.028
16/144
Qwen
bat
28
-1.658
-2.017 to -1.295
0.007
33/144
Table 21: Sense-matched terminal anchor peaks at the registered reference bandwidth. The joint columns give passing joint
format–clue omissions over the total within each study. The last column identifies the start of an uninterrupted run ending at
the terminal cut for the fresh full and deletion rule.
Decoder
Word
Earlier full
Earlier joint
Fresh full
Fresh joint
Run start
SmolLM2
seal
pass
16/16
fail
4/9
none
SmolLM2
bat
pass
16/16
pass
9/9
6
Qwen
seal
pass
16/16
fail
1/9
none
Qwen
bat
pass
16/16
pass
9/9
4
Table 22: Paired endpoint accuracy changes for the field objective relative to each reference. Positive values denote an accuracy
gain in percentage points. The percentile interval resamples whole training seeds. Both improved requires lower field discrepancy
and strictly higher accuracy in the same seed. The last column weights each fresh and historical seed equally.
Reference arm
Fresh gain (pp)
95% interval (pp)
Holm 𝑝
Both improved
Pooled gain (pp)
ordinary
+18.36
+12.89 to +24.02
0.0156
8/8
+18.59
shuffled
+9.38
+2.93 to +16.02
0.0625
3/8
+7.61
15.7
Crossed materials, continuous dose intervals and training budgets
76

## Page 77

Table 23: Terminal anchor decisions at 0.35 calibration SD. Origin codes give format then clue (E = earlier, L = later). Joint
passes are the passing and evaluated deletions. All omissions additionally requires the undeleted panel and the individual format
and clue deletions to pass. The gap is oriented on calibration prefixes.
Decoder
Word
Origins
Full peak
Joint passes
All omissions
Paired gap
(SD)
SmolLM2
seal
E/E
pass
9/9
yes
+1.90
SmolLM2
seal
E/L
pass
9/9
yes
+1.85
SmolLM2
seal
L/E
pass
7/9
no
+1.35
SmolLM2
seal
L/L
fail
4/9
no
+1.21
SmolLM2
bat
E/E
pass
9/9
yes
+1.86
SmolLM2
bat
E/L
pass
9/9
yes
+2.12
SmolLM2
bat
L/E
pass
9/9
yes
+1.83
SmolLM2
bat
L/L
pass
9/9
yes
+1.98
Qwen
seal
E/E
pass
9/9
yes
+1.85
Qwen
seal
E/L
pass
9/9
yes
+1.79
Qwen
seal
L/E
pass
7/9
no
+1.48
Qwen
seal
L/L
fail
4/9
no
+1.09
Qwen
bat
E/E
pass
9/9
yes
+1.82
Qwen
bat
E/L
pass
9/9
yes
+2.32
Qwen
bat
L/E
pass
8/9
no
+1.80
Qwen
bat
L/L
pass
9/9
yes
+2.19
Table 24: Final cue and terminal fiber intervention by material cell. Origin codes give format then clue (E = earlier, L = later).
The intended margin uses the displayed token pair. Raw and adjusted wins count correct choices before and after subtracting
the calibration token gap. On- and off-display fiber effects compare opposite- and same-sense donors using the displayed and
alternative token pairs, respectively. Margins and fiber effects are in nats.
Decoder
Word
Origins
Margin
Raw wins
Adj. wins
Fiber on
Fiber off
SmolLM2
seal
E/E
+0.330
80/144
96/144
-0.363
-1.709
SmolLM2
seal
E/L
+0.300
75/144
102/144
-0.236
-1.604
SmolLM2
seal
L/E
+0.171
81/144
85/144
-0.210
-1.602
SmolLM2
seal
L/L
+0.176
78/144
84/144
-0.105
-1.451
SmolLM2
bat
E/E
+0.680
92/144
108/144
+0.897
-0.645
SmolLM2
bat
E/L
+0.621
89/144
103/144
+0.996
-0.608
SmolLM2
bat
L/E
+0.411
82/144
87/144
+1.117
-0.592
SmolLM2
bat
L/L
+0.405
83/144
91/144
+1.177
-0.625
Qwen
seal
E/E
+0.393
78/144
88/144
-0.297
-1.904
Qwen
seal
E/L
+0.221
79/144
78/144
-0.129
-1.683
Qwen
seal
L/E
+0.231
78/144
80/144
-0.246
-1.885
Qwen
seal
L/L
-0.022
75/144
75/144
+0.188
-1.512
Qwen
bat
E/E
+0.521
79/144
90/144
-0.570
-2.348
Qwen
bat
E/L
+0.785
85/144
107/144
-0.903
-2.377
Qwen
bat
L/E
+0.413
80/144
90/144
-0.433
-2.337
Qwen
bat
L/L
+0.915
88/144
104/144
-1.119
-2.391
Table 25: Finite material-origin contrasts. Entries report the effect and, in parentheses, the minimum and maximum across
matched joint omissions. All values are in nats. Main effects average over the other origin. The interaction is the change in the
format effect when the clue source changes.
Decoder
Word
Outcome (nats)
Format
Clue
Interaction
SmolLM2
seal
Cue margin
-0.142 (-0.234,
-0.086)
-0.012 (-0.144,
+0.083)
+0.035 (-0.041,
+0.161)
SmolLM2
seal
Fiber effect
+0.142 (+0.057,
+0.283)
+0.116 (-0.111,
+0.378)
-0.022 (-0.220,
+0.102)
SmolLM2
bat
Cue margin
-0.243 (-0.421,
-0.125)
-0.032 (-0.306,
+0.215)
+0.054 (-0.046,
+0.213)
SmolLM2
bat
Fiber effect
+0.201 (+0.117,
+0.252)
+0.079 (-0.047,
+0.176)
-0.039 (-0.211,
+0.136)
77

## Page 78

Decoder
Word
Outcome (nats)
Format
Clue
Interaction
Qwen
seal
Cue margin
-0.202 (-0.331,
-0.081)
-0.212 (-0.374,
-0.056)
-0.081 (-0.297,
+0.049)
Qwen
seal
Fiber effect
+0.183 (-0.049,
+0.472)
+0.301 (+0.045,
+0.641)
+0.265 (-0.049,
+0.474)
Qwen
bat
Cue margin
+0.011 (-0.117,
+0.132)
+0.383 (+0.170,
+0.537)
+0.238 (-0.018,
+0.467)
Qwen
bat
Fiber effect
-0.039 (-0.221,
+0.153)
-0.510 (-0.826,
-0.283)
-0.353 (-0.672,
+0.049)
Table 26: Terminal intervals of strict donor-arm disagreement on the earlier graduated-dose material. The mean is expressed
as a percentage of the unit dose range. It divides total disagreement length by all matched unit paths, including those whose
disagreement length is zero. A missed interval has positive length and contains no sampled strict disagreement.
Decoder
Word
Matched paths
Positive length
Missed by grid
Mean disagreemen
t (% of dose)
SmolLM2
seal
144
27
7
5.09%
SmolLM2
bat
144
13
3
3.02%
Qwen
seal
144
33
7
7.44%
Qwen
bat
144
37
2
10.96%
Table 27: Accuracy gains in percentage points for the field objective relative to each reference. The budget mean accounts for
unequal update spacing. Its percentile interval resamples whole training seeds. Final gain uses the last checkpoint. Same sign
counts seeds with matching signs for budget and final gains, treating a tie as a separate sign category. Pooled gain combines
historical and fresh endpoints with equal seed weights.
Reference
Budget gain
Interval
Holm 𝑝
Final gain
Same sign
Pooled gain
ordinary
+13.21
+3.39 to
+21.20
0.0547
+22.97
10/10
+19.50
shuffled
+11.24
+3.37 to
+19.53
0.0547
+14.38
8/10
+9.02
15.8
Fresh-context edits and planar sensitivity
Table 28: Matched donor-arm results at each registered native cut. Margins in nats compare an opposite-sense donor against a
same-sense donor. Flip counts give strict winner disagreements over all matched cases. Whole-state edits use the observed donor
length. Fiber edits match the available lengths between arms.
Decoder
Noun
Cut
Fiber
Whole
Fiber flips
Whole flips
Qwen
bat
7
+0.012
+0.012
2/288
2/288
Qwen
bat
14
+0.074
+0.083
13/288
11/288
Qwen
bat
21
-1.165
-1.487
46/288
61/288
Qwen
bat
28
-3.353
-4.161
167/288
162/288
Qwen
seal
7
+0.014
+0.008
3/288
5/288
Qwen
seal
14
+0.049
+0.081
2/288
3/288
Qwen
seal
21
-0.555
-1.083
13/288
36/288
Qwen
seal
28
-1.004
-2.590
46/288
96/288
SmolLM2
bat
8
-0.018
-0.016
0/288
1/288
SmolLM2
bat
15
-0.031
-0.047
1/288
1/288
SmolLM2
bat
23
-0.069
-1.446
10/288
49/288
SmolLM2
bat
30
-0.612
-3.531
24/288
78/288
SmolLM2
seal
8
-0.006
-0.006
0/288
0/288
SmolLM2
seal
15
+0.060
+0.091
0/288
2/288
SmolLM2
seal
23
-0.112
-2.009
21/288
103/288
SmolLM2
seal
30
-0.295
-3.095
57/288
168/288
78

## Page 79

Table 29: Terminal angular sensitivity of the crossed-material study. Origin codes give format then clue (E = earlier, L =
later). Grid and shifted columns count passing directions out of 36. Energy uses Euclidean distances in the whitened chart, in
calibration SD units.
Decoder
Noun
Origins
Grid
Shifted
Energy
Qwen
seal
E/E
19
18
2.542
Qwen
seal
E/L
20
20
2.487
Qwen
seal
L/E
17
18
2.041
Qwen
seal
L/L
0
0
1.425
Qwen
bat
E/E
19
20
3.164
Qwen
bat
E/L
20
20
3.487
Qwen
bat
L/E
23
24
3.110
Qwen
bat
L/L
22
22
3.497
SmolLM2
seal
E/E
20
20
2.927
SmolLM2
seal
E/L
19
18
2.693
SmolLM2
seal
L/E
7
8
1.862
SmolLM2
seal
L/L
0
0
1.510
SmolLM2
bat
E/E
22
21
3.108
SmolLM2
bat
E/L
24
24
3.655
SmolLM2
bat
L/E
20
21
3.030
SmolLM2
bat
L/L
22
22
3.361
15.9
Training transfer across grammar frames
Table 30: Field-minus-reference accuracy gains in percentage points. Legacy and new gain integrate over the same training
updates. Change subtracts legacy from new within each seed. The percentile interval resamples entire paired seeds. The Holm
adjustment applies to the registered comparisons of the integrated change, and final change uses the last checkpoint.
Reference
Legacy gain
New gain
Change
Interval
Holm 𝑝
Final change
ordinary
+5.85
+11.52
+5.66
-1.46 to +11.90
0.1602
+11.95
shuffled
+2.08
+8.05
+5.97
+0.40 to
+11.45
0.1602
+6.88
Table 31: Field-minus-reference budget gains by genre in percentage points. The last column gives the range of new-minus-legacy
changes after leaving out each new family in turn while retaining the complete legacy panel.
Reference
English old
English new
Python old
Python new
Omit a family
ordinary
+9.50
+11.90
+2.21
+11.14
+3.43 to +7.83
shuffled
-0.13
+5.49
+4.30
+10.62
+4.16 to +7.10
15.10
Natural chart and fiber interventions
Table 32: Terminal lexical peak results on the newly written component-intervention battery at 0.35 calibration SD. Deletion
columns count passing panels over all tested omissions.
Decoder
Noun
Full
Format
Clue
Joint
Qwen
bat
Pass
4/4
4/4
16/16
Qwen
seal
Pass
4/4
4/4
16/16
SmolLM2
bat
Pass
4/4
4/4
16/16
SmolLM2
seal
Pass
4/4
4/4
16/16
79

## Page 80

Table 33: Opposite-sense minus same-sense donor contrasts in recipient-intended margin (nats). Chart and fiber use the sym-
metric order-averaged allocations. Whole uses the observed donor state. Mixed is the signed within-donor interaction contrast.
The range gives its extremes after jointly deleting a format and a clue from all roles.
Decoder
Noun
Cut
Chart
Fiber
Whole
Mixed
Omission ran
ge
Qwen
bat
7
+0.029
-0.036
-0.007
+0.001
-0.002 to
+0.005
Qwen
bat
14
-0.021
-0.123
-0.143
-0.006
-0.018 to
+0.013
Qwen
bat
21
-0.139
-1.406
-1.545
-0.031
-0.057 to
-0.003
Qwen
bat
28
+0.061
-1.219
-1.159
+0.001
-0.005 to
+0.007
Qwen
seal
7
+0.004
+0.000
+0.004
+0.001
-0.001 to
+0.003
Qwen
seal
14
+0.011
+0.006
+0.017
+0.001
-0.013 to
+0.020
Qwen
seal
21
-0.007
-0.582
-0.590
-0.057
-0.083 to
-0.020
Qwen
seal
28
-0.592
+0.131
-0.461
-0.004
-0.010 to
+0.002
SmolLM2
bat
8
+0.009
+0.012
+0.022
+0.000
+0.000 to
+0.001
SmolLM2
bat
15
+0.057
-0.002
+0.055
-0.002
-0.003 to
-0.000
SmolLM2
bat
23
-0.504
-0.403
-0.907
-0.011
-0.026 to
-0.002
SmolLM2
bat
30
-0.897
+0.979
+0.082
-0.001
-0.004 to
+0.002
SmolLM2
seal
8
-0.001
-0.005
-0.006
+0.000
-0.000 to
+0.000
SmolLM2
seal
15
+0.011
-0.020
-0.009
+0.002
-0.001 to
+0.004
SmolLM2
seal
23
-0.141
-0.328
-0.469
+0.004
-0.003 to
+0.014
SmolLM2
seal
30
-1.253
+1.592
+0.339
-0.004
-0.007 to
-0.002
15.11
Planar density modes and their occupied basins
Table 34: Terminal maxima across bandwidths 0.18, 0.35, 0.7, 1.1 in calibration SD, in ascending order. Origin codes give format
then clue (E = earlier, L = later). Basin counts at 0.35 SD give first-sense/second-sense prefix counts per maximum, ordered by
its coordinates. The last column counts joint format–clue omissions retaining a sense-matched pair among the remaining held
prefixes.
Decoder
Noun
Origins
Mode counts
Basin counts
Omissions
Qwen
seal
E/E
8, 4, 2, 1
0/3; 0/6; 3/0; 6/0
2/9
Qwen
seal
E/L
8, 3, 2, 1
0/2; 0/7; 9/0
3/9
Qwen
seal
L/E
6, 2, 1, 1
2/9; 7/0
7/9
Qwen
seal
L/L
4, 1, 1, 1
9/9
3/9
Qwen
bat
E/E
9, 4, 2, 1
0/8; 0/1; 8/0; 1/0
1/9
Qwen
bat
E/L
9, 4, 2, 2
0/4; 0/5; 4/0; 5/0
1/9
Qwen
bat
L/E
6, 2, 2, 1
0/9; 9/0
2/9
Qwen
bat
L/L
8, 2, 2, 2
0/9; 9/0
5/9
SmolLM2
seal
E/E
5, 2, 2, 1
0/9; 9/0
9/9
SmolLM2
seal
E/L
7, 2, 2, 1
0/9; 9/0
5/9
SmolLM2
seal
L/E
5, 2, 1, 1
0/9; 9/0
9/9
SmolLM2
seal
L/L
6, 1, 1, 1
9/9
2/9
SmolLM2
bat
E/E
5, 3, 2, 1
6/0; 3/0; 0/9
3/9
SmolLM2
bat
E/L
4, 3, 2, 1
6/0; 3/0; 0/9
3/9
SmolLM2
bat
L/E
6, 2, 2, 1
9/0; 0/9
7/9
80

## Page 81

Decoder
Noun
Origins
Mode counts
Basin counts
Omissions
SmolLM2
bat
L/L
6, 2, 2, 1
9/0; 0/9
8/9
Table 35: Full-sample outcomes of the projected and planar peak rules on identical terminal anchor states at 0.35 calibration SD.
Origin codes give format then clue (E = earlier, L = later). Basin counts give first-sense/second-sense prefix counts per planar
maximum. The projected rule uses the first calibrated coordinate of the same plane.
Decoder
Noun
Origins
Projected rule
Planar rule
Planar maxima
Basin counts
Qwen
bat
E/E
pass
fail
4
0/8; 0/1; 8/0;
1/0
Qwen
bat
E/L
pass
fail
4
0/4; 0/5; 4/0;
5/0
Qwen
bat
L/E
pass
pass
2
0/9; 9/0
Qwen
bat
L/L
pass
pass
2
0/9; 9/0
Qwen
seal
E/E
pass
fail
4
0/3; 0/6; 3/0;
6/0
Qwen
seal
E/L
pass
fail
3
0/2; 0/7; 9/0
Qwen
seal
L/E
pass
pass
2
2/9; 7/0
Qwen
seal
L/L
fail
fail
1
9/9
SmolLM2
bat
E/E
pass
fail
3
6/0; 3/0; 0/9
SmolLM2
bat
E/L
pass
fail
3
6/0; 3/0; 0/9
SmolLM2
bat
L/E
pass
pass
2
9/0; 0/9
SmolLM2
bat
L/L
pass
pass
2
9/0; 0/9
SmolLM2
seal
E/E
pass
pass
2
0/9; 9/0
SmolLM2
seal
E/L
pass
pass
2
0/9; 9/0
SmolLM2
seal
L/E
pass
pass
2
0/9; 9/0
SmolLM2
seal
L/L
fail
fail
1
9/9
15.12
Auxiliary field strength and grammar accuracy
Each coeﬀicient conditions a separate fit. The ordinary trajectory is shared within seed. We repeated the entire training and
scoring schedule in an independent workspace and verified every saved state by digest. Reopening 350 checkpoints and comparing
padded and exact-length batches reproduced 67,200 full-vocabulary winners, with maximum absolute target-margin difference
1.24e-05 nats.
Table 36: Full-vocabulary accuracy contrasts in percentage points. Gain subtracts ordinary training at matched initialization
and update. Specificity subtracts the shuffled-label decoder at the same coeﬀicient. Integration weights each optimizer interval
by duration. Final specificity uses the last saved state.
Held frames
Coefficient
True gain
Shuffled gain
True minus shu
ffled
Seed interval
Final specificit
y
Legacy
0.125
+7.72
+1.52
+6.19
+1.79 to
+10.67
+5.94
Legacy
0.5
+5.31
+5.70
-0.39
-5.84 to +4.87
-2.50
Legacy
2
+8.71
+2.14
+6.57
-1.36 to +14.16
+5.16
New
0.125
+4.02
+2.40
+1.62
-1.00 to +4.18
+2.27
New
0.5
+7.16
+3.95
+3.21
-0.05 to +6.22
+2.81
New
2
+9.30
+1.80
+7.50
+3.70 to
+11.46
+4.92
Table 37: Paired changes in label-specific accuracy in percentage points from eq. 44. The exact sign reference assigns a common
sign to the complete trajectory of each seed and requires sign symmetry. The registered family contains the adjacent changes on
the new frames. Legacy rows provide descriptive references.
Held frames
Coefficient cha
nge
Mean change
Seed interval
Sign 𝑝
Holm 𝑝
Final change
Legacy
0.125 to 0.5
-6.58
-14.08 to -0.20
0.113
Descriptive
-8.44
Legacy
0.5 to 2
+6.96
-2.10 to +17.19
0.227
Descriptive
+7.66
New
0.125 to 0.5
+1.59
-1.53 to +4.43
0.332
0.492
+0.55
81

## Page 82

Held frames
Coefficient cha
nge
Mean change
Seed interval
Sign 𝑝
Holm 𝑝
Final change
New
0.5 to 2
+4.29
-1.48 to +10.63
0.246
0.492
+2.11
15.13
Measured terminal normalization
Table 38: Terminal chart–fiber interactions in nats. Each row keeps the donor sense relative to the receiver fixed. Disagreements
count strict opposite signs between the observed joint margin and the sum of the separate changes added to the receiver margin.
Closure gives the largest absolute pre-normalization numerator error expressed in final-margin units.
Decoder
Word
Donor
Mean
Mean abs.
Disagreements
Closure
SmolLM2
seal
same
+0.0041
0.0063
0/384
0.000038
SmolLM2
seal
opposite
+0.0000
0.0910
16/384
0.000040
SmolLM2
bat
same
+0.0011
0.0071
0/384
0.000047
SmolLM2
bat
opposite
+0.0000
0.0244
1/384
0.000044
Qwen
seal
same
+0.0041
0.0127
4/384
0.000108
Qwen
seal
opposite
+0.0000
0.0329
7/384
0.000073
Qwen
bat
same
-0.0010
0.0246
6/384
0.000060
Qwen
bat
opposite
+0.0000
0.0364
5/384
0.000070
Table 39: Distribution of the terminal chart–fiber interaction in nats for each donor sense. Disagreements count strict opposite
signs between the observed joint margin and the additive prediction from separately normalized one-component margins. Signed
means of opposite-sense panels vanish by donor reciprocity while their magnitudes remain.
Decoder
Word
Donor
Disagreeme
nts
Mean
Mean abs.
Median abs
.
Upper decil
e abs.
Max abs.
SmolLM2
seal
same
0/384
+0.0041
0.0063
0.0040
0.0154
0.0347
SmolLM2
seal
opposite
16/384
+0.0000
0.0910
0.0878
0.1579
0.2140
SmolLM2
bat
same
0/384
+0.0011
0.0071
0.0031
0.0177
0.0427
SmolLM2
bat
opposite
1/384
+0.0000
0.0244
0.0181
0.0572
0.1221
Qwen
seal
same
4/384
+0.0041
0.0127
0.0068
0.0353
0.1357
Qwen
seal
opposite
7/384
+0.0000
0.0329
0.0217
0.0827
0.1885
Qwen
bat
same
6/384
-0.0010
0.0246
0.0146
0.0531
0.2380
Qwen
bat
opposite
5/384
+0.0000
0.0364
0.0231
0.0894
0.1994
Table 40: Sensitivity of the strict-winner comparison to near ties across all 3,072 terminal donor cases. Distance is the smaller
absolute value of the observed joint margin and the additive prediction. No margin in either set was exactly zero.
Distance from a tie below (nats)
Cases
Disagreements among them
1e-05
0
0
0.0001
0
0
0.001
1
1
0.01
42
17
15.14
Measurement sites and study index
Table 41: Measurement sites. The linear algebra of the normalized head and the nonlinear intervention results take different
inputs and answer different questions. A quantity in one row is not an estimate of a quantity in another.
Quantity
Input to the measurement
Question answered
Anchor density
Normalized lexical state in a
calibration-fitted lexical chart
Where do the selected uses concentrate?
Frozen intermediate lens
Final normalizer and original head
applied to an intermediate residual
Which logit difference would this fixed
early readout give?
Additive score residual
Actual normalized cue state and the
fixed aﬀine head
How many nats of this intact margin lie
in the complement of this chart?
82

## Page 83

Quantity
Input to the measurement
Question answered
Propagated donor effect
Raw cue residual edited in its own chart,
other recipient rows retained, then the
suﬀix, normalizer and head
How does this specified intervention
change the final margin?
Order-averaged allocation and mixed
difference
Four within-donor corner margins on
the same recipient
How do the averaged marginal effects
allocate the measured total, and how far
do the corner effects depart from
additivity?
Table 42: Chronology of the 19 registered studies and 8 retrospective analyses. Times are written by the local runner into the
named record under evidence/ and are not independently attested. Holm adjustments apply within a study and do not cover
the sequence of decisions to add studies, words, endpoints or bandwidths.
Study
Local record
Recorded (UTC)
Fixed relative to outcomes
Crossed lexical generalization
lexical_registration.json
not recorded
Design digest recorded before
any weights were run
Matched pretrained donors
pretrained_donor_registra
tion.json
2026-11-18 22:31
Primary endpoint before
execution; secondary
endpoints before outcome
inspection, with a
preliminary run excluded
Fresh seal and spring targets
fresh_targets_registratio
n.json
2026-11-18 22:43
Frozen before the first model
run
Seal and bat replication
seal_bat_registration.jso
n
2026-11-19 00:36
Before capture
Crossed answer vocabularies
factorial_registration.js
on
2026-11-19 00:55
Before capture
Graduated fiber dose
fiber_dose_registration.j
son
2026-11-19 02:52
Before capture
Material crossing
crossing_registration.jso
n
2026-11-19 03:17
Before capture
Training transfer across
grammar
training_transfer_registr
ation.json
2026-11-19 03:45
Before training
Fresh-context transfer
transfer_registration.jso
n
2026-11-19 03:46
Before capture
Chart and fiber components
component_registration.js
on
2026-11-19 04:10
Before capture
Auxiliary field weights
weight_registration.json
2026-11-19 04:11
Amended before any dose
effect was measured; design,
weights, estimands and seeds
unchanged
Training stage and raw states
stage_registration.json
2026-11-25 00:23
Before capture; the chat
scaffold was fixed later,
before any outcome was
inspected; captures
interrupted once and rerun
unchanged
Training controls
training_controls_registr
ation.json
2026-11-25 00:28
Before training; a first
attempt was interrupted after
printing partial endpoint
counts and rerun unchanged
Base release on the crossed
battery
stage_factorial_registrat
ion.json
2026-11-25 02:12
Before capture, after the
component-battery
comparison had been
inspected
Plane-classifier control
training_plane_registrati
on.json
2026-11-25 02:14
Before training, after the
earlier controls had been
inspected
83

## Page 84

Study
Local record
Recorded (UTC)
Fixed relative to outcomes
Anchor-site patching
anchor_registration.json
2026-11-25 05:43
Before capture, after a
recorded mechanics check on
eight prompts of one
checkpoint
Second model family
family_registration.json
2026-11-25 05:43
Before capture, after the
first-family comparisons had
been inspected
Validation-grammar weight
test
validation_grammar_regist
ration.json
2026-11-25 05:45
Weight fixed from the
validation panel and test
frames written before any
test-frame fit
Field loss without self-pairs
training_unbiased_registr
ation.json
2026-12-02 02:14
Before training, after the
earlier controls and the
training-family contraction
had been inspected; a first
launch stopped on a host
permission error before any
fit started
Angular sensitivity
none
not applicable
Retrospective analysis of
archived captures
Planar modes
none
not applicable
Retrospective analysis of
archived captures
Output-head rank
none
not applicable
Retrospective analysis of
archived captures
Terminal decision intervals
none
not applicable
Retrospective analysis of
archived captures
Terminal normalization
none
not applicable
Retrospective analysis of
archived captures
Projected and planar rule
join
none
not applicable
Retrospective analysis of
archived captures
Exact seed intervals
none
not applicable
Retrospective analysis of
archived captures
Fitted readers on raw states
none
not applicable
Retrospective analysis of
archived captures
Table 43: Specification of the peak detectors. Distances are in calibration standard deviations. Across the 16 terminal fields at
0.35 SD the planar search used 1,072 starts, of which 0 were unresolved and 0 unconverged. A majority is taken over all prefixes
carrying a sense label, and the basin counts in the planar table give both its numerator and denominator.
Step
Projected rule
Planar rule
Density
Gaussian kernel on the first calibration
coordinate, in calibration SD, evaluated
on a fixed grid
Equal-weight isotropic Gaussian kernel
on unique held prefixes in the
calibration-whitened plane
Candidate maxima
Interior grid points where the slope
changes from positive to negative. A flat
top is assigned its midpoint and an
endpoint never counts
Mean-shift ascent from every held
observation and from a 7-by-7 grid,
stopped at a step below 1e-09
bandwidths or after 4,000 steps
Qualification
Height above the higher of the adjacent
minima at least the stated fraction of
the peak density, with an inclusive
comparison
Both eigenvalues of the log-density
Hessian below −1e-07 in
bandwidth-scaled units. Candidates
closer than 1e-05 bandwidths are
merged
Sense association
Exactly as many qualifying maxima as
senses, sorted maxima within the stated
distance of the sorted held sense
medians, and medians at least the
stated distance apart
Exactly as many strict maxima as
senses, every observation assigned, and
a majority of all prefixes of each sense in
a different basin
Undefined case
A constant calibration coordinate has
no scale and the cell is undefined
A start that fails to converge or to reach
a strict maximum is counted as
unresolved
84

## Page 85

15.15
Training stage, raw-state checks and training controls
Table 44: Terminal projected peak rule and displayed choices on the component battery, by checkpoint. Wins and margins use
the jointly held-out endings of each word. Margins are intended-minus-alternative logits in nats.
Checkpoint
Word
Full sample
Joint omissions
Single omission
s
Intended wins
Mean margin
Qwen
bat
pass
16/16
8/8
81/128
+0.579
Qwen
seal
pass
16/16
8/8
74/128
+0.230
Qwen base
bat
pass
16/16
8/8
67/128
+0.068
Qwen base
seal
pass
16/16
8/8
79/128
+0.319
SmolLM2
bat
pass
16/16
8/8
62/128
-0.041
SmolLM2
seal
pass
16/16
8/8
57/128
-0.170
Table 45: Opposite-minus-same donor contrasts at the terminal cut in nats, with order-averaged allocations. Additive failures
count strict disagreements between the joint edit and the sum of separately normalized chart-only and fiber-only margins.
Checkpoint
Word
Whole donor
Chart allocat
ion
Fiber allocati
on
Interaction
Additive
failures, sam
e
Additive
failures, opp
osite
Qwen
bat
-1.159
+0.061
-1.219
+0.001
6/384
5/384
Qwen
seal
-0.461
-0.592
+0.131
-0.004
4/384
7/384
Qwen base
bat
-0.136
-1.217
+1.081
-0.002
1/384
5/384
Qwen base
seal
-0.639
-1.534
+0.895
-0.003
0/384
5/384
SmolLM2
bat
+0.082
-0.897
+0.979
-0.001
0/384
1/384
SmolLM2
seal
+0.339
-1.253
+1.592
-0.004
0/384
16/384
Table 46: Hybrid cue states at the terminal cut. Norm ratio divides the hybrid norm by the receiver norm. Nearest distance is
the Euclidean distance to the closest intact cue state of the same word, divided by the median nearest-neighbor distance among
intact states.
Checkpoint
Hybrid
Median nor
m ratio
Largest nor
m ratio
Median cosin
e to receiver
Median near
est distance
Upper-decile
nearest dista
nce
Largest near
est distance
Qwen
chart only
1.000
1.116
0.999
0.40
1.16
2.20
Qwen
fiber only
1.000
1.123
0.986
0.40
1.16
2.20
Qwen base
chart only
1.000
1.042
0.997
0.97
2.02
2.66
Qwen base
fiber only
1.000
1.089
0.988
0.97
2.02
2.66
SmolLM2
chart only
1.000
1.088
0.998
0.59
1.77
2.23
SmolLM2
fiber only
1.000
1.087
0.981
0.59
1.77
2.23
Table 47: Projected peak rule after refitting the terminal anchor axis on calibration subsets, each omitting a calibration format
or a calibration clue. Evaluation material is unchanged. Rotation is measured from the axis fitted on all calibration material.
Checkpoint
Word
Refits passing on the f
ull sample
Refits passing every o
mission
Largest axis rotation
(degrees)
Qwen
bat
8/8
8/8
10.4
Qwen
seal
8/8
8/8
10.5
Qwen base
bat
8/8
8/8
9.9
Qwen base
seal
8/8
8/8
15.4
SmolLM2
bat
8/8
8/8
8.0
SmolLM2
seal
8/8
8/8
12.5
85

## Page 86

Table 48: Frozen head read through three charts fitted on calibration cue states and evaluated on held cue states.
Error
and centered margin are root mean squares about the calibration center. The head plane is spanned by the scored head-row
differences.
Checkpoint
Word
Chart
Omitted head
weight (%)
Error per token
pair (nats)
Sign agreement
per token pair
(%)
Centered margi
n per token pai
r (nats)
Qwen
bat
Principal plane
98.6
1.32, 1.35
100, 91
3.51, 2.90
Qwen
bat
Sense-mean
direction
99.1
3.65, 2.21
39, 66
3.51, 2.90
Qwen
bat
Head plane
0.0
0.00, 0.00
100, 100
3.51, 2.90
Qwen
seal
Principal plane
99.1
1.62, 1.31
80, 70
2.39, 2.10
Qwen
seal
Sense-mean
direction
99.2
2.04, 1.47
69, 74
2.39, 2.10
Qwen
seal
Head plane
0.0
0.00, 0.00
100, 100
2.39, 2.10
Qwen base
bat
Principal plane
99.2
0.89, 1.26
100, 74
2.20, 2.46
Qwen base
bat
Sense-mean
direction
99.6
2.22, 1.87
51, 69
2.20, 2.46
Qwen base
bat
Head plane
0.0
0.00, 0.00
100, 100
2.20, 2.46
Qwen base
seal
Principal plane
99.3
1.43, 1.17
93, 82
2.69, 2.33
Qwen base
seal
Sense-mean
direction
99.5
2.56, 1.66
55, 75
2.69, 2.33
Qwen base
seal
Head plane
0.0
0.00, 0.00
100, 100
2.69, 2.33
SmolLM2
bat
Principal plane
99.0
1.53, 1.70
77, 83
2.23, 2.99
SmolLM2
bat
Sense-mean
direction
99.6
2.11, 2.80
63, 64
2.23, 2.99
SmolLM2
bat
Head plane
0.0
0.00, 0.00
100, 100
2.23, 2.99
SmolLM2
seal
Principal plane
99.6
1.77, 1.38
63, 77
2.11, 2.09
SmolLM2
seal
Sense-mean
direction
99.8
1.98, 1.66
69, 72
2.11, 2.09
SmolLM2
seal
Head plane
0.0
0.00, 0.00
100, 100
2.11, 2.09
Table 49: Endpoint differences in held-out accuracy between matched training arms across 48 seeds, in percentage points of 64
held cases. The sign reference is the exact two-sided fraction under sign symmetry, unadjusted.
Contrast
Mean difference
(points)
Exact interval
Seeds positive/zero/ne
gative
Sign reference
Fixed center minus
field
-7.16
[−11.65, −2.51]
14/5/29
0.0041
Fixed center minus
ordinary
+12.34
[+7.03, +17.45]
37/0/11
0.0001
Field, second
arrangement minus
field
+3.12
[−1.69, +7.88]
28/4/16
0.2171
Field, third
arrangement minus
field
+0.16
[−5.31, +5.63]
20/5/23
0.9634
Table 50: Endpoint means by arm across 48 seeds. The ordinary, shuffled and classifier arms are the archived fits, for which the
two geometric columns were not recomputed.
Arm
Mean accuracy (%)
Mean discrepancy from own t
argets
Mean squared distance from
own centers
Field
84.05
0.469
1.365
Fixed center
76.89
0.606
1.775
Field, second arrangement
87.17
0.371
1.136
Field, third arrangement
84.21
0.471
2.248
Ordinary
64.55
not measured
not measured
Shuffled
75.03
not measured
not measured
Classifier
70.57
not measured
not measured
86

## Page 87

Table 51: Crossed answer-vocabulary battery by checkpoint.
Wins count intended displayed tokens on the jointly held-out
questions. Fiber effects are mean opposite-minus-same changes of the intended margin under equal-length edits, in nats.
Checkpoint
Nouns passing,
full sample
Nouns passing
every omission
Intended wins
Order reversals
(%)
Fiber effect, ear
lier cut
Fiber effect, ter
minal cut
Qwen
7/8
6/8
1,574/2,048
21.1
-0.391
-0.471
Qwen base
7/8
5/8
1,541/2,048
21.2
-0.239
+0.271
SmolLM2
7/8
6/8
1,331/2,048
33.5
-0.406
-0.070
Table 52: Crossed answer-vocabulary battery by noun. Columns follow the post-trained checkpoint, its base release and the
smaller base checkpoint. Fiber effects are in nats.
Noun
Wins, post-trai
ned
Wins, base
Wins, smaller b
ase
Terminal fiber
effect, post-trai
ned
Terminal fiber
effect, base
Terminal fiber
effect, smaller
base
seal
171/256
179/256
136/256
+0.747
+1.760
+0.902
bat
185/256
171/256
153/256
-0.941
+0.466
-0.107
bank
205/256
204/256
176/256
+0.018
-0.585
-0.236
crane
228/256
216/256
171/256
+0.594
+0.683
+0.320
mouse
208/256
200/256
175/256
-0.828
+0.713
-0.292
spring
214/256
212/256
208/256
+0.264
+0.361
+0.498
trunk
174/256
178/256
152/256
-2.230
-1.671
-1.231
club
189/256
181/256
160/256
-1.395
+0.447
-0.412
Table 53: Readers of the full frozen-head margin fitted on calibration cue states of the component battery. Errors are root mean
squares in nats, averaged over the token pairs of a word. Sign agreement compares each prediction with the full margin on jointly
held endings.
Checkpoint
Word
Reader
Held-format err
or
Held-clue error
Jointly held err
or
Sign agreement
per token pair
(%)
Qwen
seal
Frozen head
through the
plane
1.33
1.52
1.46
76, 73
Qwen
seal
Linear fit on
the plane
1.33
1.52
1.46
76, 73
Qwen
seal
Local-constant
fit on the plane
1.21
1.48
1.40
80, 83
Qwen
seal
Ridge fit on
leading
components
0.70
0.74
0.97
88, 89
Qwen
seal
Rank-one
reduced fit
1.19
1.18
1.30
88, 78
Qwen
bat
Frozen head
through the
plane
1.38
1.46
1.34
84, 86
Qwen
bat
Linear fit on
the plane
1.38
1.46
1.34
84, 86
Qwen
bat
Local-constant
fit on the plane
1.32
1.48
1.39
85, 88
Qwen
bat
Ridge fit on
leading
components
0.59
0.79
0.84
88, 99
Qwen
bat
Rank-one
reduced fit
1.46
1.59
1.40
82, 91
Qwen base
seal
Frozen head
through the
plane
1.29
1.31
1.30
83, 86
Qwen base
seal
Linear fit on
the plane
1.29
1.31
1.30
83, 86
87

## Page 88

Checkpoint
Word
Reader
Held-format err
or
Held-clue error
Jointly held err
or
Sign agreement
per token pair
(%)
Qwen base
seal
Local-constant
fit on the plane
1.04
1.23
1.15
84, 93
Qwen base
seal
Ridge fit on
leading
components
0.62
0.94
1.13
73, 90
Qwen base
seal
Rank-one
reduced fit
1.10
1.30
1.41
86, 80
Qwen base
bat
Frozen head
through the
plane
0.94
1.05
1.08
83, 71
Qwen base
bat
Linear fit on
the plane
0.94
1.05
1.08
83, 71
Qwen base
bat
Local-constant
fit on the plane
0.71
0.78
0.79
82, 71
Qwen base
bat
Ridge fit on
leading
components
0.50
0.56
0.68
84, 85
Qwen base
bat
Rank-one
reduced fit
1.09
1.13
1.19
81, 77
SmolLM2
seal
Frozen head
through the
plane
1.56
1.51
1.57
83, 60
SmolLM2
seal
Linear fit on
the plane
1.56
1.51
1.57
83, 60
SmolLM2
seal
Local-constant
fit on the plane
1.27
1.33
1.32
83, 66
SmolLM2
seal
Ridge fit on
leading
components
0.67
0.71
0.83
85, 78
SmolLM2
seal
Rank-one
reduced fit
1.41
1.41
1.52
83, 72
SmolLM2
bat
Frozen head
through the
plane
1.52
1.56
1.62
83, 79
SmolLM2
bat
Linear fit on
the plane
1.52
1.56
1.62
83, 79
SmolLM2
bat
Local-constant
fit on the plane
1.24
1.39
1.39
83, 92
SmolLM2
bat
Ridge fit on
leading
components
0.38
0.50
0.57
85, 96
SmolLM2
bat
Rank-one
reduced fit
1.22
1.46
1.42
80, 86
Table 54: Endpoint differences in held-out accuracy between the plane-classifier arm and archived arms across 48 seeds, in
percentage points.
Contrast
Mean difference
(points)
Exact interval
Seeds positive/zero/ne
gative
Sign reference
Plane classifier minus
field
-17.61
[−23.60, −11.30]
8/0/40
0.0000
Plane classifier minus
ordinary
+1.89
[−1.86, +5.63]
26/1/21
0.3409
Plane classifier minus
classifier
-4.13
[−8.89, +0.65]
23/0/25
0.1015
88

## Page 89

Table 55: Endpoint differences between the field arm without self-pairs and other arms across 48 seeds. Class standard deviations
are per chart axis, averaged over classes; their reference is the exact sign test. Accuracy rows compare the rerun registered field
arm, ordinary training and the fixed-center arm.
Contrast
Mean difference
Range or exact interva
l
Seeds positive/zero/ne
gative
Sign reference
Class SD on training
families, without
minus with self-pairs
+0.256
from +0.188 to +0.300
48/0/0
0.0000
Class SD on held-out
families, without
minus with self-pairs
+0.090
from -0.085 to +0.300
41/0/7
0.0000
Held-out accuracy,
field without self-pairs
minus field (points)
-4.56
[−8.33, −0.68]
15/4/29
0.0257
Held-out accuracy,
field without self-pairs
minus ordinary
(points)
+14.94
[+10.12, +19.63]
38/3/7
0.0000
Held-out accuracy,
field without self-pairs
minus fixed center
(points)
+2.60
[−2.51, +7.58]
27/1/20
0.3295
Table 56: Mean change of the recipient’s intended margin in nats when one site’s residual is replaced by that of the matched
opposite-sense prompt, with the number of reversed winners in brackets. Each cell averages 256 prompts. Anchor patches with
the clue after the anchor, and anchor patches at the embedding and terminal cuts, are structural controls.
Checkpoint
Clue order
Site
Embedding
1/4 depth
1/2 depth
3/4 depth
Terminal
Qwen
post-trained
clue before
anchor
+0.000 [0]
-0.281 [14]
-0.161 [4]
-0.083 [3]
+0.000 [0]
Qwen
post-trained
clue before
cue
+0.000 [0]
+0.014 [2]
+0.011 [11]
-0.742 [25]
-0.569 [24]
Qwen
post-trained
clue after
anchor
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
Qwen
post-trained
clue after
cue
+0.000 [0]
+0.009 [3]
+0.009 [11]
-1.003 [35]
-0.734 [30]
Qwen base
clue before
anchor
+0.000 [0]
-0.249 [28]
-0.180 [33]
-0.085 [24]
+0.000 [0]
Qwen base
clue before
cue
+0.000 [0]
-0.009 [7]
+0.016 [14]
-0.497 [54]
-0.164 [54]
Qwen base
clue after
anchor
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
Qwen base
clue after
cue
+0.000 [0]
-0.008 [0]
+0.027 [9]
-0.367 [57]
+0.108 [62]
SmolLM2
base
clue before
anchor
+0.000 [0]
-0.113 [23]
-0.254 [33]
-0.269 [30]
+0.000 [0]
SmolLM2
base
clue before
cue
+0.000 [0]
-0.002 [3]
+0.021 [8]
-0.342 [49]
+0.265 [40]
SmolLM2
base
clue after
anchor
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
SmolLM2
base
clue after
cue
+0.000 [0]
-0.001 [2]
+0.017 [14]
-0.420 [44]
+0.320 [50]
SmolLM2
instruct
clue before
anchor
+0.000 [0]
-0.087 [5]
-0.133 [5]
-0.140 [7]
+0.000 [0]
SmolLM2
instruct
clue before
cue
+0.000 [0]
+0.001 [3]
+0.044 [2]
-0.102 [15]
+0.333 [24]
SmolLM2
instruct
clue after
anchor
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
+0.000 [0]
SmolLM2
instruct
clue after
cue
+0.000 [0]
-0.003 [2]
+0.057 [4]
-0.076 [12]
+0.403 [20]
89

## Page 90

Table 57: Intact choices on the anchor-patching battery by clue order. Margins are intended-minus-alternative logits in nats.
Checkpoint
Clue order
Intended wins
Mean margin
seal wins
bat wins
Qwen post-trained
clue before
130/256
+0.285
62/128
68/128
Qwen post-trained
clue after
139/256
+0.367
68/128
71/128
Qwen base
clue before
139/256
+0.082
66/128
73/128
Qwen base
clue after
129/256
-0.054
66/128
63/128
SmolLM2 base
clue before
128/256
-0.132
60/128
68/128
SmolLM2 base
clue after
107/256
-0.160
51/128
56/128
SmolLM2 instruct
clue before
120/256
-0.166
55/128
65/128
SmolLM2 instruct
clue after
120/256
-0.202
57/128
63/128
Table 58: Component battery on the SmolLM2 base checkpoint and its instruction-tuned release. Contrasts and allocations are
opposite-minus-same donor effects at the terminal cut in nats.
Checkpoi
nt
Word
Full samp
le
Joint omi
ssions
Intended
wins
Whole do
nor
Chart all
ocation
Fiber allo
cation
Additive
failures, s
ame
Additive
failures, o
pposite
SmolLM2
base
seal
pass
16/16
57/128
+0.339
-1.253
+1.592
0/384
16/384
SmolLM2
base
bat
pass
16/16
62/128
+0.082
-0.897
+0.979
0/384
1/384
SmolLM2
instruct
seal
pass
16/16
62/128
+0.238
-0.543
+0.781
0/384
0/384
SmolLM2
instruct
bat
pass
16/16
64/128
+0.212
-0.427
+0.638
0/384
0/384
Table 59: Crossed answer-vocabulary battery on the SmolLM2 base checkpoint and its instruction-tuned release. Fiber effects
are in nats.
Checkpoint
Nouns passing,
full sample
Nouns passing
every omission
Intended wins
Order reversals
(%)
Fiber effect, ear
lier cut
Fiber effect, ter
minal cut
SmolLM2 base
7/8
6/8
1,331/2,048
33.5
-0.406
-0.070
SmolLM2
instruct
6/8
3/8
1,300/2,048
26.8
-0.530
-0.336
Table 60: Validation-grammar test at the preselected weight, across 10 fresh seeds. The new frames were scored once.
Panel
Contrast
Update-integ
rated
(points)
Exact interv
al
Seeds positiv
e/negative
Sign referenc
e
Last update
(points)
Exact
interval, last
update
New frames
field minus
shuffled
+5.50
[+2.72, +8.39]
9/1
0.0059
+6.17
[+1.09, +11.88]
New frames
field minus
ordinary
+11.30
[+6.50, +15.54] 8/2
0.0078
+18.59
[+10.94, +26.41]
Legacy
families
field minus
shuffled
+7.09
[+3.28, +11.66] 10/0
0.0020
+4.53
[+1.41, +8.75]
Legacy
families
field minus
ordinary
+2.94
[−3.34, +8.81]
6/4
0.3750
+4.22
[−3.44, +12.50]
90

## Page 91

References
Javad Behboodian. On the modes of a mixture of two normal distributions. Technometrics, 12(1):131–139, 1970. doi: 10.1080/
00401706.1970.10488640.
Nora Belrose, Zach Furman, Logan Smith, Danny Halawi, Igor Ostrovsky, Lev McKinney, Stella Biderman, and Jacob Steinhardt.
Eliciting latent predictions from transformers with the tuned lens. arXiv preprint arXiv:2303.08112, 2023a. doi: 10.48550/a
rXiv.2303.08112. URL https://arxiv.org/abs/2303.08112.
Nora Belrose, David Schneider-Joseph, Shauli Ravfogel, Ryan Cotterell, Edward Raff, and Stella Biderman. LEACE: Perfect
linear concept erasure in closed form. In Advances in Neural Information Processing Systems, volume 36, pages 66044–66063,
2023b. doi: 10.52202/075280-2884.
Loubna Ben Allal, Anton Lozhkov, Elie Bakouch, Gabriel Martín Blázquez, Guilherme Penedo, Lewis Tunstall, Andrés Marafioti,
Hynek Kydlíček, Agustín Piqueres Lajarín, Vaibhav Srivastav, Joshua Lochner, Caleb Fahlgren, Xuan-Son Nguyen, Clémentine
Fourrier, Ben Burtenshaw, Hugo Larcher, Haojun Zhao, Cyril Zakka, Mathieu Morlon, Colin Raffel, Leandro von Werra,
and Thomas Wolf.
SmolLM2: When smol goes big — data-centric training of a small language model.
arXiv preprint
arXiv:2502.02737, 2025. doi: 10.48550/arXiv.2502.02737.
Stella Biderman, Hailey Schoelkopf, Quentin Anthony, Herbie Bradley, Kyle O’Brien, Eric Hallahan, Mohammad Aflah Khan,
Shivanshu Purohit, USVSN Sai Prashanth, Edward Raff, Aviya Skowron, Lintang Sutawika, and Oskar van der Wal. Pythia:
A suite for analyzing large language models across training and scaling. In Proceedings of the 40th International Conference
on Machine Learning, pages 2397–2430, 2023. URL https://proceedings.mlr.press/v202/biderman23a.html.
Christian Bird, Peter C. Rigby, Earl T. Barr, David J. Hamilton, Daniel M. German, and Prem Devanbu. The promises and
perils of mining Git. In Proceedings of the 6th IEEE International Working Conference on Mining Software Repositories, pages
1–10, 2009. doi: 10.1109/MSR.2009.5069475.
Xavier Bouthillier, Pierre Delaunay, Mirko Bronzi, Assya Trofimov, Brennan Nichyporuk, Justin Szeto, Nazanin Mohammadi
Sepahvand, Edward Raff, Kanika Madan, Vikram Voleti, Samira Ebrahimi Kahou, Vincent Michalski, Tal Arbel, Chris Pal,
Gael Varoquaux, and Pascal Vincent. Accounting for variance in machine learning benchmarks. In Proceedings of Machine
Learning and Systems, volume 3, 2021. URL https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb1859
89f858a1d9f5c1eb-Abstract.html.
Miguel Á. Carreira-Perpiñán. Gaussian mean-shift is an EM algorithm. IEEE Transactions on Pattern Analysis and Machine
Intelligence, 29(5):767–776, 2007. doi: 10.1109/TPAMI.2007.1057.
Miguel Á. Carreira-Perpiñán and Christopher K. I. Williams. On the number of modes of a Gaussian mixture. In Scale Space
Methods in Computer Vision, pages 625–640. Springer, 2003. doi: 10.1007/3-540-44935-3_44.
José E. Chacón. A population background for nonparametric density-based clustering. Statistical Science, 30(4):518–532, 2015.
doi: 10.1214/15-STS526.
Probal Chaudhuri and J. S. Marron. SiZer for exploration of structures in curves. Journal of the American Statistical Association,
94(447):807–823, 1999. doi: 10.1080/01621459.1999.10474186.
Herbert H. Clark. The language-as-fixed-effect fallacy: A critique of language statistics in psychological research. Journal of
Verbal Learning and Verbal Behavior, 12:335–359, 1973. doi: 10.1016/S0022-5371(73)80014-3.
Taco Cohen, Maurice Weiler, Berkay Kicanaoglu, and Max Welling. Gauge equivariant convolutional networks and the icosahedral
CNN. In Proceedings of the 36th International Conference on Machine Learning, pages 1321–1330, 2019. URL https://procee
dings.mlr.press/v97/cohen19d.html.
Justin Curry. Sheaves, Cosheaves and Applications. PhD thesis, University of Pennsylvania, 2014. URL https://arxiv.org/abs/
1303.3255.
Tirthankar Dasgupta, Natesh S. Pillai, and Donald B. Rubin. Causal inference from 2K factorial designs by using potential
outcomes. Journal of the Royal Statistical Society: Series B, 77(4):727–753, 2015. doi: 10.1111/rssb.12085.
Arthur P. Dempster, Nan M. Laird, and Donald B. Rubin. Maximum likelihood from incomplete data via the EM algorithm.
Journal of the Royal Statistical Society, Series B, 39(1):1–38, 1977. doi: 10.1111/j.2517-6161.1977.tb01600.x.
Carl Eckart and Gale Young. The approximation of one matrix by another of lower rank. Psychometrika, 1(3):211–218, 1936.
doi: 10.1007/BF02288367.
Yanai Elazar, Shauli Ravfogel, Alon Jacovi, and Yoav Goldberg.
Amnesic probing: Behavioral explanation with amnesic
counterfactuals. Transactions of the Association for Computational Linguistics, 9:160–175, 2021. doi: 10.1162/tacl_a_00359.
Katrin Erk, Diana McCarthy, and Nicholas Gaylord. Investigations on word senses and word usages. In Proceedings of the Joint
Conference of the 47th Annual Meeting of the ACL and the 4th International Joint Conference on Natural Language Processing
of the AFNLP, pages 10–18, 2009. URL https://aclanthology.org/P09-1002/.
91

## Page 92

Kawin Ethayarajh. How contextual are contextualized word representations? comparing the geometry of BERT, ELMo, and
GPT-2 embeddings. In Proceedings of EMNLP-IJCNLP, pages 55–65, 2019. doi: 10.18653/v1/D19-1006.
Jerome H. Friedman and John W. Tukey. A projection pursuit algorithm for exploratory data analysis. IEEE Transactions on
Computers, C-23(9):881–890, 1974. doi: 10.1109/T-C.1974.224051.
Atticus Geiger, Hanson Lu, Thomas Icard, and Christopher Potts. Causal abstractions of neural networks. In Advances in
Neural Information Processing Systems, volume 34, 2021. URL https://proceedings.neurips.cc/paper/2021/hash/4f5c422f4d4
9a5a807eda27434231040-Abstract.html.
Atticus Geiger, Zhengxuan Wu, Christopher Potts, Thomas Icard, and Noah Goodman. Finding alignments between interpretable
causal variables and distributed neural representations.
In Proceedings of the Third Conference on Causal Learning and
Reasoning, volume 236 of Proceedings of Machine Learning Research, pages 160–187, 2024. URL https://proceedings.mlr.pres
s/v236/geiger24a.html.
Christopher R. Genovese, Marco Perone-Pacifico, Isabella Verdinelli, and Larry Wasserman. Non-parametric inference for density
modes. Journal of the Royal Statistical Society: Series B, 78(1):99–126, 2016. doi: 10.1111/rssb.12111.
Mor Geva, Avi Caciularu, Kevin Wang, and Yoav Goldberg. Transformer feed-forward layers build predictions by promoting
concepts in the vocabulary space. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing,
pages 30–45, 2022. doi: 10.18653/v1/2022.emnlp-main.3.
Asma Ghandeharioun, Avi Caciularu, Adam Pearce, Lucas Dixon, and Mor Geva.
Patchscopes: A unifying framework for
inspecting hidden representations of language models. In Proceedings of the 41st International Conference on Machine Learning,
volume 235, pages 15466–15490, 2024. URL https://proceedings.mlr.press/v235/ghandeharioun24a.html.
Arthur Gretton, Karsten M. Borgwardt, Malte J. Rasch, Bernhard Schölkopf, and Alexander Smola. A kernel two-sample test.
Journal of Machine Learning Research, 13:723–773, 2012. URL https://www.jmlr.org/papers/v13/gretton12a.html.
Janosch Haber and Massimo Poesio. Patterns of polysemy and homonymy in contextualised language models. In Findings of the
Association for Computational Linguistics: EMNLP 2021, pages 2663–2676, 2021. doi: 10.18653/v1/2021.findings-emnlp.226.
Jakob Hansen and Robert Ghrist. Toward a spectral theory of cellular sheaves. Journal of Applied and Computational Topology,
3:315–358, 2019. doi: 10.1007/s41468-019-00038-7.
Tim C. Hesterberg. What teachers should know about the bootstrap: Resampling in the undergraduate statistics curriculum.
The American Statistician, 69(4):371–386, 2015. doi: 10.1080/00031305.2015.1089789.
John Hewitt and Percy Liang. Designing and interpreting probes with control tasks. In Proceedings of EMNLP-IJCNLP, pages
2733–2743, 2019. doi: 10.18653/v1/D19-1275. URL https://aclanthology.org/D19-1275/.
Sture Holm. A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6(2):65–70, 1979. URL
https://www.jstor.org/stable/4615733.
Ari Holtzman, Peter West, Vered Shwartz, Yejin Choi, and Luke Zettlemoyer. Surface form competition: Why the highest
probability answer isn’t always right.
In Proceedings of the 2021 Conference on Empirical Methods in Natural Language
Processing, pages 7038–7051, 2021. doi: 10.18653/v1/2021.emnlp-main.564.
HuggingFaceTB. SmolLM2-135M model card. Hugging Face, 2024. URL https://huggingface.co/HuggingFaceTB/SmolLM2-
135M.
Stuart H. Hurlbert. Pseudoreplication and the design of ecological field experiments. Ecological Monographs, 54(2):187–211,
1984. doi: 10.2307/1942661.
Alan Julian Izenman. Reduced-rank regression for the multivariate linear model. Journal of Multivariate Analysis, 5(2):248–264,
1975. doi: 10.1016/0047-259X(75)90042-1.
Chi Jin, Yuchen Zhang, Sivaraman Balakrishnan, Martin J. Wainwright, and Michael I. Jordan. Local maxima in the likelihood
of Gaussian mixture models: Structural results and algorithmic consequences. In Advances in Neural Information Processing
Systems, volume 29, 2016. URL https://proceedings.neurips.cc/paper_files/paper/2016/hash/3875115bacc48cca24ac51ee4b0
e7975-Abstract.html.
Ian T. Jolliffe. A note on the use of principal components in regression. Journal of the Royal Statistical Society, Series C: Applied
Statistics, 31(3):300–303, 1982. doi: 10.2307/2348005.
Simon Kornblith, Mohammad Norouzi, Honglak Lee, and Geoffrey Hinton. Similarity of neural network representations revisited.
In Proceedings of the 36th International Conference on Machine Learning, volume 97 of Proceedings of Machine Learning
Research, pages 3519–3529, 2019. URL https://proceedings.mlr.press/v97/kornblith19a.html.
Kevin N. Laland, F. John Odling-Smee, and Marcus W. Feldman. Evolutionary consequences of niche construction and their
implications for ecology. Proceedings of the National Academy of Sciences, 96:10242–10247, 1999. doi: 10.1073/pnas.96.18.102
42.
92

## Page 93

Jean B. Lasserre, Didier Henrion, Christophe Prieur, and Emmanuel Trélat. Nonlinear optimal control via occupation measures
and LMI-relaxations. SIAM Journal on Control and Optimization, 47(4):1643–1666, 2008. doi: 10.1137/070685051.
Yujia Li, Kevin Swersky, and Rich Zemel. Generative moment matching networks. In Proceedings of the 32nd International
Conference on Machine Learning, volume 37 of Proceedings of Machine Learning Research, pages 1718–1727, 2015.
URL
https://proceedings.mlr.press/v37/li15.html.
Daniel Loureiro and Alípio Jorge. Language modelling makes sense: Propagating representations through WordNet for full-
coverage word sense disambiguation. In Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics,
pages 5682–5691, 2019. doi: 10.18653/v1/P19-1569.
Matthew King-Hang Ma, Chenwei Xie, Wenbo Wang, and William Shiyuan Wang.
Exploring layer-wise representations of
English and Chinese homonymy in pre-trained language models. In Findings of the Association for Computational Linguistics:
ACL 2025, pages 19705–19724, 2025. doi: 10.18653/v1/2025.findings-acl.1011.
Aleksandar Makelov, Georg Lange, Atticus Geiger, and Neel Nanda. Is this the subspace you are looking for? an interpretability
illusion for subspace activation patching. In International Conference on Learning Representations, 2024. URL https://proc
eedings.iclr.cc/paper_files/paper/2024/hash/70b8505ac79e3e131756f793cd80eb8d-Abstract-Conference.html.
J. N. S. Matthews, D. G. Altman, M. J. Campbell, and P. Royston. Analysis of serial measurements in medical research. British
Medical Journal, 300:230–235, 1990. doi: 10.1136/bmj.300.6719.230.
Domenico Meconi, Simone Stirpe, Federico Martelli, Leonardo Lavalle, and Roberto Navigli. Do large language models understand
word senses? In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 33897–33916,
2025. doi: 10.18653/v1/2025.emnlp-main.1720.
Michael C. Minnotte and David W. Scott. The mode tree: A tool for visualization of nonparametric density features. Journal
of Computational and Graphical Statistics, 2(1):51–68, 1993. doi: 10.1080/10618600.1993.10474599.
Michael C. Minnotte, David J. Marchette, and Edward J. Wegman. The bumpy road to the mode forest. Journal of Computational
and Graphical Statistics, 7(2):239–251, 1998. doi: 10.1080/10618600.1998.10474773.
E. A. Nadaraya. On estimating regression. Theory of Probability and Its Applications, 9(1):141–142, 1964. doi: 10.1137/1109020.
Beatrix Miranda Ginn Nielsen, Emanuele Marconato, Luigi Gresele, Andrea Dittadi, and Simon Buchholz. Logit distance bounds
representational similarity. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings
of Machine Learning Research, pages 93144–93190, 2026. URL https://proceedings.mlr.press/v306/nielsen26a.html.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution. Proceedings
of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Art B. Owen. The pigeonhole bootstrap. The Annals of Applied Statistics, 1(2):386–411, 2007. doi: 10.1214/07-AOAS122.
Art B. Owen and Dean Eckles. Bootstrapping data arrays of arbitrary order. The Annals of Applied Statistics, 6(3):895–927,
2012. doi: 10.1214/12-AOAS547.
Kiho Park, Yo Joong Choe, and Victor Veitch.
The linear representation hypothesis and the geometry of large language
models. In Proceedings of the 41st International Conference on Machine Learning, pages 39643–39666, 2024. URL https:
//proceedings.mlr.press/v235/park24c.html.
Kiho Park, Yo Joong Choe, Yibo Jiang, and Victor Veitch. The geometry of categorical and hierarchical concepts in large
language models. In The Thirteenth International Conference on Learning Representations, 2025. URL https://proceedings.
iclr.cc/paper_files/paper/2025/hash/be7430d22a4dae8516894e32f2fcc6db-Abstract-Conference.html.
Juan Perdomo, Tijana Zrnic, Celestine Mendler-Dünner, and Moritz Hardt. Performative prediction. In Proceedings of the 37th
International Conference on Machine Learning, pages 7599–7609, 2020. URL https://proceedings.mlr.press/v119/perdomo20
a.html.
Pouya Pezeshkpour and Estevam Hruschka. Large language models sensitivity to the order of options in multiple-choice questions.
In Findings of the Association for Computational Linguistics: NAACL 2024, pages 2006–2017, 2024. doi: 10.18653/v1/2024.f
indings-naacl.130.
Mohammad Taher Pilehvar and Jose Camacho-Collados.
WiC: the word-in-context dataset for evaluating context-sensitive
meaning representations.
In Proceedings of the 2019 Conference of the North American Chapter of the Association for
Computational Linguistics: Human Language Technologies, Volume 1, pages 1267–1273, 2019. doi: 10.18653/v1/N19-1128.
Qwen Team. Qwen3 technical report. arXiv, 2025a. doi: 10.48550/arXiv.2505.09388.
Qwen Team. Qwen3-0.6B model card. Hugging Face, 2025b. URL https://huggingface.co/Qwen/Qwen3-0.6B.
Abhilasha Ravichander, Yonatan Belinkov, and Eduard Hovy. Probing the probing paradigm: Does probing accuracy entail task
relevance? In Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics,
pages 3363–3377, 2021. doi: 10.18653/v1/2021.eacl-main.295. URL https://aclanthology.org/2021.eacl-main.295/.
93

## Page 94

Surajit Ray and Bruce G. Lindsay. The topography of multivariate normal mixtures. The Annals of Statistics, 33(5):2042–2065,
2005. doi: 10.1214/009053605000000417.
Michaela Regneri, Nina Scheller, and Sören Laue. Compact language, complex model shifts: How and where ambiguity and
underspecification affect LLMs. In Proceedings of the 9th BlackboxNLP Workshop: Analyzing and Interpreting Neural Networks
for NLP, pages 58–75, 2026. doi: 10.18653/2026.blackboxnlp-1.5.
Emily Reif, Ann Yuan, Martin Wattenberg, Fernanda B. Viégas, Andy Coenen, Adam Pearce, and Been Kim. Visualizing
and measuring the geometry of BERT.
In Advances in Neural Information Processing Systems, volume 32, 2019.
URL
https://proceedings.neurips.cc/paper_files/paper/2019/hash/159c1ffe5b61b41b3c4d8f4c2150f6c4-Abstract.html.
Marco Tulio Ribeiro, Tongshuang Wu, Carlos Guestrin, and Sameer Singh. Beyond accuracy: Behavioral testing of NLP models
with CheckList. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, pages 4902–4912,
2020. doi: 10.18653/v1/2020.acl-main.442.
Nina Rimsky, Nick Gabrieli, Julian Schulz, Meg Tong, Evan Hubinger, and Alexander Turner. Steering Llama 2 via contrastive
activation addition.
In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, pages
15504–15522, 2024. doi: 10.18653/v1/2024.acl-long.828. URL https://aclanthology.org/2024.acl-long.828/.
Geoffrey Roeder, Luke Metz, and Diederik P. Kingma. On linear identifiability of learned representations. In Proceedings of
the 38th International Conference on Machine Learning, volume 139 of Proceedings of Machine Learning Research, pages
9030–9039, 2021. URL https://proceedings.mlr.press/v139/roeder21a.html.
Mario Sanz-Guerrero, Minh Duc Bui, and Katharina von der Wense. Mind the gap: A closer look at tokenization for multiple-
choice question answering with LLMs. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language
Processing, pages 19573–19583, 2025. doi: 10.18653/v1/2025.emnlp-main.988.
Hinrich Schütze. Automatic word sense discrimination. Computational Linguistics, 24(1):97–123, 1998. URL https://aclantho
logy.org/J98-1004/.
Melanie Sclar, Yejin Choi, Yulia Tsvetkov, and Alane Suhr.
Quantifying language models’ sensitivity to spurious features
in prompt design or: How i learned to start worrying about prompt formatting. In International Conference on Learning
Representations, 2024. URL https://proceedings.iclr.cc/paper_files/paper/2024/hash/6c0e99d736da621403018ca7b32b1a4d-
Abstract-Conference.html.
Lloyd S. Shapley. A value for n-person games. In Harold W. Kuhn and Albert W. Tucker, editors, Contributions to the Theory
of Games, Volume II, pages 307–318. Princeton University Press, 1953. doi: 10.1515/9781400881970-018.
Bernard W. Silverman. Using kernel density estimates to investigate multimodality. Journal of the Royal Statistical Society,
Series B, 43(1):97–99, 1981. doi: 10.1111/j.2517-6161.1981.tb01155.x.
Amit Singer and Hau-Tieng Wu. Vector diffusion maps and the connection Laplacian. Communications on Pure and Applied
Mathematics, 65(8):1067–1144, 2012. doi: 10.1002/cpa.21395.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software citation principles.
PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mukund Sundararajan, Ankur Taly, and Qiqi Yan.
Axiomatic attribution for deep networks.
In Proceedings of the 34th
International Conference on Machine Learning, volume 70 of Proceedings of Machine Learning Research, pages 3319–3328,
2017. URL https://proceedings.mlr.press/v70/sundararajan17a.html.
Mukund Sundararajan, Kedar Dhamdhere, and Ashish Agarwal. The Shapley Taylor interaction index. In Proceedings of the 37th
International Conference on Machine Learning, volume 119 of Proceedings of Machine Learning Research, pages 9259–9268,
2020. URL https://proceedings.mlr.press/v119/sundararajan20a.html.
Gábor J. Székely and Maria L. Rizzo. Energy statistics: A class of statistics based on distances. Journal of Statistical Planning
and Inference, 143(8):1249–1272, 2013. doi: 10.1016/j.jspi.2013.03.018.
Sean Trott and Benjamin Bergen. RAW-C: Relatedness of ambiguous words in context (a new lexical resource for English). In
Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint
Conference on Natural Language Processing (Volume 1: Long Papers), pages 7077–7087, 2021. doi: 10.18653/v1/2021.acl-
long.550.
Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin.
Attention is all you need. In Advances in Neural Information Processing Systems, volume 30, 2017. URL https://arxiv.org/
abs/1706.03762.
Xinpeng Wang, Bolei Ma, Chengzhi Hu, Leon Weber-Genzel, Paul Röttger, Frauke Kreuter, Dirk Hovy, and Barbara Plank.
“My Answer is C”: First-token probabilities do not match text answers in instruction-tuned language models. In Findings of
the Association for Computational Linguistics: ACL 2024, pages 7407–7416, 2024. doi: 10.18653/v1/2024.findings-acl.441.
Geoffrey S. Watson. Smooth regression analysis. Sankhyā: The Indian Journal of Statistics, Series A, 26(4):359–372, 1964. URL
https://www.jstor.org/stable/25049340.
94

## Page 95

Yandong Wen, Kaipeng Zhang, Zhifeng Li, and Yu Qiao. A discriminative feature learning approach for deep face recognition.
In Computer Vision – ECCV 2016, volume 9911 of Lecture Notes in Computer Science, pages 499–515. Springer, 2016. doi:
10.1007/978-3-319-46478-7_31.
Edwin B. Wilson.
Probable inference, the law of succession, and statistical inference.
Journal of the American Statistical
Association, 22(158):209–212, 1927. doi: 10.1080/01621459.1927.10502953.
Anderson M. Winkler, Gerard R. Ridgway, Matthew A. Webster, Stephen M. Smith, and Thomas E. Nichols. Permutation
inference for the general linear model. NeuroImage, 92:381–397, 2014. doi: 10.1016/j.neuroimage.2014.01.060.
Yi Yu, Tengyao Wang, and Richard J. Samworth. A useful variant of the Davis–Kahan theorem for statisticians. Biometrika,
102(2):315–323, 2015. doi: 10.1093/biomet/asv008.
Jingjie Zeng, Huayang Li, Liang Yang, Shaowu Zhang, Yuanyuan Sun, and Hongfei Lin. Mechanistic insights into deferred
semantic drift in LLMs. In Findings of the Association for Computational Linguistics: ACL 2026, pages 1116–1137, 2026. doi:
10.18653/v1/2026.findings-acl.57.
Biao Zhang and Rico Sennrich. Root mean square layer normalization. In Advances in Neural Information Processing Systems,
volume 32, 2019. URL https://proceedings.neurips.cc/paper_files/paper/2019/hash/1e8a19426224ca89e83cef47f1e7f53b-
Abstract.html.
Fred Zhang and Neel Nanda.
Towards best practices of activation patching in language models: Metrics and methods.
In
International Conference on Learning Representations, 2024. URL https://proceedings.iclr.cc/paper_files/paper/2024/hash/
06a52a54c8ee03cd86771136bc91eb1f-Abstract-Conference.html.
Zihao Zhao, Eric Wallace, Shi Feng, Dan Klein, and Sameer Singh. Calibrate before use: Improving few-shot performance of
language models. In Proceedings of the 38th International Conference on Machine Learning, volume 139 of Proceedings of
Machine Learning Research, pages 12697–12706, 2021. URL https://proceedings.mlr.press/v139/zhao21c.html.
Yi Zhou, Kiamehr Rezaee, Danushka Bollegala, Mohammad Taher Pilehvar, and Jose Camacho-Collados. WiC is not WSD:
A study on LLMs and lexical ambiguity resolution. In Proceedings of the 15th International Joint Conference on Natural
Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics
(Volume 1: Long Papers), pages 2799–2817, 2026. doi: 10.18653/2026.aacl-long.127.
95

---
*Extraction method: pymupdf*
