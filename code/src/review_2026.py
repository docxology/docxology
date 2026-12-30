"""Edition VII publication starts, keyed by permanent citation key in film order."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from functools import lru_cache
from html import escape
from pathlib import Path

VIDEO_URL = "https://www.youtube.com/watch?v=az3BW3_ymPo"
ROOT = Path(__file__).resolve().parents[2]
TIMELINE = ROOT / "data" / "review-2026.tsv"


@dataclass(frozen=True)
class Segment:
    start: str
    seconds: int
    chapter: str

    @property
    def url(self) -> str:
        return f"{VIDEO_URL}&t={self.seconds}s"


def load_segments(path: Path) -> dict[str, Segment]:
    """Reject ambiguous keys, clock errors and reordered or partial release data."""
    segments = {}
    previous = 0
    with path.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        if next(rows, None) != ["citation_key", "start", "chapter"]:
            raise ValueError("Expected citation_key, start and chapter in the review index")
        for key, start, chapter in rows:
            if not re.fullmatch(r"[A-Za-z0-9_-]+", key) or key in segments:
                raise ValueError(f"Invalid or duplicate review key {key!r}")
            if not re.fullmatch(r"\d{2}:[0-5]\d:[0-5]\d", start) or not chapter.strip():
                raise ValueError(f"Invalid review time or chapter for {key}")
            hours, minutes, seconds = map(int, start.split(":"))
            total = hours * 3600 + minutes * 60 + seconds
            if not previous < total < 19_504:  # Published runtime 05:25:04
                raise ValueError(f"Out-of-order or out-of-range review time for {key}")
            segments[key] = Segment(start, total, chapter)
            previous = total
    if len(segments) != 175:
        raise ValueError(f"Expected 175 Edition VII segments, got {len(segments)}")
    return segments


@lru_cache(maxsize=4)
def _timeline(path: Path, modified_ns: int) -> dict[str, Segment]:
    return load_segments(path)


def segment_for(key: str, *, repo_root: Path = ROOT) -> Segment | None:
    """Isolated catalogs may omit the film. Never borrow another checkout's data."""
    path = repo_root / "data" / "review-2026.tsv"
    try:
        modified_ns = path.stat().st_mtime_ns
    except FileNotFoundError:
        if repo_root == ROOT:
            raise
        return None
    return _timeline(path, modified_ns).get(key)


def review_link(
    key: str, title: str, *, button: bool = False, repo_root: Path = ROOT
) -> str:
    """Render the same deep link in an archive row or a work's primary actions."""
    segment = segment_for(key, repo_root=repo_root)
    if segment is None:
        return ""
    classes = "btn btn-outline review-link" if button else "review-link"
    label = f"2026 Review · {segment.start}"
    return (
        f'<a class="{classes}" href="{escape(segment.url)}" '
        f'aria-label="{label} — Watch {escape(title)} on YouTube" '
        f'title="YouTube · {escape(segment.chapter)}">'
        f'<span aria-hidden="true">▶ </span>{label}</a>'
    )
