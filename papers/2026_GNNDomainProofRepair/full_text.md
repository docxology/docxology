# Full Text: Stale diagnostics and dependency-aware maintenance of Lean proofs

> Extracted from `gnn-domain-proof-repair.pdf`

---

## Page 1

Stale diagnostics and dependency-aware
maintenance of Lean proofs
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247851

## Page 2

1
Checks across matched problems
Figure 1: The diagnostic policy completed the matched repair set with fewer candidate checks.

## Page 3

2
Checks saved by failure class
Figure 2: The reduction in checks is concentrated in name failures.
2

## Page 4

3
Repairs within each policy budget
Figure 3: Both policies repaired every problem by the third check, and the diagnostic policy reached that total after
two.
3

## Page 5

4
Repeated absent-premise checks
Figure 4: The retrieval policy repeated an already observed unknown-name diagnostic on the same dependency.
4

## Page 6

Contents
1
Checks across matched problems
1
2
Checks saved by failure class
2
3
Repairs within each policy budget
3
4
Repeated absent-premise checks
4
5
Abstract
7
6
Introduction
7
6.1
Local diagnostic provenance and transitive verification . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
Methods
8
7.1
Provenance and bounded diagnosis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Frozen cases and visibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.3
Decisions and cost
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.4
Verification and scoring
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Checker ceiling sensitivity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.6
Rank and information controls
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.7
What is a second measurement worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.8
Environment mismatch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.9
Diagnostics verified before replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.10 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8
Results
11
8.1
Scope-aware dispatch on held-out menus . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8.2
How much did rank matter? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.3
Optional sensing control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
What each diagnostic stream contributes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.5
A stale initial message can harm a short search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9
Interpretation of the original control
14
10 Two linked experiments
15
10.1 Stale diagnostic probes and justified abstention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10.2 Dependency-aware maintenance of cached proof receipts . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
11 Independent validation
18
11.1 Study I. Stale probes and repair abstention
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
11.2 Study II. Transitive proof maintenance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
12 Prospective replication and sensitivity
19
12.1 Stale probes and repair abstention
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
12.2 Transitive proof maintenance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
13 Exploratory sensitivity of the comparisons
20
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
13.2 Audited repair yield
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
13.3 Recheck cost saved . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
5

## Page 7

13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.6 Separating useful diagnostics from cheap abstention
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
14 Reproduction and interpretation
22
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.6 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.7 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.8 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
6

## Page 8

5
Abstract
A proof maintainer can waste time by trying a repair suggested for a different goal or by checking declarations
unaffected by an edit. We examined the costs of both mistakes in separate models of diagnostic scope and dependency-
directed rechecking. In a preregistered replication with 512 fresh synthetic pairs per study, scoped diagnostic probes
gained 0.3668 audited repair units per stressed task (paired standard error 0.01143). Following indirect dependencies
saved 0.163 penalized cost units per proof (0.01075). A larger attempt budget narrowed the advantage of scoped
probes. Restoring omitted links reduced the advantage of the dependency policy. These gains depend on the assigned
cost of deferred work and invalid reuse. Establishing safe reuse on an actual library requires comparison with clean
builds after real edits.
6
Introduction
A proof checker’s observation has a scope. For a bounded scheduler, a cached missing-name message can be useful
only if it describes the candidate’s current environment. We test this with authentic Lean diagnostics and explicit
provenance, then separate the benefit of filtering from the benefit of spending work on a current-scope probe. Accepted
repairs still require an audited check of the exact frozen goal.
A broken proof can produce a useful diagnostic before any repair has been attempted. If the compiler says that a
referenced premise is absent, several apparently different candidate applications may already share the same blocker.
A checker budget spent on all of them has less value than the candidate count suggests. This creates a sequential
decision problem even when the candidate inventory is fixed.
LeanDojo provides programmatic interaction with Lean and premise annotations for retrieval-augmented proving
[Yang et al., 2023]. APRIL studies supervised repair and diagnosis from compiler feedback using a large corpus of
generated failures [Wang et al., 2026]. We examine a narrower decision in that setting. Given an existing goal and
a fixed candidate list, which candidate should be dispatched to the verifier next? We hold the candidate generator
constant and use a source-controlled model to relate hidden mutation class, observed compiler messages, decisions
and consumed checks.
The underlying issue is shared evidence. Two proposals can be distinct expressions with the same unavailable head
constant. The first diagnostic about that constant applies to both within a frozen environment. In contrast, a type
mismatch for a particular application can coexist with a valid application of the same constant. The distinction
motivates a policy that changes its rank only for unknown names. We compare that policy with retrieval order on
specific fixtures where the mechanism can be inspected directly.
We ask whether the diagnostic policy can preserve kernel-accepted repairs under a matched check budget and whether
any difference in calls is localized to the failure mode the policy targets. An eight-check aggregate can conceal an
advantage under a tighter ceiling. We therefore replay smaller call limits on the same fixtures and distinguish one-
policy repairs from cases both policies miss. The working candidate is ranked last in every inventory. We therefore
separate the consequence of this unfavorable retrieval order from the value of the initial diagnostic by enumerating
rank permutations within each case.
Kernel acceptance and diagnostic utility are outputs of different computations. Lean’s extensible elaboration and
small trusted kernel support checking a term against a declared target independently of the heuristic that selected it
[de Moura and Ullrich, 2021]. LeanDojo restricts premise retrieval to accessible definitions [Yang et al., 2023]. Our
experiment keeps retrieval fixed and asks whether a failure can locally demote a shared dependency after the list
already exists. We distinguish the information from the broken original from the feedback generated by checking
candidates.
An available name depends on the verification environment. We test this premise by injecting a real diagnostic
generated under a changed namespace and keeping the candidate checks frozen. The comparison identifies whether
stale evidence can make the policy worse than withholding the initial message.
6.1
Local diagnostic provenance and transitive verification
Lean’s separation between elaboration and kernel checking makes it possible to study candidate dispatch while
holding the target and verifier fixed [de Moura and Ullrich, 2021]. LeanDojo’s retrieval setup likewise emphasizes
which definitions are accessible in the current environment [Yang et al., 2023]. The first experiment uses archived
and current messages from the authored Lean packet. It compares a cache-directed policy with a scope-aware policy
7

## Page 9

that can spend work on a new lookup or stop when current evidence excludes every candidate. Net utility favors the
scope-aware policy in the recorded replays. The effect can combine avoidance of misleading old messages with lower
work on empty menus. Alternative dispatch and stopping ablations would identify their separate contributions.
The maintenance experiment shifts from dispatch at a single goal to verification across a synthetic dependency graph.
Propagating the visible manifest through all descendants reduces observed residual invalidity and mean ledger loss
relative to direct invalidation. Its gain depends on the simulated frequency with which compatible or incompatible
edits propagate and on the assumption that a queued proof can be cleared. The term audits are separate from this
graph simulation. A discriminating evaluation would build both sides of pinned repository revisions, capture exact
imports and elapsed check time, and replay four policies crossing current-scope lookup with transitive scheduling.
Full rebuilds and independent labels for repair feasibility would distinguish unnecessary rechecks, missing manifest
entries, and wasted dispatches.
6.2
Two questions for independent validation
How do scope checks and abstention affect repair when a cached diagnostic is stale? Does following declared depen-
dencies reduce invalid cached proofs after revisions? Each question has its own observation process, score, recovery
endpoint and independent generator. The original control provides a separate point of reference.
7
Methods
7.1
Provenance and bounded diagnosis
The extended experiment pre-audits the authored candidate list and an alternative valid expression for each of six
goals. The existing loader verifies the fixed corpus and compiler revision. Each candidate audit runs the exact goal
in the pinned Lean harness. Scope binds the compiler revision, module bytes and goal. Term identity is separate
from scope.
An older-scope diagnostic for each rename case is generated by wrapping that module in an extra
namespace and checking the unchanged valid expression. Its scope digest is intentionally different. Each scope is
length-delimited before hashing.
The development worlds draw from module A and retain one known valid term per menu. The held-out worlds
draw from the separately authored module B and assign each menu zero, one or two audited valid alternatives
before shuffling it. In rename worlds, a seeded arm can replace the initial diagnostic with the older-scope diagnostic.
Independently addressed draws can interrupt a candidate check. Interruption consumes its charge and supplies no
proof. The audit packet is cached once per process. Replay exposes an audit only for a charged completed check. The
cheap existence probe queries a frozen dependency table derived from the same packet and supplies a current-scope
observation. Its unit cost and interruptions are model inputs rather than measured compiler latency.
Every scheduler has five work units and at most two proof checks. A check costs two units. The full scope-aware
scheduler can spend one unit to probe a qualified head shared by at least two remaining candidates. The probe cannot
accept a repair. We compare rank-only, unfiltered diagnostic demotion, scope filtering alone, and scope filtering with
probes and abstention on known-absent menus. For candidate 𝑐, the replay gate requires
Accept(𝑐) = CompletedCheck(𝑐) ∧ScopeMatch(𝑐) ∧TermMatch(𝑐)
∧KernelSuccess(𝑐) ∧EmptyAxiomAudit(𝑐).
(1)
In eq. 1, the receipt identifies the candidate and the exact term. A probe result does not serve as a receipt. Primary
scores are audited repairs within both caps. The secondary measure is work to acceptance, with six assigned to
an unresolved world. We compare paired differences across development seeds 1000–1063 and held-out seeds 50000–
50127.
Proposition 1 (Current-scope evidence and audited acceptance). Filtering only foreign-scope marks returns
the stable dispatch with those marks masked. An accepting trace contains an exact current-scope verified receipt
with the required term identity and an empty axiom list.
The Lean proof of Proposition 1 treats equality of declared identities and verifies the dispatch and acceptance rules.
It does not prove that hashes are injective or replace the compiler check.
8

## Page 10

7.2
Frozen cases and visibility
Two core-only Lean modules each supply an absent-name case, a type mismatch, and a reversed application. Targets
are propositional sequents written as Lean theorem headers. The same environment checks the retained original, the
controlled mutation, and every candidate. For example, one missing-name case has target (p q : Prop) (h : p)
: Or p q. An application of an absent head name produces the first diagnosis. Two ranked candidates retain that
head name, and a third uses the declared introduction lemma.
The evaluator reads the inputs for the selected problem and keeps the original term, mutation and candidate expres-
sions private. Policies receive only the goal header, candidate IDs with dependency labels and signature summaries,
observations, consumed and remaining calls, and elapsed wall time. The candidate labels are supplied by the fixture
inventory. The absence of a field in the immutable public view can be tested by injecting a private name into its
constructor. The check dispatcher looks up a selected candidate ID after the policy returns.
7.3
Decisions and cost
Let 𝑟(𝑐) be the initial rank of candidate 𝑐, 𝑑(𝑐) its declared leading dependency, and 𝐻𝑡the set of absent names
identified through step 𝑡. The retrieval policy minimizes 𝑟(𝑐) among untried candidates. For diagnostic reranking,
we define
𝑘𝑡(𝑐) = (1{𝑑(𝑐) ∈𝐻𝑡}, 𝑟(𝑐)) .
(2)
The diagnostic policy retains the first two untried candidates ordered lexicographically by 𝑘𝑡(𝑐) and checks the head.
Both policies preserve retrieval rank for ties. Either policy has identical access to candidate signatures. Unknown
messages with no named dependency add no usable evidence. Type errors do not alter the penalty. The two-entry
frontier affects the representation of candidate ordering, and choosing its head yields the same decision as greedy
selection over the full ordering.
Each episode starts with 𝑏0 = 8 checks and evolves as 𝑏𝑡+1 = 𝑏𝑡−1 for a dispatched check. The independent wall
deadline is 120,000 ms and each check is capped at 15,000 ms, limited further by the episode time remaining. Both
policies receive the compiled initial diagnostic before the metered episode. A wall abort is a terminal timeout.
7.4
Verification and scoring
The checker inserts the candidate expression into a fresh source harness containing the pinned theorem declaration.
The expression grammar prevents the candidate from rewriting the surrounding declaration. After a successful Lean
invocation, the transitive axiom audit of the fixed theorem must be empty. A missing audit, unauthorized axiom, or
occurrence of a placeholder in the audited dependency closure rejects the candidate. A secret original expression is
unnecessary for deciding acceptance.
For policy 𝜋and fixture 𝑖, let 𝑌𝑖,𝜋= 1 denote acceptance and 𝑁𝑖,𝜋denote charged checks through the episode
terminal result. The reported repair count and check total are
𝑅𝜋= ∑
𝑖
𝑌𝑖,𝜋,
𝐶𝜋= ∑
𝑖
𝑁𝑖,𝜋.
(3)
Cost to success sums 𝑁𝑖,𝜋over accepted cases only. The paired comparison counts differences 𝑁𝑖,retrieval−𝑁𝑖,diagnostic
for each case and retains terminal outcomes for both policies. The scorer independently validates public and evaluator
alignment and reconstructs check and acceptance counts.
7.5
Checker ceiling sensitivity
For each integer call ceiling from one through eight, charge the smaller of the ceiling and the recorded number of calls.
Count a repair only if Lean accepted the candidate on or before the ceiling. Retain timeouts and other terminal
failures as non-repairs and include their charged calls. Each fixture contributes one paired outcome, classified as
repaired by both policies, only one policy, or neither. Tabulate those counts by mutation class and across all fixtures.
This prefix calculation keeps the wall limits and observed dispatch order fixed. The two schedulers rank candidates
by fixed inputs and the observed diagnostics, so a smaller positive call allowance changes the stopping point without
changing the next candidate.
9

## Page 11

7.6
Rank and information controls
We separate two features of the design. The rank control enumerates every permutation of the candidate list within
each theorem. The information control masks the initial compiler message while still revealing the result of every
paid check. Let 𝑃𝑖be the permutations for theorem 𝑖and 𝑁𝑖,𝜋(𝑝) the calls to its accepted term under order 𝑝. We
average within theorem before adding costs.̄
𝐶𝜋= ∑
𝑖
1
|𝑃𝑖| ∑
𝑝∈𝑃𝑖
𝑁𝑖,𝜋(𝑝).
(4)
Retrieval reached the end of every original list before acceptance. Thus every earlier term failed and the final term
passed. The replay uses these known outcomes and calls the actual scheduler with reordered public labels. It models
failures on the shared absent head as unknown names and the other failures as type errors. It assumes no timeout
and no change of environment. Original identifiers encode retrieval rank and the last candidate always succeeds in
this inventory. The permutation replay replaces identifiers with positions in the displayed order before each call.
Only the evaluator maps a returned position to its original candidate. The initial pilot retains the original labels.
Neither policy ranks by their suﬀixes. These checks compare two fixed schedulers on known examples and cannot
establish blind generalization.
7.7
What is a second measurement worth?
The state denotes whether one candidate lemma suﬀices. Shared retrieval evidence may repeat. The domain experi-
ment instead charges calls to an actual kernel and observes specific failure classes.
We use an auxiliary binary model to separate the value of deciding when to read from the value of a particular
domain policy. The first opportunity uses the repeat channel conditional on the original positive signal. The last
uses the fresh channel. The state persists. An unavailable report is observed, whereas skipping yields no signal. Let
𝑏be the predicted probability of the first state at the final opportunity, 𝐻binary entropy in nats and 𝑐the price of
the final reading. If 𝑏𝑦denotes the posterior after observing 𝑦, the minimum expected terminal loss is
𝑉(𝑏) = min
⎧
{
⎨
{
⎩
𝐻(𝑏), 𝑐+
∑
𝑦∶𝑝(𝑦)>0
𝑝(𝑦)𝐻(𝑏𝑦)
⎫
}
⎬
}
⎭
.
(5)
We compare buying the first reading with skipping it, adding the first fee only on purchase. We integrate over all
possible reports and propagate each posterior through the transition before evaluating 𝑉. A fixed schedule commits
to both decisions at the outset. Independent enumeration of hidden paths checks the solution for every fee pair.
Both fees scale together from zero through eight times their base values.
7.8
Environment mismatch
A diagnostic can be accurate for a namespace that no longer matches the checker. We restrict this stress test to the two
missing-name inventories, with one accepted term in each. Fresh and masked arms use either the original diagnostic
or a withheld initial message. To obtain the stale initial message, we enclose the current fixture declarations in an
extra namespace and check the otherwise valid term using its original namespace path. This produces an authentic
unknown-name diagnostic for a currently available dependency. We inject it only as the initial observation. All
later diagnostics and all candidate success labels come from the unchanged current module and frozen goal. The
matched comparison enumerates each retrieval permutation at budgets of one, two and three checks. The namespace
intervention neither changes the proposals nor supplies a repair to the scheduler.
Proposition 2 (A false missing-name mark can lose the first call). For a two-candidate list with an accepted
term ranked first and a rejected term second, the stable demotion rule selects the rejected term if only the accepted
dependency is marked missing. With no such mark the rule selects the first term.
In Proposition 2, the candidates stay fixed and the diagnostic changes only their order. The Lean statement checks
the first action of the corresponding depth-one policy tree. The live audit supplies the candidate acceptance labels
separately. This distinction lets the multi-candidate replay expose a budget penalty without changing which terms
the kernel accepts.
10

## Page 12

7.9
Diagnostics verified before replay
Definition 1 (Verified repair prefix). Given a pinned goal, a candidate list and budget 𝑏, a search prefix is
successful if the first 𝑏candidate checks contain a term accepted in the fixed Lean harness with the allowed transitive
axioms. The checker rejects modified goal inputs before replay and the arm sees the public diagnostics only when
its observation rules allow them.
We compile the original, the broken expression and every candidate separately through the existing harness. The
resulting table records approval or rejection, classified diagnostics, dependencies and the transitive axiom audit. An
outcome that times out during this construction invalidates the replay. The checker runs with the pinned Lean
revision in a clean directory. Runtime measurements are omitted because the extension estimates performance at
fixed numbers of calls.
For every permutation of each candidate list, the same diagnostic ranking policy runs under four observation rules.
It may see neither diagnostic stream, only the initial diagnostic, only later feedback, or both. The first ablation acts
as a retrieval-order control because the ranking function, with no missing dependency marked, preserves the input
order. Later feedback comes from the audited result of the candidate actually selected by that arm. Histories reset
for each run. For arm 𝑎, let 𝑉𝑞,𝜎,𝑎(𝑏) be the indicator of a successful prefix under Definition 1 for problem 𝑞and
order 𝜎. The equally weighted problem average is
𝑆𝑎(𝑏) = 1
𝑄
𝑄
∑
𝑞=1
1
|Π𝑞| ∑
𝜎∈Π𝑞
𝑉𝑞,𝜎,𝑎(𝑏),
(6)
where Π𝑞is the set of permutations for that problem. Thus a three-candidate problem receives the same aggregate
weight as a two-candidate problem. We report both module-specific values of eq. 6 and the pooled result. This is a
complete enumeration within fixtures, with no stochastic standard error over orders.
7.10
Independent simulation protocol
The validation protocol separates the aims, data-generating mechanisms, estimands, methods and performance mea-
sures [Morris et al., 2019]. A second implementation draws each world. Both policies receive the same admissible
observations. A second evaluator reconstructs charges and recovery from the realized decisions. The experiment
shares model assumptions and policy definitions with the earlier study.
Let 𝑔𝑖𝑐be the score gain for world 𝑖in condition 𝑐, oriented so a benefit is positive. Each label is reused across the
mechanism and stress conditions. The unit of uncertainty is the paired world. For 𝑛= 512 we estimate the change
in effect and its Monte Carlo variance by
𝑑𝑖= 𝑔𝑖,𝑆−𝑔𝑖,𝑀,̂
Δ = 1
𝑛
𝑛
∑
𝑖=1
𝑑𝑖,̂
Var(̂Δ) = ∑
𝑛
𝑖=1(𝑑𝑖−̂ Δ)2
𝑛(𝑛−1)
.
(7)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
Scope-aware dispatch on held-out menus
Module A supplies a fresh diagnostic. Module B varies the inventory. We count successful repairs under retrieval
ranking, unfiltered diagnostics, scope filtering and filtering with probes.
Module
Worlds
Retrieval
Unfiltered
Filtered
With probes
A
64
57
64
64
64
B
128
73
72
78
78
11

## Page 13

Held-out menus contain zero, one and two valid alternatives in 46, 42 and 40 worlds, respectively. Thirty-five of
the 128 initial messages came from a mismatched scope. Pairing by world gives the filtering-with-probes rule an
advantage of 4.69 percentage points over unfiltered diagnostics, with standard error 1.88 points.
Mean work to
audited acceptance with the unresolved penalty was 4.20 for unfiltered diagnostics, 4.06 for scope filtering, and 4.12
with probes. The arm combining probes with abstention matched filtering alone on repairs and charged more work.
This comparison cannot isolate the effect of probing.
In the two-candidate control, a stale missing-name mark demotes the first choice under unfiltered scheduling. Filtering
preserves that choice. A current missing-name mark still demotes it. A nominally successful receipt from the old
scope cannot trigger an acceptance.
Lean accepted all six retained original proofs with no axioms. The intentionally broken expressions produced two
unknown-name diagnostics and four type-mismatch diagnostics.
The mutation labels subdivide those four type
mismatches into changes to result type and argument order. The normalized diagnostic alone cannot distinguish
these latter classes.
The tables use R for retrieval and D for diagnostic scheduling. Each call counts one candidate check per fixture.
Failure
Cases
R repairs
D repairs
R checks
D checks
Absent name
2
2
2
6
2
Result-type mismatch
2
2
2
4
4
Reversed argument order
2
2
2
4
4
Total
6
6
6
14
10
The repair difference is 0 at the eight-check limit. The diagnostic policy uses four fewer checks overall. It saves
two checks on each missing-name fixture. The other four paired call differences are zero. No run timed out or
exhausted the budget. The retrieval policy dispatches four candidates whose dependency has already produced the
same unknown-name diagnostic. The diagnostic policy dispatches none in these fixtures.
Call cap
Both
D only
R only
Neither
R checks
D checks
1
0
2
0
4
6
6
2
4
2
0
0
12
10
3–8
6
0
0
0
14
10
At one call the diagnostic policy gains two accepted repairs at equal total checks.
At two calls it retains that
two-repair advantage and saves two checks. Both exclusive repairs at each ceiling are absent-name cases. The four
remaining cases need two calls under either policy, and no ceiling favors retrieval on a paired fixture. From three
calls onward the repair difference vanishes, while diagnostic scheduling still saves four checks.
8.2
How much did rank matter?
Across 20 within-theorem orders, uniform ranking gives an expected total of 10 retrieval checks and 8 diagnostic
checks for the six theorems. Hiding the initial message increases diagnostic cost to 9.33 checks. With the message
hidden, a missing-name case succeeds immediately if the valid term ranks first. Otherwise the first paid failure
identifies the absent dependency and the next call succeeds.
The other cases follow retrieval order in all three
conditions.
8.3
Optional sensing control
At the base fees the best fixed schedule scored 0.301826 nats and the conditional rule scored 0.301826 nats. No grid
point gave a measurable reduction from conditioning the last purchase on the first outcome. These scores concern
prediction of the binary state under the specified channels. They cannot be converted to the domain outcome.
12

## Page 14

Figure 5: The diagnostic advantage disappears once both policies can check three candidates per fixture.
8.4
What each diagnostic stream contributes
The fresh check table includes 26 outcomes from six originals, six broken proofs and 14 candidate terms.
Six
candidates prove their corresponding targets with empty transitive axiom sets.
The remaining paths use their
cached observed diagnostic class and dependency. Across both modules, the permutation census contains 20 orders.
Diagnostics
By one call
By two calls
By three calls
Neither stream
4/9
8/9
1
Initial only
2/3
1
1
Later only
4/9
1
1
Both
2/3
1
1
The table is identical within each module under equal weight per problem. Later feedback cannot affect the first
decision. At the two-call budget it closes the gap on the same orders where the initial diagnostic would have helped,
so availability of both streams has no additional effect at that budget. The per-candidate outputs and per-arm
attempts are retained in the verified ablation evidence (evidence/extension.json).
Example 1 (One rejected check reveals a shared absent name). In A-name with the original rank order, the
first two terms use RepairA.oldNamed and fail with an unknown-name diagnostic. The third uses RepairA.named
and proves the target. Showing the initial diagnostic makes the third candidate the first attempt. Showing only later
feedback allows the first rejection to demote the second candidate. With both streams masked, the two-call prefix
checks the two rejected terms.
13

## Page 15

Figure 6: Each problem is weighted equally across its full set of retrieval orders. The original failure and later
diagnostics were masked independently.
8.5
A stale initial message can harm a short search
Call ceiling
Fresh initial message
Initial message masked
Stale initial message
1
1
1/3
0
2
1
1
2/3
3
1
1
1
The shares cover all 12 orders across the two rename inventories. In each stale arm a current rejection exposes
the unavailable dependency, so subsequent scheduling can demote the invalid candidates too. Stable rank order
then determines which marked candidate comes next. At ceiling three, each arm accepts the same term, with an
empty transitive axiom audit. The two-call deficit reflects scheduling with stale information under the same current
verification gate.
9
Interpretation of the original control
Scope filtering improved held-out bounded repair in this authored packet. Its effect is a change in which candidate
gets checked under a cap. The kernel and axiom requirements stay fixed. The supplementary probe arm did not
increase repair count beyond filtering alone. In development it used more charged work on average. A cheaper
dependency query could be of value when absent names recur in longer inventories. That possibility would need a
measured cost model and newly held-out candidate lists.
The alternate namespace is a controlled mechanism for authentic but stale evidence. The packet’s two modules
repeat authored mutation families, and the held-out menu probabilities and interruptions are simulated. Labels from
a pre-audit do not establish how often these conditions occur in real migrations. The historical use case requires
environment identities that bind imports, revision, namespace, goal and tool configuration, together with provenance
for cached retrieval and compiler outcomes.
A prospective benchmark should freeze repository and version families before candidate generation, prevent access to
subsequent fixes, record candidates that fail or time out, and compare retrieval and dependency-aware baselines under
matched wall and query budgets. It should track both deadline-censored success and measured costs. Transitive
compiler approval remains a separate result from predicting whether a repair is worth checking [de Moura and Ullrich,
2021, Yang et al., 2023].
14

## Page 16

We replace authored identifiers with opaque tokens drawn separately in each world. Declaration heads remain visible
to support diagnosis. A learner with access to the finite fixtures could memorize heads, menu sizes or problem labels.
This test applies to the specified scheduling rules and cannot establish performance on novel declarations.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Stale diagnostic probes and justified abstention
A missing-name message describes the environment in which it was produced. During Lean proof repair, a message
from another environment can demote the current repair, even when the old diagnostic was accurate in its own
scope. This experiment replays the two name-failure cases in the authored repair packet. Candidate validity and the
historical missing-name messages come from the existing pinned Lean audits. Probe charges, check charges, menu
coverage, and the work budget are modeled.
A task exposes the current scope, an initial diagnostic with its source scope, and a ranked candidate menu with
syntactic heads. A cached diagnostic in the baseline can demote a head regardless of its source scope. The scope-
aware arm treats exclusions as current only when the scope matches. If a repeated eligible head could consume
multiple checks, the scope-aware arm can pay for a current existence probe before checking a candidate. It stops
when all available heads are excluded or work is exhausted. Each release follows its corresponding action. Acceptance
requires a successful receipt in the current scope. The simulation assigns value
𝑈= 𝑅1{current verified repair} −𝜆(𝑐𝑝𝑁𝑝+ 𝑐𝑐𝑁𝑐),
(8)
where 𝑅is the repair reward, 𝑐𝑝and 𝑐𝑐are the recorded charges, and 𝑁𝑝and 𝑁𝑐count probes and checks.
The matched comparison varies cache staleness, repair availability, and budget. Scope-aware exclusion should preserve
viable candidates after misleading cached messages. Abstention should reduce work for exhausted menus, while probes
incur a charge even when a later check still fails. Missed attainable repairs separate an early stop with an available
repair from a stop on a menu with no repair.
Only candidate terms and historical variants already present in the pinned packet enter this study.
Empirical
validation would replay published Lean migration commits with exact environment and goal digests. A preregistered
policy comparison could independently record real name-lookup latency, check time, candidate coverage, and verified
outcomes across projects.
10.1.1
Paired estimates
The comparator is cache directed. The proposed rule is scoped probe stop. The score measures net audited repair
units per task, with higher scores preferred. The difference subtracts the comparator from the proposed rule. The
last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
0.46
0.5988
0.1388
0.02271
36
Mechanism
128
0.3981
0.5988
0.2006
0.01291
31
Stress
128
-0.0725
0.2659
0.3384
0.02185
9
Under stress the mean favors the proposed rule. The proposed rule improves the score in 119 stress worlds and
worsens it in 0. Stored decision records differ in 119 worlds. The recovery measure is defined as follows. Incidence
of a missed attainable repair across all tasks, counting unattainable tasks as zero. Its stress means are 0.07031 for
the comparator and 0 for the proposal.
Two authored name-failure goals, packet-bound checks, and modeled probe and check charges.
15

## Page 17

10.2
Dependency-aware maintenance of cached proof receipts
A proof may need renewed verification after a change to imported material even when its own source text is untouched.
This experiment compares direct invalidation with transitive invalidation in a synthetic build graph. A separate check
audits the accepted Lean terms. Their names do not determine simulated dependencies, actions or losses. The model
examines scheduling after a revision ledger is available. It assumes that a successful fresh check or repair clears the
cached invalidity for a scheduled node.
The simulated proof graph is acyclic and each node can depend on earlier nodes. An edit can be compatible or
incompatible with existing proof receipts.
Some edits are absent from the observed manifest.
The policies see
declared dependencies and the observed set of changed nodes 𝑀. The evaluator knows the incompatible changes 𝐵.
Let cl(𝑆) include the starting nodes and every node that transitively depends on them. For a verification queue 𝑄,
preventive work and unresolved invalidity contribute
𝐿(𝑄) = 𝑐|𝑄| + 𝜆|cl(𝐵) ∖𝑄|
𝑛
,
(9)
where 𝑛is the number of proof nodes. Direct invalidation queues 𝑀and its immediate dependents. Transitive
invalidation queues cl(𝑀). Both arms share the same penalty per retained invalid receipt and cost per node checked.
The matched mechanism condition makes the graph denser and the revision manifest complete. The stress condition
makes incompatible edits more common while omitting more manifest entries. Transitive invalidation should find
additional affected nodes along longer paths, at the cost of rechecking descendants of compatible edits. An incomplete
manifest can leave stale proofs unchecked in either arm. The residual fraction of invalid receipts quantifies this failure
directly.
The packet establishes validity of individual terms in the separate diagnostic study, while the downstream graph,
semantic changes, and recheck outcomes are stipulated. A validation study would collect immutable pairs of adjacent
Lean revisions with build manifests and check all affected declarations against the newer revision. End-to-end rebuilds
would provide a reference for missed invalidations, with wall-clock work and dependency depth recorded for both
policies.
10.2.1
Paired estimates
The comparator is direct invalidation. The proposed rule is transitive invalidation. The score measures recheck
charge plus invalidity penalty per proof, with lower scores preferred. The difference subtracts the comparator from
the proposed rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
0.3863
0.2033
-0.1831
0.03479
19
Mechanism
128
0.4684
0.2199
-0.2485
0.02694
25
Stress
128
0.6432
0.4492
-0.194
0.02307
59
Under stress the mean favors the proposed rule. The proposed rule improves the score in 66 stress worlds and worsens
it in 3. Stored decision records differ in 69 worlds. The recovery measure is defined as follows. Fraction of proof
nodes left with invalid cached receipts. Its stress means are 0.2678 for the comparator and 0.1497 for the proposal.
Audited Lean terms serve as context only. A synthetic acyclic build graph and repair oracle model downstream
effects.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
16

## Page 18

Figure 7: Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard
errors either side of each mean. Panels use different units.
10.4
How the advantage changes under stress
A score improvement counts as a win. We estimate the chance of a decisive pair and, conditional on a difference,
the chance of a win. Both probabilities have independent symmetric beta priors with half-unit shapes. The table
gives the posterior predictive probability of a win in a fresh simulation under each setting. When every pair ties, the
conditional win probability stays at its prior.
For the magnitude comparison we orient each score difference 𝑔so positive favors the proposal. We keep the same
seed label 𝑖across the two settings and calculate
𝑠𝑖= 𝑔𝑖,stress −𝑔𝑖,mechanism.
(10)
Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the
mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights
and cannot capture outcomes absent from the simulations.
Study
Mechanism
Stress
Shift
SD
Probe
0.752
0.9225
0.1378
0.0208
Maintenance
0.5902
0.5118
−0.05451
0.03232
The scope probe wins more often under stress.
The maintenance problem changes differently.
A less complete
dependency manifest hides opportunities to intervene. The same trigger may avoid a failed check on one file and miss
an incompatible dependency elsewhere. A useful extension would freeze an entire revision history before replaying
edits in temporal order.
17

## Page 19

JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
Both checks reduced their targeted failure costs under the simulated changes. Coverage depends on the completeness
of the declared dependencies and the menu of candidate terms. In the following table, study I measures net audited
repair units and study II measures penalized recheck cost. A positive gain favors the proposed policy. Each row has
512 paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.2224
0.006493
414
98
0
I ⋅stress
0.4178
0.01362
496
16
0
II ⋅mechanism
0.1883
0.0129
271
132
109
II ⋅stress
0.1959
0.01154
281
212
19
11.1
Study I. Stale probes and repair abstention
The APRIL dataset links generated Lean proof failures and compiler diagnostics to repair and explanation targets
[Wang et al., 2026]. Our study fixes the candidate terms in advance and varies whether the diagnostic describes their
current environment. This isolates the scheduling cost of trusting an outdated message while leaving the quality of
generated repairs outside the experiment.
The independent sampler treats the frozen Lean checks as a common measurement instrument. It confirms the
candidate name, the term digest and the scope of every receipt before constructing a menu. Separate streams govern
the goal, the availability of a valid repair, the age of the diagnostic and the order of candidates. This separation
permits stale and current histories to be compared without changing the search order or the available terms.
The evaluator reconstructs the cost of checks and probes from the action trace and rejects repeated operations, excess
work and claims of success unsupported by a paid check. It measures the change in successful repairs separately
from work saved. Development comparisons cross stale and current messages with guaranteed presence or absence
of a valid term. When a repair is unavailable, a method can improve utility solely by conserving effort.
A prospective comparison would record immutable Lean environments and diagnostic origins for successive revisions.
Hold out whole projects and score repair, abstention and measured computation time separately. Changes in elabo-
ration cost or correlated omissions in candidate retrieval could undermine extrapolation from the fixed charges used
here.
Stress changed the mean gain by 0.1954 (paired SE 0.01305). The complete policy outputs differed in 414 mechanism
worlds and 496 stress worlds. The recovery endpoint was incidence of a missed attainable repair across all tasks,
counting unattainable tasks as zero. Its proposed-minus-comparator contrast was 0 under the mechanism and -0.1445
under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.9669 to 0.965.
11.2
Study II. Transitive proof maintenance
The iCoq system tracks dependencies between definitions, propositions and proofs to select proofs for checking after
revisions to Coq projects [Celik et al., 2017]. Our synthetic graph separates changes recorded in a manifest from
changes that break dependent receipts. A missed edit can therefore leave a failure undiscovered even when the
traversal follows every recorded dependency.
The second generator draws potential edits, reporting omissions and incompatible changes from separate streams,
then intersects each relevant event with the edited set.
This preserves the same dependency structure and edit
history when the probability of reporting a change varies. The independent evaluator reverses the import relation
and searches outward from every incompatible node. Each visited node is counted once even if several paths reach
it. The unresolved set consists of visited nodes absent from the verification queue.
18

## Page 20

The development comparison varies omission from complete reporting to complete concealment, crossed with either
universal compatibility or universal incompatibility of edits. With a complete manifest, every invalid node is reachable
from an observed edit. Under the stipulated perfect repair assumption, transitive checking must then clear all invalid
receipts. In the compatible condition, excess checks can add cost without avoiding any error.
An empirical audit would replay independently sampled revision pairs and compare selective rebuilding with clean
builds under identical toolchains. Track runtime and false reuse by project, and reserve repositories with different
dependency structures for evaluation.
The audited terms supply context only.
The generated graph describes
hypothetical breakage and cannot certify real downstream proof validity.
Stress changed the mean gain by 0.007587 (paired SE 0.01516). The complete policy outputs differed in 380 mech-
anism worlds and 300 stress worlds. The recovery endpoint was fraction of proof nodes left with invalid cached
receipts. Its proposed-minus-comparator contrast was -0.125 under the mechanism and -0.1191 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.5478 to 0.5468.
12
Prospective replication and sensitivity
We committed each protocol and the executable scoring rules to the public repository before drawing any labels for
this replication. We used 512 fresh labels per study. Each label defines a matched comparison under the mechanism
and stress settings. A diagnostic run restores one factor in the stress setting to its mechanism value. It shares that
label and contributes no extra independent observation.
The primary estimate is the mean gain under stress. A positive gain favors the proposed policy in the study’s own
units. Write 𝑔𝑖(𝑠) for the signed gain on label 𝑖in setting 𝑠. If 𝑟restores a single factor of the stress setting 𝑠, the
paired sensitivity estimate and its Monte Carlo standard error are
𝑑𝑖= 𝑔𝑖(𝑟) −𝑔𝑖(𝑠),̄
𝑑= 1
𝑛∑
𝑖
𝑑𝑖,
SE(̄𝑑) = √∑𝑖(𝑑𝑖−̄ 𝑑)2
𝑛(𝑛−1)
.
(11)
The effect in eq. 11 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
12.1
Stale probes and repair abstention
Does the value of abstention depend on how many repairs can be attempted? The diagnostic changes budget from
4 to 6. We measure gain in net audited repair units per task.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.2231 (0.006424)
416
96
0
0
Stress
0.3668 (0.01143)
490
22
0
0
Restored
0.3 (0.004943)
490
22
0
0
Stress minus mechanism was 0.1437 (0.01131).
Restoration minus stress was −0.0668 (0.009519).
The recovery
endpoint was incidence of a missed attainable repair across all tasks, counting unattainable tasks as zero. Its stress
difference, proposed minus baseline, was −0.08789 (0.01253).
Allowing a larger repair budget narrowed the advantage of checking the diagnostic scope. The extra attempts can
also help a cache-directed policy recover from a poor first choice. This comparison prices completed tasks, including
abstentions.
Decision boundary. For an admissible trace extension, the expected reward from the increase in success probability
must exceed the charge for added expected work to improve net utility. Paying for a probe that cannot change success
strictly reduces utility.
19

## Page 21

12.2
Transitive proof maintenance
How much invalid cache reuse can be attributed to missing dependency links? The diagnostic changes omission_rate
from 0.45 to 0.0. We measure gain in recheck charge plus invalidity penalty per proof.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.1904 (0.01295)
268
125
119
0
Stress
0.163 (0.01075)
260
231
21
0
Restored
0.1463 (0.008796)
284
164
64
0
Stress minus mechanism was −0.02741 (0.0135). Restoration minus stress was −0.01667 (0.009029). The recovery
endpoint was fraction of proof nodes left with invalid cached receipts. Its stress difference, proposed minus baseline,
was −0.09993 (0.006363).
Restoring the missing edges reduced the relative advantage of transitive checking. A more complete graph can change
both recheck charges and errors. A deployment study should measure the two costs on the same sequence of edits.
Decision boundary. For nested sets of checked nodes on the same broken graph, widening the check set lowers
cost exactly when the penalty avoided on newly covered broken nodes exceeds the price of all additional checks.
12.3
Limits of the comparison
The two studies use different labels. The three settings within a study reuse labels, and the paired errors preserve
this dependence. The restoration changes one parameter at the stressed values of all others. Its effect can differ at
another point in the model. The Lean results establish conditional statements. The matching executable checks test
their boundaries on constructed examples. Neither step establishes that the assumed data-generating process holds
in the field.
13
Exploratory sensitivity of the comparisons
We chose the following diagnostics after examining the registered outcomes. All calculations reuse the public labels.
The comparisons describe what happens inside the simulators and supply no independent replication.
13.1
Changing two assumptions together
Write 𝑔𝑖(𝑎, 𝑏) for the oriented gain on label 𝑖. The registered parameter moves from the stressed value 𝑎0 to the
restored value 𝑎1. We repeat that comparison after changing a second parameter from 𝑏0 to 𝑏1. For each label we
calculate
𝐼𝑖= [𝑔𝑖(𝑎1, 𝑏1) −𝑔𝑖(𝑎0, 𝑏1)] −[𝑔𝑖(𝑎1, 𝑏0) −𝑔𝑖(𝑎0, 𝑏0)].
(12)
The interaction in eq. 12 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
13.2
Audited repair yield
Do additional repair attempts still help when cached diagnostics remain current more often?
The proposal scoped_probe_stop competes with cache_directed. Gain is measured in net audited repair units per
task. The two gain columns vary stale_rate.
Budget
Original 0.9, gain (SE)
Alternate 0.25, gain (SE)
4
0.3668 (0.011434)
0.29258 (0.010721)
5
0.3668 (0.011434)
0.29258 (0.010721)
6
0.3 (0.0049434)
0.27773 (0.0094087)
20

## Page 22

The original endpoint change was -0.066797 (0.0095191). The alternative change was -0.014844 (0.0046525). Their
paired interaction was 0.051953 (0.0084845) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 0
labels, the pair of policy outputs for 45 and the pair of scores for 45. The gain changed for 45 labels. The winning
policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the
same.
The extra budget unit from four to five changes no mean advantage. Six units narrow the advantage of stopping
after a scoped probe, especially with stale diagnostics. A budget sweep that skips five misses this plateau. Keep
probe and check charges separate when assessing real proof workloads.
13.3
Recheck cost saved
Does a denser dependency graph amplify sensitivity to missing links?
The proposal transitive_invalidation competes with direct_invalidation. Gain is measured in recheck charge
plus invalidity penalty per proof. The two gain columns vary edge_rate.
Omission rate
Original 0.62, gain (SE)
Alternate 0.95, gain (SE)
0.45
0.16299 (0.010754)
0.28696 (0.013876)
0.3375
0.16175 (0.010161)
0.28201 (0.013144)
0.225
0.15508 (0.0096384)
0.25971 (0.012156)
0.1125
0.15248 (0.009331)
0.25218 (0.0113)
0.0
0.14633 (0.008796)
0.2269 (0.010588)
The original endpoint change was -0.016667 (0.0090288). The alternative change was -0.060061 (0.012979). Their
paired interaction was -0.043394 (0.0085796) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 489
labels, the pair of policy outputs for 477 and the pair of scores for 477. The gain changed for 365 labels. The winning
policy switched strictly for 15. A policy output can include a probability even when the terminal action stays the
same.
Restoring missing links makes the policies disagree more frequently, while the value of transitive invalidation falls.
The decline is larger with denser imports. Counting extra rechecks alone would fail to capture the balance between
avoided invalidity and additional cost.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
13.4
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(13)
The equivalence in eq. 13 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
13.5
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(14)
21

## Page 23

Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 14 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
416
188
Stress
490
245
Restored
490
248
Under stress, the proposed scheduler retains its score advantage after any 489 omissions from 512 paired tasks. The
corresponding guarantee for the cache policy covers 244 omissions. The first result concerns the modeled charge for
work. It gives no assurance that a particular proof will pass a kernel check.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Separating useful diagnostics from cheap abstention
The scoped repair policy can gain by removing an unsuitable candidate or by declining a costly attempt. Those
mechanisms have different implications for a maintainer who must eventually discharge every obligation. A fair
comparison would match the number of attempts across policies, report the fraction of outstanding goals, and charge
deferred work when a later build returns to it. If the gain disappears at equal completion rates, the experiment
supports a scheduling advantage and leaves the quality of the diagnostic unresolved.
LeanDojo supplies fine-grained premise annotations and programmatic access to proof states [Yang et al., 2023]. A
recorded premise provides a starting point for a dependency study. The effect of a library edit can also travel through
notation, elaboration or instance resolution. A graph built only from named premises can miss such changes.
For a prospective test, order library revisions by ancestry and reserve later revisions in entire modules. Pin the
toolchain and import environment. Apply the same edits to a clean checkout and to a checkout with cached results,
then run an exhaustive clean build as the reference. Log the first failing declaration, the dependencies selected for
rebuilding, unnecessary checks and failures missed by the cache. Include harmless edits and changes to an indirectly
imported instance. A single accepted stale proof that fails the clean check defeats any claim of sound reuse for that
edit class, even if the average cost falls. Repeat with complete recorded edges to separate an incomplete graph from
an inadequate propagation rule.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for diagnostic from the mean for provenance within matched
worlds. The endpoints measure audited repair per world. The ordered ledgers retain ties and the scores of the alterna-
tive policies. Apparent differences across the opening figures and this comparison may reflect different environments
or different outcome definitions.
22

## Page 24

Figure 8: Mean audited repair per world across the held-out worlds. Higher values are preferred. The first two rows
form the paired comparison.
14.2
Evidence and proof scope
Use Python 3.14 or 3.15 from the repository root. Run sh run.sh quick for receipt integrity and two world replays.
Run sh run.sh evidence to evaluate both environments and the earlier controls. The independent examples and
proposed field checks are documented in docs/generative.md. The paired contrasts and their denominators are
stored in evidence/generative.json. Join the two trial files on phase and seed. Each scenario defines a controlled
population. The results cannot estimate variability across choices of simulator.
The versioned GNN reader [Friedman, 2026b], ontology export [Active Inference Institute, 2023] and finite-law rou-
tines [Friedman, 2026a] are authenticated locally. The round-trip check binds the numerical settings and declared
roles in models/v2.gnn.md to the experiment. A valid graph can still omit a causal dependency. The Lean module
formal/Domain.lean states the assumptions of the mathematical results. Its proofs cover the stated identities and
implications. Simulation accuracy, implementation fidelity and correspondence with observations require separate
checks.
The separate comparison of experiments [Blackwell, 1953] prices a degraded report for logarithmic prediction. Its
units are nats. Policy rankings under other losses require their own evaluation. The companion guide gives the
derivations and the separate proofs. The implementation of each control remains in this repository. A local rendering
environment and the separate proof environment are required only for those additional checks.
14.3
Replaying the paired studies
The GNN graph binds parameters and routes observations. Python operators implement the dynamics. For potential
future readings, the policy enforces timed access. A valid graph alone cannot establish that timing is correct.
Run sh run.sh full to replay the controls and both studies. The identities in formal/Paired.lean have a separate
Lean check. Implementation fidelity and empirical validity require additional evidence.
14.4
Posterior replay
The paired inference record (evidence/inference.json) preserves the arm order, phase counts, predictive probabil-
ities and seed-level shift summaries. The shared implementation uses the Python standard library. The distribution
includes separately audited JAX and RxInfer runs, together with their software versions and numerical tolerances.
Run sh run.sh inference primary --sample historical and repeat with second.
23

## Page 25

14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address reserve check and complete manifest. The ontology bridge resolves the hidden
state, observation and action roles. Outcome denotes the evaluator output in the executable study graph. The
ontology bridge leaves that role undeclared.
14.6
Public protocol and evidence
Access the public repository. The paper uses simulated observations. The original controls, independent validation
and prospective replication have different draw records and must be analyzed separately. Results include ties and
adverse comparisons. The DOI on the cover identifies this preprint. The public repository retains a dated copy of
the original reservation.
The registration commit fixes both protocols. Run sh run.sh round verify --all to regenerate the public paired
ledgers. Select --sample registered for posterior inference. A separate JAX replay checks actions against the
reference policy. RxInfer fits the decisive and conditional rates for each setting. A conditional rate with no decisive
outcomes retains its prior.
14.7
Sensitivity analysis and source access
Use the versioned source to reproduce the figures. The exploratory directory records the additional analysis. The
formal checks separate calculations on recorded scores from conditional statements proved in Lean.
The earlier
experiments retain their own labels, protocols and numerical checks.
14.8
Authorship and AI assistance
Daniel Ari Friedman is the named author. Codex and Sol assisted with code, numerical analysis, formalization,
literature review, figures and writing. This is a preprint. The computational checks do not constitute independent
peer review.
24

## Page 26

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Ahmet Celik, Karl Palmskog, and Milos Gligoric. iCoq: Regression proof selection for large-scale verification projects.
In 2017 32nd IEEE/ACM International Conference on Automated Software Engineering (ASE), pages 171–182,
2017. doi: 10.1109/ASE.2017.8115630.
Leonardo de Moura and Sebastian Ullrich. The lean 4 theorem prover and programming language. In Automated
Deduction – CADE 28, pages 625–635. Springer, 2021. doi: 10.1007/978-3-030-79876-5_37.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Evan Wang, Simon Chess, Daniel Lee, Siyuan Ge, Ajit Mallavarapu, Jarod Alper, and Vasily Ilin. Learning to repair
Lean proofs from compiler feedback, 2026. URL https://arxiv.org/abs/2602.02990.
Kaiyu Yang, Aidan Swope, Alex Gu, Rahul Chalamala, Peiyang Song, Shixing Yu, Saad Godil, Ryan J. Prenger, and
Animashree Anandkumar. LeanDojo: Theorem proving with retrieval-augmented language models. In Advances
in Neural Information Processing Systems, volume 36, 2023. doi: 10.52202/075280-0944. URL https://papers.nips.
cc/paper_files/paper/2023/hash/4441469427094f8873d0fecb0c4e1cee-Abstract-Datasets_and_Benchmarks.html.
25


---
*Extraction method: pymupdf*
