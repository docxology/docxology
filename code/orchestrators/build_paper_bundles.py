#!/usr/bin/env python3
"""Compose and verify social posting bundles for every catalogued work."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.paper_bundles import (  # noqa: E402
    apply_bundles,
    compose_outputs,
    drift_paths,
)


def _relative_paths(outputs, root: Path, limit: int = 20) -> list[str]:
    return [path.relative_to(root).as_posix() for path in list(outputs.files)[:limit]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--apply",
        action="store_true",
        help="Write rendered bundles atomically, changing only stale files",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="Compare rendered bundles with disk and exit 1 on drift",
    )
    parser.add_argument(
        "--folder",
        action="append",
        default=[],
        metavar="NAME",
        help="Limit to one paper folder (repeatable; accepts a folder name or papers/ path)",
    )
    parser.add_argument(
        "--work",
        action="append",
        default=[],
        metavar="CITATION_KEY",
        help="Limit to one work by citation key (repeatable)",
    )
    args = parser.parse_args()
    folders = tuple(args.folder)
    works = tuple(args.work)
    try:
        if args.check:
            outputs = compose_outputs(REPO_ROOT, folders=folders, works=works)
            drift = drift_paths(REPO_ROOT, outputs)
            if drift:
                raise SystemExit(
                    "Stale or missing social bundles:\n- " + "\n- ".join(drift[:20])
                )
            print(
                f"checked {outputs.bundle_count} bundle(s) "
                f"across {len(outputs.files)} file(s)"
            )
            return
        if args.apply:
            written, outputs = apply_bundles(REPO_ROOT, folders=folders, works=works)
            print(
                f"built {outputs.bundle_count} bundle(s) "
                f"across {len(outputs.files)} file(s); {written} updated"
            )
            return
        outputs = compose_outputs(REPO_ROOT, folders=folders, works=works)
    except ValueError as exc:
        parser.error(str(exc))
    print(
        f"preview: {outputs.bundle_count} bundle(s) "
        f"across {len(outputs.files)} file(s); pass --apply to write"
    )
    if outputs.bundle_count and not outputs.files:
        print(
            "selected work(s) are aggregate-only; run without filters to refresh "
            "data/social-bundles.json"
        )
    for relative in _relative_paths(outputs, REPO_ROOT):
        print(f"  {relative}")
    if len(outputs.files) > 20:
        print(f"  ... {len(outputs.files) - 20} more")


if __name__ == "__main__":
    main()
