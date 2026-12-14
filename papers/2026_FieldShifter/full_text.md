# Full Text: FieldShifter: Directed research transfer across 31 fields

> Extracted from `FieldShifter.pdf`

> 9 figures extracted to `images/`

---

## Page 1

FieldShifter: Directed research transfer across 31 fields
A verified corpus of dissertation and grant drafts
Daniel Ari Friedman
Active Inference Institute, Crescent City, California, USA
College of the Redwoods, Eureka, California, USA
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24878255
2026-12-05

![page1_img1.png](images/page1_img1.png)

## Page 2

*[Page 2 appears to be blank or image-only]*

![page2_img1.png](images/page2_img1.png)

## Page 3

*[Page 3 appears to be blank or image-only]*

![page3_img1.png](images/page3_img1.png)

## Page 4

*[Page 4 appears to be blank or image-only]*

![page4_img1.png](images/page4_img1.png)

## Page 5

Contents
1
Abstract
5
2
Introduction
6
2.1
Direction determines the research question . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
2.2
Prior work on finding and proposing transfers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
2.3
The FieldShifter corpus
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3
Study design and generation protocol
7
3.1
Field roster and unit of analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.2
Stage coverage and artifact admission
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.3
Building the research drafts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.4
Hosted generation and verification
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4
Matrix results
8
4.1
Stage coverage
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.2
Variation in artifact size and request time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.3
Cross-field and within-field drafts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
4.4
Reciprocal comparisons
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5
Text volume across field roles
11
5.1
A balanced decomposition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5.2
Length across the two document types . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
6
Reproducibility and interpretation
12
6.1
Reconstructing the reported results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.2
Scope of inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.3
Prospective benchmark for transfer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
7
Explore the study matrix
14

## Page 6

1
Abstract
Can a research method from one field be formulated as a testable proposal in another? FieldShifter examines how a language
model develops such proposals for every ordered pair of 31 fields, including self-pairs. The OpenRouter workflow produces
an initial field shift, a doctoral outline, a ten-chapter dissertation draft and a generic grant proposal draft for each pair. It
verifies artifacts against recorded content digests, word counts and stage prerequisites.
The completed corpus contains 961 field shifts, 961 outlines, 961 dissertation drafts and 961 grant proposals. Source and
target averages left 73.4% of squared word-count dispersion in the remainder for dissertation drafts and 88.8% for grant
proposals. The analysis also compares reciprocal directions and the length distributions of cross-field and within-field drafts.
The corpus makes the progression from a proposed analogy to a research plan available for inspection. The paper specifies a
prospective blinded comparison with a target-only baseline to assess whether supplying a source field improves the testability
of a proposal.
5

## Page 7

2
Introduction
Borrowing a method across fields involves deciding which relation carries over and how to test it in the new setting. An
analogy can suggest what to measure, which assumptions to examine and when the proposed method should fail. Citation
research has found an association between scientific impact and combining familiar references with some atypical ones. That
association motivates studying the formulation of specific transfers, whose scientific value depends on evidence from the
target setting [Uzzi et al., 2013].
2.1
Direction determines the research question
FieldShifter gives the two fields different roles. The source contributes a candidate method or explanatory relation. The
target supplies the problem, the setting and the standards for evidence. Logistics applied to negotiation could ask whether
agenda order changes which issues receive attention under a deadline. Negotiation applied to logistics could ask how eliciting
preferences from competing parties changes the allocation of delivery windows. This example illustrates why reversing a
pair changes both the research question and the measurements needed to answer it.
This distinction follows structure-mapping theory, which treats analogy as a mapping from a base to a target that prioritizes
connected systems of relations [Gentner, 1983]. A FieldShifter draft makes that mapping inspectable in prose. For example,
a reviewer can ask whether prioritization under scarcity carries over when queue position becomes agenda position, and
whether a deadline has comparable consequences in the two settings. The answer determines whether the analogy is specific
enough to guide a test.
2.2
Prior work on finding and proposing transfers
In scientific literature retrieval, SOLVENT annotates the purpose and mechanism of published research abstracts and ranks
candidate analogies for a query. Chan and colleagues compared its results with a text-retrieval baseline. An analogical
search study by Kang and colleagues observed how researchers used retrieved papers to develop ideas for their own problems.
Through think-aloud sessions, the authors examined which levels of abstraction made an analogy useful for adaptation [Chan
et al., 2018, Kang et al., 2022]. Both approaches take a concrete problem or query as input and supply published work that
researchers can inspect.
The unit of transfer can also be a passage or an idea. O’Brien and colleagues created a paired scientific text dataset for
neuroscience and developmental bioelectricity. They compared two language-model approaches through human assessment
of translated passages [O’Brien et al., 2024]. SciMON begins with a research problem or goal, retrieves related publications
and revises candidate directions after checking for overlap with the literature. Its evaluation examines novelty and technical
depth at the idea level [Wang et al., 2024].
Evidence can change as an idea moves from a written proposal to implementation. Si and colleagues found that blinded
expert reviewers gave model-generated NLP research proposals higher novelty ratings than expert-written proposals. In
a follow-up, researchers implemented assigned ideas and independent experts evaluated the resulting projects. Scores fell
more for model-generated proposals between those two stages. Judgments about the novelty of a written plan and the
quality of its implementation therefore merit separate endpoints [Si et al., 2025, 2026].
2.3
The FieldShifter corpus
FieldShifter takes an ordered pair of field descriptions as the unit of generation. The same workflow asks how a source field
applies to a target field and develops its response into hypotheses, methods and a proposed program of work. Requiring
an artifact at each stage makes it possible to examine how a draft states a relation, carries it into a study design and
incorporates it into a funding plan.
Enumerating the full roster gives each field the same number of assignments in the source and target roles and includes
both directions of each cross-field comparison. Self-pairs show what the same workflow writes when the two roles receive the
same description. The analysis asks how much the resulting lengths vary by pair type, direction and field role. Testability
and scientific plausibility are separate questions addressed in the proposed evaluation design.
6

## Page 8

3
Study design and generation protocol
3.1
Field roster and unit of analysis
The roster 𝐹contains 31 synthetic field descriptions. The generator assigns each description to both the source and target
roles in a fixed design. For 𝐾= |𝐹|, eq. 1 gives the planned cohort 𝒫. Its off-diagonal cells are cross-field directions and
its diagonal cells are self-pairs. In a self-pair, the same description occupies both roles in the shared framing prompt.
𝒫= 𝐹× 𝐹,
|𝒫| = 𝐾2,
|{(𝑖, 𝑗) ∈𝒫∶𝑖≠𝑗}| = 𝐾(𝐾−1).
(1)
3.2
Stage coverage and artifact admission
Definition 1 (Admitted stage artifact). An artifact is admitted at an observation time when the verified snapshot
indexes it by ordered pair and stage, its stored content matches the recorded digest and word count, and the pair has its
prerequisite artifacts in the same snapshot.
Let 𝐼𝑠(𝑖, 𝑗) equal one when the snapshot contains an artifact for ordered pair (𝑖, 𝑗) at stage 𝑠that meets the admission rule,
and zero otherwise. The count 𝑁𝑠and coverage 𝐶𝑠at that observation time follow eq. 2.
𝑁𝑠= ∑
(𝑖,𝑗)∈𝒫
𝐼𝑠(𝑖, 𝑗),
𝐶𝑠= 𝑁𝑠
|𝒫|.
(2)
A zero records that the stage has no admitted artifact. That can arise from unattempted work, unmet prerequisites, a
rejected response or an incomplete assembly. The complete matrix contains an admitted artifact for every pair at every
reported stage.
Proposition 1 (Stage coverage is nested). For a verified snapshot, 𝑁grant ≤𝑁dissertation ≤𝑁outline ≤𝑁shift. The
admission rule applies to each pair, and summing its stage indicators gives the ordering in the counts. The common planned
denominator carries the same ordering to the coverage fractions.
3.3
Building the research drafts
Each pair begins with two role-labeled excerpts from the pinned field descriptions and a shared framing prompt. The
first request asks for a mapping between fields, falsifiable hypotheses and evidence that would refute them. The second
request builds a PhD dissertation outline from the accepted field shift. The workflow constructs ten chapters, each from
six separately generated sections. Section prompts carry forward the shift and outline along with limited excerpts of earlier
chapters and preceding sections. The completed dissertation draft assembles all chapters in order.
The grant stage generates six sections using the outline and excerpts from the assembled chapters. The sections cover aims
and significance, research design, feasibility, evaluation, ethics and resources. The workflow produces one application-style
proposal per pair for a generic opportunity.
3.4
Hosted generation and verification
The hosted run records the requested OpenRouter alias and the concrete model identifier returned by the provider. The
first accepted response establishes the identifier for subsequent requests. Generation settings govern reasoning effort and
the output budget. A response is accepted after a normal stop when it has a positive completion-token count and meets
the minimum word count for that step.
Each accepted response is checkpointed with its text, content digest, word count, token count and client-recorded request
time. An assembled artifact sums the times and token counts of its component requests. Before rendering, the build
matches the expected roster, reconstructs stage counts from pair records, checks file contents against their records and
verifies prerequisite ordering. These checks establish whether each draft exists in the recorded form. Accuracy, coherence
and scientific validity require review of the content.
7

## Page 9

4
Matrix results
The verified corpus covers all 961 ordered pairs at each stage.
Run openrouter-31x31 uses the OpenRouter alias (served as z-ai/glm-5.3-flash) and generation revision 1002160ce9
11755df15454f6954036d460bc80ed. Observed at 2026-12-05 08:18:50+00:00.
4.1
Stage coverage
The counts in tbl. 1 use the entire roster as the planned denominator at each stage, as in eq. 2. A dissertation or grant counts
once its assembled document meets the admission rule. Pairs qualify for successive rows according to the stage-nesting
property.
Table 1: Verified artifacts and planned counts by stage in the supplied run snapshot.
Stage
Verified outputs
Planned outputs
Domain shift
961
961
Dissertation outline
961
961
Dissertation draft
961
961
Grant proposal draft
961
961
See fig. 1.
Figure 1: Draft length by direction. Each cell shows the percent difference from the median word count for its document
type. Marginal strips summarize target columns above and source rows at right on the same scale. Diagonals are self-pairs
and grey denotes an unavailable document. Colorbar extensions identify values beyond the display limits.
4.2
Variation in artifact size and request time
Dissertation drafts had a median length of 32,456 words (middle half 31,829–33,106, n = 961). Grant proposals had a
median length of 3,147 words (middle half 3,068–3,244, n = 961).
8

![page9_img1.png](images/page9_img1.png)

## Page 10

Length is the whitespace-delimited word count of a verified artifact, including headings in assembled documents. The client
records elapsed time for each accepted request. An assembled document sums those times across its components. Run wall
time measures the calendar interval from launch to the terminal observation. That interval can include rejected attempts
and pauses, and concurrent requests can contribute to summed request time over the same part of the run.
See fig. 2.
Figure 2: Cumulative distributions of verified word counts and summed accepted request time. At any horizontal value,
the height of a curve gives the share of available stage artifacts at or below that value. Logarithmic axes accommodate
different output scales. Dots mark medians.
The dissertation and grant protocols prescribe different numbers of sections.
The length and request-time summaries
describe each format under its own protocol.
4.3
Cross-field and within-field drafts
We compare word counts between cross-field directions and self-pairs separately for dissertation and grant drafts. Self-pairs
occupy the matrix diagonal and use the same field description in both prompt roles. All other cells use different descriptions.
In the full grid, each field appears equally often as a source and a target within each group. The cross-field group contains
more pairs.
Dissertation drafts had a median length of 32,961 words for same-field pairs (𝑛= 31) and 32,432.5 words for cross-field
pairs (𝑛= 930). Grant proposals had a median length of 3,178 words for same-field pairs (𝑛= 31) and 3,147 words for
cross-field pairs (𝑛= 930).
See fig. 3.
These distributions describe the corpus under the shared prompt. The groups differ in whether the two supplied descriptions
match. Their lengths can reflect prompt repetition, subject matter or how the model handles a proposed mapping. The
comparison leaves open whether a draft formulates a valid or useful transfer.
4.4
Reciprocal comparisons
For each pair of distinct fields with artifacts in both directions at stage 𝑠, let 𝑤𝑠(𝑖, 𝑗) and 𝑤𝑠(𝑗, 𝑖) be their verified word
counts. The signed contrast in eq. 3 expresses the length difference relative to the mean of the two directions. The figure
reports it as a percentage.
𝑑𝑠(𝑖, 𝑗) =
𝑤𝑠(𝑖, 𝑗) −𝑤𝑠(𝑗, 𝑖)
mean{𝑤𝑠(𝑖, 𝑗), 𝑤𝑠(𝑗, 𝑖)},
𝑖≠𝑗,
𝐼𝑠(𝑖, 𝑗)𝐼𝑠(𝑗, 𝑖) = 1.
(3)
9

![page10_img1.png](images/page10_img1.png)

## Page 11

Figure 3: Word counts for same-field and cross-field pairs, with each document type on its own word scale. Markers show
medians, thick bands span the interquartile range and thin lines span the tenth to ninetieth percentiles. Each row reports
its number of admitted drafts.
The absolute contrast describes the size of the difference once per matched unordered pair. The signed contrast retains which
direction is longer. For a focal field, a positive value means its outgoing artifact is longer than its reciprocal artifact. Field
summaries use the median and the tenth to ninetieth percentile across matched partners. Each matched pair contributes
opposite signs to the summaries of the two fields, and comparisons with a common field share its description.
See fig. 4.
10

![page11_img1.png](images/page11_img1.png)

## Page 12

Figure 4: Reciprocal length differences. The cumulative curves count each unordered pair of distinct fields once when
both directions are available. Signed profiles show medians and the tenth to ninetieth percentile for fields with the largest
absolute stage medians. Positive values indicate longer drafts with the indicated field as source.
5
Text volume across field roles
5.1
A balanced decomposition
The directed matrix repeats each field equally often as source and as target. This makes it possible to describe how much
length dispersion is summarized by each role’s average while keeping the same roster for both roles. Apply the decomposition
separately to dissertation and grant word counts and retain the self-pairs. Write 𝑤𝑖𝑗for the count in row 𝑖and column 𝑗,
𝜇for the grand mean, 𝑎𝑖for the centered source mean, and 𝑏𝑗for the centered target mean. Equation eq. 4 defines the
remainder 𝑒𝑖𝑗.
𝑤𝑖𝑗= 𝜇+ 𝑎𝑖+ 𝑏𝑗+ 𝑒𝑖𝑗,
𝑎𝑖= 𝑤𝑖⋅−𝜇,
𝑏𝑗= 𝑤⋅𝑗−𝜇.
(4)
The centered source and target terms each sum to zero. Each row and column of the remainder also sums to zero. The
cross-products therefore vanish, giving the squared-dispersion identity in eq. 5 for 𝐾fields. Dividing each term on the right
by the total gives its share when the total is nonzero.
∑
𝑖,𝑗
(𝑤𝑖𝑗−𝜇)2 = 𝐾∑
𝑖
𝑎2
𝑖+ 𝐾∑
𝑗
𝑏2
𝑗+ ∑
𝑖,𝑗
𝑒2
𝑖𝑗.
(5)
5.2
Length across the two document types
Dissertation length had 15.2% of its squared dispersion in source averages and 11.4% in target averages. The remainder
accounted for 73.4%. Grant proposal length had 7.2% of its squared dispersion in source averages and 4.0% in target
averages. The remainder accounted for 88.8%. Across ordered directions, paired dissertation and grant word counts had a
Pearson correlation of 0.24.
The remainder includes any departure from additive role averages, including pairing-specific structure and variation across
completions. With one realized document per cell, those sources of variation cannot be estimated separately. The paired-
length association is descriptive for the fixed roster. Both documents inherit elements of the same generation chain, and
each field appears in many pairs.
The figure reports their observed association without treating pairs as independent
experimental replicates. Substantive depth, feasibility, and evidentiary quality require direct review of the drafts.
11

![page12_img1.png](images/page12_img1.png)

## Page 13

Figure 5: Structure in draft length. Panel A partitions the total squared deviation from each document type’s grand mean
into source averages, target averages, and the remainder. Panel B pairs the dissertation and grant word counts for the same
ordered direction. The association summarizes text volume across the observed roster.
6
Reproducibility and interpretation
6.1
Reconstructing the reported results
The run records the generation revision, field-description hashes, framing prompt and model configuration. Its summary
indexes completed artifacts by ordered pair and stage. Readers can recalculate coverage, lengths and paired comparisons
from that summary.
The study matrix locates the records for each direction.
The artifact digests identify the exact
underlying documents.
This manuscript renders from FieldShifter revision 097080a9d20805ccb644674f108f45f86c3fe787. The versioned study
source provides the manuscript and analysis code. The final build validated the retained artifacts, recomputed the figures
and injected the observed values into the paper. The artifact manifest and rendered provenance identify the PDF and
HTML outputs [Research Template Team, 2026]. Repeating generation requires the recorded model, prompt and input
bindings. The hosted service can change both generated text and elapsed time.
6.2
Scope of inference
The measured outcomes describe this finite roster and generation protocol. Using a different description under the same field
name or changing the prompt could change its apparent role in the matrix. Reciprocal outputs share the same descriptions
with roles reversed. Other pairs can share a source or target, and dissertation and grant drafts from one pair share earlier
generated material. Generalizing beyond the roster would require a sampling model that accounts for these dependencies,
as in analyses of dyadic data [Aronow et al., 2015].
Word counts capture how much text the workflow generated under its prescribed document structure. Claim accuracy,
agreement with cited evidence, consistency across sections and budget feasibility are separate properties that require
content review. The same distinction applies to balancing the roster. Every field has a self-pair, but its prompt still assigns
two roles and explicitly asks for a mapping. A target-only baseline must be generated under its own prespecified conditions.
6.3
Prospective benchmark for transfer
The benchmark asks whether a proposal can formulate a more testable hypothesis when given a specific source method.
Before generation and scoring, freeze the field descriptions, target briefs, prompt templates, model identifier, completion
budget, acceptance rules and sampling plan. Sample across both field roles and keep both directions of selected cross-field
pairs together. The unit of evaluation is the pair of drafts generated for the same target brief under the two conditions. A
manifest binds the assignments, input files and artifacts by digest so reviewers can trace each score to the underlying text.
12

![page13_img1.png](images/page13_img1.png)

## Page 14

In the transfer condition, give the assigned source description and ask for a mapping to the target problem. In the target-only
condition, give the target brief and the same document outline with a general request for a research plan. Both conditions
use the same target materials, model and completion budget.
Mask condition labels and generation provenance from
independent target-domain raters, present the same sections within a common review budget and randomize presentation
order. Ask raters to guess the condition before unmasking so the study can report how well blinding held.
The primary comparison is the paired difference in testability for the same target brief. Prespecify rubric items for a
measurable outcome, an informative comparator and an observation that would count against the main hypothesis. Have
raters identify the passage supporting each score. Rate feasibility and prior-art novelty separately, using an independent
literature search for novelty. For transfer drafts, assess how faithfully the proposed mechanism preserves the specified
source relation. Report agreement among raters, generation and review attrition by condition, and the number of brief
comparisons that can be scored.
Preserve reciprocal pairing and account for shared fields and repeated raters when
estimating uncertainty.
The contrast jointly tests supplying a source and asking the model to transfer it. The benchmark outcome is a rating of a
written plan. A separate execution assessment would record implementation costs, protocol deviations and results against
measurable success criteria for a prespecified subset. Blinded expert review and separate execution follow-up have precedent
in research-ideation studies [Si et al., 2025, 2026].
13

## Page 15

7
Explore the study matrix
Open the companion evidence matrix
Rows supply the source field and columns identify the target field. Each pair page reports stage word counts, recorded
token counts, request times and SHA-256 digests. The reversed direction is linked from each off-diagonal pair page. Open
the PDF from the extracted companion archive to use the cell links. The paper DOI leads to the archive download.
Target field (columns)
01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
01 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
02 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
03 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
04 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
05 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
06 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
07 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
08 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
09 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
10 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
11 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
12 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
13 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
14 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
15 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
16 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
17 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
18 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
19 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
20 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
21 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
22 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
23 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
24 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
25 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
26 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
27 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
28 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
29 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
30 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
31 • • • • • • • • • • • • • • • • • • • • • • • • • • • • • • •
Source field (rows)
self
both drafts
one draft
unavailable
01 ATM Transaction
02 Astronomy
03 Biology
04 Blockchain
05 Bucky Fuller
06 Chemistry
07 Cognitive Security
08 Cooking
09 Entomology
10 Exercise
11 FEP-ActInf
12 Fabric
13 HealthCare
14 Hospitality
15 Hymeoptera
16 Intelligent Soft Matter
17 Logistics
18 MitoBiology
19 Negotiation
20 Neuroscience
21 NonScience WaysOfKnowing
22 Physical Security
23 PredictionMatterExpertise
24 Python
25 Quantum-Computation
26 RSA
27 RxInfer
28 Spatial Web
29 Traditional Wisdom
30 Video Games
31 William-Blake
14

## Page 16

References
Peter M. Aronow, Cyrus Samii, and Valentina A. Assenova. Cluster–robust variance estimation for dyadic data. Political
Analysis, 23(4):564–577, 2015. doi: 10.1093/pan/mpv018.
Joel Chan, Joseph Chee Chang, Tom Hope, Dafna Shahaf, and Aniket Kittur. SOLVENT: A mixed initiative system for
finding analogies between research papers. Proceedings of the ACM on Human-Computer Interaction, 2(CSCW):1–21,
2018. doi: 10.1145/3274300.
Dedre Gentner. Structure-mapping: A theoretical framework for analogy. Cognitive Science, 7(2):155–170, 1983. doi:
10.1207/s15516709cog0702_3.
Hyeonsu B. Kang, Xin Qian, Tom Hope, Dafna Shahaf, Joel Chan, and Aniket Kittur. Augmenting scientific creativity with
an analogical search engine. ACM Transactions on Computer-Human Interaction, 29(6):1–36, 2022. doi: 10.1145/3530013.
Thomas O’Brien, Joel Stremmel, Léo Pio-Lopez, Patrick McMillen, Cody Rasmussen-Ivey, and Michael Levin. Machine
learning for hypothesis generation in biology and medicine: exploring the latent space of neuroscience and developmental
bioelectricity. Digital Discovery, 3(2):249–263, 2024. doi: 10.1039/D3DD00185G.
Research Template Team.
docxology/template:
Research project template,
2026.
URL https://github.c
om/docxology/template/tree/8b2af45ba858e8419e1d9452610c261344ee8e6c.
Renderer revision
8b2af45ba858e8419e1d9452610c261344ee8e6c.
Chenglei Si, Diyi Yang, and Tatsunori Hashimoto. Can LLMs generate novel research ideas? a large-scale human study
with 100+ NLP researchers. In International Conference on Learning Representations, 2025. URL https://proceedings.
iclr.cc/paper_files/paper/2025/hash/ea94957d81b1c1caf87ef5319fa6b467-Abstract-Conference.html.
Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The ideation–execution gap: Execution outcomes of LLM-generated
versus human research ideas. In International Conference on Learning Representations, 2026. URL https://openreview
.net/forum?id=Fllp8l6Puy.
Brian Uzzi, Satyam Mukherjee, Michael Stringer, and Ben Jones. Atypical combinations and scientific impact. Science,
342(6157):468–472, 2013. doi: 10.1126/science.1240474.
Qingyun Wang, Doug Downey, Heng Ji, and Tom Hope. SciMON: Scientific inspiration machines optimized for novelty.
In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
pages 279–299. Association for Computational Linguistics, 2024.
doi: 10.18653/v1/2024.acl-long.18.
URL https:
//aclanthology.org/2024.acl-long.18/.
15


---
*Extraction method: pymupdf*
