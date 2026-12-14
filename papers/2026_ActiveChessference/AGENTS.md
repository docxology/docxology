<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Chess as Generative Models

**Paper**: Chess as Generative Models (2026)
**Domain**: Active Inference
**Authors**: Daniel Ari Friedman

---

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for ActiveChessference
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Twelve-family GNN chess hierarchy with digest-pinned rules oracle, Differential rule verification, objective ablations, and closed-pool ratings
- Identifies findings: Differential checks recorded 0 mismatches across 74,843 plies and 20 perft suites, while exact KPK, KRK, and KQK planners matched tablebase outcomes (2,000/2,000 KPK agreements)., In restricted Kriegspiel KRK endgames, adding epistemic information gain yielded 19 vs. 2 mates out of 30 against a seeded uniform defender., In the closed pool, search depth spanned 382 internal Elo (99% of between-cell variance), with selective metareasoning reaching 1,052 Elo vs. 932 at fixed horizon two.
- Maps contributions to Active Inference literature

### 🎓 EDUCATOR
- Creates learning pathways for Active Inference concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Chess as Generative Models to related works in the bibliography
- Maps paper-to-software relationships
- Updates cross-domain connections

---

## Extraction Log

| Source | Agent | Action | Status |
|--------|-------|--------|--------|
| Metadata | ARCHIVIST | Cataloged metadata | ✅ |
| Metadata | RESEARCHER | Extracted methods/findings | ✅ |
| Metadata | EDUCATOR | Generated documentation | ✅ |

## Cross-References

### Related Software
- https://github.com/ActiveInferenceInstitute/Active_Chessference

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
