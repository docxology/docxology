"""Bounded posting-media bundles for archived paper folders."""

from __future__ import annotations

import hashlib
import json
import random
import shutil
import sys
from pathlib import Path

import pytest
from PIL import Image

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
_DOCXOLOGY_ORCHESTRATORS = Path(__file__).resolve().parents[1] / "orchestrators"
for _path in (_DOCXOLOGY_SRC, _DOCXOLOGY_ORCHESTRATORS):
    if str(_path) not in sys.path:
        sys.path.append(str(_path))

import docxology_tools  # noqa: E402,F401
from docxology_tools.paper_media import (  # noqa: E402
    COVER_MAX_WIDTH,
    HIGHLIGHT_LIMIT,
    HIGHLIGHT_MAX_EDGE,
    MEDIA_MAX_BYTES,
    PAPER_MEDIA_SCHEMA_VERSION,
    _source_page,
    build_paper_media,
    check_paper_media,
)
import build_paper_media as builder  # noqa: E402


def _noise_png(path: Path, size: tuple[int, int] = (320, 240), seed: int = 0) -> None:
    width, height = size
    payload = random.Random(seed).randbytes(width * height * 3)
    Image.frombytes("RGB", size, payload).save(path, format="PNG")


def _solid_png(path: Path, size: tuple[int, int] = (200, 200)) -> None:
    Image.new("RGB", size, (250, 250, 250)).save(path, format="PNG")


def _pdf(path: Path, pages: int = 1) -> None:
    pymupdf = pytest.importorskip("pymupdf")
    document = pymupdf.open()

    try:
        for index in range(pages):
            page = document.new_page(width=612, height=792)
            page.insert_text((72, 72), f"Test paper page {index + 1}")
        path.write_bytes(document.tobytes())
    finally:
        document.close()


def _paper_repo(
    tmp_path: Path,
    *,
    name: str = "2020_TestPaper",
    pages: int | None = 1,
    citation_key: str = "Friedman2020TestPaper001",
    title: str = "Test Paper",
) -> tuple[Path, Path]:
    folder = tmp_path / "papers" / name
    (folder / "images").mkdir(parents=True)
    (folder / "metadata.json").write_text(
        json.dumps({"citation_key": citation_key, "title": title}),
        encoding="utf-8",
    )
    if pages is not None:
        _pdf(folder / f"{name}.pdf", pages=pages)
    return tmp_path, folder


def _manifest_path(folder: Path) -> Path:
    return folder / "social" / "images" / "manifest.json"


def _assert_manifest_image(root: Path, entry: dict) -> None:
    path = root / entry["path"]
    assert path.is_file()
    payload = path.read_bytes()
    assert len(payload) == entry["bytes"]
    assert hashlib.sha256(payload).hexdigest() == entry["sha256"]
    assert len(payload) <= MEDIA_MAX_BYTES
    with Image.open(path) as image:
        assert image.format == "WEBP"
        assert image.size == (entry["width"], entry["height"])


def test_builds_cover_and_caps_highlights_at_four(tmp_path):
    root, folder = _paper_repo(tmp_path)
    images = folder / "images"
    for index in range(1, 7):
        _noise_png(images / f"page{index}_fig1.png", seed=index)
    _noise_png(images / "figure7.png", seed=7)
    # Byte-for-byte duplicates must be skipped, including one that sorts
    # immediately after the original and is therefore examined before the cap.
    shutil.copyfile(images / "page1_fig1.png", images / "page1_fig1_copy.png")
    shutil.copyfile(images / "page1_fig1.png", images / "page9_fig1.png")
    _noise_png(images / "tiny.png", size=(100, 100), seed=99)
    _solid_png(images / "solid.png")
    (images / "README.md").write_text("# Images\n", encoding="utf-8")

    manifests, written = build_paper_media(root)

    assert written > 0
    assert len(manifests) == 1
    manifest = manifests[0]
    assert manifest["schema_version"] == PAPER_MEDIA_SCHEMA_VERSION
    assert manifest["folder"] == "papers/2020_TestPaper/"
    assert manifest["citation_key"] == "Friedman2020TestPaper001"
    assert manifest["pdf"] == "papers/2020_TestPaper/2020_TestPaper.pdf"
    assert json.loads(_manifest_path(folder).read_text(encoding="utf-8")) == manifest

    cover = manifest["images"][0]
    assert cover["kind"] == "cover"
    assert cover["path"] == "papers/2020_TestPaper/images/cover.webp"
    assert cover["source"] == "papers/2020_TestPaper/2020_TestPaper.pdf#page=1"
    assert cover["source_page"] == 1
    assert cover["alt"] == "Cover page of Test Paper"
    assert cover["caption"] == "Cover page"
    assert cover["width"] <= COVER_MAX_WIDTH

    highlights = [entry for entry in manifest["images"] if entry["kind"] == "highlight"]
    assert len(highlights) == HIGHLIGHT_LIMIT
    assert not (images / f"highlight-{HIGHLIGHT_LIMIT + 1}.webp").exists()
    sources = {entry["source"] for entry in highlights}
    assert "papers/2020_TestPaper/images/page1_fig1_copy.png" not in sources
    assert "papers/2020_TestPaper/images/page9_fig1.png" not in sources
    assert "papers/2020_TestPaper/images/tiny.png" not in sources
    assert "papers/2020_TestPaper/images/solid.png" not in sources
    for entry in manifest["images"]:
        _assert_manifest_image(root, entry)

    with Image.open(root / cover["path"]) as image:
        assert image.width <= COVER_MAX_WIDTH
        assert abs(image.width / image.height - 612 / 792) < 0.02

    assert check_paper_media(root) == []


def test_rebuild_is_byte_stable_and_force_rewrites(tmp_path):
    root, folder = _paper_repo(tmp_path)
    _noise_png(folder / "images" / "page1_img1.png", seed=1)
    build_paper_media(root)
    manifest_path = _manifest_path(folder)
    before = manifest_path.read_bytes()

    manifests, written = build_paper_media(root)
    assert written == 0
    assert manifest_path.read_bytes() == before
    assert check_paper_media(root) == []

    _, forced = build_paper_media(root, force=True)
    assert forced > 0
    assert manifest_path.read_bytes() == before
    assert manifests[0]["generated_at"] == json.loads(before)["generated_at"]


def test_lone_highlight_triggers_page_screenshots(tmp_path):
    root, folder = _paper_repo(tmp_path, pages=3)
    _noise_png(folder / "images" / "page1_img1.png", seed=1)

    manifests, _ = build_paper_media(root)
    highlights = [
        entry for entry in manifests[0]["images"] if entry["kind"] == "highlight"
    ]

    assert len(highlights) == 3
    assert [entry["source_page"] for entry in highlights] == [1, 2, 3]
    screenshots = highlights[1:]
    assert [entry["alt"] for entry in screenshots] == [
        "Page 2 of Test Paper",
        "Page 3 of Test Paper",
    ]
    assert [entry["caption"] for entry in screenshots] == [
        "Page screenshot · page 2",
        "Page screenshot · page 3",
    ]
    for entry in screenshots:
        _assert_manifest_image(root, entry)
        assert max(entry["width"], entry["height"]) <= HIGHLIGHT_MAX_EDGE


def test_no_pdf_falls_back_to_work_cover_and_figure_thumbs(tmp_path):
    root = tmp_path
    folder = root / "papers" / "2020_Fallback"
    (folder / "images").mkdir(parents=True)
    (folder / "metadata.json").write_text(
        json.dumps(
            {
                "citation_key": "Friedman2020Fallback001",
                "title": "Fallback Paper",
            }
        ),
        encoding="utf-8",
    )
    cover_source = root / "assets" / "work-covers" / "Friedman2020Fallback001.webp"
    figure_source = root / "assets" / "work-figures" / "Friedman2020Fallback001-1.webp"
    cover_source.parent.mkdir(parents=True)
    figure_source.parent.mkdir(parents=True)
    Image.new("RGB", (384, 202), (30, 90, 160)).save(
        cover_source, format="WEBP", quality=80
    )
    Image.new("RGB", (300, 200), (200, 80, 40)).save(
        figure_source, format="WEBP", quality=80
    )
    (root / "data").mkdir()
    (root / "data" / "work-covers-manifest.json").write_text(
        json.dumps(
            {
                "schema_version": "WorkCovers.v1",
                "covers": {
                    "Friedman2020Fallback001": {
                        "path": "assets/work-covers/Friedman2020Fallback001.webp"
                    }
                },
            }
        ),
        encoding="utf-8",
    )
    (root / "data" / "work-figures-manifest.json").write_text(
        json.dumps(
            {
                "schema_version": "WorkFigures.v1",
                "works": {
                    "papers/2020_Fallback/": {
                        "citation_key": "Friedman2020Fallback001",
                        "thumbs": [
                            {
                                "path": "assets/work-figures/Friedman2020Fallback001-1.webp",
                                "source": "papers/2020_Fallback/images/cover.webp",
                            },
                            {
                                "path": "assets/work-figures/Friedman2020Fallback001-1.webp",
                                "source": "papers/2020_Fallback/images/page7_img1.png",
                            }
                        ],
                    }
                },
            }
        ),
        encoding="utf-8",
    )

    manifests, _ = build_paper_media(root)
    manifest = manifests[0]

    assert manifest["pdf"] is None
    assert manifest["citation_key"] == "Friedman2020Fallback001"
    assert [entry["kind"] for entry in manifest["images"]] == ["cover", "highlight"]
    cover, highlight = manifest["images"]
    assert cover["source"] == "assets/work-covers/Friedman2020Fallback001.webp"
    assert (root / cover["path"]).read_bytes() == cover_source.read_bytes()
    assert highlight["source"] == "assets/work-figures/Friedman2020Fallback001-1.webp"
    assert (root / highlight["path"]).read_bytes() == figure_source.read_bytes()
    assert highlight["source_page"] == 7
    assert highlight["alt"] == "Figure from Fallback Paper, page 7"
    assert highlight["caption"] == "Highlight figure · page 7"
    _assert_manifest_image(root, cover)
    _assert_manifest_image(root, highlight)
    assert check_paper_media(root) == []


def test_missing_fallback_keeps_empty_manifest(tmp_path):
    root = tmp_path
    folder = root / "papers" / "2020_Missing"
    (folder / "images").mkdir(parents=True)
    (folder / "metadata.json").write_text(
        json.dumps({"citation_key": "Friedman2020Missing001", "title": "Missing"}),
        encoding="utf-8",
    )

    manifests, written = build_paper_media(root)

    assert written == 1
    assert manifests[0]["pdf"] is None
    assert manifests[0]["images"] == []
    assert not (folder / "images" / "cover.webp").exists()
    assert (
        json.loads(_manifest_path(folder).read_text(encoding="utf-8"))["images"] == []
    )
    assert check_paper_media(root) == []


def test_folder_filter_and_preview_do_not_write(tmp_path):
    root = tmp_path
    _paper_repo(tmp_path, name="2020_First")
    _, second = _paper_repo(tmp_path, name="2020_Second")
    _noise_png(second / "images" / "page1_img1.png", seed=5)

    builder.main([], repo_root=root)
    assert not (second / "images" / "cover.webp").exists()
    assert not _manifest_path(second).exists()

    build_paper_media(root, ["papers/2020_Second/"])
    assert not _manifest_path(root / "papers" / "2020_First").exists()
    assert _manifest_path(second).is_file()


def test_check_detects_image_drift_and_exits_one(tmp_path):
    root, folder = _paper_repo(tmp_path)
    _noise_png(folder / "images" / "page1_img1.png", seed=1)
    build_paper_media(root)
    assert check_paper_media(root) == []

    cover = folder / "images" / "cover.webp"
    cover.write_bytes(cover.read_bytes() + b"drift")

    errors = check_paper_media(root)
    assert any("drift" in error.lower() for error in errors)
    with pytest.raises(SystemExit) as excinfo:
        builder.main(["--check"], repo_root=root)
    assert excinfo.value.code == 1


def test_figure_number_does_not_identify_a_manuscript_page():
    assert _source_page("Figure1_agent.png") is None
    assert _source_page("page_7_figure3.png") == 7
