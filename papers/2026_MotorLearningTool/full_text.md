# Full Text: Motor learning and tool use: did the tool change, or did the movement drift?

> Extracted from `gnn-domain-motor.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Motor learning and tool use: did the tool
change, or did the movement drift?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580563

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
Fitted models and held-out evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Active calibration simulation (held-out participants, budget 3 reports each)
. . . . . . . . . . . . . . .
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
10
5

## Page 7

5
Abstract
Context. Motor learning and tool use: did the tool change, or did the movement drift? This study addresses
Did the tool change, or did the movement drift? within the Active Inference Institute GNN program, field:
Embodiment.
Approach.
- 24 synthetic participants (16 development, 8 held-out by participant ID), 60 trials each, 4-trial
alternating cue A/B blocks: baseline trials 1–8 (0°), perturbation trials 9–45 (+30° cue A / −25° cue B), washout
trials 46–60 (0°). Population two-rate parameters [a_fast, b_fast, a_slow, b_slow] = [0.65, 0.35, 0.95,
0.08]; deterministic per-participant heterogeneity ±0.05 fast / ±0.02 slow; noise sd 1.2°. - Models compared, each
fit by deterministic grid search on development participants only: - two_rate_state_space: single context-agnostic
fast/slow adaptation. - contextual_learner: separate two-rate states per cue A/B. - Scoring: held-out trial MSE,
context-switch trial MSE, first-washout aftereffect error, washout MAE, and half-recovery trial error. - Known single-
context 30° step recovery curve with preregistered criterion: | first washout error| ≥5° and half-recovery ≤10 trials;
both model classes independently reproduce the reference recurrence. - Active calibration simulation on held-out
participants with budget 3 aim reports each: no_calibration, fixed_schedule (trials 16/26/36), active_large_
error (|predicted error| ≥10°, 4-trial cooldown). - 7 tests, 5 evidence files (protocol, trial data, results, analysis,
report), deterministic replay manifest.
Findings. - Gate passes: participant split disjoint; known recovery curve reproduced (max abs diff 0.0 for both
models; first washout −20.358°, half-recovery 1 trial); preregistered recovery criterion met; contextual grid fit recov-
ers exact population parameters [0.65, 0.35, 0.95, 0.08]; mechanism distinction rule passes; calibration budget
respected; fixed schedule beats no calibration. - Held-out model comparison: - two_rate_state_space: fitted
[0.5, 0.25, 0.98, 0.04], held-out MSE 197.702, switch-trial MSE 333.021, aftereffect error 19.823°, washout
MAE 6.925°, half-life error 8.625 trials. - contextual_learner: fitted [0.65, 0.35, 0.95, 0.08], held-out MSE
11.660, switch-trial MSE 12.037, aftereffect error 4.388°, washout MAE 3.073°, half-life error 0.125 trials. - Cal-
ibration simulation (held-out, budget 3): no calibration MSE 13.294 (0 reports); fixed schedule 10.905 (3
reports); active large-error rule 12.496 (mean 2.88 reports, max 3). In this fixture fixed-schedule calibration beats the
threshold-triggered active rule. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/
analysis.json).
Scope. Synthetic 60-trial rotation sequences, synthetic participant heterogeneity and synthetic aim reports; no
human cursor, aim-report or aftereffect records were downloaded.
The contextual model reproduces
the synthetic generator and strongly outperforms the single-context two-rate baseline under this criterion, but
empirical mechanism interpretation Remains out of scope outside this synthetic benchmark. See docs/review.md
(docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: embodiment; paired simulation; evidence registry; reproducibility
6
Introduction
Publish a perturbation suite where identical errors arise from different causes.
Report model recovery because
multiple hidden learning mechanisms can produce similar adaptation curves.
This paper reports Motor learning and tool use in the GNN program’s Adaptive sensing track at stage Explore.
The motivating question is: Did the tool change, or did the movement drift? The study tests the comparison
“Compare a two-rate state-space model and a contextual learner on held-out rotation sequences. Score trial-wise
errors, aftereffects and recovery. Fit behavior before testing active calibration in simulation.” in a bounded local
design.
Research questions and contributions. The pilot builds: - 24 synthetic participants (16 development, 8 held-out
by participant ID), 60 trials each, 4-trial alternating cue A/B blocks: baseline trials 1–8 (0°), perturbation trials
9–45 (+30° cue A / −25° cue B), washout trials 46–60 (0°). Population two-rate parameters [a_fast, b_fast,
a_slow, b_slow] = [0.65, 0.35, 0.95, 0.08]; deterministic per-participant heterogeneity ±0.05 fast / ±0.02
slow; noise sd 1.2°. - Models compared, each fit by deterministic grid search on development participants only: -
two_rate_state_space: single context-agnostic fast/slow adaptation. - contextual_learner: separate two-rate
states per cue A/B. - Scoring: held-out trial MSE, context-switch trial MSE, first-washout aftereffect error, washout
6

## Page 8

MAE, and half-recovery trial error. - Known single-context 30° step recovery curve with preregistered criterion: |
first washout error| ≥5° and half-recovery ≤10 trials; both model classes independently reproduce the reference
recurrence. - Active calibration simulation on held-out participants with budget 3 aim reports each: no_calibration,
fixed_schedule (trials 16/26/36), active_large_error (|predicted error| ≥10°, 4-trial co It retains all local
evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Adaptation study [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Did the tool change, or did the movement drift?
Field / program
Embodiment / Adaptive sensing
Mechanism
Infer mapping, context switches and sensory reliability
from cursor errors and reported aim when available.
Aim, sample a calibration movement or continue. Prefer
accuracy with limited effort.
Comparison
Compare a two-rate state-space model and a contextual
learner on held-out rotation sequences. Score trial-wise
errors, aftereffects and recovery. Fit behavior before
testing active calibration in simulation.
Data
Trial-level cursor, target, perturbation and feedback
timing records with participant-level splits. Identify
which trials supply aim reports and aftereffects.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Did the tool change, or did the movement drift?
• Pinned synthetic protocol: 24 participants (16 development / 8 held out), 60 trials, 4-trial A/B cue blocks;
rotation 0° trials 1–8, +30°/−25° trials 9–45, 0° washout 46–60; true population two-rate params (0.65,0.
35,0.95,0.08) with per-participant ±0.05/±0.02 jitter, noise sd 1.2°. Single-context two-rate model vs cue-
specific contextual learner fit by grid search on development; scored on held-out MSE, switch MSE, aftereffect,
washout MAE and half-life. Calibration with 3 aim-report budget compares none, fixed trials 16/26/36, and
active threshold rule (|predicted error| ≥10°, cooldown 4). Known single-context 30° step curve reproduced
by both models with preregistered criterion (|aftereffect| ≥5°, half-life ≤10 trials).
• Gate satisfied locally: disjoint participant split; recovery curve reproduced exactly; criterion met; contextual
fit recovers true parameters; held-out MSE and switch MSE more than 4× lower for contextual; calibration
budget respected; fixed schedule beats no calibration; deterministic replay.
• Findings: held-out MSE 197.702 (two-rate) vs 11.660 (contextual); switch MSE 333.021 vs 12.037; aftereffect
error 19.823° vs 4.388°. Calibration MSE: none 13.294, fixed 10.905, active 12.496.
• Out of scope: human trial records, aim reports, aftereffects, more contexts, delayed feedback, continuous
rotations, finer parameter grids and model recovery beyond synthetic identification.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
7

## Page 9

8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic rotation-sequence pilot for GNN Research Study 27. No remote write or public release
occurred.
8.1
Gate checks
• Participants 24 (development 16, held out 8); participant split disjoint: True; trials 60.
• Known recovery curve reproduced: True; preregistered recovery criterion met: True; contextual exact param-
eter recovery: True; mechanism distinguished: True.
• Calibration budget respected: True; fixed schedule beats no calibration: True; active large-error rule beats
none: True.
8.2
Fitted models and held-out evaluation
Model
Fitted
params
𝑎𝑓, 𝑏𝑓, 𝑎𝑠, 𝑏𝑠
Dev MSE
Held-out
MSE
Switch MSE
Aftereffect
error
Washout
MAE
Half-life
error (trials)
two_rate_state_space
[0.5, 0.25,
0.98,
0.04]
193.834
197.702
333.021
19.823
6.925
8.625
contextual_learner
[0.65,
0.35,
0.95,
0.08]
6.458
11.660
12.037
4.388
3.073
0.125
Known single-context recovery schedule: 30 deg step, first washout error -20.358 deg (abs 20.358), half-recovery 1
trials; reference max abs diff two-rate 0.0e+00, contextual 0.0e+00.
8.3
Active calibration simulation (held-out participants, budget 3 reports each)
Policy
Post-baseline MSE
Mean reports used
Max reports used
no_calibration
13.294
0.00
0
fixed_schedule
10.905
3.00
3
active_large_error
12.496
2.88
3
8.4
Interpretation boundary
Synthetic 60-trial rotation sequences, synthetic participant heterogeneity and synthetic aim reports; no human cur-
sor/aim records were downloaded. The contextual model reproduces the synthetic generator and strongly beats
the single-context two-rate baseline on held-out context switches, satisfying the local identification criterion; fixed-
schedule calibration reduces prediction error over no calibration while the threshold-triggered active rule improves
less in this fixture. Mechanism interpretation Remains out of scope beyond this synthetic benchmark.
9
Discussion
9.1
What the evidence supports
• Gate passes: participant split disjoint; known recovery curve reproduced (max abs diff 0.0 for both models;
first washout −20.358°, half-recovery 1 trial); preregistered recovery criterion met; contextual grid fit recov-
ers exact population parameters [0.65, 0.35, 0.95, 0.08]; mechanism distinction rule passes; calibration
budget respected; fixed schedule beats no calibration.
8

## Page 10

• Held-out model comparison:
– two_rate_state_space: fitted [0.5, 0.25, 0.98, 0.04], held-out MSE 197.702, switch-trial MSE
333.021, aftereffect error 19.823°, washout MAE 6.925°, half-life error 8.625 trials.
– contextual_learner:
fitted [0.65, 0.35, 0.95, 0.08], held-out MSE 11.660, switch-trial MSE
12.037, aftereffect error 4.388°, washout MAE 3.073°, half-life error 0.125 trials.
• Calibration simulation (held-out, budget 3): no calibration MSE 13.294 (0 reports); fixed schedule
10.905 (3 reports); active large-error rule 12.496 (mean 2.88 reports, max 3). In this fixture fixed-schedule
calibration beats the threshold-triggered active rule.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish a perturbation suite where identical
errors arise from different causes. Report model recovery because multiple hidden learning mechanisms can produce
similar adaptation curves.
9.2
Relation to prior work and program context
The anchors recorded for this study Adaptation study [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic 60-trial rotation sequences, synthetic participant heterogeneity and synthetic aim reports; no human
cursor, aim-report or aftereffect records were downloaded. The contextual model reproduces the synthetic
generator and strongly outperforms the single-context two-rate baseline under this criterion, but empirical mechanism
interpretation Remains out of scope outside this synthetic benchmark. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Start with a cursor rotated relative to a hand, then tools with multiple contexts and
delayed feedback. Separate fast strategic aiming from slow adaptation. Next tests should preserve the committed
gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives under
matched budgets.
9.5
Conclusion
Motor learning and tool use is a verified, reproducible local study. Its headline results, gate checks and limitations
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
9

## Page 11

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
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/report.md
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/trial-data.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-motor.pdf and .html.
Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580563, the concept DOI is 10.5281/zen-
odo.25580562, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Adaptation study. Dissociating the behavioral and computational features of implicit motor learning and explicit
perturbation detection, 2026.
URL https://pmc.ncbi.nlm.nih.gov/articles/PMC13320948/.
Source anchor
recorded in the study proposal.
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
