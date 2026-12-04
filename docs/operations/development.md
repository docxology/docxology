# Development, configuration, and source authority

docxology is a public archive and a static website generated from curated sources
and dated public observations. GitHub Pages serves the bounded web projection;
Python commands maintain the checked-in HTML, data, reports, and release
controls. No application server or live API access is required to browse the
published catalog.

This guide describes ownership and workflow. The exact output matrix is
[`GENERATED.md`](../../GENERATED.md), the executable order is
[`generation_plan.py`](../../code/src/generation_plan.py), and the unfinished
work is [`TODO.md`](backlog.md).

## Source and projection

```mermaid
flowchart TD
  S[Curated sources and dated observations] --> P[Shared parsers and policies]
  P --> O[Thin command entry points]
  O --> G[Checked-in HTML, datasets, and reports]
  G --> V[Local checks and required browser checks]
  V --> A[Bounded Pages artifact]
  A --> D[Commit-bound deployment and live receipts]
  D --> H[Explicit visual review and release attestation]
```

The diagram describes the dependency and review sequence, not proof that every
stage has run for the current checkout. Inspect the current candidate's receipts
before reporting its status.

| Source or policy | Owned projection | Boundary |
| --- | --- | --- |
| [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md), [`data/work-identifiers.json`](../../data/work-identifiers.json), and [reviewed publication history](../../data/work-publication-history.json) | Citation exports, work records, permanent work pages, and [publication-year archives](../../works/years/) | Preserve registered identities when correcting titles or dates. Use the intake runbook to review source evidence before changing curated rows. |
| [`pages/SOFTWARE.md`](../../pages/SOFTWARE.md) and [`data/software-project-media.json`](../../data/software-project-media.json) | Curated catalog and [`software/` project profiles](../../data/software-project-pages-manifest.json) | The cached [GitHub inventory](../../data/github-repositories.json) supplies repository facts and candidates for separate catalog review. Project visuals require source, rights, and byte evidence. |
| [`papers/`](../../papers/) | Source PDFs, extracted text, folder documentation, paper pages | Literal extraction text and archived source bytes need source custody; availability is not a license or scientific replication claim |
| [`data/scholar-snapshot.json`](../../data/scholar-snapshot.json) and its [`receipt`](../../data/scholar-verification-receipt.json) | Snapshot-backed claim and CV metrics | Revisions require direct authenticated observation and an exact snapshot hash; [`record_scholar_observation.py`](../../code/orchestrators/record_scholar_observation.py) writes both files together |
| [`resume/source.json`](../../resume/source.json) and [declared public data inputs](../../code/src/resume_data.py) | Structured, HTML, plaintext, and PDF CV | [CV release checks](cv-release.md) cover provenance, privacy, and rendered output. |
| [`data/artworks.json`](../../data/artworks.json) and cached YouTube data | Gallery/video indexes and generated detail pages | Compact browser indexes are projections; externally hosted media remains subject to provider availability |
| [`CHANGELOG.md`](../../CHANGELOG.md) | Updates page | Completed public maintenance; current unfinished work stays in TODO |
| [`docs/manuscript/`](../manuscript/README.md) | Repository-methods narrative | Structural manuscript validation does not render or publish a research paper |

## Thin orchestration

`code/orchestrators/` supplies runnable commands, argument handling, and
entry-point-specific I/O. `code/src/` contains shared parsing, identity,
rendering, provenance, and validation policies. Import shared modules through
[`docxology_tools`](../../code/src/docxology_tools/__init__.py); its bootstrap
owns the compatibility path setup. Avoid adding a second bootstrap, duplicating
a parser in a new command, or creating another hand-maintained generator list.

Local writers and their no-write checks are declared together in the generation
plan. Some dependencies need a later ordered pass, such as counts/software and
domain/work enrichment. A successful skipped write is not validation: cached
input fingerprints are local optimization state, while no-write checks remain
the authority. Use the [regeneration runbook](regeneration.md) for local passes,
cache invalidation, and interrupted-run behavior; use [settle.md](settle.md) for
landing and binder ordering, especially after committing new dated evidence.

```mermaid
flowchart LR
  T[pyproject.toml and uv.lock] --> C[Runnable orchestrator commands]
  B[docxology_tools import bootstrap] --> P[Shared parsers and policies]
  P --> C
  G[generation_plan.py writers and checks] --> C
  S[Authored sources and cached observations] --> C
  C --> O[HTML data and reports]
  O --> N[Native page links]
  O --> J[Progressive browser modules]
  A[Templates site_nav.py and cache sources] --> O
  O --> V[Independent no-write and browser checks]
```

The diagram names actual source owners. It is not a new configuration layer or
an execution receipt. Fetch commands, local generation, browser acceptance, and
publication keep separate responsibilities.

## Configuration ownership

Configuration is deliberately split by concern. Read the owning source before
changing behavior; a CLI override does not justify relaxing a repository gate.

| Concern | Authority | How to change or inspect it |
| --- | --- | --- |
| Python/dependency/lint runtime | [`.python-version`](../../.python-version), [`pyproject.toml`](../../pyproject.toml), [`uv.lock`](../../uv.lock) | `uv >= 0.13.5`, `uv sync --locked --python 3.15`; Pillow 13 wheels; optional `browser-qa` and `pdf-extraction` extras; lint group for Ruff |
| Ordered local generation and checks | [`generation_plan.py`](../../code/src/generation_plan.py) | `uv run python3 code/orchestrators/regenerate_all.py --list`; inspect its `--help` for diagnostic passes and cache controls |
| Sitemap promotion and canonical routes | [`sitemap_policy.py`](../../code/src/sitemap_policy.py), [`CNAME`](../../CNAME) | Edit policy/source, regenerate, and run SEO invariants; retain apex and permanent work URLs |
| Shared navigation, head assets, and cache tags | [`site_nav.py`](../../code/src/site_nav.py), [`code/templates/`](../../code/templates/) | Change source tags and hand-authored consumers together, then rebuild and check rendered pages |
| Browser caching and transfer bounds | [`sw.js`](../../sw.js) | Version shell changes; preserve timeout/size/error contracts and exercise real browser cases |
| Ordinary CI artifact budget | [`artifact_budget.py`](../../code/src/artifact_budget.py) | The declared budget is separate from the artifact builder's warning/hard ceilings; inspect the [artifact policy](github-pages-artifact.md) |
| Report dating, discovery, and retention | [`report_paths.py`](../../code/src/report_paths.py), [retention runbook](report-retention.md) | Keep dated evidence distinct from evergreen docs; pruning is a separate reviewed operation |
| Test selection and prerequisites | Registered markers in [`pyproject.toml`](../../pyproject.toml), runner policy in [`conftest.py`](../../code/tests/conftest.py) | Selected tests must execute; use `-m` for an explicit smaller suite; browser prerequisites are checked once per worker |
| Lighthouse raw diagnostics | `DOCXOLOGY_LIGHTHOUSE_REPORT_DIR`, [Lighthouse tests](../../code/tests/test_lighthouse_budgets.py) | Point at a private temporary output directory; preserve scores and enforced floors separately from aspirational targets |
| Candidate deployment binding | [`verify_live_site.py`](../../code/orchestrators/verify_live_site.py) | `--expected-commit` and `--deployment-run-id` bind fresh checks to a clean exact candidate; `--output` keeps the receipt outside source artifacts |
| Repository manuscript | [`config.yaml`](../manuscript/config.yaml), [`SYNTAX.md`](../manuscript/SYNTAX.md) | Paths bind to this repository; local validation checks structure, citations, references, and figure files |

Public-source fetches may use authenticated environment credentials, but those
credentials are not public configuration. Keep tokens out of committed files,
URLs, logs, and evidence snapshots. Source observations cannot authorize account
changes, communications, or publication decisions.

## Verification and evidence

### Environment binding through an admission wrapper

An enclosing workspace tool may run its own `uv` environment. Its
`UV_PROJECT_ENVIRONMENT` value can be inherited by the admitted child, even when
that child's working directory is this repository. Set the binding inside the
child command, after admission, so the declared project extras remain available:

```bash
env UV_PROJECT_ENVIRONMENT="$PWD/.venv" VIRTUAL_ENV="$PWD/.venv" \
  uv run --no-sync python3 code/orchestrators/agent.py status --json
```

Run this from the repository root after qualified environment setup. Inspect
`sys.prefix` and `sys.base_prefix` in the same admitted runtime before source
work; both must resolve on GitVault in a managed GitVault workspace. Keep its
cache and temporary-directory bindings external. A wrapper's manager
environment is not evidence that this project's browser or rendering extras
are installed.

### Verification sequence

Run commands from the repository root. After a source change, rebuild its
declared projections, inspect the diff, then validate the generated layer:

```bash
uv run python3 code/orchestrators/regenerate_all.py --validate
uv run python3 -m pytest code/tests -q -m "not browser and not manuscript_render" -n auto --dist loadfile
uv run --group lint ruff check code
```

Review and stage specific new public files before final validation. Report
discovery and the Pages projection use the Git index. A new dated report can
change catalog, discovery, search, and manifest outputs, so repeat regeneration
after staging. Check for new report files if the UTC date changes during a
maintenance session. For a large route addition, check the projected byte count
before the full gate using `build_pages_artifact.py --check-size-only`.

The pytest command above explicitly selects the core suite. Deselected browser and
native-render tests are outside that command's evidence. Default pytest
selection includes **every test** and requires all declared runtimes. Skips
during collection, fixture setup, or execution fail the run, including reports
from parallel workers. Unknown markers and invalid pytest configuration fail.

Install the full environment and provide the pinned template inputs from the
[manuscript rendering guide](../manuscript/README.md). Install Lighthouse
13.4.1 on `PATH` as a separate setup step; tests never download it. For a full
run with parallel independent tests and uncontended performance measurements:

```bash
uv sync --locked --all-extras --group lint
uv run --no-sync playwright install chromium
# Set DOCXOLOGY_TEMPLATE_ROOT and DOCXOLOGY_TEMPLATE_PYTHON as documented.
uv run --no-sync python3 -m pytest code/tests -q -m "not lighthouse" -n 4 --dist loadfile
uv run --no-sync python3 -m pytest code/tests -q -m lighthouse
```

These two marker selections are disjoint and cover the complete collection.
Alternatively, `uv run --all-extras python3 -m pytest code/tests -q` selects
everything serially. Browser tests retain fresh contexts and mutable site
copies. The [Pages deployment workflow](github-pages-artifact.md) runs core
checks in parallel and calls browser acceptance. That job uses two interaction
workers and then runs Lighthouse serially. The full local command exercises
the native manuscript integration with its explicit external toolchain inputs.
The hosted site jobs deselect that integration.

The session fixture automatically bounds Git discovery at each worker's
temporary root. Non-repository fixtures cannot inherit the SSD manager repo;
repositories initialized inside a fixture remain discoverable. Keep external
`TMPDIR`, `UV_CACHE_DIR`, and `PLAYWRIGHT_BROWSERS_PATH` bindings on GitVault.
After installing the full environment, `UV_NO_SYNC=1` preserves its extras
through a `settle.py --tier full` run; its pytest step selects everything.

Regeneration writes checked-in artifacts; `--list` previews the plan without
running it. Publication requires the clean payload/control-tail sequence in
[`settle.md`](settle.md); editing documentation alone does not exempt downstream
search, manifest, or source-hash consumers from freshness checks.

For manuscript edits, run
`uv run python3 code/orchestrators/validate_manuscript.py`. For interactive
changes, install the browser extra and run the mandatory checks in
[`site-runtime.md`](site-runtime.md). For source refreshes, use
[`evidence-refresh.md`](evidence-refresh.md); network data collection is separate
from local regeneration.

Report local tests, hosted CI, deployed byte/route checks, and visual review
separately. A SHA-256 match proves byte identity for the checked object, not
complete source extraction, universal runtime behavior, or scientific validity.
Targeted deployed checks do not establish every hosted body. Human visual
sign-off and full release attestation require their own records, described in
[`release-integrity.md`](release-integrity.md).
