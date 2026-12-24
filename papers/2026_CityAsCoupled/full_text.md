# Full Text: The city as coupled infrastructure: when should the bus fleet and the grid plan together?

> Extracted from `gnn-domain-coupled-city.pdf`

> 5 figures extracted to `images/`

---

## Page 1

The city as coupled infrastructure: when
should the bus fleet and the grid plan
together?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25579913

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Design at a glance
Figure 1: Design at a glance: seven coupled-city variants share an hourly clock, pinned CityLearn two-building energy
profile, Study 09-derived two-route electric bus depot, common travel and weather shocks and feasible bounds; central
uses current state while routed variants use timestamped headroom and charging messages.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Variant comparison
Figure 2: Variant comparison over 1,095 service days per variant: mean peak demand, mean energy cost, total
missed trips and route B waiting minutes per passenger for separate, routed delay 0/2/4, link-removal and centralized
variants.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Delay and link-removal stress
Figure 3: Delay and link-removal stress on the shared message contract: routed variants with 0, 2 and 4 hour delay
and one-way link removal; removing transit-to-energy leaves service identical to separate, while removing energy-to-
transit preserves routed delay-0 service and shifts cost.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Gate checks and route distribution
Figure 4: Gate checks and route-level distribution: all 7,665 day runs close energy balance, charger use stays within
three chargers, message timestamps satisfy the delay rule, and all missed trips occur on route B.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Design at a glance
1
2
Variant comparison
2
3
Delay and link-removal stress
3
4
Gate checks and route distribution
4
5
Abstract
6
6
Introduction
6
6.1
Relation to prior work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
6.2
Design at a glance
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7
Methods
7
7.1
Pinned inputs and adapters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Shared clock and message contract . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.3
Seven variants and policies
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Outcomes, gates and receipts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8
Results
8
8.1
Gate verification
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Variant comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Delay and link-removal effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.4
Route-level distribution
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.5
Evidence boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Discussion
9
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.2
Route-level distribution
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.3
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.4
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.5
Implications and next tests
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.6
Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10 Reproducibility
11
10.1 Environment and commands
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Evidence file map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.3 Claims, attribution and boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5

## Page 7

5
Abstract
Context.
Urban services increasingly couple across sectors: electric buses need charging power from a district
grid, while grid operators need to know when charging demand will arrive. If each subsystem plans independently,
service and peak demand may be worse than necessary; if they share information through delayed or absent links,
coordination may redistribute benefits across routes and costs.
A controlled co-simulation can test when joint
planning helps and what it trades away.
Approach. We couple an electric bus depot adapted from Study 09 transit (two routes, three buses per route, six
110 kWh buses, three 45 kW chargers) to the pinned Study 12 CityLearn two-building community-energy feeder and
shared 220 kWh battery on a shared hourly clock, common weather/travel shocks and equal feasible bounds. Seven
variants compare separate-no-links, routed-both-delay0/2/4, one-way link removals and centralized-full-
info across three held-out weather years (365 service days per year, 1,095 days per variant, 7,665 day runs total).
Findings. All 7,665 runs close energy balance (maximum residual 0.0), respect the three- charger cap and satisfy
the message delay rule. Centralized scheduling cuts total missed trips from 3523 to 42 and mean peak demand from
228.2 to 220.2 kW versus separate control, while mean energy cost rises from 611.7 to 638.3 EUR/day. Routed
delay-0 cuts missed trips to 514 and peak to 222.2 kW at 627.1 EUR/day. Delay is non-monotonic in this fixture:
delay 2 hours performs better than delay 0 on missed trips (421 versus 514), while delay 4 hours degrades to 2141
missed trips. All missed trips occur on route B, the higher-energy 65 kWh route; route A has zero missed trips in
every variant, and route B waiting falls from 23.846 to 0.275 min/passenger under centralization.
Scope.
One pinned CityLearn 2021 two-building scenario and a synthetic two-route electric bus adaptation; a
deterministic three-year stress test, not a citywide, deployment or physical-district claim. Message delay is integer-
hour staleness, not a network protocol simulation; central uses current coupled state without messages.
Outlook. The coupled-city pilot provides a shared-clock, unit-checked contract for extending service and energy
coupling to more routes, depots, chargers and district resources.
Keywords: coupled infrastructure; electric bus depot; community energy; co-simulation; message delay; route
equity; reproducibility
6
Introduction
Electric bus fleets and district energy systems are physically coupled through charging demand and grid capacity,
yet they are usually planned and operated separately. A transit scheduler knows which buses must run but treats
charger power as available; an energy controller sees building loads, solar generation and storage but not the timing
of bus charging. Coordinating them could reduce missed trips and coincident peaks, but it can also raise energy cost,
concentrate service gains on one route or fail when shared messages are stale. Co-simulation provides a way to test
these trade-offs under a common clock, common shocks and explicit feasible bounds.
This paper asks when the bus fleet and the grid plan together in a two-system coupled-city study. It is GNN
Research Study 30 of the Active Inference Institute GNN program, the Integrate capstone that links Study 09
transit coordination and Study 12 community energy. We reuse pinned public inputs: CityLearn v3.8.4 challenge-
2021 weather/load/PV/schema files for two buildings [CityLearn contributors, 2024, Nazemi et al., 2025] and Study
09’s public two-route, three-bus-per-route, twenty-seat transit fixture [Friedman, 2026c]. Co-simulation architecture
follows the shared clock, unit and message-boundary discipline of multi-domain frameworks such as HELICS [Hardy
et al., 2024], while the local adapters remain explicit Python modules with deterministic receipts.
Research questions.
(1) Under a shared hourly clock, common travel and weather shocks and equal feasible
bounds, how do separate, routed (with message delay 0, 2 or 4 hours) and centralized scheduling compare on missed
trips, peak demand, energy cost and waiting time? (2) Do energy balances, charger limits and message timestamps
close in every service-day run? (3) Which information link carries the service effect, and how are service and cost
distributed across routes?
Contributions. First, we define a shared-clock, unit-checked contract connecting Study 12’s two-building energy
feeder, battery and 120 kW feeder limit to a Study 09-derived electric bus depot with two routes, six buses and three
45 kW chargers. Second, we implement seven variants on the same shocks and bounds: separate, routed with delay
0/2/4 hours, one-way link removal and centralized full information. Third, we report that coordination improves
service and peak while raising energy cost, that delay is non-monotonic in this fixture, and that all missed trips
6

## Page 8

occur on route B, exposing a route-level distributional trade-off. Fourth, we retain every day run and gate check in
a deterministic receipt with no citywide or deployment claim.
6.1
Relation to prior work
The two component systems have separate literatures and program history. Study 09 models transfer protection and
headway regulation in a stochastic transit network [Friedman, 2026c]; Study 12 models two cooperating buildings on
a shared feeder with storage and forecast error [Friedman, 2026d, CityLearn contributors, 2024, Nazemi et al., 2025].
This paper does not replace either component model or claim their empirical calibration; it builds an explicit adapter
layer that maps both into a shared hourly electric-depot service day. The Study 09 upstream is a 3,600-second
interchange fixture; the hourly fleet, charger count/rate, busy-day demand and energy coupling are new local choices
documented in evidence/protocol.json.
Co-simulation frameworks such as HELICS motivate explicit time synchronization, unit discipline and configurable
communication links [Hardy et al., 2024]. Our message contract records integer-hour issue and receive times, delays
and link removals, and verifies them in tests and receipts. The design also follows simulation-study and preregistration
practice with fixed inputs, all runs retained and negative/trade-off outcomes reported [Morris et al., 2019, Nosek
et al., 2018], plus FAIR data and software citation discipline [Wilkinson et al., 2016, Smith et al., 2016]. The study
is registered in the program’s GNN and active-inference ontology vocabulary [Friedman, 2026b, Active Inference
Institute, 2023, Friedman, 2026a].
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Energy system
CityLearn two buildings, PV, shared 220 kWh / 115 kW
battery, 120 kW feeder limit
Transit system
Study 09-derived two routes, 3 buses/route, 6 buses, 3
chargers at 45 kW
Shared clock
integer local hour 0..23; 365 days/year over held-out
CityLearn Years 1-3
Variants
separate, routed delay 0/2/4 h, energy-only link,
transit-only link, centralized
Message contract
headroom and charging payloads; delay satisfies
received = issued + delay
Outcomes
missed trips, peak kW, energy cost EUR, waiting
person-hours, route A/B distribution
Gate checks
7,665 day runs; energy balance closure; charger cap
3-of-3; finite metrics
The remainder describes the adapters, shared contract and variants (Section 2), reports gate, variant, delay and link-
removal results (Section 3), discusses validity boundaries and next tests (Section 4), and records the reproduction
protocol and claim register (Section 5).
7
Methods
7.1
Pinned inputs and adapters
The energy adapter uses pinned CityLearn v3.8.4 challenge-2021 weather, building, PV and schema files copied
from Study 12, with two buildings and held-out year blocks 1–3 (1,095 service days per variant). CityLearn load,
domestic hot-water, heating, cooling and PV profiles are combined into a community net load; a shared 220 kWh /
115 kW battery with round-trip eﬀiciency 0.9 follows a rule that discharges toward a 95 kW target and charges only
from PV surplus, never grid-charging, under a 120 kW feeder stress limit and fixed 24-hour tariff.
The transit adapter keeps Study 09’s two routes, three buses per route and twenty-seat capacity, and maps them to
an hourly electric-depot service day with 16 departures per route per day. Six buses have 110 kWh batteries; three
7

## Page 9

chargers supply 45 kW each with 0.95 one-way charging eﬀiciency. Trip energy is 55 kWh on route A and 65 kWh on
route B, scaled by the pinned outdoor temperature factor and by four travel-shock days at 1.20×. Passenger arrivals
follow a fixed route-by-hour profile. All variants receive identical weather, travel shocks, demand and feasible action
bounds.
7.2
Shared clock and message contract
An integer local hour indexes 0..23 within each day and day 0..364 within each held-out CityLearn year. Units
are kWh, kW, seats, passenger-hours/minutes and EUR. Two message types can cross the system boundary:
energy->transit carries feeder headroom computed from building net load, and transit->energy carries actual
bus charger load. A delivered message obeys received_hour - issued_hour = delay_hours, with no message
delivered before its delay reaches zero. Link removal produces no messages; separate has both links removed, and
central uses current full coupled state without message delay.
7.3
Seven variants and policies
The seven variants are: separate-no-links (independent transit just-in-time charging and building-only battery
rule), routed-both-delay0, routed-both-delay2, routed-both-delay4 (routed controllers exchange both message
types with the given integer delay), routed-energy-to-transit-only, routed-transit-to-energy-only (one link
removed) and centralized-full-info (service-first joint scheduler with current full state and a community battery
rule). The routed controller uses threshold mandatory charging plus discretionary precharging when received energy-
to-transit headroom meets its threshold, and the battery rule uses received charger-demand estimates. Centralized
scheduling fills charger slots with mandatory then discretionary eligible buses using current coupled state.
7.4
Outcomes, gates and receipts
Per-day outcomes include grid peak and energy cost, missed trips, unresolved passengers, waiting person-hours and
route A/B waiting minutes per passenger, aggregated across 1,095 days per variant. Gate checks require all 7,665 day
runs finite, energy balance closure per day, charger use at most 3 of 3, message timestamps obeying the delay rule and
three held-out years. All numerical statements trace to data/measurements.json, regenerated deterministically from
committed evidence. The manuscript is built through the pinned Template rendering checkout; sh run.sh paper
verifies committed evidence, regenerates figures and measurements, renders PDF and self-contained HTML, validates
outputs and writes a portable offline edition and receipt.
8
Results
8.1
Gate verification
All 7,665 day runs (seven variants across three held-out years and 365 service days per year) satisfy the gates: all
energy balances close with maximum residual 0.0, charger use is at most 3 of 3 in every hour, all day metrics are
finite, and message timestamps satisfy the delay rule with link removal producing no messages fig. 4.
8.2
Variant comparison
Over 1,095 service days per variant, centralized scheduling produces the lowest service loss and peak demand: 42
missed trips and 220.2 kW mean peak, compared with 3523 missed trips and 228.2 kW mean peak under separate
control fig. 2. The improvement comes with higher mean energy cost, 638.3 EUR/day versus 611.7 EUR/day under
separate control. Routed delay-0 scheduling cuts missed trips to 514 and peak to 222.2 kW at 627.1 EUR/day;
delay-2 reaches 421 missed trips at 225.3 kW and 620.2 EUR/day; delay-4 degrades to 2141 missed trips at 226.8
kW and 613.8 EUR/day.
Table 1: Coupled-city variant summary across 1,095 service days per variant.
Variant
Mean peak (kW)
Mean cost
(EUR/day)
Missed trips total
Waiting p-h/day
Route B wait
(min/pax)
separate-
no-links
228.2
611.7
3523
42.13
23.846
8

## Page 10

Variant
Mean peak (kW)
Mean cost
(EUR/day)
Missed trips total
Waiting p-h/day
Route B wait
(min/pax)
routed-
both-delay0
222.2
627.1
514
5.52
3.125
routed-
both-delay2
225.3
620.2
421
3.78
2.139
routed-
both-delay4
226.8
613.8
2141
18.58
10.518
routed-
energy-to-
transit-
only
222.2
630.2
514
5.52
3.125
routed-
transit-to-
energy-only
228.2
608.6
3523
42.13
23.846
centralized-
full-info
220.2
638.3
42
0.49
0.275
8.3
Delay and link-removal effects
Delay is non-monotonic in this fixture fig. 3. Routed delay-2 performs better than routed delay-0 on missed trips
(421 versus 514) and waiting person-hours (3.78 versus 5.52), while delay-4 degrades service to 2141 missed trips
and 18.58 waiting person-hours per day. Removing the transit-to-energy link leaves service identical to separate
control (3523 missed trips, 228.2 kW peak) but lowers cost to 608.6 EUR/day; removing energy-to-transit leaves
service identical to routed delay-0 (514 missed trips, 222.2 kW peak) while raising cost to 630.2 EUR/day. The
service signal therefore travels mainly through the energy-to-transit headroom message.
8.4
Route-level distribution
All missed trips occur on route B, the higher-energy 65 kWh route, while route A has zero missed trips in every
variant fig. 4. Under separate control route B waiting is 23.846 min/passenger; centralized scheduling reduces it to
0.275 min/passenger while route A waiting stays at zero. The adapter therefore exposes a route-level service and
equity trade-off rather than a uniform citywide effect: coordination gains concentrate on the more energy-constrained
route, and the cheaper separate/routed options trade service for cost.
8.5
Evidence boundary
These results describe one deterministic three-year co-simulation with a synthetic two-route electric bus adaptation
and pinned CityLearn two-building energy profiles. They support within-fixture statements about variant ranking,
message direction and route distribution; they do not establish citywide delivery, physical depot performance, network-
protocol behavior or empirical passenger welfare effects.
9
Discussion
9.1
What the evidence supports
Across 7,665 deterministic service-day runs on a shared hourly clock, coupling an electric bus depot to a two-building
community-energy feeder exposes a service–peak–cost trade-off. Centralized full-information scheduling cuts total
missed trips from 3,523 under separate control to 42 and mean peak demand from 228.2 to 220.2 kW, while raising
mean energy cost from 611.7 to 638.3 EUR/day. Routed coordination with both links at zero delay captures much
of the service improvement (514 missed trips, 222.2 kW peak) at a smaller cost increase (627.1 EUR/day), but the
benefit is not monotone in delay: in this fixture delay 2 hours outperforms delay 0 on missed trips (421 versus 514)
and waiting, while delay 4 hours degrades to 2,141 missed trips.
The link-removal variants identify where the service effect travels. Removing the energy-to-transit headroom message
leaves service identical to routed delay-0 while changing cost; removing the transit-to-energy charging message
9

## Page 11

leaves service identical to separate control while lowering cost. Thus the bus schedule’s access to feeder headroom
is the dominant service channel in this adapter, whereas charging-load feedback mainly affects energy cost and
peak management. The result is a mechanism finding within the fixture, not a general claim about all coupled
infrastructure.
9.2
Route-level distribution
Every missed trip occurs on route B, the higher-energy 65 kWh route. Route A has zero missed trips in every variant,
while route B waiting falls from 23.846 to 0.275 minutes per passenger under centralized scheduling (and from 42.13 to
0.49 waiting person-hours per day overall). Coordination therefore does not deliver a uniform citywide improvement:
it concentrates service gains on the more energy-constrained route and requires comparing service, peak and cost
together. A planner optimizing only aggregate cost could prefer separate control, whereas a service-first scheduler
accepts higher energy cost to reduce route B waiting.
9.3
Relation to prior work and program context
Study 09 provides the transit coordination fixture [Friedman, 2026c] and Study 12 provides the pinned CityLearn two-
building energy model and shared-feeder stress boundary [Friedman, 2026d, CityLearn contributors, 2024, Nazemi
et al., 2025]. This paper connects them through an explicit co-simulation contract with integer-hour messaging,
units, clocks, shock sharing and link removal, motivated by multi-domain co-simulation practice such as HELICS
[Hardy et al., 2024]. It does not replace either component model or claim their empirical calibration: the Study 09
upstream models a 3,600-second interchange, whereas the hourly fleet, charger count/rate, busy-day demand and
energy coupling are explicit local adaptation choices.
The study follows simulation-study and preregistration practice with fixed inputs, all runs retained and trade-offs
reported [Morris et al., 2019, Nosek et al., 2018], plus FAIR data and software citation discipline [Wilkinson et al.,
2016, Smith et al., 2016]. It is registered in the program’s GNN and active-inference ontology vocabulary [Friedman,
2026b, Active Inference Institute, 2023, Friedman, 2026a].
9.4
Threats to validity and limitations
• Adaptation validity. The Study 09 upstream is a 3,600-second interchange fixture; the hourly electric bus
depot, charger parameters, route energy values and passenger profile are synthetic adaptations, not calibrated
operational data.
• Single scenario and weather blocks. One pinned CityLearn 2021 two-building scenario and three deter-
ministic held-out years describe this fixture only; they are not a citywide or population sample.
• Message model. Delay is integer-hour staleness; there is no packet loss, jitter, bandwidth limit or network
protocol simulation, and central uses current full state without messages.
• Control scope.
The centralized comparator is a service-first scheduler with full current state and is not
optimized jointly for cost and service; different weights could change the cost–service frontier, though the route
B concentration and link-direction findings are directly checked in the evidence.
• Equity scope. Route B waiting is a modeled passenger-minute average without demand heterogeneity, trans-
fers, accessibility needs or distributional welfare weights.
• Deterministic inference. The three-year comparison has no sampling intervals; it is a deterministic stress
test, not an estimate of uncertainty across real days or cities.
9.5
Implications and next tests
For coupled infrastructure planning, the study suggests that coordination benefits depend on which messages are
available and fresh, and that aggregate improvements can hide route-level concentration. Co-simulation contracts
should log message issue/receive times, verify unit and balance closure, and report service, peak, cost and distribu-
tional outcomes separately.
Next tests should (1) calibrate the transit and energy adapters on real depot schedules, charger curves and feeder
limits; (2) add multiple depots, routes and district resources with competing service constraints; (3) optimize a joint
service–cost objective and trace its Pareto frontier; (4) introduce stochastic travel times, weather years and demand
with calibrated uncertainty; and (5) test packet delay/jitter and partial observability rather than integer staleness
alone.
10

## Page 12

9.6
Conclusion
A seven-variant coupled-city co-simulation on a shared hourly clock shows that joint bus–grid planning reduces missed
trips and peak demand while raising energy cost relative to separate control, that message delay is non-monotonic
in this fixture, and that all missed trips concentrate on route B. The result is a bounded, reproducible integration
testbed and mechanism finding, not a citywide, deployment or physical-district claim.
10
Reproducibility
10.1
Environment and commands
Use Python 3.14 or 3.15 from the repository root and run checks under both interpreters:
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh verify
PYTHON=python3.15 sh run.sh evidence
sh run.sh check runs the 15 pilot unit tests and publication metadata checks.
sh run.sh verify checks the
evidence manifest and deterministically replays all five evidence files in a temporary directory, requiring byte-for-
byte equality. sh run.sh evidence performs fast committed-evidence and source manifest hash verification without
rewriting evidence. sh run.sh paper builds the manuscript with TEMPLATE_ROOT pointing at the pinned Template
checkout whose Git tree is 30248e8722ff73227b3c090829a57e913ef517f6; the wrapper verifies the renderer tree,
checks evidence, regenerates data/measurements.json and figures, renders PDF and HTML, validates outputs and
writes the offline edition and receipt.
10.2
Evidence file map
Table 2: Evidence map from reported claims to local records and scope.
File
Role
Scope
data/source.json
Pinned Study 09 and CityLearn
source manifest with URLs,
revisions and SHA-256 digests
12 pinned input files
evidence/protocol.json
Shared clock, units, adapters,
message contract, variants and
bounds
Fixed co-simulation protocol
evidence/day-results.json
Per-day outcomes for all variants
and years
7,665 day runs
evidence/analysis.json
Variant totals, means, pairwise
contrasts and gate checks
All reported results
evidence/sample-trace.json
Documentation trace for one service
day
Mechanics illustration
evidence/report.md
Human-readable generated tables
and interpretation boundary
Supporting summary
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The historical local pilot receipt is verification.json (schema gnn-research-study-verification/v1), with logs
and test inventory under verification/. The paper receipt is paper/receipt.json; it records page count, figure
count, offline HTML digest, PDF digest, source revision, release status and evidence manifest digest. The tracked
manuscript artifacts are paper/gnn-domain-coupled-city.pdf and .html.
10.3
Claims, attribution and boundaries
Every numerical statement in the manuscript traces to data/measurements.json, generated deterministically by
scripts/register.py from committed evidence files; the Template evidence registry validates strict numeric claims
11

## Page 13

and figure references against these records. docs/claims.md summarizes the claim-to-evidence map. Pinned Study
09 and CityLearn source receipts are preserved under data/ with attribution to the upstream repositories and
references [Friedman, 2026c,d, CityLearn contributors, 2024, Hardy et al., 2024]. Software and data provenance
follow citation and FAIR-data practice [Smith et al., 2016, Wilkinson et al., 2016].
This is a public research preprint: the version DOI is 10.5281/zenodo.25579913, the concept DOI is 10.5281/zen-
odo.25579912, the source release is v2026.12.23.1, and no peer review is implied. The historical pilot receipt records
the pilot state before publication preparation; the current receipt is regenerated from the same committed evidence
and code during the manuscript build. All findings remain bounded by the synthetic two-route electric bus adaptation,
one pinned CityLearn two-building scenario, shared-clock stress mechanics and limitations in docs/review.md.
12

## Page 14

References
Active Inference Institute. Active inference ontology, 2023. Version 5, export at revision 2e87cb36. DOI: 10.5281/zen-
odo.7972289.
CityLearn contributors. CityLearn: A reinforcement learning environment for building energy management, 2024.
URL https://www.citylearn.net/. Version 3.8.4 documentation and challenge 2021 scenario files.
Daniel Ari Friedman. FEP Formal: Towards Lean 4 formalization of the free energy principle, 2026a. Project DOI:
10.5281/zenodo.23196891. Tested source v2.2.0 at revision a1088835.
Daniel Ari Friedman. Generalized notation notation (GNN), 2026b. Project DOI: 10.5281/zenodo.7803313. Tested
source at revision 4c249ce8.
Daniel Ari Friedman. Transfer protection and headway regulation in stochastic transit networks, 2026c. Study 09
GNN preprint; pinned source at commit 6a69456680f5e0d57e19bf5adbe032735a0c87de.
Daniel Ari Friedman. Community energy and flexible demand: when do cooperating buildings create a new peak?,
2026d. GNN Research Study 12 publication repository; pinned CityLearn challenge 2021 inputs.
Trevor D. Hardy, Bryan Palmintier, Philip L. Top, Dheepak Krishnamurthy, and Jason C. Fuller. HELICS: A co-
simulation framework for scalable multi-domain modeling and analysis. IEEE Access, 12:24325–24347, 2024. doi:
10.1109/ACCESS.2024.3363615.
Tim P. Morris, Ian R. White, and Michael J. Crowther. Using simulation studies to evaluate statistical methods.
Statistics in Medicine, 38(11):2074–2102, 2019. doi: 10.1002/sim.8086.
Seyyed Daniai Nazemi, Mohsen A. Jafari, and Andrea Matta. Active inference for energy control and planning
in smart buildings and communities. In 2025 IEEE 21st International Conference on Automation Science and
Engineering (CASE), pages 2369–2375. IEEE, 2025. doi: 10.1109/CASE58245.2025.11163878.
Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven, and David T. Mellor. The preregistration revolution.
Proceedings of the National Academy of Sciences, 115(11):2600–2606, 2018. doi: 10.1073/pnas.1708274114.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software
citation principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86.
Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, et al. The FAIR guiding
principles for scientific data management and stewardship. Scientific Data, 3:160018, 2016. doi: 10.1038/sdata.20
16.18.
13


---
*Extraction method: pymupdf*
