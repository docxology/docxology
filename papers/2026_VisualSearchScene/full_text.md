# Full Text: Visual search and scene construction: which glance reveals the structure of a scene?

> Extracted from `gnn-domain-vision.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Visual search and scene construction: which
glance reveals the structure of a scene?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580573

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
Recognition accuracy versus glimpse budget (40 unseen scenes) . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Synthetic fixation comparison (separate synthetic file, NOT human data)
. . . . . . . . . . . . . . . .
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
Context. Visual search and scene construction: which glance reveals the structure of a scene? This study addresses
Which glance reveals the structure of a scene? within the Active Inference Institute GNN program, field:
Perception.
Approach. - Pinned synthetic 4×4 cell-symbol scenes, 6 classes, 60 scenes (20 development, 40 held-out/unseen),
deterministic noise channel: each cell reveals a class-dependent symbol corrupted uniformly to another symbol
with probability 0.15; cells differ in informativeness (bijective / pair / triple partitions).
- Three equal-budget
glance policies, each glimpse reveals one 3×3 cell patch (9 pixel units); budgets K=1–4 (9/18/27/36 pixel units): -
saliency: synthetic hand-constructed saliency order. - center_bias: center-out cell order. - greedy_information_
gain: chooses the unobserved cell maximizing expected entropy reduction over the 6-class posterior; MAP report. -
Strict visibility audit: only chosen cells enter observations, accessed cells equal chosen cells, posterior uses exactly
observed cells. - Separate synthetic fixation-like distribution (NOT human data) for a gaze comparison via KL and
top-3 overlap; real fixation benchmark out of scope. - 7 tests, 5 evidence files (protocol, scene data, trial results,
analysis, report), deterministic replay manifest.
Findings.
- Gate passes: 480 trial rows over 40 held-out scenes; equal pixel budgets verified for all policies;
visibility mask audit passes; no unobserved cell accessed; separate synthetic fixation file present; greedy reaches top
accuracy at max budget. - Recognition accuracy versus glimpses (40 unseen scenes): - saliency: 0.325 /
0.300 / 0.300 / 0.850 (K=1..4) - center_bias: 0.300 / 0.925 / 0.950 / 0.975 - greedy_information_gain: 0.900
/ 0.750 / 0.975 / 1.000 - Primary K=3 (27 pixel units): greedy 0.975, center bias 0.950, saliency 0.300. Greedy
has the strongest first glance and reaches 1.000 at K=4; center bias is a surprisingly strong second baseline in this
fixture, and greedy dips at K=2 due to noisy-channel tie interactions. - Synthetic fixation comparison (not
human): first-glimpse KL saliency 2.847, center 2.197, greedy 3.450 bits; top-3 overlap 0, 1, 0 respectively. - Full
tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic 4×4 cell-symbol scenes, hand-constructed saliency/center-bias proxies and a synthetic fixation-
like distribution; no MIT/Tübingen saliency benchmark images, real images or human fixations were
downloaded. The fixation comparison is not a human-gaze test; no real-image recognition or gaze claim follows.
See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: perception; paired simulation; evidence registry; reproducibility
6
Introduction
Publish scan paths with per-glimpse posterior changes. Prior active vision work is substantial. The contribution is
a controlled comparison of task success and human gaze under identical visibility constraints.
This paper reports Visual search and scene construction in the GNN program’s Adaptive sensing track at stage
Explore. The motivating question is: Which glance reveals the structure of a scene? The study tests the
comparison “Compare saliency, center bias and greedy information gain with equal pixel budgets. Score recognition
versus glimpses on unseen scenes. Use human fixations separately to test predicted gaze distributions.” in a bounded
local design.
Research questions and contributions. The pilot builds: - Pinned synthetic 4×4 cell-symbol scenes, 6 classes, 60
scenes (20 development, 40 held-out/unseen), deterministic noise channel: each cell reveals a class-dependent symbol
corrupted uniformly to another symbol with probability 0.15; cells differ in informativeness (bijective / pair / triple
partitions). - Three equal-budget glance policies, each glimpse reveals one 3×3 cell patch (9 pixel units); budgets
K=1–4 (9/18/27/36 pixel units): - saliency: synthetic hand-constructed saliency order. - center_bias: center-out
cell order. - greedy_information_gain: chooses the unobserved cell maximizing expected entropy reduction over
the 6-class posterior; MAP report. - Strict visibility audit: only chosen cells enter observations, accessed cells equal
chosen cells, posterior uses exactly observed cells. - Separate synthetic fixation-like distribution (NOT human data)
for a gaze comparison via KL and top-3 overlap; real fixation benchmark out of scope. - 7 tests, 5 evidence files
(protocol, scene data, trial results, analysis, report), deterministic replay manifest. It retains all local evidence and
reports limitations and release boundaries explicitly.
6

## Page 8

6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Fixation benchmark [2026]; Prior active vision [2026]
and follows simulation-study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek
et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain
context and methodological discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Which glance reveals the structure of a scene?
Field / program
Perception / Adaptive sensing
Mechanism
Infer object identity, location and task context from
local image patches. Fixate, zoom, revisit or report.
Balance accurate recognition against viewing time and
movement cost.
Comparison
Compare saliency, center bias and greedy information
gain with equal pixel budgets. Score recognition versus
glimpses on unseen scenes. Use human fixations
separately to test predicted gaze distributions.
Data
Pinned images, task labels, permitted held-out scene
IDs and exact visibility masks. Use a distinct fixation
file for a gaze comparison.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Which glance reveals the structure of a scene?
• Pinned synthetic protocol: 4×4 cells, 6 classes, 60 scenes (20 development, 40 held out), noise 𝜀=0.15 sym-
metric channel, cell informativeness from symbol=(class*(1+cell%3)+row+col)%6. Three policies (saliency,
center_bias, greedy_information_gain) at glimpse budgets K=1..4 with equal 9-pixel patches (9–36 pixel
units); MAP report from posterior over observed cells only. Separate synthetic fixation-like distribution stored
in scene data.
• Gate satisfied locally: equal pixel budgets; visibility mask audit and no-unobserved-cell-access pass on all
480 trials; 40 held-out scenes; separate synthetic fixation present; greedy best at K=4; deterministic replay.
• Findings:
accuracy K=1..4:
saliency .325/.300/.300/.850;
center bias .300/.925/.950/.975;
greedy
.900/.750/.975/1.000.
Primary K=3: greedy .975 vs center .950 vs saliency .300.
Synthetic fixation KL:
saliency 2.847, center 2.197, greedy 3.450 bits (top-3 overlaps 0/1/0).
• Out
of
scope:
real
images,
saliency
benchmark
data,
human
fixation
files
matched
to
tasks,
zoom/revisit/movement cost, learned object detectors.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved; gaze compari-
son explicitly synthetic.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic masked-cell scene pilot for GNN Research Study 26. No remote write or public release
occurred.
7

## Page 9

8.1
Gate checks
• Trial rows 480 across 40 held-out scenes; equal pixel budget all policies: True; visibility mask ok: True; no
unobserved cell accessed: True.
• Separate synthetic fixation-like file present: True; greedy best at max budget: True; primary glimpse budget
3.
8.2
Recognition accuracy versus glimpse budget (40 unseen scenes)
Policy
K=1
K=2
K=3
K=4
Pixel units at K
saliency
0.325
0.300
0.300
0.850
9/18/27/36
center_bias
0.300
0.925
0.950
0.975
9/18/27/36
greedy_information_gain
0.900
0.750
0.975
1.000
9/18/27/36
Primary budget K=3 (27 pixel units): saliency 0.300, center_bias 0.950, greedy_information_gain 0.975.
8.3
Synthetic fixation comparison (separate synthetic file, NOT human data)
Policy
First-glimpse KL (bits)
Top-3 overlap
Predicted first cell
saliency
2.847
0
11
center_bias
2.197
1
5
greedy_information_gain
3.450
0
0
8.4
Interpretation boundary
Synthetic 4x4 cell-symbol scenes with hand-constructed saliency/center-bias proxies and a separate synthetic fixation-
like distribution; no MIT/Tubingen images, real saliency models or human fixation data were downloaded. Greedy
information gain matches the equal-pixel-budget visibility constraints and reaches top recognition at larger budgets,
while the fixation comparison is only a synthetic gaze-distribution check; no human gaze or real-image claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: 480 trial rows over 40 held-out scenes; equal pixel budgets verified for all policies; visibility mask
audit passes; no unobserved cell accessed; separate synthetic fixation file present; greedy reaches top accuracy
at max budget.
• Recognition accuracy versus glimpses (40 unseen scenes):
– saliency: 0.325 / 0.300 / 0.300 / 0.850 (K=1..4)
– center_bias: 0.300 / 0.925 / 0.950 / 0.975
– greedy_information_gain: 0.900 / 0.750 / 0.975 / 1.000
– Primary K=3 (27 pixel units): greedy 0.975, center bias 0.950, saliency 0.300. Greedy has the strongest
first glance and reaches 1.000 at K=4; center bias is a surprisingly strong second baseline in this fixture,
and greedy dips at K=2 due to noisy-channel tie interactions.
• Synthetic fixation comparison (not human): first-glimpse KL saliency 2.847, center 2.197, greedy 3.450
bits; top-3 overlap 0, 1, 0 respectively.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish scan paths with per-glimpse posterior
changes. Prior active vision work is substantial. The contribution is a controlled comparison of task success and
human gaze under identical visibility constraints.
8

## Page 10

9.2
Relation to prior work and program context
The anchors recorded for this study Fixation benchmark [2026]; Prior active vision [2026] provide the domain
framing; methodological and provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b,
Active Inference Institute, 2023, Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its
synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic 4×4 cell-symbol scenes, hand-constructed saliency/center-bias proxies and a synthetic fixation-like distribu-
tion; no MIT/Tübingen saliency benchmark images, real images or human fixations were downloaded.
The fixation comparison is not a human-gaze test; no real-image recognition or gaze claim follows. See docs/review.md
(docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Build from a masked array to objects in scenes and sequential tasks. Replace static binary
occupancy with uncertain scene structure, partial visibility and a moving field of view. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Visual search and scene construction is a verified, reproducible local study. Its headline results, gate checks and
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
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/report.md
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/scene-data.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
9

## Page 11

File
Role
Scope
evidence/trial-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-vision.pdf and .html. Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580573, the concept DOI is 10.5281/zen-
odo.25580572, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Fixation benchmark. Mit/tübingen saliency benchmark, 2026. URL https://saliency.tuebingen.ai/datasets.html.
Source anchor recorded in the study proposal.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Prior active vision. Scene construction, visual foraging, and active inference., 2026. URL https://pubmed.ncbi.nlm.
nih.gov/27378899/. Source anchor recorded in the study proposal.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
