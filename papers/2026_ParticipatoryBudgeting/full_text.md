# Full Text: Participatory budgeting: whose priorities remain uncertain after the vote?

> Extracted from `gnn-domain-participatory-budgeting.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Participatory budgeting: whose priorities
remain uncertain after the vote?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25581002

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Design at a glance
Figure 1: Design at a glance: 20 Toulouse 2022 Pabulib district ballot sets (7,014 ballots, 199 projects); fixed
greedy-approval rule; synthetic ballot dropout at 50%, 70% and 85%; 100- or 200-query budgets; uniform versus
uncertainty-directed cell queries; and a sealed evaluator with evaluator-only small and rare preference groups.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Primary elicitation comparison
Figure 2: Primary setting (70% dropout, 200 queries): uniform versus uncertainty-directed exact allocation match,
Jaccard overlap and query yes rate across 20 districts with 95% t intervals on paired district differences.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Dropout and query-budget sensitivity
Figure 3: Exact allocation match under uniform and uncertainty-directed querying across four dropout and query-
budget settings (50%, 70% and 85% dropout at 200 queries; 70% dropout at 100 queries).
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Allocation and sealing gates
Figure 4: Allocation-rule and sealing gates: all 20 complete-ballot greedy allocations are budget-checkable, hidden-
ballot policy choices are invariant to replacing unqueried ballots, and public traces contain no unqueried hidden
approvals.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Design at a glance
1
2
Primary elicitation comparison
2
3
Dropout and query-budget sensitivity
3
4
Allocation and sealing gates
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
Data and fixed allocation rule . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Sealed view and synthetic missingness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Posterior estimator and evaluator groups . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Paired evaluation, sensitivity and receipts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8
Results
8
8.1
Allocation and sealing gates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Primary elicitation setting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Coverage and query-lift checks
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.4
Sensitivity across dropout and query budget . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.5
Evidence boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9
Discussion
10
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.2
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.3
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.4
Implications and next tests
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
9.5
Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10 Reproducibility
11
10.1 Environment and commands
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Evidence file map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.3 Claims, attribution and boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
5

## Page 7

5
Abstract
Context.
Participatory budgeting lets residents allocate a public budget by approving project bundles.
When
ballots are incomplete or only partially observed, a planner must decide which voter cells to query and whether the
resulting allocation still represents small or rare preference groups. Real ballot records with a fixed allocation rule
can be used to test elicitation policies under controlled missingness, while keeping the limits of one city and synthetic
dropout explicit.
Approach. We use all 20 Toulouse 2022 municipal participatory-budgeting ballot sets returned by Pabulib for
approval / greedy / non-experimental instances: 7,014 complete recorded ballots and 199 projects across 20 districts.
A fixed greedy approval rule ranks projects by approval total descending with project identifier as tie-break and funds
a project when its cost fits the remaining budget. A sealed evaluator hides ballot cells under synthetic Monte Carlo
dropout independent of vote contents and compares two policies at a fixed query budget: uniform, which queries
a random unrevealed cell, and uncertainty, which targets the project whose posterior funded status has highest
entropy. The bundle-aware empirical Bayes estimator forms posterior allocations from complete compatible observed
ballot patterns with Laplace smoothing.
Findings. In the primary setting (70% ballot dropout, 200 queries, eight paired replicates per district; 160 paired
worlds), uncertainty-directed querying raises exact allocation match from 0.700 to 0.769 (paired difference +0.06875,
95% interval [-0.005916, +0.143416]) and Jaccard overlap from 0.872 to 0.898 (difference +0.027, interval
[-0.008, +0.061]). Query yes rate is higher under uncertainty targeting (0.170 versus 0.241; difference +0.071,
interval [+0.023, +0.119]). Small-group and rare-group coverage-gap differences are near zero with intervals span-
ning zero, so the pilot finds no clear evidence of differential underrepresentation under its evaluator-defined groups.
Scope. One city/year (Toulouse 2022), synthetic ballot dropout that is not observed election abstention, evaluator-
defined groups from complete ballots, and no voter demographics, nonparticipant sampling frame or real query
cost. Coverage gaps compare estimated allocations with the complete-ballot reference allocation, not a normative
representation target. The allocation-match point estimate favors uncertainty targeting but the primary interval
includes zero, and the 100-query sensitivity is near null (-0.0125).
Outlook. The pilot provides a sealed, rule-checkable elicitation testbed for broader ballot sets and alternative group
definitions, without turning synthetic missingness into a claim about real election representation.
Keywords: participatory budgeting; preference elicitation; uncertainty sampling; Pabulib; group coverage; paired
districts; reproducibility
6
Introduction
Participatory budgeting allocates public funds through resident voting over candidate projects. When ballots are
only partially observed, a planner faces an elicitation problem: which additional comparisons or approvals should be
requested, and how close is the resulting allocation to the one that complete ballots would choose? A second question
is distributional: do elicitation choices change how well small preference groups or supporters of rare projects are
represented relative to the complete-ballot allocation?
This paper asks whose priorities remain uncertain after the vote in a controlled study of ballot elicitation.
It belongs to the Active Inference Institute GNN program’s GNN Research Study series, which converts program
proposals into verified local studies with explicit gates, receipts and scope boundaries. The Pabulib library provides
real participatory-budgeting ballot data and analysis tools [Stolicki et al., 2020, Faliszewski et al., 2023], making it
possible to anchor the study in recorded ballots rather than a purely synthetic preference generator. We use all 20
Toulouse 2022 municipal district ballot sets returned for approval / greedy / non-experimental instances.
Research questions. (1) Under a fixed greedy approval allocation rule and sealed synthetic ballot dropout, does an
uncertainty-directed cell-query policy improve exact allocation match, Jaccard overlap and query eﬀiciency relative to
uniform querying at a fixed budget? (2) Do small preference groups and rare-project supporters experience different
coverage gaps under the two policies? (3) Are the complete-ballot allocations budget-checkable and are policy inputs
sealed from unqueried hidden ballots?
Contributions. First, we preserve and verify 20 raw Pabulib Toulouse 2022 ballot files with source URLs and SHA-
256 digests, covering 7,014 complete ballots and 199 projects. Second, we define a deterministic greedy approval
rule and check every complete-ballot allocation against its district budget. Third, we implement a sealed evaluator
that masks ballot cells under synthetic dropout and compares uniform and uncertainty-directed cell queries with
6

## Page 8

a bundle-aware posterior over observed ballot patterns. Fourth, we report paired district-level effects, sensitivity
across dropout rates and query budgets, and evaluator-only group coverage checks while keeping empirical and
population-representation claims out of scope.
6.1
Relation to prior work
Participatory-budgeting research has developed data formats, libraries and comparative analyses around real munic-
ipal ballots [Stolicki et al., 2020, Faliszewski et al., 2023]. Our study uses those ballots as a fixed data substrate and
does not propose a new social-choice rule; the rule is fixed to greedy approval voting so that differences between poli-
cies reflect information gathering rather than rule choice. Missingness is synthetic Monte Carlo dropout independent
of vote contents, not observed abstention or non-participation.
The design follows simulation-study and preregistration practice: fixed rule, fixed masking generator, paired districts,
predefined interval definitions and reporting of null or interval- spanning-zero results [Morris et al., 2019, Nosek
et al., 2018]. Data provenance and software citation follow FAIR-data and software-citation guidance [Wilkinson
et al., 2016, Smith et al., 2016]. The study is registered within the program’s GNN and active-inference ontology
vocabulary [Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a], while all numerical claims are bound
to executable evidence.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Data
20 Toulouse 2022 Pabulib districts; 7,014 complete
ballots; 199 projects
Allocation rule
greedy approval: approval total descending, project id
ascending; budget check
Missingness
synthetic ballot dropout independent of votes; rates
50%, 70%, 85%
Policies
uniform unrevealed cell vs uncertainty-targeted project
cell
Primary setting
70% dropout, 200 queries, 8 paired replicates per
district (160 paired worlds)
Intervals
two-sided 95% t interval across 20 district-level paired
differences
Group checks
evaluator-only small preference groups (≤2 voters) and
rare-project supporters
The remainder describes the data, allocation rule, estimator and sealed evaluator (Section 2), reports primary,
sensitivity and group results (Section 3), discusses validity boundaries and next tests (Section 4), and records the
reproduction protocol and claim register (Section 5).
7
Methods
7.1
Data and fixed allocation rule
The study uses all 20 Toulouse 2022 municipal participatory-budgeting ballot sets returned by Pabulib for approval
/ greedy / non-experimental instances, with 8–30 projects and 80–1200 votes per district. The raw files are byte-
preserved under data/pabulib/ with URLs and SHA-256 digests in data/source.json; together they contain 7,014
complete recorded ballots and 199 projects (19 districts have 10 projects and district 9 has 9). Each ballot lists
approved project identifiers.
The allocation rule is fixed before simulation: greedy approval voting ranks projects by approval total descending
with project_id ascending as a deterministic tie-break, funds a project when its cost fits the remaining budget,
and otherwise continues scanning. Every complete-ballot reference allocation is recomputed and checked against its
budget in evidence/allocation-checks.json.
7

## Page 9

7.2
Sealed view and synthetic missingness
Policies receive only a MaskedView containing complete observed ballots, hidden flags, revealed cells, public project
costs and the query budget. Complete ballots and evaluator-only group labels stay behind the runner. Synthetic
missingness is Monte Carlo ballot dropout independent of vote contents: the masking generator receives only the
voter count, mask rate and seed. This is not a model of observed election abstention or of nonparticipants.
At each query, a policy selects an unrevealed cell defined by a hidden voter and project. The uniform policy samples
uniformly among unrevealed cells; the uncertainty policy samples a random unrevealed cell in the project whose
posterior funded status has highest entropy, with ties broken by a Bernoulli variance proxy and then smaller project
identifier. Both policies use the same query budget and masking draws.
7.3
Posterior estimator and evaluator groups
The bundle-aware empirical Bayes estimator treats observed complete ballot patterns as a predictive pool. Hidden
voters are represented by observed patterns matching every revealed cell, with a maximum-matching fallback when
none exists, and Laplace +1/+2 smoothing applied per project. Posterior allocation draws sample complete compatible
observed ballots to retain within-ballot approval correlations, and the greedy rule is recomputed on each draw.
Exact match is the fraction of posterior allocations equal to the complete-ballot allocation; Jaccard overlap measures
allocation similarity; query yes rate records the share of queried cells answered yes.
Evaluator-only group labels are defined from complete ballots and never passed to policies: small preference groups
are exact approval-pattern groups with at most two voters; rare projects are the lowest quartile of projects by
complete approval count; rare-project supporters approve at least one rare project. Coverage gaps are signed as
complete-allocation coverage minus estimated- allocation coverage, so positive values mean the estimated allocation
covers a group less than the complete-ballot reference. Query lift is the query share directed to a group divided by
that group’s hidden-voter share, with one indicating proportional querying.
7.4
Paired evaluation, sensitivity and receipts
The primary setting uses 70% ballot dropout, a 200-query budget and eight paired replicates per district (160
paired worlds). Sensitivity settings vary dropout (50%, 85% at 200 queries) and query budget (100 queries at 70%
dropout). Intervals are two-sided 95% t intervals over the 20 district-level paired differences (degrees of freedom 19).
All numerical statements trace to data/measurements.json, regenerated deterministically from committed evidence.
The manuscript is built with the pinned Template rendering checkout; sh run.sh paper verifies committed evidence,
regenerates figures and measurements, renders PDF and self-contained HTML, validates outputs and writes a portable
offline edition and receipt.
8
Results
8.1
Allocation and sealing gates
All 20 complete-ballot greedy allocations are budget-checkable, and every policy sees only a masked view. Unit tests
verify that policy choices before a query are invariant to replacing all hidden ballots and that public traces contain
no unqueried hidden approvals fig. 4. The 20 districts contain 7,014 complete recorded ballots and 199 projects.
8.2
Primary elicitation setting
In the primary setting (70% ballot dropout, 200 queries, eight paired replicates per district), uncertainty-directed
querying has higher point estimates for allocation agreement than uniform querying fig. 2. Exact allocation match
rises from 0.700 to 0.769 (difference +0.06875, 95% interval [-0.005916, +0.143416]), and Jaccard overlap rises
from 0.872 to 0.898 (difference +0.027, interval [-0.008, +0.061]). Both intervals include zero across the 20
paired district differences. Query yes rate is higher under uncertainty targeting: 0.170 versus 0.241, difference
+0.07125 with interval [+0.023, +0.119].
8

## Page 10

Table 1: Primary setting summary across 20 districts under 70% dropout and 200 queries.
Metric
Uniform
Uncertainty
Difference (U minus
uniform)
95% interval
Exact allocation
match
0.700
0.769
+0.06875
−0.005916, +0.143416
Jaccard overlap
0.872
0.898
+0.02670
−0.007529, +0.060937
Query yes rate
0.170
0.241
+0.07125
+0.023022, +0.119478
Small-group
coverage gap
-0.011
-0.012
-0.0014
−0.0111, +0.0083
Rare-group
coverage gap
-0.0269
-0.0275
-0.0007
−0.0223, +0.0210
Small-group
query lift
0.990
0.988
-0.0026
−0.0464, +0.0413
Rare-group
query lift
0.990
0.996
+0.0056
−0.0737, +0.0849
8.3
Coverage and query-lift checks
Coverage gaps are signed as complete-allocation coverage minus estimated-allocation coverage. Small-group and
rare-group coverage-gap differences are near zero and all intervals span zero fig. 4. Small-group coverage is -0.011
under uniform and -0.012 under uncertainty; rare-group coverage is -0.0269 under uniform and -0.0275 under
uncertainty. Small-group query lift is 0.990 versus 0.988 and rare-group query lift is 0.990 versus 0.996; both
are near proportional querying, with intervals spanning zero. These checks do not show differential small- group
or rare-group underrepresentation in this pilot; negative coverage gaps mean the estimated allocation covers these
groups slightly more than the reference allocation, not less, and Laplace smoothing may contribute to that direction.
8.4
Sensitivity across dropout and query budget
The allocation-match point estimate favors uncertainty-directed elicitation at 200 queries across the 50%, 70% and
85% dropout settings, but the 100-query sensitivity is near null fig. 3. At 50% dropout, exact match is 0.8125 under
uniform versus 0.8625 under uncertainty (difference +0.05, interval [-0.022, +0.122]). At 85% dropout, exact
match is 0.65 versus 0.70 (difference +0.05, interval [-0.011, +0.111]). At 70% dropout with 100 queries, exact
match is 0.7125 versus 0.70 (difference -0.0125, interval [-0.059, +0.034]).
9

## Page 11

8.5
Evidence boundary
These results describe one city and year with synthetic ballot dropout independent of vote contents, evaluator-defined
groups, no demographics, no nonparticipant sampling frame and no real query costs. They support a conditional
statement about elicitation eﬀiciency under a fixed rule and masking generator; they do not establish causal effects
of voting rules or population representation.
9
Discussion
9.1
What the evidence supports
In all 20 Toulouse 2022 Pabulib district ballot sets, complete-ballot greedy approval allocations are budget-checkable
and the sealed evaluator prevents unqueried hidden ballots from entering policy inputs. Under 70% synthetic ballot
dropout and a 200-query budget, uncertainty-directed querying improves point estimates for exact allocation match
and Jaccard overlap relative to uniform querying, and significantly raises the query yes rate. However, the allocation-
match interval includes zero across the 20 district differences, and the 100-query sensitivity is essentially null. The
honest summary is therefore conditional: targeted querying is eﬀicient in query yes rate and has favorable point
estimates, but this pilot does not establish a reliable allocation-match benefit under every masking and budget
condition.
The coverage checks are similarly bounded. Small-group and rare-group coverage-gap differences are near zero with
intervals spanning zero, and query lifts are near one. This pilot finds no clear evidence of differential small-group or
rare-group underrepresentation under its evaluator-defined groups. Coverage gaps compare an estimated allocation
with the complete-ballot reference allocation under the same fixed rule; they are not a normative representation
target and do not include nonparticipants.
9.2
Relation to prior work and program context
Pabulib provides a shared library of real participatory-budgeting ballot sets and tools for data-driven analysis [Stolicki
et al., 2020, Faliszewski et al., 2023]. We use its Toulouse 2022 districts as a fixed substrate and keep the allocation
rule and missingness generator transparent so that elicitation effects are not confused with rule choice or observed
turnout. The study adds a sealed-view control and paired district analysis to the program’s GNN Research Study
series.
The design follows simulation-study and preregistration discipline: fixed rule, predefined estimands, paired districts
and all sensitivity conditions retained [Morris et al., 2019, Nosek et al., 2018]. Data and software provenance follow
FAIR and software-citation practice [Wilkinson et al., 2016, Smith et al., 2016], and the study is registered in
the program’s GNN and active-inference ontology vocabulary [Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. All numerical claims are registry-bound to committed evidence rather than hand-entered into the
manuscript.
9.3
Threats to validity and limitations
• Single city and year. All 20 districts are from Toulouse 2022; ballot structures, project costs and participation
patterns may differ elsewhere.
• Synthetic missingness. Ballot dropout is independent Monte Carlo masking, not observed abstention, spoiled
ballots or non-participation. It cannot identify real turnout or representation effects.
• Evaluator-defined groups. Small preference groups and rare-project supporters are defined from complete
ballots and evaluator-only; they are not demographic groups and have no population sampling frame.
• Allocation rule scope. The greedy approval rule is fixed and simple; results may differ under proportional,
Knapsack or other rules, and this study makes no causal claim about rule effects.
• Query-cost abstraction. Queries cost one cell from a fixed budget; real elicitation has heterogeneous respon-
dent burden, fatigue and nonresponse.
• Estimator assumptions. The bundle-aware empirical Bayes posterior uses observed complete ballot patterns
and Laplace smoothing; smoothing can affect coverage-gap sign and posterior allocation concentration.
10

## Page 12

9.4
Implications and next tests
For participatory-budgeting tooling, the pilot suggests that uncertainty-targeted questions can increase informative
yes/no answers and may improve allocation agreement, but claims should be conditioned on dropout and query
budget. Tools should expose both allocation agreement and group- coverage diagnostics, and should label synthetic
missingness clearly rather than presenting it as observed abstention.
Next tests should (1) replicate across cities and years with permitted Pabulib instances; (2) compare elicitation
policies under alternative allocation rules with rule choice held fixed; (3) introduce respondent-burden models and
nonresponse separately from value uncertainty; (4) define group coverage with transparent normative criteria and
community input; and (5) evaluate whether adaptive querying changes representation when nonparticipants have a
documented sampling frame.
9.5
Conclusion
A sealed ballot-elicitation pilot on all 20 Toulouse 2022 Pabulib districts shows that uncertainty-directed queries raise
query yes rate and yield favorable but interval-spanning point estimates for allocation agreement at 200 queries, with
near-zero coverage-gap differences and no clear evidence of differential small-group or rare-group underrepresentation.
The result is a bounded, reproducible testbed for elicitation and group-coverage diagnostics, not a population-
representation or causal voting-rule claim.
10
Reproducibility
10.1
Environment and commands
Use Python 3.14 or 3.15 from the repository root and run checks under both interpreters:
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh verify
PYTHON=python3.15 sh run.sh evidence
sh run.sh check runs the 36 pilot unit tests and publication metadata checks.
sh run.sh verify checks the
evidence manifest and replays the full evidence grid in a temporary directory, requiring byte-for-byte equality; on the
original host this takes several minutes because posterior draws dominate runtime. sh run.sh evidence performs
fast committed-evidence and data-source manifest hash verification without rewriting evidence. sh run.sh paper
builds the manuscript with TEMPLATE_ROOT pointing at the pinned Template checkout whose Git tree is 30248e87
22ff73227b3c090829a57e913ef517f6; the wrapper verifies the renderer tree, checks evidence, regenerates data/
measurements.json and figures, renders PDF and HTML, validates outputs and writes the offline edition and
receipt.
10.2
Evidence file map
Table 2: Evidence map from reported claims to local records and scope.
File
Role
Scope
data/source.json
Pabulib provenance with URLs,
retrieval metadata, parsed district
metadata and SHA-256 digests
20 raw Toulouse 2022 .pb files
evidence/protocol.json
Fixed data, allocation rule,
estimator, evaluator group and grid
definitions
Fixed study protocol
evidence/allocation-checks.
json
Complete-ballot greedy allocations
and budget checks
All 20 districts
evidence/world-results.json
All policy-world rows
800 rows across settings and policies
evidence/analysis.json
District-level paired summaries,
intervals and primary/sensitivity
summaries
All reported results
11

## Page 13

File
Role
Scope
evidence/district-summary.csv
District-level summary table
20 districts
evidence/sample-traces.json
Two public traces for district 20
with no unqueried hidden ballots
Sealing demonstration
evidence/report.md
Human-readable generated tables
and interpretation boundary
Supporting summary
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical local pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs
and test inventory under verification/. The paper receipt is paper/receipt.json; it records page count, figure
count, offline HTML digest, PDF digest, source revision, release status and evidence manifest digest. The tracked
manuscript artifacts are paper/gnn-domain-participatory-budgeting.pdf and .html.
10.3
Claims, attribution and boundaries
Every numerical statement in the manuscript traces to data/measurements.json, generated deterministically by
scripts/register.py from committed evidence files; the Template evidence registry validates strict numeric claims
and figure references against these records. docs/claims.md summarizes the claim-to-evidence map. Raw Pabulib
files were retrieved from pabulib.org on 2026-12-22 and are byte-preserved with attribution to Faliszewski et al. and
Stolicki et al. [Stolicki et al., 2020, Faliszewski et al., 2023]. Software and data provenance follow citation and FAIR-
data practice [Smith et al., 2016, Wilkinson et al., 2016].
This is a public research preprint: the version DOI is 10.5281/zenodo.25581002, the concept DOI is 10.5281/zen-
odo.25581001, the source release is v2026.12.23, and no peer review is implied. The historical pilot receipt records
the pilot state before publication preparation; the current receipt is regenerated from the same committed evidence
and code during the manuscript build. All findings remain bounded by the synthetic dropout, fixed rule, evaluator-
defined groups and single city/year described in docs/review.md.
12

## Page 14

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Piotr Faliszewski, Jarosław Flis, Dominik Peters, Grzegorz Pierczyński, Piotr Skowron, Dariusz Stolicki, Stanisław
Szufa, and Nimrod Talmon. Participatory budgeting: Data, tools and analysis. In Proceedings of the Thirty-
Second International Joint Conference on Artificial Intelligence (IJCAI-23), pages 2667–2674. International Joint
Conferences on Artificial Intelligence Organization, 2023. doi: 10.24963/ijcai.2023/297.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Dariusz Stolicki, Stanisław Szufa, and Nimrod Talmon. Pabulib: A participatory budgeting library, 2020. URL
https://pabulib.org/.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
13


---
*Extraction method: pymupdf*
