# Full Text: Fisheries and changing ecosystems: when should a manager buy a better survey?

> Extracted from `gnn-domain-fisheries.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Fisheries and changing ecosystems: when
should a manager buy a better survey?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25581605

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
Regime comparison (mean over 16 seeds per regime/policy) . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Catchability diagnostic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
Context. Fisheries and changing ecosystems: when should a manager buy a better survey? This study addresses
When should a manager buy a better survey? within the Active Inference Institute GNN program, field:
Ecological governance.
Approach. - 40-year synthetic stock with logistic growth (initial biomass 80, carrying capacity 100, intrinsic growth
0.45, reference point 40).
Survey index is q_t ⋅B ⋅survey_noise; CPUE proxy is B ⋅cpue_noise (idealized
unbiased proxy; sd 0.08 and 0.10).
- Three deterministic catchability regimes: stable (q=1), rising (q_t = 1
+ 0.025⋅year, e.g. technology/catchability increase), and falling (q_t = max(0.35, 1 −0.020⋅year)).
- 16
seeds × 3 regimes × 3 policies = 144 trajectories: fixed survey threshold (assumes q=1), precautionary survey
threshold (q=1, conservative harvest rule), and joint monitoring (compares survey with CPUE; uses CPUE proxy
when |log(q_hat)| > 0.12; 2× monitoring cost). - 7 tests, 5 evidence files, deterministic replay manifest.
Findings. - Gate passes: known fixed-survey trajectory reproduced (max error 0.0); catchability diagnostic holds
true biomass fixed at 100 while survey index moves (147.5 rising / 62.0 falling) and joint monitoring recovers q
exactly noise-free; all trajectory values finite. - Rising catchability (mean 16 seeds): fixed survey policy spends
0.06 mean years below the reference point and ends at 41.1 biomass vs 0.00 years and 56.3–57.8 final biomass
under precautionary/joint policies; fixed policy reports the highest total yield (478.3) because it harvests harder
on the inflated survey index. Joint monitoring matches fixed yield with 2× monitoring cost; precautionary policy
trades yield (435.1) for lower biomass risk. - Falling catchability: fixed survey ends at 83.2 biomass (357.3 yield),
precautionary at 93.2 (228.9 yield), joint at 57.8 (456.0 yield, 2× cost). - Stable: all policies have 0 years below
reference; fixed and joint about 456 total yield, precautionary 368.0 with higher final biomass (72.2). - Full tables:
evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic stock dynamics, deterministic catchability regimes and an idealized CPUE proxy; openMSE and
real licensed surveys were not downloaded. The diagnostic shows an easier observation can look like biomass
growth when catchability is assumed fixed; no real stock-management or fisheries claim follows. See docs/review.md
(docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: ecological governance; paired simulation; evidence registry; reproducibility
6
Introduction
Release scenario files with independent population and decision models. Vary catchability without changing biomass.
Test whether agents mistake easier observation for population growth.
This paper reports Fisheries and changing ecosystems in the GNN program’s Resource allocation track at stage
Extend. The motivating question is: When should a manager buy a better survey? The study tests the
comparison “In openMSE scenarios compare fixed surveys and a biomass threshold rule to joint monitoring and
management. Score time below a stock reference point, yield variability and monitoring cost across unseen regimes.”
in a bounded local design.
Research questions and contributions. The pilot builds: - 40-year synthetic stock with logistic growth (ini-
tial biomass 80, carrying capacity 100, intrinsic growth 0.45, reference point 40).
Survey index is q_t ⋅B ⋅
survey_noise; CPUE proxy is B ⋅cpue_noise (idealized unbiased proxy; sd 0.08 and 0.10). - Three determin-
istic catchability regimes: stable (q=1), rising (q_t = 1 + 0.025⋅year, e.g. technology/catchability increase),
and falling (q_t = max(0.35, 1 −0.020⋅year)). - 16 seeds × 3 regimes × 3 policies = 144 trajectories: fixed
survey threshold (assumes q=1), precautionary survey threshold (q=1, conservative harvest rule), and joint mon-
itoring (compares survey with CPUE; uses CPUE proxy when |log(q_hat)| > 0.12; 2× monitoring cost). - 7
tests, 5 evidence files, deterministic replay manifest. It retains all local evidence and reports limitations and release
boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal openMSE [2026] and follows simulation-study, prereg-
istration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active
6

## Page 8

Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological discipline;
they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
When should a manager buy a better survey?
Field / program
Ecological governance / Resource allocation
Mechanism
Infer biomass, recruitment regime and sampling bias
from surveys, effort and catch. Purchase a simulated
survey, revise a harvest rule or wait. Use explicit
preferences for stock persistence and stable yield.
Comparison
In openMSE scenarios compare fixed surveys and a
biomass threshold rule to joint monitoring and
management. Score time below a stock reference point,
yield variability and monitoring cost across unseen
regimes.
Data
Pinned openMSE operating models with separate
recruitment, observation and management components,
known recovery trajectories and recorded scenario seeds.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: What happens when catchability changes and may be mistaken for biomass change?
• Pinned synthetic protocol: 40-year logistic stock, B0=80, K=100, r=0.45, reference point 40. Survey index
q_t⋅B⋅noise (sd .08), CPUE proxy B⋅noise (sd .10), 16 seeds per regime × 3 regimes × 3 policies (144 trajec-
tories). Catchability: stable 1; rising 1+0.025t; falling max(.35,1−.020t). Policies: fixed survey threshold,
precautionary survey threshold, joint monitoring (CPUE-proxy fallback when |log q_hat|>.12).
• Gate satisfied locally: zero-noise fixed-survey trajectory reproduced with zero error; catchability diagnostic
keeps true biomass fixed while survey index changes and recovers q exactly; all values finite; deterministic
replay.
• Findings: rising catchability under fixed survey policy yields 0.06 mean years below reference vs 0.00 for
precautionary and joint policies; survey diagnostic misreads true biomass 100 as 147.5 rising / 62.0 falling.
Joint monitoring restores yield (456.2 rising) at 2× monitoring cost; precautionary policy gives up yield for
biomass buffer (56.3–57.8 final biomass).
• Out of scope: openMSE ingestion, licensed survey data, real CPUE hyperstability/effort confounding, multi-
species and spatial dynamics, stochastic catchability learning.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic stock-survey-fleet pilot for GNN Research Study 17. No remote write or public release
occurred.
8.1
Gate checks
• Trajectory rows 144; finite: True; known fixed-survey trajectory reproduced: True (max error 0.0e+00).
• Catchability varies without biomass change: True; fixed assumption misreads rising q: True; joint q recovery
noise-free: True.
7

## Page 9

8.2
Regime comparison (mean over 16 seeds per regime/policy)
Regime
Policy
Years below
reference
Final
biomass
Total yield
Yield CV
Monitoring
cost/yr
Collapse
rate
stable
fixed_survey_threshold
0.00
58.0
456.1
0.188
1.00
0.000
stable
precautionary_threshold
0.00
72.2
368.0
0.135
1.00
0.000
stable
joint_monitoring
0.00
57.6
456.2
0.197
2.00
0.000
rising
fixed_survey_threshold
0.06
41.1
478.3
0.166
1.00
0.000
rising
precautionary_threshold
0.00
56.3
435.1
0.101
1.00
0.000
rising
joint_monitoring
0.00
57.8
456.2
0.198
2.00
0.000
falling
fixed_survey_threshold
0.00
83.2
357.3
0.327
1.00
0.000
falling
precautionary_threshold
0.00
93.2
228.9
0.434
1.00
0.000
falling
joint_monitoring
0.00
57.8
456.0
0.201
2.00
0.000
8.3
Catchability diagnostic
Regime
q year 20
True B
Survey index
Fixed apparent B
Joint q hat
stable
1.000
100
100.0
100.0
1.000
rising
1.475
100
147.5
147.5
1.475
falling
0.620
100
62.0
62.0
0.620
8.4
Interpretation boundary
Synthetic stock dynamics, deterministic catchability regimes and an idealized CPUE proxy; openMSE and real
licensed surveys were not used. The diagnostic shows an easier observation can look like biomass growth if catchability
is assumed fixed; no real stock-management claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: known fixed-survey trajectory reproduced (max error 0.0); catchability diagnostic holds true
biomass fixed at 100 while survey index moves (147.5 rising / 62.0 falling) and joint monitoring recovers q
exactly noise-free; all trajectory values finite.
• Rising catchability (mean 16 seeds): fixed survey policy spends 0.06 mean years below the reference point
and ends at 41.1 biomass vs 0.00 years and 56.3–57.8 final biomass under precautionary/joint policies; fixed
policy reports the highest total yield (478.3) because it harvests harder on the inflated survey index. Joint
monitoring matches fixed yield with 2× monitoring cost; precautionary policy trades yield (435.1) for lower
biomass risk.
• Falling catchability: fixed survey ends at 83.2 biomass (357.3 yield), precautionary at 93.2 (228.9 yield),
joint at 57.8 (456.0 yield, 2× cost).
• Stable: all policies have 0 years below reference; fixed and joint about 456 total yield, precautionary 368.0
with higher final biomass (72.2).
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Release scenario files with independent
population and decision models. Vary catchability without changing biomass. Test whether agents mistake easier
observation for population growth.
9.2
Relation to prior work and program context
The anchors recorded for this study openMSE [2026] provide the domain framing; methodological and provenance
practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman,
2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
8

## Page 10

9.3
Threats to validity and limitations
Synthetic stock dynamics, deterministic catchability regimes and an idealized CPUE proxy; openMSE and real
licensed surveys were not downloaded.
The diagnostic shows an easier observation can look like biomass
growth when catchability is assumed fixed; no real stock-management or fisheries claim follows. See docs/review.md
(docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Build a stock, survey and fleet loop, then add multiple stocks, regions and management
bodies. Couple costly observation to slow recovery under competing ecological hypotheses. Next tests should preserve
the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy
alternatives under matched budgets.
9.5
Conclusion
Fisheries and changing ecosystems is a verified, reproducible local study.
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
evidence/diagnostics.json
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
evidence/trajectory-results.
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
9

## Page 11

paper/gnn-domain-fisheries.pdf and .html.
Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25581605, the concept DOI is 10.5281/zen-
odo.25579918, the source release is v2026.12.23.1, and no peer review is implied. All findings remain bounded by the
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
openMSE. openmse technical manual, 2026. URL https://docs.openmse.com/index.html. Source anchor recorded
in the study proposal.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
