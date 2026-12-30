"""Deterministic cover thumbnails, graphical abstracts, and browser visual QA."""

from __future__ import annotations

import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
_DOCXOLOGY_TOOLS = Path(__file__).resolve().parents[1] / "tools"
if str(_DOCXOLOGY_TOOLS) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_TOOLS))

import docxology_tools  # noqa: E402,F401
import docxology_tools.work_visuals as work_visuals  # noqa: E402
from docxology_tools.paper_artifacts import PaperResources  # noqa: E402
from docxology_tools.paper_gallery import software_gallery_html  # noqa: E402
from docxology_tools.site_nav import canonical_work_key  # noqa: E402
from docxology_tools.work_visuals import (  # noqa: E402
    COVER_HEIGHT,
    COVER_WIDTH,
    _image_metrics,
    _looks_like_qr_or_badge,
    _looks_like_title_page_plate,
    _split_sentences,
    _trim_figure_margin,
    cover_alt_text,
    load_work_covers_manifest,
    natural_image_sort_key,
    render_graphical_abstract_svg,
    render_work_cover_webp,
    render_work_og_jpeg,
    select_cover_figure,
)
import build_work_covers as bwc  # noqa: E402
from rendered_site_fixture import REPO_ROOT  # noqa: E402


def test_natural_image_sort_orders_pages_numerically():
    names = [Path("page10_img1.png"), Path("page2_img1.png"), Path("page1_img2.png")]
    assert [p.name for p in sorted(names, key=natural_image_sort_key)] == [
        "page1_img2.png",
        "page2_img1.png",
        "page10_img1.png",
    ]


def test_split_sentences_keeps_single_letter_initials_intact():
    text = "Accompanies a manuscript in preparation by S. L. Macrine. The README explains each file."
    assert _split_sentences(text, 3) == [
        "Accompanies a manuscript in preparation by S. L. Macrine.",
        "The README explains each file.",
    ]


def test_qr_badge_filter_separates_monochrome_qr_from_colorful_chart():
    qr = Image.new("RGB", (300, 300), (255, 255, 255))
    for y in range(40, 260, 20):
        for x in range(40, 260, 20):
            if (x + y) % 40 == 0:
                for dy in range(12):
                    for dx in range(12):
                        qr.putpixel((x + dx, y + dy), (0, 0, 0))
    buf = io.BytesIO()
    qr.save(buf, "PNG")
    assert _looks_like_qr_or_badge(qr, len(buf.getvalue())) is True

    chart = Image.new("RGB", (480, 320), (240, 244, 248))
    for y in range(60, 260):
        for x in range(80, 400):
            chart.putpixel((x, y), (40 + (x % 140), 120, 200))
    cbuf = io.BytesIO()
    chart.save(cbuf, "PNG")
    assert _looks_like_qr_or_badge(chart, len(cbuf.getvalue())) is False


def test_select_cover_figure_skips_small_badges_and_symlinks(tmp_path):
    paper = tmp_path / "papers" / "2026_Example"
    images = paper / "images"
    images.mkdir(parents=True)
    # Small 6 KB badge on page 1 must be ignored in favor of substantial page 2 figure.
    badge = images / "page1_img1.png"
    Image.new("RGB", (500, 175), (250, 250, 250)).save(badge, "PNG")
    diagram = images / "page2_img1.png"
    img = Image.new("RGB", (600, 400), (245, 245, 248))
    for y in range(60, 340):
        for x in range(80, 520):
            img.putpixel((x, y), ((x * 37 + y * 13) % 240, (x * 19 + y * 53) % 240, (x * 7 + y * 29) % 240))
    img.save(diagram, "PNG")
    soft_target = tmp_path / "assets" / "software-projects" / "demo.png"
    soft_target.parent.mkdir(parents=True)
    img.save(soft_target, "PNG")

    visible = frozenset(
        p.relative_to(tmp_path).as_posix()
        for p in images.rglob("*")
        if p.is_file()
    )
    res = PaperResources.load(tmp_path, "papers/2026_Example/", visible)
    # Without software figure, page2 figure wins over page1 badge.
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"}, tmp_path, resources=res, software_figures=[]
    )
    assert fig is not None
    assert kind == "PAPER FIGURE"
    assert ref == "papers/2026_Example/images/page2_img1.png"

    # Symlinked software asset is safely ignored; clean software asset wins.
    escape_link = tmp_path / "assets" / "software-projects" / "escape.png"
    escape_link.symlink_to(diagram)
    fig2, kind2, ref2 = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=res,
        software_figures=[
            {"path": "assets/software-projects/escape.png"},
            {"path": "assets/software-projects/demo.png"},
        ],
    )
    assert fig2 is not None
    assert kind2 == "SOFTWARE FIGURE"
    assert ref2 == "assets/software-projects/demo.png"


def test_cover_webp_and_graphical_abstract_are_deterministic_and_accessible(tmp_path):
    res = PaperResources.load(tmp_path, "", frozenset())
    work = {
        "num": 240,
        "citation_key": "Friedman2026Example240",
        "title": "Exact Geometry of Complete-Intersection Threefolds",
        "domain_name": "Computational",
        "type": "Paper",
        "year": 2026,
        "venue": "Zenodo",
        "doi": "10.5281/zenodo.24352379",
        "url": "https://doi.org/10.5281/zenodo.24352379",
        "authors": ["Daniel Ari Friedman"],
        "related": [{"citation_key": "R1", "title": "Related 1"}],
    }
    enrichment = {
        "abstract": "First sentence here. Second sentence by S. L. Author.",
        "methods": ["Finite-difference fixed divisor audit — exact check"],
        "findings": ["Refines signatures from 50 to 51."],
        "keywords": ["Calabi-Yau", "Python", "geometry"],
    }
    b1, meta1 = render_work_cover_webp(work, enrichment, tmp_path, resources=res)
    b2, meta2 = render_work_cover_webp(work, enrichment, tmp_path, resources=res)
    assert b1 == b2
    assert meta1 == meta2
    assert meta1["width"] == COVER_WIDTH == 384
    assert meta1["height"] == COVER_HEIGHT == 202
    with Image.open(io.BytesIO(b1)) as rendered:
        assert rendered.size == (384, 202)
    svg, summary = render_graphical_abstract_svg(work, enrichment, resources=res)
    assert '<svg class="graphical-abstract-svg ga-dom-com"' in svg
    assert 'role="img"' in svg
    assert "<title id=" in svg
    assert "<desc id=" in svg
    assert "<script" not in svg.lower()
    assert "style=" not in svg.lower()
    assert "10.5281/zenodo.24352379" in svg
    assert "Finite-difference fixed divisor audit" in svg
    assert "RELATED (1)</text>" in svg
    assert "Visual summary" in summary


def test_software_gallery_html_emits_figure_and_spdx_links():
    html_out = software_gallery_html(
        [
            {
                "path": "assets/software-projects/py-cipro-graphical-abstract.webp",
                "source": "https://github.com/docxology/py-CIPro/blob/abc/fig.png",
                "alt": "Matched CICY3 records.",
                "caption": "Graphical abstract.",
                "license": "GPL-3.0-only",
                "license_source": "https://github.com/docxology/py-CIPro/blob/abc/LICENSE",
                "license_path": "assets/software-projects/licenses/py-cipro.txt",
                "attribution": "Copyright Daniel Ari Friedman",
                "width": 1440,
                "height": 958,
            }
        ],
        prefix="../",
    )
    assert 'src="../assets/software-projects/py-cipro-graphical-abstract.webp"' in html_out
    assert 'href="../assets/software-projects/licenses/py-cipro.txt">GPL-3.0-only copy</a>' in html_out


def test_cover_inputs_ignore_guides_but_track_figure_inventory(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    images = tmp_path / "papers" / "2026_Example" / "images"
    images.mkdir(parents=True)
    initial = bwc._source_fingerprint(tmp_path)
    for guide in ("README.md", "AGENTS.md"):
        (images / guide).write_text("# Preview files", encoding="utf-8")
    assert bwc._source_fingerprint(tmp_path) == initial
    Image.new("RGB", (80, 60), "red").save(images / "page1_img1.png")
    assert bwc._source_fingerprint(tmp_path) != initial


def test_repo_work_covers_manifest_and_pages_are_complete_and_clean():
    assert bwc.check_covers(REPO_ROOT) == []
    manifest = json.loads((REPO_ROOT / "data" / "work-covers-manifest.json").read_text("utf-8"))
    covers = manifest["covers"]
    works = json.loads((REPO_ROOT / "data" / "works.json").read_text("utf-8"))["works"]
    expected_keys = {canonical_work_key(w["citation_key"]) for w in works}
    assert set(covers) == expected_keys

    cover_dir = REPO_ROOT / "assets" / "work-covers"
    disk_files = {p.relative_to(REPO_ROOT).as_posix() for p in cover_dir.glob("*.webp")}
    assert {entry["path"] for entry in covers.values()} == disk_files

    for key, entry in covers.items():
        path = REPO_ROOT / entry["path"]
        data = path.read_bytes()
        assert len(data) == entry["bytes"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"]
        assert entry["width"] == 384 and entry["height"] == 202
        if "og_path" in entry:
            assert entry["og_path"] == f"assets/work-og/{key}.jpg"
            assert entry["og_width"] == 1200 and entry["og_height"] == 630
            og_data = (REPO_ROOT / entry["og_path"]).read_bytes()
            assert len(og_data) == entry["og_bytes"]
            assert hashlib.sha256(og_data).hexdigest() == entry["og_sha256"]
            with Image.open(io.BytesIO(og_data)) as og:
                assert og.format == "JPEG" and og.size == (1200, 630)

    sample_page = (REPO_ROOT / "works" / "Friedman2026PyCIProExactGeometry240.html").read_text("utf-8")
    assert 'class="work-cover-figure"' in sample_page
    assert 'class="graphical-abstract-svg' in sample_page
    assert "assets/work-covers/Friedman2026PyCIProExactGeometry240.webp" in sample_page
    assert "assets/software-projects/py-cipro-graphical-abstract.webp" in sample_page


def test_trim_figure_margin_crops_uniform_whitespace():
    padded = Image.new("RGB", (400, 300), (255, 255, 255))
    for y in range(70, 230):
        for x in range(80, 320):
            padded.putpixel((x, y), (30, 90, 160))
    trimmed = _trim_figure_margin(padded)
    assert trimmed.width < padded.width and trimmed.height < padded.height
    assert trimmed.width >= 240 and trimmed.height >= 160


def _diagram_image(width: int = 600, height: int = 400) -> Image.Image:
    img = Image.new("RGB", (width, height), (245, 245, 248))
    for y in range(60, height - 60):
        for x in range(80, width - 80):
            img.putpixel(
                (x, y),
                (
                    (x * 37 + y * 13) % 240,
                    (x * 19 + y * 53) % 240,
                    (x * 7 + y * 29) % 240,
                ),
            )
    return img


def _qr_image() -> Image.Image:
    qr = Image.new("RGB", (300, 300), (255, 255, 255))
    for y in range(40, 260, 20):
        for x in range(40, 260, 20):
            if (x + y) % 40 == 0:
                for dy in range(12):
                    for dx in range(12):
                        qr.putpixel((x + dx, y + dy), (0, 0, 0))
    return qr


def _light_software_diagram() -> Image.Image:
    img = Image.new("RGB", (1080, 982), (252, 252, 252))
    draw = ImageDraw.Draw(img)
    draw.rectangle((60, 60, 1020, 920), outline=(100, 100, 100), width=3)
    for y in range(90, 930, 6):
        draw.line((90, y, 990, y), fill=(130, 130, 130), width=2)
    return img


class _FakePixmap:
    def __init__(self, width: int = 240, height: int = 300):
        self.width = width
        self.height = height
        self.samples = bytes(width * height * 3)


class _FakePoint:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


class _FakeRect:
    def __init__(self, x0: float, y0: float, x1: float, y1: float):
        self.x0 = x0
        self.y0 = y0
        self.x1 = x1
        self.y1 = y1
        self.width = x1 - x0
        self.height = y1 - y0


class _FakePage:
    def __init__(self, *, images=(), drawings=(), text: str = ""):
        self._images = list(images)
        self._drawings = list(drawings)
        self._text = text
        self.rect = _FakeRect(0, 0, 600, 800)

    def get_images(self, full: bool = True):
        return list(self._images)

    def get_text(self) -> str:
        return self._text

    def get_drawings(self):
        return list(self._drawings)

    def get_pixmap(self, dpi: int = 72, alpha: bool = False, clip=None):
        return _FakePixmap()


class _FakeDoc:
    def __init__(self, pages, images=None):
        self.pages = list(pages)
        self.images = dict(images or {})

    @property
    def page_count(self) -> int:
        return len(self.pages)

    def __getitem__(self, key):
        return self.pages[key]

    def extract_image(self, xref: int):
        return self.images[xref]

    def close(self) -> None:
        pass


class _FakePyMuPDF:
    def __init__(self, doc):
        self.doc = doc

    @staticmethod
    def Rect(x0: float, y0: float, x1: float, y1: float):
        return _FakeRect(x0, y0, x1, y1)

    def open(self, path):
        return self.doc


def _pdf_resources(tmp_path: Path) -> PaperResources:
    pdf = tmp_path / "papers" / "2026_Example" / "paper.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.write_bytes(b"%PDF-1.7\n")
    return PaperResources(repo_root=tmp_path, pdfs=(pdf,), primary_pdf=pdf)


def _embedded_image(image: Image.Image) -> dict:
    buf = io.BytesIO()
    image.save(buf, "PNG")
    return {"width": image.width, "height": image.height, "image": buf.getvalue()}


def _vector_drawings():
    drawings = []
    for index in range(30):
        x0, y0 = 100 + index, 280 + index
        drawings.append(
            {
                "rect": _FakeRect(x0, y0, x0 + 100, y0 + 60),
                "items": [("l", _FakePoint(x0, y0), _FakePoint(x0 + 100, y0 + 60))],
            }
        )
    return drawings


def test_cover_alt_text_is_provenance_aware_and_bounded():
    work = {"title": "A Very Long Title " * 20}
    cover = {
        "source_kind": "MANUSCRIPT FIGURE",
        "source_ref": "papers/2026_Example/paper.pdf#page=23",
    }
    alt = cover_alt_text(work, cover)
    assert len(alt) <= 180
    assert "manuscript figure" in alt
    assert "papers/2026_Example/paper.pdf#page=23" in alt

    summary = cover_alt_text(work, {"source_kind": "STRUCTURAL SUMMARY", "source_ref": ""})
    assert "structural summary" in summary
    assert len(summary) <= 180


def test_render_work_og_jpeg_is_deterministic_and_1200x630(tmp_path):
    res = PaperResources(repo_root=tmp_path)
    work = {
        "num": 240,
        "citation_key": "Friedman2026Example240",
        "title": "Exact Geometry of Complete-Intersection Threefolds",
        "domain_name": "Computational",
        "type": "Paper",
        "year": 2026,
        "venue": "Zenodo",
        "authors": ["Daniel Ari Friedman"],
        "related": [{"citation_key": "R1", "title": "Related 1"}],
    }
    enrichment = {
        "abstract": "First sentence here. Second sentence by S. L. Author.",
        "methods": ["Finite-difference fixed divisor audit — exact check"],
        "findings": ["Refines signatures from 50 to 51."],
    }
    first, first_meta = render_work_og_jpeg(work, enrichment, tmp_path, resources=res)
    second, second_meta = render_work_og_jpeg(work, enrichment, tmp_path, resources=res)
    assert first == second
    assert first_meta == second_meta
    assert first_meta["og_path"] == "assets/work-og/Friedman2026Example240.jpg"
    assert first_meta["og_width"] == 1200
    assert first_meta["og_height"] == 630
    assert first_meta["og_bytes"] == len(first)
    assert first_meta["og_sha256"] == hashlib.sha256(first).hexdigest()
    assert first.startswith(b"\xff\xd8")
    with Image.open(io.BytesIO(first)) as rendered:
        assert rendered.format == "JPEG"
        assert rendered.size == (1200, 630)


def test_cover_manifest_loads_legacy_and_social_entries(tmp_path):
    manifest = tmp_path / "data" / "work-covers-manifest.json"
    manifest.parent.mkdir(parents=True)
    legacy = {
        "schema_version": "WorkCovers.v1",
        "covers": {
            "OldWork": {
                "path": "assets/work-covers/OldWork.webp",
                "width": 384,
                "height": 202,
                "bytes": 1,
                "sha256": "0" * 64,
                "source_kind": "PAPER FIGURE",
                "source_ref": "papers/2020_Old/images/page2_img1.png",
            }
        },
    }
    manifest.write_text(json.dumps(legacy), encoding="utf-8")
    assert load_work_covers_manifest(tmp_path) == legacy["covers"]

    social = {
        "covers": {
            "NewWork": {
                **legacy["covers"]["OldWork"],
                "og_path": "assets/work-og/NewWork.jpg",
                "og_width": 1200,
                "og_height": 630,
                "og_bytes": 2,
                "og_sha256": "1" * 64,
            }
        }
    }
    manifest.write_text(json.dumps(social), encoding="utf-8")
    assert load_work_covers_manifest(tmp_path) == social["covers"]


def test_title_page_plate_is_recognized_and_rich_art_is_not():
    plate = Image.new("RGB", (600, 800), (252, 252, 250))
    draw = ImageDraw.Draw(plate)
    draw.rectangle((80, 60, 520, 90), fill=(60, 60, 60))
    for y in range(140, 700, 80):
        draw.line((100, y, 500, y), fill=(150, 150, 150), width=2)
    assert _looks_like_title_page_plate(_image_metrics(plate), *plate.size) is True
    assert _looks_like_title_page_plate(_image_metrics(_diagram_image()), 600, 400) is False


def test_pdf_deep_scan_finds_embedded_figure_beyond_shallow_pages(tmp_path, monkeypatch):
    image = _embedded_image(_diagram_image())
    pages = [_FakePage() for _ in range(40)]
    pages[29] = _FakePage(images=[(11,)])
    monkeypatch.setattr(
        work_visuals, "_pymupdf", _FakePyMuPDF(_FakeDoc(pages, {11: image}))
    )
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=_pdf_resources(tmp_path),
        software_figures=[],
    )
    assert fig is not None
    assert kind == "MANUSCRIPT FIGURE"
    assert ref == "papers/2026_Example/paper.pdf#page=30"


def test_pdf_deep_scan_rejects_qr_and_keeps_document_plate(tmp_path, monkeypatch):
    qr_buf = io.BytesIO()
    _qr_image().save(qr_buf, "PNG")
    image = {"width": 300, "height": 300, "image": qr_buf.getvalue()}
    pages = [_FakePage() for _ in range(40)]
    pages[29] = _FakePage(images=[(11,)])
    monkeypatch.setattr(
        work_visuals, "_pymupdf", _FakePyMuPDF(_FakeDoc(pages, {11: image}))
    )
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=_pdf_resources(tmp_path),
        software_figures=[],
    )
    assert fig is not None
    assert kind == "DOCUMENT PLATE"
    assert ref == "papers/2026_Example/paper.pdf#page=1"


def test_pdf_deep_scan_finds_vector_cluster_beyond_shallow_pages(tmp_path, monkeypatch):
    pages = [_FakePage() for _ in range(60)]
    pages[50] = _FakePage(drawings=_vector_drawings())
    monkeypatch.setattr(
        work_visuals, "_pymupdf", _FakePyMuPDF(_FakeDoc(pages))
    )
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=_pdf_resources(tmp_path),
        software_figures=[],
    )
    assert fig is not None
    assert kind == "MANUSCRIPT FIGURE"
    assert ref == "papers/2026_Example/paper.pdf#page=51"


def test_software_or_art_figure_is_used_for_a_structural_summary(tmp_path):
    target = tmp_path / "assets" / "software-projects" / "art-diagram.bmp"
    target.parent.mkdir(parents=True)
    buf = io.BytesIO()
    _light_software_diagram().save(buf, "BMP")
    target.write_bytes(buf.getvalue())
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=PaperResources(repo_root=tmp_path),
        software_figures=[{"path": "assets/software-projects/art-diagram.bmp"}],
    )
    assert fig is not None
    assert kind == "SOFTWARE FIGURE"
    assert ref == "assets/software-projects/art-diagram.bmp"


def test_software_qr_badge_is_rejected_for_a_structural_summary(tmp_path):
    target = tmp_path / "assets" / "software-projects" / "badge.bmp"
    target.parent.mkdir(parents=True)
    buf = io.BytesIO()
    _qr_image().save(buf, "BMP")
    target.write_bytes(buf.getvalue())
    fig, kind, ref = select_cover_figure(
        {"citation_key": "Friedman2026Demo001"},
        tmp_path,
        resources=PaperResources(repo_root=tmp_path),
        software_figures=[{"path": "assets/software-projects/badge.bmp"}],
    )
    assert fig is None
    assert kind == "STRUCTURAL SUMMARY"
    assert ref == ""
