"""Render previews of archived paper figures from their GitHub source."""

from __future__ import annotations

import html
import re
from itertools import islice

from docxology_tools.paper_artifacts import PaperResources, encoded_path

RAW_ARCHIVE = "https://raw.githubusercontent.com/docxology/docxology/main/"
WORK_PREVIEW_LIMIT = 3
WORK_PREVIEW_MAX_BYTES = 256 * 1024


def figure_gallery_html(
    resources: PaperResources, work_title: str, *, work_page: bool = False
) -> str:
    """Show a bounded selection of Git-visible images and link the full archive."""
    images = resources.images
    if not images:
        return ""
    historical = resources.historical_image_source
    tree_url = resources.github_url + "/images"
    title = work_title.strip() or resources.folder.name
    thumbs = (
        tuple(
            islice(
                (image for image in images if image.stat().st_size <= WORK_PREVIEW_MAX_BYTES),
                WORK_PREVIEW_LIMIT,
            )
        )
        if work_page
        else images[:6]
    )
    thumbnails = []
    for image in thumbs:
        page = re.search(r"(page|slide)(\d+)", image.name)
        if historical:
            alt = (
                f"Historical figure from {title}, edition {historical['edition']}, "
                f"source {historical['source_pdf']}"
            )
        else:
            alt = f"Figure from {title}"
        alt += f", {page.group(1)} {page.group(2)}" if page else f" ({image.stem})"
        raw_url = RAW_ARCHIVE + encoded_path(image.relative_to(resources.repo_root).as_posix())
        href = raw_url if work_page else tree_url
        thumbnails.append(
            f'<a href="{html.escape(href)}" class="thumb-link">'
            f'<img src="{html.escape(raw_url)}" alt="{html.escape(alt)}" loading="lazy"></a>'
        )
    thumb_html = '<div class="image-thumbs">' + "".join(thumbnails) + "</div>" if thumbs else ""
    remaining = len(images) - len(thumbs)
    more = f' <span class="muted">+{remaining} more</span>' if remaining and thumbs else ""
    label = "Extracted Images"
    source_note = ""
    if historical:
        label = f"Historical figures (edition {historical['edition']})"
        extraction = resources.file(historical["file"])
        if work_page:
            source_note = (
                f'<span class="muted"> Source PDF {html.escape(historical["source_pdf"])} · '
                f'<a href="{html.escape(resources.url(extraction))}">Extracted text</a>.</span>'
            )
        else:
            source_note = (
                f'<span class="muted"> Source PDF: {html.escape(historical["source_pdf"])}; '
                f'extraction: <a href="{html.escape(resources.url(extraction, prefix="../../"))}">'
                f'{html.escape(historical["file"])}</a>.</span>'
            )
    if work_page:
        archive_label = f"{label} on GitHub" if historical else "Figures on GitHub"
    else:
        archive_label = f"{label} ({len(images)}) — GitHub"
    return (
        f'<a class="btn btn-outline" href="{html.escape(tree_url)}">'
        f'{html.escape(archive_label)}</a>{more}{source_note}{thumb_html}'
    )
