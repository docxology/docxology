"""Hydrate regression: SSR art tiles are reused and previews prefer local thumbs."""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ART_HTML = REPO_ROOT / "art.html"
ART_GALLERY_JS = REPO_ROOT / "js" / "art-gallery.js"


def test_gallery_js_has_no_m_template_literal():
    js = ART_GALLERY_JS.read_text(encoding="utf-8")
    # The script derives same-origin previews and falls back to the stored
    # Flickr URL; no tile template emits a raw _m.jpg literal.
    for line in js.splitlines():
        if "_m.jpg" in line:
            assert "replace(/_m" in line, (
                f"raw _m.jpg emitted outside the promote regex: {line.strip()}"
            )


def test_injected_tiles_request_local_thumbs_and_ssr_tiles_are_reused():
    js = ART_GALLERY_JS.read_text(encoding="utf-8")
    # Hydrate presence: the script must reuse existing SSR tiles...
    assert "art-thumb.ssr" in js
    assert "ssrByPage" in js
    # ...and injected tiles load the same-origin preview with the Flickr URL
    # retained as the on-error fallback.
    assert "const localThumb = (art) => 'assets/art-thumbs/' + art.id + '.jpg'" in js
    assert 'data-src="${esc(localThumb(art))}"' in js
    assert 'data-fallback="${esc(art.thumb)}"' in js


def test_load_image_never_overwrites_an_existing_src():
    js = ART_GALLERY_JS.read_text(encoding="utf-8")
    # Hydrate-first guard: the lazy loader must not reassign src on hydrated tiles.
    assert "if (!img || img.src) return;" in js


def test_ssr_tiles_ship_local_or_z_sources_and_no_inline_handlers():
    html = ART_HTML.read_text(encoding="utf-8")
    imgs = re.findall(r'<img[^>]+class="art-thumb ssr"[^>]*>', html)
    assert imgs, "no SSR art tiles found in art.html"
    assert all(
        'src="assets/art-thumbs/' in img or "_z.jpg" in img for img in imgs
    ), "SSR tile does not use a local preview or Flickr _z fallback"
    assert all("_m.jpg" not in img for img in imgs), "SSR tile downgraded to _m"
    assert all("onclick" not in img.lower() for img in imgs)
