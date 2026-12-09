"""Deterministic cover thumbnails, graphical abstracts, and browser visual QA."""

from __future__ import annotations

import hashlib
import io
import json
import sys
from pathlib import Path

from PIL import Image

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
_DOCXOLOGY_TOOLS = Path(__file__).resolve().parents[1] / "tools"
if str(_DOCXOLOGY_TOOLS) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_TOOLS))

import docxology_tools  # noqa: E402,F401
from docxology_tools.paper_artifacts import PaperResources  # noqa: E402
from docxology_tools.paper_gallery import software_gallery_html  # noqa: E402
from docxology_tools.site_nav import canonical_work_key  # noqa: E402
from docxology_tools.work_visuals import (  # noqa: E402
    COVER_HEIGHT,
    COVER_WIDTH,
    _looks_like_qr_or_badge,
    _split_sentences,
    _trim_figure_margin,
    natural_image_sort_key,
    render_graphical_abstract_svg,
    render_work_cover_webp,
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


def test_repo_work_covers_manifest_and_pages_are_complete_and_clean():
    bwc.check_covers(REPO_ROOT)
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
