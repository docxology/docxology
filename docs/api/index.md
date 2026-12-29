# API index — docxology

Entry points are grouped by pipeline stage. Paths are under `code/`; the shared
implementation modules live in `code/src/`. Functions not listed here are
internal helpers; the orchestrator CLIs and shared modules below are the public
surface consumed by CI and the regeneration plan.

## Orchestrator entry points (`code/orchestrators/`)

| Module | Role | Primary inputs | Primary outputs |
| --- | --- | --- | --- |
| `validate_repo.py` | Authoritative validation battery for links, generated files, metadata and count consistency | Repository tree, `data/`, `docs/`, `papers/` | Exit status and diagnostics (no writes) |
| `regenerate_all.py` | Single write-mode coordinator running the ordered plan in two passes (`--list`, `--validate`, `--force`) and holding `.docxology/regeneration.lock` | `code/src/generation_plan.py`, source data | Generated tracking/catalog/discovery outputs |
| `agent.py` | Offline inspection (`status`, `plan`, `plan --step <id>`) returning JSON argument arrays without executing writers | Git tree, generation plan, lock/runtime pin | JSON on stdout (`schema_version`, `ok`, `errors`) |
| `build_catalog.py` | Public data catalog | `data/works.json`, `data/software.json`, video metadata, paper folders and report paths | `data/catalog.json`, `catalog.html` |
| `build_search_index.py` | Search indexes consumed by the site | Generated pages/work/catalog data | `search-index*.json` |
| `build_work_pages.py`, `build_work_years.py` | Canonical work pages and first-publication year archives | Bibliography exports, `data/works.json` | `works/`, `works/years/` HTML |
| `build_paper_bundles.py`, `build_paper_pages.py`, `build_paper_media.py` | Paper folder bundles, pages and media-plane projections | `papers/`, paper PDFs/metadata | Paper bundle pages, media manifests |
| `build_public_source_review.py` | Render the public-source review | Dated snapshots, inventory, claims and reviewed decisions including `data/public-source-observation-decisions.json` | `reports/public_source_review_YYYY-MM-DD.json`, `reports/public_source_review_YYYY-MM-DD.md` |
| `build_pages_artifact.py` | Assemble and check the bounded GitHub Pages projection (`--output`, `--check-size`, `--check-manifest`, `--write-manifest`) | Static site inputs, kept/control files | Pages projection + `data/pages-artifact-manifest.json` |
| `build_release_integrity.py`, `attest_release.py` | Release source hashes, artifact binding and attestation checks | Repository tree, generated outputs | `data/release-integrity.json`, release reports |
| `build_sitemap.py`, `build_exports_page.py`, `build_resume.py`, `build_agent_index.py` | Discovery, exports, CV/resume and agent index projections | Catalog/work/search data, `resume/` sources | `sitemap.xml`, exports pages, `data/resume.json`, `data/agent-index.json` |

## Shared modules (`code/src/`)

| Module | Responsibility |
| --- | --- |
| `generation_plan.py` | Declarative ordered writer/check plan, cache inputs, deliberate network/manual exclusions |
| `count_consistency.py` | Cross-artifact count consistency checks and volatile-count signposts |
| `docxology_tools/` | Package of release-evidence, manuscript validation/rendering, report-path and Pages helpers |
| `biblio_table.py` | Parses the bibliography table used by work exports and site projections |
| `manuscript_validation.py`, `manuscript_rendering.py`, `manuscript_sources.py` | Source-bound manuscript section validation, rendering and source maps |
| `external link checkers` | External-link snapshots/triage consumed by `build_external_link_triage.py` and `check_external_links.py` |

## Tests

The core CI jobs collect `code/tests/` and `tests/` through the repository's
pytest configuration with `-m "not browser and not manuscript_render"`. CI also runs
`node --test netlify-stripe-webhook/tests/*.test.js`, `ruff check code`, the
artifact budget gate (`code/src/artifact_budget.py`) and the Pages projection
check; see [`.github/workflows/validate.yml`](../../.github/workflows/validate.yml)
and [`../operations/settle.md`](../operations/settle.md) for the one-command gate battery.
