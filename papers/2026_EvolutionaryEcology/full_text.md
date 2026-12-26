# Full Text: Recovering Classical Evolutionary Ecology from Generative Models: Selection, Drift, and Coarse-Graining under Active Inference

> Extracted from `fep_evolution-0.1.0.pdf`

---

## Page 1

Recovering Classical Evolutionary Ecology from
Generative Models
Selection, Drift, and Coarse-Graining under Active Inference
Daniel Ari Friedman
Active Inference Institute |
daniel@activeinference.institute |
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24522522
2026-11-29
GRAPHICAL ABSTRACT
From cues to descendants
When do inference within a lifetime and population change across generations agree?
Private cues
Each agent reads the shared resource.
GNN belief update
The inherited type sets the model.
World update
Joint actions change the resource.
Policy and action
Score policies, sample an action.
External offspring law
2 individuals, 1 resource. Weight parents by action and resource, then sample a fixed census.
Resource carried forward
Stays shared at the next census.
Inherited types
Descendants inherit sampled types.
01  WITHIN A LIFETIME
02  ACROSS GENERATIONS
9 CLASSICAL SETTINGS AND WHAT THE MODELS SHOW
Badges mark each setting's subsection.
.2
Bayes conditioning
Selection matches conditioning
only for likelihood weights.
.3
Price equation
Selection and transmission
are separate terms.
.4
Wright–Fisher drift
Sampling lineages that fix
shifts the early course.
.5
Lande–Arnold
A gradient forecast needs
vanishing residual covariance.
.6
Kelly–Cohen growth
Whether a cue helps depends
on reliability and persistence.
.7
Filtering, learning
Contact change is separate
from state filtering.
.8
Moran reduction
Coarse forecasts can fail;
a full cycle can recover.
.9
Ecological feedback
Cue use alters the shared
resource and inherited types.
.10
Classical transport
Order effects need no
nonclassical substrate.
KINDS OF EVIDENCE
AN EMPIRICAL STUDY MUST SPECIFY
Analytical identity
Lean proof of selected results
Exact enumeration of finite laws
Controlled simulation
Measured: held-out mouse foraging records
Who enters each census
What is transmitted
What each observer can miss
The interval between censuses
Without them, fits cannot test inheritance.
RED  Process and outcome
GREEN  Retained census state
BLUE  Inference and policy
The question is when inference within a lifetime and population change across generations agree. The cover shows the model loop from
cues through belief, policy and action to reproduction and transmission, each classical setting with its badge and finding, the kinds of
evidence, and what an empirical study must specify. Red marks physical processes and outcomes. Green marks retained census states.
Blue marks agent inference and policy.
Version 0.1.0 | License Apache-2.0
https://doi.org/10.5281/zenodo.24522522 | github.com/ActiveInferenceInstitute/FEP_Evolution

## Page 2

GRAPHICAL CONCORDANCE
01 / 03
Population change and inheritance
Name the parent census, the inherited carrier and any event used to select trajectories.
.3
Price accounting separates selection from transmission
(1/2, 1/4, 1/4)
(1/3, 1/3, 1/3)
same realized tree
chronological branch choice
uniform descendant sampling
CLASSICAL BASELINE
Weight parent traits z by
reproductive output w.
Track assigned descendants.
MODEL EXTENSION
Weight life stages by value.
Keep reproduction and trait
transmission separate.
DISCRIMINATING TEST
Hold the tree fixed. Compare
founder-followed paths and
samples of descendants.
Δ̄z = Covp (w, z)/̄w + psel[(z0 ∣g) −z]
CONDITION Stage weighting only: the stage projection and its reproductive values for each type.
EVIDENCE
Tree arithmetic and Lean reweighting. Sampling rules change path probabilities.
FINDING
Selection and transmission are separate terms; descendant sampling reweights paths.
.4
Wright–Fisher counts under fixation ascertainment
(8, 12, 6, 1)/27
(0, 4, 4, 1)/9
(0, 4, 16, 9)/29
next count from the focal copy
given eventual fixation
given fixation by the deadline
CLASSICAL BASELINE
At a fixed parental count,
neutral offspring counts
follow a binomial law.
MODEL EXTENSION
Weight each next count by
its chance of fixation by
the recorded deadline.
DISCRIMINATING TEST
Hold the start fixed.
Compare the count laws
shown above.
K[T](j ∣i) = K(j ∣i)hT −1(j)/hT(i)
CONDITION The conditional law requires positive fixation probability by the deadline.
EVIDENCE
Census of 3 copies: enumeration and Lean terminal reweighting check the law.
FINDING
Sampling only lineages that later fix changes the apparent early neutral course.
.5
Lande–Arnold gradients and the additive response
phenotypic association
genetic carrier + inheritance
shift in mean breeding value
CLASSICAL BASELINE
Project relative fitness on
phenotypes. P is phenotypic
covariance, β the slope.
MODEL EXTENSION
Separate breeding value a
from phenotype z. Include
genetic covariance G.
DISCRIMINATING TEST
Compare inherited change.
Vary residual covariance
and transmission.
S = Pβ,
Δ̄a = Gβ + Cov(a, ε) + T
CONDITION The additive breeder prediction needs residual covariance and transmission bias to vanish.
EVIDENCE
Exact finite regression control. Singular P leaves gradient directions unidentified.
FINDING
A gradient predicts the inherited response only under stated covariance conditions.
RED  Process or observation
GREEN  Reference or check
BLUE  Model or prediction
A badge such as .3 marks subsection x.3 of the Introduction, Methods, Results and Discussion.
Population change and inheritance. Red marks realized ancestry, phenotype and fixation events. Green marks classical laws and
recovery checks. Blue marks modeled conditioning and inheritance. Each card ends with its finding.

## Page 3

GRAPHICAL CONCORDANCE
02 / 03
Inference, growth and adaptation
Compare what a record reveals about hidden states, growth and adaptive change.
.2
Bayesian conditioning with paired observations
p(h)
p(h)Lo(h)
p(h)Lo(h)/Zo
predicted state law
weight by the observed record
divide by evidence to normalize
CLASSICAL BASELINE
Weight each state by the
record likelihood. Normalize
by the evidence.
MODEL EXTENSION
Read the same census again.
Use joint evidence to update
the biological state law.
DISCRIMINATING TEST
Keep every report-pair
probability equal. Compare
loss after 2 missed reads.
q ⋆(h ∣o) = p(h)Lo(h)/Zo,
F(q) = DKL(q‖p(h ∣o)) −log Zo
CONDITION Paired reads: specific, conditionally independent, overlapping reads identify cause mass.
EVIDENCE
Equal paired-record laws can yield different forecasts when reads are dependent.
FINDING
Selection equals conditioning only when weights are proportional to a stated likelihood.
.6
Kelly–Cohen growth in a shared fluctuating environment
n0
Me1Me0n0
log(1Tn2/1Tn0)
starting phenotypes
environments in sequence
log growth for this history
CLASSICAL BASELINE
Multiply reproductive
matrices in world order.
Then take log abundance.
MODEL EXTENSION
Fix the GNN model. Vary the
physical cue and compare
retaining or switching.
DISCRIMINATING TEST
Enumerate world histories.
Compare cue-conditioned and
cue-blind diversification.
nt + 1 = Metnt,
ΛT = [log((1TnT)/(1Tn0))]/T
CONDITION Shared Markov world, positive totals, and private draws averaged in a cohort.
EVIDENCE
Native GNN and exact histories compare policy scores with realized growth.
FINDING
Whether a cue helps growth depends on cue reliability, persistence and switching cost.
.7
State filtering, precision learning and synaptic change
generated observations
precision + contacts
filtered phase posterior
CLASSICAL BASELINE
Filter a hidden state with
a transition and likelihood
at fixed parameter values.
MODEL EXTENSION
GNN conditions on phase.
Residual precision and
contacts adapt separately.
DISCRIMINATING TEST
Hold contacts fixed as a
control. Score predictions
on a separate sequence.
qt(s) ∝A(ot ∣s)[Bqt −1] (s),
precision ≠state belief
CONDITION Specify observation and contact laws. Score a separate held-out sequence.
EVIDENCE
The synthetic comparison tests held-out prediction under declared parameters.
FINDING
Changing contacts alters held-out prediction, apart from fast state estimation.
RED  Process or observation
GREEN  Reference or check
BLUE  Model or prediction
A badge such as .3 marks subsection x.3 of the Introduction, Methods, Results and Discussion.
Inference, growth and learning. Red marks observed records, environments and synaptic input. Green marks classical references
and checks. Blue marks model predictions, learned contacts and posteriors. Each card ends with its finding.

## Page 4

GRAPHICAL CONCORDANCE
03 / 03
Scale, ecology and probability
Choose the census clock, state partition and observation protocol before reducing a model.
.8
Renormalization depends on the census clock and record
CRGp0 = e0
CRGM2LRG
(CRGMLRG)2
same initial bin
cycle, lift at the lag
lift at every census
CLASSICAL BASELINE
Moran birth–death rates
define the fine census and
its physical event clock.
MODEL EXTENSION
Track evidence, survivor
composition and the state
needed at the next census.
DISCRIMINATING TEST
Compare a reduction at
lag 2 with successive
per-census reductions.
DKL(J‖̃J) = DKL(Bern(Z)‖Bern(̃Z)) + ZDKL(ρ‖̃ρ)
CONDITION Cycle: a reduction over 2 censuses recovers the forecast.
EVIDENCE
Repeated reduction loses the cycle phase. Moran threshold bins show transient error.
FINDING
Thresholds lose accuracy; in a cyclic example a full-cycle reduction recovers it.
.9
Ecological first exit, follow-up and detection
(R0, n0)
(τ, Jexit)
(Ot, 1, Ot, 2) ∣Xt
start from a mixed census
time and cause of first exit
reads at the same census
CLASSICAL BASELINE
An inherited resource can
change reproduction across
successive censuses.
MODEL EXTENSION
Track first loss or fixation.
Declare the last census and
what a visit can detect.
DISCRIMINATING TEST
Separate a skipped visit
from a missed detection
and a confirmed outcome.
Pr(Rt ∣τ > T) ∝Pr(Rt, τ > t) Pr(τ > T ∣Rt, τ > t)
CONDITION An event at the observation limit remains visible when the census detects its cause.
EVIDENCE
Compare the event clock, the survey schedule, and observer dependence separately.
FINDING
Cue use alters the shared resource and the types that later generations inherit.
.10
Classical transport and measurement order
p ⟼Kp
diag(p) ⟼diag(Kp)
Z → X
X → Z
classical state channel
same transport on diagonal states
separate joint laws by order
CLASSICAL BASELINE
A stochastic channel K
transports a classical law p
on stated outcome labels.
MODEL EXTENSION
Encode p on a diagonal.
Construct the corresponding
trace-preserving channel.
DISCRIMINATING TEST
Recover classical transport.
Separately compare opposite
instrument orders.
K(diag p) = diag(Kp),
p0 = Kp
CONDITION Use the same outcome labels for each instrument order.
EVIDENCE
Exact diagonal recovery and a separate calculation for ordered instruments.
FINDING
Classical transport is recovered; order effects need no nonclassical substrate.
RED  Process or observation
GREEN  Reference or check
BLUE  Model or prediction
A badge such as .3 marks subsection x.3 of the Introduction, Methods, Results and Discussion.
Scale, ecology and probability. Red marks demographic events, observation records and measurement order. Green marks
retained states and classical references. Blue marks candidate reductions and model embeddings. Each card ends with its finding.

## Page 5

Abstract
Background. Organisms adjust their behavior within a lifetime. Populations change across generations through who
reproduces, what is transmitted, and which environments descendants meet. Active inference describes the first process
as inference and action under a generative model. Classical evolutionary theory describes the second with laws for
selection, drift, inheritance and growth. We ask when the descriptions agree, what each must specify before they can
be compared, and which predictions survive when a model is read at a coarser scale.
Methods. We build finite models in which agents infer hidden environmental states from cues and choose actions by
expected free energy. A separate reproductive law turns realized actions and environmental states into descendants,
so inference and reproduction are never assumed to be the same thing. Each model whose inference is reported is
authored as a Generalized Notation Notation (GNN) file. Each classical law is then studied in a setting where it can
be computed exactly: Price accounting, Wright–Fisher sampling, the Lande–Arnold response, Kelly–Cohen growth
with cue-driven switching, state filtering with synaptic change, coarse-graining of Moran dynamics, ecological feedback
through a shared resource, and classical transport with ordered measurements. The evidence across these 9 settings
comes from analytical identities, machine-checked Lean proofs of selected results, exact enumeration and controlled
simulation. A single comparison uses measured behavior: leaving rules fitted to public mouse patch-foraging records
and scored on held-out sessions and held-out animals.
Results.
Selection by reproductive weight equals Bayesian conditioning when the weights are proportional to the
likelihood of a stated observation, and the models show where the correspondence stops. Selection and transmission
are separate terms, and selection on measured traits predicts an inherited response only under stated covariance and
inheritance conditions. Sampling only the lineages that later fix changes the apparent early course of a neutral population,
so the sampling event belongs in the model. Using a cue raises long-run growth in some fluctuating environments and
lowers it in others, depending on cue reliability, environmental persistence and the cost of switching. Scoring policies
by expected free energy and maximizing long-run growth are different criteria, and in the primary experiment the
policy scored by expected free energy and the preference-only policy grew at different rates. Changing synaptic contacts
changes prediction on held-out sequences, which separates slow structural change from fast state estimation. Coarse
descriptions can fail. A thresholded Moran process loses forecast accuracy. In a cyclic example, aggregating across a
full cycle recovers the forecast, while reconstructing the hidden state at every census does not. A coarse record can
keep the probability of absorption while merging fixation with loss. Survey models that assign the same probability to
every record can still disagree about the next census, so the record alone does not fix the forecast. When agents share
a resource, cue use in a generation alters the resource and the composition that later generations inherit. A diagonal
operator embedding recovers classical stochastic transport, and a classical stored bit with disturbance reproduces the
order effects of the measurement protocol, so neither result indicates a nonclassical substrate. In the mouse records,
the rule with the lowest held-out loss within animal was belief-state reward rate, and with a held-out animal it was
belief-state reward rate.
Implications for biology. The results state what an empirical study must specify before an inference model and
an evolutionary model can be tested together: who enters each census, what is transmitted, what each observer can
miss, and the interval at which the population is read. With these stated, models of behavior and classical models
of population change make joint predictions that link cue histories and actions to offspring counts and environmental
measurements across generations. Without them, a behavioral fit carries no information about inheritance or fitness,
and agreement at a single scale does not transfer to another. The evidence is analytical and synthetic apart from the
mouse comparison, which concerns those animals and that task and does not test inheritance, reproduction or fitness.
Availability.
The monograph, the code that generates every reported value, and the Lean target are archived at
https://doi.org/10.5281/zenodo.24522522. The source repository is https://github.com/ActiveInferenceInstitute/FEP_Evolution
4

## Page 6

Contents
Abstract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
Reading guide to notation and ontology . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
1
Introduction to inference and evolution across biological scales . . . . . . . . . . . . . . . . . . . . .
12
1.1
From classical biological laws to multiscale generative models . . . . . . . . . . . . . . . . . . .
13
1.1.1
Classical models make biological assumptions testable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
1.1.2
How well learned predictors transfer depends on what is held out . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
1.1.3
Generative models connect those predictions to mechanism and scale . . . . . . . . . . . . . . . . . . . . . . . . . .
14
1.1.4
Each setting keeps its title and order through every part of the monograph . . . . . . . . . . . . . . . . . . . . . .
14
1.2
Bayesian conditioning, reproductive selection, and variational free energy . . . . . . . . . . .
15
1.2.1
Selection and conditioning share an operator, and free energy bounds evidence . . . . . . . . . . . . . . . . . . .
15
1.2.2
A Bayesian reading must name the event and estimate its likelihood independently . . . . . . . . . . . . . . . . .
16
1.2.3
Does a cue-conditioned policy change selection at fixed policy scores?
. . . . . . . . . . . . . . . . . . . . . . . . .
16
1.3
Price accounting for reproductive selection and trait transmission . . . . . . . . . . . . . . . .
16
1.3.1
The Price equation partitions change into selection and transmission . . . . . . . . . . . . . . . . . . . . . . . . . .
16
1.3.2
A comparison must fix the ancestor census and the descendant assignment . . . . . . . . . . . . . . . . . . . . . .
16
1.3.3
Which effects of an inherited controller are selection and which are transmission? . . . . . . . . . . . . . . . . . .
16
1.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations . . . . . . . . . . . .
16
1.4.1
A Wright–Fisher transition specifies a distribution of descendant counts . . . . . . . . . . . . . . . . . . . . . . . .
16
1.4.2
A comparison must state the offspring law, the sampling schedule, and the inclusion rule . . . . . . . . . . . . .
17
1.4.3
Which differences between count laws change the forecast of fixation?
. . . . . . . . . . . . . . . . . . . . . . . . .
17
1.5
Lande–Arnold selection gradients and the inherited response . . . . . . . . . . . . . . . . . . . .
17
1.5.1
Selection gradients measure phenotypic selection by regression on traits . . . . . . . . . . . . . . . . . . . . . . . .
17
1.5.2
A predicted response needs genetic covariance and a transmission model . . . . . . . . . . . . . . . . . . . . . . . .
17
1.5.3
What must an inference-sensitive trait supply for its inherited response to be predicted? . . . . . . . . . . . . .
17
1.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments . . . . . . . . . .
17
1.6.1
Growth compounded over a history differs from the return in a single episode . . . . . . . . . . . . . . . . . . . .
17
1.6.2
Reactions and reproductive returns must be tested on the same environmental histories . . . . . . . . . . . . . .
18
1.6.3
What does acting on a cue earn, and what can measured records add? . . . . . . . . . . . . . . . . . . . . . . . . .
18
1.7
Generative filtering, precision learning, and synaptic adaptation . . . . . . . . . . . . . . . . .
18
1.7.1
Filtering estimates a hidden state while learning changes the model that interprets it . . . . . . . . . . . . . . .
18
1.7.2
Mechanisms with different timescales can be separated by time-resolved inputs . . . . . . . . . . . . . . . . . . .
18
1.7.3
What separates current-state filtering, observation precision, and contact changes? . . . . . . . . . . . . . . . . .
18
1.8
Moran dynamics, renormalization, and the limits of coarse prediction
. . . . . . . . . . . . .
18
1.8.1
Renormalization removes degrees of freedom, and the Moran example assumes no scaling flow . . . . . . . . .
18
1.8.2
A coarse description must declare the retained states, the lift, and the clock . . . . . . . . . . . . . . . . . . . . .
18
1.8.3
Which tests of predictive closure can a coarser census pass? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
1.9
Ecological inheritance and population change through shared resources . . . . . . . . . . . .
19
1.9.1
Resource dynamics belong in the transition between censuses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
1.9.2
Retained states, observation schedules, and detection models must be specified . . . . . . . . . . . . . . . . . . .
19
1.9.3
How does a persistent resource change the joint law of resource and type counts? . . . . . . . . . . . . . . . . . .
19
1.10
Classical stochastic channels, operator embeddings, and measurement order . . . . . . . . .
20
1.10.1
Diagonal operators represent classical laws, and incompatible measurements depend on order . . . . . . . . . .
20
1.10.2
A physical interpretation needs evidence about the substrate and its measurements
. . . . . . . . . . . . . . . .
20
1.10.3
Which changes of observation or intervention distinguish a prediction from its rival? . . . . . . . . . . . . . . . .
20
2
Methods for linking classical laws to generative dynamics . . . . . . . . . . . . . . . . . . . . . . . . .
21
2.1
Study design from biological units to testable predictions . . . . . . . . . . . . . . . . . . . . . .
21
2.1.1
Biological units, time scale, and observable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
2.1.2
Physical world, controller, and descendant production as composed kernels . . . . . . . . . . . . . . . . . . . . . .
22
2.1.3
Census process, selection step, and coarse readout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
2.1.4
Evidence standard for each analytical claim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
2.1.5
Sampling units and uncertainty in population-frequency comparisons . . . . . . . . . . . . . . . . . . . . . . . . . .
23
2.2
Bayesian conditioning, reproductive selection, and variational free energy . . . . . . . . . . .
23
2.2.1
Physical cues and agent predictions on a shared state carrier . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
2.2.2
Reproductive weights as likelihoods in the selection–posterior identity . . . . . . . . . . . . . . . . . . . . . . . . .
24
5

## Page 7

2.2.3
From policy scores to observable actions and reproductive output . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
2.2.4
Selection information retained by an output readout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
2.2.5
Controls that separate cue accuracy from reproduction and inheritance . . . . . . . . . . . . . . . . . . . . . . . .
25
2.3
Price accounting for reproductive selection and trait transmission . . . . . . . . . . . . . . . .
25
2.3.1
Selection and transmission terms of the Price partition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
2.3.2
Composition of sequential updates and changed fitness evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
2.3.3
Reproductive value in an age-structured census . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
2.3.4
Environmental histories and pooled descendant censuses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
2.3.5
Lineage-path sampling from the founder or descendant census . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
2.3.6
Linkage of 2 loci as a test of allele-level selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
2.3.7
Haploid allele transmission as a classical control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
2.3.8
Inherited policy precision mapped to reproduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
2.3.9
Cue availability and fixed-behavior reproductive perturbations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
2.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations . . . . . . . . . . . .
30
2.4.1
Declared count process and independent finite-state law . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
2.4.2
Count trajectories conditioned on a fixation deadline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
2.4.3
Parentage assignment and pair coalescence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
2.4.4
Replicate censuses and uncertainty in endpoint absence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
2.5
Lande–Arnold selection gradients and the inherited response . . . . . . . . . . . . . . . . . . . .
33
2.5.1
Price covariance and the inherited quantitative-trait response . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
2.5.2
A reaction norm as a joint inherited trait . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
34
2.5.3
Gaussian stabilizing selection on flowering time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
2.5.4
Correlated foraging and reproductive allocation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
2.5.5
Finite cohorts, paired covariance interventions, weight diagnostics, and display rule
. . . . . . . . . . . . . . . .
35
2.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments . . . . . . . . . .
36
2.6.1
Offspring distributions, reproductive costs and expected log growth . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
2.6.2
Fixed-behavior payoff interventions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
2.6.3
Cue-driven switching and abundance transitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
2.6.4
Exact environmental histories and paired synthetic sampling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
2.6.5
Cue-blind and preference-only controls for switching strategies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
2.6.6
A behavioral comparison of leaving rules on public patch-foraging records . . . . . . . . . . . . . . . . . . . . . . .
39
2.7
Generative filtering, precision learning, and synaptic adaptation . . . . . . . . . . . . . . . . .
41
2.7.1
Inference and action scores with independent finite checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
2.7.2
Finite hidden-phase filter with precision adaptation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
2.7.3
Paired adaptive and fixed-contact design with a conditional held-out score . . . . . . . . . . . . . . . . . . . . . .
42
2.7.4
Crossed design for contact relocation and precision learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
2.7.5
Observation-contingent planning and labeled-state learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43
2.8
Moran dynamics, renormalization, and the limits of coarse prediction
. . . . . . . . . . . . .
43
2.8.1
Partitions, information aggregation and the generator closure condition . . . . . . . . . . . . . . . . . . . . . . . .
43
2.8.2
Nested state reductions on a common physical clock . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
44
2.8.3
Moran birth–death count process and prediction protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
2.8.4
Composed-lag defects across nested scales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
2.8.5
Memory kernel, initial forcing and resolvent transfer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
2.8.6
Closure classes and initial-state dependence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
2.8.7
Relative entropy and free-energy concordance on a stationary conditional lift . . . . . . . . . . . . . . . . . . . . .
47
2.8.8
Coarse filtering with a forecast and an observation law . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
48
2.8.9
Survival evidence and composition among survivors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
2.8.10
Fixed-lag readouts and repeated reduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
2.8.11
Scheduled encounter histories and coarse records . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
51
2.8.12
A finite ascertainment benchmark across reproductive censuses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
2.8.13
Paired reads and exit-mass bounds on cause prevalence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
2.9
Ecological inheritance and population change through shared resources . . . . . . . . . . . .
53
2.9.1
A finite ecosystem with an explicit reproductive bridge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
2.9.2
Augmented state carrier for a general ecological construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
2.9.3
Model/world separation and causal contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
55
2.9.4
Exact census state space and kernels for the finite study . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
55
2.9.5
Matched action control for cue use . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56
2.9.6
Physical cue strength and alignment sweeps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56
2.9.7
First type loss or fixation, with resource inference among survivors . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
2.9.8
Observation windows and cause-specific event records . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
6

## Page 8

2.10
Classical stochastic channels, operator embeddings, and measurement order . . . . . . . . .
58
2.10.1
Diagonal operator embedding of the authored state channel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
58
2.10.2
Sequential-measurement control for order effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
59
3
Results on classical recovery and multiscale prediction . . . . . . . . . . . . . . . . . . . . . . . . . . .
59
3.1
Analytical recoveries and the status of their evidence . . . . . . . . . . . . . . . . . . . . . . . . .
59
3.1.1
Constructions recover or are checked against classical relations under stated conditions . . . . . . . . . . . . . .
59
3.1.2
Synthetic checks establish execution and recovery, not empirical validity . . . . . . . . . . . . . . . . . . . . . . . .
60
3.1.3
Machine-checked identities and manuscript derivations have separate proof status . . . . . . . . . . . . . . . . . .
60
3.2
Bayesian conditioning, reproductive selection, and variational free energy . . . . . . . . . . .
61
3.2.1
Likelihood-proportional reproductive weights recover the Bayesian posterior . . . . . . . . . . . . . . . . . . . . .
61
3.2.2
A common channel contracts selection information unless the conditional laws agree . . . . . . . . . . . . . . . .
62
3.2.3
Inherited sensory models recover posterior and policy laws but have no universal advantage . . . . . . . . . . .
62
3.3
Price accounting for reproductive selection and trait transmission . . . . . . . . . . . . . . . .
62
3.3.1
Selection weights and transmission kernels compose algebraically . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
64
3.3.2
The Price identity holds across different ancestor and descendant states . . . . . . . . . . . . . . . . . . . . . . . .
64
3.3.3
Age structure can reverse a ranking based on immediate census . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
65
3.3.4
Stage composition and pooled histories change distinct estimands . . . . . . . . . . . . . . . . . . . . . . . . . . . .
65
3.3.5
Descendant sampling reweights lineage paths and shared histories . . . . . . . . . . . . . . . . . . . . . . . . . . . .
65
3.3.6
Linked backgrounds reverse focal-allele selection at matched marginals . . . . . . . . . . . . . . . . . . . . . . . . .
66
3.3.7
Allele transmission and inherited precision keep selection and transmission separate . . . . . . . . . . . . . . . .
66
3.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations . . . . . . . . . . . .
66
3.4.1
A conditional mean does not retain the Wright–Fisher count law . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
66
3.4.2
Fixation ascertainment shifts neutral paths and exposes what aggregation loses . . . . . . . . . . . . . . . . . . .
67
3.4.3
The same expected family size can imply different genealogies
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
68
3.4.4
Replicate censuses recover the enumerated count law . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
3.5
Lande–Arnold selection gradients and the inherited response . . . . . . . . . . . . . . . . . . . .
69
3.5.1
A selection association does not identify the inherited response . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
3.5.2
A genetic rank constraint limits the cross-environment response . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
71
3.5.3
Scalar and correlated responses are evaluated from their classical formulas . . . . . . . . . . . . . . . . . . . . . .
71
3.5.4
Finite-cohort simulations connect the analytic responses to sampling and inheritance . . . . . . . . . . . . . . .
71
3.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments . . . . . . . . . .
75
3.6.1
Census and environmental history set the growth target . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
75
3.6.2
The cue-conditioned contrast with blind diversification varies across regimes . . . . . . . . . . . . . . . . . . . . .
75
3.6.3
Posterior, free-energy, and policy identities hold in the switching model . . . . . . . . . . . . . . . . . . . . . . . .
76
3.6.4
Held-out scores rank leaving rules on measured foraging records . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76
3.7
Generative filtering, precision learning, and synaptic adaptation . . . . . . . . . . . . . . . . .
81
3.7.1
Filtering, parameter adaptation, and structural intervention remain distinct . . . . . . . . . . . . . . . . . . . . .
81
3.7.2
Adapting contacts and precision changes the conditional held-out score
. . . . . . . . . . . . . . . . . . . . . . . .
81
3.7.3
The crossed design separates relocation from precision adaptation . . . . . . . . . . . . . . . . . . . . . . . . . . . .
81
3.7.4
Trajectories and sequence diagnostics relate structural change to predictive score . . . . . . . . . . . . . . . . . .
82
3.7.5
Planning protocols agree at the first step and are compared at longer horizons . . . . . . . . . . . . . . . . . . . .
82
3.8
Moran dynamics, renormalization, and the limits of coarse prediction
. . . . . . . . . . . . .
82
3.8.1
A preserved information contrast does not establish predictive closure . . . . . . . . . . . . . . . . . . . . . . . . .
82
3.8.2
Nested generators compose and recover the retained relaxation scales . . . . . . . . . . . . . . . . . . . . . . . . . .
86
3.8.3
The Moran threshold reduction loses predictive information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
86
3.8.4
Intermediate failure can coexist with exact final prediction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
89
3.8.5
Initial forcing survives without memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
90
3.8.6
Hidden relative entropy can supply a visible departure from stationarity . . . . . . . . . . . . . . . . . . . . . . . .
90
3.8.7
Time-domain and resolvent reconstructions agree . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
90
3.8.8
Accurate evidence can conceal a wrong retained-state inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
93
3.8.9
Hidden survival rates break a closed movement reduction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
3.8.10
A closed 2-census readout can fail under repeated reduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
3.8.11
Equal survey evidence can conceal different competing-fate forecasts . . . . . . . . . . . . . . . . . . . . . . . . . .
97
3.8.12
The full paired-record law can agree while cause forecasts diverge . . . . . . . . . . . . . . . . . . . . . . . . . . . .
99
3.8.13
The counterexamples locate where extra state or memory is required . . . . . . . . . . . . . . . . . . . . . . . . . .
101
3.9
Ecological inheritance and population change through shared resources . . . . . . . . . . . .
102
3.9.1
An augmented carrier makes environmental persistence explicit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
102
3.9.2
Paired feedback contrasts are compared with the exact census law . . . . . . . . . . . . . . . . . . . . . . . . . . . .
102
7

## Page 9

3.9.3
Resource cues change the exact joint law under matched reference action rates
. . . . . . . . . . . . . . . . . . .
103
3.9.4
Cue information and policy alignment affect the joint census in different ways . . . . . . . . . . . . . . . . . . . .
104
3.9.5
First-passage outcomes and the resource law depend on the survival observation . . . . . . . . . . . . . . . . . .
106
3.9.6
The composed process separates resource effects from inherited-type effects . . . . . . . . . . . . . . . . . . . . . .
107
3.10
Classical stochastic channels, operator embeddings, and measurement order . . . . . . . . .
108
3.10.1
The diagonal embedding recovers the classical channel on its restriction . . . . . . . . . . . . . . . . . . . . . . . .
108
3.10.2
Numerical checks confirm the embedding and expose order dependence in a separate probe . . . . . . . . . . .
108
4
Discussion of biological scope and empirical tests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
110
4.1
Scope, evidence, and tests across biological settings . . . . . . . . . . . . . . . . . . . . . . . . . .
110
4.1.1
Analytical and synthetic evidence establish recoveries, not natural-population results . . . . . . . . . . . . . . .
110
4.1.2
Competing mechanisms must share observations, scoring rules, and held-out units . . . . . . . . . . . . . . . . .
110
4.1.3
Simulation uncertainty answers a narrower question than uncertainty about the biological system . . . . . . .
110
4.2
Bayesian conditioning, reproductive selection, and variational free energy . . . . . . . . . . .
111
4.2.1
Reproductive weights act as likelihoods only under a measured observation design . . . . . . . . . . . . . . . . .
111
4.2.2
Interventions on cue reliability and offspring consequences distinguish policies . . . . . . . . . . . . . . . . . . . .
111
4.3
Price accounting for reproductive selection and trait transmission . . . . . . . . . . . . . . . .
112
4.3.1
The Price interface separates reproductive selection from transmission . . . . . . . . . . . . . . . . . . . . . . . . .
112
4.3.2
Tests need linked reproductive records and censuses that respect reproductive value . . . . . . . . . . . . . . . .
113
4.3.3
Lineage dynamics and descendant ascertainment need separate records . . . . . . . . . . . . . . . . . . . . . . . . .
114
4.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations . . . . . . . . . . . .
114
4.4.1
Offspring means and census laws are different predictive objects . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
114
4.4.2
Tests of drift use parentage records and temporal samples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
114
4.4.3
Outcome-ascertained data require a corresponding likelihood . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
115
4.5
Lande–Arnold selection gradients and the inherited response . . . . . . . . . . . . . . . . . . . .
115
4.5.1
Inherited response follows from selection only through a stated transmission model . . . . . . . . . . . . . . . . .
115
4.5.2
Field tests of genetic change and reaction norms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
116
4.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments . . . . . . . . . .
117
4.6.1
Growth depends on how reproduction is aggregated across individuals and histories . . . . . . . . . . . . . . . .
117
4.6.2
A test of cue use against blind diversification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
117
4.7
Generative filtering, precision learning, and synaptic adaptation . . . . . . . . . . . . . . . . .
118
4.7.1
State inference differs from parameter learning and contact change . . . . . . . . . . . . . . . . . . . . . . . . . . .
118
4.7.2
Tests of adaptation use interventions and held-out sequences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
118
4.8
Moran dynamics, renormalization, and the limits of coarse prediction
. . . . . . . . . . . . .
120
4.8.1
A variational partition becomes testable through a declared Moran census process . . . . . . . . . . . . . . . . .
120
4.8.2
Empirical comparators show how closure could be tested across census resolutions . . . . . . . . . . . . . . . . .
120
4.8.3
Memory and unresolved initial conditions can limit trajectory prediction . . . . . . . . . . . . . . . . . . . . . . .
121
4.8.4
Thermodynamic and relative-entropy readings need more than a coarse census record . . . . . . . . . . . . . . .
121
4.8.5
Event evidence and survival conditioning bound what a coarse record supports . . . . . . . . . . . . . . . . . . .
122
4.8.6
Prospective tests of predictive closure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
122
4.8.7
Observer calibration constrains the forecasts a reduction can support . . . . . . . . . . . . . . . . . . . . . . . . . .
123
4.9
Ecological inheritance and population change through shared resources . . . . . . . . . . . .
123
4.9.1
Resource feedback limits closure on the census alone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
123
4.9.2
Tests that separate ecological and inherited effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
124
4.9.3
Tests of competing exits and rare-type invasion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
124
4.10
Classical stochastic channels, operator embeddings, and measurement order . . . . . . . . .
125
4.10.1
Classical recovery on the diagonal coexists with order dependence under measurement
. . . . . . . . . . . . . .
125
4.10.2
Physical substrate claims and computational claims need separate evidence . . . . . . . . . . . . . . . . . . . . . .
125
5
Conclusions and priorities for testing biological mechanisms . . . . . . . . . . . . . . . . . . . . . . .
126
Author contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
126
Funding
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
126
Competing interests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
126
Code and data availability
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
126
Acknowledgments
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
127
References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
127
8

## Page 10

A
Notation and mathematical carriers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
141
B
Reproduction and literature provenance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
162
B.1
Reproducing the numerical, formal, and manuscript results . . . . . . . . . . . . . . . . . . . . .
162
B.2
Measured foraging records . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
163
B.3
Model inputs, policies, and random streams . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
163
B.4
Controls and reproducibility limits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
164
B.5
Literature access and version boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
164
C
Lean sources, theorems and assumptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
191
C.1
Formal source ownership . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
191
C.2
Qualified foundations and downstream results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
193
C.3
Support and semantics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
198
C.4
Actual model-source integration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
198
C.5
Distinct evidence layers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
199
D
Inference, planning and learning models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
199
D.1
Imported inference foundations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
199
D.2
Observation and action
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
199
D.3
Planning and learning definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
200
E
Model and study configuration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
201
E.1
Model specification and complete configuration . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
201
E.2
Biological settings and inheritance assumptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
202
F
Numerical results and validation designs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
204
F.1
Numerical outcomes and uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
204
F.2
Detailed computational proofs of concept . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
207
F.3
Prospective biological validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
209
G
GNN sequences and generator reduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
213
G.1
Complete synaptic simulation configuration and conditional estimands . . . . . . . . . . . . .
213
G.2
Complete generator reduction configuration and predictive diagnostics . . . . . . . . . . . . .
214
G.3
GNN source provenance, native execution, and parameter-learning boundaries . . . . . . .
216
G.4
Paper-grounded renormalization and complete finite projection . . . . . . . . . . . . . . . . . .
216
H
Evolutionary frameworks and discriminating evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . .
217
H.1
What each theoretical connection contributes to the executable model . . . . . . . . . . . . .
217
H.2
Which observations distinguish competing classical explanations . . . . . . . . . . . . . . . . .
219
H.3
Distinguishing implemented mechanisms from research extensions . . . . . . . . . . . . . . . .
220
I
Replicated populations and ecological contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
220
I.1
Complete sampling configuration and population-level response summaries . . . . . . . . . .
220
J
Supplemental evolutionary information, population histories, and ontology concordance
. . .
222
J.1
Finite selection information and variational reweighting . . . . . . . . . . . . . . . . . . . . . . .
222
J.2
Transmission, information loss, and descendant trait accounting
. . . . . . . . . . . . . . . . .
222
J.3
Population histories, inference, and conditional variational descriptions . . . . . . . . . . . .
222
J.4
Shared histories and the limits of a mean-matched Wright–Fisher census . . . . . . . . . . .
223
J.5
Renormalization, path descriptions and the boundary of a finite analogue . . . . . . . . . . .
224
J.6
Curated ontology and knowledge concordances . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
224
K
Curated concept concordance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
224
K.1
Recent mechanisms, structured model uncertainty, and empirical comparators . . . . . . .
228
9

## Page 11

K.2
Generalized probabilistic theories, quantum computing, and cryptography . . . . . . . . . .
229
L
Visual atlas and software provenance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
229
L.1
Finite information identities and their transmission boundary . . . . . . . . . . . . . . . . . . .
229
L.2
A population-flow counterexample and a native generative controller . . . . . . . . . . . . . .
231
L.3
Software selection, execution evidence, and retained artifacts
. . . . . . . . . . . . . . . . . . .
231
L.4
Native template publication contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
234
M
Objective alignment, support and proof conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
235
M.1
Recognition, policy, and reproductive updates have different domains
. . . . . . . . . . . . .
235
M.2
Equality of action policies requires equality of action odds . . . . . . . . . . . . . . . . . . . . . .
235
M.3
A channel preserves selection information only under a suﬀiciency condition . . . . . . . . .
236
M.4
Each displayed equation has a stated proof status . . . . . . . . . . . . . . . . . . . . . . . . . . . .
236
M.5
Changed fitness evaluation contributes another term
. . . . . . . . . . . . . . . . . . . . . . . . .
238
M.6
A proof program that reuses the existing foundations . . . . . . . . . . . . . . . . . . . . . . . . .
239
N
Native switching and growth controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
240
N.1
Complete source-owned design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
240
N.2
Regime-specific finite-horizon contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
240
N.3
Interpretation and further applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
241
10

## Page 12

Reading guide to notation and ontology
𝑝is a population or fine-scale law and 𝑞is an agent recognition law or a comparison law. The star on 𝐴∗and 𝐵∗marks
the physical world. The subscript on 𝐴𝑔specifies inherited agent type.
Table 1 lists index convention, orientation, and units for the most used symbols.
A column-stochastic matrix has
columns that sum to one and maps a source index to a destination index. A row-stochastic matrix has rows that sum
to one. The count-chain kernels use blackboard bold, the ecological kernels use sans-serif, and the transmission and
coarse-time kernels use plain capitals with a distinguishing subscript, so the 3 processes do not share a glyph.
Table 1: Index convention, orientation, and units for the most used symbols.
Probabilities are dimensionless and
information quantities are in nats.
Quantity
Indices
Orientation
Units
𝐴𝑔Agent likelihood
outcome o, state s
Column-stochastic; each column is the
outcome law given a single state
Probability
𝐵𝑔Agent transition kernel
next state s’, state s,
action a
Column-stochastic; each column is the
next-state law given state and action
Probability
𝑀ℎ𝑔Transmission probability
from ancestor to descendant
descendant h,
ancestor g
Column-stochastic; each column is the
descendant-type law of an ancestor type
Probability
𝐾General stochastic
transmission matrix for
inherited types
destination, source
Column-stochastic, source to destination;
may be rectangular
Probability
𝕂𝑁Exact finite-population
count-chain transition law
ancestral count,
descendant count
Row-stochastic; each row is the next-census
count law
Probability
𝐾mem Exact
eliminated-memory kernel
coarse destination,
coarse source
Matrix function of coarse time
Inverse
coarse-time
units squared
𝐾lag(𝑡) Reduced kernel
formed after a fine lag
coarse destination,
coarse source
Column-stochastic, source to destination,
after t fine census lags
Probability
𝐹𝑔Variational free energy
type g, fixed
observation
Scalar per ancestor type
Nats
𝒢𝑔Single-step expected free
energy
type g, action a
Scalar per action
Nats
𝐷KL Kullback-Leibler
divergence
law, reference law
Scalar; infinite on support violations
Nats
𝛾Action precision
action
Scalar scaling expected free energy inside
the softmax
Inverse nats
ℓ𝑔Expected episode log
growth
type g
Scalar per ancestor type
Log offspring
factor per
episode
Pinned ontology IDs carry a curated relation and record whether a primary definition is present (Active Inference
Institute, 2023). Linked cognitive headings give context. A dash indicates a local construction. Table 2 maps the
symbols used within a lifetime and Table 3 maps those used across generations and scales.
Table 2: Symbols used within a lifetime, with the curated relation to a pinned ontology term and the linked cognitive
heading.
Symbols
Meaning in this study
Ontology ID and status
Cognitive heading
𝐴∗, 𝐵∗
Physical cue and state-transition kernels.
term-generative-process (close,
defined)
Generative Process
𝐴𝑔
Agent likelihood. Columns index hidden
states, rows outcomes.
term-likelihood (related,
defined)
Joint Distribution
𝐵𝑔
Agent predictive transition. Indices are next
state, current state, action.
term-transition (related,
defined)
1. State Space Model
11

## Page 13

Symbols
Meaning in this study
Ontology ID and status
Cognitive heading
𝐶𝑔
Preferred outcome law, normalized from the
authored utility vector.
term-preference (close,
defined)
Decomposition 1:
Epistemic and Pragmatic
Value
𝐷𝑔, 𝑑
Initial agent state prior and prior at the
current update.
term-prior (close, defined)
2. Prior Beliefs
𝑜, 𝑞𝑔, 𝑍𝑔
Observed cue, conditional state posterior, and
its positive evidence.
term-posterior (close, defined)
Inference Methods
𝐹𝑔
Variational free energy for a given observation,
in nats.
term-variational-free-energy
(close, defined)
Formal Definition
𝒢𝑔, 𝜋𝑔, 𝛾
Prospective action score and action law.
Policy precision scales scores in inverse nats.
term-expected-free-energy
(close, defined)
Decomposition 2: Risk
and Ambiguity
𝑞𝑡, 𝜆𝑗
Filtered phase belief and sensor-specific
Gaussian inverse variance.
term-precision (related,
defined)
Policy vs sensory/state
precisions
Table 3: Symbols used across generations and scales, with the curated relation to a pinned ontology term and the linked
cognitive heading.
Symbols
Meaning in this study
Ontology ID and status
Cognitive heading
𝑝, 𝑝sel, 𝑤
Ancestral law, law after selection, and weights
from the separate reproductive map.
term-selection (related,
defined)
Interpretations
𝐾, 𝑧, 𝑧′
Column-stochastic transmission, parental trait,
and mean assigned descendant trait.
term-conditional-probability
(related, defined)
Joint Distribution
𝑁, 𝕂𝑁, 𝜅pair
Haploid census size, row-stochastic count
transition, and immediate pair coalescence
probability.
term-population (related,
defined)
3. Genetic Drift
P, G, 𝜷
Phenotypic covariance fits selection gradients.
Additive genetic covariance maps gradients to
inherited response.
term-genetic (related, defined)
Variance components and
heritability
M, 𝑔𝑇
Environment-specific offspring matrix with
cue-driven switching; log growth per
generation along a history.
term-phenotype (related,
defined)
Prediction of response to
selection
𝑄, 𝐶RG, 𝐿RG
Fine generator, partition, and stationary
conditional lift in the Moran reduction.
term-coarse-graining (related,
defined)
Renormalization Groups:
Overview and Principles
𝐷f, 𝐷vis, 𝐷h
Fine, retained, and within-block relative
entropy, all in nats.
term-relative-entropy (close,
defined)
KL Divergence as
Divergence Function
𝑃𝑜
𝑡, 𝑍rec, 𝑅c
Record-weighted transition, evidence and
pooled report.
—
—
𝑟𝑡, 𝑥eco, Kres
Shared resource, ecological state, and physical
resource update conditional on joint action.
term-niche-construction
(related, defined)
The Niche Construction
Perspective
Kstate, 𝜚, Φ
Classical state channel, finite density operator,
and the explicit lift of the channel to density
operators.
—
—
In figures, C and L denote 𝐶RG and 𝐿RG. Fine, coarse, and hidden KL correspond to 𝐷f, 𝐷vis, and 𝐷h. The ecology
panel denotes the resource by 𝑟𝑡. In variational selection 𝑟is a candidate law on ancestral types. The supplement gives
the full catalog and mapping scope.
1
Introduction to inference and evolution across biological scales
Behavior and inference operate within a lifetime. Evolutionary change accumulates across generations through which
individuals contribute descendants, what they transmit, and the environments their descendants encounter.
A full
account of adaptation has to connect these timescales. Active inference describes how an agent estimates hidden states
and selects actions under a generative model, and the free energy principle extends the same variational description to
self-organizing systems (Friston, 2010) (Friston, 2013). Several lines of work apply these ideas to evolution. Normalized
selection and Bayesian conditioning share an operator, which supports a reading of natural selection as Bayesian inference
(Harper, 2010) (Campbell, 2016), and the reading has been extended to particle filters, hierarchical populations and
learning-theoretic accounts of evolvability (Czégel et al., 2022) (Czégel et al., 2019) (Watson and Szathmáry, 2016). A
12

## Page 14

variational synthesis formulates adaptive fitness as a path integral of phenotypic fitness, so that phenotypic dynamics
are read as inference and slower phylogenetic dynamics as learning (Friston et al., 2023). Variational treatments of
niche construction and of organism–niche dynamics address ecological inheritance (Constant et al., 2018) (Bruineberg
et al., 2018) (Ramstead et al., 2019), and variational neuroethology combines the free energy principle with Tinbergen’s
research questions (Ramstead et al., 2018).
Existing proposals mostly argue by analogy, derive a result at a single scale, or simulate an agent in a supplied world,
and the links among inference within a lifetime, reproduction, transmission and the environment of descendants are
seldom checked against the classical laws that already govern each step. The analogies have stated limits. The Bayesian
reading needs an explicit likelihood interpretation of the reproductive weights (Harper, 2010). A technical critique
reports counterexamples to an original free energy lemma and concludes that its interpretation as Bayesian inference
is not suﬀiciently justified (Biehl et al., 2021). An analysis of weakly coupled linear stochastic systems found that the
Markov blanket condition and the restrictions on solenoidal flow hold only for a narrow range of parameters (Aguilera
et al., 2022). A Markov blanket can serve as a device within a model or as a claim about the boundaries of real systems
(Bruineberg et al., 2022), and the epistemic status of the principle as a first principle in the life sciences has been
examined (Colombo and Wright, 2021). A published comment argues that the linear-system results are accurate but do
not undermine the principle (Ramstead and Sakthivadivel, 2022). Statistical-physics readings of evolution define a free
fitness that increases toward a stationary distribution (Sella and Hirsh, 2005) (Barton and Coe, 2009), and a proposed
thermodynamic bound on self-replication (England, 2013) has been challenged (Kolchinsky, 2024).
This monograph checks the links in finite, fully specified models.
A generative controller infers hidden states and
chooses actions in a stochastic environment, a separate reproduction law maps realized actions and environmental
states to descendant contributions, and a transmission law determines what descendants inherit. For each classical law
that governs a step, the monograph states what the law asserts, what must be specified before an inference model can
be compared with it, and whether the classical result is recovered. The contribution is a set of conditions under which
each link holds, counterexamples where it fails, and the observations and interventions that would distinguish competing
explanations. Selected identities are machine-checked (Friedman, 2026b).
The monograph does not claim that populations or lineages infer, that fitness equals free energy, that the finite kernels
describe a physical Markov blanket or a renormalization group flow, or that any result predicts a natural population.
The evidence is analytical and synthetic, with a single exception: a held-out comparison of descriptive leaving rules on
public mouse patch-foraging records (Webb et al., 2025a), which does not test inheritance, reproduction or fitness. Each
recovery and each counterexample concerns the declared finite model.
What a test measures depends on what is counted. A harvested population can appear to mature earlier because older
individuals were removed, because those remaining developed differently, or because descendants inherited a tendency
to mature earlier. These explanations can fit the same population snapshot and make different predictions for the next
generation. A decade-long guppy harvest experiment addressed this ambiguity by following mixed-age populations and
rearing descendants in common conditions for 2 generations. During the first harvest phase, second-generation common-
garden fish from populations harvested for large individuals had a higher probability of maturing at a given size than fish
from populations harvested for small individuals. That contrast disappeared in the second harvest phase. First-brood
fecundity showed no difference among harvest regimes in common conditions, while lifetime fecundity declined between
the first and second harvest phases, most strongly under harvest of small individuals (Diaz Pauli et al., 2026). A census
of mature fish, a first-brood count, and a lifetime reproductive record therefore test different explanations of change,
and second-generation rearing alone does not exclude plasticity transmitted across generations. The design shows why
a census must specify which individuals or lineages are counted, when they are counted, and how later observations are
linked to earlier ones. Tinbergen’s distinction among mechanism, development, survival value, and evolutionary history
makes the same point for explanations of behavior (Tinbergen, 1963).
1.1
From classical biological laws to multiscale generative models
1.1.1
Classical models make biological assumptions testable
Systems biology relates interactions among components to measurements at the level of the whole system (von Berta-
lanffy, 1950) (Kitano, 2002). Waddington linked development and evolution, and Kauffman studied how local regulatory
rules can generate collective organization (Waddington, 1942) (Kauffman, 1969). Classical models already describe bi-
ological change in several forms. Fixed survival and fertility rates give a linear projection of expected age-class counts
13

## Page 15

(Leslie, 1945). Predator–prey interactions and mass-action kinetics can yield nonlinear dynamics (Volterra, 1926) (Horn
and Jackson, 1972). Stochastic reaction models describe fluctuations in individual events, while experiments on gene ex-
pression and cell fate give observations against which such accounts can be tested (Gillespie, 1977) (Elowitz et al., 2002)
(Maamar et al., 2007). The appropriate level of detail depends on the prediction (Levins, 1966). A tractable classical
result gives a baseline whose conditions can be rechecked after adding a mechanism or changing the measurement scale.
1.1.2
How well learned predictors transfer depends on what is held out
Deep learning can use measurements of many features to predict the response to a held-out treatment. A compositional
perturbation autoencoder, for example, combines representations of cellular context and treatment to predict expression
under selected unseen combinations (Lotfollahi et al., 2023).
In single-cell benchmarks, model ranking depends on
whether the study holds out a treatment, a treatment combination, or a cell type, and whether the score targets
baseline expression, the response, or its distribution (Li et al., 2026). Simple linear baselines performed as well as or
better than the neural models evaluated in other benchmarks (Ahlmann-Eltze et al., 2025). The design should hold
out observations at the level at which the model is intended to generalize and score the response the biological claim
concerns.
A snapshot of cell states can arise from several combinations of state change, proliferation, and loss (Weinreb et al.,
2018). Recording which cells share an ancestor supplies another constraint. In mouse hematopoiesis, measurements
that combined lineage and transcriptional state revealed biases in later cell fates that expression snapshots alone missed
(Weinreb et al., 2020). Naturally occurring somatic epimutations have also been used to distinguish clonal identity
from differentiation state in mouse and human blood (Scherer et al., 2025).
These studies show how independent
measurements of cell descent can test an interpretation of a learned state.
1.1.3
Generative models connect those predictions to mechanism and scale
A generative process specifies how a biological state changes and how its changes produce measurements.
Here, it
also specifies how actions affect survival, reproduction, and the states encountered by descendants.
Classical laws
govern particular transitions or emerge under stated restrictions on the extended process. Learned models can supply a
component where their prediction has been tested against the intended observations or interventions. Active inference
describes how a controller estimates hidden states and selects actions. Renormalization then asks whether a simpler
description preserves a specified prediction at a chosen resolution and clock. Fields argues that the free energy principle
joins the languages of physics and psychology, because the connection between those languages “does not rely on a
bridge law, but rather on the common use of the formalism of standard, Kolmogorov probability theory” (Fields, 2026).
This monograph likewise states its links in a single probability formalism. Finite probability kernels carry selection,
inference and control, so each link is an identity, a recovery or a counterexample that can be checked, with selected
identities machine-checked. Where levels differ, the aggregation, lift and readout between them are declared maps and
not assumed equivalences. It does not adopt Fields’s quantum-information starting point, and its claims are classical
and finite. Figure 1 traces 3 uses of the same measurements.
1.1.4
Each setting keeps its title and order through every part of the monograph
The Introduction, Methods, Results, and Discussion give each of the 9 settings the same second-level position, so
that a reader can follow a classical law through every part under a shared title. The graphical concordances group
the settings into Population composition for Price accounting, Wright–Fisher sampling, and the Lande–Arnold
response, Behavior and adaptation for Bayesian conditioning, Kelly–Cohen growth, and filtering with learning, and
Scale and representation for Moran coarse-graining, ecological inheritance, and operator models. In each part the
setting is treated in the same order. Methods specify the biological, behavioral, and observation processes, Results
derive recovery conditions, give counterexamples, and test selected constructions in synthetic settings, and Discussion
identifies measurements and interventions that could distinguish competing explanations. Each subsection states what
its setting shows and what it leaves untested.
14

## Page 16

3 ways to explain a biological transition
How might a resource perturbation change the next census?
Classical quantitative
laws
Specify measured states and
transition or offspring laws
under biological assumptions.
DISCRIMINATING TEST
Recover count laws, moments
and response to perturbation.
Learned systems
representations
Learn nonlinear responses
and latent states from
biological measurements.
DISCRIMINATING TEST
Predict held-out histories
or perturbations.
Generative processes
and scale
Model cues, actions, and
reproduction. Specify what
the coarse state retains.
DISCRIMINATING TEST
Test the mechanisms and which
predictions survive reduction.
Compare all 3 at the same observable, intervention and prediction horizon.
RED  Physical pathway
GREEN  Reference projection
BLUE  Learned prediction
Figure 1: A comparison of 3 ways to connect biological measurements to a forecast. Green marks the classical reference
projection, blue marks learned prediction from measurements, and red marks the physical pathway from states and
actions to census outcomes. Each panel identifies a check appropriate to its prediction.
1.2
Bayesian conditioning, reproductive selection, and variational free energy
1.2.1
Selection and conditioning share an operator, and free energy bounds evidence
Bayes’ rule renormalizes prior weights by the likelihood of an observation. Replicator selection renormalizes type frequen-
cies by reproductive weights, and the operations coincide when the expected weights on occupied types are proportional
to the likelihood of a common observation with positive evidence (Harper, 2010) (Frank, 2012). The correspondence
has close predecessors. Replicator populations and particle filters share computational structure, and Bayesian update
has been mapped to replicator dynamics at several levels of description, including hierarchical populations under mul-
tilevel selection (Czégel et al., 2022) (Czégel et al., 2019). With likelihood-proportional fitness, selection followed by
mutation matches the prediction recursion of a hidden Markov model (Ömer Deniz Akyıldız, 2017), and a continuous-
time correspondence links replicator–mutator dynamics to nonlinear filtering (Pathiraja and Wacker, 2025).
Other
information-theoretic readings treat Fisher information as the intrinsic metric of selection (Frank, 2009) and track rel-
ative entropy under replicator dynamics (Baez and Pollard, 2016). How a prior could be shaped by selection has been
examined in an evolutionary simulation of inherited priors (Ramírez and Marshall, 2017).
On the controller side, variational free energy bounds negative log evidence for a fixed observation with positive evidence
and reaches the bound when the recognition law equals the posterior (Friston, 2010). Early formulations treated action
as inference under a generative model (Friston et al., 2009). Expected free energy later scored prospective policies using
predictions, preferences, and an epistemic information term (Friston et al., 2015) (Friston et al., 2017) (Da Costa et al.,
2020) (Millidge et al., 2021), and a recent derivation locates the entropy terms that distinguish this objective from
related forms of planning-as-inference (Nuijten et al., 2026). Extending the principle to physical and biological claims
requires its own assumptions. Here a particular discrete controller is paired with an externally specified reproductive
law that carries the consequences of action to descendants.
15

## Page 17

1.2.2
A Bayesian reading must name the event and estimate its likelihood independently
The proportionality between reproductive weights and likelihoods has limited empirical content on its own. Any bounded
nonnegative weight vector with positive prior mean can be rescaled into the likelihood of an invented binary observa-
tion that reproduces the selection update.
A testable version names the event in advance, estimates its likelihood
independently, and checks the update on a different cohort. The ancestral distribution is reweighted by reproductive
contributions, whereas the controller’s posterior concerns the hidden causes of a cue.
These are distributions over
different quantities, and a link exists only where the biological model supplies the likelihood correspondence.
1.2.3
Does a cue-conditioned policy change selection at fixed policy scores?
The later sections ask whether a separately specified cue-conditioned policy, passed through world, reproduction and
transmission laws, changes selection at fixed policy scores. Exact finite examples in this setting identify the census,
observation design, and unresolved state on which each forecast depends.
Whether mechanisms that agree on an
observable record can still disagree about inherited composition or later loss is taken up in the ecological and coarse-
graining settings.
1.3
Price accounting for reproductive selection and trait transmission
1.3.1
The Price equation partitions change into selection and transmission
Lewontin’s account of selection distinguishes population variation, differential representation in future generations, and
parent–offspring resemblance in contribution (Lewontin, 1970). The Price equation makes the accounting explicit. The
first term measures how reproductive contribution covaries with ancestral traits, and the other measures changes from
ancestors to their assigned descendants (Price, 1970) (Price, 1972a) (Price, 1972b). It is a statistical identity, and a
causal reading of its terms needs substantive assumptions about causal structure (Okasha and Otsuka, 2020).
1.3.2
A comparison must fix the ancestor census and the descendant assignment
In an age-structured census, reproductive value weights each stage by its expected future contribution under the stated
projection (Leslie, 1945) (Engen et al., 2009) (Grafen, 2015). In demographic work on North Atlantic right whales,
stage and sex assignments can be uncertain, so the analysis models observations and underlying life-history transitions
separately (Lebreton et al., 1992) (Fujiwara and Caswell, 2002).
A founder followed forward through successive divisions and a descendant sampled from the resulting tree generally
give different probabilities to the same lineage histories (Powell, 1956) (Nozoe et al., 2017) (Genthon et al., 2023).
Missing branches change the set of histories available to either sample. A model must therefore state how ancestors and
descendants are linked, how each enters the record, and which trait values are transmitted.
Linkage also changes how selection acts on a focal allele at a fixed marginal count (Lewontin and Kojima, 1960) (Barton
and Turelli, 1991). Each mechanism needs its own specification of what is counted and which alternative histories are
possible.
1.3.3
Which effects of an inherited controller are selection and which are transmission?
The later sections ask which of these specifications a census must carry for the terms of the partition to be estimable.
For an inherited controller, they ask which effects on descendant counts belong to the selection term and which to the
transmission term. The finite examples vary the stage structure, the histories that are pooled, the sampling of lineage
paths, and the linkage of alleles, and they report which estimand each change moves.
1.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations
1.4.1
A Wright–Fisher transition specifies a distribution of descendant counts
A Wright–Fisher transition specifies a distribution of descendant counts. Exchangeable offspring laws can agree on ex-
pected contribution while producing different genealogies (Wright, 1931) (Cannings, 1974), and the coalescent describes
the genealogy of a sample from a large haploid population as a Markov chain (Kingman, 1982). Branching models
describe losses of rare lineages, while diffusion models approximate fluctuations in allele frequencies (Haldane, 1927)
(Kimura, 1955).
16

## Page 18

1.4.2
A comparison must state the offspring law, the sampling schedule, and the inclusion rule
A Wright–Fisher comparison names the offspring law, the schedule on which counts are sampled, and the rule by which
lineages enter the record, because laws with the same expected contribution can differ in their count distributions and
genealogies.
A dataset restricted to lineages that eventually fix reweights earlier counts by the probability of that outcome, and a
fixed deadline makes the weights depend on the time remaining (Zhao et al., 2013a) (Zhao et al., 2014). Replicated field
samples of fly populations at intervals of 1 to 2 generations showed that inferred selection can vary over comparably
short intervals (Bitter et al., 2024).
1.4.3
Which differences between count laws change the forecast of fixation?
The finite examples fix the transition law, the observation schedule, and the inclusion rule separately, and ask on which
of them a forecast of fixation depends. The later sections compare the expected next frequency with the full count law,
condition paths on fixation, and hold the expected family size fixed while the genealogy changes.
1.5
Lande–Arnold selection gradients and the inherited response
1.5.1
Selection gradients measure phenotypic selection by regression on traits
Fisher’s analysis connects resemblance among relatives to Mendelian inheritance of continuous variation (Fisher, 1918).
Lande and Arnold use a regression of relative fitness on measured traits to estimate selection gradients (Lande and
Arnold, 1983).
1.5.2
A predicted response needs genetic covariance and a transmission model
Prediction of inherited response requires genetic covariance and a transmission model, and environmental covariance can
affect the relation between the estimated gradient and those genetic quantities (Lande, 1979) (Rausher, 1992) (Heywood,
2005). Reaction norms describe how trait expression varies by genotype and environment, and longitudinal observations
of wild birds show how repeated records can help distinguish plasticity from inherited shifts (Via and Lande, 1985)
(Charmantier et al., 2008).
Recent studies separate stages of this inference. Fortuna and colleagues used multistate mark–recapture to estimate
survival after early-life switches between residence and seasonal migration (Fortuna et al., 2026). Han and colleagues
used repeated observations in pedigreed male field crickets to relate age-dependent plasticity and survival selection to
changes in behavioral trait correlations (Han et al., 2026).
Together they illustrate different data requirements for
estimating a trait distribution, a survival contrast, and a transmissible component.
1.5.3
What must an inference-sensitive trait supply for its inherited response to be predicted?
The later sections ask what an inference-sensitive trait must supply for its inherited response to be predicted. They
treat a reaction norm as a joint inherited trait, add scalar and correlated traits under stabilizing selection, and examine
how finite cohorts and concentrated reproduction change the readout.
1.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments
1.6.1
Growth compounded over a history differs from the return in a single episode
Kelly’s criterion and Cohen’s seed-dormancy model distinguish growth compounded over a history from the arithmetic
return in a single episode (Kelly, 1956) (Cohen, 1966) (Levins, 1962). In a shared environment, the order of conditions
and the population’s inherited composition can influence what a cue is worth. Experiments measuring information
in a transcriptional channel quantify an aspect of cue reliability (Tkačik et al., 2008). To predict growth, the model
must also supply what the population can do with the cue and the returns of those actions (Kussell and Leibler, 2005)
(Rivoire and Leibler, 2011).
17

## Page 19

1.6.2
Reactions and reproductive returns must be tested on the same environmental histories
Yeast competition experiments found that fitness in a phase depended on which phase preceded it (Abreu et al., 2024).
Earlier microbial studies changed the sequence of environments to test anticipatory responses (Tagkopoulos et al.,
2008) (Mitchell et al., 2009). In a recent individual-based simulation, behavioral buffering improved persistence during
environmental change, while the resulting rate of trait evolution varied with time horizon and opportunity for niche
expansion (Botero, 2026). These results motivate testing reactions and reproductive returns on the same environmental
histories. A finite-horizon policy comparison also needs a justified link to any claim about long-run growth.
1.6.3
What does acting on a cue earn, and what can measured records add?
In the switching model, the expected-free-energy and preference-only policies agree to 5.20417 × 10−18 because the
information term does not depend on the action.
The information term therefore earns no reproductive credit in
that design, and the cue-use contrasts measure the value of acting on a cue under a specified payoff. Because every
population result here concerns a supplied model, the switching setting also includes a held-out test on measured records:
a comparison of descriptive leaving rules on public mouse patch-foraging decisions. It can show which rule predicts those
decisions best. It cannot show that animals compute that rule, and it does not test inheritance, reproduction or fitness.
1.7
Generative filtering, precision learning, and synaptic adaptation
1.7.1
Filtering estimates a hidden state while learning changes the model that interprets it
Classical state-space filtering estimates a changing hidden state through noisy observations (Kalman, 1960) (Baum
et al., 1970). A learning model also specifies when observation parameters or structural connections change (Kiebel and
Friston, 2011) (Friston et al., 2018) (Friston et al., 2023).
1.7.2
Mechanisms with different timescales can be separated by time-resolved inputs
These mechanisms can affect the same prediction on different timescales. Time-resolved chemotaxis experiments illus-
trate how this can be tested. Step and ramp inputs constrain a feedback model, and oscillating inputs test its predictions
for amplitude and phase (Shimizu et al., 2010).
1.7.3
What separates current-state filtering, observation precision, and contact changes?
The later sections ask what separates current-state filtering, observation precision, and contact changes in synthetic
sequences.
A biological test of structural adaptation would also use observations or interventions that distinguish
changing connectivity or sensing from a changing hidden state. The synthetic sequences cross contact relocation with
precision learning, so that the contrasts separate relocation from precision adaptation.
1.8
Moran dynamics, renormalization, and the limits of coarse prediction
1.8.1
Renormalization removes degrees of freedom, and the Moran example assumes no scaling flow
Renormalization studies how an effective description changes as degrees of freedom are removed and scales are compared
(Wilson, 1983) (Polchinski, 1984). Renormalization-style analyses have also been applied to measured data, where a
cutoff on the eigenvalues of a covariance matrix is analogous to a momentum shell (Bradde and Bialek, 2017). Fields
connects this scaling to reproduction and aggregation: systems that copy themselves or aggregate make their local
environment more predictable, and, citing Friston and colleagues, he describes the resulting growth in scale as a renor-
malization group flow (Fields, 2026) (Friston et al., 2023). That is a scale-free claim within a quantum-information
framework. The finite Moran example here is classical and assumes no such flow. It asks what a stated aggregation
preserves, and it reports where closure fails.
1.8.2
A coarse description must declare the retained states, the lift, and the clock
The variational synthesis proposes a reduction to slowly varying descriptors and a grouping according to longer-timescale
interactions. Its variational-fitness lemma assumes a correspondence between genotype likelihood and phenotypic-path
likelihood at evolutionary steady state, a condition its authors did not examine (Friston et al., 2023).
A physical
interpretation depends on the assumed dynamics and partition (Ramstead et al., 2023) (Biehl et al., 2021) (Bruineberg
18

## Page 20

et al., 2022). The finite Moran example specifies the retained counts, how a coarse preparation is represented in the
finer state space, and the census interval (Moran, 1958) (Levin, 1992). Strong closure means that every fine preparation
with the same coarse initial law gives the same later coarse law under the declared dynamics (Buchholz, 1994). When
closure fails, projection methods separate the effect of unresolved initial conditions from the dependence on previous
retained states (Mori, 1965) (Zwanzig, 1961) (Chorin et al., 2000).
1.8.3
Which tests of predictive closure can a coarser census pass?
An aggregate recording whether each type remains may predict absorption while merging fixation and loss. A survey
restricted to survivors may determine their composition while leaving the chance of survival unidentified (Darroch
and Seneta, 1965). For a shared observation with positive evidence, relative entropy splits into a term on retained
states and a conditional term within those states. Under a specified lift, the conditional term gives the variational gap
due to unresolved distinctions. Matching a stationary law, reproducing the next retained state, and reproducing an
observation likelihood are therefore separate tests. Studies of empirical scaling in neural activity and projected memory in
Hamiltonian models illustrate why the retained observable and memory mechanism need explicit descriptions (Meshulam
et al., 2019) (Español, 2026). The later sections ask which of these tests a given census can pass.
1.9
Ecological inheritance and population change through shared resources
1.9.1
Resource dynamics belong in the transition between censuses
Organisms can jointly change a resource, and descendants can encounter the resulting state. In that case resource
dynamics belong in the transition between censuses (Volterra, 1926) (May, 1972) (Ellner et al., 2011). A population
genetic model of niche construction, in which resources are also renewed and depleted independently, showed that
niche construction can generate selection that fixes otherwise deleterious alleles or removes polymorphisms that would
otherwise be stable (Laland et al., 1999). Variational accounts describe the coupling of organisms and niches in terms of
free energy (Constant et al., 2018) (Ramstead et al., 2019). Experiments in consumer–resource systems and rocky-shore
communities show contexts in which effects of trait change on ecological conditions can be measured (Yoshida et al.,
2003) (Longman and Sanford, 2025). A field experiment also found that wild guppies increased social contact after
exposure to ephemeral food patches, including a test in which fish could sense food cues without consuming the food
(Snijders et al., 2026). This tested a behavioral response to resource conditions. Testing an inherited ecological effect
would also require following the resource and reproductive outcomes beyond the behavioral observation period.
1.9.2
Retained states, observation schedules, and detection models must be specified
The retained state matters at other scales as well.
Regulatory switches and motifs describe specific interactions.
Metabolic control may be distributed across a pathway.
Genetic background and persistent regulatory states can
change a response (Gardner et al., 2000) (Shen-Orr et al., 2002) (Kacser and Burns, 1981) (Schuetz et al., 2012) (Brem
et al., 2005) (Blount et al., 2012) (Faigenbaum-Romm et al., 2025). A multiscale model needs to identify which of those
states changes the forecast of interest.
The shared-resource construction predicts distinct probabilities for fixation, loss, and continued polymorphism. Mul-
tievent capture–recapture treats ambiguous classifications and missed detections as possible survey reports generated
from biological states (Pradel, 2005). 2 observers recording the same census can help calibrate the observation law. A
later visit also reflects any survival or reproduction between visits. Overlap identifies cause prevalence in the calibrated
independence model, and detection dependence can make several cause prevalences compatible with a single paired-
record law (Lincoln, 1930) (Fienberg, 1972) (Link, 2004) (Aleshin-Guendel et al., 2024). Forecasts consequently need a
specified observation schedule, a stated population at risk, and evidence for the detection model.
1.9.3
How does a persistent resource change the joint law of resource and type counts?
The later sections ask how resource feedback, cue use, and cue alignment change the joint law of resource and type
counts, and whether their effects can be separated from reproductive effects. They also ask how first loss or fixation,
and the resource among survivors, depend on the observation window.
19

## Page 21

1.10
Classical stochastic channels, operator embeddings, and measurement order
1.10.1
Diagonal operators represent classical laws, and incompatible measurements depend on order
A diagonal operator can represent a classical probability law, and an associated channel recovers the classical transition
on that restriction. A separate sequence of incompatible measurements can give an order-dependent law (Barrett, 2007)
(Lindblad, 1976).
1.10.2
A physical interpretation needs evidence about the substrate and its measurements
A physical interpretation calls for evidence about the substrate and the measurements it supports, as research on
magnetic sensitivity in avian cryptochrome illustrates (Xu et al., 2021). Polycomputing likewise asks how a biological
system can support distinct tasks across scales, each with its own measurable outcome (Bongard and Levin, 2023).
1.10.3
Which changes of observation or intervention distinguish a prediction from its rival?
In these settings, the comparison starts with a named biological prediction and asks which changes in observation,
intervention, or scale can distinguish it from an alternative. The later sections ask whether the diagonal embedding
recovers the authored classical channel exactly, and whether a separately specified sequential-measurement protocol
gives order-dependent outcomes.
20

## Page 22

2
Methods for linking classical laws to generative dynamics
2.1
Study design from biological units to testable predictions
We begin with a classical quantitative law and specify the observable it predicts.
We then introduce a generative
process with explicit assumptions about what exists in the world, what an organism observes, how it acts, and how its
actions affect the next biological census. We recover the classical prediction by a stated map or restriction before using
the extended model to derive new consequences. A data-driven state representation can suggest what to retain, while
predictive closure and the observation law determine which coarse predictions remain justified.
Figure 2 follows a population interval from physical state and perception to transmission and the next census, separating
the evidence required at each link.
From a physical process to testable predictions
Build a generation first. Then choose what the sampling design records.
CONTROLLER
Private cue +
agent model
Posterior
state belief
Policy scores
and action
PHYSICAL PROCESS
Ancestral
census
Physical state
and cue
Action and
next state
Offspring and
transmission
Descendant
census
WHAT THE STUDY RECORDS
Whole cohort
Count outcomes and the
full population at risk.
Event-conditioned paths
Separate missed reports,
skipped visits and deadlines.
Coarse readout
Test aggregate dynamics and
which likelihoods it retains.
RED  Physical process
GREEN  Evidence check
BLUE  Agent inference
Figure 2: Scientific construction and comparison across scales. Physical states generate cues, and an agent model maps
those cues to beliefs and actions. The executed action affects the physical world, which supplies offspring output and
the transmission law. Repeated censuses support whole-cohort, event-conditioned, and coarse predictions. Each claim
is compared with the evidence appropriate to it. Red traces the physical process from cue production to reproduction,
blue traces the controller, its beliefs, and its selected action, and green identifies the 3 readouts used to check predictions.
2.1.1
Biological units, time scale, and observable
For each comparison we specify the carrier, meaning the set of biological states on which the law is defined. It can be
an ancestral type, measured phenotype, age class, census count, or trajectory through a shared environment. We state
which probabilities or expected counts are normalized, whether a census total is fixed, and which carrier an observation
can distinguish. We choose the clock to match the prediction. A cue and action belong to a lifetime episode, reproduction
to a census interval, and a coarse transition to a declared physical lag. Their ordering matters when an action changes
a resource before reproduction or a fixed endpoint weights earlier paths.
21

## Page 23

2.1.2
Physical world, controller, and descendant production as composed kernels
The world specifies how cues arise and how states change under an executed action. The agent’s generative model
supplies its own cue likelihood and expected transitions. Conditioning updates its beliefs, and the resulting action law
determines which actions enter the physical process. The biological quantities needed to evaluate those actions are
then specified separately. The offspring map assigns reproductive output to the realized episode or census state. The
transmission law assigns descendant types or traits to parental contributors. This order makes perceptual accuracy,
choice, mean offspring output, and inherited change separately measurable.
When a classical relation acts on a different carrier, we state which law is mapped. For instance, a behavioral phenotype
can supply a reproductive weight through a specified world and offspring map. The Price identity then applies to the
parental law and assigned descendants. An environmental history can instead index correlated offspring draws. Averag-
ing histories before drawing descendants changes the dependence unless the history-specific laws meet the assumptions
of that reduction.
2.1.3
Census process, selection step, and coarse readout
An observed sample can consist of every starting cohort, descendants drawn from a pooled census, or only trajectories
reaching a declared endpoint. The probability of inclusion is the evidence for that observation. For a fixation deadline
or continued survival, backward continuation probabilities weight earlier states. Conditioning gives the composition of
eligible paths. The fraction of starting cohorts that become eligible remains a separate prediction. A zero inclusion
probability leaves the corresponding conditional law undefined.
Reduction begins with a declared aggregation of states and a rule for representing unresolved states within each retained
class. We test whether the reduced dynamics predict the aggregate of the fine dynamics for the relevant initial laws
and times. We also test whether the retained state distinguishes the event used for conditioning. A reduction can
preserve the aggregate transition and combine outcomes with different likelihoods.
The renormalization and first-
passage comparisons therefore examine the evidence of the endpoint and the state law given that endpoint. When a
reduced law is approximate, we specify the retained variables, clock, initial-law domain, and error measure.
2.1.4
Evidence standard for each analytical claim
Claim
Construction
Evidence
Exact identity
Define the carriers, operations, and
support of the equality
Derivation and, for selected
propositions, a checked formal proof
Classical recovery
Give the map or parameter
restriction that recovers the baseline
Equality of mapped laws or
observables under the declared
conditions
Generative extension
Supply valid kernels and separate
action, reproduction, and inheritance
assumptions
A consequence that distinguishes the
candidate mechanism from a control
Measured behavioral records
Public records, a fixed extraction rule,
descriptive candidate rules and
session-held-out scoring
Held-out log loss and calibration rank
the rules on these decisions. No
inheritance, reproduction or fitness is
measured, and the ranking does not
show which rule the animals compute
Empirical identification
Define the measurement law, target
quantity, and proposed intervention
Observations or experiments that
discriminate the specified candidate
models
Independent finite laws, Gaussian calculations, event records, and operator identities provide reference comparisons
for the synthetic examples. These comparisons test the behavior of a supplied model and expose failures of proposed
objective alignment, inference, or closure. The formal supplement separates the statements that have been proved from
the remaining analytical derivations, and the methods for each domain state their allowed biological interpretations.
22

## Page 24

Estimates for a real system would require data for the proposed measurement law and conditions that make the
parameters or predictions identifiable.
2.1.5
Sampling units and uncertainty in population-frequency comparisons
We organize the comparison by its purpose, generating mechanism, method, estimand, and performance measure (Morris
et al., 2019). The generating mechanism specifies the synthetic world, reproduction and transmission. The estimand
states whether the comparison concerns endpoint frequency, a paired reproductive contrast, a conditional score, or
reduced-state prediction. Exact finite laws supply reference values where available. The replicate unit is a simulated
population for the baseline comparisons. An environmental history, paired cohort, or conditioned trajectory has its own
sampling rule in the corresponding domain.
The stochastic estimand for a fixed setting is the mean terminal type frequency across independent simulated populations.
The distribution of realized terminal frequencies measures variation between those populations. For a replicate quantity
𝑋, Monte Carlo standard error estimates the numerical uncertainty of its sample mean.̄
𝑋=
1
𝑛rep
𝑛rep
∑
𝑖=1
𝑋𝑖,̂
𝜎2 = ∑
𝑛rep
𝑖=1 (𝑋𝑖−̄ 𝑋)2
𝑛rep −1
,
MCSE(̄𝑋) =̂
𝜎
√𝑛rep
.
(1)
We report percentile bootstrap intervals for the mean using 2000 resamples and nominal coverage 0.95. Resampling whole
replicate rows preserves dependence among type coordinates (Efron, 1979). The empirical central quantiles describe
dispersion across simulated populations.
These uncertainty summaries are conditional on the declared generating
process.
The expected-free-energy and preference-only arms share the same uniforms for each corresponding replicate, generation,
and offspring draw. This preserves each arm’s marginal sampling law and gives a within-row contrast. We bootstrap
the paired differences by resampling whole rows.
𝐷𝑖= 𝑋left
𝑖−𝑋right
𝑖,̄
𝐷=
1
𝑛rep
𝑛rep
∑
𝑖=1
𝐷𝑖,
[Quantile𝜂(̄𝐷∗), Quantile1−𝜂(̄𝐷∗)] .
(2)
Runs at different population sizes draw from separate streams and are compared as unpaired ensembles. The supple-
mental design and numerical summaries report the complete settings and benchmarks. The reproduction supplement
records the corresponding computational procedures.
2.2
Bayesian conditioning, reproductive selection, and variational free energy
The starting operation is normalized reweighting on a specified carrier. For a Bayesian reading, the weights must be
the likelihoods of a declared observation, up to a common scale. The variational reading compares candidate state laws
to a reference under a specified score and support. We use those relations to link selected classical and generative laws
at the precise step where the relevant quantities agree.
2.2.1
Physical cues and agent predictions on a shared state carrier
Inherited types are indexed by 𝑔, hidden states by 𝑠, observations by 𝑜, and actions by 𝑎.
State probabilities are
nonnegative normalized column vectors.
Observation and transition matrices for these discrete models are column
stochastic. Logarithms are natural and information is measured in nats.
The physical world supplies an initial law 𝜌, an observation kernel 𝐴∗, and a transition kernel 𝐵∗. Each inherited agent
type specifies beliefs 𝐴𝑔, 𝐵𝑔, and 𝐷𝑔, together with strictly positive outcome preferences 𝐶𝑔. Raw utilities 𝑐𝑔give the
normalized preference law. Physical and agent kernels are supplied as distinct laws, even when an experimental setting
matches their entries. We use the discrete active-inference convention for conditioning, variational free energy, and
action scoring (Friston et al., 2017) (Da Costa et al., 2020) (Friedman, 2026b). The inference supplement gives the full
equations and their domains.
23

## Page 25

2.2.2
Reproductive weights as likelihoods in the selection–posterior identity
First consider a population at the ancestral census.
Selection reweights each ancestor type by a declared relative
contribution. Table 4 states which quantity plays that role in each study, because the phrase expected reproductive
output applies literally only to the arithmetic bridge.
Table 4: The quantity that reweights ancestors in each study, and whether the model law propagates absolute abundance.
Study
Weight entering selection
Abundance
Arithmetic bridge
Expected offspring output of the type
Relative only
Baseline trajectories
Exponential of expected log payoff net of action cost
Relative only
Finite populations
The same geometric weight, followed by multinomial
sampling of a fixed census
Fixed census
Shared-resource pair
Realized parent weights normalized within each event,
then averaged over events
Fixed census
Phenotype switching
Offspring matrices applied along a shared
environmental history
Propagated̄
𝑤= ∑
𝑔
𝑝𝑔𝑤𝑔,
𝑝sel
𝑔= 𝑝𝑔𝑤𝑔̄
𝑤
.
(3)
The same normalized law is the posterior when the weights are proportional to likelihoods for a single observation on
occupied ancestral support, the proportionality factor is positive and common to all types, and the evidence is positive
(Harper, 2010). To evaluate the correspondence biologically, the observation and its likelihood must be supplied by
the sampling design. An observed fixation event, for example, uses its continuation probability as a likelihood under a
declared demographic kernel.
For a fixed policy, the agent’s predicted state law and the likelihood of a supported observation define a posterior. When
selection uses that likelihood as its weight, it recovers the law that minimizes the specified finite variational free energy.
𝑍𝜑(𝑜) = ∑
𝑠
𝑝𝜑(𝑠)𝐿𝑜(𝑠) > 0,
𝑝𝜑,𝑜= Sel(𝑝𝜑, 𝐿𝑜),
𝐹fin(𝑞; 𝑜, 𝜑) = 𝐷fin(𝑞‖𝑝𝜑,𝑜) −log 𝑍𝜑(𝑜),
𝐹fin(𝑝𝜑,𝑜; 𝑜, 𝜑) = −log 𝑍𝜑(𝑜),
𝐹fin(𝑞; 𝑜, 𝜑) = −log 𝑍𝜑(𝑜) ⟺𝑞= 𝑝𝜑,𝑜.
(4)
An impossible observation has no posterior. The displayed finite identity uses the divergence convention and hypotheses
stated in the formal supplement. Ordinary Kullback–Leibler divergence is infinite when a candidate recognition law
assigns positive probability to a state of zero posterior mass. Agreement with the finite formula consequently requires
the corresponding support condition, which is automatic for a fully supported posterior (Kullback and Leibler, 1951).
2.2.3
From policy scores to observable actions and reproductive output
Across policies, the generative prediction determines a preference cost and a contribution from information about hidden
states. In the stated finite model, normalized reweighting of the policy prior by exponential expected-free-energy weights
gives the policy posterior under its full-support assumptions.
𝑄𝛾fin(𝜑) =
𝑃Π(𝜑) exp{−𝛾fin𝒢fin(𝜑)}
∑𝜓𝑃Π(𝜓) exp{−𝛾fin𝒢fin(𝜓)},
𝑄𝛾fin = Sel(𝑃Π, exp{−𝛾fin𝒢fin}).
(5)
The baseline comparison scores actions at finite nonnegative precision. The preference-only arm removes the information
contribution from the same predicted state-outcome law, isolating its role in action selection. The information contri-
bution refers to statistical dependence under that joint law (Millidge et al., 2021). Converting utilities to normalized
24

## Page 26

log preferences changes the action scores by a common additive constant and leaves policy odds invariant. The output
of this step is a law over policies, followed by a law over the actions they emit.
The action emitted under each policy must have the same model transition as the policy-conditioned state prediction.
Their joint distribution then determines the expected value of an externally supplied action–state output.
𝔼𝐽act
𝛾fin[𝑟ext] = ∑
𝜑,𝑠′
𝑄𝛾fin(𝜑)𝑝𝜑(𝑠′)𝑟ext(𝑎Π(𝜑), 𝑠′).
(6)
This is an average under the agent’s predictive law. Conditioning on a cue requires replacing the model’s initial state
law with its posterior for that cue. A nonnegative output can represent arithmetic offspring expectation. Expected
log growth instead scores logarithms of positive outputs. Equating an agent-predicted output with realized physical
reproduction requires agreement of the relevant predictive and world laws. The payoff and inheritance mechanisms
supply the corresponding measurements in a biological use.
2.2.4
Selection information retained by an output readout
When the same strictly positive output channel is attached to a selected law and an ancestral law and the joint retains
ancestry, the ancestral relative entropy is preserved in the joint law. A suﬀicient readout can retain that information
after ancestry is discarded. Equation (S25) states the information loss for the output-only comparison, with its own
support and equality conditions (Csiszár, 1975) (Blackwell, 1953).
2.2.5
Controls that separate cue accuracy from reproduction and inheritance
The baseline inherits the agent’s likelihood model.
The matched, uninformative, and reversed sensory types share
transitions, preferences, and agent priors. The uninformative type has a uniform likelihood, and the reversed type
interchanges the hidden-state columns of the matched likelihood; the configuration supplement prints all 3 matrices.
This design fixes the lifetime prior and varies the inherited likelihood, whereas models in which selection acts on prior-
using strategies ask how the prior itself could evolve (Ramírez and Marshall, 2017). Deterministic trajectories span
80 generations. Finite-population trajectories use 256 independent populations of baseline size 200. The neutral arm
assigns equal reproductive weights. Other comparisons vary mutation over [0.0, 0.01, 0.02, 0.05, 0.1], population size
over [50, 200, 800], and action cost over 31 settings up to 0.3.
The sensory reliability sweep uses 11 settings and changes the physical observation law together with the inherited
cue model. The fixed-world comparison uses 11 settings to mix each agent likelihood with an uninformative one while
preserving the physical kernels, agent priors, preferences, and reproductive map. A fixed-behavior payoff intervention
then changes the reproductive map while preserving the cue and action law. These contrasts identify different routes
from information to inherited change within the specified model. Their empirical analogues require measurements of
physical cues, action, stage-specific reproduction, and parent–offspring assignment.
2.3
Price accounting for reproductive selection and trait transmission
Price accounting starts from an ancestral population law, reproductive weights, and assigned descendant observables.
The active-inference construction can supply an inherited behavioral phenotype, but its reproductive weighting and
transmission remain additional mechanisms. We distinguish the normalized law after selection from the descendant law
after transmission, and distinguish accounting for a supplied map from identifying that map from biological data.
2.3.1
Selection and transmission terms of the Price partition
Selection first reweights the ancestral law by the reproductive weights, with the normalized law after selection displayed
in Equation (3) of the Bayesian conditioning methods. Transmission then applies the descendant-by-ancestor kernel
𝑀ℎ𝑔:
𝑝next
ℎ
= ∑
𝑔
𝑀ℎ𝑔𝑝sel
𝑔.
(7)
25

## Page 27

Mutation may introduce a type absent from ancestor support; conditioning preserves a zero prior atom. Finite sampling
draws a multinomial count vector of total haploid size 𝑁from the transmitted law.
Its conditional mean is the
deterministic update. Population size is fixed, so abundance regulation and density-dependent reproduction are outside
this experiment. Wright is cited for historical population-genetic context (Wright, 1931), while this kernel is defined
and tested directly.
Ancestor traits 𝑧and assigned mean descendant traits 𝑧′ determine the finite Price partition:
Δ̄𝑧= Cov𝑝(𝑤, 𝑧)̄
𝑤
+ 𝔼𝑝[𝑤(𝑧′ −𝑧)]̄
𝑤
,
Cov𝑝(𝑤, 𝑧) = 𝔼𝑝[𝑤𝑧] −𝔼𝑝[𝑤]𝔼𝑝[𝑧].
(8)
The covariance uses the full ancestor probability law. A sample-covariance correction changes the identity. Descendant
assignment is required for the transmission term, and positive mean reproductive output is required to define the
descendant distribution. Price’s original article provides historical attribution (Price, 1970); algebraic closure here is
checked independently.
The accounting unit determines the result. For a fixed group label, total covariance gives a within-group term averaged
over the ancestral mass of groups and a between-group term calculated from group mean traits and group mean
weights (Price, 1972a).
These terms use a single parental census and the same global reproductive normalization.
Normalizing weights separately inside every group would change the between-group comparison. Heywood’s partition
further distinguishes a regression of descendant phenotype on parental phenotype from other transmission contributions
(Heywood, 2005). The finite kernel here can supply the conditional descendant mean directly. A biological estimate
would require an ancestry assignment and a rule for measuring the same trait in each generation.
2.3.2
Composition of sequential updates and changed fitness evaluation
Sequential selection on a common carrier composes through pointwise multiplication of weights, as stated in Equation
(61).
Nonnegative weights, positive first-stage mean, and positive product mean license these normalizers. Transmission of
an observable through a composite kernel similarly equals successive row expectations, taken from the later descendant
kernel back through the earlier one. These declarations permit developmental and inheritance stages to be composed
without replacing their carrier definitions.
The new changed-evaluation declaration proves the decomposition displayed in Equation (S27) of the formal assumptions
on changed fitness evaluation. Its terms separate fixed-evaluation selection, transmission under that evaluation, and the
change of function used on descendants. A separate potential theorem requires nonnegative selection covariance and
nondecreasing row-expected potential under transmission. Only under those hypotheses does it establish a nonnegative
total change.
2.3.3
Reproductive value in an age-structured census
A discrete-time matrix projection can assign expected births and surviving individuals to destination age classes. Use
a primitive nonnegative reference projection Lage, with source classes in columns, destination classes in rows and the
census interval fixed (Leslie, 1945). Its positive left Perron vector vage assigns each stage its reproductive value in the
common reference environment. Multiplication by that vector gives expected total value at the next census even when
the stage composition is away from its stable distribution (Engen et al., 2009).
vage
TLage = 𝜆agevage
T,
nage(𝑡+ 1) = Lagenage(𝑡),
vage
Tnage(𝑡+ 1) = 𝜆agevage
Tnage(𝑡).
(9)
To apply the rectangular Price identity, let the source and destination census carriers include the trait and stage. Let
𝑏𝑗𝑖map parental states to expected counts in descendant states, including survival assigned to the original individual.
Reweight the ancestral law by parental stage value, then define a relative-to-parent contribution and a value-weighted
conditional descendant law from the expected counts. Parent and descendant stage values are taken from the same
reference projection and may repeat across carriers of the same stage.
26

## Page 28

𝑝(𝑣)
𝑖
=
𝑝𝑖𝑣𝑖
∑𝑘𝑝𝑘𝑣𝑘
,
𝑤(𝑣)
𝑖
=
∑𝑗𝑏𝑗𝑖𝑣𝑗
𝑣𝑖
,
𝐾(𝑣)
𝑗𝑖=
𝑣𝑗𝑏𝑗𝑖
∑ℓ𝑏ℓ𝑖𝑣ℓ
when 𝑤(𝑣)
𝑖
> 0.
(10)
A zero expected-output source contributes no descendant weight, and its conditional kernel column can be chosen
arbitrarily. Positive total weighted output defines the successor law. Substitution into Equation (S26) yields Price
accounting for the normalized first-moment projection. A random finite census can have a different expected normalized
law. A constant stage-value vector recovers ordinary census weighting.
A 2-stage census with juvenile and adult classes makes the construction exact. The reference projection has Perron
multiplier 1 and relative stage values 1
3 for juveniles and 2
3 for adults, so an adult is worth 2 times a juvenile. Rescaling
vage by any positive constant leaves this ratio unchanged, because the constant appears on each side of the left-eigenvector
identity in Equation (9) and in the normalized weights. A continuation environment with a different projection has
multiplier 3
4, and the ratio becomes 3
4, so the ranking of the 2 stages reverses as Table 5 records.
Table 5: Exact 2-stage projections with source stages in columns, their Perron multipliers, normalized left Perron vectors
and resulting stage rankings under 2 continuation environments.
Environment
Projection
Growth
Juvenile
Adult
Ranking
Reference
(0
1
1
2
1
2
)
1
1
3
2
3
adult above juvenile
Continuation
(0
3
16
1
1
2
)
3
4
4
7
3
7
juvenile above adult
Reproductive value is therefore a property of a stage together with its continuation environment. A value-weighted
census statistic computed in either environment need not transfer to the other, and the stage ordering cannot be read
from either projection’s entries without the left eigenvector.
An inference-sensitive action could affect entries for births and entries for survival. A candidate model would first use
the physical cue and action law to predict the vital rates by stage. Calibrating the reference projection requires stage-
specific survival, transition and recruitment records. In this construction, the stage value weights future demographic
contribution in the reference environment; the controller’s expected-free-energy score helps determine action under its
own generative law.
A shared reference projection supplies a neutral test (Grafen, 2015).
Suppose inherited labels are copied to every
assigned descendant, including surviving individuals, and each label follows the same stage projection. By Equation
(9), every label’s projected value is multiplied by the same reference growth factor. Its share of total reproductive value
is therefore invariant for arbitrary initial stage distributions by label. The expected raw headcount fraction may move
as the stage mix changes. Rescaling the reproductive-value vector cancels in every relative value, whereas changing the
continuation environment changes the vector itself and can change the ranking of stages. A stage-weighted comparison
therefore names the projection, its left eigenvector, the common continuation environment, the starting stage, and
the single interval over which an intervention acts. This common-projection condition belongs to the stage-weighted
extension; the fixed-tree sampling probabilities and the general Price identity do not require it.
These statements
concern projections of expected counts. Stochastic reproduction requires a separate treatment of the normalized census.
A declared time-varying reference also gives a finite-horizon test. Fix a terminal stage-value vector and propagate it
backward, multiplying by the transpose of each reference projection. For a source stage with positive continuation
value, expected descendant value measured at the next census then equals the assigned source value. This follows from
evaluating the same expected terminal contribution a single step nearer the endpoint. The construction uses a common
terminal unit across schedules and can depend on the specified future environment. Lion and Gandon derive an adjoint
for reproductive value in a continuous-time periodic resident model (Lion and Gandon, 2022). Their periodic invasion
analysis concerns a different horizon from the finite endpoint here.
27

## Page 29

2.3.4
Environmental histories and pooled descendant censuses
Let independent cohorts experience exogenously assigned histories. At a fixed census interval, predict the expected
contribution of each parent to descendant stage value by averaging the physical cue and action laws and the vital rates
in each history. Record those expected values on a common scale, with fixed starting cohort size or explicit offsets for
different starting sizes. Suppose each included history gives positive expected total value. A first sampling design selects
a cohort according to the pre-reproduction history distribution and then draws a parent from its value-weighted law.
A second design draws from the expected descendant contributions pooled across histories and assigns the draw to its
parent. In the second design, the history frequency is proportional to its assignment probability times its expected total
value.
Within a history, the selected parent law equals a Bayesian posterior under the same ancestral prior when the contribution
is proportional to the likelihood of a specified observation on occupied support. A positive history-specific scale cancels
in this conditional calculation. For agreement of the joint posterior over parents and histories, proportionality requires
a common factor on the occupied joint support. A likelihood justified by an independent sampling protocol gives this
joint correspondence empirical content. The controller’s internal likelihood concerns the observations it predicts, while
pooled descendant ascertainment concerns which contributions are sampled.
2.3.5
Lineage-path sampling from the founder or descendant census
Fix a realized binary tree from a single founder to a common terminal census. All branches reach the census in this
first construction. Chronological sampling starts at the founder and chooses a daughter with equal probability at each
division. Retrospective sampling picks a terminal leaf uniformly and traces its unique path to the founder. Write 𝜒for
a path, 𝑑div for its division count, and 𝑁leaf for the number of census leaves. The chronological law 𝑝and retrospective
law 𝑝sel then satisfy (Genthon and Lacoste, 2020):
𝑝(𝜒) = 2−𝑑div(𝜒),
𝒵= 𝔼𝑝[2𝑑div] = 𝑁leaf,
𝑝sel(𝜒) = 𝑝(𝜒)2𝑑div(𝜒)
𝒵
=
1
𝑁leaf
,
𝐷KL(𝑝sel‖𝑝) = (log 2)𝔼𝑝sel[𝑑div] −log 𝒵.
(11)
Each chronological probability is a product of daughter-choice probabilities. Its inverse removes the sampling weight and
leaves a single count per path, so the normalization is the realized size of this terminal census. For a tree with unequal
positive branch-choice probabilities, the same counting argument uses the inverse product of those probabilities along
each path. At any internal node reached under the retrospective law, the conditional probability of following a daughter
toward the terminal leaf is that daughter’s share of the node’s terminal descendants. This depends on reproduction
after the decision point. The log ratio in Equation (11) is a sampling contrast between path laws, with the same algebra
as Equation (S19). The controller’s own posterior is a separate law over states used to predict observations.
With several realized trees under exogenously assigned environmental histories, sample either a history and then a leaf
within its tree or a leaf from all census trees pooled.
Use a single founder per tree and the same terminal census
time. The first protocol keeps the original history probabilities and divides each path weight by its own tree size. The
second uses a joint normalizer and weights each history in proportion to its original probability times its leaf count.
For stochastic trees within each history, conditioning on the realized tree or averaging over the possible trees must be
specified before selecting the normalizer.
2.3.6
Linkage of 2 loci as a test of allele-level selection
Consider a deterministic population tracked through its haplotypes at 2 biallelic loci. Selection multiplies each haplo-
type’s frequency by its positive expected output and divides by total expected output. After projecting onto the focal
locus, its odds are multiplied by the ratio of the alleles’ mean outputs across their respective backgrounds. When the
focal alleles are present, this ratio is suﬀicient for the single-step focal update. A common focal-only weighting works for
every haplotype distribution exactly when output is constant within each focal allele’s backgrounds. To see necessity,
hold an allele’s background distribution fixed and vary the other’s at fixed focal frequency. This is the 2-locus case of
Equation (32). If output is proportional to a likelihood for a common observation, the same conditional means give the
effective coarse likelihoods under the current prior.
28

## Page 30

For a separate recombination step, assume random pairing and Mendelian transmission, with no selection or segregation
distortion during that step. Each resulting haplotype frequency is a mixture of its input frequency and the product of
its allele frequencies. The recombination fraction weights the product term (Lewontin and Kojima, 1960) (Barton and
Turelli, 1991). The single-locus marginals are invariant through this step. Its changes to the association between loci
can still alter the next selection response. We use exact finite rational calculations for paired input laws with matched
marginals and different haplotype associations.
2.3.7
Haploid allele transmission as a classical control
The haploid setting follows a focal stress-tolerance allele and an alternative allele in a clonal haploid population. Fixed
reproductive outputs represent a controlled exposure; forward mutation removes the focal allele and back mutation
recreates it. Long-term microbial evolution experiments illustrate the need to measure distinct life-history and fitness
components, but their data are not used to estimate this configuration (Lenski et al., 1991).̄
𝑤= 𝑥𝑤1 + (1 −𝑥)𝑤0,
𝑥sel = 𝑥𝑤1̄
𝑤,
Δ𝑥= 𝑥(1 −𝑥)(𝑤1 −𝑤0)̄
𝑤
−𝑢𝑥sel + 𝑣(1 −𝑥sel).
(12)
The initial focal frequency is 0.3, reproductive weights are [1.3, 1], and forward and backward mutation probabilities are
0.02 and 0.01. The Price partition separates the selection covariance from the transmission contribution. Mutation is
applied after selection, so its contribution depends on the selected rather than the original frequency. Stored trajectories
hold fitness and mutation fixed; changing exposure, density regulation, and evolving fitness would require a different
model. Neutral and selection-only controls isolate the specified mechanisms.
2.3.8
Inherited policy precision mapped to reproduction
The inherited-precision setting couples an actual cue-conditioned controller to conventional selection accounting. Clonal
types inherit policy precisions [0, 2, 8] with initial frequencies [0.3, 0.4, 0.3]. Their likelihoods, transitions, and preferences
are extracted from models/biological_forager.md and coincide, so the inherited difference is the strength of action
selection. The physical episode law enumerates cues, actions, and subsequent states separately for every precision.
This example uses arithmetic mean cost-adjusted lifetime offspring as its reproductive weight. Expected log growth
is retained separately. Perfect clonal transmission equates inherited and expressed precision; the finite Price selection
covariance then gives the exact change in mean precision. No additive diploid genetic covariance or Gaussian breeder
closure is inferred for this finite carrier. Varying a behavioral parameter does not by itself identify a genetic gradient,
and equality between fitness and free energy is not assumed.
A transmission intervention holds the episode laws and offspring weights fixed. Each column of the configured trans-
mission matrix gives the probabilities of descendant precision classes conditional on the reproductive parent’s class.
The intervention assumes this law is independent of the episode conditional on parent class. Transporting the selected
distribution and applying the rectangular Price equation give paired evaluations of the response. The corresponding
formal proposition composes the controller-predictive action–state law with the separately supplied transmission kernel.
Its application to the census requires agreement with the physical episode law after cue averaging and world transition.
An exact construction indexes the ancestral law by type and cue, weights each cue by its physical probability for that
type, and keeps the parental trait and the transmission kernel constant across cues of the same type. Matching the un-
conditioned model tables alone does not replace this conditioning step. If the world and controller differ, the numerical
census still follows Equation (S26) with its own world-conditioned reproductive weights.
2.3.9
Cue availability and fixed-behavior reproductive perturbations
The ecological comparison varies cue strength over [0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1] and additional
final-action cost over [0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.175, 0.2] log-offspring units. Cue strength interpolates the
physical observation likelihood and the agent likelihood between uniform observations and their respective configured
matrices. This is a matched change in cue availability and the inherited observation model, not an isolated intervention
on belief accuracy. Preferences, transitions and inherited precisions retain their declared values.
29

## Page 31

At each cue setting, the controller’s posterior and action law determine the episode probabilities for each inherited
precision. The cost intervention then changes reproductive output for the final action while holding that behavior fixed.
The plotted high-minus-low precision advantage is the difference in arithmetic mean offspring between the last and
first configured carriers. It measures a specified ecological contrast rather than an intrinsic benefit of confidence or
information seeking. Its grid values are exact finite episode enumerations; they do not carry Monte Carlo sampling
bands.
This episode-level grid changes information availability and payoff without introducing persistent shared environmental
state. It is kept distinct from the coupled ecological-inheritance process. The finite Price target requires normalized
ancestral weighting and an explicit descendant assignment; a measured covariance or a successful controller alone does
not identify causal selection, transmission fidelity, or a genetic mechanism.
2.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations
The demographic mechanism is simultaneous replacement in a fixed-size haploid population. Selection and transmission
first determine a conditional descendant law; multinomial reproductive sampling then produces a random count state.
Adding inference-sensitive behavior upstream changes the supplied reproductive weights, while leaving this classical
sampling law explicit.
The benchmark compares the implemented sampler against a separately enumerated finite
Markov chain rather than treating a deterministic frequency trajectory as its multigeneration expectation.
2.4.1
Declared count process and independent finite-state law
The count-state validation below concerns the supplied Wright–Fisher process. It does not independently validate the
choice of reproductive summary that supplies that process with weights.
For a small declared population, all admissible count states are enumerated. Selection and transmission supply descen-
dant probabilities; the full multinomial coeﬀicient then defines an ancestor-to-descendant transition law:
𝒗(n) = 𝑀ℎ𝑔Sel(n/𝑁, 𝑤),
𝕂𝑁(n, m) =
𝑁!
∏ℎmℎ! ∏
ℎ
𝒗ℎ(n)mℎ,
∑
ℎ
mℎ= 𝑁,
𝜆𝑗+1(m) = ∑
n
𝜆𝑗(n)𝕂𝑁(n, m).
(13)
The count-state transition matrix is stored by ancestor row and descendant column, whereas the transmission kernel 𝑀ℎ𝑔
remains descendant by ancestor. The exact census kernels of the ecological study are printed with next-census states
as rows and current-census states as columns, so their columns sum to one; the row-stochastic count chain 𝕂𝑁uses the
transposed orientation. Enumeration is bounded before matrix allocation. Impossible transitions retain zero mass, and
transition rows are checked without probability flooring or silent renormalization. Here, exact refers to enumerating the
finite process rather than estimating its law by sampling; probabilities and moments still use floating-point arithmetic.
For 2 types, write 𝑞(𝑘anc) for the conditional probability of focal type in a single descendant draw at ancestral count
𝑘anc. Independent draws conditional on the supplied reproduction and transmission process give a binomial law for the
next count 𝑘off.
𝑘off ∣𝑘anc ∼Binomial(𝑁, 𝑞(𝑘anc)) .
(14)
Cannings’s broader haploid class permits exchangeable offspring-number vectors with dependence between reproductive
events (Cannings, 1974). Census size and exchangeability of descendant slots alone leave the count distribution undeter-
mined. The same conditional probability can enter a measurement model as a prediction. An allele read or phenotype
classification can be conditioned on the latent count through a separate assay likelihood, after which conditioning pro-
duces a posterior on counts (Bollback et al., 2008). The classical transition then supplies a single factor of a generative
inference model, and the assay supplies data for the update.
Each descendant draw contributes a vector with a single unit entry identifying its inherited type. The next frequency
vector averages 𝑁independent draws conditional on the current count and declared reproductive law. The covariance of
30

## Page 32

a single indicator vector is its diagonal second moment minus the outer product of its mean. Averaging the independent
draws gives the conditional moments in Equation (64).
The validation population has size 6, starts at integer counts [2, 2, 2], and is propagated for 8 generations. It is a
separate controlled experiment rather than a rounding of the baseline population. Its enumerated count states supply
exact marginal means, covariances, endpoint-absence probabilities, and a focal-type count distribution. We compare
the enumeration with 4096 independently sampled populations in the EFE arm.
For an endpoint coordinate, the exact law determines the sampling standard error of its replicate mean:
MCSEexact = √Var𝜆(𝑋)
𝑛exact
,
𝑍MC =̄ 𝑋−𝔼𝜆[𝑋]
MCSEexact
.
(15)
The standardized discrepancy is descriptive. Neither normality nor a significance-test calibration is assumed, and no
acceptance threshold is selected after observing it. A deterministic coordinate has zero standard error and must match
its exact value. Marginal EFE chains supply no exact paired-controller covariance; that contrast retains the separately
justified paired analysis. Endpoint absence under mutation can be reversed in subsequent generations.
2.4.2
Count trajectories conditioned on a fixation deadline
Fix a haploid Wright–Fisher count chain with 2 types, no mutation or migration, absorbing counts zero and 𝑁, and
a stated initial count. The row 𝕂𝑁gives the full distribution of the next count. Fixation by a deadline, eventual
fixation and time to fixation among cases that fix are distinct quantities. Kimura treats eventual fixation probability
in a diffusion setting (Kimura, 1962). Kimura and Ohta use them to define time to fixation conditional on eventual
fixation (Kimura and Ohta, 1969). The present construction keeps the discrete census and evaluates all quantities from
its finite transition matrix.
Write ℎfix for the table of probabilities of focal fixation with a specified number of generations remaining. Because
the focal boundary is absorbing, fixation by that deadline is equivalent to observing count 𝑁at the deadline. The
single-generation-ahead count law is the predictive prior in Equation (S1). For each proposed next count the likelihood
of eventual inclusion in the sample is its probability of reaching the deadline in fixation, with a horizon reduced by a
single generation. The predicted chance of inclusion is the evidence. The following recursion uses the current count, the
next count and a positive number of generations remaining.
ℎfix
0(𝑘) = 1{𝑘=𝑁},
ℎfix
𝑚(𝑘) =
𝑁
∑
ℓ=0
𝕂𝑁(𝑘, ℓ)ℎfix
𝑚−1(ℓ),
𝕂fix
𝑚(𝑘, ℓ) = 𝕂𝑁(𝑘, ℓ)ℎfix
𝑚−1(ℓ)
ℎfix𝑚(𝑘)
.
(16)
The recursion normalizes each conditional row whenever its evidence is positive. A zero-evidence row has no condi-
tional law for the stipulated observation and is unreachable under the correspondingly tilted supported path law. The
implementation reports that null row explicitly and accepts an arbitrary stated fallback. A zero initial mean inclusion
probability instead makes the global conditional path law undefined and is refused. Along a retained trajectory the con-
tinuation factors telescope, leaving the original path probability multiplied by the terminal event indicator and divided
by the initial evidence. The time-indexed transition is the finite Doob transform (Doob, 1957) and the census counter-
part of the conditioning studied by Zhao and colleagues in discrete and diffusion settings (Zhao et al., 2013a) (Zhao
et al., 2014). For the eventual-fixation event, its probability solves the harmonic equation with absorbing values zero
and one. Using that harmonic function in every row gives a time-homogeneous conditioned chain on positive-evidence
states (Shafiey and Waxman, 2017).
At fixed starting count, the original path law and the terminal event define a variational free-energy problem with the
same decomposition as Equation (S2). For a candidate path law supported by the conditional posterior, variational
free energy equals the posterior relative entropy minus the log evidence. Its minimum is the surprise of the specified
fixation event. This quantity describes the study’s ascertainment model. A controller could affect the original count
31

## Page 33

kernel through reproductive output, while the terminal inclusion rule continues to govern the separate inference on
trajectories.
The executable deadline helpers retain every backward message, including the terminal indicator, without probability
flooring. The eventual-fixation helper separately solves the transient linear absorption system with pure-state boundary
conditions. A nonabsorbing focal boundary is refused because being fixed at the deadline would then differ from fixing
by the deadline. Independent tests enumerate all count paths over short horizons for neutral and selected populations
of small census sizes; they compare the tilted-initial-law product of conditional transitions with direct terminal selection
and vary the null-row fallback. A separate multitype neutral chain checks multiallelic harmonic absorption.
2.4.3
Parentage assignment and pair coalescence
Consider a fixed haploid offspring census with at least 2 slots and known assignment of each slot to a single labeled
parent. For 2 distinct slots drawn uniformly without replacement, pair coalescence means that the slots have the same
immediate parent. Counting ordered within-family pairs among all ordered distinct pairs gives the first expression below.
Averaging that conditional probability over family-count realizations gives a single-generation genealogical probability
(Cannings, 1974) (Sjödin et al., 2005).
Pr(𝐽1 = 𝐽2 ∣(𝐹𝑖)𝑖) = ∑𝑖𝐹𝑖(𝐹𝑖−1)
𝑁(𝑁−1)
,
𝜅pair = 𝔼𝐻fam ∑
𝑖
𝜋par
𝑖
(𝐻fam)2
= ∑
𝑖
(̄𝜋par
𝑖
)2 + ∑
𝑖
Var𝐻fam(𝜋par
𝑖
(𝐻fam)) .
(17)
The expression for the marginal probability is a specialization. Conditional on the shared history 𝐻fam, draw each
offspring’s parent independently from a common probability vector. Integrating over that history gives the expected
conditional concentration, which equals the concentration of the history-averaged probabilities plus the sum of their
variances. The overbar denotes the average over histories. Fixed independent uniform parental probabilities recover the
reciprocal of the parental census. Exchangeable family profiles with dependent allocation instead use the count formula.
For this comparison the census size is fixed across histories.
An inference model may alter the conditional parent probabilities through action and shared ecological history. The
measurement target is parent identity, which can vary within a single recorded type. A study would link parentage
to whole offspring censuses and retain cohort identities, exposures and the family counts. Repeated genotype assays
of those same cohorts would help distinguish observation error from offspring allocation. The implemented type-count
benchmark uses its own declared multinomial law; the family coalescence calculation is analytical.
2.4.4
Replicate censuses and uncertainty in endpoint absence
The analytic examples above are complemented by 512 independent replicate populations. The microbial population
size is 1000, the clonal-forager size is 1000, and each quantitative-trait cohort contains 4096 individuals. The population
trajectories span 60 generations. Independent draws separate the biological settings and microbial control arms. All
counts describe synthetic populations.
Microbial selection, selection followed by mutation, and neutral mutation each undergo binomial reproductive sampling.
The initial focal count is the nearest integer to configured frequency times population size; its realized starting frequency
is retained in the arrays. The forager study starts each replicate with a multinomial draw of inherited precision carriers
and then applies arithmetic-offspring selection followed by multinomial replacement. These mechanisms expose variation
hidden by deterministic trajectories. Their deterministic references are not exact expectations of a nonlinear finite
selected process.
We additionally count absence of each type at the endpoint and report exact binomial intervals for its replicate probability.
Clopper and Pearson provide historical attribution for binomial confidence limits, qualified as metadata-only access
(Clopper and Pearson, 1934).
The interpretation requires independent replicate indicators with a common setting.
Endpoint absence is not irreversible extinction when mutation can reintroduce a type. It is neither an absorbing-state
probability nor a time-to-extinction estimate.
32

## Page 34

Population size, the reproduction census, mutation chronology, and the independence of replicate populations determine
the benchmark.
Endpoint absence under recurrent mutation does not identify irreversible extinction.
A diffusion
approximation, an abundance process, or a Moran event process would require its own limiting argument or transition
law; agreement with this finite count chain does not validate those different demographic objects.
2.5
Lande–Arnold selection gradients and the inherited response
The quantitative-genetic mechanism separates a phenotypic selection association from inherited response. The model
supplies breeding values, environmental deviations, reproduction, and transmission rather than inferring genetic covari-
ance from a phenotypic differential. FEP-related phenotypes can enter such a mechanism only after their inheritance
is specified. The Gaussian constructions below recover conventional single-generation relations under assumptions that
are stronger than a descriptive regression alone.
The analytical target in these constructions is the separation of population accounting, inherited response, and the
inference mechanisms that can supply a reproductive phenotype. We first specify the classical carrier and reproduc-
tion/transmission law, then identify the extra conditions needed to recover the corresponding FEP or active-inference
description. The numerical biological suite instantiates supplied laws to check recovery; it does not estimate genetic or
environmental components from an empirical phenotype sample.
The biological suite makes carrier and inheritance choices explicit rather than renaming a probability vector a genotype.
Each setting is a synthetic mechanistic benchmark, with declared trait units and a distinct reproductive law. Lande’s
quantitative-genetic framework supplies historical context for multivariate response (Lande, 1979), while Lande and
Arnold derive the distinction between a phenotypic selection differential and inherited response under additional genetic
assumptions (Lande and Arnold, 1983). Neither citation supplies empirical genetic covariance for these examples.
2.5.1
Price covariance and the inherited quantitative-trait response
The optional quantitative-genetic response uses a supplied additive genetic covariance G and relative-fitness gradient 𝜷.
It predicts the change in mean breeding value; the phenotypic mean changes by the same amount only when the mean
environmental contribution is unchanged between censuses:
Δa = G𝜷,
Δ̄z = Δa
if Δe = 0.
(18)
This prediction requires an appropriate inheritance model. Phenotypic covariance alone cannot identify its additive
genetic counterpart.
Lande and Arnold’s distinction between measuring within-generation selection and predicting
inherited response motivates the explicit genetic assumptions used here (Lande and Arnold, 1983).
With unbiased mean transmission of additive breeding values, the Price identity gives the Robertson selection covariance
(Robertson, 1966):
Δa = Cov(a, 𝑤𝑟),
𝑤𝑟= 𝑤/̄𝑤.
(19)
To connect that accounting to a breeder prediction, suppose phenotype is additive breeding value plus an uncorrelated
environmental contribution. Write relative fitness as a linear trait projection plus a residual:
z = a + e,
P = G + E,
𝑤𝑟= 1 + 𝜷⊤(z −̄ z) + 𝜖,
Δa = G𝜷+ Cov(a, 𝜖),
S = P𝜷
if Cov(z, 𝜖) = 0.
(20)
The genetic response becomes G times 𝜷only when the residual covariance with breeding value vanishes. Orthogo-
nality of a least-squares residual to phenotype alone does not establish that condition. A nonsingular P permits a
descriptive gradient from the phenotypic differential; it does not identify inheritance. Robertson’s discussion of genetic
and phenotypic regressions motivates this distinction (Robertson, 1966). The Gaussian settings below supply suﬀicient
assumptions for exact single-generation responses rather than treating the breeder equation as a universal closure.
33

## Page 35

The regression normal equations use the same census and trait coordinates for the phenotypic differential and covariance.
With nonsingular phenotypic covariance the gradient is unique. Slopes that differ by a null-variance contrast give the
same fitted relative fitness. Given G and the stated response closure, the product of G and 𝜷is invariant to the choice
of least-squares solution when P is singular. Because P is the sum of the positive-semidefinite matrices G and E, a trait
contrast with zero phenotypic variance also has zero additive genetic variance, so G maps it to zero. Every solution
of the normal equations therefore gives the same product of G and 𝜷; only the gradient itself then needs a convention,
such as the minimum-norm Moore–Penrose solution. This is uniqueness of the product for a supplied G. Phenotype
and fitness data alone need not identify G, the residual covariance, or transmission bias. Unmeasured causes of fitness
can compromise a breeder-equation prediction in observational data, and the additive covariance between trait and
relative fitness supplies a direct comparison with the response inferred from the phenotypic regression (Morrissey et al.,
2010). For genetic response, a suﬀicient condition is that the conditional mean of breeding value given phenotype is
linear, with slope given by additive covariance times the Moore–Penrose pseudoinverse of phenotypic covariance on
the occupied trait subspace, which is the ordinary inverse in the nonsingular case. The conditional mean of relative
fitness given phenotype and breeding value must also depend only on phenotype. Iterated expectation then gives the
additive-covariance response in equation (18). The independent Gaussian genetic and environmental components below
supply the linear conditional mean. The chosen fitness functions depend on expressed phenotype, supplying the other
condition.
This distinction also sets the measurement design. Longitudinal phenotype and reproductive records estimate within-
generation associations. Breeding-value information and a transmission model are needed to predict inherited response
(Lande and Arnold, 1983). If nutrition or another environmental cause affects the trait and reproduction, a phenotypic
gradient can mix that common cause with selection (Rausher, 1992). In the Gaussian benchmarks the genetic and
environmental components are generated separately and the fitness law is known. In a measured population, joint
modeling of phenotype and reproductive output with a justified pedigree, genomic or breeding design can estimate their
additive genetic covariance while accounting for shared environmental effects (Morrissey et al., 2012).
2.5.2
A reaction norm as a joint inherited trait
Treat the same trait measured under 2 specified environments as 2 coordinates of a breeding value, with the additive
covariance measured across those environments (Via and Lande, 1985). Define the census and the habitat contribu-
tions before estimating a gradient. Equal quotas from habitats and pooling by realized output give different relative
fitness whenever habitat productivity differs. The joint gradient is defined under the chosen reproductive pooling rule.
Expression in an environment can evolve through its genetic covariance with expression in another.
Under unbiased mean transmission, suppose the residual from projecting relative fitness onto the joint phenotype is
uncorrelated with breeding value.
Then the single-generation response is the multivariate breeder relation on the
reaction-norm coordinates. Any contrast in the null space of the additive covariance has zero inherited response under
that closure.
Δaenv = Genv𝜷env,
Genvc = 0
⟹
cTΔaenv = 0.
(21)
The covariance concerns inherited values of the paired coordinates for the same genetic carrier. Estimating it from a
split-family design requires related individuals allocated across environments, plus a sampling and environmental model
appropriate to that pedigree.
Repeated measurements on the same individual can identify its cue response within
the range observed. Assigning that variation to a transmitted parameter also requires relatedness or parent–offspring
data. For a controller test, score candidate policy models on held-out cue schedules before evaluating their predicted
reproductive consequences across environments. A pedigree-based mixed model gives a practical route to estimating such
covariances in natural populations (Wilson et al., 2010). Uncertainty in the estimated covariance should be propagated
to the predicted response.
34

## Page 36

2.5.3
Gaussian stabilizing selection on flowering time
The flowering-time setting describes flowering date in days. An additive normal breeding value and an independent
normal environmental deviation yield a normally distributed phenotype. Reproduction favors an explicitly supplied
optimum through a Gaussian weight. Unbiased inheritance identifies offspring mean breeding value with that of the
selected parents, and the next environmental contribution retains its original mean.
𝑤(𝑦) = exp[−(𝑦−𝜃)2
2𝜔2
] ,
𝑦∼𝒩(𝜇, 𝑉𝑃),
𝛽=
𝜃−𝜇
𝑉𝑃+ 𝜔2 ,
𝑆= 𝑉𝑃𝛽,
𝑅breed = 𝑉𝐴𝛽= ℎ2𝑆,
ℎ2 = 𝑉𝐴/𝑉𝑃.
(22)
The configured mean and optimum are 20 and 16 days; phenotypic variance is 9 days squared, narrow-sense heritability
is 0.4, and squared selection width is 16 days squared. Completing the Gaussian square gives the population gradient
in Equation (22). Evaluating the slope of log fitness only at the original mean would omit phenotypic variance from its
denominator and gives a different response under appreciable selection.
Etterson and Shaw’s study of genetic constraints under projected climate conditions provides biological context for
why genetic covariance matters (Etterson and Shaw, 2001). Franks and colleagues’ resurrection comparison supplies a
flowering-time setting in which evolutionary change can be investigated (Franks et al., 2007). These studies motivate
candidate measurements, not the numerical values above. The benchmark is a single generation with fixed supplied
covariance; it does not extrapolate unchanged variance through selection, recombination, or a moving climate optimum.
2.5.4
Correlated foraging and reproductive allocation
The correlated-trait setting uses standardized foraging-investment and reproductive-allocation traits. Additive breeding
values and environmental deviations are independent multivariate normal vectors, with separately supplied positive-
semidefinite covariance matrices. Exponential directional reproductive weighting tilts the joint normal distribution. Its
mean shift can therefore be computed exactly:
𝑤(z) = exp(𝜷⊤z),
S = P𝜷,
Δa = G𝜷.
(23)
The supplied gradient is foraging investment 0.3 and reproductive allocation 0 per standardized trait unit. An off-
diagonal genetic covariance changes the response of a trait even when its own direct gradient is zero.
A diagonal-
genetic-covariance comparison preserves the marginal genetic variances and the applied gradient while removing genetic
correlation. Lande’s life-history analysis provides context for studying reproductive allocation through genetic covariance
(Lande, 1982). The synthetic matrix is a model assumption, not an estimate of a species or a consequence of an EFE
objective.
This normal exponential-tilt construction is distinct from a globally linear positive fitness function. Normal phenotypes
have unbounded support, so an arbitrary nonconstant linear fitness rule would become negative somewhere. The positive
exponential model avoids that inconsistency and supplies an exact response under the stated distributional assumptions.
2.5.5
Finite cohorts, paired covariance interventions, weight diagnostics, and display rule
The quantitative-trait studies draw breeding values and independent environmental deviations for every parent. A finite
cohort’s normalized reproductive weights select parents with replacement; offspring copy the selected parent’s breeding
value and receive a fresh independent environmental deviation. This explicit transmission experiment is clonal at the
breeding-value level. It demonstrates unbiased mean transmission without asserting a diploid meiosis, recombination
model, or preservation of genetic variance over repeated generations. The Gaussian formulas remain infinite-population
single-generation references; self-normalized finite-cohort weighting can differ from those references.
Full-covariance and diagonal-control trait arms share standard-normal draws, offspring-selection uniforms, and fresh
environmental deviations within replicate. Their difference therefore has a declared paired sampling design.
Reciprocal sums of squared parental reproductive probabilities diagnose weight concentration.
35

## Page 37

The individual-level flowering and breeding-value views use the first predeclared replicate, rather than selecting an
especially clear realization or pooling individuals across independent populations.
Complete ensemble settings and
summaries are retained in Supplemental material: Replicated biological populations and ecological contrasts.
These constructions define which part of the response is inherited and which environmental component is regenerated.
A biological extension would need pedigree, genomic, breeding, or equivalent transmission information together with
environmental measurements. An association between an inference parameter and reproduction could motivate such
measurements, but would not by itself establish additive inheritance or justify carrying a fixed covariance through
successive generations.
2.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments
The growth comparison fixes the reproductive census and the source of randomness before choosing a strategy. Episode-
level arithmetic offspring and geometric lineage summaries answer different questions. The switching application adds
inherited expressed phenotype and a common environmental history to the cue-conditioned controller; the environment
remains external to individual actions. Its finite-horizon abundance target is specified directly rather than identified
with a universal or asymptotic fitness objective. The heading names the classical growth tradition being compared; the
computed score is expected log total abundance per generation over a window of 8 generations, not a long-run growth
exponent.
2.6.1
Offspring distributions, reproductive costs and expected log growth
The offspring multiplier 𝑅and action cost 𝑘are externally specified. The world, rather than the agent’s belief, determines
the distribution of realized episode events. We enumerate those events to obtain expected log growth ℓ𝑔and assign an
exponentiated reproductive weight:
ℓ𝑔=
∑
𝑠,𝑜,𝑎,𝑠′
𝜌(𝑠)𝐴∗(𝑜∣𝑠)𝜋𝑔(𝑎∣𝑜)𝐵∗(𝑠′ ∣𝑠, 𝑎)[log 𝑅(𝑠′, 𝑎) −𝑘(𝑎)],
𝑤𝑔= exp(ℓ𝑔).
(24)
Exponentiating expected log offspring is the stipulated evolutionary bridge. It is not the expectation of an offspring
multiplier, and no equivalence between those quantities is assumed. The resulting growth contrast is deterministic
conditional on the configured model and needs no Monte Carlo interval.
The same enumerated cue-action episode law also defines realized log offspring 𝑈, a geometric weight 𝑤geom
𝑔
, and an
arithmetic weight 𝑤arith
𝑔
:
𝑈= log 𝑅(𝑠′, 𝑎) −𝑘(𝑎),
𝑤geom
𝑔
= exp(𝔼[𝑈]),
𝑤arith
𝑔
= 𝔼[exp(𝑈)],
log 𝑤arith
𝑔
−log 𝑤geom
𝑔
≥0.
(25)
The nonnegative difference between their logarithms is the Jensen gap. These summaries use the physical event law
and the same cost-adjusted multipliers. A constant multiplier gives equality; variation can separate the summaries and
reverse the ordering of types. These are alternative stipulated reproductive maps, not interchangeable estimands.
A positive IID multiplicative lineage model with integrable log increments supports an almost-sure time-average log-
growth interpretation. Kelly’s capital-growth analysis supplies a related mathematical example under its betting as-
sumptions (Kelly, 1956). Independently sampled offspring within a generation require a different accounting of relative
reproductive success; Gillespie’s diffusion analysis identifies population-size and offspring-variance effects under its stated
assumptions (Gillespie, 1974). The variance of episode log offspring reported here is not itself a derived correction for
within-generation offspring variance. Likewise, normalizing expected offspring does not generally equal taking the ex-
pectation of a normalized realized offspring vector. Neither summary establishes an organismal fitness law without a
reproductive mechanism.
For a positive single-episode multiplier with finite arithmetic mean and integrable logarithm, concavity orders its geo-
metric and arithmetic means. Equality holds when the multiplier is constant almost surely.
36

## Page 38

exp(𝔼[log 𝑅]) ≤𝔼[𝑅].
(26)
This comparison concerns a single strategy under a single episode law. It leaves the ranking of competing strategies
open. The stochastic-population distinction between mean size and multiplicative growth provides a biological prece-
dent (Lewontin and Cohen, 1969). Shared environmental histories and the inheritance of phenotype composition then
determine which episode multipliers actually compound.
2.6.2
Fixed-behavior payoff interventions
The reproductive sensitivity surface instead fixes the world and each controller’s episode probabilities, changing only
the realized log multiplier:
𝑈𝜏,𝜅= 𝑈+ 𝜏(2 1𝑠′=1 −1) −𝜅1𝑎=0.
(27)
The state tilt spans the configured positive and negative magnitude 2.0 over 21 settings. The additional action cost
follows the configured cost grid. Each surface compares EFE with preference-only control for the matched sensory model
under the indicated reproductive summary. The controllers use the same world and payoff transformation. They do
not anticipate the imposed payoff changes by adapting their preference law, so this is a conditional ecological sensitivity
analysis rather than an optimal adaptation experiment.
2.6.3
Cue-driven switching and abundance transitions
The new application connects explicit cue-conditioned inference to classical questions about diversified phenotypes and
variable environments (Cohen, 1966) (Levins, 1962) (Kussell and Leibler, 2005). Its demographic object is expected
phenotype abundance conditional on a common environmental history. It is a finite-horizon large-cohort construction,
distinct from the earlier fixed-size Wright-Fisher and resource-count models. It does not simulate integer demographic
loss, population regulation, or a physical organism. Variation generation, developmental response, and transmission
can each be represented as a distinct stochastic process in a fluctuating environment (Rivoire and Leibler, 2014). The
binary construction here fixes transmission of the expressed phenotype and resets the controller’s prior at each lifetime.
The controller infers whether its inherited phenotype matches the current environment from a binary noisy cue. It
can retain or switch its phenotype. Its likelihood, initial belief, state transitions, and preferences stay fixed across the
comparisons. Retaining preserves the match or mismatch and switching reverses it. The external environment follows
its own law. We vary how strongly a policy favors higher-scoring actions while holding their scores fixed.
The physical environment is a stationary binary Markov chain. World cue reliability, environmental persistence, and
switching cost define the configured regimes. The authored likelihood remains fixed across them, so changed world
reliability is a declared model/world mismatch. Each lifetime resets the agent’s mismatch prior to the authored uniform
law. Even agreement between the authored and world likelihoods does not supply the history- and phenotype-conditional
prior that would be required for a general optimality claim.
Private cues and action randomization are averaged within the large cohort. The physical offspring matrix combines
that allocation with independently supplied positive reproductive factors and an action cost:
M𝑒(ℎ′
sw, ℎsw) = 𝑅sw(𝑒, ℎ′
sw) ∑
𝑜
𝑃∗(𝑜∣𝑒, ℎsw)
× ∑
𝑎
𝜋𝑔(𝑎∣𝑜)1{ℎ′
sw = ℎsw ⊕𝑎}𝑒−𝑐sw𝑎,
𝒏sw
𝑡+1 = M𝑒𝑡𝒏sw
𝑡.
(28)
The matrix is a reproductive abundance map, not a stochastic transition kernel: its column sums encode expected output.
Offspring inherit the expressed phenotype. The next environmental state is drawn from its external Markov law, which
is unaffected by individual switching. Initial phenotype abundances are equal; the complete grids and offspring factors
appear in the source-generated supplemental configuration.
37

## Page 39

2.6.4
Exact environmental histories and paired synthetic sampling
For the declared horizon, all binary environment histories are enumerated with their Markov probabilities. Conditional
abundance propagation gives finite-horizon log total abundance per generation:
𝑔𝑇(𝒆sw) = 1
𝑇log 1T𝒏sw
𝑇
1T𝒏sw0
,
𝔼[𝑔𝑇] = ∑
𝒆sw
𝑃(𝑒0)
𝑇−1
∏
𝑡=1
𝑃(𝑒𝑡∣𝑒𝑡−1)𝑔𝑇(𝒆sw).
(29)
Write current abundance as total size times a normalized phenotype composition. Multiplying that composition by the
current offspring matrix and summing gives the abundance multiplier. Dividing the same product by the multiplier
gives the next composition. The finite-history log growth is the mean of the log multipliers along that history. This
factorization shows how inherited composition carries information about previous environments even though the indi-
vidual’s belief resets. An independent scalar recursion propagates unnormalized abundance and environmental branch
probabilities. Comparing it with the normalized composition calculation checks the enumeration of histories and the
accumulation of growth.
The configured design has 18 regimes, horizon 8, and 256 exact histories. The Monte Carlo experiment samples 512
independent environmental histories. Strategies share each history, making their within-regime growth contrasts paired.
Common uniforms also couple regime draws; a cross-regime uncertainty analysis would need to retain that design
explicitly. The replication unit is a complete environment history, not an organism within the conditional abundance
expectation. Monte Carlo standard errors quantify sampling of that finite-horizon estimand (Morris et al., 2019).
2.6.5
Cue-blind and preference-only controls for switching strategies
Comparators include the declared cue-blind switching-rate grid, its static inherited-mixture and always-switch endpoints,
policy precision controls, a preference-only ablation, and a cue-conditioned arithmetic-offspring rule. The latter uses a
uniform mismatch prior and the present cue, world reliability, offspring map, and cost. It has no environmental history
or population-composition information. Its posterior is the native conditioning of the authored GNN file models/sw
itching_comparator.md, which holds a symmetric cue likelihood for each world reliability and the reset prior; the
comparator’s posteriors come from 6 native posterior calls, separate from the 2 of the controller. The cue-blind arms
are mixtures of the file’s authored stay and switch habits at the switching rate of the study, and the rates, offspring
values and switching cost remain parameters of the study. The best grid values are offline finite-horizon benchmarks
over the declared candidates, not universal optima or learned policies.
Action-independent ambiguity and information gain make the native preference-only policy coincide with its EFE coun-
terpart in this symmetric model. That equality is an intended negative control, not an invented epistemic advantage.
Zero precision recovers blind equal switching; an uninformative world cue removes cue discrimination; neutral reproduc-
tion with zero cost conserves abundance. These limits expose the classical cases recovered by the GNN construction.
Additional controls connect the application directly to the new formal bridges: posterior versus normalized likelihood
selection, supported VFE attainment, policy versus exponential selection, the raw-score normalizer shift, and external-
output expectation through the agent action/state joint.
They are evaluated under the same authored model and
supported cue posterior. Their role differs from the physical growth comparison, which uses the independently specified
environment and offspring matrices.
The comparison therefore retains environmental randomness after averaging private cue and action draws within each
large cohort. It does not add finite-census demographic loss by implication. A measured application would need the
environmental schedule, phenotype switching and inheritance, and reproductive output at the matching census. Testing
sensing against diversification would then compare specified strategies under those measured conditions, rather than
transfer an advantage from a single synthetic regime.
38

## Page 40

2.6.6
A behavioral comparison of leaving rules on public patch-foraging records
The measured data are the freely moving mouse patch-foraging records of Webb and colleagues (Webb et al., 2025b),
deposited as a public data record (Webb et al., 2025a) with DOI 10.5281/zenodo.15104572 under the CC BY 4.0 license.
The committed table is an adaptation of that record: it segments the logged sessions into patches, applies the exclusions
below and adds derived columns. It is released under the same license with credit to the authors, who did not produce
or endorse it. The comparison is behavioral and tests a leaving rule only. It carries no information about inheritance,
reproduction or fitness, and the records were collected by others for a different purpose. The rules below are descriptive
hazard summaries fitted to leave decisions. The cue-dependent and belief-state rules are simple hazard models that map
recent reward history to a leave probability, and they are not the discrete controller used in the population studies.
Each session log is decoded by port label, and a patch is a single stay at a single port from nose-poke onset to final
withdrawal. The entry and leaving delays, the reward process and the track length are read from each session’s own
configuration. Reward events are the delivery pulses that fall inside a stay. They are pump deliveries after a lick, not
the hidden event times of the task, which the log does not record.
The extraction rules apply in a fixed order, and each patch or session is counted once under the first rule that removes
it. Of 520 listed sessions, the rules remove the following. Training sessions, which are not the reward-drip task, account
for 48 sessions. A recorded identity that conflicts with the file path removes 1 session and 35 patches. A session with no
detectable patches counts 1. A session whose diagnostics show a reward pulse outside every detected patch is removed
whole, which affects 1 session and 47 patches. The last patch of each session is dropped, 469 patches. A stay that
overlaps a gap in the recording longer than 0.1 s is dropped, 15 patches. Sessions with fewer than 20 patches are
dropped, 40 sessions and 524 patches. The table keeps 20437 of 21527 detected patches.
Residence outliers are flagged in the table and dropped by the analysis. For each animal, track and port environment,
the common logarithm of the reward-clock residence is pooled over all sessions, and a stay is flagged when it lies more
than 3 population standard deviations from that mean. The table flags 275 stays, 274 on the short side and 1 on the
long side, so in practice the rule removes short stays. The analysis uses sessions numbered 26 and above, the range
from which the authors analyze their sessions, and drops the flagged stays in that range, 264 of them. A session whose
unflagged patches number fewer than 10 would be dropped, which removes 0 sessions here. The analysis keeps 19258
patches in 402 sessions of 8 mice, with session numbers from 26 to 80 and between 47 and 53 sessions per mouse.
The authors report 385 sessions and 17877 patches in their Methods and 300 sessions and 14060 patches in their
Discussion. The full table holds 429 sessions and 20437 patches. For session numbers 26 and above it holds 402 sessions,
with 19522 patches when the flagged stays are kept and 19258 when they are dropped. The counts therefore differ
from the published ones. The known departures from the authors’ method are these. The reward-latency exclusion of
the original analysis is not applied, because the log does not record when a reward becomes available. The authors’
Methods give a minimum of 20 patches per session. Here the minimum is applied after the last-patch and recording-gap
removals and without the latency filter. The authors do not describe the removal of the last patch of each session.
That removal, the recording-gap rule and the rule on reward pulses outside patches are our own. Earlier sessions with
a different reservoir threshold stay in the table but outside the primary range. Entry and grace comparisons carry a
tolerance of 2 samples, which decides 20 entry decisions and 13 grace decisions in the table. Raw recordings stay outside
the repository, and the derived table carries a provenance file that binds it by digest.
Each stay is cut into bins of 0.5 s, and every bin is a single decision: the animal stays through the bin or leaves in it,
and the last bin of a stay is the leave. Features at a bin use only rewards delivered before the bin starts, on the reward
clock that begins after the entry delay. Counting the current bin would give a leave bin, which the exit cuts short, less
observation time than a stay bin and would favor reward-dependent rules. The pooled decisions number 383026, and a
fraction 0.0503 of them are leaves.
Leaving a patch is the decision addressed by the marginal value theorem (Charnov, 1976), which predicts that a forager
maximizing its long-run intake rate leaves when the instantaneous intake rate in the patch falls to the average rate of
the environment. None of the rules below imposes that threshold or receives the environment’s average rate, so the
comparison does not test the theorem. 5 rules map those features to a leave probability through a logistic hazard. The
constant hazard rule uses a single constant. The elapsed time rule adds the time elapsed since entry. The time since
last reward rule uses elapsed time and the time since the last reward. The recent reward cue rule uses whether a reward
arrived in each of the 2 preceding bins. The belief-state reward rate rule keeps a belief over the initial reward rate of
the patch, under reward events whose rate decays exponentially in time. The belief is a categorical model authored as
39

## Page 41

a GNN file, models/foraging_belief.md. Its hidden state is the initial rate on a geometric grid of 96 levels from 0.0001
to 50 events per second, and its prior is the Gamma prior of shape 1 and prior exposure 1 s discretized onto that grid.
Its emission is the Poisson reward-count class of a single bin of 0.5 s, with 8 classes of which the last is an overflow class
that a recorded bin would be refused for reaching. Its transition is the identity, because the initial rate is fixed inside
a patch. The rule passes the decayed posterior mean of the rate through the hazard with an offset and a slope, and it
fits the decay time constant for each animal. A single parameter vector is fitted per animal across all of that animal’s
environments, and no rule receives the environment’s parameters, the track length or the travel time.
The belief-state rule is a misspecified stand-in and not the authors’ model. Delivered rewards are not Poisson events:
they follow a thinned hidden process, and a delivery requires the animal to be licking, so the delivered sequence depends
on the animal’s own behavior. The exposure ignores the time the pump spends delivering. The slope of the belief-state
rule is constrained to be nonnegative, while the slopes of the elapsed-time, time-since-reward and cue rules have free
sign, so the rules do not share a single constraint set.
The belief is a discretized categorical model of a Gamma–Poisson posterior, authored in models/foraging_belief.m
d, and equals it only up to the grid. Against the continuous posterior in closed form, the decayed current-rate estimate
differs by at most 2.44 × 10−7 events per second, and by at most 4.41 × 10−6 in relative terms, over every distinct
decision of the table at the lower and upper bounds of the decay time constant (0.25 s and 500 s), at the declared starts
and at the constant fitted to each animal on all of its decisions. The held-out scores come from fold fits, whose logits
the continuous reference analysis bounds directly. The largest decision-weighted median relative difference over those
constants is 3.34 × 10−15, and at the fitted parameters the largest shift of a logit is 5.57 × 10−7. The authored grid
refuses any decision whose decayed posterior mass on the top level exceeds 1 × 10−6, since the grid would then truncate
the estimate, and the same limit applies to every grid of the size analysis. The study also refuses a table in which a
recorded bin reaches the overflow class, and the busiest recorded bin holds 3 rewards.
The fitted decay constant rescales the exposure of each bin, so no fixed table can carry it. The authored emission is for
the reference exposure of a single bin width. A bin of another exposure takes the Poisson emission of the same levels
at that exposure, and the study recovers the levels from the extracted emission and checks that the reference exposure
returns the authored table. Because the transition is the identity, conditioning on every bin telescopes to a posterior
proportional to the prior times the rate raised to the reward count times the exponential of minus the rate times the
exposure. The reported fits evaluate this form on the extracted tables with analytic gradients, and the study measured
0 native GNN posterior calls on the model. The native GNN posterior runs separately, in the dedicated model audit.
It conditions bin by bin along 25 seeded recorded stays in each of the 8 animals, 200 stays and 3971 native conditioning
calls, at the decay constants 0.25, 2, 8, 30 and 500 s, and each belief must agree with the closed form to 1 × 10−10.
Parameters maximize a penalized likelihood with a ridge penalty of weight 1 on slopes only, which for the belief-state
rule is the precision slope after division by the precision scale of 10, using a quasi-Newton optimizer with analytic
gradients. The belief-state rule starts from decay constants of 2, 8 and 30 s and keeps the best converged fit, and every
other rule starts from the fit of a rule it contains. Only converged fits are used. If none converges, 6 further seeded
starts run, and a failure after that raises an error. A belief-state fit is counted as at a bound when a parameter reaches
its optimizer bound. The constant, elapsed-time, time-since-reward and cue rules have no optimizer bounds, and a fit
of those counts as at a bound only when a parameter magnitude reaches 25. At-bound and retried fits are counted in
every stage, including the belief-rule analyses and the recovery refits, and they stay in model selection.
Held-out scores use a within-animal design and an across-animal design. The within-animal design assigns whole sessions
to 5 folds for each animal, so a session never serves as training data and as test data in the same fold. The across-animal
design holds out a single animal and fits pooled parameters to the others. The score is the mean negative log probability
of the recorded decisions, computed from a clipped logit so that clipping does not change the side of a forecast, and the
Brier score is reported beside it. The standard error of a loss difference is a ratio estimator clustered by session and
paired against the best rule, so it is zero for the best rule by construction. It treats sessions as independent although
they are nested in 8 animals, and it ignores the variance of the fitted parameters. A rule counts as separated from the
best when its excess exceeds 2 of these paired standard errors, which is a descriptive label and not a test. The primary
robustness evidence is at the level of animals: for each rule, the number of animals in which the best rule has lower
loss, the number of ties, the exact sign test over animals with a nondirectional alternative and a paired standard error
clustered by animal. With 8 animals the smallest attainable sign-test p is 0.0078. Calibration pools decisions into 9
bins of predicted probability, and the calibration error is the decision-weighted mean absolute gap between predicted
and observed leave rates.
40

## Page 42

The 6 sensitivity analyses, 4 changes of design and 2 reference computations for the discretization, refit and rescore
every rule in the within-animal design, except that the prior grid, the grids of other sizes and the continuous reference
refit only the belief-state rule. The first keeps the flagged residence outliers. Another includes the sessions before the
primary range, the earliest of which is numbered 22. A third replaces the folds by forward chaining: the sessions of each
animal, in order of session number, are cut into 5 contiguous blocks, and each block after the first is predicted from the
earlier ones. The fourth refits the belief-state rule over a grid of prior shapes 0.5, 1 and 2 and prior exposures 0.5, 1 and
2 s, with the other rules unchanged. For a cell, the discretized prior replaces the authored prior and the extracted levels,
emission and transition stay as authored. The fifth refits it on grids of 48, 192 and 384 levels, which shows whether the
number of levels matters. The generator that a test equates with the authored file renders each grid. The rendered file
is read through the same strict extraction and the same table checks as the authored one and is then discarded, so these
grids are not committed files. A grid too coarse to normalize its prior is refused. The last replaces the discretized belief
by the continuous Gamma posterior in closed form. It is a reference computation that measures what the discretization
changes, and it is not inference through the GNN model. The primary session range, the dropping of flagged outliers
and this grid were adopted after an initial run on all sessions, so they were chosen after seeing results. The original
design, with all sessions and the outliers kept, is not itself one of these analyses. Its changes appear separately as the
analysis that includes early sessions and the analysis that keeps the outliers.
Recovery simulates stays from each fitted rule for each animal on that animal’s recorded rewards, with 8 replicates, refits
all rules to the simulated decisions and records which rule scores best on held-out sessions. It is therefore conditional
on the recorded rewards, the recorded exits and the parameters fitted to the recorded decisions. A simulated stay
that outlasts its recorded stay is censored at the last recorded bin, contributing stay decisions only and no invented
rewards, and ties go to the earlier rule in the order listed. A simulated-median check simulates 8 stays per patch from
cross-fitted point estimates, so parameter uncertainty is not propagated. It continues 60 s past the recording with no
further rewards and compares the simulated median stay in each environment with the observed one. A variant that
stops at the recorded bin is also computed. The recovery simulation also runs the belief-state rule on the authored grid,
so its simulated stays and its refits use the discretized belief and not the continuous posterior, and the recovery counts
depend on that grid. The random seed is 62041.
2.7
Generative filtering, precision learning, and synaptic adaptation
Filtering estimates the current hidden state at fixed parameter values. Learning updates the parameters or structure
used to interpret later observations. This distinction lets us connect classical suﬀicient-statistic updates, inference over
latent phases, and changes in synaptic contacts without treating them as a single operation.
2.7.1
Inference and action scores with independent finite checks
The generative controllers use Generalized Notation Notation to evaluate categorical posteriors and action scores (Fried-
man, 2026c). The information-sensitive score combines expected log preference with expected information gain. The
preference-only comparison holds the predictive law fixed and removes the information term.
Contingent planning
conditions on each prospective observation, and the sequence model conditions on Gaussian emission likelihoods.
Independent finite calculations check the posterior and policy laws. The prior and the report likelihood of the identity
checks on selection, variational free energy and the evidence bound are read from the authored GNN file models/b
ayes_reference.md. The checks compare the experiment with closed-form Bayes on exactly those tables, and the
dedicated model audit conditions the same tables natively. The closed form remains the comparator because the native
posterior differs from it at rounding level, which an exact identity check should not absorb. The population selection,
demographic, regression, and learning calculations then test what follows from the separately specified biological and
observation models. The reproduction supplement records how these roles were checked.
2.7.2
Finite hidden-phase filter with precision adaptation
The variational synthesis illustrates fast dynamics, precision adaptation, and slower structural selection (Friston et al.,
2023), building on a dendritic model of development (Kiebel and Friston, 2011). Our finite model links presynaptic
pools and postsynaptic segments through Gaussian observations of a hidden phase. A contact layout specifies which
pools each segment observes, phase angles specify preferred activity, and a prior gives the initial phase probabilities.
41

## Page 43

Expected sensor means encode the segment’s preferred phase. Physical contacts determine which presynaptic waveform
actually generates each noisy observation. A cyclic transition predicts the next phase, and Gaussian emission likelihoods
update those predictions:
log 𝑝(y𝑡∣𝑘𝑡= 𝑘, 𝜆𝑗) = −1
2 ∑
𝑗
[log(2𝜋) −log 𝜆𝑗+ 𝜆𝑗(𝑦𝑗𝑡−𝑚𝑗𝑘)2] ,
𝑞𝑡(𝑘) =
𝑑𝑡(𝑘)𝑝(y𝑡∣𝑘, 𝜆𝑗)
∑𝑟𝑑𝑡(𝑟)𝑝(y𝑡∣𝑟, 𝜆𝑗),
ℓpred = ∑
𝑡
log ∑
𝑘
𝑑𝑡(𝑘)𝑝(y𝑡∣𝑘, 𝜆𝑗).
(30)
The sequential score integrates over phase uncertainty at fixed parameter values. Precision adaptation uses Gamma
suﬀicient statistics from posterior-weighted residuals; treating those residuals as observed is an explicit parameter-
learning approximation. To compare high and low precision, we condition on a residual score under each hypothesis.
Its estimand differs from analytic Bayesian model reduction with a shared likelihood and changed priors (Friston et al.,
2018). The precision hypotheses, the screen prior and the initial Gamma shape and rate are read from the authored
GNN file models/synaptic_precision.md, extracted through the pinned extractor under strict validation and bound
to its bytes, and the study refuses a configuration that disagrees with the file. The screening posterior is the native
conditioning of that prior on the residual evidence. The Gamma update that follows is algebra on the file’s initial
values, not an inference of the file. Low-screened contacts are relocated uniformly. No monotonic evidence improvement
is enforced.
2.7.3
Paired adaptive and fixed-contact design with a conditional held-out score
The predeclared design uses 5 presynaptic pools and the same number of ordered postsynaptic segments, with 4 contacts
per segment. The expected layout assigns a single segment to each pool, so contacts per pool and contacts per segment
coincide and the contact array has a single entry for each slot. The design also uses 64 structural cycles, 120 samples
per lifetime, 2 physical waves, and 4 independent paired replicates. Adaptive and fixed-contact arms share latent waves
and noise streams within replicate. Held-out observations have independent noise and are scored with frozen fitted
parameters; each arm retains its own physical contacts.
Thus the paired contrast measures a complete structural-
learning intervention under the declared physical model.
A time-shuffled endpoint diagnoses sequence dependence.
Contact alignment maximizes over cyclic phase shifts and is never used as the selection objective. Monte Carlo standard
errors describe paired replicate variability conditional on this synthetic setting.
The predictive comparison conditions on the adapted parameters and the contact arrangement that generates each arm’s
observations. It is therefore an intervention on the complete observation-and-learning process. It does not integrate out
parameter uncertainty or establish a marginal evidence ranking for a common biological dataset. Empirical application
would require measured signals, contact or analogous structural variables, and a held-out design that separates state
inference from intervention-induced changes in what is observed.
2.7.4
Crossed design for contact relocation and precision learning
The paired comparison leaves 2 interventions entangled, because the adaptive arm relocates contacts and learns precision.
A crossed design separates them. Contacts are either fixed or relocated, and precision is either held at its prior mean
or adapted by the Gamma residual update, giving 4 arms. All 4 share the initial contact layout, the training noise, the
held-out noise and the relocation proposals within each replicate, drawn in the same order as the paired study. The
arm that fixes contacts and adapts precision therefore reproduces the paired fixed arm, and the arm that relocates and
adapts reproduces the paired adaptive arm.
Each arm is scored in 2 ways at the final cycle. The own-sensor score is the held-out conditional log density of the
observations that the arm’s own contacts produce. Because relocation changes which presynaptic waveform each sensor
reads, arms with different contacts are scored on different observation sets, and a higher own-sensor score can reflect
easier-to-predict sensing as well as better inference. The common target removes that difference. It sums, over held-out
samples, the log posterior probability that the arm’s filter assigns to the true latent phase, defined as the pool whose
angle is nearest the wave position and fixed by the wave rather than by any arm’s sensors. Each effect is a paired
42

## Page 44

contrast across replicates: the main effect of relocation averages the relocated-minus-fixed difference over the precision
conditions, the main effect of adaptation averages the adapted-minus-fixed difference over the contact conditions, and
the interaction is the difference between the relocation effects under adapted and fixed precision.
2.7.5
Observation-contingent planning and labeled-state learning
Supplemental material:
Planning and learning definitions specifies the observation-contingent recursion and exact
observed-state Dirichlet model. These extensions examine horizon dependence and prequential learning. Neither re-
places the inherited controller in the population trajectories. The labeled-state study supplies stronger information than
an unobserved-state biological process, and learning is not inherited here.
A matched continuation control advances the same predictive belief without reading future observations.
The
observation-contingent recursion instead updates on each positive-probability future cue and uses its policy-weighted
continuation value. The protocols keep the authored transition, emission, preference, precision and discount fixed, and
execute native GNN action scores. Only the contingent protocol executes future posterior updates. This distinguishes
access to future information from changing a physical channel or assuming a hard-minimum control rule.
At a
single-step horizon or zero discount the protocols coincide. Independent enumeration of every configured horizon checks
their values and actual native operation records; the protocol comparison is retained in the planning arrays and table.
2.8
Moran dynamics, renormalization, and the limits of coarse prediction
The classical dynamical object is a finite conservative continuous-time generator with a declared event clock. Reduction
chooses retained variables and a lift for unresolved state, then asks whether the resulting law predicts the aggregated
fine process. The FEP-oriented use of a coarser state description therefore inherits a dynamical closure obligation. A
preserved stationary law, a contracted divergence, or a plausible scale diagram alone does not provide that closure.
2.8.1
Partitions, information aggregation and the generator closure condition
The variational synthesis uses grouping and reduction as distinct operations. Its grouping step identifies interacting
particles from sparse coupling, while reduction retains descriptors associated with their slower dynamics. The alternating
construction in the published account is represented schematically by:
X(𝑖) 𝔊𝑖
−→Π(𝑖) ℜ𝑖
−→X(𝑖+1)
𝔊𝑖+1
−−−→Π(𝑖+1)
ℜ𝑖+1
−−−→⋯
(31)
This diagram summarizes the source’s grouping and reduction sequence across scales. In the source, slow coordinates
alone do not identify a particle: the grouping and particular-partition assumptions do additional work (Friston et al.,
2023). Our finite analogue fixes the partition explicitly, supplies transformed conservative dynamics and a clock, and
tests predictive closure. It therefore isolates a tractable part of a multiscale program without claiming to recover emergent
Markov blankets, a path-space fitness functional, or the source’s genotype-to-phenotypic-path likelihood identification.
The source’s subsequent evolutionary and variational lemmas require further hypotheses. In particular, identifying a
genotype’s likelihood with a phenotypic path probability is an assumption about the evolutionary steady-state construc-
tion; it is not supplied by a generator reduction. The equation-consistent variational statement bounds negative log
evidence, with negative variational free energy furnishing a lower bound on log evidence. Our finite posterior identities
elsewhere in the manuscript do not establish the source’s classical autonomous least-action dynamics (Friston et al.,
2023).
A stochastic coarse-graining map 𝑇contracts ordinary Kullback–Leibler divergence but does not generally commute
with selection:
𝐷KL(𝑇𝑝‖𝑇𝑞) ≤𝐷KL(𝑝‖𝑞),
𝑇Sel(𝑝, 𝑤) ≠Sel(𝑇𝑝,̃ 𝑤)
in general.
(32)
For a deterministic partition, selection commutes with aggregation when reproductive weights are constant within each
group. Transmission also commutes with aggregation if all fine ancestors in each ancestral group assign the same total
probability to each descendant group. This is the finite block-transition condition applied to the transmission kernel
(Buchholz, 1994). Aggregation is therefore tested for information loss and for failures of predictive closure. A finite
43

## Page 45

pushforward is not a derivation of a renormalization group. Likewise, an integral along a specified trajectory differs from
an expectation over a probability law on paths; no stochastic action or stationary density is inferred from the discrete
construction.
To implement an actual dynamical reduction, we transform a continuous-time Markov generator, its state space, cou-
plings, and clock. This supplies a solvable finite analogue of scale elimination rather than a claim to implement the
variational synthesis’s entire particular-partition construction. Renormalization requires explicit transformed dynamics
(Wilson, 1983); projecting plotted coordinates alone cannot establish it.
The fine law uses a column-conservative generator 𝑄. A declared partition supplies aggregation 𝐶RG and a stationary
conditional lift 𝐿RG from the positive stationary law 𝑝∗:
𝑑𝑝
𝑑𝑡= 𝑄𝑝,
𝐿RG𝑖𝑎= 𝑝∗𝑖𝐶RG𝑎𝑖
(𝐶RG𝑝∗)𝑎
,
𝐶RG𝐿RG = 𝐼,
𝑄′ = 𝑎RG𝐶RG𝑄𝐿RG,
𝜏RG = 𝑡/𝑎RG.
(33)
The reduced matrix is a valid generator, but validity and stationary agreement do not establish predictive closure.
Kemeny and Snell characterize a finite Markov quotient that works for every starting law by the equality of transition
sums into each destination block (Kemeny and Snell, 1976). Buchholz distinguishes the quantities preserved by related
forms of exact aggregation (Buchholz, 1994). Here we state and test the generator condition directly. Strong lumpability
characterizes exact propagation by this reduced generator for every fine initial law and all times. The intertwining implies
the propagator identity by the matrix exponential series. Conversely, differentiating that identity at time zero on each
pure fine state gives the generator intertwining.
𝑎RG𝐶RG𝑄= 𝑄′𝐶RG ⟹𝐶RG𝑒𝑎RG𝑄𝜏RG = 𝑒𝑄′𝜏RG𝐶RG.
(34)
2.8.2
Nested state reductions on a common physical clock
For nested deterministic partitions, each stationary conditional lift is defined from the stationary law at its own scale.
Their composition equals the direct stationary conditional lift to the finest scale. The reduced generators, aggregation
maps, lifts and time dilations therefore compose algebraically:
𝐶tot = 𝐶RG
(2)𝐶RG
(1),
𝐿tot = 𝐿RG
(1)𝐿RG
(2),
𝑎tot = 𝑎RG
(2)𝑎RG
(1),
𝑄(2) = 𝑎RG
(2)𝐶RG
(2)(𝑎RG
(1)𝐶RG
(1)𝑄(0)𝐿RG
(1))𝐿RG
(2) = 𝑎tot𝐶tot𝑄(0)𝐿tot,
{
𝑎RG
(1)𝐶RG
(1)𝑄(0) = 𝑄(1)𝐶RG
(1),
𝑎RG
(2)𝐶RG
(2)𝑄(1) = 𝑄(2)𝐶RG
(2) ⟹𝑎tot𝐶tot𝑄(0) = 𝑄(2)𝐶tot.
(35)
The first reduced generator is the inner parenthesized transformation in Equation (35). Its algebraic composition does
not require lumpability. The displayed intertwining hypotheses are additional conditions that make successive coarse
predictions exact for every fine initial law. The product time dilation fixes the common physical clock; comparing
generators at unaligned clocks would obscure the claimed recovery. This hierarchy is an explicitly constructed renor-
malization map, without a claim that its examples establish a critical fixed point or universality class (Wilson, 1983)
(Polchinski, 1984).
The independent-coordinate benchmark eliminates fast coordinates in successive reductions, checks composition of
generators, aggregations and conditional lifts, and verifies the rescaled slow eigenvalue. A heterogeneous counterexample
violates lumpability. Eliminating the hidden components gives the following exact memory kernel, whose effect depends
on the generator and the initial-law class.
𝐺RG = 𝑎RG𝑄,
𝑅⟂= 𝐼−𝐿RG𝐶RG,
𝐾mem(𝑢) = 𝐶RG𝐺RG𝑒𝑢𝑅⟂𝐺RG𝑅⟂𝐺RG𝐿RG.
(36)
44

## Page 46

2.8.3
Moran birth–death count process and prediction protocol
The evolutionary application is a continuous-time Moran birth–death process with selection and symmetric offspring
mutation. Moran’s original work motivates reproduction by individual birth-death events rather than simultaneous
generational replacement (Moran, 1958). Our count generator supplies exact population dynamics before threshold
binning into lower and higher focal-type abundance. The focal type has relative fecundity equal to the exponential of
the selection coeﬀicient. At each event a parent is drawn with probability proportional to fecundity, the offspring takes
the other type with the symmetric mutation probability, and it replaces a uniformly chosen individual. The upward
rate from a focal count is therefore the probability that the offspring is focal multiplied by the number of nonfocal
individuals, and the downward rate is the complementary probability multiplied by the focal count. Replacements that
leave the count unchanged are omitted, so the total attempt rate equals the population size per unit time, and mutation
keeps the boundary counts nonabsorbing. The configured process has population size 12, selection coeﬀicient 0.3, and
mutation probability 0.03. Counts up to the integer midpoint of the population size form the lower bin and larger counts
form the upper bin. This differs from the discrete Wright–Fisher benchmark elsewhere in the manuscript. The coarse
generator is derived from stationary conditional rates, while its prediction errors compare the complete fine propagator
with the coarse propagator for every pure fine initial state. Positive evaluation times do not fit the generator. The local
event rates and time units are explicit model choices; matching a population size does not align the clocks of different
reproductive processes.
The fine count process is the reference mechanism for the Moran reduction. Prediction tests expose the initial-law
class and time interval on which a reduced description is useful. Retaining memory or unresolved initial-state forcing
is a model extension with its own objects, rather than a correction that can be inferred solely from a fitted stationary
distribution. Biological use would need event-rate and state measurements at the clock to which the reduced process is
compared.
2.8.4
Composed-lag defects across nested scales
A composed-lag prediction evolves the final lifted transition law, applied to a conditionally prepared final aggregate,
through successive lags on the common clock. Compare uninterrupted fine evolution with restarting the second lag from
the final conditional lift. The difference is the Chapman–Kolmogorov defect. Resolve the discarded fine-space directions
into the complement of the first projection and the further directions removed by the final projection:
𝑈tot(𝑢) = 𝑒𝑢𝑎tot𝑄,
𝐾2(𝑢) = 𝐶tot𝑈tot(𝑢)𝐿tot,
𝑃1 = 𝐿RG
(1)𝐶RG
(1),
𝑃2 = 𝐿tot𝐶tot,
ΔCK(𝑢, 𝑣) = 𝐾2(𝑢+ 𝑣) −𝐾2(𝑢)𝐾2(𝑣) = Δf(𝑢, 𝑣) + Δm(𝑢, 𝑣),
Δf(𝑢, 𝑣) = 𝐶tot𝑈tot(𝑢)(𝐼−𝑃1)𝑈tot(𝑣)𝐿tot,
Δm(𝑢, 𝑣) = 𝐶tot𝑈tot(𝑢)(𝑃1 −𝑃2)𝑈tot(𝑣)𝐿tot.
(37)
The nested projections commute and their product is the final projection.
The split inserts their complementary
directions at the boundary between lags. The first term measures what would be lost by resetting fine state to its
intermediate conditional lift at that boundary.
The second term measures the additional loss when resetting the
intermediate state to its final conditional lift. Equivalently, its middle projection can be expressed entirely in intermediate
coordinates, with the exact projected first propagator on either side and the lags converted to the first clock. Substituting
the exponential of the first reduced generator would require a separate closure assumption. This construction keeps the
signed matrices until their sum is formed. The maximum column total-variation norms of the separate matrices are
diagnostic magnitudes and need not sum to the norm of the direct defect.
First-level strong lumpability annihilates the fine hidden contribution, while direct final-level strong lumpability annihi-
lates the contributions independently, including when the intermediate law fails to close. The closure test for arbitrary
initial laws still uses the generator intertwining rather than the projected semigroup alone. The composed-lag test starts
from a final conditional lift; it measures effects of hidden composition created during the first lag rather than forcing
imposed by an unresolved initial preparation.
The executable comparison evaluates equal lags at the configured positive prediction times. The independent-coordinate
control has exact closure at each level. A coupled cube makes the slow flip rate depend on the discarded coordinates. A
third control makes only the middle flip rate depend on the fastest coordinate, which exposes intermediate failure while
45

## Page 47

the final slow coordinate still closes. The evolutionary example first divides each Moran threshold bin into contiguous
count intervals and then combines them back into the threshold bins. Direct fine propagation supplies the reference in
every case.
2.8.5
Memory kernel, initial forcing and resolvent transfer
For the scaled fine generator in Equation (36), the fine law is now evaluated at the physical time corresponding to the
coarse clock. The lift and aggregation define a projection. The retained law and unresolved component have the exact
block evolution:
𝑃RG = 𝐿RG𝐶RG,
𝑅⟂= 𝐼−𝑃RG,
𝑝c = 𝐶RG𝑝,
ℎu = 𝑅⟂𝑝,
𝐴RG = 𝐶RG𝐺RG𝐿RG,
𝐵RG = 𝐶RG𝐺RG𝑅⟂,
𝐸RG = 𝑅⟂𝐺RG𝐿RG,
𝐷RG = 𝑅⟂𝐺RG𝑅⟂,
𝑑
𝑑𝜏RG
(𝑝c
ℎu
) = (𝐴RG
𝐵RG
𝐸RG
𝐷RG
) (𝑝c
ℎu
) .
(38)
The unresolved component ℎu is a signed vector in the complementary subspace, not a probability law.
The off-
diagonal blocks and the memory kernel likewise need not be stochastic kernels; the unresolved block need not itself be
a conservative Markov generator. Variation of constants in that block gives the complete retained equation:
𝑑𝑝c
𝑑𝜏RG
= 𝐴RG𝑝c(𝜏RG) + 𝑓u(𝜏RG) + ∫
𝜏RG
0
𝐾mem(𝜏RG −𝑢)𝑝c(𝑢) 𝑑𝑢,
𝑓u(𝜏RG) = 𝐵RG𝑒𝜏RG𝐷RGℎu(0),
𝐾mem(𝜏RG) = 𝐵RG𝑒𝜏RG𝐷RG𝐸RG.
(39)
This identity keeps the convolution over the retained history and the forcing from the unresolved initial state. The
kernel agrees with Equation (36) on the unresolved subspace. A conditionally lifted initial law has zero unresolved
component even when its retained law is not stationary. An arbitrary fine initial law need not satisfy that restriction.
Dropping memory and initial forcing defines the local Markov approximation whose admissible initial laws and time
interval must be declared (Zwanzig, 1961) (Mori, 1965) (Chorin et al., 2000).
The same elimination has a frequency-domain representation. With the positive real inverse-time variable 𝜁RG, the
transformed memory, retained resolvent and arbitrary-initial-law transfer satisfy:̂
𝐾mem(𝜁RG) = 𝐵RG(𝜁RG𝐼−𝐷RG)−1𝐸RG,
𝐻RG(𝜁RG) = 𝐶RG(𝜁RG𝐼−𝐺RG)−1𝐿RG = [𝜁RG𝐼−𝐴RG −̂ 𝐾mem(𝜁RG)]−1,̂
𝑝c(𝜁RG) = 𝐻RG(𝜁RG){𝑝c(0) + 𝐵RG(𝜁RG𝐼−𝐷RG)−1ℎu(0)}.
(40)
For the stationary conditional lift used here, the projection is orthogonal in the stationary inverse-probability weighted
inner product. The fine generator and unresolved compression are dissipative in that metric, so the positive real Laplace
domain supplies the required inverses without an assumption of detailed balance. For a different lift or projection,
existence of the inverses would need separate justification.
The memory-dependent Schur complement changes the
retained response as a function of the transform variable; it cannot generally be replaced by a single fitted generator.
2.8.6
Closure classes and initial-state dependence
There are separate ways to remove terms from the exact equation:
𝐶RG𝐺RG = 𝐴RG𝐶RG ⟺𝐵RG = 0 ⟹𝐾mem ≡0, 𝑓u ≡0 for every 𝑝0,
𝐺RG𝐿RG = 𝐿RG𝐴RG ⟺𝐸RG = 0 ⟹𝐾mem ≡0,
ℎu(0) = 0 ⟹𝑓u ≡0.
(41)
The first row is the all-initial-laws intertwining condition: unresolved state cannot affect the retained velocity. The
second row instead makes the lifted subspace invariant. It removes the history kernel but can leave a nonzero forcing
46

## Page 48

term for an initial law outside that subspace. The last row is only an initial-law restriction. Neither a vanishing lifted
memory kernel nor an exact lifted semigroup certifies closure for arbitrary fine laws.
A direct test compares pure starts in the same aggregation block. In the shared physical clock, the difference in their
initial rates of entry into a target block is the difference between the corresponding fine generator columns summed over
that target block. For distinct source and target blocks these sums are ordinary rates of leaving the source block for the
target. Their equality for every pair within every source block is equivalent to strong lumpability. The corresponding
test in data would prepare distinct fine compositions with the same coarse initial value and compare short-time transition
probabilities on a common observation clock.
The numerical controls therefore distinguish lifted nonstationary laws from off-lift laws.
They compare the exact
aggregated matrix-exponential velocity with the sum of instantaneous, forcing and separately integrated Gauss–Legendre
convolution terms. A separate Volterra integration reconstructs the retained path and checks refinement of its quadrature.
Resolvent checks compare the direct fine inverse with the Schur expression and the arbitrary-initial-law transfer. The
numerical comparisons evaluate these finite analytical identities under the specified grid and initial conditions. Kernel
magnitude, projected semigroup defect, worst-case prediction error and complete-equation residual measure different
properties; none substitutes for the others.
Memory-aware reduction has a distinct theoretical basis from renormalization terminology. Zwanzig’s projection for-
malism produces a non-Markov contribution to macroscopic dynamics (Zwanzig, 1961); Chorin and colleagues connect
resolved evolution, memory, and unresolved initial conditions in optimal prediction (Chorin et al., 2000). Our finite
linear elimination follows that separation of terms, while its matrix-exponential calculation is specific to the stated gen-
erator. A stationary conditional lift chooses how unresolved states are initialized. It does not make their later influence
vanish, and an approximate aggregate must be evaluated over the initial laws and time range used for prediction.
Table 6 lists the settings retained for the memory-aware reduction: the clock scale, admissible initial-slip perturbation,
integration refinement, quadrature order and positive Laplace parameters.
Table 6: Settings of the memory-aware generator reduction, with the fine census, clock scale, integration grids, quadra-
ture order, Laplace parameters and the bounds that admit a computation.
Setting
Value
Fine Moran census
12
Clock scale per stage
2
Coarse integration intervals
96
Refined integration intervals
192
Gauss–Legendre order
64
Laplace parameters
0.2; 1; 5
Initial-slip perturbation
0.25
Maximum fine states
32
Maximum coarse stop time
8
Rate × time bound
256
2.8.7
Relative entropy and free-energy concordance on a stationary conditional lift
For a deterministic partition and strictly positive stationary reference, the fine relative entropy splits into divergence
of the coarse probabilities and expected conditional divergence within the observed blocks. The fine-to-lift divergence
computes that conditional residual directly:
𝐷f(𝑝) = 𝐷KL(𝑝‖𝑝∗) = 𝐷vis(𝑝) + 𝐷h(𝑝),
𝐷vis(𝑝) = 𝐷KL(𝐶RG𝑝‖𝐶RG𝑝∗),
𝐷h(𝑝) = 𝐷KL(𝑝‖𝐿RG𝐶RG𝑝) ≥0,
𝐷h(𝑝) = 0 ⟺𝑝= 𝐿RG𝐶RG𝑝.
(42)
In each visited block, factor the probability ratio into the block mass ratio and conditional ratio, then sum their
logarithms under the fine law. A block with zero fine-law mass contributes zero. The lift minimizes the fine relative
47

## Page 49

entropy among all laws with the same aggregate, with equality exactly at the lifted law. This is a finite specialization
of the connection between information loss and suﬀiciency (Kullback and Leibler, 1951).
The fine Markov semigroup preserves the reference, so data processing bounds fine relative entropy across any earlier
and later time, without detailed balance (Morimoto, 1963). Subtracting the decompositions at the earlier and later
endpoints gives a budget for a rise in the observed divergence:
𝐷vis(𝑝𝑣) −𝐷vis(𝑝𝑢) = [𝐷h(𝑝𝑢) −𝐷h(𝑝𝑣)]
−[𝐷f(𝑝𝑢) −𝐷f(𝑝𝑣)]
≤𝐷h(𝑝𝑢) −𝐷h(𝑝𝑣) ≤𝐷h(𝑝𝑢),
𝑣≥𝑢.
(43)
The fine entropy contraction is nonnegative. A positive visible gain requires a larger loss of within-block relative entropy
over that interval. Strong lumpability supplies an autonomous Markov semigroup preserving the coarse reference, so the
visible term then contracts for every fine preparation. A conditional-lift preparation also prevents the visible divergence
from exceeding its initial value. That guarantee compares only with the initial preparation. A lift at the start of a later
interval is suﬀicient to apply the same bound there. The entropy study includes the controls and an off-lift preparation
that starts at the stationary coarse readout.
For a fixed observed outcome with positive evidence, take the fine posterior as the conditional reference. Conditionals
are formed on its positive support and empty retained blocks are removed. A recognition law supported there shares
the same observation evidence at either resolution because the coarse joint is obtained by marginalizing the fine latent
states. Applying the same conditional decomposition gives:
ℱ(𝑞, 𝑜) = 𝐷KL(𝑞‖𝜌𝑜) −log 𝑍(𝑜),
ℱ𝐶(𝐶RG𝑞, 𝑜) = 𝐷KL(𝐶RG𝑞‖𝐶RG𝜌𝑜) −log 𝑍(𝑜),
ℱ(𝑞, 𝑜) −ℱ𝐶(𝐶RG𝑞, 𝑜) = 𝐷KL(𝑞‖Λ𝑜𝐶RG𝑞) ≥0.
(44)
Equality requires the recognition law to match the posterior conditional within every occupied block. Averaging the
likelihood within each block under the prior conditional reproduces the marginal posterior by Bayes’ rule. If the fine
likelihood is constant within each block, the prior and posterior conditional lifts also agree on posterior-positive blocks. A
varying likelihood can change those conditionals while leaving the marginal posterior correctly computed by the averaged
likelihood. The stationary dynamical reference and the fixed-observation posterior play separate mathematical roles.
The common conditional identity connects them without identifying an evolving observation record with a fixed-evidence
variational objective.
2.8.8
Coarse filtering with a forecast and an observation law
A state aggregation and a measurement each discard information. The filtering problem therefore includes the dynamics
of the retained state and the distribution of observations conditional on that state. White, Mahony, and Brushe derive
reduced filters under exact lumpability conditions that involve transitions and observations (White et al., 2000). Here we
expose the errors in a finite single-step comparison between the true projected model and a filter based on a stationary
conditional lift.
Propagate a fine law for the declared coarse lag and attach a physical observation kernel. The joint law for retained
state and observation specifies the effective emission as an average against the conditional fine forecast in that bin. The
comparison lifts the initial law before propagating and then uses the reference composition to average emissions. These
are distinct approximations. Define the effective emission on occupied bins. Any normalized emission on a zero-mass
bin gives the same joint law.
𝑠= 𝑒𝜏RG𝐺RG𝑝0,
𝑚= 𝐶RG𝑠,̃
𝑚= 𝐶RG𝑒𝜏RG𝐺RG𝐿RG𝐶RG𝑝0,
𝐽(𝑦, 𝑜) = ∑
𝑥
𝐶RG𝑦𝑥𝑠𝑥𝐴(𝑜∣𝑥) = 𝑚𝑦̄𝐴(𝑜∣𝑦),̄
𝐴(𝑜∣𝑦) = 𝐽(𝑦, 𝑜)/𝑚𝑦,̃
𝐽(𝑦, 𝑜) =̃ 𝑚𝑦𝐴𝐿(𝑜∣𝑦),
𝐴𝐿(𝑜∣𝑦) = ∑
𝑥
𝐿RG𝑥𝑦𝐴(𝑜∣𝑥).
(45)
48

## Page 50

For any outcome of positive evidence, conditioning this joint law recovers the exact projected posterior. The formal
supplement verifies this projection with the upstream finite-law and kernel interfaces.
Strong generator closure is
suﬀicient for recovering the forecast for every fine initial law. A physical emission constant within each bin is suﬀicient
for recovering the observation law for every fine forecast. Under these conditions, induction through successive forecast
and observation steps recovers the exact retained-state filter when given the same initial retained law and the same
observations. A forecast-dependent emission may still yield exact agreement for particular forecast preparations.
Write the observation marginals and retained posteriors of the joint laws as the evidence and posterior terms in the
second line below. For the strictly positive probabilities in the synthetic design, the applications of the KL chain rule
yield the following decomposition.
𝐷KL(𝐽‖̃𝐽) = 𝐷KL(𝑚‖̃𝑚) + ∑
𝑦
𝑚𝑦𝐷KL(̄𝐴(⋅∣𝑦)‖𝐴𝐿(⋅∣𝑦))
= 𝐷KL(𝑏‖̃𝑏) + ∑
𝑜
𝑏𝑜𝐷KL(𝑟𝑜‖̃𝑟𝑜).
(46)
The first line attributes joint error to forecasting the retained state and transferring the observation law. The second
splits the same error into excess expected optimized variational free energy when scoring observations and a residual
posterior error averaged over those observations.
At each outcome the optimal free energy equals its negative log
evidence under the chosen model. Averaging the difference in these optimized values under the fine predictive outcome
law gives the evidence KL. Thus an observation-only score can miss errors in the inferred coarse state.
The numerical controls reuse the strongly lumpable product generator and the lift-invariant slip generator. A within-bin
perturbation of a uniform stationary preparation preserves the initial coarse law. Crossing the generators with emissions
that either respect the bins or resolve their hidden state gives a closed control, forecast error alone, emission error alone,
and forecast and emission errors together. A separate preparation imposes opposite hidden deviations in each bin. Its
initial observation marginals agree exactly while the inferred bin depends on the outcome.
2.8.9
Survival evidence and composition among survivors
A reduction of movement can preserve all projected transitions while discarding the state dependence of survival. Use
a discrete census with a stochastic living-state movement matrix and source-state survival probabilities. At each step a
state first survives with its declared probability and then moves by the corresponding movement column. Removing the
mass that dies gives the substochastic living matrix. Appending an absorbing outcome that carries the missing mass
of each column recovers an ordinary stochastic matrix. This is the finite absorbing-chain setting used by Darroch and
Seneta for quasi-stationary distributions (Darroch and Seneta, 1965). Here the comparison concerns finite horizons and
specific starts.
Let 𝐶RG aggregate living bins and 𝐿RG lift them with a fixed conditional composition. Use an overbar for the induced
living matrix and a tilde for its predictions. Keeping the unnormalized living masses preserves the event evidence across
steps. The closure identity and its all-starts interpretation are
𝑀= 𝑃diag(𝑠),̄
𝑀= 𝐶RG𝑀𝐿RG,
𝑢𝑡= 𝐶RG𝑀𝑡𝑝0,̃
𝑢𝑡=̄ 𝑀𝑡𝐶RG𝑝0,
𝐶RG𝑀=̄ 𝑀𝐶RG ⟺𝑢1 =̃ 𝑢1 for every 𝑝0
⟹
𝑢𝑡=̃ 𝑢𝑡for all 𝑡≥0.
(47)
Suﬀiciency follows by iterating the intertwining identity. Necessity for exact single-step living mass for all preparations
follows by testing every fine basis vector. The cemetery state is kept as its own block, so the missing living mass also
determines its transition probability. This is the block-sum criterion applied to the extended dynamics (Buchholz, 1994).
If movement closes and survival is constant within each source bin, the living matrix also closes. For exact closure, the
survival probability must agree for all sources in each bin because it is the sum of the retained column. When the
common probability is positive, division by it also forces the aggregated movement columns to agree. A bin with zero
survival imposes no condition on its movement columns. Thus heterogeneous survival within a bin can invalidate the
reduction even when movement by itself closes.
49

## Page 51

The event-preservation criterion can be checked on a finite basis of preparations. Hold the census step, partition, lift and
survival law fixed, and compare each fine source’s unnormalized living mass in every retained target bin with its reduced
prediction. Equality for every source and target bin is necessary and suﬀicient for equality under every initial probability
law. Point masses establish necessity, and linearity establishes suﬀiciency. Iterating the single-step intertwining then
preserves the full living law at every horizon. This weighted-block condition tests a declared event and state readout
separately from the grouping and reduction operators of the cited generative-model framework.
Write 𝑍S
𝑡for the survival evidence and 𝜌S
𝑡for the conditional living-bin law, each with a tilde for the approximate model.
At positive evidence under the models with the required common support, appending the cemetery outcome gives
𝑍S
𝑡= 1T𝑢𝑡,
𝜌S
𝑡= 𝑢𝑡/𝑍S
𝑡,
𝐽𝑡= (𝑢𝑡, 1 −𝑍S
𝑡),
𝐷KL(𝐽𝑡‖̃𝐽𝑡) = 𝐷KL(Bern(𝑍S
𝑡)‖ Bern(̃𝑍S
𝑡)) + 𝑍S
𝑡𝐷KL(𝜌S
𝑡‖̃𝜌S
𝑡).
(48)
Over living bins, the ratio of exact to approximate mass factors into the survival ratio and the conditional-bin ratio.
The absorbing outcome adds the second term of the Bernoulli divergence. A zero exact survival probability has zero
conditional contribution by the chain rule, although a conditional state law at that outcome is undefined.
A zero
comparison survival probability with positive exact survival creates a support failure. The Bernoulli term is the excess
expected optimized variational free energy when the scored record is binary alive or dead. The conditional term measures
extra information missing from that record. For an observed survival event, optimized free energy is the negative natural
logarithm of its evidence.
The support-aware budget leaves a conditional undefined when either conditioning evidence is exactly zero. Zero exact
event mass contributes zero to the weighted conditional term. Positive exact mass on an atom absent from the comparison
law yields infinite joint divergence. The filtering comparison likewise retains the domain of undefined conditional rows.
These support cases are handled separately from the finite residuals of the positive-probability controls.
The synthetic study has 2 living bins and 2 unresolved types. Movement retains type and switches bins with probability
1
4 per step. The closed control survives with probability
7
10 everywhere. In the heterogeneous control, the first type
survives with probabilities
9
10 in bin A and 3
5 in B. The second survives with probabilities 1
2 and 4
5. A uniform lift gives
survival
7
10 in each bin. The initial preparations are pure first or second type in bin A. They have exactly the same
coarse start. Independent rational calculations check the fixed-lift and fine predictions. Its integer clock is separate
from the continuous generator clock used in the preceding experiments.
The matched-survivor-readout control holds survivor composition fixed while changing inclusion probability. Movement
preserves hidden subtype identity, and its survival weight is independent of the retained destination bin. The fixed lift
averages those subtype weights. Exact and reduced survivor-bin conditionals therefore agree at every census even when
their event likelihoods differ. This supplies a control for the weaker claim that a normalized readout alone preserves the
event.
2.8.10
Fixed-lag readouts and repeated reduction
A second comparison separates alternative uses of the same lift. The first propagates the fine living process for the
complete lag and only then reads out the retained state. The other reconstructs within-bin composition after every
census and propagates the single-step reduced matrix repeatedly. Equation (49) splits their all-starts discrepancy into a
fixed-lag preparation error and the error introduced by repeated reduction. The split is an identity of signed operators.
The maximum absolute entry norms used as diagnostics need not add to the norm of the total discrepancy.
𝐾lag(𝑡) = 𝐶RG𝑀S
𝑡𝐿RG,
𝐾iter(𝑡) = (𝐶RG𝑀S𝐿RG)𝑡,
𝐶RG𝑀S
𝑡−𝐾iter(𝑡)𝐶RG = 𝐶RG𝑀S
𝑡−𝐾lag(𝑡)𝐶RG
⏟⏟⏟⏟⏟⏟⏟⏟⏟
fixed-lag preparation loss
+ (𝐾lag(𝑡) −𝐾iter(𝑡))𝐶RG
⏟⏟⏟⏟⏟⏟⏟⏟⏟⏟⏟
repeated-reduction error
.
(49)
The fixed-lag criterion alone tests the first contribution. A single-step strong intertwining annihilates the contributions
at every horizon. Closure observed at a longer lag does not supply that single-step condition. The synthetic cycle
50

## Page 52

control moves deterministically through 4 fine states, groups adjacent states into 2 bins, uses a uniform lift within each
bin, and applies the same survival probability 3
4 to every source. After a complete 2-census movement, the original
bin determines the destination bin exactly. Reconstructing unresolved composition at the intervening census instead
removes the phase information needed for that prediction. Independent path arithmetic checks the living and cemetery
laws of all 3 constructions.
2.8.11
Scheduled encounter histories and coarse records
Use a finite biological state 𝑋𝑡at each census and a fixed observation schedule through census 𝐻rec. A state-transition
kernel advances the biological process. At a scheduled census the likelihood of a record depends on the state reached.
A missed detection is a possible record with its own likelihood. At a census without a scheduled reading, sum over the
observation alphabet, which contributes a constant likelihood of one after propagation. A state-dependent decision to
attempt a reading would need an additional observation factor. Pradel’s multievent construction separates the state
from the observed encounter, including uncertain state assignments (Pradel, 2005). This observer’s record is distinct
from the organism’s cue used for action in the ecological controller.
Write 𝑃𝑜
𝑡for the matrix whose entry at target and source is the probability of the target state and a specified record
conditional on the source. For a state emission it is the transition matrix multiplied on the left by the diagonal matrix of
observation probabilities. In Equation (50), the forward mass starts at the normalized prior and the backward likelihood
starts at one at the last census. The superscripts on the record-indexed matrices refer to observations. The product
of the forward and backward messages at a state gives its joint probability with the entire observed sequence, as in
classical hidden Markov likelihood calculations (Baum et al., 1970).
𝑎𝑡= 𝑃𝑜𝑡
𝑡𝑎𝑡−1,
𝑏𝑡= (𝑃𝑜𝑡+1
𝑡+1 )T𝑏𝑡+1,
𝑍rec = 𝑎𝑡
T𝑏𝑡,
Pr(𝑋𝑡= 𝑥∣𝑜1∶𝐻rec) = 𝑎𝑡(𝑥)𝑏𝑡(𝑥)
𝑍rec
.
(50)
At positive 𝑍rec, dividing the componentwise product by it gives the smoothed state law at the chosen census. A zero-
probability record has no normalized posterior. Under the declared model the minimum variational free energy for a
supported observed sequence is its negative log evidence. For a biological forecast beyond census 𝐻rec, propagate the
final filtered law to the specified deadline under the declared transition law. The conditioning record and forecast target
are separate random variables.
The map 𝑐RG sends each fine state to its retained label, and 𝐶RG is its aggregation matrix. Exact preservation of
the joint single-step law of the next retained state and each record for every initial law is equivalent to the marked
intertwining in Equation (51). Here the observation alphabet is held fixed, and the candidate coarse matrices must
together specify a stochastic step when summed over the record. Testing each pure fine starting state gives necessity.
Linearity gives suﬀiciency for a mixture of starts.
𝐶RG𝑃𝑜
𝑡=̄ 𝑃𝑜
𝑡𝐶RG
for every 𝑡, 𝑜.
(𝐶RG𝑃𝑜
𝑡)𝑐(𝑥′),𝑥= (̄𝑃𝑜
𝑡)𝑐(𝑥′),𝑐(𝑥),
for all fine 𝑥, 𝑥′.
(51)
Induction on censuses then preserves the raw joint mass of all observed prefixes with the current retained state. Backward
induction from the constant terminal likelihood gives a future-record likelihood that is constant on each retained state
block. With positive evidence these statements recover the retained filter and smoother. For destination-state emissions,
ordinary transition lumpability plus an emission constant on each destination block suﬀices to give the marked identity
(White et al., 2000). A fixed future-record likelihood can factor through a state partition even when the marked identity
fails for other records. Equation (52) is the exact single-event test: matching a fixed coarse likelihood for every fine
preparation requires equality pointwise, as follows by applying the evidence equality to point masses. The same condition
transfers unnormalized posterior mass and hence the normalized aggregated posterior wherever the evidence is positive.
∑
𝑥
𝑝(𝑥)𝑏𝑡(𝑥) = ∑
𝑦
(𝐶RG𝑝)(𝑦)̄ 𝑏𝑡(𝑦)
for every 𝑝
⟺
𝑏𝑡(𝑥) =̄ 𝑏𝑡(𝑐(𝑥))
for every 𝑥.
(52)
51

## Page 53

One may instead leave the fine state dynamics fixed and merge readout symbols. For a declared future target 𝐽fut and
coarse record 𝑅c, the probability law given that record is a mixture of the laws given its fine records. Merging preserves
the predictive law exactly when those laws agree on each positive-probability record in the merged class, as stated in
Equation (53). The conclusion depends on the declared preparation, deadline and target. A match for a given target
can coexist with information loss for another or with failure of an autonomous coarse state model.
𝑅c = 𝜓(𝑂),
Pr(𝐽fut = 𝑗∣𝑅c = 𝑟) =
∑
𝑜∶𝜓(𝑜)=𝑟
Pr(𝑂= 𝑜∣𝑅c = 𝑟) Pr(𝐽fut = 𝑗∣𝑂= 𝑜).
(53)
2.8.12
A finite ascertainment benchmark across reproductive censuses
The synthetic benchmark augments a Wright–Fisher process of 2 independent offspring draws with a persistent alignment
phase that affects reproduction when the census is mixed.
The initial law gives equal mass to the mixed phases.
Conditional on those phases the focal parent’s probability for each independent offspring draw is 1
2 or 1
4. While the
count stays mixed, the phase is persistent: its probability of remaining in the same phase is 3
4 in the first phase and 2
3
in the second. Loss and fixation absorb. The 3 observation arms share these transitions and differ only in the survey at
the first census. The target is the true second-census state with 3 categories with the mixed phases combined.
At the first census the detailed alphabet has a high and a low observed-mixed grade, confirmed loss, confirmed fixation,
a missed detection and a zero-probability control record. In the baseline, each mixed grade has probability 3
8 in either
mixed phase, and each exit is recognized with probability 3
4. In the phase-sensitive arm the mixed grade probabilities
become 1
2 and 1
4 in the first phase and reverse in the second. The third arm keeps the phase-sensitive mixed grades
and changes the detection probabilities for loss and fixation to 43
64 and 61
64. Every state can return a missed record with
its remaining probability. A coarse grade report merges the observed-mixed grades. A second coarsening keeps only
whether a biological exit was detected and pools the mixed grades with missed detections.
Bayesian updating uses the same initial law and transitions in each arm. A Generalized Notation Notation (GNN)
model specifies the common transitions and arm-specific likelihoods. Its native inference runtime computes posterior
state laws for the supported records at each resolution. Exact finite arithmetic supplies evidence and target-probability
references. Propagation to the second census compares future predictions rather than interpreting the posterior as an
action. The all-starts state-closure criterion, the fixed-likelihood condition, and the single-preparation record test apply
to distinct maps in this construction.
2.8.13
Paired reads and exit-mass bounds on cause prevalence
Record 2 reports from the same known cohort during a census. Each read can report no detected exit, detected loss, or
detected fixation. Each positive label certifies its stated cause, and the biological state is held fixed while the reports
are taken. A cohort that remains mixed issues no positive exit report. The capture–recapture analogy is the overlap
between matched records. Lincoln’s banding circular used the relative frequency of banded individuals in recovered
birds to reason about the unseen population (Lincoln, 1930). Fienberg made the assumptions that extend capture
histories to unseen cases explicit in a contingency-table framework (Fienberg, 1972). In our synthetic design the cohort
roster is known and a miss by every observer is recorded. Its latent cause remains unknown. Nichols and colleagues
estimated avian detection with a primary observer who announces detections to a secondary observer (Nichols et al.,
2000). The independent-read calculation below assumes a different protocol with conditionally independent reports
given the specified cause. Closed-population study design also considers temporal changes in detection, response to a
previous capture, and unequal catchability among individuals (Otis et al., 1978). A fixed census prevents biological
transitions between reads while leaving each of those observation issues open.
Let 𝜋𝑐be the true mass of an absorbing cause at the read census. Its single-observer positive marginals are 𝑚1𝑐and 𝑚2𝑐,
and 𝑗𝑐is their positive agreement probability. Specificity lets each marginal factor into prevalence and observer-specific
sensitivity. Conditional independence gives the product of those sensitivities in the overlap. With positive overlap,
Equation (54) recovers prevalence and the individual sensitivities from observable probabilities. This is a population-
law identity. Estimating it from a finite sample would require uncertainty quantification, especially for rare causes and
sparse overlap.
52

## Page 54

𝑚1𝑐= 𝜋𝑐𝑠1𝑐,
𝑚2𝑐= 𝜋𝑐𝑠2𝑐,
𝑗𝑐= 𝜋𝑐𝑠1𝑐𝑠2𝑐,
𝜋𝑐= 𝑚1𝑐𝑚2𝑐
𝑗𝑐
(𝑗𝑐> 0),
𝑠1𝑐=
𝑗𝑐
𝑚2𝑐
,
𝑠2𝑐=
𝑗𝑐
𝑚1𝑐
.
(54)
This independence must hold at the declared cause resolution. Suppose the observer reports are independent given
a finer visibility state and the cause.
Marginalizing out visibility can induce dependence because the within-cause
covariance of observer sensitivities becomes the covariance of their detections. This is the same conditioning mechanism
as the shared-history offspring correlations in Equation (S23). It enters the observation kernel here and the biological
sampling kernel in the offspring example.
The independent arm starts with the first-census law of the preceding Wright–Fisher example and assigns each observer
sensitivity 1
2 for each cause. The rival arm changes the first-census preparation by moving
1
32 of its total probability mass
from fixation to loss. It holds the mixed-phase masses fixed. The rival divides the unconditional mass of each positive
paired record by its new true cause mass to obtain the conditional probability of that record. The remaining conditional
probability goes to a miss by every observer. All record probabilities agree with the independent arm, including the miss
by every observer. These arms subsequently use the same biological transition to forecast the next census. A known
common pre-census preparation and transition would fix the first-census cause masses externally. Here the point of the
paired observation is to test whether inference can recover those masses when preparation is latent.
Allow arbitrary dependence within the cause-specific observation channel while retaining the same specificity. Let 𝑢𝑐be
the probability that either observer reports the stated cause. This mass is a lower bound on its true prevalence. If an
independent count supplies the true combined loss and fixation mass 𝜋E, subtracting the fixation union from that total
gives an upper bound on loss. A compatible total lies between the sum of the observable unions and one. Equation
(55) is sharp. For every loss mass in the interval, assign the observed positive loss and fixation cells to their certified
causes and put the unallocated mass of each cause in its all-observer miss cell. The mixed phases always return a miss
by every observer. Dividing the resulting joint masses by each supported state mass gives valid emission columns with
the same observed pair law.
𝑢𝑐= 𝑚1𝑐+ 𝑚2𝑐−𝑗𝑐,
𝜋L ∈[𝑢L, 𝜋E −𝑢F].
(55)
The forecast of loss after a miss by every observer increases with true loss prevalence in this construction. The mixed
phases have fixed masses and transition probabilities, loss and fixation are absorbing, and every feasible allocation
shares the same positive probability of a miss by every observer. The varying contribution to the next-loss numerator
is the current loss mass left after subtracting its observed union. Thus the same endpoint allocations attain the forecast
bounds. These are intervals of observationally equivalent finite models under stated constraints. They are distinct from
sample confidence intervals, such as the dependence-robust intervals that Sun and colleagues derive for population size
under bounds on pairwise capture dependence (Sun et al., 2023).
2.9
Ecological inheritance and population change through shared resources
Ecological inheritance changes the predictive carrier: organisms encounter environmental state partly produced by
previous actions and reproductive events. The construction therefore records the shared resource, inherited controller
types, private observations, joint actions, and a separate offspring rule. Its recovery criterion is the joint resource-and-
type law, with contrasts that distinguish resource feedback from differential parental sampling.
This construction generalizes an isolated cue-action episode by retaining the environmental state through which organ-
isms affect one another and later generations. Its analytical target is a well-defined joint inference, world-transition,
reproduction, and transmission process with a declared finite closure. The small synthetic population is an executable
specialization against which that composition can be checked, with separate controls for ecological feedback and differ-
ential reproduction.
53

## Page 55

2.9.1
A finite ecosystem with an explicit reproductive bridge
The model follows 2 individuals who receive private noisy cues about a shared resource and can harvest or restore it.
Inherited types differ in policy precision. Their reproductive outcomes follow the separately specified offspring law.
Each controller uses an explicit likelihood, transition law conditional on action, preference, and state prior to infer the
resource and choose an action, as specified in Generalized Notation Notation (Friedman, 2026c).
At each generation, each individual samples its private cue conditional on the current shared resource. The inferred
resource state and the action scores determine the policy for each combination of type and cue. Individual actions are
sampled independently given their own type and cue. Their joint action changes the resource through the declared
world kernel. Realized log offspring is then the logarithm of the externally specified positive following-resource/action
reproductive payoff minus the declared action cost. Exponentiated realized log offspring, normalized across the current
individuals, determines independent parental draws for the next fixed-size generation. Descendants inherit the sampled
parent’s precision type. Selection consequently acts through the declared biological bridge; neither expected free energy
nor preference utility is silently substituted for offspring production.
The resource persists between generations and is therefore a minimal form of ecological inheritance. Beliefs reset to
the authored prior at each new lifetime; agents do not learn partners, transmit posterior beliefs, retain genealogical
identities, or evolve the world kernel. Slots are exchangeable within a generation, and the next generation is ordered
by type. These restrictions make this a small coupled population model with a real multiagent interaction, rather than
a general ecosystem simulator or a model of evolving cognitive architecture. Niche construction supplies the relevant
biological interpretation, while the Price decomposition keeps changes through differential reproduction distinct from
changes in the environment (Laland et al., 1999) (Price, 1970).
The resource update and the parental draw require different measurements. The first is a transition probability con-
ditional on initial resource and the actions. The second uses relative reproductive output conditional on the resulting
resource and each individual’s action. Classical functional-response experiments motivate a further distinction. Holling’s
search-and-handling model gives intake proportional to prey density at low density and approaching the reciprocal of
handling time at high density. Intake has units of prey per consumer per time, whereas the binary resource update here
describes a probability per generation. A continuous-resource extension could measure intake and handling separately,
then test their contribution to the resource transition alongside renewal and partner action (Holling, 1959).
2.9.2
Augmented state carrier for a general ecological construction
A more general ecological construction must retain inherited controller types among the organism-state coordinates and
every persistent private memory in the Markov state. The private policy state includes inherited controller parameters,
so resetting a belief does not reset the inherited type. Its normalized cue, private-policy, and joint-transition factors can
be written as:
Keco(𝜉′ ∣𝜉) =
∑
𝒐joint,𝒂joint
Oeco(𝒐joint ∣𝜉)
2
∏
𝜈=1
𝜛𝜈(𝑎𝜈∣𝔪𝜈, 𝑜𝜈) Teco(𝜉′ ∣𝜉, 𝒐joint, 𝒂joint).
(56)
This displayed augmented-state construction is a proposed generalization; the executed study is its finite memory-
reset special case. A full-generation transition composes the physical resource dynamics with the separately specified
reproductive and inheritance kernels. In the executed case, parental draws update inherited types and lifetime priors
reset; exchangeability then reduces the persistent state to the resource and inherited type count. Correlated action
randomization, continuous beliefs, evolving developmental dynamics, and higher-order interactions require additional
declared kernels and validation. Polycomputing is useful here as a hypothesis about the concurrent computational roles
of biological processes, not as a theorem that all substrates implement equivalent inference or a reason to omit a state
description (Bongard and Levin, 2023).
The finite closure depends on resetting lifetime beliefs and on the declared exchangeability of organism slots. Continuing
private memory, identifiable partners, or evolving interaction rules would change the retained state.
A biological
interpretation would need observations of environmental persistence and its action-dependent modification, together
with reproductive and inheritance records; a good marginal controller prediction would not establish those mechanisms
by itself.
54

## Page 56

2.9.3
Model/world separation and causal contrasts
An individual’s transition model averages the joint resource kernel over an equiprobable partner action.
An exact
marginal calculation checks that relationship. The actual partner policy is generally not equiprobable. This inten-
tionally leaves an explicit model/world discrepancy: a functioning agent need not possess a correct representation of
its interacting environment. Private cues share a common resource cause and therefore can be dependent marginally,
despite conditional independence given that resource. The production model does not claim independent biological
environments for different agents.
The 3 paired arms use the same underlying random uniforms: action-dependent shared-resource feedback; action-
independent resource dynamics; and the coupled world with neutral parental sampling. The first contrast estimates the
finite-model effect of feedback under the same controller and reproductive bridge. Neutral sampling removes differential
reproductive weights, while retaining action-dependent environmental change. It tests a mechanistic separation between
ecological change and inherited-type selection, not the absence of all evolutionary change, because finite-population drift
remains.
The study uses 64 paired replicates over 12 generations. Shared random draws support paired Monte Carlo standard
errors for the contrasts under this synthetic world.
2.9.4
Exact census state space and kernels for the finite study
After integrating out fresh cues, actions, resource draws, and parental draws, the persistent state is the resource together
with the count of the second inherited type. This yields 6 states. An independently enumerated transition matrix prop-
agates the full state law, which is compared with retained event simulations. Conditional offspring-count probabilities
are binomial with the resource and individual parental weights already specified. The exact law therefore supplies a
benchmark for sampling error, rather than a fit to the same simulated trajectory.
Table 7: Census states in column order, with the shared resource, the number of type-1 individuals, and the initial law
of the study. The state index is 3 times the resource plus the type-1 count, so the resource is the major coordinate.
Quantity
S0
S1
S2
S3
S4
S5
Resource
Scarce
Scarce
Scarce
Replete
Replete
Replete
Type 1 count
0
1
2
0
1
2
Initial law
0
0
0
0
1
0
Table 7 fixes the order used by every kernel and census law in this study. The initial law places all mass on the declared
starting resource and type-1 count.
Table 8: Exact single-generation kernel of the coupled arm. Each column gives the law of the next census conditional
on the current census, so every column sums to one. Rows and columns follow the census-state order.
Next (rows) / current (columns)
S0
S1
S2
S3
S4
S5
S0
0.5500
0.1201
0.0000
0.4000
0.0830
0.0000
S1
0.0000
0.2174
0.0000
0.0000
0.1517
0.0000
S2
0.0000
0.1007
0.3265
0.0000
0.0711
0.2117
S3
0.4500
0.1555
0.0000
0.6000
0.1908
0.0000
S4
0.0000
0.2771
0.0000
0.0000
0.3420
0.0000
S5
0.0000
0.1292
0.6735
0.0000
0.1613
0.7883
Table 9: Exact single-generation kernel of the decoupled arm, with the resource transition independent of the actions.
Columns sum to one and rows and columns follow the census-state order.
Next (rows) / current (columns)
S0
S1
S2
S3
S4
S5
S0
0.5500
0.1481
0.0000
0.4000
0.1066
0.0000
55

## Page 57

Next (rows) / current (columns)
S0
S1
S2
S3
S4
S5
S1
0.0000
0.2733
0.0000
0.0000
0.1988
0.0000
S2
0.0000
0.1286
0.5500
0.0000
0.0947
0.4000
S3
0.4500
0.1275
0.0000
0.6000
0.1673
0.0000
S4
0.0000
0.2212
0.0000
0.0000
0.2950
0.0000
S5
0.0000
0.1012
0.4500
0.0000
0.1377
0.6000
Table 10: Exact single-generation kernel of the neutral-reproduction arm, which keeps action-dependent resource feed-
back and weights the parents equally. Columns sum to one and rows and columns follow the census-state order.
Next (rows) / current (columns)
S0
S1
S2
S3
S4
S5
S0
0.5500
0.1096
0.0000
0.4000
0.0765
0.0000
S1
0.0000
0.2191
0.0000
0.0000
0.1529
0.0000
S2
0.0000
0.1096
0.3265
0.0000
0.0765
0.2117
S3
0.4500
0.1404
0.0000
0.6000
0.1735
0.0000
S4
0.0000
0.2809
0.0000
0.0000
0.3471
0.0000
S5
0.0000
0.1404
0.6735
0.0000
0.1735
0.7883
Table 8, Table 9, and Table 10 are the enumerated matrices that propagate the initial law. The 3 arms differ only in
these kernels, so contrasts of the propagated laws are exact finite-model contrasts.
2.9.5
Matched action control for cue use
A separate exact intervention tests whether resource cues affect the joint population law through the controller. The
intervention routes an independently drawn reference cue to each agent’s existing policy table while the true resource
continues to govern the world. The reference cue frequencies come from the authored likelihood averaged over the
authored lifetime prior. Averaging each type’s native policy over these cue frequencies gives its cue-blind action proba-
bilities. This retains each type’s marginal action rates in the reference population, even though the original and shuffled
action rates may differ at a particular resource state or on a realized trajectory.
The comparison starts at the same resource and type count and leaves preferences, precision, reproduction, inheritance,
and the joint world kernel fixed. A negative control instead makes the physical cue distribution equal to the reference
mixture at each resource state; with the original policy table retained, conditioning on this cue can then make no
difference to the census law. The comparisons use complete finite enumeration, separate from the 3 paired Monte Carlo
arms.
2.9.6
Physical cue strength and alignment sweeps
The signed cue family holds the controller’s beliefs and policy rule fixed while it varies the physical likelihood. Begin
with an independent channel whose 2 columns equal the predictive cue distribution under the authored lifetime prior.
At alignment zero use this independent channel. At full alignment add the authored column deviations in full. Negative
alignments reverse the deviations, bounded when needed to keep each cue probability nonnegative. All channels preserve
the predictive cue distribution under the authored reference prior because the column deviations have prior-weighted
mean zero. Consequently the reference action rates also agree for each inherited type. With the uniform 2-state reference
prior in this model, the inverted alignment, minus one, exchanges the 2 physical resource columns. That inversion
preserves reference mutual information and changes the relationship between a cue and the policy’s interpretation of it.
We evaluate 9 alignment levels. For each channel we calculate resource–cue mutual information in nats under the fixed
authored prior, propagate the exact 6-state joint census law, and run 2048 event trajectories using the same uniform
draws across alignment levels. The sampler separately generates the cues, individual actions, resource transition, and
parental draws. We compare each endpoint census with the zero-alignment census by total variation and by signed
repletion and inherited type-frequency changes. Paired Monte Carlo standard errors quantify precision for the sampled
marginal differences. A simultaneous Hoeffding bound covers all noninitial census mass coordinates across the panel at
the 99% level, using a union bound across the tested coordinates (Hoeffding, 1963). For each coordinate the independent
56

## Page 58

trajectory indicators are bounded observations. With coordinate count, family error level, and independent trajectories
per arm written in that order as the letters below, the radius and its guarantee are:
𝜀= √log(2𝑚/𝛼)
2𝑛
,
Pr(max
𝑗≤𝑚|̂𝑝𝑗−𝑝𝑗| > 𝜀) ≤𝛼.
(57)
The alignment panel has 648 coordinates, the product of alignment levels, noninitial censuses, and census states, and
the first-passage panel has 248. Independence across coordinates is unnecessary for the union bound, which holds even
when shared random numbers couple the arms. The bound concerns mass errors, while the paired standard errors
concern individual contrasts and give pointwise approximate uncertainty.
2.9.7
First type loss or fixation, with resource inference among survivors
We define the stopping time as the first census with zero or 2 copies of type 1. Until that time the census is mixed
and its unresolved state is the 2-valued resource. Restricting the full census transition to mixed-to-mixed moves yields
a substochastic column kernel. Each missing column mass separates into transitions to type-1 loss and type-1 fixation.
During the stopped calculation these exits are cumulative. The resource can still change after either absorbing type
count in the original process.
Forward multiplication by the restricted kernel propagates the joint mass of resource and continued mixing. For any
current resource, the future-survival likelihood starts at one for zero remaining generations. Applying the transpose of
the same kernel propagates that likelihood backward a generation at a time. At the first generation we compare the
resource across all censuses, among those mixed at the first generation, and conditional on remaining mixed through
generation 4. To compute the last distribution, multiply each resource’s mixed-census mass at the first generation by its
probability of staying mixed for the remaining generations. The sum of these products is the survival evidence through
the horizon. Dividing by that sum gives a retrospective Bayesian resource update within the already executed process.
Zero evidence leaves the conditional distribution undefined.
We compare authored, inverted and uninformative physical cue channels at fixed policies in the same coupled physical
world, plus a neutral-parent arm that keeps the authored cues and world. The uninformative channel has identical
state-conditional cue distributions equal to the authored reference cue marginal. Neutral parenting recovers the haploid
Wright–Fisher count law with 2 offspring. From the mixed census the 2 independent draws give probabilities 1
4 for
each exit and 1
2 for continuing at every generation. The neutral survival probability from a mixed start is therefore
1
2 raised to the number of elapsed generations. An independent event stream of 4096 trajectories per arm draws cues,
cue-conditioned actions, resource transitions, and parents with matched uniforms across arms.
We retain first-hit
times and causes over the complete simulated window. A simultaneous 99% Hoeffding bound covers the landmark joint
masses and all noninitial cumulative first-passage and resource-specific surviving-mass coordinates across the 4 protocols.
Independent enumeration of all short 6-state paths verifies the event masses and resource landmarks. We compare joint
masses because dividing by a rare survival event can amplify sampling error.
2.9.8
Observation windows and cause-specific event records
Classical survival analysis distinguishes the biological event time from the observation limit and retains whether an
event was observed (Kaplan and Meier, 1958). For the declared finite census, the observation record keeps whichever
occurs first, the first type exit or a fixed observation limit, together with its observed cause. Loss or fixation at the limit
counts as an observed biological exit. A record still mixed after that census is administratively right-censored. The
record likelihood is
𝑅𝐻= {(𝜏exit, 𝐽exit),
𝜏exit ≤𝐻obs,
(𝐻obs, censored),
𝜏exit > 𝐻obs,
Pr(𝑅𝐻= (𝑡, 𝑗)) = Pr(𝜏exit = 𝑡, 𝐽exit = 𝑗),
0 ≤𝑡≤𝐻obs,
Pr(𝑅𝐻= (𝐻obs, censored)) = Pr(𝜏exit > 𝐻obs).
(58)
The cause-specific likelihood uses the probability of that first exit at the recorded census. The censored likelihood uses
the probability of remaining mixed through the observation limit. Any later exit in the complete simulated record is
57

## Page 59

unavailable to this shorter record. The formal supplement states the retention and nesting of such deadline observations,
and the cause-by-deadline evidence, under finite hypotheses. Loss and fixation remain competing biological outcomes of
the same cohort. Their separate masses and the at-risk population supply the finite multistate setting in which censored
transition estimation is classically formulated (Aalen and Johansen, 1978). Here the transition law is supplied, and we
generate and check observation records from it. No survival or transition estimator is fitted.
The complete simulated window and the shorter landmark observation limit are retained separately. Whole-window
cumulative curves use the complete first-exit records. The landmark record censors those same paths at generation 4 and
checks the resulting observed categories against the corresponding first-passage frequencies. A cohort can also remain
under follow-up at a scheduled census with no detection. This distinction is familiar from repeated occupancy surveys
and multievent encounter histories (MacKenzie et al., 2002) (Pradel, 2005). The complete ecosystem study uses the
fixed administrative limit and reports correct cause whenever an exit occurs inside it. A separate finite Wright–Fisher
control in the coarse-graining analysis adds imperfect detection at a known census and holds the biological transition
fixed. State-dependent dropout or visit schedules would require a joint model of which observations were attempted
and what they could report.
2.10
Classical stochastic channels, operator embeddings, and measurement order
The probability comparison fixes a state channel and asks whether changing representation preserves its observable pre-
dictions. A classical diagonal restriction is distinguished from an additional measurement protocol with noncommuting
operations. This makes the proposed extension testable as a correspondence between specified laws before any physical
or biological interpretation is attached to the operator language.
The analytical target is recoverability across representations: the authored classical transition should be recovered
exactly on a specified diagonal operator restriction. A separate noncommuting measurement protocol demonstrates an
additional update structure. The numerical calculations check those finite algebraic constructions; their connection to
a measured physical system would require an independently specified observation and intervention model.
2.10.1
Diagonal operator embedding of the authored state channel
To define what a transition toward richer computational formalisms would mean, we construct a finite operator witness
from an actual authored classical GNN state channel. A fixed action selects Kstate from 𝐵𝑔, and the authored hidden-
state prior 𝐷𝑔is embedded as a diagonal density matrix. Matrix-unit Kraus operators yield an explicit completely
positive trace-preserving channel:
Kstate𝑠′𝑠= 𝐵𝑔(𝑠′ ∣𝑠, 𝑎),
𝜚= diag(𝐷𝑔),
L𝑠′𝑠= √Kstate𝑠′𝑠|𝑠′⟩⟨𝑠|,
∑
𝑠′,𝑠
L†
𝑠′𝑠L𝑠′𝑠= 𝕀,
ΦKstate(𝜚) = ∑
𝑠′,𝑠
L𝑠′𝑠𝜚L†
𝑠′𝑠= diag(Kstate𝐷𝑔).
(59)
This is a transparent algebraic embedding of a column-stochastic classical transition. The map measures the input in
the stated basis and prepares an output drawn from the stochastic channel, which makes it a finite measure-and-prepare
channel and hence entanglement breaking (Horodecki et al., 2003). It intentionally removes coherence; it is not a physical
derivation of decoherence, a small-parameter limit or evidence that the modeled organisms use quantum computation.
The numerical witness checks Kraus completeness, preservation of trace, equality of transported and expected diagonal
states, and equality of operator relative entropy with classical state-law KL divergence on the declared full support.
State probabilities are compared with state probabilities: preference probabilities over outcomes are not substituted for
a hidden-state reference law.
Lindblad’s characterization concerns generators of completely positive dynamical semigroups. Our discrete matrix-unit
construction is checked directly and does not depend on treating every stochastic step as a uniquely specified Lindblad
generator (Lindblad, 1976). Quantum hardware introduces separate questions of noise, encoding, and computational
benefit; those questions are not settled by representing a small classical channel as matrices (Preskill, 2018).
58

## Page 60

2.10.2
Sequential-measurement control for order effects
A separate abstract projective example specifies a pure initial state and noncommuting measurement bases. The joint
outcome tables use common outcome axes, even when measurement order is reversed:
𝜚0 = |0⟩⟨0|,
|±⟩= |0⟩± |1⟩
√
2
,
Π𝑍
0 = |0⟩⟨0|,
Π𝑍
1 = |1⟩⟨1|,
Π𝑋
0 = |+⟩⟨+|,
Π𝑋
1 = |−⟩⟨−|,
Pseq
𝑍→𝑋(𝑜𝑍, 𝑜𝑋) = tr(Π𝑋
𝑜𝑋Π𝑍
𝑜𝑍𝜚0Π𝑍
𝑜𝑍Π𝑋
𝑜𝑋),
Pseq
𝑋→𝑍(𝑜𝑍, 𝑜𝑋) = tr(Π𝑍
𝑜𝑍Π𝑋
𝑜𝑋𝜚0Π𝑋
𝑜𝑋Π𝑍
𝑜𝑍),
Pseq
𝑍→𝑋= (
1
2
1
2
0
0) ,
Pseq
𝑋→𝑍= 1
4 (1
1
1
1) .
(60)
The calculation distinguishes a diagonal classical channel embedding from an order-sensitive operator protocol. Non-
commuting projectors permit order effects for specified states and instruments; noncommutation alone does not imply
that every state or observable exhibits an order effect. Classical measurement disturbance can also produce sequential
dependence. Consequently this control does not identify a quantum biological mechanism, establish nonclassical con-
textuality, or prove a quantum computational advantage. Quantum probability models of question order and molecular
studies of radical-pair magnetosensitivity address different scientific claims, which must be assessed with their own
observations and interventions (Wang et al., 2014) (Xu et al., 2021).
Broader state spaces, quantum hardware, and cryptographic usage of the word post-quantum are separate topics. The
extended synthesis supplement treats them apart from the biological argument.
The calculations retain their input state, transformation, and measurement conventions. A physical extension would
require a specified substrate and interventions that discriminate the proposed operator mechanism from an adequate
classical account with disturbance or memory. The numerical embedding and order-sensitive control do not supply that
physical evidence.
3
Results on classical recovery and multiscale prediction
3.1
Analytical recoveries and the status of their evidence
3.1.1
Constructions recover or are checked against classical relations under stated conditions
The central analytical result is a family of explicit correspondences that retain classical biological accounting while
adding generative models, latent states, action policies, and persistent environmental state where those additions are
specified. A correspondence is established by identifying its carrier, mapping its variables, and deriving the retained
relation under stated assumptions. This provides a constructive route from classical quantitative biology into an FEP
and active-inference description: the classical law remains available as a recovered regime, a component of the physical
process, or a constraint on the extended model. The extension also makes its additional biological hypotheses visible.
Classical relation retained
Added model structure
Recovery and status
Bayesian conditioning and selection
A likelihood interpretation for
reproductive weights and separate
action and offspring laws
Proportional likelihoods recover the
posterior at positive evidence. A
shared channel bounds retained
selection information.
The Price equation
Assigned ancestry, age structure,
reproductive value, and a separate
transmission law
Exact selection and transmission
accounting under the declared
weights and ancestry kernel. Selected
finite identities are checked in Lean.
Wright–Fisher sampling
Cue-conditioned behavior before
finite replacement, with optional
fixation ascertainment
The classical count law holds under
the declared sampling rule. Fixation
ascertainment changes earlier path
probabilities.
59

## Page 61

Classical relation retained
Added model structure
Recovery and status
Lande–Arnold selection gradients
Breeding values separated from
measured traits and externally
evaluated reproduction
Additive response is recovered under
the stated genetic, residual, and
transmission conditions. Synthetic
controls test departures.
Kelly–Cohen log growth
Cue-driven phenotype switching
through shared environmental
histories
Exact enumeration and paired
synthetic sampling compare the
policies on finite histories. Log
growth and policy value are evaluated
separately.
Bayesian state filtering
Generative phase inference, precision
adaptation, and changes to contacts
Independent finite calculations check
the supplied filter. Held-out synthetic
sequences test conditional prediction
after adaptation.
Moran dynamics and Markov
reduction
A declared coarse state, lifting map,
clock, and retained memory
Intertwining gives exact coarse
prediction. Counterexamples locate
forecast, survival, and observation
errors when closure fails.
Ecological inheritance and competing
exits
Private cues, joint actions, parental
sampling, and a persistent resource
A normalized joint process yields a
finite census and first-exit law under
the stated demographic closure.
Classical stochastic transport
A diagonal operator representation
and separate sequential instruments
The diagonal restriction recovers the
classical channel exactly. The
instrument protocol gives a separate
order effect.
These outcomes extend the range of models that can be connected without treating their objectives as interchangeable.
Stoichiometric conservation, reaction kinetics, and metabolic flux feasibility remain physical-process constraints that
must be specified in their own variables and units (Horn and Jackson, 1972) (Varma and Palsson, 1994). The finite
controller construction does not derive those constitutive laws from an inference objective. Instead, the concordance
identifies where a physiological process could enter the world model and which observations would be needed to connect
it to an agent’s generative model. The detailed classical-biology matrix retains these domain-specific requirements.
3.1.2
Synthetic checks establish execution and recovery, not empirical validity
The computational studies test whether selected models can be executed, recover known generating laws, and distinguish
the declared mechanisms from their controls. A discrepancy can identify a numerical error, a failure of closure, or a
difference between the stipulated objectives. A contrast in a simulated world establishes executability and discriminates
its modeled mechanisms under the supplied conditions.
Empirical fitting would link latent and observed quantities to a measured biological carrier, estimate the identifiable
components, and test predictions on held-out observations or interventions. Assessing the reproductive and inheritance
components would require measurements of the associated offspring and transmission processes. The population studies
use synthetic mechanisms. The only comparison on measured behavioral records, reported under the switching setting,
ranks descriptive leaving rules on public mouse patch-foraging decisions. It measures neither reproduction nor inheri-
tance, so it does not assess these mechanisms. The Numerical outcomes and uncertainty supplement gives the sensitivity,
uncertainty, planning, and learning results.
3.1.3
Machine-checked identities and manuscript derivations have separate proof status
Machine-checked proofs use finite probability laws, conditional kernels, and active-inference definitions (Friedman,
2026b).
They connect selection and Price accounting to posterior, policy, and joint action–state laws.
They also
cover composition, changing evaluation, and conditional potential change. The Lean sources, theorems and assumptions
supplement lists the proofs and their assumptions.
60

## Page 62

The formal VFE identities use a real-valued finite divergence with an assigned convention at zero reference mass. Positive
evidence suﬀices for their equality statements, including sparse posteriors, in that formal carrier. The expression agrees
with ordinary KL when recognition is absolutely continuous with respect to the posterior. Ordinary KL is infinite when
that support condition fails. The formal policy identity permits arbitrary real precision; interpreting precision as an
ordinary nonnegative behavioral parameter is a separate modeling restriction. Neither theorem identifies an EFE weight
with an offspring count.
The manuscript derives the logarithmic candidate gap, the sparse-channel remainder and its equality criterion, and
complete reproductive-policy alignment analytically. Machine-checked proofs establish the changed-evaluation identity
and joint information preservation under a positive reference and channel. The formal result supports the proposition
under its hypotheses. Biological interpretation comes from the measured or stipulated correspondence between those
hypotheses and the system.
The domain results below lead with the recovered relation and its assumptions, then identify the executable witness and
the observations needed for empirical use. The ordering follows the same 9 settings as the Introduction, Methods, and
Discussion. This arrangement keeps a successful synthetic check attached to the particular analytical claim it evaluates,
rather than treating every retained array as evidence for a general biological objective.
3.2
Bayesian conditioning, reproductive selection, and variational free energy
3.2.1
Likelihood-proportional reproductive weights recover the Bayesian posterior
The selected ancestor law in Equation (3) has exactly the Bayes normalization form when all reproductive weights are
proportional to likelihoods for the same observation, with a common positive proportionality and positive evidence. This
recovers a classical selection update as a conditional inference operator under an explicit interpretation of its inputs
(Harper, 2010). The converse biological identification needs the observation mechanism: an arbitrary positive weight
vector supplies a reproductive update without identifying what an organism observes or represents.
Supported exponential reweighting provides a shared mathematical construction: relative entropy minus expected score
is minimized by the tilted law, with the candidate gap given in Equation (S20). Observation log likelihood, negative
precision-weighted EFE, and log reproductive weight can each serve as a score on their appropriate supported carrier.
Recognition laws, action laws, and inherited-type laws nevertheless describe different objects. This common structure
explains the concordance while retaining the maps needed to connect its biological layers.
The construction belongs to the classical study of constrained probability assignment and relative-entropy projection
(Jaynes, 1957) (Csiszár, 1975).
Its biological extension requires the reference law and the score to be supplied.
A
preference score, observed likelihood and reproductive weight can lead to the same normalized algebra while answering
different statistical and biological questions.
Action evaluation adds a predictive state–outcome law, preferences, and policy precision. The supplied physical world
and offspring map then determine reproduction separately. Equation (S24) gives a stronger alignment criterion than
agreement on a preferred action: with uniform action priors and finite nonnegative precisions, the EFE policy and
the hypothetical reproductive-value policy agree exactly when all scaled pairwise action-value differences agree. The
criterion includes zero precision. It evaluates reproductive values under the world cue posterior, which can differ from
the agent’s recognition law.
An external offspring perturbation can consequently change reproductive action values while leaving the agent’s EFE
scores fixed. This is a discriminating consequence of the explicit interface, rather than an assumed equivalence between
EFE and fitness (Millidge et al., 2021).
Similarly, the geometric and arithmetic reproductive bridges in Equation
(25) retain different aggregation meanings. Their Jensen gap identifies a condition for equality and a mechanism for
disagreement; choosing the appropriate bridge still requires the reproductive census and environmental process (Kelly,
1956) (Gillespie, 1974).
The formal comparison applies this algebra to the active-inference model (Friedman, 2026b).
At positive evidence,
likelihood selection of the predicted state law attains the variational free-energy bound, and equality identifies that
posterior. With positive predicted state, outcome, and preference probabilities, exponential negative-EFE weighting of
the policy prior recovers the policy posterior. An output defined separately on actions and states has an expectation
under their joint law when emitted actions and model transitions agree. This last result is an arithmetic expectation
61

## Page 63

under the model’s supplied initial state and transitions; cue conditioning and a biological offspring interpretation require
those inputs to be supplied accordingly.
Equations (4), (5), and (6) give the conditions for these identities.
3.2.2
A common channel contracts selection information unless the conditional laws agree
Applying the same channel to selected and ancestral laws contracts their divergence.
Equation (S25) refines that
statement into a weighted conditional-divergence remainder. For finite log weights, selected and ancestral supports
coincide. Information about this particular selection contrast is preserved exactly when the ancestral conditional laws
agree at every occupied output. For a deterministic partition, constancy of reproductive weights within occupied blocks
supplies that condition. Type identity can therefore be discarded without losing this selected-to-ancestor contrast (Frank,
2012).
Retaining the ancestor and transmitted output gives a complementary formal result: their joint law preserves the
selected-to-ancestor KL contrast when the reference ancestor law and channel entries are strictly positive. The finite
chain rule gives this equality. Discarding the ancestor is a different operation; the sparse-channel remainder and its
equality criterion remain analytical refinements rather than consequences of the joint-preservation declaration. In the
broader information-geometric setting, support conditions and projection hypotheses likewise carry substantive content
(Csiszár, 1975).
3.2.3
Inherited sensory models recover posterior and policy laws but have no universal advantage
Independent finite controls recover the selection/conditioning correspondence, equivalent variational-free-energy expres-
sions, and the weighted Price partition with nontrivial transmission. Action examples additionally recover the distinction
between information-sensitive and preference-only policies. These controls show agreement between independent expres-
sions of the stated relations. Impossible evidence, invalid probability laws, unsupported parameters, and false closure
claims remain explicit failures.
The following population examples then test an executable composition of those interfaces.
Their event laws and
offspring maps are supplied independently of the agent’s action objective, so biological reproduction remains a separate
modeled mechanism.
For the matched sensory type, EFE log growth is lower than preference-only log growth; the exact conditional difference
is −0.017029 log offspring units. This contrast is enumerated, so it has no Monte Carlo confidence interval. Selection of
an accurate sensory model in this world does not by itself establish a reproductive advantage for the epistemic action
term.
Selection acts on the reproductive weights supplied by the bridge. Its trajectory therefore reports the consequence of
that map, while the mutation trajectory additionally reflects continuing transmission between types. A sensory model’s
frequency and the reproductive value of an action objective answer different questions. Neither matched sensory beliefs
nor an information-seeking term has a universal advantage across reproductive maps.
Figure 3 puts the deterministic selective and mutational recursions beside the finite-population dispersion and the
action-cost dependence of the reproductive contrast.
The recovery is consequently specific: supplied likelihood weights recover the posterior operator, the generative con-
trollers recover the declared recognition and policy laws under the stated support conditions, and the population
trajectory follows its external reproductive bridge. Assessing the corresponding biological claim would require observed
cues and responses plus reproductive measurements under a justified likelihood assignment. Synthetic agreement does
not supply that assignment.
3.3
Price accounting for reproductive selection and trait transmission
62

## Page 64

0
20
40
60
80
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Genotype frequency
A  Selection without mutation
matched
uninformative
reversed
neutral: matched
0
20
40
60
80
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Genotype frequency
B  Selection with mutation (0.02)
0
20
40
60
80
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Genotype frequency
Median and 95% outcome band
C  Finite census (N = 200)
0.00
0.05
0.10
0.15
0.20
0.25
0.30
Added action-0 cost (log units)
−0.20
−0.15
−0.10
−0.05
0.00
0.05
0.10
Expected log offspring factor
D  Action-cost sensitivity
Inherited sensory models under selection, mutation and drift
Panel C summarizes 256 independent simulated populations.
Figure 3: Inherited sensory-model frequencies and sensitivity of expected log growth. Panels show selection with a
neutral control, selection with mutation, finite-population trajectory dispersion, and the action-cost sweep. The baseline
uses 256 populations of size 200 over 80 generations. Shaded trajectory bands summarize variation across simulated
populations and are not confidence intervals for mean growth.
63

## Page 65

3.3.1
Selection weights and transmission kernels compose algebraically
Adding a transmission kernel preserves the classical selection–transmission construction while making its distinction
from conditioning precise.
Identity transmission recovers pure selection.
Mutation can move mass to a previously
absent inherited type, whereas conditioning cannot revive a zero prior atom. Finite descendant sampling then retains
a conventional demographic interpretation. These are constructive differences between operators on declared carriers,
not failures of the correspondence.
The extension also preserves chronological composition. Successive reweightings on the same inherited carrier equal a
single reweighting by the product of their weights when the stage normalizations are defined by the stated positivity
conditions. Observable transport through successive inheritance kernels composes in reverse order of evaluation: the
descendant observable is first averaged through the later kernel and then through the earlier one. These results use
the imported finite law and kernel definitions, so adding an intervening developmental stage preserves the existing
accounting interface.
Sel(Sel(𝑝, 𝑤), 𝑣sel) = Sel(𝑝, 𝑤𝑣sel).
(61)
For the same fixed weight function before and immediately after pure selection, the increase in mean reproductive weight
is:
𝔼Sel(𝑝,𝑤)[𝑤] −̄ 𝑤= Var𝑝(𝑤)̄
𝑤
≥0.
(62)
The nonnegative variance contribution follows from a normalized finite ancestor law, nonnegative weights, and positive
mean output. It supplies a restricted direction-of-change result without assuming that an organism computes a fitness
gradient. Transmission and changed evaluation add separate terms in Equation (S27). Their signs are unrestricted, so
a later environment or frequency-dependent reproductive map can reverse the fixed-function increase. The admitted
result therefore identifies precisely which part of the change is guaranteed.
The extended target separates those contributions algebraically on a common carrier: fixed-evaluation selection gain,
transmission, and change in descendant evaluation. A positive result for a different potential requires additional assump-
tions. Nonnegative selection covariance and a transmission row expectation that is at least the parental potential jointly
ensure nondecrease. These conditions identify a recoverable monotonic regime while leaving the ecological evaluation
process to the biological model.
3.3.2
The Price identity holds across different ancestor and descendant states
The rectangular Price identity in Equation (S26) preserves population-weighted covariance accounting when parental
and descendant observables occupy different finite carriers. A transmission kernel supplies the conditional descendant
observable on each ancestor. The observed mean change then separates into differential reproductive weighting and
assigned transmission change (Price, 1970) (Price, 1972a). This extension permits different descriptions before and after
development or inheritance while retaining commensurable trait units and an explicit ancestry map.
The accounting recovers a nested case. If each ancestor has an observed group label 𝐽grp, the selection covariance is the
expected within-group covariance plus the covariance of conditional means.
Cov(𝑤, 𝑧) = 𝔼[Cov(𝑤, 𝑧∣𝐽grp)]
+ Cov(𝔼[𝑤∣𝐽grp], 𝔼[𝑧∣𝐽grp]) .
(63)
Every expectation uses the original ancestor law. The split can therefore change when the grouping changes even though
the summed selection covariance stays fixed. A group-level interpretation requires separate observations of interaction,
survival or reproduction at that level (Price, 1972a) (Hamilton, 1964). Under independent fixed-size replacement the
sample mean of a descendant trait has the transported mean as its conditional expectation.
The Price partition
consequently applies to that expectation, with realized cohort deviations accounted for by the specified sampling law.
These results recover accounting for a specified ancestry map while allowing the observation or inheritance description
to change. The fixed-evaluation variance contribution is guaranteed only for its stated selection step. Transmission and
64

## Page 66

a changed evaluation are separate contributions; their decomposition identifies where an ecological explanation would
enter, without estimating that explanation from a small algebraic residual.
3.3.3
Age structure can reverse a ranking based on immediate census
Under Equation (9), initial populations with the same expected reproductive value give the same projected value at
every later census under the reference matrix. Their initial and transient headcounts can still differ. This is an exact
observable-specific reduction, with a common census clock and fixed projection (Leslie, 1945) (Engen et al., 2009).
A 2-stage witness assigns reproductive value 1 to newborns and 2 to adults. The reference matrix yields 1 newborn
and 1
2 expected adult per newborn, and 4 newborns per adult with no adult survival. These starting classes then have
expected value multiplied by 2 at each census. Consider a single-interval action on a newborn that yields 2 expected
newborns and no survival. Another action yields 1 expected newborn and adulthood with probability 3
4. The first
has expected count 2, exceeding 7
4 for the second. Its expected value is 2, below 5
2 for the second. The actions are
evaluated with the same future reference dynamics. The reversal follows from the destination stages and survives scalar
normalization of the value vector.
With class assigned survivors and births, Equation (10) distributes those value contributions across the ancestral census
and the descendant states. It gives a way to test a controller whose actions trade early reproduction against survival to
a later census. This analytical example is separate from the numerical fixed-size and single-episode experiments.
3.3.4
Stage composition and pooled histories change distinct estimands
Use the same 2-stage reference matrix and assign a newborn the first inherited label and an adult the second. Permit
faithful transmission of the labels and let each follow the identical reference matrix. The projected first-label headcount
fraction drops from 1
2 to
3
11 because the respective next headcounts are 3
2 and 4. The first label retains 1
3 of total stage
value because expected value is multiplied by 2 for each label. This is a passive compositional change under the shared
projection (Grafen, 2015).
Now take equally frequent wet and dry histories with equal ancestral frequencies of the copiable labels in each. Use a
common continuation scale. Let the first and second labels contribute 8 and 4 units of expected descendant value under
wet conditions, and 1 and 3 under dry conditions. The first label’s selected shares are 2
3 in wet and 1
4 in dry. Giving
each cohort equal weight yields 11
24, below the initial 1
2. Pooling all expected descendant contributions yields
9
16, above
1
2. The wet history’s share of pooled expected value is 3
4. Multiplying the wet outputs by 1
3 preserves the selected odds
within that history and returns its pooled history share to 1
2.
For any parent observable, the pooled mean minus the history-first mean equals the covariance across histories between
total expected value and the conditional selected mean, divided by mean total expected value. This follows by expanding
the pooled mean as the expectation of their product over the original history distribution and dividing by expected
total value. Thus ratios estimated within histories can agree while the prediction for a pooled ancestry sample changes.
The reversal concerns an expected-value census with the stated pooling rules. It supplies an independent calculation
for an inference model that predicts actions correctly but misestimates the absolute reproductive consequences across
environments.
3.3.5
Descendant sampling reweights lineage paths and shared histories
In a realized tree with 3 leaves, a daughter of the founder has no further division before the census and its sibling has
2 daughters. The chronological leaf probabilities are 1
2, 1
4 and 1
4. The retrospective probability is 1
3 per leaf. At the
founder, the chronological chance of following the daughter that later divides is 1
2. The path to a sampled descendant
passes through that daughter with probability 2
3. Equation (11) gives a positive path divergence equal to 5
3 times the
natural logarithm of 2 minus the natural logarithm of 3. A terminal assay that gives all 3 cells the same label sees
identical label distributions under the protocols.
Now let a single assigned history yield that tree and an equally frequent history yield a tree whose founder divides once.
The probability of a path with 2 divisions is 1
4 when histories are chosen first and paths are sampled chronologically.
It is 1
3 when histories are chosen first and leaves are sampled retrospectively. It rises to 2
5 under pooled retrospective
sampling, because the larger tree supplies 3
5 of the pooled census. The counts are realized terminal headcounts in this
example. The previous expected-value projection used a declared reproductive-value unit.
65

## Page 67

In a separate survival control, the first daughter in the larger tree terminates before the census and its sister still divides.
The chronological survival probability is 1
2. Conditional on survival, chronological and retrospective sampling assign
probability 1
2 to each of the 2 live leaves. Before conditioning, the chronological law allocates 1
2 of its mass to the
terminated path, which has zero retrospective mass. Even perfect agreement among the surviving paths therefore leaves
a difference between these sampling laws.
3.3.6
Linked backgrounds reverse focal-allele selection at matched marginals
Take 2 loci with a first and second allele at each. The 4 expected outputs are 4 and 1 for the first focal allele in the first
and second backgrounds, respectively, and 2 and 2 for the second focal allele in the same backgrounds. In the coupled
input, a fraction 1
2 of the population carries the first allele at each locus and the same fraction carries the second allele
at each locus. In the repulsed input, the mixed combinations each have frequency 1
2. The models start with frequency
1
2 for each allele at each locus. Selection raises the first focal allele to 2
3 in the coupled population and lowers it to 1
3 in
the repulsed population. The reproductive weights are identical across the populations.
With recombination fraction 1
2, recombination before selection multiplies the initial linkage disequilibrium by the com-
plement of that fraction while preserving the input marginals.
The subsequent selected frequencies are
13
21 and
7
15,
respectively. When selection comes first, recombination preserves the selected frequencies of 2
3 and 1
3. The timing of the
stages changes the observed focal response. This is an analytical witness with specified output and transmission laws.
3.3.7
Allele transmission and inherited precision keep selection and transmission separate
The microbial single-generation selection and transmission changes are 0.057798165 and −0.00073394495 in allele fre-
quency. Their separate contributions recover the Price accounting of reproductive reweighting and subsequent mutation
within the same update.
The precision mean changes from 3.2 to 3.3699402, with Price covariance 0.16994019. Here controller precision is a
perfectly inherited carrier trait, and selection weights are enumerated arithmetic offspring factors. The example makes
the analytical distinction between an action score and reproductive success executable.
Under the separate stochastic transmission intervention, the selection contribution remains 0.16994019, while the trans-
mission contribution is −1.249004. The total mean-precision change is −1.0790639. Direct transport of the selected
distribution agrees with the sum of the Price contributions to within a signed residual of 2.220446×10−16. The reversal
follows from the declared transmission probabilities while the cue and action laws and the reproductive output map stay
fixed. This exact enumeration isolates the transmission contribution.
The microbial and precision controls instantiate different carriers but retain the same accounting discipline. In the first,
mutation changes the inherited allele distribution after selection; in the second, the expressed policy parameter is copied
clonally. Neither construction estimates causal selection from observational covariance. Measured reproductive units,
ancestry and transmission would be required to use the partition for that purpose.
3.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations
3.4.1
A conditional mean does not retain the Wright–Fisher count law
Retaining a conditional mean and retaining the full law on population states are different predictive commitments. The
finite demographic construction makes that distinction explicit before assessing its numerical sampler.
This distinction carries into population dynamics. The Wright–Fisher count law in Equation (13) retains stochastic
descendants even when their single-step conditional mean equals the deterministic selection–transmission update. Non-
linear normalization generally prevents iterating that conditional mean from recovering the multigeneration mean of
the random population. The count-chain and generator constructions preserve classical stochastic biology as part of the
extension.
𝔼[m/𝑁∣n] = 𝒗(n),
Cov(m/𝑁∣n) = diag(𝒗) −𝒗𝒗T
𝑁
,
𝒗= 𝒗(n).
(64)
66

## Page 68

The nonpositive cross-type covariances arise because all types share a fixed census. For a distribution of current counts,
total covariance adds the covariance of the conditional mean to the average within-state covariance.
An exact example spanning the first and second censuses makes the distinction observable at the level of a mean.
Consider 2 haploid individuals, no mutation, relative reproductive weights 2 and 1, and an initial focal frequency of 1
2.
The following display gives the first-census count law, followed by the second-census mean from averaging the nonlinear
update and the result of applying the update to the first-census mean.
𝑞(𝑥) =
2𝑥
1 + 𝑥,
𝑥0 = 1
2,
(Pr(𝐾1 = 0), Pr(𝐾1 = 1), Pr(𝐾1 = 2)) = ( 1
9, 4
9, 4
9),
𝑥1 = 𝐾1/2,
𝔼[𝑞(𝑥1)] = 20
27,
𝑞(𝔼[𝑥1]) = 𝑞( 2
3) = 4
5.
(65)
The discrepancy follows from nonlinear selection and finite sampling with fixed reproductive and observation laws.
With equal weights and identity transmission, Equation (64) makes each type frequency a martingale. Yet the conditional
expectation of the next census’s diversity, defined as the probability that a second independent draw with replacement
differs in type from a first draw, is the current diversity multiplied by the ratio of the census size less unity to the census
size. This follows by summing the conditional second moments. An unbiased frequency trajectory can therefore lose
diversity through sampling alone.
In that neutral, mutation-free chain with a focal type and its complement the boundary states are absorbing. From
each interior state there is a positive single-step probability of reaching a boundary, and a positive minimum of those
probabilities over the finite interior. Eventual absorption follows. The bounded frequency martingale then gives the
probability of focal fixation as its initial frequency. The conclusion uses the full latent process and its boundaries. When
a diffusion is used, the corresponding loss and fixation mass must be represented at the boundaries, alongside the interior
density (Zhao et al., 2013b). Recurrent mutation changes this boundary behavior.
A shared exposure can make the transmitted type law random even at a fixed ancestral count. If offspring draws are
independent conditional on that law, the next mean frequency is the exposure-averaged type law. Total covariance gives
the multinomial covariance evaluated at that mean plus the covariance of the exposure-specific laws multiplied by the
ratio of the census size less unity to the census size. Replacing the exposure by the mean law preserves the single-step
mean and can underestimate between-population dispersion. This consequence concerns a shared exposure within each
cohort.
The classical drift treatment makes the approximation issue explicit: a continuous frequency description is derived
under a large-population regime and declared reproductive assumptions (Kimura, 1955). The switching application
takes a different limit, propagating expected phenotype abundance conditional on a shared environment history. That
construction retains environmental randomness without simulating integer demographic loss. Neither limit inherits the
other’s extinction or fixation predictions.
The recovered object is a probability law on finite count states. A deterministic descendant-frequency map is the single-
step conditional mean, while the complete transition matrix propagates variation, covariance and endpoint absence. Its
agreement with the production sampler therefore checks a demographic mechanism that a mean trajectory alone cannot
validate. This result does not transfer fixation or extinction conclusions to a different census or limiting process.
3.4.2
Fixation ascertainment shifts neutral paths and exposes what aggregation loses
Start from a single focal copy in a neutral census of 3. Enumerating the count binomial gives the first row of Table 11
in the order of the focal count, from zero to 3 copies. The probability of eventual fixation from each next count is its
focal frequency by the neutral martingale. The likelihoods for the deadline at generation 2 come from the probability
of drawing 3 focal offspring in the remaining census. Equation (16) gives the 3 laws.
67

## Page 69

Table 11: Next-census neutral count laws before and after fixation ascertainment. Evidence is the probability of the
stated conditioning event from the declared initial census. Mean frequency is the conditional expectation of the next
focal frequency under each sampling rule.
Sampling rule
0
1
2
3
Evidence
Mean freq.
Every cohort
8/27
12/27
6/27
1/27
1
1/3
Eventual fixation
0
4/9
4/9
1/9
1/3
5/9
Fixation by generation 2
0
4/29
16/29
9/29
29/243
21/29
The expected next frequency rises from 1
3 without ascertainment to 5
9 for eventual fixers and 21
29 for lineages fixed by
generation 2. The reproductive law is neutral in all 3 rows. Indeed, no single Wright–Fisher binomial row can have
zero probability of loss and positive probability on the interior counts. At an interior neutral frequency, conditioning
on eventual fixation weights each binomial mass by the ratio of its focal count to the unconditional mean count.
The resulting count has the law of a guaranteed focal slot plus a binomial draw over the remaining slots.
This is
a representation of the conditioned law (Shafiey and Waxman, 2017).
If the guaranteed slot is chosen uniformly,
conditioning on its identity makes the slot indicators independent. Across those choices, their conditional means are
negatively correlated because the same choice cannot designate distinct slots. The resulting focal-indicator covariance
is the negative square of the alternative-type draw probability divided by the square of the census size. They remain
exchangeable, while the original conditional independence of slots given the current count has been lost.
This same chain supplies an exact scale comparison. Read out only whether the census is segregating or absorbed,
grouping the interior counts together and grouping counts zero and 3 together. From either interior count the next
census is segregating with probability 2
3. The absorbed block remains absorbed. The dynamics therefore close exactly on
the retained states, and starting at either interior count gives the same coarse path law. Each start gives absorption by
generation 2 with probability 5
9. For the terminal fixation assay, the corresponding event probabilities are
29
243 and 106
243.
The assay distinguishes the endpoints in the same absorbed block. An exact coarse transition can predict absorption and
still lose the event likelihood needed for the fixation posterior. This is a classical count-chain instance of the separate
transition and observation conditions used in the renormalization comparison.
3.4.3
The same expected family size can imply different genealogies
Compare 3 haploid rules for 4 parents and 4 offspring slots. Assigning exactly a single offspring to each parent gives
same-parent probability 0. Independent uniform parent draws give 1
4. Choosing a uniformly random set of 2 parents,
assigning 2 offspring to each chosen parent and randomly permuting the slots gives 1
3. Each rule gives every parent an
expected descendant count of unity and the same marginal parent probability for an individual slot. The rate of pair
coalescence differs because the second factorial moment of family size differs across rules (Cannings, 1974) (Sjödin et al.,
2005). Highly skewed offspring distributions can yield coalescent processes that differ from the standard one under
suitable scaling (Eldon and Wakeley, 2006). A single-step pair-coalescence probability identifies only a single factorial
moment of the family-size law, and no multigeneration effective size follows until an ancestral process and time scaling
are supplied. A realized family vector also gives the same-parent probability for 3 distinct slots without any simulated
genealogy:
Pr(𝐽1 = 𝐽2 = 𝐽3 ∣(𝐹𝑖)𝑖) = ∑𝑖𝐹𝑖(𝐹𝑖−1)(𝐹𝑖−2)
𝑁(𝑁−1)(𝑁−2)
.
(66)
Family sizes 3, 1, 1, 1 and 2, 2, 2, 0 have the same pair probability, 1
5 and 1
5, while their 3-slot probabilities are
1
20 and
0. The third factorial moment therefore distinguishes a concentration of descendants that the pair statistic cannot.
Under conditional independent allocation, randomness in the common parent vector can only add to pair concentration
relative to independent draws from its mean vector. A measured excess alone does not distinguish shared history from
directly dependent allocation. Family-size data and histories measured separately within each cohort can constrain
those alternatives. The reciprocal of a single-generation pair probability, when positive, is a match to a uniform parent
pool for that statistic. A population-wide effective size across generations requires a genealogy and a justified time
scaling (Sjödin et al., 2005).
68

## Page 70

3.4.4
Replicate censuses recover the enumerated count law
The small-population experiment enumerates 28 count states and compares its finite-horizon marginal law with 4096
production-sampler populations. Dividing the enumerated endpoint covariance by the replicate count gives the covari-
ance of the sample mean. The square roots of its diagonal entries give the exact standard errors. Sampled covariance
is retained separately for inspection.
Exact probabilities of type absence at the endpoint and their sampled frequencies are compared in Table 46.
The largest absolute standardized discrepancy among the mean type frequencies is 2.6466. Absence frequencies are
separate summaries with their own binomial standard errors, and a joint diagnostic would need to account for dependence
among coordinates. This is a numerical diagnostic from the configured random realization, not a biological effect size or
a calibrated hypothesis test. Exact and sampled endpoint absence remain finite-time probabilities under the declared
mutation process.
Figure 4 compares the matched-type marginal of the endpoint count law, the 3 type means, and the 3 absence proba-
bilities with sampled frequencies. It distinguishes discrepancies in means from discrepancies at individual counts. The
enumerated joint census law has 28 support points. Across all of them the total variation between the exact law and
the sampled census frequencies is 0.032385, against 0.028243 expected from sampling alone for independent populations
drawn from the exact law. The squared Mahalanobis distance of the sampled mean frequencies from their exact means,
using the exact covariance of the sample mean on the free coordinates, is 8.5198. This joint diagnostic accounts for
dependence among type frequencies, and under a normal approximation its reference is a chi-square distribution with
2 degrees of freedom, whose upper-tail probability at this value is 0.0141. The configured realization therefore sits in
the tail for the means while its joint census frequencies can be compared with their sampling baseline. This describes a
single seeded ensemble and is not a calibrated test.
The benchmark separates the numerical error of a sampler from the biological adequacy of its count law.
A real
population would need an appropriate reproductive census, mutation or migration information, and evidence that the
stated replacement process is a useful approximation. The synthetic count-chain comparison evaluates none of those
empirical assumptions automatically.
3.5
Lande–Arnold selection gradients and the inherited response
3.5.1
A selection association does not identify the inherited response
The Price accounting result also locates the additional assumptions behind quantitative-genetic prediction. Unbiased
mean transmission of additive breeding values reduces the inherited response to a selection covariance (Robertson, 1966).
A phenotypic regression supplies a descriptive gradient. Predicting inherited response by multiplying that gradient by
the genetic covariance matrix additionally requires the genetic residual covariance to vanish. Equation (20) keeps these
statements distinct (Lande and Arnold, 1983).
A counterexample quantifies the gap. Take a scalar phenotype equal to the sum of independent centered terms, an
additive breeding value and an environmental deviation, each taking values −1 and 1 with equal probability.
Set
relative fitness to a baseline of unity plus the environmental deviation times 1
2. The phenotypic selection differential is 1
2
and the phenotypic variance is 2, so the regression gradient is 1
4. The breeding value has variance 1 and is independent
of relative fitness. Its actual selection covariance is 0. The genetic residual covariance is −1
4 and cancels the positive
breeder prediction 1
4.
The same residual logic applies to direct parent–offspring records. Project the conditional descendant trait mean on the
scalar parental trait under the unselected parental law. Suppose that every contributing ancestral state with the same
phenotype also has the same conditional descendant mean under the transmission kernel. Then the difference between
the expected descendant mean and the unselected parental mean is the unweighted parent–offspring mean shift plus the
projection slope times the phenotypic selection differential, with a covariance correction for the projection residual.
𝑚(𝑧) = 𝑎+ 𝑏𝑧+ 𝑟(𝑧),
Cov(𝑧, 𝑟(𝑧)) = 0,
Δ̄𝑧= 𝔼[𝑚(𝑧) −𝑧] + 𝑏𝑆+ Cov(𝑤𝑟, 𝑟(𝑧)).
(67)
69

## Page 71

0
2
4
6
Matched count
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
0.40
Probability
A  Matched-type endpoint law
Exact (green, circles)
Sampled (red, hatched)
0
2
4
6
8
Generation
0.28
0.30
0.32
0.34
0.36
Frequency
B  Mean frequencies
matched
uninformative
reversed
matched
uninformative
reversed
Inherited type
−3
−2
−1
0
1
2
3
Sampled − exact (in MCSE units)
C  Endpoint mean difference
matched
uninformative
reversed
Inherited type
0.0
0.2
0.4
0.6
0.8
1.0
Probability of absence
D  Endpoint absence
Exact (green, solid)
Sampled (red, hatched)
Exact population validation: N=6, generations=8, R=4096
B uses a zoomed frequency scale. Solid lines show exact means; open markers show sampled means.
C scales endpoint differences by the exact Monte Carlo standard error (MCSE).
Figure 4: Independent validation against an enumerated finite-population law. In A and D, green marks the enumerated
reference and red hatching marks sampled census outcomes. Mean trajectories compare exact expectations with repli-
cate means. Standardized endpoint discrepancies use the exact marginal Monte Carlo standard error, while absence
probabilities refer to the finite endpoint. Population size is 6, initial counts are [2, 2, 2], the horizon is 8, and the
ensemble contains 4096 populations.
70

## Page 72

The residual is orthogonal to the trait by construction. It can still covary with fitness through a nonlinear dependence
on phenotype. This specialization of Price accounting identifies why a parent–offspring slope and the additive genetic
interpretation of heritability require different evidence (Heywood, 2005).
The Gaussian stabilizing-selection and exponential-tilt settings recover the supplied classical response formulas under
their respective distributional assumptions, as recorded in Equations (22) and (23).
The finite inherited-precision
example instead uses explicit clonal transmission and finite Price accounting. Connecting an inference parameter to re-
production can therefore retain conventional evolutionary mechanisms without assigning that parameter an unsupported
additive-genetic interpretation.
The biological examples instantiate the selection, transmission, and covariance relations developed in the analytical
concordance. Constructed populations make reproductive weights, inherited values, and sensory hypotheses explicit,
so their computed responses show how those relations compose with an active-inference controller. All observations in
these demonstrations are generated from the declared models and parameters.
3.5.2
A genetic rank constraint limits the cross-environment response
Equation (21) supplies a counterexample to reasoning separately from the local gradients. Suppose the additive breeding
values in each environment are the same centered unit-variance variable and independent environmental deviations give
the phenotypes full-rank covariance. In the Gaussian exponential-tilt setting, use equal and opposite gradients across
the environments. The common breeding value then cancels from the log reproductive weight. The inherited means
remain unchanged despite nonzero directional phenotypic gradients. With the first gradient alone, the inherited means
shift by the same amount. The contrast between them remains fixed even in that case (Via and Lande, 1985).
This analytic witness fixes the genetic rank and changes the supplied gradient. A cue intervention can strongly change
expressed behavior while leaving the inherited contrast fixed. An additional perturbation that distinguishes controllers
at the same expressed response would need to target observations with different predictions under their respective policy
or memory models.
3.5.3
Scalar and correlated responses are evaluated from their classical formulas
The phenology breeder and Robertson responses are −0.576 and −0.576 days. These are evaluations of the corresponding
analytic expressions under the declared additive, Gaussian construction.
The multivariate inherited response is foraging investment 0.12 and reproductive allocation −0.045 standardized units,
compared with foraging investment 0.12 and reproductive allocation 0 under diagonal genetic covariance. This contrast
illustrates why a phenotypic selection differential and an inherited response require different covariance information.
Figure 5 places the analytic controls on their respective biological units, including the transmission intervention at fixed
forager weights.
3.5.4
Finite-cohort simulations connect the analytic responses to sampling and inheritance
The phenology response mean is −0.57874125 days with Monte Carlo standard error 0.0026485241 days. The mean
full-minus-diagonal trait response is foraging investment 0.0001244618 and reproductive allocation −0.044695301, with
paired Monte Carlo standard error foraging investment 0.00067797449 and reproductive allocation 0.00055526411 in
standardized trait units. These simulations connect the analytic expressions to explicit sampling and inheritance mech-
anisms; their standard errors quantify estimation of simulation means (Morris et al., 2019).
The minimum and median effective parent counts are 3183.9455 and 3224.4733 for phenology, and 3716.9678 and
3743.5732 across multivariate arms. These diagnose concentration of reproductive weights within each generated cohort.
For the distinction between dispersion across populations and Monte Carlo uncertainty about the mean, compare the
bands, intervals and exact-law references in Figure 6.
The individual-level flowering and breeding-value views connect phenotype selection and inherited covariance to the pop-
ulation summaries. The cue-cost surfaces then hold behavior fixed while changing reproductive consequences, exposing
the separate roles of inference and the reproductive bridge.
71

## Page 73

0
5
10
15
20
25
30
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Allele frequency
A  Microbial stress tolerance
Selection + mutation
Selection only
Neutral + mutation
Parents
Selected
Offspring
Stabilizing selection; Rbreed = h2S
16
17
18
19
20
Mean date (days)
B  Plant flowering date
Environmental optimum
Foraging
investment
Reproductive
allocation
Full genetic covariance versus diagonal control
−0.05
0.00
0.05
0.10
0.15
Response (standardized trait units)
C  Correlated life-history traits
Gβ
diag(G)β
0
2
8
0.0
0.5
1.0
Mean offspring
D1  Clonal foragers
0
2
8
Inherited policy precision
0.0
0.5
Frequency
D2  Selection and transmission
Transmitted
Parents
Clonal
4 biological settings for selection and inheritance
Synthetic settings and analytical predictions
Figure 5: Synthetic recovery of selection and inheritance relations. Microbial controls separate selection and transmis-
sion. Plant phenology separates selected parents and inherited offspring means. A diagonal-covariance control isolates
correlated inherited responses. The forager panel compares clonal offspring with the stochastic transmission intervention
(diamonds) at fixed enumerated reproductive weights.
72

## Page 74

0
10
20
30
40
50
60
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Frequency
A  Microbial stress-tolerance allele
Selection + mutation
Analytical reference (solid)
Selection only
Neutral + mutation
0
10
20
30
40
50
60
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Carrier frequency
B  Inherited forager policy precision
Precision 0
Analytical reference (solid)
Precision 2
Precision 8
−0.75 −0.70 −0.65 −0.60 −0.55 −0.50 −0.45 −0.40
Offspring minus parental mean (days)
0
10
20
30
40
50
Replicate populations
C  Inherited flowering-date response
Analytical target (solid)
Replicate mean (dashed)
−0.05
0.00
0.05
0.10
0.15
Offspring minus parental mean (trait units)
Foraging
investment
Reproductive
allocation
D  Correlated trait inheritance
Analytical target
Full genetic covariance
Diagonal control
Selection and inheritance across 512 simulated populations
Microbes N=1000  ·  Foragers N=1000  ·  Trait cohorts N=4096
Bands and wide bars cover the central 95% of populations. Solid thin lines are deterministic references; dashed lines are simulated means.
In D, points show means ± 1 Monte Carlo SE and black ticks mark analytical targets.
Figure 6: Replicated synthetic populations with explicit sampling units. Microbial and forager bands describe realized
population dispersion; thin solid curves are deterministic recursions and dashed curves are simulated means.
The
flowering histogram shows inherited responses, while trait intervals and point error bars distinguish replicate dispersion
from Monte Carlo uncertainty in the mean. Analytic predictions remain separate reference marks.
73

## Page 75

The cohort distributions and the enumerated cue–cost responses in Figure 7 show which features of the preceding
population summaries depend on individual selection, inherited covariance, or the chosen reproductive bridge.
10
15
20
25
30
Flowering date (days)
0.000
0.025
0.050
0.075
0.100
0.125
0.150
0.175
Density per day
A  Selection differs from inheritance
Parents
Selected parents
Offspring
−2
−1
0
1
2
Foraging investment
−2.0
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
Reproductive allocation
B  Parental breeding values
Parent mean
Selected breeding mean
0.0
0.2
0.4
0.6
0.8
1.0
Cue strength (1 = configured likelihood)
0.00
0.05
0.10
0.15
0.20
Additional final-action cost (log units)
C  Native GNN cue–cost response surface
0.00
0.05
0.10
0.15
0.20
Additional cost at cue strength 1
1.05
1.10
1.15
1.20
1.25
1.30
Arithmetic mean offspring
D  Carrier offspring trade-offs
Precision 0
Precision 2
Precision 8
−0.1
0.0
0.1
Offspring gain, high minus low
Biological mechanisms and ecological sensitivity
Synthetic observations; explicit inheritance; actual native GNN action scoring
A–B: first predeclared replicate, 4096 individuals (not pooled replicates).
C–D: exact episode enumeration; cost changes offspring output after behavior is chosen.
Figure 7: Mechanistic readouts generated from retained synthetic arrays. Flowering distributions distinguish original
parents, selected parents, and offspring. The breeding-value cloud retains simulated additive values and their selected
mean. Cue-cost surfaces and carrier-specific reproductive curves hold behavior fixed under the cost intervention; the
active-inference forager’s behavior comes from the categorical A, B, C, and D tables of the authored GNN model model
s/biological_forager.md, scored by the native GNN posterior and action-score operators. Individual cohorts, exact
episode surfaces, and replicate populations provide distinct evidence units.
The analytical and sampled comparisons retain different evidential roles. The Gaussian expressions describe the supplied
population law; finite cohorts realize explicit parent weighting and clonal transmission under that law. Their discrepancy
and sampling variability therefore do not identify an empirical genetic covariance. The biological extension would need
inheritance data and environmental controls that discriminate a phenotypic association from a transmitted response.
74

## Page 76

3.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments
3.6.1
Census and environmental history set the growth target
The growth values reported in this section are expected log total abundance per generation over the declared window of
8 generations. They are compared with, not identified with, the long-run Kelly and Cohen growth criteria. Products of
environment-dependent projection matrices are the classical model of stochastic population growth and its long-run rate
(Tuljapurkar and Orzack, 1980). The reported expectation depends on initial composition and horizon, and a long-run
rate would require a separate limit with convergence examined across horizons and starting compositions. The target is
the expected logarithm of conditional mean abundance in a large cohort, which bypasses the possibility of zero offspring
in a finite branching population; finite demography would need a separate survival estimand.
The analytical construction retains nonnegative offspring matrices with positive total output for each occupied input
composition along a shared environmental history. Individual matrix entries may be zero, as in the static and always-
switch cue-blind controls. Only the total abundance entering each logarithm must remain strictly positive. Averaging
private cues and action draws within a cohort gives conditional abundance propagation; averaging log total abundance
over environmental histories then gives the declared finite-horizon target. These operations do not identify an asymptotic
growth exponent, an integer-population survival probability, or a universal best strategy. Arithmetic episode output
and an expected-log objective remain distinct even when they use the same controller. A benchmark with phenotype
composition externally reset to a fixed mixture each generation has a scalar multiplier given by the mixture-weighted
offspring yield. The expectation of its per-generation log multiplier depends only on the environmental marginal when
that marginal is stationary. In the inherited-composition model, environmental persistence can affect expected growth
even at fixed marginal frequencies because composition and current environment can be dependent.
A scalar comparison isolates the growth criterion. A variable strategy uses 1
4 and 4 as the multipliers in 2 equiprobable
environments. A constant strategy uses 3
2 in each. The arithmetic mean ranks the variable strategy higher, while the
geometric mean ranks the constant strategy higher.
𝑅var ∈{ 1
4, 4} equiprobably,
𝑅const = 3
2,
𝔼[𝑅var] = 17
8 > 3
2 = 𝔼[𝑅const],
exp(𝔼[log 𝑅var]) = 1 < 3
2 = exp(𝔼[log 𝑅const]).
(68)
The reversal occurs without a controller or a transmission difference. In the implemented switching process, phenotype
inheritance makes the multiplier depend on the current composition as well as the environmental state. The finite-
horizon history law therefore determines how multipliers compound (Lewontin and Cohen, 1969).
3.6.2
The cue-conditioned contrast with blind diversification varies across regimes
The switching study compares cue-conditioned policies in a population whose inherited phenotype affects growth under
a shared environment history.
Exact finite-history evaluation and independent scalar recursion agree to maximum
error 3.33067 × 10−16.
The Monte Carlo means differ from exact finite-horizon expectations by at most 0.0242042
in log abundance per generation; the largest standardized discrepancy is 2.51123 in its own estimated Monte Carlo
standard-error units. That diagnostic is neither an empirical effect size nor a calibrated significance test.
Across the regimes in Table 67, the exact contrast between the best cue-conditioned and best cue-blind grid choices
ranges from −0.275394 to 0.407491. The candidates are selected using their exact finite-horizon expectations, then
evaluated on shared sampled histories for paired uncertainty. This is a controlled comparison of specified strategies
from different policy classes. The supplementary table also reports the access contrast, in which the informed class
may ignore the cue and is therefore never worse than the best tested cue-blind policy. A finite-grid maximum and
a favorable regime do not identify an optimal sensing mechanism across ecologies, nor an asymptotic lineage growth
exponent (Cohen, 1966) (Levins, 1962) (Rivoire and Leibler, 2011).
The neutral-growth residual is 2.22045 × 10−16; zero-precision recovery has residual 0 and uninformative-cue recovery
1.11022 × 10−16. The preference-only and EFE policies agree to 5.20417 × 10−18 because their information term is
action-invariant here. These recovered cases give the generalization identifiable classical boundaries, including a case
with no distinct epistemic policy effect.
75

## Page 77

Figure 8 situates the best-grid comparison within the declared persistence and reliability settings and locates the paired
sampling contrasts.
3.6.3
Posterior, free-energy, and policy identities hold in the switching model
Posterior versus likelihood-selection residual is 1.11022 × 10−16, and supported posterior VFE attainment residual is
1.11022×10−16. Exponential policy-selection recovery has residual 1.11022×10−16, with raw-score shift residual 1.11022×
10−16. Expected external output from the agent action/state joint agrees with its policy-weighted conditional calculation
to 2.22045 × 10−16. These controls compare generative inference with the independent mathematical constructions in
Equations (4)–(6).
The output-factorization control is an arithmetic check under the agent-predictive law with the cue posterior supplied
as its initial state. The physical abundance comparison uses the separately specified environment and offspring map.
Their distinction is an analytical result of the interface, not a defect repaired by choosing a favorable regime. Empir-
ical application would need switching and reproduction measured under the same environmental-history and census
definitions.
3.6.4
Held-out scores rank leaving rules on measured foraging records
This section reports a behavioral comparison on public records collected by others (Webb et al., 2025a).
It scores
descriptive leaving rules on held-out decisions.
It does not test inheritance, reproduction or fitness, and the cue-
dependent and belief-state rules are simple hazard models, not the discrete controller of the population studies. The
belief-state rule takes its levels, prior and emission from a categorical belief authored as a GNN file and evaluates the
closed form of its posterior on tables extracted from that file. Native GNN conditioning is checked against the closed
form in a separate audit and is not called in the reported fits. The current-rate estimate of the rule differs from the
continuous Gamma posterior by at most 2.44×10−7 events per second at the decay constants examined. The comparison
covers 383026 decisions from 19258 patches in 402 sessions of 8 mice, and Table 12 gives the scores.
Within animal, the rule with the lowest held-out log loss is belief-state reward rate, at 0.17733 nats per decision. Its loss
is lower than that of each of the 4 other rules in all 8 animals, with no ties, and the exact sign test with a nondirectional
alternative over animals gives p at most 0.0078 for every rule, against a smallest attainable value of 0.0078 with 8 animals.
The next rule is time since last reward, worse by 0.00795. Its paired standard error is 0.00068 when clustered by session,
a ratio of 11.6, and 0.00052 when clustered by animal. The excess over the best rule is more than 2 session-clustered
standard errors for each of the 4 other rules, and the weakest, constant hazard, is worse by 0.02206, a ratio of 24.6.
With a held-out animal and pooled parameters, the best rule is belief-state reward rate at 0.17713, with lowest loss for
every animal. The next is time since last reward, worse by 0.00777 with a session-clustered paired standard error of
0.00068, and the same separation criterion holds for each of the 4 other rules.
The standard errors treat sessions as independent and ignore the variance of the fitted parameters, although the sessions
are nested in 8 animals. The word separated is descriptive and is not a test. The animal-level counts and the sign test
are the primary robustness evidence, and they rest on 8 animals, so they say nothing about mice in general.
Table 12: Held-out scores of 5 leaving rules on freely moving patch-foraging records. Log loss is nats per decision within
animal. Excess is the loss above the best rule of the same design with its session-clustered paired standard error, and
the best rule is marked. Calibration error is the decision-weighted mean absolute gap between predicted and observed
leave rates in the within-animal folds, and a rule whose forecasts barely vary can have a low value because it has little
resolution. Median-stay error is the patch-weighted mean absolute gap between simulated and observed median stay
over environments.
Rule
Log loss
Excess over best
(SE)
Brier
Excess, across an
imals (SE)
Calibration
error
Median-stay
error (s)
constant hazard
0.19939
0.02206 (0.00090)
0.04776
0.02223 (0.00088)
0.0001
2.67
elapsed time
0.19038
0.01305 (0.00065)
0.04746
0.01309 (0.00060)
0.0219
2.26
time since last
reward
0.18528
0.00795 (0.00068)
0.04676
0.00777 (0.00068)
0.0141
1.55
recent reward cue
0.19769
0.02036 (0.00091)
0.04762
0.02110 (0.00090)
0.0003
2.44
76

## Page 78

Rule
Log loss
Excess over best
(SE)
Brier
Excess, across an
imals (SE)
Calibration
error
Median-stay
error (s)
belief-state reward
rate
0.17733
best
0.04596
best
0.0049
1.66
The ranking was repeated under 4 changes of design, and Table 13 summarizes them together with 2 reference compu-
tations that measure the discretization and are not changes of design. With the flagged outliers kept, the best rule is
belief-state reward rate, lowest for every animal. With the earlier sessions included, from session 22, it is belief-state
reward rate, lowest for every animal. Under forward-chaining folds it is belief-state reward rate, lowest for every animal.
In the belief-rule prior grid the belief-state rule is the best rule in every cell, and the best rule of each cell is lowest
for at least 8 animals. The best rule matches that of the primary design in every change of design. The excess of the
runner-up over the best rule ranges across the grid from 0.00740 to 0.01147. With the continuous Gamma posterior
in place of the discretized belief, the best rule is belief-state reward rate, lowest for every animal, the held-out loss of
the belief-state rule changes by 1.17 × 10−10 nats per decision, and no held-out logit differs by more than 2.14 × 10−6.
This analysis is a reference for the discretization rather than an independent change of design, so its agreement with
the primary best rule is expected. With grids of 48, 192 and 384 levels in place of the authored 96, the belief-state rule
is the best rule in every grid and its held-out loss changes by at most 3.58 × 10−9 nats per decision. The largest relative
error of the current-rate estimate against the continuous posterior is 0.000292 on the grid of 48 levels and 6.18×10−6 on
the grid of 384 levels, and the largest held-out logit difference from the authored grid is 8.92 × 10−5, against 2.01 × 10−6
for the finest grid. The error of the finer grids no longer falls with the number of levels, because the lower rate bound
of the grid sets it. The best rule matches that of the primary design in every reference computation.
Table 13: Sensitivity of the held-out comparison. Each row refits and rescores every rule, except the belief-rule prior
grid, the grid-size row and the continuous-posterior row, which refit the belief-state rule alone. Runner-up excess is
the loss of the second-best rule above the best rule with its session-clustered paired standard error, and the grid and
grid-size rows give its range over cells. The sign test is exact, with a nondirectional alternative, over animals.
Analysis
Decisions
Best rule
Animals
won
Runner-up excess
(paired SE)
Runner-up sign-te
st p over animals
Within animal, primary
design
383026
belief-state reward rate
8
0.00795 (0.00068)
0.0078
Across animals, primary
design
383026
belief-state reward rate
8
0.00777 (0.00068)
0.0078
Residence outliers kept
383679
belief-state reward rate
8
0.00677 (0.00065)
0.0078
Sessions from the early
range included
408645
belief-state reward rate
8
0.00861 (0.00080)
0.0078
Forward-chaining folds
315079
belief-state reward rate
8
0.01938 (0.00177)
0.0078
Belief rule with the
continuous Gamma
posterior
383026
belief-state reward rate
8
0.00795 (0.00068)
0.0078
Belief-rule prior grid, 9
cells
383026
belief-state reward rate
8
0.00740 to 0.01147
0.0078
Belief-rule grid of 3 other
sizes
383026
belief-state reward rate
8
0.00795 to 0.00795
0.0078
Calibration separates rules that rank decisions well from rules whose probabilities can be read as rates. The constant-
hazard rule is not perfectly calibrated here: its calibration error is 0.000069 and is not exactly zero, because its forecast
takes 40 distinct values across the fits. Among the 4 rules whose forecasts vary within a fit, recent reward cue has the
smallest calibration error, 0.0003, and elapsed time the largest, 0.0219. The best-scoring rule is not the least calibrated
of them. Ordered from the smallest error, it ranks second of the 4, at 0.0049, which is 15.8 times the error of recent
reward cue. A low error does not make forecasts usable as rates when they hardly move: the forecasts of recent reward
cue fall in 4 of the 9 bins and those of the best-scoring rule in 8, so part of that low error reflects low resolution. In
the highest bin holding at least 1000 decisions, the best-scoring rule overpredicts, predicting 0.173 and observing 0.130,
77

## Page 79

Match
Mismatch
Mismatch cue
0.0
0.2
0.4
0.6
0.8
1.0
Switch probability
A  Native GNN switching policy
Precision 0
Precision 2
Precision 8
0.5
0.7
0.9
World cue reliability (model fixed)
0.0
0.1
0.2
0.3
0.4
0.5
Expected log abundance per step
B  Cue value at persistence 0.5
Native, highest precision
Blind, fair switching
Cue-based greedy
0.5
0.7
0.9
World cue reliability (no cost)
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
Log growth difference per step
C  Best native minus blind grid
Persistence 0.2
Persistence 0.5
Persistence 0.9
0.00
0.25
External switching cost
0.0
0.1
0.2
0.3
0.4
0.5
Expected log abundance per step
D  Cost at persistence 0.9, cue 0.9
Phenotype switching under shared environmental histories
B and D share the exact growth scale and strategy key. C shows exact lines and paired means ±1.96 MCSE.
The cue-based greedy series nearly coincides with the top native series.
T=8 steps, 512 sampled histories, 256 enumerated histories. The offspring law is external to GNN utility.
Figure 8: Phenotype switching in a synthetic population with shared environmental histories. A shows native switching
probabilities under a fixed controller generative model. B and D compare the highest-precision native controller, fair
cue-blind switching and a greedy cue rule using exact expected log abundance per generation. C compares the best
native and cue-blind grid policies at zero cost. Its error bars show paired Monte Carlo means plus or minus 1.96 standard
errors across shared environment histories. The abundance process uses a large-cohort approximation.
78

## Page 80

while the least calibrated rule overpredicts, predicting 0.328 and observing 0.100. Figure 9 shows the loss comparison,
the calibration curves and the simulated medians together.
For the simulated-median check over 18 environments, the smallest error, 1.55 s, belongs to time since last reward. The
rule with the best held-out log loss ranks second on this error, at 1.66 s, and the largest error, 2.67 s, belongs to constant
hazard. Decision loss and median-stay error answer different questions, so the orderings need not agree. The check
simulates from cross-fitted point estimates. Between 0.40 and 0.49 of simulated patches are censored at the recorded
exit, and the extension of 60 s without further rewards sets their medians. The variant that stops at the recording gives
errors from 1.56 to 2.73 s across the rules. The variants agree within 0.07 s for every rule, the largest absolute gap
between their errors, and they order the rules identically. The variant that stops at the recording is biased toward the
observed median by construction, because it cuts every simulated stay at the recorded exit.
Recovery shows what this trial structure can distinguish in simulation, as Table 14 reports. It is conditional on the
recorded rewards and exits and on the parameters fitted to the recorded decisions. Across generating rules, the fraction
of animal-level refits that select the generating rule is 0.85, with a standard deviation of 0.06 over 8 replicates, from
0.78 to 0.95. The highest share, 1.00, belongs to time since last reward, recent reward cue and belief-state reward rate,
and the lowest, 0.47, to constant hazard. Data from the weakest rule most often select time since last reward, in share
0.17. The empirically best rule is selected in 74 refits overall, and a fraction 0.86 of those come from data that rule
generated. That precision gives each of the 5 generating rules equal weight, since each has the same number of refits,
and it holds the generating parameters at the values fitted to the recorded decisions, so it is not the probability that
the recorded data came from that rule. Of 1664 fits of the belief-state rule in the recovery stage, 459 ended at a bound,
a share of 0.28, and these fits stay in the selection. A generating share below unity means that data from the rule
can favor another rule on held-out sessions, so a win by that other rule is weaker evidence. Between 0.40 and 0.49 of
simulated stays are censored at the recorded exit, and the least precisely recovered parameter is reward 2 back of the
recent reward cue rule, with relative error 0.22.
Table 14: Rule recovery from simulated stays. Rows give the generating rule, columns give the rule with the lowest
held-out loss in the refit, and entries count animal-level refits. Column heads abbreviate the rules: constant hazard,
elapsed time, time since last reward, recent reward cue, and belief-state reward rate. The last column gives the range
over replicates of the share correct.
Generating rule
Constant
Elapsed
Last rewar
d
Cue
Belief
Share corr
ect
Range
constant hazard
30
7
11
6
10
0.47
0.38 to
0.75
elapsed time
0
51
13
0
0
0.80
0.50 to
1.00
time since last reward
0
0
64
0
0
1.00
1.00 to
1.00
recent reward cue
0
0
0
64
0
1.00
1.00 to
1.00
belief-state reward rate
0
0
0
0
64
1.00
1.00 to
1.00
Convergence is reported for every stage. Of 9640 fits, 280 belong to the primary design, 560 to the sensitivity analyses
that refit every rule, 320 to the belief-rule prior grid outside its primary cell, 160 to the grids of other sizes and the
continuous reference of the belief-state rule and 8320 to refits to simulated stays. The primary, sensitivity, grid and
belief-analysis groups, 1320 fits in all, are fits to the recorded decisions. A total of 459 fits ended at a bound: 0 in the
primary design, 0 in the sensitivity analyses, 0 in the prior grid, 0 in the grids of other sizes and the continuous reference
and 459 in refits to simulated stays. By rule, the counts at a bound are 0 of 1832 fits for the constant hazard rule, 0
of 1832 for the elapsed time rule, 0 of 1832 for the time since last reward rule, 0 of 1832 for the recent reward cue rule
and 459 of 2312 for the belief-state reward rate rule. A total of 13 fits needed extra starts: 0 for the constant hazard
rule, 10 for the elapsed time rule, 1 for the time since last reward rule, 2 for the recent reward cue rule and 0 for the
belief-state reward rate rule.
79

## Page 81

constant
hazard
elapsed
time
time since
last reward
recent reward
cue
belief-state reward
rate
0.000
0.005
0.010
0.015
0.020
Excess (nats per decision)
A  Held-out log loss relative to the best rule
Within animal, folds of sessions
Across animals, each held out in turn
0.0
0.1
0.2
0.3
0.4
0.5
0.6
Predicted probability per bin
(marker size grows with decisions in the bin)
0.0
0.1
0.2
0.3
0.4
0.5
0.6
Observed frequency
B  Calibration of the leave probability
6
8
10
12
14
16
Observed median stay (s)
6
8
10
12
14
16
Simulated median stay (s)
C  Median stay by environment
Behavioral comparison of leaving rules on public foraging records
constant hazard
elapsed time
time since last reward
recent reward cue
belief-state reward rate
Equal predicted and observed
Figure 9: Held-out comparison of leaving rules on public freely moving patch-foraging records. A shows excess log
loss over the best rule of each design, with standard errors clustered by session. B shows calibration curves from the
within-animal folds, and a rule that predicts a single probability within each fit appears near a single point. C compares
the observed median stay in each environment with the median simulated beyond the recording. The 3 rules whose
forecasts reach 0.15 (elapsed time, time since last reward and belief-state reward rate) predict leaving more often than
observed in every such bin with enough decisions, by up to 0.228 for the elapsed time rule, and the other 2 rules have
no such bin. In the 5 environments with the longest observed medians, every rule simulates a shorter median than
observed, by 1.8 to 9.1 s. Error bars in A are the paired standard errors. In B the marker size grows with the number
of decisions in a bin. Each rule has its own marker shape, and a shared legend serves B and C.
80

## Page 82

The comparison has limits that the scores do not remove. The authors of the records compared different model classes, a
hierarchical Bayesian model with a dynamic prior, the marginal value theorem (Charnov, 1976) and heuristic rules, under
different inclusion rules. The rules here are descriptive hazard summaries fitted to leave decisions, and the belief-state
reward rate rule is a misspecified stand-in for their model, because delivered rewards are not Poisson events and depend
on licking. Nothing here confirms or refutes their conclusions. Only the belief-state rule receives the cumulative count
of rewards, which it combines with the exposure time, so the comparison cannot separate the form of the posterior
from the count information it carries. A good score does not show that animals compute that posterior or that an
active-inference controller is at work. The result concerns these mice under this task only. A single parameter vector is
fitted per animal across environments, and no rule receives the parameters of the environment.
3.7
Generative filtering, precision learning, and synaptic adaptation
3.7.1
Filtering, parameter adaptation, and structural intervention remain distinct
The recovered inference relation conditions a finite hidden-state law on a specified observation model. Parameter and
contact updates alter the model evaluated at later times; they are additional mechanisms rather than consequences of
posterior normalization. Thus a conditional predictive improvement can establish the behavior of the declared composite
intervention while leaving integrated parameter evidence and a biological learning mechanism open.
The auxiliary learning study recovers a known observation law from labeled synthetic observations. The sequence study
evaluates conditional predictions on observations generated with independent noise. Recovery of a specified observation
law and prediction on a held-out sequence test different parts of the model.
The synaptic example separates inference about the current phase from slower updates of parameters and contacts. The
model conditions its phase estimates on observations generated from the specified phase dynamics.
3.7.2
Adapting contacts and precision changes the conditional held-out score
The terminal adaptive-minus-fixed conditional held-out score is 374.65075 nats per lifetime, with paired replicate stan-
dard deviation 99.734821 and Monte Carlo standard error 49.86741. The individual paired effects, rounded to whole
nats, are 377, 348, 507, 266, so the mean rests on 4 independent pairs and aggregates all sensors over 120 samples per
lifetime. Model parameters are adapted from generated training observations; independent held-out noise evaluates the
current contact arrangement. Because adaptation can change that arrangement, this contrast evaluates the complete
configured intervention rather than separate predictors fitted to a common observation dataset.
3.7.3
The crossed design separates relocation from precision adaptation
The paired contrast combines contact relocation with precision learning, and its score is computed on each arm’s own
sensors. The crossed design fixes or relocates contacts and fixes or adapts precision in all 4 combinations, with shared
latent drive, training noise, held-out noise and relocation proposals within each replicate. Each arm is scored at the
final cycle on its own held-out sensors and on a common target, the summed log posterior probability assigned to the
true latent phase at each held-out sample.
Table 15: Final-cycle held-out scores in nats per lifetime, as mean with paired standard error across replicates in
parentheses. Rows give the 4 arms and the 3 contrasts; the main effect of relocation averages relocated minus fixed
contacts over the precision conditions, the main effect of adaptation averages adapted minus fixed precision over the
contact conditions, and the interaction is the relocation effect under adapted precision minus that under fixed precision.
Quantity
Own sensors
Common target
fixed contacts fixed precision
−2515.8 (3.4)
−548.8 (128.0)
fixed contacts adapted precision
−1586.4 (24.1)
−2422.8 (679.9)
relocated contacts fixed precision
−2443.1 (6.7)
−948.1 (228.5)
relocated contacts adapted precision
−1211.7 (47.7)
−4022.5 (1203.7)
main effect of relocation
223.6 (24.2)
−999.5 (320.7)
main effect of adaptation
1080.4 (29.9)
−2474.2 (794.5)
interaction
302.0 (51.9)
−1200.4 (459.1)
81

## Page 83

Table 15 reports the readouts. On the arms’ own sensors, relocation changes the final score by 223.64 nats with standard
error 24.244, adaptation by 1080.4 nats with standard error 29.858, and the interaction is 302.02 with standard error
51.885. On the common target the same contrasts are −999.47, −2474.2 and −1200.4, with standard errors 320.73,
794.49 and 459.07.
The 2 readouts answer different questions. The own-sensor score asks how well an arm predicts the observations its
contacts produce, so it rises when sensing becomes easier to predict, for example when learned precision tracks the noise
of the sensors an arm actually has. The target score asks how well the arm decodes a latent phase that is the same
for every arm. Where the 2 columns of Table 15 have opposite signs, an own-sensor gain reflects what the sensors read
and how confidently the filter is calibrated to them, not better decoding of the wave. In this synthetic setting the gains
in own-sensor prediction from relocation and adaptation coincide with losses on the common target, so the own-sensor
contrast alone would overstate what the interventions do for inference about the latent phase. The scores condition
on filtering beliefs at frozen learned parameters, and the standard errors describe replicate variability in this synthetic
design only.
Figure 10 locates structural feedback within the lifetime and distinguishes it from the separately defined aggregation of
a population-scale generator.
3.7.4
Trajectories and sequence diagnostics relate structural change to predictive score
The trajectories show how inferred phase, contact precision, and structural change relate to alignment and predictive
scores. The shuffled-time endpoint probes sensitivity to sequence order. Predictive log likelihood is evaluated at adapted
parameter values; precision adaptation conditions on filtered residuals.
The paired adaptation histories and contact states in Figure 11 show when structural change occurs relative to alignment
and predictive score.
Figure 12 shows the first adaptive replicate at the first and final selection cycles. The held-out trajectories and shuffled-
sequence endpoints appear in Figure 11.
The retained data support reconstruction of the state updates, fitted parameters, contacts and observation sequence.
A measured learning claim would additionally require an observation and intervention design that separates changes
in the latent process from changes in sensing or structure. Neither a shuffled-sequence contrast nor held-out synthetic
noise by itself establishes an inherited neural or organismal mechanism.
3.7.5
Planning protocols agree at the first step and are compared at longer horizons
The planning table retains the observation-contingent and unobserved continuation protocols. Their single-step action
values agree by construction.
At longer horizons they compare information access under the same supplied model
and policy-weighted continuation rule. The independent test model discriminates the protocols and the native execu-
tion record confirms future posterior operations only for contingent planning. These are controlled synthetic decision
calculations, with no claim that lower cumulative EFE necessarily increases reproductive output.
3.8
Moran dynamics, renormalization, and the limits of coarse prediction
3.8.1
A preserved information contrast does not establish predictive closure
Preserving the selected-to-ancestor information contrast does not establish a closed dynamical law. Equation (34) instead
supplies the generator intertwining required for exact coarse prediction under the declared clock and initial-law domain
(Buchholz, 1994). The projected equation separates a history convolution from unresolved initial-state forcing. Either
term can vanish even when strong closure fails (Zwanzig, 1961) (Chorin et al., 2000). The analysis thus distinguishes a
suﬀicient readout for a single information comparison from a suﬀicient state for future prediction.
The retained classical regime is autonomous coarse prediction under the stated intertwining and clock. When that
condition fails, some fine laws with the same coarse initial state have different coarse trajectories.
In the Moran
birth–death model, an interior state of a threshold bin cannot cross the threshold in a single event, whereas the state
immediately adjacent to the threshold can. When these states occur in the same bin and the boundary crossing rate
is positive, their initial coarse slopes differ. This is a structural failure of threshold closure, independent of how the
reduced rates are estimated.
82

## Page 84

Model–phenotype feedback and scale reduction
Follow observation and behavior within a lifetime. Then compare the scale constructions.
Slow generative-model parameters
Inherited structure and contact arrangement
Fast phenotype and inference
Observations and behavior
Posterior beliefs under the agent model
Accumulated
evidence
Top-down
constraints
Scale constructions with different claims
Particular partition
External, sensory, active and internal roles.
Dependencies constrain grouping. Slow variables
retain parameters and initial states.
Coordinate grouping in finite RG
8 → 4 → 2 states with explicit time rescaling.
Closure is checked against fine dynamics.
Blanket identification needs separate evidence.
The arrows describe the tested model. The fitness lemma requires a separate derivation.
RED  Evidence and behavior
GREEN  Retained-state check
BLUE  Model and inference
Figure 10:
Conceptual relation between inference, structural parameters, and multiscale descriptions.
Particular-
partition roles motivate the diagram, while the generator experiment supplies a separate executable state aggregation.
The feedback arrows represent precision adaptation and contact relocation in the synthetic model. Red marks obser-
vations, behavior, and accumulated evidence. Blue marks the generative model, its constraints, and posterior beliefs.
Green marks the retained-state closure check.
83

## Page 85

20
40
60
Selection cycle
1
5
10
15
20
Contact
A  Adaptive run 1
0
20
40
60
Selection cycle
−2500
−2250
−2000
−1750
−1500
−1250
−1000
Log score (nats)
B  Training sequence
Adaptive contacts
Fixed contacts
0
20
40
60
Selection cycle
−1800
−1600
−1400
−1200
−1000
Log score (nats)
× shuffled endpoint
C  Held-out sequence
0
20
40
60
Selection cycle
0.0
0.2
0.4
0.6
0.8
1.0
Aligned-contact fraction
D  Best cyclic alignment
1.0
1.5
2.0
Log precision
1
2
3
4
5
Input pool
1
5
10
15
20
Contact
E  Cycle 1
1
2
3
4
5
Input pool
F  Cycle 2
1
2
3
4
5
Input pool
G  Cycle 32
1
2
3
4
5
Input pool
H  Cycle 48
Contact adaptation and native GNN phase inference
Lines show replicate means. Bands show the full replicate range.
E–H show contact assignments in adaptive run 1 (black: assigned input pool, white: not assigned).
Figure 11: GNN conditioning and structural adaptation in synthetic sequences. Adaptive and fixed-contact histories
use paired random streams. Precision and contact snapshots describe the structural intervention; conditional prediction
and cyclic alignment provide distinct readouts. Scores condition on the adapted parameters.
84

## Page 86

20
40
60
80
100
120
1
2
3
4
5
Phase
A  Presynaptic activity, first cycle
20
40
60
80
100
120
1
2
3
4
5
Phase
B  Presynaptic activity, final cycle
20
40
60
80
100
120
5
10
15
20
Contact
C  Synaptic input, first cycle
20
40
60
80
100
120
5
10
15
20
Contact
D  Synaptic input, final cycle
20
40
60
80
100
120
Lifetime time step
1
2
3
4
5
Phase
E  Posterior phase law, first cycle
20
40
60
80
100
120
Lifetime time step
1
2
3
4
5
Phase
F  Posterior phase law, final cycle
0.2
0.4
0.6
0.8
1.0
Activity
−0.5
0.0
0.5
1.0
1.5
Observed signal
0.0
0.2
0.4
0.6
0.8
1.0
Probability
How contact changes alter sequence inference
Adaptive run 1 shares input activity across cycles.
The posterior is computed before the corresponding precision update.
Figure 12: GNN phase inference in the first adaptive replicate at the first and final selection cycles. Panels A and B
show the shared presynaptic activity, C and D the synaptic input, and E and F the posterior phase probabilities. Each
posterior is computed before the corresponding precision update.
85

## Page 87

3.8.2
Nested generators compose and recover the retained relaxation scales
The finite construction recovers a valid reduced Markov generator and the aggregated stationary law by design. For
nested partitions, conditional lifting and time dilation also compose as in Equation (35). These are exact map identities
even when the coarse dynamics fail to close.
Under the additional intertwining conditions, the complete retained
propagator is autonomous and the reduced generator predicts every fine initial law. Thus the construction separates
existence of a renormalized generator from adequacy of that generator as a predictive state description.
The generator examples operationalize the closure condition in the multiscale concordance.
Reduced couplings are
constructed from generator slopes, and their state predictions are checked at configured nonzero times without fitting
parameters at those times.
Successive partitions recover retained relaxation modes under the declared time rescaling. Comparing spectra in common
physical time exposes what each reduction retains, while the propagation checks below determine whether it also retains
an autonomous dynamical law.
Figure 13 displays which relaxation modes can be compared across time dilations on the declared generator hierarchy.
3.8.3
The Moran threshold reduction loses predictive information
The exact hierarchy’s maximum prediction error is 2.3814284×10−14; the heterogeneous example gives 0.022522763 and
the Moran threshold reduction gives 0.76430547. These total-variation discrepancies compare propagated laws under the
stated clock and initial-law class. Each is the largest value on the evaluated grid of pure starts and times. Averaging the
same pure-start errors over a preparation law gives values no larger than the worst case. Weighting by the stationary law
of the fine generator, the heterogeneous maximum over the grid is 0.02071407 and the Moran maximum is 0.11214625.
Weighting by the stationary conditional lift of a uniform coarse law gives 0.02071407 and 0.24997128, respectively. A
rare pure start can therefore disprove exact closure without mattering often under a field preparation, and the worst
case and the weighted averages answer different questions. The Moran maximum occurs at coarse time 1.5 from the
start with focal count 0. A certificate complements this grid maximum. Writing the generator defect as the difference
between aggregating the fine generator and applying the coarse generator after aggregation, Duhamel’s formula bounds
the worst pure-start total-variation error at any time by the elapsed coarse time multiplied by the maximum absolute
column sum of the defect, in the normalization of total-variation distance and capped at one:
𝐸= 𝑎RG𝐶RG𝑄−𝑄′𝐶RG,
𝐶RG𝑒𝑎RG𝑄𝜏RG −𝑒𝑄′𝜏RG𝐶RG = ∫
𝜏RG
0
𝑒(𝜏RG−𝑢)𝑄′ 𝐸𝑒𝑢𝑎RG𝑄𝑑𝑢,
max
𝑘
1
2∥(𝐶RG𝑒𝑎RG𝑄𝜏RG −𝑒𝑄′𝜏RG𝐶RG)e𝑘∥1 ≤min{1, 1
2𝜏RG‖𝐸‖1}.
(69)
Here the norm is the maximum absolute column sum and the maximum runs over pure fine starts. For the Moran
reduction that norm is 10.798419, so the bound is 0.26996049 at the shortest evaluated time, where the computed error
is 0.16482248, and is uninformative at the longer times. The smallest slack between bound and computed error across the
approximate reductions is 0.0042347571. This elementary bound uses a different norm from the single-entry lumpability
residual and can be loose. Sharper formal bounds for the transient error of aggregated Markov chains exist (Michel
and Siegle, 2025), and quantitative coarse-graining results relate effective and projected dynamics under assumptions
on how fast the unresolved coordinates equilibrate (Hilder and Sharma, 2024). The time grid is a numerical evaluation;
no times or subjects were withheld from an estimation step. The contrast recovers exact closure where its construction
supports it and identifies where additional state or memory is needed. It gives the analytical closure requirement an
executable positive case and counterexamples.
Figure 14 relates the propagation error to failures of the semigroup law and distinguishes those tests from the memory
diagnostic.
86

## Page 88

0
1
2
3
4
5
6
7
Source state
0
1
2
3
4
5
6
7
Target state
A  8 states
0
1
2
3
Source state
0
1
2
3
Target state
B  4 states
0
1
Source state
0
1
Target state
C  2 states
−10
−1
0
1
10
Rate per level time unit
0
0.4
6
24
Relaxation rate per fine-time unit (symlog)
8 states
4 states
2 states
Reduction level
D  Retained spectrum in common physical time
Generator renormalization: 8 → 4 → 2 states
A–C share a signed log color scale. D removes clock rescaling for comparison.
The dotted guide marks the retained slow mode. Vertical offsets separate modes within each row.
Figure 13: Constructed generator hierarchy and retained dynamical scales.
Grayscale encodes signed rates in the
generator matrices. The spectra use the configured time dilation. The state partitions are explicitly declared, so the
figure demonstrates a finite aggregation operation rather than identification of biological particles from observations.
87

## Page 89

0
1
2
3
Coarse time τ
0.0
0.2
0.4
0.6
0.8
Worst initial-state TV error
A  Held-out propagation
Exact hierarchy
Unequal hidden rates
Moran count bins
0
1
2
3
First coarse step τ (second step 0.37τ)
0.00
0.02
0.04
0.06
0.08
Semigroup defect (TV)
B  Memory witness
Unequal hidden rates
Moran count bins
0
1
2
3
Coarse time τ
0.00
0.05
0.10
0.15
0.20
Memory-kernel norm (per squared coarse time)
C  Discarded dynamics
0
2
4
6
8
10
12
Type-A population count
0.0
0.1
0.2
0.3
0.4
Probability
D  Exact Moran stationary law
0
5
10
Source state / bin
0
2
4
6
8
10
12
Target state / bin
E  Moran count generator
0
1
Source state / bin
0
1
Target state / bin
F  Approximate coarse generator
−5.0
−2.5
0.0
2.5
5.0
Rate per level time unit
Propagation and memory after coarse graining
Moran binning is approximate: matching stationarity does not preserve transient dynamics.
TV = total variation; values shown without a display floor or fitted correction.
Figure 14: Synthetic propagation and memory checks for dynamical reduction. Exact closure is compared with a hetero-
geneous counterexample and a Moran count reduction. Prediction errors, semigroup defects, and memory diagnostics
expose transient dynamics discarded by aggregation.
88

## Page 90

3.8.4
Intermediate failure can coexist with exact final prediction
The staged split in Equation (37) reconstructs the direct projected defect with maximum absolute matrix residual
3.01977 × 10−16 across the 4 examples. In the intermediate-failure control, hidden fine state changes transition rates
between intermediate labels, yet the slow coordinate has a constant flip rate. The first projection therefore fails the
strong-closure test even though the final prediction is exact. The hidden contributions vanish up to numerical roundoff
in that case. This gives a positive final recovery that would be incorrectly excluded by requiring an exact Markov
description at every intermediate level.
The signed contributions are detectable when the slow rate depends on the discarded coordinates. They also contribute
for nested Moran count bins. The first and final rate defects in Table 16 are maximum absolute intertwining entries in
the final clock. The total-variation columns report separate maxima over the lag grid and the prepared final states. The
maxima can occur at different lags. The small cube defects and larger Moran defects describe those chosen generators
and partitions; their relative magnitudes do not establish a universal ordering.
Table 16: Intertwining defects and lag-grid total-variation errors for the declared nested generator reductions. The rate
defects use a common final clock.
Hierarchy
First rate defect
Final rate defect
Direct TV
Fine TV
Middle TV
Independent
3.5527 × 10−15
2.8866 × 10−15
1.1102 × 10−16
4.1633 × 10−17
2.7756 × 10−17
Coupled
scales
3.2000 × 10−1
6.4000 × 10−1
1.9727 × 10−4
1.8651 × 10−5
1.8546 × 10−4
Middle fails
9.6000 × 100
4.3299 × 10−15
1.1102 × 10−16
4.8572 × 10−17
4.1633 × 10−17
Moran bins
9.2968 × 100
1.0798 × 101
8.4847 × 10−2
2.0427 × 10−2
6.7474 × 10−2
In Figure 15, the component norms and their combined discrepancy use the same lag variables for each generator.
0.0
0.5
1.0
1.5
2.0
2.5
3.0
Lag in the final clock
0
0.5
1
1.5
2
Max column TV norm (×10−4)
A  Coupled binary coordinates
Direct defect
Fine hidden
Intermediate hidden
0.0
0.5
1.0
1.5
2.0
2.5
3.0
Lag in the final clock
2
4
6
8
Max column TV norm (×10−2)
B  Nested Moran count bins
Direct defect
Fine hidden
Intermediate hidden
Chapman–Kolmogorov defects at 2 scales
The lags are equal. Signed matrices add before the TV norm is taken.
Figure 15: Lag-grid prediction defects from the 2 discarded scales. The comparison uses the coupled cube and the
nested Moran count process on their declared final clocks. The plotted component norms summarize signed matrix
contributions to Equation (37).
89

## Page 91

3.8.5
Initial forcing survives without memory
An analytic counterexample makes the initial-law distinction explicit. Partition the fine states into equal pairs and
use the conditional lift of the uniform stationary law. The perturbed complete-graph generator below preserves that
stationary law and leaves the lifted subspace invariant. Nevertheless, a pure fine initial law lies outside the lift and
produces a nonzero retained forcing:
𝑄𝜀= 11T −4𝐼+ 𝜀RGuRGvRG
T,
0 < 𝜀RG < 1,
uRG = (1, 1, −1, −1)T,
vRG = (1, −1, 0, 0)T,
𝑝0 = e0,
𝐸RG = 0,
𝐾mem ≡0,
𝑓u(𝜏RG) = 2𝜀RG𝑎RG𝑒−4𝑎RG𝜏RG(1, −1)T,
𝑝c(𝜏RG) −𝑒𝜏RG𝐴RG𝑝c(0) = 2𝜀RG𝑎RG𝜏RG𝑒−4𝑎RG𝜏RG(1, −1)T,
TV(𝑝c(𝜏RG), 𝑒𝜏RG𝐴RG𝑝c(0)) = 2𝜀RG𝑎RG𝜏RG𝑒−4𝑎RG𝜏RG > 0
(𝜏RG > 0).
(70)
Here the lifted propagator is exactly Markov and its history kernel vanishes, yet the prediction error for the displayed
pure fine initial law is strictly positive at every positive time. The obstruction is the initial unresolved component, not
a failure of probability normalization or a nonzero memory convolution. This supplies a direct counterexample to using
the lifted semigroup test alone as a certificate of strong closure. By comparison, a lifted nonstationary law has no such
forcing; departure from stationarity is not the relevant criterion.
3.8.6
Hidden relative entropy can supply a visible departure from stationarity
Use the same initial-slip generator as in Equation (70), with a strictly positive fine preparation whose aggregate equals
the stationary coarse law. The within-block perturbation has zero aggregate. On the zero-sum subspace the complete-
graph term decays exponentially, and the within-block perturbation, an outer product of orthogonal directions, is
nilpotent with square zero. Exponentiating the commuting terms gives an exact observed departure at every positive
finite lag:
𝑝0 = 𝑝∗+ 1
8vRG,
𝐶RG𝑝0 = 𝐶RG𝑝∗= 1
2(1, 1)T,
𝐶RG𝑝(𝜏RG) = 𝐶RG𝑝∗+ 1
2𝜀RG𝑎RG𝜏RG𝑒−4𝑎RG𝜏RG(1, −1)T.
(71)
At coarse time 0.2, the largest sampled visible gain is 0.000203825 nats from initial visible divergence 0. The conditional
term falls by 0.0629047 nats and fine relative entropy contracts by 0.0627009 nats. Their difference accounts for the
visible gain. Direct fine propagation matches the analytic coarse-law reference to 1.38778 × 10−15 in maximum absolute
probability difference, with chain-rule residual 9.54098 × 10−17 nats.
For a nonstationary conditional lift on the same generator, the finite-path check keeps hidden divergence within roundoff
and the observed divergence contracts. For the strongly lumpable generator, the observed divergence also contracts when
a hidden perturbation is present. The positive-gain case uses a different initial preparation of the slip generator and
exposes information discarded by the readout even though the lifted propagator is Markov. These are exact finite-law
relationships evaluated over a declared synthetic grid.
The scales in Figure 16 let the small retained gain be checked against the hidden loss and the closed-form coarse
prediction.
3.8.7
Time-domain and resolvent reconstructions agree
When the intertwining fails, Equations (38)–(40) supply an exact extension: retain the history-dependent response and
the unresolved initial contribution. This extension generalizes the Markov model while preserving it as the zero-coupling
special case. It is a finite linear projection result; it does not infer the source paper’s sparse grouping, identify a biological
particle, or establish its genotype–phenotypic-path likelihood assumption (Friston et al., 2023).
The full projection study compares an exactly closed hierarchy, unequal hidden transition rates, the invariant-lift initial-
slip construction and the Moran threshold reduction. The maximum absolute full-velocity decomposition residual is
8.80407 × 10−14. The projected-versus-Schur resolvent discrepancy is 1.02141 × 10−14, while the arbitrary-initial-law
transfer discrepancy is 1.19904 × 10−14. These residuals test distinct analytic identities and are not interchangeable
90

## Page 92

0.0
0.8
1.6
2.4
Coarse time τ
0.00
0.01
0.02
0.03
0.04
0.05
0.06
Loss (nats)
A  Fine and hidden losses
Hidden divergence lost
Fine contraction
Lag of largest gain
0.0
0.8
1.6
2.4
Coarse time τ
0
25
50
75
100
125
150
175
200
Gain (µnat)
B  Coarse gain from stationarity
From fine propagation
Closed-form coarse law
Lag of largest gain
Hidden divergence can supply a departure in the observed law
The losses coincide at every lag.
At the dotted lag, hidden loss minus fine contraction equals the sampled coarse gain.
Figure 16: Information partition over time for the stationary-aggregate preparation in Equation (71). Panel A shows
the losses in total and within-block divergence on the same scale. Panel B expands the retained divergence in micro-nats,
with directly propagated samples and the closed-form coarse law. The dotted line marks the largest sampled gain.
with total-variation prediction error. Successive generator construction and its common-clock identity give residuals
2.22045 × 10−16 and 2.35367 × 10−14, respectively.
The independently stepped Volterra equation retains forcing and memory; it does not clip or renormalize its output to
manufacture agreement. Table 17 reports worst pure-initial-law trajectory discrepancies for the refined solver and the
same solver with forcing omitted. Its kernel-at-zero and forcing columns are maximum absolute operator entries in the
declared clock, rather than probability distances. The invariant-lift example can therefore have zero memory while still
exhibiting a positive error when forcing is discarded. Agreement of its computed coarse law with the closed-form family
in Equation (70) has maximum absolute error 5.94576 × 10−15.
Table 17: Initial forcing, memory and state-law recovery for the declared generator–partition pairs. The Schur residual
checks a separate Laplace-domain identity.
Case
Memory at zero
Initial forcing
Volterra TV
Omit forcing TV
Schur error
exact
0.000000
0.000000
2.3951 × 10−6
2.3951 × 10−6
1.0214 × 10−14
unequal rates
0.204800
0.320000
7.6987 × 10−5
2.0851 × 10−2
2.6645 × 10−15
initial slip
0.000000
1.000000
3.9033 × 10−4
4.6225 × 10−2
5.3291 × 10−15
moran
14.682409
5.399210
8.1004 × 10−3
3.4172 × 10−1
8.8818 × 10−15
Figure 17 connects the time-domain controls with the separate transfer calculation and distinguishes a forcing omission
from solver error.
91

## Page 93

0.0
0.5
1.0
1.5
2.0
2.5
3.0
Coarse time τ (pure fine initial state)
−0.5
−0.4
−0.3
−0.2
−0.1
0.0
Resolved velocity (per coarse time)
A  Resolved velocity and its terms
Direct derivative
Markov term
Initial forcing
Memory convolution
0.0
0.5
1.0
1.5
2.0
2.5
3.0
Coarse time τ
0.00
0.01
0.02
0.03
0.04
Worst initial-law TV
B  No memory, nonzero forcing
Analytic slip
Markov discrepancy
Full Volterra error
Exact
Unequal
Initial slip
Moran
Generator and reduction case
0
10−8
10−7
10−6
10−5
10−4
10−3
10−2
10−1
Worst initial-law TV (symlog)
C  Refinement and forcing omission
Coarse Volterra
Refined Volterra
Omit initial forcing
0
1
2
3
4
5
Laplace rate z (per coarse time)
0
0.4
0.8
1.2
Max. identity error (×10−14)
D  Schur / initial-law transfer
Projected / Schur
Initial-law transfer
Finite generator RG: memory, initial forcing and transfer
Maximum residuals: quadrature 8.8e-14, composition 2.2e-16, common clock 2.4e-14.
C shows raw solutions on a symlog axis, linear below the dotted 10−8 line. TV = total variation.
Figure 17: Complete finite-generator memory and initial-state controls. The unequal-rate example decomposes the re-
solved velocity into instantaneous, forcing and history terms. The invariant-lift example compares its analytic initial-slip
discrepancy with the Markov approximation and the forcing-retaining reconstruction. Independent Volterra refinement
and deliberate forcing omission distinguish discretization error from an omitted dynamical term. Direct and Schur
resolvents test the projected and arbitrary-initial-law transfer identities over positive Laplace parameters. All panels
concern declared synthetic generators and partitions.
92

## Page 94

3.8.8
Accurate evidence can conceal a wrong retained-state inference
The controls in Table 18 decompose the same joint relative entropy in complementary ways according to Equation (46).
The first positive lag compares the 4 generator and emission combinations. The last row uses the initial time, where
opposing hidden deviations cancel in the outcome marginal. All errors are in nats. Roundoff-scale cells display as zero.
Table 18: Joint, forecast, emission, evidence, and posterior divergence by initial preparation and emission control. All
divergences are in nats.
Control
Coarse lag
Joint
Forecast
Emission
Evidence
Posterior
Closed control
0.0500
0.0000
0.0000
0.0000
0.0000
0.0000
Forecast only
0.0500
1.4042 × 10−4
1.4042 × 10−4
0.0000
5.0550 × 10−5
8.9872 × 10−5
Emission only
0.0500
6.5449 × 10−3
0.0000
6.5449 × 10−3
3.3923 × 10−3
3.1527 × 10−3
Combined
approximations
0.0500
1.0150 × 10−2
1.4042 × 10−4
1.0009 × 10−2
5.0635 × 10−3
5.0861 × 10−3
Masked posterior
0.0000
4.5701 × 10−2
0.0000
4.5701 × 10−2
0.0000
4.5701 × 10−2
The strongly lumpable model with block-constant emissions recovers the joint law to roundoff. When the emission
respects the blocks but the initial unresolved component drives the future coarse forecast, the conditional emission term
vanishes. Strongly lumpable dynamics recover the forecast even with a hidden-sensitive observation, but averaging that
observation using stationary within-bin composition changes the joint law. The directions of these isolated failures are
distinguishable through known initial preparations and an independently observed state readout.
In the cancellation control, the evidence terms agree exactly. The models assign each binary observation probability 0.5.
The true posterior gives the first bin probability 0.65 under the first outcome and 0.35 under the second. The reference-
lift model assigns 0.5 in each case. The mean retained-posterior loss is 0.0457005 nats. The data-score agreement and
posterior disagreement are compatible because the observation marginal integrates across the retained bins.
Figure 18 juxtaposes the decomposition against the matching-evidence control so that predictive agreement and posterior
disagreement can be read separately.
93

## Page 95

0.0
0.5
1.0
1.5
2.0
2.5
3.0
Coarse lag τ
0.000
0.005
0.010
0.015
0.020
KL (nats)
A  Forecast and emission errors
Joint error
Emission contribution
Forecast contribution
Outcome 0
Outcome 1
Observed outcome
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Posterior probability of bin 0
B  Same evidence, different beliefs
Exact (green, solid)
Fixed lift (blue, hatched)
Aggregating the state changes what an observation can reveal
A uses the joint approximation case. In B the models assign probability 1/2 to each outcome.
Figure 18: Paired components of filtering error and a control with matching evidence. Panel A shows the joint, forecast,
and conditional-emission terms for the slip generator with a hidden-sensitive emission. Panel B compares the exact
reference posterior in green with the fixed-lift model posterior in blue when the models assign the same observation
probabilities. The panels are finite synthetic calculations.
94

## Page 96

3.8.9
Hidden survival rates break a closed movement reduction
At the first census the survivor distribution over bins agrees for the fine preparations and the comparison. Their survival
probabilities are already different. By the second census the evidence and the distribution among survivors depend on
the unresolved initial type. The closed control retains these quantities. The entries below come from the living-state
propagation and an independent calculation by direct iteration checks the full laws including the cemetery outcome.
Table 19 fixes a common initial bin for every preparation, so the event and composition discrepancies can be compared
across preparations.
Table 19: Survival and bin-B composition among survivors at census 2 for a common initial bin. The table compares
the fine dynamics with the fixed-lift coarse reduction.
Start in bin A
Fine survival
Coarse survival
Fine B if alive
Coarse B if alive
Closed control
0.4900
0.4900
0.3750
0.3750
Early high survival
0.7425
0.4900
0.3409
0.3750
Early low survival
0.2875
0.4900
0.4239
0.3750
Matched survivor readout
0.8100
0.4900
0.3750
0.3750
Census cycle
0.5625
0.5625
1.0000
0.5000
For the preparation with higher first-step survival, the Bernoulli evidence divergence at census 2 is 0.13262 nats and
the survival-weighted conditional contribution is 0.0018652 nats. The same effective movement matrix could be judged
correct on a single-step record restricted to survivors. Recovering the cohort law requires the observed denominator and
the living composition over time. In a Wright–Fisher census, the outcome can instead be eventual focal fixation. These
calculations share a conditioning structure and use different event likelihoods.
The matched-survivor-readout row supplies the complementary witness. Exact and fixed-lift survivor compositions agree
while their inclusion probabilities differ. At the second census its event-evidence KL is 0.21953 nats and its survival-
weighted conditional KL is 0 nats. Independent rational paths and census-wide comparisons check these quantities. A
normalized survivor readout therefore cannot certify event preservation.
3.8.10
A closed 2-census readout can fail under repeated reduction
The cycle control in Equation (49) separates preparation from repeated reduction. At the second census, all 3 construc-
tions give survival evidence 0.5625. The fine and once-per-lag predictions assign conditional bin-B probabilities 1 and
1, while the iterated single-step reduction gives 0.5. Its conditional total-variation discrepancy is 0.5. Equal survival
evidence leaves this state-prediction error unresolved.
The fixed-lag all-starts operator defect is 0, while the repeated-reduction defect is 0.28125 in maximum absolute entry.
The iterated prediction has event-evidence KL 0 nats and joint KL 0.389895 nats. Its conditional KL is 0.693147 nats
before survival weighting. These are distinct diagnostics of the same finite witness. Closure at the tested lag establishes
a useful lag-specific description but does not establish an autonomous single-step reduced process. On a clock advancing
2 censuses at a time, the lagged kernel can itself be iterated exactly for the living-bin and cemetery readouts of every
fine starting law. Within-interval exit times remain unresolved at that coarser observation clock.
Figure 19 compares event evidence, composition among survivors, and the lagged versus iterated predictions on the
same census sequence.
95

## Page 97

0
2
4
6
8
Census step
0.0
0.2
0.4
0.6
0.8
1.0
P(alive)
A  Probability of survival
Higher first-step survival
Lower first-step survival
Iterated coarse step
Matched survivor readout
1
2
3
4
5
6
7
8
Census step
0.25
0.30
0.35
0.40
0.45
0.50
0.55
0.60
P(bin B | alive)
B  Composition among survivors
0
1
2
3
4
Census lag
0.0
0.2
0.4
0.6
0.8
1.0
P(bin B | alive)
C  A lag can recover the cycle
Fine initial atom
Lift at each lag
Iterated coarse step
0
1
2
3
4
Census lag
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
Max absolute operator entry
D  Iterating loses hidden phase
Fixed-lag preparation loss
Repeated-reduction loss
Survival evidence and the clock of a reduced process
All starts lie in bin A. Dotted lag: equal cycle evidence, different iterated readout. Signed defects add before norms.
Figure 19: Survival prediction under state reduction.
A shows survival evidence and B shows composition among
survivors for preparations with matched initial coarse state. The fine starts share initial survival probability but differ
in first-step survival. C compares fine, once-per-lag and iterated single-step predictions for the cycle control. D shows
maximum absolute entries of the fixed-lag preparation and repeated-reduction defects. The dotted guide marks census
2, where the fixed-lag readout closes and repeated reduction loses phase information.
96

## Page 98

3.8.11
Equal survey evidence can conceal different competing-fate forecasts
At a census with a scheduled read, the underlying first loss or fixation and the report about that event are separate.
In the finite design all 3 survey models have the same probability of a detected exit and the same probability of a
missed record. The detection probabilities for the individual causes differ in the third arm. In that arm a missed record
makes loss more probable and fixation less probable than under uniform detection. The total posterior mass already
assigned to an exit is unchanged. Forecasting the cause at the second census preserves this discrepancy because the
earlier biological causes are absorbing.
Each recorded mixed grade certifies that the cohort was mixed at the first census. In the baseline the grades have equal
likelihood at every fine state and give the same future predictions. Under phase-sensitive grading they distinguish the
mixed phases, which have different offspring probabilities. The grades then give different second-census fate probabilities.
Merging them still preserves the probability of a confirmed mixed record and its conditional mixture forecast. The
merged forecast cannot recover either grade-specific prediction from that common record alone. This is the failure of
the prediction criterion in Equation (53) for the declared target, even though the coarse record’s likelihood is computed
exactly.
Pooling confirmed mixing with missed detection loses information even about the current census.
Here the grades
certify mixing, whereas a negative tally of detected exits includes biologically lost and fixed cohorts. A census without
a scheduled reading has a constant observation weight. A missed record with uniform detection happens to give the
same update in the baseline. With cause-dependent detection their updates differ. The synthetic evidence and posterior
checks concern this known observation model and the declared reproductive transitions.
In Table 20, the exact detected-exit and missed-record probabilities are 0.421875 and 0.250000 in each arm.
The
maximum next-census total-variation discrepancy between a fine grade and its merged-record forecast is 0.000000 in the
baseline and 0.053571 with phase-sensitive grading. The current mixing probability falls from 1 given a confirmed mixed
record to 0.756757 given no detected exit. The next-census loss probability given a missed record rises from 0.574219
under uniform detection to 0.701172 under cause-dependent detection.
Table 20: Survey evidence and next-census fate prediction under proportional grades, phase-sensitive grades, and cause-
dependent detection.
Observation protocol
Detected exit
Missing
Max grade-merge TV
Next loss given missing
Proportional grades
0.421875
0.250000
0.000000
0.574219
Phase-sensitive grades
0.421875
0.250000
0.053571
0.574219
Differential detection
0.421875
0.250000
0.053571
0.701172
The audit executed 33 native posterior computations across the 3 survey designs and all supported readouts. The
maximum absolute discrepancy across the archive checks is 8.88 × 10−16. The support rule excludes normalization at
the zero-probability record. The benchmark checks posterior inference from the supplied likelihood and prediction to a
later census in a synthetic model. The underlying reproductive process is shared across the observation arms, so these
contrasts arise from the likelihood and the record that is retained.
Figure 20 locates the ambiguity at the missed record and follows its effect on the next-census target under the grading
designs.
97

## Page 99

Grade A
Pooled
Grade B
Report at census 1
0.34
0.36
0.38
0.40
0.42
0.44
P(loss at census 2)
A  Pooling live grades
Proportional grades
Phase-sensitive grades
Detected exit
Loss | missed report
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
Probability at census 1
B  Equal detection totals
Equal cause detection
Differential detection
Skipped visit
Missing report
Confirmed mixed
Census 1 visit or report
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Probability at census 2
C  What was observed changes the forecast
Mixed
Loss
Fixation
What a census report preserves about the next generation
Panel C uses differential detection. Rational path enumeration checks native posterior updates.
Figure 20: Which census records preserve a future biological prediction. A compares grade-specific and pooled loss
forecasts at the second census. B shows equal exit-detection probabilities and different probabilities of true loss given
a missed report at the first census. C uses the differential detector to forecast the complete state at the second census
after a skipped visit, a missed report or confirmed mixing at the first census. The benchmark uses synthetic finite-state
laws.
98

## Page 100

3.8.12
The full paired-record law can agree while cause forecasts diverge
In the paired survey, 2 observers read the same cohort at a single census. Each read can miss an exit, and neither
reports an exit that did not occur. Under the first model the 2 reads miss independently given the cause of exit. Under
the second model the misses are dependent and the true cause masses differ, with loss at
7
16 and fixation at 1
8. The
models assign the same probability to every combination of reports, including 37
64 for a miss by every observer.
The models disagree about what happens next. After a miss by every observer, the probability of loss at the next census
is
69
148 under the first model and
77
148 under the second. Any forecast built only from the reports therefore misses one of
these 2 models by at least
1
37. If the dependence between reads is unrestricted, the forecast can lie anywhere from
43
148
to
79
148. The remainder of this subsection gives the calibration, the bounds and their decision consequence.
Under conditional independence, positive overlap recovers true loss mass 13
32 and true fixation mass
5
32 by Equation (54).
In the dependent arm the true cause masses are
7
16 and 1
8. Applying the same overlap formula to this arm gives the same
recovered values as before because its marginals and their overlap are identical. Conditional association is positive for
loss and negative for fixation. At their respective sensitivities, the former increases overlap above the independent value
and the latter decreases it. The overlap formula consequently understates this rival’s true loss mass and overstates its
fixation mass. The entire distribution of ordered report pairs also agrees, including the probability that every observer
misses, 37
64. The minimized variational free energies therefore coincide for each supported record. Independent repeats
at this same preparation multiply the same likelihood factors in each arm. Such repeats can measure the observable
law more precisely while leaving the latent allocation unresolved.
As reported in Table 21, the next-census probability of loss given a miss by every observer is
69
148 under independence and
77
148 in the dependent control. Pooling the cause labels retains each observer’s exit indication and their joint detection.
The pooled record loses the cause-specific positive cells needed for separate calibration. In this witness the pooled exit
indicators are conditionally independent given a true exit in each arm. The pooled overlap formula therefore recovers
the combined exit mass even in the dependent arm. This agreement at the retained resolution leaves the underlying
cause-specific dependence unresolved. Even before pooling, an independently known total exit mass only narrows true
loss prevalence to the sharp interval from
39
128 to
57
128 when dependence is allowed. The next-loss forecast then ranges from
43
148 to
79
148 under the declared transition and known mixed-phase masses. These ranges are consequences of Equation
(55) and its feasible endpoint channels. The ambiguity has a decision consequence. A forecast based only on the shared
report law must miss one of these 2 models by at least
1
37, the distance from either forecast to their midpoint. Across the
whole sharp interval the minimax absolute error is
9
74, the distance from its midpoint to either endpoint. The interval
result is conditional on the fixed biology and known combined exit mass, while the model-comparison result needs only
the declared models. Because the models assign the same law to every record, any strictly proper scoring rule gives them
equal expected scores on the records; only an independently observed later fate can separate their conditional forecasts
(Gneiting and Raftery, 2007). Once an identification interval is estimated from finite cohorts, sampling variation raises a
second problem, in which coverage of the target value and coverage of the whole identified set are different requirements
(Imbens and Manski, 2004). The plug-in prevalence estimator also divides by the observed overlap. Here the per-cohort
probability of a fixation report that is positive from every observer is
5
128, so a study of several independent cohorts
observes none with probability equal to 123
128 raised to the number of cohorts. Expected overlaps by cause should therefore
be reported before choosing a cohort size. A coarsened report also has a quantifiable cost for predicting a future target.
Writing the future target, the full observation, and its coarsening with the letters below, the expected extra log loss of
the best forecast from the coarsened report is a conditional mutual information:
𝔼[−log Pr(𝐽∣𝑅)] −𝔼[−log Pr(𝐽∣𝑂)] = 𝐻(𝐽∣𝑅) −𝐻(𝐽∣𝑂) = 𝐼(𝐽; 𝑂∣𝑅) ≥0,
𝑅= 𝜓(𝑂).
(72)
It is zero exactly when the future-target law agrees within each occupied report class. Estimating it requires adjudicated
targets or a justified generative law, which the report-only witness deliberately withholds.
99

## Page 101

Table 21: True cause masses, overlapping positive reports, and next-census loss after a miss by every observer under
independent and dependent detection.
Protocol
True loss
True fixation
Joint loss
Joint fixation
Loss after a m
iss by every o
bserver
Independent reads
13
32
5
32
13
128
5
128
69
148
Dependent reads
7
16
1
8
13
128
5
128
77
148
The passive Generalized Notation Notation model ran 22 native updates across supported fine and pooled records. Exact
path enumeration supplied an independent comparison, with maximum disagreement 1.11×10−16 in the archived checks.
Each native update conditions on the report pair as a single emission from a fixed census state. The forecast advances
the biological kernel once, after conditioning.
Figure 21 ties each forecast to its paired-record model and shows what the separately constrained exit mass contributes
to the identification interval.
Miss
Loss
Fixation
Second observer
Miss
Loss
Fixation
First observer
57.8%
10.2%
3.9%
10.2%
10.2%
0
3.9%
0
3.9%
A  Same report-pair law
30%
35%
40%
45%
Fraction of cohorts already lost
30.5%
44.5%
B  True loss at the observed census
Independent reads
Dependent reads
30%
35%
40%
45%
50%
55%
Probability of loss at the next census
29.1%
53.4%
C  Forecast after 2 missed reads
Independent reads
Dependent reads
A paired survey law can support different forecasts
Shaded ranges allow dependent reads at a known total exit mass; labels give the interval ends.
The forecast range also fixes the mixed-phase masses and biological transition.
Figure 21: A single paired survey law supports different latent prevalences and forecasts. A shows the full ordered
report-pair probabilities shared by the detector designs, rounded to the nearest 0.1 percentage points. B shows true
loss prevalence at the observed census. C shows next-census loss probability after a miss by every observer. Shading
gives sharp identification intervals for cause-specific reports with known total exit mass and unrestricted dependence
between reads. The forecast interval also fixes the mixed-phase masses and biological transition.
100

## Page 102

3.8.13
The counterexamples locate where extra state or memory is required
The counterexamples show where an added state coordinate, a memory description, or a declared approximation is
required. They do not establish a generic hierarchy of biological scales. A biological reduction would need the measured
state, event clock, initial-law domain and perturbations against which predictive suﬀiciency is assessed.
101

## Page 103

3.9
Ecological inheritance and population change through shared resources
3.9.1
An augmented carrier makes environmental persistence explicit
The shared-resource construction adds an environmental coordinate that persists across reproductive censuses. Private
observations and policies influence joint actions; the world transition and reproductive kernel then update the resource
and inherited types. Equation (56) expresses the broader augmented-state factorization. Conditional independence of
action randomizations, inclusion of persistent private state, and an explicit reproductive and inheritance transition are
its closure assumptions.
The executed resource-and-type-count process is a finite memory-reset specialization. Its exchangeable slots and newly
reset beliefs permit the stated demographic closure while leaving inherited precision and ecological persistence explicit.
Continuing private memory, partner learning, or a continuous resource would require additional state or a declared ap-
proximation. The analytical contribution is the placement of those additions in the joint law; the subsequent simulation
demonstrates that a bounded instance is executable and that its synthetic count patterns can be checked against an
independent law (Laland et al., 1999).
The 2-individual case gives a simple expression for how ecological feedback enters selection. In a mixed cohort the odds
of sampling the type-1 parent rather than the type-0 parent equal the exponential of their difference in realized log
reproductive weights. The neutral arm samples each parent with equal probability regardless of the new resource. The
feedback arm can change the distribution of the relative log weight by changing the resource reached after action. After
marginalizing over the jointly experienced resource and actions, the descendant-count law is a mixture of conditional
binomials. The descendants’ type indicators are independent conditional on the parent probability. After marginalization
their covariance equals the variance of that probability, which a binomial at the mean probability omits.
3.9.2
Paired feedback contrasts are compared with the exact census law
The shared-resource example composes the analytical relations between inference, reproductive weighting, and inherited
state in an interacting synthetic population. Agents act on inferred resource states. Their actions update the shared
resource, and the offspring law determines which controller types are transmitted. Persistence of the resource makes
the joint resource–type state the carrier of the population benchmark.
Table 22: Endpoint resource and type composition by arm in the shared-resource study. Estimates use 64 simulated
populations, and the exact columns come from the enumerated census law at generation 12. The replete column and
the type-1 column give the endpoint replete fraction and type-1 frequency. The log factor averages the realized log
reproductive weight over individuals, generations, and populations, and the last column is the largest simulation error
in any census-law coordinate.
Arm
Replete, estim
ate
Replete, exact
Type 1, estim
ate
Type 1, exact
Log factor
Monte Carlo e
rror
Coupled
0.546875
0.635492
0.500000
0.458372
0.044104
0.114834
Decoupled
0.406250
0.529412
0.500000
0.458147
−0.000597
0.132891
Neutral parents
0.562500
0.645123
0.546875
0.500000
0.000000
0.108412
Table 22 places each simulation estimate beside its exact counterpart. The paired effect of resource feedback on the
time-averaged replete fraction was 0.117188, with paired Monte Carlo standard error 0.0186264; the exact time-averaged
contrast is 0.106009. At the endpoint alone the estimated difference is 0.140625 and the exact difference is 0.10608. Its
paired effect on final inherited type-1 frequency was 0, with standard error 0, while the exact endpoint contrast is
0.000224862. A zero paired estimate with zero standard error reports equality in these simulated pairs, which the exact
contrast distinguishes from equality of the population laws. These estimands track different components of the joint
law, keeping an environmental response distinct from an inherited compositional response. Fixation and drift remain
explicit at the configured population size.
The neutral arm’s maximum discrepancy between its parental type probability and the current type frequency was 0.
The authored controller/world partner-marginal discrepancy was 1.11022 × 10−16, and the exact transition matrix’s
maximum column-normalization error was 4.44089 × 10−16.
These checks recover the stipulated reproduction and
102

## Page 104

marginalization rules.
The table’s empirical state-law discrepancies describe finite-replication sampling around the
independently enumerated law.
Figure 22 separates the agreement of the full census benchmark from the cue-use contrast in action rates.
0
3
6
9
12
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Replete resource probability
A  Resource persists across generations
Coupled
Decoupled
Neutral reproduction
0
3
6
9
12
Generation
0.0
0.2
0.4
0.6
0.8
1.0
Type 1 frequency (precision 6)
B  Inherited controller type
Coupled
Decoupled
Neutral reproduction
Mean replete
resource
Final type 1
frequency
Paired replicate estimand
0.000
0.025
0.050
0.075
0.100
0.125
0.150
Difference (points: mean ± 1.96 MCSE)
C  Coupled minus decoupled
0
1
Resource cue: scarce (0) or replete (1)
0.0
0.2
0.4
0.6
0.8
1.0
Restore action probability
D  Restore policy by cue
Type 0: precision 0
Type 1: precision 6
2 interacting agents, ecological feedback,
and finite reproductive inheritance
N=2; 64 replicates; dashed with markers: simulation; solid: exact law; bands: ±1.96 MCSE
Dotted lines in D: cue-shuffled policy. R is an external offspring law; negative EFE is a controller score.
Figure 22: Synthetic recovery of a coupled population law. Resource and type-frequency trajectories compare the event
sampler with an independently enumerated finite-state benchmark. Paired contrasts use shared random uniforms. The
restore panel compares the cue-conditioned policy with the cue-shuffled action rates (dotted).
The event sampler uses the same cue-conditioned policy as the exact census calculation. Agreement checks the compo-
sition of cue, action, resource, and parent sampling.
3.9.3
Resource cues change the exact joint law under matched reference action rates
Suppressing resource information while retaining each type’s action rates under the authored reference prior separated
the exact joint census laws by total variation 0.00879234 after a single generation and 0.00554558 at the end of the
configured horizon. The signed endpoint changes (original minus shuffled) were −0.00430582 in repletion probability
and 0.00263575 in expected inherited type-1 frequency. The maximum reference action-rate discrepancy was 0. When
103

## Page 105

physical cues were made uninformative, the single-step kernels agreed to 2.22045 × 10−16 in maximum absolute entry
difference. This isolates cue use within the declared world and reproductive bridge; it does not estimate the value of
information or a biological effect in a measured population.
The trajectory in Figure 23 distinguishes separation of the full joint census law from the signed changes visible in each
marginal.
0
3
6
9
12
Generation
0.0
0.2
0.4
0.6
0.8
Total variation (%)
A  Exact joint census law
0
3
6
9
12
Generation
−0.8
−0.6
−0.4
−0.2
0.0
0.2
Difference (percentage points)
B  Signed marginal effects
Resource repletion
Type 1 frequency
Resource cues change the joint census under matched action rates
Exact finite laws. Signed effects subtract the cue-blind policy from the original policy.
Figure 23: Exact trajectories under matched reference action rates. The joint resource–type-count distance uses the 6
census states. Marginal effects are original minus cue-blind differences in repletion probability and expected inherited
type-1 frequency, expressed in percentage points. The plotted trajectories begin at the same census. Action rates are
matched under the authored reference prior, while realized environment occupancy changes along a trajectory.
3.9.4
Cue information and policy alignment affect the joint census in different ways
The authored and inverted physical channels had reference mutual information 0.270438 and 0.270438 nats, respectively.
Their exact terminal resource–type laws differed by total variation 0.011466. Relative to the independent channel, the
inverted channel changed repletion probability by 0.0046581 and expected inherited type-1 frequency by −0.0026837.
The authored-channel differences have the opposite signs in this design. The information measure quantifies statistical
dependence under the reference prior. The population effects also depend on cue interpretation, resource consequences,
and external reproductive weights.
The largest reference cue and action discrepancies over the sweep were 0 and 0. Maximum kernel discrepancies at the
independent and authored endpoints were 1.66533 × 10−16 and 0. The maximum event-sampling error in any joint-law
coordinate was 0.0169122, compared with the simultaneous bound of 0.0536104 over 648 predeclared mass coordinates.
Exchanging the cue labels preserves mutual information under any prior but reverses what a fixed decoder does with
the signal: the largest change in the 6-state kernel is 0.0351694. Exchanging the decoder’s cue axis as well restores the
authored kernel to 2.22045 × 10−16. The control separates cue coding from cue informativeness. Label exchange acts
on the rows of the channel and need not coincide with the inverted arm of the sweep, which reflects the channel about
its state-independent baseline. The paired intervals show how much of the small census effects the number of synthetic
trajectories could resolve.
The sweep in Figure 24 compares the information and population readouts on the same intervention axis, with exact
signed effects alongside their sampling estimates.
104

## Page 106

−1.0
−0.5
0.0
0.5
1.0
Cue alignment
0.00
0.05
0.10
0.15
0.20
0.25
Mutual information (nats)
A  Cue information
−1.0
−0.5
0.0
0.5
1.0
Cue alignment
0.0
0.2
0.4
0.6
Total variation (%)
B  Exact joint census change
−1.0
−0.5
0.0
0.5
1.0
Cue alignment
−0.5
0.0
0.5
1.0
Change (percentage points)
C  Resource repletion
−1.0
−0.5
0.0
0.5
1.0
Cue alignment
−0.4
−0.2
0.0
0.2
0.4
Change (percentage points)
D  Inherited type 1 frequency
Equal cue information can yield different ecological outcomes
−1 inverted, 0 uninformative, +1 authored. Lines are exact.
Gray points show paired event estimates ±1.96 MCSE.
Figure 24: Physical cue alignment with the controller policy held fixed.
Panels A and B show reference mutual
information and exact endpoint total variation from the independent channel.
Panels C and D compare the exact
signed effects with paired event-sampling estimates. Bars show 1.96 paired Monte Carlo standard errors.
105

## Page 107

3.9.5
First-passage outcomes and the resource law depend on the survival observation
The killed-census calculation and ordinary 6-state propagation agree on the mixed, lost, and fixed type probabilities
with maximum residual 1.88738 × 10−15, which also covers the landmark evidence sum. They agree because inheritance
supplies no return from a monomorphic count. In contrast, the resource distribution at an earlier generation given later
survival requires the joint law across the earlier and later times. Simply substituting the marginal resource distribution
at either census does not implement that conditioning.
Table 23: First-passage probabilities and resource composition under different cue protocols. The mixed mass at the
horizon is the surviving joint mass that forms the denominator of the last column, so a small value there marks a
conditional probability resting on little mass. The final columns distinguish the earlier marginal, the concurrent mixed
census, and the earlier resource state conditional on survival through the landmark.
Protocol
Mixed at hori
zon
Loss by horiz
on
Fixation by h
orizon
Replete at ge
neration 1
Replete at ge
neration 1 giv
en mixed
Replete at ge
neration 1 if
mixed to hori
zon
Authored cues
0.05953
0.50934
0.43113
0.69415
0.69276
0.69236
Inverted cues
0.05953
0.51452
0.42596
0.71173
0.71056
0.71017
Neutral parents
0.06250
0.46875
0.46875
0.69415
0.69415
0.69415
Uninformative cues
0.05953
0.51191
0.42856
0.70294
0.70166
0.70126
Entries in Table 23 are probabilities. The horizon is generation 4. The authored and inverted protocols have nearly equal
mixed mass at the horizon for the declared start, but the replete resource probability among later survivors differs. The
unconditional first-generation resource probability, the resource among first-generation mixed censuses, and the resource
conditional on remaining mixed through the horizon are separate quantities. The neutral weights recover geometric
continued mixing and symmetric exit, with maximum residual 1.66533 × 10−16. The largest discrepancy between an
exact and an event probability was 0.0182841, against the simultaneous bound 0.036329. The event estimates recovered
the declared first-passage probabilities within the simultaneous bound. Small contrasts in the table are exact model
calculations.
The uninformative-cue arm uses the same coupled world with state-independent physical cue probabilities and fixed
native policies. Its retained resource-specific mixed mass separates continued polymorphism from either competing
biological exit.
The observation-limited record categories agree with the first-passage frequencies at that limit to
maximum discrepancy 0.
Complete-window paths and shorter censored records recover their respective known-law
predictions. The shorter record can establish continued mixing through its limit. The separate missed-detection control
in the coarse-graining results shows why a census with no detected exit cannot generally establish that same fact. Even
with perfect detection inside the window, a later cause-specific deadline event cannot be read off a censored record.
Distinct paths can share the censored record at the earlier limit while the first reaches fixation at the later deadline and
the second remains mixed. The later indicator is therefore not a function of the earlier record. The formal supplement
proves this impossibility for the finite record, together with commutation of cause-by-deadline conditioning with horizon
observation. A probability of that later event can still be calculated under an additional continuation model.
106

## Page 108

Figure 25 aligns the full first-exit trajectories with the shorter observation window and places the differently conditioned
resource probabilities on common axes.
0
3
6
9
12
Generation
0
20
40
60
80
100
Probability (%)
A  Still mixed through each census
Authored cues
Inverted cues
Neutral parents
Uninformative cues
0
3
6
9
12
Generation
0
20
40
Probability (%)
B  Type 1 loss by census
0
3
6
9
12
Generation
0
10
20
30
40
50
Probability (%)
C  Type 1 fixation by census
All cohorts at G1
Mixed at G1
Mixed through G4
Condition
69.5
70.0
70.5
71.0
Replete probability (%)
D  Resource at generation 1
First loss, fixation and resource composition of surviving cohorts
A–C show exact lines, open sampled markers, and observation limit H=4.
Protocol markers: circle authored, square inverted, triangle neutral, diamond uninformative.
Figure 25: Ecological first passage from an initially mixed census.
A shows continued mixing and B and C show
cumulative first loss and fixation by each census. Exact lines and sampled records cover the full simulated window.
Marker shapes identify the cue protocols in all 4 panels. Dotted guides mark the shorter observation limit, where the
shorter record censors cohorts still mixed. D shows first-generation resource repletion for all cohorts, cohorts mixed at
the first generation, and cohorts still mixed through the observation limit.
3.9.6
The composed process separates resource effects from inherited-type effects
Retained cues, types, actions, reproductive factors, parent draws, resource transitions, and state laws permit reconstruc-
tion of the component mechanisms. The demonstration shows how the analytically separated relations compose into a
reproducible ecological process with inherited environmental state.
The resource and inherited-type effects answer different questions within the same joint process. A biological use would
require evidence that actions modify an environmental state encountered by later reproductive units, and that the
stated inheritance mechanism carries the relevant phenotype. The finite synthetic feedback contrast supplies a test
construction for those questions rather than their empirical answer.
This distinction has a classical ecological analogue.
An ecological outcome can vary because heritable composition
changes, because the same types express different phenotypes, or because the environment acts directly on the outcome
(Ellner et al., 2011). The model’s feedback and neutral-reproduction contrasts identify specified interventions on its
107

## Page 109

own resource and sampling laws. In a biological comparison, measuring the resource and the inherited carrier across a
matched census would help distinguish these pathways. A community yield partition instead defines its own carrier and
baseline, as in Loreau and Hector’s Price-analogous comparison of species yields in mixtures and monocultures (Loreau
and Hector, 2001). The same covariance form can therefore organize different ecological questions without supplying a
common ancestry model.
3.10
Classical stochastic channels, operator embeddings, and measurement order
3.10.1
The diagonal embedding recovers the classical channel on its restriction
The diagonal operator construction gives a different kind of recovery.
Equation (59) embeds an authored column-
stochastic state channel into a completely positive trace-preserving map without changing its diagonal predictions.
It supplies an exact classical subcase of a broader state language. The separate sequential-measurement protocol in
Equation (60) uses noncommuting projectors and a separately prepared state; it is not an inferred property of the
ecological model. Physical quantum biology, effective operator probability, and quantum computation require distinct
model and empirical commitments (Lindblad, 1976) (Wang et al., 2014) (Xu et al., 2021).
The representational recovery retains the authored state channel and its probability law on the diagonal restriction.
The separate projector protocol instead adds a declared order-sensitive intervention. These are different constructions:
the first preserves a classical transport calculation, while the second tests a specified operator update law and does not
establish a physical quantum mechanism in the biological examples.
3.10.2
Numerical checks confirm the embedding and expose order dependence in a separate probe
The diagonal embedding extends the classical probability representation used in the concordance while retaining the
stipulated state-transition law.
This finite linear-algebra witness compares the same state prediction and prior-to-
prediction relative entropy in each representation.
The 2-state authored GNN channel satisfied Kraus completeness with maximum error 1.11022×10−16, diagonal transport
equality with error 1.11022 × 10−16, and trace preservation with error 1.11022 × 10−16. The relative entropy from the
authored prior to its transported state law was 0.020411, and its discrepancy from the directly computed operator
expression was 0. These values demonstrate recovery of the classical calculation on the stated support.
The separate projective probe recovers order dependence for a specified instrument protocol. The maximum difference
between the order-reversed joint tables on common outcome axes was 0.25; the projector commutator had Frobenius
norm 0.707107. The initial state, operators, joint tables, and consistency checks are retained alongside the classical
channel embedding. An explicit classical rival reproduces the order tables. Store a bit, initially zero. Reading the
retained axis returns the bit unchanged. Reading the other axis emits a fair bit and independently resets the stored bit
to a fair draw. Enumerating the orders gives tables that match the projective calculation with maximum error 0. The
rival addresses exactly the tested protocols, so these order tables alone do not discriminate an operator update from
classical disturbance.
Figure 26 places the recovered classical prediction beside the separate order-dependent measurement probe, using
common outcome axes for the latter.
Together, the calculations separate classical recovery in a commuting representation from order dependence under chosen
interventions. They supply a bounded concordance of formalisms; establishing biological use of the additional operator
structure would require independent evidence about a physical substrate and its interventions.
108

## Page 110

0
1
Current state
0
1
Next state
0.900
0.300
0.100
0.700
A  Classical state channel
0
1
State
0
1
State
0.600
0.000
0.000
0.400
B  Embedded diagonal output
0
1
X outcome
0
1
Z outcome
0.500
0.500
0.000
0.000
C  Measure Z then X
0
1
X outcome
0
1
Z outcome
0.250
0.250
0.250
0.250
D  Measure X then Z
0.0
0.2
0.4
0.6
0.8
1.0
Probability
Classical transport and measurement order
All panels share a probability scale. The order protocols share the same labeled outcome axes.
Figure 26: Classical transport and order-dependent measurements on finite states. A shows the authored transition
matrix and B shows the transported diagonal state. C and D show the joint probabilities for the sequential measurements
on the same labeled outcome axes. A shared grayscale key maps darker cells to higher probabilities.
109

## Page 111

4
Discussion of biological scope and empirical tests
4.1
Scope, evidence, and tests across biological settings
4.1.1
Analytical and synthetic evidence establish recoveries, not natural-population results
An inference-sensitive trait can change an individual’s actions, alter its reproductive contribution, and change the
environment in which descendants develop. Each step acts on a different quantity. The concordance specifies the links
and uses recoverable classical cases to check what survives their composition. A statistical identity can constrain the link
between paired distributions, while a causal claim about an organism requires a measured or experimentally justified
process connecting them.
This approach builds on a classical quantitative biology that already includes nonlinear dynamics, stochastic events,
interaction and memory. Biochemical kinetics and metabolic feasibility retain their own state variables, conservation
conditions and physical units (Horn and Jackson, 1972) (Varma and Palsson, 1994).
A generative description can
incorporate those mechanisms into a world model and connect measurements to latent states. The inferential objective
alone does not supply their constitutive laws. The same discipline applies to the population, learning and ecological
domains developed here.
The simulations make selected connections executable and recover predictions from declared synthetic mechanisms.
Machine-checked proofs connect the probability laws for inference and action to evolutionary accounting under explicit
assumptions (Friedman, 2026b). The central biological question is consequently specific: which additional mechanisms
improve prediction of observations, behavior and descendants while preserving the classical relations that the target
system satisfies? The following domains identify the analytical gain and the measurements that could answer that
question.
This division follows a point that Fields, following Friston, makes about the free energy principle, which he calls “a formal
physical principle, not an empirical claim” (Fields, 2026). Empirical tests then concern assumptions about particular
systems and not the principle. The same separation holds here at classical scale. The identities and counterexamples
are proved or enumerated for declared finite kernels, and the measured comparison on mouse foraging records tests
descriptive leaving rules and not the principle. Fields also argues that treating a system as an agent requires treating
its environment as an agent. The models here do not do this. The environment is a supplied stochastic process with no
recognition law, so the asymmetry between controller and world is an assumption of the construction, and a symmetric
treatment would be a different model.
4.1.2
Competing mechanisms must share observations, scoring rules, and held-out units
The shared empirical opportunity is modular identification. A study would first define the biological carrier, available
observations, feasible actions, inheritance mechanism and reproductive endpoint. Longitudinal measurements could
then link cue and action histories to parent-offspring records, while environmental manipulations test the observation
and payoff maps separately. Behavioral fit, inherited response and population prediction provide different validation
targets. A component that succeeds on a target and fails another locates which proposed connection needs revision.
Competing mechanisms should share the same observations and scoring rules, with the relevant unit held out before
fitting. For a controller, that unit can be a cue schedule or a new individual. For ecological inheritance, it can be
an independently conditioned environment. For an inherited response, it can be a family or cohort chosen so that
shared environment and ancestry can be distinguished. A failed held-out choice prediction challenges the policy or
observation law. A correct choice prediction paired with a failed offspring prediction challenges the link from behavior
to reproduction. Failed descendant predictions after those links have been calibrated motivate rechecking transmission or
the retained ecological state. The supplemental prospective validation matrix specifies the corresponding measurements
and interventions.
4.1.3
Simulation uncertainty answers a narrower question than uncertainty about the biological system
Simulation uncertainty belongs to this design but answers a narrower question. Monte Carlo standard errors quantify
precision for a simulated mean under fixed generating inputs (Morris et al., 2019). Bootstrap mean intervals, realized-
population dispersion and endpoint-absence intervals target different objects. Paired random streams preserve a declared
computational contrast; separate population-size streams remain unpaired. In switching, an entire environmental history
110

## Page 112

is the replicate, while the private cue and action draws have already been averaged inside the cohort. These distinctions
prevent numerical precision from being mistaken for uncertainty about an unobserved biological world.
Progress across scales depends on whether those links transfer when the conditions change. The classical recovery cases
give the comparisons a common baseline.
The added observation, action and inheritance mechanisms can then be
evaluated on the particular predictions they change.
4.2
Bayesian conditioning, reproductive selection, and variational free energy
4.2.1
Reproductive weights act as likelihoods only under a measured observation design
Normalized reproductive selection and Bayesian conditioning share an operator when reproductive weights are pro-
portional to likelihoods for the same supported observation (Harper, 2010). Supplying that likelihood map turns an
algebraic resemblance into an exact correspondence. Its interpretation still depends on the carrier: inherited-type fre-
quencies describe a population, while a controller’s recognition law describes uncertainty about hidden states. Their
composition permits inference-sensitive behavior to affect reproduction without treating the population and the organ-
ism as the same inference system. Campbell argues that the mathematical frameworks of selection are equivalent to
Bayesian updating (Campbell, 2016). The result here agrees at the level of the normalized operator and adds a limit,
because the equivalence identifies relative weights and leaves abundance unidentified. Czégel and colleagues extend the
replicator–Bayes correspondence to hierarchical populations under multilevel selection (Czégel et al., 2019); the present
analysis does not model multilevel selection and so does not test that extension. In the simulation of Ramírez and Mar-
shall, an inherited prior is updated with noisy cues, fitness rises with the accuracy of the posterior, and priors become
accurate over evolutionary time (Ramírez and Marshall, 2017). There the prior belongs to the genotype and fitness is
a function of posterior accuracy. Here the controller carries the prior and the reproductive weights are a separately
specified law, so that simulation motivates the question of where a prior comes from without testing the identification
of weights with likelihoods.
Normalized agreement also leaves a measurement boundary. Multiplying every admissible reproductive weight by the
same positive factor preserves the selected law. When the ancestral law and the pre-transmission selected law are known
exactly, they determine relative weights on occupied ancestral support, leaving the common scale unidentified; they do
not determine absolute offspring productivity or weights for absent ancestral types.
The correspondence therefore
needs reproductive counts or an independently justified output scale before it can predict abundance. An observed
descendant law adds the separate transmission problem and cannot simply be substituted for the selected ancestor law.
This is a consequence of the normalized selection operator and its scale invariance, rather than an additional biological
identification inferred from the Bayes analogy (Harper, 2010).
When cues are measured within assigned environmental histories, the observational design also determines the history
distribution. Draws from equally weighted histories and draws pooled across descendants can give different inherited-type
frequencies. The latter add history-specific absolute reproductive output to the within-history weighting. Estimating
that output requires recording the histories of the source cohorts as well as their later contributions. A change in the
chance of observing a cue can inform the recognition law through the likelihood, while a change in total descendants
can alter the ancestry sample through its census rule.
The formal results specify instances of this connection. Selection of the actual model-predicted state law by its observa-
tion likelihood attains that model’s posterior-form VFE bound. The policy posterior also has a normalized reweighting
form, now on the policy carrier and with exponential EFE weights. These constructions identify reusable mathematics
across inference and selection. A biological offspring map remains an independently specified function, so an equality
of policy weights does not by itself identify reproductive success. The support assumptions, including the distinction
between totalized finite divergence and conventional logarithmic divergence, determine which interpretation is available.
4.2.2
Interventions on cue reliability and offspring consequences distinguish policies
Classical statistics helps specify what a useful observation map must preserve. Fisher’s formulation of likelihood and suf-
ficiency concerns information about a declared sampling model (Fisher, 1922); relative-entropy projection adds explicit
reference-support and feasible-set conditions (Csiszár, 1975). In the present construction, retaining ancestry together
with transmitted output preserves the selected-to-ancestor contrast under the formal theorem’s positive-reference hy-
potheses. Discarding ancestry requires the separate marginal-channel analysis. Blackwell’s decision-based comparison
111

## Page 113

of experiments raises a broader operational question: a readout suﬀicient for this contrast need not preserve every
distinction relevant to a biological task (Blackwell, 1953).
Zhang and colleagues compared active inference with specified model-free and model-based reinforcement learning
alternatives in a human choice task that offered an informative cue (Zhang et al., 2025). Their active inference model fit
the task data better than those comparators, and their separate synthetic model-recovery analysis assessed discrimination
within the chosen model set. An evolutionary application would need a second test. Vary the information available
from a cue after fixing all payoff-relevant choices, then test how the same cue influences decisions when it can affect
later payoff. Compare held-out choices with a cue-insensitive baseline and an explicit information-sensitive alternative.
Independently measured offspring counts determine whether the policy difference changes reproductive output.
These distinctions suggest direct interventions. Changing cue reliability tests the observation model; changing offspring
consequences while retaining the controller tests an asserted identification of action value with reproductive value.
Behavioral predictions, recognition-sensitive responses and reproductive outcomes can then be compared separately.
Broader variational and Bayesian-mechanical accounts motivate connections among physical trajectories and inferential
descriptions (Friston et al., 2023) (Ramstead et al., 2023). Applying those accounts to a measured system additionally
requires the proposed physical partition, path law and temporal assumptions. The version-specific counterexamples
examined by Biehl and colleagues make those requirements substantive research questions (Biehl et al., 2021), distinct
from the operation of the explicitly constructed finite controller. The heuristic argument that a system with a Markov
blanket appears to perform active Bayesian inference (Friston, 2013) and the analysis of weakly coupled linear stochastic
systems, which finds the blanket condition and the restrictions on solenoidal flow valid only for a narrow range of
parameters (Aguilera et al., 2022), address continuous dynamics.
A published comment argues that those results
stand but do not undermine the principle (Ramstead and Sakthivadivel, 2022). The finite kernels here are declared by
construction, so the critiques and the reply bear on any physical reading of them and not on their internal identities.
Colombo and Wright examine the status of the principle as a first principle in the life sciences (Colombo and Wright,
2021), and the present results do not settle that question.
4.3
Price accounting for reproductive selection and trait transmission
4.3.1
The Price interface separates reproductive selection from transmission
Price accounting retains the biological sequence of differential reproduction and assigned descendant change (Price,
1970) (Price, 1972a). The rectangular construction makes that sequence usable when parents and descendants occupy
different finite carriers. A transmission kernel maps descendant observables back to parental conditional expectations;
the comparison then requires commensurable trait units and an explicit ancestry assignment. Development, mutation or
a changed trait description can enter through that map while the population-weighted accounting remains available. The
covariance partition is exact given the ancestry assignment. A causal interpretation of its terms requires substantive
assumptions about causal structure, represented as a causal model connecting trait, environment, and reproductive
output (Okasha and Otsuka, 2020).
Chronological composition strengthens this interface. Successive admissible reweightings on the same carrier combine
by multiplying their weights, while observable transport through successive inheritance stages composes through the
conditional inheritance laws. These results permit a model to insert a developmental or transmission stage without
inventing another population-accounting convention. A likelihood-selected parent law is therefore a possible input to a
broader reproductive process. Mutation remains a distinct operation because it can recreate an inherited type absent
from the parental support.
The direction of change also becomes more precise. Pure selection changes the mean of the same fixed reproductive
function by the stated nonnegative variance contribution. Fisher’s fundamental theorem states that the rate of increase
in fitness equals the genetic variance in fitness (Fisher, 1930). Price’s derivation of it identifies the selection component
of the rate of change in fitness with additive genetic variance. Our fixed-weight identity uses the variance of supplied
reproductive weights on the parental carrier (Price, 1972b). Transmission and later evaluation contribute additional
terms with unrestricted signs. A nondecreasing potential requires the extra covariance and row-expectation conditions
given by the formal target. Frank’s information analysis likewise isolates selection’s contribution while retaining changes
in coordinates and evaluation (Frank, 2012). He also shows that Fisher information arises as an intrinsic metric of
selection and that maximizing it leads to the fundamental theorem (Frank, 2009); the fixed-weight identity here uses
the variance of supplied weights and does not rely on that metric. Baez and Pollard review conditions under which
112

## Page 114

relative entropy does not increase under replicator and Markov dynamics (Baez and Pollard, 2016). The single-census
divergence here measures enrichment relative to the parental law, and the monotonicity conditions above are stated
separately.
Classical work devoted to linkage and selection provides historical context for this accounting program
(Shahshahani, 1979). The present propositions identify the finite operator conditions needed to retain the accounting
through specified inheritance stages.
A single-census divergence measures enrichment relative to the parental law.
Eﬀiciency of information gain across selection histories has instead been measured using regret, with bounds tested
experimentally (McGee et al., 2026); comparing them requires specifying the comparator and the entire history. A
monotone distribution-level free fitness has also been constructed for evolutionary processes (Iwasa, 1988). Its process
and reference distribution differ from the mean of the currently evaluated reproductive weights used here.
4.3.2
Tests need linked reproductive records and censuses that respect reproductive value
The empirical consequence is a demand for linked reproductive records. Parentage, parental phenotype, descendant
phenotype and the census defining output determine which terms can be estimated. A covariance partition alone does
not identify why a trait changes reproduction or why descendants differ.
Environmental and frequency-dependent
evaluations need a declared comparison schedule, because different intermediate counterfactuals can assign interactions
differently. The analytical generalization thus provides an exact ledger within which mechanistic and causal hypotheses
can be tested.
When offspring output is random, normalizing mean output and averaging realized reproductive shares can give different
predictions (Rice, 2008). Suppose lineages are equally represented, the first of which produces 1 or 3 offspring with equal
probability and the second of which always produces 1. The first lineage’s expected realized share is 5
8, while normalizing
the mean offspring outputs gives it 2
3. The clonal precision witness uses the latter weighting rule. Applying the former
to data would require the joint distribution of offspring output and a treatment of censuses with no descendants. In
finite populations realized relative fitness is itself random, and how fitness should be defined and measured there is a
question in its own right (Hansen, 2017). A model that normalizes expected outputs must state when that quantity
represents the expected share in a realized cohort.
Reproductive value extends the census comparison to structured life histories. Raw count and stage-weighted count
answer different questions when an intervention shifts the ages of surviving individuals or new descendants. The fixed-
reference ranking reversal locates a testable disagreement even when the policies and their immediate vital rates are
measured accurately. One can record surviving and new individuals by stage, estimate the continuation projection on an
independent cohort, and then compare value-weighted predictions with the growth of descendants. Density dependence,
shared environments and repeated policy interventions may invalidate a single constant reference projection (Leslie,
1945) (Engen et al., 2009).
Field records show that stable or changing phenotypic means can hide opposing demographic contributions. In the
Rum red deer analysis, heavier birth weights were associated with a viability advantage, while offspring were on average
lighter at birth than their parents had been. The authors’ age-structured accounting attributed the observed stasis to
opposing contributions (Coulson and Tuljapurkar, 2008). Estimates of additive genetic response require inheritance data,
and validation of a decision model requires behavioral observations. A separate theoretical treatment nests selection
among behavioral episodes within demographic classes (Borgstede, 2024). Its reinforcement interpretation depends on
the specified behavioral and fitness model. The relevant comparator here is whether a cue-conditioned policy improves
out-of-sample prediction of stage-specific survival and recruitment.
A prospective comparison can randomize cue informativeness across replicated populations under matched preassigned
resource schedules. Measure choice, assigned survival, recruitment and descendant stage separately, and specify how
every cohort enters the analysis before seeing its output. Score choice predictions within held-out schedules. Estimate
continuation values from an independent reference and compare stage-weighted and raw census predictions on the same
cohorts. Evaluate equal-history and pooled predictions separately, because cohort normalization removes variation in
total expected value. If a policy changes the resource history itself, analyze the realized history as part of the joint
process after the cue intervention.
The 2-locus witness identifies a particular reason for an apparent change in selection across cohorts. Linked backgrounds
can change the mean reproductive output assigned to each focal allele even when every haplotype’s output is fixed. A
focal Price covariance still accounts for the change in each cohort. Transferring that covariance to another cohort requires
knowing how the backgrounds are distributed there. Classical multilocus approximations make such transfer conditional
113

## Page 115

on their dynamical assumptions (Barton and Turelli, 1991). A study could compare populations with matched starting
allele frequencies but different haplotype associations, measure contributions before transmission, and phase parental
and descendant haplotypes. A cue-conditioned model can then be evaluated on choices within each background before
testing either the focal or haplotype-level model on descendant censuses. This separates evidence for a change in behavior
from evidence for a change in which backgrounds reproduce.
4.3.3
Lineage dynamics and descendant ascertainment need separate records
A trajectory model fitted only to descendants can recover branch frequencies specific to that sampling design, because
the conditional branch probabilities depend on their later contribution to the census. The same data could reflect an
upstream change in cue-conditioned behavior or a downstream change in survival. A test can assign cue sequences at
the cohort level, record behaviors and division or survival events before sampling descendants, and compare separately
the likelihood of forward trajectories and the likelihood of the terminal ancestry sample. When shared histories differ in
total abundance, retain the census sizes and compare pooled ancestry against predictions on held-out cohorts. Within-
cohort probabilities alone leave the relative contribution of different histories unidentified. Inference from temporal
allele samples can jointly model a latent frequency trajectory and its observations (Schraiber et al., 2016). Applying
that strategy to deadline-selected data requires an additional inclusion likelihood describing how trajectories entered
the study.
Loss by death and loss from observation require separate records or assumptions. Genthon and colleagues distinguish
forward lineages conditional on survival from the full set of forward paths in incomplete cell trees (Genthon et al.,
2023). Recording extinctions and incomplete tracking allows either process to enter the observation law. A cohort with
no living terminal descendants cannot furnish a conditional retrospective draw, though it contributes zero leaves to a
pooled census with other surviving cohorts. In a fixed-size Wright–Fisher experiment, cohort counts are constant by
model construction, so size alone does not shift the pooled history weights. The identity still depends on the histories
sharing the same census unit and sampling effort.
4.4
Wright–Fisher sampling, genetic drift, and fixation in finite populations
4.4.1
Offspring means and census laws are different predictive objects
A selected descendant law becomes a stochastic population process when it is used to draw integer offspring counts.
The implemented Wright-Fisher construction retains this generational replacement mechanism and its finite population
constraint. An inference-sensitive phenotype can alter parental weights upstream, while the reproductive sampling law
retains its classical meaning. Exact enumeration of the finite count process supplies a reference for means, dispersion
and endpoint absence; the floating-point calculation remains distinct from the random populations it evaluates.
This separation changes how a deterministic trajectory should be interpreted. Its update can equal a population’s next-
generation conditional mean without giving the mean trajectory over subsequent generations. Nonlinear reproductive
normalization acts on the realized parental composition, so iterating a conditional mean generally loses information
carried by the distribution of population states. The FEP extension preserves that distinction by keeping behavior,
reproductive weighting and sampling as separate operations. It consequently exposes a choice that a biological model
must make: retain the stochastic population law, justify a deterministic limit, or quantify its approximation error.
Classical stochastic biology already distinguishes different such limits. Haldane’s rare-lineage treatment uses an offspring
distribution to address survival and loss (Haldane, 1927). Kimura’s continuous neutral-drift model makes its reproductive
assumptions and large-population approximation explicit (Kimura, 1955). Those treatments provide substantive alterna-
tives to an expected-abundance calculation. In the present finite sampling studies, mutation can restore a missing type,
so endpoint absence is a reversible event unless the reproductive process makes it absorbing. The phenotype-switching
abundance study retains environmental randomness but does not simulate this integer demographic uncertainty.
4.4.2
Tests of drift use parentage records and temporal samples
A biological comparison should therefore measure reproductive averages and reproductive variation. Parent-offspring
counts, census size, population structure and repeated environmental exposures can distinguish mechanisms with similar
mean responses but different drift. Manipulating cues or action costs across independently replicated populations would
test whether the added controller predicts those distributions as well as behavior. Density regulation, heterogeneous off-
spring numbers, overlapping generations or spatial assortment would require revised reproductive laws. Their relevance
114

## Page 116

can be assessed through departures from the retained count distribution rather than by transferring a fixed-size result
unchanged.
Temporal allele samples add an observation law to the demographic transition. Bollback and colleagues jointly estimated
effective size and selection at a single diallelic locus using a diffusion and separate binomial sampling (Bollback et al.,
2008). In a finite implementation, complete censuses give the count directly and subsamples require an observation dis-
tribution appropriate to the assay. Fitting the components and predicting whole held-out trajectories from independent
populations could test whether the model separates demographic dispersion from measurement variation.
A count trajectory by itself can confound the parent-number distribution with assay noise or a shared exposure. Indepen-
dent draws at a fixed parental composition give the Wright–Fisher conditional variance. Family-size overdispersion or
a resource encountered jointly by a cohort can change replicate variance while leaving the same mean (Cannings, 1974).
An empirical design would couple independent cohorts to separate resource histories, obtain within-cohort parentage
counts and repeat the assay on the same census. Those observations distinguish a stochastic offspring kernel from an
observation kernel and allow the transition law to be evaluated at multiple moments.
The neutral martingale provides another check. Latent frequency increments over nonoverlapping intervals are uncorre-
lated under the closed, neutral model. Adjacent observed increments share a census measurement with opposite signs,
so independent measurement errors can induce negative covariance under that null. Buffalo and Coop corrected for
shared sampling noise in a reanalysis of experimental selection data and found patterns consistent with linked selection
(Buffalo and Coop, 2020). Temporal covariance can flag a missing process in a neutral model. Attribution in a new
system requires accounting for migration, linkage and environmental changes.
The exact pair probability in Equation (17) supplies another endpoint. A population model calibrated only to type
fractions can miss parentage changes within a recorded type.
For matched cues and repeated population histories,
compare family factorial moments, pair ancestry and the type-count transition together. Positive conditional parent
concentration has a direct single-generation interpretation for independent draws. More distant genealogical times and
merger patterns have their own model conditions, including the existence of a suitable time scaling (Sjödin et al., 2005).
Kingman’s coalescent describes the genealogy of a sample from a large haploid population as a Markov chain (Kingman,
1982). The pair probability above is an exact finite-population quantity and takes no such limit.
4.4.3
Outcome-ascertained data require a corresponding likelihood
A population study that starts all cohorts together and keeps their losses can estimate the probability of fixation as well
as the distribution of the paths that fix. A study that retains only trajectories with a documented endpoint estimates
a conditional distribution. When fitting such a sample, the unconditional path weight of a retained trajectory must be
divided by the probability of inclusion under each candidate demographic model. Discarding the deadline, initial count
or failed cohorts can erase information that distinguishes selection from ascertainment. Zhao and colleagues show how
conditioning on fixation can create an apparent selective force in a diffusion analysis (Zhao et al., 2013a). The exact
discrete example shows the effect even when the supplied reproductive law is neutral and reports a change in descendant
dependence as well as a shift in mean frequency.
A coarse census that only records absorption loses which allele fixed even when its transition process closes. Biological
interpretation therefore requires that the readout preserve the event relevant to the question. A prospective comparison
could follow cohorts with known initial counts, record the absorbing outcomes through a declared deadline and fit
inclusive and endpoint-selected observations using their respective likelihoods. An inference-sensitive reproductive model
would need to predict how the inclusive count law changes under cue or action interventions. A change explained by
reweighting the same inclusive law is evidence about the sampling rule.
4.5
Lande–Arnold selection gradients and the inherited response
4.5.1
Inherited response follows from selection only through a stated transmission model
Quantitative genetics adds a mechanism to population accounting: inherited variation must connect selected parents to
descendants. The synthetic trait constructions supply additive breeding values, environmental contributions, reproduc-
tive weights and unbiased mean transmission. Their Gaussian responses recover the stated single-generation relations
under those distributional assumptions. Lande and Arnold distinguish measured phenotypic selection from inherited
115

## Page 117

response (Lande and Arnold, 1983); the supplied genetic covariance G consequently performs biological work that a
regression of reproduction on phenotype cannot replace.
The residual conditions locate the boundary of that recovery. A least-squares phenotypic projection makes its residual
orthogonal to phenotype, while the genetic-response prediction requires the corresponding covariance with breeding value
to vanish. Environmental covariance can make a phenotype predict reproduction even when changing that phenotype
would not reproduce the association (Rausher, 1992). Correlated inherited traits introduce another distinction: removing
genetic covariance while preserving marginal variances can change the response under the same applied selection. These
are different hypotheses about inheritance and environment, not alternative names for an action objective.
An active-inference extension can make a sensory parameter, preference-related phenotype or behavioral precision part
of the expressed trait system. Predicting its inherited response then requires a transmission mechanism appropriate
to that carrier. The clonal precision example supplies such a mechanism; it does not supply diploid segregation or
an additive breeding-value interpretation. The analytical generalization is the ability to compose a specified inference-
sensitive phenotype with conventional response accounting, while keeping the genetic and environmental conditions
visible.
4.5.2
Field tests of genetic change and reaction norms
Phenotypic trends and inferred inherited response can diverge. In a longitudinal study of collared flycatchers, Merilä
and colleagues reported a decline in mean fledgling condition alongside an increase in estimated mean breeding value
(Merilä et al., 2001). Hadfield and colleagues showed through analysis, simulations and reanalyses of other populations
how treating predicted breeding values as observations can distort tests of genetic trends (Hadfield et al., 2010). A
test of the proposed controller-to-inheritance link should therefore propagate uncertainty and dependence in breeding
values and model environmental changes between cohorts. It can then compare phenotypic trajectories and descendant
predictions under competing inheritance models.
In St Kilda Soay sheep, Morrissey and colleagues obtained positive breeder-equation predictions for adult weight and
hind-leg length. Estimates based on additive genetic covariance with relative fitness were near zero for weight and
negative for hind-leg length, with substantial uncertainty (Morrissey et al., 2012). The contrast shows how estimates
of the paired responses can differ under the same pedigree and census. It leaves open which environmental effects or
unmeasured traits account for the difference.
An organismal claim about how inference affects selection requires the appropriate causal pathway through reproductive
components. For example, cue reliability can alter exposure or foraging behavior, while the same environment can
independently change survival or fecundity. A path analysis assigns such contributions under a specified causal model
(Henshaw et al., 2020). Measuring the components and randomizing cue availability and an independently calibrated
action cost would test the modeled pathways. Estimating the genetic component then requires independent transmission
evidence, even where the pathway to reproductive output is supported.
Empirical use would combine phenotype and reproductive records with a justified pedigree, genomic or breeding design
and an environmental model. Common-environment comparisons can help separate inherited effects from shared causes.
Cue, resource and action-cost interventions can then ask whether a fitted controller predicts the change in reproduction
that drives inherited response. Extending the prediction across generations also requires the covariance structure to be
updated or its stability justified. Recombination, changing genetic variance, parental effects and a moving environment
become explicit model additions, with consequences that can be checked against descendant observations.
Reaction norms add a second level of context to those environmental controls. A breeding design spanning the same cue
environments as the controller experiment can estimate cross-environment covariance, so a shared inherited response
can be distinguished from independent local responses. A held-out cohort under a changed cue schedule tests within-
lifetime plasticity. Related descendants measured in common environments test a change in inherited reaction norms.
These estimates depend on how reproduction is pooled across habitats and on the pedigree, age and environment terms
supplied to the analysis (Via and Lande, 1985) (Charmantier et al., 2008).
116

## Page 118

4.6
Kelly–Cohen growth and cue-driven switching in fluctuating environments
4.6.1
Growth depends on how reproduction is aggregated across individuals and histories
Growth in a varying environment depends on how reproduction is aggregated across individuals, lineages and time.
Kelly’s capital-growth analysis supplies a classical multiplicative-growth construction under its betting assumptions
(Kelly, 1956). Cohen’s dormant-seed model and Levins’s heterogeneous-environment framework motivate retention, spe-
cialization and diversification as distinct biological strategies (Cohen, 1966) (Levins, 1962). Within-generation offspring
variation introduces another population effect, addressed under the assumptions of Gillespie’s analysis (Gillespie, 1974).
These sources support a family of comparisons whose reproductive census and environment law must be specified.
The switching construction makes a member of that family executable.
Inherited phenotype composition is propa-
gated through a shared Markov environment; private cues and action randomization are averaged within the expected-
abundance cohort. Retain/switch actions change phenotype compatibility, while the external environment follows its
own law. The controller infers phenotype mismatch using its declared likelihood and a uniform prior at the start of
each lifetime. Even when likelihood reliability agrees with the world, that prior need not describe the phenotype- and
history-conditional environment encountered by the population. The model therefore exposes the benefit of present
cues and the predictive information omitted by the reset.
Finite-history enumeration evaluates expected log total abundance over the declared horizon. The logarithm is ap-
plied within each environmental history before histories are averaged. This gives environmental persistence and initial
composition an explicit role, and separates the score from expected individual log offspring or a normalized fixed-size
census. The cue-blind switching grid supplies substantive diversification comparators; selecting its best member offline
defines a bounded benchmark. An asymptotic exponent or a survival probability would need additional temporal and
demographic assumptions.
Information can matter differently within this comparison. Donaldson-Matasci and colleagues and Rivoire and Leibler
relate environmental information to growth under specified strategies, inheritance and signal structures (Donaldson-
Matasci et al., 2010) (Rivoire and Leibler, 2011). Sensing and spontaneous switching consequently need to be compared
under the same physical process (Kussell and Leibler, 2005). Here the symmetric sensor and retain/switch channel
make the information term action-invariant, so the native EFE and preference-only policies coincide. That recovered
equality identifies a real boundary of the controller construction: adding an epistemic term does not guarantee a distinct
behavioral effect. A held-out comparison on measured records now exists for a related question. Among descriptive
leaving rules fitted to public mouse patch-foraging decisions, the belief-state reward rate rule scores best within animal
and with a single animal held out. It is a hazard model, not the discrete controller studied here, and it does not test
reproduction or growth, so it leaves this construction’s value of a cue untested.
4.6.2
A test of cue use against blind diversification
The microbial anticipation studies suggest a discriminating schedule for cue-dependent switching. Expose replicated
lineages to cue–stress sequences that differ in predictive timing while matching cue and stress frequencies. Measure
the preparatory response before stress, the cost when the cue is followed by no stress, and growth after the transition.
Compare transfer to new delays with the predictions of a fixed regulatory response and a controller that updates its esti-
mate of cue reliability. The published transcription and growth experiments supply precedents for these measurements
(Tagkopoulos et al., 2008) (Mitchell et al., 2009). Their mechanisms need their own observation and response models.
Simons’s field manipulation of germination timing in Lobelia inflata measured survival across within-season germination
intervals and across 5 seasons. The estimated temporal variation was suﬀicient in his model to account for the observed
degree of diversification (Simons, 2009). A corresponding switching experiment would record arithmetic offspring and
lineage log growth for diversified and undiversified cue-blind strategies at matched costs. Comparing those strategies
with a cue-responsive arm and a cue-shuffled control under the same environmental histories would separate spontaneous
diversification from response to predictive information. The measured foraging records already allow such a test of cue
use on behavior alone, namely whether information about past rewards improves held-out prediction of leaving decisions.
That test uses 8 animals under a single task and cannot show that the animals use the rule, so it complements and does
not replace the reproductive measurements described here.
Acar and colleagues provide a measured switching comparator under controlled environmental schedules (Acar et al.,
2008). Their growth-derived population ratios are not direct mixed-population competition counts, and the present syn-
117

## Page 119

thetic application is a separately authored process. A fitted extension would require environmental histories, switching
kinetics, cue measurements and reproductive observations. Calibrated likelihoods, revised priors or retained memory
could then be compared through held-out growth and behavioral predictions. Independent exposure histories would be
the environmental replication unit; individual observations inside a shared expected-abundance cohort would not create
additional environmental replicates. In alternating carbon environments, previous lactose exposure shortened the lag
on renewed exposure in bacteria (Lambert and Kussell, 2014). A history-sensitive response of that kind is an empirical
competitor to a model that resets individual beliefs and retains history only through phenotype composition.
4.7
Generative filtering, precision learning, and synaptic adaptation
4.7.1
State inference differs from parameter learning and contact change
Learning changes a different biological object from inherited-type selection.
State inference updates a recognition
law within a lifetime; parameter adaptation changes how observations are interpreted; structural adaptation changes
which physical inputs a system receives. The synaptic construction makes those levels explicit through native GNN
phase conditioning, residual-based precision updates and contact relocation. The developmental and variational models
motivating this construction distinguish fast activity from slower parameter and structural change (Kiebel and Friston,
2011) (Friston et al., 2023). The analytical extension is their composition in a declared observation process, with each
update retaining its own carrier and assumptions.
That decomposition matters for the learning claim.
Posterior-weighted residuals support an approximate precision
update, rather than an exact posterior over every latent state and parameter. High-versus-low precision screening uses
a conditional residual score; it differs from analytic Bayesian model reduction with a common likelihood and changed
priors (Friston et al., 2018). The separate supervised study receives generating-state labels and therefore has an exact
observed-state conjugate interpretation unavailable to a general hidden-state learning problem. Expected free energy
also retains its specified action convention rather than following uniquely from moving variational free energy into the
future (Millidge et al., 2021).
The structural intervention changes physical contacts, so adaptive and fixed-contact arms can receive different observa-
tions even when latent waves and noise are paired. Their held-out score contrast evaluates that complete intervention
at frozen fitted parameters. It cannot be read as a comparison of predictors fitted to the same fixed biological dataset.
Phase alignment, predictive score and contact structure provide complementary readouts; none is automatically an off-
spring measure. Coupling learned parameters to transmission or reproduction would require an additional developmental
and inheritance model.
4.7.2
Tests of adaptation use interventions and held-out sequences
A classical kinetic model can also learn a compact input–output description from perturbations without assuming that
the cell represents a latent posterior. The chemotaxis work of Shimizu and colleagues provides a measured example
using controlled temporal stimulation and a molecular readout (Shimizu et al., 2010). In a prospective comparison,
a fitted kinetic feedback model and a GNN observation model would have to predict the same amplitude, phase and
recovery readouts on new input sequences. A common readout and a matched stimulation protocol make improved
predictive transfer distinguishable from changed sampling.
For biological application, repeated sensory or neural measurements could test state predictions, while controlled contact
or input perturbations could test the proposed structural mechanism. Freezing parameters before evaluation separates
adaptation from predictive assessment. Shared-input and changed-input comparisons would answer different questions
and should be designed accordingly. Bongard and Levin’s polycomputing proposal offers a further operational extension:
specify several tasks and readouts supported by the same substrate, then intervene to determine which functions covary
or can be preserved separately (Bongard and Levin, 2023). The current model’s multiple readouts make such questions
expressible; demonstrating biological polycomputing would require the corresponding measurements and interventions.
Isomura and colleagues stimulated cultured rat cortical neurons with inputs generated by stochastically mixing 2 hidden
sources. The neurons self-organized to encode the sources, pharmacological changes in excitability disrupted the inference
in a way consistent with changed prior beliefs, and changes in effective synaptic connectivity reduced variational free
energy as predicted (Isomura et al., 2023). This agrees with the present premise that precision and connectivity adapt
under a generative model, and it is an empirical comparator for source inference and adaptation. It differs in measuring
connection strengths in a culture with no reproduction, and it contains no assay of physical contact relocation, so the
118

## Page 120

structural mechanism modeled here would need an additional structural assay. Before interpreting an estimated policy
precision, each candidate controller should be simulated at known parameter values and refitted to check parameter and
model recovery under the intended cue schedule (Smith et al., 2022). Under a preference-only softmax only the product
of precision and utility differences governs choice odds, and an information contribution that does not depend on the
action cancels from the odds as well. Table 24 makes the design consequence exact for a binary softmax choice with
precision 2, utility contrast 0.5, payoff scales 1 and 2, and known information contrasts 0 and 0.4.
Table 24: Per-trial Fisher information for policy precision and the utility contrast under 4 designs with equally weighted
conditions. A zero determinant means the paired parameters are locally confounded. Ridge change is the largest change
in choice probability when precision is multiplied by 2 and the utility contrast is divided by the same factor.
Design
Conditions
Determinant
Smallest eigenvalue
Ridge change
Single condition
1
0
0
0
Payoff contrasts only
2
0
0
0
Information structures only
2
0.003829
0.005431
0.07271
Fully crossed
4
0.004598
0.004423
0.07271
Crossing payoff contrasts alone leaves the information matrix singular, because every condition constrains the same
product.
A known action-dependent information contrast breaks that ridge.
Per trial, the full crossing raises the
determinant but not the smallest eigenvalue, so added payoff conditions refine the estimate without substituting for an
information contrast. A recovery study should therefore cross information structures with payoff contrasts, include a
lapse or cue-blind rival, and inspect recovery of precision, preference contrast, and inherited variation separately. The
reported behavioral comparison on published mouse patch-foraging records (Webb et al., 2025a) scores a belief-state
reward-rate rule and other leaving rules on held-out sessions and animals, but it does not show that the animals compute
a posterior, and it says nothing about an active-inference controller (Webb et al., 2025b). Testing inheritance or fitness
would additionally require linked reproduction and transmission records.
119

## Page 121

4.8
Moran dynamics, renormalization, and the limits of coarse prediction
4.8.1
A variational partition becomes testable through a declared Moran census process
Renormalization asks how an effective description changes when degrees of freedom and scale are transformed. Wilson’s
treatment includes elimination of fluctuations, rescaling and analysis of the resulting effective interactions (Wilson, 1983).
Polchinski makes cutoff-dependent effective Lagrangians central to a distinct field-theoretic construction (Polchinski,
1984). These accounts motivate an explicit transformation of dynamics rather than the relabeling of plotted coordinates.
A finite hierarchy can test transformed rates, retained modes and clocks without supplying a physical universality class
or a critical exponent.
The variational synthesis adds a biological individuation problem to that transformation. Its section on kinds of entities
separates reduction of slow variables from grouping by sparse particular coupling; the grouping and reduction sequence
appears in the source’s own grouping and reduction equations 7 through 10 (Friston et al., 2023). Our prescribed count-
state blocks implement a different object. They group possible states of an already defined process, rather than discover
sensory, active and internal entities from physical coupling.
A successful generator reduction therefore establishes
predictive recovery for its carrier. Identifying a corresponding biological population or developmental level requires the
additional partition and measurement model.
Fields states a related caution in observer-relative terms: “The ontology of experience is an observer-specific, model-
dependent construct” (Fields, 2026). In the finite setting here, the retained states, the lift and the observation law are
declared choices. A reduction that closes is therefore a statement about that description and not about a population
boundary found in nature. Fields’s wider claim concerns quantum systems and a scale-free ontology, which this classical
work does not test.
This distinction also clarifies the path-based evolutionary interpretation. The source’s variational-fitness lemma con-
ditions its fast–slow bridge on a genotype-to-phenotypic-path likelihood relation, and its limitations section leaves the
conditions establishing that relation open (Friston et al., 2023). A conditional stationary lift in a finite count process
does not establish that hypothesis. The separately supplied offspring map remains the reproductive mechanism in the
present examples, while the generator construction addresses a narrower question about the state needed for prediction.
Moran dynamics provide a concrete evolutionary test because individual birth-death events and their rates define the fine
process and its physical clock (Moran, 1958). The declared aggregation and lift produce a candidate coarse generator.
A valid rate matrix and stationary agreement are useful checks, but exact intertwining is the condition that recovers
the aggregated fine dynamics over the declared initial laws and times (Buchholz, 1994). Matching population size alone
does not align this clock with simultaneous generational replacement. The unsuccessful Moran threshold reduction is
informative because it exposes a failure of the chosen state description under a fully specified reproductive process. A
function of a Markov process can itself be Markov under a compatible initial preparation (Rogers and Pitman, 1981).
Invariance of the lifted subspace gives such a prepared law here, while a pure fine-state preparation tests the stronger
property for all starts. A rare pure start can disprove exact closure without showing that the failure matters often under
a field preparation, so a preparation-weighted average error belongs beside the worst case.
4.8.2
Empirical comparators show how closure could be tested across census resolutions
Leslie’s age-structured projection gives a classical precedent for checking which part of a dynamics survives a change
of resolution. His condensed construction recovers the dominant growth factor after the clock conversion while the
other roots need not retain the fine decay modes (Leslie, 1945). That calculation addresses asymptotic growth for an
age-structured census. The present generator tests ask a separate question about finite-lag transition laws and whether
different hidden compositions produce the same predictions. The clock and initial-law checks are useful in each setting
because an accurate long-run growth summary can coexist with a poor transient description.
Estimating the projection and testing its closure are separate steps. Fujiwara and Caswell used encounter histories
to estimate stage transitions for right whales, then used the reproductive information in the stage structure to build
a demographic projection (Fujiwara and Caswell, 2002). A smaller state space could preserve its estimated long-run
growth while pooling stages that differ in observability or in the fate of a newly marked individual. A test of such pooling
would compare predictions of new encounter histories and demographic contributions across the candidate partitions
under the same sampling schedule.
120

## Page 122

Ecological scale adds a distinct constraint on this test. Heterogeneity can persist across several resolutions even when
a measurement at a single resolution is informative (Levin, 1992).
A fixed observation window can suppress fine
fluctuations in the data without producing an autonomous coarse process.
To distinguish averaging from closure,
sample the same fine perturbation at several census intervals and compare predictions for preparations that share the
observed aggregate but differ in a controlled unresolved coordinate. This tests temporal resolution and latent-state
suﬀiciency separately.
An empirical comparator makes this distinction operational. Meshulam and colleagues coarse-grained measured mouse
hippocampal calcium-fluorescence signals by pairing strongly correlated variables, then examined scaling in activity dis-
tributions, covariance spectra and temporal correlations (Meshulam et al., 2019). The indicator’s response time limited
the smallest-scale temporal measurements, illustrating why a biological reduction needs an explicit observation model
as well as a dynamical clock. Those measured statistics provide useful targets for the present program. Testing an
autonomous reduced law would add held-out transition predictions and controlled initial-state or input perturbations;
agreement of marginal scaling or rescaled correlation curves alone does not supply the all-initial-laws closure condition.
This extension would connect the finite generator criteria to biological recordings without identifying the current syn-
thetic partitions with the source study’s neural groupings. Bradde and Bialek likewise treat the cutoff on a covariance
spectrum as a renormalization-style choice and report evidence of a nontrivial fixed point in retinal activity (Bradde
and Bialek, 2017). Their target is the covariance structure of measured activity, and the closure conditions here concern
forecasts under declared dynamics, so these address different properties of a reduction. Lag-dependent validation of
Markov models in molecular kinetics gives a precedent for comparing predicted multistep transitions with independently
estimated transitions across several lag times (Prinz et al., 2011).
4.8.3
Memory and unresolved initial conditions can limit trajectory prediction
Memory-aware projection retains the consequences of that failure. The complete finite elimination separates instan-
taneous coarse evolution, a convolution over earlier resolved states and forcing from the initially unresolved state.
Mori’s generalized Langevin formulation and the projection analyses of Zwanzig and Chorin and colleagues give distinct
statistical-mechanical foundations for retaining those terms (Mori, 1965) (Zwanzig, 1961) (Chorin et al., 2000). The
unresolved residual is signed and is not a separately normalized hidden population. Initializing with the conditional lift
removes the forcing for that preparation; it need not remove memory. Conversely, a vanishing memory kernel need not
remove forcing for an off-lift initial law. The relevant prediction must therefore specify the reduction and how unresolved
coordinates were initialized.
The time-domain Volterra formulation and the corresponding resolvent supply complementary consistency targets.
Quadrature of the complete projected evolution can be compared with the aggregated matrix-exponential solution;
the resolvent can be checked through its finite elimination at admissible Laplace arguments. These diagnose different
errors from a stationary residual or the norm of a memory kernel. A nonzero kernel by itself is not an estimate of
predictive error: its convolution, the unresolved initial state and the observable all matter. Omitting memory or forcing
defines a further approximation whose effect must be evaluated over the intended perturbation and time range.
The composed-lag result localizes which discarded coordinates carry predictive information for a particular preparation
and lag. A population study could compare uninterrupted trajectories with matched preparations that reset within a
coarse bin while preserving the observed state, then repeat the comparison at a finer resolution. That comparison would
require measured fine compositions and distinct observation and event clocks. It would also require enough repeated
transitions to quantify uncertainty in the signed differences before interpreting component norms.
4.8.4
Thermodynamic and relative-entropy readings need more than a coarse census record
The thermodynamic meaning of a scale change introduces its own conditions. In Esposito’s reservoir model, suﬀiciently
rapid thermalization within mesostates recovers the microscopic thermodynamic structure at mesostate resolution; inter-
nal departures from that regime add terms to the entropy balance (Esposito, 2012). The present test uses probabilities
and event rates. Identifying physical entropy production or thermodynamic free energy would further require reservoir-
resolved transitions, their local detailed-balance relation and measured exchanges.
The relative-entropy budget gives a quantitative limit on what a coarse time series can establish. Even at a fixed fine
stationary law, growth in the observed divergence can be supplied by a decline within the bins. A census-level test should
therefore compare fine compositions at common count and track the terms over the same interval before interpreting the
121

## Page 123

rise as an external driving effect. Morimoto’s Markov-process result motivates the fine-level contraction, while Ge and
Qian separate relaxation from physical housekeeping terms in their master-equation thermodynamics (Morimoto, 1963)
(Ge and Qian, 2010). The present comparisons report information in nats. Identifying physical aﬀinities, environmental
fluxes and energy conventions would require independent measurements. For a fixed observation with shared evidence,
the same conditional decomposition instead quantifies the exact gap between fine and coarse variational objectives. Its
reference is the observation’s posterior conditional.
4.8.5
Event evidence and survival conditioning bound what a coarse record supports
The filtering comparison adds a test for whether an experimentally convenient readout remains informative after a census
reduction. Compare the joint distribution of the coarse state and observations across preparations with the same initial
coarse state. A forecast failure requires a richer biological state or explicit memory. An observation failure calls for
measuring how the assay depends on composition within each bin. Equal observation scores in the cancellation control
leave the inferred state unresolved. Paired readouts of state and observation, or independently calibrated emissions, can
distinguish those cases (White et al., 2000).
Absorption changes the observables required of a reduced dynamics. A block of living states can preserve the movement
of particles that survived the current step while masking differences in which preparations survive. In the heterogeneous
finite counterexample, the projected living law shows this failure before the survivor composition differs. A longitudinal
study combining the at-risk denominator, confirmed losses and the retained state of the survivors would test the terms
of the survival budget. Missed detections or administrative censoring would need a separate observation model. Darroch
and Seneta characterize conditional stationarity in finite absorbing chains (Darroch and Seneta, 1965). Champagnat
and Villemonais separate quasi-stationary limits from the process obtained by conditioning for indefinitely long survival
under further hypotheses (Champagnat and Villemonais, 2016).
The finite reduction tests here and the ecological
first-exit controls use declared deadlines and do not infer either limit.
Prediction at a selected lag also requires an explicit implementation of the reduced dynamics. Reading the fine model
once after that lag can preserve a coarse law even when repeated single-step reconstruction loses hidden phase information.
The cycle control separates these cases while retaining the same survival evidence. A measured comparison would fit or
derive the single-step coarse dynamics on the declared clock and test their composition over held-out lags. Agreement
of a separately constructed longer-lag predictor cannot establish that composition.
Friston and colleagues use reduction to retain slow path descriptors, then group them using their dynamical interactions
(Friston et al., 2023). Their variational fitness lemma presupposes a correspondence of genotype and phenotypic-path
likelihoods at evolutionary steady state. Our finite concordance asks which candidate census bins preserve explicit
transitions, competing demographic events and the likelihood of a given record. Where the joint model closes, optimized
free energy for a supported record is unchanged. A reduction can also preserve a record’s evidence while changing the
latent interpretation of that record. Testing the predictions helps assess proposed links between scales before using
a survivor-only objective to draw a biological conclusion. Demonstrating a particular partition or the source paper’s
genotype-to-path likelihood correspondence would require measurements of the physical coupling and transmission.
4.8.6
Prospective tests of predictive closure
Local response remains a complementary diagnostic. For a smooth dynamical model, the Jacobian describes perturba-
tions around the stated operating point:̇
x = f(x, u),
f(x∗, u∗) = 0,
Jloc = 𝐷xf(x∗, u∗),
Bin = 𝐷uf(x∗, u∗),
𝑑𝛿x
𝑑𝑡
= Jloc𝛿x + Bin𝛿u + 𝑂((‖𝛿x‖ + ‖𝛿u‖)2) .
(73)
Conserved totals and simplex constraints restrict the relevant tangent space, and a changing reference trajectory makes
the coeﬀicients time dependent. This local approximation does not establish global attraction or eliminate memory.
Classical matrix-game dynamics provide another comparison (Taylor and Jonker, 1978): the authored cycling example
retains circulation, so a shared population carrier does not entail relaxation toward a common potential. The reduction
should preserve whichever dynamical structure the biological prediction requires.
122

## Page 124

A measured application could prepare populations on the same side of a threshold at different distances from it, with
matched initial coarse abundance class and a shared event clock. A difference in their early threshold-crossing rates would
expose unresolved initial composition. Measurements at later horizons and across repeated perturbations could then test
whether a second abundance coordinate, a persistent resource or a memory representation improves held-out prediction.
When fine states are latent, a complementary approach groups observed histories that imply the same conditional law for
future observations (Shalizi and Crutchfield, 2001). A finite-history approximation could be compared with abundance
bins on held-out trajectories under a fixed observation protocol. A proposed particular partition would additionally
need evidence about which states influence one another and which interfaces mediate those influences. This separates
a tested predictive scale from a proposed biological individuation and makes the components open to intervention.
4.8.7
Observer calibration constrains the forecasts a reduction can support
A fitted reduced model can match an observable law for distinct reasons that require different validation. Within a
supplied process, a state quotient preserves joint dynamics and observation statistics when the marked kernel satisfies
Equation (51). Across alternative processes, the same observable law can result from different latent mixtures and
conditional detection kernels.
Equality of the latter kind is a property of the chosen preparation and observation
design. An autonomous state quotient, a physical Markov blanket and the source paper’s genotype-to-path likelihood
correspondence each require additional evidence (Friston et al., 2023). Applying a deterministic report map to identical
observed laws leaves the reduced laws identical. This is why reduced predictive agreement by itself cannot certify the
interpretation of an unobserved fate.
To improve calibration, record which reads were attempted and match their reports by cohort within a time window
short enough to justify a fixed biological state. Independent scorers who cannot see one another’s reports eliminate
direct information sharing. Shared image quality, response thresholds, or residual biological variation can still make
the observers miss the same cases (Nichols et al., 2000) (Link, 2004). A subset with independently adjudicated states
can assess cause specificity and residual dependence. Sampling across the proposed coarse bins and retaining confirmed
fates at a later census can test whether the calibrated observation law transfers to a new preparation and whether the
retained forecast survives reduction. When adjudication is unavailable, an independent estimate of combined exits can
still narrow the feasible cause allocation. Its sharp interval carries the identifying assumptions into the forecast (Aleshin-
Guendel et al., 2024) (Sun et al., 2023). With false positives, an alternative calibration uses 2 populations of differing
prevalence under common test characteristics and conditional independence (Hui and Walter, 1980). That design adds
assumptions and data beyond the single-population, perfectly specific design here. Occupancy studies likewise combine
uncertain detections with a subset of reliably classified observations (Miller et al., 2011), and an analogous validation
sample could estimate false loss or fixation calls separately from misses by every observer.
4.9
Ecological inheritance and population change through shared resources
4.9.1
Resource feedback limits closure on the census alone
Ecological inheritance retains a part of the environment through which earlier organisms influence later selection. Laland
and colleagues analyzed a 2-locus model of diploid individuals in which niche construction acts together with independent
resource renewal and depletion, and found that it can fix otherwise deleterious alleles, support unexpected stable
polymorphisms and eliminate polymorphisms that would otherwise be stable (Laland et al., 1999). The shared-resource
construction makes the same kind of mechanism explicit alongside inherited controller types, with a persistent resource,
but it has no diploid genotypes or recombination and so does not reproduce those allele-level results. A proof-of-principle
active-inference simulation of foraging found that the joint agent–environment system settles on different attracting
sets depending on the relative inertia of environment and agent (Bruineberg et al., 2018). Its abstract describes no
reproduction or transmission across generations, which the present construction adds. Variational accounts describe
organism–niche coupling in terms of free energy (Constant et al., 2018) (Ramstead et al., 2019), while the present model
supplies finite transitions that can be checked against a counterexample. Actions affect a resource that persists between
generations, and the resource and individual actions enter a separately declared offspring map.
Parental sampling
remains individual reproduction. Action-independent-world and neutral-reproduction controls distinguish environmental
coupling from differential reproductive weighting within the supplied process.
A feedback test must measure how
phenotypic composition modifies the environment and how the modified environment changes subsequent selection (Post
and Palkovacs, 2009). The resource intervention and the parental-sampling intervention address the arrows separately.
123

## Page 125

The model transmits a parent-specific type through descent and a common resource through environmental persistence,
which connects it to theory that treats genetic and nongenetic inheritance together (Day and Bonduriansky, 2011).
Active inference adds private observations, recognition and policy-dependent actions to that ecological state. The exe-
cuted memory-reset model closes on its declared resource and type-count carrier because organism slots are exchangeable
under the stated construction and priors reset at lifetime boundaries. Continuing private memory or persistent indi-
vidual heterogeneity would require a richer state. Equation (56) supplies a broader possible joint kernel, with local
action randomizations conditionally independent given the augmented state and cues. Correlated observations can be
represented in the cue law; coordinated action or shared randomness requires the corresponding additional structure.
The analytical generalization is the placement of perception, action, environmental persistence and inheritance in a
single process with recoverable components. It makes clear which feedback is lost when the resource is removed from
a population-only description. It also separates predictive aggregation from evolutionary individuality. Recursive Price
partitions account for change within a declared grouping (Price, 1972a), while Hamilton supplies genetic and interaction
conditions for social reproductive effects (Hamilton, 1964). A between-group covariance, partner-mediated resource
effect or useful collective predictor does not by itself establish group reproduction. Work on individual and emergent
group generative models motivates a separate predictive comparison (Waade et al., 2025).
4.9.2
Tests that separate ecological and inherited effects
Common-garden mesocosms with Trinidadian guppies provide a measured example of the organism-to-environment
link. Bassar and colleagues varied source phenotype and density and measured differences in ecosystem properties,
including algal stocks and nutrient flux (Bassar et al., 2010). In a stickleback experiment with 2 stages, Matthews
and colleagues found that lake and stream adults changed mesocosm conditions differently and that adult-conditioned
environments affected later juvenile survival and growth (Matthews et al., 2016). A crossed extension could randomize
juvenile type across replicate conditioned resources while holding starting density constant. A resource-reset arm before
introduction would test how much carryover depends on the measured environmental state. Following the juveniles
through reproduction would supply a further check on the offspring map.
An eco-evolutionary decomposition also has to allow nonheritable phenotypic change and a direct resource effect on the
ecological outcome (Ellner et al., 2011). A crossed common-environment experiment with known inheritance, treatment-
specific resource measurements and repeated offspring censuses can supply these contrasts. A multispecies yield com-
parison would additionally require a community response, species-specific baselines and a reference mixture (Loreau and
Hector, 2001). Those choices distinguish competition and complementarity in community performance from reproductive
selection of a transmitted type.
Walsh and colleagues separated 2 mechanisms by rearing Daphnia ambigua clones from different lake types in a common
environment and measuring mesocosm population growth and grazing in a separate equal-density assay. Clones from
lakes with anadromous alewives grew faster in the mesocosms, where algae declined faster. The grazing assay detected
no difference among lake types, and net primary production differences were no longer statistically detectable at later
sampling dates (Walsh et al., 2012).
The corresponding test here would track resource and consumer trajectories
alongside per-individual resource use, then assess whether a resource effect persists to the next reproductive census.
Biological tests could manipulate resource renewal, depletion, cue availability or partner replacement while measuring
the environmental state across reproductive censuses. Retaining parental composition while changing inherited environ-
mental conditions would help distinguish ecological from genetic transmission. A stronger model could add continuing
memory, density regulation, spatial structure or cultural transmission, with the observation and inheritance rules stated
for each addition. Finite-memory approximations would need reachable-state bounds; continuous-state versions would
need measurable-state kernels. These are concrete extensions of an executed finite mechanism, with causal and predictive
consequences that can be investigated independently.
4.9.3
Tests of competing exits and rare-type invasion
The observation protocol is part of that empirical comparison. A cohort that remains mixed at the last observed census
contributes an at-risk denominator and evidence for continued mixing through that limit. Its later cause is unobserved.
Classical survival inference requires assumptions about observation termination, and the original product-limit analysis
explicitly scrutinizes independence between potential follow-up termination and the biological event time (Kaplan and
Meier, 1958). A multistate analysis also retains which transition occurred and how many units were under observation
124

## Page 126

(Aalen and Johansen, 1978).
The present known-law records specify a reproducible observation design.
Biological
estimation would additionally need justified detection and follow-up rules, and comparisons of cause-specific cumulative
incidence would retain the biological exits.
A schedule of repeat encounters supplies a classical route to separating these effects. MacKenzie and colleagues used
repeated wetland visits to infer occupancy in the presence of imperfect detection (MacKenzie et al., 2002). In the
southern elephant seal case, Desprez and colleagues retained histories that included uncertain breeding status in a
multievent model. Their flexible age-and-time recruitment law still had unidentifiable parameters, so they estimated an
age-dependent recruitment law (Desprez et al., 2013). Retaining ambiguous observations can improve an analysis while
leaving substantial constraints on what it can identify. For the present correspondence, a measured comparison would
retain assay effort and all planned censuses, calibrate detection by cause on a subset with independently confirmed fates,
and compare held-out event predictions across biological preparations at the same clock. A missed label then enters the
likelihood with its assessed probability, and a genuine end to follow-up limits the interval over which the record supplies
evidence.
An invasion test poses a different evolutionary question. It measures growth of a rare focal type in an environment
maintained by a resident, as in invasion-based definitions of fitness (Metz et al., 1992). For a resident at equilibrium
and a time-homogeneous nonnegative mutant projection with positive spectral radius, the invasion criterion is the sign
of the log spectral radius when the introduced mutant can reach a dominant growth class. An empirical test would
introduce a rare focal type after the resident environment has stabilized, repeat with resident and focal types exchanged,
and measure early per-capita growth before the focal type alters the environment. The current mixed-cohort contrasts
estimate changes in resource occupancy and inherited composition under the specified fixed census. Estimating invasion
fitness would require the resident-conditioned growth process.
4.10
Classical stochastic channels, operator embeddings, and measurement order
4.10.1
Classical recovery on the diagonal coexists with order dependence under measurement
The operator construction enlarges a representation while retaining an exact classical case. Equation (59) embeds the
authored stochastic channel through an explicit Kraus map: diagonal states reproduce its classical predictions and off-
diagonal entries are removed. This is a finite channel correspondence, distinct from deriving physical decoherence or a
small-Planck-constant limit in living matter. Lindblad’s dynamical-semigroup setting has its own hypotheses (Lindblad,
1976); the present embedding does not identify a molecular generator.
The separate sequential-measurement protocol in Equation (60) shows how a noncommuting update can add operational
structure. The joint tables retain the same outcome coordinates, so their comparison concerns protocol order. The
prepared probe state and instruments are specified independently of the GNN prior. Order effects can discriminate
an order-invariant response model, while classical memory or measurement disturbance can also produce them. The
question-order study supplies a concrete effective-probability comparator without identifying a physically quantum
brain (Wang et al., 2014). A biological application would need competing process models and interventions capable of
distinguishing their predictions.
4.10.2
Physical substrate claims and computational claims need separate evidence
Generalized probabilistic theories broaden the candidate state spaces and composition rules (Barrett, 2007). Their
value here is methodological: they make the retained classical restriction and any added operational assumptions
explicit. Physical quantum biology instead asks whether measured molecular preparation, dynamics and readout require
a quantum description. The isolated cryptochrome experiment reports magnetic sensitivity and mutation-dependent
radical-pair contributions (Xu et al., 2021). Connecting such photochemistry to navigation, cognition or evolutionary
change would require additional measurements linking that subsystem to organismal behavior and descendants.
Computational and technological extensions pose further distinct questions, which the extended synthesis supplement
keeps apart from representational recovery and molecular physics. The current operator witness uses ordinary numerical
calculation.
125

## Page 127

5
Conclusions and priorities for testing biological mechanisms
The central contribution is an analytical concordance that preserves established quantitative-biological relationships
while making inference, action, inheritance, and environmental feedback explicit. Normalized selection recovers condi-
tioning under a specified likelihood identification; Price accounting separates selection from transmission; inherited-trait
predictions require an inheritance model; and coarse descriptions recover the retained dynamics only under stated clo-
sure conditions. These connections identify classical recovery regimes and the additional structure needed for more
expressive FEP and active-inference models.
The extension is cumulative. Classical nonlinear and stochastic biology remains the quantitative foundation. Generative
models add explicit latent states, observation processes, beliefs and action policies; reproductive and transmission
kernels connect those mechanisms to descendants; augmented organism-resource states support interacting-agent and
ecological descriptions. The diagonal operator construction supplies a further exact representational recovery, while
noncommuting protocols mark a different model class. Each step earns its interpretation through its stated assumptions
and discriminating predictions.
The synthetic examples connect inferred states and actions to observables, including offspring counts, fixation probabil-
ities, and resource states. Exact finite laws benchmark the sampling results, and held-out sequences test the declared
observation models.
Where an aggregate prediction fails, disagreements help identify the missing state or memory.
Machine-checked proofs establish selected identities under the stated mathematical assumptions.
Empirical fitting is the next model-specific application of that interface. It requires observed carriers, an observation
model, identifiable parameters, training/test separation, and reproductive or intervention outcomes that can contradict
the proposed mechanism. The only measured data are public mouse patch-foraging records (Webb et al., 2025a) from
Webb and colleagues (Webb et al., 2025b), used for a behavioral comparison of descriptive leaving rules on held-out
decisions. That comparison does not show that animals compute any rule’s quantities and does not test inheritance,
reproduction or fitness, and no dataset linking behavior to reproductive outcomes is fitted here. Polycomputing and
quantum or generalized-probability extensions enlarge the research horizon when they specify additional readouts, com-
position laws, or physical mechanisms that can be tested.
In this early stage, analytical recoverability and executable examples provide a foundation for biological discovery. The
synthesis advances from a set of related classical equations toward models that can explicitly connect inference, devel-
opment, reproduction, and ecosystems, while retaining the quantitative controls needed to determine which proposed
generalizations explain living systems.
Author contributions
Daniel Ari Friedman: Conceptualization, methodology, software, formal analysis, visualization, and writing
Funding
This work received no funding.
Competing interests
The author declares no competing interests.
Code and data availability
The monograph, the code that generates every reported value, figure and table, the configuration, the derived empirical
patch table and the Lean target are archived together at Zenodo under DOI 10.5281/zenodo.24522522, version 0.1.0
(Friedman, 2026a). The source repository is https://github.com/ActiveInferenceInstitute/FEP_Evolution. The raw
mouse foraging records are openly licensed and archived by their authors (Webb et al., 2025a); the derivation script,
checksums of the source archives and the exclusion counts accompany the derived table. All other data are generated
by the archived code from stated seeds.
126

## Page 128

Acknowledgments
The author thanks the community and the Active Inference Institute, and many researchers, especially Karl Friston,
Chris Fields, John Campbell and Alexandra Mikhailova.
References
The source registry records the evidence available for each citation: inspected original text, inspected abstract and
metadata, or metadata alone. Historical records with restricted access establish bibliographic provenance; substantive
uses follow the qualified claim scope.
Odd O. Aalen and Søren Johansen. An Empirical Transition Matrix for Non-homogeneous Markov Chains Based on
Censored Observations. Scandinavian Journal of Statistics, 5(3):141–150, 1978. URL https://www.jstor.org/st
able/4615704.
Clare I. Abreu, Shaili Mathur, and Dmitri A. Petrov. Environmental memory alters the fitness effects of adaptive
mutations in fluctuating environments. Nature Ecology & Evolution, 8(9):1760–1775, 2024. https://doi.org/10
.1038/s41559-024-02475-9.
Murat Acar, Jerome T. Mettetal, and Alexander van Oudenaarden.
Stochastic switching as a survival strategy in
fluctuating environments. Nature Genetics, 40(4):471–475, 2008. https://doi.org/10.1038/ng.110.
Active Inference Institute. Active Inference Ontology. Software, GitHub and Zenodo, 2023. URL https://doi.org/10.5
281/zenodo.7972289. Content release v5; current structured-source revision recorded in the concordance.
Miguel Aguilera, Beren Millidge, Alexander Tschantz, and Christopher L. Buckley. How particular is the physics of the
free energy principle? Physics of Life Reviews, 40:24–50, 2022. https://doi.org/10.1016/j.plrev.2021.11.001.
Constantin Ahlmann-Eltze, Wolfgang Huber, and Simon Anders. Deep-learning-based gene perturbation effect pre-
diction does not yet outperform simple linear baselines.
Nature Methods, 22(8):1657–1661, 2025.
https:
//doi.org/10.1038/s41592-025-02772-6.
Serge Aleshin-Guendel, Mauricio Sadinle, and Jon Wakefield. The central role of the identifying assumption in population
size estimation. Biometrics, 80(1):ujad028, 2024. https://doi.org/10.1093/biomtc/ujad028.
John Baez and Blake Pollard. Relative Entropy in Biological Systems. Entropy, 18(2):46, 2016. https://doi.org/10.339
0/e18020046.
Jonathan Barrett. Information processing in generalized probabilistic theories. Physical Review A, 75(3):032304, 2007.
https://doi.org/10.1103/PhysRevA.75.032304.
N. H. Barton and Michael Turelli.
Natural and Sexual Selection on Many Loci.
Genetics, 127(1):229–255, 1991.
https://doi.org/10.1093/genetics/127.1.229.
N.H. Barton and J.B. Coe. On the application of statistical physics to evolutionary biology. Journal of Theoretical
Biology, 259(2):317–324, 2009. https://doi.org/10.1016/j.jtbi.2009.03.019.
Ronald D. Bassar, Michael C. Marshall, Andrés López-Sepulcre, Eugenia Zandonà, Sonya K. Auer, Joseph Travis,
Catherine M. Pringle, Alexander S. Flecker, Steven A. Thomas, Douglas F. Fraser, and David N. Reznick. Local
adaptation in Trinidadian guppies alters ecosystem processes. Proceedings of the National Academy of Sciences,
107(8):3616–3621, 2010. https://doi.org/10.1073/pnas.0908023107.
Leonard E. Baum, Ted Petrie, George Soules, and Norman Weiss. A Maximization Technique Occurring in the Statistical
Analysis of Probabilistic Functions of Markov Chains. The Annals of Mathematical Statistics, 41(1):164–171,
1970. https://doi.org/10.1214/aoms/1177697196.
Hubertus J. E. Beaumont, Jenna Gallie, Christian Kost, Gayle C. Ferguson, and Paul B. Rainey. Experimental evolution
of bet hedging. Nature, 462(7269):90–93, 2009. https://doi.org/10.1038/nature08504.
Martin Biehl, Felix A. Pollock, and Ryota Kanai. A Technical Critique of Some Parts of the Free Energy Principle.
Entropy, 23(3):293, 2021. https://doi.org/10.3390/e23030293.
127

## Page 129

M. C. Bitter, S. Berardi, H. Oken, A. Huynh, Egor Lappo, P. Schmidt, and D. A. Petrov. Continuously fluctuating
selection reveals fine granularity of adaptation. Nature, 634(8033):389–396, 2024. https://doi.org/10.1038/s415
86-024-07834-x.
David Blackwell. Equivalent Comparisons of Experiments. The Annals of Mathematical Statistics, 24(2):265–272, 1953.
https://doi.org/10.1214/aoms/1177729032.
Zachary D. Blount, Jeffrey E. Barrick, Carla J. Davidson, and Richard E. Lenski. Genomic analysis of a key innovation
in an experimental Escherichia coli population. Nature, 489(7417):513–518, 2012. https://doi.org/10.1038/natu
re11514.
Jonathan P. Bollback, Thomas L. York, and Rasmus Nielsen. Estimation of 2Nes From Temporal Allele Frequency Data.
Genetics, 179(1):497–502, 2008. https://doi.org/10.1534/genetics.107.085019.
Joshua Bongard and Michael Levin. There’s Plenty of Room Right Here: Biological Systems as Evolved, Overloaded,
Multi-Scale Machines. Biomimetics, 8(1):110, 2023. https://doi.org/10.3390/biomimetics8010110.
Matthias Borgstede. Behavioral selection in structured populations. Theory in Biosciences, 143(2):97–105, 2024. https:
//doi.org/10.1007/s12064-024-00413-8.
Carlos A. Botero. The evolutionary consequences of behavioural plasticity. Nature Communications, 17:3880, 2026.
https://doi.org/10.1038/s41467-026-70632-8.
Serena Bradde and William Bialek. PCA meets RG. Journal of Statistical Physics, 167(3-4):462–475, 2017. https:
//doi.org/10.1007/s10955-017-1770-6.
Rachel B. Brem, John D. Storey, Jacqueline Whittle, and Leonid Kruglyak. Genetic Interactions Between Polymorphisms
That Affect Gene Expression in Yeast. Nature, 436(7051):701–703, 2005. https://doi.org/10.1038/nature03865.
Jelle Bruineberg, Erik Rietveld, Thomas Parr, Leendert van Maanen, and Karl J Friston. Free-energy minimization in
joint agent-environment systems: A niche construction perspective. Journal of Theoretical Biology, 455:161–178,
2018. https://doi.org/10.1016/j.jtbi.2018.07.002.
Jelle Bruineberg, Krzysztof Dołęga, Joe Dewhurst, and Manuel Baltieri. The Emperor’s New Markov Blankets. Behav-
ioral and Brain Sciences, 45:e183, 2022. https://doi.org/10.1017/S0140525X21002351.
Peter Buchholz. Exact and ordinary lumpability in finite Markov chains. Journal of Applied Probability, 31(1):59–75,
1994. https://doi.org/10.2307/3215235.
Vince Buffalo and Graham Coop. Estimating the genome-wide contribution of selection to temporal allele frequency
change. Proceedings of the National Academy of Sciences, 117(34):20672–20680, 2020. https://doi.org/10.1073/
pnas.1919039117.
John O. Campbell. Universal Darwinism As a Process of Bayesian Inference. Frontiers in Systems Neuroscience, 10:49,
2016. https://doi.org/10.3389/fnsys.2016.00049.
C. Cannings. The latent roots of certain Markov chains arising in genetics: A new approach, I. Haploid models. Advances
in Applied Probability, 6(2):260–290, 1974. https://doi.org/10.2307/1426293.
Nicolas Champagnat and Denis Villemonais. Exponential convergence to quasi-stationary distribution and Q-process.
Probability Theory and Related Fields, 164(1–2):243–283, 2016. https://doi.org/10.1007/s00440-014-0611-7.
Anne Charmantier, Robin H. McCleery, Lionel R. Cole, Chris Perrins, Loeske E. B. Kruuk, and Ben C. Sheldon.
Adaptive Phenotypic Plasticity in Response to Climate Change in a Wild Bird Population. Science, 320(5877):
800–803, 2008. https://doi.org/10.1126/science.1157174.
Eric L. Charnov. Optimal foraging, the marginal value theorem. Theoretical Population Biology, 9(2):129–136, 1976.
https://doi.org/10.1016/0040-5809(76)90040-X.
Alexandre J. Chorin, Ole H. Hald, and Raz Kupferman.
Optimal prediction and the Mori-Zwanzig representation
of irreversible processes.
Proceedings of the National Academy of Sciences, 97(7):2968–2973, 2000.
https:
//doi.org/10.1073/pnas.97.7.2968.
128

## Page 130

C. J. Clopper and E. S. Pearson.
The use of confidence or fiducial limits illustrated in the case of the binomial.
Biometrika, 26(4):404–413, 1934. https://doi.org/10.1093/biomet/26.4.404.
Dan Cohen. Optimizing reproduction in a randomly varying environment. Journal of Theoretical Biology, 12(1):119–129,
1966. https://doi.org/10.1016/0022-5193(66)90188-3.
Matteo Colombo and Cory Wright.
First principles in the life sciences: the free-energy principle, organicism, and
mechanism. Synthese, 198:3463–3488, 2021. https://doi.org/10.1007/s11229-018-01932-w.
Axel Constant, Maxwell J. D. Ramstead, Samuel P. L. Veissière, John O. Campbell, and Karl J. Friston. A variational
approach to niche construction. Journal of The Royal Society Interface, 15(141):20170685, 2018. https://doi.or
g/10.1098/rsif.2017.0685.
Tim Coulson and Shripad Tuljapurkar. The Dynamics of a Quantitative Trait in an Age-Structured Population Living
in a Variable Environment. The American Naturalist, 172(5):599–612, 2008. https://doi.org/10.1086/591693.
Márton Csillag, Hamza Giaffar, Eörs Szathmáry, Mauro Santos, and Dániel Czégel. From Bayes to Darwin: Evolutionary
search as an exaptation from sampling-based Bayesian inference. Journal of Theoretical Biology, 599:112032,
2025. https://doi.org/10.1016/j.jtbi.2024.112032.
I. Csiszár. I-Divergence Geometry of Probability Distributions and Minimization Problems. The Annals of Probability,
3(1):146–158, 1975. https://doi.org/10.1214/aop/1176996454.
Dániel Czégel, István Zachar, and Eörs Szathmáry. Multilevel selection as Bayesian inference, major transitions in
individuality as structure learning. Royal Society Open Science, 6(8):190202, 2019. https://doi.org/10.1098/rs
os.190202.
Dániel Czégel, Hamza Giaffar, Joshua B. Tenenbaum, and Eörs Szathmáry. Bayes and Darwin: How replicator popu-
lations implement Bayesian computations. BioEssays, 44(4):e2100255, 2022. https://doi.org/10.1002/bies.202
100255.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston. Active inference
on discrete state-spaces: A synthesis. Journal of Mathematical Psychology, 99:102447, 2020. https://doi.org/10
.1016/j.jmp.2020.102447.
J. N. Darroch and E. Seneta. On Quasi-Stationary Distributions in Absorbing Discrete-Time Finite Markov Chains.
Journal of Applied Probability, 2(1):88–100, 1965. https://doi.org/10.2307/3211876.
Troy Day and Russell Bonduriansky. A Unified Approach to the Evolutionary Consequences of Genetic and Nongenetic
Inheritance. The American Naturalist, 178(2):E18–E36, 2011. https://doi.org/10.1086/660911.
Marine Desprez, Clive R. McMahon, Mark A. Hindell, Robert Harcourt, and Olivier Gimenez. Known unknowns in an
imperfect world: incorporating uncertainty in recruitment estimates using multi-event capture–recapture models.
Ecology and Evolution, 3(14):4658–4668, 2013. https://doi.org/10.1002/ece3.846.
B. Diaz Pauli, E. D. Mach, H. Savolainen, A. C. Utne-Palm, V. Bartuseviciute, D. Reznick, and M. Heino. Fast Phe-
notypic and Genetic Changes in Life History and Mortality of Experimental Populations of Guppies (Poecilia
reticulata) Exposed to Size-Dependent Harvest in a Decade-Long Selection Experiment. Evolutionary Applica-
tions, 19(5):e70253, 2026. https://doi.org/10.1111/eva.70253.
Matina C. Donaldson-Matasci, Carl T. Bergstrom, and Michael Lachmann. The fitness value of information. Oikos, 119
(2):219–230, 2010. https://doi.org/10.1111/j.1600-0706.2009.17781.x.
Joseph L. Doob. Conditional Brownian motion and the boundary limits of harmonic functions. Bulletin de la Société
Mathématique de France, 85:431–458, 1957. https://doi.org/10.24033/bsmf.1494.
Lina Eckert, Maria Sol Vidal-Saez, Ziyuan Zhao, Jordi Garcia-Ojalvo, Rosa Martinez-Corral, and Jeremy Gunawardena.
Biochemically plausible models of habituation for single-cell learning. Current Biology, 34(24):5646–5658.e3,
2024. https://doi.org/10.1016/j.cub.2024.10.041.
B. Efron.
Bootstrap Methods: Another Look at the Jackknife.
The Annals of Statistics, 7(1):1–26, 1979.
https:
//doi.org/10.1214/aos/1176344552.
129

## Page 131

Bjarki Eldon and John Wakeley. Coalescent processes when the distribution of offspring number among individuals is
highly skewed. Genetics, 172(4):2621–2633, 2006. https://doi.org/10.1534/genetics.105.052175.
Stephen P. Ellner, Monica A. Geber, and Nelson G. Hairston, Jr.
Does rapid evolution matter?
Measuring the
rate of contemporary evolution and its impacts on ecological dynamics. Ecology Letters, 14(6):603–614, 2011.
https://doi.org/10.1111/j.1461-0248.2011.01616.x.
Michael B. Elowitz, Arnold J. Levine, Eric D. Siggia, and Peter S. Swain. Stochastic Gene Expression in a Single Cell.
Science, 297(5584):1183–1186, 2002. https://doi.org/10.1126/science.1070919.
Steinar Engen, Russell Lande, and Bernt-Erik Sæther.
Reproductive Value and Fluctuating Selection in an Age-
Structured Population. Genetics, 183(2):629–637, 2009. https://doi.org/10.1534/genetics.109.105841.
Jeremy L. England. Statistical physics of self-replication. The Journal of Chemical Physics, 139(12):121923, 2013.
https://doi.org/10.1063/1.4818538.
Pep Español. Embedding memory in coarse-grained Hamiltonian systems. Physical Review Research, 8(3):033133, 2026.
https://doi.org/10.1103/dlzj-gtx3.
Massimiliano Esposito.
Stochastic thermodynamics under coarse graining.
Physical Review E, 85(4):041125, 2012.
https://doi.org/10.1103/PhysRevE.85.041125.
J. R. Etterson and R. G. Shaw. Constraint to adaptive evolution in response to global warming. Science, 294(5540):
151–154, 2001. https://doi.org/10.1126/science.1063656.
Raya Faigenbaum-Romm, Noam Yedidi, Orit Gefen, Naama Katsowich-Nagar, Lior Aroeti, Irine Ronin, Maskit Bar-
Meir, Ilan Rosenshine, and Nathalie Q. Balaban.
Uncovering phenotypic inheritance from single cells with
Microcolony-seq. Cell, 188(19):5313–5331.e18, 2025. https://doi.org/10.1016/j.cell.2025.08.001.
Chris Fields. Embodied Cognition, the Free Energy Principle, and the Unity of Science. Mind and Matter, 24(2):
129–156, 2026. https://doi.org/10.53765/mm2026.129.
Chris Fields, Adam Goldstein, and Lars Sandved-Smith. Making the Thermodynamic Cost of Active Inference Explicit.
Entropy, 26(8):622, 2024. https://doi.org/10.3390/e26080622.
Stephen E. Fienberg. The multiple recapture census for closed populations and incomplete 2^k contingency tables.
Biometrika, 59(3):591–603, 1972. https://doi.org/10.1093/biomet/59.3.591.
R. A. Fisher. On the mathematical foundations of theoretical statistics. Philosophical Transactions of the Royal Society
of London. Series A, Containing Papers of a Mathematical or Physical Character, 222(594–604):309–368, 1922.
https://doi.org/10.1098/rsta.1922.0009.
Ronald Aylmer Fisher. The Correlation Between Relatives on the Supposition of Mendelian Inheritance. Transactions
of the Royal Society of Edinburgh, 52(2):399–433, 1918. https://doi.org/10.1017/S0080456800012163.
Ronald Aylmer Fisher.
The Genetical Theory of Natural Selection.
Clarendon Press, Oxford, 1930.
URL https:
//archive.org/details/geneticaltheoryo00fishuoft. Chapter II, The fundamental theorem of natural selection.
Rita Fortuna, Paul Acker, Cassandra R. Ugland, Sarah J. Burthe, Carrie Gunn, Michael P. Harris, Josie H. Hewitt,
Timothy I. Morley, Mark A. Newell, Robert L. Swann, Erin A. Taylor, Sarah Wanless, Francis Daunt, and
Jane M. Reid. Temporal dynamics of selection on early-life phenotypic plasticity in seasonal migration versus
residence. Proceedings of the Royal Society B: Biological Sciences, 293(2064):20251063, 2026. https://doi.org/
10.1098/rspb.2025.1063.
Steven A. Frank. Natural selection maximizes Fisher information. Journal of Evolutionary Biology, 22(2):231–244, 2009.
https://doi.org/10.1111/j.1420-9101.2008.01647.x.
Steven A. Frank. Natural selection. V. How to read the fundamental equations of evolutionary change in terms of
information theory. Journal of Evolutionary Biology, 25(12):2377–2396, 2012. https://doi.org/10.1111/jeb.12010.
Steven J. Franks, Sheina Sim, and Arthur E. Weis. Rapid evolution of flowering time by an annual plant in response
to a climate fluctuation.
Proceedings of the National Academy of Sciences, 104(4):1278–1282, 2007.
https:
//doi.org/10.1073/pnas.0608379104.
130

## Page 132

Daniel Ari Friedman. Recovering Classical Evolutionary Ecology from Generative Models: Selection, Drift, and Coarse-
Graining under Active Inference. Monograph and source archive, Zenodo, 2026a. https://doi.org/10.5281/zeno
do.24522522. Version 0.1.0.
Daniel Ari Friedman. fep_formal: Towards Lean 4 Formalization of the Free Energy Principle. Software, GitHub and
Zenodo, 2026b. URL https://doi.org/10.5281/zenodo.23631895. Software release v2.1.0; current default-branch
source 688354fe061a670f7f53b87804d0de2eb6c5859a.
Daniel Ari Friedman. Generalized_Notation_Notation (GNN). Software, GitHub and Zenodo, 2026c. URL https:
//doi.org/10.5281/zenodo.24167564. Commit a8ab38787d4e87797eb4bea107721a9d3e21747b; version 5.1.0.
Karl Friston. The free-energy principle: a unified brain theory?
Nature Reviews Neuroscience, 11(2):127–138, 2010.
https://doi.org/10.1038/nrn2787.
Karl Friston. Life as we know it. Journal of the Royal Society Interface, 10(86):20130475, 2013. https://doi.org/10.109
8/rsif.2013.0475.
Karl Friston, Francesco Rigoli, Dimitri Ognibene, Christoph Mathys, Thomas Fitzgerald, and Giovanni Pezzulo. Active
inference and epistemic value. Cognitive Neuroscience, 6(4):187–214, 2015. https://doi.org/10.1080/17588928.2
015.1020053.
Karl Friston, Thomas FitzGerald, Francesco Rigoli, Philipp Schwartenbeck, and Giovanni Pezzulo. Active Inference: A
Process Theory. Neural Computation, 29(1):1–49, 2017. https://doi.org/10.1162/neco_a_00912.
Karl Friston, Thomas Parr, and Peter Zeidman. Bayesian model reduction. arXiv, 2018. URL https://doi.org/10.485
50/arXiv.1805.07092. 1805.07092 [preprint].
Karl Friston, Daniel A. Friedman, Axel Constant, V. Bleu Knight, Chris Fields, Thomas Parr, and John O. Campbell.
A Variational Synthesis of Evolutionary and Developmental Dynamics. Entropy, 25(7):964, 2023. https://doi.
org/10.3390/e25070964.
Karl Friston, Lancelot Da Costa, Alexander Tschantz, Conor Heins, Christopher L. Buckley, Tim Verbelen, and Thomas
Parr. Active inference and artificial reasoning. Nature Communications, 17(1):10125, 2026. https://doi.org/10
.1038/s41467-026-77209-5.
Karl J. Friston, Jean Daunizeau, and Stefan J. Kiebel. Reinforcement Learning or Active Inference? PLOS ONE, 4(7):
e6421, 2009. https://doi.org/10.1371/journal.pone.0006421.
Masami Fujiwara and Hal Caswell. Estimating Population Projection Matrices from Multi-Stage Mark–Recapture Data.
Ecology, 83(12):3257–3265, 2002. https://doi.org/10.1890/0012-9658(2002)083[3257:EPPMFM]2.0.CO;2.
Timothy S. Gardner, Charles R. Cantor, and James J. Collins. Construction of a genetic toggle switch in Escherichia
coli. Nature, 403(6767):339–342, 2000. https://doi.org/10.1038/35002131.
Hao Ge and Hong Qian.
Physical origins of entropy production, free energy dissipation, and their mathematical
representations. Physical Review E, 81(5):051133, 2010. https://doi.org/10.1103/PhysRevE.81.051133.
Arthur Genthon and David Lacoste. Fluctuation relations and fitness landscapes of growing cell populations. Scientific
Reports, 10:11889, 2020. https://doi.org/10.1038/s41598-020-68444-x.
Arthur Genthon, Takashi Nozoe, Luca Peliti, and David Lacoste. Cell Lineage Statistics with Incomplete Population
Trees. PRX Life, 1(1):013014, 2023. https://doi.org/10.1103/PRXLife.1.013014.
Daniel T. Gillespie. Exact stochastic simulation of coupled chemical reactions. The Journal of Physical Chemistry, 81
(25):2340–2361, 1977. https://doi.org/10.1021/j100540a008.
John H. Gillespie. Natural Selection for within-Generation Variance in Offspring Number. Genetics, 76(3):601–606,
1974. https://doi.org/10.1093/genetics/76.3.601.
Tilmann Gneiting and Adrian E. Raftery. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the
American Statistical Association, 102(477):359–378, 2007. https://doi.org/10.1198/016214506000001437.
Alan Grafen. Biological fitness and the Price Equation in class-structured populations. Journal of Theoretical Biology,
373:62–72, 2015. https://doi.org/10.1016/j.jtbi.2015.02.014.
131

## Page 133

Jarrod D. Hadfield, Alastair J. Wilson, Dany Garant, Ben C. Sheldon, and Loeske E. B. Kruuk. The Misuse of BLUP
in Ecology and Evolution. The American Naturalist, 175(1):116–125, 2010. https://doi.org/10.1086/648604.
J. B. S. Haldane. A Mathematical Theory of Natural and Artificial Selection, Part V: Selection and Mutation. Mathe-
matical Proceedings of the Cambridge Philosophical Society, 23(7):838–844, 1927. https://doi.org/10.1017/S030
5004100015644.
W. D. Hamilton.
The genetical evolution of social behaviour. I.
Journal of Theoretical Biology, 7(1):1–16, 1964.
https://doi.org/10.1016/0022-5193(64)90038-4.
Chang S. Han, Cristina Tuni, and Niels J. Dingemanse. Selection and genetic variation in age-related plasticity drive the
erosion of among-individual behavioural correlations in later life. Heredity, 2026. https://doi.org/10.1038/s41437-
026-00884-z. Advance online publication, 11 September 2026.
Thomas F. Hansen. On the definition and measurement of fitness in finite populations. Journal of Theoretical Biology,
419:36–43, 2017. https://doi.org/10.1016/j.jtbi.2016.12.024.
Marc Harper. The Replicator Equation as an Inference Dynamic. arXiv, 2010. URL https://doi.org/10.48550/arXiv.0
911.1763. 0911.1763v3 [preprint; first posted 2009].
Charles R. Harris, K. Jarrod Millman, Stéfan J. van der Walt, Ralf Gommers, Pauli Virtanen, David Cournapeau, Eric
Wieser, Julian Taylor, Sebastian Berg, Nathaniel J. Smith, Robert Kern, Matti Picus, Stephan Hoyer, Marten H.
van Kerkwijk, Matthew Brett, Allan Haldane, Jaime Fernández del Río, Mark Wiebe, Pearu Peterson, Pierre
Gérard-Marchant, Kevin Sheppard, Tyler Reddy, Warren Weckesser, Hameer Abbasi, Christoph Gohlke, and
Travis E. Oliphant. Array programming with NumPy. Nature, 585(7825):357–362, 2020. https://doi.org/10.103
8/s41586-020-2649-2.
Jonathan M. Henshaw, Michael B. Morrissey, and Adam G. Jones. Quantifying the causal pathways contributing to
natural selection. Evolution, 74(12):2560–2574, 2020. https://doi.org/10.1111/evo.14091.
John S. Heywood. An exact form of the breeder’s equation for the evolution of a quantitative trait under natural
selection. Evolution, 59(11):2287–2298, 2005. https://doi.org/10.1111/j.0014-3820.2005.tb00939.x.
Bastian Hilder and Upanshu Sharma. Quantitative Coarse-Graining of Markov Chains. SIAM Journal on Mathematical
Analysis, 56(1):913–954, 2024. https://doi.org/10.1137/22M1473996.
Wassily Hoeffding. Probability Inequalities for Sums of Bounded Random Variables. Journal of the American Statistical
Association, 58(301):13–30, 1963. https://doi.org/10.1080/01621459.1963.10500830.
C. S. Holling. Some Characteristics of Simple Types of Predation and Parasitism. The Canadian Entomologist, 91(7):
385–398, 1959. https://doi.org/10.4039/Ent91385-7.
F. Horn and R. Jackson. General mass action kinetics. Archive for Rational Mechanics and Analysis, 47:81–116, 1972.
https://doi.org/10.1007/BF00251225.
Michael Horodecki, Peter W. Shor, and Mary Beth Ruskai. Entanglement Breaking Channels. Reviews in Mathematical
Physics, 15(6):629–641, 2003. https://doi.org/10.1142/S0129055X03001709.
S. L. Hui and S. D. Walter. Estimating the Error Rates of Diagnostic Tests. Biometrics, 36(1):167–171, 1980. https:
//doi.org/10.2307/2530508.
John D. Hunter. Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering, 9(3):90–95, 2007.
https://doi.org/10.1109/mcse.2007.55.
Guido W. Imbens and Charles F. Manski. Confidence Intervals for Partially Identified Parameters. Econometrica, 72
(6):1845–1857, 2004. https://doi.org/10.1111/j.1468-0262.2004.00555.x.
Takuya Isomura, Kiyoshi Kotani, Yasuhiko Jimbo, and Karl J. Friston. Experimental validation of the free-energy
principle with in vitro neural networks. Nature Communications, 14(1):4547, 2023. https://doi.org/10.1038/s4
1467-023-40141-z.
Yoh Iwasa.
Free fitness that always increases in evolution.
Journal of Theoretical Biology, 135(3):265–281, 1988.
https://doi.org/10.1016/S0022-5193(88)80243-1.
132

## Page 134

E. T. Jaynes. Information Theory and Statistical Mechanics. Physical Review, 106(4):620–630, 1957. https://doi.org/
10.1103/PhysRev.106.620.
Henrik Kacser and James A. Burns. The Molecular Basis of Dominance. Genetics, 97(3–4):639–666, 1981. https:
//doi.org/10.1093/genetics/97.3-4.639.
Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra. Planning and acting in partially observable
stochastic domains. Artificial Intelligence, 101(1-2):99–134, 1998. https://doi.org/10.1016/S0004-3702(98)00023-
X.
Rudolf E. Kalman. A New Approach to Linear Filtering and Prediction Problems. Journal of Basic Engineering, 82(1):
35–45, 1960. https://doi.org/10.1115/1.3662552.
E. L. Kaplan and Paul Meier. Nonparametric Estimation from Incomplete Observations. Journal of the American
Statistical Association, 53(282):457–481, 1958. https://doi.org/10.1080/01621459.1958.10501452.
S. A. Kauffman. Metabolic stability and epigenesis in randomly constructed genetic nets. Journal of Theoretical Biology,
22(3):437–467, 1969. https://doi.org/10.1016/0022-5193(69)90015-0.
J. L. Kelly, Jr.
A New Interpretation of Information Rate.
Bell System Technical Journal, 35(4):917–926, 1956.
https://doi.org/10.1002/j.1538-7305.1956.tb03809.x.
John G. Kemeny and J. Laurie Snell. Finite Markov Chains. Springer, 1976. URL https://math.pku.edu.cn/teachers
/yaoy/Fall2011/Kemeny-Snell_Chapter6.3-4.pdf. Section 6.3, pp. 123–132.
Stefan J. Kiebel and Karl J. Friston. Free Energy and Dendritic Self-Organization. Frontiers in Systems Neuroscience,
5:80, 2011. https://doi.org/10.3389/fnsys.2011.00080.
Motoo Kimura. Solution of a Process of Random Genetic Drift with a Continuous Model. Proceedings of the National
Academy of Sciences of the United States of America, 41(3):144–150, 1955. https://doi.org/10.1073/pnas.41.3.
144.
Motoo Kimura.
On the Probability of Fixation of Mutant Genes in a Population.
Genetics, 47(6):713–719, 1962.
https://doi.org/10.1093/genetics/47.6.713.
Motoo Kimura and Tomoko Ohta. The Average Number of Generations until Fixation of a Mutant Gene in a Finite
Population. Genetics, 61(3):763–771, 1969. https://doi.org/10.1093/genetics/61.3.763.
J. F. C. Kingman. On the genealogy of large populations. Journal of Applied Probability, 19(A):27–43, 1982. https:
//doi.org/10.2307/3213548.
Hiroaki Kitano. Systems Biology: A Brief Overview. Science, 295(5560):1662–1664, 2002. https://doi.org/10.1126/scie
nce.1069492.
Maor Knafo, Elena Casacuberta, and Iñaki Ruiz-Trillo. Beyond Diffusion: Bayesian Learning Strategies in Single-Cell
Life. PRX Life, 4(2):023025, 2026. https://doi.org/10.1103/5p5z-t8qy.
Tetsuya J. Kobayashi and Yuki Sughiyama. Fluctuation Relations of Fitness and Information in Population Dynamics.
Physical Review Letters, 115(23):238102, 2015. https://doi.org/10.1103/PhysRevLett.115.238102.
Artemy Kolchinsky. Thermodynamic dissipation does not bound replicator growth and decay rates. The Journal of
Chemical Physics, 161(12):124101, 2024. https://doi.org/10.1063/5.0213466.
S. Kullback and R. A. Leibler. On Information and Suﬀiciency. The Annals of Mathematical Statistics, 22(1):79–86,
1951. https://doi.org/10.1214/aoms/1177729694.
Edo Kussell and Stanislas Leibler. Phenotypic Diversity, Population Growth, and Information in Fluctuating Environ-
ments. Science, 309(5743):2075–2078, 2005. https://doi.org/10.1126/science.1114383.
Kevin N. Laland, F. John Odling-Smee, and Marcus W. Feldman. Evolutionary consequences of niche construction and
their implications for ecology. Proceedings of the National Academy of Sciences of the United States of America,
96(18):10242–10247, 1999. https://doi.org/10.1073/pnas.96.18.10242.
133

## Page 135

Guillaume Lambert and Edo Kussell. Memory and Fitness Optimization of Bacteria under Fluctuating Environments.
PLOS Genetics, 10(9):e1004556, 2014. https://doi.org/10.1371/journal.pgen.1004556.
Russell Lande. Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain:Body Size Allometry. Evo-
lution, 33(1Part2):402–416, 1979. https://doi.org/10.1111/j.1558-5646.1979.tb04694.x.
Russell Lande. A Quantitative Genetic Theory of Life History Evolution. Ecology, 63(3):607–615, 1982. https://doi.or
g/10.2307/1936778.
Russell Lande and Stevan J. Arnold. The measurement of selection on correlated characters. Evolution, 37(6):1210–1226,
1983. https://doi.org/10.1111/j.1558-5646.1983.tb00236.x.
Jean-Dominique Lebreton, Kenneth P. Burnham, Jean Clobert, and David R. Anderson. Modeling Survival and Testing
Biological Hypotheses Using Marked Animals: A Unified Approach with Case Studies. Ecological Monographs,
62(1):67–118, 1992. https://doi.org/10.2307/2937171.
Edward D. Lee, Jessica C. Flack, and David C. Krakauer. Constructing stability: optimal learning in noisy ecological
niches. Proceedings of the Royal Society B: Biological Sciences, 291(2033):20241606, 2024. https://doi.org/10.1
098/rspb.2024.1606.
Richard E. Lenski, Michael R. Rose, Suzanne C. Simpson, and Scott C. Tadler. Long-Term Experimental Evolution
in Escherichia coli. I. Adaptation and Divergence During 2,000 Generations. The American Naturalist, 138(6):
1315–1341, 1991. https://doi.org/10.1086/285289.
P. H. Leslie. On the Use of Matrices in Certain Population Mathematics. Biometrika, 33(3):183–212, 1945. https:
//doi.org/10.1093/biomet/33.3.183.
Simon A. Levin. The problem of pattern and scale in ecology: The Robert H. MacArthur Award lecture. Ecology, 73
(6):1943–1967, 1992. https://doi.org/10.2307/1941447.
Richard Levins. Theory of Fitness in a Heterogeneous Environment. I. The Fitness Set and Adaptive Function. The
American Naturalist, 96(891):361–373, 1962. https://doi.org/10.1086/282245.
Richard Levins. The Strategy of Model Building in Population Biology. American Scientist, 54(4):421–431, 1966. URL
https://www.zoology.ubc.ca/let/pdfs/Levins1966.pdf.
R. C. Lewontin. The Units of Selection. Annual Review of Ecology and Systematics, 1:1–18, 1970. https://doi.org/10.1
146/annurev.es.01.110170.000245.
R. C. Lewontin and Ken-ichi Kojima. The Evolutionary Dynamics of Complex Polymorphisms. Evolution, 14(4):458–472,
1960. https://doi.org/10.1111/j.1558-5646.1960.tb03113.x.
Richard C. Lewontin and Dan Cohen. On population growth in a randomly varying environment. Proceedings of the
National Academy of Sciences, 62(4):1056–1060, 1969. https://doi.org/10.1073/pnas.62.4.1056.
Lanxiang Li, Yue You, Yunlin Fu, Wenyu Liao, Xueying Fan, Shihong Lu, Ye Cao, Bo Li, Wenle Ren, Jiaming Kong,
Shuangjia Zheng, Jizheng Chen, Xiaodong Liu, and Luyi Tian. A systematic comparison of single-cell perturba-
tion response prediction models. Science Advances, 12(37):eaed3414, 2026. https://doi.org/10.1126/sciadv.aed
3414.
Frederick C. Lincoln. Calculating Waterfowl Abundance on the Basis of Banding Returns. United States Department
of Agriculture Circular, 118:1–4, 1930. URL https://archive.org/download/calculatingwater118linc/calculating
water118linc.pdf.
G. Lindblad. On the generators of quantum dynamical semigroups. Communications in Mathematical Physics, 48:
119–130, 1976. https://doi.org/10.1007/BF01608499.
William A. Link. Individual heterogeneity and identifiability in capture–recapture models. Animal Biodiversity and
Conservation, 27(1):87–91, 2004. URL https://museucienciesjournals.cat/en/abc/issue/27-1-2004-abc/individu
al-heterogeneity-and-identifiability-in-capture-recapture-models.pdf.
Sébastien Lion and Sylvain Gandon. Evolution of class-structured populations in periodic environments. Evolution, 76
(8):1674–1688, 2022. https://doi.org/10.1111/evo.14522.
134

## Page 136

Emily K. Longman and Eric Sanford. An experimental test of eco-evolutionary dynamics on rocky shores. Ecology, 106
(1):e4505, 2025. https://doi.org/10.1002/ecy.4505.
Michel Loreau and Andy Hector. Partitioning selection and complementarity in biodiversity experiments. Nature, 412
(6842):72–76, 2001. https://doi.org/10.1038/35083573.
Mohammad Lotfollahi, Anna Klimovskaia Susmelj, Carlo De Donno, Leon Hetzel, Yuge Ji, Ignacio L. Ibarra, Sanjay R.
Srivatsan, Mohsen Naghipourfar, Riza M. Daza, Beth Martin, Jay Shendure, Jose L. McFaline-Figueroa, Pierre
Boyeau, F. Alexander Wolf, Nafissa Yakubova, Stephan Günnemann, Cole Trapnell, David Lopez-Paz, and
Fabian J. Theis. Predicting cellular responses to complex perturbations in high-throughput screens. Molecular
Systems Biology, 19(6):e11517, 2023. https://doi.org/10.15252/msb.202211517.
Hédia Maamar, Arjun Raj, and David Dubnau. Noise in Gene Expression Determines Cell Fate in Bacillus subtilis.
Science, 317(5837):526–529, 2007. https://doi.org/10.1126/science.1140818.
Darryl I. MacKenzie, James D. Nichols, Gideon B. Lachman, Sam Droege, J. Andrew Royle, and Catherine A. Langtimm.
Estimating Site Occupancy Rates When Detection Probabilities Are Less Than One. Ecology, 83(8):2248–2255,
2002. https://doi.org/10.1890/0012-9658(2002)083[2248:ESORWD]2.0.CO;2.
Blake Matthews, Thierry Aebischer, Karen E. Sullam, Bänz Lundsgaard-Hansen, and Ole Seehausen. Experimental
Evidence of an Eco-evolutionary Feedback during Adaptive Divergence. Current Biology, 26(4):483–489, 2016.
https://doi.org/10.1016/j.cub.2015.11.070.
Robert M. May. Will a Large Complex System be Stable? Nature, 238(5364):413–414, 1972. https://doi.org/10.1038/
238413a0.
Ryan Seamus McGee, Olivia Kosterlitz, Artem Kaznatcheev, Benjamin Kerr, and Carl T. Bergstrom. The eﬀiciency of
information gain by natural selection. Proceedings of the National Academy of Sciences, 123(44):e2611968123,
2026. https://doi.org/10.1073/pnas.2611968123.
J. Merilä, L. E. B. Kruuk, and B. C. Sheldon. Cryptic evolution in a wild bird population. Nature, 412(6842):76–79,
2001. https://doi.org/10.1038/35083580.
Leenoy Meshulam, Jeffrey L. Gauthier, Carlos D. Brody, David W. Tank, and William Bialek.
Coarse Graining,
Fixed Points, and Scaling in a Large Population of Neurons. Physical Review Letters, 123(17):178103, 2019.
https://doi.org/10.1103/PhysRevLett.123.178103.
J. A. J. Metz, R. M. Nisbet, and S. A. H. Geritz. How should we define ‘fitness’ for general ecological scenarios? Trends
in Ecology & Evolution, 7(6):198–202, 1992. https://doi.org/10.1016/0169-5347(92)90073-K.
Fabian Michel and Markus Siegle. Formal error bounds for the state space reduction of Markov chains. Performance
Evaluation, 167:102464, 2025. https://doi.org/10.1016/j.peva.2024.102464.
David A. Miller, James D. Nichols, Brett T. McClintock, Evan H. Campbell Grant, Larissa L. Bailey, and Linda A.
Weir. Improving occupancy estimation when two types of observational error occur: non-detection and species
misidentification. Ecology, 92(7):1422–1428, 2011. https://doi.org/10.1890/10-1396.1.
Beren Millidge, Alexander Tschantz, and Christopher L. Buckley. Whence the Expected Free Energy? Neural Compu-
tation, 33(2):447–482, 2021. https://doi.org/10.1162/neco_a_01354.
Amir Mitchell, Gal H. Romano, Bella Groisman, Avihu Yona, Erez Dekel, Martin Kupiec, Orna Dahan, and Yitzhak
Pilpel.
Adaptive prediction of environmental changes by microorganisms.
Nature, 460(7252):220–224, 2009.
https://doi.org/10.1038/nature08112.
P. A. P. Moran. Random processes in genetics. Mathematical Proceedings of the Cambridge Philosophical Society, 54
(1):60–71, 1958. https://doi.org/10.1017/S0305004100033193.
Hazime Mori. Transport, Collective Motion, and Brownian Motion. Progress of Theoretical Physics, 33(3):423–455,
1965. https://doi.org/10.1143/PTP.33.423.
Tetsuzo Morimoto. Markov Processes and the H-Theorem. Journal of the Physical Society of Japan, 18(3):328–331,
1963. https://doi.org/10.1143/JPSJ.18.328.
135

## Page 137

Tim P. Morris, Ian R. White, and Michael J. Crowther.
Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. https://doi.org/10.1002/sim.8086.
M. B. Morrissey, L. E. B. Kruuk, and A. J. Wilson. The danger of applying the breeder’s equation in observational studies
of natural populations. Journal of Evolutionary Biology, 23(11):2277–2288, 2010. https://doi.org/10.1111/j.1420-
9101.2010.02084.x.
Michael B. Morrissey, Darren J. Parker, Peter Korsten, Josephine M. Pemberton, Loeske E. B. Kruuk, and Alastair J.
Wilson. The prediction of adaptive evolution: empirical application of the secondary theorem of selection and
comparison to the breeder’s equation.
Evolution, 66(8):2399–2410, 2012.
https://doi.org/10.1111/j.1558-
5646.2012.01632.x.
Ville Mustonen and Michael Lässig. Fitness flux and ubiquity of adaptive evolution. Proceedings of the National Academy
of Sciences, 107(9):4248–4253, 2010. https://doi.org/10.1073/pnas.0907953107.
National Institute of Standards and Technology. Module-Lattice-Based Key-Encapsulation Mechanism Standard. Federal
Information Processing Standards Publication, 2024. https://doi.org/10.6028/NIST.FIPS.203. FIPS 203.
James D. Nichols, James E. Hines, John R. Sauer, Frederick W. Fallon, Jane E. Fallon, and Patricia J. Heglund. A
Double-Observer Approach for Estimating Detection Probability and Abundance from Point Counts. The Auk,
117(2):393–408, 2000. https://doi.org/10.1093/auk/117.2.393.
Takashi Nozoe, Edo Kussell, and Yuichi Wakamoto. Inferring fitness landscapes and selection on phenotypic states from
single-cell genealogical data. PLOS Genetics, 13(3):e1006653, 2017. https://doi.org/10.1371/journal.pgen.100
6653.
Wouter W. L. Nuijten, Mykola Lukashchuk, Thijs van de Laar, and Bert de Vries. What Type of Inference is Active
Inference?
Proceedings of the 42nd Conference on Uncertainty in Artificial Intelligence, 2026. URL https:
//proceedings.mlr.press/v337/nuijten26a.html. Proceedings of Machine Learning Research 337, 5003-5039.
Samir Okasha and Jun Otsuka. The Price equation and the causal analysis of evolutionary change. Philosophical
Transactions of the Royal Society B: Biological Sciences, 375(1797):20190365, 2020. https://doi.org/10.1098/rs
tb.2019.0365.
David L. Otis, Kenneth P. Burnham, Gary C. White, and David R. Anderson. Statistical Inference from Capture Data
on Closed Animal Populations. Wildlife Monographs, 62:3–135, 1978. URL https://sites.warnercnr.colostate.ed
u/gwhite/wp-content/uploads/sites/73/2017/05/section2.pdf.
Sahani Pathiraja and Philipp Wacker. Connections between sequential Bayesian inference and evolutionary dynamics.
Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences, 383(2298):
20240241, 2025. https://doi.org/10.1098/rsta.2024.0241.
Joseph Polchinski. Renormalization and effective lagrangians. Nuclear Physics B, 231(2):269–295, 1984. https://doi.or
g/10.1016/0550-3213(84)90287-6.
David M. Post and Eric P. Palkovacs. Eco-evolutionary feedbacks in community and ecosystem ecology: interactions
between the ecological theatre and the evolutionary play. Philosophical Transactions of the Royal Society B:
Biological Sciences, 364(1523):1629–1640, 2009. https://doi.org/10.1098/rstb.2009.0012.
E. O. Powell. Growth Rate and Generation Time of Bacteria, with Special Reference to Continuous Culture. Journal
of General Microbiology, 15(3):492–511, 1956. https://doi.org/10.1099/00221287-15-3-492.
Roger Pradel. Multievent: An Extension of Multistate Capture–Recapture Models to Uncertain States. Biometrics, 61
(2):442–447, 2005. https://doi.org/10.1111/j.1541-0420.2005.00318.x.
John Preskill. Quantum Computing in the NISQ era and beyond. Quantum, 2:79, 2018. https://doi.org/10.22331/q-
2018-08-06-79.
George R. Price. Selection and Covariance. Nature, 227(5257):520–521, 1970. https://doi.org/10.1038/227520a0.
George R. Price. Extension of covariance selection mathematics. Annals of Human Genetics, 35(4):485–490, 1972a.
https://doi.org/10.1111/j.1469-1809.1957.tb01874.x.
136

## Page 138

George R. Price. Fisher’s ‘fundamental theorem’ made clear. Annals of Human Genetics, 36(2):129–140, 1972b. https:
//doi.org/10.1111/j.1469-1809.1972.tb00764.x.
Jan-Hendrik Prinz, Hao Wu, Marco Sarich, Bettina Keller, Martin Senne, Martin Held, John D. Chodera, Christof
Schütte, and Frank Noé. Markov models of molecular kinetics: Generation and validation. The Journal of
Chemical Physics, 134(17):174105, 2011. https://doi.org/10.1063/1.3565032.
Maxwell J. D. Ramstead and Dalton A. R. Sakthivadivel. Some minimal notes on notation and minima: A comment
on ”How particular is the physics of the free energy principle?” by Aguilera, Millidge, Tschantz, and Buckley.
Physics of Life Reviews, 42:4–7, 2022. https://doi.org/10.1016/j.plrev.2022.05.005.
Maxwell J. D. Ramstead, Paul B. Badcock, and Karl J. Friston. Answering Schrödinger’s question: A free-energy
formulation. Physics of Life Reviews, 24:1–16, 2018. https://doi.org/10.1016/j.plrev.2017.09.001.
Maxwell J. D. Ramstead, Axel Constant, Paul B. Badcock, and Karl J. Friston. Variational ecology and the physics of
sentient systems. Physics of Life Reviews, 31:188–205, 2019. https://doi.org/10.1016/j.plrev.2018.12.002.
Maxwell J. D. Ramstead, Dalton A. R. Sakthivadivel, Conor Heins, Magnus Koudahl, Beren Millidge, Lancelot Da Costa,
Brennan Klein, and Karl J. Friston. On Bayesian mechanics: a physics of and by beliefs. Interface Focus, 13(3):
20220029, 2023. https://doi.org/10.1098/rsfs.2022.0029.
Juan Camilo Ramírez and James A. R. Marshall. Can natural selection encode Bayesian priors? Journal of Theoretical
Biology, 426:57–66, 2017. https://doi.org/10.1016/j.jtbi.2017.05.017.
Mark D. Rausher. The measurement of selection on quantitative traits: biases due to environmental covariances between
traits and fitness. Evolution, 46(3):616–626, 1992. https://doi.org/10.1111/j.1558-5646.1992.tb02070.x.
Sean H. Rice. A stochastic version of the Price equation reveals the interplay of deterministic and stochastic processes
in evolution. BMC Evolutionary Biology, 8:262, 2008. https://doi.org/10.1186/1471-2148-8-262.
Olivier Rivoire and Stanislas Leibler. The Value of Information for Populations in Varying Environments. Journal of
Statistical Physics, 142(6):1124–1166, 2011. https://doi.org/10.1007/s10955-011-0166-2.
Olivier Rivoire and Stanislas Leibler. A model for the generation and transmission of variations in evolution. Proceedings
of the National Academy of Sciences, 111(19):E1940–E1949, 2014. https://doi.org/10.1073/pnas.1323901111.
Alan Robertson. A mathematical model of the culling process in dairy cattle. Animal Production, 8(1):95–108, 1966.
https://doi.org/10.1017/S0003356100037752.
L. C. G. Rogers and J. W. Pitman. Markov Functions. The Annals of Probability, 9(4):573–582, 1981. https://doi.org/
10.1214/aop/1176994363.
Michael Scherer, Indranil Singh, Martina Maria Braun, Chelsea Szu-Tu, Pedro Sanchez Sanchez, Dominik Lindenhofer,
Niels Asger Jakobsen, Verena Körber, Michael Kardorff, Lena Nitsch, Pauline Kautz, Julia Rühle, Agostina
Bianchi, Luca Cozzuto, Robert Frömel, Sergi Beneyto-Calabuig, Caleb Lareau, Ansuman T. Satpathy, Renée
Beekman, Lars M. Steinmetz, Simon Raffel, Leif S. Ludwig, Paresh Vyas, Alejo Rodriguez-Fraticelli, and Lars
Velten. Clonal tracing with somatic epimutations reveals dynamics of blood ageing. Nature, 643(8071):478–487,
2025. https://doi.org/10.1038/s41586-025-09041-8.
Joshua G. Schraiber, Steven N. Evans, and Montgomery Slatkin. Bayesian Inference of Natural Selection from Allele
Frequency Time Series. Genetics, 203(1):493–511, 2016. https://doi.org/10.1534/genetics.116.187278.
Robert Schuetz, Nicola Zamboni, Mattia Zampieri, Matthias Heinemann, and Uwe Sauer. Multidimensional optimality
of microbial metabolism. Science, 336(6081):601–604, 2012. https://doi.org/10.1126/science.1216882.
Guy Sella and Aaron E. Hirsh. The application of statistical physics to evolutionary biology. Proceedings of the National
Academy of Sciences, 102(27):9541–9546, 2005. https://doi.org/10.1073/pnas.0501865102.
Hassan Shafiey and David Waxman. Exact results for the probability and stochastic dynamics of fixation in the Wright–
Fisher model. Journal of Theoretical Biology, 430:64–77, 2017. https://doi.org/10.1016/j.jtbi.2017.06.026.
S. Shahshahani. A new mathematical framework for the study of linkage and selection. Memoirs of the American
Mathematical Society, 17(211), 1979. https://doi.org/10.1090/memo/0211.
137

## Page 139

Cosma Rohilla Shalizi and James P. Crutchfield. Computational Mechanics: Pattern and Prediction, Structure and
Simplicity. Journal of Statistical Physics, 104:817–879, 2001. https://doi.org/10.1023/A:1010388907793.
Shai S. Shen-Orr, Ron Milo, Shmoolik Mangan, and Uri Alon. Network motifs in the transcriptional regulation network
of Escherichia coli. Nature Genetics, 31(1):64–68, 2002. https://doi.org/10.1038/ng881.
Thomas S. Shimizu, Yuhai Tu, and Howard C. Berg. A modular gradient-sensing network for chemotaxis in Escherichia
coli revealed by responses to time-varying stimuli. Molecular Systems Biology, 6:382, 2010. https://doi.org/10
.1038/msb.2010.37.
Andrew M. Simons. Fluctuating natural selection accounts for the evolution of diversification bet hedging. Proceedings
of the Royal Society B: Biological Sciences, 276(1664):1987–1992, 2009. https://doi.org/10.1098/rspb.2008.1920.
Per Sjödin, Ingemar Kaj, Stephen Krone, Martin Lascoux, and Magnus Nordborg. On the Meaning and Existence of
an Effective Population Size. Genetics, 169(2):1061–1070, 2005. https://doi.org/10.1534/genetics.104.026799.
Ryan Smith, Karl J. Friston, and Christopher J. Whyte. A step-by-step tutorial on active inference and its application
to empirical data. Journal of Mathematical Psychology, 107:102632, 2022. https://doi.org/10.1016/j.jmp.2021.1
02632.
Lysanne Snijders, Stefan Krause, Alan Novaes Tump, Michael Breuker, Indar W. Ramnarine, Ralf H. J. M. Kurvers,
and Jens Krause. Ephemeral resources promote adaptive sociality in wild guppies. Oikos, 2026(11):e12639, 2026.
https://doi.org/10.1002/oik.12639.
Jinghao Sun, Luk Van Baelen, Els Plettinckx, and Forrest W. Crawford. Dependence-Robust Confidence Intervals
for Capture-Recapture Surveys. Journal of Survey Statistics and Methodology, 11(5):1133–1154, 2023. https:
//doi.org/10.1093/jssam/smac031.
Patrick Sweeney, Jaime Ruiz-Serra, and Michael S. Harré. Decision, Inference, and Information: Formal Equivalences
Under Active Inference. Entropy, 28(1):1, 2026. https://doi.org/10.3390/e28010001.
Ilias Tagkopoulos, Yir-Chung Liu, and Saeed Tavazoie. Predictive Behavior Within Microbial Genetic Networks. Science,
320(5881):1313–1317, 2008. https://doi.org/10.1126/science.1154456.
Peter D. Taylor and Leo B. Jonker. Evolutionary stable strategies and game dynamics. Mathematical Biosciences, 40
(1–2):145–156, 1978. https://doi.org/10.1016/0025-5564(78)90077-9.
N. Tinbergen. On aims and methods of Ethology. Zeitschrift für Tierpsychologie, 20(4):410–433, 1963. https://doi.or
g/10.1111/j.1439-0310.1963.tb01161.x.
Gašper Tkačik, Curtis G. Callan, Jr., and William Bialek. Information flow and optimization in transcriptional regula-
tion. Proceedings of the National Academy of Sciences, 105(34):12265–12270, 2008. https://doi.org/10.1073/pn
as.0806077105.
S. D. Tuljapurkar and Steven Hecht Orzack. Population dynamics in variable environments I. Long-run growth rates and
extinction. Theoretical Population Biology, 18(3):314–342, 1980. https://doi.org/10.1016/0040-5809(80)90057-X.
Amit Varma and Bernhard O. Palsson.
Metabolic Flux Balancing: Basic Concepts, Scientific and Practical Use.
Bio/Technology, 12(10):994–998, 1994. https://doi.org/10.1038/nbt1094-994.
Sara Via and Russell Lande. Genotype-Environment Interaction and the Evolution of Phenotypic Plasticity. Evolution,
39(3):505–522, 1985. https://doi.org/10.1111/j.1558-5646.1985.tb00391.x.
Pauli Virtanen, Ralf Gommers, Travis E. Oliphant, Matt Haberland, Tyler Reddy, David Cournapeau, Evgeni Burovski,
Pearu Peterson, Warren Weckesser, Jonathan Bright, Stéfan J. van der Walt, Matthew Brett, Joshua Wilson,
K. Jarrod Millman, Nikolay Mayorov, Andrew R. J. Nelson, Eric Jones, Robert Kern, Eric Larson, C J Carey,
İlhan Polat, Yu Feng, Eric W. Moore, Jake VanderPlas, Denis Laxalde, Josef Perktold, Robert Cimrman, Ian
Henriksen, E. A. Quintero, Charles R. Harris, Anne M. Archibald, Antônio H. Ribeiro, Fabian Pedregosa, Paul
van Mulbregt, and SciPy 1.0 Contributors. SciPy 1.0: fundamental algorithms for scientific computing in Python.
Nature Methods, 17(3):261–272, 2020. https://doi.org/10.1038/s41592-019-0686-2.
Vito Volterra. Fluctuations in the Abundance of a Species considered Mathematically. Nature, 118(2972):558–560, 1926.
https://doi.org/10.1038/118558a0.
138

## Page 140

Ludwig von Bertalanffy. An Outline of General System Theory. The British Journal for the Philosophy of Science, 1
(2):134–165, 1950. https://doi.org/10.1093/bjps/i.2.134.
Peter Thestrup Waade, Christoffer Lundbak Olesen, Jonathan Ehrenreich Laursen, Samuel William Nehrer, Conor
Heins, Karl Friston, and Christoph Mathys. As One and Many: Relating Individual and Emergent Group-Level
Generative Models in Active Inference. Entropy, 27(2):143, 2025. https://doi.org/10.3390/e27020143.
C. H. Waddington. Canalization of development and the inheritance of acquired characters. Nature, 150(3811):563–565,
1942. https://doi.org/10.1038/150563a0.
Matthew R. Walsh, John P. DeLong, Torrance C. Hanley, and David M. Post. A cascade of evolutionary change alters
consumer-resource dynamics and ecosystem function. Proceedings of the Royal Society B: Biological Sciences,
279(1741):3184–3192, 2012. https://doi.org/10.1098/rspb.2012.0496.
Zheng Wang, Tyler Solloway, Richard M. Shiffrin, and Jerome R. Busemeyer. Context effects produced by question
orders reveal quantum nature of human judgments. Proceedings of the National Academy of Sciences, 111(26):
9431–9436, 2014. https://doi.org/10.1073/pnas.1407756111.
Richard A. Watson and Eörs Szathmáry. How Can Evolution Learn? Trends in Ecology & Evolution, 31(2):147–157,
2016. https://doi.org/10.1016/j.tree.2015.11.009.
James Webb, Paul Steffan, Benjamin Hayden, Daeyeol Lee, Caleb Kemere, and Matthew McGinley. Stochastic Foraging
Task, Freely Moving. Dataset, Zenodo, 2025a. https://doi.org/10.5281/zenodo.15104572. Version 1.0; eight
per-animal archives.
James Webb, Paul Steffan, Benjamin Y. Hayden, Daeyeol Lee, Caleb Kemere, and Matthew McGinley. Foraging animals
use dynamic Bayesian updating to model meta-uncertainty in environment representations. PLOS Computational
Biology, 21(4):e1012989, 2025b. https://doi.org/10.1371/journal.pcbi.1012989.
Caleb Weinreb, Samuel Wolock, Betsabeh K. Tusi, Merav Socolovsky, and Allon M. Klein. Fundamental limits on
dynamic inference from single-cell snapshots. Proceedings of the National Academy of Sciences, 115(10):E2467–
E2476, 2018. https://doi.org/10.1073/pnas.1714723115.
Caleb Weinreb, Alejo Rodriguez-Fraticelli, Fernando D. Camargo, and Allon M. Klein. Lineage tracing on transcriptional
landscapes links state to fate during differentiation. Science, 367(6479):eaaw3381, 2020. https://doi.org/10.112
6/science.aaw3381.
Langford B. White, Robert Mahony, and Gary D. Brushe. Lumpable Hidden Markov Models—Model Reduction and
Reduced Complexity Filtering.
IEEE Transactions on Automatic Control, 45(12):2297–2306, 2000.
https:
//doi.org/10.1109/9.895565.
Alastair J. Wilson, Denis Réale, Michelle N. Clements, Michael M. Morrissey, Erik Postma, Craig A. Walling, Loeske
E. B. Kruuk, and Daniel H. Nussey. An ecologist’s guide to the animal model. Journal of Animal Ecology, 79
(1):13–26, 2010. https://doi.org/10.1111/j.1365-2656.2009.01639.x.
Kenneth G. Wilson. The renormalization group and critical phenomena. Reviews of Modern Physics, 55(3):583–600,
1983. https://doi.org/10.1103/RevModPhys.55.583.
Sewall Wright. Evolution in Mendelian populations. Genetics, 16(2):97–159, 1931. https://doi.org/10.1093/genetics/1
6.2.97.
Jingjing Xu, Lauren E. Jarocha, Tilo Zollitsch, Marcin Konowalczyk, Kevin B. Henbest, Sabine Richert, Matthew J.
Golesworthy, Jessica Schmidt, Victoire Déjean, Daniel J. C. Sowood, Marco Bassetto, Jiate Luo, Jessica R.
Walton, Jessica Fleming, Yujing Wei, Tommy L. Pitcher, Gabriel Moise, Maike Herrmann, Hang Yin, Haijia Wu,
Rabea Bartölke, Stefanie J. Käsehagen, Simon Horst, Glen Dautaj, Patrick D. F. Murton, Angela S. Gehrckens,
Yogarany Chelliah, Joseph S. Takahashi, Karl-Wilhelm Koch, Stefan Weber, Ilia A. Solov’yov, Can Xie, Stuart R.
Mackenzie, Christiane R. Timmel, Henrik Mouritsen, and P. J. Hore. Magnetic sensitivity of cryptochrome 4
from a migratory songbird. Nature, 594(7864):535–540, 2021. https://doi.org/10.1038/s41586-021-03618-9.
Takehito Yoshida, Laura E. Jones, Stephen P. Ellner, Gregor F. Fussmann, and Nelson G. Hairston, Jr. Rapid evolution
drives ecological dynamics in a predator–prey system. Nature, 424(6946):303–306, 2003. https://doi.org/10.103
8/nature01767.
139

## Page 141

Shuo Zhang, Yan Tian, Quanying Liu, and Haiyan Wu. The neural correlates of novelty and variability in human decision-
making under an active inference framework. eLife, 13:RP92892, 2025. https://doi.org/10.7554/eLife.92892.4.
Lei Zhao, Martin Lascoux, Andrew D. J. Overall, and David Waxman.
The Characteristic Trajectory of a Fixing
Allele: A Consequence of Fictitious Selection That Arises from Conditioning. Genetics, 195(3):993–1006, 2013a.
https://doi.org/10.1534/genetics.113.156059.
Lei Zhao, Xingye Yue, and David Waxman. Complete numerical solution of the diffusion equation of random genetic
drift. Genetics, 194(4):973–985, 2013b. https://doi.org/10.1534/genetics.113.152017.
Lei Zhao, Martin Lascoux, and David Waxman. Exact simulation of conditioned Wright–Fisher models. Journal of
Theoretical Biology, 363:419–426, 2014. https://doi.org/10.1016/j.jtbi.2014.08.027.
Robert Zwanzig.
Memory Effects in Irreversible Thermodynamics.
Physical Review, 124(4):983–992, 1961.
https:
//doi.org/10.1103/PhysRev.124.983.
Ömer Deniz Akyıldız.
A probabilistic interpretation of replicator-mutator dynamics.
arXiv preprint, 2017.
URL
https://doi.org/10.48550/arXiv.1712.07879. arXiv:1712.07879.
140

## Page 142

A
Notation and mathematical carriers
The opening reading guide pairs selected symbols with ontology and cognitive references. The complete symbol catalog
below is generated from the same registry used to expand equations and inline notation. Symbols are interpreted on
their stated carriers. In particular, a population law, an agent recognition law, and an action law are different objects
even where their normalization has the same algebraic form. Reused mathematical letters must be read with their
stated role and domain. The orientation and units columns are filled where the registry records them.
Table 25 is the complete catalog.
Table 25: Complete symbol catalog with meaning, domain, orientation, and units.
Symb
ol
Meaning
Domain
Orientation
Units
𝑔
Inherited ancestor type
Finite type
index
—
—
ℎ
Descendant type
Finite type
index
—
—
𝑠
Current hidden state
Finite state
index
—
—
𝑠′
Next hidden state
Finite state
index
—
—
𝑜
Observed outcome
Finite outcome
index
—
—
𝑜′
Predicted outcome
Finite outcome
index
—
—
𝑎
Action
Finite action
index
—
—
𝑏
Alternative action
Finite action
index
—
—
𝐴∗
World observation kernel
Outcomes by
states; column
stochastic
—
—
𝐵∗
World transition kernel
Next state by
state by action;
column
stochastic
—
—
𝜌
World initial law
State simplex
—
—
𝐴𝑔
Agent likelihood
Outcomes by
states; column
stochastic
Column-stochastic; each column is the
outcome law given a single state
Probability
𝐵𝑔
Agent transition kernel
Next state by
state by action;
column
stochastic
Column-stochastic; each column is the
next-state law given state and action
Probability
𝐷𝑔
Agent initial belief
State simplex
—
—
𝑐𝑔
Raw preference utilities
Real outcome
vector
—
—
𝐶𝑔
Normalized outcome preferences
Strictly positive
outcome
simplex
—
—
𝑑
Prior at observation update
State simplex
—
—
𝑞
Recognition belief or comparison
law
Simplex on the
stated carrier
—
—
141

## Page 143

Symb
ol
Meaning
Domain
Orientation
Units
𝑞𝑔
Posterior conditioned on observed
outcome
State simplex;
positive
evidence
required
—
—
𝑍𝑔
Observation evidence
Positive
probability
—
—
𝑄𝑎
Action-conditioned predictive law
State, outcome,
or joint simplex
as specified
—
—
𝐹𝑔
Variational free energy
Extended real
nats
Scalar per ancestor type
Nats
𝒢𝑔
Single-step expected free energy
Finite real nats
Scalar per action
Nats
𝜋𝑔
Single-step action distribution
Action simplex
—
—
𝛾
Action precision
Finite
nonnegative
inverse nats
Scalar scaling expected free energy
inside the softmax
Inverse nats
𝑅
Offspring multiplier
Positive state
by action array
—
—
𝑘
Action cost
Real log-growth
units
—
—
ℓ𝑔
Expected episode log growth
Real log
offspring factor
Scalar per ancestor type
Log
offspring
factor per
episode
𝑤
Reproductive weight
Nonnegative
type vector
with positive
population
mean
—
—
𝑤𝑔
Type reproductive weight
Nonnegative
scalar
—
—̄
𝑤
Population mean reproductive
weight
Positive scalar
—
—
𝑝
Population or fine-scale probability
law
Simplex on the
stated carrier
—
—
𝑝𝑔
Ancestor type frequency
Unit interval
—
—
𝑝sel
𝑔
Selected ancestor frequency
Unit interval
—
—
𝑝next
ℎ
Descendant frequency after
transmission
Unit interval
—
—
𝑀ℎ𝑔
Transmission probability from
ancestor to descendant
Column-
stochastic type
kernel entry
Column-stochastic; each column is the
descendant-type law of an ancestor
type
Probability
𝑁
Haploid population size
Positive integer
—
—
𝐽grp
Observed grouping of ancestors
Finite group
label under the
ancestral law
—
—
𝑘anc
Current number of focal-type
individuals
Integer from
zero through
census size
—
—
𝑘off
Descendant number of focal-type
individuals (finite count process)
Integer from
zero through
census size
—
—
142

## Page 144

Symb
ol
Meaning
Domain
Orientation
Units
𝑞(𝑘anc)
Focal-type probability in a
descendant draw
Unit interval;
conditional on
the stated
reproduction
law
—
—
𝐻eco
Realized shared cues, actions and
following resource
Finite history
given the
current
resource and
count
—
—
𝑞𝐻
Focal-type parent probability given
the shared history
Unit interval
after
normalizing
external
reproductive
weights
—
—
𝑌
Focal-type indicator for a
descendant slot
Bernoulli given
a reproductive
history
—
—
𝑓off
Focal type fraction after the census
Between zero
and one
—
—̄
𝑞𝐻
Mean parent probability across
shared histories
Unit interval
under the
current census
state
—
—
𝑧
Ancestor trait
Real type
vector
—
—
𝑧′
Mean assigned descendant trait
Real type
vector
—
—̄
𝑧
Population trait mean
Real scalar
—
—̄
z
Population mean trait vector
Real trait
vector
—
—
G
Additive genetic covariance
Symmetric
positive-
semidefinite
trait matrix
—
—
𝜷
Relative-fitness gradient
Real
inverse-trait
vector
—
—
𝑇
Stochastic coarse graining
Coarse by fine
column-
stochastic
matrix
—
—̃
𝑤
Proposed coarse reproductive
weights
Nonnegative
coarse vector
—
—
𝐻
Shannon entropy
Nats on a finite
simplex
—
—
𝐼
Mutual information
Nonnegative
nats
—
—
𝐷KL
Kullback-Leibler divergence
Extended
nonnegative
nats
Scalar; infinite on support violations
Nats
143

## Page 145

Symb
ol
Meaning
Domain
Orientation
Units
𝔼
Expectation under indicated law
Integrable
functions
—
—
Cov
Population-weighted covariance
Finite second
moments
—
—
Sel
Normalized reproductive
reweighting
Simplex and
admissible
weight vector
—
—
𝒯hor
Remaining planning horizon
Positive integer
bounded by
implementation
—
—
𝛿
Continuation discount
Unit interval
—
—
𝐽
Cumulative single-step EFE action
value
Real nats
indexed by
remaining
horizon
—
—
𝑉
Policy-weighted continuation value
Real nats
indexed by
remaining
horizon
—
—
𝜋
Recursive action distribution
Action simplex
indexed by
remaining
horizon
—
—
Bayes
Condition predicted state on
outcome
Belief, action,
supported
outcome to
state simplex
—
—
𝛼
Dirichlet likelihood concentrations
Strictly positive
outcomes by
states matrix
—
—
𝛼+
Updated Dirichlet concentrations
Strictly positive
outcomes by
states matrix
—
—
𝑛
Observed-state outcome counts
Nonnegative
integer
outcomes by
states matrix
—
—̃
𝑛
Approximate fractional outcome
counts
Nonnegative
real outcomes
by states
matrix
—
—
B
Multivariate beta function
Positive
concentration
column to
positive scalar
—
—
𝒟
Ordered observed outcome and
state labels
Finite labeled
sequence
—
—
𝑃
Probability of sequence conditional
on state labels
Unit interval
—
—
𝑛rep
Independent Monte Carlo replicate
count
Integer greater
than one
—
—
144

## Page 146

Symb
ol
Meaning
Domain
Orientation
Units
𝑖
Replicate index
Integers from
one through
replicate count
—
—
𝑋
Monte Carlo replicate value
Finite real
scalar or trait
coordinate
—
—̄
𝑋
Monte Carlo sample mean
Real scalar or
trait coordinate
—
—̂
𝜎
Sample standard deviation
Nonnegative;
sample-value
units
—
—
MCSE
Monte Carlo standard error of the
mean
Nonnegative;
sample-value
units
—
—
𝑋left
Left condition replicate
Real value with
justified
within-row
pairing
—
—
𝑋right
Right condition replicate
Real value with
justified
within-row
pairing
—
—
𝐷
Paired left-minus-right replicate
Real scalar or
trait coordinate
—
—̄
𝐷
Mean paired effect
Real scalar or
trait coordinate
—
—̄
𝐷∗
Mean of resampled paired
differences
Conditional
bootstrap
distribution
—
—
QuantileQuantile under indicated empirical
law
Unit-interval
probability to
real value
—
—
𝑅breed
Univariate response to selection
Real trait units
—
—
ℎ2
Narrow-sense heritability
Unit interval
under justified
additive
inheritance
model
—
—
𝑆
Phenotypic selection differential
Real trait units
—
—
𝑡
Trajectory time
Real time
coordinate
—
—
𝑥𝑡
State on a single trajectory
Specified state
space
—
—
𝑓
Function integrated along a
trajectory
Integrable real
function
—
—
𝑊
Functional of an entire path
Integrable path
functional
—
—
𝑃path
Probability law on paths
Specified path
measure
—
—
𝑑div
Number of divisions along a
root-to-leaf path
Nonnegative
integer
—
—
145

## Page 147

Symb
ol
Meaning
Domain
Orientation
Units
𝑁leaf
Terminal leaf count in a realized
tree
Positive integer
for a nonempty
census
—
—
𝜒
Full trajectory
Path space
—
—
𝑐
Common proportionality between
weights and likelihood
Positive real
scalar
—
—
ℒ𝑔
Observation likelihood conditional
on inherited type
Unit interval
—
—
n
Haploid descendant counts
Nonnegative
type counts
summing to
population size
—
—
𝜂
Tail probability of a bootstrap
interval
Positive and
smaller than its
complement
—
—
𝑈
Realized episode log offspring
factor
Finite real log
offspring units
—
—
𝑤geom
𝑔
Geometric reproductive weight
Positive scalar
—
—
𝑤arith
𝑔
Arithmetic reproductive weight
Positive scalar
—
—
Var
Population-weighted variance
Finite
nonnegative
scalar
—
—
m
Descendant count state
Nonnegative
integer counts
summing to
population size
—
—
𝒗
Transmitted type law for count
state
Type simplex
—
—
𝕂𝑁
Exact finite-population
count-chain transition law
Row-stochastic
ancestor-to-
descendant
matrix
Row-stochastic; each row is the
next-census count law
Probability
ℎfix
Probability of focal fixation by a
deadline
Indexed by
remaining
generations and
current count
—
—
𝕂fix
Count-chain transition conditioned
on fixation by a deadline
Row stochastic
on positive-
evidence counts
—
—
𝜆
Probability law over population
count states
Finite
count-state
simplex
—
—
𝑗
Discrete generation index
Nonnegative
integer
—
—
𝑛exact
Replicate count for exact-chain
comparison
Positive integer
—
—
𝑍MC
Simulation-mean discrepancy in
exact MCSE units
Real diagnostic;
no normality
assertion
—
—
𝜏
State-dependent log-offspring tilt
Finite real
scalar
—
—
146

## Page 148

Symb
ol
Meaning
Domain
Orientation
Units
𝜅
Additional cost of action zero
Finite
nonnegative log
offspring units
—
—
𝑥
Focal haploid allele frequency
Unit interval
—
—
𝑥sel
Focal allele frequency immediately
after selection
Unit interval
—
—
𝑤1
Focal allele reproductive weight
Positive
offspring per
carrier
—
—
𝑤0
Alternative allele reproductive
weight
Positive
offspring per
carrier
—
—
𝑢
Mutation probability from focal to
alternative allele
Unit interval
—
—
𝑣
Mutation probability from
alternative to focal allele
Unit interval
—
—
a
Additive breeding value
Trait vector
with unbiased
mean
transmission
—
—
z
Phenotypic trait vector
Additive
breeding value
plus
environmental
residual
—
—
e
Environmental trait contribution
Trait vector
independent of
breeding value
in Gaussian
settings
—
—
P
Phenotypic covariance
Genetic plus
environmental
covariance in
the additive
setting
—
—
E
Environmental covariance
Symmetric
positive-
semidefinite
trait matrix
—
—
𝑤𝑟
Relative reproductive output
Fitness divided
by its
population
mean
—
—
𝜖
Residual of a relative-fitness
regression
Mean zero;
genetic
orthogonality
must be
separately
justified
—
—
147

## Page 149

Symb
ol
Meaning
Domain
Orientation
Units
c
Contrast across reaction-norm
environments
Real vector of
environment-
specific
coeﬀicients
—
—
Lage
Expected demographic
contribution by age or stage
Nonnegative
destination-by-
source
projection in a
fixed reference
environment
—
—
vage
Stage reproductive value
Positive left
Perron vector,
written as a
column
—
—
𝜆age
Perron multiplier of the reference
projection
Positive
per-census
multiplier
—
—
nage
Expected census counts by stage
Nonnegative
stage vector
—
—
𝑏𝑗𝑖
Expected individuals at
destination state j per ancestor at i
Nonnegative
entries,
including
assigned
survivors
—
—
𝐾(𝑣)
Descendant assignment after
stage-value weighting
Destination-by-
source kernel,
chosen
arbitrarily on
zero-output
columns
—
—
𝐹𝑖
Offspring assigned to parent i
Nonnegative
integer, sum
over parents
equals census
size
—
—
𝐻fam
Shared history of a parentage
census
Conditioning
information for
a common
parent
allocation law
—
—
𝜋par
𝑖
Parent i probability in an offspring
slot
History-
conditioned
parent simplex
—
—
𝜅pair
Single-generation pair coalescence
probability
Same
immediate
parent for
distinct
offspring slots
—
—
S
Phenotypic selection differential
Covariance of
phenotype with
relative fitness
—
—
148

## Page 150

Symb
ol
Meaning
Domain
Orientation
Units
𝑉𝐴
Additive genetic variance
Nonnegative
squared trait
units
—
—
𝑉𝑃
Phenotypic variance
Positive
squared trait
units
—
—
𝜇
Mean flowering date before
selection
Days
—
—
𝜃
Optimum flowering date
Days
—
—
𝜔2
Gaussian stabilizing-selection
width squared
Positive days
squared
—
—
𝛽
Population directional selection
gradient
Inverse days
—
—
𝑦
Flowering date phenotype
Days
—
—
𝑄
Fine continuous-time Markov
generator
Column-
conservative
finite rate
matrix
—
—
𝐶RG
Deterministic partition aggregation
Coarse by fine;
each column
sums to one
—
—
𝐿RG
Stationary conditional lifting
Fine by coarse;
aggregation
times lifting is
identity
—
—
𝑝∗
Unique fine stationary probability
law
Strictly positive
state simplex
—
—
𝑎RG
Time rescaling factor
Positive scalar
—
—
𝑄′
Renormalized Markov generator
Conservative
coarse rate
matrix
—
—
𝜏RG
Time after rescaling
Fine time
divided by time
dilation
—
—
𝑅⟂
Eliminated-state projection
Identity minus
lifting times
aggregation
—
—
𝐺RG
Time-rescaled fine generator
Time dilation
times fine
generator
—
—
𝐾mem
Exact eliminated-memory kernel
Coarse by
coarse matrix
function
Matrix function of coarse time
Inverse
coarse-time
units
squared
𝑘𝑡
Hidden sequence phase
Finite phase
index
—
—
𝑦𝑗𝑡
Synaptic observation
Real sensor
value
—
—
y𝑡
Synaptic observation vector
Real sensor
vector at a
single time
—
—
149

## Page 151

Symb
ol
Meaning
Domain
Orientation
Units
𝑚𝑗𝑘
Expected sensor mean at phase
Real sensor by
phase matrix
—
—
𝜆𝑗
Synaptic observation precision
Strictly positive
inverse variance
—
—
𝑑𝑡
Phase predictive prior
Phase simplex
—
—
𝑞𝑡
Filtered phase posterior
Phase simplex
—
—
ℓpred
Conditional sequential predictive
log likelihood
Real nats at
fixed model
parameters
—
—
ℓsel
Supplied log reproductive weight
Finite real type
function
—
—
𝒵
Normalizer of finite reproductive
reweighting
Strictly positive
scalar; not
automatically
model evidence
—
—
𝑝sel
Population law after selection
Simplex with
ancestral
support
—
—
𝑟
Candidate population law in
variational selection
Finite simplex
absolutely
continuous with
respect to
ancestors
—
—
ℱℓ
Specified selection variational
functional
Dimensionless
nats; not
physical free
energy
—
—
𝐾
General stochastic transmission
matrix for inherited types
Destination by
source; may be
rectangular
Column-stochastic, source to
destination; may be rectangular
Probability
𝐾T𝑧
Conditional descendant trait mean
Real function
on ancestral
types
—
—
𝑦desc
Independently supplied descendant
observable
Real function
on descendant
types; units
commensurable
with the
parental
observable
—
—
𝑉rep
Conditional expected episode log
offspring for an assigned action
Finite real log
offspring units
under the
supplied world
law
—
—
𝜋rep
Hypothetical entropy-regularized
reproductive-value policy
Finite action
simplex with
uniform prior;
analytical
comparison
only
—
—
150

## Page 152

Symb
ol
Meaning
Domain
Orientation
Units
𝜂rep
Precision of the hypothetical
reproductive-value policy
Finite
nonnegative
inverse log
offspring units
—
—
𝜌∗
World hidden-state law conditional
on a cue
State simplex;
conditioned cue
must have
positive
probability
under the world
law
—
—
𝑤+
Function used to evaluate fitness
after transmission
Finite
nonnegative
function on the
same carrier as
w;
commensurable
offspring units
—
—
𝑝+
Law after selection and normalized
transmission
Descendant
simplex; the
changing-fitness
decomposition
requires the
same type
carrier
—
—
𝑟𝑡
Shared resource state at a census
Finite resource
carrier in the
ecological
illustration
—
—
𝑥eco
Ecological state in the graphical
abstract
Resource and
inherited count
in the reset
model;
augmented as
needed for
persistent
private state
—
—
Kres
Joint-action resource-transition
update in the graphical abstract
Conditional
probability on
the next
resource, given
current
resource and
joint action
—
—
𝜉
Augmented shared-world state
Resource state,
physical
organism states,
and private
agent memories;
finite carrier in
the proposed
kernel
—
—
151

## Page 153

Symb
ol
Meaning
Domain
Orientation
Units
Keco
Proposed joint ecological
transition kernel
Normalized
next augmented
state given
current
augmented
state
—
—
Oeco
Proposed joint cue kernel
Joint
observations
given the
augmented
physical state;
cues may be
correlated
—
—
Teco
Proposed joint physical and
memory transition
Normalized
next augmented
state given
current state,
cues, and
actions
—
—
𝔪
Private agent internal state
Memory or
belief
representation
retained inside
the augmented
Markov state
—
—
𝜛
Local policy in the proposed
shared-world model
Finite action
law conditioned
on private
memory and
cue; private
randomization
factorization is
an assumption
—
—
𝜈
Agent index in the proposed
shared-world model
The declared
agents in the
displayed
construction
—
—
x
State of a nonlinear biological
dynamical model
Real vector in
the specified
admissible state
space;
constrained
tangents must
be respected
—
—
u
Controlled or environmental input
to a nonlinear model
Real input
vector in a
declared local
neighborhood
—
—
152

## Page 154

Symb
ol
Meaning
Domain
Orientation
Units
f
Nonlinear biological vector field
Continuously
differentiable to
second order
near the
displayed
operating point
—
—
Jloc
State derivative at the operating
point
Linear map on
admissible state
perturbations;
local rather
than global
response
—
—
Bin
Input derivative at the operating
point
Linear map
from input
perturbations
to state rates
—
—
𝜚
Finite density operator
Positive-
semidefinite
complex matrix
of unit trace;
diagonal
embedding is
explicitly
specified
—
—
Kstate
Selected authored GNN
state-transition matrix
Column-
stochastic
next-state by
current-state
matrix for a
fixed action;
separate from
inherited-type
transmission
—
—
L
Kraus operator of the explicit
classical-channel embedding
Matrix unit
weighted by a
square-root
transition
probability
—
—
Φ
Explicit completely positive
trace-preserving map
Finite Kraus
construction;
no physical
hardware or
biological
quantum
execution is
inferred
—
—
Π𝑍
Projector in the standard Z
measurement basis
Standard basis
ordered by
outcomes zero
then one
—
—
153

## Page 155

Symb
ol
Meaning
Domain
Orientation
Units
Π𝑋
Projector in the X measurement
basis
Plus then
minus basis
ordered by
outcomes zero
then one
—
—
Pseq
Joint output law for a stated
sequential measurement protocol
Z outcome
indexes rows
and X outcome
indexes
columns for
each protocol
order
—
—
𝒐joint
Joint cue vector in the prospective
ecological world
A cue for each
declared agent;
dependencies
are represented
by the joint
observation
kernel
—
—
𝒂joint
Joint action vector in the
prospective ecological world
An action for
each declared
agent; distinct
from the
breeding-value
vector
—
—
𝑣sel
Weight at a later reweighting stage
Nonnegative
finite function;
positive
product mean
required
—
—
𝜑
Policy label in the upstream finite
generative model
Finite policy
carrier; distinct
from an
emitted action
—
—
𝑝𝜑
Policy-conditioned predicted state
law
Normalized
finite state law
—
—
𝐿𝑜
Likelihood of the same observation
Nonnegative
state function
with positive
predictive
evidence
—
—
𝑍𝜑(𝑜)
Predictive probability of the
supported outcome
Strictly positive
scalar
—
—
𝑝𝜑,𝑜
Exact upstream posterior state law
Finite state law;
can be sparse
—
—
154

## Page 156

Symb
ol
Meaning
Domain
Orientation
Units
𝐹fin
Upstream posterior-form
variational free energy
Finite totalized
real-valued
divergence plus
surprisal;
ordinary-log
interpretation
needs support
conditions
—
—
𝐷fin
Upstream finite weighted klFun
divergence
Totalized
finite-law
interface; not
extended-real
KL on support
violations
—
—
𝒢fin
Imported generative-model
expected free energy
Real policy
score under the
stated model
support
convention
—
—
𝛾fin
Precision in the imported formal
policy identity
Finite real
scalar;
behavioral
applications use
a nonnegative
specialization
—
—
𝐽act
𝛾fin
Imported infer-select-act joint law
Policy, emitted
action and
next-state
carrier
—
—
𝑎Π
Policy-to-emitted-action map
Supplied
ActionInterface
with transition
consistency
—
—
𝑃Π
Upstream prior on finite policies
Normalized
finite policy law
—
—
𝑄𝛾fin
Upstream Boltzmann policy
posterior
Policy law;
model
FullSupport
licenses the
EFE interface
—
—
𝑟ext
Independently supplied output
observable
Real function of
emitted action
and next state;
nonnegative for
offspring
interpretation
—
—
𝒏sw
Expected phenotype abundance
vector
Nonnegative
real abundances
conditional on
a shared
environment
history
—
—
155

## Page 157

Symb
ol
Meaning
Domain
Orientation
Units
M
Phenotype offspring matrix in
environment e
Positive
reproductive
factors times
stochastic
cue-action
allocation; not
a stochastic
transition
matrix
—
—
ℎsw
Parental phenotype in the
switching application
Binary
phenotype
carrier
—
—
ℎ′
sw
Offspring phenotype in the
switching application
Binary
phenotype
carrier
—
—
𝑒
Shared environmental state
Binary Markov
environment
external to
individual
actions
—
—
𝑅sw
Switching application offspring
factor
Positive
environment by
expressed-
phenotype
array
—
—
𝑐sw
Cost of switching the expressed
phenotype
Nonnegative
log-offspring
cost
—
—
𝒆sw
Common environmental history
Binary path of
the declared
finite horizon
—
—
𝑔𝑇
Finite-horizon log abundance per
generation
Natural log
total
abundance
ratio divided by
horizon
—
—
𝑃RG
Resolved-state projection
n by n; L_RG
C_RG;
orthogonal in
the stationary
inverse-mass
inner product
—
—
𝑝c
Resolved probability law
m-dimensional
simplex; C_RG
p in coarse time
—
—
ℎu
Unresolved signed component
n-vector in
range(R_perp);
not a
probability law
—
—
156

## Page 158

Symb
ol
Meaning
Domain
Orientation
Units
𝐴RG
Resolved generator block
m by m; C_RG
G_RG L_RG,
equal to
Q-prime
—
—
𝐵RG
Unresolved-to-resolved feedback
m by n; C_RG
G_RG R_perp;
not a stochastic
kernel
—
—
𝐸RG
Resolved-to-unresolved drive
n by m;
R_perp G_RG
L_RG; not a
stochastic
kernel
—
—
𝐷RG
Unresolved evolution block
n by n; R_perp
G_RG R_perp;
generally not a
Markov
generator
—
—
𝑓u
Resolved forcing from the initial
unresolved component
m-vector
function of
coarse time;
signed
—
—̂
𝐾mem
Laplace transform of the projected
memory kernel
m by m at a
positive real
Laplace rate
—
—
𝐻RG
Resolved transfer resolvent
m by m;
C_RG(zeta
I-G_RG)^(-
1)L_RG
—
—
𝜁RG
Laplace rate
Positive real in
inverse
coarse-time
units
—
—̂
𝑝c
Laplace transform of the resolved
law
m-vector; not
normalized as a
probability law
—
—
𝐶tot
Composed aggregation
C_RG^(2)
C_RG^(1);
coarse-most by
fine
—
—
𝐿tot
Compatible composed lifting
L_RG^(1)
L_RG^(2); fine
by coarse-most
—
—
𝑎tot
Composed time dilation
a_RG^(2)
a_RG^(1)>0
—
—
𝑃1
Fine-space projection onto the first
retained level
L_RG^(1)
C_RG^(1)
—
—
𝑃2
Fine-space projection onto the
final retained level
L_tot C_tot;
nested inside
P_1
—
—
157

## Page 159

Symb
ol
Meaning
Domain
Orientation
Units
𝑈tot
Fine propagator on the final clock
exp(u a_tot Q)
evaluated at a
final-clock lag
—
—
𝐾2
Lifted final projected propagator
C_tot U_tot
L_tot; not
necessarily a
semigroup
—
—
ΔCK
Composed-lag
Chapman–Kolmogorov defect
Signed
difference
between direct
and lifted-
composition
final kernels
—
—
Δf
Semigroup defect from discarded
fine coordinates
Complement of
the first
fine-space
projection
—
—
Δm
Semigroup defect from discarded
intermediate coordinates
Difference
between nested
fine-space
projections
—
—
𝐷f
Fine relative entropy to
stationarity
Nats on the fine
carrier
—
—
𝐷vis
Relative entropy of the observed
coarse law
Nats on the
declared
aggregation
—
—
𝐷h
Within-block relative entropy to
the conditional lift
Fine KL from
the lift of its
own aggregate
—
—
𝜌𝑜
Fine posterior for a fixed
supported observation
Positive on the
stated posterior
support
—
—
Λ𝑜
Conditional lift under the fine
posterior
Fine microstate
distribution
within each
retained
observation
block
—
—
ℱ
Fine variational free energy for a
fixed observation
Posterior KL
minus shared
log evidence
—
—
ℱ𝐶
Coarse variational free energy for
the same observation
Aggregate
posterior KL
minus shared
log evidence
—
—
𝑢𝑡
Coarse living mass before
conditioning
Nonnegative
vector summing
to survival
probability
—
—
158

## Page 160

Symb
ol
Meaning
Domain
Orientation
Units
𝑍S
𝑡
Evidence for survival through the
stated census
Probability
including zero,
positive for
conditioning
—
—
𝜌S
𝑡
Retained state law conditional on
survival
Coarse simplex
at positive
survival
evidence
—
—
𝜀RG
Nonreversible outer-product
perturbation strength
Strictly
between zero
and one;
configured
value must be
injected
separately
—
—
uRG
Resolved perturbation direction
4-vector
(1,1,-1,-1)
transpose
—
—
vRG
Unresolved perturbation direction
4-vector
(1,-1,0,0)
transpose
—
—
e0
Pure initial law for the first fine
state
4-state simplex;
an off-lift initial
law
—
—
𝜏exit
First biological exit from the
mixed census
Nonnegative
integer or
infinity under
the full process;
a finite record
establishes only
survival
through its
observation
limit
—
—
𝐽exit
Competing biological first-exit
cause
Loss or fixation;
distinct from
administrative
censoring
—
—
𝐻obs
Administrative observation limit
Fixed
nonnegative
census horizon
inside the
recorded
window
—
—
𝑅𝐻
Record observed through the
administrative limit
Observed exit
census and
cause, or a
separate
censored-at-H
label
—
—
159

## Page 161

Symb
ol
Meaning
Domain
Orientation
Units
𝑀S
Fine single-census killed transition
P diag(w), with
survival
probabilities w
in the unit
interval;
columns may
lose mass
—
—
𝐾lag(𝑡)
Reduced kernel formed after a fine
lag
C_RG M_S^t
L_RG; a single
lift across the
entire census
lag
Column-stochastic, source to
destination, after t fine census lags
Probability
𝐾iter(𝑡) Repeated single-census reduced
kernel
(C_RG M_S
L_RG)^t;
unresolved
state is reset at
each
intermediate
census
—
—
X(𝑖)
Source-paper state/trajectory
descriptor collection at scale i
Schematic
adaptation of
the paper set
notation; not a
CTMC
probability
vector
—
—
Π(𝑖)
Source-paper grouped particle
descriptors at scale i
Schematic
collection
partitioned by
sparse coupling
—
—
𝔊𝑖
Source-paper grouping operation
at scale i
Sparse-
coupling-based
particular
grouping; not
implemented by
a prescribed
count partition
—
—
ℜ𝑖
Source-paper reduction operation
at scale i
Retention of
invariant/slow
descriptors;
distinct from
R_perp
—
—
𝑋𝑡
Biological state reached at census t
Finite state
preceding the
encounter
record
—
—
𝐻rec
Last census in the declared
encounter schedule
Nonnegative
census index
—
—
𝑐RG
Map from fine states to retained
labels
Deterministic
state partition
—
—
160

## Page 162

Symb
ol
Meaning
Domain
Orientation
Units
𝑃𝑜
𝑡
Transition matrix weighted by a
specified encounter record
Nonnegative
next-state by
state; summing
over records
gives a
stochastic
matrix
—
—
𝑎𝑡
Unnormalized forward mass
Joint mass of
the fine state
and the
observed prefix
—
—
𝑏𝑡
Future-record likelihood at the fine
state
Unit interval;
terminal
likelihood
equals one
—
—
𝑍rec
Probability of the complete
encounter record
Nonnegative; a
normalized
smoother
requires
positive
evidence
—
—
𝐽fut
Biological forecast target at the
stated future census
Finite outcome;
separate from
the observed
report
—
—
𝜋𝑐
True mass of exit cause c
Unit interval at
the shared
census
—
—
𝑠1𝑐
First observer’s detection
probability for cause c
Unit interval
conditional on
cause c
—
—
𝑠2𝑐
Second observer’s detection
probability for cause c
Unit interval
conditional on
cause c
—
—
𝑚1𝑐
Probability that the first observer
confirms cause c
Unconditional
over the census
cohort
—
—
𝑚2𝑐
Probability that the second
observer confirms cause c
Unconditional
over the census
cohort
—
—
𝑗𝑐
Probability that every observer
confirms the same cause c
Joint
probability
across the
paired reads
—
—
𝑢𝑐
Probability that some observer
confirms cause c
Lower bound
on true cause
mass under
perfect
specificity
—
—
161

## Page 163

Symb
ol
Meaning
Domain
Orientation
Units
𝜋E
Externally known true mass of all
exits
Sum of loss and
fixation
probabilities in
the closed
census
—
—
𝜋L
True mass of loss
Partially
identified by
the specific
paired readout
when
dependence is
allowed
—
—
𝑅c
Coarsened label of a detailed
recorded outcome
Deterministic
map of the
record,
conditional on
the declared
procedure
—
—
B
Reproduction and literature provenance
B.1
Reproducing the numerical, formal, and manuscript results
Select a fresh output location with FEP_OUTPUT_DIR and use the frozen environment with its integration dependencies.
Set GNN_ROOT, FEP_FORMAL_ROOT, COGNITIVE_ROOT, and ACTIVE_INFERENCE_ONTOLOGY_ROOT to the admitted sources.
Set FEP_TEMPLATE_ROOT to the admitted renderer and FEP_FORMAL_LEAN_BIN to the pinned compiler. The repository
guide docs/current-reproduction.md specifies the compatible versions and setup. The release gate checks the frozen
environment, runs the tests and complete reproduction, and binds the results to the source and generated artifacts.
PYTHONPATH=src uv run --frozen --no-sync python -m scripts.verify release
To produce the numerical results, formal evidence, figures, and manuscript in an already prepared environment, run the
lower-level reproduction entry point. Use the focused biological-settings command to run the mechanism settings and
their replicated ensembles on their own.
PYTHONPATH=src uv run --frozen --no-sync python -m scripts.reproduce
uv run --frozen --no-sync python -m scripts.run_biological_settings
The focused command validates the biological and ensemble settings and calls the same study routines as full repro-
duction. It writes numerical summaries and arrays without pickled objects. Full reproduction also renders figures and
inserts the computed values and their source references into the manuscript. Required stages fail if their input, source,
compiler, or rendering gates fail. The reproduction receipt binds local method and manuscript sources, model and
configuration bytes, dependency state, runtime identity, source qualifications, and generated output hashes. A changed
source or input requires a fresh corresponding run.
The manuscript is a template over registered values. Equations and symbols come from the notation catalog; study
settings come from the validated experiment configuration; numerical tables and interpretations come from retained ar-
rays; source identities come from the admission manifest; author-year citations and bibliographic identity come from the
reference registry. Native Pandoc, BibTeX and natbib resolve the linked bibliography. Unknown variables, handwritten
numerical values or mathematics, unresolved citations, duplicate reference identities, and uncited required sources are
rejected before delivery. This prevents transcription drift without asserting that a consistent source is scientifically
correct.
162

## Page 164

B.2
Measured foraging records
A comparison of leaving rules uses the measured public mouse patch-foraging records of Webb and colleagues (Webb
et al., 2025b), deposited as a data record (Webb et al., 2025a) with DOI 10.5281/zenodo.15104572 under the CC BY
4.0 license. The committed table is an adaptation of that record and is released under the same license with credit to
the authors. The comparison is behavioral and concerns leaving decisions only; no inheritance, reproduction, fitness
or neural claim rests on these data, and every other array in this work is synthetic. The raw archives stay outside
the repository and full reproduction does not read them. Run the derivation command with the directory holding the
archives as --raw and a fresh directory as --output-dir to rebuild the per-patch table that is committed with its
provenance and attribution under data/empirical.
PYTHONPATH=src uv run --frozen --no-sync python -m scripts.derive_webb_patches \
--raw <archive-directory> --output-dir <fresh-directory>
The committed table is stored with its provenance and attribution under data/empirical. The provenance file records
the archive checksums, the exclusions by reason, the residence-outlier tails, the sessions and patches beside the counts
the authors report, the entry and grace decisions that rest on the sample tolerance and digests of the parser and the
table, so a rebuilt table can be compared byte for byte with the committed one. The repository guides docs/foraging
-records.md and docs/foraging-models.md specify the format, the exclusion rules and the model comparison.
B.3
Model inputs, policies, and random streams
The repository holds 14 authored GNN model files: models/bayes_reference.md, models/biological_forager.md,
models/dirichlet_likelihood.md, models/ecosystem_agent.md, models/evolution_agent.md, models/evolutio
n_environment.md, models/first_exit_observation.md, models/foraging_belief.md, models/paired_exit_sur
vey.md, models/phenotypic_switching.md, models/rg_filter_channel.md, models/switching_comparator.md, m
odels/synaptic_precision.md, and models/synaptic_sequence.md. The shared-resource study reads the controller
from models/ecosystem_agent.md and the design from config/ecosystem.json. The switching study uses models/
phenotypic_switching.md and config/switching.json, and reads its greedy comparator from models/switching_
comparator.md. The biological active-inference forager reads its generative model from models/biological_forager
.md, and the extracted tables are retained under the forager_model key of the biological ledgers. The coarse filtering
comparison reads its report channels and initial laws from models/rg_filter_channel.md; the generator, aggregation
and lifting stay in the renormalization design, and each generator is refused unless it matches the extracted stationary
law and blocks. The precision screen and the Gamma hyperparameters of the synaptic study come from models/synap
tic_precision.md, the belief of the leaving-rule comparison from models/foraging_belief.md, the report law of the
identity checks from models/bayes_reference.md, and the initial concentrations of the likelihood learner from models
/dirichlet_likelihood.md. The model sources record the authored matrices, and the design files record the physical
kernels, offspring laws, costs, and sampling settings. The ecosystem and switching summaries and arrays are retained
in ecosystem/summary.json, ecosystem/arrays.npz, switching/summary.json, and switching/arrays.npz. They
preserve the finite laws and the sampled runs.
The native Generalized Notation Notation runner (Friedman, 2026c) evaluates posteriors and utility-plus-information
scores. The comparison accounts for preference normalization and converts score sign to the stated EFE convention. The
preference-only comparison removes the native information score. Contingent planning calls the same posterior operator
on prospective observations. Sequential Gaussian filtering applies stable log-likelihood scaling before conditioning. Run
receipts record model identities, source revision and owner hashes, and completed calls.
Admission fails when the
required native implementation is unavailable or changed.
The ecosystem study recorded 2 posterior calls and 4 action-score calls. The switching study recorded 2 posterior calls
and 4 action-score calls. These are calls used to construct the reusable policy tables. The ecosystem sampler and the
switching precision comparison reuse the resulting values at later events and settings, respectively. The independent
audit of all registered models has a separate execution record. Table 26 lists the seed of each study.
Table 26: Random seed of each study that fixes its own random stream.
Study
Seed
Exact finite-population benchmark
1687172956
163

## Page 165

Study
Seed
Biological ensembles
20261016
Shared-resource ecosystem
62011
Phenotype switching
62019
The finite-population benchmark derives its seed separately from the baseline population study. The biological ensemble
splits its seed into independent streams by biological setting and microbial control arm. The study artifacts record their
replicate counts and pairing.
B.4
Controls and reproducibility limits
The finite controls cover conditioning, impossible evidence, support mismatch, variational identities, Price accounting
with transmission, mutation departures from conditioning, neutral selection, sampling moments, genetic covariance,
information-sensitive action, and coarse-graining loss. Additional controls distinguish mean uncertainty from population
dispersion, preserve paired resampling, check endpoint binomial limits, compare planning recursion against bounded
cases, and verify supervised sequence evidence through independent calculations.
Negative controls are retained with their failures. Passing controls establish their specified behavior, not exhaustive
scientific validation. Historical outputs and exploratory mechanisms outside the current pipeline remain outside its
acceptance claim. Evidence of a successful calculation, proof, source admission, rendering, and delivery are separate
records and must refer to compatible inputs.
B.5
Literature access and version boundaries
Published bibliographic identity is checked against primary publisher metadata. Inspection of an author preprint or
an archived published scan is recorded as such and does not assert that every passage is identical across versions. The
variational-synthesis record uses the published author list and retains its version-specific inspection record. Harper is
cited as the revised arXiv preprint, not as an asserted journal publication. Historical sources accessible only as metadata
are used for attribution, while the finite definitions and controls are stated independently. Full-text inspection supports
only the indicated claims; it is not a replication of an article’s analysis.
This is a targeted synthesis of sources addressing the model’s inferential and evolutionary interfaces, rather than a
systematic review. Selection-information theory, fluctuating-environment growth, social reproduction, ecological inher-
itance, quantitative genetics and dynamical reduction supply complementary questions. Agreement in update algebra
does not establish equivalence between those research programs. The linked inspection record below distinguishes the-
oretical results, empirical motivation, software provenance and methodological guidance through its claim scope and
limitations.
Table 27 records inspected versions, bounded claim scope, and access limitations for each source.
164

## Page 166

Table 27: Source qualification: inspected version, access level reached, and the claim scope and limitations that bound
each use of the source.
Source and version
Checked access and claim boundary
(Friston et al., 2023).
Inspected version;
accessed 2026-11-06.
Full text inspected. Published variational synthesis: particular partitions, reduction and
grouping across scales, a formulation of adaptive fitness as a path integral of phenotypic
fitness in which paths of least action at the phenotypic and phylogenetic scales are read as
inference and learning, conditional pathwise variational-fitness and free-energy lemmas, and
a numerical study of synaptic selection. Fresh oﬀicial publisher v2 PDF reinspection: 23
pages and 4 figures, with Figure 4 on printed p. 17; EuropePMC article XML independently
confirms 4 figures. The earlier 3-figure publisher count was an inspection error. Lemma 1
assumes genotype/phenotypic-path likelihood correspondence at evolutionary steady state;
the authors leave its general validity open. Lemma 2 adds classical autonomous dynamics
and an encoded conditional-density construction. Finite generator reduction does not
establish those physical assumptions. The abstract states that the paper is limited to the
mathematical apparatus and accompanying ideas, with simulations left to later work, and its
Limitations section states that the conditions under which the Lemma 1 assumption holds
were not examined (PMC page read through a fetch tool on 2026-11-28).
(Harper, 2010).
Inspected version;
accessed 2026-10-15.
Full text inspected. Formal relation between normalized replicator updates and Bayesian
reweighting. Cites the 2010 v3 preprint, first posted in 2009; no journal publication asserted.
Mutation, finite-population sampling and changing likelihood interpretations require
additional assumptions.
(Fields, 2026).
Inspected version;
accessed 2026-11-25.
Full text inspected. Scale-free, quantum-information-first argument that the free energy
principle is a formal physical principle linking physics and psychology through shared
probability formalism without a bridge law, treats system and environment symmetrically as
agents, makes ontology observer-relative, and links reproduction and aggregation to a
renormalization group flow. Bibliographic data (DOI, volume, issue, pages) were checked
against Crossref; the Ingenta landing page returned HTTP 403 and was not read.
Quotations and section references were checked against the revised manuscript dated 25
February 2026; wording and pagination in the published article may differ. The paper does
not treat evolution as inference; it is quantum-information based and scale-free, whereas this
monograph uses classical finite kernels and proves limited closure and defect results without
assuming a renormalization group flow.
(Price, 1970).
Inspected version;
accessed 2026-10-15.
Abstract and metadata inspected. Historical attribution for selection and covariance; this
repository independently derives and tests its finite Price partition. Publisher abstract and
metadata checked; full original text not inspected. A covariance identity alone establishes
neither mechanism nor causation; the publisher notes a subsequent erratum.
(Lande and Arnold,
1983). Inspected
version; accessed
2026-10-16.
Full text inspected. Distinguishes within-generation phenotypic selection from inherited
response; develops partial-regression selection gradients and conditional quantitative-genetic
response. Published article scan inspected, especially directional-selection derivation and
longitudinal versus cross-sectional designs; copy retrieved from an independent archive and
identity checked against publisher metadata. Descriptive regression does not identify a
causal effect or estimate this study’s supplied genetic covariance.
(Friston et al., 2017).
Inspected version;
accessed 2026-10-15.
Full text inspected. Active-inference process theory with discrete generative models, belief
updating, and policy selection. Institutional repository copy inspected. The present finite
single-step controller is a restricted example, not a reproduction of the paper neuronal
dynamics or all policies.
(Da Costa et al., 2020).
Inspected version;
accessed 2026-10-15.
Full text inspected. Discrete-state generative models, variational belief updating and
expected-free-energy policy objectives. Author preprint inspected and journal metadata
verified separately. A single-step exact calculation omits multi-step posterior approximations,
parameter learning and neuronal process claims.
165

## Page 167

Source and version
Checked access and claim boundary
(Millidge et al., 2021).
Inspected version;
accessed 2026-10-15.
Full text inspected. Distinction between variational free energy and expected free energy;
the epistemic term depends on the chosen future objective. Accepted author preprint
inspected; published in 2021. This source cautions against claiming EFE follows uniquely by
moving VFE into the future; no evolutionary optimality result follows.
(Ramstead et al.,
2023). Inspected
version; accessed
2026-10-15.
Full text inspected. Distinguishes path-tracking, mode-tracking and mode-matching
formulations of Bayesian mechanics and their assumptions. Author preprint inspected and
journal metadata verified separately. The finite simulation does not establish a physical
Markov blanket, steady-state density, or path-integral reduction.
(Wright, 1931).
Inspected version;
accessed 2026-10-15.
Metadata inspected. Historical population-genetic context for finite-population evolutionary
dynamics. Publisher-deposited metadata checked; original full text not inspected. The
implemented multinomial sampling kernel and its moments are specified and tested
independently; this citation is not an exact reproduction claim.
(Efron, 1979).
Inspected version;
accessed 2026-10-15.
Metadata inspected. Historical attribution for bootstrap resampling. Publisher-deposited
metadata checked; publisher download returned an access page, not the article.
Replicate-level resampling and percentile interval implementation are defined independently;
no small-sample coverage guarantee is claimed.
(Clopper and Pearson,
1934). Inspected
version; accessed
2026-10-15.
Metadata inspected. Historical attribution for binomial confidence limits.
Publisher-deposited metadata checked; full text not inspected. Exact interval interpretation
requires independent Bernoulli replicate outcomes with a common success probability; it
does not describe biological uncertainty.
(Kelly, 1956).
Inspected version;
accessed 2026-10-15.
Full text inspected. Repeated multiplicative capital growth and the distinction between
expected capital and expected log growth. Institutionally hosted reproduction, marked
reproduced with permission of AT&T, inspected at pp. 919-920; publisher-deposited
metadata verified separately. Betting result supplies no universal biological fitness or
free-energy equivalence.
(Gillespie, 1974).
Inspected version;
accessed 2026-10-15.
Full text inspected. Selection on within-generation offspring variance under a
finite-population diffusion approximation, distinct from temporal environmental variation.
Institutionally hosted scan of the published 1974 article inspected at pp. 601-605; filename
1973 refers neither to publication year nor a separate cited article. Independent offspring
variables and the density-regulation approximation are model assumptions, not universal
fitness laws.
(Biehl et al., 2021).
Inspected version;
accessed 2026-10-15.
Full text inspected. Specific counterexamples and additional assumptions needed in original
FEP derivations; distinctions between blanket conditions and inference interpretations.
Publisher v2 PDF inspected, especially overview and argument map. Critique concerns
specified derivations and does not invalidate agents whose free-energy objective is assumed
by construction, nor constitute a blanket refutation of later FEP formulations.
(Lande, 1979).
Inspected version;
accessed 2026-10-15.
Metadata inspected. Historical attribution for multivariate evolutionary quantitative
genetics and its brain-body allometry application. Publisher bibliographic identity checked;
original full text unavailable in this review. The manuscript independently states
assumptions for the response G beta; this citation is not a verification of those equations or
of synthetic parameters.
(Robertson, 1966).
Inspected version;
accessed 2026-10-15.
Abstract and metadata inspected. Publisher extract explicitly distinguishes genetic selection
response from phenotypic differential and requires equal genetic and phenotypic regressions
for the heritability-times-differential prediction in the culling model. Publisher extract
points 5-6 and metadata inspected; full article not inspected. The 2010 online date is not the
1966 publication year. Dairy culling assumptions do not establish universal breeder-equation
validity.
(Lande, 1982).
Inspected version;
accessed 2026-10-15.
Abstract and metadata inspected. Life-history response connects demography with
quantitative genetics under weak selection and nearly stable age structure; genetic
correlations influence the direction and rate of response. Publisher abstract and metadata
inspected; full article not inspected. Constant age-specific rates and demographic
approximations are explicit conditions, not properties established for the repository’s
discrete synthetic populations.
166

## Page 168

Source and version
Checked access and claim boundary
(Etterson and Shaw,
2001). Inspected
version; accessed
2026-10-15.
Abstract and metadata inspected. Primary abstract reports antagonistic among-trait genetic
correlations limiting predicted adaptive response in 3 prairie-plant populations under warmer,
drier field conditions. Indexed author abstract and bibliographic metadata inspected;
publisher full text was inaccessible. The finding motivates covariance-aware models but
provides neither parameter estimates for this study nor a universal rate limit on adaptation.
(Franks et al., 2007).
Inspected version;
accessed 2026-10-15.
Full text inspected. Brassica rapa ancestor-descendant and hybrid common-environment
experiments connect flowering-time evolution with heritable variation and field selection
during drought. Institutionally hosted published PDF inspected, especially pp. 1279-1281.
The paper discusses constant-selection, greenhouse-heritability and seed-bank limitations of
its response prediction. The repository does not fit or reproduce these empirical populations.
(Lenski et al., 1991).
Inspected version;
accessed 2026-10-15.
Abstract and metadata inspected. Replicated clonal E. coli populations provide empirical
context for adaptation, divergence and stochastic substitution histories in an asexual
evolutionary setting. Publisher abstract and metadata inspected; author-hosted PDF
retrieval failed. Mutation and clonal substitution motivate the model setting, but this paper
does not identify the repository’s mutation matrix, payoffs, or free-energy objective.
(Friedman, 2026b).
Inspected version;
accessed 2026-11-17.
Full text inspected. Pinned software provenance for imported finite probability, finite
information, active inference, geometric optimization, controlled Markov, temporal inference
and finite Markov dynamics modules and their explicitly named conditional theorems.
Current CITATION.cff and oﬀicial latest-version Zenodo metadata inspected. This DOI
identifies the v2.1.0 software archive; the concept DOI is 10.5281/zenodo.23196891 and the
separately preferred article is 10.5281/zenodo.23607007. Imported current-branch modules
are bound by their own Git revision, toolchain and hashes, without assuming release ZIP
equivalence or catalog-wide semantic validity. The paired-read, Doob, smoothing and
coarse-block theorems depend on declarations added after v2.1.0 that are present only at the
pinned commit 688354f, which lies 115 commits after the tag, so they are not in the v2.1.0
archive.
(Kiebel and Friston,
2011). Inspected
version; accessed
2026-10-16.
Full text inspected. 3-timescale dendritic model: fast latent-state inference, log-precision
learning, and Bayesian comparison of synaptic prior models. Publisher full text inspected.
Continuous Lotka-Volterra generative model with Gaussian fluctuations and generalized
filtering; a finite categorical GNN model is an independent reconstruction. The source uses
128 time bins, unlike the 2023 caption claim of 120 time units.
(Friston et al., 2018).
Inspected version;
accessed 2026-10-16.
Full text inspected. Evidence and posterior updates for models sharing a likelihood and
differing in prior distributions, including Gaussian and categorical cases. Author preprint
PDF inspected. Uses free energy as an evidence lower bound, the opposite sign to positive
variational free energy elsewhere. Does not turn arbitrary likelihood changes into exact
Bayesian model reduction; variational approximations retain their assumptions.
(Friedman, 2026c).
Inspected version;
accessed 2026-11-21.
Full text inspected. Pinned software source for actual finite-state posterior and
utility-plus-information action scoring, together with authored model extraction and parsing.
Current CITATION.cff and oﬀicial latest-version Zenodo metadata inspected. This DOI
identifies the v5.1.0 release archive; the concept DOI is 10.5281/zenodo.7803313. The Git
revision and owner hashes identify the executed extraction and scoring source directly.
Runtime evidence applies to the selected entry points and configured models. Commit
a8ab387 is 91 commits after the v5.1.0 tag and differs from it in 544 files, so the pinned
source is not byte-equal to the archived v5.1.0 release.
(Wilson, 1983).
Inspected version;
accessed 2026-10-16.
Full text inspected. Iterative elimination of fluctuations, rescaling of effective descriptions
and fixed-point analysis in renormalization-group methods. Oﬀicial Nobel lecture of 8
December 1982 inspected; journal publication metadata verified separately for 1983. The
lecture does not derive this repository continuous-time Markov coarse-graining extension or
establish evolutionary universality or critical exponents.
167

## Page 169

Source and version
Checked access and claim boundary
(Rausher, 1992).
Inspected version;
accessed 2026-10-16.
Abstract and metadata inspected. Environmental covariance between phenotype and fitness
can bias phenotypic regression estimates of selection. Publisher abstract and Crossref
metadata inspected; author-linked PDF unavailable. Used for the stated confounding
problem, not as a checked transcription of the article’s estimators or an empirical diagnosis
of these synthetic examples.
(Moran, 1958).
Inspected version;
accessed 2026-10-16.
Abstract and metadata inspected. Historical basis for individual birth-death population
models with nonsynchronous reproduction and bidirectional mutation. Publisher abstract
and Crossref metadata inspected. The print year is 1958, distinct from the later online date.
Local selection, mutation and clock conventions are specified independently; the exact source
process is not asserted to be reproduced.
(Buchholz, 1994).
Inspected version;
accessed 2026-10-16.
Abstract and metadata inspected. Lumpability distinguishes exact preservation of specified
stationary or transient quantities from approximate Markov aggregation. Publisher abstract
and Crossref metadata inspected; full article not accessed. The manuscript states and tests
its own generator intertwining condition rather than attributing its conventions, error
estimates or proof to an uninspected theorem.
(Zwanzig, 1961).
Inspected version;
accessed 2026-10-16.
Abstract and metadata inspected. Projection onto macroscopic variables can yield
non-Markov evolution with a time-convolution memory contribution. Publisher abstract and
Crossref metadata inspected. Historical foundation for memory-aware reduction, not an
assertion that this finite Markov generator implements the original statistical-mechanical
transport theory.
(Chorin et al., 2000).
Inspected version;
accessed 2026-10-16.
Full text inspected. Mori-Zwanzig projection separates resolved dynamics, memory and
unresolved-initial-state contributions; memory omission is an additional approximation.
Author-hosted published PDF inspected, especially generalized Langevin identity and
approximation discussion. Its nonlinear optimal-prediction construction differs from the local
finite linear generator elimination; neither construction establishes a biological level of
selection.
(Morris et al., 2019).
Inspected version;
accessed 2026-10-16.
Full text inspected. Simulation design through aims, data-generating mechanisms, methods,
estimands and performance measures; Monte Carlo standard errors quantify finite-repetition
uncertainty. Open published article inspected, especially design, Monte Carlo uncertainty
and reporting sections. Methodological guidance, not validation of biological assumptions,
achieved interval coverage or empirical effect sizes in this manuscript.
(Frank, 2012).
Inspected version;
accessed 2026-10-16.
Full text inspected. Derivation expressing selection’s contribution to mean log-fitness change
through Jeffreys divergence, with distinct changes in character coordinates. Publisher full
text inspected. Journal-labeled review containing the cited mathematical derivation. The
selection component does not imply total evolutionary change is nonnegative; Jeffreys
divergence, cue mutual information and free energy have distinct definitions.
(Price, 1972a).
Inspected version;
accessed 2026-10-16.
Full text inspected. Recursive weighted-mean partitions of selection and within-group
change under specified population subdivision. Researcher-hosted original article scan
inspected, especially recursive partitions and group example. Publication year 1972 is correct
despite 1957 in the verified DOI. The illustrative isolated-group model does not establish
causal group adaptation or dynamical closure for arbitrary aggregates.
(Hamilton, 1964).
Inspected version;
accessed 2026-10-16.
Full text inspected. Inclusive-fitness accounting incorporates relationship-weighted effects of
social behavior on others’ reproductive success under a specified genetic model.
Institutionally hosted original article inspected. Social and genetic assumptions qualify
maximization statements; the manuscript neither implements Hamilton’s model nor
identifies its independent-agent payoff with inclusive fitness.
(Donaldson-Matasci
et al., 2010). Inspected
version; accessed
2026-10-16.
Full text inspected. Fitness value of environmental cues measured through improvements in
optimal long-term growth, with mutual-information relations under stated strategy and
fitness assumptions. Author-hosted published PDF inspected. Equality and bounds concern
the analyzed environmental-information structure and feasible strategies; they do not imply
every informative action improves reproduction or that the finite GNN controller attains an
optimum.
168

## Page 170

Source and version
Checked access and claim boundary
(Rivoire and Leibler,
2011). Inspected
version; accessed
2026-10-16.
Full text inspected. Population information value depends on inheritance, environmental
memory, and whether environmental signals are common or individually stochastic. Author
preprint inspected and journal metadata checked separately. Common-signal
mutual-information bounds need not survive independent individual sensing noise; expected
population dynamics omit discrete extinction events. The local finite simulation is not a
reproduction of this branching-process theory.
(Laland et al., 1999).
Inspected version;
accessed 2026-10-16.
Full text inspected. A 2-locus population genetic model of randomly mating diploid
individuals, with a locus that influences niche construction, a locus whose genotypes affect
fitness through resource frequency, and resource dynamics that combine niche construction
with independent renewal and depletion, shows that niche construction can generate
selection that fixes otherwise deleterious alleles, supports stable polymorphisms where none
are expected, and eliminates polymorphisms that would otherwise be stable. The PubMed
abstract describes a 2-locus model. The PMC page was read through a fetch tool, which
reported diallelic loci named E and A, random mating of diploid individuals, a
recombination rate r as a model parameter with figures drawn at free recombination, and
gamete frequencies tracked each generation. The PubMed full-text service returned no body
text, so the resource recursion and equations were not checked. The model is a diploid
population genetic model of discrete loci, not a quantitative-trait model. The
shared-resource study here implements ecological inheritance through a persistent resource
and inherited controller types, without diploid genotypes or recombination.
(Acar et al., 2008).
Inspected version;
accessed 2026-10-16.
Full text inspected. Engineered yeast switching-rate variants show different measured growth
advantages under different environmental schedules, motivating a stochastic-switching
comparator. Author-hosted published PDF inspected; supplementary material not inspected.
Figure 4 population ratios are calculated from growth histories rather than direct
mixed-population competition counts. These empirical results do not validate the
manuscript’s synthetic GNN controller.
(Campbell, 2016).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A hypothesis-and-theory interpretation of normalized
evolutionary selection as Bayesian inference. Publisher abstract and deposited Crossref
metadata inspected. A broad interpretive program, not an empirical demonstration that
arbitrary evolutionary processes implement organism-like generative models.
(Kussell and Leibler,
2005). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. A theoretical comparison of sensing and stochastic
phenotype switching in fluctuating environments, relating long-term growth to available
information. PubMed abstract and Crossref metadata inspected. Model-specific switching
optima are not measured parameters for the synthetic controller, and the full derivation was
not independently checked in this pass.
(Beaumont et al.,
2009). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Experimental bacterial evolution of stochastic phenotype
switching as a bet-hedging comparator to responsive sensing. Publisher abstract and
Crossref metadata inspected; full-text retrieval did not succeed. No experimental data or
fitted biological parameters are imported into the local model.
(Mustonen and Lässig,
2010). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Fitness flux distinguishes the selective contribution
accumulated along population histories from instantaneous fitness under drift, mutation, and
changing selection. PubMed abstract, accessible article overview, and Crossref metadata
inspected. Detailed fluctuation-theorem hypotheses have not been independently reproduced;
its sign statements are not a universal monotonic-fitness claim.
(Sella and Hirsh, 2005).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A statistical-physics analogy for a specified family of
evolutionary models and its stationary distributions and free-fitness interpretation. PubMed
abstract and Crossref metadata inspected. Original full-text request encountered an access
check. No general detailed-balance or physical-free-energy equivalence is inferred; the article
has a separately indexed erratum.
169

## Page 171

Source and version
Checked access and claim boundary
(Barton and Coe,
2009). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Population-state distributions and free-fitness and
entropy constructions for mutation, selection, and genetic drift. PubMed abstract and
Crossref metadata inspected. Used to distinguish ensemble distributions from
within-population frequencies; not as a verified transcription of every dynamical
approximation or a universal evolutionary objective.
(England, 2013).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A proposed lower heat-production bound for
self-replication in a system coupled to a thermal bath. Author-preprint abstract and
published-article Crossref metadata inspected; their dates differ. The chemical
reverse-process assumptions and later critiques must be retained; no metabolic quantity is
inferred for the local finite model.
(Kolchinsky, 2024).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A critique of a universal dissipation relationship based on
per-capita replication and decay, distinguishing reversal into reactants from decay into waste.
PubMed abstract and Crossref metadata inspected. Used for the stated challenge and
physical-process distinction rather than as a checked derivation of all thermodynamic
inequalities.
(Bruineberg et al.,
2022). Inspected
version; accessed
2026-11-05.
Full text inspected. A conceptual distinction between Markov blankets used in model-based
inference and their proposed use to demarcate real system boundaries. Author-hosted
publisher treatment inspected, particularly target-article section on inference with and
within a model. Final volume year is 2022 despite online publication in 2021. Commentaries
and replies express differing positions; the critique is not a blanket empirical refutation of
active-inference controllers.
(Bruineberg et al.,
2018). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. A proof-of-principle active-inference simulation of joint
agent-environment adaptation and niche construction. PubMed and publisher abstracts and
Crossref metadata inspected. Simulated joint adaptation does not identify inherited
ecological state or empirical fitness in the local fixed-environment model.
(Constant et al., 2018).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A variational interpretation of niche construction and
ecological inheritance connecting evolutionary and situated-learning perspectives. PubMed
abstract and Crossref metadata inspected. The article develops theoretical integration; it
does not independently establish that a fixed-world active-inference controller implements
ecological inheritance.
(Nozoe et al., 2017).
Inspected version;
accessed 2026-11-05.
Full text inspected. A genealogical framework for chronological versus retrospective
sampling, phenotypic fitness landscapes, and selection in single-cell histories. Publisher
full-text introduction and sampling motivation inspected with Crossref metadata. The
authors explicitly distinguish correlation from causal relationships driving selection.
Supplemental analyses and experimental data have not been reanalyzed; the finite
binary-tree illustration is independently stated.
(Kobayashi and
Sughiyama, 2015).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A path-based population-dynamics formulation relating
forward and backward histories, phenotype switching, fitness loss, and environmental signals.
Author-preprint abstract, PubMed identity, and Crossref metadata inspected. Model-specific
fluctuation relations have not been rederived or checked against a downstream Lean target;
no universal physical dissipation identity is inferred.
(Fields et al., 2024).
Inspected version;
accessed 2026-11-05.
Full text inspected. A quantum-information-theoretic account distinguishing thermodynamic
resource flows from variational free energy and examining their constrained relationship.
Selected full-text theoretical sections and Crossref metadata inspected. Its physical-partition
and quantum-information assumptions are not supplied by the finite population model; no
metabolic calibration or universal rate-dissipation identity is imported.
(Csillag et al., 2025).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A computational construction in which selection for
collective Bayesian estimation supports emergent Darwinian dynamics among
representational units. PubMed abstract, publisher-indexed passages and Crossref metadata
inspected. Neural and prebiotic implementations remain proposed applications;
finite-population particle-filter correspondences require the stated algorithm and sampling
structure.
170

## Page 172

Source and version
Checked access and claim boundary
(Eckert et al., 2024).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Biochemical network models reproduce single-stimulus
habituation hallmarks through feedback motifs, timescale separation and memory-variable
reversal. PubMed abstract, author-hosted article summary and Crossref metadata inspected.
This is mathematical modeling, not new evidence of inherited Bayesian parameters or a
reproduction mechanism; simulations and supplementary analyses were not rerun.
(Lee et al., 2024).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A learning-cost model relates optimal memory to
environmental persistence and models how resource ownership changes stabilizing versus
destabilizing niche-construction strategies. Publisher and author-hosted abstract, selected
scaling passages and Crossref metadata inspected. Reported scaling and game-theoretic
conclusions depend on specified learning costs, environmental dynamics and resource access;
no parameter fit is transferred.
(Knafo et al., 2026).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. A model of within-lifetime Bayesian learning and genetic
assimilation is paired with a predictive cue-stress conditioning assay in the unicellular
holozoan Capsaspora owczarzaki. Publisher abstract, article identity, methods headings,
linked data availability and Crossref metadata inspected. No raw data or code were
reanalyzed; the conditioning contrast alone does not identify inherited parameter
transmission or validate this project’s FEP controller.
(Friston et al., 2026).
Inspected version;
accessed 2026-11-05.
Full text inspected. A discrete active-inference simulation adds expected information gain
about model structures and uses Bayesian model reduction to improve selective data
acquisition. Publisher-indexed introduction, results and discussion passages, the author
preprint abstract and published Crossref identity inspected. The categorical world model
and constrained hypothesis family are assumed; no biological fitness, open-ended model
discovery or neurobiological validation is established.
(Waade et al., 2025).
Inspected version;
accessed 2026-11-05.
Full text inspected. A simulated multi-agent bandit task and parameter-estimation
methodology characterize nontrivial relations between individual and emergent group-level
generative models. Publisher abstract, selected full-text methods and discussion, and
Crossref metadata inspected. The constructed collective has specified blanket assumptions;
predictive group modeling does not establish group reproduction, causal group fitness or a
biological transition in individuality.
(Sweeney et al., 2026).
Inspected version;
accessed 2026-11-05.
Full text inspected. A structured review develops conditional discrete-time correspondences
between expected free energy and decision-theoretic, information-theoretic and control
objectives. Publisher-indexed scope, notation and theoretical passages plus Crossref
metadata inspected. Final issue year is 2026 despite online publication on 2025-12-19. The
review excludes continuous-time FEP, physical blanket identification, parameter novelty and
precision updating, and creates no new empirical data.
(Active Inference
Institute, 2023).
Inspected version;
accessed 2026-11-05.
Full text inspected. Controlled vocabulary source citation for the actual opaque term IDs
used by the curated ontology concordance. Current CITATION.cff, canonical source and
oﬀicial Zenodo metadata inspected. The archival record labels its version 2023 while the
source content release is v5; current schema-v2 code changes and their Git revision are
recorded separately. Vocabulary membership does not certify semantic equivalence or
biological truth.
(Harris et al., 2020).
Inspected version;
accessed 2026-11-05.
Metadata inspected. NumPy array programming infrastructure used for numerical
representations and computations. Oﬀicial software citation page and Crossref identity
record inspected. 2020 article and recommended project citation identify the software
foundation; the exact installed release and local numerical validation are recorded separately.
(Virtanen et al., 2020).
Inspected version;
accessed 2026-11-05.
Metadata inspected. SciPy scientific computing algorithms and library infrastructure
supporting numerical work. Oﬀicial software citation page and Crossref identity record
inspected. The cited article describes SciPy 1.0. It does not establish behavior of every later
algorithm or certify this project; installed release, algorithm choices and validation are
separate.
171

## Page 173

Source and version
Checked access and claim boundary
(Hunter, 2007).
Inspected version;
accessed 2026-11-05.
Metadata inspected. Matplotlib visualization software used to produce project figures.
Oﬀicial software citation page and Crossref identity record inspected. The foundation article
is retained alongside the independently recorded modern version; citing it does not validate
figure data, scientific claims or every later rendering behavior.
(Taylor and Jonker,
1978). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Continuous and discrete reproductive strategy-frequency
dynamics for matrix games, with distinctions between dynamical stability and evolutionarily
stable strategies. Publisher-indexed abstract and oﬀicial Crossref identity metadata
inspected; direct publisher retrieval returned HTTP403, and the full text was not inspected.
The citation supports the evolutionary-game framework; the stated payoff matrix, conserved
product and cycling witness are established separately by the local derivation and numerical
checks. No empirical biological calibration is attributed to this paper.
(von Bertalanffy, 1950).
Inspected version;
accessed 2026-11-05.
Metadata inspected. Historical bibliographic placement of an original general-system-theory
program. Primary publisher bibliographic page and Crossref identity inspected. The
publisher full text was not accessible; this citation supplies historical orientation, not a
checked theorem, empirical result or universal law of biological organization.
(Kitano, 2002).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Author review framing systems biology around the
structure, dynamics and robustness of cellular and organismal function, with experimental
and computational requirements. Author abstract and primary bibliographic identity
inspected. This is a review and research program, not a new experiment or evidence that a
particular network, inference model or biological objective is correct.
(Waddington, 1942).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Original conceptual proposal connecting developmental
organization, coordinated environmental response and evolutionary interpretation. Primary
publisher-indexed abstract and DOI identity inspected; direct full-text retrieval met the
publisher access barrier. This conceptual communication is not used as experimental
evidence of genetic assimilation, Lamarckian transmission or inherited generative-model
parameters.
(Kauffman, 1969).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Random binary genetic-network models with ordered
modes, cycles and noise-driven transitions under specified connectivity assumptions.
Publisher-indexed author abstract and Crossref identity inspected. Binary genes, random
wiring and the modeled relationship to differentiation are idealizations; no empirical cell-type
count, measured regulatory network or universal developmental landscape is imported.
(Gardner et al., 2000).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Construction of an engineered bistable gene-regulatory
toggle in Escherichia coli with an accompanying theory of bistability. Primary
publisher-indexed abstract and metadata inspected; the full article and data were not
reanalyzed. The engineered circuit supports a concrete nonlinear mechanism, not an
identification of every cellular switch with Bayesian inference or an evolutionary fitness
optimum.
(Elowitz et al., 2002).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Engineered bacterial reporter experiments distinguish
intrinsic and extrinsic contributions to gene-expression variation. Author abstract in the
primary biomedical record and DOI metadata inspected. The reporter design and associated
decomposition assumptions are specific; no raw data were reanalyzed, and phenotypic
heterogeneity alone does not identify beliefs, inherited parameters or quantum dynamics.
(Gillespie, 1977).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Exact stochastic reaction sampling within a specified
spatially homogeneous chemical-kinetic model. Original author abstract indexed from a Rice
University-hosted paper, primary publisher metadata and Crossref identity inspected; direct
publisher retrieval returned HTTP403 and the academic PDF returned HTTP502. Full text
and derivation were not inspected. No algorithm benchmark, imported implementation or
exactness claim about arbitrary physical biology is supplied.
(Shen-Orr et al., 2002).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Detection of recurring transcriptional-regulatory network
motifs in Escherichia coli and analysis of candidate regulatory functions. Primary
publisher-indexed abstract, author list and article identity inspected. Motif interpretation
depends on the analyzed graph and comparison ensemble; topology alone does not establish
a causal mechanism, a Markov blanket, agency or a universal computational architecture.
172

## Page 174

Source and version
Checked access and claim boundary
(May, 1972).
Inspected version;
accessed 2026-11-05.
Full text inspected. Local equilibrium stability in ensembles of randomly coupled,
individually stabilized components, with distinct interaction-strength and connectance
assumptions. Publisher identity and selected derivation passages in an Institute of
Mathematical Sciences-hosted scan of the original article inspected. Randomness concerns
the interaction-matrix ensemble; the subsequent linearized dynamics are deterministic. No
numerical threshold is reproduced, and the ensemble result is not generalized to every food
web, nonlinear trajectory, resilience criterion or ecosystem.
(Horn and Jackson,
1972). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Generalized mass-action kinetics and complex balance as
a conditional thermodynamically structured class. Publisher summary and metadata
inspected; full text was not accessible. Complex-balanced conclusions do not apply to every
biochemical network or establish an identification with variational free energy.
(Varma and Palsson,
1994). Inspected
version; accessed
2026-11-05.
Abstract and metadata inspected. Stoichiometrically feasible metabolic fluxes and selection
of an optimum under an assumed objective. Publisher abstract and metadata inspected.
Flux balancing is a constrained metabolic model, not evidence that organisms infer a
posterior or universally maximize a selected objective.
(Bongard and Levin,
2023). Inspected
version; accessed
2026-11-05.
Full text inspected. Author-proposed polycomputing framework: a single substrate supports
multiple useful computations and observer interfaces. Open full text inspected, especially
the definition and observer-dependence sections. This is a conceptual synthesis, not an
empirical demonstration that every biological process computes or that polycomputing
requires quantum dynamics.
(Xu et al., 2021).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. In-vitro magnetic sensitivity of European-robin
cryptochrome photochemistry and mutation-dependent radical-pair contributions. Author
abstract and indexed bibliographic metadata inspected; full article was not available through
the publisher tool. Isolated-protein photochemistry does not by itself establish an in-vivo
navigational causal chain, quantum cognition, or universal quantum control of evolution.
(Wang et al., 2014).
Inspected version;
accessed 2026-11-05.
Full text inspected. Quantum-probability question-order model and the tested QQ equality
under specified sequential-question conditions. Open primary full text inspected. Effective
Hilbert-space modeling and order effects do not establish physical coherent quantum
computation in a brain, and classical history-dependent comparators must be evaluated
separately.
(Lindblad, 1976).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Completely positive dynamical semigroups and the
generator form for a class of Markovian open quantum dynamics. Publisher abstract and
metadata inspected; full text was not accessible. The downstream diagonal
stochastic-channel construction is an elementary stated embedding, not a new proof of the
general generator theorem or biological quantum evidence.
(Preskill, 2018).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Quantum-computing hardware and algorithmic
opportunities constrained by gate noise and the need for fault tolerance. Author arXiv
abstract and journal identity inspected. Dated perspective is used for the
hardware-versus-model distinction, not current device counts, a demonstrated speedup, or
biological quantum computation.
(Barrett, 2007).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. Operational probabilistic frameworks containing classical,
quantum, and other state/effect theories with explicit composition assumptions. Primary
journal abstract and author preprint metadata inspected. Mathematical post-quantum
alternatives do not establish their physical realization or an empirical post-quantum biology.
(National Institute of
Standards and
Technology, 2024).
Inspected version;
accessed 2026-11-05.
Abstract and metadata inspected. ML-KEM is a lattice-based key-encapsulation standard
intended to resist quantum-computer adversaries. Oﬀicial standard landing page, abstract,
and noted potential errata inspected. Post-quantum cryptography is an information-security
use of classical algorithms, not post-quantum physics or a biological inference mechanism; no
security deployment advice is given.
173

## Page 175

Source and version
Checked access and claim boundary
(Fisher, 1922).
Inspected version;
accessed 2026-11-06.
Full text inspected. Classical formulation of likelihood, statistical specification, estimation,
and suﬀiciency as retention of sample information about parameters. Original scan
inspected, especially definitions and sections on estimation and suﬀiciency. Historical claims
about maximum likelihood are not used as a universal finite-sample suﬀiciency theorem or as
Bayesian posterior normalization.
(Haldane, 1927).
Inspected version;
accessed 2026-11-06.
Full text inspected. Offspring-generating-function treatment of rare mutant survival and
extinction, alongside mutation–selection frequency equations. Original Part V inspected in
the Haldane archive, printed pages838–844. Rare-lineage assumptions and the special
offspring distribution matter; no universal establishment probability or extinction prediction
is transferred to expected-abundance examples.
(Kimura, 1955).
Inspected version;
accessed 2026-11-06.
Full text inspected. Continuous-model analysis of neutral random genetic drift and
allele-frequency moments under explicit population assumptions. Original pages144–145
inspected from PMC scans. Random mating, nonoverlapping generations, absence of
selection, migration and mutation, and large effective population approximation delimit the
treatment; the present work does not reproduce its spectral solution.
(Shahshahani, 1979).
Inspected version;
accessed 2026-11-06.
Metadata inspected. Historical bibliographic provenance of a mathematical framework
devoted to linkage and selection. Publisher-deposited Crossref identity verified; AMS
full-text endpoints returned access challenges. No metric formula, natural-gradient identity,
linkage theorem, or extension to mutation and games is attributed from unread text.
(Kullback and Leibler,
1951). Inspected
version; accessed
2026-11-06.
Metadata inspected. Historical bibliographic provenance of the information-and-suﬀiciency
article. Publisher-deposited Crossref identity verified; Project Euclid responses exposed an
access iframe rather than the article. Present divergence formulas are derived in the
manuscript and grounded in separately inspected primary mathematics, not attributed
theorem-by-theorem to this unread text.
(Csiszár, 1975).
Inspected version;
accessed 2026-11-06.
Full text inspected. Support-sensitive relative entropy, minimum-discrimination projection
onto convex distribution sets, and conditional projection existence. Original printed
pages146–149 inspected in the MIT-hosted scan. Divergence is not a metric; projection
existence has convexity, closure and finite-divergence hypotheses. These results do not make
every biological trajectory an information projection.
(Jaynes, 1957).
Inspected version;
accessed 2026-11-06.
Full text inspected. Maximum-entropy probability assignment as inference from partial
information, distinguished from physical specification of states and properties. Original
printed pages620–622 inspected in the author archive; publisher metadata checked. This
supplies a statistical inference principle, not a biological law of entropy maximization or a
derivation of this manuscript’s expected-free-energy policy.
(Blackwell, 1953).
Inspected version;
accessed 2026-11-06.
Abstract and metadata inspected. Comparison of observational experiments through
decision problems, including weaker comparisons based on restricted decision classes.
Original abstract inspected as reproduced in the Blackwell collected-paper archive; Crossref
identity verified. Full paper inaccessible. No general comparison theorem, output-divergence
theorem, or complete decision ordering is claimed to have been formalized here.
(Cohen, 1966).
Inspected version;
accessed 2026-11-06.
Abstract and metadata inspected. Classical annual-plant model balancing germination and
retained dormant seeds under random reproductive yield and seed viability. Publisher
abstract and bibliographic metadata inspected; full text not accessed. The new synthetic
phenotype-switching model neither reproduces the seed-bank model nor establishes its
optimal strategy, empirical parameters, or a common asymptotic growth exponent.
(Levins, 1962).
Inspected version;
accessed 2026-11-06.
Abstract and metadata inspected. Fitness-set approach relating environmental heterogeneity
and niche-specific fitness to specialization, generalism and population composition. Publisher
abstract and bibliographic metadata inspected; full text not accessed. Exact trade-off
conditions and adaptive-function formulas are not imported, and the present finite switching
example is not a replication of the original model.
174

## Page 176

Source and version
Checked access and claim boundary
(Mori, 1965).
Inspected version;
accessed 2026-11-06.
Abstract and metadata inspected. A generalized Langevin formulation of collective variables
with damping, unresolved dynamics and statistical-mechanical response. Primary
publisher-indexed abstract and Crossref metadata inspected. Full derivation not accessed; no
finite-generator formula, fluctuation–dissipation identity or transport coeﬀicient is asserted
to have been reproduced locally.
(Polchinski, 1984).
Inspected version;
accessed 2026-11-06.
Abstract and metadata inspected. Cutoff-dependent effective Lagrangians and an exact
renormalization-group equation in the stated scalar-field setting. Primary publisher-indexed
abstract and Crossref metadata inspected; full article retrieval timed out. Supports a
contrast with finite-state dynamical aggregation, not a local implementation of
field-theoretic RG, a proof of criticality or a biological universality claim.
(Meshulam et al.,
2019). Inspected
version; accessed
2026-11-07.
Full text inspected. Phenomenological correlation-based coarse-graining of measured mouse
hippocampal activity, with activity-distribution, covariance-spectrum and
temporal-correlation scaling targets. The publisher-hosted accepted manuscript was read in
full through the web reader; the publisher abstract and Crossref metadata verify the
publication identity. The accepted manuscript reports scaling evidence and a suggested
nontrivial fixed-point interpretation, not an autonomous Markov generator for all initial laws
or a universal neural criticality theorem. Raw recordings, supplementary analyses and
original code were not reanalyzed. Direct host retrieval of the accepted PDF returned HTTP
403, so no local PDF byte hash is asserted.
(Price, 1972b).
Inspected version;
accessed 2026-11-07.
Full text inspected. Price’s derivation separates the selection component of the rate of
change in fitness from the remaining change and identifies that component with additive
genetic variance. University-hosted original article inspected, especially Section 2 and
Equations 2.1–2.3. Wiley verifies the journal, year, pages and DOI. The manuscript
compares this result with a distinct finite fixed-weight identity on the parental carrier.
(Shalizi and
Crutchfield, 2001).
Inspected version;
accessed 2026-11-07.
Full text inspected. For the specified stationary observational process, causal states group
past histories with identical conditional future laws. Author manuscript inspected, especially
Section IV.A, Equation 17 and the predictive suﬀiciency result in Section V. Springer verifies
the publication identity and pagination. Comparison of a finite-history approximation with
the manuscript’s fixed abundance bins is prospective.
(Tagkopoulos et al.,
2008). Inspected
version; accessed
2026-11-07.
Full text inspected. Laboratory evolution under a changed temporal relation between
temperature and oxygen partially decoupled correlated transcriptional responses in E. coli.
Author manuscript inspected, especially the bioreactor experiment and Figures 5–6. The
laboratory evolution result concerns the assayed transcriptional responses. The paper
separately simulates regulatory networks and does not fit the active inference controller used
here.
(Mitchell et al., 2009).
Inspected version;
accessed 2026-11-07.
Full text inspected. Microbial exposure experiments used directional responses, cue
specificity and growth readouts to evaluate anticipatory regulation under ordered
environmental changes. Author-hosted publisher PDF inspected, especially the E. coli
lactose-to-maltose assays and Figures 2–3. The evidence is specific to the tested organisms,
exposures and growth measurements. The proposed comparison with a cue-conditioned
controller is separate.
(Merilä et al., 2001).
Inspected version;
accessed 2026-11-07.
Abstract and metadata inspected. In monitored collared flycatchers, average fledgling
condition declined while animal-model estimates of mean breeding value for condition
increased. The original abstract and publication metadata support the reported opposing
trends. Breeding values are model estimates. The manuscript does not reproduce the
pedigree analysis or treat environmental deterioration as an experimentally identified cause.
(Bassar et al., 2010).
Inspected version;
accessed 2026-11-07.
Full text inspected. Replicated common-garden mesocosms tested how guppy phenotype and
density affect ecosystem structure and function. Coauthor-lab publisher PDF and PubMed
metadata inspected. The experiment supplies a measured organism-to-environment link.
The proposed resource-transfer test and its use to assess subsequent reproduction are
separate extensions.
175

## Page 177

Source and version
Checked access and claim boundary
(Zhang et al., 2025).
Inspected version;
accessed 2026-11-07.
Full text inspected. Human contextual bandit choices were compared across an active
inference model and specified model-free and model-based reinforcement learning models.
Model recovery was separately assessed with synthetic choices. Version of Record inspected,
especially the behavioral model comparison and Appendix 1 model recovery. The reported
fit is relative to the chosen models and task. It establishes neither an evolutionary
mechanism nor a general advantage over reinforcement learning.
(Hadfield et al., 2010).
Inspected version;
accessed 2026-11-07.
Full text inspected. Analytical and simulation results show how prediction error and
dependence among estimated breeding values can distort evolutionary trend tests.
Reanalyses use data on Soay sheep and great tits. Publisher metadata and the original
article PDF mirrored at https://gwern.net/doc/genetics/selection/natural/2010-hadfield.pdf
were inspected. The reanalyses do not use the collared flycatcher dataset. The article
motivates uncertainty-aware tests for proposed inherited controller traits.
(Maamar et al., 2007).
Inspected version;
accessed 2026-11-08.
Full text inspected. Reducing noise in expression of the competence regulator comK reduced
the fraction of Bacillus subtilis cells entering competence in the tested setting. The author
manuscript, especially Figure 4 and its noise-reduction intervention, and PubMed publication
metadata were inspected. The experiment links fluctuation to the assayed cell-state
transition. It does not test a generative controller or show how the transition affects fitness.
(Blount et al., 2012).
Inspected version;
accessed 2026-11-08.
Full text inspected. Genomic reconstruction and expression assays connect an evolved
promoter-capture duplication to aerobic expression of the citrate transporter and the initial
citrate-use phenotype in an experimental E. coli population. The author-hosted publisher
PDF, especially Figure 2 and the genomic reconstruction and expression experiments, and
PubMed metadata were inspected. The first weak citrate-use phenotype and subsequent
refinement are distinct stages. This result identifies a regulatory mechanism in the
experimental lineage.
(Faigenbaum-Romm
et al., 2025). Inspected
version; accessed
2026-11-08.
Full text inspected. The Microcolony-seq study traces persistent bacterial phenotypic states
from single founders. In tested enteropathogenic E. coli cultures, the expression and growth
bimodality reset at stationary phase, and PerABC overexpression impaired that reset.
Open-access version of record inspected, especially Figures 1–2 and the stationary-phase
perturbations. The claim concerns the tested enteropathogenic E. coli states. The
magnitude and duration of persistence depend on the assay and growth conditions.
(Schuetz et al., 2012).
Inspected version;
accessed 2026-11-08.
Full text inspected. Isotope-derived bacterial flux distributions are compared with a modeled
trade-off surface involving biomass yield, energy yield and resource allocation. The
remaining flexibility motivates a proposed trade-off with flux adjustment across
environments. The publisher PDF hosted by a coauthor institution and PubMed metadata
were inspected, especially Figures 1–4. The surface depends on the reaction constraints and
selected objectives. Its agreement with measured fluxes does not identify a general scalar
biological objective.
(Tkačik et al., 2008).
Inspected version;
accessed 2026-11-08.
Full text inspected. Measured Bicoid–Hunchback input–output relations and noise support
comparison of mutual information with the capacity of a specified transcriptional channel.
Full article and coauthor-hosted publisher PDF inspected, especially the Bicoid–Hunchback
comparison. The calculations use a single-input, single-output channel and a noise model.
They do not identify a downstream recognition or action policy.
(Abreu et al., 2024).
Inspected version;
accessed 2026-11-08.
Full text inspected. Barcoded yeast competition assays show prior-phase dependence of
phase-specific fitness. Opposing deviations from static-condition predictions can partly
cancel across a whole fluctuation cycle. Publisher metadata and the first author’s
version-of-record PDF were inspected, especially Figures 2–4 and the static-condition
comparison. Candidate lag-time and sensing mechanisms are separately proposed. The
result concerns fitness estimates under the tested schedules.
176

## Page 178

Source and version
Checked access and claim boundary
(Yoshida et al., 2003).
Inspected version;
accessed 2026-11-08.
Full text inspected. Chemostat experiments compared rotifer–algal population cycles under
single- and multiple-clone algal treatments. Multiple-clone cultures exhibited longer cycles
and predator–prey abundances closer to opposite phases. Publisher record and a
university-hosted copy of the article inspected, especially Figures 2–3 and the experimental
design. 4 multiple-clone trajectories came from an earlier experiment, and a new parallel
multiple-clone trial checked the comparison with the new single-clone trials.
(Longman and
Sanford, 2025).
Inspected version;
accessed 2026-11-08.
Full text inspected. Dogwhelks reared under different prey treatments differed in drilling
performance. The diet-treatment groups produced minimal differences in mussel-bed
succession after a year of outplanting. Open-access version of record inspected, including the
diet-rearing and outplanting experiments. The weak community response is specific to the
tested traits, conditions and observation interval. The design does not establish the genetic
basis of the treatment differences.
(Walsh et al., 2012).
Inspected version;
accessed 2026-11-08.
Full text inspected. Common-garden Daphnia clones from contrasting lake types differed in
mesocosm population growth and the timing and rate of algal depletion. Equal-density
grazing trials detected no lake-type effect. Net primary production differences were not
statistically detectable in the later observation period. Author-hosted published article
inspected, including Methods, Results, Figure 1 and Table 1. Print issue verified against
PubMed. Lake-type origin does not isolate an individual genetic effect, and the mesocosms
do not directly test a full feedback loop or the active-inference mechanism.
(Rice, 2008). Inspected
version; accessed
2026-11-08.
Full text inspected. For random offspring output, stochastic Price accounting distinguishes
expected realized relative contribution from normalization of expected absolute output.
Published original PDF inspected, including the expected-relative-fitness discussion and
Methods. Its expectation conditions on avoiding extinction. The example with distinct
lineages in this manuscript is an independently derived illustration.
(Bollback et al., 2008).
Inspected version;
accessed 2026-11-08.
Full text inspected. Single-locus temporal likelihood separates an underlying diffusion from
binomial observations to estimate effective size and selection from sampled allele frequencies.
Published Methods, application results and limitations inspected. The reported model uses a
diallelic locus, codominance, panmixia and no recurrent mutation in its applications. Weak
information about effective size in nearly deterministic trajectories limits joint identification.
(Morrissey et al., 2012).
Inspected version;
accessed 2026-11-08.
Full text inspected. Pedigree-based analysis of 4 Soay sheep morphological traits compares
breeder-equation predictions with direct additive genetic covariance estimates. Predictions
for adult weight and hind-leg length differ qualitatively. Author-hosted published article
inspected, including Tables 3 and 5, Figure 1 and Discussion. Genetic-covariance estimates
are uncertain, and the observational comparison does not identify the causal source of
disagreement. Archived data were not reanalyzed.
(Buffalo and Coop,
2020). Inspected
version; accessed
2026-11-08.
Full text inspected. Reanalysis of experimental selection data corrects for sampling noise
and uses temporal and replicate covariances to detect patterns consistent with linked
selection. Published Results and Materials and Methods inspected. The selected data are
laboratory and artificial selection experiments. Migration or unmodelled population
structure can complicate attribution in wild populations.
(Holling, 1959).
Inspected version;
accessed 2026-11-08.
Full text inspected. Search and handling time give a saturating per-consumer intake curve
under the conditions of the disc equation. The paper also uses independent measurements to
distinguish mechanisms that can produce similar intake curves. Published full text inspected,
including equations 1–4 and the tactile and auditory experiments. The present binary
resource transition is a different estimand and is not a fit of the Holling curve.
(Matthews et al.,
2016). Inspected
version; accessed
2026-11-08.
Abstract and metadata inspected. In common-garden aquatic mesocosms, adult stickleback
ecotypes differed in their environmental effects, and adult-conditioned environments affected
juvenile stickleback survival and growth. Published abstract and bibliographic record
verified. The resource-reset arm and explicit reproductive census are prospective tests. No
study data are used to fit the synthetic ecosystem.
177

## Page 179

Source and version
Checked access and claim boundary
(Simons, 2009).
Inspected version;
accessed 2026-11-08.
Full text inspected. A field manipulation of germination timing in Lobelia inflata estimated
fluctuating survival selection across 70 intervals over 5 seasons. The estimated variation
could account for observed germination-time diversification in the stated model. The
experiment concerns a plant germination trait and survival under field conditions. It neither
fits the present switching model nor estimates cue value or lifetime reproduction for that
model.
(Metz et al., 1992).
Inspected version;
accessed 2026-11-08.
Full text inspected. Fitness can be formulated through the growth or invasion of an initially
rare mutant in the ecological context set by residents. Published full text inspected,
including the varying-environment matrix formulation and its constant-environment
specialization. A constant mutant projection is a boundary case, and invasion fitness is not
estimated by the current fixed-census model.
(Fisher, 1918).
Inspected version;
accessed 2026-11-08.
Abstract and metadata inspected. Fisher linked biometric variation and resemblance among
relatives to a particulate Mendelian inheritance model and used variance to separate sources
of variation. Cambridge publisher extract and University of Adelaide Fisher archive
metadata inspected. The archival date is 1918 and the current Cambridge issue metadata
gives 1919. Family resemblance alone does not establish a causal inherited parameter in a
new system.
(Cannings, 1974).
Inspected version;
accessed 2026-11-09.
Full text inspected. Exchangeable reproduction in fixed-size haploid populations, with
Wright sampling and a discrete Moran comparison as distinct cases. Original Cambridge
PDF inspected, including the introduction and sections 3.1–3.2. The study uses this class to
distinguish exchangeability from independent replacement and does not reproduce the
spectral analysis.
(Kimura, 1962).
Inspected version;
accessed 2026-11-15.
Full text inspected. Distinguishes fixation by a prescribed horizon from eventual fixation in a
diffusion model. Original article scan inspected at printed pp. 713–715. Its small
per-generation change approximation differs from the exact finite census calculation here.
(Kimura and Ohta,
1969). Inspected
version; accessed
2026-11-15.
Full text inspected. Defines mean time to fixation conditional on eventual fixation, with
losses excluded. Original article inspected at printed pp. 763–764. The diploid diffusion
computations and numerical simulations are outside the finite haploid witness.
(Doob, 1957).
Inspected version;
accessed 2026-11-15.
Full text inspected. Historical source for harmonic conditioning of Markov paths. Read
sections 4 and 5 of the original article. The cited process is continuous and the discrete
recursion in this manuscript is derived directly.
(Zhao et al., 2013a).
Inspected version;
accessed 2026-11-15.
Full text inspected. Derives how conditioning on fixation by a deadline changes inferred
trajectories in a diffusion description. Inspected the conditional-law argument and Appendix
A. The finite neutral control in this manuscript uses its own exact parameters.
(Zhao et al., 2014).
Inspected version;
accessed 2026-11-15.
Abstract and metadata inspected. Establishes exact simulation of discrete Wright–Fisher
trajectories for a fixed initial and terminal state and time. Original abstract and metadata
inspected. The reported 3-individual example is an independently derived analytical control.
(Shafiey and Waxman,
2017). Inspected
version; accessed
2026-11-15.
Abstract and metadata inspected. Establishes an exact transformed process for eventually
fixing Wright–Fisher trajectories. Original abstract and metadata inspected. The neutral
binomial specialization in this manuscript is derived directly.
(Zhao et al., 2013b).
Inspected version;
accessed 2026-11-09.
Full text inspected. Separates the discrete Wright–Fisher count distribution from its
diffusion approximation, and retains boundary probability when fixation and loss are
possible. Original article passages on the Wright–Fisher process, diffusion and boundary
masses inspected. The present finite chain neither uses their diffusion solver nor transfers
absorption claims to recurrent mutation.
(Heywood, 2005).
Inspected version;
accessed 2026-11-09.
Abstract and metadata inspected. The author’s Price-based partition distinguishes a linear
parent–offspring regression contribution from several transmission and residual contributions.
The author’s abstract and 2005 issue metadata were inspected. The local conditional-mean
decomposition is independently derived and does not reproduce Heywood’s 5-component
partition.
178

## Page 180

Source and version
Checked access and claim boundary
(Henshaw et al., 2020).
Inspected version;
accessed 2026-11-09.
Full text inspected. Uses specified causal pathways to distinguish the reasons traits covary
with fitness and to partition predicted inherited response. Original abstract and
causal-methods passages were inspected. Pathway estimates depend on a causal model and
its assumptions. No pathway is estimated from the present synthetic covariances.
(Lewontin and Cohen,
1969). Inspected
version; accessed
2026-11-09.
Abstract and metadata inspected. Contrasts arithmetic population size expectations with
geometric growth in a model of randomly varying multiplicative reproduction. Original
abstract and issue metadata were inspected. Its assumptions about serial dependence and its
extinction interpretation are not imported into the shared Markov-environment construction.
(Ellner et al., 2011).
Inspected version;
accessed 2026-11-09.
Full text inspected. Extends eco-evolutionary partitioning to distinguish inherited trait
change from plasticity, population structure and direct environmental influences on an
ecological response. Original analytical overview and causal diagram were inspected. The
current resource process uses its own finite intervention contrasts and does not estimate their
decomposition on biological data.
(Loreau and Hector,
2001). Inspected
version; accessed
2026-11-09.
Abstract and metadata inspected. Introduces a Price-analogous partition of community
yield in biodiversity experiments, distinguishing selection from complementarity. Original
abstract and indexed issue metadata were inspected. The carrier is species yield against a
mixture baseline. No ancestry mechanism is identified by that yield partition, and the article
has a separate erratum.
(Shimizu et al., 2010).
Inspected version;
accessed 2026-11-09.
Full text inspected. Uses in vivo FRET responses to steps, ramps and oscillating stimuli to
characterize fast receptor signaling and slower adaptation feedback. Original Synopsis and
results inspected. The measured pathway response supports a kinetic comparator and does
not directly report recognition probabilities, policy values or reproduction.
(Levin, 1992).
Inspected version;
accessed 2026-11-09.
Full text inspected. Frames ecological prediction as a problem of linking variation and
processes across spatial, temporal and organizational scales. Original Ecological Society of
America article inspected in a university-hosted scan, including discussion of heterogeneity
and patchiness. The finite closure tests here are independently specified.
(Via and Lande, 1985).
Inspected version;
accessed 2026-11-14.
Full text inspected. Represents a trait expressed in 2 environments by genetically correlated
character states, compares hard and soft selection, and identifies singular genetic covariance
as a constraint. Original Evolution article inspected, including the character-state definition
and discussion of singular covariance. The single-generation Gaussian witness is
independently specified.
(Charmantier et al.,
2008). Inspected
version; accessed
2026-11-14.
Full text inspected. Uses individually marked great tits to relate changes in breeding date to
individual phenotypic plasticity across years. Original Science article inspected from a
course-hosted copy. Observed laying dates and temperature responses do not identify an
active-inference policy or a transmitted parameter.
(Leslie, 1945).
Inspected version;
accessed 2026-11-14.
Full text inspected. Develops age-class matrix projection from vital rates and relates the left
vector for the dominant root to age-specific contribution. A condensed example recovers the
dominant growth rate on a rescaled clock while changing the secondary modes. Original
Biometrika article inspected in full text, including section 9 on the dominant root and
section 15 on the condensed example. Preserving dominant growth under its example does
not establish exact closure for arbitrary stage aggregations.
(Engen et al., 2009).
Inspected version;
accessed 2026-11-14.
Full text inspected. Distinguishes reproductive-value-weighted growth from ordinary
headcounts in age-structured populations and derives a fluctuating-selection diffusion under
explicit hypotheses. Publisher PDF inspected, including the constant-environment
projection and its stochastic extension. The local age-value Price map is a finite
first-moment construction and does not invoke the diffusion approximation.
(Sjödin et al., 2005).
Inspected version;
accessed 2026-11-14.
Full text inspected. Distinguishes definitions of effective size and studies when stochastic
demographics admit a constant time rescaling to a standard coalescent. Publisher PDF
inspected, including the definitions and conditions for the coalescent effective size. The
manuscript derives an immediate pair probability and does not infer a cross-generation
scaling.
179

## Page 181

Source and version
Checked access and claim boundary
(Esposito, 2012).
Inspected version;
accessed 2026-11-14.
Full text inspected. Coarse-grained stochastic thermodynamics requires further conditions
on unresolved microstates; rapid within-mesostate thermalization supplies a recovery regime
for the studied reservoir model. Publisher abstract and author preprint, especially Sections
III and IV, inspected with publisher-linked erratum noted (10.1103/PhysRevE.86.049904).
This project infers no thermodynamic currents or entropy production from its projection
diagnostics.
(Grafen, 2015).
Inspected version;
accessed 2026-11-15.
Abstract and metadata inspected. Separates passive allele-frequency shifts owing to class
structure from selection and distinguishes 2 choices of class reproductive-value weighting.
Author abstract, publication metadata and accessible publisher introduction inspected. The
prose derivation uses a shared first-moment stage projection and does not invoke the genetic
theorem for arbitrary ploidies.
(Lion and Gandon,
2022). Inspected
version; accessed
2026-11-15.
Full text inspected. Derives a backward adjoint for time-dependent class reproductive values
in a periodic resident environment, separating the quality and abundance of classes.
Publisher article inspected, including the adjoint equation and its terminal-value
interpretation. The local finite endpoint comparison does not import the weak-selection,
periodic-attractor or invasion assumptions.
(Coulson and
Tuljapurkar, 2008).
Inspected version;
accessed 2026-11-15.
Full text inspected. Derives age-specific demographic accounting and applies it to measured
birth-weight stasis in red deer, with viability selection offset by parent–offspring trait
differences. Original journal PDF and publisher issue metadata inspected, including the
definitions of vital-rate terms and red deer interpretation. No field estimates are imported
into the synthetic cases.
(Borgstede, 2024).
Inspected version;
accessed 2026-11-15.
Full text inspected. Uses a class-structured extension of the Price equation to relate
within-individual behavioral episodes and demographic reproductive consequences. Publisher
PDF inspected, including the nested covariance construction and class-weighted fitness. Its
theoretical reinforcement treatment is distinct from the independently specified
cue-conditioned policy comparison.
(Morimoto, 1963).
Inspected version;
accessed 2026-11-15.
Abstract and metadata inspected. Historical Markov-process H-theorem formulated
independently of microscopic reversibility. Primary publisher abstract and metadata
inspected. The finite stationary relative-entropy bound and nested projection
counterexample are derived in the project.
(Ge and Qian, 2010).
Inspected version;
accessed 2026-11-15.
Full text inspected. A stationary-reference relative entropy supports a Lyapunov free-energy
quantity in the studied master-equation thermodynamics, with separate physical dissipation
and housekeeping terms. Publisher abstract and author manuscript arXiv:0911.3984v2
inspected, especially Sections II and III. The project reports dimensionless information in
nats and supplies no reservoir or energy-flow identification.
(Kacser and Burns,
1981). Inspected
version; accessed
2026-11-15.
Abstract and metadata inspected. Primary account defining the sensitivity of pathway flux
to enzyme activity and relating the control coeﬀicients across a metabolic system. The cited
result concerns pathway flux under its kinetic assumptions. Predicting organismal
performance or reproduction requires a separate quantitative relationship.
(Brem et al., 2005).
Inspected version;
accessed 2026-11-15.
Full text inspected. Primary expression-QTL analysis and isogenic comparison in
Saccharomyces cerevisiae, showing genetic-background dependence for a subset of transcript
phenotypes. The cross and comparison measured expression under the assayed conditions.
The study does not estimate reproductive outputs for the linked-locus witness.
(Lewontin and Kojima,
1960). Inspected
version; accessed
2026-11-15.
Full text inspected. Original linked 2-locus selection analysis using 4 gametic frequencies and
explicit recombination. The original joint selection–recombination analysis and the
manuscript’s deliberately separated haplotype stages make different model assumptions.
(Barton and Turelli,
1991). Inspected
version; accessed
2026-11-15.
Abstract and metadata inspected. Primary derivation of multilocus recursions and linkage
disequilibrium approximations when selection is weak relative to recombination. The
weak-selection approximation is tied to its dynamical assumptions. The witness uses exact
single-step calculations and does not estimate or assume linkage equilibrium.
180

## Page 182

Source and version
Checked access and claim boundary
(Powell, 1956).
Inspected version;
accessed 2026-11-15.
Full text inspected. Original derivation relating growth, age and generation-time
distributions, including the distinction between organisms extant at the census and their
immediate ancestors. The analytical population distributions use assumptions about growth
and culture conditions that Powell discusses. The manuscript’s realized finite-tree identity
has its own assumptions and uses no measured data from this source.
(Genthon and Lacoste,
2020). Inspected
version; accessed
2026-11-15.
Full text inspected. Equations 1–13 define forward and backward sampling of full lineage
trees and establish division-count reweighting and its relative-entropy consequence. The
cited form assumes complete survival to the observation time and a fixed number of
daughters at each division. The manuscript’s joint history normalizers and realized-tree
witness are evaluated separately.
(Genthon et al., 2023).
Inspected version;
accessed 2026-11-15.
Full text inspected. Primary analysis of complete and incomplete trees, with separate
comparisons for forward sampling of all lineages, forward sampling conditional on survival,
and retrospective sampling. The survival correction concerns defined tree observables.
Applying it with incomplete empirical tracking requires knowing the sampling design and
distinguishing biological losses from missed observations.
(White et al., 2000).
Inspected version;
accessed 2026-11-15.
Full text inspected. Sections II–III characterize exact lumpability in finite hidden Markov
settings, including state transitions and observation statistics, and derive reduced filters. A
mathematical filtering source. It does not establish biological measurement suﬀiciency and
does not supply the manuscript’s synthetic generator or error budget.
(Darroch and Seneta,
1965). Inspected
version; accessed
2026-11-15.
Abstract and metadata inspected. Original finite discrete-time absorbing-chain analysis of
quasi-stationary distributions and absorption. Cambridge publisher abstract and
bibliographic record inspected. The present finite-horizon likelihood and aggregation
calculations are independently derived and make no claim of convergence.
(Champagnat and
Villemonais, 2016).
Inspected version;
accessed 2026-11-15.
Abstract and metadata inspected. General absorbed Markov processes, conditional limiting
distributions and the distinct process conditioned to survive indefinitely under convergence
hypotheses. Author bibliography and preprint abstract inspected. The manuscript tests
finite deadlines and does not transfer asymptotic existence or convergence theorems to the
ecosystem.
(Lotfollahi et al., 2023).
Inspected version;
accessed 2026-11-15.
Full text inspected. Compositional perturbation autoencoder combining latent context and
perturbation effects, with held-out tests against measured single-cell transcriptional
responses. Generalization depends on the measured training conditions, covariates and test
split. Transcriptional prediction alone does not establish organismal regulation, survival or
reproductive success.
(Ahlmann-Eltze et al.,
2025). Inspected
version; accessed
2026-11-15.
Full text inspected. Primary comparison of single-cell neural models with simple baselines
for predicting transcriptome changes after measured single and combined genetic
perturbations under the reported benchmarks. The result applies to the evaluated models,
data splits, readouts and metrics. It is not a general performance ordering for all biological
learning tasks.
(Weinreb et al., 2018).
Inspected version;
accessed 2026-11-15.
Full text inspected. Primary derivation of nonidentifiabilities in single-cell snapshot
dynamics and population balance analysis under explicit process assumptions. Dynamics
and fate predictions depend on the observation design and additional constraints on the
state process. The article does not establish kinetic or causal mechanisms from arbitrary
static measurements.
(Kaplan and Meier,
1958). Inspected
version; accessed
2026-11-18.
Full text inspected. Observation limits and event indicators in classical right-censored
survival inference. Original article scan inspected at printed pages 457-458; publisher and
oﬀicial Crossref identity checked separately. The present finite known-law record
construction fits no product-limit estimator.
(Aalen and Johansen,
1978). Inspected
version; accessed
2026-11-18.
Full text inspected. Censored finite multistate observations, at-risk state counts and
transition-probability estimation. Published scan inspected at printed pages 141-143 through
https://gwern.net/doc/statistics/survival-analysis/1978-aalen.pdf. No DOI is asserted; the
guessed JSTOR-derived DOI returned 404 from the resolver and oﬀicial Crossref API. No
transition estimator is fitted here.
181

## Page 183

Source and version
Checked access and claim boundary
(Kemeny and Snell,
1976). Inspected
version; accessed
2026-11-18.
Full text inspected. The finite strong-lumpability criterion requires block transition sums to
agree across all starts within a source block. Theorem 6.3.2 inspected in the 1976 Springer
edition, a reprint of the 1960 volume. The source treats state aggregation. The manuscript
derives its marked transition extension separately.
(Baum et al., 1970).
Inspected version;
accessed 2026-11-18.
Full text inspected. Finite hidden Markov likelihood and forward and backward recursions
whose product gives the joint mass at an intermediate state. Published article scan
inspected, especially printed p. 168. The present known-law control uses the recursions
without iterative likelihood maximization.
(Lebreton et al., 1992).
Inspected version;
accessed 2026-11-18.
Full text inspected. Marked-animal studies model survival and recapture separately and use
encounter histories to evaluate biological hypotheses about demographic rates. Published
article scan and publisher DOI record inspected. Apparent survival can combine death and
permanent emigration when they cannot be distinguished by the sampling design.
(MacKenzie et al.,
2002). Inspected
version; accessed
2026-11-18.
Full text inspected. Repeated visits distinguish occupancy from imperfect detection under a
declared model. The likelihood design allows missing survey observations. Published scan
and publisher DOI record inspected. The independent-visit occupancy design does not
estimate the manuscript’s competing-exit or resource law.
(Pradel, 2005).
Inspected version;
accessed 2026-11-18.
Full text inspected. Multievent capture–recapture explicitly distinguishes the latent
biological state, missed detection and uncertainty in state assignment. Published article
inspected, especially Sections 2–4. The finite census example in this manuscript stipulates its
own observation likelihood and does not fit encounter histories.
(Fujiwara and Caswell,
2002). Inspected
version; accessed
2026-11-18.
Full text inspected. A stage-structured Markov likelihood permits uncertain encounter labels.
Estimated transitions and fertility terms are used to construct a population projection in a
North Atlantic right-whale application. Published article from the author’s archive and
publisher DOI record inspected. Transition probabilities alone generally do not specify
fertility or a demographic projection.
(Desprez et al., 2013).
Inspected version;
accessed 2026-11-18.
Full text inspected. A southern elephant seal study retains encounter histories with
unknown breeding states when estimating recruitment, survival and resighting. Open
published article inspected, including Methods and Results. The authors report that flexible
age-and-time recruitment was unidentifiable in the selected models and restrict this
component to an identifiable age-dependent form.
(Lincoln, 1930).
Inspected version;
accessed 2026-11-21.
Full text inspected. The historical circular proposed using the fraction of recovered
waterfowl carrying a band to connect banding returns with total abundance. USDA circular
scan inspected, especially the postulate on printed page 2. The example here uses paired fate
reports on a known cohort roster.
(Fienberg, 1972).
Inspected version;
accessed 2026-11-21.
Abstract and metadata inspected. A multinomial encounter-history model uses an
incomplete contingency table and extrapolates a fitted log-linear model to its unseen cell.
Publisher abstract and metadata inspected. The paper estimates an unobserved population
count, whereas the finite census example specifies the cohort roster and leaves cause
assignments unresolved.
(Nichols et al., 2000).
Inspected version;
accessed 2026-11-21.
Full text inspected. Avian point counts use a designated primary and secondary observer to
estimate detection probability separately from abundance. Published article scan and USGS
bibliographic record inspected. The primary observer announces detections to the secondary
observer. The independent-read control in the manuscript has a distinct observation
protocol.
(Otis et al., 1978).
Inspected version;
accessed 2026-11-21.
Full text inspected. Closed-population field design distinguishes demographic closure from
temporal variation, behavioral response to capture and individual heterogeneity in detection.
The original monograph’s inspection covers the Study Design Considerations chapter in the
author’s archive. The paired synthetic design requires a fixed cohort state rather than
capture and release of individual animals.
182

## Page 184

Source and version
Checked access and claim boundary
(Link, 2004).
Inspected version;
accessed 2026-11-21.
Full text inspected. Examples show that closed-population size can be nonidentifiable across
heterogeneous detection laws even when individual detection probabilities are bounded away
from zero. Published note inspected, including the first example with identical observed
frequency probabilities. The manuscript constructs a separate finite example for
cause-specific forecasts on a known cohort.
(Aleshin-Guendel
et al., 2024). Inspected
version; accessed
2026-11-21.
Full text inspected. The multiple-systems framework separates a model for observed
histories from the identifying assumption that links those histories to unseen cases. Full
author preprint archived by the NSF and published metadata inspected. The paper develops
population-size sensitivity analyses. Here the roster and the number of misses are known and
only their causes are latent.
(Sun et al., 2023).
Inspected version;
accessed 2026-11-21.
Full text inspected. Bounds on pairwise capture dependence support partial identification
and confidence intervals for total population size. Full author preprint and journal issue
metadata inspected. The journal issue is dated 2023. Our sharp deterministic bounds
concern a cause forecast under fixed total exit mass and do not implement the paper’s
confidence procedure.
(Volterra, 1926).
Inspected version;
accessed 2026-11-23.
Full text inspected. Early continuous-time model of interacting species and conditions for
predator–prey fluctuations. Publisher metadata and a scan of the article were inspected.
The deterministic idealization is a classical interaction baseline; no identification with the
manuscript’s finite resource model is asserted.
(Levins, 1966).
Inspected version;
accessed 2026-11-23.
Full text inspected. Historical argument for choosing population models and idealizations
with a biological question and its intended use in view. Original article in a JSTOR scan,
stable identifier 27836590; the manuscript uses the methodological framing without asserting
a universal trade-off theorem.
(Li et al., 2026).
Inspected version;
accessed 2026-11-23.
Full text inspected. Benchmarks unseen interventions, combinatorial interventions, and
transfer across cell types; scores based on overall expression and response-specific or
distributional targets answer different questions. Findings concern the evaluated models,
datasets and tasks. Predictive transcriptional accuracy does not itself identify population or
demographic mechanisms.
(Weinreb et al., 2020).
Inspected version;
accessed 2026-11-23.
Full text inspected. Mouse hematopoietic cell measurements link state to clonal fates and
reveal some fate biases not recovered from transcriptomes alone. Clonal and transcriptomic
data concern the reported differentiation system. They inform study design and do not
identify the manuscript’s synthetic transitions.
(Scherer et al., 2025).
Inspected version;
accessed 2026-11-23.
Full text inspected. Naturally occurring somatic epimutations used for lineage tracing in
native mouse and human hematopoiesis, alongside separable methylation readouts of
differentiation state. The retrospective clone markers and their validation concern
hematopoiesis. They do not establish organism-level transmission or causality of the
observed clone expansions.
(Friston et al., 2009).
Inspected version;
accessed 2026-11-23.
Full text inspected. Early computational action and perception model using variational
free-energy minimization under an explicit generative model; a precursor of later
active-inference formulations of action. Historical precursor with computational illustrations
and its own control construction. It predates the expected-free-energy formulation with
epistemic value, cited separately, and does not establish equivalence to biological fitness.
(Nuijten et al., 2026).
Inspected version;
accessed 2026-11-23.
Abstract and metadata inspected. Derivation distinguishes planning-as-inference objectives
by entropy corrections and derives a message-passing representation under its conventions.
Publisher proceedings abstract and bibliographic metadata were checked. Evaluation is on
grid worlds; the citation supports an objective distinction without a biological validation
claim.
(Bitter et al., 2024).
Inspected version;
accessed 2026-11-23.
Full text inspected. Dense temporal sampling of genomic allele frequencies across replicated
Drosophila field mesocosms reveals short-interval variation in inferred selection. Selection is
inferred in replicated field conditions; the paper does not identify the manuscript’s
count-only or observation-conditioned Wright–Fisher kernels.
183

## Page 185

Source and version
Checked access and claim boundary
(Fortuna et al., 2026).
Inspected version;
accessed 2026-11-23.
Abstract and metadata inspected. Multistate capture–mark–recapture estimates
direction-dependent juvenile survival after switches between migratory and resident
phenotypes. Institutional version-of-record landing page and PubMed abstract and metadata
checked. Survival is a fitness component and is not itself an estimate of breeding-value
change or complete lifetime fitness.
(Han et al., 2026).
Inspected version;
accessed 2026-11-23.
Abstract and metadata inspected. Pedigreed male field crickets provide a design to study
age-related changes in genetic and nongenetic components of correlations between aggression
and exploration and the role of survival selection. Publisher and PubMed abstract metadata
checked. The study concerns the observed sexes, behaviors and sampling design and does
not identify the manuscript’s reproductive intervention or a general transmission effect.
(Kalman, 1960).
Inspected version;
accessed 2026-11-23.
Full text inspected. State-transition formulation and recursive optimal linear filtering using
a process model, observations and error covariance. Foundational linear filtering result. The
manuscript’s finite Bayesian filter and precision or contact adaptation are distinct model
components.
(Español, 2026).
Inspected version;
accessed 2026-11-23.
Abstract and metadata inspected. Derives constraints for auxiliary Markovian variables to
generate projected non-Markovian equations of the prescribed structural form in
Hamiltonian particle models. Physics comparator for an explicitly conditioned memory
representation. Its Hamiltonian assumptions do not transfer to the manuscript’s
finite-population count generator.
(Diaz Pauli et al.,
2026). Inspected
version; accessed
2026-11-24.
Full text inspected. A laboratory size-selective harvest experiment with mixed-age,
iteroparous guppy populations used second-generation common gardens. In the first harvest
phase, fish from populations harvested for large individuals had higher odds of maturing at a
given size than fish from populations harvested for small individuals (section 3.3.2, Fig.
4C-D); the contrasts disappeared in the second harvest phase. First-brood fecundity showed
no regime differences, while lifetime fecundity declined between phases, most under harvest
of small individuals (section 3.3.4, Fig. 4I-J). Full text read on PubMed Central, including
sections 2.3, 3.3.2 and 3.3.4; supplementary tables and the figure image were not inspected.
The authors note that second-generation rearing does not exclude transgenerational
plasticity. The evidence concerns experimental harvest, demographic history, and persistence
in common conditions. It supplies no estimates of an active-inference controller or of
ecosystem feedback across generations.
(Tinbergen, 1963).
Inspected version;
accessed 2026-11-24.
Full text inspected. Primary formulation of the distinction among causation, ontogeny,
survival value, and evolution in the biological study of behavior. A guide to explanatory
questions. This source does not prescribe a mathematical equivalence between causes of
behavior and evolutionary processes.
(Lewontin, 1970).
Inspected version;
accessed 2026-11-24.
Full text inspected. Distinguishes phenotypic variation, differential contribution to future
generations, and resemblance in parent and offspring contribution while discussing units of
selection. Conceptual criteria frame the modeled choices of units and transmission. They
supply neither the manuscript’s Price decomposition nor an observation likelihood.
(Botero, 2026).
Inspected version;
accessed 2026-11-24.
Full text inspected. Individual-based simulations show how behavioral buffering affects
persistence and trait evolution across timescales and opportunities for niche expansion. The
reported patterns depend on a stipulated genetic trait, stabilizing selection, and idealized
buffering. They serve as a simulation comparator.
(Snijders et al., 2026).
Inspected version;
accessed 2026-11-24.
Full text inspected. Wild guppy field experiments connect ephemeral food exposures,
including a nonconsumable cue treatment, to changes in social contact. The experiments
measure within-lifetime sociality and resource discovery. They do not estimate offspring
contributions, inheritance, or persistence of modified resource states into a new generation.
184

## Page 186

Source and version
Checked access and claim boundary
(Czégel et al., 2022).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Compares mathematical and algorithmic parallels
between Bayesian learning and evolutionary dynamics, generalizes the isomorphism between
Bayesian update and replicator dynamics, and reports an algorithmic equivalence between
particle filters, a sampling approximation, and the Wright-Fisher model, suggesting that the
type frequencies of a replicator population encode regularities of a stochastic environment.
Metadata matched Crossref and the abstract was re-read through PubMed on 2026-11-28;
full text not read. The resampling scheme and conditions of the particle-filter equivalence
are in the full text and were not checked, so the manuscript cites the equivalence only as
stated in the abstract. The correspondence is formal and does not show that a population
infers anything about its environment.
(Ömer Deniz Akyıldız,
2017). Inspected
version; accessed
2026-11-24.
Full text inspected. Shows that the discrete-time replicator-mutator equation is the
prediction recursion of a hidden Markov model whose likelihood is set to fitness (Eqs. 3-4),
and gives a different filtering recursion, the mutator-replicator equation (Eqs. 5-6). Single
author; title and v1 date (21 Dec 2017) matched arXiv, and the 6-page PDF was read in full.
No journal reference is listed. Observations are implicit in the fitness values, and the
likelihood may depend on the whole previous distribution, so the correspondence is formal.
It does not show that populations observe or infer.
(Pathiraja and Wacker,
2025). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Establishes a continuous-time link between nonlinear
stochastic filtering (Kushner-Stratonovich) and replicator-mutator dynamics, using a
piecewise smooth approximation of the observation path. Metadata matched Crossref. Read
Crossref metadata and abstract (paraphrased); full text not read, so section numbers (§2.4.1,
§4.2) were not checked. The abstract does state the observation-path approximation,
consistent with the use made of it here.
(Ramírez and
Marshall, 2017).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Evolutionary simulation in which individuals inherit a
prior, update it with noisy cues, and gain fitness from posterior accuracy; priors become
accurate over evolutionary time and Bayesian individuals outcompete frequentist ones.
Crossref metadata matched and the PubMed abstract was read; the full text was not.
Details of the simulated sensory types and parameters were not checked, so the manuscript
cites it only for the question of how a prior could be shaped by selection.
(McGee et al., 2026).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Proposes measuring eﬀiciency of information gain by
selection via regret from learning theory, derives bounds, and reports experimental
validation (E. coli); argues Kimura’s substitution-load model does not fit such experiments.
DOI resolves in Crossref; authors, order, title, volume/issue and article number match the
citation. Crossref shows online publication 2026-10-29 and issue date 2026-11-03. Read
metadata and abstract (paraphrased); full text not read. The term ‘relative lineage fitness’
and the comparator-lineage point are not confirmed from the abstract.
(Iwasa, 1988).
Inspected version;
accessed 2026-11-24.
Metadata inspected. Establishes only existence and bibliographic details of the paper; title
indicates a monotone ‘free fitness’. Metadata matched Crossref. Crossref lowercases the DOI
suﬀix (equivalent). No abstract returned; only metadata inspected. The
state-index/entropy-term construction is not verified.
(Okasha and Otsuka,
2020). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Argues the Price equation is a statistical identity, so
causal readings of its terms need substantive assumptions expressible as a causal model.
Metadata matched Crossref and the abstract was re-read through PubMed on 2026-11-28;
full text not read. The abstract supports the need for substantive causal assumptions
represented as a causal model. It does not mention interventions, so the manuscript does not
attribute a requirement for a defensible intervention to this source.
(Hansen, 2017).
Inspected version;
accessed 2026-11-24.
Metadata inspected. Establishes only existence and bibliographic details; title indicates
fitness in finite populations. Metadata matched Crossref. No issue number in Crossref
(special numbering ‘C’); no abstract returned. Whether the paper treats realized relative
fitness as a distribution is not verified.
185

## Page 187

Source and version
Checked access and claim boundary
(Eldon and Wakeley,
2006). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Shows that highly skewed offspring distributions yield
several limiting coalescent processes with distinct scalings, of which only a single process
matches the standard model. Metadata matched Crossref (title case differs by style; Crossref
title-cases it). Read abstract (paraphrased); full text not read. The abstract summary does
not mention multiple mergers or factorial moments, so the second sentence is unchecked.
(Schraiber et al., 2016).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Presents a Bayesian method (MCMC) integrating over
latent allele-frequency trajectories to infer selection from temporal allele samples. Metadata
matched Crossref. Read abstract (paraphrased); full text not read. The inclusion-likelihood
point about deadline-selected data is this manuscript’s own extension, not something the
source addresses.
(Morrissey et al., 2010).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Argues breeder’s-equation assumptions about unmeasured
causes of fitness are likely violated in natural populations and advocates the Robertson-Price
identity (additive covariance of trait and relative fitness). Metadata matched Crossref. Read
abstract (paraphrased); full text not read. First names are initials only in Crossref.
Comparison against a phenotypic regression-based response is not verified.
(Wilson et al., 2010).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Practical guide to fitting the pedigree-based animal
(mixed-effects) model to estimate genetic variances, heritabilities and genetic correlations in
wild populations, with tutorials and statistical best-practice notes. Crossref metadata and
the Europe PMC abstract were read; full text is not open access and was not read. Crossref
gives online date Dec 2009 but issue 2010, so the year 2010 matches the issue. Specific
claims about common-rearing/maternal components, split-family design and propagating
covariance uncertainty are not in the abstract and were not checked.
(Rivoire and Leibler,
2014). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Introduces an analytically solvable model comparing
schemes of inheritance in which variations may be inherited, randomly produced or
environmentally induced, and transmitted or not, evaluated across fluctuating environments
with a quantitative-genetics/stochastic-control approach. Crossref and Europe PMC
(abstract, pageInfo E1940-9) were read; the PMC full text request failed (HTTP 500), so
only the abstract was checked. Crossref omits pages; E1940-E1949 comes from Europe PMC.
Whether the manuscript’s own binary construction matches the paper’s treatment is not
assessable from the source.
(Tuljapurkar and
Orzack, 1980).
Inspected version;
accessed 2026-11-24.
Metadata inspected. Classic paper on stochastic population growth (long-run growth rate
and extinction) in randomly varying environments; title and venue consistent with the cited
use. Only Crossref metadata was read; the article is closed access and publisher abstracts
were elided in OpenAlex and Semantic Scholar. The claim that successive projection
matrices model stochastic growth is not verified against text. The author list matches
(Crossref gives ‘S.D.’ and ‘Steven Hecht’).
(Lambert and Kussell,
2014). Inspected
version; accessed
2026-11-24.
Full text inspected. Microfluidic experiments with E. coli in fluctuating glucose/lactose show
non-genetic memories of distinct kinds: phenotypic memory (transmitted lac proteins) that
shortens lag phases for cycles of 1-10 generations, and response memory (hysteresis in gene
expression). Full text read via Europe PMC (open access, PMC4177670); Crossref metadata
matches the citation. The article’s journal title is ‘PLoS Genetics’ in Crossref; the source
does not address the manuscript’s belief-reset model, so the competitor framing is this
manuscript’s inference. ‘Acar example’ is not part of this source.
(Kaelbling et al., 1998).
Inspected version;
accessed 2026-11-24.
Full text inspected. Defines partially observable Markov decision processes and plans over a
belief state, a probability distribution over states that is a suﬀicient statistic for the history
of actions and observations. Open copy from the first author’s site read, and the abstract
and the belief-state section match the claim. Crossref matches the metadata. The
comparison with the manuscript’s policy-weighted continuation is the manuscript’s own and
is not addressed by the source.
186

## Page 188

Source and version
Checked access and claim boundary
(Isomura et al., 2023).
Inspected version;
accessed 2026-11-24.
Full text inspected. Rat cortical neuron cultures received electrical stimuli generated by
stochastically mixing 2 hidden sources and self-organized to selectively encode them;
pharmacological up- and downregulation of network excitability disrupted the ensuing
inference, consistent with changed prior beliefs about the sources; and, as predicted, changes
in effective synaptic connectivity reduced variational free energy, with connection strengths
encoding parameters of the generative model. PubMed abstract read, and the first portion of
the Europe PMC full text (PMC10406890) was read through a fetch tool, which reported
binary hidden sources mixed by a stochastic mixing matrix into binary inputs delivered by
electrical pulses through stimulation electrodes; the later portion of that text was not read.
Crossref matches the citation (article number 4547). The source contains no physical-contact
or relocation (structural) assay and no reproduction or inheritance measurement. It does not
address the manuscript’s own source-inference model.
(Smith et al., 2022).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. MATLAB-based tutorial on building active-inference
POMDPs, simulating them, and fitting them to empirical (behavioral) data. Crossref and
Europe PMC abstract read; the PMC full text (PMC8956124) could not be retrieved
(HTTP 500/503). Crossref gives year 2022 (issued April 2022; volume 107 dated 2022)
although the DOI suﬀix has 2021. Parameter and model recovery are not mentioned in the
abstract and were not verified.
(Webb et al., 2025b).
Inspected version;
accessed 2026-11-24.
Full text inspected. Head-fixed and freely moving mice in a stochastic patch-foraging task
(varying travel time and depletion rate); behavior in volatile environments is best explained
by hierarchical Bayesian estimation with a dynamic prior, versus MVT and heuristic rules.
Behavioral data are on Zenodo (freely moving: 10.5281/zenodo.15104572; head-fixed:
10.5281/zenodo.15104600, 10.5281/zenodo.15179590). DOI resolves, metadata match
(Crossref published 2025-04-30). Full text read via Europe PMC (open access, CC BY).
Despite the title’s ‘animals’, the study is on mice only. Zenodo record 15104572 exists
(fetched via zenodo.org API): ‘Stochastic Foraging Task, Freely Moving’, CC BY 4.0,
2025-04-14, 8 zip archives (about 3.7 GB total) of per-animal session data and configuration
files; it holds behavior only, with no reproduction or transmission records.
(Rogers and Pitman,
1981). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Proves a simple suﬀicient condition under which a
function of a time-homogeneous Markov process is again time-homogeneous Markov, then
applies it to diffusions. Crossref metadata and the OpenAlex abstract were read; the Project
Euclid PDF link returned an HTML page, so the text was not read. The abstract does not
use the word intertwining, nor mention the initial-law preparation or the all-starts
distinction, so those details were not verified. Crossref gives the title in title case.
(Hilder and Sharma,
2024). Inspected
version; accessed
2026-11-24.
Full text inspected. Proposes an effective dynamics for coarse-grained continuous-time
Markov chains, built by averaging against the conditional stationary measure on level sets,
with quantitative error bounds under a fast-equilibration (log-Sobolev-type) assumption on
the conditional dynamics and no explicit scale separation. DOI resolves and metadata match
(Crossref online date 2024-01-18). The text read is the arXiv preprint 2201.10256v2 (not the
SIAM version); the SIAM page was not read. Pure-start errors in the manuscript are the
manuscript’s own claim and not addressed by the source.
(Michel and Siegle,
2025). Inspected
version; accessed
2026-11-24.
Full text inspected. Derives formal error bounds on approximated transient distributions of
reduced (including aggregated or lumped) discrete- and continuous-time Markov chains,
bounding stepwise increment or error growth rate, with comparison to lumpability concepts
and experiments. DOI resolves and metadata match (Crossref issued 2025-03; the 2024 DOI
suﬀix reflects online-first). The text read is the arXiv preprint 2403.07618v3, not the Elsevier
version. The source gives bounds on error, not a finite-lag-grid maximum comparison, which
is the manuscript’s own analysis.
187

## Page 189

Source and version
Checked access and claim boundary
(Prinz et al., 2011).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. MSM generation and a validation test checking that a
Markov model reproduces the kinetics of molecular dynamics data. Read Crossref metadata
(matches the citation; Crossref spells Schütte and Noé with diacritics) and the
OpenAlex-hosted abstract; the publisher PDF returned 403 and no arXiv copy was located.
The abstract does not mention lag times or comparing predicted multistep with
independently estimated transitions, so the lag-dependent comparison is not confirmed from
what was read.
(Hui and Walter, 1980).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. ML estimation of error rates of 2 tests and prevalences
from 2 populations with different prevalence, assuming conditional independence. Crossref
and OpenAlex list only first page 167 (no end page), so the 167-171 range is not confirmed
by the registries read. Abstract only; whether the common-characteristics assumption is
stated for sensitivity and specificity (false positives) was not checked in full text.
(Miller et al., 2011).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Occupancy models accounting for false negatives and false
positives when a subset of detections is assumed free of false positives. Crossref metadata
matches; abstract only (paywalled). The analogy to loss/fixation calls and misses by every
observer is this manuscript’s own and is not in the source.
(Imbens and Manski,
2004). Inspected
version; accessed
2026-11-24.
Full text inspected. Intervals covering the true parameter value (each element of the
identification region) versus intervals covering the whole identification region; the former are
shorter. Full text read is the cemmap working paper CWP09/03, not the published
Econometrica typescript; Crossref metadata matches the published record. Source does not
address the manuscript’s finite-sample or specific experiment.
(Post and Palkovacs,
2009). Inspected
version; accessed
2026-11-24.
Full text inspected. Eco-evolutionary feedback requires populations to alter their
environment and that change to feed back on subsequent evolution. Read PMC full text of
the abstract, definition and requirements sections, not every case study. The source does not
propose resource or parental-sampling interventions; mapping them to the 2 arrows is this
manuscript’s.
(Day and
Bonduriansky, 2011).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. A Price-equation framework unifying genetic and
nongenetic inheritance, including maternal effects, epigenetic, and cultural inheritance.
Abstract and Crossref metadata only (paywalled). The abstract does not mention
environmental persistence or ecological inheritance of a common resource specifically, so that
mapping is unverified.
(Horodecki et al.,
2003). Inspected
version; accessed
2026-11-24.
Full text inspected. Entanglement-breaking channels are exactly those of
measure-and-prepare (Holevo) form Phi(rho)=sum_k R_k Tr(F_k rho). Read arXiv v2
preprint text (key passages), not the journal typescript; Crossref metadata matches. Source
does not check the manuscript’s Eq. 58 itself.
(Gneiting and Raftery,
2007). Inspected
version; accessed
2026-11-24.
Abstract and metadata inspected. Theory of proper scoring rules: a strictly proper rule has
a unique expected-score maximum at the true predictive distribution. Abstract and
metadata read; the author PDF text was extracted but not read through. Source does not
state the manuscript’s specific point about equal record distributions versus an adjudicated
future fate; that is an application of propriety.
(Hoeffding, 1963).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. Upper tail bounds for sums of independent bounded
random variables depending on endpoints of the ranges. Abstract and Crossref metadata
only (paywalled). The union bound over coordinates and the coupling remark are standard
add-ons not in the source; Crossref capitalizes the title differently from this entry.
(Friston, 2010).
Inspected version;
accessed 2026-11-24.
Abstract and metadata inspected. A free-energy principle accounting for action, perception
and learning, proposed to unify several brain theories. Crossref metadata and Europe PMC
abstract only; full text not open. Source does not address the manuscript’s discrete
controller or the caveat that broader claims need their own assumptions.
(Webb et al., 2025a).
Inspected version;
accessed 2026-11-24.
Full text inspected. Raw freely moving mouse foraging records (port events, reward
deliveries, session configuration) from which the patch table in data/empirical is derived. All
8 archives downloaded and their MD5 checksums matched the record. CC BY 4.0. Behavior
only: no reproduction, survival or transmission records.
188

## Page 190

Source and version
Checked access and claim boundary
(Friedman, 2026a).
Inspected version;
accessed 2026-11-24.
Metadata inspected. Archive of this monograph, its generating code, configuration, derived
empirical table and Lean target. The DOI was reserved on Zenodo deposition 24522522 and
is registered by Zenodo on publication of this version; it resolves only after that publication.
The archive description records the source revision.
(Charnov, 1976).
Inspected version;
accessed 2026-11-25.
Metadata inspected. Canonical source of the marginal value theorem for the time a forager
spends in a depleting patch. Crossref metadata matched title, author, venue, volume, issue,
pages and date; the full text was not read. The theorem is cited as the origin of the
leaving-rule benchmark, not as a test of any rule on the mouse records.
(Fisher, 1930).
Inspected version;
accessed 2026-11-25.
Full text inspected. States the fundamental theorem: the rate of increase in fitness of any
organism at any time equals its genetic variance in fitness at that time. The 1930 Clarendon
Press scan was read at the statement of the theorem. The book has no DOI. Price’s later
reading of the theorem, cited separately, restricts it to the selection component of the change.
The manuscript’s fixed-weight identity is a distinct finite statement.
(Friston et al., 2015).
Inspected version;
accessed 2026-11-25.
Abstract and metadata inspected. Defines policy scoring by expected free energy of future
outcomes and decomposes it into extrinsic and epistemic value. Crossref and PubMed
metadata matched and the abstract was read; the full text was not. An erratum was
published (Cognitive Neuroscience 7:223, doi 10.1080/17588928.2016.1164961). It does not
relate expected free energy to offspring number or fitness.
(Czégel et al., 2019).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Shows, building on the correspondence between replicator
dynamics and Bayesian update, that evolution of a hierarchical population under multilevel
selection is equivalent to Bayesian inference in hierarchical Bayesian models, and that
evolutionary transitions in individuality driven by synergistic fitness interactions are
equivalent to learning model structure by Bayesian model comparison. PubMed abstract and
metadata inspected through PubMed tools; full text not read. The correspondences are
mathematical. The abstract does not report an empirical test or show that populations
perform inference, and the manuscript cites it only for the hierarchical extension of the
replicator-Bayes reading.
(Watson and
Szathmáry, 2016).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Review arguing that results formally linking evolutionary
processes to the principles of learning theory might address the evolution of evolvability, the
evolution of ecological organisation and evolutionary transitions in individuality. PubMed
abstract and metadata inspected; full text not read. A perspective on learning-theoretic
framings of evolution, cited only for that framing. It supplies no derivation used here and no
claim about reproduction under an active-inference controller.
(Frank, 2009).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Shows that Fisher information arises as an intrinsic metric
of natural selection and evolutionary dynamics, that maximizing the Fisher information
about the environment captured by a population leads to Fisher’s fundamental theorem, and
relates Fisher information to Shannon information. PubMed abstract and metadata
inspected; full text not read. A population-level information reading of selection. It does not
describe individual inference or cue use, so no organismal generative model follows from it.
(Friston, 2013).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Presents a heuristic proof, with simulations of a
primordial soup, that for an ergodic random dynamical system with a Markov blanket the
internal states appear to minimize a free energy functional of the blanket states and so to
engage in active Bayesian inference. PubMed abstract and metadata inspected; full text not
read. The abstract describes the argument as heuristic and concerns Markov-blanketed
random dynamical systems. Technical critiques of related derivations are cited separately. It
is not a derivation for a finite census or for reproduction.
(Ramstead et al.,
2018). Inspected
version; accessed
2026-11-28.
Abstract and metadata inspected. Review integrating the free-energy principle with a
meta-theoretical framework, variational neuroethology, that combines it with Tinbergen’s
research questions to explain biological systems across spatial and temporal scales. PubMed
abstract and metadata inspected; full text not read. A programmatic framework that the
abstract illustrates with Homo sapiens. It reports no quantitative treatment of reproduction
or inheritance, and no result of it is reproduced here.
189

## Page 191

Source and version
Checked access and claim boundary
(Ramstead et al.,
2019). Inspected
version; accessed
2026-11-28.
Abstract and metadata inspected. Review of a multiscale variational framework, called
variational ecology, for organism-niche dynamics that extends action-perception loops to
coupled organism and niche systems through the variational approach to niche construction.
PubMed abstract and metadata inspected; full text not read. A conceptual and theoretical
framework. The abstract reports no quantitative test of ecological inheritance, and the
shared-resource construction here does not implement it.
(Colombo and Wright,
2021). Inspected
version; accessed
2026-11-28.
Abstract and metadata inspected. Philosophical analysis of the epistemic status of the
free-energy principle and of its relation to organicism and mechanism, identifying limits and
prospects of the principle as a first principle in the life sciences. Abstract and bibliographic
data read as relayed by search and Semantic Scholar record tools, which paraphrased the
abstract; the publisher page redirected to an authentication step and the full text was not
read. Online publication was in 2018 and the supplement volume year is 2021. The
manuscript cites it only for the existence of the epistemic-status question.
(Aguilera et al., 2022).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Technical analysis of the assumptions needed to derive
the free energy principle in weakly coupled non-equilibrium linear stochastic systems,
reporting that the Markov blanket condition and the restrictions on solenoidal flows hold
only for a narrow range of parameters and that a central step equates the dynamics of
average states with the average of the dynamics of those states. PubMed abstract and
metadata inspected; full text not read. The analysis concerns linear stochastic systems, and
a published comment by Ramstead and Sakthivadivel argues that its results do not
undermine the principle. Neither addresses the finite discrete kernels used here.
(Ramstead and
Sakthivadivel, 2022).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Comment arguing that the results of Aguilera and
colleagues are accurate and withstand scrutiny but do not undermine the free energy
principle, discussing an ambiguity in the flow of the mode and a misinterpretation of
surprisal, variational free energy, and their gradients and minima. PubMed abstract and
metadata inspected; full text not read. The comment is written by proponents of the
principle, responds to the linear-system analysis, and does not address evolutionary
applications.
(Bradde and Bialek,
2017). Inspected
version; accessed
2026-11-28.
Abstract and metadata inspected. Argues that choosing a cutoff among the principal
components of a covariance spectrum is analogous to momentum-shell renormalization,
defines relevant and irrelevant operators from the eigenvalue density, and reports evidence of
a nontrivial fixed point in vertebrate retinal activity under naturalistic movies. PubMed
abstract and metadata inspected; full text not read. A statistical-physics analysis of
covariance structure in measured data. It treats neither reproduction nor finite-population
dynamics nor the count aggregations used here.
(Kingman, 1982).
Inspected version;
accessed 2026-11-28.
Abstract and metadata inspected. Introduces a Markov chain describing family relationships
among a sample of individuals drawn from a single generation of a large haploid population,
uses coupling to study the process for all sample sizes at once, and notes that neutral
mutation results follow from the genealogy it describes. Crossref metadata and abstract read
as relayed by a fetch tool; full text not inspected. A large-population result cited for the
coalescent as a genealogical description. The exact finite-population quantities here make no
large-population limit.
(Baez and Pollard,
2016). Inspected
version; accessed
2026-11-28.
Abstract and metadata inspected. Reviews information-theoretic views of how biological
systems approach equilibrium across the replicator equation, evolutionary game theory,
Markov processes and chemical reaction networks, using relative entropy to measure distance
from equilibrium and giving conditions under which it never increases. Crossref metadata
and a summarized abstract read through a fetch tool; full text not inspected. The conditions
concern the stated dynamics and do not show that a population infers an environment from
cues.
190

## Page 192

C
Lean sources, theorems and assumptions
C.1
Formal source ownership
FEP_Formal (Friedman, 2026b) supplies the following exact foundational interfaces. The downstream module import
is real, the cited path is revision bound, and the condition below constrains the correspondence. The target imports
these upstream modules directly:
• FepSketches.finite_probability: used by downstream proofs
• FepSketches.finite_information: used by downstream proofs
• FepSketches.active_inference: used by downstream proofs
• FepSketches.information_geometry: reference-checked only, used by no downstream proof
• FepSketches.geometric_optimization: reference-checked only, used by no downstream proof
• FepSketches.temporal_inference: used by downstream proofs
• FepSketches.finite_markov_dynamics: used by downstream proofs
The pinned closure also contains FepSketches.controlled_markov, which enters through the upstream import chain
rather than a downstream import and has no downstream use. The information-geometry and geometric-optimization
modules are reference-checked only. The target prints a declaration from each, and no downstream proof depends on
either module.
Finite probability. Imported module FepSketches.finite_probability.
Theorem interface: FEP.FiniteKernel.posterior_mul_predictive.
Posterior times positive evidence equals prior times likelihood. Local selection additionally identifies weights with that
likelihood.
Conditional output covariance. Imported module FepSketches.finite_probability.
Theorem interface: FEP.FiniteKernel.predictive.
The downstream covariance_predictive_decomposition uses row-conditional and between-row covariance. The selected-
ancestor corollary composes that law with positive-mean reproductive reweighting. The separate finite-batch result
requires a common same-draw covariance and vanishing cross-draw covariance.
Finite information. Imported module FepSketches.finite_information.
Theorem interface: FEP.FiniteInformation.finiteKL_eq_crossEntropy_sub_entropy.
Finite normalized laws and a strictly positive reference law. Totalized real logarithms do not extend this statement to
disjoint support.
Native finite-measure KL. Imported module FepSketches.finite_information.
Theorem interface: FEP.FiniteInformation.klDiv_finiteWeightMeasure.
Finite measurable carriers, nonnegative weights, and positive reference weight wherever the first weight is nonzero. The
native ENNReal divergence retains measure semantics; probability normalization is an additional condition.
Joint-law information preservation. Imported module FepSketches.finite_information.
Theorem interface: FEP.FiniteInformation.finiteKL_joint_chain_rule.
The downstream selection_joint_information_preserved theorem applies the actual upstream chain rule to the selected
and ancestral laws passed through a channel while retaining ancestry. Strict positivity of the ancestral reference and
channel licenses this logarithmic identity. It does not prove data processing for the output marginal or the sparse-channel
conditional remainder.
Information geometry. Imported module FepSketches.information_geometry.
Theorem interface: FEP.InformationGeometry.fisherMetric_nonneg.
191

## Page 193

The ScoreModel finite normalized law supplies nonnegative Fisher self-pairing. Strict positivity and identifiability require
additional hypotheses; no unique evolutionary optimum follows. Reference-checked only: the downstream target prints
this declaration and no downstream proof uses the module.
Active inference. Imported module FepSketches.active_inference.
Theorem interface: FEP.ActiveInference.expectedFreeEnergy_eq_risk_add_ambiguity.
GenerativeModel FullSupport supplies positive predictions and preferences. The pragmatic-minus-information sign is
a defined objective. The downstream policy_posterior_eq_selection theorem uses this actual model’s policy prior and
exponential EFE weights; it does not identify those weights with biological offspring.
Likelihood selection and variational recognition. Imported module FepSketches.active_inference.
Theorem interface: FEP.ActiveInference.variationalFreeEnergy_eq_surprisal_iff.
At positive predictive evidence, downstream likelihood selection of the model-predicted state law attains the actual
upstream VFE bound and uniquely characterizes equality. Sparse posteriors are admitted by this totalized finiteKL
definition. Ordinary logarithmic or extended-real interpretations additionally require recognition to be absolutely con-
tinuous with respect to the posterior.
Policy, action, and external output. Imported module FepSketches.active_inference.
Theorem interface: FEP.ActiveInference.inferSelectActJoint_factorization.
The downstream infer_select_act_expected_output theorem integrates a supplied output over the upstream joint.
FullSupport and ActionInterface consistency are explicit.
The downstream infer_select_act_transmitted_price
theorem uses a family of these model-predictive arithmetic weights in rectangular Price accounting.
Nonnegative
output, positive population mean output, and a separate transmission kernel are required.
The downstream in-
fer_select_act_stochastic_output_mean composes the upstream joint with a normalized action–state output kernel
and recovers the arithmetic mean of the conditional outputs.
Paired-read calibration. Imported module FepSketches.temporal_inference.
Theorem interface: FEP.TemporalInference.pairedRead_prevalence_of_specific.
Specific observers with conditionally independent detection and positive overlap identify the finite cause mass. The
downstream pairedRead_prevalence_identified theorem uses this imported identity under those assumptions.
Terminal tilt and smoothing. Imported module FepSketches.temporal_inference.
Theorem interface: FEP.TemporalInference.terminalTiltJoint_eq_smoothing.
A nonnegative terminal weight with positive backward mean equates the endpoint-conditioned joint with terminal
weighting of the original joint, for any fallback row at zero evidence. The downstream joint_doob_eq_selection and its
composed-step counterpart reuse the upstream identities; the horizon is finite.
Finite Markov dynamics. Imported module FepSketches.finite_markov_dynamics.
Theorem interface: FEP.FiniteMarkovDynamics.weightedBlockMass_forall_laws_iff_rowwise.
Preservation of weighted block masses for every preparation law is equivalent to a finite rowwise test. The downstream
weighted_block_preservation_iff_rowwise restates it over the downstream readout map. The statement is algebraic
and permits signed weights; it is not a closure theorem for iterated dynamics.
Geometric optimization. Imported module FepSketches.geometric_optimization.
Theorem interface: FEP.GeometricOptimization.replicator_naturalGradient_equivalence.
CategoricalFisherCarrier supplies the positive law and Fisher lowering on simplex tangents. No mutation or solver-
convergence theorem follows. Reference-checked only: the downstream target prints this declaration and no downstream
proof uses the module.
192

## Page 194

C.2
Qualified foundations and downstream results
The formal target uses probability, finite information, active-inference, temporal-inference, and finite Markov dynamics
foundations from the qualified fep_formal revision:
688354fe061a670f7f53b87804d0de2eb6c5859a
The paired-read, Doob, smoothing, and coarse-block theorems depend on upstream declarations that were added after
the v2.1.0 release. These declarations are present at the pinned revision and absent from the tagged release archive, so
the archive alone does not supply them.
Downstream results use a finite probability carrier, nonnegative reproductive weights, and positive mean output. The
admitted theorem inventory is generated from the formal target:
• Evolution.mean_const
• Evolution.mean_scale
• Evolution.mean_add
• Evolution.mean_sub
• Evolution.mean_sum
• Evolution.covariance_symm
• Evolution.covariance_add_left
• Evolution.covariance_const_left
• Evolution.covariance_scale_left
• Evolution.covariance_sum_left
• Evolution.linear_selection_normal_equations
• Evolution.variance_nonnegative
• Evolution.variance_eq_covariance
• Evolution.selection_scale_invariant
• Evolution.selection_neutral
• Evolution.selection_eq_posterior
• Evolution.selection_mean
• Evolution.selection_fitness_gain
• Evolution.selection_mean_fitness_nondecreasing
• Evolution.weighted_price
• Evolution.linear_selection_price_differential
• Evolution.kernel_mean
• Evolution.covariance_predictive_decomposition
• Evolution.sample_average_covariance
• Evolution.indicator_mean
• Evolution.indicator_covariance
• Evolution.selection_mutation_identity
• Evolution.selection_mutation_mean
• Evolution.selection_mutation_covariance
• Evolution.selection_mutation_price_general
• Evolution.selection_mutation_price
• Evolution.selection_mutation_fitness_change
• Evolution.selection_comp
• Evolution.transmittedTrait_comp
• Evolution.selection_mutation_changed_evaluation
• Evolution.selection_mutation_potential_nondecreasing
• Evolution.selection_joint_information_preserved
• Evolution.likelihood_selection_attains_vfe
• Evolution.likelihood_selection_unique_vfe
• Evolution.policy_posterior_eq_selection
• Evolution.infer_select_act_expected_output
• Evolution.infer_select_act_stochastic_output_mean
• Evolution.infer_select_act_transmitted_price
193

## Page 195

• Evolution.rg_composed_lift_resolves
• Evolution.rg_nested_projection_absorption
• Evolution.rg_discarded_intermediate_factors
• Evolution.rg_two_lag_defect
• Evolution.rg_nested_two_lag_defect
• Evolution.rg_intertwining_lag_recovers
• Evolution.coarseWeight_mul_prior
• Evolution.sum_weightedFibre
• Evolution.mean_coarseWeight
• Evolution.coarseWeight_nonnegative
• Evolution.map_selection_coarseWeight
• Evolution.coarseWeight_of_pullback
• Evolution.coarseWeight_prior_independent_iff
• Evolution.coarseWeight_comp
• Evolution.coarseObservation_predictive
• Evolution.map_posterior_coarseObservation
• Evolution.mean_map_pullback
• Evolution.finiteKL_eq_mean_log_ratio
• Evolution.finiteKL_partition_reference_lift
• Evolution.coarse_vfe_reference_lift_gap
• Evolution.rg_coarse_KL_change
• Evolution.rg_coarse_KL_increases_iff
• Evolution.rg_coarse_KL_contraction_from_reference_lift
• Evolution.transmittedTrait_nonnegative
• Evolution.doobKernel_mul_weight
• Evolution.mean_joint_endpoint_weight
• Evolution.joint_doob_eq_selection
• Evolution.predictive_doob_eq_selection
• Evolution.survival_evidence_eq_backward_mean
• Evolution.predictive_doob_eq_survival_posterior
• Evolution.doobKernel_two_step_weight
• Evolution.doobKernel_comp_of_positive
• Evolution.map_doobKernel_of_fibre_weight
• Evolution.mean_pathJoint_endpoint_weight
• Evolution.joint_doob_two_step_eq_selection
• Evolution.joint_doob_two_step_fallback_invariant
• Evolution.doobKernel_of_harmonic
• Evolution.doobKernel_comp_of_harmonic
• Evolution.weighted_block_preservation_iff_rowwise
• Evolution.conditional_equal_evidence_differs
• Evolution.map_forwardBackwardSmoothing_of_pullback
• Evolution.pairedRead_prevalence_identified
• Evolution.pairedRead_calibration_unique
• Evolution.pairedRead_competing_prevalence_sharp
• Evolution.finiteLaw_map_comp
• Evolution.censorAt_nested
• Evolution.censorAt_map_nested
• Evolution.deadlineCauseWeight_nonnegative
• Evolution.deadlineCauseWeight_after_censor
• Evolution.deadlineCause_evidence_censor
• Evolution.deadlineCause_conditioning_censor
• Evolution.censorAt_observed_deadline
• Evolution.later_deadline_not_recoverable_from_censoring
• Evolution.smoothingNormalizer_preserved_forall_iff
194

## Page 196

• Evolution.later_deadline_evidence_not_recoverable
The selection identity connects likelihood reweighting with conditioning under positive evidence. The selected-mean
identity expresses an expectation under the reweighted law. The weighted Price result includes the covariance contri-
bution and assigned descendant trait change. These propositions concern their stated finite hypotheses; they do not
identify a reproductive map from data or certify every floating-point implementation.
The fixed-fitness identity in the main evolutionary proof section evaluates the same reproductive weight function before
and immediately after pure selection.
Centered variance is nonnegative under the finite ancestor law. Positive mean weight therefore yields nondecrease for
this selection step. This does not imply nondecrease after transmission or when the function used to evaluate fitness
changes. A generated finite example applies a swapping transmission kernel after selection. The fixed-weight example
in Table 28 shows the mean weight after selection and after the swap.
Table 28: Fixed weights, ancestor frequencies, and frequencies after selection and after a type swap, with the population
mean weight in the last row.
Fixed weight
Ancestor frequency
After selection
After swap
1.0
0.50
0.25
0.75
3.0
0.50
0.75
0.25
Mean
2.00
2.50
1.50
C.2.1
Composition, changing evaluation, and a conditional potential regime
The extended target adds compositional and evaluation-sensitive results. selection_comp identifies successive fixed
reweightings with a single reweighting by their pointwise product. The weights are nonnegative, the initial mean is
positive, and the product has positive ancestral mean; these conditions also establish the second normalizer. transm
ittedTrait_comp propagates a descendant observable through actual upstream kernel composition. Its finite carriers
may differ, while the observable is averaged through the later kernel before the earlier one.
selection_mutation_changed_evaluation supplies the changed-evaluation identity in Equation (S27). The evalua-
tions share a carrier. Their biological units must also be made commensurable. The theorem separates fixed-evaluation
selection gain, transmission under that evaluation, and descendant change of evaluation. The latter contributions have
unrestricted sign. Deriving the changed evaluation from an environmental process remains a modeling obligation.
selection_mutation_potential_nondecreasing gives a suﬀicient monotonic regime. Selection covariance with the
potential is nonnegative, and each transmission row has expected potential at least its parental value. Together with
nonnegative selection weights and positive mean output, these conditions yield nondecreasing mean potential. Normal-
ization alone supplies neither additional condition.
C.2.2
Nested coarse dynamics and composed-lag closure
The nested projection results use finite rectangular matrices from pinned Mathlib. rg_composed_lift_resolves and
rg_nested_projection_absorption establish the composed right inverse and the absorption relations between the
intermediate and final projections. rg_discarded_intermediate_factors writes the additional discarded component
through the intermediate carrier. rg_two_lag_defect and rg_nested_two_lag_defect prove the algebra in Equation
(37) when the combined fine propagator is the product of the successive fine propagators. rg_intertwining_lag_r
ecovers supplies exact recovery under a later-lag intertwining and a right-inverse lift. The proof treats the supplied
propagators as finite matrices. The continuous-time identification and the biological choice of scale map are separate
assumptions.
C.2.3
Effective likelihoods under a deterministic readout
map_selection_coarseWeight proves that normalized selection and deterministic readout commute when the coarse
weights are the prior-conditional means of the fine weights within each coarse block. Each block contributes its fine
prior-weighted mass, including a zero contribution from a null block. The same positive selection normalizer appears
195

## Page 197

on each carrier. coarseWeight_comp proves that the weights computed by nested readouts agree with those from the
composite readout when the intermediate prior is its pushforward.
coarseWeight_prior_independent_iff states when a single fixed coarse weight can serve every fine prior. The fine
weight must be constant across each represented fiber and equal to that fiber’s coarse weight. The proof tests a point-
mass prior for each fine state. When weights differ within a block, the conditional mean can depend on the unresolved
composition even at fixed coarse mass.
coarseObservation_predictive specializes the weight construction to the actual imported FiniteKernel observation
law. The effective coarse observation channel preserves the full predictive evidence law. An arbitrary normalized row
fills each block of zero prior mass. With positive probability for the observed outcome, map_posterior_coarseObserv
ation recovers the readout of the fine posterior by conditioning the coarse prior. This equality supplies shared evidence
for the partition information result under its separate support hypotheses. A forecast-dependent coarse observation
row gives this single-step recovery at the declared predictive law. Iterating a closed coarse dynamics also requires the
transition and state-suﬀiciency conditions stated in the coarse dynamics section.
C.2.4
Endpoint survival conditions the starting law and the transition
doobKernel_mul_weight equates the weighted conditioned row with the original row times the terminal weight. The
identity also holds on null rows, where the conditioned kernel may have any normalized fallback law. joint_doob_
eq_selection reweights the source prior by its backward mean of the terminal weight and proves that the resulting
transition joint equals terminal weighting of the original joint. predictive_doob_eq_survival_posterior identifies
the terminal marginal with the actual imported Bayes posterior when the terminal weight is the probability of a declared
binary survival observation and the predictive evidence is positive.
doobKernel_two_step_weight cancels the intermediate backward weight before normalization, even on a path entering
a null row. Summation in doobKernel_comp_of_positive recovers the directly conditioned composite on every source
row with positive endpoint evidence.
These results concern a finite horizon.
Applying a single time-homogeneous
conditioned kernel to an eventual event requires the corresponding harmonic weight, which is a separate condition.
map_doobKernel_of_fibre_weight proves coarse recovery when the unconditioned transition already intertwines with
the readouts and the terminal weight is constant on each target fiber. Arbitrary fallback rows remain unconstrained at
zero conditioning probability. A coarse survival law computed from a fixed lift can fail either premise. Its acceptance
requires a distinct analytical or numerical comparison of the survival mass and conditional composition.
C.2.5
Censoring and deadline evidence
A finite first-exit record keeps the census and cause of an event, and an explicit censored label otherwise. The window
is fixed. censorAt keeps an event at or before a deadline and maps a later event to censoring. censorAt_nested and
censorAt_map_nested prove that observing at a later deadline and then at an earlier deadline gives the earlier record,
and the earlier law, when the earlier deadline does not exceed the later. censorAt_observed_deadline retains an event
exactly at a deadline that lies inside the window, including an event at census zero.
deadlineCauseWeight_nonnegative and deadlineCauseWeight_after_censor treat a cause-specific deadline event
as a likelihood taking only zero or one, determined by the record at that deadline. deadlineCause_evidence_censor
preserves the probability of each cause by that deadline under horizon observation. At positive event probability, dead
lineCause_conditioning_censor makes conditioning on the event and recording the horizon commute. No null-row
law is invented.
later_deadline_not_recoverable_from_censoring requires an earlier deadline strictly before a later one that lies
inside the window. It shows that no likelihood of the earlier censored record reproduces the later indicator on every
record. later_deadline_evidence_not_recoverable states the corresponding failure for event evidence: no single
likelihood of the earlier censored record gives the evidence of the later event under all preparation laws at once, although
a likelihood can match for a particular preparation law. These results concern the declared record. They identify no
empirical censoring mechanism and do not license an independent-censoring assumption.
196

## Page 198

C.2.6
Partition information and the coarse variational gap
mean_map_pullback uses upstream deterministic pushforward to carry expectations through a partition. With positive
coarse block masses and a strictly positive fine reference, finiteKL_partition_reference_lift identifies the difference
between fine and coarse KL as the divergence to the reference conditional lift. The proof uses the normalized lift and its
pointwise factorization as hypotheses. coarse_vfe_reference_lift_gap applies the same identity to fine and coarse
scores that share the evidence term and use the observation posterior as reference.
rg_coarse_KL_change and rg_coarse_KL_increases_iff turn endpoint identities into a test of whether hidden
information loss exceeds fine contraction. rg_coarse_KL_contraction_from_reference_lift handles the zero-hidden-
information start when the fine term contracts and the final hidden term is nonnegative. The analytical argument treats
zero-mass blocks separately and supplies the Markov contraction for the specified physical process. The rg_coarse_KL_*
declarations and pairedRead_competing_prevalence_sharp are algebraic corollaries over the reals. The caller supplies
the partition splits or masses as hypotheses, and these declarations add no KL content of their own.
C.2.7
Recognition, policy, and externally supplied output
The likelihood bridge now instantiates the actual imported generative model. likelihood_selection_attains_vf
e applies selection to its model-predicted state law with weights equal to its outcome likelihood. Positive predictive
evidence then yields attainment of the upstream posterior-form variational-free-energy bound. likelihood_select
ion_unique_vfe characterizes equality by that same selected law. This is a conditional identification of a specified
recognition update, not an identification of arbitrary reproductive weights with observations.
policy_posterior_eq_selection reuses the actual upstream policy prior, EFE definition, and posterior-policy law.
Under FullSupport, selection by exponential negative-EFE weights yields that policy posterior. The formal identity
permits arbitrary real precision. A nonnegative behavioral precision and a biological meaning for the prior remain
modeling choices; reproductive output is supplied separately.
infer_select_act_expected_output integrates a separately supplied action–state output over the actual imported
infer-select-act joint. A consistent ActionInterface and FullSupport are explicit. The result equals the posterior-
policy average of output under each model-predicted state law. It is arithmetic expectation under the agent model’s
initial law and transitions. Cue conditioning requires an explicitly updated initial law, and offspring interpretation
requires a nonnegative output map. Action and state need not be independent. The theorem supplies neither a world-
law estimate nor a long-run log-growth or reproductive-optimality result.
infer_select_act_transmitted_price applies the rectangular Price identity to a family of these model-predictive
laws indexed by ancestral type. Each type has its own precision, model, support witness, consistent action interface
and nonnegative output function. The population mean of the resulting weights must be positive. A separate finite
kernel maps parent types to descendant types, which can carry a different commensurable trait. The proof composes
the imported action–state law with normalized selection and transmission. The numerical witness evaluates its offspring
weights under an explicit cue and world law, so comparing the numerical and formal weights requires matching their
predictive distributions.
C.2.8
Conditional covariance, finite censuses, and trait projections
covariance_predictive_decomposition uses the imported finite-kernel row and predictive law to partition output
covariance into an average within-row term and a covariance between row-conditional means. selection_mutation_c
ovariance applies the same decomposition to a normalized fitness-selected parental law. The conditioning label may
index a parental type or a physical history, depending on the kernel. This choice determines which dependence the
second term captures.
sample_average_covariance derives inverse-census scaling from a common within-draw covariance and vanishing
covariance between different draws in the specified batch law. indicator_covariance supplies the Bernoulli factor
for a type indicator. Independent Wright–Fisher replacement is suﬀicient for the cross-draw premise. The ecological
model conditions on a shared history, so an independent draw law at the mean parental probability generally loses
the between-history term. The numerical count law retains that term. The Lean declaration concerns moments of the
specified finite law. Exact binomial probabilities and a diffusion limit are distinct targets.
197

## Page 199

linear_selection_normal_equations projects absolute fitness onto measured traits with an orthogonal residual. lin
ear_selection_price_differential gives the corresponding normalized selection differential. The covariance identity
does not invert the predictor covariance matrix. An additive genetic response requires a breeding-value and transmission
model.
infer_select_act_stochastic_output_mean composes the upstream joint with a normalized conditional output law.
Its mean agrees with modelOutput applied to conditional means. This makes the expected-output comparison explicit
while allowing reproductive laws with the same mean to differ in variance and dependence.
C.2.9
Joint information and proof admission
selection_joint_information_preserved uses the actual upstream finite KL chain rule. With a strictly positive
ancestral reference and strictly positive shared channel, the paired ancestor–output law retains the selected-to-ancestor
KL contrast. Discarding ancestry changes the comparison. The sparse output-channel remainder and equality criterion
in Equation (S25) remain analytical refinements.
The source inventory identifies the declarations. Admission is recorded in the fresh-import receipt. The native runner
checks pinned source bytes, freshly compiles selected upstream modules into a downstream overlay, compiles the down-
stream target, and requires an axiom report for every declared theorem or lemma. Admission permits only the stated
standard foundational axioms and rejects missing or duplicate reports and additional axioms. A false proposition must
fail compilation. A separate control deliberately compiles a theorem using an untrusted axiom and must then fail admis-
sion. The receipt hashes the actual compiler and generated project objects, including auxiliary Lean objects. Transitive
dependencies use the qualified build cache. Compiler acceptance and the negative controls apply to the selected source,
toolchain and imported foundations.
C.3
Support and semantics
The upstream real-valued, totalized finite-divergence definition differs from ordinary extended-real Kullback–Leibler
divergence on support violations. The numerical code uses the extended-real convention. Their logarithmic formulas
can be compared only under the corresponding positivity assumptions; agreement on supported laws does not license
an equivalence on disjoint support. For disjoint point masses the pinned totalized divergence evaluates to one, while
extended-real divergence is infinite; the posterior-form free energy inherits the finite value.
The model-level VFE equality theorems require positive evidence but allow a sparse posterior in the upstream totalized
finite-KL carrier. Ordinary KL is finite when recognition is absolutely continuous with respect to the posterior and
infinite otherwise. The new joint-information theorem instead imposes strictly positive reference atoms and channel
entries. These are different support contracts and must not be interchanged. The supported logarithmic candidate-gap
formula and complete reproductive-policy alignment criterion retain their analytical status.
A variational-free-energy expression defined through posterior divergence and surprisal does not independently derive
a joint-energy formula merely by stating its bound. The numerical controls evaluate independent finite expressions.
Likewise, expected-free-energy decompositions carry support hypotheses, replicator tangency alone does not establish
convergence of an ordinary differential equation, and a natural-gradient interpretation depends on the stated geometric
representation.
C.4
Actual model-source integration
Generalized Notation Notation is qualified at revision:
a8ab38787d4e87797eb4bea107721a9d3e21747b
The authored model supplies explicit matrices and transition orientation. The adapter verifies revision and source-owner
hashes, executes the headless extractor, and rejects missing matrices, ambiguous orientation, invalid probabilities, and
silent normalization.
The admitted GNN backend executes posterior updates and action scoring on this model. Raw utility plus mutual
information differs from negative local expected free energy by the action-independent normalizer of the utility-derived
preferences. Numerical parity applies this conversion on the declared observations and actions. This establishes bounded
198

## Page 200

agreement for the supplied discrete model, not interchangeability of every backend or a proof of arbitrary-horizon
planning.
C.5
Distinct evidence layers
Evidence
What it establishes
Boundary
Analytic numerical controls
Specified finite identities and input
rejection
Tested cases, implementation, and
numerical precision
Model-source receipt
Admitted-source extraction and
numerical agreement
Supplied model and executed backend
Native proof compilation and axiom
report
Exact propositions type-check
Hypotheses, imported foundations,
and toolchain
False-proposition rejection
The compiler control can fail
The stated rejected proposition
Retained arrays and generated
summaries
Replayable synthetic outcomes
Declared inputs and random-stream
design
Registry and citation checks
Consistent injected values and
references
Structural consistency, not scientific
truth
Rendered artifact inspection
Readability of the delivered document
The inspected artifact revision
The generator-defect error bound, the minimax forecast limits for the paired survey, the classical stored-bit rival, and
the cue relabeling control are analytic numerical controls. They are checked by exact enumeration or matrix calculation
and are outside the compiled proof target.
Historical formal material, admitted proofs outside the selected target, and fallback numerical bindings do not acquire
guarantees from this bounded compilation. A receipt belongs to its exact sources and outputs. Reusing a filename or
an old successful log does not establish that a changed manuscript, model, or executable has been revalidated.
D
Inference, planning and learning models
D.1
Imported inference foundations
These equations state the numerical convention alongside the qualified FEP_Formal interfaces (Friedman, 2026b). The
import mapping and support qualifications appear in the formal supplement.
D.2
Observation and action
For a prior 𝑑, observation evidence 𝑍𝑔and the conditioned posterior 𝑞𝑔are:
𝑍𝑔(𝑜) = ∑
𝑠
𝑑(𝑠)𝐴𝑔(𝑜∣𝑠),
𝑞𝑔(𝑠∣𝑜) = 𝑑(𝑠)𝐴𝑔(𝑜∣𝑠)
𝑍𝑔(𝑜)
.
(S1)
The finite variational free energy 𝐹𝑔has a joint-energy expression and a posterior-divergence decomposition:
𝐹𝑔(𝑞, 𝑜) = ∑
𝑠
𝑞(𝑠) log
𝑞(𝑠)
𝑑(𝑠)𝐴𝑔(𝑜∣𝑠) = 𝐷KL(𝑞‖𝑞𝑔(⋅∣𝑜)) −log 𝑍𝑔(𝑜).
(S2)
This identity makes the evidence bound and its support conditions explicit. Inference under an agent’s assumed likelihood
does not guarantee accurate beliefs about a different world observation law.
Counterfactual predictions propagate a belief through the agent transition and likelihood kernels:
𝑄𝑎(𝑠′) = ∑
𝑠
𝐵𝑔(𝑠′ ∣𝑠, 𝑎)𝑞(𝑠),
𝑄𝑎(𝑜′) = ∑
𝑠′
𝐴𝑔(𝑜′ ∣𝑠′)𝑄𝑎(𝑠′).
(S3)
199

## Page 201

The expected free energy 𝒢𝑔is evaluated under this same predictive joint distribution. Its risk-plus-ambiguity and
preference-cost-minus-information forms are:
𝒢𝑔(𝑎) = 𝐷KL(𝑄𝑎(𝑜′)‖𝐶𝑔(𝑜′)) + ∑
𝑠′
𝑄𝑎(𝑠′)𝐻[𝐴𝑔(⋅∣𝑠′)] = 𝔼𝑄𝑎(𝑜′)[−log 𝐶𝑔(𝑜′)] −𝐼𝑄𝑎(𝑠′; 𝑜′).
(S4)
This finite convention is motivated by discrete active-inference process models (Friston et al., 2017) (Da Costa et al.,
2020). The information term is a property of the stated joint law. Its inclusion is not justified merely by calling the
objective future variational free energy (Millidge et al., 2021). With a uniform action prior and precision 𝛾, action
probabilities are:
𝜋𝑔(𝑎∣𝑜) =
exp[−𝛾𝒢𝑔(𝑎)]
∑𝑏exp[−𝛾𝒢𝑔(𝑏)].
(S5)
The preference-only comparison removes the information term while retaining the same predictive model and preference
law. This isolates the action-objective contrast. It does not assume that information seeking improves reproduction.
D.3
Planning and learning definitions
D.3.1
Bounded contingent planning
For configured horizons [1, 2, 3], planning starts from the posterior after observation 0 and uses discount 1.0. Each
action value adds immediate expected free energy to the predicted observation-weighted continuation. At each future
belief, continuation is the policy-weighted action value under a newly evaluated softmax policy:
𝐽𝒯hor(𝑞, 𝑎) = 𝒢𝑔(𝑎; 𝑞) + 𝛿∑
𝑜
𝑄𝑎(𝑜)𝑉𝒯hor−1(Bayes(𝑞, 𝑎, 𝑜)),
𝑉0(𝑞) = 0,
𝑉𝒯hor(𝑞) = ∑
𝑎
𝜋𝒯hor(𝑎∣𝑞)𝐽𝒯hor(𝑞, 𝑎),
𝜋𝒯hor(𝑎∣𝑞) =
exp[−𝛾𝐽𝒯hor(𝑞, 𝑎)]
∑𝑏exp[−𝛾𝐽𝒯hor(𝑞, 𝑏)].
(S6)
Unsupported observation branches contribute no probability mass.
The terminal continuation is zero.
This finite
observation-contingent recursion is a defined decision rule; its continuation is neither a hard minimum nor a log partition,
and it is not asserted to solve a universal optimal-control problem. The planning study is a bounded extension, not a
replacement of the controller used in the evolutionary trajectories. Classical partially observed control also plans over
future observations through a belief state (Kaelbling et al., 1998), so the policy-weighted continuation can be compared
with a finite-horizon reward-based controller on the same observation and transition kernels.
D.3.2
Learning with observed state labels
Independent Dirichlet columns represent uncertainty about the observation likelihood.
The supervised experiment
supplies the outcomes and their actual generating states for 120 observations, starting from concentration 1.0, which is
read from the authored GNN file models/dirichlet_likelihood.md; the study refuses a configuration that states a
different value, and the count update is algebra on the extracted table. Integer counts give the exact conjugate update;
fractional posterior counts define a separate approximation for latent-state use:
𝛼+ = 𝛼+ 𝑛
(observed states),
𝛼+ ≈𝛼+̃ 𝑛
(fractional-count approximation).
(S7)
The supervised experiment does not demonstrate exact Bayesian learning from hidden states.
Evaluation records
likelihood divergence from the configured world and pre-update predictive log loss. The latter is a prequential score,
not a held-out biological generalization result.
For the ordered outcome sequence conditional on its observed state labels, integrated evidence is:
200

## Page 202

log 𝑃(𝒟∣𝛼, state labels) = ∑
𝑠
[log B(𝛼⋅,𝑠+ 𝑛⋅,𝑠) −log B(𝛼⋅,𝑠)] .
(S8)
There is no multinomial coeﬀicient because permutations are distinct sequences, and the distribution of state labels is
not integrated by this expression. Equality with the accumulated pre-update predictive log probabilities provides an
independent evidence check. Learning occurs in this separately declared supervised study; inherited likelihoods are fixed
within the evolutionary experiment.
E
Model and study configuration
E.1
Model specification and complete configuration
The source-extracted matrices and validated settings in Table 29 come from the inputs used for reproduction. Transition
orientation is stated in the notation catalog.
𝐴𝑔= (0.9
0.2
0.1
0.8)
(S9)
𝐷𝑔= (0.5
0.5)
(S10)
𝐶𝑔= (0.268941
0.731059)
(S11)
𝑅= (1.2
0.8
0.8
1.4)
(S12)
𝑀ℎ𝑔= ⎛
⎜
⎝
0.98
0.01
0.01
0.01
0.98
0.01
0.01
0.01
0.98
⎞
⎟
⎠
(S13)
𝐵𝑔
(𝑎=0) = (0.9
0.3
0.1
0.7)
(S14)
𝐵𝑔
(𝑎=1) = (0.2
0.1
0.8
0.9)
(S15)
The 3 inherited sensory types use the following likelihoods, with cue rows and hidden-state columns in the order of
the authored model. The reversed type interchanges the hidden-state columns of the matched likelihood. Because the
authored channel is asymmetric, interchanging the cue rows instead would define a different channel and a different
reproductive weight.
𝐴𝑔
matched = (0.9
0.2
0.1
0.8)
(S16)
𝐴𝑔
uninformative = (0.5
0.5
0.5
0.5)
(S17)
𝐴𝑔
reversed = (0.2
0.9
0.8
0.1)
(S18)
201

## Page 203

Table 29: Study settings used in reproduction. Random seeds, control grids, ensemble sizes and decision horizons are
retained with the exact computational outputs.
Setting
Configured value
seed
20261015
generations
80
replicates
256
population size
200
precision
4.0
mutation rate
0.02
initial frequencies
[0.3333333333333333, 0.3333333333333333,
0.3333333333333333]
world prior
[0.5, 0.5]
reproduction
[[1.2, 0.8], [0.8, 1.4]]
action cost
[0.0, 0.08]
cost max
0.3
cost points
31
confidence
0.95
bootstrap draws
2000
mutation grid
[0.0, 0.01, 0.02, 0.05, 0.1]
population grid
[50, 200, 800]
reliability points
11
planning horizons
[1, 2, 3]
planning discount
1.0
planning observation
0
learning observations
120
dirichlet concentration
1.0
belief points
11
bridge tilt max
2.0
bridge tilt points
21
exact population size
6
exact initial counts
[2, 2, 2]
exact generations
8
exact replicates
4096
E.2
Biological settings and inheritance assumptions
Table 30, Table 31, Table 32, and Table 36 list the configured settings of the 4 biological contexts.
E.2.1
Microbial
Table 30: Configured settings of the microbial context.
Setting
Configured value
context
Synthetic haploid microbial stress-tolerance allele
units
allele frequency; offspring per carrier
generations
30
frequency
0.3
fitness
(1.3, 1)
forward mutation
0.02
backward mutation
0.01
202

## Page 204

E.2.2
Phenology
Table 31: Configured settings of the phenology context.
Setting
Configured value
context
Synthetic plant flowering date under Gaussian stabilizing selection
units
days; variance in days squared
mean
20
optimum
16
phenotypic variance
9
heritability
0.4
selection width squared
16
E.2.3
Life history
The named traits are foraging investment and reproductive allocation. Table 33, Table 34 and Table 35 give the per-trait
settings and the covariance matrices of these traits.
Table 32: Configured settings of the life history context.
Setting
Configured value
context
Synthetic correlated foraging investment and reproductive allocation
units
standardized trait units; beta per standardized unit
Table 33: Configured per-trait settings of the life history context, with a row per named trait.
Trait
Mean
Selection gradient
foraging investment
0
0.3
reproductive allocation
0
0.0
Table 34: Configured genetic covariance of the named life history traits.
Trait
foraging investment
reproductive allocation
foraging investment
0.40
−0.15
reproductive allocation
−0.15
0.30
Table 35: Configured environmental covariance of the named life history traits.
Trait
foraging investment
reproductive allocation
foraging investment
0.6
0.1
reproductive allocation
0.1
0.7
E.2.4
Active inference
Table 36: Configured settings of the active inference context.
Setting
Configured value
context
Synthetic clonal foragers inheriting policy precision
units
dimensionless precision; offspring per lifetime; log offspring in nats
model
biological forager.md
203

## Page 205

Setting
Configured value
precisions
(0, 2, 8)
frequencies
(0.3, 0.4, 0.3)
world A
(0.85, 0.15); (0.15, 0.85)
world B
(0.9, 0.2); (0.1, 0.8); (0.1, 0.8); (0.9, 0.2)
world prior
(0.5, 0.5)
reproduction
(1.6, 1.4); (0.7, 0.9)
action cost
(0, 0.05)
counterfactual transmission
(0.95, 0.15, 0.4); (0.04, 0.83, 0.1); (0.01, 0.02, 0.5)
F
Numerical results and validation designs
F.1
Numerical outcomes and uncertainty
F.1.1
Baseline trajectories and algebraic controls
Table 37 gives the exact log growth rates and endpoint frequencies of the baseline study, and Table 38 gives the algebraic
and information checks that qualify those summaries.
Table 37: Exact log growth rate under expected-free-energy and preference-only action selection for each inherited
sensory type, their difference, and the endpoint frequencies after selection and after mutation.
Type
EFE log rate
Pref. log rate
Difference
Selected
Mutated
matched
0.110951
0.127979
−0.017029
0.759971
0.546216
uninformative
0.096333
0.096333
+0.000000
0.236004
0.327698
reversed
0.045440
0.046879
−0.001439
0.004025
0.126086
Table 38: Algebraic residuals and information diagnostics for the baseline selection, variational, and coarsening calcula-
tions.
Numerical control
Value
selection bayes max error
0.000000
vfe joint form error
0.000000
posterior vfe bound error
2.220446 × 10−16
max price closure error
2.636780 × 10−16
fine KL nats
4.158883 × 10−1
coarse KL nats
0.000000
mutation bayes difference
2.137549 × 10−1
F.1.2
Reproductive summaries and an ordering reversal
The log-offspring summaries appear in Table 39, and the geometric and arithmetic weight comparisons appear in
Table 40.
Table 39: Mean log offspring against log mean offspring, with their Jensen gap and the variance of log offspring, for
each inherited sensory type.
Type
Mean U
Log mean exp(U)
Jensen gap
Var(U)
matched
0.110951
0.133461
0.022510
0.048976
uninformative
0.096333
0.117464
0.021131
0.045499
reversed
0.045440
0.066160
0.020720
0.043307
204

## Page 206

Table 40: Geometric and arithmetic weights, offspring variance, and the endpoint frequencies each weighting produces,
for each inherited sensory type.
Type
Geom. weight
Arith. weight
Var(exp(U))
Geom. end
Arith. end
matched
1.117340
1.142776
0.049419
0.546216
0.556999
uninformative
1.101125
1.124641
0.045921
0.327698
0.318929
reversed
1.046488
1.068398
0.043093
0.126086
0.124072
Table 41 gives the independent multiplier example.
Table 41: Episode multipliers, event probabilities, and geometric and arithmetic weights for a constant and a variable
type whose ordering reverses between the weightings.
Type
Episode multipliers
Event probabilities
Geometric weight
Arithmetic weight
Constant
1.1, 1.1
0.5, 0.5
1.100000
1.100000
Variable
0.5, 2
0.5, 0.5
1.000000
1.250000
F.1.3
Monte Carlo precision, population dispersion, and paired effects
Table 42 reports the endpoint intervals, Table 43 the paired controller effects, and Table 44 the exact binomial intervals
for endpoint absence.
Table 42: Mean endpoint frequency with Monte Carlo standard error, bootstrap interval, and population interval for
each inherited sensory type.
Type
Mean endpoint
MCSE
Bootstrap CI
Pop. interval
matched
0.52881
0.00935
0.51117 to 0.54686
0.23563 to 0.81125
uninformative
0.33799
0.00922
0.31970 to 0.35539
0.11188 to 0.65938
reversed
0.13320
0.00426
0.12518 to 0.14158
0.03188 to 0.30312
Table 43: Paired controller contrasts for each inherited sensory type, with the Monte Carlo standard error and bootstrap
interval of the mean effect.
Paired contrast
Mean effect
MCSE
Bootstrap CI
matched
−0.10717
0.00543
−0.11756 to −0.09693
uninformative
+0.09016
0.00585
+0.07851 to +0.10123
reversed
+0.01701
0.00177
+0.01357 to +0.02074
Table 44: Counts of replicates in which each inherited sensory type is absent at the endpoint, with exact binomial
intervals.
Type absent at endpoint
Count / replicates
Exact binomial interval
matched
0 / 256
0.00000 to 0.01431
uninformative
0 / 256
0.00000 to 0.01431
reversed
0 / 256
0.00000 to 0.01431
205

## Page 207

F.1.4
Exact population calibration and endpoint absence
Table 45 compares the sampled endpoint means with the enumerated finite-population law, and Table 46 does the same
for endpoint absence.
Table 45: Exact and sampled endpoint means by inherited sensory type in the declared finite-population benchmark,
with the exact Monte Carlo standard error and the standardized difference.
Type
Exact mean
Sampled mean
Exact MCSE
Std. difference
matched
0.370191
0.373291
0.006166
+0.5027
uninformative
0.348505
0.332438
0.006071
−2.6466
reversed
0.281304
0.294271
0.005664
+2.2893
Table 46: Exact probabilities of endpoint absence and sampled absence frequencies by inherited sensory type in the
declared finite-population benchmark.
Type absent at endpoint
Exact probability
Sampled frequency
matched
0.421957
0.420410
uninformative
0.443200
0.467285
reversed
0.512448
0.495117
F.1.5
Planning and inherited-trait benchmark summaries
Table 47 lists the bounded planning values and the inherited-trait benchmark summaries.
Table 47: Action probabilities and recursive action values by future cue and planning horizon.
Contingent is the
observation-contingent protocol and Unobserved is the matched continuation that does not read future observations.
Future cue
Horizon
P(action 0)
P(action 1)
Value zero
Value one
Contingent
1
0.171645
0.828355
0.870334
0.476830
Contingent
2
0.156853
0.843147
1.403052
0.982593
Contingent
3
0.157397
0.842603
1.908027
1.488595
Unobserved
1
0.171645
0.828355
0.870334
0.476830
Unobserved
2
0.149819
0.850181
1.415628
0.981623
Unobserved
3
0.153474
0.846526
1.918002
1.491100
The synthetic recovery of the analytic quantities in each biological context is reported in Table 48, Table 49, Table 50,
and Table 51.
Table 48: Synthetic recovery results for the microbial setting; each row is a computed quantity.
Quantity
Synthetic result
generations
30
terminal frequency
0.9155
selection only terminal frequency
0.9991
neutral terminal frequency
0.32
mean fitness
1.09
selection delta
0.0578
transmission delta
−7.339 × 10−4
total delta
0.0571
price residual
3.383 × 10−17
206

## Page 208

Table 49: Synthetic recovery results for the plant-phenology setting; each row is a computed quantity.
Quantity
Synthetic result
additive variance
3.6
beta
−0.16
selection differential
−1.44
breeder response
−0.576
robertson price response
−0.576
offspring mean
19.424
naive local gradient response
−0.9
Table 50: Synthetic recovery results for the life-history setting; a row per named trait and a column per computed trait
vector.
Trait
Response
Offspring mean
Diagonal control respon
se
foraging investment
0.1200
0.1200
0.1200
reproductive allocation
−0.0450
−0.0450
0.0000
Table 51: Synthetic recovery results for the active-inference forager, whose generative model is the authored Generalized
Notation Notation file models/biological_forager.md, loaded through the pinned extractor and scored by native
posterior and action-score operators; each row is a computed quantity.
Quantity
Synthetic result
mean fitness
1.2031
initial trait mean
3.2
offspring trait mean
3.3699
price selection response
0.1699
transmission response
0
price residual
5.551 × 10−17
counterfactual transmission response
−1.249
counterfactual total response
−1.0791
counterfactual price residual
2.220 × 10−16
F.2
Detailed computational proofs of concept
These diagnostics support the analytical concordance and its executable constructions. All outcomes are conditional
on their declared synthetic generating mechanisms. They document reproductive-functional sensitivity, finite-ensemble
uncertainty, and conditional learning; they do not supply empirical biological fits.
F.2.1
Reproductive functional dependence under fixed-world interventions
The following summaries come from the same physical episode laws. Variance of the multiplier and variance of its
logarithm are reported separately. Alternative deterministic endpoints apply selection and the same transmission kernel
for the configured evolutionary duration, using the indicated fixed reproductive summary.
An independently specified positive-multiplier example demonstrates a reversal of type ordering between geometric and
arithmetic weighting.
This example concerns the reproductive functional itself. It is not evidence that the EFE controller acquires either
example’s multiplier distribution, nor that arithmetic weighting is a universal replacement for geometric growth.
Figure 27 places the fixed-world belief intervention and the separate payoff intervention on distinct panels, with the
same scale for the reproductive surfaces.
207

## Page 209

matched
uninformative
reversed
Inherited type
0.00
0.02
0.04
0.06
0.08
0.10
0.12
0.14
0.16
Log offspring factor
A  Baseline EFE reproduction
Log geometric
Log arithmetic
0.0
0.5
1.0
Weight on inherited likelihood
0.05
0.06
0.07
0.08
0.09
0.10
0.11
Expected log offspring factor
B  Belief interpolation; fixed world
matched
uninformative
reversed
−2
−1
0
1
2
State-payoff tilt
0.00
0.05
0.10
0.15
0.20
0.25
0.30
Added action-0 cost
C  Log geometric contrast
−2
−1
0
1
2
State-payoff tilt
0.00
0.05
0.10
0.15
0.20
0.25
0.30
Added action-0 cost
D  Log arithmetic contrast
−0.10
−0.05
0.00
0.05
0.10
EFE − preference-only
Reproductive bridge and controlled sensitivity
C–D: matched type; fixed episode laws, policies and world.
Only payoffs vary; positive contrast favors EFE. Black curve: null contrast (if crossed).
Figure 27: Reproductive bridges and separate sensory and payoff interventions. Baseline bars compare mean log offspring
with log mean offspring. The belief interpolation changes assumed likelihoods in a fixed world. The payoff surfaces
compare the matched EFE and preference-only controllers using geometric or arithmetic weights, with a common
grayscale scale for the signed contrast. A contour marks a zero contrast only where that surface crosses zero. These
contrasts are enumerated conditional outcomes, without Monte Carlo intervals.
208

## Page 210

F.2.2
Endpoint variability, Monte Carlo precision, and paired controller effects
The endpoint summaries distinguish Monte Carlo standard error, a bootstrap interval for the mean terminal frequency,
and an empirical interval across population outcomes. The paired controller contrast uses a common-random-number
construction and resamples replicate differences. Its uncertainty concerns variation among simulated population end-
points; it is not uncertainty in the enumerated growth difference above.
The nominal interval coverage is 0.95 and the bootstrap uses 2000 draws. A narrow mean interval can coexist with
substantial between-population variation. Conversely, a finite simulation ensemble can estimate tail behavior poorly
even when its mean is stable. The binomial intervals refer to endpoint absence at a fixed setting. Under mutation,
absence at that time does not establish permanent extinction.
Figure 28 distinguishes intervals for estimated means from the spread of realized populations and from the paired
controller contrast.
F.2.3
Sensitivity to mutation, sensory reliability, and population size
The mutation analysis varies the transmission mechanism while holding the remaining configured inputs fixed. The
population-size analysis changes finite sampling and summarizes independent ensembles, without treating rows at differ-
ent sizes as paired. Reliability interpolation changes the world observation law and the corresponding family of inherited
likelihoods. It therefore assesses a combined sensory-environment scenario rather than isolating agent mismatch in an
otherwise unchanged world.
Figure 29 links each sensitivity curve to the changed input, separating inherited transmission, finite sampling, and the
matched sensory-environment scenario.
These sweeps expose dependence on explicit mechanisms. They do not estimate a probability distribution over biological
environments, and they do not justify extrapolating beyond the configured ranges. The aggregation controls likewise
identify losses of information and failures of unrestricted coarse closure, rather than establishing a general multiscale
reduction.
F.2.4
Horizon-dependent decisions and supervised sequence evidence
The bounded planning study evaluates horizons [1, 2, 3] from the posterior after observation 0, with discount 1.0. The
action values include future observation branches and a policy-weighted continuation. The planning summary above
reports the complete values.
These values are scores for the stated recursive decision rule. Longer lookahead is not, by itself, evidence of better
reproductive performance; the evolutionary trajectories retain their specified controller.
The supervised learning sequence contains 120 labeled observations.
Final world-weighted likelihood divergence is
0.00902278, and final cumulative mean pre-update predictive log loss is 0.51356928. Integrated ordered-sequence log
evidence is −61.62831319; the sum of sequential predictive log probabilities is −61.62831319. Their agreement checks
the conjugate evidence calculation conditional on the observed state labels.
It does not validate exact latent-state
inference or learned inheritance in the evolutionary experiment.
The bounded policy scores and sequential likelihood diagnostics in Figure 30 identify what the planning and learning
calculations measure on their respective horizons.
F.3
Prospective biological validation
Table 52 states the interventions, held-out predictions, and disconfirming outcomes for each mechanism.
209

## Page 211

−0.4
−0.3
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
Full EFE minus preference-only frequency
0.0
0.2
0.4
0.6
0.8
Fraction of paired replicates per bin
A  Paired final-frequency differences
matched
uninformative
reversed
Thin vertical lines: paired means
0.0
0.2
0.4
0.6
0.8
1.0
Genotype frequency
matched
uninformative
reversed
B  Final frequencies: outcomes versus mean uncertainty
95% predictive interval
Mean and 95% bootstrap CI
0
10
20
30
40
50
60
70
80
Generation
0.000
0.005
0.010
0.015
0.020
Frequency variance (sample)
C  Variation across independent populations
matched: selected
matched: neutral
uninformative: selected
uninformative: neutral
reversed: selected
reversed: neutral
Outcome variation and precision across 256 populations
Simulated census size N = 200 per population.
Figure 28: Simulation uncertainty under the configured world and reproduction map. Endpoint frequency summaries
distinguish uncertainty in the mean from dispersion across populations. Controller effects compare paired expected-free-
energy and preference-only trajectories using shared random uniforms.
210

## Page 212

0.00
0.02
0.04
0.06
0.08
0.10
Total off-diagonal mutation probability
0.0
0.2
0.4
0.6
0.8
1.0
Genotype frequency
A  Mutation: endpoints at generation 80
matched
uninformative
reversed
0.0
0.2
0.4
0.6
0.8
1.0
Weight on configured likelihood (0 = uninformative)
0.05
0.06
0.07
0.08
0.09
0.10
0.11
Expected log offspring factor
B  Sensory reliability: physical growth
50
200
800
Population size, N (log scale)
0.00
0.05
0.10
0.15
0.20
0.25
Final frequency SD (sample)
C  Population size: 256 replicates per setting
Sensitivity to mutation, sensory reliability and census size
Each panel varies its own input under the stated synthetic world.
Figure 29: Sensitivity across configured mutation rates, sensory reliability settings, and population sizes. Mutation
settings are [0.0, 0.01, 0.02, 0.05, 0.1] and population sizes are [50, 200, 800]. Reliability is evaluated over 11 settings.
Differences between population-size ensembles are unpaired. The panels describe the declared parameter ranges and do
not establish robustness to arbitrary ecologies.
211

## Page 213

1
2
3
Planning horizon (steps)
0.0
0.2
0.4
0.6
0.8
1.0
Initial action probability
A  Contingent plans after observation 0
Action 0
Action 1
0
20
40
60
80
100
120
Observed state–observation pairs
0.00
0.05
0.10
0.15
0.20
0.25
World-weighted KL (nats)
B  Supervised learning: likelihood accuracy
0
20
40
60
80
100
120
Observed state–observation pairs
0.0
0.2
0.4
0.6
0.8
Mean negative log probability (nats)
C  Sequential prediction: cumulative mean loss
Learned predictive distribution
Uniform predictive distribution
Planning horizons and prediction from labeled observations
Figure 30: Bounded contingent planning and supervised likelihood learning. Planning compares the configured horizons
using cumulative expected-free-energy scores and policy-weighted continuation. Learning tracks divergence from the
known synthetic observation law and cumulative pre-update predictive loss over 120 labeled observations. The curves
are a single configured learning realization, not confidence bands or an empirical learning-rate estimate.
212

## Page 214

Table 52: Prospective validation design pairing each proposed mechanism with an intervention, a held-out prediction,
and the evidence that would count against it.
Proposed mechanism
Prospective intervention
Held-out prediction
Evidence against
Sensory-model accuracy
Change available cues while
measuring the physical cue
law
Cue-conditioned actions
and descendants in new
environments
Accurate fitted beliefs fail
to predict held-out actions
or reproduction
Epistemic action term
Match preference costs
while changing information
availability
Action changes attributable
to predicted information
A preference-only model
predicts the same
manipulation better
Reproductive bridge
Measure episode offspring
and lineage growth
separately
A prespecified summary
predicts the relevant
descendant endpoint
Geometric and arithmetic
rankings disagree with the
observed endpoint
Inheritance and
transmission
Link ancestor and
descendant carrier
measurements
The measured transmission
model predicts changes
beyond selection
Offspring carriers violate
the measured kernel or
require unmodeled learning
Population sampling
Replicate populations
under controlled
demography
Dispersion and endpoint
events follow the stated
sampling model
Overdispersion,
dependence, or density
effects contradict the kernel
G
GNN sequences and generator reduction
G.1
Complete synaptic simulation configuration and conditional estimands
Table 53 lists every setting of the synaptic simulation and Table 54 lists its computed quantities and conditional
estimands.
Table 53: Runtime configuration of the synaptic simulation.
Setting
Configured value
seed
4107
pools
5
contacts per pool
4
cycles
64
time samples
120
waves
2
replicates
4
bump concentration
2
observation sd
0.25
gamma shape
2
gamma rate
2
screening low precision
0.5
screening high precision
8
screening threshold
0.5
Table 54: Computed quantities and declared methods of the synaptic simulation, including paired endpoint effects
conditional on shared latent trajectories.
Quantity
Computed value or method
method
finite-phase Gaussian HMM with actual GNN posterior;
conditional Gamma learning and precision screening
213

## Page 215

Quantity
Computed value or method
limitations
Finite-state filtering; precision screening conditions on
expected residuals; Finite phase grid approximates
smooth physical waves; Gamma residual updates and
screening condition on filtering beliefs, not joint Bayesian
learning; Heldout is frozen within each cycle; arms have
different physical contacts but paired latent activity and
noise; Cyclic alignment is diagnostic and never changes
observations or inference
config.seed
4107
config.pools
5
config.contacts per pool
4
config.cycles
64
config.time samples
120
config.waves
2
config.replicates
4
config.bump concentration
2
config.observation sd
0.25
config.gamma shape
2
config.gamma rate
2
config.screening low precision
0.5
config.screening high precision
8
config.screening threshold
0.5
precision model.file
models/synaptic_precision.md
precision model.precision hypothesis
[0.5, 8.0]
precision model.D
[0.5, 0.5]
precision model.gamma shape
2
precision model.gamma rate
2
arms
adaptive; fixed_contacts
snapshot scope
adaptive arm, replicate zero, training observations and
pre-learning filtering beliefs
paired endpoint effect
374.65075
paired endpoint sd
99.734821
paired endpoint mcse
49.86741
paired endpoint effects
[377.19816897218743, 348.3990731756878,
506.63720838645577, 266.3685340988784]
cycles
64
replicates
4
The exact hidden-phase filtering oracle enumerates short state paths independently of the GNN recursion. Parameter
updates remain a filtering-based approximation.
Physical contact alignment allows a global cyclic phase rotation,
reflecting the arbitrary phase origin. Paired effects condition on shared latent trajectories and random streams; held-out
measurements are newly sampled. Neither the score nor its uncertainty is a biological validation or an exact parameter-
integrated Bayes factor.
G.2
Complete generator reduction configuration and predictive diagnostics
Table 55 lists every setting of the generator reduction and Table 56 lists its computed diagnostics.
Table 55: Runtime configuration of the generator reduction.
Setting
Configured value
fast rates
[3.0, 12.0]
214

## Page 216

Setting
Configured value
slow rate
0.2
heterogeneity
0.8
time scale
2
times
[0.05, 0.2, 0.7, 1.5, 3.0]
population size
12
selection
0.3
mutation rate
0.03
Table 56: Computed quantities and predictive diagnostics of the generator reduction, with exactly lumpable, non-
lumpable and Moran-binned cases reported separately.
Quantity
Computed value or method
config.fast rates
[3.0, 12.0]
config.slow rate
0.2
config.heterogeneity
0.8
config.time scale
2
config.times
[0.05, 0.2, 0.7, 1.5, 3.0]
config.population size
12
config.selection
0.3
config.mutation rate
0.03
method
stationary-conditional CTMC generator RG; coarse time
tau=t/a
state counts
[8, 4, 2]
time scales
[1.0, 2.0, 4.0]
exact lumpability residual
2.8865799 × 10−15
nonlumpable lumpability residual
0.32
moran lumpability residual
5.3992097
composition generator error
0
composition lifting error
0
composition aggregation error
0
exact max prediction tv
2.3814284 × 10−14
nonlumpable max prediction tv
0.022522763
moran max prediction tv
0.76430547
moran max stationary weighted tv
0.11214625
moran max field weighted tv
0.24997128
nonlumpable max stationary weighted tv
0.02071407
nonlumpable max field weighted tv
0.02071407
moran max prediction time
1.5
moran max prediction start
0
moran generator defect column sum norm
10.798419
moran shortest time bound
0.26996049
moran shortest time tv
0.16482248
generator defect bound minimum slack
0.0042347571
nonlumpable max semigroup defect
0.00064483004
moran max semigroup defect
0.078451631
discarded memory at zero norm
0.4096
analytic final slow eigenvalue
−1.6
spectral gap fast over slow
15
interpretation
Finite solvable dynamical RG analogue; not a
reproduction of the paper’s particular-partition
construction. Moran binning is approximate, not exact
evolutionary scale closure.
215

## Page 217

For arbitrary initial laws the eliminated dynamics includes a hidden-state forcing term, in addition to the memory
convolution. It vanishes when the initial fine distribution equals the stationary conditional lift of its coarse distribution.
Strong lumpability is tested independently of this restriction. Generator conservation, stationary agreement, nested
algebraic composition, retained eigenvalues, and prediction errors are checked separately. A wrong-clock control and a
nonlumpable counterexample establish that these checks can reject incorrect reductions.
G.3
GNN source provenance, native execution, and parameter-learning boundaries
The authored GNN specification, admitted source revision, owner-file hashes, and completed posterior and action-
score calls are retained with the numerical output receipt. The native inference implementation supplies the posterior
conditioning; the observation adapter evaluates Gaussian densities and the orchestration controls precision adaptation
and contact proposals. Parameter learning conditions on filtered residuals and therefore remains an approximation to
joint latent-state and parameter inference. Generator experiments have separate source and numerical identities, and
their closure diagnostics are computed from complete dynamical propagators.
G.4
Paper-grounded renormalization and complete finite projection
The published variational synthesis separates particular grouping, temporal reduction and the conditional evolutionary
interpretation (Friston et al., 2023). Table 57 identifies which of those objects the finite construction supplies. Precise
published section, equation and page locators, together with fresh source hashes, appear in the accompanying primary-
source ledger.
Table 57: Objects of the published variational synthesis, the finite construction that supplies each, and the boundary
on its interpretation.
Source object
Finite construction
Interpretation boundary
Grouping through sparse particular
coupling
Prescribed blocks of generator states
A state partition does not identify
sensory, active and internal biological
entities.
Retained slow parameters and initial
conditions
Declared aggregate, conditional lift
and transformed clock
A lifted distribution is not an inferred
genotype or a derived separation of
biological lifetimes.
Phenotypic path action and
evolutionary evaluation
Independent state-transition and
reproductive models
The genotype-to-path likelihood
condition needs its own joint process;
it does not follow from generator
conservation.
Exact coarse prediction
Intertwining under a declared
initial-law class and clock
Stationary agreement or retained
eigenvalues alone are insuﬀicient.
Complete projected evolution
Instantaneous dynamics, memory
convolution and
unresolved-initial-state forcing
Conditional-lift preparation can
remove forcing while leaving memory.
Lag composition at nested levels
Signed hidden contributions from the
fine and intermediate projections
A failure at an intermediate level
need not survive a coarser readout.
The finite memory and forcing terms are linear elimination identities for the supplied generator and projection. Their
time-domain reconstruction and resolvent interpretation test that declared reduced process. They do not implement
momentum-shell integration, infer a particular blanket or establish an evolutionary RG fixed point (Polchinski, 1984).
The generalized-Langevin and optimal-prediction sources distinguish unresolved dynamics from an assumed instanta-
neous closure (Mori, 1965) (Zwanzig, 1961) (Chorin et al., 2000).
Equation (37) follows by subtracting the product of the projected propagators from the projection of their fine product.
The removed operator is the complement of the final projection. Add and subtract the intermediate projection to recover
the signed terms. For reversible fine dynamics and equal positive lags, the stationary inverse-mass inner product makes
the fine propagator self-adjoint. The nested discarded projections are orthogonal, so each term contributes a nonnegative
216

## Page 218

quadratic form in the induced final inverse-mass inner product. This property uses reversibility and equality of the lags.
The matrix decomposition itself applies to unequal lags and does not require reversibility.
A second comparison separates the time evolution of relative entropy from a comparison of paired representations at the
same observed outcome. Equation (43) uses a single stationary reference and the times being compared. Equation (44)
uses a posterior reference and a single supported outcome. A recognition law at the posterior conditional lift attains
equality in the latter relation. Applying a new outcome changes the posterior conditionals and the evidence, so its
free-energy difference includes terms beyond the conditional projection gap.
The synaptic reconstruction has a separate relationship to the source study. Its native finite-phase GNN inference,
residual-based precision approximation and contact intervention supply inspectable working components. The author
software uses continuous dynamics and generalized inversion with prior-change evidence calculations (Kiebel and Friston,
2011) (Friston et al., 2018). Reusing the conceptual sequence of inference, adaptation and structural selection does not
establish numerical equivalence to the original simulation or validate the broader fitness lemma.
H
Evolutionary frameworks and discriminating evidence
H.1
What each theoretical connection contributes to the executable model
The following comparison identifies the role of each literature in this construction. A mathematical correspondence
organizes a question; a mechanistic model specifies a process; an empirical comparison tests a population or organism.
The distinctions matter when deciding which part of the synthesis a result can support.
The classical source extension supplies distinct foundations for sampling, population processes and growth.
Access
qualifications in the bibliography distinguish inspected original text, original abstracts and metadata-only historical
records. The latter identify publications; their uninspected theorems are not imported as evidence for new claims.
Connection and sources
Contribution to this synthesis
Required evidence
Likelihood and suﬀiciency (Fisher,
1922); information-and-suﬀiciency
provenance (Kullback and Leibler,
1951)
Separates observations, parameter
information and reproductive weights.
Specify the sampling law and
estimand; a likelihood is not a
normalized parameter posterior. The
latter source is metadata-qualified.
Rare-lineage loss and neutral drift
(Haldane, 1927) (Kimura, 1955)
Supplies classical alternatives to
deterministic frequency or
expected-abundance propagation.
Declare offspring distributions,
population regime and demographic
approximations before interpreting
survival, extinction or fixation.
Fixation events and conditioned
trajectories (Kimura, 1962) (Kimura
and Ohta, 1969) (Zhao et al., 2013a)
Separates probability and timing of
fixation from the unconditional count
law.
Record the initial count, observation
horizon, absorbing boundaries and
inclusion rule.
Linkage-and-selection framework
(Shahshahani, 1979); replicator games
(Taylor and Jonker, 1978)
Locates the construction within
established classical mathematical
population research.
The linkage source is
metadata-qualified; no metric or
gradient theorem is imported from it.
Constrained probability assignment
and information projection (Jaynes,
1957) (Csiszár, 1975)
Provides antecedents for regularized
reweighting and distinctions among
probability carriers.
Supply reference support, constraints
and feasible sets; an inference rule
alone does not identify a biological
mechanism.
Decision-based experiment
comparison (Blackwell, 1953)
Distinguishes task-relevant
observation comparisons from a
preserved divergence.
Specify the decision class; the original
abstract motivates this comparator
without claiming a formalized
comparison theorem.
Heterogeneous-environment fitness
and dormant-seed reproduction
(Levins, 1962) (Cohen, 1966)
Motivates specialization,
diversification and retention as
substantive growth comparators.
Publisher abstracts support this
motivation; the synthetic switching
construction is a distinct
finite-horizon process.
217

## Page 219

Connection and sources
Contribution to this synthesis
Required evidence
Selection as Bayesian reweighting
(Harper, 2010)
Identifies a shared normalized
operator under an explicit likelihood
assignment.
Independently justified reproductive
weights, inherited support and
transmission; mutation and sampling
require additional operations.
Hierarchical and learning-theoretic
readings of selection (Czégel et al.,
2022) (Czégel et al., 2019) (Watson
and Szathmáry, 2016)
Extends the replicator–Bayes
correspondence to particle filters,
hierarchical populations and
learning-theoretic accounts of
evolvability.
Treat each as a formal or conceptual
correspondence. Test it with an
independently estimated likelihood, a
named observation and a held-out
cohort.
Free energy principle applied to living
systems and niches (Friston, 2013)
(Ramstead et al., 2018) (Ramstead
et al., 2019) (Constant et al., 2018)
Supplies variational readings of
self-organization, Tinbergen’s
research questions and niche
construction.
Specify the partition, path law and
timescales for the target system;
these sources are theoretical
frameworks and report no test of
reproduction or inheritance.
Critical assessments of the free energy
principle (Biehl et al., 2021)
(Aguilera et al., 2022) (Ramstead and
Sakthivadivel, 2022) (Bruineberg
et al., 2022) (Colombo and Wright,
2021)
Locate the assumptions that
derivations of the principle need and
the dispute over their consequences.
A physical reading of the finite
kernels needs its own assumptions;
the internal identities do not depend
on the dispute.
Information and relative entropy
under selection (Frank, 2009) (Baez
and Pollard, 2016)
Gives population-level information
readings of selection, as a Fisher
metric and as relative entropy under
replicator and Markov dynamics.
Name the divergence, reference law
and dynamics; none of these readings
describes an individual’s inference
from cues.
Renormalization-style analysis of
measured data (Bradde and Bialek,
2017) (Meshulam et al., 2019)
Gives precedents for coarse-graining
measured activity by a cutoff or by
merging correlated variables.
A scaling statement does not
establish predictive closure; held-out
transition predictions are needed.
Selection as information change
(Frank, 2012)
Distinguishes information in a
changing population distribution
from agent inference and
environmental cue information.
Identify the trait or fitness
coordinates and separate changes due
to selection from changing
coordinates or reproductive
assignments.
Quantitative-genetic response
(Robertson, 1966) (Lande and Arnold,
1983)
Connects selection accounting to
inherited trait change under specified
breeding values and transmission.
Genetic covariance and
environmental structure must be
measured or justified; phenotypic
association alone does not identify
them (Rausher, 1992).
Environmental information and
growth (Donaldson-Matasci et al.,
2010) (Rivoire and Leibler, 2011)
Explains why cue structure, feasible
strategies and reproductive objectives
determine information value.
Specify environmental persistence,
shared versus individual signals,
sensing costs, reproductive census
and extinction treatment.
Multilevel accounting and social
effects (Price, 1972a) (Hamilton,
1964)
Separates recursive covariance
partitions from genetic and social
mechanisms.
Define membership, assortment,
recipients, effects on reproduction,
and inheritance before interpreting a
group-level contribution.
Ecological inheritance (Laland et al.,
1999)
Supplies a resource-mediated
mechanism through which current
organisms alter later selection.
Measure the resource, its renewal and
modification, and persistence between
generations; include that state when
testing closure.
218

## Page 220

Connection and sources
Contribution to this synthesis
Required evidence
Stochastic phenotype switching (Acar
et al., 2008)
Supplies an empirical alternative to
present-state cue-conditioned action.
Compare switching and cue-sensitive
strategies under controlled
environmental schedules; distinguish
measured growth from reconstructed
population ratios.
Variational developmental synthesis
(Friston et al., 2023)
Motivates the relation between fast
inference and slower parameter or
structural change.
Establish the physical partition, path
and timescale assumptions for the
target system; the finite GNN
reconstruction supplies its own
declared observation model.
Dynamical aggregation and memory
(Buchholz, 1994) (Chorin et al., 2000)
Makes preservation of predictive
dynamics a separate test from
normalization or stationary
agreement.
Evaluate perturbations, time units,
relevant initial laws and memory;
retain failed closure rather than
treating an aggregate label as
autonomous.
Reproducible simulation comparison
(Morris et al., 2019)
Separates scientific aims, generating
mechanisms, methods, estimands and
performance measures.
Report Monte Carlo uncertainty for
the target being estimated; a
numerical check does not establish
biological model adequacy.
H.2
Which observations distinguish competing classical explanations
Census and ancestry. The haploid Wright–Fisher law is a case within a broader class of exchangeable reproduction
(Cannings, 1974). The coalescent describes sample genealogies of a large haploid population as a Markov chain (Kingman,
1982). Conditionally independent draws with a common type law give its multinomial fluctuations. A diffusion supplies
a separate continuous approximation whose absorbing boundaries may carry probability (Zhao et al., 2013b). A complete
census, an assay replicate, and a cohort sharing a single environment supply different observations. The finite count
and ecological studies retain the relevant conditioning variables separately.
Transmission and causal selection. Parent–offspring regression describes a component of a Price-based trait par-
tition (Heywood, 2005). Causal routes to survival, mating success or fecundity require declared pathway assumptions
and observations of the components (Henshaw et al., 2020). The inherited-precision intervention holds the controller
and offspring weights fixed while varying transmission. The Gaussian examples instead justify a genetic response under
explicit assumptions about breeding values and environment.
Growth, dynamics and scale. Stochastic growth can rank candidates differently depending on the use of arithmetic
output or log growth (Lewontin and Cohen, 1969). A controlled dynamic stimulus and common molecular readout supply
a precedent for distinguishing model-based input–output predictions across timescales (Shimizu et al., 2010). Ecological
observations can span several characteristic scales (Levin, 1992). The relevant validation is a declared transition or
perturbation prediction, with the choice of census, clock and aggregation held explicit.
Ecological outcomes. The effects of environmental forcing, heritable change and plasticity on an ecological response
require different measurements (Ellner et al., 2011). Biodiversity experiments can use a Price-like partition with species
yields and mixture baselines (Loreau and Hector, 2001).
The shared-resource witness uses a different carrier that
contains a resource coordinate and transmitted controller types. Its paired interventions target that carrier and its
explicitly specified resource and offspring laws.
Ascertainment and demographic projection. Fixed follow-up and a complete competing-cause label define the
known-law record that parallels classical censored event analysis (Kaplan and Meier, 1958) (Aalen and Johansen, 1978).
Repeated occupancy visits, marked-animal vital-rate studies and multievent encounter histories give distinct designs for
estimating the observation process (MacKenzie et al., 2002) (Lebreton et al., 1992) (Pradel, 2005). Stage-structured
projection additionally requires a mapping from the fitted transitions and reproductive measurements to expected
counts (Fujiwara and Caswell, 2002). The southern elephant seal application illustrates the empirical value of retaining
uncertain reports and a remaining recruitment-identifiability constraint (Desprez et al., 2013).
219

## Page 221

State reduction and record reduction. The all-starts block-sum criterion establishes a finite state quotient (Kemeny
and Snell, 1976). A filter additionally uses the observation likelihood, and forward and backward messages give the
established full-record smoothing construction (Baum et al., 1970) (White et al., 2000). The specific prediction retained
by a survey may use less information than that needed for a joint state-and-record law. The finite ascertainment witness
tests this at a fixed initial preparation and census interval.
Paired observation and partial identification.
Banding-return and multiple-recapture studies motivate using
overlap among linked sources to estimate unseen counts (Lincoln, 1930) (Fienberg, 1972). An avian field study in which
a primary observer announces detections to a secondary observer illustrates how a particular field protocol constrains
an observation model (Nichols et al., 2000). Link’s closed-population counterexamples establish that heterogeneity can
prevent identification even with strictly positive individual detection (Link, 2004). Work on multiple-systems estimation
separates fitting observed histories from assumptions that identify unseen counts, and develops intervals under bounds
on list dependence (Aleshin-Guendel et al., 2024) (Sun et al., 2023). Our paired census example measures an entire
synthetic record law on a known cohort roster, including the misses. It assigns the unresolved part of that law to
different latent causes while preserving specificity and a known total exit mass. Its bounds concern the exact forecast
of this declared finite process.
H.3
Distinguishing implemented mechanisms from research extensions
The implemented synthesis contains native GNN state inference and action scoring, an explicit offspring map, selec-
tion and transmission, finite reproductive sampling, conditional quantitative-genetic examples, and tested generator
reductions. The synaptic example adds approximate precision learning and structural relocation under its own finite
observation model. The imported formal foundations support the named finite propositions with their stated support
assumptions.
The coupled shared-resource study adds an executed finite case of social feedback and ecological inheritance. Native
GNN controllers act on a resource that persists between generations; its subsequent state and individual actions enter
the declared offspring map, and parental sampling transmits inherited controller types. The result concerns the supplied
memory-reset, fixed-population model, its paired controls, and its exact state-space benchmark.
The switching application adds a separate synthetic abundance construction: inherited phenotypes persist through
a shared changing environment, private cues can inform retention or switching, and an external reproductive map
determines expected abundance. Cue-blind switching competitors make diversification a substantive comparator. In-
dependent environmental-history enumeration targets finite-horizon expected log abundance. Integer demographic loss,
measured switching kinetics and biological fitting remain outside that construction.
Richer social interactions and niche-construction mechanisms, measured genetic covariance, demographic abundance
fluctuations and empirical estimation of controller parameters remain prospective extensions. Each requires additional
processes, observations and outcomes that could count against it, while preserving the distinction among inference,
reproductive mechanism, inheritance and numerical validation.
I
Replicated populations and ecological contrasts
I.1
Complete sampling configuration and population-level response summaries
Table 58 lists the sampling configuration, Table 59 the population-level response summaries and Table 60 the effective
parent counts of the quantitative-trait arms.
Table 58: Sampling configuration of the replicated biological populations.
Quantity
Value
seed
20261016
replicates
512
trait population
4096
microbial population
1000
forager population
1000
generations
60
220

## Page 222

Quantity
Value
coverage
0.95
cue strengths
(0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1)
additional costs
(0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.175, 0.2)
Table 59: Population-level response summaries of the replicated biological populations, with a row per retained quantity
and named component: mean and Monte Carlo standard error of each trait, arm or precision carrier.
Quantity
Component
Mean
MCSE
phenology responses
—
−0.5787
0.0026
life history responses
full genetic covariance, foraging investment
0.1208
0.0009
life history responses
full genetic covariance, reproductive allocation
−0.0451
0.0009
life history responses
diagonal genetic covariance, foraging investment
0.1207
0.0009
life history responses
diagonal genetic covariance, reproductive
allocation
−0.0004
0.0009
life history paired difference
foraging investment
0.0001
0.0007
life history paired difference
reproductive allocation
−0.0447
0.0006
microbial endpoint
selection and mutation
0.9164
0.0006
microbial endpoint
selection only
1.0000
0.0000
microbial endpoint
mutation only
0.3308
0.0026
forager endpoint
precision 0
0.0002
0.0000
forager endpoint
precision 2
0.0185
0.0007
forager endpoint
precision 8
0.9813
0.0007
Table 60: Minimum and median effective number of parents in the replicated quantitative-trait populations.
Trait context
Minimum
Median
phenology
3183.9455
3224.4733
life history
3716.9678
3743.5732
The independent sampling unit is a replicate population. Quantitative-trait parent and offspring means are compared
within replicate; full and diagonal genetic-covariance arms retain their stated shared draws. Their paired response
contrast uses between-replicate variation in that contrast. Microbial control arms have independent reproductive draws.
Generation measurements within the same population are dependent and are not counted as independent replicates.
The retained arrays contain every microbial and precision-carrier trajectory, the quantitative-trait response arms, paired
differences, the first-replicate individual cohorts, deterministic reference trajectories, and all cue-cost fitness values. The
clonal breeding-value transmission is a single-generation sampling experiment; repeated quantitative-genetic response
with recombination or changing covariance is not simulated. Microbial and forager trajectories instead retain their fixed
discrete inherited carriers across generations.
Empirical central intervals describe variation among populations at the configured coverage 0.95.
A Monte Carlo
standard error describes numerical uncertainty in a replicate mean. The cue-cost grid is deterministic enumeration
conditional on the categorical A, B, C, and D tables of the authored GNN model models/biological_forager.md,
extracted through the pinned parser and scored by the native GNN posterior and action-score operators, and on the
reproductive law. Along the cue-strength grid only the likelihood A is overridden, and each override is checked against
the file so that B, C, and D remain those of the authored model. More simulated individuals improve numerical char-
acterization of those declared mechanisms; they do not supply observations of a real microbial strain, plant population
or foraging species.
221

## Page 223

J
Supplemental evolutionary information, population histories, and ontology
concordance
J.1
Finite selection information and variational reweighting
Supply a finite log reproductive weight for each ancestral type. Normalized exponential reweighting preserves ances-
tral support and defines the following selection information identity. Its normalizer is reproductive until a likelihood
interpretation is justified (Harper, 2010) (Frank, 2012).
log 𝒵= log ∑
𝑔
𝑝𝑔exp(ℓsel
𝑔),
𝑝sel
𝑔= 𝑝𝑔exp(ℓsel
𝑔−log 𝒵),
𝐷KL(𝑝sel‖𝑝) = 𝔼𝑝sel[ℓsel] −log 𝒵.
(S19)
For a candidate law supported by the ancestral population, the specified selection functional has a nonnegative gap
from its optimum:
ℱℓ(𝑟) = 𝐷KL(𝑟‖𝑝) −𝔼𝑟[ℓsel],
ℱℓ(𝑟) + log 𝒵= 𝐷KL(𝑟‖𝑝sel) ≥0.
(S20)
These dimensionless probability identities do not introduce an organism’s recognition density or physical thermodynamic
energy. The implementation evaluates candidate gaps in log space and tests supported, neutral, scaled, and underflow
cases. Entropy can increase during selection; a positive divergence from the ancestral law does not imply declining
Shannon entropy.
These new numerical identities remain outside the admitted Lean theorem inventory until their
logarithmic support obligations have been proved.
J.2
Transmission, information loss, and descendant trait accounting
Passing selected and ancestral laws through the same stochastic channel contracts their divergence:
𝐷KL(𝐾𝑝sel‖𝐾𝑝) ≤𝐷KL(𝑝sel‖𝑝).
(S21)
Changing only one of those laws changes the reference and does not establish this bound. The stochastic-transmission
Price identity instead accounts for a specified descendant trait map (Price, 1970). For the same trait carrier its matrix
representation is:
𝔼𝐾Sel(𝑝,𝑤)[𝑧] −𝔼𝑝[𝑧] = Cov𝑝(𝑤, 𝑧)̄
𝑤
+ 𝔼𝑝[𝑤(𝐾T𝑧−𝑧)]̄
𝑤
.
(S22)
The imported finite-kernel interface supplies the normalized expectation law. The extended downstream target includes
a general Price declaration for independently specified parental and descendant traits on distinct finite carriers, match-
ing the rectangular numerical interface. A fresh compilation and axiom receipt determines admission for the current
imported revision; the generated theorem inventory alone is not proof evidence. The same-carrier formula above is a
specialization. An unrestricted transmission contribution can reverse the positive fixed-fitness selection contribution.
These identities do not identify causal reproduction or inheritance from observational data.
J.3
Population histories, inference, and conditional variational descriptions
The interpretation of selection as Bayesian updating has motivated a broader Darwinian research program (Campbell,
2016). Its mathematical usefulness depends on retaining the reproductive observation, likelihood interpretation, and
inheritance map. Population-state free-fitness constructions address distributions over evolutionary realizations rather
than an organism’s recognition density (Sella and Hirsh, 2005) (Barton and Coe, 2009). Fitness flux instead summarizes
the selective contribution accumulated along population histories under a specified stochastic process (Mustonen and
222

## Page 224

Lässig, 2010). These approaches extend the questions one can ask without making instantaneous fitness a universal
monotone.
Structured populations and fluctuating environments sharpen the distinction between information and reproductive
value. Sensing and spontaneous switching can have different advantages under different environmental statistics (Kussell
and Leibler, 2005).
Experimental evolution of bacterial switching supplies a biological comparator, rather than a
calibration of the present controller (Beaumont et al., 2009). Genealogical methods distinguish chronological sampling
along lineages from retrospective sampling among descendants and explicitly separate reproductive correlation from
causal trait effects (Nozoe et al., 2017).
Path-based population formulations connect such history comparisons to
information and fitness fluctuation relations under their stated models (Kobayashi and Sughiyama, 2015).
Ecological inheritance requires a persistent environment that organisms modify and later descendants encounter. A
joint agent–environment active-inference simulation illustrates mutual adaptation (Bruineberg et al., 2018), while a
variational interpretation of niche construction develops the broader evolutionary proposal (Constant et al., 2018). The
earlier fixed-world experiments do not implement ecological inheritance. The new shared-resource population explicitly
carries the modified resource between generations, providing a finite synthetic example of that mechanism; it does not
identify an empirical physical boundary. The distinction between using a Markov blanket in a model and identifying a
real organism by that blanket remains a separate theoretical obligation (Bruineberg et al., 2022).
Physical thermodynamic claims require further hypotheses.
A proposed heat-production bound for self-replication
concerns a specified thermal and reverse-process construction (England, 2013). A later critique distinguishes reversal
into reactants from decay into different waste products and challenges a universal relationship between dissipation and
per-capita replication and decay (Kolchinsky, 2024). Neither establishes an identification between this finite model’s
variational objective and metabolic expenditure. These sources motivate explicit extensions and discriminating obser-
vations, rather than additional biological results inferred from the present synthetic calculations.
J.4
Shared histories and the limits of a mean-matched Wright–Fisher census
In the coupled-resource study, the native GNN controller supplies cue-conditioned action probabilities for the inherited
precision types. A physical history 𝐻eco records the 2 cues, 2 realized actions and the following resource, conditional on
the current census state. Separate offspring weights determine the probability 𝑞𝐻of a type-1 parent. The conditional
law is independent Bernoulli draws with that common probability. Marginalization introduces covariance between their
type indicators. The following identities give the within-history and shared-history contributions to the variance of the
descendant fraction and its excess over a mean-matched independent binomial.
𝑌1, 𝑌2 ∣𝐻eco
iid∼Bernoulli(𝑞𝐻),
𝑓off = (𝑌1 + 𝑌2)/2,̄
𝑞𝐻= 𝔼[𝑞𝐻],
Cov(𝑌1, 𝑌2) = Var(𝑞𝐻),
Var(𝑓off) = 𝔼[𝑞𝐻(1 −𝑞𝐻)]
2
+ Var(𝑞𝐻),
Var(𝑓off) −̄ 𝑞𝐻(1 −̄ 𝑞𝐻)
2
= Var(𝑞𝐻)
2
.
(S23)
The moments in Table 61 are computed by exact history enumeration at the configured initial census. Independently,
the enumerated count law gives the same marginal mean and variance. The coupled and decoupled arms retain action-
dependent offspring weights. Neutralizing those weights fixes the parent probability at the initial type frequency, which
removes the shared-history contribution. In this design the coupled and decoupled arms give the same marginal single-
step count law at each current resource and type count. When the agents choose the same action their relative weights
are equal at either resource. When their actions differ they have a single restorer, which is precisely the decoupled
resource baseline. Resource feedback changes the joint resource–count law and can change later census distributions
through that joint state. The single-step variance excess isolates shared action and reproduction history, and it survives
removal of resource feedback.
223

## Page 225

Table 61: Exact single-step census moments by arm at the configured initial census: mean type-1 parent probabil-
ity, within-history variance, shared-history covariance, exact marginal variance and the variance of a mean-matched
independent binomial.
Arm
Mean 𝑞𝐻
Within variance
Shared covariance
Exact variance
Binomial variance
Coupled
0.479274
0.123437
2.6958 × 10−3
0.126133
0.124785
Decoupled
0.479274
0.123437
2.6958 × 10−3
0.126133
0.124785
Neutral
0.500000
0.125000
0.0000
0.125000
0.125000
J.5
Renormalization, path descriptions and the boundary of a finite analogue
A path probability, a distribution over inherited types and a coarse generator answer different questions. The published
variational synthesis connects its path and evolutionary descriptions through a conditional fitness lemma (Friston et al.,
2023). The finite studies instead declare their reproduction and inheritance laws directly. This permits exact accounting
and predictive comparisons while leaving the physical partition and genotype-to-path identification as separate biological
hypotheses.
A dynamical scale transformation should identify what is eliminated, which effective law replaces it and how time or other
units are changed. Wilson’s effective-description program and Polchinski’s cutoff construction provide distinct classical
reference points (Wilson, 1983) (Polchinski, 1984). The finite generator hierarchy implements an explicitly declared
dynamical analogue.
Its memory, initial-forcing and resolvent terms expose what an instantaneous approximation
discards; they do not turn aggregation into a full implementation of the source’s spatial grouping and temporal reduction.
The free-energy sign remains equation-consistent throughout. Variational free energy is bounded below by negative
log evidence under its stated support conditions; negative VFE supplies a lower bound on log evidence. The published
source’s variational decomposition supports that convention despite an imprecise bound description in its accompanying
remark. A finite posterior identity can check the probability relation without establishing the physical least-action and
partition assumptions used in the broader source argument.
J.6
Curated ontology and knowledge concordances
Generalized Notation Notation owns the model specification and admitted numerical backend. FEP_Formal owns the
imported theorem foundations. The Active Inference Ontology and cognitive knowledge base serve separately as source-
bound vocabulary and conceptual concordances. Genuine opaque ontology identifiers, definition availability, revision
pins, mapping relations, and interpretive boundaries are recorded in Table 62. A registry rendering establishes neither
an exact semantic equivalence nor local source verification. The separate source verifier checks the selected owner bytes
and actual targets.
K
Curated concept concordance
Registry-only rendering; local source verification is a separate operation.
Table 62: Ontology concordance by source, with opaque identifiers, definition availability, revision pins, mapping rela-
tions and interpretive boundaries.
Project concept
Ontology mapping
Cognitive document
Scope boundary
Generative model
term-generative-model
(close; definition_present)
1. Probability Model
(related)
Agent assumptions remain
separate from the physical
world and the reproductive
map.
Generative process
term-generative-process
(close; definition_present)
Generative Process
(related)
A correct dictionary link
does not establish that the
agent model matches the
world.
224

## Page 226

Project concept
Ontology mapping
Cognitive document
Scope boundary
Hidden state
term-hidden-state (close;
definition_present)
1. State Space Model
(related)
Population type frequency
and an individual
hidden-state belief are
separate variables.
Observation
term-observation (related;
definition_present)
1. State Space Model
(related)
The ontology describes
observation partly as belief
updating; this project
distinguishes the datum
from its update.
Likelihood
term-likelihood (related;
definition_present)
Joint Distribution (related)
The canonical target now
has a primary definition;
matrix normalization is
checked elsewhere.
Transition kernel
term-transition (related;
definition_present)
1. State Space Model
(related)
A transition label cannot
certify array orientation or
a transmission mechanism.
Prior belief
term-prior (close;
definition_present)
2. Prior Beliefs (related)
Inherited population
frequencies are not
automatically an organism
prior.
Posterior belief
term-posterior (close;
definition_present)
Inference Methods (related)
Posterior normalization
requires positive evidence;
production inference uses
the admitted GNN runner.
Outcome preference
term-preference (close;
definition_present)
Decomposition 1:
Epistemic and Pragmatic
Value (related)
Preferences need not equal
offspring output, survival
probabilities or observed
fitness.
Policy
term-policy (related;
definition_present)
Sophisticated Inference
(related)
A contingent
observation-dependent plan
is richer than the
vocabulary definition as a
sequence of actions.
Policy selection
term-policy-selection (close;
definition_present)
Policy Selection (related)
This score rule is the
implemented controller
convention, not a general
optimal-control theorem.
Action
term-action (close;
definition_present)
2. Action (related)
Changing an agent action
does not itself specify
ecological inheritance or a
population-level objective.
Policy precision
term-precision (related;
definition_present)
Policy vs sensory/state
precisions (related)
The ontology defines
Precision; policy and
sensory precisions are not
interchangeable
parameters.
Parameter learning
term-learning (close;
definition_present)
Dirichlet Learning (related)
Supervised conjugate
updates and approximate
latent fractional counts
have different evidential
status.
225

## Page 227

Project concept
Ontology mapping
Cognitive document
Scope boundary
Variational free energy
term-variational-free-energy
(close; definition_present)
Formal Definition (related)
This information-theoretic
quantity is not a measured
thermodynamic free energy
or a reproductive rate.
Expected free energy
term-expected-free-energy
(close; definition_present)
Decomposition 2: Risk and
Ambiguity (related)
Decompositions depend on
the stipulated predictive
law and preference
normalization; no universal
fitness identity follows.
Likelihood ambiguity
term-ambiguity (related;
definition_present)
Decomposition 2: Risk and
Ambiguity (related)
The controlled vocabulary
uses a broader ambiguity
sense; the numerical
definition is conditional
entropy.
Entropy
term-entropy (related;
definition_present)
Information-Theoretic
Interpretation (related)
The target now has a
primary definition; nats,
thermodynamic entropy
and demographic variation
remain distinct.
Relative entropy
term-relative-entropy (close;
definition_present)
KL Divergence as
Divergence Function
(related)
The admitted Lean
upstream totalizes real
division; zero-support
claims require separate
hypotheses.
Markov blanket
term-markov-blanket
(related;
definition_present)
Conditional Independence
Structure (related)
No organism, population or
niche boundary is certified
as a Markov blanket by
this concordance or the
finite controller.
Evolution
term-evolution (related;
definition_present)
Relation to Active
Inference (related)
A canonical Evolution
entry and an algebraic
analogy do not establish
universal free-energy
minimization.
Reproductive weight
term-fitness (related;
definition_present)
Population and Ecosystem
Biology (related)
The target now has a
primary definition;
arithmetic offspring and
geometric temporal growth
are different summaries,
and neither is automatically
model evidence.
Selection
term-selection (related;
definition_present)
Interpretations (related)
Likelihood reweighting
equals Bayes only under
the explicit correspondence;
mutation, drift and
frequency dependence
change the process.
Bayesian conditioning
term-bayesian-inference
(close; definition_present)
Inference Methods (related)
The shared
normalized-product form is
not evidence that a
biological population
represents organism beliefs.
226

## Page 228

Project concept
Ontology mapping
Cognitive document
Scope boundary
Information geometry
term-information-geometry
(related;
definition_present)
Natural Gradient Descent
(related)
An imported reference
signature does not prove a
new downstream
evolutionary equivalence or
biological implementation.
Coarse-graining
term-coarse-graining
(related;
definition_present)
Renormalization Groups:
Overview and Principles
(related)
A finite projection can
discard predictive
information.
Renormalization
additionally requires an
explicit scale
transformation and a
declared flow or iteration.
Niche construction
term-niche-construction
(related;
definition_present)
The Niche Construction
Perspective (related)
The reciprocal pathway is
stipulated in a synthetic
world. It provides no
evidence for genomic
encoding of a generative
model or a common
free-energy objective across
organisms.
Finite population census
term-population (related;
definition_present)
3. Genetic Drift (related)
The upstream example uses
2N diploid gene copies. Our
N counts haploid offspring
slots. Neither population
law is an agent belief.
Shared-history census
variance
term-variance (related;
definition_present)
3. Genetic Drift (related)
A binomial at the mean
parent probability omits
shared-history covariance.
Variance here is measured
on census fractions, with no
identification as sensory
precision.
Inherited and expressed
phenotype
term-phenotype (related;
definition_present)
Prediction of response to
selection (related)
Action-dependent switching
and breeding-value
response are different
constructions. Inheritance
of the expressed type is
supplied by the finite study.
Additive covariance and
trait response
term-genetic (related;
definition_present)
Variance components and
heritability (related)
Phenotypic covariance
determines the regression
normal equation. Selection
association alone supplies
neither additive inheritance
nor identification of a
causal trait effect.
Conditional offspring law
term-conditional-
probability (related;
definition_present)
Joint Distribution (related)
Conditioning in a
reproductive law does not
make its input an agent
observation or its
probability a GNN
posterior.
227

## Page 229

The production atlas also reads each authored model’s actual parser annotations. It verifies that the vocabulary bytes
admitted from GNN match the ontology bridge’s declared-label input, then checks resolved identifiers against canonical
ontology terms. Table 63 counts the models making each declaration. An unresolved row retains its authored GNN label
and has no canonical target. The local conceptual comparisons for likelihood, transition and preference are qualified
separately in Table 62. This source join checks interoperability and does not establish semantic identity or biological
evidence.
Table 63: Native GNN ontology annotations by variable, with the authored label, the canonical target where the label
resolves and the number of models making the declaration.
Variable
Authored GNN label
Canonical target
Models
A
LikelihoodMapping
term-likelihood
10
A_dependent
LikelihoodMapping
term-likelihood
1
A_detection
LikelihoodMapping
term-likelihood
1
A_hidden
LikelihoodMapping
term-likelihood
1
A_phase
LikelihoodMapping
term-likelihood
1
A_world0
LikelihoodMapping
term-likelihood
1
A_world1
LikelihoodMapping
term-likelihood
1
A_world2
LikelihoodMapping
term-likelihood
1
B
TransitionMatrix
term-transition
8
C
Preferences
term-preference
6
D
Prior
term-prior
13
D_block
Prior
term-prior
1
D_dependent
Prior
term-prior
1
D_opposing
Prior
term-prior
1
E_stay
Habit
Unresolved
1
E_switch
Habit
Unresolved
1
gamma_rate
GammaParameter
Unresolved
1
gamma_shape
GammaParameter
Unresolved
1
h
HiddenState
term-hidden-state
1
o
Observation
term-observation
14
precision
Precision
term-precision
1
precision_hypothesis
Precision
term-precision
1
s
HiddenState
term-hidden-state
13
u
Action
term-action
6
The resource-context GNN model and its separate reproductive audit extend the model surface with explicit assumptions.
They describe a synthetic lifetime with environmental predictions. Those lifetime audits do not themselves simulate
population-coupled ecological inheritance, structured genealogical sampling, or measured biological data. The separate
coupled-resource study adds persistent environmental feedback and explicit parental draws, with an independently
enumerated population benchmark. The audit retains native GNN operation counts, source hashes, enumerated episode
probabilities and log offspring factors, and counterexample controls in its own receipt. A changed source requires a fresh
receipt; prior manuscript artifacts remain historical.
K.1
Recent mechanisms, structured model uncertainty, and empirical comparators
Recent work makes the learning–evolution bridge more discriminating. A computational construction shows how col-
lective selection for Bayesian estimation can support Darwinian dynamics among representational units (Csillag et al.,
2025). This is a mechanism with specified information transmission and sampling, rather than a universal interpretation
of every replicator equation. Biochemical habituation models supply a distinct memory mechanism based on feedback
and timescale separation (Eckert et al., 2024). A learned response therefore need not be identified with an explicitly
represented posterior or inherited likelihood parameters.
A recent single-cell study combines learning-agent simulations with predictive cue-stress conditioning in Capsaspora
(Knafo et al., 2026). It supplies a concrete comparator for prospective cue interventions, while its conditioned survival
228

## Page 230

contrast alone does not establish inherited model parameters or validate the present controller. A niche-construction
model links memory costs, environmental persistence and ownership of learned resources (Lee et al., 2024). Its con-
trasting private- and shared-resource regimes motivate the persistent-resource mechanism now executed in the coupled
study and the additional memory and access mechanisms needed for richer evolutionary extensions. A resource-context
label alone does not supply those mechanisms.
The scope of epistemic action also needs care. An active-reasoning simulation distinguishes information about model
structure from information about states or parameters and uses Bayesian model reduction to guide observations (Friston
et al., 2026). The present action score does not acquire that structural information term merely because its likelihood
model is inherited. A recent review organizes conditional correspondences between expected free energy and decision,
information and control objectives while excluding several broader physical and learning questions (Sweeney et al., 2026).
These scope restrictions support explicit ablations under a shared world and reproductive map.
At a collective level, simulated parameter estimation reveals nontrivial relationships between individual and group gen-
erative models under specified boundary assumptions (Waade et al., 2025). A successful aggregate model does not itself
identify group reproduction or causal group fitness. Physical costs are another independent bridge: a thermodynamic
account explicitly distinguishes usable energy flows from variational free energy (Fields et al., 2024). Its physical and
information-theoretic assumptions cannot be inferred from this project’s dimensionless numerical objective.
The controlled vocabulary is cited to its archived content release (Active Inference Institute, 2023), with current schema,
opaque term IDs and default-branch revision bound separately by the concordance. Current GNN and FEP_Formal
software citations identify their version-specific archives (Friedman, 2026c) (Friedman, 2026b); the actual imported code
is additionally pinned to the current inspected commits. A concept DOI, release archive, moving branch and executed
source snapshot answer different provenance questions.
The numerical and figure-producing infrastructure is credited through its canonical software papers: NumPy (Harris
et al., 2020), SciPy (Virtanen et al., 2020) and Matplotlib (Hunter, 2007). The software inventory binds the installed
releases independently of these foundation articles. JAX is credited through its oﬀicial repository citation and the
recorded execution version; the recommended citation supplies no DOI.
K.2
Generalized probabilistic theories, quantum computing, and cryptography
These usages sit outside the biological argument of the main text and are easily conflated with it. Generalized proba-
bilistic theories provide a precise mathematical meaning for alternatives to classical and quantum state spaces (Barrett,
2007).
They are prospective here.
Post-quantum cryptography instead concerns classical cryptographic protection
against quantum adversaries (National Institute of Standards and Technology, 2024). None of them licenses a claim
that biological evolution has entered a demonstrated post-quantum dynamical regime.
Quantum computing requires an encoding, a resource and noise model, and evidence for the claimed computational ad-
vantage (Preskill, 2018). Post-quantum cryptography concerns classical algorithms intended to resist quantum-computer
adversaries, as in a lattice-based key-encapsulation standard (National Institute of Standards and Technology, 2024). It
supplies a technological horizon rather than a biological inference mechanism. Keeping these meanings separate makes a
broader research program possible without assigning the same evidence to representational recovery, molecular physics
and computational implementation. The classical stored-bit rival in the operator Results shows why: the tested order
tables do not by themselves require an operator description.
L
Visual atlas and software provenance
L.1
Finite information identities and their transmission boundary
The visual atlas evaluates the declared finite selection identities across ancestral laws and reproductive weight ratios.
Selection information measures displacement from the ancestral law, while Shannon entropy measures dispersion within
a law; their signs need not agree (Frank, 2012).
The specified variational gap belongs to the declared normalized
reweighting problem (Harper, 2010). Passing the laws through the same noisy channel tests loss of distinguishability
under the same reference transformation.
The quantities appear on the same declared laws in Figure 31.
229

## Page 231

−3
−2
−1
0
1
2
3
Log weight ratio
0.2
0.4
0.6
0.8
Ancestral first-type frequency
A  Selection information (nats)
−3
−2
−1
0
1
2
3
Log weight ratio
0.2
0.4
0.6
0.8
Ancestral first-type frequency
B  Change in Shannon entropy (nats)
0.0
0.2
0.4
0.6
0.8
1.0
Candidate first-type frequency
0.0
0.2
0.4
0.6
0.8
KL(candidate || selected), nats
C  Specified variational gap
selected law: r = 0.4
0.0
0.1
0.2
0.3
0.4
0.5
Symmetric type-flip probability
0.00
0.05
0.10
0.15
0.20
KL(K selected || K prior), nats
D  The same channel acts on each law
ancestral p = 0.2
ancestral p = 0.5
ancestral p = 0.8
0.0
0.2
0.4
0.6
0.8
1.0
Selection information (nats)
−0.4
−0.2
0.0
0.2
0.4
Entropy change (nats)
Selection information and what survives transmission
The black contour marks no entropy change. The channel acts on each distribution.
Figure 31: Finite selection information, Shannon entropy change, a specified variational gap, and common-channel
contraction. All quantities are computed from declared finite probability laws.
230

## Page 232

The transmission witness separates selection from a subsequent type-flip map. A positive selection contribution does not
constrain the sign of an unrestricted transmission contribution. The bar witness’s ancestral law, reproductive weights,
common ancestral and descendant trait, swap kernel and computed contributions are retained with the atlas arrays; the
heatmap marks its coordinate. The weighted Price partition accounts for the declared descendant trait map without
identifying a causal inheritance mechanism from observations (Price, 1970).
The marked case in Figure 32 connects the sign change on the surface with the components in the bar comparison.
0.0
0.2
0.4
0.6
0.8
1.0
Type-flip probability
0.2
0.4
0.6
0.8
Ancestral first-type frequency
bar witness: (1, 0.5)
A  Net mean fixed-fitness change
selection
transmission
net change
Type swap K=[0, 1; 1, 0]
−0.3
−0.2
−0.1
0.0
0.1
Change in the same fixed-fitness mean
B  Retained Price partition
p=(0.5, 0.5); w=(2, 1); z=(2, 1)
−0.75
−0.50
−0.25
0.00
0.25
0.50
0.75
Selection-only monotonicity does not extend to arbitrary transmission
Figure 32: A declared type-flip transmission law can reverse the increase in the same fixed-fitness mean. The marked
witness retains p=(0.5, 0.5), w=z=(2, 1), K=[[0, 1], [1, 0]], and the weighted Price contributions.
L.2
A population-flow counterexample and a native generative controller
The cycling witness integrates the stated antisymmetric replicator flow from distinct initial population laws. Simplex
conservation and a product invariant are checked without clipping or renormalizing the trajectories. This is an explicit
mathematical population example: it supplies neither organism beliefs nor thermodynamic units. Its cycling trajectories
limit claims that every evolutionary process strictly improves a common scalar objective (Taylor and Jonker, 1978).
Figure 33 shows phase trajectories from the retained initial laws and the type-frequency time series from the first.
The resource-context controller has a different role. Its generative model is authored in GNN and extracted through the
admitted current source. Native GNN methods condition the displayed beliefs and supply the EFE action scores; the
local SciPy softmax converts those scores into action probabilities under the declared policy precision and uniform action
prior. Likelihoods describe cues, transition kernels describe action-conditioned predictions, the state prior initializes
beliefs, and preferred outcomes encode the stipulated controller objective.
Raw preference utilities and normalized
preferred outcomes require an independent reproductive bridge before either can acquire an offspring interpretation.
Figure 34 connects the model tables and posterior updates to the action readout produced by the external softmax.
L.3
Software selection, execution evidence, and retained artifacts
Table 64 records the current stable software selection observed in primary metadata and the compatible upstream
compiler policy. Its observation date fixes the meaning of current for this source cut; a registry update requires renewed
validation. The runtime verifier separately requires the selected Python interpreter and installed package versions, while
the native formal receipt establishes compiler and axiom admission for its own closure.
231

## Page 233

type 1
type 2
type 3
A  Initial laws; dots mark starts
0
10
20
30
40
50
60
70
80
Dimensionless time
0.1
0.2
0.3
0.4
0.5
0.6
0.7
Population frequency
B  Frequency changes without strict global progress
type 1
type 2
type 3
Frequency cycling in an antisymmetric population game
The paths and time series come from the same specified replicator system.
Figure 33: An antisymmetric rock-paper-scissors replicator cycles from distinct initial population laws, limiting universal
claims of strict scalar progress.
Table 64: Selected software versions and the authority that fixes each selection, observed in primary metadata.
Component
Selected version
Selection authority
basedpyright
1.40.2
Latest stable observed
jax
0.12.0.1
Latest stable observed
jaxlib
0.12.0.1
Latest stable observed
matplotlib
3.11.2
Latest stable observed
numpy
2.5.4
Latest stable observed
packaging
26.3
Latest stable observed
pillow
13.0.0
Latest stable observed
pydantic
2.14.3
Latest stable observed
pytest-cov
7.1.0
Latest stable observed
pytest
9.2.0
Latest stable observed
ruff
0.17.4
Latest stable observed
scipy-stubs
1.18.1.1
Latest stable observed
scipy
1.18.1
Latest stable observed
typing-extensions
4.16.0
Latest stable observed
pyyaml
6.0.3
Latest stable observed
markdown-it-py
4.2.0
Latest stable observed
pypdf
7.0.0
Latest stable observed
defusedxml
0.7.1
Latest stable observed
Python
3.15.2
latest-stable
uv
0.13.7
latest-stable
Lean
4.36.0
current-upstream-pin
Mathlib
fc4f59e577fe…
current-upstream-pin
docxology/template
b0bb1b2f8e8b…
current-upstream-pin
Pandoc
3.14
latest-stable
Pandoc Crossref
0.3.26
latest-stable
XeTeX
0.999998
latest-stable
BibTeX
0.99e
latest-stable
TeX Live
2026
latest-stable
232

## Page 234

0
1
2
Hidden state
0
1
2
Observed cue
0.80
0.15
0.05
0.15
0.70
0.15
0.05
0.15
0.80
A  Authored likelihood A
0
1
2
Current state
0
1
2
Next state
0.85
0.30
0.05
0.14
0.60
0.30
0.01
0.10
0.65
B  Transition: exploit
0
1
2
Current state
0
1
2
Next state
0.65
0.10
0.01
0.30
0.60
0.14
0.05
0.30
0.85
C  Transition: restore
0
1
2
Hidden state
0
1
2
Observed cue
0.76
0.19
0.05
0.12
0.76
0.12
0.05
0.19
0.76
D  Native GNN posteriors
0
1
2
Observed cue
0
1
4
16
Policy precision
0.50
0.50
0.50
0.55
0.53
0.50
0.69
0.63
0.51
0.96
0.90
0.53
E  Probability of restoring
0
1
2
State / outcome category index
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
Probability
F  Distinct probability roles
D: state prior (solid)
C: outcome preference (hatched)
0.0
0.2
0.4
0.6
0.8
1.0
Probability
How the GNN resource model maps cues to actions
A–E share a probability scale. F separates the state prior from outcome preferences.
Figure 34: The GNN-authored resource-context controller: explicit tables, native posterior conditioning and EFE action
scoring, and restore probabilities obtained by local SciPy softmax of those scores. State priors and outcome preferences
have distinct roles; outcome preferences are not reproductive fitness.
233

## Page 235

Versions are an observation at 2026-11-08T18:33:09.930762+00:00; actual environment verification is recorded separately.
Commit identifiers are abbreviated only for display; the inventory and linked manifests retain full identities.
The full reproduction runs the atlas in a separate Python process, retaining its own native-operation epoch and all source
admissions. Its offline HTML gallery embeds the SVG figures and links the accompanying PNG, SVG, PDF, array and
summary files. The main receipt hashes that gallery and the nested artifacts alongside the manuscript, recording the
same local source cut. Numerical information identities and cycling witnesses remain separate from the named Lean
theorem inventory and do not constitute empirical biological validation.
L.4
Native template publication contract
The combined manuscript is rendered through the imported docxology/template public rendering API at the exact
source revision in the software table. Its native cover consumes the project title, author block, contact and ORCID
metadata, version date, and generated graphical abstract. The numerical study and token ledger are hydrated before
the renderer consumes them; no private manuscript is placed in the public template repository. The retained rendering
receipt binds source owner hashes, native module origins, cover configuration, and compiled artifacts.
Every displayed mathematical statement is a labeled equation environment whose number is assigned by the TeX counter.
Main-text and supplemental counters have distinct hyperlink destinations. Source checks reject manual equation tags
and unlabeled displays; the compiled auxiliary ledger must contain exactly the registered equation labels, each with a
unique printed number and destination. Bibliography, unresolved-reference, and source-reconstruction checks remain
required after native rendering.
234

## Page 236

M
Objective alignment, support and proof conditions
M.1
Recognition, policy, and reproductive updates have different domains
The generative model fixes how hidden states predict observations and how actions predict later states. The agent’s
recognition law is a distribution on hidden states, its action policy is a distribution on actions, and the selected population
law is a distribution on inherited types.
These carriers and their objectives must be specified before an inference–
evolution correspondence is asserted (Harper, 2010) (Da Costa et al., 2020).
Layer
Inputs fixed during a comparison
Updated or evaluated object
State inference
Generative model, prior, and an
observation with positive evidence
Recognition law on hidden states
Action selection
Belief, predictions, preferences,
precision, and action prior
A distribution on actions
Episode reproduction
World laws, positive offspring factors,
and finite action costs
Realized and expected log offspring
Population selection
Ancestral type law, weights, and
transmission
Relative inherited-type frequencies
Population histories
An environment and population
transition process
A distribution on paths or a long-run
growth quantity
The project implements the behavior-to-offspring map separately from the imported GNN policy. Its geometric bridge
and arithmetic offspring expectation answer different questions. Neither makes recognition free energy, expected free
energy, mean reproductive weight, and long-run log growth a single universal objective (Millidge et al., 2021) (Kelly,
1956) (Gillespie, 1974).
A prior tilted by a finite score nevertheless supplies a common variational construction: relative entropy minus expected
score is minimized by the tilted law on its supported simplex. The action score, population log reproductive weight,
and observation log likelihood play different roles in this construction. Zero likelihoods can remove occupied prior types
in the admitted algebraic Bayes correspondence; they fall outside the strictly positive finite-log support-preservation
contract. Shared Gibbs form is thus a conditional mathematical correspondence whose biological inputs remain to be
supplied.
M.2
Equality of action policies requires equality of action odds
For a cue with positive world probability and positive evidence for the agent’s observation update, define the action’s
expected log offspring under the supplied world cue posterior and transition law. Compare the implemented uniform-
prior EFE policy with a hypothetical entropy-regularized policy for that reproductive value:
𝑉rep(𝑎, 𝑜) = ∑
𝑠,𝑠′
𝜌∗(𝑠∣𝑜)𝐵∗(𝑠′ ∣𝑠, 𝑎)[log 𝑅(𝑠′, 𝑎) −𝑘(𝑎)],
𝜋rep(𝑎∣𝑜) =
exp{𝜂rep𝑉rep(𝑎, 𝑜)}
∑𝑏exp{𝜂rep𝑉rep(𝑏, 𝑜)},
log 𝜋𝑔(𝑎∣𝑜)
𝜋𝑔(𝑏∣𝑜) = −𝛾{𝒢𝑔(𝑎; 𝑜) −𝒢𝑔(𝑏; 𝑜)},
𝜋𝑔(⋅∣𝑜) = 𝜋rep(⋅∣𝑜) ⟺
−𝛾{𝒢𝑔(𝑎; 𝑜) −𝒢𝑔(𝑏; 𝑜)} = 𝜂rep{𝑉rep(𝑎, 𝑜) −𝑉rep(𝑏, 𝑜)}
(∀𝑎, 𝑏).
(S24)
The comparison uses finite nonnegative precisions and uniform action priors. It is a finite analytical criterion: taking
policy ratios cancels their normalizers, and equality of all ratios implies equality after normalization. It compares com-
plete action distributions, a stronger requirement than agreement on a preferred action. A nonuniform prior contributes
additional log-prior odds. The world posterior used to evaluate offspring can differ from the agent’s recognition law.
235

## Page 237

The hypothetical reproductive policy is introduced for comparison; it is not an additional implemented controller or an
admitted Lean theorem. The supplied world law makes its action evaluation explicit, while causal identification from
biological observations remains a separate task. Changing the external offspring table while holding the agent model
fixed can change reproductive action values without changing native EFE scores. Such a perturbation directly tests an
asserted objective identification.
M.3
A channel preserves selection information only under a suﬀiciency condition
The numerical transmission calculation sends selected and ancestral laws through the same channel. Finite exponential
weights preserve ancestral support, so the following conditional laws are defined at every output with positive selected
mass. Factoring the corresponding joint laws by their output marginals yields:
𝑝(𝑔∣ℎ) = 𝐾ℎ𝑔𝑝𝑔
(𝐾𝑝)ℎ
,
𝑝sel(𝑔∣ℎ) =
𝐾ℎ𝑔𝑝sel
𝑔
(𝐾𝑝sel)ℎ
,
𝐷KL(𝑝sel‖𝑝) −𝐷KL(𝐾𝑝sel‖𝐾𝑝) =
∑
ℎ∶(𝐾𝑝sel)ℎ>0
(𝐾𝑝sel)ℎ𝐷KL(𝑝sel(⋅∣ℎ)‖𝑝(⋅∣ℎ)) .
(S25)
The loss is a weighted conditional divergence. It vanishes exactly when the ancestral conditional laws agree for every
selected output of positive probability. Equivalently, the selected-to-prior ratio is constant among occupied ancestors
capable of generating each output.
A deterministic partition can therefore lose type identity while preserving this
selection contrast when log weights are constant within its occupied blocks. Identical-column transmission erases the
contrast, whereas identity transmission preserves it (Frank, 2012).
This is an analytical refinement of the implemented divergence difference. The numerical API does not currently evaluate
the conditional remainder or certify its equality condition. The imported finite-information owner proves a joint KL
chain rule under a strictly positive reference law and reference kernel. The extended downstream target now uses it to
preserve the selected-to-ancestor contrast when the ancestor and transmitted output are retained. Its ancestral reference
and channel are strictly positive. Discarding ancestry and allowing sparse channels require additional support reasoning;
the sparse marginal remainder and equality criterion remain outside this joint-preservation result.
M.4
Each displayed equation has a stated proof status
The following crosswalk lists, for each display in a maintained display-to-theorem map, the theorem in the downstream
target, the hypotheses it needs, and the divergence convention. Totalized finite divergence assigns a finite value to
sparse arguments through the upstream definition. The extended-real divergence is infinite when support is violated.
The sparse output-channel remainder is an analytical statement without a compiled counterpart, whereas the strictly
positive joint chain-rule application is covered formally. Solver and sampling displays are numerical controls. Theorem
names are read from the Lean source when the table is generated. Generation fails if a listed theorem is absent or if a
display in the map lacks a row (Table 65). Displays outside the map have no compiled counterpart recorded here.
Table 65: Equation-to-theorem crosswalk. Theorem names are declarations in the Evolution namespace. Compiled rows
name the downstream theorem, partial rows have a compiled counterpart for the named part only, analytical rows lack
a compiled counterpart, and numerical rows are solver or sampling controls.
Equation
Theorem
Hypotheses
Divergence
Status
(3)
selection_eq_posterior
Nonnegative weights, positive
mean
Not
applicable
Compiled
(8)
weighted_price, selection_mutatio
n_price
Nonnegative weights, positive
mean weight; assigned
descendant trait or
shared-carrier kernel
Not
applicable
Compiled
(S26)
selection_mutation_price_general
Distinct carriers, positive mean
weight
Not
applicable
Compiled
(S27)
selection_mutation_changed_evalu
ation
Shared carrier, paired
evaluations
Not
applicable
Compiled
236

## Page 238

Equation
Theorem
Hypotheses
Divergence
Status
(61)
selection_comp
Product weight has positive
mean
Not
applicable
Compiled
(4)
likelihood_selection_attains_vfe,
likelihood_selection_unique_vfe
Positive predictive evidence
Totalized
finite
Compiled
(5)
policy_posterior_eq_selection
Full support, any real precision
Not
applicable
Compiled
(6)
infer_select_act_expected_output
Full support, consistent interface
Not
applicable
Compiled
(37)
rg_nested_two_lag_defect
Product of fine propagators
Not
applicable
Compiled
(54)
pairedRead_prevalence_identified,
pairedRead_calibration_unique
Specific reads, conditionally
independent detection (the
overlap weight is the product of
the read weights), positive
overlap
Not
applicable
Compiled
(62)
selection_fitness_gain, selection
_mean_fitness_nondecreasing
Nonnegative weights, positive
mean; a single weight function
evaluated before and after
Not
applicable
Compiled
(67)
linear_selection_normal_equation
s, linear_selection_price_differe
ntial
Residual orthogonal to the
measured traits; selection
differential only, no transmission
term
Not
applicable
Compiled in
part
(64)
sample_average_covariance, indica
tor_covariance
Nonempty census; common
within-draw covariance,
vanishing cross-draw covariance;
inverse-census scaling and
Bernoulli factor only
Not
applicable
Compiled in
part
(16)
doobKernel_mul_weight, doobKernel
_two_step_weight, doobKernel_comp
_of_positive
Finite horizon, nonnegative
terminal weight, positive
endpoint evidence; any fallback
row at zero evidence
Not
applicable
Compiled in
part
(58)
censorAt_observed_deadline,
censorAt_nested, censorAt_map_nes
ted
Finite window, deadline within
the window; events at or before
the deadline retained, later
events censored
Not
applicable
Compiled in
part
(58)
deadlineCauseWeight_nonnegative,
deadlineCauseWeight_after_censor,
deadlineCause_evidence_censor, de
adlineCause_conditioning_censor
Indicator cause-by-deadline
likelihood; positive event
probability for conditioning
Not
applicable
Compiled in
part
(58)
later_deadline_not_recoverable_f
rom_censoring, later_deadline_evi
dence_not_recoverable
Earlier deadline strictly before a
later deadline inside the window;
no universal likelihood of the
earlier record
Not
applicable
Compiled in
part
(55)
pairedRead_competing_prevalence_
sharp
Real-valued algebra over
caller-supplied masses; interval
sharpness only, no
inclusion-exclusion content
Not
applicable
Compiled in
part
(42)
finiteKL_partition_reference_lif
t
Strictly positive reference,
positive block masses under each
law, supplied conditional lift;
chain identity only
Totalized
finite
Compiled in
part
237

## Page 239

Equation
Theorem
Hypotheses
Divergence
Status
(43)
rg_coarse_KL_change, rg_coarse_KL
_increases_iff, rg_coarse_KL_cont
raction_from_reference_lift
Caller-supplied real splits at
each time; algebraic corollary
with no KL content
Not
applicable
Compiled in
part
(44)
coarse_vfe_reference_lift_gap
Strictly positive posterior,
positive block masses, shared
evidence term; gap identity only
Totalized
finite
Compiled in
part
(50)
map_forwardBackwardSmoothing_of_
pullback
Nonnegative messages, positive
evidence, backward message
pulled back from the readout;
the message recursion is not
formalized
Not
applicable
Compiled in
part
(52)
smoothingNormalizer_preserved_fo
rall_iff
Finite carriers, equality for every
preparation law; signed weights
permitted
Not
applicable
Compiled
(51)
weighted_block_preservation_iff_
rowwise
Weighted block-mass
preservation for every
preparation law; finite rowwise
test, signed weights permitted
Not
applicable
Compiled in
part
(47)
weighted_block_preservation_iff_
rowwise
Single-step equivalence under a
survival weight; the implication
for every later lag is not
formalized
Not
applicable
Compiled in
part
(S25)
selection_joint_information_pres
erved
Joint law, strictly positive prior
and channel
Totalized
finite
Compiled
(S25)
None
Sparse channel, output marginal
remainder
Extended-real
Analytical
(34)
None
Matrix exponential solver
tolerance
Not
applicable
Numerical
(1)
None
Independent replicate sampling
Not
applicable
Numerical
M.5
Changed fitness evaluation contributes another term
The admitted rectangular Price theorem compares independently supplied parental and descendant observables:
𝔼𝐾Sel(𝑝,𝑤)[𝑦desc] −𝔼𝑝[𝑧] = Cov𝑝(𝑤, 𝑧)̄
𝑤
+ 𝔼𝑝[𝑤(𝐾T𝑦desc −𝑧)]̄
𝑤
.
(S26)
For a shared type carrier, let the later evaluation function differ from the function used for selection. Adding and
subtracting the descendant expectation of the earlier function gives:
𝑝+ = 𝐾Sel(𝑝, 𝑤),
𝔼𝑝+[𝑤+] −𝔼𝑝[𝑤] = Var𝑝(𝑤)̄
𝑤
+ 𝔼𝑝[𝑤(𝐾T𝑤−𝑤)]̄
𝑤
+ 𝔼𝑝+[𝑤+ −𝑤].
(S27)
The contributions are fixed-function selection, transmission evaluated with that same function, and changed evaluation.
Only the first has the stated nonnegative sign. The last may reflect an environmental change or a changed evaluation
rule; biological attribution requires a specified mechanism and observations (Price, 1970) (Price, 1972a).
Different
carriers require an explicit comparison map before evaluation functions can be subtracted. These commensurability
conditions are additional to the algebraic fact that the observables are real valued.
238

## Page 240

Frequency-dependent weights also change when they are evaluated at the new population. Separating environmental
and frequency contributions requires a declared intermediate counterfactual evaluation; interactions can make that
attribution depend on the chosen order. The total identity alone does not identify a unique causal partition.
The rectangular Price display corresponds to its downstream declaration. The changed-evaluation display is now also
a named declaration in the extended target, using the existing fitness-change identity and expectation linearity. Fresh
compiler admission is recorded in the formal receipt. Its same-carrier accounting does not identify the ecological process
that changes the evaluation, and the unrestricted signs prevent a fixed-fitness result from becoming an unqualified
improvement claim across environments.
M.6
A proof program that reuses the existing foundations
The extended downstream theorem families cover finite expectations and variance, neutrality and scale invariance,
likelihood-based Bayes correspondence, fixed-fitness selection, and total-expectation and Price accounting through nor-
malized transmission. They now include fixed-weight selection composition, observable composition through inherited
stages, changed evaluation, and a suﬀicient potential-monotonicity regime. The latter requires nonnegative selection
covariance and row-wise expected potential at least the parental value; normalized transmission alone does not establish
it. Their complete source-derived inventory and admission controls remain in the formal supplement (Friedman, 2026b).
The fresh-import receipt records compiler and axiom admission.
The active-inference bridges reuse actual imported definitions. Likelihood selection of the model-predicted state law
attains and uniquely characterizes the posterior-form VFE bound at positive evidence. This uses upstream totalized
finite KL, including sparse posteriors. Ordinary KL is finite on posterior-supported recognition laws and infinite on
support violations. The actual policy posterior equals selection of its actual prior by exponential negative-EFE weights
under FullSupport. Precision may be any real number in that formal identity, while behavioral nonnegative precision
is a modeling restriction.
The actual infer-select-act joint also supplies an arithmetic expected-output factorization through the policy posterior
and its consistent action-conditioned state predictions. Its action–state output map is supplied separately. Cue con-
ditioning requires an explicitly updated initial law, and an offspring interpretation requires nonnegative output. The
expectation is under the agent model, with no assumption that action and state are independent. It supplies neither a
world-law identification nor expected log growth or reproductive optimality. The imported information chain rule now
participates in a joint-preservation proof, while the geometric interface remains a separately qualified reference result.
A generated inventory is not itself a compiler receipt.
The finite covariance extension identifies separate empirical obligations. An offspring-census approximation based on
independent sampling requires negligible cross-draw covariance after conditioning on the variables available to the
observer. Agreement in mean frequency alone leaves that condition untested. The Lande–Arnold normal equations
require a specified phenotypic projection and residual orthogonality. A parent-to-offspring response additionally depends
on heritable covariance and transmission. The admitted stochastic-output bridge computes a mean under the model’s
action–state law and a supplied conditional output kernel. Agreement with realized offspring requires agreement at
those interfaces.
The remaining selection-information program starts by constructing the nonempty positive-support carrier.
Finite
exponential weights then give a positive partition and a selected law with the same support. A pointwise logarithmic
ratio must be proved before converting the canonical KL integrand into the supported log-score identity. The existing
upstream conversion theorem can be reused on this carrier rather than weakening its positivity hypotheses.
The candidate-gap identity can then use canonical KL nonnegativity and separation to establish minimization and
uniqueness over supported candidate laws.
A further channel proof must construct occupied output support and
ancestral conditionals, address zero channel entries, and derive the conditional remainder and equality condition. These
tasks remain outside the admitted downstream target until their exact statements are compiled and axiom audited.
Mathematical support and floating-point support are separate obligations.
A real-number proof does not justify a
division by a numerically vanished reference mass. Centered log coordinates, underflow controls, and explicit refusals
remain part of executable verification. Extending the algebra therefore strengthens the finite model without certifying
its empirical reproductive assumptions or equating information measured in nats with physical energy.
239

## Page 241

N
Native switching and growth controls
N.1
Complete source-owned design
Table 66 lists the complete design of the switching study.
Table 66: Source-owned design of the switching study: seed, horizon, replication, and the grids of environmental
persistence, world cue reliability, switch cost, policy precision and blind switch rate, with the offspring factors.
Setting
Configured value
Seed
62019
Horizon
8
Independent environmental histories
512
Environmental persistence
0.2; 0.5; 0.9
World cue reliability
0.5; 0.7; 0.9
Switch cost
0; 0.25
Native policy precision
0; 2; 8
Blind switch rates
0; 0.1; 0.25; 0.5; 1
Matched offspring factor
1.8
Mismatched offspring factor
0.4
The authored GNN likelihood and prior remain unchanged across the world-reliability regimes. The hidden state is
mismatch relative to the inherited phenotype; its retain/switch dynamics are distinct from the external environmental
transition. Policy-table reuse is recorded separately from the independent all-model audit. The expected phenotype
abundances start equally weighted. Per-generation numerical normalization is accompanied by retained log mass, so it
does not replace the reproductive process with a fixed-size census.
N.2
Regime-specific finite-horizon contrasts
Table 67: Native-minus-cue-blind finite-horizon log-growth contrasts for the declared persistence, cue reliability, and
switching-cost grid. Columns give environmental persistence, world cue reliability, switching cost, the winning native
precision, and the winning blind switch rate. The exact contrast is an enumerated expectation, shown as zero when its
magnitude is below display tolerance. The estimate and its Monte Carlo standard error describe the separate paired
simulation estimator. The access contrast lets the cue-conditioned class also use any tested cue-blind policy.
Persist.
Reliab.
Cost
Precision
Blind rate
Exact
Estimate
MCSE
Access
0.2
0.5
0.00
0
1.00
−0.059637
−0.035433
0.009638
0.000000
0.2
0.5
0.25
8
0.50
0.000000
0.000000
0.000000
0.000000
0.2
0.7
0.00
8
1.00
0.164723
0.188927
0.009638
0.164723
0.2
0.7
0.25
8
0.50
0.204364
0.205110
0.000381
0.204364
0.2
0.9
0.00
8
1.00
0.347854
0.372058
0.009638
0.347854
0.2
0.9
0.25
8
0.50
0.369848
0.371288
0.000713
0.369848
0.5
0.5
0.00
0
0.50
0.000000
0.000000
0.000000
0.000000
0.5
0.5
0.25
8
0.10
−0.037989
−0.036924
0.003926
0.000000
0.5
0.7
0.00
8
0.50
0.224360
0.224360
0.000000
0.224360
0.5
0.7
0.25
8
0.10
0.184359
0.185962
0.003608
0.184359
0.5
0.9
0.00
8
0.50
0.407491
0.407491
0.000000
0.407491
0.5
0.9
0.25
8
0.10
0.365095
0.367172
0.003390
0.365095
0.9
0.5
0.00
8
0.10
−0.211040
−0.211443
0.005296
0.000000
0.9
0.5
0.25
8
0.10
−0.275394
−0.275589
0.005376
0.000000
0.9
0.7
0.00
8
0.10
0.013319
0.012916
0.005296
0.013319
0.9
0.7
0.25
8
0.10
−0.029360
−0.029450
0.005114
0.000000
0.9
0.9
0.00
8
0.10
0.196451
0.196048
0.005296
0.196451
0.9
0.9
0.25
8
0.10
0.170035
0.170035
0.004922
0.170035
240

## Page 242

Each row compares the best native precision in the declared grid with the best cue-blind switching rate in its declared
grid. Selection of those candidates uses exact expected finite-horizon log abundance. The paired Monte Carlo standard
error then uses their differences on the same independent environmental histories; the individual organisms inside an
expected abundance vector are not replicates. Cross-regime rows share underlying uniforms and are not independent
empirical environments. The native precision grid and the constant blind-switch grid are different policy classes, so the
restricted contrast can be negative. A decision-theoretic value of information access instead gives the informed class
the option to ignore the cue. With free access and identical actions, payoffs, and horizon, that class contains every
blind policy and its optimum weakly dominates the blind optimum. The access contrast reports this comparison on the
tested grids. The blind rate is a scalar, so its grid error can be measured. Refining the constant switch rate over 201
equally spaced values raises the best cue-blind growth by at most 0.0638642 in any regime. Against that refined blind
optimum the native contrast ranges from −0.291017 to 0.407491. The native side is measured the same way. Policies
at any nonnegative precision follow from the retained controller scores by the same softmax, and this local construction
reproduces the retained native policies at every configured precision to within 0. Evaluating exact finite-horizon growth
over 201 equally spaced precisions from zero to 8 raises the best native growth by at most 0 in any regime; larger
precisions are outside the declared range and are not searched. With each side refined, the native contrast ranges from
−0.291017 to 0.407491.
N.3
Interpretation and further applications
Classical growth and diversification motivate the construction (Cohen, 1966) (Levins, 1962), while experimental switch-
ing studies identify biological mechanisms and measurements that a fitted application would need (Acar et al., 2008)
(Beaumont et al., 2009). The present inherited carrier is binary phenotype, with a reset internal mismatch prior and
external world-dependent offspring factors. It has no evolving neural parameters, finite-population extinction, density
feedback, or empirically estimated switching rate.
A measured application would require time-resolved environmental exposure, cue or sensory measurements, phenotype
switching, and a reproductive endpoint matched to the population census. Environmental schedules and sensing costs
could then discriminate cue use from diversification without current information. Extensions could calibrate likelihoods,
alter priors, or add learned or inherited memory as explicit model changes, then test their predictive effects. The current
exact history evaluator benchmarks the specified process; it does not supply a decision oracle or establish that biological
populations optimize its finite-horizon objective.
241

---
*Extraction method: pymupdf*
