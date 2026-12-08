# Full Text: Portable Record References with CallSigner

> Extracted from `CallSigner-1.0.1.pdf`

---

## Page 1

Portable Record References with CallSigner
Offline lookup and comparison across pinned project snapshots
Daniel Ari Friedman
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24955337
2026-12-07

## Page 2

1
Graphical abstract (GRAPHICAL)
Figure 1: This figure traces the generic pipeline from a seeded UUID to a typed record: issue derives a checksummed code,
decode reads the scope fields and verifies the checksum, and the pinned registry and graph expand and resolve it.
The
running example is the public conformance specimen, whose seeds are never used for real identities. Decode proves syntax
and checksum; membership proves local snapshot facts; neither proves publisher identity.

## Page 3

2
A code, a registry, and a graph (FILES)
Figure 2: This figure lists what a sender provides for an offline lookup: one complete code, a registry snapshot, a project
graph, both expected canonical SHA-256 digests, and the UTC lookup instant. The recipient obtains both expected digests
through a trusted channel independent of the files. The secret seed stays with the issuer, and the application checks senders
separately.
2

## Page 4

3
Compare four codes across five file pairs (MATRIX)
Figure 3: This figure illustrates the documented result statuses with a schematic grid rather than measured data: placeholder
codes compared across five selected file pairs at one instant, colored by the stage where each lookup stops. Real exports carry
the counts, pins, and digests recorded in their metadata.
3

## Page 5

Contents
1
Graphical abstract (GRAPHICAL)
1
2
A code, a registry, and a graph (FILES)
2
3
Compare four codes across five file pairs (MATRIX)
3
4
Abstract (ABSTRACT)
6
5
What a shared code can tell you (SCOPE)
6
6
Codes, records, and verification rules (MODEL)
7
6.1
Who issues a code and what they supply (INPUTS/5ucx)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
What each check establishes (VERDICT/eucf) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.3
How likely are 128-bit collisions? (IDEAL/jxdx) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
How a UUID becomes a shareable code (CODEC)
9
7.1
Frame the inputs and derive 128 bits (FRAME/e85p)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.2
Check the six fields of a CallSigner code (PARSE/wua9)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.3
Proquints, z-base-32, and Emoji16 (ENCODE/49hh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.4
How the public checksum is computed (POLYMOD/hdrs) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8
What codes and lookup results reveal (INFO)
12
8.1
Code capacity and what length reveals (CAPACITY/woej)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.2
Collisions, reserved values, and guesses (BUDGET/bmtg) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
8.3
What a registry adds to a code (DICT/zi3b)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
8.4
What a lookup report reveals (LEAK/whyt)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
9
Resolve codes with pinned registries and graphs (REGISTRY)
18
9.1
What makes a registry snapshot valid? (VALIDATE/ms8n) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
9.2
How a SHA-256 digest identifies a snapshot (CANON/o6aw) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
9.3
Resolve the UUID to a record and its links (RESOLVE/q5mt) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
9.4
Bind a citation to an exact document revision (CITATION/g9qb) . . . . . . . . . . . . . . . . . . . . . . . . . .
20
9.5
When a registry expires or can be replaced (FRESH/g9zk) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
10 Choose which records to share (PORTFOLIO)
22
10.1 Which dependencies must a handoff keep? (CLOSURE/yuyt) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
10.2 Share a smaller graph with a full or smaller registry (SELECT/u3gu) . . . . . . . . . . . . . . . . . . . . . . . .
23
10.3 What lookup status flags reveal (FLAGS/mih7)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
10.4 Export the same lookups across several views (EXPORT/56b5) . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
10.5 Details the PNG leaves out (IMAGE/6s71) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
10.6 Verify file digests and replay the lookups (DIGEST/dyc3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
10.7 Compare the Field and Review files (HANDOFF/ochd) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
11 Separate checks for codes, files, and senders (TRUST)
29
11.1 Keyed derivation and linkable codes (LINKAGE/3tmc)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
11.2 Who supplies a trusted snapshot digest? (PINNING/j1bg) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
11.3 Publisher signatures and live authentication (ATTEST/tsd9) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
12 How we tested and measured CallSigner (EVALUATION)
33
12.1 How tests check the protocol (CONFORM/xn4r) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
12.2 How lookup and export costs were measured (TIMING/wobx)
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
12.3 Reproduce a manuscript edition (BUILDS/zire)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
12.4 Tie a measurement report to its source commit (MEASURE/1x7o) . . . . . . . . . . . . . . . . . . . . . . . . . .
35
13 Use CallSigner in an application (DEPLOY)
35
13.1 What CallSigner builds on (SOURCES/y96s) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
13.2 Count issuances and check what files disclose (POLICY/8xo4) . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
13.3 One document ID can span several revisions (REVISION/rsjm) . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
13.4 Choose an encoding for voice, text, or display (CHANNEL/9uss) . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
13.5 Choose files to share with a reference (TAKEAWAY/85kg) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
4

## Page 6

14 The guide quotes the Field checklist (CASE)
38
15 Trace a Harbor citation to its source (HARBOR)
39
15.1 What goes in the Harbor handoff (ROSTER/ewe6) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
15.2 Follow the links between tasks, documents, and teams (EDGES/rd97) . . . . . . . . . . . . . . . . . . . . . . . .
39
15.3 Look up Harbor records offline (RECORDS/t4rw)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
15.4 Find the checklist cited by the guide (CITING/5ae9) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40
15.5 Check the tide quotation against both files (QUOTES/exts)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
15.6 Replay the Harbor lookup and citation (CASEQA/ha87)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
16 Replay handoffs in Harbor and Yard (SUPPLEMENT)
42
16.1 Read the result grid and verify the PNG (CELLS/bx5z)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
16.2 Build a Field copy from the inspection task (FIELDSET/1joq) . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43
16.3 Compare two ways to share the Review records (PACKAGES/krqo)
. . . . . . . . . . . . . . . . . . . . . . . . .
44
16.4 Distinguish the Harbor and Yard inspection codes (CROSSES/4nun) . . . . . . . . . . . . . . . . . . . . . . . . .
45
16.5 Reproduce all three exports (REPLAY/nhqf) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
17 Workshop Calibration and the certificate shared by two task handoffs (WORKSHOP/buu8)
46
18 Community Archive Release and the bindings a custody handoff reveals (ARCHIVE/amje)
47
19 Seed Library Exchange and one lookup, four ways (SEEDBANK/ib7j)
49
20 Why CallSigner keeps dictionary lookup (LOOKUP)
51
20.1 Rank windows still need an exact match (RANK/exib) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
20.2 Benchmark decoding, admission, and lookup (COSTS/xsyp) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
20.3 How derived and structured keys differ (GEOMETRY/p9h4) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
20.4 Compare exact and learned indexes at registry scale (BACKENDS/druq) . . . . . . . . . . . . . . . . . . . . . . .
55
20.5 Why exact lookup stays a dictionary (DECISION/z6w6)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
58
20.6 Prior work on learned lookup and filters (RELATED/6zdr) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
59
21 Execution evidence
60
22 References (REFERENCES)
60
5

## Page 7

4
Abstract (ABSTRACT)
CallSigner is a Python package and command-line tool that derives scoped record codes from UUIDv7 identities and resolves
them offline against pinned project snapshots. A code carries the scoped value and a public transcription checksum; decoding
establishes canonical syntax and the public checksum only. A registry checked against an expected SHA-256 digest maps the
value back to a UUID and callsign, and a matching project graph adds the typed record and its outgoing links. A portfolio
compares one ordered envelope set across several selected file pairs at a single instant and writes a byte-verifiable JSON and
PNG export; standalone example projects and their replays ship with the package and its supplements.
The issuer uses a secret seed with HMAC-SHA-256 to derive a 128-bit value from a UUIDv7, namespace, and epoch.
We give collision and guessing bounds, derive the smallest set of records needed to keep the links from selected tasks, and
measure what lookup results disclose. With a fixed scope and uniformly distributed admitted values, the byte length of an
Emoji16 code reveals about 2.43 bits. In the measured workloads, decoding and loading the files each took longer than an
exact dictionary lookup of an already decoded value.
5
What a shared code can tell you (SCOPE)
A code copied from a catalog into a review note can still be used after the note leaves the catalog. Each reader looks it up
against their own copy of the project files. One copy may have the document record and its links. Another may have only the
record ID. A third may lack the registry entry for that code. fig. 2 shows the files and expected digests a sender can provide
for a lookup.
CallSigner uses a UUIDv7 for record identity and a SHA-256 digest for snapshot identity. An envelope carries a scoped value
derived from the UUID. The selected registry binds that value back to the UUID, and a project graph adds typed relations
keyed by the UUID. These roles draw on different standards for identifiers, hash names, and canonical representation. The
snapshot format uses the project-specific normalization in Definition 11. [Davis et al., 2024, Farrell et al., 2013, Rundgren
et al., 2020]
For editorial use, the graph expresses record-level relations. A citation occurrence adds which revision cites which source,
where the relevant passage appears, and why it was cited. Web Linking provides the source–relation–target structure, PROV-
DM models attribution, and CiTO supplies a vocabulary for citation purpose. The Harbor case shows how the application’s
occurrence record connects these ideas to the exact document bytes. [Nottingham, 2017, Moreau and Missier, 2013, Shotton,
2010]
What the code and local files can tell you
The inputs in Definition 2 are a 32-byte seed, namespace, epoch, and UUIDv7. Proquints, z-base-32, and Emoji16 provide
three reversible renderings of the derived value. Decoding checks canonical form and the public checksum and yields the scope
and value. A seed holder can check the static derivation against the expected issuance inputs. fig. 1 shows what a reader gets
from the code and the two local files.
Definition 1 (Selected resolution inputs). A resolution request contains a canonical envelope 𝑐and a selected registry
𝑆. A typed record request also carries a graph 𝐺bound to 𝑆. The caller supplies expected digests for the selected snapshots
and chooses an instant 𝑡at which the registry must be fresh. The lookup uses the decoded scope and value. The application
determines who supplies trusted digests and what a returned record permits.
The lookup in Definition 12 selects at most one UUID and callsign from an admitted registry. The optional graph joins that
UUID to a typed record and its outgoing links, as specified in eq. 29. A pin is an expected SHA-256 digest of admitted
canonical bytes. A match establishes agreement with the selected content. The application establishes trust in the source of
the pin and determines what the lookup permits under Definition 22. End-to-end design motivates placing that decision with
the application. The Update Framework illustrates how signed metadata can establish the authority of distributed content
digests. [Saltzer et al., 1984, The Update Framework, 2026]
What the protocol, proofs, and examples establish
1. A byte protocol with explicit assumptions. We specify injective message framing, deterministic HMAC truncation,
reversible surfaces, and public checksum verification. We derive collision and guessing bounds for stated ideal and PRF
experiments and separate the value space from its encoding length. Theorem 1, Proposition 3, Proposition 6
2. A model of selected views. We define the least roster closed under the requested records’ outgoing dependencies.
Two packaging choices preserve the same typed records and can expose different registry bindings. We describe these
differences using explicit status outcomes, a declared candidate catalog, and a prior over it. Theorem 4, Proposition 15,
Theorem 3
6

## Page 8

3. A replayable output and evaluation. A portfolio applies the same ordered envelopes to independently pinned views
at one UTC instant. Canonical JSON carries the full records and digests, and a reproducible PNG summarizes the
outcomes. The evidence includes an independent vector oracle, known-answer cases, rejection tests, and fixed-input
replays. The timing study separates decoding, admission, and exact lookup so that performance conclusions have a
declared workload and runtime. fig. 3, tbls. 14, 24
Where to start
Begin with the codec, registry, and typed graph lookup for the reusable procedure. Portfolios explains view selection, com-
parison, and export verification. Information, trust, and evaluation state the assumptions and evidence for the claims.
The Harbor case follows the opening examples through a check of two document revisions. The Workshop, Archive, and Seed
Library replays use separate record sets. The manuscript heading index is another example. Its LEAK code identifies the
disclosure subsection.
The package, protocol specification, fixtures, and render sources are intended for public release. docxology/CallSigner
6
Codes, records, and verification rules (MODEL)
6.1
Who issues a code and what they supply (INPUTS/5ucx)
Definition 2 (Issuance inputs and allowed values). An issuance input is (𝐾, 𝑁, 𝐸, 𝑈). The seed 𝐾is exactly 32 bytes.
The namespace 𝑁is an ASCII string matching tbl. 1. The epoch 𝐸is a positive 32-bit integer. The identity 𝑈is a canonical
UUIDv7. An allowed code value 𝑉is a 16-byte string excluding the all-zero and all-one 128-bit patterns. The surface tag 𝑠
selects a reversible representation of 𝑉.
Table 1: Issuance domains and their roles at the codec boundary.
Symbol
Domain
Role
𝐾
Exactly 32 bytes
Issuer or keyed verifier input
𝑁
ASCII [a-z][a-z0-9-]{0,31}
Public namespace
𝐸
Integer in 1, … , 232 −1
Public epoch with exact integer type
𝑈
Lowercase hyphenated RFC-variant
UUIDv7
Identity with 16 network-order octets
𝑉
16 bytes with two reserved strings
excluded
Lookup value
𝑠
One of v, b, or e
Public representation selector
RFC 9562 specifies the UUIDv7 encoding and its network bit order [Davis et al., 2024]. CallSigner validates that encoding.
Disclosure can reveal the UUID’s encoded millisecond timestamp. Its provenance and correspondence to an actual event are
application assertions.
The seed holder can derive a value for an admitted tuple. The registry maintainer supplies a scoped mapping from a value
to an identity. The reader selects a snapshot and uses its bindings under the application’s policy. One person or service can
assume several roles. Each role supplies different evidence to the verification paths in fig. 4.
6.2
What each check establishes (VERDICT/eucf)
Definition 3 (Scoped keyed comparison).
Let Decode(𝑐) = (𝑁𝑐, 𝐸𝑐, 𝑠𝑐, 𝑉𝑐) for an admitted envelope 𝑐, and let
𝑉𝐾(𝑁, 𝐸, 𝑈) be the derived value for valid trusted inputs. The keyed verdict is
Verify𝐾(𝑈, 𝑐; 𝑁, 𝐸) = {true,
(𝑁𝑐, 𝐸𝑐, 𝑉𝑐) = (𝑁, 𝐸, 𝑉𝐾(𝑁, 𝐸, 𝑈)),
false,
otherwise.
(1)
A decoding failure produces false. Invalid trusted inputs or a reserved derivation result raise an error before decoding. The
surface identifies how to recover 𝑉𝑐. Derivation consumes the context and UUID bytes.
The implementation uses constant-time comparison for the 16-byte value in eq. 1. Parsing, scope checks, and error handling
have their own execution paths. The cryptographic interpretation depends on key generation and the keyed-function assump-
tions. A copied code can verify again under the same inputs. Evidence about a live counterparty requires a fresh exchange
bound to that party. [Bellare et al., 1996, Bellare, 2006, Krawczyk et al., 1997]
7

## Page 9

Figure 4: A seed holder recomputes the expected value from issuance inputs and compares it with a decoded code. A registry
reader uses the decoded value to look up a binding in a separately selected snapshot. Both paths consume the same canonical
decoding and answer different application questions.
Table 2: Operation contracts. The explicit inputs determine the scope of each result. The application authorization row
identifies the decision that consumes codec and registry evidence.
Decision
Additional input
Meaning of success
Decode envelope
Codec parameters
Canonical scope, surface, and value
Verify derivation
Seed, UUID, namespace, epoch
Equality with the recomputed value
Resolve registry
Selected snapshot
A scoped binding in that snapshot
Resolve project context
Registry and selected bound graph
One enrolled typed record and its
declared relationships
Authorize an application action
Application policy and its evidence
Permission under that application’s
policy
Proposition 1 (Agreement of keyed and registry identity). Assume keyed verification accepts a claim for UUID 𝑈
and the same envelope resolves in a validated snapshot 𝑆. The two paths agree on 𝑈exactly when the selected binding for
𝑉𝐾(𝑁, 𝐸, 𝑈) in 𝑆carries 𝑈.
Argument. The keyed verdict fixes the scope and value by eq. 1. Successful snapshot lookup consumes that scope and value
and selects one binding by Definition 12. Comparing the returned identity with the claimed UUID establishes the condition
in Proposition 1. A snapshot can contain opaque externally assigned values, so an application requiring this agreement checks
both outcomes and equality of their identities. A seedless application uses the membership result alone under its selected data
policy.
6.3
How likely are 128-bit collisions? (IDEAL/jxdx)
Proposition 2 (Collision bound in the ideal-output model). Assume 𝑛distinct framed messages under a fixed key are
modeled by independent uniform 128-bit outputs before reserve rejection. The chance that at least one pair collides satisfies
Pr(collision) ≤(𝑛
2) 2−128.
(2)
8

## Page 10

The bound is first-order tight in the sparse regime where its right side is small. Its scope is the stated ideal model.
Each of the (𝑛
2) unordered pairs has equality probability 2−128. Summing those probabilities gives eq. 2. One ideal raw output
hits either reserved value with probability 2−127. The exact product appears in eq. 17, the effect of a nonuniform distribution
in Proposition 5, and the scoped enrollment budget in Proposition 7. Repeated evaluation of one tuple under a fixed key has
the same value.
Derivation rejects reserved outputs. Registry construction rejects duplicate code values, UUIDs, and callsigns. These checks
enforce per-snapshot uniqueness on admitted data. An issuance collision requires an explicit enrollment decision. The same-
epoch update rule in Proposition 13 determines which bindings must be preserved when applying that decision.
7
How a UUID becomes a shareable code (CODEC)
7.1
Frame the inputs and derive 128 bits (FRAME/e85p)
Definition 4 (Byte serialization). Let 𝑛be the length of 𝑁in ASCII octets, and let ‖ denote concatenation. The fixed
domain 𝐷consists of exactly these 21 hexadecimal octets. The spaces delimit octets in the notation.
43 61 6c 6c 53 69 67 6e 65 72 00 4d 30 00 64 65 72 69 76 65 00
The resulting message is
𝑀(𝑁, 𝐸, 𝑈) = 𝐷‖ u8(𝑛) ‖ ASCII(𝑁) ‖ u32be(𝐸) ‖ UUIDbytes(𝑈).
(3)
The epoch occupies four unsigned big-endian bytes. The UUID occupies 16 network-order bytes. The total message length is
42 + 𝑛bytes.
fig. 5 shows the fields of eq. 3 in transmission order.
Figure 5: Schematic byte layout of the version 1 HMAC message. The namespace-length byte locates the later boundaries.
The lower strip shows the exact hexadecimal bytes of the fixed domain.
Theorem 1 (Unambiguous framing). The serialization in Definition 4 is injective on valid (𝑁, 𝐸, 𝑈) tuples.
Argument. Equal serialized messages have equal namespace-length bytes at the fixed offset after 𝐷. Those lengths locate
the namespace bytes and the two fixed-width fields that follow. Equality of the ASCII strings, unsigned big-endian epoch
bytes, and UUID network bytes then implies equality of all three inputs. The equality argument concerns the complete input
to the keyed function. The output range is finite. The PRF and truncation analysis in Proposition 6 quantifies a different
event, equality of outputs for distinct admitted frames.
9

## Page 11

Definition 5 (Truncated keyed value). Compute HMAC using SHA-256, then take the first 16 bytes in standard digest
order. A reserved result fails as described in Definition 2. RFC 2104 specifies HMAC and FIPS 180-4 specifies SHA-256.
[Krawczyk et al., 1997, National Institute of Standards and Technology, 2015]
𝑉𝐾(𝑁, 𝐸, 𝑈) = HMACSHA256(𝐾, 𝑀(𝑁, 𝐸, 𝑈))[0 ∶16].
(4)
The reference delegates HMAC to Python’s standard library. Published known-answer vectors exercise the primitive, and the
independent CallSigner fixture additionally exercises framing and truncation. The public fixture uses cogsec at epoch 1. Its
namespace-length byte is 06 and its epoch bytes are 00000001. The 48-byte message produces the allowed value c3d5394f
2d6df19fe8e893a880855f6d. The public seed, UUID, full digest, and all three envelopes are in vectors/codec-v1.json.
[Nystrom, 2005]
The scoped comparison in Definition 3 recomputes the value specified in Definition 5 before examining the envelope. Both
the seed and that exact frame determine the prefix. The public suﬀix in Definition 7 is a separate calculation and contributes
no secret verification bits.
7.2
Check the six fields of a CallSigner code (PARSE/wua9)
Definition 6 (Canonical envelope). Let 𝑅𝑠(𝑉) be the selected payload and 𝑄(𝑁, 𝐸, 𝑠, 𝑉) the public checksum. The
canonical envelope joins six nonempty fields with ASCII colons.
cs1:<namespace>:<epoch>:<surface>:<payload>:<checksum>
The epoch uses canonical decimal digits without leading zeros. The payload and checksum use their exact alphabets. The
syntax has no trimming, case folding, normalization, or alternate separators.
The strict decoder checks the envelope in Definition 6 in the following order.
1. Validate the string type, at most 256 code points, strict UTF-8 conversion, and at most 512 UTF-8 bytes.
2. Split into exactly six fields and validate the version, namespace, epoch, and surface.
3. Validate the six checksum symbols, invert the surface, and reject reserved or incorrectly sized values.
4. Recompute the checksum from Definition 7 and compare it to the supplied field, then re-render the payload and demand
exact equality.
5. Return the context and raw value. Any failed check ends the operation.
This procedure returns one interpretation or an error. Fuzzy suggestions, if provided by another application, require a separate
user decision followed by decoding of the complete selected string.
10

## Page 12

7.3
Proquints, z-base-32, and Emoji16 (ENCODE/49hh)
tbl. 3 lists the payload layouts. fig. 6 shows how each groups the same bit stream into symbols.
Table 3: Canonical payload widths. Proquint length includes its seven ASCII hyphens.
Tag
Ordered grouping of a 128-bit value
Payload length
v
Eight 16-bit words, each rendered
as one proquint
47 ASCII characters
b
Twenty-six five-bit indices
including two low zero padding bits
26 ASCII characters
e
Thirty-two high-to-low nibble
indices
32 Unicode code points
Figure 6: Three reversible layouts aligned on the same 128 data bits. The outlined proquint word groups the first 16 bits.
Hyphens separate the words. Z-base-32 appends two mandatory low zero bits. Emoji16-v1 maps the high nibble of each byte
first.
For proquints, the alphabets 𝐶and 𝐴are bdfghjklmnprstvz and aiou, respectively. For one big-endian 16-bit word, the five
fields (𝑐0, 𝑎0, 𝑐1, 𝑎1, 𝑐2) occupy 4, 2, 4, 2, and 4 bits. They address alphabet positions in the output 𝐶[𝑐0]𝐴[𝑎0]𝐶[𝑐1]𝐴[𝑎1]𝐶[𝑐2].
The input word is reconstructed by
𝑤= 212𝑐0 + 210𝑎0 + 26𝑐1 + 24𝑎1 + 𝑐2.
(5)
The nonoverlapping fields of eq. 5 specify the direct inverse of Wilkerson’s CVCVC construction [Wilkerson, 2009]. Wilkerson
motivates pronounceability. Measured transcription rates depend on the channel, speakers, and test conditions.
For z-base-32, append two zero bits at the low end, split into five-bit groups from most significant to least significant, and map
each index through ybndrfg8ejkmcpqxot1uwisza345h769. CallSigner uses this human-oriented alphabet [O’Whielacronx,
2009] and requires canonical pad bits, a concern shared by base encodings in RFC 4648 [Josefsson, 2006]. A decoder accepts
precisely 26 symbols, validates the last two bits, and removes the padding. There is no = padding or case folding.
For emoji16-v1, the 16 alphabet positions are bee, turtle, dolphin, fox, octopus, owl, cactus, sunflower, red apple, lemon,
balloon, die, rocket, anchor, key, and light bulb. Each input byte 𝑏𝑖contributes indices ⌊𝑏𝑖/16⌋and 𝑏𝑖mod 16 in that order.
The normative protocol and codec fix the exact code points. Unicode’s emoji specification describes presentation and multi-
code-point sequences [Unicode Consortium, 2026]. The parser admits one exact scalar per position. Variation selectors, joining
sequences, and lookalike substitutions fail the canonicality check. Glyph appearance and transcription usability depend on
the display and reader.
11

## Page 13

Proposition 3 (Canonical round trip). For every admitted 𝑁, 𝐸, 𝑠, 𝑉, decoding the exact encoder output gives
Decode(Encode(𝑁, 𝐸, 𝑠, 𝑉)) = (𝑁, 𝐸, 𝑠, 𝑉).
(6)
Every string the decoder admits also equals the canonical encoding of its returned tuple.
Argument. The inverse of each surface reconstructs the original bit stream through its fixed widths and unique alphabet
indices. This yields eq. 6 because the encoder emits the canonical context and checksum, passes both input bounds, and meets
every exact decoder check. In the other direction, the parser enforces unique context spelling, payload re-rendering equality,
and equality to the deterministic checksum.
Therefore every component of an admitted string equals the corresponding
encoded component. Theorem 1 establishes uniqueness of framed inputs. Finite-output collision probabilities are modeled in
Proposition 2.
7.4
How the public checksum is computed (POLYMOD/hdrs)
Definition 7 (Public context checksum). Let ℎbe the ASCII prefix containing the version, namespace, epoch, and
surface. Let 𝐹(ℎ) concatenate the ASCII octets shifted right by five, one zero, and each octet’s low five bits, in order within
each group. Let 𝐵(𝑉) be the 26 five-bit groups of the raw code bytes with the two zero padding bits. Compute the 30-bit
remainder
𝑟= polymod(𝐹(ℎ)‖𝐵(𝑉)‖06) ⊕0x2bc830a3.
(7)
Here 06 is six zero symbols. The checksum is the six five-bit groups of 𝑟, high to low, mapped through the Bech32 alphabet.
The exact context string for eq. 7 is
cs1:<namespace>:<epoch>:<surface>
polymod starts at 1 and applies the BIP 350 Bech32m generator recurrence, using the Bech32 alphabet qpzry9x8gf2tvdw0s
3jn54khce6mua7l [Wuille, 2020]. The equation processes 𝑉recovered from the payload. It therefore binds the surface tag in
the context without requiring the display glyphs as polynomial input. The argument in Proposition 3 uses canonical payload
checks and checksum equality. The checksum is public error control. Evaluating substitutions or other channel errors for this
envelope requires its own error model and input bounds, since BIP 350 studies a particular address format and length regime.
8
What codes and lookup results reveal (INFO)
A CallSigner value occupies 128 bits. Here we ask how much space it takes to encode, how likely independently drawn values are
to coincide, and what a recipient can infer from a lookup. The analyses use different observations and distributions. Shannon
entropy describes uncertainty, Rényi entropy of order two governs equality between independent draws, and min-entropy
describes the best single guess. [Shannon, 1948, Rényi, 1961, Smith, 2009]
8.1
Code capacity and what length reveals (CAPACITY/woej)
Definition 8 (Context and source distribution). Let 𝐶= (𝑁, 𝐸, 𝑠) be the displayed namespace, epoch, and surface. Let
𝑉be an admitted value with conditional distribution 𝑝𝑐when 𝐶= 𝑐, and let 𝑌be its canonical envelope. Use 𝑀= 2128 for
the size of the raw value space. The all-zero and all-one reserves leave 𝑀−2 admitted values for each context.
Table 4: All three payload counts are 2128. Seven separators in a proquint payload carry no value bits. Two canonical zero
pad bits restrict the last z-base-32 symbol to eight positions. The anchor uses three UTF-8 bytes and the other fifteen emoji
use four. Both byte endpoints have admitted values.
Surface
Payloads before reserve rejecti
on
Payload code points
Payload UTF-8 bytes
Proquint
(216)8
47
47
z-base-32
3225 ⋅8
26
26
Emoji16
1632
32
96 to 128
Write 𝑛for namespace length and 𝑑for the number of decimal digits in the epoch. The version, surface, separators, and
checksum use 3 + 1 + 5 + 6 ASCII bytes. With 𝐵𝑠(𝑉) the UTF-8 payload length,
12

## Page 14

Figure 7: Complete UTF-8 envelope lengths for namespace harbor and epoch 7. Each row starts with 22 fixed ASCII bytes.
The hatched segment shows how four-byte symbols can add up to 32 bytes to the minimum emoji16-v1 length.
𝐵(𝑌) = 15 + 𝑛+ 𝑑+ 𝐵𝑠(𝑉).
(8)
In fig. 7, the illustrated case has 𝑛= 6 and 𝑑= 1. Equation eq. 8 counts bytes rather than display advance or human reading
time. Emoji presentation and transcription need separate empirical measures.
The namespace permits 1 to 32 ASCII characters, and the epoch permits 1 to 10 decimal digits. The fixed portion therefore
ranges from 17 to 57 bytes. Complete envelope lengths are 64 to 104 bytes for proquint, 43 to 83 for z-base-32, and 113 to
185 for Emoji16. The maximum complete length in code points is 104, attained by proquint. Emoji16 has 32 payload code
points throughout its byte range.
Consider an observer who knows a fixed context 𝑐and receives only the complete UTF-8 byte count 𝐿= 𝐵(𝑌). For the two
ASCII surfaces, 𝐿is constant at fixed 𝑐. For Emoji16, let 𝐴count the anchor symbols in an envelope. Then 𝐵𝑒(𝑉) = 128 −𝐴.
For a uniform draw over admitted values, the number 𝑁𝑎of values with exactly 𝑎anchors and its corresponding probability
are
𝑁𝑎= (32
𝑎)1532−𝑎−21𝑎=0,
Pr(𝐴= 𝑎∣𝐶= 𝑐) =
𝑁𝑎
𝑀−2,
0 ≤𝑎≤32.
(9)
Each value is a sequence of 32 nibbles. Choose the 𝑎anchor positions and allow fifteen other symbols at each remaining position.
Both reserved values contain zero anchors, which accounts for the subtraction. Under the uniform law the conditional value
given 𝐴= 𝑎is uniform over the 𝑁𝑎values. Since 𝐿and 𝐴determine each other at fixed 𝑐, the conditional entropy and mean
success probability 𝑃guess of a single best guess are
𝐻(𝑉∣𝐿, 𝐶= 𝑐) =
32
∑
𝑎=0
𝑁𝑎
𝑀−2 log2 𝑁𝑎,
𝑃guess(𝑉∣𝐿, 𝐶= 𝑐) =
33
𝑀−2.
(10)
All 33 lengths occur. Each contributes 1/(𝑀−2) to the mean guess probability, because its probability is 𝑁𝑎/(𝑀−2) and
its best guess succeeds with probability 1/𝑁𝑎. The byte count conveys about 2.427 bits of Shannon information, the entropy
of the length distribution in eq. 9. The one-guess probability rises by a factor of 33 from its uniform prior value. The shortest
length identifies the single all-anchor value under this observation. These calculations concern exact envelope lengths and a
specified prior. Transport framing and actual issuance distributions determine which length classes a recipient can distinguish
and how often they occur.
13

## Page 15

Theorem 2 (Information under canonical rendering). For every 𝑐of positive probability in Definition 8, the canonical
codec is a bijection from the admitted values to their envelopes at 𝑐. The resulting conditional quantities in bits are
𝐻(𝑉∣𝑌, 𝐶= 𝑐) = 0,
𝐼(𝑉; 𝑌∣𝐶= 𝑐) = 𝐻(𝑌∣𝐶= 𝑐) = 𝐻(𝑉∣𝐶= 𝑐)
≤log2(𝑀−2).
(11)
The inverse in Proposition 3 recovers 𝑉given an envelope. Deterministic rendering supplies the other direction. Entropy
therefore agrees on both sides of the bijection and attains its upper bound only for the uniform law on all admitted values.
An arbitrarily biased source and a uniform source can occupy the same wire width.
Let 𝑄be the six-symbol public checksum. Its uncertainty given the recovered value and context is
𝐻(𝑄∣𝑉, 𝐶) = 0.
(12)
Exactly one of the 326 suﬀixes passes for a fixed valid body. Thus 2−30 is the acceptance probability for a uniform independent
suﬀix guess on that body. The checksum is publicly computable. Any claim about accidental transcription errors also needs
a model of which symbols change and how those changes are correlated. [Wuille, 2020]
Proposition 4 (Visible context carries its own information). Let 𝑋be the identity, record property, or other finite
variable being inferred. Let 𝑍be any side information already available to an observer. The context 𝐶= (𝑁, 𝐸, 𝑠) may
depend on 𝑋or 𝑍. For canonical envelope 𝑌,
𝐼(𝑋; 𝑌∣𝑍) = 𝐼(𝑋; 𝐶∣𝑍) + 𝐼(𝑋; 𝑉∣𝐶, 𝑍).
(13)
The envelope and (𝐶, 𝑉) determine one another, so eq. 13 follows by the chain rule. An observer who already knows a fixed
context learns only through the value. When a namespace describes a project or a surface choice correlates with a recipient,
the context itself can convey information. For example, if a sender always uses a voice envelope for an audio handoff and
a Base32 envelope for a written one, the tag reveals which workflow was used even if the value distribution is the same in
both. The public checksum is a function of this visible information. Correlation through persistent identifiers and contextual
metadata is a protocol privacy concern [Cooper et al., 2013].
8.2
Collisions, reserved values, and guesses (BUDGET/bmtg)
Proposition 5 (Collision in an independent source model). For independent draws 𝑉1, 𝑉2 with law 𝑝, write 𝐻2(𝑝) for
order-two Rényi entropy in bits. Then
Pr(𝑉1 = 𝑉2) = ∑
𝑣
𝑝(𝑣)2 = 2−𝐻2(𝑝).
(14)
Corollary 1 (Best guess and pair equality). Write 𝑝max = max𝑣𝑝(𝑣) and 𝐻∞(𝑝) = −log2 𝑝max. The best fixed guess for
one draw succeeds with probability 𝑝max. The pair-equality probability satisfies
𝑝2
max ≤2−𝐻2(𝑝) ≤𝑝max.
(15)
For eq. 15, the lower bound retains the largest squared term and the upper bound uses 𝑝(𝑣)2 ≤𝑝max𝑝(𝑣). A uniform source
on 𝑘values makes both entropy orders log2 𝑘. Among 𝑞independent draws of common law 𝑝, a union bound over pairs gives
(𝑞
2)2−𝐻2(𝑝).
Proposition 6 (Issuance collisions under a PRF assumption). Use one independently and uniformly sampled seed 𝐾.
Let 𝐹𝐾(𝑚) be HMAC-SHA-256 before truncation, and let 𝜖𝐹bound its distinguishing advantage against a random 256-bit
function for the resources of this experiment. Evaluate at most 𝑞distinct admissible frames, allowing a later choice to depend
on earlier responses. Let ℬbe the event that two raw 128-bit prefixes coincide or that any prefix is reserved. Then
Pr
𝐹𝐾
(ℬ) ≤min(1, 𝜖𝐹+ (𝑞
2) + 2𝑞
2128
) .
(16)
In the ideal experiment each newly addressed frame obtains a fresh uniform 256-bit string. Truncating it preserves uniformity
of the first 128 bits. The distinguisher truncates its oracle outputs and reports whether ℬoccurred. The PRF advantage
14

## Page 16

bounds the change in the event probability when HMAC replaces the ideal function. The ideal union bound adds 1/𝑀per
pair and 2/𝑀per queried frame. The fixed field layout makes distinct valid tuples distinct queries Theorem 1. Public HMAC
specifications and security analyses motivate the primitive and the conditional model, with proofs sensitive to construction
and key assumptions [Krawczyk et al., 1997, Bellare, 2006, Koblitz and Menezes, 2013, Gaži et al., 2014].
For exactly 𝑞distinct inputs in the ideal raw model, 1 ≤𝑞≤𝑀, equality among outputs has the exact probability
Pr(a collision) = 1 −
𝑞−1
∏
𝑖=0
(1 −𝑖/𝑀) ≤(𝑞
2)/𝑀.
(17)
At 𝑞= 105, the pair term is about 1.47×10−29 and the reserve term about 5.88×10−34. These quantify events in the ideal raw
experiment. Conditioning independent ideal draws on all avoiding the reserves replaces 𝑀by 𝑀−2 in the collision formula.
Repeating a frame under one seed repeats its value by design. Operational issuance therefore checks the registry and refuses
any reserve or duplicate before enrollment.
Figure 8: Analytic union bound for pair collisions among independent uniform 128-bit outputs before reserve rejection.
Logarithmic axes show the quadratic growth with population. Markers are evaluations of the bound. The separate reserve
term and PRF distinguishing term are stated in the text.
Corollary 2 (Prediction at an unseen frame). Under the same PRF model, choose a frame absent from the oracle
transcript. If the only additional observations are comparisons of up to 𝑎candidate values with that frame’s raw prefix, the
probability of any hit is bounded by
Pr(hit) ≤min(1, 𝜖𝐹+
𝑎
2128 ) .
(18)
The test for eq. 18 needs an oracle call for the target frame as well as those used for the transcript. In the random-function
experiment the target prefix is uniform given prior responses, so 𝑎distinct candidates cover at most 𝑎possible values. A
registry entry or previously observed envelope can reveal a known issued value. Reusing that value is the separate experiment
in Proposition 22. The same code across different surfaces preserves its recoverable scope and value, making those renderings
linkable.
Proposition 7 (Collision and reserve budget by lookup scope). Let 𝑞𝑐bound the distinct framed derivations made
in each scope 𝑐= (𝑁, 𝐸) under the model in Proposition 6. Define failure as a duplicate raw prefix within one scope or any
reserved raw prefix. With 𝑀= 2128,
Pr(failure) ≤min(1, 𝜖𝐹+ ∑𝑐(𝑞𝑐
2 ) + 2 ∑𝑐𝑞𝑐
𝑀
) .
(19)
15

## Page 17

For fixed frame lists with 𝑞𝑐≤𝑀−2 in every scope, the ideal probability of no failure is ∏𝑐∏
𝑞𝑐−1
𝑖=0 (1 −(𝑖+ 2)/𝑀).
After 𝑖distinct admitted raw values in a scope, exactly 𝑖+2 raw values are forbidden for its next independent ideal draw. This
gives the product for fixed lists. The conditional probability is at most (𝑖+ 2)/𝑀for that next query even when its unqueried
frame is chosen from the prior transcript. Sum these probabilities up to each budget to obtain eq. 19 in the ideal experiment.
A single oracle distinguisher tests the complete event to transfer the bound to HMAC. The dictionary key includes namespace
and epoch. Equal raw values across different scopes are different lookup keys.
Table 5: Collision budget for two allocations of the same derivation count. The pair terms count only within-scope pairs and
the reserve term counts every queried frame. These are the ideal terms in eq. 19. The computational term depends on the
derivation resources and key assumptions.
Allocation of 100,000 d
istinct frames
Within-scope pairs
Ideal pair-term bound
Ideal reserve-term bound
One scope of 100,000
4,999,950,000
1.469 × 10−29
5.877 × 10−34
100 scopes of 1,000
each
49,950,000
1.468 × 10−31
5.877 × 10−34
Corollary 3 (Independent random lookup and a fixed roster). Fix an admitted registry with 𝑚distinct scoped
bindings. Draw one value independently and uniformly from the admitted value space at that scope. The probability of
finding a binding is
Pr(binding) =
𝑚
𝑀−2.
(20)
Exactly 𝑚values out of the 𝑀−2 admitted values have entries. A seven-record registry therefore gives a blind hit probability
of about 2.057 × 10−38. This experiment fixes the registry and samples a value independently. The unseen-frame experiment
in eq. 18 fixes a target frame and samples its unobserved output. A copied envelope with a known binding gives that binding
when replayed under the same selected conditions Proposition 22.
8.3
What a registry adds to a code (DICT/zi3b)
For fixed seed and issuance scope 𝐶0 = (𝑁, 𝐸), the raw value is a deterministic function of 𝑈. Consider an identity source
before reserve rejection. The information about that source carried by 𝑉, conditional on the seed and scope, satisfies
𝐼(𝑈; 𝑉∣𝐾, 𝐶0) = 𝐻(𝑉∣𝐾, 𝐶0) ≤min(𝐻(𝑈∣𝐾, 𝐶0), 128) .
(21)
The equality follows from 𝐻(𝑉∣𝑈, 𝐾, 𝐶0) = 0. A fixed key therefore preserves the uncertainty it maps injectively and can
lose information through collisions. Computational unpredictability to a party without the key is measured by a different
experiment.
Now select a validated registry 𝑅and draw 𝑈from its member records. Form 𝑌using the value bound to 𝑈in 𝑅at a
matching context and evaluate successful lookups on this support. The uniqueness checks give
𝐻(𝑈∣𝑌, 𝐶, 𝑅) = 0.
(22)
Proposition 8 (Width of a fixed selected dictionary). A shared dictionary of 𝑗identities admits an injective fixed-width
binary index of length 𝑏exactly when
𝑏≥⌈log2 𝑗⌉.
(23)
The lower bound counts the 2𝑏available words, and an agreed enumeration supplies a matching construction. Seven entries
fit in a three-bit local index when all parties share the same ordered dictionary. CallSigner carries the 128-bit value in explicit
scope, allowing a reader to recover it before selecting a dictionary.
Proposition 9 (Resolution depends on selected data). For the member pairs in eq. 22, a decoder supplied with 𝑅
recovers the record’s UUID. Omitting 𝑅can leave uncertainty: two independently validated registries in the same scope
may bind the same value to different UUIDs. A resolved UUID can likewise have different application titles or relations in
independently admitted graphs.
16

## Page 18

A fixed graph 𝐺contributes the relation content when it contains that UUID. An unknown value produces a registry miss. A
registry member outside 𝐺yields a distinct graph miss. A historical result therefore needs the selected registry digest, graph
digest, and evaluation instant as well as the envelope.
8.4
What a lookup report reveals (LEAK/whyt)
The observation model specifies exactly which artifact or field reaches the recipient. A status flag, returned UUID, full graph,
and copied envelope define different observations. An identity prior weights the candidate records before the recipient receives
the observation. Shannon entropy measures uncertainty. Average conditional min-entropy is the negative logarithm of the
optimal one-guess probability. [Smith, 2009, Dodis et al., 2008]
For a question about a property such as record kind, use the joint distribution of that property and the report. If several UUIDs
with the same kind give different reports, the report retains uncertainty after conditioning on kind. The disclosure calculation
must include that conditional uncertainty. Gain functions extend the analysis to decisions with graded consequences. [Alvim
et al., 2012]
Definition 9 (One-guess probability after a report).
For finite variables 𝑋and 𝑊, write 𝑃guess(𝑋∣𝑊) =
∑𝑤max𝑥Pr(𝑋= 𝑥, 𝑊= 𝑤).
This is the probability of a correct single guess when the guess can depend on 𝑤.
The
corresponding average conditional min-entropy in bits is −log2 𝑃guess(𝑋∣𝑊). Taking 𝑊constant gives the prior one-guess
probability max𝑥Pr(𝑋= 𝑥).
Theorem 3 (What report refinement can reveal).
Fix side information 𝑍= 𝑧of positive probability and write
𝑝𝑧(𝑢) = Pr(𝑈= 𝑢∣𝑍= 𝑧). Observe a deterministic report 𝑂= 𝑓𝑧(𝑈) from a finite catalog. Let 𝐹𝑜be the set of identities
with positive 𝑝𝑧that map to 𝑜, and let 𝑘count the nonempty 𝐹𝑜. Then
𝐼(𝑈; 𝑂∣𝑍= 𝑧) = 𝐻(𝑂∣𝑍= 𝑧),
𝑃guess(𝑈∣𝑂, 𝑍= 𝑧) = ∑
𝑜
max
𝑢∈𝐹𝑜
𝑝𝑧(𝑢),
0 ≤log2
𝑃guess(𝑈∣𝑂, 𝑍= 𝑧)
max𝑢𝑝𝑧(𝑢)
≤log2 𝑘.
(24)
If a public deterministic function merges some report classes, both information and one-guess probability can only decrease.
The deterministic map gives 𝐻(𝑂∣𝑈, 𝑍= 𝑧) = 0. For a given 𝑜, the optimal guess is a member of its class with greatest prior
probability. Multiplying the maximum posterior probability by Pr(𝑂= 𝑜∣𝑍= 𝑧) cancels the normalizer, giving the sum in
eq. 24. The sum contains the greatest prior mass and each of its 𝑘terms is bounded by that mass. Merging classes replaces a
sum of separate maxima by their joint maximum. It also makes the entropy of the merged report at most that of the original
report. Averaging the success probabilities across 𝑧gives the unconditional side-information result. The uniform-catalog
model in Proposition 16 is a special case.
A richer report can refine these classes. If it also yields the canonical UUID on a hit, the hit classes become singletons. If a
separately delivered envelope and a complete selected registry already identify the UUID, its conditional uncertainty is zero by
eq. 22. The same public code infrastructure supports all three observations, so each result should identify what the recipient
actually sees.
For a second deterministic report 𝑇with two outcomes on the same identity, let 𝑚𝑜,𝑏be the largest prior mass 𝑝𝑧(𝑢) in the
part of 𝐹𝑜with 𝑇= 𝑏. Take 𝑚𝑜,𝑏= 0 for an empty part. The exact gain in one-guess success over the first report is
𝑃guess(𝑈∣𝑂, 𝑇, 𝑍= 𝑧) −𝑃guess(𝑈∣𝑂, 𝑍= 𝑧) = ∑
𝑜
min(𝑚𝑜,0, 𝑚𝑜,1).
(25)
The joint report permits a best guess for each part, so each old class contributes the sum of its two maxima. Before refinement,
the same class contributes their maximum. Repeating a flag already determined by the first report gives zero gain. A flag
that splits a class adds the smaller maximum from its two parts. The corresponding Shannon gain is 𝐻(𝑇∣𝑂, 𝑍= 𝑧) by the
chain rule, so the masses of the full parts determine that gain.
To separate the retained fraction from prior mass, take 𝑚candidate identities, of which 𝑠would yield a hit, with 0 < 𝑠< 𝑚.
Assign total probability 𝛼to hits and distribute the mass uniformly within each of the two classes. Write ℎ2(𝛼) = −𝛼log2 𝛼−
(1 −𝛼) log2(1 −𝛼) for binary entropy, with zero terms taken by continuity. The hit/miss flag conveys ℎ2(𝛼) bits. If the report
also shows the UUID on a hit, its information about the identity is ℎ2(𝛼) + 𝛼log2 𝑠. The missed identities remain uniform in
a class of size 𝑚−𝑠, so the latter report leaves (1 −𝛼) log2(𝑚−𝑠) bits of mean uncertainty. A uniform catalog sets 𝛼= 𝑠/𝑚,
and its hit/miss information tends to zero as 𝑠/𝑚tends to zero. A prior with fixed 0 < 𝛼< 1 keeps that information positive
even when hits occupy a vanishing fraction of the catalog.
17

## Page 19

The worked portfolio comparison applies Theorem 3 to two explicit priors and the same selected files tbl. 12.
9
Resolve codes with pinned registries and graphs (REGISTRY)
9.1
What makes a registry snapshot valid? (VALIDATE/ms8n)
Definition 10 (Validated snapshot and bindings). A validated snapshot 𝑆has namespace 𝑁𝑆, epoch 𝐸𝑆, stable version
𝑣𝑆, generation time 𝑔𝑆, expiry time 𝑥𝑆, and records 𝑅𝑆. Each record 𝑟= (𝑈, 𝐿, 𝑉, 𝑇) contains a canonical UUID, a callsign
label, a code value, and a sorted tuple of tags. The projections from 𝑅𝑆to 𝑈, 𝐿, and 𝑉are each injective. The timestamps
are canonical whole-second UTC with 𝑔𝑆< 𝑥𝑆. The registry constructor stores records and lookup indexes with immutable
values.
The wire object has format identifier callsigner-registry and schema version 1.0.0. Callsigns are constrained uppercase
ASCII, and code values are exactly 32 lowercase hex digits for the allowed bytes in Definition 2. Additional properties are
rejected at the document and entry boundaries. tbl. 6 maps each invariant to the stage that can enforce it.
Table 6: Registry validation stages. Each stage consumes validated input from the adjacent stage.
Layer
Check at that boundary
Failure prevented
Byte input
Bounded strict UTF-8 with no BOM
Alternate input encodings and
nonconforming byte streams
Parsing
Unique object keys, finite JSON values,
bounded copied nesting
Ambiguity before structural validation
Schema
JSON Schema 2020-12 types, lengths,
grammars, and closed shapes
Unknown fields and structurally invalid
bindings
Runtime
Exact epoch representation, timestamp
ordering, independent uniqueness of
UUIDs, callsigns, and values
Host-language ambiguities and
conflicting records
Normalization
Stable canonical bytes and optional
digest pin
Drift in selected snapshot content
The parser checks for unique member names during JSON object construction, before later stages can interpret duplicate keys
differently. Structural admission uses the current schema. In Proposition 28, a fast check compiled from that same schema can
certify a valid structure and sends any other case to the full validator, which supplies the rejection. The runtime separately
checks timestamp order, exact epoch representation, and uniqueness across record fields. [Bray, 2017, Wright et al., 2022]
The constructor limits incoming encoded bytes and canonical bytes to 5 MiB independently. It also admits at most 100,000
entries and enforces a depth limit of 16 while isolating JSON values from the caller. A snapshot must satisfy both the entry-
count and byte limits. The parser rejects non-finite numeric extensions and duplicate keys, and construction rejects invalid
Unicode, including surrogate code points.
9.2
How a SHA-256 digest identifies a snapshot (CANON/o6aw)
Definition 11 (Canonical bytes and snapshot identity). For an admitted registry object 𝑋, let 𝐴(𝑋) normalize its
entries by ascending canonical UUID, sort each tag list, and materialize missing tags as an empty list. Let 𝐽serialize that
normalized object to compact UTF-8 JSON with recursively sorted object keys, separators containing no extra whitespace,
and no trailing newline. Define
𝐵(𝑋) = 𝐽(𝐴(𝑋)),
𝐻(𝑋) = SHA256(𝐵(𝑋)).
(26)
The displayed snapshot identifier is lowercase hexadecimal 𝐻(𝑋).
The profile in eq. 26 is defined over the closed CallSigner data model. RFC 8785 specifies a general JSON canonicalization
scheme with its own property sorting and number serialization rules [Rundgren et al., 2020]. CallSigner also sorts application
records and tag lists. Its normalization gives an equivalence relation on admitted inputs.
Proposition 10 (Normalization preserves the selection pin). For two admitted inputs 𝑋, 𝑋′ with the same normalized
data 𝐴(𝑋) = 𝐴(𝑋′), their canonical bytes, pin, scope, freshness predicate, and lookup functions agree.
18

## Page 20

Argument. The deterministic serializer in Definition 11 produces equal bytes for equal normalized inputs, and SHA-256
processes those same bytes. The scope, timestamps, and lookup records are fields of the normalized data. Consequently
whitespace, object-key order, entry order, and tag order are immaterial once syntax and schema admission succeeds. Propo-
sition 10 establishes this direction of the result from normalized data equality.
The reader admits and normalizes the input, then compares the computed digest with the expected pin. Hash naming supplies
the content reference. The channel supplying the pin establishes which content the caller meant to select. A version is useful
for ordering candidate updates. Two snapshots at the same version can still represent different canonical content. [Farrell
et al., 2013]
Definition 12 (Exact lookup in one snapshot). Let 𝐼𝑆(𝑉) index the unique record having code value 𝑉in the validated
snapshot 𝑆. The operation applies when decoding succeeds and (𝑁𝑐, 𝐸𝑐) = (𝑁𝑆, 𝐸𝑆). In that case it returns 𝐼𝑆(𝑉𝑐) if the
value occurs in the index. A decode failure, context mismatch, or missing entry is an explicit lookup error.
The tag 𝑠𝑐affects decoding and its checksum. The index consumes only the recovered value in the admitted scope. Proposition
3 implies that all three canonical surfaces for the same valid scope and value select one record.
The lookup consumes
an immutable snapshot and can be reproduced using the same inputs. tbl. 2 states the distinct inputs needed for keyed
comparison and application decisions.
9.3
Resolve the UUID to a record and its links (RESOLVE/q5mt)
A registry supplies the UUID bound to a scoped value. A separate project graph gives an enrolled UUID a record kind, display
title, and outgoing relations. The four kinds are Project, Task, Document, and Entity. Entity records can represent people,
teams, or other named actors. A graph can cover a subset of the registry and stores the canonical digest of the registry it
uses.
The v1 callsigner-project-graph object has a closed JSON schema. It admits 1 to 10,000 unique record UUIDs, at most
256 outgoing relations per record, and at most 2 MiB of raw UTF-8 and canonical JSON independently. A title is a printable
display string of 1 to 160 Unicode code points without surrounding whitespace. Printability follows the admitting Python
interpreter’s Unicode data, so admission can differ for newly assigned characters. Admission checks that each UUID is enrolled
in the registry, that each relation target has a graph record, and that no relation is repeated within a record. Canonical graph
serialization uses the compact UTF-8 profile in Definition 11, sorts records by UUID and each relation list by relation and
target, and preserves titles exactly. Interpreters that admit the same graph produce the same canonical bytes and SHA-256
digest.
Definition 13 (Project membership and in-scope edges). Let 𝐺(𝑢) denote the typed record keyed by UUID 𝑢in graph
𝐺, and let 𝐸𝐺be its set of directed relation triples. A project 𝑝has a set of direct members given by its outgoing containment
edges.
𝐶𝐺(𝑝) = {𝑢∶(𝑝, contains, 𝑢) ∈𝐸𝐺}.
(27)
Let 𝑃𝐺(𝑢) = {𝑝∶𝑢∈𝐶𝐺(𝑝)} be the projects that contain 𝑢. Every non-project record satisfies 𝑃𝐺(𝑢) ≠∅. For every admitted
non-containment edge (𝑢, 𝑟, 𝑤),
𝑃𝐺(𝑢) ⊆𝑃𝐺(𝑤).
(28)
Each edge also obeys the endpoint kinds in tbl. 7.
Table 7: Admitted relation and endpoint kinds. Both endpoints occur in the graph, and the selected registry enrolls every
graph UUID.
Relation
Admitted source
Admitted target
contains
Project
Task, Document, or Entity
uses
Task
Document
assigned-to
Task
Entity
authored-by
Document
Entity
The directed triples follow the source, relation, and target structure used in Web Linking [Nottingham, 2017]. An authored-by
relation records an attribution claim, comparable to the role of attribution in PROV-DM [Moreau and Missier, 2013].
Proposition 11 (Closure of a project's direct roster). If 𝑢∈𝐶𝐺(𝑝) and 𝑢has an outgoing relation to 𝑤, then 𝑤∈𝐶𝐺(𝑝).
19

## Page 21

Argument. A member of a direct roster is a task, document, or entity, so its outgoing edges are non-containment edges by
tbl. 7. Apply eq. 28 to 𝑝∈𝑃𝐺(𝑢) to conclude 𝑝∈𝑃𝐺(𝑤). When projects share a record, each containing project includes the
targets of that record’s outgoing relations.
Pinned lookup of typed records. Choose a registry 𝑆and graph 𝐺by their separate canonical SHA-256 digests. Validate
their binding and select the instant 𝑡for registry freshness. Let id extract the UUID from a registry binding and expand𝑆
perform the exact lookup in Definition 12. Under the admitted pair, resolve an envelope 𝑐by joining on the returned UUID.
resolve𝑆,𝐺,𝑡(𝑐) = 𝐺(id(expand𝑆(𝑐))) .
(29)
Definition 14 (Admission of a selected registry and graph). Write ℎ𝑆, ℎ𝐺for the caller-selected digests and 𝐻𝑆, 𝐻𝐺
for the digests calculated over the admitted canonical data. Let registry(𝐺) denote the stored registry digest in the graph.
The CLI requires
𝐻𝑆= ℎ𝑆,
𝐻𝐺= ℎ𝐺,
registry(𝐺) = 𝐻𝑆,
Fresh(𝑆, 𝑡).
(30)
Graph validation also requires unique UUID keys enrolled in 𝑆and the endpoint and membership rules in Definition 13.
The composition in eq. 29 is defined only when both lookups succeed. The CLI reports an error for an undefined lookup. A
project lookup returns the project and its direct member records with their outgoing relations. A task, document, or entity
lookup returns that record and its outgoing relations. The library checks freshness separately from its deterministic lookup.
Applications can evaluate it at the instant selected for their workflow.
Proposition 12 (Surface-invariant project resolution). For fixed admitted 𝑆, 𝐺, and 𝑡, two valid envelopes with the
same namespace, epoch, and raw value both fail resolution or select the same typed record. For a project record, they also
select the same typed member roster.
Argument. By Proposition 3, both decoders recover the same raw value. The scoped registry key is the same, so the lookups
have the same outcome. If both lookups succeed, the unique graph record and its containment edges determine the result.
9.4
Bind a citation to an exact document revision (CITATION/g9qb)
A Document UUID can identify a work or an edition according to the application’s enrollment policy.
The application
associates bibliographic metadata, such as a DOI or edition, with that UUID and records individual citation occurrences.
CiTO distinguishes a reference made in a citing work from the cited bibliographic resource and gives a vocabulary for citation
purposes [Shotton, 2010].
Definition 15 (Document identity and citation occurrence).
For an application that tracks references, let 𝑂=
(𝑑, 𝑎, 𝑢, ℓ, 𝑟) record a citing document UUID 𝑑, local citing anchor 𝑎, cited document UUID 𝑢, cited locator ℓ, and purpose 𝑟.
The source projection sends the occurrence to its target identity.
𝜋source(𝑑, 𝑎, 𝑢, ℓ, 𝑟) = 𝑢.
(31)
An application can bind each locator to a document revision when it requires edition-specific references.
Several occurrences can refer to the same Document UUID and reuse its envelope in the same scope. A publication workflow
can require both cited and citing documents to be known inputs of a selected task 𝑞. Define that task’s document dependencies
by its outgoing uses relations.
𝑈𝐺(𝑞) = {𝑢∶(𝑞, uses, 𝑢) ∈𝐸𝐺}.
(32)
For this policy, resolve the task and both documents under the same selected pair and check 𝑞∈𝐶𝐺(𝑝) and {𝑑, 𝑢} ⊆𝑈𝐺(𝑞) for
the focal project 𝑝. The graph and registry pins select the identity and relation assertions. To verify a quotation in specified
revisions, the application compares the digest of each document’s bytes with its expected revision digest, locates the specified
passages, and compares the quoted text. These checks establish separate evidence about the selected document bytes and the
occurrence in those bytes.
20

## Page 22

9.5
When a registry expires or can be replaced (FRESH/g9zk)
Definition 16 (Freshness at an explicit instant). For an explicitly timezone-aware UTC instant 𝑡, the validity interval
is left-closed and right-open.
Fresh(𝑆, 𝑡) ⟺𝑔𝑆≤𝑡< 𝑥𝑆.
(33)
The CLI requires both the selected digest and a time satisfying eq. 33 before expansion. The library exposes the time check
separately from the lookup in Definition 12.
Definition 17 (Local update admissibility). Compare two validated snapshots 𝑆0 and 𝑆1 from the same namespace.
Equality of their canonical bytes is an admitted no-op. Otherwise, write 𝑣𝑖for the stable version’s numeric triple and let 𝑀𝑖
map an identity to its complete record. Use graph(𝑀𝑖) for the set of identity-record pairs in that map. Admit the candidate
exactly when
𝑣1 >lex 𝑣0,
𝐸1 ≥𝐸0,
𝑔1 ≥𝑔0,
𝐸1 = 𝐸0 ⟹graph(𝑀0) ⊆graph(𝑀1).
(34)
The inclusion is non-strict. Metadata-only changes are allowed at the same epoch under the stated constraints. The candidate’s
expiry must satisfy its own snapshot interval. This predicate imposes no monotonicity on expiry. Use Definition 16 to check
the candidate at a particular time.
fig. 9 illustrates the decisions in eq. 34 and the separate no-op case.
Figure 9: Local registry update decision. Same-epoch updates retain all existing bindings. Higher epochs can replace the
active record set under the same namespace and monotone version, epoch, and generation constraints.
Proposition 13 (Preservation of existing bindings). Every record in an accepted snapshot remains the same in each
later snapshot reached by a chain of admitted updates within one epoch.
Argument. A no-op retains the same map. Every nonidentical same-epoch update includes the base map’s identity-record
pairs in the candidate map, by Definition 17. Each map has a unique record for each identity by Definition 10. Inclusion
21

## Page 23

therefore preserves the whole record, including callsign, value, and tags. Transitivity gives the result for a chain. An epoch
increase removes the inclusion condition, and Definition 12 requires an envelope with the selected snapshot’s epoch.
The stated transition relation is relative to the pair the caller supplies. The consumer chooses a trusted base when it uses
that predicate to evaluate a candidate. The Update Framework’s signed roles, version and expiry metadata, and length and
hash checks illustrate the additional decisions made by a distribution authority [The Update Framework, 2026]. CallSigner
consumes the selected pair for a local comparison and consumes the selected pin for a local content check.
10
Choose which records to share (PORTFOLIO)
The Field team needs the landing inspection. Start with the INSPECT task and follow its links to the checklist and the
assigned team. The Field copy keeps those records and the Harbor project record. The other three records stay in the full
copy. fig. 10 shows how the four retained records fit together.
Figure 10: Starting with Inspect the landing keeps two records it links to, the Field checklist and Field team. The Harbor
project record lists the retained members. The guide, its publication task, and the Review desk stay in the full copy. The
Field paired files carry four graph records and four registry entries, compared with seven of each in the full files.
A smaller graph can go with either the full registry or a registry restricted to the same records. With the full registry, readers
can still get a UUID and callsign for a task outside the smaller graph. fig. 3 compares that result with the Field paired files.
Use the expected digests for each pair and one evaluation time when you compare the same code across file sets.
10.1
Which dependencies must a handoff keep? (CLOSURE/yuyt)
Definition 18 (Callsign portfolio). Fix an admitted registry and graph pair 𝑆, 𝐺at evaluation time 𝑡as in Definition 14.
Choose a focal project 𝑝and a set 𝐴⊆𝐶𝐺(𝑝) of requested direct members. A callsign portfolio for 𝑝supplies a separately
selected snapshot pair carrying 𝑝, the requested members, and every target reached by following their non-containment edges.
Its project edges name exactly that retained roster. The pair, its two expected digests, and the selected evaluation time
identify the resolution context. An envelope still has the scope and meaning given in Definition 6.
For a direct member 𝑢, let 𝐷𝐺(𝑢) be its set of outgoing targets by uses, assigned-to, and authored-by. Every such target lies
in the same roster by Proposition 11. Compute the retained member set 𝐿𝐺(𝐴) by ascending iteration inside 𝐶𝐺(𝑝).
22

## Page 24

𝑋0 = 𝐴,
𝑋𝑘+1 = 𝑋𝑘∪⋃
𝑢∈𝑋𝑘
𝐷𝐺(𝑢),
𝐿𝐺(𝐴) = ⋃
𝑘≥0
𝑋𝑘.
(35)
Theorem 4 (Least roster preserving every outgoing member relation). The iteration in eq. 35 stabilizes after at most
min(2, |𝐶𝐺(𝑝)| −|𝐴|) strict growth steps. Its result is the unique least roster that contains 𝐴and preserves every outgoing
relation from each retained member. Each admitted portfolio with only the focal project and those preservation rules must
include every member of 𝐿𝐺(𝐴).
Each strict step adds at least one roster member. The types in tbl. 7 bound dependency paths separately. Assign ranks two,
one, and zero to tasks, documents, and entities. Each non-containment edge lowers rank, so a path of two edges reaches the
end of any dependency chain. Stabilization gives closure under 𝐷𝐺. If a set 𝐵contains 𝐴and every outgoing target of each
of its members, induction gives 𝑋𝑘⊆𝐵for every 𝑘, so 𝐿𝐺(𝐴) ⊆𝐵. Theorem 4 is a finite instance of monotone fixed-point
reasoning [Tarski, 1955]. Its scope is the policy of retaining all outgoing member relations.
Proposition 14 (Composition of requests in a fixed project). For requests 𝐴, 𝐵⊆𝐶𝐺(𝑝) evaluated against the same
graph,
𝐿𝐺(𝐴∪𝐵) = 𝐿𝐺(𝐴) ∪𝐿𝐺(𝐵),
𝐴⊆𝐵⟹𝐿𝐺(𝐴) ⊆𝐿𝐺(𝐵),
𝐿𝐺(𝐿𝐺(𝐴)) = 𝐿𝐺(𝐴).
(36)
The union of two target-closed sets is target-closed, so it contains the least closure for the combined request. Conversely,
that least closure is closed and contains both requests separately, so it contains both individual closures. The union identity
implies monotonicity, and closure applied to an already closed roster gives the same roster. Proposition 14 governs the retained
member sets. Each packaged pair still needs its own validated bytes and selected pins.
10.2
Share a smaller graph with a full or smaller registry (SELECT/u3gu)
Keep 𝑝as a Project record and replace its contains edges with exactly 𝐿𝐺(𝐴). Copy the retained members with all their
outgoing edges. Their original types and titles remain, and the focal project contains every surviving dependency target. Here
are two ways to pair that reduced graph with a registry.
• Graph-only. Keep the full registry 𝑆and its pin. Deliver the reduced graph with its own pin and with the same bound
registry digest.
• Paired. Select a registry containing just 𝑝and the retained members. Keep their original records, namespace, and
epoch. Bind the reduced graph to that registry’s canonical digest and select both pins. A strict subset at the same epoch
fails the inclusion condition in eq. 34. This separately provisioned inventory is an explicit selection under Definition 14.
Proposition 15 (Preservation and stage of absence). Consider an envelope 𝑐for an identity 𝑢in the original registry
with the admitted scope. Keep the selected time and admission conditions fixed. In either portfolio mode, if 𝑢∈𝐿𝐺(𝐴), then
project resolution returns the same member and outgoing relations as the full pair. If 𝑢= 𝑝, it returns that project with
the selected direct roster. For any omitted 𝑢, graph-only resolution finds a registry binding and lacks a graph record. Paired
resolution lacks a registry binding. Write Dom𝑈for the successful UUIDs under probes of the original enrolled values at the
selected time. Both modes have the same successful project domain.
Dom𝑈(graph only) = Dom𝑈(paired) = {𝑝} ∪𝐿𝐺(𝐴).
(37)
The registry entries for shared identities retain their original values, callsigns, and UUIDs, so the same envelopes keep resolving.
In the graph-only case, the registry can also return the UUID for an omitted graph record. In the paired case, the delivered
registry already restricts which values have bindings. Both cases follow from the partial join in eq. 29. Pin and freshness
checks precede those cell outcomes. A recipient who already holds the full registry can still consult its earlier copy. Proposition
15
To construct the selection in Python, admit the source files with Registry.from_json and ProjectGraph.from_json using
their expected canonical digests. Get the direct roster from graph.members(project_id) and follow the outgoing relations
from the requested UUIDs to compute the closure. Use ProjectRecord.to_dict() to build the reduced graph and narrow
the project record’s contains links. For a paired view, parse the source registry’s to_json() into a mapping, filter entries
to the project and retained member UUIDs, and pass that mapping to Registry.from_dict. Admit the reduced graph with
ProjectGraph.from_dict, using the chosen registry and placing its sha256 in the graph mapping’s registry_sha256 field.
Each admitted object’s to_json() and sha256 give the canonical snapshot bytes and pin for distribution.
23

## Page 25

The application chooses the requested UUIDs and assembles the selected mappings. The installed package validates and
resolves admitted snapshots. The source repository includes examples/_common/projection.py to demonstrate closure and
packaging for its worked examples.
10.3
What lookup status flags reveal (FLAGS/mih7)
A retained-record count describes the file. A disclosure estimate also needs the candidate catalog, the prior, and the fields
a recipient actually sees. Here a public catalog has 𝑚UUIDs and 𝑈is drawn uniformly. The experiment holds the selected
pairs and instant fixed and tests the canonical envelope for 𝑈. The observer knows the catalog, views, and report rule. The
observed data consists of the outcome 𝑂alone.
Proposition 16 (Information of a deterministic report on a uniform catalog). Partition the 𝑚candidates into
nonempty classes whose members give the same report 𝑂. If 𝑛𝑜is the size of the class for report 𝑜, then
𝐼(𝑈; 𝑂) = log2 𝑚−1
𝑚∑
𝑜
𝑛𝑜log2 𝑛𝑜,
𝑃max(𝑈∣𝑂) = |im(𝑂)|
𝑚
.
(38)
Here 𝑃max(𝑈∣𝑂) is the mean success probability of an optimal single guess after observing the report.
The posterior is uniform within each class, which occurs with probability 𝑛𝑜/𝑚. Its conditional entropy is log2 𝑛𝑜and its
optimal one-guess probability is 1/𝑛𝑜. Averaging yields eq. 38. Shannon entropy measures mean information, and the success
probability addresses a separate guessing objective [Shannon, 1948, Smith, 2009].
For a binary report, record a hit for typed resolution and group all failure stages under a common miss. If a view resolves 𝑠
of 𝑚candidates, the possible classes have sizes 𝑠and 𝑚−𝑠. Omit empty classes. Multiple views give a report vector for the
same draw, with one class for each observed vector.
Proposition 17 (Marginal information from a second view). For two reports 𝑂1 and 𝑂2 computed on the same draw
𝑈,
𝐼(𝑈; 𝑂1, 𝑂2) = 𝐼(𝑈; 𝑂1) + 𝐼(𝑈; 𝑂2 ∣𝑂1).
(39)
The mutual-information chain rule gives eq. 39. Report order changes the marginal contribution and leaves the joint informa-
tion unchanged.
A report that includes the UUID on typed success produces a singleton per hit. With one common marker for all failures,
the misses form one class. When the observer knows the complete catalog and exactly one UUID can miss, even that marker
identifies the UUID. A registry-only result that includes a UUID is a different observation and belongs in the report rule if
the observer sees it.
The calculation describes the chosen observation. A recipient who also holds a full registry can resolve the bindings retained
there. Comparing portfolios can link shared UUIDs and code values in their common scope. Application policy governs
delivery and any further access [Saltzer and Schroeder, 1975, Saltzer et al., 1984].
10.4
Export the same lookups across several views (EXPORT/56b5)
One export evaluates ordered, labeled envelopes across ordered registry and graph pairs at the same UTC instant. The title
and labels describe the operator’s selection. The envelope and selected pair determine each lookup. Scope is checked before
registry membership, and a registry hit supplies the UUID for graph lookup. The cell reports a typed result, a registry-only
result, a registry miss, or a scope mismatch tbl. 19. Inspect typed cells for relations and join them by UUID.
Write selection.json with format set to callsigner-portfolio-export-input-v1, a display title, and an at value in
whole-second UTC. Put the ordered queries in rows with label and code. Give each ordered entry in columns a label, the
registry and graph file paths, and their expected canonical registry_sha256 and graph_sha256 pins. The export admits
each pair against its pins and registry binding, checks freshness at at, and validates the query envelopes before writing the
JSON and PNG. Use a new output directory.
callsigner portfolio export selection.json \
--output-dir comparison > comparison-receipt.json
24

## Page 26

The Python entry point is callsigner.portfolio.build_export. Pass the admitted snapshots as ExportColumn objects,
the labeled envelopes as ExportRow objects, and the title and explicit UTC time. The builder returns the JSON and PNG
bytes and their digests. See docs/portfolio-export.md in the source repository for the complete input syntax and display
limits.
Definition 19 (Structured portfolio export). Let 𝑥= (𝑄, 𝐶, 𝑡, 𝑎, 𝜌) comprise the ordered queries 𝑄, the ordered admitted
pairs 𝐶, the evaluation instant 𝑡, the presentation annotations 𝑎, and the renderer profile 𝜌. The export evaluates the ordered
cell matrix 𝑀𝑡(𝑄, 𝐶) and emits canonical JSON bytes 𝐽and portable image bytes 𝑃. The JSON carries the full envelopes
and cells, the selected registry and graph digests, the evaluation instant, and the image profile, dimensions, and digest.
Use 𝐻for SHA-256 and 𝐽png for the digest in the parsed JSON’s png.sha256 field. The exporter records
𝐽png = 𝐻(𝑃).
(40)
Definition 20 (Visible fields of a portfolio plate). For admitted JSON 𝐽, define 𝜋(𝐽) to retain the output title and
UTC instant, the ordered row and column labels and scopes, row surface tags, and each cell’s status and available callsign
and kind. The profile determines how those fields become a grid. Full query envelopes, graph titles, relation targets, UUIDs,
and snapshot digests remain in the structured evidence.
The rendered bytes obey 𝑃= 𝜌(𝜋(𝐽)). The profile fixes bitmap glyphs, palette, tiling, scanline encoding, and the PNG chunk
sequence. Stored DEFLATE blocks fix the compression representation [World Wide Web Consortium, 2025, Deutsch, 1996].
Proposition 18 (Byte-level replay under fixed inputs). For fixed 𝑥as defined in Definition 19, the exporter returns the
same ordered cells and pair (𝐽, 𝑃) on repeat evaluation. A replay can select file paths or input JSON whitespace that differ
from the original as long as they lead to the same admitted selection.
To establish Proposition 18, apply the deterministic partial join in eq. 29 to each admitted column, in input order. The
renderer receives Definition 20. Canonical serialization then records the full result and the digest in eq. 40. File paths locate
the selected inputs and are absent from the output JSON. Repeating the digest computation over an image re-encoded by
another program can yield a different value even when its pixels are equal.
10.5
Details the PNG leaves out (IMAGE/6s71)
Proposition 19 (One image can summarize different valid reports). For the fixed v1 renderer, there exist admitted
inputs 𝑥0, 𝑥1 with distinct structured outputs 𝐽0 ≠𝐽1 and byte-identical images 𝑃0 = 𝑃1. Image byte equality therefore leaves
some differences in the selected graph and the resolved records undetermined.
For a typed probe, make a second valid graph by changing the returned record’s title and selecting the new graph digest. Keep
the selected registry, query, evaluation instant, and presentation annotations fixed. The structured result records the title and
graph pin. The fields in Definition 20 stay equal, so the image bytes agree. The worked example gives a concrete pair.
Theorem 5 (Information retained by the image projection). Let 𝑋be a fact about the selected inputs, and let 𝑊
be background information available to the same observer with either artifact. For a finite experiment of admitted exports at
the fixed profile, let 𝑃guess denote optimal mean success on one guess given the stated observations. Then
𝐼(𝑋; 𝐽∣𝑊) −𝐼(𝑋; 𝑃∣𝑊) = 𝐼(𝑋; 𝐽∣𝑃, 𝑊)
≥0,
𝑃guess(𝑋∣𝑃, 𝑊) ≤𝑃guess(𝑋∣𝐽, 𝑊).
(41)
Because 𝑃is determined by 𝐽, the chain rule gives 𝐼(𝑋; 𝐽, 𝑃∣𝑊) = 𝐼(𝑋; 𝐽∣𝑊). Expanding that same joint quantity in the
reverse order gives eq. 41. An observer with 𝐽can compute 𝑃and apply any decision rule available to an image reader. This
is a deterministic case of comparison by postprocessing, as in Blackwell’s comparison of experiments [Blackwell, 1953]. The
conclusion depends on the property and the shared background. Holding a registry, graph, or trusted selection manifest can
change what the reader already knows.
10.6
Verify file digests and replay the lookups (DIGEST/dyc3)
Definition 21 (Artifact identity and replay agreement). Let 𝑑𝐽, 𝑑𝑃be expected SHA-256 digests from an authority
trusted by the application for this handoff. After admitting the received JSON to the output model, retrieve its recorded
image digest 𝐽png. A two-file byte check and a deterministic replay comparison are
25

## Page 27

BytesOK(𝐽, 𝑃; 𝑑𝐽, 𝑑𝑃) ⟺𝐻(𝐽) = 𝑑𝐽∧𝐻(𝑃) = 𝑑𝑃
∧𝐽png = 𝑑𝑃,
ReplayOK(𝑥; 𝐽, 𝑃) ⟺(̂𝐽(𝑥),̂ 𝑃(𝑥)) = (𝐽, 𝑃).
(42)
Here (̂𝐽(𝑥),̂ 𝑃(𝑥)) is a local re-evaluation under the chosen profile and independently admitted inputs.
The two-file check in eq. 42 identifies exact artifacts relative to trusted expected digests, using the fixed-reference interpretation
in Definition 22. A trusted JSON digest also commits transitively to the PNG through the embedded image digest. An
independently supplied PNG digest makes an additional consistency check available to the recipient.
If the same source
chooses the files and the expected digests, checking their agreement establishes internal consistency. Replay adds agreement
with the selected local inputs and implementation. For a claim about who produced the bytes, which process actually ran, or
when it ran, the application supplies separately authenticated evidence.
Use the export receipt’s metadata_sha256 and png_sha256 for distribution through a trusted channel. To verify a received
directory with the two expected digests, run the following command. The Python equivalent is callsigner.portfolio.ver
ify_export, which takes both artifacts as bytes and both expected digests.
callsigner portfolio verify received \
--metadata-sha256 "$EXPECTED_METADATA_SHA256" \
--png-sha256 "$EXPECTED_PNG_SHA256"
The verification checks the exact bytes and JSON-to-PNG binding and reports both digests and layout counts. To replay
lookups, run the export into a fresh directory using the approved specification, canonical snapshots, pins, and evaluation
instant. Compare the complete JSON and PNG bytes with the received pair. Use the structured JSON to inspect the results
and the inputs they identify.
The provenance data model distinguishes entities used or generated by an activity from agents responsible for it [Moreau and
Missier, 2013]. Signed materials-and-products records in in-toto illustrate how a separately trusted policy can authenticate
claims about software build steps [Torres-Arias et al., 2019]. A deployment can adopt its own authority model for the report
and snapshots. The local portfolio output supplies the data and digest inputs to that policy, while Definition 23 describes
how a trusted publisher can authenticate the selected statement.
10.7
Compare the Field and Review files (HANDOFF/ochd)
Worked example. The Harbor coordinator starts from the Full roster in tbl. 16. Both recipients can use the same HARBOR
project envelope in harbor/7. Field and Review are the handoff names. FIELD and REVIEW are callsigns for entity records
inside the roster.
Start the Field request with INSPECT. Its task links add CHECKLIST and FIELD. CHECKLIST credits the same team, so
every one of those links has a target in the resulting handoff. Start Review with PUBLISH. That task uses both CHECK-
LIST and GUIDE and points to REVIEW for assignment. The GUIDE authorship link also points to REVIEW. Following
CHECKLIST’s authorship link adds FIELD to Review. Both portfolios retain HARBOR as the focal project and preserve
those outgoing relations.
fig. 11 compares the Full baseline with both packaged variants of Field and Review. The rosters intersect at CHECKLIST
and FIELD. Including HARBOR, the two reduced graphs share three UUIDs and three directed edges. The union of their
rosters is the full six-member roster, as in eq. 36.
Table 8: Sample results across views. Graph-only and paired modes agree on successful records and returned rosters. For
each miss, the mode determines whether failure occurs at registry lookup or graph lookup. Work relationships are assertions
in the selected records.
Probe
Full resolution
Field resolution
Review resolution
HARBOR
Six direct members
INSPECT, CHECKLIST,
FIELD
PUBLISH, CHECKLIST,
GUIDE, FIELD, REVIEW
INSPECT
Checklist and field
assignment
Same as Full
Miss
PUBLISH
Two documents and review
assignment
Miss
Same as Full
CHECKLIST
Author link to FIELD
Same as Full
Same as Full
26

## Page 28

Figure 11: The matrix probes seven Harbor callsigns against five pinned pairs at 2026-11-17T12:00:00Z. Field and Review
retain the same typed roster in both packaging modes. In each graph-only column, omitted records still yield UUID bindings.
In each paired column, those probes miss the registry. Full has seven records and thirteen edges, Field has four and six, and
Review has six and ten. Edge counts include containment. All three surfaces agree.
27

## Page 29

The replay probes all 21 envelopes against each of the five file pairs. It returns 21 typed results for Full, 12 for each Field pair,
and 18 for each Review pair. Those totals count distinct envelope inputs across the three surfaces. tbl. 9 gives the canonical
byte lengths of the selected files.
Table 9: Canonically serialized data for each selected pair. The graph copies for a given roster use different registry digests
of the same width, yielding equal byte lengths. The sum covers the two data files. Transport and envelope widths follow
separate accounting.
Selected pair
Registry bytes
Graph bytes
Sum
Full
1,190
1,888
3,078
Field, graph-only
1,190
1,047
2,237
Field, paired
761
1,047
1,808
Review, graph-only
1,190
1,559
2,749
Review, paired
1,046
1,559
2,605
Replay the example from the source checkout with CallSigner installed. The frozen summary is in examples/portfolios/
results.json. The replay script uses the source repository’s projection helper to assemble the selected views. Its optional
--emit writes the snapshot pairs and pins to a new directory for use with the installed commands.
python examples/portfolios/replay.py --check
Disclosure in the reported outcomes. Apply eq. 38 to a uniform draw over the seven Harbor UUIDs at the fixture instant.
The observer sees a typed hit or a common miss and knows the complete seven-UUID catalog. Full gives constant success.
Field splits the catalog into four hits and three misses, and Review splits it into six hits and one miss. Observing both flags
for the same identity gives three classes of sizes three, one, and three, corresponding to success in both views, Field only, and
Review only. The joint report yields 1.449 bits under this model.
Figure 12: Blocks group equally likely Harbor identities that give the same report. Full gives one class of seven and 0 bits.
Field gives classes of four and three and 0.985 bits. Review gives classes of six and one and 0.592 bits. The two flags for the
same UUID give classes of three, one, and three and 1.449 bits. Each failure stage maps to the same miss. The one-guess
column gives the mean success probability.
By eq. 39, Review adds 0.464 bits after Field, and Field adds 0.857 bits after Review. The sum of the separate reports’
information exceeds the joint result by 0.128 bits.
If the report instead reveals a UUID on success and a common marker on failure, each hit forms its own singleton. The misses
28

## Page 30

remain one class. tbl. 10 shows the result. With the assumed complete catalog, a single possible miss identifies its UUID.
Review therefore gives as much identity information as Full for this richer report, even though its file has one fewer record.
Table 10: Identity-on-success reports and one common failure marker under the uniform seven-UUID experiment. Best success
averages over reports. The Review miss is a singleton because INSPECT is the only candidate outside that view.
Report source
Class sizes
Mutual information (bits)
Best success in one guess
Full
Seven singletons
2.807
7/7
Field
Four singletons and one
class of three
2.128
5/7
Review
Seven singletons
2.807
7/7
A recipient who has the full registry can resolve all seven original bindings, including the three outside Field.
Equal images with different structured results. Consider a one-row export at the Harbor fixture instant with title FIE
LD CHECKLIST EVIDENCE, column label FULL, and the Base32 CHECKLIST envelope in a row labeled CHECKLIST. Select the
full Harbor registry and graph. Change just the graph record title from Field checklist to Field checklist (revision
two), validate the graph, and select its new digest. The displayed callsign, kind, status, scope, and annotations are identical.
The title and graph pin differ in the canonical JSON. The equal 𝜋(𝐽) values render identical PNG bytes. tbl. 11 records digest
prefixes from these two exports.
Table 11: A concrete non-invertibility witness at 2026-11-17T12:00:00Z. Both PNGs have dimensions 832 × 334 pixels. The
comparison checks equality of complete bytes. Digest prefixes serve as short labels. The graph title is snapshot metadata
about a Document record. Verification of a corresponding document revision consumes its own evidence, as in Proposition 24.
Selected graph title
Graph digest prefix
Export JSON digest prefix
PNG digest prefix
Field checklist
3e9577aa550a
47a301bc3ed0
44a0f6257da3
Field checklist (revision two)
2cce1fab0c46
b22f2b7e28df
44a0f6257da3
For a fair draw between the two graph titles in tbl. 11, with identical background in both cases, the structured report identifies
the title and carries one bit about it. The PNG is the same in either case and carries zero bits about that draw.
The same reports under different priors. The same portfolio files can disclose different amounts under different priors.
Use the seven Harbor candidates and binary hit/miss reports in fig. 12. As a hypothetical inspection-heavy prior, assign
INSPECT probability 13/20, CHECKLIST 2/20, and each of the five other identities 1/20.
Field then reports hit with
probability 17/20, Review reports hit with probability 7/20, and their joint report classes have masses 4/20, 13/20, 3/20.
Within each class the best guess depends on its heaviest member. fig. 13 shows both disclosure measures under the two priors.
Table 12: Exact one-guess success and rounded Shannon information for the same Harbor binary outcome classes under two
declared priors. Full returns a constant hit. Under a uniform prior Field carries more Shannon information than Review.
Under the inspection-heavy prior Review carries more. The observer receives outcome flags only, as in fig. 12.
Binary report
Uniform information
(bits)
Uniform best guess
Inspection-heavy infor
mation (bits)
Inspection-heavy best g
uess
Full
0.000
1/7
0.000
13/20
Field
0.985
2/7
0.610
14/20
Review
0.592
2/7
0.934
15/20
Field and Review
1.449
3/7
1.279
16/20
11
Separate checks for codes, files, and senders (TRUST)
Begin by asking which claim the application needs to support. A canonical decode establishes the envelope’s spelling and
scoped value. A seed holder can reproduce the keyed value, and a snapshot reader can check membership in selected data.
Publisher attestation and a live proof of key possession answer further questions about the authority for the selected bytes
and participation in a fresh exchange. The application supplies those checks under its own policy. [Saltzer and Schroeder,
1975, Saltzer et al., 1984]
29

## Page 31

Figure 13: Field and Review switch order in Shannon information under the two declared priors. Field yields more bits
under a uniform draw. Review yields more under the inspection-heavy prior. The right panel gives optimal one-guess success
probabilities. Both panels use the same Harbor lookup flags.
Table 13: Evidence and its source of authority. The first five rows describe checks on codec, snapshot, or export artifacts. The
last two describe independent application-layer evidence.
Evidence
Checked material
Claim supported on success
Bech32m-derived checksum
Scoped envelope and recovered value
The spelling, value, and public suﬀix
agree
Truncated HMAC-SHA-256
Seed and exact namespace, epoch, and
UUID frame
This seed reproduces the decoded value
for the stated tuple
Selected snapshot lookup
Registry pin, scope, value, and as-of
time
The selected registry admits this
binding at the specified instant
Bound graph lookup
Both selected pins, registry cross-pin,
and UUID
The binding has this record and these
declared relations in the selected graph
Exact PNG digest
Complete PNG byte stream and a
trusted digest
The selected portable image bytes
match
External publisher signature
Canonical signed bytes, signature, and
authorized verification key
The key authenticated the selected
statement
External fresh response
Outstanding challenge, context,
response, and authorized key
The responding party demonstrates
possession for the bound exchange
11.1
Keyed derivation and linkable codes (LINKAGE/3tmc)
The fixed domain bytes name the derivation operation. The namespace length, fixed-width epoch, and fixed-width UUID
make the input boundaries unambiguous Theorem 1. Separation between uses of a shared seed requires each protocol to
reserve a disjoint message domain. A namespace and epoch partition inputs; the seed’s holder can evaluate the whole keyed
function. The 32-byte seed format specifies width. Entropy depends on how those bytes were generated [Eastlake et al., 2005].
Public fixture seeds are suitable for reproduction. Deployment seeds require protected generation, storage, and recovery.
Let 𝐻be SHA-256 and 𝐾0 the 32-byte CallSigner seed padded with 32 zero bytes to the hash block size. Before truncation,
HMAC computes
𝐹𝐾(𝑚) = 𝐻((𝐾0 ⊕opad) ‖ 𝐻((𝐾0 ⊕ipad) ‖ 𝑚)),
30

## Page 32

where ipad and opad repeat the octets 36 and 5c in hexadecimal, respectively. The pads distinguish the inner and outer
applications of 𝐻. The CallSigner operation tag lives inside 𝑚and identifies the derivation input domain. The implementation
takes the first 128 bits of 𝐹𝐾(𝑚). HMAC PRF analyses impose assumptions on the underlying compression function and
account for resources such as running time, oracle queries, and message blocks. [Krawczyk et al., 1997, Bellare et al., 1996,
Bellare, 2006, Gaži et al., 2014]
The PRF experiment in Proposition 6 conditions the claim on a uniformly sampled secret seed and a bounded observer. The
modeled observer can see public scopes and prior outputs on chosen frames, and can choose later frames from that transcript.
It can compute public syntax and checksums. The model assumes the seed stays secret and limits observations to the specified
interface. A fixed key and frame evaluate deterministically. The ideal experiment draws independent uniform values only at
distinct frames, and the real experiment inherits the event bound up to 𝜖𝐹for the total test resources. The public known-
answer tests establish agreement on bytes. The computational term comes from the cryptographic assumptions. [Bellare,
2006, Gaži et al., 2014, Koblitz and Menezes, 2013]
For one seed shared across lookup scopes, count distinct framed evaluations across those scopes together when budgeting
the PRF experiment. The collision check counts within-scope pairs, and the reserve check counts all distinct draws eq. 19.
Splitting a fixed workload among scopes reduces the number of pairs that share a lookup key space. The same oracle and its
aggregate budget still apply. With separately and independently sampled uniform seeds 𝐾𝑗, a hybrid can replace one seed’s
oracle at a time. The resulting distinguishing term is at most the sum of the per-key advantages for those hybrids, capped at
one. Include evaluations under different seeds in the same ideal pair count whenever the application would enroll them in the
same lookup scope.
The ideal prefix width and seed quality enter different parts of the analysis. If auxiliary information gives every candidate
seed conditional probability at most 2−ℎ, a list of 𝑔distinct candidate seeds based only on that information covers probability
at most min(1, 𝑔2−ℎ). That bound concerns the seed distribution given the specified information. The fresh-prefix bound
in eq. 18 instead concerns a query to the modeled keyed function. Key disclosure gives the holder direct evaluation across
all scopes sharing that seed. Independently protected seeds give an application separate derivation authority when its policy
requires it. [Eastlake et al., 2005]
Verifying a keyed identifier requires the seed and therefore gives the verifier the same derivation capability. A registry reader
can check an enrolled binding in explicitly selected content without the seed. For public verification of a keyed function output,
a verifiable random function supplies a proof checkable with a public key. [Goldberg et al., 2023]
The CallSigner suﬀix uses Bech32m polymod on the context and recovered value Definition 7. PNG export also uses public
error-control redundancy at a separate layer: a PNG chunk CRC covers its type and data [World Wide Web Consortium,
2025]. A SHA-256 digest of the complete PNG addresses byte identity. The checksum and the CRC provide public consistency
checks at their respective boundaries. Authenticity comes from how the verifier acquired a digest or signature.
A consumer can compare scope and value across all three canonical surfaces using Proposition 3.
Reused keys within a
namespace and epoch support joins across notes and handoffs. They also permit correlation by any observer able to decode
them [Cooper et al., 2013]. The UUIDv7 time field becomes available to a reader who recovers the UUID [Davis et al., 2024].
The graph can expose further relationships. Theorem 3 describes how exposing a finer observation changes the information
available to a recipient.
Proposition 20 (Surface-independent linkage under one registry). Let two admitted envelopes decode to scopes and
values (𝑁1, 𝐸1, 𝑉1) and (𝑁2, 𝐸2, 𝑉2). They denote the same lookup key exactly when the triples are equal. If both resolve in
the same validated registry, they return the same canonical UUID exactly when their lookup keys are equal.
Canonical decoding recovers both triples independently of their surface tags. Within the same selected registry, value and
UUID uniqueness give the equivalence for successful lookups. The selection matters. Proposition 9 gives the case where
independent registries bind the same value to different records. This linkage test reveals equality of keys without requiring
either registry data or a seed.
Proposition 21 (Value-only comparison across public scopes). Choose distinct public scopes 𝑐1, 𝑐2 and two distinct
UUIDs 𝑢, 𝑢′.
Compare two experiments that use frames (𝑐1, 𝑢), (𝑐2, 𝑢) or (𝑐1, 𝑢), (𝑐2, 𝑢′), respectively.
Each experiment
samples a uniform secret 𝐾and uses the same prior transcript procedure. The candidate frames must be fresh relative to
that transcript. The observer receives the two raw prefixes or their reserve-rejection markers. A random function induces
equal observation laws in the two experiments. With the PRF bound in Proposition 6, a fixed computational test can differ
in acceptance probability by at most min(1, 2𝜖𝐹) between the two real experiments.
In either ideal experiment, the two frames are distinct and their fresh outputs are independent uniforms. Truncation and
reserve handling yield the same law in both cases. In each experiment, switching from HMAC to the random function changes
the acceptance probability by at most the individual PRF term. The triangle inequality gives the two-term bound. The budget
includes prior queries and both challenge evaluations, and the probabilities average over complete transcripts and challenge
outputs. The model fixes the public scopes and excludes a registry, shared UUIDs, titles, timing and any contextual evidence
31

## Page 33

that differs between the experiments. Sharing registry and graph records across scopes can reveal a common UUID directly.
Scope choice changes framed input and receiver lookup. Application data determines which cross-scope joins a recipient can
actually make.
Proposition 22 (Static evidence remains replayable). For a deterministic decision 𝐴(𝑐; 𝜃) on envelope 𝑐with fixed
inputs 𝜃, if 𝐴(𝑐; 𝜃) succeeds once, the same 𝑐succeeds again with those inputs. The inputs can include a seed, claimed UUID,
selected snapshots, and explicit evaluation time.
This is a determinism argument on identical inputs. A freshness interval can change the decision as time advances, while copies
within an admitted interval may all resolve successfully. No observation in Proposition 22 distinguishes a first presentation
from a replay. The prediction bound in eq. 18 has a different target, namely a frame whose output remains unobserved.
11.2
Who supplies a trusted snapshot digest? (PINNING/j1bg)
Definition 22 (Content evidence under a trusted pin). Let 𝑏be admitted canonical bytes and ℎan expected digest
selected by the caller. Digest verification checks 𝐻(𝑏) = ℎfor 𝐻= SHA256. A verifier interprets this equality through a
trusted association between ℎand the intended artifact.
Hash naming lets a caller refer to canonical content by digest. When a trusted artifact fixes the target canonical bytes, a
distinct admitted canonical byte string matching that pin is a second preimage. Choosing both distinct canonical byte strings
with one digest is the collision experiment. Pin verification establishes equality to the chosen content under the relevant hash
assumption. A single source can supply content together with its computed digest, so independent pin selection matters when
the application seeks confirmation about a particular artifact. [Farrell et al., 2013, Rogaway and Shrimpton, 2004]
Proposition 23 (Selected pair consistency). Let 𝐵𝑅and 𝐵𝐺be the canonical bytes of the admitted registry and graph.
Let ℎ𝑅and ℎ𝐺be the two caller-selected pins. Write regpin(𝐺) for the graph’s declared registry digest. The pin part of
successful paired resolution establishes
𝐻(𝐵𝑅) = ℎ𝑅,
𝐻(𝐵𝐺) = ℎ𝐺,
regpin(𝐺) = ℎ𝑅.
(43)
At the caller’s instant 𝑡, CLI success additionally requires registry freshness and a graph record for the resolved registry UUID.
In eq. 43, the digest of the graph covers its registry cross-pin together with its titles and edges. A trusted registry pin by
itself leaves the choice of a compatible graph open. Both trusted pins, plus 𝑡, select the evidence for a reproducible result.
The graph’s record for a document commits to the graph fields describing the document. A claim about its external file bytes
needs a separate digest selected for that file. Read an authored graph relation as a recorded assertion. A record naming an
entity or a source citation alone does not establish its truth.
The validity predicate in eq. 33 evaluates the recorded interval at a caller-selected time. Replay can use the original fixture
instant. A deployment that needs a current decision also needs a trusted source of time. The update predicate in eq. 34
compares the previous and proposed snapshots supplied by the caller. A persisted trusted baseline supports rollback detection,
and additional consistency evidence can help detect split views. The Update Framework specifies roles, expiry, version, and
digest checks for software updates. Certificate Transparency illustrates consistency proofs against previously observed tree
heads. Both address distributions with history beyond a local snapshot pair. [The Update Framework, 2026, Laurie et al.,
2021]
11.3
Publisher signatures and live authentication (ATTEST/tsd9)
Definition 23 (Publication attestation and live proof). A publication attestation authenticates one selected statement
𝐴under a key authorized for the statement’s role and scope. A live proof binds an outstanding challenge 𝑟to an application
context 𝐿under a key authorized for that exchange. The predicates below are abstract application boundaries. SigOK𝑝𝑘
verifies a signature against a public key, PolicyOK checks the key’s authorization for the statement or context, and Frame
denotes unambiguous, purpose-tagged serialization.
PublishOK(𝐴, 𝜎) = SigOK𝑝𝑘(𝐴, 𝜎) ∧PolicyOK(𝐴, 𝑝𝑘),
LiveOK(𝑟, 𝐿, 𝜏) = Outstanding(𝑟, 𝐿) ∧PolicyOK(𝐿, 𝑝𝑘)
∧SigOK𝑝𝑘(Frame(𝑟, 𝐿), 𝜏).
(44)
For paired distribution, 𝐴can bind the schema and namespace, epoch, expected registry and graph digests, a publication
sequence or version, and the validity interval. The recipient verifies the same canonical statement bytes it interprets, looks
up key authority under a locally trusted policy, and recomputes the advertised artifact digests. The policy also evaluates the
32

## Page 34

accepted sequence and validity interval. Derivation seeds and publisher signing keys have separate roles and independently
managed key material. Signature unforgeability concerns creating a valid signature on a new message under the respective
model [Goldwasser et al., 1988]. Trust in an approved key and the truth of an assertion are application decisions.
For a live exchange, 𝐿identifies the action and its verifier or audience, gives the key its intended role, and identifies any
relevant selected artifacts. The verifier checks and consumes the outstanding challenge as part of the acceptance decision, so
concurrent copies cannot each consume it. A timestamp can limit a proof’s validity window. Replay resistance also needs
verifiable freshness, such as a nonce bound to the exchange and tracked by the verifier [Temoshok et al., 2025, Backman et al.,
2024]. Successful CallSigner decoding, derivation, and lookup may supply inputs to that exchange. The caller still supplies
the fresh proof and authorization policy.
12
How we tested and measured CallSigner (EVALUATION)
12.1
How tests check the protocol (CONFORM/xn4r)
The evaluation covers independent byte agreement, exact inversion, predictable rejection, and replay under fixed selection.
tbl. 14 links those questions to their test evidence and distinguishes package and edition checks. Claims about recall, visual
confusion, or conversation in noise require a separate study with participants and predefined outcomes.
Table 14: Conformance claims and the evidence that bears on each.
Claim
Evidence
Unit observed
Primitive agreement
Published known-answer cases
Digest, checksum or encoded word
Contract agreement
Independently generated fixture
Framed bytes, full HMAC, value and
envelope
Canonicality
Exhaustive proquint words, sampled
round trips and mutation cases
Unique rendering or typed rejection
Registry integrity
Strict parser, schema and transition
cases
Binding, digest, expiry or refusal
Project resolution
Harbor fixture and graph validation
cases
Typed neighbors in the pinned registry
and graph
Package interoperability
Install wheel and invoke CLI outside
the checkout
Version, schema and example validation
Manuscript editions
Revision-bound native rendering and
separate visual review
Numbered objects, navigation, figures,
and page legibility
The test hierarchy starts with primitives.
Published HMAC vectors exercise the selected digest construction.
Published
proquint examples and checksum reference vectors exercise known external behavior where applicable. Application fixtures
then bind complete public seed bytes, namespace, epoch, UUID bytes, message bytes, derived value, payload, and envelope.
The reference codec and the fixture oracle compute those values using separate implementations.
Property checks use a bounded deterministic corpus. They test each surface’s round-trip law and canonical encoding, including
low padding bits in the last base-32 symbol. They vary namespace, epoch, identity, and code bytes to exercise context binding
and boundary values.
The property suite samples the 2128-word space and enumerates each of the 216 proquint words
individually.
Boundary parser cases include wrong UUID versions and variants, Boolean epochs, leading zeros, whitespace, alternate case,
extra or missing fields, unsupported alphabets, invalid checksum lengths, corrupted checksums, and reserved values. Registry
tests add duplicate keys, malformed UTF-8, non-finite JSON extensions, unknown properties, duplicate bindings, unsorted or
duplicate tags, invalid timestamp relationships, oversized inputs, count limits, absent lookups, and incompatible transitions.
Each case specifies an invariant and its corresponding admitted or rejected outcome.
12.2
How lookup and export costs were measured (TIMING/wobx)
The optional local reference benchmark uses a default fixture of 10,000 entries with consecutive UUIDv7 integers and a public
seed. It times construction from an in-memory mapping, including schema checks, canonicalization, and index creation. JSON
file I/O and parsing are outside that interval. For each surface the benchmark precomputes envelopes, warms 200 checked
lookups, and records 1,000 unprofiled samples per operation. The end-to-end lookup includes decoding and checks the returned
identity. Separate samples measure decoding, encoding, and derivation.
33

## Page 35

Let 𝑥(1) ≤⋯≤𝑥(𝑚) be one operation’s sorted elapsed times in nanoseconds. The reported tail statistic in microseconds uses
the nearest rank.
𝑄(𝑝) = 𝑥(⌈𝑝𝑚⌉)/1000,
𝑝∈{0.95, 0.99}.
(45)
The median uses the middle order statistic, averaging the middle pair for an even sample count. eq. 45 summarizes one finite
batch. The separate Python monitoring pass records function starts on a smaller workload and discards its timings, so its
instrumentation cannot contribute samples to these summaries.
Scheduling, caches, runtime versions, and measurement overhead can change the observed distribution. Repetitions within one
process capture within-process variation. A comparative estimate can account for variation between independent process runs
as well [Kalibera and Jones, 2013]. The resulting empirical quantiles characterize this 10,000-entry fixture on the recorded
runtime.
The lookup supplement describes a separate recorded study with held-out query traces, misses, and four key populations.
tbl. 24 separates decoding, exact lookup, graph resolution, command-line invocation, export, and snapshot admission. tbl. 27
compares the dictionary with exact sorted tables and bounded rank models on the same keys. tbl. 31 records the resulting
implementation choice. Use the cited receipt to identify the measured source and runtime.
Phase costs for a portfolio. Consider a successful export of 𝑟ordered envelopes across 𝑐selected pairs. Let ℐcontain the
cells whose envelope is in scope, and let ℋ⊆ℐcontain those with a registry hit. A serial accounting of one CLI export is
𝑇export = 𝑆+ 𝑅+ 𝐴+
𝑐
∑
𝑗=1
𝐹𝑗+
𝑟
∑
𝑖=1
𝐷𝑖+ ∑
𝑖,𝑗
𝐶𝑖𝑗
+ ∑
(𝑖,𝑗)∈ℐ
𝐿𝑖𝑗+
∑
(𝑖,𝑗)∈ℋ
𝐽𝑖𝑗+ 𝐸.
(46)
Here 𝑆covers process startup and imports, 𝑅covers the specification and snapshot file reads and raw-byte hashes, and 𝐴
covers snapshot admission. Each 𝐹𝑗checks the selected pair and freshness for its column. Each 𝐷𝑖decodes one row. Each
𝐶𝑖𝑗checks cell scope, each 𝐿𝑖𝑗probes the admitted registry, and each 𝐽𝑖𝑗probes the graph for the returned UUID. 𝐸covers
materializing, rendering, hashing, and writing the outputs.
The builder decodes a row once for all columns. It performs 𝑟𝑐cell scope checks and at most 𝑟𝑐probes of each index, with
|ℋ| ≤|ℐ| ≤𝑟𝑐. For the 24 × 8 shape in tbl. 24, that means 24 decodes and at most 192 probes of each index. Those counts
follow from the shape. The measured export timing starts with admitted snapshots and includes PNG generation. The output
records a result for every cell. The work in 𝐸also depends on the typed records and their outgoing relations, as well as the
image and resulting file sizes.
The CLI rereads and hashes both snapshot files for every column. If 𝑏R
𝑗and 𝑏G
𝑗are their raw byte lengths, the snapshot data
read totals ∑𝑗(𝑏R
𝑗+ 𝑏G
𝑗), bounded by 𝑐(𝛽R + 𝛽G) for the respective raw byte caps 𝛽R and 𝛽G. This counts application reads,
which can be served from the operating system’s cache. Within one command the loader reuses registry admission by raw-byte
digest and expected pin, and graph admission by those inputs plus the bound registry digest. Columns sharing a registry can
reduce 𝐴while still paying 𝑅and the per-column checks.
A Python caller can retain admitted objects across calls. For 𝑞lookups with one admitted pair in a retained process, startup
and admission contribute (𝑆+ 𝐴)/𝑞per lookup.
File work and repeated freshness checks are charged separately.
Each
independent CLI export pays its own startup and admission for the selected files. A comparison across these paths should
identify the process lifetime, pin reuse, and work done before the first lookup.
When an accelerator repays setup. Take an alternative with exact agreement on the same probes and hold the other
phases in eq. 46 fixed. Let Δsetup ≥0 be its additional construction and admission time across the snapshot lifetimes and
workers that use it. If the baseline and alternative spend ℓ𝑘and̃ ℓ𝑘on in-scope probe 𝑘, the alternative reduces elapsed work
exactly when
𝑚
∑
𝑘=1
(ℓ𝑘−̃ ℓ𝑘) > Δsetup,
𝑚= |ℐ|.
(47)
The alternative term includes verification of the candidate value and any fallback to the exact path. Under a model with fixed
positive mean saving 𝛿per in-scope probe, the smallest predicted count that strictly pays back setup is ⌊Δsetup/𝛿⌋+ 1. This
extends the single-snapshot threshold in eq. 51 to mixtures of hits, misses, and fallback. A nonpositive mean saving yields
34

## Page 36

no break-even with nonnegative setup. Snapshot turnover and additional admissions increase setup cost. The tested sidecars
had higher median lookup times under the recorded workload, which supported retaining the exact dictionary. tbls. 30, 31
Let 𝑓be the share of one workflow spent on the registry probes in eq. 46. Holding the other phases fixed, a perfect lookup
shortcut would save at most fraction 𝑓of the total time.
Independent stage medians in tbl. 24 diagnose which work to
investigate.
To estimate end-to-end savings or tail latency, time the whole selected workload repeatedly under the same
inputs, process policy, and output requirements.
12.3
Reproduce a manuscript edition (BUILDS/zire)
The manuscript build requires a clean CallSigner source tree and a clean, exact docxology/template commit. Its preflight
checks the section roster, citation keys, metadata, and unresolved tokens without importing the template. The rendering
command supplies the template path and expected commit explicitly. It uses the template’s supported combined PDF and
HTML APIs and local web assets, with slides and online review features disabled.
The producer prepares bounded manuscript copies in the template’s isolated working lane.
That lane supplies the
manuscript/output layout and source-composition controls. The HTML edition uses local, versioned MathJax assets. The
exporter writes each final edition and its consumed manuscript inputs to a new output directory.
The producer records the original and staged source hashes, source and template commits, tool versions, admitted report
digest when supplied, and the exported file inventory. Automated checks verify PDF page and text geometry, edition links,
and numbered objects. Final checks compare the admitted source, staging, and template against their initial fingerprints.
These observations support comparison across builds with different native tooling. A separate review of rendered pages and
offline navigation addresses reading quality.
The governed offline runner enforces the network policy. The render process consumes local assets. Manuscript, template, and
native toolchain are trusted build inputs under the recorded runtime.
12.4
Tie a measurement report to its source commit (MEASURE/1x7o)
Definition 24 (Measured evidence binding). The renderer admits a bounded, strict JSON report whose declared source
commit matches the rendered source. It includes the submitted content in the execution appendix and records the report’s
SHA-256 digest. The receipt also binds the staged sources and exported files. The observations in the report derive their
authority from the run and review that produced them.
Definition 24 ties the exact supplied report bytes to the edition. An edition without a supplied report records that absence.
To evaluate a reported measurement, inspect its underlying gate or benchmark evidence, including its workload, exact source,
and runtime. The rendering receipt supplies a separate record of the edition build.
13
Use CallSigner in an application (DEPLOY)
13.1
What CallSigner builds on (SOURCES/y96s)
The contribution lies in how the pieces compose. Established primitives give a deterministic scoped value, reversible represen-
tations, and content digests. CallSigner specifies how a recipient combines a code with independently selected snapshots and
compares what different handoffs expose. tbl. 15 connects the existing literature to the question each component addresses.
Table 15: Literature organized by the question each source helps answer. The implementation and the stated assumptions
determine which claims the example can support.
Literature
Question it addresses
Role in CallSigner
HMAC and PRF analysis [Krawczyk
et al., 1997, Bellare et al., 1996, Bellare,
2006, Gaži et al., 2014]
What can a bounded observer
distinguish or predict about a keyed
function?
Frame and truncate the HMAC output.
Keep the computational assumption
explicit in Proposition 6.
Proquints, z-base-32, and Bech32m
[Wilkerson, 2009, O’Whielacronx, 2009,
Wuille, 2020]
How can exact bytes be carried and
checked in public?
Use canonical payloads and the defined
polymod input. Evaluate human
transcription under a separate channel
model.
JSON canonicalization and hash
naming [Rundgren et al., 2020, Farrell
et al., 2013]
How do independent readers refer to
the same data?
Normalize a closed schema and
compare independent digest pins.
35

## Page 37

Literature
Question it addresses
Role in CallSigner
Web Linking, PROV-DM, and CiTO
[Nottingham, 2017, Moreau and
Missier, 2013, Shotton, 2010]
How does a reader distinguish relation
type, attribution, and reason for a
citation?
Join typed local records on UUIDs.
The citation occurrence supplies its
own anchors and purpose.
Finite closure and quantitative
information flow [Tarski, 1955,
Shannon, 1948, Smith, 2009, Alvim
et al., 2012]
Which dependencies must remain and
what can a reported result reveal?
Compute a least roster and analyze the
report under an explicit catalog, prior,
and observation model.
End-to-end design and trusted updates
[Saltzer et al., 1984, The Update
Framework, 2026]
Which application holds the authority,
key, or previous state needed for a
stronger claim?
Carry selected evidence to the caller’s
publisher, rollback, and authorization
policy.
An application that needs a proof of keyed evaluation for a verifier without the seed faces a different primitive choice. A
verifiable random function supports proof verification under a public key [Goldberg et al., 2023]. An oblivious PRF addresses
a client’s need to hide its input from the key holder during interactive evaluation [Davidson et al., 2023]. The reference
CallSigner derivation runs locally with both the seed and frame available. A reader given only the envelope and snapshots
checks an enrolled mapping. These are three different distributions of input knowledge and verification authority.
13.2
Count issuances and check what files disclose (POLICY/8xo4)
For issuance, count distinct framed inputs within each lookup scope. Budget the reserve term over the total. eq. 19 explains
why the number of potential collisions can fall when separate dictionaries receive separate scopes, while the number of potential
reserved outputs scales with the whole issuance workload. This relation concerns scoped storage. Authorization requires the
application’s own credentials and policy.
For disclosure, inventory the data delivered with each handoff. A bare envelope supplies its public context and a linkable key.
The same envelope plus a full selected registry can identify its UUID. A graph can disclose task relationships, authorship or
assignment. A report that combines several handoffs can expose distinctions absent from an isolated report. tbl. 12 shows why
even a fixed pair of handoff files admits different information estimates for readers with different prior knowledge. The privacy
guidance in [Cooper et al., 2013] connects such exposure analysis to minimization, correlation, and separation of applications.
13.3
One document ID can span several revisions (REVISION/rsjm)
The graph records that PUBLISH uses GUIDE and CHECKLIST. The citation occurrence identifies where GUIDE cites
CHECKLIST and why. The exact published checklist bytes require a third piece of information about the source revision.
Definition 15 and Definition 22 specify the related identity and digest inputs.
Proposition 24 (A stable identity can span document revisions). Suppose an application assigns two external file
revisions to the same document UUID, while the issuance inputs and the selected registry and graph are fixed. Resolving the
envelope has the same result for both revisions. A verifier that needs their exact file bytes must also select and check evidence
identifying the revision.
Argument. The derivation takes the frame in eq. 3, which contains the UUID and public scope. Neither the derivation nor
the selected lookup consumes the external file. Both revisions therefore induce the same inputs to eq. 1 and Definition 12.
An exact file digest obtained through the caller’s chosen authority gives a reproducible byte check at that boundary. The
application separately verifies a locator or a quotation against those bytes.
13.4
Choose an encoding for voice, text, or display (CHANNEL/9uss)
The three encodings let an application choose among a short ASCII payload, pronounceable groups, and pictographic rendering.
Current evidence covers length, canonical decoding, and behavior under the specified mutations. A usability study could give
participants the same underlying values in different surfaces and measure transcription time and correction rates. Its protocol
would also specify language, typography, noise, and assistive technology, since a surface’s behavior depends on the channel.
A handoff receipt can record the envelope, both pins, and the evaluation instant. It can also record exact export bytes or a
trusted PNG digest when the display artifact matters. Reader claims remain bounded by those choices. Opening a source,
granting access, or authenticating a speaker requires the evidence and policy for that action.
36

## Page 38

13.5
Choose files to share with a reference (TAKEAWAY/85kg)
The same text reference can remain useful as a catalog, document system, or task tracker exchanges different snapshots. Add
a registry when the recipient needs an identity, a bound graph when they need typed records and links, and a portfolio when
they need to compare views. Carry the relevant pins and evaluation instant with each handoff. Give revision, access, and
counterparty decisions their own evidence and authority.
37

## Page 39

14
The guide quotes the Field checklist (CASE)
In the fictional Harbor survey, the Field checklist explains how to inspect a boat landing, where people board and leave boats.
The Access guide quotes the checklist. The worked example shows the record lookup and the citation check of the two local
documents.
Figure 14: Section 2 of the Access guide quotes “Record the tide stage before inspecting the landing.” The check confirms
the exact words in section 1 of the Field checklist, verifies the guide’s link to that section, and checks both files against their
recorded SHA-256 digests.
38

## Page 40

15
Trace a Harbor citation to its source (HARBOR)
Harbor Access Survey follows one reference from field inspection to editorial review. The same pair of files provides the
inspection roster and the records used by the publication task.
A separate editorial receipt binds two exact document
revisions. The executable fixtures under examples/project let a reader check those stages independently. Definition 13,
Definition 15 eq. 29
15.1
What goes in the Harbor handoff (ROSTER/ewe6)
In the fictional Harbor Access Survey, the Field team inspects a place on the shore where people board and leave boats. The
INSPECT task points to CHECKLIST, which the Field team wrote. The Review desk carries out PUBLISH using both that
checklist and GUIDE, the Access guide it wrote. The checklist supplies the field procedure. The guide cites it so readers can
find the source.
HARBOR is the callsign for the project record. Under the Full selection its envelope resolves to that record and all six members.
An INSPECT envelope selects the task and its links to CHECKLIST and FIELD. A CHECKLIST envelope selects a document
record, and a FIELD envelope selects the team entity. These four envelopes all carry namespace harbor and epoch 7, written
harbor/7 here. Field and Review describe smaller handoffs of records in that same scope Definition 18. Read the full roster
in tbl. 16 or follow the directed links in fig. 15.
Table 16: Complete roster and outgoing links for the pinned Harbor registry and graph in namespace harbor and epoch 7.
The suﬀixes abbreviate the full UUIDs for print. Records join on the canonical UUID, and the callsigns and titles provide
display context.
Graph kind
Callsign
Display title
UUID suffix
Selected relation targe
ts
Project
HARBOR
Harbor Access Survey
000001
Contains all six
records below
Task
INSPECT
Inspect the landing
000002
Uses CHECKLIST,
assigned to FIELD
Task
PUBLISH
Publish the access
guide
000003
Uses CHECKLIST
and GUIDE, assigned
to REVIEW
Document
CHECKLIST
Field checklist
000004
Authored by FIELD
Document
GUIDE
Access guide
000005
Authored by
REVIEW
Entity
FIELD
Field team
000006
No outgoing relations
Entity
REVIEW
Review desk
000007
No outgoing relations
15.2
Follow the links between tasks, documents, and teams (EDGES/rd97)
HARBOR contains PUBLISH, a Task that uses CHECKLIST and GUIDE and is assigned to REVIEW. CHECKLIST is a
Document with an authored-by edge to FIELD. These four edge kinds follow tbl. 7. Starting from PUBLISH, the full graph
keeps both documents and both named teams in HARBOR’s direct roster, illustrating Proposition 11. The narrower Review
handoff follows these same links to retain the required members under Definition 18.
15.3
Look up Harbor records offline (RECORDS/t4rw)
A field coordinator can read the HARBOR proquints aloud, paste its z-base-32 code into a work note, or use the emoji surface
in a local rendering experiment. Each selects the same project and six-member roster under the Full pair, as in Proposition
12. The literals below are the exact proquint and z-base-32 inputs. The checked codes.json file also retains the exact UTF-8
emoji envelope.
cs1:harbor:7:v:mohaf-tujoj-tuguk-ditoj-fipur-rivah-vagup-zidoz:0z9kp3
cs1:harbor:7:b:trbp43qh6amskji5s6nqb6zwph:a55hh2
The following lookup starts with a copied document envelope. It uses the checked public pins and the fixture instant under
Definition 14. The result includes callsign CHECKLIST, kind document, title Field checklist, and canonical ID 01a1e6cd
-a800-7000-8000-000000000004. The sole outgoing edge is authored-by to FIELD’s ID 01a1e6cd-a800-7000-8000-0000
00000006.
39

## Page 41

Figure 15: The Harbor project contains six named members. Directed links show task inputs, assignees, and the recorded
document authors. The lower strip uses the decoded INSPECT value to find its UUID in the registry. The graph join uses
that UUID to return the typed task and its links.
callsigner project resolve cs1:harbor:7:b:u4nf9y4cfrmf83fmc6xwgekwjw:aums5e \
--registry examples/project/registry.json \
--sha256 7c9652fef694837b202245fd4af084580d243ed708bd104ecc0ed437f764578b \
--graph examples/project/graph.json \
--graph-sha256 3e9577aa550a7f2bd3651f183c59b5baf30d8c1d78e1acc8b2722341c49a2756 \
--at 2026-11-17T12:00:00Z
15.4
Find the checklist cited by the guide (CITING/5ae9)
The Review editor prepares GUIDE for readers who will consult it for access procedures. GUIDE section 2 quotes an instruction
from CHECKLIST section 1 and links to that section. The graph identifies the two documents and records that PUBLISH
uses both. The editor supplies the citation occurrence, including the location in each document and the reason for the citation.
For this exercise, the editor expects both documents to appear as PUBLISH dependencies. Take 𝑝to be HARBOR’s UUID,
𝑞to be PUBLISH’s UUID, and 𝑑, 𝑢to be the GUIDE and CHECKLIST UUIDs. The walkthrough resolves the records and
tests 𝑞∈𝐶𝐺(𝑝) and {𝑑, 𝑢} ⊆𝑈𝐺(𝑞) using eq. 27 and eq. 32. tbl. 17 records the editor’s choices for this occurrence.
Table 17: Editorial citation built from two admitted document identities and synthetic, application-owned location and purpose
fields. The repository walkthrough resolves the documents and checks PUBLISH’s dependencies. The application supplies
the citation record.
Field
Value for the example
Authority for the value
Citing record
GUIDE, UUID ending 000005
Resolved Harbor document
Citing anchor
Section 2 of Access guide
Editor’s draft
Cited record
CHECKLIST, UUID ending 000004
Resolved Harbor document
Source locator
Section 1 of Field checklist
Editor’s citation record
Purpose
Source for the procedure
Editor’s citation record
Related actor
FIELD, UUID ending 000006
CHECKLIST’s authored-by edge
The source projected by eq. 31 is the CHECKLIST UUID resolved above. Other Harbor occurrences that cite CHECKLIST
40

## Page 42

can reuse its z-base-32 envelope and carry their own section locators.
15.5
Check the tide quotation against both files (QUOTES/exts)
The editorial exercise supplies two UTF-8 documents and a citation evidence file. The registry and graph pins identify the
selected task and document records. The document digests identify the exact revisions used to check the occurrence. The
replay resolves PUBLISH’s inputs, verifies both document files, and checks the link and quotation at their recorded locators.
fig. 16 follows those checks for a single occurrence.
Record the tide stage before inspecting the landing.
Figure 16: The pinned Harbor graph links PUBLISH to GUIDE and CHECKLIST. The citation audit compares the complete
SHA-256 digests of both document files and checks that GUIDE section 2 links to CHECKLIST section 1 and repeats its
quoted sentence. The diagram shows digest prefixes from the checked sidecar.
The checker reports successful fixture replay. Independently selected pins and application authority determine what that
observation supports in deployment. In this example, the citation is stored with the exact locators, purpose, and quotation.
The graph records authorship and task inputs as separate relations.
python examples/project/citation_evidence.py --check
15.6
Replay the Harbor lookup and citation (CASEQA/ha87)
The independent vector oracle derives all seven fixture values using a public 32-byte sequence with integers 0 through 31, then
emits their three surfaces and the digest pair. Check the committed fixtures from a source checkout.
python scripts/generate_project_example.py --check
The source archive includes executable walkthrough instructions under examples/project. The walkthrough validates the
pins and all 13 graph edges, resolves all seven records by exact published envelopes, compares HARBOR across all three
surfaces, and checks the editor’s application rule for the citation. The seed is needed to regenerate the original codes. The
recipient’s resolution uses public envelopes with the selected registry and graph.
41

## Page 43

Table 18: Expected observations for the project and citation exercise. The first five use the public fixture instant. The time
check exercises the exclusive upper bound of the registry’s validity interval.
Trial
Expected result
Resolve HARBOR on v, b, and e
Same project and six-member roster each time
Resolve PUBLISH on b
Two document uses and one assignment to REVIEW
Resolve CHECKLIST on b
One document record with an authorship claim pointing to
FIELD
Resolve FIELD on b
One entity record with an empty outgoing relation list
Verify the published GUIDE to CHECKLIST evidence
Pinned graph uses, two exact document revisions, and a
matching quote at the selected locations
Alter a graph title and keep its original pin
Graph digest check fails
Evaluate the unchanged pair at registry expiry
Registry freshness check fails
An operator can choose a new graph pin when the work plan changes under the same registry. A new registry snapshot
requires a graph bound to its digest and explicit selection of the pair. The issuance tuple in Definition 2 determines the code.
Definition 18 constructs smaller handoffs from this fixture while retaining the dependencies of each selected member.
16
Replay handoffs in Harbor and Yard (SUPPLEMENT)
A portfolio export answers what different recipients can recover from the same references. Every worked example in this
collection reads without any other chapter: the Workshop, Archive, and Seed Library supplements are fully standalone sample
projects with their own scopes, fixtures, citation evidence, exports, and replay commands, while this chapter’s replays extend
the shared Harbor case fixture.
• Harbor and Yard handoff replays. This chapter’s three exports extend the fictional Harbor Access Survey fixture: a
Field closure keeps the records a task handoff needs, a Review comparison contrasts two ways to share omitted identities,
and a joint handoff separates two namespaces and epochs.
• Workshop Calibration. A bench-scale calibration shares one certificate between two task handoffs, with its own
records, citation receipt, and replay commands.
• Community Archive Release. An exhibit-label custody handoff tests whether a reduced package still exposes the
publication identity.
• Seed Library Exchange. Two protocol revisions test which records travel with each task and whether a lookup answer
changes when an optional index is offered.
The collection also includes the lookup-measurement supplement, which measures alternative lookup structures against the
installed dictionary, and the manuscript heading-index example, which enrolls this document’s own headings as records.
The three exports contain 31 cells at one fixed instant. fig. 17 gives exact outcome counts with digest prefixes for each input,
JSON and PNG file.
16.1
Read the result grid and verify the PNG (CELLS/bx5z)
Definition 25 (Ordered portfolio export). Let 𝑞𝑖= (𝑎𝑖, 𝑐𝑖) denote a row with a display label and an envelope, and let
𝐵𝑗= (𝑆𝑗, 𝐺𝑗) denote a column with an admitted registry and graph at the fixed evaluation instant 𝑡. Decode 𝑐𝑖and check its
scope against column 𝑗before looking up its value. The cell 𝑀𝑖𝑗records the first applicable outcome in tbl. 19. The supplied
row labels and column labels remain in input order and serve as display text.
Table 19: The export reports one stage per row and column. The format, digest, freshness, and graph-binding checks run
before the matrix is emitted. A malformed envelope or inadmissible snapshot prevents the export.
Check against column 𝑗
Display outcome
Meaning
Namespace or epoch differs
Out of scope
This column cannot interpret that
envelope’s context.
Scope agrees and registry lookup misses
Absent
The selected registry lacks a binding for
the value.
Registry lookup succeeds and the graph
lacks a record
Registry only
The selected registry supplies a UUID
without a typed record in this graph.
Registry and graph lookups succeed
Typed
This pair supplies a record for the same
UUID.
42

## Page 44

Figure 17: Counts are individual query and view cells. Field closure has nine typed and one absent. Review packaging has
seven typed, one registry-only, and one absent. Harbor and Yard has five typed, two absent, and five out of scope. The
published receipt contains the complete SHA-256 digests of each input specification and both output files.
The renderer maps the labels and categorical outcomes to indexed pixels and writes a specified PNG encoding. Let 𝑃denote
those exact file bytes. The output metadata records the dimensions, profile and digest
ℎPNG = SHA256(𝑃).
(48)
Compute eq. 48 as specified in [National Institute of Standards and Technology, 2015]. Compare the complete SHA-256
digest against the caller’s independently selected value. For a fixed intended artifact, substitution of different bytes invokes
the second-preimage assumption described in Definition 22. The PNG encodes the displayed labels, scope, selected time and
summaries. The constructive example in Proposition 19 yields identical image bytes from two distinct selected graphs and
JSON files. The structured JSON provides the evaluation time, query envelopes and selected snapshot pins alongside the
image digest. These data support a reproducible handoff. A recipient still obtains expected digests and authority for the data
through the application.
16.2
Build a Field copy from the inspection task (FIELDSET/1joq)
A task handoff needs enough context for the recipient to follow its declared links. Start from the requested records, then
include their outgoing targets and continue until no new record is needed. Keep the project record and its links to the retained
members.
Request.
Give a Field recipient the INSPECT task in Harbor epoch 7 at the fixture evaluation instant.
The task uses
CHECKLIST and is assigned to FIELD. The checklist credits the same Field entity. Starting with 𝑋0 = {INSPECT} in eq. 35,
the first expansion adds CHECKLIST and FIELD. The next inspection finds no further target. Including the HARBOR project
gives four records. The three containment links, two task links and one document link give six edges.
Export. Select Full and Field paired as columns. Probe the project, task, document and entity using their Base32 envelopes.
Use PUBLISH as the check for a record outside this handoff. Full returns all five typed records. Field paired returns the first
four and misses at the registry for PUBLISH, as shown in fig. 18. Both columns select the same HARBOR project UUID.
Full returns six direct members and Field paired returns three.
43

## Page 45

Figure 18: Field dependency closure across Full and Field paired. HARBOR, INSPECT, CHECKLIST and FIELD return
typed records in both columns. PUBLISH returns a typed task in Full and is absent from the Field paired registry. The
selected Field roster has three direct members and six edges including containment. The figure presents the checked JSON
outcomes.
16.3
Compare two ways to share the Review records (PACKAGES/krqo)
An omitted graph record can still have a binding in the selected registry. Use the graph-only package when the recipient can
receive the full set of enrolled identities. Use a paired registry and graph to select which bindings travel with the view. The
export exposes the stage where each lookup stops.
Request. Give Review the task of publishing GUIDE. PUBLISH uses GUIDE and its cited source, CHECKLIST, and is
assigned to REVIEW. GUIDE credits REVIEW. CHECKLIST credits FIELD, which enters the roster in the next expansion.
The six-record graph has HARBOR and five direct members. Five containment links, three task links and two document links
give ten edges.
Export. Compare Full, Review graph-only and Review paired. Probe the voice envelopes for INSPECT, PUBLISH and FIELD
in that order. fig. 19 shows that PUBLISH and FIELD survive both Review packages. For INSPECT, Full returns a task,
Review graph-only returns a binding without a typed record, and Review paired misses at the registry. The two Review
columns contain the same graph records and relations. Their different registry pins account for the distinct miss stages in
Proposition 15.
Figure 19: Review packaging across Full, Review graph-only and Review paired. INSPECT produces a typed task, registry-
only binding and absence respectively. PUBLISH and FIELD stay typed in all three columns. The graph-only column retains
every Full registry binding while selecting the reduced Review graph. The figure presents the checked JSON outcomes.
44

## Page 46

16.4
Distinguish the Harbor and Yard inspection codes (CROSSES/4nun)
When separate projects reuse a task label, group the probes by their actual namespace and epoch. The envelope carries that
scope. The display label can help a person read the comparison.
Request. Compare the Field and Review handoffs in harbor/7 with a separate Equipment Yard project in namespace yard
at epoch 1. Its YARD project contains an INSPECT task and the CREW entity assigned to it. Yard’s inspection task has its own
UUID and envelope. The same display callsign appears in the two project inventories.
Export. Select Field paired, Review paired and Yard Full. Probe Harbor’s INSPECT, PUBLISH and CHECKLIST emoji envelopes
and the Yard task’s Base32 envelope. Give the duplicate task names scope-specific row labels. Within the three Harbor probes,
a typed result in either Harbor column covers all three callsigns. A typed result in both covers only CHECKLIST. All three
Harbor probes report out of scope in Yard, and the Yard probe reports out of scope in both Harbor columns. fig. 20 thereby
distinguishes two in-scope misses from five scope exclusions. Each lookup follows the namespace, epoch and decoded value
carried by its envelope. The display names distinguish the probes.
Figure 20: Joint portfolio handoff across Field paired, Review paired and Yard Full. Harbor INSPECT is typed only in Field,
Harbor PUBLISH only in Review, and Harbor CHECKLIST in both. Yard INSPECT is typed in Yard, and all five cross-scope
cells report out of scope. Harbor’s two in-scope misses are shown as absent. The figure presents the checked JSON outcomes.
16.5
Reproduce all three exports (REPLAY/nhqf)
From a checkout with the package installed, replay the generated artifacts using the public examples. The first command
checks their source pins, all 31 outcomes, image dimensions and byte digests.
python examples/supplement/replay.py --check
mkdir -p build
python examples/supplement/replay.py --emit build/supplement
callsigner portfolio export build/supplement/packaging.input.json --output-dir build/review-repeat
cmp build/supplement/packaging/portfolio.png build/review-repeat/portfolio.png
cmp build/supplement/packaging/portfolio.json build/review-repeat/portfolio.json
Each case writes its ordered input specification, structured JSON and PNG. Input paths select locally generated snapshots.
The PNG digest covers the exact exported file. The manuscript figures present the checked JSON outcomes for reading. The
JSON digest independently covers the complete exported rows, relations, context, and image digest. Definition 21 separates
byte agreement from an exact replay on supplied inputs. tbl. 20 gives short image digest prefixes for review. The emitted
receipt.json supplies all 64 hexadecimal characters for each input, JSON, and PNG digest.
Table 20: Digests cover the exact PNG byte sequences checked into the manuscript. Dimensions are parsed from the files and
verified against the structured export. The published replay fixtures use the same evaluation instant, 2026-11-17T12:00:00Z.
Example
Rows
Columns
PNG pixels
PNG SHA-256 prefix
Field closure
5
2
832 × 562
ebb2f5e1c45c
Review packaging
3
3
932 × 448
6304b5110b61
Harbor and Yard
4
3
932 × 505
9c40d4440e2c
45

## Page 47

17
Workshop Calibration and the certificate shared by two task handoffs
(WORKSHOP/buu8)
A fictional workshop calibrates a bench scale and then releases it for use. The laboratory needs the calibration task and
certificate. The operations team needs the release task, the same certificate, and the release memo that quotes it. This
example asks which records travel with each handoff and whether the recipient can substantiate the citation.
The project has scope workshop/3. Its seven records are in tbl. 21. Read each task’s outgoing links to find the documents it
uses and its assigned team. The certificate’s author link keeps LAB in the release view because RELEASE uses the certificate.
The same CERTIFICATE envelope resolves to the same document UUID in all three columns.
Table 21: The full registry binds all seven callsigns. The graph records the containment, task assignments, document use, and
authorship claims. The quoting relationship connects two text revisions through a separate receipt.
Callsign
Record kind
Role and outgoing links
WORKSHOP
Project
Contains the two tasks, two documents,
and two teams.
CALIBRATE
Task
Assigned to LAB. Uses
CERTIFICATE.
RELEASE
Task
Assigned to OPERATIONS. Uses
CERTIFICATE and MEMO.
CERTIFICATE
Document
Bench scale certificate. Authored by
LAB.
MEMO
Document
Scale release memo. Authored by
OPERATIONS.
LAB
Entity
Calibration laboratory.
OPERATIONS
Entity
Workshop operations team.
MEMO at release-basis quotes CERTIFICATE at reference-mass.
The reference mass for the bench scale is 2.000 kg.
The receipt pins the two source files by SHA-256. The MEMO digest begins 1c6106d5b2ca and the CERTIFICATE digest
begins 3d384526d317. Replay checks the exact quotation at both headings and the source link in the memo. It then requires
both document identities, their author records, the project, and the release task with its document-use and assignment edges
in the selected graph. These checks substantiate the relationship for the chosen fixture and document bytes. The team entries
record authorship claims about the documents.
Portfolio result. FULL includes all seven records. CALIBRATION starts at CALIBRATE and selects its four-record closure,
including WORKSHOP. RELEASE starts at RELEASE and retains six records. Each task view pairs the reduced graph with
a registry for the same member set. The citation verifies in FULL and RELEASE. CALIBRATION lacks the typed RELEASE,
MEMO, and OPERATIONS records.
46

## Page 48

Figure 21: Workshop at 2026-11-21 12:00 UTC. Rows are exact envelopes for the seven named records. FULL, CALIBRATION,
and RELEASE yield seven, four, and six typed rows respectively. Both paired task views keep CERTIFICATE and LAB.
The release citation verifies in FULL and RELEASE. The canonical replay PNG is 932 by 676 pixels with SHA-256 beginning
30c4aa64c362.
Reproduce the handoff. From the package root, with CallSigner installed, run the commands below. The first writes the
document revisions, the three pinned snapshot pairs, the ordered export input, the receipt, and the exact JSON and PNG.
The second checks each file against the published fixture. Use a fresh directory for --emit.
python examples/case_portfolios/replay.py workshop --emit build/workshop
python examples/case_portfolios/replay.py workshop --verify build/workshop
For a concrete probe, the exact release envelope is shown below. Its row is typed in FULL and RELEASE and absent in
CALIBRATION. The other six envelopes, including the voice and emoji surfaces, are in portfolio.input.json. The receipt
supplies all file digests and the full citation check for each column. Use the canonical PNG in manuscript/figures/supplem
ent-workshop.png to check the image digest. fig. 21 presents the checked JSON outcomes for reading.
cs1:workshop:3:b:87wzb37x48y84zogmhq5eimhcr:mr9rm7
18
Community Archive Release and the bindings a custody handoff reveals
(ARCHIVE/amje)
A fictional community archive prepares an exhibit label from an oral-history transcript. The archive custody team needs its
curation task and the transcript. The curators also need the publication task and the exhibit text. This example compares
two ways to package the same custody records and checks whether either package still exposes the publication identity. The
example is a standalone sample project with its own scope, fixtures, citation receipt, and replay commands.
The project has scope archive/4. tbl. 22 shows the seven records and their graph relationships. CURATE and PUBLISH
both use TRANSCRIPT, so that document has one identity across the custody and publication workflows.
Table 22: The custody closure consists of ARCHIVE, CURATE, TRANSCRIPT, and ARCHIVISTS. Both custody columns
carry those four typed records. The choice of registry determines whether the other three identities can still be expanded.
Callsign
Record kind
Role and outgoing links
ARCHIVE
Project
Contains the two tasks, two documents,
and two teams.
CURATE
Task
Assigned to ARCHIVISTS. Uses
TRANSCRIPT.
47

## Page 49

Callsign
Record kind
Role and outgoing links
PUBLISH
Task
Assigned to CURATORS. Uses
TRANSCRIPT and EXHIBIT.
TRANSCRIPT
Document
Fictional oral-history transcript.
Authored by ARCHIVISTS.
EXHIBIT
Document
Station clock label. Authored by
CURATORS.
ARCHIVISTS
Entity
Archive custody team.
CURATORS
Entity
Exhibit curators.
EXHIBIT at public-label quotes TRANSCRIPT at station-clock.
The old station clock chimed at noon.
The EXHIBIT digest begins 25f5369b4f54 and the TRANSCRIPT digest begins 21c46a885cd3. The receipt binds the exact
document bytes and the quotation at those two locators. Replay also checks the source link, the containment and authored-by
edges, and the publication task’s assignment and use of both documents. The citation verifies in FULL. In both curation
columns the typed PUBLISH, EXHIBIT, and CURATORS records are unavailable, so those columns cannot substantiate the
citation.
Portfolio result. CURATE GRAPH pairs the four typed custody records with all seven bindings. PUBLISH, EXHIBIT,
and CURATORS each return a UUID without a typed record. CURATE PAIRED keeps those same four typed records and
only their four registry bindings. The three publication probes now miss the registry. A prior recipient with a full registry
still has its copy of those bindings.
48

## Page 50

Figure 22: Archive at 2026-11-21 12:00 UTC. FULL has seven typed cells. CURATE GRAPH has four typed cells and three
registry-only cells. CURATE PAIRED has the same four typed cells and three absent cells. Both custody columns lack the
typed publication records required by the citation. The canonical replay PNG is 932 by 676 pixels with SHA-256 beginning
fd2e376594f6.
Reproduce the handoff. From the package root, with CallSigner installed, emit and verify the selected snapshots, the
citation receipt, the document bytes, the canonical JSON, and the PNG. Use a fresh directory for --emit.
python examples/case_portfolios/replay.py archive --emit build/archive
python examples/case_portfolios/replay.py archive --verify build/archive
For a concrete probe, the exact publication envelope is shown below. It returns a typed task in FULL, a UUID binding
without a typed record in CURATE GRAPH, and an in-scope miss in CURATE PAIRED. Its row is typed only in FULL,
while the four custody records are typed in every column. The other six envelopes, including the voice and emoji surfaces, are
in portfolio.input.json. The receipt supplies all file digests, both text revisions, and the citation check for each column.
The canonical artifact for the image check is manuscript/figures/supplement-archive.png. fig. 22 presents the checked
JSON outcomes for reading.
cs1:archive:4:b:yjeccq11uoosc4usd449nso11r:45cndk
19
Seed Library Exchange and one lookup, four ways (SEEDBANK/ib7j)
A fictional seed library tests each lot for germination before listing it in a shared catalog.
The grower circle owns the
germination protocol, which has two revisions. The catalog stewards own the listing rules, which quote the current revision.
This example asks two questions. Which records travel with each task? And does a lookup give the same answer when it runs
through an optional index as when it runs through the registry’s own dictionary? The example is a standalone sample project
with its own scope, fixtures, citation receipt, and replay commands.
The project has scope seedbank/2. Its eight records are in tbl. 23. This fixture assigns separate UUIDs and callsigns to the
two protocol revisions. Within the selected Seed Library views, the revision 1 envelope resolves to its own record in FULL
and misses in both task views. The listing’s citation names revision 2 and binds its exact file bytes.
Table 23: The full registry binds all eight callsigns. Neither task uses the superseded revision, so it appears only in the full
view.
Callsign
Record kind
Role and outgoing links
SEEDBANK
Project
Contains the two tasks, three
documents, and two teams.
49

## Page 51

Callsign
Record kind
Role and outgoing links
GERMINATE
Task
Assigned to GROWERS. Uses
PROTOCOL2.
CATALOG
Task
Assigned to STEWARDS. Uses
PROTOCOL2 and LISTING.
PROTOCOL1
Document
Germination protocol, revision 1.
Authored by GROWERS. No task uses
it.
PROTOCOL2
Document
Germination protocol, revision 2.
Authored by GROWERS.
LISTING
Document
Catalog listing rules. Authored by
STEWARDS.
GROWERS
Entity
Grower circle.
STEWARDS
Entity
Catalog stewards.
LISTING at listing-basis quotes PROTOCOL2 at viability-threshold.
A lot is listed only when at least 80 of 100 sampled seeds germinate.
The receipt pins the two source files by SHA-256. The LISTING digest begins 86538281e59d and the PROTOCOL2 digest
begins 85b96a375a49. Replay checks the quotation at both headings and the source link in the listing rules, then requires the
typed roles and edges in each selected graph.
Portfolio result. FULL includes all eight records. GERMINATION starts at GERMINATE and keeps four: the task, PRO-
TOCOL2, GROWERS, and the project. CATALOG starts at CATALOG and keeps six, adding LISTING and STEWARDS.
PROTOCOL1 is absent from both task views. The citation verifies in FULL and CATALOG. GERMINATION lacks the
typed CATALOG, LISTING, and STEWARDS records, so its citation result is unavailable.
50

## Page 52

Figure 23: Seed Library Exchange at 2026-11-24 12:00 UTC. Rows are exact envelopes for the eight named records. FULL,
GERMINATION, and CATALOG yield eight, four, and six typed rows. The superseded PROTOCOL1 revision is typed only
in FULL. The listing citation verifies in FULL and CATALOG. The canonical replay PNG is 932 by 733 pixels with SHA-256
beginning 1f1e2436a16e.
One lookup, four paths. For each column, replay resolves all eight row envelopes four ways and writes lookup-compariso
n.json. The first path is the exact lookup of Definition 27. The second and third use the experimental sidecars of Definition
29: a sorted table, and a piecewise-linear rank model with its verified window. The fourth offers a sidecar that cannot be used
for that registry. In this fixture it is the sidecar built for the neighboring column’s snapshot, and admission refuses it with
the diagnostic stale-parent. The resolver then answers all eight lookups through the exact path, as Proposition 26 requires.
Replay fails unless the four paths return the same identity or the same miss for every row. The two admitted sidecars answer
every lookup with no fallback and no audit mismatch. The index is experimental and outside the installed package, and tbl. 31
records why it stays there.
Reproduce the comparison. From the package root, with CallSigner installed, run the commands below. The first writes
the document revisions, the three pinned snapshot pairs, the export input, the receipt, the lookup comparison, and the exact
JSON and PNG. The second checks each file against the published fixture. Use a fresh directory for --emit.
python examples/case_portfolios/replay.py seedbank --emit build/seedbank
python examples/case_portfolios/replay.py seedbank --verify build/seedbank
The exact catalog-task envelope is shown below. Its row is typed in FULL and CATALOG and absent in GERMINATION.
The other seven envelopes, including the voice and emoji surfaces, are in portfolio.input.json. The receipt supplies all file
digests and the full citation check for each column. Use the canonical PNG in manuscript/figures/supplement-seedbank
.png to check the image digest. fig. 23 presents the checked JSON outcomes for reading.
cs1:seedbank:2:b:nhxk7ph5szx5dnj53zkkqg8jjw:2hjae5
20
Why CallSigner keeps dictionary lookup (LOOKUP)
A registry answers one question: which record, if any, holds this 128-bit value in this scope? The package answers with a hash
map inside each validated snapshot. A large literature replaces such maps and trees with learned models of where keys sit.
This supplement asks whether any of that helps CallSigner. It defines the lookup precisely, measures each step from envelope
to result, tests exact and learned alternatives against the dictionary, and records the decision. The experimental code lives
in experiments/lookup/, outside the installed package. Every measured number below is generated from one source-bound
receipt, experiments/lookup/evidence/measurements.json, taken at the historical pre-1.0.0 commit 873b902da29c on
macOS with CPython 3.15.2.
51

## Page 53

20.1
Rank windows still need an exact match (RANK/exib)
Write a code value as an unsigned integer 𝑥with 0 < 𝑥< 2128 −1. The two excluded values are reserved by the codec.
Definition 26 (Key order and empirical rank). Let a validated snapshot 𝑆in scope (𝑁𝑆, 𝐸𝑆) hold 𝑛distinct values.
Sort them as integers, 𝑘0 < 𝑘1 < ⋯< 𝑘𝑛−1. The empirical rank of any value 𝑥is 𝑟𝑆(𝑥) = |{𝑖∶𝑘𝑖< 𝑥}|, so 𝑟𝑆(𝑘𝑖) = 𝑖and
0 ≤𝑟𝑆(𝑥) ≤𝑛.
Definition 27 (Exact scoped membership). A decoded envelope 𝑐= (𝑁𝑐, 𝐸𝑐, 𝑠𝑐, 𝑥𝑐) is a member of 𝑆when (𝑁𝑐, 𝐸𝑐) =
(𝑁𝑆, 𝐸𝑆) and 𝑥𝑐= 𝑘𝑖for some 𝑖, with equality on all 128 bits. The exact lookup 𝐿𝑆(𝑐) returns the record bound to 𝑘𝑖in that
case. It returns a scope error when the scopes differ and a miss when the scopes agree and no 𝑘𝑖equals 𝑥𝑐. The scope test
comes first.
Definition 28 (Rank predictor and proven error).
A rank predictor for 𝑆is a function 𝑝from values to integers,
computed in integer arithmetic with floor rounding and clamped to [0, 𝑛]. Its proven error is the largest deviation over the
members,
𝜀𝑆(𝑝) = max
0≤𝑖<𝑛|𝑝(𝑘𝑖) −𝑖|.
(49)
The maximum is evaluated over every member after the predictor is built. A declared target used during construction is a
design parameter. Only the evaluated maximum is used for search.
Definition 29 (Validated candidate window). For a predictor 𝑝with proven error 𝜀= 𝜀𝑆(𝑝), the candidate window of 𝑥
is the inclusive index range
𝑊𝑆(𝑥) = [max(0, 𝑝(𝑥) −𝜀), min(𝑛−1, 𝑝(𝑥) + 𝜀)].
(50)
It contains at most 2𝜀+ 1 positions. A windowed lookup searches the sorted values at those positions for equality with 𝑥.
Proposition 25 (A window search is exact for hits and misses). For every member, 𝑖∈𝑊𝑆(𝑘𝑖). Consequently a
windowed lookup finds every member, and a window that holds no value equal to 𝑥proves that 𝑥is not in 𝑆.
Argument. By eq. 49, |𝑝(𝑘𝑖) −𝑖| ≤𝜀, so 𝑖lies between 𝑝(𝑘𝑖) −𝜀and 𝑝(𝑘𝑖) + 𝜀, and 0 ≤𝑖≤𝑛−1 keeps it inside the clamped
range of eq. 50. If 𝑥were a member 𝑘𝑗then 𝑗∈𝑊𝑆(𝑥) and the search would find it. The contrapositive is the negative
claim. No assumption about the distribution of keys or queries is used: the guarantee comes from evaluating the error on the
complete member set. A statistical model of the keys can predict how large 𝜀will be. It cannot replace the evaluation.
Proposition 26 (An optional index cannot change a result). Let a resolver hold a validated snapshot 𝑆and optionally
a sidecar. If the sidecar passes admission against 𝑆, the resolver’s answer for every decoded envelope equals 𝐿𝑆(𝑐). If the
sidecar is absent or fails admission, the resolver calls 𝐿𝑆directly. In both cases results and errors equal those of Definition 27.
Argument. Admission recomputes, from 𝑆itself, that the sidecar’s values are strictly increasing, that its references are a
permutation of the entries, that each value equals the value of the entry it references, and that the stored error is at least
the evaluated error. The first three make the sidecar’s table equal to the sorted values of Definition 26 with correct record
references. The fourth gives Proposition 25. The resolver applies the same scope test before searching. A digest over the
sidecar bytes plays no part in this argument. The Seed Library replay in the preceding supplement checks the statement on
a fixture, including a sidecar that admission refuses.
Proposition 27 (Expected error of a single uniform line). Assume the 𝑛values are independent and uniform on the
value space, the ideal-output model for HMAC-derived values. For the predictor 𝑝(𝑥) = ⌊𝑥𝑛/2128⌋, the proven error grows as
√𝑛, with expectation approaching √𝜋/2 ln 2 √𝑛≈0.87√𝑛.
Argument. The error at 𝑘𝑖is 𝑛times the gap between the uniform distribution function and the empirical one at that point,
up to rounding. Its maximum over members is √𝑛times the Kolmogorov statistic, whose limiting distribution has mean
√𝜋/2 ln 2 [Marsaglia et al., 2003]. This is a statement about a prior. Assigned values need not satisfy it, and tbl. 26 shows
populations for which a single line is useless. It is also not a security statement: nothing in the guarantee of Proposition 25
depends on it.
Definition 30 (Break-even lookup count). Let 𝐵be the time to build a sidecar for one snapshot, 𝐴the time to admit it
in one process, 𝑒the exact lookup time and 𝑎the lookup time through the sidecar, all in seconds, with 𝑎including the window
search and final equality test. If 𝑃processes load the sidecar during the snapshot’s lifetime, the sidecar repays its cost after
𝑀∗= 𝐵+ 𝑃𝐴
𝑒−𝑎
lookups when 𝑒> 𝑎,
(51)
and never when 𝑒≤𝑎.
52

## Page 54

20.2
Benchmark decoding, admission, and lookup (COSTS/xsyp)
The steps are separated in tbl. 24 and fig. 24. The timings are medians from one machine. The Samples column lists the
exact run and probe counts for each operation. Timed lookups are checked against the dictionary. The clock resolves 42 ns,
so values near that size are quantized. The full report gives p95, p99, and the spread across runs.
Table 24: Median cost of each step, measured. A new process pays interpreter start, imports, and snapshot validation before
its first lookup.
Operation
Median
Samples
Exact lookup, decoded hit
167 ns
7 runs of 4,017
Wrong-scope rejection
291 ns
7 runs of 500
Exact lookup, decoded miss
458 ns
7 runs of 983
Decode one envelope
5.0 𝜇s
7 runs of 5,000
Graph resolve from an envelope
5.2 𝜇s
7 runs of 420
CLI lookup, process reused
632.0 𝜇s
7 runs of 60
Export 7 by 3 with PNG
19.6 ms
7 exports
CLI lookup, new process, 7 entries
98.5 ms
15 processes
Export 24 by 8 with PNG
103.1 ms
7 exports
Validate a 10,000-entry registry
56.9 ms
3 loads
CLI lookup, new process, 10,000 entries
167.7 ms
15 processes
Validate a 37,717-entry registry
223.3 ms
3 loads
Full schema validation alone, 37,717 entries
1.43 s
3 passes
Figure 24: Measured median time per operation on a logarithmic axis, from the receipt at commit 873b902da29c. The first
row marks the exact lookup of an already-decoded value. The last row measures full schema validation in isolation. The
preceding table reports sample counts. These timings describe one machine and interpreter.
Three results stand out. The exact lookup of a decoded value takes 167 ns. Decoding the envelope first takes 5.0 𝜇s, about
30 times as long, because the checksum and canonical-form checks run in interpreted code. And admitting a snapshot costs
far more than any lookup in it: full JSON Schema validation of a registry at the byte limit takes 1.43 s.
That last cost was the limiting phase, so the package now avoids most of it. At import it compiles each bundled schema into
a plain check that answers one question: is this data clearly valid? The check handles only the unambiguous case of every
keyword the schemas use, on plain strings, integers, lists, and objects, and it refuses to compile a schema that uses any other
53

## Page 55

keyword. When it says yes, the full validator is skipped. When it does not, the full validator runs and alone decides, so every
rejection and every diagnostic is the one the validator has always produced.
Proposition 28 (A fast acceptance check cannot change admission). Let 𝑉(𝑑) be the full validator’s verdict on data
𝑑and 𝐹(𝑑) the compiled check’s. Admission accepts 𝑑when 𝐹(𝑑) ∨𝑉(𝑑). If 𝐹(𝑑) ⇒𝑉(𝑑) for every 𝑑, admission accepts
exactly the data that 𝑉accepts, and every rejection is issued by 𝑉.
Argument. Under the implication, 𝐹∨𝑉is equivalent to 𝑉. A rejection occurs only when 𝐹(𝑑) is false, and then 𝑉runs and
rejects. The implication itself is argued keyword by keyword, since each compiled check is the validator’s own rule restricted
to inputs where that rule has one reading: a pattern is searched with the same regular-expression call, a format is judged by
the same checker object, and an integer must be a plain integer, so an integral float is left to the validator. The test suite
then looks for a counterexample. It replaces every position of a valid registry and a valid graph with each of 66 hostile values,
applies structural edits, and adds 4,000 compound mutations of each document, and it requires that no mutant accepted by
𝐹is rejected by 𝑉. That search is evidence for the implication. It is not a proof of it.
On the registry at the byte limit the compiled check takes 76.3 ms, about one part in 19 of the full validation, and the whole
load now takes 223.3 ms.
Decoding was the next cost in line, and it is lighter as well. The package parses each surface through tables built once from
the public alphabets, keeps the checksum state of an envelope prefix it has already seen, and advances the checksum two
symbols at a step. The same decoding stated one symbol at a time, with the checksum recomputed from the prefix, takes
13.9 𝜇s on the same envelopes, 2.8 times the 5.0 𝜇s of the shipped decoder. Every measured envelope shares one scope, so the
prefix state is always the kept one, as it is for a resolver bound to a single registry. The two decoders return the same result,
or the same error, on every envelope and every edited envelope the tests compare.
Proposition 29 (The checksum may advance two symbols at a step). Let 𝑇(𝑠) = 25(𝑠mod 225) ⊕𝐺(⌊𝑠/225⌋) be
one checksum step on a 30-bit state with a zero symbol, where 𝐺combines the generators selected by its five-bit argument,
and let a step with symbol 𝑎< 25 be 𝑇(𝑠) ⊕𝑎. Write 𝑠= 220ℎ+ 𝑙with 𝑙< 220. After symbols 𝑎and then 𝑏the state is
210𝑙⊕(25𝑎⊕𝑏) ⊕𝑇(𝑇(220ℎ)).
Argument. A shift, a mask, and an exclusive-or of generators chosen bit by bit are each linear over the two-element field, so
𝑇is linear and 𝑇(𝑇(𝑠) ⊕𝑎) ⊕𝑏= 𝑇(𝑇(220ℎ)) ⊕𝑇(𝑇(𝑙)) ⊕𝑇(𝑎) ⊕𝑏. Both 𝑎and 25𝑙are below 225, so no generator is selected
for them: 𝑇(𝑎) = 25𝑎and 𝑇(𝑇(𝑙)) = 210𝑙. The remaining term depends on the ten bits of ℎalone, so the package tabulates
it, and the tests compare all 1,024 entries with two single steps.
Table 25: Largest admitted population by entry shape, with label length in characters and canonical bytes per entry, measured
by loading one entry more and one entry fewer. The 5 MiB canonical-byte limit binds before the 100,000-entry ceiling in every
row.
Label length
Tags
Bytes per entry
Entries admitted
Binding limit
One more entry
5
0
134
39,124
bytes
rejected
11
0
139
37,717
bytes
rejected
32
2
177
29,619
bytes
rejected
32
8
231
22,695
bytes
rejected
The entry ceiling is therefore not the working limit. With realistic labels and tags a registry holds between 22,695 and 39,124
entries. At that size one dictionary lookup is a vanishing share of the admission that precedes it.
20.3
How derived and structured keys differ (GEOMETRY/p9h4)
A learned index is a model of key geometry, which tbl. 26 measures for four populations: HMAC-derived values, a dense
counter, sixteen clustered issuers, and timestamp-shaped values. The first is what CallSigner issues. The others are assigned
values a registry would also accept. Every population is synthetic. The workload generator experiments/lookup/corpus
.py builds each one deterministically: the derived values with the CallSigner derivation under a published fixture seed, the
clustered and timestamp-shaped values from SHA-256 in counter mode under the same seed, and the dense counter from a
fixed start. The seed protects nothing, so anyone can regenerate the keys and compare them with the key digests that the
measurement receipt records.
54

## Page 56

Table 26: Largest rank residual of the single uniform line of Proposition 27, and the fraction of empty buckets in a prefix
directory, measured. “Expected” columns are the uniform model’s theoretical values.
Population
Keys
Residual max
Expected max
Empty prefixes
Expected empty
derived
1,000
20
28
0.027
0.020
derived
10,000
68
87
0.092
0.087
derived
1,000,000
1,135
869
0.022
0.022
assigned-dense
1,000
999
28
0.996
0.020
assigned-dense
10,000
9,999
87
1.000
0.087
assigned-dense
1,000,000
999,994
869
1.000
0.022
assigned-clustered
1,000
333
28
0.938
0.020
assigned-clustered
10,000
3,556
87
0.996
0.087
assigned-clustered
1,000,000
359,702
869
1.000
0.022
assigned-timestamped
1,000
994
28
0.996
0.020
assigned-timestamped
10,000
9,940
87
1.000
0.087
assigned-timestamped
1,000,000
993,998
869
1.000
0.022
Figure 25: Largest rank error of the uniform predictor against population size. Four panels share logarithmic axes. The
dashed line is the theoretical expectation 0.87√𝑛for independent uniform values. The solid line 𝑛marks the no-information
scale. Each point is one deterministic population.
Derived values follow the uniform model: at 1,000,000 keys the measured maximum is 1,135 against an expected 869. Clustered
assigned values miss by 359,702 positions at the same size. Key geometry and query popularity are separate. The traces draw
popularity from a fixed shuffle, so the most requested member is unrelated to the smallest value, and a skewed trace changes
cache behavior without changing where keys sit. Human labels are a third population. They have prefixes and suﬀixes by
design, but no lookup uses them: a label is read after a value resolves.
20.4
Compare exact and learned indexes at registry scale (BACKENDS/druq)
Each structure below is built on the same sorted keys and checked against the dictionary on every probe, including both
ends of the range and values adjacent to members. The rank models are a greedy piecewise-linear fit with exact integer
slope bounds, a recursive index over those segments in the manner of the PGM-index [Ferragina and Vinciguerra, 2020], and
an error-bounded spline behind a radix table in the manner of RadixSpline [Kipf et al., 2020]. The declared error of eight
positions is the setting Bourbon reports using [Dai et al., 2020]. These are pure-Python implementations compared with
55

## Page 57

CPython’s built-in dictionary and binary search, which run in C. The comparison is the one that matters for this package
and says nothing about native implementations.
Table 27: Structures on 10,000 derived keys, measured on the held-out uniform trace. Index size is 16 serialized bytes per
key plus model parameters for compact structures. The dictionaries have no compact serialized form, so the table gives their
resident sizes. Skewed-trace latency, resident size, and build time are in docs/research/lookup-evidence.md.
Structure
p50
p99
p50 miss
Index size
Segments
Proven error
dict hex
208 ns
292 ns
167 ns
1.2 MiB
dict int
83 ns
166 ns
83 ns
991.0 KiB
sorted bisect
167 ns
250 ns
167 ns
156.2 KiB
prefix directory
167 ns
250 ns
208 ns
172.3 KiB
uniform interpolation
250 ns
334 ns
291 ns
156.3 KiB
68
piecewise linear, 𝜀= 8
333 ns
500 ns
333 ns
158.4 KiB
50
8
recursive linear, 𝜀= 8
708 ns
917 ns
708 ns
158.4 KiB
50
8
radix spline, 𝜀= 8
458 ns
584 ns
500 ns
174.6 KiB
118
8
Table 28: The same structures on an isolated array of 1,000,000 derived keys, a research corpus that no registry could hold.
The hexadecimal-keyed dictionary is omitted at this size.
Structure
p50
p99
p50 miss
Index size
Segments
Proven error
dict int
125 ns
375 ns
83 ns
108.6 MiB
sorted bisect
375 ns
708 ns
334 ns
15.3 MiB
prefix directory
208 ns
292 ns
208 ns
16.3 MiB
uniform interpolation
667 ns
1.2 𝜇s
375 ns
15.3 MiB
1,135
piecewise linear, 𝜀= 8
583 ns
958 ns
417 ns
15.5 MiB
5,187
8
recursive linear, 𝜀= 8
958 ns
1.4 𝜇s
833 ns
15.5 MiB
5,187
8
radix spline, 𝜀= 8
667 ns
959 ns
542 ns
15.5 MiB
11,559
8
56

## Page 58

Figure 26: Bytes per key and p99 lookup latency for each exact structure at two derived population sizes, drawn on shared
scales. The dict-hex and dict-int sizes are resident bytes per key. The other sizes are serialized bytes per key. The shaded row
marks the shipped hex dictionary. The research-size trace omits that dictionary. Rank models use a declared error of eight
positions. Latencies are the medians of per-run p99 values from 7 runs on one machine.
At registry size the hexadecimal dictionary answers in 208 ns and a dictionary keyed by the integer value in 83 ns. Binary
search over the sorted table takes 167 ns and the piecewise-linear model 333 ns. The model needs only 50 segments, but
predicting a position costs a segment search and a wide multiplication, and the search it saves is a handful of comparisons. A
sorted table does shrink the index from 1.2 MiB to 156.2 KiB. That saving is small beside the rest of the snapshot: loading
the same registry adds 16.0 MiB of resident memory, and the validated records stay resident either way. Keying the dictionary
by the integer value instead of hexadecimal text would save 125 ns per lookup, which is 2.5% of one decode, so the shipped
key stays. At 1,000,000 keys the models keep their error bound with one segment per 193 keys. The five full runs in experime
nts/lookup/evidence/replicates.json span the historical commits 5bf7eef1, df91e78d, 4cb38242, 54636b9d, 873b902d
on macOS with CPython 3.15.2. The last run supplies this supplement’s pre-1.0.0 measurements. Across those runs, no
structure beat the integer-keyed dictionary on median or p99 latency for any registry-size population. On the research array,
the ordering was not stable: in one of the runs the piecewise linear and the prefix directory beat the integer-keyed dictionary
on median or tail latency, so no ordering is claimed at that size.
A filter in front of the lookup fares no better.
Table 29: Membership filters at ten bits per key. AUC uses the training-negative split. Observed false-positive rates, probe
latency, and miss latency use held-out negatives. The prefix-score filter models the member density of each 12-bit value prefix.
An AUC at or below 0.5 indicates no useful discrimination in the intended score direction.
Population
Negatives
Train AUC
Bloom rate
Prefix-score rate
Bloom probe
Dictionary miss
derived
uniform
0.51
0.88%
53.80%
792 ns
83 ns
derived
near-
member
0.33
0.90%
61.10%
791 ns
83 ns
assigned-clustered
uniform
1.00
0.84%
0.00%
750 ns
83 ns
assigned-clustered
near-
member
0.37
0.62%
0.88%
750 ns
83 ns
A Bloom filter [Bloom, 1970] probe takes 792 ns and the dictionary miss it would avoid takes 83 ns. In front of a memory-
mapped sorted file the filter does save time, 833 ns against 1.2 𝜇s, but that file is not an admitted snapshot. The learned variant
57

## Page 59

follows the partitioned design [Vaidya et al., 2020, Mitzenmacher, 2018] with a density score that is cheap to compute exactly.
For derived values the score has an AUC of 0.51, consistent with the expected null result for the output of a pseudorandom
function. For clustered assigned values against uniform negatives the AUC is 1.00 and the false-positive rate falls to 0.00%.
Against negatives adjacent to members the AUC is 0.37 and the rate is 0.88%, no better than the plain filter’s 0.62%. The
gain depends on the query distribution, which a registry does not control.
Table 30: Sidecars on 10,000 derived entries. “Via sidecar” and “Exact” are median lookup times measured through the
resolver. “Break-even” is the lookup count of eq. 51 for one process.
Sidecar
Bytes
Build
Admit
Via sidecar
Exact
Break-even
sorted
195.4 KiB
4.3 ms
3.8 ms
458 ns
167 ns
never
piecewise-linear
197.6 KiB
8.4 ms
5.3 ms
625 ns
167 ns
never
By Definition 30 the sidecar never repays its cost here, because the lookup through it is slower than the exact lookup.
20.5
Why exact lookup stays a dictionary (DECISION/z6w6)
Table 31: Adoption decisions for the immutable offline snapshot, under the promotion rule that a candidate must match the
oracle exactly, stay within its budgets, and improve a named workload end to end on a held-out trace.
Track
Outcome
Measured basis
Compact sorted table
Closed, negative result
Never faster than the integer-keyed
dictionary at registry size; median 167
ns against 208 ns for the shipped
dictionary; the index bytes it saves are
small beside the resident records
Integer-keyed dictionary
Not adopted
Saves 125 ns per lookup, 2.5% of one
decode
Prefix directory
Closed, negative result
No faster than binary search at registry
size
Piecewise-linear, recursive, and spline
rank models
Closed, negative result
Correct under Proposition 25; none
beats the integer-keyed dictionary on
median or p99 at registry size in any
run
Verifiable sidecar and its cache
Kept as an experiment
Admission and fallback behave as
Proposition 26 states; break-even is
never reached
Bloom filter before the lookup
Closed, negative result
A probe costs more than the dictionary
miss it avoids
Learned filters
Closed, null result for derived values
No classifier signal in pseudorandom
values; gains on clustered values
depend on the negatives
Envelope decoding
Improved in the package
Table lookups and a two-symbol
checksum step decode in 5.0 𝜇s, against
13.9 𝜇s one symbol at a time, with the
same results and errors
Snapshot admission
Improved in the package
A check compiled from the bundled
schema confirms clearly valid input in
76.3 ms at capacity, against 1.43 s for
the full validator, which still decides
everything else
Mutable, high-churn registry
Deferred
No workload; a full rebuild at capacity
takes 223.3 ms
The package keeps its dictionary. The two phases worth engineering are decoding and admission, and neither is a lookup
structure. Retaining the exact baseline is the outcome the promotion rule produces. The decision for a prospective mutable
registry is separate and deferred until a workload exists.
58

## Page 60

Figure 27: Authority and fallback for one lookup. The package uses the validated registry’s exact dictionary. An experimental
sidecar can narrow the search after scope matches and must compare the complete value. When the sidecar is stale, damaged,
over budget, or absent, the experimental resolver records the reason and uses the dictionary.
20.6
Prior work on learned lookup and filters (RELATED/6zdr)
Learned indexes over immutable sorted data. Kraska et al. proposed replacing index structures with models of the key
distribution and introduced the learned Bloom filter [Kraska et al., 2018]. The PGM-index gives an 𝜀-approximate position
with an exact search inside ±𝜀, built from an optimal streaming piecewise-linear approximation, with worst-case space and
time bounds [Ferragina and Vinciguerra, 2020]. RadixSpline builds an error-bounded spline in one pass, with the spline error
and the radix table size as its only parameters, evaluated on 64-bit keys [Kipf et al., 2020]. Marcus et al. benchmark learned
indexes against tuned traditional baselines on real datasets and report size-against-latency sweeps [Marcus et al., 2021]. The
structures measured here follow these designs at the level of their published descriptions. They use greedy segmentation and
128-bit integer arithmetic, so their segment counts are upper bounds on what the optimal constructions would need.
Log-structured storage. The LSM-tree trades read cost for sequential writes [O’Neil et al., 1996], and WiscKey separates
keys from values to keep the sorted structure small [Lu et al., 2016]. Bourbon adds a piecewise-linear model per file with an
error bound of eight positions and a cost-benefit analyzer that decides whether a file will live long enough to repay training. It
reports lookups 1.23 to 1.78 times faster than WiscKey on read-only in-memory workloads with 16-byte keys [Dai et al., 2020].
DobLIX [Heidari et al., 2025] and Zhao et al. [Zhao et al., 2026] revisit the integration; the latter argues for tuning the learned
index and compaction together. The EDBT 2026 benchmark reports that gains shrink for small position boundaries and
larger memory budgets, that rebuild cost is significant for small entries, and that some learned indexes exceed fence-pointer
memory for short keys [Liu et al., 2026]. All of these serve a store under churn on a native engine, and the learned-index
evaluations among them use datasets of 21.9 million to 800 million keys. A CallSigner snapshot is immutable, holds at most
39,124 entries for the entry shapes in tbl. 25, and is read by an interpreter. The idea that transfers is Bourbon’s cost-benefit
rule, stated for one snapshot in eq. 51.
Two populations. These systems learn from keys that have structure: timestamps, identifiers, coordinates. HMAC-derived
values have none by construction, and Proposition 27 with tbl. 26 shows the consequence: one line already fits them as well
as the square-root law allows, and more segments buy little. Human labels do have structure, but they are not lookup keys.
Approximate membership. Bloom filters [Bloom, 1970] and Cuckoo filters [Fan et al., 2014] answer membership with
one-sided error. Learned variants add a classifier in front of a backup filter [Kraska et al., 2018, Mitzenmacher, 2018, Vaidya
et al., 2020]. Naor and Yogev analyze Bloom filters against an adversary who chooses queries adaptively [Naor and Yogev,
2015], and Almashaqbeh et al. extend that analysis to learned filters with constructions that keep secret keys the adversary
cannot read [Almashaqbeh et al., 2025]. Those guarantees concern a filter’s false-positive rate when someone else can query
it. A registry holder runs lookups locally and holds the whole set, so there is no such oracle to defend.
59

## Page 61

Adversarial keys. Kornaropoulos et al. show that a party who chooses which keys enter a learned index can degrade it
[Kornaropoulos et al., 2022]. CallSigner draws one design rule from that work: every model has hard limits on segments, bytes,
and build time, and a build that reaches a limit gives up and the exact path answers.
Confidential deployment. LETIndex places part of a learned index inside a trusted execution environment in a four-page
demonstration paper [Cao et al., 2025]. Du et al. build a learned index from a differentially private frequency curve in a
preprint [Du et al., 2024], on the standard definition of Dwork et al. [Dwork et al., 2006]. Neither applies to an offline package
that releases exact snapshots to parties who are meant to read them. docs/research/conditional-tracks.md records the
requirements each would need before it became relevant, and docs/research/claim-ledger.md lists every cited source with
its publication status and the scope of each claim. Preprints are marked as such in the bibliography.
21
Execution evidence
The following is caller-supplied execution evidence for the exact source commit used by this build. The renderer checks the
source binding and records the report digest; it does not independently rerun or certify the reported commands.
Report SHA-256: ae65db47c0db82d0551cba97bfb190af143cfe2221302e70223ed00a1ace6a4e.
{
"checked_at": "2026-12-07T22:14:10+00:00",
"coverage": {
"missing_lines": 19,
"num_branches": 524,
"num_partial_branches": 9,
"num_statements": 1487,
"percent_covered": 98.61
},
"gates_passed": true,
"provenance": {
"command": "python scripts/check_source.py (complete local source gate)",
"interpreter": "CPython 3.15.2, darwin arm64",
"note": "Public fixture/test results and non-secret environment metadata only.",
"runner": "GitVault qualified offline test runner (network denied except loopback)",
"tree": "clean at ffc76a4b4955363c9ab169dfdfa6fc74f87d928d"
},
"source_commit": "ffc76a4b4955363c9ab169dfdfa6fc74f87d928d",
"source_unchanged": true,
"tests": {
"collected_and_passed": 619,
"failed": 0,
"skipped": 0
}
}
22
References (REFERENCES)
Ghada Almashaqbeh, Allison Bishop, and Hayder Tirmazi. Adversary resilient learned bloom filters. In Advances in Cryptology
– ASIACRYPT 2025, Lecture Notes in Computer Science, pages 171–202. Springer Nature Singapore, 2025. doi: 10.1007/978-
981-95-5096-8_6.
Mário S. Alvim, Konstantinos Chatzikokolakis, Catuscia Palamidessi, and Geoffrey Smith. Measuring information leakage
using generalized gain functions. In 2012 IEEE 25th Computer Security Foundations Symposium, pages 265–279. IEEE,
2012. doi: 10.1109/CSF.2012.26. URL https://homepages.dcc.ufmg.br/~msalvim/publications/2012-CSF.pdf.
Annabelle Backman, Justin Richer, and Manu Sporny. HTTP message signatures. Technical Report RFC 9421, RFC Editor,
February 2024. URL https://www.rfc-editor.org/rfc/rfc9421.html.
Mihir Bellare. New proofs for NMAC and HMAC: Security without collision-resistance. In Cynthia Dwork, editor, Advances
in Cryptology – CRYPTO 2006, volume 4117 of Lecture Notes in Computer Science, pages 602–619. Springer, 2006. doi:
10.1007/11818175_36. URL https://eprint.iacr.org/2006/043.
Mihir Bellare, Ran Canetti, and Hugo Krawczyk. Keying hash functions for message authentication. In Advances in Cryptology
– CRYPTO ’96, volume 1109 of Lecture Notes in Computer Science, pages 1–15. Springer, 1996. doi: 10.1007/3-540-68697-
5_1. URL https://cseweb.ucsd.edu/~mihir/papers/kmd5.pdf. Author’s extended version.
60

## Page 62

David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272, 1953. doi:
10.1214/aoms/1177729032. URL https://doi.org/10.1214/aoms/1177729032.
Burton H. Bloom. Space/time trade-offs in hash coding with allowable errors. Communications of the ACM, 13(7):422–426,
1970. doi: 10.1145/362686.362692.
Tim Bray. The JavaScript Object Notation (JSON) data interchange format. Technical Report RFC 8259, RFC Editor, 2017.
URL https://www.rfc-editor.org/rfc/rfc8259.html.
Shuting Cao, Zeping Niu, and Guoliang Li. LETIndex: A secure learned index with TEE. Proceedings of the VLDB Endowment,
18(12):5403–5406, 2025. doi: 10.14778/3750601.3750682.
Alissa Cooper, Hannes Tschofenig, Bernard Aboba, Jon Peterson, John Morris, Marit Hansen, and Rhys Smith. Privacy
considerations for internet protocols. Technical Report RFC 6973, RFC Editor, 2013. URL https://www.rfc-editor.org/rfc
/rfc6973.html.
Yifan Dai, Yien Xu, Aishwarya Ganesan, Ramnatthan Alagappan, Brian Kroth, Andrea C. Arpaci-Dusseau, and Remzi H.
Arpaci-Dusseau. From WiscKey to Bourbon: A learned index for log-structured merge trees. In 14th USENIX Symposium
on Operating Systems Design and Implementation (OSDI 20), pages 155–171. USENIX Association, 2020. URL https:
//www.usenix.org/conference/osdi20/presentation/dai.
Alex Davidson, Armando Faz-Hernandez, Nick Sullivan, and Christopher A. Wood.
Oblivious pseudorandom functions
(OPRFs) using prime-order groups. RFC 9497, Internet Research Task Force, 2023. URL https://www.rfc-editor.org
/rfc/rfc9497.html.
Kyzer Davis, Brad Peabody, and Paul Leach. Universally unique IDentifiers (UUIDs). Technical Report RFC 9562, RFC
Editor, May 2024. URL https://www.rfc-editor.org/rfc/rfc9562.html.
L. Peter Deutsch. DEFLATE compressed data format specification version 1.3. RFC 1951, RFC Editor, 1996. URL https:
//www.rfc-editor.org/rfc/rfc1951.
Yevgeniy Dodis, Rafail Ostrovsky, Leonid Reyzin, and Adam Smith. Fuzzy extractors: How to generate strong keys from
biometrics and other noisy data.
SIAM Journal on Computing, 38(1):97–139, 2008.
doi: 10.1137/060651380.
URL
https://cs-web.bu.edu/fac/reyzin/papers/fuzzy.pdf.
Jianzhang Du, Tilak Mudgal, Rutvi Rahul Gadre, Yukui Luo, and Chenghong Wang. Differentially private learned indexes,
2024. Preprint.
Cynthia Dwork, Frank McSherry, Kobbi Nissim, and Adam Smith. Calibrating noise to sensitivity in private data analysis. In
Theory of Cryptography (TCC 2006), Lecture Notes in Computer Science, pages 265–284. Springer Berlin Heidelberg, 2006.
doi: 10.1007/11681878_14.
Donald Eastlake, Jeffrey Schiller, and Steve Crocker. Randomness requirements for security. Technical Report RFC 4086,
RFC Editor, 2005. URL https://www.rfc-editor.org/rfc/rfc4086.html.
Bin Fan, David G. Andersen, Michael Kaminsky, and Michael D. Mitzenmacher.
Cuckoo filter: Practically better than
bloom. In Proceedings of the 10th ACM International on Conference on emerging Networking Experiments and Technologies
(CoNEXT), pages 75–88. ACM, 2014. doi: 10.1145/2674005.2674994.
Stephen Farrell, Dirk Kutscher, Christian Dannewitz, Borje Ohlman, Ari Keranen, and Phillip Hallam-Baker. Naming things
with hashes. Technical Report RFC 6920, RFC Editor, 2013. URL https://www.rfc-editor.org/rfc/rfc6920.html.
Paolo Ferragina and Giorgio Vinciguerra. The PGM-index: a fully-dynamic compressed learned index with provable worst-case
bounds. Proceedings of the VLDB Endowment, 13(8):1162–1175, 2020. doi: 10.14778/3389133.3389135.
Peter Gaži, Krzysztof Pietrzak, and Michal Rybár. The exact PRF-security of NMAC and HMAC. In Juan A. Garay and
Rosario Gennaro, editors, Advances in Cryptology – CRYPTO 2014, volume 8616 of Lecture Notes in Computer Science,
pages 113–130. Springer, 2014. doi: 10.1007/978-3-662-44371-2_7. URL https://eprint.iacr.org/2014/578.
Sharon Goldberg, Leonid Reyzin, Dimitrios Papadopoulos, and Jan Včelák. Verifiable random functions (VRFs). Technical
Report RFC 9381, RFC Editor, August 2023. URL https://www.rfc-editor.org/rfc/rfc9381.html.
Shafi Goldwasser, Silvio Micali, and Ronald L. Rivest. A digital signature scheme secure against adaptive chosen-message
attacks. SIAM Journal on Computing, 17(2):281–308, 1988. doi: 10.1137/0217017. URL https://people.csail.mit.edu/rives
t/pubs/GMR88.pdf.
Alireza Heidari, Amirhossein Ahmadi, and Wei Zhang. DobLIX: A dual-objective learned index for log-structured merge trees.
Proceedings of the VLDB Endowment, 18(11):3965–3978, 2025. doi: 10.14778/3749646.3749667.
61

## Page 63

Simon Josefsson. The Base16, Base32, and Base64 data encodings. Technical Report RFC 4648, RFC Editor, 2006. URL
https://www.rfc-editor.org/rfc/rfc4648.html.
Tomas Kalibera and Richard E. Jones. Rigorous benchmarking in reasonable time. In Proceedings of the 2013 International
Symposium on Memory Management, pages 63–74. ACM, 2013. doi: 10.1145/2464157.2464160. URL https://kar.kent.ac.
uk/33611/.
Andreas Kipf, Ryan Marcus, Alexander van Renen, Mihail Stoian, Alfons Kemper, Tim Kraska, and Thomas Neumann.
RadixSpline: A single-pass learned index, 2020. Workshop paper, aiDM 2020, per the arXiv record.
Neal Koblitz and Alfred Menezes. Another look at HMAC. Journal of Mathematical Cryptology, 7(3):225–251, 2013. doi:
10.1515/jmc-2013-5004. URL https://www.degruyterbrill.com/document/doi/10.1515/jmc-2013-5004/html.
Evgenios M. Kornaropoulos, Silei Ren, and Roberto Tamassia. The price of tailoring the index to your data: Poisoning attacks
on learned index structures. In Proceedings of the 2022 International Conference on Management of Data (SIGMOD ’22),
pages 1331–1344, 2022. doi: 10.1145/3514221.3517867.
Tim Kraska, Alex Beutel, Ed H. Chi, Jeffrey Dean, and Neoklis Polyzotis.
The case for learned index structures.
In
Proceedings of the 2018 International Conference on Management of Data (SIGMOD ’18), pages 489–504, 2018.
doi:
10.1145/3183713.3196909.
Hugo Krawczyk, Mihir Bellare, and Ran Canetti. HMAC: Keyed-hashing for message authentication. Technical Report RFC
2104, RFC Editor, February 1997. URL https://www.rfc-editor.org/rfc/rfc2104.html.
Ben Laurie, Eran Messeri, and Rob Stradling. Certificate transparency version 2.0. Technical Report RFC 9162, RFC Editor,
December 2021. URL https://www.rfc-editor.org/rfc/rfc9162.html.
Junfeng Liu, Jiarui Ye, Mengshi Chen, Meng Li, and Siqiang Luo. Evaluating learned indexes in LSM-tree systems: Bench-
marks, insights and design choices. In Proceedings of the 29th International Conference on Extending Database Technology
(EDBT 2026), Tampere, Finland, March 2026. OpenProceedings.org. doi: 10.48786/edbt.2026.16.
Lanyue Lu, Thanumalayan Sankaranarayana Pillai, Andrea C. Arpaci-Dusseau, and Remzi H. Arpaci-Dusseau. WiscKey:
Separating keys from values in SSD-conscious storage.
In 14th USENIX Conference on File and Storage Technologies
(FAST 16), pages 133–148, Santa Clara, CA, 2016. USENIX Association. URL https://www.usenix.org/conference/fast16
/technical-sessions/presentation/lu.
Ryan Marcus, Andreas Kipf, Alexander van Renen, Mihail Stoian, Sanchit Misra, Alfons Kemper, Thomas Neumann, and
Tim Kraska. Benchmarking learned indexes. Proceedings of the VLDB Endowment, 14(1):1–13, 2021. doi: 10.14778/34214
24.3421425.
George Marsaglia, Wai Wan Tsang, and Jingbo Wang. Evaluating Kolmogorov’s distribution. Journal of Statistical Software,
8(18), 2003. doi: 10.18637/jss.v008.i18.
Michael Mitzenmacher. A model for learned bloom filters and optimizing by sandwiching. In Advances in Neural Information
Processing Systems 31 (NeurIPS 2018), 2018.
Luc Moreau and Paolo Missier. PROV-DM: The PROV data model. W3C Recommendation, 2013. URL https://www.w3.o
rg/TR/2013/REC-prov-dm-20130430/.
Moni Naor and Eylon Yogev. Bloom filters in adversarial environments. In Advances in Cryptology – CRYPTO 2015, volume
9216 of Lecture Notes in Computer Science, pages 565–584, 2015. doi: 10.1007/978-3-662-48000-7_28.
National Institute of Standards and Technology. Secure hash standard (SHS). Technical Report FIPS 180-4, National Institute
of Standards and Technology, 2015. URL https://csrc.nist.gov/pubs/fips/180-4/upd1/final.
Mark Nottingham. Web linking. Technical Report RFC 8288, RFC Editor, 2017. URL https://www.rfc-editor.org/rfc/rfc82
88.html.
Magnus Nystrom. Identifiers and test vectors for HMAC-SHA-224, HMAC-SHA-256, HMAC-SHA-384, and HMAC-SHA-512.
Technical Report RFC 4231, RFC Editor, December 2005. URL https://www.rfc-editor.org/rfc/rfc4231.html.
Patrick O’Neil, Edward Cheng, Dieter Gawlick, and Elizabeth O’Neil.
The log-structured merge-tree (LSM-tree).
Acta
Informatica, 33(4):351–385, 1996. doi: 10.1007/s002360050048.
Zooko O’Whielacronx. Human-oriented base-32 encoding, 2009. URL https://philzimmermann.com/docs/human-oriented-
base-32-encoding.txt. Version 0.9.4.6.
Alfréd Rényi. On measures of entropy and information. In Proceedings of the Fourth Berkeley Symposium on Mathematical
Statistics and Probability, volume 1, pages 547–561. University of California Press, 1961. URL https://digicoll.lib.berkeley.
edu/record/112906.
62

## Page 64

Phillip Rogaway and Thomas Shrimpton.
Cryptographic hash-function basics: Definitions, implications, and separations
for preimage resistance, second-preimage resistance, and collision resistance. In Bimal Roy and Willi Meier, editors, Fast
Software Encryption, volume 3017 of Lecture Notes in Computer Science, pages 371–388. Springer, 2004. doi: 10.1007/978-
3-540-25937-4_24. URL https://web.cs.ucdavis.edu/~rogaway/papers/relates.html.
Anders Rundgren, Bret Jordan, and Samuel Erdtman. JSON canonicalization scheme (JCS). Technical Report RFC 8785,
RFC Editor, 2020. URL https://www.rfc-editor.org/rfc/rfc8785.html.
Jerome H. Saltzer and Michael D. Schroeder. The protection of information in computer systems. Proceedings of the IEEE,
63(9):1278–1308, 1975. doi: 10.1109/PROC.1975.9939. URL https://web.mit.edu/Saltzer/www/publications/protection/.
Jerome H. Saltzer, David P. Reed, and David D. Clark. End-to-end arguments in system design. ACM Transactions on
Computer Systems, 2(4):277–288, 1984. doi: 10.1145/357401.357402. URL https://web.mit.edu/Saltzer/www/publications
/endtoend/endtoend.pdf.
Claude E. Shannon. A mathematical theory of communication. Bell System Technical Journal, 27:379–423 and 623–656, 1948.
URL https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf.
David Shotton.
CiTO, the citation typing ontology.
Journal of Biomedical Semantics, 1(Supplement 1):S6, 2010.
doi:
10.1186/2041-1480-1-S1-S6. URL https://link.springer.com/article/10.1186/2041-1480-1-S1-S6.
Geoffrey Smith. On the foundations of quantitative information flow. In Luca de Alfaro, editor, Foundations of Software
Science and Computational Structures, volume 5504 of Lecture Notes in Computer Science, pages 288–302. Springer, 2009.
doi: 10.1007/978-3-642-00596-1_21. URL https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf.
Alfred Tarski. A lattice-theoretical fixpoint theorem and its applications. Pacific Journal of Mathematics, 5(2):285–309, 1955.
doi: 10.2140/pjm.1955.5.285. URL https://msp.org/pjm/1955/5-2/pjm-v5-n2-p11-s.pdf.
David Temoshok, James Fenton, Yee-Yin Choong, Naomi Lefkovitz, Andrew Regenscheid, Ryan Galluzzo, and Justin Richer.
Digital identity guidelines: Authentication and authenticator management.
Technical Report SP 800-63B-4, National
Institute of Standards and Technology, July 2025. URL https://csrc.nist.gov/pubs/sp/800/63/B/4/final.
The Update Framework. The update framework specification, 2026. URL https://theupdateframework.github.io/specificati
on/v1.0.37/. Version 1.0.37.
Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, and Justin Cappos. in-toto: Providing
farm-to-table guarantees for bits and bytes. In 28th USENIX Security Symposium, pages 1393–1410. USENIX Association,
August 2019. URL https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias.
Unicode Consortium. Unicode emoji. Unicode Technical Standard 51, revision 31, 2026. URL https://www.unicode.org/repo
rts/tr51/tr51-31.html.
Kapil Vaidya, Eric Knorr, Tim Kraska, and Michael Mitzenmacher. Partitioned learned Bloom filter, 2020. Preprint.
Daniel Shawcross Wilkerson. A proposal for proquints: Identifiers that are readable, spellable, and pronounceable, 2009. URL
https://arxiv.org/abs/0901.4016.
World Wide Web Consortium. Portable network graphics (PNG) specification (third edition). W3c recommendation, World
Wide Web Consortium, 2025. URL https://www.w3.org/TR/2025/REC-png-3-20250624/.
Austin Wright, Henry Andrews, and Ben Hutton. JSON Schema Validation: A vocabulary for structural validation of JSON.
JSON Schema vocabulary 2020-12, 2022. URL https://json-schema.org/draft/2020-12/json-schema-validation. Published
16 June 2022.
Pieter Wuille.
BIP 350: Bech32m format for v1+ witness addresses.
Bitcoin Improvement Proposal 350, 2020.
URL
https://github.com/bitcoin/bips/blob/master/bip-0350.mediawiki. BSD-2-Clause specification.
Guangxun Zhao, Yongjie Zhu, Charles Jaranilla, Seehwan Yoo, and Jongmoo Choi. Rethinking learned index and LSM-tree
integration. Proceedings of the VLDB Endowment, 19(11):3034–3047, 2026. doi: 10.14778/3836663.3836671.
63


---
*Extraction method: pymupdf*
