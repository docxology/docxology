# Full Text: Hearable State-Space Music Inference in RxInfer.jl: exact GNN state-space inference, formal guarantees, exact three-seed statistics, and proof-bound MIDI clocks in a continuation program

> Extracted from `continuation-manuscript.pdf`

> 17 figures extracted to `images/`

---

## Page 1

Hearable State-Space Music Inference in
RxInfer.jl
Exact GNN state-space inference, run-length dwell compression, feasibility-conditioned
multi-cut paths, nested symbolic calibration, decision analysis, and proof-bound MIDI
clocks in a continuation program
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25579147
2026-12-23

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Graphical abstract
Figure 1: Seven-panel graphical abstract of the GNN-MIDI continuation: masked visible cues become exact cate-
gorical posteriors; formal guarantees cover flat hazards, run-length compression, feasibility conditioning and clipped
decoders; six studies execute 429 native RxInfer chains with 167/167 tests on two Pythons; five repaired negatives are
balanced against preserved tradeoffs and exact three-seed uncertainty; additive proof layers verify 10/12 screening
entries plus one tracked work while two remain blocked; and the evidence chain runs from frozen JSON to template-
rendered PDF/HTML and release artifacts.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Targeted negative fixes and preserved tradeoffs
Figure 2: Six preserved negative findings repaired on three seeds per work: orange bars show prior exact-recovery
counts and teal bars show fixed counts; the right panel lists negatives that remain unresolved.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Long-dwell state compression and alias resolution
Figure 3: Run-length segment states compress 660 and 564 per-pulse states to five states for Grieg Op. 65/6 and
Naujalis Op. 7, while external attack-context features shift the true-onset posterior from approximately 0.498 to
0.737 and change exact cut recovery from 0/3 to 3/3.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

Contents
1
Graphical abstract
1
2
Targeted negative fixes and preserved tradeoffs
2
3
Long-dwell state compression and alias resolution
3
4
Abstract
6
5
Introduction
6
5.1
Contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
5.2
Evidentiary stance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
6
Related work
8
6.1
Bayesian state-space models and active inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
6.2
Factor graphs, hidden Markov models, and duration structure . . . . . . . . . . . . . . . . . . . . . . .
8
6.3
Computational tempo, beat, and symbolic music inference . . . . . . . . . . . . . . . . . . . . . . . . .
9
6.4
Calibrated symbolic features, selection bias, and small-sample inference
. . . . . . . . . . . . . . . . .
9
6.5
Decision theory for structured posteriors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
6.6
Proof-bound corpora, reproducible artifacts, and negative results . . . . . . . . . . . . . . . . . . . . .
10
7
Formal setting and notation
11
7.1
Onset hazards, exact compression, and the visible-cue axiom
. . . . . . . . . . . . . . . . . . . . . . .
11
7.2
Multi-cut dwell paths, feasibility, and dilution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
7.3
Calibrated visible features and bounded evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.4
Decision rules for cut posteriors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
7.5
Frozen evidence, truth-poisoning invariance, and the claim ledger . . . . . . . . . . . . . . . . . . . . .
15
7.6
Meter-proof certificates and additive proof layers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
8
Methods
19
8.1
Model specification, exact chain inference, and native execution . . . . . . . . . . . . . . . . . . . . . .
19
8.2
Visible feature families and nested selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
8.3
State-graph construction and baseline controls
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
8.4
Study design, corpora, masks, and decoders . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
8.5
Audit protocol and frozen evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
8.6
Meter-change-aware LilyPond proof protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
8.7
Exact uncertainty for three-seed summaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
8.8
Reporting philosophy and small-sample caveats . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
9
Results
24
9.1
Learned symbolic weights and the original negative findings . . . . . . . . . . . . . . . . . . . . . . . .
24
9.2
Multi-cut uncertain dwell and path-prior dilution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
9.3
Meter-change-aware LilyPond proofs and screening boundary . . . . . . . . . . . . . . . . . . . . . . .
25
9.4
Long-dwell compression and proof-bound enrollment . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
9.5
Onset-conditioned sparse multi-cut dwell . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
9.6
Extended multi-scale exit cues
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
9.7
Extended onset context and long-dwell alias resolution . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
9.8
Decoder divergence across conditioned and extended arms . . . . . . . . . . . . . . . . . . . . . . . . .
32
9.9
Paired seed-level effects and exact uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
10 Discussion
35
10.1 What the continuation establishes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
10.2 Relation to prior work and scope of the advance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
10.3 Preserved negatives, decoder gaps, and tradeoffs
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
10.4 Proof boundary and musicological limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
10.5 Threats to validity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
10.6 Availability and next steps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
4

## Page 6

11 Reproducibility and repository integration
38
11.1 Frozen revisions and runtime
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
11.2 Local CI and byte identity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
11.3 Artifacts, commands, and template rendering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
12 References
39
5

## Page 7

4
Abstract
State-space models of music become scientifically useful when they are simultaneously exact, auditable, and hearable.
We report a continuation of the GNN-MIDI program in which Generalized Notation Notation (GNN) models are
compiled into exact categorical chains and executed in Julia 1.13.4 with RxInfer 6.2.0, every posterior is checked
against an independent Python forward–backward recursion, and recovered timing is written back to editable Stan-
dard MIDI and synchronized audio [Bagaev et al., 2023, Active Inference Institute, 2026, Friedman, 2026c]. Across
eight stacked layers and six fresh follow-up studies, 429 native RxInfer chains evaluate flat telescoping onset hazards,
run-length semi-Markov dwell compression, onset-conditioned multi-cut graphs, cross-validated multi-scale symbolic
features, two decoder families, and meter-change-aware LilyPond clock proofs.
The manuscript develops an auto-numbered formal account that connects the empirical findings to exact structural
properties: flat telescoping hazards induce a uniform prior over the admissible onset support Proposition 1; run-length
segment graphs have state count independent of dwell pulse length and preserve onset posteriors under a weight-
preserving path bijection Proposition 2, Proposition 3; feasibility sets are nested in the onset, and unconditioned
path-indexed priors dilute late onsets by a factor equal to the feasible-path count whose divergence from uniform
is log(𝐴/𝐺) Lemma 2, Proposition 4, Corollary 2; feasibility-conditioned priors restore the uniform onset marginal
Definition 3; clipped conditional-logit calibration nests the baseline and bounds odds shifts by 𝑒2𝑐Proposition 5,
Proposition 6; marginal-median decoding minimizes expected Hamming cut loss while path-MAP decoding optimizes
joint posterior mass Proposition 7; truth-poisoned packet reconstruction is invariant under visible-cue suﬀiciency
Proposition 8; and source-bound, grace-aware, split-witness and additive-layer clock certificates compose into a
layered soundness theorem Definition 8, Proposition 10, Proposition 11, Theorem 1.
Targeted fixes repair three preserved negative findings without hiding tradeoffs. Nested sparse selection of an eight-
pulse attack-density contrast raises Schumann Op. 48/5 onset recovery from 1/3 to 3/3 without pooling historical
works; extended multi-scale exit cues restore Chopin Op. 28/4 return timing from 0/3 to 3/3; and externally selected
onset context lifts long-dwell Grieg Op. 65/6 and Naujalis Op. 7 alias ties from 0/3 to 3/3 on five-state compressed
graphs (mean true-onset posterior ≈0.498 to ≈0.737), while run-length compression replaces 660 and 564 per-pulse
states with five states (132.0 and 112.8 times). Ten of twelve remaining Mutopia screening entries receive verified
meter-aware LilyPond proofs whose tempo events match publisher MIDI clocks within tolerance; two remain explicitly
blocked with documented diagnostic findings. Additive proof extensions verify the separately tracked Schubert D.
828 (extension I), all four Chopin Op. 25/2 editions through a grace-aware clock model (extension II), and both
Chopin Op. 10/5 editions through split meter/tempo witnesses (extension III), while every frozen parent registry
and engine remains byte-identical. Mixed results are retained: joint ten-feature onset weights regress Chopin Op.
28/4 to 1/3 and Schumann Op. 48/5 to 2/3, uniform extended exit cues regress Bach BWV 847 to 1/3, Chopin
seed 47 remains a near-tie at 0.480, geometric hazards remain survival-biased, and path-MAP and marginal-median
decoders disagree on specific works. Exact Clopper–Pearson intervals and paired sign-flip randomization tests derived
from frozen per-seed rows make three-seed resolution explicit: same-sign deltas reach at best two-sided p = 0.25, 3/3
recovery carries a 95% interval of [0.292, 1.000], and the Chopin Op. 28/4 return repair improves exact cuts from 0/3
to 3/3 while mean true-pair probability changes by only 0.001 (paired wins/ties/losses 2/0/1). Across the six studies,
native forward–backward audit errors are at most 1.44e-15, cross-Python outputs are byte-identical, truth-poisoned
audits pass, and the manuscript renders through the pinned docxology/template pipeline with distinct editorial cover
artwork, a seven-panel graphical abstract, graphical plates, body visualisations, auto-numbered formal blocks, and
a validated evidence registry [Friedman, 2026b].
5
Introduction
Musical listening is inference under partial information. A listener hears a sequence of visible or audible cues while
tempo, meter, phrase boundaries, and future events remain latent; expectations update as evidence arrives and
are constrained by prior knowledge of rhythmic, tonal and stylistic structure [Friston, 2010, Da Costa et al., 2020,
Parr et al., 2022, Matthews et al., 2026, Huron, 2006, Lerdahl and Jackendoff, 1983, Temperley, 2001]. Ensemble
performance makes the latent timing problem explicit: musicians coordinate onsets under delay and uncertainty,
and models of feedback correction and joint action must explain both stable synchronization and recovery from
perturbations [Wing et al., 2014, Demos et al., 2019, Timmers et al., 2014]. Computational music research has
developed strong dynamic-programming, probabilistic and learned models for beat tracking, tempo estimation and
score alignment from audio or symbolic data [Ellis, 2007, Böck et al., 2016, Müller, 2015, Cemgil and Kappen, 2003,
Cont, 2010, Schedl et al., 2014], yet a complementary question remains central for symbolic score inference: what
can be inferred exactly from the visible note cues that remain when part of a score is masked?
6

## Page 8

The GNN-MIDI program investigates this question with a deliberately constrained modeling stack.
Models are
specified in Generalized Notation Notation (GNN) [Friedman, 2026c], compiled into exact categorical chains, and
executed in Julia with RxInfer.jl [Bagaev et al., 2023]. The original program and its first follow-up layers established
the empirical setting: public-domain Mutopia score excerpts [Mutopia Project], registered synthetic masks, native
forward–backward audits, and an explicit distinction between preserved negative findings and verified gains [Friedman,
2026a, Active Inference Institute, 2026]. That earlier work exposed three unresolved issues that motivate the present
continuation. First, learned contextual weights fitted on a small number of works did not generalize cleanly to all
editions, and naive expansion of the feature set overfit. Second, ordered multi-cut dwell models either exploded in
state count for long intermediate durations or, when compressed with a shared prefix, diluted late true onsets through
a path-count bias. Third, extracting exact score clocks from LilyPond sources with meter changes was feasible for only
a subset of the remaining screening entries, leaving an explicit proof boundary rather than a complete automation
claim.
This manuscript reports a six-study continuation that addresses those issues through four research questions. RQ1:
can cross-validated multi-scale visible features repair onset and exit-cue generalization without pooling
historical comparators into fresh summaries? RQ2: can a multi-cut state graph compress long ordered
dwells while keeping inference exact and correcting the path-prior dilution mechanism? RQ3: which
remaining Mutopia editions admit meter-change-aware LilyPond clock proofs that match publisher
MIDI clocks exactly, and which remain blocked? RQ4: can every layer be reproduced across Python
versions with frozen protocols, native RxInfer chains, and independent audits, while retaining negative
and blocked findings? Each research question is answered with both a structural analysis and a frozen empirical
receipt; the formal statements explain why a mechanism should behave as observed, while the receipts record where
it does and where it does not.
5.1
Contributions
The continuation makes eight contributions, ordered from formal structure to empirical evidence, decision analysis,
and reproducibility:
1. Exact hazard geometry and compression. We define the flat telescoping onset hazard on an admissible
support Definition 1, prove the telescoping survival identity Lemma 1 and the induced uniform support prior
Proposition 1, define the run-length semi-Markov graph Definition 2, prove state-count invariance and the
compression threshold Proposition 2, Corollary 1, and prove posterior lumpability under a weight-preserving
path bijection Proposition 3. These results connect the algebra to the measured reduction from 660 and 564
per-pulse states to five states.
2. A mechanism and repair for multi-cut path dilution. We define the onset-conditioned feasible-path
prior Definition 3, prove that feasible completion sets nest as onsets move later Lemma 2, formalise the dilution
of unconditioned path-indexed priors Proposition 4, and show that its divergence from the uniform onset prior
is the log arithmetic-to-geometric mean ratio of feasible-path counts Corollary 2. A two-onset example isolates
the mechanism Example 1, and the empirical conditioned graph tests the repair.
3. Nested sparse multi-scale calibration with bounded odds. We formalise the regularized conditional-
logit cue model Definition 4, its objective eq. 12, the zero-weight nesting property Proposition 5, and a log-odds
cap that bounds how far calibration can move candidate odds relative to the baseline Proposition 6. We then
report held-out gains, regressions, and the stability of the selected feature across fresh folds.
4. Decision analysis of cut posteriors. We distinguish path-MAP and marginal-median decoders Definition
5, prove that marginal-median decoding minimizes expected Hamming cut loss while path-MAP maximizes
joint posterior mass Proposition 7, and give a three-event configuration where the two rules disagree Example
2. This explains why the empirical study reports both decoders rather than selecting a single leaderboard.
5. Meter-change-aware LilyPond clock proofs and additive layers. We define the frozen source-bound
proof certificate Definition 8, prove its soundness condition Proposition 9, extend it with grace-aware Definition
9, Proposition 10, Example 3 and split-witness Proposition 11, Example 4 certificates, define additive layers
Definition 10, and prove a layered soundness and monotonic accounting theorem Proposition 12, Theorem 1,
Corollary 3. Empirically, four parent screening entries, tracked Schubert D. 828 (extension I), four Chopin Op.
25/2 editions (extension II), and two Chopin Op. 10/5 editions (extension III) receive exact publisher-MIDI
clock matches; combined, 10/12 screening entries are verified and 2 remain blocked with concrete diagnostics,
without altering any frozen parent registry or engine.
6. Audit invariance and traceable numeric claims. We formalise frozen study receipts Definition 6, prove
that truth-poisoned packet reconstruction is invariant when packets are built from visible inputs only Proposi-
7

## Page 9

tion 8, delimit what that audit certifies Remark 2, and define the evidence registry and claim ledger that bind
every numeric token in the manuscript to a frozen artifact Definition 7.
7. Exact posterior and long-dwell evidence.
Six fresh studies execute 429 native RxInfer chains across
three seeds per work, with independent forward–backward errors at most 1.44e-15; targeted fixes restore three
preserved negatives, while every tradeoff or near-tie remains recorded in tables and figures.
8. An auditable, reproducible manuscript artifact. Every number in the text is checked against frozen JSON
receipts by an evidence registry, the manuscript is rendered through the pinned docxology/template pipeline
with auto-numbered formal blocks, cover artwork, graphical plates, and body figures, and the study stack is
integrated into the public repository without altering frozen protocols or the original release tag [Friedman,
2026b, Active Inference Institute, 2026].
5.2
Evidentiary stance
The paper treats negative results, near-ties, and blocked proof entries as first-class findings rather than as failures to
hide. Three methodological commitments follow. First, every empirical statement is tied to a protocol frozen before
execution, a native RxInfer chain checked against an independent Python recursion, and a truth-poisoned packet audit
Definition 6. Second, historical comparators and long-dwell works are isolated from training and selection so that
transfer claims cannot be contaminated by pooled summaries. Third, formal propositions state structural properties
of the implemented chains or declared decision rules; floating-point bounds and empirical counts are receipts for
those implementations, not universal mathematical guarantees Remark 3. These commitments follow broader calls
for transparent reporting, reproducible artifacts, and explicit separation of exploratory from confirmatory claims
[Nosek et al., 2015, Munafò et al., 2017, Morris et al., 2019, Wilkinson et al., 2016].
The remainder of the paper reviews related work (sec. 6), fixes notation and proves the formal results (sec. 7),
describes the operational methods and audit protocol (sec. 8), reports the six studies and their visual evidence
(sec. 9), interprets the findings, decoder tradeoffs and threats to validity (sec. 10), and documents reproducibility
and repository integration (sec. 11).
6
Related work
The continuation sits at the intersection of probabilistic state-space inference, symbolic music analysis, regularized
small-sample calibration, decision theory for structured posteriors, and reproducible proof-bound corpus engineering.
We review each strand in turn and close with a comparison that positions the present contribution relative to adjacent
modeling traditions (Table tbl. 1).
6.1
Bayesian state-space models and active inference
Active inference frames perception and action as approximate Bayesian inference under a generative model of obser-
vations and hidden states [Friston, 2010, Da Costa et al., 2020, Parr et al., 2022]. Discrete-state formulations use
categorical beliefs updated by exact or approximate message passing and connect naturally to hidden Markov and
semi-Markov models [Da Costa et al., 2020, Rabiner, 1989, Yu, 2010]. Our work shares the probabilistic, generative
emphasis of this literature but differs in scope: the models studied here are exact categorical state-space filters
specified in GNN for offline symbolic inference, not a full free-energy minimization account of action selection. The
recent active inference model of meter perception by Matthews et al. [Matthews et al., 2026] is closest in musical
motivation, since it treats meter as an inferred latent structure; music-psychological theories of meter, grouping and
expectation supply complementary constraints on what listeners predict and when [Lerdahl and Jackendoff, 1983,
Temperley, 2001, Huron, 2006, Tomic and Janata, 2008]. Our contribution isolates onset and tempo-cut inference
under explicit score masks and evaluates exact native chains rather than approximate cortical dynamics.
6.2
Factor graphs, hidden Markov models, and duration structure
Baum and Petrie [Baum and Petrie, 1966] introduced maximum-likelihood estimation for probabilistic functions of
finite-state Markov chains, and the forward–backward recursion remains the canonical exact smoother for latent
state sequences [Rabiner, 1989, Cappé et al., 2005]. Factor graphs and the sum-product algorithm provide a unifying
exact-inference language for chains, trees and beyond [Kschischang et al., 2001], while the Viterbi algorithm and its
later exposition select the single most probable state path rather than per-state marginals [Viterbi, 1967, Forney,
1973]. That distinction between joint-mode path decoding and coordinate-wise marginal decoding is not cosmetic;
8

## Page 10

we formalise it in Definition 5 and Proposition 7, and our studies report both decoders because they disagree on
specific works.
Standard HMMs encode duration implicitly through self-transition probabilities, which can induce geometric survival
bias when an event onset is represented as a first-passage hazard.
Hidden semi-Markov models make duration
structure explicit and allow non-geometric dwell distributions [Yu, 2010], a formulation also used in real-time audio-to-
score alignment where duration-focused state architectures balance temporal continuity with rational score positions
[Cont, 2010, Cuvillier and Cont, 2014]. GNN-MIDI’s flat telescoping hazard and run-length segment graph are exact-
chain instances of this idea: the hazard is time-inhomogeneous so that entry into the support is uniform Proposition
1, and ordered dwells are represented by segment states whose count is independent of dwell pulse length Proposition
2.
Different from general semi-Markov inference algorithms, our contribution isolates a compression-equivalence
condition Proposition 3 and an explicit diagnosis of path-prior dilution in shared-prefix multi-cut graphs Proposition
4, Corollary 2. RxInfer.jl [Bagaev et al., 2023] provides the reactive message-passing runtime used to execute the
categorical chains natively; independent Python forward–backward recursions provide the audit oracle.
6.3
Computational tempo, beat, and symbolic music inference
Bayesian tempo tracking treats tempo and rhythmic quantization as latent-variable inference over temporal grids
[Cemgil and Kappen, 2003], while perceptual studies of metric structure show that listeners internalize beat and
meter as predicted temporal frameworks [Tomic and Janata, 2008, Lerdahl and Jackendoff, 1983, Temperley, 2001].
Audio-based beat tracking and tempo estimation combine signal features with dynamic programming or learned
models [Ellis, 2007, Böck et al., 2016, Müller, 2015], and music information retrieval provides broader evaluation and
application context for beat, tempo and structure estimation [Schedl et al., 2014]. Score-informed audio processing
couples symbolic score information with audio evidence for separation, alignment and performance analysis [Ewert
et al., 2014]. These systems are evaluated on acoustic waveforms or audio-derived features, whereas the present study
evaluates exact symbolic state-space inference from masked note lanes and publisher score cues. The two settings are
complementary: audio models must estimate features under recording noise, while symbolic score models can test
exact posterior geometry and proof-bound score clocks. For ensemble timing, feedback-correction and joint-action
studies show how musicians coordinate under delay and leadership changes [Wing et al., 2014, Demos et al., 2019,
Timmers et al., 2014]; our synthetic mask protocol is not a model of human performance, but it shares the emphasis
on timing recovery under partial observation and delayed evidence.
6.4
Calibrated symbolic features, selection bias, and small-sample inference
The contextual feature models use regularized conditional logit to combine baseline likelihoods with standardized
visible features [McFadden, 1974]. Regularization and cross-validation are standard tools for controlling overfitting
[Hastie et al., 2009, Arlot and Celisse, 2010], but model selection on small numbers of groups can bias performance
estimates when selection and evaluation reuse the same folds [Varma and Simon, 2006]. Our nested sparse selection
protocol responds to this concern by scoring candidate features inside an inner leave-one-work-out loop on training
works only, then fitting the chosen feature on training masks; historical comparators and long-dwell works are never
included in selection or fitting. The clip operation in eq. 11 plays a dual role: it stabilizes log-odds under standardized
features and yields the explicit odds-shift bound of Proposition 6. This is a modest methodological contribution, but
it explains why joint ten-feature fitting degrades while nested single-feature selection generalizes, and it makes the
failure modes visible rather than hiding them in a single aggregate score.
6.5
Decision theory for structured posteriors
Structured posteriors over cut configurations invite at least two natural decisions: choose the complete hypothesis of
highest posterior probability, or choose each cut event according to its marginal posterior. The first is the Viterbi-style
joint-mode principle [Viterbi, 1967, Forney, 1973]; the second is the coordinate-wise Bayes rule for Hamming loss, a
special case of separable decision problems under expected loss. Information-theoretic tools also make prior distortions
transparent: the Kullback–Leibler divergence from uniform is nonnegative and vanishes only when the induced prior
is uniform [Cover and Thomas, 2006], which is exactly the quantity that separates an unconditioned path-indexed
prior from the feasibility-conditioned prior in Corollary 2. Our treatment differs from standard expositions by tying
these general facts to the concrete failure modes observed in symbolic dwelling inference: late-onset dilution under
equal path weights, and decoder disagreement that flips exact-recovery counts even when posterior probabilities are
stable.
9

## Page 11

6.6
Proof-bound corpora, reproducible artifacts, and negative results
Mutopia Project editions and LilyPond source files provide public-domain or openly licensed symbolic scores with
publisher-supplied MIDI [Mutopia Project, LilyPond Project, MIDI Association, 2026]. Parsing LilyPond reliably
requires handling duration carry, simultaneous voices, repeats, tuplets, grace notes, and meter changes; LilyPond
deliberately gives grace notes zero logical time while rendering each with a shortened MIDI duration [LilyPond Project,
2026]. When a score edition defeats a linear parser, claiming a verified clock would be misleading. We therefore
retain an explicit proof registry in which unsupported entries carry concrete blockers and additive extensions leave
parent registries byte-identical Definition 10, Theorem 1. More broadly, simulation studies benefit from explicit aims,
data-generating mechanisms, and performance measures [Morris et al., 2019], and reproducible science depends on
transparent reporting, open artifacts, and preservation of negative findings [Nosek et al., 2015, Munafò et al., 2017].
Our evidence registry, pinned protocol digests, truth-poisoned audits, and template-rendered manuscript apply these
principles to a small symbolic-music program [Friedman, 2026b], reflecting the FAIR principles of findable, accessible,
interoperable, and reusable research objects [Wilkinson et al., 2016].
Table 1: Comparative positioning of adjacent modeling traditions. Each row names the tradition, its latent timing
representation, inference style, observation regime, and the specific relation to the present continuation.
Modeling tradition
Latent timing representation
Inference
Observations
Relation to this continuation
HMM
forward–backward
[Baum and Petrie,
1966, Rabiner, 1989,
Cappé et al., 2005]
Finite-state Markov chain with
implicit geometric durations
Exact
smoothing
and
marginal
posteriors
Sequence
observations
Supplies exact recursion and
marginal decoder logic; geometric
sojourn bias motivates
telescoping hazards
Viterbi path
decoding [Viterbi,
1967, Forney, 1973]
Same latent chain, single best
state path
Joint-mode
dynamic
program-
ming
Sequence
observations
Formal ancestor of path-MAP
decoding; contrasted with
marginal-median Hamming risk
in Proposition 7
Semi-Markov and
duration-focused
alignment [Yu, 2010,
Cont, 2010, Cuvillier
and Cont, 2014]
Explicit dwell distributions or
duration states
Exact or
approxi-
mate
message
passing
Audio or
score-aligned
features
Motivates explicit dwell structure;
contrasted with run-length
segment compression independent
of pulse length
Audio beat and
tempo tracking
[Ellis, 2007, Böck
et al., 2016, Müller,
2015, Cemgil and
Kappen, 2003]
Beat or tempo grid inferred
from acoustic features
Dynamic
program-
ming,
particle or
Monte
Carlo
inference
Audio
waveform or
onset features
Complementary observation
regime; this paper studies exact
symbolic inference from masked
visible cues
Active inference and
music cognition
[Friston, 2010, Parr
et al., 2022,
Matthews et al.,
2026, Lerdahl and
Jackendoff, 1983,
Huron, 2006, Tomic
and Janata, 2008]
Generative latent states with
precision-weighted prediction
Variational
or exact
message
passing
Behavioral,
neural or
symbolic
Motivates latent meter and
expectation; not a perceptual or
social model of performance
GNN-MIDI
continuation (this
work)
Flat telescoping hazard,
run-length dwell segments,
feasibility-conditioned
multi-cut paths, nested sparse
features
Exact
native
RxInfer
chains
audited
against
Python
forward–
backward
Masked
symbolic note
lanes and
bounded score
brackets
Adds structural propositions,
decoder analysis, proof-bound
clocks and frozen reproducibility
receipts
10

## Page 12

7
Formal setting and notation
We index score pulses by integers 𝑡= 0, … , 𝑇−1 on the coarsest grid that contains all admissible cuts, and express
durations in quarter notes. For a given work and mask, let 𝑆= {𝑠1 < ⋯< 𝑠𝐾} ⊆{1, … , 𝑇−1} be the admissible
onset support after applying the registered meter, bar, two-bar, four-bar and eight-bar phase constraints. Hidden
tempo and meter truth are not observed by any inference component; the only inputs are visible capped note lanes,
the mask, and the score timing bracket. Every number appearing in the empirical summaries is either a typed fact
extracted from the frozen JSON evidence or an explicit entry of the claim ledger, as formalised in Definition 7.
Axiom 1 (Visible-cue suﬀiciency). All features, onset hazards, dwell-path priors, and model-selection scores are
functions of visible note cues, the registered mask, and the fixed score timing bracket. Hidden tempo and meter
truth, hidden note entries, and future lane content are never inputs to inference, calibration, or selection.
7.1
Onset hazards, exact compression, and the visible-cue axiom
Definition 1 (Admissible support and flat telescoping hazard). Let 𝑆= {𝑠1 < ⋯< 𝑠𝐾} and let 𝑘(𝑡) = |{𝑠∈
𝑆∶𝑠≥𝑡}| be the remaining support count at pulse 𝑡. The flat telescoping onset hazard from the initial state into
the onset-entry state is
ℎ𝑡= {1/𝑘(𝑡),
𝑡∈𝑆,
0,
𝑡∉𝑆,
(1)
with initial-state self-loop probability 1 −ℎ𝑡. Every non-initial scheduled dwell transition is deterministic between
segment states, so the hazard is the only stochastic entry mechanism into the onset support.
The telescoping identity that drives the uniform prior is worth isolating because it reappears in the closed-form
dilution divergence below.
Lemma 1 (Telescoping survival identity). For integers 1 ≤𝑖≤𝐾,
𝑖−2
∏
𝑗=0
(1 −
1
𝐾−𝑗) = 𝐾−𝑖+ 1
𝐾
.
(2)
Proof. Each factor equals (𝐾−𝑗−1)/(𝐾−𝑗); canceling numerators against denominators across consecutive factors
leaves (𝐾−𝑖+ 1)/𝐾. □
Proposition 1 (Flat telescoping hazards yield a uniform support prior). Under Definition 1, the probability
that the chain enters the onset state at support point 𝑠𝑖is
Pr(𝑇= 𝑠𝑖) =
1
𝐾−𝑖+ 1
𝑖−2
∏
𝑗=0
(1 −
1
𝐾−𝑗) = 1
𝐾= 1
|𝑆|
(3)
for every 𝑖= 1, … , 𝐾.
Entry is therefore uniform over the admissible support and does not add any publisher
coordinate bit beyond 𝑆.
Proof. Entry at 𝑠𝑖requires survival through 𝑠1, … , 𝑠𝑖−1 and entry hazard ℎ𝑠𝑖= 1/(𝐾−𝑖+ 1) at 𝑠𝑖. Substituting
Lemma 1 into the product in eq. 3 leaves 1/(𝐾−𝑖+1)⋅(𝐾−𝑖+1)/𝐾= 1/𝐾. The implementation realizes the same
hazard on paired parity states in coupled_midi/flat_prior.py, and the reference recursion verifies the uniform
marginal on every study packet. □
Definition 2 (Run-length semi-Markov graph). Let 𝑅ordered tempo rates 𝑟0, … , 𝑟𝑅−1 define 𝐷= 𝑅−2
ordered dwell intervals with positive pulse lengths 𝐿1, … , 𝐿𝐷. For each admissible onset 𝑠∈𝑆, define offsets 𝑜0 = 0
and 𝑜𝑗= ∑
𝑗
𝑖=1 𝐿𝑖for 𝑗= 1, … , 𝐷, and one segment state (𝑠, 𝑗) for each 𝑗= 0, … , 𝐷. The segment (𝑠, 𝑗) is active from
pulse 𝑠+ 𝑜𝑗until the scheduled cut at 𝑠+ 𝑜𝑗+1 (or the final regime for 𝑗= 𝐷); transitions advance deterministically
from (𝑠, 𝑗) to (𝑠, 𝑗+ 1) only at pulse 𝑡= 𝑠+ 𝑜𝑗+1, and otherwise remain in the same segment state. The initial state
enters (𝑠, 0) at pulse 𝑠with the telescoping hazard eq. 1.
Proposition 2 (State count is independent of dwell pulse length). The run-length graph of Definition 2 has
𝑁run = 1 + |𝑆|(𝑅−1)
(4)
11

## Page 13

states, independent of the dwell pulse lengths 𝐿1, … , 𝐿𝐷. For the single-dwell ordered sequence (𝑅= 3, 𝐷= 1, length
𝐿) used in the long-dwell study, the expanded per-pulse flat graph has 𝑁exp = 2𝐿+ 4 states, so the compression
ratio is
𝜌(𝐿) = 𝑁exp
𝑁run
= 2𝐿+ 4
1 + 2|𝑆|.
(5)
Proof. The initial state contributes one state. For each of the |𝑆| admissible onsets, there is one segment state for
each of the 𝐷+ 1 = 𝑅−1 segments (𝑠, 0), … , (𝑠, 𝐷); hence 𝑁run = 1 + |𝑆|(𝑅−1). The single-dwell expanded graph
uses two parity states per dwell pulse and four boundary states, giving 2𝐿+ 4; neither count depends on 𝐿for the
run-length graph. Substituting the long-dwell corpus values reproduces the reported counts 660 and 564 expanded
states versus five run-length states. □
Corollary 1 (Compression threshold and linear growth). For the single-dwell sequence of Proposition 2 with
support size 𝐾= |𝑆| and integer dwell length 𝐿≥1, the run-length graph has strictly fewer states than the expanded
graph exactly when 𝐿≥max(1, 𝐾−1). For fixed 𝐾, the ratio 𝜌(𝐿) of eq. 5 is aﬀine and strictly increasing in 𝐿.
Proof. By eq. 4, 𝑁run < 𝑁exp is equivalent to 1 + 2𝐾< 2𝐿+ 4, or 𝐿> 𝐾−3/2. For integer 𝐿≥1 this is
𝐿≥max(1, 𝐾−1). The derivative of 𝜌(𝐿) with respect to 𝐿is 2/(1 + 2𝐾) > 0, and 𝜌is aﬀine. □
Proposition 3 (Run-length marginalization preserves exact onset posteriors). Suppose that for every
admissible onset 𝑠, the map from expanded per-pulse paths starting at 𝑠to segment paths of Definition 2 is a
weight-preserving bijection: each expanded path visits the segment states in the same order as its image, matched
paths carry equal prior probability, and every emission factor depends only on the pulse index and the segment state,
including any scheduled cut-frame attack factor. Then summing path likelihoods over the expanded paths that map
to each segment path yields the same complete-path likelihoods, the same normalizing constant and the same onset
marginal posterior as the expanded graph.
Proof. Fix an onset 𝑠and a visible observation sequence. By the bijection hypothesis, for each segment path 𝜎
beginning at onset 𝑠there is exactly one expanded path 𝑧(𝜎) with the same prior probability and the same product
of emission factors. Hence the unnormalized posterior weight of 𝜎in the compressed graph equals ∑𝑧∶𝜋(𝑧)=𝜎𝑝(𝑧, 𝑦)
in the expanded graph, term by term. Summing over all paths with onset 𝑠gives identical onset likelihoods; dividing
by the common sum over 𝑠∈𝑆gives identical onset marginals. Computational audits across seven prior works
report a maximum absolute onset-posterior difference of 1.67e-16, and the property is asserted by the unit tests for
the compressed graph. □
7.2
Multi-cut dwell paths, feasibility, and dilution
Definition 3 (Onset-conditioned feasible-path prior). Let 𝑅≥4 ordered rates define 𝑚= 𝑅−2 intermediate
stages, with candidate dwell sets 𝐷𝑗(positive pulse counts) and proper branch weights 𝜋𝑗(𝑏) summing to one over
𝐷𝑗for each stage 𝑗= 1, … , 𝑚. For onset 𝑠∈𝑆and bracket end 𝐸, a branch path 𝑏= (𝑏1, … , 𝑏𝑚) is feasible when
𝑠+
𝑚
∑
𝑗=1
𝑑𝑗,𝑏𝑗≤𝐸−1.
(6)
Define the per-onset normalizer 𝑍(𝑠) = ∑𝑏feasible ∏
𝑚
𝑗=1 𝜋𝑗(𝑏𝑗) and the onset-conditioned prior
Pr(𝑇= 𝑠, 𝐵= 𝑏) = 1
|𝑆|
∏
𝑚
𝑗=1 𝜋𝑗(𝑏𝑗)
𝑍(𝑠)
1{𝑠+
𝑚
∑
𝑗=1
𝑑𝑗,𝑏𝑗≤𝐸−1}
(7)
for feasible pairs (𝑠, 𝑏), and zero otherwise. The onset marginal is uniform 1/|𝑆| and the conditional branch distribu-
tion sums to one for every onset by construction.
The next lemma makes explicit a monotonicity that is implicit in eq. 6: moving an onset later can only shrink its
feasible completion set.
Lemma 2 (Feasibility sets are nested in the onset). Let 𝑠< 𝑡be support points in 𝑆, and let 𝐵feas(𝑠) and
𝐵feas(𝑡) be the branch paths satisfying eq. 6 at onsets 𝑠and 𝑡respectively. Then
𝐵feas(𝑡) ⊆𝐵feas(𝑠),
𝐹(𝑡) ≤𝐹(𝑠),
𝑍(𝑡) ≤𝑍(𝑠)
(8)
12

## Page 14

for nonnegative branch weights, with strict inequality in 𝑍whenever some positive-weight path is feasible at 𝑠but
not at 𝑡.
Proof.
If 𝑏∈𝐵feas(𝑡) then 𝑡+ ∑𝑗𝑑𝑗,𝑏𝑗≤𝐸−1.
Since 𝑠< 𝑡, also 𝑠+ ∑𝑗𝑑𝑗,𝑏𝑗< 𝑡+ ∑𝑗𝑑𝑗,𝑏𝑗≤𝐸−1, so
𝑏∈𝐵feas(𝑠). Counting the finite set 𝐵feas gives 𝐹(𝑡) ≤𝐹(𝑠), and summing nonnegative weights over the nested sets
gives 𝑍(𝑡) ≤𝑍(𝑠); a positive-weight path in 𝐵feas(𝑠) ∖𝐵feas(𝑡) adds strictly to 𝑍(𝑠). □
Proposition 4 (Path-count dilution under an unconditioned path-indexed prior). Suppose an uncondi-
tioned shared-prefix graph assigns every feasible complete path (𝑠, 𝑏) equal prior weight, or equivalently normalizes
path weights globally rather than per onset, so that onset 𝑠admits 𝐹(𝑠) feasible branch paths. Then the induced
onset marginal is
Pr(𝑇= 𝑠) =
𝐹(𝑠)
∑𝑠′∈𝑆𝐹(𝑠′).
(9)
Whenever an early alias 𝑠alias precedes a late true onset 𝑠true and 𝐹(𝑠alias) > 𝐹(𝑠true), the induced prior favors the
alias by the ratio 𝐹(𝑠alias)/𝐹(𝑠true) even when onset-level emissions are equal. By Lemma 2, strict favoritism arises
automatically whenever the late onset loses at least one positive-weight feasible path to the bracket boundary.
Proof. Summing equal path weights over the 𝐹(𝑠) feasible paths beginning at 𝑠gives onset mass proportional to
𝐹(𝑠); dividing by the total number of feasible paths gives eq. 9. In Definition 3, by contrast, the factor 1/|𝑆| is
assigned before conditioning and 𝑍(𝑠) normalizes within each onset, so summing eq. 7 over feasible 𝑏gives exactly
1/|𝑆| for every 𝑠. The ratio statement and its automatic occurrence follow from Lemma 2. □
Corollary 2 (Divergence from uniform measures path-count dilution). Assume 𝐹(𝑠) > 0 for every 𝑠∈𝑆,
let 𝐾= |𝑆|, and let 𝐴(𝐹) =
1
𝐾∑𝑠∈𝑆𝐹(𝑠) and 𝐺(𝐹) = (∏𝑠∈𝑆𝐹(𝑠))
1/𝐾be the arithmetic and geometric means of
the feasible-path counts. Then the Kullback–Leibler divergence of the unconditioned onset marginal 𝑝𝐹from the
uniform prior is
𝐷KL(Unif𝐾‖ 𝑝𝐹) = ∑
𝑠∈𝑆
1
𝐾log
1/𝐾
𝐹(𝑠)/ ∑𝑠′ 𝐹(𝑠′) = log 𝐴(𝐹)
𝐺(𝐹) ≥0,
(10)
with equality if and only if 𝐹is constant on 𝑆.
Proof. Substituting 𝑝𝐹(𝑠) = 𝐹(𝑠)/ ∑𝑠′ 𝐹(𝑠′) and ∑𝑠′ 𝐹(𝑠′) = 𝐾𝐴(𝐹) gives
1
𝐾∑𝑠log(𝐴(𝐹)/𝐹(𝑠)) = log 𝐴(𝐹) −
1
𝐾∑𝑠log 𝐹(𝑠) = log(𝐴(𝐹)/𝐺(𝐹)). The arithmetic–geometric mean inequality gives nonnegativity with equality if
and only if all 𝐹(𝑠) coincide [Cover and Thomas, 2006]. □
Example 1 (Two-onset dilution). If 𝑆= {𝑠1, 𝑠2} with 𝐹(𝑠1) = 2 and 𝐹(𝑠2) = 1, the unconditioned path-indexed
prior of Proposition 4 assigns onset probabilities 2/3 and 1/3, whereas the feasibility-conditioned prior of Definition
3 assigns 1/2 to each onset. The 2 ∶1 ratio is pure path-count bias, independent of visible evidence.
Remark 1 (What feasibility conditioning changes). Feasibility conditioning changes only how path prior mass
is allocated across completing branches within each onset; it leaves the onset marginal uniform at 1/|𝑆| and does
not add visible evidence. Likelihood ratios from visible cues can therefore still favor an early alias, as the preserved
seed-47 near-tie in the results shows.
The distinction between eq. 9 and eq. 7 explains the multi-cut negative and its repair. In the preceding shared-
prefix graph, early aliases combined with all dwell hypotheses while late true onsets near the bracket end fitted far
fewer paths; flat arms consequently showed mean true-cut probabilities 0.123–0.301 and geometric arms near 0.000.
Replacing the global path prior by eq. 7 raised Chopin mean true-onset probability from 0.251–0.253 to 0.492 and
Schumann to 0.508, while the seed-47 Chopin alias near-tie at 0.480 remained recorded. fig. 4 visualizes the hazard,
geometric-collapse and conditioning contrasts.
13

## Page 15

Figure 4: Hazard geometry, geometric survival bias, and feasibility conditioning. A: Entry mass over an admissible
support under a flat telescoping hazard (uniform 1/|𝑆|) versus a constant geometric hazard, which decays toward
the right edge. B: Frozen long-dwell study means on a logarithmic scale: flat compressed onset probability 0.498 for
both Grieg Op. 65/6 and Naujalis Op. 7 versus geometric compressed probabilities 0.0079 and 0.0001. C: Frozen
multi-cut means before and after feasibility conditioning for Chopin Op. 28/4 and Schumann Op. 48/5; bars show
mean true-onset posterior over three seeds and horizontal marks show mean posterior mass on true cuts.
7.3
Calibrated visible features and bounded evidence
Definition 4 (Regularized conditional-logit cue model). For a candidate set 𝐶(admissible onsets or onset–
exit pairs) and a standardized visible feature vector 𝑧𝑐∈ℝ𝐹computed from masked note cues, let log 𝑏𝑐be the
baseline log weight from the flat prior and attack factors, let 𝛽∈ℝ𝐹be feature weights (with 𝛽𝑓≥0 in the primary
nonnegative policy), and let 𝑐> 0 be a log-odds cap. The conditional probability of candidate 𝑐given mask 𝑀is
𝑝𝛽(𝑐∣𝑀) =
exp(log 𝑏𝑐+ clip(𝛽⊤𝑧𝑐, −𝑐, 𝑐))
∑𝑐′∈𝐶exp(log 𝑏𝑐′ + clip(𝛽⊤𝑧𝑐′, −𝑐, 𝑐)),
(11)
and weights minimize the L2-regularized objectivê
𝛽= arg min
𝛽≥0 {−1
𝑁
𝑁
∑
𝑖=1
log 𝑝𝛽(𝑐∗
𝑖∣𝑀𝑖) + 𝜆
2 ‖𝛽‖2
2} .
(12)
The primary onset policy performs nested leave-one-work-out selection over candidate single features inside each
training fold, maximizing inner exact count and then mean true-onset probability; the selected feature is refitted by
eq. 12 on training masks only.
Proposition 5 (Zero prospective weights recover the nested baseline). Setting 𝛽𝑓= 0 for every prospective
multi-scale feature 𝑓∈{act4, atk8, atk16, pc8, pc16, rest4} makes every context factor exp(clip(0, −𝑐, 𝑐)) = 1, so eq. 11
reduces exactly to the baseline flat-onset or calibrated-dwell posterior. A sparse single-feature fit is the restriction
of eq. 12 to one nonzero coordinate.
14

![page15_img1.png](images/page15_img1.png)

## Page 16

Proof. With all prospective coordinates zero, the clipped linear term is zero and exp(0) = 1, leaving the baseline
softmax weights 𝑏𝑐/ ∑𝑐′ 𝑏𝑐′; setting all but one coordinate to zero yields the corresponding single-feature restriction.
Unit tests verify that zero-weight extended arms reproduce the original calibrated-dwell packet exactly. □
Proposition 6 (Clipping bounds the calibration odds shift). For any candidate pair 𝑐, 𝑐′ ∈𝐶and any weight
vector 𝛽∈ℝ𝐹, the conditional-logit model of Definition 4 satisfies
𝑒−2𝑐≤𝑝𝛽(𝑐∣𝑀) / 𝑝𝛽(𝑐′ ∣𝑀)
𝑏𝑐/ 𝑏𝑐′
≤𝑒2𝑐.
(13)
Proof. Dividing eq. 11 for 𝑐by the same expression for 𝑐′ gives (𝑏𝑐/𝑏𝑐′) exp(clip(𝛽⊤𝑧𝑐, −𝑐, 𝑐) −clip(𝛽⊤𝑧𝑐′, −𝑐, 𝑐)).
Each clipped term lies in [−𝑐, 𝑐], so their difference lies in [−2𝑐, 2𝑐] and its exponential in [𝑒−2𝑐, 𝑒2𝑐]. □
7.4
Decision rules for cut posteriors
A posterior over complete paths induces a distribution over cut configurations, and different quadratic or point
estimators of that posterior need not agree. The following formalisation explains why the study reports path-MAP,
marginal-median and exact-cut recovery separately.
Definition 5 (Cut-event indicators, path-MAP, and marginal-median decoders). Let ℰbe a finite family
of binary cut events (for example, for each ordered cut index and grid threshold, the event that the cut lies at or
before that threshold), and let 𝑋∈{0, 1}ℰcollect their indicators. A complete hypothesis 𝜉induces an indicator
vector 𝑋(𝜉) and has posterior probability 𝑝(𝜉∣𝑀); let 𝑝(𝑥∣𝑀) = ∑𝜉∶𝑋(𝜉)=𝑥𝑝(𝜉∣𝑀) be the induced posterior on
indicator vectors, and write 𝑝𝑒= Pr(𝑋𝑒= 1 ∣𝑀) for the marginal of event 𝑒. The path-MAP decoder returns a
posterior-mode hypothesis 𝜉MAP ∈arg max𝜉𝑝(𝜉∣𝑀) together with its configuration 𝑋(𝜉MAP); the marginal-median
decoder returns 𝑥MM
𝑒
= 1 if 𝑝𝑒> 1/2, 0 if 𝑝𝑒< 1/2, and any tie choice when 𝑝𝑒= 1/2.
Proposition 7 (Marginal-median decoding minimizes expected Hamming cut loss). For the cut-event
posterior of Definition 5 and any deterministic configuration 𝑥∈{0, 1}ℰ, the expected Hamming loss 𝐿H(𝑥, 𝑋) =
∑𝑒∈ℰ|𝑥𝑒−𝑋𝑒| is
𝔼[𝐿H(𝑥, 𝑋) ∣𝑀] = ∑
𝑒∈ℰ
[𝑥𝑒(1 −𝑝𝑒) + (1 −𝑥𝑒)𝑝𝑒] = ∑
𝑒∈ℰ
𝑝𝑒+ ∑
𝑒∈ℰ
𝑥𝑒(1 −2𝑝𝑒).
(14)
The marginal-median decoder of Definition 5 minimizes this expected loss coordinate by coordinate, with minimum
value ∑𝑒min(𝑝𝑒, 1 −𝑝𝑒). Path-MAP maximizes the joint posterior mass 𝑝(𝜉∣𝑀) over complete hypotheses instead
and therefore need not minimize expected Hamming loss; the two decoders can select different configurations.
Proof. Linearity of expectation gives the first two equalities in eq. 14. Each term depends on a single coordinate
𝑥𝑒: setting 𝑥𝑒= 1 contributes 1 −𝑝𝑒and setting 𝑥𝑒= 0 contributes 𝑝𝑒, so the minimum is attained at 𝑥𝑒= 1
when 𝑝𝑒> 1/2, at 𝑥𝑒= 0 when 𝑝𝑒< 1/2, and ties are immaterial; summing gives ∑𝑒min(𝑝𝑒, 1 −𝑝𝑒). Path-MAP
optimizes the joint objective max𝜉𝑝(𝜉∣𝑀), which is not separable across cut events and has no reason to agree
with the coordinate-wise optimum; Example 2 exhibits a disagreement in which both a hypothesis-level mode and
its induced indicator configuration differ from the marginal-median vector. □
Example 2 (Path-MAP and marginal-median decoders can disagree). Let three binary cut events have
positive posterior mass only on configurations 100, 011, and 111, with weights proportional to 4, 3, and 2. The
probabilities are 4/9, 3/9, and 2/9; the coordinate marginals are 6/9 (for the first coordinate, from 100 and 111)
and 5/9 (for each of the second and third, from 011 and 111). Every marginal exceeds 1/2, so the marginal-median
decoder returns 111 with posterior mass 2/9, whereas the path-MAP decoder returns 100 with posterior mass 4/9.
The two decoders therefore disagree, and each is optimal for its own loss.
7.5
Frozen evidence, truth-poisoning invariance, and the claim ledger
Definition 6 (Frozen protocol and audit receipt). A study receipt is frozen when (i) SHA-256 digests of source
code, GNN model, protocol, and regression inputs are recorded before execution; (ii) an independent truth-poisoned
packet in which hidden tempo and meter truth are replaced by None reproduces the packet bit-identically; (iii) every
native RxInfer posterior agrees with an independent Python forward–backward recursion within tolerance 1e-6; and
(iv) outputs are byte-identical across Python 3.14 and 3.15, including rendered waveform and MIDI bytes where
present.
15

## Page 17

Proposition 8 (Truth-poisoning invariance under visible-cue suﬀiciency).
Suppose an inference study
constructs each native packet through a function 𝐼(𝑀, 𝐵, 𝑃) of the mask 𝑀, the score timing bracket 𝐵, and frozen
protocol constants 𝑃alone, and let 𝐻denote hidden tempo and meter truth. Replacing every field of 𝐻by None
leaves the transition matrices, emission rows and every posterior marginal of Axiom 1 unchanged. Consequently, if the
truth-poisoned packet reconstruction is bit-identical to the original packet, the implementation’s packet constructor
does not depend on the poisoned truth fields.
Proof. Under Axiom 1, the constructor 𝐼does not take 𝐻as an argument. Substituting None for every field of 𝐻
therefore leaves every transition matrix 𝐴𝑡and emission row ℓ𝑡identical term by term, and exact message passing
on identical factors returns identical posterior distributions. Bit-identity of reconstructed packet bytes for the two
inputs is the direct observational consequence at the packet boundary. □
Remark 2 (What truth poisoning does and does not certify). A bit-identical truth-poisoned packet certifies
non-dependence of the audited packet constructor on the poisoned hidden-truth fields; it is not a proof that no
downstream analysis script reads hidden truth. The full audit chain therefore pairs truth poisoning with frozen
source hashes, isolated external comparators, and independent forward–backward recomputation.
Definition 7 (Evidence registry and claim ledger).
An evidence registry maps every numeric token in
manuscript prose, tables, captions, and figure alternative text to either (i) a typed fact extracted from a frozen
artifact under data/evidence/ or project configuration, or (ii) an explicit claim-ledger entry whose declared artifact
path exists inside the project and whose value or bounded rounded variant matches the token. Validation passes
only when every token resolves, every declared source path exists, and no strict-zone token is unresolved.
7.6
Meter-proof certificates and additive proof layers
Definition 8 (Meter-change-aware LilyPond clock proof). A clock proof for a Mutopia edition is a certificate
containing the locked LilyPond source SHA-256, literal source line numbers and tokens, parsed playback segments
with rational quarter-note durations, a declared meter timeline with bar checks validated against each meter segment,
the computed tempo-event sequence in score quarters and beats per minute, and the corresponding publisher MIDI
set_tempo clock. A proof is registered only when every source, meter, duration, and tempo check passes; otherwise
the entry remains explicitly still_unsupported_no_registered_proof with a concrete blocker.
Proposition 9 (Source-bound proof soundness). If a clock-proof certificate passes its source SHA-256 and
literal-line checks, every declared meter segment sums to whole bars of its declared meter length, and its computed
tempo-event sequence equals the publisher MIDI set_tempo sequence at every tempo change, then on the registered
score span the source-derived clock and the publisher MIDI clock agree at every change. Failure of any check blocks
registration.
Proof sketch. The SHA-256 check binds the parsed text to the registered edition; literal line checks ensure the
documented tokens are present at the recorded locations. Rational duration summation computes score positions
independently of playback speed, and meter bar checks verify that the linear voice is consistent with the declared
meter segments. Tempo events read from the verified score span are then compared tuple-by-tuple with the publisher
MIDI tempo events; equality at every change establishes clock agreement on the registered span, and any failed
precondition invalidates the certificate. □
Definition 9 (Grace-aware clock certificate). A grace-aware clock certificate extends Definition 8 by recording
when an active tempo directive immediately precedes a grace note with no intervening note event. Let 𝑝main be the
notated main-beat position in quarters, let 𝑔be the grace note’s actual notated duration under the enclosing tuplet
scaling, and let 𝜆be LilyPond’s MIDI grace-length factor. The certificate records 𝑝grace, 𝑔, 𝜆, the source lines proving
adjacency, and the publisher MIDI event matched at 𝑝grace; all other tempo events use direct notated positions.
Proposition 10 (Performed position of a grace-attached tempo event). Under Definition 9 and LilyPond’s
documented MIDI grace rule 𝜆= 1/4, the performed tempo position is
𝑝grace = 𝑝main −𝜆𝑔,
(15)
with 𝑔= 1/3 quarter for a carried eighth note under a 2/3 tuplet, so 𝑝grace = 806/3 −1/12 = 3223/12 quarters for
the Chopin Op. 25/2 event. A certificate is compatible with the publisher clock when the event position and rate
lie within the declared cross-check tolerance.
Proof sketch. LilyPond grace notes occupy no logical score time but are rendered in MIDI with length 𝜆times
their notated duration. Because the tempo directive precedes the grace note with no intervening note, its performed
16

## Page 18

onset is shifted earlier by exactly 𝜆𝑔from the following main beat; substituting the registered rational durations
gives the claimed position and reduces agreement to the existing tolerance check. □
Example 3 (Worked grace-aware event for Chopin Op. 25/2). The carried eighth-note grace has actual
duration 𝑔= (1/2)(2/3) = 1/3 quarter after the 2/3 tuplet ratio; its MIDI grace length is 𝜆𝑔= (1/4)(1/3) = 1/12
quarter. From main beat 𝑝main = 806/3 quarters, eq. 15 gives 𝑝grace = 3223/12 quarters; the publisher MIDI event
at 268.578125 quarters differs by 0.005208 quarter, inside the 0.06-quarter tolerance.
Definition 10 (Additive proof-extension layer). An additive proof-extension layer 𝐿𝑘is a hash-pinned registry
and verifier that leaves every prior registry and proof engine byte-identical, partitions new entries by explicit proof
status, and records which prior diagnostic probes (if any) are superseded. The combined verified set is the union of
parent and layer-verified entries; diagnostic probes are never counted as proofs unless re-registered as verified entries
in a later layer.
Proposition 11 (Split-witness soundness for constant-meter clocks).
Suppose a certificate supplies (i)
score/bar witness voices that validate the declared constant meter over whole bars, and (ii) a tempo-control witness
voice whose parsed directive positions, together with any declared initial tempo, match the publisher MIDI tempo
sequence at every change within tolerance. Then the source-bound clock is certified on the declared score span even
when the tempo-control witness is not itself bar-aligned, provided the witness is explicitly labelled as a control voice
and its events lie within the score span.
Proof sketch. The score/bar witnesses establish the meter timeline and total score span independently of the
control voice. The control witness is used only to locate tempo directives; exact cross-checking against the publisher
MIDI sequence establishes clock agreement at every change on that span, and any missing or out-of-span event
invalidates the certificate. □
Example 4 (Worked split-witness account for Chopin Op.
10/5).
Both editions have score witnesses
166 + 4 = 170 quarters (85 bars of 2/4) and a tempo-control witness with 40 visibility-preserving directives plus
an initial 116 BPM MIDI-block directive. Matching all 41 publisher MIDI events establishes clock soundness under
Proposition 11 while the control voice remains explicitly non-bar-aligned.
Proposition 12 (Monotonic count accounting across additive layers). If layers 𝐿1, … , 𝐿𝑚each preserve
their parent registry hashes and report disjoint verified work identifiers, then screening verification counts add by
layer, blocked counts are the screening total minus verified screening entries, and no prior verified entry can be lost
by adding a layer.
Proof. Each layer verifies its parent hash and evaluates its own entries against locked sources; by disjointness the
verified identifier sets are pairwise disjoint, so cardinalities add. A previously verified entry belongs to the parent
set and remains verified because the parent registry is immutable, and blocked count is the complement in the fixed
screening roster. □
Theorem 1 (Soundness and monotonic accounting of layered proof extensions). Suppose layers 𝐿1, … , 𝐿𝑚
preserve every parent registry and engine hash; every verified entry in each layer satisfies either direct source-bound
soundness Proposition 9 or split-witness soundness Proposition 11; and the verified work identifiers are disjoint across
layers. If layer 𝑘verifies 𝑉scr
𝑘
screening entries and 𝑉trk
𝑘
tracked additional entries, then the union of layer-verified
entries is sound on its declared spans, the combined screening count is
𝑉screen =
𝑚
∑
𝑘=1
𝑉scr
𝑘
,
𝑉tracked =
𝑚
∑
𝑘=1
𝑉trk
𝑘
,
(16)
and the blocked screening count is the nonnegative complement 𝐵screen = 12 −𝑉screen in the fixed screening roster.
Proof.
Each layer’s verified entries are sound on their spans by the corresponding local soundness proposition;
disjointness of work identifiers makes the union cardinality additive, giving eq. 16 separately for the screening and
tracked partitions. Immutability of parent registries prevents retraction of prior verified entries, so the blocked set is
the fixed screening roster minus the union of verified screening entries and Proposition 12 applies. Any parent-hash
change or overlapping conflicting identifier fails the registry check. □
Corollary 3 (Tolerance acceptance of a grace-aware clock certificate). If a grace-aware certificate satisfies
Definition 9 with performed position 𝑝grace satisfying |𝑝grace −𝑝MIDI| ≤𝜀and rate difference at most 𝜂, and all direct
events satisfy the same bounds, then the source-bound clock is accepted under the declared tolerances 𝜀and 𝜂.
17

## Page 19

Proof. By Proposition 10, the performed position is the only non-direct event; applying the declared position and
rate bounds to it and to every direct event verifies every change of the publisher MIDI sequence, so Proposition 9
accepts the certificate. □
Table 2: Map from formal results to their computational or empirical witnesses. All formal blocks are auto-numbered
by label; citations resolve to the same frozen source or artifact families.
Formal result
Statement
Mechanized or empirical witness
Axiom 1, Proposition 8,
Remark 2
Visible cues suﬀice for
packet construction;
truth poisoning leaves
packets invariant
under the visibility
interface
Truth-poisoned packet reconstructions and frozen source hashes
Definition 1, Lemma 1,
Proposition 1
Flat telescoping
hazards induce a
uniform support prior
Unit tests and flat-prior study receipts
Definition 2, Proposition 2,
Corollary 1, Proposition 3
Run-length
compression preserves
onset posteriors with
state count
independent of dwell
length
Long-dwell 660/564-to-5 state audit and equivalence receipts
Definition 3, Lemma 2,
Proposition 4, Corollary 2,
Example 1
Feasibility sets are
nested and feasibility
normalization removes
shared-prefix path
dilution
Multi-cut and onset-conditioned study comparisons
Definition 4, Proposition 5,
Proposition 6
Regularized
conditional logits nest
the baseline and clip
log-odds shifts by the
declared cap
Extended exit/onset nesting tests and ablation receipts
Definition 5, Proposition 7,
Example 2
Marginal-median
decoding minimizes
expected Hamming
cut loss while
path-MAP optimizes
joint posterior mass
Reported decoder disagreement across conditioned and exit
studies
Definition 8, Proposition 9,
Definition 9, Proposition 10,
Proposition 11, Example 3,
Example 4
Source-bound,
grace-aware, and
split-witness clock
certificates agree with
publisher MIDI
Proof registries, MIDI cross-checks, and protocol digests
Definition 10, Proposition 12,
Theorem 1, Corollary 3
Additive layers
preserve prior proofs
and add sound
verified entries
Extension I-III registries, tests, and preflights
Definition 6, Definition 7
Frozen receipts and
registry-backed
numeric claims ensure
traceability
Evidence registry and release-package validation
Remark 3 (Scope of formal versus computational claims). The numbered statements are structural prop-
erties of the implemented transition geometries, deterministic reductions, or declared decision rules; they are not
claims about human musical perception. Numerical bounds such as the compression difference 1.67e-16 and native
audit maximum 1.44e-15 are empirical floating-point results attached to frozen receipts, not universal guarantees for
arbitrary precision or other implementations.
18

## Page 20

Figure 5: Formal architecture and witness map of the continuation manuscript. Auto-numbered axioms, definitions,
lemmas, propositions, corollaries, theorem, examples, remarks and equations are grouped by logical layer and linked
to the frozen computational witnesses that test or exercise them. Counts are computed from the manuscript source
and frozen evidence when the figure is regenerated.
8
Methods
8.1
Model specification, exact chain inference, and native execution
Every model is declared in a GNN Markdown file under coupled_midi/models/ with explicit StateSpaceBlock,
Connections, InitialParameterization, Equations, and Time sections [Friedman, 2026c]. Two native Julia work-
ers execute the models as exact categorical chains: the original eight_bar_infer.jl and playback/infer.jl work-
ers remain frozen, while semi_markov_infer.jl implements zero-preserving categorical products and exact matrix
transition messages for homogeneous and time-inhomogeneous transitions in Julia 1.13.4 with RxInfer 6.2.0 [Bagaev
et al., 2023]. Each packet supplies transition matrices 𝐴𝑡, emission rows ℓ𝑡, an initial distribution, and a registered
sequence length. For a chain with posterior factors 𝐴𝑡and ℓ𝑡, the independent Python audit oracle evaluates the
standard forward and backward recursions
𝛼𝑡(𝑠) ∝ℓ𝑡(𝑠) ∑
𝑠′
𝐴𝑡(𝑠′, 𝑠) 𝛼𝑡−1(𝑠′),
𝛽𝑡(𝑠) = ∑
𝑠′
𝐴𝑡+1(𝑠, 𝑠′) ℓ𝑡+1(𝑠′) 𝛽𝑡+1(𝑠′),
(17)
and forms the smoothed marginal 𝑝𝑡(𝑠) ∝𝛼𝑡(𝑠)𝛽𝑡(𝑠) [Rabiner, 1989, Cappé et al., 2005]. Native RxInfer posterior
marginals are compared with this oracle under Definition 6. The execution and audit architecture is summarized in
fig. 6, and the cross-study audit footprint is shown in fig. 7.
19

![page20_img1.png](images/page20_img1.png)

## Page 21

Figure 6: From GNN specification to exact posterior inference and audited evidence. A: A categorical chain with
time-inhomogeneous transitions and likelihood rows is solved by exact forward–backward message passing, with
native RxInfer output checked against an independent Python recursion. B: State-graph geometry choices: flat
telescoping hazard on admissible support; run-length compression replacing per-pulse dwell states; onset-conditioned
paths normalized per feasible onset. C: Five audit layers applied across the six studies: frozen protocol digests, truth
poisoning, independent forward–backward checks, cross-Python byte identity, and external comparator isolation.
Counts and bounds are from frozen study receipts; schematics are conceptual.
8.2
Visible feature families and nested selection
Table 3: Visible symbolic feature families used by the contextual onset and exit models. Only the six prospective
multi-scale families (act4, atk8, atk16, pc8, pc16, rest4) enter nested single-feature selection; the four original
families are present in the joint and ablation arms. All windows count before and after the candidate pulse.
Feature
Symbol
Visible statistic
Window (pulses)
Original attack
attack
onset attack-density contrast
4
Original bass
bass
bass-lane activity contrast
4
Original harmonic
harmonic
pitch-class change contrast
4
Original phrase
phrase
phrase-boundary contrast
4
Active-note density
act4
active-note density contrast
4
Attack density (8)
atk8
attack-density contrast
8
Attack density (16)
atk16
attack-density contrast
16
Pitch novelty (8)
pc8
pitch-class Jaccard novelty
8
Pitch novelty (16)
pc16
pitch-class Jaccard novelty
16
Lane presence
rest4
lane presence/rest contrast
4
Features are computed only from visible capped note lanes and never read hidden tempo or meter truth, enforcing
Axiom 1. tbl. 3 lists the four original families and the six prospective multi-scale families added in this continuation.
20

![page21_img1.png](images/page21_img1.png)

## Page 22

Each feature is standardized over the admissible candidate set of a mask, and the conditional-logit model of Definition
4 converts baseline log weights and clipped standardized features into candidate posteriors through eq. 11 and
objective eq. 12. The primary onset policy restricts to nonnegative weights and performs nested sparse single-feature
selection: inside each leave-one-work-out fresh fold, each prospective candidate feature is scored by an inner leave-
one-work-out exact count and mean true-onset probability, with deterministic tie-breaking by declared candidate
order; the selected single feature is then fitted on training masks only. Historical extended comparators (schumann-
op25-24*, schubert-d328*) and long-dwell works never enter training or selection; they are evaluated externally
with fresh-trained weights. Setting prospective weights to zero recovers the baseline packet by Proposition 5, and
the clip cap bounds how far fitted weights can shift candidate odds by Proposition 6. Nested selection is deliberately
conservative: with few works and high feature correlation, joint fitting has many near-equivalent optima and overfits
fold-specific perturbations, whereas single-feature selection has a discrete, auditable hypothesis space.
8.3
State-graph construction and baseline controls
Flat telescoping onset stages implement Definition 1 and eq. 1 on the admissible eight-bar support 𝑆.
For or-
dered multi-cut and long-dwell studies, dwell intervals are constructed from verified publisher rates and fixed dwell
grids; run-length stages implement Definition 2 and the schedule of deterministic segment transitions. The onset-
conditioned multi-cut stage implements Definition 3: feasible branch paths satisfying eq. 6 are enumerated for each
admissible onset, per-onset normalizers 𝑍(𝑠) are computed before graph construction, entry branch probabilities
and transitions are normalized within each onset, and the initial state uses the flat telescoping hazard so the onset
marginal remains 1/|𝑆| while branches are feasibility-conditioned Lemma 2, Corollary 2. The expanded flat graph
serves as the exact reference for units verifying Proposition 3 and the compression threshold of Corollary 1. Geo-
metric hazards (advance_probability = 0.14) are included only as negative controls for survival bias, never as
primary models. The multi-cut and long-dwell graphs share the same expressive vocabulary of scheduled segment
transitions, which lets the study isolate onset-prior geometry from emission and feature effects.
8.4
Study design, corpora, masks, and decoders
All experiments use fixed public-domain or CC0 Mutopia excerpts with registered synthetic masks and three seeds
per work (11, 29, 47). Seeds repeat the same score excerpt under different mask realizations; they are not independent
musical works. tbl. 4 summarizes the six fresh native inference studies, their scientific question, principal arms, works,
and native RxInfer chain counts, totalling 429 fresh native chains. The companion meter-change proof registry and
publisher-MIDI cross-checks verify score clocks and gate long-dwell enrollment; repository integration and stack
qualification complete the eight-layer continuation record described in sec. 11.
Table 4: Six-study design matrix. Chain counts are totalled from the frozen study verification receipts and sum to
429 native RxInfer chains. Each work is evaluated under three registered mask seeds.
Study
Scientific question
Key arms and controls
Works
Native chains
Learned
symbolic
weights
Can leave-one-work-out visible
features generalize across
editions?
Hand-tuned, nonnegative LOO,
signed LOO; historical external
comparators
Five fresh
works plus
two
historical
compara-
tors
189
Multi-cut
uncertain
dwell
Does a multi-cut uncertain-dwell
graph scale without exploding?
Fixed publisher dwell, flat
uncertain, flat metric, geometric
control
Chopin
Op. 28/4,
Schumann
Op. 48/5
24
Long-
dwell
compres-
sion
Does run-length compression
preserve exact posteriors on
long dwells?
Flat compressed versus geometric
compressed
Grieg Op.
65/6,
Naujalis
Op. 7
12
Onset-
conditioned
dwell
Does feasibility conditioning
remove path dilution?
Old path prior, conditioned flat
uniform, conditioned flat metric,
conditioned geometric, fixed
publisher
Chopin
Op. 28/4,
Schumann
Op. 48/5
36
21

## Page 23

Study
Scientific question
Key arms and controls
Works
Native chains
Extended
exit cues
Do multi-scale exit features
repair return timing without
hidden regressions?
Flat attack, old four-family,
extended nonnegative, extended
signed, extended metric
Bach
BWV 651,
Bach
BWV 847,
Chopin
Op. 28/4
return,
Schumann
Op. 48/5
72
Extended
onset
context
Does nested sparse selection
generalize to held-out works and
long-dwell aliases?
Flat, old four-family, joint
ten-feature, nested sparse
single-feature, external long-dwell
context
Five fresh
works, two
historical
compara-
tors, two
long-dwell
works
96
For each mask we record exact-cut recovery (all reference cuts matched within the registered tolerance, summarized
as counts out of three seeds), path-MAP exactness (the highest-posterior complete path, or onset marginal of path-
MAP), marginal-median cut recovery, mean true-onset or true-pair posterior probability, mean absolute cut error in
quarter notes, path entropy, and state count. The path-MAP and marginal-median decoders follow Definition 5; they
target different losses by Proposition 7, so both are reported whenever a study contains complete-path posteriors and
cut marginals. Native audit errors are computed by the independent Python forward–backward recursion Definition
6.
8.5
Audit protocol and frozen evidence
Every study executes the same five-layer audit chain before its numbers enter the manuscript. (1) Protocol freeze:
SHA-256 digests of source code, GNN model, protocol, and regression inputs are recorded before execution, and
parent protocol digests are verified unchanged in later layers. (2) Truth poisoning: each packet is rebuilt from a
truth-poisoned copy whose hidden tempo and meter values are replaced by None, and the packet bytes must match
exactly; under Proposition 8 this checks that the packet constructor respects Axiom 1, while Remark 2 delimits the
check. (3) Independent audit: every native RxInfer posterior agrees with the Python forward–backward recursion
within tolerance 1e-6. (4) Cross-Python byte identity: all studies are run on Python 3.14 and 3.15 with recursive diff,
including rendered WAV and MIDI bytes in the long-dwell study. (5) Comparator isolation: historical comparators
(schumann-op25-24*, schubert-d328*) and long-dwell works never enter training or selection, and are evaluated only
externally. fig. 7 summarizes these receipts across the six studies: chain counts, maximum native forward–backward
error versus the audit tolerance, and zero cross-Python differences.
22

## Page 24

Figure 7: Six-study evidence and audit map. Left: fresh native RxInfer chains by study, summing to 429. Right:
maximum native forward–backward error per study on a logarithmic scale against the 1e-6 audit tolerance; all six
studies lie far below tolerance. Frozen study receipts also record zero cross-Python differences and passed truth-
poisoned packet reconstructions.
8.6
Meter-change-aware LilyPond proof protocol
The score-clock engine parses LilyPond source text with a pure-standard-library duration measurer that handles
duration carry, dotted durations, chords and simultaneous voices (first-voice duration), \times and \tuplet ratios,
breve/longa/maxima values, \repeat volta/unfold unfolding, partial pickups, score tempo settings, and inline
overrides. For each candidate edition, the proof locks the Mutopia source SHA-256, validates literal line numbers
and tokens, checks bar positions against every declared meter segment, computes tempo-event positions and rates in
quarter-note units, and compares the resulting sequence with the publisher MIDI set_tempo clock under Definition
8 and Proposition 9.
A candidate is promoted only when all checks pass; otherwise the entry remains still_
unsupported_no_registered_proof with a blocker. Additive proof extensions follow Definition 10: each extension
pins its parent registry and proof engine by hash, adds only its own entries, and uses grace-aware Definition 9,
Proposition 10 or split-witness Proposition 11 certificates when the source requires them; the layered union obeys
Theorem 1. Diagnostics in the continuation extracted the blocked sources from the frozen Mutopia archive and
attempted the repository tokenizer and a read-only diagnostic prototype without modifying the frozen registry or
proof engine.
8.7
Exact uncertainty for three-seed summaries
Because every work is evaluated on three registered mask seeds, raw 0/3–3/3 recovery counts and mean posterior
probabilities are accompanied by exact finite-sample summaries rather than asymptotic approximations. For an
observed recovery count 𝑘out of 𝑛= 3 seeds, we report the two-sided 95% Clopper–Pearson interval [𝑝𝐿, 𝑝𝑈], whose
limits satisfy
𝑛
∑
𝑗=𝑘
(𝑛
𝑗)𝑝𝑗
𝐿(1 −𝑝𝐿) 𝑛−𝑗= 𝛼
2
(𝑘> 0),
𝑘
∑
𝑗=0
(𝑛
𝑗)𝑝𝑗
𝑈(1 −𝑝𝑈) 𝑛−𝑗= 𝛼
2
(𝑘< 𝑛),
(18)
23

![page24_img1.png](images/page24_img1.png)

## Page 25

with 𝑝𝐿= 0 when 𝑘= 0, 𝑝𝑈= 1 when 𝑘= 𝑛, and 𝛼= 0.05. For a paired before/after comparison on the same
three seeds with differences 𝑑𝑖= 𝑝after
𝑖
−𝑝before
𝑖
, we report the mean difference, its seed minimum and maximum,
wins/ties/losses, and the exact two-sided sign-flip randomization p-value over all 2𝑛sign assignments:
𝑝sf = 1
2𝑛
∑
𝜖∈{−1,+1}𝑛
1{∣
𝑛
∑
𝑖=1
𝜖𝑖𝑑𝑖∣≥∣
𝑛
∑
𝑖=1
𝑑𝑖∣} .
(19)
At 𝑛= 3 the smallest attainable two-sided sign-flip p-value is 0.25 when all three differences share a sign, and
a 3/3 count has 95% interval [0.292, 1.000]. These values are generated deterministically by scripts/build_
derived_statistics.py from the frozen per-seed benchmark rows and stored with source SHA-256 digests in
data/evidence/derived-statistics/derived-statistics.json Definition 7.
They quantify sensitivity across
registered mask realizations of one score and are not population intervals over musical works or performers [Morris
et al., 2019, Varma and Simon, 2006].
8.8
Reporting philosophy and small-sample caveats
Study-level results are reported as three-seed counts and means with all preserved negatives, because the small
number of works and nested selection make naive pooled summaries misleading [Varma and Simon, 2006, Morris
et al., 2019, Arlot and Celisse, 2010]. Counts out of three seeds are deterministic summaries over the registered mask
realizations, not estimates of population accuracy over a corpus of music; mean posterior probabilities summarize
model behaviour on those masks without implying sampling confidence over composers or styles. Exact Clopper–
Pearson intervals and paired sign-flip tests make the limited resolution at three seeds explicit rather than hiding
it behind percentages, and they show where exact-recovery gains arise from a decision-boundary shift without a
matching shift in mean posterior probability. Where a single arm improves one work and regresses another, both
outcomes appear in the results and in the discussion of threats to validity. This reporting stance is intentional: the
contribution is an exact, reproducible state-space methodology with bounded empirical findings, not a leaderboard
claim of universal superiority.
9
Results
The six studies are reported in the order in which their mechanisms build on one another: feature calibration and
its original negatives, multi-cut dilution and conditioning, the meter-change proof boundary, long-dwell compression,
exit-cue extension, and nested onset context with decoder divergence. Every count and mean below is read from
the frozen study receipts under data/evidence/ and checked by the evidence registry; negative results and tradeoffs
appear in the same tables as the gains.
9.1
Learned symbolic weights and the original negative findings
The learned-weight study executed 189 native chains (105 onset and 84 exit/dwell) with maximum forward–backward
error 7.772e-16 and closed-form to native posterior error 3.331e-16.
Fresh-only leave-one-work-out nonnegative
weights kept bach-bwv651 and chopin-op28-4 at 3/3 exact onset recovery and lifted the historical external compara-
tor schubert-d328* from hand-tuned 0/3 to 3/3 (mean true-onset probability 0.643) without pooling historical data
into fresh training or summaries. The preserved negative was schumann-op48-5 at 1/3 (mean true-onset probability
0.322): its true-onset visible attack contrast inverted in seeds 29 and 47, and signed weights overfit and regressed
chopin-op28-4 to 1/3. On calibrated dwell, old four-family exit weights broke chopin-op28-4-return (0/3 exact
cuts, 0/3 pair-MAP, mean error 0.25 quarters) versus 3/3 exact cuts for flat attack, because the true return exit
had negative attack z-scores while Bach works required positive weights. These opposite outcomes motivated the
nested sparse selection and multi-scale exit studies below; fig. 2 summarizes the repaired cases while retaining their
unresolved tradeoffs.
9.2
Multi-cut uncertain dwell and path-prior dilution
The shared-prefix multi-cut graph executed 24 native chains with maximum error 7.772e-16. State counts were 52 for
three-cut Schumann Op. 48/5 and 40 for four-cut Chopin Op. 28/4, linear in stages and candidate dwells rather than
a Cartesian product. Fixed published dwells recovered Schumann 3/3 and Chopin seed 11. The preserved negative
was path dilution, formalised in Proposition 4 and sharpened by Lemma 2 and Corollary 2: uncertain per-stage
dwells gave early aliases all dwell combinations while late true onsets near the bracket end fitted fewer, yielding
24

## Page 26

mean true-cut probabilities 0.123–0.301 for flat arms and 0.000 for geometric arms across works. The mechanism is
not a failure of exact inference but of a path-indexed prior whose induced onset marginal depends on the number of
feasible completions; Definition 3 and eq. 7 specify the per-onset feasibility normalization tested next.
9.3
Meter-change-aware LilyPond proofs and screening boundary
Of the twelve remaining screening entries, the parent proof layer verified four and matched their publisher MIDI
tempo clocks exactly at every change (tbl. 5 and fig. 8). Grieg Op. 65/6 (PID 781) verifies elapsed 224 quarters, dwell
164 quarters, and rates 120/90/120 with a 4/4 -> 2/4 -> 4/4 meter timeline. Naujalis Op. 7 (PID 970) verifies
elapsed 152 quarters, dwell 140 quarters, rates 70/100/70, total 336 quarters, and a five-state meter timeline at 0, 78,
87, 95, and 104 quarters. Schubert D. 210 (PID 1579) verifies the silent lead-in at 2 quarters, TEMPOBASE 8=60
at 30 BPM, TEMPOFIN 8=30 at 15 BPM, and dwell 40 quarters. Carcassi Method Preludes (PID 2209) verifies
sixteen prelude blocks and sixteen tempo events over 636 quarters, with distinct tempo changes matching the MIDI
clock at quarters 0, 36, 167, 218, 317, 383, 462, 516, and 570. The source-bound certificate and soundness condition
are given in Definition 8 and Proposition 9.
Table 5: Verified meter-change-aware LilyPond proofs with exact publisher MIDI clock cross-checks, including tracked
extra Schubert D. 828 from proof extension I and Chopin Op. 25/2 and Op. 10/5 from proof extensions II and III.
Elapsed/return quarters give the signed score position of the first and second tempo cut; total includes the trailing
regime where present.
Verified proof
PID
Elapsed / return (q)
Dwell (q)
Rates (BPM)
Grieg Op. 65/6
781
224 -> 388
164
120, 90, 120
Naujalis Op. 7
970
152 -> 292 (total 336)
140
70, 100, 70
Schubert D. 210
1579
2 -> 42 (total 44)
40
60, 30, 15
Carcassi Preludes
2209
16 tempo events over 636
per prelude
90, 60, 72, 120, 90
Schubert D. 828 (extension
I)
1549
3 -> 561 (total 567)
558
60, 120, 90
Chopin Op. 25/2, 4
editions (extension II)
757
16 tempo events over 277
—
224 -> 100 ramp
Chopin Op. 10/5, 2
editions (extension III)
926
41 tempo events over 170
—
116 -> 115 ramp ->
116
25

## Page 27

Figure 8: Meter-change-aware LilyPond proofs match publisher MIDI clocks.
Panels show verified tempo step
functions against score position in quarters for the four parent verified entries (Grieg Op. 65/6, Naujalis Op. 7,
Schubert D. 210, Carcassi Method Preludes) and the three additive-layer work families (tracked Schubert D. 828
from extension I, Chopin Op. 25/2 from extension II, Chopin Op. 10/5 from extension III), with orange markers at
source tempo events matched to publisher MIDI set_tempo clocks. The final panel summarizes the additive layer
counts and the remaining screening boundary: ten of twelve screening entries verified and two blocked.
Additive proof extension I, which leaves the parent registry and proof engine unchanged, promotes the tracked extra
Schubert D. 828 (PID 1549). The extended measurer handles Italian note names, balanced Scheme removal, 165
repeat-tremolo 6 blocks, zero-duration grace notes, and braced sibling simultaneous voices; the four body voices
(chant, pianoHaut, pianoBas, dynMidiPiano) each total 564 quarters (94 full 12/8 bars), the silent dotted-half
pickup SILENCE is 3 quarters, and the dynMidiPiano prefix before TEMPOFIN is 558 quarters (93 bars). The resulting
clock is 60 BPM at 0 quarters, 120 BPM at 3 quarters, and 90 BPM at 561 quarters, total 567 quarters; all three
publisher MIDI tempo events match within tolerance (maximum quarter error 0.0, maximum BPM error 0.0001).
Additive proof extension II, also leaving the parent registry, parent engine, and extension I registry byte-identical,
promotes all four Chopin Op. 25/2 editions (PID 757). Each edition has one constant 2/2 meter directive, a one-
quarter pickup, 69 full bars, and 277 quarters total; every linear voice (global, rechts, keile, links, and pedal
where present; letter-wfp has no pedal macro) measures exactly 277 quarters under the extended grammar. The
sole publisher-MIDI mismatch found in extension I is resolved by modeling the grace-attached tempo mark: the
2=10 directive immediately precedes the grace note es inside the single 2/3 tuplet block, with no intervening notes.
LilyPond’s Notation Reference specifies that each grace note in MIDI output has length 1/4 of its actual notated
duration; the carried eighth-note grace has actual duration 1/3 quarter under the 2/3 ratio, so its performed MIDI
length is 1/12 quarter and the tempo event sounds at 806/3 - 1/12 = 3223/12 quarters (268.583333). Publisher
MIDI places the event at 268.578125 quarters, a difference of 0.005208 quarter, inside the 0.06-quarter tolerance; all
16 tempo events per edition match within tolerance (maximum quarter error 0.005208, maximum BPM error 0.0006).
Combined, the parent layer, extension I, and extension II verify 8/12 screening entries and leave 4/12 blocked, plus
1/1 tracked additional entry verified, for 9 total verified proof entries. The grace-aware derivation is formalised in
Definition 9, Proposition 10, Example 3 and visualized in fig. 9.
26

![page27_img1.png](images/page27_img1.png)

## Page 28

Figure 9: Grace-aware resolution of the Chopin Op. 25/2 clock (proof extension II). Left: the performed tempo
position for the single grace-attached event follows main beat - grace MIDI length (806/3 - 1/12 = 3223/12
quarters), matching the publisher MIDI event within tolerance while direct positions were blocked. Middle: all four
editions parse every linear voice to exactly 277 quarters. Right: per-event absolute quarter residuals across the 16
tempo events, all inside the 0.06-quarter tolerance.
Additive proof extension III, preserving the parent registry and extensions I and II byte-identically, promotes both
Chopin Op. 10/5 editions (PID 926) using split witnesses as formalised in Proposition 11, Example 4 and Theorem
1. The 2/4 global and combined note voices validate 85 full bars (170 quarters): rechtsHAUPT and linksHAUPT
are 166 quarters each plus 4-quarter closing voices, and the MIDI variants also total 170 quarters. The isolated
MIDIdynamik control voice contains 40 mid-piece tempo directives and is used only as a tempo witness; its total is
shorter than the score and is explicitly not bar-aligned. Its 40 marker positions plus the initial 116 BPM MIDI-block
directive match all 41 publisher MIDI tempo events within tolerance (maximum quarter error 0.0, maximum BPM
error 0.0002). Combined, the parent layer and extensions I-III verify 10/12 screening entries and leave 2/12 blocked,
plus 1/1 tracked additional entry verified, for 11 total verified proof entries; the frozen parent and extension I/II/III
registries and engines remain unchanged.
27

![page28_img1.png](images/page28_img1.png)

## Page 29

Figure 10: Proof-boundary accounting across additive layers. Top: the 12 screening entries and tracked Schubert
D. 828 coloured by first successful layer (parent, extension I, II, or III) and the two remaining blocked entries.
Bottom: verified and blocked counts by layer (parent 4/8, extension I tracked 1/0, extension II 4/0, extension III
2/0; combined 10/2 screening plus 1/0 tracked, 11 verified proofs).
Two screening entries remain explicitly blocked (tbl. 6), and the frozen diagnostic audit extracted their Mutopia
sources and attempted the repository tokenizer and diagnostic prototypes without modifying the frozen registries or
engines. Saint-Saëns Op. 94 (PID 27) orders sections differently from definitions and its 10-track publisher MIDI has
conflicting default tempo events and a tempo map that does not encode the source’s marked 100→60→140 timeline
at every change; a future proof would need multi-track MIDI tempo reconciliation and section-level voice checks.
Schubert D. 965 (PID 1554) is a six-file, 3,729-line bundle with Italian note names, five Scheme music functions in
the main file, nine tempo macro definitions, 13 macro calls in the clarinet staff, and a 3/4 -> 2/1 -> 2/4 meter
path that the generic tokenizer cannot resolve. No unsupported screening entry was promoted.
Table 6: Remaining blocked screening LilyPond/meter-change entries (two edition entries). Both rows carry frozen
registry status still_unsupported_no_registered_proof; tracked Schubert D. 828 is verified in proof extension
I, Chopin Op. 25/2 in extension II, and Chopin Op. 10/5 in extension III. Frozen registries and engines were not
modified, and diagnostic reports are retained with the release receipts.
Blocked entry / work
PID
Status
Concrete blocker and diagnostic finding
Saint-Saëns Op. 94
27
blocked
Section order differs from definitions; finale repeat form;
10-track MIDI tempo map conflicts with marked 100→60→140
timeline.
Schubert D. 965
1554
blocked
Six-file bundle; Italian note names; five music functions; nine
tempo macros with 13 calls; 3/4 -> 2/1 -> 2/4 meter path.
9.4
Long-dwell compression and proof-bound enrollment
The long-dwell study verified exact equivalence to expanded flat onset posteriors on seven prior works (maximum
absolute difference 1.67e-16), as predicted under the weight-preserving bijection condition of Proposition 3, and
enrolled Grieg Op. 65/6 (328-pulse dwell) and Naujalis Op. 7 (280-pulse dwell) through their verified LilyPond
28

![page29_img1.png](images/page29_img1.png)

## Page 30

proofs. The run-length graphs of Definition 2 used five segment states versus 660 and 564 expanded per-pulse states,
ratios 132.0 and 112.8 times, matching the count invariance of Proposition 2 and the compression regime of Corollary
1. In the first native benchmark both works remained 0/3 exact because the flat posterior placed approximately
0.498 probability on the true onset versus 0.502 on the earlier alias, so marginal median decoding selected the
alias. Geometric hazards collapsed true-onset probability to 0.0001–0.008, confirming survival bias as predicted by
Proposition 1. The native benchmark produced 12 chains with maximum forward–backward error 1.443e-15 and
audible MIDI/WAV demonstrations; fig. 3 visualizes the state reduction and the later alias resolution.
9.5
Onset-conditioned sparse multi-cut dwell
The onset-conditioned graph of Definition 3 executed 36 native chains with maximum error 8.327e-16 and path-
posterior versus native onset-marginal error 3.331e-16. Conditioning removed the path dilution of Proposition 4:
Chopin mean true-onset probability rose from 0.251–0.253 under the old path prior to 0.492, and Schumann reached
0.508, while the divergence identity Corollary 2 explains why equal path weights had favored early aliases with more
completions. Path-MAP onset exactness rose from 0/3 to 3/3 on both works; exact cut recovery was 2/3 for Chopin
with uniform dwell and 3/3 for Schumann with metric dwell. Preserved negatives remained: Chopin seed 47 still
narrowly favored the alias at 0.480, marginal-median decoding split Schumann stage dwells, and the metric prior
helped Schumann while over-smoothing Chopin to 0/3 path-MAP. fig. 11 shows the three-seed means, the old-prior
dilution, and the seed-47 near-tie; fig. 2 records the corresponding path-MAP repair among the targeted recoveries.
Figure 11: Conditioning the dwell-path prior restores balanced onset marginals. Left: Chopin Op. 28/4 (4-cut)
mean true-onset posterior across arms; bars are three-seed means and dots are individual seeds (3 seeds per arm).
Middle: Schumann Op. 48/5 (3-cut) under the same arms. Right: Chopin seed 47 posterior mass on the alias
(tick 768) and true onset (tick 13056) for the three conditioned arms; dotted line marks 0.5. Old path priors dilute
late onsets, while the seed-47 near-tie remains below 0.5.
29

![page30_img1.png](images/page30_img1.png)

## Page 31

9.6
Extended multi-scale exit cues
The extended exit-cue study executed 72 native chains with maximum error 6.106e-16 and closed-form versus native
pair-posterior error 3.331e-16. The six prospective multi-scale features were added to the four original exit families;
setting new weights to zero reproduced the original calibrated-dwell packet exactly in unit tests, confirming Propo-
sition 5. Old four-family weights reproduced the Chopin Op. 28/4 return failure (0/3 exact cuts, 0/3 pair-MAP,
mean error 0.25 quarters). Extended nonnegative leave-one-work-out weights restored Chopin Op. 28/4 return to
3/3 exact cuts with zero mean error and lifted bach-bwv651 from 0/3 to 3/3 (mean true-pair probability 0.607);
schumann-op48-5 pair-MAP rose from 0/3 to 3/3 (mean 0.214; metric 0.317). Preserved negatives were equally
explicit: under the uniform primary, bach-bwv847 exact cuts slipped from 2/3 to 1/3 and pair-MAP from 3/3 to
2/3; signed ablation dropped BWV 847 to 0/3; the metric extended variant recovered BWV 847 3/3 but lost one
BWV 651 seed; and pair-MAP and marginal-median decoders disagreed on Chopin and Schumann. No single arm
won all four calibrated works, a tradeoff made explicit in fig. 12.
Figure 12: Extended multi-scale exit cues: gains and tradeoffs across four calibrated works. Left: exact-cut re-
covery (out of three seeds).
Middle: pair-MAP exact recovery (out of three seeds).
Right: mean true-pair
posterior probability.
Rows are arms (flat_attack, old4_nonneg_loo, extended10_nonneg_loo, extended10_
signed_loo, extended10_nonneg_metric_loo); columns are bach-bwv651, bach-bwv847, chopin-op28-4-return,
and schumann-op48-5. Cells display three-seed counts or means; no single arm dominates every cell.
9.7
Extended onset context and long-dwell alias resolution
The extended onset-context study executed 96 native chains (84 prior onset and 12 long-dwell) with maximum error
7.772e-16 and closed-form to native error 3.331e-16. Nested training-only selection chose atk8 in every fresh fold
with weights 0.520, 0.516, and 0.524 and external all-fresh weight 0.5199. All five informative prior works and both
historical external comparators reached 3/3 exact under nested sparse selection, including schumann-op48-5 at 3/3
with true-onset probability 0.742–0.753 (versus old four-family 1/3 and joint ten-feature 2/3). fig. 13 compares the
three arms across all seven works and shows the inner selection counts that favor atk8.
30

![page31_img1.png](images/page31_img1.png)

## Page 32

Figure 13: Multi-scale visible features: nested selection beats joint fitting on seven works. Left: mean true-onset
posterior across arms for five fresh works and two held-out external comparators (shaded region and asterisks);
orange is old four-family LOO, grey dashed is joint ten-feature LOO, and teal is nested sparse atk8. Right: inner
leave-one-work-out exact count (of nine masks) and mean true-onset probability for the six prospective features; atk8
reaches 9/9 and is selected, with fold weights 0.520, 0.516, 0.524 and external all-fresh weight 0.5199.
Applied externally to long-dwell works, the selected atk8 context lifted true-onset probability from about 0.498 to
0.737 and recovered 3/3 exact cuts on both Grieg and Naujalis on five-state graphs, preserving 132.0 and 112.8 times
compression (tbl. 7, fig. 14). Joint ten-feature onset weights remained a preserved negative, regressing Chopin Op.
28/4 to 1/3 and Schumann Op. 48/5 to 2/3. tbl. 9 summarizes the native evidence footprint of all six new studies.
Table 7: External multi-scale onset context resolves the long-dwell alias negative without refitting on long-dwell
labels. Each row is the mean or count over three seeds; context_nested_sparse_external applies the externally
fitted all-fresh weight 0.5199 selected by nested sparse training.
Work
Arm
Exact cuts
Mean p(true
onset)
Mean abs error
(q)
States / ratio
Grieg Op. 65/6
flat_base
0/3
0.498
16.0
5 / 132.0x
Grieg Op. 65/6
context_nested_sparse_external
3/3
0.737
0.0
5 / 132.0x
Naujalis Op. 7
flat_base
0/3
0.498
32.0
5 / 112.8x
Naujalis Op. 7
context_nested_sparse_external
3/3
0.737
0.0
5 / 112.8x
31

![page32_img1.png](images/page32_img1.png)

## Page 33

Figure 14: Long-dwell alias resolution on five-state compressed graphs. Left: per-seed true-onset posterior for flat
base versus external atk8 context for Grieg Op. 65/6 and Naujalis Op. 7 (three seeds each; dashed line marks the 0.5
decision boundary); means 0.498 rise to 0.737. Right: log-scale state counts comparing expanded per-pulse graphs
(660 and 564 states) with run-length compressed graphs (5 states), with compression ratios 132.0 and 112.8 times.
9.8
Decoder divergence across conditioned and extended arms
The formal distinction between path-MAP and marginal-median decoding (Definition 5, Proposition 7, Example 2)
is empirically consequential. In the conditioned-dwell study, the conditioned flat uniform arm on Chopin Op. 28/4
attains marginal-median exact recovery 1/3, path-MAP exact 2/3 and path-MAP onset 3/3; the conditioned flat
metric arm reaches marginal-median 1/3, path-MAP exact 0/3 and path-MAP onset 3/3. On Schumann Op. 48/5
the conditioned flat metric arm attains marginal-median 0/3 while path-MAP exact is 3/3, showing that the same
posterior supports exact joint-mode cuts yet split marginal medians. In the extended exit-cue study, extended10_
nonneg_loo on Chopin Op. 28/4 return has exact-cut recovery 3/3 but pair-MAP 0/3, while on Schumann Op.
48/5 it has exact 0/3 but pair-MAP 3/3; the signed and metric variants shift these disagreements again. fig. 15
displays the decoder gaps across both studies. Because each decoder is optimal for a different loss under Proposition
7, reporting one without the other would conceal real tradeoffs.
32

![page33_img1.png](images/page33_img1.png)

## Page 34

Figure 15: Decoder divergence across conditioned-dwell and extended-exit arms. A: conditioned-dwell study; mark-
ers show three-seed counts for marginal-median exact cuts, path-MAP exact cuts, and path-MAP onset for each
conditioned arm and work. B: extended exit-cue study under the nonnegative leave-one-work-out arm, showing
exact-cut recovery and pair-MAP exact recovery across four calibrated works. C: the same comparison under the
metric extended arm. Separated markers indicate that the two decision rules select different cuts from the same
posterior.
9.9
Paired seed-level effects and exact uncertainty
The repaired cases are reported as complete three-seed comparisons in tbl. 8 and fig. 16, derived deterministically
from frozen benchmark rows by scripts/build_derived_statistics.py. Four direct repairs show positive mean
posterior shifts on every seed (wins/ties/losses 3/0/0; exact sign-flip p = 0.250): Schubert D.328* onset 0.455 →
0.643 (Δ +0.188), Schumann Op. 48/5 onset 0.322 →0.748 (Δ +0.427), Grieg Op. 65/6 dwell 0.498 →0.737 (Δ
+0.239), and Naujalis Op. 7 dwell 0.498 →0.737 (Δ +0.239). The Chopin Op. 28/4 return repair is qualitatively
different: exact-cut recovery rises from 0/3 to 3/3, yet the mean true-pair posterior changes by only +0.001 (0.175 →
0.176) with wins/ties/losses 2/0/1 and sign-flip p = 1.000. The repair therefore acts at the decision boundary rather
than by inflating mean posterior mass, which a probability-only summary would miss. Under conditioning, Chopin
Op. 28/4 mean true-onset probability rises from 0.253 →0.492 (Δ +0.239, 3/0/0, p = 0.250), while Schumann Op.
48/5 moves by +0.010 (0.499 →0.508, wins/ties/losses 1/2/0, p = 1.000), quantifying why the Schumann path-MAP
gain coexists with near-unchanged onset mass.
Exact 95% Clopper–Pearson intervals make the resolution of three seeds explicit: every 3/3 after-repair count has
interval [0.292, 1.000], a 1/3 count has [0.008, 0.906], and the minimum attainable two-sided sign-flip p-value
at three seeds is 0.250. These intervals and tests describe mask-level sensitivity for the registered excerpts, not
population uncertainty over a corpus of music. Reporting them alongside counts and means prevents the small-
sample design from being read as a precision benchmark while preserving the exact reproducibility of every number.
33

![page34_img1.png](images/page34_img1.png)

## Page 35

Table 8: Paired three-seed effects with exact uncertainty. Before arms are hand-tuned full, old four-family, or old path
prior respectively; mean p is mean true-onset (or true-pair) posterior across three seeds; Δ mean is after −before with
seed minimum and maximum; W/T/L are paired wins/ties/losses; p is the exact two-sided sign-flip randomization
p-value over all 2^3 sign assignments; CP 95% is the exact Clopper–Pearson interval for the after count. For the two
conditioning comparisons the exact column reports marginal-median exact cuts; all other rows report primary exact
recovery. All values are read from data/evidence/derived-statistics/derived-statistics.json.
Comparison (after arm)
Exact
Mean p
Δ mean [min, max]
W/T/
L
p
CP 95%
Schubert D.328* onset ⋅learned
LOO
0/3 →
3/3
0.455 →0.643
+0.188
0.187, +0.188
3/0/0
0.250
[0.292, 1.000]
Schumann Op. 48/5 onset ⋅
nested sparse atk8
1/3 →
3/3
0.322 →0.748
+0.427
0.151, +0.566
3/0/0
0.250
[0.292, 1.000]
Chopin Op. 28/4 return ⋅
extended 10
0/3 →
3/3
0.175 →0.176
+0.001
−0.040, +0.022
2/0/1
1.000
[0.292, 1.000]
Grieg Op. 65/6 dwell ⋅external
atk8
0/3 →
3/3
0.498 →0.737
+0.239
0.239, +0.239
3/0/0
0.250
[0.292, 1.000]
Naujalis Op. 7 dwell ⋅external
atk8
0/3 →
3/3
0.498 →0.737
+0.239
0.239, +0.240
3/0/0
0.250
[0.292, 1.000]
Chopin Op. 28/4 conditioned
onset
0/3 →
1/3
0.253 →0.492
+0.239
0.112, +0.379
3/0/0
0.250
[0.008, 0.906]
Schumann Op. 48/5
conditioned onset
0/3 →
0/3
0.499 →0.508
+0.010
0.000, +0.029
1/2/0
1.000
[0.000, 0.708]
34

## Page 36

Figure 16: Small-sample statistical discipline at three seeds. A: paired seed trajectories from before to after for five
direct repairs and two conditioning comparisons; thin lines are individual mask seeds and large markers are three-seed
means. B: exact-cut recovery before and after for the five direct repairs with exact 95% Clopper–Pearson intervals;
the after intervals show that 3/3 corresponds to a lower bound of 0.292 at three seeds. C: Clopper–Pearson 95%
intervals for counts 0/3 through 3/3, with exact intervals printed at right; the smallest attainable two-sided sign-flip
p-value is 0.25.
Table 9:
Native RxInfer evidence and audit summary for the continuation studies.
Unit-test counts are the
paired-module or study-specific unittest receipts recorded in each verification.json; the long-dwell, conditioned-dwell,
extended-exit and extended-onset receipts additionally record full coupled_midi suite counts of 132/132, 138/138,
143/143 and 150/150, and with additive proof extensions I-III the full coupled_midi discovery passes 167/167 tests
on both Pythons (parent 150 plus 8 extension I, 5 extension II and 4 extension III tests).
Study
Native chains
Max FB error
Closed-form / native
Unit tests both Pythons
Learned weights
189
7.772e-16
3.331e-16
10/10
Multi-cut dwell
24
7.772e-16
—
10/10
Long-dwell compression
12
1.443e-15
—
5/5
Onset-conditioned dwell
36
8.327e-16
3.331e-16
6/6
Extended exit cues
72
6.106e-16
3.331e-16
5/5
Extended onset context
96
7.772e-16
3.331e-16
7/7
10
Discussion
10.1
What the continuation establishes
Three previously preserved failures now have reproducible, protocol-frozen fixes. Nested sparse selection of an eight-
pulse attack-density contrast recovers Schumann Op. 48/5 onset 3/3 without pooling historical works; extending
exit cues with multi-scale attack and pitch-class novelty restores Chopin Op. 28/4 return timing 3/3; and externally
selected onset context breaks the long-dwell alias tie on five-state compressed graphs for Grieg Op. 65/6 and Naujalis
35

![page36_img1.png](images/page36_img1.png)

## Page 37

Op. 7 (Proposition 5, Proposition 3). Conditioning multi-cut dwell priors on bracket feasibility removes the path-
count dilution mechanism formalised in Proposition 4 and Definition 3, restoring balanced onset marginals and exact
path-MAP onset recovery on both works under their respective dwell arms. At the same time, the continuation
advances an explicit proof boundary: ten of twelve remaining screening entries are certified with publisher-MIDI
clock agreement, the tracked Schubert D. 828 is certified by extension I, and the two remaining blocked entries are
documented with concrete source and MIDI diagnostics rather than silently promoted.
The formal results clarify why these gains occur rather than merely that they occur. A flat telescoping hazard gives
every admissible onset equal prior mass by a telescoping product Lemma 1, Proposition 1, so visible evidence is
not swamped by geometric survival decay; the geometric collapse measured in the long-dwell study is the empirical
counterpart of the same algebra. Run-length compression preserves complete-path likelihood when the expanded-
to-segment path map is a weight-preserving bijection, and the state count does not depend on dwell pulse length
Proposition 2, Proposition 3; the compression threshold of Corollary 1 explains why the gain grows with dwell length.
Feasibility conditioning changes only the allocation of path prior within an onset, not the uniform onset marginal
Definition 3, Lemma 2, and the Kullback–Leibler identity of Corollary 2 quantifies the unconditioned distortion as
the log arithmetic-to-geometric mean ratio of feasible-path counts. The clipped conditional-logit model nests the
baseline Proposition 5 and bounds relative odds shifts by 𝑒2𝑐Proposition 6, which clarifies why extreme feature
evidence cannot overwhelm the baseline without limit. Finally, marginal-median and path-MAP decoders optimize
different objectives Proposition 7, so the decoder disagreements reported in sec. 9 are expected consequences of
decision theory rather than inconsistencies in inference.
10.2
Relation to prior work and scope of the advance
The continuation is deliberately narrow in its claims. Audio-based beat and tempo trackers [Ellis, 2007, Böck et al.,
2016, Müller, 2015, Cemgil and Kappen, 2003] solve a different observation problem, often requiring waveform features
and tolerating approximate inference; here observations are symbolic visible note cues and all primary studies use
exact categorical chains with independent forward–backward audits [Kschischang et al., 2001, Rabiner, 1989, Baum
and Petrie, 1966, Bagaev et al., 2023]. The duration and compression results connect to hidden semi-Markov models
and duration-focused alignment [Yu, 2010, Cont, 2010, Cuvillier and Cont, 2014] but contribute a specific state-count
invariance and weight-preserving lumpability condition for ordered dwell sequences rather than a new general-purpose
semi-Markov inference algorithm. Similarly, active inference motivates probabilistic generative modeling and message
passing [Friston, 2010, Da Costa et al., 2020, Parr et al., 2022, Matthews et al., 2026], music-psychological theories
motivate meter and expectation as latent structure [Lerdahl and Jackendoff, 1983, Temperley, 2001, Huron, 2006,
Tomic and Janata, 2008], and ensemble timing studies motivate recovery under delay [Wing et al., 2014, Demos et al.,
2019, Timmers et al., 2014]; our synthetic masks are not a perceptual or social account of musical coordination.
The calibration result is intentionally reported with its failure modes. With a small number of musical works, joint
fitting of ten features overfits or learns conflicting signs, regressing Chopin Op. 28/4 and Schumann Op. 48/5;
nested selection inside training folds is the effective constraint. This agrees with warnings about selection bias in
cross-validation when selection and evaluation share data [Varma and Simon, 2006, Arlot and Celisse, 2010], and
it favors transparent reporting of feature-selection rules over presentation of a single hand-tuned best arm [Hastie
et al., 2009, McFadden, 1974]. The finding that external atk8 context also resolves long-dwell aliases is a transfer
observation: the weight was selected only from fresh works prior to evaluating long-dwell labels, and no long-dwell
data entered selection or fitting. It does not imply that atk8 is universally optimal; it is the feature selected under
this protocol and corpus.
10.3
Preserved negatives, decoder gaps, and tradeoffs
The fixes are not universal, and the paper retains every negative result alongside the gains.
Joint ten-feature
onset weights regress Chopin Op. 28/4 to 1/3 and Schumann Op. 48/5 to 2/3; sparse training-only selection, not
unconstrained expansion, is the win. Under the uniform dwell prior, extended exit cues trade one exact Bach BWV
847 seed for two gains (BWV 651 and Chopin return); the metric extended variant recovers BWV 847 3/3 but loses
one BWV 651 seed. Pair-MAP and marginal-median decoders disagree on Chopin and Schumann, as Proposition
7 and Example 2 anticipate; neither decoder is uniformly superior because they minimize different losses, so both
must be reported. Chopin seed 47 still narrowly favors the eight-bar alias at 0.480 under conditioned flat priors,
marginal-median decoding splits Schumann stage dwells, and geometric onset hazards remain biased everywhere
they are tested. The base long-dwell flat model without context remains a 0/3 negative and is retained alongside
the context fix. These tradeoffs emphasize that model selection in this setting is multi-objective across works and
36

## Page 38

decoders rather than a single scalar leaderboard.
10.4
Proof boundary and musicological limitations
The parent LilyPond proof registry verifies four of twelve remaining screening entries and blocks the other eight
explicitly (tbl. 6). Additive proof extension I resolves the separately tracked Schubert D. 828 with a three-event
publisher MIDI clock match.
Extension II resolves all four Chopin Op.
25/2 editions through the grace-aware
offset of Proposition 10, noting that LilyPond grace notes take zero logical score time but receive shortened MIDI
durations [LilyPond Project, 2026]. Extension III resolves both Chopin Op. 10/5 editions using split witnesses:
score/bar witnesses validate 85 full 2/4 bars (170 quarters), while the isolated MIDIdynamik control voice supplies 40
tempo directives matching all 41 publisher MIDI tempo events. This split-witness pattern and the monotonic layer
accounting formalised in Proposition 11, Proposition 12 and Theorem 1 show how exact source-bound proofs can
remain modular without weakening meter checks. Combined, 10/12 screening entries are verified and 2/12 remain
blocked (Saint-Saëns Op. 94 and Schubert D. 965); no other unproven screening entry was promoted, and frozen
parent and extension I/II/III registries and engines remain unchanged. The remaining blockers are qualitatively
different: Saint-Saëns Op. 94 has a publisher-MIDI tempo-map inconsistency that may require separate musicological
treatment, and Schubert D. 965 requires a multi-file macro-expansion and cross-staff meter proof. The source-bound
proof design follows a strict rule: a proof is registered only when source hash, literal lines, meter bar checks, and
tempo-event equality all pass Definition 8, Proposition 9 [MIDI Association, 2026].
10.5
Threats to validity
We separate four threats and state how each is addressed or left open. Internal validity: all six studies freeze source,
model and protocol hashes before execution, compare native RxInfer marginals with an independent Python recursion,
reproduce truth-poisoned packets bit-identically, and compare Python 3.14 and 3.15 outputs byte-for-byte Definition
6, Proposition 8. The remaining internal boundary is that truth poisoning checks the packet constructor rather than
every downstream script Remark 2; we mitigate this with source-hash freezes and isolated comparator protocols.
Construct validity: exact-cut recovery counts out of three registered mask seeds and mean posterior probabilities
measure algorithmic recovery under synthetic missingness, not listeners’ perceptual recovery, aesthetic preference,
or performance timing; active inference and music-cognition constructs motivate the models but are not measured
here [Matthews et al., 2026, Lerdahl and Jackendoff, 1983, Huron, 2006]. External validity: the corpus is small
and deliberately curated from public-domain Mutopia excerpts; three seeds repeat the same score under different
masks and are not independent musical works, and ten of twelve remaining screening entries plus one tracked entry
define a bounded proof corpus rather than a random sample of music. Generalization to larger repertoires, recorded
performances, audio recordings, or other notation systems remains untested.
Statistical conclusion validity:
deterministic counts and float audit bounds are receipts for frozen protocols, not population estimates with sampling
confidence intervals over composers or styles [Morris et al., 2019]; nested selection on few works can still be optimistic
or pessimistic for unseen corpora, and signed or joint arms illustrate how easily interpretation flips when features
are correlated [Varma and Simon, 2006, Arlot and Celisse, 2010]. Exact Clopper–Pearson intervals make the limited
resolution explicit: a 3/3 count at three seeds has 95% interval [0.292, 1.000], the smallest attainable two-sided
sign-flip p-value is 0.250, and the Chopin Op.
28/4 return repair combines a 0/3 →3/3 cut gain with only a
+0.001 mean-pair probability shift and wins/ties/losses 2/0/1 fig. 16, tbl. 8.
These intervals and tests describe
mask-level sensitivity rather than corpus-level uncertainty. They are essential to interpreting the positive results:
the contribution is an exact, reproducible state-space methodology and a set of bounded empirical findings, not a
universal tempo-tracking system.
10.6
Availability and next steps
The frozen claims are bounded by the supplied protocols, source digests, native chains, and independent audits.
The study stack and manuscript source are integrated into the public repository [Active Inference Institute, 2026],
and all findings required for reproduction are exposed through the template-rendered manuscript, tables, and fig-
ures [Friedman, 2026b,a]. This continuation edition is archived under Zenodo DOI 10.5281/zenodo.25579147 and
GitHub release v2026.12.23, while the original paper DOI and v2026.12.16 release tag remain tied to the ear-
lier publication. The next steps with the highest expected value are edition-specific proofs for the two remaining
blocked screening works (Saint-Saëns Op. 94 and Schubert D. 965 confirmed by the diagnostic audit), a broader
prospective corpus with work-level cross-validation and human-performed timing, listening studies testing whether
recovered clock and attack changes are perceptually preferred, and a formal treatment of multi-decoder reporting
37

## Page 39

that reports joint and marginal Bayes risks alongside exact recovery. A richer macro-expansion parser and explicit
multi-track MIDI tempo reconciliation would directly test whether the remaining proof blockers are parser limitations
or source-artifact inconsistencies.
11
Reproducibility and repository integration
11.1
Frozen revisions and runtime
The continuation study stack was frozen on local main at commit 05909237a0dce3aba199961c0a29e9146a21180
3 (tree 751e62ad68547d2b1e3509e05a60484cb00b23e3), with branch layers b3c648c (learned weights), 98b288f
(multi-cut dwell), 5fe8e80 (meter-change proofs), 3612552 (long-dwell compression), 7266b61 (onset-conditioned
dwell), 807982f (extended exit cues) and 0590923 (extended onset context). On 2026-12-23 the repository was
integrated without force-push through PR #5 (merge commit 10937cef6f373c706039249b14928bcca1634b88), the
existing green PR #4 (merge commit 930ee7567be1aa5139d3fab3f191f08d0a327acb), the manuscript revision
PR #6 (merge commit 463ad295d30098ea84552643f05b1bbfb015c67c), additive proof extension I PR #7 (merge
commit 932898a5cb93d9552b23d69273b5e09ad167dde9), additive proof extension II PR #8 (merge commit 45
e65f5dc70315471bf7eb28198bc2d6992ef146), and additive proof extension III PR #10 (merge commit 3a6a22
d57408f1584784b86edf84d17b7e5a7770, tree 6643ee962cda6532934b8a326a92dfb79a18e19f) [Active Inference
Institute, 2026]. The present expanded edition is a manuscript-only revision layered on that integrated evidence tree:
it changes no study protocol, native audit, frozen registry, or proof engine, and it leaves existing tag v2026.12.16
and the original paper DOI unchanged. This continuation edition is published with Zenodo DOI 10.5281/zenodo.
25579147 and GitHub release v2026.12.23.
The native runtime is Julia 1.13.4 with RxInfer 6.2.0 [Bagaev et al., 2023]. Protocols freeze source, GNN model,
and regression inputs by SHA-256: learned-weights (6c5a753c…), multi-cut (0fd876a0…), long-dwell (360a206c…),
conditioned-dwell (1323b1dc…), extended-exit-cues (d888479c…) and extended-onset-context (4e6116ef…), alongside
untouched parent protocols for flat-prior, eight-bar, and beyond-eight-bar studies. Additive proof extension I pins
15 inputs in meter-change-extension-protocol.json, including the unchanged parent registry and engine, locked
source and publisher MIDI files, and the extended grammar; its promoted D. 828 proof and four Chopin Op. 25/2
parser probes are stored under data/evidence/meter-change-proof-extension/.
Additive proof extension II
pins 16 inputs in meter-change-extension-ii-protocol.json, including unchanged parent and extension I reg-
istries/engines, locked Chopin sources and publisher MIDI, and the grace-aware proof module; its four promoted
Chopin Op. 25/2 proofs are stored under data/evidence/meter-change-proof-extension-ii/. Additive proof
extension III pins 16 inputs in meter-change-extension-iii-protocol.json, including unchanged parent and
extension I/II registries/engines, locked Chopin Op. 10/5 sources and publisher MIDI, and the split-witness proof
module; its two promoted proofs are stored under data/evidence/meter-change-proof-extension-iii/. Each
study packet and audit receipt is stored as immutable JSON evidence under data/evidence/ and checked by the
manuscript evidence registry Definition 6, Definition 7.
11.2
Local CI and byte identity
On the frozen stack tree and on tested PR head trees, run.sh check passed on Python 3.14 and 3.15 (98 of 98
repository tests each, plus the synthetic reference check); with additive proof extensions I-III, the full coupled_midi
discovery passes 167 of 167 tests on both Pythons (parent 150 plus 8 extension I, 5 extension II and 4 extension
III tests). All six study preflights and meter-change proof registry verification passed on both Pythons (14 of 14
final readiness checks). Every follow-up study produced zero differences under recursive cross-Python diff, including
rendered WAV and MIDI bytes in the long-dwell study. Independent audit receipts reproduce truth-poisoned packets
bit-identically, refit weights to zero delta, verify closure of protocol hashes, and bound native posterior errors at or
below 1.44e-15. The final merged trees equal the tested PR head trees, and the continuation files are unchanged
between each tested head tree and its merge commit.
11.3
Artifacts, commands, and template rendering
Study
directories
under
the
release
packet
carry
RESULTS.md,
frozen
protocol
JSON,
benchmark.json,
statistics.json,
native-audit.json,
qualification.json,
and verification.json;
the combined con-
tinuation bundle adds portable per-study ZIPs, a SHA-256 manifest, validation reports, and the manuscript
source and rendered outputs.
Reproduction commands are recorded in each RESULTS.md.
In brief, ex-
port
JULIA=/Volumes/GitVault/Local/tools/julia-1.13.4/bin/julia,
JULIA_DEPOT_PATH=/Volumes/
38

## Page 40

GitVault/Local/caches/julia-depot,
and
PYTHONPATH="$PWD/vendor:$PWD",
then
run
each
python -m
coupled_midi.<study>_benchmark on Python 3.15 and 3.14, compare outputs with diff -rq, and run the
matching audit script.
The manuscript source is rendered through the pinned docxology/template checkout at commit 0fe518f39b79bd
35e257d4f6ff518053d563a88a (tree 30248e8722ff73227b3c090829a57e913ef517f6) using the repository render
wrapper scripts/render-continuation.sh [Friedman, 2026b]. Stage 03 render produces the PDF and combined
HTML; stage 04 validation checks PDF integrity, transmission bookends, enabled outputs, Markdown structure,
output structure, figure registry, evidence registry, project design overlays, and artifact manifest (9 of 9 checks
passing). The evidence registry validates every numeric claim in the manuscript against frozen JSON artifacts and
an explicit claim ledger, with zero unsupported manuscript tokens. Exact three-seed statistics in tbl. 8 and fig. 16 are
regenerated deterministically from the frozen benchmark rows by scripts/build_derived_statistics.py, which
writes data/evidence/derived-statistics/derived-statistics.json with source SHA-256 digests, Clopper–
Pearson intervals, paired seed differences, and exact sign-flip p-values. Figures are generated deterministically from
the same JSON evidence and manuscript source by scripts/build_paper_figures_v2.py, which also synchronizes
docs/manuscript/figures/figure_registry.json from the manuscript figure declarations so captions, alternative
text, and registered labels cannot drift; the editorial cover artwork, seven-panel graphical abstract, formal definitions
and propositions, tables, and bibliography are all composed from the same source revision rather than assembled by
hand. Formal blocks are authored exclusively as labelled fenced Divs and cross-referenced by label, so Definition,
Proposition, Theorem, Lemma, Corollary, Example, Remark, equation, figure and table numbers are assigned at
render time and cannot go stale in revision.
The released artifacts are archived on Zenodo under DOI 10.5281/zenodo.25579147 and attached to GitHub release
v2026.12.23; the reproducible study and manuscript build described here produces the exact artifacts used for that
release, with no change to the earlier v2026.12.16 tag or the original paper DOI.
12
References
Active Inference Institute.
gnn-domain-music: Generalized notation notation music inference software.
GitHub
repository, 2026. URL https://github.com/ActiveInferenceInstitute/gnn-domain-music.
Sylvain Arlot and Alain Celisse. A survey of cross-validation procedures for model selection. Statistics Surveys, 4:
40–79, 2010. doi: 10.1214/09-SS054.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161. Version 6.2.0 used in this
study.
Leonard E. Baum and Ted Petrie. Statistical inference for probabilistic functions of finite state Markov chains. The
Annals of Mathematical Statistics, 37(6):1554–1563, 1966. doi: 10.1214/aoms/1177699147.
Sebastian Böck, Filip Korzeniowski, Jan Schlüter, Florian Krebs, and Gerhard Widmer. madmom: A new Python
audio and music signal processing library. In Proceedings of the 24th ACM International Conference on Multimedia,
pages 1174–1178, 2016. doi: 10.1145/2964284.2973795.
Olivier Cappé, Eric Moulines, and Tobias Rydén. Inference in Hidden Markov Models. Springer Series in Statistics.
Springer, New York, 2005. doi: 10.1007/0-387-28982-8.
Ali Taylan Cemgil and Bert Kappen. Monte carlo methods for tempo tracking and rhythm quantization. Journal of
Artificial Intelligence Research, 18:45–81, 2003. doi: 10.1613/jair.1121.
Arshia Cont. A coupled duration-focused architecture for real-time music-to-score alignment. IEEE Transactions on
Pattern Analysis and Machine Intelligence, 32(6):974–987, 2010. doi: 10.1109/TPAMI.2009.106.
Thomas M. Cover and Joy A. Thomas. Elements of Information Theory. Wiley, Hoboken, NJ, 2 edition, 2006. doi:
10.1002/047174882X.
Philippe Cuvillier and Arshia Cont. Coherent time modeling of semi-markov models with application to real-time
audio-to-score alignment.
In 2014 IEEE International Workshop on Machine Learning for Signal Processing
(MLSP), pages 1–6, 2014. doi: 10.1109/MLSP.2014.6958908.
39

## Page 41

Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston. Active inference
on discrete state-spaces: A synthesis. Journal of Mathematical Psychology, 99:102447, 2020. doi: 10.1016/j.jmp.
2020.102447.
Alexander P. Demos, Hamed Layeghi, Marcelo M. Wanderley, and Caroline Palmer. Staying together: A bidirectional
delay-coupled approach to joint action. Cognitive Science, 43(8):e12766, 2019. doi: 10.1111/cogs.12766.
Daniel P. W. Ellis. Beat tracking by dynamic programming. Journal of New Music Research, 36(1):51–60, 2007. doi:
10.1080/09298210701653344.
Sebastian Ewert, Bryan Pardo, Meinard Müller, and Mark D. Plumbley. Score-informed source separation for musical
audio recordings: An overview. IEEE Signal Processing Magazine, 31(3):116–124, 2014. doi: 10.1109/MSP.2013
.2296076.
G. David Forney. The Viterbi algorithm. Proceedings of the IEEE, 61(3):268–278, 1973. doi: 10.1109/PROC.1973.
9030.
Daniel Ari Friedman. Timing and tonal inference in changing musical ensembles. Active Inference Institute preprint,
Zenodo, 2026a. URL https://doi.org/10.5281/zenodo.25247867.
Daniel Ari Friedman. A template/ approach to reproducible generative research: Architecture and ergonomics from
configuration through publication. Zenodo, 2026b. URL https://zenodo.org/records/19139090.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026c. Project DOI.
Karl Friston. The free-energy principle: a unified brain theory? Nature Reviews Neuroscience, 11(2):127–138, 2010.
doi: 10.1038/nrn2787.
Trevor Hastie, Robert Tibshirani, and Jerome Friedman.
The Elements of Statistical Learning:
Data Mining,
Inference, and Prediction. Springer, New York, 2 edition, 2009. doi: 10.1007/978-0-387-84858-7.
David Huron. Sweet Anticipation: Music and the Psychology of Expectation. MIT Press, Cambridge, MA, 2006. doi:
10.7551/mitpress/6575.001.0001.
Frank R. Kschischang, Brendan J. Frey, and Hans-Andrea Loeliger. Factor graphs and the sum-product algorithm.
IEEE Transactions on Information Theory, 47(2):498–519, 2001. doi: 10.1109/18.910572.
Fred Lerdahl and Ray Jackendoff. A Generative Theory of Tonal Music. MIT Press, Cambridge, MA, 1983.
LilyPond Project. Lilypond: music notation for everyone. URL https://lilypond.org/.
LilyPond Project. Lilypond notation reference: Special rhythmic concerns (grace notes), 2026. URL https://lilypo
nd.org/doc/v2.25/Documentation/notation/special-rhythmic-concerns.
Tomas E. Matthews, Peter Vuust, and Jonathan Cannon. An active inference model of meter perception and the urge
to move to music. Annals of the New York Academy of Sciences, 1556(1):e70129, 2026. doi: 10.1111/nyas.70129.
Daniel McFadden. Conditional logit analysis of qualitative choice behavior. In Paul Zarembka, editor, Frontiers in
Econometrics, pages 105–142. Academic Press, New York, 1974.
MIDI Association. Standard midi files specification, 2026. URL https://www.midi.org/specifications.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Meinard Müller. Fundamentals of Music Processing: Audio, Analysis, Algorithms, Applications. Springer, Cham,
2015. doi: 10.1007/978-3-319-21945-5.
Marcus R. Munafò, Brian A. Nosek, Dorothy V. M. Bishop, Katherine S. Button, Christopher D. Chambers, Nathalie
Percie du Sert, Uri Simonsohn, Eric-Jan Wagenmakers, Jennifer J. Ware, and John P. A. Ioannidis. A manifesto
for reproducible science. Nature Human Behaviour, 1:0021, 2017. doi: 10.1038/s41562-016-0021.
Mutopia Project. Mutopia project: public-domain and creative commons sheet music archive. URL https://www.
mutopiaproject.org/.
B. A. Nosek, G. Alter, G. C. Banks, D. Borsboom, S. D. Bowman, S. J. Breckler, S. Buck, C. D. Chambers, G. Chin,
G. Christensen, M. Contestabile, A. Dafoe, E. Eich, J. Freese, R. Glennerster, D. Goroff, D. P. Green, B. Hesse,
M. Humphreys, J. Ishiyama, D. Karlan, A. Kraut, A. Lupia, P. Mabry, T. Madon, N. Malhotra, E. Mayo-Wilson,
40

## Page 42

M. McNutt, E. Miguel, E. L. Paluck, U. Simonsohn, C. Soderberg, B. A. Spellman, J. Turitto, G. VandenBos,
S. Vazire, E. J. Wagenmakers, R. Wilson, and T. Yarkoni. Promoting an open research culture. Science, 348(6242):
1422–1425, 2015. doi: 10.1126/science.aab2374.
Thomas Parr, Giovanni Pezzulo, and Karl J. Friston. Active Inference: The Free Energy Principle in Mind, Brain,
and Behavior. MIT Press, Cambridge, MA, 2022. doi: 10.7551/mitpress/12441.001.0001.
Lawrence R. Rabiner. A tutorial on hidden Markov models and selected applications in speech recognition. Proceed-
ings of the IEEE, 77(2):257–286, 1989. doi: 10.1109/5.18626.
Markus Schedl, Emilia Gómez, and Julián Urbano. Music information retrieval: Recent developments and applica-
tions. Foundations and Trends in Information Retrieval, 8(2–3):127–261, 2014. doi: 10.1561/1500000042.
David Temperley. The Cognition of Basic Musical Structures. MIT Press, Cambridge, MA, 2001.
Renee Timmers, Satoshi Endo, Adrian Bradbury, and Alan M. Wing.
Synchronization and leadership in string
quartet performance: a case study of auditory and visual cues. Frontiers in Psychology, 5:645, 2014. doi: 10.338
9/fpsyg.2014.00645.
Stefan T. Tomic and Petr Janata. Beyond the beat: Modeling metric structure in music and performance. The
Journal of the Acoustical Society of America, 124(6):4024–4041, 2008. doi: 10.1121/1.3006382.
Sudhir Varma and Richard Simon. Bias in error estimation when using cross-validation for model selection. BMC
Bioinformatics, 7:91, 2006. doi: 10.1186/1471-2105-7-91.
Andrew J. Viterbi. Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. IEEE
Transactions on Information Theory, 13(2):260–269, 1967. doi: 10.1109/TIT.1967.1054010.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, Myles Axton, et al. The
FAIR guiding principles for scientific data management and stewardship. Scientific Data, 3(1):160018, 2016. doi:
10.1038/sdata.2016.18.
Alan M. Wing, Satoshi Endo, Adrian Bradbury, and Dirk Vorberg. Optimal feedback correction in string quartet
synchronization. Journal of the Royal Society Interface, 11(93):20131125, 2014. doi: 10.1098/rsif.2013.1125.
Shun-Zheng Yu. Hidden semi-Markov models. Artificial Intelligence, 174(2):215–243, 2010. doi: 10.1016/j.artint.2
009.11.011.
41


---
*Extraction method: pymupdf*
