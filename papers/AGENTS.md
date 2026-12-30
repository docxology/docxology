# AGENTS.md — Papers Directory

**Directory**: [papers/](.)
**Purpose**: Per-paper documentation folders for bibliography entries with in-tree README.md, AGENTS.md, and repository-local SKILL.md guides.

---

## Agent Roles

### 📖 ARCHIVIST

- Maintains the directory index in [README.md](README.md)
- Records local PDF availability and reviewed remote primary PDF links in the [README](README.md) index
- Cross-references with [BIBLIOGRAPHY.md](../pages/BIBLIOGRAPHY.md) entries
- Manages [paper_metadata.json](paper_metadata.json) with structured metadata for all paper folders; current folder/export counts live in [`../reports/current_counts.md`](../reports/current_counts.md)

### 🔬 RESEARCHER

- Extracts abstracts, authors, keywords, methods, and contributions from PDFs
- Populates per-paper README.md with accurate paper-specific information
- Identifies research domain classification for each paper

### 🎓 EDUCATOR

- Keeps the per-paper guides aligned with their bibliographic sources and reported findings.
- Uses the renderer for manifest-owned guides and reviews edits to hand-authored guides in place.
- Creates learning pathways across the 8 research domains

### 🔗 INTEGRATOR

- Links each paper folder to its BIBLIOGRAPHY.md entry and DOI
- Maps papers to associated software repositories in SOFTWARE.md
- Connects related papers across domains
- Uses [`docs/operations/publication-sync.md`](../docs/operations/publication-sync.md) for GitHub + Zenodo publication intake, strong-pair application, and review-only pairing decisions.
- When the unified bibliography count or table order changes, run [`sync_publications_html.py`](../code/orchestrators/sync_publications_html.py) so [publications.html](../publications.html) head meta and [`data/publications-ld.json`](../data/publications-ld.json) **mainEntity** stay aligned with [`pages/BIBLIOGRAPHY.md`](../pages/BIBLIOGRAPHY.md); run [`export_bibliography.py`](../code/orchestrators/export_bibliography.py) for the interactive catalog in `data/works.json`.
- When [`pages/SOFTWARE.md`](../pages/SOFTWARE.md) catalog rows or counts change, run [`sync_software_html.py`](../code/orchestrators/sync_software_html.py) with `--apply` so [software.html](../software.html) repo grids and [`data/software-ld.json`](../data/software-ld.json) **mainEntity** stay aligned; run [`export_agent_data.py`](../code/orchestrators/export_agent_data.py) for `data/software.json`.

---

## Documentation Generation Pipeline

| Script | Purpose |
|--------|---------|
| [regenerate_docs.py](../code/orchestrators/regenerate_docs.py) | Check or rebuild manifest-owned README.md, AGENTS.md, and SKILL.md from metadata |
| [audit_paper_docs.py](../code/orchestrators/audit_paper_docs.py) | Read-only check that every paper folder's README.md and AGENTS.md are complete, manifest-owned, counts-linked, and free of hardcoded repository totals (`--check`, `--json`) |
| [sync_publications_html.py](../code/orchestrators/sync_publications_html.py) | Rebuild `publications.html` head meta and `data/publications-ld.json` JSON-LD **mainEntity** from the unified bibliography table (`pages/BIBLIOGRAPHY.md`); run after adds/reorders in that table |
| [../code/orchestrators/sync_paired_publications.py](../code/orchestrators/sync_paired_publications.py) | Dry-run or apply strong GitHub release + Zenodo record pairs using the runbook in [`docs/operations/publication-sync.md`](../docs/operations/publication-sync.md) |
| [build_paper_media.py](../code/orchestrators/build_paper_media.py) | Generate `images/cover.webp`, up to four `images/highlight-N.webp`, and `social/images/manifest.json` per folder |
| [build_paper_bundles.py](../code/orchestrators/build_paper_bundles.py) | Generate `bundle.json`, `SOCIAL.md`, `social/post.txt`, `data/social-bundles.json`, and `social/README.md` |
| [sync_paper_editions.py](../code/orchestrators/sync_paper_editions.py) | Audit local PDF editions and download missing reviewed remote primaries into the folder |

### Quality Checks (spot-check after adds)

Treat `full_text.md` as extracted source text. Directory migrations and link
repairs must not rewrite literal paths, code, or quotations inside the paper.
Regenerate from the identified archived document when extraction needs repair;
record its hash and verify affected evidence quotations against that source.
Keep newer extractions when they supersede an older version. Source-custody
receipts distinguish exact byte identity, sampled PDF checks, and quotation
matching from a complete independent extraction or research replication.

For every indexed paper folder, verify README.md, AGENTS.md, and SKILL.md. Run
[`audit_publication_skills.py --check`](../code/orchestrators/audit_publication_skills.py)
from the repository root to check coverage, the `name`, `description`, and
`tags` frontmatter fields, and the Instructions section.

Every folder also carries a generated `bundle.json`, `SOCIAL.md`, and
`social/images/manifest.json`; the [paper bundle guide](../docs/operations/paper-bundles.md)
owns the contract, the media/bundle rebuild commands, PDF edition statuses, and
the dry-run-first posting workflow. Use `build_paper_media.py --check` and
`build_paper_bundles.py --check` from the repository root to detect drift.

The [paper documentation manifest](generated-documents.json)
determines which guides the renderer owns. Managed guides use the template’s
additional citation and domain metadata and standard sections. Reviewed
historical guides may have a different structure. Pipeline-managed folders
also carry `metadata.json` and `CITATION.cff` for citation and source tracking.

---

## Per-folder documentation contract

Every folder under `papers/` carries a generated `README.md` and `AGENTS.md`;
ownership is the explicit manifest in
[`generated-documents.json`](generated-documents.json). README keeps
`## Abstract`, `## Keywords`, `## Methods`, `## Key Findings`, `## Artifacts`,
`## Citation`, and `## Related`; AGENTS keeps `## Agent Roles`,
`## Extraction Log`, `## Cross-References`, and `## Repository Context`. Both
link [`reports/current_counts.md`](../reports/current_counts.md) and
[`data/current-counts.json`](../data/current-counts.json) — as
`../../reports/current_counts.md` and `../../data/current-counts.json` from the
folder — instead of hardcoding repository totals.

Rebuild managed guides with `regenerate_docs.py --apply`; audit completeness,
ownership, and evergreen links with `audit_paper_docs.py --check`:

```bash
uv run --no-sync python3 code/orchestrators/regenerate_docs.py --apply
uv run --no-sync python3 code/orchestrators/audit_paper_docs.py --check
```

---

## Folder Coverage by Domain

| Domain | Example Folders |
|--------|-----------------|
| 🐜 Entomology | `2026_EntoLinguistics`, `2025_AntStack`, `2021_ActiveInferants`, `2019_PhDDissertation` |
| 🧠 Active Inference | `2026_FEPLean`, `2026_CognitiveCaseDiagrams`, `2026_FocusedAttentionMeditation`, `2026_ActInfMetaAnalysis`, `2025_CEREBRUM` |
| 🛡️ Cognitive Security | `2026_CrescentCity`, `2026_CognitiveIntegrity`, `2022_InformationCommons`, `2023_P3IF`, `2020_FacilitatorsCatechism` |
| 🎨 Art & Synergetics | `2026_BlakeJiang`, `2026_DoorsOfPerception`, `2026_BeforePragmatism`, `2023_BlakeFuller`, `2025_QuadMath` |
| 🧬 Genetics & Biomedical | `2015_HoneyBeeEvolution`, `2016_NuclearStructure`, `2019_DennettExplained` |
| 💻 Computational | `2026_DeterministicTestbedSelf`, `2026_RecoveringLLMPersona`, `2026_Triplicate`, `2026_TemplateTextbook`, `2026_BiologyTextbook` |
| 🌍 AII Ecosystem | `2025_AII_v3`, `2024_OntologySUMO` |
| 🎥 Presentations & Media | `2025_5thSymposium`; rows with Domain 🎥 also include courses, series, and playbooks in the unified table |

Counts follow the **Domain** column in [`pages/BIBLIOGRAPHY.md`](../pages/BIBLIOGRAPHY.md) and are generated in [`../reports/current_counts.md`](../reports/current_counts.md).

---

## Maintenance Log

| Date | Agent | Action | Status |
|------|-------|--------|--------|
| 2026-03-08 | ARCHIVIST | Verified paper folders have complete docs (initial index) | ✅ |
| 2026-03-08 | EDUCATOR | Fixed CryptoJews and EhrlichialInfection SKILL.md | ✅ |
| 2026-03-08 | RESEARCHER | Rebuilt paper_metadata.json (initial unified entries) | ✅ |
| 2026-04-15 | ARCHIVIST | Indexed 102 paper folders in README; Entomology domain +1 (Ento-Linguistics); bibliography row in pages/BIBLIOGRAPHY.md | ✅ |
| 2026-04-19 | ARCHIVIST | Added 2026_ActInfMetaAnalysis (DOI 10.5281/zenodo.19461934); Active Inference domain 19→20; paper count 102→103; bibliography row 108; metadata.json; publications.html; index.html counts 109→110 | ✅ |
| 2026-04-19 | ARCHIVIST | Added 2026_FocusedAttentionMeditation (DOI 10.1007/978-3-032-16955-6_11, Springer CSCIS vol 2857); Active Inference domain 20→21; paper count 103→104; bibliography row 109; all counts 110→111 | ✅ |
| 2026-04-23 | ARCHIVIST | Added 2026_CognitiveCaseDiagrams (DOI 10.5281/zenodo.19695260, Active Inference Journal v1); README.md, AGENTS.md, SKILL.md; bibliography row 110; Active Inference domain 21→22; paper_metadata; publications.html + index counts 111→112; papers/README index; SOFTWARE + software.html 47→48 | ✅ |
| 2026-04-24 | ARCHIVIST | Added 2026_FEPLean (DOI 10.5281/zenodo.19699234, Active Inference Journal v1); README.md, AGENTS.md, SKILL.md; BIBLIOGRAPHY row 111; Active Inference domain 22→23; paper_metadata; publications.html + index counts 112→113; papers/README 106; SOFTWARE AII 31→32 + FEP_Lean | ✅ |
| 2026-04-25 | MAINTAINER | AGENTS: PDF tracking defers to README index column; log aligned with root doc sync (teaching / hub counts) | ✅ |
| 2026-05-04 | INTEGRATOR | Domain **Works** table + `sync_publications_html.py` in pipeline; PUBS/mainEntity sync script landed | ✅ |
| 2026-05-12 | MAINTAINER | Repo-wide doc audit; this AGENTS.md domain breakdown matches `pages/BIBLIOGRAPHY.md` ground truth (21/23/20/14/9/7/5/15 = 114); spot-checked `2026_FocusedAttentionMeditation` per-paper docs (README/AGENTS/SKILL present, no PDF as expected) | ✅ |
| 2026-05-13 | ARCHIVIST | Added `2026_BlakeJiang` (DOI 10.5281/zenodo.20144984); Art & Synergetics 14→15; bibliography 114→115; paper folders and metadata 107→108 | ✅ |
| 2026-05-15 | ARCHIVIST | Updated AII v2/v3 rows to version-specific Zenodo DOIs and ActInfMetaAnalysis to current v2 DOI/title; retained concept/v1 DOIs only as version-chain context | ✅ |
| 2026-05-19 | ARCHIVIST | Added `2026_CrescentCity` (DOI 10.5281/zenodo.20286171); Cognitive Security domain 20→21; bibliography 115→116 (row 116); Papers 97→98; paper folders and metadata 108→109; README/AGENTS/SKILL/CITATION.cff/metadata.json; publications.html resynced | ✅ |
| 2026-05-26 | ARCHIVIST | Added `2026_BiologyTextbook` (DOI 10.5281/zenodo.20286478); Computational 7→8; Books 3→4; bibliography 116→117 (row 117); paper folders and metadata 109→110; README/AGENTS/SKILL/CITATION.cff/metadata.json; publications + works.json resynced | ✅ |
| 2026-12-13 | INTEGRATOR | Added folders for the two Series rows; generated cover/highlight media and PaperBundle/SocialBundles for all catalogued works ([counts](../reports/current_counts.md)); added paper edition audit and dry-run-first paper-social skill | ✅ |

The [documentation generator](../code/orchestrators/regenerate_docs.py) derives publication links from the registry and [review index](../data/review-2026.tsv). Check the paper’s `images/AGENTS.md` before updating generated previews or archived figures.

For a new media folder, add `images/README.md` and `images/AGENTS.md` alongside the generated previews. Link its cover on GitHub and its `../social/images/manifest.json`, identify any retained editions and include the folder-specific `build_paper_media.py --check --folder NAME` command. The media builder owns the preview bytes and manifest. Maintain the two guides separately.
