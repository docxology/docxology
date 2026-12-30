<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — MDKV: A Multitrack Markdown Container for Structured, Portable Documents

**Paper**: MDKV: A Multitrack Markdown Container for Structured, Portable Documents (2025)
**Domain**: Computational
**Authors**: Daniel Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2025MDKVMultitrackMarkdownContainer014.html)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for MDKV
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: ZIP container with YAML manifest and tracks/ directory, Seven-type track taxonomy (primary, translation, commentary, code, etc.), Python reference implementation split into core, storage, services
- Identifies findings: The paper lists four contributions: a precise model and container format, a modular architecture exposed via CLI and GUI, detailed use cases, and guidance on cryptographic provenance and conformance., Export is designed to be deterministic: order follows the manifest, and identical inputs produce identical outputs., The author lists format limitations, including no built-in encryption or signing and code tracks that are listings rather than runnable notebooks.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects MDKV: A Multitrack Markdown Container for Structured, Portable Documents to related works in the bibliography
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
