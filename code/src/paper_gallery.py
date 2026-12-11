"""Render previews of archived paper figures and linked software media."""

from __future__ import annotations

import html
import re
from itertools import islice
from pathlib import Path

from PIL import Image

from docxology_tools.paper_artifacts import PaperResources, encoded_path
from docxology_tools.work_visuals import natural_image_sort_key

RAW_ARCHIVE = "https://raw.githubusercontent.com/docxology/docxology/main/"
WORK_PREVIEW_LIMIT = 3
WORK_PREVIEW_MAX_BYTES = 256 * 1024


def _is_tiny_or_strip_image(path: Path) -> bool:
    """Identify tiny icons or narrow horizontal strips so real diagrams lead."""
    try:
        with Image.open(path) as im:
            w0, h0 = im.size
    except Exception:
        return False
    return w0 < 150 or h0 < 110 or (max(w0, h0) / max(1, min(w0, h0))) >= 4.8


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
    ordered = sorted(images, key=natural_image_sort_key)
    if work_page:
        under_cap = [img for img in ordered if img.stat().st_size <= WORK_PREVIEW_MAX_BYTES]
        # Skip duplicate watermarks/logos when a paper extracts dozens of slides
        seen_digests: set[str] = set()
        unique: list[Path] = []
        for img in under_cap:
            if len(under_cap) >= 10:
                import hashlib
                hv = hashlib.sha256(img.read_bytes()).hexdigest()
                if hv in seen_digests:
                    continue
                seen_digests.add(hv)
            unique.append(img)
        substantial = [img for img in unique if not _is_tiny_or_strip_image(img)]
        decorative = [img for img in unique if _is_tiny_or_strip_image(img)]
        thumbs = tuple(islice([*substantial, *decorative], WORK_PREVIEW_LIMIT))
    else:
        thumbs = tuple(ordered[:6])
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
        caption_txt = f"{page.group(1).title()} {page.group(2)}" if page else image.stem
        raw_url = RAW_ARCHIVE + encoded_path(image.relative_to(resources.repo_root).as_posix())
        href = raw_url if work_page else tree_url
        caption_html = (
            f'<span class="thumb-caption">{html.escape(caption_txt)}</span>'
            if work_page
            else ""
        )
        thumbnails.append(
            f'<a href="{html.escape(href)}" class="thumb-link">'
            f'<img src="{html.escape(raw_url)}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'
            f"{caption_html}</a>"
        )
    grid_class = "image-thumbs figure-gallery-grid" if work_page else "image-thumbs"
    thumb_html = f'<div class="{grid_class}">' + "".join(thumbnails) + "</div>" if thumbs else ""
    remaining = len(images) - len(thumbs)
    more = f' <span class="muted">+{remaining} more</span>' if remaining and thumbs else ""
    label = "Extracted Images"
    source_note = ""
    if historical:
        label = f"Historical figures (edition {historical['edition']})"
        extraction = resources.file(historical["file"])
        extraction_url = (
            RAW_ARCHIVE
            + encoded_path(extraction.relative_to(resources.repo_root).as_posix())
            if extraction
            else ""
        )
        if work_page:
            source_note = (
                f'<span class="muted"> Source PDF {html.escape(historical["source_pdf"])} · '
                f'<a href="{html.escape(extraction_url)}">Extracted text</a>.</span>'
            )
        else:
            source_note = (
                f'<span class="muted"> Source PDF: {html.escape(historical["source_pdf"])}; '
                f'extraction: <a href="{html.escape(extraction_url)}">'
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


def software_gallery_html(figures: list[dict], *, prefix: str = "../") -> str:
    """Render verified hosted software figures and pinned upstream diagram links."""
    if not figures:
        return ""
    cards = []
    links = []
    for figure in figures:
        if "path" not in figure:
            links.append(
                f'<li><a href="{html.escape(figure["source"])}">'
                f'{html.escape(figure["caption"])}</a></li>'
            )
            continue
        cards.append(
            '<figure class="artwork-figure work-software-figure">'
            f'<a href="{html.escape(figure["source"])}">'
            f'<img src="{html.escape(prefix + figure["path"])}" alt="{html.escape(figure["alt"])}" '
            f'width="{html.escape(str(figure["width"]))}" height="{html.escape(str(figure["height"]))}" '
            f'loading="lazy" decoding="async"></a>'
            f'<figcaption>{html.escape(figure["caption"])} {html.escape(figure["attribution"])}. '
            f'<a href="{html.escape(figure["source"])}">Original figure</a> · '
            f'<a href="{html.escape(prefix + figure["license_path"])}">{html.escape(figure["license"])} copy</a> · '
            f'<a href="{html.escape(figure["license_source"])}">Upstream license</a>'
            "</figcaption></figure>"
        )
    parts = []
    if cards:
        parts.append('<div class="work-figure-cards">' + "".join(cards) + "</div>")
    if links:
        parts.append('<ul class="work-figure-links">' + "".join(links) + "</ul>")
    return "".join(parts)
