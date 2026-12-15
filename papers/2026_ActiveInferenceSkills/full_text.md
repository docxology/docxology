# Full Text: 2026_ActiveInferenceSkills

> Extracted from `active-inference-skills.pdf`

---

## Page 1

Active Inference Skills
A portable library for learning, modeling, application, and audit
Daniel Ari Friedman
Active Inference Institute, Crescent City, California, USA
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25216383

## Page 2

The skill catalog at a glance
Figure 1: Pack sizes, prerequisites, and example outputs put all 43 skills in context. The structured inventory lists every skill.
2

## Page 3

Two ways to compose skills
Figure 2: Declared prerequisites support two workflows: validating a model before comparing inference, and tracing a claim
before auditing field-transfer evidence.
3

## Page 4

What the evidence covers
Figure 3: Counts distinguish checks, skills with records, and qualified routes. The language-trace pair shows scope, and
Homeward shows how a changed premise reaches a figure.
4

## Page 5

Abstract
Active inference connects belief updating and action selection through a generative model. The practical work includes
specifying conventions, finding a suitable procedure, and checking what an observed output supports. Active Inference Skills is
an open collection of portable task protocols, upstream profiles, and revision-bound checks for learning, modeling, application,
and audit. We give a finite-state filtering reference, describe the catalogue’s retrieval and evidence model, and show how
procedures compose through declared prerequisites.
Version 0.4.0 inventories 43 skills and 56 reference modules across 4 packs. It indexes 66 public repository entries and 113 task
profiles. 38 of 38 retained checks met their stated expectations. Worked cases show how to test parser acceptance, posterior
agreement, execution admission, belief routing, trace lineage, game replay, and numerical recomputation. A claim-index
exercise follows a changed predictive probability through a surprisal comparison and its dependent figure. The linked inventory
gives every skill’s inputs, outputs, prerequisites, example profiles, and owned checks. The observations support claims about
the recorded procedures and fixtures. We propose matched evaluations for route selection, task completion, learner transfer,
and computational reproduction.
1 Scientific background and related work
Active inference is a family of approaches to perception and action under generative models. Process accounts connect
variational belief updating with the evaluation of future policies. Discrete-state treatments provide an explicit setting in which
to inspect assumptions about latent states, observations, actions, and preferences [Friston et al., 2017, Da Costa et al., 2020,
Parr et al., 2022]. This manuscript takes the discrete formulation as its main reference point. Its contribution is a library of
auditable procedures for doing particular tasks with such models.
We make three contributions. First, the catalog pairs procedures with inspected upstream task profiles so that readers can
select by the artifact they need. Second, the export records exact instructions and dependencies for the chosen workflow. Third,
the ledger ties selected observations to input identities, criteria and execution conditions. Together these records let a reader
ask which part of a result would need to be checked again after a change.
1.1 From generative model to observable check
Consider a discrete hidden state 𝑠𝑡, observation 𝑜𝑡, and previous action 𝑎𝑡−1. One common convention uses 𝐴𝑜𝑠= 𝑝(𝑜𝑡=
𝑜∣𝑠𝑡= 𝑠), 𝐵𝑎
𝑠𝑠′ = 𝑝(𝑠𝑡= 𝑠∣𝑠𝑡−1 = 𝑠′, 𝑎𝑡−1 = 𝑎), and an initial distribution 𝐷𝑠= 𝑝(𝑠1 = 𝑠). The first observation gives
𝑞1(𝑠) ∝𝐴𝑜1𝑠𝐷𝑠. For 𝑡≥2, a filtering reference calculation propagates the previous belief through the transition, multiplies by
the likelihood, and normalizes over states. Each update requires a positive normalizer.
𝑞𝑡(𝑠) =
𝐴𝑜𝑡𝑠∑𝑠′ 𝐵𝑎𝑡−1
𝑠𝑠′ 𝑞𝑡−1(𝑠′)
∑𝑢𝐴𝑜𝑡𝑢∑𝑠′ 𝐵𝑎𝑡−1
𝑢𝑠′ 𝑞𝑡−1(𝑠′).
(1)
Here 𝑞𝑡 denotes the finite-state filtering posterior under this convention. The equation defines the comparison in sec. 3. It
requires state and observation labels, a declared tensor order, a prior, an observation tape, and the actions associated with
successive transitions. Normalization is only one check. A permutation can preserve normalization and change the interpretation
of every column. Comparing exact or independently computed posterior entries exposes additional errors.
The sequence of belief updates is familiar from partially observable Markov decision processes [Kaelbling et al., 1998]. For one
controlled transition, choosing which action is applied precedes filtering with the resulting observation. In active-inference
planning, predicted observations under candidate policies can be used to evaluate future information gain and expected
outcomes. The cover illustrates these roles in a closed loop. A fixed tape cuts the loop at its action input and lets a test
isolate propagation and conditioning. A closed-loop experiment also needs an environment and a policy selection rule. Those
additional inputs should travel with the trace.
Variational free energy for an observed outcome can be written as 𝐹[𝑞; 𝑜] = 𝔼𝑞[log 𝑞(𝑠) −log 𝑝(𝑜, 𝑠)]. For a normalized model
with 𝑝(𝑜) > 0, its gap from surprisal −log 𝑝(𝑜) is 𝐷KL(𝑞(𝑠)‖𝑝(𝑠∣𝑜)). Expected free energy for policy evaluation instead
involves predictions about future states and outcomes. The assumed predictive distribution and preferences determine how its
epistemic and pragmatic contributions are interpreted [Da Costa et al., 2020, Millidge et al., 2021]. A report about policy
selection should identify the objective, horizon, candidate policies, preferences, policy prior or habits where used, and the
precision with which policy scores become probabilities. A fixed-action filtering check supports a different claim. Empirical use
5

## Page 6

also calls for simulation, fitting, and model or parameter recovery appropriate to the question [Smith et al., 2022, Wilson and
Collins, 2019].
1.2 Representation, execution, and procedure
The Generalized Notation Notation (GNN) project supplies a structured representation for inspecting model declarations
[Smékal and Friedman, 2023, Active Inference Institute, a]. PyMDP implements discrete active inference in Python [Heins
et al., 2022]. RxInfer is a Julia framework for reactive Bayesian inference on factor graphs [Bagaev et al., 2023]. Earlier work
derived messages for deep temporal active inference in Forney-style factor graphs and demonstrated an implementation using
variational message passing [de Vries and Friston, 2017, van de Laar and de Vries, 2019]. A factorization specifies conditional
relationships. An inference algorithm specifies an approximation and an update schedule. An executable implementation adds
choices about shape, labels, floating-point precision, and stopping criteria. At each transition a test should identify the part
that is expected to stay invariant.
The Agent Skills specification defines a small distributable unit with named metadata, instructions, and optional resources
[Agent Skills contributors]. Progressive disclosure informs the design of a short entry point that links working examples and
decision rules. The source-owned organization also follows CogSecSkills [Friedman, 2026a]. This library adds an explicit
connection from a task description to an upstream procedure, its execution conditions, and any qualifying observations. A
reader can therefore identify which check supports a particular task profile and which checks still need to be run.
1.3 Evidence standards and prior agent evaluation
Software citation principles motivate source attribution and version-specific identifiers, while FAIR emphasizes findability and
reuse through appropriate metadata [Smith et al., 2016, Wilkinson et al., 2016]. PROV-O makes a distinction among the
entities used or produced, the activities that produce them, and the agents responsible for the activity [pro, 2013]. In the
library, the versioned skill and input fixture are entities, execution of a command is an activity, and the source maintainer or
runner is responsible for different parts of the record. This mapping guides the catalogue’s local schema and the evidence audit
in sec. 4.
Two preprints give contrasting empirical precedents for measuring the contribution of a skill. SkillsBench reports a mean
improvement from 33.9% to 50.5% on its matched evaluation across 87 tasks and 18 model–harness configurations [Li et al.,
2026]. SWE-Skills-Bench reports a change from 76.6% to 76.9% in average requirement pass ratio in its software-engineering
evaluation [Han et al., 2026]. The studies use different task sets and success measures. Their observations apply to their
sampled skills, configurations, and verifiers. They motivate a controlled comparison for this library in sec. 6. Discovery and
receipt checks serve as prerequisites for that experiment.
The reported advantage for concise skill modules in SkillsBench motivates keeping each decision in a short entry point with
separate reference material. SWE-Skills-Bench documents cases where a supplied template overrode task-specific instructions.
Our proposed evaluation therefore scores whether the result satisfies the requested criterion and honors declared input and
permission limits. It also records which references the agent actually used, so a later review can distinguish a retrieval error
from a procedural one.
2 Catalogue design and methods
The catalogue is a curated inventory of public projects and tasks at a versioned snapshot [Active Inference Institute, b].
Curators identify a public source, inspect its instructions and licensing, and write a task description with a concrete outcome.
A repository record provides a default point of entry. A separately authored profile can refine that entry with another task,
expected output, audience, duration, runtime, or set of evidence records. The source revision and path identify the reviewed
location. Historical entries are retained with archival status. This selection describes the public catalogue, which is the
population used for the counts in sec. 4.
2.1 Units and joins
6

## Page 7

Unit
Question
Binding
Repository entry
Where is the relevant upstream
resource?
Repository identifier and, where
external, the reviewed revision and path
Task profile
Under what conditions can I attempt
this task?
Profile ID, repository, skills, possible
audience, time and runtime, and run
IDs
Skill
What procedure should I follow and
what output should I inspect?
Skill ID, declared inputs and outputs,
prerequisites, entry point, and reference
digests
Retained check
What was observed under the recorded
conditions?
Run ID, owning skill, source revision,
fixture digest, command, runtime,
expectation, and outcome
A profile can name multiple skills and a skill can appear in multiple profiles. Each retained check names one owning skill. A
run may be associated with several profiles, subject to the catalogue’s provenance and validity checks. Consequently, a profile’s
evidence describes the conditions of that particular route. In sec. 7, “skill-owned” and “associated route” refer to different
joins. A route-level check may be relevant to a skill that did not own the underlying run.
2.2 Authoring and composition
A skill’s entry point describes when to use it, how to act, what to inspect, and where to stop. A reference handles a separate
decision or detailed worked example. The entry point stays usable when only its local files are available. The authoring
inputs, generated package catalogue, and exported files have distinct roles. The catalogue checks declared identities, reference
digests, and the dependency graph. Computational workflow guidance similarly foregrounds inputs, outputs, dependencies,
and execution context [Wilkinson et al., 2025]. Here those fields describe instructions that readers or agents carry out and
check. An execution engine would additionally need an explicit control-flow and dataflow specification. Changing an example
entails reviewing its assumptions and upstream revision, and regenerating the catalogue from those sources.
Export follows prerequisites transitively. For example, selecting aii-compare-inference installs its declared aii-validate-
gnn prerequisite along with the comparison procedure. Presence on disk does not select a tensor convention or install a model
runtime. External software, fixtures, and permissions are checked at the task level. Exported layouts for Codex, Claude Code,
and portable use share the generated entry points and references. Digest-backed inventory checks tell the upgrader which files
it manages and detect local edits that require review.
2.3 Retrieval and qualification
The command-line finder compares normalized query text against IDs, aliases, keywords, and task descriptions. Exact identifiers
and alias phrases can contribute stronger matches than individual terms. Results are ordered by score, with deterministic ties.
Select a profile whose declared scope and conditions match the work. A requested runtime or duration must have a matching
field in that profile. An explanation exposes contributing terms and the score. It is a provenance trail for ranking, and its
usefulness can be measured against adjudicated tasks as described in sec. 6.
Qualification summarizes the outcomes of the run IDs bound to that profile. A failure takes precedence over unavailable,
followed by pass. A profile without bound runs is a reference. For example, a successful CPU language trace leaves the
separately indexed connected workflow at its existing reference status. Filtering by audience, time, or runtime restricts the
evidence shown for matching skills to eligible profiles. An unfiltered skill view can list the checks owned by that skill across
profiles.
2.4 Worked selection and review
A request to check numeric agreement across two discrete inference engines should return an inference comparison profile and
the prerequisite model check. The comparison needs the labelled arrays and a fixed action and observation sequence. A user
who only has a model source can select the parser route and stop at structural acceptance. A user who has the checked tape
can compare posterior entries against their independent finite-state baseline. Profile selection therefore determines the outcome
to audit before the first command is run.
7

## Page 8

Sources remain owned and licensed upstream. The library records revisions and paths, distinguishes references from locally
adapted or redistributed material, and retains notices. The CogSec evidence pack extends this same discipline to citation
support, claim provenance, and credibility [docxology, 2026]. Reviewers should check the substantive match between the
command, expected result, and claim in addition to checking manifest integrity.
2.5 Scientific decisions and the artifacts that expose them
Scientific decision
Record at the handoff
Observable check
Define the generative model
State and outcome labels, action order,
tensor shapes and prior
Validate declarations and compare
named dimensions against an
independent fixture
Update a belief given a cue
Prior, cue likelihood, predictive
normalizer and named posterior
Replay the conditioning step, retaining
the normalizer and posterior separately
Compare future policies
Horizon, ordered policies, named
objective terms, preferences and
precision
Hold the policy set fixed while varying
one declared parameter
Review the downstream claim
Result identity, criterion, data and
model dependencies, and citation links
Replay exactly one changed dependency
and inspect which conclusions require
review
This sequence is a practical decomposition. An artifact can support a narrower claim at any stage. Keeping the predictive
normalizer alongside the posterior is especially valuable because two models can agree after normalization while assigning
different probability to the observed cue. The Homeward review in sec. 3 follows that difference through an evidence record.
3 Worked cases across the four packs
These cases start from a question a reader can ask of the library. The modeling, application, and research audit cases use
retained, revision-bound computations. The CogSec evidence case uses synthetic excerpts to illustrate a review artifact.
3.1 Core specification validation and belief parity
A researcher who wants to catch structural errors before running inference can start with aii-validate-gnn. The gnn-stric
t-parser profile points to the reviewed GNN checkout and the strict validation command. Substitute the pinned fixture path
for the placeholder before running it:
uv run --frozen --no-sync gnn validate input/gnn_files/discrete/actinf_pomdp_agent.md --strict
The retained check reports a valid model with 13 variables and 11 connections. Its output is parser acceptance under the
recorded source and fixture. To inspect a numerical result, the next question is whether the assumptions survive translation
into an execution engine. The aii-compare-inference skill declares aii-validate-gnn as a prerequisite and calls for naming
the states, observations, action sequence, tensor axes, and tolerances before comparing beliefs.
The transition-axis receipt implements the finite filtering reference in sec. 1. It uses a fixed action and observation tape so that
an action-selection mechanism cannot explain differences between the outputs. Under its pinned fixture, the independently
calculated left-state posterior sequence is 0.800000, 0.368421, 0.865065. The largest absolute difference between the backend
outputs is approximately 7.4 × 10−8 against a declared tolerance of 10−6. Reversing the transition tensor’s two action slices
while keeping the observed action tape fixed makes the deviation exceed 0.2255 in both tested backends. The negative control
matters because normalization alone cannot detect an action-axis permutation. This comparison establishes agreement for the
stated action tape and tensor convention. A planning comparison would additionally align preferences, the horizon and feasible
policies, the objective, any policy prior, and policy precision. A model fitting comparison would need to specify the observation
model and evaluate recovery [Smith et al., 2022, Wilson and Collins, 2019].
8

## Page 9

3.2 Core: separate interchange, execution admission, routing, and reporting
The small GNN procedures can also be exercised at boundaries where end-to-end success would hide the origin of an error.
The following observations are projected from the named passing records. Each uses its own positive or changed-input check
and a rejected input. Job scheduling, parsing, belief arithmetic, and review of a presentation artifact are distinct operations.
Check
Declared expectation
Retained observation
DOT structural fidelity
The two-node baseline and styled twin
pass L1. The import records style loss
and a malformed graph fails.
Both structural comparisons report L1
with no differences. Import reported the
loss of color. The malformed edge
exited 1 with a parse diagnostic.
Two-state admission planning
Two-state plans bind the exact exported
model and expected posterior. Reject a
mismatched source and out-of-range
observation.
Both plans bound all three inputs. The
planned posterior matched finite Bayes
for each observation; each negative
control exited 2. No worker was invoked.
Label-aligned belief routing
The destination receives a 3:1 mixture
aligned to cold, warm with two
contributors. Reordering an input
preserves the belief and duplicate labels
are rejected.
The mixture matched (0.75, 0.25), the
two contributor IDs persisted through
reorder, and exact replay matched the
delivery digest. Duplicate labels exited
2.
Offline trace review
Raw fixture and report agree on four
deliveries across three ticks, including
input and output digests and
contributor evidence IDs.
Verified four delivery rows across three
ticks and all five artifact digests.
Relabelling preserved counts and
changed the bound input. Invalid
schema exited 2. This checks the public
visualizer fixture.
Run IDs in row order are gnn-dot-roundtrip-controls, gnn-two-state-admission-controls, gnn-router-thermometer
-controls, gnn-viz-beacon-trace-controls.
In the routing case the independent reference aligns each component’s state labels before evaluating the weighted average.
Arrival order and stable contributor identifiers belong to delivery provenance. In the visualizer case the raw delivery ticks and
digests establish agreement with the retained trace fixture. The same procedure can be applied to a coordinator trace supplied
by a reader, with its custody and validation recorded separately.
3.3 Applications and legal game replay
A practitioner who asks why a simulated policy selected a move can use aii-audit-game-decisions. The skill asks for the
state and available actions, model variant, and rules of the game. Its replay procedure records the seed and reconstructs the
terminal state so that the chosen action and its consequences can be inspected. The card-replay receipt for seed 7 records 2
legal GNN-driven decisions, with pass as the first action. The replay matched the terminal state digest and both payoffs (−1
and +1).
Replay answers a different question from comparative evaluation. Reaching the same terminal state shows that the recorded
trace reproduces under the same conditions. A policy comparison would match deals and rules across policy variants and report
the sample, metric, and uncertainty. A single replay does not provide such a comparison. The skill’s declared dependency on a
ii-discrete-perception gives a reader a small task for inspecting the belief changes that precede a decision.
3.4 Research audit of a deposited statistic
A reviewer can use aii-audit-field-transfer to determine whether a released FieldShifter aggregate can be recovered from
the deposited matrix, independently of running the upstream generation pipeline. The skill starts by checking the archive
and matrix digests and asks the reviewer to define the population and the unit of analysis before computing a summary.
The field-aggregate receipt identifies 961 unique ordered pairs, including 31 diagonal entries, and reports counts for all
4 recorded stages. The retained computation gives Pearson’s 𝑟≈0.240902 for the specified matched length correlation and
agrees with the deposited value to two decimal places.
9

## Page 10

The prepared output consists of the two digests, the pair and stage counts, the correlation, and the interpretation scope.
Agreement establishes that this summary can be recalculated from the named public inputs. It does not identify why the
observed lengths are associated, establish transfer quality, or evaluate any generation process outside the released aggregate.
Keeping the archive-integrity checks and the numerical comparison separate shows which parts of the claim can be revised if
one link fails.
3.5 CogSec evidence and claim tracing
A manuscript says that a calculation was verified independently. In a constructed example, the supplied first excerpt states
that one team checked a single fixture. A later excerpt quotes that statement and says the method works on any fixture. The a
ii-cogsec-claim-provenance output records two excerpts, one directly observed quotation link, and a scope change between
them. A claim of independent verification would require another execution, comparison, or original data source. No such link
appears in the supplied excerpts. The companion aii-cogsec-citation-integrity skill can mark the broad sentence as
unsupported by the excerpts and propose narrower wording about the one observed check.
This example is illustrative and is outside the retained run ledger. It demonstrates a review artifact rather than a measured
evaluation of citation-auditing performance. The research-audit skill aii-audit-nanopublications applies a related distinction
to structured data. A nanopublication can bind a small assertion to provenance and publication information [Groth et al.,
2010]. The retained catalogue check exercises that binding and recalculates a scoped citation-weighted score. It does not
determine whether the assertion is true.
3.6 Follow a changed result through the Homeward claim index
The Homeward comparison exhibits two sensor models with the same posterior for a fixed prior and cue. The prior places 3/4
mass at sea and 1/4 at the outlet. With cue likelihoods (9/16, 3/32), the predictive probability is 57/128 and the posterior is
(18/19, 1/19). Scaling both likelihoods by one third changes the predictive probability to 19/128. Bayes’ rule cancels that
factor in the posterior. The cue’s surprisal increases by log 3 nats. This example lets a reviewer change the evidence result
while retaining a location conclusion with its own derivation.
The pinned impact-index profile uses aii-trace-research-claim to distinguish required premises from background citations.
In the pinned checkout, after the frozen environment is available, run these offline commands. The second selects a deliberately
absent record and should end with exit status 2 and empty standard output.
uv run --offline --frozen aii-evidence index examples/homeward.json \
--changed weak/evidence@1
uv run --offline --frozen aii-evidence index examples/homeward.json \
--changed unknown/claim@1
Record or control
Expected observation
Reason
weak/evidence@1
Review
It is the selected change
comparison/surprisal@1 and editio
n/figure@1
Review
The comparison uses the changed
probability and the figure uses the
comparison
comparison/location@1
Unflagged
Its derivation has separate required
inputs
guide/definition@1
Unflagged
Its relation to the changed result is a
citation
unknown/claim@1
Refused before producing an index
The selected record is absent from the
input graph
The author replay used Python 3.11.18 and observed three review flags among nine records, six unflagged records, and the
expected refusal. The input SHA-256 is edcff5140a49b4fad30905674460e6afa8a3e25b73b0753edc53bf5365a8a097. The
full positive-result JSON written to standard output has SHA-256 2b63df48d8f151da256a8af06077b701ab96e9e9cf38a2d
57a584b2819bae1ff. This is an illustrative replay of a reference profile, outside the ledger totals. It verifies the indexer’s
response to the recorded edges. A scientific review of the source and dependencies remains a separate step.
10

## Page 11

4 Public coverage and recorded observations
The snapshot contains 59 active, 6 archived, and 1 self entries. The per-category distribution reflects the catalogue’s assigned
primary use for each repository. A single repository can support multiple audiences, skills, and tasks despite appearing in one
category.
Figure 4: Repository entries by assigned category and recorded status. The source is the packaged public repository catalogue.
4.1 Recorded checks across skills, task profiles and source revisions
The ledger contains 38 checks owned by 31 unique skills. A pass means that the observed result met the expectation written
for that check. The readiness example makes the distinction concrete. The retained check showed that two reports agreed byte
for byte and successfully recorded a blocking gate outcome for the target repository. The check passing is compatible with the
target repository failing its own readiness gate.
 Unit
 Recorded scope
 Checks
 38 pass, 0 fail, 0 unavailable
 Skill IDs
 31 of 43 have a recorded check
 Route profiles
 26 pass, 0 fail, 0 unavailable, 87 reference
 Runtime
 60 of 113 route profiles do not declare one
At this snapshot, 26 of 113 task profiles are marked pass by the catalogue rule in sec. 2.
These units have different denominators. Skill counts describe breadth of the catalogue. Profile counts describe task-specific
pointers and their bound outcomes. Run counts describe retained observations. The profiles and fixtures were curated for
release qualification. Published counts apply to this catalogue and have no sampling interpretation over other projects or users.
A skill without a run may still offer a useful documentary procedure. It should be evaluated at the scope of the evidence
supplied by the reader.
4.1.1 Why one replay can answer more than one question
The citation, provenance and source credibility checks use the same synthetic inputs. A change of denominator makes the
citation example instructive. Averaging the success rate across mazes gives 13/20, while pooling all trials gives 3/4. The
difference of 1/10 arises because the mazes contributed unequal numbers of trials. Under equal trial counts both procedures
give 9/10. Reporting the unit of analysis therefore matters even when every count is correct.
11

## Page 12

Provenance changes the interpretation again. Three descriptions of run R17 trace to one observation. The contrasting run R18
changes the scope of the experiment. An unattributed copy adds no corroboration. In a separate setup example, the supplied
table supports a difference of 1/50 across two environments. A decision about whether the difference is sufficient requires a
threshold. The checks share an execution and measure distinct properties of that execution.
4.1.2 What stays fixed in a compatibility comparison
Two router builds carried the same package version. Holding the coordinator revision and the valid input fixed, we compared
the builds on two Python versions. Each of the four combinations delivered five messages. The Bayesian update gave (1/9, 8/9)
and the weighted mixture gave (7/30, 23/30) to within 10−12 per component. These checks concern different aggregation rules.
Agreement across builds on this fixture leaves rejection of malformed inputs as a separate question. The revision identifiers,
wheel digests and replay procedure are recorded in the review guide.
4.1.3 How to interpret the language example
The selected CPU language-model run illustrates how a numerical output can carry several distinct claims. The trace for the
letters of “science” records the top inferred phone and its probability at each input position. The values show differences in
model confidence across the positions of one word. A pronunciation score, model calibration estimate, or generalization result
would need labeled data and a separately defined sampling and comparison procedure. The connected language workflow is a
reference-only profile. The offline word trace cannot supply the missing connected result.
12

## Page 13

Figure 5: Top inferred phone and probability at each position of the recorded language-model trace.
Open the complete run ledger in the same artifact bundle for each check’s exact source, fixture digest, expected result, and
observation.
4.2 Interpreting what passed
The readiness run passes when it faithfully reports a blocking gate for the target. In the axis example, an intentionally changed
transition action triggers a detectable mismatch. The three relevant propositions are the condition being tested, the expected
response, and the observed result. A pass belongs to the comparison between expectation and observation.
Catalogue tests check assembly, links and digests, deterministic routing, and exporter behavior. Domain checks exercise a
specified upstream model or research workflow. Independent comparisons add another execution or recomputation with its
own recorded method and uncertainty. Report these as separate forms of evidence so that a failure can be attributed to the
part of the procedure it tests. The per-skill inventory in sec. 7 shows where the ledger records a skill-owned check and where
an eligible profile may supply a route-level evidence link.
Evidence item
Claim supported at that scope
Evidence needed for the next claim
Parser acceptance and deliberate axis
swap
The fixture parses. The stated filtering
check can detect this action-order
mismatch.
Additional schemas, independently
generated tapes and explicit conventions
for other solvers
Card game replay
Recorded actions under one seed
reproduce the terminal digest and
payoff.
Matched deals and uncertainty for a
policy comparison
Field-transfer recomputation
The stated aggregate can be obtained
from the admitted matrix.
Generation inputs and a new design to
evaluate differences in transfer
performance
Homeward impact-index exercise
Under one declared graph, the changed
evidence reaches the comparison and
figure, and an unknown record is
refused.
Independent adjudication of the
scientific dependency choices and replay
on other claim graphs
13

## Page 14

5 Reproduction and artifact verification
Reproducibility and replicability are related questions. The National Academies defines computational reproducibility around
the use of the same inputs, computational steps, methods, and analysis conditions, and replication as addressing the same
scientific question with new data [National Academies of Sciences, Engineering, and Medicine, 2019]. Peng argues that
computational reproduction can provide a minimum check on published findings when an independent replication is impractical
[Peng, 2011]. The ACM artifact guidance distinguishes an available artifact, an evaluated artifact, and validated results under
its own badge criteria [Association for Computing Machinery, 2020]. Here an author-retained receipt supports the operation it
describes. Independent replay and validation can add evidence under a new receipt. The records in this manuscript do not
carry an external artifact badge.
5.1 Replaying a recorded check
1. Start from the claim. Identify a run ID, its criterion, and the expected scope. For the axis-parity case in sec. 3, the
question is agreement of the filtered state probabilities under a fixed observation and action tape.
2. Locate the reviewed source revision and recover the named inputs. Verify the fixture digest. Record the runtime,
dependency versions, platform, and any seed or run parameters. A matching digest establishes byte identity for the file it
describes. Any required input without a recorded digest needs its own recovery and verification.
3. Execute the recorded command under the stated conditions. Preserve the output required to check the claim, including
intermediate results such as the canonical axis order and each backend’s posterior vector. Run the documented control
and retain its observation alongside the baseline.
4. Compare against the declared criterion. Record the maximum absolute error for the tape, tolerance, and result of the
deliberately swapped action slices. A changed solver or platform is an additional condition and belongs in a new record,
with the same criterion or an explained revision.
These steps reflect recommendations to retain exact tool versions, intermediates, and parameters and to link claims to
computational results [Sandve et al., 2013]. Some audits begin further downstream. In the FieldShifter example, rechecking
data hashes and recalculating a published statistic is a computation over the retained aggregate. Replaying the original
generation pipeline requires still earlier inputs. A receipt should name which operation was performed.
5.2 Rebuilding the library and paper
The catalogue stores prerequisite closure and digests for generated entry points and references. Release builds check the wheel
and exported archive layouts, and the metadata probes record client versions and returned skill IDs in disposable projects.
Discovery measures visibility of the installed assets. A follow-on trial of task completion should log what the harness actually
read, executed, and produced. Versioned artifact bundles facilitate these follow-on checks. RO-Crate provides a standard for
relating research artifacts and metadata [Soiland-Reyes et al., 2022]. The bundle here carries its own explicit JSON and digests,
which a future standards-based description could map to the relevant entities and relationships.
The manuscript builder checks source, claims drawn from the catalogue, and figure bindings, then renders the same Markdown
and bibliography to PDF and offline HTML with Template 5.0.0 [Friedman, 2026b]. The first five physical pages are verified.
The PDF and HTML retain figure descriptions. The skill inventory, run ledger, and retained learning fixture and observations
travel with the manuscript and can be read without an agent. For other worked cases, recover inputs from the recorded source
and verify their digests before replay. The render receipt records source and artifact identities, which supports an audit of
what the paper reports.
5.3 Availability and citation
The public project provides the instructions, generated catalog, and full run ledger. Use its manuscript build guide for the
renderer prerequisites. The bundle groups the PDF, offline HTML, figures, reference data and render-receipt.json. From
the bundle root, opening web/index.html keeps figures and supporting files available without a service. To cite a particular
edition, record the version and immutable archive identifier where supplied. The stable concept identifier, when available, leads
to the archive’s version family.
5.4 Archive identifiers
• This edition 10.5281/zenodo.25216384
• All editions 10.5281/zenodo.25216383
14

## Page 15

6 Validity and a prospective evaluation protocol
The evidence in sec. 4 supports verified properties of artifacts and particular procedures under recorded conditions. A useful
evaluation starts by defining the property that a measurement should represent. Construct validity work on language-model
benchmarks emphasizes the fit between a broad claim and the concrete tasks, criteria, and populations used to test it [Bean
et al., 2025]. The relevant constructs here include finding an eligible workflow, producing a correct scientific or engineering
output, and tracing that output to an appropriate source. A separate study could test whether readers learn to apply a
procedure to an unfamiliar problem.
6.1 Threats to interpretation
The public inventory reflects a specific version of upstream projects. A changed installation path, model schema, or permission
requirement can invalidate a procedure. Aliases are curatorial judgments, so retrieval can favor familiar project names or miss
a relevant workflow when the question uses different terminology. Profiles with retained checks are also a selected subset of the
catalogue. Their frequency and outcomes carry no sampling weights over future users, queries, platforms, or models. Release
qualification often uses small fixtures precisely because failures are interpretable at that scale.
A model, harness, and verifier can each introduce error. A model can copy the skill’s reported values into a result without
performing the calculation. A harness can load a file while omitting a needed reference or tool permission. A verifier can match
expected wording while missing a wrongly ordered state vector. Different controls address these failures. An independent
oracle should read task outputs, swapped labels should require the corresponding reindexing, and a planted normalization,
provenance, or permissions error should trigger a scored failure. Fixtures and scoring code should be authored separately from
the evaluated procedure where practical.
6.2 Proposed design
Question
Unit and comparison
Primary observations
Does retrieval select a usable task
profile?
One held-out request. Compare the
deterministic finder with a lexical
README baseline using the same
inventory.
Eligible top choice, recall of the
adjudicated routes, wrongful promotion
of reference evidence, and appropriate
abstention on underspecified requests
Does a skill improve scientific task
completion?
Matched runs on one task fixture with
the same model, harness, permissions,
and budget. Randomize access to the
reviewed skill within blocks.
Oracle-scored correctness, reproducible
artifact and provenance, recovery from a
planted input error, and tool or runtime
failures
Does a skill help learners transfer a
method?
One learner randomized to a guided or
documentation-only exercise with
matched time, then assessed without
assistance on a new fixture from a
held-out task family.
Correct answer, written justification,
time to verify, and confidence reported
separately
Can independently prepared
environments reproduce a result?
One run in each declared environment
with the same source, input identities,
criterion, and tolerance.
Verified input digests, output parity,
portability failures, and the stage at
which a run stops
Task families could cover model parsing, finite numerical inference, policy comparison, and provenance review. Partition them
by mechanism and source fixture before collecting results. Keep alternate phrasings of a single problem together. Predeclare
the criterion for each artifact, acceptable numeric tolerances, and a fixed rule for missing prerequisites or abandoned runs. In
the task completion comparison, include the upstream documentation in both arms when the question is the incremental value
of a skill. Record the model version, harness, context and tool budgets, installed assets, and seeds where the environment
supports them. An evaluator can judge outputs without seeing trial assignments whenever assignment has no visible effect on
the output format.
Estimate paired differences within fixtures and report absolute counts as well as uncertainty. Paired repetitions share a task
context, so resampling or modeling should respect task-family clustering. Outcomes such as abstention, unsupported claims,
dependency failures, and correct but irreproducible outputs should remain identifiable. Retain failed and unavailable attempts.
Document any sensitivity analysis over tolerances and verifier rules before generalizing a result across backends, harnesses,
15

## Page 16

learners, or repositories. These are proposed studies. The current release supplies auditable fixtures and records on which to
build their protocols.
For posterior calculation, an exact small model and an axis permutation exercise a known result and a specified failure. When
a procedure instead claims accurate inference for a class of simulated data, the evaluation design changes. For algorithms that
produce posterior draws, simulation-based calibration compares simulated parameter values with posterior rank distributions
under the joint prior and likelihood [Talts et al., 2020]. Specify the generative settings, number of trials, treatment of ties,
and diagnostic criteria before reporting calibration. A separate model-recovery design is needed to ask whether behavior
distinguishes competing generative mechanisms.
7 Structured inventory of the skill library
The inventory enumerates every distributed skill. The fields are projected from the validated package catalogue and run ledger.
Observable outputs are what the skill asks a user to produce or inspect. Retained checks are counted by their declared skill
owner. A count of zero means that this release has no check owned by that skill. It does not imply that the skill failed or that
no associated task profile has evidence. Profile evidence counts associated profiles by their own qualification. A profile can
appear under several skills, so adding these counts would double count it. A direct prerequisite is another skill that the export
will include. External inputs and tool requirements remain in the individual profiles and reference modules.
 Pack
 Skills
 References
 Skills with checks
 Checks
 Core
 27
 36
 22
 28
 Applications
 5
 6
 3
 4
 Research audit
 7
 7
 3
 3
 CogSec evidence
 4
 7
 3
 3
If you need to
Start with
Inspect before continuing
Check a model declaration or estimate a
belief
Core. Validate GNN, then select a
perception, policy or comparison
workflow.
Named arrays, declared axes and a
check scoped to the selected operation
Explain a simulated decision or
aggregation
Applications. Replay the recorded game,
control or federation scenario.
State or message chronology, accepted
choices and the resulting state or
aggregate
Recompute a reported result
Research audit. Trace the claim, recover
the fixture and select its audit.
Input identity, criterion, recomputed
result and interpretation limits
Judge what a source supports
CogSec evidence. Inspect the excerpt
and trace related accounts.
Support verdicts, shared origins and
unresolved scope changes
Each skill identifier links its executable instructions. Example routes link the reviewed destinations. The machine-readable
inventory supplies every available profile and owned check, including those beyond the named examples. Keep the routing
conditions attached when using a result from a shared profile.
Download the skill inventory in the same artifact bundle to compare tasks, prerequisites, source links, route qualifications, and
evidence records programmatically.
7.1 Core
7.1.1 Audit expected-free-energy terms
aii-audit-efe-terms
Task. Reconstruct a policy score from its signed expected-free-energy components and test an ablation without changing
predictions or the action set.
Required inputs. Frozen candidate actions and their predictions. Signed scoring equation and before-and-after component
values.
Observable output. Per-policy reconciliation with the documented score and a ranking change under a named ablation. An
16

## Page 17

explicit record of disabled, zero-valued and unavailable terms.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: audit-efe-terms-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.1.2 Audit finite policy coupling
aii-audit-policy-ensemble
Task. Check the independence baseline for a two-stream joint policy posterior by reconstructing its marginals and dependence
on the declared support.
Required inputs. Normalized joint policy table, two state-label orders and the coupling convention. A matched independent
comparison or zero-coupling specification.
Observable output. Joint and marginal probabilities with a measured departure from the product of marginals. Support
and independence caveats for the finite posterior.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: audit-policy-ensemble-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.1.3 Audit route evidence coverage
aii-audit-route-evidence
Task. Audit an Active Inference Skills task profile and check whether its bound receipts support the advertised route
qualification. Compare route IDs, exact revisions, runtimes and run outcomes without transferring evidence between adjacent
profiles.
Required inputs. Reviewed Skills catalogue edition and one or more exact route IDs. Requested runtime, operation and any
run IDs claimed in support.
Observable output. Route-by-route report with pinned source, runtime, bound run IDs and observed outcomes. Recomputed
qualification and the smallest evidence gap that affects the requested claim.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: skills-audit-route-evidence (reference).
References. 1. Skill-owned checks. 1 pass (route-revision-control).
7.1.4 Author a reusable Institute skill
aii-author-skill
Task. Turn an existing public Institute workflow into an installable agent skill, choose reference versus adaptation terms, or
validate a proposed manifest, prerequisite, source pin, and evidence claim.
Required inputs. One reusable task and observable output. Public source URL pinned to a reviewed revision. Existing
workflow, prerequisites, and path-level permissions.
Observable output. Skill manifest and workflow draft for review. Source and licensing decision. Reproducible check or
explicit reference qualification.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: skill-authoring-local (reference).
References. 1. Skill-owned checks. 1 pass (portable-author-control).
7.1.5 Check a Bayes normalizer
aii-check-bayes-normalizer
Task. Calculate the prior predictive probability of a categorical observation and test whether matching posteriors conceal a
change in evidence.
Required inputs. Named states with a normalized prior. A named cue and its conditional likelihood in each state.
Observable output. Prior predictive cue probability and a posterior over the same ordered states. An impossible-cue or
prior-mismatch diagnostic.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: check-bayes-normalizer-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
17

## Page 18

7.1.6 Check a finite categorical sequent
aii-check-categorical-sequent
Task. Interpret a categorical GNN sequent verdict for the declared arithmetic using a boundary counterexample and the
matching claim register.
Required inputs. Pinned sequent, typed carrier, premises and conclusion. Verdict, counterexample or named theorem for
the intended scope.
Observable output. Arithmetic- and model-scoped verdict with a checked witness or theorem locator. Separate dispositions
for a finite instance and a claim proved for a class of models.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: check-categorical-sequent-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.1.7 Check GNN belief routing
aii-check-gnn-belief-routing
Task. Validate a GNN router topology, independently reproduce its label-aligned weighted belief, and trace a delivery back to
the contributing evidence.
Required inputs. Pinned router and public topology and messages. Expected output axis, labels, and source weights.
Observable output. Independent aligned mixture and checked contributor IDs. A deterministic delivery digest and a
negative-input report.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 1 associated profiles pass. Examples: gnn-router-weighted-beliefs (pass).
References. 1. Skill-owned checks. 1 pass (gnn-router-thermometer-controls).
7.1.8 Check GNN roundtrip fidelity
aii-check-gnn-roundtrip-fidelity
Task. Check whether a pinned GNN connector preserves DOT graph structure and account for stage losses separately from
visual or byte fidelity.
Required inputs. Pinned connector and declared DOT capabilities. Original, styled, and malformed DOT fixtures.
Observable output. Fidelity and loss report with one verdict per comparison. Input digests and original CLI outcomes.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 1 associated profiles pass. Examples: gnn-connector-dot-roundtrip (pass).
References. 1. Skill-owned checks. 1 pass (gnn-dot-roundtrip-controls).
7.1.9 Check Institute repository readiness
aii-check-readiness
Task. Measure documentation, agent, repository metadata, and local gate readiness for a public Institute repository using the
organization standard.
Required inputs. Public repository identity and checkout path. Pinned readiness catalogue and evaluation date. Optional
public GitHub access for API criteria.
Observable output. Readiness report by criterion and tier. Gate verdict with failures, waivers, and unavailable checks.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 10 associated profiles pass. Examples: fep-formal-institute-audit (pass), repo-1263332613
(reference).
References. 1. Skill-owned checks. 1 pass (fep-formal-institute-readiness).
7.1.10 Check release and consumer compatibility
aii-check-release-compatibility
Task. Review a new GNN or Institute software release against an importing repo, find pin drift, and qualify compatible
consumer runtimes before recommending an update.
Required inputs. Producer candidate and consumer identities. Existing consumer pin or source-pair contract. Consumer
model fixtures and documented gates.
Observable output. Compatibility matrix with observed scope. Update recommendation with pass, fail, and unavailable
18

## Page 19

evidence.
Declared skill prerequisites. aii-validate-gnn.
Profile evidence. 0 of 6 associated profiles pass. Examples: aii-software-offline-inventory (reference), repo-
1270308046 (reference).
References. 1. Skill-owned checks. 1 pass (router-wheel-control).
7.1.11 Check a variational bound
aii-check-variational-bound
Task. Evaluate the discrete variational free-energy identity on fixed observations and test the gap above marginal surprisal.
Required inputs. Joint masses for the fixed observation. A normalized variational probability vector with explicit support.
Observable output. Free energy, marginal surprisal, divergence and the identity residual in one log base. Support mismatch
diagnostic.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: check-variational-bound-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.1.12 Choose a learning path
aii-choose-learning-path
Task. Choose an Active Inference course level, find a short beginner activity that needs no install, or plan a perception-to-action
study sequence for a learner, class, or reading group.
Required inputs. Learning goal and available time. Current mathematics and programming experience. Preferred format or
accessibility needs.
Observable output. Short lesson sequence with exact source links. Prerequisites and a learner checkpoint.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 12 associated profiles pass. Examples: start-gaussian-lab (pass), repo-1153031275 (reference).
References. 2. Skill-owned checks. 1 pass (learning-perception-transfer).
7.1.13 Compare inference results
aii-compare-inference
Task. Check whether a PyMDP round trip, RxInfer calculation, or another active inference implementation agrees with a
reference on the same declared model and observations.
Required inputs. Model and observations shared by the compared runs. Native runtime and parser version for each route.
Reference quantity and tolerance.
Observable output. Comparison table with input identity and tolerances. Scoped result for numerical agreement or
explanation of mismatch.
Declared skill prerequisites. aii-validate-gnn.
Profile evidence. 4 of 11 associated profiles pass. Examples: gnn-native-transition-axes (pass), pymdp-gnn-roundtrip
(pass).
References. 3. Skill-owned checks. 4 pass (gnn-transition-axis-parity, pymdp-gnn-belief-parity).
7.1.14 Run a discrete perception model
aii-discrete-perception
Task. Use the Step-by-Step shaded-disc lesson to calculate a categorical Bayes update, change one observation in a model
copy, and explain the trace difference.
Required inputs. Basic conditional probability. Step-by-Step source checkout. Python 3.14 and uv for the native exercise.
Observable output. Hand-calculated prior-times-likelihood update. Strict validation result and baseline versus edited-model
trace.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 8 associated profiles pass. Examples: step-by-step-shaded-disc (pass), gnn-models-bistable-re
ference (reference).
References. 1. Skill-owned checks. 1 pass (step-by-step-shaded-disc).
19

## Page 20

7.1.15 Explain policy selection and exploration
aii-explain-policy-selection
Task. Teach or work a College 101 exercise on expected free energy, exploration versus exploitation, policy precision, or how
posterior policy probabilities determine action probabilities.
Required inputs. A categorical belief update and familiarity with the exponential function. Outcome preferences and
predictive distributions for each policy. A declared expected free-energy cost convention and precision.
Observable output. Policy comparison with a scope and sign convention. Normalized action or policy probabilities.
Explanation of the value of an informative observation.
Declared skill prerequisites. aii-discrete-perception.
Profile evidence. 2 of 2 associated profiles pass. Examples: courses-college-101-action (pass), step-by-step-policy-
precision (pass).
References. 2. Skill-owned checks. 3 pass (college101-policy-selection, college101-worksheet-merged).
7.1.16 Explain Gaussian perception and precision
aii-gaussian-perception
Task. Compute and explain a Gaussian Bayesian percept, compare prior and sensory precision, or distinguish surprisal from
variational free energy in the START lab.
Required inputs. Basic means and variances. START Gaussian perception fixture or explicitly specified Gaussian inputs.
Observable output. Hand calculation and simulator comparison. Explanation of surprise and free-energy change.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 2 associated profiles pass. Examples: start-gaussian-lab (pass), repo-934362023 (reference).
References. 1. Skill-owned checks. 1 pass (start-gaussian).
7.1.17 Inspect an active inference language-model trace
aii-inspect-language-trace
Task. Run the offline AILM demo or connected language runtime and interpret trace events, local predictions, and out-of-
vocabulary handling.
Required inputs. AILM source checkout and documented environment. Synthetic text or structured observations.
Observable output. Local trace showing prior, prediction, observation, and posterior. Interpretation of coverage and any
unmeasured scores.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 3 associated profiles pass. Examples: ailm-offline-g2p (pass), ailm-connected-trace (reference).
References. 2. Skill-owned checks. 1 pass (ailm-public-quickstart).
7.1.18 Plan a repository skill bundle
aii-plan-repository-skill-bundle
Task. Select and preview the skill bundle for an exact public Institute repository. Inspect task profiles, prerequisite closure,
export layout and managed-file conflicts before staging an installation.
Required inputs. Canonical public Institute repository in OWNER/REPO form. Reviewed Skills catalogue edition, target
client and destination directory.
Observable output. Direct skills, required prerequisite skills and route qualifications for the named repository. Per-path
export status and a verified staged bundle or documented conflicts.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: skills-plan-repository-bundle (reference).
References. 1. Skill-owned checks. 1 pass (repository-preview-control).
7.1.19 Qualify GNN native execution
aii-qualify-gnn-native-execution
Task. Bind an original two-state GNN model record to a native worker admission plan, then verify optional local execution
against an independent posterior.
Required inputs. Pinned Linux gnn-models and gnn-execute installations. Original model, record, catalog bytes and
observation. Approved compatible local worker for execution.
20

## Page 21

Observable output. Plan bound to input identities and backend. Native receipt and analytic comparison when the worker
actually runs.
Declared skill prerequisites. aii-validate-gnn-model-record.
Profile evidence. 1 of 1 associated profiles pass. Examples: gnn-execute-two-state-admission (pass).
References. 1. Skill-owned checks. 1 pass (gnn-two-state-admission-controls).
7.1.20 Qualify a learning exercise
aii-qualify-learning-exercise
Task. Review a synthetic active inference exercise, its stated objective, and answer key. Independently calculate the worked
values, verify tolerance and scoring criteria, and report fixture validity separately from learner outcomes.
Required inputs. Versioned exercise, objective, synthetic fixture and authored answer key. Scoring criteria, units and
tolerance declared for the exercise.
Observable output. Independently calculated values, comparison with the answer key, and a verdict on arithmetic and
exercise scope. Separate report of observable checkpoints and any unmeasured outcomes.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: skills-qualify-learning-exercise (reference).
References. 1. Skill-owned checks. 1 pass (sequential-learning-control).
7.1.21 Reproduce a research artifact
aii-reproduce-artifact
Task. Verify a public artifact against an archive or rerun a source-bound scientific build to reproduce a figure, manuscript, or
numerical output.
Required inputs. Target artifact and edition. Exact source revisions and documented build profile. Checksums, inputs, and
any archived witnesses.
Observable output. Artifact comparison and source-bound run record. Separate verdicts for integrity, numerical replay, and
rendering checks.
Declared skill prerequisites. aii-trace-research-claim.
Profile evidence. 5 of 27 associated profiles pass. Examples: fep-formal-catalogue (pass), power-reference-fast (pass).
References. 4. Skill-owned checks. 2 pass (fep-formal-catalogue, power-reference-example).
7.1.22 Review a GNN structural trace
aii-review-gnn-structural-trace
Task. Inspect a GNN coordinator’s structural trace and cross-check offline delivery lineage and report metadata before sharing
scope-limited provenance.
Required inputs. Pinned coordinator and local journal or public synthetic trace. Pinned offline trace visualizer and a fresh
output directory.
Observable output. Trace summary by tick and delivery plus contributor and digest checks. Scoped report and sharing
decision for exposed metadata.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 2 associated profiles pass. Examples: gnn-viz-structural-trace-report (pass), gnn-orchestrate
-structural-trace (reference).
References. 1. Skill-owned checks. 1 pass (gnn-viz-beacon-trace-controls).
7.1.23 Run public Active Computeference examples
aii-run-computeference
Task. Install the public Active Computeference release, validate its bundled GNN models, or run its pure analytic Bayesian
examples on offline inputs.
Required inputs. Python 3.13 or later. Checksum-verified public software distribution. Bundled model or synthetic analytic
input.
Observable output. Model validation status and software identity. Computed analytic posterior and scope.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 2 associated profiles pass. Examples: computeference-host-only (pass), repo-1492649195
21

## Page 22

(reference).
References. 2. Skill-owned checks. 1 pass (computeference-public-quickstart).
7.1.24 Run a spatial active inference example
aii-run-spatial-inference
Task. Index a public or synthetic location with H3, run a categorical GEO-INFER belief update, or inspect a spatial free-energy
decomposition.
Required inputs. GEO-INFER source checkout and locked environment. Public or synthetic WGS84 coordinates. Categorical
observation and action labels.
Observable output. H3 cell record with beliefs and proposed action. Free-energy decomposition and native check status.
Declared skill prerequisites. aii-discrete-perception.
Profile evidence. 1 of 4 associated profiles pass. Examples: geo-h3-free-energy (pass), geo-gnn-interoperability
(reference).
References. 1. Skill-owned checks. 1 pass (geo-public-quickstart).
7.1.25 Trace a research claim to its evidence
aii-trace-research-claim
Task. Audit a quantitative claim, theorem, figure, or reported count by following it from a versioned paper to its supporting
data, code, declaration, or primary source.
Required inputs. Exact claim text or figure identifier. Public manuscript edition and supporting source.
Observable output. Versioned source-to-claim evidence trail. Assessment of support, scope, and unresolved links.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 22 associated profiles pass. Examples: aii-config-pinned-source-profile (reference), aii-evide
nce-offline-impact-index (reference).
References. 1. Skill-owned checks. 1 pass (attribution-count-control).
7.1.26 Validate a GNN model
aii-validate-gnn
Task. Strictly validate or type-check a Generalized Notation Notation model, resolve model-kind and parser-version mismatches,
or distinguish validation from backend execution.
Required inputs. GNN document or exemplar and model kind. Owning repository and consumer parser pin if applicable.
Observable output. Strict parser and type-check diagnostics. Source and runtime record with separate backend execution
status.
Declared skill prerequisites. None from this library.
Profile evidence. 1 of 8 associated profiles pass. Examples: gnn-strict-parser (pass), geo-gnn-interoperability
(reference).
References. 1. Skill-owned checks. 1 pass (gnn-strict-validation).
7.1.27 Validate a GNN model record
aii-validate-gnn-model-record
Task. Check the GNN model-record JSON product at a pinned reader revision. Verify the source digest, packaged schema
when advertised, readability, compliance, type checking, and extraction metadata.
Required inputs. A pinned GNN source checkout or installed distribution and its declared capabilities. The original model
bytes and an intended downstream operation. A compliant fixture, an incomplete fixture, and a deliberately missing path for a
qualification run.
Observable output. JSON record or structured read error with the exact CLI exit status. Independent digest, parse and
gate outcomes, and evidence for required extraction fields. Reader identity, source revision, and packaged schema availability.
Declared skill prerequisites. aii-validate-gnn.
Profile evidence. 2 of 6 associated profiles pass. Examples: gnn-model-record-contract (pass), gnn-execute-two-state
-admission (pass).
References. 1. Skill-owned checks. 1 pass (gnn-model-record-installed-wheel).
22

## Page 23

7.2 Applications
7.2.1 Audit a simulated game decision
aii-audit-game-decisions
Task. Explain why a simulated chess or card agent chose a legal action. Inspect expected free energy, replay a seeded episode,
or compare policies on matched deals.
Required inputs. Pinned public Chessference or Cardference source checkout. Offline FEN position or seeded Kuhn deal.
The source project’s locked Python environment.
Observable output. Legal action trace, policy probabilities, and model-specific score terms. A replay-verified terminal state
or a matched-deal comparison with scope.
Declared skill prerequisites. aii-discrete-perception.
Profile evidence. 2 of 2 associated profiles pass. Examples: cardference-kuhn-replay (pass), chess-fixed-fen (pass).
References. 2. Skill-owned checks. 2 pass (card-replay, chess-decision).
7.2.2 Audit a fixture waypoint trace
aii-audit-waypoint-trace
Task. Trace a synthetic waypoint result through its fixture observations, chosen actions and stopping condition using local
records.
Required inputs. One retained fixture lane, seed, manifest and ordered synthetic events. Expected terminal event and links
from actions to consumed observations.
Observable output. Event lineage with missing, repeated and out-of-order records identified. A claim scoped to the fixture
lane and retained states.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: audit-waypoint-trace-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.2.3 Plan a seeded policy power replay
aii-plan-policy-power-replay
Task. Plan a bounded active-inference power simulation and verify that the reported decision rate uses the intended independent
repetitions and success rule.
Required inputs. Study profile, policies, root seed, repetitions and fixed horizon. Predeclared success rule and one terminal
report per repeat.
Observable output. Replay plan and policy-wise decision counts with denominators and missingness. A report of design
changes that would invalidate the comparison.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: plan-policy-power-replay-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.2.4 Replay federated belief aggregation
aii-replay-federated-beliefs
Task. Compare categorical belief aggregation in Active Fedference and verify agreement across direct, local process, and
loopback round adapters with an offline replay receipt.
Required inputs. Pinned public Active Fedference source checkout and default locked environment. Categorical belief vectors
with shared support. New local output directory.
Observable output. Consensus vectors and effective weight diagnostics. Replay integrity result with solver status and
transport scope.
Declared skill prerequisites. aii-gaussian-perception.
Profile evidence. 1 of 1 associated profiles pass. Examples: fedference-local-boundaries (pass).
References. 1. Skill-owned checks. 1 pass (fedference).
7.2.5 Run a seeded ecological control walkthrough
aii-run-ecological-control
Task. Execute Biofirm’s offline synthetic ecological control notebook and explain how observations, inferred state, and actions
23

## Page 24

relate over a short trajectory.
Required inputs. Pinned public Biofirm source, notebook, and locked development environment. Packaged configuration
and declared deterministic seed.
Observable output. A short trajectory with simulation step and record counts. An explanation of the observed input, state
estimate, and control action.
Declared skill prerequisites. aii-discrete-perception.
Profile evidence. 1 of 1 associated profiles pass. Examples: biofirm-synthetic-notebook (pass).
References. 1. Skill-owned checks. 1 pass (ecological-control).
7.3 Research audit
7.3.1 Audit FieldShifter’s public aggregate evidence
aii-audit-field-transfer
Task. Verify the FieldShifter Zenodo deposit and recalculate ordered-pair coverage, stage completion, or draft length summaries
from the public numerical evidence.
Required inputs. Exact downloaded FieldShifter study archive from the versioned Zenodo record. Archive digest and
declared matrix source revision.
Observable output. Verified matrix binding and expected unique-pair counts. One recalculated aggregate with its analysis
population and scope.
Declared skill prerequisites. aii-reproduce-artifact.
Profile evidence. 1 of 1 associated profiles pass. Examples: fieldshifter-public-matrix (pass).
References. 1. Skill-owned checks. 1 pass (field-aggregate).
7.3.2 Audit a figure derivation
aii-audit-figure-derivation
Task. Verify that a rendered figure, plotted table and specification are bound to the same trusted numerical inputs and
generation manifest.
Required inputs. Figure, plotted values, figure specification and build manifest. Original pinned input and declared units
and axes.
Observable output. Verification table for input, data, figure and specification identities. An explicit numerical or
interpretation check only for the quantities tested.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: audit-figure-derivation-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.3.3 Audit a nanopublication and its evidence score
aii-audit-nanopublications
Task. Trace Active Inference Meta-Analysis assertions to a scholarly identifier and attribution, inspect RDF provenance
graphs, and reproduce citation-weighted hypothesis scores.
Required inputs. Pinned public meta-analysis source checkout and retained nanopublication ledger. A selected DOI-linked
assertion and offline scoring fixtures.
Observable output. Assertion identifier with source and extraction attribution. RDF graph inventory, assertion counts, and
independently calculated score.
Declared skill prerequisites. aii-trace-research-claim.
Profile evidence. 1 of 1 associated profiles pass. Examples: metaanalysis-nanopublication (pass).
References. 1. Skill-owned checks. 1 pass (nanopublication).
7.3.4 Check a finite evolutionary model
aii-check-finite-evolution
Task. Independently check FEP Evolution’s finite-population transition probabilities and selection-mutation expectations.
Trace the scope of the corresponding mathematical and Lean evidence.
Required inputs. Pinned FEP Evolution source checkout and lockfile. Population size, growth rates, type order, and
mutation convention. Pinned Lean and Mathlib only for a separate formal run.
24

## Page 25

Observable output. Exact or tolerance-bounded probability and moment checks. Separate numerical and formal evidence
with declared assumptions.
Declared skill prerequisites. aii-compare-inference.
Profile evidence. 1 of 1 associated profiles pass. Examples: fep-finite-population (pass).
References. 1. Skill-owned checks. 1 pass (finite-evolution).
7.3.5 Index evidence change impact
aii-index-evidence-impact
Task. Identify the claims and derived artefacts that require review after a source changes, following declared necessary
dependency links.
Required inputs. Versioned claim IDs, dependency types and the changed IDs. Pinned claim index input and its scope.
Observable output. Changed records and necessary dependents with review paths. A separate accounting for context
citations and unresolved references.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: index-evidence-impact-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.3.6 Preflight a mathematical edition
aii-preflight-mathematical-edition
Task. Check a prepared mathematical edition for duplicate labels, missing references, and unresolved targets before rendering.
Required inputs. Trusted manuscript sources in edition order and the label convention. Reference index and declared scope
of required labels.
Observable output. A source-location index for statements, valid references and edition blockers. Separate record of omitted
render, proof and bibliography checks.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: preflight-mathematical-edition-worked-procedure
(reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.3.7 Verify pinned claim sources
aii-verify-pinned-sources
Task. Verify that public source pins resolve to the exact byte digests declared for an auditable claim, with local immutable
Git objects.
Required inputs. Claim-to-source map with repository identity, full commit, path and SHA-256. Local Git object stores
that contain the public commits.
Observable output. Per-source object resolution and digest disposition. An unresolved mapping list for missing objects or
mismatches.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: verify-pinned-sources-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
7.4 CogSec evidence
7.4.1 Audit citation integrity
aii-cogsec-citation-integrity
Task. Audit whether a citation supports a sentence by comparing its wording, quantities, scope, and attribution with supplied
public excerpts. Use for manuscript edits, quote checking, and numerical citation review.
Required inputs. Cited sentence and reference details. Relevant public passages or table excerpts supplied as text.
Observable output. One finding per assertion with a support status. A scoped revision or request for specific missing text.
Declared skill prerequisites. None from this library.
Profile evidence. No associated task profile.
References. 2. Skill-owned checks. 1 pass (maze-weight-control).
25

## Page 26

7.4.2 Trace claim provenance
aii-cogsec-claim-provenance
Task. Trace a public claim through supplied dated excerpts and identify its earliest observed source, changes in wording, and
independent or shared evidence. Use for repeated research findings and claims of replication.
Required inputs. Precise claim. Dated public excerpts with the relevant source links or attribution text.
Observable output. Provenance chain with explicit, inferred, and missing links. Verdict bounded by the supplied evidence.
Declared skill prerequisites. None from this library.
Profile evidence. No associated task profile.
References. 2. Skill-owned checks. 1 pass (source-stream-control).
7.4.3 Assess source credibility
aii-cogsec-source-credibility
Task. Assess a public source’s reliability and the strength of its specific claim as separate judgments using supplied excerpts.
Use when evaluating publication evidence, research claims, or apparently corroborating sources.
Required inputs. Precise claim and supplied public excerpts. Source identity, date, and relationship to evidence if available.
Observable output. Separate source-reliability and claim-support judgments. Decisive evidence and actionable evidence
gaps.
Declared skill prerequisites. None from this library.
Profile evidence. No associated task profile.
References. 2. Skill-owned checks. 1 pass (setup-outcome-control).
7.4.4 Verify a release version DOI
aii-verify-version-doi
Task. Verify that a public version DOI resolves to one identified release whose archived file bytes match its manifest.
Required inputs. Exact intended release version, revision and expected asset inventory. Public DOI landing record and
read-only access to archived files.
Observable output. Version DOI, concept DOI when available, record ID, metadata match and file-digest comparison. A
disposition for reserved, mismatched or unverifiable records.
Declared skill prerequisites. None from this library.
Profile evidence. 0 of 1 associated profiles pass. Examples: verify-version-doi-worked-procedure (reference).
References. 1. Skill-owned checks. No skill-owned check in the ledger.
8 References
PROV-O: The PROV ontology.  World Wide Web Consortium Recommendation, 2013.  URL https://www.w3.org/TR/prov-o/.
Active Inference Institute.  Generalized notation notation.  Public source repository, a.  URL https://github.com/ActiveInferen
ceInstitute/Generalized_Notation_Notation.
Active Inference Institute.  AII agent readiness standard and public ledger.  Public repository standards, b.  URL https:
//github.com/ActiveInferenceInstitute/.github/tree/main/standards.
Agent Skills contributors.  Agent skills specification.  Open format specification.  URL https://agentskills.io/specification.
Association for Computing Machinery.  Artifact review and badging, version 1.1.  Publication policy, 2020.  URL https:
//www.acm.org/publications/policies/artifact-review-and-badging-current.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries.  RxInfer: A Julia package for reactive real-time Bayesian inference.
Journal of Open Source Software, 8(84):5161, 2023.  doi: 10.21105/joss.05161.
Andrew M. Bean, Ryan Othniel Kearns, Angelika Romanou, et al.  Measuring what matters: Construct validity in large language
model benchmarks.  In Advances in Neural Information Processing Systems, volume 38, 2025.  doi: 10.52202/085713-0590.
URL https://papers.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and
_Benchmarks_Track.html.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston.  Active inference on
discrete state-spaces: A synthesis.  Journal of Mathematical Psychology, 99:102447, 2020.  doi: 10.1016/j.jmp.2020.102447.
26

## Page 27

Bert de Vries and Karl J. Friston.  A factor graph description of deep temporal active inference.  Frontiers in Computational
Neuroscience, 11:95, 2017.  doi: 10.3389/fncom.2017.00095.
docxology.  CogSec Evidence.  Apache-2.0 skill pack, 2026.  URL https://github.com/docxology/CogSecSkills/tree/e0cc0cc811b
9123daeced207217a461dc5d19e53/plugins/cogsec-evidence.
Daniel Ari Friedman.  CogSecSkills: Multiharness agentic skills for cognitive security.  Software archive, 2026a.  URL
https://github.com/docxology/CogSecSkills.
Daniel Ari Friedman.  Research project template, version 5.0.0.  Public software release, 2026b.  URL https://github.com/docxo
logy/template/releases/tag/v5.0.0.
Karl J. Friston, Thomas FitzGerald, Francesco Rigoli, Philipp Schwartenbeck, and Giovanni Pezzulo.  Active inference: A
process theory.  Neural Computation, 29(1):1–49, 2017.  doi: 10.1162/NECO_a_00912.
Paul Groth, Andrew Gibson, and Jan Velterop.  The anatomy of a nanopublication.  Information Services & Use, 30:51–56,
2010.  doi: 10.3233/ISU-2010-0613.
Tingxu Han, Yi Zhang, Wei Song, Chunrong Fang, Zhenyu Chen, Youcheng Sun, and Lijie Hu.  SWE-Skills-Bench: Do
agent skills actually help in real-world software engineering?  arXiv preprint 2603.15401, version 2, 2026.  URL https:
//arxiv.org/abs/2603.15401v2.
Conor Heins, Beren Millidge, Daphne Demekas, Brennan Klein, Karl Friston, Iain D. Couzin, and Alexander Tschantz.  pymdp:
A Python library for active inference in discrete state spaces.  Journal of Open Source Software, 7(73):4098, 2022.  doi:
10.21105/joss.04098.
Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra.  Planning and acting in partially observable stochastic
domains.  Artificial Intelligence, 101(1–2):99–134, 1998.  doi: 10.1016/S0004-3702(98)00023-X.
Xiangyi Li, Yimin Liu, Wenbo Chen, et al.  SkillsBench: Benchmarking how well agent skills work across diverse tasks.  arXiv
preprint 2602.12670, version 4, 2026.  URL https://arxiv.org/abs/2602.12670v4.
Beren Millidge, Alexander Tschantz, and Christopher L. Buckley.  Whence the expected free energy?  Neural Computation, 33
(2):447–482, 2021.  doi: 10.1162/neco_a_01354.
National Academies of Sciences, Engineering, and Medicine.  Reproducibility and Replicability in Science.  The National
Academies Press, 2019.  doi: 10.17226/25303.
Thomas Parr, Giovanni Pezzulo, and Karl J. Friston.  Active Inference: The Free Energy Principle in Mind, Brain, and
Behavior.  MIT Press, 2022.  doi: 10.7551/mitpress/12441.001.0001.
Roger D. Peng.  Reproducible research in computational science.  Science, 334(6060):1226–1227, 2011.  doi: 10.1126/science.121
3847.
Geir Kjetil Sandve, Anton Nekrutenko, James Taylor, and Eivind Hovig.  Ten simple rules for reproducible computational
research.  PLOS Computational Biology, 9(10):e1003285, 2013.  doi: 10.1371/journal.pcbi.1003285.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group.  Software citation
principles.  PeerJ Computer Science, 2:e86, 2016.  doi: 10.7717/peerj-cs.86.
Ryan Smith, Karl J. Friston, and Christopher J. Whyte.  A step-by-step tutorial on active inference and its application to
empirical data.  Journal of Mathematical Psychology, 107:102632, 2022.  doi: 10.1016/j.jmp.2021.102632.
Jakub Smékal and Daniel Ari Friedman.  Generalized notation notation for active inference models.  Active Inference Journal
manuscript, version 1, 2023.
Stian Soiland-Reyes, Peter Sefton, Mercè Crosas, Leyla Jael Castro, Frederik Coppens, José M. Fernández, Daniel Garijo, Björn
Grüning, Marco La Rosa, Simone Leo, Eoghan Ó Carragáin, Marc Portier, Ana Trisovic, RO-Crate Community, Paul Groth,
and Carole Goble.  Packaging research artefacts with RO-Crate.  Data Science, 5(2):97–138, 2022.  doi: 10.3233/DS-210053.
Sean Talts, Michael Betancourt, Daniel Simpson, Aki Vehtari, and Andrew Gelman.  Validating Bayesian inference algorithms
with simulation-based calibration.  arXiv preprint 1804.06788, version 2, 2020.  URL https://arxiv.org/abs/1804.06788v2.
Thijs W. van de Laar and Bert de Vries.  Simulating active inference processes by message passing.  Frontiers in Robotics and
AI, 6:20, 2019.  doi: 10.3389/frobt.2019.00020.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, et al.  The FAIR guiding principles for scientific data
management and stewardship.  Scientific Data, 3:160018, 2016.  doi: 10.1038/sdata.2016.18.
27

## Page 28

Sean R. Wilkinson, Meznah Aloqalaa, Khalid Belhajjame, et al.  Applying the FAIR principles to computational workflows.
Scientific Data, 12:328, 2025.  doi: 10.1038/s41597-025-04451-9.
Robert C. Wilson and Anne G. E. Collins.  Ten simple rules for the computational modeling of behavioral data.  eLife, 8:e49547,
2019.  doi: 10.7554/eLife.49547.
28
