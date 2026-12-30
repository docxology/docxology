<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Modern Nostr Index Card-based Knowledge Engineering

**Paper**: Modern Nostr Index Card-based Knowledge Engineering (2023)
**Domain**: Active Inference
**Authors**: Andrew Claros, Daniel Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2023ModernNostrIndexCard138.html)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for ModernNostrIndex
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Index cards as hashed Nostr notes (JSON to SHA256 ID), LLM semantic embeddings attached to index cards, Path analysis over composed index-card graphs
- Identifies findings: The notes propose linking papers not only by citation edges but by syntactic bridges (keyword cards) and semantic bridges (embeddings)., The notes argue auto-generated flashcards pose less of an information-overload risk than auto-generated papers, since unused cards are simply ignored and useful ones composed., The notes suggest review papers could follow the most popular paths through the card graph and novelty search the least traversed ones.
- Maps contributions to Active Inference literature

### 🎓 EDUCATOR
- Creates learning pathways for Active Inference concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Modern Nostr Index Card-based Knowledge Engineering to related works in the bibliography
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
- [2018_WoodliceAndMen](../2018_WoodliceAndMen/)
- [2020_BehaviorEngineering](../2020_BehaviorEngineering/)
- [2021_ModelingConflict](../2021_ModelingConflict/)

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
