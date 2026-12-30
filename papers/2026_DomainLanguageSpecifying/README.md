<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 A Domain Language for Specifying Controlled Methods

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21086548-blue)](https://doi.org/10.5281/zenodo.21086548)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026DomainLanguageSpecifyingControlled182.html) · [2026 Review · 00:36:25](https://www.youtube.com/watch?v=az3BW3_ymPo&t=2185s)

## Abstract

> This paper describes a small, tested domain language for specifying
> controlled methods — the methods-paper exemplar of the
> Research Project Template (https://github.com/docxology/template). Unlike a
> results paper, this manuscript's subject is the methodology itself: a
> controlled vocabulary, a unit system with dimensional safety, four staged
> validation gates, and a deterministic compiler, implemented in
> projects/templates/template_methods_paper/src/template_methods_paper/methods_dsl/ and described
> section by section in . The domain language's vocabulary is
> informed by BPL (Biology Programming Language,
> ), an upstream reference that encodes laboratory protocols as
> programs with biology-native types, staged validation, and deterministic
> compilation; this exemplar generalizes BPL's intent vocabulary and pipeline
> shape from wet-lab protocols to any controlled procedure.
>
> A Method is a name, a set of typed parameters and resources, and an
> ordered, dependent set of steps — constructed directly as frozen Python
> dataclasses (src/template_methods_paper/methods_dsl/model.py) rather than parsed from new text
> syntax. Every Quantity carries a unit that resolves to one of
> 18 controlled units across eight dimensions, and every step
> names one of 9 controlled-vocabulary intents
> (src/template_methods_paper/methods_dsl/vocabulary.py), executable on one of 3
> backends. 4 staged gates — structural, semantic, plan, and
> target — validate a method before compile_method
> (src/template_methods_paper/methods_dsl/compiler.py) deterministically schedules it with Kahn's
> algorithm and hashes the canonical plan with SHA-256.
>
> We demonstrate the language on 2 worked example
> methods spanning both domains BPL's design targets and the domains it
> generalizes to: a manual wet-lab preparation
> (PBSPreparation, 5 steps, target human,
> plan hash 313b9b17de98) and an automated instrument-calibration
> procedure (SensorCalibrationSweep, 4 steps,
> target automated, plan hash d89cced19be6).
> Live re-compilation determinism check: Yes. Across both
> methods, 8 of 8 staged-gate
> evaluations pass. A demonstration provenance hash-chain
> (src/template_methods_paper/methods_dsl/trust.py) of length 3 verifies as
> Yes.
>
> Contributions are methodological and architectural. On the methods
> side, we show that a controlled vocabulary expressed as typed dataclasses —
> not a parsed grammar — is sufficient to reproduce BPL's core safety
> properties (dimensional safety, staged validation, deterministic
> compilation) at a scope appropriate for a template exemplar. On the
> architecture side, the DSL is exercised by a zero-mock test suite under the
> repository's configured project coverage gate, generates 18 artifacts
> (1 figures, 7 data files,
> 10 reports) per pipeline run, and injects reproducibility
> metadata (configuration hash 80531a993e16723d, build timestamp
> 2026-12-08T20:41:10Z) into . …

## Keywords

`methods paper` · `domain-specific language` · `controlled methods` · `deterministic compilation` · `staged validation` · `dimensional analysis`

## Methods

- **Controlled vocabulary of 9 step intents and 3 execution targets** — Steps name one of nine intents (TRANSFER, ADD, MIX, etc.) and run on HUMAN, AUTOMATED or SIMULATION targets, generalizing BPL's protocol verbs.
- **Dimensional-safety unit system (Quantity/Dimension)** — Each quantity resolves to a controlled unit table and combining quantities of different dimensions raises an error at construction rather than at the bench.
- **Four staged validation gates with short-circuit** — Structural, semantic, plan (acyclicity) and target-compatibility gates run in fixed order, returning early if the first two fail.
- **Deterministic compilation via Kahn's algorithm and SHA-256 plan hash** — Validated steps are topologically scheduled with an explicit ascending step_id tie-break and the canonical JSON plan is hashed with SHA-256.
- **Two worked procedures** — Compares a manual bench preparation with a sensor calibration that combines automation and human sign-off.

## Key Findings

- Across the two worked examples, which were built to pass, the analysis script recorded 8 of 8 staged-gate evaluations passing (2 methods x 4 gates).
- Live recompilation of each example method produced identical plan hashes, and a 3-record demonstration provenance hash-chain verified.
- The author concludes that a controlled vocabulary expressed as typed, validated dataclasses rather than a parsed grammar suffices to reproduce BPL's core safety properties at template-exemplar scope.
- Stable scheduling depends on the explicit tie-break: Kahn's algorithm alone does not guarantee a reproducible plan hash.
- Sensor calibration used the existing vocabulary without introducing a new step kind or execution target.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/template_methods_paper](https://github.com/docxology/template_methods_paper)
- GitHub release: [v2.0.0](https://github.com/docxology/template_methods_paper/releases/tag/v2.0.0)
- DOI: [10.5281/zenodo.21086548](https://doi.org/10.5281/zenodo.21086548)
- Artifact DOI: [10.5281/zenodo.24987655](https://doi.org/10.5281/zenodo.24987655)
- Zenodo record: [https://zenodo.org/records/21086548](https://zenodo.org/records/21086548)
- Verified local copy of the current edition: [Friedman_2026_Domain_692cfd4a.pdf](https://docxology.github.io/media/papers/2026_DomainLanguageSpecifying/Friedman_2026_Domain_692cfd4a.pdf)
- Historical local PDF: [Friedman_2026_Domain_ecd8519f.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_DomainLanguageSpecifying/Friedman_2026_Domain_ecd8519f.pdf)
- Current PDF (Zenodo, version 2.0.0): [Friedman_2026_Domain_692cfd4a.pdf](https://zenodo.org/api/records/24987655/files/Friedman_2026_Domain_692cfd4a.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 692cfd4a9e7fb9fd45e987e98c274777840c30413e2a80881f5c95c2753f0667

## Citation

> Daniel Ari Friedman (2026). *A Domain Language for Specifying Controlled Methods*. Zenodo. DOI: 10.5281/zenodo.21086548. URL: https://doi.org/10.5281/zenodo.21086548.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
