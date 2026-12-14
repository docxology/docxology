<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Pools, Rules, and Tools: A Template-Integrated Resource Architecture

**Paper**: Pools, Rules, and Tools: A Template-Integrated Resource Architecture (2026)
**Domain**: Active Inference
**Authors**: Daniel Ari Friedman

---

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for PoolsRulesTools
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Four-module reader architecture: fonds_reader, rules_applier, tools_invoker, integration, Typed YAML manifests (fonds.yaml, rules.yaml, tools.yaml) for discovery, Repo-root-relative path resolution and graceful-degradation readers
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

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
