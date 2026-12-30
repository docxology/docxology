<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Lean Scripture: A Five-Layer, Axiom-Audited Lean 4 Formalization of Scriptural and Philosophical-Logical Traditions

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25168404-blue)](https://doi.org/10.5281/zenodo.25168404)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026LeanScriptureFiveLayer262.html) · [2026 Review · 04:17:30](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15450s)

## Abstract

> We describe Lean_Scripture, a Lean 4 library that formalizes load-bearing structures of scriptural and philosophical-logical traditions: Biblical (Hebrew, Greek and Latin), Talmudic and Mishnaic, Islamic (Qurʾānic recitation, ḥadīth transmission, fiqh and Qurʾānic inheritance), Vedic (Pāṇinian grammar, Mīmāṃsā and the Upaniṣads), Navya-Nyāya, Buddhist (Pāli, Madhyamaka and Dignāga's logic), Jain, Chinese (Mohist, Yijing and the Confucian classics), Stoic logic as inherited by Patristic authors, Sikh (the Japji Sahib) and Latter-day Saint (the Book of Mormon) scripture, together with one oral-combinatorial corpus (Ifá). The library is organized as a strict five-layer dependency graph:
>
> L0: canon-parametric corpora;
>
> L1: grammars and recitation;
>
> L2: transmission and critical-apparatus graphs;
>
> L3: executable deontic, ritual and legal semantics;
>
> L4: non-classical logics and doctrinal kernels.
>
> The design follows one rule. The kernel certifies derivability (Γ ⊢ φ), never the truth of Γ. So no premise may stay hidden. The whole library compiles with no sorry and no custom axiom outside one registered Layer-4 premise; a claim no derivation can reach enters as an explicit hypothesis, and the kernel certifies its logical status instead. Every result either carries its premises in its type or depends on a premise registered in a public ledger. A metaprogram runs inside lake build and fails the build on any violation. It audited 21,789 declarations across 175 modules for this paper.
>
> The release contains 90,248 lines of Mathlib-free Lean, with 4,204 named theorems and 81 kernel-checked examples. Representative results:
>
> a certified partial bijection between Masoretic and Septuagint psalm numbering, and three liturgical calendars on one day axis: Easter proved a Sunday between 22 March and 25 April for every year, Hillel II's calendar with lo ADU rosh and its fourteen year types, and the tabular Hijri calendar as a certified bijection;
>
> a round-trip theorem for Open Scriptures Hebrew and Aramaic morphology codes, run over every code of the Westminster Leningrad Codex;
>
> termination and normal forms for a rule-ordered fragment of Pāṇinian sandhi, and a tripādī fragment of 22 sūtras with retroflexion, contact assimilation, optional rules and accent; Piṅgala's prastāra as binary counting and Hemacandra's metres as Fibonacci numbers;
>
> one place-value law for Hebrew gematria, the Arabic abjad and Greek isopsephy, with Atbash proved an involution;
>
> a weak Menger duality showing that a shared narrator caps the corroboration of a ḥadīth at one, however many chains are counted, and a verified cut checker that makes such bounds exact, run on a real isnād dataset;
>
> kernel-counted agreement of five printed editions with the SBL Greek New Testament over all 773 apparatus units of John;
>
> order independence and finite-automaton collapse for Horn-clause legal chapters, and exact Qurʾānic inheritance shares with proportional ʿawl and radd;
>
> unique resolution of time-stamped Talmudic disputes, against none for odd loops and two for even loops, and CF2 semantics, which resolves every three-argument dispute;
>
> the modes of acquisition of Mishnah Kiddushin, with its dispute located exactly;
>
> a consistent dyadic model of the Mīmāṃsā śyena controversy where Standard Deontic Logic is inconsistent, and basic Mīmāṃsā deontic logic as a deep embedding, with a sound, complete and decidable cut-free sequent calculus;
>
> Scott's ontological argument in KB with modal collapse, Anderson's emendation, which avoids collapse, an axiom-free proof that Gödel's original axioms are inconsistent, and a port of a 30-theory ontological dataset in which all 159 axioms become explicit hypotheses;
>
> Belnap–Dunn emptiness whose own emptiness is satisfiable, and Dignāga's wheel of reasons decided cell by cell;
>
> a complete census of the categorical syllogism under and without existential import, and Chrysippus's five indemonstrables with his first thema;
>
> Anselm's Proslogion II reduced to a single premise, and the First Way and the kalām argument with each premise's role separated by countermodels;
>
> Rabbi Ishmael's kal va-ḥomer with an exact dayyo cap, gezerah shavah as a congruence that does not compose, and the order-sensitivity of kelal u-ferat;
>
> standpoint-indexed connectives that decide exactly when the conjuncts' bhaṅgas fix a compound's, dependent origination with the conjunctive premise isolated, the Daxue's two chains, and the Mūl Mantar's oneness as a satisfiable but non-logical premise;
>
> a proof that Jain sevenfold predication is not truth-functional;
>
> Navya-Nyāya delimited absence kept outside proof-irrelevant Prop, with a Cubical Agda bridge in which identity of structure is not a proposition, and a port of a published cubical treatment that finds six of its fifteen theorems false as stated;
>
> Mohist móu inference as monotonicity.
>
> Every theorem, axiom profile and proof size is also exported by Lean itself, as are censuses obtained by evaluating the formal definitions. The figures drawn from them show, for example, that all 25 acyclic attack relations on three arguments have exactly one stable extension, while only 171 of the 487 cyclic ones do. Twenty-three corpora are rebuilt byte for byte from pinned upstream snapshots into 96,267 content-addressed units, verified by a checker whose soundness is a kernel theorem. A pure-Lean SHA-256 cross-checks the content addresses produced by the Python ingester. A kernel-anchored gate accepts or rejects proposed formalizations, logged runs over 14 hand-written candidates and 10 blind language-model proposals show what it catches. We also audited the design brief's own 28 citations: all exist, and 10 needed correction. The same audit found that the brief's "fifth value collapses onto an existing corner" holds only at the designation level, and we prove that it fails at the level of consequence.
>
> This record archives release 0.3.0 of docxology/Lean_Scripture (tag v0.3.0, commit 53fbd57): the paper, and the source tree at that tag (the Lean 4 library, the Cubical Agda bridge, the Python orchestration and its tests, the pinned corpus shards and the manuscript sources).
>
> The paper was rendered and validated by the docxology/template pipeline at revision 36aadff5c (Stage 03 render; every Stage 04 validation check passed).
>
> Licensing: the code and the paper are under the Apache License 2.0. Third-party texts and data keep their own terms, listed in NOTICE.md and the NOTICE files beside them; four Sanskrit corpus shards derived from GRETIL are CC BY-NC-SA 4.0 (non-commercial, share-alike), and the vendored papers and datasets are CC BY 4.0, MIT, CC0 or public domain as stated there.

## Keywords

`Lean 4` · `formal verification` · `comparative philosophy of logic` · `textual criticism` · `hadith authentication` · `deontic logic` · `paraconsistent logic` · `Navya-Nyaya` · `cognitive security` · `active inference`

## Methods

- **Five-layer Lean 4 library (canon-parametric corpora, grammars and** — Five-layer Lean 4 library (canon-parametric corpora, grammars and recitation, transmission graphs, executable deontic/ritual/legal semantics, non-classical logics) with one-way dependencies across 175 registered modules.
- **Kernel-side metaprogram run during lake build that enforces** — Kernel-side metaprogram run during lake build that enforces layer order, rejects sorry and custom axioms outside a registered Layer-4 premise ledger, and audits declarations; the paper reports 21,789 declarations audited.
- **Content-addressed corpus pipeline** — Content-addressed corpus pipeline: 23 pinned corpora rebuilt byte-for-byte into 96,267 units, a pure-Lean SHA-256 re-deriving the Python ingester identifiers, and certified versification and calendar alignments.
- **Deep and shallow embeddings of each object logic** — Deep and shallow embeddings of each object logic over explicit models, with domain censuses computed by evaluating the formal definitions and a kernel-anchored gate tested on 14 hand-written and 10 blind language-model candidates.

## Key Findings

- The library compiles with no sorry and no custom axiom outside one registered Layer-4 premise: 90,248 lines of Mathlib-free Lean, 4,204 named theorems and 81 kernel-checked examples across 175 modules.
- Kernel-counted agreement of five printed editions with the SBL Greek New Testament across all 773 apparatus units of John; 23 corpora were rebuilt into 96,267 content-addressed units.
- A weak Menger duality proves a shared narrator caps hadith corroboration at one however many chains are counted, and the cut checker was run on a real isnad dataset.
- Six of a published cubical treatment's fifteen theorems are false as stated; Godel's original ontological axioms are inconsistent, proved without ontological axioms; Anselm's Proslogion II needs only one premise.

## Artifacts

- GitHub repository: [docxology/Lean_Scripture](https://github.com/docxology/Lean_Scripture)
- GitHub release: [v0.3.0](https://github.com/docxology/Lean_Scripture/releases/tag/v0.3.0)
- DOI: [10.5281/zenodo.25168404](https://doi.org/10.5281/zenodo.25168404)
- Artifact DOI: [10.5281/zenodo.25168405](https://doi.org/10.5281/zenodo.25168405)
- Zenodo record: [https://zenodo.org/records/25168404](https://zenodo.org/records/25168404)
- Verified local copy of the current edition: [Lean_Scripture-v0.3.0.pdf](https://docxology.github.io/media/papers/2026_LeanScripture/Lean_Scripture-v0.3.0.pdf)
- Current PDF (Zenodo, version 0.3.0): [Lean_Scripture-v0.3.0.pdf](https://zenodo.org/api/records/25168405/files/Lean_Scripture-v0.3.0.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 9a78768641a66a42db8fab42c1df76481cf5cb806c8bf7f975af641fcd1105d3

## Citation

> Daniel Ari Friedman (2026). *Lean Scripture: A Five-Layer, Axiom-Audited Lean 4 Formalization of Scriptural and Philosophical-Logical Traditions*. Zenodo. DOI: 10.5281/zenodo.25168404. URL: https://doi.org/10.5281/zenodo.25168404.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
