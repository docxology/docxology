# Full Text: Lean Scripture: A Five-Layer, Axiom-Audited Lean 4 Formalization of Scriptural and Philosophical-Logical Traditions

> Extracted from `Lean_Scripture-v0.3.0.pdf`

---

## Page 1

Lean Scripture
A Five-Layer, Axiom-Audited Lean 4 Formalization of Scriptural and Philosophical-Logical
Traditions
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25168404
December 13, 2026

## Page 2

Graphical abstract: the library at a glance
Figure 1: The library at a glance. Rows are traditions and columns the five layers; each occupied cell gives its authored
theorems, its modules and one certified result drawn from the formalization map.

## Page 3

Graphical abstract: from pinned text to audited theorem
Figure 2: From pinned text to audited theorem. Top: the pipeline from pinned corpora through the layers, the kernel
gates and the premise ledger to Gate 4. Bottom: every authored theorem flows from its layer to the strongest axiom it
uses.
2

## Page 4

Graphical abstract: six results at a glance
Figure 3: Six results at a glance: the argumentation census, edition agreement across the Greek New Testament apparatus,
exact isnād corroboration, Hebrew verbal stems, Gate 4 verdicts and the ontological dataset with its premises made explicit.
3

## Page 5

Contents
1
Abstract
6
2
Introduction
8
2.1
What a kernel can certify about scripture, and what it cannot . . . . . . . . . . . . . . . . . . . . . . . . .
8
2.2
Why no single logic serves every tradition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
2.3
Contributions, layer by layer
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
3
Architecture
11
3.1
Five layers, one direction of dependency . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
3.2
Gates that run inside the kernel build
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
3.3
Where everything lives: the repository layout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
4
Corpora and grammars (Layers 0–1)
13
4.1
Loci indexed by canon, with no privileged Bible . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
4.2
A binary corpus contract that keeps text out of the elaborator . . . . . . . . . . . . . . . . . . . . . . . . .
13
4.3
Pinned upstream shards, rebuilt byte for byte . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
4.4
Versification alignments as certified partial bijections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4.5
Three calendars on one day axis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.6
Hebrew and Aramaic morphology with a round-trip theorem
. . . . . . . . . . . . . . . . . . . . . . . . .
18
4.7
Pāṇinian vowel sandhi: total, terminating and priority-ordered
. . . . . . . . . . . . . . . . . . . . . . . .
18
4.8
The tripādī in sūtra order: retroflexion, assimilation, accent and optional forms . . . . . . . . . . . . . . .
19
4.9
Piṅgala’s prosody: binary counting, the meru and Fibonacci . . . . . . . . . . . . . . . . . . . . . . . . . .
19
4.10 Tajwīd: a decidable partition for nūn sākinah and tanwīn
. . . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.11 Yijing and Ifá as binary hypercubes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.12 Letter-numerals: gematria, abjad and isopsephy share one law . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.13 Sefer Yetzirah: the alphabet’s classes and its 231 gates . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
5
Transmission graphs (Layer 2)
22
5.1
One provenance algebra for witnesses, narrators and lineages
. . . . . . . . . . . . . . . . . . . . . . . . .
22
5.2
Corroboration that discounts shared narrators, from weak duality to exact certificates . . . . . . . . . . .
22
5.3
Chain continuity from lifespans, and typed transmission defects . . . . . . . . . . . . . . . . . . . . . . . .
24
5.4
Critical apparatus: witness schemas and the open SBLGNT apparatus . . . . . . . . . . . . . . . . . . . .
24
6
Executable law and ritual (Layer 3)
25
6.1
Horn-clause legal chapters collapse to finite automata
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
6.2
Fiqh: the validity of prayer and elimination of candidate causes . . . . . . . . . . . . . . . . . . . . . . . .
25
6.3
Levitical purity as a guarded state monad with proof-carrying access . . . . . . . . . . . . . . . . . . . . .
25
6.4
Talmudic argumentation: odd loops, time stamps and CF2
. . . . . . . . . . . . . . . . . . . . . . . . . .
26
6.5
Kinyan: modes of acquisition, with the dispute located exactly
. . . . . . . . . . . . . . . . . . . . . . . .
26
6.6
Rabbi Ishmael’s middot as inference schemes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
6.7
Farāʾiḍ: Qurʾānic inheritance, distributed exactly . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
6.8
Mīmāṃsā deontics: the śyena, bMDL and a decidable sequent calculus . . . . . . . . . . . . . . . . . . . .
27
6.9
The LKu+ completeness path . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
7
Non-classical logics and doctrinal kernels (Layer 4)
45
7.1
Ontological arguments with every premise in the type
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
7.2
Anselm, Aquinas and the kalām: what each premise does
. . . . . . . . . . . . . . . . . . . . . . . . . . .
46
7.3
Four truth values, a fifth, and the emptiness of emptiness
. . . . . . . . . . . . . . . . . . . . . . . . . . .
46
7.4
Dependent origination: cessation, conditionality and where linearity is used . . . . . . . . . . . . . . . . .
47
7.5
Sevenfold predication is not truth-functional . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
7.6
Standpoint-indexed connectives: when the conjuncts’ bhaṅgas suﬀice . . . . . . . . . . . . . . . . . . . . .
48
7.7
Navya-Nyāya outside Prop, and across a cubical bridge . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
48
7.8
Dignāga’s wheel of reasons: two valid cells out of nine
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
7.9
Mohist móu: when parallel inference holds, and when it fails
. . . . . . . . . . . . . . . . . . . . . . . . .
49
7.10 The Daxue’s eight steps and the rectification of names . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
7.11 The categorical syllogism and the Stoic indemonstrables . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
7.12 Trinitarian grammar: relations of origin under a quotient
. . . . . . . . . . . . . . . . . . . . . . . . . . .
52
4

## Page 6

7.13 The Mūl Mantar: oneness as a premise, timelessness as invariance
. . . . . . . . . . . . . . . . . . . . . .
52
7.14 The ledger: one axiom, zero open goals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
8
Verification and cognitive security
53
8.1
Four gates, from layer order to proposal acceptance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
8.2
Adversarial hermeneutics, answered structurally . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
8.3
An active-inference reading of the gates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
9
Statistics and visualizations
56
9.1
The formalization itself as data: declarations, axioms and proof sizes . . . . . . . . . . . . . . . . . . . . .
56
9.2
The domain objects as data: psalms, hexagrams, sandhi, stems, shards, apparatus and chains . . . . . . .
58
9.3
Exhaustive censuses of the logics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
62
9.4
The gates as data: hand-written and blind proposals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
64
10 Scope, corrections and future work
69
10.1 What the theorems do not claim
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
10.2 Corrections the citation audit made to the design brief . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
10.3 Roadmap status: what is delivered, and what access still blocks . . . . . . . . . . . . . . . . . . . . . . . .
70
10.4 Availability
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
72
11 Supplement S01 — Premise registry and axiom ledger
73
12 Supplement S02 — Citation audit of the design brief
74
12.1 Sources the implementation added, and how each was checked . . . . . . . . . . . . . . . . . . . . . . . . .
74
13 References
76
5

## Page 7

1
Abstract
We describe Lean_Scripture, a Lean 4 library [de Moura and Ullrich, 2021] that formalizes load-bearing structures
of scriptural and philosophical-logical traditions: Biblical (Hebrew, Greek and Latin), Talmudic and Mishnaic, Islamic
(Qurʾānic recitation, ḥadīth transmission, fiqh and Qurʾānic inheritance), Vedic (Pāṇinian grammar, Mīmāṃsā and the
Upaniṣads), Navya-Nyāya, Buddhist (Pāli, Madhyamaka and Dignāga’s logic), Jain, Chinese (Mohist, Yijing and the
Confucian classics), Stoic logic as inherited by Patristic authors, Sikh (the Japji Sahib) and Latter-day Saint (the Book
of Mormon) scripture, together with one oral-combinatorial corpus (Ifá). The library is organized as a strict five-layer
dependency graph:
• L0: canon-parametric corpora;
• L1: grammars and recitation;
• L2: transmission and critical-apparatus graphs;
• L3: executable deontic, ritual and legal semantics;
• L4: non-classical logics and doctrinal kernels.
The design follows one rule. The kernel certifies derivability (Γ ⊢𝜑), never the truth of Γ. So no premise may stay
hidden. The whole library compiles with no sorry and no custom axiom outside one registered Layer-4 premise; a claim
no derivation can reach enters as an explicit hypothesis, and the kernel certifies its logical status instead. Every result
either carries its premises in its type or depends on a premise registered in a public ledger. A metaprogram runs inside
lake build and fails the build on any violation. It audited 21,789 declarations across 175 modules for this paper.
The release contains 90,248 lines of Mathlib-free Lean, with 4,204 named theorems and 81 kernel-checked examples.
Representative results:
• a certified partial bijection between Masoretic and Septuagint psalm numbering, and three liturgical calendars on
one day axis: Easter proved a Sunday between 22 March and 25 April for every year, Hillel II’s calendar with lo
ADU rosh and its fourteen year types, and the tabular Hijri calendar as a certified bijection;
• a round-trip theorem for Open Scriptures Hebrew and Aramaic morphology codes, run over every code of the
Westminster Leningrad Codex;
• termination and normal forms for a rule-ordered fragment of Pāṇinian sandhi, and a tripādī fragment of 22 sūtras with
retroflexion, contact assimilation, optional rules and accent; Piṅgala’s prastāra as binary counting and Hemacandra’s
metres as Fibonacci numbers;
• one place-value law for Hebrew gematria, the Arabic abjad and Greek isopsephy, with Atbash proved an involution;
• a weak Menger duality showing that a shared narrator caps the corroboration of a ḥadīth at one, however many
chains are counted, and a verified cut checker that makes such bounds exact, run on a real isnād dataset;
• kernel-counted agreement of five printed editions with the SBL Greek New Testament over all 773 apparatus units
of John;
• order independence and finite-automaton collapse for Horn-clause legal chapters, and exact Qurʾānic inheritance
shares with proportional ʿawl and radd;
• unique resolution of time-stamped Talmudic disputes, against none for odd loops and two for even loops, and CF2
semantics, which resolves every three-argument dispute;
• the modes of acquisition of Mishnah Kiddushin, with its dispute located exactly;
• a consistent dyadic model of the Mīmāṃsā śyena controversy where Standard Deontic Logic is inconsistent, and
basic Mīmāṃsā deontic logic as a deep embedding, with a sound, complete and decidable cut-free sequent calculus;
• Scott’s ontological argument in KB with modal collapse, Anderson’s emendation, which avoids collapse, an axiom-
free proof that Gödel’s original axioms are inconsistent, and a port of a 30-theory ontological dataset in which all
159 axioms become explicit hypotheses;
• Belnap–Dunn emptiness whose own emptiness is satisfiable, and Dignāga’s wheel of reasons decided cell by cell;
• a complete census of the categorical syllogism under and without existential import, and Chrysippus’s five indemon-
strables with his first thema;
• Anselm’s Proslogion II reduced to a single premise, and the First Way and the kalām argument with each premise’s
role separated by countermodels;
• Rabbi Ishmael’s kal va-ḥomer with an exact dayyo cap, gezerah shavah as a congruence that does not compose, and
the order-sensitivity of kelal u-ferat;
• standpoint-indexed connectives that decide exactly when the conjuncts’ bhaṅgas fix a compound’s, dependent origi-
nation with the conjunctive premise isolated, the Daxue’s two chains, and the Mūl Mantar’s oneness as a satisfiable
but non-logical premise;
• a proof that Jain sevenfold predication is not truth-functional;
• Navya-Nyāya delimited absence kept outside proof-irrelevant Prop, with a Cubical Agda bridge in which identity of
6

## Page 8

structure is not a proposition, and a port of a published cubical treatment that finds six of its fifteen theorems false
as stated;
• Mohist móu inference as monotonicity.
Every theorem, axiom profile and proof size is also exported by Lean itself, as are censuses obtained by evaluating the
formal definitions. The figures drawn from them show, for example, that all 25 acyclic attack relations on three arguments
have exactly one stable extension, while only 171 of the 487 cyclic ones do. Twenty-three corpora are rebuilt byte for byte
from pinned upstream snapshots into 96,267 content-addressed units, verified by a checker whose soundness is a kernel
theorem. A pure-Lean SHA-256 cross-checks the content addresses produced by the Python ingester. A kernel-anchored
gate accepts or rejects proposed formalizations, logged runs over 14 hand-written candidates and 10 blind language-model
proposals show what it catches. We also audited the design brief’s own 28 citations: all exist, and 10 needed correction.
The same audit found that the brief’s “fifth value collapses onto an existing corner” holds only at the designation level,
and we prove that it fails at the level of consequence.
Keywords: Lean 4, formal verification, comparative philosophy of logic, textual criticism, ḥadīth authentication, deontic
logic, paraconsistency, Navya-Nyāya, cognitive security
7

## Page 9

2
Introduction
2.1
What a kernel can certify about scripture, and what it cannot
An interactive theorem prover checks one thing: that a conclusion follows from stated premises by the rules of its logic.
Applied to sacred texts, that check is powerful and limited. It is powerful because traditions of scriptural reasoning already
contain precise formal systems:
• grammars (Pāṇini’s Aṣṭādhyāyī );
• transmission sciences (ʿilm al-ḥadīth, New Testament textual criticism);
• legal calculi (uṣūl al-fiqh, Talmudic argumentation, Mīmāṃsā hermeneutics);
• logics (Navya-Nyāya, the Buddhist catuṣkoṭi, Jain syādvāda, the Later Mohist canons).
These systems can be stated exactly and their consequences checked mechanically. It is limited because the kernel certifies
derivability, never truth. It cannot confirm a historical claim, an inspiration claim or a metaphysical premise. It can
only expose which premises a conclusion needs.
This paper takes that limitation as its design principle. The project’s lasting contribution is not to “prove” any tradition.
It is to make the premise set Γ of every doctrinal or interpretive conclusion impossible to hide. A theorem either lists its
premises as explicit arguments in its type, or depends on a kernel axiom recorded in a public ledger (see Verification and
cognitive security). The build fails otherwise.
2.2
Why no single logic serves every tradition
No single classical logic can host these canons without distorting them. Each tradition exercises a different mathematical
foundation:
• Biblical criticism needs dependent families of witnesses, partial alignments between versification schemes, and
higher-order modal logic for philosophical theology.
• Talmudic reasoning needs argumentation frameworks with loops, plus rules for acting under doubt that are not
probabilistic [Gabbay and Koppel, 2011, Abraham et al., 2014].
• Islamic jurisprudence needs Horn theories and automata [Abdelwahab, 2026], and ḥadīth authentication needs
multi-path transmission graphs [Farooqi et al., 2024, Ghriss, 2025, Aldoboni et al., 2026].
• Vedic hermeneutics needs non-normal dyadic deontic logic [Ciabattoni et al., 2015, van Berkel et al., 2023, Ciabattoni
et al., 2025].
• Navya-Nyāya needs non-extensional identity and relational structure that proof-irrelevant propositions erase [Pan-
day and Ghosh, 2026].
• Buddhist dialectic needs paraconsistent and paracomplete four-valued semantics [Belnap, 1977, Priest, 2010].
• Jain philosophy needs standpoint-indexed predication [Ganeri, 2002, Priest, 2008].
• Mohist disputation needs monotonicity-sensitive inference [Liu et al., 2011, Sun and Liu, 2020].
• Scholastic, Avicennan and Stoic argument needs categorical and propositional logics whose validity is decided
by small models, and Buddhist epistemology needs Dignāga’s classification of reasons.
• Islamic inheritance needs exact rational arithmetic with proportional reduction and return.
We therefore use Lean’s dependent type theory as a metalanguage. It hosts deep and shallow embeddings of each object
logic over explicit models, and keeps every frame condition in the theorem statements.
2.3
Contributions, layer by layer
1. Architecture (see Architecture). A five-layer, one-way dependency graph with 175 registered modules. A kernel-
side metaprogram enforces three things during lake build: layer order, the absence of sorry and custom axioms
in Layers 0–3 with registered premises only in Layer 4, and zero sorrys anywhere in the library.
2. Corpus and grammar layers (see Corpora and grammars). A content-addressed binary corpus contract, with a
pure-Lean SHA-256 that re-derives the Python ingester’s identifiers. Certified versification alignments. Easter, Hillel
II’s calendar and the tabular Hijri calendar on one day axis. A round-trip theorem for OSHB morphology. Piṅgala’s
prosody and the letter-numeral systems of Hebrew, Arabic and Greek. A terminating, rule-ordered fragment of
Pāṇinian sandhi. A decidable tajwīd partition. The Yijing and Ifá combinatorial indices.
3. Transmission layer (see Transmission graphs). Rank-certified acyclicity. A constructive weak Menger duality that
discounts corroboration for overlapping chains. Typed isnād defects. A total witness-to-reading schema for two
contested New Testament passages.
8

## Page 10

4. Executable-law layer (see Executable law and ritual). Horn closure as a closure operator with order independence
and finite-automaton collapse. A ritual-purity automaton. Al-sabr wa al-taqsīm. Levitical purity as a guarded state
monad. Dung argumentation, with the theorem that rank-certified (time-stamped) disputes have exactly one stable
resolution, and CF2. The modes of acquisition of Mishnah Kiddushin. Qurʾānic inheritance with exact shares.
Mīmāṃsā deontics, bMDL and its decidable sequent calculus.
5. Doctrinal and non-classical layer (see Non-classical logics and doctrinal kernels). Scott’s and Anderson’s onto-
logical arguments with explicit frames, Gödel’s original inconsistency, and a port of a published ontological dataset
with every premise a hypothesis. Four- and five-valued paraconsistency with modal emptiness. Sevenfold predication.
Intensional Navya-Nyāya structures, with a cubical bridge. Dignāga’s wheel of reasons. The categorical syllogism
and the Stoic indemonstrables. Mohist monotonicity. Trinitarian grammar. One registered axiom in Layer 4 and
zero tracked open goals — the eschaton carried as an explicit hypothesis — exactly as the design brief prescribes.
6. Statistics (see Statistics and visualizations). Figures computed by Lean itself: declaration statistics, axiom profiles
and proof sizes from a metaprogram, and domain censuses (psalm alignment, hexagram dynamics, sandhi junctions,
all three-argument argumentation frameworks, syādvāda compositionality, a five-logic validity profile) obtained by
evaluating the formal definitions.
7. Epistemic hygiene (see Verification and cognitive security). An axiom ledger generated from the kernel, a kernel-
anchored gate for machine-proposed formalizations, and a citation audit of the project’s own design brief (see Scope,
corrections and future work).
Among these contributions, six results are novel findings rather than infrastructure, and each is certified by a named
artifact: six of a published cubical treatment’s fifteen theorems are false as stated (counterexample and corrected version
given); Gödel’s original ontological axioms are inconsistent, proved with no ontological axioms at all; Anselm’s simplified
argument needs only one premise; the deontic logic GbMDL is sound, complete and decidable with cut admissible; exact
corroboration certificates are extracted from a real multi-chain isnād corpus; and the eschatological promise is carried as
an explicit hypothesis — certified not logically forced, certified consistent, and its liturgical response derived conditionally
— leaving the library with zero sorrys. They are shown below.
All claims in this paper are tied to declarations in docs/FORMALIZATION_MAP.md, whose file:line anchors are regenerated
from source in CI.
9

## Page 11

Figure 4: Novel findings, each with its certification: the badge names the artifact — a kernel-checked theorem, a kernel-
certified certificate set, or a counterexample — that carries the finding.
10

## Page 12

3
Architecture
3.1
Five layers, one direction of dependency
The library is a single Lake package, Scripture, under lean/. Lean’s core library is its only dependency: there is no
Mathlib. A cold build therefore takes under a minute on commodity hardware, and the axiom ledger records only choices
made in this repository. The five layers are:
Table 1: The five layers. Module counts are those of the registry in Scripture/Audit/Layers.lean.
Layer
Content
Invariant
Modules
L0
Canon-parametric corpora,
loci, alignments, content
addressing
no sorry, no custom axiom
9
L1
Grammars, morphology,
recitation rules,
combinatorial indices
no sorry, no custom axiom
22
L2
Transmission and
critical-apparatus graphs
no sorry, no custom axiom
9
L3
Executable deontic, ritual
and legal semantics
no sorry, no custom axiom
82
L4
Non-classical logics and
doctrinal kernels
premises in types, or
registered in the ledger
53
A module may import only modules of the same or a lower layer.
Generic engines live in Scripture.Core (Corpus,
Provenance, Logic), and tradition modules instantiate them. For example:
• Scripture.Islamic.Fiqh (L3) instantiates Scripture.Core.Logic.Horn (L3);
• Scripture.Buddhist.Catuskoti (L4) instantiates Scripture.Core.Logic.FDE (L4).
3.2
Gates that run inside the kernel build
The design brief calls for four CI gates. We moved three of them into the kernel build, so a violation is a build failure
rather than a lint warning. Scripture.Audit.Check imports every content module and runs two commands written as
Lean metaprograms:
Definition 1 (Layer discipline, Gate 0). Let ℓ(𝑀) ∈{0, … , 4} be the layer that Scripture/Audit/Layers.lean
assigns to module 𝑀. The library satisfies layer discipline when every Scripture.* module has a layer and every import
𝑀→𝑁satisfies ℓ(𝑁) ≤ℓ(𝑀). #scripture_dag_gate decides this from the module headers in the environment.
Definition 2 (Premise discipline, Gates 2–3). Let ℱ= {propext, Quot.sound, Classical.choice}, let ℛbe the
registered confessional axioms and 𝒮the sorryAx allowance. A declaration 𝑑in layer ℓsatisfies premise discipline when
axioms(𝑑) ⊆ℱfor ℓ≤3, and axioms(𝑑) ⊆ℱ∪ℛ∪𝒮for ℓ= 4. The allowance is empty, 𝒮= ∅: no declaration may
depend on sorryAx anywhere in the library. A claim no derivation can reach — the eschaton is the running example —
therefore enters only as an explicit hypothesis in a theorem’s type, never as a fake proof; the kernel then certifies the
claim’s logical status instead (promise_not_forced, promise_consistent). #scripture_axiom_gate computes axioms(𝑑)
with Lean.collectAxioms for every declaration of every registered module.
Both gates run on every build (Definition 1 and Definition 2); anything else fails it.
On the release described here, the gates report:
Gate 0 ok: 175 registered modules, imports respect the layer order
Gates 2–3 ok: 21789 declarations audited; no sorryAx
We tested the gates by adding, to the L1 module Scripture.Oral.Ifa, a sorry-proved theorem, an unregistered axiom,
and a theorem that uses that axiom. The build failed and named all three declarations. Gate 1 (deterministic ingestion)
and Gate 4 (candidate acceptance) live in Python because they concern files and external proposals (see Verification and
cognitive security).
11

## Page 13

3.3
Where everything lives: the repository layout
The repository follows the docxology template’s standalone-project convention:
lean/
Lake package (lakefile.lean, lean-toolchain = v4.35.0)
Scripture/Core/
Corpus/, Provenance/, Logic/
— generic engines
Scripture/{Biblical,Talmudic,Islamic,Vedic,NavyaNyaya,Buddhist,Jain,Chinese,Oral}/
Scripture/Audit/
Layers.lean, Gate.lean, Check.lean
lean/Reports/
Ledger, Stats, Export (report printers; lake env lean)
data/upstream/
pinned sample snapshot; sources.yaml + lock for the shards
data/corpus/
sample.bin + MANIFEST.sha256; shards/ (the pinned corpus blobs, each with .loci
and .manifest)
data/gate4/
Gate 4 candidates, log.jsonl, summary.json; llm/ (blind proposals)
data/upstream/benzmuller2026/
vendored sources of the ported 30-theory dataset (CC BY 4.0)
data/stats/
declaration statistics, domain exports, summary (generated, checked)
src/ scripts/ tests/
Python orchestration (no theorem content)
agda/
Cubical Agda bridge for Navya-Nyāya and the Panday–Ghosh port (--cubical --safe)
docs/
PREMISES, AXIOM_LEDGER, FORMALIZATION_MAP, CITATION_AUDIT
docs/manuscript/
this paper (rendered by the docxology template)
The Python layer only orchestrates Lake, ingests corpora, regenerates the ledger, the formalization map and the statistics,
draws the figures, and checks proposed formalizations. Its 266 tests reach 96.5% branch coverage of src/ without mocks.
Wherever a test can, it calls the real lake.
12

## Page 14

4
Corpora and grammars (Layers 0–1)
4.1
Loci indexed by canon, with no privileged Bible
Every address is a Locus T indexed by a Tradition value. The index fixes both the canon and its unit system:
• biblical .protestant66 and biblical .tanakh are different indices;
• talmudic .bavli addresses [tractate, daf, amud];
• vedic .rig addresses [maṇḍala, sūkta, ṛc].
Definition 3 (Locus). For a tradition 𝑇with unit depth 𝑑(𝑇), a locus of 𝑇is a path (𝑝1, … , 𝑝𝑑(𝑇)) of positive naturals
together with a 64-bit content id. The smart constructor Locus.mk? returns a locus exactly for well-formed paths (Locus.
mk?_wellFormed), and loci of different traditions have different types even when their paths coincide.
4.2
A binary corpus contract that keeps text out of the elaborator
Elaborating each verse of a large corpus as a top-level definition exhausts the elaborator. The corpus contract therefore
separates text from metadata.
1. Ingestion. scripts/ingest.py normalizes each unit to Unicode NFC and hashes it with SHA-256. The unit’s uid
is the first eight digest bytes, read big-endian. The texts go into a flat SCRB blob: a header, an index sorted by uid,
and a payload.
2. Metadata stub. The ingester also writes a generated Lean module containing only metadata. The kernel checks
three invariants on it, each by rfl or decide:
• cardinality (entries_length);
• strictly increasing uids, hence no collisions (uids_strictly_sorted, uids_nodup);
• well-formed loci for every row (all_wellFormed).
3. Lean-side SHA-256.
The library contains a dependency-free FIPS 180-4 SHA-256 (Scripture.Core.Corpus.
SHA256).
Build-time #guard_msgs tests check it against the FIPS vectors.
The executable scripture-lookup
verify re-hashes every payload in Lean and compares the result with the index. Two independent implementations
(Python’s hashlib and Lean) therefore agree on all 17 sample units. The sample spans Hebrew, Arabic, IAST
Sanskrit, Pāli, classical Chinese and English.
4. Determinism. CI regenerates the blob, manifest and stub and requires byte equality with the committed files
(Gate 1).
The committed sample is deliberately small and in the public domain. It holds Genesis, John, Psalms and Malachi in
the KJV, the consonantal Leningrad text of Genesis 1:1, a Mishnah incipit, unvocalized Qurʾān 1:1 and al-Bukhārī 1,
Ṛgveda 1.1.1, Dhammapada 1, Tattvārthasūtra 1.1, and passages from the Daodejing, Mozi 45 and Yijing hexagram 1.
Full corpora go through the same pipeline under their own licenses and are not committed.
4.3
Pinned upstream shards, rebuilt byte for byte
Twenty-three larger corpora are fetched at pinned commits (or, for object storage, pinned by the SHA-256 of every file in
data/upstream/sources.lock.json) and packed by scripts/corpora.py into one SCRB shard each. Each shard comes
with a manifest and a locus table that maps every source reference to its content address.
Table 2: The pinned-upstream shards, generated from data/corpus/shards/index.json and data/upstream/sources.
yaml. The Hebrew Bible is the Westminster Leningrad Codex with the OSHB morphology [Open Scriptures].
Shard
Upstream
Tradition
Source units
Content addresses
oshb
Westminster
Leningrad Codex
with OSHB
morphology
biblical/tanakh
23,213
22,932
sblgnt
SBL Greek New
Testament (text
and apparatus)
biblical/
protestant66
7,939
7,925
dhp
Dhammapada
(Mahasangiti root
text)
buddhist/
paliTipitaka
423
423
13

## Page 15

Shard
Upstream
Tradition
Source units
Content addresses
mishnah_berakhot
Mishnah Berakhot
(Torat Emet 357,
via Sefaria export)
talmudic/mishnah
57
57
quran
The Qur’an, Tanzil
simple text (Hafs),
verbatim
quranic/hafs
6,236
6,057
rigveda
Rgveda-Samhita
(ed. Aufrecht; data
entry van Nooten
& Holland;
GRETIL TEI)
vedic/rig
10,552
10,439
mishnah_
kiddushin
Mishnah
Kiddushin (Torat
Emet 357, via
Sefaria export)
talmudic/mishnah
47
47
lunyu
Lunyu (Analects),
chinese-poetry
edition
chinese/lunyu
512
512
mengzi
Mengzi (Mencius),
chinese-poetry
edition
chinese/mengzi
690
686
daxue
Daxue (Great
Learning),
chinese-poetry
edition
chinese/daxue
16
16
zhongyong
Zhongyong
(Doctrine of the
Mean),
chinese-poetry
edition
chinese/
zhongyong
39
39
shijing
Shijing (Classic of
Poetry),
chinese-poetry
edition
chinese/shijing
1,319
1,316
udana
Udana
(Mahasangiti root
text)
buddhist/
paliTipitaka
667
562
itivuttaka
Itivuttaka
(Mahasangiti root
text)
buddhist/
paliTipitaka
711
493
suttanipata
Sutta Nipata
(Mahasangiti root
text)
buddhist/
paliTipitaka
1,294
1,285
mishnah_avot
Pirkei Avot (Torat
Emet 357, via
Sefaria export)
talmudic/mishnah
108
108
mishnah_
sanhedrin
Mishnah Sanhedrin
(Torat Emet 357,
via Sefaria export)
talmudic/mishnah
71
71
mmk
Nagarjuna,
Mulamadhya-
makakarika
(GRETIL TEI)
buddhist/
sanskrit
448
448
yogasutra
Patanjali,
Yogasutra
(GRETIL TEI)
darsana/yoga
195
195
14

## Page 16

Shard
Upstream
Tradition
Source units
Content addresses
katha_upanishad
Katha Upanisad
(GRETIL TEI)
vedic/upanisad
119
119
book_of_mormon
The Book of
Mormon
(bcbooks/scriptures-
json, bom-4)
restoration/
bookOfMormon
6,604
6,598
japji
Japji Sahib (Guru
Granth Sahib, angs
1-8; Shabad OS
database)
sikh/
guruGranthSahib
385
366
vulgate_
clementine
Clementine
Vulgate (scrollmap-
per/bible_databases)
biblical/
catholic73
35,809
35,573
all
97,454
96,267
Together the shards hold 96,267 distinct addresses for 97,454 source units. A repeated verse is one text and therefore one
address, and the locus table still resolves every reference. Normalization is a recorded decision, not a silent one. NFC
changes the byte sequence of 23,011 of the 23,213 Hebrew verses (combining marks are reordered, the text is canonically
equivalent), and that normalization is applied.
The Tanzil license forbids changing the text, so the Qurʾān shard is
verbatim, and the build records that NFC would have altered 5,657 of its verses.
The shards are too large to elaborate, so their invariants are discharged by a checker whose soundness is a kernel theorem.
Theorem 1 (Checker soundness). For every byte array 𝑏, if Blob.verify accepts 𝑏then the index uids of 𝑏are
pairwise distinct and every payload re-hashes to its own uid (Blob.verify_sound):
verify 𝑏= true ⟹Nodup(uid1, … , uid𝑛) ∧∀𝑖≤𝑛, uid64(text𝑖) = uid𝑖.
(4.1)
CI fetches the pinned upstreams, rebuilds every shard byte for byte and runs the compiled checker of Theorem 1 over all
of them. Each shard keeps its upstream license, recorded in a notice next to the blobs. The Ṛgveda is CC BY-NC-SA,
so that shard is non-commercial; its accent marks are dropped, as in GRETIL’s own plain text. GRETIL and CText
themselves are unreachable from the build environment, so the Ṛgveda comes from a GitHub mirror of GRETIL’s TEI
files. The Kanseki Repository’s classical Chinese texts were not sharded, because none of their repositories states a license;
the Lunyu stands in for CText.
Blob.lookup shows the @[implemented_by] pattern. The kernel sees a linear-scan specification, while compiled code
runs a binary search. Because implemented_by is a trusted compiler pragma, we do not claim it is verified. The verify
executable re-checks the sample instead.
4.4
Versification alignments as certified partial bijections
A PartialIso 𝛼𝛽is a pair of partial maps with proofs that each inverts the other wherever it is defined.
Partial
isomorphisms compose (PartialIso.trans) and reverse (symm).
Proposition 1 (Psalm numbering). The certified Masoretic →Septuagint psalm map is a partial bijection defined on
exactly 144 of the 150 Masoretic psalms; it refuses the two merges (MT 9–10, 114–115) and the two splits (MT 116, 147)
(psalms_bijective_count).
Three classical versification divergences are certified:
• Psalms, MT ↔LXX/Vulgate. The certified map covers exactly the one-to-one ranges and refuses merges and
splits:
– MT 9–10 →LXX 9 and MT 114–115 →LXX 113 are merges;
– MT 116 →LXX 114–115 and MT 147 →LXX 146–147 are splits.
Hence psalms_bijective_count: exactly 144 of 150 psalms align. Psalm 23 is LXX 22 (psalm23_is_lxx22).
• Malachi. English 4:1–6 = Hebrew 3:19–24 (elijah_verse: English 4:5 ↦Hebrew 3:23).
• Joel. English 2:28–32 = Hebrew 3:1–5, and English 3 = Hebrew 4 (spirit_poured).
15

## Page 17

A reusable tactic, alignment_tac, discharges the inverse obligations. It splits every branch of the range conditions and
closes the arithmetic with omega.
4.5
Three calendars on one day axis
Liturgical time is a corpus coordinate too. Scripture.Core.Calendar.JDN puts every calendar on the integer Julian Day
Number, with weekdays numbered from Sunday, and proves the Gregorian and Julian conversions additive in the day
field (gregorian_add_day, julian_add_day); the Gregorian reform is the step from Julian 4 October 1582 to Gregorian
15 October 1582, a Thursday to a Friday (reform_1582).
Theorem 2 (Easter is a Sunday between 22 March and 25 April). For every year, the anonymous Gregorian
algorithm (Meeus–Jones–Butcher), stated exactly as printed, returns a date between 22 March and 25 April (gregori-
anEaster_range) that is a Sunday by the independent Julian-Day weekday (gregorianEaster_sunday); the same holds
for Meeus’s Julian algorithm in Julian reckoning (julianEaster_range, julianEaster_sunday).
The heart of the proof is a modular identity: the algorithm’s Sunday letter cancels its epact against the weekday of 22
March, for every century and every year within it (sunday_core). It is proved for all years, not enumerated. Gauss’s
formulation, with its two exceptional rules, agrees with the anonymous one for every year from 1583 to 4099, checked by
the kernel (gauss_agrees). The module reproduces the extremes, 22 March in 1818 and 2285 and 25 April in 2038, and
Orthodox Easter 2024, 22 April Julian, that is 5 May Gregorian (gregorian_examples, julian_examples).
Scripture.Judaic.Calendar encodes Hillel II’s fixed calendar: the molad counted in ḥalakim (1080 to the hour), the
19-year cycle with leap years 3, 6, 8, 11, 14, 17 and 19, and the four postponements (deḥiyyot).
Theorem 3 (Lo ADU rosh and the fourteen keviyot). For every year: Rosh Hashanah never falls on Sunday,
Wednesday or Friday (lo_adu_rosh); a common year has 353, 354 or 355 days and a leap year 383, 384 or 385, and the
pair (weekday of the new year, year length) is always one of the 14 keviyot (yearLength_mem); and no two consecutive
years are leap years (no_consecutive_leaps).
The postponements GaTaRaD and BeTUTaKPaT exist precisely to exclude 356 and 382 days. The proof reduces every
year to the weekday of its molad and its parts within the day, with the carry into the next year’s molad made explicit, so
that each case is a small linear problem. Each of the 14 keviyot occurs between AM 5701 and 5736 (keviyot_attained),
and the kernel reproduces Rosh Hashanah 5785, Thursday 3 October 2024, and 5786, 23 September 2025 (anchors).
Scripture.Islamic.Hijri formalizes the tabular Hijri calendar, with the common 30-year scheme of eleven leap years (2,
5, 7, 10, 13, 16, 18, 21, 24, 26, 29) and the civil epoch, Friday 16 July 622 Julian, JDN 1948440 (epoch_julian).
Theorem 4 (The tabular Hijri calendar is a certified bijection). The closed-form conversions between Hijri dates
and day counts are mutually inverse for every valid date and every day count (fromDays_toDays, toDays_fromDays); a
year has 355 days exactly when it is a leap year and 354 otherwise (yearLength); and every 30 years add 10,631 days
(cycle).
The tabular arithmetic generalizes to a parameterised Scheme (leap-pattern offset and epoch): the cycle and leap-periodicity
theorems hold for every offset, and the Thursday-epoch variant is certified by computation alongside the base scheme,
whose closed-form inverse the offset-14 schemes inherit.
The three calendars share one time axis: each maps its dates to Julian Day Numbers through Scripture.Core.Calendar.
JDN, so cross-calendar statements become equations between integers rather than separate conversion chains. The weekday
function (j + 1) % 7 and its periodicity lemma apply uniformly across all three systems.
The exported tables, plotted below, run the verified functions themselves. Over the 2,517 Gregorian years 1583–4099,
Easter falls on thirty-five distinct dates, every day from 22 March to 25 April; the most frequent, 10 April, occurs in
102 years. Over the 1,000 Hebrew years AM 5001–6000, the new year falls on exactly four weekdays, Monday, Tuesday,
Thursday and Saturday; 368 years are leap years, and all fourteen keviyot occur, from Thursday, 354 days (182 years)
down to Thursday, 355 days (33 years).
The month structure inside the year is now mechanized too: Scripture.Core.Calendar.HebrewMonths proves that the
keviah fixes the whole month pattern — ḥaser years close both Ḥeshvan and Kislev at 29, kesidrah years keep Ḥeshvan at
29 and Kislev at 30, shalem years open both at 30, and leap years carry Adar I (30) and Adar II (29) — so the month
lengths sum to the year length for every year type, and every month is 29 or 30 days. The exported patterns in the top
band of the figure are the Lean function’s own outputs.
Scripture.Islamic.HijriSchemes adds tabular schemes beyond the common one: variants that move one or two leap
years inside the 30-year cycle keep eleven leap years in every window (movedOne_leap_in_window, movedTwo_leap_in_
16

## Page 18

Figure 5: Easter dates (Gregorian and Julian, each in its own calendar) and Hebrew year types, computed by the verified
calendar modules.
Figure 6: Month patterns and scheme variants of the fixed calendars: the six Hebrew month-length patterns, the three
tabular Hijri variants’ leap-year patterns, and the structural divergence band.
17

## Page 19

window) yet are provably outside the stride-11 family (movedOne_not_stride11), each with the same certified epoch, 1
Muḥarram 1 AH = Julian 16 July 622. The middle band shows the three leap patterns side by side. For observed calendars
the module takes the structural route: whatever decides visibility, an observed month start lies within a fixed band around
the tabular start (divergence_le), tight at both ends (observedStart_first, observedStart_last) — the bottom band
shows the k = 2 instance — rather than a physical moon-visibility model, which would need data no pin certifies.
The mean-conjunction arithmetic of the fixed table is proved — consecutive conjunctions are always a month apart (conj_
gap_identity, conjunction_gaps_month_sized). The month-by-month indexing of the liturgical year is mechanized: the
civil month lengths rotate to begin at Nisan as a certified permutation (liturgicalLengths_sum), Nisan is 30 days in every
one of the six year types (nisan_always_full), a leap year shifts Nisan’s civil position from seventh to eighth (nisan_
leap_shift), and the running first-of-month counts fill the year exactly (monthStarts_last). What remains open is a
physically calibrated visibility model for the observed calendar, which would need observational data no pin certifies.
4.6
Hebrew and Aramaic morphology with a round-trip theorem
Open Scriptures Hebrew Bible tags such as HVqp3ms (Hebrew, verb, qal, perfect, third person, masculine, singular) or
HR/Ncfsa (a preposition prefix, then a feminine singular absolute common noun) get a typed abstract syntax, a printer
and a parser [Open Scriptures].
Theorem 5 (Morphology round trip).
For every well-formed analysis 𝑚, parsing its printed code returns 𝑚
(parse_print):
∀𝑚, WellFormed(𝑚) ⟹parse(print(𝑚)) = some 𝑚.
(4.2)
Corollary 1 (Codes are unambiguous). Distinct well-formed analyses never share a code (print_injective).
The proof is compositional. Each one-character field code has a proven inverse, each segment parses from the front of
the stream (parseSeg_toChars), and a fuel argument handles /-separated sequences. The abstract syntax covers the full
OSHB tag set: all 27 Hebrew and 26 Aramaic stems (Stem.ofCode_code), every verb-form letter, nouns, proper names,
adjectives, pronouns, particles, prepositions with and without the article, and the suﬀix types. Optional fields absent from
a code are typed none and printed as OSHB’s placeholder.
Coverage is measured, not asserted, and Theorem 5 is what makes the measurement meaningful. Reports/Export.lean
runs the verified parser over every distinct morphology code in the committed oshb shard. All 3,464 codes (2,946 Hebrew,
518 Aramaic), covering all 306,774 tagged words of the codex, parse, print back to the identical string, and pass the
well-formedness check. The same run counts 74,101 verbal forms in 42 attested stems, of which the qal accounts for 50,430
(see Statistics and visualizations).
4.7
Pāṇinian vowel sandhi: total, terminating and priority-ordered
Five sūtras of Aṣṭādhyāyī 6.1 are applied with Pāṇini’s exception-first (apavāda) priority:
1. 6.1.101 akaḥsavarṇe dīrghaḥ(homorganic vowels merge into the long vowel);
2. 6.1.88 vṛddhir eci (vṛddhi before e/ai/o/au);
3. 6.1.87 ād guṇaḥ(guṇa after a/ā);
4. 6.1.77 iko yaṇaci (i/u/ṛbecome semivowels before a vowel);
5. 6.1.78 eco ’yavāyāvaḥ(e/ai/o/au become ay/āy/av/āv before a vowel).
Theorem 6 (Vowel sandhi is total, terminating and normalizing). Let 𝑤(𝑣) = 2 for a simple vowel and 3 for a
diphthong. Then (i) every vowel junction has a rewrite (rewrite_total); (ii) every sūtra step strictly lowers the weight
of the junction, checked over all 144 junctions (step_decreases); and (iii) every derivation ends in a hiatus-free normal
form (derive_normal).
The termination argument of Theorem 6 is therefore a finite, auditable computation. The following derivations are checked
by decide:
• deva + indra →devendra;
• mahā + ṛṣi →maharṣi;
• iti + api →ityapi;
• su + āgatam →svāgatam;
• vidyā + ālaya →vidyālaya;
• kavi + indra →kavīndra;
18

## Page 20

• deva + aiśvarya →devaiśvarya;
• ne + anam →nayanam;
• po + anam →pavanam.
Rule priority is observable: for i + i, 6.1.101 pre-empts 6.1.77, and for a + e, 6.1.88 pre-empts 6.1.87.
4.8
The tripādī in sūtra order: retroflexion, assimilation, accent and optional forms
Scripture.Vedic.Tripadi continues into the last three quarters of book 8, where rules apply strictly in sūtra order. It
models nine sūtras over a phoneme stream with pada and compound boundaries:
• 8.3.34 visarjanīyasya saḥ(visarga to s before a voiceless consonant);
• 8.4.1–2 raṣābhyāṃno ṇaḥsamānapade and aṭkupvāṅnumvyavāye ’pi (retroflexion of n after r, ṛor ṣin the same
pada, across vowels, h y v r, velars, labials, ā and num), with 8.4.37 padāntasya (never at pada end);
• 8.4.40 stoḥścunā ścuḥand 8.4.41 ṣṭunā ṣṭuḥ(palatal and retroflex contact assimilation), with 8.4.44 śāt (no palatal-
ization after ś);
• 6.1.158 anudāttaṃpadam ekavarjam and 8.4.66 udāttād anudāttasya svaritaḥ(one udātta per pada; svarita after it).
Every derivation returns the trace of sūtras that fired. rāmaḥca passes through 8.3.34 and then 8.4.40 to rāmaś ca
(ramas_ca). Feeding the vowel-sandhi output rāma + ina into the tripādī yields rāmeṇa, so 6.1.87 feeds ṇatva (ramena).
Blocking is checked as well: arcanā, darśana and rathena keep their dental n, and praśna keeps its n only because of 8.4.44
(prasna_without_8_4_44 shows the form the pass would produce without it). Four results hold for every input, not just
the examples.
Theorem 7 (Invariants of ṇatva and accent). For every phoneme stream: (i) ṇatva changes nothing but n to ṇ
(natva_neutral); (ii) without an r, ṛor ṣtrigger it is the identity (natva_untriggered); (iii) it never rewrites the final
phoneme, which is 8.4.37 (natva_padanta); and (iv) a pada accented by 6.1.158 and 8.4.66 keeps exactly one udātta
(accent_one_udatta), as in Ṛgveda 1.1.1 agním īḷe (agnim_ile).
In this module the name rāmāyaṇa is given as one unit; pracaya and the lexical placement of the accent, which is input,
are not modeled. The rules it leaves out are added next. Scripture.Vedic.Tripadi2 extends the fragment to 22 sūtras
without changing the base pipeline, whose traces the theorems above fix:
• word-final sandhi: 8.2.30 coḥkuḥ, 8.2.39 jhalāṃjaśo ’nte, 8.3.23 mo ’nusvāraḥ, 8.4.55 khari ca;
• the visarga before sibilants, velars and labials (8.3.35–37);
• ṇatva across the members of a name (8.4.3), blocked by a g in the prior member, as in ṛgayana (rgayana);
• the blockers 8.4.42–43 (madhulit_tarati);
• the optional 8.4.45, 8.4.56 and 8.4.63.
Optional rules return sets of forms: tat śivaḥyields both tac śivaḥand tac chivaḥ(tac_chivah).
Theorem 8 (Optional rules extend, never replace, the obligatory derivation). For every rule list and every
input: not applying an optional rule is always one of its outcomes (mem_optScan_self), and the form produced by the
obligatory rules alone is always among the derived forms (obligatory_mem_derive). Outside names, the 8.4.3-aware ṇatva
coincides with that of 8.4.1–2 (natvaC_nonsamjna).
The vārttika that makes 8.4.45 obligatory before nasal suﬀixes (ṣaṇṇām) is not modeled. All three modules are fragments.
Porting the roughly 4,000 sūtras [Kiparsky, 2009] is future work, and they are its template.
4.9
Piṅgala’s prosody: binary counting, the meru and Fibonacci
Scripture.Vedic.Pingala formalizes the combinatorics of Piṅgala’s Chandaḥśāstra. The prastāra enumerates the metres
of 𝑛heavy (guru) and light (laghu) syllables; naṣṭa recovers a pattern from its row and uddiṣṭa a row from its pattern.
Theorem 9 (The prastāra is binary counting). For every 𝑛, naṣṭa and uddiṣṭa are mutually inverse between rows
0, … , 2𝑛−1 and 𝑛-syllable patterns (uddista_nasta, nasta_uddista), so the prastāra lists each of the 2𝑛patterns exactly
once (mem_prastara, prastara_nodup, prastara_length).
Theorem 10 (The meru and Hemacandra's count). The number of 𝑛-syllable patterns with 𝑘heavy syllables is the
𝑘-th entry of the 𝑛-th row of the meru-prastāra, which follows Pascal’s recurrence (meru_count), and each row sums to
2𝑛(meru_row_sum). Hemacandra’s enumeration of the metres of 𝑚morae is sound and complete for every 𝑚, and their
number is the Fibonacci number 𝐹𝑚+1 (matra_sound, matra_complete, matra_count).
19

## Page 21

The kernel lists the three-syllable prastāra, the fifth row of the meru (1, 5, 10, 10, 5, 1) and the first counts of metres
by morae (1, 2, 3, 5, 8, 13, 21, 34) (prastara_three, meru_five, matra_counts). The base cases are also verified by
computation: the zero-metre list is exactly [[]], the one-metre list is exactly [[laghu]], and Hemacandra’s count at
small arguments gives 1, 1, 2, 3, 5 metres for 0–4 morae (matraWords_zero, matraWords_one, fib_small, matra_count_
small). Rows can also be numbered as in the text: rowNo_nasta and rowNo_uddista make the 1-based numbering mutually
inverse with naṣṭa. The gaṇa names and the procedures saṅkhyā and adhvan remain unmodeled pending a critical edition
of the relevant Chandaḥśāstra passages.
4.10
Tajwīd: a decidable partition for nūn sākinah and tanwīn
The four treatments of an unvowelled nūn are decidable predicates over Arabic code points:
• iẓhār before the six throat letters;
• idghām before yarmalūn: with ghunnah before yāʾ, nūn, mīm, wāw, without it before lām and rāʾ;
• iqlāb before bāʾ;
• ikhfāʾ before the other fifteen letters.
Proposition 2 (The nūn sākinah partition). The four classes have sizes 6 + 6 + 1 + 15 (class_sizes), are pairwise
disjoint, and together are a permutation of the 28 consonants (partition_exact).
A stream scanner classifies junctions in vocalized text, as in min rabbihim, min baʿdi and anʿamta.
4.11
Yijing and Ifá as binary hypercubes
A hexagram is an element of ℤ2
6. If the bottom line is taken as the most significant bit, Shao Yong’s Xiantian order is
binary counting, the correspondence Leibniz recognized. The Fu Xi trigram order is binary 7 to 0 (fuxi_order_binary).
Proposition 3 (Hexagram symmetries and nuclear dynamics). Over all 64 hexagrams: complement and reversal
are commuting involutions; exactly 8 hexagrams are reversal-symmetric (reversal_symmetric_count); and the nuclear-
hexagram map sends every hexagram into {Qian, Kun, Jiji, Weiji} within two steps, with Qian and Kun fixed and Jiji ↔
Weiji a 2-cycle (nuclear_two_steps).
Ifá’s 256 odù are ℤ2
8. Exactly 16 are principal (méjì) and 240 are combinations, and the indexing is a bijection onto Fin
256. We deliberately fix no lineage-specific seniority order.
4.12
Letter-numerals: gematria, abjad and isopsephy share one law
Three alphabetic numeral systems, the Hebrew (Scripture.Judaic.Gematria), the Arabic abjad (Scripture.Islamic.
Abjad) and the Greek (Scripture.Christian.Isopsephy), are one construction.
Definition 4 (Units, tens and hundreds). The letter at place 𝑖(counting from 0) has value 𝑣(𝑖) = 10⌊𝑖/9⌋(𝑖mod 9+1),
so the first nine letters are units, the next nine tens and the next nine hundreds (placeValue).
Theorem 11 (One law for three alphabets). All 22 Hebrew values follow 𝑣(value_place); the 27 Greek numeral
letters, with the archaic ￿(6), ￿(90) and ￿(900), follow 𝑣(greek_place); the first 27 of the 28 abjad letters follow 𝑣and
the last is 1000 (abjad_place, abjad_thousand). The first 22 abjad values and the first 22 Greek values are exactly the
Hebrew values (abjad_hebrew, hebrew_prefix), and each system is additive over concatenation (hechrachi_append and
its counterparts).
Proposition 4 (Atbash is an involution). Atbash, which exchanges the 𝑖-th and the (21−𝑖)-th letters, is an involution
on every character up to final forms, hence on every word (atbash_atbash, atbash_atbash_word); it maps Jeremiah’s ￿￿￿
to ￿￿￿(Jer 25:26, 51:41) and ￿￿￿￿￿to ￿￿￿￿￿(Jer 51:1) (jeremiah_atbash).
The examples are values, not interpretations: ￿￿￿= ￿￿￿￿= 13, ￿￿￿￿= 26 and ￿￿￿￿￿￿= 318 (Gen 14:14, as Nedarim 32a reads
it) (gematria_examples), the basmala ￿￿￿￿￿￿￿￿￿￿￿￿￿￿￿￿￿￿￿= 786 (basmala), and 𝜄𝜂𝜎￿𝜐￿= 888 (iesous). Vowel points and
cantillation count zero.
4.13
Sefer Yetzirah: the alphabet’s classes and its 231 gates
Scripture.Judaic.SeferYetzirah checks the combinatorics of Sefer Yetzirah, not its cosmology.
Proposition 5 (Mothers, doubles and simples). The 22 letters split into 3 mothers ￿) ￿,(￿7 doubles ￿) ￿￿￿￿￿(￿and
12 simples, and each letter lies in exactly one class (partition_counts, class_unique).
20

## Page 22

The “231 gates” are the unordered pairs of letters, and their count is an instance of a general theorem.
Theorem 12 (The gates). For every list of 𝑛elements, twice the number of its unordered pairs is 𝑛(𝑛−1) (pairs_
length_mul), and for a list without repeats every pair joins two distinct elements (pairs_distinct). Hence the alphabet
has 231 gates, each joining two distinct letters (gates_231, gates_distinct).
Proposition 6 (Doubles, contraries and mothers).
Switching a double between its hard and soft articulation
is an involution without fixed points, giving 14 articulations (toggle_involutive, articulations_14); the book’s seven
contrary pairs, from wisdom and folly to grace and ugliness, form the same structure on 14 qualities (contrary_involutive,
contrary_ne); and the three mothers correspond one-to-one to air, water and fire (mother_element_bijective).
Which double carries which contrary pair differs between recensions and is not modeled.
21

## Page 23

5
Transmission graphs (Layer 2)
5.1
One provenance algebra for witnesses, narrators and lineages
A single node type covers manuscript witnesses (siglum, hand, century), narrators (identifier, lifespan, jarḥwa-taʿdīl
grade) and oral lineages. A single edge type records the relation and an optional typed defect: omission, substitution,
addition, transposition, taṣḥīf, idrāj or inqiṭāʿ.
Transmission is causal, so a CriticalGraph carries an acyclicity certificate, not an assertion.
Definition 5 (Acyclicity certificate). A rank certificate for a transmission graph (𝑉, 𝐸) is a function 𝑟∶𝑉→ℕwith
𝑟(𝑢) < 𝑟(𝑣) for every edge 𝑢→𝑣∈𝐸.
Proposition 7 (Certified graphs are acyclic). A graph with a rank certificate has no cycle: no witness reaches itself
(RankCert.no_cycle). Whether a candidate function is a certificate is decidable (checkRank_sound).
5.2
Corroboration that discounts shared narrators, from weak duality to exact certificates
Counting chains over-counts evidence. Forty chains that share one transmitter are, at that generation, a single report.
The correct measure is the number of internally vertex-disjoint chains, which by Menger’s theorem [Menger, 1927] equals
the size of a minimum vertex cut.
Definition 6 (Corroboration number). For a source 𝑠and a collector 𝑡, the corroboration number 𝜅(𝑠, 𝑡) is the largest
size of a family of 𝑠–𝑡chains that pairwise share no interior narrator.
We prove the direction that certification needs, constructively, for any finite family.
Theorem 13 (Weak Menger duality). If 𝐹is a family of internally disjoint chains and 𝐶is a set of narrators that
meets the interior of every chain of 𝐹, then (disjoint_le_cut)
DisjointFamily(𝐹) ∧Hits(𝐶, 𝐹) ⟹|𝐹| ≤|𝐶|.
(5.1)
The proof inducts on the family. For each chain it removes one cut vertex the chain uses; disjointness guarantees that no
other chain needed that vertex.
Corollary 2 (Bottleneck). If every chain passes through one narrator, every internally disjoint family has at most one
chain, however many chains are counted (bottleneck).
A Certificate pairs a disjoint family of size k with a hitting set of size k, which by Theorem 13 fixes the corroboration
number at exactly k.
Classical grading is a function of that certified number:
• gharīb: 1;
• ʿazīz: 2;
• mashhūr: 3 or more;
• mutawātir: at or above a threshold.
Scholars proposed thresholds of 4, 5, 10, 12, 40, 70 and more [Brown, 2009], so the threshold is an explicit parameter.
Proposition 8 (Thresholds only downgrade). For a fixed corroboration number, raising the tawātur threshold never
upgrades a report’s grade (grade_mutawatir_antitone).
Worked case. The ḥadīth of intentions (innamā al-aʿmālu bi-l-niyyāt, al-Bukhārī no. 1) is the textbook case of a report
that is single-stranded for its first generations. It passes from ʿUmar to ʿAlqama b. Waqqāṣ, then to Muḥammad b.
Ibrāhīm al-Taymī, then to Yaḥyā b. Saʿīd al-Anṣārī, and fans out only after Yaḥyā. With five chains through Yaḥyā,
Corollary 2 applies: every interior-disjoint subfamily has at most one chain (intentions_corroboration_le_one), and
the report is gharīb at its narrowest point for any threshold of 2 or more (intentions_gharib). The fan-out below Yaḥyā
uses generic transmitter identifiers and is illustrative.
Exact certificates. Weak duality bounds a family by a set that hits that family. To certify that 𝑘is the maximum, a cut
must meet every valid 𝑠–𝑡chain, including chains nobody has listed, and there are unboundedly many walks. Scripture.
Core.Provenance.Menger reduces this to a finite computation. reach is the set of nodes reachable from the source without
entering the cut. It is a forward closure that reaches its fixpoint within 𝑛rounds on 𝑛nodes (reach_closed).
Theorem 14 (Exact corroboration certificates).
22

## Page 24

(i) If the collector 𝑡is not reachable from 𝑠without entering a cut 𝐶, then every valid 𝑠–𝑡chain meets 𝐶in its interior
(cut_sound). (ii) Consequently, if a disjoint family 𝐹and a checked cut 𝐶satisfy |𝐹| = |𝐶| = 𝑘, every internally
disjoint family has at most 𝑘chains, so 𝜅(𝑠, 𝑡) = 𝑘exactly (ExactCert.maximal).
That is Menger’s min = max, certified per instance. For the ḥadīth of intentions, the cut {Yaḥyā} passes the check, so the
corroboration number is exactly one, not merely at most one among the listed chains (intentionsCert). A two-strand
ʿazīz graph needs a two-node cut, and the checker rejects any single node (azizCert).
This formalizes the overlap-discounting idea of recent graph-based ḥadīth authentication [Ghriss, 2025].
Exact certificates on real chains. scripts/menger_certs.py runs the checker on a real isnād dataset, the Muhaddithat
Networks collection of 97 chains, with narrators identified by stable ids and the data pinned by commit and checksum.
For every narrator reached by more than one chain, it takes the union of the chain prefixes reaching that narrator,
computes the maximum number of internally disjoint routes from the Prophet by max-flow on the node-split graph, and
extracts a minimum vertex cut of the same size. Each pair becomes an ExactCert that the kernel checks (Scripture.
Islamic.Generated.IsnadCerts): 33 certificates in about six seconds. The 31 narrator bundles hold 127 chains, but
their certified corroboration totals 84. The largest certified bundle, 11 chains over 27 narrators, has exactly 6 independent
routes (narrator_20001_exact), and both reports transmitted by two chains are gharīb, because their routes meet at
a single companion. The whole-dataset graph of 106 narrators has corroboration 13 by max-flow, but that value is not
kernel-certified, because the decision procedure exhausts memory at that size. The dataset deliberately over-represents
chains with women narrators, so these figures describe the dataset, not the tradition. The dataset states no license, so
only derived ids and certificates are committed.
The same generator has a loader for Multi-IsnadSet [Farooqi et al., 2024]: 7,748 ṢaḥīḥMuslim hadiths with 2,092 narrators,
whose 63,642 transmission edges reconstruct 14,155 sanad chains. Of the 3,586 hadiths carried by at least two sanads,
3,580 have corroboration 1 (gharīb) and 6 have corroboration 2 (ʿazīz); 400 are kernel-checked in Scripture.Islamic.
Generated.IsnadMIS, and the remaining bundles are recorded in data/stats/mis.json.
Figure 7: The Multi-IsnadSet certification pipeline: transmission edges reduce through reconstructed sanad chains and
hadiths to multi-sanad bundles, of which a subset are kernel-checked to an exact Menger bound. Almost every multi-sanad
report stays single-stranded (gharīb) at its narrowest point.
The whole-corpus value is kernel-certified as well. A checked flow decomposition of the Muhaddithat graph certifies its
23

## Page 25

corroboration as exactly 13 — a 13-narrator minimum cut over 106 vertices — without deciding the reachability closure
that exhausted memory at this size (Scripture.Islamic.Generated.CorpusFlow).
5.3
Chain continuity from lifespans, and typed transmission defects
A teacher→student link has one of three verdicts:
• certified, when the teacher’s death year is at least the student’s birth year plus a minimum hearing age;
• refuted, when both dates are known and the condition fails;
• undetermined, when a date is unknown.
Definition 7 (Continuity verdict). A teacher→student link with minimum hearing age 𝑎is certified when the teacher’s
death year is at least the student’s birth year plus 𝑎, refuted when both dates are known and that fails, and undetermined
otherwise. A chain is refuted as soon as one link is (refuted_link_refutes).
The minimum age is a parameter (default 5). Under it:
• Mālik (b. 93, d. 179) →al-Shāfiʿī (b. 150, d. 204) →Aḥmad b. Ḥanbal (b. 164) is certified;
• the “golden chain” Ibn ʿUmar →Nāfiʿ →Mālik is undetermined, because Nāfiʿ’s birth year is not known. The
checker does not certify what the data do not establish;
• a forged link from Nāfiʿ (d. 117) to al-Shāfiʿī (b. 150) is refuted, and by Definition 7 so is any chain containing it.
Against a registry of attested teacher→student edges, defects are located and typed.
Two adjacent unattested links
repaired by substituting one registered narrator are classified as taṣḥīf. A single unattested junction between two attested
segments is classified as idrāj (splicing). This mirrors the corruption types used to evaluate IsnadGuard [Aldoboni et al.,
2026].
5.4
Critical apparatus: witness schemas and the open SBLGNT apparatus
The NA28/UBS5 apparatus text is not reproduced. We encode a typed schema instead:
• witness classes and conventional dates;
• seven reading statuses (includes, includes with doubt signs, omits, omits with a blank space, relocated, added in the
margin, lacuna);
• publicly documented attestation facts for two variation units [Metzger, 1994].
Each unit is a total function from witnesses to statuses.
Proposition 9 (Pericope Adulterae, John 7:53–8:11). Over the encoded witness list, the earliest Greek witness that
lacks the passage dates to c. 200 (papyrus 𝔓66) and the earliest that contains it to c. 400 (Codex Bezae) (pa_earliest_
lacking, pa_earliest_attesting); every listed Greek witness before 400 lacks it.
Family 1 relocates it to the end of John and family 13 to after Luke 21:38. A and C are lacunose here, a status distinct
from omission.
Proposition 10 (Comma Johanneum, 1 John 5:7b–8a). No listed Greek manuscript dated before 1300 carries it in
its text (comma_absent_from_early_greek); the earliest attestation of any kind is Latin (Priscillian, c. 380).
These theorems are claims about the encoded witness list, so they are only as good as that list. The data sit in one
auditable place and can be extended.
The SBLGNT apparatus. The SBL Greek New Testament ships an openly licensed apparatus that compares its text
with four printed editions: Westcott–Hort, Tregelles, NA28 and Robinson–Pierpont, plus NIV and NA27 where they
differ from NA28. It is ingested from the pinned snapshot as 6,934 variation units. In each unit the SBLGNT lemma is
reading 0, and each edition is assigned the reading it prints. scripts/apparatus_gen.py generates Scripture.Biblical.
Generated.ApparatusJohn, a Layer-2 module that carries all 773 units of John as data. The kernel recomputes each
edition’s agreement with the SBLGNT, the pairwise agreements and the units where no edition prints the SBLGNT
reading, all by decide. pericope_unit ties the unit that records the Pericope Adulterae as a Robinson–Pierpont addition
to the witness-level model above. Two caveats come from the upstream data. NIV and NA27 are cited only where they
leave NA28, so an uncited one is read as agreeing with NA28. The pinned repository does not state that rule, but the
SBLGNT introduction does, as reproduced by ebible.org and in Logos’s notes on the NA28 update of the apparatus; the
data agree with it. And SBLGNT prints John 7:53–8:11 in double brackets in its text while the apparatus still records it
as a Robinson–Pierpont addition. The NT-wide figures are in Statistics and visualizations.
24

## Page 26

6
Executable law and ritual (Layer 3)
6.1
Horn-clause legal chapters collapse to finite automata
Suppose a closed legal chapter is a finite set of propositional Horn clauses over n atomic facts. Scripture.Core.Logic.
Horn proves four properties of such a chapter, each for every theory, not only for examples.
Theorem 15 (Horn chapters). Let 𝐻be a finite Horn theory over 𝑛atoms and cl𝐻its forward-chaining closure. Then:
(i) bounded chaining: a fixpoint is reached within 𝑛rounds (close_closed); (ii) closure operator: 𝑋⊆cl𝐻(𝑋) and cl𝐻(𝑋)
lies below every closed superset of 𝑋(close_extensive, close_least); (iii) order independence: establishing 𝑎and then
𝑏, closing after each step, gives the same state as the reverse order (close_add_comm); (iv) finite-automaton collapse: 𝐻
is a deterministic automaton whose reachable states are closed fact sets (toDFA, toDFA_run_closed), so at most 2𝑛states
matter.
Part (i) counts established facts: a round either changes nothing or adds at least one fact, and at most n facts exist. Part
(iii) says that a verdict depends only on the set of established facts.
Theorem 15 is the formal content of the claim that closed fiqh chapters collapse to finite-state machines under Horn
theories [Abdelwahab, 2026], proved here for all finite Horn theories at once.
6.2
Fiqh: the validity of prayer and elimination of candidate causes
The validity of prayer is a Horn chapter. The four acts of wuḍūʾ named in Q 5:6 (washing the face, washing the arms
to the elbows, wiping the head, washing the feet) yield wuḍūʾ. Wuḍūʾ, the qibla, the entry of the prayer time, covering
of the ʿawra and intention yield validity. Dropping the wiping of the head makes the prayer invalid (invalid_without_
wiping_head). Facts presented in any order are accepted by the derived automaton.
The ritual-purity automaton has three states: ṭāhir, minor impurity and janāba.
Whether ghusl also lifts minor
impurity is a madhhab parameter, and it is load-bearing (ghusl_alone_depends_on_madhhab).
Proposition 11 (Wuḍūʾ never lifts janāba). For every sequence of purity events, after a major nullifier no number
of wuḍūʾ events alone reaches a state that permits prayer (wudu_never_lifts_janaba, by induction on the sequence).
Al-sabr wa al-taqsīm (probing and division) [Hallaq, 1997] enumerates candidate ratios legis and eliminates every
candidate that is not present exactly in the prohibited cases.
Proposition 12 (Probing and division). With the classical case base and the majority view on intoxicating date-wine,
intoxication is the only candidate ʿilla that survives elimination (illa_is_intoxication); with only grape wine and water
on record, grape-origin survives alongside it (underdetermined_with_two_cases).
The inference is only as strong as its case base, and Proposition 12 says so.
6.3
Levitical purity as a guarded state monad with proof-carrying access
LeviticalM is a state monad over a sanctuary state, with transitions for:
• carcass contact, unclean until evening (Lev 11:24);
• childbirth, 7 and 40 days for a son and 14 and 80 for a daughter (Lev 12);
• corpse contact, with sprinklings on the third and seventh days (Num 19);
• exclusion from the camp (Num 12:14).
Access is guarded by proof arguments. Entering the holy of holies requires proofs of purity, of the high-priestly role
and that the date is the tenth of the seventh month (Lev 16), so an unauthorized entry is an ill-typed term. Incense fire
must come from the altar.
Proposition 13 (Strange fire is untypable). No term of the incense-offering type has a fire source other than the
altar, so Nadab and Abihu’s “strange fire” (Lev 10:1) is unrepresentable (strange_fire_untypable).
The following regressions are checked by decide:
• Miriam is outside the camp on day 6 and readmissible on day 7;
• a carcass defiles until evening;
• without the third-day sprinkling there is no cleanness on the seventh day (Num 19:12);
• the bar for a daughter is twice that for a son.
25

## Page 27

6.4
Talmudic argumentation: odd loops, time stamps and CF2
Dung’s abstract argumentation frameworks [Dung, 1995] are encoded over Fin n, with Boolean checkers proved sound
and complete for stable extensions.
Definition 8 (Stable extension). For an attack relation 𝑅⊆𝐴× 𝐴, a set 𝑆⊆𝐴is stable when no two members of 𝑆
attack each other and every argument outside 𝑆is attacked by a member of 𝑆. 𝑅is rank-certified when some 𝑟∶𝐴→ℕ
makes every attack go from lower to higher rank.
Theorem 16 (Rank-certified frameworks resolve uniquely). Every rank-certified framework has exactly one sta-
ble extension (acyclic_unique_stable), computed by a fuel-indexed labeling whose value is independent of the fuel;
uniqueness is proved by strong induction on rank.
For Talmudic disputes [Abraham et al., 2011, 2014]:
Proposition 14 (Loops and time stamps).
(i) An odd loop (three positions in a cycle) has no stable extension (oddLoop_no_stable); (ii) an even loop (mutual
invalidation) has exactly the two one-sided ones (evenLoop_two_stable); (iii) under hilkheta ke-vatrai (“the law
follows the later authorities”) only attacks by a later authority on an earlier one are kept, so every stamped dispute
is rank-certified by reverse time and, by Theorem 16, has a unique ruling (stamped_unique).
Stable semantics leaves an odd loop with no resolution at all, which misdescribes a sugya that leaves a circular dispute open.
The SCC-recursive semantics CF2 [Baroni et al., 2005] treats odd and even loops alike. On a single strongly connected
component its extensions are the maximal conflict-free sets. Otherwise it recurses component by component, each restricted
to the arguments that the choice made upstream leaves unattacked.
Scripture.Core.Logic.CF2 implements it over
bitmasks with explicit fuel, so the kernel can enumerate:
• the odd loop has exactly three CF2 extensions, one per position, where stable semantics has none (oddLoop_cf2);
• the even loop keeps its two resolutions, and an acyclic chain its single grounded one (evenLoop_cf2, chain_cf2).
Theorem 17 (CF2 census on three arguments). For every one of the 512 attack relations on three arguments,
self-attacks included, the set of CF2 extensions is non-empty and contains every stable extension (census_three, decided
by the kernel).
Rabbinic uncertainty is handled by rules, not probabilities [Gabbay and Koppel, 2011].
Proposition 15 (Rules for doubt). A doubt in a Torah-level matter is resolved stringently: an action is permitted
only if every possible state permits it (deoraita_conservative). A doubt in a rabbinic matter is resolved leniently, and
a Torah-level permission implies the rabbinic one whenever some state is possible (deoraita_implies_derabbanan). In
monetary law, majority never dislodges possession (monetary_ignores_rov).
6.5
Kinyan: modes of acquisition, with the dispute located exactly
Mishnah Kiddushin 1:3–5 lists the acts that transfer ownership. Land and a Canaanite slave pass by money, deed or
possession. Movables pass by pulling. A large animal passes by handing over. For a small animal the text records a
dispute: R. Meir and R. Eliezer require lifting, and the Sages accept pulling. Scripture.Talmudic.Kinyan encodes only
what the text lists, as a decidable acquires : Opinion →Asset →Mode →Bool, and proves one theorem per clause
against the Hebrew and English of the Sefaria export.
Theorem 18 (The dispute is exactly where the text puts it). For all assets 𝑎and modes 𝑚, R. Meir’s and the
Sages’ verdicts differ if and only if 𝑎is a small animal and 𝑚is pulling or lifting (dispute_literal). Under the inclusive
reading of the Sages (“by pulling also”, as in Sefaria’s English) they differ only on pulling (dispute_inclusive).
Proposition 16 (Specificity is non-monotonic). Animals are movables, so the general rule of 1:5 (“only by pulling”)
and the animal rules of 1:4 overlap; the specific rules win, and refining “movable” to “animal” retracts conclusions
(specificity_defeats_general).
Proposition 17 (Agav). Movables pass together with land acquired by money, deed or possession in the same act, never
without land and never the other way round (agav_requires_land); adding items to a deal never undoes an acquisition
(acquiredIn_mono).
26

## Page 28

6.6
Rabbi Ishmael’s middot as inference schemes
Scripture.Talmudic.Middot formalizes five of Rabbi Ishmael’s thirteen hermeneutical rules as inference schemes over
explicit data.
Theorem 19 (Dayyo is exact). Kal va-ḥomer projects a known penalty from a lighter to a weightier case. With the
dayyo restriction (“it suﬀices that the derived be like its source”) the projection is capped, and the cap is exact: for every
weightier case the capped inference returns precisely the source’s penalty (dayyo_exact), whereas without the cap the
derived penalty can exceed it (no_dayyo_exceeds).
Example 1 (Miriam, Num 12:14). A father’s rebuke carries 7 days of exclusion; for the doubled severity of a divine
rebuke the uncapped projection gives 14 days and the capped one 7, which is the Torah’s own verdict (miriam_uncapped,
miriam_dayyo).
Proposition 18 (Gezerah shavah links do not compose). For a fixed shared term, transferring a law between verses
that contain it is a congruence (transfer_congr) that never removes a law (transfer_extends); but “shares some term”
is not transitive across different terms, so two links do not compose into one (sharesSome_not_transitive).
Binyan av is a conservative extension, antitone in the paradigm’s relevant features, and it adds nothing when the paradigm
lacks the law (binyan_extends, binyan_antitone, binyan_needs_paradigm).
Theorem 20 (General and particular). Kelal u-ferat (general then particular) and perat u-khelal (particular then
general) give the same extension if and only if the particular exhausts the general (orders_coincide_iff); in every case
the former is contained in the latter (kelal_le_perat). On the standard examples, Lev 1:2 excludes the wild animal and
Exod 22:9 includes it (lev_1_2, exod_22_9).
6.7
Farāʾiḍ: Qurʾānic inheritance, distributed exactly
Scripture.Islamic.Faraid makes Qurʾānic inheritance executable for the principal heirs: spouses, sons and daughters,
parents, full brothers and sisters, and uterine siblings. Fixed shares follow Q 4:11, 4:12 and 4:176, exclusion (ḥajb) removes
uterine siblings in the presence of children or the father and full siblings in the presence of sons or the father, and the
agnatic residue (ʿaṣaba) passes in order of priority, with a son taking twice a daughter. When the fixed shares exceed
the estate they are reduced proportionally (ʿawl); when they fall short and no residuary remains, the surplus is returned
(radd), to every fixed-share heir in ʿUthmān’s view and to all but the spouse in the majority view, which is a parameter.
Definition 9 (The jurists' base). Every Qurʾānic share denominator divides 24 (quranic_denominators_divide_24),
so every fixed share is an exact numerator over the base (aṣl) of 24; a distribution is a list of numerators over a common
denominator 𝐷.
Theorem 21 (Exact and proportional distribution). For every configuration of the modeled heirs and either radd
opinion: (i) the final numerators sum exactly to the common denominator, so the whole estate is distributed (sum_eq_den);
(ii) under ʿawl every heir’s share 𝑘/𝐷is at most its Qurʾānic 𝑘/24, and all shares are rescaled by one common factor
(awl_never_increases, awl_proportional); (iii) under majority radd the eligible heirs’ shares rise in the ratio of their
Qurʾānic shares while the spouse keeps exactly its own (radd_never_decreases, radd_proportional, radd_spouse_
unchanged); and (iv) whenever sons and daughters inherit together, each son receives exactly twice a daughter (son_
double_daughter).
Example 2 (al-minbariyya). A wife, two daughters and both parents: the fixed shares total 27/24, so the base rises to
27 and the wife’s eighth becomes 3/27, a ninth; the daughters receive 16/27 and each parent 4/27 (minbariyya_awl).
The kernel also reproduces the two ʿumariyyatān, in which the mother takes a third of what remains after the spouse
(umariyyatan), al-mubāhala with its base of 32 (mubahala_awl), and radd with a wife, whose majority-view base is 384
(radd_wife). Grandparents, grandchildren and consanguine siblings are not modeled, so al-akdariyya and the mushtaraka
are out of scope; neither are bequests, debts or impediments.
6.8
Mīmāṃsā deontics: the śyena, bMDL and a decidable sequent calculus
The Veda enjoins the śyena rite on one who desires to harm an enemy, and it also commands na hiṃsyāt sarvā bhūtāni:
harm no living being.
Proposition 19 (SDL cannot hold the śyena). In Standard Deontic Logic with factual detachment, the two commands
are jointly inconsistent on every serial frame (sdl_syena_collapse, a direct consequence of axiom D).
27

## Page 29

Figure 8: Named inheritance cases as share bars: each bar is one case, divided into the heirs’ exact shares of the estate
after ʿawl or radd.
Following the Mīmāṃsā analysis [Ciabattoni et al., 2015, van Berkel et al., 2023], we use preference-based dyadic obligation
[Hansson, 1969].
Definition 10 (Dyadic obligation). On a finite ranked model, 𝑂(𝐴/𝐵) holds when every best 𝐵-world is an 𝐴-world.
On finite ranked models the following hold:
• best worlds exist (best_exists), and D holds for each condition (obl_D);
• the two commands are jointly satisfiable, and there is no obligation of the absurd (syena_consistent);
• the conditioned obligation does not detach (no_factual_detachment);
• the performer’s world violates the standing prohibition (syena_performer_violates), which is the Mīmāṃsā verdict
that the performer incurs fault;
• abstention is a better-not configuration for the rite (syena_better_not; cf. Ciabattoni et al. [2025]).
Specificity separates the śyena from the agnīṣomīya animal sacrifice. A duty (nitya) restricts a general prohibition within
its own domain, but an optional, desire-based rite (kāmya) does not. The kernel checks both verdicts (agnisomiya_no_
violation, syena_violation). This module is a semantic reconstruction in the spirit of the cited calculi, not a port of
them.
bMDL as a deep embedding. Scripture.Vedic.BMDL ports the logic itself.
Definition 11 (Basic Mīmāṃsā deontic logic). bMDL extends S4 with a dyadic operator 𝑂(𝜑/𝜃) and three schemata
drawn from Mīmāṃsā hermeneutics [Ciabattoni et al., 2015]: closure under necessary consequence, the “half-hen” principle
that incompatible acts are not both enjoined under one condition, and substitution of necessarily equivalent conditions:
(□(𝜑→𝜓) ∧𝑂(𝜑/𝜃)) →𝑂(𝜓/𝜃),
(6.1)
□(𝜓→¬𝜑) →¬(𝑂(𝜑/𝜃) ∧𝑂(𝜓/𝜃)),
(6.2)
(□(𝜓↔𝜃) ∧𝑂(𝜑/𝜓)) →𝑂(𝜑/𝜃).
(6.3)
Its models are the paper’s m-frames: an S4 relation with a neighborhood function satisfying five conditions, here over Fin
n.
28

## Page 30

Theorem 22 (bMDL is sound). Every bMDL theorem is valid in every finite m-model (soundness), and the D-form
¬𝑂(⊥/𝜃) is derivable syntactically from the half-hen schema of Definition 11 (deriv_D).
Kernel-checked deciders for the m-frame conditions, for tautologies and for validity in a finite model are each proved
correct.
Proposition 20 (The śyena in bMDL). The set {𝑂(¬harm/⊤), 𝑂(́syena/desire), □(́syena →harm), □desire} is
refuted by a bMDL derivation (syena_conflict); without □desire a two-world m-model satisfies the first three, so bMDL
does not refute them (syena_consistent); and 𝑂(¬harm/⊤) →𝑂(¬harm/desire) is not a theorem (no_strengthening).
The formula set is our encoding of the case.
The sequent calculus GbMDL. Scripture.Vedic.GbMDL adds the paper’s cut-free sequent calculus: the G3 proposi-
tional rules and the rules 4, T, Mon, D1 and D2, with sequents read as sets, so weakening and contraction are admissible.
Every rule, cut included, is sound for finite m-models.
Theorem 23 (Completeness of cut-free GbMDL). A sequent is derivable in cut-free GbMDL if and only if it is valid
in every finite m-model (gderiv_iff_svalid). The proof builds a canonical countermodel whose worlds are the saturated
underivable sequents over the subformulas; its neighborhood function satisfies the five m-frame conditions precisely because
Mon, D1 and D2 do not apply.
Corollary 3 (Cut admissibility, embedding and finite models).
(i) Cut is admissible in GbMDL (cut_admissible), proved semantically rather than by syntactic cut elimination;
(ii) every Hilbert theorem of bMDL has a cut-free derivation (hilbert_embedding); (iii) a non-theorem with 𝑛
subformulas fails in an m-model with at most 4𝑛worlds (fmp).
Theorem 24 (Decidability). A saturation procedure over the finitely many subformula sequents is sound and complete
for cut-free derivability (dec_iff), so derivability in GbMDL and validity in finite m-models are decidable.
The kernel runs the procedure of Theorem 24 on axioms T and 4 and on ¬𝑂(⊥/𝑝).
Inner consistency and the exponential bound. Scripture.Vedic.GbMDLCut completes the proof-theoretic picture
of [Ciabattoni et al., 2015]: bMDL is consistent because no rule derives the absurd from no premises, and every cut-free
derivation compresses to exponential depth.
Theorem 25 (The EXPTIME bound). Every derivable sequent has a cut-free derivation of depth at most 4|univ Γ Δ|+1
(exptime_bound), and every valid formula one of depth at most 4|sub 𝜑| + 1 (valid_bounded_depth); a non-theorem with
𝑛subformulas fails in an m-model with at most 4𝑛worlds, now with the bound explicit (fmp_bounded). The saturation
search space is exactly 4𝑛canonical sequents (allSeq_length).
Proposition 21 (Why full syntactic cut elimination remains open). The G3c-style route — invert every rule,
then permute cuts upward — does not apply to GbMDL as stated: rule 4 is not invertible (four_not_invertible), since
⇒□𝑝, 𝑝→𝑝is derivable while its premise ⇒𝑝is not. The duplication-free variant calculus is constructed (Theorem
26) and its full rank-step case matrix is proved for all ranks (Theorem 27). The remaining link is now characterized
exactly: GbMDLSatStep.satStep_syntactic shows that SatStep — the saturation-preservation of the retained cuts — is
equivalent to cut elimination itself (satStep_zero_iff: even the rank-zero instance is cut elimination), so no cheaper
discharge exists; and the local route is refuted — the retained SDer.merge on a subformula of the principal need not
be saturated (local_sat_preservation_false). The corrected subformula-closure invariant SatCl carries the syntactic
endgame on the saturated fragment (Theorem 28); the input side — transferring saturation to derivations coming through
deriv_iff — is strengthening, refuted (principal_copy_blocks), so gderiv_of_deriv keeps its semantic proof.
Theorem 26 (The saturated variant is derivability-equivalent). The saturated calculus SDer of Scripture.Vedic.
GbMDLSatVariant carries membership-parametric conclusions and explicit tail and subsat premises, so the →L, →R, T and
4 premises are non-cumulative and the two commutation principles the cumulative rank step needs — principal copying
and boxed-context erasure, kernel-refuted there — never arise at the rule level. SDer.sound shows the variant sound for
GbMDL semantics, and deriv_iff gives Der c Γ Δ ↔Nonempty (SDer c Γ Δ): every GbMDL derivation embeds into
the saturated calculus and back. Inside the variant, the obligation principal clashes (smon_mon_clash, smon_d1_clash,
the three D2 configurations) and the 4/T clash (sfour_st_clash) close at cut rank 𝑘+ 1 with retained subformula cuts.
Scripture.Vedic.GbMDLCutElim proves the full rule-pair case matrix — cutElim_all : ∀k, CutElim k, with the →/→
clash reducing to two retained subformula cuts (impImp_reduce) — and Scripture.Vedic.GbMDLSatStep characterizes
the remaining link exactly (Theorem 28).
Theorem 27 (The saturated rank step closes for all ranks). Scripture.Vedic.GbMDLCutElim proves the hetero-
geneous rank step of the saturated variant for every rule pair and every rank: cutElim_all : ∀k, CutElim k. The
29

## Page 31

ax/botL pairs close outright; the →/→principal clash reduces to two retained subformula cuts (impImp_reduce); 4/T
closes through the variant’s clash (sfour_st_clash) — 4/4 is not a principal pair in the non-cumulative calculus; the
five obligation clashes close at the merged boxed context (boxes Γ1 ++ boxes Γ2); every non-principal pair permutes;
and nested cuts commute with a retained cut. The rank-zero base sder_crk_zero mirrors the reified tder_crk_zero.
The endgame is conditional on exactly one syntactic link — SatStep, the NoCopy-preservation of the retained cuts —
which satStep_semantic supplies semantically, so gderiv_of_saturated and gderiv_of_deriv (every derivable GbMDL
sequent has a cut-free derivation) hold unconditionally.
Theorem 28 (The subformula-closure invariant carries the syntactic endgame on the saturated fragment).
GbMDLSatStep first characterizes the remaining link exactly: satStep_syntactic — SatStep at every rank is equivalent
to cut elimination for the saturated fragment (satStep_zero_iff: even the rank-zero instance is cut elimination) — and
refutes the local route: the retained SDer.merge on a subformula of the cut principal need not be saturated (local_
sat_preservation_false, with the refL countermodels), so Sat’s single-formula invariant cannot be preserved.
The
corrected invariant SatCl closes over the whole subformula set of the cut formula: a retained cut is SatCl exactly when
both premises avoid sub a (satCl_merge_iff) — precisely the obligation the parent cut node already carries — every
principal clash’s retained cuts are SatCl-closed, and the induction delivers SatClStep with the syntactic endgame gderiv_
cut_elimination_of_satClStep — no semantic lemma cited (satClStep_of_satStep: no loss against the original link;
satClStep_iff_cutfree). What remains is precise, and the next two blocks carry it: the nested-cut commutations need
a component the parent cannot supply (Theorem 29), and the input side — transferring saturation to derivations coming
from Der true through deriv_iff — is strengthening, kernel-refuted, and decomposes exactly (Theorem 30).
Theorem 29 (The nested cuts close exactly when the sibling carries the inner subformula closure —
and the component must be carried, not derived). GbMDLNestedCut re-derives both nested commutation shapes
(permuteL_sCut, permuteR_sCut) at their canonical merge reducts and characterizes them exactly: the nested reduct
is SatCl iff the sibling premise avoids the whole subformula closure of the inner cut formula (nestedLReduct_satCl_
iff_sibling, nestedRReduct_satCl_iff_sibling) — a component the parent’s sub
a closure supplies whenever the
inner formula lies inside the cut formula (nestedLReduct_satCl_of_mem_sub), and cannot supply otherwise. That the
component is not derivable is kernel-refuted: an explicit configuration at the commutation’s ranks has every premise-side
hypothesis hold while the sibling copies the inner atom into a T-tail and the reduct is not SatCl (nestedL_obligation_
false, nested_canonical_reduct_not_satCl). The two-component invariant SatClS — SatCl together with the premise-
side NoCopyAll component — closes both shapes when the component is carried (nestedLReduct_satClS, nestedRReduct_
satClS), and its step transfers into the endgame with no loss (satClStep_of_satClSStep, gderiv_cut_elimination_of_
satClSStep). The carried version’s limit is kernel-checked: at the c=b position (Γ1 ⊢a :: b :: Δ1) the conclusion-
side component the two-sided inner hypothesis needs is false whenever the inner formula occurs in a premise conclusion
(nested_ctx_obstruction — the cut rule places it there), while the one-sided alternative leaks — the re-fired →R tail
(b :: Δ1) ++ S violates the inner NoCopy (permuteR_sImpR_nested_leak). Closing the c=b position needs a genuinely
different reduction strategy — innermost-first elimination on the cut rank, or a position-sensitive invariant — not the
existing case matrix with an extra conjunct.
Theorem 30 (The input side is exactly single-cut admissibility for cut-free premises). GbMDLInput decomposes
the input side exactly: the unconditional endform for arbitrary Der true derivations — every derivable sequent has a
cut-free derivation — is equivalent to SingleCut, single-cut admissibility for cut-free premises (inputTransfer_iff_
singleCut), by structural recursion on the derivation: every rule re-fires and only the cut constructor is handed to
the admissibility claim.
SingleCut in turn is equivalent to the conjunction of the saturated rank step and the input
closure (singleCut_iff_satClStep_and_inputSat, inputTransfer_iff_satClStep_and_inputSatClDer) — so the whole
question is one statement, not two. Kernel-checked fragments: the direct construction (inputTransfer_of_singleCut),
the rank-zero input transfer (gderiv_of_lowCuts), and the leaf cases of SingleCut close outright (singleCut_rank_zero).
The natural shortcut is refuted: the identity-tail route — keeping the input derivation’s tails verbatim — fails (fullTail_
saturation_false, with the input witnesses), and both tail repairs it would need are strengthening (left_tail_trim_
false, right_tail_trim_false). The composition with the nested invariant is mechanized: the two-component step plus
the input closure yields the cut-free derivation (gderiv_of_satClSStep_and_inputSatClDer), and the exact gap is the
c=b position of Theorem 29 together with the carried input closure.
Theorem 31 (Passive cuts are deleted, essential cuts isolated, and one class eliminated unconditionally).
The attack on both residuals is mechanized in GbMDLCbB and GbMDLInputSat. On the nested side, the merge reducts
close unconditionally under the component-trace discipline — TraceOK, a cut’s components tracking which side re-
supplies them (nestedL_trace_closed, nestedR_trace_closed) — while every commutation is proven component-lossy:
the re-fired rule’s tail is conjured from the other premise’s conclusion context (permuteR_sImpR_tail_leak generalizes
the c=b leak off the witness sub
b; cb_position_dilemma).
The decisive structural move is the passive/essential
dichotomy: a formula is used when it is a rule principal, an axiom witness, or a cut formula (Uses), and if a cut formula
30

## Page 32

is passive in a premise, that premise is erased over the narrowed context — same cut rank, SatCl, and every NoCopy
obligation preserved (erase_left, erase_right) — so the cut is deleted, not commuted (cut_elim_of_notUses_
right, cut_elim_of_notUses_left). The →R splice is a theorem for passive premises (splice_sImpR_of_passive), and
every trim is sound (gderiv_of_trim, satClS_of_trim). What remains of the rank step is the essential cut — the
cut formula used in both premises (cut_passive_or_essential): its principal-clash part is merge-based and component-
transparent (noCopyAll_merge_iff), its deep-use part meets only the right-side conjuring leak. On the input side, the
additive support closure computes what a derivation genuinely demands by structural recursion (coreCtx, coreAt:
same conclusion, shape and cut rank preserved, scrk_coreAt), the invariant is antitone in the tail (noCopy_sT_not_of_
mem — tails cannot be enlarged), and the support-minimal form is refuted as SatCl at the slack witness (coreSat_false),
whose correct witness is obtained by rule relocation (slackRelocated). The relocation operator is generalized with a
termination weight (RelocStep, relocStep_terminates) and a discharge calculus for closed conclusions (Discharge); on
the class BadCutFree of derivations whose every cut conclusion is closed, the chain ends unconditionally — gderiv_
of_badCutFree: syntactic cut elimination with no semantic lemma, no SatClSStep, no input closure (sder_satCl_of_
badCutFree, gderiv_of_satClSStep_and_badCutFree). The exact gap is kernel-checked on both sides: the essential deep-
use shape on the step side, and the open cut on the relocation side — relocation_gap: the tautology cut against itself
admits no discharge although the sequent has a SatCl derivation.
The descent descends and the clashes carry their components. Scripture.Vedic.GbMDLNonRoot closes the step
side’s two named bookkeeping items. The descent into non-root cuts is unconditional: the recursion HasPassiveCut
finds a Uses-passive cut anywhere below the root, and a size induction erases the first such cut and re-fires every ancestor
with its tail verbatim (erase_first_passive — rank non-increasing, SatCl and every NoCopy obligation preserved; the
rebuilt sCut draws its subformula components from the parent cut’s closure at the extended component list). And the five
obligation principal clashes now carry their components: the trace discipline generalizes (noCopyAll_sub_of_traceOK),
and each of the five reducts closes with its rank bound, SatCl and the component in hand (smon_mon_clash_trace,
smon_d1_clash_trace, the three D2 configurations, sfour_st_clash_trace). On the relocation side, Scripture.Vedic.
GbMDLPromote builds the promotion of the four context-carrying children (→R, →L, T, Cut) relative to an explicit weakening
datum CtxLe — premises weakened by SDer.mono, explicit tails verbatim, every obligation transported as an iff — and
then kernel-refutes the unconditional version: the datum at each shell is equivalent to the shell’s principal already
occurring in its conclusion (ctxLe_parentWrap_sImpR and siblings), which every introduction violates (not_ctxLe_sImpR
and siblings), and no promotion can sit above a cut (not_parentWrap_cut). The boundary is now exactly two kernel-
checked shapes: the essential deep-use cut on the step side, and the open cut on the relocation side — openCut_boundary
pins the latter precisely (no Discharge, no ParentWrap, no CtxLe at either instance, while the sequent still has a SatCl
derivation). The two shapes close on their own terms. Scripture.Vedic.GbMDLDeepUse attacks the essential deep-
use cut in the descent’s same-conclusion discipline: at the premise hosting the cut formula in cut position, the first rule
either copies that position into a premise conclusion or does not (UsesRoot/UsesBelow, the dichotomy rectLeft_or_
usesBelow). Every non-copying row deletes the cut outright — the premise is reused verbatim with its explicit tail —
and the copying rows delete exactly under passivity; the full case matrix RectLeft/RectRight covers all nine rules, and
the 4 row closes by deletion without ever needing the contextual inversion (deep_left_sFour). The descent erase_first_
deep erases the first deep cut on a deletable row with rank non-increasing and the full invariant preserved. Three rows
are kernel-obstructed with the exact mechanism named: the merged commutant is built explicitly and proven to lose the
conjured component (deep_left_sImpL_commutation_obstructed and siblings for the left →L/T and right →R) — their
residual is the merged-conclusion rank step. Scripture.Vedic.GbMDLOpenCut closes the open cut on the relocation side:
the class Settled — every cut node either a closed cut (Discharge) or a rebuilt pair whose RelocStep carries a strictly
smaller weight — closes under every rule, carries a measured endgame (cutfree_le_of_settled), and yields derivability
with no semantic lemma (gderiv_of_settled). The variant-level open cut is settled (settled_sderOpenCut): its two-
node rebuild has weight 2 < 10, and the rebuilt clause replaces the node outright — relocation_gap no longer blocks the
class endgame. The exact residual is the structure CutResidual (not closed and no rebuild), with the dichotomy settled_
or_residual. The correction badCutFree_openCut sharpens the record: at the Der level the input closure is a sequent
property and transports (proof irrelevance), so the class must live over the SDer nodes — where the residual is stated. The
frontier closes from below on the deletion class, the right residual is corrected, and the residual is floored.
Scripture.Vedic.GbMDLInnermost takes the deletion route instead of the commuting one — a deletable cut is deleted at
its own conclusion, so nothing is merged and no tail is conjured, and the missing ingredient was accounting, not machinery.
All twenty rows are reproved with all three measures at once — rank at most the maximum of the premises, cut count at
most the sum and strictly below the node (delCut_cutCount_lt), size at most the maximum — with SatClS and every
NoCopy obligation carried (EraseData, the twenty *_sharp rows); an innermost-first strong induction on size then runs the
elimination: from the all-deletable class alone a same-conclusion reduct at every rank (allDel_reduce), the SatClSStep
conclusion without the rank hypothesis (allDel_step), and syntactic cut elimination with no semantic ingredient (gderiv_
of_allDel, also on the passive subclass, gderiv_of_allPassive). The boundary is exact (not_delCut_iff: non-deletable
31

## Page 33

iff both premises root-essential or failing a matrix), and GbMDLNestedCut’s c=b witness — the derivation that refuted the
merge-based recovery — is in the class and is eliminated (gderiv_nested_parent): the residual isolated there is a residual
of the commuting proof of the rank step, not of the cut. Scripture.Vedic.GbMDLImpRSplice kernel-refutes the literal
GbMDLCbB.ImpRSplice (impRSplice_false): a live-use counterexample satisfies every hypothesis with no spliced premise,
the obstruction is characterized generally (not_spliceBody_of_countervaluation — one world satisfying the spliced
left context and falsifying every non-component member of the merged context), and relocation cannot repair the route
because it preserves the sequent. The residual is repaired as ImpRSpliceGen, read off the merged context: suﬀicient for
the →R row (impRRow_of_ImpRSpliceGen), strictly weaker than the literal form, closed in the passive case and at both
leaf classes — its live non-leaf case coincides with the →R row of SatClSStep. Scripture.Vedic.GbMDLCutResidual then
floors the residual: it is a lower bound — every cut-free empty-tailed proof of a residual’s conclusion is at least as heavy as
the cut node (cutResidual_lower_bound), any inhabitant weighs at least the kernel-checked weight floor (cutResidual_
weight_ge_nine) while everything lighter is settled — and it is empty on the light-proof fragment: no residual at any
DerBounded-bound conclusion, a fragment strictly exceeding the closed class (cutResidual_not_derBounded, settled_
of_derBounded).
Figure 9: The GbMDL syntactic cut-elimination frontier at the settled-class round. Left: the deep-use case matrix —
every rule either deletes the cut outright, deletes it exactly under passivity, or is kernel-obstructed with the merged
commutant losing the conjured component. Center: the Settled class at a cut node — a closed cut (a Discharge at the
conclusion) or a rebuilt pair whose RelocStep reaches a settled target of strictly smaller weight, with the open cut settled
through its supplied two-node rebuild. Right: the named residuals — the merged-conclusion rank step, whose literal right
splice is kernel-refuted and whose corrected form is suﬀicient for the row, and the CutResidual complement, floored by
the kernel-checked weight bound and empty on the light-proof fragment; the frontier now the four-shape census, the fold
premises the closed forms, the exact criterion decidable.
The step reduces exactly to the residual, and the weight-nine stripe is empty. Scripture.Vedic.GbMDLFullElim
reduces the rank step to a single obligation: the SatClSStep conclusion for every rank holds iff every non-deletable essential
cut of rank k+1 admits a same-conclusion SatClS reduct of rank at most k (satClSStep_all_iff_residualCut) — an
exact, equivalent reduction, so the syntactic endgame is one residual wide rather than a matrix deep. Within it, every row
32

## Page 34

on which the cut formula’s position is not copied into a premise tail is closed at maximal rank with no class hypothesis
— cutDeletion_of_left_sImpR re-fires the left →R row at the cut’s own conclusion because NoCopy a L leaves no tail
to conjure, with the dual cutDeletion_of_right_sImpL, the box and modal rows, and both contractions closing by
congruence — the deletion-class row carries the endgame of the previous paragraph into the reduction (cutDeletion_of_
delCut), the assembly runs by strong induction on size (satClSStep_of_cutDeletion), and the endforms compose on the
residual (gderiv_cut_elimination_of_residualCut); the unconditional endgame remains the semantic route (gderiv_
cut_elimination_semantic, labeled as such).
Scripture.Vedic.GbMDLCutStripe then empties the weight-nine stripe:
every cut of weight at most nine is settled (settled_of_weight_le_nine — the four unary rows pinned against their
leaf subcases, tails emptied, kept, or shrunk with the NoCopy component transported), the residual floor moves to ten
(cutResidual_weight_ge_ten), and the rung that iterates the argument is proved once, in general form (cutResidual_
weight_ge_of_stripe: if every cut whose premises sum to a given weight bound is settled, every residual exceeds it by
seven — the rung mechanized here is the third, the next is the fourth, blocked exactly where the deep-use obstruction
lives). The weight-ten boundary is attained by the open cut itself (openCut_at_ten), already settled through its rebuild.
The splice route narrows and the stripe ladder gains its fourth rung. Scripture.Vedic.GbMDLResidual reduces
the residual’s →R row to a shared-context splice — SharedSplice: the parent cut’s component, saturation and NoCopy data
at the subformula, with ranks at most k, suﬀice to re-fire the rule at the spliced premise (spliceStep_of_sharedSplice)
— and then kernel-refutes the splice as a uniform suﬀicient condition (not_sharedSplice): at the live-use counterexample
the spliced derivant would be an undecidable atom-to-atom sequent. The instance’s own row conclusion nevertheless
has a cut-free reduct (sharedSpliceCounter_reduct), so the refutation narrows the route without closing the row: what
remains is the root-use case, where the cut formula is the left node’s principal and every explicit tail must avoid it —
a different right context, or a reduct built from the escape formula directly. Scripture.Vedic.GbMDLStripeFour gains
the stripe ladder’s fourth rung on the closable family: a leaf premise makes the cut formula redundant in exactly the
weakening datum the premise’s last rule needs, so the leaf-versus-heavy shapes settle outright and the heavy-versus-leaf
shapes settle with an axiom right premise; every cut whose premises sum to weight four or less is settled or in the named
Obstructed family (settled_or_obstructed_of_premise_sum_le_four), the obstructed members are kernel-inhabited
with a non-closed conclusion (obstructed_openCut, the ⟂-head witnesses), and on the closable family every residual
weighs at least eleven (cutResidual_weight_ge_eleven_of_not_obstructed) — the two-two pair being the open cut,
settled only through its supplied reconstruction.
The bottom heads settle and the root-use row narrows to one rank step. Scripture.Vedic.GbMDLStripeFive
attacks the obstructed family on a device the promotion machinery could never conjure: a weight-at-most-two premise is
a unary rule over a leaf, and a leaf can be rebuilt at a smaller context (refitRight, refitLeft). All three bottom-headed
heavy-versus-leaf shapes are settled by stripping the ⟂the cut injects into the premise tails (stripTail, stripHead) and
re-firing the root at the cut’s own conclusion (settled_of_sCut_botImpL, settled_of_sCut_botT, settled_of_sCut_
botImpR — the botImpR bottom-tail case closes without using the tail’s ⟂); the two-two pair settles whenever the cut
formula is redundant in a conclusion context (settled_of_pairTwoTwo_of_cut_redundant, trimming it from the premise
contexts), and its unconditional deep-dive shape closes outright. The family is consequently shrunk: ObstructedFive is
exactly the two-two pairs whose cut formula is in neither context (obstructedFive_iff), the rung is restated on it (set-
tled_or_obstructedFive_of_premise_sum_le_four), and a residual of weight at most ten now forces its premise weights
to be exactly two and two (cutResidual_weights_at_ten_five) — the heavy-versus-leaf shape is gone from the boundary.
The open cut’s supplied rebuild is kernel-checked to be a genuine cut-free reduct of the same conclusion at the smaller
weight (openCut_reduct_cutfree) — a reconstruction rather than a re-firing.
Scripture.Vedic.GbMDLResidualRoot
then takes the root-use →R row itself — the cut formula the principal of the left →R node, every explicit tail forbidden
to carry it (RootImpRRow, from the exact invariant conjunction rootImpR_invariants) — and closes the whole matrix
around three folds (rootImpRRow_of_folds): the escape reduct when x →y is already in the right context (rowReduct_
of_mem_right, same premise, same tail), the congruence and every other root unconditional, the closed-conclusion case
discharging outright, the fold at the parent’s principal always available — the re-fired premise itself (impRFold_self) —
and the escape reduct at the parent’s own rank with the full tail (escapeReduct_at_succ). What remains is exactly the
one-rank-step fold at an escape principal, the cut-root fold, or a direct reduct; the inhabited implication-free instance
(rootImpR_instance) shows the escape principal may not exist at all, so the row is neither proved nor refuted, with every
uniform route kernel-checked against it (no_congr_drop, escapeReduct_cut).
The escape fold is not a rank problem, the ladder’s rungs stop at weight three, and the residual is pinned.
Scripture.Vedic.GbMDLEscapeFold reframes the escape route: erasure reaches the →R premise transitively and trims
the cut formula out at the row’s own rank (impRFold_of_notUses — the passive shape needs no rank step and no whole-
tail bookkeeping), while the escape construction itself is rank-inadequate by a lower bound (escapeCut_scrk_eq: every
reduct it returns carries the cut’s exact rank), so no descent was ever needed where erasure applies. The exact residual
is named: DeepUseFold — an escape principal whose right premise essentially uses the cut formula — with an inhabited
33

## Page 35

kernel-checked instance where the row’s data holds, the premise uses the cut formula, and both the fold and the row
reduct exist. Scripture.Vedic.GbMDLCutFold closes one of the three routes outright: the right premise an →L at the
cut formula reducts the row at rank k (rowReduct_R_sImpL_root, the two retained subformula cuts composed), and the
cut-root fold is exactly its two premise obligations (cutFold_iff_premises) — new derivations, not transports of the inner
premises, whose route through the cut on a costs exactly the successor rank and whose one named ingredient at that rank
(no-copy of the inner cut formula’s subformulas in the left premise) is kernel-shown independent of the row’s data. The row
now rests exactly on the two parent-shaped folds (rootImpRRow_of_residualFolds). Scripture.Vedic.GbMDLStripeSix
answers the reconstruction route negatively and definitively: the redundant-free family at atom cut formulas is exactly
Settled ∪HardShape (atom_case), and HardShape contains a kernel-checked weight-ten residual (hard_cutResidual) —
so the unconditional rung at weight sum four is false, not merely unclaimed: every stripe ladder beyond the third rung
stops, permanently. Within the hard shape — both premises →R over leaves, the cut formula in the left tail and the
right body, avoiding both contexts — the surviving frontier is the settled/residual split, with the foreign-tail obstruction
kernel-checked (no_cutfree_avoidAllBut_hardΔ: no cut-free reduct of the weight-ten residual avoids all but the cut
formula).
The deep-use fold is valid unconditionally, the cut-root fold closes in two shapes at its own rank, and
the hard-shape split is decided as proper and tail-sensitive. Scripture.Vedic.GbMDLDeepUseFold re-opens the
deep-use residual with the semantic side and finds that the essential use is not the obstruction: the fold’s sequent is valid
unconditionally (sValid_escapeFold — at a world where the cut formula is true the essential premise yields the consequent,
where it is false the other premise yields a tail member; no rank, no deletion hypothesis, no component), validity lifts to
a cut-free saturated derivation at rank zero (sder_cutfree_of_sValid), and the fold closes at the empty component at
every rank (deepUseFold_nil) and at the cut formula in the left context for every component (impRFold_of_mem_left), so
the row reduces exactly to the cut-root obligation and the deep-use residual (rootImpRRow_of_cutFold_deepUseResidual)
— the remaining content is the component discipline NoCopyAll S, kernel-checked strictly stronger than derivability: it
fails at a derivable segment (not_noCopyDerivable_distinguished). Scripture.Vedic.GbMDLCutRoot closes the cut-root
fold at its own rank in two shapes — the inner cut passive in the cut formula (cutFold_of_passive, erasure of the cut
formula from both inner premises) and the inner cut formula equal to the outer one (cutFold_of_inner_eq) — with
the exact dichotomy fold-or-essential-use (cutFold_or_essential), the missing ingredient implied whenever the inner
formula sits in the outer’s subformula closure (cutFold_succ_of_sub), and both fold premises always cut-free derivable
at rank zero (foldPremises_rank_zero). Scripture.Vedic.GbMDLStripeSeven decides the settled/residual split inside
the hard shape: it is proper and tail-sensitive — the exact cut-node criterion (hardShape_settled_iff), every member
settled or residual-shaped (hardShape_settled_or_residual), the two sides meeting at a single conclusion sequent (same_
conclusion_split: the redundant-tail member settles by a weight-three reconstruction, red_settled, while every tail-
minimal member over the canonical shape is a kernel-checked residual, hardShapeMin_cutResidual) — so no shape-level
verdict exists, and the surviving frontier is the disciplined tail-free leaf sequents.
The residual is exactly the input-side target transfer, the essential shape narrows to one closure, and the
hard-shape split becomes decidable. Scripture.Vedic.GbMDLDeepUseTransfer pins the deep-use residual precisely:
it is equivalent to the rank-parameterized target transfer on the inhabited right-implication row shapes (deepUseFol-
dResidual_iff_targetTransfer), the rank-zero transfer at every inhabited shape implies it (deepUseFoldResidual_of_
rankZeroOnInhabited), and the missing converse is exactly the rank drop; the data-free transfer premise is kernel-refuted
at the fold’s own target (not_foldTransferAtAllTargets) — the target is valid and cut-free derivable, yet carries no rank-
zero component-avoiding derivation (not_noCopyDerivable_refutedSegment) — so every residual instance there needs a
positive-cut-rank premise (scrk_pos_of_refutedTarget_instance), and the residual’s remaining content is the input-side
rank-preserving tail discipline, not derivability. Scripture.Vedic.GbMDLCutEssential reduces the cut-root obligation to
exactly its essential restriction (cutFoldObligation_iff_essential — the passive side is already closed with no rank
step), closes the contraction side at the row’s own rank (cutFold_of_mem_left), closes the implication-left-root shape at
rank k under the right-premise tail closure (foldLeft_of_sImpL_root, foldRight_of_sImpL_root) and unconditionally
in that shape when the inner formula sits in the outer’s subformula closure (cutFold_of_both_sImpL_roots_of_mem_sub,
improving the successor-rank result to the row’s own rank), while that closure is independent of the row data — an inhab-
ited instance carries essential use, failing closures, and the fold holding at the row’s rank — and the canonical cut route
is pinned at exactly the successor rank (scrk_cut_route_eq_of_rank_succ).
Scripture.Vedic.GbMDLLeafSeq decides
the hard-shape split structurally: identity completeness on atomic sequents (exists_cutfree_atomic_iff — a cut-free
derivation exists iff a shared atom or a bottom on the left exists), the atomic leaf no-go (no_cutfree_of_atom_tail), and
the tail-alphabet criterion — a member is settled iff an explicit tail carries a principal or one of the two leaf sequents
is initial (settled_iff_tail_or_leaf) — make the split a bounded search, hence decidable (settled_decidable), with
the redundant-tail member settled, the exposed-principal member settled (self_settled), and the tail-minimal member
a residual (hard_cutResidual_leaf); the surviving residuals are exactly the members whose tails carry no principal and
whose leaf sequents are not initial.
34

## Page 36

The rank drop is the cut-elimination step, the essential shape is its two branches, and the criterion is
sharp.
Scripture.Vedic.GbMDLTargetRank pins the last piece of the deep-use residual: the rank drop — a rank-k
component-avoiding derivation of the fold’s target yielding a rank-zero one — follows from the component-carrying cut-
elimination step (targetRankDrop_of_satClSStep), and with the carried input closure it yields the deep-use residual
exactly (deepUseFoldResidual_of_satClSStep_of_inputSatCl); unconditionally it holds when the component is disjoint
from the target’s subformula universe (foldTargetTransfer_drop_of_avoid_univ), at the empty component (foldTar-
getTransfer_drop_nil), and at the bottom and initial leaf targets, while every counterexample must have positive rank
and meet that universe (exists_mem_univ_of_not_foldTargetTransfer_zero) — the known refuted segment lies outside
the fragment but carries no known rank-k transfer, so the general drop is open at exactly the positive-rank transfer frontier.
Scripture.Vedic.GbMDLEssentialRoot reduces the implication-left-root shape’s fold at the row’s rank to exactly its two
branch obligations — tail-disciplined derivations of x :: Γ ⊢y :: c :: Δ and x :: c :: Γ ⊢y :: Δ avoiding the clo-
sures and the component (foldLeft_of_leftBranch, foldRight_of_rightBranch, with the closed converse leftBranch_
of_foldLeft_closed) — and the two branch sequents are a necessary condition of the fold in every root shape (leftTail_
of_cutFold); the row supplies the tail closure on the outer’s subformulas (noCopy_Q_of_mem_sub_a), so the off-universe
closure suﬀices and the closure follows from the inner subformulas sitting inside the outer’s; the root-use census proves a
root use of an implication occurs only at the two implication rules — every other root carries the use strictly below — and
the frontier instance satisfies both branches while failing the old closure. Scripture.Vedic.GbMDLLeafSeq2 extends the
leaf theory exactly one implication layer: identity completeness with the hypothesis-closure relation (exists_cutfree_
frag1_iff), the singleton right implication (exists_cutfree_imp_right_iff), the generalized leaf no-go (no_cutfree_
leaf_imp), and the widened criterion (settled_iff_tail_or_leaf_frag1) — and the criterion is false beyond, by a
kernel-checked counterexample over a self-implicational left context that settles with no principal in a tail and neither leaf
derivable (frag1_left_context_breaks_criterion), so the surviving frontier is a criterion constrained by the composed
reconstructions rather than by the leaf sequents.
The branches decompose, the dual branch is free, and the leaf criterion widens with decidability. Scripture.
Vedic.GbMDLBranchBuild decomposes the two branch obligations exactly: a derivational core — validity of the branch
sequent, cut-free and saturated at rank zero on every inhabited row (leftBranchCore_nil_iff_sValid) — plus the two
tail-closure groups over the inner and outer subformulas (leftBranch_content); six context shapes close the branch
pair and hence the cut-root fold at the row’s rank for every component (cutFold_of_bot_mem, cutFold_of_atom_mem,
cutFold_of_atom_right_mem, cutFold_of_sT_bot_mem, cutFold_of_atom_eq, cutFold_of_selfImp_mem — the last re-
deriving the frontier instance with no use hypothesis), every route through the right premise’s premise costs exactly the
off-universe closure (cutFold_of_q_closure), the rank-zero refutation rejects a branch only in a shape no row inhabits
(not_satClS_distinguished), and the mutual cut of the two branches pays the inner formula’s rank (scrk_cut_branches_
ge). Scripture.Vedic.GbMDLDeepBranch dualizes: the escape branch is the row’s own premise — free, but the uniform
branch-to-fold construction is the cut on the cut formula itself, of rank exactly the successor — while the root-use shapes are
theorems at the row’s own rank (impRFold_of_sImpL_root via the component cuts, impRFold_of_sImpR_root, packaged
as impRFold_of_usesRoot), so the ranked deep-use residual is exactly its strictly-deep part (rankedDeepUseFoldResidual_
iff_rankedStrict) and the row follows from it plus the cut-root obligation (rootImpRRow_of_cutFold_rankedStrict);
unconditionally the residual is a theorem wherever the component avoids the target’s subformula universe (impRFold_
of_avoid_univ), so every failure meets that universe.
Scripture.Vedic.GbMDLLeafSeq3 decides the right leaf exactly
— the disciplined implication leaf closes iff the bottom sits on the left, the cut atom sits in the left context, or the
antecedent sits in the left context and already lies in an explicit tail (exists_cutfree_singleton_imp_disciplined_iff)
— widens the criterion to both principals in the one-implication fragment with a decidable split (settled_iff_tail_or_
leaf_frag2, settled_decidable_frag2), and proves the derivation-level closure criterion for arbitrary contexts in both
directions (settled_iff_disciplined_cutfree), collapsing over atomic left contexts and verified against both the settled
counterexample and the canonical residual.
The strictly-deep surface is inhabited, the Q-free census grows by twelve families, and the criterion gains
its closed form. Scripture.Vedic.GbMDLStrictDeep settles non-vacuity: a kernel-checked instance satisfies the strictly-
deep residual’s whole hypothesis list with a fold-positive witness (sd_strictDeepInhabited, with inst_impRFold and
inst_rowReduct), the root census is complete — a strictly-deep use descends through one of eight non-leaf rule forms,
with cut roots never root-using and boxed roots carrying deep uses with no passivity (deepUse_root_shape, the eight root
iffs) — so no root-level decomposition closes the residual, and the only located refuting edge is the already-refuted transfer
target, where strictly-deep row data would refute the residual while the cut-elimination step plus the carried input closure
refute that inhabitation (rankedStrictDeep_forbids_refuted, not_row_at_refuted_of_satClSStep_of_inputSatCl) —
the residual rests on an exact open dichotomy. Scripture.Vedic.GbMDLQFree extends the Q-free census by twelve shape
families — shared atoms across the branch sequents, implication-with-atomic-consequent in the conclusion, box shapes,
the double implication modulo one avoidance condition, five right-principal families, the atomic inner formula, and the
degenerate shapes with the cut formula equal to a component — composes them into fifteen fold theorems including the
35

## Page 37

mixed passive shapes, proves the branch pair implies the fold with no closure hypothesis (cutFold_of_branchPair_no_
closure), and pins the off-universe closure exactly: determined on the outer’s subformulas, equal to the full inner closure,
suﬀicient, not necessary, and not a function of the row’s shape data (offSub_boundary, offSub_closure_independent —
two rows with identical shape data, one satisfying and one failing). Scripture.Vedic.GbMDLLeafSeq4 supplies the closed
form: a budget-indexed cut-free search with one constructor per root rule and the discipline compiled into the contexts
characterizes exactly the cut-free derivations whose tails lie in the alphabet (cutFree_iff_deriv_le, both directions
including the previously open completeness direction cutFree_complete), the criterion over one-implication contexts
becomes settled iff a tail principal, a leaf test, or the bounded search (settled_iff_tail_or_leaf_or_cutFree), the
settled counterexample satisfies the new disjunct while failing the other three (sq_criterion_only_cutFree), the canonical
residual fails it (hard_cutResidual_leaf_cutFree), and the whole split is decidable (settled_decidable_frag1).
The refuted edge is eliminated, the branch gains its closed form, and the compound stripe closes. Scripture.
Vedic.GbMDLRefutedEdge decides the strictly-deep dichotomy on the non-inhabitation side: no strictly-deep row data sits
at the refuted transfer target (not_strictDeepInhabited_refuted) — in fact no use of the cut formula at all, because the
cut formula’s only possible use is an implication-left node reached along a cut spine whose saturation obligations force its
premise tail into the singleton escape context, and such a premise is unsound in the one-world all-atoms-false frame (not_
uses_row_shape, false_of_sder_esc_left) — so the residual’s only located refuting edge is eliminated (refuted_edge_
eliminated) and the strictly-deep residual survives at that candidate with no known counterexample anywhere, its status
pinned to the cut-elimination step and the carried input closure. Scripture.Vedic.GbMDLBranchGeneral gives the branch
its closed form at every rank: the branch is exactly the rule-by-rule recursion over the forbidden alphabet with canonical
tails and a rank-bounded cut constructor (leftBranch_iff_branchClosed, sound and complete in both directions), the
cut-free transplant is a decidable-per-budget suﬀicient criterion composing to the fold (leftBranch_of_allowedCutFree,
cutFold_of_allowedCutFree), and validity alone is kernel-refuted as suﬀicient — a valid branch sequent whose rank-zero
core holds but whose rank-zero branch does not (validity_not_sufficient). Scripture.Vedic.GbMDLGenShape opens
the compound stripe: every Q-free family is generic in the inner formula, the compound census adds seventeen fresh shapes
with the freshness condition forced by the inner implication’s tail discipline, and the next weight band closes — every cut
with premise-weight sum at most four and a compound inner formula is settled (settled_of_premise_sum_le_four_of_
nonAtom), every residual of weight at most ten has an atom cut formula (cutResidual_atom_of_weight_le_ten), and a
compound-headed residual weighs at least eleven; the frontier instance inhabits the passive box-atom shape where the
off-universe closure fails while the fold holds.
The residual is exactly the frontier cut, the alphabet closure is refuted, and the essential compound shape
is inhabited.
Scripture.Vedic.GbMDLEndgame reduces the cut-elimination step to a named frontier: the step for all
ranks is exactly the frontier cut (satClSStep_all_iff_frontierCut) — the implication and box principal rows are
theorems at every rank and component (cutDeletion_of_principal_impR, cutDeletion_of_principal_box), every root-
pair instance at an implication or a box is one of those two rows (principalPair_reduct), the obligation-monotonicity
row closes under the boxed-context tail discipline (cutDeletion_of_principal_mon), both contraction rows and the whole
deletion class are theorems, and the disjoint-universe fragment is settled unconditionally at every rank (satClSStep_of_
avoid_univ); the exact remaining frontier is the live-use copying rows, the obligation-root pairs, and the deletable cuts
outside the deletion class — rank-uniform, so no unconditional rank band closes it. Scripture.Vedic.GbMDLBranchDecide
refutes the naive alphabet closure for the branch recursion at rank zero by a cut-free branch-shaped instance (not_
alphabet_closure: the branch holds at the forbidden alphabet and fails at the widened one — the forbidden alphabet is
contravariant in the canonical tails), so decidability of the exact criterion requires a finite bound on the cut candidates, not
a wider alphabet; over the settled fragment the exact rank-zero criterion is a shared atom or a bottom on the left, hence
decidable (branchClosed_zero_atom_iff, branchClosed_zero_atom_decidable), and both branch obligations at rank
zero are decidable there. Scripture.Vedic.GbMDLEssCompound decides the essential compound shape’s inhabitation: it is
inhabited with the fold true in both root shapes (mr_instance on the right-root side with the off-universe closure
holding, lr_instance on the left-root side via the branch closed form with the closure failing) — so no uninhabitability
closes the stripe — and a new closed route emerges: the right-root shape closes at rank k by re-firing the outer right-
implication node, under the inner formula in the outer’s subformulas or the off-universe closure (cutFold_of_mem_right_
of_mem_sub, cutFold_of_mem_right_of_offSub); the residual is the left-root shape with no route data plus the deep
essential uses.
The obligation-root pairs close unconditionally, the copying rows resolve to two disciplines, and ev-
ery branch is finitely bounded.
Scripture.Vedic.GbMDLObligationPairs closes all three obligation-root pairs —
obligation-monotonicity over obligation-monotonicity (including the tail-meeting case), over the first discharging rule, and
over the second, in all principal configurations — at every rank and component with no tail hypothesis (obligationRoot-
Pair_reduct): the boxed-context tail discipline was an artifact of the canonical merged construction, not of the rows —
re-merging the premises at their own tails and re-firing the right root at the cut’s own conclusion passes the component
36

## Page 38

from the parent’s no-copy obligation (cutDeletion_of_principal_mon_mon, -mon_d1, -mon_d2), while the discipline itself
is kernel-shown not determined by the row data (tailDiscipline_not_determined); the cut-elimination step for all ranks
is now equivalent to the frontier with the obligation pairs removed (satClSStep_all_iff_frontierMinusObligation).
Scripture.Vedic.GbMDLCopyRows resolves the five live-use copying rows to their exact content: the three re-firing rows
conditional on the residual at their strictly-smaller inner cuts plus the tail avoidance at the commutant (kernel-shown not
implied), the two nested-cut rows conditional on the sibling subformula closure at the grown component — a component
deficit, not a rank step — and all five closed unconditionally on the disjoint-universe fragment; the rows are self-similar
descent steps with no new cut formula. Scripture.Vedic.GbMDLBranchBound bounds the branch recursion: every branch
admits a finite candidate list of cut formulas of rank at most the budget (branchClosed_iff_exists_branchClosedA),
with the exact derivational content — a witness using no cut formula outside the list (branchClosedA_iff_deriv) —
and, on the settled fragments, the bound lands with no candidates at all, both branches at rank zero decidable through
the bounded recursion (branchClosed_zero_atom_decidable, leftBranch_zero_atom_bounded_decidable); the uniform
subformula candidate list is kernel-shown not implied — a cut-ful escape instance whose cut formula leaves the end se-
quent’s universe (not_cutsWithin_alphabet_freshW) — so the remaining step is exactly the frontier-shaped live-use cut
reduction.
The discipline threads the induction, the sibling closure has two supply routes, and the left-root trans-
port fails at the inner tails. Scripture.Vedic.GbMDLStrengthened strengthens the cut-elimination step with the tail
discipline as part of its invariant — hypothesis and conclusion sides both (SatClSStepTail) — and the node-size induc-
tion closes with the five disciplined rows consuming the strengthened hypothesis (cutStepUpTo_all_of_frontierTail);
the component-carrying step for all ranks is exactly the strengthened frontier (satClSStep_all_iff_frontierTail), and
where the invariant breaks is kernel-checked: the component grows by the cut formula’s subformulas while the cut formula
sits at the head of the premise context, so the discipline cannot be pushed through the cut rule (seqAvoid_premise_left_
impossible, seqAvoid_premise_right_impossible), and an inhabited row exhibits the failing discipline (refireRow_
discipline_not_implied). Scripture.Vedic.GbMDLSibling supplies the nested-cut rows’ sibling closure on exactly two
routes — from the row data when the inner cut formula sits in the outer’s subformulas, and under the trace certificate,
where the closure holds because the inner formula is a cut formula (leftCut_sibling_of_mem_sub, leftCut_sibling_
of_trace) — and proves a family lower bound: the canonical nested reduct is saturated iff the sibling closure holds, and
every cut on the inner formula over a merge against the sibling requires it (bCutMerge_satCl_imp_sibling_left), while no
global lower bound exists (both witnesses’ obligations hold by cut-free derivations). Scripture.Vedic.GbMDLEssLeftRoot
decides the left-root transport: it fails at exactly the inner formula’s subformulas outside the outer’s at the right premise’s
premise — no congruence or compression of the premises repairs it — while new erasure and weakening routes compose
(cutFold_of_passive_y, cutFold_of_passive_x, cutFold_of_mem_y) and the implication-left cell is inhabited with the
closure failing and the fold true (rl_instance); the residual is the shape with the inner tails live, no fresh branch principal,
and no erased component.
Every failing row closes passive-side, the branches are the fold premises, and the bounded recursion is
decidable. Scripture.Vedic.GbMDLFailRows supplies a non-commutant reduct: the erased passive premise itself — the
same conclusion, rank, saturation and component preserved, no discipline consumed (rowReduct_of_passive_side) — so
every failing re-firing or nested row closes whenever the other premise is passive (leftImpL_row_of_avoid_or_passive
and its four siblings), the occupied failing row is resolved by the erased bottom-left premise (obs_failing_row_resolved),
and the component-carrying step for all ranks is exactly the fail-rows frontier — the undisciplined rows with both premises
using the cut formula, plus the deletable cuts outside the deletion class (satClSStep_all_iff_frontierFailRows) — a
range inhabited by a true, fold-positive instance (ess_frontierFail_antecedents) where erasure is dead by hypothesis
and any re-cut pays exactly the successor rank. Scripture.Vedic.GbMDLBranchObl settles the branch obligations: they
are exactly the pair of outer-subformula-closed fold premises (branchPair_iff_foldPremises) — a datum that never
mentions the right premise’s premise — and they follow from the row’s own premises without any tail closure whenever a
component is passive or the consequent lies in the shared context (branchPair_of_passive_y, branchPair_of_passive_x,
branchPair_of_mem_y); the direct merge of the two inner premises is structurally impossible (the shared-formula census),
and no inhabited row with a failing branch is known or refuted. Scripture.Vedic.GbMDLBranchTerm proves the bounded
recursion terminates on the set-equality quotient of its state space: the criterion is decidable at every finite candidate list,
alphabet, rank and context pair (branchClosedA_decidable, via the finite canonical fixpoint over the subformula-closed
universe), the list-level context growth is kernel-shown unbounded (state_space_infinite — the left premise re-fires on
a retained self-implication and copies its subformula into the context), and the only remaining step for the exact criterion
is the uniform finite candidate list, not termination.
The deletable class ends, the fold premises are the closed forms, and the uniform candidate list lands.
Scripture.Vedic.GbMDLEssRows closes the deletable half of the fail-rows frontier: rowReduct_of_delCut — DelCut alone
suﬀices, the deletion-class conjuncts redundant — reduces the frontier exactly (frontierEssRows_iff_frontierFailRows),
37

## Page 39

and the exact shape census shows every non-deletable both-essential row is one of four shapes — left live-use re-fire with
the tail discipline failing, left nested with failing sibling, and their right twins (frontierEssRows_iff_censusRows); both
premises root-using the cut formula force an already-closed pair (both_rootUse_imp_pair), any re-cut lands at exactly
the successor rank (recut_rank_succ), and the census instance is inhabited with every named route failing (ess_verdict).
Scripture.Vedic.GbMDLFoldConstr decides the fold’s content: the fold premises are exactly the two closed forms over the
cut formula’s subformulas (cutFold_iff_branchClosed_pair — no derivation quantifier remains), the tail discipline is
equivalent to its restriction to the subformula universe deficit (foldTail_deficit_iff), a new route closes the fold at every
rank when its alphabet avoids the reduct universe (cutFold_of_alphabet_off_univ), the passivity hypothesis is kernel-
shown not removable (no_construct_of_erasure), and the rank axis is closed (foldPremises_at_succ).
Scripture.
Vedic.GbMDLCandList lands the uniform candidate list: every rank-at-most-k formula over the end atoms plus one fresh
atom, with the fresh-atom collapse taming the contravariance that refuted the naive alphabet closure (branchClosedA_
map), so the exact closed form is decidable at every alphabet, rank and context pair (branchClosed_decidable), and the
exact branch obligations of the cut-elimination criterion are decided with no extra hypotheses (leftBranch_decidable,
rightBranch_decidable).
Figure 10: The architecture of GbMDL syntactic cut elimination. Three routes leave the rank-zero strip: the commut-
ing/merge route, closed at rank zero and refuted as a general principal-copy block; the deletion route, which closes the
all-deletable class unconditionally and now supplies the maximal-rank rows of the full reduction; and the relocation route,
whose rebuilt pairs settle the open cut. Two orange strips mark the remaining frontier: the →R rank step — the literal
splice kernel-refuted, the corrected form suﬀicient, the live non-leaf case open — and the residual stripe, now the four-
shape census with the exact criterion decidable.
The multicut route. Scripture.Vedic.GbMDLMulticut records how far the permutation route gets. At rank zero it
closes: for a cut formula that is an atom or ⟂, the cut is eliminated syntactically by structural induction on the left
premise, with every rule that would discard the cut formula re-pointed to the cut’s right context (gderiv_atom_cut,
gderiv_bot_cut, gderiv_rank_zero_cut). The step to rank one is the obstruction: the contextual form of rule 4 that
it needs is refuted in general (four_context_not_invertible), and the box instance of that principle is left open. The
multicut relation itself — cutting many copies of one formula at once — is semantically sound and derives exactly the
38

## Page 40

cut-free sequents (gmulti_iff_gderiv); that is a semantic equivalence, not an elimination procedure.
Why the measure must be reified. A cut-elimination argument needs a measure that sees the shape of a derivation.
No such measure exists on Der: the relation is Prop-valued, so all proofs of a sequent are equal and every postulated f
: Der true Γ Δ →Nat is constant (derivation_measure_is_constant). GbMDLMulticut therefore reifies derivations
as the Type-valued TDer, on which size and the cut rank crk are computable: size strictly decreases along every rule
premise, and crk bounds the maximal cut rank, zero when no cut remains. The measure landscape — the flat Prop
measure beside the reified descent to the rank-zero strip that is closed — is drawn in the cut-rank figure below.
What
blocks the rank step. Scripture.Vedic.GbMDLCutRank proves the cumulative permutative route closed; Scripture.
Vedic.GbMDLSatVariant rebuilds the calculus so the blocked commutations never arise; Scripture.Vedic.GbMDLCutElim
assembles its full rule-pair case matrix (Theorem 27).
Scripture.Vedic.GbMDLSatStep then pins the remaining link
exactly: SatStep is equivalent to cut elimination itself, and the local single-formula invariant is refuted (local_sat_
preservation_false) — so the syntactic endgame runs on the corrected subformula-closure invariant SatCl (Theorem
28). The nested shapes close exactly when the sibling carries the inner subformula closure — a component that must
be carried, not derived, whose c=b position is kernel-checked in both directions (Theorem 29) — and the input side
is exactly single-cut admissibility for cut-free premises, its rank-zero fragment syntactic (Theorem 30). The block that
follows records the attack on both: passive cuts deleted, essential cuts isolated, and one class eliminated unconditionally
(Theorem 31). The pipeline figure below records the route; the cut-obstruction figure records where it stalls.
Prābhākara’s and Kumārila’s logics.
Scripture.Vedic.LPr and Scripture.Vedic.LKu [van Berkel et al., 2023]
formalize the two later Mīmāṃsā deontic logics as deep embeddings over the bMDL core.
Definition 12 (LPr+: Prābhākara's deontic logic). LPr+ extends S5 for a global necessity modality 𝑈with dyadic
obligation 𝑂(𝜑/𝜃) and prohibition 𝐹(𝜑/𝜃), governed by the six schemata AP1–AP6: monotonicity in the consequent
content, the half-hen principles for both operators, congruence in the condition, and a restricted aggregation of compatible
fixed duties. Its models are neighborhood frames ⟨𝑊, 𝑁𝑂, 𝑁𝐹⟩satisfying the five conditions of the paper’s Definition 2.
Theorem 32 (LPr+ is sound).
Every theorem of LPr+ is valid in every LPr+-model (Scripture.Vedic.LPr.
soundness); each axiom is valid on the matching frame conditions (ap1_valid through ap6_valid), and Lemma 1’s formu-
las are derivable (lemma1_1, lemma1_3). The completeness converse is proved too — Scripture.Vedic.LPrCompleteness.
completeness (Valid 𝜑→Deriv 𝜑): validity transports from LPr+ frames to LKu+ frames (valid_embed), the LKu+
canonical model supplies the derivation, and deriv_erase erases it back to an LPr+ derivation, the elective schemata
mapping to LPr+ theorems.
Theorem 33 (LKu+ is sound). Kumārila’s logic LKu+ extends LPr+ with an elective operator 𝐸(𝜑/𝜃) and the axioms
AK7–AK8 (Scripture.Vedic.LKu.soundness); an enjoined elective content is possible (ak8_valid), and the completeness
converse is proved — Scripture.Vedic.LKuCompleteness.completeness assembles Lindenbaum’s lemma, the canonical
model and the truth lemma into Valid 𝜑→Deriv 𝜑.
39

## Page 41

Figure 11: The syntactic-cut-elimination record of GbMDL. Green, left: the kernel-checked territory — the rank-zero
multicuts on both derivation types plus the saturated mirror (sder_crk_zero), the principal clashes of both calculi
(the mon_mon_clash family and smon_mon_clash, smon_d1_clash, smon_d2_clash_of_eq, sfour_st_clash), the satu-
rated route built and derivability-equivalent (deriv_iff, impImp_reduce), and the rank-step case matrix closed for all
ranks (cutElim_all). Red, middle: the two commutation principles the cumulative rank step still needs and the kernel
refutes — principal copying (principal_copy_blocks, tder_strengthening_false) and boxed-context erasure (four_
context_box_not_invertible, box_context_erasure_false) — joined now by the local saturation-preservation route
(local_sat_preservation_false) and by the nested component the parent cannot supply (nestedL_obligation_false).
Dashed, right: the SatStep link — characterized exactly (satStep_syntactic: equivalent to cut elimination) and carried
syntactically by the corrected SatCl invariant on the fragment, with the c=b position of the nested shapes as the kernel-
checked remainder.
Figure 12: The syntactic cut-elimination pipeline of GbMDL: the deep embedding, the reified measures, the saturated
variant with its equivalence, the all-ranks case matrix, and the cut-free endgame — the SatStep link drawn on the state
of the export: characterized and syntactic on the SatCl fragment; passive cuts deleted unconditionally and essential cuts
isolated; and on the closed-cut class the endgame is unconditional, with the essential deep-use shape and the open cut as
the kernel-checked gap.
40

## Page 42

Figure 13: The meta-theory proved for each Mīmāṃsā deontic calculus: bMDL, GbMDL, LPr+ and LKu+ as deep
embeddings over the shared core, against soundness, completeness, cut admissibility and decidability. Filled cells are kernel-
checked theorems; open cells are results recorded but not yet proved. Scripture.Vedic.GbMDLCut adds inner consistency,
an explicit finite-model property and the EXPTIME bound; the 4/4 cut clash reduces kernel-checked (GbMDLCutVariant.
four_four_reduces) and the contextual rule 4 is refuted outright, leaving the obligation-rule cases above rank zero.
41

## Page 43

6.9
The LKu+ completeness path
The open half of Theorem 33 — completeness — is mechanized end to end in Scripture.Vedic.LKuCompleteness (issue
#12 closed), and the three figures below walk the chain. First, Lindenbaum’s lemma: every consistent set extends to a
maximal one. The mechanization avoids Mathlib and Zorn’s lemma altogether: the language is enumerated by an explicitly
constructed surjection from the natural numbers (a Gödel numbering through the identity 2𝑎(2𝑏+ 1), the least-number
principle selecting the 𝑘-th valid code), and the extension decides one formula per round, keeping the consistency invariant
— shown below. The same machinery now carries LPr+: since forgetting the elective structure turns an LKu+ frame into
an LPr+ frame, validity transports toward the stronger logic, and the resulting derivation erases back (Scripture.Vedic.
LPrCompleteness.completeness) — the converse half of Theorem 32 closes as a corollary of the LKu+ chain.
Figure 14: Lindenbaum’s lemma by explicit enumeration: the computed surjection from natural numbers to formulas, and
the two-case extension whose invariant is consistency.
Second, the canonical-frame foundations. The paper’s Definition 5 places eight conditions on a frame’s neighborhood
functions; for the canonical frames built from maximally consistent sets, six of the eight are kernel-checked on the full
world set, plus the kernel of the aggregation condition — the status of each condition is shown below, named by the theorem
that proves it. The one condition never mechanized on the full world set, complF, is proved directly on the generated
submodel (LKuCompleteness.classFrame_complF, by complement exhaustion) — the only form completeness needs. The
inter condition — the one the standard proof could not close — is kernel-checked on the full world set (LKuInter.canonNo_
inter): its dia-witness is derivable from (AP1) and (AP3O), so the condition’s nonemptiness premise is redundant.
Third, the generated submodel. The universal modality is axiomatized as S5, so the accessibility relation is an equivalence
relation — reflexive by T, symmetric by 5, transitive by 4 — and the completeness argument runs on a single equivalence
class of the canonical model rather than on all maximal sets. On the class the relation is universal, which makes the
global-universality semantics agree with class-universal membership, and the class-reflection lemma carries the finite-
support argument through the deduction theorem, necessitation and K-distribution — shown below. The inter condition
holds on the submodel as well (LKuInter.classFrame_inter), by the same derivable-witness mechanism rather than by
a semantic witness: Appendix A of [van Berkel et al., 2023] asserts that all eight conditions hold for the canonical model
but proves only one of them, and its vendored copy (CC BY 4.0) contains no inter proof. All eight conditions are now
kernel-checked on the class (LKuCompleteness.classFrame_LKuFrame), the truth lemma is proved by induction on 𝜑, and
completeness (Valid 𝜑→Deriv 𝜑) closes the chain; nothing is assumed away, and no declaration in the path carries a
42

## Page 44

Figure 15: The eight frame conditions of the canonical construction, with each condition’s kernel-checked theorem on the
full world set and on the generated submodel, where all eight close in LKuCompleteness.
sorry.
43

## Page 45

Figure 16: The canonical model restricted to a URel-class: the world sets, the class machinery, and the completeness
chain, every step of which is kernel-checked — all eight frame conditions, the truth lemma, and completeness close in
LKuCompleteness.
44

## Page 46

7
Non-classical logics and doctrinal kernels (Layer 4)
Layer 4 is permanently fragmentary by design. Every result either states its premises as explicit arguments (structures
of axioms, frame conditions, model parameters) or depends on one of exactly two ledger entries (see Verification and
cognitive security).
7.1
Ontological arguments with every premise in the type
We use a shallow embedding of higher-order modal logic in the style of Benzmüller and Woltzenlogel Paleo [Benzmüller
and Woltzenlogel Paleo, 2013, 2014]:
• propositions are world predicates;
• properties are D →W →Prop over a constant domain;
• positivity is an intensional property of properties;
• the accessibility relation R is an explicit argument of every theorem.
Scott’s axioms form a structure, ScottAxioms R P, taken as a hypothesis, so the premise set Γ is part of every statement
[Sobel, 2004].
Theorem 34 (Scott's argument in KB, with its collapse). For every accessibility relation 𝑅that is symmetric and
every positivity 𝑃satisfying Scott’s axioms: □∃𝑥𝐺(𝑥) holds at every world (scott_T3), and so does 𝑝→□𝑝for every
proposition 𝑝(scott_modal_collapse). The axioms have a model (scott_consistent).
Theorem 35 (Anderson's emendation in KTB). For every reflexive and symmetric 𝑅and every positivity satisfying
Anderson’s axioms, □∃𝑥𝐺(𝑥) holds (anderson_T3); and there is a two-world model of all of them in which some proposition
is true but not necessary (anderson_avoids_collapse).
Table 3: Ontological arguments with explicit frames.
Result
Frame condition
Declaration
Positive properties are possibly
exemplified
none
scott_T1
Godlikeness is an essence of any
Godlike being
none
scott_T2
Necessary existence □∃𝑥𝐺(𝑥)
symmetry (KB)
scott_T3
Modal collapse: 𝑝→□𝑝for every 𝑝
symmetry (KB)
scott_modal_collapse
The axioms have a model
—
scott_consistent
Anderson: necessary existence
reflexive + symmetric (KTB)
anderson_T3
Anderson: a model with contingency
two-world universal frame
anderson_avoids_collapse
The first two KB rows reproduce, in Lean 4, the Isabelle/HOL finding that S5 is not needed [Benzmüller and Woltzenlo-
gel Paleo, 2014], and they agree with Benzmüller [2026]. They also confirm Sobel’s objection: on the same frames Scott’s
premises remove all contingency. Anderson’s emendation [Anderson, 1990] keeps necessary existence on KTB frames. We
construct a two-world model of all his axioms in which a contingent proposition is true but not necessary. That model
is the precise sense in which the emendation “leaves room for free will”.
Scripture.Biblical.Theology.Ontological
restates these results as the doctrinal claims they are usually taken to support, with the premises left visible.
Gödel’s original axioms are inconsistent. Gödel’s 1970 notes define an essence of 𝑥without the conjunct that 𝑥has
it. The empty property is then vacuously an essence of everything (empty_is_original_essence), and necessary existence
of a Godlike being would require something to have the empty property. Benzmüller and Woltzenlogel Paleo found this
inconsistency with the prover LEO-II [Benzmüller and Woltzenlogel Paleo, 2016].
Theorem 36 (Gödel's original axioms are inconsistent).
In every model of higher-order modal logic, on any
accessibility relation whatever, axioms A1, A2, A3 and A5 with Gödel’s original definition of essence yield False at every
world (godel_original_inconsistent). The proof is constructive, uses no axioms at all, and derives the one structural
fact it needs, that no world is a dead end (no_dead_end).
So the argument fails already in K. Scott’s corrected essence never admits the empty property (empty_not_scott_essence),
and his axioms have a model (Theorem 34); Gödel’s original axioms are satisfied only by the model with no worlds.
The 30-theory dataset with its premises made explicit. Benzmüller [2026] renders in Lean 4 the 30 theories of
the AFP entry Notes on Gödel’s Ontological Argument: Gödel’s 1970 axioms, Scott’s and Anderson’s variants, S5, S4 and
45

## Page 47

K bases, possibilist and actualist quantifiers, and the “no evil” corollaries, with 294 theorems. Every premise there is a
Lean axiom, 159 in all, which our Gate 2–3 would reject. scripts/notes_port_check.py ports the dataset mechanically
into Scripture.Biblical.Theology.Notes. A signature constant (worlds, entities, accessibility, positivity) becomes a
class held as a section variable. Each of the 120 premises becomes a Prop class. A theorem takes a premise class as an
instance binder exactly when the original theorem’s #print axioms lists it. The 45 statements the original leaves to a
countermodel or open become type-checked statements without proofs. Proofs are copied verbatim, the kernel accepts all
294 with no axiom beyond Lean’s three, and the authors’ own 399 parse-agreement checks pass against the port. The gain
is that Γ now sits in each theorem’s type, where the gate can read it. The inconsistency of Gödel’s 1970 axioms carries no
frame condition, so it holds in K, which agrees with GodelOriginal. Scott’s necessary existence and modal collapse name
symmetry as their only frame premise. In the S4 variant, ￿∃G →￿∃G needs reflexivity and one axiom. CI regenerates the
port from the vendored sources and requires byte equality.
7.2
Anselm, Aquinas and the kalām: what each premise does
Scripture.Biblical.Theology.Anselm reconstructs Proslogion II in the free logic with definite descriptions of Oppen-
heimer and Zalta [2011], with the semantics of the description stated explicitly: “that than which none greater can be
conceived” denotes only if exactly one thing fits, and an atomic formula with an empty description is false.
Theorem 37 (One premise suﬀices). The premise “if that than which none greater can be conceived does not exist,
then something greater than it is conceivable” alone implies that it exists (exists_from_P2_alone). It does so by forcing
the description to denote (P2_implies_denotes), which already contains the claims that such a thing is conceivable and
that it is unique (P2_implies_P1).
Proposition 22 (The other premises do not carry the conclusion). The premises that such a thing is conceivable
and that it is unique, without the one above, have a one-object model in which the description denotes a non-existent (P1_
P3_without_P2); read de re (“every non-existent such thing has a greater conceivable thing”), the premise above holds
in a model with nothing conceivable and yields neither denotation nor existence (P2_de_re_insufficient). All three
premises together have a model (premises_consistent).
The computationally discovered simplification is therefore a theorem about the description’s semantics, which is where
the argument’s whole weight rests.
Scripture.Biblical.Theology.FirstWay states Aquinas’s First Way over an arbitrary domain, with its premises as
hypotheses.
Theorem 38 (An unmoved mover). If something is moved and the relation “moves” is well-founded, then there is an
unmoved mover at the head of the chain of every moved thing (first_mover_of, first_mover). Read as “causes to begin
to exist”, the same theorem is al-Ghazālī’s kalām argument for an uncaused cause (kalam_first_cause).
Proposition 23 (What each premise of the First Way does).
(i) Well-foundedness already implies that nothing moves itself, so “whatever is moved is moved by another” is a conse-
quence, not an independent premise (regress_gives_other). (ii) The no-regress premise is indispensable: on the
natural numbers with each number moved by its successor, every other premise holds and there is no unmoved
mover (regress_indispensable). (iii) The premises do not give one first mover: a finite well-founded model has
two (not_unique).
The identification “and this everyone understands to be God” thus needs a uniqueness premise that the argument as
stated does not supply.
7.3
Four truth values, a fifth, and the emptiness of emptiness
Definition 13 (First-degree entailment). Belnap–Dunn values are pairs (told true, told false) [Belnap, 1977, Dunn,
1976]. Negation swaps the pair, conjunction and disjunction act componentwise, and 𝑡and 𝑏are designated; Γ ⊧𝜑when
every valuation designating all of Γ designates 𝜑.
Proposition 24 (What FDE gives up). Explosion, excluded middle and disjunctive syllogism fail; modus tollens for the
material conditional fails (countermodel 𝑝= 𝑡, 𝑞= 𝑏); double negation, addition and simplification hold (explosion_fails
and companions). Strong Kleene K3 is the non-glut sub-matrix and LP the non-gap sub-matrix, each closed under all
connectives (k3_submatrix, lp_submatrix).
The fifth value. Priest adds an ineffable value e that is infectious: any compound with an e component takes the value
e [Priest, 2010]. The design brief claimed that this value “maps onto an existing corner”.
46

## Page 48

Theorem 39 (The fifth value changes the logic). The ineffable value 𝑒, like 𝑛, is undesignated (e_like_n_at_
designation), which is also the content of the corresponding theorem in Ariake [2026]. But addition 𝑝⊧𝑝∨𝑞holds
in FDE and fails in FDEe (fifth_value_changes_logic), while FDEe is conservative over FDE on valuations free of 𝑒
(eval5_embeds).
So the brief’s claim holds only at the designation level.
Modal emptiness.
The four corners of the tetralemma (is, is not, both, neither) are exactly the four values
(koti_bijective). Following the modal reading of Madhyamaka rejection of all four corners [Garfield, 1995, Chapman,
2026]:
Definition 14 (Emptiness). A thesis 𝜑is empty at a world when no corner holds of it necessarily:
𝑇(𝜑) ≜¬□(𝑣𝜑=𝑡) ∧¬□(𝑣𝜑=𝑓) ∧¬□(𝑣𝜑=𝑏) ∧¬□(𝑣𝜑=𝑛).
(7.1)
Emptiness is internalized as an object-language operator śūnya, so it can be iterated.
Proposition 25 (The emptiness of emptiness). On a five-world model, emptiness varies across worlds (sunya_varies);
𝑇(𝑇(𝜑)) is satisfiable (sunya_sunya_consistent); and an empty thesis coexists with an undesignated one, so emptiness
does not explode (empty_not_explosive).
Modus tollens fails in object-level FDE, but it holds for reasoning about emptiness, because that reasoning takes place in
Lean’s classical metalanguage (meta_modus_tollens). This is the formal sense in which a modal catuṣkoṭi “keeps modus
tollens”.
7.4
Dependent origination: cessation, conditionality and where linearity is used
Scripture.Buddhist.Paticcasamuppada formalizes the twelve links (nidāna) from ignorance to ageing-and-death and the
specific-conditionality formula of Udāna 1.1–1.3: imasmiṃsati idaṃhoti … imassa nirodhā idaṃnirujjhati, “when this
is, that is … from the cessation of this, that ceases”.
Proposition 26 (The cessation clause is contraposition). For every family of links, the asati clause (“when this is
not, that is not”) is exactly the contrapositive of dependence (“that requires this”) (asati_iff_requires).
Theorem 40 (Cessation propagates forward). If each link requires its condition, the cessation of any link stops every
later link (cessation_forward); in particular, with the cessation of ignorance, ageing-and-death ceases (avijja_nirodha).
On a linear chain, the formula holding on every edge is equivalent to global arising together with global cessation (idap-
paccayata_iff).
Proposition 27 (Where linearity is used). On an arbitrary conditionality graph, cessation propagates along every
path whenever each result requires all of its conditions (requires_reach); it fails as soon as a result can arise from either
of two conditions (disjunctive_branch).
The doctrine’s linear, or conjunctive, reading of paccaya is therefore a premise, and the kernel shows exactly where it is
used.
7.5
Sevenfold predication is not truth-functional
Definition 15 (Bhaṅga). Each standpoint (naya) assigns true, false or non-assertible (avaktavya). The bhaṅga of a
proposition over a non-empty family of standpoints is the set of values it attains [Ganeri, 2002, Priest, 2008, Schang, 2013,
Matilal, 1981].
Proposition 28 (Seven predications). There are exactly 23 −1 = 7 bhaṅgas (seven), and all seven are realized
(bhanga_surjective).
Theorem 41 (Sevenfold predication is not truth-functional). There are two pairs of propositions with the same
component bhaṅgas, both asti-nāsti, whose conjunctions have different bhaṅgas, asti-nāsti and nāsti (not_compositional).
A seven-valued truth table therefore cannot replace the standpoint semantics: compounds must be evaluated standpoint
by standpoint.
Syāt is a possibility operator indexed by standpoints.
It is not “anything goes”: a proposition false
from every standpoint is not “arguably true”, and no standpoint is inconsistent (syat_nontrivial). The textbook pot
argument evaluates three perspectives: the pot’s own substance, place, time and form; another’s; and both together. It
yields the seventh bhaṅga (pot_all_three).
47

## Page 49

7.6
Standpoint-indexed connectives: when the conjuncts’ bhaṅgas suﬀice
Scripture.Jain.Nayavada resolves the non-compositionality of Theorem 41 by moving the connectives from bhaṅgas to
standpoints: negation, conjunction and disjunction act naya by naya.
Definition 16 (Joint pattern). For propositions 𝑝and 𝑞evaluated over a family of standpoints, the joint pattern
is the set of value pairs (𝑝(𝑠), 𝑞(𝑠)) that occur at some standpoint 𝑠; the component bhaṅgas are its two projections
(bhanga_eq_marg1, bhanga_eq_marg2).
Theorem 42 (Compounds are functions of the joint pattern). For every binary connective applied standpoint
by standpoint, the bhaṅga of the compound is a function of the joint pattern (compound_of_joint), and negation is
compositional on bhaṅgas, swapping true and false (neg_compositional). The two-standpoint families of Theorem 41
have equal projections and different joint patterns (projection_forgets).
Theorem 43 (When the conjuncts suﬀice). Over all 49 pairs of component bhaṅgas and all 511 non-empty joint
patterns, the bhaṅga of a conjunction, and likewise of a disjunction, is determined by the components if and only if one
component is single-valued (asti, nāsti or avaktavya) or the pair is {asti-avaktavya, nāsti-avaktavya}: 35 of the 49 pairs
(conj_determined_iff, disj_determined_iff, conj_determined_count). The table holds for every family of standpoints
(determined_sound), and every joint pattern is realized, so it is exact (joint_realize).
An asti conjunct is neutral and a nāsti conjunct absorbing, for every family (conj_asti_left, conj_nasti_left).
7.7
Navya-Nyāya outside Prop, and across a cubical bridge
Lean’s Prop is proof-irrelevant: all proofs of a proposition are definitionally equal, so all identity proofs coincide (uip). For
Navya-Nyāya, how two things are related is part of the content [Ingalls, 1951, Matilal, 1968]. Panday and Ghosh therefore
move to cubical type theory [Panday and Ghosh, 2026, Cohen et al., 2018]. Inside Lean we keep intensional structure in
Type:
Proposition 29 (Prop collapses routes; Type keeps them). All proofs of an equality in Prop coincide (uip), so
Prop-level reachability through different relations cannot be distinguished (prop_routes_collapse), while Type-valued
relational paths through different relations are different objects (routes_distinct).
• Coextension without identity. Cowness (gotva) and possessing a dewlap and the rest (sāsnādimattva) agree on
the whole domain but are different properties (coextension_without_identity).
• Delimited absence. On ground that holds a red pot, “no pot qua pot” is false and “no pot qua blue pot” is
true (delimitor_matters). The relation matters too: the pot is present by contact, not by inherence (relation_
matters).
• Double absence. The absence of an absence holds exactly where its counterpositive holds (double_absence). A
normalization that cancels paired absences preserves truth at every locus (norm_sound).
• Inference. Pervasion plus the reason’s presence in the subject yields the conclusion (anumana_valid).
Proposition 30 (Pervasion). Pervasion is asymmetric, as the red-hot iron ball shows (vyapti_asymmetric); a reason
deviates exactly when pervasion fails (savyabhicara_iff_not_vyapti); and for a universally present property such as
knowability, negative concomitance holds vacuously for every reason, so it cannot establish anything (kevalanvayi_
vyatireka_vacuous).
A cubical bridge. Type blocks the collapse but is not univalent, so an equivalence of two encodings is still not an equality.
The agda/ tree restates the Navya-Nyāya modules in Cubical Agda (Agda 2.8.0 with the cubical library at tag v0.9, every
module under --cubical --safe, no postulates) and proves what Lean cannot state:
• Gaṅgeśa’s definition of pervasion (sādhyābhāvavad-avṛttitvam) and the direct definition are equal types, so the smoke–
fire pervasion carries over by transport (vyapti≡gangesa);
• one inference situation, encoded once over the Lean locus type and once as a two-bit row table, is a single point of
the type of situations, and its pervasion results move across without re-proof (situationPath);
• two layouts of a qualified cognition (qualificand, qualifier, limitor, relation) are one type, and their truth conditions
are one function along that path (cognitionPath, truthPath);
• the mutual-absence frame on pot and cloth is identical with itself in two provably different ways, trivially and by
exchanging the relata, so frames do not form a set while the relata do (¬isSetRelFrame).
The last item is identity of structure without h-set collapse, the point that Lean’s UIP excludes. A separate CI workflow
checks the tree with the pinned binary and library.
48

## Page 50

Porting the signature theorems.
agda/PandayGhosh/ ports the fifteen numbered theorems of Panday and Ghosh
[2026], written from their statements alone (the paper is CC BY-NC-ND). Two hold as stated: compositionality by
transport, and the collapse of depth-two relations under UIP, which CCHM avoids because its universe is not a set. Two
hold under a reading the paper leaves implicit: categorial soundness needs category tags, and coextension without identity
needs an anugama that carries data. Six fail as stated under the closest well-formed reading, and each has a kernel-checked
counterexample and a corrected version:
• coextensive delimitors yield equal relation types (Theorem 6.1);
• double absence of Bool is not Bool, because the interval’s definitional involution acts on paths, not on absence
(Theorem 7.1);
• distinct pratiyogins can have equal absences unless the absence records what is absent (Theorem 7.2);
• “kevalānvayī implies anvaya-vyatirekī” is inhabited whenever the former is empty (Theorem 8.1);
• surjective exhaustion does not make paryāpti unique up to permutation (Theorem 11.1);
• distinction preservation fails for the bare encoding (Theorem 14.4).
The port also shows that the paper’s NoUpādhi condition follows from the pervasion, and that its similarity type is
uninhabitable under univalence. The paper’s soundness, faithfulness and decidability theorems refer to semantics or proof
systems it does not define, so they are not ported. These findings concern the statements as written. They do not touch
the project of reading Navya-Nyāya in cubical type theory, which the corrected versions carry out.
7.8
Dignāga’s wheel of reasons: two valid cells out of nine
Scripture.Buddhist.Hetucakra formalizes Dignāga’s wheel of reasons. A reason is classified by whether it is present in
all, some or none of the similar instances (sapakṣa) and of the dissimilar instances (vipakṣa).
Theorem 44 (The wheel of reasons).
Of the nine cells of the wheel, exactly 2 are valid, 2 contradictory and 5
inconclusive (wheel_counts), and every cell is realized by some finite inference.
A semantics over finite inferences explains the wheel.
Proposition 31 (Valid and contradictory reasons). Over the known loci of a finite inference, a reason is valid exactly
when it co-occurs with the property to be proved somewhere and every locus bearing the reason bears the property, the
anvaya and vyatireka of the triple mark (valid_iff); it is contradictory exactly when it is pervaded by the property’s
absence (contradictory_iff).
The textbook reasons about sound (produced, effort-born, knowable, audible) land in their traditional cells, and on the
loci of the Navya-Nyāya module smoke proves fire while fire does not prove smoke (agrees_with_vyapti), in agreement
with Proposition 30.
7.9
Mohist móu: when parallel inference holds, and when it fails
The Xiǎoqǔ (Mozi 45) contrasts two inferences [Graham, 1978]:
• “a white horse is a horse; riding a white horse is riding a horse” (shì ér rán, valid);
• “a robber is a person … killing a robber is not killing a person” (shì ér bù rán, invalid).
Following Liu et al. [2011] and Sun and Liu [2020], validity tracks the monotonicity of the verb context:
• riding is existential and therefore upward monotone (ride_monotone), so the parallel inference goes through (mou_
valid_upward);
• shā rén (“killing people”), read as the lexicalized, norm-laden category of homicide, is not monotone. Executing a
robber was lawful, so it is not homicide, and the parallel inference fails (robber_case, killLex_not_plain);
• zhōu (comprehensiveness) appears as polarity.
Loving people requires loving all of them and is antitone
(love_antitone), while riding horses requires riding only some.
7.10
The Daxue’s eight steps and the rectification of names
Scripture.Chinese.Daxue takes the logical form of two Confucian chains, whose texts are in the committed daxue and
lunyu shards. The Daxue states its eight steps twice: regressively, whoever would bring peace to the world must first
order the state, and so on down to the investigation of things; progressively, things investigated, then knowledge extended,
and so on up to the world at peace.
49

## Page 51

Figure 17: Dignāga’s nine cells by verdict: presence of the reason in the similar and in the dissimilar instances, each cell
marked valid, contradictory or inconclusive.
Theorem 45 (Both chains are needed). For chains of any length, the regressive form makes every step require the
root, so a root in disorder leaves no branch in order (regressive_reach, root_disorder), and the progressive form makes
the root suﬀice for every branch (progressive_reach). Together they make all steps pairwise equivalent (both_equiv,
daxue_equiv), and neither does alone: a model with only the investigation of things achieved satisfies the regressive chain,
and a model with only the world at peace satisfies the progressive one (regressive_alone, progressive_alone).
Proposition 32 (Lunyu 13.3). The sorites on the rectification of names (“if names are not correct, speech does not
accord …”) is valid by transitivity (sorites) and is exactly the contrapositive of the regressive chain (negChain_iff);
correct names are necessary for the people’s ease but not suﬀicient, by a countermodel (people_at_ease_needs_names,
rectification_not_sufficient).
7.11
The categorical syllogism and the Stoic indemonstrables
The categorical syllogism is the shared logic of scholastic, Avicennan and comparative debate. Scripture.Core.Logic.
Syllogistic settles it by a complete census.
The kernel cannot range over all models, so the module first proves a
small-model property.
Theorem 46 (Eight regions decide the syllogism).
The truth of a categorical proposition about 𝑆, 𝑀and 𝑃
depends only on which of the eight Venn regions are occupied, and every occupancy pattern is realized by a model; hence
a syllogistic form is valid over all finite models if and only if it is valid on all 256 occupancy patterns (validB_iff).
Theorem 47 (The syllogistic census). Of the 256 mood–figure forms, exactly 24 are valid when terms are non-empty
(existential import) and 15 without it (census). The valid ones are exactly the named moods from Barbara to Calemos,
and the 9 that need import, among them Darapti and Felapton, are recovered by name (named_valid, darapti_needs_
import).
Scripture.Stoic.Indemonstrables formalizes Chrysippus’s five indemonstrable argument forms, the base of the Stoic
logic of propositions that Patristic authors inherited.
Theorem 48 (The five indemonstrables). Each of the five indemonstrables is valid for every substitution of formulas
in two-valued semantics (ind1–ind5); the fourth (either 𝑝or 𝑞; 𝑝; therefore not 𝑞) is valid only when “either … or” is
50

## Page 52

Figure 18: The mood–figure forms by validity: each cell is one mood in one figure, marked valid without import, valid
only with existential import, or invalid.
51

## Page 53

read exclusively (fourth_needs_exclusive); and aﬀirming the consequent has a countermodel (affirming_consequent_
invalid).
Theorem 49 (Chrysippus's first thema). If premises Γ, 𝜑entail 𝜓, then Γ and ¬𝜓entail ¬𝜑(first_thema); applied
to the first indemonstrable it yields the second (ind2_from_ind1).
Validity of concrete arguments is decided by enumerating the valuations of their atoms (validB_iff).
7.12
Trinitarian grammar: relations of origin under a quotient
Proposition 33 (Naive identity collapses). If “the Father is God” and “the Son is God” are read as identities, the
Father and the Son are identical, contradicting the distinction of persons (naive_identity_collapse).
Theorem 50 (One God under the quotient). If “is God” maps a person into the quotient of the hypostases by
consubstantiality, then each person is God (each_is_God), there is exactly one God (one_God), and the persons remain
three.
This uses only Lean’s built-in Quot.sound, and it excludes both modalism and Arianism (cf. van Inwagen [1988]).
The filioque is an explicit Boolean parameter.
Proposition 34 (Opposed relations need the filioque). If persons are distinguished only by opposed relations of
origin (ST I q.36 a.2), the eastern model fails to distinguish Son and Spirit and the western model succeeds (opposed_
relations_need_filioque).
Under the weaker premise that differing origin profiles suﬀice, both models succeed (profiles_distinguish). Which
premise to adopt is the theological question. The formalization makes the choice visible; it does not decide it.
7.13
The Mūl Mantar: oneness as a premise, timelessness as invariance
Scripture.Sikh.Mulmantar formalizes the opening of the Japji Sahib, whose text is the first unit of the committed japji
shard. The numeral ￿of ￿is read as exactly one creator. It is a hypothesis of the theorems that use it, never an axiom.
Proposition 35 (Ik is a substantive premise).
The premise that there is exactly one creator has a model
(ik_satisfiable), and it fails both in a model with no creator and in one with two (ik_not_valid); so it is not a logical
truth. Under it, every attribute of the creator holds of whatever is the creator (ik_unique, ik_transfer).
Theorem 51 (Timelessness as invariance). The opening slok, true in the beginning, through the ages, now and
hereafter, is equivalent to truth at every time (slok_iff_always). For any type of times, reading akāl as invariance under
change of time, truth now gives truth always (akal_now_always), and conversely (always_akal).
Proposition 36 (Pauṛī 1: repetition and invariants). If a method preserves an invariant that excludes the goal, no
number of repetitions of it reaches the goal (repetition_never_reaches); “though one think a hundred thousand times”
is the instance (lakh_var).
The nine attributes of the Mūl Mantar are recorded in textual order, three of them privative (mul_mantar_shape); the
traditional outline of the Japji Sahib is recorded but, since the shard addresses lines by page, not checked against it.
7.14
The ledger: one axiom, zero open goals
Axiom 1 (Creation, Gen 1:1).
fiat_creation
:
{F
:
CreationFrame
//
ExNihilo
F}, registered as P-BIB-
CREATION.
Its type is inhabited by an explicit model (exNihilo_satisfiable), so admitting Axiom 1 is consistent relative to Lean’s
foundations. Every theorem that uses it, such as in_the_beginning and creator_uncreated, shows the axiom under
#print axioms. An axiom-free conditional form that takes ExNihilo F as a hypothesis is also provided.
Claim 1 (Eschatology, Rev 22:20). “Surely I come quickly”: the maranatha promise, carried as the explicit premise
argument Promise.witnessed (P-BIB-ESCHATON); come_lord_jesus derives the verse’s response conditionally on it.
The kernel certifies the claim’s logical status rather than faking a derivation: promise_not_forced shows the promise is
not logically forced (an empty time-frame refutes its universality), promise_consistent shows it is satisfiable, and no
declaration depends on sorryAx: the gate fails the build on any sorry anywhere in the library.
52

## Page 54

8
Verification and cognitive security
8.1
Four gates, from layer order to proposal acceptance
Table 4: CI gates. Gates 0, 2 and 3 run inside the kernel build.
Gate
What it enforces
Where it runs
Failure mode
0 — Layer DAG
every module registered;
imports never climb layers
#scripture_dag_gate in
lake build; source mirror
scripts/check_layers.py
build fails
1 — Deterministic ingestion
blob, manifest and Lean
stub regenerate
byte-for-byte; the
pinned-upstream shards
rebuild byte-for-byte and
pass the kernel-proved
checker
scripts/ingest.py
--check, scripts/
corpora.py check,
scripture-lookup verify
CI fails
2 — Zero sorry / axiom in
L0–L3
Lean.collectAxioms ⊆
{propext, Quot.sound,
Classical.choice}
#scripture_axiom_gate in
lake build
build fails
3 — Layer-4 ledger
registered axioms only in
L4; sorryAx nowhere;
PREMISES.md in sync
#scripture_axiom_gate;
scripts/check_layers.py;
scripts/axiom_ledger.py
--check
build or CI fails
4 — Candidate acceptance
a proposed formalization
must elaborate and use no
sorry or unregistered
axiom; in the logged run,
also respect its claimed
layer and quote its sources
exactly
scripts/check_candidate.
py; scripts/gate4_log.py
--check
candidate rejected
The axiom ledger (docs/AXIOM_LEDGER.md) is generated from the kernel rather than written by hand. On this release it
lists 527 Layer-4 entries: 526 authored theorems and the one registered axiom. Structure-field projections and elaborator-
generated lemmas are audited by the gate but omitted from the ledger. The only axiom outside Lean’s foundational three
is fiat_creation, used by the axiom itself and by two theorems; no declaration depends on sorryAx. CI regenerates the
ledger and the formalization map and fails on any difference.
Gate 4 realizes the brief’s autoformalization loop [Jana et al., 2026, Sathish, 2026] with the kernel as the only judge. A
language model, or a person, may propose a Lean rendering of a commentary, a legal derivation or a debate. The gate
elaborates the proposal against the built library and appends #print axioms for every declared theorem.
Definition 17 (Gate 4 acceptance). A candidate with claimed layer ℓis accepted when it elaborates against the built
library, declares at least one theorem, and every declared theorem 𝑑satisfies axioms(𝑑) ⊆ℱ∪𝐴ℓ, where ℱis Lean’s
foundational three and 𝐴ℓthe allowance of layer ℓ(registered premises at Layer 4, nothing below), so sorryAx and every
unregistered axiom are excluded. In the logged runs a candidate must also import only modules of layer at most ℓand
quote each cited passage exactly as it occurs at the cited locus of the pinned corpora.
Four fixtures exercise the gate of Definition 17:
• a correct sandhi derivation (rāma + īśa →rāmeśa) is accepted;
• a hidden sorry is rejected;
• a smuggled premise (“every number is zero”) is rejected;
• an ill-typed proof is rejected.
A logged run. Fixtures show that the gate works; a log shows what it catches in practice.
scripts/gate4_log.py
runs 14 candidate formalizations of debates from the traditions through the gate and writes one record per candidate to
data/gate4/log.jsonl: debate, quoted source, claimed layer, verdict, reasons and the axioms each theorem uses. The
logged run adds two checks to the kernel judgment. Every Scripture.* import must sit at or below the claimed layer,
53

## Page 55

and every quoted passage must occur at the cited locus of the pinned corpora. The accepted six include kal va-ḥomer
with the dayyo restriction (Num 12:14), naskh over a dated ruling list for wine, a Mīmāṃsā specific-over-general case, the
rabbinic fence around the evening Shema in the first mishnah of Berakhot, a catuṣkoṭi instance and a creation claim that
uses the registered premise. The eight rejections each have a different cause, and two of them, a layer climb and a Qurʾān
quotation cited one verse off, pass the kernel and are caught only by the added checks. CI re-runs the log and fails if any
verdict changes. The candidates were written by hand for this log, with their expected verdicts, so that run shows only
that the gate catches the failure modes we built.
Blind model proposals. A second run measures what the gate does with proposals it was not built around. A separate
language-model agent, given only ten debates and read access to the library, wrote one formalization per debate, single-
shot. It did not type-check its work, saw neither the gate’s code nor the hand-written log, and quoted its sources from
memory. No verdict was registered in advance (data/gate4/llm/). The gate accepted 8 and rejected 2. One rejection is
a type error in the John 1:1 proposal. The other is a misquotation caught by the citation check: the opening of Mishnah
Berakhot quoted with bʿrbyn for the corpus’s bʿrbyt. Seven of the quotations from memory match the pinned corpora,
and two cite texts outside them. Acceptance certifies derivability under stated premises at the claimed layer, not that a
formalization is faithful to its debate: whether, say, the polygyny proposal’s two senses of justice are the right reading
remains a question for a reader, now posed in checkable form.
Writing the log exposed a defect in the gate itself. Lean v4.35.0 prints errors as error(lean.<code>):, which the gate’s
text match for error: missed. The non-zero exit code still rejected those files, but the match now accepts both formats,
and a test pins the new one.
8.2
Adversarial hermeneutics, answered structurally
Sacred texts are high-precision attractors for belief, and they are routinely exploited. Each of the brief’s four manipulation
vectors has a structural counterpart in the library:
Table 5: Manipulation vectors and structural defenses.
Vector
Mechanism
Structural defense here
Proof-texting
detach a verse, imply an unsupported
conclusion
Unstated premises cannot pass the
kernel; registered ones appear in
#print axioms and the ledger. A
Gate-4 candidate that smuggles an
axiom is rejected.
Provenance forgery (idrāj,
interpolation)
splice chains, present late text as early
Typed idrāj and taṣḥīf detection;
refuted links refute chains; apparatus
statuses distinguish omission, lacuna,
relocation and marginal addition.
Modal and deontic equivocation
slide from “possible” or “better-not
permitted” to “necessary” or
“obligatory”
Distinct operators with distinct
semantics: □/♢with explicit frames,
dyadic O(A/B) without factual
detachment, betterNot.
Synthetic scripture drift
AI text that hallucinates citations or
alters canonical text
SHA-256 content addressing,
cross-checked in two languages;
byte-identical regeneration; Gate 4.
The citation audit of the brief itself
(see Scope, corrections and future
work).
8.3
An active-inference reading of the gates
In active-inference terms [Friston, 2010, Parr et al., 2022], religious belief updating runs over deep hierarchical generative
models in which scriptural axioms act as high-precision priors. Lean_Scripture separates two quantities that such updating
mixes together:
• which premises Γ an agent holds, and with what precision. This is a commitment, outside the kernel’s competence.
• whether Γ entails 𝜑. This is a matter of deductive coherence, which the kernel checks.
54

## Page 56

Writing the premises into a machine-checked dependency ledger does not tell anyone what to believe.
It makes the
structure of a belief inspectable: which conclusions rest on which commitments, and which inferences are equivocations.
That is the cognitive-security contribution of the project. It is a reading of the architecture, not a theorem proved in it.
55

## Page 57

9
Statistics and visualizations
Every number and figure in this section comes from Lean itself. Two report files run against the built library (they are
not part of lake build):
• Reports/Stats.lean is a metaprogram. For each of the 21,789 audited declarations it records the kind, the axioms
(from Lean.collectAxioms), and sharing-aware sizes of the statement and the proof term. Sharing-aware size counts
each distinct sub-expression once.
• Reports/Export.lean evaluates the definitions the theorems are about: the psalm map, the hexagram operators,
the sandhi rewrite, Dung’s stable semantics and CF2, the bhaṅga function, the FDE evaluator and the Menger
certificates. It also runs the verified OSHB parser over every morphology code of the committed shard.
Two further data sets come from Python and are checked against Lean where Lean can count: the SBLGNT apparatus
statistics (scripts/apparatus_gen.py, whose counts for John the kernel re-derives in the generated module) and the
Gate 4 log (scripts/gate4_log.py).
scripts/stats.py writes the Lean reports to data/stats/, and CI regenerates
them and fails on any drift. scripts/figures.py draws the figures from those files, with a categorical palette checked
for color-vision deficiency and direct labels on every figure. The exported values are compiled evaluations. Wherever a
theorem covers the same fact, the two agree, and the tests check this. For example, every acyclic framework in the census
has exactly one stable extension, as acyclic_unique_stable proves.
9.1
The formalization itself as data: declarations, axioms and proof sizes
Figure 19: Module dependency graph. 175 registered modules in five layers; every import points to the same or a higher
layer, as Gate 0 enforces. Marker area grows with authored theorems.
Declarations. The gate audits 21,789 declarations. Of these, 11,936 are generated by the elaborator (injectivity and equa-
tion lemmas, structural-recursion helpers, structure-field projections), and 9,853 are authored. The authored declarations
are:
• 4,204 theorems;
56

## Page 58

Figure 20: Modules, authored theorems and lines of Lean per layer.
• 4,377 definitions, including derived instances;
• 339 inductive types, structures and classes, with their 932 constructors;
• one axiom (fiat_creation);
• one opaque constant (the eschatological frame).
Axioms. Each authored theorem is classified by its axiom set:
Axiom profile
Theorems
Share
no axioms
507
12.1%
propext only
983
23.4%
propext + Quot.sound
1,816
43.2%
uses Classical.choice
896
21.3%
registered premise (fiat_creation)
2
0.0%
tracked sorry
0
0.0%
The axiom-free share is highest in Layer 0, 35.9% (14 of 39 theorems), and next in Layer 4, 34.0% (179 of 526). Layer
2’s certificate checks are constructive. Layer 4’s premises sit in the theorem types, so many of its arguments are pure
logic over explicit hypotheses; most of its Classical.choice comes from the ported Benzmüller dataset, whose proofs are
classical. Layers 1, 2 and 3 lie between 6.3% and 30.9%. In those layers the foundational axioms enter mostly through
decide, simp and omega, not through any premise.
Figure 21: Axiom profile of authored theorems per layer.
Proof sizes. The median proof term has 148 distinct sub-expressions (interquartile range 69–343, maximum 41,219).
Per-layer medians are 73, 93, 52, 175 and 110.5 for L0 to L4. Statement size and proof size are only moderately associated
(Spearman’s 𝜌= 0.471).
57

## Page 59

The largest proofs are case-exhaustive or canonical-model constructions: parseSeg_toChars (over 53 stems and every
segment type), mem_vowels, rewrite_total, then the truth lemma (truth) and the m-frame property of the canonical
frame (cFrame_mframe) in the GbMDL completeness proof.
In this library, the size of a proof term measures how many cases had to be enumerated, not how deep the reasoning is.
The doctrinal layer does not need larger proofs than the legal layer. What sets it apart is that its premises are explicit.
Figure 22: Proof-term sizes per layer (logarithmic scale), with median and interquartile box.
The ported dataset. The 30 ported theories hold 294 theorems. Their 159 axioms became 33 signature classes, 120
premise classes and 6 non-emptiness binders, and each theorem’s binders match the axioms its original depends on. The
modules that define the embedding carry definitions only, and the test theories carry many theorems with no premise at
all, because they check the embedding itself.
9.2
The domain objects as data: psalms, hexagrams, sandhi, stems, shards, apparatus
and chains
Psalm numbering. Of the 150 Masoretic psalms, 144 align one-to-one with the Septuagint. 11 keep their number and
133 shift down by one. Six are refused: the merges at 9–10 and 114–115, and the splits at 116 and 147.
Nuclear hexagrams. After two nuclear steps, the 64 hexagrams fall into four basins of exactly 16 each. The basins are
the two fixed points, Qian and Kun, and the two members of the Jiji–Weiji 2-cycle. The basin depends only on the inner
lines 3 and 4. The figure draws every hexagram from the exported line patterns.
Sandhi junctions. Across the 144 vowel junctions the five sūtras fire as follows:
• yaṇ(6.1.77): 60;
• ayādi (6.1.78): 48;
• dīrgha (6.1.101): 16;
• guṇa (6.1.87): 12;
• vṛddhi (6.1.88): 8.
The termination weight falls by 1 at 56 junctions and by 2 at 88. It never falls by 0, and that is exactly the content of
local_decrease_table.
Verbal stems. The verified OSHB parser, run over all 3,464 morphology codes of the committed shard, finds 74,101
verbal forms in 42 attested stems: 25 of the 27 Hebrew stems and 17 of the 26 Aramaic ones. The qal alone accounts for
50,430 forms, followed by the hiphil (9,489), piel (6,502) and niphal (4,161). In the Aramaic chapters the peal dominates
(652), followed by the haphel (144). The counts come from the same parser whose round trip is a theorem, so a code the
parser misread would also break parse_print.
Corpus shards. The twenty-three pinned-upstream shards hold 96,267 content addresses for 97,454 source units. The
58

## Page 60

Figure 23: Theorems ported per module of the Benzmüller (2026) dataset, with the number of premise classes that replace
its axioms.
Figure 24: Masoretic to Septuagint psalm numbering under the certified alignment.
59

## Page 61

Figure 25: Second nuclear iterate of every hexagram, by lower and upper trigram.
60

## Page 62

Figure 26: The 144 vowel junctions, colored by the sūtra that fires and labeled with the output.
Figure 27: Verbal stems over the Westminster Leningrad Codex, Hebrew and Aramaic, by the verified parser.
61

## Page 63

difference is repeated text: identical verses share one address, most visibly in the Hebrew Bible, the Qurʾān and the
Ṛgveda, where 113 ṛcs repeat earlier ones.
Figure 28: Pinned-upstream corpus shards: distinct content addresses and repeated texts per shard.
The SBLGNT apparatus. The SBLGNT apparatus records 6,934 variation units, places where at least one of five
printed editions differs from the SBLGNT text. Across them, NA28 prints the SBLGNT reading in 6,377 units (92.0%),
Westcott–Hort in 6,053 (87.3%), Tregelles in 5,705 (82.3%) and Robinson–Pierpont in 975 (14.1%). Robinson–Pierpont,
the Byzantine-text edition, is the lone dissenter in 4,888 units. These are shares of apparatus units, not of the text. The
apparatus cites NIV and NA27 only where they leave NA28, so an uncited NIV or NA27 is read as agreeing with NA28,
as the SBLGNT introduction states. For John, the generated module ApparatusJohn lists all 773 units, and the kernel
re-derives the per-edition counts: NA28 708, Westcott–Hort 665, Tregelles 656, Robinson–Pierpont 121, and NA28 with
Robinson–Pierpont 113.
Corroboration on real chains. Of the 33 kernel-checked certificates on the Muhaddithat isnād data, 5 narrator bundles
have corroboration 1, 11 have 2, 8 have 3, 4 have 4, 1 has 5 and 2 have 6; the two reports carried by two chains each have
corroboration 1. Points below the diagonal are bundles whose chains share narrators, so counting chains overstates the
evidence. Across the narrator bundles, 127 counted chains carry a certified corroboration of 84.
9.3
Exhaustive censuses of the logics
Inference forms. Ten classical inference forms over two atoms are decided in five logics by exhausting the valuations.
The number valid in each logic is:
• CL: 10;
• K3: 8 (it loses excluded middle and non-contradiction);
• LP: 6 (it loses explosion, disjunctive syllogism, and modus ponens and modus tollens for the material conditional);
• FDE: 4 (it loses both groups);
• FDEe: 3 (it also loses addition).
62

## Page 64

Figure 29: Agreement of five editions with the SBLGNT reading, per New Testament book, as a percentage of the book’s
apparatus units.
63

## Page 65

Figure 30: Chains counted against certified corroboration for every kernel-checked certificate on the isnād dataset.
The last line is the consequence-level point of fifth_value_changes_logic.
Argumentation. All 512 attack relations on three arguments were enumerated, self-attacks included. Exactly 25 of
them are rank-certified (acyclic), and every one of those 25 has exactly one stable extension. The other 487 are cyclic. Of
these:
• 282 have no stable extension;
• 171 have one;
• 33 have two;
• 1 has three.
Uniqueness, then, is not typical of disputes in general. It is what time-stamping buys. CF2 changes the picture for cyclic
disputes. No relation lacks a CF2 extension. Of the cyclic ones, 385 have exactly one, 87 have two and 15 have three, and
330 relations have more CF2 than stable extensions. That every stable extension is also a CF2 extension is not read off
the census: census_three proves it for all 512 relations in the kernel.
Sevenfold predication. Over two standpoints there are 81 pairs of three-valued valuations, which fall into 36 classes
of component bhaṅgas. In 7 of those classes the bhaṅga of the conjunction is not determined by the components: two
outcomes occur. not_compositional names one witness; the census shows where the failures concentrate. They occur
only when both components are mixed predications, in 7 of the 9 such classes.
9.4
The gates as data: hand-written and blind proposals
Gate 4. The Gate 4 log runs 14 hand-written candidate formalizations through the gate. Six are accepted, one of them
because it uses only the registered premise fiat_creation at Layer 4. Eight are rejected, each for a different reason: a
hidden sorry, an unregistered axiom, native_decide (which trusts the compiler), a claim that decide refutes, an ill-typed
statement, no theorem to audit, a Layer-1 claim importing a Layer-4 module, and a miscited verse. The last two pass the
kernel and are caught only by the layer and citation checks.
The revision loop. The loop closes the proposer’s side of the protocol: each round’s proposer sees the previous round’s
verdicts before revising. Over 9 rounds it holds 18 candidates; 17 are accepted and 1 revised away, and every accepted
candidate’s anchors are verified against the pinned corpora — the quotes are checked at their loci by the same gate that
checks the kernel side.
64

## Page 66

Figure 31: Validity of ten inference forms in classical logic, K3, LP, FDE and FDE with Priest’s fifth value.
Figure 32: Stable and CF2 extensions of all attack relations on three arguments.
65

## Page 67

Figure 33: Possible bhaṅgas of a conjunction given the bhaṅgas of its conjuncts (two standpoints).
66

## Page 68

67

## Page 69

Blind proposals. The second Gate 4 run, on ten single-shot language-model proposals, accepted 8 and rejected 2, one
for a type error and one for a misquotation.
68

## Page 70

Figure 34: Gate 4 on blind language-model proposals: verdict, claimed layer, tradition and reason for each proposal.
10
Scope, corrections and future work
10.1
What the theorems do not claim
• Truth. No theorem certifies a historical, metaphysical or theological claim. Layer 4 certifies Γ ⊢𝜑for the stated Γ,
and in places the satisfiability of Γ.
• Coverage. Every tradition module is a fragment chosen because it carries structural weight:
– twenty-seven sūtras, not the Aṣṭādhyāyī ;
– one nūn-sākinah rule family, not all of tajwīd;
– two witness-level variation units and the SBLGNT’s own apparatus, not NA28;
– one prayer chapter and one purity automaton, not fiqh.
The engines are generic, so extending a module adds data and instances rather than new logic.
• Data. Theorems about manuscripts and narrators are claims about the encoded witness lists and date tables. They
are only as good as those lists, which sit in one auditable place per module. The isnād fan-out below Yaḥyā b. Saʿīd
is illustrative.
• Trusted base. Besides Lean’s kernel, the trusted base includes the compiler for the @[implemented_by] lookup
(re-checked at run time on the sample), for #guard_msgs evaluations of the SHA-256 test vectors, and for the shard
checker. verify_sound is a kernel theorem about the checker, but running it over megabytes of data is compiled
evaluation. The Agda bridge adds Agda’s own checker, and its correspondence to the Lean definitions is written by
hand, not translated mechanically.
• Navya-Nyāya. Keeping intensional structure in Type blocks proof-irrelevant collapse. The Cubical Agda bridge
supplies univalent transport and a non-propositional identity of frames, but it restates our structures; it does not
port the signature theorems of Panday and Ghosh [2026].
10.2
Corrections the citation audit made to the design brief
The brief behind this project is itself a sacred-text-adjacent artifact, so it got the same provenance treatment as everything
else. We checked all 28 of its citations (docs/CITATION_AUDIT.md; Supplement S02):
• All 28 sources exist. 18 are cited correctly and 10 have an error: a wrong title, year, venue, author list or editor
role, or two sources merged into one.
• Mislabeled citation. The arXiv paper cited for “quantum-contextual Syādvāda” is a Bohr-complementarity paper
that is only inspired by Jain logic. The directly relevant paper is Ghose [2025].
• Wrong attributions. The Mīmāṃsā papers have author lists different from those the brief gives [van Berkel et al.,
69

## Page 71

2023, Ciabattoni et al., 2025]. Schang’s paper is from 2013, not 2022 [Schang, 2013].
• Substantive error. The brief states that Priest’s fifth value “maps onto an existing corner”. That holds at the
designation level only and fails for the consequence relation (see Non-classical logics and doctrinal kernels).
• Rhetorical overreach. The brief speaks of making the premise set “mathematically impossible to hide”. What
the library delivers is narrower and checkable: hiding a premise fails the build or the candidate gate.
10.3
Roadmap status: what is delivered, and what access still blocks
The design brief’s roadmap is worked through, and its two formerly access-blocked items, the LKu/LPr paper and Multi-
IsnadSet, are obtained and formalized. What remains is open by design, not by access.
Table 6: Roadmap status.
Item
Delivered
Not delivered, and why
Corpora
The pinned, lock-verified shards —
OSHB, SBLGNT, the Tanzil Qurʾān,
the Pāli canon, the Mishnah, Vedic
and Purāṇic texts (GRETIL-derived),
the Confucian classics and more; CI
rebuilds them byte for byte;
verify_sound
The Kanseki Repository’s texts state
no license; GRETIL and CText
themselves are unreachable
Calendars and numerals
Easter (Gregorian, Julian, Gauss),
Hillel II’s calendar with month
lengths and liturgical indexing, the
tabular Hijri calendar on one day axis
with scheme comparisons; gematria,
abjad and isopsephy under one law;
Piṅgala’s prosody with saṅkhyā and
adhvan
Observed calendars — no pinned
observational dataset certifies one
Grammar
22 tripādī sūtras including compound
ṇatva, optional rules and the vārttika
making 8.4.45 obligatory;
word-internal sandhi (ṣatva, ṇatva,
dvandva coalescence); all 27 Hebrew
and 26 Aramaic stems, round-tripping
every code of the codex
Rules 8.3.60–63 and accent, pending a
licensed accented pāṭha
Transmission
The exact Menger cut checker; 33
kernel-checked certificates on a real
isnād dataset; the kernel-certified
whole-corpus corroboration;
Multi-IsnadSet per-hadith certificates
(3,586 bundles, 400 kernel-checked);
the SBLGNT apparatus of John, with
its citation rule now sourced
—
70

## Page 72

Item
Delivered
Not delivered, and why
Law
CF2 with an exhaustive census;
kinyan; bMDL as a deep embedding;
GbMDL with soundness,
completeness, semantic cut
admissibility, the finite model
property, decidability, the EXPTIME
bound and rank-zero cut elimination
over a reified type; LPr+ and LKu+
completeness end to end; the
Lellmann–Pattinson variant, its
case matrix closed; the SatStep
link characterized, the endgame
syntactic; the closed-cut class
ends unconditionally (GbMDLCbB,
GbMDLInputSat); the step reduces
exactly to the residual
(GbMDLFullElim); the rungs stop at
weight three; the deep-use fold
valid; the cut-root fold closed
(GbMDLEscapeFold, GbMDLCutFold,
GbMDLDeepUseFold, GbMDLCutRoot);
the residual the target transfer;
the obligation restricted
(GbMDLDeepUseTransfer,
GbMDLCutEssential); the leaf
program decided; the rank drop;
the →L-root fold two obligations;
the branches core plus closures
(GbMDLLeafSeq, GbMDLTargetRank,
GbMDLEssentialRoot,
GbMDLBranchBuild); the
strictly-deep surface inhabited;
twelve Q-free families; the
branch closed-form
(GbMDLStrictDeep, GbMDLQFree,
GbMDLBranchGeneral); all families
c-generic; the essential
compound shape inhabited
(GbMDLGenShape, GbMDLEssCompound);
the obligation pairs closed; the
copying rows two disciplines
(GbMDLObligationPairs,
GbMDLCopyRows); every branch
finitely bounded; the discipline
threads the induction
(GbMDLBranchBound,
GbMDLStrengthened, GbMDLSibling);
the left-root transport fails at
the tails; every failing row closes
passive-side (GbMDLEssLeftRoot,
GbMDLFailRows); the branches the
fold premises; the bounded
recursion decidable
(GbMDLBranchObl, GbMDLBranchTerm);
the deletable class ends and the
frontier the four-shape census;
the fold premises the closed
forms; the uniform list lands the
exact criterion (GbMDLEssRows,
GbMDLFoldConstr, GbMDLCandList)
A uniform reduct at the four census
shapes — the tail disciplines and
sibling closures; the fold’s deficit
discipline is reduced, not decided
71

## Page 73

Item
Delivered
Not delivered, and why
Doctrine
Gödel’s original inconsistency,
axiom-free; the 30-theory dataset of
Benzmüller [2026] with every premise
a hypothesis; the Cubical Agda bridge
and the Panday–Ghosh port;
standpoint-indexed connectives for
compound bhaṅgas; Anselm’s
argument reduced to one premise; the
premises of the First Way and the
kalām separated
The soundness and faithfulness
theorems of Panday and Ghosh [2026],
which refer to undefined semantics
Gate 4
A hand-written log of 14 candidates
and a blind run of 10 language-model
proposals; iterated loops in which the
model sees the gate’s verdicts, with
the trajectory and settling rate
plotted
—
10.4
Availability
The Lean library, the corpus pipeline, the Python orchestration and this paper’s sources are public under the Apache
License 2.0. Third-party texts and data keep their own licenses, recorded in a notice next to each dataset and indexed
in the repository’s NOTICE.md; four GRETIL-derived corpus shards are CC BY-NC-SA 4.0 and therefore non-commercial.
Every release is archived on Zenodo; the concept DOI resolves to the latest release.
Table 7: Where to find this release.
Record
Identifier
Source repository
https://github.com/docxology/Lean_Scripture
Zenodo, every release (concept DOI)
10.5281/zenodo.25168404
Zenodo, this version: paper and source at its tag
10.5281/zenodo.25168405
72

## Page 74

11
Supplement S01 — Premise registry and axiom ledger
The premise registry (docs/PREMISES.md) lists every premise a Layer-4 result rests on. A premise of kind hypothesis is
an explicit argument in the theorem’s type. A premise of kind axiom is a kernel axiom: it needs a satisfiability witness
and appears under #print axioms. The specification admits no sorry, so there is no open-goal kind: the eschatological
claim is carried as a hypothesis whose logical status the kernel certifies.
ID
Kind
Lean name
Containment
P-ONT-SCOTT
hypothesis
ScottAxioms
scott_consistent
P-ONT-ANDERSON
hypothesis
AndersonAxioms
anderson_avoids_collapse
P-FRAME-KB
hypothesis
Symmetric
any symmetric frame
P-FRAME-T
hypothesis
Reflexive
any reflexive frame
P-BIB-EXNIHILO
hypothesis
ExNihilo
exNihilo_satisfiable
P-BIB-CREATION
axiom
fiat_creation
exNihilo_satisfiable:
the axiom’s type is
inhabited
P-BIB-ESCHATON
hypothesis
Promise.witnessed
promise_not_forced (not
derivable) ⋅promise_
consistent (satisfiable)
P-TRIN-HOMOOUSIOS
hypothesis
Consubstantial
built-in Quot.sound only
P-TRIN-FILIOQUE
hypothesis
origin (Boolean
parameter)
both values modeled
P-MIM-PREF
hypothesis
ranking M
explicit three-world model
P-FIQH-MADHHAB
hypothesis
ptrans parameter
both values modeled
P-FIQH-NABIDH
hypothesis
wineCases
underdetermined_with_
two_cases
P-ISNAD-MINAGE
hypothesis
linkVerdict parameter
parameter
P-ISNAD-TAWATUR
hypothesis
grade threshold
parameter
The kernel generates the axiom ledger (docs/AXIOM_LEDGER.md). The release described here lists 527 entries: 526 authored
theorems and the axiom itself. The axioms in use are propext (333 theorems), Quot.sound (289), Classical.choice (224)
and fiat_creation (3: the axiom itself, in_the_beginning and creator_uncreated); no declaration depends on sorryAx.
Most theorems in Layers 0–3 also use only these three foundational axioms, and the gate checks every one of the 21,789
audited declarations.
73

## Page 75

12
Supplement S02 — Citation audit of the design brief
All 28 sources cited by the design brief were checked on 2026-12-01 against arXiv, PubMed/PMC, OpenAlex, publisher
DOIs and public repository pages. All exist, and none is fabricated. 18 were cited correctly (VERIFIED). 10 had an
error of title, year, venue, author list or editor role, or merged two sources (PARTIAL). The bibliography of this paper
uses the corrected forms. The full table, with notes on what each source actually claims, is in docs/CITATION_AUDIT.md.
Source (as cited in the brief)
Status
Correction
Al-Ghasali (2026)
PARTIAL
full title “…via Finite State Automata
and Large Language Models”; author
Abdelwahab [Abdelwahab, 2026]
ProofBridge (2025)
PARTIAL
“…in Lean via Joint Embeddings”; six
authors; ICLR 2026 [Jana et al., 2026]
“ICML 2025” ḥadīth graphs
PARTIAL
MusIML workshop at ICML 2025
[Ghriss, 2025]
IsnadGuard (2026)
PARTIAL
“…in Hadith Transmission Networks”;
ICML 2026; no OpenReview record
found [Aldoboni et al., 2026]
Modal Catuṣkoṭi (2026)
PARTIAL
Chapman, “…Formalizing Emptiness
in Classical Modal Logic” [Chapman,
2026]
arXiv:2505.09333 as “Syādvāda”
PARTIAL
a Bohr paper [Ghose and Patra, 2025];
the Saptabhaṅgī paper is [Ghose,
2025]
Schang (2022)
PARTIAL
2013, IJJS 9(4) [Schang, 2013]
Mīmāṃsā JLLI paper
PARTIAL
van Berkel, Ciabattoni, Freschi,
Gulisano, Olszewski [van Berkel et al.,
2023]
Mīmāṃsā JPL paper
PARTIAL
Ciabattoni, Dik, Freschi [Ciabattoni
et al., 2025]
Studies in Talmudic Logic, loops
PARTIAL
Vol. 5 [Abraham et al., 2011] versus
the EPiC 2014 paper [Abraham et al.,
2014]
Schumann (ed.), Talmudic Logic
PARTIAL
Schumann as author, Vol. 6
[Schumann, 2012]
buddhist-comparative-logic, “34
modules”
VERIFIED (nuance)
34 modules mirror 35 Isabelle theories;
the full tree has 115 [Ariake, 2026]
Benzmüller (2026); Panday & Ghosh;
Pramana; Multi-IsnadSet; Diehl; Sun
& Liu; Zhang & Liu; Liu, Seligman &
van Benthem; TABLEAUX 2015;
Gabbay & Koppel; Priest 2008, 2010;
Ganeri; Oppenheimer & Zalta;
Benzmüller & Woltzenlogel Paleo;
Anderson; CCHM; Bible.lean;
godel-ontological
VERIFIED
—
12.1
Sources the implementation added, and how each was checked
These are not in the specification; the implementation cites them for formalizations added in the third round. They
were checked on 2026-12-01. Direct fetches from crossref, dblp, ijcai.org and Springer were blocked by the proxy, so the
bibliographic data below rests on search-engine listings of the publisher and author pages, except for A1, whose LaTeX
source was read from arXiv.
74

## Page 76

Id
Source
Status
Basis
A1
Ciabattoni, Freschi, Genco
& Lellmann (TABLEAUX
2015), bMDL
VERIFIED
arXiv:1705.03211v1 LaTeX
source: Def. 1 axioms
(1)–(3), Def. 5–6 m-frames,
Thm 1, Cor. 3.
A2
Benzmüller & Woltzenlogel
Paleo (IJCAI 2016),
inconsistency of Gödel’s
original axioms
VERIFIED
IJCAI 2016 proceedings
listing (paper 137,
pp. 936–942, AAAI Press).
A3
Baroni, Giacomin & Guida
(2005), SCC-recursiveness
VERIFIED
Author page and DBLP:
Artificial Intelligence
168(1–2):162–210.
A4
Benzmüller (2026), Lean 4
ancillary files of
arXiv:2609.26806
VERIFIED
Vendored from the arXiv
source (CC BY 4.0); 30
modules, 294 theorems, 159
axioms; the authors’ 399
parse-agreement files pass
against the port.
A5
Panday & Ghosh (2026),
arXiv:2605.12548,
theorem statements
VERIFIED
LaTeX source read in full
(CC BY-NC-ND 4.0:
statements only, no text or
code copied); 15 numbered
theorems.
A6
SBLGNT apparatus
citation rule (NIV and
NA27 cited only where they
differ from NA28)
PARTIAL
Stated in the SBLGNT
introduction as reproduced
by ebible.org and in Logos’s
notes on the NA28 update,
read through search
extracts; the pinned
repository does not include
the introduction; the data
agree.
A7
Muhaddithat Networks
isnād dataset
(github.com/muhaddithat/isnad-
datasets)
VERIFIED
Pinned by commit and
checksum; no license stated,
so only derived ids are
committed.
The later Mīmāṃsā logics LPr and LKu (van Berkel et al., JLLI 2023) are now formalized in Scripture.Vedic.LPr and
Scripture.Vedic.LKu: each is proved sound against its neighborhood semantics, with the derivable formulas of Lemma
1 discharged for LPr, and the completeness half of their main theorem is recorded open rather than assumed.
75

## Page 77

13
References
Elnaserledinellah Mahmoud Abdelwahab. Al-ghasali: A computational framework for simulating Islamic jurisprudential
rulings via finite state automata and large language models. arXiv:2611.17235, 2026.
Michael Abraham, Dov M. Gabbay, and Uri Schild. Resolution of Conflicts and Normative Loops in the Talmud, volume 5
of Studies in Talmudic Logic. College Publications, London, 2011.
Michael Abraham, Dov M. Gabbay, and Uri Schild. The handling of loops in Talmudic logic, with application to odd and
even loops in argumentation. In HOWARD-60: A Festschrift on the Occasion of Howard Barringer’s 60th Birthday,
volume 42 of EPiC Series in Computing, pages 140–164, 2014. doi: 10.29007/gkg6.
G. Aldoboni, M. T. Alam, L. Nassar, and F. Karray. IsnadGuard: Detecting fabricated chains of narration in Hadith
transmission networks. In International Conference on Machine Learning (ICML), 2026. Zenodo DOI 10.5281/zen-
odo.22810978.
C. Anthony Anderson. Some emendations of Gödel’s ontological proof. Faith and Philosophy, 7(3):291–303, 1990. doi:
10.5840/faithphil19907325.
Nimble Ariake. buddhist-comparative-logic: Machine-checked formalizations of Buddhist and comparative Asian logic.
https://github.com/takuya50/buddhist-comparative-logic, 2026. v0.1.0; software DOI 10.5281/zenodo.22851717.
Pietro Baroni, Massimiliano Giacomin, and Giovanni Guida. SCC-recursiveness: a general schema for argumentation
semantics. Artificial Intelligence, 168(1–2):162–210, 2005.
Nuel D. Belnap. A useful four-valued logic. In J. Michael Dunn and George Epstein, editors, Modern Uses of Multiple-
Valued Logic, pages 5–37. Reidel, Dordrecht, 1977.
Christoph Benzmüller.
Gödel’s and Scott’s variants of the ontological argument in Lean 4 and TPTP THF.
arXiv:2609.26806 [cs.LO], 2026. v3, 1 Oct 2026.
Christoph Benzmüller and Bruno Woltzenlogel Paleo. Gödel’s god in Isabelle/HOL. Archive of Formal Proofs, https:
//isa-afp.org/entries/GoedelGod.html, 2013.
Christoph Benzmüller and Bruno Woltzenlogel Paleo. Automating Gödel’s ontological proof of God’s existence with higher-
order automated theorem provers. In ECAI 2014, volume 263 of Frontiers in Artificial Intelligence and Applications,
pages 93–98. IOS Press, 2014. doi: 10.3233/978-1-61499-419-0-93.
Christoph Benzmüller and Bruno Woltzenlogel Paleo. The inconsistency in Gödel’s ontological argument: A success story
for AI in metaphysics. In Proceedings of the Twenty-Fifth International Joint Conference on Artificial Intelligence
(IJCAI 2016), pages 936–942. AAAI Press, 2016.
Jonathan A. C. Brown. Hadith: Muhammad’s Legacy in the Medieval and Modern World. Oneworld, Oxford, 2009.
Chance Chapman. The modal Catuṣkoṭi: Formalizing emptiness in classical modal logic. Comparative Philosophy, 17(2),
2026. doi: 10.55917/2151-6014.1919.
Agata Ciabattoni, Elisa Freschi, Francesco A. Genco, and Björn Lellmann. Mīmāṃsā deontic logic: Proof theory and
applications. In Automated Reasoning with Analytic Tableaux and Related Methods (TABLEAUX 2015), volume 9323
of LNCS, pages 323–338. Springer, 2015. doi: 10.1007/978-3-319-24312-2_22.
Agata Ciabattoni, Josephine Dik, and Elisa Freschi. Mīmāṃsā on ‘better-not’ permissions. Journal of Philosophical Logic,
54(3):651–689, 2025. doi: 10.1007/s10992-025-09798-3.
Cyril Cohen, Thierry Coquand, Simon Huber, and Anders Mörtberg. Cubical type theory: A constructive interpretation
of the univalence axiom. In 21st International Conference on Types for Proofs and Programs (TYPES 2015), volume 69
of LIPIcs, pages 5:1–5:34, 2018. doi: 10.4230/LIPIcs.TYPES.2015.5.
Leonardo de Moura and Sebastian Ullrich.
The Lean 4 theorem prover and programming language.
In Automated
Deduction – CADE 28, volume 12699 of LNCS, pages 625–635. Springer, 2021.
Phan Minh Dung. On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic program-
ming and 𝑛-person games. Artificial Intelligence, 77(2):321–357, 1995. doi: 10.1016/0004-3702(94)00041-X.
J. Michael Dunn. Intuitive semantics for first-degree entailments and ‘coupled trees’. Philosophical Studies, 29(3):149–168,
1976.
76

## Page 78

A. M. Farooqi, R. A. S. Malick, M. S. Shaikh, and A. Akhunzada. Multi-IsnadSet MIS for Sahih Muslim hadith with
chain of narrators, based on multiple ISNAD. Data in Brief, 54:110439, 2024. doi: 10.1016/j.dib.2024.110439.
Karl Friston. The free-energy principle: A unified brain theory? Nature Reviews Neuroscience, 11:127–138, 2010.
Dov M. Gabbay and Moshe Koppel. Uncertainty rules in Talmudic reasoning. History and Philosophy of Logic, 32(1):
63–69, 2011. doi: 10.1080/01445340.2010.506102.
Jonardon Ganeri. Jaina logic and the philosophical basis of pluralism. History and Philosophy of Logic, 23(4):267–281,
2002. doi: 10.1080/0144534021000051505.
Jay L. Garfield. The Fundamental Wisdom of the Middle Way: Nāgārjuna’s Mūlamadhyamakakārikā. Oxford University
Press, New York, 1995.
Partha Ghose. A contextual seven-valued logic (Saptabhaṅgīnaya) for quantum systems. arXiv:2510.01120, 2025.
Partha Ghose and Sudip Patra. Context and complementarity: Formalizing Bohr’s vision through many-valued contextual
logic. arXiv:2505.09333 [quant-ph], 2025.
Ayoub Ghriss. Crowdsourced information authentication: A graph-based model from the science of Hadith. In 4th Muslims
in ML (MusIML) Workshop at ICML 2025, 2025.
A. C. Graham. Later Mohist Logic, Ethics and Science. Chinese University Press, Hong Kong, 1978.
Wael B. Hallaq. A History of Islamic Legal Theories. Cambridge University Press, Cambridge, 1997.
Bengt Hansson. An analysis of some deontic logics. Noûs, 3(4):373–398, 1969.
Daniel H. H. Ingalls. Materials for the Study of Navya-Nyāya Logic, volume 40 of Harvard Oriental Series. Harvard
University Press, Cambridge, MA, 1951.
P. Jana, K. Kale, A. E. Tanriverdi, C. Song, S. Vishwanath, and V. Ganesh. ProofBridge: Auto-formalization of natural
language proofs in Lean via joint embeddings. In International Conference on Learning Representations (ICLR), 2026.
arXiv:2510.15681.
Paul Kiparsky. On the architecture of Pāṇini’s grammar. In Gérard Huet, Amba Kulkarni, and Peter Scharf, editors,
Sanskrit Computational Linguistics, volume 5402 of LNCS, pages 33–94. Springer, 2009.
Fenrong Liu, Jeremy Seligman, and Johan van Benthem. Models of reasoning in ancient China. Studies in Logic, 4(3):
57–81, 2011.
Bimal Krishna Matilal. The Navya-nyāya Doctrine of Negation. Harvard University Press, Cambridge, MA, 1968.
Bimal Krishna Matilal. The Central Philosophy of Jainism (Anekānta-vāda). L. D. Institute of Indology, Ahmedabad,
1981.
Karl Menger. Zur allgemeinen kurventheorie. Fundamenta Mathematicae, 10:96–115, 1927.
Bruce M. Metzger. A Textual Commentary on the Greek New Testament. Deutsche Bibelgesellschaft / United Bible
Societies, Stuttgart, 2 edition, 1994.
Open Scriptures. Open scriptures Hebrew Bible (morphhb): Westminster Leningrad Codex with morphology. https:
//github.com/openscriptures/morphhb.
Paul E. Oppenheimer and Edward N. Zalta. A computationally-discovered simplification of the ontological argument.
Australasian Journal of Philosophy, 89(2):333–349, 2011. doi: 10.1080/00048401003674482.
Mrityunjoy Panday and Sudipta Ghosh. Cubical type theoretic Navya-Nyāya. arXiv:2605.12548 [cs.LO], 2026.
Thomas Parr, Giovanni Pezzulo, and Karl J. Friston. Active Inference: The Free Energy Principle in Mind, Brain, and
Behavior. MIT Press, Cambridge, MA, 2022.
Graham Priest. Jaina logic: A contemporary perspective. History and Philosophy of Logic, 29(3):263–278, 2008. doi:
10.1080/01445340701690233.
Graham Priest. The logic of the Catuṣkoṭi. Comparative Philosophy, 1(2):24–54, 2010. doi: 10.31979/2151-6014(2010).01
0206.
Sharath Sathish.
Pramana:
Fine-tuning large language models for epistemic reasoning through Navya-Nyaya.
arXiv:2604.04937, 2026.
77

## Page 79

Fabien Schang. A one-valued logic for non-one-sidedness. International Journal of Jaina Studies (Online), 9(4):1–25,
2013.
Andrew Schumann. Talmudic Logic, volume 6 of Studies in Talmudic Logic. College Publications, London, 2012.
Jordan Howard Sobel.
Logic and Theism: Arguments for and Against Beliefs in God.
Cambridge University Press,
Cambridge, 2004.
Zhiqiang Sun and Fenrong Liu. The inference pattern Mou in Mohist logic: A monotonicity reasoning view. Roczniki
Filozoficzne, 68(4):257–270, 2020. doi: 10.18290/rf20684-12.
Kees van Berkel, Agata Ciabattoni, Elisa Freschi, Francesca Gulisano, and Maya Olszewski. Deontic paradoxes in Mīmāṃsā
logics: There and back again. Journal of Logic, Language and Information, 32(1):19–62, 2023. doi: 10.1007/s10849-
022-09375-w.
Peter van Inwagen. And yet they are not three Gods but one God. In Thomas V. Morris, editor, Philosophy and the
Christian Faith, pages 241–278. University of Notre Dame Press, Notre Dame, IN, 1988.
78
