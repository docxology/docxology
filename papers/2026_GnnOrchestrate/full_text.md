# Full Text: Durable orchestration of routed Generalized Notation Notation agents

> Extracted from `gnn-orchestrate-paper-2026.12.26.pdf`

> 6 figures extracted to `images/`

---

## Page 1

Durable orchestration of routed Generalized
Notation Notation agents
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662397

![page1_img1.png](images/page1_img1.png)

## Page 2

1
A delayed return
Figure 1: The relay converts ringing odds of four to one into eight to one.
Feedback adds no new
observation.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Two integration rules
Figure 2: The weighted pool gives 23 thirtieths to ringing. Conditionally independent readings give eight
ninths.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Review and recovery
Figure 3: Four calls include one provider request. Cancellation and deadline tests are distinct from the
completed run.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
The cost of selection
Figure 4: Looking up one input at three ledger sizes takes less median time with an index than with a
full scan.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
A delayed return
1
2
Two integration rules
2
3
Review and recovery
3
4
The cost of selection
4
5
Abstract
6
6
Model identity and the semantics of a scheduled call
6
7
Logical time, concurrent writers and durable effects
6
8
Qualification on model pairs, evidence mixtures and review tasks
7
9
Indexed frontier selection and sampling evidence
7
9.1
Independent outputs from one participant can rejoin without duplicating evidence
. . . .
8
10 Recovery, observability and limits of the evidence
9
10.1 Why the feedback step adds no evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
11 Conclusion
9
12 Availability
10
12.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5

## Page 7

5
Abstract
A message between independently specified models can arrive several computational steps after its ev-
idence was produced.
An operator may also need to interrupt a run for review or recover from an
ambiguous external request. We describe a single-host coordinator that composes participant calls over
an explicit logical clock, records their inputs and evidence, and checks the result after restart. The tested
system routed four deliveries between separately authored finite-discrete Generalized Notation Notation
(GNN) models. The inferred probability of a ringing beacon progressed from 0.8 to 8/9 and remained
8/9 on the feedback step. In a second experiment, a model, a loopback language-model protocol fix-
ture, a scripted reviewer and an authenticated worker completed four calls with a single provider request.
At 8,192 retained emissions, an indexed lookup selected the same pending input in a median 0.128 ms,
compared with 45.223 ms for a full-ledger read. These measurements characterize typed routing, local
recovery and one database access pattern. They provide reproducible boundaries for extending model
families, participant adapters and deployment settings.
6
Model identity and the semantics of a scheduled call
The unit of coordination is a named participant at one logical tick. A participant can be a finite-discrete
inference model, a process or service, or a human task. Its ports declare the types, axis order and labels
of the values it exchanges. A workflow supplies a topology, starting messages, and an adapter for each
destination. Scientific models are written in Generalized Notation Notation [Smékal and Friedman, 2023,
Friedman, 2026] and enter through the v6.0.0 GNN reader and its versioned model record. The frozen
workflow embeds source and record bytes, their digests, and the adapter input. A mismatch between
the record declared at the port boundary and the record used for inference fails admission. A service
endpoint is an external dependency. The receipt establishes the response the run consumed and does not
establish the implementation identity of that service.
For the supported single-factor model the update is elementary discrete filtering. With prior probabilities
𝑝(𝑠) and observed symbol 𝑜, the posterior is 𝑝(𝑠∣𝑜) = 𝑝(𝑜∣𝑠)𝑝(𝑠)/ ∑𝑗𝑝(𝑜∣𝑗)𝑝(𝑗). A supplied action can
apply a declared transition before conditioning. Labels, transition-tensor orientation and evidence identity
carry mathematical meaning. For example, multiplying two likelihoods derived from one observation
would count that observation twice. The router checks declared probabilistic integration rules and the
coordinator preserves parent and evidence identifiers across its calls. Conditional independence remains
a scientific assumption made by the model author. This release exercises a filtering component relevant
to active inference [Friston et al., 2017], with a restricted finite-state model family.
7
Logical time, concurrent writers and durable effects
Ticks are logical. They order calls by their dependencies and carry no wall-clock meaning, a separation
familiar from logical clocks in distributed systems [Lamport, 1978]. The router [Active Inference Institute,
2026b] validates the topology and supplies a versioned schedule of zero-delay ranks. A route of delay 𝑑
from an emission at tick 𝑡is eligible at 𝑡+ 𝑑. The coordinator selects the lowest eligible tick and then the
lowest rank. Concurrent participants at that rank see the same immutable input slice. Each destination
waits for all paths reaching its tick, including paths of different lengths. Feedback requires a positive
delay and a finite bound. Sorting participants and emission IDs gives stable batches across competing
workers. The coordinator delegates all integration and conversion rules to the router through its JSON
process interface.
SQLite in write-ahead logging mode permits concurrent readers and serializes commits [SQLite Project,
2026]. A run revision increases whenever an event or a processed stage is written. The coordinator
6

## Page 8

reads the revision, selects indexed inputs and releases its transaction before the router subprocess starts.
It commits the proposed deliveries and calls only if the revision still agrees. A competing resume can
produce the same proposal. The first writer wins, and the second rereads the run. A cancellation changes
the revision and discards an outstanding proposal. Output validation similarly occurs before the final
writer transaction. The committing writer checks the invocation token or the human or worker claim.
Call IDs are deterministic hashes of the run ID, tick and participant name. An external worker can use the
call ID as its idempotency key. Between an irreversible call and its durable local acknowledgment, a crash
can leave the outcome uncertain. The coordinator exposes an explicit reconciliation state. Automatic
retries require an idempotency declaration or a known pure operation. Human responses need a role-
scoped active claim and a matching actor. This division limits the guarantee to a recorded local effect
and delegates service-specific deduplication to the participating endpoint [Helland, 2007].
The coordinator binds each new workflow to the router package, enabled extensions and a schedule
checked against the frozen topology. One router process routes the independent destinations at a tick
and rank. Before committing, the coordinator checks each destination, route index, parent and original
input digest against the eligible emissions. An adapter may declare the input ports on which each output
depends. Unspecified outputs inherit all input ancestry. The declaration is a claim about the adapter’s
computation and requires scientific review. The coordinator service shares a bounded set of sweep slots
across runs so that one slow participant need not delay unrelated experiments.
8
Qualification on model pairs, evidence mixtures and review tasks
The two synthetic beacon files and their upstream reader records are included with the implementation.
The first experiment seeds two observations, routes the first model’s posterior forward as a prior and
returns the second posterior through a delayed edge. The relay receives both an observation and a prior
at tick one. The expected probabilities of the ringing state are 4/5, 8/9 and 8/9 at ticks zero, one and two.
All three were recovered to floating-point tolerance. Reversing the observation labels caused topology
validation to fail. Replay verified the original digests and returned the original calls and four deliveries.
The evidence experiment distinguishes two ways to integrate information. A three-to-one linear pool of
the microphone and lamp estimates yields a ringing-state probability of 23/30. Multiplying independent
likelihoods under an explicit uniform prior yields 8/9. The two calculations answer different questions.
Input reordering preserved both results, while a duplicated evidence ID was rejected for probabilistic
fusion. An additional diamond-topology test routed one observation down two paths and confirmed its
original ID survived both calls and prevented double counting when the paths rejoined.
The collaboration experiment exercised a model, a loopback HTTP language-model protocol fixture, a
human-role HTTP client and a worker-role HTTP client. The model computed the posterior. The fixture
produced a repeatable response and an authenticated script claimed and answered the human task. The
coordinator was reopened while the task was pending. A worker claimed the next task and the run
completed with four calls, four deliveries and one provider request. Replaying the recorded responses
required no live provider. The test also exercised cancellation and expiration. These results establish
protocol interoperability and durable review behavior. They do not estimate language-model quality or
the performance of human reviewers.
9
Indexed frontier selection and sampling evidence
We populated SQLite with one source stream and one target, marked all but the final tick as processed,
and compared two ways to select the last pending input. The first implementation reads and decodes
every historical emission and scans processed ticks. The indexed implementation reads the target’s last
7

## Page 9

stage and searches the emission index on run, source and logical tick. The comparison alternates method
order and includes a warm-up. Each timing point is the median of fifteen wall-clock measurements. Both
methods selected exactly one identical emission at each size.
Figure 5: Median input selection time for one eligible message after processing the preceding ticks. Each
point summarizes fifteen alternating measurements on Linux with CPython 3.15.2 and SQLite 3.53.1.
Log scales show the full range of ledger sizes and durations.
At 64 emissions the full scan took 0.279 ms and the indexed query took 0.034 ms. At 1,024 emissions
the measurements were 5.261 and 0.101 ms. At 8,192 emissions they were 45.223 and 0.128 ms. The
saved query plans identified the emission index at every size.
A separate one-second CPython 3.15
wall-time sampling run requested 1,000 samples. Of the 858 resolved stacks, 641 contained the full-scan
selection function and 324 contained both that function and JSON decoding. Three contained the indexed
selection function. Fourteen percent of requested samples did not resolve. Sampling timing and scheduler
contention preclude a precise percentage comparison with the unprofiled medians.
The measured workload has one active input after a completed prefix. It isolates frontier discovery from
subprocess startup, participant execution, model size and network latency. The result supports replacing
whole-history decoding in that access pattern. It does not measure throughput for dense fan-in, multiple
hosts or long-running external services.
9.1
Independent outputs from one participant can rejoin without duplicating evi-
dence
A second regression presented one participant with separately identified distributions of (0.2, 0.8) and
(0.4, 0.6). The participant copied the first input to one output and the second input to another, with
each output attributed to its corresponding reading. The installed router accepted their equally weighted
mixture, (0.3, 0.7), and retained both distinct evidence identifiers. The complementary control preserved
shared ancestry when two paths copied one original reading and rejected their combination. Both checks
run in the coordinator test suite.
8

![page9_img1.png](images/page9_img1.png)

## Page 10

10
Recovery, observability and limits of the evidence
A frozen SQL fixture captured a waiting run from the baseline commit e2b3e77. The upgraded coor-
dinator opened it, reproduced its existing journal digest and call ID, and completed the same human
task. Two concurrent resume attempts committed one call and one delivery. In another test the router
paused during a frontier calculation. The coordinator accepted cancellation on a separate connection,
then discarded the delayed proposal. These controlled interleavings test the invariants directly. Replicas
on different hosts, network filesystems and a shared database across independent coordinators would
require separate qualification.
The operator replay recomputes the workflow digest, event hash chain and stored result digests. A mis-
match produces an error. The separate trace export projects a verified replay into structural fields for
visualization including ticks, call states and declared port names. It omits payloads, actor identifiers,
prompts, error text and adapter configurations. Application-provided run and port names remain visi-
ble. The hash chain detects inconsistency when the receipt or journal head is available for comparison.
Independent custody of a recorded digest is needed against wholesale replacement of a local database.
The source includes fixtures, executable workloads, the measurement script, and machine-readable mea-
surements. The same clean Linux environment can execute the runnable example and verify the model-
source hashes before interpreting the results, following the separation of computational replication from
external validation discussed by Peng [Peng, 2011]. The next empirical questions concern independent
services that honor idempotency keys under network failure, operators handling actual approvals, and
how frontier selection scales under different graph shapes.
10.1
Why the feedback step adds no evidence
Let 𝑆denote the hidden state, 𝐻the observation history already available and 𝐹= 𝑓(𝐻) the posterior
message returned along a deterministic feedback edge. Given a history of positive probability, the message
has one possible value. Thus 𝑝(𝑠∣𝐻, 𝐹) = 𝑝(𝑠∣𝐻) on the support of the joint law and 𝐼(𝑆; 𝐹∣𝐻) = 0.
A recipient that lacks part of the history can still learn from that message.
The conditioning set is
essential.
The fixture illustrates the distinction. Starting at even odds, the microphone supplies a likelihood ratio
of four and the lamp supplies two. The combined odds are eight to one. Copying the posterior to the next
tick under the identity transition leaves the probability at 8/9. Treating the entire returned estimate as
fresh independent evidence relative to the same uniform prior would give odds of 64 to one and probability
64/65. The latter number is a counterfactual error, absent from the recorded run.
A change in tick is insuﬀicient to establish independence. Delays break scheduling cycles. Preserving
evidence ancestry addresses repeated observations. Neither mechanism establishes the statistical inde-
pendence of distinct physical signals.
11
Conclusion
The coordinator keeps together three things that a bare message lacks: the logical time at which evidence
was produced, the identity of that evidence, and a durable record of each call. In the two-model example
the ringing probability rose from 0.8 to 8/9, and the feedback step left it there, as the conditional
independence argument requires. Competing resumes, a cancellation during a pending calculation and
an upgrade from an older database each left one consistent record. An indexed lookup removed the cost
of decoding the whole history in the measured access pattern. The guarantee stops at the local record.
External services must honor idempotency keys, and the statistical independence of two signals remains
a judgment of the modeler.
9

## Page 11

12
Availability
The coordinator, the beacon models, the receipts and the measurement scripts are in the public repository.
Version 2026.12.16 is archived on Zenodo [Active Inference Institute, 2026a]. The router [Active Inference
Institute, 2026b] and the viewer that draws the exported traces [Active Inference Institute, 2026c] have
their own archives. The repository, including this text and its figures, is available under the Apache
License 2.0.
12.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search,
figures and writing. This is a preprint. The computational checks do not constitute independent peer
review.
10

## Page 12

References
Active Inference Institute. gnn-orchestrate, version 2026.12.16, 2026a. URL https://doi.org/10.5281/ze
nodo.25308249.
Active Inference Institute. gnn-router, version 2026.12.16, 2026b. URL https://doi.org/10.5281/zenodo
.25308264.
Active Inference Institute. gnn-viz, version 2026.12.16, 2026c. URL https://doi.org/10.5281/zenodo.253
08268.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zeno
do.7803313. Project DOI for all versions.
Karl Friston, Thomas FitzGerald, Francesco Rigoli, Philipp Schwartenbeck, and Giovanni Pezzulo. Active
inference: A process theory. Neural Computation, 29(1):1–49, 2017. doi: 10.1162/NECO_a_00912.
Pat Helland. Life beyond distributed transactions: An apostate’s opinion. In Third Biennial Conference
on Innovative Data Systems Research, pages 132–141, 2007. URL https://www.cidrdb.org/cidr2007/
papers/cidr07p15.pdf.
Leslie Lamport. Time, clocks, and the ordering of events in a distributed system. Communications of
the ACM, 21(7):558–565, 1978. doi: 10.1145/359545.359563.
Roger D. Peng. Reproducible research in computational science. Science, 334(6060):1226–1227, 2011.
doi: 10.1126/science.1213847.
Jakub Smékal and Daniel Ari Friedman. Generalized Notation Notation for Active Inference models.
Active Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
SQLite Project. Write-ahead logging, 2026. URL https://sqlite.org/wal.html. Accessed December 11,
2026.
11


---
*Extraction method: pymupdf*
