<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Chess as Generative Models

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24837995-blue)](https://doi.org/10.5281/zenodo.24837995)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ChessAsGenerativeModels249.html) · [2026 Review · 01:39:15](https://www.youtube.com/watch?v=az3BW3_ymPo&t=5955s)

## Abstract

> Orthodox chess is a deterministic, perfect-information game. A fixed Markov opponent policy yields a single-agent decision process. A hidden opponent type, a noisy board reading, and an unseen piece in Kriegspiel introduce distinct inference problems. This work specifies a family of generative models in Generalized Notation Notation, from Hexapawn and tablebase endgames to full-board search and noisy observations. A pinned parser and family checks connect the declarations to executable agents. The measurements compare move choice, computational effort, posterior forecasts, and internal ratings within the recorded synthetic opponents and schedules.

## Keywords

`active inference` · `chess` · `Generalized Notation Notation` · `Kriegspiel` · `epistemic foraging` · `Markov decision process`

## Methods

- **Twelve-family GNN chess hierarchy with digest-pinned rules oracle** — Specifies Hexapawn, tablebase endgames (KPK/KRK/KQK), noisy perception, Kriegspiel, and full-board opponent-type models in Generalized Notation Notation backed by a digest-pinned rules oracle.
- **Differential rule verification, objective ablations, and closed-pool** — Audits 74,843 plies against the rules oracle, ablates KL risk vs. expected cost, and evaluates epistemic probing, metareasoning, and search cost in closed-pool matches.

## Key Findings

- Differential checks recorded 0 mismatches across 74,843 plies and 20 perft suites, while exact KPK, KRK, and KQK planners matched tablebase outcomes (2,000/2,000 KPK agreements).
- In restricted Kriegspiel KRK endgames, adding epistemic information gain yielded 19 vs. 2 mates out of 30 against a seeded uniform defender.
- In the closed pool, search depth spanned 382 internal Elo (99% of between-cell variance), with selective metareasoning reaching 1,052 Elo vs. 932 at fixed horizon two.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/Active_Chessference](https://github.com/ActiveInferenceInstitute/Active_Chessference)
- GitHub release: [paper-v1](https://github.com/ActiveInferenceInstitute/Active_Chessference/releases/tag/paper-v1)
- DOI: [10.5281/zenodo.24837995](https://doi.org/10.5281/zenodo.24837995)
- Artifact DOI: [10.5281/zenodo.24837996](https://doi.org/10.5281/zenodo.24837996)
- Zenodo record: [https://zenodo.org/records/24837996](https://zenodo.org/records/24837996)
- Verified local copy of the current edition: [active_chessference_paper_v1.pdf](https://docxology.github.io/media/papers/2026_ActiveChessference/active_chessference_paper_v1.pdf)
- Current PDF (Zenodo, version v1): [active_chessference_paper_v1.pdf](https://zenodo.org/api/records/24837996/files/active_chessference_paper_v1.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: d2174cccac78b2080853ba9a13c9063505b206d4be99bb2e4003018b7216755e

## Citation

> Daniel Ari Friedman (2026). *Chess as Generative Models*. Zenodo (preprint). DOI: 10.5281/zenodo.24837995. URL: https://doi.org/10.5281/zenodo.24837995.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
