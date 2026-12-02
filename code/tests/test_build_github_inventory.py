from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402, F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)


import build_github_inventory as bgi  # noqa: E402


def _repo(name: str, *, fork: bool, owner: str = "docxology") -> dict:
    return {
        "github_id": 1000 + len(owner) + len(name),
        "github_node_id": f"R_kgDO_{owner}_{name}",
        "name": name,
        "full_name": f"{owner}/{name}",
        "owner": owner,
        "html_url": f"https://github.com/{owner}/{name}",
        "description": f"{name} description",
        "homepage": "",
        "language": "Python",
        "stars": 1,
        "forks": 0,
        "watchers": 1,
        "open_issues": 0,
        "visibility": "public",
        "private": False,
        "fork": fork,
        "archived": False,
        "disabled": False,
        "is_template": False,
        "topics": [],
        "license": "",
        "default_branch": "main",
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-02T00:00:00Z",
        "pushed_at": "2026-01-02T00:00:00Z",
        "curated": not fork,
        "recently_updated": True,
    }


def _write_catalog(root: Path, repositories: list[dict]) -> None:
    path = root / "pages/SOFTWARE.md"
    path.parent.mkdir(exist_ok=True)
    lines = []
    for owner, heading in [
        ("docxology", "## 🧬 Repositories Owned by docxology"),
        ("activeinferenceinstitute", "### 🏛️ Active Inference Institute"),
    ]:
        lines.extend(
            [
                heading,
                "",
                "| Repository | Description | Language | Stars | Updated |",
                "|---|---|---|---|---|",
            ]
        )
        for repo in repositories:
            if repo["owner"].lower() == owner:
                lines.append(
                    f"| [{repo['name']}](https://github.com/{repo['owner']}/{repo['name']}) | Example | Python | 0 | 2026-01 |"
                )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_repository_pages_split_primary_and_forks():
    repos = [
        _repo("primary", fork=False),
        _repo("aii-primary", fork=False, owner="ActiveInferenceInstitute"),
        _repo("upstream-copy", fork=True),
    ]
    counts = bgi.count_repositories(repos)
    counts["primary_total"] = 2
    counts["primary_docxology"] = 1
    counts["primary_ActiveInferenceInstitute"] = 1
    counts["fork_docxology"] = 1
    counts["fork_ActiveInferenceInstitute"] = 0
    payload = {
        "generated_at": "2026-01-03T00:00:00Z",
        "warnings": [],
        "counts": counts,
        "repositories": repos,
    }

    primary = bgi.render_html(payload)
    forks = bgi.render_html(payload, forks=True)

    assert "Primary GitHub Repository Inventory" in primary
    assert "docxology/primary" in primary
    assert "docxology/upstream-copy" not in primary
    assert 'data-fork="true"' not in primary
    assert "Forked GitHub Repository Archive" in forks
    assert "docxology/upstream-copy" in forks
    assert "docxology/primary" not in forks
    assert 'data-fork="true"' in forks
    assert "/js/repo-inventory.js" in primary
    assert "/js/repo-inventory.js" in forks
    assert 'http-equiv="Content-Security-Policy"' in primary
    assert 'name="referrer" content="strict-origin-when-cross-origin"' in primary
    assert '<a href="data/agent-index.json">Agent Map</a>' in primary
    assert 'http-equiv="Content-Security-Policy"' in forks
    assert '<a href="data/agent-index.json">Agent Map</a>' in forks
    assert (
        "const rows = Array.from(document.querySelectorAll('#inventoryRows tr'))"
        not in primary
    )
    assert (
        "const rows = Array.from(document.querySelectorAll('#inventoryRows tr'))"
        not in forks
    )


def test_cached_inventory_render_is_idempotent_and_check_fails_on_drift(tmp_path: Path):
    """The no-network derivative must detect every byte of page drift."""
    repos = [
        _repo("primary", fork=False),
        _repo("aii-primary", fork=False, owner="ActiveInferenceInstitute"),
        _repo("upstream-copy", fork=True),
    ]
    counts = bgi.count_repositories(repos)
    counts.update(
        {
            "primary_total": 2,
            "primary_docxology": 1,
            "primary_ActiveInferenceInstitute": 1,
            "fork_docxology": 1,
            "fork_ActiveInferenceInstitute": 0,
        }
    )
    payload = {
        "generated_at": "2026-01-03T00:00:00Z",
        "warnings": [],
        "counts": counts,
        "repositories": repos,
    }
    cache = tmp_path / "data" / "github-repositories.json"
    cache.parent.mkdir()
    _write_catalog(tmp_path, [repo for repo in repos if repo["curated"]])
    cache.write_text(json.dumps(payload), encoding="utf-8")
    primary = tmp_path / "repositories.html"
    forks = tmp_path / "repositories-forks.html"
    baseline = tmp_path / "missing-baseline.json"

    bgi.render_cached_inventory_outputs(
        json_out=cache, primary_html_out=primary, forks_html_out=forks
    )
    first = (primary.read_bytes(), forks.read_bytes())
    bgi.check_outputs(
        json_out=cache,
        primary_html_out=primary,
        forks_html_out=forks,
        baseline_path=baseline,
    )
    primary.write_text(
        primary.read_text(encoding="utf-8").replace("Agent Map", "Missing"),
        encoding="utf-8",
    )
    with pytest.raises(SystemExit, match="repositories.html is stale"):
        bgi.check_outputs(
            json_out=cache,
            primary_html_out=primary,
            forks_html_out=forks,
            baseline_path=baseline,
        )

    bgi.render_cached_inventory_outputs(
        json_out=cache, primary_html_out=primary, forks_html_out=forks
    )
    assert (primary.read_bytes(), forks.read_bytes()) == first

    broken = json.loads(cache.read_text(encoding="utf-8"))
    broken["repositories"][0]["github_node_id"] = ""
    cache.write_text(json.dumps(broken), encoding="utf-8")
    with pytest.raises(SystemExit, match="missing immutable github_id/github_node_id"):
        bgi.check_outputs(
            json_out=cache,
            primary_html_out=primary,
            forks_html_out=forks,
            baseline_path=baseline,
        )


def test_normalize_repo_retains_immutable_github_identity():
    raw = {
        "id": 12345,
        "node_id": "R_kgDOExample",
        "owner": {"login": "docxology"},
        "name": "example",
        "full_name": "docxology/example",
        "html_url": "https://github.com/docxology/example",
        "updated_at": "2026-08-25T00:00:00Z",
    }

    normalized = bgi.normalize_repo(raw, set(), "2026-08-26T00:00:00Z")

    assert normalized["github_id"] == 12345
    assert normalized["github_node_id"] == "R_kgDOExample"
    assert not bgi.is_explicitly_public(normalized)


@pytest.mark.parametrize(
    "visibility",
    [
        {"private": True, "visibility": "private"},
        {"private": False, "visibility": "internal"},
        {"private": True, "visibility": "public"},
        {"private": 0, "visibility": "public"},
        {"visibility": "public"},
        {"private": False},
    ],
)
def test_fetch_repositories_requires_explicit_public_visibility(monkeypatch, visibility):
    row = {"name": "synthetic-sensitive-row", "id": 1, **visibility}
    monkeypatch.setattr(bgi, "request_json", lambda url: [row])

    with pytest.raises(RuntimeError, match="without explicit public visibility") as exc:
        bgi.fetch_repositories("example")

    assert row["name"] not in str(exc.value)


def test_public_inventory_rejects_nonpublic_rows_before_writes(tmp_path, monkeypatch):
    public = _repo("public", fork=False)
    private = _repo("synthetic-sensitive-row", fork=True)
    private.update(private=True, visibility="private")
    payload = {"repositories": [public, private]}
    cache = tmp_path / "github-repositories.json"
    primary = tmp_path / "repositories.html"
    forks = tmp_path / "repositories-forks.html"
    outputs = {cache: json.dumps(payload), primary: "primary", forks: "forks"}
    for path, contents in outputs.items():
        path.write_text(contents, encoding="utf-8")
    monkeypatch.setattr(bgi, "JSON_OUT", cache)
    html_paths = {"primary_html_out": primary, "forks_html_out": forks}

    for operation in (
        lambda: bgi.check_outputs(json_out=cache, **html_paths),
        lambda: bgi.render_cached_inventory_outputs(json_out=cache, **html_paths),
        lambda: bgi.write_outputs(payload),
        lambda: bgi.write_cached_html_outputs(payload, **html_paths),
    ):
        with pytest.raises(SystemExit, match="without explicit public visibility") as exc:
            operation()
        assert private["name"] not in str(exc.value)

    assert {path: path.read_text(encoding="utf-8") for path in outputs} == outputs


def test_cached_render_refreshes_catalog_membership_and_rejects_stale_flags(tmp_path):
    repos = [
        _repo("newly-reviewed", fork=False),
        _repo("removed", fork=False, owner="ActiveInferenceInstitute"),
        _repo("uncataloged-fork", fork=True),
    ]
    repos[0]["curated"] = False
    payload = {
        "generated_at": "2026-01-03T00:00:00Z",
        "warnings": [],
        "counts": bgi.count_repositories(repos) | {"primary_total": 2},
        "repositories": repos,
    }
    cache = tmp_path / "data/github-repositories.json"
    cache.parent.mkdir()
    cache.write_text(json.dumps(payload), encoding="utf-8")
    _write_catalog(tmp_path, [{"owner": "DOCXOLOGY", "name": "NEWLY-REVIEWED"}])
    primary, forks = (
        tmp_path / "repositories.html",
        tmp_path / "repositories-forks.html",
    )
    kwargs = {"json_out": cache, "primary_html_out": primary, "forks_html_out": forks}
    bgi.render_cached_inventory_outputs(**kwargs)
    actual = json.loads(cache.read_text())
    assert [repo["curated"] for repo in actual["repositories"]] == [True, False, False]
    assert actual["counts"]["curated"] == 1
    assert actual["counts"]["uncataloged"] == 2
    assert actual["generated_at"] == payload["generated_at"]
    for before, after in zip(repos, actual["repositories"], strict=True):
        assert {key: value for key, value in before.items() if key != "curated"} == {
            key: value for key, value in after.items() if key != "curated"
        }
    bgi.check_outputs(**kwargs, baseline_path=tmp_path / "absent.json")
    first = (cache.read_bytes(), primary.read_bytes(), forks.read_bytes())
    bgi.render_cached_inventory_outputs(**kwargs)
    assert (cache.read_bytes(), primary.read_bytes(), forks.read_bytes()) == first
    actual["repositories"][0]["curated"] = False
    actual["counts"].update(bgi.count_repositories(actual["repositories"]))
    cache.write_text(json.dumps(actual), encoding="utf-8")
    bgi.write_cached_html_outputs(
        actual, primary_html_out=primary, forks_html_out=forks
    )
    with pytest.raises(SystemExit, match="curated membership is stale"):
        bgi.check_outputs(**kwargs, baseline_path=tmp_path / "absent.json")
