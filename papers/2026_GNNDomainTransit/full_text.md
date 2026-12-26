# Full Text: Transfer protection and headway regulation in stochastic transit networks

> Extracted from `gnn-domain-transit.pdf`

---

## Page 1

Transfer protection and headway regulation
in stochastic transit networks
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25247929

## Page 2

1
Passenger delay
Figure 1: This mean counts queueing until boarding or closing and hold time borne by riders already aboard.

## Page 3

2
Missed planned connections
Figure 2: This is the average number of riders per world who missed a scheduled connection they could have made
under the published timetable.
2

## Page 4

3
95th-percentile passenger delay
Figure 3: Each value averages the within-world 95th percentile and includes censored waits through closing.
3

## Page 5

4
Unresolved journeys at closing
Figure 4: This mean counts riders left at the interchange when all service has ended.
4

## Page 6

Contents
1
Passenger delay
1
2
Missed planned connections
2
3
95th-percentile passenger delay
3
4
Unresolved journeys at closing
4
5
Abstract
7
6
Introduction
7
6.1
Transfer forecasts and feedback from passenger loads . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Two questions for independent validation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7
Methods
8
7.1
Forecasting the cost of missing the bus . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.2
Details of the earlier synthetic controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.3
Matched interchange . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.4
Hold rules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.5
Passenger ledger
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
7.6
Service-end sensitivity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.7
A controlled error in the message stream . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.8
What is a second measurement worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.9
Extending the ledger with recovery departures
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
7.10 Exact one-connection hold stress test . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
7.11 Independent simulation protocol
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
8
Results
12
8.1
Successor-aware dispatch on matched worlds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.2
Earlier matched experiments
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.3
Penalty for an unresolved journey . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
8.4
Separate replay at seed 17 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.5
Stress test of forecast timing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.6
Optional sensing control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
8.7
Passenger costs with continued boarding after the cutoff . . . . . . . . . . . . . . . . . . . . . . . . . .
14
8.8
Perfect forecasts and realized successor times
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
9
Interpretation of the original control
15
9.1
Scope of the earlier controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
10 Two linked experiments
16
10.1 Transfer holding with uncertain successor service . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
10.1.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.2 Headway regulation under dwell feedback
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10.2.1 Paired estimates
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
10.3 Interpreting the contrasts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
10.4 How the advantage changes under stress . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
11 Independent validation
20
11.1 Study I. Transfer holding with successor uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
11.2 Study II. Headway holding against demand-induced bunching . . . . . . . . . . . . . . . . . . . . . . .
20
12 Prospective replication and sensitivity
21
12.1 Transfer holding with successor uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
12.2 Headway holding against demand-induced bunching
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
12.3 Limits of the comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
5

## Page 7

13 Exploratory sensitivity of the comparisons
22
13.1 Changing two assumptions together
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.2 Transfer time saved . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
13.3 Corridor time saved
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
13.4 What is recovery worth? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
13.5 How concentrated is a strict lead?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
13.6 Who pays for a protected connection?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14 Reproduction and interpretation
24
14.1 Held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
14.2 Evidence and proof scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.3 Replaying the paired studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.4 Posterior replay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
14.5 Reproducing the independent comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
14.6 Public protocol and evidence
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
14.7 Sensitivity analysis and source access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
14.8 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
6

## Page 8

5
Abstract
A bus that waits can save a connection and delay every passenger already aboard. We measured these effects in
a capacity-constrained interchange and in a separate corridor with load-dependent dwell times. Each preregistered
comparison used 512 fresh synthetic pairs. Under stress, transfer protection saved an estimated 4.336 passenger-
seconds per interchange (paired standard error 1.164). The policies tied on 493 pairs. On the corridor, the estimated
gain from headway control was −1618 passenger-seconds per episode (225.1), indicating longer passenger journeys
even as departures moved closer to regular spacing. Restoring demand alone left that penalty in place. These results
motivate separate checks on space aboard the next vehicle, passengers already riding and the distribution of saved
connections across service days.
6
Introduction
A decision to hold a receiving bus depends on the wait avoided at the next departure. A nominal headway is one
proxy for that wait, but a published successor schedule and the observed departure clock can imply a different value.
We compare a forecast-based rule with the existing transfer-aware rule on shared synthetic demand and travel draws.
An ablation changes only the successor forecast within the new rule so the comparison can distinguish the timetable
input from corrected accounting and the readiness and count model.
A waiting bus preserves a connection only if the arriving group can reach the door before departure and there are
seats left. Through riders incur the full hold and riders waiting at the door can also leave later. The largest savings
arise when a short hold replaces almost a full service interval or an unresolved journey for the transferring group.
Vehicle headway metrics alone cannot expose those benefits or say who bears the delay.
Prior work on real-time coordination models how the ratio of transferring to onboard passengers and the uncertainty
of arrival estimates affect the value of a hold [Daganzo and Anderson, 2016]. Comparative work on high-frequency
holding examines timetable, headway and prediction-based control, including sensitivity to the quality of real-time
predictions [Berrebi et al., 2018]. Here we use a small interchange to examine how paired policy comparisons change
when stranded riders and incumbent loads appear in the same ledger. The two-route design provides a tractable
connection with integer-second timing and capacity competition. It also supports an independently scored replay in
which the decision inputs can be audited against the events the dispatcher had received.
We ask whether a short hold guided by a delayed transfer estimate reduces total passenger delay under matched
arrivals and demand. Three quantities constrain the interpretation of any reduction. Some riders may wait longer, a
capacity limit can prevent some transfers, and an end-of-service cutoff can hide future time from the delay measure.
The pilot reports who waits longer, who misses a planned connection, and who remains unresolved at closing. An
unresolved journey can already contribute substantially to accrued delay. We ask how large an additional penalty
must be before headway dispatch is preferred to transfer-aware dispatch in the same worlds.
An end-of-service penalty changes the value attached to a completed replay. Forecast error has a different role. It
can change a decision before the doors close and therefore alter the next queue. We distinguish the two mechanisms
by rerunning the interchange with a common timing error in every feeder message, holding all physical inputs fixed.
Gavriilidou and Cats explicitly model transfer waiting, holding for through passengers and capacity-based denied
boarding while coordinating transfers and service regularity [Gavriilidou and Cats, 2019]. We examine what a parallel
incidence account can reveal when subsequent service falls outside the scoring window. A matched recovery schedule
assigns actual wait to the remaining synthetic riders and makes its capacity and timing explicit.
A message can also predict transfer readiness correctly while the holding heuristic misstates the cost it is trying
to avoid. We hold readiness and count fixed at their realized values, then change the successor departure. This
separates the nominal headway used in the decision from the realized waiting time of riders who would otherwise
miss the connection.
6.1
Transfer forecasts and feedback from passenger loads
Transit coordination research relates the value of a hold to the arriving transfer group, the onboard load, and
uncertainty about vehicle arrivals [Daganzo and Anderson, 2016]. Prediction-based and headway-based holding have
also been compared in frequent service [Berrebi et al., 2018]. The transfer experiment varies whether a dispatch rule
updates its successor-gap estimate from a noisy message. A shared simulation accounts for capacity and stranded
riders across cycles. Mean passenger cost favors the forecast arm in each recorded setting, with a smaller advantage
7

## Page 9

under stress than in the mechanism comparison. Queue spillovers and noisy successor information both change in
these regimes, so the comparison does not isolate their separate contributions.
The route-regularity experiment instead introduces dwell feedback from boarding loads and tests a headway-based
intervention after a running-time shock. The observed mean cost favors timetable holding across these replays. A
plausible alternative explanation is that the headway controller pays immediate waiting costs without correcting
gaps rapidly enough at the tested gain, even when regularity is valuable. Field work that separates transfer waiting,
through-rider holds, and denied boardings supplies an incidence framework [Gavriilidou and Cats, 2019]. A discrimi-
nating evaluation would replay time-stamped arrivals and boardings, perturb successor-message accuracy separately
from capacity, and randomize feasible holding gains. Comparing cost by backlog and by remaining service horizon
would distinguish a forecast benefit from a change in who waits and which costs the ledger counts.
6.2
Two questions for independent validation
When does a noisy successor forecast improve holds across a recurring capacity-constrained queue? Does headway
regulation offset the arrival-load dwell feedback after a running-time shock? Each question has its own observation
process, score, recovery endpoint and independent generator.
The original control provides a separate point of
reference.
7
Methods
7.1
Forecasting the cost of missing the bus
The new replay retains the two-route event engine. Regular development worlds use a 600-second published cadence
and arrival jitter bounded by 55 seconds. Held-out worlds shorten the published cadence to 525 seconds and increase
the jitter bound to 80 seconds. Candidate parameters remain fixed across seeds. Exogenous passengers and messages
are drawn once per world and all arms use the same draws. The nominal policy retains its 600-second heuristic, even
under the shorter public timetable. The headway and nominal-transfer policies are references. A fourth arm uses
the candidate’s readiness, count and accounting model while substituting the nominal successor interval.
The candidate intersects three integer supports for readiness.
The feeder schedule and jitter bound supply one
support, the reported ETA and its error bound supply another, and continued eligibility of the feeder message
implies that the feeder has not arrived. The posterior is uniform on their intersection. A binomial mixture over
inbound loads supplies the count prior. The report likelihood enumerates five count errors with clipping at zero
and capacity. The candidate averages the lesser of inferred transfers and free seats, so it does not treat a large
message count as a promise of boarding. The next departure forecast averages the successor’s timetable action over
its arrival-jitter law. The true future arrival remains unavailable to the policy.
For each candidate hold ℎabove timetable hold ℎ0, let 𝐺ℎbe the number of additional transfers brought forward, 𝑇
the prospective successor time, and 𝐶ℎthe load already able to leave at ℎ0. The implemented forecast evaluateŝ
Δ(ℎ) = 𝔼[𝐺ℎ] (𝔼[𝑇] −ℎ) −𝔼[𝐶ℎ](ℎ−ℎ0).
(1)
Incumbents include any modeled transfers ready for the timetable departure as well as boarded and waiting riders
with seats. The candidate retains its timetable hold if the report is missing, stale, inconsistent with the public
readiness window, or provides no positive gain. This one-connection approximation excludes future local arrivals
and uses the successor’s timetable action, leaving full rider accounting to the replay. At the last bus, the horizon
substitutes for the successor time. To test that accounting choice, a separate recovery score gives each route five
seats starting 300 seconds after the cutoff, then every 600 seconds. It adds wait for riders already in the queue.
Proposition 1 (The value of a hold increases with the successor time). At fixed caught and incumbent
counts, advancing the successor by 𝑠seconds reduces the value of a hold by 𝐺𝑠, where 𝐺riders board earlier because
of that hold. Averaging the gain over two possible caught counts with fixed successor time is equivalent to using
their weighted mean. The Lean results establish these conditional algebraic properties. The event replay separately
evaluates the effects of queue changes.
8

## Page 10

7.2
Details of the earlier synthetic controls
7.3
Matched interchange
The interchange operates on integer seconds up to 𝐻= 3600. Each of two routes supplies three 20-seat buses with
scheduled arrivals 600 seconds apart, beginning at seconds 1500 and 1540.
Independent pseudorandom streams
generate inbound occupancy, rider dispositions and local entry times on one side and travel and estimate noise on
the other. Each policy in a world receives the same passenger and travel realization. Inbound jitter lies within 55
seconds and onward ride jitter within 30 seconds of the corresponding published fixture parameter. Transferring
riders walk for 12 seconds after alighting. Feeder messages are generated 100 seconds before the scheduled feeder
arrival, released 45 seconds later and used while their generation age is at most 170 seconds. The reported ready
time is the true ready time plus discrete uniform error of up to 18 seconds, and forecast counts are perturbed by up
to two before clipping to bus capacity.
At a common second the replay processes all vehicle arrivals, all alighting, riders joining the boardable queue, decisions,
boarding, then departures. Boarding assigns available seats first by ready time and then by rider identifier. A rider
ready at departure can board and one ready a second later cannot. Vehicles in a phase are ordered by identifier.
The decision view contains the actual arrival time of the receiving bus, its schedule, through load, the released queue
count, previous departure time, successor flag and at most one available estimate. Individual destinations and future
realized arrivals stay in the evaluation trace.
7.4
Hold rules
Let 𝑡be the receiving arrival time and 𝑠its scheduled arrival. Let 𝑄(𝑥) select the smallest available hold at least 𝑥
from {0, 30, 60}, with saturation at 60. Timetable dispatch chooses ℎ0 = 𝑄(𝑠−𝑡). Headway dispatch uses the last
departure plus 600 seconds as its target, with the timetable rule for the first departure. The transfer-aware rule uses
ℎ0 as its initial action. From the ETA 𝑒of an eligible feeder, the rule forms a discrete uniform approximation on
all 37 integer seconds around the estimate, including both endpoints, to the probability that the transfer is ready by
time 𝑡+ ℎ,
𝑝(ℎ) = clip[0,1] (𝑡+ ℎ−𝑒+ 19
37
) .
(2)
Given through load 𝐿,
queue 𝑞
and estimated transfer count 𝑚,
the rule predicts transferable seats
𝑔= min(𝑚, max(0, 20 −𝐿−𝑞)) and an incumbent load of ℓ= 𝐿+ min(𝑞, 20 −𝐿).
With a later bus avail-
able it uses 𝐵= 600 seconds for the prospective delay avoided by catching the present bus. At the final bus it uses
𝐵= 𝐻−𝑡. The rule chooses the smallest hold maximizing the strictly positive approximate gain relative to ℎ0,
𝐺(ℎ) = [𝑝(ℎ) −𝑝(ℎ0)]𝑔𝐵−ℓ(ℎ−ℎ0),
ℎ≥ℎ0.
(3)
The timetable action remains in force if there is no positive gain or the message is unavailable or stale. This forecasts
only the additional gain over timetable dispatch and leaves later queues to the evaluator.
7.5
Passenger ledger
The delay reference is immediate departure when a rider becomes ready at the interchange, with realized onward ride
time held fixed for completed rides. For rider 𝑖, 𝑟𝑖is arrival for a through rider or alighter and platform readiness for a
local or transferring rider. Write 𝑑𝑖for the assigned departure, 𝑟𝑖for an alight-only trip, or 𝐻for a stranded journey.
Delay 𝑤𝑖= 𝑑𝑖−𝑟𝑖includes the through hold and accrued queueing. Walking before platform readiness and onward
movement affect chronology and completion and contribute zero to this delay reference. We report 𝐷= ∑𝑖𝑤𝑖in
passenger-seconds, 𝐷/60 in passenger-minutes, and a separate penalty score 𝐷+ 600𝑈for 𝑈unresolved journeys.
The delay is right-censored for riders still waiting at 𝐻.
The planned connection is the earliest published slot on the counterpart route at or after the feeder’s published
arrival plus walking.
Each published arrival also serves as the departure target.
A rider with such a reference
misses it if allocated to a later bus on that route or left unresolved. A rider without a scheduled counterpart has
no planned-connection opportunity and remains in delay and unresolved counts. The within-world 95th percentile
uses the nearest rank across all riders, including zero-delay alighters, through riders and censored riders. Policy
comparisons use descriptive means across the ten matched seed worlds and paired differences in the world totals.
9

## Page 11

7.6
Service-end sensitivity
For each matched world let Δ𝐷and Δ𝑈be transfer-aware minus headway differences in accrued passenger-seconds
and unresolved riders. We sweep the scorer’s extra cost 𝜆in seconds per unresolved rider and evaluate Δ𝐷+ 𝜆Δ𝑈
on the published ledgers. This uses the same decision traces at every penalty. When the two sum differences have
opposite signs, their ratio −∑Δ𝐷/ ∑Δ𝑈gives the nonnegative penalty at which the mean scores tie. We report
the mean score difference, counts of world-level wins and ties, and the break-even after omitting each world in turn.
7.7
A controlled error in the message stream
The passive GNN control updates the probability of a binary connection risk after two reports and one latent
transition. It has no seats or dispatch action. In the interchange the required quantity is the probability of readiness
by a candidate departure time. We test the assumption that the dispatcher can center its uncertainty interval on the
reported time. For each world we retain every sampled passenger and vehicle event, shift the ready-time estimate
of every message by a common offset 𝛿, and leave release times, reported counts and the controller’s assumed noise
unchanged. The probability supplied to the gain calculation becomes
𝑝𝛿(ℎ) = 1
37
18
∑
𝑗=−18
1{𝑒+ 𝛿+ 𝑗≤𝑡+ ℎ}.
(4)
Offsets extend half a minute in each direction at fifteen-second spacing, including the unshifted case. A further control
removes all messages. The controller must then reproduce timetable dispatch. We rerun the complete boarding
process, compare hold durations by vehicle within each world and independently reconstruct each passenger ledger.
All treatments use the same ten development worlds.
7.8
What is a second measurement worth?
A late estimate updates the probability of a connection at risk. The dispatcher also needs the seat count and transfer
load. A read has no direct interpretation in passenger-seconds.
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
7.9
Extending the ledger with recovery departures
Definition 1 (Recovery-adjusted interchange delay).
Accrued interchange delay is all queue waiting and
onboard holding through the original service cutoff. Recovery-adjusted delay adds the waiting after the cutoff until
each terminal passenger boards a designated recovery vehicle. Both measures use passenger-seconds.
For a route with 𝑛passengers in the terminal queue, use fixed empty recovery vehicles of capacity 𝑏, the first departing
𝑠seconds after cutoff and subsequent vehicles at headway ℎ. The FIFO rider of rank 𝑗(beginning at zero) waits an
additional 𝑠+ ℎ⌊𝑗/𝑏⌋seconds. Let 𝐴𝜋be accrued interchange delay under policy 𝜋and 𝑛𝜋,𝑟the final queue on route
𝑟. Then Definition 1 has the form
𝐷𝜋(𝑏, 𝑠) = 𝐴𝜋+ 𝑠∑
𝑟
𝑛𝜋,𝑟+ ℎ∑
𝑟
𝑛𝜋,𝑟−1
∑
𝑗=0
⌊𝑗/𝑏⌋.
(6)
10

## Page 12

Proposition 2 (When a scalar penalty equals recovery wait). At fixed recovery headway, the difference in
recovery-adjusted delay between two policies is aﬀine in the first recovery departure offset 𝑠. When every terminal
queue fits on the first recovery vehicle, the score equals accrued delay plus 𝑠per terminal passenger. If a route needs
additional departures, a count penalty omits the accumulated wait for later recovery vehicles.
To prove Proposition 2, count the full preceding vehicles for each passenger to obtain the floor term in eq. 6. The
term is independent of 𝑠, and vanishes when all ranks are smaller than 𝑏. For example, a route with seven terminal
passengers, five seats and a 600-second recovery headway adds 7𝑠+ 1200 passenger-seconds. The last two passengers
each wait an additional headway.
We used 64 matched generated worlds to compare transfer-aware and headway control. Both used their original
pre-cutoff dispatch rules and exogenous journeys. On each route the fixed recovery departures clear the existing
FIFO queue, admit no new arrivals, and add waiting only through recovery boarding. The first departure was tested
at 0, 300, 600 and 1,200 seconds after the cutoff, with either five or twenty seats per route and a 600-second recovery
headway. This changes the evaluator ledger after dispatch. Passenger matching uses stable IDs and passenger cohorts
come from the shared world. We bootstrapped paired world totals 2,000 times with a fixed seed. Riders within a
bus or queue remain in the same resample.
7.10
Exact one-connection hold stress test
We run the same event engine in a one-connection microcase with 0 to 20 through riders, a feeder group of 0, 1, 2 or
4 riders, and no local queue. Transfer readiness lies one second before, at, or one second after the 30- and 60-second
departures. The public forecast gives the true ready time and group size. This zero-error limit is an intervention
on the typed simulator configuration. The original fixture still uses its admitted positive-error range. We cross each
grid with a realized successor arriving 550, 600 or 650 seconds after the initial bus. Dispatch uses its fixed 600-second
nominal headway throughout.
In the matched timetable controls we shift only the first bus’s scheduled departure to realize each hold. We compare
the selected hold with immediate departure and the best fixed hold when evaluated using realized passenger waits.
The successor clock is used by the evaluator. It is unavailable to the original policy when choosing the hold.
Proposition 3 (Exact net gain from a focal hold). Let ℎbe the focal hold, 𝑇the realized time from immediate
departure to the successor, 𝐺the number of transfers brought forward to the held bus, and 𝐶the number of incumbent
riders whose departure is delayed. Assume the successor has room for transfers who miss the first bus and no other
departures change. The exact saving is 𝐺(𝑇−ℎ) −𝐶ℎ, and it is strictly positive exactly when 𝐺𝑇> (𝐺+ 𝐶)ℎ. If
the gross heuristic credits 𝐺𝑇to caught riders, it overstates the saving at that same headway by 𝐺ℎ.
The inclusive departure event and capacity rule determine 𝐺. A rider who becomes ready at departure competes for
a seat, and one who is ready a second later cannot board that vehicle. Every fixed-hold ledger is checked against
Proposition 3 before comparing the dispatch policy.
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
(7)
This estimator retains within-label dependence. Differences between settings can combine several changes to the world
law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or
a misspecified simulator is outside this calculation.
11

## Page 13

8
Results
8.1
Successor-aware dispatch on matched worlds
The first pair of columns after the sample size gives accrued delay under the nominal and forecast rules. The difference
is paired, with its standard error in parentheses. The last two columns apply the recovery adjustment to the same
rules.
Service
Worlds
Nominal
Forecast
Gap (SE)
Adj. N
Adj. F
Regular
64
27,838.86
27,771.61
−67.25 (39.94)
37,284.17
37,198.17
Shorter
and more
variable
128
30,151.73
30,116.01
−35.72 (42.89)
40,820.48
40,780.07
Delay is measured in passenger-seconds per world.
Differences are forecast minus nominal from paired worlds.
Accrued delay differed in nine regular and sixteen held-out worlds. The forecast and the nominal-successor ablation
had identical accrued delays in all regular worlds. They differed in three held-out worlds and the forecast-minus-
ablation contrast was +0.09 passenger-seconds (paired SE 6.74).
In the held-out worlds the candidate’s mean
unresolved count was 14.72 versus 14.78 under the nominal rule, while the mean of the within-world 95th-percentile
waits was 1,002.59 versus 999.45 seconds. The mean and the tail point in different directions.
In the single-connection control with one transfer, 19 incumbents, a 30-second hold and a 550-second successor, a
transfer ready at the door yields 520−570 = −50 passenger-seconds of gain. A transfer ready one second later yields
−570. The recovery equation adds 3,600 passenger-seconds for queues of seven and one under the stated five-seat
service, accounting for one additional headway for each of two riders in the longer queue.
8.2
Earlier matched experiments
All 30 policy runs across the ten development worlds were independently scored. Each policy saw 1,352 rider records
in total. Transfer-aware dispatch averaged 32.6 fewer passenger-minutes of delay per world than timetable dispatch
and 12.3 fewer than headway dispatch. Against timetable dispatch the transfer-aware rule reduced total delay in
eight worlds and tied in two. Against headway dispatch it reduced delay in seven worlds, tied in one and increased
delay in two.
The headway comparison ranged from a saving of 69.4 passenger-minutes to an increase of 46.1
passenger-minutes in a single world.
Table 1: Arithmetic means over ten matched worlds. Delay measures wait accrued by closing plus onboard holds.
Missed counts missed planned connections, Open counts unresolved riders, P95 averages the within-world delay
percentile, and Through reports the onboard component of delay.
Policy
Delay (p-min)
Missed
Open
P95 (s)
Through (p-s)
Timetable
511.0
11.2
15.7
837.2
591
Headway
490.8
10.0
13.6
833.8
993
Transfer-aware
478.4
10.5
14.5
832.3
762
Relative to timetable, 38 riders across the ten worlds waited less and 127 waited longer under transfer-aware dispatch.
The savings were concentrated among riders who avoided a later departure.
Relative to headway dispatch, 277
waited less and 112 waited longer. Headway dispatch used a positive hold 3.2 times per six-bus world on average,
compared with 2.8 for the transfer-aware rule and 2.0 for timetable dispatch. Headway dispatch had the fewest
missed connections and unresolved riders, whereas transfer-aware dispatch incurred fewer through-rider hold seconds
than headway dispatch.
8.3
Penalty for an unresolved journey
The first column assigns extra seconds to each open journey. The second reports mean score difference in passenger-
seconds. The remaining columns count wins under transfer protection, wins under headway control and ties.
12

## Page 14

Extra time
Mean gap
Transfer
Headway
Ties
0
−740.8
7
2
1
600
−200.8
7
2
1
900
69.2
7
2
1
1,200
339.2
5
4
1
Score differences are transfer-aware minus headway.
At a 900-second penalty, transfer-aware dispatch still wins
seven worlds and headway dispatch has the lower mean. The break-even is exactly 7408/9 seconds per unresolved
rider. Dropping seed 9 moves it down to 249.5 seconds and dropping seed 0 moves it up to 3,391.3 seconds. Seed 9
contributes 4,164 passenger-seconds of savings and four fewer unresolved riders to the transfer-aware total. Seed 0
contributes 2,766 additional passenger-seconds and six more unresolved riders for that policy.
8.4
Separate replay at seed 17
At second 1532, bus A-1 arrived with eight riders continuing on board and seven riders already ready to board. A
feeder estimate for B-1, generated at second 1440 and released at second 1485, predicted that five connecting riders
would be ready by second 1583. Timetable dispatch left immediately. The transfer-aware rule chose a 60-second
hold. Three B-1 riders became ready at second 1574 and boarded A-1 at second 1592. Under timetable dispatch
those three boarded A-2 at second 2117. Each saved 525 seconds. Eight through riders and seven local riders waited
another 60 seconds each. The net saving was 3 × 525 −15 × 60 = 675 passenger-seconds, reducing total delay from
30,904 to 30,229 passenger-seconds. Both rules still counted eight missed connections and 16 unresolved journeys.
The three riders moved earlier than their planned A-2 connection, so the improvement appears in delay while the
missed count stays fixed.
8.5
Stress test of forecast timing
Forecast change
Changed holds
Delay (p-min)
Open riders
Slower worlds
30 s earlier
15
501.5
15.4
6
15 s earlier
8
483.8
14.6
2
Unchanged
0
478.4
14.5
0
15 s later
6
480.3
14.2
3
30 s later
7
485.2
14.2
4
No messages
10
511.0
15.7
8
Changed holds and worlds with additional delay count differences from nominal transfer-aware dispatch. Delay and
open riders are means per world. Forecasts shifted earlier by half a minute led to more than twice as many changed
holds as forecasts shifted later by the same amount. Only the earlier half-minute shift and complete message loss
exceeded headway delay. The no-message replay recovered timetable delay and unresolved counts in every world.
8.6
Optional sensing control
At the base fees the best fixed schedule scored 0.411069 nats and the conditional rule scored 0.411069 nats. No grid
point gave a measurable reduction from conditioning the last purchase on the first outcome. These scores concern
prediction of the binary state under the specified channels. They cannot be converted to the domain outcome.
13

## Page 15

Figure 5: Negative differences favor transfer-aware dispatch and positive differences favor headway dispatch.
8.7
Passenger costs with continued boarding after the cutoff
On 64 new worlds, transfer-aware minus headway accrued interchange delay averaged −843.1 passenger-seconds
per world, with a 95% paired bootstrap interval of −1,234.3 to −457.5. The decomposition was −648.9 passenger-
seconds for transfer riders, −225.5 for through riders and +31.3 for local riders. The through-rider saving compares
two active holding rules across the full sequence of bus departures. Unresolved counts averaged 0.156 more riders
under transfer-aware dispatch.
For five-seat buses, we vary the first departure after cutoff. Each row reports the paired mean difference in passenger-
seconds, its paired bootstrap interval and the number of worlds favoring transfer-aware service.
Offset (s)
Mean difference
95% bootstrap interval
Wins
0
−833.7
[−1450.7, −295.2]
41 / 64
300
−786.9
[−1459.1, −178]
37 / 64
600
−740.0
[−1490.4, −43.2]
35 / 64
1,200
−646.2
[−1573.9, +229.8]
34 / 64
The twenty-seat recovery fleet clears each route queue in one departure in this sample. With five seats and immediate
recovery, the paired mean changes by 9.4 passenger-seconds relative to twenty seats. Additional departures explain
the difference by eq. 6 and Proposition 2. Later first departures make the mean advantage smaller, and the intervals
for both capacities include zero at the 1,200-second offset. The mean remains below zero for all tested combinations
on these 64 worlds. The ten-world penalty reversal reported earlier concerns a different seed set. World records
and recovery summaries (evidence/extension.json) retain both comparisons’ cohort inputs and policy-specific
terminal counts for the extension.
14

## Page 16

Figure 6: Transfer-aware minus headway, including terminal recovery. Labels show first departure offset. Each route
has five seats every 600 seconds.
8.8
Perfect forecasts and realized successor times
Dispatch selects a positive hold in 264 of 504 cells at each realized successor interval. At 550 seconds, 20 selected
holds add passenger time and the largest excess over the best fixed hold is 100 passenger-seconds. At 600 seconds
no selected hold adds time, and 15 holds tie with immediate departure. At 650 seconds all positive selected holds
save time. The repeated choices across successor intervals reflect the identical public information in the three arms.
With 19 through riders and one transfer just ready at 30 seconds, dispatch estimates a saving of 30 passenger-seconds.
The realized saving is minus 50, zero or plus 50 passenger-seconds as the successor time changes from 550 to 600 to
650 seconds. Moving the transfer’s readiness one second past the 30-second door boundary makes a fixed 30-second
hold cost 570 passenger-seconds with no transfer benefit. These cases show both terms in Proposition 3.
9
Interpretation of the original control
The new forecast policy changes several components of dispatch together. The isolated successor intervention rarely
changes the selected hold in the generated worlds, so the forecast bundle’s mean difference gives little evidence about
the timetable forecast itself. The held-out comparison also changes schedule spacing and jitter together. The algebra
in Proposition 1 describes a focal hold at fixed counts. The full-world comparison is sensitive to arriving riders, queue
competition, downstream censoring within the site, and the discreteness of the hold menu.
For an empirical follow-up, freeze routes and service days before scoring, with an explicit holdout by schedule regime.
Record only messages actually released before the decision, published next-trip information and its revision time,
realized boarding and departure clocks, independently reconstructed wait and recovery, and missing or unenrolled
trips. Assess ETA and count calibration in development service. Compare candidate holds and a fixed baseline either
by prospective matched random assignment or a replay with an independently validated transition and demand model.
Use service days or disruption clusters as the pairing unit, retain runs with unresolved riders, and report cohort and
tail outcomes with accrued and recovery-adjusted totals. The current synthetic uncertainty describes variation across
these generators.
9.1
Scope of the earlier controls
Recovery service makes the unresolved-journey assumption operational. A fixed fee per unfinished journey prices
each stranded rider equally. A capacity-constrained continuation can charge additional headways on one route while
the other queue clears immediately. This experiment examines the waiting time that the added departures would
create and leaves the original dispatch behavior in place. If operators anticipated recovery service before dispatch,
their connection-holding incentives could change. The recovered-delay comparison also omits downstream riding
15

## Page 17

time, new post-cutoff arrivals, and the operating cost of supplying the recovery fleet. The 64-world results establish
sensitivity within the stated synthetic scenarios.
For this development fixture, total delay favors transfer-aware dispatch and journey resolution favors headway dis-
patch. The service-end treatment affects the comparison between those policies. Headway dispatch and transfer-
aware dispatch exchange rank across the tested penalties for an open journey. The omission analysis shows how much
that penalty boundary depends on which development worlds are included. If actual service after closing can be
observed, a follow-up could extend the ledger to the next available departures and measure extra waits for unresolved
riders, then ask whether the mean ranking survives within matched worlds. A capacity-constrained recovery vehicle
would need to appear in both policy ledgers.
The paired design controls demand and vehicle variation within the simulator. Policy choices affect later queue
lengths even with identical input realizations. Individual riders share buses and compete for seats, so a rider-level
comparison alone would exaggerate the number of independent observations. The ten worlds serve as a diagnostic
for the implementation and the chosen fixture. There is no uncertainty estimate for a target population, and no
service data were used for calibration.
Nominal ready-time errors are independent and symmetric. The reported passenger counts are clipped to feasible
bounds. The common timing shift produces an asymmetric response. An early forecast can make an immediate
departure appear suﬀicient, reducing the estimated benefit of holding. A late forecast can move the same group
beyond the available hold window. Either change can remove a hold, and a changed queue can affect later choices.
The measured reversal warrants checking the sign of timing errors in addition to their absolute size. The common
bias and total blackout do not model intermittent loss or traﬀic-dependent errors. The observed transfer count can
approximate a destination-specific forecast in this two-route layout because there is one possible counterpart route.
Transfer volume in a larger network would require its own observation model and validation. Fixed departure-time
boarding and a deterministic walking interval exclude variable door dwell, accessibility needs, standing capacity and
walking speed differences. Holds do not propagate to upstream feeder arrivals, later trips or downstream stop users.
Extending the horizon or adding subsequent service could also change the ranking by resolving journeys now censored
at closing.
Capped local holds constrain added delay to a minute per bus decision. Passenger waits can still stretch to head-
way scale and beyond. A future evaluation would freeze independent world seeds and vary demand and topology,
compare policies under matched information and query budgets, and report paired uncertainty around delay, tail
waits and unresolved counts. A live use claim would also require forecast assessment and evidence of downstream
and accessibility effects.
Perfect knowledge of readiness and group size leaves a timing error in the objective whenever nominal and realized
successor intervals differ.
Even when they agree, comparing a caught rider’s wait on the held bus with a full
headway overstates the saving by the hold duration. The exact stress grid isolates this accounting term and the seat
competition at the departure boundary. The comparator knows the realized departure ahead of time and serves as a
diagnostic of the original decision rule. Its exact gains rely on an unchanged successor and do not measure outcomes
if both buses, the next interchange or passenger rerouting respond to the hold.
10
Two linked experiments
The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new
observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two
held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single
paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.
10.1
Transfer holding with uncertain successor service
A short hold can avoid missed transfers, but its value depends on when an alternative bus actually leaves and whether
it still has seats. The simulated interchange repeats a receiving departure followed by a limited-capacity successor.
Riders carried over from an earlier cycle board before newly arriving transfers. At each decision the dispatcher knows
the through load, the size and readiness time of the incoming group, and the current queue. The successor departure
is drawn from two possible gaps. A binary message imperfectly predicts which gap will realize. The realized gap
enters the event ledger only after the holding choice.
16

## Page 18

𝐺(ℎ, 𝑠) = 𝑛𝑐(𝑠−ℎ) −𝑛𝑖ℎ
(8)
Without capacity spill, the gross delay saving from a hold of length ℎis 𝐺for 𝑛𝑐newly caught riders, 𝑛𝑖riders
already committed to departure, and a successor gap 𝑠. Capacity changes who boards at each departure and can
leave riders for the next cycle. Both policies account for these queues with a common continuation estimate. The
nominal arm uses a fixed successor gap, while the forecast arm updates the two-point gap distribution from the
message and computes expected holding loss. The two arms can leave immediately or apply the same fixed hold.
Each comparison uses the same rider counts, readiness, and successor draws.
The development condition gives
dispatch weak messages, and the mechanism condition raises their accuracy. Stress reduces the available seats and
increases transfer loads, testing how persistent spill changes the response to successor timing. We score accrued
passenger time and record the additional time required for terminal clearance. The simulator assumes accurate
feeder readiness and omits downstream vehicle responses. An empirical validation would join departure and load
observations with timestamped archived dispatch messages, recalibrate their error distributions on earlier service
days, and compare holds under a capacity-preserving randomized decision rule on held-out days. Queue counts
would have to follow both riders who board and riders who stay behind. [Gavriilidou and Cats, 2019]
10.1.1
Paired estimates
The comparator is nominal gap. The proposed rule is forecast gap. The score measures accrued passenger-seconds
per interchange episode, with lower scores preferred. The difference subtracts the comparator from the proposed
rule. The last column counts identical scores.
Setting
Worlds
Comparator
Proposed
Difference
Paired SE
Ties
Development
64
9205
9200
-5
3.507
62
Mechanism
128
1.278e+4
1.275e+4
-22.73
7.813
102
Stress
128
5.687e+4
5.687e+4
-2.148
1.526
126
The stress contrast is imprecise relative to its distance from zero. The proposed rule improves the score in 2 stress
worlds and worsens it in 0. Stored decision records differ in 2 worlds. The recovery measure is defined as follows.
Additional passenger-seconds needed to clear the terminal queue. Its stress means are 2.355e+4 for the comparator
and 2.355e+4 for the proposal.
A shared transfer readiness is known, and successor vehicles follow exogenous service times.
10.2
Headway regulation under dwell feedback
An uneven bus headway can become self-reinforcing as a late bus finds more waiting riders, boards for longer,
and increases the separation ahead of it. The following bus faces lighter platform demand and can close the gap.
We represent this mechanism on a corridor with no overtaking and a constant fluid arrival rate at each platform.
Each bus incurs a stochastic segment running time before entering the stop. Its dwell increases with the number
of passengers who have accumulated since the previous departure.
The dispatch decision follows the computed
base dwell. Timetable holding targets the published departure, while headway holding targets one nominal interval
after its predecessor. Both hold within the same cap, and both obtain current arrival and predecessor departure
timestamps.
𝑊(𝑔) = ∫
𝑔
0
𝜆𝑢𝑑𝑢= 𝜆𝑔2
2
(9)
In the fluid queue, (W(g)) gives the waiting area inside an interval (g) between departures at arrival rate (lambda).
The cost sums these areas over a fixed evaluation window, counts accrued waiting for the remaining platform queue,
and charges hold time to riders already aboard. A separate headway recovery diagnostic measures mean absolute
deviation of internal gaps from the nominal cadence.
A local equalization can reduce the two adjacent waiting
triangles, while repeated holds can propagate lateness at the ends of the corridor or impose additional onboard costs.
We pair running-time disturbances across policies, compare low and moderate disturbance conditions, and stress the
mechanism with both greater running-time variation and stronger dwell feedback. This design anticipates smaller
17

## Page 19

internal gap errors under headway regulation while leaving the overall passenger-time benefit open. The fluid demand
law, fixed through load and reference boundary departure simplify crowding and service recovery. An empirical test
should estimate dwell and boarding sensitivity on earlier route days, freeze parameters, and use instrumented vehicles
to obtain arrival, door and departure times on held-out route days. The key comparison would pair headway outcomes
with time costs for both platform and onboard riders. [Berrebi et al., 2018]
10.2.1
Paired estimates
The comparator is timetable hold. The proposed rule is headway hold. The score measures platform and holding
passenger-seconds per corridor, with lower scores preferred.
The difference subtracts the comparator from the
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
3.226e+4
3.337e+4
1111
92.13
0
Mechanism
128
3.682e+4
3.797e+4
1150
192.2
0
Stress
128
1.235e+5
1.253e+5
1733
434.5
0
Under stress the mean favors the comparator. The proposed rule improves the score in 37 stress worlds and worsens
it in 91. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Mean absolute
deviation of internal departure gaps from the nominal headway. Its stress means are 129.4 for the comparator and
45.4 for the proposal.
One corridor with fluid arrivals, a reference departure and no overtaking omits network responses.
10.3
Interpreting the contrasts
In fig. 7, a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals
describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve
every draw when program branches change. The intervals do not address model misspecification, repeated compar-
isons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other
histories.
18

## Page 20

Figure 7: Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard
errors either side of each mean. Panels use separate scales.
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
Transfer
0.1864
0.01615
−20.59
7.553
Headways
0.305
0.2896
−582.6
465.9
The transfer rule has fewer opportunities to save time under stress. The headway policy can improve spacing and still
impose additional passenger time. These outcomes require separate welfare weights. A passenger-level check should
reconstruct denied boardings and the next usable departure instead of treating arrival at the platform as completed
travel.
19

## Page 21

JAX computes the paired moments and predictive probabilities [JAX team]. RxInfer independently fits both proba-
bility factors [Bagaev et al., 2023]. Both use the same outcome records. Agreement checks the computations, while
the simulation assumptions require separate validation.
11
Independent validation
The interchange gain was concentrated in a few episodes. Headway regulation increased total passenger cost in this
corridor despite its local spacing objective. In the following table, study I measures passenger-seconds per interchange
and study II measures passenger-seconds per corridor. A positive gain favors the proposed policy. Each row has 512
paired comparisons. SE denotes the Monte Carlo standard error.
Study and setting
Gain
SE
Wins
Ties
Losses
I ⋅mechanism
15.99
3.849
89
411
12
I ⋅stress
4.131
0.9909
17
495
0
II ⋅mechanism
-1422
96.59
130
0
382
II ⋅stress
-1603
227.5
159
0
353
11.1
Study I. Transfer holding with successor uncertainty
Daganzo and Anderson derived holding limits using arrival and passenger estimates and their uncertainty [Daganzo
and Anderson, 2016]. We restrict the dispatcher to two hold durations and represent the successor gap with two
possible values. Tracking riders who miss both departures makes the persistence of unserved demand measurable
under this restricted policy.
The independent simulator assigns separate random streams to the successor gap, message error, transfer time, group
size and through load. To evaluate waiting time, a second implementation records one absolute arrival timestamp for
each transferring rider. It boards the oldest eligible riders at each departure. At the episode boundary, the number
admitted must equal the number boarded plus the number still waiting. Through riders incur the holding time on
their vehicle.
This ledger gives two complementary accounts. Accrued cost counts transfer waiting only to the episode boundary.
The extended account adds the cost of emptying the remaining queue, using the nominal first departure and the pre-
scribed spacing between subsequent departures. Development draws cross message accuracy with successor capacity.
A difference between the two accounts would indicate that some apparent gains consist of moving waits beyond the
scoring horizon.
A field evaluation would reconcile arrival counts, successful boardings and riders denied entry against independent
observations of the residual queue. Calibrate message accuracy by service period. Hold out complete interchange
days and follow the final waiting cohort to departure so that the clearance assumption can be assessed directly.
Stress changed the mean gain by -11.86 (paired SE 3.977). The complete policy outputs differed in 101 mechanism
worlds and 17 stress worlds. The recovery endpoint was additional passenger-seconds needed to clear the terminal
queue. Its proposed-minus-comparator contrast was 0 under the mechanism and 0 under stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.03317 to 0.03318.
11.2
Study II. Headway holding against demand-induced bunching
Daganzo analyzed how real-time headway information at control points can reduce the schedule slack needed to limit
variation in spacing [Daganzo, 2009]. In our corridor, a smaller gap error may require additional waiting for through
passengers. Reporting platform and onboard costs separately reveals whether the gain in regularity justifies those
holds under the stated demand law.
The independent generator draws an entire trip for each vehicle before grouping its running times by stop. The second
evaluator follows each vehicle from origin to destination and records its departures alongside those of its predecessor.
This route through the calculation preserves the two constraints on dwell start, completion of the preceding segment
and clearance by the bus ahead. Boarding demand is determined at that instant.
20

## Page 22

For a constant arrival rate, each interval between departures contributes the expected number of arrivals multiplied
by half the interval length. The platform ledger ends at a common stop-specific horizon, with the final interval clipped
there. The through-passenger ledger counts the full hold even for departures beyond that horizon. Development
comparisons separate those two charges and headway error across three dwell sensitivities and two running-time
disturbance levels. Removing both feedback and disturbance gives a check on the schedule.
For prospective validation, estimate dwell response from measured boardings and door times.
Reserve separate
service days to compare observed headway gaps, waiting areas and holds. Record overtaking, denied boarding and
skipped stops, since each would invalidate the ordered fluid approximation.
Stress changed the mean gain by -180.4 (paired SE 200.7). The complete policy outputs differed in 512 mechanism
worlds and 512 stress worlds. The recovery endpoint was mean absolute deviation of internal departure gaps from
the nominal headway. Its proposed-minus-comparator contrast was -42.33 under the mechanism and -82.94 under
stress.
Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from
0.3106 to 0.3107.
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
Transfer holding with successor uncertainty
How much does capacity on the next service determine the value of holding this one?
The diagnostic changes
successor_capacity from 4 to 8. We measure gain in accrued passenger-seconds per interchange episode.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
10.58 (4.379)
84
410
18
0
Stress
4.336 (1.164)
18
493
1
0
Restored
11.38 (2.14)
54
452
6
0
Stress minus mechanism was −6.24 (4.497). Restoration minus stress was 7.041 (2.04). The recovery endpoint was
additional passenger-seconds needed to clear the terminal queue. Its stress difference, proposed minus baseline, was
0 (0).
Restoring capacity on the following service raised the estimated gain of the forecast rule. Most stress episodes tied.
The mean benefit depends on the small subset of passengers for whom a service change affects a later connection.
Decision boundary.
With enough seats and no residual queue, a hold that catches a transfer group reduces
passenger time exactly when the group’s saved waiting time exceeds the delay imposed on through riders.
21

## Page 23

12.2
Headway holding against demand-induced bunching
Does restoring demand alone change the ranking once riders already aboard pay for holding? The diagnostic changes
demand from 0.105 to 0.06. We measure gain in platform and holding passenger-seconds per corridor.
Setting
Gain (SE)
Wins
Ties
Losses
Changed ties
Mechanism
−1325 (98.5)
126
1
385
0
Stress
−1618 (225.1)
170
0
342
0
Restored
−1477 (165.8)
166
0
346
0
Stress minus mechanism was −293 (201). Restoration minus stress was 140.9 (168.6). The recovery endpoint was
mean absolute deviation of internal departure gaps from the nominal headway. Its stress difference, proposed minus
baseline, was −84.47 (1.341).
The headway policy still imposed more passenger time after demand returned to its mechanism value. A closer match
to regular gaps does not establish a reduction in total delay when onboard riders wait through a hold.
Decision boundary. For two adjacent platform intervals with fixed outer endpoints, shifting the middle departure
later reduces total local cost only if the platform saving exceeds the onboard holding cost. Even perfect local spacing
can increase total cost.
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
Transfer time saved
Does greater successor capacity still help when the service forecast is unreliable?
The proposal forecast_gap competes with nominal_gap. Gain is measured in accrued passenger-seconds per inter-
change episode. The two gain columns vary message_accuracy.
Successor capacity
Original 0.85, gain (SE)
Alternate 0.55, gain (SE)
4
4.3359 (1.1642)
2.8809 (1.3147)
5
6.2988 (1.6087)
1.3477 (1.9531)
22

## Page 24

Successor capacity
Original 0.85, gain (SE)
Alternate 0.55, gain (SE)
6
9.6387 (1.8613)
6.6992 (1.6482)
7
8.8965 (2.1256)
3.0566 (2.1934)
8
11.377 (2.1401)
4.7949 (2.0795)
The original endpoint change was 7.041 (2.0398). The alternative change was 1.9141 (2.0854). Their paired interaction
was -5.127 (1.6782) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 0
labels, the pair of policy outputs for 333 and the pair of scores for 512. The gain changed for 57 labels. The winning
policy switched strictly for 0. A policy output can include a probability even when the terminal action stays the
same.
The response to additional successor seats is uneven. At the original forecast accuracy all 512 labels change at least
one score, but only 57 change the paired gain. Capacity can reduce both policies’ waiting costs together. A weaker
alert makes the endpoint improvement smaller.
13.3
Corridor time saved
Does lower demand favor holding when there are no initial through riders?
The proposal headway_hold competes with timetable_hold. Gain is measured in platform and holding passenger-
seconds per corridor. The two gain columns vary through.
Demand
Original 5, gain (SE)
Alternate 0, gain (SE)
0.105
-1618.3 (225.1)
3717.4 (208.81)
0.09375
-1523.1 (220.5)
3314.6 (203.97)
0.0825
-1395.5 (213.51)
2901.1 (196.15)
0.07125
-1356.9 (195.49)
2377.6 (177.99)
0.06
-1477.4 (165.82)
1724.5 (149.74)
The original endpoint change was 140.87 (168.6). The alternative change was -1993 (163.62). Their paired interaction
was -2133.8 (45.054) in the same units.
At the original setting of the second parameter, moving between endpoints changed the released observations for 0
labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The winning
policy switched strictly for 112. A policy output can include a probability even when the terminal action stays the
same.
Removing initial through riders reverses the sign of the mean policy comparison at every tested demand. Waiting on
the platform and time aboard enter the same passenger-second total. A field evaluation needs through-rider loads
and arrival rates at the same stops to interpret the holding rule.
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
23

## Page 25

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
Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains
the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero
denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in eq. 14 holds regardless of
the probability that a particular pair goes missing.
Setting
Study I omissions
Study II omissions
Mechanism
27
197
Stress
17
115
Restored
44
135
In the transfer study, mean terminal recovery ties in each setting, so adding a recovery charge leaves the proposal’s
lead unchanged. In the headway study, the proposed policy reduces gap error while increasing passenger time. It
becomes preferable only above approximately 31.56, 19.16 and 22.12 passenger-seconds per second of gap error in
the mechanism, stress and restored settings, respectively. Using these thresholds for a decision requires an explicit
valuation of gap regularity.
The accompanying Lean development proves the conditional inequalities and checks recorded comparisons.
The
proofs do not establish field validity or the appropriateness of any recovery weight.
13.6
Who pays for a protected connection?
Real-time control can use passenger data to arbitrate between transfer synchronization and service regularity [Gavri-
ilidou and Cats, 2019]. The two objectives allocate delay to different people. At the interchange a hold can save a
group the wait for a later service. On the corridor it immediately charges every passenger already aboard, including
those whose destination precedes the point where improved spacing could help.
In the stressed interchange comparison only a small minority of worlds separated the policies. Averages over those
worlds would describe selected opportunities and overstate the gain expected at an arbitrary interchange. For the
corridor, the headway endpoint improved while the total time score deteriorated. Both observations argue for an
accounting of time by passenger group before deciding which controller to deploy.
A prospective evaluation could link vehicle positions, boardings, estimated loads and rejected boardings on later
service days. Freeze forecasts before the dispatch decision. Validate predictions of connection success and available
space on the following vehicle separately, then reconstruct waiting, riding and denied-boarding time by passenger
group.
Treat days on the same corridor as clusters because one hold affects subsequent vehicles.
An apparent
connection benefit that disappears after accounting for pass-ups would favor a capacity explanation.
Compare
headway rules at matched holding budgets. If the penalty persists on nearly empty vehicles, onboard delay alone
cannot explain it. A replay cannot measure passenger responses to a new service pattern, so any deployment claim
would still require a prospective comparison.
14
Reproduction and interpretation
14.1
Held-out comparison
The preassigned contrast in fig. 8 subtracts the mean for nominal_hold from the mean for forecast_hold within
matched worlds. The endpoints measure accrued passenger-seconds per world. The ordered ledgers retain ties and
the scores of the alternative policies. Apparent differences across the opening figures and this comparison may reflect
different environments or different outcome definitions.
24

## Page 26

Figure 8: Mean accrued passenger-seconds per world across the held-out worlds. Lower values are preferred. The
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
25

## Page 27

14.5
Reproducing the independent comparison
Run the two independent experiments with sh run.sh validate --all.
Use sh run.sh study primary
--backend jax for a batched policy replay or sh run.sh inference second --sample validation --backend
rxinfer for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation
ledgers and development diagnostics are stored separately.
Mathematical obligations and their assumptions are
indexed in formal/obligations.json.
The additional Lean checks address rider conservation and waiting area. The ontology bridge resolves the hidden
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
26

## Page 28

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
Simon J. Berrebi, Etienne Hans, Nicolas Chiabaut, Jorge A. Laval, Ludovic Leclercq, and Kari E. Watkins. Com-
paring bus holding methods with and without real-time predictions. Transportation Research Part C: Emerging
Technologies, 87:197–211, 2018. doi: 10.1016/j.trc.2017.07.012.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Carlos Daganzo and Paul Anderson. Coordinating transit transfers in real time. Technical Report UCCONNECT
2016 TO 021, University of California Center on Economic Competitiveness in Transportation, 2016. URL https:
//escholarship.org/uc/item/25h4r974.
Carlos F. Daganzo. A headway-based approach to eliminate bus bunching: Systematic analysis and comparisons.
Transportation Research Part B: Methodological, 43(10):913–921, 2009. doi: 10.1016/j.trb.2009.04.002.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI.
Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI. Tested source at revision 4c249ce8.
Alexandra Gavriilidou and Oded Cats. Reconciling transfer synchronization and service regularity: Real-time control
strategies using passenger data. Transportmetrica A: Transport Science, 15(2):215–243, 2019. doi: 10.1080/2324
9935.2018.1458757.
JAX team. JAX software for numerical computation, version 0.12.1. Software distribution. URL https://github.c
om/jax-ml/jax.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
27


---
*Extraction method: pymupdf*
