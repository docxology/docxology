"""Schema.org types and identifiers shared by the catalog and per-work pages."""

from docxology_tools.site_nav import SITE_ORIGIN, canonical_work_key

_WORK_SCHEMA_TYPES = {
    "Book": "Book",
    "Book Chapter": "ScholarlyArticle",
    "Course": "Course",
    "Paper": "ScholarlyArticle",
    "Poster": "ScholarlyArticle",
    "Preprint": "ScholarlyArticle",
    "Presentation": "PresentationDigitalDocument",
    "Report": "ScholarlyArticle",
    "Review": "ScholarlyArticle",
    "Series": "CreativeWorkSeries",
    "Thesis": "ScholarlyArticle",
}


def work_schema_type(work_type: str) -> str:
    """Use a generic creative work when the bibliography type is unrecognized."""
    return _WORK_SCHEMA_TYPES.get(work_type.strip(), "CreativeWork")


def work_schema_urls(citation_key: str, href: str) -> dict[str, str]:
    """Use a primary page node or a distinct version anchor on that page."""
    canonical = f"{SITE_ORIGIN}works/{canonical_work_key(citation_key)}.html"
    url = f"{SITE_ORIGIN}works/{href}"
    return {
        "@id": f"{canonical}#work" if url == canonical else url,
        "url": url,
        "mainEntityOfPage": canonical,
    }
