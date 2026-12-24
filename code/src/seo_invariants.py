"""SEO invariant checks for publication canonicals, sitemap policy, and redirect stubs."""

from __future__ import annotations

import functools
from collections import OrderedDict
import json
import re
import urllib.parse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# REDIRECT_STUBS is re-exported for gsc_followup_preflight, which reads the
# stub list and the SEO invariants through this one module.
from docxology_tools.redirect_stubs import (  # noqa: E402,F401
    REDIRECT_STUBS,
    collect_redirect_errors,
    declared_stubs,
)
from site_nav import canonical_work_key  # noqa: E402
from citation_metadata import MetadataHead  # noqa: E402

SITE_ORIGIN = "https://danielarifriedman.com/"

_SITEMAP_LOC = re.compile(r"<loc>(https://danielarifriedman\.com/[^<]*)</loc>")


# One SEO pass runs eight checks over heavily overlapping page sets: a works
# page is read by four of them, and the two whole-repo checks walk every HTML
# file (``check_canonical_integrity`` twice on its own). Reading each revision
# of a file once turns ~5 full passes over the site into one. Each path retains one version, bounded by LRU eviction.
# Device, inode, size and nanosecond mtime/ctime invalidate rewrites, including
# atomic replacement and same-size edits with restored mtime. Recheck after
# each fresh read so a concurrently changing page cannot enter the cache.
_PAGE_CACHE_LIMIT = 4096
_TEXT_CACHE: OrderedDict[tuple[str, bool], tuple[tuple[int, ...], str]] = OrderedDict()


def clear_page_cache() -> None:
    """Drop the process-local page-text cache (used by the read-count tests)."""
    _TEXT_CACHE.clear()
    _head.cache_clear()


def _read(path: Path, *, strict: bool = False, limit: int | None = None) -> str:
    try:
        info = path.stat()
    except OSError:
        if strict:
            from docxology_tools.paper_artifacts import read_source_text

            return read_source_text(path, limit=limit or 32 * 1024 * 1024)
        return path.read_text(encoding="utf-8", errors="replace")
    if limit is not None and info.st_size > limit:
        raise ValueError(f"Oversized public source input: {path}")
    key = (str(path), strict)
    version = (
        info.st_dev,
        info.st_ino,
        info.st_size,
        info.st_mtime_ns,
        info.st_ctime_ns,
    )
    cached = _TEXT_CACHE.get(key)
    if cached is not None and cached[0] == version:
        _TEXT_CACHE.move_to_end(key)
        return cached[1]
    if strict:
        from docxology_tools.paper_artifacts import read_source_text

        text = read_source_text(path, limit=limit or 32 * 1024 * 1024)
    else:
        text = path.read_text(encoding="utf-8", errors="replace")
    after = path.stat()
    if version != (
        after.st_dev,
        after.st_ino,
        after.st_size,
        after.st_mtime_ns,
        after.st_ctime_ns,
    ):
        raise OSError(f"page changed while reading: {path}")
    _TEXT_CACHE[key] = (version, text)
    _TEXT_CACHE.move_to_end(key)
    while len(_TEXT_CACHE) > _PAGE_CACHE_LIMIT:
        _TEXT_CACHE.popitem(last=False)
    return text


def _read_json(path: Path, *, limit: int = 32 * 1024 * 1024) -> str:
    return _read(path, strict=True, limit=limit)


@functools.lru_cache(maxsize=_PAGE_CACHE_LIMIT)
def _head(html: str) -> MetadataHead:
    return MetadataHead.parse(html)


def _single(values: list[str]) -> str | None:
    return values[0].strip() if len(values) == 1 and values[0].strip() else None


def _meta_robots(html: str) -> str | None:
    value = _single(_head(html).names.get("robots", []))
    return value.casefold() if value else None


def _canonical(html: str) -> str | None:
    return _single(_head(html).canonicals)


def _property_meta(html: str, prop: str) -> str | None:
    return _single(_head(html).properties.get(prop.casefold(), []))


def _name_meta(html: str, name: str) -> str | None:
    return _single(_head(html).names.get(name.casefold(), []))


def _works_by_docs_path(repo_root: Path) -> dict[str, dict]:
    works = json.loads(_read_json(repo_root / "data" / "works.json"))["works"]
    out: dict[str, dict] = {}
    for work in works:
        path = str(work.get("docs_path") or "").strip().rstrip("/")
        if path and path not in out:
            # Shared concept/version folders canonicalize to the first catalog
            # row, which is the folder's citation authority.
            out[path] = work
    return out


def check_paper_pages(repo_root: Path) -> list[str]:
    errors: list[str] = []
    for docs_path, work in _works_by_docs_path(repo_root).items():
        rel = f"{docs_path}/index.html"
        path = repo_root / rel
        if not path.is_file():
            errors.append(f"missing paper page: {rel}")
            continue
        html = _read(path)
        robots = _meta_robots(html)
        if robots != "noindex, follow":
            errors.append(f"{rel}: expected robots noindex, follow; got {robots!r}")
        expected = f"{SITE_ORIGIN}works/{work['citation_key']}.html"
        canonical = _canonical(html)
        if canonical != expected:
            errors.append(f"{rel}: canonical {canonical!r} != {expected!r}")
        if "application/ld+json" in html:
            errors.append(f"{rel}: noindex paper page must not emit JSON-LD")
    return errors


def check_work_pages(repo_root: Path) -> list[str]:
    errors: list[str] = []
    redirects = declared_stubs()
    works_dir = repo_root / "works"
    for path in sorted(works_dir.glob("*.html")):
        rel = f"works/{path.name}"
        if rel in redirects:
            # Exact redirect content is checked by collect_redirect_errors.
            continue
        html = _read(path)
        robots = _meta_robots(html)
        if robots != "index, follow":
            errors.append(f"{rel}: expected robots index, follow; got {robots!r}")
        canonical = _canonical(html)
        if path.name == "index.html":
            expected = f"{SITE_ORIGIN}works/"
        else:
            # Duplicate works canonicalize to their primary entry (see WORK_CANONICAL_OVERRIDES).
            expected = f"{SITE_ORIGIN}works/{canonical_work_key(path.stem)}.html"
        if canonical != expected:
            errors.append(f"{rel}: canonical {canonical!r} != {expected!r}")
    return errors


def check_work_citations(repo_root: Path) -> list[str]:
    """Bind crawler-visible citation identity and PDF links to public sources.

    This checks site integration, not Scholar inclusion. The same-directory
    PDF requirement remains a separately documented hosting constraint.
    """
    from docxology_tools.author_entities import load_author_records, verified_author_types
    from docxology_tools.citation_metadata import (
        CitationHead,
        citation_evidence_gap,
        citation_role,
        journal_fields,
        publication_date,
    )
    from docxology_tools.paper_artifacts import PaperResources, source_paths
    from build_work_pages import display_name
    from docxology_tools.scholar_pdf_projection import abstract_visible

    errors: list[str] = []
    works = json.loads(_read_json(repo_root / "data/works.json"))["works"]
    author_records = load_author_records(repo_root)
    visible = source_paths(repo_root)
    for work in works:
        rel = f"works/{work['citation_key']}.html"
        path = repo_root / rel
        if not path.is_file():
            errors.append(f"missing citation page: {rel}")
            continue
        page_text = _read(path)
        parser = CitationHead.parse(page_text)
        tags = parser.tags
        resources = PaperResources.load(
            repo_root, work.get("docs_path", ""), visible, read_text=_read_json
        )
        if resources.scholar_pdf and not abstract_visible(page_text, (resources.metadata or {}).get("abstract", "")):
            errors.append(f"{rel}: reviewed complete author abstract is not publicly visible")
        author_types = verified_author_types(work, author_records)
        expected = {
            "citation_title": [work["title"]],
            f"citation_{citation_role(work)}": [
                display_name(name, author_types.get(name))
                for name in work.get("authors") or []
            ],
            "citation_publication_date": [
                publication_date(work, resources.metadata or {}).replace("-", "/")
            ],
        }
        if work.get("doi"):
            expected["citation_doi"] = [work["doi"]]
        if resources.primary_pdf_url:
            expected["citation_pdf_url"] = [resources.primary_pdf_url]
        if work.get("authors"):
            expected.update(
                {
                    f"citation_{name}": [value]
                    for name, value in journal_fields(
                        work, resources.metadata or {}
                    ).items()
                }
            )
        if citation_evidence_gap(work):
            expected = {}
        for name in tags.keys() | expected.keys():
            if tags.get(name, []) != expected.get(name, []):
                errors.append(
                    f"{rel}: {name} differs from authoritative citation metadata"
                )
    return errors


def check_redirect_stubs(repo_root: Path) -> list[str]:
    return collect_redirect_errors(repo_root)


def check_sitemap_policy(repo_root: Path) -> list[str]:
    errors: list[str] = []
    text = _read(repo_root / "sitemap.xml")
    actual = _SITEMAP_LOC.findall(text)
    # Deferred import: breaks the seo_invariants -> orchestrators -> docxology_tools cycle.
    from build_sitemap import sitemap_locs

    expected = sitemap_locs()
    if sorted(actual) != sorted(expected):
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        if missing:
            errors.append(
                f"sitemap missing policy URLs: {', '.join(missing[:5])}"
                + (" ..." if len(missing) > 5 else "")
            )
        if extra:
            errors.append(
                f"sitemap has non-policy URLs: {', '.join(extra[:5])}"
                + (" ..." if len(extra) > 5 else "")
            )
    for loc in actual:
        if "/papers/" in loc:
            errors.append(f"sitemap must not list paper folder: {loc}")
    return errors


def _meta_description(html: str) -> str | None:
    return _name_meta(html, "description")


def _indexable_public_html(repo_root: Path) -> list[Path]:
    """Return public HTML files that are allowed to be indexed."""
    from deploy_seo_security import EXCLUDED_HTML_PATH_PARTS, SKIP_PAGES

    return [
        path
        for path in sorted(repo_root.rglob("*.html"))
        if not EXCLUDED_HTML_PATH_PARTS.intersection(path.parts)
        and path.name not in SKIP_PAGES
    ]


def check_social_meta(repo_root: Path) -> list[str]:
    """Every indexable page with an og:image must also carry a Twitter Card
    (twitter:card) and og:image:alt, so X/Slack/Discord render rich previews."""
    errors: list[str] = []
    for path in _indexable_public_html(repo_root):
        html = _read(path)
        robots = _meta_robots(html)
        if robots and robots.startswith("noindex"):
            continue
        if not _head(html).properties.get("og:image"):
            continue
        rel = str(path.relative_to(repo_root))
        if not _name_meta(html, "twitter:card"):
            errors.append(f"{rel}: og:image present but missing twitter:card")
        if not _property_meta(html, "og:image:alt"):
            errors.append(f"{rel}: og:image present but missing og:image:alt")
        if not _name_meta(html, "twitter:image:alt"):
            errors.append(f"{rel}: og:image present but missing twitter:image:alt")
        if path.parent == repo_root:
            og_title = _property_meta(html, "og:title")
            twitter_title = _name_meta(html, "twitter:title")
            image_alt = _property_meta(html, "og:image:alt")
            if og_title and twitter_title and og_title != twitter_title:
                errors.append(
                    f"{rel}: twitter:title {twitter_title!r} != og:title {og_title!r}"
                )
            if og_title and image_alt and og_title != image_alt:
                errors.append(
                    f"{rel}: og:image:alt {image_alt!r} != og:title {og_title!r}"
                )
    return errors


def check_meta_descriptions(repo_root: Path) -> list[str]:
    """Indexable public pages need a non-empty SERP-sized meta description."""
    errors: list[str] = []
    for path in _indexable_public_html(repo_root):
        html = _read(path)
        robots = _meta_robots(html)
        if robots and robots.startswith("noindex"):
            continue
        rel = path.relative_to(repo_root).as_posix()
        description = _meta_description(html)
        if description is None or not description.strip():
            errors.append(f"{rel}: missing meta description")
            continue
        if len(description) > 160:
            errors.append(
                f"{rel}: meta description {len(description)} rendered chars (>160)"
            )
    return errors


_JSONLD_SCRIPT = re.compile(
    r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.I | re.S,
)


def check_jsonld_syntax(repo_root: Path) -> list[str]:
    """Inline JSON-LD blocks on indexable pages must be valid JSON objects."""
    errors: list[str] = []
    for path in _indexable_public_html(repo_root):
        html = _read(path)
        blocks = _JSONLD_SCRIPT.findall(html)
        if not blocks:
            continue
        rel = path.relative_to(repo_root).as_posix()
        for index, block in enumerate(blocks, start=1):
            try:
                payload = json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(
                    f"{rel}: JSON-LD block {index} is invalid JSON ({exc.msg})"
                )
                continue
            if not isinstance(payload, (dict, list)):
                errors.append(
                    f"{rel}: JSON-LD block {index} must be a JSON object or array"
                )
    return errors


def check_work_descriptions(repo_root: Path) -> list[str]:
    """Work-page meta descriptions must be clipped on a word boundary, never by
    a hard character cut. Truncated descriptions end with an ellipsis (…); the
    rendered (unescaped) length must stay within the ~160-char SERP budget.
    Word-boundary correctness itself is covered by the clip_description unit
    test in test_site_nav.py."""
    errors: list[str] = []
    for path in sorted((repo_root / "works").glob("*.html")):
        if path.name == "index.html":
            continue
        desc = _meta_description(_read(path))
        if desc is None:
            errors.append(f"works/{path.name}: missing meta description")
            continue
        rendered = desc  # MetadataHead already decodes HTML entities once.
        if len(rendered) > 160:
            errors.append(
                f"works/{path.name}: meta description {len(rendered)} rendered chars (>160)"
            )
    return errors


def _dir_form(rel: str) -> str:
    """Normalize "dir/index.html", "dir/", "index.html", and "" to one form."""
    if rel in ("index.html", ""):
        return ""
    if rel.endswith("/index.html"):
        return rel[: -len("index.html")]
    return rel


@functools.lru_cache(maxsize=None)
def _repo_relative_target(parent: str, link: str, repo_root: Path) -> str | None:
    """Resolve a relative href to a repo-root-relative path, or ``None``.

    Shared nav, footer, and breadcrumb links repeat on every page, so the same
    ``(page directory, href)`` pair is resolved thousands of times per pass;
    ``Path.resolve()`` is a syscall walk, and memoizing it is the difference
    between a minute and a second on the works/ and videos/ trees.
    """
    try:
        return str((Path(parent) / link).resolve().relative_to(repo_root))
    except ValueError:
        return None


def check_canonical_integrity(repo_root: Path) -> list[str]:
    """Zero internal links may target a page whose own canonical points elsewhere.

    A link to a URL that self-canonicalizes to a different address dilutes
    ranking signals and contradicts the site canonical policy (docs/seo/
    canonical-policy.md): internal links must target the canonical form.
    Redirect stubs (noindex + canonical away) are the known exception — a link
    to them is a policy violation, not a page defect, and is reported as such.
    """
    errors: list[str] = []
    resolved_root = repo_root.resolve()
    href_re = re.compile(r'<a\b[^>]*?href=["\x27]([^"\x27]+)["\x27]', re.I)
    canonical_by_rel: dict[str, str] = {}
    pages: list[Path] = []
    # Deferred import: breaks the seo_invariants -> orchestrators -> docxology_tools cycle.
    from deploy_seo_security import EXCLUDED_HTML_PATH_PARTS

    for path in sorted(repo_root.rglob("*.html")):
        if EXCLUDED_HTML_PATH_PARTS.intersection(path.parts):
            continue
        if path.name == "googlef0f1a1a4a7ba4be8.html":
            continue
        pages.append(path)
    # Pass 1: record each page's own canonical target (relative to repo root),
    # keyed by the page's own root-relative path. stub.html -> good.html means
    # canonical_by_rel["stub.html"] == "good.html" != "stub.html".
    for path in pages:
        canonical = _canonical(_read(path))
        if not canonical:
            continue
        parsed = urllib.parse.urlsplit(canonical)
        if parsed.netloc and parsed.netloc != "danielarifriedman.com":
            continue
        page_rel = urllib.parse.unquote(
            urllib.parse.urlsplit(
                f"https://danielarifriedman.com/{path.relative_to(repo_root)}"
            ).path
        ).lstrip("/")
        canonical_target = urllib.parse.unquote(parsed.path).lstrip("/")
        canonical_by_rel[page_rel] = canonical_target

    def canonical_points_elsewhere(rel: str) -> bool:
        if rel not in canonical_by_rel:
            return False
        return _dir_form(canonical_by_rel[rel]) != _dir_form(rel)

    # Pass 2: every internal href must not land on an away-canonical page.
    for path in pages:
        html_text = _read(path)
        rel_self = str(path.relative_to(repo_root))
        for href in href_re.findall(html_text):
            link = href.strip()
            if link.startswith(
                ("#", "http://", "https://", "mailto:", "tel:", "javascript:", "data:")
            ):
                if link.startswith("https://danielarifriedman.com/"):
                    link = link.removeprefix("https://danielarifriedman.com/")
                else:
                    continue
            if not link or link.startswith("//"):
                continue
            if "${" in link or "{" in link:
                continue
            link = urllib.parse.unquote(link.split("#", 1)[0].split("?", 1)[0])
            if not link:
                continue
            # Resolve to a repo-root-relative path.
            if link.startswith("/"):
                rel_target = link.lstrip("/")
            else:
                rel_target = _repo_relative_target(
                    str(path.parent), link, resolved_root
                )
                if rel_target is None:
                    continue
            if canonical_points_elsewhere(rel_target):
                errors.append(
                    f"{rel_self}: internal link {href!r} targets {rel_target}, "
                    "whose canonical points elsewhere"
                )
    return errors


def check_public_html_security(repo_root: Path) -> list[str]:
    """Check security metadata and crawler-visible JSON-LD across public HTML."""
    errors: list[str] = []
    # Deferred import: breaks the seo_invariants -> orchestrators -> docxology_tools cycle.
    from deploy_seo_security import EXCLUDED_HTML_PATH_PARTS

    for path in sorted(repo_root.rglob("*.html")):
        # The writer and the invariant checker must agree on what is public
        # HTML. In particular, a local browser/PDF optional dependency must
        # never turn bundled third-party diagnostic pages into site failures.
        if EXCLUDED_HTML_PATH_PARTS.intersection(path.parts):
            continue
        text = _read(path)
        rel = str(path.relative_to(repo_root))
        if path.name == "googlef0f1a1a4a7ba4be8.html":
            continue
        # Redirects, legacy paper folders, and other intentionally non-indexable
        # documents are allowed to omit the indexable-page security head. Their
        # canonical/robots policy is checked separately above.
        robots = _meta_robots(text)
        if robots and "noindex" in robots:
            continue
        if 'http-equiv="Content-Security-Policy"' not in text:
            errors.append(f"{rel}: missing CSP meta policy")
        else:
            match = re.search(
                r'http-equiv="Content-Security-Policy"\s+content="([^"]+)"', text, re.I
            )
            policy = match.group(1) if match else ""
            if "frame-src https://www.youtube-nocookie.com" not in policy:
                errors.append(f"{rel}: CSP missing YouTube frame-src allowlist")
            if "fonts.googleapis.com" in policy or "fonts.gstatic.com" in policy:
                errors.append(f"{rel}: CSP retains removed runtime font provider")
        if 'name="referrer"' not in text:
            errors.append(f"{rel}: missing referrer policy")
        if re.search(
            r'<script\s+type=["\']application/ld\+json["\'][^>]*\ssrc=', text, re.I
        ):
            errors.append(f"{rel}: JSON-LD must be inline, not external script src")
        for iframe in re.findall(r"<iframe\b[^>]*>", text, re.I):
            src = re.search(r'\bsrc="([^"]+)"', iframe, re.I)
            if src and "youtube-nocookie.com" in src.group(1):
                if 'referrerpolicy="strict-origin-when-cross-origin"' not in iframe:
                    errors.append(f"{rel}: YouTube iframe missing referrerpolicy")
                if 'title="' not in iframe:
                    errors.append(f"{rel}: iframe missing accessible title")
    return errors


def check_head_canonicals(repo_root: Path) -> list[str]:
    """Reject missing/ambiguous canonicals across every published HTML family."""
    from deploy_seo_security import EXCLUDED_HTML_PATH_PARTS, SKIP_PAGES

    errors = []
    for path in sorted(repo_root.rglob("*.html")):
        if EXCLUDED_HTML_PATH_PARTS.intersection(path.parts) or path.name in SKIP_PAGES:
            continue
        head = _head(_read(path))
        rel = path.relative_to(repo_root).as_posix()
        canonical = _single(head.canonicals)
        if canonical is None:
            errors.append(f"{rel}: expected exactly one nonempty head canonical")
            continue
        try:
            url = urllib.parse.urlsplit(canonical)
        except ValueError:
            errors.append(f"{rel}: invalid canonical URL")
            continue
        if (
            url.scheme != "https"
            or url.netloc != "danielarifriedman.com"
            or url.query
            or url.fragment
        ):
            errors.append(
                f"{rel}: canonical must use the apex HTTPS origin without query or fragment"
            )
        if len(head.names.get("robots", [])) > 1:
            errors.append(f"{rel}: duplicate head robots directives")
    return errors


_ANCHOR_TAG = re.compile(r"<a\b[^>]*>", re.I)
_ANCHOR_HREF = re.compile(r"""\bhref\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
_ANCHOR_REL = re.compile(r"""\brel\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
_UPLOAD_DATE = re.compile(r'"uploadDate"\s*:\s*"([^"]*)"')
_TZ_DATETIME = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})$"
)


def _internal_path(href: str) -> str | None:
    """Return the site-relative target of an internal link, or None if external."""
    if href.startswith(SITE_ORIGIN):
        return href[len(SITE_ORIGIN) :]
    if re.match(r"^[a-z][a-z0-9+.-]*:|^//", href, re.I) or href.startswith("#"):
        return None
    return href


def check_crawl_hygiene(repo_root: Path) -> list[str]:
    """Keep internal links on canonical, crawlable URLs (Search Console follow-up).

    * Canonical URLs never carry a query string, so every internal link with
      one (client-side search, reading-list and filter routes) is
      ``rel="nofollow"`` to keep parameter variants out of the crawl.
    * The homepage is linked as the site root, never ``index.html``, so
      crawlers do not record ``/index.html`` as a duplicate.
    * Video ``uploadDate`` values carry an explicit time-zone offset.
    """
    from deploy_seo_security import EXCLUDED_HTML_PATH_PARTS

    errors: list[str] = []
    for path in sorted(repo_root.rglob("*.html")):
        if EXCLUDED_HTML_PATH_PARTS.intersection(path.parts) or "reports" in path.parts:
            continue
        if path.name == "googlef0f1a1a4a7ba4be8.html":
            continue
        text = _read(path)
        rel = path.relative_to(repo_root).as_posix()
        parent = path.parent.relative_to(repo_root).as_posix()
        for tag in _ANCHOR_TAG.findall(text):
            href_match = _ANCHOR_HREF.search(tag)
            if not href_match:
                continue
            href = (
                href_match.group(1)
                if href_match.group(1) is not None
                else href_match.group(2)
            )
            target = _internal_path(href)
            if target is None:
                continue
            path_part = target.split("#", 1)[0]
            if "?" in path_part:
                rel_match = _ANCHOR_REL.search(tag)
                rel_value = (
                    (rel_match.group(1) or rel_match.group(2) or "")
                    if rel_match
                    else ""
                )
                if "nofollow" not in rel_value.lower().split():
                    errors.append(
                        f'{rel}: internal query link must be rel="nofollow": {href[:120]}'
                    )
                path_part = path_part.split("?", 1)[0]
            if not path_part.endswith("index.html"):
                continue
            base = "https://site.invalid/" + ("" if parent == "." else parent + "/")
            resolved = urllib.parse.urlsplit(urllib.parse.urljoin(base, path_part)).path
            if resolved == "/index.html":
                errors.append(
                    f"{rel}: link the homepage as the site root, not index.html: {href[:120]}"
                )
    videos = repo_root / "videos"
    if videos.is_dir():
        for path in sorted(videos.glob("*.html")):
            if path.name == "index.html":
                continue
            for value in _UPLOAD_DATE.findall(_read(path)):
                if not _TZ_DATETIME.match(value):
                    errors.append(
                        f"{path.relative_to(repo_root).as_posix()}: uploadDate needs a time-zone-qualified datetime, got {value!r}"
                    )
    return errors


def collect_seo_errors(repo_root: Path | None = None) -> list[str]:
    root = repo_root or REPO_ROOT
    errors: list[str] = []
    errors.extend(check_paper_pages(root))
    errors.extend(check_work_pages(root))
    errors.extend(check_work_citations(root))
    errors.extend(check_redirect_stubs(root))
    errors.extend(check_sitemap_policy(root))
    errors.extend(check_social_meta(root))
    errors.extend(check_meta_descriptions(root))
    errors.extend(check_work_descriptions(root))
    errors.extend(check_jsonld_syntax(root))
    errors.extend(check_public_html_security(root))
    errors.extend(check_canonical_integrity(root))
    errors.extend(check_head_canonicals(root))
    errors.extend(check_crawl_hygiene(root))
    return errors
