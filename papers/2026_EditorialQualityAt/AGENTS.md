<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Editorial Quality at Scale: A Reproducible Prose-Review Pipeline

**Paper**: Editorial Quality at Scale: A Reproducible Prose-Review Pipeline (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2026EditorialQualityAtScale122.html) · [2026 Review · 00:10:05](https://www.youtube.com/watch?v=az3BW3_ymPo&t=605s)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for EditorialQualityAt
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Five-stage pure-function pipeline: read, analyze, cross-check, Readability metrics: Flesch Reading Ease, Flesch-Kincaid grade, Gunning, Heuristic quality flags: passive voice, hedge density, citation
- Identifies findings: The paper reports that editorial review can be expressed as a configurable, deterministic pipeline with no novel domain algorithm of its own., On the bundled manuscript, the run analyzed 8 files totaling 1731 words, with average Flesch-Kincaid grade 15.87 and Gunning Fog 16.67., Because no external service is consulted, a second run on the same inputs produces byte-identical JSON (modulo timestamp metadata).
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Editorial Quality at Scale: A Reproducible Prose-Review Pipeline to related works in the bibliography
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

### Related Papers
- [2023_NSFReporting](../2023_NSFReporting/)
- [2023_NaturalAIBased](../2023_NaturalAIBased/)
- [2025_AuBI](../2025_AuBI/)

### Related Software
- https://github.com/docxology/template_prose_project

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
