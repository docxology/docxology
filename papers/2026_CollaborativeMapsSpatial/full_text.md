# Full Text: Collaborative maps and spatial memory: which part of a map needs another observation?

> Extracted from `gnn-domain-maps.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Collaborative maps and spatial memory:
which part of a map needs another
observation?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580544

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
Audit mission (equal survey hours; corrected features and remaining hidden feature error) . . . . . . .
8
8.3
Future-edit prediction on held-out regions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.4
Known duplicate-import check
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.5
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
Context. Collaborative maps and spatial memory: which part of a map needs another observation? This study
addresses Which part of a map needs another observation?
within the Active Inference Institute GNN
program, field: Spatial knowledge.
Approach. - Pinned synthetic 12-region grid (4×3), 6 features per region, 30-day edit window, with a region-disjoint
split: development regions 0–5, held-out regions 6–11. - Timestamped edit events per region: local edits plus import
events carrying import_id; repeated events sharing one import_id copy the same source snapshot and are not
independent observations. Hidden audit truth (true_state, mismatch count) and future_edits_next_interval
are stored separately in map-data.json.
- Dedup evidence count = local edits + distinct import_ids.
Known
fixture (4 copies sharing one import marker + 1 local edit) yields 2 independent observations and 3 excess duplicates.
- Equal survey-hour audit policies (1 hour audits 1 region and resolves its current mismatches): budget 5 hours over
all 12 regions, 3 hours over the 6 held-out regions. - oldest_first: maximum staleness 30 −last_observed_day.
- recent_edit_density: maximum raw event count (imports included). - uncertainty: staleness × estimated
change risk (0.04 + 0.03 × dedup_evidence_count).
- 8 tests, 5 evidence files (protocol, map data, mission
results, analysis, report), deterministic replay manifest.
Findings. - Gate passes: region split disjoint; import duplication identified (22 duplicate import events excluded
across 5 regions); audit accounting closes for every run; equal survey hours per universe; prediction baselines com-
puted; dedup evidence beats raw edits. - Audit mission (initial hidden feature error 48 all regions / 17
held-out): all regions — oldest_first corrected 23 (remaining 25), recent_edit_density corrected 24 (remain-
ing 24), uncertainty corrected 24 (remaining 24); held-out regions — oldest_first corrected 10 / remaining 7,
uncertainty 9 / 8, recent_edit_density 8 / 9. Oldest-first is strongest on held-out audit targeting; dedup-aware
uncertainty is competitive but not dominant on this fixture. - Held-out future-edit prediction (19 actual future
edits over 6 regions): raw edit count MAE 2.167, Spearman 0.525; dedup independent evidence MAE 0.833,
Spearman 0.656. Repeated imports create spurious consensus in raw counts while deduplicated evidence improves
both error and rank ordering. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/
analysis.json).
Scope.
Synthetic edit history, named import markers and hidden audit truth; no OpenStreetMap extract,
history interval, contributor records or field audit was downloaded. A later edit informs a model of editing,
not physical map accuracy; repeated imports can create spurious consensus and no geographic claim follows. See
docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: spatial knowledge; paired simulation; evidence registry; reproducibility
6
Introduction
Publish a map of uncertainty and observation age. Repeated imports can create spurious consensus. A later edit
informs a model of editing, while physical accuracy needs independent checks.
This paper reports Collaborative maps and spatial memory in the GNN program’s Adaptive sensing track at
stage Explore. The motivating question is: Which part of a map needs another observation? The study
tests the comparison “Compare oldest-first, recent-edit density and uncertainty sampling. Predict future edits in
held-out regions. Separately score feature error against an independently audited or simulated map.” in a bounded
local design.
Research questions and contributions. The pilot builds: - Pinned synthetic 12-region grid (4×3), 6 features
per region, 30-day edit window, with a region-disjoint split: development regions 0–5, held-out regions 6–11.
-
Timestamped edit events per region: local edits plus import events carrying import_id; repeated events sharing one
import_id copy the same source snapshot and are not independent observations. Hidden audit truth (true_state,
mismatch count) and future_edits_next_interval are stored separately in map-data.json. - Dedup evidence
count = local edits + distinct import_ids. Known fixture (4 copies sharing one import marker + 1 local edit)
yields 2 independent observations and 3 excess duplicates.
- Equal survey-hour audit policies (1 hour audits 1
region and resolves its current mismatches): budget 5 hours over all 12 regions, 3 hours over the 6 held-out regions. -
oldest_first: maximum staleness 30 −last_observed_day. - recent_edit_density: maximum raw event count
6

## Page 8

(imports included). - uncertainty: staleness × estimated change risk (0.04 + 0.03 × dedup_evidence_count).
- 8 tests, 5 evidence files (protocol, map data, mission results, analysis, report), deterministic repl It retains all local
evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal OpenStreetMap history [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Which part of a map needs another observation?
Field / program
Spatial knowledge / Adaptive sensing
Mechanism
Infer feature persistence, coverage gaps and source
dependence from timestamped edits and independent
simulated audits. Revisit, reconcile or defer. Prefer
accurate coverage per survey-hour.
Comparison
Compare oldest-first, recent-edit density and
uncertainty sampling. Predict future edits in held-out
regions. Separately score feature error against an
independently audited or simulated map.
Data
Pinned OpenStreetMap extract and history interval,
import markers and a permitted independent audit or
generated truth layer for the same features.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Which part of a map needs another observation?
• Pinned synthetic protocol: 12 regions (4×3), 6 features/region, 30-day edit history; development regions
0–5, held-out regions 6–11. Import events share named import_id markers; dedup evidence = local edits +
distinct import markers. Hidden audit truth gives per-feature mismatches and future edit counts. Equal-hour
audit policies (oldest_first, recent_edit_density, uncertainty) with budget 5 hours over all regions and
3 over held-out regions; held-out future-edit predictors raw edit count vs dedup evidence (MAE and Spearman).
• Gate satisfied locally: region split disjoint; import duplication identified (22 duplicate import events excluded
across 5 regions; known fixture 4 copies + 1 local →2 independent, excess 3); audit accounting closed; equal
survey hours; prediction baselines computed; dedup beats raw on MAE and Spearman; deterministic replay.
• Findings: held-out future-edit prediction improves with dedup evidence (MAE 0.833 vs 2.167; Spearman 0.656
vs 0.525). Audit correction: all-region budgets correct 24 features for density/uncertainty vs 23 oldest-first;
held-out budgets correct 10 (oldest), 9 (uncertainty), 8 (density). Raw edit density is misled by duplicated
imports; no single policy dominates both universes.
• Out of scope: real OpenStreetMap extract/history, contributor and import metadata, independent physical
audit truth, travel-time survey costs and editor behavior.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved; physical map
accuracy Remains out of scope.
7

## Page 9

8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic map-edit/audit pilot for GNN Research Study 22. No remote write or public release
occurred.
8.1
Gate checks
• Region-disjoint split: True; import duplication identified: True; duplicate import events excluded: 22 across
5 regions.
• Audit accounting closed: True; equal survey hours per universe: True; prediction baselines computed: True;
dedup evidence beats raw edits: True.
8.2
Audit mission (equal survey hours; corrected features and remaining hidden fea-
ture error)
Universe
Policy
Budget
hours
Initial error
Corrected
Remaining
Corrected/h
our
Picked
regions
all_regions oldest_first
5
48
23
25
4.60
[11, 5, 1,
8, 2]
all_regions recent_edit_density
5
48
24
24
4.80
[4, 5, 9, 2,
3]
all_regions uncertainty
5
48
24
24
4.80
[5, 3, 8, 2,
1]
held_out_regions
oldest_first
3
17
10
7
3.33
[11, 8, 9]
held_out_regions
recent_edit_density
3
17
8
9
2.67
[9, 8, 10]
held_out_regions
uncertainty
3
17
9
8
3.00
[8, 11, 10]
8.3
Future-edit prediction on held-out regions
Actual future edits total over 6 held-out regions: 19.
Predictor
MAE
Spearman
raw_edit_count
2.167
0.525
dedup_independent_evidence
0.833
0.656
8.4
Known duplicate-import check
Known 5-event fixture (4 copies sharing one import marker + 1 local edit): independent evidence 2, duplicate excess
3, spurious consensus True.
8.5
Interpretation boundary
Synthetic edit history, named import markers and hidden audit truth; no OpenStreetMap extract, contributor history
or field audit was downloaded. Repeated imports can create spurious consensus in raw edit counts, while deduplicated
evidence improves held-out future-edit prediction and uncertainty sampling audits stale high-risk regions. A later
edit informs a model of editing, not physical map accuracy; no geographic claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: region split disjoint; import duplication identified (22 duplicate import events excluded across 5
regions); audit accounting closes for every run; equal survey hours per universe; prediction baselines computed;
dedup evidence beats raw edits.
8

## Page 10

• Audit mission (initial hidden feature error 48 all regions / 17 held-out): all regions — oldest_first
corrected 23 (remaining 25), recent_edit_density corrected 24 (remaining 24), uncertainty corrected 24 (re-
maining 24); held-out regions — oldest_first corrected 10 / remaining 7, uncertainty 9 / 8, recent_edit_
density 8 / 9. Oldest-first is strongest on held-out audit targeting; dedup-aware uncertainty is competitive
but not dominant on this fixture.
• Held-out future-edit prediction (19 actual future edits over 6 regions): raw edit count MAE 2.167,
Spearman 0.525; dedup independent evidence MAE 0.833, Spearman 0.656. Repeated imports create spurious
consensus in raw counts while deduplicated evidence improves both error and rank ordering.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish a map of uncertainty and observation
age. Repeated imports can create spurious consensus. A later edit informs a model of editing, while physical accuracy
needs independent checks.
9.2
Relation to prior work and program context
The anchors recorded for this study OpenStreetMap history [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic edit history, named import markers and hidden audit truth; no OpenStreetMap extract, history in-
terval, contributor records or field audit was downloaded. A later edit informs a model of editing, not physical
map accuracy; repeated imports can create spurious consensus and no geographic claim follows. See docs/review.md
(docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Start with changes in one neighborhood and scale to an atlas of regions updated by
contributors with different coverage. Separate change in the world from change in its record. Next tests should
preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or
policy alternatives under matched budgets.
9.5
Conclusion
Collaborative maps and spatial memory is a verified, reproducible local study. Its headline results, gate checks and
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
evidence/map-data.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/mission-results.json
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
paper/gnn-domain-maps.pdf and .html. Every numerical statement traces to data/measurements.json and data/
claim_ledger.json, generated deterministically from committed evidence and validated by the Template evidence
registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson et al.,
2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580544, the concept DOI is 10.5281/zen-
odo.25580543, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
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
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
OpenStreetMap history. Planet.osm/full - openstreetmap wiki, 2026. URL https://wiki.openstreetmap.org/wiki/Pl
anet.osm/full. Source anchor recorded in the study proposal.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
