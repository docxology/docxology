<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 What a reproducible experiment can establish about independent evidence

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247793-blue)](https://doi.org/10.5281/zenodo.25247793)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNResearch266.html) · [2026 Review · 04:25:34](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15934s)

## Abstract

> Context and question. Reproducible computation is often read as evidence that two checks are independent, yet agreement can survive a shared hidden input, a reused expected value or a tie in the recorded score. We ask what a reproducible experiment can establish about independent evidence when custody, expectations and scoring are modelled explicitly.
>
> Approach and design. We combined a controlled provenance-gate simulation over 64 development and 128 held-out worlds with a receipt-audit programme over ten synthetic study families and a prospective paired replication of twenty policy comparisons in ten domains using 512 fresh labels per study. The gate simulation varied producer accuracy (0.86), independent recheck accuracy (0.93) and the probability of dependence (0.60), and concealed three in four dependent histories in the held-out phase. The paired design evaluated mechanism, stress and single-factor restoration conditions on matched labels, yielding 20,480 primary pairs across 40 main settings with paired Monte Carlo standard errors.
>
> Findings. In the held-out phase the agreement, pinned and ancestry gates made 90, 82 and 65 incorrect decisions per 128 audits, respectively. The ancestry gate reduced errors relative to the pinned gate by 0.13281 per audit (ancestry minus pinned, paired SE 0.03011; 17 favourable worlds, 111 ties and 0 adverse differences), and all 65 remaining errors involved a concealed dependency. Agreement on an incorrect target occurred in 11 of 128 held-out worlds. Among 20,480 primary paired evaluations, 7,918 scores tied; 2,340 of those tied-score pairs had different recorded outputs. Restoring one factor reversed the sign of the estimated gain in 4 of 40 settings, and 6 settings produced only ties. In the audit factorial, 10 of 160 runs were complete, 110 lost verification locally and 40 lost it globally; a coherent 0.25-nat substitution verified 10 rows under a new pin but 0 under the original pin.
>
> Scope and outlook. All results concern synthetic worlds and constructed fixtures; report timestamps remain producer claims unless separately attested. The evidence supports separating observation access, decision rules and scoring, and identifies which failures a reproducibility check can and cannot detect.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-research · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-research/releases/tag/v2026.12.23.1) · Zenodo record 25579761 (https://zenodo.org/records/25579761).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Research histories** — The simulator creates both independent calculations and cases where a calculation reuses an input or answer. The audit sees only the links that appear in the record.
- **Dependency audit** — The study compares checking agreement alone, verifying final records and tracing both calculations back to their inputs.
- **Registered replication** — Each study uses 512 new labels. Each label links two simulation settings and a diagnostic that restores one parameter under stress.

## Key Findings

- Tracing dependencies corrected 17 decisions compared with checking final records. A hidden dependency was involved in all 65 remaining errors.
- Six of forty simulation settings produced only ties. Recorded outputs differed in 2,340 of the 7,918 pairs with equal scores.
- Restoring one parameter changed the sign of the estimated advantage in four studies.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-research](https://github.com/ActiveInferenceInstitute/gnn-research)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-research/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25247793](https://doi.org/10.5281/zenodo.25247793)
- Artifact DOI: [10.5281/zenodo.25579761](https://doi.org/10.5281/zenodo.25579761)
- Zenodo record: [https://zenodo.org/records/25579761](https://zenodo.org/records/25579761)
- Verified local copy of the current edition: [gnn-research-2026.12.23.1.pdf](gnn-research-2026.12.23.1.pdf)
- Historical local PDF: [gnn-research.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNResearch/gnn-research.pdf)
- Current PDF (Zenodo, version 2026.12.23.1): [gnn-research.pdf](https://zenodo.org/api/records/25579761/files/gnn-research.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: d1dd4e66eb7495a7b802a1aa87ece1a221887c1c3e9acc37aef0458ac8f1638e

## Citation

> Daniel Ari Friedman (2026). *What a reproducible experiment can establish about independent evidence*. Zenodo (preprint). DOI: 10.5281/zenodo.25247793. URL: https://doi.org/10.5281/zenodo.25247793.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
