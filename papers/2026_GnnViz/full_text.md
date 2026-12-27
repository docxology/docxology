# Full Text: Offline visual inspection of GNN routes, deliveries and belief trajectories

> Extracted from `gnn-viz-paper-2026.12.26.pdf`

> 11 figures extracted to `images/`

---

## Page 1

Offline visual inspection of GNN routes,
deliveries and belief trajectories
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662399

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Reading the declared routes
Figure 1: The station weights outdoor readings by three and indoor readings by one after relabeling the indoor
coordinates.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Counting the recorded deliveries
Figure 2: At tick one the relay receives an observation and a prior through separate ports for one adapter call.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Identifying each belief publisher
Figure 3: The relay reports eight ninths for ringing at tick one. The beacon reports the same value at tick two.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Comparing the retained actions
Figure 4: After identical readings the state one probability differs by 20.57 percentage points across actions.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Reading the declared routes
1
2
Counting the recorded deliveries
2
3
Identifying each belief publisher
3
4
Comparing the retained actions
4
5
Abstract
6
6
What can a reader recover from the records?
6
7
Map versioned records to accessible figures and auditable tables
6
7.1
From a logged action to a prospective comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
8
Declared paths, recorded deliveries and changes in state probability
8
8.1
The same observations after two different actions . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Why the same erasure rate can reverse the preferred action
. . . . . . . . . . . . . . . . . . . . . . .
9
8.3
When is the choice determined by the loss rate alone?
. . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.3.1
Deriving the two sharp bounds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
9
Missing records, provenance and the limits of comparison
13
10 Conclusion
13
11 Availability
13
11.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
5

## Page 7

5
Abstract
A declared message route identifies a possible relationship. A recorded delivery describes a particular event. We
implement offline views that link routes, recorded deliveries and explicitly disclosed belief samples to corresponding
tables. In a two-model beacon experiment the coordinator records four deliveries over three ticks, three completed
calls and thirteen journal events. In a separate run, a verified export from two selected ports retains ringing-state
probabilities of 0.8, 8/9 and 8/9 and the two categorical observations used by the selected publishers. Separate
panels retain the identity and state coordinates of each source. Two native PyMDP controlled-filter receipts report
final probabilities of approximately 0.718 and 0.924 for the second state after different actions under the same
observation sequence. Exact input and output digests make it possible to reproduce the reports and check the
plotted values.
An analytic extension compares two observation channels with identical delivery rates. Losing one quarter of the
readings independently reverses the preferred control under uniform report preferences. Erasing the same fraction
only from one identifiable reading preserves its information.
We then bound all rules that decide whether to
erase a reading using just its value and independent randomness. For this model, the first possible tie occurs at
approximately 9.03 percent loss. At 25 percent loss the surviving information ranges from 0.143020 to 0.213621
nats.
6
What can a reader recover from the records?
Generalized Notation Notation [Smékal and Friedman, 2023, Friedman, 2026] model instances can exchange mes-
sages through typed ports. A topology permits particular exchanges, while the coordinator may commit fewer or
more delivery records over the course of a run. Our question is how to let a reader answer both “where can this
port send a message?” and “which target received a message at which tick?” using the retained records.
Visualization validation needs to consider the data abstraction as well as the final marks [Munzner, 2009]. We use
separate modes and captions because the provenance differs. For the probability view, we ask whether a reader
can identify the publisher and state coordinate for each point and recover its recorded observation or action when
those inputs are disclosed. Exact identifiers, probabilities, indices and counts remain available as machine-readable
tables.
7
Map versioned records to accessible figures and auditable tables
The topology mode reads the ordered edges of a gnn-topology/v1 document. A lane connects one declared output
port to one declared input port. A text label gives the tick delay and marks the presence of a condition. The
participant table also includes participants with no connections. Scientific validation of reducer choice, variable
binding and feedback semantics belongs to the router.
In the thermometer declaration, the outdoor source uses the station’s cold, warm order. The indoor source reports
warm, cold. The second route declares a relabeling transform. We draw one lane per route in the report and expand
each lane into its two label correspondences in the graphical abstract. The receiver declares mixture weights of
three for outdoor and one for indoor. These values describe a rule for combining messages. The topology alone
supplies no input probabilities.
The trace mode reads the coordinator’s gnn-run-trace/v1 export. We group deliveries by the pair (receiving port,
logical tick) and count the IDs in each group. Columns use the ordered observed tick values. Position supplies a
common axis for examining relative order [Cleveland and McGill, 1984]. Printed numerals give exact counts. Calls
and journal events occupy separate tables because several deliveries may contribute to one call. All contributors to
a reduced delivery appear in its source list.
The CLI emits a self-contained HTML page, an SVG, comma-separated tables and a manifest. The manifest records
the SHA-256 of the original input bytes and each output artifact. HTML table headings, a textual figure description
6

## Page 8

and data downloads provide parallel reading paths. Selecting a versioned export allows inspection without opening
the coordinator database or invoking simulation code.
The belief mode accepts a labeled probability series or a passed native execution receipt. Each version 2 coordinator
sample belongs to an explicitly selected publishing port and repeats the model digest and ordered state coordinates.
Publishers can report at the same tick. Within each publisher we check the model digest, state order and probability
mass within 1e-9 of one. Small multiples share a zero-to-one vertical scale. Separate source panels preserve publisher
identity and allow state labels to differ. Aligned input rows give recorded zero-based indices when present. Columns
use the ordered observed ticks, and plots label the recorded probability at each point.
The native receipt provides positional state coordinates. A controlled filter supplies the ordered observation indices
and one transition action between adjacent posteriors. We display a transition action on the step it enters. We
compare recorded posteriors with their analytic targets and recompute the output digest over the posterior sequence
and runtime. Execute independently verifies source bytes and the recorded choices.
For the paired comparison we check both retained files against their original SHA-256 digests. We require the same
model, source, record, catalog, backend, worker, software revisions and runtime. Both trials must agree on the
ordered state labels, observation sequence and initial posterior. The action indices must be 0 and 1 in that order.
We plot the recorded probabilities, label the points with the model’s analytic fractions and subtract the fractions
using rational arithmetic. The CSV preserves the recorded precision. A separate manifest binds both inputs to the
CSV and SVG.
7.1
From a logged action to a prospective comparison
A terminal posterior describes one reading. Choosing a measurement requires a prediction over every possible
report. We use the same two-state instrument to isolate the contribution of the reporting rule. This is a calculation
from the specified model. The two recorded trials supply checks on one column of the calculation.
Let 𝑆be the state after the transition, 𝑌the second instrument reading, and 𝑅the report. All probabilities here
condition on the first reading being zero. The initial posterior assigns state one probability 1/3. The transition
then assigns it 4/15 after action zero and 19/30 after action one. The conditional reading probabilities for states
zero and one are (0.6, 0.3, 0.1) and (0.1, 0.2, 0.7). The predictive probability of reading two is therefore 13/50 or
12/25, respectively.
Action zero always reports the reading. After action one a scheduled attempt produces either the reading or a
visible erasure symbol. Compare two ways of erasing a fraction 𝑒of all readings.
• Independent loss erases every reading with probability 𝑒.
• Selective loss erases only reading two, with conditional probability 𝑒/(12/25).
This rule is feasible for
0 ≤𝑒≤12/25.
In the language of missing-data analysis [Rubin, 1976], the first rule ignores the value that is lost and the second
depends on it.
We use the predictive expected free energy convention with uniform preferences on the same four report symbols
under both actions [Parr and Friston, 2019]. Write 𝐻for entropy and 𝐼for mutual information. The score in nats
is
𝐺(𝑎) = 𝐷KL(𝑝𝑎(𝑅)‖𝑈4) + 𝐻𝑎(𝑅∣𝑆) = log 4 −𝐼𝑎(𝑆; 𝑅).
(1)
Expanding the divergence gives the second equality in eq. 1. It uses exact predictive probabilities and no action
cost. The scoring alphabet includes the erasure symbol even for the reliable instrument. Giving each action a
separately normalized preference over only its reachable symbols would change the comparison.
7

## Page 9

8
Declared paths, recorded deliveries and changes in state probability
The thermometer declaration has three participants and two edges. Both connect a sensor’s belief output to the
station’s belief input, with zero delay and no condition. The diagram records two possible incoming paths. Whether
a batch results in a delivery, and what its reduced value is, depends on the messages and the receiving port contract.
Figure 5: Two declared output ports feed the station’s belief port at zero delay. Each lane represents one route in
declaration order.
The beacon run contains four committed deliveries. At tick zero the beacon receives its observation. At tick one
the relay receives an observation and a prior through separate ports. At tick two the beacon receives the returning
prior. Thus the per-tick counts are one, two and one. The coordinator records three completed adapter calls and
thirteen events. Grouping by calls instead of receiving ports would hide the two different inputs assembled for the
relay.
Automated comparisons reconstruct these counts from the input JSON and match them to the visible SVG cells
and the CSV records. The retained manifests identify the exact fixture bytes. A regenerated run can agree on calls,
ports and ticks while differing in its timestamped journal identity.
A second run of the beacon demonstration supplied a verified export from two selected ports. It contains six state
probabilities over three ticks. Although the run name recurs, the trace and selected export have different journal
and workflow digests. We interpret the exports separately. The microphone assigns 0.8 to ringing after observation
index 1. At tick one the optical relay reports 8/9 for ringing after its own observation index 1. At tick two the
microphone receives and retains 8/9, and the export has no new observation index for that sample. Both sources
declare the order quiet then ringing. The figure keeps the two source panels separate, including the relay’s single
point, and the six-row table gives the source digest for every state probability.
The independent one-step PyMDP receipt records approximately 0.8 and 0.2 at state indices zero and one. It
supplies no semantic state names or temporal history. The viewer reports a single sample with those exact numeric
coordinates and preserves the full floating-point values in the CSV.
8.1
The same observations after two different actions
Both retained PyMDP receipts condition on observation 0, apply one transition, and condition on observation 2.
They agree on the initial posterior. State index 1 starts at probability 1/3. At the second observation its analytic
probability is 28/39 under action 0 and 133/144 under action 1. Subtracting the first target from the second
gives 133/144 −28/39 = 385/1872, or approximately 20.57 percentage points. The difference between the
recorded floating-point values is 0.20566239316239332.
8

![page9_img1.png](images/page9_img1.png)

## Page 10

Figure 6: Committed deliveries in the two-model beacon fixture. Each printed one denotes one delivery to the
indicated port and tick. Two distinct relay inputs occur at tick one.
8.2
Why the same erasure rate can reverse the preferred action
With reliable delivery, actions zero and one convey 0.188123 and 0.213621 nats about the next state. Independent
loss multiplies the second gain by 1 −𝑒. Indeed, the loss indicator is independent of the state, and conditioning on
that indicator leaves either the original reading or a constant. The two actions exchange rank at
𝑒∗= 1 −𝐼0(𝑆; 𝑌)/𝐼1(𝑆; 𝑌) ≃0.119361.
(2)
The threshold in eq. 2 depends on independent loss. Under selective loss the reading is recoverable. Every erasure
means reading two. Given that reading, learning whether it was erased contributes no further state information.
Thus 𝐼1(𝑆; 𝑅) = 𝐼1(𝑆; 𝑌) throughout the feasible interval. Recording the erasure indicator is essential to this
conclusion.
At 25 percent loss the two channels have the same marginal probability of an erasure. After an erasure, however,
state one has probability 19/30 under independent loss and 133/144 under selective loss. Their respective gains
are 0.160216 and 0.213621 nats. The lower expected free energy therefore belongs to action zero in the first case
and action one in the second. This difference cannot be inferred from a count of successful deliveries.
8.3
When is the choice determined by the loss rate alone?
Allow the instrument to erase any reading with a probability that depends on its value. Require that the instrument
has no further access to the state, that every successful reading arrives unchanged and that every erasure produces
the same visible symbol. Fix the marginal probability 𝑒of erasure after action one. Over 0 ≤𝑒≤0.48 the exact
range of attainable information is
𝐼1(𝑆; 𝑌) −𝑒𝐶≤𝐼1(𝑆; 𝑅) ≤𝐼1(𝑆; 𝑌),
𝐶≃0.282407 nats.
(3)
9

![page10_img1.png](images/page10_img1.png)

## Page 11

Figure 7: Quiet and ringing probabilities by publishing port and logical tick. The microphone (port beacon.belief)
has samples at ticks zero and two. The optical relay (port relay.belief) has a sample at tick one. The input rows
show observation index 1 for the first sample from each publisher.
10

![page11_img1.png](images/page11_img1.png)

## Page 12

Figure 8: State index 1 starts at 1/3 in each panel. Given the same observations, it ends at 28/39 on the left under
action 0 and 133/144 on the right under action 1. The shared scale runs from zero to one.
Figure 9: Expected information about the state after each action. The reliable control is the dashed reference.
Independent erasures reduce information and cross the reference at 11.94 percent loss. Erasing only reading two
preserves its identity throughout the feasible range.
11

![page12_img1.png](images/page12_img1.png)

![page12_img2.png](images/page12_img2.png)

## Page 13

The lower bound in eq. 3 first meets the gain from reliable action zero at (𝐼1(𝑆; 𝑌) −𝐼0(𝑆; 𝑌))/𝐶, about 9.03
percent. Below it, action one wins for every allowed instrument. Above it, either action can win. For example, at
ten percent an independent outage would still favor action one, while a device that conceals a particular mixture
of readings zero and two would favor action zero.
Figure 10: Attainable information after action one for any allowed reporting rule. The lower edge crosses the
reliable action at 9.03 percent loss. At 48 percent the range extends from 0.078066 to 0.213621 nats.
8.3.1
Deriving the two sharp bounds
Let 𝑚𝑖be the probability of reading 𝑖under action one and 𝑝𝑖the posterior probability of state one given that
reading. Here 𝑚= (85, 71, 144)/300 and 𝑝= (19/85, 38/71, 133/144). For 𝑒> 0 let 𝑟𝑖be the conditional probability
that an erased reading was 𝑖. An instrument can realize such a mixture precisely when 𝑒𝑟𝑖≤𝑚𝑖for each 𝑖. Use
erasure probabilities 𝑒𝑟𝑖/𝑚𝑖.
Write ℎfor binary entropy in nats and 𝑞= ∑𝑖𝑟𝑖𝑝𝑖. Conditional independence of the report and state given the
reading gives the following expression for lost information. Only erased readings contribute because every other
report identifies its reading.
𝐼1(𝑆; 𝑌) −𝐼1(𝑆; 𝑅) = 𝐼1(𝑆; 𝑌∣𝑅) = 𝑒[ℎ(𝑞) −∑
𝑖
𝑟𝑖ℎ(𝑝𝑖)] .
(4)
Concavity makes the bracket in eq. 4 nonnegative. It vanishes when only reading two is erased. For the opposite
extreme, let ℓbe the line joining the two endpoint values of ℎon [𝑝0, 𝑝2]. Concavity places each ℎ(𝑝𝑖) above or on
this line. Thus the bracket is at most ℎ(𝑞) −ℓ(𝑞). The maximum 𝐶occurs at the unique 𝑞∗with
log 1 −𝑞∗
𝑞∗
= ℎ(𝑝2) −ℎ(𝑝0)
𝑝2 −𝑝0
.
(5)
Solving eq. 5 gives 𝑞∗≃0.592304. Erase readings zero and two in proportions 𝑤= (𝑝2−𝑞∗)/(𝑝2−𝑝0) and 1−𝑤. The
resulting mixture (𝑤, 0, 1 −𝑤) attains the bound. At 𝑒= 0.48, 𝑒𝑤≃0.22716 < 85/300 and 𝑒(1 −𝑤) ≃0.25284 <
144/300. Both constraints therefore hold over the full interval. Mixing the two feasible rules continuously at fixed
𝑒realizes every intermediate information value. At 𝑒= 0 the two bounds coincide directly.
12

![page13_img1.png](images/page13_img1.png)

## Page 14

9
Missing records, provenance and the limits of comparison
An empty cell means the supplied export has no recorded delivery to that port at that observed tick. It does not
establish measurement failure, task failure or absence of a physical interaction. Tick spacing conveys observation
order. Wall-clock lag and throughput require different measurements. We inspected a trace, a separate belief
export, a topology and three native receipts. Reader performance on large networks remains untested.
The producing coordinator verifies the journal before export. Opaque evidence identifiers preserve distinguishable
lineages. Sharing an export exposes the run and participant identifiers, and opt-in input indices disclose categorical
choices. For exact reproduction, render the retained fixture with the recorded generator version and compare each
digest with the supplied manifest. To test the scientific scenario independently, regenerate the two-model run using
the producer’s acceptance demonstration.
The separate series discloses selected port outputs with their state labels, ticks and model digests. Connecting
points shows their order and supplies no probability estimate between observed ticks. Matching label strings across
models depend on the modelers’ choice of interpretation.
The paired comparison uses two retained receipts for one model and one observation sequence. We did not rerun
PyMDP. The posterior gap does not measure a causal effect, reward or utility. Verifying which actions the producer
ran requires the source model and execution plan.
The channel comparison assumes the reader knows that an attempt occurred and knows the reporting mechanism.
An empty trace cell supplies neither fact. The erasure marks are synthetic outcomes of an explicitly defined channel.
No attempt failure rates were estimated from the beacon journal. The prospective score uses the stated preference
and exact recognition conventions. It does not measure a variational bound on the logged trials or a generalised
free energy objective.
The sharp interval assumes one shared symbol for every erasure. A device with direct access to the hidden state
or variable delays that reveal the reading would require a different model. The interval ends at 48 percent because
that is the largest probability of a single reading in this experiment. Above this rate, no rule confined to that
reading can supply all the erasures. The lower and upper information bounds concern known instruments with the
same loss rate. Inferring an unknown reporting rule from delivery counts is a separate problem.
10
Conclusion
Routes, deliveries and beliefs answer different questions, so the viewer gives each its own captions and tables. The
erasure analysis shows what a count of deliveries leaves out. At the same loss rate, action one can keep all of its
information or lose enough to fall behind action zero. Below about 9.03 percent loss the preferred action is the
same for every reporting rule that sees only the reading. Above it, the choice depends on the rule. A report of
missing deliveries should state what is known about why they are missing.
11
Availability
The viewer, the retained exports, the manifests and the figure sources are in the public repository.
Version
2026.12.16 is archived on Zenodo [Active Inference Institute, 2026d]. The coordinator [Active Inference Institute,
2026c], the runner [Active Inference Institute, 2026a] and the reference models [Active Inference Institute, 2026b]
that supplied the inputs have their own archives. The repository, including this text and its figures, is available
under the Apache License 2.0.
11.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search, figures and
writing. This is a preprint. The computational checks do not constitute independent peer review.
13

## Page 15

References
Active Inference Institute. gnn-execute, version 2026.12.16, 2026a. URL https://doi.org/10.5281/zenodo.25308240.
Active Inference Institute. gnn-models, version 2026.12.16, 2026b. URL https://doi.org/10.5281/zenodo.25308245.
Active Inference Institute. gnn-orchestrate, version 2026.12.16, 2026c. URL https://doi.org/10.5281/zenodo.25308
249.
Active Inference Institute. gnn-viz, version 2026.12.16, 2026d. URL https://doi.org/10.5281/zenodo.25308268.
William S. Cleveland and Robert McGill. Graphical perception: Theory, experimentation, and application to the
development of graphical methods. Journal of the American Statistical Association, 79(387):531–554, 1984. doi:
10.1080/01621459.1984.10478080.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zenodo.7803313.
Project DOI for all versions.
Tamara Munzner. A nested model for visualization design and validation. IEEE Transactions on Visualization and
Computer Graphics, 15(6):921–928, 2009. doi: 10.1109/TVCG.2009.111.
Thomas Parr and Karl J. Friston. Generalised free energy and active inference. Biological Cybernetics, 113:495–513,
2019. doi: 10.1007/s00422-019-00805-w.
Donald B. Rubin. Inference and missing data. Biometrika, 63(3):581–592, 1976. doi: 10.1093/biomet/63.3.581.
Jakub Smékal and Daniel Ari Friedman.
Generalized Notation Notation for Active Inference models.
Active
Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
14


---
*Extraction method: pymupdf*
