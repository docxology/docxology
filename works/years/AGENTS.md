# AGENTS.md — `works/years/`

Follow the [work page rules](../AGENTS.md). The [archive generator](../../code/orchestrators/build_work_years.py) owns the HTML. Preserve year paths, `work-<citation_key>` anchors and the publication date precision.

For a timing correction, verify the [release source](README.md#edition-vii-timeline), change [the timeline](../../data/review-2026.tsv) and review the expected digest in [the regression test](../../code/tests/test_review_2026.py). Match the original key, including distinct versions with similar titles. Regenerate managed outputs using [the ordered plan](../../code/src/generation_plan.py).

Run these checks from the repository root.

```sh
uv run python3 code/orchestrators/regenerate_docs.py --check
uv run python3 code/orchestrators/build_work_years.py --check
uv run python3 code/orchestrators/build_work_pages.py --check
uv run python3 -m pytest -q code/tests/test_review_2026.py code/tests/test_build_work_years.py
```

Inspect a first, middle and last publication in the year list and on the matching work pages. Confirm the accessible name, clock, destination and keyboard focus on a narrow screen.
