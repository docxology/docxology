# Full Text: What a reproducible experiment can establish about independent evidence

> Extracted from `gnn-research.pdf`

---

## Page 1

What a reproducible experiment can
establish about independent evidence
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247794

## Page 2

1
Mixed fixture receipt status
Figure 1: Four receipts passed structure checks and zero had checkout evidence.

## Page 3

2
Accepted intact reference shapes
Figure 2: The structural validator accepted all ten intact fixtures in two families.
2

## Page 4

3
Rejected individual mutations
Figure 3: Each decoding, identity or metric defect produced an invalid row.
3

## Page 5

4
Accepted receipt by file location
Figure 4: The audit rejected a link to identical bytes outside the directory.
4

## Page 6

Contents
1
Mixed fixture receipt status
1
2
Accepted intact reference shapes
2
3
Rejected individual mutations
3
4
Accepted receipt by file location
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
A controlled model of production histories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
File-level controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.3
Registry and reference envelope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.4
Status rule
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
Controlled checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.6
Report linkage and rejection scope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.7
Joint failure model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.8
Report observation days . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.9
Shared numerical expectations
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.10 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8
Results
10
8.1
A hidden source survives a complete trace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
8.2
Local and shared failures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8.3
Age and byte identity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
Shared expectations under a changed pin
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
9
Discussion
12
9.1
The provenance join
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
9.2
Independence after the join . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9.3
Checks at the evidence boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9.4
What agreement between inference engines establishes . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
10 What the independent runs establish
14
11 Prospective replication and sensitivity
15
11.1 What changed when we withheld the labels . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
11.2 Interpreting reversals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12 Exploratory sensitivity of the comparisons
16
12.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
12.2 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
12.3 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
12.4 Which errors can survive independent code? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
13 Reproduction and interpretation
18
13.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
13.3 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.4 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.5 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.6 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
13.7 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
5

## Page 7

5
Abstract
When do two simulations agree for the wrong reason? We separated the production of observations, the rules for
acting on them and the scoring of outcomes in twenty paired synthetic studies across ten domains. After preserving
the earlier simulations and their validation sample, we registered a replication using 512 fresh labels per study. Each
label defined a mechanism setting, a stress setting and a diagnostic that restored one parameter under stress. Six
of the forty mechanism and stress settings produced only ties. Of 7,918 equal scores, 2,340 concealed differences in
the recorded outputs. Changing one stress parameter reversed the sign of the estimated advantage in four studies.
These results identify where to check information access, decision thresholds and scoring separately. An independent
implementation can reproduce the arithmetic while sharing an error in what the decision maker was allowed to
observe.
6
Introduction
Suppose a producer and an evaluator hand over the same number. Their commands differ, their source trees differ
and each report matches its content digest. A reviewer then discovers that both commands read a common table of
answers. Every result can be reproduced, yet the intended cross-check has disappeared.
We model this problem as inference about an unobserved production history. In the first experiment shared calcula-
tions leave a visible dependency. The second permits a private common source that neither record names. The two
settings separate the benefit of tracing ancestry from the stronger claim that a successful trace identifies independent
work. The distinction also matters in the earlier, file-based audit.
Consider two failed audits. In the first, a researcher has reformatted a single result file. In the second, the shared
benchmark report differs from its pinned digest. Both collections fail a completeness check, yet the first permits reuse
of nine independent comparisons and the second permits none. A useful model of reproducibility must distinguish
these situations even when a file is also missing.
Generalized Notation Notation (GNN) was developed to communicate the assumptions of generative models in a
representation suitable for human interpretation and software use. The original work relates linguistic, visual and
executable representations of a model. A distributed program adds another requirement. A reader should be able
to trace a numerical statement to the particular model bytes, analytical control and software revision from which it
came. [Smékal and Friedman, 2023]
The initial research program includes ten proposed studies, a coordination hub and an independent benchmark.
Three studies start with a static latent state and a choice about acquiring another observation. Seven start with
a two-observation Bayesian filter. The domains include animal behavior, research design, formal proof, ensemble
timing, supply chains, transient astronomy, causal interventions, transit and legal retrieval. The synthetic controls
expose shared interfaces at a scale where calculation is transparent. Treating a stored expected answer as evidence
of a current passing implementation would defeat that purpose.
We ask two questions of the same protocol. When a check fails, which comparisons remain usable? When all checks
pass, can the result identify independent numerical corroboration? The hub validates the envelope and links it to
a pinned benchmark record. The benchmark owns the numerical expectation. We vary receipt files and shared
report fields independently to measure the scope of failure. A second intervention changes a producer value and then
changes whether the benchmark expectation remains fixed. This distinguishes evidence linkage from the benchmark’s
production history.
An audit also needs to say when an agreement was established. Replaying an old result can be useful when reproducing
a published calculation, whereas accepting current results may require evidence from a newer revision or time window.
In-toto binds supply-chain steps to signed statements by identified functionaries [Torres-Arias et al., 2019]. That
approach distinguishes a claimed production step from the artifact it produces. Our application instead starts from
operator-supplied pins and uses the recorded observation date to bound replay. We ask how much an audit can infer
from that date after digest agreement is secured.
6.1
From replication to falsification
Two implementations can agree because they share an incorrect world generator. We separate the sources of simulated
observations, decisions and scores, then trace the remaining dependencies across 20 experiments. The criterion is
6

## Page 8

agreement on consequences of the specified law. A new generator should reproduce the distribution and timing
constraints. A new evaluator should agree for the same realized action and world. These are distinct tests.
7
Methods
7.1
A controlled model of production histories
A synthetic design defines a binary target. A producer reports it correctly with probability 0.86. An independent
calculation succeeds with probability 0.93. Both draws are conditionally independent given the target. With prob-
ability 0.60 the second calculation instead depends on the first. The dependence is either an input shared by both
methods or direct reuse of the result. In the held-out setting three in four dependent histories conceal the link. In
the other histories a uniform draw among eight entries gives five intact entries and one each for a wrong tree pin,
altered parent and absent parent. These are experimental frequencies chosen to exercise failure cases.
Each visible node names a role, a revision, a source tree, a command, parent digests, an answer and a receipt.
Hashing the design allows a legitimate shared input. Content hashes and deterministic revision tokens model a
registry supplied by an operator. We assume that registry is fixed before a decision. The synthetic strings do not
authenticate the operator.
Definition 1 (Eligible comparison). An audit accepts correctly exactly when the producer and the independent
evaluator agree, both derivations are intact and neither consumed the other’s answer or an unapproved common
calculation. Two independent but erroneous calculations can satisfy this criterion.
The rule in Definition 1 targets evidence of a comparison. A separate endpoint records agreement on an incorrect
target. The simplest gate accepts equality. The next checks terminal pins and distinct identities. The third walks
both dependency paths, rejects missing or cyclic ancestry and requires separate calculations rooted in the allowed
design. If 𝐿and 𝑅are their ancestor sets and 𝐷is the permitted design, its overlap test is
(𝐿∩𝑅) ∖𝐷= ∅.
(1)
The gate sees the recorded graph only. The evaluator retains the true history. The executable microcase constructs
a pair of graphs with the same nodes, values and digests under an independent calculation and concealed reuse.
Disclosure of a common input changes this result.
Proposition 1 (An error floor for an ambiguous record). Suppose the probability masses of eligible and
ineligible histories yielding one particular record are 𝑢and 𝑣. Any rule accepting that record with probability 𝑎
incurs at least the smaller mass in errors.
For Proposition 1, the contribution of that record to expected error is
𝑢(1 −𝑎) + 𝑣𝑎≥min(𝑢, 𝑣),
0 ≤𝑎≤1.
(2)
The expression is a convex combination. Choosing the more likely class reaches the bound. The Lean proof also
verifies that disclosing additional ancestors preserves an existing rejection witness when the permitted set stays fixed.
Neither result requires a cryptographic collision. The same bytes have two possible causal explanations.
7.2
File-level controls
The next checks isolate the earlier question of where a defect propagates. Their experimental units are edited files
and reports. We analyze them separately from the generated histories.
7.3
Registry and reference envelope
The ordered launch registry defines twelve unique assignments. The two shared projects have distinct owners in the
sense of repository scope. Domain identifiers run from 01 through 10 and determine the prefix of their branch and
case labels. Twenty deferred proposals occupy identifiers 11 through 30. The two sets are checked independently, so
a proposed study cannot silently add a receipt obligation by entering the active registry.
7

## Page 9

The envelope is described in JSON Schema Draft 2020-12 and verified offline by a standard-library reader.
It
contains an interface version, repository, branch-derived case, synthetic stage, SHA-256 of the GNN bytes and a
map of declared metric names to numbers.
JSON duplicate members are rejected during decoding.
RFC 8259
highlights the interoperability problem when object members share a name. Registry membership and the resolution
of filesystem links are additional runtime checks. [Wright et al., 2022, Bray, 2017]
For the information-value family, the named outputs are the net values of sampling a repeat, sampling from a fresh
source and stopping. Conceptually, for action 𝑎with outcome 𝑌𝑎, fixed current observations 𝐷and latent state 𝑋,
the net value is
𝑉(𝑎) = 𝐻(𝑋∣𝐷) −𝔼𝑌𝑎∣𝐷,𝑎[𝐻(𝑋∣𝐷, 𝑌𝑎, 𝑎)] −𝑐(𝑎).
(3)
This expression leaves the observation model, including the probability of copying the previous signal, to the domain
project and independent benchmark. The filter family has four scalar summaries drawn from a fixed observe-predict-
observe sequence. With prior 𝜋, observation likelihood matrices 𝐴and transition matrix 𝐵, filtering starts with
𝑝0(𝑥) ∝𝐴0𝑥𝜋𝑥, predictŝ 𝑝1(𝑥′) = ∑𝑥𝐵𝑥′𝑥𝑝0(𝑥) and updates 𝑝1(𝑥′) ∝𝐴1𝑥′̂𝑝1(𝑥′).
Sequence probability is the
product of the two normalizing constants. The hub checks the declared metric vocabulary for each family. The
benchmark performs the absolute-error comparison and keeps the details of those calculations.
7.4
Status rule
The observation date accompanies every audit. For an expected case 𝑖, let 𝑅𝑖denote the receipt bytes and 𝑠(𝑅𝑖)
their SHA-256 digest. Let 𝑏𝑖be a row in an eligible benchmark report. The hub advances a structurally valid receipt
when the report records success and binds the receipt and model according to the following rule.
external𝑖= valid(𝑅𝑖) ∧eligible(𝑏𝑖) ∧[𝑠(𝑅𝑖) = 𝑏𝑖.receipt_sha256] ∧[𝐼(𝑅𝑖) = 𝐼(𝑏𝑖)],
(4)
where 𝐼comprises the five nonmetric envelope fields. The source digest also matches the expected model digest
reported by the benchmark. Eligibility requires the supplied report digest, the evaluator revision, combined checkout-
and-receipt mode, clean checkouts and the named case’s success verdict. Each success must include aligned fixture,
checkout example and receipt subrecords.
The hub checks reported observations, deviations and tolerances for
consistency. The benchmark supplies the numerical expectations. For a read-only audit, presence and structural
validity come from the selected directory. Trust in the report producer and the provenance of the supplied pins
come from the operator. The matrix uses concepts of provenance entities and generating activities, while its JSON
encoding is specific to this program. [World Wide Web Consortium, 2013]
7.5
Controlled checks
We construct one envelope per active domain using the frozen registry. Control metrics are set to zero and each
source digest hashes a known fixture string. The intact test measures shape coverage. The mixed inventory removes
three files and replaces three with a malformed digest, duplicate member or stale schema. A one-case mutation sweep
independently applies eleven decoding, identity and metric errors. A file-location sweep compares a regular receipt,
an internal link to identical bytes and a link outside the selected directory. Every script run observes a fixed fixture
date and prohibits evidence promotion. Each control measures an implementation property under specified inputs.
The fixture design requires no stochastic sampling or inference over a population.
7.6
Report linkage and rejection scope
A separate constructed report supplies one successful benchmark row for each intact envelope. Each row has separate
records for the fixture, checkout example and receipt evidence. All three start with zero in every declared metric.
We alter the first information-value case’s repeat net value, measured in nats, and recompute the report pin for each
variant except the stale-pin control. In the disagreement variant, we set the fixture expectation and observation
to 10−12 nats, leaving its stated deviation at zero and the other layers unchanged. For the boundary variants, we
instead change the checkout example’s observation and deviation together to 10−12 or 2 × 10−12 nats. Report-wide
controls append a duplicate case row or add one trailing space after hashing. The outcome is the number of receipts
classified as externally verified in the constructed join. We also record which cases retain that status.
8

## Page 10

7.7
Joint failure model
For the two reference families we distinguish three quantities. The control predicts numerical outputs, the benchmark
measures agreement, and the hub determines which comparisons can be attributed to the supplied bytes. Write 𝐺
for report-wide eligibility and 𝐿𝑖for the conjunction of all receipt and case checks for row 𝑖. Let 𝑛count the ten
domain cases in the registry, excluding the hub and benchmark. We predict the verified count 𝐾and the completion
flag 𝐶by
𝐾= 𝐺
𝑛
∑
𝑖=1
𝐿𝑖,
𝐶= 1{𝐾= 𝑛}.
(5)
We cross an intact, missing, malformed or whitespace-modified receipt with an intact report, an omitted case, a dirty
checkout or a stale report pin. Each cell rotates through every registry position. A missing or malformed file retains
that classification even when the report is rejected. For each focal case we examine both its classification and the
count of other verified rows. The model fails if a case-local defect changes another row, or if any row passes against
a stale pin. The audit script reruns the actual join for every cell with zero-valued synthetic controls. Rotations of
the intact condition are repeated controls.
7.8
Report observation days
Definition 2 (Calendar age of pinned evidence). For a report 𝑅with a parsed UTC timestamp, let 𝑑𝑅be
its UTC calendar day. For audit day 𝑑, the recorded age is 𝑎(𝑅, 𝑑) = 𝑑−𝑑𝑅in days. Eligibility in the temporal
dimension requires 𝑎(𝑅, 𝑑) ≥0.
The audit’s date input has no hour or minute, so two times of day can have equal age under Definition 2. For an
otherwise eligible report and fixed receipt files, write 𝐽𝑖(𝑅) for the per-case join predicate and 𝑀(𝑅, 𝑝) for the match
between the report bytes and pinned digest 𝑝. Then the verified-row count is
𝑁(𝑅, 𝑝, 𝑑) = 1{𝑀(𝑅, 𝑝)} 1{𝑎(𝑅, 𝑑) ≥0}
10
∑
𝑖=1
1{𝐽𝑖(𝑅)}.
(6)
Proposition 2 (Replay is monotone in the audit day).
For fixed report bytes, pins and receipt inputs,
increasing 𝑑can only preserve or increase the verified-row count. In the accepted region, age alone cannot change the
result. By eq. 6, the two predicates that involve the pin and per-case evidence are constant in 𝑑. The day predicate
is a step function that switches on at 𝑑𝑅. If an independent freshness policy imposed 𝑎≤𝐿, the same artifact would
instead have a finite acceptance interval ending at 𝑑𝑅+ 𝐿.
The script holds the report rows, evaluator revision and receipts fixed. It sets report time to either 00:00:00 or
23:59:59 UTC at ages −1, 0, 1, 30, 31, 365 days, then runs the actual audit against matching and mismatching digests.
A counterfactual 30-day policy is calculated from the observed v1 count, with the same inputs. The cap tests a
policy distinction and supplies no estimate of an optimal freshness window.
7.9
Shared numerical expectations
We hold the other nine cases fixed and compare five staged audits through the actual audit. The control uses the
fixture’s zero-valued repeat net. The producer-only arm changes that metric to 0.25 nats in the receipt, retains
the original expectation and explicitly reports numerical failure. A separate arm labels every layer successful, with
current receipt and example hashes, but retains the original expectation and the out-of-tolerance deviation. This arm
tests the hub’s own consistency check. The shared-expectation arm places 0.25 nats in all corresponding observations
and expectations, recomputes the receipt, example and report digests, and uses the newly matching pin. Its stale-pin
control supplies exactly the same updated artifacts under the original digest. The expected ordering is one local
failure in the producer-only arm, ten matching rows under the shared expectation, and global withholding with the
old pin.
Proposition 3 (A completion flag cannot identify independent production). Two production processes
can yield the same passing completion flag, one with an independent expectation and one with a shared expectation.
The gate therefore has no decision function that recovers independence from that bit across both cases.
9

## Page 11

The two records witnessing Proposition 3 can have different digests. The specific equality is in the reported completion
status. Inspecting a digest establishes the identity of a recorded artifact relative to a trusted pin. The origin of a
value inside that artifact is an additional question.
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
(7)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
A hidden source survives a complete trace
In the development regime both terminal gates made 44 errors among 64 histories. The ancestry gate resolved all 44.
In held-out evaluation the agreement, pin and ancestry gates made 90, 82 and 65 errors, respectively. The transition
from pins to ancestry corrected 17 decisions, left 111 unchanged and worsened none. The mean paired difference was
−0.13281 with standard error 0.03011 errors per audit.
All 65 remaining errors involved a concealed dependency. The graph test eliminated the declared defects in these
worlds while its absolute error rose to 0.50781. The realized rate reflects the simulated prevalence of concealment
and the gate’s decision to trust a complete graph. The theoretical minimum in eq. 2 could be lower for a skeptical
gate. Rejection of every case would discard the 28 eligible comparisons in the held-out set.
The wrong-answer endpoint tells a different story. Agreement on an incorrect target occurred in 11 held-out worlds.
A copied correct answer can be useful for reproducing a computation while failing the independence criterion.
All ten intact receipts passed structural validation offline. The accepted set included the three information-value
envelopes and all seven filter envelopes. No fixture advanced to externally verified. The mixed scenario distributed
cases across three open states.
Receipt status
Intact fixture set
Mixed fixture set
Trigger in mixed set
Absent
0
3
Input file omitted
Invalid
0
3
Malformed digest,
duplicate key or stale
schema
Unverified
10
4
Intact envelope with
no eligible benchmark
row
Externally verified
0
0
Fixture audit disallows
promotion
Total assignments
10
10
Fixed domain registry
All eleven targeted mutations produced invalid rows. The decoder rejected three malformed serializations. Four
envelopes failed the schema, identity, stage or digest requirement. Four metric records failed on a boolean, numeric
10

## Page 12

string, exponent that overflowed to infinity, or extra metric. Each mutation changed one input at a time in the same
reference case. The three classes therefore measure distinct rejection surfaces without mixing failures from separate
studies.
The file-location control accepted the regular receipt and the link whose destination was inside the receipt directory.
It rejected the external link even though the destination contained identical bytes. Successful structural classification
requires the same evidence directory boundary for all assignments. The fixture matrix and rejection states are stored
in the reproducible JSON evidence.
Constructed report condition
Verified fixture rows out of 10
Unverified fixture rows
Intact
10
0
One expectation disagrees
across layers
9
1
One deviation exactly at
tolerance
10
0
One deviation above tolerance
9
1
Duplicate benchmark case
0
10
Stale report pin
0
10
The cross-layer expectation disagreement and the above-tolerance deviation each left only the selected case unverified.
The exact-boundary example passed all rows.
With a duplicate benchmark case or a stale report pin, all ten
structurally valid receipts became unverified because the report was rejected before case matching. The verified
status in this table describes a constructed report join.
8.2
Local and shared failures
Across 160 audit runs, 10 were complete. In 110 incomplete runs the other nine rows remained verified. In 40 runs
none of those nine retained verification. The focal row was absent in 40 runs, invalid in 40, structurally valid but
unverified in 70, and verified in 10. Receipt reserialization retained the same parsed numbers but lost the matching
byte digest. Only the stale report pin removed verification from the unaffected rows. The same pattern held for both
control families.
Figure 5: Layer-level defects affect the selected case while duplicate identity and stale report pins invalidate the
whole constructed report.
11

## Page 13

8.3
Age and byte identity
Ten of the 24 combinations verified every row. Twelve digest-mismatch runs failed the shared report check, and both
matching-pin runs at age −1 failed on the date. With a matching pin, the age-zero reports verified at both midnight
and 23:59:59 UTC. The oldest replay, aged 365 days, verified all ten rows at both times. The counterfactual 30-day
cap preserved six complete runs and withheld four that otherwise passed, all at ages 31 or 365 days.
Example 1 (End-of-day replay). For the fixed audit day 2000-01-01, a report stamped at 23:59:59 UTC the same
day passed even though the audit’s clock time is unspecified. Moving that timestamp to midnight of 2000-01-02 and
matching the new digest rejected the report. The accepting transition occurred at the day boundary in Proposition
2.
The per-trial UTC timestamps, report digests and reasons are recorded in the replay evidence (evidence/extension.
json).
Figure 6: Correctly pinned reports first pass on the audit day. With all other evidence held fixed, reports still pass
at 365 days.
8.4
Shared expectations under a changed pin
The baseline, producer-only change, coherent substitution with a new pin, and the same substitution with the original
pin yielded 10, 9, 10 and 0 verified rows, respectively. The producer-only arm forwarded a failure already declared
by the benchmark. In the fifth audit every layer claimed success. The hub accepted the report pin but rejected the
inconsistent metric under its own evidence check. Nine other rows still verified. The two coherent arms used byte-
identical reports, so their different outcomes isolate the supplied pin. The baseline and re-pinned substitution have
equal completion flags even though the metric differs by 0.25 nats. Both use fixture-derived values. The independent
and shared production processes in Proposition 3 are the abstract cases distinguished in the proof.
9
Discussion
An ancestry audit can locate a reusable source when it is named. A second evaluation team would need separate
control of expected values, a record of permitted common inputs and an observation of how missing inputs are
handled. Those choices enter the interpretation of the result as directly as the numerical tolerance.
For empirical validation, commission two independent implementations of an unfamiliar, public calculation. Freeze
the data and tolerance before teams begin. An external custodian would retain access logs and inject disclosed,
hidden and absent inputs into blinded duplicates of the same tasks. Compare false acceptance and false rejection by
12

## Page 14

task family, withholding complete families until the final audit. A failure of the ancestry gate on a fully disclosed
common input would contradict its implementation claim. A hidden link disclosed only by a custodian tests the
value of an additional observation. No such external custody records enter the present experiment.
The most informative negative result is the loss of information in the completion flag. It cannot distinguish a repair
to one case from the need to recheck every case. Reporting the eligibility of the shared report alongside each row
separates these actions, even when the local file is also malformed. Repeated intact trials check for residual state after
earlier perturbations. The registry order remains fixed. They contribute no additional independent observations of
real defects.
The mixed inventory shows the practical consequence of preserving an unverified state. Four usable envelopes can
move to numerical review while the owners of three malformed files and three missing files receive different follow-up
actions. A single Boolean would hide the different costs and prerequisites behind those cases. A fixed, ordered
registry also gives the same denominator when some inputs are absent.
Exact-byte hashing makes custody explicit. A reader who reformats an envelope must regenerate the benchmark
evidence for that serialization. A case-local disagreement directs attention to the corresponding expectation and
receipt. A defective shared pin requires checking the report provenance before any row can be reused. The coherent-
substitution control goes further. A report can meet every linkage predicate even when every layer reports the same
constructed substitute. The evidentiary meaning of a passing classification therefore depends on how the expectation
was produced. In-toto addresses an adjacent question by authenticating the functionary and binding declared inputs
and outputs for a step [Torres-Arias et al., 2019]. It still takes evidence about the step to establish that the calculation
was independent.
The constructed faults measure rejection scope at a versioned interface. The successful combined join covers the
declared reference at its pinned revisions. Assessing the scientific model would separately require a domain comparator
and validation of assumptions. Assessing producer independence would require separately captured construction and
execution records tied to the input and implementation revisions.
The deferred studies have data dependencies and go/no-go gates with domain-specific oracles and split criteria. Their
eligibility is independent of how many current receipts are present. This protects the scope of the ten-reference gate
and leaves a clear path for reviewing new studies after the interface is stable.
Calendar eligibility is well suited to reproducing historical work against the same pins. Monitoring a current scientific
pipeline adds a separate decision about evidence age and trusted time. A trusted digest lets an auditor distinguish
a report from any revised bytes and says nothing about whether the producer’s timestamp was accurate. Signed
step records support attribution and layout checks [Torres-Arias et al., 2019]. A trusted timestamp bound to the
report digest could establish that the data existed by a particular time [Adams et al., 2001]. The 30-day comparison
quantifies what that specific administrative choice would exclude from this inventory. It supplies no basis for imposing
that threshold on the ten studies.
9.1
The provenance join
The paired studies reuse generated worlds so that both policies can be evaluated against the same exogenous condi-
tions. They also use evidence whose origin can determine what a policy is entitled to infer. A proof receipt binds to
an exact candidate and scope. A historical notice binds to particular fictional opinions, with a release date and an
effective date. A replication report has a source cohort that can overlap with an earlier cohort even when the reports
have distinct identifiers. Each case requires a relation between an observation and the state or artifact to which it
applies. The relation alone carries no probability model.
For a planned run, let 𝑃(𝑢, 𝑘) name the required evidence kind 𝑘for unit 𝑢. Let 𝐸hold emitted receipts with the
study, environment, artifact, and release metadata needed to resolve them. A time-qualified join can be written as
𝐽𝑇= {(𝑢, 𝑘, 𝑒) ∶(𝑢, 𝑘) ∈𝑃, 𝑒∈𝐸, 𝐾𝑃(𝑢, 𝑘) = 𝐾𝐸(𝑒), 𝑡release(𝑒) < 𝑇}.
(8)
The key is the full identity required for the question. Joining a Lean receipt on a candidate name alone can confuse
different terms or environments. Checking a fictional opinion’s publication key cannot establish that its supersession
notice was already available. If cardinality is expected to be one, an unmatched row records absent evidence and
duplicate matches require resolution. Treating either as an ordinary observed result can silently change the sample
or supply evidence the policy could not have seen.
13

## Page 15

9.2
Independence after the join
Dependence among effect estimates matters to synthesis even when each observation can be traced unambiguously
[Cheung, 2019]. Suppose two equal-precision reports have identity-verified records and estimate the same effect 𝜃.
Each inherits a hidden cohort shock 𝑆, with independent errors 𝜖1, 𝜖2. The reports 𝑌1 = 𝜃+𝑆+𝜖1 and 𝑌2 = 𝜃+𝑆+𝜖2
have covariance Var(𝑆) conditional on 𝜃. If all three noise terms have variance one, treating the reports as independent
would assign their average variance one. The actual variance is 1+1/2. Conversely, a reanalysis can remove a common
disturbance entirely even if its custody record links to previous work. Identity and probability factorization answer
different questions.
The overlap audit models a priced attempt to determine whether a cohort disturbance can recur.
The registry
experiment concerns a separate issue: whether a site disclosed its result conditional on the result itself. Historical
retrieval and proof repair offer different controls.
The historical cutoff blocks information that arrives after the
query. In proof repair, a current receipt permits evidence transfer across repeat actions only within its stated scope.
Neither operation implies that repeated measurements or diagnostics form independent trials. This distinction also
applies to recruiting animals. Individual encounters can repeat one inspection, a concern related to prior work on
communication and independence in swarm choice [List et al., 2009].
9.3
Checks at the evidence boundary
A replay should first count unmatched, duplicate, and late records by study phase. It should then verify that each
released observation is available before the corresponding decision and reconcile both arms to the same scheduled
worlds.
A separate audit should enumerate common cohorts, shared environmental shocks, copied observations,
and adaptive selection. These determine clustering or likelihood terms even where every key is unique. A useful
perturbation is to retain correct receipt identities while varying whether two reports inherit the same cohort noise.
A second perturbation preserves the distribution of observations while moving a receipt past its cutoff. The first
changes scientific dependence without invalidating custody. The second changes admissibility without changing the
source process.
9.4
What agreement between inference engines establishes
A policy can tie on a score even when its decision record changes. We therefore distinguish the probability 𝑑that the
scores differ from the probability 𝑞of a proposal win given a difference. With independent symmetric beta priors of
shape 𝑎and counts of wins 𝑤, losses 𝑙and ties 𝑡, the posterior predictive probabilities in win, tie and loss order are
(̂𝑑̂𝑞, 1 −̂ 𝑑,̂ 𝑑(1 −̂ 𝑞)),̂
𝑑=
𝑤+ 𝑙+ 𝑎
𝑤+ 𝑙+ 𝑡+ 2𝑎,̂
𝑞=
𝑤+ 𝑎
𝑤+ 𝑙+ 2𝑎.
(9)
A tie contributes evidence to the first stage alone. In the all-tie conditions the conditional probability remains at
its prior. We use half-unit shapes and repeat the calculation with unit shapes. This changes smoothing for rare
outcomes. It cannot identify a conditional preference from tied scores.
JAX evaluates the parameters in batches [JAX team]. RxInfer updates beta variables through Bernoulli observations
[Bagaev et al., 2023]. The two implementations receive counts derived from the same simulations. Their agreement
can reveal a transposed category or a missing denominator, while a shared error in event timing can survive both
checks. The archive therefore also retains the underlying GNN plans, eligibility clocks and domain tests.
10
What the independent runs establish
The release records the graph, assumptions and two executable implementations in each domain. Random labels
were assigned after the protocol commits. A single observation interface feeds both policies. This leaves the timing
interface as a possible common source of error. The two scoring paths therefore answer a narrower question about
accounting on the realized worlds.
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
14

## Page 16

Domain
I mechanism
I stress
II mechanism
II stress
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
The perishable inventory model illustrates a consequence of endpoint selection. Substitution reduced shortage in the
original sample by 4.156 units per shop and ordinary expiry by 0.602 units. Additional terminal disposal of 1.391
units reversed the combined waste contrast. A cheaper policy therefore failed a joint requirement on shortage and
total disposal.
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
(10)
The effect in eq. 10 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
11.1
What changed when we withheld the labels
The baseline imports earlier ledgers whose original development history remains offline. For the new experiment, a
reader can inspect the public ancestor that contains the protocol, verify the absence of draw and outcome files there,
and reconstruct the label roster. This guards against accidental reuse of an earlier sample. It cannot establish what
an investigator privately anticipated or whether every relevant simulator was registered.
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
15

## Page 17

Domain
Study
Stress (SE)
Change (SE)
Ties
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
(11)
The interaction in eq. 11 has the units of gain. We average it over 512 labels and calculate the standard error from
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
16

## Page 18

Domain
Study I
Study II
Causality
0.0097656 (0.027989)
0.007996 (0.0038957)
Transit
−5.127 (1.6782)
−2133.8 (45.054)
Case law
−0.27539 (0.055233)
0.26953 (0.030212)
In bee foraging the advantage shifts with memory even when the two endpoint slopes agree. In astronomical schedul-
ing an earlier reading can change both scores by the same amount. An invariant gain therefore has at least two
distinct explanations. The full grids distinguish a shift in overall performance from a change in how the intervention
works.
12.2
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(12)
The equivalence in eq. 12 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
12.3
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(13)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 13 holds regardless of
the probability that a particular pair goes missing.
The cover reports these omission counts under stress. The label “all” marks a comparison in which every contribution
favors the same arm.
A secondary sensitivity analysis subtracts a nonnegative multiple of the recovery difference from the oriented score
gain. Strict preference at every such weight requires a positive score gain and no increase in recovery loss. Across
the 60 study settings, the proposal meets this condition in 40 and the baseline in seven. Nine settings tie on both
endpoints. Only the three headway settings exhibit a strict tradeoff. The remaining case has zero score gain and a
recovery difference below machine precision at unit scale.
These calculations take the stored binary floating-point scores as exact rationals. In the telescope scheduling com-
parison, removing six selected pairs leaves a mean lead of about 10−19, negligible at the precision of the original
arithmetic. The exact count of seven should be read with that qualification.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
12.4
Which errors can survive independent code?
In an experiment with independently developed implementations, Knight and Leveson compared coincident failures
against the rate expected under independence [Knight and Leveson, 1986]. Their unit was a program executing a test
case. Here a shared case can already contain a mistake before either interpreter sees it. If the exporter substitutes
event time for release time, two impeccable replays can agree on an action that required information unavailable at
17

## Page 19

the deadline. A provenance graph can name their common input [World Wide Web Consortium, 2013]. Agreement
adds little evidence about that input.
The observed ties suggest a practical test. An evaluator that records only the final score cannot distinguish identical
decisions from different predictions that fall on the same side of an action threshold. In a future audit, draw cases
within each domain and assign the raw event history to one team and the exported observations to another. Give
both teams the same written eligibility rule. Independently adjudicate which observations were visible at the decision
time before revealing the scores. Include unchanged controls and cases with a release shifted just across the deadline.
Keep the adjudication team blind to the implementation.
Measure missed eligibility errors separately from missed scoring errors. Count false alarms on unchanged controls,
grouping repeated perturbations of a single history together. If reconstructing observations independently fails to
improve detection at a comparable false alarm rate, the proposed advantage of separating the observation pipeline
has failed its first test. Shared ambiguity in the written rule would then be a plausible source of agreement. A second
adjudication under a clarified rule would distinguish that explanation from shared code.
13
Reproduction and interpretation
13.1
Held-out comparison
The preassigned contrast in fig. 7 subtracts the mean for pinned from the mean for ancestry within matched worlds.
The endpoints measure incorrect decisions per audit. The ordered ledgers retain ties and the scores of the alternative
policies. Apparent differences across the opening figures and this comparison may reflect different environments or
different outcome definitions.
Figure 7: Mean incorrect decisions per audit across the held-out worlds. Lower values are preferred. The first two
rows form the paired comparison.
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
18

## Page 20

implications. Simulation accuracy, implementation fidelity and correspondence with observations require separate
checks.
The shared comparison of reports keeps decoder error separate from the cost of collecting observations. The com-
panion guide gives the derivations and the separate proofs. The implementation of each control remains in this
repository. A local rendering environment and the separate proof environment are required only for those additional
checks.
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
19

## Page 21

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Carlisle Adams, Pat Cain, Denis Pinkas, and Robert Zuccherato. Internet X.509 public key infrastructure time-stamp
protocol (TSP). RFC 3161, Internet Engineering Task Force, 2001.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
Tim Bray. The JavaScript object notation (JSON) data interchange format. Technical Report RFC 8259, Internet
Engineering Task Force, 2017.
Mike W.-L. Cheung. A guide to conducting a meta-analysis with non-independent effect sizes. Neuropsychology
Review, 29(4):387–396, 2019. doi: 10.1007/s11065-019-09415-6.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
John C. Knight and Nancy G. Leveson. An experimental evaluation of the assumption of independence in multiversion
programming. IEEE Transactions on Software Engineering, SE-12(1):96–109, 1986. doi: 10.1109/TSE.1986.631
2924.
Christian List, Christian Elsholtz, and Thomas D. Seeley. Independence and interdependence in collective decision
making: An agent-based model of nest-site choice by honeybee swarms. Philosophical Transactions of the Royal
Society B: Biological Sciences, 364(1518):755–762, 2009. doi: 10.1098/rstb.2008.0277.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Jakub Smékal and Daniel Ari Friedman. Generalized notation notation for active inference models. Zenodo, 2023.
doi: 10.5281/zenodo.7803328.
Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, and Justin Cappos. in-toto:
Providing farm-to-table guarantees for bits and bytes. In 28th USENIX Security Symposium, pages 1393–1410.
USENIX Association, 2019. URL https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias.
World Wide Web Consortium.
PROV-DM: The PROV data model.
W3c recommendation, World Wide Web
Consortium, 2013. URL https://www.w3.org/TR/prov-dm/. Edited by Luc Moreau and Paolo Missier.
Austin Wright, Henry Andrews, Ben Hutton, and Greg Dennis. JSON schema: A media type for describing JSON
documents. Technical Report draft-bhutton-json-schema-01, JSON Schema, 2022. URL https://json-schema.org
/draft/2020-12/json-schema-core.
20


---
*Extraction method: pymupdf*
