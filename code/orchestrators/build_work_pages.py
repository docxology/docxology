#!/usr/bin/env python3
"""Generate per-work HTML landing pages from data/works.json."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
WORKS_DIR = REPO_ROOT / "works"
ENRICHMENT_OUT = REPO_ROOT / "data" / "work-enrichment.json"
GENERATED_PAGE_MARKER = "<!-- docxology:generated-work-page; ownership=renderer -->"

from docxology_tools.generated_outputs import (  # noqa: E402
    generated_output_files,
    read_generated_output_text,
    remove_generated_output,
    safe_generated_output_path,
    stale_output_paths,
    stable_generated_output_timestamp,
    write_output_texts,
)
from docxology_tools.build_stamp import footer_build_stamp_html, reuse_on_disk_stamp  # noqa: E402
from docxology_tools.review_2026 import review_link  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    CITE_EXPORT_SCRIPT_TAG,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    SITE_ORIGIN,
    breadcrumb_jsonld_script,
    canonical_work_key,
    clip_description,
    compact_html_whitespace as _compact_html_whitespace,
    domain_page_href,
    render_breadcrumb,
    render_nav,
)
from docxology_tools.research_questions import term_url, topic_links  # noqa: E402
from docxology_tools.report_paths import generated_timestamp  # noqa: E402
from docxology_tools.publication_revisions import revision_notice_html  # noqa: E402
from docxology_tools.abstract_text import abstract_display_text  # noqa: E402
from docxology_tools.paper_artifacts import (  # noqa: E402
    PaperResources,
    ReleasePDF,
    read_source_text,
    source_file,
    source_paths,
)
from docxology_tools.paper_gallery import figure_gallery_html, software_gallery_html  # noqa: E402
from docxology_tools.work_visuals import (  # noqa: E402
    OG_HEIGHT,
    OG_WIDTH,
    cover_alt_text,
    domain_og_fallback,
    load_software_media,
    load_work_covers_manifest,
    render_graphical_abstract_svg,
    software_media_for_work,
)
from docxology_tools.software_project_pages import software_project_path_from_fragment  # noqa: E402
from docxology_tools.software_table import (  # noqa: E402
    MARKDOWN_LINK_RE,
    iter_software_rows,
    paper_path,
    software_catalog_fragment,
)  # noqa: E402
from docxology_tools.citation_metadata import (  # noqa: E402
    citation_evidence_gap,
    citation_role,
    journal_fields,
    publication_date,
)
from docxology_tools.author_entities import (  # noqa: E402
    author_entity,
    load_author_records,
    verified_author_types,
)
from docxology_tools.series_catalog import series_hub_summary  # noqa: E402
from docxology_tools.work_schema import work_schema_type, work_schema_urls  # noqa: E402
from build_work_years import archive_year_for, work_href, year_anchor  # noqa: E402


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


# Ordered (display label, publishing-status label) for the 8 platforms a work may
# live on. The status label matches the present/missing strings emitted into
# data/publishing-status.json (the generated source of truth); the display label is
# what the work page shows.
PLATFORMS: list[tuple[str, str]] = [
    ("Zenodo", "Zenodo (DOI)"),
    ("GitHub", "GitHub"),
    ("arXiv", "arXiv"),
    ("OSF", "OSF"),
    ("HuggingFace", "HuggingFace"),
    ("Software Heritage", "IPFS/Software-Heritage"),
    ("PyPI", "PyPI"),
    ("Full documentation", "personal-site canonical page"),
]


def _cover_entry_for(work: dict) -> dict | None:
    """Return verified work cover metadata for canonical work pages when available."""
    if "_cover" in work:
        return work["_cover"]
    key = canonical_work_key(work["citation_key"])
    return load_work_covers_manifest(REPO_ROOT).get(key)


def _cover_image_meta(work: dict, cover: dict | None = None) -> tuple[str, int, int]:
    """Return absolute 1200x630 social preview URL and dimensions for a work page."""
    if cover is None:
        cover = _cover_entry_for(work)
    if cover:
        og_path = str(cover.get("og_path") or "").strip()
        if og_path:
            return (
                f"https://danielarifriedman.com/{og_path.lstrip('/')}",
                int(cover.get("og_width") or OG_WIDTH),
                int(cover.get("og_height") or OG_HEIGHT),
            )
        # Legacy manifests only carry the 384x202 hero WebP.  Social tags stay
        # on a 1200x630 JPEG until the manifest is regenerated with OG cards.
        return (
            f"https://danielarifriedman.com/{domain_og_fallback(str(work.get('domain') or ''))}",
            OG_WIDTH,
            OG_HEIGHT,
        )
    return "https://danielarifriedman.com/og-publications.jpg", OG_WIDTH, OG_HEIGHT


def _software_figures_for(
    work: dict, resources: PaperResources, source_repo: str
) -> list[dict]:
    """Return curated software figures associated with this work."""
    if "_software_figures" in work:
        return work["_software_figures"]
    media = load_software_media(REPO_ROOT)
    rows = {
        software_catalog_fragment(row.url): row
        for row in iter_software_rows()
        if software_catalog_fragment(row.url)
    }
    return software_media_for_work(work, resources, media, rows, source_repo)


def load_publishing_status() -> dict[str, dict]:
    """Map canonical_page (== each work's docs_path) -> its publishing-status entry."""
    path = REPO_ROOT / "data" / "publishing-status.json"
    if not path.is_file():
        return {}
    with open(path, encoding="utf-8") as f:
        entries = json.load(f)
    return {e["canonical_page"]: e for e in entries if e.get("canonical_page")}


def load_blake_pathway_keys() -> frozenset[str]:
    """Citation keys listed on the Blake publication pathway (``data/blake-index.json``)."""
    path = REPO_ROOT / "data" / "blake-index.json"
    if not path.is_file():
        return frozenset()
    with open(path, encoding="utf-8") as f:
        index = json.load(f)
    return frozenset(
        item["citation_key"]
        for item in index.get("works", [])
        if item.get("citation_key")
    )


def blake_pathway_button(work: dict) -> str:
    """Link Blake-pathway works back to the pathway hub so it has internal referrers."""
    if work.get("citation_key") not in _blake_pathway_keys():
        return ""
    return '\n<a class="btn btn-outline" href="../blake-pathway.html">Blake publication pathway</a>'


_BLAKE_KEYS: frozenset[str] | None = None


def _blake_pathway_keys() -> frozenset[str]:
    global _BLAKE_KEYS
    if _BLAKE_KEYS is None:
        _BLAKE_KEYS = load_blake_pathway_keys()
    return _BLAKE_KEYS


def _unique_edition_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Duplicate published edition JSON field")
    return fields


def load_published_editions(root: Path, works: list[dict]) -> dict[str, str]:
    """Read reviewed Leanpub listings bound to the current citation identities."""
    path = source_file(root, "data/published-editions.json")
    if path is None:
        return {}
    payload = json.loads(
        read_source_text(path, limit=65536), object_pairs_hook=_unique_edition_fields
    )
    if (
        not isinstance(payload, dict)
        or set(payload) != {"schema_version", "editions"}
        or type(payload["schema_version"]) is not int
        or payload["schema_version"] != 1
        or not isinstance(payload["editions"], list)
    ):
        raise ValueError("Invalid published editions registry")
    canonical_dois = {work["citation_key"]: work.get("doi") for work in works}
    links: dict[str, str] = {}
    seen_urls: set[str] = set()
    for entry in payload["editions"]:
        if (
            not isinstance(entry, dict)
            or set(entry) != {"citation_key", "doi", "provider", "url"}
            or any(not isinstance(value, str) or not value for value in entry.values())
        ):
            raise ValueError("Invalid published edition association")
        key, url = entry["citation_key"], entry["url"]
        if key not in canonical_dois:
            raise ValueError("Unknown citation key in published editions registry")
        if entry["doi"] != canonical_dois[key]:
            raise ValueError(f"Published edition DOI mismatch for {key}")
        if entry["provider"] != "leanpub" or not re.fullmatch(
            r"https://leanpub\.com/[a-z0-9]+(?:-[a-z0-9]+)*", url
        ):
            raise ValueError(f"Unsupported published edition provider or URL for {key}")
        if key in links or url in seen_urls:
            raise ValueError(f"Duplicate published edition association for {key}")
        links[key] = url
        seen_urls.add(url)
    return links


def load_works() -> list[dict]:
    with open(REPO_ROOT / "data" / "works.json", encoding="utf-8") as f:
        works = json.load(f)["works"]
    pub = load_publishing_status()
    editions = load_published_editions(REPO_ROOT, works)
    author_records = load_author_records(REPO_ROOT)
    for work in works:
        work["publishing"] = pub.get(work.get("docs_path", ""), {})
        if edition := editions.get(work["citation_key"]):
            work["_leanpub_url"] = edition
        work["_author_types"] = verified_author_types(work, author_records)
    return works


PRINCIPAL_LD = {
    "@type": "Person",
    "@id": "https://danielarifriedman.com/#person",
    "name": "Daniel Ari Friedman",
    "url": "https://danielarifriedman.com/",
    "sameAs": [
        "https://orcid.org/0000-0001-6232-9096",
        "https://www.wikidata.org/wiki/Q138781444",
        "https://www.flickr.com/photos/daniel_friedman/",
    ],
}


def author_ld(work: dict) -> dict | list[dict] | None:
    """Emit ordered authors using reviewed entity types and principal identity."""
    names = work.get("authors") or []
    if not names:
        return None
    types = work.get("_author_types", {})
    entities = [author_entity(name, PRINCIPAL_LD, types.get(name)) for name in names]
    return entities[0] if len(entities) == 1 else entities


def display_name(name: str, source_type: str | None = None) -> str:
    '"Family, Given" as a reader-facing "Given Family"; literals unchanged.'
    if source_type in {"Organization", "Unspecified"} or "," not in name:
        return name
    family, _, given = name.partition(",")
    return f"{given.strip()} {family.strip()}".strip()


def byline_html(work: dict) -> str:
    names = work.get("authors") or []
    if not names:
        return '<p class="byline">No individual contributor list is recorded. Consult the source before citing this catalog entry.</p>'
    role = "Edited by " if work.get("contributor_role") == "editor" else ""
    types = work.get("_author_types", {})
    separator = "; " if "Unspecified" in types.values() else ", "
    return f'        <p class="byline">{role}{h(separator.join(display_name(n, types.get(n)) for n in names))}</p>'


def _github_repo(identifiers: dict) -> str:
    gh = identifiers.get("github")
    if isinstance(gh, list):
        gh = gh[0] if gh else ""
    return "" if gh == "[non-public repository]" else str(gh or "")


def platform_link(status_label: str, work: dict) -> str:
    """Absolute URL for a work's presence on the given platform, or '' if not derivable.

    Thin read of the joined publishing-status identifiers (the generated source of truth),
    reusing the same DOI/sameAs URL conventions as json_ld().
    """
    identifiers = work.get("publishing", {}).get("identifiers", {})
    if status_label == "Zenodo (DOI)":
        doi = identifiers.get("zenodo_doi")
        return f"https://doi.org/{doi}" if doi else ""
    if status_label == "GitHub":
        repo = _github_repo(identifiers)
        if not repo:
            return ""
        return repo if repo.startswith("http") else f"https://github.com/{repo}"
    if status_label == "arXiv":
        arxiv = identifiers.get("arxiv")
        if not arxiv:
            return ""
        bare = str(arxiv).split("arXiv.")[-1]
        return f"https://arxiv.org/abs/{bare}"
    if status_label == "OSF":
        osf = identifiers.get("osf")
        return f"https://doi.org/{osf}" if osf else ""
    if status_label == "HuggingFace":
        hf = identifiers.get("huggingface")
        return f"https://huggingface.co/{hf}" if hf else ""
    if status_label == "IPFS/Software-Heritage":
        repo = _github_repo(identifiers)
        if not repo:
            return ""
        origin = repo if repo.startswith("http") else f"https://github.com/{repo}"
        return f"https://archive.softwareheritage.org/browse/origin/directory/?origin_url={origin}"
    if status_label == "PyPI":
        pypi = identifiers.get("pypi")
        return f"https://pypi.org/project/{pypi}/" if pypi else ""
    if status_label == "personal-site canonical page":
        canon = identifiers.get("canonical") or work.get("docs_path", "")
        return f"https://danielarifriedman.com/{canon.rstrip('/')}/" if canon else ""
    return ""


def present_platform_urls(work: dict) -> list[str]:
    """Absolute URLs for the platforms a work is actually present on (deduped, ordered)."""
    present = set(work.get("publishing", {}).get("present_platforms", []))
    urls: list[str] = []
    for _display, status_label in PLATFORMS:
        if status_label in present:
            link = platform_link(status_label, work)
            if link and link not in urls:
                urls.append(link)
    return urls


def platform_availability_card(work: dict) -> str:
    """A meta-card listing all 8 platforms: present ones link out, missing ones are muted."""
    pub = work.get("publishing", {})
    if not pub:
        return ""
    present = set(pub.get("present_platforms", []))
    rows: list[str] = []
    for display, status_label in PLATFORMS:
        if status_label in present:
            link = platform_link(status_label, work)
            label = f'<a href="{h(link)}">{h(display)}</a>' if link else h(display)
            rows.append(f"<li>✅ {label}</li>")
        else:
            rows.append(f'<li class="muted">⬜ {h(display)}</li>')
    return (
        '<div class="meta-card platform-card"><strong>Platform availability</strong>'
        f'<ul class="platform-list">{"".join(rows)}</ul></div>'
    )


def strip_md(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[*_>#|]+", " ", text)
    text = re.sub(r"[<>]", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def section(markdown: str, heading: str) -> str:
    pattern = re.compile(rf"^##+\s+.*{re.escape(heading)}.*?$", re.I | re.M)
    match = pattern.search(markdown)
    if not match:
        return ""
    start = match.end()
    next_heading = re.search(r"^##+\s+", markdown[start:], re.M)
    end = start + next_heading.start() if next_heading else len(markdown)
    return markdown[start:end].strip()


def section_paragraph(markdown: str, heading: str, max_chars: int = 900) -> str:
    raw = section(markdown, heading)
    if not raw:
        return ""
    lines = []
    for line in raw.splitlines():
        line = line.strip()
        if (
            not line
            or line.startswith("|")
            or line.startswith("- ")
            or line.startswith("* ")
        ):
            continue
        lines.append(line)
    text = strip_md(" ".join(lines))
    return text[:max_chars].rstrip()


def bullet_section(markdown: str, heading: str, limit: int = 5) -> list[str]:
    raw = section(markdown, heading)
    items = []
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith(("- ", "* ")):
            item = strip_md(stripped[2:])
            if item:
                items.append(item)
        if len(items) >= limit:
            break
    return items


def keyword_list(markdown: str, limit: int = 12) -> list[str]:
    raw = section(markdown, "Keywords")
    if not raw:
        return []
    text = strip_md(raw.replace("·", ",").replace(";", ","))
    words = [w.strip(" ,.") for w in re.split(r",|\n", text) if w.strip(" ,.")]
    seen: set[str] = set()
    out: list[str] = []
    for word in words:
        key = word.lower()
        if key not in seen:
            seen.add(key)
            out.append(word)
        if len(out) >= limit:
            break
    return out


def enrichment_for(
    work: dict,
    *,
    resources: PaperResources | None = None,
    curated: dict | None = None,
    visible_paths: frozenset[str] | None = None,
) -> dict:
    """Read complete curated content, retaining a source for each displayed field.

    Explicitly empty curated fields and cleared metadata summaries are decisions,
    so they never fall back to stale generated README/SKILL text. Hand-authored
    documentation remains a fallback when the corresponding authoritative field
    is absent. Concepts and contributions are kept apart from findings.
    """
    from urllib.parse import urlsplit

    from docxology_tools.metadata_templates import (
        is_template_method,
        specific_findings,
        specific_method_details,
    )

    resources = resources or work.get("_resources")
    if resources is None:
        resources = PaperResources.load(
            REPO_ROOT, work.get("docs_path") or "", visible_paths
        )
    if curated is None:
        master_path = source_file(
            REPO_ROOT, "papers/paper_metadata.json", visible_paths
        )
        curated = (
            json.loads(master_path.read_text(encoding="utf-8")) if master_path else {}
        )
    if not isinstance(curated, dict):
        raise ValueError("Consolidated paper metadata must be an object")
    folder = resources.folder.name if resources.folder else ""
    entry = curated.get(folder, {})
    if not isinstance(entry, dict):
        raise ValueError(f"Curated metadata must be an object for {folder}")
    metadata = resources.metadata or {}
    sources: dict[str, str] = {}
    master_source = "papers/paper_metadata.json"
    metadata_source = f"{resources.docs_path}metadata.json" if folder else ""
    readme_text = (
        resources.readme.read_text(encoding="utf-8", errors="replace")
        if resources.readme
        else ""
    )
    skill_text = (
        resources.skill.read_text(encoding="utf-8", errors="replace")
        if resources.skill
        else ""
    )
    documents = [
        (readme_text, f"{resources.docs_path}README.md"),
        (skill_text, f"{resources.docs_path}SKILL.md"),
    ]

    def missing_notice(value: str) -> bool:
        return bool(
            re.match(
                r"^(?:No abstract (?:is recorded|is available|available)|"
                r"Detailed local abstract is not available|"
                r"(?:Abstract|Summary) (?:is )?not available)\b",
                value,
                re.I,
            )
        )

    def provenance(value: object) -> dict:
        if not isinstance(value, dict):
            return {}
        result = {}
        for field in ("source", "date", "work_kind", "kind"):
            text = value.get(field)
            if (
                isinstance(text, str)
                and text
                and not text.startswith(("/", "file:", "~/"))
            ):
                result[field] = text
        url = value.get("url")
        if isinstance(url, str):
            try:
                parsed = urlsplit(url)
            except ValueError:
                return result
            if (
                parsed.scheme == "https"
                and parsed.hostname
                and not parsed.username
                and not parsed.password
            ):
                result["url"] = url
        return result

    if "abstract" in entry:
        value = entry["abstract"]
        abstract = value.strip() if isinstance(value, str) else ""
        if abstract and not missing_notice(abstract):
            sources["abstract"] = master_source
        else:
            abstract = ""
    else:
        abstract = ""
        for text, origin in documents:
            candidate = strip_md(section(text, "Abstract"))
            if candidate and not missing_notice(candidate):
                abstract = candidate
                sources["abstract"] = origin
                break

    topic = str(entry.get("topic") or folder.partition("_")[2]).casefold()
    if "keywords" in entry or "tags" in entry:
        keywords = entry.get("keywords", entry.get("tags")) or []
        keyword_source = master_source
    elif "keywords" in metadata or "tags" in metadata:
        keywords = metadata.get("keywords", metadata.get("tags")) or []
        keyword_source = metadata_source
    else:
        keywords, keyword_source = [], ""
        for text, origin in documents:
            candidate = keyword_list(text)
            if len(candidate) == 1 and candidate[0].casefold() == topic:
                candidate = []
            if candidate:
                keywords, keyword_source = candidate, origin
                break
    keywords = (
        list(
            dict.fromkeys(
                word.strip()
                for word in keywords
                if isinstance(word, str) and word.strip()
            )
        )
        if isinstance(keywords, list)
        else []
    )
    if keywords:
        sources["keywords"] = keyword_source

    methods = []
    if "methods" in metadata:
        methods = [
            f"{name} — {description}" if description else name
            for name, description in specific_method_details(metadata.get("methods"))
        ]
        method_source = metadata_source
    else:
        method_source = ""
        for text, origin in documents:
            candidates = bullet_section(text, "Methods", limit=10000)
            candidates = [
                item
                for item in candidates
                if not is_template_method({"name": item.split(" — ", 1)[0]})
            ]
            if candidates:
                methods, method_source = candidates, origin
                break
    if methods:
        sources["methods"] = method_source

    grounded = (
        isinstance(metadata.get("summary_provenance"), dict)
        and metadata["summary_provenance"].get("source") == "full_text.md"
    )
    findings = []
    if "key_findings" in metadata:
        findings = specific_findings(
            metadata.get("key_findings"), *([] if grounded else [abstract])
        )
        finding_source = metadata_source
    else:
        finding_source = ""
        for text, origin in documents:
            candidate = specific_findings(
                bullet_section(text, "Key Findings", limit=10000), abstract
            )
            if candidate:
                findings, finding_source = candidate, origin
                break
    if findings:
        sources["findings"] = finding_source

    concepts = []
    if "key_concepts" in metadata or "concepts" in metadata:
        concepts = [
            str(item).strip()
            for item in metadata.get("key_concepts", metadata.get("concepts")) or []
            if str(item).strip()
        ]
        concept_source = metadata_source
    else:
        concept_source = ""
        for text, origin in documents:
            candidate = bullet_section(
                text, "Key Concepts", limit=10000
            ) or bullet_section(text, "Key Contributions", limit=10000)
            if candidate:
                concepts, concept_source = candidate, origin
                break
    series = series_hub_summary(REPO_ROOT, work["citation_key"])
    if series is not None:
        spec = series["spec"]
        if not abstract:
            span = (
                f" spanning {series['span_start']} to {series['span_end']}"
                if series["span_start"] and series["span_end"]
                else ""
            )
            abstract = (
                f"{spec.overview} This local catalog indexes {series['count']} "
                f"archived video records{span} ({series['transcript_count']} "
                f"bundled transcript files in this repository)."
            )
        sources["abstract"] = series["payload_rel"]
        if not keywords:
            keywords = list(spec.keywords)
            sources["keywords"] = series["payload_rel"]
    if concepts:
        sources["concepts"] = concept_source
    return {
        "citation_key": work["citation_key"],
        "source_revision_review": metadata.get("source_revision_review"),
        "abstract": abstract,
        "keywords": keywords,
        "findings": findings,
        "methods": methods,
        "concepts": concepts,
        "sources": sources,
        "source": next(
            (
                sources[field]
                for field in ("abstract", "findings", "methods", "concepts", "keywords")
                if field in sources
            ),
            "",
        ),
        "abstract_provenance": provenance(metadata.get("abstract_provenance"))
        if abstract
        else {},
        "summary_provenance": provenance(metadata.get("summary_provenance"))
        if methods or findings
        else {},
    }


def enrichment_map(
    works: list[dict],
    *,
    visible_paths: frozenset[str] | None = None,
) -> dict[str, dict]:
    """Load the curated collection and Git-visible source inventory once per batch."""
    visible = source_paths(REPO_ROOT) if visible_paths is None else visible_paths
    master_path = source_file(REPO_ROOT, "papers/paper_metadata.json", visible)
    curated = json.loads(master_path.read_text(encoding="utf-8")) if master_path else {}
    return {
        work["citation_key"]: enrichment_for(
            work,
            resources=work.get("_resources")
            or PaperResources.load(REPO_ROOT, work.get("docs_path") or "", visible),
            curated=curated,
            visible_paths=visible,
        )
        for work in works
    }


def abstract_source_html(enrichment: dict, prefix: str = "../") -> str:
    """Label the overview's public source without exposing review notes.

    Provenance labels and external hosts are the audited values already used by
    the archive. Unknown free-text provenance falls back to the actual public
    source file, rather than being copied into the page.
    """
    from urllib.parse import urlsplit

    from docxology_tools.paper_artifacts import encoded_path

    if not enrichment.get("abstract"):
        return ""
    provenance = enrichment.get("abstract_provenance") or {}
    if not isinstance(provenance, dict):
        provenance = {}
    labels = {
        "papers/paper_metadata.json": ("Curated paper metadata", ""),
        "abridged publisher synopsis": (
            "Abridged publisher synopsis",
            "link.springer.com",
        ),
        "published Summary in NLM JATS full text": (
            "Published Summary (NLM full text)",
            "pmc-oa-opendata.s3.amazonaws.com",
        ),
        "Rendered manuscript Abstract in exact Zenodo v3.6.0 archive": (
            "Archived manuscript abstract",
            "",
        ),
    }
    label, allowed_host = labels.get(provenance.get("source"), ("", ""))
    target = ""
    url = provenance.get("url")
    if allowed_host and isinstance(url, str):
        try:
            parsed = urlsplit(url)
        except ValueError:
            parsed = None
        if (
            parsed
            and parsed.scheme == "https"
            and parsed.netloc == allowed_host
            and not parsed.username
            and not parsed.password
            and not parsed.query
            and not parsed.fragment
        ):
            target = url
    sources = enrichment.get("sources") or {}
    origin = sources.get("abstract", "") if isinstance(sources, dict) else ""
    if isinstance(origin, str):
        if origin == "papers/paper_metadata.json":
            label = label or "Curated paper metadata"
            target = target or prefix + encoded_path(origin)
        elif re.fullmatch(
            r"papers/\d{4}_[^/\\\x00-\x1f]+/(?:README\.md|SKILL\.md|metadata\.json)",
            origin,
        ):
            name = origin.rsplit("/", 1)[-1]
            label = (
                label
                or {
                    "README.md": "Paper overview (README)",
                    "SKILL.md": "Paper documentation (SKILL)",
                    "metadata.json": "Paper metadata",
                }[name]
            )
            target = target or prefix + encoded_path(origin)
        elif origin.startswith("code/data/youtube_") and origin.endswith(".json"):
            label = label or "Cached YouTube channel index"
            target = target or f"{prefix}videos.html"
    if not label:
        return ""
    source = f'<a href="{h(target)}">{h(label)}</a>' if target else h(label)
    return f'<p class="summary-sources abstract-source">Overview source: {source}.</p>'


def resources_for(work: dict) -> PaperResources:
    return work.get("_resources") or PaperResources.load(
        REPO_ROOT, work.get("docs_path", "")
    )


def local_docs_link(path: str) -> str:
    return PaperResources.load(REPO_ROOT, path).docs_url


def full_text_link(docs_path: str) -> str:
    resources = PaperResources.load(REPO_ROOT, docs_path)
    return resources.url(resources.full_text) if resources.full_text else ""


def image_gallery_link_work(docs_path: str) -> str:
    resources = PaperResources.load(REPO_ROOT, docs_path)
    return resources.github_url + "/images" if resources.images else ""


def source_repository_url(
    docs_path: str, resources: PaperResources | None = None
) -> str:
    """Associated software repository, distinct from this archive's paper folder."""
    from urllib.parse import urlsplit

    resources = resources or PaperResources.load(REPO_ROOT, docs_path)
    meta = resources.metadata or {}
    candidates = [meta.get("github_repo", "")]
    candidates.extend(
        item.get("url", "")
        for item in meta.get("related_resources", [])
        if item.get("type") == "repository"
    )
    for url in candidates:
        if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", str(url)):
            url = "https://github.com/" + str(url)
        parsed = urlsplit(str(url))
        if (
            parsed.scheme == "https"
            and parsed.netloc == "github.com"
            and not parsed.query
            and not parsed.fragment
        ):
            parts = parsed.path.strip("/").split("/")
            if len(parts) == 2 and all(
                re.fullmatch(r"[A-Za-z0-9_.-]+", part) and part not in {".", ".."}
                for part in parts
            ):
                return "https://github.com/" + "/".join(parts)
    return ""


def load_bibtex_entries() -> dict[str, str]:
    """Read the managed bibliography safely once for a rendering batch."""
    source = read_generated_output_text(REPO_ROOT, REPO_ROOT / "bibliography.bib")
    if source is None:
        return {}
    entries = {}
    for match in re.finditer(r"(?ms)^@\w+\{([^,\n]+),.*?^\}\s*$", source):
        key = match.group(1)
        if key in entries:
            raise ValueError(f"Duplicate BibTeX citation key: {key}")
        entries[key] = match.group(0).strip()
    return entries


def work_bibtex(citation_key: str) -> str:
    """The work's BibTeX entry from bibliography.bib (same per-work citation keys).

    Returns '' when the key is absent so pages for un-bibbed works simply omit
    the Copy-BibTeX affordance instead of embedding a stale/wrong entry.
    """
    return load_bibtex_entries().get(citation_key, "")


def bibtex_button_html(work: dict) -> str:
    """Copy-BibTeX button + embedded entry, wired by js/cite-export.js (CSP-safe)."""
    bib = work["_bibtex"] if "_bibtex" in work else work_bibtex(work["citation_key"])
    if not bib:
        return ""
    # Script contents are raw text: HTML entities would be copied literally.
    # JSON preserves the entry exactly; escaping '<' prevents a citation from
    # closing the inert script element with a literal </script> sequence.
    payload = json.dumps(bib, ensure_ascii=False).replace("<", "\\u003c")
    return (
        '<button type="button" class="btn btn-outline" id="cite-bibtex-btn" '
        'aria-label="Copy BibTeX entry to clipboard">Copy BibTeX</button>\n'
        f'        <script type="application/json" id="work-bibtex">{payload}</script>'
    )


def citation_text(work: dict) -> str:
    venue = f" {work['venue']}." if work.get("venue") else ""
    url = (
        work.get("url")
        or f"https://danielarifriedman.com/works/{work['citation_key']}.html"
    )
    doi = f" DOI: {work['doi']}." if work.get("doi") else ""
    authors = "; ".join(work.get("authors") or [])
    role = " (eds.)" if work.get("contributor_role") == "editor" else ""
    byline = f"{(authors + role).rstrip('.')}. " if authors else ""
    title_stop = "" if work["title"].endswith((".", "?", "!")) else "."
    return (
        f"{byline}{work['year']}. {work['title']}{title_stop}{venue}{doi} URL: {url}."
    )


def breadcrumb_trail(work: dict) -> list[tuple[str, str]]:
    """Shared-renderer (label, root-relative path) pairs for one work page."""
    return [
        ("Home", ""),
        ("Works", "works/"),
        (work["title"], f"works/{work['citation_key']}.html"),
    ]


def related_works_html(work: dict) -> str:
    domain = work.get("domain", "")
    domain_href = domain_page_href(domain, depth=1)
    hub_link = ""
    if domain_href:
        # The Other category shares a hub, but retains its own catalog label.
        label = (
            "Explore the Cognitive Security hub"
            if domain == "🔍"
            else f"View all {h(work['domain_name'])} works, software &amp; media"
        )
        hub_link = f'<p><a class="related-hub-link" href="{domain_href}">{label} →</a></p>'
    related = work.get("related", [])
    if not related:
        return hub_link
    seen = {canonical_work_key(work["citation_key"])}
    rows = []
    for item in related:
        key = canonical_work_key(item["citation_key"])
        if key in seen:
            continue
        seen.add(key)
        rows.append(
            f'<li><a href="{h(key)}.html">{h(item["title"])}</a>'
            f'<span class="muted"> · {h(item["year"])}</span>'
            f"<p>{h(' · '.join(item.get('reasons', ['Same catalog domain'])))}</p></li>"
        )
    items = "".join(rows)
    return f"""
        <section class="section">
            <div class="section-header"><h2>Related works</h2><p>Ranked by recorded methods, topics, contributors and associated software, with contributor roles and domain-only matches labeled. Metadata overlap is not a citation or a scientific equivalence.</p><div class="section-divider"></div></div>
            <ul class="related-list">{items}</ul>
            {hub_link}
        </section>"""


def series_sessions_html(work: dict) -> str:
    """Render bounded, payload-verified session links for a cataloged video Series."""
    series = series_hub_summary(REPO_ROOT, work["citation_key"])
    if series is None or not series["recent"]:
        return ""
    items = "".join(
        f'<li><a href="{h(item["page_href"])}">{h(item["title"])}</a>'
        + (
            f'<span class="muted"> · <time datetime="{h(item["date"])}">{h(item["date"])}</time></span>'
            if item["date"]
            else ""
        )
        + "</li>"
        for item in series["recent"]
    )
    spec = series["spec"]
    return f"""
        <section class="section">
            <div class="section-header"><h2>Recent archived sessions</h2><p>{series["count"]} archived video records ({h(series["span_start"])} to {h(series["span_end"])}). Browse the <a href="../videos.html">full video timeline</a> or <a href="{h(spec.platform_url)}">{h(spec.platform_label)}</a>.</p><div class="section-divider"></div></div>
            <ul class="related-list">{items}</ul>
        </section>"""


def initial_publication_date(work: dict, resources: PaperResources) -> str | None:
    """Use the projected first-publication date before older citation-only data."""
    if "publication_date" in work:
        return work["publication_date"]
    return publication_date(work, resources.metadata or {})


def work_dates_html(work: dict, resources: PaperResources) -> str:
    """Expose precision-preserving dates and the first-publication year route."""
    items = []
    if initial := initial_publication_date(work, resources):
        items.append(
            f'First published <time datetime="{h(initial)}">{h(initial)}</time>'
        )
    if latest := work.get("latest_update_date"):
        items.append(
            f'Latest documented update <time datetime="{h(latest)}">{h(latest)}</time>'
        )
    if year := archive_year_for(work):
        items.append(
            f'<a href="years/{h(year)}.html#{h(year_anchor(work))}">{h(year)} publication archive</a>'
        )
    return '<p class="muted work-dates">' + " · ".join(items) + "</p>" if items else ""


def version_sections(work: dict) -> str:
    """Keep version citations and kits discoverable under the canonical URL."""
    sections = []
    for version in work.get("_versions", ()):
        key = h(version["citation_key"])
        year = archive_year_for(version)
        archive = (
            f'<a href="years/{year}.html#{h(year_anchor(version))}">{year} publication archive</a>'
            if year else ""
        )
        sections.append(f"""
        <section class="section section-alt version-citation" id="citation-{key}">
            <div class="section-header"><h2>Version record · {h(str(version["num"]))}</h2>
                <p>This deposit has its own DOI and citation.</p>
                <div class="section-divider"></div>
            </div>
            <div class="cite-box">{h(citation_text(version))}</div>
            <div class="work-actions">
                <a href="{h(version['url'])}">{h(version['doi'])}</a>
                {archive}
                <a href="#share-{key}">Social media kit for this version</a>
            </div>
        </section>
{social_kit_html(version, embedded=True)}""")
    return "".join(sections)


def social_kit_html(work: dict, *, embedded: bool = False) -> str:
    """Keep the kit usable without JavaScript or requests to a social network."""
    if not (paths := work.get("_social")):
        return ""
    bundle, guide, post = (h(path.as_posix()) for path in paths)
    key = h(work["citation_key"])
    anchor = f"share-{key}" if embedded else "share"
    label = f" · {h(work['doi'])}" if (embedded or work.get("_versions")) and work.get("doi") else ""
    return f"""
        <section class="section social-kit" id="{anchor}" data-work-key="{key}">
            <div class="section-header"><h2>Social media kit{label}</h2>
                <p>Drafts for Bluesky, Mastodon, LinkedIn and X. Review the generated alt text and describe any figure you choose to share.</p>
                <div class="section-divider"></div>
            </div>
            <div class="work-actions">
                <a class="btn btn-outline" href="https://github.com/docxology/docxology/blob/main/{guide}">Posts and images</a>
                <a class="btn btn-outline" href="../{post}" download>Post text</a>
                <a class="btn btn-outline" href="../{bundle}" data-social-bundle download>Bundle JSON</a>
            </div>
            <details hidden><summary>Preview and copy posts</summary>
                <div class="social-drafts"></div>
            </details>
        </section>"""


def keyword_html(keyword: str) -> str:
    """Keep original keyword labels, linking only reviewed term destinations."""
    label = h(keyword)
    if path := term_url(keyword):
        label = f'<a href="../{h(path)}">{label}</a>'
    return f"<span>{label}</span>"


def json_ld(work: dict) -> str:
    enrich = work.get("enrichment", {})
    same_as = [work["url"]] if work.get("url") else []
    if work.get("doi"):
        doi_url = f"https://doi.org/{work['doi']}"
        if doi_url not in same_as:
            same_as.append(doi_url)
    key = work["citation_key"]
    # A publishing record for the shared folder can point at a different
    # deposit or at documentation for all versions. Keep those reader links
    # in the platform card without merging the structured version identities.
    if key == canonical_work_key(key) and not work.get("_versions"):
        for url in present_platform_urls(work):
            if url not in same_as:
                same_as.append(url)
    data = {
        "@context": "https://schema.org",
        "@type": work_schema_type(work["type"]),
        **work_schema_urls(key, work_href(key)),
        "name": work["title"],
        "headline": work["title"],
        "isPartOf": {"@id": "https://danielarifriedman.com/#website"},
        "about": [
            {"@type": "DefinedTerm", "name": work["domain_name"]},
            {"@type": "DefinedTerm", "name": work["type"]},
        ],
        "genre": work["type"],
        "inLanguage": "en",
        "sameAs": same_as,
        "image": _cover_image_meta(work)[0],
    }
    resources = resources_for(work)
    if related := related_resource_urls(resources):
        data["relatedLink"] = related
    if initial := initial_publication_date(work, resources):
        data["datePublished"] = initial
    if latest := work.get("latest_update_date"):
        data["dateModified"] = latest
    if author := author_ld(work):
        data[work.get("contributor_role", "author")] = author
    if work.get("doi"):
        data["identifier"] = [
            {
                "@type": "PropertyValue",
                "propertyID": "DOI",
                "value": work["doi"],
                "url": f"https://doi.org/{work['doi']}",
            },
            {
                "@type": "PropertyValue",
                "propertyID": "Citation key",
                "value": work["citation_key"],
            },
        ]
    else:
        data["identifier"] = {
            "@type": "PropertyValue",
            "propertyID": "Citation key",
            "value": work["citation_key"],
        }
    if work.get("venue"):
        data["publisher"] = {"@type": "Organization", "name": work["venue"]}
    if enrich.get("abstract"):
        data["abstract"] = abstract_display_text(enrich["abstract"])
    if enrich.get("keywords"):
        data["keywords"] = enrich["keywords"]
        for keyword in enrich["keywords"][:8]:
            term = {"@type": "DefinedTerm", "name": keyword}
            if path := term_url(keyword):
                term["url"] = SITE_ORIGIN + path
            data["about"].append(term)
    if enrich.get("findings") or enrich.get("methods"):
        data["description"] = " ".join(
            [*(enrich.get("findings") or []), *(enrich.get("methods") or [])]
        )[:700]

    if work.get("license"):
        data["license"] = work["license"]

    if resources.github_url:
        data["hasPart"] = {
            "@type": "CreativeWork",
            "name": "Paper documentation and source files",
            "url": resources.github_url,
        }
    encodings = [
        {
            "@type": "MediaObject",
            "encodingFormat": "application/pdf",
            "contentUrl": resources.primary_pdf_url,
            "url": resources.primary_pdf_url,
            "name": pdf.name,
            "contentSize": f"{pdf.stat().st_size} bytes",
        }
        for pdf in ([resources.primary_pdf] if resources.primary_pdf else [])
    ]
    if remote := resources.remote_primary_pdf:
        encodings.append(
            {
                "@type": "MediaObject",
                "encodingFormat": "application/pdf",
                "contentUrl": remote.url,
                "url": remote.url,
                "name": remote.name,
                "version": remote.version,
                "contentSize": f"{remote.bytes} bytes",
            }
        )
    attachments = [
        {
            "@type": "MediaObject",
            "encodingFormat": "application/pdf",
            "name": pdf.name,
            "contentUrl": resources.absolute_url(pdf),
            "contentSize": f"{pdf.stat().st_size} bytes",
        }
        for pdf in resources.pdfs
        if pdf != resources.primary_pdf
    ]
    attachments.extend(
        {
            "@type": "MediaObject",
            "encodingFormat": "application/pdf",
            "name": pdf.label,
            "contentUrl": pdf.url,
            "contentSize": f"{pdf.bytes} bytes",
            **({"identifier": f"https://doi.org/{pdf.doi}"} if pdf.doi else {}),
        }
        for pdf in resources.release_pdfs
    )
    if resources.full_text:
        text_encoding = {
            "@type": "TextObject",
            "encodingFormat": "text/markdown",
            "url": resources.absolute_url(resources.full_text),
            "name": "Full text (extracted)",
        }
        if resources.remote_primary_pdf or (
            resources.primary_pdf
            and resources.extraction_source
            and resources.extraction_source != resources.primary_pdf.name
        ):
            attachments.append(
                {
                    **text_encoding,
                    "@type": "MediaObject",
                    "contentUrl": text_encoding["url"],
                    "name": (
                        f"Extracted text from {resources.extraction_source}"
                        if resources.extraction_source
                        else "Extracted text (separate source provenance)"
                    ),
                }
            )
        else:
            encodings.append(text_encoding)
    if encodings:
        data["encoding"] = encodings
    if attachments:
        data["associatedMedia"] = attachments
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace(
        "<", "\\u003c"
    )


def work_page_title(work: dict, max_len: int = 100) -> str:
    """Full title first; clip on a word boundary only when the ~100-char
    SERP-safe budget forces it (Google wraps/clips visually, so the ellipsis
    budget stays generous instead of hard-truncating at ~60 chars)."""
    title = " ".join(work["title"].split())
    suffix = " — Daniel Ari Friedman"
    if len(h(title)) + len(h(suffix)) <= max_len:
        return f"{title}{suffix}"
    if len(h(title)) <= max_len:
        return title
    cut = title
    while len(h(cut + "…")) > max_len and len(cut) > 0:
        cut = cut.rsplit(" ", 1)[0].rstrip(" ,;:.–—-")
        if " " not in cut and len(h(cut + "…")) > max_len:
            cut = cut[:-1]
    return cut + "…"


def page_head(work: dict) -> str:
    # Prefer the enriched abstract; otherwise build a per-work fallback that
    # includes the title so each page has a unique, descriptive meta description
    # (a bare "{type} in {domain} by ..." template collides across same-type works).
    fallback = (
        f"{work['title']} — {str(work['type']).lower()} in {work['domain_name']} "
        f"({work['year']}). Part of the unified bibliography."
    )
    description = (
        abstract_display_text(work.get("enrichment", {}).get("abstract")) or fallback
    )
    description = clip_description(description)
    canon_url = f"https://danielarifriedman.com/works/{canonical_work_key(work['citation_key'])}.html"
    page_title = work_page_title(work)
    resources = resources_for(work)
    cover = _cover_entry_for(work)
    og_image_url, og_width, og_height = _cover_image_meta(work, cover)
    og_alt = cover_alt_text(work, cover)
    citation_meta = []
    if not citation_evidence_gap(work):
        citation_meta = [
            f'<meta name="citation_title" content="{h(work["title"])}">',
            f'<meta name="citation_publication_date" content="{h(publication_date(work, resources.metadata or {}).replace("-", "/"))}">',
        ]
        role = citation_role(work)
        citation_meta.extend(
            f'<meta name="citation_{role}" content="{h(display_name(name, work.get("_author_types", {}).get(name)))}">'
            for name in work.get("authors") or []
        )
        if work.get("authors"):
            citation_meta.extend(
                f'<meta name="citation_{name}" content="{h(value)}">'
                for name, value in journal_fields(
                    work, resources.metadata or {}
                ).items()
            )
        # DOI and PDF identify the work even when the source publishes no
        # byline, so they stay outside the author gate.
        if work.get("doi"):
            citation_meta.append(
                f'<meta name="citation_doi" content="{h(work["doi"])}">'
            )
        if resources.primary_pdf_url:
            citation_meta.append(
                f'<meta name="citation_pdf_url" content="{h(resources.primary_pdf_url)}">'
            )
    citation_meta_html = "\n    ".join(citation_meta) if citation_meta else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{h(page_title)}</title>
    <meta name="description" content="{h(description)}">
    <meta name="robots" content="index, follow">
{("    " + citation_meta_html) if citation_meta_html else ""}
    <link rel="canonical" href="{h(canon_url)}">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
    <link rel="search" type="application/opensearchdescription+xml" href="/opensearch.xml" title="Daniel Ari Friedman">
    <link rel="alternate" type="application/json" href="/search-index.json" title="Site search index">
    <link rel="alternate" type="text/x-bibtex" href="/bibliography.bib" title="BibTeX bibliography">
    <link rel="alternate" type="application/vnd.citationstyles.csl+json" href="/bibliography.csl.json" title="CSL JSON bibliography">
{HEAD_EXTRAS}
    <meta property="og:type" content="article">
    <meta property="og:title" content="{h(work["title"])}">
    <meta property="og:description" content="{h(description)}">
    <meta property="og:url" content="{h(canon_url)}">
    <meta property="og:image" content="{h(og_image_url)}">
    <meta property="og:image:width" content="{og_width}">
    <meta property="og:image:height" content="{og_height}">
    <meta property="og:image:alt" content="{h(og_alt)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{h(work["title"])}">
    <meta name="twitter:description" content="{h(description)}">
    <meta name="twitter:image" content="{h(og_image_url)}">
    <meta name="twitter:image:alt" content="{h(og_alt)}">
    <link rel="stylesheet" href="../style.css?v=years-20261217">
    <meta name="theme-color" content="#0c0c0e">
    <style>
        {BREADCRUMB_CSS}
    </style>
    <script type="application/ld+json">
{json_ld(work)}
    </script>
{breadcrumb_jsonld_script(breadcrumb_trail(work))}
</head>
<body class="work-page">
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav(active="works", depth=1)}
"""


def release_pdf_list_item(pdf: ReleasePDF) -> str:
    edition = (
        f' · <a href="https://doi.org/{h(pdf.doi)}">Edition DOI</a>' if pdf.doi else ""
    )
    return (
        f'<li><a href="{h(pdf.url)}" type="application/pdf">{h(pdf.label)}</a>'
        f'<span class="muted"> PDF · GitHub release · {pdf.bytes:,} bytes{edition}</span></li>'
    )


def pdf_downloads_html(resources: PaperResources) -> str:
    release_pdfs = resources.release_pdfs
    if not resources.pdfs and not resources.remote_primary_pdf and not release_pdfs:
        return ""
    rows = []
    if projection := resources.scholar_pdf:
        rights = projection.review["rights"]
        rows.append(
            f'<li><a href="{h(projection.url)}" type="application/pdf">Read publisher PDF</a>'
            f'<span class="muted"> Byte-identical additional web route · '
            f'<a href="{h(rights["license_url"])}">{h(rights["license"])}</a>; '
            f'original <a href="{h(projection.source_url)}">publisher PDF archive</a> preserved.</span></li>'
        )
    if remote := resources.remote_primary_pdf:
        rows.append(
            f'<li><a href="{h(remote.url)}" type="application/pdf">{h(remote.name)}</a>'
            f'<span class="muted"> PDF · <a href="https://zenodo.org/records/{h(remote.record_id)}">'
            f"Zenodo version {h(remote.version)}</a> · {remote.bytes / (1024 * 1024):.2f} MiB</span>"
            f'<details><summary>PDF checksum</summary><p class="muted">SHA-256 '
            f"<code>{h(remote.sha256)}</code></p></details></li>"
        )
    for pdf in resources.pdfs:
        size = pdf.stat().st_size / (1024 * 1024)
        basis = ""
        if pdf in resources.verified_copies:
            basis = " · verified local copy of the current edition"
        elif resources.remote_primary_pdf:
            basis = " · preserved historical archive"
        elif pdf == resources.primary_pdf:
            basis = f" · {resources.primary_basis}"
        rows.append(
            f'<li><a href="{h(resources.url(pdf))}" download="{h(pdf.name)}" type="application/pdf">'
            f'{h(pdf.name)}</a><span class="muted"> PDF · {size:.2f} MiB{h(basis)}</span></li>'
        )
    rows.extend(release_pdf_list_item(pdf) for pdf in release_pdfs)
    for item in resources.archive_documents:
        rows.append(
            f'<li><a href="{h(item["url"])}">Original {h(Path(item["path"]).suffix[1:].upper())} source (pinned GitHub archive)</a></li>'
        )
    note = resources.selection_issue
    if len(resources.pdfs) > 1 and not resources.verified_copies:
        note = (note + " " if note else "") + (
            "Local files may be different historical versions or companion documents."
            if resources.remote_primary_pdf
            else "These files may be different versions or companion documents. The archive does not identify a latest edition."
        )
    note_html = f'<p class="muted">{h(note)}</p>' if note else ""
    if release_pdfs:
        description = (
            "PDF editions are identified by their publication source and release."
        )
    elif resources.verified_copies:
        description = "Zenodo hosts the selected PDF. Verified copies match its size and SHA-256."
    elif resources.remote_primary_pdf:
        description = "The selected PDF is hosted at Zenodo; local files remain preserved archives."
    else:
        description = (
            "PDFs are hosted here; supporting sources may use pinned archives."
        )
    return f"""<section class="section" id="downloads" aria-labelledby="downloads-title">
            <div class="section-header"><h2 id="downloads-title">Document downloads</h2><p>{description}</p><div class="section-divider"></div></div>
            <div class="work-detail"><ul class="download-list">{"".join(rows)}</ul>{note_html}</div>
        </section>"""


def safe_related_resource_url(item: object) -> str:
    """Return the HTTPS URL of a curated related-resource record, or "".

    Only absolute HTTPS URLs without embedded credentials may be rendered or
    emitted as structured data. This one validator is shared by the visible
    related-resources section and the work-page JSON-LD so both surfaces
    expose exactly the same reviewed links.
    """
    from urllib.parse import urlsplit

    if not isinstance(item, dict):
        return ""
    url = str(item.get("url") or "").strip()
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username
        or parsed.password
    ):
        return ""
    return url


def related_resource_urls(resources: PaperResources) -> list[str]:
    """Validated public related-resource URLs in source order, deduplicated."""
    urls: list[str] = []
    for item in (resources.metadata or {}).get("related_resources", []):
        url = safe_related_resource_url(item)
        if url and url not in urls:
            urls.append(url)
    return urls


def related_resources_html(resources: PaperResources) -> str:
    """Render curated public source links that are not PDF downloads.

    Only absolute HTTPS URLs without credentials are exposed. Repository links
    retain their dedicated card and are skipped here to avoid duplication.
    """
    meta = resources.metadata or {}
    rows = []
    seen: set[str] = set()
    for item in meta.get("related_resources", []):
        if not isinstance(item, dict) or item.get("type") == "repository":
            continue
        url = safe_related_resource_url(item)
        label = str(item.get("label") or item.get("type") or "Related resource").strip()
        if not label or not url or url in seen:
            continue
        seen.add(url)
        kind = str(item.get("type") or "").replace("_", " ").title()
        rows.append(
            f'<li><a href="{h(url)}">{h(label)}</a>'
            + (f'<span class="muted"> {h(kind)}</span>' if kind else "")
            + "</li>"
        )
    if not rows:
        return ""
    return f"""<section class="section" id="related-resources" aria-labelledby="related-resources-title">
            <div class="section-header"><h2 id="related-resources-title">Related resources</h2><p>Curated public source links; each destination retains its own rights.</p><div class="section-divider"></div></div>
            <div class="work-detail"><ul class="download-list">{"".join(rows)}</ul></div>
        </section>"""


def render_work_page(work: dict) -> str:
    resources = resources_for(work)
    work = {**work, "_resources": resources}
    if resources.scholar_pdf:
        if not work.get("enrichment", {}).get("abstract"):
            work["enrichment"] = enrichment_for(work, resources=resources)
        import hashlib

        abstract_source = work["enrichment"].get("abstract", "")
        if (
            hashlib.sha256(abstract_source.encode()).hexdigest()
            != resources.scholar_pdf.review["abstract"]["sha256"]
        ):
            raise ValueError(
                "Pilot page abstract differs from its reviewed complete author abstract"
            )
    footer_stamp = footer_build_stamp_html()
    doi_link = f"https://doi.org/{work['doi']}" if work.get("doi") else ""
    primary = work.get("url") or doi_link
    actions = []
    if remote := resources.remote_primary_pdf:
        actions.append(
            f'<a class="btn btn-gold" href="{h(remote.url)}" type="application/pdf">'
            f"Read PDF on Zenodo (version {h(remote.version)})</a>"
        )
    elif resources.primary_pdf:
        pdf = resources.primary_pdf
        target = (
            resources.scholar_pdf.url if resources.scholar_pdf else resources.url(pdf)
        )
        actions.append(
            f'<a class="btn btn-gold" href="{h(target)}" download="{h(pdf.name)}" type="application/pdf">Download PDF</a>'
        )
    elif resources.pdfs:
        actions.append('<a class="btn btn-gold" href="#downloads">PDF downloads</a>')
    elif resources.release_pdfs:
        actions.append('<a class="btn btn-gold" href="#downloads">Read release PDF</a>')
    if primary:
        actions.append(
            f'<a class="btn btn-outline" href="{h(primary)}">Publication source</a>'
        )
    if link := review_link(
        work["citation_key"], work["title"], button=True, repo_root=REPO_ROOT
    ):
        actions.append(link)
    if work.get("_social"):
        actions.append('<a class="btn btn-outline" href="#share">Social media kit</a>')
    if leanpub := work.get("_leanpub_url"):
        actions.append(
            f'<a class="btn btn-outline" href="{h(leanpub)}">View on Leanpub</a>'
        )
    if resources.github_url:
        actions.append(
            f'<a class="btn btn-outline" href="{h(resources.github_url)}">Paper folder on GitHub</a>'
        )
    if resources.full_text:
        actions.append(
            f'<a class="btn btn-outline" href="{h(resources.url(resources.full_text))}">Read extracted text</a>'
        )
    series = series_hub_summary(REPO_ROOT, work["citation_key"])
    if series is not None:
        actions.append(
            '<a class="btn btn-outline" href="../videos.html">Browse video index</a>'
        )
    actions.append('<a class="btn btn-outline" href="#citation">Cite this work</a>')
    actions_html = (
        '<div class="work-actions" role="group" aria-label="Read and download this work">'
        + "\n".join(actions)
        + "</div>"
    )

    extras = []
    if resources.docs_url:
        extras.append(
            f'<a class="btn btn-outline" href="{h(resources.docs_url)}">Paper documentation</a>'
        )
    source_repo = source_repository_url(work.get("docs_path", ""), resources)
    software_figures = _software_figures_for(work, resources, source_repo)
    paper_gallery = figure_gallery_html(resources, work["title"], work_page=True)
    soft_gallery = software_gallery_html(software_figures, prefix="../")
    figures_html = ""
    if paper_gallery or soft_gallery:
        figures_html = f"""
        <section class="section" id="figures" aria-labelledby="work-figures-title">
            <div class="section-header"><h2 id="work-figures-title">Figure previews</h2><div class="section-divider"></div></div>
            <div class="work-detail">{paper_gallery}{soft_gallery}</div>
        </section>"""
        extras.append('<a class="btn btn-outline" href="#figures">Figure previews</a>')
    extras.append(
        '<a class="btn btn-outline" href="#graphical-abstract">Graphical abstract</a>'
    )
    if source_repo:
        extras.append(
            f'<a class="btn btn-outline" href="{h(source_repo)}">Associated software repository</a>'
        )
    for name, fragment in work.get("_catalog_software", ()):
        path = (
            software_project_path_from_fragment(fragment) or f"software.html#{fragment}"
        )
        extras.append(
            f'<a class="btn btn-outline" href="../{h(path)}">{h(name)} software page</a>'
        )
    extras_html = (
        '<div class="work-actions" role="group" aria-label="Documentation and related resources">'
        + "\n".join(extras)
        + "</div>"
        if extras
        else ""
    )
    doi_value = (
        f'<a href="{h(doi_link)}">{h(work["doi"])}</a>' if doi_link else "Not listed"
    )
    meta_cards = [
        f'<div class="meta-card"><strong>Catalog row</strong><a href="../publications.html">{h(work["num"])}</a></div>',
        f'<div class="meta-card"><strong>Citation key</strong>{h(work["citation_key"])}</div>',
        f'<div class="meta-card"><strong>DOI</strong>{doi_value}</div>',
    ]
    platform_card = platform_availability_card(work)
    if platform_card:
        meta_cards.append(platform_card)
    meta_cards_html = "\n".join(meta_cards)
    enrich = work.get("enrichment", {})
    abstract = abstract_display_text(enrich.get("abstract", ""))
    keywords = enrich.get("keywords", [])
    findings = enrich.get("findings", [])
    methods = enrich.get("methods", [])
    concepts = enrich.get("concepts", [])
    detail_sections = revision_notice_html(enrich)
    ga_svg, _ga_summary = render_graphical_abstract_svg(
        work,
        enrich,
        resources=resources,
        source_repo_url=source_repo,
        software_figures=software_figures,
        series_summary=series,
    )
    detail_sections += f"""
<section class="section" id="graphical-abstract" aria-labelledby="ga-heading">
<div class="section-header"><h2 id="ga-heading">Graphical abstract</h2><div class="section-divider"></div></div>
<figure class="graphical-abstract-frame">{ga_svg}<figcaption>Visual summary of catalog entry {h(work.get("num", "-"))} ({h(work["citation_key"])}).</figcaption></figure>
</section>"""
    if abstract or keywords:
        abstract_html = (
            "".join(
                "<p>" + h(paragraph).replace("\n", "<br>") + "</p>"
                for paragraph in abstract.split("\n\n")
            )
            if abstract
            else "<p>An abstract is not available in this archive.</p>"
        )
        keyword_spans = "".join(keyword_html(k) for k in keywords)
        keyword_row = (
            f'<div class="keyword-row" aria-label="Keywords">{keyword_spans}</div>'
            if keywords
            else ""
        )
        detail_sections += f"""
        <section class="section" id="overview">
            <div class="section-header"><h2>{"Complete author-written abstract" if resources.scholar_pdf else "Overview"}</h2><div class="section-divider"></div></div>
            <div class="work-detail">{abstract_html}{keyword_row}{abstract_source_html(enrich)}</div>
        </section>"""
    cards = []
    for heading, items in (
        ("Findings and contributions", findings),
        ("Methods", methods),
        ("Key concepts", concepts),
    ):
        if items:
            rows = "".join(f"<li>{h(item)}</li>" for item in items)
            cards.append(
                f'<div class="work-detail"><h3>{heading}</h3><ul>{rows}</ul></div>'
            )
    if cards:
        sources = enrich.get("sources", {})
        source_links = []
        for source in dict.fromkeys(
            sources.get(field, "") for field in ("findings", "methods", "concepts")
        ):
            if source:
                path = REPO_ROOT / source
                if path in resources.files:
                    label = {
                        "metadata.json": "Paper metadata and evidence",
                        "README.md": "Paper documentation",
                        "SKILL.md": "Learning guide",
                    }.get(path.name, "Summary source")
                    source_links.append(
                        f'<a href="{h(resources.url(path))}">{label}</a>'
                    )
        if resources.full_text:
            source_links.append(
                f'<a href="{h(resources.url(resources.full_text))}">Extracted source text</a>'
            )
        provenance = (
            '<p class="summary-sources">Summary sources: '
            + " · ".join(source_links)
            + ".</p>"
            if source_links
            else ""
        )
        detail_sections += f"""
        <section class="section section-alt">
            <div class="section-header"><h2>Methods and contributions</h2><p>Read the source for the full argument, qualifications, and evidence.</p><div class="section-divider"></div></div>
            <div class="work-summary-grid">{"".join(cards)}</div>{provenance}
        </section>"""
    citation_buttons = (
        bibtex_button_html(work)
        + '\n<a class="btn btn-outline" href="../bibliography.bib" download>Download bibliography</a>'
        + f'\n<a class="btn btn-outline" href="../collections.html?add={h(work["citation_key"])}" rel="nofollow">Add to reading list</a>'
        + f'\n<a class="btn btn-outline" href="../research-map.html?node=work%3A{h(work["citation_key"])}" rel="nofollow">Explore connections</a>'
        + blake_pathway_button(work)
    )
    cover = _cover_entry_for(work)
    cover_figure = ""
    if cover and cover.get("path"):
        source_kind = str(cover.get("source_kind") or "VISUAL SUMMARY").title()
        source_ref = str(cover.get("source_ref") or "").strip()
        cap_text = (
            f"Visual cover · {source_kind} ({source_ref})"
            if source_ref
            else f"Visual cover · {source_kind}"
        )
        cover_figure = (
            f'<figure class="work-cover-figure">'
            f'<img src="../{h(cover["path"])}" alt="{h(cover_alt_text(work, cover))}" '
            f'width="{int(cover.get("width") or 384)}" height="{int(cover.get("height") or 202)}" decoding="async">'
            f"<figcaption>{h(cap_text)}</figcaption></figure>"
        )
    hero_inner = f"""        <div class="work-hero-copy">
            <p class="eyebrow">{h(work["domain_name"])} · {h(work["type"])}</p>
            <h1>{h(work["title"])}</h1>
{byline_html(work)}
            <p class="sub">{h(work.get("venue") or "Curated bibliography entry")}</p>
{work_dates_html(work, resources)}
{actions_html}
        </div>"""
    if cover_figure:
        hero_body = f'<div class="work-hero-grid">\n{hero_inner}\n        {cover_figure}\n        </div>'
    else:
        hero_body = hero_inner
    return (
        page_head(work)
        + f"""
{render_breadcrumb(breadcrumb_trail(work), depth=1)}
    <header class="work-hero" id="work">
        {hero_body}
    </header>
    <main id="main" class="main">
{detail_sections}
{topic_links(f"works/{work['citation_key']}.html", prefix="../")}
{pdf_downloads_html(resources)}
{related_resources_html(resources)}
{figures_html}
        <section class="section section-alt" id="citation">
            <div class="section-header"><h2>Citation</h2><p>Citation metadata follows the unified bibliography.</p><div class="section-divider"></div></div>
            <div class="cite-box">{h(citation_text(work))}</div>
            <div class="work-actions">{citation_buttons}</div>
        </section>
{social_kit_html(work)}
{version_sections(work)}
        <section class="section" id="catalog-details">
            <div class="section-header"><h2>Catalog details and resources</h2><div class="section-divider"></div></div>
            <div class="meta-grid">{meta_cards_html}</div>{extras_html}
        </section>
{series_sessions_html(work)}
{related_works_html(work)}
    </main>
    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <p>Daniel Ari Friedman, PhD · <a href="../publications.html">Unified bibliography</a> · <a href="../cite-verify.html">Cite &amp; Verify</a></p>
        {footer_stamp}
    </footer>
"""
        + INTERACTIVE_SCRIPTS
        + "\n"
        + CITE_EXPORT_SCRIPT_TAG
        + "\n"
        + MENU_ESC_SCRIPT
        + """</body>
</html>
"""
    )


def render_index(works: list[dict]) -> str:
    years = sorted({year for w in works if (year := archive_year_for(w))})
    year_links = " ".join(
        f'<a class="btn btn-outline" href="years/{year}.html">{year}</a>'
        for year in reversed(years)
    )
    min_year, max_year = (years[0], years[-1]) if years else ("", "")
    covers = load_work_covers_manifest(REPO_ROOT)
    row_chunks = []
    for w in sorted(
        works, key=lambda x: (int(x["year"]), -int(x["num"])), reverse=True
    ):
        ckey = w["citation_key"]
        primary = canonical_work_key(ckey)
        href = h(work_href(ckey))
        cover = covers.get(primary)
        version = f" · Version {w.get('doi') or ckey}" if ckey != primary else ""
        thumb_html = (
            f'<a class="work-row-thumb" href="{href}" tabindex="-1">'
            f'<img src="../{h(cover["path"])}" alt="{h(cover_alt_text(w, cover))}" '
            f'width="160" height="84" loading="lazy" decoding="async"></a>'
            if cover and cover.get("path")
            else ""
        )
        row_cls = "work-row has-cover" if thumb_html else "work-row"
        row_chunks.append(
            f"""                <article class="{row_cls}">
                    {thumb_html}<div class="year">{h(w["year"])}</div>
                    <div><a href="{href}">{h(w["title"])}{h(version)}</a><div class="venue">{h(w["domain_name"])} · {h(w["venue"])}</div></div>
                    <a href="{h(w.get("url") or "../publications.html")}">Source</a>
                </article>"""
        )
    rows = "\n".join(row_chunks)
    item_list_elements = json.dumps(
        [
            {
                "@type": "ListItem",
                "position": index + 1,
                "url": f"https://danielarifriedman.com/works/{work_href(w['citation_key'])}",
                "name": w["title"],
            }
            for index, w in enumerate(
                sorted(
                    works, key=lambda x: (int(x["year"]), -int(x["num"])), reverse=True
                )
            )
        ],
        ensure_ascii=False,
    ).replace("<", "\\u003c")
    index_description = clip_description(
        f"Browse {len(works)} per-work pages across papers, books, courses, "
        "presentations, and art — each with DOI, citation tools, and related works."
    )
    return (
        f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Works Index — Daniel Ari Friedman</title>
    <meta name="description" content="{h(index_description)}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://danielarifriedman.com/works/">
    <link rel="stylesheet" href="../style.css?v=years-20261217">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
    <link rel="search" type="application/opensearchdescription+xml" href="/opensearch.xml" title="Daniel Ari Friedman">
    <link rel="alternate" type="application/json" href="/search-index.json" title="Site search index">
{HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="Works Index — Daniel Ari Friedman">
    <meta property="og:description" content="{h(index_description)}">
    <meta property="og:url" content="https://danielarifriedman.com/works/">
    <meta property="og:site_name" content="Daniel Ari Friedman">
    <meta property="og:image" content="https://danielarifriedman.com/og-publications.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Works Index — Daniel Ari Friedman">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Works Index — Daniel Ari Friedman">
    <meta name="twitter:description" content="{h(index_description)}">
    <meta name="twitter:image" content="https://danielarifriedman.com/og-publications.jpg">
    <meta name="twitter:image:alt" content="Works Index — Daniel Ari Friedman">
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://danielarifriedman.com/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Works", "item": "https://danielarifriedman.com/works/" }}
      ]
    }}
    </script>
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "ItemList",
      "name": "Daniel Ari Friedman Works Index",
      "numberOfItems": {len(works)},
      "url": "https://danielarifriedman.com/works/",
      "itemListElement": {item_list_elements}
    }}
    </script>
    <style>.work-list{{display:grid;gap:.75rem}}.work-row{{display:grid;grid-template-columns:4.5rem 1fr auto;gap:1rem;align-items:start;padding:.9rem 1rem;background:var(--bg-card);border:1px solid var(--border);border-radius:8px}}.work-row .year{{color:var(--gold);font-weight:700}}.work-row .venue{{color:var(--text-muted);font-size:.8rem}}@media(max-width:760px){{.work-row{{grid-template-columns:1fr}}}}</style>
</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav(active="works", depth=1)}
    <header class="page-hero"><h1>Works Index</h1><p class="sub">{len(works)} per-work pages — the paper trail of a thinking practice: versioned deposits from {min_year} to {max_year}, preserving beliefs held, positions updated, and wrong turns along the way.</p></header>
    <main id="main" class="main">
    <div role="navigation" class="work-year-picker" aria-label="Browse by first publication year">
        <a href="years/">Publications by year</a>{year_links}
    </div>
    <section class="section"><div class="work-list">
{rows}
    </div></section></main>
"""
        + INTERACTIVE_SCRIPTS
        + "\n"
        + MENU_ESC_SCRIPT
        + """</body>
</html>
"""
    )


def existing_generated_at(path: Path) -> str | None:
    content = read_generated_output_text(REPO_ROOT, path)
    if content is None:
        return None
    try:
        return json.loads(content).get("generated_at")
    except json.JSONDecodeError:
        return None


def _prepare_work_context() -> tuple[list[dict], dict[str, dict]]:
    visible = source_paths(REPO_ROOT)
    citations = load_bibtex_entries()
    software_by_paper: dict[str, list[tuple[str, str]]] = {}
    software_by_doi: dict[str, list[tuple[str, str]]] = {}
    software_by_repo: dict[str, tuple[str, str]] = {}
    software_rows_by_fragment: dict[str, Any] = {}
    for row in iter_software_rows():
        path = paper_path(row.description_raw)
        fragment = software_catalog_fragment(row.url)
        if fragment:
            software_rows_by_fragment[fragment] = row
            project = (row.name, fragment)
            software_by_repo[row.url.rstrip("/").casefold()] = project
            if path:
                software_by_paper.setdefault(path, []).append(project)
            for _lbl, link_url in MARKDOWN_LINK_RE.findall(row.description_raw):
                doi_match = re.fullmatch(
                    r"https://doi\.org/(10\.\d{4,9}/[^\s]+)", link_url, re.I
                )
                if doi_match:
                    software_by_doi.setdefault(doi_match[1].casefold(), []).append(
                        project
                    )
    from docxology_tools.paper_bundles import bundle_paths

    catalog = load_works()
    bundles = bundle_paths(catalog)
    works = []
    for work in catalog:
        linked: list[tuple[str, str]] = list(
            software_by_paper.get(work.get("docs_path", "").rstrip("/") + "/", ())
        )
        if doi := work.get("doi"):
            for project in software_by_doi.get(str(doi).casefold(), ()):
                if project not in linked:
                    linked.append(project)
        works.append(
            {
                **work,
                "_resources": PaperResources.load(
                    REPO_ROOT, work.get("docs_path", ""), visible
                ),
                "_bibtex": citations.get(work["citation_key"], ""),
                "_social": bundles.get(work["citation_key"]),
                "_catalog_software": tuple(linked),
            }
        )
    enrichments = enrichment_map(works, visible_paths=visible)
    works = [
        {**work, "enrichment": enrichments.get(work["citation_key"], {})}
        for work in works
    ]
    from docxology_tools.research_connections import related_catalog

    covers = load_work_covers_manifest(REPO_ROOT)
    software_media = load_software_media(REPO_ROOT)
    repositories = {
        w["citation_key"]: source_repository_url(
            w.get("docs_path", ""), w["_resources"]
        )
        for w in works
    }
    relationships = related_catalog(works, enrichments, repositories)
    for w in works:
        key = w["citation_key"]
        w["related"] = relationships[key]
        project = software_by_repo.get(repositories[key].casefold())
        if project and project not in w["_catalog_software"]:
            w["_catalog_software"] = (*w["_catalog_software"], project)
        w["_cover"] = covers.get(canonical_work_key(key))
        w["_software_figures"] = software_media_for_work(
            w,
            w["_resources"],
            software_media,
            software_rows_by_fragment,
            repositories[key],
        )
    catalog_by_key = {w["citation_key"]: w for w in works}
    for version in works:
        key = version["citation_key"]
        primary = canonical_work_key(key)
        if primary != key and primary in catalog_by_key:
            catalog_by_key[primary].setdefault("_versions", []).append(version)
    return works, enrichments


def _enrichment_payload(
    enrichments: dict[str, dict], generated_at: str | None = None
) -> dict:
    return {
        "generated_at": generated_at or generated_timestamp(),
        "source": "papers/paper_metadata.json, papers/*/metadata.json, README.md and SKILL.md",
        "count": len(enrichments),
        "works": enrichments,
    }


def _render_from_context(
    works: list[dict], enrichments: dict[str, dict], generated_at: str | None = None
) -> dict[Path, str]:
    outputs = {
        WORKS_DIR / "index.html": _compact_html_whitespace(
            mark_generated_page(render_index(works))
        )
    }
    html_outputs: list[Path] = [WORKS_DIR / "index.html"]
    seen_keys: dict[str, dict] = {}
    for work in works:
        key = work["citation_key"]
        if key in seen_keys:
            raise SystemExit(
                f"Duplicate work citation_key {key!r}: bibliography rows num "
                f"{seen_keys[key]['num']} and {work['num']} collide on works/{key}.html"
            )
        seen_keys[key] = work
        page_path = WORKS_DIR / f"{key}.html"
        outputs[page_path] = _compact_html_whitespace(
            mark_generated_page(render_work_page(work))
        )
        html_outputs.append(page_path)
    # on-disk page only by the footer build stamp, keep the on-disk stamp so
    # non-rendering commits do not churn (or stale-flag) every work page.
    for page_path in html_outputs:
        disk = read_generated_output_text(REPO_ROOT, page_path)
        if disk is not None:
            outputs[page_path] = reuse_on_disk_stamp(outputs[page_path], disk)
    outputs[ENRICHMENT_OUT] = (
        json.dumps(
            _enrichment_payload(enrichments, generated_at),
            separators=(",", ":"),
            ensure_ascii=False,
        )
        + "\n"
    )
    return outputs


def render_outputs(generated_at: str | None = None) -> dict[Path, str]:
    works, enrichments = _prepare_work_context()
    return _render_from_context(works, enrichments, generated_at)


def mark_generated_page(content: str) -> str:
    """Embed the ownership marker immediately after the HTML doctype."""
    prefix = "<!DOCTYPE html>\n"
    if not content.startswith(prefix):
        raise ValueError("generated work page must start with an HTML doctype")
    return prefix + GENERATED_PAGE_MARKER + "\n" + content.removeprefix(prefix)


def is_owned_generated_page(path: Path, *, repo_root: Path = REPO_ROOT) -> bool:
    """Return whether a work page explicitly authorizes renderer pruning."""
    content = read_generated_output_text(repo_root, path, errors="replace")
    return bool(
        content
        and content.startswith("<!DOCTYPE html>\n" + GENERATED_PAGE_MARKER + "\n")
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if generated files are stale"
    )
    parser.add_argument(
        "--prune-owned",
        action="store_true",
        help="Remove only explicitly renderer-owned orphan work pages (destructive; requires an explicit manual invocation)",
    )
    args = parser.parse_args()
    if args.check and args.prune_owned:
        parser.error("--prune-owned cannot be combined with --check")
    works, enrichments = _prepare_work_context()
    if args.check:
        generated_at = existing_generated_at(ENRICHMENT_OUT)
    else:
        generated_at = stable_generated_output_timestamp(
            REPO_ROOT, ENRICHMENT_OUT, _enrichment_payload(enrichments)
        )
    outputs = _render_from_context(works, enrichments, generated_at)
    stale = (
        [
            str(path.relative_to(REPO_ROOT))
            for path in stale_output_paths(outputs, repo_root=REPO_ROOT)
        ]
        if args.check
        else []
    )
    if not args.check:
        write_output_texts(outputs, repo_root=REPO_ROOT)
    if args.check:
        expected = {
            safe_generated_output_path(REPO_ROOT, path)
            for path in outputs
            if path.parent == WORKS_DIR
        }
        extra = {
            path
            for path in generated_output_files(REPO_ROOT, WORKS_DIR, "*.html")
            if is_owned_generated_page(path, repo_root=REPO_ROOT)
        } - expected
        stale.extend(str(p.relative_to(REPO_ROOT)) for p in sorted(extra))
    elif args.prune_owned:
        expected = {
            safe_generated_output_path(REPO_ROOT, path)
            for path in outputs
            if path.parent == WORKS_DIR
        }
        owned_orphans = [
            path
            for path in generated_output_files(REPO_ROOT, WORKS_DIR, "*.html")
            if path not in expected
            and is_owned_generated_page(path, repo_root=REPO_ROOT)
        ]
        for path in owned_orphans:
            remove_generated_output(REPO_ROOT, path)
    if stale:
        raise SystemExit("Stale generated work pages: " + ", ".join(stale[:20]))
    action = "checked" if args.check else "wrote"
    suffix = " (pruned explicitly owned orphans)" if args.prune_owned else ""
    print(f"{action} {len(outputs)} work pages{suffix}")


if __name__ == "__main__":
    main()
