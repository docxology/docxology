# Full Text: An Agentic Energy and Information Ledger

> Extracted from `energy_ledger_combined.pdf`

> 9 figures extracted to `images/`

---

## Page 1

An Agentic Energy and Information Ledger
Per-step tokens, joules and bits of uncertainty reduced, applied first to its own creation
Daniel Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25024886
2026-12-09

## Page 2

Contents
1
Abstract
2
2
Introduction
3
2.1
Contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2.2
What this paper does not claim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
3
Methodology
4
3.1
Tokens . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2
Energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.3
Information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.4
Clock time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.5
Questions and their bits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.6
Value of information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.7
Everyday units . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.8
Joules per bit and the physical floor
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3.9
Integrity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4
Results: the ledger accounts for its own creation
6
4.1
Tokens . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
4.2
Energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4.3
Everyday comparisons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4.4
Clock time and resources
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.5
Information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
4.6
What the work is worth in bits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
4.7
Reading the result
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
5
Local-LLM calibration protocol
13
5.1
What was verified, and what was not . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
5.2
Transfer limits
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
6
Limitations and threats to validity
14
7
Reproducibility
15
7.1
Availability
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15

## Page 3

Figure 1: Cover. Title, author and DOI block, headline numbers from the run (requests, tokens, central energy, wall-clock, bits
gained, joules per bit), and three summaries: clock time by kind of work, token share versus energy share by category, and the belief
over the total-energy decade.
1
Abstract
Agentic research consumes tokens, tokens consume electricity, and the point of research is to remove uncertainty about a question.
We describe a ledger that joins these three quantities per step: provider-reported tokens by model (input, cache-write, cache-read,
output), energy in joules with explicit low/central/high uncertainty bands, and bits of uncertainty reduced about a stated question,
scored both by entropy reduction and, when ground truth exists, by a proper log score [Good, 1952, Gneiting and Raftery, 2007].
The ledger reports joules per bit and its ratio to the Landauer limit 𝑘𝐵𝑇ln 2 [Landauer, 1961].
The first measurement is the ledger’s own creation. 213 model requests on claude-sonnet-5-5 used 436 uncached input, 485,125
cache-write, 48,920,486 cache-read and 220,517 output tokens. Under assumed per-token energy bands this is 1,174,554 J (326 Wh)
central, with a band of 131,924 to 11,374,169 J. Asked “what was the total energy of creating this repository?” over four decade-wide
bins (prior 2.00 bits), the propagated belief has entropy 0.86 bits, a gain of 1.14 bits, or about 1,035,057 J per bit — roughly 3.61e+26
times the Landauer floor at 300 K, a scale reference rather than a claim of thermodynamic eﬀiciency.
Clock time is recorded alongside order and progress: the session took 136.2 minutes of wall-clock, 43.7 of them agent-active (32%),
for 213 requests, about 370 kJ and 42.9 minutes per thousand words of manuscript prose. Scoring four questions the work answered
gives a nominal 7.1 bits (4.0 from measured quantities, 3.1 conditional on assumptions), an upper bound because the questions are
correlated and their priors were set after the fact.
Because providers publish no per-token energy, the ledger also measures local open-weights inference through the Ollama API with
idle-baseline subtraction and a regression for prefill and decode joules per token. That calibration protocol is implemented and tested
against a real loopback server but has not yet been run on physical hardware; every energy figure here is therefore conditional
on assumed coeﬀicients.
Keywords: energy accounting; large language models; agentic workflows; information gain; Landauer limit
2

![page3_img1.png](images/page3_img1.png)

## Page 4

2
Introduction
Two bodies of work rarely meet. Energy studies of machine learning estimate the cost of training and serving models [Strubell et al.,
2019, Patterson et al., 2021, Luccioni et al., 2023]. Research methodology asks how much a piece of work taught us. An agentic
research project spends both: tokens and watts on one side, answers on the other. We ask a single accounting question of any such
project: how many joules did it take to remove how many bits of uncertainty about what?
2.1
Contributions
1. A per-step ledger of exact provider-reported tokens by model, attributed to named time windows, stored as an append-only
hash-chained file.
2. An energy model with honest uncertainty: joules per token as low/central/high bands with correlated Monte-Carlo
propagation, plus a datacenter overhead (PUE) band. All defaults are labelled assumptions.
3. An information measure tied to a stated question: entropy reduction as a running estimate and a proper log score on
resolution.
4. A local-LLM calibration path that turns a local model’s wall-measured energy into measured prefill and decode joules per
token with bootstrap intervals.
5. A first measurement: the ledger accounts for its own creation (the Results section).
2.2
What this paper does not claim
It does not claim to know the energy per token of any hosted model. It does not claim that the bits gained about the creation-energy
question mean the underlying energy is now known; they measure how far the declared assumptions concentrate belief. It does not
claim the local calibration has been executed on hardware (the local-LLM calibration section).
The software lives in this repository’s src/energy_ledger/. It is built and rendered with the conventions of the research-project
template [Friedman, 2026]; no part of the method was added to that template.
3

## Page 5

3
Methodology
3.1
Tokens
For each model request the ledger records the provider’s own usage fields: uncached input 𝑛in, cache-write 𝑛cw, cache-read 𝑛cr and
output 𝑛out tokens (thinking tokens are a subset of output).
Transcripts stream a request as several lines sharing one message
identifier; the parser keeps one record per identifier with the field-wise maximum, because summing lines would over-count. Requests
are attributed to a step when their timestamp falls in the step’s half-open window [𝑡start, 𝑡end); others are reported as unattributed
rather than guessed. Committed usage data contains identifiers, models, times and counts only, never prompt text.
3.2
Energy
Energy of a request on model 𝑚is
𝐸= PUE
∑
𝑐∈{in,cw,cr,out}
𝑛𝑐𝜖𝑚,𝑐
where 𝜖𝑚,𝑐is joules per token for category 𝑐. Each 𝜖𝑚,𝑐and PUE is a band [ℓ,̄ 𝑥, ℎ]. Bands combine in two ways. Interval totals use all
lows, all centrals and all highs. Monte-Carlo totals draw each coeﬀicient log-uniformly in its band, sharing one draw per (model tier,
category) across all requests so that coeﬀicient error is correlated rather than averaged away, and report percentiles of total joules.
Defaults put decode above prefill by roughly an order of magnitude and cache reads another order lower; they are assumptions, not
vendor measurements, and are tagged assumption in the code. Local compute is added from the best available meter: an external
wall meter, GPU board power, RAPL, or, weakest, CPU-seconds times an assumed wattage; the method is recorded per step.
3.3
Information
A question has mutually exclusive hypotheses and a prior 𝑝0. A belief 𝑝has entropy 𝐻(𝑝) = −∑ℎ𝑝ℎlog2 𝑝ℎ[Shannon, 1948]. Entropy
reduction is 𝐻(𝑝0) −𝐻(𝑝). It is cheap but gameable: moving belief to near-certainty lowers entropy whether or not the belief is right.
When the question resolves to truth ℎ∗we use the log score gain
Δlog = log2
𝑝(ℎ∗)
𝑝0(ℎ∗)
a strictly proper rule [Good, 1952, Gneiting and Raftery, 2007]: confident wrong beliefs lose bits. For the creation-energy question
no ground truth for hosted-model energy exists, so only entropy reduction is available and is conditional on the declared bands.
3.4
Clock time
A request’s latency is not in the usage record, but each request is issued when the previous turn’s tools finish. The gap between
consecutive request timestamps inside a step is therefore the active turn (model plus tools) when it is at most an idle threshold, and
waiting otherwise (a person, CI, a pause). Time in a step before its first or after its last request is unobserved. The default threshold
is 120 seconds; every result is also reported at 60 and 300 seconds. Each step carries a kind (planning, software, ops, manuscript) so
cost can be summed by kind. Dividing central energy by active time gives a model-implied mean power, which is a consistency check
on the assumed coeﬀicients and not a measurement.
3.5
Questions and their bits
A single question undervalues the work, so four are scored. Measured questions (cache-read share of tokens, session wall-clock) are
resolved by exact measurement of the thing asked: the posterior is a point mass and the bits equal the proper log score log2(1/𝑝truth)
under a uniform prior. Assumption-conditional questions (total energy decade, active fraction) propagate evidence through declared
assumptions, and their bits are entropy reduction conditional on those assumptions. Priors were declared after the session, so the
bits measure value against a uniform prior over arbitrary bins, not pre-registered surprise, and each question’s bits are capped at
log2 of its bin count. Bits are summed only as a nominal total: outcomes are correlated (energy depends on tokens), so the sum is
an upper bound.
3.6
Value of information
Total joules are PUE times the sum over tier and category of tokens times a coeﬀicient. Revealing one coeﬀicient exactly, drawn
from its band, leaves the others uncertain. The expected drop in decade-posterior entropy, averaged over the revealed value, is the
expected value of perfect information in bits. It ranks which coeﬀicient a local calibration should pin down first.
4

## Page 6

3.7
Everyday units
Total joules are also divided by round reference values (gasoline gallon equivalent, phone, laptop and electric-car batteries, a boiled
litre of water, a day of household electricity and of brain activity) so the scale is intuitive. The constants are declared in one source
file and quoted with their basis in the results table; they compare energy content only.
3.8
Joules per bit and the physical floor
Total joules (model plus local) divided by bits gained gives joules per bit. Erasing one bit at temperature 𝑇costs at least 𝑘𝐵𝑇ln 2
[Landauer, 1961, Bérut et al., 2012], 2.871e-21 J at 300 K. We report the ratio of observed joules per bit to that floor to make the
gap visible; it is a scale reference, not a claim that inference operates near it.
3.9
Integrity
Ledger events are JSON lines, each carrying the SHA-256 of its predecessor and its own body. Verification and reporting refuse an
edited, reordered or inserted event. This is tamper-evidence, not proof that what was logged is true.
5

## Page 7

4
Results: the ledger accounts for its own creation
Question. What was the total energy, in joules, of the agentic work that created this repository? Hypotheses are four decade bins
of total joules (below 10 kJ, 10 to 100 kJ, 100 kJ to 1 MJ, above 1 MJ). Prior is uniform (2.00 bits).
4.1
Tokens
The creation session spanned 136 minutes and made 213 deduplicated requests across 16 attributed steps on claude-sonnet-5-
5. Advisor models configured for the session: claude-opus-5-5; their tokens are not reported in the transcript usage and are not
counted, so all totals are lower bounds.
Table 1: Provider-reported tokens for the creation session, and each category’s share of tokens and of central energy.
category
tokens
share of tokens
share of central energy
uncached input
436
0.0%
0.0%
cache write
485,125
1.0%
5.0%
cache read
48,920,486
98.6%
50.0%
output (of which thinking: 58,249)
220,517
0.4%
45.1%
all categories
49,626,564
Figure 2: Token share versus central-energy share by category. Cache reads dominate the token count; how much they matter for
energy is set by the assumed coeﬀicients.
Per step, the same counts are:
Table 2: Tokens and energy by step. Step windows are assigned after the fact and are judgment calls.
step
req.
input
cache wr.
cache rd.
output
central J
band J
01-explore-template
3
6
67,072
291,820
3,632
20,268
2,257 to 198,870
02-create-private-repo
2
4
6,456
249,125
3,603
12,412
1,534 to 101,104
03-implement-ledger-core
5
9
18,205
685,876
19,442
57,077
7,371 to 421,832
04-tests-lint-typecheck
4
8
9,268
612,710
2,802
15,190
1,701 to 147,850
05-cli-usage-export
4
7
8,225
645,891
10,191
33,197
4,164 to 262,097
06-docs-and-publish
14
29
18,855
2,444,982
7,522
49,659
5,379 to 507,903
07-pr-ci-monitor-and-fix
17
38
10,970
3,241,881
3,299
48,141
4,776 to 552,279
08-scope-standalone-rebuild
11
22
20,061
2,259,054
9,264
51,752
5,763 to 507,943
09-restructure-and-library-
extensions
18
35
43,513
4,338,046
39,158
151,262
18,173 to 1,303,399
10-tests-and-coverage
16
31
21,929
4,382,290
8,076
74,605
7,727 to 811,424
11-manuscript-and-metadata
8
16
8,406
2,288,586
5,855
42,526
4,542 to 443,746
12-render-validate-debug
6
11
9,677
1,770,348
4,982
34,364
3,698 to 354,814
13-trim-ci-docs-and-final-refresh
8
15
12,948
2,454,976
8,314
50,969
5,587 to 512,401
14-visuals-authorship-cleanup
25
52
44,308
8,313,963
27,435
170,935
18,687 to 1,725,159
6

![page7_img1.png](images/page7_img1.png)

## Page 8

step
req.
input
cache wr.
cache rd.
output
central J
band J
15-clock-time-and-information-
methods
13
28
104,542
3,075,050
25,173
109,864
12,840 to 995,707
16-manuscript-final-render
59
125
80,690
11,865,888
41,769
252,334
27,725 to 2,527,641
4.2
Energy
Under the assumed bands the interval total is 131,924 to 11,374,169 J, central 1,174,554 J (36.6 to 3,159 Wh, central 326 Wh).
Monte-Carlo draws (20,000) give a 95% interval of 294,684 to 6,738,860 J with median 1,776,990 J. Local compute added 700 J
(method: cpu-time-estimate), which is negligible beside the model-side estimate.
Figure 3: Energy by step. Left: central estimate stacked by token category. Right: the assumed band on a log axis, central as a dot.
4.3
Everyday comparisons
Joules are hard to feel, so the central estimate is also expressed in familiar units. It equals 9.7 thousandths of a US gallon of gasoline,
about 21.8 smartphone batteries, 5.4 laptop batteries or 125 AA cells, 3.5 litres of water brought to the boil, 0.5 percent of an
electric-car pack, or 16 minutes of a US household’s electricity. The band spans about two orders of magnitude, so these are scale
references and not precise equivalents.
Table 3: The creation expressed in everyday units. Unit values are round public reference figures, declared in the source; the band is
the assumed low-to-high energy range.
unit
J per unit
basis
low
central
high
food Calorie (kcal)
4,184
thermochemical kilocalorie
31.5
281
2,718
AA alkaline cell
9,400
about 2.6 Wh of stored energy
14.0
125
1,210
smartphone battery
5.4e+04
about 15 Wh
2.4
21.8
211
7

![page8_img1.png](images/page8_img1.png)

## Page 9

unit
J per unit
basis
low
central
high
laptop battery
2.16e+05
about 60 Wh
0.611
5.4
52.7
litre of water boiled
3.35e+05
4186 J/(kg K) x 80 K, 20 to 100 C
0.394
3.5
34.0
human brain, one day
1.73e+06
about 20 W for 24 h
0.076
0.679
6.6
US household electricity, one day
1.04e+08
about 29 kWh per day
0.001
0.011
0.109
US gallon of gasoline
1.213e+08
33.7 kWh gasoline-gallon equivalent
(EPA)
0.001
0.010
0.094
electric-car battery pack
2.16e+08
about 60 kWh
6.1e-04
0.005
0.053
Figure 4: The creation in everyday units on a log axis, with the assumed band.
Gasoline is a useful anchor because it carries chemical, not delivered, energy: burning a gallon in a car delivers a fraction of its content
as motion, whereas the ledger’s joules are electricity at the datacenter boundary. The comparison is of energy content only.
4.4
Clock time and resources
The session took 136.2 minutes of wall-clock. At the default threshold 43.7 minutes (32%) were agent-active; the active fraction is
26% at the 60 s threshold and 42% at 300 s. Central energy over active time implies a mean power of 448 W, a model-implied figure.
8

![page9_img1.png](images/page9_img1.png)

## Page 10

Figure 5: Creation on the clock. Top: steps on UTC clock time coloured by kind, one tick per model request, with wall-clock, active
share and request count. Bottom: cumulative central energy with the assumed band.
Table 4: Clock time per step. Active time uses the default idle threshold; the remainder of each step is unobserved or waiting.
step
kind
wall min
active min
active
req.
01-explore-template
planning
1.0
0.5
49%
3
02-create-private-repo
ops
0.4
0.1
15%
2
03-implement-ledger-core
software
1.9
1.4
74%
5
04-tests-lint-typecheck
software
0.8
0.5
58%
4
05-cli-usage-export
software
0.7
0.5
81%
4
06-docs-and-publish
ops
3.2
1.9
59%
14
07-pr-ci-monitor-and-fix
ops
3.8
1.9
51%
17
08-scope-standalone-rebuild
planning
3.0
1.7
58%
11
09-restructure-and-library-extensions
software
4.0
3.8
93%
18
10-tests-and-coverage
software
3.0
2.4
82%
16
11-manuscript-and-metadata
manuscript
1.8
0.8
44%
8
12-render-validate-debug
manuscript
2.4
1.8
76%
6
13-trim-ci-docs-and-final-refresh
ops
2.2
1.9
86%
8
14-visuals-authorship-cleanup
manuscript
8.8
8.3
94%
25
15-clock-time-and-information-methods
software
5.8
4.2
73%
13
16-manuscript-final-render
manuscript
93.3
11.9
13%
59
9

![page10_img1.png](images/page10_img1.png)

## Page 11

Table 5: Resources by kind of work.
kind
wall min
active min
central kJ
share of kJ
planning
4.0
2.2
72
6%
software
16.3
12.9
441
38%
ops
9.6
5.8
161
14%
manuscript
106.3
22.8
500
43%
Figure 6: Resources by kind of work: wall-clock and active minutes, central energy, and model-implied mean power.
Cost of a manuscript. Steps tagged manuscript took 106.3 minutes and 500 kJ (43% of the total). That is a lower bound for
producing the manuscript, since it depends on the software, analysis and operations around it; the whole-project figures are the upper
bound. The numbered sections hold 3,177 words of prose, so the whole project cost 370 kJ and 42.9 minutes per thousand words, or
15,621 tokens per word.
4.5
Information
Binning the Monte-Carlo draws gives the posterior in the posterior figure: 0.000 below 10 kJ, 0.000 for 10 to 100 kJ, 0.287 for 100
kJ to 1 MJ and 0.713 above 1 MJ. Entropy falls from 2.00 to 0.86 bits, a gain of 1.14 bits. This gives 1,035,057 J per bit (band
116,804 to 10,017,954), about 3.61e+26 times the Landauer floor.
Table 6: Energy per bit of uncertainty reduced.
The first five rows use the energy-decade question; the last uses the nominal
four-question portfolio and is an upper bound.
quantity
value
bits gained about the energy decade
1.14 bits
energy per bit (central)
1,035,057 J/bit
energy per bit (band)
116,804 to 10,017,954 J/bit
Landauer floor at 300 K
2.871e-21 J/bit
observed / Landauer floor
3.61e+26
bits per megajoule (nominal portfolio)
6.1
10

![page11_img1.png](images/page11_img1.png)

## Page 12

Figure 7: Left: Monte-Carlo distribution of total energy with decade edges, median and 95% interval. Right: prior and posterior
belief over the energy decade.
A secondary question asks whether output tokens account for more than half of the joules. Given the bands the probability is 0.36:
cache reads are so numerous that the answer depends on the ratio of cache-read to output coeﬀicients, which the assumed bands do
not pin down. Only measurement narrows it, as described in the local-LLM calibration section.
4.6
What the work is worth in bits
Table 7: Questions scored in bits. Measured questions use the log score; conditional ones use entropy reduction.
id
question
basis
bins
bits
Q1
Total energy decade (J)
assumption-conditional
4
1.14
Q2
Cache-read share of tokens
measured
4
2.00
Q3
Session wall-clock
measured
4
2.00
Q4
Agent-active fraction of wall-clock
assumption-conditional
4
2.00
Figure 8: Bits per question against each question’s ceiling. Measured and assumption-conditional bits are separate classes.
The nominal total is 7.1 bits, 4.0 measured and 3.1 conditional, an upper bound. Against it the session cost 164,608 J per nominal
bit, or 6.1 bits per megajoule, 0.05 bits per minute and 2.2 bits per thousand words. These rates compare designs of the same ledger,
11

![page12_img1.png](images/page12_img1.png)

![page12_img2.png](images/page12_img2.png)

## Page 13

not research projects: the measured questions are near the ceiling by construction, so the informative number is the one about the
physical quantity, 1.14 bits about energy.
Which measurement is worth most. Learning sonnet/cache_read exactly adds an expected 0.26 bits about the energy decade,
sonnet/output adds 0.14, and all other coeﬀicients together 0.01. A local calibration should therefore target those two coeﬀicients
first.
Figure 9: Expected bits added by learning each coeﬀicient exactly.
4.7
Reading the result
The posterior mass is a statement about our assumptions. Narrowing the coeﬀicient bands, not collecting more tokens, is what would
add bits. The ledger therefore reports a large joules-per-bit figure without apology: energy was spent and the declared model leaves
part of the decade question open.
12

![page13_img1.png](images/page13_img1.png)

## Page 14

5
Local-LLM calibration protocol
Hosted-model energy is unpublished, but a local open-weights model can be metered. The energy_ledger package implements the
following protocol against the Ollama HTTP API [Ollama contributors].
1. Exact tokens.
/api/generate with stream: false returns prompt_eval_count and eval_count; tokens are read back,
never estimated from word counts.
2. Meter.
Choose the best available rung: an external wall meter or smart plug via a command that prints watts (system
boundary, preferred); NVIDIA board power via nvidia-smi (GPU only); RAPL (CPU package only). Power is integrated by
trapezoid-rule sampling in a thread, closing the final partial interval.
3. Idle baseline. Measure mean idle watts for a fixed interval and subtract it over each run’s wall time, so only the marginal
energy of inference is attributed.
4. Warm start. Run one unmetered generation so model load is outside the measured region.
5. Design. A full factorial over prompt length and output length with repeats decorrelates prefill from decode.
6. Fit. Ordinary least squares 𝐽net = 𝑎𝑛prompt + 𝑏𝑛out + 𝑐with 95% bootstrap intervals gives prefill 𝑎, decode 𝑏and per-request
overhead 𝑐. Rank-deficient designs are rejected.
7. Use. calibrated_model gives that local model measured coeﬀicients while other tiers keep their assumed bands. Cache-read is
not observable through Ollama and is set as an explicit assumed ratio of prefill. anchor_hosted is an opt-in, explicitly assumed
transfer to a hosted tier through a declared scale band; it is never applied by default.
5.1
What was verified, and what was not
The tests run a real loopback server speaking the Ollama protocol whose work takes wall time proportional to token counts, with a
real power source that reports load watts while busy. The fit recovers the known per-token joules within tolerance, decode exceeds
prefill, and invalid designs are refused. This verifies the estimator. It does not verify any physical model: no Ollama server, GPU
or power meter was available where this repository was built, and RAPL was absent. No measured joules-per-token figure from real
hardware appears in this paper. Running scripts/calibrate_local_llm.py on the user’s machine produces one.
5.2
Transfer limits
Even a good local measurement bounds hosted energy only through assumptions about parameter count, batching, quantisation and
hardware. We therefore treat local calibration as (i) exact for the local model on that machine, (ii) informative about the shape
(decode over prefill, cache-read over prefill), and (iii) an anchor for hosted models only with a declared scale band.
13

## Page 15

6
Limitations and threats to validity
• Assumed coeﬀicients. Every hosted-model energy figure rests on declared bands, not vendor data. The posterior over energy
decades is conditional on them.
• Lower bound on tokens. Advisor-model tokens and any provider-side hidden computation are not in the transcript usage.
Steps outside the transcript (human time, other tools) are not counted.
• System boundary. Datacenter energy is modelled at the IT boundary times a PUE band; embodied energy of hardware,
networking, cooling of user devices and the user’s own client are excluded.
• Step attribution. Step windows for the creation were assigned after the fact from timestamps and the work phase, not
recorded live; boundaries are judgment calls.
• No ground truth.
Without a resolution, only entropy reduction is available, and it is gameable.
We state the bits as
conditional, not as knowledge about the physical world.
• Prior arbitrariness. The decade bins and uniform prior are a modelling choice; another binning gives a different bit count.
• Local calibration unexecuted. See the verification subsection of the calibration section.
• Single run. One creation session is one sample; nothing here generalises across projects.
• Idle threshold. Active versus waiting time depends on a declared threshold; results are shown at three. Unobserved time
inside a step is neither active nor waiting.
• Post-hoc priors and correlated questions. Priors for the portfolio were declared after the session and the four outcomes
are correlated, so the nominal bit sum is an upper bound and not an amount of knowledge.
• Manuscript cost bounds. Steps tagged manuscript give a lower bound on manuscript cost; the whole project is the upper
bound. Tags are judgment calls.
• Clock times. Timestamps come from request records; tool run time between requests is inferred from gaps, not measured.
14

## Page 16

7
Reproducibility
All numbers in the Results section are produced by scripts/creation_analysis.py from committed, prompt-free usage data (data/
creation_usage.json, data/creation_steps.json, data/creation_local.json) and injected through scripts/z_generate_
manuscript_variables.py; none is typed by hand. Monte-Carlo draws are seeded (seed 20261209, 20,000 samples). The ledger file
output/data/creation_ledger.jsonl is hash-chained and verified before every report.
uv run pytest projects/active/energy_ledger/tests --cov=projects/active/energy_ledger/src
uv run python projects/active/energy_ledger/scripts/creation_analysis.py
uv run python scripts/pipeline/stage_03_render.py --project active/energy_ledger
To refresh the creation data from a Claude Code session, run python -m energy_ledger export-usage --transcripts <session
dir> --out data/creation_usage.json and update the step windows; scripts/refresh_creation_data.py --transcripts
<dir> --new-step NAME --kind KIND does both and keeps clock times current. Raw transcripts contain prompts and must not be
committed.
7.1
Availability
Version 0.1.0 is archived at doi:10.5281/zenodo.25024886. The source repository is https://github.com/docxology/agentic-energy-
ledger; the method, tests, frozen data and manuscript sources are under projects/active/energy_ledger/. The library installs
without the vendored rendering template.
15

## Page 17

References
Antoine Bérut, Artak Arakelyan, Artyom Petrosyan, Sergio Ciliberto, Raphaël Dillenschneider, and Eric Lutz. Experimental verifi-
cation of Landauer’s principle linking information and thermodynamics. Nature, 483:187–189, 2012. doi: 10.1038/nature10872.
Daniel Ari Friedman. A template/ approach to reproducible generative research: Architecture and ergonomics from configuration
through publication. https://doi.org/10.5281/zenodo.19139090, 2026.
Tilmann Gneiting and Adrian E. Raftery. Strictly proper scoring rules, prediction, and estimation. Journal of the American Statistical
Association, 102(477):359–378, 2007. doi: 10.1198/016214506000001437.
I. J. Good.
Rational decisions.
Journal of the Royal Statistical Society: Series B, 14(1):107–114, 1952.
doi: 10.1111/j.2517-
6161.1952.tb00104.x.
Rolf Landauer. Irreversibility and heat generation in the computing process. IBM Journal of Research and Development, 5(3):183–191,
1961. doi: 10.1147/rd.53.0183.
Alexandra Sasha Luccioni, Sylvain Viguier, and Anne-Laure Ligozat. Estimating the carbon footprint of BLOOM, a 176B parameter
language model. Journal of Machine Learning Research, 24(253):1–15, 2023.
Ollama contributors. Ollama API documentation. https://github.com/ollama/ollama/blob/main/docs/api.md. Accessed 2026-12-09.
David Patterson, Joseph Gonzalez, Quoc Le, Chen Liang, Lluis-Miquel Munguia, Daniel Rothchild, David So, Maud Texier, and Jeff
Dean. Carbon emissions and large neural network training. arXiv preprint arXiv:2104.10350, 2021.
Claude E. Shannon. A mathematical theory of communication. Bell System Technical Journal, 27(3):379–423, 1948. doi: 10.1002/j.
1538-7305.1948.tb01338.x.
Emma Strubell, Ananya Ganesh, and Andrew McCallum. Energy and policy considerations for deep learning in NLP. In Proceedings
of the 57th Annual Meeting of the Association for Computational Linguistics, pages 3645–3650, 2019. doi: 10.18653/v1/P19-1355.
16


---
*Extraction method: pymupdf*
