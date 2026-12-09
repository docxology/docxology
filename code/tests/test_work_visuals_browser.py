"""Playwright verification for rendered work covers, graphical abstracts, and thumbnail surfaces."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.browser

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
_DOCXOLOGY_TOOLS = Path(__file__).resolve().parents[1] / "tools"
if str(_DOCXOLOGY_TOOLS) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_TOOLS))

import docxology_tools  # noqa: E402,F401
from rendered_site_fixture import AXE_JS, serve_copy, stop_server  # noqa: E402


def test_rendered_work_visuals_load_cleanly_across_desktop_mobile_and_schemes(tmp_path):
    from playwright.sync_api import sync_playwright

    base, server = serve_copy(tmp_path)
    routes = (
        "works/Friedman2026PyCIProExactGeometry240.html",
        "works/Friedman2026CodomyrmexArtificialEcologyAgentic206.html",
        "works/Friedman2026ActiveInferenceJournal500002.html",
        "works/Friedman2026PersistenceLinkageModel253.html",
        "publications.html",
        "works/years/2026.html",
        "domain-active-inference.html",
    )
    try:
        shutil_target = tmp_path / "site" / "js" / "axe.min.js"
        shutil_target.write_bytes(AXE_JS.read_bytes())
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            for scheme in ("dark", "light"):
                ctx = browser.new_context(
                    viewport={"width": 1280, "height": 900},
                    color_scheme=scheme,
                    service_workers="block",
                )
                ctx.route(
                    "**/*",
                    lambda route_req: route_req.continue_()
                    if route_req.request.url.startswith(base + "/")
                    else route_req.fulfill(status=204, body=b""),
                )
                page = ctx.new_page()
                console_errors: list[str] = []
                page.on(
                    "console",
                    lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
                )
                failed_local: list[str] = []
                page.on(
                    "response",
                    lambda resp: failed_local.append(f"{resp.status} {resp.url}")
                    if resp.url.startswith(base + "/") and resp.status >= 400
                    else None,
                )
                for route in routes:
                    page.goto(f"{base}/{route}", wait_until="load")
                    page.evaluate("""async () => {
                        for (const img of document.querySelectorAll('img')) {
                            if (img.src.includes('127.0.0.1')) {
                                img.loading = 'eager';
                            }
                        }
                        await Promise.all(
                            [...document.images]
                                .filter(i => i.src.includes('127.0.0.1'))
                                .map(i => i.complete ? i.decode().catch(() => {}) : new Promise(r => { i.onload = i.onerror = r; }))
                        );
                    }""")
                    local_broken = page.evaluate("""() =>
                        [...document.images]
                            .filter(i => i.src.includes('127.0.0.1') && (!i.complete || i.naturalWidth === 0))
                            .map(i => i.src)
                    """)
                    assert local_broken == [], (route, scheme, local_broken)
                    overflow = page.evaluate(
                        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
                    )
                    assert overflow <= 1, (route, scheme, overflow)
                    if route.startswith("works/Friedman"):
                        box = page.locator(".graphical-abstract-svg").bounding_box()
                        assert box is not None and box["width"] > 400 and box["height"] > 120
                        if route.endswith("240.html"):
                            page.add_script_tag(url=f"{base}/js/axe.min.js")
                            violations = page.evaluate(
                                "async () => (await axe.run()).violations.filter(v => ['serious','critical'].includes(v.impact))"
                            )
                            assert not violations, (
                                scheme,
                                [(v["id"], v["description"]) for v in violations],
                            )
                assert console_errors == [], (scheme, console_errors)
                assert failed_local == [], (scheme, failed_local)
                ctx.close()

            mobile = browser.new_context(
                viewport={"width": 375, "height": 812}, service_workers="block"
            )
            mobile.route(
                "**/*",
                lambda route_req: route_req.continue_()
                if route_req.request.url.startswith(base + "/")
                else route_req.fulfill(status=204, body=b""),
            )
            mp = mobile.new_page()
            for route in (
                "works/Friedman2026PyCIProExactGeometry240.html",
                "publications.html",
                "domain-active-inference.html",
            ):
                mp.goto(f"{base}/{route}", wait_until="load")
                overflow = mp.evaluate(
                    "document.documentElement.scrollWidth - document.documentElement.clientWidth"
                )
                assert overflow <= 1, ("mobile", route, overflow)
            mobile.close()
            browser.close()
    finally:
        stop_server(server)
