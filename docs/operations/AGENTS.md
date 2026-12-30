# AGENTS.md — `docs/operations/`

The operating runbooks, with [`development.md`](development.md) as the entry point for
source authority, configuration ownership, and verification boundaries;
[`maintenance-log.md`](maintenance-log.md) is the historical record rather than a
procedure.

- These describe procedures, and some of them cannot be executed from a checkout: the
  publication-sync and Google Search Console runbooks need network access or a signed-in
  browser. Read a runbook before promising it can be automated.
- After changing a generated surface, the ordered pipeline matters — the authoritative
  plan is `uv run python3 code/orchestrators/regenerate_all.py --list`, and
  `GENERATED.md` is the output matrix. Do not maintain a second list here.
- `validate_repo.py` checks local link targets in Markdown and HTML. Verify changed procedures against their command help, implementation, or CI workflow.

Docs-tree guide: [`../AGENTS.md`](../AGENTS.md).

When a route changes, update the [layout map](README.md#repository-layout) and test the deployed address as well as its source. Follow [settle](settle.md) for generated controls.
