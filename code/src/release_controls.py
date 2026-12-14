"""Shared control-tail policy for deterministic release metadata.

Some generated records necessarily describe the commit immediately before the
record itself is committed.  The Pages manifest, release-integrity envelope,
and dated public-source review are examples: treating their own control-only
commit as a new content revision would make every no-write check permanently
stale.  This module owns the deliberately narrow definition of those control
paths and the first-parent history walk used to find the last payload commit.

It is not a release-attestation shortcut.  Post-deploy evidence must continue
to bind to the exact deployed ``HEAD`` through its explicit exact-revision
mode.
"""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from datetime import date
from pathlib import Path
import re


CONTROL_FILES = frozenset(
    {
        Path("GENERATED.md"),
        Path("data/agent-index.json"),
        Path("data/generated-manifest.json"),
        Path("data/pages-artifact-manifest.json"),
        Path("data/release-integrity.json"),
    }
)

# These reports are derived control receipts, not curated content.  Keep the
# patterns rooted at ``reports/`` in ``is_control_path``; a nested path must
# never be able to impersonate a control record.
CONTROL_REPORT_PATTERNS = (
    "asset_size_*.json",
    "pages_artifact_growth_*.json",
    "public_source_review_*.json",
    "public_source_review_*.md",
)
_CONTROL_REPORT_NAME = re.compile(
    r"^(asset_size|pages_artifact_growth|public_source_review)_(\d{4}-\d{2}-\d{2})(\.json|\.md)$"
)
_CONTROL_REPORT_SUFFIXES = {
    "asset_size": {".json"},
    "pages_artifact_growth": {".json"},
    "public_source_review": {".json", ".md"},
}


def _is_control_report_name(name: str) -> bool:
    """Accept only recognized, date-stamped control receipts."""
    match = _CONTROL_REPORT_NAME.fullmatch(name)
    if match is None:
        return False
    kind, raw_date, suffix = match.groups()
    if suffix not in _CONTROL_REPORT_SUFFIXES[kind]:
        return False
    try:
        date.fromisoformat(raw_date)
    except ValueError:
        return False
    return True


def is_control_path(path: Path) -> bool:
    """Return whether a repository-relative path is control metadata.

    ``Path.match`` suffix-matches directory-containing patterns, which would
    let ``untrusted/reports/...`` evade payload provenance.  Require the exact
    top-level ``reports/`` parent before matching a control report name.
    """
    if path in CONTROL_FILES:
        return True
    return path.parent == Path("reports") and _is_control_report_name(path.name)


# CI configuration that can never reach a release payload: ``.github`` is an
# excluded root of the Pages projection (``build_pages_artifact.EXCLUDED_ROOTS``)
# and no generator reads these files.  A commit that changes only them (the
# routine Dependabot action bump) therefore leaves the payload anchor where it
# was instead of staling every committed control record.  This is not a control
# path: settle still commits these files as payload, and ``.github/README.md``
# (a generated output) and the ``.github`` docs stay ordinary payload.
_PAYLOAD_NEUTRAL_FILES = frozenset({Path(".github/dependabot.yml")})
_WORKFLOW_FILE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$")
_COMMIT_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def is_payload_neutral_path(path: Path) -> bool:
    """Return whether a path is CI configuration outside every release payload.

    Only exact top-level ``.github/workflows/*.yml`` files and
    ``.github/dependabot.yml`` qualify; nested or look-alike paths remain
    payload, mirroring the exact-parent rule of ``is_control_path``.
    """
    if path in _PAYLOAD_NEUTRAL_FILES:
        return True
    return (
        path.parent == Path(".github/workflows")
        and _WORKFLOW_FILE_NAME.fullmatch(path.name) is not None
    )


def _carries_no_payload(paths: list[Path]) -> bool:
    return all(is_control_path(path) or is_payload_neutral_path(path) for path in paths)


def latest_payload_commit(
    head: str,
    parent_for: Callable[[str], str | None],
    changed_paths_for: Callable[[str], list[Path]],
    parents_for: Callable[[str], list[str]] | None = None,
    tree_for: Callable[[str], str | None] | None = None,
    diff_paths_for: Callable[[str, str], list[Path]] | None = None,
) -> str:
    """Return the latest payload commit reachable for provenance binding.

    A commit is skipped when every path it changes is control metadata
    (``is_control_path``) or payload-neutral CI configuration
    (``is_payload_neutral_path``); any other path makes it the payload commit.
    Explicit collaborators keep the decision testable with a small local
    fixture rather than coupling it to the caller's checkout.

    When ``parents_for`` and ``tree_for`` are supplied, a merge commit whose
    tree is identical to one of its parents is stepped through to that parent:
    a synthetic PR merge ref's first parent is the base branch, so its
    first-parent diff is the entire branch and the commit-bound provenance
    recorded on the branch tip could never resolve there. Otherwise a merge is
    judged by its first-parent diff like any other commit. When that diff
    carries payload and ``diff_paths_for(parent, commit)`` is supplied, a later
    parent from which the merge differs only by control or payload-neutral
    paths is stepped through instead: GitHub's "Update branch" merges the base
    into a PR with the PR branch as first parent, so a workflow-only PR updated
    that way differs from the base only by its workflow files. A true content
    merge differs from every parent by payload and stops the walk.
    """
    candidate = head
    while True:
        parent = parent_for(candidate)
        if not parent:
            return candidate
        parents = parents_for(candidate) if parents_for is not None else [parent]
        if len(parents) > 1 and tree_for is not None:
            candidate_tree = tree_for(candidate)
            if candidate_tree:
                match = next(
                    (p for p in parents if tree_for(p) == candidate_tree),
                    None,
                )
                if match is not None:
                    candidate = match
                    continue
        if _carries_no_payload(changed_paths_for(candidate)):
            candidate = parent
            continue
        if len(parents) > 1 and diff_paths_for is not None:
            match = next(
                (
                    p
                    for p in parents[1:]
                    if _carries_no_payload(diff_paths_for(p, candidate))
                ),
                None,
            )
            if match is not None:
                candidate = match
                continue
        return candidate


def _first_parent(repo_root: Path, commit: str) -> str | None:
    result = subprocess.run(
        ["git", "show", "-s", "--format=%P", commit],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        return None
    parents = result.stdout.split()
    return parents[0] if parents else None


def _changed_paths(repo_root: Path, commit: str) -> list[Path]:
    """Return first-parent diff paths, failing closed for unresolved history."""
    parent = _first_parent(repo_root, commit)
    if not parent:
        return []
    return _diff_paths(repo_root, parent, commit)


def _diff_paths(repo_root: Path, parent: str, commit: str) -> list[Path]:
    """Return the paths that differ between two commits, failing closed."""
    result = subprocess.run(
        [
            "git",
            "diff-tree",
            "--no-commit-id",
            "--name-only",
            "-r",
            "-z",
            parent,
            commit,
        ],
        cwd=repo_root,
        check=False,
        capture_output=True,
    stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        return [Path(".unresolved-source-revision")]
    return [
        Path(raw)
        for raw in result.stdout.decode("utf-8", errors="surrogateescape").split("\0")
        if raw
    ]


def _parents(repo_root: Path, commit: str) -> list[str]:
    result = subprocess.run(
        ["git", "show", "-s", "--format=%P", commit],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    stdin=subprocess.DEVNULL)
    return result.stdout.split() if result.returncode == 0 else []


def _tree(repo_root: Path, commit: str) -> str | None:
    result = subprocess.run(
        ["git", "rev-parse", "--verify", f"{commit}^{{tree}}"],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    stdin=subprocess.DEVNULL)
    return result.stdout.strip() if result.returncode == 0 else None


def is_source_commit_sha(value: object) -> bool:
    """Return whether a value is a full lowercase Git commit name."""
    return bool(value and _COMMIT_SHA_RE.fullmatch(str(value)))


def payload_trees_match(repo_root: Path, left: str, right: str) -> bool:
    """Return whether two revisions carry an identical release payload.

    A squash- or rebase-style merge creates a new first-parent commit whose
    tree is the PR branch's control-tail tree.  The committed manifest names
    the branch's payload commit, so the two revisions differ only by control
    metadata even though that payload commit is not an ancestor of the merge.
    Judge resolvable revisions by their trees: any difference beyond control
    metadata or payload-neutral CI configuration, a malformed revision, or
    unreadable history fails closed.
    """
    if left == right:
        return is_source_commit_sha(left)
    if (
        not left
        or not right
        or not _COMMIT_SHA_RE.fullmatch(left)
        or not _COMMIT_SHA_RE.fullmatch(right)
    ):
        return False
    if _tree(repo_root, left) is None or _tree(repo_root, right) is None:
        return False
    return _carries_no_payload(_diff_paths(repo_root, left, right))


def source_payload_commit(repo_root: Path) -> str:
    """Return the revision that last changed release payload content.

    A missing or unresolved Git checkout is represented as ``"unknown"`` so
    a normal local diagnostic can report its limitation while strict release
    validation still rejects it.
    """
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    stdin=subprocess.DEVNULL)
    head = result.stdout.strip() if result.returncode == 0 else "unknown"
    if head == "unknown":
        return head
    return latest_payload_commit(
        head,
        lambda commit: _first_parent(repo_root, commit),
        lambda commit: _changed_paths(repo_root, commit),
        parents_for=lambda commit: _parents(repo_root, commit),
        tree_for=lambda commit: _tree(repo_root, commit),
        diff_paths_for=lambda parent, commit: _diff_paths(repo_root, parent, commit),
    )


def source_tree_sha(repo_root: Path, commit: str) -> str:
    """Return the exact tree for a declared source revision or ``unknown``."""
    if not commit or commit == "unknown":
        return "unknown"
    result = subprocess.run(
        ["git", "rev-parse", "--verify", f"{commit}^{{tree}}"],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    stdin=subprocess.DEVNULL)
    return result.stdout.strip() if result.returncode == 0 else "unknown"
