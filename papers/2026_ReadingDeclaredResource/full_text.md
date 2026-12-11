# Full Text: Reading Declared Resource Use and Commitments with Copper Line

> Extracted from `copper_line_combined.pdf`

> 2 figures extracted to `images/`

---

## Page 1

Reading Declared Resource Use and
Commitments with Copper Line
A finite-resource snapshot reader, source version 0.3.0
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25069690
2026-12-10

![page1_img1.png](images/page1_img1.png)

## Page 2

Contents
1
Abstract
2
2
Read one declared allocation
3
2.1
Adjacent methods and scope choices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
3
Submit a dimensioned snapshot
4
3.1
Records and dimensions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2
Intake before arithmetic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.3
Use, remaining commitments, and proposals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.4
Review dates and revision limits
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.5
Run a reading and retain its outputs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
4
Check bounds and bind the complete report
5
4.1
Complete and partial exposure
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4.2
Reports and reproducible identities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
5
Follow the finite-time example
7
5.1
Change the amounts or dimensions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
5.2
Read attribution, intake, and unknowns . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
5.3
Check zero capacity and empty inputs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6
Limitations and noncompensation
8
7
Conclusion
9
8
References
10

## Page 3

1
Abstract
Copper Line helps maintainers and reviewers read one dated declaration of finite resources.
The caller provides each pool’s
capacity, unit and inclusive period, then lists recorded use, remaining commitments and proposals with quantities or explicit
unknowns. A deterministic Python evaluator matches entries to their exact pools, sums nonnegative integer bounds and computes
signed headroom wherever total exposure is complete. It returns per-pool capacity findings, intake diagnostics and entry-level
burden records with attribution, withholding and contestation. The CLI also writes replayable archives and the common Line
envelope. In the synthetic finite-time fixture, two person-hours used and five remaining produce exposure [7, 7] and headroom
[1, 1] against eight person-hours. Executable variations test the capacity boundary, unroutable rows, and unknown proposals and
commitments. The arithmetic applies to declared values. Fairness, consent, authority, liability, permission, the truth of the inputs
and the usefulness of the tool in practice remain outside its evidence.
2

## Page 4

2
Read one declared allocation
A declaration that work has a budget does not answer whether recorded use and remaining commitments fit the named finite pool.
A declaration that someone owns an obligation does not show the amount borne, whether attribution is protected, or whether the
bearer contests it. Copper makes those two surfaces—dimensioned exposure and declared burden—readable without treating one
as proof of the other.
The unit of analysis is one caller-authored snapshot with an explicit subject and review date. Eight person-hours and four thousand
cents occupy separate pools. Even two pools naming the same unit remain separate when identity or accounting period differs.
The evaluator returns one comparison per pool and leaves judgments about what to value to the caller.
Ostrom’s Nobel lecture discusses locally specific institutions, resource boundaries, and the distinction between resource character-
istics and property-rights regimes [Ostrom, 2009]. Those observations motivate explicit local boundaries and actor/resource-unit
declarations here. They do not establish that Copper’s model is suﬀicient for governing common resources, that an allocation is
fair, or that numerical capacity determines property rights. This manuscript does not attribute the software’s interval rules to
that lecture.
Copper is deliberately narrower than a financial ledger, transaction system, or generic policy platform. It reads explicitly remaining
commitments rather than deriving balances from a history of payments and cancellations. A reference called “authorized” remains
a caller assertion. A protected bearer remains protected. A disputed charge is not erased by dispute, and a favorable subtotal does
not settle it.
This is the December 10, 2026 working paper (version 0.3.0).
2.1
Adjacent methods and scope choices
Moore’s interval arithmetic defines addition over bounded intervals [Moore, 1966]. Copper uses the same endpoint calculation for
each admissible finite amount. Its additional semantics come from the resource keys, the exposure/proposal partition, and the
completeness flag. For a partially known pool, the finite sum of known upper endpoints describes only the quantified rows. The
specification’s lower-bound exceedance follows from the nonnegativity of the other entries.
XBRL Dimensions defines how reporting facts carry explicit or typed dimensional context [XBRL International, 2012]. A reporting
system could carry pool identity, unit, and period in that style and calculate the same quantities by applying Copper’s admission
and unknown-amount rules. The Dimensions specification supplies a representation and validation language. Copper supplies a
specific arithmetic and burden contract for one snapshot.
Critical-path planning models activity dependencies to reason about schedules [Kelley, 1961]. It can answer when dependent work
can finish given a modeled project network. Copper asks how declarations compare within an accounting period and has no activity
dependency graph. A within-limit result provides no conclusion about schedule feasibility.
The Line Set admission considered typed allocation records on Black or Blue as a strong alternative to separate packaging [Friedman,
2026]. Either could preserve the same arithmetic given the same dimensions, quantities, and states. The architectural choice puts
the dimensioned allocation API and archive schema in Copper while Black represents work coverage and Blue represents ongoing
care. Witness can retain the envelope by value and Line Set binds the published vocabulary and registry. Testing usefulness with
actual maintainers would require a separate study.
3

## Page 5

3
Submit a dimensioned snapshot
3.1
Records and dimensions
A frozen resource pool records an identity, resource description, unit, inclusive accounting-period start and end dates, nonnegative
integer capacity, and source reference. A frozen entry records its identity, pool identity, exact unit and period, kind, quantity,
attribution, optional bearer, contestation flag, source reference, and nullable declared authorization/commitment references. Quan-
tity is either null or an integer band with a measured or estimated basis. Measured quantities require equal endpoints; estimated
quantities explicitly declare finite lower and upper endpoints. Neither basis authenticates the observation.
Amounts use explicit integer quanta. Fractional hours must be expressed in a caller-declared finer unit such as minutes; the
evaluator does not choose rounding or perform conversion. Booleans, floating-point numbers, negative values, reversed bounds,
and measured unequal bounds are rejected. The JSON boundary rejects duplicate object fields and nonfinite numbers before
declaration construction. All object shapes are exact; unsupported row fields cannot quietly alter accounting. Text must encode as
valid UTF-8 without unpaired surrogate code points, so malformed Unicode fails as a declaration error rather than during hashing.
3.2
Intake before arithmetic
The staged evaluator first validates the complete representable declaration. Malformed schema or amounts raise a declaration
error; no optimistic numeric report is produced from the remaining rows. Well-shaped duplicate identities, unknown/ambiguous
pool references, and unit or period mismatches are retained as semantic intake findings. The native reading becomes input-rejected
and complete arithmetic is blocked globally. Unambiguous valid rows may still support explicitly partial subtotals. Every original
row remains in the declaration and the ordered burden vector, even if it cannot enter arithmetic.
Identities compare exactly, including case and Unicode spelling. Distinct entry IDs sharing a descriptive source or commitment
reference are not automatically deduplicated: references do not identify charges. Conversely, repeating an entry identity does not
silently replace the first cost. Duplicate pools remain individually indexed and visibly ambiguous rather than selected by dictionary
overwrite.
3.3
Use, remaining commitments, and proposals
Recorded use and outstanding commitments enter exposure. An outstanding commitment is explicitly the remaining amount,
excluding recorded use; Copper does not calculate it from a gross authorization.
Proposals remain separately reported and
enter exposure only in an explicit new declaration whose kind becomes commitment or use. Unknown proposals affect proposal
completeness, not committed-exposure completeness.
An entry’s bearer is an attribution surface, not a second charge.
Attributed entries require a nonempty bearer reference.
Unattributed or withheld entries require null bearer references, avoiding contradictory claims of protection with embedded identity.
Contested entries continue to count when their dimensional quantities are usable. Missing authority, an unfavorable narrative, or
a cancellation-looking reference cannot erase recorded use.
3.4
Review dates and revision limits
The caller must supply an exact review date to read_allocation(declaration, as_of=...). No ambient clock is read. This
date identifies the reading; it does not filter, prorate, or convert a declared accounting period, even if that period lies before or after
review. Revisions are new snapshots. Copper can preserve a snapshot in an archive, but cannot prove that a caller’s next snapshot
retained every previously used quantity or avoided double-counting. Conservation and completeness across caller-authored revisions
remain input obligations, not verified invariants.
3.5
Run a reading and retain its outputs
The standard-library Python package accepts strict JSON through copper-line report INPUT --as-of YYYY-MM-DD or a typed
declaration through read_allocation. The report contains the declaration, diagnostics, capacity findings, burdens, review date,
and contract identity. archive embeds the supported declaration and complete report, and replay reconstructs the report inside
its producing contract. envelope retains the complete native status vector and a digest of the canonical native report. The CLI
writes canonical UTF-8 JSON followed by one newline.
4

## Page 6

4
Check bounds and bind the complete report
4.1
Complete and partial exposure
For pool p, let E_p be the unambiguous, dimension-matching recorded-use and remaining-commitment entries. For each quantified
entry i, the caller supplies integer bounds l_i and u_i with 0 ≤l_i ≤u_i. The known subtotals are
𝐿𝑝=
∑
𝑖∈𝐸𝑝, 𝑞𝑖≠null
𝑙𝑖,
𝑈𝑝=
∑
𝑖∈𝐸𝑝, 𝑞𝑖≠null
𝑢𝑖.
Let B denote blocking structural intake anywhere in the declaration, and M_p the unquantified exposure entries in this pool.
Exposure completeness is
𝐶𝑝= ¬𝐵∧(𝑀𝑝= ∅).
If C_p is false, U_p is a known subtotal, not a finite upper bound on total exposure. Additional unknown nonnegative quantities
cannot invalidate a known lower-bound exceedance proof. Structural ambiguity cannot justify adding a row with an unknown
identity/dimension to a particular pool’s lower bound; only unambiguous valid rows support that proof.
The implemented pool-state precedence is:
1. L_p > capacity_p: COPPER_LIMIT_EXCEEDED, even with additional unknown exposure.
2. Otherwise not C_p: COPPER_EXPOSURE_INCOMPLETE.
3. Otherwise E_p empty: COPPER_NO_ENTRIES.
4. Otherwise U_p > capacity_p: COPPER_LIMIT_UNCERTAIN.
5. Otherwise: COPPER_WITHIN_DECLARED_LIMIT.
Thus equality at the upper endpoint is within, while equality only at the lower endpoint with upper above capacity is uncertain.
A quantified zero exposure is a real supplied entry, distinct from no exposure rows. An empty declaration has COPPER_NO_ALLO
CATION, never a within-limit verdict. A declaration with any blocking structural intake has COPPER_INPUT_REJECTED even if one
pool separately supports a lower-bound exceedance. There is no aggregate allocation-success score.
For complete, nonempty exposure, signed headroom is
𝐻𝑝= [𝑐𝑎𝑝𝑎𝑐𝑖𝑡𝑦𝑝−𝑈𝑝, 𝑐𝑎𝑝𝑎𝑐𝑖𝑡𝑦𝑝−𝐿𝑝].
Its negative endpoints are retained.
Incomplete or absent exposure has null headroom; Copper does not invent zero or an
unbounded JSON number. Proposal bounds are summed separately over valid proposal entries, with independent completeness.
A null proposal leaves exposure unchanged but makes proposal completeness false. No operation combines different pools, even
those with identical unit labels. Interval summation makes no probability or independence assumption; the truth and quality of
bounds remain unverified.
For capacity 8, complete exposure [7, 9] gives headroom [−1, 1] because the largest possible exposure yields the least headroom.
A known subtotal [9, 9] plus an unknown commitment proves exceedance because every admissible amount for that commitment
is nonnegative. The subtotal’s upper endpoint still bounds only the quantified rows, so both headroom endpoints are null. A
separate unknown proposal leaves [7, 7] exposure and [1, 1] headroom in the baseline unchanged. The C3 and C7 executable
controls exercise these cases.
4.2
Reports and reproducible identities
The full native report retains declaration, ordered intake, every per-pool capacity finding, every entry-level burden finding, review
date, read state, arithmetic completeness, nonclaims, and exact native/schema/evaluator/registry identities. Presentation layers
do not reimplement state selection. CLI, figures, archives and envelopes project this one result.
Let J(x) be compact JSON with sorted object keys, input-order arrays, no nonfinite/floating values, and valid UTF-8 text. Let
h(x) = SHA256(UTF8(J(x))). The registry digest is h of the complete ordered descriptive rule rows. The declaration digest is h
of the complete supported declaration projection. The report identity is
𝑑𝑅= ℎ(complete native report),
5

## Page 7

not a favorable pool projection. The common-envelope report_ref is the bare 64-character lowercase hexadecimal representation
of d_R, without a URI prefix. An attribution/contestation change therefore changes report identity even if numeric exposure is
unchanged. The archive digest covers the entire archive except its own digest field.
Loading an archive checks exact shapes and content hashes.
Explicit replay additionally requires the exact producing na-
tive/schema/evaluator/registry policy, reevaluates at the stored date, rebuilds the complete archive, and compares canonical
correspondence. Rehashing a changed report cannot make it correspond to an unchanged declaration. A fully self-consistent
rewritten declaration is still possible: digests establish content identity, not signed historical authenticity, source truth, or custody.
No reference is fetched and no publication authority follows.
6

## Page 8

5
Follow the finite-time example
The cases start from examples/finite-time.json and a review date of November 8, 2026. The declaration is synthetic. It gives
a maintainer eight person-hours for the full November period, with two hours used and a separate commitment of five remaining
hours. Adding 2 + 5 gives exposure [7, 7]. Subtracting from 8 gives signed headroom [1, 1]. The native state is COPPER_WITHI
N_DECLARED_LIMIT. The two entries name the same synthetic role, while their numeric contribution comes from their separately
declared amounts.
To reproduce C1, install the package and run copper-line report examples/finite-time.json --as-of 2026-11-08. The
archive, replay, and envelope commands in the standalone guide preserve or bind that same native report.
Run uv run
--no-sync pytest --no-cov tests/test_worked_cases.py after the locked developer setup to execute the baseline and changed
cases. The tests apply each change to the original fixture and compare the output with independently derived bounds.
5.1
Change the amounts or dimensions
Case
Change to C1
Result in the November pool
C2
Add a separate remaining commitment
of 3 person-hours
Complete exposure [10, 10], signed
headroom [−2, −2], exceeded
C3
Widen the original remaining band to [5,
7] in examples/widened-time.json
Complete exposure [7, 9], signed
headroom [−1, 1], uncertain
C4
Add one November cash pool and a
December time pool in examples/separ
ate-pools.json
November time stays at [7, 7] exposure
and [1, 1] headroom
In C4, the cash pool declares 4,000 U.S. cents of capacity, 500 used and 1,000 committed. It reads [1,500, 1,500] exposure and [2,500,
2,500] headroom. The December pool declares eight person-hours and one used. It reads [1, 1] exposure and [7, 7] headroom. The
three comparisons remain separate even though both time pools use person-hours. The review date does not filter the December
period out of the snapshot.
5.2
Read attribution, intake, and unknowns
C5. Mark the remaining commitment contested, withhold its bearer, or do both. All three changes preserve the capacity finding,
including [7, 7] exposure and [1, 1] headroom. The full report digest changes. The burden records retain the applicable contestation
and null protected bearer, while the capacity state describes only the declared values.
C6. Submit both a person-minute row and a row ending December 1 against the November person-hour pool. Each row receives a
dimension-mismatch diagnostic. The read is input-rejected and custody retains both rows. The admitted C1 rows still contribute
known subtotal [7, 7] with null headroom. Duplicate entry identities and unknown pools are additional blocking controls. Mal-
formed amounts, including true, 1.0, a negative endpoint, a reversed band or an unequal measured band, fail strict declaration
validation before any report is emitted. The native allocation and CLI tests exercise those controls.
C7. An unknown remaining commitment makes exposure incomplete. With two known person-hours, its known subtotal is [2, 2].
In examples/unknown-commitment.json, [9, 9] already exceeds capacity 8 despite the unknown remainder. Both outcomes have
null headroom. Adding an unknown proposal to the original C1 declaration instead leaves exposure and headroom complete at [7,
7] and [1, 1] and marks only proposals incomplete.
5.3
Check zero capacity and empty inputs
At zero capacity, [0, 0] is within with [0, 0] headroom. [0, 1] is uncertain with [−1, 0] headroom. [1, 1] is exceeded with [−1, −1]
headroom. A pool with zero exposure rows reports no entries and null headroom. A declaration with no pools and no entries
reports no allocation. The common envelope carries the read state, capacity vector and completeness fields.
The cover follows C1 from pool declaration through included rows to the capacity evidence. The exposure figure shows the exact
review date, full pool vector, and completeness labels. A partial reading uses a known-subtotal label and displays null headroom.
The builder gets these values from the same native evaluator as the tests. The figure registry and raster sidecars identify the report
and renderer used to make the images.
7

## Page 9

Figure 1: C1 exposure vector for eight person-hours of November capacity, seven hours of complete exposure, and one hour of
signed headroom. Separate labels identify the capacity state and proposal completeness.
6
Limitations and noncompensation
The evaluator can only compare declared finite bounds with declared capacities. It cannot verify that measurements occurred,
estimates contain future use, money is available, pools are comprehensive, differently identified rows are economically distinct, or a
future revision conserved earlier recorded use. A complete report means schema-supported arithmetic is complete for the supplied
snapshot; it is not an audit opinion or an assurance of exhaustiveness. Source and authorization references are retained assertions,
never fetched or authenticated.
Intervals can conceal important timing, distribution, dependencies, and correlations. Copper does not schedule resource use, infer
competing workloads, optimize a portfolio, or evaluate qualitative harms. The explicit unit and period prevent accidental arithmetic
across dimensions but do not establish that the chosen boundaries are ethically or practically adequate. Integer granularity is a
caller choice; the package refuses rather than hides unit conversion and rounding.
Attribution is not liability. Withholding can be appropriate and does not mean zero burden. Contested quantities remain visible
because recorded use does not cease when challenged, but visibility does not resolve the challenge. A within-limit declaration
cannot establish fair distribution, legitimate authority, agreed accommodation, consent, ownership, or permission. No numerical
surplus compensates for a Red refusal or supplies Violet consent. Protected absence is not a price to be optimized away.
Archive replay has a precise but narrow guarantee: supported input, producing policy and complete report correspond under one
deterministic evaluator. A self-consistent rewritten archive can be produced by an untrusted author. Hashes are not signatures,
truthful observations, genuine custody, or evidence that remote references remain available. Empty envelope source refs disclose
no pinned source identity; supplied refs still do not authenticate it. Public export requires separate disclosure review, particularly
because complete reports can include protected private attribution.
The worked cases exercise the declared arithmetic and reporting contract with synthetic inputs.
An evaluation with actual
maintainers would need separately governed evidence about workload, confusions, and decision quality.
Execution and build
receipts identify the exact code and environment used to produce the artifacts.
The reference to Ostrom is deliberately narrow. Reading explicit boundaries and locally specific rules as important does not derive
a fairness theorem from a capacity inequality. The software adds no governance authority to that primary work. Its small scope
makes some errors visible while leaving the substantive judgment with the people and institutions responsible for the declaration.
8

![page9_img1.png](images/page9_img1.png)

## Page 10

7
Conclusion
Copper separates a finite-resource comparison from the judgments it cannot support.
Recorded use and explicitly remaining
commitments contribute dimensioned interval exposure; proposals remain separate; missing quantities remain unknown; attribution
and contestation remain co-present. The evaluator never converts malformed or unroutable cost rows into an optimistic within-limit
result. Known lower-bound exceedance survives further unknown exposure, while no exposure and no allocation remain explicit
non-success states.
A single staged native reading supports the CLI, accessible report-value plate, lossless supported-input archive, explicit replay,
and common envelope. Full content identities bind declaration, policy, diagnostics, quantities, attribution and nonclaims rather
than only a favorable projection. They establish correspondence, not authenticity or permission. The result is a small accountable
snapshot instrument: what the caller declares can be computed and retained without pretending that capacity arithmetic settles
what is fair, consensual, or allowed.
9

## Page 11

8
References
Primary source: Elinor Ostrom, “Beyond Markets and States: Polycentric Governance of Complex Economic Systems,” Nobel
Prize Lecture, December 8, 2009. Oﬀicial lecture ⋅Primary PDF.
The read scope was the beginning through resource-boundary discussion, locally specific allocation rules, and resource-
characteristic/property-rights distinctions. Attribution is limited to that motivation. No empirical validation, fairness proof, DOI
for this software, or wider source-reading claim is inferred.
Daniel Ari Friedman. Line set admission decision, 2026-11-08, November 2026. URL https://github.com/docxology/line_set/bl
ob/f6c5c9223deb7b98dac4d79cb1d8d4b5494bcaf3/docs/admission/decision-20261108.md.
James E. Kelley.
Critical-path planning and scheduling: Mathematical basis.
Operations Research, 9(3):296–320, 1961.
doi:
10.1287/opre.9.3.296.
Ramon E. Moore. Interval Analysis. Prentice-Hall, Englewood Cliffs, New Jersey, 1966.
Elinor Ostrom. Beyond markets and states: Polycentric governance of complex economic systems. Nobel Prize Lecture, December
2009. URL https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf. Primary lecture; consulted 2026-11-08 for
resource boundaries, locally specific allocation rules, and resource/property-rights distinctions only.
XBRL International. XBRL dimensions 1.0. Recommendation with corrected errata, January 2012. URL https://xbrl.org/specifi
cation/dimensions/rec-2012-01-25/dimensions-rec-2006-09-18%2Bcorrected-errata-2012-01-25-clean.html.
10


---
*Extraction method: pymupdf*
