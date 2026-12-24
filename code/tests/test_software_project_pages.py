"""Project routes, linked works, and pinned media provenance."""

from __future__ import annotations

import hashlib
import html
import json
from pathlib import Path
import re
import sys

from PIL import Image
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401

from build_software_project_pages import (  # noqa: E402
    MANIFEST_PATH,
    MEDIA_PATH,
    TEMPLATE_PATH,
    render_outputs,
)
from docxology_tools.software_project_pages import (  # noqa: E402
    software_project_path,
    software_project_path_from_fragment,
)

PROJECT = "docxology/Example_Tool"
REPOSITORY = f"https://github.com/{PROJECT}"
ROUTE = "software/docxology--example_tool.html"
SOURCE_SHA = "a" * 40
SOURCE_BLOB = f"{REPOSITORY}/blob/{SOURCE_SHA}/"
ASSET_PATH = "assets/software-projects/example.webp"


def write_json(root: Path, rel: str, record: dict) -> None:
    output = root / rel
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record), encoding="utf-8")


@pytest.fixture
def project_sources(tmp_path: Path) -> tuple[Path, dict]:
    src_root = Path(__file__).resolve().parents[2]
    template = tmp_path / TEMPLATE_PATH
    template.parent.mkdir(parents=True)
    template.write_bytes((src_root / TEMPLATE_PATH).read_bytes())
    catalog = tmp_path / "pages/SOFTWARE.md"
    catalog.parent.mkdir()
    catalog.write_text(
        "## 🧬 Repositories Owned by docxology\n"
        f"| [Example_Tool]({REPOSITORY}) | Utility for A & B "
        f"· [GitHub release v2.4.0]({REPOSITORY}/releases/tag/v2.4.0) "
        "· [📄](../papers/Study/) · [Handbook](https://doi.org/10.5281/zenodo.202) "
        "| Python | 0 | 2026-12 |\n",
        encoding="utf-8",
    )
    write_json(
        tmp_path,
        "data/github-repositories.json",
        {
            "repositories": [
                {
                    "html_url": REPOSITORY,
                    "visibility": "public",
                    "private": False,
                    "created_at": "2026-03-05T12:00:00Z",
                    "archived": True,
                }
            ]
        },
    )
    write_json(
        tmp_path,
        "data/works.json",
        {
            "works": [
                {
                    "citation_key": "Study2026",
                    "title": "Study A & B",
                    "docs_path": "papers/Study/",
                    "doi": "10.5281/zenodo.201",
                },
                {
                    "citation_key": "Handbook2026",
                    "title": "Companion handbook",
                    "docs_path": "papers/Handbook/",
                    "doi": "10.5281/zenodo.202",
                },
            ]
        },
    )
    asset = tmp_path / ASSET_PATH
    asset.parent.mkdir(parents=True)
    Image.new("RGB", (640, 480)).save(asset)
    license_path = "assets/software-projects/licenses/example.txt"
    license_file = tmp_path / license_path
    license_file.parent.mkdir()
    license_file.write_text("Synthetic license fixture.", encoding="utf-8")
    media = {
        "schema_version": "SoftwareProjectMedia.v1",
        "projects": {
            PROJECT: [
                {
                    "path": ASSET_PATH,
                    "source": f"{SOURCE_BLOB}docs/interface.png",
                    "license_source": f"{SOURCE_BLOB}LICENSE",
                    "license_path": license_path,
                    "alt": "The example project's interface",
                    "caption": "Project interface with sample inputs.",
                    "attribution": "Example Tool contributors.",
                    "license": "MIT",
                    "width": 640,
                    "height": 480,
                    "sha256": hashlib.sha256(asset.read_bytes()).hexdigest(),
                }
            ],
        },
    }
    write_json(tmp_path, MEDIA_PATH, media)
    return tmp_path, media


def test_routes_share_card_identity():
    assert software_project_path(REPOSITORY + "/") == ROUTE
    assert software_project_path_from_fragment("repo-docxology--example_tool") == ROUTE
    assert not software_project_path(REPOSITORY + "/tree/main")
    assert not software_project_path_from_fragment("repo-docxology--../elsewhere")


def test_project_outputs_include_static_release_and_publications(project_sources):
    root, _media = project_sources
    rendered = render_outputs(root)
    page = rendered[root / ROUTE]
    assert (
        f'<link rel="canonical" href="https://danielarifriedman.com/{ROUTE}">' in page
    )
    assert f'href="{REPOSITORY}/releases/tag/v2.4.0"' in page
    payloads = [json.loads(raw) for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
    (software,) = (node for payload in payloads for node in payload.get("@graph", []) if node["@type"] == "SoftwareSourceCode")
    assert software["version"] == "2.4.0"
    assert "Archived on GitHub" in page
    assert 'href="../works/Study2026.html">Study A &amp; B</a>' in page
    assert 'href="../works/Handbook2026.html">Companion handbook</a>' in page
    assert f'src="../{ASSET_PATH}"' in page
    assert f'href="{SOURCE_BLOB}docs/interface.png"' in page
    assert f'href="{SOURCE_BLOB}LICENSE"' in page
    assert json.loads(rendered[root / MANIFEST_PATH])["pages"] == [ROUTE]


def test_project_media_is_optional(project_sources):
    root, media = project_sources
    media["projects"] = {}
    write_json(root, MEDIA_PATH, media)
    page = render_outputs(root)[root / ROUTE]
    assert 'href="../works/Study2026.html"' in page
    assert "Screenshots and figures" not in page
    assert "og-software.jpg" in page


def test_project_links_unhosted_visuals_without_an_image_tag(project_sources):
    root, media = project_sources
    media["projects"][PROJECT] = [
        {
            "caption": "Review the sourced diagram",
            "source": f"{SOURCE_BLOB}docs/interface.png",
        }
    ]
    write_json(root, MEDIA_PATH, media)
    page = render_outputs(root)[root / ROUTE]
    assert "Screenshots and figures" in page
    assert (
        f'<a href="{SOURCE_BLOB}docs/interface.png">Review the sourced diagram</a>'
        in page
    )
    assert "og-software.jpg" in page
    assert "<img " not in page


@pytest.mark.parametrize(
    ("field", "replacement", "error"),
    [
        ("sha256", "0" * 64, "digest mismatch"),
        ("width", 639, "dimensions mismatch"),
        (
            "source",
            "https://github.com/docxology/Example_Tool/blob/main/docs/interface.png",
            "Invalid software project media",
        ),
        (
            "license_source",
            f"{REPOSITORY}/blob/{'b' * 40}/LICENSE",
            "Invalid software project media",
        ),
    ],
)
def test_unbound_project_media_fails_closed(project_sources, field, replacement, error):
    root, media = project_sources
    media["projects"][PROJECT][0][field] = replacement
    write_json(root, MEDIA_PATH, media)
    with pytest.raises(ValueError, match=error):
        render_outputs(root)


def test_short_project_summary_gets_contextual_meta_description(project_sources):
    root, _media = project_sources
    page = render_outputs(root)[root / ROUTE]
    match = re.search(r'<meta name="description" content="([^"]+)">', page)
    assert match is not None
    description = html.unescape(match.group(1))
    assert 70 <= len(description) <= 160
    assert "Curated Python software project by docxology" in description
