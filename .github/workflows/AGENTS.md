# AGENTS.md — `.github/workflows/`

The Actions workflows: `validate.yml` (the correctness gate —
`code/orchestrators/validate_repo.py` plus the Python suite), `pages.yml` (Pages
deploy), `browser-qa.yml`, `freshness.yml`, `live-verify.yml`, and
`indexnow-on-push.yml`.

- `validate.yml` is the gate to reproduce locally: `uv run python3
  code/orchestrators/validate_repo.py`, `uv run --extra pdf-extraction python3 -m
  pytest -q -m "not browser and not manuscript_render"`, and
  `uv run --group lint ruff check code`. The workflow file itself is the authority on
  the current commands and runtime pins.
- The network-dependent workflows (freshness, live verification, IndexNow promotion)
  cannot be reproduced offline; they leave dated evidence under `reports/`.
- Secrets are configured in GitHub, never in the repository.

Repository rules: [root guide](../../AGENTS.md).

Check the webhook and browser jobs alongside the generated-site checks. For publication changes, verify both the pull request revision and the integrated revision before relying on the Pages deployment.
