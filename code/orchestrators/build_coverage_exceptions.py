#!/usr/bin/env python3
"""Generate an explicit, machine-readable record of legitimate source gaps."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
from docxology_tools.report_paths import latest_source_report, stable_generated_at  # noqa: E402

WORKS = REPO_ROOT / "data" / "works.json"
OUT = REPO_ROOT / "data" / "coverage-exceptions.json"
REPORT_JSON = (
    REPO_ROOT
    / "reports"
    / f"source_coverage_{datetime.now(timezone.utc).date().isoformat()}.json"
)
REPORT_MD = (
    REPO_ROOT
    / "reports"
    / f"source_coverage_{datetime.now(timezone.utc).date().isoformat()}.md"
)


# Explicit reviewed overrides: citation_key -> reviewed note for legitimate historical gaps.
# The note travels into the emitted exception row so each gap states its own reason.
REVIEWED_LEGITIMATE_GAPS = {
    "Friedman2025TowardsScienceConsciousnessSocial028": (
        "No DOI recorded; archived document and extracted text retained with document-verified authorship."
    ),
    "Friedman2024WritingCurioCardsNFT044": (
        "No DOI recorded; archived book chapter. Citation metadata and source retained."
    ),
    "Friedman2019PhDBehavioralPhysiologicalTranscriptomic093": (
        "No DOI recorded; PhD dissertation. Citation metadata and source retained."
    ),
    "Friedman2016LessonsFromColony155": (
        "No DOI recorded; the public Science digital-issue page is linked from the paper folder. "
        "Publisher copyright prevents local full-text redistribution."
    ),
    "Friedman2016FullSpeedAheadCity156": (
        "Science commentary has no published author byline; DOI retained."
    ),
    "Friedman2021Disinforge157": (
        "No standalone DOI recorded; the Science link is the containing feature, also catalogued as #158. "
        "The folder records the containing-work boundary; the contribution-specific byline remains unverified."
    ),
    "Friedman2021DefiningEvents2020Hindsight158": (
        "Publisher DOI and the UNSW green open-access accepted manuscript are linked from the paper folder. "
        "The accepted version is a partial CC BY-NC-ND 4.0 contribution; no local copy is redistributed."
    ),
    "Friedman2021FacilitatorSCatechismPlaybook081": (
        "Zenodo record 4579414 is linked as the remote primary PDF. The document states CC BY-NC-ND 4.0 "
        "while the record metadata declares CC BY 4.0; no local PDF or extracted text is redistributed."
    ),
    "Friedman2021InnovatorSDigitalPlaybook078": (
        "Public web playbook linked from the paper folder; no local copy or redistributable full text."
    ),
    "Friedman2024WhyPaleolithicRockstarsWere043": (
        "Publisher-licensed comment; full text is not redistributable. Citation metadata retained; acquisition remains deferred."
    ),
    "Friedman2023CommentOrNotComment063": (
        "Publisher-licensed comment; full text is not redistributable. Citation metadata retained; acquisition remains deferred."
    ),
    "Friedman2026DynamicAttentionalAgentsFocused111": (
        "Publisher chapter; full-text rights unavailable. Citation metadata retained."
    ),
    "Friedman2022ActiveBlockferenceCadCADActive159": (
        "Publisher chapter; the DOI and publisher landing page are linked from the paper folder. "
        "No redistributable full text is available."
    ),
    "Friedman2024FromNeuronalPacketsThoughtseeds160": (
        "arXiv preprint retained as link-only per source policy; no redistributable full text."
    ),
    "Friedman2024CommentsSubmittedByBlockScience162": (
        "Version record 13273682 shares #33's concept DOI, PDF bytes, and papers/2024_DigitalTwins/ source. "
        "The work URL canonicalizes to row 33; both bibliography rows are retained intentionally."
    ),
    "Friedman2017OsteopathyVariableVariabilityHealth163": (
        "No DOI or public canonical URL recorded; author-held manuscript not deposited. Coverage gap retained."
    ),
    "Friedman2016CellsMechanobiologyOsteopathy164": (
        "No DOI or public canonical URL recorded; author-held manuscript not deposited. Coverage gap retained."
    ),
    "Friedman2026ObserversWhoReadTheir230": (
        "No DOI recorded; work is distributed as a GitHub release preprint. Full text and paper folder are retained."
    ),
    "Friedman2026OPHFEPSynergeticsExecutable238": (
        "No DOI recorded; work is distributed as a GitHub release report. Full text and paper folder are retained."
    ),
    "Friedman2026FOLIOExactCitationTraceable247": (
        "FOLIO manuscript rights are closed (other-closed); no redistributable full text. Citation metadata retained."
    ),
    "Friedman2026FieldShifterDirectedResearchTransfer252": (
        "FieldShifter manuscript is all-rights-reserved; no redistributable full text. Citation metadata retained."
    ),
    "Friedman2026PersistenceLinkageModel253": (
        "Persistence-linkage deposit is a CC-BY-4.0 software archive without an accompanying manuscript PDF; "
        "no full text to extract."
    ),
}

GENERIC_GAP_NOTE = (
    "Coverage exception is retained explicitly; do not infer that the source is missing or invalid."
)


def build_payload() -> dict:
    works = json.loads(WORKS.read_text(encoding="utf-8")).get("works", [])
    exceptions = []
    for work in works:
        reasons = []
        if not work.get("has_paper_folder"):
            reasons.append("no_paper_folder")
        if not work.get("has_full_text"):
            reasons.append("no_full_text")
        if not work.get("doi"):
            reasons.append("no_doi")
        if not work.get("url"):
            reasons.append("no_canonical_url")
        if work.get("type") != "Paper":
            reasons.append("non_paper_record")
        if reasons:
            key = work.get("citation_key")
            is_legit = ("non_paper_record" in reasons) or (
                key in REVIEWED_LEGITIMATE_GAPS
            )
            exceptions.append(
                {
                    "num": work.get("num"),
                    "citation_key": key,
                    "title": work.get("title"),
                    "type": work.get("type"),
                    "reasons": reasons,
                    "review_status": "legitimate_gap" if is_legit else "needs_review",
                    "notes": REVIEWED_LEGITIMATE_GAPS.get(key, GENERIC_GAP_NOTE),
                }
            )
    summary = {
        reason: sum(reason in row["reasons"] for row in exceptions)
        for reason in (
            "no_paper_folder",
            "no_full_text",
            "no_doi",
            "no_canonical_url",
            "non_paper_record",
        )
    }
    return {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z"),
        "source": "data/works.json",
        "summary": summary,
        "exceptions": exceptions,
    }


def render_report(payload: dict) -> str:
    lines = [
        "# Current Source Coverage",
        "",
        f"Generated: `{payload['generated_at']}`",
        "",
        "This report records legitimate bibliography coverage gaps explicitly. A gap is not evidence that a work is invalid; it identifies what is or is not available in the repository projection.",
        "",
        "## Summary",
        "",
    ]
    lines.extend(f"- {key}: `{value}`" for key, value in payload["summary"].items())
    lines.extend(
        [
            "",
            "## Exceptions",
            "",
            "| Work | Type | Reasons | Review status |",
            "| --- | --- | --- | --- |",
        ]
    )
    for row in payload["exceptions"]:
        lines.append(
            f"| {row['citation_key']} | {row['type']} | {', '.join(row['reasons'])} | {row['review_status']} |"
        )
    lines.append("")
    return "\n".join(lines)


def preserve_timestamp_when_unchanged(payload: dict) -> dict:
    """Avoid report churn when the coverage exception set is unchanged.

    ``stable_generated_at`` returns the on-disk timestamp only when the payload
    body (everything except ``generated_at``) matches the existing file; a
    missing or unreadable file yields None, which keeps the freshly stamped
    payload so a corrupt record cannot suppress a regeneration.
    """
    stable = stable_generated_at(OUT, payload)
    if stable:
        payload["generated_at"] = stable
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if the generated coverage outputs are stale",
    )
    args = parser.parse_args()
    payload = build_payload()
    payload = preserve_timestamp_when_unchanged(payload)
    json_text = json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n"
    markdown = render_report(payload)
    stale = []
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != json_text:
            stale.append(str(OUT.relative_to(REPO_ROOT)))
        # Dated reports are snapshots, not daily leases.  A validation run just
        # after midnight UTC must check the newest existing snapshot rather than
        # requiring a brand-new file for the new calendar day.  This matters on
        # local west-coast checkouts and in CI jobs whose date boundary differs
        # from the author's working day.
        report_json = latest_source_report("source_coverage_*.json", required=False)
        report_md = latest_source_report("source_coverage_*.md", required=False)
        if not report_json or report_json.read_text(encoding="utf-8") != json_text:
            stale.append(str((report_json or REPORT_JSON).relative_to(REPO_ROOT)))
        if not report_md or report_md.read_text(encoding="utf-8") != markdown:
            stale.append(str((report_md or REPORT_MD).relative_to(REPO_ROOT)))
        if stale:
            raise SystemExit("source coverage is stale: " + ", ".join(stale))
        print(f"checked {OUT.relative_to(REPO_ROOT)}")
        return
    OUT.write_text(json_text, encoding="utf-8")
    REPORT_JSON.write_text(json_text, encoding="utf-8")
    REPORT_MD.write_text(markdown, encoding="utf-8")
    print(
        f"wrote {OUT.relative_to(REPO_ROOT)}, {REPORT_JSON.relative_to(REPO_ROOT)}, and {REPORT_MD.relative_to(REPO_ROOT)}"
    )


if __name__ == "__main__":
    main()
