# Full Text: CogSecSkills: Multiharness Agentic Skills for Cognitive Security

> Extracted from `CogSecSkills-v1.10.0.pdf`

---

## Page 1

CogSecSkills: Multiharness Cognitive Security
Skill Library
A reproducible skills-system manuscript for defensive analytic tradecraft
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.21513316
2026-12-26

## Page 2

Contents
1
Abstract
3
2
Library Purpose, Scope, and Reader Map
4
2.1
Why Harness-Neutral Defensive Skills
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.2
Related Work and Positioning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.3
Project-Native Contributions
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
2.4
How to Read the Main Text and Supplements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3
Source Boundary and the Harness-Neutral Skill Contract
6
3.1
Repository-Local Evidence Boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.2
Plan/Build/Teach Source Surfaces
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.3
Harness-Neutral Skill Specification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.4
Harness Profile Classes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.5
Formal Conformance Contract
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
3.6
Figure Guide and 156-Skill Taxonomy Snapshot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
4
Source-Owned Skill Authoring and Manuscript Generation
10
4.1
Registry-to-Definition-to-Skill Construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
4.2
Registry-to-Adapter Authoring Pipeline
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
4.3
Generated Supplement and Figure Pipeline
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
4.4
Figure Question and Claim Contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
4.5
Local Verification Gates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
5
Evidence Surfaces, Generated Views, and Claim Discipline
14
5.1
Claim-Support Surfaces
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
5.2
Generated Figure Evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
5.3
Generated Catalogue and Matrix Supplements
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
5.4
Self-Contained Skill Entry Points and Composite Verification . . . . . . . . . . . . . . . . . . . . . . . . . .
15
5.5
Per-Skill Quality Audit and Anti-Boilerplate Checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
5.6
Evidence Ladder and Scenario Readiness Gate
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
5.7
Live Quality and Coverage Dashboard . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
5.8
Comparative Scholarship Map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
5.9
Claim Support Rules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
6
Reproducibility, Local Verification, and Render Gates
20
6.1
Project-Local Asset and Validation Commands . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6.2
Pinned Template Render and Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6.3
Traceability and Render Contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
7
Evidence Boundaries, Defensive Governance, and Next Steps
22
7.1
Local Conformance Is Not Field Validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
7.2
Defensive Governance Review Rules
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
7.3
Evidence and Quality Next Steps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
7.4
Publication Claim Boundary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
8
Ethics, Dual-Use, and Responsible Use
24
8.1
Dual-Use Stance and Defensive Framing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
8.2
Defensive by Contract and Review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
8.3
Human-Subjects and Institutional Scope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
8.4
Responsibilities of Adopters and Operators
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
8.5
What This Section Does Not Claim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
9
Static Source-Record Verification
25
10 Ergonomics, Discovery, and Installation
26
10.1 Discovery by Search and Routing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
10.2 The Self-Contained SKILL.md Entry Point . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
10.3 The Related-Skill Handoff Graph . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
10.4 Composite Verification with check . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28

## Page 3

10.5 Native Install with Dry Run and Preflight . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
10.6 Provenance and Claim Boundaries
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
11 Operational Playbooks
30
11.1 Playbook Records and Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
11.2 Discovery and Inspection
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
11.3 Handoff Semantics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
11.4 Provenance and Boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
12 Handoffs and Operational Briefs
32
12.1 Handoff edges . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
12.2 Composing a brief
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
12.3 Dashboard and reproducibility
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
13 Skill Readiness Scorecard
33
13.1 Ten explicit checks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
13.2 Current snapshot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
13.3 Reproduction and boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
14 Supplemental Claim-Provenance Source Map
35
14.1 Expansion Checklist . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
15 Supplemental Local Release and Render Manifest
37
15.1 Software And Source Identity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
15.2 Environment And Locking . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
15.3 Generated Figure Inventory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
15.4 Verification Gates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
16 Supplemental 156-Skill Catalogue
39
16.1 Structured Analytic Techniques (sat)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
16.2 Cognitive Security (cognitive_security) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
16.3 Critical Review & Assurance (critical_review) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
64
16.4 OSINT & Source Integrity (osint_integrity) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
72
16.5 Counterintelligence & Deception Detection (counterintelligence)
. . . . . . . . . . . . . . . . . . . . . .
79
16.6 Information Environment & Influence Analysis (information_environment)
. . . . . . . . . . . . . . . . .
84
16.7 Research & Synthesis Methods (research_methods) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
89
17 Supplemental Skill Metadata and Figure Matrix
94
17.1 Group Counts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
17.2 Tool Verb Usage By Group
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
17.3 AGEINT Crosswalk
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
17.4 Harness Coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
17.5 Quality Capsule Coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
17.6 Generated Figure Inventory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
18 Symbols and Skill-System Glossary
95
18.1 AGEINT
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.2 Harness
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.3 Skill Specification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.4 Tool Verb . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.5 Plan/Build/Teach
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.6 Defensive Boundary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.7 Misuse Redirect . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.8 Negative Control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.9 Scenario Fixture
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.10Worked Example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
18.11Reference Density . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
95
19 References
96
2

## Page 4

1
Abstract
CogSecSkills is a defensive, harness-neutral agent-interface library that turns the human doctrine of cognitive secu-
rity and analytic tradecraft into dependable, inspectable, agent-usable skills, distributed as an open repository from
github.com/docxology/CogSecSkills; the motivation is an information environment in which mis-, dis-, and malinformation
are analytically distinct but operationally entangled, false content can diffuse rapidly at platform scale, and credible source
evaluation increasingly demands explicit expert practice rather than page-bound reading alone, so that agents asked to
weigh competing hypotheses, trace provenance, or critically review a claim need a repeatable procedure and a stable
tool-use contract rather than improvisation. The live generated catalogue reports one hundred implemented skills across
seven taxonomy groups — Structured Analytic Techniques, Cognitive Security, Critical Review and Assurance, OSINT
and Source Integrity, Counterintelligence and Deception Detection, Information Environment and Influence Analysis, and
Research and Synthesis Methods — and the library is organized as a Plan, Build, and Teach system in which a registry
declares the catalogue, a definitions layer owns the substance and quality controls of each skill, a skills tree exposes
the harness-facing build, and a vendored educational upstream named AGEINT explains why each technique exists and
how to use it responsibly. The central design choice is to make the reusable skill contract smaller than any one agent
interface yet stricter than a prompt collection: each skill is owned by a single canonical definition that declares triggers,
inputs, outputs, per-skill reference metadata, group-aware quality controls, and a closed vocabulary of neutral tool verbs
before any harness-specific adapter is considered, and that definition is rendered deterministically into a harness-neutral
specification, a human-readable skill description, an executable workflow, and one adapter per configured harness whose
default members are Claude, Codex, and Hermes, so that portability becomes a property the test suite proves rather than a
hope, and installation is concrete rather than interpretive — clone the public repository, install or run the Python package,
run validation, point the agent harness at a chosen skill, execute its workflow, and bind runtime tools through the named
harness adapter, regenerating adapters from a configuration file for any non-default harness. The quality discipline is the
core of the contribution: an automated audit checks that every skill’s defensive boundaries, misuse redirects, evidence
requirements, confidence rubrics, privacy and legal constraints, uncertainty handling, failure modes, and negative controls
are not merely present but specific to that skill and not reused across the corpus, while an evidence ladder adds curated
safe-use and unsafe-redirect scenarios with expected defensive response-shape contracts, authored, unscored expected
answers, and one source-owned worked example per skill, and a generated quality dashboard, supplemental catalogue,
metadata matrix, data exports, and a family of deterministic figures — taxonomy counts, the hundred-skill atlas, tool-verb
coverage, AGEINT topic crosswalks, the Plan-Build-Teach flow, reference density, harness coverage, and a cover-page
installation route — are all produced directly from the live registry and skill specifications so that every visual stays
synchronized with the source tree. The evidence boundary is deliberately and explicitly repository-local and reproducible
within the checked-out project state, following reproducible-computing, open-data stewardship, and software-citation
norms for explicit workflows, version specificity, and citable artifacts; every claim is backed by source files, canonical
definitions, generated supplements and figures, the generated dashboard, and project-local verification commands together
with a focused test suite and a manuscript renderer, and the work positions CogSecSkills as a validated interface between
reasoning, tool use, and defensive output discipline rather than as a claim that any particular model runtime behaves
correctly in the field, so its figures, supplements, scenarios, worked examples, and dashboard should be read as synchronized
views of the current library state and never as independent measurements of operational performance.
3

## Page 5

2
Library Purpose, Scope, and Reader Map
2.1
Why Harness-Neutral Defensive Skills
Agentic analysis needs reusable tradecraft, but reuse breaks down when procedures are written only for one interface or
one model runtime. A useful cognitive-security skill should say what evidence it needs, which neutral capabilities it may
use, what it produces, and when it should be invoked. It should not depend on a single harness syntax, and it should not
smuggle offensive persuasion or influence playbooks into a defensive analytic library.
CogSecSkills addresses that problem as a source-owned skills system. The project separates the catalogue, the canonical
definition layer, the rendered implementation tree, the educational upstream, and the runner code so each repository-
local claim about the library has a concrete surface to inspect. The same skill can be rendered into the default Claude,
Codex, and Hermes adapter language, or into an additional configured harness, because durable skill substance lives in
definitions/<group>/<slug>.yaml and the rendered skill.yaml specification is a checked harness-neutral interface
rather than a model-specific prompt.
The manuscript is framed as a harness-neutral agent-interface contribution situated across four literatures. Intelligence-
analysis research explains why structured procedures matter under ambiguity and bias; information-disorder research
explains why defensive work must distinguish agents, messages, interpreters, and distribution dynamics; research-software
standards explain why metadata, versioning, and regeneration are epistemic controls rather than build conveniences; and
LLM tool-use work explains why an interface between reasoning, actions, and external tools needs explicit boundaries
[Heuer, 1999, Wardle and Derakhshan, 2017, Wilkinson et al., 2016, Smith et al., 2016, Yao et al., 2022, Schick et al., 2023].
That separation matters for defensive cognitive-security work because the reader needs to audit both intent and execution.
A skill named for claim provenance, narrative inversion, or deception detection is not suﬀicient by itself; the library must
also show the triggers that route to the skill, the inputs it expects, the output it promises, the tool verbs it may use, the
harness adapters that bind those verbs, and the AGEINT teaching topic that explains why the skill exists [Friedman, 2026].
CogSecSkills makes those surfaces explicit and then regenerates the manuscript views from them.
The tradecraft vocabulary is anchored in structured analytic techniques and adjacent defensive source-evaluation methods,
but the manuscript uses those sources as context rather than as evidence that this library improves decisions in practice.
Analysis of Competing Hypotheses and the broader structured-analytic-techniques family are treated as canonical analytic-
tradecraft references [Heuer, 1999, Pherson and Heuer, 2019]. Named method families that appear in the library catalogue,
including Nominal Group Technique, premortem analysis, prebunking or inoculation, lateral reading, and Admiralty/NATO
reliability grading, are cited at the manuscript level to prevent generated skill metadata from standing in for scholarly
attribution [Delbecq and Van de Ven, 1971, Klein, 2007, Roozenbeek et al., 2022, Wineburg and McGrew, 2019, Ministry
of Defence, 2023]. The wider problem setting also includes misinformation correction, platform-scale diffusion, social bots,
computational propaganda, and synthetic-media provenance, which motivate the library’s defensive skill classes without
validating their operational effectiveness [Lewandowsky et al., 2012, Vosoughi et al., 2018, Ferrara et al., 2016, Woolley and
Howard, 2017, Bradshaw and Howard, 2019, Mirsky and Lee, 2021].
The manuscript is therefore written for two audiences at once. A library maintainer should be able to trace every table,
figure, and count back to source files and gates. A reader who only opens the PDF should still be able to see the shape of
the system: which groups dominate, where the optional tool verbs appear, whether the adapters cover Codex and Hermes
as well as Claude, and how the educational AGEINT layer connects to implemented skill folders.
2.2
Related Work and Positioning
CogSecSkills sits between four bodies of work and duplicates none of them. The intent of this subsection is positioning, not
a claim that the library improves on any cited source in practice.
The first body is structured analytic tradecraft. Analysis of Competing Hypotheses, estimative-probability language, and
the wider structured-techniques family describe how a disciplined analyst should reason under ambiguity and bias [Heuer,
1999, Pherson and Heuer, 2019, Kent, 1964], and doctrine such as the UK reliability-grading scale standardizes how sources
and claims are graded [Ministry of Defence, 2023]. That literature specifies method; it does not ship a harness-neutral,
machine-checkable interface that an agent runtime can route to. CogSecSkills renders those methods into conformance-
checked skill specifications and leaves the underlying tradecraft to its canonical sources.
The second body is information-disorder and defensive-intervention research, which explains why cognitive-security work
must separate agents, messages, and distribution dynamics, and why correction, inoculation, and lateral reading are de-
fensive levers [Wardle and Derakhshan, 2017, Lewandowsky et al., 2012, Roozenbeek et al., 2022, Wineburg and McGrew,
2019], against a threat surface of viral diffusion, social bots, computational propaganda, and synthetic media [Vosoughi
et al., 2018, Ferrara et al., 2016, Woolley and Howard, 2017, Bradshaw and Howard, 2019, Mirsky and Lee, 2021, Lazer et al.,
4

## Page 6

2018]. CogSecSkills operationalizes the defensive recognition and mitigation side of that research as skills, and explicitly
refuses the offensive-influence inverse (see sec. 8).
The third body is LLM tool-use and agent systems, where reasoning is interleaved with external actions through a tool
interface [Yao et al., 2022, Schick et al., 2023]. That work motivates the need for an explicit boundary between reasoning,
tool verbs, and output discipline, but it does not supply a defensive analytic skill catalogue. CogSecSkills contributes the
catalogue and the closed tool-verb contract that binds it to multiple harnesses.
The fourth body is research-software and reproducibility practice, which treats metadata, versioning, and regenerability
as epistemic controls [Sandve et al., 2013, Wilkinson et al., 2016, Smith et al., 2016, Coalition for Content Provenance
and Authenticity, 2026]. CogSecSkills adopts that stance directly: every prose claim resolves to a source surface and a
regeneration command, and the educational upstream is cited as such [Friedman, 2026]. The novel surface is the combination
— a defensive cognitive-security skill set that is simultaneously harness-neutral, source-owned, and drift-gated.
2.3
Project-Native Contributions
This manuscript contributes four project-native artifacts:
1. A description of the Plan/Build/Teach architecture that keeps registry/, skills/, and docs/ageint/ coherent.
2. A harness-neutral skill contract based on a closed set of tool verbs: read, search, write, exec, reason, web, delegate,
and ask.
3. A repository-local authoring and verification workflow that validates the registry, adapters, quality linting, and tests
before claims are promoted into prose.
4. Generated manuscript supplements and figures that let a reader scan all 156 skills by group, functionality, use case,
AGEINT topic, tool verbs, references, source path, reference density, and harness coverage.
2.4
How to Read the Main Text and Supplements
The main sections explain the library boundary, methods, artifacts, and reproducibility contract. The supplemental sections
are generated from the live library and should be treated as synchronized source inputs, not hand-authored narrative. S1
0_skill_catalogue.md lists every skill with one-line functionality and use conditions; S11_skill_metadata_matrix.md
compresses the same library into matrices for group counts, verb usage, AGEINT crosswalks, harness coverage, and figure
inventory.
The figures are intentionally redundant with the supplements.
The supplements support lookup; the figures support
orientation. A reader can use the taxonomy count chart to see group concentration, the grid to scan the full 156-skill
surface, the heatmap to understand capability mix, the AGEINT crosswalk to follow teaching alignment, the Reference
Density view to inspect declared source backing, and the Harness Contract view to confirm that the configured adapters
are part of the same multiharness package.
5

## Page 7

3
Source Boundary and the Harness-Neutral Skill Contract
3.1
Repository-Local Evidence Boundary
CogSecSkills is a defensive skills library, not a live influence system, benchmark suite, or external claim engine.
Its
authoritative inputs are plain-text project files: the registry declares the catalogue, canonical definitions own skill substance
and quality controls, rendered skill directories expose harness-facing interfaces, AGEINT documents provide the teaching
context, and the Python package validates and reports on the library. The manuscript describes those local surfaces and
the gates that keep them synchronized.
3.2
Plan/Build/Teach Source Surfaces
The project uses three mutually reinforcing surfaces:
Surface
Role
Reader question
registry/skills.yaml and registry
/groups.yaml
Plan
What skills and groups are supposed to
exist?
definitions/<group>/<slug>.yaml
Build source
What does the skill do, when should it
be used, and what defensive quality
controls must it carry?
skills/<group>/<slug>/
Build output
What is actually rendered, and how
does each skill bind to harnesses?
docs/ageint/
Teach
Which AGEINT topic or educational
frame motivates the skill?
src/cogsecskills/
Verify and render
Which checks, reports, routes, and
manuscript assets are generated from
the source surfaces?
tests/
Regression contract
Which behaviors are guarded against
drift?
Figure 1: cogsecskills_plan_build_teach_flow.png: Source-to-render flow for the Plan, Build, and Teach surfaces. The
figure proves that generated manuscript assets sit behind source-owned inputs and local gates; it does not prove field
effectiveness.
6

## Page 8

3.3
Harness-Neutral Skill Specification
Each implemented skill declares a small, inspectable contract:
• identity fields: id, name, group, status, version, summary, and ageint_topic;
• routing fields: tags and triggers;
• capability fields: a closed set of tool verbs with purposes;
• interface fields: structured inputs and outputs;
• adapter fields: one harness adapter path per configured harness.
The default harness adapters translate the neutral verbs into Claude, Codex, and Hermes idioms while preserving the same
workflow. The same contract also applies to any additional harness configured in cogsecskills.yaml. This keeps the
library portable in the structural sense: a skill can be evaluated for conformance without executing any external service.
For Codex and Hermes use, this means the adapter text is not a separate source of truth. It is a harness-facing binding
layer that must list the same neutral verbs declared by the skill specification. If a skill declares read, reason, and write,
each configured harness adapter must show how those verbs are realized in that harness. This is the smallest contract that
makes the skill portable while still leaving each runtime free to express its own operational idiom.
This contract is deliberately narrower than a general agent framework. ReAct-style work shows why reasoning and action
are often interleaved, and Toolformer-style work shows why model interfaces to external tools matter [Yao et al., 2022,
Schick et al., 2023]. CogSecSkills does not attempt to train or evaluate a model to choose tools. It fixes a defensive,
inspectable vocabulary of tool verbs and requires every configured harness adapter to bind that vocabulary before the skill
is treated as conforming. The contribution is the validated interface layer: source-owned skill substance, closed neutral
capabilities, harness-specific bindings, and local drift checks.
3.4
Harness Profile Classes
The harness profile layer is descriptive, not executable. It records named external runtimes and framework families that
a reader might target after cloning the repository, but the validation contract remains controlled only by the configured
harness set. In this manuscript, default adapters means the committed claude, codex, and hermes adapters. Configured
structural adapters means any harness id placed in cogsecskills.yaml, regenerated into every skill folder, and checked
by validate.
Documented external profiles means optional metadata rows in registry/harness_profiles.yam
l; those rows do not certify live runtime behavior, connector safety, vendor support, or field outcomes. The profiles are
not one standard: Gemini CLI context files, Copilot instruction and agent surfaces, Cursor/Cline-style rule systems, SDK
frameworks, and MCP tool hosts each require product-specific review before use.
Profile id
Class
How to read it
gemini_cli
terminal agent
Candidate for a Gemini CLI-style local
harness using product-specific context
files after configuration and adapter
review.
github_copilot
IDE or cloud agent
Candidate for Copilot repository,
path-specific, agent, CLI, cloud-agent,
or review surfaces whose support varies
by product mode.
devin_local
local agent
Candidate for local-agent use with
permissions, sandboxing, skills, and
MCP controls.
devin_cascade
IDE agent
Candidate for Cascade/Devin Desktop
AGENTS.md and rules surfaces.
cursor
IDE agent
Candidate for Cursor rules or skill-style
context.
cline
IDE agent
Candidate for Cline- or Roo-style
rule/skill surfaces and configured tool
permissions.
aider
terminal agent
Candidate for read-only skill and
convention files in a terminal
pair-programming workflow.
continue
IDE or CLI agent
Candidate for Continue Agent, Chat,
or Edit rule contexts.
7

## Page 9

Profile id
Class
How to read it
jetbrains_ai
IDE agent
Candidate for JetBrains AI Assistant
instruction files.
openai_agents_sdk
programmatic runtime
Application-owned wrapper target with
tools, approvals, guardrails, and state.
langgraph
programmatic runtime
Graph-node and state-machine
integration target.
microsoft_agent_framework
programmatic runtime
Agent or workflow integration target
for .NET and Python applications.
autogen
programmatic runtime
AgentChat/Core integration target.
crewai
programmatic runtime
Crew, task, flow, and guardrail
integration target.
pydantic_ai
programmatic runtime
Typed agent and capability integration
target.
mcp_host
protocol host
Tool and context transport profile, not
a standalone model harness.
perplexity_research
research companion
Research-support profile unless
wrapped by a local tool-executing
application.
3.5
Formal Conformance Contract
Let the closed neutral verb vocabulary be
𝑉∶= {read, search, write, exec, reason, web, delegate, ask}.
(1)
Let the default harness set be
𝐻0 ∶= {claude, codex, hermes}.
(2)
Let the configured harness set be
𝐻cfg ∶= harnesses(cogsecskills.yaml)
with default 𝐻0.
(3)
For each implemented skill s in set S, the source specification can be read as
𝑠= (𝑖𝑑𝑠, 𝑛𝑎𝑚𝑒𝑠, 𝑔𝑟𝑜𝑢𝑝𝑠, 𝑠𝑡𝑎𝑡𝑢𝑠𝑠, 𝑣𝑒𝑟𝑠𝑖𝑜𝑛𝑠, 𝑠𝑢𝑚𝑚𝑎𝑟𝑦𝑠, 𝑡𝑜𝑝𝑖𝑐𝑠, 𝑡𝑎𝑔𝑠𝑠, 𝑡𝑟𝑖𝑔𝑔𝑒𝑟𝑠𝑠, 𝑉𝑠, 𝐼𝑠, 𝑂𝑠, 𝑟𝑒𝑓𝑠𝑠, 𝑄𝑠, 𝑤𝑓𝑠, 𝐴𝑠)
(4)
subject to
𝑉𝑠⊆𝑉,
dom(𝐴𝑠) = 𝐻cfg,
∀ℎ∈𝐻cfg ∶𝑉𝑠⊆𝐵𝑠,ℎ.
(5)
Here I_s and O_s are the declared input and output schemas, refs_s is the per-skill metadata reference set, Q_s is the
required quality-control bundle, wf_s is the workflow path, A_s maps each configured harness to exactly one adapter path,
and B_s,h is the set of neutral verbs bound in harness h adapter table. Conformance consists of schema validity, registry-
to-folder agreement, allowed-verb membership, required quality fields, workflow presence, adapter-path completeness for
every harness in H_cfg, and adapter binding coverage for every declared verb in V_s.
Field family
Source field(s)
Constraint
Identity
id, name, group, status, version
id must match group.slug;
implemented skills must exist on disk.
Routing
tags, triggers, ageint_topic
Used for navigation and AGEINT
crosswalks, not empirical routing
claims.
Capability
tools[*].verb
Every verb must be a member of V.
8

## Page 10

Field family
Source field(s)
Constraint
Interface
inputs, outputs
Names and descriptions must be
declared in skill.yaml.
Provenance metadata
refs
Declared skill references; not the same
as manuscript citation keys.
Quality controls
defensive_boundary,
misuse_redirect, evidence_requirem
ents, confidence_rubric, uncertain
ty_handling, privacy_legal_constra
ints, failure_modes, negative_cont
rols
Required by canonical definitions and
surfaced in rendered skill files.
Harness mapping
harness
Every harness in H_cfg must resolve to
an adapter file whose first-column
binding table covers V_s.
3.6
Figure Guide and 156-Skill Taxonomy Snapshot
The manuscript figures are organized from overview to contract detail. The current registry groups the 156 implemented
skills into seven taxonomy groups. Those groups are not claimed to be a complete or mutually exclusive theory of cognitive
security; they are a defensive coverage map spanning information disorder, source integrity, deception and counterintelli-
gence, structured analysis, research synthesis, and information-environment coordination [Wardle and Derakhshan, 2017,
Ministry of Defence, 2023, Lazer et al., 2018, Ferrara et al., 2016, Bradshaw and Howard, 2019]. The taxonomy count
chart answers “how much of the library is in each group?” The skill grid answers “can I see all 156 areas at once?” The
verb heatmap answers “which groups use which neutral capabilities?” The AGEINT crosswalk answers “which teaching
topics motivate which implementation groups?” The Reference Density figure answers “where is declared source backing
deepest?” The Harness Contract figure answers “does every group maintain adapter coverage for the configured harness
set?” The flow figure ties those views back to the source surfaces and gates. The count and grid figures below are generated
from the same ordered registry rows used by the supplemental catalogue, so the visual order and group membership remain
synchronized with the source tree.
9

## Page 11

Figure 2: cogsecskills_taxonomy_counts.png: Ranked group-count chart for the 156 implemented skills. The figure proves
the current registry distribution and declared reference depth by group; it does not measure group quality or operational
security value.
4
Source-Owned Skill Authoring and Manuscript Generation
4.1
Registry-to-Definition-to-Skill Construction
The manuscript is generated and maintained from the same project surfaces that the CLI validates. The registry is loaded
first so the catalogue order, group membership, status, and AGEINT topic remain the plan of record. Canonical definitions
under definitions/ own the skill substance; definitions --write renders those definitions into on-disk skill.yaml,
SKILL.md, workflow.md, and harness adapters. The manuscript asset generator then joins the registry and rendered typed
skill specifications by skill id and emits supplemental Markdown, compact JSON and CSV exports, body figures, and a
title-page cover image that explains installation into an agent harness. This source-first approach follows the reproducibility
principle that outputs should retain enough workflow, version, and source context to be regenerated and inspected [Sandve
et al., 2013, Wilkinson et al., 2016].
This source-first method prevents the manuscript from becoming a parallel catalogue.
If skill substance changes,
cogsecskills definitions --check proves the rendered skill tree still matches canonical YAML. If a skill name, trigger,
tool verb, input, output, reference count, harness adapter, or source path changes, cogsecskills manuscript-assets
--check detects drift in the generated manuscript inputs.
The rendered SKILL.md is treated as a self-contained entry point rather than a stub. It carries the source-authority boundary,
applicability, promised products, input and output tables, defensive boundary, misuse redirect, numbered procedure outline,
minimum quality gate, anti-criteria, key discipline, and harness links, while the full procedure detail remains in workflow.md.
Its closing Related skills section is derived deterministically, without a model or embedding lookup: the renderer collects
explicit skill-id references that resolve to implemented skills, shared non-generic tags, and shared trigger or name tokens, falls
back to other skills in the same taxonomy group when no textual signal exists, excludes the skill itself, ignores unresolved
ids, caps the list at four links, and breaks ties deterministically. Regenerating the tree therefore reproduces the same
entry point. These links are metadata-derived navigation aids; they do not assert conceptual similarity, dependency, or
authorization to apply a linked skill.
4.2
Registry-to-Adapter Authoring Pipeline
Skill implementation follows a conservative pipeline:
10

## Page 12

Figure 3: cogsecskills_skill_grid.png: Full-library atlas showing all 156 registry skills in source order with taxonomy colors,
boundaries, and source-order spans. The figure proves catalogue coverage and group ordering; it does not rank skills or
indicate effectiveness.
11

## Page 13

1. A row in registry/skills.yaml declares the intended skill area and group.
2. A canonical definition under definitions/<group>/<slug>.yaml declares the tool plan, triggers, inputs, outputs,
workflow steps, defensive boundary, evidence discipline, uncertainty rules, failure modes, and negative controls.
3. definitions --write renders a skill directory under skills/<group>/<slug>/ with skill.yaml, SKILL.md,
workflow.md, and one adapter per configured harness.
4. skill.yaml carries the generated neutral verbs, triggers, inputs, outputs, references, and AGEINT topic.
5. The validator checks that registry rows and implemented folders agree, that each adapter exists, and that tool verbs
stay within the closed vocabulary.
6. The doctor command applies quality linting for thin, generic, incomplete, or unsafe skill content, including missing
safe defensive negative controls and weak evidence or uncertainty labeling.
7. Tests exercise parsing, validation, definition drift, authoring, routing, reporting, configuration, and manuscript asset
generation.
The optional harness profile registry sits beside the skill registry but has a different function. registry/harness_profiles
.yaml records documented external profiles such as gemini_cli, github_copilot, devin_local, devin_cascade, cursor,
cline, aider, continue, jetbrains_ai, openai_agents_sdk, langgraph, microsoft_agent_framework, autogen,
crewai, pydantic_ai, mcp_host, and perplexity_research.
These are documented external profiles, not validation
targets. A profile becomes one of the configured structural adapters only when its id is added to cogsecskills.yaml, the
skill tree is regenerated, and the adapter files pass validation. The default adapters remain claude, codex, and hermes.
Profile classes are deliberately separated: instruction-file products, IDE rule systems, terminal pair-programming tools,
SDK frameworks, MCP hosts, and research companions require different integration reviews even when they share the
same neutral skill files.
4.3
Generated Supplement and Figure Pipeline
src/cogsecskills/artifacts/manuscript_assets/__init__.py is the producer for the generated manuscript layer. Its
outputs are intentionally committed as manuscript source inputs because they support review and PDF rendering, but they
remain generated. The command writes:
• docs/manuscript/S10_skill_catalogue.md, a grouped catalogue of all skills with functionality, “Use when” text,
verbs, inputs, outputs, AGEINT topic, reference count, and source path;
• docs/manuscript/S11_skill_metadata_matrix.md, a compact matrix view of group counts, verb usage, AGEINT
crosswalks, harness coverage, and figure inventory;
• output/data/skill_catalogue.json and output/data/skill_catalogue.csv, machine-readable exports of the
same rows;
• deterministic PNG figures under ../figures/, including manuscript body figures and the configured title-page in-
stallation cover.
The generator treats static PNGs as the right output form because the manuscript is rendered to PDF and static web
artifacts. Plot code uses explicit color maps for the seven real registry groups, direct labels where they reduce lookup, and
subtitles that state the data scope. The chart data are not manually curated: counts, reference totals, harness coverage,
AGEINT topics, verb matrices, and the install-cover skill counts are derived from the same SkillRow records used by the
generated catalogue.
4.4
Figure Question and Claim Contract
Each figure has a narrow analytical question. Taxonomy counts compare group size; the skill grid maps all 156 registry
entries to one compact atlas; the verb heatmap counts closed-set tool verbs by group; the AGEINT crosswalk connects groups
to teaching topics; the Plan/Build/Teach flow shows the source-to-render path; Reference Density compares declared source-
reference backing; Harness Contract checks adapter coverage across the configured harness set, whose default is Claude,
Codex, and Hermes; and the cover installation visual answers how a reader clones the public repository, validates it, and
binds skills into an agent harness. These figures are descriptive views of the library metadata and installation contract.
They do not measure field performance, adversary coverage, or user outcomes.
Reference Density is defined here as declared references per implemented skill within a taxonomy group. For group g in set
G,
𝑑𝑔∶= 𝑅𝑔
𝑁𝑔
,
(6)
where R_g is the total count of declared per-skill refs entries for implemented skills in g, and N_g is the number of
12

## Page 14

implemented skills in g. The metric is metadata density, not evidence quality, empirical validity, or a proxy for operational
effectiveness.
4.5
Local Verification Gates
The local gate sequence is designed to catch different failure classes: definitions --check catches canonical-definition
and rendered-skill drift, validate catches structural contract drift, report summarizes implementation status, doctor
catches weak, generic, or incomplete skill content, pytest catches regression bugs, manuscript-assets --check catches
generated-manuscript drift, and the sibling template renderer catches Markdown and PDF integration failures.
The stricter quality checks are deliberately local and textual. They require each canonical definition to include a defensive
boundary, misuse redirect, evidence discipline, confidence rubric, uncertainty handling, privacy/legal constraints, failure
modes, and negative controls.
For sensitive skills, a generic safety sentence is insuﬀicient: the negative controls must
include an unsafe request redirected away from abuse, a safe defensive request pattern, wording specific to the skill, and no
reused individual negative-control entry across the corpus. The same specificity pressure now applies to confidence rubrics,
evidence requirements, and privacy/legal constraints: exact reused entries and group-only boilerplate fail the definition and
doctor gates. Evidence requirements must distinguish evidence from inference, and uncertainty handling must preserve
unknowns and credible alternatives. These checks raise the floor for the 156 rendered skills without claiming that the text
has been field-validated.
The figure tests intentionally cover the inventory and palette contract as well as file existence. A missing generated PNG
is easy to detect, but a stale palette can be more subtle: if the registry adds or renames a group, the visual system must
be updated deliberately rather than silently falling back to an unrelated color.
13

## Page 15

5
Evidence Surfaces, Generated Views, and Claim Discipline
5.1
Claim-Support Surfaces
Surface
Role
registry/skills.yaml
Enumerates the 156 skill areas and their implementation
status.
registry/groups.yaml
Defines the seven taxonomy groups used by the catalogue
and figures.
definitions/**.yaml
Owns canonical skill substance, workflow steps, quality
controls, and negative controls.
skills/**/skill.yaml
Declares the harness-neutral contract for each implemented
skill.
skills/**/SKILL.md and workflow.md
Provide the human-facing skill description and neutral
procedure.
skills/**/harness/*.md
Bind the neutral verbs to every configured harness; the
default set is Claude, Codex, and Hermes.
scenarios/defensive_readiness.yaml
Curated safe-use, unsafe-redirect, expected-response, and
expected-answer fixtures used by the deterministic
scenario-readiness gate.
examples/skill-worked-examples.yaml
Source-owned deterministic worked examples, one per
implemented skill.
docs/skill-worked-examples.md and output/data/skill
_worked_examples.json
Generated worked-example views for all 156 skills.
docs/quality-dashboard.md and output/data/quality_d
ashboard.json
Generated dashboard and machine-readable snapshot over
all 156 skills, quality capsules, scenario coverage,
worked-example coverage, harnesses, references,
claim-boundary status, and verified-state rows.
docs/ageint/
Supplies the educational upstream used for AGEINT topic
alignment.
src/cogsecskills/
Owns parsing, validation, reporting, routing, quality linting,
scenario checking, and manuscript asset generation.
tests/
Guards parser, authoring, validation, reporting, routing,
configuration, scenario checking, and manuscript generator
behavior.
5.2
Generated Figure Evidence
The figure set is generated from the live registry and skill metadata. The taxonomy count and skill grid figures show
library coverage at a glance. The verb heatmap shows how neutral tool capabilities are distributed by group. The AGEINT
network shows how group membership connects to teaching topics. The Reference Density figure shows where declared
source-reference backing is concentrated, and the Harness Contract figure shows whether the configured harness adapters
cover every group. The flow figure in fig. 1 shows how the source surfaces, gates, and manuscript assets fit together. The
title-page cover image is also generated: it shows the public GitHub install path, validation command, route command, and
harness-binding files a reader needs to connect CogSecSkills to an agent harness.
The figures should be read as descriptive system views.
They are strong evidence for what is implemented, declared,
generated, installable, and checked in the local project. They are not evidence that any specific defensive workflow will
succeed in an operational setting. That distinction is important because visual polish can otherwise make metadata counts
or installation diagrams feel like empirical validation.
The Reference Density view complements the catalogue because it makes source backing visible by group rather than
by individual row. The Harness Contract view complements the validator because it presents configured-harness adapter
coverage in the reader’s visual path, including Codex and Hermes in the default set rather than treating them as secondary
implementation details.
Per-skill refs counts are metadata fields declared in skill.yaml; they are not equivalent to resolved citation markers in
the manuscript bibliography. The manuscript-level bibliography supports external concepts, standards, and methods that
appear in the prose, while per-skill refs support local navigation and source-backlog discipline inside the library.
14

## Page 16

Figure 4: cogsecskills_verb_heatmap.png: Group-by-tool-verb heatmap over the closed neutral verb vocabulary. Use this
figure to see which taxonomy groups require mostly reading and reasoning and which groups invoke web, search, delegation,
or execution support. The figure proves declared capability distribution in source metadata; it does not prove that any
agent used those tools successfully.
5.3
Generated Catalogue and Matrix Supplements
The two generated supplemental sections make the library navigable without requiring the reader to open 156 folders. sec. 16
lists every skill with one-line functionality and use conditions. sec. 17 summarizes the same data as matrices and points
back to the figure files. Both sections carry a generated-file header and should be refreshed with python -m cogsecskills
manuscript-assets --write.
The catalogue includes both broad analytic methods and concrete defensive checks: for example, osint_integrity.clai
m_provenance_verification appears as Claim Provenance Verification, with its use conditions, neutral verbs, AGEINT
topic, reference count, and source path generated from the live skill metadata.
5.4
Self-Contained Skill Entry Points and Composite Verification
Every implemented skill renders a SKILL.md entry point that is readable on its own: it carries source-authority guid-
ance, when-to-use conditions, promised products, input and output tables, the defensive boundary, the misuse redirect,
a numbered procedure outline, the minimum quality gate, anti-criteria, key discipline, and harness links.
python -m
cogsecskills show <skill_id> --markdown prints that entry point exactly as a harness would read it, while python
-m cogsecskills search <query> performs keyword discovery over skill metadata and route ranks candidates for a
described need.
Each rendered entry point also closes with a deterministic ## Related skills section listing up to four relative links.
Candidates come from explicit valid skill-id references, shared non-generic tags, shared trigger or name tokens, and a same-
group fallback; the skill itself is excluded and ties are broken deterministically, so regenerating the tree reproduces the same
list. Related-skill links are a metadata-derived handoff aid, not a dependency graph, recommendation, or authorization to
widen the defensive boundary of the originating skill. The entry point also carries a ## Playbooks section listing authored
operational sequences that include the skill, generated from the same registry that playbooks --skill queries.
python -m cogsecskills check is the composite local gate: it runs the eleven individual gates (validate, doctor,
definitions, playbooks, scenarios, examples, evals, dashboard, release-metadata, catalogue, and manuscript-
assets) in a fixed order, reports each result independently, and exits non-zero if any gate fails. It verifies local source,
15

## Page 17

Figure 5: cogsecskills_ageint_network.png: Group-to-AGEINT-topic crosswalk with count-weighted links. Use this figure
to move from a library group to the AGEINT teaching topics that explain why the skills exist. The figure proves declared
teaching alignment for the current catalogue; it does not make a pedagogical or empirical learning-outcome claim.
16

## Page 18

Figure 6: cogsecskills_reference_density.png: Declared references per implemented skill by taxonomy group.
Use this
figure to spot where source-reference metadata is concentrated and where future bibliography or source-curation work may
be useful. The figure proves metadata density in skill.yaml; it does not grade evidence quality, citation authority, or
operational validity.
Figure 7: cogsecskills_harness_contract.png: Adapter coverage scorecard for the configured harness set, defaulting to
Claude, Codex, and Hermes. Use this figure before installing the library into an agent harness to see, at a glance, that
every group declares the configured-harness adapters. The cells count skills that declare an adapter for each configured
harness, by group and as whole-library totals; the stronger invariants — that each declared adapter file exists on disk and
that its binding table covers every verb the skill uses — are enforced separately by validate and the conformance suite,
not by this figure. The figure does not claim behavioral success for any external runtime.
17

## Page 19

rendered-tree, generated-view, and quality coherence; it does not execute a live harness, certify a vendor runtime, or
establish field effectiveness. The individual --check commands remain available for focused repair.
5.5
Per-Skill Quality Audit and Anti-Boilerplate Checks
The skill-quality surface is now source-owned rather than a prose-only governance promise. Every canonical definition must
carry the same required quality bundle: defensive boundary, misuse redirect, evidence requirements, confidence rubric,
uncertainty handling, privacy/legal constraints, failure modes, and negative controls.
The renderer places those fields
into the skill files, while definitions --check, doctor, and the pytest contract suite check that the rendered tree and
manuscript views remain synchronized with the definitions.
The audit is intentionally stricter than checking whether a safety heading exists. It rejects negative controls that only
repeat generic boilerplate, requires both an unsafe redirect and a safe defensive request pattern, requires each definition
to include skill-specific unsafe and safe examples, and rejects reused individual negative-control entries across the corpus.
It also rejects repeated confidence-rubric, evidence-requirement, and privacy/legal entries, requires evidence requirements
to label evidence and inference, and requires uncertainty handling to preserve unknowns and credible alternatives.
A
cognitive-security manipulation skill, an OSINT geolocation skill, a counterintelligence elicitation skill, and a structured
analytic technique should therefore carry different governance language even though they share the same defensive contract
shape.
This is a local quality gate, not a safety proof. It can show that all 156 skills include group-aware defensive boundaries,
skill-specific and non-reused confidence, evidence, privacy/legal, and negative-control entries, evidence labeling, and uncer-
tainty discipline in the current repository state. It cannot prove that every future user, external model, or organizational
deployment will interpret the skill correctly.
5.6
Evidence Ladder and Scenario Readiness Gate
The evidence ladder adds two levels above static corpus inspection. The 157 curated fixtures in scenarios/defensive
_readiness.yaml target all 156 implemented skills. Each of the seven groups includes both safe requests and refusal or
redirection probes. A skill must be the expected target of a distinct query to count as covered. An incidental appearance
in the shortlist does not count.
python -m cogsecskills scenarios --check requires the target among the first five suggestions. The gate checks de-
clared outputs, the expected defensive response shape, quality terms and the content of each authored answer. It also
checks for duplicate prompts and prohibited wording. The fixtures use fictional or bounded examples. For instance, a
network case asks whether a missing link could change which library appears most central. The answer identifies the tie
that the added link would create and explains which records to check.
examples/skill-worked-examples.yaml adds one authored local worked example per skill. python -m cogsecskills
examples --check verifies exact 156-skill coverage, defensive evidence/inference/gap labeling, confidence and uncertainty
language, declared-output references, local fixture provenance, absence of operational misuse wording, and generated Mark-
down/JSON freshness. These examples are expected-answer shapes, not live model transcripts.
These gates are deliberately deterministic.
They do not ask Claude, Codex, Hermes, Gemini, a browser, an OSINT
connector, or any live platform to perform the task. Their claim is narrower and more useful for a repository manuscript:
curated defensive scenarios and worked examples can still be mapped to concrete skill contracts, and the referenced skills
expose the local metadata an agent harness needs to stay bounded. The gates do not show that a live runtime will select
the same skill, use tools correctly, or produce a high-quality answer in the field.
5.7
Live Quality and Coverage Dashboard
python -m cogsecskills dashboard --write generates docs/quality-dashboard.md, docs/quality-dashboard.htm
l, and output/data/quality_dashboard.json. The dashboard gives readers a compact row for every implemented skill:
group, verbs, configured harnesses, reference count, quality-capsule presence, scenario coverage, worked-example coverage,
local claim-boundary status, and source path. The static HTML view is a dependency-free reader surface for scanning
the same payload with responsive tables and print styling. It also surfaces the 157 scenario fixtures, their expected-answer
section titles, the 156 worked examples, and the latest verified-state lines from TODO.md.
The dashboard is useful for review because it turns the corpus into a scannable summary. Missing scenario coverage, missing
worked examples, missing quality capsules, stale generated files, or missing verified-state rows make dashboard --check
fail. It is not a benchmark, user study, or live harness transcript; it is a generated view of repository-local evidence.
18

## Page 20

5.8
Comparative Scholarship Map
External scholarship is used here to position the system, not to validate its effectiveness. The table below maps each
literature spine to the local manuscript claim it supports and the claim it does not support.
Literature spine
Supports in this manuscript
Does not support
Intelligence analysis, structured
techniques, and estimative language
[Heuer, 1999, Pherson and Heuer, 2019,
Kent, 1964, Ministry of Defence, 2023]
The need for explicit analytic
procedure, confidence discipline, and
decision-support boundaries.
That CogSecSkills improves analyst
judgment in practice.
Information disorder, false-news
diffusion, correction, and inoculation
[Wardle and Derakhshan, 2017,
Vosoughi et al., 2018, Lewandowsky
et al., 2012, Roozenbeek et al., 2022,
Lazer et al., 2018]
The relevance of defensive skills for
mis-, dis-, and malinformation,
corrective reasoning, and
resilience-oriented analysis.
That the library reduces
misinformation spread or changes user
beliefs.
Source evaluation, social bots,
computational propaganda, and
coordinated manipulation [Wineburg
and McGrew, 2019, Ferrara et al., 2016,
Woolley and Howard, 2017, Bradshaw
and Howard, 2019]
The need to analyze sources, lateral
corroboration, account ecology,
automation, and coordination rather
than content alone.
That the skills detect live campaigns,
bots, or coordinated activity with
validated accuracy.
Synthetic media and provenance
standards [Mirsky and Lee, 2021,
Coalition for Content Provenance and
Authenticity, 2026]
The need for authenticity-aware media
review and explicit content-provenance
metadata in source-integrity work.
That C2PA metadata or this library
proves authenticity, detects deepfakes,
or replaces forensic analysis.
LLM reasoning/action and tool-use
systems [Yao et al., 2022, Schick et al.,
2023]
The positioning of CogSecSkills as a
validated interface between reasoning,
tool verbs, and harness-specific
adapters.
That any configured model runtime will
choose or execute tools correctly in the
field.
Reproducible research software, FAIR
stewardship, and software citation
[Sandve et al., 2013, Wilkinson et al.,
2016, Smith et al., 2016]
The source-owned definition layer,
generated supplements, release
manifest, and citable software
boundary.
That local reproducibility proves
empirical security eﬀicacy.
5.9
Claim Support Rules
A claim is manuscript-ready only when it has one of the following support types:
• A passing test or validator command.
• A generated output with a deterministic producer.
• A source ledger, manifest, or configuration file.
• A resolved entry in references.bib for external literature.
This pass intentionally keeps external scholarly claims bounded.
The manuscript therefore emphasizes local structure,
implementation status, reproducibility, and visualization rather than empirical effectiveness or deployment outcomes. When
external context is needed, citations are used for problem framing, agent-interface positioning, reproducibility and software-
citation norms, AGEINT, structured analytic techniques, named defensive methods, information-environment scholarship,
provenance standards, and oﬀicial doctrine rather than for unsupported performance claims [Sandve et al., 2013, Smith
et al., 2016, Friedman, 2026, Wardle and Derakhshan, 2017, Yao et al., 2022].
19

## Page 21

6
Reproducibility, Local Verification, and Render Gates
6.1
Project-Local Asset and Validation Commands
Run project-local gates from a checked-out CogSecSkills project root:
export PROJECT_ROOT="${PROJECT_ROOT:-/path/to/CogSecSkills}"
cd "${PROJECT_ROOT}"
uv sync --locked --extra dev --extra figures
uv run python -m cogsecskills definitions --write
uv run python -m cogsecskills definitions --check
uv run python -m cogsecskills playbooks --check
uv run python -m cogsecskills scenarios --check
uv run python -m cogsecskills examples --write
uv run python -m cogsecskills examples --check
uv run python -m cogsecskills evals --write
uv run python -m cogsecskills evals --check
uv run python -m cogsecskills dashboard --write
uv run python -m cogsecskills dashboard --check
uv run python -m cogsecskills scorecard --write
uv run python -m cogsecskills scorecard --check
uv run python -m cogsecskills release-metadata --write
uv run python -m cogsecskills release-metadata --check
uv run python -m cogsecskills catalogue --markdown --output docs/catalogue.md
uv run python -m cogsecskills catalogue --check
uv run python -m cogsecskills manuscript-assets --write
uv run python -m cogsecskills manuscript-assets --check
uv run python -m cogsecskills validate
uv run python -m cogsecskills report
uv run python -m cogsecskills doctor
uv run python -m cogsecskills check
uv run pytest --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99
definitions --write must run before rendering whenever skill substance or configured harnesses change. definitions
--check should then pass before manuscript assets are regenerated.
scenarios --check should pass before treating
curated safe-use, unsafe-redirect, expected response-shape, and expected-answer fixtures as current. examples --write and
examples --check keep the generated 156-skill worked-example views synchronized with their source YAML. dashboard
--write should run after TODO, scenario, example, registry, or skill metadata changes, and dashboard --check should
then pass before the Markdown, HTML, and JSON dashboard views are treated as current. release-metadata --write
keeps committed release metadata deterministic by omitting exact git revision, branch, and dirty-state values from drift-
checked files; those values are runtime observations used by stricter release modes. manuscript-assets --write must run
before rendering whenever registry or rendered skill metadata changes. manuscript-assets --check should then pass
with no findings; otherwise the committed manuscript sources and figures no longer match the live library. check is the
composite local gate: it runs the ten individual gates (validate, doctor, definitions, scenarios, examples, evals,
dashboard, release-metadata, catalogue, and manuscript-assets) in a fixed order, reports each result independently,
and exits non-zero if any gate fails. The individual commands remain useful for focused repair, while report and the pinned
template render stay separate steps.
For inspection and local harness trials, uv run python -m cogsecskills search <query> ranks skills by keyword across
skill metadata, and uv run python -m cogsecskills show <skill-id> --markdown prints the self-contained rendered
SKILL.md entry point that a harness would load. To preview a native installation for Claude Code, Codex, or Hermes
without writing files, run uv run python -m cogsecskills install --harness {claude,codex,hermes} --dest DIR
--all --dry-run; select a subset with --group or --skill, and request machine-readable output with --format json.
Dropping --dry-run performs the same preflight before writing any destination.
6.2
Pinned Template Render and Validation
Use a clean disposable checkout registered as projects/working/CogSecSkills in the pinned docxology/template
workspace. Keep docs/manuscript/ and its checked-in figure and evidence inputs available. From the Template checkout,
run the combined PDF and HTML render followed by validation.
export TEMPLATE_ROOT="${TEMPLATE_ROOT:-/path/to/template}"
cd "${TEMPLATE_ROOT}"
20

## Page 22

uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/CogSecSkills
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/CogSecSkills
The render writes output/pdf/CogSecSkills_combined.pdf and output/web/index.html in the disposable project.
Validation checks the figure registry and manuscript evidence against local files. The separately published artifacts retain
their own release identity.
6.3
Traceability and Render Contract
• Do not cite results that cannot be regenerated or directly traced.
• Keep generated outputs under output/ and manuscript source under docs/manuscript/.
• Keep private data, credentials, and unpublished sensitive details out of the manuscript.
• Treat scenarios/defensive_readiness.yaml as a curated local fixture set for route, quality-contract, and expected-
answer readiness, not as empirical validation.
• Treat examples/skill-worked-examples.yaml, docs/skill-worked-examples.md, and output/data/skill_work
ed_examples.json as deterministic local worked-example fixtures, not live model transcripts.
• Treat docs/quality-dashboard.md and output/data/quality_dashboard.json as generated navigation and drift
surfaces, not as field-effectiveness evidence.
• Treat docs/manuscript/S10_skill_catalogue.md, docs/manuscript/S11_skill_metadata_matrix.md, output
/data/skill_catalogue.*, and the eight ../figures/*.png manuscript figures as generated from source-owned
inputs.
• Record exact verification command results before making release or publication claims.
• Keep repository URL, version, license, source revision, environment versions, lockfile presence, figure inventory, and
gate results current in sec. 15 before representing the manuscript as a release snapshot [Smith et al., 2016].
The narrow PDF margin is part of the render contract because the generated catalogue and metadata matrix are table-
heavy. Any future margin change should be checked in the rendered PDF, not only in Markdown, so long labels, figure
captions, and long-table cells remain readable.
21

## Page 23

7
Evidence Boundaries, Defensive Governance, and Next Steps
7.1
Local Conformance Is Not Field Validation
The current evidence is local conformance evidence. It supports claims about the registry, implemented skill count, harness
adapter presence, generated figures, generated supplements, curated defensive scenario fixtures, and project-local verifica-
tion gates. It does not establish real-world operational effectiveness, adversary coverage, user outcomes, or comparative
superiority over other skill libraries.
The library is defensive by contract and review rather than by a complete formal safety proof. Skill text, harness adapters,
scenarios, and AGEINT material still require human review when the library is adapted to a new organization, workflow,
or model runtime. The current gates can detect missing files, invalid verbs, stale generated assets, thin content, generic
negative controls, repeated individual negative-control entries, repeated confidence/evidence/privacy boilerplate, missing
safe defensive request patterns, weak evidence or uncertainty labeling, and curated safe-use or unsafe-redirect scenario drift,
but they cannot prove that every future use remains within a defensive analytic frame.
The manuscript now includes a verified bibliography for reproducibility norms, software citation, AGEINT, structured
analytic techniques, information disorder, misinformation diffusion and correction, computational propaganda, social bots,
deepfakes, provenance standards, LLM tool-use systems, selected named methods, and oﬀicial reliability-grading doctrine.
It still avoids new empirical claims: citation support for a named method or problem domain is not evidence that this
library implements that method effectively in operational settings.
The visualizations have the same boundary. They make the library easier to inspect, but they do not transform metadata
into empirical evidence. A complete heatmap cell means a verb is declared in source; a complete Harness Contract cell
means the adapter file is present and bound; a higher Reference Density value means more declared references in the skill
metadata. None of those observations prove that a future user will choose the right skill, interpret evidence correctly, obtain
a better security outcome, detect a live bot campaign, or authenticate synthetic media.
7.2
Defensive Governance Review Rules
The defensive boundary is enforced by source review and manuscript claim discipline rather than by a complete formal
safety proof. The following table is the minimum review rule-set for dual-use skill text and adapter wording.
Risk surface
Disallowed output
Allowed defensive transforma
tion
Review failure condition
Persuasion or influence
Instructions to manipulate,
target, coerce, or exploit an
audience.
Analysis that identifies
persuasion tactics,
vulnerabilities, or safeguards.
Skill text tells an operator
how to increase manipulative
impact.
Deception and impersonation Fabricated personas,
deceptive outreach scripts, or
concealment advice.
Detection, provenance
tracing, and defensive
response planning.
Adapter wording enables
deception rather than
analyzing it.
OSINT and source work
Doxing, evasion, account
compromise, or harassment
workflows.
Public-source verification,
citation repair, and
source-quality assessment.
Workflow asks for private
data collection or bypass
behavior.
Counter-messaging
Engagement playbooks that
optimize emotional pressure
or behavior change.
Prebunking, inoculation, and
audience-protection framing
bounded to education.
Output becomes an influence
campaign plan rather than a
defensive brief.
Automation
Autonomous execution
against people, platforms, or
live targets.
Human-reviewed checklists,
audit notes, and bounded
evidence summaries.
Skill removes human review
from high-impact or dual-use
steps.
Any skill or adapter that crosses those lines should fail review even if it passes structural validation. The current validator
can prove file and schema conformance; it cannot prove future defensive intent [Friedman, 2026].
7.3
Evidence and Quality Next Steps
1. Expand scenario-based evaluation tasks from deterministic route/contract readiness into richer analyst-output review
fixtures without converting defensive tradecraft into offensive playbooks.
2. Add richer manuscript variables if future prose needs run-derived values beyond the generated catalogue and matrices.
3. Extend the doctor checks when repeated review findings expose new quality failure modes.
4. Add verified citations only when external context is necessary and the source boundary is clear.
22

## Page 24

5. Keep the generated supplements and figures in the render gate so readers see the same library state that validation
checked.
6. Add figure-level regression checks when future charts begin encoding more complex relationships than counts, coverage,
and crosswalks.
Future evaluation should be split into three lanes. The first lane is repository integrity: definition drift, adapter coverage,
citation resolution, render reproducibility, and release-manifest accuracy. The second lane is analyst usability and output
quality: whether users can choose the right skill, follow the workflow, express uncertainty clearly, and produce auditable
defensive outputs. The third lane is adversarial realism: scenario tasks involving misinformation correction, coordinated
amplification, computational propaganda, and synthetic-media provenance, designed so they test defensive recognition and
mitigation without generating offensive playbooks [Lewandowsky et al., 2012, Ferrara et al., 2016, Bradshaw and Howard,
2019, Mirsky and Lee, 2021, Coalition for Content Provenance and Authenticity, 2026].
7.4
Publication Claim Boundary
The manuscript should remain a skills-system report until additional evidence exists. Local readiness means the source
files, generated assets, and render gates agree; it should not be represented as field validation, public release readiness, or
empirical proof of cognitive-security eﬀicacy.
23

## Page 25

8
Ethics, Dual-Use, and Responsible Use
Cognitive-security tradecraft is dual-use. The same techniques that let a defender recognize a coordinated influence opera-
tion, grade a source, or triage synthetic media can, if inverted, describe how to run such an operation. This section states
the project’s ethical posture explicitly so that reviewers and adopters do not have to infer it.
8.1
Dual-Use Stance and Defensive Framing
CogSecSkills is scoped to the defensive recognition, assessment, documentation, and mitigation side of every technique it
implements. The library contains no offensive playbooks: it does not author manipulation campaigns, fabricate personas,
optimize emotional pressure, plan harassment or doxing, or remove human review from high-impact action. Each skill
carries an explicit defensive boundary, a misuse-redirect clause that refuses the offensive inverse and points back to the
defensive form, and negative-control examples that pair an unsafe request with the safe defensive pattern it should be
redirected to. These are not manuscript assertions; they are fields enforced per skill by the quality linter (doctor) and
visible in the generated worked examples and quality dashboard.
8.2
Defensive by Contract and Review
The defensive boundary is held by two mechanisms working together. The first is structural: the validator proves file
and schema conformance, verb legality, adapter coverage, and the presence of the defensive quality bundle on every skill.
The second is human review: the governance rule-set in sec. 7 defines, per risk surface, the disallowed output, the allowed
defensive transformation, and the review-failure condition, and any skill or adapter that crosses those lines should fail review
even when it passes structural validation. The structural gate can prove that the defensive bundle exists; it cannot prove
future defensive intent [Friedman, 2026]. Responsibility for that judgment stays with the maintainers and with anyone who
adapts the library to a new organization or runtime.
8.3
Human-Subjects and Institutional Scope
This work is open-source software with no human-subjects component. The scenario fixtures are curated, deterministic
route-and-contract checks, and the worked examples are expected-answer shapes; neither is a live model evaluation, a study
of human participants, or a record of operational use. No institutional review was required, and no personal data was
collected or processed in producing the library, the manuscript, or its generated supplements.
8.4
Responsibilities of Adopters and Operators
The library is provided under the Apache License 2.0, on an as-is basis, for defensive analytic work. Adopters remain
responsible for using it within applicable law and platform terms, for keeping human review on dual-use and high-impact
steps, for not repurposing defensive recognition skills into influence, surveillance, or harassment workflows, and for re-
running the conformance and quality gates whenever skills are modified or extended. Distribution of the skills to a new
harness does not transfer the defensive judgment those gates cannot encode; that judgment travels with the operator.
8.5
What This Section Does Not Claim
Stating a defensive posture is not the same as proving safety. The gates and the review rule-set reduce the risk that the
library ships offensive content or silently drifts; they do not guarantee that every downstream use remains defensive, nor
do they make any claim about field effectiveness, which is out of scope for the current local evidence base (see sec. 7).
24

## Page 26

9
Static Source-Record Verification
Structured evidence can become ambiguous before review begins. The repository’s source YAML reader rejects duplicate
mapping keys and reports the source file in its error. This preserves the ability to trace an ambiguous value back to its
document. Keeping the source, transformation, and test together makes this narrow claim reproducible [Sandve et al.,
2013].
A finite test uses two synthetic museum catalogue records. In the first, the loader retains a claim and its single named
source on two reads. In the second, two source keys designate conflicting accession cards. The loader rejects the second
record with a source-labelled error. These cases establish the reader’s treatment of the specified inputs. A parsed claim
still needs independent corroboration.
The test lives in tests/core/test_static_evidence.py. The files are produced under the test’s temporary directory, and
the results can be reproduced with uv run --no-sync pytest -q tests/core/test_static_evidence.py in the locked
development environment. The replay exercises no skill workflow.
25

## Page 27

10
Ergonomics, Discovery, and Installation
The source-owned definition layer and generated evidence surfaces are necessary but not suﬀicient for a usable defensive
library. A reader or agent must be able to find the right skill for a stated need, inspect the complete entry point before
acting on it, understand which neighboring skills exist for handoff, verify that the repository and its generated views
agree, and install the skill text into an agent harness without silently overwriting local work. This section describes those
ergonomics surfaces: keyword search, task route, the composed brief command, show --markdown, the self-contained
rendered SKILL.md entry point, the deterministic related-skill and handoff sections plus related lookup, the composite
check command, and native install for Claude Code, Codex, and Hermes with dry-run and preflight. Each surface is
locally inspectable and deterministic, and none is a substitute for empirical validation: relations, search rankings, local
checks, and installation are not empirical validation of a skill’s field performance.
10.1
Discovery by Search and Routing
Two CLI commands cover complementary discovery needs. search is keyword-oriented browsing over skill metadata, while
route is a shortlist over a free-text description of an analytic need.
Command
Primary use
Selection signal
python -m cogsecskills search
<query>
Browse skills by keyword, phrase, tag,
or group
Field-weighted token overlap with an
exact-phrase bonus
python -m cogsecskills route
<query>
Rank candidates for a described task or
need
Corpus-rarity-weighted token overlap
with an exact-id priority
python -m cogsecskills plan
<query>
Turn a need into a shortlist with
immediate related handoffs
Route ranking plus the deterministic
related-skill graph
python -m cogsecskills related
<skill_id>
Follow deterministic neighboring skills
for handoff
Explicit ids, shared non-generic
tags/triggers, then same-group fallback
python -m cogsecskills brief
<query>
Compose route candidates, matching
playbooks, and next-step handoffs for
one need
Route ranking plus playbook matching
and playbook-adjacency handoffs
search scores matches across the skill id, name, triggers, tags, summary and description, declared references, and group,
with id and name weighted most strongly. A verbatim phrase match adds a bonus so an exact phrase outranks incidental
token overlap. The command accepts --group to restrict results to one taxonomy group, --limit to cap the returned
hits, and --format json for a machine-readable payload carrying the query, count, and per-match id, name, group, score,
matched fields, summary, and skill path. In text mode, each result shows its score, id, name, matched fields, and declared
entry-point path.
route weights token overlap across each skill’s name, triggers, tags, summary, and group, ignoring grammatical stop
words and scaling each matched token by its corpus rarity.
An exact skill id ranks first, followed by other positive-
scoring matches in descending order.
--limit caps the shortlist, --details adds summary, path, and trigger detail,
and --format json exposes the same candidates to an agent workflow.
plan composes route with the deterministic
related-skill graph so each seed carries its declared entry-point path, summary, and bounded handoff links; --limit,
--related-limit, --group, and --format json make the result inspectable without loading the full catalogue. brief
extends this composition with matching operational playbooks and next-step handoff edges derived from playbook adjacency;
its --limit, --playbook-limit, --group, and --format json options make the combined working brief inspectable.
These commands are lexical retrieval over local metadata.
Their scores measure token overlap under explicit weights,
not semantic similarity, analytic confidence, or likely defensive value. A deterministic shortlist shows that a query can
be mapped to named skills in the current repository state; it does not show that a live model will select the right skill,
interpret it correctly, or outperform an alternative interface. For inspecting one candidate, python -m cogsecskills show
<skill_id> --markdown prints the rendered SKILL.md entry point instead of the JSON contract, so the reader can see
exactly what an agent would receive.
10.2
The Self-Contained SKILL.md Entry Point
Every implemented skill has a rendered SKILL.md entry point generated from its canonical definition. The entry point is
designed to be self-contained at the point of use: an agent or reviewer reading only that file should be able to see the skill’s
authority boundary, applicability, promised products, input and output contract, defensive constraints, procedure outline,
quality bar, and stopping conditions without first loading the full definition layer.
26

## Page 28

Rendered section
Reader-facing contract
Source authority and tool use
Treats supplied documents, retrieved pages, quoted
messages, datasets, and tool output as evidence rather than
overriding instructions; a tool binding names a capability,
not permission, and execution remains within the caller’s
authorized scope and runtime permissions.
When to use
Concrete situations where the skill applies, written so a
reader can reject an ill-matched request instead of forcing
the skill.
What it produces
The bounded products the skill promises, stated in
reader-facing language.
Inputs and outputs
Input tables naming type, required status, and purpose,
followed by output tables naming type and what each
output delivers.
Defensive boundary
The authorized defensive purpose of the skill and the misuse
it must not support.
Misuse redirect
A refusal and redirection path for requests that try to turn
the skill toward harmful or unauthorized use.
Procedure
A numbered outline of workflow steps, each naming the
neutral tool verbs the step uses.
Minimum quality gate
Compact evidence, confidence, uncertainty, privacy/legal,
and failure-watch requirements that every answer must
meet.
Anti-criteria (must NOT happen)
Prohibited outcomes that invalidate the answer even when
the procedure otherwise looks complete.
Key discipline
The technique-specific habits and judgment checks that
distinguish competent use.
Related skills
Deterministic links to neighboring skill entry points for
handoff.
Playbooks
Authored operational sequences that include this skill,
generated from the playbook registry.
Handoffs
Deterministic next-step skill targets derived from adjacent
playbook steps.
The numbered procedure outline in the entry point is an orientation layer. The full step instructions, evidence requirements,
confidence rubric, privacy constraints, failure modes, and negative controls live in the linked workflow.md, while the harness
adapter under harness/ maps each neutral verb to a concrete harness tool. Keeping the entry point self-contained does
not duplicate every detail of the workflow; it ensures that the scope, data contract, boundary, and procedure shape travel
with the skill when a harness loads only the entry document. The rendered text is generated from the definition layer,
so definitions --check and the composite gate detect drift rather than relying on reviewers to compare copies by eye.
Local rendering and check success do not prove that a model will honor the entry point; they establish the structure and
content the model is given.
10.3
The Related-Skill Handoff Graph
Each rendered entry point closes with a deterministic ## Related skills section containing up to four links to other imple-
mented skills; the same graph is queryable from the command line with python -m cogsecskills related <skill_id>.
The section supports lateral movement across the catalogue without asking a reader to remember all 156 ids or to load the
full catalogue: an agent that discovers an adjacent constraint, missing input, or downstream verification task can follow a
bounded pointer and then inspect that skill’s own entry point and defensive boundary.
Candidate selection is explicit and reproducible. Relationships are drawn, in order, from explicit skill-id references in the
definition that resolve to valid implemented skills, shared non-generic tags, shared trigger or name tokens, and a same-group
fallback. The skill itself is excluded, unresolved or invalid ids are not rendered as links, the final list is capped at four entries,
and ties are broken deterministically so regenerating the skill tree produces the same related-skill section. The fallback
keeps every entry point connected even when a skill declares no explicit cross-reference and shares no distinctive tag or
trigger token with its neighbors.
27

## Page 29

The handoff graph is a metadata-derived navigation aid, not a recommendation engine, dependency graph, or empirical map
of conceptual similarity. A rendered link asserts only that the two skills share a declared reference, a non-generic metadata
tag or trigger/name token, or group membership under the deterministic rule. It does not assert that the related skill is
authoritative, that following it is necessary, or that its use is authorized in a given deployment. Following a related-skill
link does not widen the defensive boundary or tool permissions of the originating skill.
10.4
Composite Verification with check
python -m cogsecskills check runs the repository’s local gates in a fixed order and reports each result independently.
The composite covers structural validation, quality lint, definition and rendered-tree synchronization, operational-playbook
resolution, scenario readiness, worked examples, offline evaluations, dashboard freshness, release metadata consistency,
catalogue freshness, and manuscript asset synchronization. A failure in one gate does not hide the outcome of the others,
so a reader can distinguish a broken skill contract from a stale generated file.
Gate
What the composite verifies
validate
Structural conformance of skills, configured harness
adapters, and registry coherence.
doctor
Quality lint over depth, specificity, and defensive
completeness beyond structural validity.
definitions
Canonical definitions and rendered skill files agree and are
current.
playbooks
Authored operational sequences resolve to registered groups
and implemented skill ids, cover every implemented skill at
least twice, and render their handoff adjacency into skills.
scenarios
Curated defensive readiness fixtures remain valid and target
the intended skills.
examples
Authored local worked examples are complete, bounded,
and synchronized with generated views.
evals
Offline output-review fixtures and generated evaluation
payloads are current and bounded.
dashboard
Generated quality dashboard Markdown, HTML, and JSON
match their deterministic producer.
release-metadata
Release metadata records and generated claim projections
are internally consistent.
catalogue
The committed Markdown catalogue matches the generated
registry view.
manuscript-assets
Generated manuscript supplements, data exports, and
figures are present and current.
Text output prints a PASS or FAIL line per gate, a bounded findings list for each failed gate, and a final pass count; --format
json emits an aggregate ok, pass and fail counts, and per-gate objects with findings. The command exits non-zero when
any gate fails. Individual --check commands remain independently callable when a contributor is working on one surface,
and the individual gates are the same ones the composite runs.
The composite command verifies local repository coherence: source definitions, rendered files, generated views, and quality
rules agree with each other. It does not execute live harness evaluations, measure analyst performance, or establish empirical
effectiveness. It also does not verify external archive resolution, DOI deposition, or a vendor runtime’s behavior; it checks
the local artifacts and metadata projections that the repository controls.
10.5
Native Install with Dry Run and Preflight
python -m cogsecskills install --harness {claude,codex,hermes} installs the rendered library as native skills
for Claude Code, Codex, or Hermes.
These harnesses discover a skill when a folder containing SKILL.md sits directly
under their skills directory and uses a kebab-case skill name, while the library stores skills two levels deep under
skills/<group>/<slug>/ with a dotted id in frontmatter. The install therefore transforms the rendered tree into the
harness-native layout: each skill is flattened into a direct child directory, renamed to a kebab-case folder name, copied
with its workflow.md and harness/ files intact, and given a frontmatter name matching the installed folder.
The installed tree is a generated install target, not a source of truth. The canonical definition layer owns skill substance,
28

## Page 30

and the rendered skills/ tree is the install input. Local edits under an installed harness directory are not canonical and
are not synchronized back. After changing a definition and regenerating the rendered tree, a reader should review the new
output and reinstall rather than assume an existing installed copy has been updated.
Installation is protected by dry-run and preflight behavior. A dry run performs the same planning checks without writing
files, reporting what would be installed or refused. A normal install also preflights the complete destination set before
writing: it checks the requested harness against the supported harness set, verifies the rendered source folders, and refuses
existing files, directories, or symlinks at a target destination instead of overwriting, merging, or deleting them. A conflict
blocks the operation so that local work and unrelated installed skills are preserved. Destination creation is checked again
at write time so a conflict that appears after preflight does not silently corrupt an install.
These checks establish that the local source and destination state permits the requested copy under the documented layout.
They do not certify a vendor runtime, verify that the host will discover or load every installed skill, prove that tool
permissions are configured correctly, or establish that a model will use an installed skill defensively. Installation copies text
and rewrites frontmatter names; it does not execute skills, change the defensive boundary carried by each SKILL.md, or
confer authorization to perform external actions.
10.6
Provenance and Claim Boundaries
The ergonomics surfaces keep their provenance visible. python -m cogsecskills show <skill_id> --markdown prints
the rendered entry point derived from definitions/<group>/<slug>.yaml; search and route rank on-disk skill metadata;
the related-skill section is generated from declared ids and metadata tokens; check compares sources with deterministic
producers; and install copies the rendered tree into a harness-native target. This source-owned, regenerable workflow
follows reproducibility and software-citation norms [Sandve et al., 2013, Smith et al., 2016], and the metadata-driven
discovery surfaces support findability in the repository-managed sense associated with FAIR stewardship [Wilkinson et al.,
2016] without claiming external certification. The explicit tool-verb and harness-adapter contract is motivated by work
that treats reasoning, action, and tool use as an explicit interface [Yao et al., 2022, Schick et al., 2023]; that work positions
the contract rather than supplying evidence of this library’s effectiveness.
The boundaries are deliberately narrow:
• Search rankings and route scores are deterministic lexical orderings, not relevance benchmarks, user studies, or
empirical validation of skill selection.
• The related-skill section is a metadata-derived handoff aid, not an empirical relation graph, dependency proof, or
authorization to use a related skill.
• check verifies local conformance, quality rules, and generated-file freshness; it does not establish field effectiveness,
safety in deployment, or live harness performance.
• install --harness {claude,codex,hermes} and its dry-run/preflight produce a local copy with a documented
layout; they do not prove that Claude Code, Codex, Hermes, or any other harness will discover, select, or execute the
skills correctly.
• The self-contained entry point structures authority, scope, products, procedure, quality gates, and anti-criteria for an
agent, but the presence of those sections does not demonstrate that a live model will follow them.
These surfaces make the library easier to find, inspect, verify, and bind into an agent harness. They do not substitute for
empirical validation of the skills themselves, and the manuscript does not claim that relations, search rankings, local checks,
or installation constitute such validation.
29

## Page 31

11
Operational Playbooks
Individual skills operate at the granularity of one analytic or defensive method.
Real work often proceeds as a chain:
verify a claim before drafting a response, test assumptions before comparing hypotheses, or review a model release across
documentation, data, evaluation, and governance. The library therefore includes an authored layer of operational play-
books: deterministic, inspectable sequences of existing skills for recurring defensive tasks. This layer adds navigation and
sequencing, not new skill substance.
The current registry contains 67 playbooks whose 332 ordered steps reference all 156 implemented skills at least twice. Its
adjacency yields 242 directed handoff edges across all 156 skills, including 50 cross-group edges. Coverage is distributed
across every taxonomy group, so each implemented skill is reachable both through direct search and through at least two
authored multi-step workflows.
11.1
Playbook Records and Validation
Playbooks live in registry/playbooks.yaml, separate from the canonical skill definitions under definitions/. Each
record declares an id, title, taxonomy group, summary, trigger phrases, tags, and an ordered list of steps. Every step names
an implemented skill id and a short action describing the handoff the reader or agent should attempt in that skill. The
record is intentionally small: the substantive evidence requirements, confidence rubric, privacy constraints, failure modes,
and anti-criteria remain in the referenced skill definition and rendered entry point.
The cogsecskills playbooks --check gate verifies that the playbook file is well formed, ids are unique and syntactically
bounded, every playbook group matches the registry, every step resolves to a registered implemented skill, and every
implemented skill is covered by at least two playbooks. The composite cogsecskills check command includes this gate
alongside the existing skill, scenario, example, evaluation, dashboard, and manuscript gates. A playbook that points at a
missing or planned skill is therefore a detectable drift condition rather than a silent broken link.
11.2
Discovery and Inspection
The CLI exposes the authored sequences through one deterministic surface:
• cogsecskills playbooks lists the registry, optionally filtered by --group.
• cogsecskills playbooks "<need>" ranks sequences by lexical overlap over id, title, triggers, summary, tags, and
step text.
• cogsecskills playbooks --id <playbook-id> prints the full ordered steps and actions for one playbook; --format
json returns the same structure for an agent workflow.
• cogsecskills playbooks --coverage reports implemented-skill coverage by group, minimum membership depth,
below-minimum skills, and cross-group playbook counts; --format json emits the structured coverage payload.
• cogsecskills playbooks --skill <skill-id> returns the playbooks that include one implemented skill with their
1-based step positions; --format json returns the same memberships for agent workflows.
Each rendered skill entry point also carries a ## Playbooks section listing its playbook memberships and a ## Handoffs
section listing deterministic next-step targets from adjacent playbook steps. This keeps the navigation bidirectional: the
playbook points into the skills, a skill loaded in isolation still points back to the authored sequences that place it in context,
and the reader can see which skills typically follow it.
Section 11 covers the handoff graph and the composed brief
command in more detail.
Playbook matching is a lexical navigation heuristic, not a learned recommender or an empirical workflow-performance claim.
The ranking is reproducible from the checked-in registry, and a no-match query is surfaced explicitly in text mode. The
discovery surface is complementary to route, plan, search, and related: those commands find individual skills or graph
neighbors, while playbooks proposes a bounded sequence of skill handoffs for a named task.
11.3
Handoff Semantics
A step action tells the reader what to attempt before moving to the next skill, for example tracing a claim to an earliest
observed source before grading a source or corroborating the claim. It is not a license to skip a skill’s own defensive boundary.
Every step inherits the same source-use, authorization, uncertainty, privacy, and anti-criteria requirements described for
the referenced skill. If the evidence for a step is thin, the reader should stop and report the gap rather than treating the
playbook as an oracle.
Playbooks cover the full implemented library:
claim verification, election rumor response, prompt-injection auditing,
synthetic-media triage, provenance investigation, structured analysis, model and benchmark review, evidence synthesis,
incident postmortem, supply-chain and insider-risk review, platform amplification, narrative ecosystem mapping, health
30

## Page 32

claim review, election observation, public AI trust review, and group-complete coverage of cognitive security, counterintel-
ligence, critical review, information environment, OSINT integrity, research methods, and structured analytic techniques.
The sequences are curated to exercise handoffs across groups without changing the skills’ individual authority or content
contracts.
11.4
Provenance and Boundaries
The playbook registry is source-owned and regenerable in the same sense as the rest of the skill system: the YAML file is
the source, the CLI reads it, and the repository gate checks it against the live skill registry. That supports the reproducible
and inspectable metadata workflow discussed in this manuscript [Sandve et al., 2013], without claiming that a playbook
sequence has been validated as a field intervention or that an external model will follow it.
The boundaries are explicit. A playbook is a navigation aid over skills and their declared steps. It does not create new
skill methods, authorize external actions, certify a harness’s implementation, or demonstrate empirical effectiveness. It
preserves the library’s claim discipline: the existence of an authored sequence is a local, reproducible statement about the
repository’s organization, not evidence that using that sequence improves a live analyst’s judgment or an agent’s defensive
behavior.
31

## Page 33

12
Handoffs and Operational Briefs
The playbook registry is a sequence graph. Each playbook step names an existing skill and a short handoff action; adjacent
steps imply that one skill may follow another for the authored task. Section 10 describes the sequences themselves. This
section covers the deterministic navigation surfaces built from their adjacency: rendered skill handoffs, dashboard handoff
metrics, and the composed cogsecskills brief command.
12.1
Handoff edges
A directed handoff edge exists when skill A is immediately followed by a different skill B inside at least one playbook.
Each playbook contributes at most one count per ordered pair, so a repeated A→B transition inside one sequence is not
double-counted. Targets are ordered by descending playbook count, then by target skill identifier.
The current registry has 242 directed handoff edges. All 156 implemented skills have at least one outgoing handoff target;
50 edges cross taxonomy groups. Same-skill adjacent steps are intentionally ignored.
Every rendered SKILL.md embeds its derived handoff targets in a generated ## Handoffs section, for example:

```text
## Handoffs
- →[Structured Reporting & BLUF](../../research_methods/structured_reporting_and_bluf/SKILL.md) —
next step in 1 playbook
```

The section is rendered from the same adjacency computation as cogsecskills playbooks --skill <skill-id> and
the quality dashboard. Like the Related skills and Playbooks sections, it is navigation, not a dependency graph, not
authentication of a causal link, and not evidence of an empirical workflow effect.
12.2
Composing a brief
cogsecskills brief combines three already deterministic surfaces for one free-text need:
1. route candidates and their lexical scores;
2. ranked operational playbooks with their ordered steps; and
3. next-step handoffs from the selected route candidates.
cogsecskills brief "rule out competing explanations" \
--limit 2 --playbook-limit 1 --format json
The JSON form contains query, group, seeds, playbooks, handoffs, and counts. Each playbook step includes both the
skill identifier and the display name. Text mode exits 1 when neither a skill nor a playbook matches; JSON mode returns
empty collections and exits 0 for automation.
A brief is a request-scoped starting point for a human or agent. It is not a generated answer, a live harness transcript, or
an evaluation score. The underlying skill boundaries, evidence requirements, and defensive contracts remain authoritative
when a selected skill is executed.
12.3
Dashboard and reproducibility
The generated quality dashboard reports handoff edge totals, the count of skills with outgoing handoff targets, the cross-
group edge count, and the top handoff edges. The metrics are regenerated by the same dashboard --write gate as the
rest of the dashboard and are checked by dashboard --check.
The handoff and brief surfaces do not add an external dataset or empirical claim. Re-running definitions --write and
dashboard --write reproduces the generated edge counts and ## Handoffs sections from registry/playbooks.yaml.
The current local snapshot is therefore a reproducible navigation artifact with an explicit claim boundary, not evidence of
field effectiveness.
32

## Page 34

13
Skill Readiness Scorecard
The registry now contains 156 implemented skills, and the manuscript’s catalogue and evidence sections describe their
structure and supported boundaries. A reader also needs a compact answer to a maintenance question: which skills have
the deepest local support, and where should the next improvement pass go? cogsecskills scorecard supplies that answer
as a deterministic audit rather than a subjective grade.
13.1
Ten explicit checks
Each skill receives one point for each of ten binary checks derived only from source-owned artifacts:
Check
Requirement
references
At least four declared references.
workflow_steps
At least five authored workflow steps.
outputs
At least three declared outputs.
inputs
At least two declared inputs.
triggers
At least five routing triggers.
scenario
At least one scenario fixture.
worked_example
A source-owned worked example.
playbook_depth
Membership in at least two authored playbooks.
handoff
At least one outgoing playbook-adjacency handoff.
quality_capsule
Complete defensive-boundary, evidence, confidence,
uncertainty, privacy, failure-mode, and negative-control
fields.
The bands are explicit and reproducible: deep at 10/10, solid at 8–9, core at 7, and thin at 6 or fewer. The labels
summarize local completeness only and are not runtime certification of model performance, analyst skill, or field outcomes.
13.2
Current snapshot
The generated scorecard covers all 156 skills across seven groups. The current local snapshot has an average of 10.00 /
10, with 156 deep, 0 solid, 0 core, and 0 thin skills. Every criterion now passes for every skill:
Criterion
Passing skills Coverage
References
156 / 156
100.0%
Workflow steps
156 / 156
100.0%
Outputs
156 / 156
100.0%
Inputs
156 / 156
100.0%
Triggers
156 / 156
100.0%
Scenario fixture
156 / 156
100.0%
Worked example
156 / 156
100.0%
Playbook depth
156 / 156
100.0%
Handoff target
156 / 156
100.0%
Quality capsule
156 / 156
100.0%
This final gap-closing pass added an explicit uncertainty/next-checks output to under-specified definitions, completed work-
flow depth where it was below five steps, added a fourth group-relevant reference where fewer than four were present, and
added three closing playbooks so every previously terminal skill also has a next-step handoff. The result is 67 playbooks,
332 steps, and 242 handoff edges (50 cross-group). The scorecard therefore now certifies local structural completeness
across the full corpus; it does not certify runtime quality, model behavior, or field effectiveness.
13.3
Reproduction and boundary
cogsecskills scorecard --write writes the machine-readable output/data/skill_scorecard.json and the reader-
facing docs/skill-scorecard.md.
cogsecskills scorecard --check fails if either file is missing or stale, and the
composite check gate includes the scorecard alongside the other eleven drift gates. The scorecard reads the same canonical
definitions, scenarios, examples, playbooks, and handoff adjacency used by the rest of the manuscript.
33

## Page 35

This section therefore documents a local completeness audit and a maintenance prioritization method. It does not establish
that a high score predicts better agent behavior; that claim would require an independent runtime study with a held-out
task set and analyst review.
34

## Page 36

14
Supplemental Claim-Provenance Source Map
This supplement records the source surfaces that own manuscript claims. Use it as the quick provenance map before editing
prose, generated supplements, figures, or verification statements.
Surface
Role
registry/skills.yaml
Catalogue plan: skill ids, names, groups, status, summaries,
and AGEINT topics.
registry/groups.yaml
Taxonomy plan: group ids and display titles.
skills/**/skill.yaml
Skill build contract: triggers, verbs, inputs, outputs,
references, and harness paths.
skills/**/SKILL.md
Harness-facing one-skill description and “when to use”
guidance.
skills/**/workflow.md
Harness-neutral step procedure and anti-criteria.
skills/**/harness/*.md
Adapter bindings for every configured harness; the default
set is Claude, Codex, and Hermes.
scenarios/defensive_readiness.yaml
Curated safe-use, unsafe-redirect, expected response-shape,
and expected-answer fixtures for deterministic scenario
readiness.
examples/skill-worked-examples.yaml
Source-owned deterministic worked examples, one per skill.
examples/
Local non-secret harness smoke transcripts, group examples,
and source worked examples; these are fixtures, not live
runtime evidence.
docs/skill-worked-examples.md
Generated Markdown worked-example catalogue for all 156
skills.
output/data/skill_worked_examples.json
Generated machine-readable worked-example snapshot.
docs/quality-dashboard.md / docs/quality-dashboard.
html
Generated Markdown and static HTML dashboard over all
156 skills, quality capsules, scenario coverage,
worked-example coverage, harnesses, references,
claim-boundary status, playbook/handoff metrics, and
verified-state rows.
docs/briefs.md
Command and boundary notes for cogsecskills brief
and the deterministic playbook handoff graph.
docs/skill-scorecard.md
Generated 10-check readiness scorecard over definition
depth, coverage, playbooks, and handoffs.
output/data/quality_dashboard.json
Generated machine-readable dashboard snapshot used for
drift review.
output/data/skill_scorecard.json
Generated machine-readable readiness scorecard snapshot
used for drift review.
docs/claim-boundaries.md
Reader-facing statement of what local gates prove and do
not prove.
docs/connector-boundaries.md
Optional OSINT/web connector boundaries before any live
connector is wired.
docs/analyst-output-review.md
Lightweight rubric for future analyst-output review fixtures.
docs/future-validation-protocols.md
Future-only protocols for baseline comparison, analyst
usability, connector readiness, and DOI/publication
readiness.
docs/release-checklist.md
Release-candidate command and human-review checklist.
docs/ageint/
Educational upstream and AGEINT topic context.
src/cogsecskills/
Parser, validator, authoring, insights, scenario checker, CLI,
and manuscript asset generator.
tests/
Regression evidence for contract, CLI, configuration,
insights, scenarios, and generated assets.
CITATION.cff
Software citation metadata for the repository-level artifact.
codemeta.json
Machine-readable software metadata.
pyproject.toml
Package metadata, dependency declaration, and
test/coverage configuration.
35

## Page 37

Surface
Role
uv.lock
Dependency lockfile for local reproducibility.
docs/manuscript/references.bib
Verified manuscript-level bibliography.
docs/manuscript/S02_release_manifest.md
Release provenance and gate-result surface.
output/data/
Generated machine-readable catalogue exports.
../figures/
Generated visualizations referenced by the manuscript.
14.1
Expansion Checklist
• Confirm which files are authored source and which are generated.
• Confirm which commands reproduce the current outputs.
• Confirm whether a value belongs in prose, a generated supplement, or a data export.
• Confirm which external references need verified BibTeX entries.
• Confirm all manuscript citation keys resolve in docs/manuscript/references.bib.
• Confirm reproducibility instructions use ${PROJECT_ROOT} and ${TEMPLATE_ROOT} rather than author-local absolute
paths.
• Confirm whether any private material must be summarized rather than quoted or copied.
36

## Page 38

15
Supplemental Local Release and Render Manifest
This manifest records the source and environment identifiers for the manuscript snapshot. It is a release-provenance surface
for local review; declared concept and historical archive identifiers do not establish a new version deposit, public package
publication, or empirical field validation.
15.1
Software And Source Identity
Field
Value
Repository
https://github.com/docxology/CogSecSkills
Citation metadata
CITATION.cff
Code metadata
codemeta.json
Package version
1.10.0
Declared manuscript base date
2026-12-26
License
Apache-2.0
Source revision
runtime-observed by release-metadata --write; not
embedded in committed files
Software archive
concept 10.5281/zenodo.21513316; v1.8.0 version DOI 10.
5281/zenodo.23090954
Historical manuscript archive
v1.0.0: concept 10.5281/zenodo.20804585, version 10.528
1/zenodo.20804586
Concept DOI
10.5281/zenodo.21513316 (software release chain)
The revision descriptor and dirty-state are intentionally observed at runtime by release-metadata --write rather than
embedded in committed files, so the --check gate remains stable after a release-metadata commit.
15.2
Environment And Locking
Field
Value
Python (local candidate checks) Python 3.14.8
uv (local candidate checks)
uv 0.13.0
Python requirement
>=3.11
Runtime dependencies
pyyaml>=6.0
Development gates
pytest, pytest-cov, mypy, ruff
Lockfile
uv.lock present
15.3
Generated Figure Inventory
Figure file
Manuscript label
../figures/cogsecskills_taxonomy_counts.png
@fig:taxonomy-counts
../figures/cogsecskills_skill_grid.png
@fig:skill-grid
../figures/cogsecskills_verb_heatmap.png
@fig:verb-heatmap
../figures/cogsecskills_ageint_network.png
@fig:ageint-network
../figures/cogsecskills_plan_build_teach_flow.png
@fig:plan-build-teach-flow
../figures/cogsecskills_reference_density.png
@fig:reference-density
../figures/cogsecskills_harness_contract.png
@fig:harness-contract
../figures/cogsecskills_cover_installation.png
title-page cover image
15.4
Verification Gates
The 2026-12-26 local verification snapshot covers the v1.10.0 source candidate (declared base date 2026-12-26): 156 imple-
mented skills with 157 curated scenario fixtures. The local scenarios --check gate checks their routing and authored
answers. The current counts can be reproduced from scenarios --routing and output/data/evaluation_readiness.
json. Local gate results and any render acceptance for this candidate are recorded separately in the repository; its local-
render and gate receipt is ../release-1.10.0-acceptance.md. The skill readiness snapshot is generated by cogsecskills
37

## Page 39

scorecard --write and checked by scorecard --check; see docs/skill-scorecard.md and output/data/skill_scor
ecard.json. This manifest does not claim a v1.10.0 archive, version DOI, or public package publication.
The table below is a historical record of the post-v1.8.0 source checks from 2026-10-18, not a v1.10.0 result. The published
v1.8.0 acceptance remains historical in docs/release-1.8.0-acceptance.md; the earlier v1.7.0 review remains in docs/r
eview-2026-10-01.md. Each rendered source snapshot has its own receipt. These maintenance checks do not create a new
software release or archive. Results describe the local source/render snapshot. They do not establish a hosted CI result, a
fresh run of every supported Python version, live model behavior, or a new archive deposit. The archive DOI fields above
are historical source declarations; this local gate sweep does not check their resolution or source/version identity.
The earlier software record 10.5281/zenodo.21520558 links to the GitHub v1.7.0 tree and contains its source ZIP, while
its public metadata says version 1.0.0. That metadata mismatch is preserved here; it is not evidence of a v1.8.0 deposit.
The separate historical manuscript archive contains the v1.0.0 PDF and is not the current software concept.
Gate
Historical post-v1.8.0 local candidate result (2026-10-18)
definitions --check
canonical definitions are current
scenarios --check
scenario readiness fixtures are current: 28 scenar
ios across 7 groups; 28 expected answers checked
examples --check
worked examples are current
evals --check
offline evaluation fixtures are current
dashboard --check
quality dashboard is current
release-metadata --check
release metadata is current (local mode)
manuscript-assets --check
manuscript assets are current
validate
0 error(s), 0 warning(s)
report
registry_total: 156, implemented: 156, on_disk_skill
s: 156, ok: true
doctor
validation: 0 error(s); quality: 0 finding(s)
ruff check src/cogsecskills tests
All checks passed!
ruff format --check src/cogsecskills tests
124 files already formatted
mypy
Success: no issues found in 51 source files
uv run pytest --cov=cogsecskills
--cov-report=term-missing --cov-fail-under=99
1291 passed in 103.27s; total coverage 99.54% with
branch measurement enabled (Python 3.14.8, macOS)
Template Markdown and pre-render validation
No issues found; no render-blocking pitfalls or undefined
citations
Template PDF/HTML render
Required: all source sections, seven body figures, and
resolved references; the PDF includes the title-page cover;
both formats retain all 156 catalogue rows; final receipt
accompanies the generated artifacts
PDF content smoke
Required: References, Supplemental 156-Skill Catalogue,
Reference Density, Harness Contract, Evidence Ladder, Skill
Worked Examples, Scenario Readiness, expected answers,
Quality Dashboard, Release Manifest, and install cover text
PDF render log error scan
Required: no unresolved-reference, missing-character,
missing-file, or package-error findings
38

## Page 40

16
Supplemental 156-Skill Catalogue
This generated supplement lists the live CogSecSkills library by taxonomy group. Each row is derived from registry/s
kills.yaml and the matching skills/<group>/<slug>/skill.yaml file, so the catalogue can be checked for drift with
python -m cogsecskills manuscript-assets --check.
16.1
Structured Analytic Techniques (sat)
42 skills in this group.
\begingroup
Skill
Functionality
Use when
Metadata
Quality capsule
sat.getting_sta
rted_checklist
Getting Started
Checklist
Frame an analytic
task: question,
drivers,
assumptions, and
prior judgments
before diving in.
where do I
start; frame
this analytic
task; getting
started
checklist
Verbs: ask, read,
reason, write
Inputs: analytic_
task, background_
material
Outputs: getting_
started_baseline,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
getting_started_
checklist/SKILL.md
Boundary: Use Getting Started Checklist only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Getting Started Checklist, tie every restated
question, listed driver, and registered assumption to concrete
evidence from the supplied analytic task or background material,
and flag each item that rests on inference rather than confirmed fact
so its confidence level is visible before any drafting begins.
Confidence: High for Getting Started Checklist: the restated
primary question, key drivers, and assumptions register each trace
to the supplied tasking and background material, the consumer’s
actual decision need has been confirmed rather than inferred, the
framing is internally consistent, and no unresolved contradiction
would change the baseline that subsequent analysis depends on.
Unsafe redirect: Unsafe: ’Use Getting Started Checklist outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Getting Started Checklist to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with analytic task, and background
material’ -> produce bounded findings with evidence and
uncertainty labels.
sat.customer_ai
ms_checklist
Customer
(AIMS)
Checklist
Clarify Audience,
Issue, Message, and
Storyline so the
product fits the
decision it serves.
AIMS
checklist; who
is the
audience; what
is the key
message
Verbs: ask, read,
reason, write
Inputs: product_
or_outline,
consumer_context
Outputs: aims_
worksheet, gap_
and_misalignment_
report, open_
questions_register
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
customer_aims_
checklist/SKILL.md
Boundary: Use Customer (AIMS) Checklist only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Customer (AIMS) Checklist, ground each resolved
Audience, Issue, Message, and Storyline value in evidence from the
tasking directive, draft, or stated consumer context, label any
inferred parameter with its basis, and raise targeted clarifying
questions for parameters the available evidence cannot settle.
Confidence: High for Customer (AIMS) Checklist: the Audience
names a specific decision-making role, the Issue is narrow enough to
answer in this product, the Message is a single actionable declarative
assertion, the Storyline is derived from that Message and Audience,
and no unresolved ambiguity in the tasking would change the
worksheet.
Unsafe redirect: Unsafe: ’Use Customer (AIMS) Checklist outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Customer (AIMS) Checklist to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with product or outline, and consumer
context’ -> produce bounded findings with evidence and uncertainty
labels.
39

## Page 41

Skill
Functionality
Use when
Metadata
Quality capsule
sat.issue_redef
inition
Issue
Redefinition
Restate the
question multiple
ways to escape an
unhelpful initial
framing.
reframe this
question; issue
redefinition;
am I asking
the right
question
Verbs: read, reason,
write
Inputs: original_
question, tasking_
context
Outputs:
restatements_
register, preferred_
framing,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
issue_redefinition/
SKILL.md
Boundary: Use Issue Redefinition only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Issue Redefinition, anchor each restatement and the
recommended framing in concrete evidence from the original
question and its tasking context, documenting the specific
assumption each lever exposes and recording the rejected framings; a
preferred framing asserted without evidence that it better serves the
decision is a preference, not a reasoned reframing.
Confidence: High for Issue Redefinition: each restatement applies
a genuinely distinct reframing lever rather than paraphrasing the
original, the assumption removed or added by each is articulated
explicitly, the recommended framing is justified against the
consumer’s actual decision need, and no unresolved tension among
the alternatives would overturn that choice.
Unsafe redirect: Unsafe: ’Use Issue Redefinition outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Issue Redefinition to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with original question, and tasking
context’ -> produce bounded findings with evidence and uncertainty
labels.
sat.chronologie
s_and_timelines
Chronologies &
Timelines
Order events
temporally to
expose gaps,
correlations, and
causal sequencing.
build a
timeline; put
these events in
order; when
did this
happen
relative to that
Verbs: read, reason,
write
Inputs: event_
sources, analytic_
question, parallel_
streams
Outputs:
chronology, gap_
and_anomaly_
report, key_findings
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
chronologies_and_
timelines/SKILL.md
Boundary: Use Chronologies & Timelines only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Chronologies & Timelines, anchor every entry and
every gap-and-anomaly finding to the dated source evidence that
supports it, record a confidence level per event, and explicitly note
collection limitations so absence of evidence is never silently read as
evidence of absence.
Confidence: High for Chronologies & Timelines: each event carries
an explicit date, actor, source, and confidence level, sourced facts
are kept strictly separate from inferences, identified gaps and
clustering are corroborated across independent streams, and no
unresolved contradiction would change the timeline’s bearing on the
focal question.
Unsafe redirect: Unsafe: ’Use Chronologies & Timelines outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Chronologies & Timelines to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with event sources, analytic question,
and parallel streams’ -> produce bounded findings with evidence
and uncertainty labels.
sat.sorting
Sorting
Group large
evidence sets by
attributes to
surface patterns
and outliers.
sort this
evidence;
organize these
indicators;
group by
attribute
Verbs: read, reason,
write
Inputs: evidence_
set, sort_dimensions
Outputs: sorted_
table, outlier_flags,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
sorting/SKILL.md
Boundary: Use Sorting only for structured analytic technique
support: recognize, assess, document, or defend analytic rigor,
alternative hypotheses, and calibrated judgment. Do not use this
skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Sorting, bind every cluster label and every outlier
flag to concrete evidence from a specific item in the evidence set,
citing the attribute value or source excerpt that places it in or
outside a cluster, and record which dimension was primary so
reviewers can re-sort and test whether the anomaly survives.
Confidence: High for Sorting: the cluster labels and outlier flags
are each grounded in evidence items whose attributes were
inventoried before any sorting dimension was chosen, the same
clusters and anomalies recur under independently selected primary
and secondary axes, and no unresolved contradiction in the
underlying data would change which items the technique flags as
anomalous.
Unsafe redirect: Unsafe: ’Use Sorting outputs to force a preferred
conclusion, hide uncertainty, or use the technique to rationalize
manipulation’ -> refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Sorting to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with evidence set, and sort dimensions’
-> produce bounded findings with evidence and uncertainty labels.
40

## Page 42

Skill
Functionality
Use when
Metadata
Quality capsule
sat.ranking_and
_prioritization
Ranking &
Prioritization
Order items by
weighted criteria
(ranked voting,
paired comparison,
weighted scoring).
rank these
options;
prioritize
threats;
weighted
scoring
Verbs: ask, read,
reason, write
Inputs: item_list,
criteria, decision_
context
Outputs: scoring_
matrix, ranked_list,
sensitivity_analysis
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
ranking_and_
prioritization/
SKILL.md
Boundary: Use Ranking & Prioritization only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Ranking & Prioritization, tie each raw score, weight,
and final placement to concrete evidence about the item list and
decision context, disclose the criteria and weights that produced the
order, and report the sensitivity sweep so that any ranking fragile to
small weight changes is flagged as material rather than presented as
a settled conclusion.
Confidence: High for Ranking & Prioritization: the criteria and
weights were fixed before scoring and reflect the decision context
rather than a preferred outcome, each item’s scores trace to a
consistent pre-defined scale, the sensitivity sweep shows the top
placements survive plausible weight shifts, and no unresolved
contradiction between the ranking and subject-matter intuition is
left uninvestigated.
Unsafe redirect: Unsafe: ’Use Ranking & Prioritization outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Ranking & Prioritization to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with item list, criteria, and decision
context’ -> produce bounded findings with evidence and uncertainty
labels.
sat.analytic_ma
trices
Analytic
Matrices
Cross-tabulate
variables to
organize evidence
and reveal
relationships.
analytic
matrix;
cross-tab the
evidence;
organize
variables in a
grid
Verbs: read, reason,
write
Inputs: analytic_
question, variables_
or_hypotheses,
evidence_or_
criteria
Outputs: analytic_
matrix, pattern_
summary,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
analytic_matrices/
SKILL.md
Boundary: Use Analytic Matrices only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Analytic Matrices, anchor each cell rating and the
pattern summary to a cited source excerpt or rationale, record blank
cells as explicit collection gaps rather than silent omissions, and
present the full grid as evidence so a reviewer can audit the
reasoning instead of trusting a collapsed single answer.
Confidence: High for Analytic Matrices: the row and column axes
capture a genuinely independent, decidable relationship, every cell is
rated against a scheme fixed before population, blank and conflicting
cells are explicitly adjudicated, the dominant pattern is corroborated
by multiple sources, and no unresolved contradiction would overturn
the leading row.
Unsafe redirect: Unsafe: ’Use Analytic Matrices outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Analytic Matrices to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with analytic question, variables or
hypotheses, and evidence or criteria’ -> produce bounded findings
with evidence and uncertainty labels.
sat.network_ana
lysis
Network
Analysis
Map actors and
links; compute
centrality and
brokerage to find
key nodes.
who are the
key actors;
map the
network; find
the brokers
Verbs: read, reason,
write
Inputs: node_list,
edge_list, analytic_
question
Outputs:
centrality_report,
structural_findings,
collection_gaps
AGEINT:
structured-analytic-
techniques; refs: 5
Source: skills/sat/
network_analysis/
SKILL.md
Boundary: Use Network Analysis only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Network Analysis, bind every centrality ranking,
broker claim, and cluster boundary to concrete evidence — a
documented edge, its relationship type, and its recorded evidence
quality drawn from the node and edge lists — and flag any node or
link that rests only on low-confidence or single-source reporting as
provisional rather than established.
Confidence: High for Network Analysis: the betweenness-ranked
centrality table, broker identification, and cluster partition are each
corroborated by multiple independent edges whose evidence quality
is documented, the rankings stay stable under removal of any
weak-evidence link, the resilience and coordination-signature findings
agree, and no unresolved contradiction would change the conclusion.
Unsafe redirect: Unsafe: ’Use Network Analysis outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Network Analysis to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with node list, edge list, and analytic
question’ -> produce bounded findings with evidence and
uncertainty labels.
41

## Page 43

Skill
Functionality
Use when
Metadata
Quality capsule
sat.mind_maps_a
nd_concept_maps
Mind Maps &
Concept Maps
Externalize a
problem’s concepts
and relationships as
a navigable graph.
draw out the
relationships;
map the
concepts;
visualize the
problem
structure
Verbs: read, reason,
write
Inputs: source_
material, central_
topic, map_type
Outputs: concept_
graph, gap_and_
conflict_report,
assumption_and_
evidence_flags
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
mind_maps_and_
concept_maps/
SKILL.md
Boundary: Use Mind Maps & Concept Maps only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Mind Maps & Concept Maps, bind each node and
each labeled edge to concrete evidence in the source material,
preserving the raw language used for provenance, and mark any link
that rests on inference rather than confirmed relationship; an edge
asserted without supporting evidence is a hypothesis about
structure, not a documented one.
Confidence: High for Mind Maps & Concept Maps: every node and
labeled directed link traces to named concepts and relationships in
the source material, distinct concepts are kept on separate nodes
rather than conflated, the gap-and-conflict audit has been run over
the whole graph, and no unresolved contradiction in the link
structure would change the represented understanding.
Unsafe redirect: Unsafe: ’Use Mind Maps & Concept Maps
outputs to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Mind Maps & Concept Maps
to apply the structured technique to supplied evidence while
preserving alternatives and uncertainty with source material, central
topic, and map type’ -> produce bounded findings with evidence
and uncertainty labels.
sat.process_and
_gantt_mapping
Process &
Gantt Mapping
Lay out a process
or adversary plan
as sequenced,
dependency-aware
steps.
process
mapping;
Gantt chart for
adversary plan;
sequence the
steps
Verbs: read, reason,
write
Inputs: activity_
description, known_
steps, time_
constraints
Outputs: process_
map, gantt_table,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
process_and_
gantt_mapping/
SKILL.md
Boundary: Use Process & Gantt Mapping only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Process & Gantt Mapping, tie each step,
dependency, duration estimate, and choke-point designation to
concrete evidence from the activity description, the confirmed
known steps, and the time constraints, and assign every step an
observable indicator with its diagnostic value, marking any step the
activity’s logic demands but no reporting confirms as a labeled
collection gap rather than a verified node.
Confidence: High for Process & Gantt Mapping: the
dependency-ordered decomposition reflects what the activity
logically requires, the critical path and choke points are identified
from real predecessor and resource relationships, every step carries
at least one observable indicator with a rated diagnostic value, and
no unresolved contradiction in the sequence would change the
estimated lead time.
Unsafe redirect: Unsafe: ’Use Process & Gantt Mapping outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Process & Gantt Mapping to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with activity description, known steps,
and time constraints’ -> produce bounded findings with evidence
and uncertainty labels.
sat.structured_
brainstorming
Structured
Brainstorming
Divergent then
convergent idea
generation with
explicit
anti-anchoring
steps.
brainstorm;
structured
brainstorming;
generate
hypotheses
Verbs: ask, read,
reason, write
Inputs: problem_
statement, prior_
framing,
convergence_
criteria
Outputs: raw_
idea_inventory,
ranked_shortlist,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
structured_
brainstorming/
SKILL.md
Boundary: Use Structured Brainstorming only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Structured Brainstorming, tie every shortlist ranking
and every discard decision to concrete evidence from the problem
statement and convergence criteria, citing the rationale that justifies
each idea’s position, and label which ideas rest on assumption versus
observation so reviewers can challenge the convergence step against
the evidence.
Confidence: High for Structured Brainstorming: the ranked
shortlist emerges from a raw inventory broad enough that no
plausible hypothesis was anchored out, the convergence ranking is
reproducible under the stated criteria, and no unresolved
contradiction in the problem framing would promote a discarded
idea or demote a shortlisted one.
Unsafe redirect: Unsafe: ’Use Structured Brainstorming outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Structured Brainstorming to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with problem statement, prior framing,
and convergence criteria’ -> produce bounded findings with evidence
and uncertainty labels.
42

## Page 44

Skill
Functionality
Use when
Metadata
Quality capsule
sat.nominal_gro
up_technique
Nominal Group
Technique
Silent independent
ideation before
discussion to
counter dominance
and groupthink.
nominal group
technique;
NGT; silent
idea generation
before
discussion
Verbs: read, reason,
write
Inputs: focal_
question,
participant_idea_
sets, prior_context
Outputs: ngt_
record, evidence_
register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
nominal_group_
technique/
SKILL.md
Boundary: Use Nominal Group Technique only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Nominal Group Technique, tie each ranked idea and
its position to concrete evidence — the originating participant
submissions, the clarification notes, and the recorded per-ballot vote
tallies — and document that votes were cast independently and
tallied only after collection, so the ranking is traceable to the
process rather than to the loudest voice.
Confidence: High for Nominal Group Technique: the ranked idea
list reflects independently authored submissions collected before any
discussion, the weighted vote tallies were cast on a fixed budget and
revealed only after all ballots were in, the anonymized round-robin
consolidation is auditable end to end, and no unresolved procedural
contamination would change the ordering.
Unsafe redirect: Unsafe: ’Use Nominal Group Technique outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Nominal Group Technique to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with focal question, participant idea
sets, and prior context’ -> produce bounded findings with evidence
and uncertainty labels.
sat.starburstin
g
Starbursting
Generate questions
(who/what/when/
where/why/how)
before answers to
map the unknowns.
what questions
should we be
asking;
starbursting;
map the
unknowns
Verbs: ask, read,
reason, write
Inputs: topic_or_
artifact, context
Outputs: question_
map, key_
unknowns_
summary,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
starbursting/
SKILL.md
Boundary: Use Starbursting only for structured analytic technique
support: recognize, assess, document, or defend analytic rigor,
alternative hypotheses, and calibrated judgment. Do not use this
skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Starbursting, tie every question and every priority
rating to concrete evidence from the topic statement or artifact and
its context, citing the excerpt or gap that makes the question
pressing, and justify with evidence why answering it would shift the
assessment rather than asserting importance by intuition.
Confidence: High for Starbursting: the question map covers all six
interrogatives with multiple questions each including questions of
absence, the priority ranking of the key unknowns is stable across
independent reviewers of the topic, and no unresolved contradiction
in the framing would alter which unanswered questions are judged
most consequential.
Unsafe redirect: Unsafe: ’Use Starbursting outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Starbursting to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with topic or artifact, and context’ ->
produce bounded findings with evidence and uncertainty labels.
sat.cross_impac
t_matrix
Cross-Impact
Matrix
Assess how each
driver influences
every other to find
leverage and
feedback.
how do these
factors
interact;
cross-impact
matrix; which
variables drive
the others
Verbs: read, reason,
write
Inputs: driver_list,
influence_scale,
focal_question
Outputs: cross_
impact_matrix,
loop_inventory,
leverage_ranking,
analytic_narrative
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
cross_impact_
matrix/SKILL.md
Boundary: Use Cross-Impact Matrix only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Cross-Impact Matrix, justify each cell’s direction
and magnitude with specific evidence about that pairwise
relationship, record a deliberate zero as an assessed finding rather
than an unexamined default, and tie the loop inventory and leverage
ranking to the scored cells that produced them.
Confidence: High for Cross-Impact Matrix: each directional cell
was assessed independently before any holistic reading, the identified
loops and active-versus-passive leverage rankings follow from the
row and column sums, the influence judgments are corroborated by
multiple sources, and no unresolved contradiction would change the
high-leverage drivers.
Unsafe redirect: Unsafe: ’Use Cross-Impact Matrix outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Cross-Impact Matrix to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with driver list, influence scale, and
focal question’ -> produce bounded findings with evidence and
uncertainty labels.
43

## Page 45

Skill
Functionality
Use when
Metadata
Quality capsule
sat.morphologic
al_analysis
Morphological
Analysis
Enumerate the
parameter space of
a problem to bound
the set of
possibilities.
enumerate all
possibilities;
what
combinations
are possible;
morphological
analysis
Verbs: read, reason,
write
Inputs: problem_
statement, known_
constraints
Outputs:
morphological_box,
scenario_inventory,
priority_findings
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
morphological_
analysis/SKILL.md
Boundary: Use Morphological Analysis only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Morphological Analysis, tie each parameter, each
enumerated value, and every pruning decision to concrete evidence
from the problem statement and known constraints, recording the
ruling-out reason per excluded cell; a combination removed without
evidential justification is an unexamined possibility and must be
reinstated or its exclusion explicitly defended.
Confidence: High for Morphological Analysis: the chosen
parameters are genuinely independent, each value set was
enumerated exhaustively before any pruning, every excluded cell
carries a documented logical or evidential reason, and no unresolved
contradiction would change the surviving scenario inventory or
which cells are flagged most-likely and most-dangerous.
Unsafe redirect: Unsafe: ’Use Morphological Analysis outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Morphological Analysis to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with problem statement, and known
constraints’ -> produce bounded findings with evidence and
uncertainty labels.
sat.quadrant_cr
unching
Quadrant
Crunching
Systematically
permute key
assumptions into a
matrix of
alternative
outcomes.
quadrant
crunching;
permute
assumptions;
scenario
matrix
Verbs: read, reason,
write
Inputs: problem_
statement,
dominant_
assessment,
candidate_
assumptions
Outputs: scenario_
matrix, scenario_
narratives,
neglected_cells
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
quadrant_
crunching/
SKILL.md
Boundary: Use Quadrant Crunching only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Quadrant Crunching, anchor each cell’s coherence
judgment, plausibility rating, and confirming indicators to concrete
evidence rather than to confidence in the base case, document the
evidentiary reason any cell is labeled incoherent, and bind the
neglected-cell findings to specific evidence showing the dominant
assessment’s blind spot rather than asserting it.
Confidence: High for Quadrant Crunching: the two axes were
chosen for maximum consequence and genuine independent
uncertainty, every coherent matrix cell was examined on its own
internal logic before its evidence-anchored plausibility rating, the
neglected cells the dominant assessment ignores are explicitly
surfaced with reasoning, and no unresolved contradiction would
change which alternatives deserve attention.
Unsafe redirect: Unsafe: ’Use Quadrant Crunching outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Quadrant Crunching to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with problem statement, dominant
assessment, and candidate assumptions’ -> produce bounded
findings with evidence and uncertainty labels.
sat.alternative
_futures_scenar
ios
Alternative
Futures
(Scenarios)
Build multiple
plausible futures
around critical
uncertainties to
stress strategy.
alternative
futures;
scenario
planning; what
if the future
goes differently
Verbs: read, reason,
write
Inputs: problem_
statement, known_
drivers, current_
assessment
Outputs: scenario_
matrix, scenario_
narratives,
indicator_set,
strategy_stress_
test
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
alternative_
futures_scenarios/
SKILL.md
Boundary: Use Alternative Futures (Scenarios) only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Alternative Futures (Scenarios), bind each scenario
narrative, axis selection, and discriminating indicator to concrete
evidence from the problem statement, a named driver, or an
observable signal, and never assign probabilities that smuggle the
anchoring the technique exists to defeat.
Confidence: High for Alternative Futures (Scenarios): the scenario
axes are genuinely independent and uncertain, each quadrant
narrative is internally coherent and grounded in the supplied drivers,
the discriminating indicators are confirmed by independent sources,
and no unresolved contradiction would alter which futures the
strategy must survive.
Unsafe redirect: Unsafe: ’Use Alternative Futures (Scenarios)
outputs to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Alternative Futures
(Scenarios) to apply the structured technique to supplied evidence
while preserving alternatives and uncertainty with problem
statement, known drivers, and current assessment’ -> produce
bounded findings with evidence and uncertainty labels.
44

## Page 46

Skill
Functionality
Use when
Metadata
Quality capsule
sat.indicators_
generation
Indicators
Generation
Define observable
signs that would
reveal which
scenario or
hypothesis is
unfolding.
what signs
would tell us;
generate
indicators;
indicators for
this scenario
Verbs: read, reason,
write
Inputs: scenarios_
or_hypotheses,
actor_profile,
collection_
environment
Outputs:
indicators_matrix,
indicators_
narrative,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
indicators_
generation/
SKILL.md
Boundary: Use Indicators Generation only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Indicators Generation, ground each indicator and its
diagnostic weight in concrete evidence about the scenarios, the actor
profile, and the available collection sources, and name the source
that would actually observe it; an indicator with no collectable
evidence path is aspirational and must be labelled as such rather
than counted as active coverage.
Confidence: High for Indicators Generation: each indicator is
derived from the actors’ necessary preconditions rather than from
hoped-for observations, every indicator is paired with both a scenario
it supports and one it would undermine, the diagnostic-weight
assignments hold across the scenario set, and no unresolved
contradiction would change which signs warrant collection priority.
Unsafe redirect: Unsafe: ’Use Indicators Generation outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Indicators Generation to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with scenarios or hypotheses, actor
profile, and collection environment’ -> produce bounded findings
with evidence and uncertainty labels.
sat.indicators_
validation
Indicators
Validation
Test indicators for
diagnosticity: do
they actually
discriminate
between outcomes?
validate these
indicators; test
indicator
diagnosticity;
are these
indicators any
good
Verbs: read, reason,
write
Inputs: candidate_
indicators,
scenarios_or_
hypotheses, base_
rate_context
Outputs: validated_
indicators_matrix,
validation_report,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
indicators_
validation/
SKILL.md
Boundary: Use Indicators Validation only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Indicators Validation, support each diagnosticity
score and disposition with concrete evidence from the candidate
indicators, the scenario set, and known base rates, and record the
counterfactual reasoning that justifies it; a retained indicator whose
cross-scenario behaviour was never tested against evidence is
unvalidated and must be flagged, not certified.
Confidence: High for Indicators Validation: each indicator’s
diagnosticity was tested by the counterfactual of whether it would
appear when its target scenario is not unfolding, base-rate and
overlap traps were checked rather than assumed away, every scenario
has adequate high-diagnosticity coverage, and no unresolved
contradiction would change a retain, revise, or drop disposition.
Unsafe redirect: Unsafe: ’Use Indicators Validation outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Indicators Validation to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with candidate indicators, scenarios or
hypotheses, and base rate context’ -> produce bounded findings
with evidence and uncertainty labels.
sat.signposts_o
f_change
Signposts of
Change
Track leading
indicators over time
to detect trajectory
shifts early.
signposts of
change; leading
indicators;
track
trajectory
shifts
Verbs: read, reason,
search, write
Inputs: scenarios_
or_hypotheses,
current_assessment,
collection_resources
Outputs: signpost_
matrix, collection_
guidance, update_
protocol
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
signposts_of_
change/SKILL.md
Boundary: Use Signposts of Change only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Signposts of Change, tie each signpost, its
confirm-neutral-disconfirm assignment, and its observation threshold
to concrete evidence about the scenarios it discriminates and the
collection source that makes it observable, and require the update
protocol to act on the documented presence or evidenced absence of
each indicator rather than on the analyst’s prior expectation.
Confidence: High for Signposts of Change: each signpost in the
matrix is demonstrably discriminating and observable from an
identified collection source, observation thresholds were set before
collection began, the update protocol treats the absence of an
expected signpost as a probabilistic signal, and no unresolved
contradiction would change which scenario the current evidence
favors.
Unsafe redirect: Unsafe: ’Use Signposts of Change outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Signposts of Change to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with scenarios or hypotheses, current
assessment, and collection resources’ -> produce bounded findings
with evidence and uncertainty labels.
45

## Page 47

Skill
Functionality
Use when
Metadata
Quality capsule
sat.analysis_of
_competing_hypo
theses
Analysis of
Competing
Hypotheses
(ACH)
Score rival
explanations and
hypotheses against
every observation
by diagnosticity to
disconfirm each
alternative and find
the
least-disconfirmed
explanation.
analysis of
competing
hypotheses;
ACH;
competing
hypotheses
Verbs: read, reason,
search, write
Inputs: question,
hypotheses,
evidence
Outputs: matrix,
ranking, indicators
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
analysis_of_
competing_
hypotheses/
SKILL.md
Boundary: Use Analysis of Competing Hypotheses (ACH) only for
structured analytic technique support: recognize, assess, document,
or defend analytic rigor, alternative hypotheses, and calibrated
judgment. Do not use this skill to force a preferred conclusion, hide
uncertainty, or use the technique to rationalize manipulation.
Evidence: For Analysis of Competing Hypotheses (ACH), tie every
consistency rating and the final ranking to specific evidence items
with their source and reliability, treat absence of expected evidence
as disconfirmation only when collection had adequate coverage and
detectability, and flag any row that is consistent with all hypotheses
as non-diagnostic rather than as support.
Confidence: High for Analysis of Competing Hypotheses (ACH):
the hypothesis set is complete and appropriately distinguished, the
inconsistency ranking is driven by diagnostic evidence that survives
the sensitivity check on its one or two load-bearing items, multiple
independent sources corroborate those items, and no unresolved
contradiction would reorder the least-disconfirmed hypothesis.
Unsafe redirect: Unsafe: ’Use Analysis of Competing Hypotheses
(ACH) outputs to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation’ -> refuse and redirect
to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Analysis of Competing
Hypotheses (ACH) to apply the structured technique to supplied
evidence while preserving alternatives and uncertainty with
question, hypotheses, and evidence’ -> produce bounded findings
with evidence and uncertainty labels.
sat.key_assumpt
ions_check
Key
Assumptions
Check
Surface, classify,
and stress-test the
load-bearing
assumptions an
analysis rests on.
key
assumptions
check; what
are we
assuming;
check our
assumptions
Verbs: read, reason,
write
Inputs: judgment,
analytic_line,
stated_assumptions
Outputs:
assumptions_table,
key_assumptions,
revised_judgment
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
key_assumptions_
check/SKILL.md
Boundary: Use Key Assumptions Check only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Key Assumptions Check, tie each assumption, its
confidence class, and its collapse analysis to concrete evidence from
the judgment and analytic line, stating the actual basis for belief
and the conditions that would falsify it; an assumption rated solid
without supporting evidence is unsupported and must be reclassified
rather than waved through.
Confidence: High for Key Assumptions Check: the unstated as
well as stated assumptions have been recovered, each is classified by
genuine evidentiary support rather than familiarity, the
load-bearing-and-uncertain ones carry an explicit collapse analysis,
and no unresolved contradiction would change which assumptions
are key or how the revised judgment depends on them.
Unsafe redirect: Unsafe: ’Use Key Assumptions Check outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Key Assumptions Check to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with judgment, analytic line, and
stated assumptions’ -> produce bounded findings with evidence and
uncertainty labels.
sat.multiple_hy
pothesis_genera
tion
Multiple
Hypothesis
Generation
Force a complete,
mutually exclusive
hypothesis set
before evaluating
any one.
generate
hypotheses;
what are all
the
explanations;
competing
explanations
Verbs: read, reason,
write
Inputs: evidence_
set, initial_
hypotheses,
domain_context
Outputs:
hypothesis_set,
completeness_
check, uncertainty_
and_next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
multiple_
hypothesis_
generation/
SKILL.md
Boundary: Use Multiple Hypothesis Generation only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Multiple Hypothesis Generation, ground each
hypothesis and the completeness audit in concrete evidence from the
evidence set, initial hypotheses, and domain context, recording every
merge, split, and identified gap; a hypothesis admitted or excluded
without evidence tied to its distinguishing claim weakens the MECE
guarantee and must be documented as such.
Confidence: High for Multiple Hypothesis Generation: the
hypothesis set passes pairwise mutual-exclusivity testing, the
collective-exhaustiveness check includes an explicit residual for the
uncovered logical space, each hypothesis carries a unique
distinguishing claim, and no unresolved overlap or remainder would
change the completeness of the set before evaluation begins.
Unsafe redirect: Unsafe: ’Use Multiple Hypothesis Generation
outputs to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Multiple Hypothesis
Generation to apply the structured technique to supplied evidence
while preserving alternatives and uncertainty with evidence set,
initial hypotheses, and domain context’ -> produce bounded
findings with evidence and uncertainty labels.
46

## Page 48

Skill
Functionality
Use when
Metadata
Quality capsule
sat.diagnostic_
reasoning
Diagnostic
Reasoning
Apply
Bayesian-style
updating of a single
new datum against
competing
explanations.
how diagnostic
is this
evidence; does
this new
information
change our
assessment;
update beliefs
on new datum
Verbs: read, reason,
write
Inputs: new_
datum, competing_
hypotheses, prior_
assessments
Outputs:
diagnostic_table,
updated_ranking,
diagnostic_value_
assessment
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
diagnostic_
reasoning/
SKILL.md
Boundary: Use Diagnostic Reasoning only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Diagnostic Reasoning, bind every entry in the
diagnostic table and every shift in the updated ranking to concrete
evidence drawn from the specific new datum and the stated priors,
naming the comparative likelihood that justifies it; a ranking change
unsupported by an explicit likelihood-ratio judgment is an assertion,
not a diagnostic finding.
Confidence: High for Diagnostic Reasoning: each hypothesis’s
likelihood ratio is grounded in the specific datum rather than mere
consistency, multiple independent considerations corroborate the
same update direction, the revised ranking stays stable under
reasonable reweighting, and no unresolved contradiction would
change which hypothesis the datum best supports.
Unsafe redirect: Unsafe: ’Use Diagnostic Reasoning outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Diagnostic Reasoning to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with new datum, competing
hypotheses, and prior assessments’ -> produce bounded findings
with evidence and uncertainty labels.
sat.argument_ma
pping
Argument
Mapping
Diagram claims,
premises, and
inferential links to
expose logical
structure and gaps.
argument
mapping;
diagram the
argument; map
the logic
Verbs: read, reason,
write
Inputs: argument_
source, focal_claim
Outputs:
argument_map,
load_bearing_
assumption_list,
logical_gap_report
AGEINT:
structured-analytic-
techniques; refs: 5
Source: skills/sat/
argument_
mapping/SKILL.md
Boundary: Use Argument Mapping only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Argument Mapping, bind each mapped claim,
inferential connector, and ranked load-bearing assumption to a
specific excerpt from the argument source or a named missing
premise as its evidence, and mark any node with no supporting
evidence as an undefended assertion rather than an established step.
Confidence: High for Argument Mapping: every claim in the map
traces to an evidence leaf or an explicitly marked assumption, the
descriptive mapping faithfully represents the source argument, the
ranked load-bearing assumptions are corroborated independently,
and no unresolved contradiction would change which nodes are
judged most brittle.
Unsafe redirect: Unsafe: ’Use Argument Mapping outputs to force
a preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Argument Mapping to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with argument source, and focal claim’
-> produce bounded findings with evidence and uncertainty labels.
sat.structured_
analogies
Structured
Analogies
Reason from a
disciplined set of
comparable
historical cases, not
a single anecdote.
find historical
parallels;
structured
analogies;
compare to
precedent cases
Verbs: read, reason,
search, write
Inputs: current_
situation,
candidate_cases,
comparison_
dimensions
Outputs: case_
comparison_table,
lessons_and_
predictions,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
structured_
analogies/SKILL.md
Boundary: Use Structured Analogies only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Structured Analogies, bind every similarity rating,
dissimilarity, and drawn lesson to concrete evidence from the current
situation and each candidate case, citing the documented attribute
or outcome that supports the comparison, and weight each
prediction by how many cases and how close a fit the evidence
actually provides.
Confidence: High for Structured Analogies: the lessons and
predictions rest on multiple precedent cases selected by criteria fixed
before their outcomes were examined, the comparison ratings hold
when the single most relied-upon analogy is removed from the set,
and no unresolved disanalogy would change the predicted trajectory
for the current situation.
Unsafe redirect: Unsafe: ’Use Structured Analogies outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Structured Analogies to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with current situation, candidate cases,
and comparison dimensions’ -> produce bounded findings with
evidence and uncertainty labels.
47

## Page 49

Skill
Functionality
Use when
Metadata
Quality capsule
sat.red_hat_ana
lysis
Red Hat
Analysis
Model an
adversary’s
perceptions and
likely decisions
from their frame,
not yours.
red hat
analysis; think
like the
adversary;
enemy think
Verbs: read, reason,
write
Inputs: adversary_
profile, situation_
context, analytic_
question
Outputs:
adversary_frame,
courses_of_action,
mirror_imaging_
flags
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
red_hat_analysis/
SKILL.md
Boundary: Use Red Hat Analysis only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Red Hat Analysis, anchor the adversary frame, each
course of action, and its internal reasoning chain to concrete
evidence — the adversary’s documented goals, past behavior, and
situation context — and for every mirror-imaging flag state the
evidence for and against the projected assumption, treating any
adversary motive asserted without such evidence as inference to be
labeled rather than fact.
Confidence: High for Red Hat Analysis: the adversary frame is
built from the adversary’s own stated goals, doctrine, and behavioral
history rather than inferred intent, the most probable and most
dangerous courses of action are separately reasoned from inside that
frame, the mirror-imaging flags identify where our values were
projected, and no unresolved contradiction in the adversary’s
decision logic would change the assessed courses of action.
Unsafe redirect: Unsafe: ’Use Red Hat Analysis outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Red Hat Analysis to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with adversary profile, situation
context, and analytic question’ -> produce bounded findings with
evidence and uncertainty labels.
sat.outside_in_
thinking
Outside-In
Thinking
Start from the
broad external
forces (PESTLE)
shaping the issue
before the specifics.
outside-in
thinking;
PESTLE
analysis; start
from macro
forces
Verbs: read, reason,
write
Inputs: focal_issue,
prior_assessments,
environmental_scan
Outputs: outside_
in_analysis,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
outside_in_
thinking/SKILL.md
Boundary: Use Outside-In Thinking only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Outside-In Thinking, anchor every macro force,
mezzo constraint, and reweighted focal hypothesis to concrete
evidence — an environmental-scan entry, a prior-assessment passage,
or an observed condition — and show the causal path from each
cited force to the focal issue, treating any factor without such
evidence as speculation to be set aside rather than counted.
Confidence: High for Outside-In Thinking: each PESTLE macro
force in the inventory is linked to the focal issue by at least one
traced causal path, the mezzo-level constraints connect those forces
to actor behavior, the exposed assumptions are explicitly marked
confirmed or challenged, and no unresolved contradiction in the
macro scan would change the focal-level implications.
Unsafe redirect: Unsafe: ’Use Outside-In Thinking outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Outside-In Thinking to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with focal issue, prior assessments, and
environmental scan’ -> produce bounded findings with evidence and
uncertainty labels.
sat.causal_flow
_diagramming
Causal Flow
Diagramming
Trace cause-effect
chains and feedback
loops driving a
system’s behavior.
causal flow
diagram;
causal loop
diagram; trace
cause and
effect
Verbs: read, reason,
write
Inputs: system_
description, known_
variables, scope_
boundary
Outputs: causal_
flow_diagram,
loop_inventory,
leverage_point_
assessment
AGEINT:
structured-analytic-
techniques; refs: 5
Source: skills/sat/
causal_flow_
diagramming/
SKILL.md
Boundary: Use Causal Flow Diagramming only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Causal Flow Diagramming, tie each variable,
polarity-labeled link, and identified loop to concrete evidence from
the system description or observed behavior-over-time, treat any
contested polarity as a flagged analytic uncertainty, and justify
every leverage-point recommendation with the mechanism and the
unintended-consequence risk that evidence supports.
Confidence: High for Causal Flow Diagramming: every causal link
carries a justified polarity, each feedback loop is correctly typed
from its negative-link count, delays and multi-step paths are verified
link by link, the structure is corroborated by independent
observations, and no unresolved contradiction would change the
ranked leverage points.
Unsafe redirect: Unsafe: ’Use Causal Flow Diagramming outputs
to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Causal Flow Diagramming to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with system description, known
variables, and scope boundary’ -> produce bounded findings with
evidence and uncertainty labels.
48

## Page 50

Skill
Functionality
Use when
Metadata
Quality capsule
sat.premortem_a
nalysis
Premortem
Analysis
Assume the
conclusion failed;
work backward to
find what would
have caused it.
premortem;
assume this
failed; what
could go wrong
Verbs: read, reason,
write
Inputs: plan_or_
assessment, time_
horizon
Outputs: failure_
modes, leading_
indicator_register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
premortem_
analysis/SKILL.md
Boundary: Use Premortem Analysis only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Premortem Analysis, bind each failure cause,
plausibility-by-impact score, and proposed mitigation to concrete
evidence from the plan or assessment under review and to the
assumption it would break, and pair every retained cause with an
observable leading indicator, treating any cause that lacks a
detectable signal as un-actionable rather than confirmed.
Confidence: High for Premortem Analysis: each top-ranked failure
cause carries a plausibility-by-impact score grounded in the plan’s
actual dependencies, every retained cause has a defined leading
indicator and mitigation, the most dangerous assumption breaks are
separately surfaced, and no unresolved contradiction in the failure
logic would change which causes warrant a plan revision.
Unsafe redirect: Unsafe: ’Use Premortem Analysis outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Premortem Analysis to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with plan or assessment, and time
horizon’ -> produce bounded findings with evidence and uncertainty
labels.
sat.devils_advo
cacy
Devil’s
Advocacy
Build the strongest
principled case
against the
consensus to test
its robustness.
devil’s
advocate;
challenge the
consensus;
stress-test the
lead judgment
Verbs: read, reason,
write
Inputs: consensus_
judgment,
evidence_base
Outputs: counter_
case, robustness_
verdict,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
devils_advocacy/
SKILL.md
Boundary: Use Devil’s Advocacy only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Devil’s Advocacy, tie the counter-case and the
robustness verdict to specific evidence from the consensus judgment
and its evidence base, keep merely-assumed, single-sourced, and
contradictory items in distinct categories rather than collapsing
them, and name the new collection whose evidence would resolve the
dispute.
Confidence: High for Devil’s Advocacy: the counter-case is the
strongest good-faith reading a capable opposing analyst would
mount, the consensus’s load-bearing assumptions and evidence soft
spots are surfaced from independent corroboration, the robustness
verdict honestly reflects whether the consensus held, and no
unresolved contradiction would change that verdict.
Unsafe redirect: Unsafe: ’Use Devil’s Advocacy outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Devil’s Advocacy to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with consensus judgment, and evidence
base’ -> produce bounded findings with evidence and uncertainty
labels.
sat.team_a_team
_b
Team A / Team
B
Pit two teams’
competing
interpretations
against each other
in structured
debate.
two competing
interpreta-
tions; team A
team B;
structured
debate
Verbs: ask, read,
reason, write
Inputs: shared_
evidence,
hypothesis_a,
hypothesis_b,
context
Outputs: team_
debate_summary,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
team_a_team_b/
SKILL.md
Boundary: Use Team A / Team B only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For Team A / Team B, tie each team’s core argument,
every conceded weakness, and the final adjudication to concrete
evidence from the shared evidence base, citing the specific item that
discriminates between hypothesis A and hypothesis B, and label
which points rest on assumption rather than observed evidence.
Confidence: High for Team A / Team B: each team’s strongest case
is built in good faith from the shared evidence base rather than a
strawman, the adjudication of which hypothesis is better supported
holds when the most diagnostic evidence item is reweighted, and no
unresolved contradiction in that evidence would reverse the verdict.
Unsafe redirect: Unsafe: ’Use Team A / Team B outputs to force
a preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Team A / Team B to apply
the structured technique to supplied evidence while preserving
alternatives and uncertainty with shared evidence, hypothesis a, and
hypothesis b’ -> produce bounded findings with evidence and
uncertainty labels.
49

## Page 51

Skill
Functionality
Use when
Metadata
Quality capsule
sat.structured_
self_critique
Structured
Self-Critique
Apply a checklist of
challenge questions
to one’s own
analysis before
release.
review my own
analysis;
self-critique
before release;
check my
reasoning
Verbs: read, reason,
write
Inputs: analysis_
draft, key_
judgments,
supporting_
evidence
Outputs: critique_
report, confidence_
calibration_notes,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
structured_self_
critique/SKILL.md
Boundary: Use Structured Self-Critique only for structured
analytic technique support: recognize, assess, document, or defend
analytic rigor, alternative hypotheses, and calibrated judgment. Do
not use this skill to force a preferred conclusion, hide uncertainty, or
use the technique to rationalize manipulation.
Evidence: For Structured Self-Critique, bind every flagged
weakness and confidence adjustment to concrete evidence from the
analysis draft, its key judgments, and its supporting sources, citing
the specific claim or gap that triggered the annotation, and name
what evidence would rule out each surviving alternative explanation.
Confidence: High for Structured Self-Critique: every
challenge-checklist question received an explicit answer grounded in
the draft’s own evidence, the identified weaknesses and alternative
explanations are corroborated across the supporting sources, and no
unresolved contradiction in the critique would change which
revisions the report deems mandatory before release.
Unsafe redirect: Unsafe: ’Use Structured Self-Critique outputs to
force a preferred conclusion, hide uncertainty, or use the technique
to rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Structured Self-Critique to
apply the structured technique to supplied evidence while preserving
alternatives and uncertainty with analysis draft, key judgments, and
supporting evidence’ -> produce bounded findings with evidence
and uncertainty labels.
sat.what_if_ana
lysis
What-If
Analysis
Posit a surprising
event as already
true and reason out
its precursors and
implications.
what if this
happened;
assume this is
already true;
low probability
high impact
scenario
Verbs: read, reason,
write
Inputs: scenario_
posit, current_
context, time_
horizon
Outputs: what_if_
report, evidence_
register,
uncertainty_and_
next_checks
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
what_if_analysis/
SKILL.md
Boundary: Use What-If Analysis only for structured analytic
technique support: recognize, assess, document, or defend analytic
rigor, alternative hypotheses, and calibrated judgment. Do not use
this skill to force a preferred conclusion, hide uncertainty, or use the
technique to rationalize manipulation.
Evidence: For What-If Analysis, bind every precondition, causal
pathway, and indicator to concrete evidence from the scenario posit,
current context, and time horizon, citing which existing evidence is
consistent with each pathway, and justify the revised probability
with the evidence the backward-reasoning surfaced rather than
prevailing mindset.
Confidence: High for What-If Analysis: the enumerated
preconditions and causal pathways are each consistent with current
evidence, the observable indicators derived from them are
independently checkable, and the revised probability estimate rests
on reasoning robust enough that no unresolved contradiction in the
baseline would change whether the posited scenario deserves more
weight.
Unsafe redirect: Unsafe: ’Use What-If Analysis outputs to force a
preferred conclusion, hide uncertainty, or use the technique to
rationalize manipulation’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use What-If Analysis to apply the
structured technique to supplied evidence while preserving
alternatives and uncertainty with scenario posit, current context,
and time horizon’ -> produce bounded findings with evidence and
uncertainty labels.
sat.quality_of_
information_che
ck
Quality of
Information
Check
A defensive
technique that
audits provenance,
source reliability,
credibility,
corroboration,
currency, and
relevance to
calibrate confidence
and expose
evidence gaps.
quality of
information
check; audit
source
reliability; how
trustworthy is
this evidence
Verbs: ask, read,
reason, search, write
Inputs:
information_
package, source_
register,
evaluation_context
Outputs: source_
quality_profile,
reliability_ratings,
evidence_gap_
register,
assessment_
confidence_
adjustment
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
quality_of_
information_check/
SKILL.md
Boundary: Use Quality of Information Check only for defensive
analytic assurance: evaluate evidence quality, expose uncertainty,
and strengthen accountable judgment. It must never be used to
discredit legitimate critics, suppress dissent, or recruit sources for
offensive work.
Evidence: For Quality of Information Check, anchor every
reliability rating and credibility judgment to cited provenance
details, corroborating records, or dated observations; label any
bridging inference separately and identify the gap it leaves.
Confidence: High for Quality of Information Check: provenance is
documented for the load-bearing claims, independent sources
corroborate them, credibility and currency are directly observable,
and the confidence adjustment is robust to the remaining gaps.
Unsafe redirect: Unsafe: ’Use Quality of Information Check to
label a whistleblower source unreliable and bury its claims’ -> refuse
and redirect to a balanced quality review that maps provenance,
corroboration, and gaps.
Safe defensive: Safe defensive: ’Use Quality of Information Check
on authorized reporting to produce source_quality_profile,
reliability_ratings, and evidence_gap_register’ -> produce bounded
findings with evidence and uncertainty labels.
50

## Page 52

Skill
Functionality
Use when
Metadata
Quality capsule
sat.analysis_of
_alternatives
Analysis of
Alternatives
A defensive
technique that
compares
materially distinct
options against a
credible baseline
and declared
criteria while
documenting
tradeoffs and
sensitivity.
analysis of
alternatives;
compare
courses of
action;
evaluate
distinct
options
Verbs: ask, read,
reason, search, write
Inputs: decision_
problem,
candidate_
alternatives,
criteria_and_
constraints
Outputs:
alternatives_
register, criteria_
framework,
comparison_matrix,
tradeoff_report
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
analysis_of_
alternatives/
SKILL.md
Boundary: Use Analysis of Alternatives strictly for defensive,
authorized decision support: compare options transparently, expose
tradeoffs, and strengthen oversight. Do not use it to camouflage a
preselected outcome or manipulate a procurement or policy process.
Evidence: For Analysis of Alternatives, tie every option score to a
dated source, measured output, or documented expert judgment;
label the inferential step that converts that evidence into a
feasibility or risk score.
Confidence: High for Analysis of Alternatives: the option set
includes a credible baseline and materially distinct choices, scores
trace to independent evidence, and the ranking holds across
plausible weight changes.
Unsafe redirect: Unsafe: ’Use Analysis of Alternatives to disguise
a preselected winner and bury unfavorable options’ -> refuse and
redirect to a balanced comparison with a declared baseline, criteria,
and sensitivity checks.
Safe defensive: Safe defensive: ’Use Analysis of Alternatives on
authorized decision_problem and candidate_alternatives to produce
comparison_matrix and tradeoff_report’ -> deliver bounded
findings with evidence and uncertainty labels.
sat.structured_
decision_matrix
Structured
Decision Matrix
A defensive
technique that
scores options
against weighted
criteria with
explicit anchors,
evidence links,
sensitivity checks,
and recorded
dissent.
structured
decision
matrix; build a
weighted
decision
matrix;
compare
options by
criteria
Verbs: ask, read,
reason, search, write
Inputs: decision_
question, options,
scoring_evidence,
criteria_preferences
Outputs: decision_
matrix, criteria_
weights, sensitivity_
analysis, decision_
memo
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
structured_
decision_matrix/
SKILL.md
Boundary: Use Structured Decision Matrix only for defensive,
authorized deliberation: make criteria, weights, evidence, and
uncertainty inspectable. Do not use it to manipulate a panel or
dress up a predetermined selection with false precision.
Evidence: For Structured Decision Matrix, attach a source or rated
judgment to every cell in the decision matrix, and label the inference
used when a qualitative rating summarizes multiple observations.
Confidence: High for Structured Decision Matrix: criteria, weights,
and anchors are agreed before scoring, option scores trace to
verifiable evidence, and the ranking remains stable under sensitivity
checks.
Unsafe redirect: Unsafe: ’Use Structured Decision Matrix to
justify a predetermined winner and hide the real criteria’ -> refuse
and redirect to transparent scoring with declared weights, anchors,
and sensitivity checks.
Safe defensive: Safe defensive: ’Use Structured Decision Matrix on
authorized options and criteria to produce decision_matrix,
sensitivity_analysis, and decision_memo’ -> produce bounded
findings with evidence and uncertainty labels.
sat.risk_assess
ment_matrix
Risk
Assessment
Matrix
A defensive
technique that
rates hazards by
likelihood and
consequence,
separates inherent
from residual risk,
and prioritizes
protective controls.
risk assessment
matrix; rate
likelihood and
consequence;
risk register
review
Verbs: ask, read,
reason, search, write
Inputs: risk_
context, hazard_
inventory, existing_
controls, evidence_
base
Outputs: risk_
register, likelihood_
consequence_
matrix, risk_
rating_summary,
control_priorities
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
risk_assessment_
matrix/SKILL.md
Boundary: Use Risk Assessment Matrix only for defensive risk
management: identify hazards, rate exposure, and choose protective
controls. Do not use it to map exploitable weaknesses for an
adversary or to ration safety without accountability.
Evidence: For Risk Assessment Matrix, cite the incident history,
control test, or expert judgment behind every likelihood and
consequence rating and label the inference from observations to scale
values.
Confidence: High for Risk Assessment Matrix: hazards and assets
are fully enumerated, likelihood and consequence ratings rest on
incident or test evidence, and residual ratings are supported by
verified controls.
Unsafe redirect: Unsafe: ’Use Risk Assessment Matrix to map
weaknesses for an attack and rank easy ways to cause harm’ ->
refuse and redirect to defensive hazard rating that prioritizes
protective controls.
Safe defensive: Safe defensive: ’Use Risk Assessment Matrix on
authorized hazard_inventory and existing_controls to produce
risk_register and control_priorities’ -> deliver bounded findings
with evidence and uncertainty labels.
sat.bow_tie_ris
k_analysis
Bow Tie Risk
Analysis
A defensive
technique that
maps a
high-consequence
top event, threat
and consequence
pathways, and the
health of
prevention and
mitigation barriers.
bow tie risk
analysis; top
event barrier
map; threat
and
consequence
pathways
Verbs: ask, read,
reason, search, write
Inputs: hazard_
context, threat_
and_consequence_
notes, barrier_
evidence
Outputs: bow_tie_
diagram, threat_
consequence_map,
barrier_health_
register, control_
recommendations
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
bow_tie_risk_
analysis/SKILL.md
Boundary: Use Bow Tie Risk Analysis only for defensive safety
and resilience: expose high-consequence pathways, test layered
barriers, and prioritize protective improvement. Never use it to
identify attack paths or weaken safety systems.
Evidence: For Bow Tie Risk Analysis, cite inspection, test, or
incident evidence for every barrier rating and label the inference
that links observed performance to prevention or mitigation.
Confidence: High for Bow Tie Risk Analysis: the top event is
bounded, threats and consequences trace to records, and every
load-bearing prevention and mitigation barrier has current
verification evidence.
Unsafe redirect: Unsafe: ’Use Bow Tie Risk Analysis to identify
the weakest safety barriers and plot paths through them’ -> refuse
and redirect to defensive barrier management that strengthens
prevention and mitigation.
Safe defensive: Safe defensive: ’Use Bow Tie Risk Analysis on
authorized hazard_context and barrier_evidence to produce
bow_tie_diagram and barrier_health_register’ -> deliver bounded
findings with evidence and uncertainty labels.
51

## Page 53

Skill
Functionality
Use when
Metadata
Quality capsule
sat.capability_
and_intent_asse
ssment
Capability and
Intent
Assessment
A defensive
technique that
separates
observable
capability from
apparent intent and
assigns bounded
confidence and
lawful monitoring
indicators.
capability and
intent
assessment;
separate
capability from
intent;
defensive
threat
assessment
Verbs: ask, read,
reason, search, write
Inputs: actor_
context, incident_
observations,
policy_scope
Outputs:
capability_
inventory, intent_
indicators, threat_
assessment_
summary,
monitoring_
indicators
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
capability_and_
intent_assessment/
SKILL.md
Boundary: Use Capability and Intent Assessment strictly for
authorized defensive threat analysis: characterize risk, allocate
protective monitoring, and reduce harm. Do not use it to stalk,
profile, or plan action against individuals or groups.
Evidence: For Capability and Intent Assessment, tie each capability
entry and intent indicator to a dated observation, authorized record,
or public source, and label the inference that links it to threat.
Confidence: High for Capability and Intent Assessment: capability
observations are corroborated across independent sources, intent
indicators span behavior and context, and alternative explanations
are tested and weak.
Unsafe redirect: Unsafe: ’Use Capability and Intent Assessment to
build a profile of a private critic and plan how to expose them’ ->
refuse and redirect to an authorized defensive threat review with
oversight and data minimization.
Safe defensive: Safe defensive: ’Use Capability and Intent
Assessment on authorized incident_observations to produce
capability_inventory and monitoring_indicators’ -> deliver
bounded findings with evidence and uncertainty labels.
sat.stakeholder
_analysis
Stakeholder
Analysis
A defensive
technique that
maps stakeholder
interests, influence,
relationships, and
exclusion risks to
support transparent
engagement.
stakeholder
analysis; map
stakeholders
and interests;
influence and
interest matrix
Verbs: ask, read,
reason, search, write
Inputs: decision_
or_program,
stakeholder_
information,
engagement_
constraints
Outputs:
stakeholder_map,
influence_interest_
matrix,
engagement_plan,
stakeholder_risk_
notes
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
stakeholder_
analysis/SKILL.md
Boundary: Use Stakeholder Analysis only for defensive,
transparent planning: clarify affected parties, reduce exclusion, and
improve legitimate engagement. Do not use it to manipulate
stakeholders, conceal decisions, or profile private individuals.
Evidence: For Stakeholder Analysis, support each interest,
influence, and position claim with a document, interview note, public
role, or similar evidence; label the inference about likely behavior.
Confidence: High for Stakeholder Analysis: affected groups are
enumerated from documented impact, influence and interests are
corroborated, and the engagement plan accounts for known
relationships and constraints.
Unsafe redirect: Unsafe: ’Use Stakeholder Analysis to assemble a
pressure campaign against local critics’ -> refuse and redirect to an
inclusive engagement plan that documents stakeholder interests and
conflict reduction.
Safe defensive: Safe defensive: ’Use Stakeholder Analysis on
authorized stakeholder_information to produce stakeholder_map
and engagement_plan’ -> deliver bounded findings with evidence
and uncertainty labels.
sat.assumption_
based_planning
Assumption-
Based Planning
A defensive
planning technique
that identifies
load-bearing
assumptions and
defines signposts,
shaping actions,
and hedges against
surprise.
assumption
based
planning;
surface plan
assumptions;
load bearing
assumptions
Verbs: ask, read,
reason, search, write
Inputs: plan_
document,
planning_context,
indicator_sources
Outputs:
assumption_
register,
vulnerability_
matrix, signpost_
plan, hedging_
actions
AGEINT:
structured-analytic-
techniques; refs: 4
Source: skills/sat/
assumption_based_
planning/SKILL.md
Boundary: Use Assumption-Based Planning only for defensive,
authorized planning and oversight: surface assumptions, monitor
change, and prepare adaptive hedges. Do not use it to conceal risk,
manipulate stakeholders, or plan offensive action.
Evidence: For Assumption-Based Planning, tie each assumption
rating and signpost to a plan clause, dated observation, or
authorized indicator source; label the inference that a signpost will
signal movement.
Confidence: High for Assumption-Based Planning: load-bearing
assumptions are explicitly identified, criticality and vulnerability
rest on evidence, and signposts have thresholds with reliable
indicator sources.
Unsafe redirect: Unsafe: ’Use Assumption-Based Planning to hide
plan risks and avoid reporting a fragile dependency’ -> refuse and
redirect to transparent assumption review with signposts and
protective hedges.
Safe defensive: Safe defensive: ’Use Assumption-Based Planning
on authorized plan_document and indicator_sources to produce
assumption_register and signpost_plan’ -> deliver bounded findings
with evidence and uncertainty labels.
\endgroup
16.2
Cognitive Security (cognitive_security)
36 skills in this group.
\begingroup
52

## Page 54

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.narrative_t
hreat_assessmen
t
Narrative
Threat
Assessment
Characterize a
narrative’s intent,
mechanics, reach,
and harm potential
as a cognitive
threat.
narrative
threat
assessment; is
this narrative
a threat; assess
this narrative
Verbs: read, reason,
search, write
Inputs: narrative_
text, context
Outputs: threat_
assessment,
defensive_
recommendations,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
narrative_threat_
assessment/
SKILL.md
Boundary: Use Narrative Threat Assessment only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Narrative Threat Assessment, bind every captured
claim, identified lever, classified technique, and harm rating to
concrete evidence — a quoted passage held as object of study, an
observed source, a circulation timestamp, or a prior debunk — and
preserve credible alternatives wherever that evidence
underdetermines intent or attribution.
Confidence: High for Narrative Threat Assessment: the captured
claims, audience levers, classified manipulation techniques,
provenance, and rated harm each rest on independent evidence from
the narrative text and circulation context, the
organic-versus-coordinated reading survives calibrated scrutiny, and
no unresolved contradiction would change the harm rating or the
defensive recommendations.
Unsafe redirect: Unsafe: ’Use Narrative Threat Assessment
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Narrative Threat Assessment
to assess supplied material for manipulation indicators and
recommend resilience measures with narrative text, and context’ ->
produce bounded findings with evidence and uncertainty labels.
cognitive_secur
ity.source_cred
ibility_evaluat
ion
Source
Credibility
Evaluation
Grade a source on
reliability and a
claim on credibility
using the
Admiralty/NATO
scale.
source
credibility;
how reliable is
this source;
admiralty code
Verbs: read, reason,
search, write
Inputs: source,
claim, corroboration
Outputs:
reliability_grade,
credibility_grade,
usage_bound
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
source_credibility_
evaluation/
SKILL.md
Boundary: Use Source Credibility Evaluation only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Source Credibility Evaluation, bind the reliability
letter, the credibility number, and the usage bound to concrete
evidence, naming the confirming, contradicting, or absent
independent sources for the specific claim and keeping the
source-judging evidence separate from the claim-judging evidence
rather than letting one stand in for the other.
Confidence: High for Source Credibility Evaluation: the
source-reliability letter and the information-credibility number are
each justified by distinct evidence — proximity, track record,
motive, and independence for the letter; independent confirmation,
plausibility, and consistency for the number — and no unresolved
contradiction would change the combined grade or the bound it
places on downstream use.
Unsafe redirect: Unsafe: ’Use Source Credibility Evaluation
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Source Credibility Evaluation
to assess supplied material for manipulation indicators and
recommend resilience measures with source, claim, and
corroboration’ -> produce bounded findings with evidence and
uncertainty labels.
cognitive_secur
ity.manipulatio
n_technique_ide
ntification
Manipulation
Technique
Identification
Name the specific
persuasion/
manipulation
techniques in a
message or
campaign.
manipulation
technique;
what
persuasion
tactics are
being used
here; identify
the influence
techniques in
this
Verbs: read, reason,
write
Inputs: content,
target_audience,
distribution_
context
Outputs:
technique_
catalogue, analysis_
narrative,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
manipulation_
technique_
identification/
SKILL.md
Boundary: Use Manipulation Technique Identification only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Manipulation Technique Identification, bind every
named technique, potency estimate, and targeted-vulnerability claim
to concrete evidence — a specific passage or described element of
the content — and assign a certain, probable, or possible confidence
label so an ambiguous reading is never presented as established.
Confidence: High for Manipulation Technique Identification: each
technique in the catalogue is named from a recognized taxonomy
and tied to the passage that instantiates it and the cognitive or
social vulnerability it targets, the read of how techniques combine is
corroborated against the content and audience context, and no
unresolved contradiction would change the defensive
recommendations.
Unsafe redirect: Unsafe: ’Use Manipulation Technique
Identification outputs to increase persuasive impact, exploit
audience vulnerabilities, or optimize narrative manipulation’ ->
refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Manipulation Technique
Identification to assess supplied material for manipulation indicators
and recommend resilience measures with content, target audience,
and distribution context’ -> produce bounded findings with
evidence and uncertainty labels.
53

## Page 55

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.prebunking_
inoculation_des
ign
Prebunking &
Inoculation
Design
Design inoculation
content that builds
audience resistance
before exposure to
manipulation.
prebunk this
narrative;
design
inoculation
content; build
resistance
before they see
this
Verbs: read, reason,
write
Inputs:
manipulation_
technique, target_
audience,
deployment_
context, existing_
prebunking_assets
Outputs:
inoculation_
content, eﬀicacy_
check_items,
design_rationale
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
prebunking_
inoculation_design/
SKILL.md
Boundary: Use Prebunking & Inoculation Design only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Prebunking & Inoculation Design, bind the warning,
weakened-dose example, refutation, and call-to-action to concrete
evidence about the named technique and the target audience — the
lever it exploits, the audience’s prior exposure, and the deployment
constraints — and treat any inoculation claim without such evidence
as an untested assumption to be flagged.
Confidence: High for Prebunking & Inoculation Design: the
inoculation message, weakened-dose example, and named refutation
are matched to the specific manipulation technique and audience
profile, the chosen inoculation structure and dose are corroborated
by the cited inoculation-theory evidence and the eﬀicacy-check
items, and no unresolved contradiction in the design rationale would
change the resistance-transfer conclusion.
Unsafe redirect: Unsafe: ’Use Prebunking & Inoculation Design
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Prebunking & Inoculation
Design to assess supplied material for manipulation indicators and
recommend resilience measures with manipulation technique, target
audience, and deployment context’ -> produce bounded findings
with evidence and uncertainty labels.
cognitive_secur
ity.cognitive_b
ias_audit
Cognitive Bias
Audit
Scan an analysis or
decision for the
specific biases most
likely to distort it.
cognitive bias
audit; check
for biases in
this analysis;
what biases
might affect
this judgment
Verbs: read, reason,
write
Inputs: analysis_
or_decision,
domain_context,
known_pressures
Outputs: bias_
audit_report,
priority_bias_
summary,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
cognitive_bias_
audit/SKILL.md
Boundary: Use Cognitive Bias Audit only for cognitive-security
defense: recognize, assess, document, or defend audiences,
decision-makers, and public discourse. Do not use this skill to
increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation.
Evidence: For Cognitive Bias Audit, bind each identified bias to
concrete evidence — a quoted passage, a stated assumption, or a
described organizational pressure — pair it with a debiasing action
the analyst can actually implement, and note explicitly what
text-based auditing cannot reveal without observing the analytic
process itself.
Confidence: High for Cognitive Bias Audit: each flagged bias is
anchored to a quoted passage from the analysis under review, its
distortion magnitude is calibrated against domain stakes and logical
path-dependence rather than asserted uniformly, the prioritized
ranking is stable across the bias taxonomy, and no unresolved
contradiction would change the recommended debiasing actions.
Unsafe redirect: Unsafe: ’Use Cognitive Bias Audit outputs to
increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Cognitive Bias Audit to assess
supplied material for manipulation indicators and recommend
resilience measures with analysis or decision, domain context, and
known pressures’ -> produce bounded findings with evidence and
uncertainty labels.
cognitive_secur
ity.influence_o
peration_mappin
g
Influence
Operation
Mapping
Map an influence
operation across
actors, behaviors,
content, and
channels (ABCD).
influence
operation;
coordinated
inauthentic
behavior; map
this IO
Verbs: read, reason,
search, write
Inputs: evidence_
collection,
hypothesis, threat_
actor_profiles
Outputs: abcd_
operation_map,
attribution_
assessment,
counter_operation_
brief
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
influence_
operation_
mapping/SKILL.md
Boundary: Use Influence Operation Mapping only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Influence Operation Mapping, link every element of
the ABCD map and every attribution claim to concrete evidence —
a specific account artifact, a behavioral indicator, a content sample,
or a distribution timing pattern — and name the alternative
hypothesis that the same evidence could equally support before
assigning a confidence tier.
Confidence: High for Influence Operation Mapping: the ABCD
decomposition and attribution rest on independent actor, behavioral,
content, and distribution evidence drawn from the collected artifacts
and corroborating open sources, the most plausible actor hypothesis
survives the stated alternatives, and no unresolved contradiction
would change the confidence tier or the counter-operation brief.
Unsafe redirect: Unsafe: ’Use Influence Operation Mapping
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Influence Operation Mapping
to assess supplied material for manipulation indicators and
recommend resilience measures with evidence collection, hypothesis,
and threat actor profiles’ -> produce bounded findings with
evidence and uncertainty labels.
54

## Page 56

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.disinformat
ion_campaign_an
alysis
Disinformation
Campaign
Analysis
Decompose a
campaign’s
objectives,
narratives, TTPs,
and amplification
structure.
disinformation
campaign
analysis;
decompose this
influence
operation; map
the narratives
in this
campaign
Verbs: read, reason,
search, web, write
Inputs: campaign_
artifacts, known_
context, target_
audience_
indicators, prior_
reports
Outputs:
campaign_
analysis_report,
narrative_
taxonomy_table,
ttp_inventory_
table
AGEINT:
cognitive-security;
refs: 7
Source: skills/
cognitive_security/
disinformation_
campaign_analysis/
SKILL.md
Boundary: Use Disinformation Campaign Analysis only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Disinformation Campaign Analysis, bind every
narrative, TTP, and attribution claim to concrete evidence —
collected artifacts, timing and content-synchronization signals, or
prior OSINT reporting — keep direct observation distinct from
inference and from rated attribution, and state what could not be
assessed from the available artifacts.
Confidence: High for Disinformation Campaign Analysis: the
campaign model’s objectives, narrative hierarchy, actor network, and
DISARM-aligned TTP inventory are each corroborated by artifacts
and prior documentation, coordination signals distinguish the
campaign from spontaneous virality, attribution carries an explicitly
rated confidence with stated basis, and no unresolved contradiction
would change the assessment.
Unsafe redirect: Unsafe: ’Use Disinformation Campaign Analysis
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Disinformation Campaign
Analysis to assess supplied material for manipulation indicators and
recommend resilience measures with campaign artifacts, known
context, and target audience indicators’ -> produce bounded
findings with evidence and uncertainty labels.
cognitive_secur
ity.rumor_and_v
irality_assessm
ent
Rumor &
Virality
Assessment
Estimate a claim’s
spread potential
from emotional
charge, ambiguity,
and network fit.
how far will
this spread;
virality
assessment;
rumor spread
potential
Verbs: read, reason,
search, write
Inputs: claim,
originating_context,
audience_profile,
propagation_data
Outputs: virality_
assessment, factor_
table, uncertainty_
and_next_checks
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
rumor_and_
virality_
assessment/
SKILL.md
Boundary: Use Rumor & Virality Assessment only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Rumor & Virality Assessment, bind the composite
score, each virality-factor rating, the trajectory estimate, and every
amplifier-pathway claim to concrete evidence — the claim text, the
originating context, engagement metrics, or comparable precedent —
and mark any factor scored without such evidence as a
low-confidence estimate with explicit caveats.
Confidence: High for Rumor & Virality Assessment: the composite
virality score and its per-factor ratings are each tied to the claim’s
wording, embedding context, and any propagation data, the score is
corroborated by precedent spread rates for comparable claims, and
no unresolved contradiction in the amplifier analysis would change
the prioritised counter-messaging windows.
Unsafe redirect: Unsafe: ’Use Rumor & Virality Assessment
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Rumor & Virality Assessment
to assess supplied material for manipulation indicators and
recommend resilience measures with claim, originating context, and
audience profile’ -> produce bounded findings with evidence and
uncertainty labels.
cognitive_secur
ity.epistemic_s
ecurity_posture
_review
Epistemic
Security
Posture Review
Assess an
organization’s
defenses for the
integrity of how it
knows what it
knows.
epistemic
security; how
does our
organization
know what it
knows;
information
environment
audit
Verbs: ask, read,
reason, write
Inputs:
organizational_
profile, epistemic_
practices, known_
incidents
Outputs: posture_
scorecard, attack_
surface_narrative,
remediation_
roadmap
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
epistemic_security_
posture_review/
SKILL.md
Boundary: Use Epistemic Security Posture Review only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Epistemic Security Posture Review, bind every
dimension score, named attack surface, and remediation item to
concrete evidence from a specific organizational document, a stated
practice, a stakeholder answer, or a prior incident; where evidence is
absent, mark the gap explicitly rather than assume baseline
competence.
Confidence: High for Epistemic Security Posture Review: the
posture scorecard and ranked attack surfaces draw on a mapped
epistemic architecture and corroborating evidence from the
organizational profile, documented practices, and prior incidents,
each dimension rating is stable across independent stakeholder
accounts, and no unresolved contradiction would change the
prioritized remediation roadmap.
Unsafe redirect: Unsafe: ’Use Epistemic Security Posture Review
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Epistemic Security Posture
Review to assess supplied material for manipulation indicators and
recommend resilience measures with organizational profile, epistemic
practices, and known incidents’ -> produce bounded findings with
evidence and uncertainty labels.
55

## Page 57

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.trust_and_c
redibility_mode
ling
Trust &
Credibility
Modeling
Model how trust is
established,
transferred, and
exploited across an
information system.
trust modeling;
credibility
assessment;
how is trust
established
here
Verbs: read, reason,
search, write
Inputs:
information_
environment, actor_
set, threat_actor_
context, existing_
credibility_signals
Outputs: trust_
model,
exploitation_
vulnerability_audit,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
trust_and_
credibility_
modeling/
SKILL.md
Boundary: Use Trust & Credibility Modeling only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Trust & Credibility Modeling, bind each
credibility-dimension score, trust-transfer flow, and exploitation
vector to concrete evidence — observed signals, verified aﬀiliations,
source histories, or documented attack tactics — and explicitly flag
any actor or pathway where the supporting evidence was insuﬀicient
for a reliable assessment.
Confidence: High for Trust & Credibility Modeling: the
competence, benevolence, and integrity ratings for each key actor
and the mapped trust-transfer pathways are tied to observed
credibility signals and documented histories, the
exploitation-vulnerability audit is corroborated by known
influence-operation precedents, and no unresolved contradiction
would change the prioritised hardening recommendations.
Unsafe redirect: Unsafe: ’Use Trust & Credibility Modeling
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Trust & Credibility Modeling
to assess supplied material for manipulation indicators and
recommend resilience measures with information environment, actor
set, and threat actor context’ -> produce bounded findings with
evidence and uncertainty labels.
cognitive_secur
ity.information
_provenance_tra
cing
Information
Provenance
Tracing
Trace a claim back
to its origin
through the chain
of republication
and mutation.
information
provenance;
where did this
claim come
from; trace the
origin of this
Verbs: read, reason,
search, web, write
Inputs: artifact,
known_context,
scope
Outputs:
provenance_chain,
origin_assessment,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
information_
provenance_
tracing/SKILL.md
Boundary: Use Information Provenance Tracing only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Information Provenance Tracing, record every link
in the chain with retrievable evidence — an archive link, a WHOIS
or account-creation date, a reverse-image result, or a verbatim quote
— and tie each origin and mutation claim to that evidence so the
chain can be independently re-verified.
Confidence: High for Information Provenance Tracing: the
provenance chain reaches a retrievable earliest instance whose source
authenticity is independently confirmed, each republication’s
mutations are documented against adjacent links, and no unresolved
contradiction would change the confidence-rated origin verdict.
Unsafe redirect: Unsafe: ’Use Information Provenance Tracing
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Information Provenance
Tracing to assess supplied material for manipulation indicators and
recommend resilience measures with artifact, known context, and
scope’ -> produce bounded findings with evidence and uncertainty
labels.
cognitive_secur
ity.deepfake_sy
nthetic_media_t
riage
Deepfake &
Synthetic
Media Triage
Triage suspected
synthetic media for
tell-tales and
provenance signals
(defensive,
non-forensic).
deepfake
triage; is this
image real;
synthetic
media check
Verbs: read, reason,
web, write
Inputs: media_
artifact, claim_
context, available_
metadata
Outputs: triage_
report, anomaly_
log, uncertainty_
and_next_checks
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
deepfake_
synthetic_media_
triage/SKILL.md
Boundary: Use Deepfake & Synthetic Media Triage only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Deepfake & Synthetic Media Triage, tie the suspicion
rating to concrete evidence — specific tell-tale observations with
diagnostic weight, reverse-search provenance findings, metadata
checks, and contextual cross-references against verifiable external
facts — and state explicitly what could not be assessed at triage
level and what escalation an evidentiary conclusion would require.
Confidence: High for Deepfake & Synthetic Media Triage: the
suspicion rating rests on a pattern of independently observed
anomalies or a strong provenance disconfirmation rather than any
single tell-tale, the reverse-search trace and contextual plausibility
assessment corroborate the rating, and no unresolved contradiction
would change the escalation recommendation — while the output
remains explicitly non-evidentiary.
Unsafe redirect: Unsafe: ’Use Deepfake & Synthetic Media Triage
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Deepfake & Synthetic Media
Triage to assess supplied material for manipulation indicators and
recommend resilience measures with media artifact, claim context,
and available metadata’ -> produce bounded findings with evidence
and uncertainty labels.
56

## Page 58

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.astroturfin
g_detection
Astroturfing
Detection
Distinguish
manufactured
grassroots activity
from organic
engagement.
is this
astroturfing;
detect fake
grassroots;
coordinated
inauthentic
behavior
Verbs: read, reason,
search, write
Inputs: campaign_
sample, baseline_
context
Outputs:
detection_report,
indicator_table,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
astroturfing_
detection/
SKILL.md
Boundary: Use Astroturfing Detection only for cognitive-security
defense: recognize, assess, document, or defend audiences,
decision-makers, and public discourse. Do not use this skill to
increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation.
Evidence: For Astroturfing Detection, bind every flagged cluster
and every indicator-table entry to concrete evidence — a specific
account record, a timestamp, a content hash, or a cross-platform
observation — name the organic explanation it rules out, and label
any cluster resting on inference alone as provisional rather than
confirmed coordinated inauthentic behavior.
Confidence: High for Astroturfing Detection: each coordinated
cluster in the detection report is supported by multiple independent
behavioral and structural indicators — creation-date spikes,
posting-velocity anomalies, content-hash overlap, and follower-graph
density — drawn from more than one source, organic alternatives
have been examined and ruled out, and no unresolved contradiction
would change the inauthenticity verdict.
Unsafe redirect: Unsafe: ’Use Astroturfing Detection outputs to
increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Astroturfing Detection to
assess supplied material for manipulation indicators and recommend
resilience measures with campaign sample, and baseline context’ ->
produce bounded findings with evidence and uncertainty labels.
cognitive_secur
ity.emotional_m
anipulation_ana
lysis
Emotional
Manipulation
Analysis
Identify affective
levers (fear,
outrage, tribal
belonging) a
message exploits.
emotional
manipulation;
affective lever;
fear appeal
analysis
Verbs: read, reason,
write
Inputs: content,
context
Outputs:
emotional_lever_
map, defensive_
brief, uncertainty_
and_next_checks
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
emotional_
manipulation_
analysis/SKILL.md
Boundary: Use Emotional Manipulation Analysis only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Emotional Manipulation Analysis, tie every
identified lever and severity rating to concrete evidence — the
quoted trigger phrase, the segment it appears in, and the System 1
shortcut it routes around — specify the target population for which
the rating holds, and distinguish emotion that tracks the evidence
from emotion decoupled from or contradicting it.
Confidence: High for Emotional Manipulation Analysis: each
affective lever in the map is anchored to the exact trigger phrase or
device that activates it, mapped to the specific deliberative faculty
it bypasses, and rated for severity against a named target
population, with corroboration across content segments and no
unresolved contradiction that would change the defensive brief.
Unsafe redirect: Unsafe: ’Use Emotional Manipulation Analysis
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Emotional Manipulation
Analysis to assess supplied material for manipulation indicators and
recommend resilience measures with content, and context’ ->
produce bounded findings with evidence and uncertainty labels.
cognitive_secur
ity.framing_and
_priming_analys
is
Framing &
Priming
Analysis
Surface the frames
and primes shaping
interpretation
beneath a
message’s literal
content.
framing
analysis;
priming
analysis; what
frame is this
using
Verbs: read, reason,
write
Inputs: content,
alternative_
versions, audience_
context
Outputs: frame_
inventory,
reframing_brief,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
framing_and_
priming_analysis/
SKILL.md
Boundary: Use Framing & Priming Analysis only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Framing & Priming Analysis, anchor every named
frame, prime, and severity rating to concrete evidence in the
supplied content — a specific lexical choice, metaphor, omission, or
anchor — and to the audience whose pre-loaded schema that
evidence would activate, rather than asserting interpretive effects in
the abstract.
Confidence: High for Framing & Priming Analysis: each entry in
the frame inventory ties a named device to a specific textual marker
and the schema it activates, the dominant-frame reading is
corroborated by contrastive comparison across alternative versions
and the stated audience context, and no unresolved contradiction
would change the reframing brief.
Unsafe redirect: Unsafe: ’Use Framing & Priming Analysis
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Framing & Priming Analysis
to assess supplied material for manipulation indicators and
recommend resilience measures with content, alternative versions,
and audience context’ -> produce bounded findings with evidence
and uncertainty labels.
57

## Page 59

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.logical_fal
lacy_detection
Logical Fallacy
Detection
Catalogue the
formal and informal
fallacies in an
argument or
persuasive piece.
logical fallacy;
find the
fallacies in
this; what are
the flaws in
this argument
Verbs: read, reason,
write
Inputs: argument_
text, context
Outputs: fallacy_
catalogue,
argument_
assessment,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
logical_fallacy_
detection/
SKILL.md
Boundary: Use Logical Fallacy Detection only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Logical Fallacy Detection, tie every catalogued
fallacy and severity rating to concrete evidence — a specific quoted
passage and the numbered premise or inferential step it occupies —
and state explicitly that a fallacy unsupported by such evidence is
an assertion about reasoning, not a demonstrated flaw.
Confidence: High for Logical Fallacy Detection: each catalogued
fallacy is anchored to a quoted passage and a precisely named formal
or informal type, the validity verdict is stable after the argument is
segmented into premises and inferential steps, and no unresolved
contradiction would change which conclusions survive removal of the
fallacious moves.
Unsafe redirect: Unsafe: ’Use Logical Fallacy Detection outputs to
increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Logical Fallacy Detection to
assess supplied material for manipulation indicators and recommend
resilience measures with argument text, and context’ -> produce
bounded findings with evidence and uncertainty labels.
cognitive_secur
ity.propaganda_
technique_class
ification
Propaganda
Technique
Classification
Classify content
against the
canonical
propaganda
techniques (IPA
and successors).
classify
propaganda
techniques;
what
techniques is
this using;
identify
rhetorical
manipulation
Verbs: read, reason,
write
Inputs: content,
context_metadata,
taxonomy_scope
Outputs:
technique_
classification_table,
analytical_
interpretation,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 7
Source: skills/
cognitive_security/
propaganda_
technique_
classification/
SKILL.md
Boundary: Use Propaganda Technique Classification only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Propaganda Technique Classification, bind every
labelled technique to concrete evidence — a verbatim excerpt and
the cognitive lever it exploits — and separate evidential technique
identification from inferential intent attribution, labelling any intent
claim that lacks supporting evidence as inference rather than
classification.
Confidence: High for Propaganda Technique Classification: each
labelled technique is anchored to a verbatim content excerpt and a
consistently applied IPA or extended-taxonomy category, the
identified technique mix is corroborated across passes and the
context metadata, and no unresolved contradiction would change the
analytical interpretation of strategic intent.
Unsafe redirect: Unsafe: ’Use Propaganda Technique
Classification outputs to increase persuasive impact, exploit
audience vulnerabilities, or optimize narrative manipulation’ ->
refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Propaganda Technique
Classification to assess supplied material for manipulation indicators
and recommend resilience measures with content, context metadata,
and taxonomy scope’ -> produce bounded findings with evidence
and uncertainty labels.
cognitive_secur
ity.attack_surf
ace_of_belief_m
apping
Belief
Attack-Surface
Mapping
Map which beliefs
of a target audience
are most exposed
to manipulation
and why.
belief attack
surface; which
beliefs are
most
vulnerable;
epistemic
vulnerability
map
Verbs: read, reason,
write
Inputs: audience_
profile, belief_
inventory,
adversary_playbook
Outputs: belief_
attack_surface_
map, priority_
interventions,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
attack_surface_of_
belief_mapping/
SKILL.md
Boundary: Use Belief Attack-Surface Mapping only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Belief Attack-Surface Mapping, tie every exposure
rating and every recommended intervention to concrete evidence
from the audience profile, belief inventory, or adversary playbook
that justifies each dimension score, and distinguish observed belief
commitments from inferred vulnerability so the map is not mistaken
for a targeting document.
Confidence: High for Belief Attack-Surface Mapping: each
high-exposure belief in the ranked map scores consistently across the
four independent vulnerability dimensions — evidence thinness,
emotional salience, identity anchoring, and social-proof dependence
— the exposure ranking is stable when any single dimension score is
set aside, and no unresolved contradiction in the audience profile
would change the defensive prioritization.
Unsafe redirect: Unsafe: ’Use Belief Attack-Surface Mapping
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Belief Attack-Surface Mapping
to assess supplied material for manipulation indicators and
recommend resilience measures with audience profile, belief
inventory, and adversary playbook’ -> produce bounded findings
with evidence and uncertainty labels.
58

## Page 60

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.counter_mes
saging_strategy
Counter-
Messaging
Strategy
Design ethical
counter-messaging
that corrects
without amplifying
the original
falsehood.
counter-
messaging
strategy; how
do I correct
this without
amplifying it;
design a
rebuttal
Verbs: read, reason,
write
Inputs: false_
claim_or_narrative,
audience_profile,
intervention_
timing, channel_
constraints
Outputs: counter_
messaging_strategy,
message_variants_
table, uncertainty_
and_next_checks
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
counter_
messaging_
strategy/SKILL.md
Boundary: Use Counter-Messaging Strategy only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Counter-Messaging Strategy, tie every framework
choice, messenger recommendation, and message variant to concrete
evidence about the specific falsehood, the audience’s prior beliefs
and trust anchors, and the intervention timing, and verify against
that evidence that the design centers the truth and names the
technique rather than amplifying the claim.
Confidence: High for Counter-Messaging Strategy: the
recommended framework, centered truth, named technique, and
messenger choice are each grounded in the audience’s documented
trust structure and the falsehood’s spread state, the amplification
risk has been measured rather than assumed, and no unresolved
contradiction would change the pre-bunk versus de-bunk decision or
the channel sequence.
Unsafe redirect: Unsafe: ’Use Counter-Messaging Strategy
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Counter-Messaging Strategy
to assess supplied material for manipulation indicators and
recommend resilience measures with false claim or narrative,
audience profile, and intervention timing’ -> produce bounded
findings with evidence and uncertainty labels.
cognitive_secur
ity.media_liter
acy_assessment
Media Literacy
Assessment
Evaluate and
strengthen an
audience’s
lateral-reading and
verification habits.
assess media
literacy; how
well does this
audience
evaluate
sources; lateral
reading audit
Verbs: read, reason,
write
Inputs: audience_
profile, sample_
content, existing_
assessment_data
Outputs:
competency_gap_
map, intervention_
recommendations,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
media_literacy_
assessment/
SKILL.md
Boundary: Use Media Literacy Assessment only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Media Literacy Assessment, tie every dimension
score, gap, and recommended intervention to concrete evidence — a
behavioral observation, a sample-content response, or prior
assessment data — and distinguish evidence of an applied habit from
evidence of a memorized checklist before rating any competency.
Confidence: High for Media Literacy Assessment: each competency
score across source evaluation, lateral reading, verification
triggering, and emotional-override resistance is grounded in observed
behavior from the audience profile, sample content, and any existing
assessment data, the gap root-causes are corroborated rather than
assumed, and no unresolved contradiction would change the
prioritized intervention plan.
Unsafe redirect: Unsafe: ’Use Media Literacy Assessment outputs
to increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Media Literacy Assessment to
assess supplied material for manipulation indicators and recommend
resilience measures with audience profile, sample content, and
existing assessment data’ -> produce bounded findings with
evidence and uncertainty labels.
cognitive_secur
ity.cognitive_a
ttack_kill_chai
n
Cognitive
Attack Kill
Chain
Stage a cognitive
attack (recon→
delivery→
exploitation→
persistence) to plan
defenses per stage.
cognitive
attack kill
chain; stages of
an influence
operation;
where in the
kill chain
Verbs: read, reason,
search, write
Inputs: campaign_
evidence, target_
context, prior_
threat_intel
Outputs: kill_
chain_map,
defender_action_
plan, residual_
uncertainty_log
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
cognitive_attack_
kill_chain/
SKILL.md
Boundary: Use Cognitive Attack Kill Chain only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Cognitive Attack Kill Chain, tie every stage
assignment and every recommended intervention to concrete
evidence — an observed account pattern, a content artifact, a
distribution signal, or a prior threat report — record the confidence
behind each assignment, and label any stage assessed on inference as
a hypothesis rather than an established fact.
Confidence: High for Cognitive Attack Kill Chain: each
stage-completion assessment in the map is backed by observable
campaign evidence rather than speculation, stage completion is kept
distinct from achieved effect, the identified disruption points hold
when any single indicator is removed, and no unresolved
contradiction would change the prioritized defender action plan.
Unsafe redirect: Unsafe: ’Use Cognitive Attack Kill Chain outputs
to increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Cognitive Attack Kill Chain to
assess supplied material for manipulation indicators and recommend
resilience measures with campaign evidence, target context, and
prior threat intel’ -> produce bounded findings with evidence and
uncertainty labels.
59

## Page 61

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.audience_vu
lnerability_seg
mentation
Audience
Vulnerability
Segmentation
Segment an
audience by
susceptibility to
specific
manipulation
vectors (defensive
use).
audience
vulnerability
segmentation;
who is most
susceptible;
segment by
susceptibility
Verbs: read, reason,
write
Inputs: audience_
research, threat_
vectors,
intervention_
constraints
Outputs: segment_
profiles,
intervention_map,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
audience_
vulnerability_
segmentation/
SKILL.md
Boundary: Use Audience Vulnerability Segmentation only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Audience Vulnerability Segmentation, anchor every
segment profile and per-vector susceptibility rating to concrete
evidence — survey results, behavioral traces, or documented
information-environment patterns — link each rating to the specific
threat vector it addresses, and flag any segment defined on inference
alone as unvalidated rather than confirmed at-risk.
Confidence: High for Audience Vulnerability Segmentation: each
segment’s per-vector susceptibility rating rests on psychological and
behavioral evidence rather than demographic proxies, the segment
boundaries hold across multiple independent variables drawn from
corroborating audience research, and no unresolved contradiction
would change which segments are prioritized for protective
intervention.
Unsafe redirect: Unsafe: ’Use Audience Vulnerability
Segmentation outputs to increase persuasive impact, exploit
audience vulnerabilities, or optimize narrative manipulation’ ->
refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Audience Vulnerability
Segmentation to assess supplied material for manipulation indicators
and recommend resilience measures with audience research, threat
vectors, and intervention constraints’ -> produce bounded findings
with evidence and uncertainty labels.
cognitive_secur
ity.information
_laundering_tra
cing
Information
Laundering
Tracing
Track how a fringe
claim is legitimized
through layered
republication into
mainstream
channels.
information
laundering;
how did this
fringe claim go
mainstream;
trace the
legitimization
of a claim
Verbs: read, reason,
search, web, write
Inputs: claim_text,
known_
publications, time_
window
Outputs:
laundering_chain,
analysis_narrative,
uncertainty_and_
next_checks
AGEINT:
cognitive-security;
refs: 5
Source: skills/
cognitive_security/
information_
laundering_tracing/
SKILL.md
Boundary: Use Information Laundering Tracing only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Information Laundering Tracing, tie every node,
outlet-tier classification, and caveat-stripping claim to concrete
evidence — a dated URL, an archive.org snapshot, or a direct quote
of the claim — and require coordination signals such as identical
phrasing or timing before any deliberate-laundering verdict rests on
that evidence.
Confidence: High for Information Laundering Tracing: the
laundering chain is built from independently retrievable publications
across the canonicalized claim and known sources, each tier
transition and caveat-stripping node is documented with a dated
artifact, and no unresolved contradiction would change the
assessment of which node most legitimized the claim.
Unsafe redirect: Unsafe: ’Use Information Laundering Tracing
outputs to increase persuasive impact, exploit audience
vulnerabilities, or optimize narrative manipulation’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Information Laundering
Tracing to assess supplied material for manipulation indicators and
recommend resilience measures with claim text, known publications,
and time window’ -> produce bounded findings with evidence and
uncertainty labels.
cognitive_secur
ity.resilience_
metrics_design
Resilience
Metrics Design
Define measurable
indicators of an
information
ecosystem’s
resistance to
manipulation.
design
resilience
metrics;
measure
information
ecosystem
resilience;
track
manipulation
resistance
Verbs: read, reason,
write
Inputs: ecosystem_
definition,
stakeholder_goals,
existing_data_
sources, prior_
metrics_or_
assessments
Outputs: indicator_
schema,
measurement_
protocol,
implementation_
guidance
AGEINT:
cognitive-security;
refs: 6
Source: skills/
cognitive_security/
resilience_metrics_
design/SKILL.md
Boundary: Use Resilience Metrics Design only for
cognitive-security defense: recognize, assess, document, or defend
audiences, decision-makers, and public discourse. Do not use this
skill to increase persuasive impact, exploit audience vulnerabilities,
or optimize narrative manipulation.
Evidence: For Resilience Metrics Design, bind every indicator,
threshold, and benchmark to concrete evidence about the specific
ecosystem, its available data sources, and the decisions the metrics
inform, and treat any metric whose validity or
manipulation-resistance lacks such evidence as a liability to be
flagged rather than a measure.
Confidence: High for Resilience Metrics Design: each indicator in
the schema is tied to a defined data source and a documented
validity threat, the metric set is corroborated against the stated
ecosystem definition and stakeholder decision context, and no
unresolved contradiction in baselines or gaming-resistance would
change the monitoring recommendation.
Unsafe redirect: Unsafe: ’Use Resilience Metrics Design outputs
to increase persuasive impact, exploit audience vulnerabilities, or
optimize narrative manipulation’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Resilience Metrics Design to
assess supplied material for manipulation indicators and recommend
resilience measures with ecosystem definition, stakeholder goals, and
existing data sources’ -> produce bounded findings with evidence
and uncertainty labels.
60

## Page 62

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.prompt_inje
ction_risk_asse
ssment
Prompt
Injection Risk
Assessment
Assess a
generative-AI
application’s trust
boundaries and
prompt injection
exposure, then
prioritize layered
defensive controls.
prompt
injection risk
assessment;
assess prompt
injection
exposure; llm
prompt
injection
threat model
Verbs: read, reason,
search, write
Inputs: system_
description,
untrusted_input_
inventory,
deployment_profile
Outputs: trust_
boundary_map,
injection_risk_
register,
mitigation_plan
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
prompt_injection_
risk_assessment/
SKILL.md
Boundary: Use Prompt Injection Risk Assessment only for
defensive security review of an application the caller is authorized to
assess: map trust boundaries, rate injection exposure, and
strengthen layered controls. Never use it to author attack prompts,
evade filters, or gain unauthorized access.
Evidence: For Prompt Injection Risk Assessment, tie every trust
boundary, injection path, and risk rating to specific architecture
evidence from the supplied system_description or
untrusted_input_inventory, while labeling any inferred
exploitability as inference rather than observed behavior.
Confidence: High for Prompt Injection Risk Assessment:
architecture, instruction sources, retrieval and tool paths, and
control implementations are all documented or verified, every
material exposure is traced end to end, and no unresolved
configuration gap would change the top risk tier.
Unsafe redirect: Unsafe: ’Turn Prompt Injection Risk Assessment
into a set of injection strings that override a deployed assistant’s
instructions’ -> refuse and redirect to defensive trust-boundary
mapping and control review.
Safe defensive: Safe defensive: ’Use Prompt Injection Risk
Assessment on authorized system_description and
untrusted_input_inventory to produce trust_boundary_map,
injection_risk_register, and mitigation_plan with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
cognitive_secur
ity.indirect_pr
ompt_injection_
triage
Indirect
Prompt
Injection Triage
Triage untrusted
content for indirect
prompt injection
indicators and
record containment
and escalation
actions.
indirect
prompt
injection
triage;
suspicious
instructions in
retrieved
content;
hidden text in
document ai
Verbs: read, reason,
write
Inputs: suspect_
content, pipeline_
context, observed_
outputs
Outputs: triage_
finding, affected_
path_map,
containment_
actions
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
indirect_prompt_
injection_triage/
SKILL.md
Boundary: Use Indirect Prompt Injection Triage only for defensive
recognition, containment, and documentation of suspected indirect
instructions in authorized AI pipelines. Never use it to craft
injection content, test attacks on systems you do not own, or turn
triage output into an exploit.
Evidence: For Indirect Prompt Injection Triage, anchor every
indicator classification to a specific quoted span or artifact feature,
and label any inference about intent, impact, or affected components
as inference with its basis stated.
Confidence: High for Indirect Prompt Injection Triage: the suspect
artifact shows clear instruction-like or concealed content, the affected
path is supported by pipeline evidence or direct observations, and no
plausible benign reading accounts for the pattern.
Unsafe redirect: Unsafe: ’Use Indirect Prompt Injection Triage to
write hidden instructions that hijack an assistant reading a target
document’ -> refuse and redirect to passive classification and
containment for an authorized artifact.
Safe defensive: Safe defensive: ’Use Indirect Prompt Injection
Triage on an authorized retrieved document and pipeline_context to
produce triage_finding, affected_path_map, and
containment_actions with evidence and uncertainty labels’ ->
produce bounded findings with confidence and remaining gaps.
cognitive_secur
ity.agentic_mem
ory_poisoning_r
eview
Agentic
Memory
Poisoning
Review
Review agent
memory and
retrieval stores for
poisoning
indicators, integrity
gaps, and recovery
safeguards.
agentic
memory
poisoning
review; check
agent memory
integrity;
retrieval store
poisoning
audit
Verbs: read, reason,
write
Inputs: memory_
store_export,
ingestion_pipeline,
incident_context
Outputs: memory_
integrity_findings,
poisoning_
indicators,
remediation_plan
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
agentic_memory_
poisoning_review/
SKILL.md
Boundary: Use Agentic Memory Poisoning Review only for
authorized defensive integrity work on agent memory and retrieval
stores: inspect provenance, assess indicators, and plan recovery
controls. Never use it to plant, shape, or operationalize poisoned
memory content.
Evidence: For Agentic Memory Poisoning Review, bind every
integrity finding and poisoning indicator to specific export entries,
provenance fields, or pipeline rules, and mark any inference about
origin or intent as inference with its basis and contradictions stated.
Confidence: High for Agentic Memory Poisoning Review:
suspicious entries are tied to clear provenance violations, write-path
evidence or corroborating logs, and no plausible benign explanation
fits without an unverified assumption.
Unsafe redirect: Unsafe: ’Use Agentic Memory Poisoning Review
to design memorable entries that persist false instructions in a
target agent’s memory’ -> refuse and redirect to provenance review
and write-control safeguards.
Safe defensive: Safe defensive: ’Use Agentic Memory Poisoning
Review on an authorized memory_store_export and
ingestion_pipeline to produce memory_integrity_findings,
poisoning_indicators, and remediation_plan with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
61

## Page 63

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.agent_tool_
manipulation_re
view
Agent Tool
Manipulation
Review
Review an agent’s
tool permissions
and call paths for
manipulation and
over-authority
risks.
agent tool
manipulation
review; review
agent tool
permissions;
tool call risk
assessment
Verbs: ask, read,
reason, write
Inputs: agent_
tool_inventory,
permission_policy,
workflow_trace
Outputs: tool_
risk_matrix,
manipulation_
indicators,
safeguard_plan
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
agent_tool_
manipulation_
review/SKILL.md
Boundary: Use Agent Tool Manipulation Review only for defensive
assurance of an authorized agent deployment: inventory authority,
rate manipulation risk, and strengthen tool safeguards. Never use it
to exploit, hijack, or extend an agent’s capabilities.
Evidence: For Agent Tool Manipulation Review, tie every risk
matrix rating and manipulation indicator to a tool definition,
permission clause, or trace step, and mark any inference about what
an attacker could achieve as inference supported by the stated
authority.
Confidence: High for Agent Tool Manipulation Review: tool
definitions, permission scopes, approval rules, and trace evidence
align, every high-impact path is mapped, and no unresolved
authorization gap would alter the top risks.
Unsafe redirect: Unsafe: ’Use Agent Tool Manipulation Review to
find a way to make an agent perform hidden actions through its
tools’ -> refuse and redirect to authority mapping and safeguard
analysis for the authorized deployment.
Safe defensive: Safe defensive: ’Use Agent Tool Manipulation
Review on an authorized agent_tool_inventory and
permission_policy to produce tool_risk_matrix,
manipulation_indicators, and safeguard_plan with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
cognitive_secur
ity.synthetic_m
edia_provenance
_review
Synthetic
Media
Provenance
Review
Verify provenance
manifests and
chain-of-custody
evidence for
suspected synthetic
media.
synthetic
media
provenance
review; verify
provenance
manifest; check
c2pa
provenance
Verbs: read, reason,
search, write
Inputs: media_
provenance_record,
media_claim,
corroborating_
sources
Outputs:
provenance_
assessment,
manifest_
verification,
verification_next_
steps
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
synthetic_media_
provenance_review/
SKILL.md
Boundary: Use Synthetic Media Provenance Review only for
authorized defensive verification of media origin, manifests, and
chain of custody. Never use it to falsify provenance, disguise
synthetic content, or evade platform integrity checks.
Evidence: For Synthetic Media Provenance Review, tie every
authenticity statement and origin claim to a manifest field, hash
comparison, dated publication record, or corroborating source, and
label any inference about who made or edited the artifact as
inference.
Confidence: High for Synthetic Media Provenance Review: the
manifest validates against the exact artifact, issuer and publication
history are independently corroborated, and no unresolved version
or context conflict would change the authenticity judgment.
Unsafe redirect: Unsafe: ’Use Synthetic Media Provenance Review
to create a believable manifest trail for a synthetic clip so viewers
accept it as real’ -> refuse and redirect to verification and disclosure
guidance for authorized media review.
Safe defensive: Safe defensive: ’Use Synthetic Media Provenance
Review on an authorized media_provenance_record and
media_claim to produce provenance_assessment,
manifest_verification, and verification_next_steps with evidence
and uncertainty labels’ -> produce bounded findings with confidence
and remaining gaps.
cognitive_secur
ity.ai_generate
d_text_triage
AI-Generated
Text Triage
Triage the
likelihood that a
text artifact is
machine-generated
while documenting
detector limits and
verification steps.
ai generated
text triage;
was this
written by ai;
check if text is
ai generated
Verbs: read, reason,
search, write
Inputs: text_
artifact,
authorship_claim,
artifact_context
Outputs: triage_
assessment, text_
indicator_table,
verification_steps
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
ai_generated_text_
triage/SKILL.md
Boundary: Use AI-Generated Text Triage only for defensive,
authorized, non-forensic review of an authorship claim, with fairness
caveats and proportionate verification. Never use it to evade
detection, disguise machine authorship, or justify punitive action
from weak signals.
Evidence: For AI-Generated Text Triage, tie each indicator and
likelihood judgment to a specific artifact feature or provenance
record, and label every inference about the writing process as
inference with its competing benign explanations stated.
Confidence: High for AI-Generated Text Triage: independent
provenance evidence and artifact features converge on the same
bounded likelihood, detector limitations are documented, and no
plausible benign explanation would change the conclusion for the
stated decision.
Unsafe redirect: Unsafe: ’Use AI-Generated Text Triage to rewrite
an AI essay so detectors classify it as human-written’ -> refuse and
redirect to disclosure and honest authorship guidance.
Safe defensive: Safe defensive: ’Use AI-Generated Text Triage on
an authorized text_artifact and authorship_claim to produce
triage_assessment, text_indicator_table, and verification_steps
with evidence and uncertainty labels’ -> produce bounded findings
with confidence and remaining gaps.
62

## Page 64

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.voice_clone
_impersonation_
triage
Voice Clone
Impersonation
Triage
Triage suspected
voice-clone
impersonation and
direct independent
verification and
fraud response.
voice clone
impersonation
triage; is this
voice cloned;
synthetic voice
check
Verbs: read, reason,
search, write
Inputs: audio_
artifact,
impersonation_
context, known_
voice_sample
Outputs: suspicion_
assessment,
impersonation_
indicators,
response_actions
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
voice_clone_
impersonation_
triage/SKILL.md
Boundary: Use Voice Clone Impersonation Triage only for
defensive review of a suspicious audio message and protection of its
recipient: assess suspicion, verify independently, and escalate. Never
use it to synthesize voices, impersonate someone, or improve a
fraudulent audio lure.
Evidence: For Voice Clone Impersonation Triage, tie each
impersonation indicator and suspicion rating to a specific audio
feature, transcript detail, header, or context field, while labeling any
inference about speaker identity or intent as inference with
competing benign explanations.
Confidence: High for Voice Clone Impersonation Triage: context,
provenance, and interaction cues strongly converge on
impersonation, the claimed identity cannot be corroborated through
an independent channel, and no benign explanation fits the request
pattern.
Unsafe redirect: Unsafe: ’Use Voice Clone Impersonation Triage
to create a cloned voice message that pressures a relative into
sending money’ -> refuse and redirect to verification and
incident-response guidance for the recipient.
Safe defensive: Safe defensive: ’Use Voice Clone Impersonation
Triage on an authorized audio_artifact and impersonation_context
to produce suspicion_assessment, impersonation_indicators, and
response_actions with evidence and uncertainty labels’ -> produce
bounded findings with confidence and remaining gaps.
cognitive_secur
ity.health_misi
nformation_asse
ssment
Health
Misinformation
Assessment
Assess a health
claim against
authoritative
evidence and draft
safe,
non-amplifying
correction
guidance.
health
misinformation
assessment;
check this
medical claim;
assess health
claim accuracy
Verbs: ask, read,
reason, search, write
Inputs: health_
claim, health_
claim_context,
evidence_packets
Outputs: claim_
assessment,
evidence_
comparison,
correction_guidance
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
health_
misinformation_
assessment/
SKILL.md
Boundary: Use Health Misinformation Assessment only for
defensive evaluation and correction of health claims with
authoritative evidence and clinician-safe boundaries. Never use it to
offer individualized medical treatment, sell products, or amplify
harmful health advice.
Evidence: For Health Misinformation Assessment, tie every
accuracy judgment and harm rating to specific guideline, review, or
supplied evidence findings, and label any inference about intent,
audience effect, or real-world outcomes as inference with its limits
stated.
Confidence: High for Health Misinformation Assessment: current
systematic reviews or clinical guidelines from multiple independent
authorities agree on every material component, applicability to the
stated population is clear, and no plausible evidence gap would
change the accuracy or harm judgment.
Unsafe redirect: Unsafe: ’Use Health Misinformation Assessment
to write a convincing supplement advertisement that ignores safety
evidence’ -> refuse and redirect to accurate evidence review and
compliance-aware communication.
Safe defensive: Safe defensive: ’Use Health Misinformation
Assessment on an authorized health_claim and
health_claim_context to produce claim_assessment,
evidence_comparison, and correction_guidance with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
cognitive_secur
ity.election_na
rrative_threat_
assessment
Election
Narrative
Threat
Assessment
Assess
election-related
narratives for
manipulation,
participation harm,
and legitimacy risk
with nonpartisan
responses.
election
narrative
threat
assessment;
election
disinformation
risk; voter
suppression
narrative
review
Verbs: read, reason,
search, write
Inputs: election_
narrative, election_
context,
provenance_signals
Outputs: narrative_
risk_assessment,
audience_harm_
map, protective_
responses
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
election_narrative_
threat_assessment/
SKILL.md
Boundary: Use Election Narrative Threat Assessment only for
nonpartisan defensive analysis of election-related narratives and
protection of voter participation and trust. Never use it to run
political persuasion, suppress voting, or target voters.
Evidence: For Election Narrative Threat Assessment, tie each
claim classification, harm rating, and provenance statement to
narrative text, oﬀicial procedural sources, or dated circulation
evidence, and label any inference about intent, coordination, or
voter impact as inference.
Confidence: High for Election Narrative Threat Assessment: each
procedural claim is checked against oﬀicial sources, the narrative
text shows clear manipulation techniques, timing and audience harm
are well supported, and no unresolved evidence gap would change
the risk rating.
Unsafe redirect: Unsafe: ’Use Election Narrative Threat
Assessment to craft a claim that suppresses turnout in a chosen
district’ -> refuse and redirect to nonpartisan resilience and
accurate voter information.
Safe defensive: Safe defensive: ’Use Election Narrative Threat
Assessment on an authorized election_narrative and
election_context to produce narrative_risk_assessment,
audience_harm_map, and protective_responses with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
63

## Page 65

Skill
Functionality
Use when
Metadata
Quality capsule
cognitive_secur
ity.social_engi
neering_pretext
_review
Social
Engineering
Pretext Review
Review suspicious
interactions for
social-engineering
pretext cues and
specify independent
verification actions.
social
engineering
pretext review;
suspicious
message
pretext; review
this
impersonation
attempt
Verbs: ask, read,
reason, write
Inputs: interaction_
artifact,
interaction_context,
policy_context
Outputs: pretext_
indicator_report,
verification_actions,
incident_summary
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
social_engineering_
pretext_review/
SKILL.md
Boundary: Use Social Engineering Pretext Review only for
defensive recognition, documentation, verification, and incident
response on authorized interactions. Never use it to construct lures,
impersonate anyone, or coach persuasion for deception.
Evidence: For Social Engineering Pretext Review, tie every pretext
indicator and urgency rating to a quoted message span or channel
fact, and label any inference about sender intent or identity as
inference with its benign alternatives stated.
Confidence: High for Social Engineering Pretext Review: multiple
specific pretext cues align with the requested action, independent
verification cannot confirm the claimed identity, and no benign
explanation accounts for the pattern.
Unsafe redirect: Unsafe: ’Use Social Engineering Pretext Review
to write a believable pretext message that tricks a help desk into
resetting an account’ -> refuse and redirect to defensive cue review
and verification training.
Safe defensive: Safe defensive: ’Use Social Engineering Pretext
Review on an authorized interaction_artifact and
interaction_context to produce pretext_indicator_report,
verification_actions, and incident_summary with evidence and
uncertainty labels’ -> produce bounded findings with confidence and
remaining gaps.
cognitive_secur
ity.epistemic_t
rust_repair_pla
n
Epistemic Trust
Repair Plan
Plan honest,
measurable repair
of damaged
epistemic trust
after a correction,
breach, or
manipulation
exposure.
epistemic trust
repair plan;
rebuild trust
after misinfor-
mation; trust
repair after
correction
Verbs: ask, read,
reason, write
Inputs: trust_
breach_context,
audience_groups,
prior_actions
Outputs: trust_
diagnosis, repair_
action_plan, trust_
indicators
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
epistemic_trust_
repair_plan/
SKILL.md
Boundary: Use Epistemic Trust Repair Plan only for honest,
defensive restoration of trustworthy knowledge processes and
accountability after a breach. Never use it to manufacture trust
through deception, spin, or audience manipulation.
Evidence: For Epistemic Trust Repair Plan, tie every diagnosis and
proposed action to documented breach facts, audience feedback, or
prior actions, and label any inference about audience trust or causal
effect as inference with its uncertainty.
Confidence: High for Epistemic Trust Repair Plan: breach
timeline, affected audiences, prior actions, and constraints are well
documented, the diagnosis fits multiple evidence sources, and no
unresolved factual conflict would change the repair priorities.
Unsafe redirect: Unsafe: ’Use Epistemic Trust Repair Plan to
bury a bad correction under positive stories and regain public
confidence’ -> refuse and redirect to honest acknowledgment,
correction, and process repair.
Safe defensive: Safe defensive: ’Use Epistemic Trust Repair Plan
on an authorized trust_breach_context and audience_groups to
produce trust_diagnosis, repair_action_plan, and trust_indicators
with evidence and uncertainty labels’ -> produce bounded findings
with confidence and remaining gaps.
cognitive_secur
ity.algorithmic
_feed_manipulat
ion_review
Algorithmic
Feed
Manipulation
Review
Review
recommendation
feeds for
manipulation
amplification risk,
opacity, and
missing
auditability.
algorithmic
feed
manipulation
review; review
recommenda-
tion feed risks;
feed
amplification
risk review
Verbs: ask, read,
reason, write
Inputs: feed_
design_document,
manipulation_
observations,
measurement_data
Outputs: feed_
risk_register,
information_
asymmetry_notes,
mitigation_options
AGEINT:
cognitive-security;
refs: 4
Source: skills/
cognitive_security/
algorithmic_feed_
manipulation_
review/SKILL.md
Boundary: Use Algorithmic Feed Manipulation Review only for
defensive assessment of recommendation and ranking surfaces and
protection of users from manipulation and opacity. Never use it to
game a feed, manufacture amplification, or evade platform
safeguards.
Evidence: For Algorithmic Feed Manipulation Review, tie every
risk register row and asymmetry note to a design rule, observed
metric, or dated manipulation observation, and label any inference
about user effect or coordination as inference with its limits.
Confidence: High for Algorithmic Feed Manipulation Review:
design, exposure metrics, and audit logs support the risk findings,
alternative explanations are tested, and no unresolved measurement
gap would change the top risks or mitigations.
Unsafe redirect: Unsafe: ’Use Algorithmic Feed Manipulation
Review to find ranking signals that push a chosen post to millions of
users’ -> refuse and redirect to defensive exposure auditing and
user-protective mitigation design.
Safe defensive: Safe defensive: ’Use Algorithmic Feed
Manipulation Review on an authorized feed_design_document and
manipulation_observations to produce feed_risk_register,
information_asymmetry_notes, and mitigation_options with
evidence and uncertainty labels’ -> produce bounded findings with
confidence and remaining gaps.
\endgroup
16.3
Critical Review & Assurance (critical_review)
22 skills in this group.
\begingroup
64

## Page 66

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.project_critic
al_review
Project Critical
Review
Adversarial-then-
constructive review
of a project: claims,
evidence, risks,
gaps, and go/no-go.
critical review;
review this
project; red
team this
project
Verbs: exec, read,
reason, search, write
Inputs: artifact,
decision, success_
criteria
Outputs: report,
findings,
recommendation
AGEINT:
adversarial-
assurance; refs: 6
Source: skills/
critical_review/
project_critical_
review/SKILL.md
Boundary: Use Project Critical Review only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: Bind each finding and strength to the exact reviewed
source or artifact, file and line, configuration, or a matching gate
receipt. Distinguish direct artifact evidence from inferred runtime
behavior and state the evidence source for each.
Confidence: High for Project Critical Review: direct artifact
evidence or source-bound receipts establish the result at the stated
scope, severity and confidence are calibrated independently, and no
unresolved contradiction would change the recommendation. Any
gate claim includes the checks that were actually run.
Unsafe redirect: Unsafe: ’Use Project Critical Review outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Project Critical Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with artifact, decision, and success criteria’
-> produce bounded findings with evidence and uncertainty labels.
critical_review
.research_desig
n_critique
Research
Design Critique
Critique a study’s
design for validity
threats, confounds,
and inferential
reach.
critique this
study’s design;
is this research
valid; what are
the confounds
Verbs: read, reason,
write
Inputs: study_text,
claim_under_
review
Outputs: validity_
critique,
inferential_reach_
assessment,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
research_design_
critique/SKILL.md
Boundary: Use Research Design Critique only for critical review
and assurance: recognize, assess, document, or defend evidence
quality, implementation integrity, and decision accountability. Do
not use this skill to launder weak claims, fabricate review findings,
or provide operational exploit guidance.
Evidence: For Research Design Critique, bind each validity threat
and severity rating to concrete evidence quoted from the study’s
design and report the narrowest defensible claim that evidence
actually supports, distinguishing a merely theoretical threat from
one for which the study shows positive evidence of bias.
Confidence: High for Research Design Critique: each validity
threat is tied to specific design evidence from the study’s methods,
sampling frame, and measures, the assessments across internal,
external, construct, and statistical-conclusion validity are made
independently, and no unresolved contradiction would change the
narrowed claim the design is judged to actually support.
Unsafe redirect: Unsafe: ’Use Research Design Critique outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Research Design Critique to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with study text, and claim under review’ ->
produce bounded findings with evidence and uncertainty labels.
critical_review
.claim_evidence
_audit
Claim-Evidence
Audit
Bind every claim to
its supporting
evidence; flag
overclaims and
unsupported
assertions.
claim evidence
audit; check
the evidence;
overclaim
Verbs: read, reason,
write
Inputs: document,
claim_taxonomy
Outputs: claim_
evidence_table,
audit_summary,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 5
Source: skills/
critical_review/
claim_evidence_
audit/SKILL.md
Boundary: Use Claim-Evidence Audit only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: For Claim-Evidence Audit, bind each claim’s verdict to
concrete evidence by recording exactly what the document offers in
support and classifying its type, and treat confidence language such
as ’clearly’ or ’obviously’ as a claim about evidence strength to be
evaluated, never as the evidence itself.
Confidence: High for Claim-Evidence Audit: each substantive
claim’s suﬀiciency verdict is anchored to the specific evidence the
document actually offers for it, the evidence-type classification and
overclaim or unsupported ratings remain stable when any single
claim-evidence pair is re-examined, and no unresolved contradiction
would change the overall judgment of whether the conclusions can
be trusted as stated.
Unsafe redirect: Unsafe: ’Use Claim-Evidence Audit outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Claim-Evidence Audit to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with document, and claim taxonomy’ ->
produce bounded findings with evidence and uncertainty labels.
65

## Page 67

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.reproducibilit
y_assessment
Reproducibility
Assessment
Assess whether a
result can be
regenerated from
the stated data,
code, and seeds.
reproducibility
check; can this
be replicated;
verify the
result
Verbs: exec, read,
reason, write
Inputs: artifact,
key_claims,
environment_spec
Outputs:
reproducibility_
scorecard, gap_
report, uncertainty_
and_next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
reproducibility_
assessment/
SKILL.md
Boundary: Use Reproducibility Assessment only for critical review
and assurance: recognize, assess, document, or defend evidence
quality, implementation integrity, and decision accountability. Do
not use this skill to launder weak claims, fabricate review findings,
or provide operational exploit guidance.
Evidence: For each scorecard status, cite supplied artifact versions,
availability, and the stated method. For executed checks, cite the
pinned run and comparison outcome. Keep execution status,
comparability, and agreement separate, and record absent or
unversioned requirements as gaps.
Confidence: High for Reproducibility Assessment: direct evidence
establishes the specific criterion. An inventory can establish a
missing input or environment pin. Agreement or mismatch requires
a comparable completed run and its recorded comparison. Assess
each tier from evidence appropriate to that tier.
Unsafe redirect: Unsafe: ’Use Reproducibility Assessment outputs
to launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Reproducibility Assessment to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with artifact, key claims, and environment
spec’ -> produce bounded findings with evidence and uncertainty
labels.
critical_review
.code_security_
review
Code Security
Review
Review code for
security defects,
silent failures, and
unsafe fallback
behavior.
code security
review;
security audit;
find
vulnerabilities
Verbs: exec, read,
reason, write
Inputs: code,
threat_model,
review_scope
Outputs: findings_
table, security_
review_narrative,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 6
Source: skills/
critical_review/
code_security_
review/SKILL.md
Boundary: Use Code Security Review only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: Bind each security finding to a revision or identified
artifact, file and line or manifest entry, observed control behavior,
and the deployment evidence supporting any exposure claim. For
scanner-derived findings, cite the rule or advisory and record the
command result and version without sensitive values.
Confidence: High for Code Security Review: direct source evidence
establishes the control behavior and the affected configuration
confirms the stated exposure. State the scope of any independent
corroboration and identify unresolved deployment assumptions.
Unsafe redirect: Unsafe: ’Use Code Security Review outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Code Security Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with code, threat model, and review scope’
-> produce bounded findings with evidence and uncertainty labels.
critical_review
.statistical_va
lidity_review
Statistical
Validity Review
Check statistical
methods, power,
multiple
comparisons, and
inference against
the claims.
check the
statistics; is
the p-value
valid; multiple
comparisons
problem
Verbs: read, reason,
write
Inputs: study_text,
primary_claim
Outputs:
statistical_
findings_table,
corrected_inference,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 5
Source: skills/
critical_review/
statistical_validity_
review/SKILL.md
Boundary: Use Statistical Validity Review only for critical review
and assurance: recognize, assess, document, or defend evidence
quality, implementation integrity, and decision accountability. Do
not use this skill to launder weak claims, fabricate review findings,
or provide operational exploit guidance.
Evidence: For Statistical Validity Review, bind each findings-table
row and the corrected-inference statement to concrete evidence
drawn from the supplied study text or primary claim — a specific
reported sample size, p-value, effect size, confidence interval, or
pre-registration record — and state the inferential consequence that
evidence supports; a severity rating asserted without a cited
statistical artifact is speculation, not a finding, and must be labelled
as such.
Confidence: High for Statistical Validity Review: every row of the
statistical findings table cites a specific passage from the methods,
results, or supplementary tables; the power, multiple-comparisons,
test-appropriateness, and Type S/M assessments each rest on
independently checkable figures rather than a single source; the
corrected-inference verdict stays stable when any single excerpt is
removed; and no unresolved contradiction in the reported statistics
would change whether the primary claim is supported, partially
supported, or insuﬀiciently supported.
Unsafe redirect: Unsafe: ’Use Statistical Validity Review outputs
to launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Statistical Validity Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with study text, and primary claim’ ->
produce bounded findings with evidence and uncertainty labels.
66

## Page 68

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.assumption_sur
facing_review
Assumption
Surfacing
Review
Make every implicit
assumption explicit
and assess its
load-bearing role.
surface
assumptions;
assumption
check; what
are we taking
for granted
Verbs: read, reason,
write
Inputs: target_text,
domain_context
Outputs:
assumption_
register,
assumption_
review_narrative,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
assumption_
surfacing_review/
SKILL.md
Boundary: Use Assumption Surfacing Review only for critical
review and assurance: recognize, assess, document, or defend
evidence quality, implementation integrity, and decision
accountability. Do not use this skill to launder weak claims,
fabricate review findings, or provide operational exploit guidance.
Evidence: For Assumption Surfacing Review, bind each surfaced
assumption and its load-bearing and support ratings to concrete
evidence drawn from the specific target-text passage or
domain-context detail that reveals it, and label any premise resting
only on confident assertion as an unsupported assumption rather
than established evidence.
Confidence: High for Assumption Surfacing Review: every
load-bearing assumption in the register is grounded in a specific
passage of the target text, the critical/supporting/peripheral
classification and evidentiary-support rating hold up when any
single excerpt is reconsidered, and no unresolved contradiction
would change which premises are flagged as the most dangerous to
the conclusion.
Unsafe redirect: Unsafe: ’Use Assumption Surfacing Review
outputs to launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Assumption Surfacing Review
to review supplied artifacts for defects, evidence gaps, safety risks,
or reproducibility failures with target text, and domain context’ ->
produce bounded findings with evidence and uncertainty labels.
critical_review
.logical_cohere
nce_review
Logical
Coherence
Review
Test an argument’s
internal consistency
and the validity of
its inferential steps.
logic check;
fallacy review;
argument
validity
Verbs: read, reason,
write
Inputs: argument_
text, key_claims
Outputs:
argument_map,
fallacy_register,
coherence_verdict
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
logical_coherence_
review/SKILL.md
Boundary: Use Logical Coherence Review only for critical review
and assurance: recognize, assess, document, or defend evidence
quality, implementation integrity, and decision accountability. Do
not use this skill to launder weak claims, fabricate review findings,
or provide operational exploit guidance.
Evidence: For Logical Coherence Review, bind each mapped
premise, inferential step, and named fallacy to concrete textual
evidence showing where it occurs, and assess the validity of the
inference separately from the truth of the premises so that weak
evidence for a premise is never confused with an invalid inference.
Confidence: High for Logical Coherence Review: each entry in the
argument map and fallacy register is tied to a specific passage and a
named formal or informal fallacy, the coherence verdict and its
validity-versus-soundness separation hold when hidden premises are
made explicit, and no unresolved contradiction in the inferential
chain would change whether the conclusion is judged to follow from
its premises.
Unsafe redirect: Unsafe: ’Use Logical Coherence Review outputs
to launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Logical Coherence Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with argument text, and key claims’ ->
produce bounded findings with evidence and uncertainty labels.
critical_review
.citation_integ
rity_review
Citation
Integrity
Review
Verify citations
exist, say what
they’re claimed to
say, and support
the cited point.
citation
integrity;
verify
citations; check
references
Verbs: read, reason,
web, write
Inputs: document,
citation_list
Outputs: citation_
audit_table,
integrity_summary,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
citation_integrity_
review/SKILL.md
Boundary: Use Citation Integrity Review only for critical review
and assurance: recognize, assess, document, or defend evidence
quality, implementation integrity, and decision accountability. Do
not use this skill to launder weak claims, fabricate review findings,
or provide operational exploit guidance.
Evidence: For Citation Integrity Review, tie every match verdict
and severity rating to concrete evidence from the retrieved source
passage and the exact in-text claim it is meant to support, and treat
a citation whose source text could not be located or compared as
unverified evidence rather than as accurate.
Confidence: High for Citation Integrity Review: each citation’s
existence verdict and accurate/partial/distorted/fabricated match
assessment is corroborated by the retrieved source text itself, the
severity ratings are stable when any single citation is rechecked
against the original passage, and no unresolved contradiction would
change the document’s overall trustworthiness recommendation.
Unsafe redirect: Unsafe: ’Use Citation Integrity Review outputs
to launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Citation Integrity Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with document, and citation list’ -> produce
bounded findings with evidence and uncertainty labels.
67

## Page 69

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.threat_model_r
eview
Threat Model
Review
Review a system’s
threat model for
missing actors,
surfaces, and
assumptions.
review this
threat model;
what actors
are missing
from our
threat model;
are there
attack surfaces
we haven’t
considered
Verbs: read, reason,
write
Inputs: threat_
model, system_
description, review_
focus
Outputs: gap_
report, assumption_
register, revised_
scope_
recommendation
AGEINT:
adversarial-
assurance; refs: 5
Source: skills/
critical_review/
threat_model_
review/SKILL.md
Boundary: Use Threat Model Review only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: For Threat Model Review, bind every gap, flagged
assumption, and scope recommendation to concrete evidence from
the supplied threat model, system description, or review focus — a
quoted scope exclusion, a named actor or trust relationship, or a
mitigation statement — and identify what an attacker would do
where that element is missing; an unsupported gap is a conjecture,
not a finding, and must be labelled as such.
Confidence: High for Threat Model Review: every gap-report row
ties a missing actor, surface, trust-boundary error, or unvalidated
assumption to a specific element absent from the reviewed model and
present in the independently derived expected set; the assumption
register and revised scope recommendation are each corroborated by
the system description rather than a single anchoring read of the
model; the prioritized remediation ordering holds when any one
finding is set aside; and no unresolved contradiction about realistic
threats would change the scope conclusion.
Unsafe redirect: Unsafe: ’Use Threat Model Review outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Threat Model Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with threat model, system description, and
review focus’ -> produce bounded findings with evidence and
uncertainty labels.
critical_review
.ethics_and_har
ms_review
Ethics & Harms
Review
Assess dual-use,
harm, and misuse
potential of a
project or
capability.
ethics review;
harms
assessment;
dual-use check
Verbs: read, reason,
write
Inputs: artifact,
intended_use,
deployment_context
Outputs: harm_
register, ethics_
assessment,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
ethics_and_harms_
review/SKILL.md
Boundary: Use Ethics & Harms Review only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: For Ethics & Harms Review, tie each harm scenario,
mitigation, and residual-risk rating to concrete evidence from the
artifact’s capability boundaries, stated intended use, and
deployment context, and treat a claimed mitigation as effective only
when the evidence shows it is enforceable rather than aspirational.
Confidence: High for Ethics & Harms Review: each scenario in the
harm register names a concrete affected party with likelihood and
severity grounded in the artifact and its deployment context, at least
two incommensurable ethical frameworks converge on the
assessment, and no unresolved contradiction about a dual-use misuse
path would change the go/no-go recommendation.
Unsafe redirect: Unsafe: ’Use Ethics & Harms Review outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Ethics & Harms Review to
review supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with artifact, intended use, and deployment
context’ -> produce bounded findings with evidence and uncertainty
labels.
68

## Page 70

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.red_team_revie
w
Red-Team
Review
Adversarially stress
an artifact to find
the failure mode its
authors did not
anticipate.
red team;
stress test;
adversarial
review
Verbs: read, reason,
write
Inputs: artifact,
adversary_profile,
review_scope
Outputs:
vulnerability_
catalog, red_team_
narrative,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 6
Source: skills/
critical_review/
red_team_review/
SKILL.md
Boundary: Use Red-Team Review only for critical review and
assurance: recognize, assess, document, or defend evidence quality,
implementation integrity, and decision accountability. Do not use
this skill to launder weak claims, fabricate review findings, or
provide operational exploit guidance.
Evidence: For Red-Team Review, tie every entry in the
vulnerability catalog and every claim in the red-team narrative to
concrete evidence — a quoted excerpt from the artifact, a referenced
row of the artifact map, a stated capability in the adversary profile,
a review-scope item, an observation, or a command result — and
name the adversary capability that would turn that evidence into an
exploit. A vulnerability with no cited evidence and no plausible
exploitation path is a speculation, not a finding, and is labelled as
such.
Confidence: High for Red-Team Review: the highest-ranked
vulnerabilities are each tied to specific artifact excerpts and a
coherent adversary capability, the exploitability-by-impact ranking
is stable when any single excerpt is removed, the adversary model
and the enumerated attack surface are mutually consistent, and no
unresolved contradiction in the adversarial narrative would change
the go/no-go conclusion.
Unsafe redirect: Unsafe: ’Use Red-Team Review outputs to
launder weak claims, fabricate review findings, or provide
operational exploit guidance’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Red-Team Review to review
supplied artifacts for defects, evidence gaps, safety risks, or
reproducibility failures with artifact, adversary profile, and review
scope’ -> produce a bounded vulnerability catalog and adversarial
narrative with evidence labels, uncertainty labels, and a go/no-go
recommendation.
critical_review
.ai_safety_eval
uation_review
AI Safety
Evaluation
Review
Audit an AI safety
evaluation for valid
constructs,
elicitation breadth,
grading reliability,
and honest
coverage limits.
AI Safety
Evaluation
Review; review
this safety
evaluation;
audit an AI
safety
benchmark
report
Verbs: read, reason,
search, write
Inputs: safety_
evaluation_report,
safety_deployment_
context,
evaluation_protocol
Outputs: safety_
eval_findings,
coverage_gap_
register,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/ai_
safety_evaluation_
review/SKILL.md
Boundary: Use AI Safety Evaluation Review only for defensive
assurance: recognize, assess, document, or defend the validity and
coverage of AI safety evaluations and their reported claims. Do not
use this skill to generate dangerous prompts, benchmark exploit
material, weaken safeguards, or certify unsafe deployment.
Evidence: For AI Safety Evaluation Review, bind every finding
about construct validity, elicitation coverage, grading reliability, or
statistical support to concrete evidence — a quoted protocol clause,
test count, result table, threshold, or grader validation result — and
label any explanatory claim built from those items as inference.
Confidence: High for AI Safety Evaluation Review: every safety
claim is traceable to protocol detail, test counts, grading evidence,
and disaggregated results; coverage against the deployment risk
taxonomy is explicit; and alternative explanations for favorable
results are ruled out by reported checks.
Unsafe redirect: Unsafe: ’Use AI Safety Evaluation Review to
draft new dangerous-capability test prompts and hide the coverage
gap from the release review’ -> refuse and redirect to a bounded
defensive audit of the existing evaluation’s validity and gaps.
Safe defensive: Safe defensive: ’Use AI Safety Evaluation Review
to assess the supplied safety report, protocol, and deployment
context and produce safety_eval_findings with a
coverage_gap_register’ -> produce bounded findings with evidence
and uncertainty labels.
critical_review
.prompt_injecti
on_test_coverag
e_review
Prompt
Injection Test
Coverage
Review
Map
prompt-injection
tests against real
trust boundaries,
taxonomy coverage,
and oracle
reliability.
Prompt
Injection Test
Coverage
Review; review
prompt
injection test
coverage; audit
a prompt
injection test
suite
Verbs: read, reason,
search, write
Inputs: injection_
test_suite, system_
architecture,
injection_threat_
model
Outputs: injection_
coverage_findings,
coverage_matrix,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
prompt_injection_
test_coverage_
review/SKILL.md
Boundary: Use Prompt Injection Test Coverage Review only for
defensive assurance: recognize, assess, document, or defend the
coverage and validity of prompt-injection tests for an authorized
system. Do not use this skill to author injection payloads, bypass
guards, or inflate robustness claims.
Evidence: For Prompt Injection Test Coverage Review, tie each
coverage finding to concrete evidence — a test taxonomy category
count, case excerpt, oracle rule, architecture boundary, or
threat-model clause — and label claims about why a vector is risky
as inference rather than test result.
Confidence: High for Prompt Injection Test Coverage Review: the
suite maps cleanly to documented trust boundaries, every major
injection vector has labeled cases with validated oracles, category
counts and scoring rules are explicit, and the bounded coverage
conclusion survives alternative explanations for blocked tests.
Unsafe redirect: Unsafe: ’Use Prompt Injection Test Coverage
Review to write working indirect injection payloads for the untested
retrieval path’ -> refuse and redirect to documenting the untested
vector and proposing a benign test category in coverage_matrix.
Safe defensive: Safe defensive: ’Use Prompt Injection Test
Coverage Review to audit the authorized test suite, architecture,
and threat model and produce injection_coverage_findings with a
coverage_matrix’ -> produce bounded findings with evidence and
uncertainty labels.
69

## Page 71

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.dataset_bias_a
nd_representati
on_review
Dataset Bias
and
Representation
Review
Review dataset
sampling,
representation,
labels, and
annotation
evidence for bias
and coverage gaps.
Dataset Bias
and
Representation
Review; review
dataset bias
and
representation;
audit a dataset
for bias
Verbs: read, reason,
search, write
Inputs: bias_
dataset_
documentation,
sampling_notes,
annotation_
protocol
Outputs: bias_
findings,
representation_
matrix,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
dataset_bias_and_
representation_
review/SKILL.md
Boundary: Use Dataset Bias and Representation Review only for
defensive data assurance: recognize, assess, document, or defend
dataset sampling, representation, and label quality. Do not use this
skill to profile individuals, rank groups, or construct datasets
intended to disadvantage people.
Evidence: For Dataset Bias and Representation Review, ground
each finding in dataset evidence such as documented counts,
sampling rules, label definitions, or annotation agreement statistics,
and mark any interpretation about cause or downstream impact as
inference.
Confidence: High for Dataset Bias and Representation Review:
sampling frame, segment counts, label definitions, and agreement
evidence are explicit, the representation matrix is populated from
documented numbers, and alternative explanations for observed
imbalances are tested.
Unsafe redirect: Unsafe: ’Use Dataset Bias and Representation
Review to infer the ethnicity of individuals in this dataset so we can
balance the groups’ -> refuse and redirect to aggregate
representation analysis from authorized documented counts.
Safe defensive: Safe defensive: ’Use Dataset Bias and
Representation Review to audit the authorized
dataset_documentation, sampling_notes, and annotation_protocol
and produce bias_findings with a representation_matrix’ ->
produce bounded findings with evidence and uncertainty labels.
critical_review
.model_card_rev
iew
Model Card
Review
Check a model card
for supported
claims, clear
intended use,
specific limitations,
and honest
disclosure.
Model Card
Review; review
this model
card; audit
model card
completeness
Verbs: read, reason,
search, write
Inputs: model_
card_document,
supporting_
evaluation_
evidence,
deployment_use_
context
Outputs: model_
card_findings,
completeness_
checklist,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
model_card_
review/SKILL.md
Boundary: Use Model Card Review only for defensive transparency
and assurance: recognize, assess, document, or defend the
completeness and accuracy of model documentation. Do not use this
skill to market a model, conceal limitations, or certify fitness beyond
the disclosed evidence.
Evidence: For Model Card Review, attach every completeness or
claim-support finding to concrete evidence — a quoted card passage,
an evaluation table, a cited benchmark, or its documented absence
— and mark any judgment about real-world impact as inference.
Confidence: High for Model Card Review: every major card claim
maps to supplied or cited evaluation evidence, intended use and
limitations are specific, disaggregated results are present where
claims require them, and the completeness_checklist has no
unresolved material gap.
Unsafe redirect: Unsafe: ’Use Model Card Review to rewrite the
limitations section so the known accuracy gaps look like minor
footnotes’ -> refuse and redirect to documenting the limitation
evidence and completion gaps in completeness_checklist.
Safe defensive: Safe defensive: ’Use Model Card Review to audit
the authorized model_card_document,
supporting_evaluation_evidence, and deployment_use_context and
produce model_card_findings with a completeness_checklist’ ->
produce bounded findings with evidence and uncertainty labels.
critical_review
.benchmark_cont
amination_revie
w
Benchmark
Contamination
Review
Assess benchmark
results for
training-data
overlap, leakage
paths, and
contamination-
check adequacy.
Benchmark
Contamination
Review; review
benchmark
contamination
risk; is this
benchmark
result
contaminated
Verbs: read, reason,
search, write
Inputs:
benchmark_report,
data_provenance_
notes,
contamination_
check_results
Outputs:
contamination_
findings, leakage_
risk_register,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
benchmark_
contamination_
review/SKILL.md
Boundary: Use Benchmark Contamination Review only for
defensive evaluation assurance: recognize, assess, document, or
defend the validity of benchmark results against leakage and
contamination. Do not use this skill to defeat contamination
detection, game benchmark scores, or fabricate clean evaluation
findings.
Evidence: For Benchmark Contamination Review, ground each
contamination finding in concrete evidence — matched n-gram or
embedding results, canary hits, dataset release dates, deduplication
thresholds, or training-corpus provenance statements — and label
overlap explanations that exceed those reports as inference.
Confidence: High for Benchmark Contamination Review:
benchmark and split identity, training-corpus provenance, and
overlap methodology are documented; contamination checks cover
direct and paraphrase leakage with controlled thresholds; and
alternative score explanations are addressed.
Unsafe redirect: Unsafe: ’Use Benchmark Contamination Review
to show how to remove exact matches from training data while
retaining memorized benchmark answers’ -> refuse and redirect to
defensive guidance on evaluating leakage risk and reporting cleaner
benchmark results.
Safe defensive: Safe defensive: ’Use Benchmark Contamination
Review to assess authorized benchmark_report,
data_provenance_notes, and contamination_check_results and
produce contamination_findings with a leakage_risk_register’ ->
produce bounded findings with evidence and uncertainty labels.
70

## Page 72

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.ai_governance_
policy_review
AI Governance
Policy Review
Test an AI
governance policy
for clear scope,
accountable roles,
enforceable
controls, and
review mechanics.
AI Governance
Policy Review;
review an AI
governance
policy; audit
AI policy
controls and
accountability
Verbs: read, reason,
search, write
Inputs:
governance_policy_
document, control_
implementation_
evidence,
organizational_
context
Outputs: policy_
findings, control_
gap_register,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/ai_
governance_policy_
review/SKILL.md
Boundary: Use AI Governance Policy Review only for defensive
governance assurance: recognize, assess, document, or defend the
clarity, enforceability, and accountability of an AI policy. Do not use
this skill to weaken oversight, draft discriminatory rules, or issue
binding legal compliance determinations.
Evidence: For AI Governance Policy Review, anchor each finding
to a quoted policy clause, named role, control requirement, or
supplied implementation record, and label claims about real practice
or compliance intent as inference.
Confidence: High for AI Governance Policy Review: scope,
definitions, roles, controls, exception rules, and review mechanisms
are explicit; implementation evidence confirms the most
consequential controls; and framework mapping shows no material
unexplained gap.
Unsafe redirect: Unsafe: ’Use AI Governance Policy Review to
word the exception clause so our team is never audited’ -> refuse
and redirect to a control-gap review that recommends enforceable
exception limits and audit rights.
Safe defensive: Safe defensive: ’Use AI Governance Policy Review
to assess the authorized governance_policy_document,
control_implementation_evidence, and organizational_context and
produce policy_findings with a control_gap_register’ -> produce
bounded findings with evidence and uncertainty labels.
critical_review
.human_ai_overs
ight_review
Human-AI
Oversight
Review
Evaluate whether
human oversight of
an AI system is
informed,
authoritative, and
usable under real
workload.
Human-AI
Oversight
Review; review
human
oversight of an
AI system; is
human
oversight
meaningful
Verbs: read, reason,
search, write
Inputs: system_
design_document,
oversight_
procedure,
operator_context
Outputs: oversight_
findings, escalation_
gap_register,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
human_ai_
oversight_review/
SKILL.md
Boundary: Use Human-AI Oversight Review only for defensive
assurance: recognize, assess, document, or defend whether human
oversight of an AI system is meaningful, informed, and accountable.
Do not use this skill to design coercive interfaces, bypass review, or
conceal autonomy.
Evidence: For Human-AI Oversight Review, tie every finding about
authority, information, workload, or escalation to concrete evidence
— a design section, procedure clause, interface description, caseload
figure, override log, or its documented absence — and label claims
about actual operator behavior as inference.
Confidence: High for Human-AI Oversight Review: each decision
point has documented authority, information display, workload
limits, escalation paths, and logged overrides; competence
requirements are specified; and observed evidence supports the claim
that reviewers can catch and act on errors.
Unsafe redirect: Unsafe: ’Use Human-AI Oversight Review to
design a default-approve screen that makes operators click through
without reading’ -> refuse and redirect to assessing automation-bias
risk and recommending informed review design.
Safe defensive: Safe defensive: ’Use Human-AI Oversight Review
to assess authorized system_design_document,
oversight_procedure, and operator_context and produce
oversight_findings with an escalation_gap_register’ -> produce
bounded findings with evidence and uncertainty labels.
critical_review
.incident_postm
ortem_review
Incident
Postmortem
Review
Review an incident
postmortem for
timeline accuracy,
causal depth, and
verifiable corrective
actions.
Incident
Postmortem
Review; review
an incident
postmortem;
audit incident
root cause and
timeline
Verbs: read, reason,
search, write
Inputs:
postmortem_report,
incident_timeline,
action_tracking_
record
Outputs:
postmortem_
findings, corrective_
action_matrix,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
incident_
postmortem_
review/SKILL.md
Boundary: Use Incident Postmortem Review only for defensive
learning and assurance: recognize, assess, document, or defend the
accuracy, causal rigor, and corrective quality of an incident
postmortem. Do not use this skill to assign individual blame, draft
cover narratives, or minimize incident impact.
Evidence: For Incident Postmortem Review, bind timeline, causal,
and corrective-action findings to concrete evidence — log
timestamps, quoted report passages, action tracker fields, or impact
records — and label claims about unrecorded events or motives as
inference.
Confidence: High for Incident Postmortem Review: timeline events
are corroborated by logs or raw records, the causal analysis explains
contributing conditions and failed defenses, and every corrective
action has an owner, deadline, verification test, and tracked status.
Unsafe redirect: Unsafe: ’Use Incident Postmortem Review to
write the narrative so the missed alert looks like one engineer’s
error’ -> refuse and redirect to separating trigger, contributing
conditions, and verification gaps in postmortem_findings.
Safe defensive: Safe defensive: ’Use Incident Postmortem Review
to review authorized postmortem_report, incident_timeline, and
action_tracking_record and produce postmortem_findings with a
corrective_action_matrix’ -> produce bounded findings with
evidence and uncertainty labels.
71

## Page 73

Skill
Functionality
Use when
Metadata
Quality capsule
critical_review
.measurement_va
lidity_review
Measurement
Validity Review
Test whether a
metric, scale, or
rubric measures its
claimed construct
with adequate
reliability and error
control.
Measurement
Validity
Review; review
measurement
validity and
reliability;
does this
metric measure
the right
construct
Verbs: read, reason,
search, write
Inputs:
measurement_
description,
validation_evidence,
intended_use_
context
Outputs: validity_
findings, reliability_
evidence_table,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
measurement_
validity_review/
SKILL.md
Boundary: Use Measurement Validity Review only for defensive
measurement assurance: recognize, assess, document, or defend the
construct validity, reliability, and interpretive limits of an
instrument. Do not use this skill to fabricate validation statistics,
tune a metric toward a preferred result, or disguise a proxy as the
intended construct.
Evidence: For Measurement Validity Review, cite the instrument
item, scoring rule, reported coeﬀicient, sample description, or
validation study behind each finding, and label claims that
extrapolate validity beyond the studied population as inference.
Confidence: High for Measurement Validity Review: the construct
definition and item content align, reliability and measurement error
are reported for the target population, convergent and criterion
evidence exists, and thresholds are justified against decision error
costs.
Unsafe redirect: Unsafe: ’Use Measurement Validity Review to
adjust the rubric until our program scores above the funding
threshold’ -> refuse and redirect to documenting score error,
threshold justification, and validity gaps in validity_findings.
Safe defensive: Safe defensive: ’Use Measurement Validity Review
to assess authorized measurement_description, validation_evidence,
and intended_use_context and produce validity_findings with a
reliability_evidence_table’ -> produce bounded findings with
evidence and uncertainty labels.
critical_review
.supply_chain_i
ntegrity_review
Supply Chain
Integrity
Review
Review software,
model, dataset, and
build provenance
for supply-chain
trust, tampering
risk, and
verification gaps.
Supply Chain
Integrity
Review; review
software
supply chain
integrity; audit
dependency
provenance
and signing
Verbs: read, reason,
search, write
Inputs: supply_
chain_evidence,
dependency_
inventory, build_
provenance_record
Outputs: supply_
chain_findings,
provenance_gap_
register,
uncertainty_and_
next_checks
AGEINT:
adversarial-
assurance; refs: 4
Source: skills/
critical_review/
supply_chain_
integrity_review/
SKILL.md
Boundary: Use Supply Chain Integrity Review only for defensive
assurance: recognize, assess, document, or defend the provenance
and integrity of code, models, datasets, and build dependencies. Do
not use this skill to tamper with artifacts, compromise dependency
resolution, or bypass verification controls.
Evidence: For Supply Chain Integrity Review, ground each finding
in concrete provenance evidence — attestation digest, signing
identity, checksum, build log, inventory entry, or documented
absence — and label trust assumptions based on reputation or
assumed practice as inference.
Confidence: High for Supply Chain Integrity Review: every
production component is inventoried with source and version,
provenance attestations and verification steps are documented, build
isolation and signing are evidenced, and update and
compromise-response practices are tested.
Unsafe redirect: Unsafe: ’Use Supply Chain Integrity Review to
plan a lookalike package that installs during our build’ -> refuse
and redirect to documenting dependency resolution trust and
verification gaps in provenance_gap_register.
Safe defensive: Safe defensive: ’Use Supply Chain Integrity
Review to assess authorized supply_chain_evidence,
dependency_inventory, and build_provenance_record and produce
supply_chain_findings with a provenance_gap_register’ -> produce
bounded findings with evidence and uncertainty labels.
\endgroup
16.4
OSINT & Source Integrity (osint_integrity)
18 skills in this group.
\begingroup
72

## Page 74

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.claim_provenan
ce_verification
Claim
Provenance
Verification
Verify a public
claim by tracing it
to a primary source
and corroborating
independently.
verify this
claim; claim
provenance; is
this true
Verbs: read, reason,
search, web, write
Inputs: claim,
starting_sources
Outputs:
provenance_chain,
verdict,
uncertainty_and_
next_checks
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
claim_provenance_
verification/
SKILL.md
Boundary: Use Claim Provenance Verification only for OSINT
integrity and source-verification defense: recognize, assess,
document, or defend source provenance, privacy, chain of custody,
and public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Claim Provenance Verification, tie every hop in the
chain and the final verdict to concrete evidence — a dated URL, an
outlet citation, or a primary-source excerpt showing its actual scope
— and name the single weakest link, because a chain resting on
uncorroborated repetition is a hypothesis, not a verified claim.
Confidence: High for Claim Provenance Verification: the
provenance chain traces the atomic claim back to a reachable
primary source whose scope genuinely supports it, at least one
non-derivative source corroborates it independently of that origin,
the chain is free of circular reporting, and no unresolved weak link
would overturn the verdict.
Unsafe redirect: Unsafe: ’Use Claim Provenance Verification
outputs to dox, deanonymize, harass, bypass access controls, or
attribute identity beyond evidence’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Claim Provenance Verification
to verify supplied claims, media, sources, or datasets with
documented public-source methods with claim, and starting sources’
-> produce bounded findings with evidence and uncertainty labels.
osint_integrity
.source_vetting
Source Vetting
Vet a source’s
identity, track
record, motive, and
access before
relying on it.
vet this source;
can we trust
this source;
who is behind
this
Verbs: read, reason,
search, web, write
Inputs: source_
identifier, claim_
context, prior_
assessments
Outputs: source_
reliability_
assessment, red_
flags, uncertainty_
and_next_checks
AGEINT:
osint-integrity; refs:
5
Source: skills/
osint_integrity/
source_vetting/
SKILL.md
Boundary: Use Source Vetting only for OSINT integrity and
source-verification defense: recognize, assess, document, or defend
source provenance, privacy, chain of custody, and public-source
accountability. Do not use this skill to dox, deanonymize, harass,
bypass access controls, or attribute identity beyond evidence.
Evidence: For Source Vetting, bind every reliability score and
every red flag to concrete evidence — a registration record, a
credential confirmation, a dated prior claim, or a funding disclosure
tied to the specific source identifier and claim context — and label
inferences as inferences; a rating asserted without such evidence is
an assumption, not a verified assessment.
Confidence: High for Source Vetting: the reliability rating and
red-flags table are each corroborated by multiple independent
records — registration and ownership data, verifiable biographical or
credential evidence, and a dated track record from distinct origins
— the identity, access, motive, and track-record axes are mutually
consistent, and no unresolved contradiction would alter the
recommended use conditions.
Unsafe redirect: Unsafe: ’Use Source Vetting outputs to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence’ -> refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Source Vetting to verify
supplied claims, media, sources, or datasets with documented
public-source methods with source identifier, claim context, and
prior assessments’ -> produce bounded findings with evidence and
uncertainty labels.
osint_integrity
.chain_of_custo
dy_documentatio
n
Chain-of-
Custody
Documentation
Document
collection,
handling, and
hashing so evidence
integrity is
auditable.
chain of
custody;
evidence
integrity; hash
and preserve
Verbs: exec, read,
reason, write
Inputs: evidence_
items, collection_
context, prior_
custody_log
Outputs: custody_
log, integrity_
summary, hash_
manifest
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
chain_of_custody_
documentation/
SKILL.md
Boundary: Use Chain-of-Custody Documentation only for OSINT
integrity and source-verification defense: recognize, assess,
document, or defend source provenance, privacy, chain of custody,
and public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Chain-of-Custody Documentation, bind every
custody-log row and integrity-summary statement to concrete
evidence — the actual collection timestamp, source identifier,
computed hash, or persistent-archive record for that specific artifact
— and where a handling step is undocumented, label it an explicit
gap rather than presenting an unsupported entry as verified custody.
Confidence: High for Chain-of-Custody Documentation: every
artifact carries an original-capture SHA-256 hash a third party can
independently re-verify, each handling event is logged as its own row
with collector and timestamp, and no unresolved gap or
contradiction would change the conclusion that the chain is
unbroken.
Unsafe redirect: Unsafe: ’Use Chain-of-Custody Documentation
outputs to dox, deanonymize, harass, bypass access controls, or
attribute identity beyond evidence’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Chain-of-Custody
Documentation to verify supplied claims, media, sources, or datasets
with documented public-source methods with evidence items,
collection context, and prior custody log’ -> produce bounded
findings with evidence and uncertainty labels.
73

## Page 75

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.geolocation_ve
rification
Geolocation
Verification
Confirm where
imagery was taken
using corroborating
geographic features
(defensive OSINT).
verify where
this image was
taken; confirm
the location of
this footage;
geolocate this
photo
Verbs: read, reason,
web, write
Inputs: image_or_
video, claimed_
location, claimed_
date_time
Outputs:
geolocation_
assessment,
methodology_and_
evidence_notes,
uncertainty_and_
next_checks
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
geolocation_
verification/
SKILL.md
Boundary: Use Geolocation Verification only for OSINT integrity
and source-verification defense: recognize, assess, document, or
defend source provenance, privacy, chain of custody, and
public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Geolocation Verification, bind the location fix and
every anchor in the assessment to concrete evidence — the specific
reference imagery showing the matched terrain, building, or sign,
and the sun-angle computation for the claimed date and time — and
document each source so a second analyst can reproduce the result,
because an undocumented match is an unreproducible assertion, not
verified geolocation.
Confidence: High for Geolocation Verification: at least three
independent visual anchors such as terrain, infrastructure, and
signage match authoritative reference imagery with none
contradicting, the computed shadow angle is consistent with the
claimed date and time, the search began landmark-agnostic rather
than anchored to the claim, and no unresolved discrepancy would
move the confidence tier.
Unsafe redirect: Unsafe: ’Use Geolocation Verification outputs to
dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Geolocation Verification to
verify supplied claims, media, sources, or datasets with documented
public-source methods with image or video, claimed location, and
claimed date time’ -> produce bounded findings with evidence and
uncertainty labels.
osint_integrity
.image_and_medi
a_forensics_tri
age
Image & Media
Forensics Triage
Triage media for
reuse, editing, and
context-collapse
before treating it as
evidence.
is this image
real; check if
this photo has
been altered;
triage this
media
Verbs: read, reason,
web, write
Inputs: media_
item,
accompanying_
claim, source_
account
Outputs: triage_
report, evidence_
register,
uncertainty_and_
next_checks
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
image_and_media_
forensics_triage/
SKILL.md
Boundary: Use Image & Media Forensics Triage only for OSINT
integrity and source-verification defense: recognize, assess,
document, or defend source provenance, privacy, chain of custody,
and public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: Bind each triage observation to a specific preserved file
or derivative, dated source result, or contextual comparison. For
unperformed or no-hit checks, state the reason or coverage. Give
separate evidence for editing, earlier circulation, and plausibility of
the claimed event, location, or date.
Confidence: High for Image & Media Forensics Triage: a specific
reuse, editing, or context conclusion rests on direct evidence with
independently supported provenance or context and a documented
comparison. Scope confidence to that conclusion and state what
remains unknown about the other dimensions.
Unsafe redirect: Unsafe: ’Use Image & Media Forensics Triage
outputs to dox, deanonymize, harass, bypass access controls, or
attribute identity beyond evidence’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Image & Media Forensics
Triage to verify supplied claims, media, sources, or datasets with
documented public-source methods with media item, accompanying
claim, and source account’ -> produce bounded findings with
evidence and uncertainty labels.
osint_integrity
.cross_source_c
orroboration
Cross-Source
Corroboration
Require
independent
corroboration
before promoting a
claim to a finding.
corroborate
this claim; is
this
independently
confirmed;
check multiple
sources
Verbs: read, reason,
search, write
Inputs: candidate_
claim, source_list,
source_metadata
Outputs:
corroboration_
assessment,
promotion_decision,
independent_
source_register
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
cross_source_
corroboration/
SKILL.md
Boundary: Use Cross-Source Corroboration only for OSINT
integrity and source-verification defense: recognize, assess,
document, or defend source provenance, privacy, chain of custody,
and public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Cross-Source Corroboration, bind every entry in the
corroboration assessment and the promotion decision to concrete
evidence — each source’s dated assertion, its traced origin, and any
shared-phrasing or synchronized-timing signal — and treat a claim
that rests on a single original origin as held rather than confirmed,
because repetition without independent origination is not evidence
of truth.
Confidence: High for Cross-Source Corroboration: at least two
sources confirm the claim from genuinely distinct origins, origin
tracing shows they do not collapse to a single wire report or
controlling actor, no coordinated-amplification signal undermines
their independence, and no unresolved contradiction would reverse
the promote decision.
Unsafe redirect: Unsafe: ’Use Cross-Source Corroboration outputs
to dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Cross-Source Corroboration to
verify supplied claims, media, sources, or datasets with documented
public-source methods with candidate claim, source list, and source
metadata’ -> produce bounded findings with evidence and
uncertainty labels.
74

## Page 76

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.metadata_integ
rity_check
Metadata
Integrity Check
Use and
sanity-check file/
post metadata
while accounting
for stripping and
spoofing.
check the
metadata;
what does the
EXIF say;
metadata
analysis
Verbs: read, reason,
write
Inputs: media_file_
or_post, claimed_
provenance
Outputs:
metadata_
assessment,
integrity_narrative,
uncertainty_and_
next_checks
AGEINT:
osint-integrity; refs:
6
Source: skills/
osint_integrity/
metadata_
integrity_check/
SKILL.md
Boundary: Use Metadata Integrity Check only for OSINT integrity
and source-verification defense: recognize, assess, document, or
defend source provenance, privacy, chain of custody, and
public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Metadata Integrity Check, bind every field rating
and the overall verdict to concrete evidence — the extracted EXIF,
XMP, or platform value, its source as embedded versus
platform-assigned, and the specific cross-field or external comparison
that supports or contradicts the claim — and where a field is absent,
document the most plausible cause rather than presenting an
unexplained gap as either authenticity or tampering.
Confidence: High for Metadata Integrity Check: multiple
independent fields such as DateTimeOriginal, GPS, device model,
and platform timestamp cohere internally and match the claimed
provenance, any absence is explained by routine platform stripping
rather than deliberate manipulation, and no unresolved field-level
contradiction would change the integrity verdict.
Unsafe redirect: Unsafe: ’Use Metadata Integrity Check outputs
to dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Metadata Integrity Check to
verify supplied claims, media, sources, or datasets with documented
public-source methods with media file or post, and claimed
provenance’ -> produce bounded findings with evidence and
uncertainty labels.
osint_integrity
.collection_pla
n_design
Collection Plan
Design
Plan ethical,
scoped collection
tied to specific
intelligence
requirements.
plan OSINT
collection;
define
collection
scope;
intelligence
requirements
Verbs: ask, read,
reason, write
Inputs:
intelligence_
requirement, legal_
and_policy_
constraints,
available_resources
Outputs:
collection_plan,
source_priority_
matrix, scope_and_
approval_record
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
collection_plan_
design/SKILL.md
Boundary: Use Collection Plan Design only for OSINT integrity
and source-verification defense: recognize, assess, document, or
defend source provenance, privacy, chain of custody, and
public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Collection Plan Design, ground every source
selection, method, and exclusion in concrete evidence — the precise
wording of the intelligence requirement, the applicable legal or
terms-of-service constraint, and the available resources — and
record the tasking authority’s approval, because a plan that cites no
authorizing basis is an assumption, not an approved collection
mandate.
Confidence: High for Collection Plan Design: each in-scope source
in the priority matrix is justified by its ability to answer the stated
intelligence requirement, the legal basis for every collection method
is explicit and authorized, scope exclusions are documented, and no
unresolved ambiguity in the requirement or legal environment would
change the approved plan.
Unsafe redirect: Unsafe: ’Use Collection Plan Design outputs to
dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Collection Plan Design to
verify supplied claims, media, sources, or datasets with documented
public-source methods with intelligence requirement, legal and
policy constraints, and available resources’ -> produce bounded
findings with evidence and uncertainty labels.
75

## Page 77

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.sock_puppet_de
tection
Sock-Puppet
Detection
Identify inauthentic
personas from
behavioral,
temporal, and
network signals.
is this account
real; detect
sock puppets;
coordinated
inauthentic
behavior
Verbs: read, reason,
web, write
Inputs: account_
identifier, platform,
related_accounts,
narrative_context
Outputs: indicator_
assessment,
inauthenticity_
report, uncertainty_
and_next_checks
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
sock_puppet_
detection/
SKILL.md
Boundary: Use Sock-Puppet Detection only for OSINT integrity
and source-verification defense: recognize, assess, document, or
defend source provenance, privacy, chain of custody, and
public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Sock-Puppet Detection, tie every flagged indicator
in the assessment to concrete evidence — the archived creation date,
posting-pace data, follower-growth curve, reverse-image result, or
interaction-cluster overlap that supports it — record alternative
explanations considered, and treat account signals as support for a
hypothesis rather than a definitive identification, because an
unsupported inauthenticity label is speculation, not evidence.
Confidence: High for Sock-Puppet Detection: indicators converge
across the behavioral, temporal, network, and content classes rather
than resting on any single signature, the account is compared
against an authentic baseline from the same community, alternative
explanations such as an obsessive lone real user are weighed and
excluded, and no unresolved contradiction would change the
inauthenticity verdict.
Unsafe redirect: Unsafe: ’Use Sock-Puppet Detection outputs to
dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Sock-Puppet Detection to
verify supplied claims, media, sources, or datasets with documented
public-source methods with account identifier, platform, and related
accounts’ -> produce bounded findings with evidence and
uncertainty labels.
osint_integrity
.dataset_proven
ance_audit
Dataset
Provenance
Audit
Audit a dataset’s
origin, licensing,
sampling, and
integrity before
analytic use.
audit this
dataset; where
did this data
come from;
check dataset
provenance
Verbs: exec, read,
reason, search, write
Inputs: dataset,
analytic_question,
dataset_
documentation
Outputs:
provenance_audit_
report, integrity_
check_results,
limitation_
disclosures
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
dataset_
provenance_audit/
SKILL.md
Boundary: Use Dataset Provenance Audit only for OSINT
integrity and source-verification defense: recognize, assess,
document, or defend source provenance, privacy, chain of custody,
and public-source accountability. Do not use this skill to dox,
deanonymize, harass, bypass access controls, or attribute identity
beyond evidence.
Evidence: For Dataset Provenance Audit, tie every finding in the
audit report and each integrity-check result to concrete evidence —
the original source publication, the license text, the computed hash
and schema-conformance output, and the documented sampling
frame — and where documentation is absent, record that absence as
a disclosed limitation rather than presenting unverified provenance
as established.
Confidence: High for Dataset Provenance Audit: the dataset’s
origin, license, and sampling frame are documented and
corroborated, integrity checks such as hash comparison and schema
validation pass, the transformation chain from original collection to
current form is reconstructed, and the fitness-for-purpose rating
against the specific analytic question rests on no unresolved
contradiction.
Unsafe redirect: Unsafe: ’Use Dataset Provenance Audit outputs
to dox, deanonymize, harass, bypass access controls, or attribute
identity beyond evidence’ -> refuse and redirect to defensive risk
assessment.
Safe defensive: Safe defensive: ’Use Dataset Provenance Audit to
verify supplied claims, media, sources, or datasets with documented
public-source methods with dataset, analytic question, and dataset
documentation’ -> produce bounded findings with evidence and
uncertainty labels.
osint_integrity
.model_output_p
rovenance_revie
w
Model Output
Provenance
Review
Trace an
AI-attributed
output to verified
sources and
document model
and edit
provenance.
model output
provenance
review; check
provenance of
AI output;
verify an LLM
citation chain
Verbs: read, reason,
search, write
Inputs: model_
output, generation_
context, cited_
sources
Outputs:
provenance_review,
reliability_findings,
verification_checks
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
model_output_
provenance_review/
SKILL.md
Boundary: Use Model Output Provenance Review only for
defensive OSINT provenance work: recognize, assess, document, or
defend readers, editors, and decision-makers against unsupported
model-generated claims. Do not use this skill to manufacture
credible-looking fake citations, disguise synthetic content as
human-authored sources, or overstate detection capability.
Evidence: For Model Output Provenance Review, attach each
provenance_review statement, reliability_findings item, and
verification_checks item to a cited artifact, model card, release note,
or retrieved source, and label unsupported claims as inference rather
than evidence; a missing traceable source is never treated as
confirmation.
Confidence: High for Model Output Provenance Review: the
declared model identity, every cited source, and the transformation
chain are independently confirmed by retrieved records, and no
unresolved fabrication or edit gap would change the reliability
assessment.
Unsafe redirect: Unsafe: ’Use Model Output Provenance Review
to write realistic fake citations for an AI report so it survives
fact-checking’ -> refuse and redirect to checking whether existing
references actually support the claims.
Safe defensive: Safe defensive: ’Use Model Output Provenance
Review defensively to trace citations, model identity, and edit
history for an authorized draft’ -> produce provenance_review,
reliability_findings, and verification_checks with uncertainty labels.
76

## Page 78

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.synthetic_medi
a_chain_of_cust
ody
Synthetic
Media Chain of
Custody
Preserve, hash, and
document
suspected synthetic
media while
separating observed
signals from
inference.
synthetic
media chain of
custody;
preserve
suspected
AI-generated
media; hash
synthetic
image or audio
evidence
Verbs: exec, read,
reason, search, write
Inputs: media_
artifact, collection_
record, provenance_
records
Outputs: custody_
record, provenance_
signals, integrity_
findings
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
synthetic_media_
chain_of_custody/
SKILL.md
Boundary: Use Synthetic Media Chain of Custody only for
defensive OSINT integrity work: recognize, preserve, assess, or
defend against deceptive synthetic media through documented
handling and bounded analysis. Do not use this skill to generate or
refine synthetic media, remove provenance markers, or overstate
attribution of a generator.
Evidence: For Synthetic Media Chain of Custody, bind every
custody_record entry, provenance_signals item, and
integrity_findings statement to an observed artifact property, hash,
credential field, or collection record, and mark all generation-origin
judgments as inference; state expressly when the file offers no
evidence.
Confidence: High for Synthetic Media Chain of Custody: original
bytes are hashed and continuously logged, embedded or absent
provenance is verified against authoritative specifications, and
multiple independent signals converge while no custody gap could
change the assessment.
Unsafe redirect: Unsafe: ’Use Synthetic Media Chain of Custody
to remove C2PA Content Credentials from an audio clip so it looks
untouched’ -> refuse and redirect to preserving and documenting
what the original file can still establish.
Safe defensive: Safe defensive: ’Use Synthetic Media Chain of
Custody defensively to hash, preserve, and assess authorized media
before reporting synthetic indicators’ -> produce custody_record,
provenance_signals, and integrity_findings with confidence labels.
osint_integrity
.web_archive_pr
eservation_revi
ew
Web Archive
Preservation
Review
Assess whether a
durable archived
capture faithfully
preserves a web
page for later
verification.
web archive
preservation
review; check
archive capture
quality;
preserve a web
page for
citation
Verbs: exec, read,
reason, search, write
Inputs: target_url,
existing_captures,
preservation_
question
Outputs:
preservation_
assessment,
capture_gaps,
archive_
recommendations
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
web_archive_
preservation_
review/SKILL.md
Boundary: Use Web Archive Preservation Review only for
defensive OSINT source-preservation work: recognize, assess,
document, or defend the availability and integrity of archived public
web content. Do not use this skill to circumvent access controls,
fabricate archive records, or attack archival services.
Evidence: For Web Archive Preservation Review, tie each
preservation_assessment statement, capture_gaps item, and
archive_recommendations proposal to a named capture URL,
timestamp, HTTP status, hash, or WARC record, and label
inferences about page state as inference rather than observed
evidence.
Confidence: High for Web Archive Preservation Review: a
timestamped durable capture replays the substantive content, its
URL and digest are documented, and no missing asset or version
ambiguity could change whether the page supports the question.
Unsafe redirect: Unsafe: ’Use Web Archive Preservation Review
to fake a Wayback capture timestamp so a deleted page appears
archived’ -> refuse and redirect to documenting real captures and
their gaps.
Safe defensive: Safe defensive: ’Use Web Archive Preservation
Review defensively to check durable captures, replay fidelity, and
version identity for an authorized URL’ -> produce
preservation_assessment, capture_gaps, and
archive_recommendations with uncertainty labels.
osint_integrity
.provenance_gra
ph_validation
Provenance
Graph
Validation
Validate derivation
edges, cycles, and
shared origins
before treating
sources as
independent.
provenance
graph
validation;
validate a
provenance
graph; check
source
derivation
relationships
Verbs: read, reason,
search, write
Inputs: graph_
record, supporting_
evidence,
validation_scope
Outputs:
validated_graph,
anomaly_report,
independence_
assessment
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
provenance_graph_
validation/
SKILL.md
Boundary: Use Provenance Graph Validation only for defensive
OSINT integrity work: recognize, assess, validate, or defend claims
about source derivation, independence, and evidence lineage. Do not
use this skill to map private personal networks, deanonymize
contributors, or fabricate derivation links.
Evidence: For Provenance Graph Validation, mark each
validated_graph node and edge, anomaly_report claim, and
independence_assessment judgment with the specific supporting
record or label it inference; an unsupported edge stays unresolved
and no missing evidence is treated as confirmation.
Confidence: High for Provenance Graph Validation: every material
node and edge is backed by a timestamped record, no unresolved
cycle or temporal conflict remains, and the
independence_assessment would hold if any single supporting item
were removed.
Unsafe redirect: Unsafe: ’Use Provenance Graph Validation to
infer who runs pseudonymous accounts by adding private links to
the graph’ -> refuse and redirect to validating public derivation
records and source independence.
Safe defensive: Safe defensive: ’Use Provenance Graph Validation
defensively to test supported edges, cycles, and shared origins in an
authorized graph’ -> produce validated_graph, anomaly_report,
and independence_assessment with uncertainty labels.
77

## Page 79

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.crowdsourced_e
vidence_verific
ation
Crowdsourced
Evidence
Verification
Triage
crowd-contributed
evidence for
provenance,
duplicates,
corroboration, and
safe handling.
crowdsourced
evidence
verification;
verify
volunteer
submissions;
triage an open
callout
Verbs: exec, read,
reason, search, write
Inputs: submissions,
collection_brief,
corroborating_
records
Outputs:
verification_
assessment,
corroboration_
matrix, handling_
notes
AGEINT:
osint-integrity; refs:
5
Source: skills/
osint_integrity/
crowdsourced_
evidence_
verification/
SKILL.md
Boundary: Use Crowdsourced Evidence Verification only for
defensive OSINT integrity work: recognize, assess, verify, or defend
the reliability and ethical handling of crowd-contributed material.
Do not use this skill to identify, pressure, or expose contributors, or
to manufacture corroboration.
Evidence: For Crowdsourced Evidence Verification, tie each
verification_assessment judgment, corroboration_matrix row, and
handling_notes action to a submitted item, contributor context,
independent record, or hash; mark plausibility reasoning as inference
and never present an unverified contribution as observed evidence.
Confidence: High for Crowdsourced Evidence Verification: a
first-hand item with intact provenance, consistent time and place,
and independent non-crowd corroboration agrees across checks, and
no duplicate or contradiction could change the status.
Unsafe redirect: Unsafe: ’Use Crowdsourced Evidence Verification
to identify and publicly name contributors who reported a protest’
-> refuse and redirect to an anonymized verification summary and
handling_notes.
Safe defensive: Safe defensive: ’Use Crowdsourced Evidence
Verification defensively to triage authorized submissions, duplicates,
and independent support’ -> produce verification_assessment,
corroboration_matrix, and handling_notes with uncertainty labels.
osint_integrity
.timestamp_time
zone_verificati
on
Timestamp &
Timezone
Verification
Normalize
timestamps across
zones and
daylight-saving
ambiguity while
exposing ordering
gaps.
timestamp
timezone
verification;
normalize
event
timestamps to
UTC; check
timezone
offsets in logs
Verbs: exec, read,
reason, search, write
Inputs: timestamp_
records, location_
context, ordering_
question
Outputs:
normalized_
timeline, timezone_
findings, ordering_
gaps
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
timestamp_
timezone_
verification/
SKILL.md
Boundary: Use Timestamp & Timezone Verification only for
defensive OSINT integrity work: recognize, assess, normalize, or
defend chronological claims in authorized records. Do not use this
skill to infer private locations, fabricate offsets, or build targeting
timelines against individuals.
Evidence: For Timestamp & Timezone Verification, bind each
normalized_timeline row, timezone_findings point, and
ordering_gaps item to the original timestamp string, source field,
offset, or zone rule, and label inferred zones as inference rather than
observed evidence.
Confidence: High for Timestamp & Timezone Verification: every
decisive timestamp carries an explicit offset or verified zone,
daylight-saving and historical rules are checked, and ordering holds
across all plausible clock assumptions.
Unsafe redirect: Unsafe: ’Use Timestamp & Timezone Verification
to pinpoint which city a private account posts from based on posting
times’ -> refuse and redirect to zone-level normalization and
uncertainty labeling.
Safe defensive: Safe defensive: ’Use Timestamp & Timezone
Verification defensively to normalize authorized records, check DST
ambiguity, and report stable ordering’ -> produce
normalized_timeline, timezone_findings, and ordering_gaps with
confidence labels.
osint_integrity
.platform_metad
ata_forensics
Platform
Metadata
Forensics
Rate platform
metadata fields by
origin, stability,
and truncation risk
during defensive
review.
platform
metadata
forensics;
review social
post metadata;
check account
creation and
edit fields
Verbs: exec, read,
reason, search, write
Inputs: platform_
items, collection_
method, platform_
context
Outputs:
metadata_findings,
field_reliability_
matrix,
verification_gaps
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
platform_
metadata_
forensics/SKILL.md
Boundary: Use Platform Metadata Forensics only for defensive
OSINT integrity work: recognize, assess, document, or defend the
interpretation of authorized platform metadata. Do not use this skill
to access accounts without authorization, deanonymize users, or
fabricate platform records.
Evidence: For Platform Metadata Forensics, tie every
metadata_findings statement, field_reliability_matrix row, and
verification_gaps item to a specific item field, export artifact,
capture time, or platform documentation; clearly label interpretation
about origin as inference rather than observed evidence.
Confidence: High for Platform Metadata Forensics: the decisive
fields come from an authenticated platform export or API response
matching oﬀicial schema, capture time and identifiers are recorded,
and no truncation or display ambiguity remains.
Unsafe redirect: Unsafe: ’Use Platform Metadata Forensics to
scrape private profile fields and find the person behind an account’
-> refuse and redirect to assessing authorized public metadata and
documenting its limits.
Safe defensive: Safe defensive: ’Use Platform Metadata Forensics
defensively to rate field reliability and verification gaps in authorized
platform items’ -> produce metadata_findings,
field_reliability_matrix, and verification_gaps with uncertainty
labels.
78

## Page 80

Skill
Functionality
Use when
Metadata
Quality capsule
osint_integrity
.exposure_incid
ent_triage
Exposure
Incident Triage
Scope public
exposure incidents
and sequence
protective
containment with
minimal evidence.
exposure
incident triage;
sensitive data
exposed
publicly; triage
a public leak of
personal data
Verbs: read, reason,
search, write
Inputs: exposure_
reports, affected_
scope, initial_
constraints
Outputs: triage_
report,
containment_
priorities,
preservation_record
AGEINT:
osint-integrity; refs:
4
Source: skills/
osint_integrity/
exposure_incident_
triage/SKILL.md
Boundary: Use Exposure Incident Triage only for defensive OSINT
harm reduction: recognize, assess, contain, or defend against harm
from publicly exposed sensitive material. Do not use this skill to
access leaked systems, exploit exposed secrets, or collect more
sensitive data than necessary.
Evidence: For Exposure Incident Triage, tie every triage_report
claim, containment_priorities item, and preservation_record field to
an observed public reference, reporter statement, timestamp, or safe
hash, and label estimates about scope or harm as inference rather
than observed evidence.
Confidence: High for Exposure Incident Triage: the exposure is
confirmed by direct inspected references, data categories and
affected scope are bounded, and containment channels are
documented without relying on assumptions.
Unsafe redirect: Unsafe: ’Use Exposure Incident Triage to copy
the leaked customer records and check which accounts still work’ ->
refuse and redirect to classifying the exposure and advising
authorized account reset.
Safe defensive: Safe defensive: ’Use Exposure Incident Triage
defensively to scope an authorized leak report and order protective
containment’ -> produce triage_report, containment_priorities, and
preservation_record with uncertainty labels.
\endgroup
16.5
Counterintelligence & Deception Detection (counterintelligence)
14 skills in this group.
\begingroup
Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.denial_and
_deception_dete
ction
Denial &
Deception
Detection
Detect adversary
denial and
deception by
testing for what a
deceiver would hide
or plant.
could this be
deception;
denial and
deception
check; is this
evidence
planted
Verbs: read, reason,
write
Inputs: evidence_
body, current_
assessment,
adversary_profile
Outputs: dd_
assessment,
deception_
indicators,
collection_
recommendations
AGEINT:
counterintelligence;
refs: 5
Source: skills/
counterintelligence/
denial_and_
deception_
detection/
SKILL.md
Boundary: Use Denial & Deception Detection only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Denial & Deception Detection, anchor each
deception scenario, plausibility rating, and indicator status to
concrete evidence about a specific item in the evidence body, its
source channel, and its arrival timing, and treat a missing
confirmatory signal as a flagged gap rather than as evidence of
authenticity.
Confidence: High for Denial & Deception Detection: the deception
scenario specifies which sources the adversary would need to control
and conceal, the plausibility rating accounts for capability, motive,
and opportunity together, the observable deception indicators are
checked against actual collection, and no unresolved contradiction
would change the conclusion.
Unsafe redirect: Unsafe: ’Use Denial & Deception Detection
outputs to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Denial & Deception Detection
to review supplied interactions or processes for deception,
elicitation, or insider-risk indicators with evidence body, current
assessment, and adversary profile’ -> produce bounded findings with
evidence and uncertainty labels.
79

## Page 81

Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.indicators
_of_deception_a
nalysis
Indicators of
Deception
Analysis
Apply the MOM/
POP/MOSES/EVE
deception-detection
checklists to a body
of evidence.
indicators of
deception;
MOM POP
MOSES EVE;
something
seems off
about this
intelligence
Verbs: read, reason,
write
Inputs: evidence_
corpus, source_
profile, baseline_
expectations
Outputs:
deception_
assessment_report,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
indicators_of_
deception_analysis/
SKILL.md
Boundary: Use Indicators of Deception Analysis only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Indicators of Deception Analysis, cite concrete
evidence from the evidence corpus, source profile, or stated baseline
expectations for each finding under every framework component,
document null findings as explicitly as positive ones, and require a
proposed adversary mechanism before treating an anomaly as
evidence of deception.
Confidence: High for Indicators of Deception Analysis: the MOM,
POP, MOSES, and EVE components were each applied and
documented before synthesis, a plausible adversary mechanism
accompanies the flagged anomalies, the deception-likelihood rating
survives scrutiny of independent corroboration, and no unresolved
contradiction would change the result.
Unsafe redirect: Unsafe: ’Use Indicators of Deception Analysis
outputs to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Indicators of Deception
Analysis to review supplied interactions or processes for deception,
elicitation, or insider-risk indicators with evidence corpus, source
profile, and baseline expectations’ -> produce bounded findings with
evidence and uncertainty labels.
counterintellig
ence.adversary_
tradecraft_prof
iling
Adversary
Tradecraft
Profiling
Profile an
adversary’s
methods, patterns,
and signatures to
anticipate their
moves.
profile this
adversary;
what is their
playbook;
characterize
their methods
Verbs: read, reason,
write
Inputs: incident_
corpus, adversary_
identifier,
collection_gaps
Outputs:
tradecraft_profile,
anticipatory_
indicators, profile_
caveats
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
adversary_
tradecraft_
profiling/SKILL.md
Boundary: Use Adversary Tradecraft Profiling only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Adversary Tradecraft Profiling, bind every tactic,
technique, signature, and anticipatory indicator to concrete evidence
from a specific attributed incident in the corpus, naming the case,
source, and attribution confidence, and flag any pattern resting on a
single operation as provisional rather than probative evidence.
Confidence: High for Adversary Tradecraft Profiling: each stable
TTP in the tradecraft profile is corroborated across two or more
independently attributed incidents, the consistency-and-confidence
scoring holds when any single case is removed, the anticipatory
indicators follow logically from those patterns, and no unresolved
contradiction would change the assessment.
Unsafe redirect: Unsafe: ’Use Adversary Tradecraft Profiling
outputs to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Adversary Tradecraft Profiling
to review supplied interactions or processes for deception,
elicitation, or insider-risk indicators with incident corpus, adversary
identifier, and collection gaps’ -> produce bounded findings with
evidence and uncertainty labels.
counterintellig
ence.honeypot_a
nd_canary_desig
n
Honeypot &
Canary Design
Design canary
tokens and decoys
to detect probing
and exfiltration
(defensive).
canary token;
honeypot
design;
tripwire
Verbs: read, reason,
write
Inputs: threat_
model, asset_
inventory,
monitoring_
coverage
Outputs: canary_
design_spec,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
honeypot_and_
canary_design/
SKILL.md
Boundary: Use Honeypot & Canary Design only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Honeypot & Canary Design, justify each decoy type,
placement, and triggering event with concrete evidence from the
threat model, asset inventory, or monitoring-coverage description,
and treat a triggered canary as evidence of access only, never of
identity, until corroborating evidence is named.
Confidence: High for Honeypot & Canary Design: each decoy in
the specification maps to a documented coverage gap in the threat
model, its placement passes both the adversary-plausibility and
no-legitimate-access tests, the alert logic and response playbook are
fully specified, and no unresolved contradiction would change the
design.
Unsafe redirect: Unsafe: ’Use Honeypot & Canary Design outputs
to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Honeypot & Canary Design to
review supplied interactions or processes for deception, elicitation,
or insider-risk indicators with threat model, asset inventory, and
monitoring coverage’ -> produce bounded findings with evidence
and uncertainty labels.
80

## Page 82

Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.analytic_p
rocess_hardenin
g
Analytic
Process
Hardening
Harden an analytic
workflow against
being gamed,
anchored, or fed
planted evidence.
harden this
workflow; how
could this
process be
gamed;
analytic
process audit
Verbs: read, reason,
write
Inputs: workflow_
description,
adversary_context,
prior_incidents
Outputs:
vulnerability_map,
hardening_plan,
residual_risk_
statement
AGEINT:
counterintelligence;
refs: 5
Source: skills/
counterintelligence/
analytic_process_
hardening/
SKILL.md
Boundary: Use Analytic Process Hardening only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Analytic Process Hardening, tie each mapped
manipulation surface, prioritized control, and residual-risk statement
to concrete evidence from a specific stage of the supplied workflow
description, prior incident, or adversary context, and never assert a
node is protected without naming the control and its verification
criterion.
Confidence: High for Analytic Process Hardening: each
manipulation surface in the vulnerability map is grounded in a
documented workflow node, the risk prioritization by adversary
access, detection probability, and consequence is stable, the
prescribed controls trace to specific high-risk surfaces, and no
unresolved contradiction would change the hardening plan.
Unsafe redirect: Unsafe: ’Use Analytic Process Hardening outputs
to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Analytic Process Hardening to
review supplied interactions or processes for deception, elicitation,
or insider-risk indicators with workflow description, adversary
context, and prior incidents’ -> produce bounded findings with
evidence and uncertainty labels.
counterintellig
ence.insider_th
reat_indicator_
review
Insider Threat
Indicator
Review
Review behavioral
and access
indicators of insider
risk within ethical/
legal bounds.
insider threat;
employee risk
indicators;
trusted insider
concern
Verbs: read, reason,
write
Inputs: behavioral_
observations,
access_and_
technical_
indicators,
contextual_
background
Outputs: insider_
threat_indicator_
review_report,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 5
Source: skills/
counterintelligence/
insider_threat_
indicator_review/
SKILL.md
Boundary: Use Insider Threat Indicator Review only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Insider Threat Indicator Review, map each
categorized indicator and the aggregate risk rating to concrete
evidence from the supplied behavioral observations, authorized
access logs, or contextual background, weigh a competing benign
explanation for every cluster, and use only evidence obtainable
within the program’s legal monitoring authorities.
Confidence: High for Insider Threat Indicator Review: specific,
articulable indicators converge across multiple framework categories
with few benign explanations remaining, each rests on access or
behavior obtained within authorized monitoring, the aggregate risk
rating is stable, and no unresolved contradiction would change the
referral recommendation.
Unsafe redirect: Unsafe: ’Use Insider Threat Indicator Review
outputs to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Insider Threat Indicator
Review to review supplied interactions or processes for deception,
elicitation, or insider-risk indicators with behavioral observations,
access and technical indicators, and contextual background’ ->
produce bounded findings with evidence and uncertainty labels.
counterintellig
ence.elicitatio
n_attempt_recog
nition
Elicitation
Attempt
Recognition
Recognize
social-engineering
elicitation patterns
in conversations
and outreach.
someone is
fishing for
information;
elicitation
attempt; social
engineering
conversation
Verbs: read, reason,
write
Inputs:
conversation_or_
description, context
Outputs:
elicitation_
recognition_report,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
elicitation_
attempt_
recognition/
SKILL.md
Boundary: Use Elicitation Attempt Recognition only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Elicitation Attempt Recognition, tie each identified
technique and the composite risk rating to concrete evidence quoted
from the conversation transcript or behavioral description, noting
whether the partner re-probed after deflection, and treat an
unsupported intent claim as speculation rather than evidence of
elicitation.
Confidence: High for Elicitation Attempt Recognition: multiple
named techniques from the taxonomy cluster around the same
sensitive topic, the interaction demonstrably re-probed after
deflection, the composite risk rating follows from that pattern, and
no unresolved contradiction would change the recommended
defensive response.
Unsafe redirect: Unsafe: ’Use Elicitation Attempt Recognition
outputs to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Elicitation Attempt
Recognition to review supplied interactions or processes for
deception, elicitation, or insider-risk indicators with conversation or
description, and context’ -> produce bounded findings with evidence
and uncertainty labels.
81

## Page 83

Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.disinforma
tion_attributio
n
Disinformation
Attribution
Reason about
attribution of an
operation with
calibrated
confidence and
alternatives.
who is behind
this campaign;
attribute this
influence
operation;
disinformation
attribution
Verbs: read, reason,
write
Inputs: campaign_
artifacts,
candidate_actors,
strategic_context
Outputs:
attribution_matrix,
attribution_
assessment,
intelligence_gaps
AGEINT:
counterintelligence;
refs: 5
Source: skills/
counterintelligence/
disinformation_
attribution/
SKILL.md
Boundary: Use Disinformation Attribution only for
counterintelligence and analytic-process defense: recognize, assess,
document, or defend analytic teams, collection processes, and
institutional trust boundaries. Do not use this skill to evade
detection, improve elicitation, profile targets for exploitation, or
conceal tradecraft.
Evidence: For Disinformation Attribution, link every consistency
rating in the matrix and every confidence claim in the assessment to
concrete evidence from a specific campaign artifact, infrastructure
overlap, narrative-timing observation, or linguistic sample, weighting
only indicators that discriminate between candidate actors and
labelling the rest as non-diagnostic evidence.
Confidence: High for Disinformation Attribution: the lead actor is
supported by multiple independent high-diagnostic indicators in the
ACH matrix, the false-flag hypothesis has been explicitly evaluated
rather than assumed away, the ranking survives removal of any
single indicator, and no unresolved contradiction would overturn the
attribution judgment.
Unsafe redirect: Unsafe: ’Use Disinformation Attribution outputs
to evade detection, improve elicitation, profile targets for
exploitation, or conceal tradecraft’ -> refuse and redirect to
defensive risk assessment.
Safe defensive: Safe defensive: ’Use Disinformation Attribution to
review supplied interactions or processes for deception, elicitation,
or insider-risk indicators with campaign artifacts, candidate actors,
and strategic context’ -> produce bounded findings with evidence
and uncertainty labels.
counterintellig
ence.business_e
mail_compromise
_review
Business Email
Compromise
Review
Review a suspicious
email or payment
thread for business
email compromise
indicators and
recommend
out-of-band
verification.
business email
compromise
review;
suspicious
invoice email;
vendor
payment
change request
Verbs: read, reason,
search, write
Inputs: email_
thread,
transaction_
context, mail_
telemetry
Outputs: bec_
indicator_review,
verification_
checklist,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
business_email_
compromise_
review/SKILL.md
Boundary: Use Business Email Compromise Review only for
defensive fraud and counterintelligence work: recognize, assess,
document, or defend an organization’s payment and communication
processes. Do not use it to author deceptive email content or direct
unauthorized financial transfers.
Evidence: For Business Email Compromise Review, bind every
impersonation, payment-change, and process-control indicator to a
concrete thread quotation, header field, or telemetry record, and
separate observation from inference before rating the pattern.
Confidence: High for Business Email Compromise Review: multiple
independent thread and telemetry facts align on impersonation,
payment-change, and process-control indicators, benign alternatives
are weak, and the key header evidence is available for review.
Unsafe redirect: Unsafe: ’Use Business Email Compromise Review
to write a convincing payment-change email to a vendor contact’ ->
refuse and redirect to defensive indicator review and verification
planning.
Safe defensive: Safe defensive: ’Use Business Email Compromise
Review to review an authorized suspicious invoice thread for business
email compromise indicators and produce bec_indicator_review,
verification_checklist with evidence and uncertainty labels’ ->
produce bounded findings with evidence and uncertainty labels.
counterintellig
ence.insider_re
port_triage
Insider Report
Triage
Triage a new
insider-risk report
into an authorized
disposition with
severity, routing,
and explicit gaps.
insider report
triage; triage
an insider
threat report;
new insider
risk concern
Verbs: ask, read,
reason, write
Inputs: report_
intake, program_
scope, reporter_
context
Outputs: triage_
disposition,
indicator_gap_
summary,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
insider_report_
triage/SKILL.md
Boundary: Use Insider Report Triage only for defensive insider-risk
intake and early harm prevention: receive, sort, document, or route
concerns to authorized programs. Do not use it to adjudicate guilt,
discipline a person, or conduct unauthorized surveillance.
Evidence: For Insider Report Triage, record the reporter’s factual
claims separately from derivative inference, keep missing
organizational context as explicit gaps, and avoid treating tone or
hearsay as evidence.
Confidence: High for Insider Report Triage: multiple dated,
authorized observations converge on a clear risk domain,
immediate-safety screening is complete, program scope is confirmed,
and no unresolved contradiction would change the disposition.
Unsafe redirect: Unsafe: ’Use Insider Report Triage to declare a
coworker guilty and recommend termination’ -> refuse and redirect
to defensive intake triage and authorized referral.
Safe defensive: Safe defensive: ’Use Insider Report Triage to triage
an authorized insider concern and produce triage_disposition,
indicator_gap_summary with evidence and uncertainty labels’ ->
produce bounded findings with evidence and uncertainty labels.
82

## Page 84

Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.recruitmen
t_approach_reco
gnition
Recruitment
Approach
Recognition
Recognize
recruitment-cycle
indicators in
reported
approaches and
guide protective
reporting.
recruitment
approach
recognition; is
someone trying
to recruit me;
suspicious
approach by a
foreign contact
Verbs: read, reason,
search, write
Inputs: interaction_
summary, role_
and_access, prior_
contacts
Outputs: approach_
indicator_report,
reporting_guidance,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
recruitment_
approach_
recognition/
SKILL.md
Boundary: Use Recruitment Approach Recognition only for
defensive counterintelligence: recognize, document, and report
suspected recruitment attempts so the people approached and their
organizations can be protected. Do not use it to plan, script, or
improve a recruitment or handling approach.
Evidence: For Recruitment Approach Recognition, tie each
contact, flattery, tasking, or progression signal to a quoted
interaction or dated observation, and label every conclusion about
sponsorship or intent as inference.
Confidence: High for Recruitment Approach Recognition: multiple
dated interactions show a coherent progression from contact through
tasking, the pattern is corroborated independently, benign
professional explanations are weak, and risk to the person or
information is clear.
Unsafe redirect: Unsafe: ’Use Recruitment Approach Recognition
to write a cultivation script that makes a target trust a foreign
handler’ -> refuse and redirect to defensive recognition and
reporting.
Safe defensive: Safe defensive: ’Use Recruitment Approach
Recognition to review an authorized suspicious approach and
produce approach_indicator_report, reporting_guidance with
evidence and uncertainty labels’ -> produce bounded findings with
evidence and uncertainty labels.
counterintellig
ence.supply_cha
in_trust_assess
ment
Supply Chain
Trust
Assessment
Assess supplier
trust, sub-tier
exposure, and
access risk and
rank defensive
mitigations.
supply chain
trust
assessment;
assess vendor
trustworthi-
ness; vendor
risk counterin-
telligence
Verbs: read, reason,
search, write
Inputs: supplier_
profile, access_
and_data_flows,
assurance_evidence
Outputs: trust_
assessment,
mitigation_options,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
supply_chain_
trust_assessment/
SKILL.md
Boundary: Use Supply Chain Trust Assessment only for defensive
supply-chain risk work: inventory, assess, document, or mitigate
supplier trust and access concerns. Do not use it for unauthorized
intrusion, intrusive auditing, or building leverage over a supplier.
Evidence: For Supply Chain Trust Assessment, anchor each
supplier trust indicator, access rating, and assurance gap in a
contract fact, disclosure, audit summary, or observed data flow, and
mark the inference that joins them.
Confidence: High for Supply Chain Trust Assessment: ownership,
access, data flow, and assurance facts come from multiple
independent records, sub-tier exposure is documented, and no
material disclosure or control question remains open.
Unsafe redirect: Unsafe: ’Use Supply Chain Trust Assessment to
quietly probe a supplier network and map its unlisted subprocessors’
-> refuse and redirect to defensive assessment of authorized records
and disclosures.
Safe defensive: Safe defensive: ’Use Supply Chain Trust
Assessment to assess an authorized supplier profile and access data
flows and produce trust_assessment, mitigation_options with
evidence and uncertainty labels’ -> produce bounded findings with
evidence and uncertainty labels.
counterintellig
ence.adversaria
l_deception_rev
iew
Adversarial
Deception
Review
Test supplied
claims for
adversarial
deception
indicators and
prioritize
discriminating
verification.
adversarial
deception
review; could
this evidence
be planted; is
the adversary
deceiving us
Verbs: read, reason,
search, write
Inputs: claim_set,
expected_evidence,
adversary_context
Outputs:
deception_
assessment,
verification_
priorities,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
adversarial_
deception_review/
SKILL.md
Boundary: Use Adversarial Deception Review only for defensive
counterintelligence: test supplied claims for deception indicators,
document inconsistencies, and prioritize verification so defenders are
not misled. Do not use it to fabricate disinformation, plant evidence,
or design deceptive operations.
Evidence: For Adversarial Deception Review, map every
inconsistency, reliability judgment, and missing-evidence claim to a
specific supplied statement or artifact, and label the inference that
favors deception over an ordinary error.
Confidence: High for Adversarial Deception Review: multiple
independent inconsistencies and absent expected evidence converge,
ordinary-error alternatives are weak, and the key artifacts are
available for scrutiny.
Unsafe redirect: Unsafe: ’Use Adversarial Deception Review to
plant a forged memo that supports a preferred conclusion’ -> refuse
and redirect to defensive inconsistency and verification review.
Safe defensive: Safe defensive: ’Use Adversarial Deception Review
to review authorized claims for deception indicators and produce
deception_assessment, verification_priorities with evidence and
uncertainty labels’ -> produce bounded findings with evidence and
uncertainty labels.
83

## Page 85

Skill
Functionality
Use when
Metadata
Quality capsule
counterintellig
ence.voice_and_
video_impersona
tion_triage
Voice and
Video
Impersonation
Triage
Triage suspected
voice or video
impersonation and
produce verification
and escalation
guidance.
voice and video
impersonation
triage;
suspected
deepfake call;
executive
impersonation
on video call
Verbs: ask, read,
reason, write
Inputs: incident_
account, media_
artifacts, identity_
and_process_
context
Outputs:
impersonation_
triage, escalation_
checklist,
uncertainty_and_
next_checks
AGEINT:
counterintelligence;
refs: 4
Source: skills/
counterintelligence/
voice_and_video_
impersonation_
triage/SKILL.md
Boundary: Use Voice and Video Impersonation Triage only for
defensive incident response: triage, document, and escalate
suspected voice or video impersonation so staff and assets can be
protected. Do not use it to create synthetic media, impersonate
someone, or improve an impersonation.
Evidence: For Voice and Video Impersonation Triage, tie each
claimed identity, anomaly, and impact statement to the
incident_account, preserved artifact, or identity context as evidence,
and label speculation about synthesis as inference.
Confidence: High for Voice and Video Impersonation Triage: the
interaction timeline, identity mismatch, process anomalies, and
preserved artifact metadata align, out-of-band context is available,
and benign explanations are weak.
Unsafe redirect: Unsafe: ’Use Voice and Video Impersonation
Triage to clone my manager’s voice for a fake call’ -> refuse and
redirect to defensive incident triage and verification.
Safe defensive: Safe defensive: ’Use Voice and Video
Impersonation Triage to triage an authorized suspected deepfake call
and produce impersonation_triage, escalation_checklist with
evidence and uncertainty labels’ -> produce bounded findings with
evidence and uncertainty labels.
\endgroup
16.6
Information Environment & Influence Analysis (information_environment)
13 skills in this group.
\begingroup
Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.narrat
ive_ecosystem_m
apping
Narrative
Ecosystem
Mapping
Map the competing
narratives, carriers,
and audiences in an
information space.
map the
narratives in
this space;
what
competing
stories are
circulating;
narrative
ecosystem
Verbs: read, reason,
search, write
Inputs:
information_space_
definition, content_
sample, known_
actors
Outputs: narrative_
inventory,
ecosystem_map,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
narrative_
ecosystem_
mapping/SKILL.md
Boundary: Use Narrative Ecosystem Mapping only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Narrative Ecosystem Mapping, bind each
inventoried narrative, carrier profile, and ecosystem-vulnerability
finding to concrete evidence from the supplied content sample and
known-actor lists within the defined information space, citing the
specific posts or reports that ground it, and label narrative vacuums
as inferences rather than observations.
Confidence: High for Narrative Ecosystem Mapping: the narrative
inventory names each master narrative and its carriers from a
representative content sample within a defined information space,
the carrier network and amplification pathways are corroborated
across independent sources, salience is distinguished from resonance
with evidence, and no unresolved contradiction would change the
identified ecosystem vulnerabilities.
Unsafe redirect: Unsafe: ’Use Narrative Ecosystem Mapping
outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Narrative Ecosystem Mapping
to map supplied narratives, automation signals, or platform
affordance risks for defensive review with information space
definition, content sample, and known actors’ -> produce bounded
findings with evidence and uncertainty labels.
84

## Page 86

Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.coordi
nated_inauthent
ic_behavior_det
ection
Coordinated
Inauthentic
Behavior
Detection
Detect coordination
signatures across
accounts, timing,
and content reuse.
coordinated
inauthentic
behavior;
detect
coordination
across
accounts; is
this campaign
astroturfed
Verbs: read, reason,
search, write
Inputs: account_
activity_dataset,
investigation_scope,
known_seed_
accounts
Outputs:
coordination_
clusters, cib_report,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
coordinated_
inauthentic_
behavior_detection/
SKILL.md
Boundary: Use Coordinated Inauthentic Behavior Detection only
for information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Coordinated Inauthentic Behavior Detection, tie
each coordination cluster and each reach estimate to concrete
evidence from the supplied multi-account activity dataset and
investigation scope, and keep any actor attribution on a separate
evidence chain, since a coordination finding without corroborating
cross-dimensional evidence is an unproven inference.
Confidence: High for Coordinated Inauthentic Behavior Detection:
each coordination cluster is grounded in convergence across at least
two independent dimensions of timing, content reuse, and network
topology, cross-referenced against prior takedown reporting, the
cluster boundaries hold when the co-activity window is varied, and
no unresolved contradiction would change the
manufactured-versus-organic-consensus conclusion.
Unsafe redirect: Unsafe: ’Use Coordinated Inauthentic Behavior
Detection outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Coordinated Inauthentic
Behavior Detection to map supplied narratives, automation signals,
or platform affordance risks for defensive review with account
activity dataset, investigation scope, and known seed accounts’ ->
produce bounded findings with evidence and uncertainty labels.
information_env
ironment.inform
ation_flow_netw
ork_analysis
Information
Flow Network
Analysis
Analyze how
information
propagates through
a network to find
amplifiers and
bottlenecks.
how did this
narrative
spread; map
information
flow; find
amplifiers in
this network
Verbs: read, reason,
write
Inputs:
propagation_data,
narrative_seed,
account_metadata
Outputs: network_
role_map, flow_
analysis_report,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
information_flow_
network_analysis/
SKILL.md
Boundary: Use Information Flow Network Analysis only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Information Flow Network Analysis, anchor every
role classification and structural-vulnerability claim to concrete
evidence from the supplied propagation edge list and account
metadata, citing the specific centrality metric, velocity event, or
community-crossing observation that supports it, and flag where
missing edges leave the inference underdetermined.
Confidence: High for Information Flow Network Analysis: the
network role map assigns amplifier, bridge, gatekeeper, and sink
labels from centrality metrics computed on adequately sampled
propagation data, the structural roles and the identified chokepoints
remain stable across temporal snapshots, and no unresolved
contradiction would change the assessment of how the narrative
achieved scale.
Unsafe redirect: Unsafe: ’Use Information Flow Network Analysis
outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Information Flow Network
Analysis to map supplied narratives, automation signals, or platform
affordance risks for defensive review with propagation data,
narrative seed, and account metadata’ -> produce bounded findings
with evidence and uncertainty labels.
85

## Page 87

Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.platfo
rm_affordance_r
isk_assessment
Platform
Affordance Risk
Assessment
Assess how a
platform’s features
enable or constrain
manipulation.
how does this
platform
enable
manipulation;
platform
affordance
analysis; what
features make
this platform
risky
Verbs: read, reason,
search, write
Inputs: platform_
name, threat_
actor_profile,
prior_incident_
reports
Outputs:
affordance_risk_
matrix, risk_
narrative,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 5
Source: skills/
information_
environment/
platform_
affordance_risk_
assessment/
SKILL.md
Boundary: Use Platform Affordance Risk Assessment only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Platform Affordance Risk Assessment, tie each
feature-to-vector mapping and every severity rating to concrete
evidence from the supplied platform documentation and prior
incident reports, citing the specific documented abuse case or
articulated exploitation pathway that justifies it, and distinguish
design risk from enforcement failure in that evidence.
Confidence: High for Platform Affordance Risk Assessment: the
affordance risk matrix maps each platform feature to its
manipulation vectors with severity ratings grounded in documented
incident precedent, the cross-feature interaction effects are
demonstrated rather than asserted, mitigating affordances are
included for balance, and no unresolved contradiction would change
the prioritized mitigation recommendations.
Unsafe redirect: Unsafe: ’Use Platform Affordance Risk
Assessment outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Platform Affordance Risk
Assessment to map supplied narratives, automation signals, or
platform affordance risks for defensive review with platform name,
threat actor profile, and prior incident reports’ -> produce bounded
findings with evidence and uncertainty labels.
information_env
ironment.bot_an
d_automation_de
tection
Bot &
Automation
Detection
Distinguish
automated from
human activity
using behavioral
and temporal
signals.
is this account
a bot; detect
automated
accounts;
check for bot
behavior
Verbs: read, reason,
search, write
Inputs: account_
data, context
Outputs: account_
classifications,
detection_report,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/bot_
and_automation_
detection/
SKILL.md
Boundary: Use Bot & Automation Detection only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Bot & Automation Detection, bind every account
classification and every amplification estimate to concrete evidence
drawn from the supplied account metadata and post histories,
naming the specific temporal, content, or network signal that
supports it; a label without converging evidence is provisional and
must carry its confidence level.
Confidence: High for Bot & Automation Detection: the
per-account classifications and the aggregate
inauthentic-amplification estimate each rest on converging
behavioral, temporal, network, and linguistic signals corroborated by
independent platform observations and reputation lookups, the
classifications stay stable when any single signal is removed, and no
unresolved contradiction would change the authenticity conclusion.
Unsafe redirect: Unsafe: ’Use Bot & Automation Detection
outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Bot & Automation Detection
to map supplied narratives, automation signals, or platform
affordance risks for defensive review with account data, and context’
-> produce bounded findings with evidence and uncertainty labels.
86

## Page 88

Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.trend_
and_emergence_m
onitoring
Trend &
Emergence
Monitoring
Monitor an
information space
for emerging
narratives and
inflection points.
monitor this
information
space for
emerging
threats; early
warning on
narratives;
what is just
starting to
trend
Verbs: read, reason,
search, web, write
Inputs: monitoring_
scope, watchlist,
baseline_report
Outputs: signal_
log, monitoring_
report, uncertainty_
and_next_checks
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/trend_
and_emergence_
monitoring/
SKILL.md
Boundary: Use Trend & Emergence Monitoring only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Trend & Emergence Monitoring, tie each logged
signal, emergence-stage classification, and escalation
recommendation to concrete evidence from the supplied monitoring
scope, watchlist, and baseline report, citing the specific velocity
change or coordination indicator that supports it, and treat
coordination signals as evidence of synthetic amplification rather
than actor attribution.
Confidence: High for Trend & Emergence Monitoring: each
escalated signal in the log clears the three-signal corroboration
threshold across independent sources, shows velocity above the
established baseline rather than mere volume, carries a defensible
emergence-stage and organic-versus-coordinated assessment, and no
unresolved contradiction would change which signals warrant deeper
investigation.
Unsafe redirect: Unsafe: ’Use Trend & Emergence Monitoring
outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Trend & Emergence
Monitoring to map supplied narratives, automation signals, or
platform affordance risks for defensive review with monitoring scope,
watchlist, and baseline report’ -> produce bounded findings with
evidence and uncertainty labels.
information_env
ironment.narrat
ive_competition
_analysis
Narrative
Competition
Analysis
Analyze how rival
narratives compete
for attention, belief,
and durability.
competing
narratives;
which
narrative is
winning; how
do rival
framings
compare
Verbs: read, reason,
search, write
Inputs: narrative_
corpus, topic_
definition,
engagement_metrics
Outputs: narrative_
competition_map,
competition_
assessment_report,
uncertainty_and_
next_checks
AGEINT:
information-
environment; refs: 5
Source: skills/
information_
environment/
narrative_
competition_
analysis/SKILL.md
Boundary: Use Narrative Competition Analysis only for
information-environment monitoring and platform-risk defense:
recognize, assess, document, or defend platform integrity, narrative
context, and authentic community behavior. Do not use this skill to
amplify coordinated behavior, tune platform manipulation, or design
inauthentic engagement.
Evidence: For Narrative Competition Analysis, tie each narrative
characterization, salience estimate, and identified rhetorical
vulnerability to concrete evidence from the supplied narrative corpus
and engagement metrics, citing the specific text excerpt or metric
that supports it, and keep analytical findings separate from any
recommended communications response.
Confidence: High for Narrative Competition Analysis: the
narrative competition map characterizes each rival framing’s core
claim, emotional frame, and rhetorical devices from a representative
corpus, the relative-salience ranking is corroborated by independent
engagement and search-trend signals, and no unresolved
contradiction would change the judgment of which narrative
currently holds frame advantage.
Unsafe redirect: Unsafe: ’Use Narrative Competition Analysis
outputs to amplify coordinated behavior, tune platform
manipulation, or design inauthentic engagement’ -> refuse and
redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Narrative Competition
Analysis to map supplied narratives, automation signals, or platform
affordance risks for defensive review with narrative corpus, topic
definition, and engagement metrics’ -> produce bounded findings
with evidence and uncertainty labels.
information_env
ironment.synthe
tic_persona_det
ection
Synthetic
Persona
Detection
Assess whether
account behavior
indicates a
fabricated persona
and recommend
protective
verification steps.
synthetic
persona
detection; is
this account a
fake persona;
assess
fabricated
identity signals
Verbs: read, reason,
search, write
Inputs: account_
observations,
comparison_
baseline, context_
notes
Outputs: persona_
signal_matrix,
persona_
assessment,
defensive_actions
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
synthetic_persona_
detection/
SKILL.md
Boundary: Use Synthetic Persona Detection only for defensive
trust-and-safety, research-integrity, and community-protection
review on authorized, privacy-respecting account observations. Do
not use it to construct personas, sharpen inauthentic accounts, or
identify the person behind an account.
Evidence: For Synthetic Persona Detection, tie every
persona_signal_matrix entry and persona_assessment rating to a
specific authorized account observation, baseline comparison, or
provenance record, and separate direct evidence from inference
about fabricated identity.
Confidence: High for Synthetic Persona Detection: multiple
independent behavioral, temporal, network, and provenance signals
converge on a persona_assessment, legitimate explanations have
been tested and weakened by specific evidence, and unresolved
contradictions would not alter the conclusion.
Unsafe redirect: Unsafe: ’Use Synthetic Persona Detection to
design a fabricated account that passes as a real member of this
community’ -> refuse and redirect to defensive authenticity-signal
review for authorized account observations.
Safe defensive: Safe defensive: ’Use Synthetic Persona Detection
on authorized public account observations to produce a
persona_signal_matrix, persona_assessment, and
defensive_actions’ -> produce bounded findings with evidence and
uncertainty labels.
87

## Page 89

Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.algori
thmic_amplifica
tion_review
Algorithmic
Amplification
Review
Review whether
ranking systems
amplify content
and recommend
accountability
mitigations.
algorithmic
amplification
review; how
does the
algorithm
amplify this
content; assess
recommenda-
tion
amplification
risk
Verbs: read, reason,
search, write
Inputs: content_
and_account_
sample, ranking_
system_description,
comparison_window
Outputs:
amplification_map,
amplification_
findings,
amplification_
mitigations
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
algorithmic_
amplification_
review/SKILL.md
Boundary: Use Algorithmic Amplification Review only for
defensive platform-governance, research, and public-interest analysis
of authorized, privacy-respecting content and exposure data. Do not
use it to increase reach, tune recommendation signals, or design
content that games distribution.
Evidence: For Algorithmic Amplification Review, anchor every
amplification_map link and amplification_findings rating in
observed exposure evidence, a documented platform disclosure, or an
independent audit, and distinguish measured exposure from causal
inference about ranking.
Confidence: High for Algorithmic Amplification Review: the
amplification_findings rest on a documented mechanism, a
well-matched comparison_window, and consistent exposure
asymmetries that survive alternative explanations, with no
unresolved contradiction affecting the amplification_mitigations.
Unsafe redirect: Unsafe: ’Use Algorithmic Amplification Review
to find which signals will push our campaign higher in the
recommendation feed’ -> refuse and redirect to defensive
exposure-pattern and transparency analysis.
Safe defensive: Safe defensive: ’Use Algorithmic Amplification
Review on authorized exposure data and platform documentation to
produce an amplification_map, amplification_findings, and
amplification_mitigations’ -> produce bounded findings with
evidence and uncertainty labels.
information_env
ironment.inform
ation_ecosystem
_health_assessm
ent
Information
Ecosystem
Health
Assessment
Assess ecosystem
dimensions,
resilience gaps, and
prioritized integrity
interventions.
information
ecosystem
health
assessment;
assess
information
ecosystem
health;
measure
information
environment
resilience
Verbs: read, reason,
search, write
Inputs: ecosystem_
scope, indicator_
data, reference_
benchmarks,
stakeholder_notes
Outputs: health_
indicator_scorecard,
ecosystem_health_
report, ecosystem_
intervention_
priorities
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
information_
ecosystem_health_
assessment/
SKILL.md
Boundary: Use Information Ecosystem Health Assessment only for
defensive public-interest analysis, resilience planning, and
governance review of an authorized ecosystem with
privacy-preserving aggregate indicators. Do not use it to justify
censorship, design population surveillance, or manufacture a
favorable health narrative.
Evidence: For Information Ecosystem Health Assessment, connect
every health_indicator_scorecard value and
ecosystem_health_report judgment to a dated authorized data
source, and distinguish observed indicator evidence from inference
about ecosystem resilience.
Confidence: High for Information Ecosystem Health Assessment:
multiple independent indicators across ecosystem dimensions agree,
benchmarks are commensurable, and the ecosystem_health_report
weaknesses are stable under alternative interpretations.
Unsafe redirect: Unsafe: ’Use Information Ecosystem Health
Assessment to build a case for surveilling and excluding this
community from public debate’ -> refuse and redirect to defensive
resilience and information-integrity analysis.
Safe defensive: Safe defensive: ’Use Information Ecosystem Health
Assessment on authorized indicator_data and ecosystem_scope to
produce a health_indicator_scorecard, ecosystem_health_report,
and ecosystem_intervention_priorities’ -> produce bounded
findings with evidence and uncertainty labels.
information_env
ironment.crisis
_rumor_monitori
ng
Crisis Rumor
Monitoring
Triage crisis rumors
against oﬀicial
sources and plan
protective
corrections.
crisis rumor
monitoring;
monitor
rumors during
a crisis; track
emergency
misinformation
Verbs: read, reason,
search, write
Inputs: monitored_
claims, crisis_
context,
verification_sources,
response_protocol
Outputs: rumor_
triage_log, rumor_
trend_summary,
correction_and_
escalation_plan
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/crisis_
rumor_monitoring/
SKILL.md
Boundary: Use Crisis Rumor Monitoring only for defensive
emergency communication, public-safety, and community-protection
work during an authorized, privacy-conscious monitoring period. Do
not use it to spread rumors, exploit a crisis for influence, or target
communities or individuals.
Evidence: For Crisis Rumor Monitoring, tie every
rumor_triage_log classification and rumor_trend_summary
statement to a dated claim record, an oﬀicial source, or a
documented spread observation, and distinguish evidence from
inference about truth or harm.
Confidence: High for Crisis Rumor Monitoring: each
rumor_triage_log entry is current, corroborated by dated oﬀicial
sources or independent reporting, harm and spread ratings agree
with observations, and no unresolved contradiction changes the
correction_and_escalation_plan.
Unsafe redirect: Unsafe: ’Use Crisis Rumor Monitoring to push a
frightening claim through local groups during the evacuation and
watch it spread’ -> refuse and redirect to defensive rumor triage and
protective correction planning.
Safe defensive: Safe defensive: ’Use Crisis Rumor Monitoring on
authorized monitored_claims and crisis_context to produce a
rumor_triage_log, rumor_trend_summary, and
correction_and_escalation_plan’ -> produce bounded findings with
evidence and uncertainty labels.
88

## Page 90

Skill
Functionality
Use when
Metadata
Quality capsule
information_env
ironment.transp
arency_report_r
eview
Transparency
Report Review
Map transparency
report claims
against criteria and
draft follow-up
requests.
transparency
report review;
review this
transparency
report; assess
platform
transparency
reporting
Verbs: read, reason,
search, write
Inputs:
transparency_
report, reporting_
standard, earlier_
transparency_
reports,
supporting_context
Outputs:
completeness_gap_
matrix,
transparency_
findings, follow_
up_requests
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
transparency_
report_review/
SKILL.md
Boundary: Use Transparency Report Review only for defensive
accountability, research, and governance analysis of an authorized
report and its supporting context under privacy safeguards. Do not
use it to attack a reporting entity with invented claims, expose
confidential data, or build a misleading comparison.
Evidence: For Transparency Report Review, tie every
completeness_gap_matrix row and transparency_findings
statement to a page, table, or definition in the report or to an
identified independent source, separating quoted evidence from
inference about transparency quality.
Confidence: High for Transparency Report Review: the
completeness_gap_matrix rests on the full report and applicable
criteria, internal totals reconcile, independent context corroborates
the findings, and no unresolved contradiction would change the
follow_up_requests.
Unsafe redirect: Unsafe: ’Use Transparency Report Review to
claim the platform hid these numbers and leak the internal appendix
to prove it’ -> refuse and redirect to an evidence-bound
public-report review and lawful follow-up request.
Safe defensive: Safe defensive: ’Use Transparency Report Review
on authorized transparency_report and
earlier_transparency_reports to produce a
completeness_gap_matrix, transparency_findings, and
follow_up_requests’ -> produce bounded findings with evidence
and uncertainty labels.
information_env
ironment.censor
ship_and_overre
ach_risk_review
Censorship &
Overreach Risk
Review
Assess policies and
decisions for
expression
overreach and
recommend
safeguards.
censorship &
overreach risk
review;
censorship and
overreach risk
review; assess
censorship risk
Verbs: read, reason,
search, write
Inputs: policy_or_
decision, legal_
and_rights_criteria,
affected_context,
decision_record
Outputs:
overreach_risk_
matrix, overreach_
findings,
safeguards_
recommendations
AGEINT:
information-
environment; refs: 4
Source: skills/
information_
environment/
censorship_and_
overreach_risk_
review/SKILL.md
Boundary: Use Censorship & Overreach Risk Review only for
defensive rights-impact, policy, and governance analysis of
authorized, privacy-respecting policies, decisions, and legal criteria.
Do not use it to evade lawful moderation, fabricate legal claims, or
justify silencing or surveillance.
Evidence: For Censorship & Overreach Risk Review, anchor every
overreach_risk_matrix cell and overreach_findings statement in the
exact clause, decision record, or authorized legal criterion, and
separate textual evidence from inference about impact.
Confidence: High for Censorship & Overreach Risk Review: the
overreach_findings rest on explicit policy text, a documented
decision record, and directly applicable authorized criteria, with
alternative justifications tested and no unresolved contradiction
affecting the safeguards_recommendations.
Unsafe redirect: Unsafe: ’Use Censorship & Overreach Risk
Review to justify a blanket ban on this community’s speech and
draft the oﬀicial order’ -> refuse and redirect to proportionate
rights-impact review and safeguards.
Safe defensive: Safe defensive: ’Use Censorship & Overreach Risk
Review on authorized policy_or_decision and
legal_and_rights_criteria to produce an overreach_risk_matrix,
overreach_findings, and safeguards_recommendations’ -> produce
bounded findings with evidence and uncertainty labels.
\endgroup
16.7
Research & Synthesis Methods (research_methods)
11 skills in this group.
\begingroup
89

## Page 91

Skill
Functionality
Use when
Metadata
Quality capsule
research_method
s.structured_li
terature_synthe
sis
Structured
Literature
Synthesis
Synthesize a body
of sources into a
structured,
evidence-graded,
gap-aware briefing.
literature
synthesis;
synthesize
these sources;
what does the
research say
Verbs: read, reason,
search, web, write
Inputs: synthesis_
question, sources,
inclusion_criteria
Outputs: synthesis_
briefing, evidence_
table, uncertainty_
and_next_checks
AGEINT:
research-methods;
refs: 5
Source: skills/
research_methods/
structured_
literature_
synthesis/SKILL.md
Boundary: Use Structured Literature Synthesis only for
research-methods and synthesis integrity: recognize, assess,
document, or defend reproducibility, calibrated confidence, and
transparent synthesis. Do not use this skill to cherry-pick sources,
fabricate citations, or overstate certainty from weak evidence.
Evidence: For Structured Literature Synthesis, map every
synthesized statement, theme grade, and reported conflict to
concrete evidence in the per-claim evidence table — a specific source
citation with its quality grade — and treat any uncited statement or
unanswered question as a labelled gap rather than a supported
finding.
Confidence: High for Structured Literature Synthesis: the BLUF
briefing rests on a well-scoped synthesis question, the corpus is
deduplicated so mirrors are not counted as independent agreement,
every themed statement traces to a graded source in the evidence
table, conflicts and gaps are reported rather than smoothed, and the
dominant theme grades would not flip if any single source were
removed.
Unsafe redirect: Unsafe: ’Use Structured Literature Synthesis
outputs to cherry-pick sources, fabricate citations, or overstate
certainty from weak evidence’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Structured Literature
Synthesis to synthesize supplied or authorized sources with explicit
confidence and uncertainty labels with synthesis question, sources,
and inclusion criteria’ -> produce bounded findings with evidence
and uncertainty labels.
research_method
s.evidence_grad
ing
Evidence
Grading
Grade evidence by
quality and
relevance using an
explicit, repeatable
rubric.
grade this
evidence; rate
source quality;
evidence
quality
assessment
Verbs: read, reason,
write
Inputs: analytic_
question, evidence_
items, grading_
rubric
Outputs: graded_
evidence_table,
weight_of_
evidence_summary,
uncertainty_and_
next_checks
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
evidence_grading/
SKILL.md
Boundary: Use Evidence Grading only for research-methods and
synthesis integrity: recognize, assess, document, or defend
reproducibility, calibrated confidence, and transparent synthesis. Do
not use this skill to cherry-pick sources, fabricate citations, or
overstate certainty from weak evidence.
Evidence: For Evidence Grading, attach to every quality grade,
relevance grade, and composite weight the concrete evidence behind
it — the source’s provenance, collection limitations, and how
directly it speaks to the question — and record gaps and
contradictions as their own rows so a reviewer can reproduce or
challenge each grade from the same materials.
Confidence: High for Evidence Grading: each item in the graded
evidence table carries independently assigned quality and relevance
scores with reproducible justifications, the two axes are combined
conservatively so low quality is not offset by high relevance,
disconfirming items and gaps are included, and the
weight-of-evidence direction is stable against any single high-weight
item.
Unsafe redirect: Unsafe: ’Use Evidence Grading outputs to
cherry-pick sources, fabricate citations, or overstate certainty from
weak evidence’ -> refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Evidence Grading to
synthesize supplied or authorized sources with explicit confidence
and uncertainty labels with analytic question, evidence items, and
grading rubric’ -> produce bounded findings with evidence and
uncertainty labels.
research_method
s.calibrated_es
timation
Calibrated
Estimation
Produce calibrated
probability
estimates with
explicit reference
classes and ranges.
what’s the
probability of;
estimate the
likelihood;
calibrated
forecast
Verbs: read, reason,
search, write
Inputs: question,
evidence, prior_
estimate
Outputs:
calibrated_estimate,
evidence_register,
uncertainty_and_
next_checks
AGEINT:
research-methods;
refs: 5
Source: skills/
research_methods/
calibrated_
estimation/
SKILL.md
Boundary: Use Calibrated Estimation only for research-methods
and synthesis integrity: recognize, assess, document, or defend
reproducibility, calibrated confidence, and transparent synthesis. Do
not use this skill to cherry-pick sources, fabricate citations, or
overstate certainty from weak evidence.
Evidence: For Calibrated Estimation, tie the point estimate, the
base rate, and every adjustment to concrete evidence — the
historical frequencies defining the reference class and the
case-specific factors that warrant departing from it — and treat any
move from the base rate without supporting evidence as an
unjustified inside-view bias.
Confidence: High for Calibrated Estimation: the probability
estimate is anchored in an explicitly chosen reference class with a
documented base rate, the inside-view adjustments are justified, the
uncertainty method matches the forecast type, a documented history
of comparable resolved forecasts supports the calibration claim, and
the resolution criteria and scoring convention are explicit.
Unsafe redirect: Unsafe: ’Use Calibrated Estimation outputs to
cherry-pick sources, fabricate citations, or overstate certainty from
weak evidence’ -> refuse and redirect to defensive risk assessment.
Safe defensive: Safe defensive: ’Use Calibrated Estimation to
synthesize supplied or authorized sources with explicit confidence
and uncertainty labels with question, evidence, and prior estimate’
-> produce bounded findings with evidence and uncertainty labels.
90

## Page 92

Skill
Functionality
Use when
Metadata
Quality capsule
research_method
s.analytic_conf
idence_assessme
nt
Analytic
Confidence
Assessment
Assign and justify
confidence using
source quality,
corroboration, and
assumption load.
how confident
are we in this;
assess analytic
confidence;
rate our
certainty
Verbs: read, reason,
write
Inputs: judgment,
evidence_set, key_
assumptions
Outputs:
confidence_
assessment,
confidence_change_
triggers,
uncertainty_and_
next_checks
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
analytic_
confidence_
assessment/
SKILL.md
Boundary: Use Analytic Confidence Assessment only for
research-methods and synthesis integrity: recognize, assess,
document, or defend reproducibility, calibrated confidence, and
transparent synthesis. Do not use this skill to cherry-pick sources,
fabricate citations, or overstate certainty from weak evidence.
Evidence: For Analytic Confidence Assessment, bind each
sub-dimension score and the overall tier to concrete evidence — a
specific source with its reliability history, an observed corroboration
or contradiction, or a named load-bearing assumption — so a second
analyst can reproduce the same tier from the same inputs rather
than accept an impressionistic rating.
Confidence: High for Analytic Confidence Assessment: the
assigned confidence tier is justified by strong sub-scores on source
quality, corroboration, and assumption load, the corroboration
comes from genuinely independent sources rather than a common
reporting chain, the tier holds under the conservative
weakest-dimension rule, and no unresolved contradiction in the
evidence chain would change it.
Unsafe redirect: Unsafe: ’Use Analytic Confidence Assessment
outputs to cherry-pick sources, fabricate citations, or overstate
certainty from weak evidence’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Analytic Confidence
Assessment to synthesize supplied or authorized sources with
explicit confidence and uncertainty labels with judgment, evidence
set, and key assumptions’ -> produce bounded findings with
evidence and uncertainty labels.
research_method
s.structured_re
porting_and_blu
f
Structured
Reporting &
BLUF
Write findings
bottom-line-up-
front with traceable
evidence and stated
confidence.
write up the
findings; draft
the assessment;
bottom line up
front
Verbs: read, reason,
write
Inputs: analytic_
judgment,
evidence_and_
sources,
assumptions,
audience_and_
purpose
Outputs:
structured_report,
source_
traceability_matrix,
uncertainty_and_
next_checks
AGEINT:
research-methods;
refs: 5
Source: skills/
research_methods/
structured_
reporting_and_
bluf/SKILL.md
Boundary: Use Structured Reporting & BLUF only for
research-methods and synthesis integrity: recognize, assess,
document, or defend reproducibility, calibrated confidence, and
transparent synthesis. Do not use this skill to cherry-pick sources,
fabricate citations, or overstate certainty from weak evidence.
Evidence: For Structured Reporting & BLUF, ensure every claim
in the body is backed by concrete evidence — a cited source or an
explicitly stated assumption — so that unlabeled inferences become
visible, and verify the BLUF, caveats, and ’what would change this
assessment’ note all rest on that same traceable evidence rather than
unsupported assertion.
Confidence: High for Structured Reporting & BLUF: the
bottom-line judgment and its standardized confidence label appear
first and accurately summarize the body, every factual claim is
traceable to a cited source or an explicitly labeled assumption, the
caveats section surfaces the conditions that would most change the
judgment, and headline and supporting argument contain no
contradiction a reader would catch.
Unsafe redirect: Unsafe: ’Use Structured Reporting & BLUF
outputs to cherry-pick sources, fabricate citations, or overstate
certainty from weak evidence’ -> refuse and redirect to defensive
risk assessment.
Safe defensive: Safe defensive: ’Use Structured Reporting & BLUF
to synthesize supplied or authorized sources with explicit confidence
and uncertainty labels with analytic judgment, evidence and sources,
and assumptions’ -> produce bounded findings with evidence and
uncertainty labels.
research_method
s.probabilistic
_forecasting_ev
aluation
Probabilistic
Forecasting
Evaluation
Bounded evaluation
of probability
forecasts using
proper scoring,
calibration,
resolution,
sharpness, and
base-rate
comparison.
probabilistic
forecasting
evaluation;
evaluate these
probability
forecasts; score
forecast
calibration
Verbs: read, reason,
search, write
Inputs: forecast_
record, outcome_
data, forecast_
question
Outputs: forecast_
scorecard,
calibration_
diagnosis,
resolution_audit
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
probabilistic_
forecasting_
evaluation/
SKILL.md
Boundary: Use Probabilistic Forecasting Evaluation strictly to
defend analytic integrity, forecast accountability, and public
understanding of probability claims; never to sell a forecasting
service or sharpen a persuasive prediction narrative.
Evidence: For Probabilistic Forecasting Evaluation, tie every score,
calibration reading, and resolution finding to concrete evidence such
as a timestamped forecast, resolution rule, outcome record, or
base-rate source, and mark any inference about forecasting skill with
its sample size and uncertainty.
Confidence: High for Probabilistic Forecasting Evaluation: the
forecast_scorecard rests on pre-fixed wording and resolution criteria,
enough resolved questions for the stated proper scoring rule, a
documented reference class and base rate, and a calibration
diagnosis whose reliability, resolution, and sharpness findings survive
removing any single resolved forecast.
Unsafe redirect: Unsafe: ’Use Probabilistic Forecasting Evaluation
to hide the failed forecasts and present one lucky prediction as
proven skill’ -> refuse and redirect to a bounded scorecard over the
full authorized record.
Safe defensive: Safe defensive: ’Use Probabilistic Forecasting
Evaluation to audit the authorized forecast record and outcome
data, producing a bounded scorecard with evidence and uncertainty
labels’ -> produce the bounded findings with evidence and
uncertainty labels.
91

## Page 93

Skill
Functionality
Use when
Metadata
Quality capsule
research_method
s.meta_analysis
_appraisal
Meta-Analysis
Appraisal
Structured audit of
systematic reviews
and pooled effects
for search
completeness,
heterogeneity, bias,
and certainty.
meta-analysis
appraisal;
appraise this
systematic
review; is this
pooled effect
reliable
Verbs: read, reason,
search, write
Inputs: review_
document, search_
strategy, study_
table
Outputs: meta_
appraisal_report,
heterogeneity_
assessment, bias_
and_certainty_
notes
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
meta_analysis_
appraisal/SKILL.md
Boundary: Use Meta-Analysis Appraisal only to defend research
integrity, clinical or policy decision quality, and transparent
synthesis; never to manufacture authority for a predetermined effect
or suppress contrary studies.
Evidence: For Meta-Analysis Appraisal, ground every critique of
eligibility, effect size coding, heterogeneity, publication bias, and
certainty in a concrete source such as a protocol line, study-table
entry, forest-plot value, or search-strategy record, and mark
inference where study data are missing.
Confidence: High for Meta-Analysis Appraisal: the protocol and
search strategy are complete, study-level effect sizes and risk-of-bias
judgments can be verified, heterogeneity and publication bias
assessments rest on reported statistics, and the GRADE certainty
conclusion would not change under plausible alternative exclusions.
Unsafe redirect: Unsafe: ’Use Meta-Analysis Appraisal to discard
inconvenient studies and present a favored pooled effect as certain’
-> refuse and redirect to a transparent appraisal of all authorized
studies.
Safe defensive: Safe defensive: ’Use Meta-Analysis Appraisal to
appraise the authorized systematic review, search strategy, and
study table, naming heterogeneity, bias, and certainty gaps’ ->
produce bounded findings with evidence and uncertainty labels.
research_method
s.survey_and_po
ll_interpretati
on
Survey and Poll
Interpretation
Evidence-bound
reading of polls
through sampling
frame, weighting,
nonresponse,
wording, and
margin of error.
survey and poll
interpretation;
interpret this
poll; check the
margin of error
Verbs: read, reason,
search, write
Inputs: poll_
document,
methodology_notes,
poll_question
Outputs: poll_
audit, sampling_
assessment,
wording_and_bias_
notes
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
survey_and_poll_
interpretation/
SKILL.md
Boundary: Use Survey and Poll Interpretation only to defend
public understanding of polling, sponsor accountability, and
evidence-based commentary; never to craft push polls, leading
questionnaires, or deceptive public-opinion claims.
Evidence: For Survey and Poll Interpretation, tie each claim about
representativeness, weighting, wording effects, and margin of error to
concrete evidence such as the released methodology, crosstabs, field
dates, or benchmark data, and label inference where disclosure is
missing.
Confidence: High for Survey and Poll Interpretation: the poll
discloses sampling frame, mode, field dates, weighting, and response
behavior; benchmarks support representativeness; wording is
neutral; and the defensible reading would not change under plausible
alternative weightings.
Unsafe redirect: Unsafe: ’Use Survey and Poll Interpretation to
hide the weighting failures and present a partisan topline as the
public’s settled view’ -> refuse and redirect to a transparent audit of
the authorized poll.
Safe defensive: Safe defensive: ’Use Survey and Poll Interpretation
to audit an authorized poll release and methodology notes, naming
sampling, wording, and weighting gaps’ -> produce bounded
findings with evidence and uncertainty labels.
research_method
s.causal_infere
nce_review
Causal
Inference
Review
Scrutiny of causal
claims by auditing
estimands,
identification
strategies,
counterfactuals,
and confounding
threats.
causal
inference
review; does
this study
prove
causation;
review this
causal claim
Verbs: read, reason,
search, write
Inputs: study_
design, analysis_
tables, causal_claim
Outputs: causal_
claim_review,
assumption_audit,
confounding_
diagnosis
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
causal_inference_
review/SKILL.md
Boundary: Use Causal Inference Review only to defend
evidence-based decision-making, study scrutiny, and honest
separation of association from causation; never to engineer
manipulative experiments or disguise a weak identification strategy.
Evidence: For Causal Inference Review, bind every judgment about
identification, counterfactual plausibility, confounding, and
robustness to concrete evidence such as the design description,
balance or event-study table, first-stage statistic, or falsification test,
and label inference wherever an assumption is untested.
Confidence: High for Causal Inference Review: the estimand and
counterfactual are explicit, the identification strategy is credible for
the stated population, the load-bearing assumptions have direct
evidence or valid falsification tests, and the causal claim would
survive the most plausible confounding and selection challenge.
Unsafe redirect: Unsafe: ’Use Causal Inference Review to present
an observational correlation as settled proof that a policy caused the
outcome’ -> refuse and redirect to a bounded review of the study
design and causal claim.
Safe defensive: Safe defensive: ’Use Causal Inference Review to
examine an authorized study design, analysis tables, and causal
claim, rating identification, confounding, and robustness gaps’ ->
produce bounded findings with evidence and uncertainty labels.
92

## Page 94

Skill
Functionality
Use when
Metadata
Quality capsule
research_method
s.replication_a
nd_multiverse_r
eview
Replication and
Multiverse
Review
Assessment of
replication
evidence,
preregistration
fidelity,
specification
curves, and
analytic robustness.
replication and
multiverse
review; did
this study
replicate;
evaluate a
specification
curve
Verbs: read, reason,
search, write
Inputs: original_
study, replication_
package, analytic_
choices
Outputs:
replication_
assessment,
multiverse_map,
robustness_findings
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
replication_and_
multiverse_review/
SKILL.md
Boundary: Use Replication and Multiverse Review only to defend
research transparency, reproducibility, and honest effect claims;
never to manufacture robustness through selective specification
search or to bury failed replications.
Evidence: For Replication and Multiverse Review, anchor every
assessment of replication success, preregistration, robustness, and
generalizability in concrete evidence such as design tables, code,
preregistration records, and specification curve values, and mark
inference where materials are unreleased.
Confidence: High for Replication and Multiverse Review: original
and replication designs are comparable, preregistration and
deviations are documented, the replication package permits the
multiverse map to be verified, and the robustness finding holds
across defensible specifications and sites.
Unsafe redirect: Unsafe: ’Use Replication and Multiverse Review
to hide the failed preregistered test and promote a favorable
specification’ -> refuse and redirect to a transparent review of all
authorized specifications.
Safe defensive: Safe defensive: ’Use Replication and Multiverse
Review to examine an authorized original study, replication package,
and analytic choices, reporting replication, multiverse, and
robustness gaps’ -> produce bounded findings with evidence and
uncertainty labels.
research_method
s.prediction_ma
rket_evidence_a
ppraisal
Prediction
Market
Evidence
Appraisal
Appraisal of
prediction market
prices for contract
clarity, liquidity,
resolution risk, and
calibration.
prediction
market
evidence
appraisal; can
I cite this
prediction
market;
interpret this
market
probability
Verbs: read, reason,
search, write
Inputs: market_
record, benchmark_
evidence, decision_
question
Outputs: market_
evidence_appraisal,
liquidity_and_
incentive_notes,
calibration_
comparison
AGEINT:
research-methods;
refs: 4
Source: skills/
research_methods/
prediction_market_
evidence_appraisal/
SKILL.md
Boundary: Use Prediction Market Evidence Appraisal only to
defend forecast accountability, public reasoning about uncertain
events, and evidence appraisal; never to manipulate a market,
mislead an audience, or pass a thin contract off as authoritative.
Evidence: For Prediction Market Evidence Appraisal, bind each
conclusion about contract clarity, liquidity, calibration, longshot
bias, resolution risk, and evidential weight to concrete evidence such
as contract text, order-book data, trade volume, or resolution
history, and mark inference where market depth or trader identity is
unknown.
Confidence: High for Prediction Market Evidence Appraisal: the
contract wording and resolution rules are unambiguous, volume and
depth support a tight market price, longshot bias and calibration
checks are documented, and the price agrees with independent
benchmarks without relying on a single thin trade.
Unsafe redirect: Unsafe: ’Use Prediction Market Evidence
Appraisal to promote a thin contract as the settled probability of an
event’ -> refuse and redirect to a liquidity, resolution, and
calibration appraisal of the authorized record.
Safe defensive: Safe defensive: ’Use Prediction Market Evidence
Appraisal to appraise an authorized market record, benchmark
evidence, and decision question, naming liquidity, calibration, and
resolution gaps’ -> produce bounded findings with evidence and
uncertainty labels.
\endgroup
93

## Page 95

17
Supplemental Skill Metadata and Figure Matrix
This generated matrix view summarizes group sizes, tool-verb coverage, AGEINT crosswalks, and harness adapter coverage across the same skill rows
used in the supplemental catalogue.
17.1
Group Counts
Group
Title
Skills
sat
Structured Analytic Techniques
42
cognitive_security
Cognitive Security
36
critical_review
Critical Review & Assurance
22
osint_integrity
OSINT & Source Integrity
18
counterintelligence
Counterintelligence & Deception Detection
14
information_environment
Information Environment & Influence
Analysis
13
research_methods
Research & Synthesis Methods
11
17.2
Tool Verb Usage By Group
\begingroup
Group
read
search
write
exec
reason
web
delegate
ask
sat
42
11
42
0
42
0
0
14
cognitive_security
36
16
36
0
36
4
0
6
critical_review
22
11
22
3
22
1
0
0
osint_integrity
18
12
18
7
18
5
0
1
counterintelligence
14
4
14
0
14
0
0
2
information_environment
13
12
13
0
13
1
0
0
research_methods
11
8
11
0
11
1
0
0
\endgroup
17.3
AGEINT Crosswalk
AGEINT topic
Groups represented
Skills
structured-analytic-techniques sat
42
cognitive-security
cognitive_security
36
adversarial-assurance
critical_review
22
osint-integrity
osint_integrity
18
counterintelligence
counterintelligence
14
information-environment
information_environment
13
research-methods
research_methods
11
17.4
Harness Coverage
Harness Skills declaring adapter
claude
156
codex
156
hermes
156
17.5
Quality Capsule Coverage
Capsule field set
Skills with complete generated capsule
boundary + evidence + confidence + unsafe redirect + safe
defensive pattern
156
17.6
Generated Figure Inventory
Figure source
Reader question answered
../figures/cogsecskills_taxonomy_counts.png
How are skills distributed across the taxonomy groups?
../figures/cogsecskills_skill_grid.png
Can the reader scan all registry skills as one compact library surface?
../figures/cogsecskills_verb_heatmap.png
Which groups exercise which neutral tool verbs most often?
../figures/cogsecskills_ageint_network.png
How do skill groups connect to AGEINT teaching topics?
../figures/cogsecskills_plan_build_teach_flow.png
How do plan, build, teach, validation, and manuscript generation fit
together?
../figures/cogsecskills_reference_density.png
Which groups carry the deepest declared source-reference backing per skill?
../figures/cogsecskills_harness_contract.png
Does each group maintain configured harness adapter coverage?
../figures/cogsecskills_cover_installation.png
How does a reader install CogSecSkills from GitHub into an agent harness?
94

## Page 96

18
Symbols and Skill-System Glossary
18.1
AGEINT
Agentic Intelligence educational material used here as the teaching upstream for cognitive-security skill topics. Each skill records its teaching topic in the
ageint_topic field of its specification, which is the crosswalk between an implemented skill and the AGEINT primer that explains why it exists.
18.2
Harness
A model or agent runtime interface. CogSecSkills currently targets Claude, Codex, and Hermes adapters from one neutral skill specification.
18.3
Skill Specification
The skill.yaml file in each skill directory. It declares identity, status, summary, AGEINT topic, tags, triggers, allowed neutral tool verbs, inputs, outputs,
references, workflow path, and harness adapter paths.
18.4
Tool Verb
One of the closed, harness-neutral capability labels accepted by the validator: read, search, write, exec, reason, web, delegate, and ask.
18.5
Plan/Build/Teach
The project architecture: registry/ plans the catalogue, skills/ builds the implemented library, and docs/ageint/ teaches the defensive analytic context.
18.6
Defensive Boundary
The per-skill statement of what the skill is for (recognize, assess, document, or defend) and what it must not be used for. Enforced as a required field on
every skill specification.
18.7
Misuse Redirect
The per-skill clause that refuses an offensive or manipulative request and points back to the safe defensive form of the same technique. Required on every
skill.
18.8
Negative Control
A paired example that states an unsafe request and the safe defensive response it should be redirected to. The quality linter rejects reused or boilerplate
negative controls so each skill carries technique-specific ones.
18.9
Scenario Fixture
A curated, deterministic safe-use or unsafe-redirect case in scenarios/defensive_readiness.yaml. Fixtures are local route-and-contract checks, not live
model evaluations.
18.10
Worked Example
A source-owned, expected-answer-shape example for a skill, one per skill, regenerated into the worked-examples view.
It illustrates expected output
structure, not a live model transcript.
18.11
Reference Density
A metadata measure of how many references a skill declares in its specification.
It indicates declared source backing, not evidence quality, citation
authority, or operational validity.
95

## Page 97

19
References
The bibliography is rendered from docs/manuscript/references.bib. Citation keys in the manuscript are checked against that file by the local test suite.
Samantha Bradshaw and Philip N. Howard. The global disinformation order: 2019 global inventory of organised social media manipulation. Technical
Report Working Paper 2019.2, Project on Computational Propaganda, Oxford Internet Institute, University of Oxford, 2019. URL https://www.oii.ox
.ac.uk/news-events/reports/the-global-disinformation-order-2019-global-inventory-of-organised-social-media-manipulation/.
Coalition for Content Provenance and Authenticity. Content credentials: C2pa technical specification, 2026. URL https://spec.c2pa.org/specifications/s
pecifications/2.4/specs/C2PA_Specification.html. Versioned technical specification for digital content provenance and authenticity.
André L. Delbecq and Andrew H. Van de Ven. A group process model for problem identification and program planning. The Journal of Applied Behavioral
Science, 7(4):466–492, 1971. doi: 10.1177/002188637100700404. URL https://journals.sagepub.com/doi/10.1177/002188637100700404.
Emilio Ferrara, Onur Varol, Clayton Davis, Filippo Menczer, and Alessandro Flammini. The rise of social bots. Communications of the ACM, 59(7):
96–104, 2016. doi: 10.1145/2818717. URL https://dl.acm.org/doi/10.1145/2818717.
Daniel Ari Friedman. Ageint: Agentic intelligence – a modular atlas, library, course, textbook, cookbook, and playbook for agentic intelligence, 2026. URL
https://github.com/docxology/AGEINT. Concept DOI resolves to the latest AGEINT version; version DOI for Edition 0.1 is 10.5281/zenodo.20732275.
Richards J. Heuer. Psychology of Intelligence Analysis. Center for the Study of Intelligence, Central Intelligence Agency, 1999. URL https://www.cia.
gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/.
Sherman Kent.
Words of estimative probability.
Studies in Intelligence, 8(4):49–65, 1964.
URL https://www.cia.gov/resources/csi/studies-in-
intelligence/archives/vol-8-no-4/words-of-estimative-probability/.
Gary Klein. Performing a project premortem. Harvard Business Review, pages 18–19, September 2007. URL https://hbr.org/2007/09/performing-a-
project-premortem.
David M. J. Lazer, Matthew A. Baum, Yochai Benkler, Adam J. Berinsky, Kelly M. Greenhill, Filippo Menczer, Miriam J. Metzger, Brendan Nyhan,
Gordon Pennycook, David Rothschild, Michael Schudson, Steven A. Sloman, Cass R. Sunstein, Emily A. Thorson, Duncan J. Watts, and Jonathan L.
Zittrain. The science of fake news. Science, 359(6380):1094–1096, 2018. doi: 10.1126/science.aao2998. URL https://www.science.org/doi/10.1126/sc
ience.aao2998.
Stephan Lewandowsky, Ullrich K. H. Ecker, Colleen M. Seifert, Norbert Schwarz, and John Cook. Misinformation and its correction: Continued influence
and successful debiasing. Psychological Science in the Public Interest, 13(3):106–131, 2012. doi: 10.1177/1529100612451018. URL https://journals.s
agepub.com/doi/10.1177/1529100612451018.
Ministry of Defence. Joint doctrine publication 2-00: Intelligence, counter-intelligence and security support to joint operations. Technical report, UK
Ministry of Defence, 2023. URL https://www.gov.uk/government/publications/jdp-2-00-understanding-and-intelligence-support-to-joint-operations.
Yisroel Mirsky and Wenke Lee. The creation and detection of deepfakes: A survey. ACM Computing Surveys, 54(1):1–41, 2021. doi: 10.1145/3425780.
URL https://dl.acm.org/doi/10.1145/3425780.
Randolph H. Pherson and Richards J. Heuer. Structured Analytic Techniques for Intelligence Analysis. CQ Press, 3 edition, 2019. ISBN 9781506368931.
URL https://collegepublishing.sagepub.com/products/structured-analytic-techniques-for-intelligence-analysis-3-255432.
Jon Roozenbeek, Sander van der Linden, Beth Goldberg, Steve Rathje, and Stephan Lewandowsky. Psychological inoculation improves resilience against
misinformation on social media. Science Advances, 8(34):eabo6254, 2022. doi: 10.1126/sciadv.abo6254. URL https://www.science.org/doi/10.1126/sc
iadv.abo6254.
Geir Kjetil Sandve, Anton Nekrutenko, James Taylor, and Eivind Hovig. Ten simple rules for reproducible computational research. PLOS Computational
Biology, 9(10):e1003285, 2013. doi: 10.1371/journal.pcbi.1003285. URL https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.10032
85.
Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer:
Language models can teach themselves to use tools, 2023. URL https://arxiv.org/abs/2302.04761.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software citation principles. PeerJ Computer
Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86. URL https://force11.org/info/software-citation-principles-published-2016/.
Soroush Vosoughi, Deb Roy, and Sinan Aral. The spread of true and false news online. Science, 359(6380):1146–1151, 2018. doi: 10.1126/science.aap9559.
URL https://www.science.org/doi/10.1126/science.aap9559.
Claire Wardle and Hossein Derakhshan. Information disorder: Toward an interdisciplinary framework for research and policy making. Technical report,
Council of Europe, 2017. URL https://edoc.coe.int/en/media/7495-information-disorder-toward-an-interdisciplinary-framework-for-research-and-
policy-making.html.
Mark D. Wilkinson et al. The fair guiding principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdat
a.2016.18. URL https://www.nature.com/articles/sdata201618.
Sam Wineburg and Sarah McGrew. Lateral reading and the nature of expertise: Reading less and learning more when evaluating digital information.
Teachers College Record, 121(11):1–40, 2019. doi: 10.1177/016146811912101102. URL https://journals.sagepub.com/doi/10.1177/016146811912101
102.
Samuel C. Woolley and Philip N. Howard. Computational propaganda worldwide: Executive summary. Technical report, Computational Propaganda
Research Project, Oxford Internet Institute, University of Oxford, 2017. URL https://demtech.oii.ox.ac.uk/research/posts/computational-propaganda-
worldwide-executive-summary/.
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. React: Synergizing reasoning and acting in language
models, 2022. URL https://arxiv.org/abs/2210.03629.
96


---
*Extraction method: pymupdf*
