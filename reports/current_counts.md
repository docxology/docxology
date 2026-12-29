# Current Counts Report

Generated: `2026-12-29T20:23:47+00:00`

This generated report is the repo-local plaintext target for volatile totals. Hand-authored docs should link here, to the canonical source tables, or to generated JSON rather than repeating these values.

Regenerate:

```bash
uv run python3 code/orchestrators/build_current_counts.py
```

Check without writing:

```bash
uv run python3 code/orchestrators/build_current_counts.py --check
```

## Canonical Sources

- bibliography: `pages/BIBLIOGRAPHY.md`
- paper_folders: `papers/README.md`
- software_catalog: `pages/SOFTWARE.md`
- works_export: `data/works.json`
- software_export: `data/software.json`
- github_inventory: `data/github-repositories.json`
- public_source_snapshot: `reports/public_source_snapshot_2026-12-28.json`
- paired_publications: `reports/paired_publications_2026-12-28.json`
- paired_publication_decisions: `data/paired-publication-decisions.json`

## Counts

- Bibliography works: `307`
- Paper-folder docs: `306`
- Full-text extractions: `293`
- Papers with image galleries: `194`
- Total extracted images: `9406`
- Bibliography docs links: `307`

### Types

- Books: `8`
- Courses: `4`
- Papers: `280`
- Playbooks: `2`
- Presentations: `8`
- Reports: `3`
- Series: `2`

### Domains

- Entomology: `27`
- Active Inference: `66`
- Cognitive Security: `37`
- Art & Synergetics: `17`
- Computational: `124`
- AII Ecosystem: `7`
- Presentations & Media: `15`
- Genetics & Biomedical: `13`
- Other: `1`

### Software

- docxology_owned: `199`
- active_inference_institute: `100`
- curated_total: `299`

### Generated Exports

- data_works_json: `307`
- data_software_json: `299`
- data_publications_ld_main_entity: `307`
- data_software_ld_main_entity: `299`

### GitHub Inventory

- total: `324`
- docxology: `220`
- ActiveInferenceInstitute: `104`
- curated: `299`
- uncataloged: `25`
- forks: `20`
- archived: `9`
- public: `324`
- private: `0`
- recently_updated: `324`
- primary_total: `304`
- primary_docxology: `202`
- primary_ActiveInferenceInstitute: `102`
- fork_docxology: `18`
- fork_ActiveInferenceInstitute: `2`

### Public Source Snapshot

- GitHub user docxology: `220`
- GitHub user ActiveInferenceInstitute: `104`
- ORCID work groups: `20`
- PubMed exact author records: `8`
- Europe PMC exact author records: `10`
- Crossref ORCID DOI records: `15`
- Zenodo exact-name creator records: `190`
- Zenodo ORCID-linked records: `280`

### Paired Publications

- github_releases: `624`
- zenodo_records: `285`
- pairs: `766`
- strong_pairs: `146`
- software_cataloged: `1`
- already_reviewed: `765`
- needs_review: `0`
- create_new: `0`
- update_existing: `0`

### Paired Publication Decisions

- decision: `mixed`
- groups: `803`
- raw_candidates: `1648`
- note: `Manual review decisions accept represented GitHub release + Zenodo record relations; software-only records remain software/version metadata unless a bibliography folder is explicitly curated. R20-R24 record CEREBRUM, SIA, and On-Policy Distillation supersession/version-history decisions so newer versions do not create duplicate bibliography rows. R26-R27 record CogSecSkills and Codomyrmex version-history decisions under already-cited DOIs. R71 records the untagged Codomyrmex v1.3.0 release as already represented, and R72 records Active Fedference v1.0.4 as a version-specific artifact under its existing concept DOI without a duplicate bibliography row. R73 records the re-fingerprinted untagged Codomyrmex v1.3.0 release from the 2026-09-04 report as superseded under R71 precedent, and R74 records GNN v3.2.0 as a version-specific release of its represented work. R75-R76 record the rotating Codomyrmex draft URLs as superseded under R71/R73 precedent, and R77-R78 record the ActiveInferAnts and CEREBRUM releases as version-specific artifacts under the represented Cognitive Integrity Framework DOI after the principal classified cognitive_integrity as curated. R79 records the Cognitive Diagrams v2.5.0 release (2026-09-10 scan) as version-history-only under the already-cited concept DOI 10.5281/zenodo.19695259. R80 records the six GitHub release pairs (v0.3.0-v1) under the canonical curated EvoJump concept 10.5281/zenodo.22664675 as software-catalog (SOFTWARE.md already lists EvoJump; the citable paper remains bibliography row #12, concept 10.5281/zenodo.17229924), and R81 records the GitHub-Zenodo automated integration archive concept 10.5281/zenodo.22664645 (docxology/EvoJump-v0.5.2.zip, zip-only) as a superseded duplicate deposit. R82-R83 (2026-09-17 scan) record the fep_lean v1.2.0 and GeneralizedNotationNotation v3.4.0 releases as version-history-only under their already-cited citation DOIs (10.5281/zenodo.19699233 row #113 and 10.5281/zenodo.7803313 row #168), both pairs lacking github_release_mentions_doi cross-link evidence, so neither creates a duplicate bibliography row. The 2026-10-23 completion records 11 rejected cross-project archive matches, three acknowledged/superseded version-history relations, and three accepted current/existing work relations. Every outcome retains its individual actor, timestamp and rationale. The 2026-11-05 intake individually reviews 49 new candidates: six accepted source/current-work relations, 36 superseded version/context relations and seven rejected cross-work matches; new PDF editions use explicit verified Zenodo downloads. Five additional exact current work/release candidates were independently acknowledged as already represented without a new source update or apply operation. R90 records the Active Computeference (Software) record 10.5281/zenodo.25071354 as version-specific artifact metadata under the already-declared artifact DOI without a duplicate bibliography row.`

## Validation

- `uv run python3 code/orchestrators/validate_repo.py`
- `PYTHONDONTWRITEBYTECODE=1 uv run python3 -m pytest -q`
