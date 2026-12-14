"""Deterministic work cover thumbnails, social cards, and inline SVG graphical abstracts."""

from __future__ import annotations

import hashlib
import html
import io
import json
import re
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from docxology_tools.abstract_text import abstract_display_text
from docxology_tools.paper_artifacts import PaperResources
from docxology_tools.site_nav import canonical_work_key, domain_page_href

try:  # Optional extra: pdf-extraction (used locally for PDF vector/cover plates)
    import pymupdf as _pymupdf  # type: ignore[import-not-found]
except ImportError:
    _pymupdf = None

COVER_WIDTH = 384
COVER_HEIGHT = 202
COVER_WEBP_QUALITY = 40
COVER_WEBP_METHOD = 6
COVERS_DIR = "assets/work-covers"
COVERS_MANIFEST = "data/work-covers-manifest.json"
COVERS_MANIFEST_VERSION = "WorkCovers.v1"
OG_DIR = "assets/work-og"
OG_WIDTH = 1200
OG_HEIGHT = 630
OG_JPEG_QUALITY = 82
COVER_ALT_MAX_CHARS = 180

# PDF figure scanning starts on the pages that usually carry a plate and only
# widens to the rest of a long manuscript when the shallow pass is weak.  The
# byte/side floors stay unchanged so a rights-closed scan cannot invent a
# figure from a tiny logo, badge, or blank scan.
PDF_EMBEDDED_SCAN_PAGES = 20
PDF_EMBEDDED_DEEP_SCAN_PAGES = 64
PDF_VECTOR_SCAN_PAGES = 36
PDF_VECTOR_DEEP_SCAN_PAGES = 96
PDF_FIGURE_MIN_BYTES = 8_500
PDF_FIGURE_MAX_BYTES = 8_000_000
PDF_FIGURE_MIN_WIDTH = 260
PDF_FIGURE_MIN_HEIGHT = 180
PDF_FIGURE_MAX_ASPECT = 2.85
PDF_EMBEDDED_STRONG_SCORE = 22.0
PDF_VECTOR_ACCEPT_SCORE = 60
PDF_VECTOR_STRONG_SCORE = 80

DOMAIN_STYLE: dict[str, dict[str, Any]] = {
    "Active Inference": {
        "rgb1": (226, 59, 46),
        "rgb2": (201, 168, 76),
        "code": "FEP",
        "css": "ga-dom-fep",
        "motif": "blanket",
    },
    "Cognitive Security": {
        "rgb1": (241, 70, 58),
        "rgb2": (184, 179, 168),
        "code": "SEC",
        "css": "ga-dom-sec",
        "motif": "shield",
    },
    "Entomology": {
        "rgb1": (201, 168, 76),
        "rgb2": (168, 120, 46),
        "code": "ENT",
        "css": "ga-dom-ent",
        "motif": "colony",
    },
    "Computational": {
        "rgb1": (110, 170, 224),
        "rgb2": (201, 168, 76),
        "code": "COM",
        "css": "ga-dom-com",
        "motif": "stack",
    },
    "Art & Synergetics": {
        "rgb1": (232, 226, 212),
        "rgb2": (226, 59, 46),
        "code": "ART",
        "css": "ga-dom-art",
        "motif": "tetra",
    },
    "Genetics & Biomedical": {
        "rgb1": (118, 198, 152),
        "rgb2": (201, 168, 76),
        "code": "BIO",
        "css": "ga-dom-bio",
        "motif": "helix",
    },
    "Media & Teaching": {
        "rgb1": (201, 168, 76),
        "rgb2": (138, 180, 212),
        "code": "MED",
        "css": "ga-dom-med",
        "motif": "wave",
    },
    "AII Ecosystem": {
        "rgb1": (226, 59, 46),
        "rgb2": (138, 180, 212),
        "code": "AII",
        "css": "ga-dom-aii",
        "motif": "ring",
    },
    "Other": {
        "rgb1": (184, 179, 168),
        "rgb2": (226, 59, 46),
        "code": "DOC",
        "css": "ga-dom-oth",
        "motif": "compass",
    },
}

_NUMBER_TOKEN_RE = re.compile(r"(\d+)")
_PAGE_TOKEN_RE = re.compile(r"(?:page|slide|fig(?:ure)?)(\d+)", re.I)
_GENERATED_WORK_MEDIA_RE = re.compile(r"(?:cover|highlight-\d+)\.webp", re.I)


def is_generated_work_media(path: Path) -> bool:
    """True for downstream cover/highlight assets, never source figures."""
    return _GENERATED_WORK_MEDIA_RE.fullmatch(path.name) is not None


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


def natural_image_sort_key(path: Path) -> list[tuple[int, object]]:
    """Sort image paths numerically on page/slide numbers so page2 precedes page10."""
    parts: list[tuple[int, object]] = []
    for chunk in _NUMBER_TOKEN_RE.split(path.name):
        if not chunk:
            continue
        if chunk.isdigit():
            parts.append((0, int(chunk)))
        else:
            parts.append((1, chunk.casefold()))
    return parts


def work_cover_rel_path(citation_key: str) -> str:
    """Return canonical site-relative path for one work's cover WebP."""
    return f"{COVERS_DIR}/{canonical_work_key(citation_key)}.webp"


def work_og_rel_path(citation_key: str) -> str:
    """Return canonical site-relative path for one work's 1200x630 social JPEG."""
    return f"{OG_DIR}/{canonical_work_key(citation_key)}.jpg"


def load_software_media(repo_root: Path) -> dict[str, list[dict]]:
    """Load data/software-project-media.json project figure mappings cleanly."""
    path = repo_root / "data" / "software-project-media.json"
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        return {}
    projects = payload.get("projects")
    return projects if isinstance(projects, dict) else {}


def load_work_covers_manifest(repo_root: Path) -> dict[str, dict]:
    """Load data/work-covers-manifest.json keyed by canonical work citation key."""
    path = repo_root / COVERS_MANIFEST
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        return {}
    covers = payload.get("covers") or payload.get("works")
    return covers if isinstance(covers, dict) else {}


def domain_og_fallback(domain_emoji: str) -> str:
    """Fallback domain Open Graph JPEG filename when no per-work WebP exists."""
    href = domain_page_href(domain_emoji, depth=0)
    if href.startswith("domain-") and href.endswith(".html"):
        slug = href.removeprefix("domain-").removesuffix(".html")
        candidate = f"og-{slug}.jpg"
        if candidate in {
            "og-active-inference.jpg",
            "og-art-synergetics.jpg",
            "og-biomedicine.jpg",
            "og-cognitive-security.jpg",
            "og-computational.jpg",
            "og-entomology.jpg",
            "og-media.jpg",
        }:
            return candidate
    return "og-publications.jpg"


def _bundled_font_paths() -> tuple[str | None, str | None]:
    """Locate cross-platform Vera TrueType fonts bundled with ReportLab."""
    try:
        import reportlab  # type: ignore[import-untyped]

        font_dir = Path(reportlab.__file__).resolve().parent / "fonts"
        bold = font_dir / "VeraBd.ttf"
        regular = font_dir / "Vera.ttf"
        if bold.is_file() and regular.is_file():
            return str(bold), str(regular)
    except Exception:
        pass
    return None, None


def _load_font(
    size: int, *, bold: bool = False
) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    bold_path, reg_path = _bundled_font_paths()
    candidates = [bold_path if bold else reg_path]
    for candidate in candidates:
        if candidate:
            try:
                return ImageFont.truetype(candidate, size=size)
            except OSError:
                continue
    try:  # Pillow >= 10.1 scales the built-in fallback; older releases ignore size.
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _is_light_image(image: Image.Image) -> bool:
    sample = image.convert("RGB").resize((24, 24))
    pixels = list(sample.get_flattened_data())
    border = [
        0.299 * pixels[y * 24 + x][0]
        + 0.587 * pixels[y * 24 + x][1]
        + 0.114 * pixels[y * 24 + x][2]
        for y in range(24)
        for x in range(24)
        if x in (0, 23) or y in (0, 23)
    ]
    return (sum(border) / max(1, len(border))) > 140


def _tokenize_for_wrap(text: str) -> list[str]:
    tokens: list[str] = []
    for word in text.split():
        if len(word) > 15 and any(ch in word for ch in ("_", "/", "-")):
            parts = re.split(r"([_/\-])", word)
            buf = ""
            for part in parts:
                buf += part
                if part in ("_", "/", "-"):
                    tokens.append(buf)
                    buf = ""
            if buf:
                tokens.append(buf)
        else:
            tokens.append(word)
    return tokens


def _wrap_pil_lines(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.ImageFont,
    max_width: int,
    max_lines: int,
) -> list[str]:
    lines: list[str] = []
    current = ""
    for token in _tokenize_for_wrap(text):
        sep = "" if (not current or current.endswith(("_", "/", "-"))) else " "
        trial = current + sep + token
        if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
            current = trial
            continue
        if current:
            lines.append(current)
            if len(lines) >= max_lines:
                last = lines[-1]
                while (
                    draw.textbbox((0, 0), last + "…", font=font)[2] > max_width
                    and " " in last
                ):
                    last = last.rsplit(" ", 1)[0]
                while (
                    draw.textbbox((0, 0), last + "…", font=font)[2] > max_width
                    and len(last) > 4
                ):
                    last = last[:-1]
                lines[-1] = last.rstrip(" ,;:-_") + "…"
                return lines
            current = token
        else:
            clipped = token
            while (
                draw.textbbox((0, 0), clipped + "…", font=font)[2] > max_width
                and len(clipped) > 3
            ):
                clipped = clipped[:-1]
            current = clipped + "…"
    if current and len(lines) < max_lines:
        lines.append(current)
    return lines


def software_media_for_work(
    work: dict,
    resources: PaperResources,
    software_media: dict[str, list[dict]],
    rows_by_fragment: dict[str, Any],
    source_repo_url: str = "",
) -> list[dict]:
    """Return deduplicated verified software-project figures linked to this work."""
    repo_keys: list[str] = []
    if source_repo_url:
        for proj_key in software_media:
            if source_repo_url.casefold().endswith("/" + proj_key.casefold()):
                repo_keys.append(proj_key)
    for _name, fragment in work.get("_catalog_software", ()):
        row = rows_by_fragment.get(fragment)
        if row is not None:
            proj_key = f"{row.owner}/{row.name}"
            if proj_key in software_media and proj_key not in repo_keys:
                repo_keys.append(proj_key)
    figures: list[dict] = []
    seen_sources: set[str] = set()
    for proj_key in repo_keys:
        for figure in software_media.get(proj_key, []):
            src = str(figure.get("source") or "")
            if src and src not in seen_sources:
                seen_sources.add(src)
                figures.append({**figure, "_project": proj_key})
    return figures


def _safe_repo_image(repo_root: Path, relative: str) -> Path | None:
    root = repo_root.resolve()
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts:
        return None
    cursor = root
    for part in rel.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            return None
    if not cursor.is_file() or cursor.stat().st_nlink != 1:
        return None
    try:
        cursor.resolve(strict=True).relative_to(root)
    except OSError, ValueError:
        return None
    return cursor


def _image_metrics(image: Image.Image) -> dict[str, float]:
    """Compute compact luminance, chroma, edge-density, and color-bin metrics."""
    sample = image.convert("RGB").resize((24, 24))
    px = list(sample.get_flattened_data())
    n = max(1, len(px))
    lums = [0.299 * r + 0.587 * g + 0.114 * b for r, g, b in px]
    chrs = [max(rgb) - min(rgb) for rgb in px]
    bins: dict[tuple[int, int, int], int] = {}
    for r, g, b in px:
        key = (r // 32, g // 32, b // 32)
        bins[key] = bins.get(key, 0) + 1
    edge = sum(
        abs(lums[y * 24 + x] - lums[y * 24 + x + 1])
        + abs(lums[y * 24 + x] - lums[(y + 1) * 24 + x])
        for y in range(23)
        for x in range(23)
    ) / (23 * 23 * 2)
    return {
        "lum": sum(lums) / n,
        "chr": sum(chrs) / n,
        "mid": sum(1 for v in lums if 45 < v < 210) / n,
        "bright": sum(1 for v in lums if v >= 210) / n,
        "dark": sum(1 for v in lums if v <= 45) / n,
        "bins": float(len(bins)),
        "top1": max(bins.values()) / n,
        "edge": edge,
    }


def _looks_like_qr_or_badge(
    image: Image.Image,
    raw_bytes: int | None = None,
    *,
    allow_blank: bool = False,
) -> bool:
    """Detect square QR codes, monochrome seals, UI glyphs, dark plaques, and blank plates.

    ``allow_blank`` keeps light line diagrams eligible for curated software/art
    figures while still rejecting QR codes, seals, and plaques.
    """
    w0, h0 = image.size
    ratio = max(w0, h0) / max(1, min(w0, h0))
    st = _image_metrics(image)
    # Strict nearest-neighbor check separates crisp binary QR patterns from shaded line charts.
    near = image.convert("RGB").resize((24, 24), Image.Resampling.NEAREST)
    npx = list(near.get_flattened_data())
    nlums = [0.299 * r + 0.587 * g + 0.114 * b for r, g, b in npx]
    ndark = sum(1 for v in nlums if v <= 45) / len(npx)
    nmid = sum(1 for v in nlums if 45 < v < 210) / len(npx)
    if (
        ratio <= 1.25
        and st["chr"] < 8.0
        and nmid < 0.05
        and ndark >= 0.08
        and (raw_bytes is None or raw_bytes < 45_000)
    ):
        return True
    # Monochrome high-contrast UI icons, round seals (CrossMark/AOE/NSF), or emblem plaques.
    if st["chr"] < 4.5 and st["bins"] <= 16 and st["dark"] >= 0.22 and st["mid"] < 0.45:
        return True
    # Crisp module grids stay identifiable when stored as a large raster; a
    # grayscale photograph keeps too many color bins and a line diagram has no
    # mid-tone mass, so neither is rejected here.
    if (
        ratio <= 1.25
        and st["chr"] < 4.5
        and st["bins"] <= 8
        and st["mid"] >= 0.12
        and 0.55 <= st["top1"] <= 0.88
        and st["bright"] <= 0.88
        and st["edge"] >= 20.0
    ):
        return True
    if (
        ratio <= 1.35
        and st["chr"] < 4.5
        and st["bins"] <= 12
        and st["dark"] >= 0.14
        and st["bright"] >= 0.25
        and st["edge"] >= 28.0
    ):
        return True
    # Solid dark plaques or flat single-shape masks with minimal internal detail.
    if st["lum"] < 48.0 and st["chr"] < 4.0 and st["top1"] > 0.72:
        return True
    if (
        not allow_blank
        and ratio <= 1.15
        and st["bins"] <= 8
        and st["top1"] >= 0.60
        and st["edge"] < 7.0
    ):
        return True
    # Near-blank white boxes or sparse grid tables with very low contrast/detail.
    if st["top1"] > 0.985 and st["edge"] < 2.2:
        return True
    if st["bins"] <= 3 and st["top1"] >= 0.975 and st["edge"] < 3.5:
        return True
    return False


def _trim_figure_margin(image: Image.Image) -> Image.Image:
    """Crop uniform outer paper/slide margins so selected diagrams fill cover frames cleanly."""
    from PIL import ImageChops

    rgb = image.convert("RGB")
    w0, h0 = rgb.size
    if w0 < 120 or h0 < 80:
        return image
    corners = [
        rgb.getpixel((x, y))
        for x, y in ((2, 2), (w0 - 3, 2), (2, h0 - 3), (w0 - 3, h0 - 3))
    ]
    if max(abs(c[i] - corners[0][i]) for c in corners for i in range(3)) > 22:
        return image
    bg = Image.new("RGB", (w0, h0), corners[0])
    diff = (
        ImageChops.difference(rgb, bg)
        .convert("L")
        .point(lambda p: 255 if p > 18 else 0)
    )
    bbox = diff.getbbox()
    if bbox is None:
        return image
    x0, y0, x1, y1 = bbox
    cw, ch = x1 - x0, y1 - y0
    if cw < max(80, w0 * 0.28) or ch < max(60, h0 * 0.25):
        return image
    if cw >= w0 * 0.96 and ch >= h0 * 0.96:
        return image
    pad_x = max(6, int(cw * 0.03))
    pad_y = max(6, int(ch * 0.03))
    return image.crop(
        (
            max(0, x0 - pad_x),
            max(0, y0 - pad_y),
            min(w0, x1 + pad_x),
            min(h0, y1 + pad_y),
        )
    )


def _pdf_vector_diagram_score(page: Any) -> int:
    """Score true vector plots/diagrams (curves & diagonals) above rectangular text tables."""
    drws = page.get_drawings()
    if len(drws) < 25:
        return 0
    curves = 0
    diags = 0
    boxes = 0
    for d in drws:
        r = d.get("rect")
        if r is not None and r.width > 8 and r.height > 8:
            boxes += 1
        for it in d.get("items", ()):
            op = it[0]
            if op == "c":
                curves += 1
            elif op == "l":
                p1, p2 = it[1], it[2]
                if abs(p1.x - p2.x) > 2 and abs(p1.y - p2.y) > 2:
                    diags += 1
    if diags < 8 and curves < 40:
        return 0
    # Pure text/tables have zero diagonal strokes; reward angled plot axes, trajectories, and edges.
    if diags == 0 and len(page.get_text().strip()) > 5500:
        return 0
    return diags * 10 + curves + min(boxes, 40)


def _crop_pdf_vector_cluster(page: Any) -> Image.Image | None:
    """Tightly crop the densest scientific vector-drawing cluster on a PDF page."""
    if _pdf_vector_diagram_score(page) < 20:
        return None
    drws = page.get_drawings()
    pr = page.rect
    rects = []
    for d in drws:
        r = d.get("rect")
        if r is None:
            continue
        if r.width > pr.width * 0.92 and r.height > pr.height * 0.85:
            continue
        if r.height < 1.5 and r.width > pr.width * 0.5:
            continue
        rects.append(r)
    if len(rects) < 22:
        return None
    bands = [0] * 20
    for r in rects:
        b0 = max(0, min(19, int((r.y0 / max(1.0, pr.height)) * 20)))
        b1 = max(0, min(19, int((r.y1 / max(1.0, pr.height)) * 20)))
        for b in range(b0, b1 + 1):
            bands[b] += 1
    peak = max(range(20), key=lambda b: bands[b])
    if bands[peak] < 12:
        return None
    lo = hi = peak
    while lo > 0 and (bands[lo - 1] >= 2 or (lo > 1 and bands[lo - 2] >= 6)):
        lo -= 1
    while hi < 19 and (bands[hi + 1] >= 2 or (hi < 18 and bands[hi + 2] >= 6)):
        hi += 1
    y_lo = max(pr.y0 + 16, (lo / 20.0) * pr.height - 14)
    y_hi = min(pr.y1 - 16, ((hi + 1) / 20.0) * pr.height + 14)
    band_rects = [r for r in rects if r.y1 >= y_lo and r.y0 <= y_hi]
    if len(band_rects) < 20:
        return None
    x0 = max(pr.x0 + 16, min(r.x0 for r in band_rects) - 16)
    x1 = min(pr.x1 - 16, max(r.x1 for r in band_rects) + 16)
    y0 = max(pr.y0 + 16, min(r.y0 for r in band_rects) - 14)
    y1 = min(pr.y1 - 16, max(r.y1 for r in band_rects) + 14)
    cw, ch = x1 - x0, y1 - y0
    if cw < 140 or ch < 90 or max(cw, ch) / max(1.0, min(cw, ch)) > 3.2:
        return None
    pix = page.get_pixmap(dpi=130, clip=_pymupdf.Rect(x0, y0, x1, y1), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def _looks_like_title_page_plate(
    metrics: dict[str, float], width: int, height: int
) -> bool:
    """Detect a mostly white, low-detail page-1 raster that is a title plate."""
    aspect = max(width, height) / max(1, min(width, height))
    return (
        width >= 500
        and height >= 380
        and aspect <= 2.0
        and metrics["bright"] >= 0.62
        and metrics["chr"] <= 16.0
        and metrics["edge"] <= 8.0
    )


def _pdf_embedded_score(
    page_number: int,
    width: int,
    height: int,
    metrics: dict[str, float],
    *,
    title_plate: bool = False,
) -> float:
    """Rank an embedded PDF raster while keeping title plates behind real figures."""
    aspect = max(width, height) / max(1, min(width, height))
    if page_number == 1:
        large_plate = width >= 600 and aspect < 2.2
        page_bonus = 0.0 if title_plate else (12.0 if large_plate else 4.0)
    else:
        page_bonus = 10.0
    return (
        page_bonus
        + min(width * height, 2_000_000) / 500_000.0
        + min(metrics["edge"], 24.0) * 0.2
        + (2.0 if metrics["bins"] >= 8 else 0.0)
    )


def _scan_pdf_embedded_figures(
    doc: Any,
    start: int,
    stop: int,
    best: tuple[float, int, bytes] | None = None,
) -> tuple[float, int, bytes] | None:
    """Scan a page window for the strongest usable embedded figure."""
    page_count = int(getattr(doc, "page_count", 0) or 0)
    if page_count:
        stop = min(stop, page_count)
    for page_number, page in enumerate(doc[start:stop], start + 1):
        try:
            images = page.get_images(full=True)[:6]
        except Exception:
            continue
        for info in images:
            try:
                base = doc.extract_image(info[0])
            except Exception:
                continue
            width, height = int(base["width"]), int(base["height"])
            raw = base["image"]
            aspect = max(width, height) / max(1, min(width, height))
            if (
                width < PDF_FIGURE_MIN_WIDTH
                or height < PDF_FIGURE_MIN_HEIGHT
                or len(raw) < PDF_FIGURE_MIN_BYTES
                or aspect >= PDF_FIGURE_MAX_ASPECT
            ):
                continue
            try:
                with Image.open(io.BytesIO(raw)) as probe:
                    if _looks_like_qr_or_badge(probe, len(raw)):
                        continue
                    metrics = _image_metrics(probe)
            except Exception:
                continue
            title_plate = page_number == 1 and _looks_like_title_page_plate(
                metrics, width, height
            )
            score = _pdf_embedded_score(
                page_number, width, height, metrics, title_plate=title_plate
            )
            if best is None or score > best[0]:
                best = (score, page_number, raw)
    return best


def _best_pdf_vector_page(doc: Any, start: int, stop: int) -> tuple[int, int] | None:
    """Return the highest-scoring vector diagram page in a zero-based window."""
    page_count = int(getattr(doc, "page_count", 0) or 0)
    if page_count:
        stop = min(stop, page_count)
    best: tuple[int, int] | None = None
    for index in range(max(1, start), stop):
        try:
            score = _pdf_vector_diagram_score(doc[index])
        except Exception:
            continue
        if score >= PDF_VECTOR_ACCEPT_SCORE and (best is None or score > best[0]):
            best = (score, index)
    return best


def select_cover_figure(
    work: dict,
    repo_root: Path,
    *,
    resources: PaperResources,
    software_figures: list[dict],
) -> tuple[Image.Image | None, str, str]:
    """Select the strongest verified local visual figure for a work cover."""
    Image.MAX_IMAGE_PIXELS = max(Image.MAX_IMAGE_PIXELS or 0, 250_000_000)

    for figure in software_figures:
        path = figure.get("path")
        if not path:
            continue
        asset = _safe_repo_image(repo_root, path)
        if asset is None:
            continue
        size = asset.stat().st_size
        if not (PDF_FIGURE_MIN_BYTES <= size <= PDF_FIGURE_MAX_BYTES):
            continue
        try:
            with Image.open(asset) as im:
                width, height = im.size
                aspect = max(width, height) / max(1, min(width, height))
                if (
                    width < PDF_FIGURE_MIN_WIDTH
                    or height < PDF_FIGURE_MIN_HEIGHT
                    or aspect >= 3.15
                ):
                    continue
                metrics = _image_metrics(im)
                if _looks_like_qr_or_badge(im, size, allow_blank=True):
                    continue
                if metrics["top1"] > 0.995 and metrics["edge"] < 1.5:
                    continue
                return im.convert("RGBA"), "SOFTWARE FIGURE", path
        except Exception:
            continue

    ordered = [
        p
        for p in sorted(resources.images, key=natural_image_sort_key)[:64]
        if not is_generated_work_media(p)
        and PDF_FIGURE_MIN_BYTES <= p.stat().st_size <= PDF_FIGURE_MAX_BYTES
    ]

    # Reject repeated watermarks/banners/logos appearing 3+ times inside multi-figure decks.
    size_counts: dict[int, int] = {}
    for p in ordered:
        s = p.stat().st_size
        size_counts[s] = size_counts.get(s, 0) + 1
    repeated_hashes: set[str] = set()
    if len(ordered) >= 10:
        hash_counts: dict[str, int] = {}
        for p in ordered:
            if size_counts[p.stat().st_size] >= 3:
                hv = hashlib.sha256(p.read_bytes()).hexdigest()
                hash_counts[hv] = hash_counts.get(hv, 0) + 1
        repeated_hashes = {hv for hv, count in hash_counts.items() if count >= 3}

    candidates: list[tuple[float, Path]] = []
    for image_path in ordered:
        sz = image_path.stat().st_size
        if repeated_hashes and size_counts[sz] >= 3:
            if hashlib.sha256(image_path.read_bytes()).hexdigest() in repeated_hashes:
                continue
        try:
            with Image.open(image_path) as im:
                w0, h0 = im.size
                aspect = max(w0, h0) / max(1, min(w0, h0))
                if w0 < 260 or h0 < 180 or aspect >= 3.15:
                    continue
                if _looks_like_qr_or_badge(im, sz):
                    continue
                st = _image_metrics(im)
        except Exception:
            continue
        match = _PAGE_TOKEN_RE.search(image_path.name)
        page_num = int(match.group(1)) if match else 999
        area_bonus = min(w0 * h0, 2_000_000) / 500_000.0
        sharp_bonus = min(st["edge"], 24.0) * 0.18
        is_clean_diagram = (
            st["lum"] >= 175.0
            and st["bright"] >= 0.58
            and st["top1"] >= 0.45
            and st["edge"] >= 2.5
        )
        is_rich_art = st["chr"] >= 18.0 and st["bins"] >= 12 and st["edge"] >= 7.5
        score = (
            (10.0 if page_num > 1 else 0.0)
            + area_bonus
            + sharp_bonus
            + (6.0 if is_clean_diagram else 3.0 if is_rich_art else 0.0)
        )
        if page_num == 1 and w0 >= 500 and h0 >= 380 and aspect < 2.2 and sz >= 22_000:
            if (
                is_clean_diagram and st["top1"] < 0.92 and st["edge"] >= 6.0
            ) or is_rich_art:
                score += 12.0
        candidates.append((score, image_path))
        if (
            page_num > 1
            and is_clean_diagram
            and w0 >= 480
            and h0 >= 280
            and aspect < 2.3
            and sz >= 22_000
            and st["top1"] < 0.95
            and st["edge"] >= 10.0
        ):
            break
    if candidates:
        candidates.sort(key=lambda pair: -pair[0])
        chosen = candidates[0][1]
        with Image.open(chosen) as im:
            im.draft("RGB", (1200, 1200))
            return (
                im.convert("RGBA"),
                "PAPER FIGURE",
                chosen.resolve().relative_to(repo_root.resolve()).as_posix(),
            )
    if resources.pdfs and _pymupdf is not None:
        pdf_path = resources.primary_pdf or resources.pdfs[0]
        try:
            doc = _pymupdf.open(pdf_path)
        except Exception:
            doc = None
        if doc is not None:
            try:
                page_count = int(getattr(doc, "page_count", 0) or 0)
                shallow_stop = min(PDF_EMBEDDED_SCAN_PAGES, page_count)
                best_emb = _scan_pdf_embedded_figures(doc, 0, shallow_stop)
                # A title-page plate or a weak shallow raster must not stop the
                # scan before a real figure later in the manuscript is seen.
                if (
                    best_emb is None
                    or best_emb[1] == 1
                    or best_emb[0] < PDF_EMBEDDED_STRONG_SCORE
                ):
                    best_emb = _scan_pdf_embedded_figures(
                        doc,
                        shallow_stop,
                        min(PDF_EMBEDDED_DEEP_SCAN_PAGES, page_count),
                        best_emb,
                    )
                rel_pdf = pdf_path.resolve().relative_to(repo_root.resolve()).as_posix()
                if best_emb is not None:
                    with Image.open(io.BytesIO(best_emb[2])) as im:
                        return (
                            im.convert("RGBA"),
                            "MANUSCRIPT FIGURE",
                            f"{rel_pdf}#page={best_emb[1]}",
                        )
                best_vec = _best_pdf_vector_page(
                    doc, 1, min(PDF_VECTOR_SCAN_PAGES, page_count)
                )
                if best_vec is None or best_vec[0] < PDF_VECTOR_STRONG_SCORE:
                    deep_vec = _best_pdf_vector_page(
                        doc,
                        min(PDF_VECTOR_SCAN_PAGES, page_count),
                        min(PDF_VECTOR_DEEP_SCAN_PAGES, page_count),
                    )
                    if deep_vec is not None and (
                        best_vec is None or deep_vec[0] > best_vec[0]
                    ):
                        best_vec = deep_vec
                if best_vec is not None:
                    cropped = _crop_pdf_vector_cluster(doc[best_vec[1]])
                    if cropped is not None:
                        return (
                            cropped.convert("RGBA"),
                            "MANUSCRIPT FIGURE",
                            f"{rel_pdf}#page={best_vec[1] + 1}",
                        )
                if page_count > 0:
                    pix = doc[0].get_pixmap(dpi=80, alpha=False)
                    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                    return (
                        im.convert("RGBA"),
                        "DOCUMENT PLATE",
                        f"{rel_pdf}#page=1",
                    )
            finally:
                doc.close()

    return None, "STRUCTURAL SUMMARY", ""


def _draw_domain_motif_pil(
    draw: ImageDraw.ImageDraw,
    motif: str,
    cx: int,
    cy: int,
    accent1: tuple[int, int, int],
    accent2: tuple[int, int, int],
) -> None:
    """Draw a domain-distinct vector emblem inside the right cover panel."""
    dim = (54, 49, 43)
    if motif == "blanket":
        draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=dim, width=1)
        draw.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), outline=accent2, width=1)
        pts = [(cx, cy - 36), (cx + 31, cy + 18), (cx - 31, cy + 18)]
        draw.polygon(pts, outline=accent1, width=2)
        for px, py in [*pts, (cx, cy)]:
            draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill=accent1)
    elif motif == "shield":
        draw.polygon(
            [
                (cx, cy - 40),
                (cx + 34, cy - 22),
                (cx + 26, cy + 20),
                (cx, cy + 42),
                (cx - 26, cy + 20),
                (cx - 34, cy - 22),
            ],
            outline=accent1,
            width=2,
        )
        draw.polygon(
            [(cx, cy - 22), (cx + 18, cy), (cx, cy + 22), (cx - 18, cy)],
            outline=accent2,
            width=1,
        )
        draw.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=accent1)
    elif motif == "colony":
        import math

        for rad, col in ((34, accent2), (18, accent1)):
            pts = [
                (
                    cx + rad * math.cos(math.radians(60 * k + 30)),
                    cy + rad * math.sin(math.radians(60 * k + 30)),
                )
                for k in range(6)
            ]
            draw.polygon(pts, outline=col, width=2 if rad == 34 else 1)
        for angle in (30, 150, 270):
            x2 = cx + 40 * math.cos(math.radians(angle))
            y2 = cy + 40 * math.sin(math.radians(angle))
            draw.line([(cx, cy), (x2, y2)], fill=dim, width=1)
            draw.ellipse((x2 - 3, y2 - 3, x2 + 3, y2 + 3), fill=accent1)
    elif motif == "stack":
        for i, off in enumerate((-26, -4, 18)):
            col = accent1 if i == 1 else accent2 if i == 0 else dim
            draw.rectangle(
                (cx - 38, cy + off, cx + 38, cy + off + 14),
                outline=col,
                width=2 if i < 2 else 1,
            )
        draw.line([(cx, cy - 36), (cx, cy + 38)], fill=accent1, width=1)
    elif motif == "tetra":
        draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=dim, width=1)
        draw.polygon(
            [(cx, cy - 38), (cx + 33, cy + 19), (cx - 33, cy + 19)],
            outline=accent2,
            width=2,
        )
        draw.polygon(
            [(cx, cy + 38), (cx + 33, cy - 19), (cx - 33, cy - 19)],
            outline=accent1,
            width=1,
        )
        draw.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=accent1)
    elif motif == "helix":
        import math

        prev1 = prev2 = None
        for step in range(-34, 36, 6):
            y = cy + step
            dx = int(22 * math.sin(step * 0.11))
            p1, p2 = (cx - dx, y), (cx + dx, y)
            if prev1:
                draw.line([prev1, p1], fill=accent1, width=2)
                draw.line([prev2, p2], fill=accent2, width=2)
            if step % 12 == 0:
                draw.line([p1, p2], fill=dim, width=1)
            prev1, prev2 = p1, p2
    elif motif == "wave":
        bars = (-24, -14, -4, 6, 16, 26)
        heights = (14, 28, 36, 22, 32, 16)
        for bx, bh in zip(bars, heights):
            col = accent1 if bh >= 28 else accent2
            draw.rectangle(
                (cx + bx - 3, cy - bh // 2, cx + bx + 3, cy + bh // 2), fill=col
            )
        draw.line([(cx - 36, cy + 28), (cx + 36, cy + 28)], fill=dim, width=1)
    elif motif == "ring":
        import math

        draw.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), outline=dim, width=1)
        for k in range(6):
            px = cx + int(34 * math.cos(math.radians(60 * k)))
            py = cy + int(34 * math.sin(math.radians(60 * k)))
            draw.line([(cx, cy), (px, py)], fill=dim, width=1)
            draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill=accent2)
        draw.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=accent1)
    else:
        draw.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), outline=dim, width=1)
        draw.line([(cx - 42, cy), (cx + 42, cy)], fill=accent2, width=1)
        draw.line([(cx, cy - 42), (cx, cy + 42)], fill=accent1, width=1)
        draw.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=accent1)


def _verified_anchor_count(
    work: dict, resources: PaperResources, source_repo: str
) -> int:
    count = 1  # canonical work page
    if work.get("doi"):
        count += 1
    if source_repo or work.get("publishing", {}).get("identifiers", {}).get("github"):
        count += 1
    if resources.primary_pdf_url or resources.pdfs or resources.release_pdfs:
        count += 1
    if resources.full_text:
        count += 1
    if (
        "arxiv" in str(work.get("doi") or "").lower()
        or "arxiv.org" in str(work.get("url") or "").lower()
    ):
        count += 1
    return count


def render_work_cover_webp(
    work: dict,
    enrichment: dict,
    repo_root: Path,
    *,
    resources: PaperResources,
    software_figures: list[dict] | tuple[dict, ...] = (),
    source_repo_url: str = "",
    series_summary: dict | None = None,
    figure: tuple[Image.Image | None, str, str] | None = None,
) -> tuple[bytes, dict[str, Any]]:
    """Render one deterministic 384x202 WebP cover card (supersampled from 480x252)."""
    W, H = 480, 252
    style = DOMAIN_STYLE.get(work.get("domain_name", ""), DOMAIN_STYLE["Other"])
    accent1, accent2 = style["rgb1"], style["rgb2"]

    img = Image.new("RGB", (W, H), (12, 11, 10))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 4, H), fill=accent1)
    draw.line([(12, 10), (W - 12, 10)], fill=(54, 49, 43), width=1)
    draw.line([(12, 13), (W - 12, 13)], fill=(34, 31, 28), width=1)
    draw.line([(12, H - 12), (W - 12, H - 12)], fill=(54, 49, 43), width=1)

    if figure is None:
        fig_im, source_kind, source_ref = select_cover_figure(
            work,
            repo_root,
            resources=resources,
            software_figures=software_figures,
        )
    else:
        fig_im, source_kind, source_ref = figure
    has_fig = fig_im is not None

    f_eyebrow = _load_font(9, bold=True)
    f_title = _load_font(15 if has_fig else 16, bold=True)
    f_meta = _load_font(10, bold=False)
    f_chip = _load_font(8, bold=True)

    text_max_w = 236 if has_fig else 270
    eyebrow = f"{work.get('domain_name', 'Work').upper()} · {str(work.get('type', 'Work')).upper()}"
    if draw.textbbox((0, 0), eyebrow, font=f_eyebrow)[2] > text_max_w - 64:
        eyebrow = f"{style['code']} · {str(work.get('type', 'Work')).upper()}"
    draw.text((16, 20), eyebrow, font=f_eyebrow, fill=accent1)

    num_txt = f"#{work['num']} · {work['year']}"
    nw = draw.textbbox((0, 0), num_txt, font=f_eyebrow)[2]
    draw.text((16 + text_max_w - nw, 20), num_txt, font=f_eyebrow, fill=accent2)

    y = 40
    for line in _wrap_pil_lines(draw, work["title"], f_title, text_max_w, 4):
        draw.text((16, y), line, font=f_title, fill=(244, 241, 234))
        y += 19 if has_fig else 21

    y = max(y + 6, 130)
    draw.line([(16, y), (16 + 80, y)], fill=accent1, width=2)
    y += 9

    authors = work.get("authors") or []
    if authors:
        a_str = ", ".join(a.split(",")[0].strip() for a in authors[:3]) + (
            " et al." if len(authors) > 3 else ""
        )
    else:
        a_str = work.get("venue") or "Unified Bibliography"
    for line in _wrap_pil_lines(draw, a_str, f_meta, text_max_w, 1):
        draw.text((16, y), line, font=f_meta, fill=(212, 206, 194))
        y += 14
    venue_txt = work.get("venue") or ""
    if venue_txt and authors:
        for line in _wrap_pil_lines(draw, venue_txt, f_meta, text_max_w, 1):
            draw.text((16, y), line, font=f_meta, fill=(148, 143, 132))
            y += 14

    kws = enrichment.get("keywords", [])[:2]
    px, py = 16, H - 46
    for kw in kws:
        label = kw[:16] + ("…" if len(kw) > 16 else "")
        tw = draw.textbbox((0, 0), label, font=f_chip)[2]
        if px + tw + 10 > 16 + text_max_w:
            break
        draw.rectangle(
            (px, py, px + tw + 8, py + 16),
            fill=(22, 20, 18),
            outline=(64, 59, 53),
            width=1,
        )
        draw.text((px + 4, py + 3), label, font=f_chip, fill=(207, 201, 189))
        px += tw + 12

    doi_val = str(work.get("doi") or "").strip()
    if doi_val:
        candidate_footer = f"danielarifriedman.com · {doi_val}"
        footer_text = (
            candidate_footer
            if draw.textbbox((0, 0), candidate_footer, font=f_chip)[2] <= text_max_w
            else doi_val
        )
    else:
        footer_text = f"danielarifriedman.com · {work['citation_key']}"
    while (
        draw.textbbox((0, 0), footer_text, font=f_chip)[2] > text_max_w
        and len(footer_text) > 12
    ):
        footer_text = footer_text[:-2] + "…"
    draw.text((16, H - 24), footer_text, font=f_chip, fill=(134, 129, 120))
    if fig_im is not None:
        zx0, zy0, zx1, zy1 = 264, 18, W - 12, H - 18
        zw, zh = zx1 - zx0, zy1 - zy0
        pad = 3
        src = (
            fig_im.copy()
            if source_kind == "DOCUMENT PLATE"
            else _trim_figure_margin(fig_im).copy()
        )
        src.thumbnail((zw - 2 * pad, zh - 20 - 2 * pad), Image.Resampling.LANCZOS)
        mw, mh = src.width + 2 * pad, src.height + 2 * pad
        mx0 = zx0 + (zw - mw) // 2
        my0 = zy0 + (zh - 18 - mh) // 2
        mx1, my1 = mx0 + mw, my0 + mh
        bg_fill = (246, 244, 238) if _is_light_image(src) else (18, 17, 15)
        draw.rectangle(
            (mx0, my0, mx1, my1), fill=bg_fill, outline=(72, 67, 60), width=1
        )
        ox, oy = mx0 + pad, my0 + pad
        if src.mode == "RGBA":
            bg_rgba = Image.new("RGBA", src.size, (*bg_fill, 255))
            comp = Image.alpha_composite(bg_rgba, src).convert("RGB")
            img.paste(comp, (ox, oy))
        else:
            img.paste(src.convert("RGB"), (ox, oy))
        bw = draw.textbbox((0, 0), source_kind, font=f_chip)[2]
        draw.rectangle(
            (mx0, my1 + 3, mx0 + bw + 10, my1 + 17),
            fill=(24, 22, 20),
            outline=accent1,
            width=1,
        )
        draw.text((mx0 + 5, my1 + 5), source_kind, font=f_chip, fill=(244, 241, 234))
    else:
        rx0, ry0, rx1, ry1 = 294, 20, W - 14, H - 20
        draw.rectangle(
            (rx0, ry0, rx1, ry1), fill=(18, 16, 15), outline=(56, 51, 45), width=1
        )
        draw.rectangle((rx0, ry0, rx1, ry0 + 3), fill=accent1)
        cx = (rx0 + rx1) // 2

        if series_summary is not None and series_summary.get("yearly_counts"):
            ep_count = int(series_summary["count"])
            tr_count = int(series_summary["transcript_count"])
            yr_items = sorted(series_summary["yearly_counts"].items())[-7:]
            max_c = max((cnt for _, cnt in yr_items), default=1)
            hdr = f"{ep_count} ARCHIVED {'EPISODE' if ep_count == 1 else 'EPISODES'}"
            hw = draw.textbbox((0, 0), hdr, font=f_chip)[2]
            draw.text((cx - hw // 2, ry0 + 12), hdr, font=f_chip, fill=accent1)
            chart_x0, chart_x1 = rx0 + 14, rx1 - 14
            base_y, max_h = ry0 + 132, 86
            draw.line(
                [(chart_x0, base_y), (chart_x1, base_y)], fill=(64, 59, 53), width=1
            )
            step = (chart_x1 - chart_x0) / max(1, len(yr_items))
            bar_w = max(8, int(step * 0.62))
            for idx_y, (yr_s, cnt) in enumerate(yr_items):
                bx = int(chart_x0 + idx_y * step + (step - bar_w) / 2)
                bh = max(4, int((cnt / max_c) * max_h))
                col = accent1 if idx_y == len(yr_items) - 1 else accent2
                draw.rectangle((bx, base_y - bh, bx + bar_w, base_y), fill=col)
                clbl = str(cnt)
                cw_b = draw.textbbox((0, 0), clbl, font=f_chip)[2]
                draw.text(
                    (bx + (bar_w - cw_b) // 2, base_y - bh - 12),
                    clbl,
                    font=f_chip,
                    fill=(212, 206, 194),
                )
                ylbl = yr_s[-2:]
                yw_b = draw.textbbox((0, 0), ylbl, font=f_chip)[2]
                draw.text(
                    (bx + (bar_w - yw_b) // 2, base_y + 4),
                    ylbl,
                    font=f_chip,
                    fill=(148, 143, 132),
                )
            stats_rows = [
                f"{series_summary['span_start'][:4]}–{series_summary['span_end'][:4]} · {tr_count} {'TRANSCRIPT' if tr_count == 1 else 'TRANSCRIPTS'}",
                "VERIFIED VIDEO SERIES",
            ]
            sy = ry0 + 158
        else:
            cy = ry0 + 48
            _draw_domain_motif_pil(draw, style["motif"], cx, cy, accent1, accent2)
            n_m = len(enrichment.get("methods", []))
            n_f = len(enrichment.get("findings", []))
            n_rel = len(work.get("related", []))
            anchors = _verified_anchor_count(work, resources, source_repo_url)
            abs_words = len(
                abstract_display_text(enrichment.get("abstract", "")).split()
            )
            # Compact quantitative completeness meters inside structural panel
            bars = [
                (
                    "ABS",
                    min(1.0, abs_words / 180.0),
                    accent1 if abs_words else (64, 59, 53),
                ),
                ("ANC", min(1.0, anchors / 5.0), accent2),
                ("REL", min(1.0, n_rel / 6.0), accent2 if n_rel else (64, 59, 53)),
                ("TXT", 1.0 if work.get("has_full_text") else 0.0, accent1),
            ]
            by = ry0 + 98
            bar_track_x0, bar_track_x1 = rx0 + 44, rx1 - 14
            for lbl_b, frac_b, col_b in bars:
                draw.text((rx0 + 12, by - 1), lbl_b, font=f_chip, fill=(158, 152, 142))
                draw.rectangle(
                    (bar_track_x0, by + 2, bar_track_x1, by + 7), fill=(32, 29, 26)
                )
                if frac_b > 0:
                    fill_x = bar_track_x0 + max(
                        4, int((bar_track_x1 - bar_track_x0) * frac_b)
                    )
                    draw.rectangle((bar_track_x0, by + 2, fill_x, by + 7), fill=col_b)
                by += 13
            if n_m or n_f:
                stats_rows = [
                    f"METHODS {n_m} · FINDINGS {n_f}",
                    f"ANCHORS {anchors} · RELATED {n_rel}",
                    "FULL TEXT" if work.get("has_full_text") else "METADATA CURATED",
                ]
            else:
                row1 = (
                    f"ABSTRACT {abs_words}W"
                    if abs_words
                    else str(work.get("type", "WORK")).upper()
                )
                stats_rows = [
                    row1,
                    f"ANCHORS {anchors} · RELATED {n_rel}",
                    work.get("license")
                    or ("OPEN TEXT" if work.get("has_full_text") else "CATALOG ENTRY"),
                ]
            sy = ry0 + 154
        for row_txt in stats_rows:
            clipped = _wrap_pil_lines(
                draw, str(row_txt)[:26], f_chip, rx1 - rx0 - 16, 1
            )[0]
            tw = draw.textbbox((0, 0), clipped, font=f_chip)[2]
            draw.text((cx - tw // 2, sy), clipped, font=f_chip, fill=(207, 201, 189))
            sy += 16
    if (W, H) != (COVER_WIDTH, COVER_HEIGHT):
        img = img.resize((COVER_WIDTH, COVER_HEIGHT), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=COVER_WEBP_QUALITY, method=COVER_WEBP_METHOD)
    payload = buf.getvalue()
    meta = {
        "path": work_cover_rel_path(work["citation_key"]),
        "width": COVER_WIDTH,
        "height": COVER_HEIGHT,
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "source_kind": source_kind,
        "source_ref": source_ref,
    }
    return payload, meta


def render_work_og_jpeg(
    work: dict,
    enrichment: dict,
    repo_root: Path,
    *,
    resources: PaperResources,
    software_figures: list[dict] | tuple[dict, ...] = (),
    source_repo_url: str = "",
    series_summary: dict | None = None,
    figure: tuple[Image.Image | None, str, str] | None = None,
) -> tuple[bytes, dict[str, Any]]:
    """Render one deterministic 1200x630 JPEG social card for a canonical work.

    The card reuses the selected cover figure at its native resolution and adds
    the work's title, domain treatment, and bounded provenance labels.  It never
    upscales the 384x202 WebP hero cover.
    """
    W, H = OG_WIDTH, OG_HEIGHT
    style = DOMAIN_STYLE.get(work.get("domain_name", ""), DOMAIN_STYLE["Other"])
    accent1, accent2 = style["rgb1"], style["rgb2"]

    if figure is None:
        fig_im, source_kind, source_ref = select_cover_figure(
            work,
            repo_root,
            resources=resources,
            software_figures=software_figures,
        )
    else:
        fig_im, source_kind, source_ref = figure
    has_fig = fig_im is not None

    img = Image.new("RGB", (W, H), (12, 11, 10))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 10, H), fill=accent1)
    draw.line([(28, 24), (W - 28, 24)], fill=(54, 49, 43), width=2)
    draw.line([(28, H - 24), (W - 28, H - 24)], fill=(54, 49, 43), width=2)

    f_eyebrow = _load_font(20, bold=True)
    f_title = _load_font(46, bold=True)
    f_meta = _load_font(22)
    f_small = _load_font(17)
    f_label = _load_font(15, bold=True)

    text_x = 40
    text_w = 620
    eyebrow = (
        f"{str(work.get('domain_name') or 'Work').upper()} · "
        f"{str(work.get('type') or 'Work').upper()} · "
        f"#{work.get('num', '-')} · {work.get('year', '')}"
    )
    draw.text(
        (text_x, 44),
        _wrap_pil_lines(draw, eyebrow, f_eyebrow, text_w, 1)[0],
        font=f_eyebrow,
        fill=accent1,
    )

    y = 88
    for line in _wrap_pil_lines(
        draw, str(work.get("title") or "Work"), f_title, text_w, 4
    ):
        draw.text((text_x, y), line, font=f_title, fill=(244, 241, 234))
        y += 54
    y = max(y + 16, 330)
    draw.line([(text_x, y), (text_x + 120, y)], fill=accent1, width=4)
    y += 24

    authors = work.get("authors") or []
    if authors:
        author_text = ", ".join(a.split(",")[0].strip() for a in authors[:4]) + (
            " et al." if len(authors) > 4 else ""
        )
    else:
        author_text = work.get("venue") or "Unified Bibliography"
    for line in _wrap_pil_lines(draw, author_text, f_meta, text_w, 2):
        draw.text((text_x, y), line, font=f_meta, fill=(212, 206, 194))
        y += 28
    if work.get("venue") and authors:
        for line in _wrap_pil_lines(draw, str(work["venue"]), f_small, text_w, 1):
            draw.text((text_x, y), line, font=f_small, fill=(148, 143, 132))
            y += 24

    draw.text((text_x, H - 132), "VISUAL SOURCE", font=f_label, fill=(148, 143, 132))
    source_label = str(source_kind or "STRUCTURAL SUMMARY").replace("_", " ").title()
    provenance = source_label if not source_ref else f"{source_label} · {source_ref}"
    provenance = _clip_chars(provenance, 110)
    py = H - 106
    for line in _wrap_pil_lines(draw, provenance, f_small, text_w, 2):
        draw.text((text_x, py), line, font=f_small, fill=(212, 206, 194))
        py += 24
    footer = f"danielarifriedman.com · #{work.get('num', '-')} · {work.get('year', '')}"
    draw.text(
        (text_x, H - 44), _clip_chars(footer, 62), font=f_small, fill=(134, 129, 120)
    )

    panel_x0, panel_y0 = 720, 48
    panel_x1, panel_y1 = W - 40, H - 48
    panel_w, panel_h = panel_x1 - panel_x0, panel_y1 - panel_y0
    draw.rectangle(
        (panel_x0, panel_y0, panel_x1, panel_y1),
        fill=(18, 16, 15),
        outline=(56, 51, 45),
        width=2,
    )
    draw.rectangle((panel_x0, panel_y0, panel_x1, panel_y0 + 5), fill=accent1)
    if has_fig:
        pad = 10
        src = (
            fig_im.copy()
            if source_kind == "DOCUMENT PLATE"
            else _trim_figure_margin(fig_im).copy()
        )
        src.thumbnail(
            (panel_w - 2 * pad - 16, panel_h - 2 * pad - 72),
            Image.Resampling.LANCZOS,
        )
        frame_w, frame_h = src.width + 2 * pad, src.height + 2 * pad
        fx0 = panel_x0 + (panel_w - frame_w) // 2
        fy0 = panel_y0 + (panel_h - frame_h) // 2
        fx1, fy1 = fx0 + frame_w, fy0 + frame_h
        bg_fill = (246, 244, 238) if _is_light_image(src) else (18, 17, 15)
        draw.rectangle(
            (fx0, fy0, fx1, fy1), fill=bg_fill, outline=(72, 67, 60), width=2
        )
        ox, oy = fx0 + pad, fy0 + pad
        if src.mode == "RGBA":
            bg_rgba = Image.new("RGBA", src.size, (*bg_fill, 255))
            img.paste(Image.alpha_composite(bg_rgba, src).convert("RGB"), (ox, oy))
        else:
            img.paste(src.convert("RGB"), (ox, oy))
        badge = str(source_kind or "FIGURE").replace("_", " ").title()
        bw = draw.textbbox((0, 0), badge, font=f_label)[2]
        draw.rectangle(
            (panel_x0 + 14, panel_y1 - 38, panel_x0 + 24 + bw, panel_y1 - 14),
            fill=(24, 22, 20),
            outline=accent1,
            width=1,
        )
        draw.text(
            (panel_x0 + 19, panel_y1 - 34), badge, font=f_label, fill=(244, 241, 234)
        )
    else:
        cx = (panel_x0 + panel_x1) // 2
        if series_summary is not None and series_summary.get("yearly_counts"):
            ep_count = int(series_summary["count"])
            header = f"{ep_count} ARCHIVED {'EPISODE' if ep_count == 1 else 'EPISODES'}"
            hw = draw.textbbox((0, 0), header, font=f_label)[2]
            draw.text((cx - hw // 2, panel_y0 + 22), header, font=f_label, fill=accent1)
            items = sorted(series_summary["yearly_counts"].items())[-7:]
            max_count = max((count for _, count in items), default=1)
            chart_x0, chart_x1 = panel_x0 + 30, panel_x1 - 30
            base_y = panel_y1 - 52
            max_bar_h = 260
            step = (chart_x1 - chart_x0) / max(1, len(items))
            bar_w = max(16, int(step * 0.58))
            draw.line(
                [(chart_x0, base_y), (chart_x1, base_y)], fill=(64, 59, 53), width=2
            )
            for index, (year_label, count) in enumerate(items):
                bx = int(chart_x0 + index * step + (step - bar_w) / 2)
                bh = max(6, int((count / max_count) * max_bar_h))
                color = accent1 if index == len(items) - 1 else accent2
                draw.rectangle((bx, base_y - bh, bx + bar_w, base_y), fill=color)
                label = str(count)
                lw = draw.textbbox((0, 0), label, font=f_label)[2]
                draw.text(
                    (bx + (bar_w - lw) // 2, base_y - bh - 22),
                    label,
                    font=f_label,
                    fill=(212, 206, 194),
                )
                year_text = str(year_label)[-2:]
                yw = draw.textbbox((0, 0), year_text, font=f_label)[2]
                draw.text(
                    (bx + (bar_w - yw) // 2, base_y + 8),
                    year_text,
                    font=f_label,
                    fill=(148, 143, 132),
                )
        else:
            _draw_domain_motif_pil(
                draw, style["motif"], cx, panel_y0 + 170, accent1, accent2
            )
            methods = len(enrichment.get("methods") or [])
            findings = len(enrichment.get("findings") or [])
            related = len(work.get("related") or [])
            anchors = _verified_anchor_count(work, resources, source_repo_url)
            abstract_words = len(
                abstract_display_text(enrichment.get("abstract", "")).split()
            )
            rows = [
                f"ABSTRACT {abstract_words} WORDS"
                if abstract_words
                else str(work.get("type") or "WORK").upper(),
                f"METHODS {methods} · FINDINGS {findings}",
                f"ANCHORS {anchors} · RELATED {related}",
                "FULL TEXT" if work.get("has_full_text") else "CATALOG ENTRY",
            ]
            sy = panel_y0 + 300
            for row in rows:
                text = _wrap_pil_lines(draw, str(row)[:44], f_small, panel_w - 40, 1)[0]
                tw = draw.textbbox((0, 0), text, font=f_small)[2]
                draw.text((cx - tw // 2, sy), text, font=f_small, fill=(207, 201, 189))
                sy += 28

    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=OG_JPEG_QUALITY, optimize=False)
    payload = buf.getvalue()
    meta = {
        "og_path": work_og_rel_path(work["citation_key"]),
        "og_width": OG_WIDTH,
        "og_height": OG_HEIGHT,
        "og_bytes": len(payload),
        "og_sha256": hashlib.sha256(payload).hexdigest(),
    }
    return payload, meta


def _clip_chars(text: str, limit: int) -> str:
    clean = " ".join(str(text or "").split()).strip()
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:.–—-")
    if not cut:
        cut = clean[: limit - 1]
    return cut + "…"


_COVER_SOURCE_LABELS = {
    "SOFTWARE FIGURE": "software or art project figure",
    "PAPER FIGURE": "paper figure from the archived paper folder",
    "MANUSCRIPT FIGURE": "manuscript figure from the archived PDF",
    "DOCUMENT PLATE": "document plate: first page of the archived PDF",
}


def cover_alt_text(work: dict, cover: dict | None) -> str:
    """Return bounded, provenance-aware alt text for a work cover or social card."""
    title = " ".join(str(work.get("title") or "Work").split()).strip() or "Work"
    kind = str((cover or {}).get("source_kind") or "").strip().upper()
    ref = " ".join(str((cover or {}).get("source_ref") or "").split()).strip()
    label = _COVER_SOURCE_LABELS.get(
        kind,
        "structural summary of the work's abstract, methods, and provenance",
    )
    detail = f"{label}: {_clip_chars(ref, 72)}" if ref else label
    detail = _clip_chars(detail, 120)
    prefix = "Visual cover card for "
    separator = " — "
    title_budget = COVER_ALT_MAX_CHARS - len(prefix) - len(separator) - len(detail)
    title = _clip_chars(title, max(24, title_budget))
    return _clip_chars(f"{prefix}{title}{separator}{detail}", COVER_ALT_MAX_CHARS)


def _wrap_svg_lines(text: str, max_chars: int, max_lines: int) -> list[str]:
    clean = " ".join(str(text or "").split()).strip()
    if not clean:
        return []
    words = _tokenize_for_wrap(clean)
    lines: list[str] = []
    cur = ""
    for word in words:
        sep = "" if (not cur or cur.endswith(("_", "/", "-"))) else " "
        trial = cur + sep + word
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
                if len(lines) >= max_lines:
                    lines[-1] = _clip_chars(lines[-1], max_chars - 1).rstrip("…") + "…"
                    return lines
            cur = word[:max_chars] if len(word) > max_chars else word
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def _domain_svg_icon(motif: str) -> str:
    """Compact pure-SVG domain glyph inside a 28x28 box at (22, 18)."""
    if motif == "blanket":
        return (
            '<circle cx="36" cy="32" r="12" class="gir"/>'
            '<polygon points="36,22 45,38 27,38" class="gis"/>'
            '<circle cx="36" cy="32" r="2.5" class="gid"/>'
        )
    if motif == "shield":
        return (
            '<polygon points="36,20 46,25 44,37 36,44 28,37 26,25" class="gis"/>'
            '<circle cx="36" cy="32" r="2.5" class="gid"/>'
        )
    if motif == "colony":
        return (
            '<polygon points="36,20 46,26 46,38 36,44 26,38 26,26" class="gis"/>'
            '<circle cx="36" cy="32" r="2.5" class="gid"/>'
        )
    if motif == "stack":
        return (
            '<rect x="25" y="21" width="22" height="5" class="gis"/>'
            '<rect x="25" y="29" width="22" height="5" class="gis"/>'
            '<rect x="25" y="37" width="22" height="5" class="gis"/>'
        )
    if motif == "tetra":
        return (
            '<polygon points="36,20 46,38 26,38" class="gis"/>'
            '<polygon points="36,44 46,26 26,26" class="gir"/>'
        )
    if motif == "helix":
        return '<path d="M29 21 C43 26, 29 38, 43 43 M43 21 C29 26, 43 38, 29 43" class="gis"/>'
    if motif == "wave":
        return (
            '<rect x="25" y="28" width="3" height="10" class="gid"/>'
            '<rect x="31" y="23" width="3" height="16" class="gid"/>'
            '<rect x="37" y="20" width="3" height="22" class="gid"/>'
            '<rect x="43" y="26" width="3" height="13" class="gid"/>'
        )
    if motif == "ring":
        return (
            '<circle cx="36" cy="32" r="11" class="gir"/>'
            '<circle cx="36" cy="32" r="3" class="gid"/>'
            '<circle cx="36" cy="21" r="2" class="gid"/>'
            '<circle cx="46" cy="37" r="2" class="gid"/>'
            '<circle cx="26" cy="37" r="2" class="gid"/>'
        )
    return (
        '<circle cx="36" cy="32" r="11" class="gir"/>'
        '<line x1="23" y1="32" x2="49" y2="32" class="gis"/>'
        '<line x1="36" y1="19" x2="36" y2="45" class="gis"/>'
    )


def _split_sentences(text: str, limit: int = 3) -> list[str]:
    clean = " ".join(str(text or "").split()).strip()
    if not clean:
        return []
    raw_parts = re.split(
        r"(?<![A-Z]\.)(?<!\b[A-Z]\.[A-Z]\.)(?<=[.!?])\s+(?![A-Z]\.)", clean
    )
    merged: list[str] = []
    for part in raw_parts:
        frag = part.strip()
        if not frag:
            continue
        if merged and len(frag) < 18:
            merged[-1] = f"{merged[-1]} {frag}"
        else:
            merged.append(frag)
    return merged[:limit]


def render_graphical_abstract_svg(
    work: dict,
    enrichment: dict,
    *,
    resources: PaperResources,
    software_figures: list[dict] | tuple[dict, ...] = (),
    source_repo_url: str = "",
    series_summary: dict | None = None,
) -> tuple[str, str]:
    """Build a compact, accessible pure-SVG graphical abstract and provenance note."""
    key = work["citation_key"]
    style = DOMAIN_STYLE.get(work.get("domain_name", ""), DOMAIN_STYLE["Other"])
    abstract = abstract_display_text(enrichment.get("abstract", ""))
    methods = list(enrichment.get("methods") or [])
    findings = list(enrichment.get("findings") or [])
    concepts = list(enrichment.get("concepts") or [])
    keywords = list(enrichment.get("keywords") or [])
    related = list(work.get("related") or [])

    if series_summary is not None:
        prov_badge = "VIDEO ARCHIVE"
    elif resources.full_text:
        prov_badge = "FULL TEXT PROVENANCE"
    elif methods or findings or abstract:
        prov_badge = "CURATED METADATA"
    else:
        prov_badge = "CATALOG RECORD"

    # Column 1: Context & Framing
    authors = work.get("authors") or []
    author_str = (
        ", ".join(a.split(",")[0].strip() for a in authors[:3])
        + (" et al." if len(authors) > 3 else "")
        if authors
        else (work.get("venue") or "Catalog entry")
    )
    col1_rows: list[tuple[str, list[str]]] = [
        ("CONTRIBUTORS", _wrap_svg_lines(author_str, 34, 2)),
        (
            "VENUE & YEAR",
            [_clip_chars(f"{work.get('venue') or 'Archive'} ({work['year']})", 34)],
        ),
    ]
    if work.get("doi"):
        col1_rows.append(("IDENTIFIER", [_clip_chars(work["doi"], 34)]))
    elif source_repo_url:
        col1_rows.append(
            (
                "REPOSITORY",
                [_clip_chars(source_repo_url.removeprefix("https://github.com/"), 34)],
            )
        )
    else:
        col1_rows.append(("KEY", [_clip_chars(key, 34)]))

    # Column 2: Methods / Series Yearly Distribution / Provenance Scope
    col2_head = "02 / METHODS & DESIGN"
    col2_cards: list[list[str]] = []
    series_bars: list[tuple[str, int]] = []
    if methods:
        for item in methods[:3]:
            name_only = item.split(" — ", 1)[0].strip()
            col2_cards.append(_wrap_svg_lines(name_only, 38, 3))
    elif series_summary is not None:
        col2_head = "02 / SERIES ARCHIVE"
        series_bars = list((series_summary.get("yearly_counts") or {}).items())[-7:]
        tr_n = int(series_summary["transcript_count"])
        tr_word = "transcript" if tr_n == 1 else "transcripts"
        col2_cards = [
            [
                f"{series_summary['count']} episodes · {series_summary['span_start']} to {series_summary['span_end']}"
            ],
            [f"{tr_n} bundled {tr_word} · {len(series_bars)} active years"],
        ]
    else:
        col2_head = "02 / ARCHIVE SCOPE"
        col2_cards = [
            [
                _clip_chars(
                    f"{work.get('type', 'Work')} in {work.get('domain_name', 'Catalog')}",
                    38,
                )
            ],
            [
                "Source text extracted locally"
                if resources.full_text
                else (
                    "Remote PDF archive linked"
                    if resources.remote_primary_pdf
                    else "Metadata catalog projection"
                )
            ],
            [
                _clip_chars(f"Software: {work['_catalog_software'][0][0]}", 38)
                if work.get("_catalog_software")
                else _clip_chars(f"Related works mapped: {len(related)}", 38)
            ],
        ]

    # Column 3: Key Findings / Outputs / Abstract Summary
    col3_head = "03 / KEY FINDINGS & OUTPUTS"
    col3_cards: list[list[str]] = []
    if findings:
        for item in findings[:3]:
            col3_cards.append(_wrap_svg_lines(item, 38, 3))
    elif concepts:
        col3_head = "03 / KEY CONCEPTS"
        for item in concepts[:3]:
            col3_cards.append(_wrap_svg_lines(item, 38, 3))
    elif abstract:
        col3_head = "03 / SUMMARY POINTS"
        for sentence in _split_sentences(abstract, 3):
            col3_cards.append(_wrap_svg_lines(sentence, 38, 3))
    else:
        col3_head = "03 / SOURCE STATUS"
        col3_cards = [
            ["No in-repo abstract or full text"],
            ["Consult primary DOI / venue source"],
        ]

    # Bottom verified ecosystem strip
    has_pdf = bool(
        resources.primary_pdf_url or resources.pdfs or resources.release_pdfs
    )
    has_figs = bool(resources.images or software_figures)
    has_sw = bool(source_repo_url or work.get("_catalog_software"))
    doi_str = str(work.get("doi") or "")
    url_str = str(work.get("url") or "")
    pills = [
        ("DOI", bool(doi_str)),
        ("PDF", has_pdf),
        ("FULL TEXT", bool(resources.full_text)),
        ("FIGURES", has_figs),
        ("GITHUB", bool(source_repo_url) or "github.com" in url_str.lower()),
        ("SOFTWARE", has_sw),
        ("ARXIV", "arxiv" in doi_str.lower() or "arxiv.org" in url_str.lower()),
        (f"RELATED ({len(related)})", bool(related)),
    ]

    title_id = "ga-t"
    desc_id = "ga-d"
    summary_desc = (
        f"Visual summary of {work['title']} ({work['year']}): "
        f"{work.get('domain_name', '')} {work.get('type', '')} with "
        f"{len(methods)} methods, {len(findings)} findings, and {len(related)} related works."
    )

    title_lines = _wrap_svg_lines(work["title"], 74, 2)
    if len(title_lines) == 2 and len(work["title"]) > 142:
        title_lines[1] = _clip_chars(title_lines[1], 72).rstrip("…") + "…"
    has_two_titles = len(title_lines) > 1
    hdr_rule_y = 78 if has_two_titles else 64
    panel_y = 90 if has_two_titles else 76
    panel_h = 224
    bot_rule_y = panel_y + panel_h + 11
    pill_y = bot_rule_y + 10
    svg_h = pill_y + 34
    arrow_y = panel_y + panel_h // 2

    parts = [
        f'<svg class="graphical-abstract-svg {style["css"]}" viewBox="0 0 920 {svg_h}" role="img" aria-labelledby="{title_id} {desc_id}">',
        f'<title id="{title_id}">Graphical abstract: {h(work["title"])}</title>',
        f'<desc id="{desc_id}">{h(summary_desc)}</desc>',
        f'<rect x="1" y="1" width="918" height="{svg_h - 2}" class="gb"/>',
        f'<rect x="1" y="1" width="5" height="{svg_h - 2}" class="gab"/>',
        _domain_svg_icon(style["motif"]),
        f'<text x="58" y="29" class="ge">{h(str(work.get("domain_name") or "RESEARCH").upper())} · {h(str(work.get("type") or "WORK").upper())} · {h(work.get("year", ""))} · #{h(work.get("num", "-"))}</text>',
        '<rect x="704" y="15" width="198" height="22" class="gbb"/>',
        f'<text x="803" y="30" class="gbt">{h(prov_badge)}</text>',
        f'<text x="58" y="51" class="gt">{h(title_lines[0])}</text>',
        (
            f'<text x="58" y="69" class="gt">{h(title_lines[1])}</text>'
            if has_two_titles
            else ""
        ),
        f'<line x1="18" y1="{hdr_rule_y}" x2="902" y2="{hdr_rule_y}" class="gr"/>',
        f'<rect x="18" y="{panel_y}" width="248" height="{panel_h}" class="gpn"/>',
        f'<text x="30" y="{panel_y + 19}" class="gch">01 / CONTEXT &amp; FRAMING</text>',
        f'<path d="M270 {arrow_y} L286 {arrow_y} M280 {arrow_y - 5} L286 {arrow_y} L280 {arrow_y + 5}" class="gar"/>',
        f'<rect x="290" y="{panel_y}" width="298" height="{panel_h}" class="gpn"/>',
        f'<text x="302" y="{panel_y + 19}" class="gch">{col2_head}</text>',
        f'<path d="M592 {arrow_y} L608 {arrow_y} M602 {arrow_y - 5} L608 {arrow_y} L602 {arrow_y + 5}" class="gar"/>',
        f'<rect x="612" y="{panel_y}" width="290" height="{panel_h}" class="gpn"/>',
        f'<text x="624" y="{panel_y + 19}" class="gch">{col3_head}</text>',
        '<g class="gc">',
    ]

    cy = panel_y + 38
    for lbl, lines in col1_rows:
        parts.append(f'<text x="30" y="{cy}" class="l">{lbl}</text>')
        cy += 14
        for line in lines:
            parts.append(f'<text x="30" y="{cy}">{h(line)}</text>')
            cy += 14
        cy += 6
    parts.append("</g>")

    if keywords:
        parts.append('<g class="gh">')
        kx = 30
        ky = panel_y + panel_h - 48
        for kw in keywords[:4]:
            label = _clip_chars(kw, 24)
            w_chip = max(46, len(label) * 6 + 14)
            if kx + w_chip > 256:
                if ky >= panel_y + panel_h - 28:
                    break
                kx = 30
                ky += 22
            parts.append(f'<rect x="{kx}" y="{ky}" width="{w_chip}" height="18"/>')
            parts.append(
                f'<text x="{kx + w_chip // 2}" y="{ky + 12}">{h(label)}</text>'
            )
            kx += w_chip + 6
        parts.append("</g>")

    parts.append('<g class="gd">')
    # Column 2: render yearly sparkline when Series, otherwise stacked cards
    if series_bars:
        ry = panel_y + 30
        for card_lines in col2_cards[:2]:
            parts.append(f'<rect x="302" y="{ry}" width="274" height="28"/>')
            parts.append(f'<text x="312" y="{ry + 18}">{h(card_lines[0])}</text>')
            ry += 34
        # Yearly episode bar chart inside Column 2
        chart_x0, chart_w, chart_y_base, chart_h = 308, 262, panel_y + panel_h - 24, 94
        max_val = max((cnt for _, cnt in series_bars), default=1)
        parts.append(
            f'<line x1="{chart_x0}" y1="{chart_y_base}" x2="{chart_x0 + chart_w}" y2="{chart_y_base}" class="gr"/>'
        )
        step = chart_w / max(1, len(series_bars))
        bw_svg = max(14, int(step * 0.56))
        for idx_b, (yr_str, cnt_val) in enumerate(series_bars):
            bx = int(chart_x0 + idx_b * step + (step - bw_svg) / 2)
            bh = max(4, int((cnt_val / max_val) * chart_h))
            by = chart_y_base - bh
            if idx_b == len(series_bars) - 1:
                parts.append(
                    f'<rect x="{bx}" y="{by}" width="{bw_svg}" height="{bh}" class="gab"/>'
                )
            else:
                parts.append(
                    f'<rect x="{bx}" y="{by}" width="{bw_svg}" height="{bh}" class="gbb"/>'
                )
            parts.append(
                f'<text x="{bx + bw_svg // 2}" y="{chart_y_base + 13}" class="l" text-anchor="middle">{h(yr_str)}</text>'
            )
        col_specs = ((624, 266, col3_cards),)
    else:
        col_specs = ((302, 274, col2_cards), (624, 266, col3_cards))

    for x0, width, cards_list in col_specs:
        ry = panel_y + 30
        for card_lines in cards_list[:3]:
            n_ln = min(3, max(1, len(card_lines)))
            card_h = {1: 34, 2: 46, 3: 58}[n_ln]
            parts.append(f'<rect x="{x0}" y="{ry}" width="{width}" height="{card_h}"/>')
            ty = ry + (21 if n_ln == 1 else 16 if n_ln == 2 else 15)
            for line in card_lines[:3]:
                parts.append(f'<text x="{x0 + 10}" y="{ty}">{h(line)}</text>')
                ty += 14
            ry += card_h + 6
    parts.append("</g>")

    parts.append(
        f'<line x1="18" y1="{bot_rule_y}" x2="902" y2="{bot_rule_y}" class="gr"/>'
    )
    parts.append('<g class="gp">')
    px = 18
    for label, active in pills:
        pw = max(56, len(label) * 7 + 18)
        if px + pw > 904:
            break
        st = "on" if active else "off"
        parts.append(
            f'<rect x="{px}" y="{pill_y}" width="{pw}" height="22" class="{st}"/>'
        )
        parts.append(
            f'<text x="{px + pw // 2}" y="{pill_y + 15}" class="{st}">{h(label)}</text>'
        )
        px += pw + 8
    parts.append("</g>")

    parts.append("</svg>")
    return "".join(parts), summary_desc
