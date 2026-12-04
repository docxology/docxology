# CV release

Edit CV-specific records in [`resume/source.json`](../../resume/source.json).
The [CV input manifest](../../code/src/resume_data.py) also binds the public
works and software exports, Scholar snapshot, claims ledger, and GitHub
inventory. Correct those records at their owning source and regenerate their
exports before building the CV. Rebuild the generated JSON, plaintext,
semantic HTML, verification metadata, and PDF together.

```bash
uv run python3 code/orchestrators/build_resume.py --all
uv run python3 code/orchestrators/build_resume.py --check
uv run python3 code/orchestrators/regenerate_all.py --validate
```

[`resume/verify.html`](../../resume/verify.html) lists the source manifest,
output hashes, and artifact links. `build_resume.py --check` compares the current
source-rendered outputs with the tracked files. The repository validator also
runs public-integrity checks. Public CV artifacts must not contain local filesystem paths, secrets, or
unsafe URL schemes. Source notes should describe public provenance without
exposing the operator's checkout or download directories.

Retain explicit uncertainty: dated affiliations, ongoing work, stealth records,
and snapshot metrics must not be rewritten as current verified claims without a
fresh primary source. Use `data/claims.json` and `data/scholar-snapshot.json` for
the evidence boundary.
