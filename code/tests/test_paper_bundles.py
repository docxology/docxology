"""Deterministic PaperBundle.v1 composition, sharing, and drift checks."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

import docxology_tools  # noqa: E402,F401
from docxology_tools.paper_artifacts import RemotePrimaryPDF, PaperResources  # noqa: E402
from docxology_tools.paper_bundles import (  # noqa: E402
    X_LIMIT,
    apply_bundles,
    build_summary,
    check_bundles,
    compose_outputs,
    compose_post,
    compose_short_post,
    normalize_github_repository,
    resolve_codebase_url,
    resolve_pdf,
)

_PRIMARY_KEY = "Friedman2026Example001"
_SHARED_KEY = "Friedman2026Example002"
_SERIES_KEY = "Friedman2026Series003"
_FOLDER = "papers/2026_Example"
_ABSTRACT = (
    "First sentence records the premise. "
    "Second sentence records the method. "
    "Third sentence records the result. "
    "Fourth sentence records the interpretation. "
    "Fifth sentence records a limitation. "
    "Sixth sentence records future work."
)


def _write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def _work(
    num: int,
    key: str,
    title: str,
    *,
    docs_path: str | None = _FOLDER + "/",
    work_type: str = "Paper",
) -> dict:
    return {
        "num": num,
        "citation_key": key,
        "year": 2026,
        "domain": "💻",
        "domain_name": "Computational",
        "type": work_type,
        "title": title,
        "venue": "Zenodo",
        "url": "https://doi.org/10.5281/zenodo.1",
        "doi": "10.5281/zenodo.1",
        "authors": ["Friedman, Daniel Ari"],
        "docs_path": docs_path,
    }


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    subprocess.run(
        ["git", "init", "-q", str(tmp_path)],
        check=True,
        capture_output=True,
    )
    folder = tmp_path / _FOLDER
    folder.mkdir(parents=True)
    (folder / "paper.pdf").write_bytes(b"%PDF-1.7\n% example\n")
    (folder / "full_text.md").write_text(
        "> Extracted from `paper.pdf`\n\n# Example\n", encoding="utf-8"
    )
    _write_json(
        folder / "metadata.json",
        {
            "title": "Example Work",
            "github_repo": "docxology/example",
            "description": "<p>The metadata description records the premise.</p>",
            "keywords": ["reproducible research", "build pipeline"],
            "key_findings": ["Metadata finding."],
            "methods": [{"name": "Bounded method", "description": "A method."}],
            "related_software": ["docxology/example"],
            "files": [
                {
                    "name": "paper.pdf",
                    "download_url": (
                        "https://zenodo.org/api/records/1/files/paper.pdf/content"
                    ),
                }
            ],
        },
    )
    _write_json(
        tmp_path / "data" / "works.json",
        {
            "schema_ref": "test",
            "count": 3,
            "works": [
                _work(1, _PRIMARY_KEY, "Example Work"),
                _work(2, _SHARED_KEY, "Second Shared Work"),
                _work(
                    3, _SERIES_KEY, "Series Work", docs_path=None, work_type="Series"
                ),
            ],
        },
    )
    _write_json(
        tmp_path / "data" / "work-enrichment.json",
        {
            "count": 3,
            "works": {
                _PRIMARY_KEY: {
                    "citation_key": _PRIMARY_KEY,
                    "abstract": _ABSTRACT,
                    "keywords": ["reproducible research", "build pipeline"],
                    "findings": ["A recorded finding is quoted verbatim."],
                    "methods": ["Two-layer architecture."],
                },
                _SHARED_KEY: {
                    "citation_key": _SHARED_KEY,
                    "abstract": "The shared work records its own summary.",
                    "keywords": ["comments"],
                    "findings": ["Shared finding."],
                },
                _SERIES_KEY: {
                    "citation_key": _SERIES_KEY,
                    "abstract": "The series records a summary.",
                    "keywords": ["media"],
                    "findings": ["Series finding."],
                },
            },
        },
    )
    _write_json(
        tmp_path / "data" / "software.json",
        {
            "count": 1,
            "repositories": [
                {
                    "name": "example",
                    "url": "https://github.com/docxology/example",
                    "paper_path": _FOLDER + "/",
                }
            ],
        },
    )
    _write_json(
        tmp_path / "data" / "publishing-status.json",
        [{"title": "Example Work", "identifiers": {"github": ["docxology/example"]}}],
    )
    (tmp_path / "assets" / "work-covers").mkdir(parents=True)
    (tmp_path / "assets" / "work-covers" / f"{_PRIMARY_KEY}.webp").write_bytes(b"cover")
    (tmp_path / "assets" / "work-figures").mkdir(parents=True)
    (tmp_path / "assets" / "work-figures" / f"{_PRIMARY_KEY}-1.webp").write_bytes(
        b"figure"
    )
    _write_json(
        tmp_path / "data" / "work-covers-manifest.json",
        {
            "schema_version": "WorkCovers.v1",
            "covers": {
                _PRIMARY_KEY: {
                    "path": f"assets/work-covers/{_PRIMARY_KEY}.webp",
                    "source_ref": f"{_FOLDER}/paper.pdf#page=1",
                }
            },
        },
    )
    _write_json(
        tmp_path / "data" / "work-figures-manifest.json",
        {
            "schema_version": "WorkFigures.v1",
            "works": {
                _FOLDER + "/": {
                    "citation_key": _PRIMARY_KEY,
                    "thumbs": [
                        {
                            "source": f"{_FOLDER}/images/page2_img1.png",
                            "path": f"assets/work-figures/{_PRIMARY_KEY}-1.webp",
                            "width": 300,
                            "height": 200,
                        }
                    ],
                }
            },
        },
    )
    return tmp_path


def _bundle(repo: Path, relative: str) -> dict:
    return json.loads((repo / relative).read_text(encoding="utf-8"))


def test_bundle_follows_full_text_routing(repo: Path):
    (repo / "data/media-plane.json").write_text(
        json.dumps({"base_url": "https://media.example.org", "full_text": True})
    )
    apply_bundles(repo)
    bundle = _bundle(repo, f"{_FOLDER}/bundle.json")
    assert bundle["links"]["full_text"] == f"https://media.example.org/{_FOLDER}/full_text.md"


def test_bundle_written_for_a_normal_work(repo: Path):
    written, outputs = apply_bundles(repo)
    assert written == len(outputs.files) > 0
    assert outputs.bundle_count == 3

    bundle = _bundle(repo, f"{_FOLDER}/bundle.json")
    assert bundle["schema_version"] == "PaperBundle.v1"
    assert bundle["generated_at"].endswith("Z")
    assert bundle["work"] == {
        "num": 1,
        "citation_key": _PRIMARY_KEY,
        "title": "Example Work",
        "authors": ["Friedman, Daniel Ari"],
        "year": 2026,
        "type": "Paper",
        "domain_name": "Computational",
        "venue": "Zenodo",
        "doi": "10.5281/zenodo.1",
        "doi_url": "https://doi.org/10.5281/zenodo.1",
    }
    links = bundle["links"]
    assert links["work_page"] == (
        f"https://danielarifriedman.com/works/{_PRIMARY_KEY}.html"
    )
    assert links["paper_folder"] == (
        "https://github.com/docxology/docxology/tree/main/" + _FOLDER
    )
    assert links["pdf"].endswith(f"/{_FOLDER}/paper.pdf")
    assert links["pdf_source"] == "local"
    assert links["full_text"] == (
        "https://danielarifriedman.com/papers/2026_Example/full_text.md"
    )
    assert links["codebase"] == "https://github.com/docxology/example"
    assert links["software_page"] == "software/docxology--example.html"

    media = bundle["media"]
    assert media["cover"]["path"] == f"assets/work-covers/{_PRIMARY_KEY}.webp"
    assert len(media["highlights"]) == 1
    assert media["highlights"][0]["source_page"] == 2
    assert media["attachments"] == [
        media["cover"]["path"],
        media["highlights"][0]["path"],
    ]
    assert bundle["social"]["alt_text"] == {
        media["cover"]["path"]: media["cover"]["alt"],
        media["highlights"][0]["path"]: media["highlights"][0]["alt"],
    }

    assert bundle["social"]["summary"] == (
        "The metadata description records the premise."
    )
    assert bundle["social"]["implications"] == (
        "Implication: A recorded finding is quoted verbatim."
    )
    assert 1 <= len(bundle["social"]["hashtags"]) <= 4
    assert bundle["structured"] == {
        "domain_name": "Computational",
        "type": "Paper",
        "keywords": ["reproducible research", "build pipeline"],
        "findings": ["A recorded finding is quoted verbatim."],
        "methods": ["Two-layer architecture."],
        "related_software": ["docxology/example"],
    }

    assert (repo / _FOLDER / "social" / "post.txt").read_text(encoding="utf-8").rstrip(
        "\n"
    ) == bundle["social"]["post"]
    social_md = (repo / _FOLDER / "SOCIAL.md").read_text(encoding="utf-8")
    assert social_md.startswith(
        "<!-- generated by code/orchestrators/build_paper_bundles.py"
    )
    assert "# Example Work" in social_md
    assert "| Paper | PDF | Code | DOI |" in social_md
    assert "## Post" in social_md
    assert "```text" in social_md
    assert "## Alt text" in social_md
    assert "## Images" in social_md
    assert "## Structured" in social_md

    aggregate = _bundle(repo, "data/social-bundles.json")
    assert aggregate["schema_version"] == "SocialBundles.v1"
    assert aggregate["count"] == 3
    assert set(aggregate["bundles"]) == {_PRIMARY_KEY, _SHARED_KEY, _SERIES_KEY}
    assert aggregate["bundles"][_PRIMARY_KEY]["work"]["num"] == 1


def test_reapplying_keeps_timestamps_and_check_passes(repo: Path):
    first_written, _ = apply_bundles(repo)
    assert first_written > 0
    second_written, _ = apply_bundles(repo)
    assert second_written == 0
    assert check_bundles(repo) == []


def test_codebase_precedence_and_normalization():
    work = {"title": "Example Work", "docs_path": _FOLDER + "/"}
    software = {_FOLDER: {"url": "https://github.com/docxology/software-row"}}
    publishing = {"example work": {"identifiers": {"github": "docxology/published"}}}
    metadata = {
        "github_repo": "https://github.com/docxology/first/",
        "related_resources": [
            {"type": "repository", "url": "https://github.com/docxology/second"}
        ],
        "related_software": ["docxology/third"],
    }
    assert (
        resolve_codebase_url(work, metadata, software, publishing)
        == "https://github.com/docxology/first"
    )

    metadata = {
        **metadata,
        "github_repo": "https://gitlab.com/docxology/ignored",
    }
    assert (
        resolve_codebase_url(work, metadata, software, publishing)
        == "https://github.com/docxology/second"
    )

    metadata = {**metadata, "related_resources": []}
    assert (
        resolve_codebase_url(work, metadata, software, publishing)
        == "https://github.com/docxology/third"
    )

    metadata = {**metadata, "related_software": []}
    assert (
        resolve_codebase_url(work, metadata, software, publishing)
        == "https://github.com/docxology/software-row"
    )

    assert (
        resolve_codebase_url(work, metadata, {}, publishing)
        == "https://github.com/docxology/published"
    )
    assert resolve_codebase_url(work, metadata, {}, {}) is None


def test_repository_normalization_rejects_ambiguous_urls():
    assert (
        normalize_github_repository("docxology/template")
        == "https://github.com/docxology/template"
    )
    assert (
        normalize_github_repository("https://github.com/docxology/template/")
        == "https://github.com/docxology/template"
    )
    assert (
        normalize_github_repository("https://github.com/docxology/template.git")
        == "https://github.com/docxology/template"
    )
    for value in (
        "http://github.com/docxology/template",
        "https://gitlab.com/docxology/template",
        "https://github.com/docxology/template/tree/main",
        "https://github.com/docxology",
        "https://user@github.com/docxology/template",
        "docxology/../template",
    ):
        assert normalize_github_repository(value) is None


def test_summary_prefers_short_complete_description_then_abstract():
    summary = build_summary(
        "Example Work",
        "Computational",
        {"abstract": _ABSTRACT},
        {"description": "A short description records the premise."},
        work_type="Paper",
    )
    assert summary == "A short description records the premise."

    long_description = (
        "One description sentence records context. "
        "Two description sentences record method. "
        "Three description sentences record results. "
        "Four description sentences record limits."
    )
    summary = build_summary(
        "Example Work",
        "Computational",
        {"abstract": _ABSTRACT},
        {"description": long_description},
        work_type="Paper",
    )
    assert summary.startswith("First sentence records the premise.")
    assert "Fourth sentence records the interpretation." in summary
    assert "Fifth sentence" not in summary

    neutral = build_summary("Bare Work", "Other", {}, {})
    assert neutral == "Bare Work is cataloged in the Other domain."


def test_summary_drops_an_incomplete_abstract_tail():
    summary = build_summary(
        "Cut Work",
        "Entomology",
        {
            "abstract": (
                "A complete first sentence is recorded here. "
                "The second sentence stops mid"
            )
        },
        {},
        work_type="Paper",
    )
    assert summary == "A complete first sentence is recorded here."


def test_summary_caps_at_four_complete_sentences_by_simple_count():
    abstract = " ".join(
        f"Sentence {index} records a complete result." for index in range(1, 7)
    )
    summary = build_summary(
        "Many Sentences",
        "Computational",
        {"abstract": abstract},
        {},
        work_type="Paper",
    )
    parts = [part for part in re.split(r"(?<=[.!?])\s+", summary) if part]
    assert len(parts) == 4
    assert "Sentence 4" in summary
    assert "Sentence 5" not in summary


def test_summary_strips_url_and_timestamp_dump():
    raw = (
        "Transcript of a recorded discussion. "
        "https://www.youtube.com/watch?v=abc "
        "Session 050.2, October 17, 2022 https://example.org/record"
    )
    summary = build_summary(
        "Transcript Work",
        "Media & Teaching",
        {"abstract": raw},
        {},
        work_type="Presentation",
        work={"title": "Transcript Work"},
    )
    assert "http" not in summary.lower()
    assert "Session 050" not in summary
    assert "October 17" not in summary
    assert summary.endswith((".", "!", "?"))
    assert "Transcript of a recorded discussion." in summary


def test_summary_uses_word_boundary_ellipsis_for_unpunctuated_text():
    description = "Short overview of the concatenate amateur cat plan"
    summary = build_summary(
        "Concat Pilot",
        "Computational",
        {"abstract": description},
        {"description": description},
        work_type="Paper",
    )
    assert summary.count("…") == 1
    assert "plan…" in summary
    assert "pla…" not in summary
    assert summary.endswith(".")
    assert "Concat Pilot is a Paper in the Computational domain." in summary


def test_remote_primary_pdf_wins_over_local_pdf(tmp_path):
    pdf = tmp_path / "papers" / "2026_Example" / "paper.pdf"
    pdf.parent.mkdir(parents=True)
    pdf.write_bytes(b"%PDF-1.7\n")
    remote = RemotePrimaryPDF(
        name="paper.pdf",
        url="https://zenodo.org/records/1/files/paper.pdf",
        version="2.0",
        record_id="1",
        bytes=10,
        sha256="a" * 64,
    )
    resources = PaperResources(
        repo_root=tmp_path,
        docs_path="papers/2026_Example/",
        folder=pdf.parent,
        metadata={"remote_primary_pdf": {}},
        files=(pdf,),
        pdfs=(pdf,),
        primary_pdf=pdf,
        remote_primary_pdf=remote,
    )
    assert resolve_pdf(tmp_path, resources) == (remote.url, "remote")


def test_platform_variants_respect_each_limit():
    title = "A deliberately long title " + "with context " * 30
    summary = " ".join(
        f"Sentence {index} records a deliberately verbose result."
        for index in range(1, 7)
    )
    page = f"https://danielarifriedman.com/works/{_PRIMARY_KEY}.html"
    code = "https://github.com/docxology/example"

    x_post = compose_short_post(title, summary, page, code, X_LIMIT)
    assert len(x_post) <= 280
    assert page in x_post

    short_post = compose_short_post(title, summary, page, code)
    assert len(short_post) <= 300
    assert page in short_post

    post = compose_post(title, summary, "Implication: a recorded finding.", page, code)
    assert len(post) <= 1200
    assert page in post
    assert code in post


def test_targeted_folder_run_skips_the_aggregate(repo: Path):
    outputs = compose_outputs(repo, folders=("2026_Example",))
    root = repo.resolve()
    relative = {path.relative_to(root).as_posix() for path in outputs.files}
    assert relative == {
        f"{_FOLDER}/bundle.json",
        f"{_FOLDER}/SOCIAL.md",
        f"{_FOLDER}/social/post.txt",
        f"{_FOLDER}/social/{_SHARED_KEY}.json",
        f"{_FOLDER}/social/{_SHARED_KEY}.md",
        f"{_FOLDER}/social/{_SHARED_KEY}.txt",
    }
    assert outputs.bundle_count == 2


def test_shared_folder_secondary_bundle_does_not_replace_social_view(repo: Path):
    apply_bundles(repo)
    canonical = _bundle(repo, f"{_FOLDER}/bundle.json")
    assert canonical["work"]["citation_key"] == _PRIMARY_KEY

    secondary_path = repo / _FOLDER / "social" / f"{_SHARED_KEY}.json"
    assert secondary_path.is_file()
    secondary = json.loads(secondary_path.read_text(encoding="utf-8"))
    assert secondary["work"]["citation_key"] == _SHARED_KEY
    assert secondary["work"]["title"] == "Second Shared Work"
    assert "# Second Shared Work" in secondary_path.with_suffix(".md").read_text()
    assert secondary_path.with_suffix(".txt").read_text().strip() == secondary["social"]["post"]
    index = (repo / "social/README.md").read_text()
    assert f"../{_FOLDER}/social/{_SHARED_KEY}.md" in index
    assert f"../{_FOLDER}/social/{_SHARED_KEY}.json" in index
    assert not (repo / _FOLDER / "social" / f"{_PRIMARY_KEY}.json").exists()

    social_md = (repo / _FOLDER / "SOCIAL.md").read_text(encoding="utf-8")
    assert social_md.startswith(
        "<!-- generated by code/orchestrators/build_paper_bundles.py"
    )
    assert "# Example Work" in social_md
    assert "# Second Shared Work" not in social_md
    assert (repo / _FOLDER / "social" / "post.txt").is_file()


def test_no_folder_work_is_aggregate_only(repo: Path):
    apply_bundles(repo)
    aggregate = _bundle(repo, "data/social-bundles.json")
    assert _SERIES_KEY in aggregate["bundles"]
    assert not (repo / "papers" / _SERIES_KEY).exists()

    readme = (repo / "social" / "README.md").read_text(encoding="utf-8")
    assert "aggregate-only" in readme
    assert (
        f"[Series Work](https://danielarifriedman.com/works/{_SERIES_KEY}.html)"
        in readme
    )

    targeted = compose_outputs(repo, works=(_SERIES_KEY,))
    assert targeted.files == {}
    assert targeted.bundle_count == 1


def test_check_detects_drift_without_rewriting(repo: Path):
    apply_bundles(repo)
    assert check_bundles(repo) == []

    social_md = repo / _FOLDER / "SOCIAL.md"
    social_md.write_text(
        social_md.read_text(encoding="utf-8") + "\n<!-- drift -->\n",
        encoding="utf-8",
    )
    modified = social_md.read_bytes()
    drift = check_bundles(repo)
    assert drift == [f"{_FOLDER}/SOCIAL.md"]
    assert social_md.read_bytes() == modified

    (repo / "data" / "social-bundles.json").unlink()
    drift = check_bundles(repo)
    assert "data/social-bundles.json" in drift
    assert f"{_FOLDER}/SOCIAL.md" in drift

    apply_bundles(repo)
    assert check_bundles(repo) == []


def test_paper_media_manifest_supplies_cover_and_highlights(repo: Path):
    images = repo / _FOLDER / "images"
    images.mkdir()
    (images / "cover.webp").write_bytes(b"cover")
    (images / "highlight-1.webp").write_bytes(b"highlight")
    _write_json(
        repo / _FOLDER / "social" / "images" / "manifest.json",
        {
            "schema_version": "PaperMedia.v1",
            "folder": _FOLDER,
            "citation_key": _PRIMARY_KEY,
            "images": [
                {
                    "kind": "cover",
                    "path": f"{_FOLDER}/images/cover.webp",
                    "alt": "Cover alt text.",
                    "caption": "Cover page",
                },
                {
                    "kind": "highlight",
                    "path": f"{_FOLDER}/images/highlight-1.webp",
                    "alt": "Highlight alt text.",
                    "caption": "Highlight figure · page 3",
                    "source_page": 3,
                },
            ],
        },
    )
    apply_bundles(repo)
    bundle = _bundle(repo, f"{_FOLDER}/bundle.json")
    assert bundle["media"]["cover"] == {
        "path": f"{_FOLDER}/images/cover.webp",
        "alt": "Cover alt text.",
        "caption": "Cover page",
    }
    assert bundle["media"]["highlights"] == [
        {
            "path": f"{_FOLDER}/images/highlight-1.webp",
            "alt": "Highlight alt text.",
            "caption": "Highlight figure · page 3",
            "source_page": 3,
        }
    ]
    assert bundle["media"]["attachments"] == [
        f"{_FOLDER}/images/cover.webp",
        f"{_FOLDER}/images/highlight-1.webp",
    ]

    secondary = _bundle(repo, f"{_FOLDER}/social/{_SHARED_KEY}.json")
    assert secondary["media"]["cover"] is None
    assert secondary["media"]["highlights"][0]["path"] == (
        f"assets/work-figures/{_PRIMARY_KEY}-1.webp"
    )


def test_folder_fallback_loads_versions_without_aggregate(repo: Path, monkeypatch):
    import post_social

    apply_bundles(repo)
    monkeypatch.setattr(post_social, "DEFAULT_BUNDLES", repo / "missing.json")
    monkeypatch.setattr(post_social, "PAPERS_DIR", repo / "papers")
    assert set(post_social.load_bundles()) == {_PRIMARY_KEY, _SHARED_KEY}


def test_catalog_kits_have_complete_drafts_media_and_matching_intents():
    from urllib.parse import parse_qs, urlsplit

    import post_social
    from docxology_tools.paper_bundles import bundle_paths

    root = Path(__file__).resolve().parents[2]
    works = _bundle(root, "data/works.json")["works"]
    bundles = _bundle(root, "data/social-bundles.json")["bundles"]
    paths = bundle_paths(works)
    assert set(paths) == set(bundles) == {w["citation_key"] for w in works}
    assert len({file for files in paths.values() for file in files}) == 3 * len(works)
    for key, (document, guide, post) in paths.items():
        kit = bundles[key]
        assert _bundle(root, str(document)) == kit
        assert kit["work"]["citation_key"] == key
        social = kit["social"]
        markdown = (root / guide).read_text()
        assert (root / post).read_text().strip() == social["post"]
        url = kit["links"]["work_page"]
        assert url.endswith(f"/works/{key}.html")
        bundle = post_social.make_bundle(key, kit, root / document)
        for platform, limit in post_social.LIMITS.items():
            name = post_social.BUNDLE_PLATFORM_KEYS[platform][0]
            text = social["platforms"][name]
            assert url in text and len(text) <= limit
            assert text in markdown and post_social.compose_text(bundle, platform) == text
            if name in {"bluesky", "x"}:
                assert parse_qs(urlsplit(social["intents"][name]).query)["text"] == [text]
        paths_for_images = kit["media"]["attachments"]
        assert kit["media"]["cover"]["path"] == paths_for_images[0]
        assert set(paths_for_images) == set(social["alt_text"])
        assert len(set(social["alt_text"].values())) == len(paths_for_images)
        for image in paths_for_images:
            assert (root / image).is_file() and social["alt_text"][image].strip()
            assert re.fullmatch(r"(papers|assets)/[\w./-]+\.webp", image, re.ASCII)
