"""Render previews of archived paper figures and linked software media."""

from __future__ import annotations

import functools
import hashlib
import html
import json
import re
from itertools import islice
from pathlib import Path

from PIL import Image

from docxology_tools.paper_artifacts import PaperResources, encoded_path, read_source_text
from docxology_tools.work_visuals import is_generated_work_media, natural_image_sort_key

RAW_ARCHIVE = "https://raw.githubusercontent.com/docxology/docxology/main/"
WORK_PREVIEW_LIMIT = 3
WORK_PREVIEW_MAX_BYTES = 256 * 1024
WORK_FIGURES_DIR = "assets/work-figures"
WORK_FIGURES_MANIFEST = "data/work-figures-manifest.json"
WORK_FIGURES_MANIFEST_VERSION = "WorkFigures.v1"
WORK_FIGURE_MAX_EDGE = 400
WORK_FIGURE_MAX_BYTES = 64 * 1024
_WORK_FIGURE_THUMB_RE = re.compile(r"assets/work-figures/[A-Za-z0-9_.-]+\.webp")


def _is_tiny_or_strip_image(path: Path) -> bool:
    """Identify tiny icons or narrow horizontal strips so real diagrams lead."""
    try:
        with Image.open(path) as im:
            w0, h0 = im.size
    except Exception:
        return False
    return w0 < 150 or h0 < 110 or (max(w0, h0) / max(1, min(w0, h0))) >= 4.8


def select_work_preview_images(resources: PaperResources) -> tuple[Path, ...]:
    """Choose the bounded, de-duplicated work-page preview set.

    The thumbnail writer consumes this same selection so a generated local
    preview and its rendered ``<img>`` can never drift apart.
    """
    ordered = sorted(resources.images, key=natural_image_sort_key)
    under_cap = [img for img in ordered if img.stat().st_size <= WORK_PREVIEW_MAX_BYTES]
    # Skip duplicate watermarks/logos when a paper extracts dozens of slides.
    seen_digests: set[str] = set()
    unique: list[Path] = []
    for img in under_cap:
        if len(under_cap) >= 10:
            digest = hashlib.sha256(img.read_bytes()).hexdigest()
            if digest in seen_digests:
                continue
            seen_digests.add(digest)
        unique.append(img)
    substantial = [img for img in unique if not _is_tiny_or_strip_image(img)]
    decorative = [img for img in unique if _is_tiny_or_strip_image(img)]
    return tuple(islice([*substantial, *decorative], WORK_PREVIEW_LIMIT))


@functools.lru_cache(maxsize=8)
def _cached_work_figures_manifest(
    path: str, modified_ns: int, size: int
) -> dict[str, dict]:
    del modified_ns, size  # cache key only; the file content is authoritative
    try:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError, ValueError:
        return {}
    if (
        not isinstance(payload, dict)
        or payload.get("schema_version") != WORK_FIGURES_MANIFEST_VERSION
    ):
        return {}
    works = payload.get("works")
    return works if isinstance(works, dict) else {}


def load_work_figures_manifest(repo_root: Path) -> dict[str, dict]:
    """Load generated local figure previews keyed by canonical paper folder."""
    path = repo_root / WORK_FIGURES_MANIFEST
    try:
        info = path.stat()
    except OSError:
        return {}
    return _cached_work_figures_manifest(str(path), info.st_mtime_ns, info.st_size)


def work_figure_preview(
    resources: PaperResources, image: Path, asset_prefix: str
) -> tuple[str, int, int] | None:
    """Return a same-origin thumbnail URL and its intrinsic size, if generated."""
    works = load_work_figures_manifest(resources.repo_root)
    entry = works.get(resources.docs_path)
    if not isinstance(entry, dict):
        return None
    source = image.relative_to(resources.repo_root).as_posix()
    thumbs = entry.get("thumbs")
    if not isinstance(thumbs, list):
        return None
    for thumb in thumbs:
        if not isinstance(thumb, dict) or thumb.get("source") != source:
            continue
        path = thumb.get("path")
        width, height = thumb.get("width"), thumb.get("height")
        if (
            not isinstance(path, str)
            or _WORK_FIGURE_THUMB_RE.fullmatch(path) is None
            or type(width) is not int
            or type(height) is not int
            or not 1 <= width <= WORK_FIGURE_MAX_EDGE
            or not 1 <= height <= WORK_FIGURE_MAX_EDGE
        ):
            return None
        try:
            if not (resources.repo_root / path).is_file():
                return None
        except OSError:
            return None
        return asset_prefix + path, width, height
    return None


def _historical_images(resources: PaperResources, images: tuple[Path, ...]) -> set[Path]:
    """An extraction binds its originals and verified previews made from them."""
    originals = {image for image in images if not is_generated_work_media(image)}
    manifest = resources.file("social/images/manifest.json")
    if not manifest or not originals or len(originals) == len(images):
        return originals
    media = json.loads(read_source_text(manifest, limit=65536))
    if (
        not isinstance(media, dict)
        or media.get("schema_version") != "PaperMedia.v1"
        or media.get("folder") != resources.docs_path
        or not isinstance(media.get("images"), list)
    ):
        raise ValueError("Invalid historical gallery media manifest")
    sources = {path.relative_to(resources.repo_root).as_posix() for path in originals}
    generated = {
        path.relative_to(resources.repo_root).as_posix(): path
        for path in images if path not in originals
    }
    bound = originals.copy()
    seen = set()
    for entry in media["images"]:
        if (
            not isinstance(entry, dict)
            or not isinstance(entry.get("path"), str)
            or not isinstance(entry.get("source"), str)
            or entry["path"] in seen
        ):
            raise ValueError("Invalid historical gallery media entry")
        seen.add(entry["path"])
        preview = generated.get(entry["path"])
        if preview and entry.get("source") in sources:
            with preview.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() == entry.get("sha256"):
                    bound.add(preview)
    return bound


def figure_gallery_html(
    resources: PaperResources,
    work_title: str,
    *,
    work_page: bool = False,
    asset_prefix: str = "../",
) -> str:
    """Show bounded previews, preferring generated same-origin thumbnails.

    Work pages use local WebP previews when the generated manifest provides one
    and always retain the exact GitHub raw/tree links as source evidence.
    """
    images = resources.images
    if not images:
        return ""
    historical = resources.historical_image_source
    bound = _historical_images(resources, images) if historical else set()
    mixed = bool(bound) and len(bound) != len(images)
    tree_url = resources.github_url + "/images"
    title = work_title.strip() or resources.folder.name
    ordered = sorted(images, key=natural_image_sort_key)
    if work_page:
        thumbs = select_work_preview_images(resources)
    else:
        thumbs = tuple(ordered[:6])
    thumbnails = []
    for image in thumbs:
        page = re.search(r"(page|slide)(\d+)", image.name)
        if historical and image in bound:
            alt = (
                f"Historical figure from {title}, edition {historical['edition']}, "
                f"source {historical['source_pdf']}"
            )
        else:
            alt = f"Figure from {title}"
        alt += f", {page.group(1)} {page.group(2)}" if page else f" ({image.stem})"
        caption_txt = f"{page.group(1).title()} {page.group(2)}" if page else image.stem
        if mixed and historical and image in bound:
            caption_txt += f" · edition {historical['edition']}"
        raw_url = RAW_ARCHIVE + encoded_path(
            image.relative_to(resources.repo_root).as_posix()
        )
        local = (
            work_figure_preview(resources, image, asset_prefix) if work_page else None
        )
        if local is None:
            src_url, size_attrs = raw_url, ""
        else:
            src_url, width, height = local
            size_attrs = f' width="{width}" height="{height}"'
        href = raw_url if work_page else tree_url
        caption_html = (
            f'<span class="thumb-caption">{html.escape(caption_txt)}</span>'
            if work_page
            else ""
        )
        thumbnails.append(
            f'<a href="{html.escape(href)}" class="thumb-link">'
            f'<img src="{html.escape(src_url)}" alt="{html.escape(alt)}"{size_attrs} loading="lazy" decoding="async">'
            f"{caption_html}</a>"
        )
    grid_class = "image-thumbs figure-gallery-grid" if work_page else "image-thumbs"
    thumb_html = (
        f'<div class="{grid_class}">' + "".join(thumbnails) + "</div>" if thumbs else ""
    )
    remaining = len(images) - len(thumbs)
    more = (
        f' <span class="muted">+{remaining} more</span>' if remaining and thumbs else ""
    )
    label = "Extracted Images"
    source_note = ""
    if historical and bound:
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
                f"{html.escape(historical['file'])}</a>.</span>"
            )
        if mixed:
            source_note = f' <span class="muted">{html.escape(label)}</span>' + source_note
            label = "Figures and previews"
    if work_page:
        archive_label = f"{label} on GitHub" if bound else "Figures on GitHub"
    else:
        archive_label = f"{label} ({len(images)}) — GitHub"
    return (
        f'<a class="btn btn-outline" href="{html.escape(tree_url)}">'
        f"{html.escape(archive_label)}</a>{more}{source_note}{thumb_html}"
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
                f"{html.escape(figure['caption'])}</a></li>"
            )
            continue
        cards.append(
            '<figure class="artwork-figure work-software-figure">'
            f'<a href="{html.escape(figure["source"])}">'
            f'<img src="{html.escape(prefix + figure["path"])}" alt="{html.escape(figure["alt"])}" '
            f'width="{html.escape(str(figure["width"]))}" height="{html.escape(str(figure["height"]))}" '
            f'loading="lazy" decoding="async"></a>'
            f"<figcaption>{html.escape(figure['caption'])} {html.escape(figure['attribution'])}. "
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
