#!/usr/bin/env python3
"""Build and verify same-folder posting-media bundles for archived papers."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.generated_outputs import (  # noqa: E402
    UnsafeGeneratedOutputPathError,
)
from docxology_tools.paper_media import (  # noqa: E402
    PaperMediaError,
    build_paper_media,
    check_paper_media,
    iter_paper_media_plans,
    preview_lines,
    selected_paper_folders,
)


def main(argv: list[str] | None = None, *, repo_root: Path = REPO_ROOT) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--apply",
        action="store_true",
        help="Write generated images and manifests (default is a read-only preview)",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="Verify exact manifest/image bytes and hashes without writing",
    )
    parser.add_argument(
        "--folder",
        action="append",
        default=None,
        metavar="NAME",
        help="Restrict to one paper folder (repeatable; accepts papers/NAME/)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Rewrite planned files even when their current bytes already match",
    )
    args = parser.parse_args(argv)
    if args.check and args.force:
        parser.error("--force cannot be combined with --check")

    root = repo_root.resolve()
    folders = args.folder
    try:
        if args.check:
            errors = check_paper_media(root, folders)
            if errors:
                print(
                    "Stale or invalid paper media:\n- " + "\n- ".join(errors[:20]),
                    file=sys.stderr,
                )
                raise SystemExit(1)
            count = len(selected_paper_folders(root, folders))
            print(f"checked {count} paper media bundle(s)")
            return
        if args.apply:
            manifests, written = build_paper_media(root, folders, force=args.force)
            image_count = sum(len(manifest["images"]) for manifest in manifests)
            print(
                f"built {len(manifests)} paper media bundle(s) "
                f"({image_count} image(s); {written} file(s) updated)"
            )
            return
        folder_count = 0
        image_count = 0
        for plan in iter_paper_media_plans(root, folders):
            for line in preview_lines(root, (plan,)):
                print(line)
            folder_count += 1
            image_count += plan.image_count
        print(
            f"preview: {folder_count} paper media bundle(s), "
            f"{image_count} image(s); no files written (use --apply)"
        )
    except (PaperMediaError, UnsafeGeneratedOutputPathError) as exc:
        print(f"paper media: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
