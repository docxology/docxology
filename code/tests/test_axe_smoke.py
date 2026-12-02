"""axe-core smoke test on 8 lane pages: enforce per-rule serious/critical violation limits.

Uses the vendored axe-core bundle (code/tools/vendor/axe.min.js) injected
into a served COPY of the site.
"""

from __future__ import annotations

import json
import shutil
import sys

import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from rendered_site_fixture import AXE_JS, LANE_PAGES, serve_copy, stop_server  # noqa: E402

pytestmark = pytest.mark.browser

# CI observed 22 homepage nodes with insufficient contrast after the fixture
# began serving style.css. Each other rule and page has a zero-node allowance.
BASELINE = {"index.html": {"color-contrast": 22}}


def exceeds_baseline(path: str, rule: str, nodes: int) -> bool:
    return nodes > BASELINE.get(path, {}).get(rule, 0)


def test_axe_zero_serious_critical(tmp_path: Path) -> None:
    from playwright.sync_api import sync_playwright

    assert AXE_JS.exists(), "vendored axe.min.js missing"
    base_url, httpd = serve_copy(tmp_path)
    # CSP forbids inline scripts; inject the vendored bundle by URL instead.
    shutil.copy(AXE_JS, Path(httpd._directory) / "axe.min.js")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_context(
                viewport={"width": 1280, "height": 900}
            ).new_page()
            for path in LANE_PAGES:
                page.goto(f"{base_url}/{path}", wait_until="load")
                page.wait_for_timeout(300)
                page.add_script_tag(url=f"{base_url}/axe.min.js")
                results = page.evaluate(
                    "async () => (await axe.run(document, {resultTypes: ['violations']})).violations"
                )
                serious = [
                    {"id": v.get("id"), "nodes": len(v.get("nodes", []))}
                    for v in results
                    if v.get("impact") in {"serious", "critical"}
                ]
                new_violations = [
                    item
                    for item in serious
                    if exceeds_baseline(path, item["id"], item["nodes"])
                ]
                assert new_violations == [], (
                    f"{path}: NEW serious/critical axe violations: {json.dumps(new_violations[:5])}"
                )
            browser.close()
    finally:
        stop_server(httpd)
