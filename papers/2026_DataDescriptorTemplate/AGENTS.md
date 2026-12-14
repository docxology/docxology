<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Data Descriptor Template: Schema, Provenance, and Release Readiness

**Paper**: Data Descriptor Template: Schema, Provenance, and Release Readiness (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for DataDescriptorTemplate
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Synthetic demo dataset: two CSV fixtures plus JSON descriptor, Six-field data dictionary with typed constraints, Order-independent sha256 schema fingerprint
- Identifies findings: The clean fixture descriptor produces zero validation findings, while the deliberately perturbed demo produces several errors and warnings., For the shipped fixture, both files verify: declared and actual row counts agree and each recomputed checksum matches, leaving the readiness score unpenalised., The paper reports that its zero-mock test suite exceeds the 90% project coverage gate.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Data Descriptor Template: Schema, Provenance, and Release Readiness to related works in the bibliography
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
