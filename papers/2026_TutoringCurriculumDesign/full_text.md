# Full Text: Tutoring and curriculum design: should a tutor teach, test or wait?

> Extracted from `gnn-domain-tutoring.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Tutoring and curriculum design: should a
tutor teach, test or wait?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580569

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
7.1
Question and first slice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Fixed choices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Findings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Promotion gate disposition
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
Limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8
Results
8
8.1
Gate checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.2
Learner-held-out response log loss (128 learners; 16 held-out predictions each) . . . . . . . . . . . . . .
9
8.2.1
Fitted BKT parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.3
Synthetic tutoring simulation (256 learners; equal total 12 sessions; 8 teaching sessions for fixed/adaptive)
9
8.3.1
Paired retention differences (left minus right across 256 learners) . . . . . . . . . . . . . . . . .
9
8.4
Interpretation boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
11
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
10.2 Evidence map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5

## Page 7

5
Abstract
Context. Tutoring and curriculum design: should a tutor teach, test or wait? This study addresses Should a
tutor teach, test or wait? within the Active Inference Institute GNN program, field: Education.
Approach.
- Learner-disjoint response benchmark: 256 synthetic learners (128 train, 128 held-out), two
prerequisite-ordered skills (12 trials each), latent mastery transitions, and a confusable misconception on skill 2.
Both the fitted two-state BKT and a rolling mastery rule replay the identical observed response stream; only folds
after 4 warm-up trials per skill are scored (16 predictions/learner). - BKT fit: deterministic grid search on the
128 training learners for each skill (p_init, p_transit, p_guess, p_slip); no held-out learner is used for fitting. -
Tutoring simulation: 256 synthetic learners, fixed 12-session budget, equal teaching time of 8 sessions for
teach_fixed and test_teach_adaptive; wait is a 0-teaching control. Adaptive policy uses four noisy tests (two per
skill) and teaches the currently lower estimated mastery skill. Retention gap is 6 sessions with forgetting removed
by design; retained mastery and expected assessment score are measured after the gap. - Sealed action boundary:
BKT/mastery predictors see only observed response streams; the tutoring policies receive learner action effects/test
outcomes through the simulator; generated response streams and full synthetic states are locally regenerable from
pinned seeds.
Findings. Learner-held-out response log loss (128 learners, 16 predictions each):
Predictor
Mean log loss per learner
Per prediction
BKT (fit on train learners)
7.8580
0.4911
Rolling mastery rule
8.3608
0.5226
Mastery minus BKT = +0.5028 per learner, 95% t CI [+0.3725, +0.6330]; mastery is worse for 96 learners, better
for 32, tied 0. BKT wins here even though its two-state fit omits the generator’s confusable-misconception state.
Synthetic tutoring simulation (256 learners):
Policy
Teaching/test/wait
Retained mastery
Expected retention score
wait
0 / 0 / 12
0.4323
0.4895
teach_fixed
8 / 0 / 4
0.7305
0.7035
test_teach_adaptive
8 / 4 / 0
0.7218
0.6977
Adaptive testing did not beat fixed teaching under equal teaching time:
retained mastery −0.0087 (95% CI
[-0.0108, -0.0066]) and expected score −0.0058 ([-0.0073, -0.0044]).
Both active policies greatly exceed
wait (+0.2895/+0.2081 adaptive; +0.2982/+0.2140 fixed). In this fixture, noisy diagnostic tests plus a misspecified
update model slightly misallocate teaching relative to even alternation; this is a negative result for the tested
adaptive rule, not evidence against adaptive tutoring in general.
Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. All learners, test outcomes and action effects are synthetic; no ASSISTments or other empirical learner
records were used. The response generator includes a confusable misconception that the two-state BKT omits. Tu-
toring action effects are modeled, not estimated from observational logs; no causal tutoring or empirical learner claim
follows. Empirical validation requires a learner- disjoint time-ordered response dataset with recorded hints/latency
and controlled action variation with delayed retention outcomes.
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: education; paired simulation; evidence registry; reproducibility
6
Introduction
Release a prerequisite graph and a trace of why each item was selected. Logged choices cannot identify the effect of
tutoring actions absent from the records. Reserve causal claims for controlled evaluation.
6

## Page 8

This paper reports Tutoring and curriculum design in the GNN program’s Shared understanding track at
stage Extend. The motivating question is: Should a tutor teach, test or wait? The study tests the comparison
“Compare Bayesian knowledge tracing and a mastery rule on future response log loss using learner-held-out sequences.
In simulation compare delayed retention under equal teaching time. Remove forgetting.” in a bounded local design.
Research questions and contributions. The pilot builds: - Learner-disjoint response benchmark: 256
synthetic learners (128 train, 128 held-out), two prerequisite-ordered skills (12 trials each), latent mastery transitions,
and a confusable misconception on skill 2. Both the fitted two-state BKT and a rolling mastery rule replay the
identical observed response stream; only folds after 4 warm-up trials per skill are scored (16 predictions/learner). -
BKT fit: deterministic grid search on the 128 training learners for each skill (p_init, p_transit, p_guess, p_slip);
no held-out learner is used for fitting. - Tutoring simulation: 256 synthetic learners, fixed 12-session budget, equal
teaching time of 8 sessions for teach_fixed and test_teach_adaptive; wait is a 0-teaching control. Adaptive
policy uses four noisy tests (two per skill) and teaches the currently lower estimated mastery skill. Retention gap is 6
sessions with forgetting removed by design; retained mastery and expected assessment score are measured after
the gap. - Sealed action boundary: BKT/mastery predictors see only observed response streams; the tutoring
policies receive learner action effects/test outcomes It retains all local evidence and reports limitations and release
boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal ASSISTments [2026]; Teaching theory [2026] and
follows simulation-study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al.,
2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context
and methodological discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Should a tutor teach, test or wait?
Field / program
Education / Shared understanding
Mechanism
Infer mastery, forgetting and misconceptions from
answers, latency if available and hints. Offer a probe,
explanation, practice or delayed review. Prefer retained
learning per learner-minute.
Comparison
Compare Bayesian knowledge tracing and a mastery
rule on future response log loss using learner-held-out
sequences. In simulation compare delayed retention
under equal teaching time. Remove forgetting.
Data
Versioned ASSISTments response, problem-skill and
hint records with learner-level linkage. Include latency
only where its definition and completeness are
documented.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
7.1
Question and first slice
“Should a tutor teach, test or wait?” This synthetic pilot clears the local gate: a learner-disjoint time-ordered split
lets a mastery baseline and BKT replay the same response stream; the simulation compares delayed retention under
equal teaching time with forgetting removed. It explicitly defers empirical tutoring claims until real learner response
streams and controlled action variation are available.
7

## Page 9

7.2
Fixed choices
• Response streams: 256 synthetic learners, seeded 11000–11255; 12 trials for skill 1 followed by 12 for skill 2.
Latent binary mastery transitions with learning 0.18 / 0.14 (0.08 if confused) and forgetting 0.02 during stream
generation; response slip 0.10, guess 0.20 (0.05 for confused skill-2 unmastered). Learner split: IDs 0–127 train,
128–255 held out; no overlap.
• BKT: two-state fit per skill on training learners by deterministic grid search over p_init {0.2,0.4,0.6,0.8},
p_transit {0.05,0.1,0.2,0.3,0.4}, p_guess {0.05,0.1,0.2,0.3}, p_slip {0.05,0.1,0.2,0.3}. Filter predictions replay
the same observed response stream; score trials 4–11 per skill (16 predictions/learner).
• Mastery baseline: rolling window 4; predictive probability (corrects+1)/(n+2), clipped [0.02, 0.98]; identical
held-out response stream.
• Tutoring simulation: 256 synthetic learners seeds 51000–51255; initial mastery same two-skill distribution;
12 total sessions. wait = 12 waits; teach_fixed = 8 alternating-skill teaches then 4 waits; test_teach_
adaptive = 4 tests (2 per skill) then 8 adaptive teaches to the lower posterior-estimated mastery skill with
a fixed model gain 0.16. Both active policies have 8 teaching sessions (equal teaching time) and all three
policies total 12 sessions. Retention gap 6 sessions with forgetting removed; retained mastery = mean final
skill mastery; expected retention score = expected correctness on a mixed two-skill assessment.
• Uncertainty: 95% t intervals across held-out learners (df=127) or simulated learners (df=255); these are
synthetic paired units.
7.3
Findings
1. Response benchmark: BKT mean total log loss 7.8580 vs mastery 8.3608; mastery−BKT +0.5028, CI
[+0.3725, +0.6330]; mastery worse in 96/128 learners. BKT captures temporal learning despite omitting the
generator’s explicit misconception state.
2. Retention simulation: fixed teaching 0.7305 retained mastery vs adaptive testing 0.7218 (difference −0.0087,
CI [−0.0108, −0.0066]), both far above wait 0.4323. Adaptive testing is slightly worse under equal teaching
time; this is a negative result for the tested noisy diagnostic/update policy, not a general policy conclusion.
3. Budget integrity: fixed/adaptive each use exactly 8 teaching sessions and all policies use exactly 12 total
sessions; wait uses 0 teaching; no forgetting occurs during the retention gap by construction.
4. Gate satisfied locally: learner split disjoint; shared response stream replay; BKT fit completed for two skills;
finite predictions; equal teaching time; replay-verified evidence.
7.4
Promotion gate disposition
Locally satisfied: learner-disjoint time-ordered split, mastery baseline replay on same stream, equal-teaching-time
delayed retention simulation with forgetting removed, deterministic tests and evidence replay.
Remains out of scope: versioned ASSISTments or other empirical response/hint/ latency data; controlled action
variation; external learner validation; causal tutoring effect claims. Synthetic learners and modeled action effects do
not establish a real tutoring intervention.
7.5
Limitations
• Synthetic streams and synthetic action effects; no ASSISTments records used.
• Two skills only; BKT two-state fit omits explicit misconception state, and adaptive policy update uses a
misspecified fixed gain model.
• Retention gap has forgetting removed by design, so delayed retention equals final state; no empirical forgetting
or transfer model.
• No learner demographics/clustering; no remote, public, merged or archival action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic pilot for GNN Research Study 11. No remote write or public release occurred.
8

## Page 10

8.1
Gate checks
• Learner-disjoint split: True (128 train / 128 held out).
• Same response stream replayed by BKT and mastery predictors: True.
• BKT fit completed for both skills: True; predictions finite: True.
• Equal teaching time (8 sessions) for fixed and adaptive: True; all policies total 12 sessions: True.
• Wait control teaching sessions: True; forgetting removed in retention gap: True.
8.2
Learner-held-out response log loss (128 learners; 16 held-out predictions each)
Predictor
Mean log loss per learner
Per-prediction
BKT (fitted on 128 train learners)
7.8580
0.4911
Rolling mastery rule
8.3608
0.5226
Paired difference (mastery −BKT): +0.5028 per learner, 95% t CI [+0.3725, +0.6330]; mastery lower 32, higher
96, tied 0.
8.2.1
Fitted BKT parameters
Skill
p_init
p_transit
p_guess
p_slip
Train NLL
1
0.4
0.1
0.3
0.05
816.012
2
0.4
0.05
0.2
0.1
784.846
8.3
Synthetic tutoring simulation (256 learners; equal total 12 sessions; 8 teaching
sessions for fixed/adaptive)
Policy
Teaching / test / wait
Retained mastery
Expected retention score
wait
0 / 0 / 12
0.4323
0.4895
teach_fixed
8 / 0 / 4
0.7305
0.7035
test_teach_adaptive
8 / 4 / 0
0.7218
0.6977
8.3.1
Paired retention differences (left minus right across 256 learners)
Pair
Metric
Left
Right
Difference
95% t CI
test_teach_adaptive_minus_teach_fixed
retained_mastery
0.7218
0.7305
-0.0087
[-0.0108,
-0.0066]
test_teach_adaptive_minus_teach_fixed
expected_retention_score
0.6977
0.7035
-0.0058
[-0.0073,
-0.0044]
test_teach_adaptive_minus_wait
retained_mastery
0.7218
0.4323
+0.2895
+0.2799, +0.2992
test_teach_adaptive_minus_wait
expected_retention_score
0.6977
0.4895
+0.2081
+0.2013, +0.2150
9

## Page 11

Pair
Metric
Left
Right
Difference
95% t CI
teach_fixed_minus_wait
retained_mastery
0.7305
0.4323
+0.2982
+0.2886, +0.3079
teach_fixed_minus_wait
expected_retention_score
0.7035
0.4895
+0.2140
+0.2072, +0.2208
8.4
Interpretation boundary
Learner streams, test outcomes and action effects are synthetic; no ASSISTments or other empirical learner records
were used. The response benchmark fits a two-state BKT per skill without an explicit misconception state, so the
generator’s confusable-misconception stress is misspecified for BKT. Action effects are modeled, not identified from
logs; causal tutoring claims require controlled action variation and delayed retention data.
9
Discussion
9.1
What the evidence supports
Learner-held-out response log loss (128 learners, 16 predictions each):
Predictor
Mean log loss per learner
Per prediction
BKT (fit on train learners)
7.8580
0.4911
Rolling mastery rule
8.3608
0.5226
Mastery minus BKT = +0.5028 per learner, 95% t CI [+0.3725, +0.6330]; mastery is worse for 96 learners, better
for 32, tied 0. BKT wins here even though its two-state fit omits the generator’s confusable-misconception state.
Synthetic tutoring simulation (256 learners):
Policy
Teaching/test/wait
Retained mastery
Expected retention score
wait
0 / 0 / 12
0.4323
0.4895
teach_fixed
8 / 0 / 4
0.7305
0.7035
test_teach_adaptive
8 / 4 / 0
0.7218
0.6977
Adaptive testing did not beat fixed teaching under equal teaching time:
retained mastery −0.0087 (95% CI
[-0.0108, -0.0066]) and expected score −0.0058 ([-0.0073, -0.0044]).
Both active policies greatly exceed
wait (+0.2895/+0.2081 adaptive; +0.2982/+0.2140 fixed). In this fixture, noisy diagnostic tests plus a misspecified
update model slightly misallocate teaching relative to even alternation; this is a negative result for the tested
adaptive rule, not evidence against adaptive tutoring in general.
Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Release a prerequisite graph and a trace of
why each item was selected. Logged choices cannot identify the effect of tutoring actions absent from the records.
Reserve causal claims for controlled evaluation.
9.2
Relation to prior work and program context
The anchors recorded for this study ASSISTments [2026]; Teaching theory [2026] provide the domain framing; method-
ological and provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference
10

## Page 12

Institute, 2023, Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or
constructed fixtures.
9.3
Threats to validity and limitations
• Synthetic streams and synthetic action effects; no ASSISTments records used.
• Two skills only; BKT two-state fit omits explicit misconception state, and adaptive policy update uses a
misspecified fixed gain model.
• Retention gap has forgetting removed by design, so delayed retention equals final state; no empirical forgetting
or transfer model.
• No learner demographics/clustering; no remote, public, merged or archival action; prior receipts preserved.
9.4
Implications and next tests
The study’s scale path is: Begin with two prerequisite skills and a confusable misconception. Scale to courses where
the teacher infers a learner model and students infer which explanations help them. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Tutoring and curriculum design is a verified, reproducible local study. Its headline results, gate checks and limitations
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
evidence/bkt-eval-results.json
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
evidence/sample-trace.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
11

## Page 13

File
Role
Scope
evidence/simulation-results.
json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-tutoring.pdf and .html. Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580569, the concept DOI is 10.5281/zen-
odo.25580568, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
12

## Page 14

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
ASSISTments. Assistmentsdata - 2009-2010 assistment data, 2026. URL https://sites.google.com/site/assistmentsd
ata/home/2009-2010-assistment-data. Source anchor recorded in the study proposal.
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
Teaching theory. Active inference and teacher development, 2026. URL https://www.tandfonline.com/doi/full/10.
1080/13664530.2026.2631491. Source anchor recorded in the study proposal.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
13


---
*Extraction method: pymupdf*
