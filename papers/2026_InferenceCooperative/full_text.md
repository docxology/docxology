# Full Text: Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes

> Extracted from `inference-coop-study.pdf`

---

## Page 1

Inference Cooperative and OpenRouter
Price and Performance Analysis of the Same Open-Weight Models on Green,
Enclave, and Marketplace Routes
Daniel Ari Friedman
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25219740
December 14, 2026

## Page 2

Contents
Abstract
2
1
Introduction
3
2
Routes and prices
4
3
Method
7
3.1
Tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.2
Calls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.3
Measures
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
3.4
Comparisons
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
4
Results
11
4.1
Which route leads
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
4.2
Cost per call
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
4.3
Time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
4.4
Scores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4.5
Kimi K3.1 Pro
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.6
What calls paid against the list price . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.7
Baskets per allowance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
4.8
The co-op’s meter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.9
Across the run’s segments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
4.10 Failures
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
5
The pilot
22
6
Discussion
23
7
Limits
24
8
Reproducing the numbers
25
9
Route identifiers
26
10 Cost per call by task
27

## Page 3

Abstract
The Inference Cooperative serves open-weight models to its members through upstream providers it describes
as running on renewable power or inside hardware enclaves [Inference Cooperative, 2026a]. OpenRouter
serves many of the same weights through a marketplace of provider endpoints [OpenRouter, 2026c]. This
report measures what the same model costs, how long it takes and how its answers score, on each.
On 2026-12-14, 2,002 calls ran one at a time through one agent harness, across 22 routes for 8 models and 7
kinds of ordinary agent work; 1,999 succeeded. Against OpenRouter’s ordinary route for the same weights,
the co-op’s green routes cost 1.06× to 3.02× as much per call across 5 models, with model time from 0.85× to
1.88× and a mean score difference of +0.00. Its enclave routes cost 1.59× to 3.81× as much across 4 models.
For DeepSeek V4.1 Flash, the co-op’s enclave route cost 1.53× as much as OpenRouter’s enclave route and
took 0.29× of its model time. These ranges leave out the 1 comparison (Kimi K3.1 Pro) whose ratios rest
on a single task. Counting a lead only where one route was better overall and in every round, over all 11
comparisons with a co-op route (Kimi K3.1 Pro included), OpenRouter’s route led on cost in 10 and the
co-op’s in none; OpenRouter’s first token came sooner in 7, and neither led on model time in 8 or on mean
score in 10.
Leaving out one call held for a private report to the co-op, every co-op call that read no cached input was
billed at its listed price, and the co-op’s meter matched the recorded costs to within 0.9% in each segment
of the run. On OpenRouter, the median call on a route paid from 0.13× to 2.41× of the model’s headline
price. The study measured price, time and scores, not energy, emissions or enclave attestation, so each gap it
reports is a gap in route price, not a measured cost of renewable power or of privacy.
2

## Page 4

1 Introduction
A member of the Inference Cooperative receives the same monthly usage allowance, $15, whatever they
contribute, shared between the co-op’s chat and its API [Inference Cooperative, 2026b]. The co-op routes
each open-weight model to an upstream provider. Its green routes run on GreenPT [GreenPT, 2026] and
Regolo [Regolo, 2026], which the co-op describes as EU-hosted on renewable power; its private routes run on
Tinfoil [Tinfoil, 2026], in hardware enclaves (trusted execution environments, TEEs) whose integrity can be
checked by remote attestation [Inference Cooperative, 2026a].
OpenRouter lists the same open-weight models from many providers. For each request it picks a provider by
comparing what a good response would cost at each one, not by list price alone [OpenRouter, 2026c], so the
price a call pays can differ from the price on the model’s page. Some models also have a :tee variant served
from an enclave. OpenRouter passes the providers’ prices through and, on its pay-as-you-go plan, charges
5.5% (at least $0.80) on card purchases of credit [OpenRouter, 2026b].
Earlier measurements frame the question without answering it. A study of hosted open-weight APIs found
that providers serving the same model differ in latency, throughput, context length and error behavior more
than in listed price [Li et al., 2026], and the same model name does not always mean the same served weights
[Gao et al., 2025]; one response proposes trusted execution environments as a way to check what an API
serves [Cai et al., 2025]. Benchmarks of GPU enclaves [Zhu et al., 2024] and of inference energy [Samsi et al.,
2023, Luccioni et al., 2024] measure what hardware does, not what a route charges. None of these measured
a cooperative’s routes.
The question here is practical: for the same weights, on the same tasks, what does each route charge per call,
how long does it take, and does the answer change? The study holds the harness, the tasks and the order of
calls fixed and varies only the route (sec. 3). It reports price, time and scores, and which route leads on each
(sec. 4), a smaller pilot run the day before (sec. 5), what the numbers do and do not support (sec. 6), and its
limits (sec. 7). It does not measure energy, emissions or attestation.
3

## Page 5

2 Routes and prices
The study ran 8 open-weight models on 22 routes: 10 on the co-op and 12 on OpenRouter (tbl. 1). A co-op
green route is the model on GreenPT or Regolo; a co-op TEE route is the model on Tinfoil. An OpenRouter
route is the plain model id, the one a user gets by default, and an OpenRouter TEE route is its :tee variant.
For DeepSeek V4.1 Flash, OpenRouter’s :tee variant exists only for the dated snapshot deepseek-v4.1-
flash-1017, so both the plain id and that snapshot are in the data. Every route’s full identifier is listed in
sec. 9.
Table 1: Upstream provider of each co-op route and OpenRouter model id of each OpenRouter route. A
dash means the route does not exist for that model.
Model
co-op
green
co-op
TEE
OpenRouter
OpenRouter TEE
DeepSeek V4.1
Flash
GreenPT
Tinfoil
deepseek-v4.1-flash and
deepseek-v4.1-flash-1017
deepseek-v4.1-flash-
1017:tee
GLM 5.3
GreenPT
Tinfoil
glm-5.3
—
GLM 5.3
Flash
GreenPT
—
glm-5.3-flash
glm-5.3-flash:tee
Gemma 4 31B
Regolo
—
gemma-4-31b-it
gemma-4-31b-it:tee
Qwen3.5 122B
Regolo
—
qwen3.5-122b-a10b
—
Kimi K3.1 Pro
GreenPT
—
kimi-k3.1-pro
—
gpt-oss-120b
—
Tinfoil
gpt-oss-120b
—
Inkling 2
Small
—
Tinfoil
inkling-2-small
—
Each route’s list price, in US dollars per million tokens, is in tbl. 2, read on 2026-12-14. A co-op price is the
price its gateway meters. An OpenRouter price is the headline on the model’s page; because a call is billed
at the price of whichever endpoint serves it, the median price across that model’s endpoints is shown too.
When read, OpenRouter listed 466 models from 130 providers, with 13 :tee variants. Its endpoints for these
models differ in price and in numeric precision; the co-op does not publish its upstreams’ precision.
Table 2: List prices in US dollars per million tokens. Endpoint medians apply to OpenRouter routes only.
Model
Route
Input
Output
Endpoint
median, input
Endpoint
median, output
DeepSeek
V4.1 Flash
co-op green
$0.390
$1.569
—
—
DeepSeek
V4.1 Flash
co-op TEE
$0.650
$1.450
—
—
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash)
$0.050
$0.199
$0.211
$0.858
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash-1017)
$0.300
$1.200
$0.150
$0.700
DeepSeek
V4.1 Flash
OpenRouter TEE
$0.300
$1.200
$0.300
$1.200
GLM 5.3
co-op green
$1.190
$4.761
—
—
GLM 5.3
co-op TEE
$1.800
$5.750
—
—
GLM 5.3
OpenRouter
$0.070
$1.400
$1.000
$3.500
GLM 5.3
Flash
co-op green
$0.119
$0.476
—
—
4

## Page 6

Model
Route
Input
Output
Endpoint
median, input
Endpoint
median, output
GLM 5.3
Flash
OpenRouter
$0.074
$0.240
$0.130
$0.500
GLM 5.3
Flash
OpenRouter TEE
$0.080
$0.500
$0.080
$0.500
Gemma 4 31B
co-op green
$0.433
$0.649
—
—
Gemma 4 31B
OpenRouter
$0.200
$0.400
$0.140
$0.340
Gemma 4 31B
OpenRouter TEE
$0.096
$0.296
$0.096
$0.296
Qwen3.5
122B
co-op green
$0.649
$3.679
—
—
Qwen3.5
122B
OpenRouter
$0.260
$2.080
$0.260
$2.080
Kimi K3.1
Pro
co-op green
$3.571
$17.853
—
—
Kimi K3.1
Pro
OpenRouter
$0.230
$8.100
$2.000
$10.000
gpt-oss-120b
co-op TEE
$0.150
$0.600
—
—
gpt-oss-120b
OpenRouter
$0.090
$0.360
$0.102
$0.550
Inkling 2
Small
co-op TEE
$0.300
$1.000
—
—
Inkling 2
Small
OpenRouter
$0.300
$1.000
$0.300
$1.000
In 10 of the 11 comparisons that set a co-op route against an OpenRouter route, the co-op route lists the
higher input price, and in 10 the higher output price (fig. 1). OpenRouter’s headline is one price among
many: of its 8 routes served by more than one endpoint, the median endpoint lists a higher input price than
the headline on 5 and a lower one on 2.
5

## Page 7

Figure 1: List prices per million input tokens (left) and output tokens (right) on logarithmic axes, one row
per model and one marker per route; a line spans each model’s routes. Enclave routes are diamonds, the
dated OpenRouter snapshot is hollow, and an orange tick marks the median across a model’s OpenRouter
endpoints where it has more than one.
6

## Page 8

3 Method
3.1 Tasks
Each of the 7 tasks stands for a kind of everyday agent work (tbl. 3). Their inputs are either public Python
standard-library source, read from the running interpreter (Python 3.14.10), or synthetic data generated from
a fixed seed (20261214): the orders, names and word problems are made up. The long-document summary
reads an excerpt of 39,986 characters from the start of the argparse module; the read-only exploration task
works in a fresh copy of the json package.
Table 3: The tasks, what each stands for, its reasoning setting, how it is graded, and the harness’s spending
cap per call.
Task
Stands for
Reasoning
Graded by
Cap per
call
Short answer
a short chat reply,
about 300 words
off
1 if the reply has
exactly 12 numbered
sentences, else 0
$0.05
Long-document summary
reading a long
document (about 10K
tokens) and
summarizing it
off
F1 of the CLASS: lines
against the public
classes in the excerpt
(the summary itself is
not graded)
$0.12
Structured extraction
turning messy notes
into exact JSON
off
share of the 100 fields
(20 orders × 5) that
match exactly
$0.10
Word problems with
reasoning
multi-step arithmetic
with reasoning on (low
effort)
low
share of the six integer
answers that are right
$0.20
Write a function
writing a small, tested
Python function
off
share of 18 fixed cases
the function passes,
run offline in a
sandbox
$0.10
Read-only code
exploration
an agent using read,
grep and glob over a
code package
off
half for the right file,
half for the right
function
$0.40
Long-form writing
writing about 1,200
words
off
half for exactly five ##
sections, half for
900–1,600 words
$0.15
3.2 Calls
Every call is one non-interactive run of the omp agent harness [oh-my-pi contributors, 2026], version 19.6.0,
with its context files, rules, skills, extensions and language servers turned off. The system prompt is one line
carrying a fresh random session id, meant to keep calls from sharing a cached prefix; sec. 7 reports where
providers served cached input anyway. Only the read-only exploration task gets tools (read, grep and glob);
no call can run a shell or write a file. The harness still adds its own short scaffolding to each prompt.
Calls ran one at a time from one host; benchmark clients that run many requests at once can inflate the
first-token times they measure [Chandrasekar and Kramberger, 2026]. The run had 13 rounds, and each
round visited every route and task once, in a shuffled order, so the time of day falls evenly across routes. It
ran in 3 segments on 2026-12-14, 02:35–02:58, 02:58–06:02 and 08:00–09:29 UTC, and each cell (one route on
7

## Page 9

one task) has 12 to 13 successful calls. Spending caps of $14 on the co-op, $10 on OpenRouter and $3 per
route stopped calls before they could pass a cap; a billing refusal from either provider would have stopped
both, so the two sides kept the same rounds. Calls skipped because a cap or a segment’s deadline was reached:
0.
3.3 Measures
Cost is what the provider billed for the call, as the harness recorded it: OpenRouter’s own charge, and the
co-op’s metered price, checked against the spend the co-op’s key reports (sec. 4.8). Model time is the time the
provider spent answering, summed over the turns of a call; it is the headline time measure. First-token time
is the harness’s clock on the first turn. Wall time covers the whole run and adds the harness’s own start-up,
which on the co-op side includes decrypting the stored key: on single-turn calls, the median gap between wall
time and model time was 0.63 s on co-op routes and 0.44 s on OpenRouter’s.
Scores come from graders that run offline after the calls and check format and answers mechanically (tbl. 3);
they do not judge prose. Each task scores from zero to one.
Write 𝑆𝑅,𝑡 for the successful calls of route 𝑅 on task 𝑡, and 𝑐𝑖 for what call 𝑖 cost.
Definition 1 (Paid against list). For a call 𝑖 on route 𝑅 that read no cached input, with 𝑛in
𝑖 input and
𝑛out
𝑖
 output tokens, and the route’s listed prices 𝑝in
𝑅 and 𝑝out
𝑅 per token,
𝑞𝑖=
𝑐𝑖
𝑛in
𝑖𝑝in
𝑅+ 𝑛out
𝑖
𝑝out
𝑅
.
(1)
The call paid its list price when 𝑞𝑖 is within 1% of one, and paid below or above list otherwise.
Definition 2 (Basket and allowance). A route’s basket is one call of each task at the cell’s median cost,
and 𝑁𝑅 is how many baskets a budget 𝑀𝑅 buys:
𝑏𝑅= ∑
𝑡∈𝑇
med
𝑖∈𝑆𝑅,𝑡
𝑐𝑖,
𝑁𝑅= 𝑀𝑅
𝑏𝑅
.
(2)
On a co-op route 𝑀𝑅 is the monthly allowance, $15. On an OpenRouter route it is the credit that the same
spend 𝑠 buys by card, after a fee at rate 𝑓 with a minimum 𝑓min:
𝑀= min(
𝑠
1 + 𝑓, 𝑠−𝑓min) ,
(3)
with 𝑓 of 5.5% and 𝑓min of $0.80 [OpenRouter, 2026b], which gives $14.20. A route enters the baskets only if
it completed every task.
Definition 3 (Meter ratio). For a segment 𝑘 of the run, with co-op calls 𝐶𝑘 and a rise Δ𝐾𝑘 in the spend
the co-op key reports across it,
𝑚𝑘=
Δ𝐾𝑘
∑𝑖∈𝐶𝑘𝑐𝑖
.
(4)
8

## Page 10

3.4 Comparisons
A comparison sets route B against route A for the same model and divides B by A, so a ratio of two means B
cost, or took, twice as much as A. The 16 comparisons fall into 5 groups: co-op green against OpenRouter,
co-op TEE against OpenRouter, co-op TEE against OpenRouter TEE, and, inside each provider, the enclave
route against the ordinary one. Inside a provider the upstream changes too, Tinfoil for GreenPT on the co-op
and one OpenRouter endpoint for another, so those comparisons measure the cost of choosing the enclave
route, not of the enclave alone. OpenRouter’s enclave comparison for DeepSeek V4.1 Flash uses the dated
snapshot as its ordinary route, because the :tee variant exists only for it. Let 𝑥𝑖 be one measure of call 𝑖: its
cost, model time, wall time or first-token time. Route B is the one named first: a co-op route against an
OpenRouter route, and the enclave route against the ordinary one inside a provider.
Definition 4 (Task ratio). On task 𝑡, B’s median over A’s:
𝑟𝑡=
med𝑖∈𝑆𝐵,𝑡𝑥𝑖
med𝑖∈𝑆𝐴,𝑡𝑥𝑖
.
(5)
The word-problem task asks every route for low-effort reasoning; the others ask for none, though some models
reason anyway. Where one route of a pair reasoned on a task and the other did not, the two did different
work, so that task stays out of the pair’s cost and time ratios.
Definition 5 (Reasoning cell and tasks used). A cell (𝑅, 𝑡) reasons, 𝜙𝑅,𝑡, when its calls’ median
reasoning text is not empty, or their median count of reasoning tokens exceeds 𝜏; 𝜏 is 16, so a few counted
tokens with no text do not count as reasoning. With ℎ𝑖 the characters of reasoning call 𝑖 returned and 𝑘𝑖 the
reasoning tokens it counted,
𝜙𝑅,𝑡= [ med
𝑖∈𝑆𝑅,𝑡
ℎ𝑖> 0] ∨[ med
𝑖∈𝑆𝑅,𝑡
𝑘𝑖> 𝜏].
(6)
Of the tasks 𝑇𝐴𝐵 that both routes completed, the comparison uses those where the two agree,
𝑇∗= { 𝑡∈𝑇𝐴𝐵∶𝜙𝐴,𝑡= 𝜙𝐵,𝑡},
(7)
and it is thin when 2 |𝑇∗| < |𝑇𝐴𝐵|. A thin comparison is drawn hollow in fig. 2 and left out of every range
quoted for its group.
Definition 6 (Overall ratio). The geometric mean of the task ratios over the tasks used:
𝑅= ( ∏
𝑡∈𝑇∗
𝑟𝑡)
1/|𝑇∗|
.
(8)
Definition 7 (Round range). In round 𝑘, with 𝑇∗
𝑘⊆𝑇∗ the tasks on which both routes succeeded in that
round, and 𝑥𝑅,𝑘,𝑡 the measure of route 𝑅’s one call there,
𝑅𝑘= ( ∏
𝑡∈𝑇∗
𝑘
𝑥𝐵,𝑘,𝑡
𝑥𝐴,𝑘,𝑡
)
1/|𝑇∗
𝑘|
,
(9)
and the range is [min𝑘𝑅𝑘, max𝑘𝑅𝑘]. It pairs single calls rather than medians, so it shows how stable a ratio
is from round to round, not an interval for 𝑅.
Definition 8 (Noise band). A time ratio 𝑅, of model, wall or first-token time, with
9

## Page 11

𝜃−1 ≤𝑅≤𝜃
(10)
is read as noise unless it repeats across tasks; 𝜃 is 1.2.
Scores are not filtered by reasoning, because a wrong answer is wrong whatever work produced it, so a score
compares every task both routes completed.
Definition 9 (Score difference). With ̄𝑔𝑅,𝑡 the mean score of route 𝑅’s graded calls on task 𝑡, and 𝑔𝑅,𝑘,𝑡
the score of its one call there in round 𝑘,
Δ =
1
|𝑇𝐴𝐵| ∑
𝑡∈𝑇𝐴𝐵
(̄𝑔𝐵,𝑡−̄ 𝑔𝐴,𝑡),
Δ𝑘=
1
|𝑇𝐴𝐵,𝑘|
∑
𝑡∈𝑇𝐴𝐵,𝑘
(𝑔𝐵,𝑘,𝑡−𝑔𝐴,𝑘,𝑡),
(11)
where 𝑇𝐴𝐵 is every task both routes completed, including any that 𝑇∗ leaves out (eq. 7), and 𝑇𝐴𝐵,𝑘⊆𝑇𝐴𝐵
holds the tasks on which both routes have a graded call in round 𝑘. Δ is B’s mean score less A’s, and the
range of Δ𝑘, like a round range (Definition 7), shows how stable it is from round to round.
A comparison’s numbers say by how much the routes differ; whether one route is better depends on whether
the difference holds up.
Definition 10 (Lead). Lower cost and time are better, and a higher score. A route leads a comparison on a
measure when it is better overall and in every round. For a ratio 𝑅 with round ratios 𝑅𝑘 (eq. 9),
lead(𝑅) =
⎧
{
⎨
{
⎩
B
if 𝑅< 𝜃−1
𝑥 and 𝑅𝑘< 1 in every round 𝑘,
A
if 𝑅> 𝜃𝑥 and 𝑅𝑘> 1 in every round 𝑘,
neither
otherwise,
(12)
where 𝜃𝑥 is one for cost and 𝜃 (Definition 8) for model and first-token time. On score, B leads when Δ > 0
and every Δ𝑘> 0 (eq. 11), A leads when both are below zero, and otherwise neither does. A comparison
with fewer than two rounds has no lead.
10

## Page 12

4 Results
4.1 Which route leads
For every comparison and measure, tbl. 4 names the route that leads: the one that was better overall and in
every round, with its overall time ratio also beyond the noise band (Definition 10). Across the 11 comparisons
of a co-op route with an OpenRouter route, OpenRouter’s route led on cost in 10 and the co-op’s in none.
OpenRouter’s first token came sooner in 7, the co-op’s in 1, and neither led in 3. On model time neither led
in 8, OpenRouter’s in 2 and the co-op’s in 1; on mean score neither led in 10. These counts include Kimi
K3.1 Pro, whose cost and time leads rest on a single task (sec. 4.5). The co-op’s route led on model time and
on first-token time only for DeepSeek V4.1 Flash, co-op TEE vs OpenRouter TEE. The sections below give
the size of each difference.
Table 4: The route that leads each comparison on each measure (Definition 10); a dash means neither does.
The leads of the thin comparison on cost and time rest on a single task (sec. 4.5).
Model
Comparison (B vs A)
Cost
Model time
First token
Score
DeepSeek
V4.1 Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
OpenRouter
—
OpenRouter
—
GLM 5.3
co-op green vs OpenRouter
OpenRouter
—
OpenRouter
—
GLM 5.3
Flash
co-op green vs OpenRouter
—
—
OpenRouter
—
Gemma 4 31B
co-op green vs OpenRouter
OpenRouter
OpenRouter
—
—
Qwen3.5 122B
co-op green vs OpenRouter
OpenRouter
—
—
—
Kimi K3.1
Pro
co-op green vs OpenRouter
OpenRouter
OpenRouter
OpenRouter
OpenRouter
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
OpenRouter
—
OpenRouter
—
GLM 5.3
co-op TEE vs OpenRouter
OpenRouter
—
—
—
gpt-oss-120b
co-op TEE vs OpenRouter
OpenRouter
—
OpenRouter
—
Inkling 2
Small
co-op TEE vs OpenRouter
OpenRouter
—
OpenRouter
—
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
OpenRouter
TEE
co-op TEE
co-op TEE
—
DeepSeek
V4.1 Flash
co-op TEE vs co-op green
—
—
—
—
GLM 5.3
co-op TEE vs co-op green
co-op green
—
—
—
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
OpenRouter
OpenRouter
OpenRouter
—
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
—
OpenRouter
OpenRouter
—
Gemma 4 31B
OpenRouter TEE vs
OpenRouter
OpenRouter
TEE
OpenRouter
OpenRouter
—
4.2 Cost per call
Every comparison appears in fig. 2, which sets its cost ratio against its time ratio, and in tbl. 5. Each is an
overall ratio (eq. 8) with its round range (eq. 9). The co-op route cost more per call than the OpenRouter
route it was set against in 11 of 11 comparisons. Against OpenRouter’s ordinary route, the co-op’s green
routes cost 1.06× (GLM 5.3 Flash) to 3.02× (DeepSeek V4.1 Flash) as much, and its enclave routes 1.59×
11

## Page 13

(Inkling 2 Small) to 3.81× (DeepSeek V4.1 Flash). Cost per output token, which removes differences in how
much each route wrote, points the same way. The round-by-round ranges are wide. OpenRouter’s price per
token moves with the endpoint that serves each call (sec. 4.6); the co-op’s does not.
Table 5: Cost per call of route B against route A: overall ratio, its round-by-round range, cost per output
token, and the tasks that enter the ratios.
Model
Comparison (B vs A)
Cost per
call
Round range
Per output
token
Tasks
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
3.02×
1.95–6.10
3.15×
7 of 7
GLM 5.3
co-op green vs OpenRouter
2.19×
1.20–3.61
2.21×
6 of 7
GLM 5.3 Flash
co-op green vs OpenRouter
1.06×
0.82–1.48
1.28×
7 of 7
Gemma 4 31B
co-op green vs OpenRouter
2.41×
2.24–2.91
2.32×
6 of 7
Qwen3.5 122B
co-op green vs OpenRouter
1.75×
1.47–2.15
1.78×
6 of 7
Kimi K3.1 Pro
co-op green vs OpenRouter
2.01×
1.07–5.00
1.90×
1 of 7
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.81×
2.41–5.75
3.91×
7 of 7
GLM 5.3
co-op TEE vs OpenRouter
2.77×
1.85–4.84
3.07×
5 of 7
gpt-oss-120b
co-op TEE vs OpenRouter
2.31×
1.47–3.52
2.14×
7 of 7
Inkling 2 Small
co-op TEE vs OpenRouter
1.59×
1.28–2.50
1.30×
7 of 7
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE
1.53×
1.38–1.64
1.60×
7 of 7
DeepSeek V4.1
Flash
co-op TEE vs co-op green
1.26×
0.94–1.60
1.24×
7 of 7
GLM 5.3
co-op TEE vs co-op green
1.30×
1.11–1.59
1.44×
6 of 7
DeepSeek V4.1
Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
6.85×
4.06–8.42
6.86×
7 of 7
GLM 5.3 Flash
OpenRouter TEE vs
OpenRouter
1.00×
0.70–1.55
1.17×
6 of 7
Gemma 4 31B
OpenRouter TEE vs
OpenRouter
0.87×
0.80–0.99
0.85×
7 of 7
The pattern holds task by task (fig. 3). Of the 65 task ratios (eq. 5) that enter a co-op-against-OpenRouter
comparison that is not thin, 61 are above parity. Every value is listed in sec. 10.
Inside the co-op, choosing the Tinfoil enclave route over the green route cost 1.26× to 1.30× as much
per call. Inside OpenRouter, the :tee route cost 0.87× (Gemma 4 31B) to 6.85× (DeepSeek V4.1 Flash)
as much as the ordinary one. The high end sets DeepSeek V4.1 Flash’s enclave route against the dated
snapshot deepseek-v4.1-flash-1017, whose calls paid 0.13× of its listed price, so it measures how cheap
that snapshot’s endpoints were as much as what the enclave costs.
4.3 Time
Against OpenRouter’s ordinary route, the co-op’s green routes took 0.85× (DeepSeek V4.1 Flash) to 1.88×
(Gemma 4 31B) of the model time, and its enclave routes 0.91× (DeepSeek V4.1 Flash) to 1.41× (Inkling 2
Small) (tbl. 6). Of these 10 ratios, 4 fall inside the noise band (Definition 8), within 1.2× of parity either
way. A lead asks more, an overall ratio beyond the band and every round’s ratio on the same side of parity,
and counts the thin comparison too: on model time neither service led in 8 of the 11 (tbl. 4). Against
12

## Page 14

Figure 2: Cost per call against model time, route B divided by route A, one panel per comparison group, on
logarithmic axes with lines at parity; each panel’s corners name how its route B fared against route A. Each
marker is a comparison’s overall ratios, colored by the provider of route B and drawn as a diamond when B
is an enclave route; bars span the ratios taken round by round. The shaded band is the noise band on time.
The thin comparison is hollow.
13

## Page 15

Figure 3: Cost per call of route B against route A for every comparison and task, colored on a logarithmic
scale from blue (B cheaper) through gray (parity) to red (B dearer), with the ratio printed in each cell.
Hatched cells in parentheses are tasks left out of the comparison’s ratios because only one route reasoned.
14

## Page 16

OpenRouter’s ordinary route, the first token came later on the co-op’s routes: 1.10× to 1.39× as long on
green routes and 1.27× to 1.57× on enclave routes.
The enclave routes differ most in time. OpenRouter’s :tee routes took 2.29× (GLM 5.3 Flash) to 3.66×
(Gemma 4 31B) of the model time of its ordinary routes. For DeepSeek V4.1 Flash, the co-op’s enclave route
took 0.29× of the model time of OpenRouter’s enclave route, for 1.53× of the cost. Inside the co-op, the
enclave route took 0.78× to 1.07× of the green route’s model time.
Table 6: Model time and first-token time of route B against route A, each with its round-by-round range,
and wall time.
Model
Comparison (B vs A)
Model
time
Round
range
First
token
Round
range
Wall
time
DeepSeek
V4.1 Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
0.85×
0.70–1.21
1.28×
1.13–1.66
0.90×
GLM 5.3
co-op green vs OpenRouter
1.21×
0.89–2.08
1.36×
1.03–2.21
1.23×
GLM 5.3
Flash
co-op green vs OpenRouter
1.21×
0.86–1.78
1.39×
1.19–1.49
1.22×
Gemma 4
31B
co-op green vs OpenRouter
1.88×
1.23–3.14
1.27×
0.98–1.43
1.86×
Qwen3.5
122B
co-op green vs OpenRouter
0.97×
0.68–1.16
1.10×
0.76–1.30
1.01×
Kimi K3.1
Pro
co-op green vs OpenRouter
2.85×
1.38–4.65
2.02×
1.12–2.31
2.52×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
0.91×
0.77–1.09
1.39×
1.21–1.85
0.96×
GLM 5.3
co-op TEE vs OpenRouter
0.95×
0.71–1.70
1.27×
0.91–1.58
0.98×
gpt-oss-120b
co-op TEE vs OpenRouter
1.35×
0.99–1.59
1.57×
1.31–1.94
1.33×
Inkling 2
Small
co-op TEE vs OpenRouter
1.41×
0.88–2.27
1.47×
1.08–1.74
1.41×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
0.29×
0.23–0.35
0.48×
0.36–0.79
0.33×
DeepSeek
V4.1 Flash
co-op TEE vs co-op green
1.07×
0.86–1.41
1.09×
0.95–1.60
1.07×
GLM 5.3
co-op TEE vs co-op green
0.78×
0.47–1.27
0.93×
0.60–1.36
0.80×
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.
1-flash-1017)
3.31×
2.51–4.17
2.82×
2.01–3.50
2.98×
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
2.29×
1.67–3.04
1.99×
1.82–2.54
2.16×
Gemma 4
31B
OpenRouter TEE vs
OpenRouter
3.66×
2.24–6.80
3.17×
2.06–5.37
3.43×
4.4 Scores
Mean scores barely moved between routes (tbl. 7). Across each group, the mean difference, B minus A,
was +0.00 for co-op green against OpenRouter, +0.00 for co-op TEE against OpenRouter, +0.00 for the
two enclave routes, -0.01 inside the co-op and +0.01 inside OpenRouter. The one large gap is Kimi K3.1
Pro. Round to round the differences swing both ways, so a score lead (Definition 10) held in 1 of the 16
comparisons: Kimi K3.1 Pro, co-op green vs OpenRouter.
15

## Page 17

Table 7: Mean task score of route A and route B over every task both completed, B’s less A’s (eq. 11), and
the range of that difference across rounds.
Model
Comparison (B vs A)
Score A
Score B
Difference
Round range
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
0.94
0.98
+0.04
−0.07 to +0.15
GLM 5.3
co-op green vs OpenRouter
0.95
0.94
−0.01
−0.17 to +0.23
GLM 5.3
Flash
co-op green vs OpenRouter
0.97
0.98
+0.01
−0.13 to +0.31
Gemma 4 31B
co-op green vs OpenRouter
0.99
0.97
−0.01
−0.09 to +0.07
Qwen3.5 122B
co-op green vs OpenRouter
0.89
0.89
−0.01
−0.19 to +0.14
Kimi K3.1 Pro
co-op green vs OpenRouter
1.00
0.71
−0.29
−0.43 to −0.14
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
0.94
0.97
+0.03
−0.06 to +0.14
GLM 5.3
co-op TEE vs OpenRouter
0.95
0.94
−0.01
−0.14 to +0.21
gpt-oss-120b
co-op TEE vs OpenRouter
0.90
0.90
0.00
−0.21 to +0.21
Inkling 2
Small
co-op TEE vs OpenRouter
0.97
0.98
0.00
−0.07 to +0.14
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE
0.97
0.97
0.00
−0.07 to +0.11
DeepSeek V4.1
Flash
co-op TEE vs co-op green
0.98
0.97
−0.02
−0.21 to +0.07
GLM 5.3
co-op TEE vs co-op green
0.94
0.94
0.00
−0.21 to +0.14
DeepSeek V4.1
Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
0.94
0.97
+0.02
−0.11 to +0.14
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
0.97
0.99
+0.02
−0.03 to +0.30
Gemma 4 31B
OpenRouter TEE vs
OpenRouter
0.99
0.98
−0.01
−0.08 to +0.07
4.5 Kimi K3.1 Pro
Only 1 of 7 tasks enter this comparison’s ratios (Definition 5). With reasoning turned off, OpenRouter’s
route returned reasoning on 78 of 78 calls and the co-op’s green route on 1 of 78, so on those tasks the two
routes did different work. With reasoning on, the two returned reasoning on 13 of 13 and 13 of 13 calls. The
scores still cover every task: 1.00 on OpenRouter against 0.71 on the co-op route.
4.6 What calls paid against the list price
Each call’s payment is set against what its tokens would cost at the route’s listed price (eq. 1) in fig. 4 and
tbl. 8. Calls that read cached input are left out, since a cache discount would lower the ratio, and so is one
call held for a private report to the co-op (sec. 7).
The co-op billed its listed price: the median call paid the list price on 10 of 10 co-op routes, and each of the
725 co-op calls compared paid it, none above and none below.
OpenRouter’s headline price is not what a call pays. Per route, the median call paid from 0.13× (DeepSeek V4.1
Flash, OpenRouter (deepseek-v4.1-flash-1017)) to 2.41× (DeepSeek V4.1 Flash, OpenRouter (deepseek-
v4.1-flash)) of the listed price. The two DeepSeek ids show the spread: the plain id lists a lower price than
the dated snapshot (tbl. 2), yet its calls paid above that price, while the snapshot’s calls paid below theirs.
16

## Page 18

Figure 4: What each call paid divided by its tokens at the route’s listed price, one row per route grouped by
model, on a logarithmic axis with a line at parity. Dots are medians; bars span every call compared. Enclave
routes are diamonds, and dated OpenRouter snapshots are hollow.
17

## Page 19

Each :tee route has one endpoint, and its calls paid the listed price. The harness does not report which
endpoint served a call.
Table 8: Paid divided by list price per call, without cached calls or the held call: median, range, and how
many calls paid below or above list.
Model
Route
Paid ÷ list,
median
Range
Below list
Above
list
DeepSeek V4.1
Flash
co-op green
1.00×
1.00–1.00
0
0
DeepSeek V4.1
Flash
co-op TEE
1.00×
1.00–1.00
0
0
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash)
2.41×
1.01–6.02
0
78
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash-1017)
0.13×
0.09–0.51
78
0
DeepSeek V4.1
Flash
OpenRouter TEE
1.00×
1.00–1.00
0
0
GLM 5.3
co-op green
1.00×
1.00–1.00
0
0
GLM 5.3
co-op TEE
1.00×
1.00–1.00
0
0
GLM 5.3
OpenRouter
1.98×
0.94–7.86
3
71
GLM 5.3 Flash
co-op green
1.00×
1.00–1.00
0
0
GLM 5.3 Flash
OpenRouter
1.50×
0.37–3.10
5
61
GLM 5.3 Flash
OpenRouter TEE
1.00×
1.00–1.00
0
0
Gemma 4 31B
co-op green
1.00×
1.00–1.00
0
0
Gemma 4 31B
OpenRouter
0.78×
0.51–0.96
78
0
Gemma 4 31B
OpenRouter TEE
1.00×
1.00–1.00
0
0
Qwen3.5 122B
co-op green
1.00×
1.00–1.00
0
0
Qwen3.5 122B
OpenRouter
1.00×
1.00–1.00
0
0
Kimi K3.1 Pro
co-op green
1.00×
1.00–1.00
0
0
Kimi K3.1 Pro
OpenRouter
1.28×
0.72–5.71
16
45
gpt-oss-120b
co-op TEE
1.00×
1.00–1.00
0
0
gpt-oss-120b
OpenRouter
1.67×
1.00–1.67
0
4
Inkling 2 Small
co-op TEE
1.00×
1.00–1.00
0
0
Inkling 2 Small
OpenRouter
0.95×
0.50–1.00
41
0
4.7 Baskets per allowance
A basket is one call of each of the 7 tasks on one route (eq. 2): the sum of the median costs and median model
times, and the mean score. The counts in fig. 5 and tbl. 9 are how many baskets $15 buys: on the co-op, at
its metered price, the size of a member’s monthly allowance; on OpenRouter, the $14.20 of credit that $15
buys by card after the fee (eq. 3). A route appears only if it completed every task; 22 of the 22 routes did.
For DeepSeek V4.1 Flash, the allowance buys 1,146 baskets on the co-op’s green route and 808 on its enclave
route, against 3,203 on OpenRouter’s plain id, 7,257 on its dated snapshot and 1,245 on its enclave route.
For GLM 5.3 Flash the routes come closest: 3,999 on the co-op against 4,124 on OpenRouter.
18

## Page 20

Figure 5: Baskets per allowance on a logarithmic axis, one row per model and one marker per route; a
line spans each model’s routes, and further right buys more. Enclave routes are diamonds, and the dated
OpenRouter snapshot is hollow.
19

## Page 21

Table 9: One basket per route: summed median cost and model time, mean score, and how many baskets the
allowance buys.
Model
Route
Basket
cost
Model time
(s)
Mean
score
Baskets per
allowance
DeepSeek V4.1
Flash
co-op green
$0.0131
23
0.98
1,146
DeepSeek V4.1
Flash
co-op TEE
$0.0186
25
0.97
808
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash)
$0.0044
29
0.94
3,203
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash-1017)
$0.0020
29
0.94
7,257
DeepSeek V4.1
Flash
OpenRouter TEE
$0.0114
94
0.97
1,245
GLM 5.3
co-op green
$0.0402
52
0.94
373
GLM 5.3
co-op TEE
$0.0530
38
0.94
283
GLM 5.3
OpenRouter
$0.0191
42
0.95
743
GLM 5.3
Flash
co-op green
$0.0038
37
0.98
3,999
GLM 5.3
Flash
OpenRouter
$0.0034
29
0.97
4,124
GLM 5.3
Flash
OpenRouter TEE
$0.0033
67
0.99
4,240
Gemma 4 31B
co-op green
$0.0114
69
0.97
1,320
Gemma 4 31B
OpenRouter
$0.0046
37
0.99
3,086
Gemma 4 31B
OpenRouter TEE
$0.0040
138
0.98
3,534
Qwen3.5 122B
co-op green
$0.0307
42
0.89
488
Qwen3.5 122B
OpenRouter
$0.0199
45
0.89
712
Kimi K3.1 Pro
co-op green
$0.1349
61
0.71
111
Kimi K3.1 Pro
OpenRouter
$0.0881
35
1.00
161
gpt-oss-120b
co-op TEE
$0.0061
40
0.90
2,476
gpt-oss-120b
OpenRouter
$0.0025
31
0.90
5,578
Inkling 2
Small
co-op TEE
$0.0166
48
0.98
906
Inkling 2
Small
OpenRouter
$0.0099
33
0.97
1,438
4.8 The co-op’s meter
The co-op’s key reports its cumulative spend. In each segment of the run, its rise matched the costs the
harness recorded for co-op calls (eq. 4) to within 0.9% (tbl. 10); over the 3 segments together it rose $5.0114
against $5.0153 recorded (0.9992×). Between segments, when the study made no calls, the meter rose a
further $0.0247: late metering of a segment’s last calls, or other use of the key, which this check cannot tell
apart.
Table 10: The co-op key’s metered spend against the recorded cost of co-op calls, per segment of the run.
Segment
Window (UTC)
Meter rise
Recorded
Meter ÷ recorded
1
02:35–02:58
$0.4538
$0.4530
1.0017×
20

## Page 22

Segment
Window (UTC)
Meter rise
Recorded
Meter ÷ recorded
2
02:58–06:02
$3.0827
$3.1004
0.9943×
3
08:00–09:29
$1.4750
$1.4619
1.0089×
4.9 Across the run’s segments
Each comparison’s model-time ratio is repeated inside each segment in tbl. 11. In 11 of 16 comparisons the
ratio stayed on the same side of parity in every segment.
Table 11: Model time of route B against route A inside each segment of the run, labeled by its start (UTC).
Model
Comparison (B vs A)
02:35
UTC
02:58
UTC
08:00
UTC
DeepSeek V4.1 Flash
co-op green vs OpenRouter (deepseek-
v4.1-flash)
1.21×
0.84×
0.89×
GLM 5.3
co-op green vs OpenRouter
1.23×
1.17×
1.37×
GLM 5.3 Flash
co-op green vs OpenRouter
1.89×
1.24×
1.39×
Gemma 4 31B
co-op green vs OpenRouter
3.14×
1.72×
2.16×
Qwen3.5 122B
co-op green vs OpenRouter
1.13×
0.92×
1.01×
Kimi K3.1 Pro
co-op green vs OpenRouter
4.43×
2.35×
3.21×
DeepSeek V4.1 Flash
co-op TEE vs OpenRouter (deepseek-
v4.1-flash)
1.04×
0.90×
0.88×
GLM 5.3
co-op TEE vs OpenRouter
1.06×
1.01×
0.84×
gpt-oss-120b
co-op TEE vs OpenRouter
1.31×
1.40×
1.41×
Inkling 2 Small
co-op TEE vs OpenRouter
1.88×
1.40×
1.78×
DeepSeek V4.1 Flash
co-op TEE vs OpenRouter TEE
0.26×
0.29×
0.26×
DeepSeek V4.1 Flash
co-op TEE vs co-op green
0.86×
1.08×
1.00×
GLM 5.3
co-op TEE vs co-op green
0.94×
0.82×
0.58×
DeepSeek V4.1 Flash
OpenRouter TEE vs OpenRouter
(deepseek-v4.1-flash-1017)
3.79×
3.10×
3.86×
GLM 5.3 Flash
OpenRouter TEE vs OpenRouter
2.50×
2.51×
1.93×
Gemma 4 31B
OpenRouter TEE vs OpenRouter
6.80×
3.90×
2.77×
4.10 Failures
3 calls failed: Gemma 4 31B on the OpenRouter route (read-only code exploration, deadline exceeded); GLM
5.3 Flash on the OpenRouter TEE route (long-form writing, upstream idle timeout); Inkling 2 Small on the
co-op TEE route (long-form writing, deadline exceeded). A failed call with no recorded cost counted against
the spending caps at its harness cap.
21

## Page 23

5 The pilot
A smaller pilot ran on 2026-12-13, 23:15 to 23:21 UTC, through the same harness. It sent one short prompt
of 22 words 8 times to each of 7 routes, 56 calls in all, for three pairings: GLM 5.3 Flash, DeepSeek V4.1
Flash, and DeepSeek V4.1 Flash on an enclave route (tbl. 12). It also ran a short repeated-prefix phase,
which this report does not use.
Unlike the study, the pilot left the harness’s context files on, so each call carried about 2,317 input tokens,
mostly the harness’s own context, and returned about 342 output tokens. Its co-op routes cost 1.21× to
6.34× as much per call as the OpenRouter routes they were paired with, the same direction as the study.
The co-op’s meter rose $0.03439 against $0.03439 recorded. One window and one prompt shape make the
pilot a check on the harness, not a measurement the study needs; the study supersedes it.
Table 12: The pilot: median cost per call of each co-op route over the OpenRouter route it was paired with,
and the median first-token time and output speed on each side.
Model
Co-op
route
Open-
Router
route
Cost per call, co-op
÷ OpenRouter
First token, ms (co-op
/ OpenRouter)
Output tokens/s
(co-op / OpenRouter)
GLM 5.3
Flash
co-op
green
Open-
Router
1.21×
1,172 / 850
75 / 160
DeepSeek
V4.1
Flash
co-op
green
Open-
Router
(dated
snapshot)
6.34×
1,095 / 833
233 / 160
DeepSeek
V4.1
Flash
co-op
green
Open-
Router
3.32×
1,095 / 892
233 / 156
DeepSeek
V4.1
Flash
co-op
TEE
Open-
Router
TEE (dated
snapshot)
1.80×
1,242 / 2,496
178 / 44
22

## Page 24

6 Discussion
Price. For the same weights and the same tasks, the co-op route cost more per call in 11 of 11 comparisons
with OpenRouter, and in 10 of them it cost more in every round. The co-op’s list prices sit above OpenRouter’s
headline prices for most of these models (tbl. 2), and the co-op bills its list price, while OpenRouter’s calls
paid anywhere from well below to well above their headline (fig. 4). The co-op runs each model on one
named upstream; OpenRouter lists several endpoints at different prices for most of these models and picks
among them per request [OpenRouter, 2026c]. Measurements of hosted open-weight APIs elsewhere find that
providers serving the same model differ more in speed than in listed price [Li et al., 2026]. Upstream prices,
scale, margin and currency could each contribute to the gap; this study does not separate them.
Time. On the green routes, model time ranged from 0.85× to 1.88× of OpenRouter’s, and the first token
came later. The higher price per call came with no consistent gain or loss in model time: in 8 of the 11
comparisons with OpenRouter neither service led on it, while OpenRouter’s first token came sooner in 7
(tbl. 4).
Scores. The graders rarely separated the routes. Of the 11 comparisons with OpenRouter, OpenRouter’s
route led on mean score in 1, the co-op’s in none, and neither in 10. The lead that held, Kimi K3.1 Pro,
co-op green vs OpenRouter, is the comparison whose cost and time ratios rest on a single task (sec. 4.5),
but its score covers every task both routes completed. On these tasks and graders, the co-op’s higher price
bought no higher score.
Enclaves. Choosing the co-op’s Tinfoil route over its green route cost 1.26× to 1.30× as much, with model
time from 0.78× to 1.07×. On OpenRouter, the :tee routes took 2.29× to 3.66× of the ordinary route’s
model time. For the one model with an enclave route on both providers, DeepSeek V4.1 Flash, the co-op’s
was faster (0.29× of the model time) and dearer (1.53× of the cost). Each of these compares whole routes,
upstream included, and none checks an attestation. A benchmark of GPU enclave mode on one vendor’s
hardware puts most of its inference overhead in transfers between host and GPU [Zhu et al., 2024]; because
each enclave route here also changes the upstream, this study cannot separate the enclave’s share of a time or
price gap.
The allowance. A member’s monthly allowance is the same whatever they contribute [Inference Cooperative,
2026b], so inside it the useful measure is how much work it buys. For 11 of 11 pairs of a co-op route and an
OpenRouter route, the allowance buys fewer baskets than the same dollars buy as OpenRouter credit (tbl. 9).
What a member pays to belong, and what they would otherwise spend, are outside this study.
Green power and privacy. The study measured what each route charged and how long it took. It did
not measure energy, emissions or the protection an enclave gives. A member who chooses a green or enclave
route for those reasons pays the route prices reported here; this report cannot say how much of that price the
renewable power or the enclave accounts for. Published measurements show the energy of inference varying
with the model, the task and the hardware [Samsi et al., 2023, Luccioni et al., 2024], and an API reports
none of it.
23

## Page 25

7 Limits
• No energy, emissions or attestation. A price gap between a green route and OpenRouter is a gap
in route price, not a measured cost of renewable power. Enclave routes are taken as their providers
describe them; the study measured their price and speed, not their attestation.
• Same name, same weights? Each comparison names one open-weight model on both routes, but
the study did not test that both routes served the same weights; hosted APIs do not always serve the
weights a model name implies [Gao et al., 2025].
• Unseen endpoints. OpenRouter picks the endpoint for each call, and the harness does not report
which one served it. OpenRouter’s endpoints for these models differ in price and numeric precision; the
co-op does not publish its upstreams’ precision.
• Cached input. The per-call session id did not stop every provider from serving cached input. Outside
the multi-turn exploration task, which reads its own earlier turns from cache by design, 249 of 1,714
successful calls read cached input, most of them on 3 routes (tbl. 13). Billed cost includes any cache
discount. Both gpt-oss-120b routes cached heavily, and Gemma 4 31B’s OpenRouter TEE route read
cached input on 74 of 78 single-turn calls against 0 of 78 on its ordinary route, so that model’s cost
ratio inside OpenRouter (0.87×) may partly reflect the discount. The paid-versus-list figures leave
cached calls out.
• Small samples. Each cell has 12 to 13 successful calls, from one host over a few hours. Time ratios
within 1.2× of parity are read as noise unless they repeat across tasks.
• Mechanical grading. The graders check format and answers; they do not judge prose. The summary
excerpt ends before the parser class it is asked about, so only its class list is graded, and a model that
stops to ask for the rest of the module scores zero on that call.
• The pilot’s prompts carried the harness’s context, which the study turned off.
• Held observations. Observations that the co-op should see first are held for a private report to it
and are not part of this report. One of them concerns one call, which the paid-versus-list comparison
(sec. 4.6) leaves out.
Table 13: Routes whose single-turn calls read cached input, and how many.
Model
Route
Single-turn calls
Read cached input
GLM 5.3
OpenRouter
78
1
GLM 5.3 Flash
OpenRouter
78
2
Gemma 4 31B
OpenRouter TEE
78
74
Kimi K3.1 Pro
co-op green
78
16
Kimi K3.1 Pro
OpenRouter
78
14
gpt-oss-120b
co-op TEE
78
62
gpt-oss-120b
OpenRouter
78
72
Inkling 2 Small
co-op TEE
77
3
Inkling 2 Small
OpenRouter
78
5
24

## Page 26

8 Reproducing the numbers
Every number in this report is filled in at render time from the study’s aggregates: per-route and per-task
medians, listed prices, the comparisons and the pilot’s summary. The figures are drawn from the same
aggregates, and the build fails if a digit is typed into the text instead. The harness that made the calls wrote
the aggregates from the run’s receipts. The receipts hold the models’ answers and are not published; the
build also fails if any answer sentence appears in the PDF.
The report’s archive, https://github.com/docxology/inference-coop-study, carries the aggregates, the code
that turns them into the text’s numbers, tables and figures, the tests of that code, and the build, so the
PDF can be rebuilt from the archive alone. This version is cited by its DOI, 10.5281/zenodo.25219740. The
harness is not part of the archive; rerunning the study spends real allowance and credit, up to the caps in
sec. 3.2. The PDF is rendered with the docxology research template [Friedman, 2026], and a stamp beside it
records the PDF’s digest, a digest of every source it was built from, and the template commit. OpenRouter’s
model and endpoint listings come from its public documentation and API [OpenRouter, 2026a].
25

## Page 27

9 Route identifiers
Each route’s full selector in the agent harness.
Table 14: The harness selector of every route in the study.
Model
Route
omp selector
DeepSeek V4.1 Flash
co-op green
inference-coop/greenpt/deepseek-v4.1-flash
DeepSeek V4.1 Flash
co-op TEE
inference-coop/tinfoil/deepseek-v4-1-flash
DeepSeek V4.1 Flash
OpenRouter
openrouter/deepseek/deepseek-v4.1-flash
DeepSeek V4.1 Flash
OpenRouter
openrouter/deepseek/deepseek-v4.1-flash-1017
DeepSeek V4.1 Flash
OpenRouter TEE
openrouter/deepseek/deepseek-v4.1-flash-1017:tee
GLM 5.3
co-op green
inference-coop/greenpt/glm-5.3
GLM 5.3
co-op TEE
inference-coop/tinfoil/glm-5.3
GLM 5.3
OpenRouter
openrouter/z-ai/glm-5.3
GLM 5.3 Flash
co-op green
inference-coop/greenpt/glm-5.3-flash
GLM 5.3 Flash
OpenRouter
openrouter/z-ai/glm-5.3-flash
GLM 5.3 Flash
OpenRouter TEE
openrouter/z-ai/glm-5.3-flash:tee
Gemma 4 31B
co-op green
inference-coop/regolo/gemma4-31b
Gemma 4 31B
OpenRouter
openrouter/google/gemma-4-31b-it
Gemma 4 31B
OpenRouter TEE
openrouter/google/gemma-4-31b-it:tee
Qwen3.5 122B
co-op green
inference-coop/regolo/qwen3.5-122b
Qwen3.5 122B
OpenRouter
openrouter/qwen/qwen3.5-122b-a10b
Kimi K3.1 Pro
co-op green
inference-coop/greenpt/kimi-k3.1-pro
Kimi K3.1 Pro
OpenRouter
openrouter/moonshotai/kimi-k3.1-pro
gpt-oss-120b
co-op TEE
inference-coop/tinfoil/gpt-oss-120b
gpt-oss-120b
OpenRouter
openrouter/openai/gpt-oss-120b
Inkling 2 Small
co-op TEE
inference-coop/tinfoil/inkling-2-small
Inkling 2 Small
OpenRouter
openrouter/thinkingmachines/inkling-2-small
26

## Page 28

10 Cost per call by task
Cost per call of route B against route A on each task (eq. 5), the values drawn in fig. 3. A value in parentheses
is a task left out of the comparison’s ratios because only one of its routes reasoned (Definition 5).
Table 15: Cost per call, route B divided by route A, on the first tasks.
Model
Comparison (B vs A)
Short
answer
Long-
document
summary
Structured
extraction
Word problems
with reasoning
DeepSeek
V4.1 Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
3.29×
2.80×
4.48×
2.15×
GLM 5.3
co-op green vs OpenRouter
2.32×
2.09×
1.98×
(2.31×)
GLM 5.3
Flash
co-op green vs OpenRouter
0.95×
1.10×
1.37×
1.11×
Gemma 4
31B
co-op green vs OpenRouter
2.40×
3.47×
2.28×
(1.10×)
Qwen3.5
122B
co-op green vs OpenRouter
1.73×
2.36×
1.88×
(1.17×)
Kimi K3.1
Pro
co-op green vs OpenRouter
(0.51×)
(1.54×)
(1.39×)
2.01×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.57×
4.40×
5.01×
2.49×
GLM 5.3
co-op TEE vs OpenRouter
(3.42×)
2.96×
2.52×
(3.21×)
gpt-oss-120b
co-op TEE vs OpenRouter
1.65×
2.78×
1.73×
2.56×
Inkling 2
Small
co-op TEE vs OpenRouter
2.24×
2.14×
1.35×
1.04×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
1.49×
2.03×
1.46×
1.52×
DeepSeek
V4.1 Flash
co-op TEE vs co-op green
1.09×
1.57×
1.12×
1.16×
GLM 5.3
co-op TEE vs co-op green
(1.47×)
1.42×
1.27×
1.39×
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-
v4.1-flash-1017)
7.83×
4.11×
7.48×
6.95×
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
0.94×
0.80×
1.32×
0.99×
Gemma 4
31B
OpenRouter TEE vs
OpenRouter
0.85×
0.79×
0.85×
0.87×
Table 16: Cost per call, route B divided by route A, on the remaining tasks.
Model
Comparison (B vs A)
Write a
function
Read-only code
exploration
Long-form
writing
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
3.04×
2.87×
2.96×
GLM 5.3
co-op green vs OpenRouter
2.53×
2.34×
1.93×
GLM 5.3 Flash
co-op green vs OpenRouter
0.96×
0.65×
1.55×
Gemma 4 31B
co-op green vs OpenRouter
2.07×
2.27×
2.18×
Qwen3.5 122B
co-op green vs OpenRouter
2.22×
0.85×
1.97×
27

## Page 29

Model
Comparison (B vs A)
Write a
function
Read-only code
exploration
Long-form
writing
Kimi K3.1 Pro
co-op green vs OpenRouter
(2.00×)
(1.99×)
(1.96×)
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.20×
5.93×
3.11×
GLM 5.3
co-op TEE vs OpenRouter
2.81×
3.57×
2.17×
gpt-oss-120b
co-op TEE vs OpenRouter
2.69×
2.43×
2.66×
Inkling 2 Small
co-op TEE vs OpenRouter
1.73×
1.65×
1.35×
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE
1.43×
1.69×
1.22×
DeepSeek V4.1
Flash
co-op TEE vs co-op green
1.05×
2.07×
1.05×
GLM 5.3
co-op TEE vs co-op green
1.11×
1.53×
1.12×
DeepSeek V4.1
Flash
OpenRouter TEE vs OpenRouter
(deepseek-v4.1-flash-1017)
8.03×
5.20×
10.09×
GLM 5.3 Flash
OpenRouter TEE vs OpenRouter
(0.83×)
0.65×
1.55×
Gemma 4 31B
OpenRouter TEE vs OpenRouter
0.86×
0.96×
0.90×
28

## Page 30

References
Will Cai, Tianneng Shi, Xuandong Zhao, and Dawn Song.  Are you getting what you pay for? auditing model
substitution in LLM APIs.  arXiv preprint, 2025.
Ashok Chandrasekar and Jason Kramberger.  Identifying and mitigating systemic measurement bias in
production LLM inference benchmarks.  arXiv preprint, 2026.
Daniel Ari Friedman.  Research project template. https://doi.org/10.5281/zenodo.19139090, 2026.  Source at
https://github.com/docxology/template; accessed 2026-12-14.
Irena Gao, Percy Liang, and Carlos Guestrin.  Model equality testing: Which model is this API serving?  In
International Conference on Learning Representations (ICLR), 2025.  doi: 10.48550/arXiv.2410.20247.
GreenPT.  Greenpt. https://greenpt.com, 2026.  Accessed 2026-12-14.
Inference Cooperative.  Models. https://docs.inference.coop/guides/models/, 2026a.  Accessed 2026-12-14.
Inference Cooperative.  Pricing. https://docs.inference.coop/guides/pricing/, 2026b.  Accessed 2026-12-14.
Haorui Li, Zhenghui He, Xuanzi Liu, Yang Xu, Dongsheng Liu, Jiakang Ma, Lupan Wu, Yangjie Wu,
Xiongchao Tang, and Tianhui Shi.  When is the same model not the same service? a measurement study of
hosted open-weight LLM APIs.  arXiv preprint, 2026.
Alexandra Sasha Luccioni, Yacine Jernite, and Emma Strubell.  Power hungry processing: Watts driving
the cost of AI deployment?  In Proceedings of the 2024 ACM Conference on Fairness, Accountability, and
Transparency, pages 85–99. ACM, 2024.  doi: 10.1145/3630106.3658542.
oh-my-pi contributors.  oh-my-pi (omp): a coding-agent harness. https://github.com/can1357/oh-my-pi,
2026.  Accessed 2026-12-14.
OpenRouter.  Openrouter documentation. https://openrouter.ai/docs, 2026a.  Accessed 2026-12-14.
OpenRouter.  Frequently asked questions: Pricing and fees. https://openrouter.ai/docs/faq, 2026b.  Accessed
2026-12-14.
OpenRouter.  Provider selection. https://openrouter.ai/docs/guides/routing/provider-selection, 2026c.
Accessed 2026-12-14.
Regolo.  Regolo. https://regolo.ai, 2026.  Accessed 2026-12-14.
Siddharth Samsi, Dan Zhao, Joseph McDonald, Baolin Li, Adam Michaleas, Michael Jones, William Bergeron,
Jeremy Kepner, Devesh Tiwari, and Vijay Gadepally.  From words to watts: Benchmarking the energy
costs of large language model inference.  In 2023 IEEE High Performance Extreme Computing Conference
(HPEC). IEEE, 2023.  doi: 10.1109/HPEC58863.2023.10363447.
Tinfoil.  Tinfoil. https://tinfoil.sh, 2026.  Accessed 2026-12-14.
Jianwei Zhu, Hang Yin, Peng Deng, Aline Almeida, and Shunfan Zhou.  Confidential computing on NVIDIA
hopper GPUs: A performance benchmark study.  arXiv preprint, 2024.
29


---
*Extraction method: pymupdf*
