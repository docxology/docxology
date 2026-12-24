# Full Text: Cumulative culture and technology: which social learning rules preserve an invention?

> Extracted from `gnn-domain-culture.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Cumulative culture and technology: which
social learning rules preserve an invention?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25579917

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
Policy comparison (mean over 10 seeds) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Known discovery and loss trace (ENV_A) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
Context.
Cumulative culture and technology: which social learning rules preserve an invention?
This study
addresses Which social learning rules preserve an invention? within the Active Inference Institute GNN
program, field: Cultural evolution.
Approach. - 6-bit component artifacts with weighted-sum payoff; 24 learners, 16 generations, 10 seeds per policy,
and 2 demonstrations per learner per generation under every policy (768 demonstration events per run). -
Environment A weights (5,4,3,-1,-2,-3) generations 1–8; Environment B weights (-3,-2,-1,5,4,3) generations
9–16. Optimal A artifact 111000 (payoff 12) becomes -6 under B; optimal B artifact 000111 (payoff 12). - Three
policies: - prestige_bias: copy the demo with highest copy-count prestige (+1 on copied children); mutate one bit
with probability 0.15. - payoff_biased_copying: copy the demo with highest current payoff; mutate one bit with
probability 0.15. - individual_search: receives the two demos but ignores them; tries one random bit flip from its
own artifact, keeping it when payoff is non-decreasing or with exploration probability 0.10. - Known discovery/loss
trace under Environment A: 000000 (0) →discovery 100000 (5) →high-payoff transmission 100000 (5) →high-
prestige copy 001000 (3, prestige 2.5 > 0.6). - 8 tests, 5 evidence files (protocol, population results, known trace,
analysis, report), deterministic replay manifest.
Findings.
- Gate passes:
30 rows; all three policies present; equal demonstration budgets verified (2 per
learner/generation, 768 events/run); all metrics finite; independent rediscoveries tracked; known discovery and loss
trace replayed exactly; environments differ and shift at generation 8. - Policy comparison (mean over 10 seeds):
- payoff_biased_copying retains the most stable-environment improvement: initial 1.64 →end A 9.64 (retained
+8.00), but after the shift its first B payoff drops to −3.09 and final B (last 4 gens) is 3.08 with only 13.5 indepen-
dent rediscoveries. - individual_search reaches end A 8.21 (retained +6.58), first B −0.83, final B 6.66 with the
strongest post-shift recovery +7.49, best artifact B 11.80, and 92.6 independent rediscoveries. - prestige_bias
retains only +2.70 in A (end A 4.25) but final B 6.70 (best artifact B 10.10) with 13.4 rediscoveries. - Full tables:
evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic 6-bit artifact population, synthetic copy-count prestige and one abrupt environment shift; no
versioned artifact component graph or real transmission records were downloaded. Payoff-biased copy-
ing preserves more stable-environment improvement while individual search produces more independent rediscov-
eries and stronger post-shift recovery; no empirical cultural-evolution or human-transmission claim follows.
See
docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: cultural evolution; paired simulation; evidence registry; reproducibility
6
Introduction
Publish artifact genealogies with controlled losses of transmission.
Remove access to demonstrator identity and
measure when many copies of one innovation crowd out independent experiments.
This paper reports Cumulative culture and technology in the GNN program’s Independent evidence track at
stage Explore. The motivating question is: Which social learning rules preserve an invention? The study
tests the comparison “Hold demonstrations per learner constant. Compare prestige bias, payoff-biased copying and
individual search. Score retained improvements, independent rediscoveries and performance after an environmental
shift.” in a bounded local design.
Research questions and contributions. The pilot builds: - 6-bit component artifacts with weighted-sum payoff;
24 learners, 16 generations, 10 seeds per policy, and 2 demonstrations per learner per generation under
every policy (768 demonstration events per run). - Environment A weights (5,4,3,-1,-2,-3) generations 1–8;
Environment B weights (-3,-2,-1,5,4,3) generations 9–16. Optimal A artifact 111000 (payoff 12) becomes -6
under B; optimal B artifact 000111 (payoff 12). - Three policies: - prestige_bias: copy the demo with highest
copy-count prestige (+1 on copied children); mutate one bit with probability 0.15. - payoff_biased_copying: copy
the demo with highest current payoff; mutate one bit with probability 0.15. - individual_search: receives the two
demos but ignores them; tries one random bit flip from its own artifact, keeping it when payoff is non-decreasing
or with exploration probability 0.10. - Known discovery/loss trace under Environment A: 000000 (0) →discovery
100000 (5) →high-payoff transmission 100000 (5) →high-prestige copy 001000 (3, prestige 2.5 > 0.6). - 8 tests,
6

## Page 8

5 evidence files (protocol, population results, known trace, analysis, report), determinis It retains all local evidence
and reports limitations and release boundaries explicitly.
6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Cultural evolution study [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Which social learning rules preserve an invention?
Field / program
Cultural evolution / Independent evidence
Mechanism
Learners infer component effects and demonstrator
reliability from partial designs and payoffs. Copy,
modify, combine or teach. Prefer effective artifacts
within a learning budget.
Comparison
Hold demonstrations per learner constant. Compare
prestige bias, payoff-biased copying and individual
search. Score retained improvements, independent
rediscoveries and performance after an environmental
shift.
Data
Versioned artifact component graph, payoff function,
transmission mechanism and independent lineage seeds
with explicit lineage IDs.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Which social learning rules preserve an invention?
• Pinned synthetic protocol: 24 learners, 16 generations, 6-bit artifacts, 2 demos per learner per genera-
tion, 10 seeds × 3 policies (prestige_bias, payoff_biased_copying, individual_search). Environment
A weights (5,4,3,-1,-2,-3) for generations 1–8; Environment B (-3,-2,-1,5,4,3) for generations 9–16.
Copying policies mutate one bit with probability 0.15 and inherit prestige +1; individual search ignores demos
and tries one random bit flip with 0.10 exploration.
Scripted known discovery/loss trace under A replays
000000→100000→100000→001000 with payoffs 0→5→5→3 and rising prestige 0.1→0.2→0.6→2.5.
• Gate satisfied locally: 30 rows; equal demonstration budgets (2 demos/ learner/generation, 768 events/run);
all policies present; finite metrics; rediscoveries tracked; known discovery and loss replayed; deterministic replay.
• Findings: payoff-biased copying retains the most A-phase improvement (+8.00) but suffers post-shift lock-in
(final B 3.08); individual search has strongest recovery (+7.49) and 92.6 mean rediscoveries vs 13.5; prestige
bias is slow in A (+2.70) yet ends B at 6.70 with best artifact 10.10.
• Out of scope: real versioned artifact graphs, transmission records, demonstrator reliability inference, overlap-
ping generations, teaching, payoff observation noise and empirical cultural claims.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
7

## Page 9

Local exploratory synthetic artifact-lineage pilot for GNN Research Study 24. No remote write or public release
occurred.
8.1
Gate checks
• Rows 30; all policies present: True; equal demonstration budgets: True (2 demos/learner/generation, 768
events/run).
• All metrics finite: True; independent rediscoveries tracked: True; known discovery/loss trace replayed: True.
• Environments differ: True; shift at generation 8.
8.2
Policy comparison (mean over 10 seeds)
Policy
Initial
End
ENV_A
Retained
A improve
ment
First
ENV_B
Final
ENV_B
(last 4)
Post-shift
recovery
Best
artifact
ENV_B
Rediscove
ries
prestige_bias
1.55
4.25
2.70
1.83
6.70
4.87
10.10
13.4
payoff_biased_copying
1.64
9.64
8.00
-3.09
3.08
6.17
8.50
13.5
individual_search1.63
8.21
6.58
-0.83
6.66
7.49
11.80
92.6
8.3
Known discovery and loss trace (ENV_A)
Stage
Action
Artifact
Prestige
Payoff
initial
founder
000000
0.1
0.0
discovery
mutate_on
100000
0.2
5.0
retained_transmission
copy_high_payoff
100000
0.6
5.0
prestige_loss
copy_high_prestige
001000
2.5
3.0
8.4
Interpretation boundary
Synthetic 6-bit artifact population with weighted-sum payoff, synthetic copy-count prestige and one abrupt envi-
ronment shift. Payoff-biased copying retains more improvement in the stable environment, while individual search
records many more independent rediscoveries and stronger post-shift recovery; neither prestige-biased copying nor
copying in general is supported as an empirical human-transmission law. No remote or public claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: 30 rows; all three policies present; equal demonstration budgets verified (2 per learner/generation,
768 events/run); all metrics finite; independent rediscoveries tracked; known discovery and loss trace replayed
exactly; environments differ and shift at generation 8.
• Policy comparison (mean over 10 seeds):
– payoff_biased_copying retains the most stable-environment improvement: initial 1.64 →end A 9.64
(retained +8.00), but after the shift its first B payoff drops to −3.09 and final B (last 4 gens) is 3.08 with
only 13.5 independent rediscoveries.
– individual_search reaches end A 8.21 (retained +6.58), first B −0.83, final B 6.66 with the strongest
post-shift recovery +7.49, best artifact B 11.80, and 92.6 independent rediscoveries.
– prestige_bias retains only +2.70 in A (end A 4.25) but final B 6.70 (best artifact B 10.10) with 13.4
rediscoveries.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish artifact genealogies with controlled
losses of transmission. Remove access to demonstrator identity and measure when many copies of one innovation
crowd out independent experiments.
8

## Page 10

9.2
Relation to prior work and program context
The anchors recorded for this study Cultural evolution study [2026] provide the domain framing; methodological and
provenance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
9.3
Threats to validity and limitations
Synthetic 6-bit artifact population, synthetic copy-count prestige and one abrupt environment shift; no ver-
sioned artifact component graph or real transmission records were downloaded.
Payoff-biased copy-
ing preserves more stable-environment improvement while individual search produces more independent rediscov-
eries and stronger post-shift recovery; no empirical cultural-evolution or human-transmission claim follows.
See
docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Begin with one artifact passed down a chain. Expand to overlapping generations, tool
families, communication networks and changing environments. Separate copying a design from understanding its
function. Next tests should preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate
acquisition, inference or policy alternatives under matched budgets.
9.5
Conclusion
Cumulative culture and technology is a verified, reproducible local study.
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
evidence/known-trace.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/population-results.
json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
9

## Page 11

File
Role
Scope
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
paper/gnn-domain-culture.pdf and .html. Every numerical statement traces to data/measurements.json and
data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25579917, the concept DOI is 10.5281/zen-
odo.25579916, the source release is v2026.12.23.1, and no peer review is implied. All findings remain bounded by the
pilot protocol, limitations and release boundary in docs/review.md.
10

## Page 12

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
Cultural evolution study. Increasing population size can inhibit cumulative cultural evolution., 2026. URL https:
//pubmed.ncbi.nlm.nih.gov/30872484/. Source anchor recorded in the study proposal.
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
