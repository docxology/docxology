# Verification — docxology

Run the full suite from a clean checkout after installing the
[verification prerequisites](operations/development.md#verification-sequence).

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` collects `code/tests/` and `tests/` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | Check the [API index](api/README.md#environment-and-gates) and run `uv run python3 code/orchestrators/validate_repo.py` for local links |
| Versioning | Compare the [current CalVer edition](releases/README.md#version-scheme) with the [metadata and versioned changelog entry](guides/versioning-and-releases.md) |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
