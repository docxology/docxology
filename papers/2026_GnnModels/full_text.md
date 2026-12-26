# Full Text: A source-bound reference corpus for Generalized Notation Notation models

> Extracted from `gnn-models-paper-2026.12.26.pdf`

> 6 figures extracted to `images/`

---

## Page 1

A source-bound reference corpus for
Generalized Notation Notation models
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662379

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Selecting the reference corpus
Figure 1: Three highlighted files among forty candidates probe fully observable, noisy and factorized models.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
What one observation changes
Figure 2: Observation two concentrates mass on state two. A noisy observation leaves one fifth on state one.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Following the two transitions
Figure 3: After reading zero, the actions predict different probabilities. Reading two increases both state one
probabilities.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Locating the common crossing
Figure 4: For every second reading the posterior difference changes sign at a prior of one fifteenth.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Selecting the reference corpus
1
2
What one observation changes
2
3
Following the two transitions
3
4
Locating the common crossing
4
5
Abstract
6
6
Why a model interchange needs scientific reference cases
6
7
Selecting contrasting models and preserving their identity
6
7.1
Varying the prior . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
How rapidly does the contrast change? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.3
From a measured reading to a prospective decision . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
A sharp threshold for a shared change in preferences . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
When an observed action is evidence about the earlier state . . . . . . . . . . . . . . . . . . . . . . .
8
8
Reproduced observation updates and preserved factor structure
9
8.1
Where the two actions exchange order . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Equal crossing, different sensitivity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8.3
How far the preferences can move before the decision changes . . . . . . . . . . . . . . . . . . . . . .
10
8.4
A change of sign from action selection alone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8.5
Which prior mixtures reverse the ordering?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
9
What the corpus detects and where its coverage ends
11
10 Conclusion
11
11 Availability
12
11.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
5

## Page 7

5
Abstract
Can a downstream tool select a model by name and independently check what its results mean? A filename alone
cannot distinguish a changed example from a changed reader, or a numerical reference from a structural example.
We present a small reference corpus for Generalized Notation Notation (GNN) that binds unchanged source bytes, a
machine-readable model record, and an explicit expectation to a versioned identifier. At one pinned source revision,
we selected 3 of 40 candidate files. Two cases exercise exact single-observation inference and one tests preservation
of a factorized representation. All 3 prespecified negative controls returned explicit refusals. The released artifacts
permit an offline check and a separate reproduction from the public reader. The evidence qualifies these cases for
interoperability studies and identifies the model classes that still lack reference experiments.
In a separate controlled model we varied the prior and derived the probability at which two actions exchange the
order of their final posteriors. The crossing occurs at 1/15 for all three second readings. Before that reading,
neutral preferences at the reference prior favor action one. We derive the smallest common preference change that
can remove this advantage. The minimum logit range is about 0.115901. At the crossing prior, every common
preference preserves equality.
We also compare two ways to encounter the same action. At a prior of 1/17, observing a state-dependent choice
reverses the ordering obtained by setting each action externally. The example gives exact probabilities and retains
support for both choices in each state.
6
Why a model interchange needs scientific reference cases
Two implementations can parse the same file and still disagree about which dimension represents a state, which
dimension represents an observation, or whether a program has silently collapsed several hidden factors. This
matters in active inference, where the observation likelihood and prior determine belief updates before an agent
evaluates policies [Da Costa et al., 2020]. A byte-for-byte interchange test answers a different question from a check
of the posterior.
GNN provides a notation for communicating active inference models across representations [Smékal and Friedman,
2023, Friedman, 2026]. Our corpus builds on that notation and uses its public reader as the authority for source
extraction. The corpus adds independently stated expectations, records the selection denominator, and exposes
limitations for each entry. This design follows the distinction between finding a resource and being able to reuse
and interpret it in the FAIR principles [Wilkinson et al., 2016]. The work evaluates reproducibility on a bounded
sample of that notation.
7
Selecting contrasting models and preserving their identity
We froze the public source at one commit, which the catalog records as ea5132424026d2d3659acff06abbc2eba99
0fb67. The public history was rewritten on 24 December 2026. The same Git tree is now commit f3645690ecc6
defaabfa243ea64ecc8d9e16ac05, so the source files are identical. We enumerated tracked Markdown files under
the example-model directory, excluding files named README, INDEX, or AGENTS. This defines an auditable
candidate set. We deliberately selected three cases spanning fully observable states, noisy latent-state inference,
and multiple factors and modalities.
Selection was purposive, so coverage here measures corpus inclusion and
cannot estimate parser success in the full upstream population.
For each selected case we kept the Git blob unchanged, recorded its path, license and SHA-256, and invoked the
public model reader in a separate process. The packaged record retains its own source digest and the upstream
syntax and type-check results. The verification program rejects a changed source, a changed record, or a record with
a mismatched source identity. A live-reader experiment repeats extraction from the same Git blobs and compares
the parsed structure, validation, model kinds, dimensions and numerical fields with the retained records.
6

## Page 8

For a single observation 𝑜, likelihood 𝐴𝑜𝑠, and initial state prior 𝐷𝑠, we calculated 𝑞𝑠= 𝐴𝑜𝑠𝐷𝑠/ ∑𝑗𝐴𝑜𝑗𝐷𝑗. Decimal
weights were converted to rational numbers before multiplication. We required nonnegative probabilities, a nor-
malized prior, unit column sums, and a nonzero denominator. These cases exercise one observation update. They
do not use the transition tensor or select a policy. For the factorized case we instead read the sizes of the declared
state factors and observation modalities, excluding bookkeeping variables by role.
We added a separately bound reference with two states, three readings and two possible actions. For the second
observation, we enumerated the joint paths through the previous and next states and summed the weights ending
in each next state. Each path weight multiplies the initial prior, first likelihood, selected transition and second
likelihood. This sums over the earlier state without updating the reported first posterior.
7.1
Varying the prior
For a sensitivity analysis we held the likelihood and both transitions fixed. Write 𝑝for the initial probability of state
zero. After reading zero, Bayes’ rule gives 𝑥= 6𝑝/(1 + 5𝑝). The two actions predict state zero with probabilities
𝑞0 = 2/5 + 𝑥/2 and 𝑞1 = 7/10 −𝑥/2. A second reading with likelihoods 𝑢, 𝑣> 0 in state order gives state one
probability
𝑓(𝑞) =
𝑣(1 −𝑞)
𝑢𝑞+ 𝑣(1 −𝑞).
(1)
Applying eq. 1 to the two predictions and subtracting gives
𝑓(𝑞1) −𝑓(𝑞0) =
𝑢𝑣(𝑥−3/10)
[𝑢𝑞0 + 𝑣(1 −𝑞0)][𝑢𝑞1 + 𝑣(1 −𝑞1)].
(2)
The denominator in eq. 2 stays positive.
All three readings therefore give the same crossing, at 𝑥= 3/10 or
𝑝= 1/15. We compared the sequential calculation with enumeration of all latent paths at each prior 𝑖/120 for
integer 𝑖from zero through 120. This grid includes the exact tie and both endpoints. All calculations used rational
arithmetic.
7.2
How rapidly does the contrast change?
A shared crossing leaves a second question. Does changing the prior by a small amount move each contrast equally?
Define 𝑍𝑎= 𝑢𝑞𝑎+𝑣(1−𝑞𝑎) and Δ(𝑝) = 𝑓(𝑞1)−𝑓(𝑞0) for a fixed second reading. Because 𝑓′(𝑞) = −𝑢𝑣/[𝑢𝑞+𝑣(1−𝑞)]2
and the two predictions move at rates 𝑞′
0 = 3/(1 + 5𝑝)2 and 𝑞′
1 = −𝑞′
0, the chain rule gives
Δ′(𝑝) =
3𝑢𝑣
(1 + 5𝑝)2 ( 1
𝑍2
0
+ 1
𝑍2
1
) > 0.
(3)
This proves strict increase over the entire prior interval, including the gaps between the plotted points. At the
crossing both predictions equal 11/20, so the slope simplifies to (27/8)𝑢𝑣/[(11𝑢+ 9𝑣)/20]2.
We checked each slope a second way. For each action we summed the joint masses of both readings and each
terminal state separately for each possible starting state. Mixing those masses with weights 𝑝and 1 −𝑝gives an
aﬀine numerator and denominator for the posterior. We differentiated their ratio directly, then subtracted the two
rates.
The positive sign in eq. 3 rules out a second crossing for a fixed reading. The magnitudes still depend on the
likelihoods.
7

## Page 9

7.3
From a measured reading to a prospective decision
A second reading is unavailable at action selection. To separate that decision from the filtering comparison, we
retain the first observation 0 and sum over the possible next readings. Our convention uses discrete risk plus
ambiguity [Da Costa et al., 2020]. We specify the future belief and policy terms explicitly because the placement
of preferences matters when comparing expected and generalized objectives [Parr and Friston, 2019].
Let 𝐴be the column-stochastic likelihood, 𝑟𝑎the predicted state law for action 𝑎, 𝑦𝑎= 𝐴𝑟𝑎and 𝑃the initial
state law. Define ℎ𝑠= 𝐻(𝐴⋅𝑠) in nats. Let 𝑐𝑑denote the softmax of a vector 𝑑of outcome preference logits. The
reference stores 𝑑= 0. At the exact first posterior, variational free energy equals the surprisal of the observed
reading. The one-step expected free energy uses the forecast.
𝐹0 = −log(𝐴𝑃)0,
𝐺𝑎(𝑑) = 𝐷KL(𝑦𝑎‖ 𝑐𝑑) + 𝑟⊤
𝑎ℎ.
(4)
For this example choose policy weights 𝑤= (2/3, 1/3) and policy prior 𝑢= (1/2, 1/2). They stay fixed when the
state prior changes. For a trial future state law 𝑏𝑎define the future contribution 𝐽𝑎and the generalized objective
ℱby
𝐽𝑎(𝑏𝑎) = 𝐷KL(𝑏𝑎‖ 𝑟𝑎) + 𝐷KL(𝐴𝑏𝑎‖ 𝑐𝑑) + 𝑏⊤
𝑎ℎ.
(5)
ℱ(𝑏) = 𝐹0 + 𝐷KL(𝑤‖ 𝑢) + ∑
𝑎
𝑤𝑎𝐽𝑎(𝑏𝑎).
(6)
Substitution into eq. 5 gives 𝐽𝑎(𝑟𝑎) = 𝐺𝑎(𝑑). The first two terms in eq. 6 remain. Equality at prediction establishes
neither that 𝑟𝑎minimizes 𝐽𝑎nor that the three functionals are interchangeable.
7.4
A sharp threshold for a shared change in preferences
Write 𝑔(𝑑) = 𝐺0(𝑑) −𝐺1(𝑑), 𝑣= 𝑦0 −𝑦1 and 𝑇= 1
2 ∑𝑖|𝑣𝑖|. The softmax log normalizer in eq. 4 cancels between
the actions. Subtracting the smallest logit leaves the contrast unchanged because ∑𝑖𝑣𝑖= 0.
𝑔(𝑑) = 𝑔(0) −𝑣⊤𝑑,
|𝑔(𝑑) −𝑔(0)| ≤𝑇(max
𝑖
𝑑𝑖−min
𝑖
𝑑𝑖).
(7)
The positive and negative parts of 𝑣each have mass 𝑇. For positive 𝑔(0) place the largest logit on all positive
components of 𝑣and zero elsewhere. For negative 𝑔(0) select the negative components. Both constructions attain
eq. 7. When 𝑇> 0 the least logit range that can produce a tie is therefore
𝑠tie = |𝑔(0)|/𝑇.
(8)
The tie is attained. Starting from a strict ranking, a strict reversal requires a larger range. At the identical forecasts
of this meter the two actions have equal ambiguity as well. Thus all shared logits give a tie and eq. 8 is undefined.
Allowing each action its own preference law removes the cancellation and changes the problem.
7.5
When an observed action is evidence about the earlier state
With the action set externally, the first reading fixes the initial posterior 𝑥. Now suppose an observer records a
choice made with known probabilities 𝑒𝑖= 𝑃(𝑎∣𝑆0 = 𝑖, 𝑜0 = 0), while the observer cannot see 𝑆0. This is the
distinction between conditioning on an action and setting it by intervention [Pearl, 1995]. Assume that given the
state and action the transition and sensor laws are unchanged. Write 𝑚𝑎= 𝑥𝑒0 + (1 −𝑥)𝑒1. When 𝑚𝑎> 0, the
selected action changes the earlier posterior by
8

## Page 10

𝑥𝑎= 𝑥𝑒0
𝑚𝑎
,
𝑥𝑎−𝑥= 𝑥(1 −𝑥)(𝑒0 −𝑒1)
𝑚𝑎
.
(9)
By eq. 9 a state-independent choice leaves 𝑥fixed. An action that never occurs gives no conditional distribution.
We can still compute its externally set trajectory in the specified model. Substitution into the two transitions gives
the selected forecast gap
𝑞obs
0
−𝑞obs
1
= 𝑥0 + 𝑥1
2
−3
10.
(10)
The fixed-action gap is 𝑥−3/10. The posterior probability of state zero after any common second reading is strictly
increasing in its forecast. Opposite signs of these two gaps therefore reverse the posterior ordering for every second
reading in this model.
8
Reproduced observation updates and preserved factor structure
The selected files represent 7.5% of the 40 candidates at the pinned revision. Each selected file passed the core
syntax and type-check gates and its packaged record matched the corresponding source hash. A separate core
invocation reproduced every compared field. The census lists all candidate paths, including files in continuous,
multiagent, and hierarchical directories outside the selected subset.
Model and input
Independently specified expectation
Outcome
Simple MDP, third
observation
Four equiprobable states with an identity
likelihood
Posterior concentrated on the
third state
Two-state bistable, first
observation
Uniform prior with 80% observation accuracy
Posterior in source order was 4/5,
1/5
Factorized posterior
Separate location and goal factors, and two
observation modalities
State sizes 4 and 2, observation
sizes 3 and 2
The negative controls attempted a flat update on a multifactor record, selected an out-of-range observation, and
supplied an observation with zero predictive probability. Each produced a distinct diagnostic and no posterior.
Separate integrity tests altered the model bytes and then altered the catalog hash to match them. The second
alteration exposed the independent check against the source digest retained in the core record.
The controlled fixture sits outside the archived corpus census. Both actions give first posterior (2/3, 1/3) after
reading zero. After reading two, action zero gives (11/39, 28/39) and action one gives (11/144, 133/144). The
different results provide a check on action selection and transition axes.
8.1
Where the two actions exchange order
For the original prior 𝑝= 1/4, action one yields the greater probability of state one at each possible second reading.
Below 𝑝= 1/15 the comparison reverses. At the crossing the actions have identical predictions. All 363 paired
comparisons agreed exactly with latent-path enumeration.
Second reading
State one after action zero
State one after action one
Difference
0
2/35
19/85
99/595
1
8/41
38/71
990/2911
2
28/39
133/144
385/1872
9

## Page 11

Figure 5: Posterior mass by state after one observation. The four bars for the fully observable case show that
only state index 2 retains mass. The two bars for the noisy case preserve uncertainty about the unobserved state.
Printed fractions are the exact values used by the verification program.
Each row conditions on the same pair of readings under both actions. The readings themselves can have different
probabilities under the two actions. The comparison alone supplies no preference or optimal policy.
8.2
Equal crossing, different sensitivity
At the crossing the derivatives of the three contrasts are 36/25, 900/289 and 4725/2738 in reading order. For a
one percentage point increase in the prior probability of state zero, the tangent lines therefore predict increases of
about 1.44, 3.11 and 1.73 percentage points in the respective contrasts. These are local linear approximations. The
steepest curve near the tie corresponds to reading one, even though all three curves change sign together.
8.3
How far the preferences can move before the decision changes
At prior 1/4, reading zero has mass 9/40 and leaves posterior probability 2/3 on state zero. Thus 𝐹0 = 1.491655
nats to six decimal places. The predicted probabilities of state zero are 11/15 and 11/30. With neutral preferences
eq. 4 gives 0.910489 and 0.884991 nats. Minimizing the prospective cost selects action one before any second reading
arrives.
At prediction the generalized objective is 2.450277 nats. Substituting a uniform future state law in eq. 5 gives
0.990775 and 0.904850 nats. This changes both future contributions while preserving the first observation and the
policy weights.
Substituting the forecast distance 11/50 in eq. 8 gives a tie at a logit range of about 0.115901. Raising the logits
of readings zero and one together by this amount, relative to reading two, removes the advantage of action one.
Increasing that shift by ten percent favors action zero. At prior 1/15 the forecast distance vanishes. These two ties
have different causes and respond differently to a further change of preferences.
8.4
A change of sign from action selection alone
Let the probabilities of choosing action zero in states zero and one be 3/4 and 1/4. At the reference prior 1/4, the
first reading gives 𝑥= 2/3. Observing action zero increases this to 6/7 by eq. 9. After reading two, the probability
of state zero is 29/71 for the selected action and 11/39 for the externally set action.
10

![page11_img1.png](images/page11_img1.png)

## Page 12

At prior 1/17 the ordering itself changes. The externally set gap in predicted state zero probabilities is −3/110.
The selected posteriors are 9/17 and 1/9, so eq. 10 gives 31/1530 > 0. Each action has positive probability in
each state. Thus the reversal does not require missing support. It follows from comparing different state mixtures.
Inferring an intervention from observational records requires additional assumptions about selection.
8.5
Which prior mixtures reverse the ordering?
The first reading multiplies the state odds by six. Observing action zero then multiplies them by three, while
observing action one divides them by three.
Thus the two selected state probabilities are 18𝑝/(1 + 17𝑝) and
2𝑝/(1 + 𝑝). Substitution into eq. 10 gives the following forecast differences, taking action zero minus action one in
both comparisons.
𝑔set = 3(15𝑝−1)
10(1 + 5𝑝),
𝑔obs = (19𝑝−1)(11𝑝+ 3)
10(1 + 17𝑝)(1 + 𝑝).
(11)
All denominators in eq. 11 are positive.
The observed forecasts tie at 1/19 and the imposed forecasts tie at
1/15. The orders disagree exactly on the open interval between these priors. A common next reading preserves
both orders because its two likelihoods are positive. The interval depends on how the action was selected. It
concerns probabilities alone. Comparing expected free energies also requires specifying preferences and accounting
for ambiguity.
9
What the corpus detects and where its coverage ends
A single model can succeed for accidental reasons. Transposing the symmetric bistable likelihood leaves it un-
changed, and an identity matrix also equals its transpose. Together these cases can detect lost conditioning and
bad observation indexing, but they cannot establish correct likelihood orientation in a backend. The separate
controlled fixture has an asymmetric three-by-two likelihood. Its first row distinguishes the state columns, and
its third row favors the other state. The factorized case asks a different question: preserving distinct factor and
observation axes is directly testable even where a consumer has no appropriate inference algorithm.
The archived census covers three model records, one source revision and two static observation updates.
The
controlled extension covers a single independently authored model and two action choices.
Upstream changes
can add examples or fix model semantics, making both the selection denominator and reference values revision
dependent. Stable identifiers and per-artifact digests allow later studies to describe precisely which inputs changed.
A downstream engine can use these artifacts to test its numerical behavior and retain its own runtime and tolerance
alongside the catalog reference.
The detailed receipt, census, original files, generated figure and reproduction entry point accompany this paper.
Together they allow a reviewer to distinguish a change in presentation, model content, reader extraction and
numerical interpretation.
10
Conclusion
A reference corpus is most useful when a failure points to its cause. This one separates four: changed source
bytes, a changed record, a different reader and a different calculation. The static cases test conditioning and factor
structure. The controlled case adds exact targets for likelihood orientation, transition axes and action selection. Its
algebra also gives three results that a numerical tool can be tested against. The two actions tie at a prior of 1/15.
The least shared preference range that removes the advantage of action one is about 0.115901. With the choice
probabilities used here, observed and imposed actions give opposite orders exactly between 1/19 and 1/15. The
corpus is small by design. Continuous, multiagent and hierarchical models need expectations of their own, derived
independently of any engine, before they can join it.
11

## Page 13

11
Availability
The catalog, the receipts, the study program and the proofs are in the public repository. Version 2026.12.16 is
archived on Zenodo [Active Inference Institute, 2026b]. The runner that applies these cases to native engines has
its own archive [Active Inference Institute, 2026a]. The repository, including this text and its figures, is available
under the Apache License 2.0. Each catalog entry also records the license of its source model.
11.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search, figures and
writing. This is a preprint. The computational checks do not constitute independent peer review.
12

## Page 14

References
Active Inference Institute. gnn-execute, version 2026.12.16, 2026a. URL https://doi.org/10.5281/zenodo.25308240.
Active Inference Institute. gnn-models, version 2026.12.16, 2026b. URL https://doi.org/10.5281/zenodo.25308245.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston.
Active
inference on discrete state-spaces: A synthesis.
Journal of Mathematical Psychology, 99:102447, 2020.
doi:
10.1016/j.jmp.2020.102447.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zenodo.7803313.
Project DOI for all versions.
Thomas Parr and Karl J. Friston. Generalised free energy and active inference. Biological Cybernetics, 113(5):
495–513, 2019. doi: 10.1007/s00422-019-00805-w.
Judea Pearl. Causal diagrams for empirical research. Biometrika, 82(4):669–688, 1995. doi: 10.1093/biomet/82.4.
669.
Jakub Smékal and Daniel Ari Friedman.
Generalized Notation Notation for Active Inference models.
Active
Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, et al. The FAIR guiding principles for scientific
data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.2016.18.
13


---
*Extraction method: pymupdf*
