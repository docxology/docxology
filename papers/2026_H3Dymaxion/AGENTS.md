<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — Rendering H3 Cells on Mercator and Dymaxion Maps

**Paper**: Rendering H3 Cells on Mercator and Dymaxion Maps (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2026RenderingH3CellsMercator246.html) · [2026 Review · 05:01:46](https://www.youtube.com/watch?v=az3BW3_ymPo&t=18106s)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for H3Dymaxion
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Coordinate-order interface specification and round-trip grid testing, Bounded viewport sampling comparison and spherical tangent distortion
- Identifies findings: Deduplicated sampling across resolutions 0–15 sends at most 16 × 121 = 1,936 H3 IDs to the renderer; the Airocean grid maximum round-trip residual occurred at -30° latitude, 102.5° longitude., At the antimeridian at resolution 4, 101 of 121 endpoint-grid probes had centers inside the window against 3,497 reference centers (83.5% center precision, 2.89% recall; 3.46% with midpoint probes)., Distortion stencils filter step-size sensitivity (>0.001 relative Frobenius difference between h=0.05° and h=0.025°) to separate local Jacobian stretch from globe-scale cell area.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects Rendering H3 Cells on Mercator and Dymaxion Maps to related works in the bibliography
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
