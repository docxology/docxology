# Full Text: The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets

> Extracted from `iron-line-0.2.1.pdf`

> 2 figures extracted to `images/`

---

## Page 1

The Iron Line: Comparing Recorded
Recovery Exercises with Declared Targets
A Python tool for reading separate exercise records
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25069692
2026-12-10

![page1_img1.png](images/page1_img1.png)

## Page 2

Contents
1
Abstract
2
2
Reviewing a documented recovery exercise
3
2.1
Related recovery methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2.2
Placement in the Line Set . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
3
How Iron evaluates an episode
4
3.1
Scenario and exercise records . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2
Match the scenario identity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.3
Apply the review date and targets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.4
Assign the primary finding and retain the flags
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4
Compare two records for one disruption
6
4.1
Decision boundaries
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
4.2
Round-trip incomplete episodes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
5
Content custody and limitations
9
5.1
Report, archive, replay and envelope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.2
Epistemic and temporal limits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.3
Reproduction and publication limits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
6
Conclusion
10
7
References
11

## Page 3

1
Abstract
A reviewer of a recovery exercise needs to see which recorded outcomes meet the targets for a named disruption.
Iron takes a scenario, the exercise records, and an explicit review date. Its Python command compares the declared
procedure and environment, measured restoration time, recovery-point gap and required outcomes for each episode.
It produces a JSON report that preserves every episode and the reasons for findings, including misses, incomplete
material, and expired or mismatched records. The same comparison supplies a replayable archive and an envelope
for downstream review. The synthetic teaching declaration retains a restoration miss alongside a later within-target
episode and shows how incomplete records stay separate. These cases establish the calculation on the supplied inputs.
Questions about actual recovery, operating performance and the usefulness of separate packaging require independent
evidence.
Working paper edition DOI 10.5281/zenodo.25069693.
2

## Page 4

2
Reviewing a documented recovery exercise
A recovery reviewer needs the disruption an exercise represents, the acceptable restored condition, and the measure-
ments or outcome records that can be read against declared targets. A fast recorded restoration can coexist with a
failed manifest check or a recovery-point gap above its limit. The Iron Line asks what the supplied exercise recorded
for a named disruption and how each episode compares with its targets at the review date.
2.1
Related recovery methods
NIST SP 800-34 Revision 1 describes contingency planning and contingency exercises. Appendix E’s CP-4, CP-9 and
CP-10 extracts cover exercise weaknesses, scenarios and environments, restoration of selected functions from backup
samples, and recovery to a known state using priorities, objectives and metrics [Swanson et al., 2010]. These distinctions
inform Iron’s scenario, required outcomes and measured-versus-target comparison. Iron’s inputs are records supplied
by a reviewer after an exercise. Exercise design, backup testing and operational recovery belong to the broader planning
work.
NIST SP 800-184 sections 3.1 and 4 describe validating recovery capabilities through stakeholder input, exercises
and tests, and choosing useful metrics for the activity. The guide highlights how cross-context metric comparisons
can mislead [Bartock et al., 2016]. Iron binds a recorded duration and gap to one declared scenario, procedure and
environment. The report can support a debrief as a traceable comparison of supplied records. Validation of the exercise
or the organization’s ability to recover requires evidence outside that comparison.
2.2
Placement in the Line Set
A typed Silver recovery-rehearsal attachment or Blue verification attachment could carry Iron’s entire scenario identity,
measurements, outcomes, dates and episode inventory. The same evaluation relation would give the same calculation.
Silver’s current schema focuses on custody and rehearsal, Blue’s on ongoing care, and Green’s on learner practice. The
November 8, 2026 architectural decision assigns the calculation its own schema and independently installable package
so those existing schemas can retain their focus. A study of actual reviewers and exercise records would be needed to
evaluate that packaging choice. Dated Line Set admission decision
3

## Page 5

3
How Iron evaluates an episode
3.1
Scenario and exercise records
A frozen scenario records a subject and scenario ID, bounded disruption, acceptable restored condition, procedure
reference and full SHA-256 digest, environment reference and full digest, optional restoration and recovery-point
targets in integer seconds, nonempty unique required outcome IDs, an explicit nonnegative integer review window in
calendar days, and source references. Null targets mean explicitly unrecorded targets. They are not zero or optional
evidence for success.
A frozen exercise records its own ID, scenario ID and digest, procedure digest, environment reference/digest, date,
nullable measured restoration duration and recovery-point gap, typed outcome results, and source references. An
outcome is recorded met, failed or unrecorded and has its own reference inventory. Typed constructors reject booleans,
floats, strings and negative numbers as seconds/windows. Required outcome results cannot be duplicated within a
parsed exercise.
JSON decoding first rejects duplicate object fields, nonfinite values, floats, unsupported value types and unpaired
Unicode surrogates.
Exact top-level keys and array shapes are configuration requirements.
The staged evaluator
then retains every supported raw row. A malformed scenario/exercise is unavailable with its index, raw input and
errors; it is not silently removed. Duplicate identities remain visible. Unparseable or duplicate exercises may conceal
contrary evidence, so otherwise favorable episodes receive missing-material findings. A recorded applicable miss is not
suppressed by this uncertainty.
3.2
Match the scenario identity
Let 𝐶(𝑥) be compact sorted-key JSON, with unchanged array order, non-ASCII text retained, integer-only numbers
and valid UTF-8. Define
𝐻(𝑥) = SHA256(UTF8(𝐶(𝑥))).
The implementation spells its content IDs sha256: followed by 64 lowercase hexadecimal digits. The scenario identity
𝐻(𝑆) includes all scenario fields, not merely an ID or procedure name: targets, subject, restored condition, required
outcomes, review window and source inventory are bound. Editing a target therefore does not inherit a previously
favorable exercise bound to the old scenario.
For an exercise associated with the same scenario ID, identity applicability requires
𝐼(𝑒, 𝑆) = [𝑒.𝑠= 𝐻(𝑆)] ∧[𝑒.𝑝= 𝑆.𝑝] ∧[𝑒.𝑒𝑛𝑣𝑟𝑒𝑓= 𝑆.𝑒𝑛𝑣𝑟𝑒𝑓] ∧[𝑒.𝑒𝑛𝑣𝑑𝑖𝑔𝑒𝑠𝑡= 𝑆.𝑒𝑛𝑣𝑑𝑖𝑔𝑒𝑠𝑡].
Procedure/environment digests may be explicitly caller-declared full identities. Iron compares their spelling but never
fetches their content or authenticates the source. A canonical scenario digest is a computed content identity; the two
uses of digest must not be confused.
3.3
Apply the review date and targets
At explicit review date 𝑑, age is 𝑎(𝑒, 𝑑) = 𝑑−𝑒.𝑑𝑎𝑡𝑒in calendar days. Applicability requires 𝐼(𝑒, 𝑆) and 𝑎≥0. Future
or mismatched episodes remain visible but cannot support the current scenario. Aging is 𝑎> 𝑤, where 𝑤is the
scenario review window; equality stays inside.
For measured duration 𝑚and supplied target 𝑡, the signed comparison is
Δ = 𝑚−𝑡.
A positive delta is over target, zero meets equality, and a negative delta is a margin.
If either value is null, no
delta is manufactured.
Restoration duration and recovery-point gap are evaluated independently in each episode.
Any required recorded failed outcome or positive delta is a miss. Missing targets, measurements, required outcomes,
scenario/exercise references or required-outcome references are missing material. An unrecorded required outcome is
missing, not met. A failed required outcome remains contrary evidence even when its reference is missing.
4

## Page 6

3.4
Assign the primary finding and retain the flags
The single evaluator applies the following episode precedence: identity mismatch/future date gives not-applicable;
otherwise a recorded miss gives target-missed; otherwise missing material gives material-missing; otherwise age strictly
beyond the window gives aged; otherwise the episode is within declared targets. Flags retain all simultaneous missing,
aged and missed surfaces even when the primary status is a miss.
No scenario success aggregate is calculated. A scenario summary records applicable episode identities, unexercised state
when none apply, or unavailable state for blocking intake. Every episode remains separate in input order. The top-level
read state distinguishes no-scenarios, unavailable intake and declaration-recorded. Reports, CLI output, archive/replay,
figures and envelope projection all consume this evaluator; none implements a second target calculation.
5

## Page 7

4
Compare two records for one disruption
Start with data/examples/recovery.json. The disruption is loss of a selected artifact store. An acceptable restora-
tion requires a matching manifest and a readable restored document. The scenario sets a restoration limit of 1,800
seconds, a recovery-point gap limit of 900 seconds and a 30-day review window. Procedure and environment digests are
synthetic declarations. The native scenario digest binds the full scenario, including the limits and required outcomes.
Run
iron-line report data/examples/recovery.json --as-of 2026-10-20
from
the
checkout.
Read
scenarios[0].episodes in order.
Both required outcomes are recorded as met in each row.
The difference
is measured seconds minus the limit in seconds.
Recorded exercise
Restoration, measured / limit
(s)
Recovery-point gap, measured
/ limit (s)
Primary finding
Earlier episode
2,400 / 1,800 (+600)
600 / 900 (−300)
Target missed
Later episode
1,200 / 1,800 (−600)
600 / 900 (−300)
Within declared
targets
The earlier record, episode-slow, retains IRON_TARGET_MISSED because of the restoration time. Its gap meets the
limit. The later record, episode-later-within, has IRON_WITHIN_DECLARED_TARGETS because both measurements
meet their declared limits and the required outcomes are recorded met. The scenario lists both episodes with IRON_EP
ISODES_RECORDED. The bundled example and installed-distribution check use the same fixture and review date. These
values describe a synthetic declaration.
The figure builder reads the same evaluator output. Its registry binds the comparison plate and the cover pipeline to
the complete native report. See the publication guide for raster reproduction.
4.1
Decision boundaries
Hold the scenario and review date fixed. The native behavioral controls exercise these changes to the recorded episodes
in tests/test_recovery.py.
Variation
Primary finding
Reading
Matching episode and both
measurements equal the limits
Within declared targets
A zero difference satisfies each limit
when the required material is
present.
Complete matching episode on
September 20
Within declared targets
Age equals the 30-day window.
Complete matching episode on
September 19
Aged
Age is 31 days and exceeds the
window.
Future episode on October 21 or
mismatched scenario, procedure or
environment
Inapplicable
The record stays visible with the
future or identity-mismatch flag.
Old episode with a recorded failed
manifest and missing reference
Target missed
The miss stays primary with the
aged and missing-material flags.
A null measurement or target leaves that comparison’s difference null. A malformed or ambiguous exercise remains in
the intake transcript and blocks favorable support. An empty exercise inventory leaves a valid scenario unexercised.
An empty scenario inventory is explicitly no scenarios.
4.2
Round-trip incomplete episodes
Start with the later record and make a duration-only copy with a null gap. Make a separate gap-only copy with a
null duration and a distinct exercise ID. Retain the same scenario, procedure, environment, outcomes and review date.
Archive the declaration, replay it, and export its line.report-envelope/1.0 value. test_incomplete_episodes_c
annot_combine_into_success checks the exact replay and the transported report_ref, episode IDs, metrics and I
RON_MATERIAL_MISSING statuses. The complete transported vector shows where each measurement was recorded and
where the corresponding field is absent.
6

## Page 8

Figure 1: Recorded restoration and recovery-point comparisons. The earlier episode exceeds the restoration limit by
600 seconds. Both gaps are 300 seconds below the limit, and the later episode meets both limits.
7

![page8_img1.png](images/page8_img1.png)

## Page 9

Save that edited declaration as incomplete.json, then run the following commands from a directory where you have
the installed iron-line entry point.
iron-line archive incomplete.json --as-of 2026-10-20 --output archive.json
iron-line replay archive.json --output replayed-report.json
iron-line envelope incomplete.json --as-of 2026-10-20 --output envelope.json
The envelope’s native_status.scenarios carries the same episode array as the replayed report. report_ref is the
SHA-256 of canonical report JSON without its final transport newline.
8

## Page 10

5
Content custody and limitations
5.1
Report, archive, replay and envelope
The complete native report retains the original supported row values in an indexed intake transcript, the explicit
review date and declaration identity, native/schema/evaluator/registry identities, all scenario and episode surfaces,
unassigned exercises and nonclaims. Native output is strict JSON primitives. A compact scalar success projection
would omit material needed to read contrary or unavailable records and is deliberately absent.
The archive stores that complete declaration, intake and report alongside the exact effective producing policy: native
version, schema identities, evaluator identity, requirement registry snapshot/digest, canonicalization and precedence.
Separate content identities bind the declaration, report and entire archive body. It is lossless for supported input
values, not original file whitespace or duplicate-field bytes that strict intake rejects.
Loading checks supported contract, shapes and content identities. Explicit replay recomputes the entire archive and
requires canonical correspondence, including the original declaration, review date, intake and report.
Re-signing
outer hashes after changing a target-missed status to a favorable status does not establish replay correspondence.
Incompatible producing contracts fail explicitly rather than silently using today’s semantics.
The common envelope uses the established local line.report-envelope/1.0 literal and exactly ten fields: schema ver-
sion, line ID, subject ID, review date, registry version/digest, native status, report reference, source snapshot references,
and scope/nonclaims. Native status retains the read state, complete scenario/episode vector, unassigned exercises and
intake. The report reference binds the complete report, not a favorable projection. Export validates the native report’s
full correspondence and coherent instrument identity. Empty source snapshot references are allowed for separately
disclosure-reviewed synthetic exports; references otherwise remain caller declarations rather than authentication.
5.2
Epistemic and temporal limits
The input inventory is authored. Neither replay nor a content hash proves the submitter included every contrary
episode, retained records across earlier declarations, controlled an actual environment, measured a duration correctly,
or performed a drill. The archive cannot verify completeness across caller-authored revisions. A reviewer may use
Witness to record relations and returns, but Iron neither performs that governance nor turns recorded relations into
measurement truth.
Scenario scope also limits interpretation.
Restoring a selected readable document does not establish full service
restoration, consistency of all records, successful failback, or recovery from an unmodeled disruption. Calendar aging
follows the declared review window; it is not a derived estimate of reliability decay.
Integer seconds are explicit
measurement resolution, not a model of uncertainty. No inferred precision, probability of future success or availability
estimate is supplied.
There is no claim of actual custody, competence, legal compliance, consent, ownership or permission. A favorable
result does not override Red refusal or Violet restrictions. The instrument does not fetch references, contact services,
change a system, restore a backup or disclose material on an author’s behalf. Private reports may contain sensitive
raw malformed data and source identities; publication requires separate disclosure review.
5.3
Reproduction and publication limits
Deterministic SVG source is distinct from portable raster byte identity. Real PNG construction records librsvg exe-
cutable/version/hash, environment and platform, available font inventory identity, native builder/core source hashes,
report/registry identities and SVG/PNG hashes. These records describe an actual build when performed; they do
not bundle all fonts, dynamic libraries or portable rendering dependencies. The cover shows the review pipeline and
counts the recorded primary episode findings in the evaluated declaration.
The source includes behavior tests and CI definitions covering Python 3.10–3.15. Private source-bound local qualifica-
tion receipts, generated synthetic reports and real raster provenance are separate from hosted CI, manuscript rendering
and release publication. This manuscript does not certify those external publication steps. The separate architectural
choice remains open to future evidence: a complete typed Silver/Blue extension could preserve this entire comparison
relation.
9

## Page 11

6
Conclusion
Iron’s narrow contribution is an inspectable calculation over declared scenario identity, exercise dates, integer measure-
ments and required outcome records. It preserves simultaneous misses, missing material and aging, and it keeps every
episode rather than choosing the best run. Complete report/archive/replay/envelope correspondence exposes what
was compared without authenticating what happened. The operational question remains bounded: what recovery is
documented here, for this disruption, at this review date?
Separate packaging keeps this calculation outside existing custody and care schemas by explicit architectural choice.
It is not a demonstration that a typed Silver or Blue extension would lose the required distinctions, nor evidence
of an observed independent need. The synthetic examples make the computation legible; they do not certify future
performance, compliance, resilience or permission. Any subsequent verification, artifact generation or release must
carry its own exercised evidence and disclosure review.
10

## Page 12

7
References
The bibliography records primary guidance on contingency planning and recovery exercises. The cited DOIs identify
the two NIST publications. NIST SP 800-34 Revision 1 ⋅NIST SP 800-184
Michael Bartock, Jeffrey Cichonski, Murugiah Souppaya, Matthew Smith, Greg Witte, and Karen Scarfone. Guide for
cybersecurity event recovery. Special Publication 800-184, National Institute of Standards and Technology, December
2016. URL https://csrc.nist.gov/pubs/sp/800/184/final.
Marianne Swanson, Pauline Bowen, Amy Wohl Phillips, Dean Gallup, and David Lynes.
Contingency planning
guide for federal information systems. Special Publication 800-34 Revision 1, National Institute of Standards and
Technology, May 2010. URL https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final. Updated November 11, 2010.
Narrow motivation from oﬀicial metadata, abstract, contents, and Appendix E CP-4/CP-9/CP-10 extracts; not a
compliance assertion.
11


---
*Extraction method: pymupdf*
