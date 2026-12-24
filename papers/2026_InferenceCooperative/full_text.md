# Full Text: Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes

> Extracted from `inference-coop-study-2026.12.22.pdf`

---

## Page 1

Inference Cooperative and OpenRouter
Price and Performance Analysis of the Same Open-Weight Models on Green,
Enclave, and Marketplace Routes
Daniel Ari Friedman
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25554775
December 22, 2026

## Page 2

Contents
Abstract 2
1 Introduction 3
2 Routes and prices 4
3 Method 7
3.1 Tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
3.2 Calls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
3.3 Measures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
3.4 Serving provider and endpoint attribution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
3.5 Comparisons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
4 Results 12
4.1 Which route leads . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
4.2 Cost per call . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
4.3 Time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
4.4 Scores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
4.5 Uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
4.6 Thin comparisons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
4.7 What calls paid against the list price . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
4.8 Serving providers and endpoint prices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
4.9 Baskets per allowance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
4.10 The co-op’s meter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
4.11 Across the run’s segments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
4.12 Failures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
5 The pilot 29
6 Discussion 30
7 Limits 31
8 Reproducing the numbers 33
9 Route identifiers 34
10 Cost per call by task 35

## Page 3

Abstract
The Inference Cooperative serves open-weight models to its members through upstream providers it describes
as running on renewable power or inside hardware enclaves [Inference Cooperative, 2026a]. OpenRouter
serves many of the same weights through a marketplace of provider endpoints [OpenRouter, 2026e]. This
report measures what the same model costs, how long it takes and how its answers score, on each.
On 2026-12-22, 1,931 calls ran one at a time through one agent harness, across 22 routes for 8 models and 7
kinds of ordinary agent work; 1,907 succeeded. Against OpenRouter’s ordinary route for the same weights,
the co-op’s green routes cost 1.12× to 3.09× as much per call across 4 models, with model time from 0.88× to
2.40× and a mean score difference of -0.02. Its enclave routes cost 1.63× to 3.40× as much across 4 models.
For DeepSeek V4.1 Flash, the co-op’s enclave route cost 1.36× as much as OpenRouter’s enclave route and
took 0.24× of its model time. These ranges leave out the 2 thin comparisons whose ratios rest on fewer than
half the tasks both routes completed: Kimi K3.1 Pro (co-op green against OpenRouter) and GLM 5.3 (co-op
TEE against co-op green). Counting a lead only where one route was better overall and in every round, over
all 10 comparisons with a co-op route (Kimi K3.1 Pro included), OpenRouter’s route led on cost in 8 and the
co-op’s in none; OpenRouter’s first token came sooner in 4, and neither led on model time in 6 or on mean
score in 10.
Every co-op call that read no cached input was billed at its listed price. The co-op’s meter matched the
recorded costs to within 2.2% in each segment of the run. On OpenRouter, the median call on a route
paid from 0.69× to 1.96× of the model’s headline price. Recording each OpenRouter call’s serving provider
showed 46 providers across 998 of 998 successful calls; the billed cost matched a listed endpoint price on
98.9% of non-cached turns, and against that serving endpoint’s list price the median call paid 1.000× (range
1.000×–1.001×). OpenRouter calls ran under account settings enforcing zero data retention, so its route
covers the ZDR-eligible marketplace; Qwen3.5 122B’s OpenRouter route was unavailable under those settings.
The study measured price, time and scores, not energy, emissions or enclave attestation, so each gap it reports
is a gap in route price, not a measured cost of renewable power or of privacy.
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
comparing what a good response would cost at each one, not by list price alone [OpenRouter, 2026e], so the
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
TEE OpenRouter OpenRouter TEE
DeepSeek V4.1
Flash
GreenPT Tinfoil deepseek-v4.1-flash and
deepseek-v4.1-flash-1017
deepseek-v4.1-flash-
1017:tee
GLM 5.3 GreenPT Tinfoil glm-5.3 —
GLM 5.3
Flash
GreenPT — glm-5.3-flash glm-5.3-flash:tee
Gemma 4 31B Regolo — gemma-4-31b-it gemma-4-31b-it:tee
Qwen3.5 122B Regolo — qwen3.5-122b-a10b —
Kimi K3.1 Pro GreenPT — kimi-k3.1-pro —
gpt-oss-120b — Tinfoil gpt-oss-120b —
Inkling 2
Small
— Tinfoil inkling-2-small —
Each route’s list price, in US dollars per million tokens, is in tbl. 2, read on 2026-12-22. A co-op price is the
price its gateway meters. An OpenRouter price is the headline on the model’s page; because a call is billed
at the price of whichever endpoint serves it, the median price across that model’s endpoints is shown too.
When read, OpenRouter listed 487 models from 137 providers, with 21 :tee variants. Its endpoints for these
models differ in price and in numeric precision; the co-op does not publish its upstreams’ precision.
OpenRouter calls in this run were made under account settings enforcing zero data retention (ZDR), so its
router selected only among ZDR-eligible endpoints. That narrowed the marketplace: of the 307 endpoints
listed for these OpenRouter routes, 267 (87.0%) were ZDR-eligible. Qwen3.5 122B’s only listed OpenRouter
endpoint did not qualify, so its OpenRouter route completed no calls, leaving 1 OpenRouter route with no
data and its comparison with no ratios.
Table 2: List prices in US dollars per million tokens. Endpoint medians apply to OpenRouter routes only.
Model Route Input Output
Endpoint
median, input
Endpoint
median, output
DeepSeek
V4.1 Flash
co-op green $0.385 $1.550 — —
DeepSeek
V4.1 Flash
co-op TEE $0.600 $1.450 — —
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash)
$0.130 $0.590 $0.203 $0.720
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash-1017)
$0.098 $0.294 $0.150 $0.600
DeepSeek
V4.1 Flash
OpenRouter TEE $0.300 $1.200 $0.300 $1.200
4

## Page 6

Model Route Input Output
Endpoint
median, input
Endpoint
median, output
GLM 5.3 co-op green $1.176 $4.704 — —
GLM 5.3 co-op TEE $1.800 $5.750 — —
GLM 5.3 OpenRouter $0.077 $1.554 $1.050 $3.444
GLM 5.3
Flash
co-op green $0.118 $0.470 — —
GLM 5.3
Flash
OpenRouter $0.110 $0.600 $0.124 $0.412
GLM 5.3
Flash
OpenRouter TEE $0.080 $0.500 $0.080 $0.500
Gemma 4 31B co-op green $0.428 $0.641 — —
Gemma 4 31B OpenRouter $0.200 $0.400 $0.140 $0.355
Gemma 4 31B OpenRouter TEE $0.096 $0.296 $0.120 $0.370
Qwen3.5
122B
co-op green $0.641 $3.635 — —
Qwen3.5
122B
OpenRouter $0.260 $2.080 $0.260 $2.080
Kimi K3.1
Pro
co-op green $2.309 $11.545 — —
Kimi K3.1
Pro
OpenRouter $0.230 $8.991 $2.000 $10.000
gpt-oss-120b co-op TEE $0.150 $0.600 — —
gpt-oss-120b OpenRouter $0.090 $0.360 $0.130 $0.600
Inkling 2
Small
co-op TEE $0.300 $1.000 — —
Inkling 2
Small
OpenRouter $0.150 $0.500 $0.300 $1.000
In 11 of the 11 comparisons that set a co-op route against an OpenRouter route, the co-op route lists the
higher input price, and in 10 the higher output price (fig. 1). OpenRouter’s headline is one price among
many: of its 9 routes served by more than one endpoint, the median endpoint lists a higher input price than
the headline on 8 and a lower one on 1.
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
Task Stands for Reasoning Graded by
Cap per
call
Short answer a short chat reply,
about 300 words
off 1 if the reply has
exactly 12 numbered
sentences, else 0
$0.05
Long-document summary reading a long
document (about 10K
tokens) and
summarizing it
off F1 of the CLASS: lines
against the public
classes in the excerpt
(the summary itself is
not graded)
$0.12
Structured extraction turning messy notes
into exact JSON
off share of the 100 fields
(20 orders × 5) that
match exactly
$0.10
Word problems with
reasoning
multi-step arithmetic
with reasoning on (low
effort)
low share of the six integer
answers that are right
$0.20
Write a function writing a small, tested
Python function
off share of 18 fixed cases
the function passes,
run offline in a
sandbox
$0.10
Read-only code
exploration
an agent using read,
grep and glob over a
code package
off half for the right file,
half for the right
function
$0.40
Long-form writing writing about 1,200
words
off half for exactly five ##
sections, half for
900–1,600 words
$0.15
3.2 Calls
Every call is one non-interactive run of the omp agent harness [oh-my-pi contributors, 2026], version 19.8.0,
with its context files, rules, skills, extensions and language servers turned off. The system prompt is one line
carrying a fresh random session id, meant to keep calls from sharing a cached prefix; sec. 7 reports where
providers served cached input anyway. Only the read-only exploration task gets tools (read, grep and glob);
no call can run a shell or write a file. The harness still adds its own short scaffolding to each prompt.
Calls ran one at a time from one host; benchmark clients that run many requests at once can inflate the
first-token times they measure [Chandrasekar and Kramberger, 2026]. The run had 13 rounds, and each
round visited every route and task once, in a shuffled order, so the time of day falls evenly across routes. It
ran in 3 segments on 2026-12-22, 23:57–01:42, 02:10–03:52 and 04:39–06:19 UTC, and each cell (one route on
7

## Page 9

one task) that completed calls has 11 to 13 successful calls; the unavailable Qwen3.5 122B OpenRouter route
has none (sec. 3.4). Spending caps of $8 on the co-op, $6 on OpenRouter and $3 per route stopped calls
before they could pass a cap; a billing refusal from either provider would have stopped both, so the two sides
kept the same rounds. Calls skipped because a cap or a segment’s deadline was reached: 8.
3.3 Measures
Cost is what the provider billed for the call, as the harness recorded it: OpenRouter’s own charge, and the
co-op’s metered price, checked against the spend the co-op’s key reports (sec. 4.10). Model time is the time
the provider spent answering, summed over the turns of a call; it is the headline time measure. First-token
time is the harness’s clock on the first turn. Wall time covers the whole run and adds the harness’s own
start-up, which on the co-op side includes decrypting the stored key: on single-turn calls, the median gap
between wall time and model time was 0.84 s on co-op routes and 0.80 s on OpenRouter’s.
Scores come from graders that run offline after the calls and check format and answers mechanically (tbl. 3);
they do not judge prose. Each task scores from zero to one.
Write 𝑆𝑅,𝑡 for the successful calls of route 𝑅 on task 𝑡, and 𝑐𝑖 for what call 𝑖 cost.
Definition 1 (Paid against list). For a call 𝑖 on route 𝑅 that read no cached input, with 𝑛in 𝑖  input and
𝑛out 𝑖  output tokens, and the route’s listed prices 𝑝in 𝑅 and 𝑝out 𝑅  per token,
𝑞𝑖 = 𝑐𝑖 𝑛in 𝑖 𝑝in 𝑅 + 𝑛out 𝑖 𝑝out 𝑅 . (1)
The call paid its list price when 𝑞𝑖 is within 1% of one, and paid below or above list otherwise.
Definition 2 (Basket and allowance). A route’s basket is one call of each task at the cell’s median cost,
and 𝑁𝑅 is how many baskets a budget 𝑀𝑅 buys:
𝑏𝑅 = ∑
𝑡∈𝑇
med
𝑖∈𝑆𝑅,𝑡
𝑐𝑖, 𝑁𝑅 = 𝑀𝑅 𝑏𝑅 . (2)
On a co-op route 𝑀𝑅 is the monthly allowance, $15. On an OpenRouter route it is the credit that the same
spend 𝑠 buys by card, after a fee at rate 𝑓 with a minimum 𝑓min:
𝑀 = min( 𝑠 1 + 𝑓 , 𝑠 − 𝑓min) , (3)
with 𝑓 of 5.5% and 𝑓min of $0.80 [OpenRouter, 2026b], which gives $14.20. A route enters the baskets only if
it completed every task.
Definition 3 (Meter ratio). For a segment 𝑘 of the run, with co-op calls 𝐶𝑘 and a rise Δ𝐾𝑘 in the spend
the co-op key reports across it,
𝑚𝑘 = Δ𝐾𝑘 ∑𝑖∈𝐶𝑘 𝑐𝑖 . (4)
8

## Page 10

3.4 Serving provider and endpoint attribution
OpenRouter reports which provider served a request. A chat completion response carries a top-level provider
field where present, and the X-Generation-Id response header gives the generation id, which GET /api/
v1/generation resolves to a record whose provider_name is the provider that served the request. That
record also carries provider_responses, one entry per attempt, with fallback attempts, status, endpoint
id, served model slug, latency and service tier, as well as the model served, token counts, total cost,
cache discount and generation time [OpenRouter, 2026c]. Sending X-OpenRouter-Metadata: enabled
on a request adds an openrouter_metadata object to a successful response with the selected provider,
every endpoint available for the request and which was selected, the attempt number and any fallback
attempts, strategy, region, generation time and pipeline stages; on a streaming response it arrives on the final
chunk before completion, and cache hits carry none [OpenRouter, 2026d]. The model endpoint listing, GET
/api/v1/models/{author}/{slug}/endpoints, gives each endpoint’s provider, tag, list price, cache-read
price, quantization, service tier and status [OpenRouter, 2026e]. OpenRouter also lets a request restrict
routing by provider or quantization, through provider.only, provider.order, provider.allow_fallbacks
and provider.quantizations [OpenRouter, 2026e].
In this study’s run on 2026-12-22, omp recorded the generation id of every OpenRouter assistant turn.
A localhost metadata-only proxy forwarded each OpenRouter request, added the opt-in X-OpenRouter-
Metadata: enabled header, streamed the response back unchanged, and logged the generation id, selected
provider, candidate endpoints, router strategy and response usage cost; it logged no prompts, completions
or credentials. Joining the proxy log to the study records by generation id attributed 998 of 998 successful
OpenRouter calls to 46 providers; omp’s recorded OpenRouter cost differed from the proxy’s response usage
cost on 0 turns. The endpoint listing was snapshotted before and after the run, on 2026-12-22. For each
non-cached OpenRouter turn, the billed cost was compared with each listed endpoint price for the serving
provider at that turn’s token counts; a turn matched when the closest endpoint was within half a percent,
which gives the endpoint’s quantization and list price. On 909 of 919 non-cached turns (98.9%) the billed cost
matched a listed endpoint price; the remaining 10 were unmatched and 0 named a provider missing from the
listing. Across matched turns the closest listed endpoint differed from the billed cost by a median of 0.00%
and at most 0.14%. OpenRouter calls ran under account privacy settings that enforce zero data retention
(ZDR), so its router considered only ZDR-eligible endpoints; Qwen3.5 122B’s OpenRouter route completed
no calls, so its comparison carries no ratios. The archive’s offline attribution command generalizes the
same normalization for exported generation records.
3.5 Comparisons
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
𝑟𝑡 =
med𝑖∈𝑆𝐵,𝑡 𝑥𝑖
med𝑖∈𝑆𝐴,𝑡 𝑥𝑖
. (5)
The word-problem task asks every route for low-effort reasoning; the others ask for none, though some models
9

## Page 11

reason anyway. Where one route of a pair reasoned on a task and the other did not, the two did different
work, so that task stays out of the pair’s cost and time ratios.
Definition 5 (Reasoning cell and tasks used). A cell (𝑅, 𝑡) reasons, 𝜙𝑅,𝑡, when its calls’ median
reasoning text is not empty, or their median count of reasoning tokens exceeds 𝜏; 𝜏 is 16, so a few counted
tokens with no text do not count as reasoning. With ℎ𝑖 the characters of reasoning call 𝑖 returned and 𝑘𝑖 the
reasoning tokens it counted,
𝜙𝑅,𝑡 = [ med 𝑖∈𝑆𝑅,𝑡 ℎ𝑖 > 0] ∨ [ med 𝑖∈𝑆𝑅,𝑡 𝑘𝑖 > 𝜏 ]. (6)
Of the tasks 𝑇𝐴𝐵 that both routes completed, the comparison uses those where the two agree,
𝑇 ∗ = { 𝑡 ∈ 𝑇𝐴𝐵 ∶ 𝜙𝐴,𝑡 = 𝜙𝐵,𝑡 }, (7)
and it is thin when 2 |𝑇 ∗| < |𝑇𝐴𝐵|. A thin comparison is drawn hollow in fig. 2 and left out of every range
quoted for its group.
Definition 6 (Overall ratio). The geometric mean of the task ratios over the tasks used:
𝑅 = ( ∏
𝑡∈𝑇 ∗
𝑟𝑡)
1/|𝑇 ∗|
. (8)
Definition 7 (Round range). In round 𝑘, with 𝑇 ∗ 𝑘 ⊆ 𝑇 ∗ the tasks on which both routes succeeded in that
round, and 𝑥𝑅,𝑘,𝑡 the measure of route 𝑅’s one call there,
𝑅𝑘 = ( ∏
𝑡∈𝑇 ∗ 𝑘
𝑥𝐵,𝑘,𝑡
𝑥𝐴,𝑘,𝑡
)
1/|𝑇 ∗ 𝑘|
, (9)
and the range is [min𝑘 𝑅𝑘, max𝑘 𝑅𝑘]. It pairs single calls rather than medians, so it shows how stable a ratio
is from round to round, not an interval for 𝑅.
Definition 8 (Noise band). A time ratio 𝑅, of model, wall or first-token time, with
𝜃−1 ≤ 𝑅 ≤ 𝜃 (10)
is read as noise unless it repeats across tasks; 𝜃 is 1.2.
Scores are not filtered by reasoning, because a wrong answer is wrong whatever work produced it, so a score
compares every task both routes completed.
Definition 9 (Score difference). With ̄𝑔𝑅,𝑡 the mean score of route 𝑅’s graded calls on task 𝑡, and 𝑔𝑅,𝑘,𝑡
the score of its one call there in round 𝑘,
Δ = 1 |𝑇𝐴𝐵| ∑ 𝑡∈𝑇𝐴𝐵 ( ̄𝑔𝐵,𝑡 − ̄𝑔𝐴,𝑡), Δ𝑘 = 1 |𝑇𝐴𝐵,𝑘| ∑ 𝑡∈𝑇𝐴𝐵,𝑘 (𝑔𝐵,𝑘,𝑡 − 𝑔𝐴,𝑘,𝑡), (11)
where 𝑇𝐴𝐵 is every task both routes completed, including any that 𝑇 ∗ leaves out (eq. 7), and 𝑇𝐴𝐵,𝑘 ⊆ 𝑇𝐴𝐵
holds the tasks on which both routes have a graded call in round 𝑘. Δ is B’s mean score less A’s, and the
range of Δ𝑘, like a round range (Definition 7), shows how stable it is from round to round.
10

## Page 12

A comparison’s numbers say by how much the routes differ; whether one route is better depends on whether
the difference holds up.
Definition 10 (Lead). Lower cost and time are better, and a higher score. A route leads a comparison on a
measure when it is better overall and in every round. For a ratio 𝑅 with round ratios 𝑅𝑘 (eq. 9),
lead(𝑅) =
⎧{
⎨{⎩
B if 𝑅 < 𝜃−1 𝑥  and 𝑅𝑘 < 1 in every round 𝑘,
A if 𝑅 > 𝜃𝑥 and 𝑅𝑘 > 1 in every round 𝑘,
neither otherwise,
(12)
where 𝜃𝑥 is one for cost and 𝜃 (Definition 8) for model and first-token time. On score, B leads when Δ > 0
and every Δ𝑘 > 0 (eq. 11), A leads when both are below zero, and otherwise neither does. A comparison
with fewer than two rounds has no lead. For cost the threshold 𝜃𝑥 is one; using the time noise band for cost
as well changes 0 cost leads among the co-op-against-OpenRouter comparisons.
Uncertainty is estimated with a nonparametric bootstrap over rounds [Efron and Tibshirani, 1993]. Each of
1,000 replicates draws the run’s 13 rounds with replacement, recomputes each task’s median and the overall
ratio, and recomputes the mean score difference, taking the 2.5th and 97.5th percentiles as a 95% interval
(seed 20261222). This interval reflects round-to-round variation under this run’s schedule, not task-sampling
uncertainty, and is reported beside the round range.
11

## Page 13

4 Results
4.1 Which route leads
For every comparison and measure, tbl. 4 names the route that leads: the one that was better overall and in
every round, with its overall time ratio also beyond the noise band (Definition 10). Across the 10 comparisons
of a co-op route with an OpenRouter route, OpenRouter’s route led on cost in 8 and the co-op’s in none.
OpenRouter’s first token came sooner in 4, the co-op’s in 1, and neither led in 5. On model time neither led
in 6, OpenRouter’s in 3 and the co-op’s in 1; on mean score neither led in 10. These counts include Kimi
K3.1 Pro, whose ratios rest on 1 of 7 tasks (sec. 4.6). The co-op’s route led on model time and on first-token
time only for DeepSeek V4.1 Flash, co-op TEE vs OpenRouter TEE. The sections below give the size of each
difference.
Table 4: The route that leads each comparison on each measure (Definition 10); a dash means neither does.
The ratios of thin comparisons rest on fewer than half the tasks both routes completed (sec. 4.6).
Model Comparison (B vs A) Cost Model time First token Score
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
OpenRouter — OpenRouter —
GLM 5.3 co-op green vs OpenRouter OpenRouter — OpenRouter —
GLM 5.3 Flash co-op green vs OpenRouter — — — —
Gemma 4 31B co-op green vs OpenRouter OpenRouter OpenRouter — —
Qwen3.5 122B co-op green vs OpenRouter — — — —
Kimi K3.1 Pro co-op green vs OpenRouter — OpenRouter — —
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
OpenRouter — OpenRouter —
GLM 5.3 co-op TEE vs OpenRouter OpenRouter — — —
gpt-oss-120b co-op TEE vs OpenRouter OpenRouter — — —
Inkling 2 Small co-op TEE vs OpenRouter OpenRouter OpenRouter OpenRouter —
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE OpenRouter
TEE
co-op TEE co-op TEE —
DeepSeek V4.1
Flash
co-op TEE vs co-op green co-op green — — —
GLM 5.3 co-op TEE vs co-op green co-op green — — —
DeepSeek V4.1
Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
OpenRouter OpenRouter OpenRouter —
GLM 5.3 Flash OpenRouter TEE vs
OpenRouter
— OpenRouter OpenRouter —
Gemma 4 31B OpenRouter TEE vs
OpenRouter
— OpenRouter — —
4.2 Cost per call
Every comparison appears in fig. 2, which sets its cost ratio against its time ratio, and in tbl. 5. Each is an
overall ratio (eq. 8) with its round range (eq. 9). The co-op route cost more per call than the OpenRouter
route it was set against in 10 of 10 comparisons, and in 8 it cost more in every round. Against OpenRouter’s
ordinary route, the co-op’s green routes cost 1.12× (GLM 5.3 Flash) to 3.09× (DeepSeek V4.1 Flash) as much,
and its enclave routes 1.63× (gpt-oss-120b) to 3.40× (DeepSeek V4.1 Flash). Cost per output token, which
divides a call’s total cost by the output tokens it wrote, points the same way in 10 of these 10 comparisons.
Among these comparisons, the only non-thin ratio inside the noise band around parity is GLM 5.3 Flash
12

## Page 14

on the co-op green (1.12×): 5 of its 6 task ratios lie above parity, and leaving out any one task moves the
ratio from 1.077× to 1.171×. The 95% bootstrap interval for the cost ratio lay wholly above parity in 9
of 9 non-thin co-op-against-OpenRouter comparisons, wholly below in 0, and included parity in 0. The
round-by-round ranges are wide. OpenRouter’s price per token moves with the endpoint that serves each call
(sec. 4.7); the co-op’s does not.
Table 5: Cost per call of route B against route A: overall ratio, its round-by-round range, cost per output
token, and the tasks that enter the ratios.
Model Comparison (B vs A)
Cost per
call Round range
Per output
token Tasks
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
3.09× 2.40–4.15 3.14× 7 of 7
GLM 5.3 co-op green vs OpenRouter 2.39× 1.58–3.87 2.39× 5 of 7
GLM 5.3 Flash co-op green vs OpenRouter 1.12× 0.89–1.39 1.16× 6 of 7
Gemma 4 31B co-op green vs OpenRouter 2.60× 2.06–2.83 2.32× 6 of 7
Qwen3.5 122B co-op green vs OpenRouter — — — 0 of 0
Kimi K3.1 Pro co-op green vs OpenRouter 1.29× 0.62–2.45 1.19× 1 of 7
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.40× 2.72–4.53 3.75× 7 of 7
GLM 5.3 co-op TEE vs OpenRouter 2.99× 1.84–4.48 3.24× 5 of 7
gpt-oss-120b co-op TEE vs OpenRouter 1.63× 1.28–2.07 1.73× 7 of 7
Inkling 2 Small co-op TEE vs OpenRouter 1.83× 1.46–3.62 1.52× 7 of 7
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE 1.36× 1.14–1.86 1.53× 7 of 7
DeepSeek V4.1
Flash
co-op TEE vs co-op green 1.10× 1.01–1.27 1.19× 7 of 7
GLM 5.3 co-op TEE vs co-op green 1.29× 1.10–1.67 1.51× 3 of 7
DeepSeek V4.1
Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
2.85× 2.16–3.70 2.81× 7 of 7
GLM 5.3 Flash OpenRouter TEE vs
OpenRouter
1.04× 0.79–1.37 1.11× 6 of 7
Gemma 4 31B OpenRouter TEE vs
OpenRouter
0.85× 0.73–1.02 0.83× 7 of 7
The pattern holds task by task (fig. 3). Of the 57 task ratios (eq. 5) that enter a co-op-against-OpenRouter
comparison that is not thin, 55 are above parity. Every value is listed in sec. 10.
Inside the co-op, choosing the Tinfoil enclave route over the green route cost 1.10× to 1.10× as much
per call. Inside OpenRouter, the :tee route cost 0.85× (Gemma 4 31B) to 2.85× (DeepSeek V4.1 Flash)
as much as the ordinary one. The high end sets DeepSeek V4.1 Flash’s enclave route against the dated
snapshot deepseek-v4.1-flash-1017, whose calls paid 0.69× of its listed price, so it measures how cheap
that snapshot’s endpoints were as much as what the enclave costs.
4.3 Time
Against OpenRouter’s ordinary route, the co-op’s green routes took 0.88× (DeepSeek V4.1 Flash) to 2.40×
(Gemma 4 31B) of the model time, and its enclave routes 0.90× (DeepSeek V4.1 Flash) to 2.05× (Inkling 2
Small) (tbl. 6). Of these 9 ratios, 3 fall inside the noise band (Definition 8), within 1.2× of parity either way.
A lead asks more, an overall ratio beyond the band and every round’s ratio on the same side of parity, and
13

## Page 15

Figure 2: Cost per call against model time, route B divided by route A, one panel per comparison group, on
logarithmic axes with lines at parity; each panel’s corners name how its route B fared against route A. Each
marker is a comparison’s overall ratios, colored by the provider of route B and drawn as a diamond when B
is an enclave route; bars span the ratios taken round by round. The shaded band is the noise band on time.
Thin comparisons are hollow.
14

## Page 16

Figure 3: Cost per call of route B against route A for every comparison and task, colored on a logarithmic
scale from blue (B cheaper) through gray (parity) to red (B dearer), with the ratio printed in each cell.
Hatched cells in parentheses are tasks left out of the comparison’s ratios because only one route reasoned.
15

## Page 17

counts thin comparisons too: on model time neither service led in 6 of the 10 (tbl. 4). The 95% bootstrap
interval for model time excluded parity in 8 of 9 non-thin co-op-against-OpenRouter comparisons, included
parity in 1, and lay wholly outside the 1.2× noise band in 3. Against OpenRouter’s ordinary route, the
first token came later on the co-op’s routes: 1.41× to 1.60× as long on green routes and 1.48× to 1.85× on
enclave routes.
The enclave routes differ most in time. OpenRouter’s :tee routes took 2.06× (GLM 5.3 Flash) to 3.51×
(DeepSeek V4.1 Flash) of the model time of its ordinary routes. For DeepSeek V4.1 Flash, the co-op’s enclave
route took 0.24× of the model time of OpenRouter’s enclave route, for 1.36× of the cost. Inside the co-op,
the enclave route took 1.02× to 1.02× of the green route’s model time.
Table 6: Model time and first-token time of route B against route A, each with its round-by-round range,
and wall time.
Model Comparison (B vs A)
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
0.88× 0.65–1.27 1.47× 1.16–2.13 0.93×
GLM 5.3 co-op green vs OpenRouter 1.22× 0.82–1.89 1.60× 1.14–2.37 1.10×
GLM 5.3
Flash
co-op green vs OpenRouter 1.22× 0.93–1.67 1.41× 0.91–1.88 1.11×
Gemma 4
31B
co-op green vs OpenRouter 2.40× 1.25–2.98 1.43× 0.62–2.24 2.11×
Qwen3.5
122B
co-op green vs OpenRouter — — — — —
Kimi K3.1
Pro
co-op green vs OpenRouter 3.25× 1.14–13.64 1.62× 0.97–4.70 2.82×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
0.90× 0.72–1.27 1.62× 1.14–2.09 0.95×
GLM 5.3 co-op TEE vs OpenRouter 0.91× 0.78–1.51 1.48× 0.71–2.29 0.90×
gpt-oss-120b co-op TEE vs OpenRouter 1.35× 0.91–1.70 1.63× 0.98–1.98 1.25×
Inkling 2
Small
co-op TEE vs OpenRouter 2.05× 1.10–5.11 1.85× 1.28–2.25 2.01×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
0.24× 0.14–0.42 0.43× 0.19–0.69 0.29×
DeepSeek
V4.1 Flash
co-op TEE vs co-op green 1.02× 0.72–1.32 1.10× 0.73–1.33 1.02×
GLM 5.3 co-op TEE vs co-op green 0.81× 0.49–1.15 1.00× 0.63–1.55 0.85×
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.
1-flash-1017)
3.51× 2.53–5.91 3.74× 1.96–8.63 2.86×
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
2.06× 1.36–2.63 2.15× 1.25–2.85 1.88×
Gemma 4
31B
OpenRouter TEE vs
OpenRouter
2.64× 1.63–3.49 1.15× 0.60–1.33 2.31×
4.4 Scores
Mean scores barely moved between routes (tbl. 7). Across the task-level means of the 9 non-thin comparisons
of a co-op route with an OpenRouter route, 36 of 63 task pairs tie exactly, and the largest difference on
any task is 0.23. The 95% bootstrap interval for the mean score difference included zero in 8 of 9 non-thin
16

## Page 18

comparisons, was wholly above zero in 0, and wholly below in 1. Across each group, the mean difference, B
minus A, was -0.02 for co-op green against OpenRouter, -0.01 for co-op TEE against OpenRouter, +0.01 for
the two enclave routes, +0.01 inside the co-op and -0.01 inside OpenRouter. The one large gap is Kimi K3.1
Pro (−0.26), a thin comparison (sec. 4.6). Round to round the differences swing both ways, so a score lead
(Definition 10) held in none of the 16 comparisons: none.
Table 7: Mean task score of route A and route B over every task both completed, B’s less A’s (eq. 11), and
the range of that difference across rounds.
Model Comparison (B vs A) Score A Score B Difference Round range
DeepSeek V4.1
Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
0.95 0.95 0.00 −0.07 to +0.07
GLM 5.3 co-op green vs OpenRouter 0.96 0.91 −0.05 −0.21 to +0.12
GLM 5.3
Flash
co-op green vs OpenRouter 0.97 0.98 0.00 −0.06 to +0.15
Gemma 4 31B co-op green vs OpenRouter 0.98 0.96 −0.02 −0.09 to +0.09
Qwen3.5 122B co-op green vs OpenRouter — — — —
Kimi K3.1 Pro co-op green vs OpenRouter 0.98 0.72 −0.26 −0.56 to +0.01
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
0.95 0.96 +0.01 −0.12 to +0.16
GLM 5.3 co-op TEE vs OpenRouter 0.96 0.98 +0.01 −0.14 to +0.12
gpt-oss-120b co-op TEE vs OpenRouter 0.93 0.88 −0.05 −0.14 to +0.09
Inkling 2
Small
co-op TEE vs OpenRouter 0.98 0.98 +0.01 −0.07 to +0.14
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE 0.95 0.96 +0.01 −0.14 to +0.14
DeepSeek V4.1
Flash
co-op TEE vs co-op green 0.95 0.96 +0.01 −0.12 to +0.14
GLM 5.3 co-op TEE vs co-op green 0.91 0.98 +0.06 −0.13 to +0.21
DeepSeek V4.1
Flash
OpenRouter TEE vs
OpenRouter (deepseek-v4.1-
flash-1017)
0.95 0.95 0.00 −0.14 to +0.17
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
0.97 0.97 −0.01 −0.15 to +0.17
Gemma 4 31B OpenRouter TEE vs
OpenRouter
0.98 0.97 −0.01 −0.08 to +0.09
4.5 Uncertainty
For every comparison, fig. 4 shows its cost and model-time ratio with its round range and its 95% bootstrap
interval over rounds. The interval is narrowest where routes stayed close to their own typical ratio from
round to round and widest where provider or endpoint choice moved the bill between rounds; it resamples
rounds, not tasks, so it should be read with the cross-task ranges and the limits in sec. 7.
17

## Page 19

Figure 4: Cost per call and model time for every comparison, route B divided by route A, on logarithmic
axes with lines at parity. Each row shows the overall ratio as a marker colored by route B’s side, a dark line
for the 95% bootstrap interval over rounds, and a tall gray bar for the round range; the model-time panel
shades the noise band.
18

## Page 20

Table 8: Overall ratio and score difference of route B against route A with 95% bootstrap interval over rounds
in parentheses; comparisons without data are omitted.
Model Comparison (B vs A)
Cost per call
(95% CI)
Model time (95%
CI)
Score B − A (95%
CI)
DeepSeek
V4.1 Flash
co-op green vs OpenRouter
(deepseek-v4.1-flash)
3.09×
(2.70–3.62×)
0.88×
(0.80–0.96×)
0.00 (−0.03 to +0.03)
GLM 5.3 co-op green vs OpenRouter 2.39×
(1.97–2.71×)
1.22×
(1.04–1.45×)
−0.05 (−0.10 to 0.00)
GLM 5.3
Flash
co-op green vs OpenRouter 1.12×
(1.02–1.22×)
1.22×
(1.03–1.38×)
0.00 (−0.03 to +0.04)
Gemma 4
31B
co-op green vs OpenRouter 2.60×
(2.28–2.70×)
2.40×
(2.05–2.72×)
−0.02 (−0.05 to
+0.01)
Kimi K3.1
Pro
co-op green vs OpenRouter 1.29×
(1.20–1.61×)
3.25×
(2.18–4.69×)
−0.26 (−0.35 to
−0.18)
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.40×
(3.05–3.89×)
0.90×
(0.82–0.96×)
+0.01 (−0.03 to
+0.05)
GLM 5.3 co-op TEE vs OpenRouter 2.99×
(2.72–3.51×)
0.91×
(0.82–1.10×)
+0.01 (−0.02 to
+0.05)
gpt-oss-120b co-op TEE vs OpenRouter 1.63×
(1.49–1.96×)
1.35×
(1.15–1.53×)
−0.05 (−0.09 to
−0.01)
Inkling 2
Small
co-op TEE vs OpenRouter 1.83×
(1.54–2.55×)
2.05×
(1.51–2.59×)
+0.01 (−0.03 to
+0.04)
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
1.36×
(1.27–1.46×)
0.24×
(0.20–0.27×)
+0.01 (−0.04 to
+0.05)
DeepSeek
V4.1 Flash
co-op TEE vs co-op green 1.10×
(1.06–1.17×)
1.02×
(0.93–1.10×)
+0.01 (−0.03 to
+0.05)
GLM 5.3 co-op TEE vs co-op green 1.29×
(1.20–1.37×)
0.81×
(0.67–0.94×)
+0.06 (+0.01 to
+0.11)
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-
v4.1-flash-1017)
2.85×
(2.57–3.08×)
3.51×
(3.09–4.07×)
0.00 (−0.04 to +0.04)
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
1.04×
(0.90–1.14×)
2.06×
(1.60–2.38×)
−0.01 (−0.05 to
+0.04)
Gemma 4
31B
OpenRouter TEE vs
OpenRouter
0.85×
(0.80–0.89×)
2.64×
(2.30–3.00×)
−0.01 (−0.03 to
+0.02)
4.6 Thin comparisons
2 comparisons are thin (Definition 5): only 1 of 7 tasks enter the ratios for Kimi K3.1 Pro on the co-op’s green
route against OpenRouter, and only 3 of 7 for GLM 5.3 on the co-op’s TEE route against its green route. On
the tasks left out, one route returned reasoning and the other did not, so the two routes did different work.
For Kimi K3.1 Pro, with reasoning turned off, OpenRouter’s route returned reasoning on 78 of 78 calls and
the co-op’s green route on 0 of 78; with reasoning on, the two returned reasoning on 13 of 13 and 13 of 13
calls. For GLM 5.3, with reasoning turned off, the co-op’s TEE route returned reasoning on 34 of 78 calls and
its green route on 47 of 78; with reasoning on, the two returned reasoning on 10 of 13 and 5 of 13 calls. The
scores still cover every task both routes completed: 0.98 on OpenRouter against 0.72 on the co-op’s green
route for Kimi K3.1 Pro, and 0.91 on the co-op’s green route against 0.98 on its TEE route for GLM 5.3.
19

## Page 21

4.7 What calls paid against the list price
Each call’s payment is set against what its tokens would cost at the route’s listed price (eq. 1) in fig. 5 and
tbl. 9. Calls that read cached input are left out, since a cache discount would lower the ratio.
Figure 5: What each call paid divided by its tokens at the route’s listed price, one row per route grouped by
model, on a logarithmic axis with a line at parity. Dots are medians; bars span every call compared. Enclave
routes are diamonds, and dated OpenRouter snapshots are hollow.
The co-op billed its listed price: the median call paid the list price on 10 of 10 co-op routes, and each of the
732 co-op calls compared paid it, none above and none below.
OpenRouter’s headline price is not what a call pays. Per route, the median call paid from 0.69× (GLM 5.3
Flash, OpenRouter) to 1.96× (GLM 5.3, OpenRouter) of the listed price. The two DeepSeek ids show the
spread: the plain id lists a lower price than the dated snapshot (tbl. 2), yet its calls paid above that price,
while the snapshot’s calls paid below theirs. Of the 9 OpenRouter routes served by more than one endpoint,
the median endpoint’s list price ranges from 0.70× to 13.57× of the headline for input and from 0.69× to
20

## Page 22

2.22× for output; on 6 of those routes the median call paid a smaller multiple of the headline than the median
endpoint charged for both input and output tokens. The 3 OpenRouter routes with one endpoint are the
three :tee routes and Qwen3.5 122B; the :tee routes paid the listed price on every call compared, and
Qwen3.5 122B completed no calls under ZDR (sec. 2). OpenRouter’s generation record names the provider
that served each call and the endpoint listing gives each endpoint’s price; sec. 4.8 uses the provider and
endpoint snapshot recorded in this run to separate which endpoint served a call from what that endpoint
charged.
Table 9: Paid divided by list price per call, without cached calls or the held call: median, range, and how
many calls paid below or above list.
Model Route
Paid ÷ list,
median Range
Below
list
Above
list
DeepSeek V4.1
Flash
co-op green 1.00× 1.00–1.00 0 0
DeepSeek V4.1
Flash
co-op TEE 1.00× 1.00–1.00 0 0
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash)
0.83× 0.27–2.11 42 15
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash-1017)
1.37× 0.64–2.78 18 44
DeepSeek V4.1
Flash
OpenRouter TEE 1.00× 1.00–1.00 0 0
GLM 5.3 co-op green 1.00× 1.00–1.00 0 0
GLM 5.3 co-op TEE 1.00× 1.00–1.00 0 0
GLM 5.3 OpenRouter 1.96× 0.85–10.03 1 53
GLM 5.3
Flash
co-op green 1.00× 1.00–1.00 0 0
GLM 5.3
Flash
OpenRouter 0.69× 0.31–1.29 65 7
GLM 5.3
Flash
OpenRouter TEE 1.00× 1.00–1.00 0 0
Gemma 4 31B co-op green 1.00× 1.00–1.00 0 0
Gemma 4 31B OpenRouter 0.77× 0.51–1.33 68 10
Gemma 4 31B OpenRouter TEE 1.00× 1.00–3.55 0 6
Qwen3.5 122B co-op green 1.00× 1.00–1.00 0 0
Kimi K3.1 Pro co-op green 1.00× 1.00–1.00 0 0
Kimi K3.1 Pro OpenRouter 1.15× 0.57–4.24 15 42
gpt-oss-120b co-op TEE 1.00× 1.00–1.00 0 0
gpt-oss-120b OpenRouter 1.00× 1.00–1.67 0 1
Inkling 2
Small
co-op TEE 1.00× 1.00–1.00 0 0
Inkling 2
Small
OpenRouter 1.00× 0.50–2.89 20 21
4.8 Serving providers and endpoint prices
The study recorded the provider that served each OpenRouter turn (sec. 3.4). Across 998 successful
OpenRouter calls, 998 carried a provider (0 did not) and were served by 46 providers over 1,577 assistant
turns; 4 calls changed provider between turns, and omp recorded 0 model or provider fallback events. Individual
routes used from 1 to 21 providers (fig. 6); the widest was DeepSeek V4.1 Flash on the OpenRouter (deepseek-
21

## Page 23

v4.1-flash-1017) route with 21 providers (ModelRun 12.5%; Venice 9.7%; Reka 8.3%; Doubleword 7.6%;
+17 more). Across all attributed turns, Near AI served the largest share, 16.9%. Turn counts by matched
endpoint quantization were: unknown 521; fp4 385; fp8 250; bf16 238; nvfp4 106; mxfp4 72; fp16 5.
Table 10: OpenRouter turns and distinct serving providers per route, the main providers by turn share, and
matched endpoint quantizations.
Model Route Turns Providers Main providers Quantizations
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash)
143 12 Relace 28.7%;
Wafer 16.8%;
CoreWeave
16.1%; +9 more
unknown 75;
fp8 44; mxfp4
24
DeepSeek
V4.1 Flash
OpenRouter (deepseek-v4.
1-flash-1017)
144 21 ModelRun
12.5%; Venice
9.7%; Reka
8.3%; +18 more
fp8 61;
unknown 58;
fp4 22; mxfp4
3
DeepSeek
V4.1 Flash
OpenRouter TEE 131 1 Near AI 100.0% unknown 131
GLM 5.3 OpenRouter 131 16 Decart 20.6%;
Wafer 14.5%;
InferenceNet
10.7%; +13
more
fp4 83;
unknown 26;
nvfp4 22
GLM 5.3
Flash
OpenRouter 126 19 Perplexity
17.5%; Wafer
10.3%;
Doubleword
9.5%; +16 more
unknown 65;
fp4 29; nvfp4
27; fp8 5
GLM 5.3
Flash
OpenRouter TEE 135 1 Near AI 100.0% fp8 135
Gemma 4
31B
OpenRouter 164 12 KT 20.1%;
Inferact vLLM
14.6%;
ModelRun
13.4%; +9 more
fp4 57; nvfp4
57; unknown
48; fp8 2
Gemma 4
31B
OpenRouter TEE 171 2 Cohere 96.5%;
Tinfoil 3.5%
bf16 165;
unknown 6
Kimi K3.1
Pro
OpenRouter 125 21 Wafer 13.6%;
Fireworks
12.8%;
DigitalOcean
10.4%; +18
more
unknown 51;
mxfp4 45; fp4
25; fp8 3; bf16
1
gpt-oss-120b OpenRouter 146 6 Crusoe 49.3%;
BaseTen 21.9%;
Google 17.8%;
+3 more
bf16 72; fp4 47;
unknown 27
Inkling 2
Small
OpenRouter 161 4 PrimeIntellect
75.8%; Together
13.7%; Reka
7.5%; +1 more
fp4 122;
unknown 34;
fp16 5
22

## Page 24

Figure 6: Share of each OpenRouter route’s attributed assistant turns served by each provider. One stacked
horizontal bar per route, grouped by model; provider segments are colored and labeled with name and share
where wide enough, smaller providers share a gray segment, and a legend names the largest providers.
23

## Page 25

What a call paid against the headline is mostly a statement about which endpoint OpenRouter picked.
For non-cached turns, the median call paid 1.00× of the route headline (range 0.00×–10.03×), while the
listed endpoint prices for the same tokens ranged from 1.00× to 1.00× of the headline (median 1.00×).
Against the serving provider’s listed endpoint price for those same tokens, the median call paid 1.000× (range
1.000×–1.001×), and the billed cost matched a listed endpoint price on 909 of 919 non-cached turns (98.9%).
Thus the route-level price variation comes from endpoint selection; within an endpoint, the bill tracks that
endpoint’s listed price.
Table 11: Per OpenRouter route: median paid against the headline, listed endpoint multiples of the headline,
median paid against the serving endpoint’s list price, and how many non-cached turns matched a listed
endpoint price.
Model Route
Paid ÷
headline
Endpoint list
× headline
Paid ÷
endpoint
list Matched list price
DeepSeek
V4.1 Flash
OpenRouter (deepseek-
v4.1-flash)
0.88× 0.73×–1.00× 1.000× 88 of 88 (100.0%)
DeepSeek
V4.1 Flash
OpenRouter (deepseek-
v4.1-flash-1017)
1.36× 1.28×–1.41× 1.000× 83 of 83 (100.0%)
DeepSeek
V4.1 Flash
OpenRouter TEE 1.00× 1.00×–1.00× 1.000× 97 of 98 (99.0%)
GLM 5.3 OpenRouter 2.02× 2.02×–2.12× 1.000× 68 of 68 (100.0%)
GLM 5.3
Flash
OpenRouter 0.75× 0.75×–0.80× 1.000× 103 of 104 (99.0%)
GLM 5.3
Flash
OpenRouter TEE 1.00× 1.00×–1.00× 1.000× 99 of 99 (100.0%)
Gemma 4
31B
OpenRouter 0.76× 0.76×–0.76× 1.000× 102 of 102
(100.0%)
Gemma 4
31B
OpenRouter TEE 1.00× 1.00×–1.00× 1.000× 104 of 104
(100.0%)
Kimi K3.1
Pro
OpenRouter 1.19× 1.17×–1.50× 1.000× 65 of 73 (89.0%)
gpt-oss-120b OpenRouter 1.00× 1.00×–1.00× 1.000× 16 of 16 (100.0%)
Inkling 2
Small
OpenRouter 1.00× 0.50×–2.00× 1.000× 84 of 84 (100.0%)
4.9 Baskets per allowance
A basket is one call of each of the 7 tasks on one route (eq. 2): the sum of the median costs and median model
times, and the mean score. The counts in fig. 8 and tbl. 12 are how many baskets $15 buys: on the co-op, at
its metered price, the size of a member’s monthly allowance; on OpenRouter, the $14.20 of credit that $15
buys by card after the fee (eq. 3). A route appears only if it completed every task; 21 of the 22 routes did.
For DeepSeek V4.1 Flash, the allowance buys 1,109 baskets on the co-op’s green route and 943 on its enclave
route, against 3,249 on OpenRouter’s plain id, 3,833 on its dated snapshot and 1,287 on its enclave route.
For GLM 5.3 Flash the routes come closest: 4,088 on the co-op against 4,166 on OpenRouter.
24

## Page 26

Figure 7: What OpenRouter calls paid against the route headline price and against the serving endpoint’s
list price. Left: per route, a gray bar spans the cheapest to dearest listed endpoint multiple of the headline
for the call’s tokens, an orange tick marks the median listed endpoint multiple, and a route-styled marker
marks the median call paid as a multiple of the headline, on a logarithmic axis at parity. Right: a bar spans
the range and a marker the median of paid divided by the serving provider’s listed endpoint price for the
same tokens, on an axis centered at parity.
25

## Page 27

Figure 8: Baskets per allowance on a logarithmic axis, one row per model and one marker per route; a
line spans each model’s routes, and further right buys more. Enclave routes are diamonds, and the dated
OpenRouter snapshot is hollow.
26

## Page 28

Table 12: One basket per route: summed median cost and model time, mean score, and how many baskets
the allowance buys.
Model Route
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
co-op green $0.0135 23 0.95 1,109
DeepSeek V4.1
Flash
co-op TEE $0.0159 24 0.96 943
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash)
$0.0044 30 0.95 3,249
DeepSeek V4.1
Flash
OpenRouter (deepseek-v4.1-
flash-1017)
$0.0037 32 0.95 3,833
DeepSeek V4.1
Flash
OpenRouter TEE $0.0110 111 0.95 1,287
GLM 5.3 co-op green $0.0396 49 0.91 379
GLM 5.3 co-op TEE $0.0518 38 0.98 290
GLM 5.3 OpenRouter $0.0168 43 0.96 845
GLM 5.3
Flash
co-op green $0.0037 38 0.98 4,088
GLM 5.3
Flash
OpenRouter $0.0034 32 0.97 4,166
GLM 5.3
Flash
OpenRouter TEE $0.0034 65 0.97 4,184
Gemma 4 31B co-op green $0.0132 73 0.96 1,136
Gemma 4 31B OpenRouter $0.0046 32 0.98 3,095
Gemma 4 31B OpenRouter TEE $0.0039 90 0.97 3,665
Qwen3.5 122B co-op green $0.0299 41 0.91 502
Kimi K3.1 Pro co-op green $0.0902 98 0.72 166
Kimi K3.1 Pro OpenRouter $0.0893 55 0.98 159
gpt-oss-120b co-op TEE $0.0059 42 0.88 2,539
gpt-oss-120b OpenRouter $0.0037 31 0.93 3,840
Inkling 2
Small
co-op TEE $0.0163 54 0.98 921
Inkling 2
Small
OpenRouter $0.0093 25 0.98 1,533
4.10 The co-op’s meter
The co-op’s key reports its cumulative spend. In each segment of the run, its rise matched the costs the
harness recorded for co-op calls (eq. 4) to within 2.2% (tbl. 13); over the 3 segments together it rose $3.5401
against $3.5610 recorded (0.9941×). Between segments, when the study made no calls, the meter rose a
further $0.9650: late metering of a segment’s last calls, or other use of the key, which this check cannot tell
apart.
Table 13: The co-op key’s metered spend against the recorded cost of co-op calls, per segment of the run.
Segment Window (UTC) Meter rise Recorded Meter ÷ recorded
1 23:57–01:42 $1.1877 $1.1835 1.0036×
2 02:10–03:52 $1.1486 $1.1742 0.9782×
27

## Page 29

Segment Window (UTC) Meter rise Recorded Meter ÷ recorded
3 04:39–06:19 $1.2038 $1.2034 1.0004×
4.11 Across the run’s segments
Each comparison’s model-time ratio is repeated inside each segment in tbl. 14. In 13 of 16 comparisons the
ratio stayed on the same side of parity in every segment.
Table 14: Model time of route B against route A inside each segment of the run, labeled by its start (UTC).
Model Comparison (B vs A)
23:57
UTC
02:10
UTC
04:39
UTC
DeepSeek V4.1 Flash co-op green vs OpenRouter (deepseek-
v4.1-flash)
0.87× 0.92× 0.76×
GLM 5.3 co-op green vs OpenRouter 1.43× 1.20× 1.04×
GLM 5.3 Flash co-op green vs OpenRouter 1.11× 1.29× 1.05×
Gemma 4 31B co-op green vs OpenRouter 2.26× 2.81× 2.14×
Qwen3.5 122B co-op green vs OpenRouter — — —
Kimi K3.1 Pro co-op green vs OpenRouter 8.54× 2.00× 2.19×
DeepSeek V4.1 Flash co-op TEE vs OpenRouter (deepseek-
v4.1-flash)
0.85× 0.91× 0.85×
GLM 5.3 co-op TEE vs OpenRouter 1.04× 0.95× 0.91×
gpt-oss-120b co-op TEE vs OpenRouter 1.45× 1.38× 1.12×
Inkling 2 Small co-op TEE vs OpenRouter 1.89× 2.14× 2.11×
DeepSeek V4.1 Flash co-op TEE vs OpenRouter TEE 0.18× 0.27× 0.27×
DeepSeek V4.1 Flash co-op TEE vs co-op green 0.98× 0.99× 1.13×
GLM 5.3 co-op TEE vs co-op green 0.73× 0.81× 0.94×
DeepSeek V4.1 Flash OpenRouter TEE vs OpenRouter
(deepseek-v4.1-flash-1017)
4.67× 2.94× 3.13×
GLM 5.3 Flash OpenRouter TEE vs OpenRouter 1.94× 2.37× 1.94×
Gemma 4 31B OpenRouter TEE vs OpenRouter 2.50× 2.95× 2.31×
4.12 Failures
24 calls failed: Qwen3.5 122B on the OpenRouter route (7 tasks, model not found, 20 calls); DeepSeek V4.1
Flash on the OpenRouter TEE route (2 tasks, TEE verification error, 3 calls); Gemma 4 31B on the co-op
green route (1 task, timeout, 1 call). A failed call with no recorded cost counted against the spending caps at
its harness cap.
28

## Page 30

5 The pilot
A smaller pilot ran on 2026-12-13, 23:15 to 23:21 UTC, through the same harness. It sent one short prompt
of 22 words 8 times to each of 7 routes, 56 calls in all, for three pairings: GLM 5.3 Flash, DeepSeek V4.1
Flash, and DeepSeek V4.1 Flash on an enclave route (tbl. 15). It also ran a short repeated-prefix phase,
which this report does not use.
Unlike the study, the pilot left the harness’s context files on, so each call carried about 2,317 input tokens,
mostly the harness’s own context, and returned about 342 output tokens. Its co-op routes cost 1.21× to
6.34× as much per call as the OpenRouter routes they were paired with, the same direction as the study.
The co-op’s meter rose $0.03439 against $0.03439 recorded. One window and one prompt shape make the
pilot a check on the harness, not a measurement the study needs; the study supersedes it.
Table 15: The pilot: median cost per call of each co-op route over the OpenRouter route it was paired with,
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
1.21× 1,172 / 850 75 / 160
DeepSeek
V4.1
Flash
co-op
green
Open-
Router
(dated
snapshot)
6.34× 1,095 / 833 233 / 160
DeepSeek
V4.1
Flash
co-op
green
Open-
Router
3.32× 1,095 / 892 233 / 156
DeepSeek
V4.1
Flash
co-op
TEE
Open-
Router
TEE (dated
snapshot)
1.80× 1,242 / 2,496 178 / 44
29

## Page 31

6 Discussion
Price. For the same weights and the same tasks, the co-op route cost more per call in 10 of 10 comparisons
with OpenRouter, and in 8 of them it cost more in every round. The co-op’s list prices sit above OpenRouter’s
headline prices for most of these models (tbl. 2), and the co-op bills its list price, while OpenRouter’s calls
paid anywhere from well below to well above their headline (fig. 5). The co-op runs each model on one
named upstream; OpenRouter lists several endpoints at different prices for most of these models and picks
among them per request [OpenRouter, 2026e]. Measurements of hosted open-weight APIs elsewhere find
that providers serving the same model differ more in speed than in listed price [Li et al., 2026]. Upstream
prices, scale, margin and currency could each contribute to the gap; this study does not separate them.
OpenRouter’s generation record names the provider that served each call and its endpoint listing carries each
endpoint’s price and quantization [OpenRouter, 2026c,d]. In this run, the recorded provider and endpoint
snapshot matched the billed cost to a listed endpoint price on 909 of 919 non-cached turns (sec. 4.8). The
co-op runs each model on one named upstream and bills its list price; OpenRouter chooses among endpoints
whose listed prices for the same tokens span 1.00× to 1.00× of the headline (median 1.00×). The route-level
gap therefore compares one priced route with a marketplace that picks an endpoint per call; the spread of
paid-versus-headline multiples is endpoint selection, not a hidden marketplace fee. Endpoint quantization
also differs (sec. 4.8); the co-op does not publish its upstreams’ precision, so this study cannot adjust for
precision.
Time. On the green routes, model time ranged from 0.88× to 2.40× of OpenRouter’s, and the first token
came later. The higher price per call came with no consistent gain or loss in model time: in 6 of the 10
comparisons with OpenRouter neither service led on it, while OpenRouter’s first token came sooner in 4
(tbl. 4).
Scores. The graders rarely separated the routes. Of the 10 comparisons with OpenRouter, OpenRouter’s
route led on mean score in none, the co-op’s in none, and neither in 10. On these tasks and graders, the
co-op’s higher price bought no higher score. The largest mean-score gap, Kimi K3.1 Pro (−0.26), belongs to
a thin comparison (sec. 4.6) whose score covers every task both routes completed.
Enclaves. Choosing the co-op’s Tinfoil route over its green route cost 1.10× to 1.10× as much, with model
time from 1.02× to 1.02×. On OpenRouter, the :tee routes took 2.06× to 3.51× of the ordinary route’s
model time. For the one model with an enclave route on both providers, DeepSeek V4.1 Flash, the co-op’s
was faster (0.24× of the model time) and dearer (1.36× of the cost). Each of these compares whole routes,
upstream included, and none checks an attestation. A benchmark of GPU enclave mode on one vendor’s
hardware puts most of its inference overhead in transfers between host and GPU [Zhu et al., 2024]; because
each enclave route here also changes the upstream, this study cannot separate the enclave’s share of a time or
price gap.
The allowance. A member’s monthly allowance is the same whatever they contribute [Inference Cooperative,
2026b], so inside it the useful measure is how much work it buys. For 9 of 10 pairs of a co-op route and
an OpenRouter route, the allowance buys fewer baskets than the same dollars buy as OpenRouter credit
(tbl. 12). What a member pays to belong, and what they would otherwise spend, are outside this study.
Green power and privacy. The study measured what each route charged and how long it took. It did
not measure energy, emissions or the protection an enclave gives. A member who chooses a green or enclave
route for those reasons pays the route prices reported here; this report cannot say how much of that price the
renewable power or the enclave accounts for. Published measurements show the energy of inference varying
with the model, the task and the hardware [Samsi et al., 2023, Luccioni et al., 2024], and an API reports
none of it.
30

## Page 32

7 Limits
• No energy, emissions or attestation. A price gap between a green route and OpenRouter is a gap
in route price, not a measured cost of renewable power. Enclave routes are taken as their providers
describe them; the study measured their price and speed, not their attestation.
• Same name, same weights? Each comparison names one open-weight model on both routes, but
the study did not test that both routes served the same weights; hosted APIs do not always serve the
weights a model name implies [Gao et al., 2025].
• ZDR-restricted OpenRouter route. OpenRouter calls in this run were made under account
privacy settings that enforce zero data retention (ZDR), so OpenRouter’s router selected only among
ZDR-eligible endpoints. Its route here is therefore the ZDR-eligible marketplace, not every endpoint
OpenRouter lists: price levels and provider shares can differ from an account without that setting. Of
the 307 endpoints listed for these OpenRouter routes, 267 (87.0%) were ZDR-eligible. Qwen3.5 122B’s
only listed OpenRouter endpoint was excluded, so its OpenRouter route completed no calls and its
comparison is omitted from the ranges, leads and baskets.
• Endpoints, providers and precision. OpenRouter’s serving provider, router attempt and selected
endpoint were recorded for every OpenRouter turn, and the endpoint listing snapshot gave prices and
quantization (sec. 4.8). A provider name is OpenRouter’s label and can cover several service tiers or
quantizations; the endpoint listed for a turn is the one whose list price matched its bill. The co-op
does not publish its upstreams’ precision, so the study cannot check that both routes served the same
numeric precision, only report the quantization mix on OpenRouter (sec. 4.8). A turn whose provider is
missing from the snapshot (0 turns) or whose billed cost matches no listed endpoint (10 turns) carries
no endpoint quantization.
• Provider capture. OpenRouter requests went through a localhost metadata-only proxy that added
X-OpenRouter-Metadata: enabled, streamed responses unchanged and logged only metadata; it
introduced one local hop. omp’s model and provider fallback chains were disabled, so no fallback event
occurred (0); OpenRouter calls used a second OpenRouter API key after the first reached its monthly
key limit. Co-op calls did not pass through the proxy.
• Cached input. The per-call session id did not stop every provider from serving cached input. Outside
the multi-turn exploration task, which reads its own earlier turns from cache by design, 206 of 1,635
successful calls read cached input, most of them on 2 routes (tbl. 16). Billed cost includes any cache
discount. Both gpt-oss-120b routes cached heavily, and Gemma 4 31B’s OpenRouter TEE route read
cached input on 0 of 78 single-turn calls against 0 of 78 on its ordinary route, so that model’s cost ratio
inside OpenRouter (0.85×) may partly reflect the discount. The paid-versus-list figures leave cached
calls out.
• Small samples. Each cell that completed calls has 11 to 13 successful calls, from one host over a few
hours. Time ratios within 1.2× of parity are read as noise unless they repeat across tasks.
• Uncertainty and multiplicity. Each comparison is a descriptive ratio over medians from cells of
that size; the bootstrap interval resamples rounds under this schedule and ignores task-sampling and
between-host variation, so it is not a full uncertainty interval. A lead is a consistency rule, not a
hypothesis test, and no multiplicity correction is applied across the 16 comparisons and their measures.
Differences near parity should be read with the task sensitivity noted in sec. 4.2.
• Mechanical grading. The graders check format and answers; they do not judge prose. The summary
excerpt ends before the parser class it is asked about, so only its class list is graded, and a model that
stops to ask for the rest of the module scores zero on that call.
• The pilot’s prompts carried the harness’s context, which the study turned off.
• Held observations. Observations that the co-op should see first are held for a private report to it and
are not part of this report. The paid-versus-list comparison (sec. 4.7) leaves out no held call in this run.
31

## Page 33

Table 16: Routes whose single-turn calls read cached input, and how many.
Model Route Single-turn calls
Read cached
input
DeepSeek V4.1 Flash OpenRouter (deepseek-v4.1-flash) 78 7
DeepSeek V4.1 Flash OpenRouter (deepseek-v4.1-flash-
1017)
78 10
GLM 5.3 OpenRouter 78 16
GLM 5.3 Flash OpenRouter 78 3
Kimi K3.1 Pro co-op green 78 4
Kimi K3.1 Pro OpenRouter 78 20
gpt-oss-120b co-op TEE 78 63
gpt-oss-120b OpenRouter 78 62
Inkling 2 Small co-op TEE 78 7
Inkling 2 Small OpenRouter 78 14
32

## Page 34

8 Reproducing the numbers
Every number in this report is filled in at render time from the study’s aggregates: per-route and per-task
medians, listed prices, the comparisons and the pilot’s summary. The figures are drawn from the same
aggregates, and the build fails if a digit is typed into the text instead. The harness that made the calls wrote
the aggregates from the run’s receipts. The receipts hold the models’ answers and are not published; the
build also fails if any answer sentence appears in the PDF.
The report’s archive, https://github.com/docxology/inference-coop-study, carries the aggregates, the code
that turns them into the text’s numbers, tables and figures, the tests of that code, and the build, so the PDF
can be rebuilt from the archive alone. This version is cited by its DOI, 10.5281/zenodo.25554775. The harness
is not part of the archive; rerunning the study spends real allowance and credit, up to the caps in sec. 3.2. The
archive also carries an offline attribution command for runs that saved OpenRouter generation records and
endpoint listings; this run used the same normalization on its metadata-proxy logs and endpoint snapshots
(sec. 3.4). The PDF is rendered with the docxology research template [Friedman, 2026], and a stamp beside it
records the PDF’s digest, a digest of every source it was built from, and the template commit. OpenRouter’s
model and endpoint listings come from its public documentation and API [OpenRouter, 2026a].
33

## Page 35

9 Route identifiers
Each route’s full selector in the agent harness.
Table 17: The harness selector of every route in the study.
Model Route omp selector
DeepSeek V4.1 Flash co-op green inference-coop/greenpt/deepseek-v4.1-flash
DeepSeek V4.1 Flash co-op TEE inference-coop/tinfoil/deepseek-v4-1-flash
DeepSeek V4.1 Flash OpenRouter openrouter/deepseek/deepseek-v4.1-flash
DeepSeek V4.1 Flash OpenRouter openrouter/deepseek/deepseek-v4.1-flash-1017
DeepSeek V4.1 Flash OpenRouter TEE openrouter/deepseek/deepseek-v4.1-flash-1017:tee
GLM 5.3 co-op green inference-coop/greenpt/glm-5.3
GLM 5.3 co-op TEE inference-coop/tinfoil/glm-5.3
GLM 5.3 OpenRouter openrouter/z-ai/glm-5.3
GLM 5.3 Flash co-op green inference-coop/greenpt/glm-5.3-flash
GLM 5.3 Flash OpenRouter openrouter/z-ai/glm-5.3-flash
GLM 5.3 Flash OpenRouter TEE openrouter/z-ai/glm-5.3-flash:tee
Gemma 4 31B co-op green inference-coop/regolo/gemma4-31b
Gemma 4 31B OpenRouter openrouter/google/gemma-4-31b-it
Gemma 4 31B OpenRouter TEE openrouter/google/gemma-4-31b-it:tee
Qwen3.5 122B co-op green inference-coop/regolo/qwen3.5-122b
Qwen3.5 122B OpenRouter openrouter/qwen/qwen3.5-122b-a10b
Kimi K3.1 Pro co-op green inference-coop/greenpt/kimi-k3.1-pro
Kimi K3.1 Pro OpenRouter openrouter/moonshotai/kimi-k3.1-pro
gpt-oss-120b co-op TEE inference-coop/tinfoil/gpt-oss-120b
gpt-oss-120b OpenRouter openrouter/openai/gpt-oss-120b
Inkling 2 Small co-op TEE inference-coop/tinfoil/inkling-2-small
Inkling 2 Small OpenRouter openrouter/thinkingmachines/inkling-2-small
34

## Page 36

10 Cost per call by task
Cost per call of route B against route A on each task (eq. 5), the values drawn in fig. 3. A value in parentheses
is a task left out of the comparison’s ratios because only one of its routes reasoned (Definition 5).
Table 18: Cost per call, route B divided by route A, on the first tasks.
Model Comparison (B vs A)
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
2.85× 3.04× 2.64× 3.15×
GLM 5.3 co-op green vs OpenRouter (1.66×) 2.32× 2.49× (1.68×)
GLM 5.3
Flash
co-op green vs OpenRouter 1.09× 1.04× 1.32× 1.40×
Gemma 4
31B
co-op green vs OpenRouter 2.25× 3.81× 2.25× (1.08×)
Qwen3.5
122B
co-op green vs OpenRouter — — — —
Kimi K3.1
Pro
co-op green vs OpenRouter (0.31×) (1.09×) (0.86×) 1.29×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.17× 4.46× 2.90× 2.98×
GLM 5.3 co-op TEE vs OpenRouter 2.28× 3.33× (3.22×) 3.00×
gpt-oss-120b co-op TEE vs OpenRouter 2.16× 1.65× 2.14× 1.60×
Inkling 2
Small
co-op TEE vs OpenRouter 3.34× 2.21× 1.14× 2.03×
DeepSeek
V4.1 Flash
co-op TEE vs OpenRouter
TEE
1.37× 1.87× 1.42× 1.24×
DeepSeek
V4.1 Flash
co-op TEE vs co-op green 1.11× 1.47× 1.10× 0.94×
GLM 5.3 co-op TEE vs co-op green (1.37×) 1.43× (1.29×) (1.78×)
DeepSeek
V4.1 Flash
OpenRouter TEE vs
OpenRouter (deepseek-
v4.1-flash-1017)
2.49× 2.95× 2.76× 2.98×
GLM 5.3
Flash
OpenRouter TEE vs
OpenRouter
0.97× 0.78× 1.29× (0.93×)
Gemma 4
31B
OpenRouter TEE vs
OpenRouter
0.81× 0.88× 0.85× 0.88×
Table 19: Cost per call, route B divided by route A, on the remaining tasks.
Model Comparison (B vs A)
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
3.61× 2.29× 4.52×
GLM 5.3 co-op green vs OpenRouter 1.94× 2.69× 2.60×
GLM 5.3 Flash co-op green vs OpenRouter (1.07×) 0.92× 1.05×
Gemma 4 31B co-op green vs OpenRouter 2.21× 3.49× 2.05×
Qwen3.5 122B co-op green vs OpenRouter — — —
35

## Page 37

Model Comparison (B vs A)
Write a
function
Read-only code
exploration
Long-form
writing
Kimi K3.1 Pro co-op green vs OpenRouter (1.18×) (1.56×) (1.30×)
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter
(deepseek-v4.1-flash)
3.56× 3.04× 3.98×
GLM 5.3 co-op TEE vs OpenRouter (2.27×) 3.62× 2.89×
gpt-oss-120b co-op TEE vs OpenRouter 1.66× 0.70× 2.11×
Inkling 2 Small co-op TEE vs OpenRouter 1.81× 1.81× 1.24×
DeepSeek V4.1
Flash
co-op TEE vs OpenRouter TEE 1.27× 1.31× 1.17×
DeepSeek V4.1
Flash
co-op TEE vs co-op green 0.99× 1.33× 0.88×
GLM 5.3 co-op TEE vs co-op green (1.17×) 1.35× 1.11×
DeepSeek V4.1
Flash
OpenRouter TEE vs OpenRouter
(deepseek-v4.1-flash-1017)
2.48× 3.24× 3.15×
GLM 5.3 Flash OpenRouter TEE vs OpenRouter 1.03× 1.12× 1.10×
Gemma 4 31B OpenRouter TEE vs OpenRouter 0.82× 0.77× 0.94×
36

## Page 38

References
Will Cai, Tianneng Shi, Xuandong Zhao, and Dawn Song.  Are you getting what you pay for? auditing model
substitution in LLM APIs.  arXiv preprint, 2025.
Ashok Chandrasekar and Jason Kramberger.  Identifying and mitigating systemic measurement bias in
production LLM inference benchmarks.  arXiv preprint, 2026.
Bradley Efron and Robert J. Tibshirani.  An Introduction to the Bootstrap.  Chapman and Hall/CRC, 1993.
doi: 10.1201/9780429246593.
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
OpenRouter.  Get request and usage metadata for a generation. https://openrouter.ai/docs/api-reference/get-
a-generation, 2026c.  Accessed 2026-12-22.
OpenRouter.  Router metadata. https://openrouter.ai/docs/guides/routing/routers/router-metadata, 2026d.
Accessed 2026-12-22.
OpenRouter.  Provider selection. https://openrouter.ai/docs/guides/routing/provider-selection, 2026e.
Accessed 2026-12-14.
Regolo.  Regolo. https://regolo.ai, 2026.  Accessed 2026-12-14.
Siddharth Samsi, Dan Zhao, Joseph McDonald, Baolin Li, Adam Michaleas, Michael Jones, William Bergeron,
Jeremy Kepner, Devesh Tiwari, and Vijay Gadepally.  From words to watts: Benchmarking the energy
costs of large language model inference.  In 2023 IEEE High Performance Extreme Computing Conference
(HPEC). IEEE, 2023.  doi: 10.1109/HPEC58863.2023.10363447.
Tinfoil.  Tinfoil. https://tinfoil.sh, 2026.  Accessed 2026-12-14.
Jianwei Zhu, Hang Yin, Peng Deng, Aline Almeida, and Shunfan Zhou.  Confidential computing on NVIDIA
hopper GPUs: A performance benchmark study.  arXiv preprint, 2024.
37


---
*Extraction method: pypdf*
