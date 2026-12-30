# AGENTS.md — `code/`

Thin Python utilities and orchestrators for site-adjacent data, generated exports, validation, and public-source snapshots. GitHub Pages serves static files, but these scripts keep the source data and rendered pages synchronized.

## Layout

| Path | Role |
| --- | --- |
| `src/docxology_tools/` | Canonical import bootstrap: owns the one `sys.path` setup for `code/src` + `code/orchestrators` and provides a lazy namespace window over flat modules as `docxology_tools.<module>` — orchestrators and tests import through it |
| `src/youtube_fetcher.py` | `yt-dlp` wrapper: strict JSONL parsing, canonical record validation, explicit per-tab completion/failure results, atomic JSON writes |
| `src/count_consistency.py` | Parse BIBLIOGRAPHY / papers index counts; detect drift in llms.txt, README, publications title, `data/works.json`, `data/publications-ld.json` |
| `src/domain_inference.py` | Canonical whole-word domain inference (emoji ↔ name maps, `infer_domain_emoji` / `infer_domain_name`) |
| `src/review_2026.py` | Validate Edition VII starts and render work-specific YouTube links |
| `src/publication_pairing.py` | Normalize GitHub release and Zenodo record metadata; classify paired publication evidence, type, and domain; render README/AGENTS/SKILL/CITATION.cff templates |
| `src/resume_data.py` | Load, clean, validate, merge, and render structured resume/CV data, including deterministic source manifests and GitHub inventory metrics |
| `src/site_nav.py` | `render_nav()` for work pages; `render_nav_domain()` for domain landing pages |
| `src/sitemap_policy.py` | Index-priority URL lists for `sitemap.xml` and IndexNow (open crawl; sitemap is not a crawl gate) |
| `src/seo_invariants.py` | SEO invariant checks (paper/work canonicals, redirect stubs, sitemap policy alignment) for `validate_repo.py` |
| `src/report_paths.py` | Shared helpers for date-stamped report artifacts (`latest_report`, `dated_report_path`, `generated_timestamp`, `rel`, ...) — imported by 38 orchestrators through `docxology_tools`, no CLI of its own |
| `orchestrators/fetch_youtube_data.py` | CLI entry: personal + institute channels → `data/*.json`; preserves the prior cache when any tab fails or an exact refresh unexpectedly returns no videos (`--fast` merges cached exact dates) |
| `orchestrators/export_bibliography.py` | Generate BibTeX, CSL JSON, RIS, and `data/works.json` from `pages/BIBLIOGRAPHY.md` |
| `orchestrators/export_agent_data.py` | Generate `data/software.json`, `data/people.json`, `data/organizations.json`, and `data/claims.json` |
| `orchestrators/build_resume.py` | Generate `data/resume.json`, a no-JavaScript semantic HTML CV, plaintext variants, verified PDF, and `resume/verify.html` |
| `orchestrators/generate_og_images.py` | Generate `og-*.jpg` Open Graph previews with live counts from `data/current-counts.json` (`--check` validates against `data/og-image-counts.json`) |
| `orchestrators/sync_paired_publications.py` | Dry-run/apply checker for paired GitHub release + Zenodo DOI publications |
| `orchestrators/check_zenodo_uncataloged.py` | Report Zenodo candidates that need a reviewed bibliography or software decision |
| `orchestrators/audit_publication_skills.py` | Validate publication `SKILL.md` coverage, frontmatter, instructions, and canonical-link hygiene |
| `orchestrators/audit_paper_docs.py` | Read-only completeness/evergreen check for `papers/*/README.md` and `AGENTS.md`: required sections, manifest ownership, counts signposts, no hardcoded repository totals (`--check`, `--json`) |
| `orchestrators/build_domain_pages.py` | Generate `domains.html`, `domain-*.html`, `synergetics.html`, and `pages/DOMAINS.md` |
| `orchestrators/generate_pillar_pages.py` | Generate the 5 high-authority pillar content explainers with FAQ and defined-term schemas |
| `orchestrators/build_work_covers.py` | Generate and verify per-work 384x202 WebP cover thumbnails (`assets/work-covers/*.webp`, `data/work-covers-manifest.json`) |
| `orchestrators/build_paper_media.py` | Generate per-folder cover page and highlight figures plus `social/images/manifest.json` (`--apply`/`--check`, repeatable `--folder`) |
| `orchestrators/build_paper_bundles.py` | Generate per-work `bundle.json`, `SOCIAL.md`, plain-text post, aggregate `data/social-bundles.json`, and `social/README.md` |
| `orchestrators/sync_paper_editions.py` | Audit local PDF versions and download missing reviewed remote primaries with checksum/size receipts (`--apply`, `--online`) |
| `orchestrators/post_social.py` | Dry-run-first delivery of an approved bundle to Bluesky/Mastodon; LinkedIn and X remain manual |
| `orchestrators/build_work_pages.py` | Generate `works/index.html` and one HTML landing page per bibliography row (with covers and SVG graphical abstracts) |
| `orchestrators/build_video_pages.py` | Generate `videos/index.html`, one HTML landing page per YouTube video, and `data/videos.json` |
| `orchestrators/fetch_video_transcripts.py` | Optional caption-cache fetcher: YouTube captions → `data/video-transcripts/*.txt` |
| `orchestrators/build_evidence_page.py` | Generate `evidence.html` and `pages/EVIDENCE.md` from `data/claims.json` |
| `orchestrators/build_catalog.py` | Generate `catalog.html` and `data/catalog.json` with Schema.org DataCatalog metadata |
| `orchestrators/build_updates_page.py` | Generate `updates.html` from `CHANGELOG.md` |
| `orchestrators/build_github_readme.py` | Render `.github/README.md` from `README.md` with `../`-relocated link targets — GitHub resolves a README's relative links against its own directory, and `.github/README.md` outranks the root one |
| `orchestrators/build_search_index.py` | Generate `search-index.json` for site and agent discovery |
| `orchestrators/build_exports_page.py` | Generate `exports.html` HTML hub for citation/JSON exports |
| `orchestrators/build_sitemap.py` | Generate index-priority `sitemap.xml` (hubs + works + citation exports) |
| `orchestrators/indexnow_urls.py` | Emit filtered IndexNow URL list from sitemap policy |
| `orchestrators/gsc_followup_preflight.py` | Local + live preflight before manual GSC follow-up; writes `data/gsc-followup-checklist.json` |
| `orchestrators/submit_indexnow.py` | Bulk IndexNow POST for index-priority URLs (`--list-urls`, `--dry-run`) |
| `orchestrators/validate_repo.py` | Validate generated files, JSON-LD, metadata, sitemap targets, local links, and count consistency |
| `orchestrators/sync_scholar_metrics.py` | Propagate `data/scholar-snapshot.json` to hand-maintained surfaces |
| `orchestrators/record_scholar_observation.py` | Record an operator-attested direct authenticated Scholar observation: update `data/scholar-snapshot.json` (history-superseding) and write its SHA-256-bound receipt together (`--dry-run`, `--check`) |
| `orchestrators/extract_paper_texts.py` | Extract full text and embedded images from paper PDFs; optional PyMuPDF provides image extraction, while base `pypdf`/system `pdftotext` remain text fallbacks |
| `orchestrators/generate_citation_cff.py` | Reconcile paper CITATION.cff (CFF 1.2.0): titles/authors from `pages/BIBLIOGRAPHY.md`, canonical/artifact DOI roles from `metadata.json`, and other hand-maintained fields preserved |
| `orchestrators/deploy_seo_security.py` | Idempotent deployment of CSP, rel-me, and hreflang tags to indexable HTML pages |
| `data/youtube_personal.json` | Cached export (personal channel) |
| `data/youtube_institute.json` | Cached export (institute channel) |
| `tests/test_youtube_fetcher.py` | Unit tests for fetcher parsing and normalization |
| `tests/test_count_consistency.py` | Unit tests for volatile-count drift detection |

Other orchestrators (external links, sitemap, visual QA, GitHub inventory, etc.) are listed in [GENERATED.md](../GENERATED.md) and [`data/generated-manifest.json`](../data/generated-manifest.json).

The executable local write/check order lives in
[`src/generation_plan.py`](src/generation_plan.py); do not introduce a second
hand-maintained command matrix. Commands own CLI parsing and entry-point I/O,
while reusable policy belongs in shared modules. See
[`development.md`](../docs/operations/development.md) and
[`regeneration.md`](../docs/operations/regeneration.md) for configuration owners,
ordered passes, and cache/failure boundaries. The read-only manuscript command
delegates its source checks to [`src/manuscript_validation.py`](src/manuscript_validation.py).

## Agent inspection

`orchestrators/agent.py status --json` reports local observations without
certifying validation; `plan --json` emits ordered writer/check argv from the
canonical plan. See [the interface guide](../docs/operations/agent-interface.md).
Do not introduce another registry or run writers from this inspection surface.

## Imports and the package bootstrap

All legacy flat modules in `src/` are imported through the `docxology_tools`
package: `from docxology_tools.report_paths import latest_report`. The
package's `__init__.py` is the single canonical bootstrap — it owns the one
`sys.path` setup (putting `code/src` and `code/orchestrators` on the path) and
exposes flat modules lazily as `docxology_tools.<module>` and aliases the
flat/dotted names when each module loads. Importing the package does not import
the whole library tree. Beyond the entry-point locate below, keep path setup
in this bootstrap.

Entry points carry only a three-line locate that makes the package itself
importable (the package does everything else):

```python
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
```

Rules:

- Import flat `src/` modules only as `docxology_tools.<module>` (or
  `from docxology_tools import <module>`); never import them flat.
- Name-level re-exports are deliberately not offered — the flat modules have
  colliding public names (`load_json` in both `youtube_fetcher` and
  `resume_data`, `REPO_ROOT` in six modules). Import the module, take names
  from it.
- Orchestrator scripts are not package members: they stay flat
  (`from build_sitemap import sitemap_locs`), which works because the
  bootstrap puts `code/orchestrators` on the path.
- `src/seo_invariants.py` imports orchestrator modules lazily inside its
  functions; keep it that way so package init never depends on entry-point
  import order.

## Public API (`youtube_fetcher`)

- `run_yt_dlp(url: str, mode: str = "full", timeout: int = 600) -> list[str]` — JSONL lines from `yt-dlp`.
- `parse_jsonl(lines: list[str]) -> list[dict]` — require every nonblank line to be a JSON object; malformed output fails the tab rather than being skipped.
- `normalize_video(raw: dict, channel_id: str) -> dict | None` — canonical video dict or `None` if no `upload_date`.
- `fetch_tab(channel_url: str, tab: str, channel_id: str, mode: str) -> list[dict]` — one tab (`videos` / `streams` / `shorts`); malformed or noncanonical records fail the tab.
- `fetch_channel_result(channel_url: str, channel_id: str) -> ChannelFetchResult` — all tabs, deduped and sorted with explicit completion/failure detail; cache writers must require `complete`.
- `save_json(videos: list[dict], channel_url: str, channel_id: str, output_path: Path) -> None` — write envelope with `meta` + `videos`.
- `load_json(path: Path) -> dict | None` — read existing export.

## Generated discovery layer

Use [GENERATED.md](../GENERATED.md) as the exhaustive rebuild matrix. Dependency order:

1. Bibliography edits — `export_bibliography.py`, then `code/orchestrators/sync_publications_html.py --apply`, then work/domain/search/feed/sitemap exports. Use the declared regeneration plan for the full ordered passes.
2. Software catalog edits — `code/orchestrators/sync_software_html.py --apply`, `export_agent_data.py`, then domain/search/catalog exports.
3. YouTube metadata edits — `build_video_pages.py`, then search/catalog/sitemap exports; run `fetch_video_transcripts.py` first only when refreshing cached caption text.
4. Claims-only edits — `export_agent_data.py`, then evidence/catalog/search exports.
5. Resume/CV exports — `build_resume.py --all` after changing `resume/source.json`, bibliography/software data, Scholar snapshot, or claim data.
6. Paired GitHub + Zenodo publication checks — `sync_paired_publications.py` writes a dry-run report by default; use `--apply` only for strong pairs.
7. Zenodo-only publication intake — review `check_zenodo_uncataloged.py` candidates and follow the [curation runbook](../docs/operations/publication-sync.md#zenodo-only-publications) before regeneration.
8. Changelog or manifest changes — `build_updates_page.py` / `build_generated_manifest.py`.
9. Freshness and QA — reports under [`reports/`](../reports/); triage bot-protection before copy changes.
10. Health gate — `validate_repo.py` (includes count-consistency, publication-skill, and SEO checks).

## Tests

Use the [validation sequence](../docs/operations/development.md#verification-sequence) for core, browser, and full-suite checks.

## Maintenance

Requires `yt-dlp` on `PATH` for live fetches. Static site copy lives at the repo root and under `pages/`; keep counts aligned with `pages/BIBLIOGRAPHY.md` and `papers/README.md` per root [AGENTS.md](../AGENTS.md) learned facts.

The [timeline contract](../works/years/README.md) lists the source, consumer scripts and checks. Update both the generation plan and generated manifest inputs when adding a consumer.
