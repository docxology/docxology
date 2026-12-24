# Full Text: Community energy and flexible demand: when do cooperating buildings create a new peak?

> Extracted from `gnn-domain-community-energy.pdf`

> 5 figures extracted to `images/`

---

## Page 1

Community energy and flexible demand:
when do cooperating buildings create a new
peak?
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25580517

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Design at a glance
Figure 1: Design at a glance: pinned CityLearn two-building data and four weather-year blocks; a shared forecast
error-by-delay grid; local, rule and MPC policies with identical feasible bounds; and the energy-balance, comfort and
year-split gates.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Primary held-out comparison
Figure 2: Primary held-out-year comparison of local, rule and model-predictive control on mean annual peak demand
and energy cost; bars are read from the committed evidence summary.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
When coordination raises the peak
Figure 3: Forecast-error and message-delay grid showing MPC minus local mean annual peak demand; orange points
mark settings where MPC exceeds local in all three held-out years.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Gates and held-out trajectories
Figure 4: Gate verification and primary-scenario paired peaks by held-out year for local and MPC policies; all 108
runs close energy balance with zero comfort violations and zero clipped actions.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Design at a glance
1
2
Primary held-out comparison
2
3
When coordination raises the peak
3
4
Gates and held-out trajectories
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
Data and year-disjoint split . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.2
Energy model and feasibility gates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
7.3
Forecast-error and delay stress mechanics
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.4
Controllers and paired comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
7.5
Reproduction and validation pipeline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8
Results
8
8.1
Gate verification
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.2
Primary held-out comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
8.3
Stress forecast and delay grid . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
8.4
Evidence boundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9
Discussion
9
9.1
What the evidence supports . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
9.2
Relation to prior work and program context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.3
Threats to validity and limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.4
Implications and next tests
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
9.5
Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
10 Reproducibility
11
10.1 Environment and commands
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.2 Evidence file map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
10.3 Claims, data attribution and boundaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5

## Page 7

5
Abstract
Context. Rooftop solar, batteries and flexible cooling loads make buildings individually responsive, yet a shared
feeder couples their decisions. When buildings coordinate through a common forecast, they may lower a coincident
peak or, if the shared signal is stale or wrong, amplify it. Distinguishing these cases matters for whether coordination
deserves trust under real communication limits.
Approach.
We build a deterministic paired stress test on two buildings from the pinned CityLearn v3.8.4
citylearn_challenge_2021 scenario, split into four chronological 8,760-hour weather-year blocks with Year 0 for
development and Years 1-3 held out. A local controller, a threshold rule and a central model-predictive controller
(MPC) receive identical battery, cooling-service and feeder bounds. Coordinating controllers share a 24-hour forecast
perturbed by scaled raw CityLearn temperature-prediction error and by message delay that holds a stale anchor-hour
forecast. Nine scenarios crossed with four years and three policies yield 108 runs.
Findings. In the primary setting (raw error, no delay), MPC lowers mean annual peak demand to 180.9 kW from
193.6 kW for local control and 227.4 kW for the rule, and lowers mean energy cost to 76,878 EUR from 79,116 EUR,
while curtailing 0.32% of annual cooling thermal demand on average. The ranking reverses under stress: with error
scale 1.0 and 6 h delay, MPC peak is +14.0 kW above local in all three held-out years; with error scale 2.0 and zero
delay it is +16.6 kW above local. All 108 runs satisfy hourly energy balance (maximum residual 2.84e-14), with
zero comfort-bound violations and zero clipped actions.
Scope. This is one two-building CityLearn scenario with a fixed synthetic tariff, discrete battery levels and a cooling-
service bound (at least 95% of baseline hourly cooling thermal demand served), not an indoor-temperature model.
The three held-out years are deterministic weather blocks, not a population sample. Forecast error and delay are
explicit stress mechanics, not empirical forecast performance. No district, deployment or real smart-meter claim is
made.
Outlook.
The result motivates forecast-reliability and staleness gates for coordinated demand response, paired
field tests with independently metered feeders, and multi-building extensions that separate shared-signal error from
physical coupling.
Keywords: community energy; demand response; battery storage; model predictive control; forecast error; paired
simulation; reproducibility
6
Introduction
Distribution feeders are sized for coincident demand, not for the average annual load of a single building. Behind-the-
meter batteries, heat pumps, electric water heating and flexible cooling can shift individual loads, and a coordinator
that observes a common forecast can schedule those resources jointly. The same coordination introduces a new failure
mode: if every building acts on the same biased or stale forecast, their responses can synchronize and create a peak
that independent local control would not have produced.
This paper asks when cooperating buildings create a new peak. The question belongs to the broader Active
Inference Institute GNN program, which develops reproducible paired-world studies and asks which local signals
improve decisions under explicit information and resource bounds. Here the domain, infrastructure, has a concrete
public anchor: the CityLearn environment provides shared building, weather, tariff and storage schemas for demand-
response research [CityLearn contributors, 2024], and recent work formulates active inference for energy control and
planning in smart buildings and communities [Nazemi et al., 2025]. The present study does not fit either system to
a real district; it uses pinned CityLearn data to construct a controlled stress test with explicit gates.
Research questions. (1) Under a common 24-hour forecast with raw signal error and no delay, does a joint model-
predictive controller reduce held-out annual peak demand and energy cost relative to local and rule-based controls
under identical feasible bounds? (2) Does the ranking reverse when shared forecasts carry amplified error or stale
message delay? (3) Do energy balance, cooling-service comfort, action feasibility and year-disjoint evaluation hold
at every run?
Contributions. First, we release a deterministic two-building energy model using pinned CityLearn v3.8.4 chal-
lenge files, four chronological weather-year blocks and a fixed tariff, with every energy-balance term recorded per
hour. Second, we define a paired three-controller comparison (local, rule, MPC) in which coordinating policies receive
the same forecast object and all policies share the same discrete battery levels and curtailment bound. Third, we
map a forecast-error by message-delay grid and report a stress setting in which coordination raises the coincident
6

## Page 8

peak, directly exercising the release boundary. Fourth, we provide a reproducibility receipt with a deterministic
replay of all evidence files, unit tests for accounting and policy isolation, and a scope boundary that keeps simulated
findings separate from district claims.
6.1
Relation to prior work
CityLearn standardizes building energy management scenarios and has become a common interface for comparing
controllers [CityLearn contributors, 2024]. Our study uses its raw challenge-2021 weather, load, PV and schema
files as a fixed data substrate, but deliberately strips away reinforcement learning and online training: all controllers
are explicit deterministic rules or a bounded dynamic program. The active-inference energy literature motivates
reasoning about building and community control under uncertainty [Nazemi et al., 2025]; we treat forecast error and
staleness as controlled mechanical perturbations rather than inferred beliefs, which keeps the comparison auditable.
Our design follows simulation-study and preregistration practice: fixed data versions, explicit estimands, held-out
years and all run records retained [Morris et al., 2019, Nosek et al., 2018]. Data provenance and software citation
are recorded through the pinned source manifest and repository revision [Wilkinson et al., 2016, Smith et al., 2016].
The study is also registered within the program’s GNN and active-inference ontology vocabulary [Friedman, 2026b,
Active Inference Institute, 2023, Friedman, 2026a], while the scientific checks remain in executable Python rather
than the notation graph.
6.2
Design at a glance
The study design is summarized in fig. 1.
Element
Choice
Data
CityLearn v3.8.4, citylearn_challenge_2021; two
buildings, five pinned raw files
Unit of evaluation
Weather-year block; Year 0 development, Years 1-3 held
out
Controllers
local, rule, mpc with identical battery and
cooling-service bounds
Shared signal
24-hour forecast with error scale 0 / 1 / 2 and
persistence delay 0 / 6 / 12 h
Primary outcomes
Mean annual peak kW, energy cost EUR, discomfort
fraction, hours above 120 kW
Gate checks
Hourly energy balance, 95% hourly cooling-service
bound, zero clipped actions
The remainder of the paper describes the data and model (Section 2), reports the primary and stress results (Section
3), discusses validity boundaries and next tests (Section 4), and records the reproduction protocol and claim register
(Section 5).
7
Methods
7.1
Data and year-disjoint split
The study pins five raw files from CityLearn v3.8.4 (46af9a2979ce4b5216cd19f71d290eb07456c6ef) citylearn_
challenge_2021: weather.csv, Building_1.csv, Building_2.csv, schema.json and the MIT LICENSE. Files and
SHA-256 digests are recorded in data/source.json. The weather records contain four chronological 8,760-hour
year blocks with distinct normalized hashes; Year 0 is used only for development and Years 1-3 are held out for all
reported results.
7.2
Energy model and feasibility gates
For each building and hour, non-shiftable load, domestic hot-water electric load and heating electric load form the
base electric demand. Cooling electric demand uses CityLearn’s Carnot cooling coeﬀicient of performance derived
7

## Page 9

from outdoor and target temperatures. Photovoltaic output follows the per-kW solar profile scaled by 120 kW for
Building 1; Building 2 has no PV. Batteries use five grid-aligned charge levels per building with capacities 140
kWh (75 kW) and 80 kWh (40 kW) and a round-trip eﬀiciency of 0.9. A central battery bus action is clamped to
feasible transitions; every grid import, PV spill, battery spill and charge/discharge term is tracked by an independent
energy-accounting function.
In symbols, at each building-hour the evaluator requires
𝐸base + 𝐸cool + 𝑢charge + 𝐸spill = 𝐸grid + 𝐸PV + 𝑢discharge,
with lossy one-way eﬀiciency 𝜂=
√
0.9. Cooling service must meet at least 95% of baseline cooling thermal demand
in each hour (curtailment at most 5%); discomfort is the annual unserved thermal fraction. A clipped battery action
is a gate failure rather than a silent correction.
7.3
Forecast-error and delay stress mechanics
The shared forecast is derived from CityLearn’s raw one-step temperature-prediction field relative to true outdoor
temperature, clipped to a bounded range and scaled by 0 for a perfect forecast, 1 for the raw error or 2 for an
amplified error. Delay 0 uses the target-hour forecast; delays of 6 or 12 hours hold an anchor-hour value from the
past across the whole horizon. All coordinating controllers receive the same forecast object for a given scenario and
time.
7.4
Controllers and paired comparison
The three controllers share the same feasible battery and cooling-service bounds:
• Local: each building uses only its own current net load, PV, state of charge and current tariff.
• Rule: each building applies a threshold battery response to the current tariff and the common horizon forecast,
including the 120 kW feeder-limit signal.
• MPC: a central 24-hour joint battery dynamic program on the common forecast, followed by hourly bounded
cooling-service curtailment enumeration.
The scenario grid crosses error scales 0, 1, 2 with delays 0, 6, 12 hours (nine scenarios), four years and three policies
for 108 deterministic runs. The primary scenario is raw error with zero delay. Outcomes are annual peak grid import,
energy cost under the fixed 24-hour tariff, discomfort fraction and hours above the 120 kW feeder stress level.
7.5
Reproduction and validation pipeline
Evidence generation is deterministic and uses only the Python standard library. The committed protocol, energy-
balance checks, world results, analysis, report and trace files are verified byte-for-byte by sh run.sh verify. The
manuscript is built through a pinned Template rendering checkout: sh run.sh paper verifies committed evidence,
rebuilds the registered figures and data summary, renders PDF and self-contained HTML, runs the Template vali-
dation checks and emits a portable offline HTML edition with a page/figure/digest receipt.
8
Results
8.1
Gate verification
All 108 runs (nine forecast/delay scenarios, four weather-year blocks and three policies) close the hourly energy
balance. The maximum balance residual is 2.84e-14; comfort-bound violations and clipped battery actions are
both 0. The four chronological year blocks have distinct normalized hashes, and Years 1, 2 and 3 are the held-out
evaluation years fig. 4.
8.2
Primary held-out comparison
In the primary scenario (raw forecast error, zero delay), the central MPC lowers mean annual peak demand to
180.9 kW, compared with 193.6 kW for local control and 227.4 kW for the threshold rule fig. 2. The paired mean
difference for MPC minus local is -12.72 kW across the three held-out years, and MPC peak is lower than local in
8

## Page 10

every held-out year. MPC also reduces mean annual energy cost to 76878.4 EUR from 79116 EUR for local control,
a paired difference of -2237.6 EUR, while rule-based control slightly raises mean cost.
MPC achieves this reduction with small cooling-service curtailment: mean annual discomfort fraction is 0.0032
(about 0.32% of baseline cooling thermal demand), and the mean number of hours above the 120 kW feeder level
falls from 985 under local control to 553.3 under MPC. Rule-based control raises both mean peak and hours above
the feeder limit relative to local control in this configuration.
Table 1: Primary held-out comparison across three weather years.
Metric (primary scenario)
Local
Rule
MPC
MPC minus local
Mean annual peak (kW)
193.6
227.4
180.9
-12.72
Mean annual energy cost (EUR)
79116
79171.4
76878.4
-2237.6
Mean discomfort fraction
0.0
0.0
0.0032
0.0032
Mean hours above 120 kW
985
1237.3
553.3
-431.7
8.3
Stress forecast and delay grid
The ranking is not robust to shared-signal degradation. Across the nine scenarios, MPC peak is higher than local
peak in all three held-out years in four settings: perfect forecast with 6 h delay (+6.37 kW), raw error with 6 h
delay (+14.0 kW), amplified error with zero delay (+16.61 kW), and amplified error with 6 h delay (+3.12 kW). In
the amplified-error, 12 h delay setting MPC exceeds local in one held-out year.
Table 2: Stress settings where coordinated MPC exceeds local peak in at least one held-out year.
Scenario
Error scale
Delay (h)
MPC minus local peak
(kW)
Years MPC peak
higher
error0.0-
delay06
0.0
6
6.37
1, 2, 3
error1.0-
delay06
1.0
6
14.0
1, 2, 3
error2.0-
delay00
2.0
0
16.61
1, 2, 3
error2.0-
delay06
2.0
6
3.12
1, 2, 3
error2.0-
delay12
2.0
12
2.96
3
fig. 3 displays the full grid. The result directly answers the motivating release-boundary question: coordination under
a shared forecast can create a new peak relative to local control, even though the same controller lowers the peak
under the primary scenario. Perfect forecast with no delay produces the largest MPC peak reduction (-19.28 kW),
showing that forecast quality matters independently of the controller formulation.
8.4
Evidence boundary
These results describe a deterministic two-building model with a fixed tariff, discrete battery levels and a cooling-
service comfort bound. The held-out years are deterministic weather blocks, not independent population samples, and
the forecast-error and persistence-delay operators are stress mechanics rather than empirical forecast distributions.
The evidence supports the internal claim that shared-signal quality can reverse the peak ranking in this model; it
does not establish district-scale performance, deployment benefit or physical indoor-temperature comfort.
9
Discussion
9.1
What the evidence supports
In the primary scenario, a 24-hour joint battery schedule with bounded cooling-service curtailment reduces mean
annual peak demand and energy cost relative to local control over three held-out weather years, while satisfying every
9

## Page 11

accounting and comfort gate. The result is not a general endorsement of coordination: the same stress grid shows
that a shared forecast with 6 hours of staleness or amplified error can make coordinated MPC raise the coincident
peak above local control in all three held-out years. Under perfect forecast and zero delay the reduction is largest,
and under amplified error with no delay the peak ranking still reverses, separating the effects of forecast bias from
communication delay.
The mechanism is visible in the controller structure. Local control reacts to its own state and current tariff; rule-
based control reacts to the forecast and feeder signal with a threshold and raises peak in the primary configuration.
MPC optimizes a joint 24-hour trajectory on the common forecast, so a shared forecast error moves both buildings’
plans in the same direction. When the forecast is stale, the central plan can charge or discharge in anticipation of a
load shape that no longer matches the realized weather, producing simultaneous grid import. This is a coordination
failure rather than an accounting error: all energy balances close and no action is clipped.
9.2
Relation to prior work and program context
The study sits between building-level control, which treats each building’s forecast and storage as separate, and
community-level coordination, which introduces shared information and shared feasibility limits [CityLearn contrib-
utors, 2024, Nazemi et al., 2025]. Our contribution is not a new optimizer; it is a controlled paired comparison with
explicit gates, pinned data and a stress operator that tests both directions of the coordination claim. This follows
simulation-study practice that reports all runs, includes negative outcomes and defines the unit of analysis before
estimation [Morris et al., 2019, Nosek et al., 2018]. It also complements the Active Inference Institute’s broader repro-
ducible research program, whose notation and formal metadata bind the study record without replacing executable
verification [Friedman, 2026b, Active Inference Institute, 2023, Friedman, 2026a].
9.3
Threats to validity and limitations
• External validity. One CityLearn 2021 two-building scenario, one fixed tariff and one discrete battery model
cannot support district-level or deployment claims.
Real feeders include heterogeneous buildings, network
constraints, tariffs and occupant behavior.
• Construct validity. Cooling comfort is modeled as a hard hourly service bound (at least 95% of baseline
cooling thermal demand) rather than indoor temperature dynamics. Discomfort is therefore a service shortfall,
not a thermal comfort measurement.
• Forecast and delay model. Error scales and persistence delays are explicit stress mechanics derived from the
raw CityLearn temperature-prediction field; they are not calibrated forecast distributions or network delays.
• Statistical scope. The three held-out years are deterministic weather blocks. Results are descriptive paired
differences across weather years, not a population estimate with sampling uncertainty.
• Controller scope. The MPC uses a finite discrete battery representation and a 24-hour horizon with zero
terminal value. Better continuous optimization, longer horizons or terminal-value assumptions could change
magnitudes, though the stress reversal arises from shared-signal quality rather than numerical tolerance.
9.4
Implications and next tests
For coordinated demand response, the result argues for treating forecast reliability and signal staleness as explicit
operating conditions rather than assumptions. A deployment gate should test whether coordinated peak remains
below local peak under realistic forecast error and communication delay, and should log shared inputs so that
correlated responses can be audited.
Next tests should (1) expand to a multi-building feeder with heterogeneous storage and PV; (2) compare local, rule,
MPC and active-inference controllers under equal forecast and compute budgets; (3) calibrate forecast error on held-
out real weather years; and (4) link the energy feeder to transit depot charging and other coupled infrastructure
in a shared-clock co-simulation. The coupled-city extension is the natural next step, because the same stale-signal
mechanism can propagate between service and energy systems.
9.5
Conclusion
A deterministic two-building stress test on pinned CityLearn data shows that joint MPC can lower held-out annual
peak demand and energy cost under a raw shared forecast, but that shared forecast error and delay can reverse the
ranking and create a new peak. The release boundary is therefore not hypothetical: coordinated building control
10

## Page 12

needs explicit forecast-quality and staleness conditions, paired evaluation and local accounting receipts before district
claims are warranted.
10
Reproducibility
10.1
Environment and commands
Use Python 3.14 or 3.15 from the repository root and run the checks under both interpreters:
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh verify
PYTHON=python3.15 sh run.sh evidence
sh run.sh check runs the 28 pilot unit tests and the publication metadata checks. sh run.sh verify verifies the
evidence manifest and deterministically replays all six evidence files in a temporary directory, requiring byte-for-
byte equality. sh run.sh evidence performs fast committed-evidence and data-source digest verification without
rewriting evidence.
The manuscript build is invoked as sh run.sh paper with TEMPLATE_ROOT pointing at the
pinned Template checkout whose Git tree is 30248e8722ff73227b3c090829a57e913ef517f6; the wrapper checks
the renderer tree, verifies evidence, regenerates data/measurements.json and figures, runs the Template render and
validation stages, and writes the offline edition and receipt.
10.2
Evidence file map
Table 3: Evidence map from reported claims to local records and scope.
File
Role
Scope
data/source.json
CityLearn source manifest with
URLs, tag, commit and raw file
SHA-256 digests
Pinned CityLearn v3.8.4
challenge-2021 files
evidence/protocol.json
Data, tariff, model, forecast, policy
and gate definitions
Fixed study protocol
evidence/energy-balance-
checks.json
Per-run balance residuals, comfort
and clipping checks
108 deterministic runs
evidence/world-results.json
Full policy-year outcomes
108 deterministic runs
evidence/analysis.json
Primary and stress summaries,
pairwise contrasts, gate checks
All reported results
evidence/sample-traces.json
24-hour documentation traces for
three policies
One primary day in one held-out
year
evidence/report.md
Human-readable generated tables
and interpretation boundary
Supporting summary
evidence/manifest.json
SHA-256 digests of evidence and
study code files
Committed evidence identity
The local pilot receipt is verification.json (schema gnn-research-study-verification/v1), with its original
test log, study log, replay log and test index under verification/. The paper receipt is paper/receipt.json;
it records page count, figure count, offline HTML digest, PDF digest, source revision, release status and evidence
manifest digest. The tracked manuscript artifacts are paper/gnn-domain-community-energy.pdf and .html.
10.3
Claims, data attribution and boundaries
The raw CityLearn files are preserved byte-for-byte under data/citylearn_v3.8.4_challenge_2021/ with the MIT
license and source digests. Every numerical statement in the manuscript traces to data/measurements.json, which
is generated deterministically by scripts/register.py from the committed evidence files; the Template evidence
registry validates strict numeric claims and figure references against these records. docs/claims.md summarizes the
claim-to-evidence map. Software and data provenance follow citation and FAIR-data practice [Smith et al., 2016,
Wilkinson et al., 2016].
11

## Page 13

This is a public research preprint: the version DOI is 10.5281/zenodo.25580517, the concept DOI is 10.5281/zen-
odo.25579646, the source release is v2026.12.23.2, and no peer review is implied. The historical local pilot receipt
in verification.json records the pilot state before publication preparation; the current repository receipt is re-
generated from the same committed evidence and code during the manuscript build. All findings remain bounded
by the synthetic two-building scenario, fixed tariff, discrete battery model, cooling-service comfort definition and
deterministic held-out weather blocks described in the review and promotion-gate disposition in docs/review.md.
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
