# API reference — docxology

This directory documents the executable generation and verification interfaces
of the public research index. The site content is generated from structured
inputs under `data/` and `pages/` by orchestrators in `code/orchestrators/`,
using shared modules in `code/src/`. This reference is maintained by hand for
the pipeline stage map; it is validated for local links and release metadata by
`code/orchestrators/validate_repo.py`.

## Environment and gates

```bash
uv sync --locked
uv run --no-sync python3 code/orchestrators/validate_repo.py
uv run --no-sync python3 -m pytest code/tests -q -m "not browser and not manuscript_render" -n auto --dist loadfile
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
