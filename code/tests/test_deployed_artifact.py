"""Real HTTP checks for deployment hashes, HEAD contracts and failure scope."""

from __future__ import annotations

from functools import partial
import hashlib
from http.server import (
    BaseHTTPRequestHandler,
    SimpleHTTPRequestHandler,
    ThreadingHTTPServer,
)
import json
import shlex
from pathlib import Path
import sys
import subprocess
import threading
import time

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402,F401
import verify_deployed_artifact as verifier  # noqa: E402


RESEARCH_DESK_TARGETS = (
    "collections.html",
    "trails.html",
    "research-map.html",
    "lab.html",
    "css/research-tools.css",
    "js/collections.js",
    "js/research-map.js",
    "js/probability-lab.js",
    "data/collection-catalog.json",
    "data/research-map.json",
    "data/research-trails.json",
)


@pytest.fixture
def deployed(tmp_path):
    files = []
    for path in sorted(
        verifier.CRITICAL_PATHS | {"works/example.html", "papers/example/source.pdf"}
    ):
        body = b"%PDF-1.4\nsource" if path.endswith(".pdf") else path.encode()
        dest = tmp_path / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
        files.append(
            {
                "path": path,
                "bytes": len(body),
                "sha256": hashlib.sha256(body).hexdigest(),
            }
        )
    manifest = {"source_commit_at_generation": "a" * 40, "included_files": files}
    manifest_path = tmp_path / verifier.MANIFEST_PATH
    manifest_path.write_text(json.dumps(manifest))

    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *_):
            pass

    server = ThreadingHTTPServer(
        ("127.0.0.1", 0), partial(QuietHandler, directory=str(tmp_path))
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield tmp_path, manifest_path, f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def test_actual_deployment_hashes_and_pdf_head_pass(deployed):
    _, manifest_path, origin = deployed
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert receipt["overall_ok"]
    assert receipt["source_commit"] == "b" * 40
    assert receipt["source_payload_commit"] == "a" * 40
    assert receipt["scope"]["paper_pdf_heads"] == 1
    assert receipt["scope"]["media_pdf_heads"] == 0
    assert receipt["scope"]["media_pdf_hashes"] == 0
    assert receipt["scope"]["full_release_attestation"] is False
    assert receipt["passing"] == receipt["checked"]


def test_generated_research_outputs_and_budgeted_runtimes_enter_acceptance(deployed):
    import audit_assets
    import build_generated_manifest

    _, manifest_path, _ = deployed
    artifact = next(
        item
        for item in build_generated_manifest.ARTIFACTS
        if "code/orchestrators/build_research_tools.py" in shlex.split(item["command"])
    )
    expected = set(artifact["outputs"]) | {
        pattern
        for category, pattern, _ in audit_assets.PATTERNS
        if category == "research-runtime"
    }
    manifest = json.loads(manifest_path.read_text())
    known = {item["path"] for item in manifest["included_files"]}
    manifest["included_files"].extend(
        {"path": path, "bytes": 1, "sha256": "a" * 64} for path in expected - known
    )
    planned, _, _ = verifier.acceptance_plan(manifest)
    assert expected <= {item["path"] for item in planned}


def test_changed_live_work_is_a_failure(deployed):
    root, manifest_path, origin = deployed
    (root / "works/example.html").write_text("stale content")
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert not receipt["overall_ok"]
    failed = [row["path"] for row in receipt["results"] if not row["ok"]]
    assert failed == ["works/example.html"]


def test_full_text_requires_an_exact_live_hash(deployed):
    root, manifest_path, origin = deployed
    path = "papers/example/full_text.md"
    item = {"path": path, "bytes": 4, "sha256": hashlib.sha256(b"text").hexdigest()}
    (root / path).write_bytes(b"test")
    manifest = json.loads(manifest_path.read_text())
    manifest["included_files"].append(item)
    manifest_path.write_text(json.dumps(manifest))
    receipt = verifier.check_deployment(
        manifest_path, commit="a" * 40, attempts=1, origin=origin
    )
    assert receipt["scope"]["full_text_hashes"] == 1
    assert not receipt["overall_ok"]
    assert [row["path"] for row in receipt["results"] if not row["ok"]] == [path]


def test_year_archives_and_software_detail_pages_enter_acceptance(deployed):
    _, manifest_path, _ = deployed
    manifest = json.loads(manifest_path.read_text())
    pages = {"works/years/index.html", "works/years/2026.html", "software/docxology--example.html"}
    manifest["included_files"].extend({"path": path, "bytes": 1, "sha256": "a" * 64} for path in pages)
    planned, _, _ = verifier.acceptance_plan(manifest)
    assert pages | {"sitemap.xml"} <= {item["path"] for item in planned}


@pytest.mark.parametrize("target", RESEARCH_DESK_TARGETS)
def test_changed_research_desk_asset_fails_live_acceptance(deployed, target):
    root, manifest_path, origin = deployed
    manifest = json.loads(manifest_path.read_text())
    body = b"original research desk asset"
    manifest["included_files"] = [
        item for item in manifest["included_files"] if item["path"] != target
    ]
    manifest["included_files"].append(
        {"path": target, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
    )
    manifest_path.write_text(json.dumps(manifest))
    path = root / target
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"stale deployed asset")
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert receipt["overall_ok"] is False
    assert [row["path"] for row in receipt["results"] if not row["ok"]] == [target]


def test_missing_pdf_is_a_failure(deployed):
    root, manifest_path, origin = deployed
    (root / "papers/example/source.pdf").unlink()
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert not receipt["overall_ok"]
    assert any(
        row["method"] == "HEAD" and row["status"] == 404 for row in receipt["results"]
    )


def test_stale_manifest_retry_receipt_counts_every_actual_request(
    deployed, monkeypatch
):
    _, manifest_path, origin = deployed
    original = manifest_path.read_bytes()
    real_fetch = verifier.fetch
    request_count = 0

    def serve_stale(path, **kwargs):
        nonlocal request_count
        request_count += 1
        # Expected bytes have already been read; simulate a stale CDN using a
        # real HTTP response whose JSON differs only in insignificant whitespace.
        manifest_path.write_bytes(original + b"\n")
        return real_fetch(path, **kwargs)

    monkeypatch.setattr(verifier, "fetch", serve_stale)
    try:
        receipt = verifier.check_deployment(
            manifest_path, commit="b" * 40, attempts=3, interval=0, origin=origin
        )
        assert not receipt["overall_ok"]
        assert (
            receipt["attempts"] == receipt["requests_attempted"] == request_count == 3
        )
        assert receipt["checked"] == 1
        assert receipt["results"][0]["status"] == 200
        assert not receipt["results"][0]["hash_matches"]
    finally:
        manifest_path.write_bytes(original)


def test_missing_critical_assets_and_duplicate_paths_fail_closed():
    with pytest.raises(ValueError, match="missing critical"):
        verifier.acceptance_plan({"included_files": []})
    with pytest.raises(ValueError, match="duplicate"):
        verifier.acceptance_plan(
            {"included_files": [{"path": "index.html"}, {"path": "index.html"}]}
        )


@pytest.mark.parametrize(
    "path",
    [
        "../private",
        "/private",
        "https://other.invalid/file",
        "a\\b",
        "a?token=x",
        "a#b",
        "a//b",
    ],
)
def test_external_or_escaping_artifact_paths_rejected(path):
    with pytest.raises(ValueError):
        verifier.public_url(path)


def test_dirty_manifest_cannot_claim_committed_candidate(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    path = tmp_path / verifier.MANIFEST_PATH
    path.parent.mkdir(parents=True)
    path.write_text('{"source_commit_at_generation":"' + "a" * 40 + '"}')
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "-c",
            "core.fsmonitor=false",
            "commit",
            "-qm",
            "candidate",
        ],
        cwd=tmp_path,
        check=True,
    )
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=tmp_path, text=True
    ).strip()
    verifier.require_committed_manifest(tmp_path, commit)
    path.write_text(path.read_text() + "\n")
    with pytest.raises(ValueError, match="bytes differ"):
        verifier.require_committed_manifest(tmp_path, commit)


def test_actual_slow_drip_body_has_total_request_deadline():
    class SlowBody(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length", "20")
            self.end_headers()
            try:
                for _ in range(20):
                    self.wfile.write(b"x")
                    self.wfile.flush()
                    time.sleep(0.05)
            except BrokenPipeError, ConnectionResetError:
                pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), SlowBody)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        started = time.monotonic()
        result = verifier.fetch(
            "slow.txt", origin=f"http://127.0.0.1:{server.server_port}/", timeout=0.2
        )
        assert not result["ok"]
        assert "timed out" in result["error"].lower()
        assert time.monotonic() - started < 2
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def test_whole_acceptance_deadline_stops_queued_requests_and_retries(
    deployed, monkeypatch
):
    """Test queue/retry policy with a controlled owning-module clock.

    Real HTTP/hash contracts and slow-drip process deadlines are exercised
    separately above. Host scheduling must not determine how many requests
    this orchestration test starts before its 250 ms logical deadline.
    """
    _, manifest_path, origin = deployed
    requests = []

    class Clock:
        now = 0.0

        def monotonic(self):
            return self.now

        def sleep(self, _seconds):
            raise AssertionError(
                "An exhausted acceptance deadline must not sleep or retry"
            )

    clock = Clock()

    def scripted_request(item, *, head=False, origin, timeout):
        requests.append(item["path"])
        if item["path"] == verifier.MANIFEST_PATH:
            assert timeout == pytest.approx(0.25)
            clock.now = 0.01
            return {
                "path": item["path"],
                "method": "GET",
                "ok": True,
                "attempted": True,
            }
        assert timeout == pytest.approx(0.24)
        clock.now = 0.26
        return {
            "path": item["path"],
            "method": "HEAD" if head else "GET",
            "ok": False,
            "attempted": True,
            "error": "Scripted request deadline exhaustion",
        }

    # Replace the owning module's reference, not global time.monotonic used
    # by the HTTP fixture, pytest, or executor scheduling.
    monkeypatch.setattr(verifier, "time", clock)
    monkeypatch.setattr(verifier, "verify_file", scripted_request)
    receipt = verifier.check_deployment(
        manifest_path,
        commit="b" * 40,
        attempts=6,
        interval=60,
        timeout=20,
        workers=1,
        max_duration=0.25,
        origin=origin,
    )
    assert not receipt["overall_ok"]
    assert receipt["deadline_exhausted"]
    assert receipt["attempts"] == 1
    assert receipt["requests_attempted"] == len(requests) == 2
    assert receipt["duration_ms"] == 260
    assert requests[0] == verifier.MANIFEST_PATH
    assert (
        sum(not result["attempted"] for result in receipt["results"])
        == receipt["checked"] - 2
    )
    assert all(
        "deadline" in result["error"].lower()
        for result in receipt["results"]
        if not result["attempted"]
    )


def projected_pdf(deployed):
    root, manifest_path, _ = deployed
    manifest = json.loads(manifest_path.read_text())
    source = next(
        row for row in manifest["included_files"] if row["path"].endswith(".pdf")
    )
    alias = f"works/{source['sha256']}.pdf"
    (root / alias).write_bytes((root / source["path"]).read_bytes())
    manifest["included_files"].append({**source, "path": alias})
    manifest["projected_scholar_pdfs"] = [
        {**source, "path": alias, "source_path": source["path"]}
    ]
    manifest_path.write_text(json.dumps(manifest))
    return alias


def test_media_only_manifest_accepts_scholar_alias_without_paper_pdf(deployed, monkeypatch):
    root, manifest_path, origin = deployed
    manifest = json.loads(manifest_path.read_text())
    source = next(
        row for row in manifest["included_files"] if row["path"].endswith(".pdf")
    )
    alias = f"works/{source['sha256']}.pdf"
    (root / alias).write_bytes((root / source["path"]).read_bytes())
    manifest["included_files"] = [
        row for row in manifest["included_files"] if row["path"] != source["path"]
    ]
    manifest["included_files"].append({**source, "path": alias})
    manifest["projected_scholar_pdfs"] = [
        {**source, "path": alias, "source_path": source["path"]}
    ]
    manifest["media_plane"] = {
        "base_url": "https://media.example.test",
        "files": [source],
    }
    manifest_path.write_text(json.dumps(manifest))
    monkeypatch.setattr(
        verifier, "media_acceptance_plan", lambda _manifest: ("", [], [])
    )
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert receipt["overall_ok"]
    assert receipt["scope"]["paper_pdf_heads"] == 0
    assert receipt["scope"]["media_pdf_heads"] == 0
    assert receipt["scope"]["media_pdf_hashes"] == 0
    assert receipt["scope"]["scholar_pdf_hashes"] == 1


def test_media_acceptance_plan_heads_every_pdf_and_samples_three():
    manifest = {
        "media_plane": {
            "base_url": "https://media.example.test",
            "files": [
                {
                    "path": f"papers/example/{index}.pdf",
                    "bytes": index + 1,
                    "sha256": f"{index:064x}",
                }
                for index in range(5)
            ],
        }
    }
    origin, heads, samples = verifier.media_acceptance_plan(manifest)
    assert origin == "https://media.example.test/"
    assert [item["path"] for item in heads] == [
        "papers/example/0.pdf",
        "papers/example/1.pdf",
        "papers/example/2.pdf",
        "papers/example/3.pdf",
        "papers/example/4.pdf",
    ]
    assert [item["path"] for item in samples] == [
        "papers/example/0.pdf",
        "papers/example/2.pdf",
        "papers/example/4.pdf",
    ]


@pytest.mark.parametrize(
    "manifest",
    [{}, {"media_plane": None}, {"media_plane": {"files": []}}],
)
def test_empty_media_plane_has_no_head_plan(manifest):
    assert verifier.media_acceptance_plan(manifest) == ("", [], [])


def test_check_deployment_requests_every_media_head_and_three_hashes(
    deployed, monkeypatch
):
    _, manifest_path, _ = deployed
    manifest = json.loads(manifest_path.read_text())
    media_files = [
        {
            "path": f"papers/media/{index}.pdf",
            "bytes": index + 1,
            "sha256": f"{index:064x}",
        }
        for index in range(7)
    ]
    manifest["media_plane"] = {
        "base_url": "https://media.example.test",
        "files": media_files,
    }
    manifest_path.write_text(json.dumps(manifest))
    calls = []

    def scripted(item, *, head=False, origin, timeout):
        calls.append(
            {
                "path": item["path"],
                "method": "HEAD" if head else "GET",
                "origin": origin,
                "bytes": item.get("bytes"),
            }
        )
        return {
            "path": item["path"],
            "method": "HEAD" if head else "GET",
            "ok": True,
            "attempted": True,
        }

    monkeypatch.setattr(verifier, "verify_file", scripted)
    receipt = verifier.check_deployment(
        manifest_path,
        commit="b" * 40,
        attempts=1,
        origin="http://origin.example.test/",
    )

    media_calls = [
        call
        for call in calls
        if call["origin"] == "https://media.example.test/"
    ]
    heads = [call for call in media_calls if call["method"] == "HEAD"]
    gets = [call for call in media_calls if call["method"] == "GET"]
    assert sorted(call["path"] for call in heads) == sorted(
        item["path"] for item in media_files
    )
    assert sorted(call["path"] for call in gets) == [
        "papers/media/0.pdf",
        "papers/media/3.pdf",
        "papers/media/6.pdf",
    ]
    assert sorted((call["path"], call["bytes"]) for call in heads) == sorted(
        (item["path"], item["bytes"]) for item in media_files
    )
    assert receipt["scope"]["media_pdf_heads"] == 7
    assert receipt["scope"]["media_pdf_hashes"] == 3
    assert receipt["overall_ok"]


def test_media_only_manifest_checks_media_heads_without_local_pdfs(
    deployed, monkeypatch
):
    _, manifest_path, _ = deployed
    manifest = json.loads(manifest_path.read_text())
    manifest["included_files"] = [
        row
        for row in manifest["included_files"]
        if not row["path"].startswith("papers/")
    ]
    manifest["projected_scholar_pdfs"] = []
    manifest["media_plane"] = {
        "base_url": "https://media.example.test",
        "files": [
            {
                "path": f"papers/media/{index}.pdf",
                "bytes": index + 1,
                "sha256": f"{index:064x}",
            }
            for index in range(4)
        ],
    }
    manifest_path.write_text(json.dumps(manifest))

    def scripted(item, *, head=False, origin, timeout):
        return {
            "path": item["path"],
            "method": "HEAD" if head else "GET",
            "ok": True,
            "attempted": True,
        }

    monkeypatch.setattr(verifier, "verify_file", scripted)
    receipt = verifier.check_deployment(
        manifest_path,
        commit="b" * 40,
        attempts=1,
        origin="http://origin.example.test/",
    )
    assert receipt["overall_ok"]
    assert receipt["scope"]["paper_pdf_heads"] == 0
    assert receipt["scope"]["media_pdf_heads"] == 4
    assert receipt["scope"]["media_pdf_hashes"] == 3


def test_media_pdf_head_requires_status_pdf_type_and_exact_length(
    deployed, monkeypatch
):
    root, manifest_path, origin = deployed
    item = next(
        row
        for row in json.loads(manifest_path.read_text())["included_files"]
        if row["path"].endswith(".pdf")
    )
    passing = verifier.verify_file(item, head=True, origin=origin)
    assert passing["ok"] and passing["status"] == 200
    assert passing["length_matches"] and passing["type_matches"]

    wrong_length = verifier.verify_file(
        {**item, "bytes": item["bytes"] + 1}, head=True, origin=origin
    )
    assert wrong_length["ok"] is False
    assert wrong_length["length_matches"] is False

    monkeypatch.setattr(
        SimpleHTTPRequestHandler,
        "extensions_map",
        {**SimpleHTTPRequestHandler.extensions_map, ".pdf": "text/plain"},
    )
    wrong_type = verifier.verify_file(item, head=True, origin=origin)
    assert wrong_type["ok"] is False
    assert wrong_type["type_matches"] is False

    (root / item["path"]).unlink()
    missing = verifier.verify_file(item, head=True, origin=origin)
    assert missing["status"] == 404
    assert missing["ok"] is False


def test_all_scholar_aliases_have_required_live_byte_acceptance(deployed):
    alias = projected_pdf(deployed)
    _, manifest_path, origin = deployed
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert receipt["overall_ok"]
    assert receipt["scope"]["scholar_pdf_hashes"] == 1
    assert receipt["scope"]["sample_pdf_hashes"] == 1
    checks = [row for row in receipt["results"] if row["path"] == alias]
    assert (
        len(checks) == 1 and checks[0]["method"] == "GET" and checks[0]["hash_matches"]
    )


@pytest.mark.parametrize("missing", [False, True])
def test_stale_or_missing_scholar_alias_fails_actual_http_acceptance(deployed, missing):
    alias = projected_pdf(deployed)
    root, manifest_path, origin = deployed
    target = root / alias
    if missing:
        target.unlink()
    else:
        body = target.read_bytes()
        target.write_bytes(body[:-1] + b"x")
    receipt = verifier.check_deployment(
        manifest_path, commit="b" * 40, attempts=1, origin=origin
    )
    assert not receipt["overall_ok"]
    assert [row["path"] for row in receipt["results"] if not row["ok"]] == [alias]


@pytest.mark.parametrize(
    "mutation",
    [
        "missing_alias",
        "missing_original",
        "wrong_bytes",
        "wrong_hash",
        "duplicate",
        "unknown_alias",
        "wrong_shape",
    ],
)
def test_scholar_acceptance_requires_exact_manifest_copy_contract(deployed, mutation):
    alias = projected_pdf(deployed)
    _, manifest_path, _ = deployed
    manifest = json.loads(manifest_path.read_text())
    record = manifest["projected_scholar_pdfs"][0]
    if mutation in {"missing_alias", "missing_original"}:
        remove = alias if mutation == "missing_alias" else record["source_path"]
        manifest["included_files"] = [
            row for row in manifest["included_files"] if row["path"] != remove
        ]
    elif mutation == "wrong_bytes":
        record["bytes"] += 1
    elif mutation == "wrong_hash":
        record["sha256"] = "c" * 64
    elif mutation == "duplicate":
        manifest["projected_scholar_pdfs"].append(dict(record))
    elif mutation == "unknown_alias":
        manifest["projected_scholar_pdfs"] = []
    else:
        manifest["projected_scholar_pdfs"] = {}
    with pytest.raises(ValueError, match="Scholar"):
        verifier.acceptance_plan(manifest)


def test_scholar_pdf_requires_pdf_response_type(deployed, monkeypatch):
    alias = projected_pdf(deployed)
    _, manifest_path, origin = deployed
    item = next(
        row
        for row in json.loads(manifest_path.read_text())["included_files"]
        if row["path"] == alias
    )
    monkeypatch.setattr(
        SimpleHTTPRequestHandler,
        "extensions_map",
        {**SimpleHTTPRequestHandler.extensions_map, ".pdf": "text/plain"},
    )
    result = verifier.verify_file(item, origin=origin)
    assert result["hash_matches"]
    assert result["content_type"] == "text/plain"
    assert result["ok"] is False
