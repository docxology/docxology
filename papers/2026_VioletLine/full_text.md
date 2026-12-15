# Full Text: 2026_VioletLine

> Extracted from `violet_line_combined.pdf`

---

## Page 1

Violet Line: Reviewing Records of Affected-Party
Consent
A dated check of the declared roster, statements, and uses
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.22833487
2026-12-10

## Page 2

Contents
1
Abstract
2
2
The review question and adjacent methods
3
2.1
Where the ledger fits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
3
How the dated review works
4
3.1
Staged review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2
Fail-closed outcomes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.3
Determinism
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
4
Practices
5
4.1
Recording . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4.2
Honoring
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4.3
Bounding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
5
Definitions and implementation properties
6
6
Worked review and boundary cases
7
6.1
Change one part of the dossier
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Limits
9
8
Conclusion
10
9
References
11

## Page 3

1
Abstract
Violet Line helps project stewards and reviewers check whether a dated dossier documents the people and groups in its declared
affected-party roster. The input is a bounded JSON submission with project tags, the roster, statements, declared uses, and
evidence references, together with a calendar review day. The evaluator checks intake, applicability, coverage, statement history,
and use against a versioned rule registry. It produces a native assessment with retained statements and findings, and can wrap a
completed review in a digest-bound transport envelope. ACCOUNTED identifies satisfaction of every applicable documentation
predicate. UNACCOUNTED identifies a gap or indeterminate applicability. OUT_OF_SCOPE identifies known tags that match
no predicate in a valid, nonempty registry. These outcomes describe the dossier. Agreement, permissions, and judgments about
real-world coverage remain with the affected parties and governing process. A synthetic quotation review exercises missing-party,
scope, and date boundaries. The examples and tests establish behavior for declared cases. Empirical evaluation with real projects
remains future work.
2

## Page 4

2
The review question and adjacent methods
A project reviewer may need to reconcile a roster, several statements recorded over time, and a request to use a specific item.
Violet Line makes that reconciliation reproducible for a declared scope Definition 1. The reviewer supplies the dossier and chooses
the calendar day. The result explains which documentary obligations are satisfied and which need attention. Permission remains
a matter for the affected parties and the governing process Proposition 1.
This working paper is the December 10, 2026 edition (version 0.5.0).
2.1
Where the ledger fits
Dynamic consent offers a participant-facing interface to express and update choices in research networks. Violet receives a
privately maintained statement history and checks it on a review day. A project that needs participants to record and revisit their
own choices benefits from the interactive process in dynamic consent. A reviewer can separately run Violet on a dossier taken from
that process [Kaye et al., 2015].
The Data Use Ontology provides controlled terms for permitted uses of human biomedical datasets. Its vocabulary supports
consistent dataset-level policy matching. Violet instead checks exact, locally declared descriptors and specific statements against
the roster and material under review. Adopting an external vocabulary could improve interoperability. The current evaluator
compares the supplied descriptors verbatim [Lawson et al., 2021].
ODRL defines a general model for expressing policy permissions, prohibitions, duties, and constraints. It fits systems that need a
machine-readable policy language. Violet records documentary gaps and leaves use decisions to the governing process. PROV-O
provides an interoperable representation of entities, activities, and agents. A provenance graph can store a dossier’s references.
Violet checks the fields in the submitted references and retains their reported status [Iannella and Villata, 2018, Lebo et al., 2013].
For a small, stable roster, a checklist plus a versioned spreadsheet may be easier to maintain. Violet’s extra structure becomes
relevant when a reviewer needs explicit precedence, retained statement history, exact scope comparisons, and replayable report
bytes. The worked fixtures illustrate these properties. Whether they improve review quality remains an empirical question.
3

## Page 5

3
How the dated review works
3.1
Staged review
Intake first dispositions each supported submitted record Definition 2. The canonical code enum is in the Formalism. Bounded
diagnostics preserve the disposition without echoing a private conversation. Original submissions remain the submitter’s restricted
evidence, including items set aside.
Rules match the project’s declared tags and evaluate the kept history Definition 3. The applicable findings list evidence identifiers
and unmet obligations.
Coverage compares that history to the declared manifest.
Use predicates check the exact statement,
party, material, scope, and descriptors, including the submitted provenance fields.
A kept UNRECORDED entry leaves the
review UNACCOUNTED when rules apply. A recording-only rule can account for retained declines and withdrawals under its
documentation predicate. The use predicate independently evaluates the declared use.
Condition, in order
Outcome
Registry invalid, empty or digest failure
UNACCOUNTED with registry diagnostics
Project, tags, schema or input boundary cannot establish
applicability
UNACCOUNTED with report diagnostics
Valid nonempty registry; known tags; no applicable rule
OUT_OF_SCOPE, even with no kept records; intake
diagnostics retained
Applicable rules; no kept records
UNACCOUNTED; each applicable predicate unmet
Applicable rules; kept records
ACCOUNTED iff all documentation obligations are met
This is the compact form of docs/decision_contract.md, the normative plain-text contract. Empty registries remain unsupported
under the repository’s fail-closed gate policy. OUT_OF_SCOPE grants no clearance.
3.2
Fail-closed outcomes
An empty scan under applicable rules, a submission entirely set aside under applicable rules, and an unscorable registry have
explanatory diagnostics Proposition 2. The instrument never returns a fabricated value because it had nothing to score. JSON
decoding/file failures are separate report-level failures. Resource bounds and invalid caller-date errors are explicit in the canonical
contract; unlimited resilience is not claimed.
3.3
Determinism
Sorts happen before emit; no dict or set iteration order reaches a reading or a digest. Intake preserves submission order by explicit
design — order is part of the submitter’s declaration — and this exception is declared in code and tested, not accidental.
Review identity binds schema and evaluator versions, registry version/content, review day, project/tag declarations, coverage
manifest, ordered raw input, normalized history and the canonicalization policy. File review additionally binds exact input bytes.
Complete-report hashes remain sensitive to declared input order; semantic findings do not. Golden vectors and hash-seed/locale
subprocess checks establish local reproducibility, not universal agreement.
4

## Page 6

4
Practices
4.1
Recording
The ledger records four states: CONSENTED, DECLINED, WITHDRAWN, and UNRECORDED Definition 4.
Only states
someone actually recorded appear. WITHDRAWN exists because consent can end; a withdrawal that is honored promptly is the
test of whether the ledger is real.
I retain immutable statement history, including refusals and withdrawals. recorded_on is the capture day; optional effective_on
is the declared effective day. Dates are exact calendar days without timezones, inclusive at review. Future capture or effective
evidence is set aside. Same-time conflicts stay unresolved; input order never decides authority. Supersession references retain the
old statement and require an explicitly older same-boundary record. Current-as-reviewed use cannot rely on a statement explicitly
retired by a valid replacement effective on or before the review day. Both statements stay in history; a merely newer row does not
win. Uses have no historical-use date.
4.2
Honoring
A recorded decline stays in the ledger — it is never rewritten as “unreachable” or “silent” Proposition 3. A recorded scope bounds
use; a wider use needs a fresh record, not an interpretation. The withdrawal predicate requires a usable declared capture date, the
declared effective date if supplied, and an available removal/fencing-note reference. Undated withdrawals stay visible but cannot
account for that predicate. Recording-only rules retain their separate semantics. Reference availability does not establish actual
removal or prompt action.
4.3
Bounding
Consent travels with the material. The downstream rule requires the scope to be visible wherever the material goes, so a downstream
user meets the same boundary the party set Proposition 4.
This is a local documentation check: declared uses bind statement and material identifiers, verbatim scope and explicit pur-
pose/audience/channel or other scope annotations.
Transfers additionally declare destination and scope reference.
No parser
widens scope and no check controls offline copying. Provenance references distinguish self-statements, representation assertions
and unverified third-party reports. Verification and availability remain declarations unless an external evidence operator actually
checks them.
The affected-party manifest declares identification sources, project boundary, coverage units and limitations.
A cohort label
supplies no member coverage; enumerated members need their own records. Missing records produce findings, never fabricated
states.
Minimal downstream notices omit raw conversations and restricted references.
Retention, correction and tombstone
procedures belong to the evidence operator; a digest is not anonymity.
5

## Page 7

5
Definitions and implementation properties
The definitions specify the declared domain and intended review behavior. The propositions below are implementation claims over
that domain. Native positive and adverse cases exercise them. The source provides neither a machine-checked proof nor empirical
evidence about participants.
Definition
1
(Consent
ledger).
A raw submission for project 𝑃
is an ordered finite sequence of records 𝑟
=
(party, state, scope, date) where state
∈
{CONSENTED, DECLINED, WITHDRAWN, UNRECORDED}.
Normalized his-
tory is the set of distinct kept statements, with dates, evidence references, material and scope annotations where supplied. Intake
preserves declaration order; semantic findings are canonical. A missing manifest party produces MISSING_PARTY_RECORD,
never an invented UNRECORDED statement. The submitter may explicitly record UNRECORDED.
Definition 2 (Staged intake). Within the bounded decoded-input domain, intake is a total function 𝐼∶𝑅→𝑅kept ×𝐹mapping
each submitted record to a kept record or an intake finding 𝑓= (code, detail). The exact code vocabulary is listed below rather
than in a single wide mathematical expression:
• KEPT
• SET_ASIDE_MALFORMED
• SET_ASIDE_UNREADABLE_DATE
• SET_ASIDE_FUTURE_DATE
• SET_ASIDE_UNKNOWN_STATE
Each supported item has one disposition; no state is invented. Whole-file decode failures and over-limit batches have report-level
diagnostics. This does not assert survival of arbitrary executable input or memory exhaustion.
Definition 3 (Verdict). The verdict is determined by the precedence table in the Method and the canonical contract docs/deci
sion_contract.md. Invalid or empty registries, indeterminate applicability and failed input boundaries return UNACCOUNTED.
For a valid nonempty registry and known project tags, no applicable rule means OUT_OF_SCOPE even with empty or fully
set-aside evidence. Otherwise ACCOUNTED requires every applicable documentation predicate to be satisfied; an empty kept
ledger under applicable rules is UNACCOUNTED. No outcome is clearance, and no party or rule compensates for another’s unmet
obligation.
Definition 4 (Recorded states). The state set 𝑆contains exactly the states a party’s record may carry. UNRECORDED ∈𝑆
records that no consent record exists; it is a record of absence, not an inference about the party.
Proposition 1 (Non-permission). No verdict grants, implies, or encodes permission. For all 𝑉, projects 𝑃, and actions 𝑎:
𝑉(𝑃, ℛ) = ACCOUNTED ⇏permitted(𝑎∣𝑃).
Proposition 2 (Fail-closed). For every empty or fully set-aside scan with applicable rules, and every unscorable registry, review
returns UNACCOUNTED with diagnostics within the supported input domain.
An unscorable registry has no rule findings;
applicable rules each receive an unmet finding. Proven non-applicability returns OUT_OF_SCOPE while preserving dispositions.
No empty gate passes.
Proposition 3 (Declines persist). A record with state DECLINED remains DECLINED in the ledger under every evaluation
path; no rule rewrites, aggregates, or degrades a recorded refusal. Normalization may collapse an exact duplicate but retains every
distinct refusal and withdrawal, including superseded historical statements.
Proposition 4 (Scope travels). At the declared use/transfer boundary, the scope predicate checks the exact statement, material,
scope and descriptor annotations; downstream declarations also require a destination and scope reference. The public scope-export
API rejects unavailable referenced scope. A wider use requires fresh documented evidence. These local checks neither prevent
offline copying nor verify that an external recipient carries the notice. No scope match grants permission.
6

## Page 8

6
Worked review and boundary cases
The packaged src/violet_line/affected-parties.json declares two synthetic parties, A and B, for a quotation review. The
research tag selects the shipped research predicates.
A has a CONSENTED statement for internal quotation, recorded on
2026-10-01, with a synthetic provenance declaration. B has a DECLINED statement, recorded on 2026-10-04. The declared use
names only A’s material, statement, scope, and audience. At 2026-10-20, all five applicable rule findings are ACCOUNTED, as
shown in the graphical abstract. B’s statement remains a decline. The review grants no permission.
Generate the example with the installed command. The report retains the named statement history and exact review identity.
The envelope carries the report digest and the native outcome.
input=src/violet_line/affected-parties.json
violet-line report "$input" --as-of 2026-10-20 > report.json
violet-line envelope "$input" --as-of 2026-10-20
--subject synthetic-quotation-review > envelope.json
sha256sum report.json
Compare the printed SHA-256 to report_ref in the envelope. The producer writes canonical UTF-8 bytes, so the digest covers
the file exactly.
6.1
Change one part of the dossier
Keep the same description, tags, and roster. The checked cases below vary one kind of evidence or the review day. They run
through review_json in tests/test_review_contract.py::test_worked_review_matrix, except where the table names a
narrower control.
Change
Result
Decisive observation
Use the packaged dossier on 2026-10-20
ACCOUNTED
All five selected predicates are satisfied.
B’s decline remains in history.
Remove B’s statement
UNACCOUNTED
The reviewer sees a missing party record
in the declared roster.
Widen A’s use to external quotation on
2026-10-20
UNACCOUNTED
A’s use needs fresh scope documentation.
Add an A withdrawal dated 2026-10-20
and review on 2026-10-19
ACCOUNTED
Intake sets aside the future statement
and records the disposition.
Review that same submission on
2026-10-20
UNACCOUNTED
Both statements remain in history. The
scope predicate records supersession and
the need to review the withdrawal.
Change A’s statement to DECLINED
while the use remains
UNACCOUNTED
The scope predicate flags the refusal for
review.
Duplicate the top-level records member
UNACCOUNTED
Whole-file rejection, an exact bounded
input digest, and no envelope.
The diagnostic identifiers for the missing-party and scope rows are MISSING_PARTY_RECORD:B and FRESH_SCOPE_DOCUMENTATION
_REQUIRED:A. The rejected-file control is test_cli_rejected_submission_reports_identity_and_refuses_envelope in test
s/test_cli.py.
The recording-only rule R1 illustrates a different declared obligation. A recorded decline or withdrawal can satisfy recording on its
own, as checked by test_named_recording_rule_does_not_require_consent. A withdrawal-specific predicate independently
requires the withdrawal date and an available removal or fencing note. The reviewer still decides how to act.
For scope precedence, the V18 control uses a valid nonempty rule registry tagged data and the same known research tag. The
result is OUT_OF_SCOPE and retains its intake diagnostics. An empty registry or unknown tags produce UNACCOUNTED.
These controls exercise what the code can establish about applicability.
7

## Page 9

Figure 1: A submitted record receives KEPT or one of four labeled set-aside dispositions. The footer distinguishes empty applicable
intake from a known tag with no applicable rule.
Figure 2: Three documentation outcomes with their applicability and coverage conditions. An unmet obligation and an indeter-
minate scope both produce UNACCOUNTED.
8

## Page 10

7
Limits
• The instrument reviews a ledger someone else chose to submit. It cannot verify that a recorded state was given honestly,
freely, or recently.
• ACCOUNTED is coverage, not safety: a complete ledger of coerced consent is still complete.
• The registry encodes one practice’s current judgment of what consent ledgers require. It is versioned and digestible so that
judgment can be reviewed and contested, not so it can be silently changed.
• Tag matching is coarse: rules apply by declared project tags, and a mistagged project can be reviewed against the wrong
rules. The verdict still fails closed; it may fail closed against the wrong rule set.
• Intake and raw-evidence identity preserve submission order by design; normalized history and semantic findings are canonical
separately.
• Coverage is bounded by the submitter’s manifest, identification sources, unit declarations and limitations. I cannot establish
exhaustive affected populations or a representative’s actual authority.
• Provenance verification and availability are declared. No automatic coercion detection, evidence scraping, external access-
control verification or permission inference occurs.
• Scope checks cover declared use and export boundaries, not arbitrary offline copying. Public scope prose requires human
disclosure review; predictable identifiers and hashes do not guarantee anonymity.
• Deterministic fixtures establish local behavior under the stated profile, not independent implementation equivalence or
empirical ethics outcomes.
• This is a stageless color. The line-set’s four classical stages are allocated; the stageless design is the set’s stated outcome for
any new color, not a limitation of this instrument alone.
9

## Page 11

8
Conclusion
The Violet Line holds a small, stubborn instrument: a ledger that records what affected parties actually said, keeps refusals and
withdrawals as first-class entries, records absence as absence, and refuses to convert any of it into permission. Its contribution to
the line-set is not a new kind of answer but a new kind of question held open under review: who else is affected, and have they
agreed? — asked with enough discipline that silence can never answer “yes” on anyone’s behalf.
10

## Page 12

9
References
The bibliography records primary descriptions and specifications for the adjacent methods discussed in the introduction. The
formalism references resolve to declaration blocks in 03b_formalism.md.
The formalism claim ledger checks those reference
bindings. The named native tests and synthetic fixtures are the evidence for implementation behavior.
The historical working paper is Daniel Ari Friedman’s The Violet Line: A Consent Ledger of Affected Parties, version 0.1.0, issued
on 2026-09-18. The version DOI identifies that paper. The exact source revision and PDF redistribution rights remain open.
Zenodo version record
Renato Iannella and Serena Villata. ODRL information model 2.2. W3C Recommendation, 2018. URL https://www.w3.org/TR/
2018/REC-odrl-model-20180215/.
Jane Kaye, Edgar A. Whitley, David Lund, Michael Morrison, Harriet Teare, and Karen Melham. Dynamic consent: a patient
interface for twenty-first century research networks. European Journal of Human Genetics, 23:141–146, 2015. doi: 10.1038/ejhg
.2014.71.
Jonathan Lawson, Moran N. Cabili, Giselle Kerry, Tiffany Boughtwood, Adrian Thorogood, Pinar Alper, et al. The Data Use
Ontology to streamline responsible access to human biomedical datasets. Cell Genomics, 1:100028, 2021. doi: 10.1016/j.xgen.2
021.100028.
Timothy Lebo, Satya Sahoo, and Deborah McGuinness. PROV-O: The PROV ontology. W3C Recommendation, 2013. URL
https://www.w3.org/TR/2013/REC-prov-o-20130430/.
11
