"""The social poster previews locally and stays dry until explicitly sent."""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402, F401

import post_social  # noqa: E402


def _bundle(
    tmp_path: Path,
    text: str = "Demo post text",
    *,
    hashtags: list[str] | None = None,
    links: dict | None = None,
) -> Path:
    images = tmp_path / "images"
    images.mkdir()
    cover = images / "cover.webp"
    cover.write_bytes(b"RIFF-webp-placeholder")
    payload = {
        "work": {"citation_key": "demo", "title": "Demo Work"},
        "links": (
            links
            if links is not None
            else {
                "work_page": "https://danielarifriedman.com/works/demo.html",
                "codebase": None,
                "pdf": None,
            }
        ),
        "social": {
            "platforms": {
                "bluesky": text,
                "mastodon": text,
                "linkedin": text,
                "x": text,
            },
            "short_post": text,
            "post": text,
            "alt_text": "A diagram of the demo",
            "hashtags": hashtags if hashtags is not None else ["demo"],
        },
        "media": {
            "attachments": [],
            "cover": {"path": "images/cover.webp", "alt": "Cover alt"},
            "highlights": [],
        },
    }
    path = tmp_path / "bundle.json"
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def _no_network(*args, **kwargs):
    pytest.fail("the social poster must not touch the network here")


def test_dry_run_prints_text_attachments_and_alt_text(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", _no_network)
    path = _bundle(tmp_path)

    code = post_social.main(
        ["--work", "demo", "--bundle", str(path), "--platform", "bsky"]
    )

    assert code == 0
    out = capsys.readouterr().out
    assert "Demo post text" in out
    assert str((tmp_path / "images" / "cover.webp").resolve()) in out
    assert "Cover alt" in out
    assert "A diagram of the demo" in out
    assert "300" in out
    assert "https://danielarifriedman.com/works/demo.html" in out
    assert "dry-run" in out


def test_bluesky_rejects_text_over_300_characters_before_network(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.setenv("BSKY_HANDLE", "example.test")
    monkeypatch.setenv("BSKY_APP_PASSWORD", "app-password")
    monkeypatch.setattr(urllib.request, "urlopen", _no_network)
    path = _bundle(tmp_path, text="x" * 320)

    code = post_social.main(
        [
            "--work",
            "demo",
            "--bundle",
            str(path),
            "--platform",
            "bsky",
            "--send",
        ]
    )

    assert code == 1
    err = capsys.readouterr().err
    assert "300" in err
    assert "bsky" in err


def test_send_without_credentials_exits_two_before_network(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.delenv("BSKY_HANDLE", raising=False)
    monkeypatch.delenv("BSKY_APP_PASSWORD", raising=False)
    monkeypatch.setattr(urllib.request, "urlopen", _no_network)
    path = _bundle(tmp_path)

    code = post_social.main(
        [
            "--work",
            "demo",
            "--bundle",
            str(path),
            "--platform",
            "bsky",
            "--send",
        ]
    )

    assert code == 2
    err = capsys.readouterr().err
    assert "BSKY_HANDLE" in err
    assert "BSKY_APP_PASSWORD" in err


def test_linkedin_and_x_get_manual_instructions_without_network(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.setattr(urllib.request, "urlopen", _no_network)
    path = _bundle(tmp_path)

    for platform in ("linkedin", "x"):
        code = post_social.main(
            [
                "--work",
                "demo",
                "--bundle",
                str(path),
                "--platform",
                platform,
                "--send",
            ]
        )
        assert code == 0

    out = capsys.readouterr().out
    assert "linkedin.com" in out
    assert "https://danielarifriedman.com/works/demo.html" in out
    assert "twitter.com/intent/tweet" in out
    assert "mode: manual" in out


def test_list_reports_work_keys_and_platforms(tmp_path, capsys):
    path = _bundle(tmp_path)

    code = post_social.main(["--list", "--bundle", str(path)])

    assert code == 0
    out = capsys.readouterr().out
    assert "demo" in out
    assert "bsky" in out
    assert "mastodon" in out


def test_check_omits_hashtags_instead_of_failing_near_limit(tmp_path, capsys):
    base = "x" * 297
    path = _bundle(
        tmp_path,
        text=base,
        hashtags=["#one", "#two", "#three", "#four"],
        links={"work_page": None, "codebase": None, "pdf": None},
    )

    code = post_social.main(
        ["--work", "demo", "--bundle", str(path), "--platform", "bsky", "--check"]
    )

    assert code == 0
    out = capsys.readouterr().out
    assert "length: 297" in out
    assert "text: ok" in out
    assert "#one" not in out
    assert "check: ok" in out


def test_dry_run_describes_per_image_alt_mapping(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", _no_network)
    path = _bundle(tmp_path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["social"]["alt_text"] = {"images/cover.webp": "Mapped cover alt"}
    path.write_text(json.dumps(payload), encoding="utf-8")

    code = post_social.main(
        ["--work", "demo", "--bundle", str(path), "--platform", "bsky"]
    )

    assert code == 0
    out = capsys.readouterr().out
    assert "alt_text: per-image alt text below" in out
