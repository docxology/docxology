# Research exploration tools

The site provides [reading lists](../../collections.html),
[research trails](../../trails.html), a [research map](../../research-map.html),
and a [probability laboratory](../../lab.html). These static features require
no account, third-party script or remote computation.

## Sources and generation

`build_research_tools.py` owns the four pages and
`data/collection-catalog.json`, `data/research-map.json`, and
`data/research-trails.json`. Its write/check commands are registered in
`code/src/generation_plan.py`, after works/video exports and before security
normalization and discovery. Follow [development.md](development.md) and
[settle.md](settle.md) for regeneration and landing.

The collection catalog reuses exact BibTeX entries and the bibliography's RIS
and CSL renderers, including reviewed editor roles. Selected CSL exports also
use the same work-bound authority for literal organization and grouped credits
as the complete bibliography. Invalid reviewed authority fails generation before
writing the catalog. Selected exports preserve reading order; the browser does
not infer missing citation metadata.

Curate trails in `data/research-trails-source.json`. Work keys, video routes and
software URLs must resolve in their authoritative catalogs; unknown resources
fail generation. Learning goals and first-pass time estimates are editorial
navigation aids, not research findings or measured completion times.

`research_connections.py` ranks exact recorded method/keyword phrases,
distinguishing contributors with their recorded roles and explicit software associations. Contributors appearing
on more than half of the catalog do not distinguish recommendations. Domain-only
fallbacks are labelled; known canonical aliases and equal DOIs cannot recommend
one another. Metadata overlap is not a citation or scientific equivalence.

The map records work/domain, byline and explicit associated-software edges with
provenance. Reviewed author types distinguish people, organizations and
unspecified contributor labels for each work. A label does not acquire a type
from an unrelated work. Names are grouped only within their recorded type;
homonyms may still be grouped and variants remain separate. This grouping does
not establish an individual identity. The diagram displays at most twelve
neighbors, while the paginated list and JSON preserve the complete graph.

Existing exact node IDs take precedence when restoring a saved map link. A
missing legacy person ID can resolve to a single organization or contributor
label with the same normalized name. Two possible successors produce an
explicit ambiguity and require a selection; neither is chosen by input order.
Back/Forward restores that unresolved state or the selected node. A shared
version query on the map script and its JSON request distinguishes the updated
schema from the prior cached routes during ordinary online visits.

## Visitor state

Publication URL parameters are `q`, `type`, `domain`, `year`, `venue`, `doi=1`,
`docs=1`, `sort` and `dir=desc`. Typing replaces the current history entry;
discrete changes add entries. Back/Forward restore the controls. Invalid values
are reported and normalized. The `year` filter uses the first-publication year.
The date sort keys are `publication_date` and `latest_update_date`. Existing
`sort=year` links still resolve. Collecting includes the complete matching set,
including works beyond the visible fifty-row batch.

Reading lists use `localStorage` key `docxology.reading-lists.v1`: version 1,
an active list ID, and ordered named lists. Limits are twenty lists, five hundred
unique keys per list, and 1 MB per backup. Storage failures preserve a session
draft with a visible warning. Retrieved but unparseable stored text has a separate recovery
download; ordinary backups still export the usable draft. Cross-tab changes stop
writes instead of overwriting another tab. List deletion provides undo.

Shared fragments contain `v=1`, `title` and comma-separated `works` keys. They
open previews and never write saved lists until **Save shared list** is selected.
Imports also preview a new list. Unavailable keys remain visible and block
citation export instead of silently disappearing. Shared links expose their
public keys and title to recipients; edits do not synchronize. Browser storage
can be cleared or evicted, so backups remain useful.

## Teaching models

The binary model implements Bayes' rule for two exhaustive hypotheses with
fixed likelihoods and conditionally independent observations. Log weights avoid
underflow. Impossible evidence fails without changing the accepted history;
one hundred observations bound a run. Prior 0.20 and likelihoods 0.80/0.20 give
posterior 0.50 after E and 0.20 after a subsequent not-E.

The urn draws proportional to current counts, replaces the token and adds the
chosen nonnegative reinforcement. Mulberry32 fixes the seeded 32-bit sequence,
including seed zero. CSV exports include initial conditions, seed and every
step. This is a teaching process, not a calibrated account of cognition, ant
colonies, physiology or pheromone dynamics. The page links model definitions
separately from related research and its evidence boundaries.

## Verification

`test_research_tools.py` checks closed-form numerical oracles, impossible inputs,
seed vectors, count conservation, citation identity/roles, relationship negative
controls, trail identities and generated-output safety.
`test_research_tools_browser.py` checks URLs/history, saved order and downloads,
preview/import boundaries, storage/network failures, graph completeness, CSV,
no-JavaScript content, narrow/enlarged-text layouts, keyboard access and axe.
`test_research_credit_consumers.py` checks literal credits in selected CSL and
work-specific graph types. `test_research_credit_consumers_browser.py` exercises
legacy map links and ambiguous recovery in Chromium. Generation-cache regressions separately require changes
to author records and source-evidence sidecars to invalidate their consumers.

```bash
uv run python3 -m pytest code/tests/test_research_tools.py code/tests/test_research_tools_browser.py -q
uv run python3 code/orchestrators/build_research_tools.py --check
```

Use the complete-suite prerequisites in [development.md](development.md).
Automated browser checks and screenshots are separate from human visual review.
The four exploration pages also run in the Lighthouse suite at performance 85,
accessibility 95 and SEO 95 floors. Established lane floors remain unchanged.
The asset audit bounds each exploration script and its stylesheet at 50 KB.

Technical post-deployment acceptance requires the research-desk pages, their
three datasets, the collection/map/model scripts, the publications runtime and
the shared research stylesheet. Each required manifest entry must exist and its
hosted bytes must match. These targeted checks supplement browser behavior
tests; they do not attest every file in the Pages artifact or grant human review.
