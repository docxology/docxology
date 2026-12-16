# Full Text: Retrieval and temporal validity in a synthetic case-law archive

> Extracted from `gnn-domain-case-law.pdf`

---

## Page 1

Retrieval and temporal validity in a
synthetic case-law archive
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247936

## Page 2

1
Recall with three reads
Figure 1: On four defined starter queries, lexical and sequential retrieval tie on mean recall.

## Page 3

2
Reciprocal rank with three reads
Figure 2: Lexical and sequential retrieval find an eligible reference with the first read in each defined starter query.
2

## Page 4

3
Rare-reference recall
Figure 3: Lexical and sequential retrieval tie at 87.5% mean rare-reference recall across four defined queries.
3

## Page 5

4
Recall with ten reads
Figure 4: Lexical and sequential retrieval each find all three eligible references in the single expanded query.
4

## Page 6

Contents
1
Recall with three reads
1
2
Reciprocal rank with three reads
2
3
Rare-reference recall
3
4
Recall with ten reads
4
5
Abstract
7
6
Introduction
7
6.1
Finding fictional opinions and applying fictional rules . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
Methods
8
7.1
Buying reads from a versioned archive . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Details of the earlier synthetic controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.3
Read-budget sensitivity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.4
Pool size and dependence on wording . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
What is a second measurement worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.6
Term weighting and leaked graph features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.7
Same-day text in corpus statistics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.8
Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8
Results
11
8.1
Adaptive purchasing against historical BM25
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8.2
Earlier fixed-budget retrieval experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.3
Coverage by read budget . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
Query perturbations at fixed cost . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.5
Optional sensing control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.6
A stronger text baseline and a matched leakage comparison . . . . . . . . . . . . . . . . . . . . . . . .
13
8.7
Candidate filtering leaves a text leakage path . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9
Interpretation of the original control
14
9.1
Scope of the earlier controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10 Two linked experiments
15
10.1 Reading fictional archives across time-locked query families
. . . . . . . . . . . . . . . . . . . . . . . .
15
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.2 Fictional precedent validity and delayed supersession . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
11 Independent validation
19
11.1 Study I. Time-locked retrieval across query families . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
11.2 Study II. Historical validity under supersession . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
12 Prospective replication and sensitivity
20
12.1 Time-locked retrieval across query families . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
12.2 Historical validity under supersession . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13 Exploratory sensitivity of the comparisons
21
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.2 Citation credits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.3 Authority loss avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
5

## Page 7

13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.6 Finding a document and establishing its temporal status . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14 Reproduction and interpretation
23
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.6 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.7 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.8 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
6

## Page 8

5
Abstract
Following a clue in an opened opinion may improve retrieval, yet following a visible chain of updates can lead to an
obsolete rule. We separated these questions in a fictional case archive. A preregistered replication used 512 fresh
paired worlds per study. Under stress, clue-guided search gained 1.465 citation credits per query (paired standard
error 0.1439), and temporal traversal reduced penalized retrieval loss by 0.1523 (0.06377). Better clues recovered
part of the search advantage lost to ambiguous vocabulary. When updates could still be withheld, clearing reporting
delays reversed the estimated ranking of the temporal policies. These findings concern the archive’s explicit rules for
observability and validity. A real evaluation would require independent dates of availability, legal effect and scope.
6
Introduction
A historical index gates both what can be returned and what may enter a ranking feature. It also matters which
later discoveries become available after a reader opens a document. We ask whether an adaptive reader can use
those discoveries to buy useful subsequent reads, including cheaper access through a disclosed historical reference.
The comparison matches the temporal view, cost schedule and maximum budget across policies, and includes a
purchasing ablation that never updates its issue belief.
A historical retrieval system should reproduce the evidence that a reader could have obtained at a chosen date.
A citation graph assembled retrospectively can violate that constraint. Later opinions may increase the apparent
importance of older ones, and bibliographic data can appear after a document’s publication. Filtering the returned
opinion dates after computing graph features still allows those later links to change rank. Decision and publication
days also answer different questions.
A decision day identifies when an opinion was decided, while publication
determines entry to this experiment’s document universe.
We ask which earlier opinion a reader should open when the budget allows only a few full reads. We treat previously
disclosed references as additional evidence after each read. This makes it possible for two policies to start from the
same eligible set and end with different paths. Reciprocal rank measures how early a path first finds a reference,
while recall measures how much of the held-out reference set it covers. We also vary the number of allowed reads for
each fixed query to see whether policies that tie at the reported budget identify the same kinds of references early.
The graph baseline uses raw in-degree. It belongs to a broad family of link-based rankers exemplified by PageRank,
which propagates weight over links [Page et al., 1999]. The specific graph statistic and its timing are both observable
here.
The additional uncertainty term uses binary Shannon entropy [Shannon, 1948]. It gives an intermediate reference
propensity a higher exploration bonus, alongside a separate preference for higher propensity. Propensities coordinate
ranking and do not represent probabilities fitted to judicial choices. Our evidence is a deliberately small synthetic
pilot focused on how models see historical data. A real extension could investigate timestamp coverage and licensing
for sources such as the CourtListener network catalogued by Netzschleuder [Netzschleuder, n.d.].
A high score can also reflect a small eligible pool. We therefore compare the observed three-read ranking with the
exact coverage expected by reading at random within each snapshot. A separate deletion experiment asks whether
the observed tie depends on the wording left after citation removal.
We compare the simple lexical overlap baseline with a historical BM25 index. BM25 combines the frequency of a
term in the document, its frequency across the corpus and length normalization [Robertson and Zaragoza, 2009].
Those corpus statistics need their own visibility boundary. A stronger lexical comparison helps distinguish gains
from sequential inference from gains available through term weighting. The matched graph intervention measures
the effect of future edges entering a candidate feature. A second test keeps the historical terms and eligible opinions
fixed and changes the unpublished text from which BM25 computes frequencies. It asks whether filtering candidates
can conceal text leakage just as it conceals graph leakage.
6.1
Finding fictional opinions and applying fictional rules
Probabilistic relevance ranking connects query terms to a document’s expected usefulness [Robertson and Zaragoza,
2009]. Link-based ranking similarly extracts information from the available graph [Page et al., 1999]. The first
experiment uses a simple term-overlap baseline and tests whether clues disclosed by a read can redirect later purchases.
Both arms receive a time-locked catalogue and the same budget. The clue policy gains mean net credits across the
tested settings, with a smaller gain under greater ambiguity and clue error. The difference could come from sequential
7

## Page 9

clues or from the proposal’s topic-aware starting preference. The matched comparison does not separately estimate
those contributions.
The companion experiment replaces retrieval relevance with a synthetic operative-rule target. Publication, notice
availability, and effectiveness can occur on different dates. The rules coincide in the control where publication and
effectiveness agree. With separated dates, the graph policy lowers average loss in the observed replays, but hidden
notices can make a visible lineage stale.
Recency may approximate validity where delayed effectiveness is rare
or where explicit notices are missing systematically. A discriminating benchmark would have independent writers
author unfamiliar fictional matters and timestamped notices. It could cross topic-aware starting ranks with real
and shuffled read clues, and cross notice visibility with effective-date lags. Agreement across independent curators
would test whether the benchmark labels are recoverable on their own terms, with no inference about real judicial
authority.
6.2
Two questions for independent validation
Does query-family transfer from opened clues improve retrieval under ambiguous fictional vocabularies? Can a time-
aware supersession graph recover the operative fictional rule more reliably than recency? Each question has its own
observation process, score, recovery endpoint and independent generator. The original control provides a separate
point of reference.
7
Methods
The four query terms are fixed. The archive and hidden issue vary by world. Repeating this wording tests sensitivity
to the available opinions, leaving generalization to new search language open.
7.1
Buying reads from a versioned archive
Each query has one of two latent issues and an initially ambiguous term set. Earlier opinion titles expose a group,
while the evaluator samples authored citations at rate 0.85 for matching opinions and 0.15 for other opinions. The
initial issue probability is 0.55 for the first group.
Opening an opinion discloses a noisy issue clue and earlier
outgoing links.
Conditional on the latent issue, clue draws are independent across opinions and separate from
authored-reference draws. The policy assumes clue accuracy 0.80. The development archive has ten eligible opinions.
The held-out archive has fourteen and clue accuracy 0.72, while the policy retains its development likelihood. The
benchmark ranks candidates by historical BM25 and uses any cheaper disclosed access under the same seven-credit
limit. The fixed and adaptive purchase rules share the same initial belief, weights and stop option. The adaptive
rule alone updates the issue belief on released clues.
A document enters the snapshot only after publication and uses the latest text revision strictly before the cutoff. The
snapshot is projected before computing document frequencies, and an edge enters only when its own availability and
both endpoint publication dates precede that cutoff. Each still-unread candidate costs two credits via direct access
or one via an already disclosed link. Let 𝑝𝑖be its current probability of matching the issue and 𝑐𝑖its admissible
access cost. The expected score increment and realized net retrieval credits are
𝑄𝑖= 4[0.85𝑝𝑖+ 0.15(1 −𝑝𝑖)] −𝑐𝑖,
𝑈= 4 |𝑅∩𝐺| −∑
𝑖∈𝑅
𝑐𝑖.
(1)
The purchasing rules choose the highest positive admissible 𝑄𝑖and stop when every available increment is nonpositive
or unaffordable. This is a one-step policy and does not price the option to discover several later links. The evaluator
scores distinct opened opinions against authored reference labels. The secondary loss counts eligible references left
unopened, while recall is undefined when there are none.
Proposition 1 (Historical revisions and the cheaper access option). Adding same-day or later revisions
cannot change the list passed to a strictly historical version selector. For an opinion with the same expected reward
𝑟under direct and follow access, follow alone strictly improves on stopping exactly when its cost is below 𝑟and 𝑟
does not exceed direct cost. The Lean proofs establish the invariance and threshold under their stated conditions.
8

## Page 10

7.2
Details of the earlier synthetic controls
The starter corpus contains twelve invented opinions across the courts of Lark and Mica and the topics of moorings,
signals and permits. Five query records hold out target opinions at their decision days. Four additional opinions
supply an expanded replay with a ten-read budget. Both sets use the same schema and policy parameters. Each
opinion has a publication day 𝑃𝑖distinct from its decision day. Each edge has an availability day 𝐴𝑖𝑗. At query
cutoff 𝑡, the builder forms
𝑆𝑡= {𝑖∶𝑃𝑖< 𝑡},
𝐸𝑡= {(𝑖, 𝑗) ∶𝑖, 𝑗∈𝑆𝑡, 𝐴𝑖𝑗< 𝑡}.
(2)
Missing dates fail eligibility. Strict inequality withholds same-day opinions and edges because the fixture cannot
establish intraday order. The frozen digest includes the canonical eligible rows, eligible edge days and cutoff. The
text index and in-degree are computed from those rows.
We strip declared aliases and supported fictional citation strings before tokenization. Let 𝑄be the set of retained
query terms and 𝑇𝑖the candidate’s term set. The lexical score is 𝐿𝑖= |𝑄∩𝑇𝑖|/|𝑄|, with score zero for 𝑄= ∅.
The chronological, lexical and graph policies rank by publication day, 𝐿𝑖and frozen in-degree 𝑔𝑖, respectively. Ties
resolve by descending publication day and then descending identifier. A read reveals the candidate’s text, topic and
visible outgoing edges. Reads and follows both cost one document slot.
Let 𝑚𝑖indicate a matching court and 𝑤𝑖count already-read opinions with visible links to 𝑖. The sequential policy
computes
𝑂𝑖= 0.2
0.8(1 + 3𝐿𝑖)(1 + 0.25 min(𝑔𝑖, 4))1.25𝑚𝑖2𝑤𝑖,
𝑝𝑖=
𝑂𝑖
1 + 𝑂𝑖
.
(3)
The score 𝑝𝑖+ 0.60[−𝑝𝑖log 𝑝𝑖−(1 −𝑝𝑖) log(1 −𝑝𝑖)] combines propensity and entropy in nats [Shannon, 1948]. A
candidate that wins and is reachable from a previously read opinion produces a follow action. The policies stop at
exhaustion of candidates or budget.
Scoring begins with 𝐺, the references of the held-out opinion whose targets lie in 𝑆𝑡. For a set 𝑅of read opinions,
recall is |𝐺∩𝑅|/|𝐺| and reciprocal rank is 1/𝑘for the first matching read, with zero for a miss. Both are undefined
when 𝐺is empty. Rare-reference recall uses 𝐺restricted to historical in-degree at most one. Each column reports
a mean over queries with a defined value. Public traces contain the candidate features, prior observations, chosen
actions, costs and stopping status. Evaluator traces contain the labels and outcomes. A separate scorer traverses
the emitted actions and computes its own outcomes.
7.3
Read-budget sensitivity
We replay each of the five starter queries and the expanded query at every integer budget from zero through ten.
For a given query, each replay uses the same redacted terms, fixed cutoff, eligible snapshot and reference labels. The
policy starts with no prior reads at every budget. A requested budget is an upper bound because a query may
exhaust its candidates first. The analysis scores the actual ordered reads and computes the arithmetic mean across
queries with a defined metric in that cohort. A zero-read run has zero recall when eligible references exist. Queries
with an empty denominator remain undefined at every budget.
7.4
Pool size and dependence on wording
The passive control treats topic match and mismatch as two conditionally independent observations about a single
fixed candidate. Its posterior odds multiply prior odds by the two emission likelihood ratios. In the retrieval model, a
shared query ranks multiple candidates, and a read changes which witnesses are available. Repeating a witness does
not create a second source. The ranking weights are stipulated and no fitted emission model links the two exercises.
For query 𝑞, write 𝑁𝑞for the pool size and 𝑏for the budget. Under uniform sampling without replacement each
document has the same inclusion probability. Linearity of expectation gives, for a nonempty reference set,
𝔼[Recall𝑞] =
1
|𝐺𝑞| ∑
𝑖∈𝐺𝑞
Pr(𝑖∈𝑅𝑞) = min(𝑏, 𝑁𝑞)
𝑁𝑞
.
(4)
9

## Page 11

We keep the original redacted query and separately drop every occurrence of one distinct retained term at a time.
Each replay starts with no reads. We average the minimum recall across variants per query, using only queries with
nonempty reference sets. Choosing the minimum uses labels after replay. It measures sensitivity and cannot serve
as a retrieval policy.
7.5
What is a second measurement worth?
The readings summarize a topic match for a single historical candidate. Their value says nothing about the down-
stream availability of a second reference or the quality of legal reasoning.
We use an auxiliary binary model to separate the value of deciding when to read from the value of a particular
domain policy. The reference emission channel is offered once on either side of its state transition. Each observation
has an illustrative base fee of 0.05 nats. A skipped read leaves the belief unchanged at that instant. Let 𝑏be the
predicted probability of the first state at the final opportunity, 𝐻binary entropy in nats and 𝑐the price of the final
reading. If 𝑏𝑦denotes the posterior after observing 𝑦, the minimum expected terminal loss is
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
7.6
Term weighting and leaked graph features
Definition 1 (Historically available ranking statistic). A ranking statistic is historically available at cutoff 𝑡
if it is a function of the redacted query and the eligible snapshot (𝑆𝑡, 𝐸𝑡). For a sequential policy, the statistic may
also depend on reads already made from that snapshot.
In BM25, 𝐹𝑤𝑖counts occurrences of query term 𝑤in opinion 𝑖, and 𝑛𝑤counts documents containing the term.
The mean document length̄ 𝐿and corpus size 𝑁are computed anew in 𝑆𝑡. We use the positive inverse document-
frequency variant and parameter values documented for Lucene’s BM25Similarity [Apache Software Foundation].
With the same deduplicated query terms, native tokenizer and deterministic tie breakers as the overlap policy, the
new score is
𝐵𝑖= ∑
𝑤∈𝑄
log(1 + 𝑁−𝑛𝑤+ 1/2
𝑛𝑤+ 1/2
)
𝐹𝑤𝑖(𝑘1 + 1)
𝐹𝑤𝑖+ 𝑘1(1 −𝑏+ 𝑏𝐿𝑖/̄𝐿),
𝑘1 = 1.2,
𝑏= 0.75.
(6)
Proposition 2 (Filtering candidates does not restore historical features).
Under Definition 1, adding
future documents and edges leaves a historical ranking invariant if they leave the snapshot and query unchanged.
The deterministic score and tie breakers then receive identical inputs. For a sequential policy, the same first action
reveals the same first read, and induction gives identical subsequent actions. If an in-degree feature is built from
later edges before scoring, fixing the eligible candidates does not recover the property. One later edge can raise a
candidate’s degree above a tie threshold without introducing a new candidate.
We test Proposition 2 by replacing only in-degree while retaining the same eligible pool, visible read payload, labels,
cutoff and tie breakers. In the delayed-edge arm, both source and target must belong to 𝑆𝑡but dated edges released
on or after 𝑡enter the degree counts. In the retrospective arm, a later published source can contribute if it differs
from the held-out opinion. The label-inclusive arm also adds edges from the held-out opinion. Filtering the candidate
pool first is common to all four arms, including the historical control. Exact paired mean recall differences use the
four defined starter queries. We recalculate each mean omitting one query at a time to show which claims depend
on a single item.
7.7
Same-day text in corpus statistics
A second intervention keeps the historical candidates, their text, the cutoff and the redacted query fixed. We create
four or sixteen side documents dated at the cutoff, when strict visibility withholds them. Each side document has
10

## Page 12

eight copies of a single word. The matched control uses a filler absent from all queries. For the treatment we repeat
each distinct redacted query term in turn. Both variants have the same document count and mean length at each
injection size. Their document frequency differs for the targeted term. The historical arm recomputes the snapshot
after adding the fictitious rows and must return exactly the original digest and ordering. In the two leakage arms
the side documents enter the BM25 statistics but cannot be returned. We compare rank and recall with the eligible
labels held fixed, retaining undefined recall for the query with no eligible reference.
Proposition 3 (Historical candidates can change rank through external frequencies). At a fixed corpus
size in eq. 6, the positive inverse-document-frequency term strictly decreases with document frequency. For two
candidates with equal positive saturation factors and disjoint single term matches, their order by score is opposite
to their matched terms’ order by document frequency. A statistics-only change that reverses that frequency order
reverses the score ordering even if both candidates remain historically eligible.
Proposition 3 isolates one suﬀicient mechanism for a reversal. The fixture also permits multiple query matches and
uses the full BM25 comparison. The paired neutral arm holds injection size and document lengths fixed to attribute
its contrast to document frequency.
7.8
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
Adaptive purchasing against historical BM25
All scores are net credits per query. Fixed and adaptive refer to the two purchasing rules. The last column subtracts
historical BM25 from adaptive purchasing, with the paired standard error in parentheses.
Regime
Queries
BM25
Fixed
Adaptive
Gain (SE)
Development
64
1.625
6.000
7.094
+5.469 (0.778)
Held-out
128
2.031
5.031
5.633
+3.602 (0.535)
Adaptive minus fixed purchase averaged +1.094 credits (SE 0.436) in development and +0.602 (0.373) in held-out
retrieval. This comparison isolates updating the clue likelihood from the costing and stopping rule. In the larger
held-out archive, adaptive purchase left 4.00 references unopened per query versus 4.13 for fixed buying and 4.84
for BM25. The joint change in archive size and cue accuracy does not separate their effects. The hand control
gives posterior 0.8 from a symmetric 80%-accurate clue and a uniform prior. A matching-group follow has value
4(0.8 ⋅0.85 + 0.2 ⋅0.15) −1 = 1.84 credits. A separate mutation verifies that a same-day text replacement cannot
displace the earlier version.
11

## Page 13

8.2
Earlier fixed-budget retrieval experiments
The starter replay had four distinct cutoffs and five queries, with one to ten eligible candidates per query. Four
queries had eligible reference labels, and each of those had at least one rare reference. Each policy spent three reads
on each defined query. On the fifth query it exhausted the candidate set after one read, and its recall remained
undefined.
Policy
R@3
MRR@3
Rare R@3
R@10
Chronological
.125
.125
.250
.667
Lexical
.917
1.000
.875
1.000
Graph
.208
.375
.000
.667
Sequential
.917
1.000
.875
1.000
The first three metric columns average four defined starter queries. The final column describes one expanded query
over fifteen eligible opinions. R is eligible-reference recall. MRR is mean reciprocal rank. Values are rounded to
three decimals.
The lexical and sequential policies each found seven of eight eligible reference instances. On the other three defined
starter queries they recovered all eligible references. On the permit query the sequential policy used its third read to
follow the old beacon opinion. On the wharf query it missed the same third reference, FC-07, as the lexical policy.
On the expanded query, both policies found all three references, with first hit at rank two. Chronological and graph
each found two references and started with a hit, putting first-hit rank and total recall in different orders.
8.3
Coverage by read budget
The first two recall rates cover all eligible references. The last two restrict recall to rare references, using the same
lexical and sequential policies.
Budget
Lexical
Sequential
Rare lexical
Rare sequential
1
58.3%
58.3%
75.0%
37.5%
2
91.7%
91.7%
87.5%
87.5%
3
91.7%
91.7%
87.5%
87.5%
4
100%
100%
100%
100%
The table averages the four defined starter queries. At four reads both text-aware policies recover FC-07 on the
wharf query, the only eligible reference either missed at three. The fifth starter query remains undefined because its
eligible reference set is empty and its only eligible document is exhausted after one read. On the separate expanded
query the two policies tie on overall recall after two reads at 1/3. Lexical ranking has found one of the two rare
references, while sequential ranking has found zero. Both find all three eligible references by five reads on this fixed
snapshot.
The test suite also evaluates corruptions whose result is known by construction. A full-graph in-degree calculation
would promote FC-03 above the historically highest-ranked FC-02 when future citation rows are added. Rebuilding
the strictly filtered view with those same rows left all four full policy traces unchanged. A September edge between
already published endpoints entered the graph the day after its recorded availability. The independent replay agreed
with the built-in scorer on all twenty starter policy-query outcomes and four expanded outcomes.
8.4
Query perturbations at fixed cost
The uniform baseline averaged 45.8% expected recall at three reads. Both text-aware policies retained 91.7% mean
recall under their worst individual term deletion or the original wording, whichever scored lower for each query. The
tie concealed a directional change. Removing “warning” from the wharf query left lexical retrieval unchanged but
displaced FC-02 with FC-07 at the third sequential read. The sequential policy then found every eligible reference
for this query. The two earlier reads and the historical candidate pool were unchanged.
12

## Page 14

8.5
Optional sensing control
At the base fees the best fixed schedule scored 0.406899 nats and the conditional rule scored 0.391205 nats. The
largest reduction on the fee grid was 0.015694 nats at a multiplier of 1. These scores concern prediction of the binary
state under the specified channels. They cannot be converted to the domain outcome.
Figure 5: Lexical ranking leads on rare references at one read and both policies tie by two reads.
8.6
A stronger text baseline and a matched leakage comparison
BM25 changed the top-three order in three of four defined starter queries relative to lexical overlap. Each query
retained identical first- and third-read recall between those text baselines.
On the one expanded query, BM25
recovered two of three eligible references by three reads, compared with one for both overlap and sequential ranking.
All three methods recovered all three references by ten reads. The expanded query supplies a worked comparison
within a different corpus and budget.
For the starter set we compare recall at three with the historical graph in percentage points and count changes in
the first three positions.
In-degree
Recall
Change
Orders
Historical edges
20.8%
0.0
0 of 4
Include delayed edges
from eligible opinions
45.8%
+25.0
2 of 4
Include later
opinions except the
target
45.8%
+25.0
3 of 4
Include edges from
the target
58.3%
+37.5
4 of 4
The increment for either of the two intermediate arms ranges from zero to 33.3 percentage points across leave-one-
query-out comparisons. The corresponding range for the label-inclusive arm is 16.7 to 50.0 percentage points. These
are sensitivity ranges over the four authored queries.
13

## Page 15

Example 1 (A delayed edge moves an eligible document onto the reading list).
For Q-mooring the
historical graph misses the sole eligible reference, FC-01, in the first three reads. In the delayed-edge arm FC-01
gains one incoming edge and becomes the third read. In the label-inclusive arm its degree rises to five and it ranks
first. Every arm ranks the same eligible document IDs, illustrating Proposition 2.
The matched rankings and metrics (evidence/extension.json) include the degree maps and per-query paths for
all arms.
Figure 6: Every ranking uses the same historical candidates. Later opinions exclude edges from the target opinion
until the final arm.
8.7
Candidate filtering leaves a text leakage path
Adding same-day rows left every historical snapshot digest and correct BM25 order unchanged. Using those rows
for corpus statistics while retaining the historical candidates changed the first choice in two of 52 scored query-term
perturbations relative to equal-length filler. Recall at three changed in two, with both increases equal to one third.
All four changes in first choice or recall involved the wharf query. Another perturbation changed the full order
without moving either endpoint. Sixteen documents repeating “chain” replaced FC-11 with the eligible reference
FC-07 in the third position; repeating “mooring” caused the same change. Repeating “fixture” moved FC-06 into
first place in both injection sizes without changing the three-read coverage. The fixed candidate pool therefore masks
changes to both reading order and apparent performance through the path described by Proposition 3.
9
Interpretation of the original control
The purchasing result combines information from the first read, a different ordering objective and the option to save
access credits. The historical BM25 arm may follow disclosed links at the same lower price, while the fixed purchasing
comparison isolates updating the issue belief. The residual adaptive gain is smaller than the comparison against BM25.
Adaptive purchase forgoes reads with nonpositive expected immediate return, so it can miss a document whose main
value is an informative chain of later references. The cue likelihood also changes in the held-out generator, and its
loss of calibration is deliberately left uncorrected.
An empirical replication would freeze the publication and availability history, timestamp each document version
and graph edge, and prospectively assign cutoff queries to development and evaluation time blocks. The observation
budget should distinguish index construction, opening a full text, and following an already disclosed link. Independent
annotation should separate authored references, retrieved authority and graded relevance. Test that edits after the
cutoff cannot change eligible features. Report paired credit, reads and hit coverage, including queries with no eligible
citations, and disclose the historical documents for which version chronology cannot be established.
14

## Page 16

9.1
Scope of the earlier controls
Lexical and sequential ranking can have the same aggregate recall and still return different references on the first
read. Under a one-read limit, lexical ranking finds more rare references in these starter queries. The rare-reference
difference disappears at two reads on the same queries. Their action paths diverged. On the expanded query the
sequential policy followed a visible citation to an eligible target at read two. Its later follows also reached uncited
opinions. These examples make the cost of following a reference explicit. Adding court, degree, and witness terms
to lexical ranking affected the path and the early mix of references.
The first version provides a narrow temporal guarantee about its input representation. If historical opinion and
edge rows are held fixed, changing exclusively later rows cannot change the eligible view or decisions. It assumes
that the input publication days and first-available edge days are valid, that the historical text does not change after
publication, and that aliases cover the fictional names embedded in queries. In an actual data source, text revisions,
delayed publication and legal citation formats would each require their own evidence and tests. A valid held-out
reference specifies that an opinion was cited. Reasons for citation, legal authority and whether it was useful to the
reader remain open.
The case count and hand-authored topics preclude estimating population effects or uncertainty. A larger experiment
should freeze time-block and court splits and match each policy on the same queries and limits before computing
paired differences against lexical retrieval. The within-query sweep holds the historical view fixed, so its increments
reflect additional reads on these specific paths. The expanded replay uses a different query and corpus and remains a
single example. To test whether following links is useful for rare authorities in a broader setting, a held-out split could
compare the policies at the same first-read budget and report how often a one-read rare-coverage deficit persists when
later reads are allowed. A future test of early stopping would also need a specified loss for reading and a decision
rule with the option to quit while unread candidates remain.
The deletion example makes a distinction between leakage and instability. The wharf snapshot contains exactly
the same information under both wordings. A change in the denominator of lexical overlap affects all candidates
with retained matches, while removing a specific term can reduce overlap selectively. An independent test should
hold court and cutoff fixed, collect paraphrases before revealing citations, and count changes to both read order and
recovery. Stable recall paired with unstable read order would support using the system for set coverage more strongly
than for choosing the first document.
A score gain from delayed edges can look like an improvement in graph ranking even when the documents returned are
entirely historical. In this example the intermediate arms each rely on the same query for the improvement in recall at
three. Their different order-change counts also show that a coverage tie does not imply the same reading experience.
The label-inclusive intervention goes further by admitting a direct signal from the target opinion. Recovering hidden
references in that arm establishes a useful positive control for temporally contaminated evaluation. It supplies no
evidence that a historical reader could have recovered them.
The text intervention isolates a different feature path than the graph experiment. Retaining historical candidates,
texts and labels while changing corpus frequencies reveals a vulnerability even when no citation-derived statistic is
used. The two positive recall changes share the same wharf question and replacement. Repeated words in synthetic
side documents probe the mechanism under controlled lengths. They do not approximate an empirical distribution
of future text. A time-locked index would need a basis for the availability of collection statistics, with a separate
policy for missing publication timestamps and revisions to opinion text.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Reading fictional archives across time-locked query families
Time-locked retrieval tests whether a citation can be recovered from the information available when a query is issued.
The parent experiment uses a versioned fictional archive and a compact pair of issues. This extension expands the
query vocabulary across families of fictional disputes and studies how lexical ambiguity affects a bounded reading
policy. Every catalogue, query, label, and clue is generated for this experiment.
15

## Page 17

A world draws a query family and a target issue within that family. Eligible opinions have two issue groups and
can acquire later text revisions. Both arms index only opinions published strictly before the query date and use the
latest eligible text for each opinion. They see the same question, dated catalogue, and group metadata. Opening an
opinion incurs a charge and releases a noisy clue about the target issue. Authored citation labels are evaluator data.
Given the clue 𝑐and nominal clue accuracy 𝑞, the posterior odds for issue one become
𝑂next = 𝑂prior (
𝑞
1 −𝑞)
2𝑐−1
.
(8)
The term-ranking arm fixes its priority by token overlap and uses the same access quota.
The clue-based arm
initializes odds from issue vocabulary, updates its estimate only after each open, and prioritizes opinions by estimated
hit probability with a lexical tie break. Scoring awards credits for distinct authored citations read and subtracts
charges. The residual count records eligible citations left unread.
Matched conditions expand the number of query families and increase lexical overlap between groups. The stress
condition combines more ambiguity with weaker clues and an earlier archival boundary.
Clue-based replanning
should be useful when early reads resolve enough ambiguity to redirect later reads. Increasing the number of lexical
families alone does not establish transfer beyond the provided issue dictionaries.
The authored labels measure retrieval against a designed benchmark. A subsequent validation would commission
independent writers to construct unseen fictional disputes, release their opinion histories with timestamped revisions,
and obtain blinded reference judgments. Query families would be held out as groups, with coverage, budget use, and
misses reported per family.
10.1.1
Paired estimates
The comparator is family term rank. The proposed rule is clue replan. The score measures net fictional citation
credits per query, with higher scores preferred. The difference subtracts the comparator from the proposed rule. The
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
0.4062
4.203
3.797
0.4132
18
Mechanism
128
0.7891
3.391
2.602
0.2628
48
Stress
128
1.547
2.672
1.125
0.2824
54
Under stress the mean favors the proposed rule. The proposed rule improves the score in 51 stress worlds and worsens
it in 23. Stored decision records differ in 102 worlds. The recovery measure is defined as follows. Eligible authored
citations that were left unread. Its stress means are 1.57 for the comparator and 1.195 for the proposal.
Fictional authorship labels encode a designed retrieval target with no legal interpretation.
10.2
Fictional precedent validity and delayed supersession
A catalogue can contain a successor opinion before the date on which it replaces an earlier rule. The visibility of the
successor opinion and the visibility of its effective-date notice are separate events. This study tests how those dates
interact when an investigator must return the operative fictional rule at a historical cutoff. Each world contains
several independent scopes and an ordered lineage of fictional rules within each scope.
The evaluator constructs the operative rule by starting with the initial rule and applying the longest consecutive
prefix of changes that have taken effect. An edge carries the successor’s publication date 𝑝, the effective date 𝑒, and
the date 𝑟when the notice is released into the public archive. A policy at cutoff 𝑇can follow an edge only when its
endpoints are visible and
𝑝< 𝑇,
𝑒< 𝑇,
𝑟< 𝑇.
(9)
The most-recent-publication policy returns the latest published opinion in the requested scope. The supersession
policy follows only the visible, effective prefix.
It stops when the next transition is absent or not yet effective.
Evaluator truth depends on publication and effectiveness, including effective changes whose notices have not yet
appeared in the archive.
16

## Page 18

The matched mechanism control makes effectiveness and notice release coincide with publication. The stress setting
introduces longer effective-date delays and makes more notices unavailable at the queried date. Supersession-aware
retrieval should help when a visible opinion is scheduled to supersede later. It can return a stale rule when an effective
change is unobservable. Both arms incur the same penalty for returning a rule other than the evaluator’s operative
answer.
The authored lineages exclude branching authority, competing jurisdictions, and ambiguity about what a notice
changes. An empirical validation of the workflow could use a separately maintained fictional archive with indepen-
dently authored successor relationships and release times. Blinded adjudicators would build the operative timeline
independently of the policy, and held-out scoring would stratify errors by future effectiveness, delayed notices, and
chain length.
10.2.1
Paired estimates
The comparator is latest publication.
The proposed rule is effective supersession.
The score measures retrieval
error with invalid-authority penalty, with lower scores preferred. The difference subtracts the comparator from the
proposed rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
1
0.75
-0.25
0.1809
30
Mechanism
128
0
0
0
0
128
Stress
128
1.469
1.172
-0.2969
0.1237
63
Under stress the mean favors the proposed rule. The proposed rule improves the score in 42 stress worlds and worsens
it in 23. Stored decision records differ in 117 worlds. The recovery measure is defined as follows. Indicator that
the selected rule differs from the operative rule. Its stress means are 0.7344 for the comparator and 0.5859 for the
proposal.
One ordered lineage per scope and no ambiguity in authored supersession statements.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
17

## Page 19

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
Retrieval
0.574
0.3966
−1.477
0.3447
Validity
0.001938
0.327
0.2969
0.1227
The retrieval advantage contracts when the query mix changes. In the validity experiment the two rules tie throughout
the mechanism setting. They separate under delayed effective dates. A retrospective evaluation would need the text
visible to a reader on the query date, including notices released later, with those later records reserved for scoring.
JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
18

## Page 20

11
Independent validation
Replanning improved retrieval.
The second comparison depends on whether effective changes are visible.
The
simulation supplies no legal conclusions. In the following table, study I measures net citation credits and study II
measures penalized retrieval error. A positive gain favors the proposed policy. Each row has 512 paired comparisons.
SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
3.111
0.1423
314
187
11
I ⋅stress
1.371
0.1326
220
233
59
II ⋅mechanism
0
0
0
512
0
II ⋅stress
0.2305
0.06234
160
251
101
11.1
Study I. Time-locked retrieval across query families
The Okapi experiments at TREC-3 investigated query expansion and term selection after relevance feedback [Robert-
son et al., 1994]. In this archive an opened record instead releases a probabilistic clue about an issue group. The
investigator can revise the next reading choice while the evaluator retains the relevance labels until scoring.
Adding families with interchangeable vocabulary tests relabeling invariance. A separate transfer experiment fits a
relevance table on 256 development queries from four families, then ranks records for 128 queries drawn from two
disjoint families. The table uses revision status, query length and lexical overlap. Each cell starts with one success
and one failure. No test labels or family identifiers enter its estimates.
With literal document vocabulary the transferred ranker earns 2.859 more credits per query than overlap alone
(paired standard error 0.295). Replacing one term from each issue group with a document-only alias changes the
difference to −0.539 (0.143). A separate ablation holds the clue likelihood at one half. Restoring the clue updates
adds 0.586 credits over this prior-only policy under literal wording and 0.539 under aliases. The latter policies retain
the authored group metadata, which gives them an advantage when surface terms differ.
An archive evaluation should hold out entire vocabulary families and issue dates, audit which group labels are
available at query time and obtain independent relevance judgments before scoring. These fictional credits measure
retrieval alone.
Stress changed the mean gain by -1.74 (paired SE 0.1577). The complete policy outputs differed in 404 mechanism
worlds and 390 stress worlds.
The recovery endpoint was eligible authored citations that were left unread.
Its
proposed-minus-comparator contrast was -1.037 under the mechanism and -0.457 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.4291 to 0.4284.
11.2
Study II. Historical validity under supersession
LegisSearch encodes amendments as graph edges and uses publication dates to recover versions of legislative text
[Colombo et al., 2025]. In the fictional archive the publication of a successor, the effective date of a change and the
release of its notice can differ. Separating these events makes it possible to measure errors due to an incomplete
record in a single ordered lineage.
An independent evaluator follows the chain of published and effective changes using the complete archive.
The
policy receives only notices released before the cutoff. Four states per change distinguish unpublished successors,
published but pending successors, effective successors with withheld notices and effective successors with visible
notices. Enumerating the 256 state sequences of a four-edge lineage yields population error probabilities for both
policies.
At cutoff ten and a maximum lag of two, ranking by recency has error probability 0.500. The graph makes no
errors with full notice disclosure, but its error rises to 0.773 when each notice has a 0.35 withholding probability. At
maximum lag four and the same withholding probability the graph error is 0.701 against 0.790 for recency. Delayed
effectiveness creates a role for the graph while omitted notices can sever an otherwise valid chain. With immediate
effectiveness and complete disclosure the policies coincide.
19

## Page 21

A retrospective retrieval benchmark should reconstruct separate publication and release clocks from version histories.
Independent annotators would establish the cutoff-specific reference lineage using a complete archive.
Evaluate
withheld notices by scope and date before testing more complex branching histories.
Stress changed the mean gain by 0.2305 (paired SE 0.06234). The complete policy outputs differed in 0 mechanism
worlds and 481 stress worlds. The recovery endpoint was indicator that the selected rule differs from the operative
rule. Its proposed-minus-comparator contrast was 0 under the mechanism and -0.1152 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.3123 to 0.312.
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
Time-locked retrieval across query families
Can better opened clues compensate for an expanded vocabulary of competing query families?
The diagnostic
changes clue_accuracy from 0.64 to 0.84. We measure gain in net fictional citation credits per query.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
2.959 (0.1459)
306
191
15
74
Stress
1.465 (0.1439)
214
245
53
110
Restored
2.361 (0.1402)
269
222
21
92
Stress minus mechanism was −1.494 (0.152). Restoration minus stress was 0.8965 (0.08403). The recovery endpoint
was eligible authored citations that were left unread. Its stress difference, proposed minus baseline, was −0.4883
(0.04797).
Restoring clue accuracy recovered some of the advantage lost under lexical ambiguity. Distinct reading sequences
often recovered the same amount of relevant material. A path difference alone overstates how often the score changed.
Decision boundary. Within the remaining read budget, additional eligible reads raise utility exactly when the
reward for newly discovered relevant records exceeds the number of added reads. At equality, recall can improve
while utility stays fixed.
12.2
Historical validity under supersession
How much temporal error persists after removing reporting delay while some updates remain withheld? The diag-
nostic changes lag from 4 to 0. We measure gain in retrieval error with invalid-authority penalty.
20

## Page 22

Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0 (0)
0
512
0
0
Stress
0.1523 (0.06377)
154
243
115
203
Restored
−1.512 (0.03801)
0
125
387
0
Stress minus mechanism was 0.1523 (0.06377). Restoration minus stress was −1.664 (0.0566). The recovery endpoint
was indicator that the selected rule differs from the operative rule. Its stress difference, proposed minus baseline, was
−0.07617 (0.03189).
Removing lag while leaving some updates withheld reversed the ranking. A rule that respects the visible graph can
be confidently wrong when the graph omits an effective successor. These claims concern the fictional archive only.
Decision boundary. For one visible successor of the active rule with no later change, the latest publication incurs
the wrong-rule penalty whenever its effective date is at or beyond the cutoff. An effective but withheld notice can
instead make the disclosed chain select the obsolete rule.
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
Citation credits
Does a less confident retrieval rule still exploit more accurate clues?
The proposal clue_replan competes with family_term_rank. Gain is measured in net fictional citation credits per
query. The two gain columns vary assumed_accuracy.
Clue accuracy
Original 0.82, gain (SE)
Alternate 0.64, gain (SE)
0.64
1.4648 (0.1439)
1.793 (0.15058)
0.69
1.7754 (0.14315)
2.0156 (0.14801)
0.74
2.0098 (0.14381)
2.1445 (0.14819)
0.79
2.1855 (0.14501)
2.2969 (0.14696)
0.84
2.3613 (0.14025)
2.4141 (0.14106)
21

## Page 23

The original endpoint change was 0.89648 (0.084033). The alternative change was 0.62109 (0.068412). Their paired
interaction was -0.27539 (0.055233) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for
398 labels, the pair of policy outputs for 162 and the pair of scores for 119. The gain changed for 119 labels. The
winning policy switched strictly for 7. A policy output can include a probability even when the terminal action stays
the same.
More accurate clues favor replanning across the grid. Smaller assumed accuracy starts with a larger advantage but
captures less incremental value from improving the clues. Count which records were opened as well as final retrieval
credits before interpreting this response.
13.3
Authority loss avoided
Does eliminating delay suﬀice when every notice is released?
The proposal effective_supersession competes with latest_publication. Gain is measured in retrieval error
with invalid-authority penalty. The two gain columns vary withheld_rate.
Lag
Original 0.35, gain (SE)
Alternate 0.0, gain (SE)
4
0.15234 (0.063775)
1.3945 (0.040649)
3
-0.17188 (0.064275)
1.1719 (0.043579)
2
-0.52734 (0.062243)
0.87109 (0.043868)
1
-1 (0.05502)
0.48047 (0.037799)
0
-1.5117 (0.038007)
0 (0)
The original endpoint change was -1.6641 (0.056602). The alternative change was -1.3945 (0.040649). Their paired
interaction was 0.26953 (0.030212) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 106 and the pair of scores for 357. The gain changed for 357 labels. The winning
policy switched strictly for 69. A policy output can include a probability even when the terminal action stays the
same.
With withholding, one less period of delay already reverses the mean ranking. With every notice released, removing
delay brings the rules to identical outputs. Publication speed and the availability of supersession notices are separate
conditions for temporal retrieval in this fictional archive.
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
22

## Page 24

Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 14 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
287
0
Stress
138
39
Restored
238
387
The stress advantage for citation retrieval survives any 137 omissions, whereas the authority selection advantage
survives any 38. After restoration the baseline leads on authority selection and 387 targeted omissions are needed to
erase that lead. The calculation holds the synthetic case distribution fixed apart from the removed pairs.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Finding a document and establishing its temporal status
LegisSearch evaluates retrieval in an interconnected collection of Italian legislation [Colombo et al., 2025]. That
task provides a useful comparison for following links between texts. A retrieval gain on legislation leaves a separate
question for a case archive. Was a document available to the reader at the time of the query, and did its later treatment
apply within the specified scope? The fictional notices here make both answers observable to the evaluator.
The two simulations suggest different failure modes. An opened clue can direct attention to a useful document, but
it can also repeat vocabulary already favored by the ranking function. In a prospective replay, match the reading
budget and randomly exchange clues between opinions with similar lexical scores within each query family. Hold out
complete families. If the improvement survives the exchange, the interpretation based on information specific to a
newly opened opinion would be doubtful.
For temporal retrieval, freeze historical snapshots before annotating outcomes. Record the date an update took
effect separately from its first appearance in the archive. Have two readers independently label the scope of each
link and retain a separate unresolved category. Compare the system on independently verified chains, deliberately
delayed notices and missing notices. Faster delivery can expose an incomplete chain sooner. A reversal confined
to incomplete chains would support that mechanism. A reversal on complete, correctly dated chains would instead
direct attention to the traversal rule. No fictional score establishes the current legal status of an actual opinion.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for historical_bm25 from the mean for adaptive_purchase
within matched worlds. The endpoints measure net retrieval credits per query. The ordered ledgers retain ties and
the scores of the alternative policies. Apparent differences across the opening figures and this comparison may reflect
different environments or different outcome definitions.
23

## Page 25

Figure 8: Mean net retrieval credits per query across the held-out worlds. Higher values are preferred. The first two
rows form the paired comparison.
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
24

## Page 26

14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address open budget and rule cutoff. The ontology bridge resolves the hidden state,
observation and action roles. Outcome denotes the evaluator output in the executable study graph. The ontology
bridge leaves that role undeclared.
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
25

## Page 27

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Apache Software Foundation. BM25Similarity in apache lucene 10.5.2. URL https://lucene.apache.org/core/10_5_
2/core/org/apache/lucene/search/similarities/BM25Similarity.html.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Andrea Colombo, Anna Bernasconi, Luigi Bellomarini, Luigi Guiso, Claudio Michelacci, and Stefano Ceri. Legis-
Search: Navigating legislation with graphs and large language models. Artificial Intelligence and Law, 2025. doi:
10.1007/s10506-025-09482-6.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Netzschleuder. CourtListener citation network. Network catalogue entry, n.d. URL https://networks.skewed.de/n
et/courtlistener_citations.
Lawrence Page, Sergey Brin, Rajeev Motwani, and Terry Winograd. The PageRank citation ranking: Bringing order
to the web. Technical Report 1999-66, Stanford InfoLab, 1999. URL http://ilpubs.stanford.edu:8090/422/.
Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: BM25 and beyond. Foundations
and Trends in Information Retrieval, 3(4):333–389, 2009. doi: 10.1561/1500000019.
Stephen E. Robertson, Steve Walker, Susan Jones, Micheline Hancock-Beaulieu, and Mike Gatford. Okapi at TREC-3.
In Proceedings of the Third Text Retrieval Conference, volume 500-225 of NIST Special Publication, pages 109–126,
1994. doi: 10.6028/NIST.SP.500-225.routing-city. URL https://pages.nist.gov/trec-browser/trec3/proceedings/.
Claude E. Shannon. A mathematical theory of communication. The Bell System Technical Journal, 27(3):379–423,
1948. doi: 10.1002/j.1538-7305.1948.tb01338.x.
26


---
*Extraction method: pymupdf*
