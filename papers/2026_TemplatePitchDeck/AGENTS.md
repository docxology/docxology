<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — template_pitch_deck: Reproducible, Validated Pitch-Deck Generation

**Paper**: template_pitch_deck: Reproducible, Validated Pitch-Deck Generation (2026)
**Domain**: Computational
**Authors**: Daniel Ari Friedman

---

[Publication page](https://danielarifriedman.com/works/Friedman2026TemplatePitchDeckReproducible186.html) · [2026 Review · 00:19:13](https://www.youtube.com/watch?v=az3BW3_ymPo&t=1153s)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for TemplatePitchDeck
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Shared format-agnostic DeckContent/Slide content model with slide, Dual PDF (ReportLab) and PPTX (python-pptx) renderers with, {{TOKEN}} resolution against deck_tokens.yaml with fail-loud checks
- Identifies findings: The tool generates six artifacts (short, medium and long decks, each as PDF and PPTX) from one token-resolved content source., PDF and PPTX decks built from identical content carry identical slide counts and text, verified by reading back both file formats rather than by inspection., Rendering is deterministic: given the same repository state, two consecutive runs produce byte-identical PDF and PPTX output, with generation time kept only in deck metadata.
- Maps contributions to Computational literature

### 🎓 EDUCATOR
- Creates learning pathways for Computational concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects template_pitch_deck: Reproducible, Validated Pitch-Deck Generation to related works in the bibliography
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
