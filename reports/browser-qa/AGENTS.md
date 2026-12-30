# AGENTS.md — `reports/browser-qa/`

The browser QA series: one `YYYY-MM-DD/` folder per run, each holding a `manifest.json`
that records the checks, their outcome, the tool (Playwright), and — in the later runs —
the source commit and whether the worktree was clean. The suite itself is
`code/orchestrators/browser_qa.py`.

- Refresh by writing a separate run with the browser QA script.
- Read the manifest for scope and counts. The runs differ in what they record — the
  earliest two do not name a source commit — so compare runs by their manifests, not by
  their dates alone.
- Each dated folder includes a guide linking to that run’s manifest.

Report policy and retention: [`../AGENTS.md`](../AGENTS.md); repository rules:
[`../../AGENTS.md`](../../AGENTS.md).

Use the [browser acceptance workflow](../../.github/workflows/browser-qa.yml) for current PR coverage. Keep run-specific observations beside their original manifests.
