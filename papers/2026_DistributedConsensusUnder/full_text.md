# Full Text: Distributed consensus under delay: what can a local observer know about agreement?

> Extracted from `gnn-domain-consensus.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Distributed consensus under delay: what
can a local observer know about agreement?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25581604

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
7
8.2
Commit-time log score and messages per estimate (mean over 128 worlds per pattern) . . . . . . . . .
8
8.3
Held-out patterns combined . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
Context. Distributed consensus under delay: what can a local observer know about agreement? This study addresses
What can a local observer know about agreement? within the Active Inference Institute GNN program, field:
Distributed systems.
Approach. - Three-replica leader/follower timing abstraction (quorum 2/3, horizon 12 ticks, no-commit bin 13).
Leader appends at tick 0 and commits at the earliest follower ack time; no follower ack within horizon is no-commit.
- Reference replay uses leader-local observations only (own log + received acks) and is checked against known commit
((2,5)→2, (None,3)→3) and known no-commit ((None,None)). - Four delay patterns: fast development (uniform
1–3), held-out slow (uniform 4–7), burst_tail (80% 1–3, 20% 8–10), partition (both followers unavailable). 128
worlds per pattern × 4 patterns × 3 predictors = 1,536 rows. - Predictors: fixed_time (frozen development-
fast distribution, 0 messages), empirical_poll2 (2 latency probes, smoothed empirical distribution, 2 messages),
empirical_poll4 (4 probes, 4 messages). Score is negative log probability of the actual commit-time bin. - 7 tests,
5 evidence files, deterministic replay manifest.
Findings. - Gate passes: reference local check passes; all predictor distributions sum to 1 (max error 0.0); all log
scores finite; development fast, held-out patterns slow, burst_tail, partition. - Held-out combined mean
log score (lower is better): fixed_time 14.155 (0 msgs), empirical_poll2 2.069 (2 msgs), empirical_poll4
1.713 (4 msgs). - Per-pattern nuance: fixed-time is adequate on fast development (.900) and burst_tail (1.018,
slightly better than poll4 1.686), but fails on slow (20.723) and partition (20.723). Empirical polling adapts: poll4
reaches 1.759 slow / 1.695 partition; poll2 1.956 / 2.448. Extra probes help most when outcomes are rare or out-of-
development (partition), less when the frozen prior already matches. - Full tables: evidence/report.md (evidence/
report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic three-replica leader timing abstraction, not a full Raft/network protocol simulation; probes sample
independent latency from the same pattern and do not inspect follower state. No safety or production consensus
claim follows; protocol safety and truth-oracle consistency are checked only for the frozen replay cases. No real
cluster trace was used. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: distributed systems; paired simulation; evidence registry; reproducibility
6
Introduction
Publish a local-view replay that separates an observer’s confidence from protocol guarantees. Keep the protocol
unchanged. Forecasting a commit does not certify consensus or replace a formal invariant.
This paper reports Distributed consensus under delay in the GNN program’s Distributed scheduling track at
stage Extend. The motivating question is: What can a local observer know about agreement? The study tests
the comparison “Use a reference protocol simulator for the true commit trace. Compare fixed-time and empirical-
latency predictors on commit-time log score and messages per estimate. Hold out delay patterns.” in a bounded
local design.
Research questions and contributions. The pilot builds: - Three-replica leader/follower timing abstraction
(quorum 2/3, horizon 12 ticks, no-commit bin 13). Leader appends at tick 0 and commits at the earliest follower ack
time; no follower ack within horizon is no-commit. - Reference replay uses leader-local observations only (own log +
received acks) and is checked against known commit ((2,5)→2, (None,3)→3) and known no-commit ((None,None)).
- Four delay patterns: fast development (uniform 1–3), held-out slow (uniform 4–7), burst_tail (80% 1–3, 20%
8–10), partition (both followers unavailable). 128 worlds per pattern × 4 patterns × 3 predictors = 1,536 rows.
- Predictors: fixed_time (frozen development-fast distribution, 0 messages), empirical_poll2 (2 latency probes,
smoothed empirical distribution, 2 messages), empirical_poll4 (4 probes, 4 messages).
Score is negative log
probability of the actual commit-time bin. - 7 tests, 5 evidence files, deterministic replay manifest. It retains all
local evidence and reports limitations and release boundaries explicitly.
6

## Page 8

6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Raft specification [2026] and follows simulation-
study, preregistration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological
discipline; they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
What can a local observer know about agreement?
Field / program
Distributed systems / Distributed scheduling
Mechanism
An observer infers progress and message delay from
local terms, acknowledgments and elapsed time. Wait,
request a status update or issue a forecast. Prefer
calibrated estimates with few messages.
Comparison
Use a reference protocol simulator for the true commit
trace. Compare fixed-time and empirical-latency
predictors on commit-time log score and messages per
estimate. Hold out delay patterns.
Data
Pinned protocol simulator version, generator for delays
and partitions, and an independent committed-index
trace with event times.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: How does network delay uncertainty change commit-time prediction and the value of probing?
• Pinned synthetic protocol: 3 replicas (leader + 2 followers), quorum 2, horizon 12, append at tick 0, commit
at earliest follower ack; 128 worlds per pattern × 4 patterns (fast dev, held-out slow, burst_tail, partition)
× 3 predictors = 1,536 rows. Predictors: frozen dev distribution (0 probes), empirical smoothed distribution
with 2 or 4 probes (prior strength 0.5).
• Gate satisfied locally: reference replay passes known commit and no-commit cases using local observations
only; distributions normalized; finite log scores; deterministic replay.
• Findings: held-out combined mean log score fixed_time 14.155 vs empirical_poll2 2.069 vs empirical_poll4
1.713. Fixed-time fails on slow and partition (20.723) while remaining best on burst_tail (1.018 vs 1.686),
showing that a well-matched frozen prior can beat polling and that aggressive delay shifts break it.
• Out of scope: real Raft/network trace, elections, log divergence, partitions over time, correlated probe latency,
safety/liveness proof, burst-aware or adaptive probe policies.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic three-replica timing pilot for GNN Research Study 18. No remote write or public release
occurred.
8.1
Gate checks
• Reference replay passes known commit/no-commit with local observations: True.
• Row count 1536; distributions normalized (max error 0.0e+00): True; finite log scores: True.
7

## Page 9

• Development pattern fast; held-out delay patterns slow, burst_tail, partition.
8.2
Commit-time log score and messages per estimate (mean over 128 worlds per
pattern)
Pattern
Split
Predictor
Mean log score
Mean messages
fast
development
fixed_time
0.900
0.0
fast
development
empirical_poll2
1.575
2.0
fast
development
empirical_poll4
1.336
4.0
slow
held_out
fixed_time
20.723
0.0
slow
held_out
empirical_poll2
1.956
2.0
slow
held_out
empirical_poll4
1.759
4.0
burst_tail
held_out
fixed_time
1.018
0.0
burst_tail
held_out
empirical_poll2
1.803
2.0
burst_tail
held_out
empirical_poll4
1.686
4.0
partition
held_out
fixed_time
20.723
0.0
partition
held_out
empirical_poll2
2.448
2.0
partition
held_out
empirical_poll4
1.695
4.0
8.3
Held-out patterns combined
Predictor
Mean log score
Mean messages per estimate
fixed_time
14.155
0.0
empirical_poll2
2.069
2.0
empirical_poll4
1.713
4.0
8.4
Interpretation boundary
Synthetic three-replica leader timing abstraction, not a full Raft/network protocol simulation; probes sample inde-
pendent latency from the same pattern and do not inspect follower state. No safety or production consensus claim
follows; protocol safety and truth-oracle consistency are checked only for the frozen replay cases.
9
Discussion
9.1
What the evidence supports
• Gate passes: reference local check passes; all predictor distributions sum to 1 (max error 0.0); all log scores
finite; development fast, held-out patterns slow, burst_tail, partition.
• Held-out combined mean log score (lower is better): fixed_time 14.155 (0 msgs), empirical_poll2
2.069 (2 msgs), empirical_poll4 1.713 (4 msgs).
• Per-pattern nuance: fixed-time is adequate on fast development (.900) and burst_tail (1.018, slightly better
than poll4 1.686), but fails on slow (20.723) and partition (20.723). Empirical polling adapts: poll4 reaches
1.759 slow / 1.695 partition; poll2 1.956 / 2.448. Extra probes help most when outcomes are rare or out-of-
development (partition), less when the frozen prior already matches.
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Publish a local-view replay that separates
an observer’s confidence from protocol guarantees. Keep the protocol unchanged. Forecasting a commit does not
certify consensus or replace a formal invariant.
9.2
Relation to prior work and program context
The anchors recorded for this study Raft specification [2026] provide the domain framing; methodological and prove-
nance practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023,
Friedman, 2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
8

## Page 10

9.3
Threats to validity and limitations
Synthetic three-replica leader timing abstraction, not a full Raft/network protocol simulation; probes sample inde-
pendent latency from the same pattern and do not inspect follower state. No safety or production consensus claim
follows; protocol safety and truth-oracle consistency are checked only for the frozen replay cases. No real cluster
trace was used. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Start with a three-replica simulated log, then add changing workloads and heterogeneous
links. Extend the existing stack’s failover statistics into a model of sequential belief and observation. Next tests should
preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or
policy alternatives under matched budgets.
9.5
Conclusion
Distributed consensus under delay is a verified, reproducible local study.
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
evidence/protocol.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/reference-checks.json
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/report.md
Committed evidence file verified by
sh run.sh evidence
Local pilot scope
evidence/world-results.json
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

paper/gnn-domain-consensus.pdf and .html.
Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25581604, the concept DOI is 10.5281/zen-
odo.25579914, the source release is v2026.12.23.1, and no peer review is implied. All findings remain bounded by the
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
Raft specification. Raft consensus algorithm, 2026. URL https://raft.github.io/. Source anchor recorded in the
study proposal.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
11


---
*Extraction method: pymupdf*
