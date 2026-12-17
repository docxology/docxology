"""Publication browsing stays light; abstract search remains complete and honest."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from rendered_site_fixture import REPO_ROOT, serve_copy, serve_site, stop_server  # noqa: E402

pytestmark = pytest.mark.browser


@pytest.fixture(scope="module")
def publication_site(tmp_path_factory):
    site = tmp_path_factory.mktemp("publication-startup") / "site"
    site.mkdir()
    shutil.copytree(REPO_ROOT / "js", site / "js")
    shutil.copy2(REPO_ROOT / "style.css", site / "style.css")
    shutil.copy2(REPO_ROOT / "publications.html", site / "publications.html")
    data_dir = site / "data"
    data_dir.mkdir()
    works = [
        {
            "num": number,
            "year": 2027 - number,
            "publication_date": {1: "2026-01", 2: "2025-06-10", 3: "2024"}[number],
            "latest_update_date": {1: None, 2: "2026-04-15", 3: "2025-05"}[number],
            "citation_key": name + "2026",
            "title": "Catalog " + name,
            "authors": ["Public Author"],
            "domain": domain,
            "domain_name": label,
            "type": "Paper",
            "venue": "Public Fixture",
            "url": "https://doi.org/10.example/" + name,
        }
        for number, name, domain, label in [
            (1, "alpha", "🧠", "Active Inference"),
            (2, "beta", "🐜", "Entomology"),
            (3, "gamma", "💻", "Computational"),
        ]
    ]
    (data_dir / "works.json").write_text(json.dumps({"works": works}), encoding="utf-8")
    enrichment = {
        "works": {
            "alpha2026": {
                "abstract": "Alpha sourceonlyabstract",
                "keywords": ["firstkeyword"],
            },
            "beta2026": {"abstract": "Beta finding", "keywords": ["latestkeyword"]},
            "gamma2026": {"abstract": "Gamma finding", "keywords": []},
        }
    }
    (data_dir / "work-enrichment.json").write_text(
        json.dumps(enrichment), encoding="utf-8"
    )
    base, server = serve_site(site)
    try:
        yield base
    finally:
        stop_server(server)


@pytest.fixture(scope="module")
def real_site(tmp_path_factory):
    """A copy of the real built site, so the startup paths see the real catalog."""
    base, server = serve_copy(tmp_path_factory.mktemp("publications-real-site"))
    try:
        yield base
    finally:
        stop_server(server)


# scheduler.yield lives on Scheduler.prototype; remove it there and shadow it on
# the instance so no lookup can find it, forcing the setTimeout(0) fallback.
DELETE_SCHEDULER_YIELD = """(() => {
    if (window.scheduler) {
        try { delete Scheduler.prototype.yield; } catch (_) {}
        Object.defineProperty(window.scheduler, 'yield', { value: undefined, configurable: true });
    }
})();"""


def _wait_catalog(page):
    page.wait_for_function(
        "() => document.getElementById('result-count').textContent === '3 of 3 shown'"
    )


def _record_requests(page):
    requests = []
    page.on(
        "request",
        lambda request: requests.append(request.url.split("/")[-1].split("?")[0]),
    )
    return requests


def test_publication_date_and_update_sort_preserve_precision(publication_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        page.goto(publication_site + "/publications.html?sort=publication_date&dir=asc")
        _wait_catalog(page)
        titles = page.locator("#pub-tbody .td-title")
        assert titles.all_text_contents() == ["Catalog gamma", "Catalog beta", "Catalog alpha"]
        assert page.locator('#pub-tbody time[datetime="2026-01"]').inner_text() == "2026-01"

        latest = page.locator('[data-sort-by="latest_update_date"]')
        latest.click()
        assert titles.all_text_contents() == ["Catalog beta", "Catalog gamma", "Catalog alpha"]
        assert "sort=latest_update_date&dir=desc" in page.url
        latest.click()
        assert titles.all_text_contents() == ["Catalog gamma", "Catalog beta", "Catalog alpha"]
        assert page.locator('#pub-tbody [aria-label="No dated update recorded"]').count() == 1
        page.goto(publication_site + "/publications.html?sort=year&dir=desc")
        _wait_catalog(page)
        assert titles.all_text_contents() == ["Catalog alpha", "Catalog beta", "Catalog gamma"]
        browser.close()


def test_blake_pathway_is_a_single_research_route_without_javascript(real_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(java_script_enabled=False, viewport={"width": 320, "height": 800})
        page.goto(real_site + "/publications.html")
        pathway = 'a[href="blake-pathway.html"]'
        assert page.locator(pathway).count() == 1
        routes = page.get_by_role("region", name="Research Routes and Topic Clusters")
        card = routes.locator(f".cards > {pathway}.card")
        assert card.get_by_role("heading", name="William Blake", exact=True).is_visible()
        card.press("Enter")
        assert page.get_by_role("heading", name="William Blake publication pathway").is_visible()
        browser.close()


def test_year_and_project_pages_are_linked_without_javascript(real_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(java_script_enabled=False, viewport={"width": 320, "height": 800})
        page.goto(real_site + "/publications.html")
        page.get_by_role("link", name="Browse by publication year", exact=True).click()
        assert page.url.endswith("/works/years/")
        page.locator('main a[href="2026.html"]').click()
        assert page.get_by_role("heading", name="Publications from 2026").is_visible()
        page.locator('main a[href^="../Friedman"]').first.click()
        assert page.get_by_role("heading", level=1).is_visible()

        page.goto(real_site + "/software.html")
        page.locator('.repo-title[href="software/docxology--folio.html"]').click()
        assert page.get_by_role("heading", name="FOLIO", exact=True).is_visible()
        assert page.locator('a[href="https://github.com/docxology/FOLIO"]').first.is_visible()
        browser.close()


def _observe_enrichment_consumption(page):
    # Observe actual response parsing so post-response assertions cannot run
    # before the deferred fetch has completed its application callbacks.
    page.add_init_script("""const originalJSON = Response.prototype.json;
Response.prototype.json = function () {
    return originalJSON.call(this).then(data => {
        if (this.url.includes('work-enrichment.json')) window.enrichmentResponseParsed = true;
        return data;
    });
};""")


def test_catalog_startup_and_filters_do_not_download_enrichment(publication_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        requests = _record_requests(page)
        page.goto(publication_site + "/publications.html", wait_until="load")
        _wait_catalog(page)
        assert page.locator("#pub-tbody tr").count() == 3
        assert requests.count("works.json") == 1
        assert "work-enrichment.json" not in requests
        page.get_by_role("button", name="Entomology", exact=True).click()
        assert page.locator("#pub-tbody .td-title").inner_text() == "Catalog beta"
        page.locator("#year-filter").select_option("2025")
        assert page.locator("#pub-tbody tr").count() == 1
        assert "work-enrichment.json" not in requests
        assert page.locator("#pub-table").get_attribute("aria-busy") == "false"
        browser.close()


def test_delayed_abstract_search_keeps_latest_query_and_scope(publication_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        held = []
        page.route("**/data/work-enrichment.json*", lambda route: held.append(route))
        requests = _record_requests(page)
        page.goto(publication_site + "/publications.html", wait_until="load")
        _wait_catalog(page)
        with page.expect_request("**/data/work-enrichment.json*"):
            page.locator("#pub-search").fill("sourceonlyabstract")
        assert page.locator("#pub-table").get_attribute("aria-busy") == "true"
        assert page.locator("#no-results").is_hidden()
        assert (
            "Searching publication abstracts"
            in page.locator("#pub-search-status").inner_text()
        )
        page.locator("#pub-search").fill("latestkeyword")
        page.get_by_role("button", name="Entomology", exact=True).click()
        assert len(held) == 1
        held[0].fulfill(response=held[0].fetch())
        page.wait_for_function(
            "() => document.querySelector('#pub-tbody .td-title')?.textContent === 'Catalog beta' && document.getElementById('pub-table').getAttribute('aria-busy') === 'false'"
        )
        assert page.locator("#pub-search").input_value() == "latestkeyword"
        assert (
            page.get_by_role("button", name="Entomology", exact=True).get_attribute(
                "aria-pressed"
            )
            == "true"
        )
        assert requests.count("work-enrichment.json") == 1
        assert "search-index-core.json" not in requests
        assert page.locator(".search-suggestions").count() == 0
        page.get_by_role("button", name="Reset", exact=True).click()
        page.locator("#pub-search").fill("sourceonlyabstract")
        assert page.locator("#pub-tbody .td-title").inner_text() == "Catalog alpha"
        assert requests.count("work-enrichment.json") == 1
        browser.close()


def test_cleared_query_is_not_reinstated_after_enrichment_finishes(publication_site):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        _observe_enrichment_consumption(page)
        held = []
        page.route("**/data/work-enrichment.json*", lambda route: held.append(route))
        page.goto(publication_site + "/publications.html", wait_until="load")
        _wait_catalog(page)
        with page.expect_request("**/data/work-enrichment.json*"):
            page.locator("#pub-search").fill("sourceonlyabstract")
        page.locator("#pub-search").fill("")
        _wait_catalog(page)
        assert page.locator("#pub-table").get_attribute("aria-busy") == "false"
        held[0].fulfill(response=held[0].fetch())
        page.wait_for_function("() => window.enrichmentResponseParsed === true")
        assert page.locator("#pub-search").input_value() == ""
        assert page.locator("#pub-tbody tr").count() == 3
        assert page.locator("#pub-search-status").is_hidden()
        browser.close()


@pytest.mark.parametrize("failure", ["http", "schema", "missing"])
def test_enrichment_failure_is_explicit_and_retryable(publication_site, failure):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        requests = _record_requests(page)
        page.route(
            "**/data/work-enrichment.json*",
            lambda route: (
                route.fulfill(status=503, body="unavailable")
                if failure == "http"
                else route.fulfill(json={"works": [] if failure == "schema" else {}})
            ),
        )
        page.goto(publication_site + "/publications.html", wait_until="load")
        _wait_catalog(page)
        page.locator("#pub-search").fill("sourceonlyabstract")
        page.get_by_role("button", name="Retry abstract search", exact=True).wait_for()
        assert (
            "temporarily unavailable" in page.locator("#pub-search-status").inner_text()
        )
        assert page.locator("#no-results").is_hidden()
        assert page.locator("#pub-table").get_attribute("aria-busy") == "false"
        page.unroute("**/data/work-enrichment.json*")
        page.get_by_role("button", name="Retry abstract search", exact=True).click()
        page.wait_for_function(
            "() => document.querySelector('#pub-tbody .td-title')?.textContent === 'Catalog alpha' && document.getElementById('pub-table').getAttribute('aria-busy') === 'false'"
        )
        assert page.locator("#pub-search-status").is_hidden()
        assert requests.count("work-enrichment.json") == 2
        browser.close()


@pytest.mark.parametrize("javascript", [True, False])
def test_unavailable_catalog_preserves_server_rendered_native_links(
    publication_site, javascript
):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block", java_script_enabled=javascript)
        page.route(
            "**/data/works.json*",
            lambda route: route.fulfill(status=503, body="unavailable"),
        )
        page.goto(publication_site + "/publications.html", wait_until="load")
        if javascript:
            page.wait_for_function(
                "() => document.getElementById('result-count').textContent === 'Interactive catalog unavailable'"
            )
            page.locator("#pub-search").fill("anything")
        assert page.locator("#pub-tbody tr").count() == 50
        assert (
            page.locator("#pub-tbody .td-title a")
            .first.get_attribute("href")
            .startswith("works/")
        )
        assert page.locator("#pub-tbody .td-title a").first.is_visible()
        browser.close()


def test_real_catalog_hydrates_without_scheduler_yield(real_site):
    from playwright.sync_api import sync_playwright

    total = len(json.loads((REPO_ROOT / "data/works.json").read_text())["works"])
    assert total > 50
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        errors = []
        page.on(
            "console",
            lambda message: (
                errors.append(message.text) if message.type == "error" else None
            ),
        )
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(DELETE_SCHEDULER_YIELD)
        page.goto(real_site + "/publications.html", wait_until="load")
        page.wait_for_function(
            f"() => document.getElementById('result-count').textContent === '50 of {total} shown'"
        )
        assert (
            page.evaluate("() => typeof (window.scheduler && window.scheduler.yield)")
            == "undefined"
        )
        assert page.locator("#pub-tbody tr").count() == 50
        assert page.locator("#pub-table").get_attribute("aria-busy") == "false"
        assert page.locator("#no-results").is_hidden()
        # Hydration committed the interactive controls, not just the server-rendered rows.
        assert (
            page.locator("#pub-load-more").text_content()
            == f"Load more ({total - 50} of {total} remaining)"
        )
        assert page.locator("#year-filter option").count() > 1
        page.locator("#pub-load-more").click()
        assert page.locator("#pub-tbody tr").count() == 100
        assert errors == []
        browser.close()


def test_sorting_keeps_catalog_bounded_and_load_more_moves_keyboard_focus(
    publication_site,
):
    from playwright.sync_api import sync_playwright

    works = [
        {
            "num": number,
            "year": 2026,
            "citation_key": f"PublicFixture{number}",
            "title": f"Fixture work {number:03d}",
            "authors": ["Public Author"],
            "domain": "🧠",
            "type": "Paper",
            "venue": "Public Fixture",
        }
        for number in range(1, 124)
    ]
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(service_workers="block")
        page.route(
            "**/data/works.json*", lambda route: route.fulfill(json={"works": works})
        )
        requests = _record_requests(page)
        page.goto(publication_site + "/publications.html")
        page.wait_for_function(
            '() => document.getElementById("result-count").textContent === "50 of 123 shown"'
        )
        page.get_by_role("button", name="Sort by Title", exact=True).click()
        assert page.locator("#pub-tbody tr").count() == 50
        page.locator("#pub-load-more").click()
        assert page.locator("#pub-tbody tr").count() == 100
        assert (
            page.evaluate("() => document.activeElement.textContent")
            == "Fixture work 051"
        )
        page.get_by_role("button", name="Sorted by Title ascending", exact=True).click()
        assert page.locator("#pub-tbody tr").count() == 50
        page.locator("#pub-load-more").click()
        page.locator("#pub-load-more").click()
        assert page.locator("#pub-tbody tr").count() == len(works)
        assert page.locator("#pub-load-more").is_hidden()
        assert page.locator("#pub-tbody .td-title").all_text_contents() == [
            work["title"] for work in reversed(works)
        ]
        assert "work-enrichment.json" not in requests
        browser.close()
