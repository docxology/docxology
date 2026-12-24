# Full Text: Migration and community science: did the birds move, or did the observers?

> Extracted from `gnn-domain-migration.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Migration and community science: did the
birds move, or did the observers?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580546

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
7
8.1
Gate checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Held-out checklist prediction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Arrival estimation under sealed synthetic migration (equal 64 travel effort hours) . . . . . . . . . . . .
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
9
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
Context. Migration and community science: did the birds move, or did the observers? This study addresses Did
the birds move, or did the observers? within the Active Inference Institute GNN program, field: Earth systems.
Approach. - Pinned synthetic complete checklists across 8 regions × 2 sites, 24-day spring window, with sealed
region arrival days (5,8,11,13,6,9,12,15) and detection probability 1 −exp(−0.45⋅effort) after arrival (0
before). - Region-season split: development = regions 0–3 and days 1–12 (29 rows); held-out = all other region-
season cells, including new regions and new season days (45 rows). 74 checklists, 16 repeated-visit sites. - Checklist
prediction models: - opportunistic_counts: site-smoothed detection rate fit on development data, ignoring effort
and day (prior strength 4; unseen sites fall back to global smoothed rate 0.3226).
- effort_aware_occupancy:
logistic regression on [intercept, log(effort), day/24], batch gradient descent (600 iterations, lr 0.1, L2 0.001),
fit on development split.
- Arrival estimation under equal travel effort (32 visits × 2 hours = 64 effort hours
per policy): - opportunistic_counts: accessibility-weighted visits, first detected day (no detection →day 25). -
effort_aware_occupancy: same visits analysed with joint detection-beta grid (0.20–0.80, step 0.05) and per-region
arrival threshold binomial MLE. - adaptive_sampling: sequential 2 visits/day, least-recently-visited undetected
region; stops revisiting after detection; first detected day. - 8 tests, 5 evidence files (protocol, checklist data, survey
results, analysis, report), deterministic replay manifest.
Findings. - Gate passes: repeated-visit sites 16/16; region-season split valid with no leakage and both new regions
and new season held out; effort-aware baseline beats opportunistic counts; equal travel effort; arrivals pinned; zero
detections before arrival; arrival error improvements pass. - Held-out checklist prediction: opportunistic counts
log loss 0.7060 / Brier 0.2543; effort-aware occupancy log loss 0.5133 / Brier 0.1682. - Arrival MAE (days,
equal 64 effort hours): opportunistic counts 9.25 (estimates [14,11,12,25,16,25,25,25]); effort-aware thresh-
old model 3.88 ([5,11,7,11,12,19,7,16], fitted beta 0.6); adaptive sampling 0.88 ([5,9,12,14,7,10,13,16]). -
Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic complete checklists and a sealed synthetic migration benchmark; no eBird data, sensitive lo-
cations or real observer effort records were downloaded. Effort-aware prediction and effort-aware/adaptive
arrival estimation improve on opportunistic counts under equal travel effort, but detection and occupancy are not iden-
tified separately in real data here; real arrival estimates remain out of scope. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: earth systems; paired simulation; evidence registry; reproducibility
6
Introduction
Publish an effort-sensitive atlas using permitted, aggregated observations. Keep detection separate from absence.
Test robustness when most observers visit the same accessible sites.
This paper reports Migration and community science in the GNN program’s Adaptive sensing track at stage
Explore.
The motivating question is: Did the birds move, or did the observers?
The study tests the
comparison “Compare an effort-aware occupancy model, opportunistic counts and adaptive sampling.
Hold out
regions and seasons. Score checklist prediction on observations and arrival error under known simulated migration.”
in a bounded local design.
Research questions and contributions. The pilot builds: - Pinned synthetic complete checklists across 8 regions
× 2 sites, 24-day spring window, with sealed region arrival days (5,8,11,13,6,9,12,15) and detection probability 1
−exp(−0.45⋅effort) after arrival (0 before). - Region-season split: development = regions 0–3 and days 1–12 (29
rows); held-out = all other region-season cells, including new regions and new season days (45 rows). 74 checklists,
16 repeated-visit sites. - Checklist prediction models: - opportunistic_counts: site-smoothed detection rate fit on
development data, ignoring effort and day (prior strength 4; unseen sites fall back to global smoothed rate 0.3226). -
effort_aware_occupancy: logistic regression on [intercept, log(effort), day/24], batch gradient descent (600
iterations, lr 0.1, L2 0.001), fit on development split. - Arrival estimation under equal travel effort (32 visits × 2
hours = 64 effort hours per policy): - opportunistic_counts: accessibility-weighted visits, first detected day (no
detection →day 25). - effort_aware_occupancy: same visits analysed with joint detection-beta grid (0.20–0.80,
step 0.05) and per-region arrival threshold binomi It retains all local evidence and reports limitations and release
boundaries explicitly.
6

## Page 8

6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal eBird practices [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Did the birds move, or did the observers?
Field / program
Earth systems / Adaptive sensing
Mechanism
Infer presence, arrival date and detectability from
complete checklists, effort and season. Revisit, sample
another cell or wait. Prefer calibrated range estimates
at fixed travel effort.
Comparison
Compare an effort-aware occupancy model,
opportunistic counts and adaptive sampling. Hold out
regions and seasons. Score checklist prediction on
observations and arrival error under known simulated
migration.
Data
Permitted complete checklists with effort, place and
timing covariates plus a synthetic migration benchmark
with sealed arrivals. Apply sensitive-location and
redistribution restrictions.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Did the birds move, or did the observers?
• Pinned synthetic protocol: 8 regions × 2 sites, 24 days, sealed arrivals (5,8,11,13,6,9,12,15), detection
1−exp(−0.45⋅effort) after arrival; 74 synthetic complete checklists; development split = regions 0–3 & days
1–12 (29 rows), held-out = 45 rows including new regions and new season. Checklist models: site-smoothed
opportunistic rate (ignores effort/day) vs logistic effort-aware occupancy [1, log(effort), day/24]. Arrival
surveys: 32 visits × 2 h = 64 effort hours per policy; opportunistic first-detection, effort-aware joint beta/arrival-
threshold MLE on same visits, and adaptive sequential sampling of least-recently-visited undetected regions.
• Gate satisfied locally: repeated visits at all 16 sites; region-season split valid/no leakage; effort-aware logistic
beats opportunistic counts on log loss and Brier; equal effort; pinned arrivals; zero pre-arrival detections;
adaptive and effort-aware arrival errors beat opportunistic; deterministic replay.
• Findings: held-out log loss .5133 vs .7060 (Brier .1682 vs .2543); arrival MAE 9.25 opportunistic, 3.88 effort-
aware threshold (fitted beta .6), 0.88 adaptive, all at equal 64 travel effort hours.
• Out of scope: eBird checklists, sensitive-location handling, observer skill and detectability heterogeneity,
distance sampling, multiple seasons and confidence intervals for arrival estimates.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic checklist/migration pilot for GNN Research Study 25. No remote write or public release
occurred.
7

## Page 9

8.1
Gate checks
• Checklists 74; repeated-visit sites 16 (all repeated: True); region-season split valid: True with 45 held-out
rows (new regions: True, new season: True).
• Effort-aware baseline beats opportunistic counts: True; equal travel effort: True; migration arrivals pinned:
True; no detections before arrival: True.
• Arrival error: adaptive beats opportunistic: True; effort-aware estimator beats opportunistic: True.
8.2
Held-out checklist prediction
Model
Held-out log loss
Held-out Brier
opportunistic_counts
0.7060
0.2543
effort_aware_occupancy
0.5133
0.1682
Development rows: 29; held-out rows: 45; global smoothed detection rate: 0.3226. Effort-aware weights [intercept,
log(effort), day/24]: [-2.827380797, 1.894987202, 1.290560275].
8.3
Arrival estimation under sealed synthetic migration (equal 64 travel effort hours)
True arrivals: 5, 8, 11, 13, 6, 9, 12, 15.
Policy
Visits
Effort hours
Arrival MAE (days)
Estimates
opportunistic_counts
32
64
9.25
[14, 11, 12, 25,
16, 25, 25, 25]
effort_aware_occupancy
32
64
3.88
[5, 11, 7, 11, 12,
19, 7, 16]
adaptive_sampling
32
64
0.88
[5, 9, 12, 14, 7,
10, 13, 16]
8.4
Interpretation boundary
Synthetic complete checklists and a sealed synthetic migration benchmark; no eBird data or sensitive locations were
downloaded.
Effort-aware logistic prediction lowers held-out log loss and Brier score, and effort-aware/adaptive
arrival estimates reduce error over opportunistic counts at equal travel effort.
Detection is not separated from
occupancy in real data here; real arrival claims remain out of scope.
9
Discussion
9.1
What the evidence supports
• Gate passes: repeated-visit sites 16/16; region-season split valid with no leakage and both new regions and
new season held out; effort-aware baseline beats opportunistic counts; equal travel effort; arrivals pinned; zero
detections before arrival; arrival error improvements pass.
• Held-out checklist prediction: opportunistic counts log loss 0.7060 / Brier 0.2543; effort-aware occupancy
log loss 0.5133 / Brier 0.1682.
• Arrival MAE (days, equal 64 effort hours): opportunistic counts 9.25 (estimates [14,11,12,25,16,25,25,25]);
effort-aware threshold model 3.88 ([5,11,7,11,12,19,7,16], fitted beta 0.6); adaptive sampling 0.88
([5,9,12,14,7,10,13,16]).
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish an effort-sensitive atlas using
permitted, aggregated observations. Keep detection separate from absence. Test robustness when most observers
visit the same accessible sites.
8

## Page 10

9.2
Relation to prior work and program context
The anchors recorded for this study eBird practices [2026] provide the domain framing; methodological and prove-
nance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic complete checklists and a sealed synthetic migration benchmark; no eBird data, sensitive locations
or real observer effort records were downloaded. Effort-aware prediction and effort-aware/adaptive arrival
estimation improve on opportunistic counts under equal travel effort, but detection and occupancy are not identified
separately in real data here; real arrival estimates remain out of scope. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Expand from repeated visits at one site to regional passage and continental flyways.
Give observation effort its own dynamics alongside seasonal occupancy. Next tests should preserve the committed
gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives under
matched budgets.
9.5
Conclusion
Migration and community science is a verified, reproducible local study. Its headline results, gate checks and lim-
itations are recorded in the committed evidence and summarized in the results; empirical and deployment claims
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
evidence/checklist-data.json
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
9

## Page 11

File
Role
Scope
evidence/survey-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-migration.pdf and .html.
Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580546, the concept DOI is 10.5281/zen-
odo.25580545, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
eBird practices. 2  ebird data – best practices for using ebird data, 2026. URL https://ebird.github.io/ebird-best-
practices/ebird.html. Source anchor recorded in the study proposal.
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
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
