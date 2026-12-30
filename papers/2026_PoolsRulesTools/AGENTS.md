<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Pools, Rules, and Tools: A Template-Integrated Resource Architecture

**Paper**: Pools, Rules, and Tools: A Template-Integrated Resource Architecture (2026)
**Domain**: Active Inference
**Authors**: Daniel Ari Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2026PoolsRulesToolsTemplate190.html) · [2026 Review · 03:50:03](https://www.youtube.com/watch?v=az3BW3_ymPo&t=13803s)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for PoolsRulesTools
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Four-module reader architecture: fonds_reader, rules_applier, Typed YAML manifests (fonds.yaml, rules.yaml, tools.yaml) for discovery, Repo-root-relative path resolution and graceful-degradation readers
- Identifies findings: In a representative run, the integration demo loaded 3 fonds, validated 2 rule sets, discovered 3 tools and processed 8 bibliography entries., The paper claims typed manifests shift failure detection from runtime to pipeline startup, which it frames as an improvement for reproducibility., It proposes a three-level resilience design (resource absence, schema malformation, script absence) so the pipeline reports failures informatively instead of crashing.
- Maps contributions to Active Inference literature

### 🎓 EDUCATOR
- Creates learning pathways for Active Inference concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Pools, Rules, and Tools: A Template-Integrated Resource Architecture to related works in the bibliography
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

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
