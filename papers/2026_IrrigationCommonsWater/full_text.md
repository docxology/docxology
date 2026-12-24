# Full Text: Irrigation commons and water rights: what keeps downstream users in a shared system?

> Extracted from `gnn-domain-irrigation.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Irrigation commons and water rights: what
keeps downstream users in a shared system?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580007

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
Scenario comparison (mean across normal, drought and wet synthetic seasons)
. . . . . . . . . . . . .
7
8.3
Known drought stress deltas (downstream shortfall difference) . . . . . . . . . . . . . . . . . . . . . . .
8
8.4
Interpretation boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
9
Discussion
9
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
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
Context. Irrigation commons and water rights: what keeps downstream users in a shared system? This study
addresses What keeps downstream users in a shared system? within the Active Inference Institute GNN
program, field: Institutions.
Approach. - Synthetic two-user canal (upstream/downstream) over three 120-day seasons (normal, drought, wet)
and four scenarios: upstream advantage low/high × noisy reporting accuracy 0.55/0.95. - Policies: self_interested
(upstream claims need plus advantage bonus; no maintenance), equal_shares (half-flow cap; daily maintenance),
and conditional_cooperation (fair-share restraint on noisy shortage signal; maintenance after fair prior days). -
Daily water accounting: inflow = upstream withdrawal + conveyance loss + downstream available; downstream
withdrawal + unused spill = available. Maintenance lowers conveyance loss; excess upstream claim is reported as
excess waste.
Findings. - 36 season rows; all water balances close (max residual 1.776e-15). - Known drought stress: equal-
shares downstream shortfall is below self-interested in every scenario (−273.85 to −381.81 season units); conditional
cooperation is also below self-interested (−155.38 to −334.37). - Under low advantage, self-interested downstream
shortfall is 180.2 vs 71.6 for equal shares (means across seasons); under high advantage, self-interested wastes 202.3
units upstream and downstream shortfall rises to 264.1.
- Equal shares has contribution persistence 1.0; condi-
tional cooperation 0.57–0.60; self-interested 0.0. Higher reporting accuracy improves conditional cooperation’s target
(low-advantage downstream shortfall 120.1 →91.0). - Full tables: evidence/report.md (evidence/report.md), anal-
ysis.json (evidence/analysis.json).
Scope. Synthetic canal, modeled inflow/preferences and maintenance effects; not calibrated to a real watershed or
field-game dataset. No real water-rights or policy claim follows. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: institutions; paired simulation; evidence registry; reproducibility
6
Introduction
Publish a simulation of rule changes informed by field games. Separate physical scarcity from beliefs about compliance.
Report the distribution of outcomes under multiple equity criteria.
This paper reports Irrigation commons and water rights in the GNN program’s Resource allocation track at
stage Extend. The motivating question is: What keeps downstream users in a shared system? The study tests
the comparison “Vary upstream advantage and reporting accuracy. Compare equal shares, conditional cooperation
and self-interested policies. Measure downstream shortfall, total yield and contribution persistence at fixed inflow.”
in a bounded local design.
Research questions and contributions. The pilot builds: - Synthetic two-user canal (upstream/downstream)
over three 120-day seasons (normal, drought, wet) and four scenarios: upstream advantage low/high × noisy reporting
accuracy 0.55/0.95. - Policies: self_interested (upstream claims need plus advantage bonus; no maintenance),
equal_shares (half-flow cap; daily maintenance), and conditional_cooperation (fair-share restraint on noisy
shortage signal; maintenance after fair prior days).
- Daily water accounting: inflow = upstream withdrawal +
conveyance loss + downstream available; downstream withdrawal + unused spill = available. Maintenance lowers
conveyance loss; excess upstream claim is reported as excess waste. It retains all local evidence and reports limitations
and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Watershed experiments [2026] and follows simulation-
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
What keeps downstream users in a shared system?
Field / program
Institutions / Resource allocation
Mechanism
Infer available flow, maintenance quality and others’
willingness to contribute from deliveries and public
accounts. Invest, request a reading or adjust simulated
withdrawals. Declare group and individual preferences
separately.
Comparison
Vary upstream advantage and reporting accuracy.
Compare equal shares, conditional cooperation and
self-interested policies. Measure downstream shortfall,
total yield and contribution persistence at fixed inflow.
Data
Published field-game protocol where available and a
documented synthetic canal model with inflow,
conveyance losses, allocation rights and task costs.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: What keeps downstream users in a shared canal system?
• Fixed synthetic protocol: two users, needs upstream 6/downstream 5, 120 days per normal/drought/wet
season (seeds 13100/13200/13300), base conveyance loss 0.15 reduced 0.04 per maintaining user (floor 0.07),
advantage bonus 2 upstream claim units, noisy shortage signal accuracy 0.55/0.95. Four scenarios × three
seasons × three policies = 36 rows.
• Gate satisfied locally: every daily water balance closes; the known drought stress case has lower downstream
shortfall under equal shares than self-interested policy in all four scenarios, and conditional cooperation also
improves on self-interest.
• Findings: self-interest at high advantage wastes 202.3 units upstream and raises downstream shortfall; equal
shares persistently contributes (1.0) and achieves the lowest downstream shortfall; conditional cooperation
improves with reporting accuracy but contributes less consistently (0.57–0.60). Yield ratios differ only slightly
(0.7969–0.8613) while distributional shortfall differs sharply.
• Out of scope: real watershed calibration, field-game preferences, real allocation/flow data and equity weights.
Synthetic protocol only.
• Boundary: no remote/public/archive action; original receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic canal study for GNN Research Study 13. No remote write or public release occurred.
8.1
Gate checks
• Season rows: 36; all water balances close: True (max residual 1.776e-15).
• Known drought stress: equal-shares downstream shortfall below self-interested in all scenarios: True; condi-
tional cooperation below self-interested: True.
8.2
Scenario comparison (mean across normal, drought and wet synthetic seasons)
7

## Page 9

Scenario
Policy
Yield ratio
Total shortfall
Downstream
shortfall
Contribution
persistence
Excess waste
low-
adv_low-
acc
self_interested
0.8605
184.14
180.23
0.000
0.00
low-
adv_low-
acc
equal_shares
0.8613
183.04
71.56
1.000
0.00
low-
adv_low-
acc
conditional_cooperation0.8544
192.16
120.07
0.572
0.00
low-
adv_high-
acc
self_interested
0.8605
184.14
180.23
0.000
0.00
low-
adv_high-
acc
equal_shares
0.8613
183.04
71.56
1.000
0.00
low-
adv_high-
acc
conditional_cooperation0.8518
195.62
91.02
0.603
0.00
high-
adv_low-
acc
self_interested
0.7969
268.03
264.12
0.000
202.34
high-
adv_low-
acc
equal_shares
0.8613
183.04
71.56
1.000
0.00
high-
adv_low-
acc
conditional_cooperation0.8544
192.16
120.07
0.572
0.00
high-
adv_high-
acc
self_interested
0.7969
268.03
264.12
0.000
202.34
high-
adv_high-
acc
equal_shares
0.8613
183.04
71.56
1.000
0.00
high-
adv_high-
acc
conditional_cooperation0.8518
195.62
91.02
0.603
0.00
8.3
Known drought stress deltas (downstream shortfall difference)
Scenario
Equal −self
Conditional −self
low-adv_low-acc
-273.85
-155.38
low-adv_high-acc
-273.85
-226.40
high-adv_low-acc
-381.81
-263.35
high-adv_high-acc
-381.81
-334.37
8.4
Interpretation boundary
Synthetic two-user canal with modeled inflow, maintenance effects and noisy reporting; not calibrated to a real
watershed. The known stress check is a controlled drought-season replay; preferences are modeled, not inferred from
field-game data.
8

## Page 10

9
Discussion
9.1
What the evidence supports
• 36 season rows; all water balances close (max residual 1.776e-15).
• Known drought stress: equal-shares downstream shortfall is below self-interested in every scenario (−273.85
to −381.81 season units); conditional cooperation is also below self-interested (−155.38 to −334.37).
• Under low advantage, self-interested downstream shortfall is 180.2 vs 71.6 for equal shares (means across
seasons); under high advantage, self-interested wastes 202.3 units upstream and downstream shortfall rises to
264.1.
• Equal shares has contribution persistence 1.0; conditional cooperation 0.57–0.60; self-interested 0.0. Higher
reporting accuracy improves conditional cooperation’s target (low-advantage downstream shortfall 120.1 →
91.0).
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish a simulation of rule changes informed
by field games. Separate physical scarcity from beliefs about compliance. Report the distribution of outcomes under
multiple equity criteria.
9.2
Relation to prior work and program context
The anchors recorded for this study Watershed experiments [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic canal, modeled inflow/preferences and maintenance effects; not calibrated to a real watershed or field-game
dataset. No real water-rights or policy claim follows. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Start with an upstream and a downstream user maintaining a canal. Add households, trib-
utaries, seasonal supply and competing allocation rules over several years. Next tests should preserve the committed
gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives under
matched budgets.
9.5
Conclusion
Irrigation commons and water rights is a verified, reproducible local study. Its headline results, gate checks and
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
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/report.md
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/season-results.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs and
test inventory under verification/. The paper receipt is paper/receipt.json; tracked manuscript artifacts are
paper/gnn-domain-irrigation.pdf and .html. Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25580007, the concept DOI is 10.5281/zen-
odo.25580006, the source release is v2026.12.23, and no peer review is implied. All findings remain bounded by the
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
Watershed experiments. Collective action for watershed management: field experiments in colombia and kenya |
environment and development economics | cambridge core, 2026. URL https://www.cambridge.org/core/journ
als/environment-and-development-economics/article/abs/collective-action-for-watershed-management-field-
experiments-in-colombia-and-kenya/BB2CC2EC4F930F0BB78968B27629E5C9. Source anchor recorded in the
study proposal.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
