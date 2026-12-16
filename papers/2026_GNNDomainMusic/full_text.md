# Full Text: Timing and tonal inference in changing musical ensembles

> Extracted from `gnn-domain-music.pdf`

---

## Page 1

Timing and tonal inference in changing
musical ensembles
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247867

## Page 2

1
Duet next-onset error
Figure 1: The bars show the median of the ten duet performance medians for each filter.

## Page 3

2
Quartet next-onset error
Figure 2: The bars show the median of the ten quartet performance medians for each filter.
2

## Page 4

3
Probability on the simulated leader
Figure 3: The switching filter assigns the simulated leader more probability when cue symbols are visible.
3

## Page 5

4
Quartet spread due to the impulse
Figure 4: The mean paired increase in quartet spread peaks at the injected onset and then decays.
4

## Page 6

Contents
1
Duet next-onset error
1
2
Quartet next-onset error
2
3
Probability on the simulated leader
3
4
Quartet spread due to the impulse
4
5
Abstract
7
6
Introduction
7
6.1
Timing provenance and changes in musical context . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
Methods
8
7.1
Separate clocks for generation and observation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Details of the earlier synthetic controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Exogenous oscillator playback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Admissible observations
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Forecasting
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.6
Pilot metrics
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.7
Separating role inference from its use . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.8
What is a second measurement worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.9
Cue information under different leader phases . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.10 When delay prevents role information from arriving . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.11 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8
Results
11
8.1
Inference and actuation under different packet clocks . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8.2
Earlier fixed-playback diagnostics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.3
Prediction and correction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
Role cues
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.5
Dependence on the correction gain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.6
Matched recovery . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.7
Optional sensing control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.8
Accurate role estimates can worsen the timing forecast . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.9
Cues under longer partner delay
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
9
Interpretation of the original control
15
9.1
Scope of the earlier controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10 Two linked experiments
15
10.1 Cue delay, cue loss and tempo shock in ensemble forecasting . . . . . . . . . . . . . . . . . . . . . . . .
15
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.2 Harmonic inference after an unannounced modulation
. . . . . . . . . . . . . . . . . . . . . . . . . . .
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
11.1 Study I. Tempo forecasting under delayed and missing cues . . . . . . . . . . . . . . . . . . . . . . . .
19
11.2 Study II. Harmonic inference after modulation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
12 Prospective replication and sensitivity
20
12.1 Tempo forecasting under delayed and missing cues
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
12.2 Harmonic inference after modulation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
5

## Page 7

13 Exploratory sensitivity of the comparisons
21
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.2 Period error avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
13.3 Tonal error avoided . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
13.6 Does the listener recover a clock or follow a leader? . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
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
An ensemble cue has both an emission time and an arrival time.
We tested which time should guide a next-
beat forecast, then studied how long earlier pitch evidence should influence inference after a change of key. In a
preregistered replication, each synthetic study used 512 fresh paired worlds.
Under stress, using the age of the
delivered cue reduced period error by 0.7376 milliseconds (paired standard error 0.02539). Discounting older pitch
evidence reduced the fraction of incorrect tonal assignments by 0.1003 (0.008685). Recovering dropped cues changed
the timing advantage only slightly. Cleaner pitch evidence nearly doubled the tonal advantage. A test with recorded
performances would need to separate sensitivity to message age from following a particular player, and rapid detection
of a new key from spurious switches.
6
Introduction
A cue heard late can identify who led an earlier beat without reliably identifying the current leader.
An onset
packet can also arrive later than the state it describes. We ask two questions of the same synthetic score. First,
does attaching each observation to its emission beat improve inference about independently switching tempo and
leadership? Second, does that change improve synchrony and post-impulse recovery when its posterior controls an
oscillator? Fixed playback and receipt-dated closed-loop control serve different comparison roles.
An ensemble player has to estimate where the other voices will enter before those entrances can be heard. The latest
audible onset may belong to an earlier score position. When tempo changes, projecting that observation forward
requires both a period estimate and a choice about how much to rely on each performer. The same onset can carry
information about a shared pulse, an individual deviation and a change in leadership.
Models of ensemble timing have studied how players adjust in response to phase errors. Wing and colleagues modeled
first-order correction in string quartets and found different patterns of estimated adjustment among performers [Wing
et al., 2014]. Demos and colleagues examined bidirectional delay coupling as a model of coordinated action [Demos
et al., 2019]. Those studies motivate two distinct ingredients here, a relative timing rule and an observation delay.
The earlier open-loop control gives every filter the same timing stream so that a difference in prediction can be traced
to the rule applied to that stream.
A categorical leadership state gives the predictor an additional source of structure.
A leader’s onset can carry
extra weight even when all players share a common tempo.
Active-inference work on meter perception uses a
generative model to assign probability to latent rhythmic structure and to select movement from its expected sensory
consequences [Matthews et al., 2026]. Here a categorical belief instead weights phase references for the next onset
forecast. The scored decisions are deterministic predictions issued against exogenous playback.
We ask whether a switching leadership model improves next-onset predictions for delayed duets and quartets. We
pair cue-visible and cue-masked scores within each performance to ask whether a better estimate of the simulated
leader is accompanied by lower timing error. Keeping the same symmetric forecast in both conditions lets us examine
how cue visibility changes the relative ranking. We also vary the gain linking inferred roles to predicted onsets. If
role identification alone guaranteed better timing, increasing reliance on a more accurately identified leader should
preserve the direction of the cue effect. A separate matched intervention verifies recovery measurement by changing
one generated onset while holding the clock and innovation streams fixed. The simulator scores forecasts against
target onsets, role probabilities against its hidden labels, and recovery against within-beat spread over time.
In repeated performances by one quartet, Timmers and colleagues linked the first violinist’s bow speed to the starting
tempo. Subsequent timing dependencies could involve different players [Timmers et al., 2014]. That distinction
motivates a test of role labels that remain informative even when the leader’s timing has no special position relative
to the pulse. We vary the phase offset independently of cue visibility and ask how the timing utility of the same role
cue changes with ensemble size and the phase convention.
We also test whether transmitting useful role cues with stale partner onsets changes their forecast value. Delay varies
within the same performances, with a final control in which no partner packets arrive during the forecast horizon.
6.1
Timing provenance and changes in musical context
String-quartet studies describe feedback correction and leadership using performed timing and available auditory or
visual cues [Wing et al., 2014] [Timmers et al., 2014]. The timing experiment isolates one ingredient within a shared
external pulse. It asks whether cue weighting should depend on elapsed beats since emission or elapsed beats since
7

## Page 9

delivery. Delays, loss, and tempo changes are crossed while the two arms see the same cues. The emission-aware
forecaster reduces mean timing loss in the recorded conditions, with a larger difference under stress. A delayed packet
could be less useful because it describes an earlier period, or because delayed observations come from less reliable
sources in an actual ensemble. The model assigns age and reliability through its simulation law.
The modulation study changes tonal center without changing the delivery times of the pitch-class observations.
Discounting older diatonic evidence aids mean recovery in the tested worlds, although the gain shrinks in the stressed
setting. This need for recency could reflect a genuine modulation or a short chromatic passage in a stable key. To
distinguish these explanations, an ensemble experiment could vary monitor delay independently of cue fidelity and
cross an imposed tempo change with fixed tempo. A separate tonal listening experiment could compare matched
chromatic passages with and without lasting modulation, collect time-resolved listener judgments, and stratify results
by harmonic role rather than relying on chord pitch-class membership alone.
6.2
Two questions for independent validation
Does emission-aware cue weighting improve period forecasts across delay, cue loss and tempo shocks? Can discounting
old pitch-class evidence improve tonal-center estimates after unannounced modulation? Each question has its own
observation process, score, recovery endpoint and independent generator. The original control provides a separate
point of reference.
7
Methods
7.1
Separate clocks for generation and observation
The 36-beat process has independent categorical tempo and leader transitions. Each keeps its state or redraws from a
uniform prior with probability 0.16 for tempo or 0.24 for leadership. Tempo determines a 500- or 465-ms score period.
Each beat emits a noisy tempo indicator and a noisy leader indicator, both tagged by emission beat. The tempo
packet carries the measured onset vector for that beat. Report noises, packet delays and losses use independent,
seed-addressed streams. The development duet delivers timing packets with a delay of zero to one beat and cues
after one to three beats. The held-out quartet uses one to three beats for timing and two to five beats for cues, with
higher loss rates. All arms share the score, hidden states, disturbances and packet clocks. The measured onset vector
can change under actuation.
For a binary projection of the filter, let 𝑝be the emission-beat prior, ℓ0, ℓ1 the received likelihood factors and 𝑏00, 𝑏10
the probabilities of the next state being zero. After conditioning and one prediction the probability is
Pr(𝑋𝑡+1 = 0 ∣𝑦𝑡) = 𝑝ℓ0𝑏00 + (1 −𝑝)ℓ1𝑏10
𝑝ℓ0 + (1 −𝑝)ℓ1
.
(1)
Delayed observations insert their likelihoods at their own score beats and recompute the affected forward suﬀix.
The receipt-dated controller uses the same likelihood law but inserts every report at receipt. Each policy forms a
predicted period from its filtered tempo state. The closed-loop actuator moves toward the leader-weighted onset
of the newest available timing packet, with exponential age attenuation and a 15-ms maximum move scaled by the
predicted beat period. Fixed playback computes forecasts with zero moves. The correction affects the next oscillator
state. Recovery starts at a 65-ms impulse on beat index 12 and requires three beats in succession with spread at
most 18 ms. The latency is the start of that run. Censoring means that no such run was completed during the score.
Proposition 1 (Delayed filtering and stable zero-delay correction). Equation eq. 1 normalizes at the emission
beat before pushing mass through the transition. In the no-delay, noise-free, unclipped case with common target
and gain 𝑔, multiplying by phase retention 𝜌scales each signed pairwise phase difference by 𝜌(1 −𝑔). If 0 ≤𝜌≤1,
0 < 𝑔≤1 and the difference is nonzero, its magnitude strictly contracts. The exact Lean claims do not cover stale
or clipped corrections.
7.2
Details of the earlier synthetic controls
7.3
Exogenous oscillator playback
Let 𝑏= 1, … , 𝐵index score beats and 𝑗= 0, … , 𝑁−1 index performers. The fixture has 𝐵= 32 and runs with
𝑁= 2 and 𝑁= 4. A score clock 𝑐𝑏starts at zero and advances by 𝑇𝑏= 500 ms before beat 17 and by 𝑇𝑏= 470 ms
8

## Page 10

from beat 17 onward. The simulated leader 𝐿𝑏is performer zero through beat 16 and performer one thereafter. For
each voice we update a continuous residual 𝑧𝑏𝑗and emit an onset 𝑥𝑏𝑗:
𝑧𝑏𝑗= 𝜌𝑧𝑏−1,𝑗+ (1 −𝜌)𝜇𝑏𝑗+ 𝜖𝑏𝑗+ 𝐼𝑏𝑗,
𝑥𝑏𝑗= 𝑐𝑏+ 𝑧𝑏𝑗,
𝜇𝑏𝑗= −6 ms 1{𝑗= 𝐿𝑏}.
(2)
The residuals begin at zero, 𝜌= 0.65, and innovations are independent uniform draws from [−2, 2] ms. An impulse
𝐼12,1 = 60 ms is the only nonzero intervention term. It directly changes a single onset and persists in the struck
oscillator through the residual recursion. The common clock drives all voices, and no oscillator reads another voice’s
phase. A binary cue accompanies each onset with probability 0.70 for the leader and 0.18 for a follower. Independent
per-event streams keyed by seed, component, beat and player align matched simulations even when the number of
voices or the impulse changes.
7.4
Admissible observations
Observer 𝑖forecasts immediately at 𝑥𝑏𝑖. A partner event emitted at 𝑥𝑘𝑗with score index 𝑘≤𝑏is eligible once
𝑥𝑘𝑗+120 ms ≤𝑥𝑏𝑖. The observer sees its own current onset plus each newly delivered partner event once. Simultaneous
eligible deliveries are sorted by timestamp, score index and performer. No interpolation is required. Playback requires
each beat to finish before any onset of the following beat, ensuring every next-beat prediction precedes its target.
The evaluator retains the full onset matrix, clock, leader and cue rows. In the cue ablation, the partner event’s cue
field is replaced with a missing value and all event times are preserved.
7.5
Forecasting
Each observer begins with a period estimate of 500 ms and updates it from differences of successive own onsets
with gain 𝛼= 0.25. Let̂ 𝑇𝑏𝑖be this estimate, and let voice 𝑗’s latest eligible onset be 𝑥𝑘𝑗. The local projection
is 𝑝𝑗= 𝑥𝑘𝑗+ (𝑏+ 1 −𝑘)̂𝑇𝑏𝑖. The fixed filter places full weight on voice zero when its projection is available and
uses the observer’s own projection at startup otherwise. The symmetric filter distributes weight equally among the
available projections. The switching filter uses a categorical vector 𝑞over all voices, initialized uniformly. Before
incorporating cues, 𝑞mixes with the uniform distribution with weight 0.06. Each newly arrived partner event adds
a clipped log-weight proportional to the negative same-score onset offset relative to the observer. A 24 ms timing
scale and clipping at two log units bound this term. An available cue multiplies the emitting voice’s weight by its
Bernoulli likelihood ratio under leader versus follower probabilities. Multiple deliveries contribute separately. The
normalized categorical weights are restricted and renormalized over voices with available projections before forming
the reference.
For normalized reference weights 𝑤𝑗, the common reference is 𝑚= ∑𝑗𝑤𝑗𝑝𝑗. A partner forecast iŝ 𝑥𝑏+1,𝑗= 𝑝𝑗+
𝛾(𝑚−𝑝𝑗) with correction gain 𝛾= 0.60. A partner with no history is forecast at 𝑚. The predicted onsets exclude
the observer’s own onset. The correction cost is the mean absolute adjustment across partner forecasts and has
units of milliseconds. It charges zero for missing partners whose fallback already equals the reference. The fixed and
symmetric filters always produce the same result whether cue symbols are visible or masked.
7.6
Pilot metrics
For each seed and ensemble size, onset error is the median absolute error over directed observer-to-partner forecasts.
The development summary takes a median of those performance medians and reports paired differences at the seed
level within each ensemble size. Categorical tracking is the mean probability assigned to the true leader at the current
observer beat. Its role probabilities are used for a diagnostic comparison between cue conditions.
For the cue sensitivity, subtract each cue-masked switching score from the cue-visible score within the same seed
and ensemble size. A positive probability difference means the cues improve role tracking. A negative onset-error
difference means the cues improve median timing error in milliseconds. Count the signs and take the median paired
timing difference within each size. Verify that the symmetric score is unchanged when cues are masked and use it as
the common control for both timing contrasts. Recompute the cue timing median after omitting each seed in turn
as an influence check. Omissions do not train or select a model, and their range is descriptive.
9

## Page 11

Define spread 𝑆𝑏= max𝑗𝑥𝑏𝑗−min𝑗𝑥𝑏𝑗.
Recovery is the first run starting at or after the impulse with three
consecutive values of 𝑆𝑏at most 20 ms. We report the run’s starting beat minus the impulse beat. A performance
with no qualifying run by the end is right-censored. The matched no-impulse world uses the same seed and dynamics
and sets 𝐼12,1 = 0. All episode scores and recovery measurements are in evidence/pilot.json.
7.7
Separating role inference from its use
The probability on the true leader ignores how the remaining mass is distributed. We therefore evaluate the entire
categorical vector 𝑞𝑏𝑖with a Brier loss at each observer’s forecast time. With 𝐹the set of observer and beat pairs,
the performance score is
𝐵role =
1
|𝐹|
∑
(𝑏,𝑖)∈𝐹
𝑁−1
∑
𝑗=0
(𝑞𝑏𝑖,𝑗−1{𝐿𝑏= 𝑗})
2 .
(3)
Lower scores reward placing mass on the current leader. We vary the forecast gain over zero, 0.30, 0.60 and one,
using identical playback and checking that each cue condition retains its framewise role scores. We first subtract
masked from visible scores within performance. We then average paired Brier differences and take the median paired
onset difference within each size. The latter need not scale linearly with gain because target positions and absolute
errors differ across forecasts.
7.8
What is a second measurement worth?
The two readings concern a slowing beat. Neither identifies the leader, and the binary model cannot measure the
magnitude of an onset error in milliseconds.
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
(4)
We compare buying the first reading with skipping it, adding the first fee only on purchase. We integrate over all
possible reports and propagate each posterior through the transition before evaluating 𝑉. A fixed schedule commits
to both decisions at the outset. Independent enumeration of hidden paths checks the solution for every fee pair.
Both fees scale together from zero through eight times their base values.
7.9
Cue information under different leader phases
Definition 1 (Paired cue effect). On a fixed generated performance, subtract cue-masked loss from cue-visible
loss. Compute one contrast for the average categorical Brier score over observer beats and another for the mean
absolute onset error over directed forecasts, in milliseconds.
For fixed playback and delivery lag, write 𝑎𝑘for the projected time of voice 𝑘, 𝑝𝑘and 𝑞𝑘for the normalized reference
weights with and without cues, and 𝑔for the phase gain. Then the cue perturbation of the timing reference is
Δ𝑚= ∑
𝑘
(𝑝𝑘−𝑞𝑘)𝑎𝑘.
(5)
Proposition 2 (Cue transmission through the timing reference). For a target with an observed projection,
masking cues shifts the visible-minus-masked forecast by 𝑔Δ𝑚. For an unseen target the shift is Δ𝑚. If projected
times coincide, changing the weights has no effect on timing at that frame.
To prove Proposition 2, compare the two predictions (1 −𝑔)𝑎𝑗+ 𝑔𝑚for a target with projection 𝑎𝑗. The timing
observations and the period estimate match, leaving only the difference in 𝑚in eq. 5. For missing projections, the
10

## Page 12

reference itself supplies the forecast. Finally, the normalized weights each sum to one, so their difference sums to
zero. With two projected times 0 and 10 ms, for example, let the cue raise the weight on the first voice from 0.5 to
0.9. If the first voice is the leader, this improves Brier loss. With 𝑔= 0.6, the second voice’s forecast shifts from 7.0
ms to 4.6 ms. If its realized time is 8 ms, its absolute error rises from 1.0 to 3.4 ms.
We generated 32 new paired performances of each size at each leader phase target (−6, 0 and +6 ms relative to the
followers’ target). We held the tempo sequence, role labels, cue draws, timing innovation streams, partner delay at
120 ms and forecast gain at 0.60. This retains the same potential cue sequence across phase offsets. A change in
onsets can still change exactly when a delayed cue enters a view. Within each phase condition, revealing or masking
the cue symbols keeps the onset and delivery times fixed. The phase target is a parameter of the generator. The
forecasting rule continues to treat earlier partners as stronger timing evidence for leadership. We scored the four
forecast origins from immediately before through two beats after handover as a local diagnostic. Intervals resample
32 whole matched performances 2,000 times within each size and phase condition. Interactions pair the late and
early contrasts at the same seed before resampling.
7.10
When delay prevents role information from arriving
With the nominal early leader phase fixed, generate each performance once and replay partner-packet delays of 120,
500, 1200 and 20000 ms. Use 32 new seeds at each ensemble size and retain both cue conditions for every delay. A
packet contains the partner onset and the optional cue for its score position. Masking removes only the cue. The
fixed and symmetric forecasts are checked for exact equality within every cue pair. The 20000 ms arm exceeds the
entire forecast horizon and controls for a cue flag leaking into the timing filter without any received event. We count
delivered packets and changed forecast frames and summarize visible-minus-masked losses across seeds. For 1200
minus 120 ms, we compute the paired change in that cue effect and its standard error across complete performances.
Proposition 3 (Fallback with only the observer projection). If the normalized timing weights put all mass
on the observer because no partner projection is available, the reference equals the observer projection.
Every
missing-partner forecast equals that projection at any phase-correction gain.
By Proposition 3, changing role weights can affect the timing branch only after at least one partner projection is
available. The fallback assigns the reference to a missing target, so phase correction multiplies a zero difference.
In the no-delivery arm, no role cues can alter the categorical update either. The Lean module verifies the timing
fallback using a finite point mass. The replay checks both kinds of loss and the observation boundary.
7.11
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
(6)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
8
Results
8.1
Inference and actuation under different packet clocks
The last column compares emission-dated and receipt-dated spread, subtracting receipt from emission. Parentheses
give the paired standard error.
11

## Page 13

Regime
Runs
Fixed
Receipt
Emission
Change (SE)
Delayed duet
64
10.825
5.605
5.407
−0.198 (0.020)
Lossy quartet
128
12.771
9.513
9.497
−0.016 (0.012)
Spread is in milliseconds. In the duet, average recovery latencies were 6.97, 2.83 and 2.66 beats for fixed playback,
receipt dating and emission dating. In the quartet they were 7.63, 4.30 and 4.59 beats. There were no censored
recoveries. The joint state log loss fell from 1.145 to 0.904 nats in duets and from 2.521 to 1.753 nats in quartets
under emission dating. The conditional-mean period forecast nevertheless had higher mean absolute error in both
comparisons. Better probabilistic state reconstruction did not ensure a better point forecast under absolute loss or
shorter recovery under delayed correction.
In the delayed-filter microcase a likelihood ratio of four gives posterior 0.8 at emission from a uniform prior. One
uniform refresh with probability 0.25 lowers the next state probability to 0.725. Treating the signal as current leaves
it at 0.8. In the clean two-player control the initial spread is 20 ms. With gain 0.25 and retention 0.8 the spread
contracts to 12 ms.
8.2
Earlier fixed-playback diagnostics
8.3
Prediction and correction
The matched development pilot used seeds 0 through 9. Each filter made 62 directed forecasts per duet performance
and 372 per quartet performance. The number of forecasts is (𝐵−1)𝑁(𝑁−1). We computed the median absolute
onset error separately for each seed and summarized the resulting performance-level medians.
Ensemble
Fixed leader (ms)
Symmetric (ms)
Switching (ms)
Paired switching minus symmetric (ms)
Duet
4.47
3.97
3.78
−0.36
Quartet
4.04
3.33
3.44
+0.09
The final column takes the median after subtracting the symmetric error from the switching error within each
performance. The ten individual differences ranged from −1.13 to +0.43 ms in duets and from −0.36 to +0.71 ms
in quartets. These observed ranges describe heterogeneity across development seeds. The mean absolute correction
was 3.62 ms for switching and 3.25 ms for symmetric in duets, and 3.01 ms for switching and 2.31 ms for symmetric
in quartets.
8.4
Role cues
With cues visible, switching assigned mean probabilities of 0.772 and 0.702 to the simulated role for duets and
quartets, respectively. With cue symbols masked, the corresponding means were 0.536 and 0.364. These averages
use the same hidden roles and performance events in both conditions. The visible cues improved the role diagnostic
more clearly than the choice between symmetric and switching references changed the median onset error.
Ensemble
Role gains
Lower error with cues
Cue error change (ms)
One-seed omission range (ms)
Duet
10/10
7/10
−0.107
−0.109 to −0.104
Quartet
10/10
1/10
+0.265
+0.261 to +0.269
Cue visibility raises the leader probability in every performance, but its median timing effect has opposite signs at
the two sizes and survives every individual seed omission. The quartet’s median switching-minus-symmetric error
changes from −0.156 ms with cues masked to +0.088 ms with cues. The duet median contrasts are −0.047 and
−0.364 ms, respectively. These are medians of different within-performance contrasts. The difference between two
contrast medians need not equal the median cue effect.
12

## Page 14

8.5
Dependence on the correction gain
The visible condition lowered Brier loss in all twenty performances. The mean paired differences were −0.334 for
duets and −0.383 for quartets. The timing contrast depended on how much of each partner’s projection was replaced
by the common reference.
Correction gain
Duet change (ms)
Quartet change (ms)
0
0
0
0.30
−0.063
+0.022
0.60
−0.107
+0.265
1
+0.466
+0.703
Each entry is the median paired change in timing error with cues visible. Full correction erased the duet advantage
and increased error in both sizes. With zero correction the paired predictions agreed despite a difference in role
tracking.
8.6
Matched recovery
At the treated onset, quartet spread increased by 58.46 ms on average relative to matched no-impulse playback. The
increases at beats 14 and 17 were 23.73 ms and 2.09 ms. The struck voice itself moves exactly 60 ms at beat 12 in
the model, while the spread depends on which voices occupy the earliest and latest positions. The median recovery
latency was four beats for both ensemble sizes, with a range of three to five. Every no-impulse performance qualified
immediately, and the pilot produced no censored performances. The seed 17 replay also recovered after four beats
for both sizes, with the qualifying run confirmed at beat 18.
8.7
Optional sensing control
At the base fees the best fixed schedule scored 0.425908 nats and the conditional rule scored 0.425908 nats. No grid
point gave a measurable reduction from conditioning the last purchase on the first outcome. These scores concern
prediction of the binary state under the specified channels. They cannot be converted to the domain outcome.
Figure 5: Masking cues improved the quartet’s median paired timing contrast with the symmetric filter.
8.8
Accurate role estimates can worsen the timing forecast
13

## Page 15

Voices
Target (ms)
Brier change
Onset change (ms)
95% interval (ms)
2
−6
−0.273
−0.036
[−0.104, +0.041]
2
0
−0.502
−0.116
[−0.203, −0.029]
2
+6
−0.702
−0.293
[−0.403, −0.175]
4
−6
−0.344
−0.078
[−0.125, −0.031]
4
0
−0.515
+0.090
[+0.026, +0.151]
4
+6
−0.657
+1.015
[+0.909, +1.119]
The target is the leader phase. Onset change measures the difference in mean absolute onset error. The final column
gives a paired bootstrap interval. The table uses the paired contrast in Definition 1. The late-minus-early cue effect
was +1.092 ms for quartets (interval +0.981 to +1.199 ms) and −0.258 ms for duets (interval −0.329 to −0.190
ms). In quartets with a late leader, cues increased the mean error by 2.216 ms at forecast origins around handover.
They improved whole-performance role loss in all 32 late-leader quartets and improved mean onset error in zero of
them. The symmetric and fixed forecasts were invariant to cue masking in every replay. This extension’s mean-
error endpoint averages over all forecasts within each performance. The earlier gain sweep uses the per-performance
median on different seeds, which explains why the numerical results at the default early offset need to be interpreted
alongside the chosen score. Matched forecasts and score summaries (evidence/extension.json) report the whole-
performance and handover contrasts.
Figure 6: Visible minus masked cue error. Labels show the phase target of the generated leader relative to followers.
Positive values indicate higher error with cues.
8.9
Cues under longer partner delay
The last two columns give cue effects on Brier loss and mean onset error.
Voices
Delay (ms)
Brier change
Onset change (ms)
2
120
−0.327
−0.043
2
500
−0.321
−0.034
2
1200
−0.313
−0.016
2
20000
0
0
4
120
−0.405
−0.035
4
500
−0.384
−0.113
4
1200
−0.362
−0.162
4
20000
0
0
14

## Page 16

Each entry is the mean of per-performance visible-minus-masked contrasts. Relative to the 120 ms condition, 1200
ms moved the mean cue effect on absolute onset error by +0.027 ms in duets (paired SE 0.020 ms) and −0.127 ms in
quartets (paired SE 0.016 ms). The no-delivery control returned identical predictions and role probabilities in both
cue settings. Delays govern the timing and cue contents together. The contrasts estimate a cue effect at each packet
delay and the change in that effect across delays.
9
Interpretation of the original control
The main comparison gives the two controllers identical exogenous signals, packet clocks and actuator bounds while
allowing their onset vectors to diverge. It measures the causal effect of the controller inside this generator. The duet
shows a sharper spread reduction with emission dating than the quartet. Quartets also have more delay and loss,
so the experiment cannot attribute that difference to instrument count alone. More accurate state probabilities do
not ensure lower absolute error for a conditional-mean period estimate. In the held-out quartet, better probability
scores accompanied slightly smaller average spread and slower mean post-impulse recovery.
For empirical validation, freeze partitions by performance and ensemble before evaluating the filter. Collect score-
aligned onsets and measured delay between emission and receipt. Record leader annotations from multiple raters,
with disagreements retained. First compare causal forecasts on unchanged playback by masking packets from recorded
streams. Testing recovery under correction requires an independently timed intervention, matched actuator limits
and separate logging of when corrections were applied. Report performer- or performance-level paired uncertainty,
including performances that do not recover during the observation window. The current contraction result motivates
a boundary check on such a replay and does not establish closed-loop stability under stale or clipped feedback.
9.1
Scope of the earlier controls
Cue visibility improved role probabilities across the phase-offset comparisons. The timing benefit depended on how
the weighted reference moved relative to the future target. A late leader generated the largest quartet error increase
with cues in the phase experiment. Increasing the delay from 120 to 1200 ms weakened the role-score benefit at both
sizes, while the onset-error benefit diminished in the duet and increased in the quartet. These paired effects concern
the specified phase target, gains and delayed observations. Delay changes when both timing and cue evidence arrive,
so the contrast does not isolate lateness of the cue from staleness of the onset.
The gain manipulation and no-delivery control address distinct routes by which role information can fail to affect
forecasts. Zero correction gain preserves an observed partner’s own projection. A missing partner instead receives
the common reference at any gain. With no partner projections, that reference reduces to the observer’s forecast, so
both cue arms coincide. This is a property of the forecast calculation under missing observations.
The exogenous simulator measures recovery of playback after a timing impulse. Its decay follows the phase-retention
parameter, with ensemble spread depending on whether the perturbed player lies at an extreme. Predictions never
feed into this trajectory. The leader handover and tempo change coincide, so forecasting error near the transition
cannot identify their individual contributions. The categorical state specifies a phase target and cue rate. Human
leadership can involve shaping phrasing, entrances and adaptation in ways these variables omit. Testing forecasts
on aligned recordings such as QUARTET would require a definition of role labels and a declared observation-delay
protocol [Music Technology Group, Universitat Pompeu Fabra, n.d.]. A closed-loop intervention would answer a
separate recovery question.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Cue delay, cue loss and tempo shock in ensemble forecasting
String quartet onset studies motivate models with feedback correction [Wing et al., 2014], and delayed coupling
provides a way to describe the timing of interpersonal coordination [Demos et al., 2019]. Here we ask whether the
age of the underlying cue improves forecasts of an externally evolving beat period when reports arrive late, are absent,
15

## Page 17

or straddle a sudden tempo change. The model isolates forecast error before attributing any effect to the musicians’
corrections.
A target beat period drifts gradually and may undergo a step change of random sign. Three sources issue noisy
period reports per beat, and reports are independently subject to delivery delay and loss. Each report includes its
emission beat. Both policies receive it at its delivery beat and use only reports delivered before issuing each forecast.
The distinction is whether the elapsed beat count starts at delivery or emission. For delivered period estimates 𝑟𝑗,
timestamp 𝑠𝑗, retention factor 𝜆, and weight 𝜂on the preceding forecast, the update iŝ
𝑃𝑡+1 =
𝜂̂𝑃𝑡+ ∑𝑗∶𝑑𝑗≤𝑡𝜆𝑡−𝑠𝑗𝑟𝑗
𝜂+ ∑𝑗∶𝑑𝑗≤𝑡𝜆𝑡−𝑠𝑗
.
(7)
Delay, loss and shock are crossed within each matched seed. Each cell shares the period drift and report noise
realizations, and missing reports contribute no term. The endpoint is absolute error for the next period, with early
recovery averaged across six forecast targets starting at the shock or sham beat. The two weights coincide with
immediate delivery. We expect the largest emission-aware advantage when delayed pre-shock reports compete with
fresher post-shock reports. If loss eliminates fresh reports, the previous forecast may dominate and prolong the error.
Periods are synthetic, the sources share one target pulse, and forecasts never alter note onset. Validation would
use the QUARTET performance dataset to estimate report noise and candidate smooth periods from annotated
performances [Music Technology Group, Universitat Pompeu Fabra, n.d.]. A controlled replay would independently
impose auditory cue withholding, delivery delay and instructed accelerations or decelerations. Forecasts would be
locked before the next target beat across held-out performances, and onset synchronization would be measured as a
separate outcome if human performers acted on the feedback.
10.1.1
Paired estimates
The comparator is delivery recency. The proposed rule is emission recency. The score measures milliseconds of next
beat period error, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The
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
6.366
6.279
-0.08635
0.03062
0
Mechanism
128
7.571
7.284
-0.2877
0.03298
0
Stress
128
9.945
9.2
-0.7448
0.05132
0
Under stress the mean favors the proposed rule. The proposed rule improves the score in 117 stress worlds and
worsens it in 11. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Mean
absolute next-period error for six forecasts targeting the post-checkpoint beats. Its stress means are 26.51 for the
comparator and 23.95 for the proposal.
A shared external pulse and period cues model forecasting rather than closed-loop synchronization.
10.2
Harmonic inference after an unannounced modulation
An ensemble member who joins an ongoing phrase may have to infer its tonal center from chords that fit several
keys. Evidence accumulated before a modulation can then favor the old key even as the new one gains support.
We compare cumulative evidence with a leaky accumulator to ask when a shorter memory improves tonal-center
identification. This cognitive task uses pitch content and locally inferred harmony, independent of the timing forecast
in the preceding study.
The latent tonal center begins in one of twelve major keys. At an unannounced point it moves by a fourth, fifth or
whole tone in either direction, according to the specified interval mixture. The model samples a diatonic triad at
each chord event, giving the tonic its own probability. The resulting pitches can be dropped or shifted by a semitone.
Both policies observe only the current and earlier pitch-class sets. They score an observed set 𝑋𝑡by rewarding
pitches in each candidate major scale, penalizing pitches outside it and adding support for an exact tonic triad. With
compatibility score 𝑐, the update is
16

## Page 18

𝐸𝑡(𝑘) = 𝜆𝐸𝑡−1(𝑘) + 𝑐(𝑋𝑡, 𝑘).
(8)
The long-memory comparator uses 𝜆= 1. The adaptive policy uses 𝜆< 1. Each selects the highest-scoring key,
retaining the previous key at a tie if it is among the candidates. We pair the policies on identical pitch observations
and evaluate classification error over the full trial and over the first eight chords after modulation. Discounting should
help when direct tonic evidence for the new key arrives after a lengthy opening in the old key. Severe corruption can
make short-term evidence unstable and lead to premature reassignment.
This stimulus model excludes minor keys, voice leading, bass roles and expressive timing. For empirical validation,
independent analysts would annotate key transitions and ambiguous spans in held-out ensemble passages. Performers
would mark their perceived key at prespecified chord boundaries during a separate listening experiment with graded
note masking. Comparison with those judgments would test whether an empirically estimated retention factor tracks
adaptation latency and whether chord-order cues add predictive value beyond pitch-class compatibility.
10.2.1
Paired estimates
The comparator is cumulative key. The proposed rule is adaptive key. The score measures fraction of chord events
assigned the wrong tonal center, with lower scores preferred. The difference subtracts the comparator from the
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
0.5269
0.2405
-0.2865
0.01795
0
Mechanism
128
0.5095
0.3053
-0.2042
0.01483
4
Stress
128
0.5673
0.459
-0.1083
0.019
4
Under stress the mean favors the proposed rule. The proposed rule improves the score in 88 stress worlds and worsens
it in 36. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Key misclassification
fraction during the first eight chords after the modulation. Its stress means are 0.8379 for the comparator and 0.5254
for the proposal.
Major triads and unordered pitch classes simplify harmonic function and tonal ambiguity.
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
(9)
Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the
mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights
and cannot capture outcomes absent from the simulations.
Study
Mechanism
Stress
Shift
SD
Timing
0.7992
0.9073
0.4571
0.03066
Harmony
0.8532
0.6833
−0.09592
0.01857
The advantage of timing correction grows under stress, while the gain in tonal inference contracts. This is consistent
with a difference between a delayed cue whose arrival is recorded and a chord compatible with several keys. A test on
performances would need synchronized arrival times and annotations of ambiguous harmony, with complete works
held out.
18

## Page 20

JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
Dating cues by emission helped under delay. Shorter tonal memory helped less when modulation was harder to
distinguish from pitch noise.
In the following table, study I measures milliseconds of period error and study II
measures tonal classification error. A positive gain favors the proposed policy. Each row has 512 paired comparisons.
SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
0.2778
0.01616
398
0
114
I ⋅stress
0.6524
0.02364
460
0
52
II ⋅mechanism
0.2255
0.007315
445
14
53
II ⋅stress
0.09489
0.009469
350
13
149
11.1
Study I. Tempo forecasting under delayed and missing cues
Wing and colleagues estimated how players corrected timing differences during repeated string quartet performances
[Wing et al., 2014]. In the present comparison, an external pulse evolves independently of the predictions. Any
change in next-period error therefore measures the handling of cue age before mutual timing correction enters the
problem.
The independent cue generator schedules reports as events on a delivery calendar. Matched versions of an event share
the emission time, noise and potential delay even if its message is suppressed in the loss condition. The final interval
has no subsequent forecast to inform. The scoring pass indexes forecasts by their target beat, so the first forecast
in the recovery window is made before the altered period becomes available. Signed error is recorded separately to
expose persistent acceleration or deceleration bias.
A development check crosses latency, missing reports and tempo change.
When delivery is instantaneous, the
two clocks coincide and the entire sequence of predictions must agree. For the delayed condition, an independent
calculation decays the accumulated weight and weighted sum once per beat, then credits each arriving cue according
to its age at delivery. This tests the contribution of late messages without revisiting the past stream.
To validate the timing mechanism, an ensemble could follow a common pulse while an experimental monitor varies
cue latency and omission independently. Reserve complete performances for prediction and compare forecast error
against a synchronized reference clock. A separate unpaced condition would test whether mutual correction changes
the ranking.
Stress changed the mean gain by 0.3746 (paired SE 0.02793). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was mean absolute next-period error for six forecasts targeting
the post-checkpoint beats.
Its proposed-minus-comparator contrast was -1.396 under the mechanism and -2.216
under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.8968 to 0.8951.
11.2
Study II. Harmonic inference after modulation
Krumhansl and Kessler used probe-tone ratings after successive chords to follow changes in perceived key across
modulating sequences [Krumhansl and Kessler, 1982]. A profile of ratings can support several tonal interpretations
simultaneously. Scoring a single estimated tonic against the generating key discards this ambiguity, so recovery here
measures classification of a simulated sequence.
The independent harmonic generator builds triads by taking alternate degrees of the major scale. Roots are limited
to the first six degrees, so the diminished leading-tone triad is absent. A separate noise process can shift a heard pitch
by a semitone. Sorting distinct pitch classes removes octave, voicing and doubling information. For each estimate
19

## Page 21

the evaluator records both an incorrect-key indicator and the shortest distance between estimated and generating
tonics around the chromatic circle.
Development cases isolate whole-tone moves from fourths and fifths and vary corruption within each group.
A
second calculation counts observed pitches outside each candidate scale and applies the tonic bonus. Transposing
the observation must rotate all twelve compatibility scores by the same interval. A unique maximum then rotates
with the data. Ties can retain an earlier estimate or favor a lower numerical label, so the final decisions need not
respect this symmetry.
A prospective listening test would compare listener judgments with annotations by independent musicians on held-
out compositions. Report ambiguous passages and disagreement explicitly. The first eight post-change chords define
the recovery window even when the listener continues to hear a plausible alternative tonal center.
Stress changed the mean gain by -0.1306 (paired SE 0.008917). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was key misclassification fraction during the first eight chords
after the modulation. Its proposed-minus-comparator contrast was -0.4858 under the mechanism and -0.2815 under
stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.6826 to 0.6815.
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
(10)
The effect in eq. 10 measures how the policy comparison changes. A positive value can arise even when both policies
deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column
counts ties on which the full reference outputs differ, including differences in reported probabilities.
12.1
Tempo forecasting under delayed and missing cues
Can recovering dropped cues compensate for delayed evidence under a tempo shock?
The diagnostic changes
cue_loss from 0.6 to 0.42. We measure gain in milliseconds of next beat period error.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.3104 (0.01568)
412
0
100
0
Stress
0.7376 (0.02539)
470
0
42
0
Restored
0.7867 (0.02479)
477
0
35
0
Stress minus mechanism was 0.4272 (0.02877). Restoration minus stress was 0.04909 (0.01107). The recovery endpoint
was mean absolute next-period error for six forecasts targeting the post-checkpoint beats.
Its stress difference,
proposed minus baseline, was −2.292 (0.06326).
Reducing cue loss barely moved the advantage of weighting by emission time. Reports still arrived late. This leaves
the timing of surviving reports as a separate explanation for the forecasting difference.
20

## Page 22

Decision boundary. For two ordered period forecasts, the longer forecast reduces absolute error exactly when the
realized next period exceeds their midpoint. Opposite signed errors can cancel in the bias while absolute loss remains
positive.
12.2
Harmonic inference after modulation
Does cleaner pitch evidence change the benefit of discounting older notes? The diagnostic changes note_error from
0.23 to 0.13. We measure gain in fraction of chord events assigned the wrong tonal center.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
0.2394 (0.007327)
459
11
42
11
Stress
0.1003 (0.008685)
351
19
142
19
Restored
0.1932 (0.007936)
426
21
65
21
Stress minus mechanism was −0.1391 (0.008748). Restoration minus stress was 0.09294 (0.007281). The recovery
endpoint was key misclassification fraction during the first eight chords after the modulation. Its stress difference,
proposed minus baseline, was −0.3296 (0.0161).
Reducing note corruption nearly doubled the gain from adaptive key inference in this setting. Accurate recent notes
make it easier to distinguish a modulation from an isolated outlier.
Decision boundary. For tonics encoded from zero through eleven, circular distance vanishes exactly on a correct
label. One-semitone and six-semitone errors incur the same classification loss despite their different pitch distances.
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
(11)
The interaction in eq. 11 has the units of gain. We average it over 512 labels and calculate the standard error from
the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential
simulation the same random stream can yield a different event sequence after the first parameter change.
13.2
Period error avoided
Does restoring cues matter when delayed cues arrive after only two beats?
The proposal emission_recency competes with delivery_recency. Gain is measured in milliseconds of next beat
period error. The two gain columns vary late_delay.
21

## Page 23

Cue loss
Original 7, gain (SE)
Alternate 2, gain (SE)
0.6
0.7376 (0.025395)
0.11379 (0.0087142)
0.555
0.74709 (0.025329)
0.1114 (0.0084282)
0.51
0.76208 (0.025273)
0.1127 (0.0082873)
0.465
0.77532 (0.024915)
0.11303 (0.0082572)
0.42
0.78669 (0.024795)
0.1139 (0.0081208)
The original endpoint change was 0.04909 (0.011071). The alternative change was 0.00011545 (0.0044735). Their
paired interaction was -0.048975 (0.011873) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The winning
policy switched strictly for 29. A policy output can include a probability even when the terminal action stays the
same.
Shortening the delay bound from seven beats to two nearly removes the benefit of restoring lost cues. The remaining
gain from weighting by emission time is positive at every tested setting. A listening experiment would need distinct
emission and arrival timestamps to identify this interaction.
13.3
Tonal error avoided
Do cleaner notes still help when older harmony has more weight?
The proposal adaptive_key competes with cumulative_key. Gain is measured in fraction of chord events assigned
the wrong tonal center. The two gain columns vary retention.
Note error
Original 0.76, gain (SE)
Alternate 0.93, gain (SE)
0.23
0.10026 (0.0086846)
0.12619 (0.0058854)
0.205
0.12381 (0.0085868)
0.14019 (0.0058163)
0.18
0.14567 (0.0085305)
0.15278 (0.0059574)
0.155
0.16802 (0.0085656)
0.15853 (0.0061393)
0.13
0.1932 (0.0079362)
0.16428 (0.0057149)
The original endpoint change was 0.092936 (0.0072807). The alternative change was 0.038086 (0.0060076). Their
paired interaction was -0.05485 (0.0059153) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 512
labels, the pair of policy outputs for 509 and the pair of scores for 502. The gain changed for 492 labels. The winning
policy switched strictly for 95. A policy output can include a probability even when the terminal action stays the
same.
Reducing pitch error favors the adaptive rule throughout the sampled grid. Stronger retention narrows its improve-
ment from cleaner observations. The two retention settings change order as noise falls. Estimate persistence using
transitions as well as stationary passages.
The two cover panels show these gains in their respective units. Bars represent one paired standard error within a
cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.
13.4
What is recovery worth?
Let 𝑔denote mean gain and 𝑟the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight
𝑡converts recovery units into score units. For this hypothetical tradeoff,
𝑈(𝑡) = 𝑔−𝑡𝑟,
(∀𝑡≥0, 𝑈(𝑡) > 0) ⟺(𝑔> 0 ∧𝑟≤0).
(12)
The equivalence in eq. 12 follows by testing zero and allowing arbitrarily large weights.
Recovery may already
contribute to the primary score. The weight measures an additional preference and needs a separate justification
before practical use.
22

## Page 24

13.5
How concentrated is a strict lead?
Orient individual contributions 𝑥𝑖toward the leading arm. For any threshold 𝑧≥0, removing a set 𝐷of at most 𝑘
labels discards a total bounded by
∑
𝑖∈𝐷
𝑥𝑖≤𝑘𝑧+ ∑
𝑖
max(0, 𝑥𝑖−𝑧).
(13)
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 13 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
283
402
Stress
394
162
Restored
415
332
In the mechanism setting, erasing the period forecast advantage requires 283 targeted omissions, compared with 402
for the tonal center advantage. Under stress these counts become 394 and 162. The stronger dependence of the latter
result on particular sequences would be lost in a comparison of mean gains alone.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Does the listener recover a clock or follow a leader?
Wing and colleagues estimated how players corrected timing relative to one another and found different correction
patterns in two quartets [Wing et al., 2014]. That distinction matters for interpreting delayed cues. A player who
follows one reliable partner can appear to discount old messages if that partner also tends to arrive first. The period
error alone cannot distinguish those strategies.
A prospective listening study could replay the same performances with cue delays assigned separately from instrument
identity. Preserve original onset times, record the delivered audio times, and compare a partner-specific correction
model with the age-sensitive predictor. Hold out entire ensembles and evaluate forecasts before each next onset. A
gain confined to one leader assignment would weaken the explanation based on cue age. Period prediction and the
spread of performed onsets should be reported separately because correcting phase can narrow that spread even
when a period estimate is inaccurate.
For tonal inference, annotate modulation boundaries independently of the model and retain disagreements between
annotators. Pair each transition with a passage containing a brief chromatic departure that returns to the original
key. Measure detection delay on sustained changes and false changes on returning passages. An apparent reduction
in delay bought entirely by extra false changes would support a lower switching threshold as a competing explanation.
Compare models at matched false-change rates on scores withheld by composition.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for delivery_control from the mean for emission_control
within matched worlds. The endpoints measure milliseconds of mean within-beat spread. The ordered ledgers retain
ties and the scores of the alternative policies. Apparent differences across the opening figures and this comparison
may reflect different environments or different outcome definitions.
23

## Page 25

Figure 8: Mean milliseconds of mean within-beat spread across the held-out worlds. Lower values are preferred. The
first two rows form the paired comparison.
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
The additional Lean checks address instant weight and transposed interval. The ontology bridge resolves the hidden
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
25

## Page 27

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Alexander P. Demos, Hamed Layeghi, Marcelo M. Wanderley, and Caroline Palmer. Staying together: A bidirectional
delay–coupled approach to joint action. Cognitive Science, 43(8):e12766, 2019. doi: 10.1111/cogs.12766.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Carol L. Krumhansl and Edward J. Kessler. Tracing the dynamic changes in perceived tonal organization in a spatial
representation of musical keys. Psychological Review, 89(4):334–368, 1982. doi: 10.1037/0033-295X.89.4.334.
Tomas E. Matthews, Peter Vuust, and Jonathan Cannon. An active inference model of meter perception and the urge
to move to music. Annals of the New York Academy of Sciences, 1556(1):e70129, 2026. doi: 10.1111/nyas.70129.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Music Technology Group, Universitat Pompeu Fabra. QUARTET: Multimodal string quartet performance dataset,
n.d. URL https://www.upf.edu/web/mtg/quartet-dataset.
Renee Timmers, Satoshi Endo, Adrian Bradbury, and Alan M. Wing.
Synchronization and leadership in string
quartet performance: A case study of auditory and visual cues. Frontiers in Psychology, 5:645, 2014. doi: 10.338
9/fpsyg.2014.00645.
Alan M. Wing, Satoshi Endo, Adrian Bradbury, and Dirk Vorberg. Optimal feedback correction in string quartet
synchronization. Journal of the Royal Society Interface, 11(93):20131125, 2014. doi: 10.1098/rsif.2013.1125.
26


---
*Extraction method: pymupdf*
