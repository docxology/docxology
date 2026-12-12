#!/usr/bin/env python3
"""Generate and verify bounded same-origin previews of each work's figures."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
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
    stable_generated_output_timestamp,
)
from docxology_tools.paper_artifacts import PaperResources, source_paths  # noqa: E402
from docxology_tools.paper_gallery import (  # noqa: E402
    WORK_FIGURE_MAX_BYTES,
    WORK_FIGURE_MAX_EDGE,
    WORK_FIGURES_DIR,
    WORK_FIGURES_MANIFEST,
    WORK_FIGURES_MANIFEST_VERSION,
    WORK_PREVIEW_LIMIT,
    select_work_preview_images,
)
from docxology_tools.report_paths import generated_timestamp  # noqa: E402
from docxology_tools.site_nav import canonical_work_key  # noqa: E402

_MANIFEST_READ_LIMIT = 64 * 1024 * 1024
_WEBP_QUALITIES = (60, 50, 40)
_THUMB_NAME = re.compile(r"[A-Za-z0-9_.-]+")


def _write_binary_safe(repo_root: Path, path: Path, payload: bytes) -> bool:
    """Replace a generated binary only when its bytes actually changed."""
    target = safe_generated_output_path(repo_root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file():
        if target.stat().st_nlink != 1:
            raise ValueError(f"Refusing to overwrite hardlinked asset: {target}")
        if target.read_bytes() == payload:
            return False
    temporary = target.parent / f".{target.name}.{os.getpid()}.tmp"
    temporary.write_bytes(payload)
    os.replace(temporary, target)
    return True


def _work_key_slug(citation_key: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9_.-]+", "-", citation_key).strip(".-")
    return slug if _THUMB_NAME.fullmatch(slug) else "work"


def work_figure_rel_path(citation_key: str, index: int) -> str:
    """Return the canonical site-relative path for one generated preview."""
    return f"{WORK_FIGURES_DIR}/{_work_key_slug(citation_key)}-{index}.webp"


def _is_renderable(source: Path) -> bool:
    try:
        with Image.open(source) as image:
            image.load()
            width, height = image.size
    except (OSError, ValueError, Image.DecompressionBombError):
        return False
    return width > 0 and height > 0


def _render_preview(source: Path) -> tuple[bytes, int, int] | None:
    """Return deterministic WebP bytes and dimensions, or None when unreadable."""
    try:
        image = Image.open(source)
        image.load()
    except (OSError, ValueError, Image.DecompressionBombError):
        return None
    try:
        width, height = image.size
        if width < 1 or height < 1:
            return None
        scale = min(1.0, WORK_FIGURE_MAX_EDGE / max(width, height))
        size = (max(1, round(width * scale)), max(1, round(height * scale)))
        frame = (
            image
            if size == image.size
            else image.resize(size, Image.Resampling.LANCZOS)
        )
        if frame.mode != "RGB":
            if frame.mode in {"RGBA", "LA"} or "transparency" in image.info:
                rgba = frame.convert("RGBA")
                background = Image.new("RGB", rgba.size, (255, 255, 255))
                background.paste(rgba, mask=rgba.getchannel("A"))
                frame = background
            else:
                frame = frame.convert("RGB")
        frame.info.pop("icc_profile", None)
        frame.info.pop("exif", None)
        frame.info.pop("xmp", None)
        for quality in _WEBP_QUALITIES:
            buffer = io.BytesIO()
            frame.save(buffer, "WEBP", quality=quality, method=6)
            payload = buffer.getvalue()
            if len(payload) <= WORK_FIGURE_MAX_BYTES:
                return payload, frame.width, frame.height
        raise ValueError(
            f"Work preview exceeds {WORK_FIGURE_MAX_BYTES} bytes: {source}"
        )
    finally:
        image.close()


def _preview_sources(root: Path, resources: PaperResources) -> list[dict[str, object]]:
    """Bind the gallery's selected images to their exact current bytes."""
    sources: list[dict[str, object]] = []
    for image in select_work_preview_images(resources):
        try:
            payload = image.read_bytes()
        except OSError:
            continue
        sources.append(
            {
                "source": image.relative_to(root).as_posix(),
                "source_bytes": len(payload),
                "source_sha256": hashlib.sha256(payload).hexdigest(),
            }
        )
    return sources


def _expected_work_map(root: Path) -> dict[str, dict[str, object]]:
    """Return canonical paper folders with their selected preview sources."""
    workspace = json.loads((root / "data" / "works.json").read_text(encoding="utf-8"))
    works = workspace.get("works") if isinstance(workspace, dict) else None
    if not isinstance(works, list):
        raise ValueError("data/works.json must contain a works list")
    visible = source_paths(root)
    expected: dict[str, dict[str, object]] = {}
    seen_keys: set[str] = set()
    seen_docs: set[str] = set()
    for work in works:
        if not isinstance(work, dict):
            continue
        citation_key = work.get("citation_key")
        docs_path = work.get("docs_path")
        if not isinstance(citation_key, str) or not citation_key:
            continue
        canonical = canonical_work_key(citation_key)
        if canonical != citation_key or canonical in seen_keys:
            continue
        seen_keys.add(canonical)
        if not isinstance(docs_path, str) or not docs_path:
            continue
        resources = PaperResources.load(root, docs_path, visible)
        if resources.folder is None or resources.docs_path in seen_docs:
            continue
        sources = _preview_sources(root, resources)
        if not sources:
            continue
        seen_docs.add(resources.docs_path)
        expected[resources.docs_path] = {
            "citation_key": canonical,
            "sources": sources,
        }
    return dict(sorted(expected.items()))


def _renderable_work_map(root: Path) -> dict[str, dict[str, object]]:
    """Narrow the expected selection to sources this decoder can actually render."""
    expected = _expected_work_map(root)
    renderable: dict[str, dict[str, object]] = {}
    for docs_key, item in expected.items():
        sources = [
            source
            for source in item["sources"]
            if _is_renderable(root / str(source["source"]))
        ][:WORK_PREVIEW_LIMIT]
        if sources:
            renderable[docs_key] = {
                "citation_key": item["citation_key"],
                "sources": sources,
            }
    return renderable


def build_work_figures(repo_root: Path = REPO_ROOT) -> tuple[dict, int]:
    root = repo_root.resolve()
    expected = _expected_work_map(root)
    works: dict[str, dict[str, object]] = {}
    expected_paths: set[Path] = set()
    figure_count = 0
    total_bytes = 0
    written_files = 0

    for docs_key, item in expected.items():
        citation_key = str(item["citation_key"])
        thumbs: list[dict[str, object]] = []
        for source in item["sources"]:
            if len(thumbs) >= WORK_PREVIEW_LIMIT:
                break
            source_path = root / str(source["source"])
            if not _is_renderable(source_path):
                continue
            rendered = _render_preview(source_path)
            if rendered is None:
                continue
            payload, width, height = rendered
            relative_path = work_figure_rel_path(citation_key, len(thumbs) + 1)
            target = root / relative_path
            if _write_binary_safe(root, target, payload):
                written_files += 1
            expected_paths.add(target)
            thumbs.append(
                {
                    **source,
                    "path": relative_path,
                    "width": width,
                    "height": height,
                    "bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                }
            )
            total_bytes += len(payload)
        if not thumbs:
            continue
        works[docs_key] = {"citation_key": citation_key, "thumbs": thumbs}
        figure_count += len(thumbs)

    figures_dir = root / WORK_FIGURES_DIR
    if figures_dir.is_dir():
        for existing in generated_output_files(root, figures_dir, "*.webp"):
            if existing not in expected_paths:
                remove_generated_output(root, existing)

    body = {
        "max_edge": WORK_FIGURE_MAX_EDGE,
        "max_bytes": WORK_FIGURE_MAX_BYTES,
        "work_count": len(works),
        "figure_count": figure_count,
        "total_bytes": total_bytes,
        "works": works,
    }
    candidate = {
        "schema_version": WORK_FIGURES_MANIFEST_VERSION,
        "generated_at": generated_timestamp(),
        **body,
    }
    manifest_path = root / WORK_FIGURES_MANIFEST
    generated_at = stable_generated_output_timestamp(root, manifest_path, candidate)
    manifest = {
        "schema_version": WORK_FIGURES_MANIFEST_VERSION,
        "generated_at": generated_at or candidate["generated_at"],
        **body,
    }
    encoded = json.dumps(manifest, separators=(",", ":"), ensure_ascii=False) + "\n"
    if _write_binary_safe(root, manifest_path, encoded.encode("utf-8")):
        written_files += 1
    return manifest, written_files


def check_work_figures(repo_root: Path = REPO_ROOT) -> list[str]:
    root = repo_root.resolve()
    errors: list[str] = []
    raw = read_generated_output_text(
        root, root / WORK_FIGURES_MANIFEST, max_bytes=_MANIFEST_READ_LIMIT
    )
    if raw is None:
        return [f"Missing work figure manifest: {WORK_FIGURES_MANIFEST}"]
    try:
        manifest = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {WORK_FIGURES_MANIFEST}: {exc}"]
    if (
        not isinstance(manifest, dict)
        or manifest.get("schema_version") != WORK_FIGURES_MANIFEST_VERSION
    ):
        return [f"Unexpected schema_version in {WORK_FIGURES_MANIFEST}"]
    if manifest.get("max_edge") != WORK_FIGURE_MAX_EDGE:
        errors.append(f"{WORK_FIGURES_MANIFEST}: unexpected max_edge")
    if manifest.get("max_bytes") != WORK_FIGURE_MAX_BYTES:
        errors.append(f"{WORK_FIGURES_MANIFEST}: unexpected max_bytes")

    expected = _renderable_work_map(root)
    works = manifest.get("works")
    if not isinstance(works, dict):
        return errors + [f"{WORK_FIGURES_MANIFEST}: 'works' must be an object"]
    missing = sorted(set(expected) - set(works))
    extra = sorted(set(works) - set(expected))
    if missing:
        errors.append(
            f"{WORK_FIGURES_MANIFEST}: missing work entries: {', '.join(missing[:5])}"
        )
    if extra:
        errors.append(
            f"{WORK_FIGURES_MANIFEST}: unexpected work entries: {', '.join(extra[:5])}"
        )

    expected_files: set[Path] = set()
    figure_count = 0
    total_bytes = 0
    for docs_key, item in expected.items():
        entry = works.get(docs_key)
        if not isinstance(entry, dict):
            continue
        if entry.get("citation_key") != item["citation_key"]:
            errors.append(f"{WORK_FIGURES_MANIFEST}: citation_key drift for {docs_key}")
        thumbs = entry.get("thumbs")
        if not isinstance(thumbs, list):
            errors.append(f"{WORK_FIGURES_MANIFEST}: invalid thumbs for {docs_key}")
            continue
        expected_sources = [
            (
                source["source"],
                source["source_bytes"],
                source["source_sha256"],
            )
            for source in item["sources"]
        ]
        actual_sources = [
            (
                thumb.get("source"),
                thumb.get("source_bytes"),
                thumb.get("source_sha256"),
            )
            if isinstance(thumb, dict)
            else (None, None, None)
            for thumb in thumbs
        ]
        if actual_sources != expected_sources:
            errors.append(
                f"{WORK_FIGURES_MANIFEST}: selected source drift for {docs_key}"
            )
        for index, thumb in enumerate(thumbs, start=1):
            if not isinstance(thumb, dict):
                errors.append(f"{WORK_FIGURES_MANIFEST}: invalid thumb in {docs_key}")
                continue
            figure_count += 1
            relative_path = work_figure_rel_path(str(item["citation_key"]), index)
            if thumb.get("path") != relative_path:
                errors.append(
                    f"{WORK_FIGURES_MANIFEST}: mismatched thumb path in {docs_key}: "
                    f"{thumb.get('path')!r}"
                )
                continue
            bytes_value = thumb.get("bytes")
            if type(bytes_value) is not int or not 1 <= bytes_value <= WORK_FIGURE_MAX_BYTES:
                errors.append(f"{WORK_FIGURES_MANIFEST}: invalid byte size in {docs_key}")
                continue
            total_bytes += bytes_value
            asset = safe_generated_output_path(root, root / relative_path)
            expected_files.add(asset)
            if not asset.is_file():
                errors.append(f"Missing work figure preview: {relative_path}")
                continue
            if asset.stat().st_nlink != 1:
                errors.append(f"Hardlinked work figure preview not allowed: {relative_path}")
                continue
            content = asset.read_bytes()
            if len(content) != bytes_value:
                errors.append(f"Byte-size drift on {relative_path}")
            if hashlib.sha256(content).hexdigest() != thumb.get("sha256"):
                errors.append(f"SHA-256 drift on {relative_path}")
            try:
                with Image.open(io.BytesIO(content)) as image:
                    width, height = thumb.get("width"), thumb.get("height")
                    if (
                        image.format != "WEBP"
                        or type(width) is not int
                        or type(height) is not int
                        or image.size != (width, height)
                        or max(width, height) > WORK_FIGURE_MAX_EDGE
                    ):
                        errors.append(
                            f"Unexpected format/dimensions on {relative_path}: "
                            f"{image.format} {image.size}"
                        )
                    image.verify()
            except Exception as exc:
                errors.append(f"Invalid WebP preview {relative_path}: {exc}")

    if manifest.get("work_count") != len(works):
        errors.append(f"{WORK_FIGURES_MANIFEST}: work_count drift")
    if manifest.get("figure_count") != figure_count:
        errors.append(f"{WORK_FIGURES_MANIFEST}: figure_count drift")
    if manifest.get("total_bytes") != total_bytes:
        errors.append(f"{WORK_FIGURES_MANIFEST}: total_bytes drift")

    figures_dir = root / WORK_FIGURES_DIR
    if figures_dir.is_dir():
        on_disk = set(generated_output_files(root, figures_dir, "*.webp"))
        orphans = sorted(on_disk - expected_files)
        if orphans:
            errors.append(
                "Orphan work figure previews: "
                + ", ".join(path.relative_to(root).as_posix() for path in orphans[:5])
            )
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Verify previews and manifest without writing"
    )
    args = parser.parse_args()
    if args.check:
        errors = check_work_figures()
        if errors:
            raise SystemExit(
                "Stale or invalid work figure previews:\n- " + "\n- ".join(errors[:20])
            )
        manifest = json.loads(
            (REPO_ROOT / WORK_FIGURES_MANIFEST).read_text(encoding="utf-8")
        )
        print(
            f"checked {manifest['work_count']} work figure preview sets "
            f"({manifest['figure_count']} images, "
            f"{manifest['total_bytes'] / 1024 / 1024:.2f} MiB)"
        )
        return
    manifest, written = build_work_figures()
    print(
        f"built {manifest['work_count']} work figure preview sets "
        f"({manifest['figure_count']} images, "
        f"{manifest['total_bytes'] / 1024 / 1024:.2f} MiB; "
        f"{written} file(s) updated)"
    )


if __name__ == "__main__":
    main()
