# Full Text: Step-by-Step Active Inference: A modular course in Generalized Notation Notation

> Extracted from `step-by-step-active-inference.pdf`

---

## Page 1

Step-by-Step Active Inference
A modular course in Generalized Notation Notation
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24664985
Reference tutorial DOI 10.1016/j.jmp.2021.102632
Course content CC BY-NC-SA 4.0 · Code GPL-2.0-or-later

## Page 2

Contents
Reading guide
3
Follow the course . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
Read the figures and traces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
Read the sources behind the methods
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
License and reuse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
Notation
5
1. Beliefs, evidence, and free energy
6
One observation can favor multiple explanations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
Approximate inference and the two forms of 𝐹
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
Expected free energy of a future observation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
GNN lab 1. Condition on a different observation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
2. Beliefs and policies in a POMDP
9
Read the GNN model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
The same model in three representations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
Score two policies by hand . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
GNN lab 2. Change how the hidden state moves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
3. Build and run the explore–exploit task
14
Build a trial as a model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
From predicted outcomes to a sampled action . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
Update precision from a change in policy beliefs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
GNN lab 3. Follow a policy from model to action . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
4. Learn across trials
19
Allocate an observed count to hidden causes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
Compare information about states and parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
Compare stable and reversed contexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
GNN lab 4. Separate a prior from its concentration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
5. Neural process theory
23
Follow the messages through a candidate circuit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
Connect a forecast to policy activity and learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
Read the activity and response panels
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
Locate a GNN connection in the trace
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
6. Build a two-level auditory model
25
Follow a message through both GNN files . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
Read the fourth-tone prediction and update . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
GNN lab 5. Connect the sequence and tone models
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
7. Fit and compare behavioral models
31
Transcribe an observed trial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
Likelihood, priors, and posterior checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
Interpret an individual fit
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
Recovery, model comparison, and groups . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
Decide what the recovery and group results support . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
Follow the source group reduction and averaging
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
GNN lab 6. Fit two hypotheses to the same choices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36

## Page 3

8. From a worked example to a new model
37
Capstone. Change one assumption and explain the result . . . . . . . . . . . . . . . . . . . . . . . . . .
37
Check what a behavioral fit identifies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
Write a new two-state model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
Appendix A. Probability and model reference
38
Prior, conditional, joint, and posterior
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
Calculate on a logarithmic scale . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
Free energy bounds and probability geometry
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
Inspect the exported traces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40
Appendix B. Worked exercises
40
B.1. Invert a static generative model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
B.2. Pass messages through two times
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
B.3. Interrogate a policy trace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
Appendix C. Equation crosswalk
42
C.1. Inference and scoring . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
C.2. Time and decision updates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43
C.3. Learning and parameter information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
44
C.4. Source Table 2 update rows . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
Appendix D. Crosswalk to source Appendix A
46
D.1. Parent-qualified line labels . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
Appendix E. Source-to-companion concordance
47
E.1. From model to inference
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
E.2. Perception, graphical models, and policy selection
. . . . . . . . . . . . . . . . . . . . . . . . . . .
48
E.3. Learning, auditory inference, and behavioral fitting . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
E.4. Companion-script revisions and interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
Appendix F. Numerical parity with the source solver
51
Appendix G. Software and reproducibility
52
G.1. Set up the checkout and run a module
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
G.2. Run the six GNN labs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
Lab 1. Condition on another observation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
Lab 2. Change the transition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
Lab 3. Change the prior over policies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
Lab 4. Change the starting concentration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
Lab 5. Change the sequence schedule
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
55
Lab 6. Refit one history under two hypotheses
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
55
G.3. Run the hand exercises and capstone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56
Reversal capstone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56
Door and warning-light model
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56
G.4. Fit observations and replay Figure 17 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
One-trial example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
Generate and refit the teaching cohort . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
Reproduce Figure 17 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
G.5. Build and package either manuscript edition
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57
Data and trace downloads
58
2

## Page 4

Reading guide
This laboratory guide follows the discrete active inference tutorial by Smith, Friston, and Whyte [Smith et al.,
2022]. It starts with a two-state inference problem, builds an agent that can ask for information, lets the agent
learn across trials, and follows the same ideas into hierarchical perception and behavioral model fitting. Each
worked example can be read at three levels. Start with the question and figure, inspect the model in General-
ized Notation Notation (GNN) [Smékal and Friedman, 2023], then open the numerical trace and follow one
calculation at a time.
Follow the course
If categorical probability is new, work through the rain example first. The first chapter needs multiplication,
division, and logarithms. It also uses expectations, entropy, the Kullback–Leibler divergence, and softmax,
which Appendix A defines with small numerical examples. Later chapters introduce arrays, state sequences,
and parameter estimation as each becomes useful. Read the lessons in order for a first pass. Each can also be
studied independently.
Table 1: The learning modules in the order of the paper. Page numbers refer to the published PDF.
Lesson
Original tutorial
Run ID
Beliefs, evidence, and free energy
Sections 1.1–1.3, pp. 3–10
foundations
Beliefs and policies in a POMDP
Sections 2.1–2.4, pp. 11–24
pomdp
Build and run the explore–exploit
task
Sections 3.1–3.2, pp. 24–31
explore-exploit
Learn across trials
Sections 4.1–4.3, pp. 31–36
learning
Neural process theory
Section 5, pp. 36–39
neural-process
Build a two-level auditory model
Sections 6.1–6.3, pp. 39–47
hierarchy
Fit and compare behavioral
models
Section 7, pp. 47–52
fitting
From a worked example to a new
model
Section 8, p. 52
synthesis
Worked exercises
Source Appendices A–C,
pp. 53–59
worked-exercises
For a first hands-on example, start with fig. 1. Predict how the posterior changes when you condition on the
other outcome, then compare your answer with the shaded-disc model and the perception lab. In later labs,
write down the variable, its axes, and the quantities you will hold fixed before you edit a model copy. The
module registry lists the objectives and scenarios. Appendix G gives the commands and where to find each
result.
Read the figures and traces
This build contains 18 numbered figures, 30 trace files, and 6 exported tables. Use a caption to identify the plot-
ted quantity, then find the matching figure ID in the coverage ledger. Its validation field describes the basis for
comparison. An analytic figure evaluates a stated calculation. A controlled-input run reuses specified inputs
or observation paths. A seeded replication draws a reproducible history in the source’s design. At the course
seed its draws are the archived uniforms from the reference run, and the scenario record’s random_source field
reads archived-reference-draws. Any other seed gives seeded-generator and a fresh history. Calculations
that ignore the seed record none. An original diagram draws structure or relationships. A derivation entry,
used for equations and tables, restates or rederives the source’s formula. An independent-implementation en-
try names one of the authors’ companion scripts whose calculation this course implements separately. The
3

## Page 5

SPM reference entry for fig. 17 points to an end-to-end comparison. The parity appendix identifies the quanti-
ties, matching inputs, and tolerances used in comparisons with the pinned SPM solver in Octave [Smith et al.,
2021].
Open the hint-first trace beside fig. 8. On trial 1, step 1, start with policy_before_choice. Use action_pro
babilities to see which action is favored, then read action and observed_modalities. The policy_post
erior includes the resulting observation. Each JSON Lines record is a complete JSON object. When reading
a state array, keep the observation time, the represented epoch, the policy, and any update iteration separate.
One seed gives a reproducible example. Estimating variation across histories requires independent runs.
Use the notation guide for symbols, the equation crosswalk for the paper’s formula numbers, and the source
concordance to locate each figure’s model and trace. The downloads section links the bundle’s evidence files.
The pinned GNN extractor reads the model declarations and checks that every likelihood, transition, and prior
is a normalized distribution. The numerical adapter then checks named dimensions before inference [Fried-
man, 2026a].
Read the sources behind the methods
• For policy inference, Da Costa and colleagues derive the discrete-state formulation, including how pos-
terior beliefs and prior preferences enter policy selection [Da Costa et al., 2020].
• For state messages, Parr and colleagues compare mean-field, Bethe, and marginal approximations. Their
examples explain why different updates can give different beliefs under the same model. The neural
process chapter follows a candidate mapping from such calculations to neural activity [Parr et al., 2019,
Friston et al., 2017].
• For the auditory model, Bekinschtein and colleagues used an experimental design that varied surprise
within a tone sequence and surprise across sequences. The tutorial simulates a four-tone version and
compares projected activity across two schedules [Bekinschtein et al., 2009, Smith et al., 2022, pp. 39–44].
• For behavioral fitting, protected exceedance concerns model frequencies across participants. Parametric
empirical Bayes estimates effects on parameters while propagating first-level uncertainty. These answer
separate questions about the same experiment [Rigoux et al., 2014, Friston et al., 2016].
License and reuse
Cite this edition as Daniel Ari Friedman, Step-by-Step Active Inference: A modular course in Generalized Notation
Notation, version 1.0.0, doi:10.5281/zenodo.24664985. The source, with the commands that rebuild every result,
is at github.com/ActiveInferenceInstitute/Step_By_Step_Active_Inference. The course text, models, figures,
tables, traces, and summaries are licensed under Creative Commons Attribution-NonCommercial-ShareAlike
4.0 International (CC BY-NC-SA 4.0): you may share and adapt them for noncommercial purposes if you give
credit and release adaptations under the same license. The software that produces them is licensed under the
GNU General Public License, version 2 or later (GPL-2.0-or-later). Both license texts are in the bundle.
These licenses cover the course’s own text, models, and figures. The source tutorial [Smith et al., 2022] is
published under CC BY-NC-ND 4.0 and remains its authors’ work, as do the authors’ companion scripts [Smith
et al., 2021]. The files in spm-witnesses/ are numerical outputs of those scripts and SPM12, archived for
verification.
4

## Page 6

Notation
State time and observation time have different meanings. For the main generative model, write the prior in
𝐷, map states to observations with 𝐴, and map each state and control to a next-state distribution with 𝐵. The
same registry supplies this glossary and the notation used in the lessons.
Table 2: Symbols used in the guide. The observation time marks the evidence available. The state time marks
the point in the trajectory under inference. For learned categorical arrays, 𝐴and 𝐷denote probabilities and
𝑎, 𝑑track evidence. Letters outside this table, such as an epoch index or a sample count, are defined where a
chapter uses them. Equations count states, outcomes, decisions and epochs from 1. In traces and compiled
models, fields ending in _index and positions in GNN arrays count from 0, while summary columns such as
exact_smoother_state_1 count from 1.
Symbol
Meaning
𝑠
Hidden state. In update equations a subscripted state vector denotes categorical probabilities
over its possible values.
𝑜
Observed outcome, often encoded as a one-hot vector for a given modality.
𝑡
The observation time that determines which evidence is available.
𝜏
The represented state time, which can lie before or after the current observation.
𝜋
A candidate action sequence. The policy posterior assigns probability to each candidate.
𝑢
A control applied at one decision.
𝑝
A probability specified by the generative model.
𝑞
An approximate posterior or a predictive distribution, depending on its arguments.
𝐴
Likelihood tensor indexed by outcome and the conditioning state factors.
𝐵
State transition tensor indexed by next state, current state, and control.
𝐵†
The transpose of a transition matrix with columns normalized for marginal message passing.
𝐶
Outcome preference logits. Their softmax gives the preference probabilities.
𝑃𝐶
Normalized distribution over preferred outcomes, obtained from the softmax of the preference
logits.
𝐷
Initial categorical state prior for one factor.
𝐸
Prior probability over policies, including habits when specified. Its logarithm enters the policy
posterior.
𝑉
The array containing the allowed sequences of actions.
𝐹
Variational free energy evaluated on the available observations. Lower values are preferred.
𝐺
Expected free energy evaluated on possible future outcomes. Lower values are preferred.
𝛼
Positive precision applied to action masses after summing compatible policies.
𝛾
Positive precision weighting expected free energy in policy selection. It is distinct from the
confidence of the policy posterior.
𝛽
Positive rate of the shape-one Gamma prior on the expected-free-energy precision. Its
reciprocal is the mean precision.
𝜓
Step denominator of the precision-rate update, at least one. The source uses two.
𝑎, 𝑑
Dirichlet concentrations for likelihood columns and initial-state priors.
𝜂
Weight between zero and one given to new posterior evidence in a concentration update.
𝜔
Retention between zero and one of existing concentration under the publication-era convention.
𝑊
Matrix used to approximate information gain about likelihood parameters.
𝜖
State prediction error, the target log belief minus the current log belief.
𝜀
Small positive constant added inside a logarithm so a zero probability gives a finite score.
𝜎
Map from logits to a normalized categorical distribution.
5

## Page 7

1. Beliefs, evidence, and free energy
Use this chapter to work from a visible cue to a belief about a hidden state, then ask which action could produce
a useful next observation. It follows the paper’s Sections 1.1–1.3 [Smith et al., 2022, pp. 3–10]. This module
also runs the rain example from Appendix A, whose arithmetic trace shows the sum and product rules that
the chapter relies on.
One observation can favor multiple explanations
Let 𝑠be a hidden cause and 𝑜a realized observation. The generative model specifies a prior 𝑝(𝑠) and a likelihood
𝑝(𝑜∣𝑠). Multiply each prior entry by the likelihood for the observed outcome, then divide all entries by their
sum:
𝑝(𝑠∣𝑜) =
𝑝(𝑜∣𝑠)𝑝(𝑠)
∑𝑠′ 𝑝(𝑜∣𝑠′)𝑝(𝑠′).
(1)
The denominator in eq. 1 is the evidence 𝑝(𝑜). It is the probability that the model assigned to the observation be-
fore seeing it. The update is defined when that probability is positive. In a categorical model, one outcome can
support two explanations with different weights. The belief update shifts probability among the explanations
and preserves total probability, as shown in fig. 1.
Figure 1: Bayesian inference from a shaded disc. A shows the cue. In B, outlined pale bars give the priors,
hatched bars give the likelihoods, and teal bars give the posteriors. The concave hypothesis accounts for 0.45 ×
0.90 = 0.405 of the total cue evidence 0.46. Normalizing gives 𝑃(concave ∣𝑜) ≈0.88. Reconstructed from
[Smith et al., 2022, fig. 1, p. 4].
Exact perception trace
Definition 1 (Generative process and model). The generative process produces outcomes. The generative
model specifies hypotheses about that process and their probability. In the perception–action loop the agent
conditions on acquired observations and chooses actions that can change its future observations.
The process and model play different roles in fig. 2, as defined in Definition 1. A direction to look may help
distinguish otherwise plausible explanations.
Approximate inference and the two forms of 𝐹
Surprisal is −log 𝑝(𝑜). It is measured in nats when the logarithm is natural. An observation with probability
1 has zero surprisal, and an observation with probability 0.1 has about 2.30 nats. This quantity describes the
6

## Page 8

Figure 2: One iteration of the perception–action cycle. Follow 𝑜𝑡from the world to the model and 𝑎𝑡back. The
generative process produces the observation and determines how action changes the world. The generative
model assigns beliefs to its hidden causes and evaluates policies before action. Adapted from [Smith et al.,
2022, fig. 2, p. 5].
evidence assigned by the model. Psychological surprise would need a separate theory and measurement. For
the shaded-disc observation, the evidence 0.46 corresponds to about 0.777 nats.
It is useful to score a candidate belief distribution 𝑞(𝑠). Define its variational free energy by 𝐹[𝑞] = 𝔼𝑞[log 𝑞(𝑠)−
log 𝑝(𝑜, 𝑠)]. For any observation of positive evidence, substituting 𝑝(𝑜, 𝑠) = 𝑝(𝑠∣𝑜)𝑝(𝑜) gives
𝐹[𝑞] = 𝐷KL(𝑞(𝑠) ‖ 𝑝(𝑠∣𝑜)) −log 𝑝(𝑜).
(2)
Proposition 1 (Exact posterior minimizes variational free energy). For a fixed observation, the evidence term
in eq. 2 is constant in 𝑞. The remaining KL divergence is nonnegative and vanishes at the exact posterior. The
variational minimum therefore occurs there whenever the posterior belongs to the admissible family.
The minimum in fig. 3 illustrates Proposition 1. A second expansion substitutes 𝑝(𝑜, 𝑠) = 𝑝(𝑜∣𝑠)𝑝(𝑠):
𝐹[𝑞] = 𝐷KL(𝑞(𝑠) ‖ 𝑝(𝑠)) −𝔼𝑞[log 𝑝(𝑜∣𝑠)].
(3)
In eq. 3 the first term is complexity, the change from the prior measured in nats. The second subtracts accu-
racy, the expected log likelihood. Computing both expansions on a small example gives a direct test of the
implementation.
Binary model inputs and exact posterior
To check the normalization by hand, subtract the largest log weight from every entry before exponentiating.
The constant cancels in the ratio. The same stable softmax is used for beliefs over policies and, after action
marginalization, for action selection. Terms with zero weight contribute zero to expectations. Placing positive
posterior mass on a state forbidden by the model incurs infinite divergence unless the model explicitly replaces
structural zeros with a declared numerical floor.
Expected free energy of a future observation
Suppose you can either look for another cue or make a choice now. In a partially observable Markov decision
process, the current state summarizes the history needed to predict the next state, once the next action is spec-
ified. The agent receives outcomes and carries a distribution over that state. A policy specifies a sequence of
7

## Page 9

Figure 3: Exact and variational solutions for the same observation. A divides the joint masses 0.40 and 0.10
by their sum. B evaluates 𝐹for candidate beliefs 𝑞(𝑠1). The guide lines meet at the exact posterior 0.80 and
the evidence bound −ln(0.50) ≈0.693 nats. The red point at 0.90 shows the cost increase after passing the
minimum in this example. Reproduced from [Smith et al., 2022, fig. 3, p. 5].
allowed controls. Knowing the state would simplify the forecast; deciding under uncertainty requires averag-
ing over the state’s possible values [Smith et al., 2022, pp. 5–10].
A state prior 𝐷predicts where the agent starts. Outcome preferences 𝐶encode which observations the agent
would favor, including their times. For example, an initially equal belief about which machine pays better is
compatible with a strong preference to observe a win. A simulated environment still needs its own likelihood
and transition probabilities.
At a future time 𝜏, a policy predicts a joint distribution 𝑞(𝑜𝜏, 𝑠𝜏∣𝜋). Here the predictive joint combines the
model likelihood with the forecasted state belief. Write 𝑃𝐶for the normalized outcome preferences at that time.
This gives the risk-plus-ambiguity cost for one epoch [Smith et al., 2022, Eq. (13)].
𝐺𝜋,𝜏= 𝐷KL(𝑞(𝑜𝜏∣𝜋) ∥𝑃𝐶(𝑜𝜏)) + 𝔼𝑞(𝑠𝜏∣𝜋)[𝐻(𝑝(𝑜𝜏∣𝑠𝜏))] .
(4)
For a fixed policy and epoch, outcome entropy minus expected likelihood entropy is the mutual information
𝐼𝑞(𝑠𝜏; 𝑜𝜏). Expanding eq. 4 gives 𝐺𝜋,𝜏= −𝔼𝑞(𝑜𝜏∣𝜋)[log 𝑃𝐶(𝑜𝜏)] −𝐼𝑞(𝑠𝜏; 𝑜𝜏). A policy can lower its cost by
producing preferred outcomes or by predicting informative ones. The policy score sums the epoch costs over
the scoring horizon. When the likelihood is learnable, expected information about its parameters contributes
a distinct novelty term, also subtracted from the cost [Smith et al., 2022, Eqs. (38)–(40); Da Costa et al., 2020].
Predict first. Two actions have identical expected preference cost. One yields a cue whose color is reliably tied
to the hidden state. The other yields a color from the same marginal distribution independently of the state.
Which has lower 𝐺? The reliable cue has larger mutual information and therefore lower 𝐺. Looking at the
frequency of colors alone misses this difference.
GNN lab 1. Condition on a different observation
Open the shaded-disc GNN model alongside the original run. In StateSpaceBlock, A[2,2,type=float] de-
clares two outcome rows and two hidden-state columns. Connections links the prior to the state, the state to
the likelihood, and the likelihood to the observation. InitialParameterization supplies the values for this
calculation. The order of hypotheses is concave, convex.
8

## Page 10

1. Find A and D in the model. The extracted model lists the same arrays as A_matrix and D_vector. Each
parenthesized tuple in a GNN array is one row, so concave is the first column of A. Which two entries
should sum to 1 for a fixed concave state?
2. In a copy of the model, change ObservedOutcomes={(0)} to ObservedOutcomes={(1)}. GNN array in-
dices in these examples start at zero. Predict the new evidence and concave posterior before using the
lab commands.
Check. The concave column sums 0.9 + 0.1. The edited observation selects the second row of 𝐴. The joint
weights are 0.1(0.45) = 0.045 and 0.9(0.55) = 0.495, giving evidence 0.54 and concave posterior 1/12 ≈0.0833.
Compare those values with the edited model’s summary.
2. Beliefs and policies in a POMDP
This chapter follows Sections 2.1–2.4. Read the same model as a graph, as a factorization, and as a set of
probability arrays. Use them to predict how a new observation changes beliefs about earlier and later times
[Smith et al., 2022, pp. 11–24].
At the start of a trial, two machines are available and the agent is uncertain which is better. It can sample
a location hint or commit early to one of the machines. A hint consumes one step. A payoff observation is
available after choosing. Given a different preference for an earlier reward, the same transition system can
support a different policy ranking. This task supplies a concrete graph to work through here. The next chapter
builds and runs the task.
The source’s Section 3 and Table 1 specify two context states, four location states, three observation epochs,
and five two-action policies [Smith et al., 2022]. In the pinned model the better machine wins with probability
0.8 and the other with 0.2. An observed hint reveals the current context when the agent requests it. Initial true
context and the agent’s initial belief are separate. The former selects the better machine in the simulation, and
the latter starts from equal context concentrations of 0.25 each. The categorical location prior puts all its mass
on start. Reward and initial-state definitions in the publication-era driver
Figure 4: Five legal explore–exploit policies over two decisions. Read each row from left to right. Policies 2
and 3 buy information with the first decision, then choose a machine. Policies 4 and 5 play immediately and
the second control returns the agent to start. Conditional win probabilities are 0.8 for the better machine and
0.2 for the other. After a hint the win preference is half the direct-play value. Reconstructed from [Smith et al.,
2022, fig. 4, p. 12].
9

## Page 11

Explore–exploit GNN specification
Read the GNN model
Use columns for conditioning states. For the explore–exploit model, the two state factors are context and
chosen location. The observations have three modalities, cue, payoff and visible location. The notation in tbl. 3
identifies the conditioning axes. Fix those indices, then verify that the remaining outcome or next-state column
sums to one.
Table 3: Symbols and tensor axes for the explore–exploit model.
Object
Interpretation
Read one entry
𝐴𝑚[𝑜, 𝑠ctx, 𝑠choice]
Outcome likelihood for modality
𝑚
A left cue can be diagnostic when
the agent asks for it
𝐵𝑓[𝑠′, 𝑠, 𝑢]
State transition for factor 𝑓
The control selects the next visible
location
𝐶𝑚[𝑜, 𝜏]
Logit for preferring an outcome
A preference for a win can depend
on when it arrives
𝐷𝑓[𝑠]
Initial state prior
Spread context probability across
machines and put location mass
on start
𝐸[𝜋]
Baseline policy probability
An initially uniform vector treats
policies equally before evidence
and 𝐺
𝑉
Listed action sequences
Staying, hint-then-left,
hint-then-right, direct left, and
direct right
For example, observing a named location can collapse uncertainty about the location factor without changing
the probability assigned to either context. An informative cue can change context belief sharply. A stochastic
reward can update context belief even when there was no cue.
Treat 𝐶as logits. At each represented time and for each modality, apply softmax to obtain a preference distri-
bution. The payoff modality puts win preference 𝑅𝑆at the second observation epoch and 𝑅𝑆/2 at the third.
The corresponding loss logits are −1 at either epoch. The cue and observed-location preference columns are
all zero before softmax. The context transition has a singleton control. The location transition selects the next
location by action regardless of previous location. The two direct policies return to start at the third epoch.
Preferences and the two-factor policy tensor
The same model in three representations
At one level, represent 𝜋as a discrete policy variable and 𝑠𝜏as the tuple of hidden factors at epoch 𝜏. The
policy determines control 𝑢𝜋
𝜏−1 between successive states. For conditionally independent outcome modalities,
the joint probability is
𝑝(𝑜1∶𝑇, 𝑠1∶𝑇, 𝜋) = 𝑝(𝜋) 𝑝(𝑠1)
𝑇
∏
𝜏=1
∏
𝑚
𝑝(𝑜𝑚
𝜏∣𝑠𝜏)
𝑇
∏
𝜏=2
𝑝(𝑠𝜏∣𝑠𝜏−1, 𝑢𝜋
𝜏−1).
(5)
The directed graph in fig. 5 displays the conditioning and temporal order of eq. 5. An arrow from a state node
to an observation node denotes the likelihood. Policies select the controls on the transition edges. To obtain a
distribution conditional on a fixed policy of positive prior probability, drop the factor 𝑝(𝜋). The forecast over
outcomes can have dependencies between modalities because their likelihoods share hidden states.
10

## Page 12

Figure 5: Four generative models for perception and action. Read panel A for static Bayes, then C for transition-
linked states. B conditions transitions on the policy and scores the predicted outcomes with 𝐺, using outcome
preferences 𝐶. D adds habitual priors 𝐸and inferred expected-free-energy precision. Squares represent model
factors. Circles represent quantities connected by the model. The numerical posterior in A follows directly
from its observation and declared tensors. Reconstructed from [Smith et al., 2022, fig. 5, p. 14].
11

## Page 13

The static panel uses the Figure 5 GNN. Its observation has likelihoods 0.9 and 0.2 under equally likely states,
which gives posterior mass 0.818 on the first state. Follow the steps in the native trace and then examine how
𝐵changes the update in the dynamic panel.
The figure’s update rules correspond to eq. 1, eq. 6, eq. 7, eq. 8, and eq. 10. Use the same state and policy axes
when reading the diagrams and equations.
Static perception ⋅Dynamic state inference ⋅Habitual policy weighting
A normal factor graph puts each factor in a box and represents the variable it shares with other factors on a wire.
Observations clamp wire values. With one state factor, exact sum–product repeatedly multiplies incoming
messages at a factor and marginalizes over the other variables. The product of the neighboring messages,
normalized, gives the marginal on a wire.
Figure 6: Messages into the middle state of a three-epoch chain. The boxes are factors and the labeled links
carry state or outcome information. The purple variational message passing (VMP) rule averages the log joint
over the other state beliefs at fixed policy. The teal marginal message passing (MMP) rule instead combines
the log of a forward prediction, the observation message, and the log of a backward prediction. This MMP
expression applies at an interior state. The source draws the VMP form [Smith et al., 2022, fig. 6, p. 16].
Message vectors and posterior sweeps ⋅Author script observation schedules
Separate the two clocks. In the paper’s blue and green room example, you receive a color cue in the first room.
After moving, the second cue can change your belief about the room you started in. At observation time 𝑡= 2
you can update beliefs about both 𝜏= 1 and 𝜏= 2. Filtering uses the observations so far to estimate the current
state. Smoothing revises earlier states with later evidence. Forecasting applies the transition to estimate a state
before its outcome is available. The paper uses an all-zero vector to represent a future observation at 𝑡< 𝜏. A
realized first category would be one-hot at index 0. The future outcome is predicted from the model, and only
a realized observation supplies an observed likelihood term [Smith et al., 2022, pp. 11, 19–22].
Policy selection uses state-conditioned forecasts. For each policy, pass state beliefs forward through its transi-
tion matrices, project to observations through 𝐴, score future outcomes, and combine the score with the policy’s
fit to past observations.
Policy weights and precision updates
For a fixed policy, exact forward filtering and backward smoothing provide useful small-state checks. The
policy model can also be solved with approximate message passing. Write 𝐵𝜋,𝜏for the policy’s transition from
12

## Page 14

Figure 7: Evidence terms that enter the policy posterior. The guide marks the boundary between represented
observations and anticipated outcomes. The observation score is −𝐹, the prospective score is −𝛾𝐺, and the
habitual log weight is ln 𝐸. Softmax normalizes these scores across policies. The arrows summarize the update
and its relation to the factor graph [Smith et al., 2022, fig. 7, p. 17].
𝜏to 𝜏+1 and 𝑠𝜋,𝜏for its current belief vector at 𝜏. In the single-factor, single-modality example, the likelihood
message is 𝐴⊤𝑜𝜏for a one-hot outcome. Here 𝐵† means the column-normalized transpose used in the tutorial.
With componentwise logarithms, the interior target and prediction error from source Table 2 and Eq. (24) are
ℓ𝜋,𝜏= 1
2(log(𝐵𝜋,𝜏−1𝑠𝜋,𝜏−1) + log(𝐵†𝜋,𝜏𝑠𝜋,𝜏+1)) + log(𝐴⊤𝑜𝜏),
𝜖𝜋,𝜏= ℓ𝜋,𝜏−log 𝑠𝜋,𝜏,
𝑠𝜋,𝜏= softmax(ℓ𝜋,𝜏).
(6)
In eq. 6 the first epoch uses 𝐷for the forward term. The hand calculation omits the future contribution at the last
epoch and retains the half weight on the forward term. The publication-era solver uses full forward-message
weight at that boundary. At an unobserved epoch the outcome vector is all zeros, so the observation term is
the same constant for every state and cancels in the softmax. Both the transition-only half weight and the full
likelihood weight can be read in source Eqs. (23)–(24), Table 2, and the worked calculation in Appendix B
[Smith et al., 2022, pp. 18, 21–22, 58].
Variational message passing averages transition log probabilities. The marginal-message form takes the log of
a transition-weighted average. Jensen’s inequality explains the difference. Use the factor graph in fig. 6 and
check the boundary messages before comparing an approximate posterior to the exact dynamic-programming
answer.
The two approximate methods agree for some messages and differ for others. For instance, with two equally
probable previous states and transition entries 0.8, 0.2 into one current state, the marginal forward term before
boundary weighting is log(0.5) ≈−0.693. The variational term is [log(0.8) + log(0.2)]/2 ≈−0.916. Compare
entries for both candidate states before normalizing or deciding which update is sharper. In the iterative state
update, the error 𝜖corrects the current logits. Subtracting the mean from its entries preserves the normalized
update because softmax ignores a common offset. Section 2.4 also describes an outcome-level error that scores
forecasts for 𝐺[Smith et al., 2022, pp. 19–24].
13

## Page 15

Score two policies by hand
Source Section 2.4, Eq. (27), uses one two-state model to isolate risk and another to isolate ambiguity [Smith
et al., 2022, pp. 23–24]. Open the native GNN specification. Each column of A_risk and A_ambiguity condi-
tions on one state. Each column of S_risk and S_ambiguity is the predicted state distribution for one policy.
For a state forecast 𝑠𝜋, write 𝑥= 𝐴𝑠𝜋. The two calculations are
risk𝜀(𝑥, 𝑃𝐶) = ∑
𝑖∶𝑥𝑖>0
𝑥𝑖[log 𝑥𝑖−log(𝑃𝐶(𝑖) + 𝜀)],
ambiguity(𝑠𝜋) = ∑
𝑗
𝑠𝜋,𝑗𝐻(𝐴⋅𝑗).
(7)
Predict first. In the risk case, the first column of 𝐴predicts the preferred outcome with probability 0.9, while
the second predicts it with probability 0.1. Which policy projects more mass onto the preferred outcome? In
the ambiguity case, compare column entropies for (0.4, 0.6) and (0.2, 0.8). Which policy spends more predicted
mass in the lower-entropy state?
Check your work. The risk forecasts are (0.82, 0.18) and (0.5, 0.5). The paper specifies 𝑃𝐶= (1, 0) and adds
𝜀= 𝑒−16 inside the log to score the disfavored outcome with a finite value. The preference vector itself re-
mains normalized. The calculation uses the offset entries directly in the logarithm, and outcomes with 𝑥𝑖= 0
contribute zero. The resulting costs are 2.4086 and 7.3069 nats. The ambiguity calculation weights column
entropies of approximately 0.6730 and 0.5004 by (0.9, 0.1) or (0.1, 0.9), giving 0.65575 and 0.51766 nats. Each
example changes one component’s contribution. A full policy comparison combines components that come
from the same generative model.
Compare the predictions and intermediate values in the policy-cost trace. Appendix G gives the command for
this calculation.
GNN lab 2. Change how the hidden state moves
Start from the two-epoch model.
Its Time block sets a two-step, discrete horizon.
In StateSpaceBlock,
B[2,2,type=float] has axes (next state, previous state). In Connections, s-B supplies the previous state and
B>s_next links the transition to the next state. The two observed outcomes both select the first likelihood row.
1. In a copy of the model, replace the two rows of 𝐵with (0.0, 1.0) and (1.0, 0.0), keeping the braces
and row separator. Update the annotation to describe a switch. Which row now has probability 1 in the
first column?
2. Keep both observations fixed. Predict the first-epoch belief after one observation and then after both. Use
the lab commands and compare both values with the unedited summary.
Check. The second row of the first column is 1, so state 1 always switches to state 2. First-epoch exact filtering
gives 0.9 for state 1 in both models. For the edited model the two paths have equal joint weight 0.5(0.9)(0.1),
so exact smoothing gives 0.5 for state 1 at both epochs. The baseline identity transition gives a smoothed
probability of 81/82. Compare the exact_smoother_state_1 column across the two summaries. Use the
message trace to see why marginal and variational message passing can give different approximate marginals
on the same tensors.
3. Build and run the explore–exploit task
Translate the choices and observations into a generative model, then use a complete trial to trace the inference
from available evidence to action.
14

## Page 16

Compare the first controls in A. At RS = 4, the agent is almost certain to ask for a hint. At RS = 8, it divides its belief
between playing left and right. B shows how agreement between new evidence and the prospective score raises precision.
C follows the before-trial belief that left is better after the marked switch [Smith et al., 2022, figs. 8, 9, and 11].
Build a trial as a model
Start with a paper sketch of three epochs. At the first epoch the agent observes its start location. Between
epochs it chooses a control. At the second epoch it can see a hint, a reward, or the consequences of staying. At
the third epoch it can receive its delayed reward or return to start. The better machine remains fixed within
each trial. Source Table 1 and Figure 4 define the state labels, controls, and five legal paths [Smith et al., 2022,
pp. 24–26].
Work through three checks in the task GNN and its compiled model.
1. Represent the task. List the two context states and the four locations on paper. In StateSpaceBlock
locate both factors and all three observation modalities. Pick the context in which left is better and the
location at left. The win and loss entries in the corresponding likelihood column should be 0.8 and 0.2.
Explain which column describes the hint instead.
2. Represent possible actions. Read one column of V or one slice of V_controls as a trial path. These
policy columns encode how many choices may be considered and when they are legal. The transition for
context passes on its previous state. The transition for location implements the chosen control. Predict
the last location of a direct-left versus a hint-then-left policy.
3. Keep conditions comparable.
D_process controls the simulated better machine.
D_context and
d_context represent the agent’s prior and counts. Trace which are fixed within one replay and which
can change through learning between trials. Relate the times of the direct and hinted wins to their
corresponding columns of C_reward.
Check. In A_hint the second behavior column is the hint location, and there the left cue has probability 1 in
the left-better context. In V, counting columns from 1, column 4 is direct left, (2,0), and ends back at the start
location. Column 2 is hint then left, (1,2), and ends at the left machine. Within one replay D_process and
the agent’s D_context are fixed, and only the counts in d_context change between trials. In the win row of
C_reward, a direct win is scored in the second time column, worth 4, and a hinted win in the third, worth 2.
Inspect the compiled parameters and a trace from either reported path alongside the manuscript before chang-
ing the baseline in the lab. The module commands also reproduce the isolated five-policy precision calculation.
15

## Page 17

From predicted outcomes to a sampled action
For each policy obtain 𝐹𝜋from observations so far and 𝐺𝜋from forecasted consequences. With 𝛾positive, the
first distribution scores policies using habit and prospective cost. The second includes the observed-data score
at the current update.
𝜋0 = softmax(log 𝐸−𝛾𝐺),
𝜋= softmax(log 𝐸−𝐹−𝛾𝐺).
(8)
In eq. 8, 𝐺is a cost. The pinned SPM solver stores negative free energies as scores in its output fields, while this
guide’s traces record positive costs. Reverse the sign before comparing the two. A policy becomes unlikely if
its forecast is unattractive, if its past actions contradict what occurred, or if it has very little baseline probability.
Write 𝑞𝑡(𝜋) for the policy posterior used at the decision and 𝑢𝜋
𝑡for the control prescribed by 𝜋at that decision.
First sum over policies that prescribe the same immediate action. Then apply 𝛼to those pooled masses [Smith
et al., 2022, Eq. (28)].
𝑚𝑡(𝑢) =
∑
𝜋∶𝑢𝜋
𝑡=𝑢
𝑞𝑡(𝜋),
𝑝𝛼,𝑡(𝑢) =
𝑚𝑡(𝑢)𝛼
∑𝑢′ 𝑚𝑡(𝑢′)𝛼.
(9)
In eq. 9, 𝛼> 0 and zero mass remains zero. At 𝛼= 1 the marginal is unchanged. Increasing 𝛼concentrates
probability on the largest masses. The expected-free-energy precision 𝛾acts earlier on policy scores. Source
Table 3 describes this step in words that can be read as a second softmax over action probabilities. The com-
panion follows source Eq. (28), 𝜎(𝛼log 𝑚𝑡), which is the same power form [Smith et al., 2022, Eq. (28) and
Table 3]. The task model sets alpha: 32 under ModelParameters. At that value a modest lead in policy mass
becomes a near-certain action, so read policy_before_choice to see how a change moved the policies and ac
tion_probabilities to see what the agent would do.
When reading a trial record, check the time indices. The recorded observation time 𝑡marks information avail-
able to the agent. The state index 𝜏marks the point in the trajectory under inference. A posterior 𝑠𝜋,𝜏at
𝑡= 3 can revise a belief about 𝜏= 1. The choice probability at one decision is determined by the observations
available then.
The factorized marginal-message calculation keeps separate categorical marginals for context and location,
indexed by policy and represented epoch. Forward, backward, and likelihood contributions update those
marginals as in eq. 6. After the update, the posterior across policies provides the weights for the displayed
state mixture. The JSON Lines trace also preserves the component state marginals, message iterations, realized
modalities, and the risk, ambiguity, and novelty components of prospective scoring.
Hint then left ⋅Direct right then loss
The scenario names explore-averse and explore-seeking describe the attitude to risk set by the win prefer-
ence, not whether the agent explores. The risk-averse agent asks for the hint first. The risk-seeking agent plays
a machine directly.
Initial update, hint case ⋅Initial update, direct case
The cue-then-left path lets the reader see how a hint makes posterior mass concentrate on policies compatible
with that hint and action. The direct-right path illustrates an early commitment under an outcome preference
that favors a faster choice. The recorded choices and outcomes specify the paths for comparison. Predictive
action probabilities are still computed before consuming the stated choice. This distinction helps diagnose
weak model support for a demonstrated action.
Read a record in the paper’s order. In the first record with an observed hint, read the cue in observations,
compare state_policy_beliefs across compatible policies, and inspect their paired variational_free_ene
rgy and expected_free_energy. Follow policy_before_choice into action_probabilities before looking
16

## Page 18

Figure 8: Two conditioned explore–exploit histories in the left-better context. A asks for the hint and wins left
at RS = 4. B plays right, loses, and returns to start at RS = 8. The state panels show beliefs about represented
epochs 𝜏after the final observation. The 𝑡labels locate observation updates within the policy and neural traces.
Darker shade means larger probability, preference, or normalized activity. Gray in the legal-path grid identifies
controls. Rings mark realized states, actions, or outcomes. Compare precision after the hint in A with its drop
after the loss in B. In C, line color distinguishes left- and right-better hypotheses and line pattern distinguishes
their represented epochs. The raster is a seeded illustration. Reconstructed from [Smith et al., 2022, fig. 8,
p. 29].
17

## Page 19

at the recorded action. In the next record, check the realized reward. Use the direct-loss path to explain why
an unattractive realization and an initially attractive forecast can occur in the same trial. Source Tables 2 and 3
connect the analogous solver arrays to update steps and interpretation [Smith et al., 2022, pp. 27–31].
Darker cells represent higher probabilities in the belief panels. Markers locate the realized states, actions, and
observations. The policy-sequence heatmap encodes action indices. The firing panels in fig. 8 use conditional
state activity from the message-passing update sequence. Local changes and their time-frequency summary
use model-time units. The unit raster is a separate seeded illustration.
Update precision from a change in policy beliefs
Set 𝛽= 1/𝛾. In the shape–rate convention used in source Table 2, an expected-free-energy precision with
shape-one Gamma distribution and rate 𝛽has mean 1/𝛽. For a fixed initial rate 𝛽0 and step denominator 𝜓≥1,
define 𝐺error = (𝜋−𝜋0)⊤(−𝐺). The rate update is
𝛽new = 𝛽−(𝛽−𝛽0 + 𝐺error)/𝜓.
(10)
If new evidence favors policies that 𝐺had scored well, the difference vector points toward −𝐺. At 𝛽= 𝛽0, this
gives positive 𝐺error. Equation eq. 10 then lowers 𝛽and raises 𝛾. The teaching recurrence keeps 𝛽at or above
10−4 so an edited model cannot produce a negative rate. The publication-matched profile applies the update
without that floor. When evidence favors previously unattractive choices, the opposite can happen. Follow the
signs in fig. 9 and recompute both policy distributions after updating the weight.
Figure 9: Opposite responses of expected-free-energy precision. The top row shows the normalized directions
of 𝜋−𝜋0 and −𝐺. With positive initial projection in A, precision rises from 1 to about 1.16 after one update and
settles near 1.28. With negative initial projection in B, it falls to about 0.20 and settles near 0.14. Compare the
middle row’s levels and the bottom row’s changes using the shared vertical scales. Reproduced from [Smith
et al., 2022, fig. 9, p. 32].
18

## Page 20

Both precision update sequences
The angle is most informative when both vectors are nonzero. A plot can rescale them for readability. The
dot product that drives inference uses the unscaled values. Source Figure 9 prints two equal habit weights
𝐸= (0.5, 0.5), 𝐹= (20, 1), and 𝐺= (10, 9) on the left or 𝐺= (1, 9) on the right. With 𝛽0 = 1 and 𝜓= 2, the first
precision values are about 1.1554 and 0.2001, respectively [Smith et al., 2022]. The two-policy inputs preserve
these cases.
Source Section 3.2, pp. 29 and 31, separately computes a five-policy precision update for the hint trial [Smith
et al., 2022]. In its first iteration the prior over the five policies is approximately (0.0417, 0.8332, 0.0418, 0.0417, 0.0417),
so most of the mass already sits on policy 2, hint then left. The policy posterior puts about 0.9523 on policy
2. Applying eq. 10 gives 𝐺error ≈0.3567, 𝛽≈0.8216, and 𝛾≈1.2171. The pinned precision script starts with
this five-policy vector. Compare the fixed numerical input trace with the full hint history. Publication-era
precision script inputs and recurrence
GNN lab 3. Follow a policy from model to action
Open the explore–exploit GNN. Compare the axis order in four declarations. A_reward uses (outcome, context,
behavior), B_behavior uses (next state, previous state, control), V uses (decision, policy), and V_controls
appends the state-factor axis to V. In V, behavior codes 0–3 mean start, hint, left and right. The context control
is always 0.
1. Read column 3 of V, counting columns from 1. Which path does it encode? In B_behavior, which rows
hold the probability mass for the hint control?
2. Copy the model and replace E={(0.2, 0.2, 0.2, 0.2, 0.2)} with E={(0.05, 0.45, 0.45, 0.025,
0.025)}. Which policies gain prior mass? Predict which entries of policy_before_choice change at the
first decision when the action and outcome history is held fixed.
Check. Column 3 is (1,3), so the path is hint then right. B_behavior places probability 1 in the hint-state row
for every previous state under control 1. Policies 2 and 3 both begin with hint. Use the lab commands and
compare the first records of the edited and baseline traces. The five expected_free_energy values stay fixed.
The second and third entries of policy_before_choice, policies 2 and 3 counting from 1, sum to about 0.4025
in the baseline and 0.9179 after the edit. action_probabilities applies action precision after this aggregation,
and with alpha: 32 it already gives the hint a probability near 1 in both runs. The replay fixes the logged hint
action. Read the effect of the new prior in policy_before_choice.
4. Learn across trials
This chapter follows the paper’s three steps. First update a distribution over a model parameter. Then ask
how an uncertain likelihood can make a policy informative. Finally compare learning in stable and changing
environments [Smith et al., 2022, pp. 31–36].
State inference and parameter learning operate on different timescales. Inference asks where the agent cur-
rently is. Learning asks how future trials should begin or how to predict their transitions and observations. A
categorical distribution has a vector 𝜃of nonnegative probabilities summing to one. Positive concentrations 𝑎𝑖
define a Dirichlet density over that simplex.
𝑝(𝜃∣𝑎) = Γ(∑𝑖𝑎𝑖)
∏𝑖Γ(𝑎𝑖) ∏
𝑖
𝜃𝑎𝑖−1
𝑖
,
𝔼[𝜃𝑖∣𝑎] =
𝑎𝑖
∑𝑗𝑎𝑗
.
(11)
The mean in eq. 11 gives the expected probabilities. At the same mean, a larger concentration sum gives a
more concentrated density and a smaller change in the mean for the same new count. For example, (1, 1) and
(100, 100) both have mean (0.5, 0.5). Adding one count to the first category moves that entry to 2/3 in the first
case and to 101/201 in the second.
19

## Page 21

Expected counts can come from posterior states. For supported entries of an initial-state concentration 𝑑, use
𝜂for the weight of the current trial and 𝜔for the fraction of the previous concentration retained. Here 𝑞(𝑠1)
denotes the inferred categorical belief over the initial state after the trial. The publication-era update is
𝑑next = 𝜔𝑑+ 𝜂𝑞(𝑠1).
(12)
At 𝜔= 1 in eq. 12, the existing concentration is fully retained. With smaller 𝜔previous evidence has less
influence. Use the scenario’s declared retention or forgetting parameterization when comparing versions of
the companion scripts. The publication-era scripts were the reference for this guide. Later companion changes
added a base-concentration floor and altered the direction associated with their named forgetting parameter.
For a likelihood column, a count adds the observed outcome weighted by the posterior responsibility of the
conditioning state. A transition count uses a posterior over adjacent state pairs, or a declared approximation to
it. Habit counts can use policy or action weights according to the generative model. Each count belongs to its
stated random variable, and learning temporally static and time-indexed columns requires different indexing.
Allocate an observed count to hidden causes
Take two possible causes and a two-outcome likelihood. One observation is outcome 1, and the posterior over
causes is (0.75, 0.25). With unit learning rate and no forgetting, add 0.75 to row 1 of cause 1 and 0.25 to row 1 of
cause 2. Row 2 receives zero. If both columns began at (1, 1), the updated means are (7/11, 4/11) and (5/9, 4/9).
Normalize each column separately. Assigning a whole count to the most probable cause would throw away
the uncertainty over which cause generated this observation. The explore–exploit examples learn the initial
context through 𝑑, so the learning traces record its changing normalized prior [Smith et al., 2022, pp. 31–34].
Compare information about states and parameters
A cue can tell you which machine is better in this trial. If the cue model itself is uncertain, a sample can also
teach you how cues correspond to contexts on future trials. The first information gain reduces uncertainty
about the current state. The second reduces uncertainty about a parameter such as 𝐴. Source Eqs. (38)–(40)
subtract expected parameter information in the positive-cost convention for 𝐺. The same forecast probabilities
can therefore have different 𝐺under different likelihood concentration strengths [Smith et al., 2022, pp. 34–35].
In the paper’s example, the novelty model holds fixed the predicted outcome distribution. Compare the first
two rows of its trace. The model’s Equations block gives the calculation. For concentrations 𝑎with column
sums 𝑎0, it forms 𝑊= 1
2(1/𝑎−1/𝑎0) entry by entry and scores a state belief 𝑠by (𝐴𝑠) ⋅(𝑊𝑠), where 𝐴holds the
column-normalized 𝑎. The approximate parameter information drops from 0.505 to 0.0505 when the starting
count scale rises tenfold. Increasing the counts changes confidence in the likelihood with no change in its mean.
Compare stable and reversed contexts
RS = 3 trial trace ⋅RS = 4 trial trace
RS = 3 reversal trace ⋅RS = 4 reversal trace
The useful comparison is between action sequences, accumulated context evidence, and the uncertainty that
remains. An agent can know where it usually succeeds and still observe a loss from that machine. A single
reversal trace helps explain why this happens. Claims about average recovery times require multiple runs and
a definition of recovery.
The source shows 30 trials in the stable-context example and 32 in reversal. Both compare win preference
𝑅𝑆= 3 against 𝑅𝑆= 4. Reversal changes the sampled context at trial five while the agent still infers context
from evidence [Smith et al., 2022]. Publication-era stable and reversal branches
20

## Page 22

Figure 10: Context learning over 30 trials with the left machine always better. The first row overlays realized
choices on first-action probabilities. RS = 3 begins with a hint on 15 trials and RS = 4 begins with a hint on 2.
These counts come from the archived reference draws at the course seed, not from the article’s own random
stream. Outcomes appear below. Compare surprise, minimum expected free energy, peak precision, and the
largest within-trial change in the normalized firing proxy. The final row gives the context belief before each
trial. Reconstructed from [Smith et al., 2022, fig. 10, p. 36].
21

## Page 23

Figure 11: Reversal learning over 32 trials. At the dashed boundary, the better machine switches from left to
right. Read the first-action probabilities and white-centered realized choices immediately before and after the
switch, then follow the before-trial context belief at the bottom. RS = 3 starts with a hint on 32 trials. RS = 4
starts with a hint on 24. These counts come from the archived reference draws at the course seed, not from the
article’s own random stream. Reconstructed from [Smith et al., 2022, fig. 11, p. 37].
22

## Page 24

GNN lab 4. Separate a prior from its concentration
The explore–exploit model declares both d_context and D_context. The connection d_context>D_context
records their relationship. The initial probability comes from dividing each concentration by the total concen-
tration. The model also declares eta: 0.5 and the retention setting omega: 1 under ModelParameters.
1. Change only d_context={(0.25, 0.25)} to d_context={(2.5, 2.5)} in a copy of the model. What is
the first prior now? How will the same first trial change the next prior?
2. Follow the lab commands to use the same seed as the baseline. Compare the first trial’s concentration
_left and concentration_right, then the second trial’s p_left_prior.
Check. Both starts are (0.5, 0.5). The hint makes the first-trial context posterior close to (1, 0), so the update
adds about 0.5 to the left concentration. The edited run ends the first trial at about (3, 2.5) and starts the second
with 𝑝(left) ≈0.5455. The baseline changes to (0.75, 0.25) and 𝑝(left) ≈0.75. A larger initial concentration
makes the same posterior evidence count for a smaller share of the updated total.
5. Neural process theory
A generative model specifies probabilities and dependencies. A process theory asks what operations could
compute its inferences, and which measurements could distinguish implementations. Source Section 5, pp. 36–
39, connects marginal message passing to one candidate circuit and uses the hint trial to show several observ-
able consequences of its update rules [Smith et al., 2022].
Follow the messages through a candidate circuit
Start at the observation in fig. 12. One column represents each time 𝜏in the inferred trajectory. When a new
observation arrives at 𝑡, the solver can revise beliefs about the past, update the present estimate, and change
its predictions. There is a separate set of state and error populations for each policy. The source circuit uses
excitatory pathways to add sensory and adjacent-time contributions to a state prediction error. The current
state’s inhibitory contribution subtracts its existing log belief. The same-time subtraction and the forward and
backward arrows implement the terms of eq. 6. An update adds a scaled error to the logits 𝑣. Softmax turns
those logits into normalized state activity.
The top populations in the source circuit pool across policies. Each modulatory link weights a policy’s state
belief by that policy’s posterior mass. For hidden factor 𝑓and represented time 𝜏, the result is̄
𝑠(𝑡)
𝜏,𝑓= ∑
𝜋∈𝒫𝑡
𝑞𝑡(𝜋) 𝑠(𝑡)
𝜋,𝜏,𝑓,
(13)
where 𝒫𝑡is the list of policies represented in the trace at observation time 𝑡. If a policy loses support after an
action or new observation, its state estimate contributes less to the average. In the context factor of the hint
task, the transition is the identity. The same hint can therefore make the left-better context probable at all three
represented times.
Connect a forecast to policy activity and learning
A policy-conditioned state belief predicts an outcome through 𝐴. The circuit in source Figure 12 connects that
forecast to the expected-outcome error in Eq. (27) and adds the novelty term from Eqs. (38)–(40) when the
likelihood is learnable. The simulation directly evaluates the expected free energy from risk and ambiguity,
with parameter information where enabled. State prediction errors, by comparison, are explicit iterative cor-
rections. These are two different computations to locate in the trace [Smith et al., 2022, pp. 22–24, 34–38].
In the proposed circuit, habitual weights 𝐸favor their associated policies and high 𝐺suppresses a policy. Pre-
cision 𝛾changes the strength of that suppression. Observed evidence enters separately through 𝐹in eq. 8. The
23

## Page 25

Figure 12: A candidate neural process for active inference. Match the labeled updates in A to the populations
in B. Sensory input and messages from neighboring states contribute to state error, and the resulting state belief
predicts outcomes. Policy prediction error changes precision, which returns to policy evaluation. The diagram
illustrates a proposed computational routing [Smith et al., 2022, fig. 12, p. 38].
precision update can be interpreted as a dopamine-like modulation of policy evaluation. The level of 𝛾and its
change per iteration correspond to the tonic and phasic proxies described in source Table 3. Action precision
𝛼acts later, after policy beliefs are pooled into action probabilities [Smith et al., 2022, pp. 30–31, 37–39].
At a slower timescale, matrix entries in 𝐴or 𝐵and vectors such as 𝐷or 𝐸can be interpreted as strengths of
connections. A within-trial belief update changes activity. Repeated experience changes the concentrations that
shape future activity and, for learned likelihoods, the information value of further observations. Source Section
5 also describes a proposed link between model reduction during rest and synaptic downscaling. There the
question is which learned changes can be simplified while retaining explanatory power. That SPM extension
is a separate model-reduction example [Smith et al., 2022, pp. 38–39].
Read the activity and response panels
Return to panel C of fig. 8, which draws its context activity from the hint trial in panel A. During the first
observation at 𝑡= 1, the context heatmap shows uncertainty for all three represented times. At 𝑡= 2 the hint
provides evidence about all three represented times. At 𝑡= 3 the win is consistent with the updated belief.
This panel contains six firing proxies because each of the three represented epochs has two context states. Some
traces overlap. The windows trace solver iterations rather than elapsed physiological time.
There are several ways to read the same activity. The firing curves show policy-averaged state probabilities.
The raster illustrates spiking with independently seeded unit samples. The field-potential curves show within-
epoch gradients of each activity channel. The spectral panel sums the magnitudes of all six channels’ windowed
transforms from 4 to 32 Hz on the solver’s 64-sample-per-second model grid. All state probabilities at one
represented epoch sum to one, so adding their signed changes would cancel. A field-potential or ERP proxy
needs a defined channel selection, projection, or transform. The precision panel shows the signed source proxy
8∇𝑖𝛾𝑖+ 𝛾𝑖/8. The auditory chapter specifies the projection for its synchronized cross-level waveforms. The
24

## Page 26

parity appendix compares these readouts with the SPM numerical output.
Locate a GNN connection in the trace
In the explore–exploit GNN model, find B_context in StateSpaceBlock and its identity matrix in InitialP
arameterization. The line s_context-B_context in Connections identifies the transition dependency. The
hint likelihood instead connects s_context and s_behavior to the observed o_hint through A_hint. These
edges describe what depends on what. The solver supplies the message schedule.
Open the initial observation record and the hint trial trace. In the record for observation epoch 2, fix the context
factor and the first represented epoch. Multiply each policy’s state_policy_beliefs.context vector for that
epoch by the matching policy_posterior weight. Sum to check state_beliefs.context using eq. 13. Repeat
for the other two represented epochs. An identity transition and a diagnostic hint explain the common rise in
left-context belief.
To isolate one message update, use the prediction-error example. The normalized-transpose row has forward
message (0.55, 0.45) and backward message approximately (0.4667, 0.5333). Applying softmax to its recorded
logits gives a first-state probability of approximately 0.6741. The published article prints 0.6886 for this ex-
ample [Smith et al., 2022, p. 23]. Its displayed 𝐵†, with columns (0.475, 0.525) and (0.525, 0.475), differs from
the column-normalized transpose of the transition matrix it states, whose columns are (0.4, 0.6) and about
(0.533, 0.467). The trace uses the stated matrix. Finally compare the novelty traces. Scaling concentration while
keeping the categorical mean fixed changes the expected value of learning without changing that likelihood
prediction.
6. Build a two-level auditory model
Lower-level hidden states encode individual tones. Upper-level hidden states encode sequences and their reg-
ularities. The empirical local–global paradigm distinguishes a change within the current tone sequence from a
sequence that departs from the pattern established across trials [Bekinschtein et al., 2009]. In the simulated hi-
erarchy, a slower upper clock allows multiple lower updates within one upper step. The upper belief supplies
a prior for the lower state. After processing the tone, the lower posterior supplies information for revising the
upper sequence hypothesis.
A follows the trial-10 probability assigned to reporting a different fourth tone. In B and C, positive values mean the
projected activity is higher for the standard than for the deviant at that level. The same fourth tone can violate a local
prediction and satisfy the learned global prediction. The onset line links epoch four in A to sample zero in B and C [Smith
et al., 2022, figs. 14–16].
Source Section 6 describes one lower-level trial per upper-level epoch, with two lower tone states and six upper
25

## Page 27

epochs. The upper factors index four possible sequences, six phases, and three report states. The upper likeli-
hoods index outcome, sequence, phase, and report. Tone observations are independent of report. Feedback is
contingent on the report at the final epoch. The actions available at that epoch report same or different [Smith
et al., 2022]. The pinned driver’s hierarchy and policy declarations
The publication describes softened upper tone likelihoods for inference. The MATLAB driver assigns the up-
per concentrations to a2 and the pinned solver checks a when loading likelihood concentrations. Recursion
writes the descending prior into D, and the solver initializes inference from d when available. The figures use
hierarchical marginal message passing with these literal field-precedence rules. Supplemental runs use the
softened upper likelihood and linked lower prior described in the article. Both profiles use the same GNN
factors and trial schedules. Upper concentration assignment ⋅Solver field lookup ⋅Cross-level messages
Figure 13: Two timescales in the auditory mismatch model. Purple arrows carry sequence predictions down
and teal arrows carry tone evidence back up. C and D show the same first nine high–high–high–low sequences.
The outlined fourth tone on trial 10 is low in C, making it locally deviant and globally standard. A high fourth
tone in D is locally standard and globally deviant. Reconstructed from [Smith et al., 2022, fig. 13, p. 41].
Tone GNN specification ⋅Sequence GNN specification
Consider one epoch 𝑘, a sequence hypothesis 𝑧, and two possible lower tone states 𝑎, 𝑏. The lower observation
𝑜𝑘is conditionally independent of the upper sequence once the lower tone state 𝑥is given. Marginalizing over
that state gives the epoch likelihood.
𝑝(𝑜𝑘∣𝑧, 𝑘) =
∑
𝑥∈{𝑎,𝑏}
𝑝(𝑜𝑘∣𝑥) 𝑝(𝑥∣𝑧, 𝑘).
(14)
Equation eq. 14 shows which lower likelihoods and predictions carry evidence to the upper level. In the
publication-era recursion, the upper solver uses the linked lower posterior as a soft observation. Inspect the
26

## Page 28

transmitted vector in the trace before applying the one-epoch likelihood formula. With separate time scales,
what appears locally uncommon can be normal for a block, while a familiar tone pattern can be globally unex-
pected. An unexpected final tone can revise the lower tone belief and the upper sequence belief.
Follow a message through both GNN files
The hierarchy separates the fast inference of a tone from the slower inference of a pattern. A slow variable can
explain several fast observations without coupling their categories into a single large state space. In the paper’s
construction, each step in the upper chain calls a complete lower-level trial. The upper level also represents the
phase of the trial, so one stable sequence state can predict different tones at different phases [Smith et al., 2022,
pp. 39–40, 44–46].
1. Open the lower tone model. In StateSpaceBlock, A[2,2] has axes (heard tone, hidden tone). Locate
the separate D and d_tone declarations. The environment generates categorical observations from a de-
terministic likelihood. The agent infers state using its normalized likelihood counts, initialized from the
softened mapping.
2. Open the upper sequence model. The axes of A_tone[2,4,6,3] are (tone, sequence, phase, report).
Select epoch four and any report to get a tone-by-sequence matrix. In the file’s sequence order (all high,
all low, high with a low fourth tone, low with a high fourth tone), its high row is (1, 0, 0, 1). The high row
at epoch three is (1, 0, 1, 0). At epoch four, either deviant sequence predicts a change.
3. Keep the phases and report labels separate. B_sequence is an identity, B_phase advances the clock, and
B_report implements the chosen control. Read the last row of V_controls (transition, policy, factor). Its
report factor contains controls 1 and 2 for same and different. Earlier rows carry control 0 for no report.
The final column of C_feedback_time gives the logits (0, −1, 1) for null, incorrect, and correct. Tone
preferences are flat.
Predict before checking. Suppose the upper predictive sequence probabilities are (0.60, 0.10, 0.25, 0.05). What
high-tone probability does each of the two rows yield? Which terminal feedback is generated by reporting
same under sequence 2 (high with a low fourth tone, using zero-based GNN indices)?
Check. The dot products give 0.85 at epoch three and 0.65 at epoch four. At epoch six, A_feedback[:,2,5,1]
selects incorrect feedback, with distribution (0, 1, 0). The upper predictions pass through ToneLink to the lower
state labels. The ascending message uses the lower posterior, projected back through the transpose of the link.
The feedback modality stays at the upper level [Smith et al., 2022, pp. 44–46].
Global-standard trial trace ⋅Global-deviant trial trace
Each displayed history yields ten correct reports in ten trials. The common pre-trial probability of high–high–
high–low rises from 0.25 on trial 1 to about 0.769 on trial 10. At tone four on trial 10, sequence surprise is
approximately 0.224 nats for the global standard and 1.611 for the global deviant. The intended profile exposes
the effect of changing upper likelihood and lower prior field use while holding the schedule fixed. Intended
global-standard trace ⋅Intended global-deviant trace
The first and later trials show how a learned prior can modify a response to the same tone or sequence. The
lower likelihood and initial-state concentrations pass from one epoch to the next and from the end of one trial
to the start of the next. Observe which predictions are made before the deviance and which beliefs change after
it. The precision panel plots the source proxy 8∇𝑖𝛾𝑖+ 𝛾𝑖/8 on the iteration grid along with 𝛾𝑖. Source learning
carryover ⋅Source precision readout
Global-standard projections ⋅Global-deviant projections
For the display, the ERP routine orders a 16-sample block of lower-level updates before a 16-sample block of
upper-level updates within each epoch. It holds each level at its current value while the other is updating. The
article explains the waveforms using an analogy with changes in firing. The publication-era routine specifies
a log transform and two Gaussian smoothing widths. With 𝑝𝑚𝑖the synchronized activity of state 𝑖at level 𝑚,
and 𝒮𝑤Gaussian smoothing with full width at half maximum 𝑤samples, the projected response is
27

## Page 29

Figure 14: Hierarchical inference before and after exposure. A and B use the repeated-sequence schedule. C
and D use the schedule with a globally deviant test on trial 10. The final state panels condition beliefs about
each represented epoch 𝜏on the last observation. Read action probabilities by decision, then read the policy
posterior by observation epoch 𝑡. The allowed controls are null (–), same (S), and different (D). In the sequence
names, H and L stand for high and low tones. Darker shade indicates larger probabilities or preferences outside
the policy-control grid. Rings mark realized states, choices, or observations. Reconstructed from [Smith et al.,
2022, fig. 14, p. 42].
28

## Page 30

Figure 15: Simulated unit activity and filtered readouts for the auditory task. The top row pairs trials 1 and
10 of the global-standard schedule. The bottom row does the same for the global-deviant schedule. Within
each panel, darker tiles indicate higher normalized activity. Sequence and tone traces sum the filtered activity
projections across their respective populations. Each level has a shared vertical scale across all four cases. The
dashed line places the fourth-tone onset at inference sample zero. Reconstructed from [Smith et al., 2022, fig. 15,
p. 43].
29

## Page 31

𝑟𝑚(𝑛) = ∑
𝑖
(𝒮2 −𝒮16) [log(𝑝𝑚𝑖+ 1
32)](𝑛).
(15)
Equation eq. 15 applies each smoothing operator to the whole log-activity time series and then reads synchro-
nized sample 𝑛. The resulting model-time waveform depends on the input belief trajectories and the ordering
of update blocks. Published synchronization and waveform calculation ⋅SPM12 Gaussian smoothing
To isolate a contrast, align the two conditions to tone four. For the tone level the globally deviant branch supplies
the local standard, and the globally standard branch supplies the local deviant. For the sequence level subtract
the global deviant from the global standard. The matched conditions share the first nine trials. The separate all-
high control is supplemental. The script labels the all-high tenth trial as locally standard and globally deviant.
Source trial schedules
Figure 16: Trial-10 projections aligned to the fourth tone. A compares the locally standard high tone with the
locally deviant low tone. C compares the globally standard high–high–high–low sequence with the globally
deviant all-high sequence. B and D subtract the deviant trace from the standard trace at the corresponding
level. Markers locate the early tone trough and the sequence peak and trough on the model’s inference-sample
axis. Reconstructed from [Smith et al., 2022, fig. 16, p. 44].
Matched global-standard inputs ⋅Matched global-deviant inputs ⋅Standard waveform CSV ⋅Deviant waveform
CSV
Work through the local and global definitions using the tone letters in the schedule. Then open the correspond-
ing trace and compare the posterior immediately before and after the last tone. The original article connects
these modeled effects with mismatch negativity and P300 findings. The reconstruction illustrates the model
concept using defined simulated inputs, with its evidence and numerical limits listed in the coverage ledger.
Read the fourth-tone prediction and update
At each epoch, read linked_tone_prior as the prediction routed down from the sequence model and
p_high_prior as the high probability actually used by the tone solver. After the sound, read tone_evidence_
upwards and sequence_probabilities. For the literal profiles on trial 10, both branches predict about 0.200
high before observing tone four. The lower solver starts that epoch at about 0.831 high in both branches using
30

## Page 32

the accumulated tone counts. It sends a soft outcome strongly favoring the tone that was heard. The upper
posterior then concentrates on high-with-low in the global standard and all-high in the global deviant. For the
intended profiles, the computed and used descending priors agree. The difference in before-and-after fields
shows where the implementation’s choice of prior enters the calculation [Smith et al., 2022, pp. 40, 46–47].
Compare trial 1 and trial 10 in the standard trace. For the first three high tones, all-high and high-with-low both
fit the observations. Their relative weights on trial 10 reflect the evidence carried forward from earlier trials.
At epoch six, report is 2 (different) for high-with-low and 1 (same) for all-high, with feedback 2 (correct)
in both. The task asks whether the fourth tone repeats the first three. The global standard label concerns the
pattern’s frequency across trials.
Check your interpretation. If both runs share the first nine trials, any divergence between their trial-10 traces
should begin when their observations differ. Read epochs 3, 4, and 6 in the global deviant trace to check the
prediction, update, and report in that order. Then inspect fig. 16. Its horizontal coordinate counts simulated
update samples from fourth-tone onset. Different shapes at the two levels describe the model’s processing,
which the paper connects to empirical mismatch negativity and P300 [Smith et al., 2022, pp. 40, 47].
GNN lab 5. Connect the sequence and tone models
Read the lower tone model and the upper sequence model. Find ToneLink in the upper model’s Connections.
The upper level predicts tone identity from sequence and phase. The lower level supplies updated tone evi-
dence back to the upper level.
1. The lower A has two output categories and two hidden tone categories. The upper A_tone adds sequence,
phase and report axes to the tone-outcome axis. Which upper state factor leaves the predicted tone un-
changed for fixed sequence and phase?
2. In a copy of the upper model, replace only the last 2 in ScheduleStandard with 0. Leave the lower model
as it is. Use A_tone to predict tone four of trial 10. Follow the lab commands and compare your result
with the baseline trace.
Check. A_tone has shape (2, 4, 6, 3) ordered as tone outcome, sequence, phase and report. The three entries on
the report axis are equal for any other fixed indices. Sequence code 2 has a low fourth tone, while code 0 keeps
the fourth tone high, so the prediction for the edited trial 10 is a high fourth tone. Compare the traces at trial
10, epoch 4. linked_tone_prior still favors low after nine repetitions of sequence 2. The tone_evidence_upw
ards vector moves from near (0, 1) in the baseline to near (1, 0) after the substitution. The sequence schedule
changed the observation delivered to the lower model. The edited schedule now equals ScheduleDeviant, so
this run reproduces the global-deviant condition from the standard scenario.
7. Fit and compare behavioral models
Forward simulation asks what actions a model predicts when its parameters are supplied. Model inversion
asks which parameters make observed actions probable. A behavioral record in this resource has columns for
participant, trial, decision, action and outcome. The example data are simulated so the generating parameter
values are available for a recovery comparison.
31

## Page 33

A follows accepted variational Newton iterations for one participant. Compare the fitted and generating action precision in
B. The dotted diagonal marks exact recovery. In C, protected exceedance is near one-half for each model. The comparison
aligns the two simulated cohorts by generating-grid position [Smith et al., 2022, fig. 17, pp. 48–52].
Transcribe an observed trial
The paper’s trial record has three observation times and two intervening actions. Its example starts at the initial
screen, takes the hint, observes a left cue, chooses the left machine, and then wins. The context factor has a
single structural control. The choice factor changes after each action and identifies the choice modality. The
start observation, repeated context control, and choice modality are implicit in the companion’s encoding. The
two recorded action–outcome pairs are hint–left and left–win [Smith et al., 2022, pp. 48–49].
Interpret the first left as an outcome following hint, and the second left as an action following that outcome.
For a participant who chooses a machine first, the second row is start,none. It records the forced continuation
of that path. Read the admissible action sequences in the explore–exploit GNN and predict which second
actions are possible after hint versus after a direct machine choice. In V, a hint can be followed by left or right,
and a machine choice only by the return to start. The observed win belongs after the machine action, so it can
inform later choices and trial learning [Smith et al., 2022, pp. 49–51].
Consider how much two free decisions can tell you about parameters even when the optimizer converges. The
fitting instructions give the runnable record.
Likelihood, priors, and posterior checks
For a candidate parameter vector 𝜃, replay each participant’s observations in chronological order. At decision
𝑗, let 𝑦<𝑗contain the observations and actions available before that decision, including the current pre-choice
observation. Score the recorded action 𝑎𝑗first, then incorporate its outcome into the history for the next deci-
sion. The introductory fit uses a reduced exact-context replay kernel. Its sequential action log likelihood for 𝐽
decisions is
ℒ(𝜃) =
𝐽
∑
𝑗=1
log 𝑝𝜃(𝑎𝑗∣𝑦<𝑗).
(16)
In eq. 16, each term scores a choice with the probability calculated from its own pre-choice history. The source-
matched fitter adds machine epsilon to that probability before taking its logarithm. Larger action precision
and a stronger preference for early reward can both make an already favored direct choice more probable.
This tradeoff can make fitted parameters correlated even when a model predicts actions well. Inspect the
32

## Page 34

joint posterior covariance as well as marginal intervals. A concentrated posterior can reflect a strong prior or
informative observed actions.
The worked example optimizes a Gaussian-prior log joint in transformed coordinates. Positive parameters such
as 𝛼and RS use logs, and the learning rate 𝜂uses a logit. The prior locations for those coordinates are log 16,
log 5, and 0. The diagonal prior variances are 0.25. Around the optimum̂ 𝜃, a local Laplace approximation uses
the positive curvature matrix of the negative log joint, 𝐾, for covariance 𝐾−1. The approximate log evidence is
the log joint at the optimum, including the prior’s normalizer, plus 𝑛
2 log(2𝜋)−1
2 log |𝐾|, where 𝑛is the number
of free coordinates. The exported optimization trajectory uses the unnormalized log joint because its omitted
constant has no effect on the fitted mode.
Maximum likelihood maximizes the action log likelihood in eq. 16. Maximum a posteriori estimation adds the
log prior over candidate parameter values. Model evidence averages the likelihood over that prior, which is
why a model can gain accuracy at the mode while losing evidence. The introductory fitting lab uses a posterior
mode and its local curvature. The Figure 17 replication uses the source variational Laplace updates, evidence,
and Gaussian posterior [Smith et al., 2022, pp. 47, 49–51].
There are two kinds of prior here. The agent’s categorical context prior and payoff preferences are part of the
agent’s task model. The experimenter’s estimation priors express uncertainty about parameters like action
precision. A variance of 0.25 on log 𝛼constrains values relative to the estimation center on that scale. It does
not set the agent’s belief about which machine is better. In the GNN, find FitPriorNatural and fit_prior_va
riance, then distinguish them from the generative truth and the context counts [Smith et al., 2022, pp. 49–51].
Figure 17 trajectories and predictions ⋅Native recovery and group estimates ⋅Matched Octave comparison
Start with the dotted diagonal in the recovery panels. A point above it means the fit overestimated the pa-
rameter. In the group row, compare a circle and diamond at the same parameter within one panel. The center
shows the estimate, and the interval shows uncertainty around it. Models that fix a coeﬀicient at zero can move
the averaged estimate toward zero.
The single-participant example uses a 32-trial reversal with a switch after trial four and generating values 𝛼= 4,
RS = 6. Each recovery cohort crosses 𝛼∈{4, 16, 24} with RS ∈{4, 6}. The two-parameter cohort fixes 𝜂= 0.5.
In the three-parameter cohort the generating values are 0.2 for the first three participants and 0.8 for the last
three. The source’s post-fit probability check in that cohort uses the generating learning rate and fitted action
precision and win preference. Variational inversion fits all three parameters. Publication-era fitting driver
The Figure 17 run instructions cover both archived seeds.
Interpret an individual fit
Simulation produces histories with known generating parameters. Inversion estimates parameters given ob-
served histories, using the same task GNN in the demonstration. The refitting commands reproduce both
steps.
The fitted position and covariance describe the approximate posterior on the transformed scale (the coun-
terparts of the paper’s DCM.Ep and DCM.Cp). The reported estimates and interval are back-transformed for
interpretation. Approximate log_evidence corresponds to the paper’s DCM.F, and log_likelihood scores ac-
tions at the fit. Use the convergence and regularization indicators alongside the optimization trajectory. To
diagnose parameter dependence, divide each off-diagonal covariance by the product of its two marginal stan-
dard deviations to get a posterior correlation. Examine that correlation alongside the estimates and widths
[Smith et al., 2022, pp. 50–51].
Check the model’s predictions. In the fitting trace choose kind == "prediction", participant == "demo
", and model == 2. Find the average of observed_action_probability on all rows and again on just deci-
sions where the participant had a choice. Treat decision == 2 with action == 0 as the forced continuation.
The seeded example gives about 0.881 across 64 rows and 0.788 across the 36 actual choices. Forced rows con-
tribute probability one, which can make the overall average look better. The fitted_simulation rows give
33

## Page 35

Figure 17: GNN reconstruction at seed 20220204, following the source fitting and recovery example [Smith
et al., 2022, fig. 17, p. 48]. A connects accepted Newton steps from prior to fit. Crosses mark rejected proposals
in A and B and generating values in C and D. E shows posterior covariance on the transformed scale. Read
the vertical distance from the diagonal in F–H as recovery error. Below, compare full PEB coeﬀicients with the
model-averaged means from 1,000 stabilized GNN draws. The panels use different vertical scales and show
±1.96 marginal standard deviations.
34

## Page 36

fresh choices from the fitted parameters under the same task schedule. Compare hint frequency or the rate of
choosing the recently better machine across the reversal, then explain what each check can establish [Smith
et al., 2022, pp. 51–52].
Recovery, model comparison, and groups
Parameter recovery. Simulate across the plausible parameter region, fit every history, and compare estimated
and generating values. Plot dispersion, systematic bias, and plausible intervals. A strong correlation in a six-
participant demonstration can coexist with biased estimates or poor coverage.
Model comparison. The publication-era driver constructs separate two- and three-parameter generating co-
horts and places their evidences side by side in the random-effects comparison. The Figure 17 replay preserves
those columns in source order. To ask which model predicts a given participant’s observed actions better, fit
both candidates to the same history. The introductory fitting example demonstrates that paired design. Two-
parameter cohort ⋅Three-parameter cohort ⋅Source model-evidence call
Group modeling. Carry each participant’s uncertainty to the next level. The teaching example uses a Gaussian
likelihood approximation with an intercept, group indicator, synthetic age and shared random-effect variance.
It removes the first-level prior contribution before group analysis. Compare full and reduced designs to see
which coeﬀicients are supported by the simulated histories. The six synthetic participants illustrate the method
and support no substantive empirical conclusion.
Decide what the recovery and group results support
In the paired teaching summary, the recoverability rows compare estimates against known values. Read
correlation and root-mean-square error together. In the teaching cohort the learning-rate correlation is about
0.957, yet its root-mean-square error is about 0.206 on the unit interval. A high correlation can show ordering
even when point estimates remain imprecise. Compare those diagnostics with the two seeded Figure 17 runs
before interpreting differences between participants [Smith et al., 2022, pp. 50–52].
The random_effects_model_comparison rows answer a different question. One row per participant enters
the comparison, with one log evidence per candidate model. Expected frequency is the mean population
share for a model. Ordinary exceedance is the posterior probability that a model has the largest population
share, conditional on allowing those shares to differ. Protected exceedance also allocates probability to the null
hypothesis of equal frequencies. With two models and Bayesian omnibus risk 𝑟0, the posterior probability of
that null, it combines ordinary exceedance XP𝑘with the null probability 1/2 [Rigoux et al., 2014].
PXP𝑘= (1 −𝑟0) XP𝑘+ 𝑟0
2 .
(17)
Check. In the paired teaching cohort, the three-parameter model’s ordinary exceedance is about 0.989 and 𝑟0 is
about 0.625. Substitution in eq. 17 gives a protected exceedance of about 0.68. Then open the Figure 17 results
and identify which participant history contributes to each evidence column [Smith et al., 2022, pp. 51–52].
For the parametric empirical Bayes example, inspect the group_design rows and the group_effects row. The
design includes an intercept and centered group and synthetic age. Each column of the reported coeﬀicient
matrices corresponds to one transformed parameter, and each row to a regressor. The intercept measures an
offset from the estimation prior center. Locate the group-by-learning-rate cell and compare its interval and
inclusion in full and reduced. The reduced result fixes excluded coeﬀicients to zero. Its relative_log_evi
dence compares the reduced design to the full design. A selected synthetic age coeﬀicient in this six-person
simulation is a reminder to validate a group workflow over more histories before interpreting a design effect
[Smith et al., 2022, p. 52].
35

## Page 37

Follow the source group reduction and averaging
The source passes the six three-parameter first-level posteriors to PEB. Let 𝑔𝑖be the group code (+1 for the first
three participants and −1 for the next three). The age placeholder is generated from a standard normal draw
𝜉𝑖as 30 + 5𝜉𝑖. A bar denotes the average over all six participants. Centering the covariates gives the design
𝑋𝑖,∶= (1, 𝑔𝑖−̄ 𝑔, 5(𝜉𝑖−̄ 𝜉)) .
(18)
In eq. 18, the difference between the two group codes is two units. At equal age, the fitted difference between
groups on a transformed parameter scale is twice its group coeﬀicient. The age regressor is simulated inde-
pendently and illustrates group-model uncertainty in a small sample. The group GNN defines the contrast,
age distribution, and sample count. The explore–exploit GNN supplies the first-level likelihood, transition,
preference, and learning tensors, along with the parameter values and priors used in the replay. Source PEB
design
The companion script calls spm_dcm_peb_bmc on the full group posterior. Its automatic search scores nested
models by fixing selected group coeﬀicients to zero. For a small set of eligible coeﬀicients it scores every inclu-
sion mask. For a larger set it first screens single-coeﬀicient removals by evidence, evaluates a smaller joint space,
and repeats if the winning model removes coeﬀicients. In the final search space, posterior model probabilities
weight the evidence for including each coeﬀicient [Smith et al., 2021].
The highest scoring mask describes one candidate model. Stochastic Bayesian model averaging propagates
uncertainty over masks. SPM uses an evidence window and samples a model 𝑚at each iteration. It then
samples the group coeﬀicient vector 𝑏from that model’s reduced Gaussian posterior.
𝑚𝑖∼Categorical(w),
𝑏𝑖∣𝑚𝑖∼𝒩(𝜇𝑚𝑖, Σ𝑚𝑖) .
(19)
In eq. 19, w is the normalized evidence weight of the models in the averaging window, and the Gaussian
moments belong to each reduced model. The source reports the sample mean and sample variance of each
coeﬀicient. These estimates can change with the seed even when the model probabilities stay fixed. The parity
appendix compares both steps with the pinned source using matched posteriors, priors, and draws.
Consider the cumulative probabilities as cut points on the unit interval. A uniform draw selects the model
whose interval contains it. The stabilized GNN mode calculates the evidence weights without forming an
ill-conditioned matrix product. The literal SPM mode uses the weights from the archived Octave calculation.
Both modes fit the participants and estimate the reduced Gaussian models in GNN. At seed 7, two draws fall
between the slightly different cut points. This makes model selection sensitive to rounding even when the
retained set of models agrees.
Check. In the comparison report, find the exhaustive and greedy searches. Identify a mask that drops a group
coeﬀicient and check that the winning mask agrees across seeds. Then compare the model-averaged coeﬀicients
within each seed. Relate the group analysis to the first-level DCM.Ep and DCM.Cp counterparts in GNN lab 6.
GNN lab 6. Fit two hypotheses to the same choices
Find FitTruth, FitPriorNatural, and fit_prior_variance in the explore–exploit GNN or its native extrac-
tion. FitTruth supplies the values that generate the demonstration participant. FitPriorNatural records the
parameter prior centers in natural units before transformation. Here 𝛼sharpens the action distribution, RS
scales the win log preference, and 𝜂weights context learning.
1. Predict what happens to the number of fitted coordinates when you let the learning rate vary. Use the lab
commands to fit both hypotheses to the demonstration participant’s choices. In both fits the same GNN
and the same observations define the task.
36

## Page 38

2. Compare log_likelihood, log_evidence, covariance and estimates across the fits. Which model as-
signs a larger likelihood at the fitted point? Which has the greater approximate evidence once uncertainty
and the prior are integrated?
Check. The fixed-rate fit has two free coordinates and holds 𝜂= 0.5. The free-rate fit has three coordinates
and estimates 𝜂near 0.54. On the default demonstration history the log likelihood at the fitted mode is about
−13.75 with a fixed rate and −13.65 with the rate fitted. The approximate log evidences are about −17.29 and
−17.34, respectively. The ordering changes, and the evidence difference is small. Simulating choices from
known parameters and estimating parameters given fixed choices answer different questions.
8. From a worked example to a new model
The paper ends by asking readers to work the hand calculations, inspect their implementations, and use those
intuitions to adapt a model to a new study [Smith et al., 2022, p. 52]. Start with a static inversion and a two-time
update on paper, then find each input and intermediate value in its GNN model and trace.
Capstone. Change one assumption and explain the result
Start with the explore–exploit model and the reversal trace. State a prediction about how strongly the agent will
favor its previous context after the better machine changes. On a working copy of the model, scale both initial
d_context concentrations by four, from (0.25, 0.25) to (1, 1), leaving their ratio and the process schedule fixed.
These concentrations set the strength of the initial context prior. The normalized initial probability remains
(0.5, 0.5). By the learning rule, one update from identical evidence has a smaller effect on the normalized prior
when its starting concentration is larger.
Follow the capstone commands to evaluate the baseline and edited models under the same seed. Check the
first pair of action-probability vectors in traces/reversal.jsonl before interpreting any later differences.
In summaries/reversal.csv, align runs by trial, locate the context switch with true_context, and read
p_left_prior before each trial. The hint field lets you count information-seeking choices over the same trial
range.
Use fig. 11 to locate the switch in the baseline task. Compare context beliefs and actions before and after it
in your two replays. The first action distributions agree to numerical precision before learning changes either
model. Later actions and sampled outcomes can diverge. Use the learning chapter to explain the change
in prior strength and distinguish a controlled same-evidence calculation from a full simulated trajectory. If
you take the experiment to behavioral data, use the fitting chapter to check recovery and covariances before
interpreting a group effect.
In the supplied example both models start at 0.5 for the left context. On trial 2 their priors are about 0.75 for
the baseline and 0.60 for the edited model. The full histories contain 24 and 26 hints, respectively. Both runs
replay the same captured random variates. These counts describe the fixed seed.
Save the edited GNN and a short comparison with the scenario, seed, field and axes changed, first difference
in the trace, and your interpretation. Include the baseline and edited values for the measure you chose before
running. The source also points to multi-agent tasks, higher-order parameters over elements such as habits
and precision, and models connecting discrete decisions to continuous control. Each adds dependencies that
should be specified and traced with the same care.
Check what a behavioral fit identifies
Imagine two agents that obtain roughly the same payoff after the switch. A strong prior and a low learning rate
could both delay switching, even though they differ in how another informative observation changes belief. For
parameter recovery, simulate at known prior strengths and learning rates, then assess which values the task
can recover and with what uncertainty. For model recovery, simulate histories under each plausible model
and fit every candidate to each history. Record which models the comparison confuses and in which parts of
37

## Page 39

the parameter range. This separates evidence about a fitted value from evidence about the mechanism that
generated the choices [Wilson and Collins, 2019].
Write a new two-state model
For a final transfer exercise, specify whether a door is open from a warning light. The prior probability of an
open door is 0.25. The light is on with probability 0.8 given an open door and 0.2 given a closed door. Create
a new Markdown GNN file with two hidden door states, two observed light states, and one observation time.
Use the binary model as a syntax reference and keep its variable names, because the scenario reads the prior
from D, the likelihood from A, and the observed category from ObservedOutcomes. State which category comes
first, describe its dependencies in the connections, fill the prior and likelihood, and declare which light outcome
you observed.
Predict the evidence and the open-door posterior when the light is on. Validate and run the model with the
transfer exercise commands. The synthesis module runs the unedited perception-figure3 scenario as well as
the reversal baseline, so step-by-step compare can set your door model against it. Compare the first state’s
prior, likelihood, evidence, and posterior in the resulting trace with the four entries you used in your
calculation. With open and light-on encoded first, the evidence is 0.35 and the first-state posterior is 4/7. Then
condition on the light being off. The evidence is 0.65 and the open-door posterior is 1/13. Use the compiled
graph to verify that your state and observation ordering can be recovered from the native model.
Appendix A. Probability and model reference
Prior, conditional, joint, and posterior
The article’s weather example makes each normalization explicit. Let 𝑐be cloudy and 𝑟be raining. Supply
𝑝(𝑐) = 0.7, 𝑝(𝑟∣𝑐) = 0.6, and 𝑝(𝑟∣¬𝑐) = 0.01. The complementary probabilities follow by subtraction from
one. The diagram in fig. 18 corresponds to source Figure A.1. The weather GNN source and compiled view
supply inputs for the numerical tables.
Figure 18: The highlighted overlap represents cloudy and rainy cases. A combines that overlap with the full
sample space to give 𝑃(cloudy, rain) = 0.42. B restricts the reference set to cloudy cases, so the same overlap
gives 𝑃(rain ∣cloudy) = 0.42/0.70 = 0.60. The drawn areas are schematic. The numerical masses come from
the worked example [Smith et al., 2022, fig. A.1, p. 53].
Conditional inputs ⋅Joint and marginal values ⋅Posteriors
38

## Page 40

Table 4: Weather likelihoods, corresponding to source Table A.1.
Observed condition
Given cloudy
Given clear
Raining
0.60
0.01
Dry
0.40
0.99
Multiplying each column in tbl. 4 by its prior yields tbl. 5. Summing a row finds the observation evidence.
Table 5: Weather joint probabilities and evidence, corresponding to source Table A.2.
Condition
Cloudy joint
Clear joint
Evidence
Raining
0.420
0.003
0.423
Dry
0.280
0.297
0.577
Divide each joint entry by its row sum to obtain tbl. 6.
Table 6: Weather posterior probabilities, corresponding to source Table A.3.
Observation
Cloudy posterior
Clear posterior
Raining
0.420/0.423
0.003/0.423
Dry
0.280/0.577
0.297/0.577
The probability of observing rain under a cloudy sky is 0.6. The probability of cloudy sky given the observed
rain is about 0.993. They divide the same joint mass by different totals.
The sum rule partitions the rain event into its cloudy and clear cases. The product rule makes each part a
likelihood times a prior. These rules still apply on a restricted sample space, such as conditioning every term
on a season. Ask which inputs would need to change to estimate the cloud posterior given that it is raining in
winter. You would need the winter-specific cloud prior and both winter-specific rain likelihoods. The order of
conditioning is part of the question [Smith et al., 2022, pp. 53–54].
Calculate on a logarithmic scale
A natural logarithm turns a product into a sum. For rain and cloud the joint log probability is log(0.6) +
log(0.7) = log(0.42). To obtain the cloud posterior from the joint, subtract the log evidence log(0.423). Ex-
ponentiating the resulting log probability yields 0.42/0.423. To recover the evidence from the two log joint
weights, exponentiate and sum the resulting probabilities, or apply a stable log-sum-exp to the log weights.
Summing the two logs would compute the logarithm of their product. These operations explain why log mes-
sages can be added at a factor and why hidden alternatives still need to be summed in probability space [Smith
et al., 2022, pp. 54–55].
Softmax normalizes exponentiated scores. With two scores 0, 1, precision 𝛾= 0 gives probabilities (0.5, 0.5),
𝛾= 1 gives approximately (0.269, 0.731), and 𝛾= 2 gives approximately (0.119, 0.881). Adding the same
constant to both scores preserves all these distributions. Changing their difference changes the decision. In
policy inference, 𝛾specifically weights the −𝐺term. An action distribution can have a separate precision
[Smith et al., 2022, pp. 30–31, 56].
Free energy bounds and probability geometry
For normalized categorical vectors, first take 𝑝𝑖> 0 wherever 𝑞𝑖> 0. Then log 𝑥≤𝑥−1 gives
39

## Page 41

−𝐷KL(𝑞‖𝑝) = ∑
𝑖∶𝑞𝑖>0
𝑞𝑖log(𝑝𝑖/𝑞𝑖) ≤∑
𝑖∶𝑞𝑖>0
(𝑝𝑖−𝑞𝑖) ≤0.
(20)
The last inequality in eq. 20 uses the fact that 𝑝can assign mass outside the support of 𝑞. Equality throughout
requires 𝑝= 𝑞. If 𝑞𝑖> 0 and 𝑝𝑖= 0 for some category, the divergence is infinite. Entropy 𝐻(𝑞) = −∑𝑖𝑞𝑖log 𝑞𝑖
depends on one distribution. Cross-entropy satisfies −∑𝑖𝑞𝑖log 𝑝𝑖= 𝐻(𝑞)+𝐷KL(𝑞‖𝑝). Information gained from
an observation can be measured as 𝐷KL(𝑞(𝑠∣𝑜)‖𝑞(𝑠)). Averaging this divergence over predicted observations
gives mutual information.
If a continuous latent variable replaces the discrete state, replace sums by integrals with the same measure on
both sides. The Dirichlet normalizer uses the gamma function, Γ(𝑥) = ∫
∞
0 𝑡𝑥−1𝑒−𝑡𝑑𝑡for 𝑥> 0. Integration
by parts gives Γ(𝑥+ 1) = 𝑥Γ(𝑥), which yields factorials at positive integers while permitting positive real
concentration parameters.
Check two limits. A fair binary outcome has entropy log 2 and a certain outcome has entropy 0. If the forecast
makes the outcome independent of the state, the average likelihood entropy equals the forecast entropy and
the expected state information in eq. 4 vanishes. For the gamma recurrence, Γ(1) = 1 since the integrand is
𝑒−𝑡and its integral over the positive real line is 1. The recurrence then gives Γ(2) = 1, Γ(3) = 2, and Γ(4) = 6.
Substitute 𝑎= (2, 2) in eq. 11 to get a normalizer of 6. Its two-category density is 6𝑥(1 −𝑥) and integrates to
1 on [0, 1]. The same gamma function handles non-integer counts from belief-weighted updates [Smith et al.,
2022, pp. 55–57].
Inspect the exported traces
The tabular downloads collect model notation, update rules, output-field mappings, and worked probability
tables. In any trace, keep beliefs distinct from their arguments. A policy probability indexes a member of the
policy set. A state prediction indexes one hidden factor at one hypothesized time. An observation indexes one
outcome modality. Consult the export’s field descriptions and its GNN variable axes before reshaping it.
Table 7: Trace field families and numerical checks.
Field family
Index or role
Immediate check
Prior or posterior state
Factor, state, and time
Probabilities sum to one along the
state axis
Policy prior and posterior
Candidate policy and observation
time
Trace sign and scale of 𝐹, 𝐺, and 𝛾
Action distribution
Action and decision time
Sum the policy mass for each
immediate action
Realized outcome
Modality and observed time
Align the cue and payoff with the
realized location
Prediction error
Update iteration, state, and state
time
Check the log floor and
convergence rule
Simulated readout
Channel and modeled time
Confirm stated projection, units
and subtraction direction
Appendix B. Worked exercises
Work the static and two-time examples on paper first. The third exercise checks how policy probabilities be-
come action probabilities. For each exercise, predict a result, locate its inputs in the model, and identify the
matching record in the bundle. The first two follow the printed examples and exercises in source Appendix B
[Smith et al., 2022, pp. 57–59]. The module also reruns the rain example of source Appendix A, so its trace sits
40

## Page 42

beside the exercise traces. Appendix G gives the commands. The source concordance identifies the comparable
publication-era scripts [Smith et al., 2021].
B.1. Invert a static generative model
The static example model and its trace hold this calculation. Set 𝐷= (0.5, 0.5). The first outcome has probabil-
ities (0.9, 0.3) under the two states. After seeing it, the unnormalized weights are (0.45, 0.15), so the evidence
is 0.6 and the posterior is (0.75, 0.25).
Exercise. Use 𝐷= (0.75, 0.25) and first-outcome likelihoods (0.8, 0.2). Predict the evidence and which state is
favored, then compute the exact posterior.
Solution. The joint weights are (0.60, 0.05), yielding evidence 0.65. The posterior is (12/13, 1/13). In log space
the same update is softmax(log(0.60), log(0.05)). The posterior odds are 12, the product of prior odds 3 and
likelihood ratio 4.
Check the native GNN. In the static exercise file, find the prior D, the observation-by-state likelihood A, and the
recorded observation. The paper’s first observation corresponds to GNN index 0 and selects the first row of A.
Which cells determine the two weights 0.60 and 0.05? Compare your predicted posterior for state 1 with the
first record in the packaged trace. The trace numbers states starting at 1. Each row gives one state’s likelihood,
prior, and posterior, and repeats the common evidence [Smith et al., 2022, pp. 57–58].
The companion-script trace adds 0.01 inside the prior and likelihood logarithms. Its first-state probability is
0.9185318. The exercise commands reproduce both conventions.
B.2. Pass messages through two times
The dynamic example uses 𝐷= (0.75, 0.25), first-outcome likelihoods (0.8, 0.2), and a transition that swaps the
two states. The first outcome occurs at the first time and the complementary outcome at the second. Initialize
both approximate marginals uniformly. Apply the first-time and last-time equations from the model chapter
in order, treating yet-unobserved likelihoods as flat. Add 0.01 inside each log in this arithmetic example. After
the first observation, the first entry is about 0.8683 for the first time and 0.2865 for the second. After the second
observation, it is about 0.9115 and 0.0781, respectively. The second observation reinforces retrospectively the
view that the first hidden state was the first category.
Exercise.
Change 𝐷to (0.5, 0.5), use the identity transition, and let the two observations both be the
first outcome with likelihoods (0.9, 0.1).
Start from uniform marginals.
Apply the same log offset
and sequential update order as in the preceding example.
Record the first-state belief at the four pairs
(𝑡, 𝜏) = (1, 1), (1, 2), (2, 1), (2, 2). Compare the two values at 𝑡= 2 with the exact posterior.
Solution. On the first sweep the prior and reverse messages are constant for the first state. Normalizing
(0.91, 0.11) gives its first entry 0.8922. The unobserved second time uses only the half-weighted forward log
message and yields 0.7345. Repeating with the second observation available gives about 0.9315 and 0.9663. The
identity transition means the exact posterior uses two independent emissions from the same class. Using the
original exact likelihoods, the first-state probability is 0.92/(0.92 + 0.12) = 81/82 at both times. The difference
highlights effects of the approximate update, numerical floor and finite sweep count.
Read the messages. In the published worked example, the prior contributes (1
2 log .76, 1
2 log .26) to the first
update, and the observation contributes (log .81, log .21). The backwards message from the uniform future
belief is constant across states. Adding the entries and applying softmax gives (.8683, .1317). When updating
the second time at 𝑡= 1, the observation has yet to arrive. Its two equal log entries cancel in the softmax, leaving
the swapped first-time belief as the sole informative input. The half-weighted transition message makes the
second-time distribution less extreme [Smith et al., 2022, p. 58].
Locate the transition and observations in the swap model and the identity exercise model. The latter’s B pre-
serves the state, whereas the former’s B swaps it. Ask which entries change in eq. 6 when you move from
41

## Page 43

(𝑡, 𝜏) = (1, 2) to (2, 1). In the trace, log_past and log_future already include the half weights. Add them
to log_observation and apply softmax to reproduce the one-sweep result. The summary also gives the exact
filtered and smoothed probabilities [Smith et al., 2022, p. 58].
The swap trace and identity trace expose the update sequence. At (2, 1) in the swap example, the nonconstant
backward message is about (−.1619, −.6078). The second observation enters the likelihood at (2, 2). In this
one-sweep schedule, the (2, 1) update uses the earlier prediction at (1, 2). To check the approximation gap,
compare single_sweep and smoothed at each epoch in the identity summary.
B.3. Interrogate a policy trace
Exercise. Suppose three policies have posterior weights (0.45, 0.35, 0.20). The first two prescribe the same cue
action and the third prescribes a direct action. Compute action probabilities at 𝛼= 1 and 2.
Solution. The policy masses aggregate to (0.80, 0.20). At 𝛼= 1 those are the action probabilities. At 𝛼= 2
use weights (0.64, 0.04), which normalize to (16/17, 1/17) by eq. 9. Squaring before pooling would give a cue
probability of 65/73. Compare these two numbers to see why the order of operations matters.
Exercise. Imagine changing the payoff preference for winning at a late time while holding the current state
estimates fixed. Predict which quantities can change on the next policy scoring step and which require a new
observation.
Solution. The preference contribution to 𝐺changes as soon as policies are rescored. The forecast conditional
on one fixed policy stays the same during this scoring step. Policy weights and the action distribution can
change immediately. A new observation supplies evidence for a within-policy state update, and a completed
trial can update concentration parameters when learning is enabled. In the hint-first trace, locate expected_
free_energy and policy_before_choice on the first decision row. Then identify the observed outcome and
the resulting policy_posterior in that row.
Appendix C. Equation crosswalk
The numbers in this appendix refer to the source tutorial [Smith et al., 2022]. Write 𝑞𝜋for a policy-conditioned
predictive or approximate distribution, 𝜎for softmax, 𝑃𝐶for normalized outcome preferences, and ⟨𝑓⟩𝑞for
expectation. The coverage ledger links cases to their numerical evidence.
C.1. Inference and scoring
Table 8: Source equations (1)–(15) for inference and scoring.
Paper equation
Equivalent form and interpretation
(1)
𝑝(𝑠∣𝑜, 𝑚) = 𝑝(𝑜∣𝑠, 𝑚)𝑝(𝑠∣𝑚)/𝑝(𝑜∣𝑚). The
perception traces expose the weights and
denominator.
(2)
𝑝(𝑜, 𝑠) = 𝑝(𝑜∣𝑠)𝑝(𝑠). The pointwise product gives the
joint.
(3)
𝑝(𝑜, 𝑠, 𝜋) = 𝑝(𝜋)𝑝(𝑠∣𝜋)𝑝(𝑜∣𝑠, 𝜋). The joint includes
a policy variable.
(4)
𝐹= ∑𝑠𝑞(𝑠) log[𝑞(𝑠)/𝑝(𝑜, 𝑠)]. Figure 3 scores
alternative beliefs with this functional.
(5)
𝐹= 𝐷KL(𝑞(𝑠)‖𝑝(𝑠∣𝑜)) −log 𝑝(𝑜). The variational
bound is tight at the exact posterior.
(6)
𝐷KL(𝑞‖𝑝) = ∑𝑥𝑞𝑥log(𝑞𝑥/𝑝𝑥). Zero-weight terms
contribute zero.
42

## Page 44

Paper equation
Equivalent form and interpretation
(7)
For 𝑧= (𝑠, 𝜋), −log 𝑝(𝑜) = −log⟨𝑝(𝑜, 𝑧)/𝑞(𝑧)⟩𝑞when
𝑞is positive on every entry with 𝑝(𝑜, 𝑧) > 0. Cancel 𝑞
inside the sum over its support.
(8)
𝐷KL(𝑞‖𝑝) = −⟨log[𝑝(𝑥)/𝑞(𝑥)]⟩𝑞by the reciprocal
identity.
(9)
Jensen gives
−log⟨𝑝(𝑜, 𝑧)/𝑞(𝑧)⟩𝑞≤−⟨log[𝑝(𝑜, 𝑧)/𝑞(𝑧)]⟩𝑞= 𝐹.
Negative log is convex.
(10)
𝐹𝜋= ⟨log[𝑞(𝑠∣𝜋)/𝑝(𝑜, 𝑠∣𝜋)]⟩𝑞𝜋. Factor the joint into
prior and likelihood to obtain complexity minus
accuracy.
(11)
Factor the same joint into posterior and evidence to
obtain 𝐹𝜋= 𝐷KL(𝑞𝜋(𝑠)‖𝑝(𝑠∣𝑜, 𝜋)) −log 𝑝(𝑜∣𝜋).
(12)
𝐺𝜋= ⟨log 𝑞𝜋(𝑠) −log 𝑝(𝑜, 𝑠∣𝜋)⟩𝑞𝜋(𝑜,𝑠). The later
decomposition replaces the outcome-evidence term
by preferences and approximates the state posterior
inside the log with its predictive counterpart.
(13)
𝐺𝜋= 𝐷KL(𝑞𝜋(𝑜)‖𝑃𝐶(𝑜)) + ⟨𝐻[𝑝(𝑜∣𝑠)]⟩𝑞𝜋(𝑠) at one
epoch, for the preference-based objective with a fixed
likelihood and 𝑞𝜋(𝑜, 𝑠) = 𝑝(𝑜∣𝑠)𝑞𝜋(𝑠).
(14)
Multiply policy probability and the initial-state prior
by each likelihood and each controlled transition.
The model chapter gives the multi-modality product.
(15)
The displayed product with 𝑞(𝜋) is the joint
𝑞(𝑠1∶𝑇, 𝜋). For the conditional posterior on the left of
the source equation use 𝑞(𝑠1∶𝑇∣𝜋) = ∏𝜏𝑞(𝑠𝜏∣𝜋),
with dependence on observations implicit.
C.2. Time and decision updates
For one policy, use 𝑠𝜏for its current belief vector at epoch 𝜏. Let 𝑓𝜏= 𝐵𝜋,𝜏−1𝑠𝜏−1, 𝑏𝜏= 𝐵⊤𝜋,𝜏𝑠𝜏+1, 𝑏†𝜏=
𝐵†𝜋,𝜏𝑠𝜏+1, and 𝐿𝜏= 𝐴⊤𝑜𝜏. Replace 𝑓1 with 𝐷at the first state. Log likelihood contributions add across observed
modalities.
Table 9: Source equations (16)–(28) for temporal and decision updates.
Paper equation
Equivalent form and interpretation
(16)
The printed matrix form combines
log 𝑓𝜏+ log 𝑏𝜏+ log 𝐿𝜏under softmax. The
expected-log message derivation averages log factors,
which can differ from logs of averages. Compare
both HMM variants.
(17)
Observed log evidence under a policy is
log ∑𝑠𝑝(𝑜𝜏, 𝑠∣𝜋). Exact HMM evidence is a
small-state reference.
(18)
For future observations take ⟨log ∑𝑠𝑝(𝑜>𝑡, 𝑠∣𝜋)⟩𝑞𝜋.
Marginalize the hidden states before taking the log.
(19)
The state-conditioned cost 𝐹𝜋approximates negative
observed log evidence. Equation (11) gives the gap.
43

## Page 45

Paper equation
Equivalent form and interpretation
(20)
The paper motivates 𝐺through negative expected
future log evidence. The implemented prospective
score incorporates preferences and information gain
as in Eq. (13).
(21)
Multiply the prior, retrospective and prospective
messages. The source assigns 𝐹and 𝐺to the log
messages. In Eq. (22)’s cost convention these
messages are proportional to exp(−𝐹) and exp(−𝐺).
(22)
At unit expected-free-energy precision,
𝜋= 𝜎(log 𝐸−𝐹−𝐺). The decision traces weight 𝐺
by the declared 𝛾.
(23)
Marginal-message target
𝜎(1
2[log 𝑓𝜏+ log 𝑏†𝜏] + log 𝐿𝜏). The dagger is the
column-normalized transpose. Only the transition
terms carry a factor of one half.
(24)
Subtract current log 𝑠𝜋,𝜏from the score inside
softmax in Eq. (23). The prediction-error trace also
gives the supplementary script’s backward softmax
convention.
(25)
Add the prediction error to 𝑣𝜋,𝜏for a unit step. The
numerical solver uses a scaled, centered error. The
centering cancels during normalization.
(26)
𝑠𝜋,𝜏= 𝜎(𝑣𝜋,𝜏). A common additive shift leaves the
normalized activities unchanged.
(27)
Let 𝑥= 𝐴𝑠𝜋,𝜏and H𝑗= −∑𝑖𝐴𝑖𝑗log 𝐴𝑖𝑗. The
prospective signal is 𝑥⊤(log 𝑥−log 𝑃𝐶) + H⊤𝑠𝜋,𝜏.
Expanding H gives the matrix expression.
(28)
𝑝(𝑢∣𝛼) = 𝜎𝑢(𝛼log 𝑚𝑢), where 𝑚𝑢is the mass of
policies prescribing 𝑢at the current decision. See
eq. 9 for the equivalent normalized powers.
The explore–exploit simulations evaluate a finite policy list using separate state marginals for each policy across
the trial. The HMM scenarios expose the same distinction between represented epoch and observation time
in small examples. The fitting chapter records its replay and evidence conventions. Neural visualizations use
declared projections and simulated channels.
C.3. Learning and parameter information
Table 10: Source equations (29)–(40) for learning and novelty.
Paper equation
Equivalent form and interpretation
(29)
The Dirichlet log density is
log Γ(∑𝑖𝑎𝑖) −∑𝑖log Γ(𝑎𝑖) + ∑𝑖(𝑎𝑖−1) log 𝜃𝑖. The
source writes 𝛼𝑖for these concentrations. Here 𝑎𝑖
distinguishes them from action precision.
(30)
For one-hot 𝑥, ∏𝑖𝜃𝑥𝑖
𝑖= 𝜃𝑗for observed class 𝑗. The
one-hot factorials are all one.
(31)
Adding the exponent from Eq. (30) to the prior
exponent yields 𝜃∣𝑥, 𝑎∼Dir(𝑎+ 𝑥).
44

## Page 46

Paper equation
Equivalent form and interpretation
(32)
A distribution over the initial-state vector 𝐷is Dir(𝑑).
The published article numbers this display (32). The
author manuscript in PubMed Central labels it (31) a
second time.
(33)
The two-context task uses two components of the
concentration vector 𝑑. Normalizing them gives the
categorical mean 𝐷. The published article numbers
this display (33). The author manuscript labels it
(32) and prints no (33). These rows follow the
published numbering.
(34)
𝑑next = 𝜔𝑑+ 𝜂𝑠1 on the supported entries. The stable
and reversal scenarios trace concentrations across
trials.
(35)
Assign a Dirichlet density to column 𝐴⋅𝑗using 𝑎⋅𝑗.
(36)
With three outcomes and two states the count array 𝑎
has three rows and two columns. Its normalized
columns give the likelihood mean.
(37)
𝑎next = 𝜔𝑎+ 𝜂∑𝜏𝑜𝜏𝑠⊤𝜏. The outer product allocates
expected evidence to an outcome row.
(38)
Subtract ⟨𝐷KL(𝑞(𝐴∣𝑜, 𝑠)‖𝑞(𝐴))⟩𝑞𝜋(𝑜,𝑠) from risk plus
ambiguity. This is expected information about the
likelihood parameters.
(39)
The additional matrix term subtracted from 𝐺is
(𝐴𝑠𝜋,𝜏)⊤𝑊𝑠𝜋,𝜏, summed over predicted times.
(40)
For supported entries, 𝑊𝑖𝑗= 1
2(1/𝑎𝑖𝑗−1/ ∑𝑘𝑎𝑘𝑗).
Multiplying 𝑎by ten keeps 𝐴fixed and divides 𝑊by
ten. See the novelty trace.
C.4. Source Table 2 update rows
Table 11: Crosswalk for source Table 2.
Source row
Recipe
Initial state
Use 𝐷for the forward message in Eq. (23). Subtract
current log belief for Eq. (24), or directly normalize
the target in the hand exercises.
Later states
Use both transitions in Eq. (23) at an interior time.
At the terminal boundary the hand calculation omits
the backward term and keeps the forward half
weight. The publication-era script uses full forward
weight there.
Policy prior and posterior
Use 𝜋0 = 𝜎(log 𝐸−𝛾𝐺) and 𝜋= 𝜎(log 𝐸−𝐹−𝛾𝐺).
Marginalize policies before applying action precision.
Expected free energy
Sum Eq. (27) over the forecast horizon. Risk plus
ambiguity is the equivalent fixed-likelihood form.
Marginal free energy
The single-factor Table 2 form uses
𝐹𝜋= ∑𝜏𝑠⊤𝜋,𝜏(log 𝑠𝜋,𝜏−ℓ𝜋,𝜏), with ℓ𝜋,𝜏from eq. 6.
The multi-factor script applies its own boundary
weights and likelihood-counting correction.
45

## Page 47

Source row
Recipe
Expected-free-energy precision
A shape-one Gamma with rate 𝛽has mean 𝛾= 1/𝛽.
Iterate 𝑔= (𝜋−𝜋0)⊤(−𝐺) and
𝛽←𝛽−(𝛽−𝛽0 + 𝑔)/𝜓. Recompute 𝛾and compare
signs in the precision trace.
Appendix D. Crosswalk to source Appendix A
The three weather tables put the elementary identities into numbers. The identities below follow the source’s
Appendix A, including its examples of the gamma recurrence [Smith et al., 2022, pp. 53–57].
Table 12: Source Appendix A equations.
Paper equation
Equivalent form
(A.1)
𝑝(𝑎) = 𝑝(𝑎, 𝑏) + 𝑝(𝑎, ¬𝑏) by summing over
alternatives.
(A.2)
𝑝(𝑎∣𝑏)𝑝(𝑏) = 𝑝(𝑎, 𝑏) = 𝑝(𝑏∣𝑎)𝑝(𝑎) by factoring the
joint both ways.
(A.3)
𝑝(𝑏∣𝑎) = 𝑝(𝑎, 𝑏)/𝑝(𝑎) if 𝑝(𝑎) > 0.
(A.4)
Insert the first factorization of Eq. (A.2) into Eq.
(A.3) to obtain Bayes’ rule.
(A.5)
Conditioning the sum rule on 𝑐gives
𝑝(𝑎∣𝑐) = 𝑝(𝑎, 𝑏∣𝑐) + 𝑝(𝑎, ¬𝑏∣𝑐).
(A.6)
The conditional joint is 𝑝(𝑎, 𝑏∣𝑐) = 𝑝(𝑎∣𝑏, 𝑐)𝑝(𝑏∣𝑐).
(A.7)
log 𝑝(𝑎, 𝑏) = log 𝑝(𝑏∣𝑎) + log 𝑝(𝑎).
(A.8)
Rearranging Eq. (A.7) recovers the log conditional.
(A.9)
Expand 𝐷KL(𝑞(𝑠)‖𝑝(𝑠∣𝑜)) using Eq. (6).
(A.10)
Substitute the normalized joint 𝑝(𝑜, 𝑠)/𝑝(𝑜) for 𝑝(𝑠∣𝑜).
At each state the ratio becomes 𝑞(𝑠)𝑝(𝑜)/𝑝(𝑜, 𝑠).
(A.11)
Pull the common log 𝑝(𝑜) term out of the sum in Eq.
(A.10), giving 𝐷KL = 𝐹+ log 𝑝(𝑜).
(A.12)
Expand Eq. (12), replace the outcome term by 𝑃𝐶,
and use Bayes’ rule for the predictive posterior. The
six steps are below.
(A.13)
Group the predictive joint sum from Eq. (A.12) first
by 𝑜and then by 𝑠. The first grouping gives outcome
risk and the second gives expected likelihood
entropy.
(A.14)
Add uncertain likelihood parameters 𝐴inside both
terms of Eq. (12). Factoring 𝑞(𝑠, 𝐴∣𝜋) ≈𝑞(𝑠∣𝜋)𝑞(𝐴)
yields the parameter information in Eq. (38).
(A.15)
𝜎𝑖(𝛾𝑥) = exp(𝛾𝑥𝑖)/ ∑𝑗exp(𝛾𝑥𝑗). Subtract the largest
scaled input before exponentiating.
(A.16)
The gamma function is Γ(𝑧) = ∫
∞
0 𝑥𝑧−1𝑒−𝑥𝑑𝑥for
positive real 𝑧.
(A.17)
For positive integers 𝑛, the integral satisfies
Γ(𝑛) = (𝑛−1)!.
(A.18)
Integrating Γ(𝑧+ 1) by parts gives
[−𝑥𝑧𝑒−𝑥]∞
0 + 𝑧∫
∞
0 𝑥𝑧−1𝑒−𝑥𝑑𝑥.
46

## Page 48

Paper equation
Equivalent form
(A.19)
At positive 𝑧both boundary terms in Eq. (A.18)
vanish. Therefore Γ(𝑧+ 1) = 𝑧Γ(𝑧).
(A.20)
Γ(3) = 2Γ(2) = 2!. The next two lines apply the
recurrence to get Γ(4) = 3! and Γ(5) = 4!.
D.1. Parent-qualified line labels
The source reuses L2–L6 under several equations. These labels refer to the derivation of A.12. Let 𝑄= 𝑞𝜋(𝑜, 𝑠),
𝑄𝑠= 𝑞𝜋(𝑠) and 𝑄𝑠∣𝑜= 𝑞𝜋(𝑠∣𝑜).
Table 13: Parent-qualified derivation steps for source equation (A.12).
Line
Operation
A.12/L1
Start from 𝐺= ⟨log 𝑄𝑠−log 𝑝(𝑜, 𝑠∣𝜋)⟩𝑄.
A.12/L2
Write the joint inside the second logarithm as
𝑝(𝑠∣𝑜, 𝜋)𝑝(𝑜∣𝜋) and split the expectation.
A.12/L3
Use the predictive-posterior approximation and
replace the outcome term by ⟨log 𝑃𝐶⟩𝑄(𝑜).
A.12/L4
Rewrite the state term as −⟨log 𝑄𝑠∣𝑜−log 𝑄𝑠⟩𝑄. This
subtracts information gained about the state.
A.12/L5
Apply Bayes’ rule inside the ratio to obtain
⟨log 𝑄(𝑜) −log 𝑄(𝑜∣𝑠)⟩𝑄.
A.12/L6
Combine the first log with the preference term to get
risk and collect the second log as expected likelihood
entropy.
The shorter line chains use the same operations. In Eq. (10)/L2–L4 expand the log ratio, factor the joint, then
identify complexity and accuracy. In Eq. (11)/L2 separate the evidence before identifying the posterior KL.
In Eq. (14)/L2 condition the trajectory on the policy and in L3 replace each categorical factor with its one-
hot matrix contraction. In A.10/L2–L3 move the evidence into the numerator and take it outside the sum.
In A.13/L2–L6 combine log ratios, factor the predictive joint, interchange sums, and recognize the KL and
expected entropy. In A.14/L2–L6 split the joint into outcome, state, and parameter terms, substitute predictive
posteriors, then separate preference value from state and parameter information.
A.17/L2–L4 evaluates the shifted factorial at 𝑛= 2, 3, 4. A.18/L2 writes out the limits at zero and infinity.
A.19/L2 identifies the remaining integral as Γ(𝑧). A.20/L2–L3 applies the resulting recurrence to Γ(4) and
Γ(5).
Appendix E. Source-to-companion concordance
The source column uses the figure, table, equation, and printed page numbers of Smith, Friston, and Whyte
[Smith et al., 2022]. Figure, equation, and table links in the right column use the companion’s numbering. The
illustrations were drawn for this resource. Open the coverage ledger for an entry’s validation category and
scenario IDs, then use Appendix F to look up the quantities with matched numerical checks.
E.1. From model to inference
Start with the authored GNN to check tensor axes and relationships. The compiled JSON includes the graph
and POMDP views and the hash of that source. A per-run record, such as the reversal scenario record, gives
47

## Page 49

the seed, inference mode, model checksums, and trace record count. That record links the model to the com-
putation behind the figure.
Table 14: Article formalisms with their GNN inputs, executable traces, and companion equations.
Source
Runnable representation and points of comparison
§1.1, Fig. 1, p. 4
Shaded-disc GNN specification and compiled view. Shape-from-shading work
motivates the figure [Ramachandran, 1988]. The tutorial supplies illustrative
probabilities. Its prior for concavity is 0.45, with likelihood 0.90 for concavity and 0.10
for convexity. Equation eq. 1 yields evidence 0.46 and a concave posterior of about
0.8804.
§1, Fig. 3, p. 5
Variational-free-energy GNN inputs and compiled view. The source uses equally
weighted priors and observation likelihoods 0.8, 0.2. Evidence is 0.5 and the exact
posterior is (0.8, 0.2). Compare eq. 2 and eq. 3.
§2.1–2.2, Eq. (14),
Table 1
Explore–exploit GNN specification and compiled view. Three likelihood tensors map
the two state factors to cue, payoff, and location. Transitions encode constant
within-trial context and controlled location. Compare eq. 5 and tbl. 3.
§2.3 and Table 2
Dynamic-perception GNN specification and compiled view. Exact inference
marginalizes the chain. Marginal and variational message passing differ in
log/expectation order. See eq. 6 and the source-update crosswalk.
§2.4, Eqs. (23)–(27)
Three-epoch prediction-error GNN specification and compiled view. The paper’s
column-normalized transpose and the script’s softmax transpose give different
backward messages for the same transition. The prediction-error trace reports both.
§3.2, pp. 29, 31, Table
2
Five-policy hint-precision inputs and compiled view. Published 𝐸, 𝐹, 𝐺values define
an independent numerical trace. The first update gives approximately 𝜋2 = 0.9523,
𝐺error = 0.3567, 𝛽= 0.8216, and 𝛾= 1.2171.
§3.2, Table 3, p. 30
The output crosswalk pairs each field of the source solver’s output with the quantity
it holds and the matching field of the explore–exploit trace, and notes where the sign
conventions differ.
Fig. 9, p. 32
Precision-alignment GNN inputs and compiled view. The precision trace preserves
the two printed policy examples and the signs of the precision change. The author
script defaults to the separate five-policy hint case.
§4, Eqs. (29)–(40)
Dirichlet-novelty GNN specification and compiled view. The novelty trace multiplies
concentration by ten at fixed likelihood means. eq. 12 uses publication-era retention.
§6.1–6.2
Tone GNN specification and compiled tone. Sequence GNN specification and
compiled sequence. The lower level distinguishes high from low. The upper level
models sequence, phase, and report. See eq. 14.
§7, pp. 47–52
Inversion replays the explore–exploit model over many trials. eq. 16 scores recorded
actions under each replayed history. The synthetic behavioral observations and
fitting summaries let you compare both fitted models on the same histories.
Appendix A, Fig. A.1
and Tables A.1–A.3
Weather GNN specification, compiled view, and arithmetic trace. The joint follows
from the prior and likelihood, and each posterior normalizes a row of the joint table.
Appendix B,
pp. 57–59
The static example, static exercise, and dynamic example expose the printed inputs.
The identity-transition exercise uses the dynamic-perception specification. The
worked solutions distinguish observation time from state time.
E.2. Perception, graphical models, and policy selection
48

## Page 50

Table 15: Source perception and single-trial figures with the companion displays and their evidence records.
Source figure
Panel grammar and companion evidence
1, p. 4
Disc shading is the observation. The numerical panel separates prior, likelihood, and
posterior. See fig. 1 and the Bayes trace.
2, p. 5
A process/model diagram separates observation and action directions. This is a
structural illustration. See fig. 2.
3, p. 5
An exact inversion and approximate-belief score share the same inputs. The score
curve puts the first-state probability on the horizontal axis and variational free energy
in nats on the vertical axis. See fig. 3 and the score trace.
4, p. 12
The five legal paths include staying, obtaining a hint before playing either machine,
and directly choosing a machine before returning to start. Match the paths in fig. 4 to
the five columns of the task model’s policy array.
5 A–D, p. 14
Arrows express dependencies in static perception, policy-conditioned dynamics,
dynamic perception, and flexible policy selection. Compare the static calculation,
dynamic updates, and habitual weights with fig. 5.
6, p. 16
The factorized joint, state update, and normal factor graph are shown together. Factor
boxes contribute likelihood, prior, or transition information. Wires represent shared
variables. See fig. 6 and eq. 6.
7, p. 17
The factor graph connects evidence already observed and anticipated outcomes to
the policy update. Their costs use the positive convention in eq. 8. See fig. 7.
8 A–C, p. 29
Both paths condition on the source choices and observations. Compare action_prob
abilities and observed_modalities in the hint-first and direct-choice traces. The
initial state updates precede the first action. Simulated belief activity yields the firing,
local-change, and spectral displays in fig. 8. A separately seeded raster illustrates unit
activity. The companion keeps the source’s panel types and arranges them for one
portrait page, with the two histories side by side and the neural readouts in a row
beneath them.
9, p. 32
The two columns compare agreement and disagreement of policy evidence with
expected free energy. Vector directions summarize a dot product. Curves show
precision and its change over update iterations. See fig. 9 and the precision trace.
49

## Page 51

E.3. Learning, auditory inference, and behavioral fitting
Table 16: Source learning, hierarchy, fitting, and probability figures with the companion comparisons.
Source figure
Panel grammar and companion evidence
10 left/right, p. 36
The preference settings 𝑅𝑆= 3 and 𝑅𝑆= 4 share a fixed better machine and use
newly seeded histories. To check fig. 10, compare actions, realized payoffs, and priors
across trials in the lower and higher preference summaries.
11 left/right, p. 37
The better machine switches after trial four. To check fig. 11, align the lower and
higher preference histories by trial and compare p_left_prior and hint.
12, p. 38
Update equations are shown beside a proposed routing of predicted states,
prediction errors, and policy weighting. Edges are conceptual message routes. See
fig. 12 and the state prediction-error trace.
13, p. 41
Higher and lower levels appear alongside a neural illustration and stimulus schedule.
Read position within sequence horizontally and training trial vertically. See fig. 13
and the auditory sequence model.
14, p. 42
Compare both deviance conditions before and after exposure. The four cases share
one page and one probability scale. State panels index phase, sequence, and report
across six epochs. Darker probabilities and realized markers have distinct meanings.
See fig. 14, global-standard trace, and global-deviant trace.
15, p. 43
Waveforms and unit activity compare two levels, two conditions, and trials 1 and 10.
Inspect the global-standard projection and global-deviant projection beside fig. 15
and eq. 15.
16, p. 44
In fig. 16, the tone-level contrast subtracts the local deviant from the local standard.
The sequence-level contrast subtracts the global deviant from the global standard.
Both align to the fourth tone after matched training.
17, p. 48
The single-participant inversion and recovery cohorts follow separate source
branches. fig. 17 links the Newton path, covariance, recovery, and group effects. The
native results identify the seed and averaging mode, and the matched comparison
reports errors for both modes.
A.1, p. 53
The joint uses the full sample space. Conditioning changes the reference region to one
event. The exact masses come from the weather tables. See fig. 18, tbl. 5, and tbl. 6.
E.4. Companion-script revisions and interpretation
• The publication-era main script shuffles its random seed. Its Sim settings 1–5 select the single trial, learn-
ing, reversal, one-participant inversion, and recovery/group examples. It assigns full retention to 𝜔= 1.
The 2024 update adds a concentration floor and changes the interpretation of its forgetting parameter.
The companion uses publication-era retention and the archived reference draw tape for the matched
seed. Publication-era main guide ⋅Later companion version
• The state traces keep method, log convention, epoch, and update index separate. The precision demon-
stration traces both signs of the update under stated score vectors. State messages ⋅Prediction error ⋅
Precision updates ⋅Parameter novelty
• The tutorial’s prose lists local deviation for both modeled conditions on p. 40. Figure 13 and the pinned
driver distinguish them. After nine high–high–high–low sequences, the tenth trial either repeats that
sequence (local deviation and global standard) or presents all high tones (local standard and global
deviation). The companion follows those schedules [Smith et al., 2022, pp. 40–41]. Pinned trial schedules
• The auditory figures implement hierarchical marginal message passing with the field precedence in the
pinned driver and solver. The intended-profile traces preserve the article’s softened upper likelihood and
linked lower prior as a documented alternative. Equation eq. 15 uses the source ERP alignment and filter.
The parity appendix compares the native variational trajectories and waveform amplitudes to the author
solver executed in Octave. Hierarchical driver ⋅Source ERP routine
50

## Page 52

• Figure 17 follows the source’s variational fits, separate evidence columns for the two recovery cohorts,
and group analysis of the six three-parameter posteriors. The source aligns the evidence columns by
generating-grid position. The paired teaching scenario fits both candidates on the same observed choices
so each row supports a within-history model comparison [Rigoux et al., 2014]. The Newton trajectory and
group intervals use transformed coordinates. The natural-scale panel reports transformed-back point
estimates and generating values. Parameter estimation script ⋅Source model comparison ⋅Source group
design and reduction
Appendix F. Numerical parity with the source solver
For this guide, the authors’ solver was rerun with the model inputs from the publication-era companion scripts,
the pinned SPM12 r7771 helpers, and GNU Octave 8.4.0 on Linux ARM64 [Smith et al., 2021]. The original
driver shuffles its random seed. The comparisons here use recorded reference runs at seed 20220204 and, for
an independent replay of the dynamics, at seed 7, with the same uniform draws provided to the native GNN
sampler. The comparison report identifies the source files, tolerances, scalar counts, and maximum errors. The
reproduction notes describe how to run the same test with the original solver.
Table 17: Controlled comparisons against the publication-era SPM solver. Exact discrete checks include the
sampled actions, states and observations. Continuous checks use the tolerances in the report.
Check
Matched inputs
Result
Flat explore, learning, reversal
6 cases, 126 trials
All discrete values exact.
Maximum continuous error
5.9e-14.
Hierarchical auditory
3 cases, 30 trials
Discrete values exact. Centered
upper score error 7.2e-07. ERP
sample error 2.7e-14.
Observed-action likelihood
8 conditioned or outcome-only
replays
Maximum log-likelihood error
1.9e-14.
Variational Newton inversion
Two- and three-parameter fits on
the same eight trials
Maximum evidence error 1.8e-09.
Two-model random-effects
comparison
One matrix of log evidences for six
participants
Maximum error 1.7e-15.
Deterministic companion
examples
17 checked fields
Maximum error 5.1e-15.
Full group empirical Bayes
Six individual posteriors and one
design
Maximum tested numerical error
1.9e-07.
Automated group reduction
Exhaustive and greedy searches
Search decisions exact. Maximum
evidence error 1e-10.
Stochastic group averaging
6,000 draws over two Octave seeds
Sampled models exact. Maximum
coeﬀicient draw error 3.2e-13.
Independent dynamics replay
156 trials at seed 7
Discrete values exact. Continuous
outputs within the same
tolerances.
Figure 17 generation and inversion
26 fits, 832 generated trials
Exact generated histories.
Maximum fit evidence difference
1.1e-07.
Figure 17 stabilized GNN
averaging
2 group fits, 2,000 draws
Exact model selections against
factorized Octave replay.
Maximum coeﬀicient draw
difference 1.2e-07.
51

## Page 53

Check
Matched inputs
Result
Figure 17 literal SPM averaging
Same group fits, 2,000 draws
Exact model selections against
stock Octave. Maximum
coeﬀicient draw difference 1.2e-07.
Small constants keep logarithms finite, and each one is declared rather than hidden in code. The flat and hi-
erarchical solvers add the log_epsilon value from each model’s parameters, 10−16, before taking a logarithm.
General log helpers floor probabilities at 𝑒−16, which is also the threshold below which the expected-free-energy
calculation ignores a state. The appendix hand calculations add hand_calc_log_epsilon, 0.01, as the compan-
ion script does. The companion’s own message-passing offset is kept separately as ScriptMMPLogEpsilon. The
two-policy cost example adds 𝑒−16 inside the logarithm of the preferences, set by LogPreferenceOffset in
its model. The auditory models declare log_floor, −4, the logarithm of the smallest likelihood entry in the
softened profile.
For the flat task, the policy window, joint outcome information, zero-offset convention and convergence order
affect the iteration traces even when the most likely action agrees. For the auditory task, carrying lower-level
learning across trials affects the response to the fourth tone. We compare the upper expected free-energy scores
both as stored and after subtracting a common active-policy baseline. An offset near 108 can occur with the
source’s reciprocal concentration weighting. The centered comparison directly tests the contrast used in policy
selection.
In the fitting fixture, both references use the same eight observed trials and four sets of model parameters.
The source fitter samples internal actions and scores the recorded ones, while the conditioned replay supplies
the recorded actions to the solver. The action likelihood agrees here because both forms use the same fixed
observations. The native SPM Newton profile also matches the individual estimates, covariances and evidence
on this history.
The controlled Gaussian fixtures verify full PEB, explicit reductions, automatic search and stochastic averag-
ing. The separate Figure 17 comparison starts a step earlier. It generates the demo and both recovery cohorts,
re-estimates every participant, then runs model comparison and group analysis with the estimated posteri-
ors. Both workflows replay the model-selection uniforms and Gaussian innovations from Octave. Aligning
the innovation coordinates accommodates eigenvector signs and rotations across numerical libraries without
supplying the native posterior estimates.
Figure 17 uses root seeds 20220204 and 7. Each participant in the recovery cohorts has a reproducible substream
for generation, inversion and post-fit replay. A separate seeded stream supplies ages and group averaging
draws. The article describes a newly sampled demonstration, and the published driver shuffles its seed. These
results reproduce the workflow with archived draws.
At seed 20220204, all 1,000 model choices coincide across modes. At seed 7, two uniforms land between the two
versions of the cumulative evidence threshold. Literal SPM selects candidate 8 at draw 84 and candidate 5 at
draw 759. Stabilized GNN selects candidates 9 and 6 at the same draws. Indices start at one. The retained model
lists agree throughout. The literal result imports the stock relative evidence for those models and computes
the categorical choices and Gaussian samples from the recorded innovations and native reduced posteriors.
Appendix G. Software and reproducibility
Use this supplement to run the models, repeat the labs, or rebuild the manuscript. The reading guide gives
the lesson sequence. The download index links the vector figures, models, traces, tables, and reference com-
parisons for readers using the extracted bundle.
52

## Page 54

G.1. Set up the checkout and run a module
The commands run in a source checkout. Links to traces, summaries, and models open the copies archived
in the extracted bundle, which serve as the baselines. Install uv and use the source revision recorded in the
edition’s artifacts.json. Run the commands from the root of the source checkout. uv installation
uv python install 3.14
uv sync --locked
uv run --locked step-by-step validate
uv run --locked step-by-step lesson
uv run --locked step-by-step lesson foundations --output output/foundations
The last command runs the first module and writes output/foundations/summaries/perception.csv along-
side its traces and GNN snapshots. Use the module registry to find other module IDs. The explore–exploit
module runs both reported choices and the five-policy precision example.
uv run --locked step-by-step lesson explore-exploit \
--output output/explore-exploit-lesson
uv run --locked step-by-step list
Each run requires an output path that does not exist yet. An edited model keeps the variable names, array
shapes, and category order of the model it replaces. gnn validate --strict checks the required sections,
the variable and connection syntax, and declared array shapes. It does not test probabilities. The run repeats
those checks and then tests the normalization of every likelihood, transition, and prior, the shapes its scenario
expects, and the observation indices. A normalization error names the line of the model that caused it. A
model override saves the edited source in models/ and the parser’s graph and input arrays in compiled-model
s/. The scenario record in scenarios/ links them to the seed and output. Use a CSV summary to find a trial or
participant, then inspect its detailed records in the JSONL trace. Keep the extracted bundle’s directory layout
so links from HTML resolve.
G.2. Run the six GNN labs
Make each change described in the linked lab to a working copy. The baseline sources and archived traces are
linked beside the questions and answers in the chapters.
Lab 1. Condition on another observation
The perception lab first reads an extracted model and then changes the observed category.
mkdir -p output/gnn-labs
cp models/perception.md output/gnn-labs/disc.md
uv run --locked gnn validate --strict output/gnn-labs/disc.md
uv run --locked gnn extract --strict output/gnn-labs/disc.md \
> output/gnn-labs/disc.json
After editing ObservedOutcomes in the copy, run the unedited scenario and the edited model, then compare
the two runs.
uv run --locked step-by-step run --scenario perception \
--output output/gnn-labs/disc-baseline
uv run --locked step-by-step run --scenario perception \
--model output/gnn-labs/disc.md --output output/gnn-labs/disc-run
uv run --locked step-by-step compare \
output/gnn-labs/disc-baseline output/gnn-labs/disc-run
compare takes the baseline directory first. It prints the model lines you edited, each summary cell that moved
with its old and new value, and the names of the trace fields that differ in each record. Differences at the level
53

## Page 55

of floating-point rounding are left out. Add --field NAME to print both values of a trace field, and --all when
the list is cut short. The same command closes every lab below. Check the report against summaries/percept
ion.csv inside disc-run.
Lab 2. Change the transition
Prepare a copy for the message-passing lab.
mkdir -p output/gnn-labs
cp models/message_passing.md output/gnn-labs/switch.md
Edit B in the copy, then validate and run it beside an unedited baseline.
uv run --locked gnn validate --strict output/gnn-labs/switch.md
uv run --locked step-by-step run --scenario hmm \
--output output/gnn-labs/switch-baseline
uv run --locked step-by-step run --scenario hmm \
--model output/gnn-labs/switch.md --output output/gnn-labs/switch-run
uv run --locked step-by-step compare \
output/gnn-labs/switch-baseline output/gnn-labs/switch-run
Find exact_smoother_state_1 in the summary section of the report. Read traces/hmm.jsonl under each run
directory for the approximate message sequence.
Lab 3. Change the prior over policies
Prepare a copy for the policy lab.
mkdir -p output/gnn-labs
cp models/explore_exploit.md output/gnn-labs/habit.md
Edit E in the copy, then validate and replay it.
uv run --locked gnn validate --strict output/gnn-labs/habit.md
uv run --locked step-by-step run --scenario explore-averse \
--output output/gnn-labs/habit-baseline
uv run --locked step-by-step run --scenario explore-averse \
--model output/gnn-labs/habit.md --output output/gnn-labs/habit-run
uv run --locked step-by-step compare \
output/gnn-labs/habit-baseline output/gnn-labs/habit-run \
--field policy_before_choice --field expected_free_energy
Read the lines for the first record of traces/explore-averse.jsonl. The report prints both policy_before_c
hoice vectors there and no expected_free_energy, because a field that did not change in a record is not listed
for it.
Lab 4. Change the starting concentration
Prepare a copy for the learning lab.
mkdir -p output/gnn-labs
cp models/explore_exploit.md output/gnn-labs/concentration.md
Edit d_context in the copy, then run the same scenario as the baseline.
uv run --locked gnn validate --strict output/gnn-labs/concentration.md
uv run --locked step-by-step run --scenario learning-rs3 \
--output output/gnn-labs/concentration-baseline
54

## Page 56

uv run --locked step-by-step run --scenario learning-rs3 \
--model output/gnn-labs/concentration.md \
--output output/gnn-labs/concentration-run
uv run --locked step-by-step compare \
output/gnn-labs/concentration-baseline output/gnn-labs/concentration-run
Read the first two rows of summaries/learning-rs3.csv in the report. Both runs use the cataloged seed, so
the two concentration settings meet the same stream of draws.
Lab 5. Change the sequence schedule
Prepare a copy of the upper model for the hierarchy lab.
mkdir -p output/gnn-labs
cp models/auditory_hierarchy.md output/gnn-labs/sequence.md
Edit ScheduleStandard in the copy. Identify the edited model as the upper level.
uv run --locked gnn validate --strict output/gnn-labs/sequence.md
uv run --locked step-by-step run --scenario auditory-standard \
--output output/gnn-labs/sequence-baseline
uv run --locked step-by-step run --scenario auditory-standard \
--model output/gnn-labs/sequence.md --model-role upper \
--output output/gnn-labs/sequence-run
uv run --locked step-by-step compare \
output/gnn-labs/sequence-baseline output/gnn-labs/sequence-run \
--field tone --field tone_evidence_upwards
The report labels each trace record with its trial and epoch. Find trial 10, epoch 4 and read its tone and tone_
evidence_upwards fields.
Lab 6. Refit one history under two hypotheses
Use the same demonstration participant in both runs of the fitting lab. The extraction below retains the CSV
header and the participant’s decisions.
uv run --locked step-by-step run --scenario fitting \
--output output/gnn-labs/fitting-data
awk -F, 'NR == 1 || $1 == "demo"' \
output/gnn-labs/fitting-data/data/synthetic-behavior.csv \
> output/gnn-labs/demo.csv
uv run --locked step-by-step fit --data output/gnn-labs/demo.csv \
--output output/gnn-labs/fixed-learning
uv run --locked step-by-step fit --data output/gnn-labs/demo.csv \
--estimate-eta --output output/gnn-labs/fitted-learning
uv run --locked step-by-step compare \
output/gnn-labs/fixed-learning output/gnn-labs/fitted-learning
Given two fit directories, compare lists each participant’s estimates from both fits. It adds the log likelihood,
the log evidence and the evidence difference when the two history_sha256 fingerprints match, which shows
that both fits scored the same choices. Add --strict to fit to make a fit that stops before converging an er-
ror. The two fits.json files hold the full results. fitted_parameters names the coordinates of position,
covariance and interval in order, and fixed_parameters names the ones held at their prior value. The
fitted results also include history_sha256, position, covariance, estimates, interval, log_likelihood,
55

## Page 57

log_evidence, converged, regularized, trajectory, inference_mode, and optimizer. estimates uses natu-
ral units. position and covariance use the fitting coordinates, which are the logarithms of alpha and rs and
the log odds of eta when it is estimated. interval lists the lower bounds and then the upper bounds in that
parameter order. The fitting chapter explains how to interpret them.
G.3. Run the hand exercises and capstone
For the worked exercises, reproduce the exact static update, the companion-script convention, and both
message-passing examples. The last command reproduces the two-policy cost calculation.
uv run --locked gnn validate --strict models/appendix_static_exercise.md
uv run --locked step-by-step run --scenario appendix-static-exercise \
--output output/paper-static
uv run --locked step-by-step run --scenario appendix-static-script \
--output output/paper-static-script
uv run --locked step-by-step run --scenario appendix-hmm-example \
--output output/paper-swap
uv run --locked step-by-step run --scenario appendix-hmm-exercise \
--output output/paper-identity
uv run --locked step-by-step run --scenario policy-costs \
--output output/policy-costs
Trace names follow their scenario IDs. For example, the static exercise writes output/paper-static/traces/
appendix-static-exercise.jsonl.
Reversal capstone
Copy the model and apply the concentration change from the capstone to output/capstone-explore.md.
mkdir -p output
cp models/explore_exploit.md output/capstone-explore.md
After editing, run the pair with the same seed.
uv run --locked gnn validate --strict output/capstone-explore.md
uv run --locked step-by-step run --scenario reversal --seed 20220204 \
--output output/capstone-baseline
uv run --locked step-by-step run --scenario reversal --seed 20220204 \
--model output/capstone-explore.md --output output/capstone-edited
uv run --locked step-by-step compare \
output/capstone-baseline output/capstone-edited --field action_probabilities
Door and warning-light model
For the transfer exercise, save the new GNN model as output/door.md or substitute the path you chose in both
commands. The scenario reads the prior from D, the likelihood from A, and the observed category from Ob
servedOutcomes, so keep those names. The run saves your file as models/perception_figure3.md and its
compiled graph as compiled-models/perception_figure3.json in the output directory, and labels the two
categories state 1 and state 2.
uv run --locked gnn validate --strict output/door.md
uv run --locked step-by-step run --scenario perception-figure3 \
--model output/door.md --output output/door-model
uv run --locked step-by-step lesson synthesis --output output/synthesis
uv run --locked step-by-step compare output/synthesis output/door-model
56

## Page 58

The last two commands run the module’s baselines and list what your model changed relative to the binary
model it started from.
G.4. Fit observations and replay Figure 17
One-trial example
Save the two recorded decisions from the trial transcription as output/one-trial.csv.
participant,trial,decision,action,outcome
example,1,1,hint,left
example,1,2,left,win
uv run --locked step-by-step fit --data output/one-trial.csv \
--output output/one-trial-fit
An action precedes its outcome on each row. Labels are lowercase. Use left or right for a hint outcome, loss
or win after a machine choice, and start,none for a forced return following a direct choice. Number each
participant’s trials from 1 and include one row for each decision 1 and 2.
Generate and refit the teaching cohort
uv run --locked step-by-step run --scenario fitting --output output/fit-demo
uv run --locked step-by-step fit \
--data output/fit-demo/data/synthetic-behavior.csv \
--output output/refit-two
uv run --locked step-by-step fit --estimate-eta \
--data output/fit-demo/data/synthetic-behavior.csv \
--output output/refit-three
For the source-matched individual fitting conventions add --inference-mode spm-publication --optimizer
spm-newton to the fit command.
Reproduce Figure 17
Both archived seeds support --bma-mode stable (the default) and --bma-mode literal. Stabilized averaging
computes weights from separate log determinants. Literal averaging uses the archived stock SPM relative
evidence for the weights. Both run the fits and sample the reduced coeﬀicient distributions in GNN. Each run
writes data/figure17-run.json with the first-level and group results. Find the mode and weight source in s
cenarios/figure17.json. The fitting chapter and parity appendix explain the comparisons.
uv run --locked step-by-step run --scenario figure17 --seed 20220204 \
--output output/figure17
uv run --locked step-by-step run --scenario figure17 --seed 20220204 \
--bma-mode literal --output output/figure17-literal-20220204
uv run --locked step-by-step run --scenario figure17 --seed 7 \
--output output/figure17-seed7
uv run --locked step-by-step run --scenario figure17 --seed 7 \
--bma-mode literal --output output/figure17-literal
The reference execution notes give the pinned author and SPM revisions, commands for the original numerical
routines, and comparison commands for the archived witnesses. The download index links to the native replay
inputs, raw reference runs, and comparison reports.
G.5. Build and package either manuscript edition
A scientific-only build runs the course and comparison assets without requiring the PDF toolchain.
57

## Page 59

uv run --locked pytest
uv run --locked step-by-step build --scientific-only --output output/science
The PDF and HTML editions use the pinned docxology/template renderer [Friedman, 2026b]. Install matching
Pandoc and pandoc-crossref binaries (tested with Pandoc 3.14 and pandoc-crossref 0.3.26), XeLaTeX, the TeX
Gyre OpenType and math fonts, BibTeX, and Poppler. Use an absolute path for the separate renderer checkout.
export TEMPLATE_ROOT="/absolute/path/to/prepared/template"
git init "$TEMPLATE_ROOT"
git -C "$TEMPLATE_ROOT" fetch --depth 1 https://github.com/docxology/template.git \
ea8d0d47339fdc59b9447a5331569fa91a90426b
git -C "$TEMPLATE_ROOT" checkout --detach FETCH_HEAD
uv sync --project "$TEMPLATE_ROOT" --locked --no-default-groups
uv run --locked step-by-step build --output output/tutorial
uv run --locked step-by-step build --bma-mode literal \
--output output/literal-edition
Open pdf/step-by-step-active-inference.pdf for offline reading or web/index.html for linked navigation
and MathJax equations. Use artifacts.json to check the source revision and file hashes, and render.json
to check the PDF and HTML numbering. To include the raw reference files, pass --spm-witnesses with the
extracted release’s witness directory to build. Each file must match the archived catalog hash.
uv run --locked step-by-step package --bundle output/tutorial \
--output output/step-by-step-gnn.zip
The package command requires a rendered build and checks the archived file sizes and hashes. The repository
uses no hosted CI. From a clean checkout, scripts/local_ci.sh --witnesses DIR --render runs lint, the
test suite, both reference comparisons, two scientific builds compared file by file, and both rendered editions
on the committed revision, then writes a receipt outside the checkout. It does not replay the lab commands
above. Use a distinct archive name to package the literal edition. After a release is published, download its
archive and compare the SHA-256 with the packaged file. The contributor guide, docs/contributing.md in
the checkout, describes the release steps. Verified releases
Data and trace downloads
Keep the bundle directories together when opening the HTML edition. The coverage ledger describes which
outputs use published numerical inputs, reconstructed conditions or a synthetic example.
Course files. Panel coverage ⋅Learning modules ⋅Artifact hashes ⋅Teaching behavior CSV
Comparison with SPM. Numerical report ⋅Uniform draws ⋅Reproduction notes
Figure 17. Numerical comparison ⋅Replay inputs ⋅Native results
Raw SPM witnesses. alternate-auditory ⋅alternate-flat ⋅auditory ⋅bms ⋅figure17-20220204-cohorts ⋅figure17-
20220204-demo ⋅figure17-20220204-group ⋅figure17-7-cohorts ⋅figure17-7-demo ⋅figure17-7-group ⋅fitting ⋅
flat ⋅group ⋅optimizer-2 ⋅optimizer-3 ⋅peb ⋅supplement
Scalable figures (SVG). Cover ⋅Behavior abstract ⋅Auditory abstract ⋅Fitting abstract ⋅Figure 1 ⋅Figure 2 ⋅
Figure 3 ⋅Figure 4 ⋅Figure 5 ⋅Figure 6 ⋅Figure 7 ⋅Figure 8 ⋅Figure 9 ⋅Figure 10 ⋅Figure 11 ⋅Figure 12 ⋅Figure
13 ⋅Figure 14 ⋅Figure 15 ⋅Figure 16 ⋅Figure 17 ⋅Figure 18
GNN model specifications. appendix hmm example ⋅appendix static example ⋅appendix static exercise ⋅
auditory hierarchy ⋅auditory tone ⋅dirichlet novelty ⋅explore exploit ⋅figure17 group ⋅message passing ⋅
paper hint precision ⋅paper policy costs ⋅perception ⋅perception figure3 ⋅perception figure5 ⋅policy precision
⋅rain probability ⋅three epoch prediction
58

## Page 60

GNN parser and POMDP exports. appendix hmm example ⋅appendix static example ⋅appendix static exercise
⋅auditory hierarchy ⋅auditory tone ⋅dirichlet novelty ⋅explore exploit ⋅figure17 group ⋅message passing ⋅
paper hint precision ⋅paper policy costs ⋅perception ⋅perception figure3 ⋅perception figure5 ⋅policy precision
⋅rain probability ⋅three epoch prediction
Initial-observation message passing. explore averse ⋅explore seeking ⋅learning rs3 ⋅learning ⋅reversal rs3 ⋅
reversal
Inference traces. appendix hmm example ⋅appendix hmm exercise ⋅appendix rain ⋅appendix static example ⋅
appendix static exercise ⋅appendix static script ⋅auditory control ⋅auditory deviant intended ⋅auditory deviant
⋅auditory standard intended ⋅auditory standard ⋅explore averse ⋅explore seeking ⋅figure17 ⋅fitting ⋅habitual
⋅hmm ⋅learning rs3 ⋅learning ⋅message passing script ⋅novelty ⋅perception figure3 ⋅perception figure5 ⋅
perception ⋅policy costs ⋅policy precision hint ⋅precision ⋅prediction error ⋅reversal rs3 ⋅reversal
Auditory activity projections. auditory control ⋅auditory deviant intended ⋅auditory deviant ⋅auditory stan-
dard intended ⋅auditory standard
Tables. table 01 ⋅table 02 ⋅table 03 ⋅table a1 ⋅table a2 ⋅table a3
59

## Page 61

References
Tristan A. Bekinschtein, Stanislas Dehaene, Benjamin Rohaut, François Tadel, Laurent Cohen, and Lionel Nac-
cache.
Neural signature of the conscious processing of auditory regularities.
Proceedings of the National
Academy of Sciences, 106(5):1672–1677, 2009. doi: 10.1073/pnas.0809667106. URL https://doi.org/10.1073/
pnas.0809667106.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston. Active
inference on discrete state-spaces: A synthesis. Journal of Mathematical Psychology, 99:102447, 2020. doi:
10.1016/j.jmp.2020.102447. URL https://doi.org/10.1016/j.jmp.2020.102447.
Daniel Ari Friedman.
Generalized notation notation (GNN).
Software, version 5.2.1, 2026a.
URL https:
//github.com/ActiveInferenceInstitute/Generalized_Notation_Notation/tree/c0becd6aa1bf55e5b865c2fb9
6ae121232f2c6ca.
Daniel Ari Friedman. Research project template. Pinned manuscript renderer, 2026b. URL https://github.c
om/docxology/template/tree/ea8d0d47339fdc59b9447a5331569fa91a90426b.
Karl Friston, Thomas FitzGerald, Francesco Rigoli, Philipp Schwartenbeck, and Giovanni Pezzulo.
Active
inference: A process theory.
Neural Computation, 29(1):1–49, 2017.
doi: 10.1162/neco_a_00912.
URL
https://doi.org/10.1162/neco_a_00912.
Karl J. Friston, Vladimir Litvak, Ashwini Oswal, Adeel Razi, Klaas E. Stephan, Bernadette C. M. van Wijk,
Gabriel Ziegler, and Peter Zeidman. Bayesian model reduction and empirical bayes for group (DCM) studies.
NeuroImage, 128:413–431, 2016. doi: 10.1016/j.neuroimage.2015.11.015. URL https://doi.org/10.1016/j.neur
oimage.2015.11.015.
Thomas Parr, Dimitrije Marković, Stefan J. Kiebel, and Karl J. Friston. Neuronal message passing using mean-
field, bethe, and marginal approximations. Scientific Reports, 9:1889, 2019. doi: 10.1038/s41598-018-38246-3.
URL https://doi.org/10.1038/s41598-018-38246-3.
V. S. Ramachandran. Perceiving shape from shading. Scientific American, 259(2):76–83, 1988. doi: 10.1038/scie
ntificamerican0888-76. URL https://doi.org/10.1038/scientificamerican0888-76.
Lionel Rigoux, Klaas Enno Stephan, Karl J. Friston, and Jean Daunizeau. Bayesian model selection for group
studies—revisited. NeuroImage, 84:971–985, 2014. doi: 10.1016/j.neuroimage.2013.08.065. URL https:
//doi.org/10.1016/j.neuroimage.2013.08.065.
Ryan Smith, Karl J. Friston, and Christopher J. Whyte. Active-Inference-Tutorial-Scripts. Publication-era com-
panion scripts, 2021. URL https://github.com/rssmith33/Active-Inference-Tutorial-Scripts/tree/20a3c0645
6dec925a6b2f4bcdf3b1639ed5cfafb.
Ryan Smith, Karl J. Friston, and Christopher J. Whyte. A step-by-step tutorial on active inference and its appli-
cation to empirical data. Journal of Mathematical Psychology, 107:102632, 2022. doi: 10.1016/j.jmp.2021.102632.
URL https://doi.org/10.1016/j.jmp.2021.102632.
Jakub Smékal and Daniel Ari Friedman. Generalized notation notation for active inference models. Active
Inference Journal, 2023. doi: 10.5281/zenodo.7803328. URL https://zenodo.org/records/7803328.
Robert C. Wilson and Anne G. E. Collins. Ten simple rules for the computational modeling of behavioral data.
eLife, 8:e49547, 2019. doi: 10.7554/eLife.49547. URL https://doi.org/10.7554/eLife.49547.
60

---
*Extraction method: pymupdf*
