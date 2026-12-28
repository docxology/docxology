# Full Text: GEO-INFER: Geospatial Inference Framework

> Extracted from `GEO-INFER-manuscript-2026-10-26.pdf`

---

## Page 1

GEO-INFER: Geospatial Inference Framework
An evidence-backed manuscript for a modular spatial inference monorepo
Daniel Ari Friedman (Active Inference Institute)
2026-10-25T18:18:11-07:00
1
Abstract
Figure 1: Graphical abstract of the GEO-INFER composition contract at commit 71ce1f774. Reading panel one to panel four:
the 45 src/-bearing modules are grouped into 6 declared themes; those themes compose into the spatial substrate, the probabilistic
machinery, and the domain engines named in the second panel; the third panel shows the evidence loop, which measures the checkout,
draws the publication figures, and runs the seven default-tier verification command groups, each drawn with its recorded outcome;
the fourth panel states what the loop establishes. Counts are measured from the tracked checkout at source hash 3fa729adb849bd94,
and the recorded verification summary is 7 passed at the default tier. The figure is a map of the evidence pipeline, not a proof of
model quality: every arrow marks a declared data path, and each claim in the last panel is only as good as the recorded command
outcome behind it.
GEO-INFER is a modular geospatial inference framework spanning spatial analysis, active inference, Bayesian methods, domain
modeling, agent workflows, and repository validation. This manuscript is generated from the tracked checkout at commit 71ce1f774:
the repository contains 45 modules that ship a src/ package, grouped into 6 themes, with 1,042 Python source files and 827 Python
test files across its measured evidence surfaces. fig. 1 summarises the resulting pipeline end to end: the themed module set, the
geospatial and probabilistic models it composes into, the evidence loop that verifies it, and the claims that verification underwrites.
The research contribution is an auditable composition contract.
Domain modules own their implementations, cross-module
workflows expose shared spatial and probabilistic interfaces, and validation commands make correctness, reproducibility, and docu-
mentation claims executable. The Methods section states that contract term by term for the Active Inference, Bayesian, and risk
spine: the free-energy decomposition an inference call returns, the sampler and diagnostic obligations a posterior estimate carries,
and the bounds a risk result must satisfy before it is reported. Figures, captions, and quantitative statements in this manuscript
are produced from the same repository inventory and source fingerprint used to render it.
1

## Page 2

The published evidence record was measured at the default tier, which defines 7 verification command groups. Of those, 7
passed, 0 failed, and 0 did not run; the record summarises as 7 passed, and every group is published with its own outcome. The
three counts are taken against the record’s own tier and are checked to sum to it, so the summary cannot report more outcomes
than the definition it is measured against admits. A build invoked with --publication refuses an empty or failing record, so unrun
and failed checks are never represented as evidence of success.
2
Introduction
2.1
Motivation
Geospatial inference combines observations, spatial representations, probabilistic models, and decision rules developed under different
assumptions. A shared array shape or spatial identifier makes data exchange possible, but does not resolve differences in measurement
scale, spatial support, or the population to which an inference applies (Gotway and Young 2002). A modular framework therefore
needs an inspectable account of both its software interfaces and the scientific obligations left to the study designer. GEO-INFER
addresses the software part by keeping spatial and probabilistic methods in owned modules while linking tests, manifests, generated
figures, and documentation to the checkout that produced them.
The framework-level claim behind that discipline is architectural: geospatial inference can be composed through explicit interfaces.
A spatial index, a variational free-energy calculation, and a hazard return level are useful separately, but the framework’s reason
to exist is that a value can cross from one to the next through a declared adapter: a place-scoped observation entering an active
inference step, or posterior draws being prepared as inputs to a risk model. These examples describe an architectural path, not
a universally valid conversion between scientific quantities. Typed results, declared shapes, seeded generators, and explicit refusal
behavior make the crossings inspectable; the choice of likelihood, aggregation rule, and decision objective still requires scientific
justification. This manuscript is the account of those boundaries, published from the same checkout that implements them.
2.2
Architecture at a Glance
The module set composes in layers that the theme map in sec. 3 makes explicit. The spatial substrate — indexing, nested hierarchies,
named places, and the temporal axis — owns geometry and provides the representations used by spatial workflows. The probabilistic
machinery — Bayesian inference, active inference, statistical parametric mapping, cognitive modeling, and simulation — owns the
inference quantities that consume spatial evidence. The domain engines — agents and orchestration, governance and risk, and the
applied sciences — turn those quantities into decisions and domain claims. Data, API and application modules carry the ingest,
storage, service, and human-facing surfaces, and infrastructure and validation modules own the repository’s evidence loop: the
unified test framework, cross-module documentation, and repository tooling.
Three design rules organize the layers. First, each module owns its package, tests, and public contract. Directory discovery
supplies the measured inventory, while declared themes, packaged agent catalogs, dependencies, and cross-module adapters must
be updated when a module is integrated. Second, the research spine — Active Inference through Bayesian inference to risk — is
one composable path through the module set, stated as a contract in sec. 4 rather than implied by adjacency. Third, every claim
the framework makes about itself is bound to a measured surface: the per-module catalog in sec. 9 enumerates what each module
exposes and verifies, and the evidence sections report what was actually run.
2.3
Contributions
This manuscript makes five concrete contributions:
1. A measured inventory of 45 modules, 1,042 source files, and 827 test files at source fingerprint 3fa729adb849bd94, published
per module and per theme rather than as a single total.
2. A composable research spine connecting Active Inference, Bayesian inference, and risk analysis through independently testable
module boundaries, with the interface obligations at those boundaries stated explicitly rather than asserted.
3. A reproducible artifact pipeline that generates 4 publication figures, registers captions, generator paths, and a per-figure
content digest, and injects all volatile values into resolved manuscript copies.
4. A fail-closed evidence record that distinguishes available source surfaces from commands that were actually executed and
passed, and a publication mode that fails rather than certify a build whose record is empty or contains a failed group.
5. A per-module catalog that enumerates every module’s purpose, public interface, and test surface in one place, indexed by the
generated module table and organized by the declared themes, so the module contract can be read module by module rather
than inferred from the tree.
2.4
Scholarly Context
The active-inference spine draws on a general probabilistic account of perception and action (Friston 2010; Parr et al. 2022) and an
existing discrete-state software implementation (Heins et al. 2022). The contribution assessed here is the repository’s composition
and evidence contract; citing those works does not establish that every local scoring convention is equivalent to their formulations.
Recording software versions, commands, parameters, and intermediate artifacts follows established guidance for reproducible
computation (Sandve et al. 2013). Machine-readable metadata and qualified links between artifacts also address concerns articulated
by the FAIR principles (Wilkinson et al. 2016). These are design motivations rather than a FAIR certification: local hashes and
2

## Page 3

JSON records do not by themselves provide persistent public identifiers, searchable deposition, or long-term access. Successful
software checks likewise provide bounded evidence about execution; the adequacy of an earth-science model remains conditional on
observations and assumptions (Oreskes et al. 1994).
2.5
Reader Orientation
The manuscript should be read with the repository commit and source hash in view. The module inventory and validation surface
describe what is present in the checkout; they do not substitute for domain-specific empirical validation. The measured surface of
every module appears in tbl. 1, the interface obligations that make those modules composable appear in the Composition Contract,
the implementation and verification surfaces for the Active Inference, Bayesian, and RISK modules are summarized in fig. 3, and
the Supplemental Module Catalog expands the same inventory into one prose entry per module.
3
System Context
3.1
Project Boundary
GEO-INFER is a 45-module geospatial inference framework for spatial analysis, active inference, domain modeling, agent workflows,
and repository validation. The current checkout reports 45 modules with test files and 266 cross-module documentation pages under
GEO-INFER-INTRA/docs/. H3-backed spatial indexing is treated as a hierarchical geospatial evidence surface rather than a claim of
exact geometric containment (Uber Technologies, n.d.).
3.2
Module Inventory
A module is a top-level directory named GEO-INFER-<NAME> that ships one installable package under src/, its own tests/ tree, and
its own README.md and AGENTS.md. The inventory discovers these source directories; discovery is distinct from integration. A new
module also needs a declared theme, packaging and dependency configuration, an agent catalog entry, and any adapters required
by its consumers. The measured inventory therefore establishes presence, not automatic interoperability.
The generator groups the measured modules into 6 themes. The grouping is an editorial one, declared in the generator beside
the research-focus list and mirroring the module-theme table in README.md; it is not derived from imports or from a dependency
graph. It is nonetheless enforced: the build refuses to run if a measured module is unthemed, if a theme names a module that is
not in the checkout, or if a module is declared twice, so a module cannot silently disappear from this table.
Table 1: The measured module inventory at commit 71ce1f774, grouped by the declared themes the generator enforces. Each row
names one module, the installable package directory it ships under src/, and its counted Python source and test files; the counts
are measured by the same inventory pass that produces every other quantity in this manuscript, and the build refuses to render if
any measured module is unthemed, absent, or declared twice. Read the table as a map of where implementation and verification
surface live. Its source-file and test-file counts describe files, rather than lines of code, correctness, or maturity.
Theme
Module
Package
Source files
Test files
Spatial and place-based
GEO-INFER-PLACE
geo_infer_place
103
32
GEO-INFER-SPACE
geo_infer_space
85
52
GEO-INFER-TIME
geo_infer_time
20
23
GEO-INFER-MARINE
geo_infer_marine
12
10
GEO-INFER-CLIMATE
geo_infer_climate
11
12
GEO-INFER-ENERGY
geo_infer_energy
9
9
GEO-INFER-FOREST
geo_infer_forest
9
8
GEO-INFER-WATER
geo_infer_water
9
9
GEO-INFER-EMERGENCY
geo_infer_emergency
8
9
GEO-INFER-TRANSPORT
geo_infer_transport
7
10
Bayesian and active
inference
GEO-INFER-MATH
geo_infer_math
67
24
GEO-INFER-ACT
geo_infer_act
66
67
GEO-INFER-BAYES
geo_infer_bayes
38
28
GEO-INFER-SPM
geo_infer_spm
27
23
GEO-INFER-COG
geo_infer_cog
21
16
GEO-INFER-SIM
geo_infer_sim
11
9
Agents and AI
orchestration
GEO-INFER-AGENT
geo_infer_agent
26
28
GEO-INFER-ANT
geo_infer_ant
24
11
GEO-INFER-COMMS
geo_infer_comms
19
20
GEO-INFER-AI
geo_infer_ai
18
21
GEO-INFER-OPS
geo_infer_ops
17
18
GEO-INFER-AG
geo_infer_ag
16
12
Governance, risk and
domain
GEO-INFER-PEP
geo_infer_pep
40
16
3

## Page 4

Theme
Module
Package
Source files
Test files
GEO-INFER-ECON
geo_infer_econ
36
18
GEO-INFER-SEC
geo_infer_sec
22
20
GEO-INFER-INSURANCE
geo_infer_insurance
21
12
GEO-INFER-METAGOV
geo_infer_metagov
21
16
GEO-INFER-NORMS
geo_infer_norms
20
15
GEO-INFER-HEALTH
geo_infer_health
18
15
GEO-INFER-RISK
geo_infer_risk
15
24
GEO-INFER-CIV
geo_infer_civ
5
7
GEO-INFER-ORG
geo_infer_org
5
7
GEO-INFER-REQ
geo_infer_req
5
7
Data, API and
applications
GEO-INFER-DATA
geo_infer_data
30
28
GEO-INFER-API
geo_infer_api
23
14
GEO-INFER-ART
geo_infer_art
20
13
GEO-INFER-IOT
geo_infer_iot
19
18
GEO-INFER-APP
geo_infer_app
13
9
GEO-INFER-EDU
geo_infer_edu
7
7
Infrastructure and
validation
GEO-INFER-TEST
geo_infer_test
28
60
GEO-INFER-GIT
geo_infer_git
22
19
GEO-INFER-LOG
geo_infer_log
21
20
GEO-INFER-BIO
geo_infer_bio
12
10
GEO-INFER-INTRA
geo_infer_intra
9
10
GEO-INFER-EXAMPLES
geo_infer_examples
7
11
The themes divide the framework by the kind of claim each module is responsible for. Spatial and place-based modules own
geometry, indexing, time, and the environmental domains layered on them.
Bayesian and active inference modules own the
probabilistic machinery: numerical and statistical primitives in GEO-INFER-MATH, variational and expected free energy in GEO-INFER-
ACT, samplers and posterior diagnostics in GEO-INFER-BAYES, statistical parametric mapping in GEO-INFER-SPM, cognitive modeling
in GEO-INFER-COG, and scenario simulation in GEO-INFER-SIM. Agents and AI orchestration modules turn those methods into acting
systems — autonomous and swarm agents, machine-learning services, operations orchestration, and messaging. Governance, risk
and domain modules apply them to decisions with consequences: hazard and risk modeling, insurance underwriting, economics,
norms and compliance, security, and health.
Data, API and applications modules own ingest, storage, service interfaces, and
the human-facing surfaces. Infrastructure and validation modules own the repository’s own evidence: the unified test framework
in GEO-INFER-TEST, cross-module documentation in GEO-INFER-INTRA, worked integration examples in GEO-INFER-EXAMPLES, and
repository tooling.
Theme membership is a statement about intent, not about size or maturity. tbl. 1 reports source-file and test-file counts; the
supplemental catalog’s index reports non-empty source lines. These are different measures of implementation surface and need not
rank modules in the same order.
3.3
Theme Map
tbl. 2 states the declared grouping compactly. Short names omit the shared GEO-INFER- prefix, exactly as the generator’s figures
do.
Table 2: The declared theme map, mirroring the generator’s enforced grouping. Which theme a module belongs to is an editorial
declaration enforced by the build: a measured module that is unthemed, absent, or declared twice fails the build. The table carries
no counts — per-module measured surfaces are in tbl. 1, and per-module prose entries are in the Supplemental Module Catalog
(sec. 9).
Theme
Modules
Responsibility
Spatial and place-based
SPACE, PLACE, TIME, MARINE, WATER,
FOREST, CLIMATE, ENERGY, TRANSPORT,
EMERGENCY
Geometry, indexing, time, and the
environmental and infrastructural
domains layered on them
Bayesian and active inference
BAYES, SIM, SPM, COG, ACT, MATH
The probabilistic machinery: numerical
primitives, variational and expected free
energy, samplers and diagnostics,
cognitive modeling, simulation
Agents and AI orchestration
AGENT, AG, AI, ANT, OPS, COMMS
Autonomous and swarm agents,
machine-learning services, operations
orchestration, and messaging
4

## Page 5

Theme
Modules
Responsibility
Governance, risk and domain
INSURANCE, RISK, METAGOV, NORMS, ECON,
PEP, REQ, SEC, CIV, HEALTH, ORG
Decisions with consequences: hazard and
risk, insurance, economics, norms and
compliance, security, health, and
organizational structure
Data, API and applications
API, APP, DATA, IOT, ART, EDU
Ingest, storage, service interfaces, and
the human-facing surfaces
Infrastructure and validation
INTRA, TEST, LOG, GIT, EXAMPLES, BIO
The repository’s own evidence: unified
tests, cross-module documentation,
repository tooling, and worked examples
3.4
Spatial Substrate
The framework’s spatial substrate supplies indexing, place, and time contracts through three modules. The theme map does not
establish an import dependency from every module to each member of this substrate.
GEO-INFER-SPACE owns indexing and geometry. Its SpatialIndexingInterface is a backend-dispatching facade rather than
a direct H3 binding, so H3 is one implementation of a spatial index and not a hard dependency of the framework’s spatial API.
H3 resolution choice is itself a guarded operation: geo_infer_space.core.h3_policy estimates cell counts from the published
average cell area at each resolution 0 through 15, selects the finest resolution whose estimated grid stays within a soft target,
and raises H3HardCapExceededError rather than allocating a grid beyond a hard cell cap.
The policy module deliberately im-
ports no H3 runtime, so the guard remains importable in an environment where the H3 backend is absent. Above the flat grid,
geo_infer_space.nested maintains parent-child hexagon hierarchies with boundary detection, message passing across boundaries,
and lumping, splitting, and aggregation operations — the structure that lets an inference run at one resolution be related to a
coarser or finer one.
GEO-INFER-PLACE binds analyses to named places. PlaceInterface is a single entry point that orchestrates location-specific
analyzers, data acquisition, and temporal analysis for a configured region, so a place-scoped study is a configuration of shared
machinery rather than a fork of it.
GEO-INFER-TIME owns the temporal axis under the same discipline.
Its inference_schedule validates that a sequence of
timestamps is timezone-aware, ordered, and exactly aligned to the declared model step, and raises on a missing interval instead of
interpolating one: a gap in observations is treated as something the model must be asked to predict, not something the scheduler
may fill. Offsets are normalized to UTC before instants are compared.
These checks address representational alignment. A cell identifier and UTC timestamp do not specify whether a value is a point
measurement, an area average, a population count, or an estimate over a time interval. Regridding and aggregation can change
the estimand and its uncertainty (Gotway and Young 2002). In particular, H3’s exact logical hierarchy must be distinguished from
approximate geometric parent-child containment (Uber Technologies, n.d.). A study must declare spatial and temporal support,
units, and aggregation assumptions in addition to satisfying the software contract.
3.5
Source Surfaces
• GEO-INFER-*/src/ and GEO-INFER-*/tests/
• GEO-INFER-TEST/
• GEO-INFER-INTRA/docs/
• README.md
• AGENTS.md
• pyproject.toml
• uv.lock
The source surface contains 1,042 Python files and 333,178 non-empty source lines. The three research-focus modules contain
66, 38, and 15 source files respectively, with corresponding test surfaces of 67, 28, and 24 files.
3.6
Template Boundary
The manuscript is rendered locally from output/manuscript/ after the project pipeline resolves its variables.
The tracked
manuscript/ directory remains the authored source; output/ contains disposable figures, JSON evidence, and resolved copies
generated from this checkout.
4
Methods
4.1
Research Construction Method
The manuscript pipeline performs a deterministic source-first pass. It discovers every GEO-INFER-* directory containing src/, mea-
sures Python source and test surfaces, reads the project version from pyproject.toml, and records the current Git commit, branch,
commit date, working-tree dirtiness, and source fingerprint. The inventory is written to output/data/research_inventory.json
before any prose is resolved.
5

## Page 6

The research focus is the composable path from Active Inference through Bayesian inference to risk analysis (Friston 2010;
Parr et al. 2022; Heins et al. 2022). The pipeline does not synthesize results or infer performance from file counts; it reports
implementation and evidence surfaces separately, then delegates behavioral claims to the repository’s validators and test suites.
4.2
Composition Contract
The composition contract is the set of interface obligations that let the three spine modules be developed and tested in-
dependently and still be run in sequence.
It is authored, not inferred:
the obligations below are recorded in GEO-INFER-
INTRA/docs/research_grade_inference_contracts.md, and the module source, tests, and strict validators remain authoritative
where that page drifts. The contract is auditable in the sense that every clause names a symbol in the checkout that can be read,
called, and tested.
4.2.1
Typed results
The ACT part of the contract exposes typed return objects, so a caller can inspect declared fields before adapting them to
another module’s inputs.
geo_infer_act.core.types declares three of them.
FreeEnergyBreakdown carries a scalar free en-
ergy together with its accuracy, complexity, entropy, pragmatic_value, epistemic_value, risk, and ambiguity components.
PolicyEvaluation carries a policy, its expected free energy, its selection probability and index, and the same component decom-
position. ActiveInferenceStepResult carries the beliefs, the chosen action, the realized free energy, the optional expected free
energy, and the PolicyEvaluation that produced the action. Each exposes to_dict(), which converts NumPy scalars, arrays, and
nested typed results into JSON-safe values, so a diagnostic can be serialized into an evidence record without a bespoke encoder.
4.2.2
Active Inference
For a categorical model with belief 𝑞(𝑠), reference state distribution 𝑟(𝑠), and a coerced observation likelihood̂ 𝑝(𝑜∣𝑠),
FreeEnergyCalculator.compute_categorical_free_energy() computes complexity minus accuracy in (1),
𝐹= ∑
𝑠
𝑞(𝑠) [log 𝑞(𝑠) −log 𝑟(𝑠)] −∑
𝑠
𝑞(𝑠) loĝ 𝑝(𝑜∣𝑠),
(1)
and reports the belief entropy −∑𝑠𝑞(𝑠) log 𝑞(𝑠) alongside it. Terms are computed with a small additive constant inside each
logarithm for numerical stability, and the vectors are normalized before use. The current API populates 𝑟(𝑠) from its argument
named preferences, or uses a uniform reference when none is supplied. In the usual variational interpretation, 𝑟(𝑠) would represent
a generative state prior; a desired outcome distribution has a different modeling role (Parr et al. 2022). The API’s argument
name does not establish that those roles are scientifically interchangeable. This equation describes the local categorical calculator;
factored and external-backend paths must be interpreted using their own generative-model contracts.
The local compute_policy_expected_free_energy() helper implements a configurable policy score. For its preference-bearing
branch, let 𝑐(𝑠) be the normalized preference vector aligned to the predictive state vector̃ 𝑞, with an expected posterior̃ 𝑞+ where
supplied, a temporal discount 𝛾, and an exploration weight 𝛽:
𝐺(𝜋) = 𝛾(−∑
𝑠̃
𝑞(𝑠) log 𝑐(𝑠)) −𝛽𝐷KL(̃𝑞+ ‖̃ 𝑞) + risk + ambiguity,
(2)
where the risk term is a declared risk preference scaled by the variance of the predictive distribution and the ambiguity term is
supplied by the policy. When no expected posterior is supplied, predictive entropy replaces the KL term as an exploration proxy.
Without configured preferences, the pragmatic term is uniform-reference cross-entropy when an expected observation is supplied,
and zero otherwise. A policy may instead supply a finite score directly; the returned metadata identifies that case and does not
reconstruct an unavailable decomposition. Computed terms are exposed in FreeEnergyBreakdown. This operational convention,
including its variance-based risk and entropy proxy, is not asserted to be a general derivation of expected free energy or identical to
the external pymdp backend (Heins et al. 2022).
Three further obligations bind the module:
• ActiveInferenceModel.act() accepts scalar or sequence-valued control configuration and validates action availability before
selecting a policy.
• Categorical H3 inference uses the real inferactively-pymdp adapter when its matrix contract is present. A local fallback is
opt-in through allow_local_pymdp_fallback, and a failure of the optional backend is never reported as a backend result. The
same rule governs the optional RxInfer and Bayeux integrations: they either return posterior data produced by the external
backend or use an explicitly labelled local sampler.
• Read-only H3 grid inference snapshots and restores the policy-selector RNG, so running a diagnostic does not change a later
stochastic decision. H3 observations, transition matrices, and belief vectors are shape-checked before Bayesian updates, and
nested H3 results retain typed cell, level, and parent-child diagnostics.
4.2.3
Bayesian inference
GEO-INFER-BAYES supplies the posterior machinery the spine consumes (Gelman et al. 2013). Its obligations are about reproducibility
and about refusing to report a diagnostic that is not defined:
• ABC, SMC, MCMC, HMC, variational inference, and spatio-temporal Gaussian process sampling use instance-local NumPy
generators. A caller’s global RNG state is not part of the sampler contract.
6

## Page 7

• MCMC and HMC flatten scalar and array-valued parameters internally and restore the declared parameter shapes in returned
draws. The HMC no-U-turn path performs recursive tree construction with an explicit no-U-turn check. The methodological
reference for that construction is Hoffman and Gelman (Hoffman and Gelman 2014); the citation does not establish numerical
equivalence between the local sampler and another implementation.
• Variational inference accepts vector mean-field parameters and preserves the caller’s initial variational parameters during
updates. Full-rank covariance currently carries an explicit scalar-parameter boundary.
• Diagnostics report effective sample size, Monte Carlo standard error,̂ 𝑅, and Geweke statistics.̂ 𝑅is reported as NaN for a
single chain, because between-chain convergence is undefined there; it is not replaced with a misleading scalar.
• PosteriorAnalysis.credible_interval() returns the equal-tailed interval between the 100𝛼/2 and 100(1 −𝛼/2) percentiles
of the posterior draws. It requires 0 < 𝛼< 1 and rejects missing, empty, or non-finite draws.
• SpatioTemporalGP.predict() accepts only an (𝑛, 3) matrix of 𝑥, 𝑦, and time; split spatial/temporal arguments are rejected.
Posterior predictions fit a concrete spatial GP for each draw without mutating the fitted model.
These diagnostics summarize the supplied draws. Finite effective sample size or a between-chain statistic does not establish
identifiability, posterior calibration, or suitability of a likelihood. A study still needs checks of sampling behavior, prior sensitivity,
and predictions against its stated observational target (Gelman et al. 2013). The manuscript does not attribute a particular modern
diagnostic estimator to a method merely because it returns a field named effective sample size or̂ 𝑅.
4.2.4
Numerical conventions in composed analyses
MATH’s MIMO helper evaluates independent equal-power transmit streams using the isotropic covariance expression described by
Tse and Viswanath (Tse and Viswanath 2005, chap. 8). An explicit total power is divided among transmitters; the default retains unit
power per transmitter. Singular-mode log-rates avoid constructing a Gram matrix or determinant. This fixed covariance rate does
not optimize a channel-dependent transmit covariance. Parallel-channel waterfilling takes power gains and leaves zero-gain channels
unallocated. Spatial Shannon and Rényi entropy preserve the requested logarithm base. Analytic and constrained-optimization
references check these software conventions; they do not establish a physical channel model.
ART’s bilinear display resampling preserves band axes and aﬀine footprints, including rotated grids, while excluding masked
contributors. It does not promise area averages or conservation of cell totals. A composed analysis must choose resampling semantics
appropriate to its measured quantity before interpreting an output as scientific evidence.
4.2.5
Risk modeling
GEO-INFER-RISK is where the spine’s output becomes a decision quantity, and its obligations are correspondingly about declared
bounds (Coles 2001):
• RiskParameters validates its numerical contract at construction: the confidence level must be finite and in (0, 1), the time
horizon and Monte Carlo iteration count must be positive integers, the spatial resolution must be finite and positive, and the
seed is resolved eagerly so a bad seed surfaces at construction rather than at the first draw. Component outputs must be
aligned, finite, non-negative, and within their declared probability bounds.
• Point-estimate uncertainty bounds come from declared component bounds. When no component uncertainty is declared, the
lower and upper bounds equal the point estimate and the result identifies that source explicitly; arbitrary fixed percentage
bands are not used.
• Monte Carlo runs use a local seeded generator and expose the configured percentile keys alongside the established result names.
Hazard event timestamps are reproducible for seeded runs.
• Return-period intensities require a fitted hazard model exposing a finite intensity mean and a finite, positive standard deviation;
the return period 𝑇must be finite and greater than one.
The local helper uses a Gumbel approximation, with moment
matching from the fitted mean̄ 𝑥and standard deviation 𝑠: the scale is 𝜎= 𝑠
√
6/𝜋, the location is 𝜇=̄ 𝑥−𝛾𝐸𝜎with 𝛾𝐸the
Euler-Mascheroni constant, and the 𝑇-period return level is 𝑧𝑇= 𝜇+ 𝜎(−log(−log(1 −1/𝑇))).
• EnhancedRiskEngine validates configuration before creating output resources, checks available integration APIs, and supports
close() plus context-manager lifecycle for its executor and file handler. RiskEngine calibration rejects unsupported maximum-
likelihood and underspecified Bayesian requests explicitly; only validated cross-validation inputs produce calibration results.
Interpreting a return period in years requires observations with the declared annual support and a defensible extreme-value
sampling model. The algebraic quantile alone does not establish stationarity, independence, tail fit, or uncertainty in extrapolation
(Coles 2001).
Likewise, an internal fit or calibration flag records local model state rather than evidence of calibration against
independent field data.
4.2.6
What the contract does and does not establish
The contract constrains interfaces, provenance, and refusal behavior. It does not establish that any model in the checkout is well-
calibrated against field data, and it makes no claim about predictive skill. Its purpose is narrower and checkable: a value crossing
a module boundary carries a declared shape, a declared source, and declared bounds, and a module that cannot honor one of those
should fail explicitly within the checked path. These obligations are scoped to the named contracts, not a claim that every method
in the framework checks every scientific assumption.
7

## Page 8

4.2.7
Scientific obligations across a boundary
The following review questions accompany a composed study. They distinguish software checks already named above from scientific
decisions that cannot be inferred from serialization or successful execution.
Table 3: Review obligations for a composed analysis. The software column names inspectable contracts; the study column is not
represented as an automated guarantee. Shared indexing does not solve the statistical change-of-support problem (Gotway and
Young 2002).
Boundary
Software evidence
Study-level obligation
Observation to spatial state
H3 cell order, shape, duplicate and
allocation checks; explicit missing values
Declare coordinate reference, units,
observation error, spatial support, and
aggregation weights.
Observation to time step
UTC alignment and declared scheduling
interval
Distinguish an instant from an interval
total or mean; justify handling of gaps
and temporal dependence.
State to inference
Model dimensions, typed components,
explicit backend identity
Specify state and observation meanings,
priors, likelihoods, preference
interpretation, and approximation
assumptions.
Posterior to risk
Finite draws, declared parameter shapes
and component bounds
Preserve dependence and distinguish
parameter, observation, and decision
uncertainty when propagating draws.
Risk to decision
Declared horizons, probability bounds
and return-period inputs
Justify exposure, vulnerability, loss units,
decision costs, and external calibration.
4.3
Script, CLI, and Agent Composition
geo_infer_api.AgentSession is a common execution layer for Python scripts, the persistent JSONL CLI, and the stdio Model
Context Protocol server. agent_catalog.py discovers public definitions without importing each scientific backend, while describing
or calling a target resolves its owning module in the active environment. Catalog presence therefore establishes discoverability, not
availability of every optional dependency.
The session validates operation fields and selectors before dispatch. JSON requests can construct scientific values through declared
codecs and pass native results onward through process-local references. For example, a completed OPS task’s get_task_result()
retains its native value even though the workflow’s historical status summary renders results as strings. Typed codecs and native
handles prevent an array’s shape or an object’s identity from being reduced to its printed representation during composition.
Lifecycle is explicit: retained references belong to one live session, context operations enter and exit native context managers,
and releasing a reference does not imply calling an arbitrary object’s cleanup method. Calls execute with the authority of the local
Python process. A batch stops on failure but does not roll back preceding effects. These are execution interfaces, not a sandbox, a
scientific workflow specification, or a guarantee of recovery from partial external effects.
4.4
Performance Measurement Boundary
Execution profiling and timing experiments answer different questions. Python 3.15’s profiling.tracing records deterministic
call events; profiling.sampling estimates stack occupancy. Instrumentation changes the execution being measured, and sampled
counts are not exact call counts (Python Software Foundation, n.d.). A comparative speed claim requires a separate timing design
with a declared workload, warmup, repetitions, environment, cache state, and uncertainty; profile durations alone do not establish
a speedup.
Repository profile receipts should identify the interpreter, profiler, command, source fingerprint, dependency environment, and
produced artifacts. A successful Python 3.15 profile qualifies only the named workload in that environment. It does not establish
that the full scientific dependency stack or every module is supported on Python 3.15.
The asynchronous timing helpers in
geo_infer_test.core.performance_monitor await work to completion; constructing a coroutine is not counted as completing an
inference task.
4.5
Figure and Caption Method
The figure producer builds 4 figures from the same measured inventory used for the manuscript variables.
PNG figures, SVG
companions, JSON and CSV datasets, captions, labels, generator paths, commit, source hash, and content digests are recorded in
the figure registry, figure_registry.json, under output/figures. Each caption is a complete sentence that names the population,
encoding, provenance, and interpretation boundary. Figures are drawn at the printed size of the render’s text block, so the type
in a figure is set at the point size it is authored at rather than being scaled down by the renderer. This medium-aware layout
and explicit captioning follow scientific figure-design guidance (Rougier et al. 2014). The companion data expose the values and
encodings used to draw each figure; they are checked against recorded hashes along with the rendered representations.
8

## Page 9

The optional template-backed render lane additionally places the graphical abstract on its title page: config.yaml points the
template’s cover slot at the same generated PNG used by the Abstract section. The cover and Abstract therefore share panel
content derived from the declared themes, the Methods section, and the published verification record. The in-repository render lane
uses its own Pandoc and XeLaTeX path; configuring a template cover slot alone does not establish that this lane renders a cover.
Figure 2: Repository-derived inventory of the 45 src/-bearing GEO-INFER modules at commit 71ce1f774. Each row is one module:
the blue bar counts its tracked Python source files and the orange bar its tracked Python test files, both read against the shared
Files axis at the foot of each panel. Modules are ordered by source-file count, largest first, and the rows continue from the left
panel into the right one, so bar length is comparable across both panels; row labels drawn in the dark accent colour mark the
ACT, BAYES, RISK research-spine modules. Counts are measured from the tracked checkout at source hash 3fa729adb849bd94,
not entered by hand. They describe implementation and evidence surfaces, not correctness: what the spread shows is where the
repository concentrates its code, and that several modules carry more test files than source files, so the verification surface does not
scale with implementation size.
4.6
Module Catalog Method
The per-module entries of the Supplemental Module Catalog (sec. 9) are authored, one file per module under manuscript/sections/,
named by the module’s lowercase slug. Each entry is verified against three surfaces rather than written from memory: the public
interface is read from package exports in __init__.py and, where imports are submodule-specific, the owning implementation.
Verification surfaces are checked against the module’s test tree, and the theme role restates the declared grouping the generator
enforces. Entries are plain prose — one ## heading naming the module, then paragraphs — and carry no tokens, labels, figures, or
raw LaTeX, because the render combines them from the tracked source after the generator’s token substitution has run; a quantity
that belongs in the catalog belongs in its generated index table instead. Authored entries do not duplicate source or test counts,
rank suite quality by file counts, or treat local software fixtures as field validation.
The render wiring is deliberate and fail-closed: S02_module_catalog.md is a published section whose position in the section order
is fixed in scripts/render_manuscript_pdf.py, and the combine step appends every manuscript/sections/*.md in alphabetical
order after it, refusing to render if the catalog has no entries. The catalog’s authoritative module set stays the generator’s measured
inventory — the index table is generated from it — so a prose entry can elaborate a module but cannot add one the build does not
measure.
9

## Page 10

Figure 3: Implementation and verification surfaces for the ACT, BAYES, RISK research spine at commit 71ce1f774. Each group
is one module: the blue bar counts its tracked Python source files and the orange bar its tracked Python test files, both read
against the shared Files axis, and the number above each bar states the count directly, so no axis tracing is needed. Measured
from the tracked checkout at source hash 3fa729adb849bd94 by the same inventory pass that produces every other quantity in this
manuscript. The spine is deliberately small, and each module’s test surface is on the order of its source surface, which is what makes
the free-energy, sampler, and risk-bound obligations quoted in the Methods section reviewable in a single sitting.
Figure 4: Repository validation surface at commit 71ce1f774. The left panel counts the 827 tracked Python test files by the directory
category they live in (integration, other, performance, unit); those categories are mutually exclusive, and the build refuses to publish
if they do not sum to the total. The right panel reports three measured evidence surfaces: the 45 src/-bearing modules, the 266
cross-module documentation pages under GEO-INFER-INTRA/docs/, and the 17 validator entry points in GEO-INFER-TEST.
Numbers above each bar state the counts directly. Measured from the tracked checkout at source hash 3fa729adb849bd94. These
bars describe the evidence surfaces that exist, not claims that any of them passed; executed-command outcomes are published
separately in the per-group verification record.
10

## Page 11

4.7
Evidence Promotion and Verification
Research claims are promoted in this order:
1. Discover the source surface and write a provenance-bearing inventory.
2. Generate figures and captions from measured data, failing if a declared figure is absent, unregistered, or larger than the
printable box.
3. Run the strict repository, documentation, skills, model, reproducibility, and source checks; optionally run the full unit, inte-
gration, performance, and H3 suites.
4. Inject every volatile value into output/manuscript/ and reject unresolved uppercase tokens.
5. Review the resolved manuscript and registry together before publication.
4.8
Template Compliance
Each publication section has one H1 label, every figure uses labeled Pandoc image syntax, captions are sourced from the figure
registry, and generated copies contain no unresolved variable tokens.
5
Artifacts and Evidence
5.1
Evidence Inventory
Table 4: Evidence inventory of the generated artifacts. Each row names one artifact manuscript/generate_research_artifacts.py
writes in the same pass that produced this manuscript’s figures and variables, together with the role it plays: the inventory and the
variable map record what was measured, the verification record what was executed, the figure registry what was drawn and how
each representation is digested, and output/manuscript/ is what the renderer consumes. None of the rows is authored by hand, so
a stale or missing row is a build defect rather than a documentation gap.
Surface
Role
output/data/research_inventory.json
Machine-readable repository measurements and source
provenance.
output/data/manuscript_variables.json
Complete token map used for manuscript injection.
output/data/research_verification.json
Commands actually run, statuses, return codes, durations,
output tails, and execution receipt references.
figure_registry.json under output/figures
Figure labels, captions, provenance, and byte hashes for PNG,
SVG, JSON, and CSV artifacts.
Per-figure JSON and CSV under output/figures
Machine-readable measurements and encoding data used by
each figure.
output/manuscript/
Resolved publication copies consumed by a renderer.
5.2
Current Measured Surface
The generated inventory contains 1,042 Python source files, 333,178 measured non-empty source lines, 827 Python test files, 266
cross-module documentation pages under GEO-INFER-INTRA/docs/, and 17 validate_*.py validator scripts in GEO-INFER-TEST. Test
files are partitioned by the directory they live in into 681 unit, 87 integration, 6 performance, and 53 other; those four are mutually
exclusive and sum to 827, and the build fails if they do not. H3 coverage is a cross-cutting tag rather than a fifth partition: 19 test
files carry h3 in their filename, and they are distributed across the categories above.
These are evidence-surface counts, not estimates of scientific validity. The verification record currently reports 7 passed; its
exact command-level outcomes are published per group in tbl. 5.
5.3
Verification Record
The verification record in output/data/research_verification.json is the manuscript’s only source of executed-command evi-
dence. It is a schema-versioned object holding whether full validation was requested and one result entry per command group that
ran, each carrying the group name, the exact command line, a passed / failed / timeout status, the process return code, the
elapsed duration in seconds, and a tail of captured output. Newly executed groups also carry a repository-relative receipt reference
into .geo-infer-test-results/runs/. Shared execution retains each attempt’s command, complete captured output, and artifact
hashes in its own directory; failed attempts survive subsequent executions. The bounded output tails and table rows summarize
those receipts. Older stored records may have no receipt reference. Execution uses monotonic deadlines and process-tree cleanup.
Ordinary failures and timeouts are recorded without assertion retries, and later groups still run. An interruption retains the inter-
rupted attempt’s failure and stops admission; the remaining groups are reported as not run. The record also carries the commit
and source fingerprint of the checkout its commands ran against, because those commands take minutes while a render is bounded:
a build that executes none of them republishes the stored record rather than emptying it, and the record’s own stamps are what
keep that republication honest. This build publishes a verification record measured on this build’s own tree, commit 71ce1f774
(source hash 3fa729adb849bd94). A build that runs no verification command cannot write an empty record over a populated one,
so a render taken mid-development degrades to a stated provenance gap rather than to deleted evidence.
11

## Page 12

The generator defines command groups in two tiers. The default tier byte-compiles every module source tree, example tree,
and the manuscript package, then runs the strict repository-contract, documentation, skills, test-contract, model-contract, and
reproducibility validators in GEO-INFER-TEST. Passing --full-validation adds a second tier — the unit, integration, performance,
and H3-migration suites driven through the unified test runner.
Which tier a record was measured at is a property of the record, not of the build that republishes it, and it travels with the results
for that reason. The record published here was measured at the default tier, which defines 7 command groups in total, and every
count below is taken against that definition. The numerator and denominator therefore describe the same command population,
including when a build republishes a record from a wider tier. build_variables refuses to render a record whose outcomes do not
sum to its own defined-group count, and --check refuses a published bundle whose counts disagree with the record it republishes.
The record reports 7 passed: 7 groups passed, 0 failed, and 0 of the 7 groups its tier defines produced no recorded outcome.
The unrun count is derived from the record and the command definitions together, so a group that is defined and skipped is counted
as skipped rather than silently disappearing from the denominator. A build invoked with --publication writes the artifacts it
measured and then exits non-zero rather than certify a record that is empty or that contains a failed group, so the measurement
survives on disk while the build does not pass; a build invoked without it publishes whatever the record holds, including failures.
Table 5: Per-group verification record for this build, measured at the default tier against commit 71ce1f774 at source hash
3fa729adb849bd94. Every command group that tier defines has one row: Exit is the process return code, Seconds the wall duration
observed, and Status is passed, failed, timeout, or not run — a group that did not run is printed, never omitted. Read the table
as the command-level evidence behind 7 passed: a failed group is published with its return code instead of being summarised away.
Group
Command
Status
Exit
Seconds
compile
python -m compileall -q GEO-INFER-*/src GEO-
INFER-*/examples manuscript
passed
0
2.286
repository-contracts
uv run python GEO-INFER-
TEST/validate_repo_contracts.py --strict-
source-language
passed
0
85.807
documentation
uv run python GEO-INFER-
TEST/validate_documentation.py --strict
passed
0
0.793
skills
uv run python GEO-INFER-
TEST/validate_skills.py --check-xrefs
passed
0
0.259
test-contracts
uv run python GEO-INFER-
TEST/validate_test_contracts.py --strict
passed
0
2.704
model-contracts
uv run python GEO-INFER-
TEST/validate_model_contracts.py --strict --
seed 42
passed
0
2.128
reproducibility
uv run python GEO-INFER-
TEST/run_model_audit.py --seed 42 --
reproducible
passed
0
2.068
tbl. 5 is the command-level evidence behind the summary above. A failed group is published with its return code instead of being
summarised away, which is what makes passed, failed, and not run three distinct published states rather than two. The same
discipline now runs one level deeper, inside the harnesses that produce the recorded command groups. A coverage-floor measurement
whose suite fails mid-measurement records the failing testcases named in its JUnit report, and the gate’s FAILED-SUITE verdict
prints those names — bounded at twenty, with a stated overflow count — instead of reducing a failed suite to its return code.
The unified test runner carries the same rule into its final summary: --show-failures prints each failed suite’s failing test names,
JUnit-backed suites exactly and validators or timed-out commands as a bounded output tail, and the machine-readable summary
records the names whether or not the flag is passed. The verdict a human reads and the summary a tool parses therefore publish
the same failure evidence, and a one-line summary can no longer be the place where the failing tests disappear.
The commands are minutes long and a render hydrates on a bounded timeout, so the record is stamped with the source hash,
commit, and tier it describes and is reused whenever it still names them. Reuse is the default at every tier, including a build that
was not asked to verify: a stored record that still describes this tree is this build’s evidence, and overwriting it with an empty
one would delete a measured result and republish not run in its place. A record that names a different tree is not this build’s
measurement, but it is not discarded either: a build that ran no command carries it forward with its own stamps and publishes the
provenance gap, because a stated gap is worth more than a deleted measurement. Only an absent, unreadable, or command-free
record can be replaced by an empty one. --rerun-verification declines the shortcut, so a build that was asked to verify runs
the commands again rather than reusing a matching record; on its own it asks for no measurement, and it never licenses deleting a
record it does not replace.
5.4
Generated Figures
The registry declares 4 publication figures:
• fig. 1 summarises the composition contract end to end, from the themed module set through the verification loop to executable
claims, and supplies the cover image for the template-backed render lane.
• fig. 2 measures implementation and test surfaces across all modules.
12

## Page 13

• fig. 3 isolates the Active Inference, Bayesian, and RISK modules named by the research agenda.
• fig. 4 compares discovered test categories with repository documentation and validator surfaces.
Each figure has a PNG for the existing render layout, an SVG vector companion, and JSON and CSV data companions. These
are representations of the same measured evidence, not additional independent results. The registry records their paths and SHA-
256 digests; --check validates the complete published artifact closure rather than trusting file existence or a token map alone. A
matching digest establishes correspondence to the recorded bytes, while interpretation still depends on the inventory’s definitions
and scope.
Figure design separates the measured population, visual encoding, and interpretation boundary in the caption, following guidance
to adapt figures to their medium and communicate their evidence clearly (Rougier et al. 2014). Vector output preserves scalable
marks and text; machine-readable companions allow readers to inspect values without estimating them from bar lengths. Neither
format establishes the scientific validity of what is counted.
5.5
Evidence Levels
The manuscript distinguishes three levels of evidence. Inventory establishes which files, public interfaces, and checks are present.
Execution receipts establish the outcomes of named commands against a recorded source and environment. Empirical evaluation
would establish how a specified model performs on an independently justified dataset and target population. The first two levels
support software review and reproduction; they cannot be promoted to the third by adding tests or increasing source counts (Oreskes
et al. 1994).
External CI, historical qualification bundles, and profiling receipts may provide additional evidence, but they enter a manuscript
claim only through their own identifiable provenance. Their successful outcomes are not silently added to the generated verification
table, and an earlier commit’s result is not presented as a measurement of this checkout.
5.6
Claim Discipline
A claim is manuscript-ready only when it has one of the following support types:
• A passing test or validator command.
• A generated output with a deterministic producer and provenance registry.
• A source ledger, manifest, or configuration file.
• A resolved entry in references.bib for external literature.
6
Reproducibility
6.1
Local Generation
After committing authored source changes, refresh the generator-owned metadata explicitly:
uv run python manuscript/generate_research_artifacts.py --refresh-config
Review and commit the resulting manuscript/config.yaml change as a separate config-only commit. Then generate the inven-
tory, figures, captions, variables, verification record, and resolved manuscript copies from the clean checkout:
uv run python manuscript/generate_research_artifacts.py
uv run python manuscript/generate_research_artifacts.py --verify
uv run python manuscript/generate_research_artifacts.py --full-validation
uv run python manuscript/generate_research_artifacts.py \
--full-validation --publication
uv run python manuscript/generate_research_artifacts.py --check
The first command performs the source inventory and artifact generation. The second records strict repository and research-
model checks. The third adds the full unit, integration, performance, and H3 suites. Generation requires a clean working tree and
current tracked metadata before it writes outputs. An ordinary development build may opt into --allow-dirty, which can refresh
metadata and records the actual working-tree state. Publication explicitly rejects --allow-dirty; it cannot certify uncommitted
source. Publication also requires verification mode and refuses an empty or failing evidence record. A failed verification result
remains available for diagnosis rather than being erased.
The final --check command writes nothing. It checks the published evidence against the measured checkout and validates the
registered artifact closure, including content hashes, so a render cannot accept a token map while ignoring changed figure bytes.
The generated JSON record remains the only source for the manuscript’s verification summary; a successful freshness check is not
a replacement for executing tests.
6.2
Reproducibility Contract
This contract operationalizes computational reproducibility through recorded commands, inputs, software provenance, and retained
intermediate evidence (Sandve et al. 2013). It does not make the independent observations needed to assess a scientific model. The
hash of an artifact demonstrates byte identity against a recorded digest; it does not establish the truth of the artifact’s contents.
13

## Page 14

• Do not cite results that cannot be regenerated or directly traced.
• Keep generated outputs under output/ and authored manuscript source under manuscript/, with the single declared exception
recorded below.
• Keep private data, credentials, and unpublished sensitive details out of the manuscript.
• Record exact verification commands, commit, source hash, and figure registry before marking this manuscript publication-
ready.
• Treat passed, failed, and not run as distinct states; never convert an absent verification record into a passing claim.
• Never delete an executed-command record a build did not re-measure; carry it forward with its own commit and source hash
and publish the gap instead. A build that does re-measure is widened to cover every group the stored record holds, so replacing
the record cannot narrow the measured command population or omit a previously recorded failure without re-measuring it.
• Publish every verification count against the tier the record was measured at, and check that the counts sum to it. The tier
is a property of the record, not of the build republishing it. Both the numerator and denominator must refer to that same
command population.
6.3
Generator-Owned Tracked Source
One tracked file under manuscript/ is written by the generator rather than by an author: manuscript/config.yaml. The renderer
copies the tracked config.yaml over the token-resolved copy in output/manuscript/ before rendering, so a variable token left in
that file would reach the title page verbatim instead of being substituted. Four fields are therefore resolved into the tracked file by
explicit metadata refresh and marked # generator-owned in place: the project version, the title-page date, the publication year,
and the licence. Everything else in config.yaml, and every other file under manuscript/, is authored.
The title-page date is derived from the last commit that touched anything other than config.yaml itself. That choice makes
the value a fixed point: recording the refreshed file creates a newer commit, and a date derived from HEAD could never settle. A
clean generation performs a dry-run comparison first and rejects stale metadata before modifying tracked source or outputs. Only
--refresh-config, or a declared dirty development build, writes the resolved fields. The separate source and config-only commits
make the source date stable while preserving a clean publication tree. The --check mode compares the tracked config.yaml against
the published token map, so a title page that describes a different build than the evidence bundle beside it fails rather than shipping.
6.4
Reusable Figure Evidence
Each registered figure retains the PNG consumed by the existing manuscript layout, a vector SVG companion, and machine-readable
JSON and CSV datasets. The companions make the encoding and its underlying measurements inspectable without extracting values
from pixels. They do not add new observations or turn repository counts into scientific outcome measurements. Registry hashes
bind each representation to the published bytes; the inventory and source fingerprint establish which checkout supplied the data.
These formats support reuse, but durable public deposition, identifiers, licensing, and retention remain separate responsibilities.
The presence of structured metadata alone is not a FAIR compliance assessment (Wilkinson et al. 2016).
6.5
Recorded Build
This source manuscript is resolved at commit 71ce1f774 on branch unavailable, commit date 2026-10-25T22:14:20-07:00, source
hash 3fa729adb849bd94, Python 3.11.17. The uncommitted-entry count at measurement time was 0; anything other than zero
means the values describe files on disk rather than the named commit, which the commit stamp’s -dirty or -unverified suﬀix
records. The recorded verification summary is 7 passed; the record’s own provenance stamps are published with it in the Artifacts
and Evidence section.
7
Limitations and Next Steps
7.1
Current Limitations
• Repository inventory counts measure implementation and verification surfaces; they do not establish domain validity, predictive
accuracy, calibration, or causal eﬀicacy.
• The generated figures summarize file-backed evidence surfaces and should not be read as benchmark results. PNG, SVG,
JSON, and CSV companions are multiple representations of that evidence rather than independent confirmations.
• A verification record is only as complete as the commands requested during the generation that produced it, and that generation
is not necessarily this one: a build that requests none republishes the stored record instead of emptying it. The record published
here was measured at the default tier, which defines 7 command groups; it reports 7 passed with 0 of those groups unrun,
is measured on this build’s own tree, commit 71ce1f774 (source hash 3fa729adb849bd94), and exposes the command-level
record for audit.
• The composition contract constrains interfaces, provenance, and refusal behavior. It is not a proof of correctness: no clause
in it establishes that a free-energy value, a posterior, or a return level matches an external reference implementation or a field
observation.
• Shared H3 identifiers, coordinate arrays, and UTC timestamps do not establish compatible spatial or temporal support.
Aggregation, disaggregation, ecological inference, and sensitivity to resolution require explicit study-level treatment (Gotway
and Young 2002).
14

## Page 15

• The local categorical free-energy calculator accepts a reference vector via an argument named preferences; the local policy
score includes an entropy exploration proxy and a variance-weighted risk term. These implementation conventions are described
explicitly rather than treated as interchangeable with every theoretical or external-backend free-energy formulation.
• Reproducible seeds address a source of computational variability, not all variation across libraries, platforms, floating-point
kernels, or hardware. Selected Python 3.15 transport and profiling evidence does not qualify the entire scientific stack on that
interpreter. A profiler’s output is not an uninstrumented benchmark (Python Software Foundation, n.d.).
• Agent interfaces execute local Python code with the process’s authority. Process-local handles have no persistence across
server restarts, and failed batches do not undo effects. Native lifecycle checks are software behavior, not an application-level
recovery protocol.
• Module theme membership is a declared editorial grouping, not a measured dependency structure. The manuscript reports
no import graph, no coupling metric, and no evidence that the themes partition the framework’s actual interactions.
• Documentation-page counts are scoped to GEO-INFER-INTRA/docs/, the cross-module documentation tree.
No freshness,
ownership, or staleness check runs over those pages, so the count says how many exist, not how many are current.
• External scientific claims require resolved entries in references.bib and should be expanded with domain-specific datasets
and preregistered analyses. Bibliographic resolution alone does not show that a citation supports a claim. Model adequacy
remains conditional and empirically assessed (Oreskes et al. 1994).
7.2
Next Steps
1. For each candidate publication, resolve any unrun or failing groups at its recorded tier and run --full-validation --
publication from clean, current source. Archive research_verification.json, research_inventory.json, the figure reg-
istry, and all companion artifacts beside the rendered outputs. Existing results remain attributed to the source that produced
them rather than being relabeled for a new candidate.
2. Extend the inventory with domain datasets and benchmark results only when their producers emit machine-readable prove-
nance and uncertainty.
3. Add preregistered comparisons for the Active Inference, Bayesian, and RISK research spine without replacing real model
outputs with file-count proxies.
4. Add a documentation-freshness measurement so the documentation-page count can be qualified by currency rather than
reported as a bare total.
5. Promote the composition contract’s clauses into executable checks where they are not already covered by a module test, so
the contract is verified by the same evidence record that reports the rest of the build.
6. Evaluate representative composed studies with declared spatial support, observation error, priors, calibration data, and decision
costs. Compare methods against explicit numerical or empirical references before making a predictive, causal, or performance-
superiority claim.
7.3
Boundary Note
Changing values must enter the manuscript through the generator. The tracked source contains tokens; resolved output is disposable
and must never be edited by hand. The one tracked file the generator itself writes is manuscript/config.yaml, for the reason
recorded in the Reproducibility section.
8
Supplemental Source Surface
This supplement records the source surfaces used by the generated manuscript evidence bundle. The current source fingerprint is
3fa729adb849bd94 at commit 71ce1f774.
Table 6: Source and output surfaces associated with the evidence bundle at source hash 3fa729adb849bd94. The first four rows
are measured populations — the Python implementation and test trees, the unified test framework in GEO-INFER-TEST, and the
cross-module documentation under GEO-INFER-INTRA/docs/. The implementation and packaging rows identify tracked inputs to
review. The final output rows identify generated destinations; they are not authored evidence or a substitute for source custody.
Surface
Role
GEO-INFER-*/src/
Python implementation surface measured per module.
GEO-INFER-*/tests/
Module behavior and contract evidence surface.
GEO-INFER-TEST/
Repository validators, unified suites, and reproducibility checks.
GEO-INFER-INTRA/docs/
Cross-module conceptual and user-facing documentation.
GEO-INFER-
INTRA/docs/research_grade_inference_contracts.md
Authored source for the ACT, BAYES, and RISK interface
obligations reproduced in the Composition Contract.
GEO-INFER-ACT/src/geo_infer_act/core/types.py
Typed results — FreeEnergyBreakdown, PolicyEvaluation,
ActiveInferenceStepResult — that the contract is expressed
over.
GEO-INFER-API/src/geo_infer_api/agent_runtime.py and
agent_schema.py
Native object retention, scientific codecs, request validation,
and explicit lifecycle for shared script, JSONL, and MCP
execution.
pyproject.toml and uv.lock
Project version and environment provenance.
15

## Page 16

Surface
Role
output/data/
Generated inventory, variables, verification, and manifest
records.
output/figures
Generated figures and their caption and provenance registry.
8.1
Authored and Generated Boundary
tbl. 6 lists what is measured. This subsection records who writes what, which is the invariant the Reproducibility contract depends
on.
Table 7: Authored versus generated files. Every tracked file under manuscript/ is authored except four generator-owned fields
marked in place in manuscript/config.yaml (project version, title-page date, publication year, licence); everything under output/
is disposable, rebuilt each build.
Read the table as the write-ownership contract behind Reproducibility: every value is hand-
reviewable at a tracked path or regenerated from a measured one.
Path
Written by
Tracked
manuscript/0*.md, manuscript/9*.md,
manuscript/S*.md
Author
yes
manuscript/sections/*.md
Author
yes
manuscript/references.bib
Author
yes
manuscript/preamble.md
Author
yes
manuscript/generate_research_artifa
cts.py
Author
yes
manuscript/config.yaml
Author, except four generator-owned
fields marked in place
yes
output/data/, output/figures,
output/manuscript/
Generator
no
output/pdf/, output/web/
Renderer
no
8.2
Reproducing This Build
The command that regenerates every measured value, figure, caption, and resolved manuscript copy in this document, and that a
publication build must use, is:
uv run python manuscript/generate_research_artifacts.py \
--full-validation --publication
That invocation runs both tiers of verification command group, and --publication refuses to finish while the evidence record
is empty or holds a failed group. Clean generation also requires current tracked metadata. After committing authored source,
run --refresh-config, review and commit the config-only change, and generate from the resulting clean checkout.
--allow-
dirty is confined to explicitly marked development builds; combining it with --publication is rejected. --check validates the
published evidence and artifact hashes against the measured checkout without writing files. These checks establish source and
artifact correspondence, not scientific model adequacy.
8.3
External References
Each externally-supported claim area in this manuscript resolves to a verified BibTeX entry rather than to a repository-derived
count:
• Active inference and the free-energy formulation (Friston 2010; Parr et al. 2022), and the inferactively-pymdp backend the
categorical path depends on (Heins et al. 2022).
• Bayesian posterior estimation and convergence diagnostics (Gelman et al. 2013).
• Extreme-value return levels underlying the risk module’s Gumbel fit (Coles 2001).
• The H3 hierarchical spatial index (Uber Technologies, n.d.).
• Spatial support and the interpretation of incompatible spatial inputs (Gotway and Young 2002).
• Computational reproducibility and reusable research metadata (Sandve et al. 2013; Wilkinson et al. 2016).
• Figure communication and the distinction between profiling and benchmarking (Rougier et al. 2014; Python Software Foun-
dation, n.d.).
• Conditional assessment of numerical earth-science models (Oreskes et al. 1994).
The generator fails the build on an unresolved citation and names any entry no section cites. That check establishes bibliographic
closure, not scholarly support. Publication years, author lists, identifiers, and the relationship between a reference and its claim
require separate review against primary sources. Mutable documentation entries identify their version and access date instead of
presenting the access year as a publication year.
16

## Page 17

9
Supplemental Module Catalog
The catalog is the per-module companion to the theme map in sec. 3 and the measured inventory in tbl. 1. Where those surfaces
group the framework, this catalog enumerates it: one prose entry per module, in alphabetical order, each stating what the module
is for, what its public interface exposes, and how its test surface is shaped. The repository ships 45 modules at the commit this
manuscript was generated from.
tbl. 8 is the catalog’s index. Each row names one measured module, the declared theme it belongs to, a one-line purpose taken
from the module’s own README.md, its counted non-empty Python source lines, and its test-file count. The entries that follow the
table expand each row into prose; they are authored from the module’s public interface — package exports and explicitly named
owning submodules — its verification surfaces, and its declared theme role. Volatile source and test counts appear only in this
generated index rather than being copied into each authored entry.
These counts describe inventory, while command receipts
record collection, execution and results. Neither inventory size nor a module’s theme establishes method correctness, security, field
calibration or operational effectiveness. For current repository navigation and verification commands, use the public root README
Module Index. The source-stamped tables in this manuscript describe its measured checkout.
Table 8: The module catalog index at commit 71ce1f774: one row per measured module with its declared theme, purpose, and
measured source and test surfaces. The rows are alphabetical and self-contained, so a row can be read on its own or as the index
into the prose entries below. The purpose column quotes the module’s own README. LOC counts non-empty Python source lines
under src/, whereas the inventory figure and module inventory table count source files. Tests counts Python test files, using the
same definition as those other inventory displays.
Module
Theme
Purpose
LOC
Tests
GEO-INFER-ACT
Bayesian and active inference
Advanced Active Inference framework
implementing Free Energy Principle for
geospatial decision-making, perception, and
learning.
26196
67
GEO-INFER-AG
Agents and AI orchestration
Advanced agricultural analysis and precision
farming applications using geospatial
intelligence and active inference principles.
5347
12
GEO-INFER-AGENT
Agents and AI orchestration
Intelligent autonomous agents for geospatial
decision-making, perception, and action with
Active Inference, BDI, and reinforcement
learning architectures.
9713
28
GEO-INFER-AI
Agents and AI orchestration
Advanced machine learning and artificial
intelligence capabilities specifically designed for
geospatial analysis and decision-making.
4250
21
GEO-INFER-ANT
Agents and AI orchestration
Comprehensive swarm intelligence and complex
adaptive systems modeling using Active
Inference principles for emergent collective
behavior in geospatial contexts.
13085
11
GEO-INFER-API
Data, API and applications
Comprehensive API development and
integration services enabling interoperability
across the GEO-INFER ecosystem and external
systems.
3059
14
GEO-INFER-APP
Data, API and applications
Human-computer interaction layer providing
accessible geospatial applications, dashboards,
and UI components.
2253
9
GEO-INFER-ART
Data, API and applications
Transform geospatial data into compelling
artistic expressions through aesthetic
visualizations and generative art systems.
8806
13
GEO-INFER-BAYES
Bayesian and active inference
Comprehensive Bayesian inference framework
with probabilistic modeling, uncertainty
quantification, and computational methods for
geospatial data.
9736
28
GEO-INFER-BIO
Infrastructure and validation
Bioinformatics and biological data analysis with
geospatial context for spatial omics, landscape
genetics, phylogeography, and microbial ecology.
2165
10
GEO-INFER-CIV
Governance, risk and domain
Empowering communities with participatory
mapping, citizen science, and collaborative
geospatial decision-making tools.
1311
7
GEO-INFER-CLIMATE
Spatial and place-based
Climate modeling, weather analysis, and
climate change impact assessment for geospatial
systems.
2139
12
17

## Page 18

Module
Theme
Purpose
LOC
Tests
GEO-INFER-COG
Bayesian and active inference
Human-centered geospatial tools that model
perception, reasoning, and spatial cognition for
intuitive interfaces.
8824
16
GEO-INFER-COMMS
Agents and AI orchestration
Communications infrastructure for geospatial
systems enabling data exchange, messaging,
networking, and outreach across distributed
applications.
8915
20
GEO-INFER-DATA
Data, API and applications
Foundational data backbone providing ETL
pipelines, storage optimization, and data quality
assurance for geospatial datasets.
10826
28
GEO-INFER-ECON
Governance, risk and domain
Spatial economic modeling, market analysis,
policy evaluation, and economic impact
assessment with geospatial dimensions.
13063
18
GEO-INFER-EDU
Data, API and applications
Educational technology for geospatial systems
including curriculum design, interactive
exercises, and learning analytics.
2604
7
GEO-INFER-EMERGENCY
Spatial and place-based
Emergency management and disaster response
capabilities for geospatial systems.
2462
9
GEO-INFER-ENERGY
Spatial and place-based
Energy systems analysis, renewable energy
optimization, and grid management.
1335
9
GEO-INFER-EXAMPLES
Infrastructure and validation
Comprehensive collection of working examples
and tutorials demonstrating cross-module
integration patterns and real-world applications.
2020
11
GEO-INFER-FOREST
Spatial and place-based
Forest management, carbon sequestration,
wildfire risk, and forest ecosystem analysis.
1349
8
GEO-INFER-GIT
Infrastructure and validation
Version control and repository management
tools specifically designed for geospatial data
and code collaboration.
9479
19
GEO-INFER-HEALTH
Governance, risk and domain
Epidemiology, healthcare accessibility analysis,
disease surveillance, and spatial health risk
assessment.
3368
15
GEO-INFER-INSURANCE
Governance, risk and domain
Underwriting, policy, claims, and pricing
operations for geospatial insurance workflows
within the GEO-INFER framework.
8306
12
GEO-INFER-INTRA
Infrastructure and validation
Reproducible documentation previews and
configuration utilities for the GEO-INFER
ecosystem.
1583
10
GEO-INFER-IOT
Data, API and applications
IoT sensor networks, real-time geospatial data
streams, and sensor data fusion for
environmental monitoring.
7412
18
GEO-INFER-LOG
Infrastructure and validation
Geospatial intelligence for logistics optimization,
supply chain management, route optimization,
and transportation planning.
6406
20
GEO-INFER-MARINE
Spatial and place-based
Marine and oceanographic analysis, coastal
management, and marine ecosystem monitoring.
1414
10
GEO-INFER-MATH
Bayesian and active inference
Core mathematical and statistical engine
providing geometric operations, spatial
statistics, and numerical methods for geospatial
analysis.
17471
24
GEO-INFER-METAGOV
Governance, risk and domain
Advanced meta-governance frameworks,
organizational governance methods, and
multilevel governance coordination for
geospatial systems.
6839
16
GEO-INFER-NORMS
Governance, risk and domain
Social-technical compliance modeling with
deterministic and probabilistic analysis of
norms, regulations, and spatial governance.
9167
15
GEO-INFER-OPS
Agents and AI orchestration
System orchestration, monitoring, infrastructure
management, and deployment automation for
the GEO-INFER ecosystem.
3545
18
GEO-INFER-ORG
Governance, risk and domain
Organizational structures, governance
frameworks, and community processes for
geospatial initiatives.
1243
7
18

## Page 19

Module
Theme
Purpose
LOC
Tests
GEO-INFER-PEP
Governance, risk and domain
Comprehensive people operations management
including HR, CRM, talent acquisition,
performance tracking, and community
engagement.
5424
16
GEO-INFER-PLACE
Spatial and place-based
Comprehensive place-based analysis framework
providing deep insights into specific geographic
locations and regional systems.
30489
32
GEO-INFER-REQ
Governance, risk and domain
Requirements analysis, dependency resolution,
traceability, and validation for geospatial
projects.
1118
7
GEO-INFER-RISK
Governance, risk and domain
Advanced risk analysis and catastrophe
modeling framework for geospatial applications
including insurance, hazard assessment, and
resilience planning.
10694
24
GEO-INFER-SEC
Governance, risk and domain
Comprehensive security and privacy framework
for geospatial information systems with
encryption, access control, and compliance.
7754
20
GEO-INFER-SIM
Bayesian and active inference
Advanced simulation environments for
geospatial hypothesis testing, policy evaluation,
and scenario analysis using agent-based
modeling and system dynamics.
3611
9
GEO-INFER-SPACE
Spatial and place-based
H3 v4 spatial indexing and comprehensive
geospatial analysis framework with advanced
spatial methods and coordinate transformations.
31239
52
GEO-INFER-SPM
Bayesian and active inference
Statistical parametric mapping methodology
adapted for geospatial analysis to identify
significant patterns in spatial-temporal data.
8339
23
GEO-INFER-TEST
Infrastructure and validation
Unified testing framework for quality assurance
across all GEO-INFER modules with
automated testing, performance benchmarks,
and integration validation.
9347
60
GEO-INFER-TIME
Spatial and place-based
Temporal analysis, time series processing,
forecasting, and spatio-temporal data fusion for
dynamic geospatial applications.
5868
23
GEO-INFER-TRANSPORT
Spatial and place-based
Transportation planning and traﬀic analysis for
geospatial systems.
1935
10
GEO-INFER-WATER
Spatial and place-based
Water resources management, hydrology, and
water quality monitoring.
1669
9
Read the catalog alongside the theme map rather than instead of it: theme membership is a statement about the kind of claim
a module is responsible for, while the entries below are statements about what each module actually exposes and verifies. An entry
can be read on its own — each begins with the module’s full name — or in sequence, where the alphabetical order makes the shared
shape of the module contract visible: every module is a package with a public interface, a test tree, and a theme.
9.1
GEO-INFER-ACT — Active Inference for Geospatial Decision-Making
Purpose.
GEO-INFER-ACT is the framework’s active inference engine: an implementation of the Free Energy Principle for
geospatial decision-making, perception, and learning.
It supplies the generative-model machinery that other modules consume
when a spatial agent must infer the state of an environment and act under uncertainty. Its README positions it as the canon-
ical home of perception–action loops over space, and the module ships worked verification harnesses (verify_comprehensive.py,
verify_pipeline.py) that audit generative models, free-energy computations, policy selection, inference math, spatial agents, and
the API surface.
Public API. The package geo_infer_act exports the core FEP stack:
ActiveInferenceModel, FreeEnergyCalculator,
GenerativeModel,
BayesianBeliefUpdate,
PolicySelector,
VariationalInference,
DynamicCausalModel,
SpatialActiveInferenceAgent,
and
MarkovDecisionProcess.
Spatially
structured
results
are
first-class
exports:
H3GridInferenceResult, NestedH3GridInferenceResult, H3BeliefUpdateResult, SpatialInferenceTrace, PolicyEvaluation,
and
FreeEnergyBreakdown.
A
civic-intelligence
integration
exposes
CrescentCityIntel,
parse_crescent_city_intel,
hazard_policy_prior, HazardDomain, and CivicIntelBounds, mapping external hazard reports onto categorical priors.
The module audit scripts check generative models, free-energy computations, policy selection, spatial agents, and API behavior.
The shared repository runner records executed cases and artifacts separately from the inventory census.
Theme role. Inference and learning: ACT is the mathematical heart from which agent modules (e.g., the AGENT and ANT
bands) derive their decision-making cores.
19

## Page 20

9.2
GEO-INFER-AG — Precision Agriculture with Geospatial Intelligence
Purpose. GEO-INFER-AG applies geospatial intelligence and active inference principles to agriculture: field analysis, precision
farming, and sustainability assessment. Its README describes advanced agricultural analysis driven by the framework’s spatial
data backbone and inference modules. The module README records package metadata (package geo_infer_ag) and routes testing
through the unified runner (uv run python GEO-INFER-TEST/run_unified_tests.py --module AG).
Public
API. The geo_infer_ag package organizes its exports into three documented groups.
Core components:
AgriculturalAnalysis (the main analysis entry point), FieldBoundaryManager (field geometry management), SeasonalAnalysis,
and SustainabilityAssessment. Models: CropYieldModel, SoilHealthModel, WaterUsageModel, and CarbonSequestrationModel.
AgriculturalAPI is an outbound HTTP client using a configured service URL; FieldsResource, CropsResource, and YieldResource
are in-process resource classes. The package does not serve those classes as HTTP endpoints or establish availability of a remote
service. The subpackage layout (core/, models/, api/) mirrors this triad.
The tests exercise agricultural analysis and its public data models.
The shared repository runner selects this module with
--module AG.
Theme role. Domain sciences: AG specializes the framework’s geospatial and inference components for agricultural analysis
and resource handling.
9.3
GEO-INFER-AGENT — Autonomous Agents with Active Inference, BDI, and RL
Purpose. GEO-INFER-AGENT provides intelligent autonomous agents for geospatial decision-making, perception, and action. Its
README describes agent architectures — Active Inference, BDI (belief–desire–intention), and reinforcement learning, alongside
rule-based and hybrid models — making this module the behavioral layer that sits on top of the framework’s inference primitives.
A tools/ directory supplements the standard src//tests/ layout.
Public
API.
The
geo_infer_agent
package’s
__all__
groups
agent
families
with
matching
state
objects:
BDIAgent/BDIState, ActiveInferenceAgent/ActiveInferenceState (with an associated GenerativeModel), RLAgent/RLState,
RuleBasedAgent/RuleBasedState, and HybridAgent/HybridState.
BDI cognition is represented by Belief, Desire, and Plan.
All agents share the BaseAgent/AgentState contract and register through AgentRegistry. Inter-agent coordination is provided
by MessagingService/Message and observability by TelemetryService, both from the api subpackage; LLMProxyPolicy and its
validation helpers enforce the declared language-model request limits.
The tests exercise agent families, asynchronous lifecycle behavior, messaging, and telemetry. The shared repository runner selects
this module with --module AGENT.
Theme role. Agents: this is the framework’s primary agent runtime. It consumes active inference machinery from the ACT
band and exposes agent endpoints upward through the APP interface band.
9.4
GEO-INFER-AI — Machine Learning for Geospatial Analysis
Purpose. GEO-INFER-AI supplies advanced machine learning and AI capabilities designed specifically for geospatial analysis and
decision-making. Its README frames the module as the ML workhorse of the framework, complementing the probabilistic modules
with discriminative models, feature engineering, evaluation, and experiment tracking.
Public API. The geo_infer_ai package exports a training and evaluation stack:
ModelTrainer with TrainingConfig,
ModelExplainer for explainability, and GeospatialModelEvaluator.
Concrete models include ImageClassifier and the pre-
dictive family SpatialPredictor and SpatialPrediction.
Geospatial specialization appears in GeospatialFeatureEngineer
(preprocessing), the interpolation pair IDWInterpolator and OrdinaryKriging, and multi-scale structure via H3SpatialGraph,
LevelSpatialGraph, and MultiScaleHierarchicalAnalyzer with analyze_multi_scale_patterns. MLflowPipeline provides ex-
periment tracking, and EnvironmentalActiveInferenceEngine/EnvironmentalState bridge to the framework’s active inference
theme.
The tests exercise training, prediction, preprocessing, value-based evaluation, and multi-scale analysis. The shared repository
runner selects this module with --module AI.
Theme role. Inference and learning: AI is the data-driven learning counterpart to the probabilistic ACT and BAYES modules,
feeding learned predictions into the domain sciences and agent bands.
9.5
GEO-INFER-ANT — Swarm Intelligence and Complex Adaptive Systems
Purpose. GEO-INFER-ANT models swarm intelligence and complex adaptive systems using Active Inference principles for emer-
gent collective behavior in geospatial contexts. Its README casts the module as the home of population-level coordination — ants,
bees, and particles as metaphors for distributed spatial decision-making — with an IMPLEMENTATION_STATUS.md tracking component
maturity and a module-level run_tests.py driver.
Public
API.
The
geo_infer_ant
package
exports
a
four-layer
surface.
Core:
SwarmAgent,
AgentPopulation,
PheromoneSystem, and DigitalStigmergy — the stigmergic communication substrate.
Algorithms:
AntColonyOptimization,
ParticleSwarmOptimization,
and
ArtificialBeeColony.
Applications:
EnvironmentalMonitoringSwarm,
DisasterResponseSwarm,
and UrbanTrafficSwarm,
instantiating the algorithms on concrete geospatial missions.
Anal-
ysis:
SwarmPatternAnalyzer and SwarmPerformanceMetrics for evaluating emergent behavior, with configuration utilities
(load_config, validate_config, config_to_dict) and an IntegrationManager in utils/.
The tests exercise collective-agent behavior and its ACT integration. The shared repository runner includes ANT in its declared
category selections and retains execution receipts.
20

## Page 21

Theme role. Agents: ANT is the collective/many-agent counterpart to GEO-INFER-AGENT’s individual-agent runtimes,
demonstrating emergent coordination as an active inference phenomenon at population scale.
9.6
GEO-INFER-API — API Services and Ecosystem Interoperability
Purpose. GEO-INFER-API provides service models and local agent interfaces for invoking the framework’s public Python capa-
bilities. HTTP endpoints, Python scripts, a persistent JSONL CLI, and a stdio Model Context Protocol server are distinct access
surfaces; using a local agent session does not require deploying an HTTP service.
Public API. The geo_infer_api package exports application configuration (Settings, get_settings, main_app) alongside
a complete GeoJSON type system: Feature, FeatureCollection, Geometry, Point, MultiPoint, LineString, MultiLineString,
MultiPolygon, Polygon, PolygonFeature, PolygonFeatureCollection, and GeoJSONType — the vocabulary with which spatial
data crosses service boundaries. The subpackage layout (core/, endpoints/, models/, utils/) separates server configuration, route
definitions, wire models, and helpers.
AgentSession is lazily exported at package level. It provides one validated operation schema for discovery, inspection, calls, result
selection, batching, and native context management. The agent_cli and agent_mcp entrypoints delegate to that session. Scientific
argument codecs retain declared array, tabular, geometric, temporal, and container structure; process-local handles preserve native
results for subsequent calls.
Results whose reserved operator keys cannot be represented unambiguously remain handles, and
$literal lets a caller supply exact JSON data deliberately.
Requests reject unknown fields and conflicting selectors before dispatch, including through the oﬀicial MCP SDK. A catalog entry
does not import or qualify every optional backend. Calls retain the authority and possible effects of local Python execution; batches
stop at an error without rolling back earlier effects. Reference release and API-specific resource cleanup are separate operations,
and handles do not survive a process restart.
The tests exercise endpoint and data-model behavior, schema rejection before effects, native codecs and identity, context sup-
pression, session cleanup, persistent JSONL operation, and actual SDK client/server transport. These are local interface checks
rather than evidence that every scientific workflow is valid. The shared repository runner selects this module with --module API.
Theme role. API belongs to Data, API and applications. It translates public capabilities into inspectable service and agent
contracts, while each owning module remains responsible for its scientific algorithm and lifecycle.
9.7
GEO-INFER-APP — Human-Computer Interaction and Geospatial Applications
Purpose. GEO-INFER-APP is the human-computer interaction layer, providing accessible geospatial applications, dashboards,
and UI components. Its README places the user-facing surface of the framework here: dashboards that visualize spatial analyses
and interfaces through which humans direct and observe the agent stack.
Public API. The geo_infer_app package exports an agent-centric UI contract: AgentInterface, AgentState, and AgentType
(from models/agent_interface), with AgentFactory constructing configured agents, AgentVisualization rendering them, and
AgentConfiguration managing settings. AgentAPIClient and AgentManager from api/agent_api maintain an in-process agent
registry; they do not supply an HTTP transport. A components/ subpackage holds reusable UI building blocks.
Map features and all dashboard widgets return independent strict-JSON snapshots. Non-JSON native values use their string
form, while nonfinite floating values fail before a payload is returned. This preserves a browser-facing serialization contract without
silently choosing how a study represents missing observations.
The tests exercise interface construction, factories, and API clients. The shared repository runner selects this module with
--module APP.
Theme role. Infrastructure: APP is the presentation tier of the stack, standing opposite the API service tier and giving the
agent and domain-science bands a human-observable window.
9.8
GEO-INFER-ART — Geospatial Data as Artistic Expression
Purpose. GEO-INFER-ART transforms geospatial data into compelling artistic expressions through aesthetic visualizations and
generative art systems. Its README defines the module as the creative boundary of the framework: the same spatial datasets
analyzed elsewhere can be rendered as cartographic art, stylistic maps, and generative compositions.
Public API. The geo_infer_art package exports a coherent artistic toolchain: GeoArt with MapStyle as the core visualization
pair; StyleTransfer and ColorPalette from the aesthetics layer; the generative pair GenerativeMap and ProceduralArt; the
place-based PlaceArt and CulturalMap for culturally grounded cartography; plus CustomAlgorithmFramework for user-defined art
algorithms and PerformanceOptimizer for rendering throughput. The subpackage layout (core/, utils/) under geo_infer_art
mirrors this split; geopandas>=0.13.0 is the declared geospatial dependency.
Raster display resampling changes spatial axes while retaining band order, NoData masks and the aﬀine footprint, including
rotated grids. Real and imaginary components use identical pixel coordinates; masked contributors have no interpolation weight.
This bilinear display operation does not conserve cell totals or claim area averages.
Vector simplification preserves the active
geometry column and uses a finite nonnegative tolerance in source CRS units. Caller-owned Matplotlib axes remain caller-owned
during composition and export.
The tests exercise visualization, aesthetics, generation, and registry-based persistence. Hostile persistence payloads must fail
without executing source or partly changing the registry.
Theme role. Domain sciences and human-facing applications: ART demonstrates the framework’s reach beyond analytics into
communication and culture, consuming standard geospatial inputs from the DATA band and expressing them for non-technical
audiences.
21

## Page 22

9.9
GEO-INFER-BAYES — Bayesian Inference and Uncertainty Quantification
Purpose. GEO-INFER-BAYES is the framework’s probabilistic core: a comprehensive Bayesian inference framework with proba-
bilistic modeling, uncertainty quantification, and computational methods for geospatial data. Its README frames the module as
the source of principled uncertainty estimates for downstream geospatial decisions, and its examples and diagnostic figures illustrate
sampling and posterior workflows; retained command receipts establish which workflows actually executed.
Public API. The geo_infer_bayes package exports Gaussian-process machinery (GaussianProcess, SpatialCovariance,
and the spatial variants SpatialGP/SparseSpatialGP), inference engines (BayesianInference, VariationalInference, and
MCMC re-exported as MCMCSampler), and posterior tooling via PosteriorAnalysis.
The civic-intelligence integration exports
HazardCategoricalPrior, build_hazard_categorical_prior, build_hazard_prior_table, and load_crescent_city_intel, con-
verting structured hazard observations into categorical priors.
The tests exercise Gaussian processes, MCMC, variational inference, and prior construction. Analytical fixtures and sampler
diagnostics are distinct evidence surfaces; a small passing fixture does not establish field calibration.
Theme role. Inference and learning: BAYES is the uncertainty engine of the stack, feeding posterior beliefs and priors to the
active inference core (ACT) and the domain sciences.
9.10
GEO-INFER-BIO — Bioinformatics with Geospatial Context
Purpose.
GEO-INFER-BIO brings bioinformatics and biological data analysis into geospatial context, covering spatial omics,
landscape genetics, phylogeography, and microbial ecology.
Its README positions the module as the biology vertical of the
framework, and it supplies container infrastructure (Dockerfile, docker-compose.yml) for reproducible biological workloads.
Public API. The geo_infer_bio package exports SequenceAnalyzer (core sequence analysis), validation and visualization util-
ities via DataValidator and BioVisualizer, and three environmental dataset families pairing a processor with a dataset type:
ClimateDataProcessor/ClimateDataset,
MicrobiomeDataLoader/MicrobiomeDataset,
and SoilDataIntegrator/SoilDataset.
These connect biological sequences and communities to the climatic and soil context in which they occur — the module’s dis-
tinctive geospatial angle.
The tests exercise sequence analysis, environmental dataset loading, and validation utilities. The shared repository runner selects
this module with --module BIO.
Theme role. Domain sciences: BIO is the life-science band, showing how the framework’s data backbone and spatial primitives
extend into ecological and molecular domains that require both biological pipelines and geographic context.
9.11
GEO-INFER-CIV — Participatory Mapping and Civic Engagement
Purpose.
GEO-INFER-CIV empowers communities with participatory mapping, citizen science, and collaborative geospatial
decision-making tools.
Its README defines the module as the civic-technology vertical: the machinery through which public
participation data — meetings, comments, turnout, representation — becomes analyzable geospatial evidence.
Public
API. The geo_infer_civ package exports analytical components from its core subpackage.
Participation:
ParticipationAnalyzer with ParticipationMethod, ParticipantRecord, EngagementScore, and RepresentationReport. Engage-
ment: AttendanceTracker, PublicCommentAnalyzer, VoterTurnoutModel, and meeting records via MeetingRecord, MeetingType,
PublicComment, and CommentCategory. Policy analysis: CostBenefitAnalyzer, StakeholderImpactAnalyzer, and EquityAnalyzer
with supporting types CostBenefitItem, StakeholderImpact, ImpactLevel, and PolicyDomain. The package is deliberately lean
— core/ is its only code subpackage, matching the README’s analysis-first scope.
The tests exercise participation, engagement, and policy analysis. The shared repository runner selects this module with --
module CIV.
Theme role. Domain sciences: CIV is the social/civic band, extending the framework’s inference stack to human institutions
and demonstrating citizen-science data as a first-class geospatial source.
9.12
GEO-INFER-CLIMATE — Climate Modeling and Impact Assessment
Purpose. GEO-INFER-CLIMATE provides climate modeling, weather analysis, and climate change impact assessment for geospa-
tial systems. Its README establishes the module as the atmospheric-science vertical, covering the full chain from raw climate data
through indices, downscaling, projections, and extreme-event analysis to impact assessment.
Public
API.
The
geo_infer_climate
package
exports
climate
processing
and
analysis
components
from
core:
ClimateDataProcessor
(ingest
and
normalize
climate
datasets),
ClimateIndicesCalculator
(standard
climate
indices),
DownscalingMethods and ClimateProjections (scenario processing), ExtremeEventAnalyzer, ClimateImpactAssessor, and the
analysis trio ClimateClassifier, TemperatureTrendAnalyzer, and PrecipitationAnalyzer. Each export is a distinct stage of the
climate workflow, so the module reads as a documented processing chain rather than a loose toolkit.
The tests exercise the climate component families using numerical reference fixtures.
The large timing case belongs to the
performance lane; unit execution does not substitute for that measurement.
Theme role. Domain sciences: CLIMATE is the earth-system band. Its projections and extremes feed hazard-aware consumers
across the framework — including the hazard-prior machinery in the inference band — and its datasets flow through the DATA
backbone.
22

## Page 23

9.13
GEO-INFER-COG — Spatial Cognition and Human-Centered Tools
Purpose. GEO-INFER-COG provides human-centered geospatial tools that model perception, reasoning, and spatial cognition
for intuitive interfaces. Its README defines the module as the cognitive-science vertical: computationally modeling how humans
perceive and reason about space so that framework interfaces match human spatial thinking.
Public
API.
The
geo_infer_cog
package
exports
a
full
cognitive
stack.
Core:
CognitiveProcessingEngine,
SpatialPerceptionModel, SpatialReasoningEngine, and SpatialMemoryModel. Supporting: SpatialLanguageProcessor (its own
spatial_language/ subpackage), HumanCenteredVisualizer (visualization/), and SpatialDecisionSupport (decision/). Models:
CognitiveMap, SpatialKnowledgeGraph, UserCognitiveProfile, and ProfileManager. Utilities include validate_spatial_data,
validate_cognitive_model, load_cognitive_profile, and save_cognitive_model — across the package’s subdirectories (core/,
models/, spatial_language/, visualization/, decision/, utils/, api/).
The tests exercise perception, reasoning, memory, and language behavior. The shared repository runner selects this module with
--module COG.
Theme role. Domain sciences (cognitive science) with an interface vocation: COG connects the inference band’s belief machin-
ery to human factors, informing the APP layer’s design and the agent band’s human-like spatial reasoning.
9.14
GEO-INFER-COMMS — Communications Infrastructure for Geospatial Systems
Purpose. GEO-INFER-COMMS provides communications infrastructure for geospatial systems, enabling data exchange, messag-
ing, networking, and outreach across distributed applications. Its README positions the module as the coordination fabric: how
distributed framework components, human teams, and external stakeholders exchange messages, notifications, alerts, and events.
Public
API.
The
geo_infer_comms
package
exports
a
system
facade
—
GeospatialCommunicationSystem,
get_communication_system,
configure_system
—
over
four
core
groups
from
core/:
messaging
(MessageBroker,
MessageRouter,
MessageFormatter),
notifications (NotificationManager,
NotificationMetrics,
AlertRule,
AlertSystem,
EmergencyAlertSystem), channels (ChannelManager, ChannelPermissionManager), and events (EventManager, EventScheduler,
EventFilter, EventMetrics).
Supporting types live in models/message, models/spatial, and utils/validation, and an
integrations/ subpackage wires external services.
The tests exercise messaging, notifications, channels, and events. The shared repository runner selects this module with --module
COMMS.
Theme role. Infrastructure: COMMS is the nervous system of the deployment — adjacent to the API service spine but focused
on asynchronous, human-and-agent-facing exchange rather than synchronous data interfaces.
9.15
GEO-INFER-DATA — ETL, Storage, and Data Quality Backbone
Purpose. GEO-INFER-DATA is the foundational data backbone: ETL pipelines, storage optimization, and data quality assurance
for geospatial datasets.
It supplies ingestion, transformation, storage, and validation contracts for workflows that select these
components. Other modules may accept native arrays or external data directly; DATA is not a universal dependency. A config/
directory and connectors subpackage support the multi-source character of the module.
Public API. The geo_infer_data package exports core classes: MultiSourceDataIngestion (connector-driven ingestion),
IntelligentETLPipeline (transformation orchestration), AdaptiveDataStorage (storage optimization), and DataQualityManager
(quality assurance). Data contracts are exported from models/schemas as Dataset, DatasetMetadata, and DataQualityReport.
Three utility functions — initialize_data_system, validate_data_integrity, and optimize_storage_performance — expose
the module’s lifecycle operations as callable entry points; api/ subpackages surface the same capabilities as services.
The tests exercise ingestion, pipelines, storage, quality, and operation-specific dependency boundaries. Native DuckDB and
columnar storage acceptance requires the corresponding installed-operation receipt.
Theme role. Infrastructure with geospatial-core reach: DATA provides reusable dataset and storage contracts for workflows
that use its components. Theme membership does not establish a dependency edge from every other module.
9.16
GEO-INFER-ECON — Spatial Economic Modeling and Bioregional Market Design
GEO-INFER-ECON provides spatial economic modeling, market analysis, policy evaluation, and economic impact assessment
with explicit geospatial dimensions (module README). It is the economic member of the Governance, Risk & Domain theme,
complementing INSURANCE and HEALTH by quantifying monetary flows and policy interventions over place.
The
package
geo_infer_econ
organizes
its
public
surface
into
four
groups,
all
re-exported
from
src/geo_infer_econ/__init__.py.
The
core
engines
—
EconomicModelingEngine,
SpatialEconometricsEngine,
and
PolicyAnalysisEngine
—
anchor
general
analysis.
A
microeconomics
group
supplies
ConsumerChoiceModels,
ProducerTheoryModels,
MarketStructureAnalysis,
GameTheoryModels,
and
BehavioralEconomicsEngine.
A
macroeco-
nomics
group
covers
AggregateGrowthModels,
BusinessCycleModels,
MonetaryPolicyModels,
FiscalPolicyModels,
and
TradeModels.
The bioregional group — EcologicalEconomicsEngine, BioregionalMarketDesign, NaturalCapitalAccounting,
EcosystemServicesValuation, and CircularEconomyModels — is the module’s distinguishing contribution, tying economic
valuation to ecosystem structure. Supporting utilities (EconomicAnalysisAPI, DataLoader, ResultsVisualizer, ModelValidator,
EconomicIndicators)
expose
API
access,
validation,
and
visualization.
Configuration
examples,
microeconomics
and
bioregional guides under docs/, and runnable scripts under examples/ (including comprehensive_economic_analysis.py and
integration_example.py) document intended usage.
The unit and integration tests exercise the economic engines and their inputs. The tests and retained execution receipts provide
scoped behavioral evidence rather than a claim of predictive skill.
23

## Page 24

9.17
GEO-INFER-EDU — Educational Technology for Geospatial Systems
GEO-INFER-EDU delivers educational technology for geospatial systems: curriculum design, interactive exercises, and learning an-
alytics (module README). Within the theme table it belongs to Data, API & Applications, serving as the framework’s pedagogical
surface — the layer through which new users learn the other modules rather than a computational domain module.
The
geo_infer_edu
package
exports
public
classes
from
src/geo_infer_edu/__init__.py:
CurriculumDesigner
for
structuring learning paths, ExerciseGenerator for producing interactive exercises, ProgressTracker for learning analytics,
PersonalizedLearning for adaptive learner experiences, and ProfessionalDevelopment for practitioner training tracks. Depen-
dency declarations live in the package’s pyproject.toml; the repository root supplies the shared environment and lock.
The tests exercise curriculum, exercise generation, personalization, progress tracking, and professional development. Examples
and documentation expose these same interfaces for teaching; classroom effectiveness requires separate evidence.
9.18
GEO-INFER-EMERGENCY — Emergency Management and Disaster Response
GEO-INFER-EMERGENCY provides emergency management and disaster response capabilities for geospatial systems (module
README). It sits in the Spatial & Place-based theme, applying the framework’s spatial machinery to time-critical scenarios —
evacuation, resource deployment, and search-and-rescue — where geographic accuracy directly affects outcomes.
The module exposes five coordinated public classes from src/geo_infer_emergency/__init__.py: EmergencyCoordinator as
the central orchestrator, ResourceDeployer for positioning response assets, EvacuationPlanner for routing populations away from
hazard zones, SituationalAwareness for maintaining a live operational picture, and SearchAndRescue for locating and recovering
affected people.
The narrow API is deliberate: emergency workflows value a small, well-tested command surface over broad
configurability, and the module’s pyproject.toml dependencies are correspondingly focused.
The tests exercise coordination, evacuation, resources, situational awareness, search and rescue, and geographic constraints.
test_acceptance_emergency.py supplies constructed response scenarios. These local scenarios do not establish operational safety
or emergency response eﬀicacy.
9.19
GEO-INFER-ENERGY — Energy Systems Analysis and Grid Optimization
GEO-INFER-ENERGY covers energy systems analysis, renewable energy optimization, and grid management (module README).
It belongs to the Spatial & Place-based theme, since every quantity it models — solar irradiance, wind regimes, grid topology,
demand load — is anchored to geography.
The geo_infer_energy package exports public symbols from src/geo_infer_energy/__init__.py.
Resource assessment
comes first: RenewableResourceAssessor evaluates sites, supported by the enumerations RenewableType and SuitabilityClass
and the dataclass RenewableSite.
Grid-side analysis is carried by EnergyGridOptimizer, EnergyDemandForecaster, and
EnergyInfrastructurePlanner. Sustainability accounting is provided by CarbonFootprintAnalyzer, and technology-specific anal-
ysis by SolarAnalyzer and WindAnalyzer. The trio of assessor, optimizer, and forecaster forms the module’s analytical spine: site
suitability feeds infrastructure planning, which feeds grid optimization under forecast demand.
The unit and integration tests exercise resource assessors, analyzers, and demand forecasting. Examples illustrate assessment-
to-optimization workflows; deployment effectiveness and forecast calibration require separate evidence.
9.20
GEO-INFER-EXAMPLES — Cross-Module Integration Demonstrations
GEO-INFER-EXAMPLES is the comprehensive collection of working examples and tutorials demonstrating cross-module integration
patterns and real-world applications (module README). It belongs to the Infrastructure & Validation theme: like TEST and
INTRA, it is not a domain module but a verification and demonstration surface for the rest of the fleet.
The geo_infer_examples package provides a shared orchestration surface.
From src/geo_infer_examples/__init__.py it
exports ModuleOrchestrator, WorkflowDefinition, ExecutionStrategy, and ModuleStatus, plus core and models submodules
and __version__. These names reveal the module’s real function: it does not merely show snippets, it provides an orchestration
vocabulary — workflows that sequence multiple GEO-INFER modules with explicit execution strategies and status tracking — and
then exercises that vocabulary on real cross-module scenarios. Example scripts exercise this vocabulary; inspect their retained
execution receipts before using generated outputs as integration evidence.
The unit and integration tests exercise orchestrator behavior and composed workflows.
Each executed integration scenario
establishes its recorded boundary behavior rather than universal composability across all module combinations.
9.21
GEO-INFER-FOREST — Forest Management and Wildfire Risk
GEO-INFER-FOREST provides forest management, carbon sequestration, wildfire risk, and forest ecosystem analysis (module
README). It is a Spatial & Place-based theme module, grounding the framework’s ecological claims in one of the most geographi-
cally explicit domains: standing biomass, canopy structure, and fire danger are all functions of place and time.
The geo_infer_forest package exports public symbols from src/geo_infer_forest/__init__.py, spanning four concerns.
Inventory and health: ForestInventory and ForestHealthMonitor track stock and condition, with CanopyAnalyzer for struc-
tural analysis and DeforestationDetector for change detection. Carbon: CarbonSequestrationModeler quantifies uptake and
storage.
Wildfire:
WildfireRiskAnalyzer and FireRiskAssessor assess hazard, supported by the data types FireIncident,
FireWeatherObservation, and the enumerations FuelType and FireDangerRating.
This split mirrors how forestry science it-
self partitions the problem — state assessment, carbon accounting, and disturbance risk are separate modeling lines over shared
geographic data.
24

## Page 25

The unit and integration tests exercise inventory, health, carbon, and wildfire analysis. Enumerations such as FuelType and
FireDangerRating make domain vocabulary explicit; accuracy against field observations requires separate evidence.
9.22
GEO-INFER-GIT — Geospatial Repository Cloning and Management
GEO-INFER-GIT provides version control and repository management tools specifically designed for geospatial data and code
collaboration (module README). In practice it is the framework’s repository-integration utility: cloning GitHub repositories by
user and configuration, analyzing their structure, and coordinating distributed work. It belongs to the Infrastructure & Validation
theme alongside INTRA, TEST, LOG, and EXAMPLES.
The
geo_infer_git
package
is
organized
into
core,
api,
config,
and
utils
subpackages
with
a
cli.py
and
main.py entry points.
The root package exposes runtime metadata;
import operations from their owning submodules.
core.repo_cloner supplies RepoCloner with CloneProgress, core.repo_manager supplies RepoManager, and core.repo_analyzer
supplies RepositoryAnalyzer. core.github_api supplies GitHubAPI, GitHubRepository and RateLimit; advanced_git.py and
multi_platform_api.py implement extended operations and non-GitHub hosts.
The API layer wraps this in a REST service:
rest_api.py defines Pydantic request/response models (RepositoryRequest, CloneRequest, SyncRequest, BranchRequest and
their responses) behind an ErrorHandlerMiddleware, so cloning and syncing are callable over HTTP as well as CLI.
The unit and integration tests exercise repository operations, rate limits, and service boundaries. Local fixtures and constructed
remote responses do not establish access to a live hosted repository.
9.23
GEO-INFER-HEALTH — Spatial Epidemiology and Healthcare Accessibility
GEO-INFER-HEALTH covers epidemiology, healthcare accessibility analysis, disease surveillance, and spatial health risk assessment
(module README). It is a member of the Governance, Risk & Domain theme, applying the framework’s spatial-inference machinery
to public health questions where location is a first-class epidemiological variable.
The geo_infer_health package exports a coherent three-part surface from src/geo_infer_health/__init__.py. Three core
analyzers — DiseaseHotspotAnalyzer for clustering outbreak signal, HealthcareAccessibilityAnalyzer for measuring service
reach, and EnvironmentalHealthAnalyzer for exposure assessment — carry the domain logic. They operate on typed data models:
Location, HealthFacility, DiseaseReport, PopulationData, and EnvironmentalData, giving health records an explicit geographic
schema. Utilities haversine_distance and create_bounding_box provide the geometric primitives, and api_router exposes the
analyzers over HTTP, matching the framework-wide pattern of CLI-plus-API surfaces.
The unit and integration tests exercise analyzers and their data-model invariants.
Examples demonstrate surveillance and
accessibility workflows; clinical or public-health effectiveness requires independent validation.
Within the manuscript, HEALTH illustrates the framework’s public-health posture: hotspot detection is a spatial statistics
problem, accessibility a network-and-distance problem, and environmental exposure a data-fusion problem — three established
geospatial idioms, each realized as a tested, importable class rather than a notebook.
9.24
GEO-INFER-INSURANCE — Geospatial Underwriting and Claims Operations
GEO-INFER-INSURANCE provides underwriting, policy, claims, and pricing operations for geospatial insurance workflows within
the GEO-INFER framework (module README). It belongs to the Governance, Risk & Domain theme, where risk transfer is
modeled as a geospatial workflow: hazard exposure at a location drives underwriting decisions, pricing, and claim handling.
The
geo_infer_insurance
package
exports
insurance
workflow
components.
Engines:
UnderwritingEngine,
RiskAssessmentEngine,
UnderwritingRulesEngine,
UnderwritingDecisionEngine,
PricingEngine,
PolicyManager,
ClaimsProcessor,
and PortfolioManager cover the full policy lifecycle from risk evaluation through portfolio oversight.
Domain types:
Policy, Claim, UnderwritingCase, and Decision give workflows a typed vocabulary.
Convenience functions
—
create_underwriting_engine,
create_underwriting_system,
underwrite_policy,
underwrite_insurance_policy,
process_claim, process_insurance_claim, assess_risk, calculate_premium — provide one-call entry points for the common
operations, with create_underwriting_system(config) building a defaults-or-configured stack directly in __init__.py.
The unit and integration tests exercise assessment, underwriting, pricing, and claims as typed workflow stages.
Operation
artifacts are inspectable outputs; regulatory compliance and actuarial calibration require separate evidence.
9.25
GEO-INFER-INTRA — Reproducible Documentation Previews
GEO-INFER-INTRA provides reproducible documentation previews and configuration utilities for the GEO-INFER ecosystem
(module README). It sits in the Infrastructure & Validation theme: INTRA is how the framework’s documentation keeps pace
with its modules — generating per-module preview artifacts deterministically rather than by hand.
The
geo_infer_intra
package
exports
a
compact,
purposeful
surface
from
src/geo_infer_intra/__init__.py:
MODULE_PROFILES, the configuration table describing every module in the fleet; SpatialPreviewArtifacts, the artifact container;
the two generation entry points generate_module_preview_suite and generate_all_module_previews; and three renderers —
render_leaflet_html for interactive maps, render_png_card for raster preview cards, and render_svg_card for vector ones.
The design is a profile-driven pipeline: profiles declare what each module needs previewed, the generators walk the fleet, and the
renderers emit format-specific artifacts. The assessment_results/ directory records generated outcomes alongside the code that
produced them.
The tests exercise documentation previews, configuration, and cross-module system behavior. Preview manifests bind geometry
provenance and artifact hashes, while local HTTP and storage integration scenarios exercise actual interfaces. Illustrative preview
values are not field observations.
25

## Page 26

9.26
GEO-INFER-IOT — Sensor Networks and Real-Time Geospatial Streams
GEO-INFER-IOT covers IoT sensor networks, real-time geospatial data streams, and sensor data fusion for environmental moni-
toring (module README). It belongs to the Data, API & Applications theme and is the framework’s live-data boundary: where
batch spatial analysis meets continuously arriving measurements from deployed sensors.
The
geo_infer_iot
package
exports
a
layered
surface
from
src/geo_infer_iot/__init__.py.
Core
functionality:
IoTDataIngestion, SensorRegistry, RadiationMonitoringSystem, and GlobalMonitoringSystem. High-level convenience classes:
IoTSystem, BayesianSpatialInference, MultiModalFusion, AdaptiveSampling, and PredictiveMaintenance — notably bridg-
ing into the Bayesian & Active Inference theme, since sensor streams feed spatial inference directly. Module components com-
plete the layer:
SpatialDataFusion, QualityController, SensorAPI, StreamingAPI, and BayesianInferenceAPI for services;
Sensor, SensorNetwork, Measurement, MeasurementBatch, NetworkTopology, and SensorCalibration as typed domain models;
SpatialInterpolation and IoTVisualization for analysis and display. A deployment/ directory addresses operational rollout.
The unit and integration tests exercise sensor ingestion, registry mutation, quality control, timestamps, and exact coordinate
bounds. Typed measurements can feed spatial fusion and Bayesian inference; local acceptance does not establish hardware delivery
or a live sensor deployment.
9.27
GEO-INFER-LOG — Logistics and Supply-Chain Intelligence
GEO-INFER-LOG provides geospatial intelligence for logistics optimization, supply chain management, route optimization, and
transportation planning (module README). It is an Infrastructure & Validation theme member by the repository’s own theme table,
though its character is operational: LOG is where the framework’s spatial machinery meets moving vehicles and time-windowed
deliveries.
The
geo_infer_log
package
exports
two
distinct
APIs
from
src/geo_infer_log/__init__.py.
The
observabil-
ity
API
—
EnhancedLogger,
PerformanceMetrics,
LogAnalyzer,
SpatialLogContext,
get_logger
—
is
geospatially
aware
logging,
instrumenting
operations
with
location
context.
The
logistics
API
is
lazy-loaded
from
core/
sub-
packages
(via
a
module-level
__getattr__,
keeping
import
time
low)
and
covers
the
operational
stack:
routing
(RouteOptimizer,
LastMileRouter,
MultiModalPlanner,
VehicleRouter,
TravelTimeEstimator,
MultiObjectiveOptimizer,
with Vehicle, VehicleType, RoutingParameters as types), scheduling and tracking (DeliveryScheduler, RealTimeTracker,
FleetManager), network and market analysis (TransportationNetworkAnalyzer, ServiceAreaAnalyzer), and sustainability plus
simulation (EmissionsCalculator, TrafficSimulator, SupplyChainModel).
The unit and integration tests exercise logging and logistics operations. The logging and lazy logistics interfaces share a package,
with their ownership and failure behavior checked separately.
9.28
GEO-INFER-MARINE — Marine and Coastal Analysis
GEO-INFER-MARINE provides marine and oceanographic analysis, coastal management, and marine ecosystem monitoring as a
Python package (geo_infer_marine, under src/geo_infer_marine/ with core/ and utils/ subpackages). It packages the ocean
domain as code: observational processing, coastal geometry, ecosystem state, and spatial planning each get dedicated engines rather
than ad hoc notebooks.
The public interface,
verified from __init__.py,
centers on exported classes:
OceanographicDataProcessor for ob-
servational data ingestion and cleanup, CoastalAnalyzer for shoreline and coastal-zone analysis, MarineEcosystemModeler
with
MarineHabitatType
and
SpeciesData
for
ecosystem
representation,
SeaLevelAnalyzer
for
sea-level
trend
work,
MarineSpatialPlanner for ocean-space allocation, OceanCurrentModeler for circulation modeling, MarineWaterQuality for con-
tamination assessment, and CoralReefAssessor for reef condition scoring.
The tests exercise the exported engines against constructed marine fixtures.
They provide numerical and interface checks,
without establishing oceanographic calibration or coastal management outcomes.
Within the repository’s theme taxonomy (root README.md, Module Themes), MARINE belongs to Spatial & Place-based, along-
side SPACE, PLACE, TIME, WATER, and TRANSPORT. It extends the spatial theme to the ocean domain: the same discipline
of indexed, tested, deterministic geospatial analysis applied to coastlines, currents, and marine habitats.
9.29
GEO-INFER-MATH — Mathematical and Statistical Engine
GEO-INFER-MATH provides geometric operations, spatial statistics, interpolation, optimization, and numerical helpers. Its pack-
age geo_infer_math organizes api/, core/, integration/, models/, and utils/.
The public interface, verified from __init__.py, spans four clusters.
Spatial statistics: SpatialDescriptiveStats, MoranI,
GearysC, GetisOrd/getis_ord_g, ripley_k, semivariogram, spatial_entropy, and local_indicators_spatial_association. In-
terpolation: SpatialInterpolator with IDWInterpolator, KrigingInterpolator, RBFInterpolator, LinearInterpolator, and
CubicInterpolator behind an InterpolationManager factory. Optimization: Optimizer with gradient-descent, genetic-algorithm,
SciPy, and multi-objective variants coordinated by OptimizationManager and helpers such as compare_optimization_methods.
Geometry: Point, LineString, Polygon, haversine_distance, vincenty_distance, bearing, and point_in_polygon.
The RBF implementation delegates to SciPy’s native interpolator with the configured kernel and a finite positive rbf_epsilon;
distances use the supplied coordinate units. It preserves complex responses, copies training inputs, and leaves an existing fit intact
if a refit fails. Native RBF errors propagate instead of silently substituting inverse-distance interpolation. These checks preserve
algorithm identity and input ownership; the choice of coordinates, kernel, smoothing, and validation target remains a modeling
decision.
26

## Page 27

The information-theory submodules distinguish channel amplitudes from power gains.
MIMO rates use equal independent
transmit streams: an explicit total power is divided among transmitters, while the default retains unit power per transmitter.
Singular-mode log-rates evaluate the isotropic-covariance expression described by Tse and Viswanath (Tse and Viswanath 2005,
chap. 8), without constructing a Gram matrix or determinant. This does not optimize a channel-dependent transmit covariance.
Parallel-channel waterfilling allocates no power to zero-gain channels, and spatial Shannon and Rényi entropy retain the caller’s
logarithm base. Analytic and constrained-optimization references test these conventions; floating-point conditioning and physical
channel assumptions remain study-level limitations.
geo_infer_math.utils.caching provides bounded least-recently-used storage and an optional monotonic lifetime. Structured
keys retain array shape, dtype, and content; unpickleable arguments bypass storage. Cache state updates are thread-safe, but
concurrent misses may compute the same key more than once. Cached values retain native identity, so mutation is shared and
caching a computation with effects requires care. Neither cache availability nor a profile establishes a speedup for an unspecified
workload.
The tests exercise estimators, native interpolators, cache identity and eviction behavior, and geometric primitives against declared
reference values. Individual numerical oracles provide stronger evidence for a named method than the inventory size alone; local
analytic fixtures do not establish field predictive accuracy.
Under the declared Module Themes, MATH belongs to Bayesian and active inference.
This is an editorial grouping of nu-
merical and inferential responsibilities, not a measured import graph or evidence that every inference module uses every MATH
implementation.
9.30
GEO-INFER-METAGOV — Meta-Governance Frameworks
GEO-INFER-METAGOV implements advanced meta-governance frameworks, organizational governance methods, and multilevel
governance coordination for geospatial systems (per its README.md).
The package geo_infer_metagov splits into api/, core/,
integrations/, and utils/, with a config/ directory and an IMPLEMENTATION_SUMMARY.md at the module root documenting how
the design maps to code.
The
public
interface,
verified
from
__init__.py,
exposes
components
that
trace
the
governance
lifecycle:
MultiLevelGovernanceFramework
and
PolycentricGovernanceSystem
for
structuring
authority
across
scales;
InstitutionalDesigner
for
rule
architecture;
StakeholderGovernanceCoordinator
for
participant
coordination;
AdaptiveGovernanceSystem for feedback-driven adjustment; AccountabilityFramework for oversight; ConflictResolver with
ConflictResolutionMethod for dispute handling; and PerformanceEvaluator, PerformanceMetrics, and PerformanceDimension
for measuring governance outcomes.
ScenarioPlanner, Scenario, and ScenarioAnalysis round out forward-looking policy
exploration.
The tests exercise governance structures, conflict resolution, and scenario evaluation. Constructed governance scenarios do not
establish institutional outcomes.
In the root README’s Module Themes, METAGOV sits in Governance, Risk & Domain alongside NORMS, ORG, SEC, REQ,
and RISK. Its distinctive role is the “meta” level: where ORG models an organization and NORMS models rules, METAGOV models
how governance itself is designed, coordinated across levels, evaluated, and revised — the layer the other governance modules can
be configured through.
9.31
GEO-INFER-NORMS — Norms, Regulations, and Compliance
GEO-INFER-NORMS performs social-technical compliance modeling with deterministic and probabilistic analysis of norms, regu-
lations, and spatial governance (per its README.md). The package geo_infer_norms comprises api/, core/, and models/.
The public interface, verified from __init__.py, exports module objects organized as domain surfaces: legal_frameworks
for jurisdiction-level legal structures, zoning_analysis for spatial regulation checks, compliance_tracking for adherence state,
policy_impact for policy scenarios, and normative_inference for reasoning over obligations. The lowercase exports legal_entity,
regulation, compliance_status, zoning, and policy are also modules. Their record classes include LegalEntity, Regulation,
ComplianceStatus, ZoningCode, and Policy, importable from geo_infer_norms.models.
The tests exercise rule modeling, jurisdictional structures, zoning, and compliance tracking. Passing software fixtures do not
establish that a legal interpretation is authoritative or current.
Under the root README’s Module Themes, NORMS belongs to Governance, Risk & Domain together with METAGOV, ORG,
PEP, REQ, SEC, and RISK. Its role in that theme is the rule layer: METAGOV designs governance and ORG models organizations,
while NORMS encodes the specific norms and zoning constraints that any spatial decision must satisfy, deterministically where
possible and probabilistically where regulation is uncertain.
9.32
GEO-INFER-OPS — Operations and Orchestration
GEO-INFER-OPS provides system orchestration, monitoring, infrastructure management, and deployment automation for the GEO-
INFER ecosystem (per its README.md). The module carries operational weight beyond code: a Dockerfile, docker-compose.yml,
deployment/ and monitoring/ directories, plus config/. Runtime log destinations are generated output rather than tracked source.
Its package geo_infer_ops contains app.py, config/, core/, deployment/, health/, and utils/.
The public interface, verified from __init__.py, exports Orchestrator and Task with TaskStatus for workflow coordination;
DeploymentManager for release and infrastructure lifecycle; HealthChecker, HealthStatus, and HealthCheck for service condition
probes; and setup_monitoring, load_config, get_config, and setup_testing for configuration, observability, and test bootstrap.
27

## Page 28

The orchestrator validates task configuration, missing dependencies, and dependency cycles before running a workflow.
It
schedules ready awaitable tasks within its configured concurrency bound and maintains explicit completed, failed, skipped, and
cancelled states. Cancelling execution cancels and awaits owned tasks. These are task-lifecycle semantics; they do not undo effects
already performed by a task or supply a distributed recovery protocol.
get_task_result() returns a completed task’s original native value for composition, and rejects retrieval before completion.
Historical status summaries continue to render result values as strings. An agent should therefore select the native result API when
passing arrays or other structured objects into a later operation, rather than parsing a status message.
The tests exercise dependency rejection before effects, scheduling, native results, cancellation, lifecycle cleanup, metrics serving,
and health checks.
Server cleanup is checked by reopening the port; local lifecycle evidence does not establish a production
deployment.
Under the declared Module Themes, OPS belongs to Agents and AI orchestration together with AGENT, AG, AI, ANT, and
COMMS. It supplies task coordination, operational lifecycle, and monitoring interfaces for workflows that choose to use them. The
grouping does not imply that every other module depends on OPS or that local tests qualify a deployment environment.
9.33
GEO-INFER-ORG — Organizational Structures and Governance
GEO-INFER-ORG models organizational structures, governance frameworks, and community processes for geospatial initiatives
(per its README.md). Its package geo_infer_org contains core/ and __init__.py, with data structures and decision algorithms in
the owning package.
The public interface, verified from __init__.py, exports components across structural, decision and collaboration concerns.
Structure: OrganizationModel, OrgUnit, Role, Resource, OrgStructureType, RoleLevel, and OrgMetrics for representing hier-
archies and their measured properties. Decision-making: VotingEngine, ConsensusModel, VotingMethod, DecisionStatus, Vote,
Proposal, and VotingResult for executing and recording collective choices. Collaboration: CollaborationNetwork, TeamFormation,
CollaborationEdge, CollaborationType, TeamMember, NetworkMetrics, and TeamFormationResult for analyzing and composing
teams as graphs.
The tests exercise structural models, voting and consensus, and collaboration networks. Organizational effectiveness requires
evidence outside these software fixtures.
In the root README’s Module Themes, ORG belongs to Governance, Risk & Domain alongside METAGOV, NORMS, PEP,
REQ, SEC, and RISK. Its role is the organizational layer beneath the governance theme: METAGOV designs governance regimes
and NORMS encodes rules, while ORG supplies the concrete organizational objects — units, roles, votes, teams — that such regimes
operate on.
9.34
GEO-INFER-PEP — People Operations
GEO-INFER-PEP provides comprehensive people operations management including HR, CRM, talent acquisition, performance
tracking, and community engagement (per its README.md). The package geo_infer_pep reflects that breadth in subpackages —
hr/, crm/, talent/, reporting/, visualizations/, plus api/, core/, models/, and utils/ with a methods.py entry module.
Visualization outputs have their own configured destinations.
The public interface,
verified from __init__.py,
includes domain entities Employee,
Candidate,
Customer,
Address,
Compensation,
JobRequisition,
Interview,
InterviewFeedback,
Offer,
PerformanceReview,
InteractionLog,
and
JobHistoryEntry
with
their
status
and
category
enums
(EmploymentStatus,
CandidateStatus,
InterviewType,
JobRequisitionStatus). Engines and orchestration come as PEPEngine, PEPDataManager, PEPOrchestrator, PEPValidator, plus
functional helpers such as process_employee_onboarding_workflow, CSV importers for HR and CRM data, and dashboard/report
generators
(generate_comprehensive_hr_dashboard,
generate_quarterly_people_report).
Router
objects
api_router,
crm_router, hr_router, and talent_router expose the HTTP surface.
The tests exercise workflows, validators, and reporting through the package interfaces.
Under the root README’s Module Themes, PEP belongs to Governance, Risk & Domain.
Its role is the human layer of
that theme: where ORG models structure and METAGOV designs governance, PEP tracks the people — employees, candidates,
customers — whose records flow through those structures.
9.35
GEO-INFER-PLACE — Place-Based Analysis
GEO-INFER-PLACE is a comprehensive place-based analysis framework providing deep insights into specific geographic locations
and regional systems (per its README.md).
Unlike generic spatial tooling, it ships concrete study regions: locations/, data/,
and config/ directories at the module root. Workflow output destinations such as cascadia_output/, del_norte_dashboard/,
and del_norte_output/ are generated artifacts, not shipped source directories. The package geo_infer_place contains core/,
hydrography/, locations/, config/, and utils/.
The public interface,
verified from __init__.py,
is broad.
Analysis modules:
PlaceInterface,
PlaceDataManager,
PlaceTemporalAnalyzer,
BaseAnalysisModule,
InteractiveVisualizationEngine,
and
region-specific
engines
—
ForestHealthMonitor,
CoastalResilienceAnalyzer,
FireRiskAssessor,
SeismicHazardAnalyzer,
and
the
CascadianAgriculturalH3Backend.
External
data:
CaliforniaAPIManager
with
NOAAClient,
CALFIREClient,
USGSClient, USGSEarthquakeClient, and CDECClient, wrapped by CachedAPIWrapper.
Spatial indexing: a full H3 v4 helper
surface (latlng_to_cell, grid_disk, polygon_to_cells, compact_cells, and more).
The tests exercise regional analysis, data acquisition, and the PLACE-owned Cascadia package. Local layers and reproducible
fixtures are distinct from licensed datasets and authenticated external services.
28

## Page 29

Under the root README’s Module Themes, PLACE belongs to Spatial & Place-based with SPACE, TIME, MARINE, WATER,
and TRANSPORT. Its role is depth over generality: SPACE provides the indexing substrate, while PLACE demonstrates the
framework’s full evidence loop — real regions, real agency data, hazard analytics, and dashboard outputs.
9.36
GEO-INFER-REQ — Requirements and Traceability
GEO-INFER-REQ provides requirements analysis, dependency resolution, traceability, and validation for geospatial projects (per
its README.md). Its package geo_infer_req contains core/ and __init__.py for its requirements-engineering interfaces.
The public interface, verified from __init__.py, exports components for requirements, dependencies, traceability and valida-
tion. Requirements model: Requirement, RequirementType, RequirementStatus, PriorityLevel, and RequirementsAnalyzer for
capturing and classifying what a geospatial project must do. Dependency structure: DependencyGraph and CompletenessReport
for resolving inter-requirement relationships and spotting gaps. Traceability: TraceabilityManager, TraceLink, ArtifactType,
TraceMatrixEntry, CoverageReport, and ImpactReport for binding requirements to implementation and test artifacts and for assess-
ing change impact. Validation: RequirementValidator, RequirementSpec, ValidationIssue, ValidationSeverity, ConflictType,
ConflictDetectionResult, ConsistencyReport, and FeasibilityAssessment for checking specs for conflicts, consistency, and
feasibility.
The tests exercise analysis, dependency resolution, trace matrices, and validation verdicts on constructed requirement sets.
Under the root README’s Module Themes, REQ belongs to Governance, Risk & Domain alongside METAGOV, NORMS,
ORG, PEP, SEC, and RISK. Its role there is the contract layer: it is the machinery by which the framework’s claims about modules
and tests are written down as requirements, traced to artifacts, and checked — the same discipline the manuscript applies to the
repository as a whole.
9.37
GEO-INFER-RISK — Risk and Catastrophe Modeling
GEO-INFER-RISK supplies risk analysis and catastrophe modeling interfaces for insurance, hazard assessment, and resilience studies.
Its package geo_infer_risk contains core/, utils/, config/, and a civic_intel.py integration surface, with module-level config/
for scenario parameters.
The public interface, verified from __init__.py, splits into two families.
General catastrophe modeling:
RiskModel,
HazardModel, VulnerabilityModel, ExposureModel, and EnhancedExposureModel compose the classic risk chain, extended
by
EnhancedRiskEngine,
MultiHazardInteractionMatrix,
and
calculate_compound_exceedance_probability
for
interacting-hazard and compound-event analysis;
constants DEFAULT_CONFIDENCE_LEVEL and DEFAULT_RETURN_PERIODS pin
down
deterministic
defaults.
Crescent
City
civic
intelligence:
CRESCENT_CITY_GEO_INTEL_SCHEMA,
CrescentCityAnchor,
CrescentCityBounds,
CrescentCityHazardIntel,
MunicipalCodeSection,
crescent_city_hazard_weights,
and
loaders
load_crescent_city_hazard/parse_crescent_city_hazard
plus
create_risk_analysis
provide
a
schema-backed
hazard-intelligence pipeline for a specific coastal community, with CivicHazardDomain typing the hazard categories.
The tests exercise model composition, compound-probability calculations, uncertainty bounds, and Crescent City schema round-
trips. Calibrated risk predictions require domain data beyond these local fixtures.
Under the declared Module Themes, RISK belongs to Governance, risk and domain. It provides the consequence-modeling
interfaces for combining hazard, exposure, and vulnerability under declared assumptions.
Seeded local simulation supports re-
peatable computation; credible risk estimates additionally require justified input data, dependence assumptions, calibration, and
uncertainty assessment. A fitted return-period quantile is expressed in the sampling period’s units and does not establish an annual
interpretation without a corresponding data model.
9.38
GEO-INFER-SEC — Security and Privacy
GEO-INFER-SEC provides a comprehensive security and privacy framework for geospatial information systems with encryption,
access control, and compliance (per its README.md). The package geo_infer_sec organizes api/, core/, models/, config/, and
utils/ plus a cli.py.
The public interface,
verified from __init__.py,
exports authentication,
authorization,
encryption and audit compo-
nents.
Authentication:
AuthenticationManager, UserCredentials, and TokenInfo for identity and token lifecycle.
Autho-
rization: GeospatialAccessManager (with a general AccessManager), Role, and SpatialPermission — the latter making per-
missions spatially aware, a requirement specific to geospatial systems where access depends on region and layer.
Encryp-
tion: GeospatialEncryption for protecting data at rest and in transit.
Audit and threat posture: AuditLogger, AuditEvent,
AuditEventType, AuditEventSeverity, SecurityEvent, and ThreatLevel for structured activity records and classification, with
SecurityUtils collecting common helpers.
Audit events and the in-memory event collection are mutable; optional JSONL output does not establish tamper-proof storage.
The tests exercise authentication flows, permission boundaries, encryption round-trips, and audit trails. Security acceptance also
requires fresh independent review; the test inventory is not a security certification.
Under the root README’s Module Themes, SEC belongs to Governance, Risk & Domain together with METAGOV, NORMS,
ORG, PEP, REQ, and RISK. Its role there is the protection layer: it enforces who may see and change geospatial state, and supplies
the audit evidence on which the repository’s accountability claims rest.
29

## Page 30

9.39
GEO-INFER-SIM — Simulation Environments
GEO-INFER-SIM provides advanced simulation environments for geospatial hypothesis testing, policy evaluation, and scenario
analysis using agent-based modeling and system dynamics (per its README.md).
The package geo_infer_sim contains core/,
paradigms/, scenarios/, and a module_simulations.py integration surface.
The public interface, verified from __init__.py, exports components spanning three modeling paradigms plus coordination.
Agent-based modeling: AgentBasedModel and Agent for individual-level spatial agents. System dynamics: SystemDynamicsModel
for aggregate stock-and-flow simulation. Cellular automata: CellularAutomata for lattice-based spatial dynamics. These run under
SimulationEngine configured by SimulationConfig, while ScenarioManager organizes scenario definitions and ModuleSimulations
with ModuleSimulationConfig expose per-module simulation entry points so other GEO-INFER modules can be exercised inside
simulated worlds.
The tests exercise engine stepping, paradigm-specific dynamics, and scenario management. A scenario result reflects its declared
initial conditions and model assumptions.
Under the root README’s Module Themes, SIM belongs to Bayesian & Active Inference alongside BAYES, SPM, MATH,
COG, and ACT. Its role there is the generative counterfactual: where SPM detects significant patterns in observed data and MATH
supplies the estimators, SIM generates synthetic worlds in which hypotheses and policies can be evaluated before touching real
geographies — the forward-model complement to the framework’s observational modules.
9.40
GEO-INFER-SPACE — Spatial Indexing and Analysis
GEO-INFER-SPACE provides H3 v4 spatial indexing, spatial analysis and coordinate transformations. Its package geo_infer_space
spans core/, analytics/, api/, backends/, and config/. Generated reports and execution artifacts are separate from the installed
public interface.
The public interface, verified from __init__.py, exports H3 primitives, backend interfaces, and composition helpers. Back-
end architecture: get_backend_dispatcher and configure_backends with UnsupportedSpatialOperationError route operations
across interchangeable computational backends.
Interfaces: SpatialIndexingInterface, GeometricOperationsInterface, and
SpatialAnalyticsInterface define the contracts modules code against. H3 v4 primitives: latlng_to_cell, cell_to_latlng, and
polygon_to_cells anchor the indexing vocabulary. High-level services: PlaceAnalyzer, SpatialUtils, and GISManager compose
the primitives into application-facing analysis.
The tests exercise indexing, backend behavior, topology, geometry, and composition. H3StateSpace fixes a caller-supplied cell
order, and align_h3_observations returns a UTC TimeSeries in that order while distinguishing missing values from observed zero.
Allocation limits and duplicate observation rejection are part of this interface.
Index and axis agreement does not establish equivalence of spatial support. A point observation, cell mean, and population total
need different aggregation and uncertainty rules even when all are addressed by the same H3 identifier. The logical parent-child
hierarchy also differs from exact geometric containment. Studies must preserve those distinctions when regridding observations or
interpreting model output.
Under the root README’s Module Themes, SPACE leads Spatial & Place-based together with PLACE, TIME, MARINE,
WATER, TRANSPORT, and others. Its role is the shared spatial vocabulary: H3 cell addressing and backend-dispatched geometry
give PLACE’s regional analyses, TIME’s spatio-temporal fusion, and MARINE’s ocean analytics a common indexing layer. Its axis
and topology contracts define the boundaries checked by composition tests.
9.41
GEO-INFER-SPM — Statistical Parametric Mapping
GEO-INFER-SPM adapts statistical parametric mapping methodology — the neuroimaging analysis tradition — for geospatial
analysis to identify significant patterns in spatial-temporal data (per its README.md). The package geo_infer_spm organizes api/,
core/, models/, utils/, and visualization/, with module-level config/ for analysis parameters.
The
public
interface,
verified
from
__init__.py,
exports
components
tracing
the
SPM
pipeline.
Model
fitting:
GeneralLinearModel with fit_glm and fit_spatial_model, design helpers create_design_matrix and SPMData, results in
SPMResult.
Statistical inference:
RandomFieldTheory and compute_spm for family-wise-corrected significance over continuous
spatial fields, Contrast/contrast and ContrastResult for hypothesis specification, and create_statistical_map for output.
Extensions:
BayesianSPM, MixedEffectsSPM with fit_mixed_effects, and NonparametricSPM with fit_nonparametric relax
parametric assumptions.
Quality and utility:
ModelValidator/validate_spm_model, SpatialRegression, TemporalAnalyzer,
load_data/save_spm, generate_synthetic_data, and an aggregating SPMAPI.
The tests exercise statistical models, design validation, numerical references, and compiled backend behavior. Statistical signifi-
cance requires a valid design and assumptions; a passing suite does not establish a scientific effect.
Under the root README’s Module Themes, SPM belongs to Bayesian & Active Inference with BAYES, SIM, MATH, COG,
and ACT. Its role is the significance layer: it sits on MATH’s statistical engine and asks, of any spatial-temporal field the framework
produces, which patterns survive correction for multiple comparisons — turning raw spatial computation into defensible inference.
9.42
GEO-INFER-TEST — Unified Testing and Validation
GEO-INFER-TEST is the unified testing framework for quality assurance across all GEO-INFER modules, with automated testing,
performance benchmarks, and integration validation. Its module root contains repository validators, metric and coverage tools, and
thin execution entrypoints. The owning geo_infer_test package supplies shared execution, selection, process, receipt, installed-
wheel and analytical-reference behavior.
30

## Page 31

The public interface in __init__.py includes execution components: GeoInferTestRunner, TestConfiguration, TestOutcome,
run_full_system_test, and LocalService.
Shared execution, selection, and receipt handling preserve module isolation while accounting for collected and executed tests.
Missing or malformed JUnit reports, empty aggregate lanes, and incomplete execution fail the gate; assertion failures are not
automatically retried.
The owning submodule geo_infer_test.core.performance_monitor exposes BenchmarkRunner and LoadTester. Their asyn-
chronous methods await operations through completion; the load tester uses a bounded set of owned workers, records request
errors, and drains workers on cancellation. Synchronous methods reject awaitable work rather than timing coroutine construction
as successful execution. Benchmark warmup and iterations are explicit, and a timing summary describes the chosen callable and
environment rather than a framework-wide performance result.
Profiling helpers retain interpreter and command provenance and distinguish deterministic tracing from sampled stacks. Native
Python 3.15 profiler availability is a property of that runtime; optional scientific dependencies must be qualified separately. A
successful transport or standard-library workload cannot be generalized to an unexecuted scientific module.
Checked subprocess failures preserve native exception types, captured output and process-ownership evidence.
A failed or
interrupted profiling attempt can be inspected after receipt and artifact verification even when no profile bytes were produced; its
summary remains absent and its failure disposition remains explicit. Missing or corrupt successful profiles still fail validation. These
reports diagnose an attempt without rerunning its target or turning a permission denial into a successful measurement.
Under the root README’s Module Themes, TEST anchors Infrastructure & Validation with INTRA, LOG, GIT, EXAMPLES,
and BIO. Its role is the evidence engine: the manuscript’s reproducibility section cites its validator fleet, and every module section’s
claims ultimately trace to gates TEST defines and enforces.
9.43
GEO-INFER-TIME — Temporal Analysis and Forecasting
GEO-INFER-TIME provides temporal analysis, time series processing and forecasting for dynamic geospatial applications. The
package geo_infer_time splits into core/, models/, db/, io/, and utils/. TIME owns UTC timestamp normalization; SPACE
depends on that contract when composing spatial observations with a time axis.
The public interface,
verified from __init__.py,
exports analysis,
streaming,
persistence,
and UTC normalization
helpers.
Analysis and forecasting:
TemporalAnalyzer, TemporalStatistics, TemporalInterpolator, EventDetector, and
TemporalVisualization cover exploration and change-point work, while ForecastingEngine and AdvancedForecastingEngine
provide layered predictive capability over a TimeSeries data type.
Streaming:
StreamProcessor with ingest adapters
StreamIngestAdapter, ReplayIngestAdapter, WebSocketIngestAdapter, and KafkaIngestAdapter connect live feeds — the
adapter set explicitly spanning replayable, push, and message-queue sources.
Persistence and I/O: db, io, and utils module
namespaces expose storage and exchange paths.
The
tests
exercise
analysis,
forecasting,
streaming,
and
timestamp
contracts.
normalize_timestamp
and
normalize_datetime_index
require
explicit
timezones
and
preserve
distinct
instants
through
UTC
conversion.
TimeSeries owns a unique increasing time axis; streams retain their documented arrival-order policies.
Under the root README’s Module Themes, TIME belongs to Spatial & Place-based with SPACE, PLACE, MARINE, WATER,
and TRANSPORT. Its role is fusion: PLACE supplies deep snapshots of regions and SPACE the cell grid, while TIME aligns those
layers along the time axis — interpolation, event detection, and forecasting — so the framework can model change rather than only
state.
9.44
GEO-INFER-TRANSPORT — Transportation Planning and Traﬀic Analysis
GEO-INFER-TRANSPORT provides transportation planning and traﬀic analysis for geospatial systems (per its README.md). Its
package geo_infer_transport contains core/ and __init__.py for transport modeling and analysis.
The public interface, verified from __init__.py, exports transport classes: TransportNetwork for representing network topology
(nodes, edges, modes) that the other engines operate on; RoutingEngine for path computation across that network; TrafficAnalyzer
for flow and congestion analysis; AccessibilityAnalyzer for measuring how reachable destinations are from locations — a canonical
geospatial-transport question; and TransitOptimizer for improving public-transit service configurations.
The unit and scenario tests exercise transport engine behavior and its geographic inputs. These fixtures do not establish traﬀic
forecast accuracy or network capacity under field conditions.
Under the root README’s Module Themes, TRANSPORT belongs to Spatial & Place-based together with SPACE, PLACE,
TIME, MARINE, and WATER. Its role there is the mobility layer: PLACE analyzes what a region contains, SPACE indexes where
things are, and TRANSPORT models how people and goods move between them. Its network structures also provide the corridors
along which other modules — RISK’s exposure models, TIME’s event detection — can be spatially conditioned.
9.45
GEO-INFER-WATER — Water Resources and Hydrology
GEO-INFER-WATER provides water resources management, hydrology, and water quality monitoring (per its README.md). Its
package geo_infer_water contains a core/ subpackage and its package export module for water-domain interfaces.
The public interface, verified from __init__.py, exports components spanning modeling, assessment, and planning. Process mod-
eling: HydrologicalModeler for catchment-scale water movement, WatershedDelineator for deriving basin boundaries from terrain,
WaterBalanceModeler for precipitation–runoff–storage accounting, and InfiltrationModeler for soil-water processes. Assessment:
31

## Page 32

WaterQualityAssessor with WaterSample, WaterBodyType, and PollutantType typed records for monitoring contamination. Plan-
ning: WaterInfrastructurePlanner for infrastructure siting and FloodDroughtAnalyzer for hazard-side analysis of both surplus
and scarcity.
The tests exercise hydrological modeling and assessment with constructed inputs and numerical reference values. Field calibration
and operational water decisions require independent domain evidence.
Under the root README’s Module Themes, WATER belongs to Spatial & Place-based with SPACE, PLACE, TIME, MARINE,
and TRANSPORT. Its role there is the freshwater complement to MARINE’s ocean scope: watershed delineation and water-balance
modeling connect terrain (SPACE’s indexing, PLACE’s regional data) to human outcomes — quality, flooding, drought — that
RISK’s catastrophe models and TIME’s temporal fusion consume. The module rounds out the framework’s coverage of the physical
environment on which its governance and risk layers operate.
10
Symbols and Glossary
10.1
Symbols
The symbols below are the ones this manuscript uses in the Composition Contract. Each names a quantity the checkout actually
computes and returns; none is introduced only for exposition.
• 𝑞(𝑠) — the agent’s belief over hidden states, held as a probability vector and coerced to one before any free-energy term is
computed.
• 𝑟(𝑠) — the normalized reference state distribution supplied through the categorical calculator’s preferences argument, with
a uniform default. Its role as a generative prior requires a modeling decision.
• 𝑐(𝑠) — the normalized state-aligned preference vector used by the local computed policy score when preferences are configured.
•̂ 𝑝(𝑜∣𝑠) — the coerced observation likelihood used in the accuracy term.
• 𝐹— variational free energy for a single inference calculation ((1)), returned with its accuracy, complexity, and entropy
components.
• 𝜋— a candidate policy, evaluated and returned as a PolicyEvaluation.
• 𝐺(𝜋) — the local policy score ((2)), returned with its pragmatic, epistemic, risk, and ambiguity components.
•̃ 𝑞,̃ 𝑞+ — the policy-conditioned predictive distribution and, where the policy supplies one, the expected posterior.
• 𝐷KL(⋅‖ ⋅) — Kullback-Leibler divergence, the epistemic term of 𝐺(𝜋) when an expected posterior is available.
•̂ 𝑅— the between-chain convergence diagnostic, reported as NaN for a single chain rather than replaced by a scalar.
• 𝛼— the credible-interval significance level, required to satisfy 0 < 𝛼< 1.
• 𝑧𝑇— the 𝑇-period return level of a fitted extreme-value model.
10.2
GEO-INFER
The repository-wide framework measured by the manuscript generator: the set of GEO-INFER-* directories that ship an installable
package under src/.
10.3
H3
Uber’s hierarchical geospatial index with predominantly hexagonal cells (Uber Technologies, n.d.). The hierarchy spans resolutions
0 through 15; parent and child operations are defined within those bounds. GEO-INFER uses that hierarchy as an evidence surface
for nesting and aggregation, not as a claim of exact geometric containment: hexagon children do not tile their parent exactly, so a
value aggregated across resolutions carries the hierarchy’s approximation with it.
10.4
Active Inference
The inference and decision-making methods implemented and tested in GEO-INFER-ACT, in which perception and action are both
driven by minimizing a free-energy quantity rather than by separate objectives (Friston 2010; Parr et al. 2022).
10.5
Free energy
𝐹, the scalar a single inference calculation minimizes.
In the categorical implementation it is complexity minus accuracy: the
divergence of the belief from the reference state distribution, less the expected log likelihood of the observation under that belief.
It is returned as a FreeEnergyBreakdown carrying those components separately, so a consumer can see which term moved. The
implementation’s preferences parameter name does not equate a generative state prior with a desired outcome distribution.
10.6
Expected free energy
𝐺(𝜋), the scalar used to rank candidate policies before acting.
The local helper’s preference-bearing computed branch sums
a pragmatic term (expected cross-entropy against preferences), a negatively weighted epistemic term (information the policy is
expected to yield, measured as 𝐷KL(̃𝑞+‖̃𝑞) or, where no expected posterior is supplied, by the predictive entropy as a proxy), and
declared risk and ambiguity terms. It is distinct from 𝐹: 𝐹scores a belief given an observation already received, 𝐺scores a policy
over observations not yet received. This glossary describes the local helper’s scoring convention; external backend outputs retain
their own interpretation and provenance.
32

## Page 33

10.7
Bayesian inference
Probabilistic inference methods implemented and tested in GEO-INFER-BAYES, covering approximate Bayesian computation, sequen-
tial Monte Carlo, MCMC, Hamiltonian Monte Carlo, variational inference, and spatio-temporal Gaussian processes (Gelman et al.
2013).
10.8
Posterior
The distribution over parameters after conditioning on data. The draw-based workflows discussed here represent it as a set of
samples. Interval summaries are equal-tailed percentile intervals of those draws, and the module refuses to summarize a draw set
that is empty or contains non-finite values.
10.9
RISK
Risk, hazard, uncertainty, and resource-lifecycle methods implemented and tested in GEO-INFER-RISK, including seeded Monte Carlo
propagation and fitted extreme-value return levels (Coles 2001).
10.10
Evidence surface
A tracked source, test, validator, generated artifact, or resolved reference that can be inspected or regenerated by an explicit
command.
10.11
Source fingerprint
The SHA-256 prefix 3fa729adb849bd94 computed by the generator from the relative paths and raw bytes of its selected on-disk inputs:
manuscript files, module Python source, module test_*.py files, top-level Python tools under GEO-INFER-TEST/, pyproject.toml,
and uv.lock. The scan excludes .git and __pycache__ directories. It is a fingerprint of that declared input set, rather than a
digest of every repository file or a replacement for the recorded Git revision and working-tree state.
Project: GEO-INFER
11
References
References supply theoretical context, methodological guidance, or an external interface definition. A resolved citation does not
verify the repository’s implementation; software claims also require inspectable source and execution evidence. Books and articles
retain verified publication metadata and DOI links where available. Mutable documentation cites a version and access date without
inventing a publication year.
Bibliography lives in manuscript/references.bib and is read by Pandoc during PDF render; citations in the manuscript must
resolve to real entries in that file, and repository-derived counts and captions are not substitutes for external scientific references.
The generator audits that relationship on every run: it parses references.bib, scans the resolved manuscript for citation keys —
excluding cross-reference labels such as figure and table references, which share the @ sigil — and fails the build when a citation
has no entry. An entry that no section cites is reported by name on every run, and can be promoted to a build failure through the
bibliography policy in manuscript/config.yaml.
Coles, Stuart. 2001. An Introduction to Statistical Modeling of Extreme Values. Springer Series in Statistics. Springer. https:
//doi.org/10.1007/978-1-4471-3675-0.
Friston, Karl. 2010. “The Free-Energy Principle: A Unified Brain Theory?” Nature Reviews Neuroscience 11 (2): 127–38. https:
//doi.org/10.1038/nrn2787.
Gelman, Andrew, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin. 2013. Bayesian Data Analysis.
3rd ed. Chapman; Hall/CRC. https://doi.org/10.1201/b16018.
Gotway, Carol A., and Linda J. Young.
2002.
“Combining Incompatible Spatial Data.”
Journal of the American Statistical
Association 97 (458): 632–48. https://doi.org/10.1198/016214502760047140.
Heins, Conor, Beren Millidge, Daphne Demekas, et al. 2022. “Pymdp: A Python Library for Active Inference in Discrete State
Spaces.” Journal of Open Source Software 7 (73): 4098. https://doi.org/10.21105/joss.04098.
Hoffman, Matthew D., and Andrew Gelman. 2014. “The No-u-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian
Monte Carlo.” Journal of Machine Learning Research 15 (47): 1593–623. https://jmlr.org/papers/v15/hoffman14a.html.
Oreskes, Naomi, Kristin Shrader-Frechette, and Kenneth Belitz. 1994. “Verification, Validation, and Confirmation of Numerical
Models in the Earth Sciences.” Science 263 (5147): 641–46. https://doi.org/10.1126/science.263.5147.641.
Parr, Thomas, Giovanni Pezzulo, and Karl J. Friston. 2022. Active Inference: The Free Energy Principle in Mind, Brain, and
Behavior. MIT Press. https://mitpress.mit.edu/9780262045353/active-inference/.
33

## Page 34

Python Software Foundation. n.d. Profiling: Python Profilers, Python 3.15 Documentation. Accessed October 18, 2026. https:
//docs.python.org/3.15/library/profiling.html.
Rougier, Nicolas P., Michael Droettboom, and Philip E. Bourne. 2014. “Ten Simple Rules for Better Figures.” PLOS Computational
Biology 10 (9): e1003833. https://doi.org/10.1371/journal.pcbi.1003833.
Sandve, Geir Kjetil, Anton Nekrutenko, James Taylor, and Eivind Hovig. 2013. “Ten Simple Rules for Reproducible Computational
Research.” PLOS Computational Biology 9 (10): e1003285. https://doi.org/10.1371/journal.pcbi.1003285.
Tse, David, and Pramod Viswanath.
2005.
Fundamentals of Wireless Communication.
Cambridge University Press.
https:
//doi.org/10.1017/CBO9780511807213.
Uber Technologies. n.d. H3: Hierarchical Geospatial Indexing System, Version 4.x Documentation. Accessed October 18, 2026.
https://h3geo.org/docs/.
Wilkinson, Mark D., Michel Dumontier, IJsbrand Jan Aalbersberg, et al. 2016. “The FAIR Guiding Principles for Scientific Data
Management and Stewardship.” Scientific Data 3: 160018. https://doi.org/10.1038/sdata.2016.18.
34


---
*Extraction method: pymupdf*
