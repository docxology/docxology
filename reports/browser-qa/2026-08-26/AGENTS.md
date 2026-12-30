# AGENTS.md — `reports/browser-qa/2026-08-26/`

One dated run of the repository's browser QA suite: `manifest.json` is the run's
record, produced by `code/orchestrators/browser_qa.py` (Playwright) on 2026-08-26
against commit `5c25de20`. The manifest records 7 of 7 checks passing over
progressive enhancement, interaction, responsive, and CSP-adjacent runtime
behavior — read it for the exact scope, counts, and commit rather than trusting
this summary.

- This manifest describes its original run. Preserve the recorded results and run the suite again for current evidence.
- The series contract is in [`../AGENTS.md`](../AGENTS.md); report retention and
  what reaches the deployed site projection are covered in
  [`../../AGENTS.md`](../../AGENTS.md). Older dated runs stay in the repository but
  are dropped from the Pages projection.
- The interactive-layer behavior this suite exercises is specified in
  [`../../../docs/operations/site-runtime.md`](../../../docs/operations/site-runtime.md);
  a screenshot or manifest here is not a live check of the current site.

Use [the recorded manifest](manifest.json) for this date. For a fresh capture, consult [browser_qa.py](../../../code/orchestrators/browser_qa.py) and the [series rules](../AGENTS.md).
