"""Series-level video hub enrichment derived from tracked YouTube channel payloads."""

from __future__ import annotations

from dataclasses import dataclass
import json
import re
from pathlib import Path


@dataclass(frozen=True)
class SeriesChannelSpec:
    """Authoritative metadata binding a bibliography Series work to its channel payload."""

    citation_key: str
    channel_key: str
    payload_rel: str
    overview: str
    keywords: tuple[str, ...]
    platform_label: str
    platform_url: str


SERIES_CHANNELS: dict[str, SeriesChannelSpec] = {
    "Friedman2026ActiveInferenceJournal500002": SeriesChannelSpec(
        citation_key="Friedman2026ActiveInferenceJournal500002",
        channel_key="institute",
        payload_rel="code/data/youtube_institute.json",
        overview=(
            "The Active Inference Institute's primary public video series, hosted and produced "
            "at the Institute YouTube channel and indexed on the video portal. Episodes span "
            "livestreams, guest streams, model streams, textbook cohorts, math/art streams, "
            "and applied Active Inference symposium recordings."
        ),
        keywords=(
            "Active Inference",
            "Free Energy Principle",
            "livestreams",
            "symposia",
            "textbook groups",
            "transcripts",
        ),
        platform_label="Active Inference Video Portal",
        platform_url="https://video.activeinference.institute/",
    ),
    "Friedman2026PersonalYouTube200Livestreams006": SeriesChannelSpec(
        citation_key="Friedman2026PersonalYouTube200Livestreams006",
        channel_key="personal",
        payload_rel="code/data/youtube_personal.json",
        overview=(
            "Personal public research and creative video archive covering pen-and-ink art "
            "livestreams, Synergetics and geometric explorations, independent researcher "
            "guides, myrmecology footage, and software demonstrations."
        ),
        keywords=(
            "livestreams",
            "Synergetics",
            "pen drawings",
            "entomology",
            "research software",
            "paper discussions",
        ),
        platform_label="Personal YouTube Playlists",
        platform_url="https://www.youtube.com/@danielarifriedman/playlists",
    ),
}


def _iso_day(upload_date: str) -> str:
    if isinstance(upload_date, str) and re.fullmatch(r"\d{8}", upload_date):
        return f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}"
    return ""


def series_hub_summary(repo_root: Path, citation_key: str, *, limit: int = 8) -> dict | None:
    """Return bounded, payload-verified summary facts and recent sessions for a video Series."""
    spec = SERIES_CHANNELS.get(citation_key)
    if spec is None:
        return None
    payload_path = repo_root / spec.payload_rel
    if not payload_path.is_file():
        return None
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    videos = payload.get("videos")
    if not isinstance(videos, list):
        return None
    valid = [v for v in videos if isinstance(v, dict) and v.get("id") and v.get("title")]
    if not valid:
        return None
    dates = sorted(d for v in valid if (d := _iso_day(str(v.get("upload_date", "")))))
    yearly_counts: dict[str, int] = {}
    for v in valid:
        day = _iso_day(str(v.get("upload_date", "")))
        if day:
            yr = day[:4]
            yearly_counts[yr] = yearly_counts.get(yr, 0) + 1
    ordered = sorted(
        valid,
        key=lambda v: (str(v.get("upload_date", "")), str(v.get("id", ""))),
        reverse=True,
    )
    transcript_dir = repo_root / "data" / "video-transcripts"
    transcript_count = sum(
        1 for v in valid if (transcript_dir / f"{v['id']}.txt").is_file()
    )
    recent = [
        {
            "id": str(v["id"]),
            "title": str(v["title"]),
            "date": _iso_day(str(v.get("upload_date", ""))),
            "page_href": f"../videos/{spec.channel_key}-{v['id']}.html",
        }
        for v in ordered[:limit]
    ]
    return {
        "spec": spec,
        "count": len(valid),
        "span_start": dates[0] if dates else "",
        "span_end": dates[-1] if dates else "",
        "transcript_count": transcript_count,
        "yearly_counts": dict(sorted(yearly_counts.items())),
        "recent": recent,
        "payload_rel": spec.payload_rel,
    }
