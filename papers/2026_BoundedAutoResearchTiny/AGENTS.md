<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Bounded AutoResearch for a Tiny Reproducible Machine-Learning Task

**Paper**: Bounded AutoResearch for a Tiny Reproducible Machine-Learning Task (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2026BoundedAutoResearchTinyReproducible120.html) · [2026 Review · 03:27:12](https://www.youtube.com/watch?v=az3BW3_ymPo&t=12432s)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for BoundedAutoResearchTiny
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Offline MNIST subset: 2000 train / 500 test images, seed 20260525, Bounded candidate search over MLP, softmax, nearest-centroid, Seven-stage AutoResearch pipeline with file-backed ledgers
- Identifies findings: The loop selected exp-mlp-tanh-64 after evaluating 4 of 5 proposed candidates, raising test accuracy from the 82.6% baseline to 89.4%., Diagnostics report macro F1 of 89.4%, a bootstrap accuracy interval of 86.4% to 92.0%, and top-2 accuracy of 95.6%., The selected candidate was top-ranked in 72.5% of deterministic bootstrap resamples, with exp-mlp-relu-32 as runner-up.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Bounded AutoResearch for a Tiny Reproducible Machine-Learning Task to related works in the bibliography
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
- https://github.com/docxology/template_autoresearch_project

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
