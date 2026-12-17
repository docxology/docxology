#!/usr/bin/env python3
"""Generate or verify five research guides and their companion Questions page."""

import argparse
from html import escape, unescape
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402
from docxology_tools.build_stamp import footer_build_stamp_html  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    breadcrumb_list_jsonld,
    render_breadcrumb,
    render_nav_domain,
    render_pillar_head,
)

from docxology_tools.research_questions import topic_links  # noqa: E402

UPDATED = "2026-12-16"

STYLE_BLOCK = """
        .pillar-content{max-width:880px;margin:0 auto;overflow-wrap:anywhere;padding:8rem clamp(1rem,4vw,1.5rem) 4rem;line-height:1.8;color:var(--text-primary)}
        .pillar-content [id]{scroll-margin-top:4rem}
        .pillar-content a:hover,.pillar-content a:focus-visible{color:var(--text-primary)}
        .pillar-content :target>h2,.pillar-content :target>h3{border-left:3px solid var(--gold);padding-left:.75rem}
        .pillar-content .guide-links{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;list-style:none;margin:.5rem 0 2rem}
        .pillar-content .guide-links li{margin:0}
        .guide-links a{display:inline-block;color:var(--gold-bright);font-weight:600}
        .pillar-content .anchor-link{opacity:1}
        .pillar-header{margin-bottom:2.5rem;text-align:left;border-bottom:1px solid var(--border);padding-bottom:1.5rem}
        .pillar-header h1{font-family:Georgia,'Times New Roman',serif;font-size:clamp(2.2rem,4.5vw,3.4rem);line-height:1.15;margin-bottom:1rem;color:var(--text-primary)}
        .pillar-meta{font-size:.9rem;color:var(--text-secondary);display:flex;flex-wrap:wrap;gap:1.5rem;margin-top:1rem}
        .pillar-meta span strong{color:var(--silver-bright)}
        .pillar-content h2{font-family:Georgia,'Times New Roman',serif;font-size:1.75rem;margin:2.5rem 0 1rem;color:var(--text-primary);border-bottom:1px solid var(--border);padding-bottom:.5rem}
        .pillar-content h3{font-size:1.25rem;margin:1.8rem 0 .75rem;color:var(--gold)}
        .pillar-content p{margin-bottom:1.4rem;font-size:1.02rem;color:var(--text-secondary)}
        .pillar-content ul,.pillar-content ol{margin:1rem 0 1.5rem 1.5rem;color:var(--text-secondary)}
        .pillar-content li{margin-bottom:.5rem;font-size:1rem}
        .answer-box{background:var(--bg-card);border-left:4px solid var(--gold);padding:1.4rem;margin-bottom:2rem;border-radius:0 8px 8px 0}
        .answer-box p{margin-bottom:0;font-size:1.1rem;color:var(--text-primary);font-weight:500;line-height:1.7}
        .callout-card{background:var(--bg-card);border:1px solid var(--border);border-radius:8px;padding:1.4rem;margin:1.5rem 0}
        .callout-card h4{color:var(--gold);margin-bottom:.5rem;font-size:1rem;text-transform:uppercase;letter-spacing:.05em}
        .faq-block{margin-top:3rem;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;padding:clamp(1rem,4vw,2rem)}
        .faq-item{margin-bottom:1.75rem;border-bottom:1px solid var(--border);padding-bottom:1.25rem}
        .faq-item a[href^="#faq-"]{color:inherit;text-decoration-color:var(--gold)}
        .faq-item:last-child{margin-bottom:0;border-bottom:none;padding-bottom:0}
        .faq-item h3{font-size:1.15rem;color:var(--text-primary);margin-bottom:.5rem}
"""


def render_page(
    filename: str,
    title: str,
    description: str,
    og_image: str,
    eyebrow: str,
    h1_text: str,
    answer_lead: str,
    sections: list[tuple[str, str]],
    section_links: list[tuple[str, str]],
    faqs: list[tuple[str, str, str]],
    domain_url: str,
    domain_name: str,
    terms: list[str],
    citation_urls: list[str],
) -> str:
    footer_stamp = footer_build_stamp_html()
    from docxology_tools.title_policy import clip_title  # noqa: PLC0415

    # SERP title budget: only the <title> element carries the clipped form.
    # og:title, twitter:title, and the JSON-LD headline carry the full title;
    # the on-page <h1> stays full-length via h1_text.
    serp_title = clip_title(title)
    canonical_url = f"https://danielarifriedman.com/{filename}"
    trail = [("Home", ""), ("Domains", "domains.html"), (terms[0], filename)]
    faq_items = [
        {
            "@type": "Question",
            "@id": f"{canonical_url}#faq-{slug}",
            "url": f"{canonical_url}#faq-{slug}",
            "name": q,
            "acceptedAnswer": {
                "@type": "Answer",
                "@id": f"{canonical_url}#answer-{slug}",
                # FAQ prose contains only inline links. Keep the same visible words.
                "text": unescape(re.sub(r"</?a\b[^>]*>", "", a)),
            },
        }
        for slug, q, a in faqs
    ]
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": f"{canonical_url}#article",
                "isPartOf": {"@id": "https://danielarifriedman.com/#website"},
                "headline": title,
                "description": description,
                "url": canonical_url,
                "author": {"@id": "https://danielarifriedman.com/#person"},
                "publisher": {"@id": "https://danielarifriedman.com/#person"},
                "datePublished": "2026-08-14",
                "dateModified": UPDATED,
                "hasPart": [
                    {
                        "@type": "WebPageElement",
                        "@id": f"{canonical_url}#{slug}",
                        "name": heading,
                    }
                    for (slug, _), (heading, _) in zip(
                        section_links, sections, strict=True
                    )
                ],
                "citation": citation_urls,
                "inLanguage": "en-US",
                "mainEntityOfPage": canonical_url,
                "about": [{"@type": "DefinedTerm", "name": t} for t in terms],
            },
            {
                "@type": "FAQPage",
                "@id": f"{canonical_url}#faq",
                "mainEntity": faq_items,
            },
            breadcrumb_list_jsonld(trail),
        ],
    }

    guide_links = "\n".join(
        f'<li><a href="#{slug}">{escape(label)}</a></li>'
        for slug, label in [*section_links, ("faq", "Frequently asked questions")]
    )
    sec_str = "\n\n".join(
        f'        <section id="{slug}">\n'
        f"            <h2>{escape(heading)}</h2>\n"
        f"            {body}\n"
        "        </section>"
        for (slug, _), (heading, body) in zip(section_links, sections, strict=True)
    )
    faq_str = "\n".join(
        f'            <div id="faq-{slug}" class="faq-item">'
        f'<h3><a href="#faq-{slug}">{escape(q)}</a></h3>'
        f'<p id="answer-{slug}">{a}</p></div>'
        for slug, q, a in faqs
    )

    return (
        render_pillar_head(
            title=title,
            serp_title=serp_title,
            description=description,
            canonical_path=filename,
            og_image=og_image,
            style=STYLE_BLOCK,
            jsonld=jsonld,
        )
        + f"""<body>
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav_domain(active="domains")}
{render_breadcrumb(trail)}
    <main id="main" class="pillar-content">
        <article id="article">
        <header class="pillar-header">
            <p class="eyebrow" style="color:var(--gold);font-weight:600;text-transform:uppercase;letter-spacing:0.08em;font-size:0.85rem;margin-bottom:0.5rem;">{escape(eyebrow)}</p>
            <h1>{escape(h1_text)}</h1>
            <div class="pillar-meta">
                <span>Author: <strong>Daniel Ari Friedman, PhD</strong></span>
                <span>Affiliation: <strong>Active Inference Institute</strong></span>
                <span>Last updated: <strong><time datetime="{UPDATED}">{UPDATED}</time></strong></span>
                <span>Domain: <a href="{domain_url}" style="color:var(--gold);">{domain_name}</a></span>
            </div>
        </header>

        <div class="answer-box">
            <p>{answer_lead}</p>
        </div>

        <div role="navigation" aria-label="On this page">
            <strong>On this page</strong>
            <ul class="guide-links">{guide_links}</ul>
        </div>

{sec_str}
        </article>

        <section id="faq" class="faq-block">
            <h2 style="font-size:1.6rem;margin-top:0;border-bottom:none;">Frequently Asked Questions</h2>
{faq_str}
        </section>
        {topic_links(domain_url)}
    </main>

    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <p>Daniel Ari Friedman, PhD · <a href="https://activeinference.institute/">Active Inference Institute</a> · <a href="./">danielarifriedman.com</a></p>
        <div class="footer-links">
            <a href="./">Home</a>
            <a href="publications.html">Publications</a>
            <a href="domains.html">Domains</a>
            <a href="software.html">Software</a>
            <a href="questions.html">Questions</a>
            <a href="discovery.html">Discovery</a>
            <a href="cite-verify.html">Cite &amp; Verify</a>
        </div>
        {footer_stamp}
    </footer>
{INTERACTIVE_SCRIPTS}
    {MENU_ESC_SCRIPT}
</body>
</html>
"""
    )


QUESTIONS_CSS = """
        .questions{max-width:1120px;margin:auto;padding:8rem clamp(1rem,4vw,2rem) 4rem;color:var(--text-primary);overflow-wrap:anywhere}
        .questions header{border-block:4px double var(--border-hover);padding:1.3rem 0;margin:0 0 2rem}
        .questions h1{font-size:clamp(2.25rem,6vw,4.5rem);text-transform:uppercase;line-height:1.1;letter-spacing:-.035em}
        .questions header p{color:var(--text-secondary);max-width:65ch;font-size:1.05rem;line-height:1.6;margin-top:.85rem}
        .questions a{color:inherit;text-decoration:underline;text-decoration-color:var(--red);text-underline-offset:.22em}
        .questions a:hover,.questions a:focus-visible{text-decoration-thickness:3px}
        .question-columns{display:grid;grid-template-columns:minmax(13.5rem,1fr) minmax(0,3fr);gap:clamp(1.5rem,5vw,4.5rem);align-items:start}
        .question-index{position:sticky;top:8rem;display:grid;font-size:.96rem}
        .question-index a{padding:.62rem .1rem;border-bottom:1px solid var(--border);display:flex;align-items:baseline;gap:.65rem;text-decoration:none}
        .question-index a:hover,.question-index a:focus-visible{background:var(--bg-card);text-decoration:underline}
        .question-index strong,.question-index span,.question-meta,.question-topic>a{font:600 .78rem/1.55 ui-monospace,monospace;letter-spacing:.055em;text-transform:uppercase;color:var(--text-secondary)}
        .question-index strong{border-top:3px solid var(--red);padding:.65rem 0}
        .question-group{padding:0;margin:0 0 3.5rem}
        .questions [id]{scroll-margin-top:3.5rem}
        .question-topic{display:flex;justify-content:space-between;gap:1rem;align-items:baseline;border-bottom:3px double var(--border-hover);padding-bottom:.85rem}
        .question-topic h2{font-size:clamp(1.25rem,2.6vw,1.7rem);line-height:1.2;color:inherit}
        .question-topic>a{flex-shrink:0}
        /* Reserve the same space before and after a fragment jump. */
        .question{padding:1.5rem 1rem;border-bottom:1px solid var(--border)}
        .question:target{background:var(--bg-card);box-shadow:-4px 0 var(--red)}
        .question h3{font:700 clamp(1.3rem,2.6vw,1.7rem)/1.25 Georgia,serif;color:inherit}
        .question h3 a{text-decoration:none}
        .question h3 a:hover,.question h3 a:focus-visible{text-decoration:underline}
        .question p{font-size:1.03rem;line-height:1.72;margin:.8rem 0 1rem;color:var(--text-secondary)}
        .question-sources{display:grid;gap:.5rem;font-size:.92rem;line-height:1.55}
        .question-meta{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;margin-top:.35rem;letter-spacing:.015em;text-transform:none}
        @media(max-height:650px){.question-index{position:static}}
        @media(max-width:760px){
            .question-columns{display:block}
            .question-index{position:static;grid-template-columns:1fr 1fr;gap:0 1rem;margin-bottom:2rem}
            .question-index strong{grid-column:1/-1}
            .question-index a{font-size:.88rem;line-height:1.4;gap:.3rem}
            .question-index span{display:none}
            .question p{font-size:1rem}
        }
        @media print{.questions{padding:0}.question-columns{display:block}.question-index{display:none}.question{break-inside:avoid}}
"""


def render_questions(works: list[dict]) -> str:
    """Render visible answers, citations and structured data from the same records."""
    from docxology_tools.research_questions import DESCRIPTION, QUESTIONS, TITLE, TOPICS
    from docxology_tools.site_nav import SITE_ORIGIN, canonical_work_key
    from docxology_tools.software_table import iter_software_rows

    catalog = {w["citation_key"]: w for w in works}
    repos = {row.url for row in iter_software_rows()}
    trail = [("Home", ""), ("Questions", "questions.html")]
    index, groups, entities = [], [], []
    for number, (slug, (label, route)) in enumerate(TOPICS.items(), 1):
        index.append(
            f'<a href="#{slug}"><span aria-hidden="true">{number:02}</span>{escape(label)}</a>'
        )
        cards = []
        for q in QUESTIONS:
            if q.topic != slug:
                continue
            work = catalog[q.key]
            if canonical_work_key(q.key) != q.key:
                raise ValueError(f"Noncanonical question source: {q.key}")
            sources = [SITE_ORIGIN + q.work]
            actions = []
            for resource_label, href in q.resources:
                if href.startswith("https://"):
                    sources.append(href)
                actions.append(f'<a href="{escape(href)}">{escape(resource_label)}</a>')
            if q.repo:
                if not q.project or q.github not in repos:
                    raise ValueError(f"Uncataloged question project: {q.repo}")
                sources.extend([SITE_ORIGIN + q.project, q.github])
                project_label = (
                    "Related implementation"
                    if q.slug == "active-inference"
                    else "Project"
                )
                actions.extend(
                    [
                        f'<a href="{q.project}">{project_label} · {escape(q.repo.split("/")[1])}</a>',
                        f'<a href="{escape(q.github)}" aria-label="GitHub · {escape(q.repo)}">GitHub ↗</a>',
                    ]
                )
            actions.append(
                f'<a href="#{q.slug}" aria-label="Permalink · {escape(q.title)}">Permalink</a>'
            )
            title = escape(q.title)
            answer = escape(q.answer)
            cards.append(f"""
                <article class="question" id="{q.slug}" aria-labelledby="title-{q.slug}">
                    <h3 id="title-{q.slug}"><a href="#{q.slug}">{title}</a></h3>
                    <p id="answer-{q.slug}">{answer}</p>
                    <div class="question-sources">
                        <div><strong>Source · {work["year"]}</strong> &nbsp;<a href="{q.work}">{escape(work["title"])}</a></div>
                        <div class="question-meta">{"".join(actions)}</div>
                    </div>
                </article>""")
            entities.append(
                {
                    "@type": "Question",
                    "@id": SITE_ORIGIN + q.href,
                    "url": SITE_ORIGIN + q.href,
                    "name": q.title,
                    "keywords": list(q.terms),
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "@id": SITE_ORIGIN + "questions.html#answer-" + q.slug,
                        "text": q.answer,
                        "citation": sources,
                    },
                }
            )
        groups.append(f"""
            <section id="{slug}" class="question-group" aria-labelledby="topic-{slug}">
                <div class="question-topic">
                    <h2 id="topic-{slug}">{escape(label)}</h2>
                    <a href="{route}" aria-label="Explore {escape(label)}">Explore →</a>
                </div>
{"".join(cards)}
                <p class="question-meta"><a href="#topics">Back to topics ↑</a></p>
            </section>""")
    if len(entities) != len(QUESTIONS) or len({q.href for q in QUESTIONS}) != len(
        QUESTIONS
    ):
        raise ValueError("Unknown question topic or duplicate question ID")
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "FAQPage",
                "@id": SITE_ORIGIN + "questions.html#main",
                "url": SITE_ORIGIN + "questions.html",
                "name": TITLE,
                "description": DESCRIPTION,
                "inLanguage": "en-US",
                "isPartOf": {"@id": SITE_ORIGIN + "#website"},
                "author": {"@id": SITE_ORIGIN + "#person"},
                "mainEntity": entities,
            },
            breadcrumb_list_jsonld(trail),
        ],
    }
    return (
        render_pillar_head(
            title=TITLE,
            description=DESCRIPTION,
            canonical_path="questions.html",
            og_image="og-domains.jpg",
            style=QUESTIONS_CSS,
            jsonld=graph,
        )
        + f"""<body>
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav_domain(active="")}
{render_breadcrumb(trail)}
    <main id="main" class="questions">
        <header>
            <h1>Research questions</h1>
            <p>What can an ant trail tell us about decision-making? When do two studies share the same error? Explore Daniel Ari Friedman’s research through {len(QUESTIONS)} questions, with links to the original work and code.</p>
        </header>
        <div class="question-columns">
            <div id="topics" class="question-index" role="navigation" aria-label="Question topics">
                <strong>Browse by topic</strong>
                {"".join(index)}
            </div>
            <div>{"".join(groups)}</div>
        </div>
    </main>
    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <div class="footer-links">
            <a href="./">Home</a>
            <a href="publications.html">Publications</a>
            <a href="domains.html">Domains</a>
            <a href="software.html">Software</a>
            <a href="search.html">Search</a>
            <a href="discovery.html">Discovery</a>
            <a href="cite-verify.html">Cite &amp; Verify</a>
        </div>
        {footer_build_stamp_html()}
    </footer>
{INTERACTIVE_SCRIPTS}
    {MENU_ESC_SCRIPT}
</body>
</html>
"""
    )


def render_outputs(*, output_root: Path = REPO_ROOT) -> dict[Path, str]:
    """Render every source-owned pillar page without writing it."""
    import json

    from docxology_tools.pillar_content import guides

    works = json.loads((REPO_ROOT / "data/works.json").read_text(encoding="utf-8"))[
        "works"
    ]
    outputs = {
        output_root / guide["filename"]: render_page(**guide) for guide in guides(works)
    }
    outputs[output_root / "questions.html"] = render_questions(works)
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if any shared-rendered pillar page is stale",
    )
    args = parser.parse_args()
    outputs = render_outputs()
    stale = stale_output_paths(outputs, repo_root=REPO_ROOT)
    if args.check:
        if stale:
            paths = ", ".join(path.relative_to(REPO_ROOT).as_posix() for path in stale)
            raise SystemExit(f"Stale generated pillar pages: {paths}")
        print(f"checked {len(outputs)} shared-rendered pillar pages")
        return
    write_output_texts(outputs, repo_root=REPO_ROOT)
    for path in outputs:
        print(f"Wrote {path.relative_to(REPO_ROOT)}")

    print("Generated the research guides and Questions page.")


if __name__ == "__main__":
    main()
