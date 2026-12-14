<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — THALIA: Typed Harness with Analytical Lexical-Integrated Architecture

**Paper**: THALIA: Typed Harness with Analytical Lexical-Integrated Architecture (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for THALIA
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Five-stage typed pipeline: Inspector, Retriever, Reasoner, Memory Gate, Compiler, Offline lexical/hashing retrieval fused by weighted reciprocal-rank fusion, Episodic-first memory: raw episodes appended before gated consolidation
- Identifies findings: On the fixed 6-example diagnostic set the default configuration reaches composite 0.621 (token-F1 0.477, citation-support proxy 0.830, efficiency 0.854)., The 8-candidate compiler search ties on this easy set, so configuration improvement is unobserved; its main output is an auditable trace with a tie rule., Replacing the extractive Reasoner with gemma3:4b changed mean token-F1 from 0.587 to 0.540 in the 24-example comparison, with an interval spanning zero.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects THALIA: Typed Harness with Analytical Lexical-Integrated Architecture to related works in the bibliography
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

- None recorded; see the [full bibliography](../../pages/BIBLIOGRAPHY.md).

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
