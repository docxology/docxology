<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — FractiSkills: One Portable Agent Skill per Page

**Paper**: FractiSkills: One Portable Agent Skill per Page (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for FractiSkills
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Four-stage discover-render-publish-research pipeline built on Skillarum v0.2.0, Sitemap-union-crawl discovery with canonical alias resolution, Declared same-origin JSON augmentation for client-rendered pages
- Identifies findings: The run produced a corpus of 405 pages from 53 sitemap URLs, in 12 sections and 405 skills totaling 497896 words., Sitemap-only ingestion would have missed 88.9% of the corpus: 360 of 405 pages were found only by the crawl, including all Ship-Blog and Voyage content., Augmentation succeeded in 169 of 173 attempts, with the 4 failures recorded as receipts rather than dropped.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects FractiSkills: One Portable Agent Skill per Page to related works in the bibliography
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
