#!/usr/bin/env python3
"""Assemble the bounded static artifact deployed to GitHub Pages.

The repository is the canonical archive, while Pages is the navigable web
projection. Paper-extracted image binaries and visual-QA screenshot binaries
remain in GitHub for provenance but are not duplicated into the Pages artifact;
generated paper pages point to their GitHub source image URLs and visual-QA
manifests retain repository-relative paths plus SHA-256 digests. Superseded
dated reports are a third projection-only omission class: a top-level
``reports/<family>_<YYYY-MM-DD>`` receipt strictly older than the newest
receipt of its family, and whole dated screenshot sets under
``reports/visual-qa/``, ``reports/browser-smoke/``, and ``reports/browser-qa/``
older than that parent's newest date, stay committed in Git but leave the
Pages projection; a report cited from a published page or data file is never
omitted. Historical paper full-text variants (``full_text_before_*``,
``full_text_r2052``, ``full_text_r2061``, ``full_text_v0.1``) are omitted only
where the same paper folder retains ``full_text.md``. When the media plane
declares both a base URL and ``full_text: true``, that current
``papers/<folder>/full_text.md`` is routed to the media plane and recorded in
``media_plane.text_files``; otherwise it stays in the Pages projection. Only
reviewed current paper PDFs are routed to the media plane; historical editions
stay in Git source custody. Reviewed supporting Office sources also remain in Git and use pinned
archive links after exact byte and local-reference checks. Assembly and size
projection use the same selected paths. This keeps the site below GitHub's documented 1 GB published-site cap
without removing source data from the repository.
"""

from __future__ import annotations

import argparse
import hashlib
import functools
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterable
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
from docxology_tools import release_controls  # noqa: E402
from docxology_tools.release_evidence import is_ephemeral_release_evidence_path  # noqa: E402
from docxology_tools import report_references  # noqa: E402
from docxology_tools.paper_artifacts import (  # noqa: E402
    is_current_paper_full_text,
    media_plane_base,
    media_plane_full_text_enabled,
)
from docxology_tools.public_repository_links import evidence_entries, projected_report  # noqa: E402
from docxology_tools.archive_projection import declared_archives, verified_archives  # noqa: E402
from docxology_tools.scholar_pdf_projection import resolve_alias, verified_projections  # noqa: E402

# Re-export the shared policy for existing callers and focused contract tests.
CONTROL_FILES = release_controls.CONTROL_FILES
CONTROL_REPORT_PATTERNS = release_controls.CONTROL_REPORT_PATTERNS
is_control_path = release_controls.is_control_path
_latest_payload_commit = release_controls.latest_payload_commit

DEFAULT_OUTPUT = REPO_ROOT / "_site"
CANONICAL_ORIGIN = "https://danielarifriedman.com/"
# GitHub documents a 1 GB maximum. The 930 MiB release ceiling stays below it.
# Preserve the separate configured 1 GiB outer bound in existing receipts;
# a warning never permits crossing the lower release ceiling.
MAX_ARTIFACT_BYTES = 930 * 1024 * 1024
WARNING_ARTIFACT_BYTES = 890 * 1024 * 1024
HARD_ARTIFACT_BYTES = 1024 * 1024 * 1024
ARTIFACT_MANIFEST = REPO_ROOT / "data" / "pages-artifact-manifest.json"
GROWTH_REPORT = (
    REPO_ROOT
    / "reports"
    / f"pages_artifact_growth_{datetime.now(timezone.utc).date().isoformat()}.json"
)
_GROWTH_REPORT_NAME = re.compile(r"^pages_artifact_growth_(\d{4}-\d{2}-\d{2})\.json$")
_PREPAYLOAD_SOURCE_SNAPSHOT_NAME = re.compile(
    r"^public_source_snapshot_(\d{4}-\d{2}-\d{2})\.json$"
)

EXCLUDED_ROOTS = {
    ".benchmarks",
    ".claude",
    ".cursor",
    ".github",
    ".pytest_cache",
    ".venv",
    "manuscript",
    "netlify-stripe-webhook",
    "output",
    "Plans",
}
PAPER_IMAGE_SUFFIXES = {".bmp", ".gif", ".jpeg", ".jpg", ".png", ".tiff", ".webp"}
VISUAL_QA_SCREENSHOT_SUFFIXES = {
    ".bmp",
    ".gif",
    ".jpeg",
    ".jpg",
    ".png",
    ".tiff",
    ".webp",
}


def tracked_paths() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
    stdin=subprocess.DEVNULL)
    paths = [Path(raw) for raw in result.stdout.decode().split("\0") if raw]
    if (
        ARTIFACT_MANIFEST.exists()
        and ARTIFACT_MANIFEST.relative_to(REPO_ROOT) not in paths
    ):
        paths.append(ARTIFACT_MANIFEST.relative_to(REPO_ROOT))
    # The current growth report is created during this pipeline before it is
    # necessarily staged. Include it in local projections so the manifest and
    # assembled artifact describe the same file set in the write/check cycle.
    growth_report = GROWTH_REPORT.relative_to(REPO_ROOT)
    if GROWTH_REPORT.exists() and growth_report not in paths:
        paths.append(growth_report)
    return paths


def _is_git_ignored(token: str) -> bool:
    """Return True when *token* is gitignored at the current REPO_ROOT.

    Gitignored paths are never copied into the Pages projection by policy, so a
    reference to one cannot be an omission the projection created. Exit codes:
    0 = ignored, 1 = not ignored, 128 (no git repo) = not ignored (fail closed
    to flagging, preserving the guard's behavior outside a repository).
    """
    result = subprocess.run(
        ["git", "check-ignore", "-q", token],
        cwd=REPO_ROOT,
        capture_output=True,
    stdin=subprocess.DEVNULL)
    return result.returncode == 0


def _head_commit(repo_root: Path) -> str | None:
    """Return the current commit without treating an unresolved checkout as safe."""
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    stdin=subprocess.DEVNULL)
    value = result.stdout.strip()
    return (
        value
        if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", value)
        else None
    )


def is_current_dirty_prepayload_source_snapshot(path: Path, repo_root: Path) -> bool:
    """Recognize the one reviewed source receipt allowed during payload assembly.

    ``refresh_public_sources.py`` runs before the source payload is committed,
    so its truthful snapshot records ``source_worktree_clean: false``.  It is
    source evidence to be committed with that payload, not post-deployment
    evidence.  Keep this exception deliberately narrower than the release
    evidence allowlist: only a validly dated top-level source snapshot, bound
    to the current ``HEAD``, can use it.  A clean deployed-SHA snapshot (or an
    unparseable/misbound file) remains a blocked post-deploy receipt.
    """
    if path.parent != Path("reports"):
        return False
    match = _PREPAYLOAD_SOURCE_SNAPSHOT_NAME.fullmatch(path.name)
    if match is None:
        return False
    try:
        date.fromisoformat(match.group(1))
        payload = json.loads((repo_root / path).read_text(encoding="utf-8"))
    except OSError, ValueError, json.JSONDecodeError:
        return False
    return (
        isinstance(payload, dict)
        and payload.get("source_worktree_clean") is False
        and payload.get("source_commit") == _head_commit(repo_root)
    )


def is_current_dirty_prepayload_link_snapshot(path: Path, repo_root: Path) -> bool:
    """Recognize a complete candidate-source link report and its exact triage.

    Adding an outbound URL requires a fresh cached scan before payload landing.
    These candidate inputs are distinct from deployed-revision evidence. Only
    the explicit prepayload mode may consume them while they remain dirty.
    """
    match = re.fullmatch(
        r"reports/external_links(?:_triage)?_(\d{4}-\d{2}-\d{2})\.(json|md)",
        path.as_posix(),
    )
    if match is None:
        return False
    stamp = match.group(1)
    primary = Path(f"reports/external_links_{stamp}.json")
    if path.suffix == ".md" and path == primary.with_suffix(".md"):
        return False
    try:
        date.fromisoformat(stamp)
        from check_external_links import cached_report_errors, collect_urls, scan_files
        from build_external_link_triage import outputs as triage_outputs

        payload = json.loads(
            source_path(primary, repo_root=repo_root).read_text(encoding="utf-8")
        )
        if (
            not isinstance(payload, dict)
            or payload.get("source_worktree_clean") is not False
            or payload.get("source_commit") != _head_commit(repo_root)
            or not str(payload.get("generated_at", "")).startswith(stamp + "T")
            or cached_report_errors(
                payload,
                url_sources=collect_urls(repo_root),
                scope=scan_files(repo_root),
            )
        ):
            return False
        generated = datetime.fromisoformat(payload["generated_at"])
        if (
            generated.tzinfo is None
            or generated.astimezone(timezone.utc).date().isoformat() != stamp
        ):
            return False
        expected_triage = triage_outputs(repo_root / primary, repo_root=repo_root)
        bundle = {
            primary,
            *(target.relative_to(repo_root) for target in expected_triage),
        }
        indexed = subprocess.run(
            ["git", "ls-files", "-z", "--", *(p.as_posix() for p in sorted(bundle))],
            cwd=repo_root,
            capture_output=True,
            check=False,
            timeout=3,
        stdin=subprocess.DEVNULL)
        if (
            indexed.returncode
            or {Path(p) for p in indexed.stdout.decode().split("\0") if p} != bundle
        ):
            return False
        return all(
            source_path(target.relative_to(repo_root), repo_root=repo_root).read_text(
                encoding="utf-8"
            )
            == content
            for target, content in expected_triage.items()
        )
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        subprocess.TimeoutExpired,
        SystemExit,
    ):
        return False


def dirty_postdeploy_payload_paths(
    repo_root: Path = REPO_ROOT,
    *,
    allow_dirty_prepayload_source_snapshot: bool = False,
) -> list[Path]:
    """Return dirty tracked evidence that would corrupt a source manifest.

    A Pages manifest hashes source files from the working tree.  Fresh
    post-deploy evidence can intentionally modify a tracked dated receipt in
    place, but that byte content is not present in the candidate commit.  Do
    not let a source-manifest write record those temporary bytes; generate the
    control tail from a clean worktree instead.
    """
    try:
        indexed = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=repo_root,
            capture_output=True,
            check=False,
            timeout=30,
        stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise SystemExit("unable to inspect indexed Pages inputs") from exc
    if indexed.returncode != 0:
        raise SystemExit("unable to inspect indexed Pages inputs")
    input_paths = {Path(raw) for raw in indexed.stdout.decode().split("\0") if raw}
    result = subprocess.run(
        ["git", "diff", "--name-only", "-z", "HEAD", "--"],
        cwd=repo_root,
        capture_output=True,
        check=False,
    stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        raise SystemExit("unable to inspect dirty Pages inputs")
    return sorted(
        (
            path
            for path in (Path(raw) for raw in result.stdout.decode().split("\0") if raw)
            # Staged removals have no input bytes in the index-based projection.
            # Unstaged deletions and every remaining tracked receipt still block.
            if path in input_paths
            and is_published_path(path)
            and is_ephemeral_release_evidence_path(path.as_posix())
            and not is_control_path(path)
            and not (
                allow_dirty_prepayload_source_snapshot
                and (
                    is_current_dirty_prepayload_source_snapshot(path, repo_root)
                    or is_current_dirty_prepayload_link_snapshot(path, repo_root)
                )
            )
        ),
        key=lambda path: path.as_posix(),
    )


def require_clean_postdeploy_payload_inputs(
    repo_root: Path = REPO_ROOT,
    *,
    allow_dirty_prepayload_source_snapshot: bool = False,
) -> None:
    """Fail before source-manifest work can consume mutable evidence bytes."""
    dirty = dirty_postdeploy_payload_paths(
        repo_root,
        allow_dirty_prepayload_source_snapshot=allow_dirty_prepayload_source_snapshot,
    )
    if dirty:
        joined = ", ".join(path.as_posix() for path in dirty)
        raise SystemExit(
            "dirty post-deploy Pages inputs: "
            + joined
            + "; regenerate the Pages control tail in a clean worktree"
        )


def is_paper_extracted_image(path: Path) -> bool:
    """Return whether *path* is an extracted paper-image binary."""
    return (
        len(path.parts) >= 3
        and path.parts[0] == "papers"
        and "images" in path.parts
        and path.suffix.lower() in PAPER_IMAGE_SUFFIXES
    )


def is_paper_pdf(path: Path) -> bool:
    """Return whether *path* is a canonical paper PDF eligible for the media plane."""
    return (
        len(path.parts) >= 3
        and path.parts[0] == "papers"
        and path.suffix.lower() == ".pdf"
    )


def current_media_plane_pdf_paths() -> frozenset[Path] | None:
    """Return current local paper PDFs, or None when the registry is absent.

    Only the reviewed current edition of each paper belongs on the public media
    plane. Historical editions and superseded versions stay in Git for source
    custody but are not deployed; otherwise the media artifact can exceed the
    1 GB Pages ceiling even though the main artifact is small.
    """
    registry = REPO_ROOT / "data" / "paper-editions.json"
    if not registry.is_file():
        return None
    try:
        payload = json.loads(registry.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    entries = payload.get("entries")
    if not isinstance(entries, dict):
        return None
    current = {
        Path(entry["local_pdf"])
        for entry in entries.values()
        if isinstance(entry, dict)
        and entry.get("status") == "current"
        and isinstance(entry.get("local_pdf"), str)
        and entry["local_pdf"]
    }
    return frozenset(current) if current else None


def is_current_media_plane_pdf(path: Path) -> bool:
    """Return whether *path* is the reviewed current edition for the media plane."""
    if not is_paper_pdf(path):
        return False
    current = current_media_plane_pdf_paths()
    return current is None or path in current


def paper_pdf_media_plane_enabled() -> bool:
    """Return whether this checkout declares a media plane for paper PDFs."""
    return bool(media_plane_base(REPO_ROOT))


def paper_full_text_media_plane_enabled() -> bool:
    """Return whether this checkout routes current paper text to the media plane."""
    return media_plane_full_text_enabled(REPO_ROOT)


def is_visual_qa_screenshot(path: Path) -> bool:
    """Return whether *path* is a dated visual-QA screenshot binary.

    Only the exact top-level QA report layout is excluded. A similarly named
    nested path remains visible to the artifact policy rather than using a
    suffix match to evade it.
    """
    if (
        not path.parts
        or path.parts[0] != "reports"
        or path.suffix.lower() not in VISUAL_QA_SCREENSHOT_SUFFIXES
    ):
        return False
    if len(path.parts) >= 4 and path.parts[1] == "visual-qa":
        return True
    # The original visual captures used reports/YYYY-MM-DD/*.png rather
    # than reports/visual-qa/YYYY-MM-DD/*.png. Keep those committed evidence
    # binaries under the same GitHub-backed projection policy. Match a real
    # calendar date and the exact layout, never a broad reports/image glob.
    if len(path.parts) != 3 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.parts[1]):
        return False
    try:
        date.fromisoformat(path.parts[1])
    except ValueError:
        return False
    return True


def is_published_path(path: Path) -> bool:
    """Return whether a tracked path belongs in the public web projection."""
    if path.parts and path.parts[0] in EXCLUDED_ROOTS:
        return False
    return (
        not is_paper_extracted_image(path)
        and not is_visual_qa_screenshot(path)
        and not (paper_pdf_media_plane_enabled() and is_paper_pdf(path))
        and not (
            is_current_paper_full_text(path)
            and paper_full_text_media_plane_enabled()
        )
    )


# Dated screenshot parents whose dated subdirectories are superseded snapshots
# (validation reads only the newest set). Kept in lockstep with the artifact
# omission rule, which covers browser-qa in addition to prune_old_reports' two.
SCREENSHOT_PARENTS = ("visual-qa", "browser-smoke", "browser-qa")
_DATED_REPORT_NAME_RE = re.compile(r"_(\d{4}-\d{2}-\d{2})")
_DATE_DIR_NAME_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def _dated_report_family_date(name: str) -> tuple[str, date] | None:
    """Return (family, date) for a top-level dated report filename.

    The FIRST ``_YYYY-MM-DD`` occurrence delimits the family, so qualifier
    variants (``paired_publications_2026-06-09-itrace.json``) and sibling
    extensions (``.proposed.json``) share their family's newest date.
    """
    match = _DATED_REPORT_NAME_RE.search(name)
    if match is None or match.start() == 0 or not Path(name).suffix:
        return None
    try:
        parsed = date.fromisoformat(match.group(1))
    except ValueError:
        return None
    return name[: match.start()], parsed


def _report_reference_hit(path: Path, references: Iterable[str]) -> bool:
    """Return whether a cited-by reference protects *path* from omission.

    Protection follows the pruner's dated-set granularity: a top-level dated
    receipt is protected by a citation naming exactly that path, and a file
    under a dated screenshot directory is protected by any citation naming its
    dated set — any member file or the bare dated directory (the pruner checks
    prefix containment of ``reports/<parent>/<YYYY-MM-DD>``). A family-level
    token such as ``reports/browser-smoke`` names no dated set and protects
    nothing, so mentioning a family never pins its older sets.
    """
    parts = path.parts
    if len(parts) >= 3 and parts[0] == "reports" and parts[1] in SCREENSHOT_PARENTS:
        prefix = "/".join(parts[:3])
    else:
        prefix = path.as_posix()
    return any(reference.startswith(prefix) for reference in references)


def superseded_dated_report_paths(
    paths: Iterable[Path], referenced_paths: Iterable[str] = ()
) -> set[Path]:
    """Return dated report paths strictly older than the newest of their family.

    Pure predicate over *paths* implementing the third omission class:
    top-level ``reports/<family>_<YYYY-MM-DD>(<qualifier>)?.<ext>`` receipts and
    every file under a dated ``reports/<parent>/<YYYY-MM-DD>/`` directory for
    ``SCREENSHOT_PARENTS``. A path is superseded only when its extracted date is
    strictly older than the newest date present in the same family/parent, so
    same-date multi-file sets are kept together. Paths named by
    *referenced_paths* (the shared citation scan; projected surfaces only) are
    never omitted.
    """
    family_members: dict[str, list[tuple[Path, date]]] = {}
    dir_members: dict[str, list[tuple[Path, date]]] = {}
    for path in paths:
        parts = path.parts
        if not parts or parts[0] != "reports":
            continue
        if len(parts) == 2:
            family_date = _dated_report_family_date(path.name)
            if family_date is not None:
                family, parsed = family_date
                family_members.setdefault(family, []).append((path, parsed))
        elif len(parts) >= 3 and parts[1] in SCREENSHOT_PARENTS:
            if _DATE_DIR_NAME_RE.fullmatch(parts[2]):
                dir_members.setdefault(parts[1], []).append(
                    (path, date.fromisoformat(parts[2]))
                )
    superseded: set[Path] = set()
    for members in (family_members, dir_members):
        for member_list in members.values():
            newest = max(parsed for _, parsed in member_list)
            superseded.update(path for path, parsed in member_list if parsed < newest)
    references = frozenset(referenced_paths)
    if references:
        superseded = {
            path for path in superseded if not _report_reference_hit(path, references)
        }
    return superseded


FULL_TEXT_VARIANT_MARKERS = ("_before_", "_r2052", "_r2061", "_v0.1")


def is_historical_full_text_variant(path: Path) -> bool:
    """Return whether *path* is a historical paper full-text variant."""
    return (
        len(path.parts) == 3
        and path.parts[0] == "papers"
        and path.suffix.lower() == ".md"
        and path.name.startswith("full_text_")
        and any(marker in path.name for marker in FULL_TEXT_VARIANT_MARKERS)
    )


def superseded_full_text_paths(paths: Iterable[Path]) -> set[Path]:
    """Return historical full-text variants superseded by a retained current text.

    A variant such as ``full_text_before_<date>.md``, ``full_text_r2052.md``,
    ``full_text_r2061.md``, or ``full_text_v0.1.md`` is omitted only when the
    same ``papers/<paper>/`` folder keeps a ``full_text.md``. Without that
    current file the variant remains the folder's only full text and is
    published; the current ``full_text.md`` is never returned.
    """
    paths = tuple(paths)
    # The current text may itself be routed to the media plane; its presence
    # still supersedes historical variants in the same folder.
    current_papers = {
        path.parent for path in paths if is_current_paper_full_text(path)
    }
    return {
        path
        for path in paths
        if path.parent in current_papers and is_historical_full_text_variant(path)
    }


@functools.lru_cache(maxsize=1)
def _referenced_report_paths() -> frozenset[str]:
    """Return the shared citation scan for this checkout (deterministic per run)."""
    return frozenset(report_references.referenced_report_paths(REPO_ROOT))


def _superseded_report_paths() -> set[Path]:
    """Return tracked dated reports the superseded-family rule omits.

    Cited-by protection uses the same reference scan as ``prune_old_reports``
    (``papers/`` included; inventory manifests and repo-only trees excluded), so
    a report referenced from any projected surface stays published.
    """
    superseded = superseded_dated_report_paths(
        tracked_paths(), referenced_paths=_referenced_report_paths()
    )
    for entry in evidence_entries(REPO_ROOT):
        if "projection" in entry:
            path = REPO_ROOT / entry["path"]
            projected_report(path, REPO_ROOT)  # fail closed on either byte binding
            superseded.add(Path(entry["path"]))
    return superseded


def _relative_paths(*, archive_paths: set[Path] | None = None) -> list[Path]:
    tracked = tracked_paths()
    superseded = _superseded_report_paths()
    historical_full_text = superseded_full_text_paths(tracked)
    office = (
        {Path(name) for name in verified_archives(REPO_ROOT)}
        if archive_paths is None
        else archive_paths
    )
    physical = {
        path for path in tracked
        if is_published_path(path)
        and path not in superseded
        and path not in historical_full_text
        and path not in office
    }
    aliases = {Path(name) for name in verified_projections(REPO_ROOT)}
    return sorted(physical | aliases, key=lambda path: path.as_posix())


def source_path(relative: Path, *, repo_root: Path = REPO_ROOT) -> Path:
    """Return a safe regular Pages input or fail closed.

    A committed symlink can resolve outside the checkout and cause ``copy2``
    (or manifest hashing) to publish a maintainer/CI-local file. Git does not
    need symlinks for this static site, so reject final and ancestor links
    instead of trying to preserve or dereference them.
    """
    if relative.is_absolute() or ".." in relative.parts:
        raise SystemExit(f"unsafe Pages input path: {relative}")
    if projection := resolve_alias(repo_root, relative.as_posix()):
        return projection.source
    source = repo_root / relative
    try:
        metadata = source.lstat()
    except FileNotFoundError as exc:
        raise SystemExit(f"missing tracked Pages input: {relative}") from exc
    cursor = repo_root
    for part in relative.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise SystemExit(f"symlinked Pages input is not allowed: {relative}")
    try:
        source.resolve(strict=True).relative_to(repo_root.resolve(strict=True))
    except (FileNotFoundError, ValueError) as exc:
        raise SystemExit(f"Pages input escapes repository: {relative}") from exc
    if not source.is_file():
        raise SystemExit(f"non-file Pages input is not allowed: {relative}")
    if metadata.st_nlink != 1:
        raise SystemExit(f"hard-linked Pages input is not allowed: {relative}")
    return source


def _omitted_paths(*, archive_paths: set[Path] | None = None) -> list[Path]:
    """Return every tracked path omitted from the projection, all classes."""
    tracked = tracked_paths()
    superseded = _superseded_report_paths()
    historical_full_text = superseded_full_text_paths(tracked)
    office = (
        {Path(name) for name in verified_archives(REPO_ROOT)}
        if archive_paths is None
        else archive_paths
    )
    return sorted(
        (
            path
            for path in tracked
            if path in superseded
            or path in historical_full_text
            or path in office
            or (paper_pdf_media_plane_enabled() and is_paper_pdf(path))
            or (
                is_current_paper_full_text(path)
                and paper_full_text_media_plane_enabled()
            )
            or (
                not is_published_path(path)
                and (is_paper_extracted_image(path) or is_visual_qa_screenshot(path))
            )
        ),
        key=lambda path: path.as_posix(),
    )


def _omitted_summary(paths: list[Path], sources: dict[Path, Path]) -> dict[str, object]:
    """Return a provenance-friendly summary for one omitted binary class."""
    return {
        "count": len(paths),
        "bytes": sum(sources[path].stat().st_size for path in paths),
        "examples": [path.as_posix() for path in paths[:20]],
    }


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _source_commit() -> str:
    """Return the commit that last changed Pages payload content.

    A Pages manifest is necessarily committed *after* it is rendered, so a
    clean release can end with one control-only commit containing the manifest,
    agent index, release envelope, and growth receipt.  In that case ``HEAD``
    is not the payload revision that the manifest describes.  Walk past that
    narrow trailing control-only suffix, but stop immediately at any content
    change.  This makes a later README/source commit visible to ``--check``
    without creating a self-referential manifest requirement.
    """
    return release_controls.source_payload_commit(REPO_ROOT)


def validate_source_commit_at_generation(
    value: object,
    *,
    expected_source_commit: str | None = None,
    manifest_path: Path | None = None,
    manifest: dict | None = None,
    expected_payload: dict | None = None,
) -> str:
    """Fail closed unless a manifest's source describes the current payload.

    The expected revision deliberately permits a trailing control-only commit
    (see :func:`_source_commit`) and a squash/rebase merge whose tree is the PR
    branch's control-tail tree, but not a later commit that changes published
    payload content.  When the recorded revision is no longer reachable (GitHub
    deletes a merged PR branch), the manifest's own payload snapshot is the
    fallback proof: every comparison field except the source label must still
    equal the current projection.  Returning the validated value keeps
    consumers from accidentally reusing an unchecked manifest field.
    """
    actual = str(value or "").strip()
    expected = expected_source_commit or _source_commit()
    path = manifest_path or ARTIFACT_MANIFEST
    if actual and actual != expected:
        if release_controls.payload_trees_match(REPO_ROOT, actual, expected):
            return actual
        if (
            isinstance(manifest, dict)
            and release_controls.is_source_commit_sha(actual)
            and release_controls.is_source_commit_sha(expected)
        ):
            payload = expected_payload
            if payload is None:
                payload = _manifest_payload(
                    manifest, include_pending_growth=GROWTH_REPORT.exists()
                )
            if not manifest_payload_drift_without_source(manifest, payload):
                return actual
    if not actual or actual != expected:
        raise SystemExit(
            "stale Pages artifact manifest: "
            f"{path} "
            "(source_commit_at_generation; "
            f"expected {expected or 'unknown'}, found {actual or 'missing'})"
        )
    return actual


MANIFEST_COMPARISON_FIELDS = (
    "schema_version",
    "source_commit_at_generation",
    "canonical_origin",
    "github_fallback",
    "policy",
    "budget",
    "included_files",
    "projected_scholar_pdfs",
    "control_files",
    "omitted_paper_images",
    "omitted_full_text_variants",
    "omitted_paper_pdfs",
    "media_plane",
    "omitted_visual_qa_screenshots",
    "omitted_superseded_reports",
    "omitted_source_documents",
    "growth_report",
)


def manifest_drift_fields(existing: dict, expected: dict) -> list[str]:
    """Return every semantic manifest field that differs from its renderer."""
    return [
        field
        for field in MANIFEST_COMPARISON_FIELDS
        if existing.get(field) != expected.get(field)
    ]


def manifest_payload_drift_without_source(existing: dict, expected: dict) -> list[str]:
    """Return payload drift while ignoring the source-provenance label.

    A squash/rebase merge can move the source label without changing any
    published bytes.  Comparing the rest of the manifest keeps that acceptance
    narrow: a changed file, omitted receipt, control listing, or budget field
    still reports drift and rebinds instead of being treated as equivalent.
    """
    source_neutral = {"source_commit_at_generation": ""}
    return manifest_drift_fields(
        {**existing, **source_neutral}, {**expected, **source_neutral}
    )


def _preserve_equivalent_source_commit(payload: dict, existing: dict | None) -> None:
    """Keep a recorded source label while the payload snapshot is unchanged.

    GitHub squash/rebase merges collapse the PR payload commit and its control
    tail into one commit.  The tree still carries exactly the payload that the
    manifest describes, but the recorded payload commit is no longer an
    ancestor and may be unreachable after the branch is deleted.  Keep the
    recorded label only while every payload field still matches; real payload
    drift leaves ``payload`` bound to the current payload commit.
    """
    if not isinstance(existing, dict):
        return
    recorded = str(existing.get("source_commit_at_generation") or "").strip()
    current = str(payload.get("source_commit_at_generation") or "").strip()
    if (
        release_controls.is_source_commit_sha(recorded)
        and release_controls.is_source_commit_sha(current)
        and recorded != current
        and not manifest_payload_drift_without_source(existing, payload)
    ):
        payload["source_commit_at_generation"] = recorded


def _recorded_growth_report(existing: dict | None) -> Path | None:
    """Return a valid prior growth receipt path from an existing manifest.

    A no-write check can run after UTC midnight without a newly generated
    growth receipt.  In that case the manifest must continue to describe its
    committed, date-stamped receipt instead of becoming stale solely because
    the wall clock advanced.  Keep the accepted form narrow so a malformed
    manifest value remains a detectable drift error rather than an arbitrary
    artifact path.
    """
    raw = existing.get("growth_report") if isinstance(existing, dict) else None
    if not isinstance(raw, str) or "\\" in raw:
        return None
    candidate = Path(raw)
    if (
        candidate.is_absolute()
        or ".." in candidate.parts
        or candidate.parent != Path("reports")
    ):
        return None
    match = _GROWTH_REPORT_NAME.fullmatch(candidate.name)
    if match is None:
        return None
    try:
        date.fromisoformat(match.group(1))
    except ValueError:
        return None
    return candidate


def _growth_report_for_manifest(
    existing: dict | None,
    *,
    include_pending_growth: bool,
    current_growth_report: Path | None = None,
) -> Path:
    """Select the receipt that a write or no-write manifest pass must describe."""
    if not include_pending_growth:
        recorded = _recorded_growth_report(existing)
        if recorded is not None:
            return recorded
    growth_report = current_growth_report or GROWTH_REPORT
    return growth_report.relative_to(REPO_ROOT)


def _manifest_payload(
    existing: dict | None = None, *, include_pending_growth: bool = True
) -> dict:
    manifest_rel = ARTIFACT_MANIFEST.relative_to(REPO_ROOT)
    # One complete proof per manifest operation; no cache survives the call.
    archives = verified_archives(REPO_ROOT)
    office = {Path(name) for name in archives}
    relative_paths = _relative_paths(archive_paths=office)
    sources = {path: source_path(path) for path in relative_paths}
    included = [
        path
        for path in relative_paths
        if path != manifest_rel and not is_control_path(path)
    ]
    # Write path: include today's growth report even before it exists so the
    # first UTC-day run cannot make the manifest stale of itself.
    # Check path: only require that path when the file is actually on disk,
    # otherwise later-day CI `--check-manifest` would fail against a committed
    # manifest that still lists the previous day's report.
    growth_rel = _growth_report_for_manifest(
        existing, include_pending_growth=include_pending_growth
    )
    expected_control_paths = set(relative_paths)
    if include_pending_growth:
        expected_control_paths.add(growth_rel)
    controls = sorted(
        (
            path
            for path in expected_control_paths
            if path != manifest_rel and is_control_path(path)
        ),
        key=lambda path: path.as_posix(),
    )
    omitted = _omitted_paths(archive_paths=office)
    source_bytes = sum(sources[path].stat().st_size for path in included)
    omitted_sources = {path: source_path(path) for path in omitted}
    paper_images = [path for path in omitted if is_paper_extracted_image(path)]
    full_text_variants = [
        path for path in omitted if is_historical_full_text_variant(path)
    ]
    paper_pdfs = [path for path in omitted if is_paper_pdf(path)]
    current_paper_pdfs = [path for path in paper_pdfs if is_current_media_plane_pdf(path)]
    full_text_files = [
        path for path in omitted if is_current_paper_full_text(path)
    ]
    media_plane = {
        "base_url": media_plane_base(REPO_ROOT),
        "policy": "Reviewed current paper PDFs only, plus, when data/media-plane.json declares a valid base_url and full_text: true, current papers/<folder>/full_text.md files, are served by the separate media deployment. Historical editions remain in Git source custody but are not deployed. The source repository retains their bytes and SHA-256 provenance.",
        "files": [
            {
                "path": path.as_posix(),
                "bytes": omitted_sources[path].stat().st_size,
                "sha256": _sha256(omitted_sources[path]),
            }
            for path in current_paper_pdfs
        ],
        "text_files": [
            {
                "path": path.as_posix(),
                "bytes": omitted_sources[path].stat().st_size,
                "sha256": _sha256(omitted_sources[path]),
            }
            for path in full_text_files
        ],
    }
    visual_qa_screenshots = [path for path in omitted if is_visual_qa_screenshot(path)]
    superseded_set = _superseded_report_paths()
    superseded_reports = [
        path
        for path in omitted
        if path in superseded_set
        and not is_paper_extracted_image(path)
        and not is_visual_qa_screenshot(path)
    ]
    files = [
        {
            "path": path.as_posix(),
            "bytes": sources[path].stat().st_size,
            "sha256": _sha256(sources[path]),
        }
        for path in included
        if path != ARTIFACT_MANIFEST.relative_to(REPO_ROOT)
    ]
    generated_at = (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )
    payload = {
        "schema_version": "1.0",
        "generated_at": generated_at,
        "source_commit_at_generation": _source_commit(),
        "canonical_origin": CANONICAL_ORIGIN,
        "github_fallback": {
            "tree_template": "https://github.com/docxology/docxology/tree/{commit}/{path}",
            "raw_template": "https://raw.githubusercontent.com/docxology/docxology/{commit}/{path}",
        },
        "policy": {
            "repository_role": "curated catalog, retained local archives, and version-bound external artifact references",
            "pages_role": "bounded navigable web projection",
            "supporting_document_policy": "Only reviewed Office source documents with exact committed byte proofs and no current local references use pinned GitHub archives. Existing hosted PDFs and work URLs remain hosted; explicitly selected PDF editions may link directly to reviewed Zenodo records.",
            "omitted_assets": "reviewed supporting Office source documents, duplicated extracted paper-image binaries, dated visual-QA screenshot binaries, superseded dated reports (same-family files strictly older than the newest, except reports cited by published surfaces), historical paper full-text variants superseded by a retained full_text.md, and current papers/<folder>/full_text.md files when the media plane enables full-text routing",
            "omitted_assets_fallback": "Use the GitHub tree/raw templates with the source commit and repository-relative path.",
            "paper_pdf_policy": "Canonical papers/*.pdf files remain committed with SHA-256 provenance but are served by the separate media Pages deployment declared in data/media-plane.json; generated pages use those media URLs. Scholar alias PDFs under works/ remain local.",
            "superseded_report_policy": "Superseded dated reports (older-than-newest per report family) remain in the committed repository and are omitted from the Pages projection; any report referenced from a published page or data file is never omitted.",
            "visual_qa_screenshot_policy": "Visual-QA manifests remain in Pages with repository-relative paths and SHA-256 digests; screenshot binaries remain in the committed repository rather than the deploy artifact.",
            "warning_policy": "At 890 MiB, review growth and report retention before deployment; 930 MiB is the CI budget and release ceiling, still below GitHub's documented 1 GB published-site cap. The configured 1 GiB outer bound is internal, not that platform cap.",
        },
        "budget": {
            "hard_limit_bytes": HARD_ARTIFACT_BYTES,
            "release_hard_ceiling_bytes": MAX_ARTIFACT_BYTES,
            "safety_ceiling_bytes": MAX_ARTIFACT_BYTES,
            "warning_bytes": WARNING_ARTIFACT_BYTES,
            "source_bytes": source_bytes,
            "budget_scope": "published content files plus this manifest; control metadata files are listed but excluded to avoid self-referential hashes",
            "manifest_bytes_excluded_from_source_bytes": True,
            "artifact_file_count": len(files) + len(controls) + 1,
            "artifact_bytes": 0,
        },
        "included_files": files,
        "projected_scholar_pdfs": [item.manifest_record() for item in verified_projections(REPO_ROOT).values()],
        "control_files": [
            {"path": path.as_posix(), "role": "public control metadata"}
            for path in controls
            # growth_rel is exempt from the existence check: write_manifest()
            # creates it *after* this payload is built, so requiring it on disk
            # cancelled the pre-inclusion above and left the freshly written
            # manifest one control entry short of its own recomputation —
            # permanently stale until a second pass.
            if (REPO_ROOT / path).is_file() or path == growth_rel
        ],
        "omitted_source_documents": {
            "count": len(archives),
            "archives": list(archives.values()),
        },
        "omitted_paper_images": _omitted_summary(paper_images, omitted_sources),
        "omitted_full_text_variants": _omitted_summary(
            full_text_variants, omitted_sources
        ),
        "omitted_paper_pdfs": _omitted_summary(paper_pdfs, omitted_sources),
        "media_plane": media_plane,
        "omitted_visual_qa_screenshots": _omitted_summary(
            visual_qa_screenshots, omitted_sources
        ),
        "omitted_superseded_reports": _omitted_summary(
            superseded_reports, omitted_sources
        ),
        "growth_report": str(growth_rel),
    }
    # The manifest is part of the artifact. Iterate to account for its own
    # serialized byte size without introducing a self-referential hash.
    for _ in range(5):
        rendered = json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n"
        artifact_bytes = source_bytes + len(rendered.encode("utf-8"))
        if payload["budget"]["artifact_bytes"] == artifact_bytes:
            break
        payload["budget"]["artifact_bytes"] = artifact_bytes
    if existing:
        _preserve_equivalent_source_commit(payload, existing)
        current_body = {
            key: value for key, value in payload.items() if key != "generated_at"
        }
        existing_body = {
            key: value for key, value in existing.items() if key != "generated_at"
        }
        if current_body == existing_body and existing.get("generated_at"):
            payload["generated_at"] = existing["generated_at"]
    return payload


def _growth_report_payload(payload: dict) -> dict:
    """Return the dated growth receipt describing this manifest payload."""
    growth = {
        "schema_version": "1.0",
        "generated_at": payload["generated_at"],
        "source_commit_at_generation": payload["source_commit_at_generation"],
        "artifact_file_count": payload["budget"]["artifact_file_count"],
        "artifact_bytes": payload["budget"]["artifact_bytes"],
        "artifact_mib": round(payload["budget"]["artifact_bytes"] / 1024 / 1024, 2),
        "warning_bytes": WARNING_ARTIFACT_BYTES,
        "safety_ceiling_bytes": MAX_ARTIFACT_BYTES,
        "hard_limit_bytes": HARD_ARTIFACT_BYTES,
        "omitted_paper_image_count": payload["omitted_paper_images"]["count"],
        "omitted_paper_pdf_count": payload["omitted_paper_pdfs"]["count"],
        "omitted_paper_pdf_bytes": payload["omitted_paper_pdfs"]["bytes"],
        "omitted_visual_qa_screenshot_count": payload["omitted_visual_qa_screenshots"][
            "count"
        ],
        "omitted_visual_qa_screenshot_bytes": payload["omitted_visual_qa_screenshots"][
            "bytes"
        ],
        "omitted_superseded_report_count": payload["omitted_superseded_reports"][
            "count"
        ],
        "omitted_superseded_report_bytes": payload["omitted_superseded_reports"][
            "bytes"
        ],
    }
    previous = sorted((REPO_ROOT / "reports").glob("pages_artifact_growth_*.json"))
    if previous and previous[-1] != GROWTH_REPORT:
        try:
            prior = json.loads(previous[-1].read_text(encoding="utf-8"))
            growth["delta_bytes"] = growth["artifact_bytes"] - int(
                prior.get("artifact_bytes", growth["artifact_bytes"])
            )
            growth["previous_report"] = str(previous[-1].relative_to(REPO_ROOT))
        except OSError, ValueError, json.JSONDecodeError:
            pass
    return growth


def write_manifest(*, allow_dirty_prepayload_source_snapshot: bool = False) -> dict:
    require_clean_postdeploy_payload_inputs(
        REPO_ROOT,
        allow_dirty_prepayload_source_snapshot=allow_dirty_prepayload_source_snapshot,
    )
    existing = None
    manifest_rel = ARTIFACT_MANIFEST.relative_to(REPO_ROOT)
    if ARTIFACT_MANIFEST.exists():
        # Validate before reading: an existing symlink must not supply either
        # manifest state or a write destination outside this checkout.
        source_path(manifest_rel)
        try:
            existing = json.loads(ARTIFACT_MANIFEST.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            existing = None
    payload = _manifest_payload(existing)
    ARTIFACT_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT_MANIFEST.write_text(
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8"
    )
    growth = _growth_report_payload(payload)
    GROWTH_REPORT.parent.mkdir(parents=True, exist_ok=True)
    GROWTH_REPORT.write_text(json.dumps(growth, indent=2) + "\n", encoding="utf-8")
    return payload


def check_manifest(*, allow_dirty_prepayload_source_snapshot: bool = False) -> None:
    require_clean_postdeploy_payload_inputs(
        REPO_ROOT,
        allow_dirty_prepayload_source_snapshot=allow_dirty_prepayload_source_snapshot,
    )
    if not ARTIFACT_MANIFEST.exists():
        raise SystemExit(
            f"Missing Pages artifact manifest: {ARTIFACT_MANIFEST.relative_to(REPO_ROOT)}"
        )
    manifest_path = source_path(ARTIFACT_MANIFEST.relative_to(REPO_ROOT))
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected = _manifest_payload(
        existing, include_pending_growth=GROWTH_REPORT.exists()
    )
    stale_fields = manifest_drift_fields(existing, expected)
    if stale_fields:
        raise SystemExit(
            f"stale Pages artifact manifest: {ARTIFACT_MANIFEST.relative_to(REPO_ROOT)} ({', '.join(stale_fields)})"
        )
    validate_source_commit_at_generation(
        existing.get("source_commit_at_generation"),
        manifest=existing,
        expected_payload=expected,
    )
    print(f"checked {ARTIFACT_MANIFEST.relative_to(REPO_ROOT)}")


def checked_output_directory(output: Path) -> Path:
    """Permit fresh directories and rebuilds containing only a prior projection."""
    if output.is_symlink():
        raise SystemExit(f"Symlinked Pages output directory: {output}")
    output = output.resolve()
    root = REPO_ROOT.resolve()
    if root.is_relative_to(output) or ".git" in output.parts:
        raise SystemExit(f"Pages output overlaps the repository or Git metadata: {output}")
    if output.is_relative_to(root):
        relative = output.relative_to(root)
        if any(path.is_relative_to(relative) for path in tracked_paths()):
            raise SystemExit(f"Pages output contains tracked source paths: {output}")
    if not output.exists():
        return output
    if not output.is_dir():
        raise SystemExit(f"Pages output must be a directory: {output}")
    if not any(output.iterdir()):
        return output

    # The public manifest is already part of the emitted site. It identifies
    # stale paths from an earlier build without adding a private marker to it.
    manifest_rel = ARTIFACT_MANIFEST.relative_to(REPO_ROOT)
    manifest = output / manifest_rel
    error = f"Choose an empty Pages output directory or a previous Pages build: {output}"
    if manifest.is_symlink() or manifest.parent.is_symlink() or not manifest.is_file():
        raise SystemExit(error)
    try:
        prior = json.loads(manifest.read_text(encoding="utf-8"))
        if prior["canonical_origin"] != CANONICAL_ORIGIN:
            raise SystemExit(error)
        files = {
            Path(entry["path"])
            for entry in prior["included_files"] + prior["control_files"]
        }
    except (KeyError, OSError, TypeError, ValueError) as exc:
        raise SystemExit(error) from exc
    files.add(manifest_rel)
    directories = {parent for path in files for parent in path.parents}
    for path in output.rglob("*"):
        relative = path.relative_to(output)
        allowed = directories if path.is_dir() else files
        if path.is_symlink() or relative not in allowed:
            raise SystemExit(f"Pages output contains an unexpected path: {path}")
    return output


def install_staged_site(staged: Path, output: Path) -> None:
    """Keep the old build recoverable until the complete replacement is in place."""
    checked_output_directory(output)
    if not output.exists():
        staged.rename(output)
        return

    # Use a separate private sibling so cleanup of the staging directory cannot
    # discard the original if publication or rollback is interrupted.
    holding = Path(tempfile.mkdtemp(prefix=".pages-previous-", dir=output.parent))
    previous = holding / "previous"
    try:
        output.rename(previous)
        try:
            # A file may have arrived since the first inspection. Validate the
            # actual directory moved out of the way before allowing its removal.
            checked_output_directory(previous)
            shutil.copymode(previous, staged)
            if output.exists() or output.is_symlink():
                raise FileExistsError(output)
            staged.rename(output)
        except BaseException:
            if output.exists() or output.is_symlink():
                raise RuntimeError(f"Output path occupied; previous Pages build kept at {previous}")
            try:
                previous.rename(output)
            except OSError as exc:
                raise RuntimeError(f"Could not restore previous Pages build from {previous}") from exc
            raise
        shutil.rmtree(previous)
    finally:
        if not previous.exists() and not previous.is_symlink():
            holding.rmdir()


def assemble(output: Path) -> tuple[int, int, list[str]]:
    require_clean_postdeploy_payload_inputs(REPO_ROOT)
    # Prove archive custody before replacing an existing build. The same path
    # selection owns preview, manifest and actual copied output.
    office = {Path(name) for name in verified_archives(REPO_ROOT)}
    selected = _relative_paths(archive_paths=office)
    projections = verified_projections(REPO_ROOT)
    omitted = [path.as_posix() for path in _omitted_paths(archive_paths=office)]
    output = checked_output_directory(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    bytes_copied = 0
    with tempfile.TemporaryDirectory(prefix=".pages-build-", dir=output.parent) as temporary:
        # Keep incomplete copies private. The staged _site has the same
        # directory creation mode as a fresh output and is ignored inside Git.
        staged = Path(temporary) / "_site"
        staged.mkdir()
        for relative in selected:
            source = source_path(relative)
            destination = staged / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            if projection := projections.get(relative.as_posix()):
                data = projection.read_bytes()
                destination.write_bytes(data)
                bytes_copied += len(data)
            else:
                shutil.copy2(source, destination)
                bytes_copied += source.stat().st_size

        install_staged_site(staged, output)
    return len(selected), bytes_copied, omitted


def projected_size(
    *, allow_dirty_prepayload_source_snapshot: bool = False
) -> tuple[int, int]:
    """Return (included file count, included bytes) without copying files."""
    require_clean_postdeploy_payload_inputs(
        REPO_ROOT,
        allow_dirty_prepayload_source_snapshot=allow_dirty_prepayload_source_snapshot,
    )
    paths = _relative_paths()
    return len(paths), sum(source_path(path).stat().st_size for path in paths)


_GUARD_TEXT_SUFFIXES = {".html", ".json", ".md", ".txt", ".xml"}
_GUARD_URL_RE = re.compile(r"(?:https?:)?//[^\s'\"<>)]+")
_GUARD_SKIP_DIRS = {"reports", "code"}
_GUARD_SKIP_FILES = {
    "data/pages-artifact-manifest.json",
    "data/generated-manifest.json",
    "data/report-retention.json",
    "data/public-link-evidence.json",
}


def dangling_report_references(output: Path) -> list[str]:
    """Return repository-relative ``reports/`` references the projection would 404.

    Scans the built artifact's text files for ``reports/`` path references and
    reports targets that exist in the repository but were not copied into
    *output* — i.e. a shipped 404 the omission policy must not create. Absolute
    and protocol-relative URLs (GitHub tree/raw fallback links) are stripped
    before scanning and do not count as local references, and references found
    inside the same source scopes the shared citation scan excludes
    (``reports/``, ``code/``, and the inventory manifests) are ignored, keeping
    the guard consistent with the cited-by protection. References to paths that
    no longer exist in the repository (historically pruned evidence named in
    provenance docs) are pre-existing drift, not an omission, and are skipped.
    """
    dangling: set[str] = set()
    for path in output.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in _GUARD_TEXT_SUFFIXES:
            continue
        try:
            relative = path.relative_to(output)
        except ValueError:
            continue
        if any(part in _GUARD_SKIP_DIRS for part in relative.parts):
            continue
        if relative.as_posix() in _GUARD_SKIP_FILES:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        cleaned = _GUARD_URL_RE.sub(" ", text)
        for match in report_references.REPORT_PATH_PATTERN.finditer(cleaned):
            token = match.group(0).rstrip("./")
            if ".." in Path(token).parts:
                continue
            target = output / token
            if target.is_file() or target.is_dir():
                continue
            repo_target = REPO_ROOT / token
            if not (repo_target.is_file() or repo_target.is_dir()):
                continue
            if _is_git_ignored(token):
                # Gitignored ephemera (e.g. a local regeneration-state file) is
                # never projected; referencing it is not a shipped 404.
                continue
            if is_visual_qa_screenshot(Path(token)):
                continue
            dangling.add(token)
    return sorted(dangling)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--check-size",
        action="store_true",
        help="Fail if the assembled artifact exceeds the safety ceiling",
    )
    parser.add_argument(
        "--check-size-only",
        action="store_true",
        help="Check the projected size without copying an artifact",
    )
    parser.add_argument(
        "--write-manifest",
        action="store_true",
        help="Write the checked-in Pages artifact and growth manifests",
    )
    parser.add_argument(
        "--allow-dirty-prepayload-evidence",
        action="store_true",
        help=(
            "Allow current HEAD-bound dirty source snapshots or complete link-scan/triage bundles; "
            "reserved for pre-commit payload regeneration or no-write validation"
        ),
    )
    parser.add_argument(
        "--check-manifest",
        action="store_true",
        help="Fail if the checked-in Pages artifact manifest is stale",
    )
    args = parser.parse_args()
    if args.allow_dirty_prepayload_evidence and (
        args.check_size
        or not (args.write_manifest or args.check_manifest or args.check_size_only)
    ):
        raise SystemExit(
            "--allow-dirty-prepayload-evidence requires manifest regeneration or no-write checks; assembly remains strict"
        )
    if args.write_manifest:
        write_manifest(
            allow_dirty_prepayload_source_snapshot=args.allow_dirty_prepayload_evidence
        )
    if args.check_manifest:
        check_manifest(
            allow_dirty_prepayload_source_snapshot=args.allow_dirty_prepayload_evidence
        )
        if (
            args.allow_dirty_prepayload_evidence
            and not args.write_manifest
            and not args.check_size_only
        ):
            return
    if args.check_size_only:
        copied, size = projected_size(
            allow_dirty_prepayload_source_snapshot=args.allow_dirty_prepayload_evidence
        )
        print(
            f"projected Pages artifact: {copied} tracked files ({size / 1024 / 1024:.1f} MiB)"
        )
        if size > MAX_ARTIFACT_BYTES:
            raise SystemExit(
                f"Pages artifact is {size / 1024 / 1024:.1f} MiB; safety ceiling is "
                f"{MAX_ARTIFACT_BYTES / 1024 / 1024:.1f} MiB"
            )
        if size > WARNING_ARTIFACT_BYTES:
            print(
                "warning: Pages artifact is "
                f"{size / 1024 / 1024:.1f} MiB; it exceeds the {WARNING_ARTIFACT_BYTES / 1024 / 1024:.0f} MiB review threshold "
                f"and remains below the {MAX_ARTIFACT_BYTES / 1024 / 1024:.1f} MiB release hard ceiling. "
                "Review growth and report retention before deployment."
            )
        return
    output = args.output if args.output.is_absolute() else REPO_ROOT / args.output
    copied, size, omitted = assemble(output)
    dangling = dangling_report_references(output)
    if dangling:
        raise SystemExit(
            "Pages projection would 404 on referenced reports: " + ", ".join(dangling)
        )
    print(
        f"assembled {copied} tracked files ({size / 1024 / 1024:.1f} MiB) at {output}"
    )
    paper_images = sum(1 for path in omitted if is_paper_extracted_image(Path(path)))
    full_text_variants = sum(
        1 for path in omitted if is_historical_full_text_variant(Path(path))
    )
    paper_pdfs = sum(1 for path in omitted if is_paper_pdf(Path(path)))
    visual_qa_screenshots = sum(
        1 for path in omitted if is_visual_qa_screenshot(Path(path))
    )
    office_paths = declared_archives(REPO_ROOT)
    source_documents = sum(path in office_paths for path in omitted)
    superseded_reports = (
        len(omitted)
        - paper_images
        - full_text_variants
        - paper_pdfs
        - visual_qa_screenshots
        - source_documents
    )
    print(
        f"omitted {len(omitted)} source-only assets "
        f"({paper_images} paper images, {full_text_variants} historical full-text variants, "
        f"{paper_pdfs} media PDFs, "
        f"{visual_qa_screenshots} visual-QA screenshots, "
        f"{source_documents} supporting Office sources, {superseded_reports} superseded dated reports); "
        "source copies remain in GitHub"
    )
    if args.check_size and size > MAX_ARTIFACT_BYTES:
        raise SystemExit(
            f"Pages artifact is {size / 1024 / 1024:.1f} MiB; safety ceiling is "
            f"{MAX_ARTIFACT_BYTES / 1024 / 1024:.1f} MiB"
        )
    if args.check_size and size > WARNING_ARTIFACT_BYTES:
        print(
            f"warning: Pages artifact is {size / 1024 / 1024:.1f} MiB; it exceeds the "
            f"{WARNING_ARTIFACT_BYTES / 1024 / 1024:.1f} MiB review threshold and remains below the "
            f"{MAX_ARTIFACT_BYTES / 1024 / 1024:.1f} MiB release hard ceiling. Review growth and report retention before deployment."
        )


if __name__ == "__main__":
    main()
