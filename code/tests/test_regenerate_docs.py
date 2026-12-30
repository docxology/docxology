from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402, F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)


import regenerate_docs as rd  # noqa: E402


CANONICAL_DOI = "10.5281/zenodo.10000001"
ARTIFACT_DOI = "10.5281/zenodo.10000002"
GENERATED_SOURCE_LINE = (
    "_Edit paper details in `metadata.json`, publication identity in the "
    "[bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), "
    "or video starts in the [Review timeline](../../data/review-2026.tsv). Then run "
    "`regenerate_docs.py --apply`._"
)


def _write_paper_fixture(
    tmp_path: Path,
    *,
    metadata_doi: str = CANONICAL_DOI,
    artifact_doi: str | None = None,
) -> tuple[Path, Path, rd.DocumentPaths]:
    """Create a real minimal paper tree with explicit generator inputs."""
    papers = tmp_path / "papers"
    folder = papers / "2026_Example"
    pages = tmp_path / "pages"
    folder.mkdir(parents=True)
    pages.mkdir()
    metadata = {
        "2026_Example": {
            "name": "Example Paper",
            "authors": "Daniel Ari Friedman",
            "abstract": "A deterministic test paper.",
            "keywords": ["example"],
            "doi": metadata_doi,
        }
    }
    if artifact_doi is not None:
        metadata["2026_Example"]["artifact_doi"] = artifact_doi
    (papers / "paper_metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    bibliography = "\n".join(
        [
            "| # | Year | Domain | Type | Title | Venue | DOI/Link | Docs |",
            "|--:|:----:|:------:|:----:|-------|-------|----------|:----:|",
            (
                "| 1 | 2026 | 💻 | Paper | Example Paper | *Zenodo* | "
                f"[{CANONICAL_DOI}](https://doi.org/{CANONICAL_DOI}) | "
                "[📁](../papers/2026_Example/) |"
            ),
            "",
        ]
    )
    bibliography_path = pages / "BIBLIOGRAPHY.md"
    bibliography_path.write_text(bibliography, encoding="utf-8")
    return papers, folder, rd.DocumentPaths(papers, bibliography_path)


def test_parse_bibliography_keeps_first_row_as_shared_folder_authority(tmp_path: Path):
    """A concept/version pair may share one folder; the concept row owns docs."""
    _papers, _folder, paths = _write_paper_fixture(tmp_path)
    version_doi = "10.5281/zenodo.10000002"
    paths.bibliography_path.write_text(
        paths.bibliography_path.read_text(encoding="utf-8")
        + (
            f"| 2 | 2026 | 💻 | Paper | Example Paper (version) | *Zenodo* | "
            f"[{version_doi}](https://doi.org/{version_doi}) | "
            "[📁](../papers/2026_Example/) |\n"
        ),
        encoding="utf-8",
    )

    parsed = rd.parse_bibliography(paths=paths)

    assert list(parsed) == ["2026_Example"]
    assert parsed["2026_Example"]["num"] == 1
    assert parsed["2026_Example"]["canonical_doi"] == CANONICAL_DOI


def test_generate_readme_renders_only_safe_related_resources(tmp_path: Path):
    _papers, _folder, paths = _write_paper_fixture(tmp_path)
    meta = rd.resolved_metadata(
        "2026_Example", rd.load_metadata(paths=paths), paths=paths
    )
    meta["related_resources"] = [
        {
            "type": "web",
            "label": "Public source",
            "url": "https://example.org/source?q=1",
        },
        {"type": "web", "label": "Unsafe", "url": "javascript:alert(1)"},
        {
            "type": "web",
            "label": "Credentials",
            "url": "https://user:secret@example.org/source",
        },
    ]

    readme = rd.generate_readme("2026_Example", meta, None, paths=paths)

    assert "## Related resources" in readme
    assert "[Public source](https://example.org/source?q=1)" in readme
    assert "javascript:" not in readme
    assert "user:secret" not in readme


def test_generate_readme_renders_keyword_fallback_and_count_signposts(
    tmp_path: Path,
):
    _papers, _folder, paths = _write_paper_fixture(tmp_path)
    meta = rd.resolved_metadata(
        "2026_Example", rd.load_metadata(paths=paths), paths=paths
    )
    meta["keywords"] = []

    readme = rd.generate_readme("2026_Example", meta, None, paths=paths)

    assert "## Keywords\n\n_No keywords recorded for this work._" in readme
    assert "- [Generated repository counts](../../reports/current_counts.md)" in readme
    assert "- [Machine-readable counts](../../data/current-counts.json)" in readme
    assert "- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)" in readme
    assert "- [Folder rules](../AGENTS.md)" in readme
    assert readme.endswith(GENERATED_SOURCE_LINE)


def test_generate_agents_always_renders_cross_references_and_repository_context():
    meta = {"name": "Example Paper", "authors": "Daniel Ari Friedman"}

    agents = rd.generate_agents("2026_Example", meta)

    assert "## Cross-References" in agents
    assert (
        "- None recorded; see the [full bibliography](../../pages/BIBLIOGRAPHY.md)."
        in agents
    )
    assert "## Repository Context" in agents
    assert (
        "- Volatile repository totals are generated: "
        "[reports/current_counts.md](../../reports/current_counts.md) · "
        "[data/current-counts.json](../../data/current-counts.json)"
    ) in agents
    assert (
        "- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)"
        in agents
    )
    assert "- Folder rules: [papers/AGENTS.md](../AGENTS.md)" in agents
    assert (
        "- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)"
        in agents
    )
    assert agents.endswith(GENERATED_SOURCE_LINE)


def test_generate_agents_keeps_related_sections_when_present():
    meta = {
        "name": "Example Paper",
        "related_papers": ["2025_Other"],
        "related_software": ["docxology/docxology"],
    }

    agents = rd.generate_agents("2026_Example", meta)

    assert "### Related Papers" in agents
    assert "- [2025_Other](../2025_Other/)" in agents
    assert "### Related Software" in agents
    assert "- https://github.com/docxology/docxology" in agents
    assert "None recorded" not in agents


def test_truncate_display_text_avoids_mid_token_urls():
    text = "Intro " + ("word " * 30) + "https://www.youtube.com/watch?v=abcdef"

    shortened = rd.truncate_display_text(text, limit=150)

    assert "https://www.youtube.co..." not in shortened
    assert shortened.endswith("...")


def test_generate_readme_normalizes_markdown_doi_link():
    meta = {
        "name": "Example Paper",
        "authors": "Daniel Ari Friedman",
        "abstract": (
            "<p>Example &mdash; abstract.</p>\n\n"
            "---\nAssociated artifacts\n"
            "DOI: https://doi.org/10.5281/zenodo.20396328"
        ),
        "doi": "10.5281/zenodo.20396328",
        "doi_url": "https://doi.org/10.5281/zenodo.20396328",
        "artifact_doi": "10.5281/zenodo.20396329",
        "artifact_doi_url": "https://doi.org/10.5281/zenodo.20396329",
        "github_repo": "docxology/entofile",
        "github_release_url": "https://github.com/docxology/entofile/releases/tag/v0.4",
        "release_tag": "v0.4",
        "zenodo_record": "https://zenodo.org/records/20396328",
        "files": [
            {
                "name": "Enhanced NSF Postdoctoral Reporting via Synthetic Intelligence Language Processing (1).pdf",
                "download_url": "https://zenodo.org/api/records/10160657/files/Enhanced%20NSF%20Postdoctoral%20Reporting%20via%20Synthetic%20Intelligence%20Language%20Processing%20(1).pdf/content",
            }
        ],
        "keywords": ["example"],
    }
    bib_entry = {
        "venue": "Zenodo",
        "link": "[10.5281/zenodo.20396328](https://doi.org/10.5281/zenodo.20396328)",
        "domain": "💻",
    }

    readme = rd.generate_readme("2026_Example", meta, bib_entry)

    assert "> Example \u2014 abstract." in readme
    assert "Associated artifacts" not in readme
    assert "<p>" not in readme
    assert (
        "[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20396328-blue)](https://doi.org/10.5281/zenodo.20396328)"
        in readme
    )
    assert (
        "- DOI: [10.5281/zenodo.20396328](https://doi.org/10.5281/zenodo.20396328)"
        in readme
    )
    assert (
        "- Artifact DOI: [10.5281/zenodo.20396329](https://doi.org/10.5281/zenodo.20396329)"
        in readme
    )
    assert (
        "- GitHub repository: [docxology/entofile](https://github.com/docxology/entofile)"
        in readme
    )
    assert (
        "- GitHub release: [v0.4](https://github.com/docxology/entofile/releases/tag/v0.4)"
        in readme
    )
    assert (
        "- Zenodo record: [https://zenodo.org/records/20396328](https://zenodo.org/records/20396328)"
        in readme
    )
    assert (
        "[Enhanced NSF Postdoctoral Reporting via Synthetic Intelligence Language Processing (1).pdf]"
        "(https://zenodo.org/api/records/10160657/files/"
        "Enhanced%20NSF%20Postdoctoral%20Reporting%20via%20Synthetic%20Intelligence%20Language%20Processing%20%281%29.pdf/content)"
    ) in readme
    assert "https:%2F%2F" not in readme
    assert "]([" not in readme
    assert (
        "> Daniel Ari Friedman (2026). *Example Paper*. Zenodo. "
        "DOI: 10.5281/zenodo.20396328. URL: https://doi.org/10.5281/zenodo.20396328."
    ) in readme


def test_generated_documents_are_deterministic_and_check_detects_real_drift(
    tmp_path: Path,
):
    papers, folder, paths = _write_paper_fixture(tmp_path)
    legacy_log = papers / "regenerate_docs.log"

    assert rd.main(["--apply"], paths=paths) == 0
    generated = {
        name: (folder / name).read_text(encoding="utf-8")
        for name in rd.DOCUMENT_FILENAMES
    }
    manifest_path = papers / rd.MANIFEST_FILENAME
    manifest_before = manifest_path.read_text(encoding="utf-8")
    assert not legacy_log.exists()
    assert all(
        rd.is_generated_document(name, content) for name, content in generated.items()
    )

    assert rd.main(["--check"], paths=paths) == 0
    assert {
        name: (folder / name).read_text(encoding="utf-8")
        for name in rd.DOCUMENT_FILENAMES
    } == generated
    assert manifest_path.read_text(encoding="utf-8") == manifest_before
    assert not legacy_log.exists()

    managed_path = folder / "AGENTS.md"
    managed_path.write_text(
        generated["AGENTS.md"] + "\n<!-- manual drift -->\n", encoding="utf-8"
    )
    assert rd.main(["--check"], paths=paths) == 1
    assert managed_path.read_text(encoding="utf-8").endswith("<!-- manual drift -->\n")
    assert manifest_path.read_text(encoding="utf-8") == manifest_before
    assert not legacy_log.exists()


def test_check_rejects_semantically_valid_but_noncanonical_manifest_bytes(
    tmp_path: Path,
):
    papers, _folder, paths = _write_paper_fixture(tmp_path)

    assert rd.main(["--apply"], paths=paths) == 0
    manifest_path = papers / rd.MANIFEST_FILENAME
    expected = manifest_path.read_text(encoding="utf-8")
    payload = json.loads(expected)
    # This keeps every ownership record intact while changing only formatting
    # and ordering—the precise false-green case a parsed-object comparison
    # would miss.
    payload["documents"] = list(reversed(payload["documents"]))
    manifest_path.write_text(json.dumps(payload, indent=4) + "\n", encoding="utf-8")

    assert rd.main(["--check"], paths=paths) == 1
    assert manifest_path.read_text(encoding="utf-8") != expected

    assert rd.main(["--apply"], paths=paths) == 0
    assert manifest_path.read_text(encoding="utf-8") == expected
    assert rd.main(["--check"], paths=paths) == 0


def test_symlinked_manifest_is_rejected_before_any_read_or_write(tmp_path: Path):
    """The ownership manifest must never redirect the renderer outside papers/."""
    papers, _folder, paths = _write_paper_fixture(tmp_path)
    manifest_path = papers / rd.MANIFEST_FILENAME
    external_manifest = tmp_path / "external-manifest.json"
    external_content = '{"version": 1, "documents": []}\n'
    external_manifest.write_text(external_content, encoding="utf-8")
    manifest_path.symlink_to(external_manifest)

    with pytest.raises(ValueError, match="symlinked generated-document manifest"):
        rd.load_generated_documents_manifest(manifest_path, paths=paths)
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2
    assert external_manifest.read_text(encoding="utf-8") == external_content


def test_manifest_path_outside_papers_is_rejected_before_reading(tmp_path: Path):
    """The optional manifest argument cannot widen the renderer's ownership root."""
    _papers, _folder, paths = _write_paper_fixture(tmp_path)
    external_manifest = tmp_path / "external-manifest.json"
    external_manifest.write_text('{"version": 1, "documents": []}\n', encoding="utf-8")

    with pytest.raises(ValueError, match="must be contained"):
        rd.load_generated_documents_manifest(external_manifest, paths=paths)
    assert rd.main(["--check", "--manifest", str(external_manifest)], paths=paths) == 2


def test_symlinked_paper_folder_is_rejected_before_rendering(tmp_path: Path):
    """A folder link cannot make rendering create documents outside papers/."""
    _papers, folder, paths = _write_paper_fixture(tmp_path)
    external_folder = tmp_path / "external-paper-folder"
    folder.rename(external_folder)
    folder.symlink_to(external_folder, target_is_directory=True)

    with pytest.raises(ValueError, match="symlinked paper folder"):
        rd.paper_folders(paths=paths)
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2
    assert not any(
        (external_folder / filename).exists() for filename in rd.DOCUMENT_FILENAMES
    )


def test_symlinked_papers_root_is_rejected_before_metadata_loading(tmp_path: Path):
    """The consolidated metadata loader cannot follow a redirected papers root."""
    papers, _folder, paths = _write_paper_fixture(tmp_path)
    external_papers = tmp_path / "external-papers"
    papers.rename(external_papers)
    papers.symlink_to(external_papers, target_is_directory=True)

    with pytest.raises(ValueError, match="symlinked papers root"):
        rd.load_metadata(paths=paths)
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2


def test_symlinked_folder_metadata_is_rejected_before_reading(tmp_path: Path):
    """Folder metadata must remain a real file within its real paper folder."""
    _papers, folder, paths = _write_paper_fixture(tmp_path)
    external_metadata = tmp_path / "external-metadata.json"
    external_metadata.write_text('{"name": "External metadata"}\n', encoding="utf-8")
    (folder / "metadata.json").symlink_to(external_metadata)

    with pytest.raises(ValueError, match="symlinked folder metadata"):
        rd.resolved_metadata("2026_Example", rd.load_metadata(paths=paths), paths=paths)
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2


def test_symlinked_manifest_owned_target_fails_plan_check_and_apply(tmp_path: Path):
    """A managed target link is rejected and cannot overwrite its external referent."""
    papers, folder, paths = _write_paper_fixture(tmp_path)
    assert rd.main(["--apply"], paths=paths) == 0

    target = folder / "README.md"
    external_target = tmp_path / "external-readme.md"
    external_content = "outside the paper-document ownership boundary\n"
    external_target.write_text(external_content, encoding="utf-8")
    target.unlink()
    target.symlink_to(external_target)

    metadata = rd.load_metadata(paths=paths)
    bibliography = rd.parse_bibliography(paths=paths)
    folders = rd.paper_folders(paths=paths)
    manifest_entries = rd.load_generated_documents_manifest(paths=paths)
    metadata_by_folder = {
        name: rd.resolved_metadata(name, metadata, paths=paths) for name in folders
    }
    with pytest.raises(ValueError, match="symlinked managed document"):
        rd.plan_document_changes(
            folders,
            metadata_by_folder,
            bibliography,
            manifest_entries,
            adopt_existing=False,
            paths=paths,
        )

    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2
    assert external_target.read_text(encoding="utf-8") == external_content


def test_hard_linked_manifest_owned_target_cannot_overwrite_external_alias(
    tmp_path: Path,
):
    """Link-count validation runs before an apply-mode target is truncated."""
    _papers, folder, paths = _write_paper_fixture(tmp_path)
    assert rd.main(["--apply"], paths=paths) == 0

    target = folder / "README.md"
    external_target = tmp_path / "external-readme.md"
    target.rename(external_target)
    os.link(external_target, target)
    external_content = "outside the paper-document ownership boundary via hard link\n"
    external_target.write_text(external_content, encoding="utf-8")

    with pytest.raises(ValueError, match="hard-linked managed document"):
        rd.plan_document_changes(
            ["2026_Example"],
            {
                "2026_Example": rd.resolved_metadata(
                    "2026_Example",
                    rd.load_metadata(paths=paths),
                    paths=paths,
                )
            },
            rd.parse_bibliography(paths=paths),
            rd.load_generated_documents_manifest(paths=paths),
            adopt_existing=False,
            paths=paths,
        )
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2
    assert external_target.read_text(encoding="utf-8") == external_content


def test_hard_linked_manifest_cannot_overwrite_external_alias(tmp_path: Path):
    """The manifest gets the same pre-truncation link-count defense as documents."""
    papers, _folder, paths = _write_paper_fixture(tmp_path)
    assert rd.main(["--apply"], paths=paths) == 0

    manifest_path = papers / rd.MANIFEST_FILENAME
    external_manifest = tmp_path / "external-manifest.json"
    manifest_path.rename(external_manifest)
    os.link(external_manifest, manifest_path)
    external_content = external_manifest.read_text(encoding="utf-8")

    with pytest.raises(ValueError, match="hard-linked generated-document manifest"):
        rd.load_generated_documents_manifest(paths=paths)
    assert rd.main(["--check"], paths=paths) == 2
    assert rd.main(["--apply"], paths=paths) == 2
    assert external_manifest.read_text(encoding="utf-8") == external_content


def test_unlisted_hand_authored_document_is_never_overwritten(tmp_path: Path):
    papers, folder, paths = _write_paper_fixture(tmp_path)
    hand_authored = (
        "# Curated README\n\nThis document is intentionally hand-authored.\n"
    )
    readme_path = folder / "README.md"
    readme_path.write_text(hand_authored, encoding="utf-8")

    assert rd.main(["--apply"], paths=paths) == 0
    assert readme_path.read_text(encoding="utf-8") == hand_authored
    manifest = json.loads((papers / rd.MANIFEST_FILENAME).read_text(encoding="utf-8"))
    managed_paths = {entry["path"] for entry in manifest["documents"]}
    assert "2026_Example/README.md" not in managed_paths
    assert managed_paths == {"2026_Example/AGENTS.md", "2026_Example/SKILL.md"}
    assert rd.main(["--check"], paths=paths) == 0

    # A marker is not sufficient ownership by itself: a marker without the
    # explicit manifest record is a configuration error, not permission to
    # overwrite a previously hand-authored file.
    readme_path.write_text(
        rd.wrap_generated_document("README.md", "# Orphaned marker"), encoding="utf-8"
    )
    assert rd.main(["--check"], paths=paths) == 1


def test_explicit_adoption_requires_manifest_opt_in(tmp_path: Path):
    papers, folder, paths = _write_paper_fixture(tmp_path)
    readme_path = folder / "README.md"
    original = "# Previously reviewed content\n"
    readme_path.write_text(original, encoding="utf-8")
    (papers / rd.MANIFEST_FILENAME).write_text(
        json.dumps(
            {
                "version": rd.MANIFEST_VERSION,
                "documents": [{"path": "2026_Example/README.md", "adopt": True}],
            }
        ),
        encoding="utf-8",
    )

    assert rd.main(["--apply"], paths=paths) == 1
    assert readme_path.read_text(encoding="utf-8") == original
    assert rd.main(["--adopt-existing", "--apply"], paths=paths) == 0
    assert readme_path.read_text(encoding="utf-8").startswith(
        rd.generated_document_marker("README.md")
    )
    manifest = json.loads((papers / rd.MANIFEST_FILENAME).read_text(encoding="utf-8"))
    adopted = next(
        item
        for item in manifest["documents"]
        if item["path"] == "2026_Example/README.md"
    )
    assert adopted == {"path": "2026_Example/README.md"}


def test_doi_audit_treats_artifact_doi_as_informational_only(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    _papers, _folder, paths = _write_paper_fixture(
        tmp_path,
        metadata_doi=ARTIFACT_DOI,
        artifact_doi=CANONICAL_DOI,
    )

    assert rd.main(["--doi-audit"], paths=paths) == 1
    report = json.loads(capsys.readouterr().out)
    assert report["canonical_source"] == "pages/BIBLIOGRAPHY.md"
    assert report["canonical_field"] == "doi"
    assert report["artifact_field"] == "artifact_doi"
    assert report["summary"]["conflicts"] == 1
    assert report["conflicts"] == [
        {
            "artifact_doi": CANONICAL_DOI,
            "bibliography_doi": CANONICAL_DOI,
            "code": "canonical_doi_mismatch",
            "folder": "2026_Example",
            "metadata_doi": ARTIFACT_DOI,
        }
    ]


def test_bibliography_doi_is_rendered_as_canonical_while_artifact_is_labeled(
    tmp_path: Path,
):
    _papers, _folder, paths = _write_paper_fixture(
        tmp_path,
        metadata_doi=CANONICAL_DOI,
        artifact_doi=ARTIFACT_DOI,
    )
    bibliography = rd.parse_bibliography(paths=paths)
    meta = rd.resolved_metadata(
        "2026_Example", rd.load_metadata(paths=paths), paths=paths
    )

    readme = rd.generate_readme(
        "2026_Example",
        meta,
        bibliography["2026_Example"],
        paths=paths,
    )
    skill = rd.generate_skill(
        "2026_Example", meta, ["2026_Example"], bibliography["2026_Example"]
    )

    assert f"DOI: {CANONICAL_DOI}." in readme
    assert f"DOI: {ARTIFACT_DOI}." not in readme
    assert f"- Artifact DOI: [{ARTIFACT_DOI}]" in readme
    assert f'doi: "{CANONICAL_DOI}"' in skill
    assert f'artifact_doi: "{ARTIFACT_DOI}"' in skill
    assert f"- Canonical DOI: {CANONICAL_DOI}" in skill
    assert f"- Artifact DOI: {ARTIFACT_DOI}" in skill


def test_skill_with_missing_summaries_identifies_the_paper_and_routes_to_source():
    skill = rd.generate_skill("2026_Example", {"title": "A documented study"})
    assert (
        'description: "Use this guide to cite or inspect A documented study."' in skill
    )
    assert skill.count("[paper overview](README.md) for the source.") == 2
    assert "see the abstract and the full text" not in skill


def test_clean_abstract_text_strips_artifact_tail_and_completes_sentences():
    abstract = (
        "A complete first sentence explains the paper. "
        "A second sentence supplies enough detail to pass the minimum excerpt length "
        "and carries the argument forward without stopping in the middle of a word. "
        + ("More explanatory prose follows here. " * 8)
        + "\n\nGitHub repository: https://github.com/example/repo"
    )

    cleaned = rd.clean_abstract_text(abstract)

    assert "GitHub repository:" not in cleaned
    assert cleaned.endswith(".")
    assert "…" not in cleaned


def test_clean_abstract_text_marks_a_truncated_source_without_mid_word_cut():
    abstract = (
        "The first sentence is complete and sets up the problem. "
        + ("Additional prose continues the explanation in a readable way. " * 10)
        + "The final fragment stops in the middle of a senten"
    )

    cleaned = rd.clean_abstract_text(abstract)

    assert cleaned.endswith("…")
    assert "senten…" not in cleaned
    assert cleaned.count(".") >= 1


def test_removed_force_flag_fails_before_writes():
    with pytest.raises(SystemExit) as caught:
        rd.build_argument_parser().parse_args(["--apply", "--force"])
    assert caught.value.code == 2
