<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Markdown Decision Process: A Framework for Probabilistic Document Analysis and Optimization

**Paper**: Markdown Decision Process: A Framework for Probabilistic Document Analysis and Optimization (2025)
**Domain**: Computational
**Authors**: Daniel Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2025MarkdownDecisionProcessFramework015.html)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for MarkdownDecisionProcess
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Markdown elements modeled as states in a stochastic decision process, MarkChain, PolicyOptimizer and BeliefUpdater components, Evaluation corpora: technical docs, arXiv papers, blogs, mixed
- Identifies findings: The paper reports higher structural similarity for MarkChain than baselines, with higher-order chains performing better at the cost of longer generation time., BeliefUpdater is reported as more calibrated than rule-based approaches but slightly less accurate than a BERT classifier., Reported scalability is approximately linear in document size, with policy optimization the most computationally costly operation.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Markdown Decision Process: A Framework for Probabilistic Document Analysis and Optimization to related works in the bibliography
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

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
