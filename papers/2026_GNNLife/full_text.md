# Full Text: GNN Life: Generalized Notation Notation Models for Healthcare Records and Phenotypes (Release 2026.12.17.post29)

> Extracted from `gnn-life-manuscript-post29.pdf`

> 1 figures extracted to `images/`

---

## Page 1

ACTIVE INFERENCE INSTITUTE  ·  VERIFIED MODEL RELEASE
GNN Life
Generalized Notation Notation for
Healthcare Records and Phenotypes
Reversible record graphs  ·  state-space matrices  ·  exact Bayesian exchange  ·  native RxInfer verification
01
Record graph
02
GNN model record
03
State-space matrices
04
Native receipt
Observation
status
code
value
LOINC
Quantity
token bytes · RFC 6901
lexemes · SHA-256
StateSpaceBlock
s[2]  o[2]  A[2,2]
B[2,2]  D[2]
Equations
P(o|s)=A  P(s'|s)=B
render → Julia 1.13.4
RxInfer 6.1.0 · receipt
sections → render → receipt
record A
record B
A: P(o|s)   B: P(s'|s)
D = (0.50, 0.50)
C: outcome preference
✓
Julia 1.13.4 · RxInfer 6.1.0
✓
291 programs · 45 studies
✓
28,239 fields replayed
✓
byte-identical archives
✓
FHIR · HPO · DPO wheels
Daniel Ari Friedman
Active Inference Institute  ·  ORCID 0000-0001-6232-9096  ·  daniel@activeinference.institute
23 December 2026  ·  Release 2026.12.17.post29
8,137
held-out outcome contexts
2,229
strict GNN programs
35,718
native conjugate models
924 / 933
exact FHIR targets
Local-only verified archive  ·  synthetic and aggregate examples only  ·  no participant-level records
0.80
0.20
0.20
0.80
0.90
0.10
0.10
0.90

![page1_img1.png](images/page1_img1.png)

## Page 2

GNN Life: Generalized Notation Notation
Models for Healthcare Records and Phenotypes
Reversible record graphs, state-space matrices,
exact Bayesian exchange and native RxInfer verification
Daniel Ari Friedman · Active Inference Institute · ORCID 0000-0001-6232-9096 ·
daniel@activeinference.institute · 23 December 2026 · Release 2026.12.17.post29
Abstract
Generalized Notation Notation (GNN) is a machine-parsable Markdown language for proba-
bilistic state-space models. We report a GNN architecture for healthcare-record standards and
phenotype ontologies across nine cumulative releases (Post21–Post29) on participant-disjoint
NHANES waves. The registry holds 8,137 held-out outcome contexts across 141,189 variables,
2,229 strict GNN programs and 35,718 native Julia/RxInfer models replayed with identical
receipts. Post21–Post26 establish trace-metal, fitness, smoking, weight, spirometry, medical-
condition, kidney and sleep calibration. Post27–Post29 add six independent studies: measured
body measures (40/40 contexts; 112,460 rows), urinary leakage (29/32; 63,492), oscillometric
blood pressure (40/40; 116,840), depressive symptoms (47/48; 127,727), serum lipids (60/60;
122,090) and alcohol use (36/36; 65,628). Bidirectional benchmarks link measured lipids, cotinine
and adiposity with reported cholesterol, smoking and obesity on 5,465–5,647 held-out adults.
Exact FHIR qualification remains 924 of 933 targets (R4 4.0.1 / R5 5.0.0), plus four official
5.4.1 successors and twelve molar LDL diagnostic pairs; nine targets are upstream-blocked.
Field-compiler replay covers 28,239 fields (158,614 cases; max error 2.0 × 10−12); MIMIC-IV
and temporal replays add a conformant Bundle|4.0.1 timeline, 42 encounter queries and 492
temporal queries. Definitions, state-space matrix semantics, proofs, vector figures, hyperlinked
sources and digests make the release inspectable.
Keywords: GNN notation; FHIR R4/R5; LOINC/UCUM; openEHR; OMOP; Phenopackets v2;
HPO; OBO; conjugate inference; factor graphs; RxInfer.jl; reproducible research.
GNN Life: verified GNN models for records and phenotypes
Generalized Notation Notation (GNN) · reversible field graphs · state-space matrices · exact exchange · native receipts
Release 2026.12.17.post29
1 · Record standards
2 · Field compiler
3 · GNN state space
4 · Native replay
8,137
held-out outcome
contexts
2,229
strict GNN
programs
35,718
native conjugate
models replayed
924 / 933
exact FHIR targets
+ 4 official 5.4.1
FHIR R4 / R5
LOINC · UCUM
openEHR · OMOP
HPO · DPO · PATO
Phenopackets v2
Reversible records + ontology exchange
token bytes · parent edges
RFC 6901 pointers · SHA-256
Reconstruct exact JSON
and numeric lexemes offline.
record A
record B
A: P(o | s)   ·   B: P(s' | s)
D = (0.50, 0.50)   ·   C: preferences
Column-stochastic matrices
map to exact simplex factors.
✓
Julia 1.13.4 · RxInfer 6.1.0
✓
291 programs · 45 studies
✓
28,239 fields replayed
✓
byte-identical archives
✓
FHIR · HPO · DPO wheels
Cumulative archives preserve every
prior release input byte-for-byte.
0.80
0.20
0.20
0.80
0.90
0.10
0.10
0.90
Body
measures
Blood
pressure
0.850
0.875
0.900
0.925
0.950
0.975
1.000
90% interval coverage
Post27–28 numeric calibration
P21 P22 P23 P24 P25 P26 P27 P28 P29
7600
7700
7800
7900
8000
8100
8200
Held-out contexts
Verified cumulative growth
Contexts
Programs
2050
2075
2100
2125
2150
2175
2200
2225
Figure 1. Graphical abstract. GNN Life links healthcare-record and phenotype standards to reversible field
graphs, GNN state-space matrices, exact Bayesian exchange and native Julia/RxInfer replay (bottom row:
Post27–28 numeric calibration, cumulative growth and headline counts).

## Page 3

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Overview of the healthcare-record (EHR) format pipeline
A · FHIR JSON + catalog
Observation
/status → "final"
/code → "2093-3" (LOINC)
/value[x] → Quantity
  value 215.0 mg/dL
/component[*].value[x]
R4: 649 definitions · 12,927 elements
R5: 295 definitions · 15,312 elements
base map Φ_R: pointer → element + type
bindings: LOINC codes · UCUM units
B · GNN field graph
node x_v = ASCII token bytes
edge v → π(v) = parent occurrence
pointer ptr(v) = RFC 6901 path
reconstruct R(x,π) → SHA-256
numeric lexemes remain exact
C · Typed projection & admission
Observation.value[x]
Quantity
value + unit (UCUM)
CodeableConcept
coded text / system
Base R4/R5 binding checks datatype, lexical value
and unit; official admission is tracked separately.
Official HL7 Validator 7.0.10 trials
924/933 exact · 4 official 5.4.1 successors · 9 blockers
Secondary record formats
openEHR RM 1.1.0 typed JSON
OMOP CDM 5.4 PERSON projection
scope-limited · base JSON preserved
Probabilistic field compiler
catalog cardinalities + bindings
synthetic element-local likelihoods
separate from deterministic schema
Cohort evidence layer
NHANES waves → conjugate fits
native Julia/RxInfer receipts
8,137 held-out outcome contexts
FHIR exact qualification and protocol separation
924
verified exact
9
upstream blocked
4
official 5.4.1
12
molar LDL pairs
0
synthetic wrappers
status
final
code
LOINC
value[x]
Quantity
root
Figure 2. Overview of the healthcare-record (EHR) format pipeline. (A) FHIR R4/R5 JSON resources and
catalogs expose typed elements through JSON pointers. (B) Occurrences compile to reversible GNN field
graphs carrying lexical token bytes, parent links, RFC 6901 pointers and a source digest. (C) Base R4/R5
typed projection checks Quantity and CodeableConcept branches, with official HL7 validator admission
tracked separately from deterministic base binding; secondary openEHR/OMOP adapters and the cohort
evidence layer preserve their own bounded scope.
1
Introduction: Scope, Contributions and Evidence Model
Healthcare records are organised around FHIR resources, profiles, value sets, LOINC codes and
UCUM units [14, 16, 48, 49], with openEHR and OMOP providing complementary clinical data mod-
els [42, 43]. Phenotypes are organised around OBO ontologies, logical definitions and Phenopackets
[13, 38–41, 50, 53]. A model representing only one side cannot answer cross-boundary questions:
whether a measured laboratory value or body measurement informs a reported phenotype, or
whether a report improves prediction of a measured record state.
The GNN Life program addresses this gap with two independently installable domain projects,
gnn-domain-life-healthcare-record and gnn-domain-life-phenotype, responding to the orig-
inal request to scope standalone phenotype GNN models for insect and human systems alongside
standalone GNN models for full electronic health records. Here GNN denotes Generalized Notation
Notation, a declarative Markdown model language [1], not graph neural networks. The record
package compiles FHIR R4/R5 catalogs into deterministic GNN field graphs with reversible indexing,
reference auditing and bounded openEHR/OMOP adapters; the phenotype package provides human,
fly, ant and bee trait models plus OBO, OBO Graphs JSON, OWL RDF/XML and Phenopackets
v2 exchange.
Contributions: (i) reversible GNN record encoding, typed base projection and receipt soundness;
(ii) exact conjugate, donor-hierarchical and survey-weighted inference; (iii) factor-graph proofs for
exchange, invariance and mutual-information equivalence; and (iv) a byte-verified Post21–Post29
evidence base with 8,137 held-out contexts, 2,229 strict programs, 35,718 native models and a
924-of-933 FHIR frontier. Claims are cross-checked against the release’s hypertext evidence atlas.
3

## Page 4

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Dual-domain standards and ontology landscape targeted by GNN Life
Healthcare record stack
FHIR R4 4.0.1
649 definitions · 12,927 elements
FHIR R5 5.0.0
295 definitions · 15,312 elements
LOINC + UCUM
observation codes · units
openEHR RM 1.1.0
typed JSON index · version / audit
OMOP CDM 5.4
PERSON projection · explicit mapping
FHIR catalogs · reversible field graphs · typed projections;
openEHR/OMOP adapters are bounded and base-JSON preserving.
Phenotype knowledge and exchange stack
OBO · OBO Graphs JSON · OWL RDF/XML · Phenopackets v2;
four taxon-scoped standalone trait models.
HPO
HPO
20,606 terms
DPO
DPO
257 terms
HAO
HAO
2,596 terms
PATO
PATO
2,847 terms
uPheno
uPheno
54,198 terms · 16,833 links
PP
Phenopackets v2
75 messages · 302 fields
Figure 3. Dual-domain standards and ontology landscape targeted by GNN Life. The healthcare-record stack
(left) supplies FHIR R4/R5 catalogs, LOINC/UCUM semantics and bounded openEHR/OMOP adapters;
the phenotype stack (right) pins HPO, DPO, HAO, PATO, uPheno and Phenopackets v2 with explicit
relationship indexing; GNN notation and shared provenance receipts bridge the domains.
2
Related Scholarship and Standards Landscape
FHIR R4 and R5 define resource-oriented exchange with typed elements, cardinalities and terminology
bindings [14, 16]. Profile conformance depends on canonical, version, snapshot and terminology
context; structural readers verify base datatypes but cannot replace an official validator and package
cache [15, 17]. LOINC and UCUM provide observation codes and units [48, 49], while SNOMED
CT and other terminologies supply broader clinical coding [54]. FHIR also underpins large-scale
EHR learning studies [7, 46, 55] and exchange resources such as MIMIC-IV on FHIR [2, 3]; our
contribution occupies representation, qualification and evidence exchange rather than a new deep
predictive model. The record domain further indexes openEHR RM 1.1.0 typed JSON and projects
a bounded OMOP CDM 5.4 PERSON table [42, 43].
The OBO Foundry coordinates biomedical ontologies [53]. Our phenotype domain pins HPO
[50], DPO, HAO, PATO and uPheno [38–41]. Imports preserve OBO, OBO Graphs JSON and
OWL RDF/XML source bytes and explicit edges [12, 56]; complete OWL entailment requires an
external reasoner. GA4GH Phenopackets v2 supplies patient-level exchange objects [13], projected
with findings, evidence, metadata and ontology resources against the v2 descriptor closure. The four
standalone trait models (human, fly, ant, bee) are synthetic explicit-prior interfaces, not clinical or
entomological predictors.
Probabilistic graphical models, factor graphs and sum-product inference provide the formal
substrate [20, 22, 44], while active inference motivates explicit generative assumptions and evidence
traceability [9, 10]. We use exact Normal–Normal and Dirichlet–Multinomial families [5, 11, 25],
making moments analytically checkable and allowing RxInfer.jl to execute the same rendered
GNN documents [4, 47]. Because NHANES uses stratified multistage sampling [34, 36], scores use
design weights and uncertainty intervals resample PSUs within strata [6, 23]. Domain instruments
add measurement semantics: PHQ-9 scoring [21], 2017 ACC/AHA blood pressure thresholds [57],
three LDL equations [8, 24, 52], and NHANES codebooks for body measures, blood pressure,
kidney/urologic interview, depression, lipids and alcohol [27–32]. Our verification discipline follows
reproducible-science and FAIR principles: preserved archives, pinned sources, automated checks and
4

## Page 5

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
explicit provenance [26, 37, 45, 58]. Its self-contained hypertext evidence atlas is read as a source
layer; Appendix H lists key links.
5

## Page 6

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Held-out GNN design: NHANES wave lattice, PSU roles and evaluation controls
Wave lattice: development → held-out cycles
development
held-out
B 2001–02
C 2003–04
Cardiovascular fitness (B → C)
F 2009–10
G 2011–12
Spirometry panel (F → G)
H 2013–14
I 2015–16
Serum trace elements (H → I)
I 2015–16
P 2017–20
Urine metals panel (I → P)
P 2017–20
L 2021–23
Assays, oral health, endocrine,
thyroid, smoking, weight, conditions,
kidney, sleep (P → L)
Every pair: development wave → participant-disjoint held-out wave.
Development PSU partition (hashed order)
Fit ≥ 30 rows / 7 PSUs · tuning ≥ 30 / 7 · held-out ≥ 45 / 10
masked-target invariance · disjoint cycles · design-weighted scoring
Qualification gates and controls
Post21–26: 665 evaluated contexts · 908,454 held-out endpoint rows · 2,607 native conjugate models · exact enumeration controls
Fit
Prior donor
Tuning
Held-out wave untouched · evaluation rows only
published codebook + exact transport columns
disjoint waves & masked development PSUs
sparse / detection dispositions preserved
native oracle error ≤ 1e-10 per model
held-out target mutation invariance
exact typed FHIR / Phenopacket round-trip
Figure 4. Held-out NHANES design. The wave lattice (top) pairs development and participant-disjoint
held-out cycles across studies; development primary sampling units (PSUs) are partitioned by hashed order
into fit, prior-donor and tuning roles while held-out waves remain untouched (bottom left); support gates and
leakage controls apply to every endpoint (bottom right).
3
Domain Architecture and Study Design
Dual-domain packages.
The healthcare-record package bundles FHIR R4 (649 definitions;
12,927 elements) and R5 (295 definitions; 15,312 elements) catalogs compiled from official archives.
It maps JSON occurrences to deterministic GNN token-byte graphs with parent edges, preserves
numeric lexemes and JSON pointers, audits references offline, and exposes deterministic witnesses,
profile-chain constraints and probabilistic field cases. The phenotype package imports ontology
releases and Phenopackets v2, indexes explicit OBO/OBO Graphs/OWL edges, evaluates trait
models and reconciles duplicate/conflicting evidence.
Wave design and eligibility.
NHANES waves are paired development →independently held-out
cycles: 2001–02 →2003–04 for cardiovascular fitness; 2009–10 →2011–12 for spirometry; 2013–14
→2015–16 and 2015–16 →2017–March 2020 for trace elements; and 2017–March 2020 →August
2021–August 2023 for assays, oral health, endocrine, thyroid, smoking, weight history, medical
conditions, kidney albuminuria, sleep, body measures, urinary leakage, blood pressure, depressive
symptoms, serum lipids and alcohol use. Development PSUs split disjointly into fit, donor and
tuning roles by hashed ordering; held-out cycles contribute evaluation rows only. Eligibility follows
published age, sex, weight, detection-limit, quality and complete-case rules. Survey weights enter
scoring and PSU resampling, while conjugate sufficient statistics use observed fit rows under the
declared unweighted conjugate model.
Post26–Post29 target panels.
Post26 introduces the ALB_CR kidney panel (8 fields; ages 20–
80; MEC weights; KDIGO-style albuminuria stages) and the SLQ sleep interview (11 fields; ages
18–80; MEC weights; clock-time duration and circular midpoint). Post27 adds measured body
measures (BMX, 22 fields; ages 20–80; complete-component filter; sex-specific waist thresholds) and
urinary-leakage/kidney interview outcomes (KIQ_U, 18 fields; ages 20–80; interview weights). Post28
adds oscillometric blood pressure (BPXO, 12 fields; three-reading means; 130/80 and 140/90 mmHg
thresholds; ages 20–80) and depressive symptoms (DPQ, 11 fields; PHQ-9 items, total and 10-point
6

## Page 7

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
threshold; ages 18–80). Post29 adds serum lipids (TCHOL/HDL/TRIGLY, 17 fields; MEC and fasting
weights; three LDL equations) and alcohol use (ALQ, 11 fields; ages 18–80; interview weights).
7

## Page 8

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
4
Formal Foundations of GNN Life
Table 1 fixes notation.
Section 4.1 formalises reversible record graphs and typed projection,
Section 4.2 GNN state-space matrices, Section 4.3 conjugate and hierarchical inference, Section 4.4
factor-graph exchange and invariance, Section 4.5 evidence aggregation and measurement shift, and
Section 4.6 qualification profiles.
Table 1. Notation used in the formal framework.
Symbol
Meaning
J
JSON document; V (J) its occurrence set and r its root
b(v), π(v), κ(v)
ASCII token bytes, parent occurrence and key/index of occurrence v
ptr(v)
RFC 6901 JSON pointer from parent links
h(J)
SHA-256 digest of canonical reconstructed JSON
ΦR
base FHIR R catalog binding from pointer to element and type
yi, θ, σ2
observation, latent mean and observation variance
Ao,s
GNN observation likelihood matrix; column s is P(o | s)
Bs′,s,u
GNN transition tensor; column (s, u) is P(s′ | s, u)
Co, Ds
outcome-preference vector and initial-state prior; D ∈∆(S)
q(st), q−(st)
filtering belief and one-step predicted belief over latent state st
µ0, τ 2
0
Normal prior mean and variance (possibly donor-derived)
µn, τ 2
n
Normal posterior mean and variance after n observations
n, α
category count vector and Dirichlet prior/posterior parameter
m, m⋆
b
donor prior mass and tuned band-specific mass
wi
survey design weight of held-out participant i
ℓ(·)
log loss, coverage indicator or Brier score
xM, xP
measured record-scope and reported phenotype-scope variables
µE(xS)
exact separator message from evidence E over separator scope S
qE(xP )
receiver posterior query after combining message and local conditional
I(X; Y )
mutual information between record and report scopes
Q(P)
profile qualification tuple (witnesses, validator, package, disposition)
4.1
Reversible Record Graphs and Typed Projection
Definition 4.1 (Field graph). Let J be a finite JSON document with root occurrence r. The
occurrence set V (J) contains every object, array, scalar and array element occurrence. For each
v ∈V (J) let b(v) ∈{0, . . . , 255}mv be the ASCII bytes of its token (an opening delimiter, a scalar
lexeme, or a closing delimiter depending on the declared node role), let π(v) ∈V (J) ∪{∅} be its
parent occurrence, and let κ(v) be its object key or array index.
The deterministic GNN record model encodes V (J) as nodes with byte-vector states and parent
edges:
xv = b(v) ∈Zmv
≥0,
ev→π(v) = 1
for all v̸ = r,
(4.1)
and associates each node with an RFC 6901 pointer ptr(v) defined recursively by
ptr(r) = “ ”,
ptr(v) = ptr(π(v)) / esc(κ(v)),
(4.2)
where esc applies JSON Pointer escaping. The record digest is
h(J) = SHA256
 canonical(R(x, π))
,
(4.3)
with R the recursive token decoder and canonical the deterministic compact serialization.
8

## Page 9

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Proposition 4.2 (Reversible record reconstruction). If (4.1) stores the exact lexical bytes of
every JSON token and π is the rooted ordered occurrence tree of J, then R reconstructs a JSON
value equal to J with identical numeric lexemes, and the digest check (4.3) succeeds. Deterministic
reconstruction is independent of any statistical likelihood attached to fields.
Proof. Induct on the height of the occurrence tree from leaves to root. A scalar leaf token is decoded
by its declared JSON type; a container token opens an object or array whose ordered children are
recovered by κ and closed by its matching delimiter. Because tokens retain lexical bytes, numbers
are not coerced to binary floating point. The root tree has no parent and unique pointer paths
by (4.2), so the reconstructed serialization canonicalizes to the source document and the SHA-256
comparison passes.
For a FHIR release R ∈{R4, R5} with base catalog BR, let ΦR be the base binding map from
an instance pointer to its catalog element and type. A typed projection of a held-out value y is
ΦR
 Observation[value[x]], y
 =
 element, type, value, unit
,
(4.4)
accepted when the element selects the matching choice branch (Quantity or CodeableConcept)
and the reconstructed lexical value and unit agree exactly. This base projection is deliberately
weaker than official profile admission.
Definition 4.3 (GNN model record and execution receipt). A GNN model record is a tuple M =
(name, annotation, VM, PM, EM, FM, footer) specifying variable declarations, parameters, equations,
factors and provenance metadata. Its rendering is a deterministic backend program J (M); a native
execution receipt is the tuple
Rec(M) =
 h(M), h(J (M)), h(B), h(Manifest), vJulia, vRxInfer, o
,
(4.5)
where B is the backend file, Manifest pins dependency versions and o is the native posterior/predictive
output.
Proposition 4.4 (Receipt soundness). Let ˆo(M) be the independent analytical oracle for a conjugate
record M. If a receipt satisfies
Rec(M) =
 h(M), h(J (M)), h(B), h(Manifest), expected versions, o

and
∥o −ˆo(M)∥∞≤10−10,
(4.6)
and the stored program bytes match J (M), then the reported posterior and predictive moments are
numerically certified for the exact declared model M under the pinned backend and manifest.
Proof. Hash equality binds the executed program bytes to the rendered bytes of M, the backend
and the manifest; version equality rules out a different runtime; and the norm bound compares
every returned scalar to the closed-form oracle. No other model or backend can satisfy the hashes
simultaneously under collision resistance of SHA-256.
4.2
GNN State-Space Matrices and Record Semantics
A GNN record expresses a probabilistic model through a section contract.
Across the 2,249
GNN records inspected in the local release workspace, every record declares GNNSection,
GNNVersionAndFlags, ModelName, ModelAnnotation, StateSpaceBlock and Connections; 2,248
also declare InitialParameterization, Time and Footer, 1,931 declare Equations, 1,915 carry
structured JointFactors, and 316 carry ProbabilisticFields (Figure 13). When discrete latent
dynamics are present, the state-space block is the semantic core.
9

## Page 10

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Definition 4.5 (GNN state-space record). A GNN state-space record over finite hidden states
S = {1, . . . , S}, outcomes O = {1, . . . , O} and optional controls U = {1, . . . , U} is a tuple M =
(S, O, U, A, B, C, D) with nonnegative observation matrix A ∈RO×S
≥0 , transition tensor B ∈RS×S×U
≥0
(or S × S when U = ∅), initial-state prior D ∈RS
≥0 and finite preference vector C ∈RO. In
column-oriented GNN notation, columns index parent states:
X
o∈O
Ao,s = 1 ∀s ∈S,
X
s′∈S
Bs′,s,u = 1 ∀(s, u),
X
s∈S
Ds = 1,
(4.7)
with A, B, D ≥0 and finite preference vector C (its scale and sign convention is model-family
specific).
The declared matrices define the observation, transition and initial-state laws
P(ot = o | st = s) = Ao,s,
(4.8)
P(st+1 = s′ | st = s, ut = u) = Bs′,s,u,
(4.9)
P(s0 = s) = Ds.
(4.10)
They also specify exact prediction and filtering messages over the belief q(st):
q−(st+1 | ut) =
X
s∈S
Bst+1,s,ut q(st),
(4.11)
q(st | ot) =
Aot,st q−(st)
P
s∈S Aot,s q−(s).
(4.12)
The preference vector C enters policy scoring only; it is never interpreted as an observation likelihood.
Figure 5 shows the record contract, actual matrices from two local models and the unrolled factor
graph; Table 9 in Supplement A lists the matrix calculus.
Proposition 4.6 (Column-stochastic coherence). If A, B and D satisfy (4.7) with nonnegative
entries, then for any q ∈∆(S) and any control u, the predictive vector (4.11) lies in ∆(S), and for
any outcome o with positive marginal likelihood the posterior (4.12) also lies in ∆(S). Unrolling the
model over T windows yields a normalized factor graph whose exact sum-product messages coincide
with (4.11)–(4.12).
Proof. The entries of q−(s′) = P
s Bs′,s,uq(s) are nonnegative and sum to P
s q(s) P
s′ Bs′,s,u =
P
s q(s) = 1 by (4.7). For (4.12), positivity of the denominator follows from Ao,s ≥0, q−(s) ≥0 and
the assumption of positive marginal likelihood; normalization is immediate. Repeated substitution
over windows gives exactly the sum-product elimination of the chain with factors ϕA(ot, st) = Aot,st,
ϕB(st+1, st) = Bst+1,st and ϕD(s0) = Ds0.
Proposition 4.7 (Matrix–factor correspondence). For finite horizon T, the state-space model
(4.8)–(4.10) defines the same joint distribution as the factor graph
p(o0:T , s0:T ) = Ds0
T
Y
t=0
Aot,st
T−1
Y
t=0
Bst+1,st,
(4.13)
and its matrix entries correspond one-to-one with the factors of the unrolled graph. Consequently
exact enumeration, variable elimination and exact GNN routing operate on the same normalized
object.
10

## Page 11

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Proof. Expand the product in (4.13) using (4.8)–(4.10): each term is a product of conditional
probabilities along a state trajectory, and summing latent states gives the marginal data likelihood.
Relabel each matrix entry by its factor scope to obtain the bijection with the factor graph; exact
inference is invariant to that relabeling and to elimination order.
Proposition 4.8 (Dirichlet conjugate update for GNN matrices). Suppose columns of A are
independent A:,s ∼Dirichlet(αA
:,s), columns of B are independent B:,s,u ∼Dirichlet(αB
:,s,u), and
D ∼Dirichlet(αD). After observing counts nA
o,s, nB
s′,s,u and initial-state counts nD
s , the posterior
parameters are
˜αA
o,s = αA
o,s + nA
o,s,
˜αB
s′,s,u = αB
s′,s,u + nB
s′,s,u,
˜αD
s = αD
s + nD
s ,
(4.14)
with posterior predictive probabilities E[Ao,s | D] = ˜αA
o,s/˜αA
0,s and corresponding expressions for B
and D.
Proof. The Dirichlet density is proportional to Q
k pαk−1
k
; multiplying by multinomial likelihood
factors Q
k pnk
k
adds exponents, yielding the stated parameters. The posterior mean of a Dirichlet
vector is its normalized parameter vector, giving the predictive formulas, and independence across
columns and blocks preserves the product form used by the GNN field compiler.
Remark 4.9 (Deterministic fields versus stochastic matrix semantics). Record and phenotype field
graphs encode deterministic JSON token occurrences and typed bindings; their nodes are not
latent states and their edges are not transition probabilities. State-space matrices A, B, C, D attach
statistical semantics only when a GNN record declares probabilistic equations or a probabilistic
field family. Keeping these categories separate prevents deterministic schema reconstruction from
being reported as statistical evidence.
4.3
Conjugate, Hierarchical and Survey-Weighted Inference
Assumption 4.10 (Conditional independence and eligibility). Conditioned on latent parameters,
fit observations within a model are independent and exchangeable within their declared cohort;
eligibility and complete-case rules are fixed before held-out scoring; and survey design enters only
through design weights and the PSU resampling plan, not through post-hoc model selection.
Definition 4.11 (Normal–Normal model). For observations y1, . . . , yn, let yi ∼N(θ, σ2) indepen-
dently and θ ∼N(µ0, τ 2
0 ). With sample mean ¯y and sufficient statistics (n, P
i yi), the posterior and
posterior predictive distributions are
τ −2
n
= τ −2
0
+ nσ−2,
µn = τ 2
n
µ0
τ 2
0
+ n¯y
σ2

,
(4.15)
ynew | y1:n ∼N
 µn, σ2 + τ 2
n
.
(4.16)
Definition 4.12 (Dirichlet–Multinomial model). For category counts n = (n1, . . . , nK) with
N = P
k nk and probability vector p ∼Dirichlet(α), the posterior and predictive moments with
α′
k = αk + nk and α′
0 = P
k α′
k are
p | n ∼Dirichlet(α′),
E[pk | n] = α′
k
α′
0
,
(4.17)
E[Nnew,k] = N α′
k
α′
0
,
Var(Nnew,k) = Npk(1 −pk)α′
0 + N
1 + α′
0
,
(4.18)
where pk = α′
k/α′
0.
11

## Page 12

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
A · GNN model record
record.longitudinal.gnn.md
## GNNSection  ActInfPOMDP
## StateSpaceBlock
   s[2]  o[2]
   A[2,2]  B[2,2]  D[2]
## Connections
   D>s  s>o  A>o  B>s
## Equations
   P(o_t | s_t) = A
   P(s_t | s_{t-1}) = B
   P(s_0) = D
## Time  Dynamic · Horizon 3
sections → executable GNN renderer → receipt
0
1
0
1
0.80
0.20
0.20
0.80
0
1
0
1
0.90
0.10
0.10
0.90
0
1
0
1
0.86
0.24
0.14
0.76
0
1
0
1
0.81
0.23
0.19
0.77
C · Unrolled state space
B
B
D
A
A
A
preference
Filtering recursion
q(st ∣o1 : t) ∝Aot, st ∑
st −1
Bst, st −1 q(st −1)
q(st + 1) = ∑
st
Bst + 1, st q(st)
column-stochastic A, B, D  →  exact simplex messages
s0
s1
s2
o0
o1
o2
C
B · State-space matrices
record A
columns sum to 1
record B
columns sum to 1
coop. A
columns sum to 1
coop. B
columns sum to 1
rows: child outcome 0/1   ·   columns: parent state 0/1
Figure 5.
GNN state-space model anatomy and matrices from local models.
(A) Excerpt from
record.longitudinal.gnn.md showing the state-space block, connections, equations and discrete time
horizon. (B) Column-stochastic matrices A and B from the record longitudinal model and the synthetic
longitudinal cooperation model (record A/B and coop. A/B); cell values are parent-conditioned probabilities.
(C) Time-unrolled latent-state factor graph with observation likelihood A, transition B, initial prior D,
outcome preference C and the exact filtering recursion of (4.11)–(4.12).
For hierarchical donor borrowing, each age band b has target fit rows Db and independent
opposite-band donor rows D−b. For Normal–Normal outcomes with observation variance ˆσ2
b and
donor mean ¯y−b, the prior is centred at the donor with base mass m0 = 10−3:
µ0(m) =
m ¯y−b
m + m0
,
τ 2
0 (m) =
ˆσ2
b
m + m0
,
m ∈M = {0, 4, 16, 64}.
(4.19)
Proposition 4.13 (Donor-shrinkage representation). Under the Normal–Normal hierarchy (4.19)
with nb target observations of sample mean ¯yb, observation variance ˆσ2
b > 0, prior variance τ 2
0 (m) =
ˆσ2
b/(m + m0) and donor mean µ0(m) = m¯y−b/(m + m0), the posterior mean in (4.15) simplifies to
µn(m) = m ¯y−b + nb ¯yb
m + m0 + nb
,
(4.20)
so the donor weight m/(m + m0 + nb) is nondecreasing in m ≥0 and vanishes at m = 0.
Proof. Substitute τ −2
0
= (m + m0)/ˆσ2
b and σ−2 = 1/ˆσ2
b into (4.15): τ −2
n
= (m + m0 + nb)/ˆσ2
b and
µn = τ 2
n[(m + m0)ˆσ−2
b
· m¯y−b/(m + m0) + nb¯yb/ˆσ2
b] = (m¯y−b + nb¯yb)/(m + m0 + nb). The derivative
of the donor weight with respect to m is (m0 + nb)/(m + m0 + nb)2 ≥0, and at m = 0 it is zero.
For Dirichlet–Multinomial outcomes with donor counts rk and smoothing pseudocount one, the
prior is
αk(m) = 1 + m
rk
P
j rj
,
m ∈M.
(4.21)
The borrowing mass is selected only on tuning rows by design-weighted log loss,
m⋆
b = arg min
m∈M
P
i wi ℓ
 yi, ˆpi(m)

P
i wi
,
(4.22)
12

## Page 13

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
and the hierarchical model is reported only if m⋆
b > 0 and held-out support thresholds are met;
otherwise the direct pooled model is retained.
For scalar predictions µ and variances v, and
categorical probabilities p, the loss functions are
ℓN(y; µ, v) = 1
2
"
log(2πv) + (y −µ)2
v
#
,
ℓC(y; p) = −log py,
(4.23)
and weighted means use survey weights wi. Forecast uncertainty uses stratified PSU resampling
with replacement within strata, computing percentile intervals from the empirical distribution of
weighted loss differences [23]. For Normal–Normal outcomes we report the probability integral
transform ui = Φ((yi −µi)/√vi), empirical coverage of the nominal 90% central interval
d
cov90 =
P
i wi 1{0.05 ≤ui ≤0.95}
P
i wi
,
(4.24)
and weighted mean absolute error; for categorical outcomes we additionally report weighted
multicategory Brier score
Brier =
P
i wi
P
k(1{yi = k} −pik)2
P
i wi
.
(4.25)
Protocol 4.14 (Wave-partitioned evaluation). For each study: (1) pin source files by size and
SHA-256; (2) parse the published codebook and match exact transport columns; (3) construct
population-scoped endpoints under published eligibility rules; (4) partition development PSUs into
disjoint fit, donor and tuning roles by hashed ordering; (5) evaluate only on the untouched held-out
cycle with design weights and PSU-bootstrap intervals; (6) re-run planning after mutating held-out
targets to confirm fit, tuning and qualification invariance; and (7) render, execute and analytically
audit every native GNN receipt.
4.4
Factor-Graph Exchange, Invariance and Mutual Information
Definition 4.15 (Finite factor graph and query). Let G be a finite factor graph with variables
X1, . . . , Xd, cardinalities Kj, and nonnegative factors {ϕf(xscope(f))}f∈F . The unnormalized joint
is ˜p(x) = Q
f∈F ϕf(xscope(f)) and the exact marginal query for Q ⊆{1, . . . , d} is
p(xQ) = 1
Z
X
xV \Q
Y
f∈F
ϕf(xscope(f)),
Z =
X
xV
Y
f∈F
ϕf(xscope(f)).
(4.26)
Proposition 4.16 (Exact enumeration equals sum-product marginal). For finite state spaces, the
direct summation (4.26) and variable elimination in any order compute the same normalized marginal;
the independent Python oracle and the GNN finite renderer therefore agree up to floating-point
rounding.
Proof. Multiplication distributes over addition in the semiring (R≥0, +, ×): eliminating a variable
multiplies its incident factors and sums over its states, producing a factor on the union of remaining
variables. Repeating until only Q remains yields exactly the nested sums in (4.26); normalization
cancels the common constant.
In the cooperation benchmarks a joint distribution factorizes across measured record scope M
and reported phenotype scope P:
p(xM, xP ) =
p(xM)
| {z }
record marginal
p(xP | xM)
|
{z
}
report conditional
.
(4.27)
13

## Page 14

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
A sender observing local evidence E on xM transmits an exact separator message over declared
scope S (for example S = {xM}):
µE(xS) =
p(xS) 1{xS ∈E}
P
x′
S p(x′
S) 1{x′
S ∈E}.
(4.28)
The receiver combines the message with its local conditional and queries its target scope:
qE(xP ) =
1
ZE
X
xS
µE(xS) p(xP | xS),
ZE =
X
xP
X
xS
µE(xS)p(xP | xS).
(4.29)
Proposition 4.17 (Routed–centralized equivalence). Suppose that p(xM, xP ) = p(xM) p(xP | xM)
factorizes and let E ⊆M be an evidence set. Then the receiver query (4.29) equals the centralized
conditional p(xP | xM ∈E). When E is absent, the message is the record marginal and the receiver
returns the unconditional p(xP ).
Proof. Substituting (4.28) into (4.29) cancels the normalizing constant of µE against ZE and yields
qE(xP ) = P
xM p(xM)1{xM ∈E}p(xP | xM)
 P
xM p(xM)1{xM ∈E} = p(xP , xM ∈E)/p(xM ∈
E), which is the centralized conditional. For E = M, µ(xS) = p(xS) and P
xS p(xS)p(xP | xS) =
p(xP ).
Proposition 4.18 (Withheld-target invariance). In a routed computation whose sender evidence E
and receiver query scope Q are disjoint from a target coordinate xT , arbitrary perturbations of xT
leave both the transmitted message and the returned query distribution unchanged.
Proof. By (4.28), µE depends only on scope S and evidence E; if T /∈S ∪E, permuting xT changes
no summand. Equation (4.29) depends on the message and receiver factors whose scope excludes
T, so the normalized query is unchanged. Every benchmark evaluates this control explicitly by
mutating held-out targets and comparing arrays exactly.
Proposition 4.19 (Paired log-loss improvement equals mutual information). Let (X, Y ) ∼p(x, y)
with marginals p(x), p(y) and conditionals p(y | x), p(x | y). Under the true joint,
E

log p(Y | X)
p(Y )

= E

log p(X | Y )
p(X)

= I(X; Y ) = KL
 p(x, y) ∥p(x)p(y)
.
(4.30)
Thus a paired log-loss improvement from record evidence predicting a report equals the improvement
from report evidence predicting the record when both directions use the same joint model and
absent-evidence baseline.
Proof. By Bayes’ rule p(x | y) = p(y | x)p(x)/p(y), the two log ratios are equal almost surely;
expectation gives I(X; Y ) and the KL identity. Averaging per-subject log losses with matched weights
and resampling the same PSUs yields identical point estimates; Table 6 confirms floating-point
equality.
Corollary 4.20 (Nonnegative expected evidence gain). Under the conditions of Proposition 4.19,
expected log-loss improvement is nonnegative in both directions. Per-sample contributions and
finite-sample interval estimates may still be negative, which is why paired PSU intervals are reported
rather than only aggregate differences.
14

## Page 15

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Bidirectional record ↔ phenotype exchange as a two-scope factor graph
Sender · record scope M
local factors: p(x_M)
observed evidence E ⊂ M
mask factors 1{x_i ∈ E_i}
μ_E(x_M) ∝ p(x_M) 1[x_M ∈ E]
normalized exact separator message
message over M
(for reverse: over P)
Receiver · phenotype scope P
local conditional: p(x_P | x_M)
combine local conditional with
received separator message
q_E(x_P) ∝ Σ_{x_M} μ_E(x_M) p(x_P | x_M)
exact query equals centralized conditional
Two directions verified
record → phenotype
measured features → report
phenotype → record
report → measured state
central agreement ≤ 2.2×10⁻¹⁶
enumeration error ≤ 1.7×10⁻¹⁶
absent evidence → fitted marginal
Controls enforced for every cooperation benchmark
72–78
strict GNN programs
24–26
message checks
4
neutral controls
33k+
masked-target checks
R4 / R5
HL7 Bundle admission
Proposition 2: routed–centralized equivalence; Proposition 3: withheld-target invariance; Proposition 4: mutual-information identity.
Figure 6. Bidirectional record–phenotype exchange. Sender evidence on the measured scope is compressed to
an exact separator message, combined with the receiver’s local conditional, and compared against centralized
inference and exact enumeration; the reverse direction exchanges a phenotype-scope message. Bottom strip
lists the automated controls applied to every benchmark.
4.5
Evidence Aggregation, Partial Identification and Measurement Shift
Each release evaluates a finite candidate ledger and retains unsupported contexts explicitly. Let C be
the candidate endpoint set, Q ⊆C the evaluated held-out contexts, and A = C \ Q the unsupported
contexts.
Definition 4.21 (Evidence-ledger partition). An evidence ledger is a triple L = (C, Q, D), where
Q is the evaluated set and D : A →{insufficient, deterministic, unidentified, constant} assigns each
unsupported context its recorded disposition. The evaluated row volume is RQ = P
q∈Q rq.
Proposition 4.22 (Ledger conservation). If the dispositions in D are disjoint and C = Q ˙∪A, then
|C| = |Q| + |A|,
Nledger
rows
=
X
q∈Q
rq +
X
a∈A
0,
(4.31)
and an update that reclassifies an unsupported context as qualified must record a new held-out row
count and new native model identifiers rather than inheriting the old disposition.
Proof. Disjointness partitions C; counting the finite sets gives the cardinality identity. Unsupported
contexts carry no held-out rows by definition, so their row contribution is zero. Reclassification
changes membership and row contribution together, which the registry extension records explicitly.
Definition 4.23 (Cross-wave measurement shift). Let YL denote a target-wave outcome derived
from source-wave measurement YP under an assay, instrument or coding change, and let µ be a
source-wave predictor. For a bounded shift YL = YP + δ with |δ| ≤∆and an Lℓ-Lipschitz loss ℓ(·, µ)
in its outcome argument, define the target risk difference
∆RL(δ) = EL
ℓ(YP + δ, µ)
 −EL
ℓ(YP , µ)
.
(4.32)
Proposition 4.24 (Bounded-shift risk and ranking stability). Under Definition 4.23, |∆RL(δ)| ≤
Lℓ|δ| for every admissible shift. For two predictors µ1, µ2 with paired source-wave risk gap G =
RL(µ2) −RL(µ1) > 0, if G > 2Lℓ∆, the sign of the risk gap is unchanged under every admissible
common outcome shift.
15

## Page 16

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Proof. Pointwise Lipschitz continuity gives |ℓ(y + δ, µ) −ℓ(y, µ)| ≤Lℓ|δ|; taking expectations over
the target-wave weighted distribution yields the first bound. Applying the bound to both predictors
gives a pairwise risk movement of at most 2Lℓ∆, so a gap larger than 2Lℓ∆cannot change sign.
Corollary 4.25 (Reporting obligation under shift). When an assay or instrument change exceeds
the Lipschitz margin that would preserve a reported ranking, the release records the change as a
measurement caveat and treats affected cross-wave contrasts as sensitivity analyses rather than
harmonized effects.
4.6
Qualification Algebra and Profile Admission
Definition 4.26 (Registry disposition). For a variable v, its disposition s(v) takes one of six values:
held-out outcome context; mapping or measured context only; insufficient independent observations;
deterministic or structural; no direct empirical identification; or constant reported state. A variable
receives the first, held-out outcome context, only when a declared study produces an independently
held-out endpoint row count and PSU group count above its support floor, with development PSUs
disjoint from held-out cycles. Deterministic constraints, single-wave gaps and sparse fit/tuning
categories retain their own dispositions rather than being merged into a missingness label.
The registry extension is deterministic and auditable:
Lt = Extend
 Lt−1; {Aclinical
t
, Aphenotype
t
}
,
(4.33)
where At are pinned study summaries, source-field ledgers and registry-binding lists; the archive
checks that the recomputed compressed inventory hash matches the published SHA-256.
Proposition 4.27 (Monotone registry extension). If a variable was already classified as held-out
outcome context (respectively deterministic or structural) in Lt−1, then its classification in Lt is
unchanged unless a new study explicitly binds new held-out evidence to it; existing dispositions are
never silently downgraded or overwritten by unrelated study rows.
Proof. The extension iterates the sorted union of prior keys, new statuses and new contexts. For a
prior key with no new study scope, the record branch retains the previous status; a new held-out
status is attached only when a study ledger names precisely that variable with valid held-out bindings
and the pipeline checks its denominator against the study summary. Duplicate or conflicting bindings
fail the validation predicate before output.
For FHIR profile qualification, let P = (suite, canonical, version, hsnapshot) be a published profile
snapshot with pinned artifact hash and package context. An exact qualification is a tuple
Q(P) =
 x+, x−, validator, package, disposition
,
(4.34)
where x+ is a positive witness admitted by official HL7 validator 7.0.10 under the unchanged
canonical/version, x−is an attributable negative control rejected at a named constraint, and any
successor-edition receipt binds an unaltered official package tree hash with zero synthetic wrappers.
Diagnostic profiles with separately named canonicals are recorded in a separate ledger and never
counted as exact qualification.
Protocol 4.28 (FHIR qualification gate). For each target: (1) capture the publisher snapshot
and package tree hash; (2) construct a conformant witness and a single attributable fault pair; (3)
run the official validator under the pinned package cache; (4) require witness admission and fault
16

## Page 17

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
attribution at the targeted constraint; (5) keep exact and diagnostic canonicals separate; (6) record
the disposition even when upstream artifacts block qualification; and (7) memory-bind the native
finite GNN receipt to the validator outcomes.
Protocol 4.29 (Hypertext and primary-source verification). For every evidence layer: (1) read the
embedded study or profile document in the hypertext evidence atlas; (2) resolve its source URLs and
pin the corresponding release and version; (3) compare each reported count and disposition against
the aggregate JSON or validator ledger; (4) retain exact and diagnostic canonicals separately; and
(5) list the key primary links in Appendix H so readers can inspect sources without network access
during replay.
Remark 4.30 (GNN notation versus graph neural networks). Throughout this manuscript GNN refers
to Generalized Notation Notation, a declarative model specification whose model records render to
executable programs and receipts [1]. The record-field, conjugate and factor-graph structures are
graphical probabilistic models [20, 22]; no graph-neural-network training is implied.
5
Verified Evidence and Results
5.1
Albuminuria and Sleep Phenotypes (Post26)
Table 2, Figure 7, Figure 8 and Figure 9 summarize the two new Post26 studies. In the kidney
panel, all 20 primary continuous and categorical contexts across four age scopes qualified (20 of
28 candidates; 59,100 held-out endpoint rows; 19 hierarchical comparisons over 29,926 rows; 96
native conjugate models, 192 calls; max oracle error 8.88 × 10−16). The eight unqualified contexts
are the two assay detection comment flags in all four populations, where the development wave
contains only two below-detection albumin observations and no held-out creatinine below-detection
observations; their failure is recorded explicitly as insufficient training or tuning support rather
than imputed. Numeric coverage of the nominal 90% interval ranges from 0.855 to 0.906 (median
0.876), and exact base R4/R5 typed projections reconstruct all 118,200 kidney held-out values.
Post26 kidney hierarchical comparisons favor borrowing in 21 of 38 band-level intervals, with 16
including zero and one favoring direct evidence. Albuminuria thresholds follow KDIGO A1/A2/A3
staging [19]. CDC documents that the 2021–2023 urinary albumin assay changed from fluorescence
immunoassay to LC-MS/MS, yielding values about 6.2% higher with published bridging equations
[35]; we did not apply that crosswalk in the primary contrasts and instead treat the wave difference
as a measurement shift.
In the sleep study, all 32 of 32 contexts qualified (99,964 held-out endpoint rows; 32 hierarchical
comparisons over 59,155 rows; 198 native models, 396 calls; max oracle error 3.55×10−15). Reported
weekday and weekend sleep hours, their difference, the short-sleep indicator, and clock-derived
durations and circular midpoints each have four age-scope contexts. Numeric 90% interval coverage
ranges from 0.906 to 0.986 (median 0.938), and every distinct held-out value round-trips through
Phenopacket v2 (99,964 value reconstructions). Sleep hierarchical comparisons favor borrowing in
35 of 83 band-level intervals, include zero in 43 and favor direct evidence in 5. The higher coverage
of sleep timing than nominal reflects discrete clock-time bins and overdispersion; we report it as
observed calibration rather than adjusting intervals post hoc. SLQ sleep-time items are adapted
from the Munich ChronoType Questionnaire [33, 51]; CDC rounds reported hours to the nearest
half hour and sets clock times to missing for extreme-duration recodes, contributing to the coarse
sleep-timing support observed here. Pooled PIT deciles (Figure 8) show modest boundary deviations
while per-context deviations decline as coverage approaches nominal.
17

## Page 18

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Table 2. Post26 endpoint families, held-out rows, median empirical 90% coverage for numeric contexts, and
hierarchical rows.
Lane
Endpoint family
Contexts
Held-out rows
Median 90% coverage
Hierarchy rows
Clinical
albuminuria ratio
12
35,460
0.871
19,398
Clinical
urine albumin
4
11,820
0.876
4,310
Clinical
urine creatinine
4
11,820
0.882
6,218
Phenotype
derived sleep timing
16
49,836
0.957
31,665
Phenotype
reported sleep duration
16
50,128
0.934
27,490
Kidney
(n=12 numeric)
Sleep
(n=28 numeric)
0.850
0.875
0.900
0.925
0.950
0.975
1.000
Empirical coverage of 90% predictive interval
nominal 90%
A · Numeric interval calibration (Post26)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
Evaluated outcome contexts
Albuminuria ratio/stage
Derived sleep timing
Reported sleep duration
Urine albumin
Urine creatinine
12
16
16
4
4
B · Post26 evaluated context families
Figure 7. Post26 evidence and calibration. (A) Empirical coverage of nominal 90% predictive intervals for
the numeric kidney (n = 12) and sleep (n = 28) contexts; points are individual contexts, horizontal bars
mark medians, vertical bars interquartile ranges, and the dashed line is nominal 90%. (B) Evaluated context
counts by study role.
5.2
Post27–Post29 Clinical and Phenotype Layers
Table 3 and Figure 10 summarize six held-out NHANES studies added after Post26. The Post27
measured body-measures panel qualified all 40 of 40 candidate contexts across 22 inventoried BMX
fields (112,460 held-out rows; 32 hierarchical comparisons over 66,010 rows; 220 native models and
440 calls; maximum oracle error 1.14 × 10−13). Numeric 90% interval coverage has median 0.910
(range 0.869–0.929), and all 224,920 held-out values reconstruct under exact base R4/R5 typed
Observation projections. The urinary-leakage/kidney interview panel qualified 29 of 32 contexts
across 18 KIQ_U fields (63,492 held-out rows; 26 hierarchical comparisons over 26,018 rows; 117
models and 234 calls; maximum oracle error 1.11 × 10−16), with all 63,492 values round-tripping
through Phenopacket v2. Three contexts retained explicit insufficient training or tuning support:
dialysis in ages 20–39 and 40–59, and urine-loss amount in ages 20–39.
The Post28 blood-pressure panel qualified all 40 of 40 contexts across 12 BPXO fields (116,840
held-out rows; 40 hierarchical comparisons over 68,075 rows; 210 models and 420 calls; maximum
oracle error 5.68 × 10−14). Numeric coverage has median 0.930 (range 0.872–0.956), and 233,680
values pass exact base typed projection; weighted held-out category shares rise from 16% at or
above 140/90 mmHg in ages 20–39 to 27% in ages 60+ (Figure 10C). The depressive-symptom panel
qualified 47 of 48 contexts across 11 DPQ fields (127,727 held-out rows; 47 hierarchical comparisons
over 91,044 rows; 305 models and 610 calls; maximum oracle error 3.55 × 10−15), with 127,727
Phenopacket round-trips. One context retained insufficient support: PHQ-9 item 9 (self-harm
18

## Page 19

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
0.0–0.1
0.1–0.2
0.2–0.3
0.3–0.4
0.4–0.5
0.5–0.6
0.6–0.7
0.7–0.8
0.8–0.9
0.9–1.0
0.000
0.025
0.050
0.075
0.100
0.125
0.150
0.175
Weighted share of held-out rows
A · Pooled PIT deciles vs. uniformity
Kidney (12 numeric)
Sleep (28 numeric)
0.15
0.20
0.25
0.30
0.35
0.40
0.45
0.50
PIT deviation  1
2∑
b
|qb −0.1|
0.86
0.88
0.90
0.92
0.94
0.96
0.98
Empirical 90% interval coverage
B · Per-context calibration
Kidney
Sleep
Figure 8. Probability-integral-transform calibration for Post26 numeric endpoints. (A) Row-weighted pooled
PIT deciles against the uniform 0.1 reference. (B) Per-context PIT deviation versus empirical 90% interval
coverage for kidney and sleep.
Sig. better
(CI < 0)
No difference
(CI spans 0)
Sig. worse
(CI > 0)
0
10
20
30
40
Band-level paired comparisons
21
35
16
43
1
5
A · Hierarchical vs. direct evidence
Kidney (n=38)
Sleep (n=83)
4
16
64
Selected donor prior mass m ⋆
b
−0.010
−0.008
−0.006
−0.004
−0.002
0.000
0.002
Paired log-loss difference
(hierarchical − direct)
B · Borrowing effect by selected mass
Kidney
Sleep
Figure 9. Post26 hierarchical donor-borrowing diagnostics. (A) Band-level paired comparisons classified by
whether the 95% PSU interval excludes zero. (B) Distribution of paired log-loss differences by selected donor
prior mass.
thoughts) in ages 40–59. PHQ-9 responses are treated as a screening instrument, not a diagnosis;
item-level weighted profiles are displayed in Figure 10D.
The Post29 serum-lipid panel qualified all 60 of 60 contexts across 17 inventoried fields in three
files (122,090 held-out rows; 54 hierarchical comparisons over 41,157 rows; 264 models and 528 calls;
maximum oracle error 2.27 × 10−13). Analysis respects the separate MEC and fasting-subsample
weights: total cholesterol, HDL, non-HDL and their ratio use MEC weights, while triglycerides and
all three LDL equations use fasting weights. Numeric coverage has median 0.909 (range 0.879–0.956),
and 244,180 values pass exact base typed projection. The alcohol-use panel qualified all 36 of 36
contexts across 11 ALQ fields (65,628 held-out rows; 35 hierarchical comparisons over 33,667 rows;
180 models and 360 calls; maximum oracle error 7.11 × 10−15), with 65,628 Phenopacket round-trips
and median numeric coverage 0.935 (range 0.905–0.953). Across these six studies, hierarchical
borrowing is not universally beneficial: band-level paired intervals favor donor borrowing in 21 of 90
body-measure, 16 of 44 urinary, 51 of 85 blood-pressure, 39 of 129 depression, 24 of 102 lipid and 23
of 72 alcohol comparisons, while the remaining intervals include zero or favor direct estimation.
19

## Page 20

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Table 3. Post27–Post29 held-out NHANES studies: inventoried fields, evaluated/candidate endpoint contexts,
held-out rows, hierarchical variables (matched rows), native conjugate models (calls), typed or Phenopacket
reconstructions, and median numeric 90% interval coverage (range).
Rel.
Study
Fields Eval./cand. Held-out rows Hier. vars (rows) Models (calls) Reconstructed 90% coverage med. (range)
Post27 Body measures
22
40/40
112,460
32 (66,010)
220 (440)
224,920 0.910 (0.869–0.929)
Post27 Urinary leakage
18
29/32
63,492
26 (26,018)
117 (234)
63,492 —
Post28 Blood pressure
12
40/40
116,840
40 (68,075)
210 (420)
233,680 0.930 (0.872–0.956)
Post28 Depressive symptoms
11
47/48
127,727
47 (91,044)
305 (610)
127,727 0.901 (0.863–0.914)
Post29 Serum lipids
17
60/60
122,090
54 (41,157)
264 (528)
244,180 0.909 (0.879–0.956)
Post29 Alcohol use
11
36/36
65,628
35 (33,667)
180 (360)
65,628 0.935 (0.905–0.953)
5.3
Cumulative Calibration Evidence
Table 4 lists all fourteen calibration studies from Post21 through Post29. Across them, 917 endpoint
contexts qualified over 1,516,691 held-out endpoint rows, and 3,903 native conjugate models were
fitted in Julia/RxInfer (7,806 calls). Figure 11 shows growth of the cumulative registry and strict
GNN programs from 7,624 contexts and 2,051 programs at Post21 to 8,137 contexts and 2,229
programs at Post29. Figure 12 details native model counts for every newer layer; Post26 kidney and
sleep add 294 models and 588 calls, and Post27–Post29 add 1,296 models and 2,592 calls.
The preceding layers establish complementary evidence. Post21 trace metals qualified 264 of 420
contexts across urine metals and serum copper/selenium/zinc (149,408 held-out rows; 724 models;
maximum oracle error 8.88 × 10−16) and cardiovascular fitness qualified 140 of 205 contexts on
independent 2001–2004 waves (141,653 rows; 510 models), including measured task performance
and published workflow categories. Post22 smoking interview qualified 21 of 22 contexts (28,665
rows; 117 models), retaining one adolescent age-at-initiation context as sparse support. Post23
weight history and self-reported anthropometry qualified all 28 contexts (87,464 rows; 120 models),
including self-reported height, weight, prior-year weight, derived BMI, obesity category, weight
change and weight-loss attempt. Post24 spirometry qualified 78 of 80 contexts (145,985 rows;
436 models), with two sparse second-test curve-count contexts retained as insufficient support.
Post25 medical conditions and respiratory interview qualified 82 of 88 contexts (196,215 rows; 406
models), with six sparse young-adult conditions retained; its endpoints span asthma, hay fever,
COPD, cardiometabolic conditions, arthritis subtype, liver and thyroid history, cancer, gallstones
and exam-safety history. Across all layers, deterministic schema/typing fields, sparse contexts and
no-direct-identification fields are kept separate rather than collapsed.
Table 4. Post21–Post29 calibration studies, waves, evaluated/candidate contexts, held-out endpoint rows,
hierarchical variables (matched held-out rows), native conjugate models (calls), and exact typed or Phenopacket
value reconstructions.
Rel.
Lane
Study
Waves
Eval./cand. Held-out rows Hier. vars (rows)
Native models (calls)
Post21
Clinical
Urine metals & serum trace elements
I/P, H/I
264/420
149,408
117 (57,637)
724 (1,448)
Post21
Phenotype Cardiovascular fitness treadmill
B/C
140/205
141,653
88 (77,433)
510 (1,020)
Post22
Phenotype Smoking interview
P/L
21/22
28,665
20 (14,553)
117 (234)
Post23
Phenotype Weight history & self-reported anthropometry P/L
28/28
87,464
24 (36,106)
120 (240)
Post24
Clinical
Spirometry & respiratory examination
F/G
78/80
145,985
67 (96,140)
436 (872)
Post25
Clinical
Medical conditions & respiratory interview
P/L
82/88
196,215
74 (105,912)
406 (812)
Post26
Clinical
Kidney albuminuria panel
P/L
20/28
59,100
19 (29,926)
96 (192)
Post26
Phenotype Sleep duration & sleep timing
P/L
32/32
99,964
32 (59,155)
198 (396)
Post27
Clinical
Measured body measures & anthropometry
P/L
40/40
112,460
32 (66,010)
220 (440)
Post27
Phenotype Urinary leakage & kidney-condition interview
P/L
29/32
63,492
26 (26,018)
117 (234)
Post28
Clinical
Oscillometric blood pressure & pulse
P/L
40/40
116,840
40 (68,075)
210 (420)
Post28
Phenotype Depressive symptoms & functional impact
P/L
47/48
127,727
47 (91,044)
305 (610)
Post29
Clinical
Serum lipids & lipoprotein panel
P/L
60/60
122,090
54 (41,157)
264 (528)
Post29
Phenotype Alcohol use & heavy drinking
P/L
36/36
65,628
35 (33,667)
180 (360)
20

## Page 21

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
0
10
20
30
40
50
60
70
Endpoint contexts
Body measures
Urinary leakage
Blood pressure
Depressive symptoms
Serum lipids
Alcohol use
40/40
29/32
40/40
47/48
60/60
36/36
A · Post27–29 qualification (dark / total)
Candidate
Evaluated
Kidney
(n=12)
Sleep
(n=28)
Body
(n=32)
BP
(n=20)
Depr.
(n=4)
Lipids
(n=32)
Alcohol
(n=8)
0.84
0.86
0.88
0.90
0.92
0.94
0.96
0.98
1.00
Empirical 90% coverage
B · Numeric interval calibration (Post26–29)
0.0
0.2
0.4
0.6
0.8
1.0
Weighted held-out share
20+
20–39
40–59
60+
62%
77%
57%
49%
23%
18%
27%
24%
16%
16%
27%
C · Blood-pressure category by age
<130/80
130/80–139/89
≥140/90
0.0
0.2
0.4
0.6
0.8
1.0
Weighted held-out share of PHQ-9 responses
Interest
Mood
Sleep
Energy
Appetite
Self-worth
Concentration
Psychomotor
Self-harm
D · PHQ-9 item responses (ages 18+)
Not at all
Several days
>Half days
Nearly daily
Figure 10. Post27–Post29 evidence synthesis. (A) Evaluated versus total candidate endpoint contexts for
six studies (dark/total labels). (B) Empirical 90% predictive-interval coverage for numeric contexts across
Post26–Post29 studies; points are individual contexts, bars show medians and interquartile ranges, dashed
line marks nominal 0.90. (C) Weighted held-out three-level blood-pressure category shares by age scope. (D)
Weighted held-out PHQ-9 response-category profiles for the nine symptom items in ages 18 and older.
5.4
Field Compiler, Local-Encounter and Temporal Replay
The release hypertext evidence atlas contains three verification layers beyond aggregate cohort
calibration (Figures 14 and 15; Table 5 maps pinned resources to evidence). First, the probabilistic
field compiler replayed 28,239 catalog and ontology fields across 314 batches and 158,614 cases
spanning seven families: categorical (61,551), deterministic constraints (58,378), gamma–Poisson
(16,095), beta–Bernoulli (14,139), Dirichlet–categorical (7,081), Gaussian (1,359) and log-normal
(11). Of these, 100,236 cases were verified in native Julia/RxInfer 6.1.0 and 58,378 deterministic
constraints were checked directly; maximum absolute error against the analytical oracles was
2.0 × 10−12. The largest semantic roles were comparison annotations (36,737 fields), trait presence
(19,508), obsolete terms (19,060) and sourced comparative links (16,833), showing that schema
semantics and constraints dominate raw numerical likelihoods in a record catalog.
Across the local release workspace, 2,249 GNN model records were parsed for their section contract
and tensor declarations (Figure 13). Every record contains StateSpaceBlock and Connections;
2,248 declare initial parameterization, time and footer; 1,931 declare explicit equations; 1,915 carry
structured JointFactors; and 316 carry ProbabilisticFields. State-space declarations total
1,297,626 variables, of which 1,232,596 are rank-1 state or observation vectors and 65,030 are rank-2
matrix declarations; explicit canonical matrices A, B and D occur in 7, 2 and 7 records, respectively.
This census separates explicit state-space dynamics (Section 4.2) from the much larger population
of field likelihood matrices and deterministic record graphs, showing that GNN Life uses one record
syntax across heterogeneous model families.
21

## Page 22

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
P21
P22
P23
P24
P25
P26
P27
P28
P29
7600
7700
7800
7900
8000
8100
8200
Cumulative held-out outcome contexts
7,624 7,645
7,673
7,751
7,833
7,885
7,954
8,041
8,137
A · Verified coverage ledger
P21 P22 P23 P24 P25 P26 P27 P28 P29
0
20
40
60
80
100
New programs added per release
88
80
74
4
4
3
3
5
5
B · Strict GNN program growth
New programs
Cumulative programs
2000
2050
2100
2150
2200
2250
2300
Cumulative strict programs
2051
2131
2205 2209 2213 2216 2219 2224 2229
Figure 11. Cumulative qualification growth. (A) Held-out outcome contexts in the cumulative registry
across Post21–Post29. (B) New strict GNN programs added per release (bars) and cumulative programs
(line).
Second, the local EHR benchmark replays one eligible, subject-disjoint held-out encounter from
the open MIMIC-IV Clinical Database Demo on FHIR 2.1.0 (R4, ODbL-1.0) [2, 3, 18], with state
likelihoods estimated in a separate training partition and a relative hematocrit proxy as the reported
state. The timeline contains six snapshots, six selected assays and 16 laboratory observations; six
strict GNN programs answer 42 exact queries with zero central error and maximum enumeration
error 2.61 × 10−15, and the representative Bundle is conformant to Bundle|4.0.1 under validator
7.0.10. This is a representation and replay result on one de-identified demo encounter, not a clinical
validation of MIMIC.
Third, temporal replay across 10 snapshots, both R4 and R5 and 50 strict GNN programs
checked 492 exact queries and 20 cooperative message invariants; maximum central and enumeration
errors were 1.78 × 10−15 and 2.50 × 10−15, and maximum R4/R5 divergence was exactly 0.0. The
matched synthetic R4 and R5 trajectories both evolved 5 →9 →14 →15 →16 active claims across
five snapshots (Figure 15C). Together these layers extend verification from cohort parameters to
compiled schema fields, local encounter timelines and cross-release record dynamics.
5.5
Bidirectional Record–Phenotype Exchange
Table 6 lists the three Post21–Post23 measured-to-reported exchange benchmarks, and Figure 16
places them alongside six earlier benchmarks (glycemia, dentition, hearing, systolic blood pressure,
renal and spirometry); the hypertext evidence atlas documents paired sample sizes, masking,
validator admission and directional equality controls for all nine, plus the ordered blood pressure
study. Each benchmark fits two age-band Dirichlet–Multinomial joint tables on development waves,
renders 72–78 strict GNN programs that exchange a 4-state measured separator with a 2- or 3-state
report conditional, and evaluates paired weighted log-loss contrasts on 5,465–5,647 held-out adults.
Centralized and routed messages agree to at most 2.22 × 10−16; exact enumeration agrees to at
most 1.67 × 10−16; neutral absent-evidence controls return the fitted marginal; and every held-out
target mutation leaves its prediction unchanged (33,078 masked controls for lipids and cotinine,
33,882 for adiposity).
The two directional contrasts in Table 6 are numerically equal for each benchmark, as predicted
by Proposition 4.19: for adiposity, making both measured BMI and waist available improves
reported-obesity log loss by 0.410 (95% CI 0.426 to 0.390), and the reverse report-to-measure
22

## Page 23

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
0
100
200
300
400
500
600
700
800
Native Julia/RxInfer conjugate models in verified receipts
Adiposity cooperation fit
Cotinine cooperation fit
Lipid cooperation fit
Kidney albuminuria
Smoking interview
Urinary leakage
Weight history
Alcohol use
Sleep duration/timing
Blood pressure
Body measures
Serum lipids panel
Depressive symptoms
Medical conditions
Spirometry panel
Cardiovascular fitness
Trace metals
2
2
2
96
117
117
120
180
198
210
220
264
305
406
436
510
724
Post21–Post29 native conjugate models by study
Clinical
Phenotype
Cooperation
Figure 12. Native Julia 1.13.4 / RxInfer.jl 6.1.0 conjugate models by study for the newer Post21–Post29
layers, colored by clinical, phenotype or cooperation lane.
improvement is identical. For lipids the gain over absent evidence is 0.015 (0.023 to 0.007), and for
cotinine/smoking 0.231 (0.253 to 0.213). The table reports paired differences, not causal effects;
each benchmark is a conditional predictive comparison under a fitted joint model.
5.6
Registry Coverage and the FHIR Qualification Frontier
The cumulative registry contains 141,189 variables: 8,137 held-out outcome contexts, 1,895 map-
ping/measured contexts, 22,497 with insufficient independent observations, 39,604 deterministic or
structural fields, 68,941 without direct empirical identification and 115 constant reported states
(Figure 17). All nine release archives Post21–Post29 are cumulative: each preserves its predecessor
byte-for-byte and recomputes its qualification file byte-identically from clean extraction (Table 7).
Native replay of the Post29 archive re-executed 291 conjugate programs across 45 studies (35,718
models; 71,436 calls) with identical receipts, and three standalone wheels (FHIR R4 record, human
HPO, Drosophila phenotype) executed in native RxInfer; Figure 19 tracks archive, replay and
study-roster growth.
Exact FHIR qualification remains 924 of 933 published targets (R4 4.0.1 and R5 5.0.0; Fig-
ure 18).
Four unaltered official R4/R5 Extensions Pack 5.4.1 successor editions qualify sepa-
rately (allergyintolerance-substanceExposureRisk|5.4.1 and iso21090-EN-use|5.4.1; two
witness/fault pairs each, with one host-context control confirming cqf-cdsHooksEndpoint|5.4.1 is
PlanDefinition-only), and twelve molar calculated-LDL diagnostic pairs complement the mass/direct-
LDL branch. The nine open exact profiles (Table 8) all trace to upstream publisher or terminology
blockers: unavailable versioned R4 ValueSet, fixed LOINC display rejection, contradictory Batch-
Bundle literal/pattern, unconstrained HistoryBundle PATCH slice, unresolved SubscriptionNotifica-
tionBundle slice path, and extension placement/context conflicts. Diagnostic canonicals are tracked
23

## Page 24

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
100
101
102
103
Records containing section (log)
ProbabilisticFields
JointFactors
Equations
OntologyAnnotation
Time / Footer
InitialParameterization
ModelName / Annotation
Connections
StateSpaceBlock
316
1,915
1,931
2,247
2,248
2,248
2,249
2,249
2,249
A · Section coverage (2,249 records)
1-D vector
(state/obs)
2-D matrix
(likelihood/etc.)
102
103
104
105
106
Declarations (log)
1,232,596
65,030
Explicit canonical blocks: A=7 · B=2 · C=0 · D=7
B · Declared tensor rank
0.0
0.2
0.4
0.6
0.8
1.0
Prior probability
Human
Drosophila
Ant
Bee
Record long.
Cooperation
0.20
0.30
0.25
0.25
0.50
0.72
0.80
0.70
0.75
0.75
0.50
0.28
teal: state index 0   amber: state index 1 (axis labels model-specific)
C · Initial-state priors D
Figure 13. Corpus-level anatomy of 2,249 GNN model records from the local release workspace. (A) Section
coverage (log-scaled counts); core structural sections are universal, whereas Equations, JointFactors and
ProbabilisticFields identify different rendering families. (B) Declared tensor ranks: 1,232,596 rank-1
vectors and 65,030 rank-2 matrices, with explicit canonical A, B and D blocks in 7, 2 and 7 records. (C)
Initial-state priors D for four phenotype models and two longitudinal record or cooperation models; state-axis
labels are model-specific.
separately: 66 verified diagnostic pairs across nine targets and 18 correction artifacts are retained
but never counted in the 924.
5.7
Reproducibility, Hypertext Provenance and Artifact Lineage
Each release is a self-contained ZIP with SHA-256 manifest and extracted qualification; replay from
clean extraction checks all hashes, recomputes the qualification JSON byte-for-byte, replays every
native conjugate program, and runs standalone wheel smoke tests in Julia. The manuscript figures
and tables are generated from the verified Post29 qualification, verification, handoff and study
summaries, the embedded hypertext evidence atlas, and pinned figure/tables scripts (Appendix G);
all values are traceable to public aggregate artifacts. Full SHA-256 digests appear in Appendix I.
The lineage in Table 7 shows unbroken preservation of Post21–Post28 inside Post29. No raw
participant rows are included in any archive or display; survey data stay in local scratch and only
aggregate sufficient statistics, model parameters, receipts and synthetic examples are published. The
release also embeds a self-contained hypertext evidence atlas (gnn-life-coverage-post29.html)
containing 25 study and profile documents plus 83 distinct external URLs (279 occurrences); the
field-replay, local-encounter and temporal figures above are generated directly from its embedded
JSON, and key links are reproduced in Appendix H.
6
Discussion: What the Evidence Establishes
6.1
Established Scope
The release demonstrates a complete local evidence pipeline from reversible schema-level record en-
coding and ontology-aware phenotype exchange to exact conjugate inference, hierarchical borrowing,
survey-weighted evaluation, exact factor-graph routing, and official FHIR validation receipts. Post26
extends this pipeline to albuminuria and sleep, and Post27–Post29 add body measures, urinary
leakage, blood pressure, depressive symptoms, serum lipids and alcohol use; the atlas figures extend
24

## Page 25

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Table 5. Primary standards, data resources and verification evidence. Each resource is pinned by version and
linked to its bibliography entry; values are drawn from the Post29 hypertext evidence atlas and qualification
summaries.
Resource
Pinned scope
Role in GNN Life
Verified evidence
FHIR R4 4.0.1 / R5 5.0.0
[14, 16]
649 + 295 definitions;
12,927 + 15,312
elements
Base catalogs; reversible
field graphs; typed
projections
924/933 exact targets; base
typed round-trips
HL7 FHIR Validator 7.0.10
[17]
official Java validator;
pinned packages
Profile admission;
positive/fault witness
pairs
924 exact + 4 official 5.4.1
successor editions
LOINC [48]; UCUM [49]
observation codes; units Observation code and
unit semantics; typed
values
118,200 kidney + 392,430
condition reconstructions
openEHR RM 1.1.0 [43];
OMOP CDM 5.4 [42]
typed JSON index;
PERSON projection
Bounded secondary
record adapters
Base JSON preserved
verbatim; scope-limited
HPO [50]; DPO [38]; HAO
[39]; PATO [40]; uPheno
[41]
20,606; 257; 2,596;
2,847; 54,198 terms
Phenotype ontology
imports; explicit
relationship index
OBO, OBO Graphs JSON,
OWL RDF/XML source
bytes
GA4GH Phenopackets v2
[13]
75 messages; 302 fields
Patient-level phenotype
exchange and evidence
99,964 sleep + 87,464 weight
value round-trips
NHANES 2001–2023 waves
[34, 36]
participant-disjoint
development/held-out
cycles
Survey-weighted cohort
evidence and calibration
665 evaluated contexts;
908,454 held-out rows
MIMIC-IV FHIR demo
2.1.0 [2, 3]
open R4 de-identified
encounter; 6 snapshots
Local EHR timeline with
separate state likelihoods
16 labs; 6 programs; 42
queries; Bundle conformant
Julia 1.13.4 [4]; RxInfer.jl
6.1.0 [47]
pinned offline manifest
Native conjugate and
factor-graph execution
34,422 models; 28,239 fields;
max error 2 × 10−12
verification to 28,239 compiled fields (158,614 cases), a six-snapshot MIMIC-IV FHIR encounter
and a ten-snapshot R4/R5 temporal replay. Negative results are retained: 8 of 28 kidney contexts,
6 of 88 medical-condition contexts, 3 of 32 urinary-leakage contexts and 1 of 48 depression contexts
fail independent support and are exposed as insufficient rather than dropped; 9 of 933 FHIR targets
remain open.
6.2
Limitations and Measurement Caveats
All empirical estimates concern observational NHANES waves and conditional predictive associations;
they are not causal effects or clinical decision rules. Conjugate models use declared transformations
(logs for concentrations, litres for spirometry, clock hours for sleep) and unweighted sufficient statistics
with design-weighted scoring; this matches the declared model but does not reproduce the complex
survey likelihood. Instrument, unit and eligibility changes across waves limit transportability and are
documented as dispositions rather than harmonized away. Base typed projections do not establish
official profile admission; only dedicated validator trials do, and exact qualification remains bounded
by upstream artifacts. The phenotype ontology layer indexes explicit relations and does not perform
complete OWL reasoning; the standalone ant/bee/Drosophila examples are synthetic interfaces,
and empirical insect cohort calibration remains future work. Two Post26 measurement caveats are
material: CDC reports that the 2021–2023 urinary albumin assay change yielded values about 6.2%
higher than the earlier fluorescence immunoassay, with bridging equations supplied but not applied
25

## Page 26

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
100
102
104
106
Replay cases (log scale)
Log-normal
Gaussian
Dirichlet–cat.
Beta–Bernoulli
Gamma–Poisson
Deterministic
Categorical
11
1,359
7,081
14,139
16,095
58,378
61,551
A · Field families (158,614 cases)
0
20000
40000
Field count
anatomy assigned
fixed cardinality
observed length
multiplicity
occurrence
structured value
comparative link
obsolete term
trait presence
comparison annot.
2,513
3,760
6,156
9,883
13,417
14,739
16,833
19,060
19,508
36,737
B · Semantic roles
10−16 10−14 10−12 10−10
Max absolute error (log)
R4/R5 parity
Field replay
MIMIC enum.
Temporal ctr.
Temporal enum.
Kidney oracle
Sleep oracle
gate 10−10
0.0
2.0e-12
2.61e-15
1.78e-15
2.50e-15
8.88e-16
3.55e-15
C · Error frontier
28,239 fields · 314 batches · max error 2.0e-12
100,236 native-verified · 58,378 constraints
Figure 14. Field-compiler and numerical verification frontier. (A) 158,614 field-replay cases across seven
likelihood and constraint families (log-scaled bars). (B) Ten largest semantic roles among 28,239 compiled
fields. (C) Maximum absolute error against analytical oracles across schema, local, temporal and Post29
cohort models on a log scale with the 10−10 qualification gate; zero R4/R5 divergence is plotted at the left
limit.
Table 6. Post21–Post23 bidirectional cooperation benchmarks. Contrasts are paired design-weighted log-loss
differences with 95% stratified PSU intervals; negative values favor the evidence condition. Both-vs-absent
and report-vs-absent point estimates coincide by the mutual-information identity of Proposition 4.19.
Rel.
Benchmark
Fit/Holdout adults Programs Msg. checks
Both vs. absent
Report vs. absent
Post21 Serum cholesterol/HDL ↔reported high cholesterol
7,868/5,465
72
24 -0.015 [-0.023, -0.007] -0.015 [-0.023, -0.007]
Post22 Serum cotinine/hydroxycotinine ↔smoking status
7,946/5,513
78
26 -0.231 [-0.253, -0.213] -0.231 [-0.253, -0.213]
Post23 Measured BMI/waist ↔self-reported obesity
7,768/5,647
72
24 -0.410 [-0.426, -0.390] -0.410 [-0.426, -0.390]
to the primary contrasts [35]; and NHANES sleep hours are rounded to the nearest half hour while
clock times are set to missing for extreme-duration recodes [33, 51]. Additional Post27–Post29
caveats concern instrument construction and sampling: PHQ-9 items screen for depressive symptoms
rather than diagnose major depression; alcohol and urinary outcomes are self-report with skip
patterns; blood pressure uses complete three-reading oscillometric triplets; body measures require a
complete component and use sex-specific waist thresholds; and lipid endpoints use either MEC or
fasting-subsample weights, so fasting-subsample prevalences are not general-population prevalences.
The MIMIC-IV demo replay concerns one de-identified encounter and validates representation and
computability, not clinical transportability; field-compiler cases are synthetic element-local tests
of catalog semantics, not participant outcomes. Hypertext source readings verify provenance of
definitions and counts, but do not convert observational associations into causal claims.
6.3
Responsible Use and Next Steps
All resources are public-use aggregate or synthetic. Future layers can extend independent calibration
to additional assay and symptom domains and insect phenotype cohorts, add assay-bridging
sensitivity analyses where CDC supplies crosswalks, strengthen official profile validation when
upstream terminology and publisher artifacts update, and develop richer factor-graph exchange
models beyond two-scope benchmarks while preserving documented receipts, hypertext provenance
and byte-level lineage.
26

## Page 27

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
A · MIMIC-IV FHIR demo local replay
One eligible subject-disjoint encounter; raw identities and shifted origin omitted.
Source: PhysioNet MIMIC-IV Clinical Database Demo on FHIR 2.1.0 (R4).
Local encounter
6 snapshots
6 selected assays
16 lab observations
Strict GNN programs
6 programs
historical state
likelihoods
Exact queries
42 queries
enumeration
performed
Bundle|4.0.1 · HL7 Validator 7.0.10: conformant
central error 0.0 · enumeration error 2.61e-15 · ODbL-1.0 R4 demo
B · Temporal replay
Max enum. error 2.50e-15 · releases R4 and R5.
10 snapshots; linked cooperative message checks.
10
snapshots
50
strict programs
492
exact queries
20
message checks
1.78e-15
max central error
0.0
max R4/R5 error
S1
S2
S3
S4
S5
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Active claims
5
9
14
15
16
C · Synthetic R4/R5 scenario
R4
R5
Arrivals: 5, 4, 5, 1, 3; R4/R5 coincide exactly.
Figure 15. Local and temporal replay. (A) MIMIC-IV FHIR demo encounter (R4, version 2.1.0): six
snapshots, six selected assays, 16 laboratory observations, six strict GNN programs, 42 exact queries and
conformant Bundle|4.0.1 validation. (B) Ten-snapshot temporal replay metrics across R4/R5. (C) Active-
claim trajectories for the matched synthetic R4 and R5 scenarios; the paths coincide exactly.
Table 7. Cumulative Post21–Post29 release lineage: archive SHA-256 prefix, verified payload members, new
held-out contexts, cumulative held-out contexts, and cumulative strict GNN programs.
Release
Archive SHA-256 (prefix)
Members
New contexts
Cumulative contexts
Cumulative programs
Post21
398d32839db1f14e...
6,396
404
7,624
2,051
Post22
316f053b4eabd0dd...
6,599
21
7,645
2,131
Post23
e822b89dc2e9a17a...
6,790
28
7,673
2,205
Post24
7be89b5ea250e745...
6,824
78
7,751
2,209
Post25
0f6d2346aa9c7f3e...
6,858
82
7,833
2,213
Post26
6e6142137fda3753...
6,902
52
7,885
2,216
Post27
57c1cd0ed881dad2...
6,946
69
7,954
2,219
Post28
fca91f94de62ce8e...
6,994
87
8,041
2,224
Post29
1dacc2625d0850c7...
7,042
96
8,137
2,229
7
Conclusion: Verified GNN Evidence and Open Frontier
GNN Life now provides a verified dual-domain foundation for healthcare-record and phenotype
modeling in Generalized Notation Notation: reversible FHIR-grounded record graphs, ontology-
aware phenotype import and Phenopackets exchange, exact conjugate/hierarchical inference with
native Julia/RxInfer receipts, and audited cross-domain message passing. Post29 brings cumulative
verified coverage to 8,137 held-out outcome contexts, 2,229 strict GNN programs and 35,718
replayed native models, with Post21–Post28 preserved byte-for-byte and exact FHIR qualification
documented at 924 of 933 plus four official successor editions. Field-compiler replay adds 28,239
compiled fields and 158,614 cases, while MIMIC-IV and temporal replays contribute 42 and 492
exact queries with conformant Bundle validation and exact R4/R5 parity. Formal definitions, proofs,
hyperlinked sources, visualizations and reproducible artifact digests make scope, successes and
remaining limitations inspectable.
The appendices collect supplemental formalism, estimation details, profile-admission notes, audit
registers, reproduction commands, hypertext sources and artifact digests. Supplements A–C expand
methods; Supplements D–I are audit and reproducibility registers.
27

## Page 28

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
−0.4
−0.3
−0.2
−0.1
0.0
Paired log-loss difference (full evidence − absent; negative favors evidence)
Adiposity / self-report  (n=5,647)
Cotinine / smoking  (n=5,513)
Glycohemoglobin / diabetes report  (n=5,767)
Bilateral hearing / report  (n=2,672)
Dentition / oral health report  (n=7,039)
Systolic BP / reported history  (n=5,853)
Lipids / reported cholesterol  (n=5,465)
Urine ACR / kidney report  (n=5,901)
Spirometry / asthma history  (n=3,709)
directions coincide: max |Δ| = 2.4e-16
A · Full-evidence gain across nine exchange benchmarks
record → phenotype
phenotype → record
2000
4000
6000
8000
Held-out participants
10−2
10−1
|Paired log-loss difference| (log)
Adiposity
Cotinine
Glycemia
Hearing
Dental
BP
Lipids
Renal
Spirometry
B · Effect vs. sample size
Figure 16.
Exchange-benchmark atlas across nine record–phenotype tasks.
(A) Full-evidence minus
absent-evidence paired log-loss differences with 95% PSU-bootstrap intervals; teal circles/lines denote
measured-record evidence predicting a report, amber open diamonds/dashed lines denote reported phenotype
evidence predicting a measured state. The two directional estimates coincide to maximum absolute difference
2.4 × 10−16 by Proposition 4.19. (B) Absolute effect magnitude against held-out participant count on a log
scale; the three Post21–Post23 benchmarks appear with the six earlier benchmarks. Negative values in (A)
favor the full-evidence condition.
Table 8. The nine remaining historical exact FHIR targets and recorded upstream blocker dispositions. All
nine remain open pending upstream artifacts or terminology releases; separately named diagnostic canonicals
are preserved in the archive.
Suite Canonical suffix
Version Recorded upstream blocker
R4
AllergyIntolerance-substanceExposureRisk 4.0.1
Publisher invariant on extension
R4
cds-hooks GuidanceResponse
4.0.1
Extension context conflict
R4
iso21090-EN-use
4.0.1
Versioned ValueSet unavailable
R4
lipidprofile
4.0.1
Published LOINC displays rejected
R5
batch-bundle
5.0.0
Contradictory code and pattern
R5
cds-hooks GuidanceResponse
5.0.0
Extension context conflict
R5
history-bundle
5.0.0
Unconstrained prohibited PATCH slice
R5
lipidprofile
5.0.0
Published LOINC displays rejected
R5
subscription-notification-bundle
5.0.0
Unresolvable published slice path
A
Supplement: GNN State-Space Matrix Calculus
This supplement expands Section 4.2. Table 9 summarises the objects, dimensions, normalization
constraints, conjugate roles and local source examples for the GNN state-space matrices. For the
concrete local records used in Figure 5,
Arec =

0.80
0.20
0.20
0.80
!
,
Brec =

0.90
0.10
0.10
0.90
!
,
Drec = (0.50, 0.50),
Acoop =

0.86
0.24
0.14
0.76
!
,
Bcoop =

0.81
0.23
0.19
0.77
!
,
Dcoop = (0.72, 0.28),
where every displayed column sums to one. The cooperation record additionally declares K, Lexam,
a two-component query-cost vector (0.28, 0.06) and a policy variable. Policy scoring consumes C
and the query cost; observation likelihoods update beliefs only through A, B and D.
28

## Page 29

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
0%
25%
50%
75%
100%
Share of registered variables (total count at right)
FHIR fields
Phenotype terms
Study variables
11%
89%
28,239
18%
36%
42%
101,807
43%
12%
34%
8%
11,143
Cumulative registry disposition by namespace
Held-out outcome context
Mapping or measured context only
Insufficient independent observations
Deterministic or structural
No direct empirical identification
Constant reported state
Figure 17. Cumulative registry disposition by namespace. Percentages are shares within each namespace;
total variable counts appear at right.
0
200
400
600
800
Exact published FHIR profile targets
924 verified
9 open · upstream blockers
A · Exact qualification 924 / 933
0.0
0.5
1.0
1.5
2.0
2.5
Open exact targets by recorded disposition
Publisher invariant on extension
Versioned ValueSet unavailable
Contradictory code and pattern
Unconstrained prohibited PATCH slice
Unresolvable published slice path
Extension context conflict
Published LOINC displays rejected
1
1
1
1
1
2
2
B · Remaining nine exact targets
Figure 18. Published FHIR exact qualification frontier. (A) 924 of 933 exact targets verified, with 9
remaining upstream-blocked profiles. (B) Recorded dispositions of the nine open exact targets.
Table 9. GNN state-space matrix supplement. Matrices are declared in StateSpaceBlock; entries are
parent-conditioned probabilities in column-oriented GNN notation. Model examples are local source records
used for Figures 5 and 13.
Object
Dimension
Semantics and normalization
Conjugate / computational
role
Source examples
A
O × S
Likelihood P(o | s) = Ao,s;
columns sum to one:
P
o Ao,s = 1
Each column
A:,s ∼Dirichlet(αA
:,s);
posterior counts add no,s
Record A,
cooperation A,
phenotype A
B
S × S × U
Transition P(s′ | s, u) = Bs′,s,u;
P
s′ Bs′,s,u = 1
Columns
B:,s,u ∼Dirichlet(αB
:,s,u);
posterior counts add
ns′,s,u
Record B,
cooperation B
K, L
H × S, OP × H
Auxiliary phenotype transition
and examination likelihood
used by the longitudinal
cooperation model
Same column-stochastic
and Dirichlet treatment as
B and A
Cooperation
K, Lexam
29

## Page 30

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Object
Dimension
Semantics and normalization
Role
Examples
C
O
Finite outcome-preference
vector; sign and scale depend
on the active-inference
convention and are never an
observation likelihood
Used in policy scoring; not
estimated by observation
counts in GNN Life
Record-level
policy/decision
examples
D
S
Initial-state prior P(s0) = Ds;
simplex constraint P
s Ds = 1
D ∼Dirichlet(αD);
posterior adds initial-state
counts
Human,
Drosophila, ant,
bee, record and
cooperation
records
q(st)
S
Filtering belief over latent state
at window t
Exact forward update from
A, B, D; residual norm
reported by replay
Synthetic and
hybrid GNN
records
30

## Page 31

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
P21P22P23P24P25P26P27P28P29
6400
6600
6800
7000
Verified archive members
6,396
6,599
6,790
6,824
6,858
6,902
6,946
6,994
7,042
A · Cumulative archive integrity
P21P22P23P24P25P26P27P28P29
260
265
270
275
280
285
290
295
Native replay programs
B · Native replay coverage
Programs
Models
P21P22P23P24P25P26P27P28P29
30.0
32.5
35.0
37.5
40.0
42.5
45.0
Native studies replayed
31
33
35
36
37
39
41
43
45
C · Study roster growth
33000
33500
34000
34500
35000
35500
Native conjugate models
Figure 19. Verification growth across Post21–Post29. (A) Cumulative verified archive payload members.
(B) Native replay programs and conjugate models. (C) Number of native studies replayed.
31

## Page 32

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
The supplementary portability atlas in Figure 20 reads the full state-space specification of
work/cooperation/longitudinal.gnn.md: record likelihood A, latent transition B, phenotype
transition K, examination likelihood Lexam, initial prior D and query-cost vector.
0
1
0
1
0.86
0.24
0.14
0.76
0
1
0
1
0.81
0.23
0.19
0.77
0
1
0
1
0.93
0.36
0.07
0.64
0
1
0
1
0.91
0.17
0.09
0.83
0.0
0.5
1.0
state 1
state 0
0.28
0.72
D · initial-state prior
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
phenotype exam
record exam
0.06
0.28
query_cost · policy input (argmax info − cost)
Cooperation state-space matrix atlas (work/cooperation/longitudinal.gnn.md)
A · record likelihood
P(o|s)  ·  col. sums = 1
B · transition
P(s'|s)  ·  col. sums = 1
K · phenotype transition
P(h|s)  ·  col. sums = 1
L_exam · exam likelihood
P(rep|h)  ·  col. sums = 1
Figure 20. Supplementary cooperation state-space matrix atlas for the longitudinal cooperation model.
Four column-stochastic matrices describe the synthetic record–phenotype model: record likelihood A, latent
transition B, phenotype transition K and examination likelihood Lexam; all columns sum to one. The bottom
panels show the initial-state prior D = (0.72, 0.28) and the query-cost vector (0.28, 0.06) passed to the policy
scoring rule.
The exact matrix filter of (4.11)–(4.12) is evaluated by the following recursion:
1. initialise q0(s) = Ds;
2. for t = 0, . . . , T −1, form the one-step prediction q−(st+1 | ut) = P
s Bst+1,s,utqt(s);
3. observe ot and normalise qt(s) = Aot,s q−(s)/ P
s′ Aot,s′q−(s′);
4. for C-dependent planning, score each control with the current belief and preference vector,
retaining the declared control indices;
5. record column-sum residuals, posterior normalisation residuals and receipt hashes in the native
manifest.
All observed reprojections reported in this work satisfy column-sum residuals below machine precision;
where an observation factor is absent, the prediction step is the identity message and the belief
remains the previous marginal.
B
Supplement: Survey Estimation and Prior-Selection Details
Design-weighted scoring uses the estimator
bR(θ) =
P
i∈H wi ℓi(θ)
P
i∈H wi
,
(B.1)
where H is the untouched held-out cycle, wi is the published examination or interview weight, and
ℓi is log loss, Brier score or interval coverage. Uncertainty intervals resample primary sampling
units with replacement within strata (paired across compared models); no participant-level rows
enter the release.
For hierarchical borrowing, each age band b uses target fit rows Db and opposite-band donor
rows D−b. The Normal prior centre and variance follow (4.19) with m0 = 10−3; the Dirichlet
32

## Page 33

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
prior follows (4.21); the borrowing mass is selected on tuning rows only over M = {0, 4, 16, 64} by
(4.22). A hierarchical report requires m⋆
b > 0 and held-out support thresholds. Table 10 summarises
band-level evidence for the eight studies in Post26–Post29: borrowing intervals range from 16 of 44
(urinary leakage) to 51 of 85 (blood pressure), while the paired intervals that include zero or favour
direct estimation are reported explicitly for every study.
Table 10. Post26–Post29 hierarchical donor-borrowing supplement. Counts classify every band-level paired
95% PSU interval as favoring borrowing (upper bound below zero), including zero, or favoring direct estimation
(lower bound above zero).
Release
Study
Band comparisons
Favor borrowing
Include zero
Favor direct
Post26
Kidney albuminuria
38
21
16
1
Post26
Sleep duration/timing
83
35
43
5
Post27
Body measures
90
21
65
4
Post27
Urinary leakage
44
16
14
14
Post28
Blood pressure
85
51
25
9
Post28
Depressive symptoms
129
39
66
24
Post29
Serum lipids
102
24
64
14
Post29
Alcohol use
72
23
28
21
Forecast calibration uses the probability integral transform ui = Φ((yi −µi)/√vi), empirical
90% coverage (4.24), weighted mean absolute error and multicategory Brier score (4.25). Sleep-
timing intervals exceed nominal coverage because discrete clock bins and overdispersion produce
conservative predictive intervals; the values are reported as observed calibration without post-hoc
interval tuning.
C
Supplement: FHIR Profile Admission and Blocker Ledger
Exact qualification remains 924 of 933 published targets for R4 4.0.1 and R5 5.0.0. A target is counted
as exact only when a positive witness is admitted by official HL7 Validator 7.0.10 under the unchanged
canonical and version and a single attributable fault is rejected at the targeted constraint. Four
unaltered official R4/R5 Extensions Pack 5.4.1 successor editions qualify separately (two witness/fault
pairs per edition; one host-context control confirms the cqf-cdsHooksEndpoint|5.4.1 constraint
is PlanDefinition-only). Diagnostic canonicals remain outside the exact count: Post21 contributes
12 molar calculated-LDL pairs, and the diagnostic ledger retains 66 verified pairs across nine targets
together with 18 correction artifacts. Native admission re-executes five strict GNN gate programs
over 62 cases. The nine open exact targets listed in Table 8 trace to unavailable versioned R4
ValueSet artifacts, LOINC display rejection, contradictory BatchBundle literal/pattern constraints,
an unconstrained HistoryBundle PATCH slice, unresolved SubscriptionNotificationBundle slicing
and extension placement or context conflicts; each remains open pending upstream artifacts or
terminology releases.
D
Supplement: Registry Disposition Taxonomy
• Held-out outcome context: an evaluated endpoint with disjoint development/held-out waves
or PSUs, support thresholds met, native model receipts and a registry binding.
• Mapping or measured context only: a source field or typed mapping with documented
measurement/context semantics but no direct held-out outcome model.
33

## Page 34

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
• Insufficient independent observations: candidate scope lacking enough independent cycles,
fit/tuning rows, PSUs, or category support.
• Deterministic or structural: identity, unit-conversion, schema/cardinality or fixed constraint
fields with no stochastic likelihood.
• No direct empirical identification: registry scope without an identifiable outcome or
independent group in the available public data.
• Constant reported state: recorded reporting channel with one observed state in the studied
source.
E
Supplement: Complete Post26 Endpoint Ledger
Table 11 lists all 60 candidate Post26 contexts with final disposition, held-out row count and
empirical 90% coverage where available.
Table 11. Complete Post26 candidate endpoint ledger: lane (C clinical, P phenotype), endpoint key, label,
study family, disposition, held-out rows and empirical 90% coverage where applicable.
L
Endpoint
Label
Family
Status
Rows Cov. 90%
C
age-20-plus:
urxuma-log
Log urine albumin
urine albumin evaluated
5,910
0.876
C
age-20-plus:
urxucr-log
Log urine creatinine
urine
creatinine
evaluated
5,910
0.880
C
age-20-plus:
urdact-log
Log albumin/creatinine
ratio
albuminuria
ratio
evaluated
5,910
0.871
C
age-20-plus:
acr-stage
Albuminuria stage
(ACR)
albuminuria
ratio
evaluated
5,910
—
C
age-20-plus:
acr-elevated
Albumin/creatinine
ratio at or above 30
mg/g
albuminuria
ratio
evaluated
5,910
—
C
age-20-plus:
urdumalc
Urine albumin
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-20-plus:
urducrlc
Urine creatinine
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-20-39:
urxuma-log
Log urine albumin
urine albumin evaluated
1,524
0.863
C
age-20-39:
urxucr-log
Log urine creatinine
urine
creatinine
evaluated
1,524
0.875
C
age-20-39:
urdact-log
Log albumin/creatinine
ratio
albuminuria
ratio
evaluated
1,524
0.855
C
age-20-39:acr-
stage
Albuminuria stage
(ACR)
albuminuria
ratio
evaluated
1,524
—
C
age-20-39:acr-
elevated
Albumin/creatinine
ratio at or above 30
mg/g
albuminuria
ratio
evaluated
1,524
—
C
age-20-39:
urdumalc
Urine albumin
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-20-39:
urducrlc
Urine creatinine
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
34

## Page 35

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
L
Endpoint
Label
Family
Status
Rows Cov. 90%
C
age-40-59:
urxuma-log
Log urine albumin
urine albumin evaluated
1,700
0.868
C
age-40-59:
urxucr-log
Log urine creatinine
urine
creatinine
evaluated
1,700
0.882
C
age-40-59:
urdact-log
Log albumin/creatinine
ratio
albuminuria
ratio
evaluated
1,700
0.856
C
age-40-59:acr-
stage
Albuminuria stage
(ACR)
albuminuria
ratio
evaluated
1,700
—
C
age-40-59:acr-
elevated
Albumin/creatinine
ratio at or above 30
mg/g
albuminuria
ratio
evaluated
1,700
—
C
age-40-59:
urdumalc
Urine albumin
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-40-59:
urducrlc
Urine creatinine
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-60-plus:
urxuma-log
Log urine albumin
urine albumin evaluated
2,686
0.906
C
age-60-plus:
urxucr-log
Log urine creatinine
urine
creatinine
evaluated
2,686
0.883
C
age-60-plus:
urdact-log
Log albumin/creatinine
ratio
albuminuria
ratio
evaluated
2,686
0.905
C
age-60-plus:
acr-stage
Albuminuria stage
(ACR)
albuminuria
ratio
evaluated
2,686
—
C
age-60-plus:
acr-elevated
Albumin/creatinine
ratio at or above 30
mg/g
albuminuria
ratio
evaluated
2,686
—
C
age-60-plus:
urdumalc
Urine albumin
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
C
age-60-plus:
urducrlc
Urine creatinine
detection state
assay
detection flag
insufficient
training or
tuning support
—
—
P
age-18-plus:
sld012
Weekday or workday
sleep hours
reported sleep
duration
evaluated
6,272
0.934
P
age-18-plus:
sld013
Weekend sleep hours
reported sleep
duration
evaluated
6,270
0.922
P
age-18-plus:
weekend-minus-
weekday
Weekend minus
weekday sleep hours
reported sleep
duration
evaluated
6,250
0.934
P
age-18-plus:
short-sleep-
weekday
Weekday sleep below 7
hours
reported sleep
duration
evaluated
6,272
—
P
age-18-plus:
weekday-clock-
duration
Derived weekday sleep
duration from clock
times
derived sleep
timing
evaluated
6,233
0.938
P
age-18-plus:
weekday-
midpoint
Derived weekday sleep
midpoint clock time
derived sleep
timing
evaluated
6,233
0.969
P
age-18-plus:
weekend-clock-
duration
Derived weekend sleep
duration from clock
times
derived sleep
timing
evaluated
6,226
0.927
P
age-18-plus:
weekend-
midpoint
Derived weekend sleep
midpoint clock time
derived sleep
timing
evaluated
6,226
0.983
35

## Page 36

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
L
Endpoint
Label
Family
Status
Rows Cov. 90%
P
age-18-39:
sld012
Weekday or workday
sleep hours
reported sleep
duration
evaluated
1,824
0.934
P
age-18-39:
sld013
Weekend sleep hours
reported sleep
duration
evaluated
1,821
0.919
P
age-18-39:
weekend-minus-
weekday
Weekend minus
weekday sleep hours
reported sleep
duration
evaluated
1,819
0.940
P
age-18-39:
short-sleep-
weekday
Weekday sleep below 7
hours
reported sleep
duration
evaluated
1,824
—
P
age-18-39:
weekday-clock-
duration
Derived weekday sleep
duration from clock
times
derived sleep
timing
evaluated
1,815
0.938
P
age-18-39:
weekday-
midpoint
Derived weekday sleep
midpoint clock time
derived sleep
timing
evaluated
1,815
0.967
P
age-18-39:
weekend-clock-
duration
Derived weekend sleep
duration from clock
times
derived sleep
timing
evaluated
1,808
0.925
P
age-18-39:
weekend-
midpoint
Derived weekend sleep
midpoint clock time
derived sleep
timing
evaluated
1,808
0.961
P
age-40-59:
sld012
Weekday or workday
sleep hours
reported sleep
duration
evaluated
1,718
0.935
P
age-40-59:
sld013
Weekend sleep hours
reported sleep
duration
evaluated
1,716
0.920
P
age-40-59:
weekend-minus-
weekday
Weekend minus
weekday sleep hours
reported sleep
duration
evaluated
1,711
0.921
P
age-40-59:
short-sleep-
weekday
Weekday sleep below 7
hours
reported sleep
duration
evaluated
1,718
—
P
age-40-59:
weekday-clock-
duration
Derived weekday sleep
duration from clock
times
derived sleep
timing
evaluated
1,704
0.918
P
age-40-59:
weekday-
midpoint
Derived weekday sleep
midpoint clock time
derived sleep
timing
evaluated
1,704
0.957
P
age-40-59:
weekend-clock-
duration
Derived weekend sleep
duration from clock
times
derived sleep
timing
evaluated
1,704
0.924
P
age-40-59:
weekend-
midpoint
Derived weekend sleep
midpoint clock time
derived sleep
timing
evaluated
1,704
0.984
P
age-60-plus:
sld012
Weekday or workday
sleep hours
reported sleep
duration
evaluated
2,730
0.940
P
age-60-plus:
sld013
Weekend sleep hours
reported sleep
duration
evaluated
2,733
0.925
P
age-60-plus:
weekend-minus-
weekday
Weekend minus
weekday sleep hours
reported sleep
duration
evaluated
2,720
0.941
P
age-60-plus:
short-sleep-
weekday
Weekday sleep below 7
hours
reported sleep
duration
evaluated
2,730
—
P
age-60-plus:
weekday-clock-
duration
Derived weekday sleep
duration from clock
times
derived sleep
timing
evaluated
2,714
0.945
36

## Page 37

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
L
Endpoint
Label
Family
Status
Rows Cov. 90%
P
age-60-plus:
weekday-
midpoint
Derived weekday sleep
midpoint clock time
derived sleep
timing
evaluated
2,714
0.976
P
age-60-plus:
weekend-clock-
duration
Derived weekend sleep
duration from clock
times
derived sleep
timing
evaluated
2,714
0.906
P
age-60-plus:
weekend-
midpoint
Derived weekend sleep
midpoint clock time
derived sleep
timing
evaluated
2,714
0.986
F
Supplement: Native Conjugate Replay Roster
Table 12 lists every native conjugate study replayed from the Post29 archive.
Table 12. All 45 native conjugate studies replayed from the Post29 archive with model and native-call
counts.
Native study receipt
Models
Calls
conjugate-austraits-adult-morphology
4,358
8,716
conjugate-combine-mammal-genus
2,930
5,860
conjugate-dgrpool-sleep-rhythm-line
744
1,488
conjugate-dgrpool-wing-line
1,938
3,876
conjugate-fishmorph-genus
2,526
5,052
conjugate-leptraits-wing-morphology
462
924
conjugate-mimic-fhir-lab-observations
53
106
conjugate-nhanes-adiposity-report
2
4
conjugate-nhanes-alcohol
180
360
conjugate-nhanes-assays
811
1,622
conjugate-nhanes-audiometry-coupling
12
24
conjugate-nhanes-balance-function
244
488
conjugate-nhanes-bilateral-hearing
2
4
conjugate-nhanes-biomarkers
949
1,898
conjugate-nhanes-blood-pressure
210
420
conjugate-nhanes-body-measures
220
440
conjugate-nhanes-bp-cooperation
3
6
conjugate-nhanes-cognition-performance
353
706
conjugate-nhanes-cotinine-smoking
2
4
conjugate-nhanes-cvfitness-exam
510
1,020
conjugate-nhanes-dental-evidence-exchange
3
6
conjugate-nhanes-depression
305
610
conjugate-nhanes-dietary-recall
5,961
11,922
conjugate-nhanes-dxa-scan
2,039
4,078
conjugate-nhanes-endocrine-metabolism
687
1,374
conjugate-nhanes-functioning
1,427
2,854
conjugate-nhanes-functioning-pair
24
48
conjugate-nhanes-glycemia-exchange
3
6
conjugate-nhanes-hematology-chemistry
1,101
2,202
conjugate-nhanes-kidney-albuminuria
96
192
conjugate-nhanes-lipids-panel
264
528
conjugate-nhanes-lipids-report
2
4
conjugate-nhanes-medical-conditions
406
812
conjugate-nhanes-oral-health
3,300
6,600
conjugate-nhanes-ordered-systolic
2
4
conjugate-nhanes-renal-report
2
4
37

## Page 38

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Native study receipt
Models
Calls
conjugate-nhanes-sleep-duration
198
396
conjugate-nhanes-smoking-interview
117
234
conjugate-nhanes-spirometry-panel
436
872
conjugate-nhanes-spirometry-report
2
4
conjugate-nhanes-thyroid-elastography
615
1,230
conjugate-nhanes-trace-metals
724
1,448
conjugate-nhanes-urinary-leakage
117
234
conjugate-nhanes-weight-report
120
240
conjugate-saproxylic-beetles-genus
1,258
2,516
G
Supplement: Reproduction and Figure-Generation Commands
From a clean extraction of gnn-life-rxinfer-2026.12.17.post29.zip:
shasum -a 256 -c SHA256SUMS
export JULIA_PKG_OFFLINE=true JULIA_LOAD_PATH=@:@stdlib \
OPENBLAS_NUM_THREADS=1 JULIA_NUM_THREADS=1
python3.14 -B post29/verify.py --scratch "$LIFE_SCRATCH"
python3.14 -B post29/native_smoke.py --scratch "$LIFE_SCRATCH"
sh post29/smoke_wheels.sh "$LIFE_SCRATCH" "$PWD"
With the local aggregate outputs present, the manuscript pipeline runs in this order (front-matter
figures last, so they override earlier drafts):
python make_assets.py
python make_extra_assets.py
python make_front_figures.py
python make_gnn_matrix_figures.py
python make_post29_figures.py
python make_atlas_figures.py
python refresh_appendix_hashes.py
pdflatex gnn-life-manuscript && bibtex gnn-life-manuscript
pdflatex gnn-life-manuscript && pdflatex gnn-life-manuscript
H
Supplement: Hypertext Evidence Atlas and Primary-Source
Register
The release hypertext document gnn-life-coverage-post29.html embeds 25 study, registry
and profile documents alongside interactive evidence tables and 83 distinct external URLs (279
occurrences). Protocol 4.29 was applied to the sources used in this revision: definitions, versions,
sample counts and dispositions were checked against the embedded documents, public codebooks or
publisher pages before being cited. Table 13 reproduces the key primary links, including the six
Post27–Post29 NHANES source domains so the PDF remains independently navigable; references
additionally expose clickable DOIs and URLs. All local study documents, field codebooks and
profile-case records remain available in the released archive and hypertext atlas, while raw participant
rows remain outside both.
38

## Page 39

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Table 13. Primary external hyperlinks extracted from the Post26 evidence atlas and used for this revision.
Local study documents in the atlas additionally contain per-field codebook links; representative CDC NHANES
pages are listed individually.
Resource
Clickable source
FHIR R4 specification
https://hl7.org/fhir/R4/
FHIR R5 specification
https://hl7.org/fhir/R5/
FHIR profiling and validation
https://hl7.org/fhir/R5/profiling.html
HL7 FHIR validator 7.0.10
https://github.com/hapifhir/org.hl7.fhir.core
LOINC
https://loinc.org/
UCUM
https://ucum.org/
Phenopackets v2 schema
https://phenopacket-schema.readthedocs.io/en/latest/schema.html
MIMIC-IV Clinical Database Demo
on FHIR 2.1.0
https://physionet.org/content/mimic-iv-fhir-demo/2.1.0/
MIMIC-IV on FHIR (JAMIA 2023)
https://doi.org/10.1093/jamia/ocad002
KDIGO 2012 CKD guideline
(albuminuria stages)
https://doi.org/10.1038/kisup.2012.73
NHANES SLQ 2021–2023
documentation
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm
NHANES SLQ 2017–2020
documentation
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_SLQ.htm
NHANES ALB_CR 2021–2023
documentation
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/
ALB_CR_L.htm
NHANES survey methods and
analytic guidelines
https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx
NHANES blood pressure exam
(2021–2023)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/
BPXO_L.htm
NHANES blood pressure interview
(2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BPQ_L.htm
NHANES spirometry (2009–2010)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/SPX_F.htm
NHANES spirometry (2011–2012)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm
NHANES medical conditions
(2011–2012)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MCQ_G.htm
NHANES audiometry (2009–2010)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/AUX_F.htm
NHANES audiometry (2017–March
2020)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_AUX.htm
NHANES dentition (2017–March
2020)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_
OHXDEN.htm
NHANES glycohemoglobin
(2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/GHB_L.htm
NHANES diabetes interview
(2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DIQ_L.htm
Generalized Notation Notation
repository
https://github.com/ActiveInferenceInstitute/Generalized_
Notation_Notation
RxInfer.jl repository
https://github.com/ReactiveBayes/RxInfer.jl
NHANES body measures (2017–2020
/ 2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BMX.htm
· https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BMX_L.htm
39

## Page 40

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
Resource
Clickable source
NHANES kidney/urologic interview
(2017–2020 / 2021–2023)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_
KIQ_U.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/
DataFiles/KIQ_U_L.htm
NHANES oscillometric blood
pressure (2017–2020 / 2021–2023)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_
BPXO.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/
DataFiles/BPXO_L.htm
NHANES depressive symptoms
(2017–2020 / 2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_DPQ.htm
· https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DPQ_L.htm
NHANES total cholesterol and HDL
(2017–2020 / 2021–2023)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_
TCHOL.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/
DataFiles/TCHOL_L.htm · https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/HDL_L.htm
NHANES triglycerides and LDL
equations (2017–2020 / 2021–2023)
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_
TRIGLY.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/
DataFiles/TRIGLY_L.htm
NHANES alcohol use interview
(2017–2020 / 2021–2023)
https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_ALQ.htm
· https:
//wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/ALQ_L.htm
I
Supplement: Artifact Digest Register
Post29 release artifacts (SHA-256)
4c038a2a007d5a2303c006a378175ede24e664da36362291ac5988167506a3cd
gnn-life-coverage-post29.html
8b929ad9cf3001ad72579ee2a938a1c4f7e179cb5173860f37670769092d8567
gnn-life-qualification-post29.json
324258520d1ecf99e8762aac869bf30538a0af621f7e19ec52e6d95c2057e032
gnn-life-rxinfer-2026.12.17.post29.SHA256
1dacc2625d0850c7c05755f1f6006572e956f89d36f8d58f608f4e7b7f0324bd
gnn-life-rxinfer-2026.12.17.post29.zip
21352e30f4bf1d4f28964318a5f2c3442795a9bb44ef2333059d2e2fde04b590
gnn-life-verification-post29.json
3ffe9c730f0ae55308ff9329feacb37db37964335bfadded19c53444d7b2517b
gnn-life-handoff-post29.json
83e9fe51cbb6ee154011541f4443205d7093617317f21bed0aa774746c842389
gnn-life-handoff-post29.md
Cumulative lineage (Post21-Post29 archives)
398d32839db1f14e569c35ceea382c4ce0327af5b02bbcf6e3e3027135c4c066
gnn-life-rxinfer-2026.12.17.post21.zip
a6193cb4a46adcad24aaafda9f9f2779649da22208dee65ba2f8f16160628cf9
gnn-life-qualification-post21.json
316f053b4eabd0dd80a85ef1830574e60bd243a705886914c2267de805f9ddc6
gnn-life-rxinfer-2026.12.17.post22.zip
b1b67c0b3942c70c658cea03a5d6787933c28c99d0a6a2ec9717e808d70be19f
gnn-life-qualification-post22.json
e822b89dc2e9a17a73acdbd544d1a008ab1efd63bfa9dcf8b50c85634c3767e0
gnn-life-rxinfer-2026.12.17.post23.zip
bcf7f3e9c925b233735688e77c98848c07b5491fd73288534b0db338f0832c45
40

## Page 41

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
gnn-life-qualification-post23.json
7be89b5ea250e7456ed4fd8ac79ed8fead5ff029ab5149bf95693456ede67209
gnn-life-rxinfer-2026.12.17.post24.zip
ab81ed72fc1ae2742f5dceeb106ad4f0d2ceb61f43c68f33cf9df68a7b81da6f
gnn-life-qualification-post24.json
0f6d2346aa9c7f3e0780b1a3ff1e662c9ffea1f71f27beb8c5ca68d3a88252eb
gnn-life-rxinfer-2026.12.17.post25.zip
073c09ab00e980062751444553736acda9301d396ed9f408bca1b1666da5c708
gnn-life-qualification-post25.json
6e6142137fda375389ef6aec61aa8779ad24a87f3ef89256e286260aca2f9fe9
gnn-life-rxinfer-2026.12.17.post26.zip
40e72f83858bf5e56172357cc0e54245afa3fd452588fc3ce356ff0cd9a091db
gnn-life-qualification-post26.json
57c1cd0ed881dad228bc9b3436ad05d3c7f38b24620671212f435275cc768154
gnn-life-rxinfer-2026.12.17.post27.zip
415e9e27ce3b81b7dc94daaad1c3fd93f9b5adcb260fded4d6abcb42fbcf4258
gnn-life-qualification-post27.json
fca91f94de62ce8e303e9168c5b64c333c0cd02cdf7f21edda631d538c83d2cd
gnn-life-rxinfer-2026.12.17.post28.zip
04f0451cb3c306b9138f12af3195e49ea105e046b268accd2653a6878a2bd754
gnn-life-qualification-post28.json
1dacc2625d0850c7c05755f1f6006572e956f89d36f8d58f608f4e7b7f0324bd
gnn-life-rxinfer-2026.12.17.post29.zip
8b929ad9cf3001ad72579ee2a938a1c4f7e179cb5173860f37670769092d8567
gnn-life-qualification-post29.json
Manuscript sources and generated tables
ce15fa2aab80064c79a03dda9c90c1d3221a9169de7e8dd37b0de97d2c01a1c4
gnn-life-manuscript.tex
223b90586499b835492d3e2566b0c517efe4bdbd31942e7b86765ca11db0d3bb
make_assets.py
255f5dc1a2640293bfd55ae3a9c7264eee8be691e9103ad0c575d573915ca4b4
make_atlas_figures.py
a9d78cb50abf1a22fe62a8c9ce6167083f87e310f8dbe545662f352e5c71948b
make_build_receipt.py
41fe866ec3a01cbfb220fc6a85779d9b246fb7b47fc886c160eab698f5aebaa2
make_extra_assets.py
47eb65a77b79838ade2c9f329c3b12b4f212b71efe9cbdbfe5aa6e7d5312bec6
make_front_figures.py
e170e1a8f82aae7b75ba65073545fa2d91ecb7ac9e0682bb489396ffca7f8c06
make_gnn_matrix_figures.py
f8553869fe2ddcba5d7aeea919c7a0a7b1290d9377c3103a8d0feaad6e09e9bd
make_post29_figures.py
70178613f1f45c9aecae27b15b409802db8d7fa4d8be7c3e19e68f3c07c7a200
references.bib
ef7d02c4bf9d47d4ca4cc0c9d4cef57bc4e232cd9421345733635f4f7db333e2
refresh_appendix_hashes.py
9f9f814c0a9bcefe0d462a401823456cfdb6eb4046f65bc716cb330e3612b4d3
tab_cooperation.tex
68e9a6f83ac773c5d37dd67607f35808197a88650d6db613c0dbceea06cc6494
tab_hier_supp.tex
ad7d432090a25ad1696fd58ef0b7f993e5090413a03de1cc5ea6d82441d2a212
tab_hyperlinks.tex
a9c393094cb06113ed8c9a4d24df16b71550ad1b802ada1f35affaf6095ffe2e
tab_native_roster.tex
ea32b612b0db1f08bb3e402d260fc77d58ef036e3dc3526b14990205cbbd9f39
tab_new_studies.tex
e302385c7cfc21306fc0c8259e7144ae9741dbf6f0996ea24f1fc16e0b86bbac
41

## Page 42

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
tab_notation.tex
e999fdb2c675450c3deaa28961cbc31442aec81cee3868727ca6bada68dfa345
tab_open.tex
f51e50ab3937e9c7e4259dc4260d95a899bad0d0806846de42b352b2cf3cce96
tab_post26_full.tex
5160cb5662529e5ad194efc69a91b4d9c6bc0fd1189f8616103c8ca010544915
tab_post26_roles.tex
9572d656c6cec44d3d0aa3d10940e81446e4cb8107126ff9cadfc49962a5832c
tab_releases.tex
cd07dfdc92282d98133d73952942fa65a43202ec86d48aad73ca33cdb69a94cb
tab_sources.tex
6cda9db33518506dbc31a5a25edf51294b37a1a07a0b1f0a5765b417a7327a0b
tab_statespace.tex
23d10d9a2d23abb6d2dcece1813be34151e6bc8809117e3f4f178cec3c571478
tab_studies.tex
Manuscript figures
d30c59c422f2071d516b34ed9b49d9e3d0f4dfb4a1c0b8b6292614f87403798f
figures/cover.pdf
3372c97673787b20b8c8e6dc2051cdf0550f960bc3edf2a08253f7b488a1f02b
figures/cover.png
f662dee13773f40444a24d340d368403fb8064b141da42f941cd2e959894de70
figures/fig_cooperation.pdf
5f0ee561a512d73c0a0b90836aef2e0ced72cf733214c28a16defb673224ecab
figures/fig_cooperation.png
ecdfbc43d6ff6658429f66934c50154fc17e81bb7103f8953739d94960ff94c7
figures/fig_ehr_overview.pdf
bd975bc8fac351428d49ac7bc247fbf9ff30681e638041105b860bdb6411112a
figures/fig_exchange.pdf
0bee4abe59dfc4441300d9307bc9385614ee72fdf61c689e388eeb68299f996a
figures/fig_fhir.pdf
8456568168970241c871c702c06b7812b4570d883868a4c9d544274df9021124
figures/fig_field_replay.pdf
b7d193fafdc19ffe69c9f40a8d1b07064af0a88ba408358fe96024fdc3734e17
figures/fig_field_replay.png
d946942a5318b4bd0743c37757e93d2ce10d7003ed68d710552d2c9b34c8003e
figures/fig_gnn_matrix_atlas.pdf
2a1afd3accb53f80a8c22781a481f2b7c7d5779a4090a913573a77b6486fc74e
figures/fig_gnn_matrix_atlas.png
1a8e4813276b4d950eccf43f157abda00f770354b6a13f0de0b8e07072ba91a7
figures/fig_gnn_record_corpus.pdf
519d462317a6d13bd0eb14592052181c62c0c78e299ee5993ab329843d556f51
figures/fig_gnn_record_corpus.png
595e102e302104b2b547bb54d7df7533a89692c32fa50af2743198fa67d0cbff
figures/fig_gnn_statespace.pdf
f2f7242f847f182524a716f1028576e7b19e445ee75dbd89e599592e3c54f4b2
figures/fig_gnn_statespace.png
6f03330ae7d216c958a93d83da098f3160e774fc77f71070a72e0a23b236558d
figures/fig_graphical_abstract.pdf
1ef4a37636f4827767f3fa54ea57c0d8df5cc3fe0059aa1934f8863c941dcd76
figures/fig_graphical_abstract.png
933e4754380a05c90a3c28ddd4982dc37c46cbb3e62acb2829ef3074946991a6
figures/fig_growth.pdf
bfcaf9055b9b95825651e0ac1fe15619d2f6ac95dec8cbd0cf260155eb0fdbc0
figures/fig_hierarchy.pdf
92f7f4caa00fa88e1274633f3815b110aed2cd9cea45c4b860cabb146a13ab04
figures/fig_layer29.pdf
bc44a8409d8fcf6d1e573d8c595f1b947f6397d906e41186d5a65d83ebafbd28
42

## Page 43

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
figures/fig_layer29.png
a5797c8eceb0059ba2ac04fcb4c3fc7ea2d68b138a20041f6a248c0371f73efc
figures/fig_local_temporal.pdf
8c41f0eed3d414437342ff3f23dc9bb26eb961ae2d3dbccb566a4c6b0ace720b
figures/fig_local_temporal.png
6238ce08a243fce283bd64696d4878da14e7e46cfca79472b4aa0cd0ca60e996
figures/fig_native_models.pdf
6a8ee81f494c60359520c46acb97e56c0f8708ea93b3e24b877c3407ba4fbb39
figures/fig_pit.pdf
12440e13b0d7f89cac990f40620a392949c12b22104d57a17179ae59ca871db6
figures/fig_post26.pdf
64a27ee09f4d5dae854623ae3f9e65617117e6d019bab270522edf53bd794632
figures/fig_registry.pdf
f1b6cee2aaa1b6a8a3f52b5060ff178ba65544b39205c0a13fbabff3c1155856
figures/fig_replay_growth.pdf
e19fa3fdc907158f281560b27146c5d4826cb5a8f85bbfc3eca5bb5b058a1c03
figures/fig_standards.pdf
1890ad59a307d666498bb71001b9739fd743fabfe9d98cc4c22e5860ce219723
figures/fig_study_design.pdf
References
[1] Active Inference Institute. Generalized notation notation (GNN), 2026. URL https://github.
com/ActiveInferenceInstitute/Generalized_Notation_Notation.
[2] Alex Bennett, Hannes Ulrich, Joshua Wiedekopf, Piotr Szul, John Grimes, and Alistair Johnson.
MIMIC-IV clinical database demo on FHIR. PhysioNet, 2025. URL https://physionet.org/
content/mimic-iv-fhir-demo/2.1.0/. Version 2.1.0.
[3] Alex M. Bennett, Hannes Ulrich, Pieter van Damme, Joshua Wiedekopf, and Alistair E. W.
Johnson. MIMIC-IV on FHIR: converting a decade of in-patient data into an exchangeable,
interoperable format. Journal of the American Medical Informatics Association, 30(4):718–725,
2023. doi:10.1093/jamia/ocad002.
[4] Jeff Bezanson, Alan Edelman, Stefan Karpinski, and Viral B. Shah. Julia: a fresh approach to
numerical computing. SIAM Review, 59(1):65–98, 2017. doi:10.1137/141000671.
[5] Persi Diaconis and Donald Ylvisaker. Conjugate priors for exponential families. The Annals of
Statistics, 7(2):269–281, 1979. doi:10.1214/aos/1176344611.
[6] Bradley Efron and Robert J. Tibshirani. An Introduction to the Bootstrap. Chapman & Hall,
1993.
[7] Andre Esteva, Alexandre Robicquet, Bharath Ramsundar, Volodymyr Kuleshov, Mark DePristo,
Katherine Chou, Claire Cui, Greg Corrado, Sebastian Thrun, and Jeff Dean. A guide to deep
learning in healthcare. Nature Medicine, 25:24–29, 2019. doi:10.1038/s41591-018-0316-z.
[8] William T. Friedewald, Robert I. Levy, and Donald S. Fredrickson. Estimation of the con-
centration of low-density lipoprotein cholesterol in plasma, without use of the preparative
ultracentrifuge. Clinical Chemistry, 18(6):499–502, 1972. doi:10.1093/clinchem/18.6.499.
[9] Daniel Ari Friedman. What a reproducible experiment can establish about independent evidence,
2026. Preprint, Active Inference Institute.
43

## Page 44

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
[10] Karl Friston. The free-energy principle: a unified brain theory? Nature Reviews Neuroscience,
11:127–138, 2010. doi:10.1038/nrn2787.
[11] Andrew Gelman, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B.
Rubin. Bayesian Data Analysis. CRC Press, 3 edition, 2013.
[12] Gene Ontology Consortium. OBO Graphs json specification, 2026. URL https://github.
com/geneontology/obographs.
[13] Global Alliance for Genomics and Health.
Phenopackets v2 schema, 2023.
URL https:
//phenopacket-schema.readthedocs.io/en/latest/.
[14] HL7 International. Fast healthcare interoperability resources (FHIR) release 4, 2019. URL
https://hl7.org/fhir/R4/. Standard specification.
[15] HL7 International. FHIR profiling and validation, 2023. URL https://hl7.org/fhir/R5/
profiling.html.
[16] HL7 International. Fast healthcare interoperability resources (FHIR) release 5, 2023. URL
https://hl7.org/fhir/R5/. Standard specification.
[17] HL7 International. FHIR validator 7.0.10, 2026. URL https://github.com/hapifhir/org.
hl7.fhir.core.
[18] Alistair Johnson, Lucas Bulgarelli, Tom Pollard, Steven Horng, Leo A. Celi, and Roger Mark.
MIMIC-IV. PhysioNet, 2023. Version 2.2.
[19] Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. KDIGO 2012
clinical practice guideline for the evaluation and management of chronic kidney disease. Kidney
International Supplements, 3(1):1–150, 2013. doi:10.1038/kisup.2012.73.
[20] Daphne Koller and Nir Friedman. Probabilistic Graphical Models: Principles and Techniques.
MIT Press, 2009.
[21] Kurt Kroenke, Robert L. Spitzer, and Janet B. W. Williams. The PHQ-9: validity of a
brief depression severity measure. Journal of General Internal Medicine, 16(9):606–613, 2001.
doi:10.1046/j.1525-1497.2001.016009606.x.
[22] Frank R. Kschischang, Brendan J. Frey, and Hans-Andrea Loeliger. Factor graphs and the
sum-product algorithm. IEEE Transactions on Information Theory, 47(2):498–519, 2001.
doi:10.1109/18.910572.
[23] Thomas Lumley. Analysis of complex survey samples. Journal of Statistical Software, 9(8):
1–19, 2004. doi:10.18637/jss.v009.i08.
[24] Seth S. Martin, Michael J. Blaha, Mohamed B. Elshazly, et al. Comparison of a novel method
vs the Friedewald equation for estimating low-density lipoprotein cholesterol levels from the
standard lipid profile. JAMA, 310(19):2061–2068, 2013. doi:10.1001/jama.2013.280532.
[25] James E. Mosimann. On the compound multinomial distribution, the multivariate β-distribution,
and correlations among proportions. Biometrika, 49(1–2):65–82, 1962. doi:10.1093/biomet/
49.1-2.65.
44

## Page 45

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
[26] Marcus R. Munafò, Brian A. Nosek, Dorothy V. M. Bishop, Katherine S. Button, Christopher D.
Chambers, Nathalie Percie du Sert, Uri Simonsohn, Eric-Jan Wagenmakers, Jennifer J. Ware,
and John P. A. Ioannidis. A manifesto for reproducible science. Nature Human Behaviour, 1:
0021, 2017. doi:10.1038/s41562-016-0021.
[27] National Center for Health Statistics. NHANES alcohol use (ALQ) data documentation,
codebook, and frequencies: 2017–march 2020 and august 2021–august 2023. Centers for Disease
Control and Prevention, 2025.
URL https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/
2021/DataFiles/ALQ_L.htm.
[28] National Center for Health Statistics. NHANES body measures (BMX) data documentation,
codebook, and frequencies: 2017–march 2020 and august 2021–august 2023. Centers for Disease
Control and Prevention, 2025.
URL https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/
2021/DataFiles/BMX_L.htm.
[29] National Center for Health Statistics. NHANES oscillometric blood pressure (BPXO) data
documentation, codebook, and frequencies: 2017–march 2020 and august 2021–august 2023.
Centers for Disease Control and Prevention, 2025. URL https://wwwn.cdc.gov/Nchs/Data/
Nhanes/Public/2021/DataFiles/BPXO_L.htm.
[30] National Center for Health Statistics. NHANES mental health – depression screener (DPQ)
data documentation, codebook, and frequencies: 2017–march 2020 and august 2021–august
2023. Centers for Disease Control and Prevention, 2025. URL https://wwwn.cdc.gov/Nchs/
Data/Nhanes/Public/2021/DataFiles/DPQ_L.htm.
[31] National Center for Health Statistics. NHANES kidney conditions – urology (KIQ_U) data
documentation, codebook, and frequencies: 2017–march 2020 and august 2021–august 2023.
Centers for Disease Control and Prevention, 2025. URL https://wwwn.cdc.gov/Nchs/Data/
Nhanes/Public/2021/DataFiles/KIQ_U_L.htm.
[32] National Center for Health Statistics. NHANES total cholesterol (TCHOL), HDL cholesterol
(HDL), and triglycerides (TRIGLY) data documentation, codebook, and frequencies: 2017–
march 2020 and august 2021–august 2023. Centers for Disease Control and Prevention, 2025.
URL https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/TRIGLY_L.htm.
[33] National Center for Health Statistics. NHANES sleep disorders (SLQ) data documentation,
codebook, and frequencies: 2017–march 2020 and august 2021–august 2023. Centers for Disease
Control and Prevention, 2025.
URL https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/
2021/DataFiles/SLQ_L.htm.
[34] National Center for Health Statistics. National health and nutrition examination survey, 2026.
URL https://wwwn.cdc.gov/nchs/nhanes/.
[35] National Center for Health Statistics. NHANES albumin and creatinine – urine (ALB_CR)
data documentation, codebook, and frequencies: August 2021–august 2023. Centers for Disease
Control and Prevention, 2026.
URL https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/
2021/DataFiles/ALB_CR_L.htm.
[36] National Center for Health Statistics. NHANES survey methods and analytic guidelines, 2026.
URL https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx.
45

## Page 46

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
[37] Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The
preregistration revolution. Proceedings of the National Academy of Sciences, 115(11):2600–2606,
2018. doi:10.1073/pnas.1708274114.
[38] OBO Foundry. Drosophila phenotype ontology (DPO), 2026. URL https://obofoundry.org/
ontology/dpo.html.
[39] OBO Foundry. Hymenoptera anatomy ontology (HAO), 2026. URL https://obofoundry.
org/ontology/hao.html.
[40] OBO Foundry. Phenotypic quality ontology (PATO), 2026. URL https://obofoundry.org/
ontology/pato.html.
[41] OBO Foundry. upheno: Unified phenotype ontology, 2026. URL https://obofoundry.org/
ontology/upheno.html.
[42] OHDSI.
OMOP common data model v5.4, 2022.
URL https://ohdsi.github.io/
CommonDataModel/cdm54.html.
[43] openEHR International. openEHR reference model 1.1.0, 2020. URL https://specifications.
openehr.org/releases/RM/Release-1.1.0/ehr.html.
[44] Judea Pearl. Probabilistic Reasoning in Intelligent Systems: Networks of Plausible Inference.
Morgan Kaufmann, 1988.
[45] Roger D. Peng. Reproducible research in computational science. Science, 334(6060):1226–1227,
2011. doi:10.1126/science.1213847.
[46] Alvin Rajkomar, Eyal Oren, Kai Chen, Andrew M. Dai, Nissan Hajaj, Michaela Hardt, Peter J.
Liu, Xiaobing Liu, Jake Marcus, Mimi Sun, et al. Scalable and accurate deep learning with
electronic health records. npj Digital Medicine, 1:18, 2018. doi:10.1038/s41746-018-0029-1.
[47] ReactiveBayes. RxInfer.jl 6.1.0, 2026. URL https://github.com/ReactiveBayes/RxInfer.
jl.
[48] Regenstrief Institute. Logical observation identifiers names and codes (LOINC), 2026. URL
https://loinc.org.
[49] Regenstrief Institute. Unified code for units of measure (UCUM), 2026. URL https://ucum.
org.
[50] Peter N. Robinson, Sebastian Köhler, Sebastian Bauer, Dominik Seelow, Denise Horn, and
Stefan Mundlos. The human phenotype ontology: a tool for annotating and analyzing human
hereditary disease. American Journal of Human Genetics, 87(5):564–572, 2010. doi:10.1016/
j.ajhg.2010.09.009.
[51] Till Roenneberg, Anna Wirz-Justice, and Martha Merrow. Life between clocks: daily temporal
patterns of human chronotypes.
Journal of Biological Rhythms, 18(1):80–90, 2003.
doi:
10.1177/0748730402239679.
[52] Maureen Sampson, Amy Ling, Qian Sun, et al. A new equation for calculation of low-density
lipoprotein cholesterol in patients with normolipidemia and/or hypertriglyceridemia. JAMA
Cardiology, 5(5):540–548, 2020. doi:10.1001/jamacardio.2020.0013.
46

## Page 47

GNN Life: Generalized Notation Notation for records and phenotypes
Release 2026.12.17.post29
[53] Barry Smith, Michael Ashburner, Cornelius Rosse, Jonathan Bard, William Bug, Werner
Ceusters, Louis J. Goldberg, Karen Eilbeck, Amelia Ireland, Christopher J. Mungall, et al.
The OBO foundry: coordinated evolution of ontologies to support biomedical data integration.
Nature Biotechnology, 25:1251–1255, 2007. doi:10.1038/nbt1346.
[54] SNOMED International. SNOMED CT, 2026. URL https://www.snomed.org/.
[55] Eric J. Topol. High-performance medicine: the convergence of human and artificial intelligence.
Nature Medicine, 25:44–56, 2019. doi:10.1038/s41591-018-0300-7.
[56] W3C OWL Working Group. OWL 2 web ontology language document overview, 2012. URL
https://www.w3.org/TR/owl2-overview/.
[57] Paul K. Whelton, Robert M. Carey, Wilbert S. Aronow, et al. 2017 ACC/AHA/AAPA/ABC/
ACPM/AGS/APhA/ASH/ASPC/NMA/PCNA guideline for the prevention, detection, evalua-
tion, and management of high blood pressure in adults. Hypertension, 71(6):e13–e115, 2018.
doi:10.1161/HYP.0000000000000065.
[58] Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, Myles
Axton, Arie Baak, Niklas Blomberg, Jan-Willem Boiten, Luiz Bonino da Silva Santos, Philip E.
Bourne, et al. The FAIR guiding principles for scientific data management and stewardship.
Scientific Data, 3:160018, 2016. doi:10.1038/sdata.2016.18.
47


---
*Extraction method: pymupdf*
