# AGENTS.md — `reports/browser-qa/2026-09-30/`

One dated run of the browser QA suite: `manifest.json` records 7 of 7 checks passing
over progressive enhancement, interaction, responsive layout, and CSP-adjacent runtime
behaviour — the manifest's own `scope` field — produced by the Playwright-based
`code/orchestrators/browser_qa.py`. Read the manifest for the check names and details rather
than trusting this summary.

- The manifest records the tree the run was taken against:
  `generated_at` 2026-09-30T04:45:39Z, `source_commit` `ba2fd036` and
  `source_worktree_clean` true.

- The seven checks are the same seven the other runs in this series record.
- The manifest records the run only. Do not hand-edit results; re-run the suite to produce a new
  dated folder.
- The series contract is in [`../AGENTS.md`](../AGENTS.md); repository rules are in
  [`../../AGENTS.md`](../../AGENTS.md).

Use [the recorded manifest](manifest.json) for this date. For a fresh capture, consult [browser_qa.py](../../../code/orchestrators/browser_qa.py) and the [series rules](../AGENTS.md).
