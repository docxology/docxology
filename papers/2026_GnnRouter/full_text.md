# Full Text: Routing evidence between Generalized Notation Notation model instances

> Extracted from `gnn-router-paper-2026.12.26.pdf`

> 6 figures extracted to `images/`

---

## Page 1

Routing evidence between Generalized
Notation Notation model instances
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662398

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Label alignment
Figure 1: The two indoor coordinates exchange positions so the station can read cold first.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Pooling and conditioning
Figure 2: Pooling gives cold a probability of 0.75. A uniform prior and conditionally independent readings give six
sevenths.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Schedule and delivery identity
Figure 3: Two sources at rank zero feed one station at rank one. Three negative controls fail as expected.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Routing eight destinations
Figure 4: Batched and separate routes deliver the same ordered IDs with one and eight process launches respectively.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Label alignment
1
2
Pooling and conditioning
2
3
Schedule and delivery identity
3
4
Routing eight destinations
4
5
Abstract
6
6
What must survive a boundary between two model instances?
6
7
Compile endpoint contracts and reduce a complete batch
6
8
Label order, evidence interpretation and ownership change the outcome
6
8.1
Delivery identity across an eight-destination broadcast . . . . . . . . . . . . . . . . . . . . . . . . . .
7
8.2
Beacon interpretation across qualified reader commits
. . . . . . . . . . . . . . . . . . . . . . . . . .
7
9
What a routing receipt establishes and how to reproduce it
8
9.1
What if the two sensors share noise? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
10 Conclusion
8
11 Availability
8
11.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5

## Page 7

5
Abstract
A message between two probabilistic models can be a valid numeric array while encoding the wrong order of
outcomes. We present a deterministic router for separately authored Generalized Notation Notation models and
typed participants. A receiving port declares its semantics, transformations and reduction. On a two-sensor fixture,
explicit reordering followed by a 3:1 mixture yields a cold-state probability of 0.75. Interpreting the same aligned
values as conditionally independent likelihoods under a uniform prior gives 6/7. If the two readings may share noise,
any posterior from 2/3 to 1 is compatible with the same numbers. Negative controls reject an unaligned alphabet,
repeated Bayesian evidence and an action assigned to another agent. These examples examine the semantics of
message exchange and provide an executable account of each reported result.
6
What must survive a boundary between two model instances?
Generalized Notation Notation describes models in machine-readable form [Smékal and Friedman, 2023, Friedman,
2026]. Separately instantiated models can refer to the same quantity while encoding its values in different orders,
units or clocks. An edge drawn between two variables establishes connectivity. A receiver also needs a declared
correspondence between the states represented by those variables.
The second ambiguity concerns the interpretation of multiple messages. Averaging estimates is appropriate for a
linear opinion pool. Multiplication can instead represent a joint observation model under conditional independence.
The aggregation literature documents how different assumptions yield different answers [Genest and Zidek, 1986].
We use a shared fixture to make that distinction visible at the receiving port.
7
Compile endpoint contracts and reduce a complete batch
Each route names an output and an input. The compiler checks their types and semantic annotations, including
dimensions, ordered labels, unit and clock. A reorder must provide a bijection over the complete alphabets. A
source-backed model binding checks named variables against a retained model record. An optional agent ownership
projection associates individual ports with actions, observations or preferences assigned to the selected agent.
For linear pooling we align each input vector to the target order and divide its weighted sum by the sum of
participating weights.
For Bayesian pooling the operator supplies a normalized prior and declares conditional
independence.
The implementation sums log-likelihoods, rescales before exponentiation and normalizes across
states. It rejects duplicate evidence identifiers and a zero normalizer. Conditional independence remains a scientific
assumption supplied by the modeler.
For scheduling, we traverse the graph of zero-delay edges in topological order [Kahn, 1962]. Rank is the longest
zero-delay path ending at the participant. Positive delays contribute to later ticks. A declared cycle requires a
positive delay and a finite tick bound. Canonical topology and input digests identify the exact declaration and
data used by an accepted delivery.
8
Label order, evidence interpretation and ownership change the outcome
The outdoor source encodes cold then warm as 0.8 and 0.2. The indoor source encodes warm then cold as 0.4 and
0.6. With the indoor entry reordered, the station computes (3 × 0.8 + 0.6) / 4 = 0.75. Both sensors receive rank
zero and the station receives rank one. Reversing the order of the input batch preserves the delivery identifier.
Under the explicitly different interpretation of these numbers as likelihoods, a uniform prior gives unnormalized
masses of 0.24 and 0.04. Normalization yields 6/7 and 1/7. Relabeling both messages with a shared evidence
identifier causes the Bayesian reduction to fail. Removing the declared reorder fails at topology compilation, before
either numerical result can be produced.
6

## Page 8

Figure 5: Reported probabilities after aligning the labels of both input vectors to cold and warm. The bottom row
shows the receiving station’s 3:1 linear mixture.
The two-agent ownership fixture identifies Alice’s action as v:u_a and Bob’s observation as v:o_b. Rebinding
Alice’s output to Bob’s v:u_b fails during compilation.
The evidence records the ownership projection, exact
delivery ID and all three refusal messages.
8.1
Delivery identity across an eight-destination broadcast
On Linux and CPython 3.14.10, routing one scalar message to eight independent destinations produced identical
deliveries in eight individual CLI calls and in one batch call. The packaged benchmark ran outside the checkout
against the installed wheel on a shared host; the retained measurement was taken with the 2026.12.12 wheel. Across
three alternating-order trials, the median elapsed times were 2,058.993 ms and 338.167 ms, respectively. These
measurements include interpreter startup, topology validation and JSON handling. The fixture uses one source
and a small payload. Timing on a busy host or a network with substantial reducer work may differ. Reproduce
with python scripts/measure_batch.py and an installed router on PATH. The companion measurement file d
ocs/manuscript/batch-measurement.json identifies the topology digest, ordered delivery ID checksum, process
counts and runtime version.
8.2
Beacon interpretation across qualified reader commits
The released v6.0.0 reader and all five qualified calendar-version reader records with package version 2026.12.12
classified the same 1,320-byte beacon model as compliant. The five calendar-version records bind the pre-release
source 52872d0d0837, the accepted Core main commit 2bb42d5b8acc, and the December 15, sensing and matrix
revisions (65363ceda82a, 7a50479c0f89, 736e74491cce). All six recovered the same two-state likelihood matrix,
with detection probabilities of 0.2 for the quiet state and 0.8 for the ringing state, and the same uniform prior.
Binding each exact record to a participant gave the six profiles distinct topology digests.
Each calendar-version record retains its historical commit, and after the Core repository’s public history was
rewritten on 24 December 2026, each has a tree-identical current-main commit. The five mappings are:
• pre-release 52872d0d0837 →cc496f92e2c8
• accepted Core main 2bb42d5b8acc →20989d4af4b5
• December 15 65363ceda82a →91ef9f80b7ca
• sensing 7a50479c0f89 →4d40f90bd995
• matrix 736e74491cce →d009331a0d40
The released v6.0.0 record similarly retains historical commit 574a43ed2567, whose tree-identical current-main
twin is fe5f9cc0d717.
7

![page8_img1.png](images/page8_img1.png)

## Page 9

9
What a routing receipt establishes and how to reproduce it
The fixtures check algebraic results, validation decisions and ordering on explicit examples. They do not measure
biological realism, sensor calibration, throughput or the independence of observations. Correctness of a semantic
label or unit conversion ultimately depends on the supplied model. A valid ownership projection also depends on
the identity of its upstream producer.
The router accepts complete batches supplied by its caller. The coordinator is responsible for deciding when a
batch is ready and for recording external calls. Canonical delivery identity assumes deterministic plugins and the
same wire protocol and numeric serialization. Preserve source records, topology, envelopes and plugin versions
for replay. Run the repository’s measurement command and compare its JSON with the retained evidence before
interpreting a regenerated figure.
9.1
What if the two sensors share noise?
The reported product treats the two observed readings as conditionally independent. We can quantify the cost of
dropping that assumption. For this calculation interpret each entry as a probability of a particular binary reading
given the state. This is stronger than treating the two vectors as arbitrary likelihoods up to scale.
Let 𝑗𝑠be the probability of both readings given state 𝑠, and let 𝑎𝑠, 𝑏𝑠be the two individual probabilities. The four
cells of a conditional joint distribution have masses
𝑗𝑠,
𝑎𝑠−𝑗𝑠,
𝑏𝑠−𝑗𝑠,
1 −𝑎𝑠−𝑏𝑠+ 𝑗𝑠.
(1)
Nonnegativity of the four cells in eq. 1 gives max(0, 𝑎𝑠+ 𝑏𝑠−1) ≤𝑗𝑠≤min(𝑎𝑠, 𝑏𝑠). These bounds are sharp
because the displayed cells construct a joint distribution for every value in the interval. For cold we get [0.4, 0.6]
and for warm [0, 0.2]. With equal prior mass, the posterior 𝑗cold/(𝑗cold + 𝑗warm) therefore ranges from 2/3 to 1. The
independent model picks the single point 0.48/(0.48 + 0.08) = 6/7.
This interval is an identification result for the stated marginals. It is unrelated to sampling error or confidence levels.
Distinct evidence identifiers can prevent duplicate deliveries while leaving the joint noise law unidentified. Sensor
fusion meets the same diﬀiculty when the correlation between two estimates is unknown. Covariance intersection
answers it for means and covariances with a combination that stays consistent whatever the correlation [Julier and
Uhlmann, 1997].
10
Conclusion
A numeric array does not say which state each entry describes, which evidence produced it or whose action it is. In
the two-sensor example those facts decide the result. Aligned estimates pooled at 3:1 give 0.75. The same numbers
read as independent likelihoods give 6/7. Without independence every value from 2/3 to 1 is possible. The router
makes these choices explicit at the receiving port and refuses a message that contradicts them. It cannot verify
that a label or a claim of independence is true. That part of the argument stays with the modeler.
11
Availability
The router, the fixtures, the retained measurements and the figure sources are in the public repository. Version
2026.12.16 is archived on Zenodo [Active Inference Institute, 2026b]. The coordinator that calls the router across
logical time has its own archive [Active Inference Institute, 2026a]. The repository, including this text and its
figures, is available under the Apache License 2.0.
8

## Page 10

11.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search, figures and
writing. This is a preprint. The computational checks do not constitute independent peer review.
9

## Page 11

References
Active Inference Institute. gnn-orchestrate, version 2026.12.16, 2026a. URL https://doi.org/10.5281/zenodo.25308
249.
Active Inference Institute. gnn-router, version 2026.12.16, 2026b. URL https://doi.org/10.5281/zenodo.25308264.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zenodo.7803313.
Project DOI for all versions.
Christian Genest and James V. Zidek. Combining probability distributions: A critique and an annotated bibliog-
raphy. Statistical Science, 1(1):114–135, 1986. doi: 10.1214/ss/1177013825.
Simon J. Julier and Jeffrey K. Uhlmann.
A non-divergent estimation algorithm in the presence of unknown
correlations. In Proceedings of the 1997 American Control Conference, volume 4, pages 2369–2373, 1997. doi:
10.1109/ACC.1997.609105.
Arthur B. Kahn. Topological sorting of large networks. Communications of the ACM, 5(11):558–562, 1962. doi:
10.1145/368996.369025.
Jakub Smékal and Daniel Ari Friedman.
Generalized Notation Notation for Active Inference models.
Active
Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
10


---
*Extraction method: pymupdf*
