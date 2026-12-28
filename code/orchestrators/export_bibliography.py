#!/usr/bin/env python3
"""Export the unified bibliography to citation-manager and agent-friendly formats.

Outputs:
  - bibliography.bib
  - bibliography.ris
  - bibliography.csl.json
  - data/works.json

Run with --check to verify the generated files are current without writing them.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.biblio_table import BiblioRow, iter_bibliography_rows  # noqa: E402
from docxology_tools.bibliography_links import canonical_link_url  # noqa: E402
from docxology_tools.citation_metadata import publication_chronology  # noqa: E402
from docxology_tools.paper_artifacts import (  # noqa: E402
    media_plane_full_text_enabled,
    paper_media_url,
    read_source_text,
    source_file,
)

from docxology_tools.report_paths import generated_timestamp, stable_generated_at  # noqa: E402
from docxology_tools.work_identifiers import (  # noqa: E402
    key_for_num,
    load_registry,
    register_new_rows,
    validate_catalog,
)


DOMAIN_NAMES = {
    "🐜": "Entomology",
    "🧠": "Active Inference",
    "🛡️": "Cognitive Security",
    "🛡": "Cognitive Security",
    "🎨": "Art & Synergetics",
    "💻": "Computational",
    "🌍": "AII Ecosystem",
    "🎥": "Media & Teaching",
    "🧬": "Genetics & Biomedical",
}

TYPE_TO_BIBTEX = {
    "Book": "book",
    "Book Chapter": "incollection",
    "Course": "misc",
    "Paper": "article",
    "Playbook": "misc",
    "Presentation": "misc",
    "Series": "misc",
}

TYPE_TO_CSL = {
    "Book": "book",
    "Book Chapter": "chapter",
    "Course": "webpage",
    "Paper": "article-journal",
    "Playbook": "webpage",
    "Presentation": "speech",
    "Series": "webpage",
}

TYPE_TO_RIS = {
    "Book": "BOOK",
    "Book Chapter": "CHAP",
    "Course": "ELEC",
    "Paper": "JOUR",
    "Playbook": "GEN",
    "Presentation": "CONF",
    "Series": "GEN",
}


@dataclass(frozen=True)
class Work:
    num: int
    citation_key: str
    year: int | str
    domain: str
    domain_name: str
    type: str
    title: str
    venue: str
    url: str
    doi: str
    docs_path: str
    has_paper_folder: bool
    has_full_text: bool = False
    has_images: bool = False
    has_skill_md: bool = False
    has_agents_md: bool = False
    has_readme: bool = False
    full_text_url: str = ""
    # Display names ("Family, Given", or a literal organization name) taken from
    # the Authors column, which fetch_work_authors.py fills from the DOI's own
    # registration agency. Empty where no registry record confirmed the list.
    authors: list[str] = field(default_factory=list)
    publication_date: str | None = None
    latest_update_date: str | None = None


def clean_text(value: str) -> str:
    """Remove Markdown and presentation-only glyphs from a field."""
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"<[^>]+>", "", value)
    return value.replace("📄", "").replace("📁", "").strip()


def doi_from_url(url: str) -> str:
    """Extract the DOI from the resolver path, not its query or fragment."""
    m = re.match(r"https?://(?:dx\.)?doi\.org/(10\.[^\s?#]+)", url)
    return m.group(1) if m else ""


def citation_key(row: BiblioRow, *, registry: dict | None = None) -> str:
    """Resolve the permanent source reservation; title/year never derive an ID."""
    return key_for_num(row.num, registry if registry is not None else load_registry())


def docs_path(row: BiblioRow) -> str:
    return f"papers/{row.folder}/" if row.folder else ""


def source_paths(repo_root: Path = REPO_ROOT) -> frozenset[str]:
    """Return source files visible to a clean cross-platform checkout.

    Generated public data must not depend on local ignored derivatives (such
    as extracted paper images). Include tracked files and non-ignored new
    source files so an author can still preview an unstaged intake, but exclude
    ignored workspace artifacts that a Linux CI checkout cannot see.
    """
    result = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=repo_root,
        check=False,
        capture_output=True,
    stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        raise RuntimeError("unable to enumerate Git-visible bibliography source files")
    return frozenset(
        path
        for path in result.stdout.decode("utf-8", errors="surrogateescape").split("\0")
        if path
    )


def row_to_work(
    row: BiblioRow,
    *,
    visible_source_paths: frozenset[str],
    repo_root: Path = REPO_ROOT,
    registry: dict | None = None,
    metadata: dict | None = None,
    publication_history: dict | None = None,
) -> Work:
    url = canonical_link_url(row.link_cell, row.venue)
    doi = doi_from_url(url)
    key = citation_key(row, registry=registry)
    title = clean_text(row.title)
    initial_date, update_date = publication_chronology(
        {"citation_key": key, "year": row.year, "doi": doi, "url": url, "title": title},
        metadata or {},
        (publication_history or {}).get(key),
    )
    domain = row.domain.strip()
    docs = docs_path(row)
    # Check only Git-visible source for full_text.md, images, and per-paper
    # agent docs. Ignored extraction output can exist on a maintainer's macOS
    # checkout but is absent from the clean Linux CI checkout; consulting the
    # raw filesystem here created a cross-platform false-green generator.
    has_ft = False
    has_img = False
    has_skill = False
    has_agents = False
    has_readme = False
    full_text_url = ""
    if docs:
        paper_root = docs.rstrip("/")
        if f"{paper_root}/full_text.md" in visible_source_paths:
            has_ft = True
            full_text_url = f"/{docs.rstrip('/')}/full_text.md"
            if media_plane_full_text_enabled(repo_root):
                media_url = paper_media_url(
                    repo_root, repo_root / paper_root / "full_text.md"
                )
                if media_url:
                    full_text_url = media_url
        has_img = any(
            path.startswith(f"{paper_root}/images/") for path in visible_source_paths
        )
        has_skill = f"{paper_root}/SKILL.md" in visible_source_paths
        has_agents = f"{paper_root}/AGENTS.md" in visible_source_paths
        has_readme = f"{paper_root}/README.md" in visible_source_paths
    return Work(
        num=row.num,
        citation_key=key,
        year=int(row.year) if row.year.isdigit() else row.year,
        domain=domain,
        domain_name=DOMAIN_NAMES.get(
            domain, DOMAIN_NAMES.get(domain.rstrip("\ufe0f"), "Other")
        ),
        type=row.typ,
        title=title,
        venue=clean_text(row.venue),
        url=url,
        doi=doi,
        docs_path=docs,
        has_paper_folder=bool(row.folder),
        has_full_text=has_ft,
        has_images=has_img,
        has_skill_md=has_skill,
        has_agents_md=has_agents,
        has_readme=has_readme,
        full_text_url=full_text_url,
        authors=list(row.authors),
        publication_date=initial_date,
        latest_update_date=update_date,
    )


def project_works(
    rows: list[BiblioRow],
    *,
    registry: dict | None = None,
    repo_root: Path = REPO_ROOT,
) -> list[Work]:
    """Load source metadata once per row and share chronology with the website."""
    visible = source_paths(repo_root)
    if registry is None:
        registry = load_registry(repo_root / "data/work-identifiers.json", repo_root=repo_root)

    def source_object(path: str) -> dict:
        file = source_file(repo_root, path, visible)
        if file is None:
            return {}
        value = json.loads(read_source_text(file, limit=2_097_152))
        if not isinstance(value, dict):
            raise ValueError(f"Bibliography source must be a JSON object: {path}")
        return value

    history = source_object("data/work-publication-history.json")
    if history and (history.get("schema_version") != 1 or not isinstance(history.get("works"), dict)):
        raise ValueError("Invalid work publication history")
    publication_history = history.get("works", {})
    return [
        row_to_work(
            row,
            visible_source_paths=visible,
            repo_root=repo_root,
            registry=registry,
            metadata=source_object(f"{docs_path(row)}metadata.json") if row.folder else None,
            publication_history=publication_history,
        )
        for row in rows
    ]


def author_names(work: Work) -> list[str]:
    """Export only the confirmed Authors column; an unknown list stays unknown."""
    return list(work.authors)


def split_author(name: str) -> dict:
    """Turn a "Family, Given" display name into CSL name parts."""
    if "," not in name:
        # An organization ("Active Inference Institute") is one literal name.
        return {"literal": name}
    family, _, given = name.partition(",")
    return {"family": family.strip(), "given": given.strip()}


def bib_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")


def bibtex_entry(
    work: Work,
    *,
    contributor_role: str = "author",
    structured_authors: list[dict] | None = None,
) -> str:
    entry_type = TYPE_TO_BIBTEX.get(work.type, "misc")
    fields = [
        ("title", work.title),
        (
            contributor_role,
            " and ".join(
                "{" + bib_escape(a["literal"]) + "}" for a in structured_authors
            )
            if structured_authors is not None
            else " and ".join(author_names(work)),
        ),
        ("year", str(work.year)),
    ]
    if entry_type in {"article", "incollection"} and work.venue:
        fields.append(
            ("journal" if entry_type == "article" else "booktitle", work.venue)
        )
    elif work.venue:
        fields.append(("howpublished", work.venue))
    if work.doi:
        fields.append(("doi", work.doi))
    if work.url:
        fields.append(("url", work.url))
    fields.extend(
        [
            ("keywords", f"{work.domain_name}; {work.type}"),
            (
                "note",
                f"Catalog row {work.num}; docs: {work.docs_path or 'not available'}",
            ),
        ]
    )
    body = ",\n".join(
        f"  {k} = {{{v}}}"
        if k == contributor_role and structured_authors is not None
        else f"  {k} = {{{bib_escape(v)}}}"
        for k, v in fields
        if v
    )
    return f"@{entry_type}{{{work.citation_key},\n{body}\n}}"


def csl_item(
    work: Work,
    *,
    contributor_role: str = "author",
    structured_authors: list[dict] | None = None,
) -> dict:
    authors = author_names(work)
    item = {
        "id": work.citation_key,
        "type": TYPE_TO_CSL.get(work.type, "article-journal"),
        "title": work.title,
        **(
            {
                contributor_role: (
                    [{"literal": a["literal"]} for a in structured_authors]
                    if structured_authors is not None
                    else [split_author(name) for name in authors]
                )
            }
            if authors
            else {}
        ),
        "issued": {"date-parts": [[work.year]]},
        "genre": work.type,
        "keyword": f"{work.domain_name}; {work.type}",
        "note": f"Catalog row {work.num}; docs: {work.docs_path or 'not available'}",
    }
    if work.venue:
        item["container-title"] = work.venue
        item["publisher"] = work.venue
    if work.doi:
        item["DOI"] = work.doi
    if work.url:
        item["URL"] = work.url
    return item


def ris_record(work: Work, *, contributor_role: str = "author") -> str:
    lines = [f"TY  - {TYPE_TO_RIS.get(work.type, 'GEN')}"]
    # RIS repeats AU for each author, in order.
    lines.extend(
        f"{'ED' if contributor_role == 'editor' else 'AU'}  - {name}"
        for name in author_names(work)
    )
    lines.extend([f"PY  - {work.year}", f"TI  - {work.title}"])
    if work.venue:
        lines.append(f"T2  - {work.venue}")
    if work.doi:
        lines.append(f"DO  - {work.doi}")
    if work.url:
        lines.append(f"UR  - {work.url}")
    lines.extend(
        [
            f"KW  - {work.domain_name}",
            f"KW  - {work.type}",
            f"N1  - Catalog row {work.num}; docs: {work.docs_path or 'not available'}",
            "ER  -",
        ]
    )
    return "\n".join(lines)


def existing_generated_at(path: Path) -> str | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("generated_at")
    except json.JSONDecodeError:
        return None


def _bibliography_roles(
    works: list[Work],
) -> tuple[dict[str, str], dict[str, list[dict] | None]]:
    from docxology_tools.author_entities import (
        load_author_records,
        reviewed_contributor_role,
        reviewed_literal_authors,
    )

    records = load_author_records(REPO_ROOT)
    roles = {
        work.citation_key: reviewed_contributor_role(asdict(work), records)
        for work in works
    }
    structured = {}
    for work in works:
        key = work.citation_key
        authors = reviewed_literal_authors(asdict(work), records)
        record = records.get(key, {})
        if (
            authors is None
            and not work.doi
            and work.authors
            and record.get("status") == "document_verified"
            and record.get("doi") is None
            and record.get("num") == work.num
            and record.get("title") == work.title
        ):
            literal_authors = [{"literal": name} for name in work.authors]
            if record.get("authors") == literal_authors:
                authors = literal_authors
        structured[key] = authors
    return roles, structured


def _works_payload(
    works: list[Work], roles: dict[str, str], generated_at: str | None = None
) -> dict:
    return {
        "generated_at": generated_at or generated_timestamp(),
        "source": "pages/BIBLIOGRAPHY.md",
        "schema_ref": "/data/agent-index.json#schemas/Work",
        "count": len(works),
        "works": [
            {
                **asdict(w),
                **(
                    {"contributor_role": "editor"}
                    if roles[w.citation_key] == "editor"
                    else {}
                ),
            }
            for w in works
        ],
    }


def _render_from_roles(
    works: list[Work],
    roles: dict[str, str],
    structured: dict[str, list[dict] | None],
    generated_at: str | None = None,
) -> dict[Path, str]:
    data_dir = REPO_ROOT / "data"
    return {
        REPO_ROOT / "bibliography.bib": "\n\n".join(
            bibtex_entry(
                w,
                contributor_role=roles[w.citation_key],
                structured_authors=structured[w.citation_key],
            )
            for w in works
        )
        + "\n",
        REPO_ROOT / "bibliography.ris": "\n\n".join(
            ris_record(w, contributor_role=roles[w.citation_key]) for w in works
        )
        + "\n",
        REPO_ROOT / "bibliography.csl.json": json.dumps(
            [
                csl_item(
                    w,
                    contributor_role=roles[w.citation_key],
                    structured_authors=structured[w.citation_key],
                )
                for w in works
            ],
            separators=(",", ":"),
            ensure_ascii=False,
        )
        + "\n",
        data_dir / "works.json": json.dumps(
            _works_payload(works, roles, generated_at), separators=(",", ":"), ensure_ascii=False
        )
        + "\n",
    }


def render_outputs(
    works: list[Work], generated_at: str | None = None
) -> dict[Path, str]:
    roles, structured = _bibliography_roles(works)
    return _render_from_roles(works, roles, structured, generated_at)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if generated files are stale"
    )
    parser.add_argument(
        "--register-new-identifiers",
        action="store_true",
        help="Explicitly allocate permanent keys for reviewed new bibliography rows before exporting",
    )
    args = parser.parse_args()
    if args.check and args.register_new_identifiers:
        parser.error("--check cannot write new identifier reservations")

    rows = list(iter_bibliography_rows())
    if args.register_new_identifiers:
        allocated = register_new_rows(rows)
        print(f"registered {len(allocated)} new permanent work identifiers")
    registry = load_registry()
    validate_catalog(rows, registry)
    works = project_works(rows, registry=registry)
    works_path = REPO_ROOT / "data" / "works.json"
    roles, structured = _bibliography_roles(works)
    if args.check:
        generated_at = existing_generated_at(works_path)
    else:
        generated_at = stable_generated_at(works_path, _works_payload(works, roles))
    outputs = _render_from_roles(works, roles, structured, generated_at)
    stale: list[str] = []
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(REPO_ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    if stale:
        raise SystemExit("Stale generated bibliography files: " + ", ".join(stale))

    action = "checked" if args.check else "wrote"
    print(f"{action} {len(outputs)} bibliography export files from {len(works)} works")


if __name__ == "__main__":
    main()
