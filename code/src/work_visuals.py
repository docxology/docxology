"""Deterministic work cover thumbnails and inline SVG graphical abstracts."""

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

COVER_WIDTH = 320
COVER_HEIGHT = 168
COVER_WEBP_QUALITY = 42
COVER_WEBP_METHOD = 6
COVERS_DIR = "assets/work-covers"
COVERS_MANIFEST = "data/work-covers-manifest.json"
COVERS_MANIFEST_VERSION = "WorkCovers.v1"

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


def load_software_media(repo_root: Path) -> dict[str, list[dict]]:
    """Load data/software-project-media.json project figure mappings cleanly."""
    path = repo_root / "data" / "software-project-media.json"
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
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
    except (OSError, json.JSONDecodeError):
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


def _load_font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    bold_path, reg_path = _bundled_font_paths()
    candidates = [bold_path if bold else reg_path]
    for candidate in candidates:
        if candidate:
            try:
                return ImageFont.truetype(candidate, size=size)
            except OSError:
                continue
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
    except (OSError, ValueError):
        return None
    return cursor


def _looks_like_qr_or_badge(image: Image.Image, raw_bytes: int | None = None) -> bool:
    """Detect square monochrome QR codes or small icon badges so hero figures win."""
    w0, h0 = image.size
    ratio = max(w0, h0) / max(1, min(w0, h0))
    if ratio > 1.25:
        return False
    sample = image.convert("RGB").resize((24, 24))
    px = list(sample.get_flattened_data())
    mid = sum(
        1
        for r, g, b in px
        if 45 < (0.299 * r + 0.587 * g + 0.114 * b) < 210
    ) / len(px)
    chroma = sum(max(rgb) - min(rgb) for rgb in px) / len(px)
    if chroma < 8.0 and mid < 0.22 and (raw_bytes is None or raw_bytes < 45_000):
        return True
    return False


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
        if path := figure.get("path"):
            asset = _safe_repo_image(repo_root, path)
            if asset is not None:
                with Image.open(asset) as im:
                    return im.convert("RGBA"), "SOFTWARE FIGURE", path

    candidates: list[tuple[float, Path]] = []
    for image_path in sorted(resources.images, key=natural_image_sort_key)[:36]:
        sz = image_path.stat().st_size
        if sz < 8_500 or sz > 8_000_000:
            continue
        try:
            with Image.open(image_path) as im:
                w0, h0 = im.size
                if _looks_like_qr_or_badge(im, sz):
                    continue
        except Exception:
            continue
        aspect = max(w0, h0) / max(1, min(w0, h0))
        if w0 >= 260 and h0 >= 180 and aspect < 2.85:
            match = _PAGE_TOKEN_RE.search(image_path.name)
            page_num = int(match.group(1)) if match else 999
            area_bonus = min(w0 * h0, 2_000_000) / 500_000.0
            score = (10.0 if page_num > 1 else 0.0) + area_bonus
            if page_num == 1 and w0 >= 500 and h0 >= 380 and aspect < 2.2 and sz >= 22_000:
                score += 12.0
            candidates.append((score, image_path))
            if page_num > 1 and w0 >= 450 and h0 >= 280 and aspect < 2.3 and sz >= 25_000:
                break
    if candidates:
        candidates.sort(key=lambda pair: -pair[0])
        chosen = candidates[0][1]
        with Image.open(chosen) as im:
            im.draft("RGB", (600, 600))
            return (
                im.convert("RGBA"),
                "PAPER FIGURE",
                chosen.relative_to(repo_root.resolve()).as_posix(),
            )
    if resources.pdfs and _pymupdf is not None:
        pdf_path = resources.primary_pdf or resources.pdfs[0]
        try:
            doc = _pymupdf.open(pdf_path)
        except Exception:
            doc = None
        if doc is not None:
            try:
                best_emb: tuple[float, int, bytes] | None = None
                for pno, page in enumerate(doc[:12], 1):
                    for info in page.get_images(full=True)[:6]:
                        base = doc.extract_image(info[0])
                        w0, h0 = int(base["width"]), int(base["height"])
                        raw = base["image"]
                        aspect = max(w0, h0) / max(1, min(w0, h0))
                        if w0 >= 260 and h0 >= 180 and len(raw) >= 8_500 and aspect < 2.85:
                            with Image.open(io.BytesIO(raw)) as probe:
                                if _looks_like_qr_or_badge(probe, len(raw)):
                                    continue
                            score = (
                                12.0 if (pno == 1 and w0 >= 600 and aspect < 2.2) else 10.0 if pno > 1 else 4.0
                            ) + min(w0 * h0, 2_000_000) / 500_000.0
                            if best_emb is None or score > best_emb[0]:
                                best_emb = (score, pno, raw)
                    if best_emb and best_emb[0] >= 15.0:
                        break
                if best_emb is not None:
                    with Image.open(io.BytesIO(best_emb[2])) as im:
                        rel_pdf = pdf_path.relative_to(repo_root.resolve()).as_posix()
                        return (
                            im.convert("RGBA"),
                            "MANUSCRIPT FIGURE",
                            f"{rel_pdf}#page={best_emb[1]}",
                        )
                best_pg = (0, 0)
                for idx, page in enumerate(doc[:8]):
                    n_drw = len(page.get_drawings())
                    if idx > 0 and n_drw > best_pg[0]:
                        best_pg = (n_drw, idx)
                target_idx = best_pg[1] if best_pg[0] >= 12 else 0
                pix = doc[target_idx].get_pixmap(dpi=80, alpha=False)
                im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                rel_pdf = pdf_path.relative_to(repo_root.resolve()).as_posix()
                return (
                    im.convert("RGBA"),
                    "DOCUMENT PLATE",
                    f"{rel_pdf}#page={target_idx + 1}",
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
            [(cx, cy - 40), (cx + 34, cy - 22), (cx + 26, cy + 20), (cx, cy + 42), (cx - 26, cy + 20), (cx - 34, cy - 22)],
            outline=accent1,
            width=2,
        )
        draw.polygon([(cx, cy - 22), (cx + 18, cy), (cx, cy + 22), (cx - 18, cy)], outline=accent2, width=1)
        draw.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=accent1)
    elif motif == "colony":
        import math

        for rad, col in ((34, accent2), (18, accent1)):
            pts = [
                (cx + rad * math.cos(math.radians(60 * k + 30)), cy + rad * math.sin(math.radians(60 * k + 30)))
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
            draw.rectangle((cx - 38, cy + off, cx + 38, cy + off + 14), outline=col, width=2 if i < 2 else 1)
        draw.line([(cx, cy - 36), (cx, cy + 38)], fill=accent1, width=1)
    elif motif == "tetra":
        draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=dim, width=1)
        draw.polygon([(cx, cy - 38), (cx + 33, cy + 19), (cx - 33, cy + 19)], outline=accent2, width=2)
        draw.polygon([(cx, cy + 38), (cx + 33, cy - 19), (cx - 33, cy - 19)], outline=accent1, width=1)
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
            draw.rectangle((cx + bx - 3, cy - bh // 2, cx + bx + 3, cy + bh // 2), fill=col)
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


def _verified_anchor_count(work: dict, resources: PaperResources, source_repo: str) -> int:
    count = 1  # canonical work page
    if work.get("doi"):
        count += 1
    if source_repo or work.get("publishing", {}).get("identifiers", {}).get("github"):
        count += 1
    if resources.primary_pdf_url or resources.pdfs or resources.release_pdfs:
        count += 1
    if resources.full_text:
        count += 1
    if "arxiv" in str(work.get("doi") or "").lower() or "arxiv.org" in str(work.get("url") or "").lower():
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
) -> tuple[bytes, dict[str, Any]]:
    """Render one deterministic 320x168 WebP cover card (supersampled from 480x252)."""
    W, H = 480, 252
    style = DOMAIN_STYLE.get(work.get("domain_name", ""), DOMAIN_STYLE["Other"])
    accent1, accent2 = style["rgb1"], style["rgb2"]

    img = Image.new("RGB", (W, H), (12, 11, 10))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 4, H), fill=accent1)
    draw.line([(12, 10), (W - 12, 10)], fill=(54, 49, 43), width=1)
    draw.line([(12, 13), (W - 12, 13)], fill=(34, 31, 28), width=1)
    draw.line([(12, H - 12), (W - 12, H - 12)], fill=(54, 49, 43), width=1)

    fig_im, source_kind, source_ref = select_cover_figure(
        work,
        repo_root,
        resources=resources,
        software_figures=software_figures,
    )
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
        zx0, zy0, zx1, zy1 = 266, 20, W - 14, H - 20
        zw, zh = zx1 - zx0, zy1 - zy0
        pad = 4
        src = fig_im.copy()
        src.thumbnail((zw - 2 * pad, zh - 22 - 2 * pad), Image.Resampling.LANCZOS)
        mw, mh = src.width + 2 * pad, src.height + 2 * pad
        mx0 = zx0 + (zw - mw) // 2
        my0 = zy0 + (zh - 18 - mh) // 2
        mx1, my1 = mx0 + mw, my0 + mh
        bg_fill = (246, 244, 238) if _is_light_image(src) else (18, 17, 15)
        draw.rectangle((mx0, my0, mx1, my1), fill=bg_fill, outline=(72, 67, 60), width=1)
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
        rx0, ry0, rx1, ry1 = 300, 20, W - 14, H - 20
        draw.rectangle((rx0, ry0, rx1, ry1), fill=(18, 16, 15), outline=(56, 51, 45), width=1)
        draw.rectangle((rx0, ry0, rx1, ry0 + 3), fill=accent1)
        cx, cy = (rx0 + rx1) // 2, ry0 + 64
        _draw_domain_motif_pil(draw, style["motif"], cx, cy, accent1, accent2)

        if series_summary is not None:
            ep_count = int(series_summary["count"])
            tr_count = int(series_summary["transcript_count"])
            stats_rows = [
                f"{ep_count} ARCHIVED {'EPISODE' if ep_count == 1 else 'EPISODES'}",
                f"{tr_count} {'TRANSCRIPT' if tr_count == 1 else 'TRANSCRIPTS'}",
                f"{series_summary['span_start'][:4]}–{series_summary['span_end'][:4]}",
            ]
        else:
            n_m = len(enrichment.get("methods", []))
            n_f = len(enrichment.get("findings", []))
            n_rel = len(work.get("related", []))
            anchors = _verified_anchor_count(work, resources, source_repo_url)
            if n_m or n_f:
                stats_rows = [
                    f"METHODS {n_m} · FINDINGS {n_f}",
                    f"ANCHORS {anchors} · RELATED {n_rel}",
                    "FULL TEXT" if work.get("has_full_text") else "METADATA CURATED",
                ]
            else:
                abs_words = len(abstract_display_text(enrichment.get("abstract", "")).split())
                row1 = f"ABSTRACT {abs_words}W" if abs_words else str(work.get("type", "WORK")).upper()
                stats_rows = [
                    row1,
                    f"ANCHORS {anchors} · RELATED {n_rel}",
                    work.get("license") or ("OPEN TEXT" if work.get("has_full_text") else "CATALOG ENTRY"),
                ]
        sy = ry0 + 128
        for row_txt in stats_rows:
            clipped = _wrap_pil_lines(draw, str(row_txt)[:24], f_chip, rx1 - rx0 - 16, 1)[0]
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


def _clip_chars(text: str, limit: int) -> str:
    clean = " ".join(str(text or "").split()).strip()
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:.–—-")
    if not cut:
        cut = clean[: limit - 1]
    return cut + "…"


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
    raw_parts = re.split(r"(?<![A-Z]\.)(?<!\b[A-Z]\.[A-Z]\.)(?<=[.!?])\s+(?![A-Z]\.)", clean)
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
        ("VENUE & YEAR", [_clip_chars(f"{work.get('venue') or 'Archive'} ({work['year']})", 34)]),
    ]
    if work.get("doi"):
        col1_rows.append(("IDENTIFIER", [_clip_chars(work["doi"], 34)]))
    elif source_repo_url:
        col1_rows.append(("REPOSITORY", [_clip_chars(source_repo_url.removeprefix("https://github.com/"), 34)]))
    else:
        col1_rows.append(("KEY", [_clip_chars(key, 34)]))

    # Column 2: Methods / Architecture / Series Scope
    col2_head = "02 / METHODS & DESIGN"
    col2_cards: list[list[str]] = []
    if methods:
        for item in methods[:3]:
            name_only = item.split(" — ", 1)[0].strip()
            col2_cards.append(_wrap_svg_lines(name_only, 33, 2))
    elif series_summary is not None:
        col2_head = "02 / SERIES ARCHIVE"
        col2_cards = [
            [f"{series_summary['count']} cataloged episodes"],
            [f"Span: {series_summary['span_start']} to {series_summary['span_end']}"],
            [f"{series_summary['transcript_count']} bundled transcript files"],
        ]
    else:
        col2_head = "02 / ARCHIVE SCOPE"
        col2_cards = [
            [_clip_chars(f"{work.get('type', 'Work')} in {work.get('domain_name', 'Catalog')}", 33)],
            [
                "Source text extracted locally"
                if resources.full_text
                else ("Remote PDF archive linked" if resources.remote_primary_pdf else "Metadata catalog projection")
            ],
            [
                _clip_chars(f"Software: {work['_catalog_software'][0][0]}", 33)
                if work.get("_catalog_software")
                else _clip_chars(f"Related works mapped: {len(related)}", 33)
            ],
        ]

    # Column 3: Key Findings / Outputs / Abstract Summary
    col3_head = "03 / KEY FINDINGS & OUTPUTS"
    col3_cards: list[list[str]] = []
    if findings:
        for item in findings[:3]:
            col3_cards.append(_wrap_svg_lines(item, 31, 2))
    elif concepts:
        col3_head = "03 / KEY CONCEPTS"
        for item in concepts[:3]:
            col3_cards.append(_wrap_svg_lines(item, 31, 2))
    elif abstract:
        col3_head = "03 / SUMMARY POINTS"
        for sentence in _split_sentences(abstract, 3):
            col3_cards.append(_wrap_svg_lines(sentence, 31, 2))
    else:
        col3_head = "03 / SOURCE STATUS"
        col3_cards = [
            ["No in-repo abstract or full text"],
            ["Consult primary DOI / venue source"],
        ]

    # Bottom verified ecosystem strip
    has_pdf = bool(resources.primary_pdf_url or resources.pdfs or resources.release_pdfs)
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

    parts = [
        f'<svg class="graphical-abstract-svg {style["css"]}" viewBox="0 0 920 330" role="img" aria-labelledby="{title_id} {desc_id}">',
        f'<title id="{title_id}">Graphical abstract: {h(work["title"])}</title>',
        f'<desc id="{desc_id}">{h(summary_desc)}</desc>',
        '<rect x="1" y="1" width="918" height="328" class="gb"/>',
        '<rect x="1" y="1" width="5" height="328" class="gab"/>',
        _domain_svg_icon(style["motif"]),
        f'<text x="58" y="29" class="ge">{h(str(work.get("domain_name") or "RESEARCH").upper())} · {h(str(work.get("type") or "WORK").upper())} · {h(work.get("year", ""))} · #{h(work.get("num", "-"))}</text>',
        '<rect x="704" y="15" width="198" height="22" class="gbb"/>',
        f'<text x="803" y="30" class="gbt">{h(prov_badge)}</text>',
        f'<text x="58" y="51" class="gt">{h(_clip_chars(work["title"], 78))}</text>',
        '<line x1="18" y1="64" x2="902" y2="64" class="gr"/>',
        '<rect x="18" y="76" width="268" height="196" class="gpn"/>',
        '<text x="30" y="95" class="gch">01 / CONTEXT &amp; FRAMING</text>',
        '<path d="M290 174 L308 174 M302 169 L308 174 L302 179" class="gar"/>',
        '<rect x="314" y="76" width="286" height="196" class="gpn"/>',
        f'<text x="326" y="95" class="gch">{col2_head}</text>',
        '<path d="M604 174 L622 174 M616 169 L622 174 L616 179" class="gar"/>',
        '<rect x="628" y="76" width="274" height="196" class="gpn"/>',
        f'<text x="640" y="95" class="gch">{col3_head}</text>',
        '<g class="gc">',
    ]

    cy = 114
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
        ky = 242
        for kw in keywords[:3]:
            label = _clip_chars(kw, 15)
            w_chip = max(44, len(label) * 6 + 14)
            if kx + w_chip > 276:
                break
            parts.append(f'<rect x="{kx}" y="{ky}" width="{w_chip}" height="18"/>')
            parts.append(f'<text x="{kx + w_chip // 2}" y="{ky + 12}">{h(label)}</text>')
            kx += w_chip + 6
        parts.append("</g>")

    parts.append('<g class="gd">')
    for x0, width, cards_list in ((326, 262, col2_cards), (640, 250, col3_cards)):
        ry = 108
        for card_lines in cards_list[:3]:
            card_h = 46 if len(card_lines) > 1 else 38
            parts.append(f'<rect x="{x0}" y="{ry}" width="{width}" height="{card_h}"/>')
            ty = ry + 16 if len(card_lines) > 1 else ry + 23
            for line in card_lines[:2]:
                parts.append(f'<text x="{x0 + 10}" y="{ty}">{h(line)}</text>')
                ty += 15
            ry += card_h + 7
    parts.append("</g>")

    parts.append('<line x1="18" y1="283" x2="902" y2="283" class="gr"/>')
    parts.append('<g class="gp">')
    px = 18
    for label, active in pills:
        pw = max(56, len(label) * 7 + 18)
        if px + pw > 904:
            break
        st = "on" if active else "off"
        parts.append(f'<rect x="{px}" y="293" width="{pw}" height="22" class="{st}"/>')
        parts.append(f'<text x="{px + pw // 2}" y="308" class="{st}">{h(label)}</text>')
        px += pw + 8
    parts.append("</g>")

    parts.append("</svg>")
    return "".join(parts), summary_desc
