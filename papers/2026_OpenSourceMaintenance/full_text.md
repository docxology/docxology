# Full Text: Open-source maintenance networks: which review prevents a queue from stalling?

> Extracted from `gnn-domain-maintenance.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Open-source maintenance networks: which
review prevents a queue from stalling?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580017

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
6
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
Censoring-aware Kaplan-Meier baseline
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
8.3
Routing policy replay on held-out repositories (4 matched repos) . . . . . . . . . . . . . . . . . . . . .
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
8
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
Context. Open-source maintenance networks: which review prevents a queue from stalling? This study addresses
Which review prevents a queue from stalling? within the Active Inference Institute GNN program, field:
Software ecosystems.
Approach. - 10 synthetic repositories (6 train / 4 held out), 48 pull requests each over a 30-day arrival window
with a 45-day observation horizon. Four anonymized reviewers cover four required skills; service time is task size for
a matching reviewer and task size + 2 for a mismatch. - Right-censored historical FIFO logs fit a Kaplan-Meier
survival baseline on training repositories and replay/evaluate it on held-out repositories. - Routing policy replay on
matched held-out PR streams: fifo, spt (shortest task first), expertise (matching-skill first).
Findings. - Repository-held-out split disjoint: 6 train / 4 held out; 480 historical observations, with 39/249
train censored and 24/168 held-out censored; all PRs accounted per policy/repo; KM replay deterministic. - KM
mean absolute survival gap at days 1/3/7/14/30 between train and held-out logs: 0.0397 (largest gap 0.0868 at day
7). - Held-out mean policy results: FIFO 42 responded, 6 censored, 10.23 d response, 28.75 long waits,
0.746 mismatch; SPT 44, 4, 7.01 d, 14.00, 0.708; expertise 48, 0, 4.95 d, 11.25, 0.167.
Load HHI is
about 0.252–0.254 for all policies, so no large concentration difference appears. - Full tables: evidence/report.md
(evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic PR streams and anonymized modeled reviewer availability; GH Archive was not ingested. Routing
comparisons are hypothetical replays, not causal effects observed in real logs, and no individual reviewer ranking is
produced. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: software ecosystems; paired simulation; evidence registry; reproducibility
6
Introduction
Publish an anonymized queue replay. Group repeat notifications by underlying change and model incomplete event
histories. Keep individuals out of rankings and distinguish observed latency from hypothetical routing improvements.
This paper reports Open-source maintenance networks in the GNN program’s Independent evidence track at
stage Extend. The motivating question is: Which review prevents a queue from stalling? The study tests
the comparison “Compare first-in-first-out, shortest-task and expertise-based routing. Predict time to first response
on future repositories. Simulate assignment changes and measure long waits, rework and load concentration.” in a
bounded local design.
Research questions and contributions. The pilot builds: - 10 synthetic repositories (6 train / 4 held out), 48 pull
requests each over a 30-day arrival window with a 45-day observation horizon. Four anonymized reviewers cover four
required skills; service time is task size for a matching reviewer and task size + 2 for a mismatch. - Right-censored
historical FIFO logs fit a Kaplan-Meier survival baseline on training repositories and replay/evaluate it on held-out
repositories. - Routing policy replay on matched held-out PR streams: fifo, spt (shortest task first), expertise
(matching-skill first). It retains all local evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal GH Archive [2026] and follows simulation-study, pre-
registration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active
Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological discipline;
they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
6

## Page 8

Element
Choice
Question
Which review prevents a queue from stalling?
Field / program
Software ecosystems / Independent evidence
Mechanism
Estimate task diﬀiculty, queue pressure and reviewer
availability from public event histories. Assign a
simulated review, request clarification or batch changes.
Prefer timely review without concentrating load.
Comparison
Compare first-in-first-out, shortest-task and
expertise-based routing. Predict time to first response
on future repositories. Simulate assignment changes and
measure long waits, rework and load concentration.
Data
Bounded GH Archive snapshots joined by immutable
repository and change IDs, with timestamp
normalization, event coverage and redaction rules.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Which review routing prevents a repository queue from stalling?
• Pinned synthetic protocol: 10 repositories (train 0–5, held out 6–9), 48 PRs/repo, arrivals days 0–29,
horizon 45 days, seeds 14000+repo*100, four reviewers with skills 0–3. FIFO/SPT/expertise routing; service
days = size for matching skill, size+2 otherwise; right-censoring at horizon.
• Censoring-aware baseline:
Kaplan-Meier product-limit survival on raw time-to-first-response/censor
records; train KM fitted on repos 0–5 and replayed on repos 6–9 at grid days 1/3/7/14/30. Train/held-out
logs both contain events and censored PRs; all PRs accounted.
• Findings: SPT reduces mean time to first response (10.23 →7.01 d) and long waits (28.75 →14.00) vs FIFO;
expertise routing nearly eliminates censoring (6 →0), lowers rework proxy (0.746 →0.167) and mean response
(10.23 →4.95 d), with one held-out repo slightly favoring SPT on mean time. Load concentration HHI is
essentially flat (about 0.252–0.254).
• Gate satisfied locally: disjoint repository split, censoring-aware baseline replay, matched PR streams and
full accounting.
• Out of scope: GH Archive ingestion, real reviewer availability/alternatives, real rework labels, individual
rankings, and causal policy effects. No remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic queue replay for GNN Research Study 14. No remote write or public release occurred.
8.1
Gate checks
• Repository-held-out split disjoint: True (6 train / 4 held out).
• Historical censored logs present: train 39 censored of 288; held out 24 censored of 192.
• All PRs accounted per policy/repo: True; KM replay deterministic: True.
8.2
Censoring-aware Kaplan-Meier baseline
Grid day
Train KM survival
Held-out KM survival
Absolute gap
1
0.9792
0.9896
0.0104
3
0.9201
0.9271
0.0069
7
0.7465
0.8333
0.0868
7

## Page 9

Grid day
Train KM survival
Held-out KM survival
Absolute gap
14
0.4306
0.5052
0.0747
30
0.1837
0.2035
0.0198
Mean absolute survival gap across grid: 0.0397.
8.3
Routing policy replay on held-out repositories (4 matched repos)
Policy
Mean
responded
Mean
censored
Mean time to
first response
(days)
Mean long
waits
Mean rework
mismatch
Mean load
HHI
fifo
42.00
6.00
10.23
28.75
0.746
0.252
spt
44.00
4.00
7.01
14.00
0.708
0.252
expertise
48.00
0.00
4.95
11.25
0.167
0.254
8.4
Interpretation boundary
Synthetic PR streams and anonymized modeled reviewer queues; GH Archive was not ingested. Reviewer availability
and alternatives are modeled, unlike real event logs; causal effects on real repository queues remain out of scope. The
observed-log baseline uses Kaplan-Meier survival with right-censoring; routing comparisons are hypothetical replay
simulations, not policy effects observed in the historical logs.
9
Discussion
9.1
What the evidence supports
• Repository-held-out split disjoint: 6 train / 4 held out; 480 historical observations, with 39/249 train
censored and 24/168 held-out censored; all PRs accounted per policy/repo; KM replay deterministic.
• KM mean absolute survival gap at days 1/3/7/14/30 between train and held-out logs: 0.0397 (largest gap
0.0868 at day 7).
• Held-out mean policy results: FIFO 42 responded, 6 censored, 10.23 d response, 28.75 long waits,
0.746 mismatch; SPT 44, 4, 7.01 d, 14.00, 0.708; expertise 48, 0, 4.95 d, 11.25, 0.167. Load HHI is
about 0.252–0.254 for all policies, so no large concentration difference appears.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish an anonymized queue replay. Group
repeat notifications by underlying change and model incomplete event histories. Keep individuals out of rankings
and distinguish observed latency from hypothetical routing improvements.
9.2
Relation to prior work and program context
The anchors recorded for this study GH Archive [2026] provide the domain framing; methodological and provenance
practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman,
2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic PR streams and anonymized modeled reviewer availability; GH Archive was not ingested. Routing compar-
isons are hypothetical replays, not causal effects observed in real logs, and no individual reviewer ranking is produced.
See docs/review.md (docs/review.md).
8

## Page 10

9.4
Implications and next tests
The study’s scale path is: Model one repository, then shared maintainers, dependencies and release cycles across
projects. Connect changes in source structure to the social process of review. Next tests should preserve the commit-
ted gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives
under matched budgets.
9.5
Conclusion
Open-source maintenance networks is a verified, reproducible local study.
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
evidence/baseline-km.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/observed-logs.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/policy-results.json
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
paper/gnn-domain-maintenance.pdf and .html. Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
9

## Page 11

This is a public research preprint: the version DOI is 10.5281/zenodo.25580017, the concept DOI is 10.5281/zen-
odo.25580016, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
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
GH Archive. Gh archive, 2026. URL https://www.gharchive.org/. Source anchor recorded in the study proposal.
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
