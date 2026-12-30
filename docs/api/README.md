# API reference — docxology

This directory documents the executable generation and verification interfaces
of the public research index. The site content is generated from structured
inputs under `data/` and `pages/` by orchestrators in `code/orchestrators/`,
using shared modules in `code/src/`. Maintain the [pipeline stage map](index.md)
by hand. The [compliance profile](../../compliance_profile.yaml) runs the
[API index test](../../tests/test_repository_standard.py) to check the listed
orchestrator paths and the input and output roles of the catalog and public-source
review commands. The repository validator checks local links.

## Environment and gates

```bash
uv sync --locked
uv run --no-sync python3 -m pytest -q tests/test_repository_standard.py::test_api_index
uv run --no-sync python3 code/orchestrators/validate_repo.py
uv run --no-sync python3 -m pytest -q -m "not browser and not manuscript_render" -n auto --dist loadfile
uv run --group lint ruff check code
```

- [`index.md`](index.md) indexes the Python modules and orchestrator/script
  entry points with inputs and outputs.
- Catalog/source tables live in `data/*.json`; generated discovery outputs
  include `search-index*.json`, `sitemap.xml`, `llms.txt`, `exports/`, work and
  domain pages, and paper bundles under `papers/`.
- Rebuild order, cache inputs and no-write checks are declared in
  `code/src/generation_plan.py` and documented in
  [`../operations/regeneration.md`](../operations/regeneration.md);
  [`../../GENERATED.md`](../../GENERATED.md) is the exhaustive orchestrator-to-output
  matrix.
- Inspection is offline through
  `uv run --no-sync python3 code/orchestrators/agent.py status --json` and
  `plan --json` (see [`../operations/agent-interface.md`](../operations/agent-interface.md)).

See the [documentation index](../README.md) for runbooks and the
[development guide](../operations/development.md) for source authority and
boundaries.

[Publication navigation](../../works/years/README.md) documents the review index columns, generated routes and checks for the publication pages.
