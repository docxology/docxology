"""Compose deterministic social posting bundles for every cataloged work.

Each work with a paper folder gets a :class:`PaperBundle.v1` document beside
its folder (or below social/ when a folder is shared), a human-readable
posting guide, a plain-text post and a row in the
site-wide ``social/README.md`` index.  The aggregate ``data/social-bundles.json``
also carries works without a folder, whose only bundle representation is that
aggregate.

Composition is deliberately text-only: the module reads curated metadata,
work-title enrichment, the generated cover/figure manifests, and the optional
per-folder ``PaperMedia.v1`` manifest.  It never renders images, never touches
the network, and never invents a claim that is absent from those inputs.

``generated_at`` follows the repository's stable-timestamp pattern: a rendered
payload whose body is unchanged keeps the timestamp already on disk, so
``--check`` passes immediately after ``--apply``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from urllib.parse import quote, urlsplit

from docxology_tools.abstract_text import abstract_display_text
from docxology_tools.generated_outputs import (
    output_drift,
    read_generated_output_text,
    read_output_texts,
    safe_generated_output_path,
    stable_generated_output_timestamp,
    write_generated_output_text,
)
from docxology_tools.paper_artifacts import (
    GITHUB_TREE,
    PaperResources,
    paper_media_url,
    source_paths,
)
from docxology_tools.paper_gallery import WORK_FIGURES_MANIFEST
from docxology_tools.report_paths import generated_timestamp
from docxology_tools.software_project_pages import software_project_path
from docxology_tools.site_nav import canonical_work_key
from docxology_tools.work_visuals import COVERS_MANIFEST

REPO_ROOT = Path(__file__).resolve().parents[2]

SCHEMA_VERSION = "PaperBundle.v1"
AGGREGATE_SCHEMA_VERSION = "SocialBundles.v1"
PAPER_MEDIA_SCHEMA_VERSION = "PaperMedia.v1"
WORK_PAGE_BASE = "https://danielarifriedman.com/works/"
SOFTWARE_CATALOG = "data/software.json"
PUBLISHING_STATUS = "data/publishing-status.json"
WORK_ENRICHMENT = "data/work-enrichment.json"
WORKS_CATALOG = "data/works.json"
AGGREGATE_PAGE = "data/social-bundles.json"
SOCIAL_INDEX = "social/README.md"
BUNDLE_NAME = "bundle.json"
SOCIAL_MARKDOWN = "SOCIAL.md"
POST_TEXT = "social/post.txt"
MEDIA_MANIFEST = "social/images/manifest.json"

#: Bounds from the public share targets.  Keep these together so a test or a
#: future platform can see the exact contract without decoding prose limits.
BLUESKY_LIMIT = 300
MASTODON_LIMIT = 500
LINKEDIN_LIMIT = 3000
X_LIMIT = 280
POST_LIMIT = 1200
SHORT_POST_LIMIT = 300

_HIGHLIGHT_LIMIT = 4
_PERSONAL_DATA = re.compile(r"[\x00-\x1f\x7f]")
_OWNER_REPO_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
_PATH_PART_RE = re.compile(r"[A-Za-z0-9_.-]+")
_PDF_SUFFIX_RE = re.compile(r"/[^/]+\.pdf(?:/content)?$", re.IGNORECASE)
_URL_RE = re.compile(r"(?i)\b(?:https?://|www\.)\S+")
_MARKDOWN_LINK_RE = re.compile(r"\[([^\]]+)\]\((?:https?://|www\.)[^)]*\)")
_TIME_RE = re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?\b")
_SESSION_RE = re.compile(r"(?i)\bSession\s+\d+(?:\.\d+)?\b")
_HASH_RE = re.compile(r"(?i)\b(?:PDF\s+)?SHA-256\s*[:=]?\s*[0-9a-f]{32,}\b")
_MONTHS = (
    "January|February|March|April|May|June|July|August|"
    "September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"
)
_DATE_PATTERN = (
    r"(?:\b(?:" + _MONTHS + r")\s+\d{1,2}(?:\s*[-–]\s*\d{1,2})?,?\s+\d{4}\b"
    r"|\b\d{1,2}\s+(?:" + _MONTHS + r")\s+\d{4}\b)"
)
_TRAILING_METADATA_RE = re.compile(
    r"(?:\s*[-,;:]?\s*(?:"
    + _DATE_PATTERN
    + r"|Session\s+\d+(?:\.\d+)?|\d{1,2}:\d{2}(?::\d{2})?))+\s*$",
    re.IGNORECASE,
)
_LABEL_LINE_RE = re.compile(
    r"(?i)^(?:youtube watch link|direct link|all information|"
    r"information on the institute|source|repository|zenodo|doi|"
    r"github release|pdf sha-256|associated artifacts|watch link|program)\b"
)
_ABBREVIATION_RE = re.compile(
    r"(?i)(?:\b(?:et\s+al|e\.g|i\.e|vs|v|cf|resp|approx|ca|dr|mr|mrs|ms|"
    r"prof|fig|figs|no|vol|pp|p|st|jr|sr|inc|ltd|u\.s|u\.k|u\.n|"
    r"ph\.d|m\.d|b\.s|m\.s))$"
)
_SENTENCE_BOUNDARY_RE = re.compile(r"([.!?]+)([\"'”’)\]]*)(?=\s|$)")
_URL_TRAILING = ".,;:!?)]}\"'"


@dataclass(frozen=True)
class Catalogs:
    """Curated cross-work tables loaded once per rendering pass."""

    enrichment: dict[str, dict]
    covers: dict[str, dict]
    figures: dict[str, dict]
    software_by_paper: dict[str, dict]
    software_by_url: dict[str, dict]
    publishing_by_title: dict[str, dict]


@dataclass(frozen=True)
class BundleOutputs:
    """The complete rendered file set for one invocation."""

    files: dict[Path, str]
    bundle_count: int
    work_count: int


def _read_json(path: Path, default: object) -> object:
    if not path.is_file():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError, ValueError:
        return default


def _object(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def _string_list(value: object) -> list[str]:
    if not isinstance(value, (list, tuple)):
        return []
    items: list[str] = []
    for item in value:
        if isinstance(item, str):
            text = _one_line(item)
            if text:
                items.append(text)
    return items


def _one_line(value: object) -> str:
    """Render inert metadata text on one line without dropping content."""
    text = abstract_display_text(value)
    return " ".join(text.split()) if text else ""


def _clean_docs_path(value: object) -> str:
    if not isinstance(value, str):
        return ""
    return value.strip().rstrip("/")


def _docs_key(value: object) -> str:
    clean = _clean_docs_path(value)
    return f"{clean}/" if clean else ""


def _work_key(value: object) -> str:
    if not isinstance(value, str):
        return ""
    key = value.strip()
    if not key or key in {".", ".."} or not _PATH_PART_RE.fullmatch(key):
        return ""
    return key


def load_works(repo_root: Path) -> list[dict]:
    """Load the curated work catalog in its authored order."""
    payload = _read_json(repo_root / WORKS_CATALOG, {})
    works = _object(payload).get("works")
    if not isinstance(works, list):
        raise ValueError("data/works.json must contain a works list")
    return [work for work in works if isinstance(work, dict)]


def load_catalogs(repo_root: Path) -> Catalogs:
    """Index enrichment, media manifests, software, and publication status."""
    enrichment_payload = _object(_read_json(repo_root / WORK_ENRICHMENT, {}))
    enrichment = _object(enrichment_payload.get("works"))

    cover_payload = _object(_read_json(repo_root / COVERS_MANIFEST, {}))
    if cover_payload.get("schema_version") != "WorkCovers.v1":
        covers = {}
    else:
        covers = _object(cover_payload.get("covers") or cover_payload.get("works"))

    figure_payload = _object(_read_json(repo_root / WORK_FIGURES_MANIFEST, {}))
    if figure_payload.get("schema_version") != "WorkFigures.v1":
        figures = {}
    else:
        figures = _object(figure_payload.get("works"))

    software_by_paper: dict[str, dict] = {}
    software_by_url: dict[str, dict] = {}
    software_payload = _object(_read_json(repo_root / SOFTWARE_CATALOG, {}))
    for row in software_payload.get("repositories") or []:
        if not isinstance(row, dict):
            continue
        paper_path = _clean_docs_path(row.get("paper_path"))
        if paper_path:
            software_by_paper.setdefault(paper_path, row)
        url = normalize_github_repository(row.get("url"))
        if url:
            software_by_url.setdefault(url.casefold(), row)

    publishing_by_title: dict[str, dict] = {}
    publishing_payload = _read_json(repo_root / PUBLISHING_STATUS, [])
    for entry in publishing_payload if isinstance(publishing_payload, list) else []:
        if not isinstance(entry, dict):
            continue
        title = _one_line(entry.get("title"))
        if title:
            publishing_by_title.setdefault(title.casefold(), entry)

    return Catalogs(
        enrichment=enrichment,
        covers=covers,
        figures=figures,
        software_by_paper=software_by_paper,
        software_by_url=software_by_url,
        publishing_by_title=publishing_by_title,
    )


def _work_number(work: dict) -> int:
    value = work.get("num")
    return value if type(value) is int else 1 << 30


def _folder_groups(works: list[dict]) -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = {}
    for work in works:
        folder = _clean_docs_path(work.get("docs_path"))
        if folder:
            groups.setdefault(folder, []).append(work)
    return groups


def _canonical_keys(works: list[dict]) -> dict[str, str]:
    """Return the lowest-numbered work's citation key for every folder."""
    canonical: dict[str, str] = {}
    for folder, members in _folder_groups(works).items():
        ordered = sorted(
            members,
            key=lambda work: (_work_number(work), str(work.get("citation_key", ""))),
        )
        key = _work_key(ordered[0].get("citation_key"))
        if key:
            canonical[folder] = key
    return canonical


def bundle_paths(works: list[dict]) -> dict[str, tuple[Path, Path, Path]]:
    """Locate each record's JSON, Markdown and text, even for targeted runs."""
    primary = _canonical_keys(works)
    paths = {}
    for work in works:
        folder = _clean_docs_path(work.get("docs_path"))
        key = _work_key(work.get("citation_key"))
        if not folder or not key:
            continue
        if not folder.startswith("papers/") or _repo_relative_path(folder) != folder:
            raise ValueError(f"Invalid paper folder for {key}")
        directory = Path(folder)
        if primary[folder] == key:
            paths[key] = (directory / BUNDLE_NAME, directory / SOCIAL_MARKDOWN, directory / POST_TEXT)
        else:
            social = directory / "social"
            paths[key] = (social / f"{key}.json", social / f"{key}.md", social / f"{key}.txt")
    return paths


def normalize_folder_filter(value: str) -> str:
    """Accept ``2026_Example``, ``papers/2026_Example`` or a trailing slash."""
    clean = value.strip().strip("/")
    if not clean:
        return ""
    return clean if clean.startswith("papers/") else f"papers/{clean}"


def normalize_github_repository(value: object) -> str | None:
    """Return ``https://github.com/<owner>/<repo>`` for a safe repository URL.

    A bare ``owner/repo`` identifier is accepted.  Anything with a scheme other
    than HTTPS, a non-GitHub host, credentials, a query, a fragment, or a path
    that is not exactly two segments is rejected rather than guessed at.
    """
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or _PERSONAL_DATA.search(text) or " " in text:
        return None
    if _OWNER_REPO_RE.fullmatch(text):
        owner, repo = text.split("/", 1)
    else:
        try:
            parsed = urlsplit(text)
            port = parsed.port
        except ValueError:
            return None
        if (
            parsed.scheme != "https"
            or parsed.netloc != "github.com"
            or parsed.username
            or parsed.password
            or port is not None
            or parsed.query
            or parsed.fragment
        ):
            return None
        parts = [part for part in parsed.path.split("/") if part]
        if len(parts) != 2:
            return None
        owner, repo = parts
    if repo.casefold().endswith(".git"):
        repo = repo[:-4]
    for part in (owner, repo):
        if not _PATH_PART_RE.fullmatch(part) or part in {".", ".."}:
            return None
    return f"https://github.com/{owner}/{repo}"


def resolve_codebase_url(
    work: dict,
    metadata: dict,
    software_by_paper: dict[str, dict],
    publishing_by_title: dict[str, dict],
) -> str | None:
    """Resolve the associated software repository in documented precedence."""
    candidates: list[object] = [metadata.get("github_repo")]
    for item in metadata.get("related_resources") or []:
        if isinstance(item, dict) and item.get("type") == "repository":
            candidates.append(item.get("url"))
    related_software = metadata.get("related_software")
    if isinstance(related_software, list) and related_software:
        candidates.append(related_software[0])
    row = software_by_paper.get(_clean_docs_path(work.get("docs_path")))
    if row:
        candidates.append(row.get("url"))
    entry = publishing_by_title.get(_one_line(work.get("title")).casefold())
    if entry:
        identifiers = _object(entry.get("identifiers"))
        github = identifiers.get("github")
        if isinstance(github, str):
            candidates.append(github)
        elif isinstance(github, list):
            candidates.extend(github)
    for candidate in candidates:
        url = normalize_github_repository(candidate)
        if url:
            return url
    return None


def resolve_software_page(
    codebase_url: str | None,
    docs_path: str,
    software_by_paper: dict[str, dict],
    software_by_url: dict[str, dict],
) -> str | None:
    """Return the catalog project page only when a software row matches."""
    rows = []
    if codebase_url:
        rows.append(software_by_url.get(codebase_url.casefold()))
    if docs_path:
        rows.append(software_by_paper.get(docs_path))
    for row in rows:
        if not isinstance(row, dict):
            continue
        url = row.get("url")
        if not isinstance(url, str):
            continue
        page = software_project_path(url)
        if page:
            return page
    return None


def _doi_url(work: dict, metadata: dict) -> str | None:
    doi = _one_line(work.get("doi")) or _one_line(metadata.get("doi"))
    if not doi:
        return None
    if doi.casefold().startswith("https://doi.org/"):
        return doi
    if doi.casefold().startswith("http://doi.org/"):
        return "https://doi.org/" + doi[len("http://doi.org/") :]
    return f"https://doi.org/{doi}"


def _is_pdf_download(url: object) -> bool:
    if not isinstance(url, str):
        return False
    text = url.strip()
    if not text or _PERSONAL_DATA.search(text):
        return False
    try:
        parsed = urlsplit(text)
    except ValueError:
        return False
    if parsed.scheme != "https" or not parsed.netloc or parsed.query or parsed.fragment:
        return False
    return bool(_PDF_SUFFIX_RE.search(parsed.path))


def resolve_pdf(
    repo_root: Path, resources: PaperResources
) -> tuple[str | None, str | None]:
    """Return ``(url, source)`` for the authoritative current PDF edition.

    A reviewed ``remote_primary_pdf`` is the current edition even when older
    local PDFs remain archived beside the paper folder, so it leads the search.
    """
    if resources.remote_primary_pdf is not None:
        return resources.remote_primary_pdf.url, "remote"
    if resources.primary_pdf is not None:
        local = paper_media_url(repo_root, resources.primary_pdf) or (
            resources.absolute_url(resources.primary_pdf)
        )
        if local:
            return local, "local"
    metadata = resources.metadata or {}
    for item in metadata.get("files") or []:
        if not isinstance(item, dict):
            continue
        url = item.get("download_url")
        if _is_pdf_download(url):
            return str(url).strip(), "remote"
    return None, None


def resolve_full_text(docs_path: str, resources: PaperResources) -> str | None:
    text = resources.file("full_text.md") if docs_path else None
    return resources.absolute_url(text) if text is not None else None


def _drop_url(match: re.Match[str]) -> str:
    """Remove a URL but preserve punctuation that closed or followed it."""
    url = match.group(0)
    trailing: list[str] = []
    while url and url[-1] in _URL_TRAILING:
        trailing.append(url[-1])
        url = url[:-1]
    return "".join(reversed(trailing))


def _strip_urls(text: str) -> str:
    return _URL_RE.sub(_drop_url, text)


def _tidy_punctuation(text: str) -> str:
    """Remove extraction artifacts around punctuation without changing words."""
    text = re.sub(r"([.!?])\s*[,;:]+", r"\1 ", text)
    text = re.sub(r"(?<![.!?])\s+([,;:])", r"\1", text)
    text = re.sub(r"\s+([.!?])", r"\1", text)
    return text


def _clean_prose(value: object) -> str:
    """Return inert prose with URLs, timestamps, and link metadata removed."""
    text = abstract_display_text(value)
    if not text:
        return ""
    text = _MARKDOWN_LINK_RE.sub(r"\1", text)
    lines: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or not re.search(r"[A-Za-z]", stripped):
            continue
        if _SESSION_RE.match(stripped):
            continue
        if _LABEL_LINE_RE.match(stripped) and (
            _URL_RE.search(stripped) or len(stripped.split()) <= 12
        ):
            continue
        if _URL_RE.fullmatch(stripped.strip(" .")):
            continue
        cleaned = _strip_urls(stripped)
        cleaned = _HASH_RE.sub(" ", cleaned)
        cleaned = _SESSION_RE.sub(" ", cleaned)
        cleaned = _TIME_RE.sub(" ", cleaned)
        cleaned = _tidy_punctuation(cleaned)
        cleaned = re.sub(r"\(\s*\)", " ", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" \t,;:-—–")
        if not cleaned or len(re.findall(r"[A-Za-z]{2,}", cleaned)) < 2:
            continue
        lines.append(cleaned)
    return _tidy_punctuation(re.sub(r"\s+", " ", " ".join(lines)).strip())


def _clean_title(value: object) -> str:
    """Return a title with URLs and extraction markers removed."""
    text = abstract_display_text(value)
    if not text:
        return ""
    text = _MARKDOWN_LINK_RE.sub(r"\1", text)
    text = _strip_urls(text)
    text = _HASH_RE.sub(" ", text)
    text = re.sub(r"\.{2,}", "…", text)
    text = _tidy_punctuation(text)
    return re.sub(r"\s+", " ", text).strip(" \t,;:-—–")


def _is_abbreviation_boundary(before: str) -> bool:
    text = before.rstrip()
    if _ABBREVIATION_RE.search(text):
        return True
    return bool(re.search(r"(?<![A-Za-z])[A-Z]$", text))


def _is_sentence_boundary(text: str, match: re.Match[str]) -> bool:
    punctuation = match.group(1)
    if "…" in punctuation:
        return False
    if set(punctuation) == {"."} and len(punctuation) > 1:
        return False
    if set(punctuation) <= {"?", "!"}:
        return True
    before = text[: match.start()].rstrip()
    return bool(before) and not _is_abbreviation_boundary(before)


def _raw_sentences(text: str) -> list[str]:
    segments: list[str] = []
    start = 0
    for match in _SENTENCE_BOUNDARY_RE.finditer(text):
        if not _is_sentence_boundary(text, match):
            continue
        segment = text[start : match.end()].strip()
        if segment:
            segments.append(segment)
        start = match.end()
    return segments


def _sanitize_sentence(segment: str) -> str:
    """Keep one complete sentence and remove non-terminal punctuation noise."""
    segment = re.sub(r"\s+", " ", segment).strip()
    if not segment:
        return ""
    segment = re.sub(r"\.{2,}", "…", segment)
    if segment.endswith("…"):
        return ""
    terminal = re.search(r"([.!?])([\"'”’)\]]*)$", segment)
    if terminal is None:
        return ""
    body = segment[: terminal.start()]
    tail = segment[terminal.start() :]
    body = _strip_urls(body)
    body = _HASH_RE.sub(" ", body)
    body = re.sub(r"[.!?](?=\s)", "", body)
    body = re.sub(r"…\s*$", "", body)
    body = _tidy_punctuation(body)
    body = re.sub(r"\(\s*\)", " ", body)
    body = re.sub(r"\s+", " ", body).strip(" \t,;:-—–")
    if len(re.findall(r"[A-Za-z]{2,}", body)) < 3:
        return ""
    if "http" in (body + tail).lower() or "www." in (body + tail).lower():
        return ""
    return body + tail


def _complete_sentences(value: object) -> list[str]:
    """Return only complete, clean sentences from recorded prose."""
    text = _clean_prose(value)
    if not text:
        return []
    return [
        cleaned
        for segment in _raw_sentences(text)
        if (cleaned := _sanitize_sentence(segment))
    ]


def _split_sentences(text: str, limit: int) -> list[str]:
    """Return at most *limit* complete sentences from already-composed prose."""
    sentences = _complete_sentences(text)
    if sentences:
        return sentences[:limit]
    fallback = " ".join(str(text or "").split()).strip()
    return [fallback] if fallback else []


def _junk_heavy(value: object) -> bool:
    """Whether recorded prose is dominated by URLs, sessions, or timestamps."""
    raw = abstract_display_text(value)
    if not raw:
        return False
    urls = _URL_RE.findall(raw)
    url_chars = sum(len(url) for url in urls)
    timecodes = len(_TIME_RE.findall(raw))
    sessions = len(_SESSION_RE.findall(raw))
    return (
        url_chars / max(1, len(raw)) > 0.18
        or timecodes >= 2
        or (sessions >= 1 and len(urls) >= 2)
    )


def _is_transcript_like(
    title: str, work_type: str, domain_name: str, *texts: object
) -> bool:
    if work_type in {"Presentation", "Series", "Course"}:
        return True
    if domain_name == "Media & Teaching":
        return True
    haystack = " ".join([title, *(text for text in texts if isinstance(text, str))])
    return bool(
        re.search(
            r"(?i)\b(?:transcript|livestream|session\s+\d|youtube|symposium|stream)\b",
            haystack,
        )
    )


def _neutral_sentence(title: str, work_type: str, domain_name: str) -> str:
    """Build an accurate title/type/domain sentence that always ends in a period."""
    title_text = _clean_title(title) or "This work"
    type_label = work_type.strip()
    domain = domain_name.strip()
    where = f" in the {domain} domain" if domain else ""
    if type_label:
        sentence = f"{title_text} is a {type_label}{where}."
    else:
        sentence = f"{title_text} is cataloged{where}."
    cleaned = _sanitize_sentence(sentence)
    if cleaned:
        return cleaned
    return f"This work is cataloged{where}."


def _word_boundary_excerpt(value: object, limit: int = 400) -> str:
    """Return a word-boundary excerpt with one ellipsis, never a partial word."""
    text = _clean_prose(value)
    if not text:
        return ""
    text = _TRAILING_METADATA_RE.sub("", text)
    text = _tidy_punctuation(text)
    text = re.sub(r"\(\s*\)", " ", text)
    text = re.sub(r"\s+", " ", text).strip(" \t,;:-—–")
    text = re.sub(r"[.!?](?=\s)", "", text)
    text = re.sub(r"…+", "…", text).strip(" \t,;:-—–")
    if not text:
        return ""
    if len(text) > limit:
        cut = text[:limit].rstrip()
        if " " in cut:
            cut = cut[: cut.rfind(" ")].rstrip()
        else:
            first_word = re.match(r"\S+", text)
            cut = first_word.group(0) if first_word else ""
        text = cut
    text = text.rstrip(" .!?;:—-")
    return f"{text}…" if text else ""


def _normalize_terminal_quotes(summary: str) -> str:
    """Move a final period outside closing quote marks for a strict ending."""
    match = re.match(r"^(.*)([.!?])([\"'”’]+)$", summary, re.DOTALL)
    if match:
        return f"{match.group(1)}{match.group(3)}{match.group(2)}"
    return summary


def build_summary(
    title: str,
    domain_name: str,
    enrichment: dict,
    metadata: dict,
    *,
    work_type: str = "",
    work: dict | None = None,
) -> str:
    """Compose a 1-4 sentence summary from recorded prose, never new claims.

    A short per-folder description wins when it is already complete prose; a
    truncated abstract never contributes its incomplete tail.  URL/timestamp
    dumps are removed, and transcript-like works lead with an accurate neutral
    sentence instead of a session listing.
    """
    work = work or {}
    description = metadata.get("description")
    abstract = enrichment.get("abstract")
    description_sentences = _complete_sentences(description)
    abstract_sentences = _complete_sentences(abstract)
    work_sentences = _complete_sentences(work.get("description"))
    metadata_sentences = _complete_sentences(metadata.get("abstract"))

    chosen: list[str] = []
    if 1 <= len(description_sentences) <= 3 and not _junk_heavy(description):
        chosen = description_sentences
    elif abstract_sentences:
        chosen = abstract_sentences
    elif work_sentences:
        chosen = work_sentences
    elif metadata_sentences:
        chosen = metadata_sentences

    transcript_like = _is_transcript_like(
        title, work_type, domain_name, abstract, description
    )
    if transcript_like and (
        _junk_heavy(description) or _junk_heavy(abstract) or not chosen
    ):
        neutral = _neutral_sentence(title, work_type, domain_name)
        pool = (
            abstract_sentences
            or description_sentences
            or work_sentences
            or metadata_sentences
        )
        if pool:
            chosen = [neutral, *pool[:1]]
        else:
            excerpt = _word_boundary_excerpt(
                abstract or description or work.get("description") or ""
            )
            chosen = [excerpt, neutral] if excerpt else [neutral]

    if not chosen:
        neutral = _neutral_sentence(title, work_type, domain_name)
        excerpt = _word_boundary_excerpt(
            description or abstract or work.get("description") or ""
        )
        chosen = [excerpt, neutral] if excerpt else [neutral]

    selected: list[str] = []
    for sentence in chosen:
        if len(" ".join([*selected, sentence])) > 1200:
            break
        selected.append(sentence)
        if len(selected) == 4:
            break
    if not selected:
        selected = [_neutral_sentence(title, work_type, domain_name)]

    summary = _normalize_terminal_quotes(" ".join(selected))
    if len(summary) > 1200:
        summary = _word_boundary_excerpt(summary, 1199)
    if summary.endswith("…"):
        # A hard-capped excerpt already carries its single truncation marker.
        return summary
    if not re.search(r"[.!?]$", summary):
        summary = summary.rstrip() + "."
    return summary


def _first_finding(enrichment: dict, metadata: dict) -> str:
    for key in ("findings", "key_findings"):
        source = enrichment if key == "findings" else metadata
        found = _string_list(source.get(key))
        if found:
            return found[0]
    return ""


def build_implications(enrichment: dict, metadata: dict) -> str:
    """Quote up to two complete recorded finding sentences, else neutral prose."""
    finding = _first_finding(enrichment, metadata)
    sentences = _complete_sentences(finding)[:2] if finding else []
    if sentences:
        text = "Implication: " + " ".join(sentences)
    else:
        text = "The paper's stated implications are documented in the linked work."
    text = _normalize_terminal_quotes(" ".join(text.split()))
    if not re.search(r"[.!?]$", text):
        text = text.rstrip() + "."
    return text


def _hashtag(text: object) -> str:
    words = re.findall(r"[A-Za-z0-9]+", text if isinstance(text, str) else "")
    if not words:
        return ""
    tag = "".join(word[0].upper() + word[1:] for word in words)
    return f"#{tag}" if re.search(r"[A-Za-z]", tag) else ""


def build_hashtags(domain_name: str, keywords: list[str]) -> list[str]:
    """Return 1-4 CamelCase-safe hashtags from the recorded domain/keywords."""
    tags: list[str] = []
    seen: set[str] = set()
    for value in [domain_name, *keywords]:
        tag = _hashtag(value)
        if not tag or tag.casefold() in seen:
            continue
        seen.add(tag.casefold())
        tags.append(tag)
        if len(tags) == 4:
            break
    return tags or ["#Research"]


def _join_blocks(*blocks: str) -> str:
    return "\n\n".join(block for block in blocks if block)


def _truncate(text: str, limit: int) -> str:
    """Trim to a positive budget on a word boundary without fabricating prose."""
    if limit <= 0:
        return ""
    if len(text) <= limit:
        return text
    candidate = text[: limit - 1].rstrip()
    if " " in candidate:
        candidate = candidate[: candidate.rfind(" ")].rstrip()
    if not candidate:
        candidate = text[: limit - 1]
    return candidate + "…"


def _post_sentences(title: str, summary: str) -> list[str]:
    """Omit a repeated catalog title from the draft, retaining the stored summary."""
    lead = _clean_title(title).casefold().rstrip(".")
    return [
        sentence for sentence in _split_sentences(summary, 4)
        if sentence.casefold().rstrip(".") != lead
        and not sentence.endswith("…")
    ]


def compose_post(
    title: str,
    summary: str,
    implications: str,
    page_url: str,
    codebase_url: str | None,
    limit: int = POST_LIMIT,
) -> str:
    """Compose title, summary, implication, and links within *limit* chars."""
    tail = _join_blocks(
        f"Paper: {page_url}",
        f"Code: {codebase_url}" if codebase_url else "",
    )
    sentences = _post_sentences(title, summary)
    summary = " ".join(sentences)
    for count in range(len(sentences), 0, -1):
        text = _join_blocks(title, " ".join(sentences[:count]), implications, tail)
        if len(text) <= limit:
            return text
    base = _join_blocks(title, implications, tail)
    if len(base) <= limit:
        headroom = limit - len(base) - 2
        if headroom > 0:
            candidate = _join_blocks(
                title, _truncate(summary, headroom), implications, tail
            )
            if len(candidate) <= limit:
                return candidate
        return base
    headroom = limit - len(_join_blocks(title, tail)) - 2
    if headroom > 0:
        candidate = _join_blocks(title, _truncate(implications, headroom), tail)
        if len(candidate) <= limit:
            return candidate
    headroom = limit - len(tail) - 2
    if headroom > 0:
        candidate = _join_blocks(_truncate(title, headroom), tail)
        if len(candidate) <= limit:
            return candidate
    return _truncate(tail, limit)


def compose_short_post(
    title: str,
    summary: str,
    page_url: str,
    codebase_url: str | None,
    limit: int = SHORT_POST_LIMIT,
) -> str:
    """Compose title, one summary sentence, and the work page within *limit*.

    The codebase link is appended only when the complete post still fits.
    """
    sentences = _post_sentences(title, summary)
    sentence = sentences[0] if sentences else ""
    head = _join_blocks(title, sentence)
    short_title = title.partition(": ")[0] if ": " in title else ""
    tail = page_url
    tails = [_join_blocks(page_url, codebase_url)] if codebase_url else []
    tails.append(tail)
    # Prefer a complete title or opening sentence to a clipped abstract.
    for lead in (head, title, sentence, short_title):
        if not lead:
            continue
        for candidate_tail in tails:
            candidate = _join_blocks(lead, candidate_tail)
            if len(candidate) <= limit:
                return candidate
    budget = limit - len(tail) - 2
    if budget > 0:
        candidate = _join_blocks(_truncate(head, budget), tail)
        if len(candidate) <= limit:
            return candidate
    return _truncate(tail, limit)


def compose_medium_post(
    title: str,
    summary: str,
    page_url: str,
    codebase_url: str | None,
    limit: int = MASTODON_LIMIT,
) -> str:
    """Compose up to two summary sentences with links within *limit* chars."""
    tail = _join_blocks(
        f"Paper: {page_url}",
        f"Code: {codebase_url}" if codebase_url else "",
    )
    sentences = _post_sentences(title, summary)[:2]
    for count in range(len(sentences), 0, -1):
        text = _join_blocks(title, " ".join(sentences[:count]), tail)
        if len(text) <= limit:
            return text
    return compose_short_post(title, summary, page_url, codebase_url, limit)


def _repo_relative_path(value: object) -> str | None:
    """Validate a declared repo-relative POSIX media path.

    Media manifests are generated beside their images, so the declaration is
    authoritative here; this only rejects absolute, escaping, or ambiguous
    paths that could not be published as same-origin relative links.
    """
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text.startswith("/") or "\\" in text or _PERSONAL_DATA.search(text):
        return None
    parts = PurePosixPath(text).parts
    if not parts or any(part in {"", ".", ".."} for part in parts):
        return None
    return "/".join(parts)


def _page_from_source(source: object) -> int | None:
    if not isinstance(source, str):
        return None
    match = re.search(
        r"(?:^|[/_#?&])page[_-]?(\d+)(?:[_./?&=#-]|$)", source, re.IGNORECASE
    )
    if not match:
        return None
    page = int(match.group(1))
    return page if page > 0 else None


def _manifest_media(payload: dict, title: str) -> tuple[dict | None, list[dict]]:
    cover: dict | None = None
    highlights: list[dict] = []
    for image in payload.get("images") or []:
        if not isinstance(image, dict):
            continue
        kind = image.get("kind")
        if kind not in {"cover", "highlight"}:
            continue
        path = _repo_relative_path(image.get("path"))
        if path is None:
            continue
        source_page = image.get("source_page")
        page = source_page if type(source_page) is int and source_page > 0 else None
        alt = _one_line(image.get("alt"))
        caption = _one_line(image.get("caption"))
        if kind == "cover":
            if cover is not None:
                continue
            cover = {
                "path": path,
                "alt": alt or f"Cover page of {title}",
                "caption": caption or "Cover page",
            }
            continue
        if len(highlights) >= _HIGHLIGHT_LIMIT:
            continue
        highlights.append(
            {
                "path": path,
                "alt": alt
                or (
                    f"Figure from {title}, page {page}"
                    if page
                    else f"Figure from {title}"
                ),
                "caption": caption or (f"Page {page}" if page else "Highlight figure"),
                "source_page": page,
            }
        )
    return cover, highlights


def _fallback_media(
    work: dict,
    catalogs: Catalogs,
) -> tuple[dict | None, list[dict]]:
    title = _one_line(work.get("title"))
    key = _work_key(work.get("citation_key"))
    docs_key = _docs_key(work.get("docs_path"))
    cover_entry = _object(catalogs.covers.get(key))
    cover = None
    cover_path = _repo_relative_path(cover_entry.get("path"))
    if cover_path:
        cover_page = _page_from_source(cover_entry.get("source_ref"))
        cover = {
            "path": cover_path,
            "alt": (
                f"{title} — page {cover_page}" if cover_page else f"{title} — cover"
            ),
            "caption": "Cover page",
        }
    highlights: list[dict] = []
    entry = _object(catalogs.figures.get(docs_key))
    for thumb in entry.get("thumbs") or []:
        if len(highlights) >= _HIGHLIGHT_LIMIT:
            break
        if not isinstance(thumb, dict):
            continue
        path = _repo_relative_path(thumb.get("path"))
        if path is None:
            continue
        page = _page_from_source(thumb.get("source"))
        index = len(highlights) + 1
        highlights.append(
            {
                "path": path,
                "alt": (
                    f"{title} — page {page}" if page else f"{title} — figure {index}"
                ),
                "caption": f"Page {page}" if page else f"Figure {index}",
                "source_page": page,
            }
        )
    return cover, highlights


def resolve_media(
    repo_root: Path, work: dict, catalogs: Catalogs
) -> tuple[dict | None, list[dict], list[str], dict[str, str]]:
    """Prefer the folder's PaperMedia.v1 manifest, else generated manifests.

    A registered version of the same work may reuse the primary record's
    images. Unrelated works in a shared folder need independent provenance.
    """
    title = _one_line(work.get("title"))
    docs_path = _clean_docs_path(work.get("docs_path"))
    manifest = (
        _object(_read_json(repo_root / docs_path / MEDIA_MANIFEST, {}))
        if docs_path
        else {}
    )
    manifest_key = manifest.get("citation_key")
    usable_manifest = manifest.get("schema_version") == PAPER_MEDIA_SCHEMA_VERSION and (
        not isinstance(manifest_key, str)
        or not manifest_key
        or manifest_key == work.get("citation_key")
        or manifest_key == canonical_work_key(str(work.get("citation_key", "")))
    )
    if usable_manifest:
        cover, highlights = _manifest_media(manifest, title)
    else:
        cover, highlights = _fallback_media(work, catalogs)

    attachments: list[str] = []
    for item in ([cover] if cover else []) + highlights:
        path = item["path"]
        if path not in attachments:
            attachments.append(path)
    alt_text: dict[str, str] = {}
    if cover:
        alt_text[cover["path"]] = cover["alt"]
    for item in highlights:
        alt_text[item["path"]] = item["alt"]
    return cover, highlights, attachments, alt_text


def _method_name(value: object) -> str:
    if isinstance(value, str):
        return _one_line(value)
    if isinstance(value, dict):
        for key in ("name", "title", "description"):
            text = _one_line(value.get(key))
            if text:
                return text
    return ""


def compose_structured(work: dict, enrichment: dict, metadata: dict) -> dict:
    domain_name = _one_line(work.get("domain_name")) or _one_line(
        metadata.get("domain")
    )
    work_type = _one_line(work.get("type")) or _one_line(metadata.get("type"))
    keywords = _string_list(enrichment.get("keywords")) or _string_list(
        metadata.get("keywords")
    )
    findings = _string_list(enrichment.get("findings")) or _string_list(
        metadata.get("key_findings")
    )
    methods_source = enrichment.get("methods")
    if not isinstance(methods_source, list) or not methods_source:
        methods_source = metadata.get("methods")
    methods = [text for item in methods_source or [] if (text := _method_name(item))]
    related = _string_list(metadata.get("related_software"))
    return {
        "domain_name": domain_name or None,
        "type": work_type or None,
        "keywords": keywords,
        "findings": findings,
        "methods": methods,
        "related_software": related,
    }


def compose_bundle_body(
    repo_root: Path, work: dict, resources: PaperResources, catalogs: Catalogs
) -> dict:
    """Compose the complete PaperBundle body (without ``generated_at``)."""
    metadata = resources.metadata or {}
    key = str(work.get("citation_key", ""))
    title = _one_line(work.get("title")) or _one_line(metadata.get("title"))
    domain_name = _one_line(work.get("domain_name")) or _one_line(
        metadata.get("domain")
    )
    work_type = _one_line(work.get("type")) or _one_line(metadata.get("type"))
    docs_path = _clean_docs_path(work.get("docs_path"))
    enrichment = _object(catalogs.enrichment.get(key))
    keywords = _string_list(enrichment.get("keywords")) or _string_list(
        metadata.get("keywords")
    )
    doi = _one_line(work.get("doi")) or _one_line(metadata.get("doi"))
    codebase = resolve_codebase_url(
        work,
        metadata,
        catalogs.software_by_paper,
        catalogs.publishing_by_title,
    )
    pdf, pdf_source = resolve_pdf(repo_root, resources)
    work_page = f"{WORK_PAGE_BASE}{key}.html"
    paper_folder = f"{GITHUB_TREE}{docs_path}" if docs_path else None
    cover, highlights, attachments, alt_text = resolve_media(repo_root, work, catalogs)
    summary = build_summary(
        title,
        domain_name,
        enrichment,
        metadata,
        work_type=work_type,
        work=work,
    )
    implications = build_implications(enrichment, metadata)
    # The stored summary may include a generated catalog sentence after an
    # incomplete excerpt. Do not present that boilerplate as an author's claim.
    draft_summary = summary.replace(_neutral_sentence(title, work_type, domain_name), "").strip()
    finding = implications if implications.startswith("Implication: ") else ""
    post = compose_post(title, draft_summary, finding, work_page, codebase)
    short_post = compose_short_post(title, draft_summary, work_page, codebase)
    mastodon = compose_medium_post(title, draft_summary, work_page, codebase)
    x_post = compose_short_post(title, draft_summary, work_page, codebase, X_LIMIT)
    linkedin = compose_post(
        title, draft_summary, finding, work_page, codebase, LINKEDIN_LIMIT
    )
    tags = build_hashtags(domain_name, keywords)

    def tagged(text: str, limit: int) -> str:
        line = " ".join(tag for tag in tags if tag not in text)
        candidate = _join_blocks(text, line)
        return candidate if len(candidate) <= limit else text

    short_post = tagged(short_post, BLUESKY_LIMIT)
    x_post = tagged(x_post, X_LIMIT)
    return {
        "schema_version": SCHEMA_VERSION,
        "work": {
            "num": work.get("num"),
            "citation_key": key,
            "title": title,
            "authors": _string_list(work.get("authors")),
            "year": work.get("year"),
            "type": work_type,
            "domain_name": domain_name,
            "venue": _one_line(work.get("venue")) or None,
            "doi": doi or None,
            "doi_url": _doi_url(work, metadata),
        },
        "links": {
            "work_page": work_page,
            "paper_folder": paper_folder,
            "pdf": pdf,
            "pdf_source": pdf_source,
            "full_text": resolve_full_text(docs_path, resources),
            "codebase": codebase,
            "software_page": resolve_software_page(
                codebase,
                docs_path,
                catalogs.software_by_paper,
                catalogs.software_by_url,
            ),
        },
        "media": {
            "cover": cover,
            "highlights": highlights,
            "attachments": attachments,
        },
        "social": {
            "summary": summary,
            "implications": implications,
            "post": post,
            "short_post": short_post,
            "hashtags": tags,
            "alt_text": alt_text,
            "platforms": {
                "bluesky": short_post,
                "mastodon": tagged(mastodon, MASTODON_LIMIT),
                "linkedin": tagged(linkedin, LINKEDIN_LIMIT),
                "x": x_post,
            },
            "intents": {
                "bluesky": "https://bsky.app/intent/compose?text="
                + quote(short_post, safe=""),
                "linkedin": "https://www.linkedin.com/sharing/share-offsite/?url="
                + quote(work_page, safe=""),
                "x": "https://twitter.com/intent/tweet?text="
                + quote(x_post, safe=""),
            },
        },
        "structured": compose_structured(work, enrichment, metadata),
    }


def _json_text(payload: dict) -> str:
    return (
        json.dumps(
            payload, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False
        )
        + "\n"
    )


def _document(repo_root: Path, target: Path, body: dict, *, fallback: str) -> dict:
    payload = dict(body)
    if "generated_at" not in payload:
        payload["generated_at"] = (
            stable_generated_output_timestamp(repo_root, target, body) or fallback
        )
    return payload


def _aggregate_bundle_document(
    repo_root: Path, key: str, body: dict, *, fallback: str
) -> dict:
    """Reuse a no-folder bundle timestamp from the aggregate's stored entry."""
    target = repo_root / AGGREGATE_PAGE
    content = read_generated_output_text(repo_root, target)
    try:
        aggregate = _object(json.loads(content)) if content is not None else {}
    except json.JSONDecodeError:
        aggregate = {}
    existing = _object(_object(aggregate.get("bundles")).get(key))
    timestamp = existing.get("generated_at")
    reusable = (
        isinstance(timestamp, str)
        and timestamp
        and {name: value for name, value in existing.items() if name != "generated_at"}
        == body
    )
    payload = dict(body)
    payload["generated_at"] = timestamp if reusable else fallback
    return payload


def _md_cell(value: object) -> str:
    text = _one_line(value)
    if not text:
        return "—"
    return text.replace("\\", "\\\\").replace("|", "\\|")


def _md_link(label: str, url: str | None) -> str:
    if not url:
        return "—"
    safe_label = (
        label.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("[", "\\[")
        .replace("]", "\\]")
    )
    return f"[{safe_label}]({url})"


def render_social_markdown(bundle: dict) -> str:
    """Render the canonical per-folder human view of one bundle."""
    work = bundle["work"]
    links = bundle["links"]
    media = bundle["media"]
    social = bundle["social"]
    structured = bundle["structured"]
    title = work.get("title") or work.get("citation_key") or "Untitled work"
    lines = [
        "<!-- generated by code/orchestrators/build_paper_bundles.py; do not edit by hand -->",
        "",
        f"# {title}",
        "",
        "| Paper | PDF | Code | DOI |",
        "| --- | --- | --- | --- |",
        "| "
        + " | ".join(
            [
                _md_link("Work page", links.get("work_page")),
                _md_link("PDF", links.get("pdf")),
                _md_link("Code", links.get("codebase")),
                _md_link("DOI", work.get("doi_url")),
            ]
        )
        + " |",
        "",
        "## Post",
        "",
        "```text",
        social.get("post") or "",
        "```",
        "",
        "## Platform drafts",
        "",
    ]
    for platform, label in (("bluesky", "Bluesky"), ("mastodon", "Mastodon"), ("linkedin", "LinkedIn"), ("x", "X")):
        text = social["platforms"][platform]
        lines.extend([f"### {label} · {len(text)} characters", "", "~~~text", text, "~~~", ""])
    lines.extend(["## Suggested hashtags", "", " ".join(social["hashtags"]), "", "## Alt text", ""])
    alt_text = social.get("alt_text") or {}
    if alt_text:
        lines.extend(f"- `{path}` — {alt}" for path, alt in sorted(alt_text.items()))
    else:
        lines.append("- (no media recorded)")
    lines.extend(["", "## Images", ""])
    images: list[tuple[str, str]] = []
    if media.get("cover"):
        cover = media["cover"]
        images.append((cover["path"], cover.get("caption") or "Cover page"))
    images.extend(
        (item["path"], item.get("caption") or "Highlight figure")
        for item in media.get("highlights") or []
    )
    if images:
        for path, caption in images:
            url = "https://github.com/docxology/docxology/blob/main/" + quote(path)
            lines.append(f"- {_md_link(caption, url)} — {Path(path).name}")
    else:
        lines.append("- (no images recorded)")
    lines.extend(
        [
            "",
            "## Structured",
            "",
            "| Field | Value |",
            "| --- | --- |",
            f"| Domain | {_md_cell(structured.get('domain_name'))} |",
            f"| Type | {_md_cell(structured.get('type'))} |",
            f"| Keywords | {_md_cell('; '.join(structured.get('keywords') or []))} |",
            f"| Findings | {_md_cell('; '.join(structured.get('findings') or []))} |",
            f"| Methods | {_md_cell('; '.join(structured.get('methods') or []))} |",
            "| Related software | "
            + _md_cell("; ".join(structured.get("related_software") or []))
            + " |",
            "",
        ]
    )
    return "\n".join(lines)


def render_social_index(bundles: dict[str, dict], paths: dict[str, tuple[Path, Path, Path]]) -> str:
    """Render the site-wide index of every work's bundle."""
    lines = [
        "<!-- generated by code/orchestrators/build_paper_bundles.py; do not edit by hand -->",
        "",
        "# Social bundles",
        "",
        "Open a bundle for the publication link, prepared text and supporting files. "
        f"The [2026 archive]({WORK_PAGE_BASE}years/2026.html) includes video starts for the recorded works.",
        "",
        "| Work | Year | Domain | Paper | Code | Bundle |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    ordered = sorted(
        bundles.values(),
        key=lambda bundle: (
            _work_number(bundle["work"]),
            str(bundle["work"].get("citation_key") or ""),
        ),
    )
    for bundle in ordered:
        work = bundle["work"]
        links = bundle["links"]
        files = paths.get(work["citation_key"])
        if files:
            document, guide, _ = files
            bundle_link = (
                _md_link("Posts", f"../{guide.as_posix()}") + " · "
                + _md_link("JSON", f"../{document.as_posix()}")
            )
        else:
            bundle_link = "aggregate-only"
        paper_url = links.get("pdf") or links.get("paper_folder")
        paper_label = "PDF" if links.get("pdf") else "Folder"
        lines.append(
            "| "
            + " | ".join(
                [
                    _md_link(
                        f"#{work['num']} {work['title']}" if files and files[0].name != BUNDLE_NAME
                        else str(work.get("title") or work.get("citation_key") or "Untitled"),
                        links.get("work_page"),
                    ),
                    str(work.get("year") or "—"),
                    _md_cell(work.get("domain_name")),
                    _md_link(paper_label, paper_url),
                    _md_link("Code", links.get("codebase")),
                    bundle_link,
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def _select_works(
    works: list[dict], folders: tuple[str, ...], work_keys: tuple[str, ...]
) -> list[dict]:
    wanted_folders = {
        normalize_folder_filter(value) for value in folders if value.strip()
    }
    wanted_keys = {value.strip() for value in work_keys if value.strip()}
    known_keys = {str(work.get("citation_key", "")) for work in works}
    unknown_keys = sorted(wanted_keys - known_keys)
    if unknown_keys:
        raise ValueError("Unknown citation key(s): " + ", ".join(unknown_keys))
    known_folders = {
        _clean_docs_path(work.get("docs_path"))
        for work in works
        if _clean_docs_path(work.get("docs_path"))
    }
    unknown_folders = sorted(wanted_folders - known_folders)
    if unknown_folders:
        raise ValueError("Unknown paper folder(s): " + ", ".join(unknown_folders))
    selected: list[dict] = []
    for work in works:
        key = str(work.get("citation_key", ""))
        folder = _clean_docs_path(work.get("docs_path"))
        if wanted_keys and key not in wanted_keys:
            continue
        if wanted_folders and folder not in wanted_folders:
            continue
        selected.append(work)
    return selected


def compose_outputs(
    repo_root: Path = REPO_ROOT,
    *,
    folders: tuple[str, ...] = (),
    works: tuple[str, ...] = (),
) -> BundleOutputs:
    """Render every selected bundle without writing anything."""
    root = Path(repo_root).resolve()
    catalog_works = load_works(root)
    catalogs = load_catalogs(root)
    selected = _select_works(catalog_works, folders, works)
    targeted = bool(folders or works)
    paths = bundle_paths(catalog_works)
    visible = source_paths(root)
    resource_cache: dict[str, PaperResources] = {}
    files: dict[Path, str] = {}
    bundles: dict[str, dict] = {}
    run_timestamp = generated_timestamp()

    for work in selected:
        key = _work_key(work.get("citation_key"))
        if not key:
            raise ValueError("Work is missing a safe citation_key")
        docs_path = _clean_docs_path(work.get("docs_path"))
        if docs_path:
            if docs_path not in resource_cache:
                resource_cache[docs_path] = PaperResources.load(
                    root, docs_path, visible
                )
            resources = resource_cache[docs_path]
        else:
            resources = PaperResources(root)
        body = compose_bundle_body(root, work, resources, catalogs)
        if docs_path:
            bundle, guide, post = paths[key]
            target = root / bundle
            document = _document(root, target, body, fallback=run_timestamp)
            files[target] = _json_text(document)
            files[root / guide] = render_social_markdown(document)
            files[root / post] = str(document["social"]["post"]) + "\n"
        else:
            document = _aggregate_bundle_document(
                root, key, body, fallback=run_timestamp
            )
        bundles[key] = document

    if not targeted:
        aggregate_target = root / AGGREGATE_PAGE
        aggregate = _document(
            root,
            aggregate_target,
            {
                "schema_version": AGGREGATE_SCHEMA_VERSION,
                "count": len(bundles),
                "bundles": bundles,
            },
            fallback=run_timestamp,
        )
        files[aggregate_target] = _json_text(aggregate)
        files[root / SOCIAL_INDEX] = render_social_index(bundles, paths)

    for path in files:
        safe_generated_output_path(root, path)
    return BundleOutputs(
        files=files, bundle_count=len(bundles), work_count=len(selected)
    )


def drift_paths(repo_root: Path, outputs: BundleOutputs) -> list[str]:
    """Compare rendered bytes with disk without writing."""
    root = Path(repo_root).resolve()
    observed = read_output_texts(outputs.files, repo_root=root)
    return [
        path.relative_to(root).as_posix()
        for path in output_drift(outputs.files, observed)
    ]


def apply_bundles(
    repo_root: Path = REPO_ROOT,
    *,
    folders: tuple[str, ...] = (),
    works: tuple[str, ...] = (),
) -> tuple[int, BundleOutputs]:
    """Write only changed outputs and return the update count."""
    root = Path(repo_root).resolve()
    outputs = compose_outputs(root, folders=folders, works=works)
    observed = read_output_texts(outputs.files, repo_root=root)
    written = 0
    for path, content in outputs.files.items():
        if observed.get(path) == content:
            continue
        write_generated_output_text(root, path, content)
        written += 1
    return written, outputs


def check_bundles(
    repo_root: Path = REPO_ROOT,
    *,
    folders: tuple[str, ...] = (),
    works: tuple[str, ...] = (),
) -> list[str]:
    """Return every rendered output whose on-disk bytes differ or are absent."""
    return drift_paths(
        repo_root, compose_outputs(repo_root, folders=folders, works=works)
    )
