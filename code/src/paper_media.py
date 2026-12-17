"""Deterministic posting-media bundles for every archived paper folder.

The bundle lives beside the paper's source images so the site gallery and the
social posting queue can share one WebP set:

* ``papers/<folder>/images/cover.webp``
* ``papers/<folder>/images/highlight-1.webp`` ... ``highlight-4.webp``
* ``papers/<folder>/social/images/manifest.json`` (``PaperMedia.v1``)

A local PDF is rendered with PyMuPDF; folders without a local PDF reuse the
already generated work cover and work-figure thumbnails.  Nothing here touches
the network, and generated images never replace an archived ``pageN_imgM.*``
source file.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator, Mapping, Sequence

from PIL import Image

from docxology_tools.generated_outputs import (
    read_generated_output_text,
    safe_generated_output_path,
    stable_generated_output_timestamp,
)
from docxology_tools.report_paths import generated_timestamp
from docxology_tools.site_nav import canonical_work_key
from docxology_tools.work_visuals import natural_image_sort_key

PAPER_MEDIA_SCHEMA_VERSION = "PaperMedia.v1"
SCHEMA_VERSION = PAPER_MEDIA_SCHEMA_VERSION

MEDIA_DIR = "images"
MANIFEST_DIR = "social/images"
MANIFEST_NAME = "manifest.json"

COVER_NAME = "cover.webp"
HIGHLIGHT_PREFIX = "highlight-"
HIGHLIGHT_LIMIT = 4

COVER_MAX_WIDTH = 900
HIGHLIGHT_MAX_EDGE = 1200
MEDIA_MAX_BYTES = 300 * 1024
WEBP_QUALITY = 80
_WEBP_QUALITIES = (WEBP_QUALITY, 70, 60, 50, 40)
_WEBP_DOWNSCALE = 0.85
_WEBP_DOWNSCALE_ROUNDS = 6

MIN_SOURCE_EDGE = 150
MIN_SOURCE_BYTES = 8 * 1024
_SOURCE_IMAGE_SUFFIXES = frozenset({".png", ".jpg", ".jpeg", ".gif", ".webp"})

WORK_COVERS_DIR = "assets/work-covers"
WORK_COVERS_MANIFEST = "data/work-covers-manifest.json"
WORK_FIGURES_MANIFEST = "data/work-figures-manifest.json"

_PAGE_OR_FIGURE_RE = re.compile(r"(?:page|fig(?:ure)?)[\s_-]*\d+", re.I)
_SOURCE_PAGE_RE = re.compile(r"page[\s_-]*(\d+)", re.I)
_GENERATED_IMAGE_RE = re.compile(r"(?:cover|highlight-\d+)\.webp", re.I)


class PaperMediaError(ValueError):
    """A paper media bundle cannot be planned from the current inputs."""


@dataclass(frozen=True)
class MediaImage:
    """One image payload and its manifest entry."""

    entry: dict[str, object]
    payload: bytes


@dataclass(frozen=True)
class PaperMediaPlan:
    """Everything one paper folder needs, rendered but not yet written."""

    folder: str
    manifest_path: Path
    manifest: dict[str, object]
    manifest_bytes: bytes
    images: tuple[tuple[Path, bytes], ...]

    @property
    def image_count(self) -> int:
        return len(self.images)


def _folder_component(folder: str | Path) -> str:
    text = str(folder).replace("\\", "/").strip().rstrip("/")
    if text.startswith("papers/"):
        text = text[len("papers/") :]
    if not text or "/" in text or text in {".", ".."} or text.startswith("."):
        raise PaperMediaError(f"Invalid paper folder: {folder!r}")
    return text


def paper_folder_rel(folder: str | Path) -> str:
    """Return the canonical ``papers/<folder>/`` prefix."""
    return f"papers/{_folder_component(folder)}/"


def cover_rel_path(folder: str | Path) -> str:
    """Return the repo-relative cover WebP path for one paper folder."""
    return f"{paper_folder_rel(folder)}{MEDIA_DIR}/{COVER_NAME}"


def highlight_rel_path(folder: str | Path, index: int) -> str:
    """Return the repo-relative highlight WebP path for one paper folder."""
    if type(index) is not int or index < 1 or index > HIGHLIGHT_LIMIT:
        raise PaperMediaError(f"Highlight index out of range: {index!r}")
    return f"{paper_folder_rel(folder)}{MEDIA_DIR}/{HIGHLIGHT_PREFIX}{index}.webp"


def manifest_rel_path(folder: str | Path) -> str:
    """Return the repo-relative PaperMedia.v1 manifest path."""
    return f"{paper_folder_rel(folder)}{MANIFEST_DIR}/{MANIFEST_NAME}"


def paper_media_folders(repo_root: Path) -> tuple[str, ...]:
    """Return every real, non-hidden paper folder in deterministic order."""
    papers = repo_root.resolve() / "papers"
    if not papers.is_dir():
        return ()
    names = [
        entry.name
        for entry in papers.iterdir()
        if entry.is_dir() and not entry.is_symlink() and not entry.name.startswith(".")
    ]
    return tuple(sorted(names))


def selected_paper_folders(
    repo_root: Path, folders: Sequence[str] | None = None
) -> tuple[str, ...]:
    """Return either every paper folder or the explicitly requested subset."""
    available = paper_media_folders(repo_root)
    if folders is None:
        return available
    if isinstance(folders, str):
        folders = (folders,)
    selected: set[str] = set()
    for token in folders:
        name = _folder_component(token)
        if name not in available:
            raise PaperMediaError(f"Unknown paper folder: {token!r}")
        selected.add(name)
    return tuple(sorted(selected))


def _read_json(path: Path) -> object | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise PaperMediaError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise PaperMediaError(f"Invalid JSON in {path}: {exc}") from exc


def _clean_text(value: object) -> str:
    if not isinstance(value, str):
        return ""
    return " ".join(value.split()).strip()


def _works_by_folder(repo_root: Path) -> dict[str, dict]:
    payload = _read_json(repo_root.resolve() / "data" / "works.json")
    works = payload.get("works") if isinstance(payload, dict) else None
    if not isinstance(works, list):
        return {}
    index: dict[str, dict] = {}
    for work in works:
        if not isinstance(work, dict):
            continue
        docs = work.get("docs_path")
        if not isinstance(docs, str) or not docs.startswith("papers/"):
            continue
        key = docs.rstrip("/") + "/"
        if key.count("/") == 2 and key.endswith("/"):
            index.setdefault(key, work)
    return index


def _metadata(folder: Path) -> dict:
    payload = _read_json(folder / "metadata.json")
    return payload if isinstance(payload, dict) else {}


def _identity(
    folder: Path, metadata: Mapping[str, object], work: Mapping[str, object] | None
) -> tuple[str, str]:
    raw_key = _clean_text((work or {}).get("citation_key")) or _clean_text(
        metadata.get("citation_key")
    )
    citation_key = raw_key or folder.name
    title = (
        _clean_text(metadata.get("title"))
        or _clean_text((work or {}).get("title"))
        or re.sub(r"^\d{4}_", "", folder.name).replace("_", " ").strip()
        or folder.name
    )
    return citation_key, title


def resolve_primary_pdf(folder: Path, metadata: Mapping[str, object]) -> Path | None:
    """Resolve ``primary_pdf``, the only PDF, or the first PDF lexicographically.

    This mirrors ``PaperResources.primary_pdf`` precedence while keeping the
    declared-version fallback deterministic when several archived PDFs exist
    and no edition is explicitly named.
    """
    pdfs = sorted(
        (
            path
            for path in folder.iterdir()
            if path.is_file()
            and not path.is_symlink()
            and path.suffix.lower() == ".pdf"
        ),
        key=lambda path: path.name,
    )
    declared = metadata.get("primary_pdf")
    if isinstance(declared, str) and declared:
        for pdf in pdfs:
            if pdf.name == declared:
                return pdf
    if len(pdfs) == 1:
        return pdfs[0]
    return pdfs[0] if pdfs else None


def _source_page(value: str) -> int | None:
    match = _SOURCE_PAGE_RE.search(value)
    if match is None:
        return None
    page = int(match.group(1))
    return page if page > 0 else None


def _prefers_page_or_figure(path: Path) -> bool:
    return _PAGE_OR_FIGURE_RE.search(path.stem) is not None


def _page_alt(title: str, page: int) -> str:
    return f"Page {page} of {title}"


def _highlight_alt(title: str, page: int | None) -> str:
    return f"Figure from {title}, page {page}" if page else f"Figure from {title}"


def _highlight_caption(page: int | None) -> str:
    return f"Highlight figure · page {page}" if page else "Highlight figure"


def _page_caption(page: int) -> str:
    return f"Page screenshot · page {page}"


def _fit_image(
    image: Image.Image,
    *,
    max_width: int | None = None,
    max_edge: int | None = None,
) -> Image.Image:
    width, height = image.size
    if width < 1 or height < 1:
        raise PaperMediaError("Cannot encode an empty image")
    scale = 1.0
    if max_width is not None and width > max_width:
        scale = min(scale, max_width / width)
    if max_edge is not None and max(width, height) > max_edge:
        scale = min(scale, max_edge / max(width, height))
    if scale >= 1.0:
        return image
    size = (max(1, round(width * scale)), max(1, round(height * scale)))
    return image.resize(size, Image.Resampling.LANCZOS)


def _to_rgb(image: Image.Image) -> Image.Image:
    if image.mode == "RGB":
        return image
    if image.mode in {"RGBA", "LA"} or "transparency" in image.info:
        rgba = image.convert("RGBA")
        background = Image.new("RGB", rgba.size, (255, 255, 255))
        background.paste(rgba, mask=rgba.getchannel("A"))
        return background
    return image.convert("RGB")


def _encode_webp(
    image: Image.Image, max_bytes: int = MEDIA_MAX_BYTES
) -> tuple[bytes, int, int]:
    """Encode with the same quality/byte-cap loop used for work figures."""
    frame = _to_rgb(image)
    frame.info.pop("icc_profile", None)
    frame.info.pop("exif", None)
    frame.info.pop("xmp", None)
    current = frame
    for _ in range(_WEBP_DOWNSCALE_ROUNDS):
        for quality in _WEBP_QUALITIES:
            buffer = io.BytesIO()
            current.save(buffer, "WEBP", quality=quality, method=6)
            payload = buffer.getvalue()
            if len(payload) <= max_bytes:
                return payload, current.width, current.height
        width, height = current.size
        smaller = (
            max(1, round(width * _WEBP_DOWNSCALE)),
            max(1, round(height * _WEBP_DOWNSCALE)),
        )
        if smaller == current.size:
            break
        current = current.resize(smaller, Image.Resampling.LANCZOS)
    raise PaperMediaError(f"WebP exceeds {max_bytes} bytes after bounded downscaling")


def _webp_payload(
    image: Image.Image,
    *,
    max_width: int | None = None,
    max_edge: int | None = None,
) -> tuple[bytes, int, int]:
    fitted = _fit_image(image, max_width=max_width, max_edge=max_edge)
    return _encode_webp(fitted)


def _pymupdf():
    try:
        import pymupdf  # type: ignore[import-not-found]
    except ImportError:  # pragma: no cover - declared optional extra
        try:
            import fitz as pymupdf  # type: ignore[import-not-found,no-redef]
        except ImportError as exc:
            raise PaperMediaError(
                "pymupdf is required to render paper media from a local PDF"
            ) from exc
    return pymupdf


def _render_pdf_page(
    document,
    page_index: int,
    *,
    max_width: int | None = None,
    max_edge: int | None = None,
) -> tuple[bytes, int, int] | None:
    try:
        page = document.load_page(page_index)
        rect = page.rect
    except Exception:
        return None
    if rect.width <= 0 or rect.height <= 0:
        return None
    if max_width is not None:
        zoom = max_width / rect.width
    else:
        zoom = (max_edge or HIGHLIGHT_MAX_EDGE) / max(rect.width, rect.height)
    # Bound pathological page sizes while retaining a crisp 900/1200 px raster
    # for ordinary manuscript pages.
    zoom = min(zoom, 4.0)
    if zoom <= 0:
        return None
    pymupdf = _pymupdf()
    try:
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
    except Exception:
        return None
    if pixmap.width < 1 or pixmap.height < 1:
        return None
    image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
    try:
        return _webp_payload(image, max_width=max_width, max_edge=max_edge)
    finally:
        image.close()


def _render_pdf_media(
    pdf: Path,
    *,
    cover_width: int,
    highlight_edge: int,
    include_screenshots: bool,
) -> tuple[
    tuple[bytes, int, int] | None,
    list[tuple[int, tuple[bytes, int, int]]],
]:
    """Render page 1 and, when asked, pages 2/middle/last in one PDF open."""
    pymupdf = _pymupdf()
    try:
        document = pymupdf.open(pdf)
    except Exception:
        return None, []
    cover: tuple[bytes, int, int] | None = None
    screenshots: list[tuple[int, tuple[bytes, int, int]]] = []
    page_count = 0
    try:
        page_count = int(getattr(document, "page_count", 0) or 0)
        if page_count >= 1:
            cover = _render_pdf_page(document, 0, max_width=cover_width)
        if include_screenshots and page_count >= 3:
            pages = sorted({2, (page_count + 1) // 2, page_count})
            for page_number in pages:
                rendered = _render_pdf_page(
                    document, page_number - 1, max_edge=highlight_edge
                )
                if rendered is not None:
                    screenshots.append((page_number, rendered))
    finally:
        document.close()
    return cover, screenshots


def _local_highlight_sources(folder: Path) -> list[Path]:
    """Rank real image sources: page/figure names first, then natural order."""
    images_dir = folder / MEDIA_DIR
    if not images_dir.is_dir() or images_dir.is_symlink():
        return []
    candidates: list[Path] = []
    for path in images_dir.iterdir():
        try:
            if path.is_symlink() or not path.is_file():
                continue
        except OSError:
            continue
        if _GENERATED_IMAGE_RE.fullmatch(path.name):
            continue
        if path.suffix.lower() not in _SOURCE_IMAGE_SUFFIXES:
            continue
        candidates.append(path)
    return sorted(
        candidates,
        key=lambda path: (
            0 if _prefers_page_or_figure(path) else 1,
            natural_image_sort_key(path),
            path.name,
        ),
    )


def _render_local_highlight(
    raw: bytes, highlight_edge: int
) -> tuple[bytes, int, int] | None:
    try:
        with Image.open(io.BytesIO(raw)) as image:
            image.load()
            width, height = image.size
            if width < MIN_SOURCE_EDGE or height < MIN_SOURCE_EDGE:
                return None
            return _webp_payload(image, max_edge=highlight_edge)
    except OSError, ValueError, Image.DecompressionBombError:
        return None


def _select_local_highlights(
    folder: Path, highlight_edge: int
) -> tuple[list[tuple[Path, tuple[bytes, int, int]]], bool]:
    """Return up to four rendered highlights plus whether two or more were usable."""
    rendered: list[tuple[Path, tuple[bytes, int, int]]] = []
    seen_digests: set[str] = set()
    for source in _local_highlight_sources(folder):
        if len(rendered) >= HIGHLIGHT_LIMIT:
            break
        try:
            raw = source.read_bytes()
        except OSError:
            continue
        if len(raw) < MIN_SOURCE_BYTES:
            continue
        digest = hashlib.sha256(raw).hexdigest()
        if digest in seen_digests:
            continue
        rendered_source = _render_local_highlight(raw, highlight_edge)
        if rendered_source is None:
            continue
        seen_digests.add(digest)
        rendered.append((source, rendered_source))
    return rendered, len(rendered) >= 2


def _repo_input_file(repo_root: Path, relative: object) -> Path | None:
    if not isinstance(relative, str) or not relative:
        return None
    path = Path(relative)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        return None
    candidate = repo_root.resolve() / path
    try:
        if candidate.is_symlink() or not candidate.is_file():
            return None
    except OSError:
        return None
    return candidate


def _copy_or_encode_fallback(
    source: Path,
    *,
    max_width: int | None = None,
    max_edge: int | None = None,
) -> tuple[bytes, int, int] | None:
    """Copy a bounded WebP verbatim, otherwise resize/re-encode without upscaling."""
    try:
        raw = source.read_bytes()
    except OSError:
        return None
    try:
        with Image.open(io.BytesIO(raw)) as image:
            image.load()
            width, height = image.size
            within_width = max_width is None or width <= max_width
            within_edge = max_edge is None or max(width, height) <= max_edge
            if (
                image.format == "WEBP"
                and within_width
                and within_edge
                and len(raw) <= MEDIA_MAX_BYTES
            ):
                return raw, width, height
            return _webp_payload(image, max_width=max_width, max_edge=max_edge)
    except OSError, ValueError, Image.DecompressionBombError:
        return None


def _work_cover_entry(
    covers_manifest: Mapping[str, object],
    citation_key: str,
) -> str | None:
    covers = (
        covers_manifest.get("covers") if isinstance(covers_manifest, dict) else None
    )
    if not isinstance(covers, dict):
        return None
    keys = [citation_key, canonical_work_key(citation_key)]
    seen: set[str] = set()
    for key in keys:
        if key in seen:
            continue
        seen.add(key)
        if key not in covers:
            continue
        entry = covers.get(key)
        if isinstance(entry, str) and entry:
            return entry
        if isinstance(entry, dict):
            path = entry.get("path")
            if isinstance(path, str) and path:
                return path
        # A manifest key is enough to name the canonical generated asset; the
        # repository input check rejects it later when it is absent.
        return f"{WORK_COVERS_DIR}/{key}.webp"
    return None


def _work_figure_thumbs(
    figures_manifest: Mapping[str, object], folder: str
) -> list[object]:
    works = (
        figures_manifest.get("works") if isinstance(figures_manifest, dict) else None
    )
    if not isinstance(works, dict):
        return []
    trimmed = folder.rstrip("/")
    candidates = [folder, trimmed + "/", trimmed]
    if not trimmed.startswith("papers/"):
        candidates.append(f"papers/{trimmed}/")
    entry: object = None
    seen: set[str] = set()
    for key in candidates:
        if key in seen:
            continue
        seen.add(key)
        candidate = works.get(key)
        if isinstance(candidate, dict):
            entry = candidate
            break
    if not isinstance(entry, dict):
        return []
    thumbs = entry.get("thumbs")
    return thumbs if isinstance(thumbs, list) else []


def _manifest_image(
    kind: str,
    path: str,
    payload: bytes,
    width: int,
    height: int,
    *,
    source: str,
    source_page: int | None,
    alt: str,
    caption: str,
) -> MediaImage:
    return MediaImage(
        {
            "kind": kind,
            "path": path,
            "width": width,
            "height": height,
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
            "source": source,
            "source_page": source_page,
            "alt": alt,
            "caption": caption,
        },
        payload,
    )


def _plan_local_pdf(
    folder: str,
    root: Path,
    pdf: Path,
    title: str,
    highlights: list[tuple[Path, tuple[bytes, int, int]]],
    enough_highlights: bool,
    covers_manifest: Mapping[str, object],
    citation_key: str,
) -> list[MediaImage]:
    pdf_rel = pdf.relative_to(root).as_posix()
    cover, screenshots = _render_pdf_media(
        pdf,
        cover_width=COVER_MAX_WIDTH,
        highlight_edge=HIGHLIGHT_MAX_EDGE,
        include_screenshots=not enough_highlights,
    )
    images: list[MediaImage] = []
    if cover is not None:
        payload, width, height = cover
        images.append(
            _manifest_image(
                "cover",
                cover_rel_path(folder),
                payload,
                width,
                height,
                source=f"{pdf_rel}#page=1",
                source_page=1,
                alt=f"Cover page of {title}",
                caption="Cover page",
            )
        )
    else:
        fallback = _fallback_cover_with_folder(
            root, folder, citation_key, title, covers_manifest
        )
        if fallback is not None:
            images.append(fallback)

    for index, (source, rendered) in enumerate(highlights[:HIGHLIGHT_LIMIT], start=1):
        payload, width, height = rendered
        source_page = _source_page(source.name)
        images.append(
            _manifest_image(
                "highlight",
                highlight_rel_path(folder, index),
                payload,
                width,
                height,
                source=source.relative_to(root).as_posix(),
                source_page=source_page,
                alt=_highlight_alt(title, source_page),
                caption=_highlight_caption(source_page),
            )
        )

    highlight_count = sum(1 for image in images if image.entry["kind"] == "highlight")
    for page_number, rendered in screenshots:
        if highlight_count >= HIGHLIGHT_LIMIT:
            break
        payload, width, height = rendered
        index = highlight_count + 1
        images.append(
            _manifest_image(
                "highlight",
                highlight_rel_path(folder, index),
                payload,
                width,
                height,
                source=f"{pdf_rel}#page={page_number}",
                source_page=page_number,
                alt=_page_alt(title, page_number),
                caption=_page_caption(page_number),
            )
        )
        highlight_count += 1
    return images


def _fallback_highlights(
    root: Path,
    folder: str,
    title: str,
    figures_manifest: Mapping[str, object],
) -> list[MediaImage]:
    images: list[MediaImage] = []
    for thumb in _work_figure_thumbs(figures_manifest, folder):
        if len(images) >= HIGHLIGHT_LIMIT:
            break
        if not isinstance(thumb, dict):
            continue
        # A gallery thumbnail of our own output is not a source figure.
        if _GENERATED_IMAGE_RE.fullmatch(Path(str(thumb.get("source", ""))).name):
            continue
        relative = thumb.get("path")
        source = _repo_input_file(root, relative)
        if source is None:
            continue
        rendered = _copy_or_encode_fallback(source, max_edge=HIGHLIGHT_MAX_EDGE)
        if rendered is None:
            continue
        payload, width, height = rendered
        source_page_value = thumb.get("source_page")
        if type(source_page_value) is int and source_page_value > 0:
            source_page = source_page_value
        else:
            original = thumb.get("source")
            source_page = _source_page(original) if isinstance(original, str) else None
        images.append(
            _manifest_image(
                "highlight",
                highlight_rel_path(folder, len(images) + 1),
                payload,
                width,
                height,
                source=relative,
                source_page=source_page,
                alt=_highlight_alt(title, source_page),
                caption=_highlight_caption(source_page),
            )
        )
    return images


def _plan_no_local_pdf(
    folder: str,
    root: Path,
    title: str,
    citation_key: str,
    covers_manifest: Mapping[str, object],
    figures_manifest: Mapping[str, object],
) -> list[MediaImage]:
    images: list[MediaImage] = []
    cover = _fallback_cover_with_folder(
        root, folder, citation_key, title, covers_manifest
    )
    if cover is not None:
        images.append(cover)
    images.extend(_fallback_highlights(root, folder, title, figures_manifest))
    return images


def _fallback_cover_with_folder(
    root: Path,
    folder: str,
    citation_key: str,
    title: str,
    covers_manifest: Mapping[str, object],
) -> MediaImage | None:
    relative = _work_cover_entry(covers_manifest, citation_key)
    if relative is None:
        return None
    source = _repo_input_file(root, relative)
    if source is None:
        return None
    rendered = _copy_or_encode_fallback(source, max_width=COVER_MAX_WIDTH)
    if rendered is None:
        return None
    payload, width, height = rendered
    return _manifest_image(
        "cover",
        cover_rel_path(folder),
        payload,
        width,
        height,
        source=relative,
        source_page=None,
        alt=f"Cover page of {title}",
        caption="Cover page",
    )


def _manifest_bytes(
    root: Path,
    folder: str,
    citation_key: str,
    pdf_rel: str | None,
    images: list[MediaImage],
) -> tuple[dict[str, object], bytes]:
    # Distinguish several extracts from one page without assigning figure numbers.
    by_alt: dict[str, list[MediaImage]] = {}
    for image in images:
        by_alt.setdefault(str(image.entry["alt"]), []).append(image)
    for alt, group in by_alt.items():
        if len(group) > 1:
            for index, image in enumerate(group, 1):
                image.entry["alt"] = f"{alt} (image {index} of {len(group)})"
    body: dict[str, object] = {
        "folder": paper_folder_rel(folder),
        "citation_key": citation_key,
        "pdf": pdf_rel,
        "images": [image.entry for image in images],
    }
    candidate: dict[str, object] = {
        "schema_version": PAPER_MEDIA_SCHEMA_VERSION,
        "generated_at": generated_timestamp(),
        **body,
    }
    path = root / manifest_rel_path(folder)
    timestamp = stable_generated_output_timestamp(root, path, candidate)
    manifest = {
        "schema_version": PAPER_MEDIA_SCHEMA_VERSION,
        "generated_at": timestamp or candidate["generated_at"],
        **body,
    }
    encoded = json.dumps(manifest, separators=(",", ":"), ensure_ascii=False) + "\n"
    return manifest, encoded.encode("utf-8")


def _plan_one_folder(
    root: Path,
    name: str,
    works: Mapping[str, dict],
    covers: Mapping[str, object],
    figures: Mapping[str, object],
) -> PaperMediaPlan:
    folder_path = root / "papers" / name
    folder = paper_folder_rel(name)
    metadata = _metadata(folder_path)
    work = works.get(folder)
    citation_key, title = _identity(folder_path, metadata, work)
    pdf = resolve_primary_pdf(folder_path, metadata)
    highlights, enough_highlights = _select_local_highlights(
        folder_path, HIGHLIGHT_MAX_EDGE
    )
    images: list[MediaImage]
    pdf_rel: str | None
    if pdf is not None:
        pdf_rel = pdf.relative_to(root).as_posix()
        images = _plan_local_pdf(
            name,
            root,
            pdf,
            title,
            highlights,
            enough_highlights,
            covers,
            citation_key,
        )
    else:
        pdf_rel = None
        images = _plan_no_local_pdf(folder, root, title, citation_key, covers, figures)
    manifest, encoded = _manifest_bytes(root, name, citation_key, pdf_rel, images)
    return PaperMediaPlan(
        folder=folder,
        manifest_path=root / manifest_rel_path(name),
        manifest=manifest,
        manifest_bytes=encoded,
        images=tuple(
            (root / str(image.entry["path"]), image.payload) for image in images
        ),
    )


def iter_paper_media_plans(
    repo_root: Path, folders: Sequence[str] | None = None
) -> Iterator[PaperMediaPlan]:
    """Yield one fully rendered plan at a time so build/check stay bounded."""
    root = repo_root.resolve()
    selected = selected_paper_folders(root, folders)
    works = _works_by_folder(root)
    covers_manifest = _read_json(root / WORK_COVERS_MANIFEST)
    figures_manifest = _read_json(root / WORK_FIGURES_MANIFEST)
    covers = covers_manifest if isinstance(covers_manifest, dict) else {}
    figures = figures_manifest if isinstance(figures_manifest, dict) else {}
    for name in selected:
        yield _plan_one_folder(root, name, works, covers, figures)


def plan_paper_media(
    repo_root: Path, folders: Sequence[str] | None = None
) -> tuple[PaperMediaPlan, ...]:
    """Return every selected folder's rendered plan in deterministic order."""
    return tuple(iter_paper_media_plans(repo_root, folders))


def _write_binary_safe(
    repo_root: Path, path: Path, payload: bytes, *, force: bool = False
) -> bool:
    """Replace a generated binary only when requested or its bytes changed."""
    target = safe_generated_output_path(repo_root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file():
        if target.stat().st_nlink != 1:
            raise PaperMediaError(f"Refusing to overwrite hardlinked asset: {target}")
        if not force and target.read_bytes() == payload:
            return False
    temporary = target.parent / f".{target.name}.{os.getpid()}.tmp"
    try:
        temporary.write_bytes(payload)
        os.replace(temporary, target)
    finally:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass
    return True


def build_paper_media(
    repo_root: Path,
    folders: Sequence[str] | None = None,
    *,
    force: bool = False,
) -> tuple[list[dict[str, object]], int]:
    """Write every selected bundle and return its manifests plus write count."""
    root = repo_root.resolve()
    written = 0
    manifests: list[dict[str, object]] = []
    for plan in iter_paper_media_plans(root, folders):
        for path, payload in plan.images:
            if _write_binary_safe(root, path, payload, force=force):
                written += 1
        if _write_binary_safe(
            root, plan.manifest_path, plan.manifest_bytes, force=force
        ):
            written += 1
        manifests.append(plan.manifest)
    return manifests, written


def check_paper_media(
    repo_root: Path, folders: Sequence[str] | None = None
) -> list[str]:
    """Check committed manifests against their files without re-rendering.

    Rendering raster images from a PDF can differ by platform encoder, so the
    check verifies the committed manifest and bytes rather than recomputing a
    platform-dependent expected image. Source drift is still caught by the
    generation plan's declared-input fingerprints.
    """
    root = repo_root.resolve()
    errors: list[str] = []
    for name in selected_paper_folders(root, folders):
        manifest_path = root / manifest_rel_path(name)
        manifest_rel = manifest_path.relative_to(root).as_posix()
        try:
            observed_manifest = read_generated_output_text(
                root, manifest_path, newline=""
            )
        except (OSError, ValueError) as exc:
            errors.append(f"Unsafe paper media manifest: {manifest_rel}: {exc}")
            continue
        if observed_manifest is None:
            errors.append(f"Missing paper media manifest: {manifest_rel}")
            continue
        try:
            manifest = json.loads(observed_manifest)
        except ValueError as exc:
            errors.append(f"Invalid paper media manifest: {manifest_rel}: {exc}")
            continue
        if not isinstance(manifest, dict):
            errors.append(f"Invalid paper media manifest: {manifest_rel}")
            continue
        if manifest.get("schema_version") != PAPER_MEDIA_SCHEMA_VERSION:
            errors.append(f"Invalid paper media manifest: {manifest_rel}")
            continue
        if manifest.get("folder") != paper_folder_rel(name):
            errors.append(f"Paper media manifest folder mismatch: {manifest_rel}")
        entries = manifest.get("images")
        if not isinstance(entries, list):
            errors.append(f"Invalid paper media manifest: {manifest_rel}")
            continue
        seen: set[str] = set()
        for entry in entries:
            if not isinstance(entry, dict):
                errors.append(f"Invalid paper media manifest: {manifest_rel}")
                continue
            relative = entry.get("path")
            expected_bytes = entry.get("bytes")
            expected_sha256 = entry.get("sha256")
            if (
                not isinstance(relative, str)
                or not isinstance(expected_bytes, int)
                or not isinstance(expected_sha256, str)
                or relative in seen
            ):
                errors.append(f"Invalid paper media manifest: {manifest_rel}")
                continue
            seen.add(relative)
            try:
                target = safe_generated_output_path(root, root / relative)
                if not target.is_file():
                    errors.append(f"Missing paper media image: {relative}")
                    continue
                if target.stat().st_nlink != 1:
                    errors.append(
                        f"Hardlinked paper media image not allowed: {relative}"
                    )
                    continue
                payload = target.read_bytes()
            except (OSError, ValueError) as exc:
                errors.append(f"Unsafe paper media image: {relative}: {exc}")
                continue
            if len(payload) != expected_bytes:
                errors.append(f"Paper media image drift: {relative}")
                continue
            if hashlib.sha256(payload).hexdigest() != expected_sha256:
                errors.append(f"Paper media image drift: {relative}")
    return errors


def preview_paper_media(
    repo_root: Path, folders: Sequence[str] | None = None
) -> tuple[PaperMediaPlan, ...]:
    """Read-only plan used by the bare CLI preview."""
    return plan_paper_media(repo_root, folders)


def preview_lines(root: Path, plans: Iterable[PaperMediaPlan]) -> list[str]:
    lines: list[str] = []
    for plan in plans:
        lines.append(
            f"{plan.folder} {plan.manifest['citation_key']} "
            f"({len(plan.manifest['images'])} image(s), pdf={plan.manifest['pdf']})"
        )
        for path, payload in plan.images:
            state = "missing"
            try:
                if path.is_file() and path.read_bytes() == payload:
                    state = "ok"
            except OSError:
                pass
            lines.append(
                f"  [{state}] {path.relative_to(root).as_posix()} {len(payload)} bytes"
            )
        state = "missing"
        try:
            if plan.manifest_path.is_file() and (
                plan.manifest_path.read_bytes() == plan.manifest_bytes
            ):
                state = "ok"
        except OSError:
            pass
        lines.append(f"  [{state}] {plan.manifest_path.relative_to(root).as_posix()}")
    return lines
