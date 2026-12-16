# Full Text: Independent checks for generative models under changing observation laws

> Extracted from `gnn-benchmarks.pdf`

---

## Page 1

Independent checks for generative models
under changing observation laws
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247820

## Page 2

1
Copy-blind action disagreements
Figure 1: Accounting for copying changes the selected action in two cases and leaves the strong fresh option preferred
in proof repair.

## Page 3

2
Frozen action-choice penalty
Figure 2: Correcting beliefs after a copy-blind choice leaves a positive action penalty in two of the three frozen cases.
2

## Page 4

3
Frozen posterior belief penalty
Figure 3: Copy-blind beliefs add expected log loss when the copy-blind policy selects repeat.
3

## Page 5

4
Maximum combined penalty
Figure 4: The largest combined penalty across the grid reflects both the sampling decision and the ensuing beliefs.
4

## Page 6

Contents
1
Copy-blind action disagreements
1
2
Frozen action-choice penalty
2
3
Frozen posterior belief penalty
3
4
Maximum combined penalty
4
5
Abstract
6
6
Introduction
6
6.1
From replication to falsification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
7
Methods
7
7.1
Asymmetric observation and transport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Numerical and channel controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.3
Frozen decision and filter controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.4
Copy sweeps and loss attribution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
Sensitivity to fresh sampling cost . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.6
Acceptance checks
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.7
Retrospective test of the passive filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.8
Observable provenance of a repeat
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.9
Fallible provenance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.10 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8
Results
10
8.1
The sign changes when the decoder travels . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8.2
Which state does the later report identify? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8.3
How much a copy flag can be worth
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
When flag noise changes the action . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
9
Discussion
13
9.1
Failure modes in a paired replay
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9.2
Paired precision and its limits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9.3
Controls that distinguish mechanisms
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9.4
Comparing magnitudes under shared random seeds . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10 What the independent runs establish
15
11 Prospective replication and sensitivity
16
11.1 Which discrepancies matter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
11.2 Interpreting reversals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
12 Exploratory sensitivity of the comparisons
17
12.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
12.2 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
12.3 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
12.4 What a sample of ties can exclude
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13 Reproduction and interpretation
18
13.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.3 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.4 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.5 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.6 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
13.7 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
5

## Page 7

5
Abstract
A verifier with access only to recorded outcomes can detect an incorrect average while accepting a score computed
from an impossible action. We tested the boundary of such verification in twenty synthetic studies. An indepen-
dent calculation reconstructed 20,480 mechanism and stress comparisons and 10,240 paired diagnostics. Without
importing policy code it checked two prior specifications, enumerated latent paths for eighteen categorical probes
and detected deliberately altered records. In six settings the policies tied on every label, so the observed data left
the probability of winning conditional on a decisive outcome unmeasured. A separate channel experiment showed
that a reader calibrated to a provenance tag could lose more than one that ignored it after tag errors shifted. These
results distinguish what can be established by checking arithmetic, replaying actions and validating an observation
model.
6
Introduction
Imagine receiving a laboratory result twice. A flag says the second result is fresh. In the system where the flag
was designed it is usually right. In the receiving system the flag may mean something different and may go missing
selectively. The recipient must decide whether to treat two positive entries as corroboration.
We compare four readers who see identical pairs of reports. One treats the second as a new sample. One models
copying but ignores the tag. One uses the original calibration. The fourth knows how the new reporting system
works. The scientific question is whether a decision to use the original tag model survives a change in how the tag
is produced.
A repeat report may reproduce what the observer already knows. Even a genuinely fresh report may describe a state
that has since changed. These two mechanisms have different consequences. Copying can make a sampling choice
wasteful. A state transition can preserve the value of a report for current decisions while diminishing its value for
reconstructing the past. We use the same log-loss scale to distinguish these mechanisms in a set of finite models.
The Active Inference Institute’s GNN research program uses small, versioned numerical receipts to compare declared
generative models across implementations. Those receipts bind the reported metrics to the repository, case and exact
bytes of a model. An independent implementation provides a check on arithmetic, conditioning and serialization.
Shared model inputs remain a common assumption of both implementations.
The ten controls use two standard constructions. Shannon entropy measures uncertainty over finite outcomes [Shan-
non, 1948]. Lindley’s expected change in uncertainty frames how much a planned observation can teach about a
latent quantity [Lindley, 1956]. This provides a basis for comparing repeat sampling, fresh sampling and stopping
under explicit costs. The remaining controls are small cases of hidden Markov filtering, where a forward update sums
probability mass over the hidden paths consistent with the observations [Rabiner, 1989].
A copied report creates a distinction between two consequences of model misspecification. Treating the report as
a fresh observation may favor the wrong source. Once an action is chosen, the same assumption may distort the
posterior even over reports distributed identically for both forecasters. The logarithmic score is strictly proper and
its expected excess loss under the true distribution is a Kullback–Leibler divergence [Gneiting and Raftery, 2007]. We
use that identity to compare action choice and posterior quality on the same probability scale and true distribution.
We then vary the price of a fresh report together with the probability that a repeat copies the previous report. That
comparison shows how much the recommendation depends on both the observation model and the assumed cost.
The apparent choice between live and repeated evidence can change when the repeated report comes with provenance.
A flag that identifies a copy is itself independent of the hidden state in the benchmark channel, yet it can change how
the same positive report should be interpreted. In Blackwell’s comparison of experiments, the analyst can recover the
less informative channel by discarding the flag [Blackwell, 1953]. We ask whether provenance is still worth observing
when the flag has a known error rate. Independent symmetric flag corruption supplies a controlled information loss
while leaving the report and the available actions fixed. The downstream decision depends on whether the best
repeat option remains competitive with fresh sampling.
6.1
From replication to falsification
A comparison of independent simulators needs a target that survives a change of random stream. We test score
decompositions, pairing, finite-world expectations and probability updates separately. The criterion is agreement on
6

## Page 8

consequences of the specified law. A new generator should reproduce the distribution and timing constraints. A new
evaluator should agree for the same realized action and world. These are distinct tests.
7
Methods
7.1
Asymmetric observation and transport
Draw 𝑋with probability 0.4 of state one. The first report 𝐼is correct with probability 0.8. Independently, a copy
indicator 𝐶has probability 0.65 of being one. Given 𝐶= 1, set 𝐽= 𝐼. Otherwise draw 𝐽independently given 𝑋
using the same accuracy. A flag 𝑇can indicate a copy, a fresh report or a missing entry. We observe the missing
category. Its probability depends on both the state and the copy mechanism.
Environment and state
Correct flag if present
Missing on copy
Missing on fresh
Source, zero
0.88
0.25
0.08
Source, one
0.93
0.10
0.25
Shifted, zero
0.12
0.08
0.55
Shifted, one
0.30
0.62
0.09
Let 𝑒𝑥(𝑖) be report accuracy evaluated at output 𝑖, 𝑟the copy rate and ℎ𝑥𝑐(𝑡) the flag probabilities obtained from
the table. The conditional mass of an observed triple is
𝐿𝑥(𝑖, 𝑗, 𝑡) = 𝑒𝑥(𝑖) [𝑟1𝑖=𝑗ℎ𝑥1(𝑡) + (1 −𝑟)𝑒𝑥(𝑗)ℎ𝑥0(𝑡)] .
(1)
To ignore the flag, sum over all three outcomes in eq. 1. To transport the decoder, compute the posterior with
the source table regardless of the data-generating environment. The oracle uses the actual table. It knows the
environment, while the realized state and copy indicator remain hidden. The fresh-only reader replaces the bracket
by 𝑒𝑥(𝑗). Each reader returns a posterior probability 𝑞for state one. We average logarithmic loss over the true joint
law and score the same rules on independently seeded worlds.
Proposition 1 (Cost of posterior displacement). Under conditional probability 𝑝the expected quadratic loss
of a forecast 𝑞exceeds that of 𝑝by the square of their difference.
Expansion gives the identity used in Proposition 1,
𝑝(1 −𝑞)2 + (1 −𝑝)𝑞2 −𝑝(1 −𝑝) = (𝑞−𝑝)2.
(2)
Hence an observer discarding the tag can have lower conditional quadratic risk than a transported observer whenever
its estimate is closer to the true posterior. With unit false-alarm cost and a miss costing two, the decision switches to
positive above one third. At equality it stays negative. The Lean module verifies both the conditional risk comparison
and the general threshold for a nonnegative miss cost.
7.2
Numerical and channel controls
The following earlier tests hold the reporting mechanism fixed or introduce symmetric corruption. They isolate
arithmetic, price and postprocessing from the calibration shift.
7.3
Frozen decision and filter controls
In cases 01–03, the prior 𝜋(𝑠) over a binary state 𝑆already conditions on a positive report. Each sensing action 𝑎
specifies a live positive rate 𝑢𝑎𝑠and a state-independent missing rate 𝑚𝑎. For repeat, an independent copying event
with probability 𝑐𝑎reproduces the earlier positive report. Fresh uses 𝑐𝑎= 0. The normalized report channel is
𝑃(+ ∣𝑠, 𝑎) = 𝑐𝑎+ (1 −𝑐𝑎)(1 −𝑚𝑎)𝑢𝑎𝑠,
𝑃(−∣𝑠, 𝑎) = (1 −𝑐𝑎)(1 −𝑚𝑎)(1 −𝑢𝑎𝑠),
𝑃(∅∣𝑠, 𝑎) = (1 −𝑐𝑎)𝑚𝑎.
(3)
7

## Page 9

Stop yields a single uninformative outcome and has zero cost. With 𝐽𝑎(𝑠, 𝑜) = 𝜋(𝑠)𝑃(𝑜∣𝑠, 𝑎) and sampling cost 𝑘𝑎,
the benchmark evaluates
𝑁(𝑎) =
∑
𝑠,𝑜∶𝐽𝑎(𝑠,𝑜)>0
𝐽𝑎(𝑠, 𝑜) log
𝐽𝑎(𝑠, 𝑜)
𝜋(𝑠) ∑𝑡𝐽𝑎(𝑡, 𝑜) −𝑘𝑎.
(4)
The separate comparison computes information gain as 𝐻(𝑂∣𝑎) −∑𝑠𝜋(𝑠)𝐻(𝑂∣𝑆= 𝑠, 𝑎). Both calculations use
natural logarithms. The primary calculation preserves rational probability masses up to float conversion for the
weighted logarithms. Net values are in nats and use neutral outcome preferences.
For cases 04–10, the first observation is positive and the second is negative. Write 𝑒(𝑠) for the positive emission
probability and 𝑇(𝑡∣𝑠) for the transition from state 𝑠to 𝑡.
The first forward mass is 𝛼1(𝑠) = 𝜋(𝑠)𝑒(𝑠).
The
predictive mass is 𝛽2(𝑡) = ∑𝑠𝑇(𝑡∣𝑠)𝛼1(𝑠) and the second forward mass is 𝛼2(𝑡) = (1 −𝑒(𝑡))𝛽2(𝑡). The evaluator
reports 𝛼1(+)/ ∑𝑠𝛼1(𝑠), 𝛽2(+)/ ∑𝑠𝛼1(𝑠), 𝛼2(+)/ ∑𝑠𝛼2(𝑠) and ∑𝑠𝛼2(𝑠). Exact rational arithmetic handles the
four paths. The internal reference preserves undefined conditional results as null when a conditioning observation
has zero mass. The ten frozen v1 receipts have defined values throughout.
7.4
Copy sweeps and loss attribution
The sensitivity analysis fixes every parameter except the repeat copy probability and evaluates 𝑐= 𝑖/1000 for integer
𝑖= 0, … , 1000. It selects 𝑎∗(𝑐) by maximizing expected net information gain under the true channel and 𝑎0 under a
channel that sets 𝑐= 0. Exact score ties prefer stop, then repeat, then fresh.
For a predictive posterior 𝑞and chosen action 𝑎, expected log loss plus cost under the true distribution is
𝐿(𝑎, 𝑞) = 𝑘𝑎−
∑
𝑠,𝑜∶𝐽𝑎(𝑠,𝑜)>0
𝐽𝑎(𝑠, 𝑜) log 𝑞(𝑠∣𝑜, 𝑎).
(5)
The choice penalty is 𝐿(𝑎0, 𝑝) −𝐿(𝑎∗, 𝑝), where 𝑝supplies the true posterior for the respective action. The belief
penalty is 𝐿(𝑎0, 𝑞0) −𝐿(𝑎0, 𝑝), where 𝑞0 supplies the copy-blind posterior. Each term uses the true distribution
generated by the action in that term, so the belief comparison holds the action and distribution fixed. The belief
increment equals 𝔼𝑂∣𝑎0𝐷KL(𝑝(⋅∣𝑂, 𝑎0)‖𝑞0(⋅∣𝑂, 𝑎0)) [Gneiting and Raftery, 2007]. The sum is the excess expected
objective of choosing and updating with the copy-blind model.
7.5
Sensitivity to fresh sampling cost
In a separate grid we use copy probabilities 𝑖/100 for 𝑖= 0 through 100. We multiply the frozen fresh cost by 0, 1, 2
or 4 and hold the repeat cost, prior and both observation channels fixed except for repeat copying. Let 𝐼𝐹be gross
fresh information and let 𝑁𝑅(𝑐) be net repeat information at copy probability 𝑐, both measured in nats. The fresh
price ceiling is 𝐼𝐹−max(0, 𝑁𝑅(𝑐)). At that price, fresh ties its best alternative, and the existing tie rule favors stop
or repeat. A negative ceiling means that even free fresh evidence loses to repeat. We count the optimal action at
every grid point and report the ceiling separately at each model’s frozen copy probability.
7.6
Acceptance checks
The evaluator compares each observed field with the stated expected identity and each observed metric with the
independent reference at absolute tolerance 10−12. Input classes were assessed against all frozen controls and one
alteration per negative-control run. The evaluator saves the status of every case before returning an exit code. In
checkout mode it also compares byte hashes with the frozen source digest and the selected files with their committed
versions. An optional caller-supplied receipt is scored separately and bound by its raw byte digest.
7.7
Retrospective test of the passive filters
Fix the first observation at positive and denote that event by 𝐷. Let 𝑞𝑠= 𝑃(𝑆1 = 𝑠∣𝐷). To find how a later
observation 𝑦changes belief about the earlier state, first average the second emission law over transitions and then
condition backwards.
8

## Page 10

𝑏𝑠(𝑦) = ∑
𝑡
𝑇(𝑡∣𝑠)𝑃(𝑦∣𝑡),
𝑃(𝑆1 = 𝑠∣𝐷, 𝑦) =
𝑞𝑠𝑏𝑠(𝑦)
∑𝑢𝑞𝑢𝑏𝑢(𝑦).
(6)
We average over both possible second observations under 𝑃(𝑦∣𝐷), including neither a posterior nor a loss contribution
for an impossible outcome. Write 𝐼𝑗= 𝐼(𝑆𝑗; 𝑌2 ∣𝐷) in nats. Because the emission depends on 𝑆1 only through 𝑆2,
the entropy chain rule gives
𝐼2 −𝐼1 = 𝐼(𝑆2; 𝑌2 ∣𝑆1, 𝐷) ≥0.
(7)
The implementation computes 𝐼1 by the expected decrease in first-state entropy and 𝐼2 by the difference between
predictive and emission entropies. It uses rational masses before logarithms. An identity transition implies equality.
A control setting both transition rows to the same distribution removes all first-state information from the next
report. Each case runs under the frozen transition and this reset. Differences below the benchmark tolerance count
as numerical ties.
7.8
Observable provenance of a repeat
Definition 1 (Repeat report with a copy flag). In the repeat channel, a Bernoulli variable 𝐶with parameter
𝑐is independent of the hidden state 𝑋. If 𝐶= 1, the output 𝑌repeats the known positive report. If 𝐶= 0, it is
drawn from a live ternary channel with positive, negative and missing outcomes. A tagged repeat reveals (𝑌, 𝐶) and
an ordinary repeat reveals 𝑌.
The tagged repeat has four possible outputs under Definition 1. The ordinary repeat is its projection that merges
copied and live positive outcomes.
We construct both joint tables from rational probabilities.
Evaluating the
logarithms produces nats, and the projection is cross-checked against the independent benchmark’s repeat score. Let
𝐺0 be the mutual information in a live repeat. By the chain rule,
𝐼(𝑋; 𝑌, 𝐶) = (1 −𝑐)𝐺0,
𝐼(𝑋; 𝑌, 𝐶) −𝐼(𝑋; 𝑌) = 𝐼(𝑋; 𝐶∣𝑌).
(8)
For the first identity, 𝐼(𝑋; 𝐶) = 0. Conditional on a copy, 𝑌is constant and contributes zero. For the second identity,
reversing the order in the chain rule isolates what the flag adds after the output is known. Negative and missing
outcomes determine 𝐶= 0, so only positive reports can contribute to 𝐼(𝑋; 𝐶∣𝑌).
Proposition 2 (Price ceiling for an optional copy flag). Let 𝑢be the ordinary repeat’s cost-adjusted value,
𝑔= 𝐼(𝑋; 𝐶∣𝑌) and 𝑣the larger net value of stopping and sampling fresh. The most an agent can pay in nats for the
flag when adding tagged repeat to the menu is max(𝑣, 𝑢+ 𝑔) −max(𝑣, 𝑢). The unpriced new action raises the best
value to max(𝑣, 𝑢+ 𝑔). The menu with the flag charged at price 𝑓evaluates to max(𝑣, 𝑢, 𝑢+ 𝑔−𝑓), which strictly
improves on the old menu precisely when 𝑓is below the positive ceiling. The ceiling is at most 𝑔.
The matched calculation retains the prior, fresh channel and prices. It evaluates the copy probability on the same
101-point grid and at the frozen setting. The grid measures sensitivity to a model assumption. It does not sample
the uncertainty of a fitted parameter.
7.9
Fallible provenance
We apply a binary symmetric channel independently to the flag 𝐶without changing the report 𝑌. Given 𝐶, the
observed flag 𝐵𝑒equals 𝐶with probability 1−𝑒and its complement with probability 𝑒. We keep no metadata about
the sampled flip. For each frozen decision case, we cross the original rational joint table with flip rates of 0, 0.10, 0.25,
0.50, 0.75, 0.90 and 1. The six output columns keep both flagged possibilities for each of the positive, negative and
missing reports. Merging the two flag columns for each report recovers the same ordinary repeat table. We compute
the best option and the optional flag’s price ceiling with the frozen prices, using the same decision comparison as
Proposition 2.
Proposition 3 (Independent corruption reduces flag information).
For 0 ≤𝑒1 < 𝑒2 ≤1/2, a second
independent flip with probability (𝑒2 −𝑒1)/(1 −2𝑒1) converts the tag at 𝑒1 into the tag at 𝑒2. This post-processing
cannot increase information about 𝑋. At 𝑒= 1/2 the fair tag can be generated from the retained report using a
new independent coin; the two channels have equal information. Reversing the output flag identifies the channels at
𝑒and 1 −𝑒up to a relabeling.
9

## Page 11

Proposition 3 predicts monotonic loss as the usable tag approaches a fair coin and equal information at reflected
error rates. The loss from corruption concerns the calibrated joint channel. Ignoring known error when updating
would introduce a separate misspecification cost.
7.10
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
(9)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
The sign changes when the decoder travels
Reader
Source, exact
Shifted, exact
Held-out simulation
Both reports treated as fresh
0.51794
0.51794
0.45330
Copy model, flag ignored
0.45923
0.45923
0.41744
Original calibration
0.44522
0.52756
0.46461
Calibration for the actual environment
0.44522
0.39698
0.38300
The table reports nats per decision.
Marginalizing the flag leaves the first two exact losses unchanged.
Source
calibration matches the oracle on its own channel. The development sample alone gives a difference of −0.00190 with
standard error 0.02154 against ignoring the flag. Exact enumeration establishes the small advantage in that regime.
The held-out sample reverses the comparison with an excess of 0.04717 and standard error 0.01829. The transported
reader wins in 66 worlds and loses in 62. The losses when it fails outweigh its more frequent small gains.
For the same held-out worlds the mean decision costs were 0.25000 for the transported reader, 0.203125 for the flag-
blind reader and 0.19531 for the oracle. The corresponding Brier losses were 0.14902, 0.12955 and 0.11864. Different
scoring rules can distinguish different parts of the forecast distribution, even on a shared set of inputs.
The frozen fixtures passed for all ten cases and 37 metrics. The largest absolute deviation was 4.257 × 10−13 for
the last posterior in case 06. The ten pre-change local receipt records were also scored with both supported Python
interpreters. Nine deliberate receipt corruptions yielded one missing receipt, two incompatible identities, five invalid
envelopes and one numerical failure. The wrong but plausible posterior was 0.5 in case 10, with expected value
0.1376811594. It appeared after nine successes in case order and still produced a failing exit status.
The two information formulas agreed across all 3,003 grid points. The maximum absolute difference over the three
actions and three sweeps was 2.78 × 10−16 nats.
The copy-blind choice was repeat throughout the swarm and
replication sweeps, and fresh throughout the proof-repair sweep. The copy-aware choice first ranked fresh highest at
grid points 0.600 and 0.073 for swarm and replication, respectively, and preferred fresh across the proof-repair grid.
The copy probability is fixed in each row. Disputes count grid points where the actions differ. The last three columns
give optimal loss plus cost, then loss plus cost for the naive action paired with the true or the naive belief.
10

## Page 12

Case
Copy
Disputes
Optimal
True belief
Naive belief
Swarm choice
0.63
401
0.529687
0.536331
0.664852
Replication
0.48
928
0.550230
0.626468
0.670419
Proof repair
0.80
0
0.301826
0.301826
0.301826
Loss and cost entries use nats. At the frozen settings, the choice and belief penalties were 0.006644 and 0.128521
nats in swarm choice and 0.076238 and 0.043951 nats in replication. The largest combined penalty across each grid
was 0.328975, 0.271769 and 0 nats, respectively. Proof repair still exhibited a change in the repeat action’s estimated
utility. Its copy-blind repeat net value was 0.107904 nats, while its true repeat net value was −0.000410 nats. Both
approaches selected fresh, whose posterior channel excludes copying in the simulation.
The counts identify fresh sampling at the original and doubled cost and stopping at four times cost. The final column
gives the price ceiling for a fresh sample at the specified copy probability, in nats.
Case
Fresh
Double
Stop
Ceiling
Swarm choice
41
10
8
0.0666
Replication
93
32
17
0.1782
Proof repair
101
101
0
0.4361
Counts are out of 101 copy probabilities per cost setting. At four times the original price, fresh was never optimal
for swarm choice or replication. Stopping appeared in both cases, with repeat chosen at the remaining grid points.
Proof repair favored fresh across all 101 copy probabilities even at four times the frozen cost.
8.2
Which state does the later report identify?
Information about the earlier state fell short of information about the current state in 5 of 7 filters. The largest
gap was 0.176181 nats in transit. Both identity transitions produced equal gains within tolerance. Replacing the
transition rows by the same distribution reduced the earlier-state gain to zero for every filter.
Passive control
Earlier state (nats)
Current state (nats)
Gap (nats)
Ensemble music
0.134819
0.226460
0.091641
Supply chains
0.093928
0.178763
0.084836
Transients
0.232171
0.255640
0.023470
Ant labor
0.064574
0.149093
0.084519
Causal discovery
0.048806
0.048806
0
Transit
0.104698
0.280879
0.176181
Precedent
0.105400
0.105400
0
The gap uses unrounded inputs. In the transit control a negative second observation moved belief in the earlier
positive state from 0.702479 to 0.463035. The table averages over both observation outcomes.
11

## Page 13

Figure 5: Each pair shows the number of copy probabilities favoring fresh at its original and doubled price.
8.3
How much a copy flag can be worth
The first three numerical columns give the information in an ordinary repeat, a tagged repeat and the flag alone.
The fourth gives the optional flag price ceiling. All four use nats. The last column counts grid points where the
action changes.
Control
Ordinary
Tagged
Flag
Ceiling
Changes
Swarm choice
0.068623
0.099938
0.031315
0.024671
13 of 101
Replication
0.057280
0.079690
0.022410
0
5 of 101
Proof repair
0.013590
0.024381
0.010791
0
0 of 101
The information columns and ceiling use frozen parameter values. The grid column compares the optimum with and
without a free flag at each copy probability. Within the tested grid, the flag’s information peaks at copy probabilities
0.40, 0.41 and 0.39 in the three controls respectively. At both endpoints the flag is constant, so its conditional
information is zero by eq. 8.
Example 1 (The less expensive repeat wins after disambiguation). At the frozen copy probability of 0.63,
the swarm choice repeat becomes preferable to fresh sampling when it carries a free flag. The tag recovers 0.031315
nats per repeat, yet the researcher can pay at most 0.024671 nats before the fresh alternative becomes at least as
attractive. The difference comes from the advantage of fresh sampling over the ordinary repeat in Proposition 2.
The probability grid, maximizing actions and ceilings are recorded in the tagged-channel evidence (evidence/
extension.json).
12

## Page 14

Figure 6: At frozen settings, a copy flag disambiguates the repeated positive outcome.
8.4
When flag noise changes the action
In swarm choice the perfect tag adds 0.031315 nats per repeat, the 10% error tag adds 0.016736 nats, and the 25%
error tag adds 0.005634 nats. The first two favor repeat and the third favors fresh. Replication and proof repair
prefer fresh sampling at all seven rates even though their repeat channels benefit from a suﬀiciently accurate tag.
Every case has zero information gain at 50% error and equal gains at reflected rates, agreeing with Proposition 3.
The sampled rates bracket a switch in the swarm case. They do not identify its exact location.
9
Discussion
The exact reversal has a practical diagnostic.
If the marginal distribution of report pairs stays stable, a check
restricted to those pairs cannot detect this shift. A site needs a second observation of whether a repeat really was
copied. Informative absence belongs in that check. A missing flag can itself distinguish states even though its text
gives no instruction.
An empirical test would take a permissioned archive of duplicate reports with independently adjudicated origin and
outcome. Split by institution and time, holding out entire institutions. Estimate flag availability and confusion
by state and origin on the training institutions. Freeze all readers before opening the holdout. Report a paired
logarithmic score, decision loss and calibration by missingness stratum, with uncertainty clustered by originating
record. Compare the transported reader with the observer discarding the tag. If these differ only in copied records,
stratification can expose that dependence. The oracle in the table remains a theoretical reference until the shifted
parameters can be estimated from separate data.
A ranking by information about the current state changes when the target is retrospective. Transit offered more
current-state information than transients, while transients offered more information about the preceding state. The
later observation in the transit model resolves substantial uncertainty introduced by the transition itself. In the static
causal and precedent controls there is no new transition uncertainty to resolve. These labels identify parameter sets,
so the ranking says nothing about the relative diﬀiculty of real transport or astronomical inference. A measured
observation channel or a non-Markov dependency could alter the comparison.
The decision controls illustrate two distinct ways copied evidence can raise expected loss. In swarm choice, the frozen
repeat and fresh net values differed by only about 0.0066 nats, while the copy-blind posterior carried an additional
0.129 nats of log loss on the repeat action. In replication, selecting repeat was the larger part of the frozen penalty.
In proof repair, the same misspecification changed the valuation of repeat while leaving the realized choice and
posterior unchanged. These differences show why a policy-choice metric and a posterior-quality metric both matter
when evaluating assumptions about copied evidence.
The grid counts describe a uniform parameter grid over fixed models. They do not estimate real copying frequencies,
13

## Page 15

independent replications or statistical confidence.
The action policy here is a deterministic one-step maximizer.
Selection under soft policy distributions, unknown copy probabilities, informative missingness, longer horizons or
nonneutral preferences would require different controls. Loss comparisons hold input model parameters and the
two sensing options fixed. Absolute tolerance is a software acceptance threshold specific to these outputs. The
cost comparison shows how a higher price can first favor repeat and then make stopping optimal for suﬀiciently
uninformative repeats. An empirical comparison could estimate the report channel and express fresh sampling cost
in the same decision units. A price estimate crossing the reported ceiling would change the expected recommendation
at the corresponding copy probability.
The receipt audit can detect a plausible posterior disagreement, identity drift and malformed data. An evaluator
that receives a copied checked-in value can confirm its numeric agreement, and the digest binds those exact bytes.
Establishing execution requires independent producer provenance. The shared inputs also allow a scientific model
error to pass both implementations. The passive controls use just two observations and do not establish adequacy
for any of the seven named domains.
The perfect-tag analysis measures information the ordinary repeat lacks under a correctly specified model. The
noisy-tag analysis shows how that information can fall below the advantage that fresh sampling already has after
costs. Replication and proof repair exhibit the same distinction with the perfect tag. A known nominal error above
one half produces a tag that can be decoded by reversing it. Unknown or state-dependent errors, unequal false copy
and false live rates, and errors correlated with message missingness would require different likelihoods and could
change the preferred action.
9.1
Failure modes in a paired replay
The paired design compares decision rules under common exogenous conditions. Its validity depends on the unit
retained through generation, observation, action, and scoring. The unit may be a whole campaign, a synthetic deploy-
ment decision, a proof goal, or a transit replay. Readouts and checks within an episode are generally dependent, and
earlier decisions may alter which observations each policy obtains. Separate policy histories are therefore necessary
even when both histories come from the same potential world. The experiment on delayed follow-up is motivated by
work on adaptive target-of-opportunity schedules [Almualla et al., 2020]. Its history must distinguish an attempted
observation, a released measurement, and a missed opportunity. The same principle applies to a proof check that
has timed out and a replication report stalled by its audit.
Several failures can change a contrast without changing a decision rule.
A shared seed passed through action-
dependent random draws can silently change later weather or demand across arms. An observation can reveal a paid
report before its action releases it. A scheduler can condition on evaluator-only truth, or an evaluator can drop a
hard world for one arm while retaining its mate. A fixed seed and deterministic output do not detect these problems
by themselves. The replay should identify exogenous variables before the first action, freeze availability rules, and
record the denominator before either policy runs. An unresolved episode remains a scored outcome under the study’s
declared rule.
9.2
Paired precision and its limits
Let 𝑌𝑖,𝑃and 𝑌𝑖,𝐵be two scores from matched world 𝑖, where higher scores denote improved performance after
applying the declared direction. With independent worlds and 𝐷𝑖= 𝑌𝑖,𝑃−𝑌𝑖,𝐵, the mean contrast and its Monte
Carlo variance arê
Δ = 1
𝑛
𝑛
∑
𝑖=1
𝐷𝑖,̂
Var(̂Δ) =
1
𝑛(𝑛−1)
𝑛
∑
𝑖=1
(𝐷𝑖−̂ Δ)2.
(10)
For a worked calculation, suppose both arm scores have variance four and their covariance is three under a shared
demand shock. The difference has variance 4 + 4 −2(3) = 2, whereas an independent-arm calculation would use
eight. The latter gives double the Monte Carlo standard error for the same number of worlds. A different coupling
that makes covariance negative reverses the precision advantage. Common worlds help when common events induce
aligned changes in the two scores. They do not justify treating successive actions or nested outcomes as independent
replications.
9.3
Controls that distinguish mechanisms
Matched evaluation seeds should be held outside development, and conditions should be reported separately when
they reuse the same evaluation seed set. A useful dispatch control removes only the current-scope diagnostic while
14

## Page 16

preserving the same candidate inventory and work charges. A retrieval control shuffles clues across queries with
the initial lexical scores held fixed.
For funding, independently varying audit delay and price would identify a
feasibility threshold separately from a valuation threshold, a distinction consistent with decision-theoretic approaches
to allocating replication resources [Isager et al., 2023]. Before interpreting any mean contrast, replay a sample of
matched worlds with altered evaluator-only fields to confirm policy invariance. Then reconcile timeout, abstention,
and nonarrival counts, compute uncertainty from complete world-level differences, and inspect how much the mean
depends on a few worlds. These checks address precision under the stipulated simulator. Generalization still requires
independent empirical units and a validation protocol that matches the mechanism being claimed.
9.4
Comparing magnitudes under shared random seeds
The mechanism and stress simulations reuse the same seed labels.
Write 𝑔𝑖,𝑐for the oriented advantage of the
proposal over the comparator at label 𝑖under condition 𝑐. For each seed the vector 𝑧𝑖contains the change in this
advantage and the corresponding change in the raw recovery contrast. Reweight the seed labels jointly by a uniform
draw on the simplex. The weighted mean has conditional expectation̄ 𝑧and covariance
∑𝑖(𝑧𝑖−̄ 𝑧)(𝑧𝑖−̄ 𝑧)⊤
𝑛(𝑛+ 1)
.
(11)
The formula follows from the second moments of the unit-shape Dirichlet distribution. It keeps score and recovery
together. Rearranging the stress labels can change the dispersion even when both marginal means stay fixed. We
test that failure mode with a reversal that preserves the two marginal distributions.
A vectorized JAX calculation [JAX team] reproduces the analytic moments. For the separate win, tie and loss model
we also compare the two beta posteriors with RxInfer message passing [Bagaev et al., 2023]. The pipeline checks
the counts against independently reconstructed score differences. No test treats a change in the digest of a policy’s
internal record as proof of a changed physical action.
10
What the independent runs establish
The audit reconstructs orientation, uncertainty, aligned changes and posterior predictions directly from the paired
ledgers. It verifies each label against the frozen study identity. When both policies have exactly the same opportunity
set, a positive smoothed win probability can reflect prior mass alone.
Domain
I mechanism
I stress
II mechanism
II stress
Bees
438
420
4
22
Replication design
420
512
512
294
Proof repair
98
16
132
212
Music
0
0
14
13
Supply chains
0
512
0
512
Astronomy
323
512
0
2
Ants
5
8
0
0
Causal discovery
435
435
1
0
Transit
411
495
0
0
Case law
187
233
512
251
Each entry counts score ties among 512 matched pairs. I and II denote distinct studies within the same domain.
Comparing raw effect magnitudes between domains would mix incompatible units. In the scheduling example the
two arms agree across all 16,384 stress histories. A numerical tie in one sample carries a weaker interpretation.
A denominator of 450 makes a difference of 45 a boundary case at a tenth. Floating-point subtraction rejected three
eligible samples. Integer comparisons reduced fallbacks from 37 to 34 and increased squared error from 0.04623 to
0.04786. A constant zero estimate has error 0.04 in this controlled design, illustrating how a favorable comparison
can still miss a simpler benchmark.
15

## Page 17

11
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
(12)
The effect in eq. 12 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
11.1
Which discrepancies matter
The audit recomputes each paired contrast before rounding. The distinction matters when two large scores differ
by less than their displayed precision. We test numeric preservation, study identity, order of matching, observation
digests and counts separately. A zero utility difference need not mean that the records supplied to the scorer were
identical.
Among 20,480 primary pairs, 7,918 had equal scores. Of these, 2,340 had different recorded outputs. Across the 40
main settings, 6 yielded ties throughout. Restoring one factor reversed the sign of the estimated stress gain in 4
studies. This count is descriptive. It gives the same weight to a small uncertain crossing and a large change.
The table gives the primary stress gain and the change after restoring one factor. The two rows for each domain
follow the order of its two protocols. Values have domain-specific units and cannot be added across rows.
Domain
Study
Stress (SE)
Change (SE)
Ties
Bees
I
0.02563 (0.00703)
0.00708 (0.002885)
419
Bees
II
0.4573 (0.01499)
0.02953 (0.01182)
10
Replication design
I
0 (0)
0 (0)
512
Replication design
II
0.4504 (0.02791)
−0.4717 (0.02776)
268
Proof repair
I
0.3668 (0.01143)
−0.0668 (0.009519)
22
Proof repair
II
0.163 (0.01075)
−0.01667 (0.009029)
231
Music
I
0.7376 (0.02539)
0.04909 (0.01107)
0
Music
II
0.1003 (0.008685)
0.09294 (0.007281)
19
Supply chains
I
0 (0)
0 (0)
512
Supply chains
II
0 (0)
0 (0)
512
Astronomy
I
0 (0)
0 (0)
512
Astronomy
II
0.006412 (0.0009172)
0.005858 (0.0008402)
4
Ants
I
0.06072 (0.00752)
0.009565 (0.00625)
5
Ants
II
0.5837 (0.00095)
−0.2116 (0.0006262)
0
Causal discovery
I
−0.01758 (0.01691)
0.1074 (0.02557)
437
Causal discovery
II
0.2514 (0.00306)
−0.3015 (0.004412)
0
Transit
I
4.336 (1.164)
7.041 (2.04)
493
Transit
II
−1618 (225.1)
140.9 (168.6)
0
Case law
I
1.465 (0.1439)
0.8965 (0.08403)
245
Case law
II
0.1523 (0.06377)
−1.664 (0.0566)
243
16

## Page 18

11.2
Interpreting reversals
In the encouragement model, removing outcome confounding makes the direct comparison more competitive while
the instrument remains weak. In the legal archive, clearing delays leaves missing records untouched. The observed
graph then favors a different policy than the full history might support. In transit, a narrower headway distribution
still comes with longer total passenger time. These examples motivate separate audits of observation access, decisions
and final utility.
12
Exploratory sensitivity of the comparisons
We chose the following diagnostics after examining the registered outcomes. All calculations reuse the public labels.
The comparisons describe what happens inside the simulators and supply no independent replication.
12.1
Changing two assumptions together
Write 𝑔𝑖(𝑎, 𝑏) for the oriented gain on label 𝑖. The registered parameter moves from the stressed value 𝑎0 to the
restored value 𝑎1. We repeat that comparison after changing a second parameter from 𝑏0 to 𝑏1. For each label we
calculate
𝐼𝑖= [𝑔𝑖(𝑎1, 𝑏1) −𝑔𝑖(𝑎0, 𝑏1)] −[𝑔𝑖(𝑎1, 𝑏0) −𝑔𝑖(𝑎0, 𝑏0)].
(13)
The interaction in eq. 13 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
The design covers 180 cells in twenty studies and 92,160 paired evaluations. The table reports each interaction and
its standard error in the corresponding paper’s own units. The two study columns refer to different outcomes.
Domain
Study I
Study II
Bees
−0.003418 (0.0026728)
0 (0.0078773)
Replication
0.0021094 (0.0070203)
0.36387 (0.026153)
Proof repair
0.051953 (0.0084845)
−0.043394 (0.0085796)
Music
−0.048975 (0.011873)
−0.05485 (0.0059153)
Supply
0.50391 (0.71229)
0 (0)
Astronomy
0 (0)
−0.0036691 (0.00058523)
Ants
0.038686 (0.010148)
0.017972 (0.0018912)
Causality
0.0097656 (0.027989)
0.007996 (0.0038957)
Transit
−5.127 (1.6782)
−2133.8 (45.054)
Case law
−0.27539 (0.055233)
0.26953 (0.030212)
An independent checker should compare the observation records before diagnosing an invariant gain. In astronomical
scheduling, earlier release changes 366 observation records at the original capacity. Twelve pairs of scores change.
The gain does not change for any label. Enumeration of finite paths checks whether sampling missed a decision
disagreement. A new observational process would require a new enumeration.
12.2
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(14)
The equivalence in eq. 14 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
17

## Page 19

12.3
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(15)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 15 holds regardless of
the probability that a particular pair goes missing.
The cover reports these omission counts under the mechanism setting. The label “all” marks a comparison in which
every contribution favors the same arm.
For a strict sample lead, rank the paired contributions from most to least favorable to the leading arm. Removing
that prefix gives the smallest number of omissions capable of erasing the lead. Among 50 strict score comparisons, 47
admit such an omission while retaining at least one pair. In three, every pair favors the same arm. This diagnostic
measures concentration in the released ledgers. It does not estimate a probability of failure.
These calculations take the stored binary floating-point scores as exact rationals. In the telescope scheduling com-
parison, removing six selected pairs leaves a mean lead of about 10−19, negligible at the precision of the original
arithmetic. The exact count of seven should be read with that qualification.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
12.4
What a sample of ties can exclude
A setting with no decisive pair leaves two questions at different stages of inference. The frequency of a decisive pair
can be bounded under a sampling model. The winner conditional on such a pair has never been observed. In the
terminology of simulation design [Morris et al., 2019], these are separate estimands even when they share a single
row of results.
Suppose fresh labels are independent draws from a fixed generator, with a common probability of any nonzero score
difference. The probability of seeing only ties is the single-label tie probability raised to the sample size. Equating
this probability to five percent gives a one-sided upper bound of about 0.58 percent on the decisive fraction for
one setting with 512 ties. This descriptive calculation assumes the scoring rule and numerical tolerance were fixed
in advance. It gives no bound on the magnitude of a rare loss, carries no simultaneous coverage guarantee across
settings, and does not apply to repeated versions of the same label counted as independent.
A future benchmark could hide sparse disagreements in an independently prepared challenge set. Include a prediction
change that leaves the action unchanged, an action change that leaves the score unchanged, and a single incorrect
outcome. Score detection at the first affected stage and record false alarms on intact controls. An outcome-only
reader should miss the first two when its input bytes are identical. Apparent success on those pairs would expose a
leak through some other input. Keep this deliberately enriched challenge set separate from draws used to estimate
natural disagreement rates.
13
Reproduction and interpretation
13.1
Held-out comparison
The preassigned contrast in fig. 7 subtracts the mean for ignore_flag from the mean for transported within matched
worlds. The endpoints measure nats per decision. The ordered ledgers retain ties and the scores of the alternative
policies. Apparent differences across the opening figures and this comparison may reflect different environments or
different outcome definitions.
18

## Page 20

Figure 7: Mean nats per decision across the held-out worlds. Lower values are preferred. The first two rows form
the paired comparison.
13.2
Evidence and proof scope
Use Python 3.14 or 3.15 from the repository root. Run sh run.sh quick for receipt integrity and two world replays.
Run sh run.sh evidence to evaluate both environments and the earlier controls. The independent examples and
proposed field checks are documented in docs/generative.md. The paired contrasts and their denominators are
stored in evidence/generative.json. Join the two trial files on phase and seed. Each scenario defines a controlled
population. The results cannot estimate variability across choices of simulator.
The versioned GNN reader [Friedman, 2026b], ontology export [Active Inference Institute, 2023] and finite-law rou-
tines [Friedman, 2026a] are authenticated locally. Here the imported tools check the shared infrastructure. The
experimental object is an audit process or observation channel rather than an application graph. The Lean module
formal/Domain.lean states the assumptions of the mathematical results. Its proofs cover the stated identities and
implications. Simulation accuracy, implementation fidelity and correspondence with observations require separate
checks.
The separate comparison of experiments [Blackwell, 1953] prices a degraded report for logarithmic prediction. Its
units are nats. Policy rankings under other losses require their own evaluation. The companion guide gives the
derivations and the separate proofs. The implementation of each control remains in this repository. A local rendering
environment and the separate proof environment are required only for those additional checks.
13.3
Posterior replay
The paired inference record (evidence/inference.json) preserves the arm order, phase counts, predictive probabil-
ities and seed-level shift summaries. The shared implementation uses the Python standard library. The distribution
includes separately audited JAX and RxInfer runs, together with their software versions and numerical tolerances.
13.4
Reproducing the independent comparison
The validation summary records the study identifiers and content digests of the underlying ledgers. Run the inde-
pendent benchmark script against the restored sibling repositories to check the signed gains, shifts, tie counts and
posterior summaries. The evidence archive includes the source of each validator.
13.5
Public protocol and evidence
Access the public repository. The paper uses simulated observations. The original controls, independent validation
and prospective replication have different draw records and must be analyzed separately. Results include ties and
19

## Page 21

adverse comparisons. The DOI on the cover identifies this preprint. The public repository retains a dated copy of
the original reservation.
The registration index links the twenty protocols to their public commits. Use the independent public checker in
the benchmark repository to recompute the summaries from the domain ledgers. Keep recovery differences in their
original units and use the common seed order when computing uncertainty.
13.6
Sensitivity analysis and source access
Use the versioned source to reproduce the figures. The exploratory directory records the additional analysis. The
formal checks separate calculations on recorded scores from conditional statements proved in Lean.
The earlier
experiments retain their own labels, protocols and numerical checks.
13.7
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
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
Tilmann Gneiting and Adrian E. Raftery. Strictly proper scoring rules, prediction, and estimation. Journal of the
American Statistical Association, 102(477):359–378, 2007. doi: 10.1198/016214506000001437.
Peder Mortvedt Isager, Robbie C. M. van Aert, Štěpán Bahník, Mark J. Brandt, K. Andrew DeSoto, Roger Giner-
Sorolla, Joachim I. Krueger, Marco Perugini, Ivan Ropovik, Anna E. van ’t Veer, Marek Vranka, and Daniël
Lakens. Deciding what to replicate: A decision model for replication study selection under resource and knowledge
constraints. Psychological Methods, 28(2):438–451, 2023. doi: 10.1037/met0000438.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Dennis V. Lindley. On a measure of the information provided by an experiment. The Annals of Mathematical
Statistics, 27(4):986–1005, 1956. doi: 10.1214/aoms/1177728069.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Lawrence R. Rabiner. A tutorial on hidden markov models and selected applications in speech recognition. Proceedings
of the IEEE, 77(2):257–286, 1989. doi: 10.1109/5.18626.
Claude E. Shannon. A mathematical theory of communication. The Bell System Technical Journal, 27(3):379–423,
1948. doi: 10.1002/j.1538-7305.1948.tb01338.x.
21


---
*Extraction method: pymupdf*
