# Full Text: Team sport and collective anticipation: can local views explain a team's next pass?

> Extracted from `gnn-domain-sport.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Team sport and collective anticipation: can
local views explain a team’s next pass?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580185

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
Held-out next-receiver prediction (20 events from 2 held-out matches)
. . . . . . . . . . . . . . . . . .
8
8.3
Alternative-action simulator (held-out events; simulator only) . . . . . . . . . . . . . . . . . . . . . . .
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
Context. Team sport and collective anticipation: can local views explain a team’s next pass? This study addresses
Can local views explain a team’s next pass? within the Active Inference Institute GNN program, field: Joint
action.
Approach. - Pinned synthetic pass-event fixture: 6 matches (4 development, 2 held-out), 10 events per match
(60 events), each with carrier, 4 visible teammates, visible opponents, match/possession IDs and monotonic clocks.
Visibility mask radius 16: entities beyond the radius are stored only as hidden_entities and never read by predic-
tors. - Ground-truth next receiver sampled from a softmax (temperature 0.55) over visible teammates with utility
0.45⋅openness/20 + 0.35⋅lane/20 + 0.5⋅trajectory_lead. - Three predictors sharing identical masked obser-
vations, temperature fit per predictor on development matches via deterministic grid: - nearest_player: score
−distance/10. - geometry_only: 0.6⋅openness/20 + 0.4⋅lane/20. - trajectory_based: 0.35⋅openness/20 +
0.3⋅lane/20 + 0.55⋅trajectory_lead. - Held-out scoring: next-receiver log loss, top-1 accuracy, multiclass Brier,
top-1 confidence and 5-bin ECE. - Deterministic action simulator on held-out events only: model_pass (trajectory top
teammate), carry and delay scored by retention probability, progress and expected value retention⋅progress −
(1−retention)⋅8. - 7 tests, 5 evidence files (protocol, match data, evaluation results, analysis, report), deterministic
replay manifest.
Findings. - Gate passes: 6 matches / 60 events; match split disjoint with alignment checked at pass events (mono-
tonic clocks, tamper rejections); shared visibility masks and hidden-entity exclusion audited; held-out evaluations
complete; trajectory predictor best log loss; action simulator evaluated. - Held-out next-receiver prediction (20
events): - nearest_player (T=12.0): log loss 1.3932, accuracy 0.050, Brier 0.7535, ECE 0.206. - geometry_only
(T=0.5): log loss 1.4353, accuracy 0.250, Brier 0.7667, ECE 0.089. - trajectory_based (T=0.5): log loss 1.2150,
accuracy 0.450, Brier 0.6756, ECE 0.028. - Action simulator (held-out events, simulator only): model_pass
retention 0.814 / progress −1.80 / expected −3.030; carry 0.747 / 2.50 / −0.155; delay 0.858 / −1.00 / −1.994.
The top-probability pass is not progress-aware in this fixture and carry has the best simulated expected value; this
is a simulator trade-off only. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/
analysis.json).
Scope. Synthetic 6-match, 60-event pass snapshot fixture with a separately stored visibility mask; no Metrica
sample tracking/event files, real player trajectories, gaze or mental states were downloaded. Predic-
tors share masked observations and trajectory features improve held-out log loss; alternative actions are evaluated
only in a deterministic simulator. Real intent and action-effect claims remain out of scope. See docs/review.md
(docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: joint action; paired simulation; evidence registry; reproducibility
6
Introduction
Release a synchronized field replay showing what each simulated player could see. Use sample data for the prototype.
Tracking coordinates do not reveal gaze or establish a player’s mental state.
This paper reports Team sport and collective anticipation in the GNN program’s Shared understanding track
at stage Explore. The motivating question is: Can local views explain a team’s next pass? The study tests
the comparison “Compare nearest-player, geometry-only and trajectory-based predictors at matched visibility. Score
next-receiver log loss and calibration on held-out matches. Evaluate alternative actions only in a simulator.” in a
bounded local design.
Research questions and contributions. The pilot builds: - Pinned synthetic pass-event fixture: 6 matches (4
development, 2 held-out), 10 events per match (60 events), each with carrier, 4 visible teammates, visible opponents,
match/possession IDs and monotonic clocks. Visibility mask radius 16: entities beyond the radius are stored only as
hidden_entities and never read by predictors. - Ground-truth next receiver sampled from a softmax (temperature
0.55) over visible teammates with utility 0.45⋅openness/20 + 0.35⋅lane/20 + 0.5⋅trajectory_lead. - Three pre-
dictors sharing identical masked observations, temperature fit per predictor on development matches via deterministic
grid: - nearest_player: score −distance/10. - geometry_only: 0.6⋅openness/20 + 0.4⋅lane/20. - trajectory_
6

## Page 8

based: 0.35⋅openness/20 + 0.3⋅lane/20 + 0.55⋅trajectory_lead. - Held-out scoring: next-receiver log loss, top-
1 accuracy, multiclass Brier, top-1 confidence and 5-bin ECE. - Deterministic action simulator on held-out events
only: model_pass (trajectory top teammate), carry and delay scored by retention probability, progress and ex-
pected value retention⋅progress −(1−retention)⋅8. - 7 tests, 5 evidence files (prot It retains all local evidence
and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Metrica tracking [2026]; Prior sport theory [2026]
and follows simulation-study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek
et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain
context and methodological discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Can local views explain a team’s next pass?
Field / program
Joint action / Shared understanding
Mechanism
Estimate intended runs, open passing lanes and team
intent from short movement histories under synthetic
viewing masks. Pass, carry or delay. Trade possession
retention against progress.
Comparison
Compare nearest-player, geometry-only and
trajectory-based predictors at matched visibility. Score
next-receiver log loss and calibration on held-out
matches. Evaluate alternative actions only in a
simulator.
Data
Pinned, permitted Metrica tracking and event files
aligned by clock, with match and possession IDs and
separately documented synthetic visibility masks.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Can local views explain a team’s next pass?
• Pinned synthetic protocol: 6 matches (4 development, 2 held out), 10 events/match (60 events), visibility
radius 16 with hidden entities stored separately; next receiver sampled from temperature-0.55 softmax utility
over visible teammates. Predictors nearest/geometry/trajectory share the same masked view; temperature
fit per predictor on development matches. Held-out log loss, accuracy, multiclass Brier, top-1 ECE (5 bins);
action simulator on held-out events for model_pass/carry/delay with expected value = retentionprogress -
(1-retention)8.
• Gate satisfied locally: matches disjoint and pass-event alignment valid (tamper rejection for nonvisible
receiver and nonpositive clock); shared visibility masks and hidden-entity exclusion verified; held-out evaluation
complete; trajectory best log loss; action simulator evaluated; deterministic replay.
• Findings: held-out log loss: trajectory 1.2150 (acc .450, Brier .6756, ECE .028), nearest 1.3932 (acc .050, ECE
.206), geometry 1.4353 (acc .250, ECE .089). Action simulator mean retention/progress/expected: model_pass
.814/-1.80/-3.030; carry .747/2.50/-0.155; delay .858/-1.00/-1.994.
• Out of scope: real Metrica tracking/events, player gaze/intent, richer visibility (cones, occlusion), learned
trajectory predictors, real action effects outside simulator.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
7

## Page 9

8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic pass-event pilot for GNN Research Study 29. No remote write or public release occurred.
8.1
Gate checks
• Events 60; matches 6 (development [0, 1, 2, 3], held out [4, 5]); matches disjoint: True; alignment checked at
pass events: True; clocks monotonic: True.
• Shared visibility masks: True; hidden entities excluded from predictor inputs: True; held-out evaluations
complete: True; trajectory predictor best log loss: True; action simulator evaluated: True (tamper checks:
{‘rejects_nonvisible_receiver’: True, ‘rejects_nonpositive_clock’: True}).
8.2
Held-out next-receiver prediction (20 events from 2 held-out matches)
Predictor
Fitted
temperature
Log loss
Accuracy
Multiclass
Brier
Top-1
confidence
Top-1 ECE
nearest_player
12.0
1.3932
0.050
0.7535
0.256
0.206
geometry_only
0.5
1.4353
0.250
0.7667
0.339
0.089
trajectory_based
0.5
1.2150
0.450
0.6756
0.459
0.028
8.3
Alternative-action simulator (held-out events; simulator only)
Action
Mean retention probability
Mean progress units
Mean expected value
model_pass
0.814
-1.80
-3.030
carry
0.747
2.50
-0.155
delay
0.858
-1.00
-1.994
8.4
Interpretation boundary
Synthetic 6-match, 60-event pass snapshot fixture with a separately stored visibility mask; no Metrica sample track-
ing/event files, real player trajectories, gaze or mental states were downloaded. Predictors share the same masked
observations and trajectory features improve held-out next-receiver log loss; alternative passing, carrying and de-
laying actions are evaluated only in a deterministic simulator. Real intent and action-effect claims remain out of
scope.
9
Discussion
9.1
What the evidence supports
• Gate passes: 6 matches / 60 events; match split disjoint with alignment checked at pass events (monotonic
clocks, tamper rejections); shared visibility masks and hidden-entity exclusion audited; held-out evaluations
complete; trajectory predictor best log loss; action simulator evaluated.
• Held-out next-receiver prediction (20 events):
– nearest_player (T=12.0): log loss 1.3932, accuracy 0.050, Brier 0.7535, ECE 0.206.
– geometry_only (T=0.5): log loss 1.4353, accuracy 0.250, Brier 0.7667, ECE 0.089.
– trajectory_based (T=0.5): log loss 1.2150, accuracy 0.450, Brier 0.6756, ECE 0.028.
• Action simulator (held-out events, simulator only): model_pass retention 0.814 / progress −1.80 /
expected −3.030; carry 0.747 / 2.50 / −0.155; delay 0.858 / −1.00 / −1.994. The top-probability pass is
not progress-aware in this fixture and carry has the best simulated expected value; this is a simulator trade-off
only.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
8

## Page 10

The comparison is bounded by the recorded gate and release boundary: Release a synchronized field replay showing
what each simulated player could see. Use sample data for the prototype. Tracking coordinates do not reveal gaze
or establish a player’s mental state.
9.2
Relation to prior work and program context
The anchors recorded for this study Metrica tracking [2026]; Prior sport theory [2026] provide the domain framing;
methodological and provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active
Inference Institute, 2023, Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic
or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic 6-match, 60-event pass snapshot fixture with a separately stored visibility mask; no Metrica sample
tracking/event files, real player trajectories, gaze or mental states were downloaded. Predictors share
masked observations and trajectory features improve held-out log loss; alternative actions are evaluated only in a deter-
ministic simulator. Real intent and action-effect claims remain out of scope. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Move from three-player passing patterns to full football possessions and changing forma-
tions. Model teammates and opponents with different observations of the same play. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Team sport and collective anticipation is a verified, reproducible local study. Its headline results, gate checks and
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
evidence/evaluation-results.
json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
9

## Page 11

File
Role
Scope
evidence/match-data.json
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
paper/gnn-domain-sport.pdf and .html.
Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580185, the concept DOI is 10.5281/zen-
odo.25580184, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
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
Metrica tracking. Github - metrica-sports/sample-data: Metrica sports sample tracking and event data ⋅github,
2026. URL https://github.com/metrica-sports/sample-data. Source anchor recorded in the study proposal.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Prior sport theory. An active inference account of skilled anticipation in sport, 2026. URL https://doi.org/10.1007/
s40279-022-01689-w. Source anchor recorded in the study proposal.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
