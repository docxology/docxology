#!/usr/bin/env python3
"""Generate and verify deterministic per-work WebP cover thumbnails."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.generated_outputs import (  # noqa: E402
    generated_output_files,
    read_generated_output_text,
    remove_generated_output,
    safe_generated_output_path,
)
from docxology_tools.paper_artifacts import source_paths  # noqa: E402
from docxology_tools.report_paths import generated_timestamp  # noqa: E402
from docxology_tools.series_catalog import series_hub_summary  # noqa: E402
from docxology_tools.site_nav import canonical_work_key  # noqa: E402
from docxology_tools.software_table import iter_software_rows, software_catalog_fragment  # noqa: E402
from docxology_tools.work_visuals import (  # noqa: E402
    COVER_HEIGHT,
    COVER_WIDTH,
    COVERS_DIR,
    COVERS_MANIFEST,
    COVERS_MANIFEST_VERSION,
    render_work_cover_webp,
    software_media_for_work,
    work_cover_rel_path,
)
from build_work_pages import _prepare_work_context, source_repository_url  # noqa: E402


def _source_fingerprint(repo_root: Path = REPO_ROOT) -> str:
    """Hash curated inputs and visible figure/PDF inventory without decoding all PDFs."""
    digest = hashlib.sha256()
    root = repo_root.resolve()
    explicit_files = [
        "data/works.json",
        "data/software-project-media.json",
        "pages/SOFTWARE.md",
        "papers/paper_metadata.json",
        "code/data/youtube_institute.json",
        "code/data/youtube_personal.json",
        "code/src/work_visuals.py",
        "code/orchestrators/build_work_covers.py",
    ]
    for rel in explicit_files:
        path = root / rel
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        if path.is_file():
            digest.update(path.read_bytes())
        digest.update(b"\0")

    for meta_path in sorted((root / "papers").glob("*/metadata.json")):
        rel = meta_path.relative_to(root).as_posix()
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(meta_path.read_bytes())
        digest.update(b"\0")

    visible = source_paths(root)
    for rel in sorted(visible):
        if rel.startswith("papers/") and (
            "/images/" in rel or rel.lower().endswith(".pdf")
        ):
            path = root / rel
            if path.is_file():
                stat = path.stat()
                digest.update(f"{rel}:{stat.st_size}".encode("utf-8"))
                digest.update(b"\0")
    return digest.hexdigest()


def _write_binary_safe(repo_root: Path, path: Path, payload: bytes) -> bool:
    target = safe_generated_output_path(repo_root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file():
        if target.stat().st_nlink != 1:
            raise ValueError(f"Refusing to overwrite hardlinked asset: {target}")
        if target.read_bytes() == payload:
            return False
    tmp = target.parent / f".{target.name}.{os.getpid()}.tmp"
    tmp.write_bytes(payload)
    os.replace(tmp, target)
    return True


def _load_software_media(repo_root: Path) -> tuple[dict[str, list[dict]], dict]:
    media_path = repo_root / "data" / "software-project-media.json"
    media = (
        json.loads(media_path.read_text(encoding="utf-8")).get("projects", {})
        if media_path.is_file()
        else {}
    )
    rows_by_fragment = {
        frag: row
        for row in iter_software_rows()
        if (frag := software_catalog_fragment(row.url))
    }
    return media, rows_by_fragment


def build_covers(repo_root: Path = REPO_ROOT) -> tuple[dict, int]:
    root = repo_root.resolve()
    works, _ = _prepare_work_context()
    software_media, rows_by_fragment = _load_software_media(root)

    covers: dict[str, dict] = {}
    kind_counts: dict[str, int] = {}
    written_files = 0
    seen_keys: set[str] = set()

    for work in works:
        canon_key = canonical_work_key(work["citation_key"])
        if canon_key != work["citation_key"] or canon_key in seen_keys:
            continue
        seen_keys.add(canon_key)
        resources = work["_resources"]
        repo_url = source_repository_url(work.get("docs_path", ""), resources)
        sw_figures = software_media_for_work(
            work, resources, software_media, rows_by_fragment, repo_url
        )
        series = (
            series_hub_summary(root, canon_key) if not work.get("docs_path") else None
        )
        payload, meta = render_work_cover_webp(
            work,
            work.get("enrichment", {}),
            root,
            resources=resources,
            software_figures=sw_figures,
            source_repo_url=repo_url,
            series_summary=series,
        )
        target = root / meta["path"]
        if _write_binary_safe(root, target, payload):
            written_files += 1
        covers[canon_key] = meta
        kind = meta["source_kind"]
        kind_counts[kind] = kind_counts.get(kind, 0) + 1

    covers_dir = root / COVERS_DIR
    expected_paths = {root / meta["path"] for meta in covers.values()}
    if covers_dir.is_dir():
        for existing in generated_output_files(root, covers_dir, "*.webp"):
            if existing not in expected_paths:
                remove_generated_output(root, existing)

    manifest_path = root / COVERS_MANIFEST
    existing_manifest: dict | None = None
    if manifest_text := read_generated_output_text(root, manifest_path):
        try:
            existing_manifest = json.loads(manifest_text)
        except json.JSONDecodeError:
            existing_manifest = None

    body = {
        "schema_version": COVERS_MANIFEST_VERSION,
        "source_fingerprint": _source_fingerprint(root),
        "dimensions": {"width": COVER_WIDTH, "height": COVER_HEIGHT},
        "count": len(covers),
        "total_bytes": sum(item["bytes"] for item in covers.values()),
        "source_kind_counts": dict(sorted(kind_counts.items())),
        "covers": dict(sorted(covers.items())),
    }
    generated_at = generated_timestamp()
    if isinstance(existing_manifest, dict):
        prev_body = {k: v for k, v in existing_manifest.items() if k != "generated_at"}
        if prev_body == body and isinstance(existing_manifest.get("generated_at"), str):
            generated_at = existing_manifest["generated_at"]

    manifest = {
        "schema_version": COVERS_MANIFEST_VERSION,
        "generated_at": generated_at,
        **{k: v for k, v in body.items() if k != "schema_version"},
    }
    encoded = json.dumps(manifest, separators=(",", ":"), ensure_ascii=False) + "\n"
    if _write_binary_safe(root, manifest_path, encoded.encode("utf-8")):
        written_files += 1
    return manifest, written_files


def check_covers(repo_root: Path = REPO_ROOT) -> list[str]:
    root = repo_root.resolve()
    errors: list[str] = []
    manifest_path = root / COVERS_MANIFEST
    raw = read_generated_output_text(root, manifest_path)
    if raw is None:
        return [f"Missing work covers manifest: {COVERS_MANIFEST}"]
    try:
        manifest = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {COVERS_MANIFEST}: {exc}"]
    if not isinstance(manifest, dict) or manifest.get("schema_version") != COVERS_MANIFEST_VERSION:
        return [f"Unexpected schema_version in {COVERS_MANIFEST}"]

    expected_fp = _source_fingerprint(root)
    if manifest.get("source_fingerprint") != expected_fp:
        errors.append(f"{COVERS_MANIFEST}: stale source_fingerprint; re-run build_work_covers.py")

    works = json.loads((root / "data" / "works.json").read_text(encoding="utf-8")).get("works", [])
    expected_keys = sorted({canonical_work_key(w["citation_key"]) for w in works})
    covers = manifest.get("covers")
    if not isinstance(covers, dict):
        return errors + [f"{COVERS_MANIFEST}: 'covers' must be an object"]
    if sorted(covers) != expected_keys:
        missing = sorted(set(expected_keys) - set(covers))
        extra = sorted(set(covers) - set(expected_keys))
        if missing:
            errors.append(f"{COVERS_MANIFEST}: missing cover entries: {', '.join(missing[:5])}")
        if extra:
            errors.append(f"{COVERS_MANIFEST}: unexpected cover entries: {', '.join(extra[:5])}")

    covers_dir = root / COVERS_DIR
    expected_files: set[Path] = set()
    for key, entry in covers.items():
        if not isinstance(entry, dict):
            errors.append(f"{COVERS_MANIFEST}: invalid entry for {key}")
            continue
        expected_rel = work_cover_rel_path(key)
        if entry.get("path") != expected_rel:
            errors.append(f"{COVERS_MANIFEST}: mismatched cover path for {key}: {entry.get('path')!r}")
            continue
        asset = safe_generated_output_path(root, root / expected_rel)
        expected_files.add(asset)
        if not asset.is_file():
            errors.append(f"Missing work cover image: {expected_rel}")
            continue
        if asset.stat().st_nlink != 1:
            errors.append(f"Hardlinked work cover image not allowed: {expected_rel}")
            continue
        content = asset.read_bytes()
        if len(content) != entry.get("bytes"):
            errors.append(f"Byte-size drift on {expected_rel}")
        if hashlib.sha256(content).hexdigest() != entry.get("sha256"):
            errors.append(f"SHA-256 drift on {expected_rel}")
        try:
            with Image.open(io.BytesIO(content)) as im:
                if im.format != "WEBP" or im.size != (COVER_WIDTH, COVER_HEIGHT):
                    errors.append(f"Unexpected format/dimensions on {expected_rel}: {im.format} {im.size}")
                im.verify()
        except Exception as exc:
            errors.append(f"Invalid WebP image {expected_rel}: {exc}")

    if covers_dir.is_dir():
        on_disk = set(generated_output_files(root, covers_dir, "*.webp"))
        orphans = sorted(on_disk - expected_files)
        if orphans:
            errors.append(
                "Orphan work cover images: "
                + ", ".join(p.relative_to(root).as_posix() for p in orphans[:5])
            )
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify cover images and manifest without writing")
    args = parser.parse_args()
    if args.check:
        errors = check_covers()
        if errors:
            raise SystemExit("Stale or invalid work covers:\n- " + "\n- ".join(errors[:20]))
        manifest = json.loads((REPO_ROOT / COVERS_MANIFEST).read_text(encoding="utf-8"))
        print(
            f"checked {manifest['count']} work cover thumbnails "
            f"({manifest['total_bytes'] / 1024 / 1024:.2f} MiB)"
        )
        return
    manifest, written = build_covers()
    print(
        f"built {manifest['count']} work cover thumbnails "
        f"({manifest['total_bytes'] / 1024 / 1024:.2f} MiB; {written} file(s) updated)"
    )


if __name__ == "__main__":
    main()
