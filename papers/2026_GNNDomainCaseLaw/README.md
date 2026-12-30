<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Retrieval and temporal validity in a synthetic case-law archive

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247935-blue)](https://doi.org/10.5281/zenodo.25247935)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainCaseLaw271.html) · [2026 Review · 04:32:40](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16360s)

## Abstract

> Context. Legal and archival retrieval systems must respect what a reader could have known at a query date: later citations, text revisions and notices of legal effect cannot shape a historical answer. We ask when an adaptive reader profits from clues released by opened documents, and when a time-aware supersession graph recovers the operative rule more reliably than recency. Approach and design. We built a synthetic case-law archive of authored opinions, citations, issue families and effective-date notices, pairing policies within generated worlds. An initial archive control compared adaptive, fixed and historical BM25 purchasing over 64 development and 128 held-out worlds under a seven-credit budget. A preregistered replication then evaluated two studies over 512 fresh paired worlds per study: clue-guided replanning against term ranking for time-locked retrieval, and effective supersession against latest publication when publication, effectiveness and notice release are separate clocks. Findings. Under stress, clue-guided replanning gained 1.465 net fictional citation credits per query (paired SE 0.1439), rising to 2.361 (SE 0.1402) when clue accuracy was restored; restoring accuracy changed the gain by 0.8965 (SE 0.08403). In the validity study the policies tied at 0 across all 512 mechanism worlds, but under stress the supersession graph reduced penalized retrieval error by 0.1523 (SE 0.06377); removing effective-date lag while notices remained withheld reversed the comparison, changing the gain by −1.664 (SE 0.0566). In the earlier archive control, adaptive purchase exceeded historical BM25 by 3.602 credits per query (paired SE 0.535) and improved 85 of 128 held-out worlds. Matched leakage tests showed that filtering candidates alone does not restore historical ranking: future in-degree raised starter recall from 20.8% to 45.8% for delayed or retrospective edges and 58.3% with target edges, while same-day side documents changed the first BM25 choice in 2 of 52 perturbations. Scope. All estimates are Monte Carlo summaries from specified synthetic simulators with authored labels; they establish conditional mechanisms, not legal authority or real-world performance. Outlook. The paired design and formal boundary results yield falsifiable tests for empirical archives that record publication, effect and notice separately.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-case-law · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-case-law/releases/tag/v2026.12.23) · Zenodo record 25581338 (https://zenodo.org/records/25581338).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Search with a reading budget** — The study compares a fixed ranking based on word overlap with a ranking updated using clues from opinions already opened. Both policies have the same reading budget.
- **Historical rule selection** — One policy picks the most recent publication. The other follows the visible sequence of replacements that had taken effect by the query date.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, using clues gained 1.465 net citation credits per query (paired standard error 0.1439).
- Following the visible sequence of effective changes reduced penalized retrieval loss by 0.1523 under stress (paired standard error 0.06377).
- Removing reporting delays reversed the ranking of the two rule selection policies when some updates remained hidden.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-case-law](https://github.com/ActiveInferenceInstitute/gnn-domain-case-law)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-case-law/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247935](https://doi.org/10.5281/zenodo.25247935)
- Artifact DOI: [10.5281/zenodo.25581338](https://doi.org/10.5281/zenodo.25581338)
- Zenodo record: [https://zenodo.org/records/25581338](https://zenodo.org/records/25581338)
- Verified local copy of the current edition: [gnn-domain-case-law-2026.12.23.pdf](gnn-domain-case-law-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-case-law.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainCaseLaw/gnn-domain-case-law.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-case-law.pdf](https://zenodo.org/api/records/25581338/files/gnn-domain-case-law.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 963ca674d3018534d0fe5887cded305b8c2b61a60bc6cf24b481b5b2aab08cfa

## Citation

> Daniel Ari Friedman (2026). *Retrieval and temporal validity in a synthetic case-law archive*. Zenodo (preprint). DOI: 10.5281/zenodo.25247935. URL: https://doi.org/10.5281/zenodo.25247935.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
