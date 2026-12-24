# Full Text: Manufacturing and quality control: where is an inspection worth the delay?

> Extracted from `gnn-domain-manufacturing.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Manufacturing and quality control: where is
an inspection worth the delay?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580539

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Design at a glance
Figure 1: Design at a glance for this study: data anchor, mechanism, comparison and gate checks.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Primary comparison
Figure 2: Primary comparison from the committed evidence summary for this study.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Secondary comparison
Figure 3: Secondary or sensitivity comparison from the committed evidence summary.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Gate checks
Figure 4: Gate checks and evidence verification summary for the committed local pilot.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Design at a glance
1
2
Primary comparison
2
3
Secondary comparison
3
4
Gate checks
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
8
Results
8
8.1
Gate checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Configuration summaries (mean over 4 mixes; escaped defects per mix) . . . . . . . . . . . . . . . . . .
8
8.3
Matched tardiness budget comparison
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.4
Known schedule replay (development mix, independent scenario) . . . . . . . . . . . . . . . . . . . . .
9
8.5
Interpretation boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Discussion
9
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.2
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.3
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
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
10.2 Evidence map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5

## Page 7

5
Abstract
Context.
Manufacturing and quality control: where is an inspection worth the delay?
This study addresses
Where is an inspection worth the delay? within the Active Inference Institute GNN program, field: Industrial
operations.
Approach. - Four pinned synthetic nine-job two-machine permutation flow-shop mixes (mix 0 development; mixes
1–3 held out), three named supplier batches per mix (M{mix}-B{0..2}, 3 jobs each), processing times/due dates fixed
separately from a latent batch-defect layer. - Two defect scenarios sharing the same batch-risk rotation (0.15, 0.50,
0.80): - independent: per-job uniform draw against its batch risk. - batch_correlated: one batch-level uniform
draw flags the entire batch; matched marginal risk with stronger within-batch correlation. - Inspection/rework station
between M1 and M2: inspection costs 2 ticks, rework for a caught defect costs 3 ticks; uninspected defective jobs
escape. Every policy receives identical latent fault draws per mix/scenario (certificate in instance.json). - 12 policy
configurations × 4 mixes × 2 scenarios = 96 rows: - spt_dispatch: shortest processing time order, no inspection.
- periodic_inspection (k=1..4): SPT order, inspect every k-th job. - rolling_risk_aware (mu ∈{0, 0.02,
0.05, 0.1, 0.2, 0.5, 1.0}): deterministic rollout choosing next job and inspection flag to minimize expected
escaped risk (batch posterior, prior 0.25 / strength 2) plus mu × tardiness; inspection outcomes update the batch
posterior.
- Independent schedule validator checks permutation feasibility, inspection membership, completions,
tardiness, caught/escaped accounting for all rows. - 7 tests, 5 evidence files (protocol, instance, schedule results,
analysis, report), deterministic replay manifest.
Findings. - Gate passes: 96 rows all feasible; matched latent faults across all policies; two known schedules (SPT
and periodic k=2) replayed exactly and feasible; matched-tardiness comparison computed; within-budget candidates
exist; correlated-defect sensitivity present. - Predefined budget: mean total tardiness per mix ≤80.0. - Inde-
pendent, all 4 mixes: SPT 72.25 tardiness / 4.50 escaped per mix (0 inspections); periodic inspection has no
configuration within budget (lowest tardiness 91.25, 2.25 escaped at k=2); rolling best within budget mu=0.1:
78.50 tardiness / 0.75 escaped (7.0 inspections). - Independent, held-out mixes 1–3: SPT 66.00 / 4.33
escaped; periodic none within budget (lowest 82.67 / 2.33 escaped); rolling mu=0.1: 75.00 / 1.00 escaped per mix
(7.0 inspections). - Batch-correlated, all mixes: SPT 72.25 / 3.00 escaped; periodic none within budget (lowest
87.25 / 1.50 escaped); rolling mu=0.2: 75.50 / 0.50 escaped per mix (6.5 inspections). - Batch-correlated, held-
out mixes: SPT 66.00 / 4.00 escaped; periodic none within budget (lowest 82.67 / 2.00 escaped); rolling mu=0.05:
73.67 / 0.67 escaped per mix (8.33 inspections). - Full inspection tradeoff: periodic k=1 catches all defects (0
escaped, 9.0 inspections) but costs 94.00 independent / 88.00 correlated mean tardiness, above budget; rolling mu=0
also catches all at 98.50 / 88.25. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/
analysis.json).
Scope. Synthetic pinned two-machine permutation flow shop with a separate all-or-none batch-defect sensitivity
layer; no public job-shop benchmark or measured defect/rework records were downloaded. Processing
times and due dates do not depend on latent faults, and every policy shares identical latent faults per mix and
scenario. No real quality-effect or factory performance claim follows. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: industrial operations; paired simulation; evidence registry; reproducibility
6
Introduction
Publish paired schedules sharing identical latent faults. The synthetic quality layer must stay separate from the
benchmark’s processing times. Check sensitivity to correlated defects.
This paper reports Manufacturing and quality control in the GNN program’s Distributed scheduling track
at stage Explore. The motivating question is: Where is an inspection worth the delay? The study tests
the comparison “Overlay a disclosed defect process on public scheduling instances. Compare periodic inspection,
shortest-processing-time dispatch and a rolling optimizer. Hold out job mixes and score escaped defects at matched
tardiness.” in a bounded local design.
Research questions and contributions.
The pilot builds:
- Four pinned synthetic nine-job two-machine
permutation flow-shop mixes (mix 0 development; mixes 1–3 held out), three named supplier batches per mix
(M{mix}-B{0..2}, 3 jobs each), processing times/due dates fixed separately from a latent batch-defect layer.
-
6

## Page 8

Two defect scenarios sharing the same batch-risk rotation (0.15, 0.50, 0.80): - independent: per-job uniform
draw against its batch risk. - batch_correlated: one batch-level uniform draw flags the entire batch; matched
marginal risk with stronger within-batch correlation. - Inspection/rework station between M1 and M2: inspection
costs 2 ticks, rework for a caught defect costs 3 ticks; uninspected defective jobs escape.
Every policy receives
identical latent fault draws per mix/scenario (certificate in instance.json). - 12 policy configurations × 4 mixes
× 2 scenarios = 96 rows: - spt_dispatch: shortest processing time order, no inspection. - periodic_inspection
(k=1..4): SPT order, inspect every k-th job. - rolling_risk_aware (mu ∈{0, 0.02, 0.05, 0.1, 0.2, 0.5,
1.0}): deterministic rollout choosing next job and inspection flag to minimize expected escaped risk (batch It
retains all local evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Job-shop benchmark [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Where is an inspection worth the delay?
Field / program
Industrial operations / Distributed scheduling
Mechanism
Infer machine condition and batch quality from
durations, inspection results and downstream rework.
Route, inspect or reschedule. Prefer timely completion
and fewer escaped defects.
Comparison
Overlay a disclosed defect process on public scheduling
instances. Compare periodic inspection,
shortest-processing-time dispatch and a rolling
optimizer. Hold out job mixes and score escaped defects
at matched tardiness.
Data
Pinned job-shop instances and a separate synthetic
defect model with named batch IDs, timing and
certificate of matched fault draws.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Where is an inspection worth the delay?
• Pinned synthetic protocol: four 9-job two-machine permutation flow-shop mixes (mix 0 development, mixes
1–3 held out), three named supplier batches per mix (risk rotation 0.15/0.50/0.80), separate latent-defect layer
with independent and batch_correlated scenarios, inspection 2 ticks, rework 3 ticks, 12 configurations (SPT
no inspection; periodic k=1..4; rolling risk-aware mu grid) × 4 mixes × 2 scenarios = 96 rows. Predefined
mean tardiness budget per mix = 80.0. All policies share identical latent faults per mix/scenario.
• Gate satisfied locally: all 96 schedules feasible under an independent validator; matched latent faults across
policies; two known schedules (SPT, periodic k=2) replayed exactly; escaped defects compared within the
predefined tardiness budget for all mixes and held-out mixes; correlated defect sensitivity present; deterministic
replay.
• Findings: at the 80-unit mean tardiness budget, SPT dispatch leaves 4.50 escaped defects per mix (inde-
pendent) / 3.00 (correlated), rolling risk-aware reduces escapes to 0.75 / 0.50 within budget, and periodic
inspection cannot meet the budget at any tested frequency (best 91.25 / 87.25 tardiness). Inspecting every job
7

## Page 9

catches all defects but costs 94.00 / 88.00 tardiness. Correlation changes which rolling mu is best and slightly
lowers within-budget escapes.
• Out of scope: public job-shop benchmark instances, measured defect/rework records, parallel stations, multi-
stage rework, noisy inspection, multiple correlated batch shocks, adaptive due dates.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved; synthetic defect
layer separate from processing times.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic two-machine flow-shop pilot for GNN Research Study 21. No remote write or public
release occurred.
8.1
Gate checks
• Rows 96; all schedules feasible: True; matched latent faults across policies: True.
• Two feasible schedules replayed and matched to records: True; predefined mean tardiness budget per mix:
80.0; within-budget candidates exist: True.
• Defect scenarios: independent, batch_correlated; correlated sensitivity present: True.
8.2
Configuration summaries (mean over 4 mixes; escaped defects per mix)
Scenario
Config
Mean tardiness
Mean
escaped/mix
Mean inspections
Mean makespan
independent
spt_dispatch
72.25
4.50
0.00
64.25
independent
periodic_k1
94.00
0.00
9.00
69.00
independent
periodic_k2
91.25
2.25
5.00
68.50
independent
periodic_k3
92.00
2.50
3.00
68.50
independent
periodic_k4
91.25
3.00
3.00
68.50
independent
rolling_mu_0.0
98.50
0.00
9.00
67.75
independent
rolling_mu_0.02
95.75
0.00
9.00
67.75
independent
rolling_mu_0.05
87.50
0.50
8.00
66.50
independent
rolling_mu_0.1
78.50
0.75
7.00
66.50
independent
rolling_mu_0.2
73.25
1.25
6.25
66.00
independent
rolling_mu_0.5
73.50
1.50
5.50
65.75
independent
rolling_mu_1.0
73.50
1.50
5.50
65.75
batch_correlatedspt_dispatch
72.25
3.00
0.00
64.25
batch_correlatedperiodic_k1
88.00
0.00
9.00
67.75
batch_correlatedperiodic_k2
87.25
1.50
5.00
67.75
batch_correlatedperiodic_k3
88.00
1.75
3.00
67.75
batch_correlatedperiodic_k4
87.25
2.25
3.00
67.75
batch_correlatedrolling_mu_0.0
88.25
0.00
9.00
67.75
batch_correlatedrolling_mu_0.02
88.25
0.00
9.00
67.75
batch_correlatedrolling_mu_0.05
76.25
0.50
8.00
65.50
batch_correlatedrolling_mu_0.1
76.25
0.50
6.75
65.75
batch_correlatedrolling_mu_0.2
75.50
0.50
6.50
66.25
batch_correlatedrolling_mu_0.5
75.75
1.00
5.50
65.75
batch_correlatedrolling_mu_1.0
75.75
1.00
5.50
65.75
8.3
Matched tardiness budget comparison
Eligible configurations have mean total tardiness per mix <= 80.0; best within-budget configuration per family
minimizes mean escaped defects per mix.
8

## Page 10

Scenario
Split
Family
Within-
budget best
Mean tardiness
Mean
escaped/mix
Mean
inspections
independent
all mixes
spt_dispatch
spt_dispatch
72.25
4.50
0.00
independent
all mixes
periodic_inspection
none within
budget
(lowest peri-
odic_k2)
91.25
2.25
5.00
independent
all mixes
rolling_risk_aware
rolling_mu_0.1
78.50
0.75
7.00
independent
held-out
mixes
spt_dispatch
spt_dispatch
66.00
4.33
0.00
independent
held-out
mixes
periodic_inspection
none within
budget
(lowest peri-
odic_k2)
82.67
2.33
5.00
independent
held-out
mixes
rolling_risk_aware
rolling_mu_0.1
75.00
1.00
7.00
batch_correlated
all mixes
spt_dispatch
spt_dispatch
72.25
3.00
0.00
batch_correlated
all mixes
periodic_inspection
none within
budget
(lowest peri-
odic_k2)
87.25
1.50
5.00
batch_correlated
all mixes
rolling_risk_aware
rolling_mu_0.2
75.50
0.50
6.50
batch_correlated
held-out
mixes
spt_dispatch
spt_dispatch
66.00
4.00
0.00
batch_correlated
held-out
mixes
periodic_inspection
none within
budget
(lowest peri-
odic_k2)
82.67
2.00
5.00
batch_correlated
held-out
mixes
rolling_risk_aware
rolling_mu_0.05
73.67
0.67
8.33
8.4
Known schedule replay (development mix, independent scenario)
Schedule
Feasible
Tardiness
Inspections
Caught
Escaped
Latent
spt_dispatch True
91
0
0
5
5
periodic_k2
True
117
5
3
2
5
8.5
Interpretation boundary
Synthetic pinned two-machine permutation flow shop with a separate all-or-none batch-defect sensitivity layer; no
public job-shop benchmark or measured defect/rework records were downloaded. Processing times and due dates do
not depend on latent faults, and every policy shares identical latent faults per mix and scenario. No real quality-effect
or factory performance claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: 96 rows all feasible; matched latent faults across all policies; two known schedules (SPT and
periodic k=2) replayed exactly and feasible; matched-tardiness comparison computed; within-budget candidates
exist; correlated-defect sensitivity present.
• Predefined budget: mean total tardiness per mix ≤80.0.
– Independent, all 4 mixes: SPT 72.25 tardiness / 4.50 escaped per mix (0 inspections); periodic
inspection has no configuration within budget (lowest tardiness 91.25, 2.25 escaped at k=2); rolling
best within budget mu=0.1: 78.50 tardiness / 0.75 escaped (7.0 inspections).
9

## Page 11

– Independent, held-out mixes 1–3: SPT 66.00 / 4.33 escaped; periodic none within budget (lowest
82.67 / 2.33 escaped); rolling mu=0.1: 75.00 / 1.00 escaped per mix (7.0 inspections).
– Batch-correlated, all mixes: SPT 72.25 / 3.00 escaped; periodic none within budget (lowest 87.25 /
1.50 escaped); rolling mu=0.2: 75.50 / 0.50 escaped per mix (6.5 inspections).
– Batch-correlated, held-out mixes: SPT 66.00 / 4.00 escaped; periodic none within budget (lowest
82.67 / 2.00 escaped); rolling mu=0.05: 73.67 / 0.67 escaped per mix (8.33 inspections).
• Full inspection tradeoff: periodic k=1 catches all defects (0 escaped, 9.0 inspections) but costs 94.00 inde-
pendent / 88.00 correlated mean tardiness, above budget; rolling mu=0 also catches all at 98.50 / 88.25.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish paired schedules sharing identical
latent faults. The synthetic quality layer must stay separate from the benchmark’s processing times. Check sensitivity
to correlated defects.
9.2
Relation to prior work and program context
The anchors recorded for this study Job-shop benchmark [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic pinned two-machine permutation flow shop with a separate all-or-none batch-defect sensitivity layer; no
public job-shop benchmark or measured defect/rework records were downloaded. Processing times and
due dates do not depend on latent faults, and every policy shares identical latent faults per mix and scenario. No
real quality-effect or factory performance claim follows. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Move from a two-machine line to job shops with parallel stations, rework and supplier
batches. Jointly schedule production and inspections while a defect source remains hidden. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Manufacturing and quality control is a verified, reproducible local study.
Its headline results, gate checks and
limitations are recorded in the committed evidence and summarized in the results; empirical and deployment claims
remain outside this pilot unless independently validated.
10
Reproducibility
10.1
Environment and commands
Use Python 3.14 or 3.15 from the repository root and run checks under both interpreters:
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh evidence
PYTHON=python3.15 sh run.sh paper
sh run.sh check runs the pilot unit tests plus publication metadata checks.
sh run.sh evidence verifies the
committed evidence manifest and source hashes without rewriting evidence. sh run.sh verify runs the full de-
terministic evidence replay. sh run.sh paper builds the manuscript with TEMPLATE_ROOT pointing at the pinned
Template checkout whose Git tree is 30248e8722ff73227b3c090829a57e913ef517f6; the wrapper verifies the ren-
derer tree, checks evidence, regenerates data/measurements.json and figures, renders PDF and HTML, validates
outputs and writes the portable offline edition and receipt.
10

## Page 12

10.2
Evidence map
Table 1: Evidence map from reported claims to local records and scope.
File
Role
Scope
evidence/analysis.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/instance.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/report.md
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/schedule-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-manufacturing.pdf and .html. Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580539, the concept DOI is 10.5281/zen-
odo.25580538, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
11

## Page 13

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Job-shop benchmark. Job shop scheduling benchmark: environments and instances for learning and non-learning
methods | annals of mathematics and artificial intelligence | springer nature link, 2026. URL https://link.springe
r.com/article/10.1007/s10472-026-10007-3. Source anchor recorded in the study proposal.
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
