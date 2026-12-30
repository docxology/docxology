<!-- docxology:generated-document AGENTS.md; ownership=explicit-manifest -->

# AGENTS.md — A snapshot and pipeline for tissue-specific gene expression meta-analysis in honey bees (Apis mellifera)

**Paper**: A snapshot and pipeline for tissue-specific gene expression meta-analysis in honey bees (Apis mellifera) (2023)
**Domain**: Entomology
**Authors**: Daniel Ari Friedman, Chao Tong, Timothy A. Linksvayer, Matthias Freund, Nicole Weronika Keough, Brian Johnson

---

[Publication page](https://danielarifriedman.com/works/Friedman2023SnapshotPipelineTissueSpecific047.html)

## Agent Roles

### 📖 ARCHIVIST
- Maintains bibliographic metadata and cross-references
- Tracks citation links and DOI consistency for HoneyBeeGeneExpression
- Updates related_papers links when new connections are identified

### 🔬 RESEARCHER
- Extracts methods: Entrez/NCBI SRA query for Apis mellifera Illumina RNA-seq samples, Six-script MetaInformAnt pipeline built on AMALGKIT, Metadata tissue-name harmonization script
- Identifies findings: From 4349 samples and 12,398 loci, AMALGKIT processing retained 731 samples and 177 loci, released as a public July 2023 TSGE snapshot., Curation reduced 133 uniquely named tissues to 54 groups; whole adult body, brain and mushroom body made up 62.3% of samples., Optional metadata fields were largely blank (e.g. 99.1% genotype, 67.5% sex, 77.8% age), limiting their use as surrogate variables in harmonization.
- Maps contributions to Entomology literature

### 🎓 EDUCATOR
- Creates learning pathways for Entomology concepts
- Develops SKILL.md with executable instructions
- Maintains prerequisite knowledge mapping

### 🔗 INTEGRATOR
- Connects A snapshot and pipeline for tissue-specific gene expression meta-analysis in honey bees (Apis mellifera) to related works in the bibliography
- Maps paper-to-software relationships
- Updates cross-domain connections

---

## Extraction Log

| Source | Agent | Action | Status |
|--------|-------|--------|--------|
| Metadata | ARCHIVIST | Cataloged metadata | ✅ |
| Metadata | RESEARCHER | Extracted methods/findings | ✅ |
| Metadata | EDUCATOR | Generated documentation | ✅ |

## Cross-References

### Related Papers
- [2016_AntGenetics](../2016_AntGenetics/)
- [2016_ForagingGene](../2016_ForagingGene/)
- [2017_MutAnts](../2017_MutAnts/)

## Repository Context

- Volatile repository totals are generated: [reports/current_counts.md](../../reports/current_counts.md) · [data/current-counts.json](../../data/current-counts.json)
- Canonical catalog: [pages/BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md)
- Folder rules: [papers/AGENTS.md](../AGENTS.md)
- Posting bundle: [bundle.json](bundle.json) · [SOCIAL.md](SOCIAL.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
