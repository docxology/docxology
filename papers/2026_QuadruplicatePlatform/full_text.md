# Full Text: Evidence-Bounded Civic Intelligence: The Quadruplicate Platform

> Extracted from `quadruplicate-v3.2.0.pdf`

---

## Page 1

Evidence-Bounded Civic Intelligence: The Quadruplicate
Platform
A provenance-preserving platform for municipal code, local sources, safety signals, and grounded
summaries
Crescent City Intelligence Project
Independent research software project
2026-10-01

## Page 2

Contents
1
Abstract
2
2
Introduction
3
2.1
Problem setting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2.2
Research questions and contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2.3
Scope and terminology . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3
Methods
5
3.1
Study design and system boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.2
Evidence model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.3
Municipal-code acquisition and verification
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.4
Alert assessment
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.5
Retrieval, curation, and language-model controls
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.6
Deterministic analytics and idempotency . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.7
Cross-surface delivery
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.8
Evaluation protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4
Results
8
4.1
Snapshot inventory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.2
Native retrieval and disposition diagnostics
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.3
Worked example: unavailable is not calm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.4
Worked example: composite alert state . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.5
LLM summary provenance and reuse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
4.6
Validation and public-surface parity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
4.7
Claim-to-evidence map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5
Discussion
10
5.1
What the system demonstrates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.2
Relation to prior work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.3
Design trade-offs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.4
What would change the conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
6
Limitations, Ethics, and Threats to Validity
12
6.1
Coverage and freshness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.2
Measurement and construct validity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.3
Language-model and automation risks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.4
Privacy, copyright, and responsible use . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.5
Threats to reproducibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
7
Reproducibility and Artifact Specification
13
7.1
Source of truth . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7.2
Template rendering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7.3
Reproduction matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7.4
Reproducibility boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
8
Conclusion
15
9
Appendix: Formal Contracts and Worked Records
16
9.1
Typed source contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
9.2
Evidence-conditioned summary contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
9.3
Worked JSON record . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10 References
17

## Page 3

1
Abstract
Local public information is fragmented across municipal code portals, meeting calendars, news feeds, agency APIs,
and emergency-status services. A search interface can collect these materials without making their epistemic status
clear: an empty feed can be mistaken for a calm condition, a stale record can look current, and a fluent language-
model summary can be mistaken for a source. This paper presents the Crescent City Intelligence Platform, an open
research-software system for Crescent City, California, designed around an explicit evidence boundary.
The platform combines a manifest-driven municipal-code scraper and verifier, canonical source registry, typed source-
health envelopes, thirteen alert monitors (tsunami, earthquake, weather, tides, fishing, air quality, wildfire, marine,
drought, PSPS, smoke forecast, road closures, and school closures), a self-healing monitor system with automatic
retry, persistent event analytics, retrieval-augmented code search, provider-aware language-model curation, and a
shared analytics overview consumed by both the local GUI and a newspaper-themed GitHub Pages snapshot —
The Quadruplicate (CrescentCity[at]tuta.com — “Sea Something. Say Something.”). The implementation represents
source state as a four-valued operational contract—ok, empty, unavailable, or stale—and treats provenance as a first-
class field rather than as display decoration. Run-specific analytics are bound to a SHA-256 fingerprint of substantive
inputs; repeated runs with the same fingerprint, provider, model, and prompt version reuse a successful summary
without issuing another completion.
At the rendered snapshot time of 2026-10-01T21:10:58.007Z, the platform indexed 2,206 municipal-code sections in
245 article pages containing approximately 363,243 words, while the monitored source envelope contained 33 records:
18 ok, 9 empty, 6 unavailable, and 0 stale.
The public analytics artifact was ok, with a composite WARNING
assessment and language-model status unavailable. These observations are a run snapshot, not a claim about the
persistent state of Crescent City or the effectiveness of the system in improving public safety.
The contribution is therefore methodological and operational. The platform makes absence, uncertainty, retrieval
context, model provenance, and generated artifact identity inspectable. It does not establish that an LLM summary
is factually complete, that a source is unbiased, or that the alert thresholds are calibrated for decision-making. Those
questions remain empirical evaluation targets.
2

## Page 4

2
Introduction
2.1
Problem setting
Small municipalities publish information through many institutional channels. The municipal code is authoritative
for a different purpose than a news feed, a meeting agenda, a tide prediction, or an earthquake catalog. These
channels also differ in cadence, access method, retention policy, and failure mode. A single dashboard can make
them easier to discover, but it can also erase the distinctions that matter most: authority, time, coverage, and
availability. The resulting problem is not simply information retrieval. It is the design of a civic information system
whose outputs remain interpretable when inputs are partial, changing, or unavailable.
The design follows the FAIR principle that data and the workflows that produce it should be findable, accessible,
interoperable, and reusable [Wilkinson et al., 2016]. It also follows the provenance view formalized by PROV-O,
which represents entities, activities, and agents involved in producing a result rather than treating the result as
context-free [Lebo et al., 2013]. In a local-government setting, these principles require more than a downloadable
JSON file. A user needs to know which source was checked, when it was checked, what the source returned, which
transformation produced a summary, and whether the public artifact is the same artifact that the local application
served.
The language-model component adds a second boundary. Retrieval-augmented generation combines a parametric
generator with non-parametric retrieved context [Lewis et al., 2020], but retrieval does not guarantee faithful gen-
eration. Hallucination remains a documented failure mode of natural-language generation systems [Ji et al., 2023].
The platform therefore uses language models for bounded summarization and presentation, not as an authority that
can repair missing evidence. This distinction is consistent with documentation practices that ask dataset producers
to state intended uses, limitations, and provenance [Gebru et al., 2021], and with risk-management guidance that
treats an AI system as a socio-technical system rather than a model in isolation [National Institute of Standards and
Technology, 2023].
2.2
Research questions and contributions
This paper addresses four engineering research questions:
1. RQ1 — State visibility: Can a civic dashboard preserve the difference between no matching event, a
successful empty response, an unavailable source, and stale data?
2. RQ2 — Reproducible synthesis: Can a language-model summary be bound to a stable evidence fingerprint
so that an unchanged input does not trigger another completion?
3. RQ3 — Cross-surface integrity: Can one typed overview drive both a local interactive GUI and a static
public snapshot without silently changing status, provenance, or source boundaries?
4. RQ4 — Operational limits: Which failure modes remain after deterministic tests, source-health contracts,
idempotency, and generated-artifact checks are in place?
The contribution is a working research artifact with five parts:
• a manifest-driven municipal-code pipeline that records SHA-256 content hashes, validates section coverage, and
exports machine- and human-readable forms;
• a canonical source registry joined to typed health records and explicit discovery-only and reference-only bound-
aries;
• eight monitor families, a priority-ordered composite severity function, and a persistent cross-source event time-
line;
• grounded retrieval and provider-aware summarization whose outputs carry citations, model metadata, prompt
versions, and retryable failure states; and
• a deterministic analytics overview with atomic writes, stable input fingerprints, local API delivery, and Pages
export parity.
The paper makes no causal claim that the platform improves civic participation, emergency response, public trust, or
legal compliance. It evaluates whether those claims would be premature by making their prerequisites and missing
evidence visible.
3

## Page 5

2.3
Scope and terminology
“Source” means an external or generated input with a declared provenance and collection contract. “Health” means
the operational state of an attempted collection, not the truth of the source’s content. “Unavailable” means that the
system could not establish current state. “Empty” means that a successful collection returned no matching records
under the monitor’s query. “Summary” means a generated or deterministic text field derived from recorded evidence;
it is not itself a primary source.
This vocabulary is intentionally conservative. The same source may be available but biased, current but incomplete,
or technically healthy while semantically misparsed. The platform’s contracts address operational observability first;
semantic validity still requires domain review.
4

## Page 6

3
Methods
3.1
Study design and system boundary
This work is a software and artifact evaluation rather than a randomized intervention. The unit of analysis is a
pipeline run and its generated evidence envelope. The system boundary begins at configured public endpoints and
ends at three coupled surfaces: durable JSON artifacts, the local Bun GUI, and the static GitHub Pages snapshot.
Credentials, private chat history, request logs, vector-store internals, and full reference-only newspaper content are
outside the public snapshot boundary.
The municipal-code source is the Crescent City code collection identified by ecode360 record CR4919 [General
Code, 2026]. Alert sources include NWS/NOAA weather and tsunami services, USGS earthquake data, NOAA CO-
OPS tides, CDFW fishing bulletins, EPA AirNow, CAL FIRE incidents, and NDBC marine observations [National
Weather Service, 2026, U.S. Geological Survey, 2026, National Oceanic and Atmospheric Administration, 2026, U.S.
Environmental Protection Agency, 2026, California Department of Forestry and Fire Protection, 2026]. The code
and alert source families are not treated as interchangeable: municipal code sections describe rules, while monitor
records describe time-bounded observations or collection states.
3.2
Evidence model
Each source record has a stable identity, authority class, geographic scope, canonical URL, collection mode, expected
cadence, automation status, and provenance note. A health envelope adds the latest check time, item count, optional
fetch time, error, HTTP status, and derived age. The operational state is:
𝑞𝑖(𝑡) ∈{ok, empty, unavailable, stale}.
(1)
The four-valued state contract is summarized in eq. 1.
The consumption contract distinguishes retrieval, primary observation, product date and explicit validity clocks.
Source-specific cadence policies reassess age when reading an artifact; a recent fetch cannot renew an expired drought
product or an old vessel position. Dates with an absent timezone remain unknown, and publication timestamps cannot
establish an event occurrence. Calendar recurrence supports a bounded subset with explicit exclusions, cancellations
and revision precedence; unsupported rules remain diagnostics.
Derived producers retain their selected input bytes and transformation hashes before computing events, analytics
or monthly reports. Pages builds from a reconstructed captured input tree and emits a public hash receipt bound
to its final snapshot. Private archives support deterministic local replay; public hashes alone cannot establish the
underlying source contents or their truth. Recoverable publication bundles preserve the previous complete state after
interruption, and parent deadlines stop further work and reap owned processes.
The state is not an ordinal quality score. In particular, unavailable is not worse-than-empty in a numerical sense;
it is a different epistemic statement. A source-health summary reports counts for each state and sets the degraded
count to unavailable plus stale. The public interface renders these states and a public source URL. Raw operator
errors stay local; public DTOs omit private fields and expose bounded status metadata.
The source registry also distinguishes three automation classes: monitored sources emit health records, discovery-only
sources are inventoried but not parsed by a configured monitor, and reference-only sources may support human cita-
tion but are excluded from curation, embeddings, training inputs, and public article-content export. This separation
is an implementation of a data-use boundary, not a claim that the underlying source is unimportant.
3.3
Municipal-code acquisition and verification
The scraper obtains a table of contents and visits manifest-selected article pages through Playwright. Retained
source HTML/fragments, extracted sections, collection timestamps, and parser identity form an extraction receipt.
Local verification checks file membership, manifest hashes, selector/text replay from retained fragments, and section
counts. The canonical export hash includes ordered section text and history; matching the raw HTML hash alone
cannot establish that exported text was preserved.
The verifier records three separate planes: local custody, comparison to the current live TOC, and a bounded live
re-fetch sample. Fresh publication eligibility requires all required planes to pass with live-source origin. Offline
5

## Page 7

verification can establish local consistency and remains ineligible for current-source publication. Hashes establish
byte identity and transformation binding; they do not prove legal suﬀiciency, complete source discovery, or universal
extraction correctness. Immutable edition receipts preserve prior corpus bytes, and Pages selects one complete same-
directory core bundle rather than filling its gaps from another edition. Reviewed seed fallback is visibly historical.
The exporter derives JSON, Markdown, plain-text, and CSV representations from the same article objects. This
makes the exported forms projections of one source model rather than independently edited documents. The design
follows reproducible-computational-research guidance: a result should be regenerated from a known source and
command, not reconstructed from a screenshot or a hand-edited table [Sandve et al., 2013].
3.4
Alert assessment
Each monitor maps its domain-specific input to a local severity ℓ𝑗(𝑡) ∈{0, 1, 2, 3} corresponding to CALM, WATCH,
WARNING, and EMERGENCY. The composite level is the maximum available local severity:
𝐿(𝑡) =
max
𝑗∈{1,…,𝑁} ℓ𝑗(𝑡),
𝑈(𝑡) = 𝟙{∃𝑗∶𝑞𝑗(𝑡) = unavailable}.
(2)
Here 𝑁is the size of the canonical monitor roster. The composite assessment in eq. 2 retains the highest available
severity and an explicit availability flag, including unavailable, stale, or invalid monitor observations.
The pair (𝐿(𝑡), 𝑈(𝑡)) is more informative than the label 𝐿(𝑡) alone. A warning can coexist with an unavailable
monitor; a calm local level with 𝑈(𝑡) = 1 is explicitly “not established as calm.” Monitor thresholds are operational
rules encoded in src/alerts/severity.ts, not learned risk models. For example, a tide at or above 7.0 feet MLLW
maps to WARNING, while a tide between 6.0 and 7.0 feet maps to WATCH (set above Crescent City’s typical max
astronomical high tide of about 6.2 ft MLLW, so a normal high tide does not elevate the composite); the tides input
uses the current observed water level. The composite function retains the per-monitor breakdown and the reason
that produced the maximum.
This max operator is intentionally conservative for escalation but incomplete as a risk model. It does not estimate
joint probabilities, forecast impacts, or calibrate false-positive and false-negative rates. Those would require historical
labeled events and a decision-theoretic evaluation outside the current repository.
3.5
Retrieval, curation, and language-model controls
Municipal-code search uses a deterministic in-memory BM25 index with stemming and fuzzy fallback. The RAG
path retrieves labeled code sections and, where configured, labeled YouTube transcript chunks. A response carries a
query identifier, context fingerprint, retrieval metadata, provider, model, and a verification disposition. Generated
answers remain unverified: grounded is false, semantic support is not evaluated, and literal quote/citation presence
is only a structural diagnostic. A quote can occur in the source without entailing the associated claim. Retrieval
identity is inspectable without representing citation presence as factual or independent-source corroboration.
News, meeting, and YouTube items are normalized into curation inputs. The curation prompt instructs the selected
provider to use only the supplied source excerpt, avoid inferring identity, date, cause, location, or agency, and return
a concise summary. A preflight check prevents a known-unavailable provider from causing one timeout per item.
Per-item calls have a bounded timeout. A failed call yields a source-only excerpt or an unavailable summary with
retryable=true; it is not recorded as a successful LLM completion.
The evidence carried by a successful curated item includes the source URL, source family, fetch time, input fingerprint,
prompt version, provider, and model. The absence of a citation is therefore a reason to downgrade a summary, not
a reason to hide it. This design treats RAG and summarization as evidence-conditioned transformations, consistent
with the motivation for retrieval-augmented generation [Lewis et al., 2020] and the documented risk of hallucinated
generation [Ji et al., 2023].
3.6
Deterministic analytics and idempotency
The shared analytics backend builds one overview from code statistics, source health, source discovery, alert analytics,
composite severity, curation metadata, reports, and pipeline state.
Volatile observation times and run IDs are
excluded from the substantive input projection. Let 𝑋denote the canonicalized projection and let 𝐻be SHA-256:
6

## Page 8

𝐹= 𝐻(canonical_json(𝑋)).
(3)
The fingerprint construction is eq. 3; it excludes observation times so polling an unchanged source does not change
the evidence identity.
An existing successful summary is reusable only when:
reuse = 𝟙[𝐹new = 𝐹old ∧𝑝new = 𝑝old ∧𝑚new = 𝑚old] .
(4)
Here 𝑝is the prompt version and 𝑚is the provider/model identity. A successful summary is never reused for changed
evidence or a changed prompt. If the provider is unavailable, the backend writes a deterministic fallback summary
and records LLM status as unavailable. The HTTP GET endpoint reads the durable artifact and never performs an
LLM call.
JSON artifacts are written to a process-specific temporary path and committed with rename. Persistent idempotency
stores key records by stable item identity and content hash, migrate the legacy string-array form, and retain bounded
history. These measures address the system-level accumulation and dependency risks described by Sculley et al.
[Sculley et al., 2015].
3.7
Cross-surface delivery
The local GUI exposes GET /api/analytics/overview with an ETag and renders the overview in the welcome and
intelligence sections. The Pages exporter copies the same schema-valid overview to data/analytics-overview.json and
renders its summary, status, warnings, LLM provenance, and input fingerprint. The Pages validator checks the public
asset map and refuses local-only endpoints, unresolved API-key placeholders, unsafe reference-only publication, and
inconsistent fingerprints.
The result is a two-surface invariant:
𝐹GUI = 𝐹Pages
∧
statusGUI = statusPages
(5)
when both surfaces are generated from the same output directory and overview artifact.
3.8
Evaluation protocol
The evaluation combines five checks:
1. Static contracts: Separate source and test TypeScript strictness, parsed OpenAPI route/method/auth/input
contracts, source registry validation, manuscript structure, citation closure, and unresolved-token detection.
2. Deterministic tests: real local corpus and fixture tests for extraction, source-health degradation, alert parsing,
curation idempotency, API routes, and Pages snapshots.
3. Artifact validation: JSON envelopes, schema versions, replay-bound extraction hashes, source-health states,
overview provenance, and complete Pages tree/input hash receipts. Staged publication validation precedes
recoverable directory promotion.
4. Negative controls: unavailable providers, missing output, empty feeds, HTTP errors, duplicate inputs,
changed exported text, private-field/URL injections, killed writers and inherited-pipe child deadlines, and
partially indexed embeddings.
5. Render inspection: manuscript hydration, template-rendered HTML/PDF outputs, bibliography closure,
equation/table labels, and absence of unresolved tokens.
The protocol tests whether the system says less when it knows less.
It does not measure whether the system’s
summaries are preferred by residents, whether alerts predict harm, or whether the source registry covers every
relevant community institution.
7

## Page 9

4
Results
4.1
Snapshot inventory
The
run-specific
analytics
artifact
was
generated
at
2026-10-01T21:10:58.007Z.
Its
input
fingerprint
was
39338354724543139826012dea698971c0da493acfacf38fbf4aac22823c982b, and the overview status was ok.
The
current artifact therefore describes one observed state of the repository outputs; it is not a timeless property of
Crescent City.
Table 1: Run-snapshot inventory from output/state/analytics-overview.json. Values are hydrated at render time;
they are not manually maintained.
Surface
Observed value
Municipal-code article pages
245
Municipal-code sections
2,206
Municipal-code words
363,243
Canonical registry records
48
Monitored sources
34
Discovery-only sources
14
Reference-only sources
0
Source records: ok
18
Source records: empty
9
Source records: unavailable
6
Source records: stale
0
Historical alert events
80
Curated LLM briefs
264
The inventory demonstrates why a single “data available” boolean is insuﬀicient. In the current snapshot, a user can
see successful observations, successful zero-result queries, and unavailable feeds as separate populations. The source
registry also includes sources that are known but not yet connected to a dedicated parser. Discovery is therefore
visible without being mistaken for collection. The complete run inventory is reported in tbl. 1.
4.2
Native retrieval and disposition diagnostics
The separately recorded native diagnostics for the v3.1.0 run on 2026-10-01 used cached local models and a retained
municipal index. All six applicable retrieval cases found a listed section, while six of eight mechanical disposition
expectations matched. A sixteen-case retained-context replay generated sixteen answers with fourteen matching
disposition expectations. These mismatches remain recorded in docs/evidence/rag-native-2026-10-01.json;
they are not converted into passing semantic evaluations. Claim support, source independence, legal currency and
user usefulness remain unassessed. This is dated prior evidence, not new v3.2.0 native LLM or vector acceptance.
4.3
Worked example: unavailable is not calm
An illustrative unavailable response has status: "unavailable" and itemCount: 0 when the configured endpoint
cannot be read. This is different from a reachable feed with no qualifying records. AirNow’s default collector reads
public observations; an optional keyed API is a separate path.
Specific upstream failures are run observations,
not permanent properties of a provider. The hydrated counts above state the selected snapshot’s coverage without
assuming a particular endpoint failed today.
The empty tsunami record means that the request completed and no qualifying active event was returned. It does not
prove that every tsunami-related fact is absent from the world; it only describes the bounded query. The analytics
overview propagates unavailable and stale states into warning signals, and its summary explicitly states that an
unavailable feed cannot establish calm.
4.4
Worked example: composite alert state
The rendered snapshot reports WARNING with reason “Tides: ￿Water level 7.3 ft MLLW (significant exceedance)”.
The alert algorithm keeps that level separate from monitor availability. A high tide can produce WARNING while
8

## Page 10

an independent wildfire feed remains unavailable. This is an important failure-mode result: a current warning does
not repair an unrelated blind spot, and a blind spot does not get relabeled as calm merely because another monitor
returned a benign observation.
Thresholds remain interpretable because each monitor exposes its own summary. For example, the tide monitor
reports water level and datum, while the wildfire monitor reports incident and evacuation-order fields. The composite
reason is a trace to the maximum local severity, not a black-box risk score.
4.5
LLM summary provenance and reuse
The current overview records LLM status unavailable from ollama using model gemma3:4b.
It also records the
prompt version and the same input fingerprint used by the deterministic overview. The successful-summary reuse
rule in eq. 4 is checked by deterministic regressions that retain the timestamp and fingerprint for an unchanged
successful summary. A selected run with an unavailable provider supports the fallback contract; it does not establish
a successful real-model reuse observation.
This is an idempotency result, not an accuracy result. The platform can prove that it reused the same evidence-
bound summary; it cannot infer that the model noticed every caveat or that a user would interpret the prose correctly.
When the provider is unavailable, the expected result is a source-only or deterministic fallback plus an unavailable
provenance state.
4.6
Validation and public-surface parity
The repository release gate checks strict TypeScript, deterministic tests, whitespace, generated JSON contracts,
and the Pages artifact.
The manuscript gate adds IMRAD structure, heading-level continuity, citation closure,
equation/table reference closure, claim-ledger shape, and token hydration.
The parity invariant eq. 5 requires comparing the exact local and exported analytics fingerprints for one selected
run. It is an acceptance condition, not a consequence of both files existing. Public artifact validation and real
local Chromium journeys check structural/render behavior. Native Ollama/Chroma, external manuscript rendering,
hosted Actions, and deployed-site checks require separate concrete receipts; a deterministic or fixture pass does not
substitute for any of them.
Source-health coverage can remain partial while the static publication is ready: publication validity and source
availability are distinct fields. A reviewed archived municipal seed remains labeled as such, with its recorded source
dates, even when live feed snapshots were collected during the current build.
4.7
Claim-to-evidence map
Table 2: Claim boundaries used in the manuscript.
Claim class
Evidence object
What it establishes
What it does not establish
System invariant
Source and test files
The implementation
contains the stated
contract and negative
controls
That every production
input is semantically
parsed correctly
Run observation
Analytics overview and
source-health artifacts
What the system observed
at a timestamp
That the observation is
complete outside the
configured boundary
Generated summary
Provider/model/prompt/fingerprint
fields and citations
How a summary was
produced and what
evidence it references
That the prose is factually
complete or unbiased
Public artifact
Pages snapshot plus
validator output
That local and static
outputs are structurally
aligned
That readers will interpret
them correctly
The boundary categories in tbl. 2 keep software evidence, run observations, generated language, and public delivery
from being collapsed into one undifferentiated claim.
9

## Page 11

5
Discussion
5.1
What the system demonstrates
The strongest result is not the volume of collected material. It is the preservation of distinctions that ordinary
dashboards tend to compress. The four-valued source-health contract makes the dashboard answer two different
questions: “Did the monitor successfully observe a qualifying record?”
and “Was the monitor able to establish
current state?” The answers can diverge, and the user interface keeps them diverged.
The second result is that provenance can be made operational. A source registry is useful only when its entries
connect to actual health records, output artifacts, and explicit automation boundaries. The registry fingerprint,
source-health envelope, input fingerprint, prompt version, and model metadata form a chain that a reader can follow
from public summary to underlying record. It is a domain-specific application of machine-actionable provenance
principles [Lebo et al., 2013] and FAIR stewardship [Wilkinson et al., 2016].
The third result is that idempotency is part of epistemic quality. Duplicate summaries are not merely ineﬀicient.
They create competing text for the same input, complicate audit, and make a rerun look like a new observation. The
combination of stable item fingerprints, prompt versions, atomic writes, and repeat-run tests reduces that ambiguity.
It does not make the upstream data stable; it makes the system’s response to unchanged data stable.
5.2
Relation to prior work
The platform sits between civic technology and research software. Work on civic technology emphasizes digital tools
that mediate relationships between institutions and communities, while also warning that technology alone does
not determine participation or accountability [Aguerre, 2024]. This system focuses on the narrower infrastructure
problem beneath that relationship: keeping public-source identity, time, coverage, and failure state visible.
The implementation also extends ideas from reproducible computational research [Sandve et al., 2013], dataset
documentation [Gebru et al., 2021], and provenance standards [Lebo et al., 2013] into a small local-information
setting. Its RAG and summarization paths draw on the retrieval-plus-generation architecture described by Lewis et
al. [Lewis et al., 2020], but its evaluation stance is deliberately more modest than a benchmark claim. Retrieval
context and citations improve inspectability; they are not a proof of factuality. The hallucination literature motivates
the system’s refusal to elevate generated text above primary records [Ji et al., 2023].
5.3
Design trade-offs
The explicit source-state model increases visible complexity. A dashboard with one green/red indicator is easier
to scan, but it hides whether a source was empty, broken, stale, disabled, or never checked. The present design
chooses interpretability over a single scalar. This is appropriate for a research artifact and for safety-adjacent public
information, but it places a reading burden on users. The entry-point guidance and ordered “start here” sections are
therefore part of the method, not merely interface copy.
The max-severity alert rule is likewise a conscious compromise. It makes a high-priority signal hard to suppress, but it
does not quantify risk. A more ambitious model could combine hazard probability, exposure, vulnerability, forecast
lead time, and uncertainty. Such a model would require validated labels, calibrated thresholds, and community
review. Until then, the priority-ordered rule is best understood as an escalation heuristic.
The LLM layer trades breadth for boundedness. A short source-grounded brief can help a reader navigate many
items, but it can also produce misplaced confidence if the user overlooks the citation and provenance fields. The
platform’s fallbacks and visible status reduce this risk but do not eliminate the human-factors problem. NIST’s AI
risk-management framing is relevant here: trustworthiness is a lifecycle property involving data, people, systems,
and deployment context, not a model score alone [National Institute of Standards and Technology, 2023].
5.4
What would change the conclusion
The present evidence would support a stronger claim only if future work adds:
1. a labeled set of source-health and parser outcomes for semantic validation;
2. historical alert records with documented ground truth for threshold calibration and false-alarm analysis;
3. a blinded human evaluation of summary faithfulness, citation correctness, omission, and harmful overstatement;
10

## Page 12

4. community-centered evaluation of whether the interface improves discovery or understanding for residents and
local organizations; and
5. independent replication from a clean checkout using archived inputs and pinned runtime versions.
These are not cosmetic enhancements. Each one tests a claim that the current artifact intentionally leaves open.
11

## Page 13

6
Limitations, Ethics, and Threats to Validity
6.1
Coverage and freshness
The source registry is not a census of all local knowledge. It contains configured oﬀicial, agency, journalistic, en-
vironmental, transportation, meeting, and reference sources within a declared geographic scope. Discovery records
can reveal a coverage gap without collecting it. A source can also change its URL, markup, API contract, cadence,
or access policy after the software was released. Freshness windows are operational parameters, not guarantees of
semantic currency.
The municipal-code snapshot has a different limitation. SHA-256 verifies that the local file has not changed since it
was hashed; it does not prove that the remote source was complete, that the parser extracted every legal nuance, or
that the code is the currently controlling law. The platform is a research and navigation aid, not legal advice.
6.2
Measurement and construct validity
The alert level is a rule-based aggregation of monitor-specific thresholds. It is not a calibrated probability of harm, a
forecast, or an emergency-management directive. “CALM” means no configured threshold was met among available
inputs; “unavailable” means current state was not established. Neither label should be used without reading the
monitor breakdown and source age.
The analytics counts measure records and words, not civic relevance. BM25 scores measure lexical retrieval, not
legal adequacy. A curation success count measures provider completion, not summary faithfulness. The distinction
between measurement and construct is central: a reliable counter can still count the wrong thing.
6.3
Language-model and automation risks
The system uses language models only after input normalization and source excerpt construction, but prompt con-
straints cannot guarantee faithfulness. Models may omit a material qualification, repeat a source error, or produce
fluent text that appears more certain than the evidence. A provider/model fingerprint makes the transformation
auditable; it does not make the transformation true. Generated text should be checked against its citations before
consequential use.
Automation can also amplify source selection bias. The source registry records which institutions are monitored, but
it cannot correct for institutions that publish less often, lack accessible feeds, use inaccessible formats, or are not
represented in the configured coverage boundary. Absence of an item is therefore never evidence that a community
concern does not exist.
6.4
Privacy, copyright, and responsible use
The system targets public sources, but public availability does not remove ethical obligations. The public Pages
snapshot excludes request logs, search logs, RAG logs, vector-store data, credentials, and full Triplicate article
content. Triplicate metadata remains reference/citation-only and is excluded from LLM curation, embeddings, and
training inputs. These controls reduce unnecessary redistribution and preserve a clear use boundary.
The platform should not be used to identify private individuals, infer protected attributes, make eligibility decisions, or
substitute for oﬀicial emergency instructions or legal counsel. If an alert matters, users should consult the responsible
public agency. If a source appears wrong, users should inspect the source record and report the discrepancy rather
than treating the dashboard as a new authority.
6.5
Threats to reproducibility
Live endpoints are mutable and sometimes unavailable. External providers, browser automation, API keys, local
model versions, and network conditions can change between runs. The repository addresses this by preserving local
artifacts, timestamps, source URLs, hashes, provider metadata, and deterministic tests. It cannot reproduce a remote
state that was never archived. A future release should add immutable input bundles and fixture-backed replay for
every monitor family before making longitudinal claims.
12

## Page 14

7
Reproducibility and Artifact Specification
7.1
Source of truth
The source-controlled manuscript lives in docs/manuscript/.
Its run-specific numbers are hydrated from
output/state/analytics-overview.json by scripts/hydrate-manuscript.ts.
The hydrated copy is written to out-
put/manuscript/ and is the input consumed by the shared template renderer. The source manuscript remains free
of hand-edited run counts.
The platform’s primary commands are:
bun install --frozen-lockfile
bunx playwright install chromium
bun run test:typecheck
bun run scrape
bun run verify
bun run export
bun run analytics
bun run manuscript:check
bun run manuscript:hydrate
bun run validate
The first four commands produce the municipal-code evidence chain. The analytics command builds the shared
overview and may request a provider summary; passing –no-llm produces a deterministic fallback. The manuscript
commands validate and hydrate the publication source. The final gate runs separate source/test strict type checking,
two fenced deterministic runs, actual line-coverage parsing, contract checks, whitespace, and generated Pages vali-
dation. Child deadlines cover descendant process groups and bound output; finally fences check both the checkout
output and an explicitly selected CC_OUTPUT_DIR.
7.2
Template rendering
The Research Project Template repository provides the renderer. From the template checkout, the project can be
rendered through a temporary projects/working/crescent-city-intel link to this repository, or through the project’s
documented wrapper when one is available:
uv run python scripts/pipeline/stage_03_render.py --project working/crescent-city-intel
The renderer expects a project root containing docs/manuscript/, output/, and config.yaml. The Python compatibil-
ity adapter scripts/z_generate_manuscript_variables.py delegates hydration to Bun, so template-driven rendering
can refresh the evidence-bound manuscript before compilation. The expected outputs are a combined PDF, per-
section HTML, and a combined HTML document under output/.
Rendered files are generated artifacts. Review source Markdown, config, the claim ledger, and validator output
before treating a PDF or HTML page as a release object. A successful render is necessary but not suﬀicient: a file
can compile while a claim, citation, source boundary, or unresolved token is wrong.
7.3
Reproduction matrix
Question
Command or artifact
Passing condition
Is retained code internally
consistent?
bun run verify – –offline
Local custody plane passes;
current-source publication remains
ineligible
Is fresh code publication eligible?
bun run verify
Local/current-TOC/live-sample
planes pass and bind the exact
manifest, TOC, and canonical
exported article text
Did the analytics overview use a
known evidence state?
output/state/analytics-
overview.json
64-hex input fingerprint and valid
schema
Was the LLM call bounded?
Overview llm fields
Provider, model, prompt version,
status, and fingerprint present
13

## Page 15

Question
Command or artifact
Passing condition
Did an unchanged run avoid
duplicate summarization?
bun run analytics twice
Fingerprint and successful summary
timestamp reused
Are source states explicit?
Source-health artifacts
Every record is ok, empty,
unavailable, or stale
Did GUI and Pages agree?
Local overview and
.pages/data/analytics-overview.json
Equal input fingerprints
Is the manuscript structurally
closed?
bun run manuscript:check
IMRAD, citations, labels, tokens,
and claim ledger pass
Did the publication renderer
succeed?
Template stage_03_render.py
Exact template revision and
hydrated-input fingerprint recorded;
PDF/HTML outputs exist and
render summary is clean
Is the public edition coherent?
publication-input.json and
publication-manifest.json
Complete input bundle selected;
every emitted file hash matches;
source age/seed fallback remains
explicit
Is the optional stack ready?
scripts/stack-readiness.ts
Real bounded Ollama/Chroma
responses and both requested model
identities present
7.4
Reproducibility boundary
The reproducibility claim is bounded: a clean checkout can reproduce the software’s transformations and deterministic
fixtures, and can regenerate a new live snapshot when sources and providers are reachable. It cannot recreate an
unavailable endpoint’s past response or guarantee that a remote source has not changed. This boundary follows
the distinction between reproducible code and reproducible external state emphasized in computational-research
guidance [Sandve et al., 2013].
Local fixture tests, native browser interactions, real model/vector-service acceptance, external template rendering,
hosted CI, and public deployment are reported separately. The claim ledger names code and tests for implemented
contracts; their existence does not imply the external acceptance ran. Real model outputs remain generated-unverified
even when transport, citation identities, and retrieval contracts pass. The versioned benchmark reports bounded
case outcomes, not universal model factuality or calibrated safety.
14

## Page 16

8
Conclusion
The Crescent City Intelligence Platform is best understood as an evidence-bound research artifact for navigating
local public information. Its central design choice is to preserve distinctions that are easy to erase: empty is not
unavailable, a source is not a summary, a summary is not a fact, and a generated snapshot is not a live API.
The current implementation demonstrates a coherent path from municipal-code acquisition and verification through
source-health envelopes, alert analytics, LLM-assisted presentation, and a parity-checked public export.
Stable
fingerprints and atomic writes make unchanged reruns idempotent. The manuscript and claim ledger make the same
boundary explicit for scholarly readers.
The artifact does not establish safety impact, legal suﬀiciency, source completeness, community representativeness,
or LLM factuality. Those are future empirical questions. Its present contribution is narrower and useful: it gives
local intelligence software a method for saying what it knows, what it observed, what it could not check, how a
generated sentence was produced, and which next evidence would be needed to justify a stronger claim.
15

## Page 17

9
Appendix: Formal Contracts and Worked Records
9.1
Typed source contract
For source 𝑖, the operational record is:
𝑟𝑖= (id𝑖, authority𝑖, scope𝑖, url𝑖, mode𝑖, 𝑞𝑖, 𝜏𝑖, 𝑛𝑖, 𝑒𝑖) ,
(6)
where 𝑞𝑖is the four-valued state, 𝜏𝑖is the check time, 𝑛𝑖is the item count, and 𝑒𝑖is an optional error or provenance
detail. The record supports navigation and audit; it does not assign a truth probability. The record shape is given
in eq. 6.
9.2
Evidence-conditioned summary contract
For an item 𝑎with source excerpt 𝐸(𝑎), a generated brief is accepted as an LLM success only if the provider returns
non-empty text within the bounded timeout:
𝑏(𝑎) = {(text, ok, 𝑚, 𝑝, 𝐹, 𝐶),
provider returns in time,
(fallback, unavailable, 𝑚, 𝑝, 𝐹, 𝐶),
otherwise,
(7)
where 𝑚is the model, 𝑝is the prompt version, 𝐹is the input fingerprint, and 𝐶is the citation set. A fallback
may remain visible as source-only context, but it is not recorded as a successful LLM completion. The acceptance
boundary is formalized in eq. 7.
9.3
Worked JSON record
The following is an illustrative shape, not an additional live source:
{
"id": "news-item-identifier",
"summaryStatus": "ok",
"provider": "ollama",
"model": "configured-model",
"inputFingerprint": "64-hex-digest",
"promptVersion": "curation-prompt-version",
"citations": [
{
"url": "https://example.invalid/public-item",
"label": "Public item",
"source": "news",
"fetchedAt": "2026-07-24T00:00:00Z"
}
]
}
The example demonstrates the minimum audit path. It should not be populated with invented facts merely to make
the interface look complete.
16

## Page 18

10
References
The bibliography is maintained in docs/manuscript/references.bib and is rendered by the shared template pipeline
using Pandoc citation syntax.
Carolina Aguerre. Open government, civic tech and digital platforms in latin america. Information Systems Journal,
2024. doi: 10.1111/isj.12468. URL https://doi.org/10.1111/isj.12468.
California Department of Forestry and Fire Protection. Cal fire incident data, 2026. URL https://www.fire.ca.gov/
what-we-do/fire-resource-assessment-program/fire-perimeters. Accessed 2026-07-24.
Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé III,
and Kate Crawford. Datasheets for datasets. Communications of the ACM, 64(12):86–92, 2021. doi: 10.1145/
3458723. URL https://doi.org/10.1145/3458723.
General Code. Crescent city municipal code, record cr4919, 2026. URL https://ecode360.com/CR4919. Accessed
2026-07-24.
Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Ye Jin Bang, Andrea Madotto,
and Pascale Fung. Survey of hallucination in natural language generation. ACM Computing Surveys, 55(12):1–38,
2023. doi: 10.1145/3571730. URL https://doi.org/10.1145/3571730.
Timothy Lebo, Satya Sahoo, Deborah McGuinness, Khalid Belhajjame, James Cheney, David Corsar, Daniel Garijo,
Stian Soiland-Reyes, Stephan Zednik, and Jun Zhao. Prov-o: The prov ontology. W3C Recommendation, 2013.
URL https://www.w3.org/TR/prov-o/.
Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küt-
tler, Mike Lewis, Wen-tau Yih, Sebastian Rocktäschel, Sebastian Riedel, and Douwe Kiela. Retrieval-augmented
generation for knowledge-intensive nlp tasks. In Advances in Neural Information Processing Systems, volume 33,
2020. URL https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html.
National Institute of Standards and Technology.
Artificial intelligence risk management framework (ai rmf 1.0).
Technical Report NIST AI 100-1, U.S. Department of Commerce, 2023. URL https://doi.org/10.6028/NIST.AI.100-
1.
National Oceanic and Atmospheric Administration. Co-ops data api, 2026. URL https://api.tidesandcurrents.noaa.
gov/api/prod/. Accessed 2026-07-24.
National Weather Service. Active alerts api, 2026. URL https://api.weather.gov/alerts/active. Accessed 2026-07-24.
Geir Kjetil Sandve, Anton Nekrutenko, James Taylor, and Eivind Hovig. Ten simple rules for reproducible compu-
tational research. PLoS Computational Biology, 9(10):e1003285, 2013. doi: 10.1371/journal.pcbi.1003285. URL
https://doi.org/10.1371/journal.pcbi.1003285.
D. Sculley, Gary Holt, Daniel Golovin, Eugene Davydov, Todd Phillips, Dietmar Ebner, Vinay Chaudhary, Michael
Young, Jean-François Crespo, and Dan Dennison. Hidden technical debt in machine learning systems. In Advances
in Neural Information Processing Systems, volume 28, 2015. URL https://proceedings.neurips.cc/paper/2015/
hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html.
U.S. Environmental Protection Agency. Airnow api, 2026. URL https://www.airnowapi.org/. Accessed 2026-07-24.
U.S. Geological Survey.
Earthquake hazards program geojson feeds, 2026.
URL https://earthquake.usgs.gov/
earthquakes/feed/. Accessed 2026-07-24.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, Myles Axton, Alemayehu
Baak, Niklas Blomberg, Jan-Willem Boiten, Luiz Bonino da Silva Santos, Philip E. Bourne, Jildau Bouwman, An-
thony J. Brookes, Tim Clark, Mercè Crosas, Ingrid Dillo, Olivier Dumon, Scott Edmunds, Chris T. Evelo, Richard
Finkers, Alejandra Gonzalez-Beltran, Alasdair J. G. Gray, Paul Groth, Carole Goble, Jeffrey S. Grethe, Jaap
Heringa, Peter A. C. ’t Hoen, Rob Hooft, Tobias Kuhn, Ruben Kok, Yannis Kok, Scott J. Lusher, Maryann E.
Martone, Barend Mons, Abel L. Packer, Bengt Persson, Philippe Rocca-Serra, Marco Roos, Rene van Schaik,
Susanna-Assunta Sansone, Daniel Schober, Erik Segerdell, Ted Slater, George Strawn, Morris A. Swertz, Mark
Thompson, Johan van der Lei, Erik van Mulligen, Jan Velterop, Andra Waagmeester, Peter Wittenburg, Katherine
Wolstencroft, Jun Zhao, and Barend Mons. The fair guiding principles for scientific data management and stew-
ardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.2016.18. URL https://doi.org/10.1038/sdata.2016.18.
17


---
*Extraction method: pymupdf*
