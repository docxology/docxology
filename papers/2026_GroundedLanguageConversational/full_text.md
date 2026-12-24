# Full Text: Grounded language and conversational repair: when is a question better than a guess?

> Extracted from `gnn-domain-language.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Grounded language and conversational
repair: when is a question better than a
guess?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580011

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
Human clarification prediction on held-out scene groups . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Simulated respondent accuracy by turn budget (held-out scenes)
. . . . . . . . . . . . . . . . . . . . .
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
Context.
Grounded language and conversational repair: when is a question better than a guess?
This study
addresses When is a question better than a guess? within the Active Inference Institute GNN program, field:
Communication.
Approach. - 8 synthetic scene/dialogue groups × 24 scenes (4 objects; color/shape/size attributes). Train groups
0–5, held-out groups 6–7 (48 held-out scenes; no group overlap). - Speaker utterance mentions one or two target
attributes; listener candidates are objects matching all mentioned values.
Synthetic human_asked labels use an
entropy + group-bias probability; a Laplace-smoothed empirical baseline by candidate count is fit on train groups
and scored on held-out labels. - Policies under a shared deterministic truthful simulated respondent and turn budgets
1/2/3: never_ask, always_ask (fixed color then shape while a guess turn remains), and entropy_threshold (ask
the attribute maximizing expected entropy reduction while entropy > 0.5 bits and a guess turn remains).
Findings. - Gate passes: group split disjoint; train labels 54 asked/both classes and held-out labels 21 asked/both
classes; clarification baseline finite; shared respondent and budgets; 7 tests, 5 evidence files replayed. - Human
clarification prediction (held-out 48 scenes): empirical baseline Brier 0.1607 / log loss 0.4973; never_ask
accuracy 0.5625, Brier 0.4375; always_ask accuracy 0.4375, Brier 0.5625; entropy_threshold accuracy 0.8125,
Brier 0.1875, log loss 0.5173. - Simulated respondent: at turn budget 3, never_ask accuracy 0.7708 with 0
questions; always_ask 0.9792 with 2.0 mean questions and 0.500 unnecessary-question rate (asks even when candi-
dates unique); entropy_threshold 1.0000 accuracy with 0.521 mean questions and 0.000 unnecessary questions.
At budget 2, entropy_threshold already reaches 1.000 vs 0.9375 for always_ask. - Full tables: evidence/report.md
(evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic scenes, synthetic human clarification labels and a deterministic truthful simulated respondent;
CoDraw-iCR was not downloaded. Group split blocks scene-family leakage only in this fixture. Counterfactual
answers depend on the declared respondent model; no human clarification effect or real dialogue claim follows. See
docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: communication; paired simulation; evidence registry; reproducibility
6
Introduction
Release a replay showing alternative referents and the question that would separate them. Counterfactual answers
require a respondent model. A recorded dialogue supplies one realized path.
This paper reports Grounded language and conversational repair in the GNN program’s Shared understanding
track at stage Extend. The motivating question is: When is a question better than a guess? The study tests
the comparison “Withhold later turns. Compare always-ask, never-ask and entropy-threshold policies. Score human
clarification prediction on held-out dialogues and scene accuracy per turn with a simulated respondent.” in a bounded
local design.
Research questions and contributions. The pilot builds: - 8 synthetic scene/dialogue groups × 24 scenes (4
objects; color/shape/size attributes). Train groups 0–5, held-out groups 6–7 (48 held-out scenes; no group overlap).
- Speaker utterance mentions one or two target attributes; listener candidates are objects matching all mentioned
values. Synthetic human_asked labels use an entropy + group-bias probability; a Laplace-smoothed empirical baseline
by candidate count is fit on train groups and scored on held-out labels. - Policies under a shared deterministic truthful
simulated respondent and turn budgets 1/2/3: never_ask, always_ask (fixed color then shape while a guess turn
remains), and entropy_threshold (ask the attribute maximizing expected entropy reduction while entropy > 0.5
bits and a guess turn remains). It retains all local evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal CoDraw-iCR [2026] and follows simulation-study,
preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b,
Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological disci-
pline; they do not validate the synthetic pilot or imply field performance.
6

## Page 8

6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
When is a question better than a guess?
Field / program
Communication / Shared understanding
Mechanism
Infer intended objects, relations and shared knowledge
from an instruction and partial scene. Ask a contrastive
question, place an object or revise. Minimize scene
errors and unnecessary turns.
Comparison
Withhold later turns. Compare always-ask, never-ask
and entropy-threshold policies. Score human
clarification prediction on held-out dialogues and scene
accuracy per turn with a simulated respondent.
Data
CoDraw-iCR release files with dialogue IDs, scenes,
clarification turns and their applicable terms. Supply a
separately versioned simulated respondent.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: When is a question better than a guess?
• Pinned synthetic protocol: 8 scene groups × 24 scenes (seeds 16000+id; group biases listed in protocol).
4 distinct objects/scene with attributes color/shape/size; utterance mentions one or two target attributes;
listener candidate set matches all mentioned values; human_asked label from clip(0.14 + 0.38entropy +
0.12group_bias) seeded draw.
Train groups 0–5; held-out groups 6–7.
Simulated respondent answers at-
tributes truthfully and deterministically; policies never_ask / always_ask / entropy_threshold (threshold 0.5
bits, max turns 1/2/3, final deterministic guess).
• Gate satisfied locally: disjoint group split; train/held labels both classes; empirical Laplace candidate-
count clarification baseline trained on training groups and scored on held-out; shared respondent/budgets;
deterministic replay.
• Findings: entropy-threshold policy matches held-out human clarification labels best (accuracy .8125 vs .5625
never / .4375 always; Brier .1875 vs .4375/.5625, empirical baseline .1607). In simulation entropy_threshold
achieves 1.0 accuracy with .521 mean questions and zero unnecessary questions; always_ask reaches .9792 with
2.0 questions and 50% unnecessary question scenes; never_ask .7708 with 0 questions.
• Out of scope: CoDraw-iCR ingestion, human annotations, noisy or strategic respondents, multi-turn speaker
behavior, real dialogue leakage tests.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic reference-game pilot for GNN Research Study 16. No remote write or public release
occurred.
8.1
Gate checks
• Scene/dialogue group split disjoint: True (6 train / 2 held out).
• Labels both classes: train True (asked 54), held out True (asked 21).
• Clarification baseline finite: True; held-out scenes: 48; shared respondent/budgets: True.
7

## Page 9

8.2
Human clarification prediction on held-out scene groups
Predictor
Accuracy
Brier
Log loss
Predicted ask rate
empirical candidate-count baseline
—
0.1607
0.4973
—
never_ask
0.5625
0.4375
1.0666
0.0000
always_ask
0.4375
0.5625
1.3413
1.0000
entropy_threshold
0.8125
0.1875
0.5173
0.5000
8.3
Simulated respondent accuracy by turn budget (held-out scenes)
Policy
Budget 1
accuracy
Budget 2
accuracy
Budget 3
accuracy
Mean
questions at 3
Mean turns at
3
Unnecessary
question rate
at 3
never_ask
0.7708
0.7708
0.7708
0.000
1.000
0.000
always_ask
0.7708
0.9375
0.9792
2.000
3.000
0.500
entropy_threshold
0.7708
1.0000
1.0000
0.521
1.521
0.000
8.4
Interpretation boundary
Synthetic reference scenes, synthetic human clarification labels and a deterministic truthful simulated respondent;
CoDraw-iCR was not downloaded. Counterfactual answers depend on the declared respondent model and do not
establish human clarification effects. Group split blocks scene-family leakage only in this synthetic fixture.
9
Discussion
9.1
What the evidence supports
• Gate passes: group split disjoint; train labels 54 asked/both classes and held-out labels 21 asked/both classes;
clarification baseline finite; shared respondent and budgets; 7 tests, 5 evidence files replayed.
• Human clarification prediction (held-out 48 scenes): empirical baseline Brier 0.1607 / log loss 0.4973;
never_ask accuracy 0.5625, Brier 0.4375; always_ask accuracy 0.4375, Brier 0.5625; entropy_threshold
accuracy 0.8125, Brier 0.1875, log loss 0.5173.
• Simulated respondent: at turn budget 3, never_ask accuracy 0.7708 with 0 questions; always_ask 0.9792
with 2.0 mean questions and 0.500 unnecessary-question rate (asks even when candidates unique); entropy_
threshold 1.0000 accuracy with 0.521 mean questions and 0.000 unnecessary questions.
At budget 2,
entropy_threshold already reaches 1.000 vs 0.9375 for always_ask.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Release a replay showing alternative referents
and the question that would separate them. Counterfactual answers require a respondent model. A recorded dialogue
supplies one realized path.
9.2
Relation to prior work and program context
The anchors recorded for this study CoDraw-iCR [2026] provide the domain framing; methodological and provenance
practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman,
2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic scenes, synthetic human clarification labels and a deterministic truthful simulated respondent; CoDraw-
iCR was not downloaded.
Group split blocks scene-family leakage only in this fixture.
Counterfactual an-
swers depend on the declared respondent model; no human clarification effect or real dialogue claim follows. See
docs/review.md (docs/review.md).
8

## Page 10

9.4
Implications and next tests
The study’s scale path is: Start with a speaker describing a scene to a listener, then add several partners, shared
reference and evolving conventions. Extend linguistic inference into consequential action. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Grounded language and conversational repair is a verified, reproducible local study. Its headline results, gate checks
and limitations are recorded in the committed evidence and summarized in the results; empirical and deployment
claims remain outside this pilot unless independently validated.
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
evidence/baseline-
clarification.json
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
evidence/scene-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-language.pdf and .html. Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
9

## Page 11

This is a public research preprint: the version DOI is 10.5281/zenodo.25580011, the concept DOI is 10.5281/zen-
odo.25580010, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
CoDraw-iCR. Instruction clarification requests in multimodal collaborative dialogue games: Tasks, and an analysis
of the codraw dataset, 2026. URL https://aclanthology.org/2023.eacl-main.169/. Source anchor recorded in the
study proposal.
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
