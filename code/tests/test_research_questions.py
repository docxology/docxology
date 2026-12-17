"""The addressable text, public search records and linked data must agree."""

import json
import re
import sys
from html import escape, unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code" / "src"))

from docxology_tools.content_audit import ContentPage  # noqa: E402
from docxology_tools.research_questions import QUESTIONS, TOPICS, term_url  # noqa: E402
from docxology_tools.site_nav import SITE_ORIGIN  # noqa: E402
from docxology_tools.pillar_content import guides  # noqa: E402
import build_search_index  # noqa: E402
import build_work_pages  # noqa: E402


def structured_data(page):
    return [
        json.loads(body)
        for body in re.findall(
            r'<script type="application/ld\+json">\s*(.*?)\s*</script>', page, re.S
        )
    ]


def test_question_and_answer_identifiers_resolve_to_the_visible_text():
    works = json.loads((ROOT / "data/works.json").read_text())["works"]
    for filename in ["questions.html", *(p["filename"] for p in guides(works))]:
        page = (ROOT / filename).read_text()
        content = ContentPage(page)
        graph = structured_data(page)[0]["@graph"]
        faq = next(node for node in graph if node["@type"] == "FAQPage")
        assert faq["@id"].split("#")[1] in content.ids
        for item in faq["mainEntity"]:
            assert item["url"] == item["@id"]
            slug = item["url"].split("#")[1]
            assert slug in content.ids
            assert any(
                link["href"] == "#" + slug and link["text"] == item["name"]
                for link in content.links
            )
            answer = item["acceptedAnswer"]
            aid = answer["@id"].split("#")[1]
            match = re.search(f'<p id="{aid}">(.*?)</p>', page, re.S)
            assert (
                match and unescape(re.sub(r"<[^>]+>", "", match[1])) == answer["text"]
            )
        if filename == "questions.html":
            assert len(faq["mainEntity"]) == len(QUESTIONS)
            assert set(TOPICS).issubset(content.ids)
            for slug, (label, route) in TOPICS.items():
                assert f'<h2 id="topic-{slug}">{escape(label)}</h2>' in page
                assert f'href="{route}" aria-label="Explore {escape(label)}"' in page
            for q, entity in zip(QUESTIONS, faq["mainEntity"], strict=True):
                assert entity["url"] == SITE_ORIGIN + q.href
                assert entity["acceptedAnswer"]["text"] == q.answer
                links = [
                    q.work,
                    *(url for _, url in q.resources if url.startswith("https://")),
                ]
                if q.repo:
                    links.extend([q.project, q.github])
                assert entity["acceptedAnswer"]["citation"] == [
                    (u if u.startswith("https:") else SITE_ORIGIN + u) for u in links
                ]
                assert all(f'href="{u}"' in page for u in links)
                assert all(f'href="{u}"' in page for _, u in q.resources)
        else:
            article = next(node for node in graph if node["@type"] == "Article")
            assert all(
                n["@id"].split("#")[1] in content.ids for n in article["hasPart"]
            )
            assert 'href="software/' in page and 'href="questions.html#' in page


def test_every_answer_is_individually_searchable_and_reachable_from_its_sources():
    pages = {
        url: (title, summary)
        for _, _, title, url, summary, _ in build_search_index.static_pages()
    }
    assert "/questions.html" in pages
    for q in QUESTIONS:
        assert pages["/" + q.href] == (q.title, q.answer)
        for source in (q.work, q.project):
            if source:
                assert f'href="../{q.href}"' in (ROOT / source).read_text()
        assert all(term_url(t.upper()) == q.href for t in q.terms)


def test_deep_links_do_not_turn_unmatched_keywords_into_search_urls():
    assert term_url("  Active   Inference ") == "questions.html#active-inference"
    assert term_url("inference from an unknown source") == ""
    assert "href=" not in build_work_pages.keyword_html("a < b")
    assert "a &lt; b" in build_work_pages.keyword_html("a < b")
    assert 'href="../questions.html#gnn"' in build_work_pages.keyword_html("GNN")


def test_domain_item_lists_follow_the_visible_order():
    for path in ROOT.glob("domain-*.html"):
        html = path.read_text()
        collection = next(
            obj for obj in structured_data(html) if obj["@type"] == "CollectionPage"
        )
        assert collection["mainEntity"]
        for group in collection["mainEntity"]:
            section = group["@id"].split("#")[1]
            body = html.split(f'id="{section}"', 1)[1].split("</section>", 1)[0]
            offset = 0
            for i, entry in enumerate(group["itemListElement"], 1):
                assert entry["position"] == i
                link = entry["url"].removeprefix(SITE_ORIGIN)
                offset = body.index(f'href="{link}"', offset) + 1
