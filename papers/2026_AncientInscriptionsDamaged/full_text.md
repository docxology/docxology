# Full Text: Ancient inscriptions and damaged texts: which missing mark would resolve an attribution?

> Extracted from `gnn-domain-inscriptions.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Ancient inscriptions and damaged texts:
which missing mark would resolve an
attribution?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25579982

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
Held-out restoration by model and query count . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
Context. Ancient inscriptions and damaged texts: which missing mark would resolve an attribution? This study
addresses Which missing mark would resolve an attribution? within the Active Inference Institute GNN
program, field: Humanities.
Approach. - Pinned synthetic corpus: 24 inscription groups (16 development, 8 held-out), 4 related witnesses per
group (96 fragments), 20 glyphs each over 10-symbol alphabet, 6 provenance strata (3 periods × 2 regions). Each
stratum follows a cyclic-stride transition (stride 1/6/2/7/3/8) with 15% noise; true dates are period years 300/600/900
± 50 years. - Artificial masks: 4 positions per fragment (384 masked preserved characters, 128 held-out); every
mask hides a preserved synthetic character with ground truth (mask_source: preserved_character), so query
outcomes are evaluable; related witnesses stay in the same group split. - Models and reveal policy: - character_
ngrams: global pooled bigram model on development visible transitions, add-0.5 smoothing; date baseline predicts
development mean. - contextual_restorer: six stratum-specific bigram models, posterior over strata from visible
adjacent pairs, posterior-predictive masked character distribution; date = posterior expected period year. - Entropy-
based reveals q=0..3: reveal the masked position minimizing expected total predictive entropy of remaining masked
characters. Revealed chars are fed back into posterior/context for the next prediction. - 7 tests, 5 evidence files
(protocol, corpus data, restoration results, analysis, report), deterministic replay manifest.
Findings. - Gate passes: 24 groups / 96 witnesses; group split disjoint; related witnesses same split; preserved
characters supply evaluable masks (384) and query outcomes; contextual restorer beats n-grams; entropy reveals
reduce held-out character log loss monotonically. - Held-out restoration (character log loss / date MAE): -
character_ngrams q=0: 2.1540 / 134.81 years. - contextual_restorer q=0: 1.3733 / 21.25 years. - Entropy
reveals: q=1 1.1955 / 21.25 (96 remaining chars); q=2 1.0691 / 21.25 (64 remaining); q=3 0.8480 / 21.25 (32
remaining). - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
Scope. Synthetic 24-group cyclic-stride corpus with six provenance strata and 10 glyphs; no licensed real in-
scription corpus, Ithaca weights, transcription states or parallel editions were downloaded.
Masks
hide preserved synthetic characters only; authentic losses remain unresolved without independent evidence and no
historical or provenance claim follows. See docs/review.md (docs/review.md).
Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated
gate and release boundary. See fig. 1, fig. 2, fig. 3 and fig. 4.
Keywords: humanities; paired simulation; evidence registry; reproducibility
6
Introduction
Release a fragment browser showing incompatible readings and their support. Artificial masks supply ground truth
only on preserved material. Genuine losses remain unresolved without independent evidence.
This paper reports Ancient inscriptions and damaged texts in the GNN program’s Sequential search track at
stage Explore. The motivating question is: Which missing mark would resolve an attribution? The study
tests the comparison “Mask preserved characters and split related inscriptions together. Compare character n-grams,
a contextual restorer and entropy-based reveals. Score held-out character log loss and date error by query count.” in
a bounded local design.
Research questions and contributions. The pilot builds: - Pinned synthetic corpus: 24 inscription groups (16
development, 8 held-out), 4 related witnesses per group (96 fragments), 20 glyphs each over 10-symbol alphabet, 6
provenance strata (3 periods × 2 regions). Each stratum follows a cyclic-stride transition (stride 1/6/2/7/3/8) with
15% noise; true dates are period years 300/600/900 ± 50 years. - Artificial masks: 4 positions per fragment (384
masked preserved characters, 128 held-out); every mask hides a preserved synthetic character with ground truth
(mask_source: preserved_character), so query outcomes are evaluable; related witnesses stay in the same group
split. - Models and reveal policy: - character_ngrams: global pooled bigram model on development visible transi-
tions, add-0.5 smoothing; date baseline predicts development mean. - contextual_restorer: six stratum-specific
bigram models, posterior over strata from visible adjacent pairs, posterior-predictive masked character distribution;
date = posterior expected period year. - Entropy-based reveals q=0..3: reveal the masked position minimizing ex-
pected total predictive entropy of remaining masked characters. Revealed chars are It retains all local evidence and
reports limitations and release boundaries explicitly.
6

## Page 8

6.1
Relation to prior work
The study is anchored in the sources recorded with the proposal Ithaca [2026] and follows simulation-study, prereg-
istration, FAIR-data and software-citation practice [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active
Inference Institute, 2023, Friedman, 2026a]. These sources provide domain context and methodological discipline;
they do not validate the synthetic pilot or imply field performance.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Question
Which missing mark would resolve an attribution?
Field / program
Humanities / Sequential search
Mechanism
Infer text, provenance and damage from visible
characters and metadata. Reveal a masked span,
consult a parallel or abstain. Prefer calibrated
restorations with few inspections.
Comparison
Mask preserved characters and split related inscriptions
together. Compare character n-grams, a contextual
restorer and entropy-based reveals. Score held-out
character log loss and date error by query count.
Data
Pinned licensed corpus with transcription states, linkage
across fragments and parallels, and edition metadata.
Mark which text was preserved before artificial masking.
The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses
validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
7
Methods
• Question: Which missing mark would resolve an attribution?
• Pinned synthetic protocol: 24 groups (16 development, 8 held out), 4 witnesses/group, 20-symbol texts
over 10 glyphs, 6 strata (3 periods × 2 regions) with cyclic strides 1/6/2/7/3/8 and 15% noise; 4 artificial
masks per fragment on preserved characters (384 total; 128 held out); query budgets q=0..3. Models: global
bigram n-gram baseline (add-0.5) vs contextual restorer with stratum posterior and posterior-predictive masked
symbol distribution; entropy reveal minimizes expected total remaining predictive entropy; dates: development
mean vs posterior expected period year.
• Gate satisfied locally: group split disjoint and witnesses stay grouped; preserved-character masks and query
outcomes evaluable; contextual beats n-grams on held-out char log loss and date MAE; entropy reveals reduce
log loss monotonically; deterministic replay.
• Findings: held-out char log loss / date MAE: n-grams 2.1540 / 134.81 yr; contextual q=0 1.3733 / 21.25
yr; contextual with entropy reveals q=1 1.1955, q=2 1.0691, q=3 0.8480 (date 21.25 throughout); remaining
masked chars 128/96/64/32; 96 reveals at q=3.
• Out of scope: real licensed inscription corpus, Ithaca weights, authentic lacunae/damage, witness linkage
uncertainty, scribal conventions, parallel consultation and abstention policies.
• Boundary: synthetic protocol only; no remote/public/archive action; prior receipts preserved; authentic losses
explicitly out of scope.
8
Results
Primary evidence is shown in fig. 2, secondary comparison in fig. 3 and gate verification in fig. 4.
Local exploratory synthetic inscription pilot for GNN Research Study 28. No remote write or public release occurred.
7

## Page 9

8.1
Gate checks
• Groups 24 (development 16, held out 8); witnesses 96; group split disjoint: True; related witnesses same split:
True.
• Preserved characters supply evaluable masks: True (384 masked preserved chars); query outcomes evaluable:
True; contextual beats n-grams: True; entropy reveals reduce log loss: True.
8.2
Held-out restoration by model and query count
Scenario
Query budget
Remaining
masked chars
Character log
loss
Date MAE
(years)
Revealed
character_ngrams
0
128
2.1540
134.81
0
contextual_restorer
+ entropy
reveals
0
128
1.3733
21.25
0
contextual_restorer
+ entropy
reveals
1
96
1.1955
21.25
32
contextual_restorer
+ entropy
reveals
2
64
1.0691
21.25
64
contextual_restorer
+ entropy
reveals
3
32
0.8480
21.25
96
8.3
Interpretation boundary
Synthetic 24-group cyclic-stride corpus with six provenance strata and 10 glyphs; no licensed real inscription corpus,
Ithaca weights, transcription states or parallel editions were downloaded. Artificial masks hide preserved synthetic
characters only so query outcomes are evaluable; authentic losses remain unresolved without independent evidence.
Contextual restoration and entropy-based reveals improve held-out character loss and date error, but no historical
or provenance claim follows.
9
Discussion
9.1
What the evidence supports
• Gate passes: 24 groups / 96 witnesses; group split disjoint; related witnesses same split; preserved characters
supply evaluable masks (384) and query outcomes; contextual restorer beats n-grams; entropy reveals reduce
held-out character log loss monotonically.
• Held-out restoration (character log loss / date MAE):
– character_ngrams q=0: 2.1540 / 134.81 years.
– contextual_restorer q=0: 1.3733 / 21.25 years.
– Entropy reveals: q=1 1.1955 / 21.25 (96 remaining chars); q=2 1.0691 / 21.25 (64 remaining); q=3
0.8480 / 21.25 (32 remaining).
• Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
The comparison is bounded by the recorded gate and release boundary: Release a fragment browser showing incom-
patible readings and their support. Artificial masks supply ground truth only on preserved material. Genuine losses
remain unresolved without independent evidence.
9.2
Relation to prior work and program context
The anchors recorded for this study Ithaca [2026] provide the domain framing; methodological and provenance
practice follows [Morris et al., 2019, Nosek et al., 2018, Friedman, 2026b, Active Inference Institute, 2023, Friedman,
2026a]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.
8

## Page 10

9.3
Threats to validity and limitations
Synthetic 24-group cyclic-stride corpus with six provenance strata and 10 glyphs; no licensed real inscription
corpus, Ithaca weights, transcription states or parallel editions were downloaded. Masks hide preserved
synthetic characters only; authentic losses remain unresolved without independent evidence and no historical or
provenance claim follows. See docs/review.md (docs/review.md).
9.4
Implications and next tests
The study’s scale path is: Begin with one fragment and candidate readings. Add scribal conventions, dates, regions
and potentially related copies. Move from filling gaps to choosing which evidence a scholar should inspect. Next
tests should preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition,
inference or policy alternatives under matched budgets.
9.5
Conclusion
Ancient inscriptions and damaged texts is a verified, reproducible local study. Its headline results, gate checks and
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
evidence/corpus-data.json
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
evidence/restoration-results.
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

paper/gnn-domain-inscriptions.pdf and .html. Every numerical statement traces to data/measurements.json
and data/claim_ledger.json, generated deterministically from committed evidence and validated by the Template
evidence registry. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson
et al., 2016, Morris et al., 2019].
This is a public research preprint: the version DOI is 10.5281/zenodo.25579982, the concept DOI is 10.5281/zen-
odo.25579981, the source release is v2026.12.23.1, and no peer review is implied. All findings remain bounded by the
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
Ithaca. Github - google-deepmind/ithaca: Restoring and attributing ancient texts using deep neural networks ⋅
github, 2026. URL https://github.com/google-deepmind/ithaca. Source anchor recorded in the study proposal.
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
