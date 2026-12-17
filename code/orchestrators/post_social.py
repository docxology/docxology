#!/usr/bin/env python3
"""Turn a generated paper bundle into a ready-to-post social update.

Dry-run is the default: it prints the platform text, character count, media
paths, alt text, and copy/intent instructions without touching the network.
``--send`` posts only to Bluesky or Mastodon. LinkedIn and X stay manual and
never make a network request. Credentials come from the environment, are
validated before any network call, and are never printed.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import mimetypes
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402,F401

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BUNDLES = REPO_ROOT / "data" / "social-bundles.json"
PAPERS_DIR = REPO_ROOT / "papers"
BUNDLES_SCHEMA = "SocialBundles.v1"

PLATFORMS = ("bsky", "mastodon", "linkedin", "x")
PLATFORM_ALIASES = {
    "bsky": "bsky",
    "bluesky": "bsky",
    "mastodon": "mastodon",
    "linkedin": "linkedin",
    "x": "x",
}
PLATFORM_LABELS = {
    "bsky": "Bluesky",
    "mastodon": "Mastodon",
    "linkedin": "LinkedIn",
    "x": "X",
}
BUNDLE_PLATFORM_KEYS = {
    "bsky": ("bluesky", "bsky"),
    "mastodon": ("mastodon",),
    "linkedin": ("linkedin",),
    "x": ("x", "twitter"),
}
LIMITS = {"bsky": 300, "mastodon": 500, "linkedin": 3000, "x": 280}
SEND_PLATFORMS = ("bsky", "mastodon")
MANUAL_PLATFORMS = ("linkedin", "x")
ENV_REQUIRED = {
    "bsky": ("BSKY_HANDLE", "BSKY_APP_PASSWORD"),
    "mastodon": ("MASTODON_INSTANCE", "MASTODON_TOKEN"),
}
LINK_KEYS = ("work_page", "codebase", "pdf")
MAX_MEDIA = 4
TIMEOUT = 20
DEFAULT_PDS = "https://bsky.social"
BODY_PREVIEW = 800
_TID_ALPHABET = "234567abcdefghijklmnopqrstuvwxyz"


class SocialError(RuntimeError):
    """A user-facing bundle, configuration, or delivery problem."""


@dataclass(frozen=True)
class Bundle:
    key: str
    path: Path
    data: dict


def dig(mapping, *keys, default=None):
    """Read a nested dict path without inventing absent values."""
    current = mapping
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current


def work_title(bundle: Bundle) -> str:
    title = dig(bundle.data, "work", "title")
    return title if isinstance(title, str) and title.strip() else "(untitled)"


def bundle_alt_text(bundle: Bundle) -> str:
    alt = dig(bundle.data, "social", "alt_text")
    return alt.strip() if isinstance(alt, str) and alt.strip() else ""


def alt_text_label(bundle: Bundle) -> str:
    alt = dig(bundle.data, "social", "alt_text")
    if isinstance(alt, dict) and alt:
        return "per-image alt text below"
    return bundle_alt_text(bundle) or "(none)"


def read_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SocialError(f"bundle file not found: {path}") from None
    except OSError as exc:
        raise SocialError(f"cannot read {path}: {exc.strerror}") from None
    except json.JSONDecodeError as exc:
        raise SocialError(f"{path}: invalid JSON ({exc})") from None


def make_bundle(key: str, raw: object, path: Path) -> Bundle:
    if not isinstance(raw, dict):
        raise SocialError(f"{path}: bundle {key!r} must be a JSON object")
    return Bundle(key=key, path=path, data=raw)


def split_payload(payload: object, path: Path) -> dict[str, Bundle]:
    if not isinstance(payload, dict):
        raise SocialError(f"{path}: expected a JSON object")
    wrapped = payload.get("bundles")
    if wrapped is not None:
        schema = payload.get("schema")
        if schema is not None and schema != BUNDLES_SCHEMA:
            raise SocialError(
                f"{path}: unsupported schema {schema!r}; expected {BUNDLES_SCHEMA}"
            )
        if not isinstance(wrapped, dict):
            raise SocialError(f"{path}: 'bundles' must be keyed by citation_key")
        return {
            str(key): make_bundle(str(key), value, path)
            for key, value in wrapped.items()
        }
    citation_key = dig(payload, "work", "citation_key")
    key = citation_key.strip() if isinstance(citation_key, str) else path.parent.name
    if not key:
        raise SocialError(f"{path}: bundle has no work.citation_key")
    return {key: make_bundle(key, payload, path)}


def merge_bundles(target: dict[str, Bundle], found: dict[str, Bundle]) -> None:
    for key, bundle in found.items():
        if key in target:
            raise SocialError(
                f"duplicate social bundle for {key!r}: "
                f"{target[key].path} and {bundle.path}"
            )
        target[key] = bundle


def load_bundles(bundle_path: Path | None = None) -> dict[str, Bundle]:
    """Load data/social-bundles.json, one --bundle file, or papers/*/bundle.json."""
    path = Path(bundle_path).expanduser() if bundle_path else DEFAULT_BUNDLES
    path = path.resolve()
    if path.exists():
        return split_payload(read_json(path), path)
    if bundle_path:
        raise SocialError(f"bundle file not found: {path}")
    bundles: dict[str, Bundle] = {}
    candidates = [*PAPERS_DIR.glob("*/bundle.json"), *PAPERS_DIR.glob("*/social/*.json")]
    for candidate in sorted(candidates):
        merge_bundles(bundles, split_payload(read_json(candidate), candidate.resolve()))
    return bundles


def select_bundle(bundles: dict[str, Bundle], work: str) -> Bundle:
    if work in bundles:
        return bundles[work]
    lowered = {key.lower(): key for key in bundles}
    if work.lower() in lowered:
        return bundles[lowered[work.lower()]]
    available = ", ".join(sorted(bundles)) or "(none)"
    raise SocialError(f"unknown work {work!r}; available bundles: {available}")


def platform_text(bundle: Bundle, platform: str) -> str | None:
    social = dig(bundle.data, "social")
    if not isinstance(social, dict):
        return None
    platforms = social.get("platforms")
    if isinstance(platforms, dict):
        for key in BUNDLE_PLATFORM_KEYS[platform]:
            entry = platforms.get(key)
            if isinstance(entry, str) and entry.strip():
                return entry.strip()
            if isinstance(entry, dict):
                for field in ("text", "post", "short_post"):
                    value = entry.get(field)
                    if isinstance(value, str) and value.strip():
                        return value.strip()
    for field in ("post", "short_post"):
        value = social.get(field)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return None


def available_platforms(bundle: Bundle) -> list[str]:
    return [platform for platform in PLATFORMS if platform_text(bundle, platform)]


def bundle_hashtags(bundle: Bundle) -> list[str]:
    raw = dig(bundle.data, "social", "hashtags")
    if isinstance(raw, str):
        raw = raw.replace(",", " ").split()
    if not isinstance(raw, list):
        return []
    tags: list[str] = []
    for item in raw:
        if not isinstance(item, str):
            continue
        token = item.strip()
        if not token or any(character.isspace() for character in token):
            continue
        if not token.startswith("#"):
            token = "#" + token
        if token not in tags:
            tags.append(token)
    return tags


def bundle_links(bundle: Bundle) -> list[tuple[str, str]]:
    links = dig(bundle.data, "links")
    if not isinstance(links, dict):
        return []
    rows: list[tuple[str, str]] = []
    for name in LINK_KEYS:
        value = links.get(name)
        if value is None:
            continue
        if not isinstance(value, str):
            raise SocialError(f"links.{name} must be a string or null")
        if not value.strip():
            continue
        rows.append((name, value.strip()))
    return rows


def primary_link(bundle: Bundle) -> str | None:
    rows = dict(bundle_links(bundle))
    for name in ("work_page", "pdf", "codebase"):
        if name in rows:
            return rows[name]
    return None


def link_problems(bundle: Bundle) -> list[str]:
    try:
        rows = bundle_links(bundle)
    except SocialError as exc:
        return [str(exc)]
    problems: list[str] = []
    for name, value in rows:
        parts = urllib.parse.urlsplit(value)
        if parts.scheme not in ("http", "https") or not parts.netloc:
            problems.append(f"links.{name} is not an http(s) URL: {value}")
    return problems


def compose_text(bundle: Bundle, platform: str) -> str:
    """Platform text plus optional link/hashtags, each only when it fits."""
    base = platform_text(bundle, platform)
    if base is None:
        raise SocialError(
            f"bundle {bundle.key!r} has no {platform} text; "
            f"add social.platforms.{BUNDLE_PLATFORM_KEYS[platform][0]}, "
            "social.post, or social.short_post"
        )
    limit = LIMITS[platform]
    text = base
    link = primary_link(bundle)
    if link and link not in text:
        candidate = f"{text}\n\n{link}"
        if len(candidate) <= limit:
            text = candidate
    missing_tags = [tag for tag in bundle_hashtags(bundle) if tag not in text]
    if missing_tags:
        candidate = f"{text}\n\n{' '.join(missing_tags)}"
        if len(candidate) <= limit:
            text = candidate
    return text


def resolve_media_path(raw: str, bundle_path: Path) -> Path:
    candidate = Path(raw).expanduser()
    if candidate.is_absolute():
        return candidate
    for base in (bundle_path.parent, REPO_ROOT):
        resolved = base / candidate
        if resolved.exists():
            return resolved.resolve()
    if raw.startswith(("papers/", "data/", "assets/", "art/", "images/", "store/")):
        return (REPO_ROOT / candidate).resolve()
    return (bundle_path.parent / candidate).resolve()


def media_items(bundle: Bundle) -> list[dict]:
    """Cover first, then highlights, then explicit attachments; four images max."""
    fallback_alt = bundle_alt_text(bundle)
    alt_map = dig(bundle.data, "social", "alt_text")
    if not isinstance(alt_map, dict):
        alt_map = {}
    items: list[dict] = []

    def add(raw_path, alt) -> None:
        if not isinstance(raw_path, str) or not raw_path.strip():
            return
        path = resolve_media_path(raw_path.strip(), bundle.path)
        if any(item["path"] == path for item in items):
            return
        alt_text = alt.strip() if isinstance(alt, str) and alt.strip() else ""
        if not alt_text:
            mapped = alt_map.get(raw_path.strip())
            alt_text = mapped.strip() if isinstance(mapped, str) else ""
        if not alt_text:
            alt_text = fallback_alt
        items.append({"path": path, "alt": alt_text})

    cover = dig(bundle.data, "media", "cover")
    if isinstance(cover, dict):
        add(cover.get("path") or cover.get("file"), cover.get("alt"))
    elif isinstance(cover, str):
        add(cover, None)

    highlights = dig(bundle.data, "media", "highlights")
    if isinstance(highlights, list):
        for entry in highlights[:MAX_MEDIA]:
            if isinstance(entry, str):
                add(entry, None)
            elif isinstance(entry, dict):
                add(entry.get("path") or entry.get("file"), entry.get("alt"))

    attachments = dig(bundle.data, "media", "attachments")
    if isinstance(attachments, list):
        for entry in attachments[:MAX_MEDIA]:
            if isinstance(entry, str):
                add(entry, None)
            elif isinstance(entry, dict):
                add(entry.get("path") or entry.get("file"), entry.get("alt"))

    return items[:MAX_MEDIA]


def print_links(bundle: Bundle) -> None:
    links = dig(bundle.data, "links")
    print("links:")
    for name in LINK_KEYS:
        value = links.get(name) if isinstance(links, dict) else None
        if value is None or (isinstance(value, str) and not value.strip()):
            print(f"- {name}: (null, omitted)")
        else:
            print(f"- {name}: {value}")


def print_media(bundle: Bundle) -> None:
    media = media_items(bundle)
    print("attachments:")
    if not media:
        print("- (none)")
        return
    for item in media:
        marker = "" if item["path"].exists() else " [missing]"
        print(f"- {item['path']}{marker}")
        print(f"  alt: {item['alt'] or '(none)'}")


def print_post(bundle: Bundle, platform: str, text: str) -> None:
    limit = LIMITS[platform]
    print(f"platform: {platform} ({PLATFORM_LABELS[platform]})")
    print(f"limit: {limit}")
    print(f"length: {len(text)}")
    if len(text) > limit:
        print(f"status: TOO LONG by {len(text) - limit}")
    else:
        print("status: ok")
    print("text:")
    print(text)
    print(f"alt_text: {alt_text_label(bundle)}")
    print_media(bundle)
    print_links(bundle)


def print_intent(platform: str) -> None:
    if platform == "bsky":
        print(
            "intent: auto-post ready. Review text, links, and alt text; then rerun "
            "with --platform bsky --send. Requires BSKY_HANDLE, "
            "BSKY_APP_PASSWORD, and optional BSKY_PDS."
        )
    elif platform == "mastodon":
        print(
            "intent: auto-post ready. Review text, links, and alt text; then rerun "
            "with --platform mastodon --send. Requires MASTODON_INSTANCE and "
            "MASTODON_TOKEN."
        )


def print_manual(bundle: Bundle, platform: str, text: str) -> None:
    limit = LIMITS[platform]
    print(f"platform: {platform} ({PLATFORM_LABELS[platform]})")
    print("mode: manual copy-paste; this platform has no auto-post path")
    print(f"limit: {limit}")
    print(f"length: {len(text)}")
    if len(text) > limit:
        print(f"status: TOO LONG by {len(text) - limit}")
    print("text:")
    print(text)
    print(f"alt_text: {alt_text_label(bundle)}")
    print_media(bundle)
    print_links(bundle)
    if platform == "linkedin":
        work_url = primary_link(bundle)
        media = media_items(bundle)
        print("instructions:")
        print("1. Open https://www.linkedin.com/feed/ and choose Start a post.")
        print("2. Paste the text above.")
        step = 3
        if media:
            print(f"{step}. Attach the cover image: {media[0]['path']}")
            step += 1
        if work_url:
            print(f"{step}. Add the work URL: {work_url}")
            step += 1
        print(f"{step}. Review and publish, then record the post URL.")
    else:
        intent_url = "https://twitter.com/intent/tweet?text=" + urllib.parse.quote(
            text, safe=""
        )
        print("intent_url:")
        print(intent_url)
        print("instructions:")
        print("1. Open the intent URL; the text is prefilled.")
        print("2. Attach the cover image if it fits (X allows up to four images).")
        print("3. Review and post, then record the returned post URL.")


def run_dry_run(bundle: Bundle, platforms: list[str]) -> int:
    print(f"work: {bundle.key}")
    print(f"title: {work_title(bundle)}")
    print(f"bundle: {bundle.path}")
    print("mode: dry-run (no network)")
    failures = 0
    for index, platform in enumerate(platforms):
        if index:
            print()
        try:
            text = compose_text(bundle, platform)
        except SocialError as exc:
            print(f"error: {exc}", file=sys.stderr)
            failures += 1
            continue
        if platform in MANUAL_PLATFORMS:
            print_manual(bundle, platform, text)
        else:
            print_post(bundle, platform, text)
            print_intent(platform)
    return 1 if failures else 0


def run_check(bundle: Bundle, platforms: list[str]) -> int:
    print(f"work: {bundle.key}")
    print(f"title: {work_title(bundle)}")
    print(f"bundle: {bundle.path}")
    failures = 0
    problems = link_problems(bundle)
    for problem in problems:
        print(f"link problem: {problem}", file=sys.stderr)
    failures += len(problems)
    for index, platform in enumerate(platforms):
        if index:
            print()
        print(f"platform: {platform}")
        try:
            text = compose_text(bundle, platform)
        except SocialError as exc:
            print(f"text: missing ({exc})")
            failures += 1
            text = None
        if text is not None:
            limit = LIMITS[platform]
            print(f"limit: {limit}")
            print(f"length: {len(text)}")
            if len(text) <= limit:
                print("text: ok")
            else:
                print(f"text: TOO LONG by {len(text) - limit}")
                failures += 1
        print_media(bundle)
        for item in media_items(bundle):
            if not item["path"].exists():
                print(
                    f"attachment problem: missing file {item['path']}", file=sys.stderr
                )
                failures += 1
    if failures:
        print(f"check: FAIL ({failures} problem(s))", file=sys.stderr)
        return 1
    print("check: ok")
    return 0


def run_list(bundles: dict[str, Bundle]) -> int:
    if not bundles:
        print(
            "no social bundles found; expected data/social-bundles.json "
            "or papers/*/bundle.json"
        )
        return 0
    for key in sorted(bundles):
        bundle = bundles[key]
        platforms = available_platforms(bundle) or ["none"]
        print(f"{key}\t{' '.join(platforms)}\t{work_title(bundle)}")
    return 0


def require_env(platform: str) -> tuple[dict[str, str], list[str]]:
    values = {name: os.environ.get(name, "").strip() for name in ENV_REQUIRED[platform]}
    missing = [name for name, value in values.items() if not value]
    if missing:
        return {}, [
            f"missing required environment variable(s) for {platform}: "
            f"{', '.join(missing)}. Export them in your shell; never commit "
            "credentials."
        ]
    problems: list[str] = []
    if platform == "mastodon":
        parts = urllib.parse.urlsplit(values["MASTODON_INSTANCE"])
        if parts.scheme != "https" or not parts.netloc:
            problems.append(
                "MASTODON_INSTANCE must be an https URL such as https://mastodon.social"
            )
    return values, problems


def _request(
    request: urllib.request.Request, *, opener=None, timeout: int = TIMEOUT
) -> tuple[int, bytes]:
    open_url = opener or urllib.request.urlopen
    try:
        with open_url(request, timeout=timeout) as response:
            status = getattr(response, "status", 200)
            body = response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read(BODY_PREVIEW).decode("utf-8", "replace").strip()
        raise SocialError(
            f"HTTP {exc.code} for {request.full_url}: {detail or '(no response body)'}"
        ) from None
    except urllib.error.URLError as exc:
        raise SocialError(
            f"request to {request.full_url} failed: {exc.reason}"
        ) from None
    if status >= 400:
        raise SocialError(f"HTTP {status} for {request.full_url}")
    return status, body


def _json_or_error(raw: bytes, status: int, url: str) -> object:
    try:
        return json.loads(raw.decode("utf-8")) if raw else {}
    except UnicodeDecodeError, json.JSONDecodeError:
        raise SocialError(
            f"{url} returned a non-JSON response (HTTP {status})"
        ) from None


def post_json(
    url: str,
    payload: dict,
    *,
    headers: dict | None = None,
    opener=None,
    timeout: int = TIMEOUT,
) -> object:
    request_headers = {"Content-Type": "application/json"}
    request_headers.update(headers or {})
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers=request_headers,
    )
    status, raw = _request(request, opener=opener, timeout=timeout)
    return _json_or_error(raw, status, url)


def post_multipart(
    url: str,
    fields: dict[str, str],
    files: dict[str, tuple[str, bytes, str]],
    token: str,
    *,
    opener=None,
    timeout: int = TIMEOUT,
) -> object:
    boundary = uuid.uuid4().hex
    body = bytearray()
    for name, value in fields.items():
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(
            f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8")
        )
        body.extend(str(value).encode("utf-8"))
        body.extend(b"\r\n")
    for name, (filename, content, content_type) in files.items():
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(
            (
                f'Content-Disposition: form-data; name="{name}"; '
                f'filename="{filename}"\r\n'
            ).encode("utf-8")
        )
        body.extend(f"Content-Type: {content_type}\r\n\r\n".encode("utf-8"))
        body.extend(content)
        body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode("utf-8"))
    request = urllib.request.Request(
        url,
        data=bytes(body),
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
    )
    status, raw = _request(request, opener=opener, timeout=timeout)
    return _json_or_error(raw, status, url)


def read_media(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise SocialError(f"cannot read attachment {path}: {exc.strerror}") from None


def upload_blob(
    base: str, item: dict, token: str, *, opener=None, timeout: int = TIMEOUT
) -> dict:
    path = item["path"]
    request = urllib.request.Request(
        f"{base}/xrpc/com.atproto.repo.uploadBlob",
        data=read_media(path),
        method="POST",
        headers={
            "Content-Type": "image/webp",
            "Authorization": f"Bearer {token}",
        },
    )
    status, raw = _request(request, opener=opener, timeout=timeout)
    payload = _json_or_error(raw, status, f"{base}/xrpc/com.atproto.repo.uploadBlob")
    blob = payload.get("blob") if isinstance(payload, dict) else None
    if not isinstance(blob, dict):
        raise SocialError("Bluesky uploadBlob response did not include a blob")
    return blob


def make_tid(clock_id: int = 0) -> str:
    micros = time.time_ns() // 1000
    value = (micros << 10) | (clock_id & 0x3FF)
    return "".join(
        _TID_ALPHABET[(value >> shift) & 0x1F] for shift in range(60, -1, -5)
    )


def now_iso() -> str:
    return (
        datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    )


def send_bluesky(
    text: str,
    media: list[dict],
    *,
    handle: str,
    password: str,
    pds: str = DEFAULT_PDS,
    opener=None,
    timeout: int = TIMEOUT,
) -> str:
    base = pds.rstrip("/")
    session = post_json(
        f"{base}/xrpc/com.atproto.server.createSession",
        {"identifier": handle, "password": password},
        opener=opener,
        timeout=timeout,
    )
    if not isinstance(session, dict):
        raise SocialError("Bluesky session response was not an object")
    token = session.get("accessJwt")
    did = session.get("did")
    if not isinstance(token, str) or not token or not isinstance(did, str):
        raise SocialError("Bluesky session response lacked accessJwt or did")

    images = []
    for item in media[:MAX_MEDIA]:
        blob = upload_blob(base, item, token, opener=opener, timeout=timeout)
        images.append({"alt": item["alt"], "image": blob})

    rkey = make_tid()
    record = {
        "$type": "app.bsky.feed.post",
        "text": text,
        "createdAt": now_iso(),
    }
    if images:
        record["embed"] = {"$type": "app.bsky.embed.images", "images": images}
    created = post_json(
        f"{base}/xrpc/com.atproto.repo.createRecord",
        {
            "repo": did,
            "collection": "app.bsky.feed.post",
            "record": record,
            "rkey": rkey,
        },
        headers={"Authorization": f"Bearer {token}"},
        opener=opener,
        timeout=timeout,
    )
    uri = created.get("uri") if isinstance(created, dict) else None
    if isinstance(uri, str) and uri:
        rkey = uri.rsplit("/", 1)[-1]
    profile = session.get("handle") if isinstance(session.get("handle"), str) else None
    profile = profile or handle.lstrip("@")
    return f"https://bsky.app/profile/{profile}/post/{rkey}"


def send_mastodon(
    text: str,
    media: list[dict],
    *,
    instance: str,
    token: str,
    opener=None,
    timeout: int = TIMEOUT,
) -> str:
    base = instance.rstrip("/")
    media_ids: list[str] = []
    for item in media:
        path = item["path"]
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        fields = {"description": item["alt"]} if item["alt"] else {}
        payload = post_multipart(
            f"{base}/api/v2/media",
            fields,
            {"file": (path.name.replace('"', ""), read_media(path), content_type)},
            token,
            opener=opener,
            timeout=timeout,
        )
        media_id = payload.get("id") if isinstance(payload, dict) else None
        if media_id is None:
            raise SocialError(f"Mastodon media upload for {path.name} returned no id")
        media_ids.append(str(media_id))
    status_payload: dict = {"status": text}
    if media_ids:
        status_payload["media_ids"] = media_ids
    result = post_json(
        f"{base}/api/v1/statuses",
        status_payload,
        headers={"Authorization": f"Bearer {token}"},
        opener=opener,
        timeout=timeout,
    )
    url = result.get("url") if isinstance(result, dict) else None
    if not isinstance(url, str) or not url:
        raise SocialError("Mastodon status response did not include a post URL")
    return url


def send_one(bundle: Bundle, platform: str) -> int:
    if platform in MANUAL_PLATFORMS:
        try:
            text = compose_text(bundle, platform)
        except SocialError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print_manual(bundle, platform, text)
        return 0

    try:
        text = compose_text(bundle, platform)
    except SocialError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    limit = LIMITS[platform]
    if len(text) > limit:
        print(
            f"error: {platform} text is {len(text)} characters; "
            f"limit is {limit}. Shorten the bundle text and retry.",
            file=sys.stderr,
        )
        return 1

    values, problems = require_env(platform)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 2

    media = media_items(bundle)
    missing = [str(item["path"]) for item in media if not item["path"].exists()]
    if missing:
        for path in missing:
            print(f"error: attachment not found: {path}", file=sys.stderr)
        return 2

    print(f"sending to {platform}: {len(text)} characters, {len(media)} attachment(s)")
    try:
        if platform == "bsky":
            url = send_bluesky(
                text,
                media,
                handle=values["BSKY_HANDLE"],
                password=values["BSKY_APP_PASSWORD"],
                pds=os.environ.get("BSKY_PDS", "").strip() or DEFAULT_PDS,
                timeout=TIMEOUT,
            )
        else:
            url = send_mastodon(
                text,
                media,
                instance=values["MASTODON_INSTANCE"],
                token=values["MASTODON_TOKEN"],
                timeout=TIMEOUT,
            )
    except SocialError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"posted: {url}")
    return 0


def run_send(bundle: Bundle, platforms: list[str]) -> int:
    status = 0
    for platform in platforms:
        code = send_one(bundle, platform)
        if code:
            status = code
    return status


def resolve_platforms(args: argparse.Namespace, bundle: Bundle) -> list[str]:
    if args.platform:
        return [args.platform]
    available = available_platforms(bundle)
    if not available:
        raise SocialError(
            f"bundle {bundle.key!r} has no social text; add social.post or "
            "social.platforms"
        )
    if not args.send:
        return available
    sendable = [platform for platform in available if platform in SEND_PLATFORMS]
    if not sendable:
        manual = [platform for platform in available if platform in MANUAL_PLATFORMS]
        if manual:
            return manual
        raise SocialError(f"bundle {bundle.key!r} has no usable platform text")
    if len(sendable) > 1:
        raise SocialError(
            "--send needs --platform bsky or --platform mastodon when both are "
            "available; run one platform at a time"
        )
    return sendable


def normalize_platform(value: str, parser: argparse.ArgumentParser) -> str:
    key = PLATFORM_ALIASES.get(value.strip().lower())
    if key is None:
        parser.error(
            f"unsupported platform {value!r}; choose bsky, mastodon, linkedin, or x"
        )
    return key


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="post_social.py",
        description=(
            "Preview or send a generated paper bundle. Dry-run is the default; "
            "--send posts only to Bluesky or Mastodon."
        ),
        allow_abbrev=False,
    )
    parser.add_argument("--work", help="citation_key of the bundle to post")
    parser.add_argument(
        "--platform",
        help="bsky|mastodon|linkedin|x (default: every platform the bundle has text for)",
    )
    parser.add_argument(
        "--bundle",
        type=Path,
        help="bundle JSON (social-bundles.json wrapper or one papers/<folder>/bundle.json)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--dry-run",
        action="store_true",
        help="print the post without network (default)",
    )
    mode.add_argument("--send", action="store_true", help="post to Bluesky or Mastodon")
    parser.add_argument(
        "--list", action="store_true", help="print available work keys and platforms"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate text length and links without sending",
    )
    args = parser.parse_args(argv)
    if args.platform:
        args.platform = normalize_platform(args.platform, parser)
    if not args.list and not args.work:
        parser.error("--work is required unless --list is used")
    if args.check and args.send:
        parser.error("--check and --send are mutually exclusive")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        bundles = load_bundles(args.bundle)
    except SocialError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.list:
        return run_list(bundles)
    try:
        bundle = select_bundle(bundles, args.work)
        platforms = resolve_platforms(args, bundle)
    except SocialError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.check:
        return run_check(bundle, platforms)
    if args.send:
        return run_send(bundle, platforms)
    return run_dry_run(bundle, platforms)


if __name__ == "__main__":
    raise SystemExit(main())
