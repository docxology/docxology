# Full Text: Auctions and preference discovery: how many bundle valuations must a market ask for?

> Extracted from `gnn-domain-auctions.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Auctions and preference discovery: how
many bundle valuations must a market ask
for?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25581516

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Design at a glance
Figure 1: Design at a glance: three goods, two bidders and seven bundles per bidder; 64 seeded instances in each of
additive, complements and substitutes families; exact 8-split oracle cross-checked against 27 assignments; and three
truthful-query policies under a shared query budget.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Welfare gap at four queries
Figure 2: Welfare gap at four truthful bundle queries for random, uncertainty-directed and regret-directed elicitation
across additive, complements and substitutes families; apart from the complements regret trade-off, value-directed
policies reduce gap versus random.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Query-budget trajectories
Figure 3: Mean welfare gap across query budgets 0 to 14 for each valuation family and policy; uncertainty-directed
elicitation reaches near-zero gap earlier in complements and additive families, while all policies converge to exact
revelation at full budget.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Oracle and gate verification
Figure 4: Oracle and gate verification: all 192 instances match the independent 27-assignment oracle, every policy
reaches exact split at full revelation, and query paths contain no duplicates.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Design at a glance
1
2
Welfare gap at four queries
2
3
Query-budget trajectories
3
4
Oracle and gate verification
4
5
Abstract
6
6
Introduction
6
6.1
Relation to prior work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Design at a glance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
7
7.1
Instance generator and valuation families
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Exact oracle and independent cross-check
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.3
Sealed truthful-query protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Query policies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
Paired evaluation and receipts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8
Results
8
8.1
Gate and oracle verification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Welfare gap at four queries
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
The complements trade-off . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.4
Evidence boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Discussion
9
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.2
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.3
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.4
Implications and next tests
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.5
Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
10 Reproducibility
10
10.1 Environment and commands
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
10.2 Evidence file map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
10.3 Claims, provenance and boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5

## Page 7

5
Abstract
Context. Combinatorial auctions allocate indivisible goods when bidders value bundles non-additively. Eliciting
every bundle valuation is costly, so a market needs to choose which bundle valuations to ask for and how many
queries are enough. Small instances with an exact oracle make it possible to measure the welfare cost of partial
information without confusing optimizer error with ill-posed scoring.
Approach. We construct 192 synthetic instances with three indivisible goods, two bidders and seven nonempty
bundles per bidder, 64 seeded instances in each of three valuation families: additive, complements and substitutes.
An exact oracle enumerates all eight splits of the goods and is independently cross-checked against all 27 assignments
of each good to bidder 1, bidder 2 or unallocated. Three truthful-query policies — random, uncertainty-directed
under an additive Bayesian surrogate and one-step worst-case regret — reveal one sealed valuation per query across
fixed budgets up to full revelation. The primary outcome is welfare gap: oracle welfare minus the true welfare of the
allocation chosen from posterior means.
Findings. The independent oracle check agrees on all 192 instances, full revelation recovers the exact split for every
policy and instance, and query paths contain no duplicate cells. At four truthful bundle queries, uncertainty-directed
elicitation lowers mean welfare gap relative to random in every family: additive 2.016 versus 7.781, complements
7.266 versus 21.750 and substitutes 4.578 versus 8.328. Under complements, however, one-step regret is worse
than uncertainty at four queries (14.312 versus 7.266; paired difference +7.047, 95% interval [+2.167, +11.927]),
exposing a misspecified-surrogate trade-off even though both value-directed policies reach tolerance and exact splits
with fewer queries than random.
Scope. Three goods, two bidders, synthetic seeded valuation generators and truthful queries only. No strategic
bidding, incentive compatibility, equilibrium or empirical auction claim is made. Full valuation tables are locally
regenerable from published seeds; the sealed interface is an interface control, not a blind custodian. The additive
Bayesian surrogate is deliberately misspecified for complements and substitutes.
Outlook. Exact-oracle small instances provide a testing ground for elicitation policies before strategic-response
models or larger exchange networks are introduced.
Keywords: combinatorial auctions; preference elicitation; value of information; exact oracle; paired simulation;
reproducibility
6
Introduction
A combinatorial auction must choose an allocation without knowing every bidder’s value for every bundle. Asking for
another bundle valuation can reduce welfare risk, but each query consumes attention and time. The design question
is therefore sequential: which bundle should be queried next, and when has the market asked enough? Answering it
requires a scoring rule that separates the quality of an allocation under partial information from the computational
diﬀiculty of optimizing it.
This paper studies how many bundle valuations a market must ask for in small instances where an exact
oracle can score every policy. It belongs to the Active Inference Institute GNN program’s GNN Research Study
series, which turns program proposals into verified local studies with explicit gates, receipts and scope boundaries.
Standard combinatorial-auction test suites provide a natural reference point for instance structure and benchmark
discipline [Leyton-Brown and Shoham, 2005]. Here we keep the instance space deliberately small — three goods,
two bidders and seven nonempty bundles per bidder — so that optimal welfare can be enumerated and the cost of
partial revelation measured directly.
Research questions. (1) Can an exact eight-split oracle be independently cross-checked against all 27 assignments
of each good to bidder 1, bidder 2 or unallocated on every generated instance? (2) At a fixed small query budget, do
uncertainty-directed and regret-directed bundle queries reduce welfare gap relative to random queries across additive,
complements and substitutes families? (3) Where do the two value-directed policies disagree, and what does that
imply for misspecified surrogate models?
Contributions. First, we provide a deterministic generator and exact oracle for 64 seeded instances in each of
three valuation families, with all 192 instances cross-checked by an independent enumeration. Second, we define a
sealed truthful-query interface in which policies see only a partial valuation view and reveal one cell per query; full
valuation tables stay with the generator and evaluator. Third, we compare random, uncertainty-directed and regret-
6

## Page 8

directed policies at matched budgets and report full paired intervals, including the complements trade-off. Fourth,
we document the release boundary: truthful queries only, no strategic incentives and no empirical auction claim.
6.1
Relation to prior work
Combinatorial-auction research studies winner determination, bidding languages, valuation representations and test
suites [Leyton-Brown and Shoham, 2005]. Our study does not propose a new clearing algorithm or bidding language;
it isolates the value of query selection in a tiny exact-oracle setting where welfare loss can be attributed to missing
bundle information rather than solver approximation. The additive Bayesian surrogate used for uncertainty and
regret is intentionally simple; in complements and substitutes families it is misspecified, which makes the comparison
a test of policy robustness as well as value of information.
The design follows simulation-study and preregistration practice: fixed instance seeds, explicit estimands, paired com-
parisons on the same instances and complete reporting of negative trade-offs [Morris et al., 2019, Nosek et al., 2018].
Data and software provenance are recorded through the repository, manifest and citation metadata [Wilkinson et al.,
2016, Smith et al., 2016]. The study also participates in the program’s GNN and active-inference ontology vocabulary
[Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a], while its evidence remains executable Python.
6.2
Design at a glance
The design is summarized in fig. 1.
Element
Choice
Instance space
3 indivisible goods, 2 bidders, 7 nonempty bundles per
bidder, 14 query cells
Families
additive, complements, substitutes; 64 seeded instances
each (192 total)
Oracle
enumerate 8 splits; cross-check 27 assignments; tie-break
smaller split bitmask
Query semantics
truthful sealed valuation of one unrevealed (bidder,
bundle) cell
Policies
random, uncertainty-directed additive surrogate,
one-step worst-case regret
Scoring
welfare gap at budgets 0, 2, 4, 6, 8, 10, 12, 14; tolerance
max(1, 2% oracle)
The remainder describes the generator, oracle and policies (Section 2), reports family and budget results (Section
3), discusses validity boundaries and next tests (Section 4), and records the reproduction protocol and claim register
(Section 5).
7
Methods
7.1
Instance generator and valuation families
Each instance has three indivisible goods, two bidders and seven nonempty bundles per bidder, giving 14 sealed
valuation cells. Seeded generators produce 64 instances for each of three families. For each bidder, item base values
are drawn from a fixed integer range; the additive family sums item values, the complements family adds positive pair
and triple synergies, and the substitutes family applies small overlap penalties that preserve monotonicity. Generator
seeds, parameters and family definitions are pinned in auction_study/config.py and evidence/protocol.json.
7.2
Exact oracle and independent cross-check
For each instance the oracle enumerates all eight splits of the three goods between the two bidders and maximizes the
sum of bidder values, with ties broken by the smaller split bitmask. As an independent check, a second enumeration
assigns each good to bidder 1, bidder 2 or leaves it unallocated across all 27 assignments and verifies that the
maximum welfare matches the eight-split oracle. This check covers every one of the 192 instances and is retained in
evidence/oracle-checks.json.
7

## Page 9

7.3
Sealed truthful-query protocol
A policy receives a partial view containing only observed bundle valuations and the fixed query budget. Each query
selects an unrevealed (bidder, bundle) cell and reveals its sealed true valuation. Query paths must not repeat a
cell and must stop at the declared budget or full revelation. The evaluator chooses an allocation from posterior-mean
bundle values and scores it against the true oracle allocation. Welfare gap is oracle welfare minus the true welfare of
that chosen allocation, constrained to be non-negative; tolerance is max(1 unit, 2% of oracle welfare). At full
revelation every policy can recover the exact split.
7.4
Query policies
• Random: selects uniformly among unrevealed cells.
• Uncertainty-directed: fits an additive Bayesian linear surrogate with item prior standard deviation 60 and
observation standard deviation 12, then queries the cell with highest posterior predictive standard deviation
for its bundle value.
• Regret-directed: takes the posterior-mean allocation as the incumbent and estimates one-step worst-case
welfare regret when one bundle value is perturbed by ±1.96 posterior predictive standard deviations; it queries
the cell with largest possible regret.
Both value-directed policies therefore use the same additive surrogate, which is correctly specified for additive in-
stances and misspecified for complements and substitutes. This is a deliberate stress test of the policy–model pair,
not a claim that either policy is optimal for non-additive valuations.
7.5
Paired evaluation and receipts
All three policies run on the same 64 instances in each family at every fixed budget, and paired differences are
reported with two-sided 95% t intervals across the 64 paired instances. The study records gate checks, query paths,
oracle cross-checks and paired summaries. The manuscript is built with the pinned Template rendering checkout;
sh run.sh paper verifies committed evidence, regenerates the measurement registry and figures, renders PDF and
self-contained HTML, validates outputs and writes a portable offline edition with a page and digest receipt.
8
Results
8.1
Gate and oracle verification
All 192 instances were generated (64 per valuation family). The exact eight-split oracle matches the independent
27-assignment enumeration on every instance (oracle_independent_match true; oracle welfare check true). Every
policy and instance recovers the exact split under full revelation, and query paths contain no duplicate cells fig. 4.
8.2
Welfare gap at four queries
At four truthful bundle queries, uncertainty-directed elicitation has lower mean welfare gap than random in all three
families fig. 2. In the additive family the gap is 2.016 for uncertainty and 2.375 for regret versus 7.781 for random.
In the complements family uncertainty reaches 7.266 versus 21.750 for random, while regret reaches 14.312. In the
substitutes family uncertainty reaches 4.578 versus 8.328 for random and 3.969 for regret.
Table 1: Mean welfare gap at four truthful bundle queries across 64 paired instances per family.
Family
Random gap at q=4
Uncertainty gap at q=4
Regret gap at q=4
Additive
7.781
2.016
2.375
Complements
21.750
7.266
14.312
Substitutes
8.328
4.578
3.969
The paired reductions versus random at four queries are -5.766 (95% interval [-8.420, -3.112]) for uncertainty in
additive instances, -14.484 ([-20.926, -8.043]) in complements and -3.750 ([-6.670, -0.830]) in substitutes.
Regret versus random is also negative in all three families at four queries (-5.406, -7.438 and -4.359 respectively).
8

## Page 10

8.3
The complements trade-off
Although both value-directed policies reach tolerance and exact splits with fewer mean queries than random under
complements (0.531 and 0.516 queries to tolerance versus 2.781), they differ sharply in welfare gap at four queries.
Under complements, regret is worse than uncertainty by +7.047 (95% interval [+2.167, +11.927]). This is the
clearest evidence of surrogate misspecification: one-step regret can over-focus on defending a high-synergy incumbent
split while uncertainty-directed queries spread information across bundle values.
The paired differences for queries-to-tolerance and queries-to-exact versus random span zero in additive and sub-
stitutes families, while complements shows strong reductions. Across longer budgets, all policies converge toward
exact revelation fig. 3; by the full 14-query budget every policy attains exact split on every instance, so the practical
question is how much welfare gap remains at small budgets.
8.4
Evidence boundary
These results describe seeded synthetic instances with three goods, two bidders and truthful queries. They establish
that query selection can reduce welfare gap under an exact oracle and that surrogate misspecification can reverse the
ranking between value-directed policies. They do not establish strategic bidding outcomes, incentive compatibility,
equilibrium behavior or empirical auction performance.
9
Discussion
9.1
What the evidence supports
In a three-good, two-bidder combinatorial-auction setting with an exact oracle, four truthful bundle queries directed
by uncertainty or one-step regret reduce mean welfare gap relative to random allocation in all three valuation families.
The effect is largest under complements, where random queries leave a gap of 21.750 and uncertainty-directed queries
leave 7.266. This supports the value of targeted bundle elicitation at small query budgets even when the surrogate
model is simple.
The study also finds a clear trade-off between the two value-directed policies. Under complements, regret-directed
querying performs worse than uncertainty at four queries (+7.047, 95% interval [+2.167, +11.927]), even though
both reach tolerance and exact splits with fewer mean queries than random. The additive surrogate is misspecified
in this family, and one-step worst-case regret can spend queries defending a high-synergy incumbent split instead of
reducing broad value uncertainty. Reporting both metrics — queries-to-tolerance and welfare gap at fixed budgets
— is therefore essential: a policy can look eﬀicient to reach a tolerance while leaving larger expected welfare loss at
intermediate budgets.
9.2
Relation to prior work and program context
Combinatorial-auction test suites typically specify instance generators, valuation families and evaluation protocols
for comparing algorithms [Leyton-Brown and Shoham, 2005]. We reuse that structure at a tiny scale where exact
enumeration is possible, and focus on the information-acquisition side of auction design rather than winner determi-
nation. The sealed truthful-query interface keeps the oracle and full valuations with the evaluator, so policies can
be compared on equal information without claiming a secure multi-party implementation.
The study follows simulation-study practice by pre-defining families, seeds, budgets, paired instances and intervals,
and by retaining negative results [Morris et al., 2019, Nosek et al., 2018]. It is also registered in the program’s
GNN and ontology vocabulary [Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a], with executable
evidence and reproducible receipts [Wilkinson et al., 2016, Smith et al., 2016]. The value of information in this study
is measured by exact procedural regret; it is not a claim about strategic bidding behavior.
9.3
Threats to validity and limitations
• Scale. Three goods and two bidders with seven bundles per bidder is a minimal exact-oracle setting. Larger
exchange networks with many goods, bidders, complements and substitutes may change both surrogate speci-
fication and query policy rankings.
9

## Page 11

• Truthful queries only. Policies receive truthful sealed values; strategic responses, misreporting and incentive
compatibility are not modeled. A truthful-query policy ranking does not establish incentive compatibility or
equilibrium outcomes.
• Surrogate misspecification. Both uncertainty and regret policies use an additive Bayesian linear surro-
gate. Complements and substitutes are deliberately out-of-model families, and the regret policy’s worst-case
perturbation is a heuristic significance interval rather than an optimal robust decision rule.
• Sealed boundary. The sealed interface is a local software control that keeps full values out of policy code
during evaluation; full valuation tables are regenerable from published seeds and this is not a blind custodian
or cryptographic commitment scheme.
• Statistical scope. Intervals reflect paired variability across 64 synthetic instances per family, not a population
of real auctions or bidder populations.
9.4
Implications and next tests
For market design, the result suggests that elicitation policy and surrogate model should be evaluated together: a
policy that is effective under an additive surrogate may underperform under complementarities even when it reaches
tolerance quickly. Next tests should (1) expand to larger instance families and multi-item exchange networks; (2)
evaluate richer value models for complementarities and substitutes; (3) introduce strategic-response models separately
and test incentive properties without conflating them with truthful value of information; and (4) compare query
policies at matched computation and welfare budgets rather than query count alone.
9.5
Conclusion
An exact-oracle combinatorial-auction pilot shows that four truthful bundle queries selected by uncertainty or one-step
regret beat random querying on welfare gap across additive, complements and substitutes families, while exposing a
complements trade-off where regret underperforms uncertainty under a misspecified additive surrogate. The result is
a bounded, reproducible reference point for preference-elicitation design, not an empirical or incentive-compatibility
claim.
10
Reproducibility
10.1
Environment and commands
Use Python 3.14 or 3.15 from the repository root and run the checks under both interpreters:
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh verify
PYTHON=python3.15 sh run.sh evidence
sh run.sh check runs the 24 pilot unit tests and the publication metadata checks. sh run.sh verify checks the
evidence manifest and deterministically replays all six evidence files in a temporary directory, requiring byte-for-byte
equality. sh run.sh evidence performs fast committed-evidence hash verification without rewriting evidence. sh
run.sh paper builds the manuscript with TEMPLATE_ROOT pointing at the pinned Template checkout whose Git tree
is 30248e8722ff73227b3c090829a57e913ef517f6; the wrapper verifies the renderer tree, checks evidence, rebuilds
data/measurements.json and figures, renders PDF and HTML, validates outputs and writes the offline edition and
receipt.
10.2
Evidence file map
Table 2: Evidence map from reported claims to local records and scope.
File
Role
Scope
evidence/protocol.json
Instance space, oracle, policy,
scoring and sealed-boundary
definitions
Fixed study protocol
10

## Page 12

File
Role
Scope
evidence/oracle-checks.json
Exact eight-split oracle and
independent 27-assignment
cross-check per instance
192 instances
evidence/instance-results.json
Per-instance policy query paths and
scores
192 instances × 3 policies
evidence/analysis.json
Family summaries, paired
differences, intervals and gate checks
All reported results
evidence/sample-trace.json
Four-query partial sample trace
One instance; no full valuation table
evidence/report.md
Human-readable generated result
tables and boundary
Supporting summary
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical local pilot receipt is verification.json (schema gnn-research-study-verification/v1), with its
test log, study log, replay log and test index under verification/. The paper receipt is paper/receipt.json;
it records page count, figure count, offline HTML digest, PDF digest, source revision, release status and evidence
manifest digest. The tracked manuscript artifacts are paper/gnn-domain-auctions.pdf and .html.
10.3
Claims, provenance and boundaries
Every numerical statement in the manuscript traces to data/measurements.json, generated deterministically by
scripts/register.py from the committed evidence files; the Template evidence registry validates strict numeric
claims and figure references against these records. docs/claims.md summarizes the claim-to-evidence map. Software
and provenance practice follows citation and FAIR-data guidance [Smith et al., 2016, Wilkinson et al., 2016].
This is a public research preprint: the version DOI is 10.5281/zenodo.25581516, the concept DOI is 10.5281/zen-
odo.25579822, the source release is v2026.12.23.1, and no peer review is implied. The historical pilot receipt in
verification.json records the pilot state before publication preparation; the current receipt is regenerated from
the same committed evidence and code during the manuscript build. All findings remain bounded by the synthetic
small-instance, truthful-query protocol and limitations in docs/review.md.
11

## Page 13

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Kevin Leyton-Brown and Yoav Shoham. A test suite for combinatorial auctions. In Combinatorial Auctions, pages
451–478. The MIT Press, 2005. doi: 10.7551/mitpress/9780262033428.003.0019.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
12


---
*Extraction method: pymupdf*
