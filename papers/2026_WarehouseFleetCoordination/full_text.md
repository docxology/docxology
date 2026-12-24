# Full Text: Warehouse fleet coordination: which local signal prevents congestion?

> Extracted from `gnn-domain-warehouse.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Warehouse fleet coordination: which local
signal prevents congestion?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580579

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
6
6.2
Design at a glance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
7
8
Results
7
8.1
Gate checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
8.2
Policy comparison (mean over 48 seeded episodes)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Known aisle trial (start 0/6) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.4
Interpretation boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
9
Discussion
8
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
9.2
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
9.3
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.4
Implications and next tests
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.5
Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
10 Reproducibility
9
10.1 Environment and commands
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
10.2 Evidence map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5

## Page 7

5
Abstract
Context. Warehouse fleet coordination: which local signal prevents congestion? This study addresses Which local
signal prevents congestion? within the Active Inference Institute GNN program, field: Embodied logistics.
Approach. - Seven main aisle cells (0–6) with one off-aisle passing bay (cell 7) adjacent to main cell 3. Two robots
start at left/right ends and alternate endpoint deliveries (goal flips after each delivery) over a 120-tick horizon. - 48
seeded episodes × 3 policies = 144 episode rows. Same planner budget (2 joint evaluations/tick, 1-step lookahead)
across policies: - reactive_no_intent: local occupancy only, moves one cell toward goal if free, never enters the bay;
conflict →stay. - intent_sharing: broadcasts both goals, collision-free joint one-step planner; on head-on conflict
the robot closer to the bay yields into it so the other passes. - central_reservation: identical full-information
collision-free joint planner and reservation constraints as intent sharing. - Independent transition checker rejects
same-cell and edge-swap transitions. - 7 tests, 5 evidence files (protocol, episode results, analysis, known-trial checks,
report), deterministic replay manifest.
Findings. - Gate passes: all 144 episodes collision-free; planner evaluations equal (2/tick); known smallest-aisle
trial (start 0/6) intent collision-free with no deadlock/starvation; central reservation matches intent sharing on
all episodes; reactive deadlock observed on the known trial. - Policy comparison (mean over 48 episodes):
reactive_no_intent 0.00 deliveries, deadlock rate 1.000, 69.17 blocked moves/tick-starts (see report), tail delay
120. intent_sharing and central_reservation both deliver 33.75 (28.12 per 100 ticks), tail delay 8.00, mean
cycle 7.04, deadlock 0.000, starvation 0.000, blocked moves 0.00, collisions 0. - Known trial (start 0/6): reactive
0 deliveries / deadlock 1 / tail 120; intent and central each 33 deliveries / deadlock 0 / starvation 0 / tail 8 / collisions
0. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic one-aisle/two-robot geometry with endpoint deliveries; not a full warehouse MAPF benchmark.
Intent sharing and central reservation use identical full information and deterministic one-step joint planning, so
their equality means no extra central-reservation gain was found in this fixture (the gains over reactive local control
persist). No deployment or calibrated movement/service claim follows. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: embodied logistics; paired simulation; evidence registry; reproducibility
6
Introduction
Release a fleet replay that scales density separately from fleet size.
Check whether gains persist when a strong
baseline receives the same reservation information.
This paper reports Warehouse fleet coordination in the GNN program’s Distributed scheduling track at stage
Explore. The motivating question is: Which local signal prevents congestion? The study tests the comparison
“Use a collision-free planner to enforce feasibility. Compare rolling-horizon planning with and without inferred intent
at equal compute and communication limits. Measure throughput, tail delay and deadlock rate.” in a bounded local
design.
Research questions and contributions. The pilot builds: - Seven main aisle cells (0–6) with one off-aisle passing
bay (cell 7) adjacent to main cell 3. Two robots start at left/right ends and alternate endpoint deliveries (goal flips
after each delivery) over a 120-tick horizon. - 48 seeded episodes × 3 policies = 144 episode rows. Same planner
budget (2 joint evaluations/tick, 1-step lookahead) across policies: - reactive_no_intent: local occupancy only,
moves one cell toward goal if free, never enters the bay; conflict →stay. - intent_sharing: broadcasts both goals,
collision-free joint one-step planner; on head-on conflict the robot closer to the bay yields into it so the other passes.
- central_reservation: identical full-information collision-free joint planner and reservation constraints as intent
sharing. - Independent transition checker rejects same-cell and edge-swap transitions. - 7 tests, 5 evidence files
(protocol, episode results, analysis, known-trial checks, report), deterministic replay manifest. It retains all local
evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Lifelong path finding [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
6

## Page 8

2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Which local signal prevents congestion?
Field / program
Embodied logistics / Distributed scheduling
Mechanism
Infer queue lengths, intended routes and new orders
from local occupancy and reservations. Wait, reroute or
exchange a reservation. Prefer deliveries with bounded
delays and low communication.
Comparison
Use a collision-free planner to enforce feasibility.
Compare rolling-horizon planning with and without
inferred intent at equal compute and communication
limits. Measure throughput, tail delay and deadlock
rate.
Data
Versioned grid, job arrival streams and robot kinematics
or timing model. Store planner reservations and an
independent feasibility checker.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Does intent sharing or central reservation avoid deadlock in a narrow aisle when equal compute is
provided?
• Pinned synthetic protocol: main cells 0–6, passing bay 7 adjacent to cell 3, two robots alternating endpoint
goals over 120 ticks, 48 seeded episodes × 3 policies (144 rows). Policies: reactive local occupancy (no bay),
intent sharing with joint one-step collision-free planner (bay yielding), central reservation with identical full
information/planner.
Independent transition checker forbids same-cell and edge-swap collisions; 2 planner
evaluations per tick for every policy.
• Gate satisfied locally: all episodes collision-free; equal planner evaluations; known smallest-aisle trial intent
collision-free with no deadlock/starvation; central matches intent on all episodes; reactive deadlock observed;
deterministic replay.
• Findings: reactive local policy deadlocks (0 deliveries, deadlock rate 1.0, tail 120); intent sharing and central
reservation both achieve 33.75 mean deliveries, 8.00 tail delay, zero deadlock/starvation/collisions. Because
the two full-information policies share the same planner, equality is a fixture result, not evidence that central
reservation never adds value.
• Out of scope: full warehouse MAPF benchmarks, multi-robot congestion, stochastic travel/dropoff, asym-
metric information, communication loss, different planner budgets and calibrated service times.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic narrow-aisle passing-bay pilot for GNN Research Study 19. No remote write or public
release occurred.
8.1
Gate checks
• Episode rows 144; all transitions collision-free: True; planner evaluations equal (2/tick): True.
7

## Page 9

• Known smallest-aisle trial collision-free: True; intent no deadlock/starvation: True; reactive deadlock ob-
served: True.
• Central reservation matches intent sharing on all episodes: True.
8.2
Policy comparison (mean over 48 seeded episodes)
Policy
Deliveries
Throughput
/100 ticks
Tail delay
Mean cycle
Deadlock
rate
Starvation
rate
Blocked
moves
reactive_no_intent 0.00
0.00
120.00
120.00
1.000
0.000
69.17
intent_sharing
33.75
28.12
8.00
7.04
0.000
0.000
0.00
central_reservation33.75
28.12
8.00
7.04
0.000
0.000
0.00
8.3
Known aisle trial (start 0/6)
Policy
Deliveries
Tail delay
Deadlock
Starvation
Collisions
reactive_no_intent
0
120
1
0
0
intent_sharing
33
8
0
0
0
central_reservation
33
8
0
0
0
8.4
Interpretation boundary
Synthetic one-aisle/two-robot geometry with endpoint deliveries; not a full warehouse MAPF benchmark. Intent
sharing and central reservation use identical full information and deterministic one-step joint planning, so their
equality means no extra central-reservation gain was found in this fixture (the gains over reactive local control
persist). No deployment or calibrated movement/service claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: all 144 episodes collision-free; planner evaluations equal (2/tick); known smallest-aisle trial
(start 0/6) intent collision-free with no deadlock/starvation; central reservation matches intent sharing on all
episodes; reactive deadlock observed on the known trial.
• Policy comparison (mean over 48 episodes): reactive_no_intent 0.00 deliveries, deadlock rate 1.000,
69.17 blocked moves/tick-starts (see report), tail delay 120. intent_sharing and central_reservation both
deliver 33.75 (28.12 per 100 ticks), tail delay 8.00, mean cycle 7.04, deadlock 0.000, starvation 0.000, blocked
moves 0.00, collisions 0.
• Known trial (start 0/6): reactive 0 deliveries / deadlock 1 / tail 120; intent and central each 33 deliveries /
deadlock 0 / starvation 0 / tail 8 / collisions 0.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Release a fleet replay that scales density
separately from fleet size. Check whether gains persist when a strong baseline receives the same reservation informa-
tion.
9.2
Relation to prior work and program context
The anchors recorded for this study Lifelong path finding [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
8

## Page 10

9.3
Threats to validity and limitations
Synthetic one-aisle/two-robot geometry with endpoint deliveries; not a full warehouse MAPF benchmark. Intent
sharing and central reservation use identical full information and deterministic one-step joint planning, so their
equality means no extra central-reservation gain was found in this fixture (the gains over reactive local control
persist). No deployment or calibrated movement/service claim follows. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Build a narrow aisle and two robots, then multiple workstations and rolling pickup orders.
Treat a feasible route and an informative coordination message as separate decisions. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Warehouse fleet coordination is a verified, reproducible local study. Its headline results, gate checks and limitations
are recorded in the committed evidence and summarized in the results; empirical and deployment claims remain
outside this pilot unless independently validated.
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
evidence/episode-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/known-trial-checks.
json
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
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
9

## Page 11

paper/gnn-domain-warehouse.pdf and .html.
Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580579, the concept DOI is 10.5281/zen-
odo.25580578, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Lifelong path finding. Lifelong multi-agent path finding in large-scale warehouses, 2026. URL https://mlanthology.
org/aaai/2021/li2021aaai-lifelong/. Source anchor recorded in the study proposal.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
