#!/usr/bin/env python3
"""Build the stable machine-readable route manifest for public agents."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT = REPO_ROOT / "data" / "agent-index.json"
COUNTS = REPO_ROOT / "data" / "current-counts.json"
from docxology_tools.report_paths import latest_source_report  # noqa: E402

DATASET_PATHS = {
    "blake_index": "data/blake-index.json",
    "works": "data/works.json",
    "work_identifiers": "data/work-identifiers.json",
    "software": "data/software.json",
    "repositories": "data/github-repositories.json",
    "artworks_index": "data/artworks-index.json",
    "artworks": "data/artworks.json",
    "videos": "data/videos.json",
    "videos_index": "data/videos-index.json",
    "search": "search-index.json",
    "claims": "data/claims.json",
    "scholar_verification_receipt": "data/scholar-verification-receipt.json",
    "coverage_exceptions": "data/coverage-exceptions.json",
    "repository_classification": "data/repository-classification.json",
    "people": "data/people.json",
    "organizations": "data/organizations.json",
    "resume": "data/resume.json",
    "work_enrichment": "data/work-enrichment.json",
    "collection_catalog": "data/collection-catalog.json",
    "research_map": "data/research-map.json",
    "research_trails": "data/research-trails.json",
    "scholar_readiness": "data/scholar-readiness.json",
    "catalog": "data/catalog.json",
    "reconciliation": "data/reconciliation.json",
    "reproducibility": "data/reproducibility.json",
    "generated_manifest": "data/generated-manifest.json",
}


def sha256(path: Path) -> str | None:
    if not path.is_file():
        return None
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(relative: str, default: dict | list | None = None):
    path = REPO_ROOT / relative
    if not path.is_file():
        return {} if default is None else default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {} if default is None else default


def latest_report(pattern: str, _fallback: str) -> str:
    try:
        path = latest_source_report(pattern)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"build_agent_index: no tracked report matches {pattern!r}; refusing a stale fallback link"
        ) from None
    return "/" + str(path.relative_to(REPO_ROOT))


SCHEMAS = {
    "CollectionCatalog": {
        "description": "Version 1 envelope with a works array of citation records for local reading lists.",
        "required": ["key", "title", "authors", "year", "url", "bib", "ris", "csl"],
        "fields": {
            "key": "Permanent citation key",
            "bib": "Authoritative bibliography entry",
            "ris": "RIS with reviewed contributor role",
            "csl": "CSL JSON citation object",
        },
    },
    "ResearchMap": {
        "description": "Version 1 envelope with nodes and edges; exact normalized byline names are not disambiguated identities.",
        "required": ["schema_version", "nodes", "edges"],
        "fields": {
            "nodes": "id, kind, label, url; kinds work, person, domain or software",
            "edges": "source, target, relation and provenance; no inferred citation or causal edges",
        },
    },
    "ResearchTrails": {
        "description": "Version 1 envelope with curated trails and source-validated work/video/software/demo steps.",
        "required": ["schema_version", "trails"],
        "fields": {
            "trails": "id, title, summary, prerequisites, steps",
            "minutes": "Editorial first-pass estimate, not a measured completion time",
        },
    },
    "BlakeIndex": {
        "type": "object",
        "description": "A topical projection of Work identities with whole-word search coverage, reviewed passage relations, DOI roles and edition caveats. Does not attest full reading or citation-source validation.",
        "required": [
            "schema_version",
            "sources",
            "counts",
            "works",
            "exclusions",
            "needs_review",
        ],
        "fields": {
            "schema_version": "BlakeIndex.v1",
            "works": "array of existing citation_key identities; title_match and core_subject are independent of relation; includes citation_doi, version_doi, record_url, API version, primary_metadata_matched, edition_note, full_text_path, full_text_sha256 and matching_lines (1-based)",
            "exclusions": "reviewed other-person matches and explicit no-match candidates",
            "needs_review": "unclassified citation keys; a nonempty list fails --check",
            "citation_sources_independently_checked": "false; registry metadata checks do not verify sources cited within a work",
        },
    },
    "WorkIdentifierRegistry": {
        "type": "object",
        "description": "Reviewed permanent work IDs and citation keys; active rows and retired reservations are never renumbered or recomputed from metadata.",
        "required": ["schema_version", "identifiers"],
        "fields": {
            "schema_version": "WorkIdentifierRegistry.v1",
            "identifiers": "object keyed by positive numeric catalog ID; each record has citation_key and status (active or retired); retired records require reason",
        },
    },
    "Work": {
        "type": "object",
        "description": "One curated bibliography row; citation_key is the permanent public URL identifier.",
        "required": [
            "num",
            "citation_key",
            "year",
            "domain",
            "domain_name",
            "type",
            "title",
            "url",
            "doi",
            "docs_path",
        ],
        "fields": {
            "num": "integer; immutable catalog identity, with retired gaps preserved",
            "citation_key": "string; stable URL and BibTeX key",
            "year": "integer",
            "publication_date": "string or null; initial publication date with recorded ISO precision",
            "latest_update_date": "string or null; latest dated published edition after the initial publication",
            "domain": "string; domain emoji code",
            "domain_name": "string; human-readable domain",
            "type": "string; Paper, Book, Course, Presentation, Playbook, Series, or Report",
            "title": "string",
            "authors": 'array of strings; ordered contributor names in "Last, First" form; contributor_role specifies editors',
            "contributor_role": "optional string; editor for a document-verified edited volume, author by default",
            "venue": "string",
            "url": "string; canonical external identifier or landing page",
            "doi": "string or empty",
            "docs_path": "string or empty; paper-folder path",
            "has_paper_folder": "boolean",
            "has_full_text": "boolean",
            "has_images": "boolean",
            "has_skill_md": "boolean; a per-paper agent SKILL.md exists in the folder",
            "has_agents_md": "boolean; a per-paper AGENTS.md exists in the folder",
            "has_readme": "boolean; a per-paper README.md exists in the folder",
            "full_text_url": "string or empty; site-relative URL of the paper's full_text.md",
        },
    },
    "SoftwareRepository": {
        "type": "object",
        "description": "One curated software catalog row from pages/SOFTWARE.md.",
        "required": [
            "name",
            "url",
            "owner",
            "catalog_section",
            "description",
            "language",
            "paper_path",
            "zenodo_url",
        ],
        "fields": {
            "name": "string",
            "url": "string; GitHub repository URL",
            "owner": "docxology or ActiveInferenceInstitute",
            "catalog_section": "curated source-table section",
            "description": "string",
            "language": "string or empty",
            "stars": "integer or null; API snapshot value",
            "updated_or_year": "string; API snapshot month/year or source year",
            "homepage": "optional string; curated public site or demo",
            "install_url": "optional string; curated package installation destination",
            "release_tag": "optional string; exact tag of the curated GitHub software release",
            "release_url": "optional string; permalink to the curated GitHub software release",
            "paper_path": "string or empty",
            "zenodo_url": "string or empty",
        },
    },
    "ArtworkIndex": {
        "type": "object",
        "description": "Compact artwork grid/search projection; full resolution and media details live in VisualArtwork.",
        "required": ["id", "title", "tags", "date", "views", "thumb"],
        "fields": {
            "id": "string; stable Flickr artwork identifier",
            "title": "string",
            "tags": "array of strings",
            "date": "string or empty",
            "views": "string or numeric display count",
            "thumb": "HTTPS thumbnail URL",
            "page": "string; generator-owned artworks/<id>-<slug>.html path for tile links",
        },
    },
    "VideoIndex": {
        "type": "object",
        "description": "Compact video timeline projection; complete topic, relationship, and transcript metadata lives in VideoObject.",
        "required": [
            "schema_version",
            "generated_at",
            "source",
            "count",
            "counts",
            "channels",
            "fields",
            "detail_source",
            "videos",
        ],
        "fields": {
            "schema_version": "VideoIndex.v1",
            "generated_at": "ISO-8601 generation timestamp",
            "source": "data/videos.json",
            "count": "integer",
            "counts": "channel totals and transcript count",
            "channels": "channel freshness metadata",
            "fields": "ordered compact video fields",
            "detail_source": "complete VideoObject export",
            "videos": "array of compact timeline records",
        },
    },
    "Repository": {
        "type": "object",
        "description": "One public repository in the complete GitHub inventory, including forks.",
        "required": [
            "name",
            "full_name",
            "owner",
            "html_url",
            "fork",
            "archived",
            "private",
            "curated",
            "recently_updated",
        ],
        "fields": {
            "full_name": "string; owner/name",
            "html_url": "string",
            "owner": "docxology or ActiveInferenceInstitute",
            "fork": "boolean",
            "archived": "boolean",
            "private": "boolean",
            "curated": "boolean; present in the curated software catalog",
            "recently_updated": "boolean; current inventory freshness flag",
            "created_at": "ISO-8601 timestamp",
            "updated_at": "ISO-8601 timestamp",
            "pushed_at": "ISO-8601 timestamp or null",
        },
    },
    "ClaimWithEvidence": {
        "type": "object",
        "description": "One claim ledger entry with dated verification and explicit caveat handling.",
        "required": [
            "id",
            "claim",
            "status",
            "sources",
            "checked_at",
            "confidence",
            "verification_method",
            "caveat",
        ],
        "fields": {
            "id": "stable claim identifier",
            "claim": "string",
            "status": "curated-local, public-api, dated-snapshot, public-profile, or related evidence status",
            "sources": "array of URLs or repository-relative paths",
            "checked_at": "ISO date or timestamp",
            "confidence": "high, medium, or low",
            "verification_method": "string",
            "maintenance_owner": "role responsible for refresh",
            "caveat": "string; do not silently omit uncertainty",
        },
    },
    "ScholarVerificationReceipt": {
        "type": "object",
        "description": "A direct-authenticated verification assertion bound by SHA-256 to the canonical dated Scholar snapshot.",
        "required": [
            "schema_version",
            "receipt_type",
            "profile_id",
            "direct",
            "authenticated",
            "verified_at",
            "snapshot_path",
            "snapshot_sha256",
            "snapshot_as_of",
            "metrics",
            "source",
            "method",
        ],
        "fields": {
            "receipt_type": "google_scholar_direct_authenticated",
            "profile_id": "string; canonical Google Scholar profile identifier",
            "direct": "boolean; must be true",
            "authenticated": "boolean; must be true",
            "verified_at": "timezone-qualified ISO-8601 timestamp of the recorded direct observation",
            "snapshot_path": "data/scholar-snapshot.json",
            "snapshot_sha256": "SHA-256 of the exact canonical snapshot bytes",
            "snapshot_as_of": "dated snapshot value",
            "metrics": "object with non-negative citations, h_index, and i10_index",
            "source": "provenance note for the recorded observation",
            "method": "direct-authenticated verification method; not an implied new fetch",
        },
    },
    "SearchResult": {
        "type": "object",
        "description": "One lexical search-index item spanning pages, works, software, repositories, people, organizations, and claims.",
        "required": ["id", "type", "title", "url", "summary", "tags", "content"],
        "fields": {
            "id": "stable type-prefixed identifier",
            "type": "page, work, software, repository, person, organization, claim, or report",
            "title": "string",
            "url": "root-relative public URL",
            "summary": "short human-readable description",
            "tags": "array of strings",
            "content": "normalized search text",
        },
    },
    "GeneratedReport": {
        "type": "object",
        "description": "A dated generated QA, freshness, reconciliation, or deployment report.",
        "required": ["generated_at"],
        "fields": {
            "generated_at": "ISO-8601 generation timestamp",
            "checked_at": "ISO date or timestamp when an external source was checked, when applicable",
            "overall_ok": "boolean for reports that aggregate checks",
            "results": "array of check-specific objects for QA/deployment reports",
            "facts": "object of normalized source facts for public-source snapshots",
        },
    },
    "CoverageException": {
        "type": "object",
        "description": "One explicit bibliography coverage gap with a legitimacy/review status.",
        "required": ["citation_key", "title", "type", "reasons", "review_status"],
        "fields": {
            "citation_key": "string; permanent work identifier",
            "title": "string",
            "type": "string",
            "reasons": "array; no_paper_folder, no_full_text, no_doi, no_canonical_url, or non_paper_record",
            "review_status": "legitimate_gap or needs_review",
        },
    },
    "RepositoryClassification": {
        "type": "object",
        "description": "Review queue row for a public repository outside the curated software catalog, including description-quality triage.",
        "required": [
            "full_name",
            "name",
            "owner",
            "html_url",
            "fork",
            "archived",
            "private",
            "description",
            "description_quality",
            "catalog_role",
            "exclusion_reason",
            "review_status",
        ],
        "fields": {
            "full_name": "string; owner/name",
            "name": "string; repository name",
            "owner": "string",
            "html_url": "https URL",
            "fork": "boolean",
            "archived": "boolean",
            "private": "boolean; inventory privacy state",
            "description": "string; current GitHub description or empty",
            "description_quality": "missing, short, or substantive; triage signal only",
            "language": "string or empty",
            "topics": "array of GitHub topics",
            "recently_updated": "boolean; current inventory freshness flag",
            "relevance": "unknown until manual review",
            "catalog_role": "not_curated, or acknowledged_not_curated for deliberate exclusions",
            "exclusion_reason": "fork_not_curated, primary_repo_requires_manual_review, or acknowledged_not_cataloged",
            "review_status": "defer, acknowledged, accept, reject, or supersede",
            "acknowledged_reason": "present when review_status is acknowledged; one of profile_repo, profile_infrastructure, test_repo, website, rename_duplicate, private_mirror, empty_repo, fork_not_curated (see data/repository-exclusions.json)",
            "reviewed_by": "present when review_status is acknowledged; principal for an individual decision about this repository, standing_policy for a fork retired by an already-recorded principal decision",
            "reviewed_at": "present when review_status is acknowledged; ISO calendar date the decision was recorded",
            "policy_source": "present only when reviewed_by is standing_policy; names the principal decision that was applied. Its absence on a standing_policy row is a validation error, never a defaulted 'reviewed'",
        },
    },
    "PagesArtifactManifest": {
        "type": "object",
        "description": "Bounded GitHub Pages projection file list, byte budget, omitted-image and superseded-report policy, and GitHub fallback templates.",
        "required": [
            "schema_version",
            "source_commit_at_generation",
            "github_fallback",
            "budget",
            "included_files",
            "omitted_paper_images",
            "omitted_superseded_reports",
        ],
        "fields": {
            "source_commit_at_generation": "Git commit used when the artifact was measured",
            "github_fallback": "tree/raw URL templates",
            "budget": "hard limit, safety ceiling, warning, file count, and byte totals",
            "included_files": "array of included path/size/hash records",
            "omitted_paper_images": "count and fallback-preserving policy summary",
            "omitted_superseded_reports": "count and fallback-preserving policy summary for dated reports superseded by a newer receipt of their family; reports cited from published surfaces are never omitted",
        },
    },
    "ReleaseIntegrity": {
        "type": "object",
        "description": "Source-to-release integrity envelope connecting hashes, generators, Pages, deployment, and live verification.",
        "required": [
            "schema_version",
            "source_sha256",
            "generator",
            "pages_artifact",
            "deployment",
            "privacy",
        ],
        "fields": {
            "source_sha256": "map of source/generated input paths to SHA-256",
            "generator": "ordered pipeline and generator hashes",
            "pages_artifact": "bounded artifact manifest summary",
            "deployment": "workflow/deployment and live verification metadata, including current source commit and explicit deployment_pending reasons",
            "privacy": "CV public-integrity result and policy",
        },
    },
    "VisualArtwork": {
        "type": "object",
        "description": "One complete gallery artwork record (pen-and-ink or blockchain art); the full counterpart to the compact ArtworkIndex projection. Aligns with schema.org VisualArtwork.",
        "schema_org": "https://schema.org/VisualArtwork",
        "required": [
            "id",
            "title",
            "tags",
            "date",
            "views",
            "media",
            "thumb",
            "flickr_url",
            "sizes",
        ],
        "fields": {
            "id": "string; stable Flickr artwork identifier",
            "title": "string",
            "desc": "string; artwork description or empty",
            "tags": "array of strings",
            "date": "string or empty",
            "views": "string or numeric display count",
            "media": "string; medium/format label",
            "thumb": "HTTPS thumbnail URL",
            "sizes": "object; resolution label to HTTPS image URL map",
            "license": "string; Flickr license code ('0' = all rights reserved)",
            "license_name": "string; human-readable license name",
            "license_url": "string; canonical license URL when Creative Commons",
            "date_upload": "string; UTC upload timestamp YYYY-MM-DD HH:MM:SS (sitemap lastmod source)",
        },
    },
    "VideoObject": {
        "type": "object",
        "description": "One complete video record; the full counterpart to the compact VideoIndex projection. Aligns with schema.org VideoObject.",
        "schema_org": "https://schema.org/VideoObject",
        "required": [
            "id",
            "title",
            "channel",
            "upload_date",
            "youtube_url",
            "embed_url",
            "page_url",
        ],
        "fields": {
            "id": "string; YouTube video identifier",
            "title": "string",
            "channel": "string; channel slug",
            "channel_name": "string",
            "channel_url": "HTTPS channel URL",
            "upload_date": "ISO-8601 date",
            "year": "integer",
            "duration": "duration in seconds or ISO-8601",
            "duration_text": "human-readable duration",
            "view_count": "integer or display string",
            "youtube_url": "HTTPS watch URL",
            "embed_url": "HTTPS embeddable player URL",
            "thumbnail_url": "HTTPS thumbnail URL",
            "page_url": "HTTPS canonical on-site video page",
            "transcript_available": "boolean",
            "transcript_path": "string or empty; repository-relative transcript",
            "topics": "array of strings",
            "related_pages": "array; on-site related page URLs",
            "related_works": "array; related work citation_keys",
        },
    },
    "Person": {
        "type": "object",
        "description": "One collaborator or identity record. Aligns with schema.org Person.",
        "schema_org": "https://schema.org/Person",
        "required": ["name", "role"],
        "fields": {
            "name": "string",
            "role": "string; relationship or contribution role",
            "orcid": "string or empty; ORCID URL",
            "wikidata": "string or empty; Wikidata QID URL",
            "homepage": "string or empty",
            "github": "string or empty; GitHub profile URL",
        },
    },
    "Organization": {
        "type": "object",
        "description": "One institutional affiliation record. Aligns with schema.org Organization.",
        "schema_org": "https://schema.org/Organization",
        "required": ["name", "role"],
        "fields": {
            "name": "string",
            "alternate_names": "array of strings",
            "url": "string; canonical URL",
            "public_landing_page": "string or empty",
            "wikidata": "string or empty; Wikidata QID URL",
            "github": "string or empty; GitHub account URL",
            "github_account_type": "User or Organization",
            "ein": "string or empty; US tax identifier",
            "irs_status": "string or empty",
            "role": "string; affiliation role",
        },
    },
    "ResumeData": {
        "type": "object",
        "description": "Structured CV: profile, contact, metrics, and dated education/experience/awards/service sections with per-variant selection.",
        "required": ["profile", "education", "experience"],
        "fields": {
            "profile": "object; name, title, and summary",
            "contact": "object; email and public links",
            "metrics": "object; citation and output counts",
            "education": "array of degree records",
            "experience": "array of role records",
            "awards": "array",
            "service": "array",
            "works": "array; selected work references",
            "software": "array; selected software references",
            "variants": "object; named CV variant section selections",
        },
    },
    "ScholarReadiness": {
        "type": "object",
        "description": "Offline Scholar prerequisites; never an indexing or inclusion attestation.",
        "required": [
            "schema_version",
            "evidence_kind",
            "works_sha256",
            "network_checked",
            "indexing_verified",
            "summary",
            "works",
        ],
        "fields": {
            "schema_version": "1.0",
            "network_checked": "false",
            "indexing_verified": "false",
            "summary": "local blockers; reviewed prerequisites remain separate from unverified indexing",
            "works": "per-work citation scope, source hashes, literal citation tags, selected PDF size/placement, reviewed content/rights prerequisites, static visible-abstract measurement and unverified indexing",
        },
    },
    "WorkEnrichment": {
        "type": "object",
        "description": "Abstracts and keywords extracted from paper folders, keyed to Work citation identifiers.",
        "required": ["generated_at", "source", "count", "works"],
        "fields": {
            "generated_at": "ISO-8601 timestamp",
            "source": "string; extraction source",
            "count": "integer",
            "works": "array or object; per-work abstract and keyword enrichment",
        },
    },
    "DataCatalog": {
        "type": "object",
        "description": "Schema.org DataCatalog describing every public JSON export as a Dataset with a DataDownload distribution.",
        "schema_org": "https://schema.org/DataCatalog",
        "required": ["@context", "@type", "name", "dataset"],
        "fields": {
            "@type": "DataCatalog",
            "name": "string",
            "url": "string",
            "dataset": "array of schema.org Dataset nodes, each with url, encodingFormat, license, and distribution",
        },
    },
    "ReconciliationReport": {
        "type": "object",
        "description": "Curated local counts compared against public-source indexes (ORCID, PubMed, Crossref, Zenodo, GitHub), with an explicit relationship interpretation per comparison.",
        "required": ["generated_at", "comparisons"],
        "fields": {
            "generated_at": "ISO-8601 timestamp",
            "snapshot": "string; public-source snapshot report path",
            "claims_count": "integer",
            "comparisons": "array; each has name, local_value, public_value, relationship, and interpretation",
        },
    },
    "GeneratedManifest": {
        "type": "object",
        "description": "Source-to-output rebuild map: every generated artifact with the sources it derives from and the command that produces it.",
        "required": ["generated_at", "artifacts"],
        "fields": {
            "generated_at": "ISO-8601 timestamp",
            "artifacts": "array; each has name, outputs, sources, and command",
        },
    },
    "ReproducibilityLedger": {
        "type": "object",
        "description": "Reproducibility ledger: per-work re-execution signals, banding, and scoring derived from full_text and figure evidence.",
        "required": ["generated_at", "schema_ref", "works"],
        "fields": {
            "generated_at": "ISO-8601 timestamp",
            "schema_ref": "string; /data/agent-index.json#schemas/ReproducibilityLedger",
            "sources": "object; input receipts the ledger derives from",
            "measures": "array of strings; measured dimensions",
            "signal_definitions": "object; signal name to definition",
            "band_definitions": "object; band name to threshold range",
            "max_score": "number; maximum achievable reproducibility score",
            "work_count": "integer; number of assessed works",
            "signal_totals": "object; aggregate counts per signal",
            "band_counts": "object; aggregate counts per band",
            "score_histogram": "object; score bucket to work count",
            "mean_score": "number; mean reproducibility score",
            "works": "array; per-work entries with signals, band, and score",
        },
    },
}


def payload() -> dict:
    current = json.loads(COUNTS.read_text(encoding="utf-8"))
    counts = current.get("counts", {})
    artworks = load_json("data/artworks.json")
    artworks_index = load_json("data/artworks-index.json")
    videos = load_json("data/videos.json")
    videos_index = load_json("data/videos-index.json")
    works = load_json("data/works.json")
    work_identifiers = load_json("data/work-identifiers.json")
    software = load_json("data/software.json")
    repositories = load_json("data/github-repositories.json")
    claims = load_json("data/claims.json")
    scholar_receipt = load_json("data/scholar-verification-receipt.json")
    search = load_json("search-index.json")
    coverage = load_json("data/coverage-exceptions.json")
    classification = load_json("data/repository-classification.json")
    people = load_json("data/people.json")
    organizations = load_json("data/organizations.json")
    work_enrichment = load_json("data/work-enrichment.json")
    scholar_readiness = load_json("data/scholar-readiness.json")
    catalog = load_json("data/catalog.json")
    reconciliation = load_json("data/reconciliation.json")
    reproducibility = load_json("data/reproducibility.json")
    generated_manifest = load_json("data/generated-manifest.json")
    pages_artifact = load_json("data/pages-artifact-manifest.json")
    dataset_hashes = {
        key: sha256(REPO_ROOT / path)
        for key, path in DATASET_PATHS.items()
        if (REPO_ROOT / path).is_file()
    }
    dataset_hashes["current_counts"] = sha256(COUNTS)
    return {
        "schema_version": "1.6",
        "generated_at": current.get("generated_at"),
        "canonical_origin": "https://danielarifriedman.com/",
        "canonical_sources": {
            "bibliography": "/pages/BIBLIOGRAPHY.md",
            "software": "/pages/SOFTWARE.md",
            "claims": "/data/claims.json",
            "scholar_verification_receipt": "/data/scholar-verification-receipt.json",
            "counts": "/data/current-counts.json",
            "verification": "/pages/VERIFICATION_LOG.md",
            "backlog": "/TODO.md",
            "coverage_exceptions": "/data/coverage-exceptions.json",
            "repository_classification": "/data/repository-classification.json",
            "repository_exclusions": "/data/repository-exclusions.json",
            "release_integrity": "/data/release-integrity.json",
        },
        "routes": [
            {"id": "home", "path": "/", "format": "text/html", "kind": "profile"},
            {
                "id": "publications",
                "path": "/publications.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "collections",
                "path": "/collections.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "trails",
                "path": "/trails.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "research-map",
                "path": "/research-map.html",
                "format": "text/html",
                "kind": "collection",
            },
            {"id": "lab", "path": "/lab.html", "format": "text/html", "kind": "page"},
            {
                "id": "works",
                "path": "/works/",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "domains",
                "path": "/domains.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "software",
                "path": "/software.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "repositories",
                "path": "/repositories.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art",
                "path": "/art.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "blake-pathway",
                "path": "/blake-pathway.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "synergetics",
                "path": "/synergetics.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "videos",
                "path": "/videos.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "start-here",
                "path": "/start-here.html",
                "format": "text/html",
                "kind": "profile",
            },
            {
                "id": "media",
                "path": "/media.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "collaborators",
                "path": "/collaborators.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "repositories-forks",
                "path": "/repositories-forks.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "questions",
                "path": "/questions.html",
                "format": "text/html",
                "kind": "research-questions",
            },
            {
                "id": "cite-verify",
                "path": "/cite-verify.html",
                "format": "text/html",
                "kind": "verification",
            },
            {
                "id": "reproducibility",
                "path": "/reproducibility.html",
                "format": "text/html",
                "kind": "reproducibility-ledger",
            },
            {
                "id": "resume-verify",
                "path": "/resume/verify.html",
                "format": "text/html",
                "kind": "verification",
            },
            {
                "id": "pillar-active-inference",
                "path": "/active-inference.html",
                "format": "text/html",
                "kind": "explainer",
            },
            {
                "id": "pillar-cognitive-security",
                "path": "/cognitive-security.html",
                "format": "text/html",
                "kind": "explainer",
            },
            {
                "id": "pillar-computational-entomology",
                "path": "/computational-entomology.html",
                "format": "text/html",
                "kind": "explainer",
            },
            {
                "id": "pillar-insect-cognition",
                "path": "/insect-cognition.html",
                "format": "text/html",
                "kind": "explainer",
            },
            {
                "id": "pillar-neurosymbolic-ai",
                "path": "/neurosymbolic-ai.html",
                "format": "text/html",
                "kind": "explainer",
            },
            {
                "id": "domain-entomology",
                "path": "/domain-entomology.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-active-inference",
                "path": "/domain-active-inference.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-cognitive-security",
                "path": "/domain-cognitive-security.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-aii-ecosystem",
                "path": "/domain-aii-ecosystem.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-art-synergetics",
                "path": "/domain-art-synergetics.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-biomedicine",
                "path": "/domain-biomedicine.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-computational",
                "path": "/domain-computational.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "domain-presentations-media",
                "path": "/domain-presentations-media.html",
                "format": "text/html",
                "kind": "taxonomy",
            },
            {
                "id": "artworks",
                "path": "/artworks/",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art-collection-neuroscience-molecular-biology",
                "path": "/art-collections/neuroscience-molecular-biology.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art-collection-sacred-geometry-kabbalistic-triangles",
                "path": "/art-collections/sacred-geometry-kabbalistic-triangles.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art-collection-active-inference",
                "path": "/art-collections/active-inference.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art-collection-americana-seals",
                "path": "/art-collections/americana-seals.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "art-collection-collective-behavior-ants",
                "path": "/art-collections/collective-behavior-ants.html",
                "format": "text/html",
                "kind": "collection",
            },
            {
                "id": "projections",
                "path": "/projections.html",
                "format": "text/html",
                "kind": "profile",
            },
            {
                "id": "search",
                "path": "/search.html",
                "format": "text/html",
                "kind": "query",
                "query": "?q={terms}",
            },
            {
                "id": "discovery",
                "path": "/discovery.html",
                "format": "text/html",
                "kind": "source-map",
            },
            {
                "id": "catalog",
                "path": "/catalog.html",
                "format": "text/html",
                "kind": "data-catalog",
            },
            {
                "id": "exports",
                "path": "/exports.html",
                "format": "text/html",
                "kind": "export-hub",
            },
            {
                "id": "evidence",
                "path": "/evidence.html",
                "format": "text/html",
                "kind": "evidence-ledger",
            },
            {
                "id": "updates",
                "path": "/updates.html",
                "format": "text/html",
                "kind": "changelog",
            },
            {
                "id": "cv",
                "path": "/resume/resume.html",
                "format": "text/html",
                "kind": "accessible-cv",
            },
            {
                "id": "agent-index",
                "path": "/data/agent-index.json",
                "format": "application/json",
                "kind": "route-manifest",
            },
        ],
        "datasets": {
            "collection_catalog": {
                "path": "/data/collection-catalog.json",
                "count": len(
                    load_json("data/collection-catalog.json").get("works", [])
                ),
                "schema": "CollectionCatalog",
            },
            "research_map": {
                "path": "/data/research-map.json",
                "count": len(load_json("data/research-map.json").get("nodes", [])),
                "schema": "ResearchMap",
            },
            "research_trails": {
                "path": "/data/research-trails.json",
                "count": len(load_json("data/research-trails.json").get("trails", [])),
                "schema": "ResearchTrails",
            },
            "blake_index": {
                "path": "/data/blake-index.json",
                "count": load_json("data/blake-index.json").get("count"),
                "schema": "BlakeIndex",
            },
            "works": {
                "path": "/data/works.json",
                "count": counts.get("bibliography_works"),
                "schema": "Work",
            },
            "work_identifiers": {
                "path": "/data/work-identifiers.json",
                "count": len(work_identifiers.get("identifiers", {})),
                "schema": "WorkIdentifierRegistry",
            },
            "software": {
                "path": "/data/software.json",
                "count": counts.get("software", {}).get("curated_total"),
                "schema": "SoftwareRepository",
            },
            "repositories": {
                "path": "/data/github-repositories.json",
                "count": counts.get("github_inventory", {}).get("total"),
                "schema": "Repository",
            },
            "artworks": {
                "path": "/data/artworks.json",
                "count": artworks.get("count", len(artworks.get("artworks", []))),
                "schema": "VisualArtwork",
            },
            "artworks_index": {
                "path": "/data/artworks-index.json",
                "count": artworks_index.get(
                    "count", len(artworks_index.get("artworks", []))
                ),
                "schema": "ArtworkIndex",
            },
            "videos": {
                "path": "/data/videos.json",
                "count": videos.get("count", len(videos.get("videos", []))),
                "schema": "VideoObject",
            },
            "videos_index": {
                "path": "/data/videos-index.json",
                "count": videos_index.get("count", len(videos_index.get("videos", []))),
                "schema": "VideoIndex",
            },
            "search": {
                "path": "/search-index.json",
                "count": None,
                "schema": "SearchResult",
            },
            "claims": {
                "path": "/data/claims.json",
                "count": None,
                "schema": "ClaimWithEvidence",
            },
            "scholar_verification_receipt": {
                "path": "/data/scholar-verification-receipt.json",
                "count": None,
                "schema": "ScholarVerificationReceipt",
            },
            "coverage_exceptions": {
                "path": "/data/coverage-exceptions.json",
                "count": len(coverage.get("exceptions", [])),
                "schema": "CoverageException",
            },
            "repository_classification": {
                "path": "/data/repository-classification.json",
                "count": len(classification.get("repositories", [])),
                "schema": "RepositoryClassification",
            },
            "pages_artifact": {
                "path": "/data/pages-artifact-manifest.json",
                "count": None,
                "schema": "PagesArtifactManifest",
            },
            "release_integrity": {
                "path": "/data/release-integrity.json",
                "count": None,
                "schema": "ReleaseIntegrity",
            },
            "people": {
                "path": "/data/people.json",
                "count": len(people.get("people", [])),
                "schema": "Person",
            },
            "organizations": {
                "path": "/data/organizations.json",
                "count": len(organizations.get("organizations", [])),
                "schema": "Organization",
            },
            "resume": {
                "path": "/data/resume.json",
                "count": None,
                "schema": "ResumeData",
            },
            "scholar_readiness": {
                "path": "/data/scholar-readiness.json",
                "count": scholar_readiness.get("summary", {}).get("works"),
                "schema": "ScholarReadiness",
            },
            "work_enrichment": {
                "path": "/data/work-enrichment.json",
                "count": work_enrichment.get("count"),
                "schema": "WorkEnrichment",
            },
            "catalog": {
                "path": "/data/catalog.json",
                "count": len(catalog.get("dataset", [])),
                "schema": "DataCatalog",
            },
            "reconciliation": {
                "path": "/data/reconciliation.json",
                "count": len(reconciliation.get("comparisons", [])),
                "schema": "ReconciliationReport",
            },
            "reproducibility": {
                "path": "/data/reproducibility.json",
                "count": reproducibility.get("work_count"),
                "schema": "ReproducibilityLedger",
            },
            "generated_manifest": {
                "path": "/data/generated-manifest.json",
                "count": len(generated_manifest.get("artifacts", [])),
                "schema": "GeneratedManifest",
            },
        },
        "reports": [
            {
                "id": "current-counts",
                "path": "/data/current-counts.json",
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "public-source-snapshot",
                "path": latest_report(
                    "public_source_snapshot_*.json",
                    "reports/public_source_snapshot_2026-05-15.json",
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "public-source-inventory",
                "path": latest_report(
                    "public_source_inventory_*.json",
                    "reports/public_source_inventory_2026-05-15.json",
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "paired-publications",
                "path": latest_report(
                    "paired_publications_*.json",
                    "reports/paired_publications_2026-05-15.json",
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "accessibility",
                "path": latest_report(
                    "accessibility_static_*.json",
                    "reports/accessibility_static_2026-05-15.json",
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "asset-size",
                "path": latest_report(
                    "asset_size_*.json", "reports/asset_size_2026-05-15.json"
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
            {
                "id": "live-site",
                "path": latest_report(
                    "live_site_verification_*.json",
                    "reports/live_site_verification_2026-05-15.json",
                ),
                "format": "application/json",
                "schema": "GeneratedReport",
                "freshness_field": "generated_at",
            },
        ],
        "schemas": SCHEMAS,
        "schema_registry_version": "1.6",
        "schema_examples": {
            "CollectionCatalog": load_json("data/collection-catalog.json").get(
                "works", []
            )[:1],
            "ResearchMap": {
                "schema_version": 1,
                "nodes": load_json("data/research-map.json").get("nodes", [])[:2],
                "edges": [],
                "note": "Truncated shape example; use the dataset for connected graph records.",
            },
            "ResearchTrails": {
                "schema_version": 1,
                "trails": load_json("data/research-trails.json").get("trails", [])[:1],
            },
            "Work": works.get("works", [])[:1],
            "WorkIdentifierRegistry": {
                "schema_version": work_identifiers.get("schema_version"),
                "identifiers": dict(
                    list(work_identifiers.get("identifiers", {}).items())[:1]
                ),
            },
            "SoftwareRepository": software.get("repositories", [])[:1],
            "ArtworkIndex": artworks_index.get("artworks", [])[:1],
            "VideoIndex": {
                **{
                    key: videos_index.get(key)
                    for key in (
                        "schema_version",
                        "generated_at",
                        "source",
                        "count",
                        "counts",
                        "channels",
                        "fields",
                        "detail_source",
                    )
                },
                "videos": videos_index.get("videos", [])[:1],
            },
            "Repository": repositories.get("repositories", [])[:1],
            "ClaimWithEvidence": claims.get("claims", [])[:1],
            "ScholarVerificationReceipt": scholar_receipt,
            "ScholarReadiness": {
                **{
                    key: value
                    for key, value in scholar_readiness.items()
                    if key != "works"
                },
                "works": scholar_readiness.get("works", [])[:1],
            },
            "SearchResult": search.get("items", [])[:1],
            "CoverageException": coverage.get("exceptions", [])[:1],
            "RepositoryClassification": classification.get("repositories", [])[:1],
            "GeneratedReport": current,
            "PagesArtifactManifest": {
                "schema_version": pages_artifact.get("schema_version"),
                "budget": pages_artifact.get("budget"),
                "github_fallback": pages_artifact.get("github_fallback"),
            },
            "ReleaseIntegrity": {
                "schema_version": "1.0",
                "note": "See /data/release-integrity.json for the current envelope.",
            },
            "ReproducibilityLedger": {
                **{
                    key: value
                    for key, value in reproducibility.items()
                    if key != "works"
                },
                "works": reproducibility.get("works", [])[:1],
            },
        },
        "dataset_hashes": dataset_hashes,
        "source_provenance": {
            "generated_by": "code/orchestrators/build_agent_index.py",
            "source_of_truth": [
                "pages/BIBLIOGRAPHY.md",
                "data/work-identifiers.json",
                "pages/SOFTWARE.md",
                "data/current-counts.json",
                "data/scholar-snapshot.json",
                "data/scholar-verification-receipt.json",
            ],
            "hash_policy": "SHA-256 values cover hosted JSON datasets and integrity manifests at generation time.",
        },
        "hosted_availability": {
            "pages_origin": "https://danielarifriedman.com/",
            "github_repository": "https://github.com/docxology/docxology",
            "artifact_manifest": "/data/pages-artifact-manifest.json",
            "paper_image_fallback": "Use the Pages artifact manifest GitHub tree/raw templates for omitted extracted paper images.",
        },
        "verification_status": {
            "status": "pending_post_deploy_attestation",
            "live_report": None,
            "generated_at": None,
            "overall_ok": None,
            "passing": None,
            "checked_urls": None,
            "pages_status": None,
            "attestation_path_template": "reports/deployment-attestations/{deployment_sha}.json",
            "policy": "This source manifest does not promote historical live reports into verification of the current candidate. Verify the deployed SHA through a post-deploy attestation.",
        },
        "counts": counts,
        "freshness": {
            "policy": "Use generated_at and checked_at fields; do not infer freshness from page copy.",
            "volatile_sources": [
                "data/current-counts.json",
                "data/scholar-snapshot.json",
                "data/scholar-verification-receipt.json",
                "data/verification-log.json",
            ],
            "verification": "/cite-verify.html",
        },
        "query_recipes": {
            "site_search": "/search.html?q={urlencoded_terms}",
            "work_by_key": "/works/{citation_key}.html",
            "raw_bibliography": "/pages/BIBLIOGRAPHY.md",
            "claim_by_id": "/data/claims.json#id={claim_id}",
            "scholar_verification_receipt": "/data/scholar-verification-receipt.json",
            "reports": "/data/agent-index.json#reports",
            "coverage_exceptions": "/data/coverage-exceptions.json",
            "repository_classification": "/data/repository-classification.json",
            "release_integrity": "/data/release-integrity.json",
        },
        "notes": [
            "Canonical work URLs use citation_key values and preserve retired numeric gaps.",
            "Paper-folder pages are documentation mirrors; canonical indexable work pages live under /works/.",
            "External facts and metrics are evidence-dated; retain caveats when primary verification is incomplete.",
            "Pages omits extracted paper-image binaries, declared QA screenshot binaries, and superseded unreferenced reports; use the artifact manifest and GitHub fallback templates for archival retrieval.",
            "Coverage exceptions and repository classifications are review queues, not automatic certification or rejection.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if the manifest is stale"
    )
    args = parser.parse_args()
    rendered = json.dumps(payload(), separators=(",", ":"), ensure_ascii=False) + "\n"
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != rendered:
            raise SystemExit(f"stale agent manifest: {OUT.relative_to(REPO_ROOT)}")
        print(f"checked {OUT.relative_to(REPO_ROOT)}")
        return
    OUT.write_text(rendered, encoding="utf-8")
    print(f"wrote {OUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
