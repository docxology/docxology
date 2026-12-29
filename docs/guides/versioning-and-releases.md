# Versioning and releases

Use the CalVer edition `YYYY.MM.DD.N` from the
[current release record](../releases/README.md#version-scheme).
Match it against `project.version` in [pyproject.toml](../../pyproject.toml),
the version fields in [CITATION.cff](../../CITATION.cff) and
[codemeta.json](../../codemeta.json), and the newest versioned release heading
in the [changelog](../../CHANGELOG.md). Dated maintenance entries and the
Unreleased section can precede that heading.

Before release, regenerate derived documentation, run tests, and add release
notes under `docs/releases/`. Preserve older release records. Tag only with
maintainer authorization. Never move or delete tags or minted DOIs.
