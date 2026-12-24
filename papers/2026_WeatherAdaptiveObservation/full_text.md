# Full Text: Weather and adaptive observation: where would one more measurement help most?

> Extracted from `gnn-domain-weather.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Weather and adaptive observation: where
would one more measurement help most?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25579885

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
Policy comparison (mean per day over held-out years 2020–2021; lower log score/MSE is better)
. . .
7
8.2.1
Paired eval-day differences (left minus right; lower is better) . . . . . . . . . . . . . . . . . . . .
8
8.3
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
Context. Weather and adaptive observation: where would one more measurement help most? This study addresses
Where would one more measurement help most? within the Active Inference Institute GNN program, field:
Earth systems.
Approach.
- Synthetic 6×6 reanalysis-like field over three years (2019 development; 2020–2021 held out), 365
days/year, seeded AR/advection evolution with deterministic storm-day noise. - Persistence prior with dynamic
per-cell volatility scale and Gaussian spatial covariance kernel; observations reveal 4 cells/day and update the full
grid by exact Gaussian conditioning.
- Policies under identical 4-cell budget: uniform, max_variance (largest
error scale), ensemble_sensitivity (largest integrated covariance row sum), plus 0-observation persistence baseline.
Score: mean cell log score and MSE, with a rare-regime top-decile subset.
Findings. - 4,380 daily rows; dev/eval years disjoint; all three observation policies use exactly 4 cells/day;
persistence baseline has 0 obs; forecasts finite; rare held-out days present. - Held-out means (lower log score/MSE
better): uniform 0.65174 / 0.22924; max-variance 0.57733 / 0.19677; ensemble-sensitivity 0.63882 / 0.21220;
persistence 0.68055 / 0.18739. - Max-variance beats uniform log score by −0.0744 (lower on 506/730 days) and
in rare regime by −0.1013. Ensemble sensitivity beats uniform only slightly overall (−0.0129) and is worse in the
rare regime (+0.0258). - Nuance: persistence has lower MSE than the observation policies even though its log
score is worse overall; in the rare regime persistence has the best log score (1.040 vs 1.191 max-variance). The
result demonstrates the score/regime dependence rather than uniform superiority. - Full tables: evidence/report.md
(evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic spatial field and Gaussian forecast model; WeatherBench 2 and physical station data were
not downloaded. Rare regime is a synthetic top-decile change set. No sensor deployment or physical weather claim
follows. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: earth systems; paired simulation; evidence registry; reproducibility
6
Introduction
Publish a station-placement simulator with moving observation gaps. Use reanalysis as a proxy field and disclose
that simulated station readings cannot validate physical deployment.
This paper reports Weather and adaptive observation in the GNN program’s Adaptive sensing track at stage
Extend. The motivating question is: Where would one more measurement help most? The study tests the
comparison “Mask reanalysis fields and reveal selected values. Compare uniform, maximum-variance and ensemble
sensitivity sampling. Score next-day probabilistic forecasts on held-out years and rare regimes.” in a bounded local
design.
Research questions and contributions. The pilot builds: - Synthetic 6×6 reanalysis-like field over three years
(2019 development; 2020–2021 held out), 365 days/year, seeded AR/advection evolution with deterministic storm-day
noise. - Persistence prior with dynamic per-cell volatility scale and Gaussian spatial covariance kernel; observations
reveal 4 cells/day and update the full grid by exact Gaussian conditioning. - Policies under identical 4-cell budget:
uniform, max_variance (largest error scale), ensemble_sensitivity (largest integrated covariance row sum), plus
0-observation persistence baseline. Score: mean cell log score and MSE, with a rare-regime top-decile subset. It
retains all local evidence and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal WeatherBench 2 [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6

## Page 8

6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Where would one more measurement help most?
Field / program
Earth systems / Adaptive sensing
Mechanism
Infer a weather regime, spatial residuals and sensor bias
from sparse pressure, wind and temperature. Query a
cell, cross-check a station or wait. Prefer lower forecast
error within a sampling budget.
Comparison
Mask reanalysis fields and reveal selected values.
Compare uniform, maximum-variance and ensemble
sensitivity sampling. Score next-day probabilistic
forecasts on held-out years and rare regimes.
Data
Pinned WeatherBench 2 variables, grids and UTC times
plus a versioned collection of synthetic masks aligned to
that grid.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Where would one more measurement help most?
• Fixed synthetic protocol: 6×6 grid, three years (2019 dev, 2020–2021 held out), 365 days each, seeds
15000+year; field evolution 0.58 current + 0.27 upwind + 0.15 climatology + seeded noise with storm-day
amplification; volatility uses only prior-observable fields (window 5); Gaussian kernel length 1.25 cells, nugget
5%. Observation budget 4 cells/day; exact Gaussian conditioning; mean cell log score and MSE; rare regime
top decile of daily mean absolute change per year.
• Gate satisfied locally: disjoint dev/eval years; uniform, max-variance and ensemble-sensitivity share the
4-cell budget; persistence baseline present; forecasts finite; rare eval days present; deterministic replay.
• Findings: max-variance best mean held-out log score (.5773 vs .6517 uniform) and rare log score (1.191 vs
1.292); ensemble sensitivity near uniform overall (.6388) and worse rare (+.0258). Persistence has lower MSE
(.1874 vs .2292 uniform) but worse overall log score (.6806); in rare days persistence log score is best (1.040),
showing metric/regime sensitivity.
• Out of scope: WeatherBench 2 ingestion, physical station calibration, real sensor deployment, real rare-event
definitions.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic spatial-field pilot for GNN Research Study 15. No remote write or public release occurred.
8.1
Gate checks
• Disjoint dev/eval years: True (dev 2019; held out [2020, 2021]).
• Uniform and observation policies share budget 4 cells/day: True; persistence baseline present: True.
• All forecasts finite: True; rare held-out days: True; daily rows: 4380.
8.2
Policy comparison (mean per day over held-out years 2020–2021; lower log
score/MSE is better)
7

## Page 9

Policy
Obs cells/day
Mean log
score
Mean MSE
Rare log score
Rare MSE
Dev log score
uniform
4
0.65174
0.22924
1.29237
0.50691
0.66081
max_variance
4
0.57733
0.19677
1.19104
0.43307
0.57938
ensemble_sensitivity
4
0.63882
0.21220
1.31817
0.46587
0.64364
persistence
0
0.68055
0.18739
1.04013
0.40958
0.69150
8.2.1
Paired eval-day differences (left minus right; lower is better)
Pair metric
Mean difference
Rare-regime difference
Days lower / higher /
tied
max_variance_minus_uniform_log_score
-0.074411
-0.101337
506 / 224 / 0
ensemble_sensitivity_minus_uniform_log_score
-0.012925
+0.025795
399 / 331 / 0
ensemble_sensitivity_minus_max_variance_log_score
+0.061486
+0.127132
232 / 489 / 9
uniform_minus_persistence_log_score
-0.028805
+0.252243
511 / 219 / 0
ensemble_sensitivity_minus_persistence_log_score
-0.041730
+0.278038
532 / 198 / 0
8.3
Interpretation boundary
Synthetic Gaussian spatial field and stationary covariance forecast model; WeatherBench 2 and physical station data
were not used. The rare regime is a synthetic high-change decile. Results test the observation-policy mechanics on
held-out synthetic years only and make no sensor deployment or physical-weather claim.
9
Discussion
9.1
What the evidence supports
• 4,380 daily rows; dev/eval years disjoint; all three observation policies use exactly 4 cells/day; persistence
baseline has 0 obs; forecasts finite; rare held-out days present.
• Held-out means (lower log score/MSE better): uniform 0.65174 / 0.22924; max-variance 0.57733 / 0.19677;
ensemble-sensitivity 0.63882 / 0.21220; persistence 0.68055 / 0.18739.
• Max-variance beats uniform log score by −0.0744 (lower on 506/730 days) and in rare regime by −0.1013.
Ensemble sensitivity beats uniform only slightly overall (−0.0129) and is worse in the rare regime (+0.0258).
• Nuance: persistence has lower MSE than the observation policies even though its log score is worse overall;
in the rare regime persistence has the best log score (1.040 vs 1.191 max-variance). The result demonstrates
the score/regime dependence rather than uniform superiority.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish a station-placement simulator with
moving observation gaps. Use reanalysis as a proxy field and disclose that simulated station readings cannot validate
physical deployment.
9.2
Relation to prior work and program context
The anchors recorded for this study WeatherBench 2 [2026] provide the domain framing; methodological and prove-
nance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic spatial field and Gaussian forecast model; WeatherBench 2 and physical station data were not
downloaded. Rare regime is a synthetic top-decile change set. No sensor deployment or physical weather claim
follows. See docs/review.md (docs/review.md).
8

## Page 10

9.4
Implications and next tests
The study’s scale path is: Expand the Institute’s four-state weather example to a coastal region with sparse stations,
then to linked regions and moving fronts. Begin by choosing observations for a fixed forecaster. Next tests should
preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or
policy alternatives under matched budgets.
9.5
Conclusion
Weather and adaptive observation is a verified, reproducible local study.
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
evidence/daily-results.json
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
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-weather.pdf and .html. Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
9

## Page 11

This is a public research preprint: the version DOI is 10.5281/zenodo.25579885, the concept DOI is 10.5281/zen-
odo.25579884, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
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
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
WeatherBench 2. Weatherbench 2 data guide — weatherbench 2 documentation, 2026. URL https://weatherbench
2.readthedocs.io/en/latest/data-guide.html. Source anchor recorded in the study proposal.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
