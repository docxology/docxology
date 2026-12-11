Active Computeference: Bayesian Generative Models of the Computer Stack
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute ORCID: 0000-0001-6232-9096
Abstract
A completion reported by a CPU, storage device or network service answers a question about a particular interface. To use
that event in Bayesian inference, the observation contract must specify which operation completed, which trials were eligible
and how the returned evidence was coded. Active Computeference links those contracts to executable Generalized Notation
Notation (GNN) models in 30 bundles spanning hardware, operating systems, runtimes and services.
The stack and model diagrams connect native interface routes to GNN identifiers, literal and compiled arrays, named axes
and model relations. Exact entry rules expose the large operators, and the matrix register exposes the stored values by
model. The 2 joint specifications encode distinct dependence structures. The selected product has 60 Beta-prior Bernoulli
rate coordinates and 120 supplied observation slots. Integrating out each rate shared across indices 0 and 1 gives a dependent
pair of observations at that coordinate. The finite latent regime in the second specification can couple distinct components.
We compare production responses against independent mathematical references for stated inputs, including missing obser-
vations, structural zeros and positive mass near the limits of floating-point representation. The witness recorded 496 calls,
with 393 completed results and 103 expected refusals. It checked 5,071 scalar entries against independent references. Every
executable source passed the comparisons for its declared valid cases. In the earlier dedicated-VM assessment on execution
source 9833e9a7e6c3 and boot 6bea6c0a, 30/30 profiles and 5/5 cross-layer compositions met the qualification criteria. In
the transport task, a forecast fitted to 400 positive retransmission indicators among 576 completed connections predicted a
probability of 0.69377. Across newly instantiated held-out topologies, 419 of 576 connections were positive and the largest
topology-rate error was 0.08748. The numerical comparisons assess the implemented probability laws. The operational
qualification concerns the admitted virtual and emulated targets, workloads and observation rules.
Manuscript and atlas:10.5281/zenodo.25071359. Curated software:10.5281/zenodo.25071355.
Open the model atlas index.
Active Computeference Bayesian models of the computer stack
Stack overview
ACTIVE_COMPUTEFERENCE  /  GRAPHICAL ABSTRACT 01
How the computing stack connects
Trace native routes to 30 GNNs and their rate coordinates. Red N1/N2 trace DNS and time.
CPU VA → MMU → RAM C3+C5 Device → IOMMU → RAM F1/2+F3 Kernel → VFS → NVMe D1+D2
Database / key-value store
SQL / transactions / get-put
S11 / S12
Consensus
Raft / log
S13
Observer
spans / metrics
S14
PROGRAM / EXECUTION CONTRACT VIEWS
Compiler / ABI
source / IR / code
S01
Managed runtime
JVM / GC / JIT / FFI
S02
WebAssembly
memory / host calls
S03
Container / orchestration
optional: shared kernel
S16
Virtual machine / replay
optional: KVM / vCPU / devices
S15 / H08
Kernel / process state
process VA / fd / scheduling
H09 / H10 / H11 / H14
VFS / filesystem
namespace / page cache / fsync
H12
CPU / COHERENCE VIEWS
Architectural state
PC / registers / CSRs / traps
H01 / H02
Cores / microarchitecture
retire / ROB / prediction
H03
Caches / coherence
data / ownership / ordering
H04
CPU MMU / TLB
VA → PA / page-table walks
H11
RAM / physical pages
page tables / page cache
CPU data / device buffers
H04 / H07 / H11
Device DMA / IOMMU
IOVA → buffer PA if mapped
H07Firmware / boot H05
DNS / time services
queries / cache / NTP
S08
HTTP / service API
H1-2: TLS or clear; H3: QUIC
S10
TLS 1.3
records
S09
QUIC
TLS inside
S07
TCP
stream / ACK
S06
UDP
datagrams
S06
IP / forwarding / routes
datagrams / next hop
S05
Ethernet / physical link
frames / Tx / Rx
S04
NIC / driver queues
MMIO / buffers / completion
H06 / H07
NVMe / block device
read / write / flush
H06 / H13
C1
C2
A1 A2
G6 G7
H3
G8
G9
F3
G1 G2
A4
C4
C5
C3
D1
G4 G5
C6
F1
A6
F2
G3
B1
A3
B2
A5
N1
A7
H1
D2
N2
E1
E2
H2
NATIVE ROUTES   ↔ request and return   ·   → one way   ·   dashes: optional   ·   dots: control or telemetry
A1–7 Services · ABI/syscalls · VM/OCI · HTTP · sockets B1–2 Kernel maps/faults · RAM-backed page cache
C1–6 Retire · load/store · VA/PA · coherence · dispatch D1–2 VFS file operations · NVMe block I/O / status
E1–2 CPU→NIC/NVMe: MMIO doorbells/status F1–3 NIC / NVMe DMA · IOVA / physical buffers
G1–5 H1/2→TLS→TCP or clear→TCP · H3→QUIC→UDP G6–9 TCP/UDP→IP→Ethernet→NIC: packets/frames/queues
H1–3 Boot handoff · IRQ or poll · spans / metrics N1–2 DNS→TCP/UDP · NTP→UDP
Boxed codes mark ports. White gaps mark crossings. Channels: ↑ observe | red dashes: boundary | ↓ actuate
CPU
C,H
↑ retire / trap / IRQ
↓ workload / affinity
RAM
B,C,F
↑ faults / residency
↓ map / allocate / pin
FS
D
↑ fsync / flush done
↓ write / flush
Net/IO
E-G,N
↑ Rx / completion
↓ Tx / doorbell
SELECTED GNN INDEX Profile → GNN  j:C  ·  first global rate j, local width C  ·  α,β each contain C ones
H01 → N010 00:1 H02 → N050 01:2 H03 → N051 03:2 H04 → N013 05:1 H05 → N040 06:1 H06 → N052 07:3
H07 → N053 10:4 H08 → N017 14:1 H09 → N054 15:2 H10 → N041 17:1 H11 → N055 18:2 H12 → N042 20:1
H13 → N056 21:2 H14 → N043 23:1 S01 → N057 24:8 S02 → N058 32:2 S03 → N059 34:5 S04 → N060 39:3
S05 → N028 42:1 S06 → N044 43:1 S07 → N061 44:4 S08 → N062 48:2 S09 → N032 50:1 S10 → N033 51:1
S11 → N045 52:1 S12 → N063 53:2 S13 → N046 55:1 S14 → N064 56:2 S15 → N047 58:1 S16 → N048 59:1
Figure 1: The map shows 36 source-declared interface routes. C3 and C5 connect CPU address translation to RAM. F1 or F2 followed
by F3 show device DMA through the IOMMU to mapped RAM. D1 and D2 connect kernel requests to filesystem and block I/O. Each
of the 30 profile rows gives an executable GNN ID, its first global rate coordinate and local width. Follow these keys into the exact-value
atlas.
2
Active Computeference Bayesian models of the computer stack
Computing Profiles, GNNs, and Matrix Axes
ACTIVE COMPUTEFERENCE / CONNECTED SOURCE MAP
From native interface to executable model
30 selected GNNs · 60 rates · 77 executable sources in the full catalog · 572 source/compiled cells
PROFILE / NATIVE INTERFACE GNN α,β  C RATE j / Pi Λ / c St Rq Dm Bt Rt
ρ = [1] Z
H01 ISA / assembly N010 1,1 ×1 0  1×60 1×2
H02 Alternative ISAs N050 1,1 ×2 1–2  2×60 2×2  ‹c›
H03 Microarchitecture / performance N051 1,1 ×2 3–4  2×60 2×2  ‹c›
H04 Cache coherence / memory order N013 1,1 ×1 5  1×60 1×2
H05 Firmware / boot / discovery N040 1,1 ×1 6  1×60 1×2
H06 Devices / buses / virtual I/O N052 1,1 ×3 7–9  3×60 3×2  ‹c›
H07 Interrupts / DMA / IOMMU N053 1,1 ×4 10–13  4×60 4×2  ‹c›
H08 Machine integration / replay N017 1,1 ×1 14  1×60 1×2
H09 System calls / process interfaces N054 1,1 ×2 15–16  2×60 2×2  ‹c›
H10* Scheduling / synchronization / time N041 1,1 ×1 17  1×60 1×2
H11 Virtual memory / protection N055 1,1 ×2 18–19  2×60 2×2  ‹c›
H12 Filesystem / namespace / persistence N042 1,1 ×1 20  1×60 1×2
H13 Block storage / NVMe N056 1,1 ×2 21–22  2×60 2×2  ‹c›
H14 Kernel assurance / security boundary N043 1,1 ×1 23  1×60 1×2
S01 Compiler / language semantics N057 1,1 ×8 24–31  8×60 8×2  ‹c›
S02* Managed runtime / GC / JIT N058 1,1 ×2 32–33  2×60 2×2  ‹c›
S03 Portable execution / WebAssembly N059 1,1 ×5 34–38  5×60 5×2  ‹c›
S04 Network physical / link N060 1,1 ×3 39–41  3×60 3×2  ‹c›
S05 Internet / forwarding / routing N028 1,1 ×1 42  1×60 1×2
S06 TCP / UDP transport N044 1,1 ×1 43  1×60 1×2
S07 QUIC transport N061 1,1 ×4 44–47  4×60 4×2  ‹c›
S08 Naming / time services N062 1,1 ×2 48–49  2×60 2×2  ‹c›
S09 TLS / identity / security N032 1,1 ×1 50  1×60 1×2
S10 HTTP / service APIs N033 1,1 ×1 51  1×60 1×2
S11* Relational DB / query execution N045 1,1 ×1 52  1×60 1×2
S12 Key-value storage / caches N063 1,1 ×2 53–54  2×60 2×2  ‹c›
S13 Consensus / distributed consistency N046 1,1 ×1 55  1×60 1×2
S14 Observability / measurement N064 1,1 ×2 56–57  2×60 2×2  ‹c›
S15 VMs / hypervisors N047 1,1 ×1 58  1×60 1×2
S16 Containers / orchestration N048 1,1 ×1 59  1×60 1×2
α,β: each source literal is 1×C with C ones. Compiled arrays are scalars or ordered C-vectors. C is the local width.
Pi: put 1 at the row’s global rate j and 0 elsewhere. For that rate θ, Λ has row [1−θ, θ] in order [0,1].
‹c›: supplied context. Rails: storage, request, DMA, boot, retry. Gray arrows: prior. Red arrows: conditioning.
FIXED SELECTED PRODUCT · N067
joints/selected-two-slice.gnn.md
ρ = [1] → Z → θ(i) → Y(i), i = 1 : 30
Per rate: Beta(1,1) → 0 → Beta(1,2) → 1 → Beta(2,2).
77 variables / 76 edges; each θ persists across indices.
All 30 row models participate. See the two-observation diagram
for the full graph with fixed Z.
UNCERTAIN SHARED REGIME · N068
shared-regime.gnn.md ρ = (. 5, . 5) Z
H10  N006/N005
3/10 | 11/2
S02  N004/N003
4/9 | 12/1
S11  N002/N001
3/10 | 11/2
Prior α/β low1/9, high9/1; node line2=posterior.
q(Z low,high)=(0.000242365,0.999757635)
* Synthetic fixture; selected row models unchanged.
DNS CACHE HIT · S08 → N062 · WARM j=48, COLD j=49
P (2×60): ones at (0,48), (1,49); zeros elsewhere. α=β=[1,1].
Predictive [P(0), P(1)] in each context: [1/2, 1/2] → [2/3, 1/3] → [1/2, 1/2] after the supplied 0, then 1.
OTHER EXECUTABLE FAMILIES · N072, N075, N069, N065
The exact array appendix identifies every literal, axis and connection by its GNN ID.
Carry the same GNN ID onto the two-index plate. The appendix expands each compact rule into exact values or entries.
Figure 2: Each profile maps to an executable GNN and a block of global rate coordinates. The selector has one row per local rate and
one column per global rate. The likelihood has one row per rate and two outcome columns. The DNS example traces context order
through both matrices. The 22 dots mark distinct profile and composition-family pairs, grouping 34 recorded memberships that cover
29 of 30 obligations. The lower panels show the fixed product and the separate shared-regime law.
3
Active Computeference Bayesian models of the computer stack
Two Observation Indices and the Shared State
ACTIVE_COMPUTEFERENCE / TWO OBSERVATION INDICES
Two observations, one rate per coordinate
30 profiles · 60 static rates · every αj=βj=1 · authored Y0=060, Y1=160
ρ=[1] Z=selected N067 · selected GNN product · fixed regime
p(Θ,Y0,Y1|c) = ∏j [ Beta(θj;1,1) Bern(Y0j;θj) Bern(Y1j;θj) ]
Arrows · dotted from Z · gray α,β prior · dashed rate copy · red likelihood · black supplied c
Each row shows source N, width C and rates j. Panel A selects j. Panel B gives both red arrows.
PROFILE PRIOR INDEX 0 INDEX 1 c
CPU / RAM / MMU / protection 13 rates
H01 ISA
N010 1 00 α β θ0 Y0 θ1 Y1 —
H02 ISA alt.
N050 2 01–02 α β θ0 Y0 θ1 Y1 c
H03 CPU
N051 2 03–04 α β θ0 Y0 θ1 Y1 c
H04 Caches
N013 1 05 α β θ0 Y0 θ1 Y1 —
H11 MMU
N055 2 18–19 α β θ0 Y0 θ1 Y1 c
H14 Policy
N043 1 23 α β θ0 Y0 θ1 Y1 —
H07 DMA
N053 4 10–13 α β θ0 Y0 θ1 Y1 c
Boot, buses and integration 5 rates
H05 Boot
N040 1 06 α β θ0 Y0 θ1 Y1 —
H06 I/O bus
N052 3 07–09 α β θ0 Y0 θ1 Y1 c
H08 Machine
N017 1 14 α β θ0 Y0 θ1 Y1 —
OS, languages and runtimes 18 rates
H09 Syscalls
N054 2 15–16 α β θ0 Y0 θ1 Y1 c
H10 Sched.
N041 1 17 α β θ0 Y0 θ1 Y1 —
S01 Compiler
N057 8 24–31 α β θ0 Y0 θ1 Y1 c
S02 GC/JIT
N058 2 32–33 α β θ0 Y0 θ1 Y1 c
S03 Wasm
N059 5 34–38 α β θ0 Y0 θ1 Y1 c
PROFILE PRIOR INDEX 0 INDEX 1 c
Filesystem, storage and data 7 rates
H12 FS
N042 1 20 α β θ0 Y0 θ1 Y1 —
H13 NVMe
N056 2 21–22 α β θ0 Y0 θ1 Y1 c
S11 SQL
N045 1 52 α β θ0 Y0 θ1 Y1 —
S12 KV/cache
N063 2 53–54 α β θ0 Y0 θ1 Y1 c
S13 Raft
N046 1 55 α β θ0 Y0 θ1 Y1 —
Network, transport and services 15 rates
S04 NIC/link
N060 3 39–41 α β θ0 Y0 θ1 Y1 c
S05 IP route
N028 1 42 α β θ0 Y0 θ1 Y1 —
S06 TCP/UDP
N044 1 43 α β θ0 Y0 θ1 Y1 —
S07 QUIC
N061 4 44–47 α β θ0 Y0 θ1 Y1 c
S08 DNS hit
N062 2 48–49 α β θ0 Y0 θ1 Y1 c
S09 TLS
N032 1 50 α β θ0 Y0 θ1 Y1 —
S10 HTTP
N033 1 51 α β θ0 Y0 θ1 Y1 —
S14 Observe
N064 2 56–57 α β θ0 Y0 θ1 Y1 c
Virtual machines and containers 2 rates
S15 VM
N047 1 58 α β θ0 Y0 θ1 Y1 —
S16 OCI
N048 1 59 α β θ0 Y0 θ1 Y1 —
A · P0, P1 · RATE SELECTORS
P0=P1=I60 · 60×60 · slot r × rate j
P[r,j]=1 if r=j, 0 otherwise.
Each C×60 block takes the listed j rows.
B · Λ(Θ) · BERNOULLI LIKELIHOOD
Λ(Θ) · 60×2 · rate j × outcome 0, 1
Each C×2 block uses [1−θj, θj] per j.
Each pair 0,1 updates Beta(1,1) to Beta(2,2).
C · Σ · STATIC-RATE COVARIANCE
Prior 60×60: 1/12 if j=k, 0 otherwise.
After 0,1 60×60: 1/20 if j=k, 0 otherwise.
Copies 120×120: four I60/12 blocks, rank 60.
D · J AND T2 · PRIOR PREDICTIVE
J = 1/3  1/6
1/6  1/3
T2 = 2/3  1/3
1/3  2/3
2×2 each · Y0 rows, Y1 columns · order 0,1
Global J* and T* · 2^60×2^60 · m counts equal bits in row a and column b.
J*[a,b]=(1/3)^m(1/6)^(60−m)    T*[a,b]=(2/3)^m(1/3)^(60−m).
S08 DNS cache hit · N062 · j48 warm / j49 cold.
See the Derived T wo-Slice Matrix Register for exact finite entries and source axes.
Figure 3: The fixed N067 joint represents all 30 selected GNNs and 60 static rates at observation indices 0 and 1. Dotted paths
carry the regime, dashed paths copy the rates, red edges give the likelihood factors, and black edges carry supplied contexts. Panels A
through D give selector, likelihood, covariance, and predictive-table axes and entries. The exact-value atlas expands the finite matrices
and the coordinate register names every rate.
4
Active Computeference Bayesian models of the computer stack
Validation and Evidence
ACTIVE_COMPUTEFERENCE  /  GRAPHICAL ABSTRACT 04
Evidence for the modeled stack
Independent calculations, software coverage and VM qualification answer different questions.
NUMERICAL VALIDATION
393
completed calls
496
expected outcomes matched
5,071
scalar comparisons
73 invalid inputs and 30 semantic projections refused as expected. 5,194 rule and field checks.
FAMILY DOCS CALLS COMPLETED REFUSED
Beta-Bernoulli 48 288 240 48
Contextual Beta-Bernoulli 16 112 96 16
Discrete POMDP 2 6 6 0
Finite-regime joint 2 6 6 0
Gaussian mean 3 18 15 3
Hidden Markov model 3 18 15 3
Linear Gaussian state space 3 18 15 3
Semantic projection 30 30 0 30
SOFTWARE COVERAGE · fe4eb35a074e 96.1177%
34,339/35,726 statements and branches across 64 measured lanes
DEDICATED-VM QUALIFICATION · ONE BOOT
30/30
profiles qualified
5/5
compositions passed
Passed
whole-stack outcome
Assessor 4c2c3bf6 · Boot 6bea6c0a · Source 9833e9a7 · Virtual and emulated targets
S08 DNS CACHE HIT · ADMISSION AND A MISSING OBSERVATION
ADMIT A NATIVE RECORD
Controlled answer, positive TTL
and verified freshness.
SUPPLY AN EXAMPLE
Authored slots: [0, null] in warm
and cold contexts.
READ OUT THE MODEL
Each Beta(1,2), mean 1/3.
Completed fraction 0 or 1/2.
Sources: numerical validation / software audit / VM assessment • The S08 example uses authored slots.
Figure 4: Numerical checks compare mathematical calls against independent references. The coverage bar combines first-party
statement and branch coverage on the release software. The assessor cards report the earlier assessment on its original dedicated VM
boot. The S08 panel gives native record eligibility and a separate authored fixture. In either context, one zero and one missing slot
give a posterior mean of 1/3 and possible completed-slot hit fractions of 0 or 1/2.
5
Active Computeference Bayesian models of the computer stack
Contents
Active Computeference: Bayesian Generative Models of the Computer Stack 1
Abstract 1
Computing Profiles, GNNs, and Matrix Axes 3
T wo Observation Indices and the Shared State 4
V alidation and Evidence 5
1 Introduction 7
2 Methods 9
3 Results 19
4 Discussion 27
5 Conclusion 30
A Component Models of the Computer Stack 31
B Required Native Composition Obligations 54
C Derived T wo-Slice Matrix Register 55
References 56
6
Active Computeference Bayesian models of the computer stack
1 Introduction
A client sends a write to a storage service and receives a reply. The receiving transport can acknowledge bytes, the service
can return success, and a recovery read can find the expected contents after a crash. These events occur at different interfaces
and support different claims. A durability trial must link the acknowledged operation to its synchronization obligations,
a defined crash boundary and the recovered contents. The distinction follows the end-to-end argument and is concrete in
filesystem studies. Application update protocols depend on filesystem persistence properties, and bounded crash tests specify
workloads, crash points and recovery checks [Eddy, 2022, Saltzer et al., 1984, Pillai et al., 2014, Mohan et al., 2018].
This example poses a modeling question. Given a history of events at several computing interfaces, which event enters
a likelihood, and what additional evidence supports a claim about their composition? Active Computeference links each
selected probability law to its operational contract and observation rule. A reader can start at the interface route, identify
an admissible trial, locate the corresponding coordinate in the model and inspect the numerical and operational evidence for
the result.
1.1 What a computing layer exposes
System decomposition assigns responsibilities and hides design decisions behind interfaces. A compiler and an instruction-set
architecture expose different kinds of state even when they describe the same execution. Parnas’s criterion for modular
decomposition concerns the design information exposed across a boundary. Refinement concerns the relationship between
concrete and abstract behaviors. For example, CertiKOS assigns each kernel layer abstract state and primitives, then proves
contextual refinement under stated environment conditions. These ideas guide where to put an observation boundary and
which semantics govern its interpretation [Parnas, 1972, Abadi and Lamport, 1991, Gu et al., 2016].
Instruction-set semantics specify permitted architectural changes. Concurrent-memory models constrain allowable histories
of shared accesses. Relaxed virtual-memory models extend the scope to translation, synchronization and protection. A litmus
trial can estimate the frequency of a designated allowed outcome in an experiment. The reference semantics supplies the
separate rule that classifies outcomes as allowed or forbidden [Armstrong et al., 2019, Sewell et al., 2010, Pulte et al., 2018,
Simner et al., 2022].
The same physical memory can be reached through distinct interfaces. CPU translation relates a process virtual address
to a physical page under an access and permission context. DMA relates a device-visible address to an authorized buffer,
potentially through an IOMMU. Each path has its own ownership, ordering and completion rules. At the storage boundary,
a VFS operation can change cached data or metadata, a device can report command completion, and a recovery check can
establish persistence for the tested crash case. The architecture map identifies where those events can be attributed. A route
that joins two interfaces calls for a trial identity and matching handoff evidence. A probability relation requires its own
variables and law [Miller et al., 2024, Howells et al., 2024, The Linux Kernel development community, 2024a,b].
1.2 State-space models and the scope of a computing event
A computer can serve as a controller within a cyber-physical system or as the process being monitored and controlled. Hybrid
automata represent systems with both discrete switches and continuous flows. Queueing models describe job routing and
populations under assumptions about arrivals and service. Feedback models of server performance identify the measured
process, control input and timing of resource allocation. Each formalism names the state it retains and gives its own meaning
to the passage of time [Lee, 2008, Henzinger, 1996, Jackson, 1957, Hellerstein et al., 2004, Abdelzaher et al., 2002].
A dynamic Bayesian model assigns a law to the evolution of latent state and a likelihood to the observations. Filtering
updates a distribution over that state as records arrive. Models for control also specify which actions are available and how
they affect outcomes. Computational digital twins couple observations to a model of the evolving asset, and active inference
uses a generative model when reasoning about policies and preferences. These frameworks clarify the scope of the models
evaluated here. The selected whole-stack product represents uncertainty about event rates for two observation indices. The
separately executable state-space and planning families supply their own transition, observation and, where specified, action
laws [Kalman, 1960, Särkkä and Svensson, 2023, Kapteyn et al., 2021, Parr et al., 2022].
Statistical models of computing systems have addressed several parts of this problem. Magpie used an event schema to
reconstruct individual requests across kernel, middleware and application instrumentation [Barham et al., 2004]. Cohen and
colleagues related system metrics to service-level objectives with tree-augmented Bayesian networks learned from instrumen-
tation data [Cohen et al., 2004]. Layered queueing models represent how a software server holds resources while it calls
lower layers [Rolia and Sevcik, 1995]. Sedlak and colleagues applied active inference to the coordination of heterogeneous
edge devices and to stream processing against service-level objectives, and a recent preprint uses expected free energy for
service routing [Sedlak et al., 2024, 2025, Wang et al., 2026]. Active Computeference asks a complementary question. Given
a specified machine event and a source-authored model, can a reader recover which trials enter the likelihood, which array
coordinate the evaluator uses and which recorded test supports the resulting claim? The controlled categorical examples here
score hypothetical policies. The native experiments assess prespecified workloads and drive no actuator.
Two native histories can yield the same event value while differing in facts that matter to subsequent behavior. Two DNS cache
hits can leave different remaining record lifetimes. Preserving a Markov law under aggregation requires additional conditions
even for finite chains. In linear realization theory, Kalman identified the observable and controllable part represented by
input-output relations. Structural identifiability further asks which internal parameter or coupling can be distinguished by
a given input-output experiment. These results motivate documenting what the event coding preserves. Here the selected
7
Active Computeference Bayesian models of the computer stack
queries estimate declared event rates under supplied contexts. Reconstructing discarded cache, scheduler or memory state
would require its own observations and dynamics [Buchholz, 1994, Kalman, 1963, Bellman and Åström, 1970].
1.3 From interface events to Bayesian queries
An operational trace records what the workload did. An observation contract specifies the trial population, the identity
needed to attribute an event, the outcome coding and the handling of unavailable evidence. The executable probability
law assigns probabilities to the outcomes that reach it. In input/output automata, matching actions give an interface
composition a precise meaning. In a factor graph, a factor specifies a separate claim about a function of its incident variables.
A route identifier and a probability edge therefore answer different questions about the same study [Lynch and Tuttle, 1989,
Kschischang et al., 2001, Koller and Friedman, 2009].
Attribution across interfaces depends on record identity and order. Trace Context standardizes the propagation of request
identifiers. Lamport’s event ordering and the happened-before join in Pivot Tracing illustrate how recorded cross-component
relations can support a query over distributed events. Lineage supports reasoning about which events contributed to an
outcome. The observation contract still specifies which terminal record completes the trial and which groups determine the
study’s target population. These choices matter when instrument coverage or sampling conditions vary [W3C Distributed
Tracing Working Group, 2021, Lamport, 1978, Mace et al., 2015, Alvaro et al., 2015, Hoefler and Belli, 2015].
Consider the S08 DNS cache-hit query used across the graphical abstracts. Its trial is an attributed resolver query that
returns the controlled answer with eligible freshness evidence. Zero upstream queries code an eligible hit as event one. One
upstream query codes an eligible miss as event zero. The warm and cold labels select different Bernoulli parameters. An
ambiguous retry count or unavailable freshness leaves the observation unresolved. A serve-stale resolver can return an expired
answer with a positive response TTL, so the contract compares the age on the origin clock with the origin lifetime [Lawrence
et al., 2020]. The event map and the rule for unresolved observations matter directly to the likelihood. The model files expose
both the trial eligibility criteria and the order in which the supplied contexts select coordinates [Mockapetris, 1987, Rubin,
1976, Heitjan and Rubin, 1991].
1.4 Reading an executable matrix
An array in this study has a model identity, an ordered axis for each dimension and an operation that consumes it. The literal
array preserves how the GNN records the values. The compiled array preserves the values and positions used by the evaluator
after a declared scalar extraction, reshape or permutation. A derived array such as a selector, covariance or predictive table
then has a separate definition that explains how each cell is obtained. Exact values have to be read together with those roles.
For example, Rabiner’s HMM notation calls the transition array𝐴 and the emission array𝐵. The HMM GNN here uses𝐵
for transitions and 𝐴 for emissions. A source entry𝐵[next,previous] and its compiled entry𝐵[previous,next] describe the
same conditional after the adapter transposes the axes [Active Inference Institute, 2026, Rabiner, 1989].
For S08, N062 identifies the selected context-indexed source. Its two Beta shape literals are both1 × 2 rows with entries
(1, 1). The compiled vectors use the context order warm, cold. Global indices 48 and 49, counted from zero, carry those
same contexts into the selected product. A local selector has shape2 × 60. Its first row has a single one at column 48 and its
second row has a single one at column 49, with zeros in all other columns. Each selected rate𝜃𝑗 contributes the likelihood
row (1 − 𝜃 𝑗, 𝜃𝑗) in outcome order (0, 1). This row is an exact function of the rate. Its posterior-predictive values can be
computed by integrating over the posterior for that rate.
The distinction between a probability law and a displayed number also matters for floating point. A structural zero describes
impossible support under the admitted law. A positive probability can lie below the available numeric range even when log-
odds remain representable. The mathematical comparisons track support and projection availability as separate properties,
so a reader can distinguish an exact zero from an unavailable rounded value [Goldberg, 1991].
1.5 Executable component laws and two forms of composition
The 15 scalar and 15 contextual Beta-Bernoulli queries provide 60 rate coordinates. A supplied label selects the corresponding
coordinate of a contextual model. In the fixed joint product, each coordinate has one prior and two likelihood factors with
a shared rate. The two observations are independent conditional on that rate, while integrating it out induces dependence
within the pair. The product independently parameterizes different coordinates. The second joint demonstrates another
mechanism. Its unobserved finite regime can induce dependence across selected members after the regime is integrated out.
These are explicit alternatives in how probability laws share variables. A typed native handoff still carries the separate
operational meaning documented for its route [Kschischang et al., 2001, Ghahramani and Jordan, 1997].
The supplied pair (0, 1) updates a coordinate from Beta(1, 1) through Beta(1, 2) to Beta(2, 2). These are updates to belief
about a single persistent rate. For two outcomes under the prior, the2 × 2 joint table has 1/3 in its matching-outcome
cells and 1/6 elsewhere. Row normalization gives2/3 and 1/3 in the corresponding cells of the pair conditional. For a third
observation after the pair(0, 1), the posterior Beta(2, 2) assigns probability 1/2 to outcome one. Using the final outcome
alone would carry forward2/3. The full two-index tables remain exact products of the small per-coordinate factors. This
use of structure is analogous to factoring local conditional laws in dynamic Bayesian networks, whose transition factors have
their own temporal meanings and, in a controlled model, action dependence [Boutilier et al., 2000].
The Active Inference Language Model similarly connects explicit discrete models through typed channels across linguistic
levels. Active Computeference assigns its interfaces and observations to machine operations, from processor and memory
8
Active Computeference Bayesian models of the computer stack
behavior through kernel and runtime services. Its source register makes dependencies inspectable by naming the variables,
factors and composition each connection belongs to [Friedman, 2026a].
Smékal and Friedman introduced Generalized Notation Notation to connect textual, graphical and executable representations
of a generative model [Smékal and Friedman, 2023]. The notation is unrelated to graph neural networks. This study adds a
contract for selecting machine events and for auditing the arrays consumed by a particular evaluator. The release uses the
GNN v6.0.0 Markdown parser subset [Active Inference Institute, 2026]. Earlier evidence retains its original parser pin.
1.6 Research questions and evidence
The study asks three questions.Can a reader recover the exact calculation? The catalog links each admitted GNN to
its source literals, compiled axes, operator entries and independent comparison.Where does dependence enter? The joint
specifications identify every shared variable and the two-index diagram relates each likelihood row to its source coordinate.
Which claims does the evidence support? Mathematical references test evaluations on stated inputs. Dedicated-VM
experiments exercise operational workloads under separate admission and assessment rules. The numerical record makes a
calculation reproducible, while the trial design determines the population and conditions to which its empirical interpretation
applies [Sandve et al., 2013, Gelman et al., 2020].
Transport illustrates the importance of choosing the observation unit. Padhye and colleagues model steady-state throughput
of a saturated TCP sender as a function of loss and round-trip time. The assessment here forecasts whether a completed
connection exhibits a positive retransmission event under a specified topology and workload. Fit topologies determine the
forecast. Separate groups support validation and held-out evaluation. Connection-level scores and the largest group-rate
error answer complementary questions. Connections in a topology share operating conditions, so evidence about unseen
topologies depends on the group design and its stated scope [Padhye et al., 1998, Gneiting et al., 2007, Gneiting and Raftery,
2007, Hurlbert, 1984, Roberts et al., 2017].
Follow a native route in Figure1 and look up the profile and GNN identifier in Figure2. Figure3 uses the same identifier and
rate coordinates to show the dimensions, entries and connections at both indices. Figure4 identifies the evidence supporting
the mathematical and operational findings. AppendixC gives the exact entries and axes of the selected joint operators.
2 Methods
2.1 Source-specified computations and the roles of evidence
This is a source-admission and mathematical-computation study with separately scoped native-evidence audit and dedicated-
VM checks. The mathematical inputs are authored fixtures. They are not measurements collected from a physical system.
We enumerate the declared GNN portfolio, admit models under Definition2.1 through the production loader or the explicit
joint frontend, execute the specified analytic computations, and compare retained responses with independent references.
Expected rejection controls, unsupported cases and unsuccessful comparisons remain in the same record as completed results.
Definition 2.1 (Admitted source model). An admitted source model consists of a GNN document, its exact paired sidecar,
a supported family adapter, declared parameter and observation axes, and the admitted numerical request. The source
document determines its numerical values. A sidecar describes interpretation and allowed mappings but cannot silently resize
an array or replace a parameter.
Five evidence classes remain separate: native operational semantics; source notation; observation projection and composition;
retained evidence and assessment; and execution custody. A file digest establishes byte identity. A passing test establishes the
tested predicate under its inputs. Neither establishes measurement authenticity, oracle independence or empirical adequacy.
The source inventory, exact inputs, producer responses and independent-reference results are retained together, following
reproducible-computation principles [Sandve et al., 2013, Peng, 2011, Pineau et al., 2021]. Artifact inspection and same-code
execution remain distinct from scientific replication [Association for Computing Machinery, 2020].
2.2 Component contracts and the selection of executable observation models
The parser is privately namespaced and pinned; its exact revision is recorded with each source-bound study. Parsing produces
variable declarations, dimensions, directed connections, time declarations and parameter literals. Fixed family adapters
validate the admitted topology and convert source arrays into the worker contract. Free-form documentary equations are not
evaluated as code. The joint frontend uses its own explicit, versioned extension and compiles to the existing finite-composition
specification; it does not add generic equation execution.
The component bundle is the common unit for navigating the selected computer stack. The source-bound register instr
ucture/component-models.json gives all 30 components the sameComputingStackComponentModel record shape. Each
selected probability view has the common lawindependent_beta_bernoulli_rates[C], with one scalar rate when𝐶 = 1
and an independent rate for each supplied context when𝐶 > 1 . This common view retains the original scalar/contextual
family and literal native and compiled arrays; it changes neither source parameters nor the likelihood evaluated.
The views retain different authorities: the operational projection names native state and obligations; the observation contract
selects a typed event; the executable query supplies a supported law; the parameter dictionaries disclose the arrays actually
evaluated; and case-level validation records retain inputs, responses and independent comparisons. Source links and ordered
context identifiers join these views without replacing one by another. Typed joint memberships identify actual composition
9
Active Computeference Bayesian models of the computer stack
components and alternatives. Constructing the register joins retained files and responses without fitting or rerunning a model.
Operational-conformance and native-qualification fields remain separate from mathematical completion.
Bundle view Source-owned content and interpretation
Operational contract Profile identity, native reference, state/event fields and
required capability predicates; an integer declaration is a
typed field, not an assigned random law.
Observation interface Trial denominator, event-one/event-zero map, ordered
contexts, retained/discarded information and missingness
rules.
Selected probability model The actual selected GNN and sidecar, admitted family, prior
and likelihood, with static or dynamic state semantics
explicit.
Parameter and connection disclosure Native literals and concrete shapes, compiled values and
axes, source relations and explicitly derived display
expansions.
Validation and custody Exact source bindings, mathematical case identities and
comparison outcomes, with native observations and
qualification recorded independently.
For example, the H04 query estimates a prespecified, independently classified weak-but-allowed litmus outcome. The opera-
tional memory model defines allowed executions; a forbidden outcome remains a normative discrepancy rather than another
ordinary rate observation. H11 conditions an attributed access-fault query on access and mapping context. H12 requires an
acknowledged persistence obligation and independently checked recovery. These projections preserve useful questions about
ordering, protection and durability while deliberately discarding most machine state. The source authority lies in those
declared event contracts, rather than in a single interchangeable definition of a layer failure.
The active selector chooses one query for each of 30 profiles. Family membership comes from the admitted model and sidecar,
not its directory name. The selected register preserves the ordered context axis, event-one and event-zero meanings, trial
denominator, native projection route and deliberately discarded information. The selector admits 15 scalar and 15 contextual
queries, giving 60 rate coordinates. Every selected rate has the source-declared Beta(1,1) prior. Other portfolio documents
provide additional mathematical families, composition alternatives or separate planning examples.
Definition 2.2 (Observation contract). An observation contract specifies the native event constituting a trial, its type and
units, the outcome map, context order, missing or censored cases, and the selection and grouping rules. A well-typed value
is admissible only after those event conditions have been met. Rejection or missingness is not a successful zero.
UnderDefinition 2.2, aqueuenotificationcopiedintoseveralrowsdoesnotestablishseveralindependentcompletedoperations.
Group identities preserve collection, boot, workload and trial boundaries. This guards against declared partition reuse but
does not prove independence or remove design bias. Pseudoreplication, structured validation and selection effects remain
relevant to interpreting repeated observations [Lazic, 2010, Roberts et al., 2017, Cawley and Talbot, 2010]. Causal parents
and local ordinals preserve observed ordering; timestamp sorting alone does not establish causality [Lamport, 1978].
The H06 malformed-head and queue-overflow contexts show why a trial population has to be fixed before its outcome is read.
Their written trial is a queue publication with an attributableDEVICE_NEEDS_RESET notification, and event one is that same
attributed notification. Every admitted trial in those two contexts therefore meets event one, and event zero is defined only
for normal descriptors. The retained counts agree: all 384 selected trials in those two contexts are event one. The retained
result for those contexts is a conditional attribution and conformance check on observed notifications. It does not estimate
how often a malformed publication produces a notification. That incidence would take all prespecified publications as its
denominator, each classified as notified before a fixed deadline, confirmed absent under a complete observer, or unresolved.
The authored zero supplied to those coordinates in the selected joint is a mathematical fixture. The device status bit, the
configuration-change notification and its attribution to the submitted queue operation are separate predicates [OASIS Virtual
I/O Device (VIRTIO) Technical Committee, 2022]. More generally, event one can denote an allowed weak-memory outcome,
an expected protection response or a loss of promised data, so a high rate can indicate conformance. The distinction between
a fault, an erroneous internal state and a failure at the service boundary keeps these readings apart [Avizienis et al., 2004,
Alglave et al., 2014].
Domain classifications, source provenance and probability edges have different types. Ontology terms organize meanings
[Gruber, 1993, World Wide Web Consortium, 2009], while provenance identifies entities and producing activities [World
Wide Web Consortium, 2013a,b]. Neither relation is automatically a stochastic dependency. The numerical catalog is rebuilt
from current source rather than inferred from a descriptive diagram.
2.2.1 Reading typed architecture routes and observation projections
An architecture route identifies an interface, direction and exchanged information. Paired route arrows show the request or
command in one direction and its data, status or notification in the other. The observer establishes a cross-interface event
relation using the identity, order and outcome conditions of the named contract. The GNN view then shows which supplied
context, prior parameter or latent rate enters an evaluated probability law. Cross-component probability edges require a
10
Active Computeference Bayesian models of the computer stack
declared joint law. The shared-regime example supplies one through a common latent selector whose alternatives retain their
own component parameters.
Architecture route Interface evidence needed to classify a trial
CPU access and translation Match the interpreted address, access and permission
context to the returned value or attributed fault.
Device control and DMA Relate a named transaction to its mapping, buffer
ownership, device command and completion or fault.
Filesystem and backing storage Tie the file operation to its required synchronization, crash
case and recovered content where the obligation is durability.
Network and application service Bind the packet or byte-stream event and endpoint context
to a separately witnessed application result when the scope
is end-to-end.
An observable is selected from the relevant native history under its contract. A malformed or missing completion therefore
remains a classification problem before it becomes a likelihood input. The fixed context labels and event-one/event-zero
map determine which of the 60 rate coordinates receives an admitted value. A source can retain a cache hit as event one
while another retains a protection fault; their common binary representation preserves those different event meanings. The
architecture atlas makes these projection routes inspectable without fitting an additional distribution over the discarded
native state.
The generated figures retain machine-readable identities for each source-bound node, arrow, shared drawing rail and matrix
panel. Generation checks actual artist coordinates against their recorded geometry and verifies profile and rate-coordinate
coverage. The manuscript verifier separately checks emitted SVG object identities, matrix value bindings and the com-
plete selected-joint variable/edge mapping. These predicates make omissions and dimension or routing mistakes detectable;
graphical agreement does not establish a measured physical topology or validate discarded native dynamics.
2.3 Family-specific probability laws and native matrix conventions
2.3.1 Static rates, context selection and Gaussian means
Let 𝒪 index observed, nonmissing values. A scalar Beta–Bernoulli model has one static rate and conditionally independent
binary observations:
𝑝(𝜃, 𝑦𝒪) = Beta(𝜃; 𝛼, 𝛽) ∏
𝑖∈𝒪
𝜃𝑦𝑖 (1 − 𝜃)1−𝑦𝑖 , 𝛼, 𝛽 > 0. (2.1)
Equation (2.1) applies one rate to all retained binary observations. A contextual model instead conditions on labels and
assigns one rate to each declared context.
𝑝(𝜃, 𝑦𝒪 ∣ 𝑐) =
𝐶
∏
𝑘=1
Beta(𝜃𝑘; 𝛼𝑘, 𝛽𝑘) ∏
𝑖∈𝒪
Bernoulli(𝑦𝑖; 𝜃𝑐𝑖 ). (2.2)
In Equation (2.2), 𝑐 = 𝑐 1∶𝑛 holds the supplied context labels, one per observation, and𝑘 indexes the declared contexts.
The independent parameter priors and within-context exchangeability are model assumptions. Context assignments are
supplied; no learned allocation law or shared hyperprior is introduced. Executing several factors in one process does not
create cross-context pooling.
The Gaussian-mean family has a static unknown mean, positive given prior variance and positive given observation variance:
𝑝(𝜇, 𝑦𝒪) = 𝒩(𝜇; 𝑚 0, 𝑣0) ∏
𝑖∈𝒪
𝒩(𝑦𝑖; 𝜇, 𝑟), 𝑣 0, 𝑟 > 0. (2.3)
2.3.2 Categorical dynamics and array orientation
The second Normal parameter in Equation (2.3) is a variance. For a sequence with at least one time index, the categorical
HMM supplies an initial distribution𝑑, a transition kernel𝐵 and emission kernel𝐴:
𝑝(𝑠0∶𝑇 −1, 𝑜𝒪) = 𝑑 𝑠0
𝑇 −1
∏
𝑡=1
𝐵𝑠𝑡−1,𝑠𝑡 ∏
𝑡∈𝒪
𝐴𝑠𝑡,𝑜𝑡. (2.4)
In Equation (2.4), the first observation is emitted before the first transition. An empty-input request retains the initial
prior; it does not introduce a dummy observation or an extra transition. Native GNN arrays use𝐵[next,previous] and
𝐴[observation,state]; the compiled worker uses their explicitly transposed row-stochastic conventions. Forward–backward
inference treats parameters as given rather than learning transition or emission arrays [Rabiner, 1989].
Equation (2.4) is stated for normalized kernels. The evaluator admits a supplied row whose sum differs from one by at most
a relative 10−9 or an absolute 10−10, and it never rescales that row. The reported log evidence is the logarithm of a sum
11
Active Computeference Bayesian models of the computer stack
of products of the supplied factors. This factor weight equals the probability of the observed sequence only when every row
sums exactly to one. For one state with emission entries1/2 and 1/2 + 𝜖, the length-one values summed over both outcomes
give 1 + 𝜖. Forecasts are normalized afterwards from their own weighted mass, which does not alter the evidence value. The
two targets can differ as real numbers. The tiny-support source has initial weights(𝑒, 1) and emission rows(𝑒, 1) and (0, 1),
where 𝑒 is the parsed value printed as 1e-300. Its raw next-observation weights are𝑒2 and 1 + 𝑒. Global normalization gives
the rare outcome 𝑒2/(1 + 𝑒 + 𝑒 2), which is the retained target. Normalizing the initial vector and each emission row first
would give𝑒2/(1 + 𝑒)2. Both abbreviate to the same short decimal near 1e-600. Across the executable categorical sources the
largest row residual is5.6 × 10 −17 in exact arithmetic on the parsed binary values. The distinction is therefore immaterial
for the reported portfolio and matters for inputs near the admission tolerance.
2.3.3 Scalar state dynamics, deterministic limits and missingness
The admitted linear Gaussian state-space family is scalar:
𝑥0 ∼ 𝒩(𝑚 0, 𝑣0),
𝑥𝑡 ∣ 𝑥 𝑡−1 ∼ 𝐾 𝑞(⋅; 𝑓𝑥𝑡−1),
𝑦𝑡 ∣ 𝑥 𝑡 ∼ 𝒩(ℎ𝑥 𝑡, 𝑟),
𝐾𝑞(⋅; 𝑚) = { 𝒩(𝑚, 𝑞), 𝑞 > 0,𝛿𝑚, 𝑞 = 0. (2.5)
The initial and observation variances in Equation (2.5) are positive. The first observation measures the initial state. Kalman
filtering and Rauch–Tung–Striebel smoothing provide state moments and innovations evidence for fixed𝑓, ℎ, 𝑞, 𝑟. The filtering
recursion is Kalman’s and the fixed-interval backward pass is due to Rauch, Tung and Striebel [Kalman, 1960, Rauch et al.,
1965]. A zero process variance denotes a deterministic transition kernel, not a Normal density with zero variance.
Null values remove a likelihood contribution in static-rate and mean models. In an HMM or state-space model they preserve
thetimeindexandtransitionswhilemarginalizingtheunavailableemission. Nomissingnessmechanismisinferred. Conjugacy,
bounded state elimination and Gaussian conditioning supply the analytic routes. The implementation also has separately
admitted reactive message-passing and NumPyro routes [Bagaev and de Vries, 2021, 2023, Bagaev et al., 2023, Phan et al.,
2019, ReactiveBayes, 2026a,b]. Their availability does not imply they were executed in this mathematical study, and an
unsupported route is not silently replaced.
2.4 Shared regimes and the complete selected-rate product
2.4.1 Finite-regime composition with source-owned alternatives
For a finite shared regime𝑧, each component chooses an admitted source model in each regime. The joint GNN owns the
regime prior; child GNNs retain their local parameters. With component data blocks𝐷𝑖 and local latent variables𝑥𝑖, the
authored law is
𝑝(𝑧, 𝑥1, 𝐷1, … , 𝑥𝑚, 𝐷𝑚) = 𝜋 𝑧
𝑚
∏
𝑖=1
𝑝𝑖(𝑥𝑖, 𝐷𝑖 ∣ 𝑧),
∑
𝑧
𝜋𝑧 = 1.
(2.6)
Conditional independence in Equation (2.6) is explicit. Different profile names do not establish independent native workloads
or independent measurement errors. The frontend checks component family, full observation contract, context ordering, time
horizon and source identity across alternatives. The response retains every regime-conditional component result. Finite
hypothesis recombination uses
ℓ𝑧 = log 𝜋𝑧 + ∑
𝑖
log 𝑝𝑖(𝐷𝑖 ∣ 𝑧), 𝑤 𝑧 = exp(ℓ𝑧 − ℓmax)∑𝑧′ exp(ℓ𝑧′ − ℓmax) . (2.7)
The weights in Equation (2.7) follow the supplied hypothesis set [Hoeting et al., 1999]. It is not stacking, which optimizes a
predictive combination under a different criterion [Yao et al., 2018]. No mixture is relabeled as a single conjugate posterior.
Equation (2.7) requires positive marginal evidence. When every regime assigns zero joint mass to the data,ℓmax is minus
infinity and the centered weights are undefined. The frontend then returns the statusimpossible_evidence and no regime
probabilities. A regime with zero joint mass receives zero posterior weight whenever an alternative has positive mass. A finite
weight that cannot be represented is reported as unsupported numeric precision. The common selector is a finite latent class
at the level of the data blocks, with conditional independence between blocks given the class [Goodman, 1974]. Learning the
component laws or identifying a physical class would be a different problem. Time-evolving factorial models are a separate
construction.
2.4.2 Complete selected-rate state at two observation indices
The second joint specification combines all selected rate factors under an explicitly independent product. Flatten their source
context axes in profile order asΘ = (𝜃 1, … , 𝜃60). For two abstract observation indices, let𝑐 collect their supplied context
labels. The full-factor selectors 𝑃0 = 𝑃 1 = 𝐼 60 are derived by stacking the profile coordinate maps. The selected GNN
declares the point-mass regime prior and variable𝑍 alongside the context variables. Then
12
Active Computeference Bayesian models of the computer stack
𝑝(Θ, 𝑌0, 𝑌1 ∣ 𝑐, 𝑃0, 𝑃1) =
60
∏
𝑘=1
Beta(𝜃𝑘; 1, 1)
×
1
∏
𝑡=0
60
∏
𝑘=1
Bernoulli(𝑦𝑘𝑡; 𝜃𝑘).
(2.8)
Equation (2.8) counts coordinates from one. The registers, figures and appendices count from zero, so𝑘 = 𝑗 + 1. The warm
DNS rate is𝑗 = 48 and 𝑘 = 49. This defines 60 static continuous rate parameters and 120 supplied binary slots. It does not
define every physical state of a computing stack. Across the 30 selected child GNN files there are 120 variable declarations
and 90 local connection declarations: four variables and three edges per child. The separate selected joint GNN declares 77
variables and 76 connections, including the point-mass regime prior, selector and supplied context vectors. Its complete two-
index display maps every joint variable and source connection to 197 display nodes and 211 routed edges, including 60 explicit
fixed prior-shape arrows. These counts refer to different, explicitly related objects. The separate normative projections have
90 integer event fields and 60 non-executable interface and obligation edges. A declaration of one integer slot says nothing
by itself about physical bit width or state cardinality.
The likelihood rows and duplicated-state covariance have distinct roles:
Λ(Θ)𝑘,∶ = [1 − 𝜃 𝑘, 𝜃𝑘], Covprior(Θ0Θ1) = 112 (𝐼60 𝐼60𝐼60 𝐼60) . (2.9)
The prior covariance rank is 60. For the supplied zero and one in every coordinate, the posterior copy covariance replaces1/12
by 1/20 and keeps the same rank. Drawing the same static vector twice adds no latent degrees of freedom. The graphical
identity Θ1 = Θ 0 denotes Dirac persistence, not a learned physical transition. Observation selectors choose rate coordinates
rather than evolving a native state.
2.5 Controlled categorical dynamics, preferences and policy scores
Two source documents describe a separate controlled categorical process and its agent contract. This planning family is
outside the five ordinary inference families. Conditional on proposed actions, its process law is
𝑝(𝑠0∶𝑇 , 𝑜0∶𝑇 ∣ 𝑢 0∶𝑇 −1) = 𝑑(𝑠 0)
𝑇
∏
𝑡=0
𝐴(𝑜𝑡 ∣ 𝑠 𝑡)
𝑇 −1
∏
𝑡=0
𝐵(𝑠𝑡+1 ∣ 𝑠 𝑡, 𝑢𝑡). (2.10)
The strictly positive normalized preference vector𝐶 is separate from the process likelihood in Equation (2.10). For feasible
bounded open-loop policies, the implemented per-step objective is the expected free energy𝒢𝑡, distinct from the record
matrix 𝐺𝛾 defined below:
𝒢𝑡 = 𝐷 KL(𝑞𝑡(𝑜)‖𝐶) + 𝔼 𝑞𝑡(𝑠)𝐻[𝐴(⋅ ∣ 𝑠)] = 𝔼[− log 𝐶(𝑜 𝑡)] − 𝐼𝑞𝑡(𝑆; 𝑂). (2.11)
The returned risk, ambiguity and information terms make the objective in Equation (2.11) inspectable [Da Costa et al.,
2020, Heins et al., 2022]. Preferences and hypothetical policies are not evidence of native actuation. No supplied or learned
habit-prior array is fabricated when the source exposes none.
In Equation (2.11), 𝑞𝑡(𝑠, 𝑜 ∣ 𝜋) = 𝑞 𝑡(𝑠 ∣ 𝜋)𝐴(𝑜 ∣ 𝑠) is the predictive joint under policy𝜋 after the transition of step𝑡 and before
any observation of that step. Logarithms are natural. A policy score sums𝒢𝑡 over the horizon, and policy probabilities are
a softmax of the negative scores scaled by a positive precision. Each candidate is a fixed action sequence, so a later action
within it cannot depend on an observation that arrives during it. A belief-contingent policy of a partially observable decision
process and repeated replanning after each observation are separate designs [Kaelbling et al., 1998]. The per-step information
terms are marginal quantities, and their sum is not a joint information gain over the trajectory. The exploration incentive
depends on this choice of objective and predictive distribution [Millidge et al., 2021]. The agent source and the process source
print the same arrays. The evaluator scores policies from the agent record, including its preference vector. The separate
closed-loop simulation draws states and observations from the process record and reads no preference from it. A mismatch
between an agent’s model and its environment can therefore be expressed by changing one file.
One step can be reproduced by hand from the printed arrays. Starting from the source initial vector, one transition and one
emission under action 0 give the next-state distribution (0.575, 0.425) and the outcome distribution (0.58875, 0.41125). The
risk is 0.115947 nats, the ambiguity is 0.252307 and the score is 0.368253. Action 1 gives (0.7, 0.3) and (0.695, 0.305), with
risk 0.030922, ambiguity 0.236486 and score 0.267407. The lower score favors action 1 for this single step. These values come
from the production evaluator at horizon one. Where the active-inference contribution lies is then explicit: these two sources
score policies, and every other executable source updates beliefs from supplied observations.
2.6 Operational records, controlled state aggregation and Bayesian filtering
The following construction specifies the mathematical contract needed to connect a computing-stack observer to a Bayesian
cyber-physical model. It is a theoretical bridge for interpreting the implemented special cases, rather than an additional fitted
or executed physical-stack kernel. Temporal probabilistic models make persistence and change explicit [Dean and Kanazawa,
13
Active Computeference Bayesian models of the computer stack
1989]; Bayesian filtering separates prediction under that model from conditioning on observations [Särkkä and Svensson,
2023].
2.6.1 Raw histories, retained events and emission timing
Let 𝑥𝑡 denote the chosen external physical state and𝑚𝑡 the operational state or mode of the computing system. Their joint
modeled state is𝑠𝑡 = (𝑥 𝑡, 𝑚𝑡). A model may omit one coordinate when its declared scope permits. An operational mode may
be supplied or latent; a supplied context label is not automatically such a latent mode. At a declared decision epoch, a raw
record segment 𝑟𝑡 is projected into a modeled event𝑜𝑡 by the observation contract𝑔𝛾. Here 𝛾 identifies the trial boundaries,
context ordering, units, collection and grouping rules, clock convention and source interpretation. With action𝑢𝑡 applied
after the observation at epoch𝑡, one possible controlled model is
𝑠0 ∼ 𝜇 0, 𝑠 𝑡+1 ∣ 𝑠 𝑡, 𝑢𝑡 ∼ 𝐾 𝑢𝑡 (⋅ ∣ 𝑠 𝑡),
𝑟𝑡 ∣ 𝑠 𝑡 ∼ 𝐿 𝛾(⋅ ∣ 𝑠 𝑡), 𝑜 𝑡 = 𝑔 𝛾(𝑟𝑡),
𝐻𝛾(𝐸 ∣ 𝑠) = 𝐿 𝛾(𝑔−1𝛾 (𝐸) ∣ 𝑠) .
(2.12)
Equation (2.12) declares an emission-before-action convention. It assumes that𝑠𝑡 is suﬀicient for the transition and emission
laws; a history-dependent workload, delayed response or windowed event may require an augmented state. A record segment
may contain many low-level messages while defining only one trial. The map𝑔𝛾 states which event is retained and what is
discarded; specifying it does not establish that a collector recorded the required segment. A normalized pushforward requires
a total map on its declared record space, with any missing or refused outcome explicit. Conditioning on admission instead
requires a corresponding selection-conditioned law; silently deleting rejected records does not preserve the original kernel.
Randomization, scheduler nondeterminism and a fixed supplied action sequence require their own interpretation rather than
one inferred probability by default.
2.6.2 Prediction, conditioning and information-state updates
For a discrete event alphabet, define𝑏𝑡(𝑑𝑠) = 𝑝(𝑑𝑠 𝑡 ∣ 𝑜 0∶𝑡, 𝑢0∶𝑡−1, 𝛾), with controlled Markov and observation assumptions as
in Equation (2.12). Prediction and conditioning give
̂𝑏0 = 𝜇 0,
̂𝑏𝑡(𝑑𝑠′) = ∫ 𝐾 𝑢𝑡−1 (𝑑𝑠′ ∣ 𝑠)𝑏 𝑡−1(𝑑𝑠), 𝑡 ≥ 1,
𝑏𝑡(𝑑𝑠) = 𝐻𝛾(𝑜𝑡 ∣ 𝑠) ̂𝑏𝑡(𝑑𝑠)∫ 𝐻𝛾(𝑜𝑡 ∣ 𝑣) ̂𝑏𝑡(𝑑𝑣) .
(2.13)
The denominator in Equation (2.13) must be positive; for continuous observations an admitted density and dominating
measure replace the discrete mass. Conditioning on supplied actions treats their selection mechanism as fixed or ignorable
given the admitted history. A hidden-information action-selection mechanism requires a larger joint model. Belief𝑏𝑡 is an
information state, not a second physical copy of𝑠𝑡. The initial emission is evaluated against𝜇0 before any transition, matching
the admitted HMM and scalar state-space ordering. A conditioned-on, noninformative missingness mask removes an emission
contribution but preserves dynamic prediction. State-dependent missingness requires an observation-arrival model. Results
on intermittent Kalman observations make this dependence consequential under their stated assumptions [Sinopoli et al.,
2004].
2.6.3 Observation selection and what a missing slot can tell us
Consider one context𝑐 and a prespecified eligible population in which every trial has a well-defined binary outcome𝑌. Let
𝑝𝑐 = Pr(𝑌 = 1 ∣ 𝑐) and 𝜋𝑦(𝑐) = Pr(𝑅 = 1 ∣ 𝑌 = 𝑦, 𝑐) , where 𝑅 = 1 means the outcome was retained. For positive retention
probability, Bayes’ rule gives
Pr(𝑌 = 1 ∣ 𝑅 = 1, 𝑐) = 𝜋1(𝑐)𝑝𝑐
𝜋1(𝑐)𝑝𝑐 + 𝜋0(𝑐)(1 − 𝑝𝑐) . (2.14)
Equal retention probabilities within the context recover𝑝𝑐. Unequal probabilities generally change the retained-outcome rate.
The same arrival process can carry information about a latent state in a dynamic model. Rubin’s Bayesian ignorability result
gives conditions on the missingness mechanism for the observed pattern and on parameter distinctness, including the prior
[Rubin, 1976]. When a report restricts an outcome to a set, coarsening theory gives separate conditions for integrating the
outcome law over that set [Heitjan and Rubin, 1991]. The implemented mathematical fixtures supply the mask externally.
A native retention model would require an independently specified measurement protocol. Dapper’s secondary collection
sampler hashes the shared trace identifier, so spans of one request share a decision to retain or discard the trace [Sigelman
et al., 2010]. In such a design, one missing trace can remove many spans together. Counts and uncertainty should follow the
declared request or independent topology repetitions and account for within-trace dependence.
Solving Equation (2.14) for the underlying rate shows how much the retention assumption matters. With retained positive
fraction 𝑞 and retention ratio 𝜆 = 𝜋 1/𝜋0 > 0, the rate is 𝑝 = 𝑞/[𝑞 + 𝜆(1 − 𝑞)] . At 𝑞 = 1/2 , ratios of 1/2, 1 and 2 give
14
Active Computeference Bayesian models of the computer stack
underlying rates of2/3, 1/2 and 1/3. These are sensitivity scenarios and estimate no retention probability. Observed-data fit
alone cannot in general select a missingness mechanism, so the ratio has to come from the measurement design [Molenberghs
et al., 2008].
For a finite, enumerated cohort of𝑛 > 0 eligible binary slots with𝑠 retained ones and𝑚 unresolved outcomes, the possible
completed fractions are (𝑠 + 𝑘)/𝑛 for integers 0 ≤ 𝑘 ≤ 𝑚 . Assigning all unresolved outcomes zero or one gives the sharp
endpoints 𝑠/𝑛and (𝑠+𝑚)/𝑛. Thisisafinitecompletionargumentmotivatedbyidentificationboundsforoutcomenonresponse
[Horowitz and Manski, 1998]. It describes possible completed fractions for these slots. A posterior or population interval
requires additional assumptions. If eligibility or the denominator is unresolved, first establish the cohort and outcome
definition.
Figure 4 illustrates the selection rule in Equation (2.14) using the retained S08 partial_missing case. The warm and
cold contexts each supply one zero and one null. Each retained posterior is Beta(1,2), with mean1/3. Completing the two
authored slots in either context yields a fraction of0 or 1/2. The native S08 contract separately requires the controlled
answer, positive answer TTL, and origin age below the retained TTL. Ambiguous retries or unavailable freshness evidence
leave the native event unresolved. Its native event-one label denotes a cache hit.
2.6.4 Transition-preserving state aggregation
For finite state spaces, source-to-state aggregation can be made testable. Let𝑃𝑎,𝑠 = 1{ℎ(𝑠) = 𝑎} be an𝐴×𝑆 partition matrix,
𝐾𝑢 an 𝑆 × 𝑆 column-stochastic transition matrix indexed next state by previous state, and𝐺𝛾 an 𝑂 × 𝑅 record-to-event
matrix. With 𝐿𝛾 of shape 𝑅 × 𝑆, the event kernel is𝐻𝛾 = 𝐺 𝛾𝐿𝛾. A coarse model with action map𝜂 preserves this prediction
and observation structure if
𝑃 𝐾𝑢 = 𝐾𝜂(𝑢)𝑃 ,
𝐺𝛾𝐿𝛾 = 𝐻 𝛾𝑃 , 𝜇0 = 𝑃 𝜇0.
(2.15)
The first equality requires equal probability of entering each aggregate from every fine state in a given source aggregate, for
each admitted action. It is an exact lumpability condition, not a visual similarity of matrices. The second requires that
the retained event likelihood be constant within each aggregate. Together they let aggregation commute with the positive-
evidence Bayes update. State equivalence and policy-preserving model reduction require declared preservation conditions
[Givan et al., 2003]. Reward or preference compatibility, action availability and a realizable action map are additional
obligations for transferring a decision policy [Boutilier et al., 1999]. These finite equations are proposed connection criteria;
the present source portfolio does not supply a global native𝐾𝑢, 𝐿𝛾, 𝑃 or 𝜂 satisfying them.
The commutation can be read off directly. For an event𝑜, write 𝐷𝑜 for the diagonal matrix of the fine likelihoods𝐻𝛾(𝑜 ∣ 𝑠)
and 𝐷𝑜 for its coarse counterpart. Constant likelihood within each aggregate gives𝑃 𝐷𝑜 = 𝐷𝑜𝑃, and the first condition gives
𝑃 𝐾𝑢 = 𝐾𝜂(𝑢)𝑃. Applying 𝑃 to the unnormalized fine update then equals the coarse update of the projected belief, with
the same normalizer whenever the evidence is positive. The conditions are suﬀicient for this observation timing. Warm DNS
entries show how they fail. Two entries that both count as warm can have different remaining lifetimes, so their chances of a
hit at a later fixed delay differ and no single coarse transition row represents both. An approximate version would first need
a sampling distribution over fine states and an error metric.
2.6.5 Static selected factors as an implemented special case
The selected-rate product is an implemented, simpler specialization. Its latent model state is the static vector Θ, with
identity/Dirac persistence and no modeled external𝑥𝑡, native mode transition or action effect. If𝑗 indexes the 60 source rate
coordinates, 𝑐𝑖 is the supplied factor/context assignment and𝒪𝑛 the observed indices among the first𝑛 inputs, the retained
suﬀicient statistics satisfy
𝛼(𝑛)𝑗 = 𝛼 𝑗 + ∑
𝑖∈𝒪𝑛
1{𝑐𝑖 = 𝑗}𝑦 𝑖,
𝛽(𝑛)𝑗 = 𝛽 𝑗 + ∑
𝑖∈𝒪𝑛
1{𝑐𝑖 = 𝑗}(1 − 𝑦 𝑖),
𝑏(𝑛)(𝑑Θ) =
60
∏
𝑗=1
Beta(𝑑𝜃𝑗; 𝛼(𝑛)𝑗 , 𝛽(𝑛)𝑗 ) .
(2.16)
Equation (2.16) starts with source values𝛼𝑗 = 𝛽 𝑗 = 1. Updating these epistemic parameters does not move the underlying
static 𝜃𝑗. The separately authored uncertain-regime joint can couple components marginally through its explicit𝑧; Equation
(2.6) retains conditional independence given that regime. Neither factorization follows from profile adjacency. Compact
factored beliefs can otherwise require approximation, with accuracy guarantees depending on the process and approximation
assumptions [Boyen and Koller, 1998]. Matrix orientation remains adapter-specific: the native GNN HMM uses next-by-
previous transitions, whereas its worker representation is explicitly transposed. A transpose changes representation; it does
not create a missing cross-layer kernel.
15
Active Computeference Bayesian models of the computer stack
2.7 Canonical probability representation and independent numerical checks
The study tests the actual production routines using supplied priors, complete and missing sequences, context permutations,
prefix controls, invalid structures and extreme-support cases. Independent references use exact rational Beta conditioning,
finite HMM path enumeration, Gaussian joint conditioning and bounded categorical policy sums. The independent ledger
retains the unit of each predicate. Named predicates, numerical scalar comparisons and projection-availability checks have
distinct meanings; an unavailable projection is not a numeric comparison. The retained response, reference, compared
coordinates, support conditions and tolerance accompany every case.
The credibility of each comparison also depends on how its expected answer was obtained [Barr et al., 2015]. An exact rational
reference computed from parsed binary floats has those float values as its target. A reference for an intended decimal literal
is a separate check. Reference and production share the parsed arrays, so their agreement cannot detect an input that was
transposed before both routes read it. In this paper an independent reference means a separately derived algorithm applied
to the shared admitted inputs. An independently implemented observer, a recreated topology, an independent experimental
unit and an external replication are named as such where they occur.
Floating-point range is a representational question as well as an algorithmic one [Goldberg, 1991, Higham, 2002]. For a
nonempty finite support𝑆, a canonical probability representation can retain max-centered log weights:
𝑎𝑖 = log ̃ 𝑝𝑖 −max𝑗∈𝑆 log ̃ 𝑝𝑗, 𝑃 𝑖 = exp(𝑎𝑖)∑𝑗∈𝑆exp(𝑎𝑗) , 𝑖 ∈ 𝑆. (2.17)
The retained finite weights are binary64 approximations to the ideal relative log weights in Equation (2.17). Their repre-
sentation denotes the normalized real softmax of the stored weights; agreement with the source-defined target remains a
separate numerical comparison. Neither centering nor finite output guarantees globally correct rounding, including near
half-subnormal ties. A structural zero lies outside𝑆 and has mathematical log weight minus infinity. A supported but un-
representably small probability remains positive in the law in Equation (2.17); it must not become a false structural zero. A
floating probability projection can therefore be unavailable even when relative log weights and support remain representable.
Even the normalized log probability of a dominant category can round to zero when its tiny deficit is outside Float64 range.
The representation must name which quantity is retained rather than claiming that every normalized log probability is
representable [Blanchard et al., 2021]. The completed HMM responses retainrepresentation=hmm-centered-log-weigh
ts.v1, four centered_log_weights arrays and matching strict-booleanprobability_support arrays. A null log weight
denotes only structural zero. Each supported vector has a maximum exactly zero, and its probability law is the normalized
real softmax in Equation (2.17), not the unnormalized exponential alone. Existing probability arrays retain numeric Float64
projections where representable. A null probability cell identifies positive support whose Float64 projection is unavailable;fl
oat64_projectionrecords that condition, its field/index coordinates and whether the entire projection is complete. Ordinary
numeric zero is reserved for absent support. Independent rational/high-precision predicates check relative log odds, support,
normalization and projection availability separately. A null projection is an availability outcome, not a numerical probability
comparison. Finite log evidence remains a distinct returned quantity. Retained raw oracle vectors may contain unnormalized
exact path or prediction weights for the binary-float inputs, including values slightly above one from row-sum residuals. The
canonical comparison uses each vector’s exact total for mass and projection checks and its maximum for centered log-odds
checks, evaluated with 1,200-digit Decimal arithmetic. Raw reference entries are not direct probabilities.
In binary64 with round-to-nearest, ties-to-even, the least positive subnormal is2−1074 and a value at the half-way point
2−1075 rounds to zero [IEEE, 2019]. For a rational mass𝑁 /𝐷, comparing the integers21075𝑁 and 𝐷 settles its side of that
tie exactly. A fixed number of decimal digits cannot do so for every input, and correctly rounded multiprecision arithmetic is
the general tool when a logarithm or exponential intervenes [Fousse et al., 2007]. A positive mass that rounds to zero under
this rule is reported as an unavailable projection with its support retained.
The HMM accepts small numerical deviations from unit mass in a supplied row. It uses the admitted factors unchanged for
path weights and ordered evidence, then normalizes each reported forecast from its own weighted mass. State and observation
forecasts have distinct normalization constants. Float64 availability is determined from the normalized forecast, so a rare
supported category can cross the subnormal rounding boundary without changing its support.
For Beta prediction, sequence evidence and future-count probability use different sample spaces:
𝑝(𝑦1∶𝑛) = 𝐵(𝛼 + 𝑠, 𝛽 + 𝑛 − 𝑠)𝐵(𝛼, 𝛽) , 𝑃 (𝐾 = 𝑘 ∣ 𝑎, 𝑏, 𝑛) = ( 𝑛𝑘) 𝐵(𝑎 + 𝑘, 𝑏 + 𝑛 − 𝑘)𝐵(𝑎, 𝑏) . (2.18)
The count coeﬀicient is absent from the probability of a particular ordered sequence. A common finite predictive distribution
serves scores, intervals and declared tails. Stable adjacent-weight ratios avoid subtracting nearly equal special-function values
at large concentrations. A numerical refusal remains explicit when the requested representation or decision threshold cannot
be supported. It is not replaced by a zero tail or an invented posterior.
Definition 2.3 (Numerical validation completion). A declared executable-model test set is numerically complete only if every
required valid case returns a completed result and every required result has an admitted independent comparison. Expected
invalid controls can pass their rejection tests; an honest unsupported response can pass its refusal check. Neither substitutes
for a completed numerical comparison.
The witness’s overall check status and the stronger predicate in Definition2.3 are reported separately. Fixed-input checks
do not constitute simulation-based calibration. Posterior-quantile and simulation-based methods require repeated model-
16
Active Computeference Bayesian models of the computer stack
generated datasets and appropriate test quantities [Cook et al., 2006, Talts et al., 2018, Modrák et al., 2025]. MCMC
convergence diagnostics answer another question and are not correctness certificates [Vehtari et al., 2021].
A symmetric fixture has blind spots. In the selected product every prior is uniform and every coordinate receives the same
pair, so simultaneously permuting two rate positions preserves every reported posterior, the evidence and both covariance
patterns. A separate check therefore sends six one-observation requests through the composition frontend, in which coordinate
𝑗 receives bit 𝑟 of its index at request𝑟. The expected update for each coordinate comes from the published factor register.
The check recovers all 60 distinct signatures. It fails by construction when the warm and cold contexts of one profile are
exchanged, and under unequal missingness it leaves exactly the omitted coordinates at their prior. Generated asymmetric
sources extend the same idea to whole model families [Dutta et al., 2018].
2.8 Source traceability and parameter disclosure
An evidence identity binds the execution source, admitted request, target and protocol to the retained result. The model
register exposes both the literal GNN arrays and the concrete arrays passed to the evaluator. The appendices record declared
dimensions, serialization shapes, semantic axes and named joint connections. This makes it possible to inspect a scalar
wrapper, transpose or display expansion without mistaking it for a new model variable.
The Python client, command line and loopback HTTP interface share a typed operation registry. Requests with malformed or
nonfinite input are refused. Immutable result digests bind the returned bytes, and distinct cancellation-request, termination
and cleanup fields record what happened during execution. Figure generation consumes checked records without re-executing
the native workloads [Friedman, 2026b]. Current software counts are derived from the supplied raw JUnit and optional
branch-aware coverage JSON, paired with the exact source identity and retained execution receipt. Passing and skipped
cases are counted directly; no earlier test count or coverage result is transferred.
The release software audit covered 34,339 of 35,726 first-party executable statement and branch opportunities (96.1177%)
across 64 input lanes on execution sourcefe4eb35a074e. The earlier VM assessment uses execution source9833e9a7e6c3
and boot 6bea6c0a. Its outcomes and assessor-selected coverage describe that original admitted configuration.
2.9 Qualification of the admitted VM cohort
Qualification starts with an intended use and a declared domain of assessment. NASA’s modeling and simulation standard
distinguishes verification against a design from validation against a stated referent and requires acceptance criteria tied to
intended use [National Aeronautics and Space Administration, 2024]. In this study, the selected virtual or emulated workload
and its observation contract delimit the assessment. The software can check that a numerical implementation evaluates its
source law and separately assess agreement with native observations. These findings concern different claims about the same
modeled component.
For original admission𝐴, let ℐ𝐴 be its required profile set,𝒥𝐴 its required compositions, and𝒟 the four per-profile claim
dimensions: native conformance, reference calibration, empirical calibration and negative controls. Let𝑅𝐴𝑖 indicate admission
of the profile-specific identities and protocols. Let𝑃 𝐴𝑖,𝑑 and 𝑃 𝐴𝑗 indicate that the scientific assessor accepted the corresponding
original claim evidence. The original cohort decision combines these with𝐺𝐴, the global admission and source, boot and
runtime checks, and𝐶𝐴, the separately audited measured source-coverage result:
𝑄cohort(𝐴) = 𝐺 𝐴 ∧ 𝐶𝐴 ∧ ⋀
𝑖∈ℐ𝐴
(𝑅𝐴𝑖 ∧ ⋀
𝑑∈𝒟
𝑃 𝐴𝑖,𝑑) ∧ ⋀
𝑗∈𝒥𝐴
𝑃 𝐴𝑗 . (2.19)
The required scientific claim inventory has|ℐ𝐴| |𝒟| + |𝒥 𝐴| entries. Coverage is checked separately against the complete
admitted first-party denominator using retained raw coverage data and a recomputation of the measured branch arcs. Each
claim must be evaluated using observations admitted for that profile or composition. Missing, unsuccessful and inadmissible
records retain their own states. The coverage audit supplies the separate software predicate in Equation (2.19).
The fit, validation and held-out stages preserve their prespecified groups and roles. Native reference assessment compares
each required predicate with its independent expected value or allowed set. Empirical assessment scores the original fitted
predictive law against later observations under the specified error and retention bounds. Quantitative agreement methods
clarify why observed discrepancies and measurement uncertainty need separate treatment [Oberkampf and Barone, 2006]. A
workload score is a finite assessment of that workload, and repeated trials sharing an execution context do not by themselves
establish independent uncertainty estimates or predictive adequacy beyond the admitted domain.
2.9.1 Binary forecast scores and workload calibration
In the S06 scalar transport model, let𝑦𝑔 count positive retransmission events among𝑛𝑔 observed connections in topology
𝑔. The Beta prior has shapes (𝛼0, 𝛽0). The forecast ̂ 𝑝is the posterior mean from the fit topologiesℱ. For either scored
partition 𝒢, the Brier score𝑆B and maximum absolute group-rate error𝐸max are
17
Active Computeference Bayesian models of the computer stack
̂ 𝑝 =
𝛼0 + ∑𝑔∈ℱ 𝑦𝑔
𝛼0 + 𝛽0 + ∑𝑔∈ℱ 𝑛𝑔
,
𝑆B(𝒢) =
∑𝑔∈𝒢{𝑦𝑔(1 − ̂ 𝑝)2 + (𝑛𝑔 − 𝑦𝑔) ̂ 𝑝2}
∑𝑔∈𝒢 𝑛𝑔
,
𝐸max(𝒢) = max𝑔∈𝒢 ∣𝑦𝑔/𝑛𝑔 − ̂ 𝑝∣.
(2.20)
The Brier score is a proper score for a binary probability forecast [Gneiting and Raftery, 2007]. Its pooled value combines
outcome variation and forecast discrepancies, as the reliability and resolution literature makes explicit [Murphy, 1973, Dimi-
triadis et al., 2021]. For the constant forecast in S06, write𝑟𝑔 = 𝑦 𝑔/𝑛𝑔 and 𝑤𝑔 = 𝑛 𝑔/ ∑ℎ∈𝒢 𝑛ℎ. Substituting into Equation
(2.20) gives a decomposition by workload group.
𝑆B(𝒢) = ∑
𝑔∈𝒢
𝑤𝑔 [𝑟𝑔(1 − 𝑟𝑔) + (𝑟𝑔 − ̂ 𝑝)2] . (2.21)
In Equation (2.21), a discrepant group contributes little to the pooled score when its weight is small. The maximum error gives
every topology its own acceptance bound. Both scores must meet their declared limits, and the gate requires zero exclusions.
Predictive count intervals contextualize the realized group fractions [Vaicenavicius et al., 2019]. This decomposition is an
identity for the scored observations and requires no assumption about their independence.
The estimand is the probability that a completed fresh TCP connection shows at least one client-direction retransmission by
the stated receipt instant, under the registered two-block workload on this boot. It is neither a packet-loss proportion nor a
statement about another transport.
The two limits are linked at a fixed forecast. Write𝑟 for the pooled positive fraction and𝜏 for the topology tolerance. For
a constant forecast, Equation (2.21) gives 𝑆B = ̂ 𝑝2 + (1 − 2 ̂ 𝑝)𝑟, which decreases in𝑟 when ̂ 𝑝 > 1/2. If every |𝑟𝑔 − ̂ 𝑝| ≤ 𝜏 ,
then 𝑟 ≥ ̂ 𝑝 − 𝜏 and 𝑆B ≤ ̂ 𝑝(1 − ̂ 𝑝) + 𝜏 (2 ̂ 𝑝 − 1). A constant forecast of one half scores exactly1/4 on any binary data. The
Brier limit alone therefore separates few forecasts. It summarizes agreement of the average rate and says little about forecast
resolution. The results report the bound that the topology limit implies at the frozen forecast.
Each count interval is the equal-tailed 95% interval of the beta-binomial predictive law for the positive count among𝑛𝑔 future
connections that share the fitted common rate [Skellam, 1948]. Its lower end is the smallest count whose cumulative mass
reaches the tail level, and its upper end is the first count whose survival mass has fallen to that level. Coverage is assessed
for each topology separately and no simultaneous level is claimed. The posterior interval for the common rate, the predictive
interval for a count and the acceptance tolerance are three different quantities. Posterior uncertainty about one common
rate also differs from positing different rates across topologies. Predicting another connection in a measured topology can
condition on its group effect, and predicting a new topology integrates over that effect [Merkle et al., 2019].
2.9.2 Transport replication and phase admission
The S06 partitions contain disjoint topology identities. Each topology is a recreated pair of network namespaces joined by
virtual Ethernet on the admitted kernel. Namespace isolation supplies a fresh network configuration while the operating-
system instance remains shared [Lantz et al., 2010]. Two counterbalanced workload blocks set different loss levels within
each topology. The collector reads Linux socket fieldTCP_INFO.tcpi_total_retrans at the completed exchange. A positive
cumulative count defines the client-direction event for that connection. Connection-level retransmission telemetry has distinct
units from application failures or queue occupancy [Mathis et al., 2007].
The topology defines the unit for between-group assessment. More observations within a topology refine its measured event
fraction in increments of1/𝑛𝑔. Joint queueing conditions can still induce extra-binomial variation, and every group shares
one boot [Hurlbert, 1984, Williams, 1982]. Thus the reported maximum group error is an assessment of the declared groups
under that boot. Recreating namespaces samples within-boot variation. Each held-out group is a new instance of the same
two-namespace configuration, and topology structure did not vary. A claim between boots or hosts needs planned repetitions
at those levels [Kalibera and Jones, 2013].
The cohort controller binds each phase to the admission, prespecified group identifiers, source and boot. Fitting fixes the
forecast used by all scored partitions. Held-out collection opens after validation has passed on all three evaluation routes.
Analytic, NumPyro and RxInfer evaluations consume the same admitted observations, so their agreement is a computational
comparison that checks the calculation while the newly created topology groups supply empirical repetitions. Preserving the
declared partition identities prevents reuse within this assessment. Further evaluation after changing a workload requires
separately declared groups [Dwork et al., 2015].
2.9.3 Source coverage and empirical assessment
First-party branch-aware instrumentation measures statements and branch destinations under identified software workloads.
The audit remerges raw lane data only where file digests match the assessed source. It verifies the numerator and the complete
declared denominator. For the retained native cohort, the VM assessor bound its original coverage audit to the admission used
for native conformance and calibration. This audit measures source exercise, while the profile and composition predicates
determine which native observations support qualification. The release criterion applies to the combined statement and
18
Active Computeference Bayesian models of the computer stack
branch denominator. Source exercise and fault detection are distinct quantities. In a study of Java projects the association
between coverage and suite effectiveness weakened once suite size was controlled [Inozemtseva and Holmes, 2014].
3 Results
3.1 30 component bundles within the complete GNN source inventory
The selected stack is organized as 30 component-model bundles. Their 30 selected query documents are a subset of the
75 local numerical sources. The complete source audit retains 107 GNN documents: 30 selected queries, 45 supporting
numerical variants, 2 joint frontends and 30 non-executable operational contract views. The supporting sources include
distinct examples, retained versions and authored component alternatives; they are not forty-five additional physical stack
components. The selected thirty-profile register contains fifteen scalar and fifteen contextual Beta–Bernoulli queries and sixty
static rates. Family classification follows admitted source metadata; nine selected refinements in a contextual directory remain
scalar. A shared bundle type makes all 30 components addressable through the same source/observation/query/validation
interface. It does not erase the distinction between a non-executable contract view, an executable local law and a joint
composition frontend. All 30 semantic projections remain non-executable, so their expected refusal does not count as failed
inference on a numerical model.
Model class Documents Actual calls Retained responses
Scalar Beta–Bernoulli 48 288 completed: 240; invalid: 48
Contextual Beta–Bernoulli 16 112 completed: 96; invalid: 16
Controlled categorical process 2 6 completed: 6
Joint GNN 2 6 completed: 6
Gaussian mean 3 18 completed: 15; invalid: 3
Categorical HMM 3 18 completed: 15; invalid: 3
Scalar state space 3 18 completed: 15; invalid: 3
Semantic projection 30 30 invalid: 30
Appendices disclose every local parameter array and both joint source contracts in the shared family-and-path ordering. The
matrix plates and portable gallery use the same display IDs. Declared dimensions, native container shapes and compiled axes
are reported independently, preventing a one-by-one wrapper or transposition from silently changing the interpretation.
Figures A1 and A2 give the complete executable-source census in the shared family-and-path order.
3.2 Production responses, independent comparisons and projection availability
The witness retained 496 actual calls: 393 completed, 103 invalid, 0 unsupported. It recorded 5,071 independent scalar
comparisons and 5,194 passed named checks. The producer records its predicate-count semantics separately from the scalar-
entry comparison count. Every one of the 77 executable sources has at least one independently validated completed case.
The stronger numerical-validation-completion predicate istrue for the supplied valid cases.
No call in the supplied witness returned unsupported. There are 0 reference-range-limited cases and 0 completed cases
without an admitted independent comparison. Expected invalid controls remain separate from successful numerical requests.
2 completed HMM cases retain an incomplete Float64 probability projection while preserving the canonical supported prob-
ability law. The unavailable positive cells are explicitly identified; they are neither structural zeros nor invented numeric
probabilities.
Source Case Unavailable positive cells
models/examples/hmm_tiny_support.gnn.md prior 1
models/examples/hmm_tiny_support.gnn.md all_missing 1
Figure 5 separates the ideal source law, retained binary64 log weights, structural-support masks and projected probability
cells.
The reported calls are actual top-level production requests, not independent native observations. Expected structural rejec-
tions, missing-input cases and prior or prefix evaluations retain their identities. The independent scalar comparison count
measures compared numerical entries; it is not a count of independent experiments. Per-call durations remain in the artifacts
but are not used as a speedup or throughput result.
Figure 6 shows the retained local mathematical calls and their independent comparisons.
3.3 Shared-regime coupling and the 60-factor two-index product
The shared-regime specification supplies three component blocks, two regimes with equal prior weights and source-defined
Beta alternatives. Under the authored binary sequences, the independent exact-law result is
19
Active Computeference Bayesian models of the computer stack
ACTIVE_COMPUTEFERENCE  /  GRAPHICAL ABSTRACT 05
Positive mass beyond float64
Canonical centered log weights retain support; a missing float projection is not zero probability.
ACTUAL RETAINED CASE
models/examples/hmm_tiny_support.gnn.md
Case: prior  /  2 retained cases have incomplete float projections
supplied mathematical fixture; missingness conditioned on, not modeled
FIELD / INDEX SUPPORT CENTERED ℓ FLOAT64 REF. ≈
1: next_observation[0] true -1381.551 null 1.000000E-600
CANONICAL REAL SOFTMAX
pj = exp(ℓj) / ∑
k
exp(ℓk)
Centered weights are not normalized log
probabilities. Finite ℓ plus true support
preserves positive mass.
Exact rational oracle cells and their full source inputs/responses remain in the retained JSON. The table
shows a short decimal approximation only; the finite centered log weight is the actual canonical output.
This selected case has 4 positive-support cells and 0 structural-zero cells. Structural zero uses
support=false, canonical weight=null and float projection=0; positive underflow uses support=true, finite
canonical weight and float projection=null.
Sources: current source / canonical response / exact rational oracle • No tiny observation is replaced, rounded
to a modeled zero or converted into a native claim.
-1381.55 -690.776 0
Canonical centered log weight (maximum within each vector is 0)
cell 1
Figure 5: The retained hidden Markov prior fixture compares the support mask, canonical centered binary64 log weights, Float64
probability projection and exact oracle. The highlighted next-observation cell has positive support and reference mass of approximately
1e-600. Its Float64 projection is null. The representation uses zero for the projection of a structural zero.
20
Active Computeference Bayesian models of the computer stack
ACTIVE_COMPUTEFERENCE / CURRENT MODEL PORTFOLIO 03
Real inputs, retained posteriors
Actual source-bound mathematical calls; no native measurements or physical clock.
60 source factors: separate prior, first-observation and two-observation results
POSTERIOR MEANS
Actual rows: 0.5 → 0.33333 → 0.5 (all 60 equal)
POSTERIOR VARIANCES
Actual rows: 0.083333 → 0.055556 → 0.05 (all 60
equal)
Two different temporal models, each from its own source and retained response
HMM: initial state emits before transition.
models/examples/hmm.gnn.md
LGSSM: scalar latent mean and variance.
models/examples/lgssm.gnn.md
Each curve uses its own actual case inputs and family law. Equal selected-rate rows reflect their supplied
fixture, not an average across models or a native stack estimate.
Sources: retained portfolio inputs / unchanged responses / exact oracles • No fitting, sampling or benchmark
inference is performed by this renderer.
0 29 59
prior
after y0
after y0,y1
0 1
0 29 59
prior
after y0
after y0,y1
0.0 0.1
0 1
observation index
0.0
0.2
0.4
0.6
0.8
1.0state probability
filter s0
smooth s0
filter s1
smooth s1
0 1
observation index
−0.50
−0.25
0.00
0.25
0.50
0.75
filter ±1 SD
filter mean
smooth mean
Figure 6: Retained mathematical responses for supplied inputs. The top panels show means and variances for every selected rate
under its prior, after the first observation (zero), and after the pair (zero, one). The lower panels show filtering and smoothing in
separate two-observation HMM and linear Gaussian state-space cases. The Gaussian band extends one standard deviation from the
filtered mean.
21
Active Computeference Bayesian models of the computer stack
𝑃 (𝑧 = high ∣ 𝐷) = 41254126 ≈ 0.9997576345. (3.1)
The result preserves each conditional component posterior rather than replacing the mixture by one Beta distribution. Equa-
tion (3.1) is conditional on the specified priors, component alternatives and supplied sequences. It neither identifies a physical
cause nor measures model adequacy. The Bayes factors of the three blocks for the high regime against the low regime are 5,
165 and 5, with product 4,125. Posterior odds equal prior odds times that product, so a prior probability of1/4126 on the high
regime would give a posterior of one half. The result is that sensitive to the authored alternatives. Under the equal-weight
prior the conditional event means are 0.1 and 0.9. Two draws from distinct blocks then have prior-predictive covariance 0.16
and correlation 0.64. The independent product gives zero covariance across distinct coordinates and correlation1/3 within
a coordinate.
For the complete selected-factor specification, the supplied sequence is zero followed by one for every rate coordinate. Each
posterior is Beta(2,2), the intermediate posterior after the zero is Beta(1,2), and the ordered-sequence evidence is6−60. A
count event with one success among two trials has different probability, as Equation (2.18) requires. Reversing the supplied
order preserves the final posterior and evidence while changing input identity. Missing both observations preserves the source
prior and contributes unit evidence.
Integrating one shared uniform rate gives
𝐽 = ( 1/3 1/61/6 1/3 ) , 𝑇 (2) = (2/3 1/31/3 2/3 ) . (3.2)
The rows and columns of Equation (3.2) index the outcomes at the first and second observation indices. The draws are
independent conditional on their rate but marginally correlated by 1/3. The pairwise conditional 𝑇 (2) is not a generic
observed-process Markov kernel: accumulated observations change the posterior predictive law. Its powers cannot replace
conditioning on the complete history. The binary Pólya urn rule gives the next success probability from the accumulated
counts, which explains both the exchangeability and the failure of iterating the pair conditional [Blackwell and MacQueen,
1973]. The static duplicated covariance in Equation (2.9) has 60 zero modes, and the posterior covariance of the unique
vector is 𝐼60/20.
The finite matrix disclosure contains 32,408 explicitly indexed rational cells covering selectors, identity, covariance blocks and
the two binary tables. Symbolic likelihood rows and the factorized260 × 260 observation conditional are identified without
pretending that this exponential table was densely materialized. The complete display has 197 nodes and 211 routed edges.
It includes all 77 joint source variables and 76 source connections, the selected child priors, supplied context selectors and
explicit two-index identity expansions. Displayed copies and fixed prior entries are not additional unknown rates; routed
arrows are not measured native causal links.
Figure 7 shows the retained joint computations and analytic density displays. Figure8 assembles the selected-query construc-
tion at two observation indices, and FigureA3 discloses six admitted local-source examples.
3.3.1 Exact matrix values from source to evaluation
Figures A4 and A5 print the Bernoulli priors. FiguresA6, A7 and A8 print the other local arrays. FigureA9 follows the
joint priors to their child GNNs. FigureA10 shows exhaustive rational grids for the selected joint. AppendixC names every
coordinate. Its predictive table in SectionC.1 gives the exact Bernoulli rows before and after the two supplied outcomes.
3.4 Software validation and inspectable model artifacts
The supplied source-matched JUnit record contains 6,525 passing cases and 16 skips, with no failures or errors. These are
the cases selected by that run; excluded native/backend/lifecycle cases are not inferred to have run. The VM qualification
assesses its declared native workloads separately.
Figure 9 shows all profile obligations and separates composition collection from assessment decisions.
3.5 Whole-stack qualification on the dedicated VM
This assessment reports the earlier admitted software configuration on its original VM boot.
On execution source9833e9a7e6c3 and boot 6bea6c0a, the authoritative assessor qualified 30/30 profiles and accepted 5/5
cross-layer compositions. Its whole-stack decision waspassed. Every profile cleared native conformance, reference calibration,
empirical calibration, and negative controls.
The registered S06 workload used a pooled Beta–Bernoulli query with 96 connections per topology. Each topology had 48
connections at each of 1.5% and 4.5% declared loss in alternating block order across topologies. The maximum absolute
group-rate error limit was 0.15, with Brier score at most 0.28 and zero exclusions. The assessor recorded 6 fit, 6 validation,
and 6 held-out topology groups on this boot. The S06 phase states werepassed for fitting,passed for validation andpassed
for held-out evaluation. The held-out evaluation retained 3 backend routes.
The Retry collection passed and its composition qualified. An independent replay retained 4 distinct digests for the raw
collection, collector result, operation reply, and composition record. It recomputed all 8 declared capabilities and detected
22
Active Computeference Bayesian models of the computer stack
ACTIVE_COMPUTEFERENCE / CURRENT MODEL PORTFOLIO 04
Joint dependence and belief updates
T wo source-authored joint laws; actual retained results and analytic density displays.
N068 / SHARED-REGIME LAW
models/joints/shared-regime.gnn.md
p(z) × product of three conditional model laws
Z: low / high
H10 / scheduler
3 binary inputs
α/β low; high (prior)
1/9; 9/1
H10 / scheduler
E[θ]: 0.5000 → 0.8460
S02 / gc
3 binary inputs
α/β low; high (prior)
1/9; 9/1
S02 / gc
E[θ]: 0.5000 → 0.9229
S11 / database
3 binary inputs
α/β low; high (prior)
1/9; 9/1
S11 / database
E[θ]: 0.5000 → 0.8460
MARGINAL RATE DENSITIES  /  gray prior; red posterior
N067 / SELECTED PRODUCT: H01 CONDITIONAL
models/joints/selected-two-slice.gnn.md
prior first input source input pair
α 1 1 2
β 1 2 2
mean 0.5 0.3333333 0.5
variance 0.08333333 0.05555556 0.05
log evidence 0 -0.6931472 -1.791759
Densities evaluate the retained Beta-mixture laws on 201 interior θ coordinates; no sampling or refitting. H01 is one conditional, not a
profile average. Inputs are mathematical controls.
Sources: actual joint-GNN responses / exact conditional parameters and weights • Separate source laws; no
native observations or causal identification.
low high
0.0
0.5
1.0regime probability
0.5 0.5
0.00024237
0.99976
prior posterior
0.0 0.5 1.0
0
2
4density
0.0 0.5 1.0
0
5
10
0.0 0.5 1.0
0
2
4
Figure 7: Retained responses to authored joint fixtures. N068 shows prior and posterior regime weights and the corresponding marginal
Beta-mixture densities for H10, S02 and S11. N067 reports the H01 conditional’s Beta shapes, mean, variance and log evidence for its
prior, first input and full supplied pair.
23
Active Computeference Bayesian models of the computer stack
ACTIVE_COMPUTEFERENCE / CURRENT MATRIX PLATE 01
Operators for the shared-rate model
Follow the index map, likelihood, covariance and predictive operators on their own axes.
30 profiles · 60 rates · 120 supplied observation slots · 1 fixed regime
A  Selectors P0 = P1 = I60  |  60 × 60 B  Copied prior covariance  |  120 × 120
white = 0; red = 1 white = 0; red = 1/12
Rows: observation slot at t. Columns: source rate j.
Both time indices select the same ordered rates.
Both axes: (copy, j). Each block is I60/12, with rank
60 for the full matrix.
C  J: joint outcomes  |  2 × 2
Y1 = 0 Y1 = 1
Y0 = 0 1/3 1/6
Y0 = 1 1/6 1/3
Rows: index 0. Columns: index 1. Both marginals
are [1/2, 1/2].
D  T2: conditional outcomes  |  2 × 2
Y1 = 0 Y1 = 1
Y0 = 0 2/3 1/3
Y0 = 1 1/3 2/3
Normalize each row of J. After [0,1], the posterior
predicts 1 with probability 1/2 at the same rate.
E  Λ(Θ): Bernoulli likelihood  |  60 × 2 F  Rate covariance  |  60 × 60
y = 0 y = 1
rate 0 1 − θ0 θ0
rate j 1 − θj θj
rate 59 1 − θ59 θ59
Representative rows. Same column order at both indices.
Before observations I60/12  ·  Beta(1,1)
After the pair 0,1 I60/20  ·  Beta(2,2)
Rows and columns: rate j. All off-diagonal entries are
zero. Covariance contracts as belief changes.
The full J and T2 are 60-factor Kronecker products on 2^60 binary vectors per axis. The matrix export gives exact
rational entries for all numeric local operators.
Sources: source priors and retained posteriors • T2 is the pair conditional. The generative model keeps the
shared rate.
0 29 59
0
29
59
0 59 119
0
59
119
Figure 8: Operators for the 60-rate product at two supplied observation indices. The identity selectors map slots to the same rate
coordinates. The copied prior covariance has rank 60 because both indices share one rate vector. The joint and prior-predictive
conditional tables use index 0 outcomes as rows and index 1 outcomes as columns. The likelihood orders outcomes zero and one, and
the rate covariance shows uncertainty before and after the pair.
24
Active Computeference Bayesian models of the computer stack
all 6 negative controls. The whole-stack assessor used the same admitted Retry composition and its typed raw-collection
reference.
Independent readback reconstructed 1,728 client connections across 18 distinct topology identities. The assessor observed
90/90 expected native predicates. Fitting 400 positives among 576 connections gave Beta(401, 177) and froze the predictive
mean at 0.69377. Validation recorded 406/576 positive observations with 0 exclusions. The Brier score was 0.20815 and the
maximum topology-rate error was 0.06665. 6/6 observed group counts lay within the predictive intervals. Held-out recorded
419/576 positive observations with 0 exclusions. The Brier score was 0.19941 and the maximum topology-rate error was
0.08748. 6/6 observed group counts lay within the predictive intervals.
The assessor selected a remerged audit bound to the same execution source. Across 64 retained inputs, the combined
statementandbranchscorereached95.6704%(34,051/35,592)againstthe95.5%releasegate. Theauditcovered25,366/26,314
statements and 8,685/9,278 branch opportunities. These counts measure software exercise. The qualification decision also
requires the independent profile and composition obligations and applies to the admitted virtual and emulated targets on
this boot.
3.5.1 The transport forecast as a worked empirical result
Quantity Fit Validation Held out
Positive / completed
connections
400/576 406/576 419/576
Observed positive
fraction
0.69444 0.70486 0.72743
Observed minus frozen
forecast 401/578
+0.00067 +0.01109 +0.03366
Brier score at the
frozen forecast
not scored 0.20815 0.19941
Largest absolute
topology-rate error
not scored 0.06665 0.08748
Excess Brier over the
best constant for that
partition
not scored 0.000123 0.001133
The positive counts among 96 connections per topology were 71, 62, 71, 73, 66 and 63 in validation and 71, 64, 69, 75, 69 and
71 in the held-out partition. The held-out positive fraction lies farther above the frozen forecast than the validation fraction.
Its lower Brier score follows from the changed event frequency at a constant forecast, while its largest topology error is larger.
The last table row is a descriptive decomposition. Its comparator uses the realized partition mean and cannot serve as a
prospective baseline.
At the frozen forecast, per-topology counts from 53 to 81 meet the topology limit of 0.15. The largest pooled Brier score
attainable under that limit is 0.26736, the continuous bound is 0.27058 and the registered Brier limit is 0.28. Any partition
that meets the topology criterion at this forecast therefore meets the Brier criterion, and only the topology criterion can
add a rejection. The registered decision is unchanged. The predictive count interval was 57 to 76 for every topology, and
every observed count lay inside it. The posterior interval for the common rate under Beta(401, 177) was 0.65561 to 0.73066.
A forecast frozen at the fit frequency 0.69444 changes each Brier score by at most 0.000045. The result shows that the
fitted rate transfers across these groups under the acceptance rule. Showing the value of contextual modeling would require
frozen pooled and loss-stratified forecasts scored on the same later observations. The retained records hold one outcome per
connection in collection order, and the registered design fixes which loss level each block of a topology used. A retrospective
tabulation by loss level follows.
Partition Positive at 1.5% loss Positive at 4.5% loss
Fit 173/288 (0.601) 227/288 (0.788)
Validation 172/288 (0.597) 234/288 (0.812)
Held out 185/288 (0.642) 234/288 (0.812)
The two loss levels differ in every partition, so the pooled rate describes a mixture fixed by the balanced design. Forecasts
frozen from the fit blocks at each loss level are 0.60000 and 0.78621. Scored on the same later connections they give Brier
scores of 0.19680 in validation and 0.19228 in the held-out partition. The loss-level forecasts score lower than the pooled
forecast in both later partitions. No forecast was registered by loss level before collection, so this comparison is descriptive.
A prospective test needs the stratified forecast and its acceptance rule fixed before new topologies are opened.
25
Active Computeference Bayesian models of the computer stack
Whole-stack qualification on one VM boot
Virtual and emulated targets  ·  Transport calibration  ·  6 fit / 6 validation / 6 held-out groups  ·  96 connections per topology
PASSED
Whole-stack decision
30/30
Profiles qualified
5/5
Compositions qualified
95.6704%
Combined audited coverage  ·  64 inputs
95.5% release gate
Statements 25,366/26,314
Branches 8,685/9,278
Combined 34,051/35,592
Hardware, kernel & storage
 ID
Modeled subsystem
N
R
E
C
Q
H01
ISA & assembly
P
P
P
P
P
H02
ISA alternatives
P
P
P
P
P
H03
CPU microarchitecture
P
P
P
P
P
H04
Cache & memory ordering
P
P
P
P
P
H05
Firmware & boot
P
P
P
P
P
H06
Devices & bus I/O
P
P
P
P
P
H07
Interrupts, DMA & IOMMU
P
P
P
P
P
H08
Machine integration
P
P
P
P
P
H09
Syscalls & processes
P
P
P
P
P
H10
Scheduling & time
P
P
P
P
P
H11
Virtual memory
P
P
P
P
P
H12
Filesystems
P
P
P
P
P
H13
Block storage & NVMe
P
P
P
P
P
H14
Kernel assurance
P
P
P
P
P
Software & network services
 ID
Modeled subsystem
N
R
E
C
Q
S01
Compiler semantics
P
P
P
P
P
S02
GC & JIT
P
P
P
P
P
S03
WebAssembly
P
P
P
P
P
S04
Ethernet & link
P
P
P
P
P
S05
IP & routing
P
P
P
P
P
S06
TCP/UDP transport
P
P
P
P
P
S07
QUIC
P
P
P
P
P
S08
DNS & time
P
P
P
P
P
S09
TLS & identity
P
P
P
P
P
S10
HTTP & APIs
P
P
P
P
P
S11
Relational databases
P
P
P
P
P
S12
Key-value stores
P
P
P
P
P
S13
Consensus
P
P
P
P
P
S14
Observability
P
P
P
P
P
S15
Hypervisors
P
P
P
P
P
S16
Containers
P
P
P
P
P
Profile targets  ·  16 virtual  ·  14 emulated
N  Native conformance     R  Reference calibration     E  Empirical calibration
C  Negative controls          Q  Profile qualified             P  Passed     ×  Unmet
Cross-layer compositions
Collected
Assessed
Boot chain
 P
P
DMA / IOMMU
 P
P
Request path
 P
P
Retry path
 P
P
Storage crash
 P
P
Retry custody verified. 4 digest roles, 8 capabilities, 6 negative controls.
S06  ·  Fit passed  ·  Validation passed  ·  Held-out passed  ·  Empirical calibration passed.
Readback  ·  18 topologies  ·  1,728 connections  ·  90/90 native predicates  ·  Pooled forecast 0.69377
S06 observations by topology
Red line  Frozen forecast 69.38%   ·   Shaded band  ±15 percentage points
Validation  ·  Brier 0.208  ·  Worst error 6.66 pp
50%
60%
70%
80%
90%
01
71/96
02
62/96
03
71/96
04
73/96
05
66/96
06
63/96
Held-out  ·  Brier 0.199  ·  Worst error 8.75 pp
50%
60%
70%
80%
90%
01
71/96
02
64/96
03
69/96
04
75/96
05
69/96
06
71/96
Execution source
9833e9a7e6c3b3a4c8bc04918208cd2f40294379f30978a328c7e17d68b06bbc
VM boot
6bea6c0a-393b-478f-b1e3-43077b5bfaa5
Assessor record
4c2c3bf6-894c-420b-b230-f8f422a5bfa6
Figure 9: Qualification for the admitted virtual and emulated targets on one dedicated VM boot. Profile rows report four assessor
obligations and the qualification decision. Composition rows report collection and assessment. The coverage denominator combines
statements and branch destinations. In the S06 panels, circles mark observed positive-connection fractions and the labels give the
counts. The red line is the forecast frozen from fit. Shading shows the per-topology tolerance of plus or minus 15 percentage points
around that forecast. Matching ordinals identify different topologies in the two partitions.
26
Active Computeference Bayesian models of the computer stack
3.6 A worked source-to-result example
The synthetic resource-control model N065 stores its emission matrix as 𝐴𝑜,𝑠. Its loader transposes those axes to
emission[s,o]. The likelihoods of a normal observation in the healthy and overloaded states are therefore0.95 and 0.10.
Starting from prior𝐷 = (1/2, 1/2), normalization gives posterior probability(0.10/2)/(0.95/2 + 0.10/2) = 2/21 for overload
after this observation. These authored probabilities describe a mathematical test case.
4 Discussion
4.1 What source-to-posterior agreement establishes
The study establishes a bounded relationship between declared GNN sources and the reported numerical calculations. Source
admission alone would show only that a parser and contract checker accepted a document. Independent output comparisons
add a different claim: the specified computation agrees with the stated reference on the supplied cases. The joint frontend
adds explicit regime ownership and source-mapped component connections. None of these claims implies that the native
observation contract is adequate or that a selected model forecasts a target workload well.
Posterior concentration must be interpreted within the hypotheses provided. A large high-regime probability can coexist with
inadequate alternatives, dependent measurement errors or a misspecified likelihood. Bayesian workflow therefore requires
model criticism beyond inference diagnostics [Gelman et al., 2020]. Posterior predictive discrepancies must preserve trial
units, context and missingness [Gelman et al., 1996]. Proper scoring rules evaluate supplied predictive distributions [Gneiting
and Raftery, 2007], while calibration and sharpness concern their relation to outcomes [Gneiting et al., 2007]. Misspecified
and dependent-data convergence results require assumptions that cannot be inferred from a concentrated posterior [Shalizi,
2009].
The complete parameter register helps reveal distinctions that a simplified stack picture conceals. A static unknown rate
differs from a dynamic state. A preference vector differs from a process likelihood. The source-defined unit of observation
differsfromabooleanemittedbyawholeprobe. Asupportedprobabilitysmallerthanfloatingrangediffersfromanimpossible
outcome. Retaining these distinctions is necessary for interpreting the computation, even when the implementation returns
a valid JSON object.
4.2 Projection, hierarchy and intervention-preserving semantics
A deterministic observation projection𝑓 ∶ 𝑋 → 𝑌 induces a pushforward; a stochastic map requires an explicitly normalized
kernel:
𝑞𝑌 (𝑦) = ∑
𝑥∶𝑓(𝑥)=𝑦
𝑞𝑋(𝑥), 𝑞 𝐾𝑌 (𝑦) = ∑
𝑥
𝐾(𝑦 ∣ 𝑥)𝑞 𝑋(𝑥), ∑
𝑦
𝐾(𝑦 ∣ 𝑥) = 1. (4.1)
Equation (4.1) gives two mathematical contracts that a typed system interface could satisfy. Relating dynamics would
additionally require compatible clocks, resets and transition preservation. A Markov-morphism claim would need an admitted
map and commuting transition laws, rather than a domain label. Relating interventions imposes further causal-abstraction
conditions [Beckers and Halpern, 2019, Pearl, 1995]. No such global causal-preservation theorem is claimed here.
The pinned AILM source illustrates why the implemented connection must be named: six linguistic levels communicate
through seven scheduled channels, with bridges and reset conditions [Friedman, 2026a]. Local conditional updates do not
establish globally exact inference. Active Computeference’s selected observation factors and authored joints concern a dif-
ferent system and different operational contracts. Neither project transfers empirical success to the other. Compositional
distributional semantics likewise asks which structures and operations a meaning map preserves [Coecke et al., 2010]; a
shared diagram style is not that preservation result. Composition of stochastic kernels and deterministic copying have precise
meanings in Markov categories, where drawing a second observation from a rate and duplicating the latent rate are distinct
operations [Fritz, 2020].
4.3 Five operational composition scopes and their probability-model obligations
The source registry makes useful operational connections without assigning each one a conditional distribution. Its 5 required
composition families contain 30 obligations. These are separate from the 148 selected profile capabilities and the 2 authored
probability joints. The following reading preserves what the registry actually requires.
Several totals in this paper count different objects, and none is a subtotal of another.
Count Object counted Where it is decided
148 Selected profile capabilities Source registry of required
capabilities
30 Composition obligations in 5
families
Source registry; each composition
has its own collection and
assessment
27
Active Computeference Bayesian models of the computer stack
Count Object counted Where it is decided
125 Scientific qualification decisions Four claim dimensions for each of
30 profiles, plus one per
composition
90 Native predicates of the transport
profile
Independent readback of the S06
cohort
5,194 Named checks passed by the
mathematical witness
Per-case predicates on production
responses
5,071 Scalar entries compared with
reference values
Numerical entries inside those cases
A named check can contain many scalar comparisons, and a qualification decision rests on native predicates and observations
that the mathematical witness never sees.
Of those obligations, 29 have an authored membership that links them to a selected profile capability. The remaining
obligation, storage:runtime, is owned by its composition alone. The storage collector runs on CPython, the selected
managed-runtime profile concerns JVM collection and compilation, and no equivalence between the two runtimes is asserted.
Its evidence is the Storage composition’s own collection and assessment record. A family-level pass therefore rests on 30
located obligations, of which this one has composition-only ownership.
Composition Source-required connection and retained unit
Storage Runtime, syscall, ext4 and block-device behavior must be
related to a crash and recovered state; a return value alone
does not establish post-crash durability.
Request Naming, TLS, service, transport, kernel and virtual-network
records must be related to a correlated response.
DMA CPU memory ordering, fault attribution, privilege,
interrupts and ABI transfer must be checked alongside
concurrent DMA progress.
Boot Firmware topology, memory ownership and
operating-system handoff need compatible witnesses;
independent executions cannot be relabeled one continuous
trace.
Retry Retries, backpressure, cancellation, reset races, GC pauses,
database aborts, contention and uncertain clocks define a
cross-component history requirement.
In these routes a scheduler resolves choices that no probability law here describes. Probabilistic automata keep probabilistic
transitions apart from scheduler choices, and the information available to a scheduler can induce dependence across composed
components [Lynch et al., 2007]. Consensus is one example. Raft separates election, log replication and safety, and the S13
trial tests bounded recovery of client-visible progress after a leader loss [Ongaro and Ousterhout, 2014]. In the Request route
the TLS handshake travels in QUIC CRYPTO frames and QUIC takes over the record-layer functions, so the transport and
security records are not separable layers [Thomson and Turner, 2021].
These requirements identify observations and semantic predicates that a connected model would have to respect. Concurrent-
object semantics offer one precise example: linearizability relates an invocation/response history to a legal sequential history,
preserving the order of nonoverlapping operations [Herlihy and Wing, 1990]. It does not by itself establish crash durability or
a probabilistic failure rate. Temporal action specifications likewise describe allowed state changes and correctness relations
rather than automatically assigning probabilities to nondeterministic choices [Lamport, 1994]. Thus an operational contract
can constrain a future𝐾𝑢 or 𝑔𝛾 without uniquely identifying either.
The bundle interface also makes semantic refinement obligations discoverable. For an ISA or memory-ordering profile, the
reference semantics constrains permitted instruction or litmus histories. For an operating-system interface, the relation may
preserve a return value, fault, descriptor or observable event at a stated abstraction boundary. Compiler preservation must
name the source and target languages and their memory assumptions. Storage recovery must include its crash model; a
network path must identify packet and service observation points. The cited ISA, kernel, compiler, filesystem and network
formalisms supply concrete examples of these different contracts [Armstrong et al., 2019, Gu et al., 2016, Ševčík et al., 2013,
Chen et al., 2015, Anderson et al., 2014]. The present bundles retain pointers and selected event laws; they do not claim that
those external proof developments have been integrated into a new stack-wide verification theorem.
Uniformity is therefore valuable at the component interface. Every selected profile can expose its operational assumptions,
selected query, matrix roles and validation record in the same record shape. Uniformity of physical probability laws is a
separate modeling choice. Assigning a Bernoulli variable to every integer state field would lose instruction values, address
relationships, ordering and recovery histories without supplying the missing observation law. An informative extension instead
specifies a richer state or history, defines its connection to the existing observable and evaluates the resulting model under
that contract. The five required composition scopes provide concrete places to undertake that work; the existing finite-regime
and product joints demonstrate two explicit probability-law choices rather than a default law for every scope.
28
Active Computeference Bayesian models of the computer stack
The commuting conditions in Equation (2.15) say what an exact state-space connection would add. If two native states map
to the same abstract state but yield different aggregate next-state distributions under an admitted action, a single memoryless
coarse kernel cannot represent both. The alternatives are to refine the abstract state, retain relevant history, condition on
an additional mode, or state and assess an approximation. Equal one-step marginal distributions alone do not guarantee
preserved filtering or multi-step predictions. An observation projection can discard the information needed to make the
projected process Markov. Even the exact selected-rate model illustrates this point: its two-observation conditional table
does not become an iterable observed-process transition law after the rate has been marginalized.
For a suitable finite model, the proof obligation is concrete. The first equality in Equation (2.15) makes projected prediction
agree for every fine belief. The emission equality makes each event likelihood equal within each aggregate. Summing the
fine posterior over a block then gives the coarse posterior, with the same evidence normalizer whenever that normalizer is
positive. Policy transfer needs the action and objective conditions in addition. Causal claims need compatible interventions
beyond this observational/controlled-kernel calculation [Beckers and Halpern, 2019, Pearl, 1995].
Assume-guarantee verification supplies another disciplined connection mechanism: a component guarantee is derived under
an explicit environment assumption and combined through stated proof rules [Kwiatkowska et al., 2010]. These composition
requirement lists are not already such proofs. Nor does multiplying independently fitted event rates establish their assump-
tions. Translating fault trees into Bayesian networks is a precedent in which Boolean events and gate semantics specify a
joint dependability model, and each operational route here would need an equally explicit rule before an end-to-end failure
probability is estimated [Bobbio et al., 2001]. The useful next step is to choose a bounded composition, define its joint history
and action/observation interface, and test the corresponding conservation, ordering and recovery predicates before estimating
a connected stochastic law.
A useful next connection can therefore begin with one typed route rather than with a larger unlabeled graph. For a device-
backed file operation, the proposed model must identify which buffer state, mapping, completion and recovered bytes are
observed, and which intermediate information remains unavailable. For a network request, it must relate transport events
to the application response under a declared workload. These are choices about state, history and measurement. Existing
rate posteriors can then be used only where their event definitions and populations match the new model. The 60-coordinate
selected law remains a precise mathematical object while the native architecture retains richer, incompletely modeled state.
Diagram detail helps expose this gap and specify the next assessment; it does not close it by adding arrows.
4.4 System identification, observer information and predictive adequacy
A connected Bayesian model separates uncertainty about a current state from uncertainty about the law governing it. Condi-
tioning on a supplied transition matrix estimates state under that matrix. Learning the matrix instead requires an identified
parameterization, informative input-output data and an assessment of model error; system-identification methodology treats
these as substantive design choices [Ljung, 1999]. Workload, policy, reset and measurement rules determine which state and
parameter distinctions can be learned. The present authored regimes and selected Beta priors do not constitute identification
of a hidden physical operating mode.
Observer adequacy is equally structural. Missing data and sensor-network loss can alter an estimator’s covariance behavior
even when the filter recursion is correct [Sinopoli et al., 2004]. CPS monitoring research also shows that some attack or
unknown-input effects can remain indistinguishable under a given system and observation structure [Pasqualetti et al., 2013].
These results motivate explicit observability and information assumptions; they do not certify detection performance for
the present collectors. Retaining a source-consistent event value establishes less than demonstrating that the observation
interface distinguishes every operational case needed by a model or controller.
Bayesian computational validation, operational conformance and empirical model assessment can therefore reinforce each
other through named interfaces. Source admission fixes the law evaluated. Independent mathematical comparisons assess its
computation. Operational protocols constrain what observations mean. Identification and predictive checks assess whether
the law is informative for its intended use. The connection is constructive: each activity supplies an input or premise to the
next, with its own retained failure conditions and experimental units.
The S06 example makes the distinction concrete. Three backend routes evaluate the same admitted observations, so their
agreement checks the numerical evaluation of the forecast and scores. The newly created topology groups supply the empirical
repetitions for that one VM boot. A generalization claim across kernels or host configurations would need replication at those
levels. The whole-stack assessor’s exact coverage result measures execution reach of the admitted Python source and supplies
a separate input to its conjunction of scientific obligations.
4.5 Qualification limits under distribution shift and incomplete observation
4.5.1 Declared absence and missing observation
An output can be absent by the specification of an interface or unobservable because the monitor did not establish an eligible
trial. Tretmans makes quiescence observable in an input–output transition model. For a prescribed setℱ of suspension
traces, an implementation𝐼 conforms to specification𝑆 under the corresponding output relation if
∀𝜎 ∈ ℱ, out(𝐼 after 𝜎) ⊆ out(𝑆 after 𝜎). (4.2)
Here the output set can include specified quiescence. An uninstrumented path, an unavailable probe tool or an unclosed
observation window cannot establish that quiescence occurred. Equation (4.2) supplies a reference criterion for designing
29
Active Computeference Bayesian models of the computer stack
future complete interface tests. The VM assessment evaluates its prespecified probes and negative controls under the declared
workloads [Tretmans, 1996].
For the assessed request composition, relating a request, application state and response requires observations at the declared
handoffs. A negative control measures the checker’s response to a specified perturbation. Its relevance to other fault models
depends on the observation windows and the distinctions those observers can resolve.
The authored factorization is a scientific assumption. Shared boot states, queues, resource limits or collector faults can
correlate native trials within and across profiles. Independent priors do not establish independent experimental units. Native
assessment must therefore prespecify populations and references, retain unsuccessful attempts, and separate fitting, validation
and held-out use at the intended unit of generalization. Uncertainty under dataset shift motivates renewed evaluation after
relevant workload or configuration changes [Ovadia et al., 2019].
Time-indexed workloads can carry previous interventions through caches, queues and outstanding requests. Switchback
designs formalize how a treatment’s duration and carryover affect comparisons on a shared unit [Bojinov et al., 2023]. This
analysis motivates treating the declared workload group and retained reset boundary as the unit of generalization. The
retained cohort estimates its specified event laws under the registered groups.
Alvaro and colleagues demonstrate a bounded search driven by the derivation of a successful output. Their fault specification
sets limits on execution length, message loss and crashes [Alvaro et al., 2015]. A future composition study could use a similar
starting point by defining one success event and collecting the input, handoff and recovery records that support it. For a
storage route, a test could then interrupt a selected handoff and check the recovered bytes against the write’s durability
obligation. Such discovery runs would have their own fault bounds and controls. The present finite cases support only the
composition predicates actually assessed.
Feedback-driven fault reproduction uses causal and runtime information to choose the location and timing of an injected fault
[Pan et al., 2024]. That objective differs from the acceptance decision for a fixed cohort. The original composition protocol
keeps its cases and adjudication rules fixed, so later development experiments can investigate a gap while the original outcome
stays visible.
Shifted log-sum-exp and softmax expressions are mathematically equivalent under exact arithmetic but can have different
roundingbehavior[ Blanchardetal. ,2021]. Centeringreducesparticularrangehazards; itisnotauniversalaccuracyguarantee.
The independent checks therefore examine support, relative log weights, normalization and any floating projection separately.
The mathematical checks are finite. Exact reference arithmetic can verify selected quantities without establishing universal
floating-input support, every code path or a generic theorem about inference. Simulation-based calibration would require
a new, retained repeated-simulation protocol [Talts et al., 2018, Modrák et al., 2025]. Native empirical adequacy requires
measurementsunderanindependentlyassessablecontract. Neitherissuppliedbyappendingabibliographyentryorincreasing
the test count.
Comparing performance across systems would require an explicit timing protocol that binds workload, runtime, source and
measurement conditions. The model traces record durations only for their mathematical calls.
A whole-stack decision concerns the original admitted configuration and its declared assessment domain. Bounded compiler,
ISA, network or storage witnesses cannot fill missing composition or observer obligations. Re-admitting retained artifacts
and regenerating the same source-bound summaries exercise computational reproducibility. Establishing robustness under
changed conditions or replication with newly collected data requires a separately designed assessment [National Academies
of Sciences, Engineering, and Medicine, 2019]. Even a passing virtual or emulated cohort decision leaves physical-target
qualification outside its scope.
4.5.2 Replaying evidence and testing a changed workload
An independent replay evaluates the same retained observations and frozen reference procedures. A replay discrepancy can
expose a difference in evidence representation or assessment. New workload, event definitions or grouping require a new
admitted protocol with fresh validation and held-out groups. Selecting a change after inspecting held-out results introduces
adaptive reuse [Dwork et al., 2015]. Replication under a changed protocol therefore starts with its own declared workload,
grouping and acceptance rule.
5 Conclusion
Active Computeference links 30 computing-stack contracts to executable GNN queries, source-owned parameters and check-
able evidence. The selected product explains how 60 static rate coordinates generate two sets of observations. The shared-
regime model shows where a further dependence must be declared. Independent numerical comparisons assess the imple-
mented laws, and the admitted VM assessment tests the observations and cross-layer compositions that those source models
alone cannot establish. Together the model register and qualification records let readers inspect the path from an interface
event to a likelihood and from a test result to the claim it supports. The empirical findings apply to the admitted virtual
and emulated configuration.
5.1 Data and code availability
This edition includes the standalone LaTeX source, bibliography and figure assets. The manuscript reports source-bound
mathematical comparisons and observations from the admitted virtual and emulated targets. A source digest identifies
30
Active Computeference Bayesian models of the computer stack
execution inputs and differs from a Git commit. Repeating native observations requires the dedicated lab configuration. Cite
the exact artifact used [Smith et al., 2016].
A Component Models of the Computer Stack
Every row uses the same ComputingStackComponentModel structure: native operational state and interface, an observation
contract, an executable C-coordinate binary-rate law, source matrices and retained case-level validation. A scalar query is
C=1. The operational GNN view records interface obligations; the selected probability model supplies its numerical law.
The complete machine-readable registry is structure/component-models.json. Required capabilities remain obligations rather
than inferred qualification.
The assessment and trial rows in this appendix come from the earlier dedicated-VM cohort on execution source9833e9a7e6c3
and boot 6bea6c0a. The executable sources and matrices describe the current edition.
A.1 H01 — ISA and assembly
System area: CPU, instruction set, registers, traps.
Native state: PC; integer/FP/vector registers; CSRs; privilege; exception state.
Interface boundary: Instruction bytes; fetch; architectural step; traps; memory requests/responses.
Executable GNN query: N010, models/queries/H01_trap_frequency.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h01",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
0
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one attempted instruction in a pinned ISA/profile and initial architectural state
Retained observable: instruction identity, trap class and completed-attempt outcome
One: the native architectural attempt reports a precise trap in the declared class
Zero: the attempt retires without that trap
Discarded native state: register/memory detail beyond the independently retained native trace; timing, microarchitecture
and multicore ordering
Native contract: Selected ISA base and exact extension set; bit-vector semantics; defined/unspecified behavior
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 1/74; validation 1/74; held out 1/74. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H01.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
instruction_word[1] type=integer
pc[1] type=integer
exception_code[1] type=integer
Interface/obligation edges:
instruction_word>pc:native_interface
pc>exception_code:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H01:rv32i-unprivileged
H01:architectural-state
H01:alignment-and-traps
H01:sail-or-spike-differential
A.2 H02 — Alternative ISA profiles
System area: CPU, alternative instruction sets.
Native state: Architecture-specific registers; privilege; translations; feature discovery.
Interface boundary: x86 instruction/exception interfaces; Arm A-profile instructions and system registers.
31
Active Computeference Bayesian models of the computer stack
Executable GNN query: N050, models/queries/contextual/H02_isa_mismatch.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h02",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
1,
2
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: aarch64, x86_64
T rial: One trial is one completed same-architecture native program with exactly six uint64 checkpoints. Word 0 is the
least significant 64 bits of a lossless uint384 comparison tuple; addition/XOR/shift/signed-branch/RAM/sign-extension are
retained individually in raw evidence. 24 actual programs per architecture per phase are required, independently of the
number of words.
Retained observable: paired target/reference outcome plus exact mismatch predicate
One: declared architectural values or exception outcomes disagree
Zero: the declared architectural comparison agrees exactly
Discarded native state: architectural state outside the comparison map, microarchitectural effects and any cross-ISA
equivalence
Native contract: Intel SDM or Arm DDI0487 plus implementation-specific feature/errata profile
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit aarch64 0/24, x86_64 0/24; validation aarch64 0/24, x86_64 0/24; held out aarch64
0/24, x86_64 0/24. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/H02.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
architecture_profile[1] type=integer
instruction_word[1] type=integer
fault_code[1] type=integer
Interface/obligation edges:
architecture_profile>instruction_word:native_interface
instruction_word>fault_code:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H02:aarch64-integer
H02:aarch64-branch
H02:aarch64-memory
H02:x86-64-integer
H02:x86-64-branch
H02:x86-64-memory
H02:declared-target-identities
A.3 H03 — Microarchitecture and performance
System area: CPU, microarchitecture, performance counters.
Native state: ROB; rename map; predictors; execution units; queues; speculative state.
Interface boundary: Issue; dispatch; retirement; branch prediction; load/store queues.
Executable GNN query: N051, models/queries/contextual/H03_retirement_stall.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h03",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
3,
4
],
"alpha": [
1.0,
1.0
],
32
Active Computeference Bayesian models of the computer stack
"beta": [
1.0,
1.0
]
}
Ordered contexts: o3-classic, o3-ruby
T rial: One trial is one disjoint 16-simulator-cycle O3PipeView retirement window. A window begins at floor(first-
retire/width)*width; observation ends at the first window boundary strictly after the last retire. Zero retired instructions is
1; a positive delta is 0. All instruction timestamps must be conserved.
Retained observable: window identity, retirement delta and verified counter availability
One: the selected retirement counter records zero retired instructions in that window
Zero: at least one instruction retires in that window
Discarded native state: ROB/rename/predictor state, causal source of stalls and physical power/electrical behavior
Native contract: ISA retirement contract plus explicitly chosen implementation timing model
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit o3-classic 20/144, o3-ruby 16/184; validation o3-classic 10/64, o3-ruby 8/80; held out
o3-classic 20/416, o3-ruby 16/592. No selected trial was unresolved. Attempts made before selection are not in the retained
records.
Operational GNN contract view: models/layers/H03.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
retired_instructions[1] type=integer
cycle_counter[1] type=integer
branch_misses[1] type=integer
Interface/obligation edges:
retired_instructions>cycle_counter:native_interface
cycle_counter>branch_misses:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H03:pinned-gem5-cpu-configuration
H03:architectural-correspondence
H03:scoped-performance-projection
A.4 H04 — Caches coherence and shared-memory ordering
System area: CPU caches, coherence, shared-memory ordering.
Native state: Cache tags/data; ownership states; store buffers; per-location coherence order.
Interface boundary: Read/write/atomic/fence events; coherence messages; eviction/writeback.
Executable GNN query: N013, models/queries/H04_weak_allowed_outcome.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h04",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
5
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one completed instance of a named memory-model litmus on a declared target
Retained observable: the completed litmus outcome and independently classified allowed-outcome label
One: the prespecified weak but model-allowed outcome predicate is observed
Zero: another classified model-allowed outcome is observed
Discarded native state: complete coherence histories, speculation and all unobserved outcomes
Native contract: ISA memory model distinct from cache-coherence protocol and language/kernel memory model
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/16; validation 0/16; held out 0/16. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
33
Active Computeference Bayesian models of the computer stack
Operational GNN contract view: models/layers/H04.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
memory_address[1] type=integer
access_kind[1] type=integer
coherence_order[1] type=integer
Interface/obligation edges:
memory_address>access_kind:native_interface
access_kind>coherence_order:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H04:gem5-ruby-coherence
H04:herd-memory-model-litmus
H04:separate-coherence-ordering-obligations
A.5 H05 — Firmware boot and discovery
System area: firmware, boot, hardware discovery.
Native state: Boot phase; service availability; tables; device descriptions; power state.
Interface boundary: Reset; firmware services; boot handoff; memory map; ACPI/Devicetree discovery.
Executable GNN query: N040, models/queries/contextual/H05_boot_handoff_failure.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h05",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
6
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:One trial is one bounded EDK2-to-minimal-next-stage boot/handoff attempt with complete raw contract witnesses. A
lossless 13-word tuple (832-bit unsigned integer) retains stale-key status, ExitBootServices status,fresh map retrieval status/
version,kernel descriptor count/checksum,pre/post-handoff enabled CPU count,post-exit BootServices call count,map extent/
stride,next-stage marker count,and actual QEMU exit status.
Retained observable: thirteen exact raw handoff contract words plus the complete refreshed memory descriptor inventory;
count/checksum recomputed independently
One: the named firmware-to-next-stage handoff violates the independently checked contract
Zero: the selected handoff satisfies the declared checks
Discarded native state: full firmware state, unrelated tables, secure-boot trust chain and later operating-system behavior
Native contract: UEFI boot/runtime services; ACPI platform contract; Devicetree format and per-device bindings
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/16; validation 0/16; held out 0/16. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H05.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
boot_phase[1] type=integer
service_id[1] type=integer
handoff_address[1] type=integer
Interface/obligation edges:
boot_phase>service_id:native_interface
service_id>handoff_address:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H05:qemu-edk2-boot
H05:topology
H05:memory-map
H05:service-lifetime
H05:reset
34
Active Computeference Bayesian models of the computer stack
A.6 H06 — Devices buses and virtual I/O
System area: devices, buses, virtual I/O.
Native state: Device registers; queue ownership; negotiated features; reset/error state.
Interface boundary: MMIO/PIO; configuration space; queue descriptors; notifications; completions.
Executable GNN query: N052, models/queries/contextual/H06_descriptor_error.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h06",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 3,
"rate_indices": [
7,
8,
9
],
"alpha": [
1.0,
1.0,
1.0
],
"beta": [
1.0,
1.0,
1.0
]
}
Ordered contexts: normal-descriptor, malformed-head, queue-overflow
T rial: This explicit extension admits three distinct native operation units with separate parameters. normal-descriptor:
one actual used-ring completion, including completion-before-reset; compare the raw ID,length,address,flags,next,ownership-
epoch,occurrence-count,status tuple against independently retained submission/length/ownership values. malformed-head
and queue-overflow: one queue publication with an attributable DEVICE_NEEDS_RESET terminal notification, never
COUNT copied descriptor trials. For these latter contexts raw status 64 differs from the explicit non-error baseline 0 and
y=1 records the attributed error notification; it does not mean erroneous device behavior.
Retained observable: exact per-descriptor submitted/used ID,length,address,flags,next,epoch/uniqueness/status and in-
dependent retained ELF64 buffer layout; or one terminal queue notification with actual head/index/capacity
One: normal-descriptor: raw completion/ownership tuple differs or device-error bit is set; malformed-head/queue-overflow:
one attributed DEVICE_NEEDS_RESET notification
Zero: normal-descriptor: all independently referenced completion/ownership fields agree and no device-error bit; incomplete
terminal operations remain missing
Discarded native state: full device internal state, electrical/link fidelity and unrelated queues
Native contract: Selected device datasheet plus bus transport; Virtio feature negotiation and queue rules
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit normal-descriptor 0/128, malformed-head 64/64, queue-overflow 64/64; validation
normal-descriptor 0/256, malformed-head 64/64, queue-overflow 64/64; held out normal-descriptor 0/384, malformed-head
64/64, queue-overflow 64/64. No selected trial was unresolved. Attempts made before selection are not in the retained
records.
Operational GNN contract view: models/layers/H06.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
register_address[1] type=integer
queue_id[1] type=integer
completion_id[1] type=integer
Interface/obligation edges:
register_address>queue_id:native_interface
queue_id>completion_id:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H06:virtio-split-queues
H06:feature-negotiation
H06:descriptor-ownership
H06:malformed-requests
H06:reset
A.7 H07 — Interrupts DMA and IOMMU
System area: interrupts, DMA, IOMMU.
Native state: Pending/active interrupts; aﬀinity; descriptors; buffer ownership; IOMMU mappings.
Interface boundary: IRQ/MSI delivery; mask/ack; DMA map/unmap/sync; IOVA translation.
35
Active Computeference Bayesian models of the computer stack
Executable GNN query: N053, models/queries/contextual/H07_dma_permission_fault.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h07",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 4,
"rate_indices": [
10,
11,
12,
13
],
"alpha": [
1.0,
1.0,
1.0,
1.0
],
"beta": [
1.0,
1.0,
1.0,
1.0
]
}
Ordered contexts: translated-write, read-only-write, revoked-write, remapped-write
T rial: One trial is one actual device-to-RAM 64-byte EDU write under the named SMMUv3 mapping epoch. translated-
write/read-only-write/revoked-write/remapped-write each has its own parameter. The initial RAM-to-device load is setup
and supplies no trial. Per-request command,status,event-producer-before/after,SID,IOVA,epoch and destination bytes are
retained.
Retained observable: DMA request identity, mapping identity and attributed permission-fault/completion outcome
One: an independently attributed DMA translation or permission fault occurs
Zero: the permitted DMA completes without that fault
Discarded native state: physical bus timing, cache-coherency state, unrelated interrupts and unobserved translations
Native contract: Architecture interrupt-controller specification; Linux DMA API; bus/device ordering
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit translated-write 0/64, read-only-write 64/64, revoked-write 64/64, remapped-write
0/64; validation translated-write 0/64, read-only-write 64/64, revoked-write 64/64, remapped-write 0/64; held out translated-
write 0/64, read-only-write 64/64, revoked-write 64/64, remapped-write 0/64. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H07.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
interrupt_id[1] type=integer
dma_address[1] type=integer
ownership_epoch[1] type=integer
Interface/obligation edges:
interrupt_id>dma_address:native_interface
dma_address>ownership_epoch:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H07:virtual-interrupt-delivery
H07:dma-flow
H07:address-domains
H07:iommu-mapping-lifetime
H07:visibility
H07:completion-ordering
A.8 H08 — Functional machine integration and replay
System area: whole-machine integration, replay.
Native state: Guest architectural/device state; replay event position.
Interface boundary: Guest instructions; clocks; virtual devices; external nondeterministic input.
Executable GNN query: N017, models/queries/H08_replay_mismatch.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h08",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
14
36
Active Computeference Bayesian models of the computer stack
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one completed record/replay pair with an independently declared observable comparison
Retained observable: recording identity, replay identity and exact observable match result
One: the replayed trace/state observable differs from its recorded counterpart
Zero: the declared observable comparison matches exactly
Discarded native state: all unselected state, unsupported devices and cycle timing
Native contract: Selected QEMU machine/device configuration and guest ABI
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/16; validation 0/16; held out 0/16. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H08.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
guest_pc[1] type=integer
virtual_clock[1] type=integer
replay_position[1] type=integer
Interface/obligation edges:
guest_pc>virtual_clock:native_interface
virtual_clock>replay_position:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H08:pinned-qemu-machine
H08:admitted-devices
H08:recorded-external-inputs
H08:deterministic-replay
A.9 H09 — System calls and process interfaces
System area: operating system, system calls, process ABI.
Native state: Tasks; descriptors; signal masks; return/error state; namespace context.
Interface boundary: Syscall entry/exit; signals; file descriptors; IPC; credentials.
Executable GNN query: N054, models/queries/contextual/H09_syscall_errno.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h09",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
15,
16
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: valid_pipe_read, invalid_descriptor_read
T rial:one completed read invocation in one explicitly selected valid-pipe or invalid-descriptor context
Retained observable: invocation identity, return value and errno only when the return contract says errno is meaningful
One: the invocation returns its documented failure indicator with a selected errno
Zero: the invocation returns its declared success result
Discarded native state: complete task/kernel state and latency
Native contract: POSIX source-level interfaces plus Linux-specific syscall ABI and selected kernel behavior
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
37
Active Computeference Bayesian models of the computer stack
T rials, event one over observed: fit valid_pipe_read 0/128, invalid_descriptor_read 128/128; validation
valid_pipe_read 0/128, invalid_descriptor_read 128/128; held out valid_pipe_read 0/128, invalid_descriptor_read
128/128. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/H09.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
syscall_number[1] type=integer
process_id[1] type=integer
return_value[1] type=integer
Interface/obligation edges:
syscall_number>process_id:native_interface
process_id>return_value:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H09:named-linux-libc-abi
H09:ltp-cases
H09:errno
H09:signals
H09:blocking
H09:descriptors
H09:process-lifecycle
A.10 H10 — Scheduling synchronization and time
System area: operating system, scheduler, synchronization, time.
Native state: Runqueues; priorities; aﬀinity; virtual runtime/deadline; wait queues.
Interface boundary: Runnable/block/wake; context switch; futex/lock events; timer expiration.
Executable GNN query: N041, models/queries/contextual/H10_deadline_exceedance.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h10",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
17
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one matched CLOCK_MONOTONIC bracket around a native sched_yield call in the tracing-enabled selected work-
load; this is call service duration, not wakeup/runqueue latency
Retained observable: matched event identity, measured interval, deadline and binary exceedance
One: the validated interval exceeds that deadline
Zero: the validated interval is at or below that deadline
Discarded native state: full runqueue state, unmeasured fairness guarantees and physical timing outside the selected
target
Native contract: Selected scheduler policy and kernel configuration; explicit clock and synchronization model
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/40; validation 0/56; held out 0/72. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H10.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
task_id[1] type=integer
local_sequence[1] type=integer
wake_timestamp[1] type=integer
Interface/obligation edges:
task_id>local_sequence:native_interface
local_sequence>wake_timestamp:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H10:guest-scheduler
H10:futexes
H10:timers
H10:ftrace-observations
38
Active Computeference Bayesian models of the computer stack
H10:trace-loss-accounting
H10:workload-conditioned-latency
A.11 H11 — Virtual memory and protection
System area: RAM address space, MMU, virtual memory, protection.
Native state: VMAs; page tables; permissions; physical pages; TLBs; residency; reclaim state.
Interface boundary: mmap/munmap/mprotect; faults; page-table walks; TLB invalidation.
Executable GNN query: N055, models/queries/contextual/H11_page_fault.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h11",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
18,
19
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: permitted_read, write_to_readonly
T rial:one owned child performing exactly one classified read or write in an observed read-only mapping; access kind, actual
child PID/address-space and native VMA identity are retained
Retained observable: access identity, address-space/mapping identity and selected fault occurrence
One: the access incurs at least one independently attributed fault in the selected class
Zero: the access completes without that fault
Discarded native state: full page tables/TLB state, NUMA/reclaim policy and unrelated process faults
Native contract: ISA translation/protection rules plus Linux process-address and page-table implementation
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit permitted_read 0/128, write_to_readonly 128/128; validation permitted_read
0/128, write_to_readonly 128/128; held out permitted_read 0/128, write_to_readonly 128/128. No selected trial was
unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/H11.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
address_space_id[1] type=integer
virtual_address[1] type=integer
permission_bits[1] type=integer
Interface/obligation edges:
address_space_id>virtual_address:native_interface
virtual_address>permission_bits:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H11:protection
H11:mapping
H11:page-faults
H11:copy-on-write
H11:aliases
H11:observable-tlb-revocation
A.12 H12 — Filesystem namespace and persistence
System area: filesystem, namespace, crash recovery.
Native state: Names/inodes; descriptors/offsets; page cache; journal; durable contents.
Interface boundary: open/read/write/rename/link/unlink; fsync; directory sync; recovery.
Executable GNN query: N042, models/queries/contextual/H12_lost_acknowledged_write.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h12",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
39
Active Computeference Bayesian models of the computer stack
"rate_indices": [
20
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:onecompletedcrash/recoveryexperimentafterthecompletewrite/file-fsync/rename/directory-fsyncacknowledgement
chain; early-ACK fault controls remain separate
Retained observable: acknowledgement, failure epoch, required byte digest and independently checked recovery outcome
One: recovery loses bytes that the selected acknowledgement/persistence contract requires to survive
Zero: the independently recovered bytes satisfy that obligation
Discarded native state: unrelated namespace/cache state and guarantees outside the selected failure model
Native contract: POSIX plus filesystem-specific persistence/recovery contract and mount options
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/8; validation 0/4; held out 0/4. No selected trial was unresolved. Attempts made
before selection are not in the retained records.
Operational GNN contract view: models/layers/H12.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
inode_number[1] type=integer
file_offset[1] type=integer
durability_epoch[1] type=integer
Interface/obligation edges:
inode_number>file_offset:native_interface
file_offset>durability_epoch:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H12:disposable-ext4
H12:namespace-content-checks
H12:bounded-crash
H12:recovery
A.13 H13 — Block storage and NVMe
System area: block storage, NVMe.
Native state: Outstanding commands; queue depths; logical blocks; volatile/durable caches; device errors.
Interface boundary: Submit/completion queues; read/write/flush/discard; block-to-device requests.
Executable GNN query: N056, models/queries/contextual/H13_command_error.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.h13",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
21,
22
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: flush, invalid_admin_opcode
T rial:one NVMe ioctl completion in one separately named flush or invalid-admin-opcode context, with native device/opcode/
namespace/ioctl identity
Retained observable: submission/completion identity and native error status
One: the selected command completion reports a named error status
Zero: the matching command completion reports success
Discarded native state: controller internals, physical media behavior, tail timing and unrelated commands
Native contract: Selected NVMe Base plus command-set and transport specifications; block-layer contract
40
Active Computeference Bayesian models of the computer stack
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit flush 0/128, invalid_admin_opcode 128/128; validation flush 0/128, in-
valid_admin_opcode 128/128; held out flush 0/128, invalid_admin_opcode 128/128. No selected trial was unresolved.
Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/H13.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
submission_id[1] type=integer
queue_depth[1] type=integer
completion_status[1] type=integer
Interface/obligation edges:
submission_id>queue_depth:native_interface
queue_depth>completion_status:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H13:virtual-block-nvme
H13:fio-verification
H13:queue-accounting
H13:flush
H13:error-behavior
H13:backing-cache-identity
A.14 H14 — Kernel assurance and security boundary
System area: kernel, security boundary, assurance.
Native state: Protection domains; authority; object ownership; trusted state.
Interface boundary: Capability/permission checks; IPC; isolation; trusted-kernel transitions.
Executable GNN query: N043, models/queries/contextual/H14_policy_false_accept.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.h14",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
23
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial: one attempted open of the prepared mode 000 resource by the named unprivileged UID, independently classified
unauthorized
Retained observable: negative authorization trial identity, oracle decision and actual grant/refusal
One: the target grants the unauthorized request
Zero: the target refuses the unauthorized request
Discarded native state: complete authority state, proof assumptions and unrelated principals
Native contract: Selected kernel security policy with explicit trusted computing base and proof assumptions
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/128; validation 0/128; held out 0/128. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/H14.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
subject_id[1] type=integer
object_id[1] type=integer
authority_bits[1] type=integer
Interface/obligation edges:
subject_id>object_id:native_interface
object_id>authority_bits:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
H14:linux-capabilities
H14:namespaces
H14:access-control-policies
41
Active Computeference Bayesian models of the computer stack
H14:negative-tests
A.15 S01 — Compiler and language semantics
System area: compiler, language semantics.
Native state: Values; objects; control flow; memory; exceptions; undefined/poison behavior.
Interface boundary: Source AST; typed IR; object code; ABI calls.
Executable GNN query: N057, models/queries/contextual/S01_compiler_divergence.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s01",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 8,
"rate_indices": [
24,
25,
26,
27,
28,
29,
30,
31
],
"alpha": [
1.0,
1.0,
1.0,
1.0,
1.0,
1.0,
1.0,
1.0
],
"beta": [
1.0,
1.0,
1.0,
1.0,
1.0,
1.0,
1.0,
1.0
]
}
Ordered contexts: gcc_gcc_O0, gcc_gcc_O2, clang_clang_O0, clang_clang_O2, gcc_clang_O0, gcc_clang_O2,
clang_gcc_O0, clang_gcc_O2
T rial:one completed separately identified aggregate-return function invocation in a pinned caller/callee/optimization build
context, with a distinct uint64 seed and exact returned uint64/uint32 pair
Retained observable: program/build identities and exact output or exception comparison
One: the selected program observables disagree with the independent reference
Zero: the declared observables agree
Discarded native state: uncompared program state, full compiler proof and arbitrary loops
Native contract: Selected language edition and target ABI; LLVM LangRef is an LLVM contract, not the C language
standard
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit gcc_gcc_O0 0/48, gcc_gcc_O2 0/48, clang_clang_O0 0/48, clang_clang_O2
0/48, gcc_clang_O0 0/48, gcc_clang_O2 0/48, clang_gcc_O0 0/48, clang_gcc_O2 0/48; validation gcc_gcc_O0 0/48,
gcc_gcc_O2 0/48, clang_clang_O0 0/48, clang_clang_O2 0/48, gcc_clang_O0 0/48, gcc_clang_O2 0/48, clang_gcc_O0
0/48, clang_gcc_O2 0/48; held out gcc_gcc_O0 0/48, gcc_gcc_O2 0/48, clang_clang_O0 0/48, clang_clang_O2 0/48,
gcc_clang_O0 0/48, gcc_clang_O2 0/48, clang_gcc_O0 0/48, clang_gcc_O2 0/48. No selected trial was unresolved. At-
tempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S01.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
source_node_id[1] type=integer
ir_node_id[1] type=integer
definedness_class[1] type=integer
Interface/obligation edges:
source_node_id>ir_node_id:native_interface
ir_node_id>definedness_class:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
42
Active Computeference Bayesian models of the computer stack
S01:defined-behavior-c-abi
S01:compiler-differentials
S01:csmith-stimuli
S01:bounded-alive2
A.16 S02 — Managed runtime; GC; JIT
System area: managed runtime, garbage collector, JIT.
Native state: Heap graph; roots; threads; monitors; compilation tiers; collector phase.
Interface boundary: Bytecode; allocation; method calls; safepoints; native FFI.
Executable GNN query: N058, models/queries/contextual/S02_gc_deadline_exceedance.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s02",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
32,
33
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: G1_32m, Serial_64m
T rial:oneindependentlyidentifiedGCPhasePausewhollycontainedinonemeasurementwindowofonenamedcollector/heap
recording; G1/32m and Serial/64m are separate contexts
Retained observable: pause identity, duration and deadline classification
One: the measured pause exceeds its prespecified deadline
Zero: the measured pause is at or below that deadline
Discarded native state: heap graph, collector internals, application semantics and JIT state outside the context
Native contract: JVM SE25 bytecode contract; implementation-specific collector/JIT behavior separately
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit G1_32m 0/102, Serial_64m 0/12; validation G1_32m 0/110, Serial_64m 0/12; held
out G1_32m 0/109, Serial_64m 0/12. No selected trial was unresolved. Attempts made before selection are not in the
retained records.
Operational GNN contract view: models/layers/S02.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
thread_id[1] type=integer
heap_bytes[1] type=integer
gc_phase[1] type=integer
Interface/obligation edges:
thread_id>heap_bytes:native_interface
heap_bytes>gc_phase:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S02:openjdk25
S02:gc-workloads
S02:jit-workloads
S02:fresh-process-repeats
S02:jfr
S02:warmup-accounting
A.17 S03 — Portable execution; WebAssembly
System area: portable runtime, WebAssembly.
Native state: Stack; store; tables; memories; module instances.
Interface boundary: Module imports/exports; linear memory; traps; host calls.
Executable GNN query: N059, models/queries/contextual/S03_wasm_trap.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s03",
"kind": "ComputingStackComponentModel",
43
Active Computeference Bayesian models of the computer stack
"probability_view": "IndependentBetaBernoulliRates",
"rates": 5,
"rate_indices": [
34,
35,
36,
37,
38
],
"alpha": [
1.0,
1.0,
1.0,
1.0,
1.0
],
"beta": [
1.0,
1.0,
1.0,
1.0,
1.0
]
}
Ordered contexts: i32_add, i32_mul, i32_xor, i32_div_u_nonzero, i32_div_u_zero
T rial:one admitted valid Core i32 module call in one separately named operation/divisor context, with exact arguments/
module identity and independently verified native value or defined trap
Retained observable: call identity and validated native trap/completion result
One: the call traps in the selected native trap class
Zero: the call completes successfully without that trap
Discarded native state: complete stack/store state, engine optimization and unrelated host behavior
Native contract: WebAssembly Core semantics plus separately chosen host/WASI contracts
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit i32_add 0/128, i32_mul 0/128, i32_xor 0/128, i32_div_u_nonzero 0/128,
i32_div_u_zero 128/128; validation i32_add 0/128, i32_mul 0/128, i32_xor 0/128, i32_div_u_nonzero 0/128,
i32_div_u_zero 128/128; held out i32_add 0/128, i32_mul 0/128, i32_xor 0/128, i32_div_u_nonzero 0/128,
i32_div_u_zero 128/128. No selected trial was unresolved. Attempts made before selection are not in the retained
records.
Operational GNN contract view: models/layers/S03.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
module_id[1] type=integer
instruction_offset[1] type=integer
trap_code[1] type=integer
Interface/obligation edges:
module_id>instruction_offset:native_interface
instruction_offset>trap_code:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S03:admitted-core-features
S03:separate-wasi-host-profile
S03:official-tests
S03:trap-checks
A.18 S04 — Network physical and link
System area: network physical/link, Ethernet, NIC.
Native state: MAC queues; retry counters; link state; channel condition.
Interface boundary: Frames; transmit/receive completion; link status; PHY observations.
Executable GNN query: N060, models/queries/contextual/S04_frame_loss.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s04",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 3,
"rate_indices": [
39,
40,
41
],
"alpha": [
1.0,
1.0,
44
Active Computeference Bayesian models of the computer stack
1.0
],
"beta": [
1.0,
1.0,
1.0
]
}
Ordered contexts: unicast, broadcast, otherhost
T rial:one accepted native frame emitted within a retained absolute 3 s AF_PACKET observation window, conditional on
its distinct destination MAC context
Retained observable: transmission identity and matched receipt/loss classification
One: the unique exact emitted frame has no timely exact-byte receive at the declared AF_PACKET observation point
Zero: exactly one matching frame is captured by the deadline with a complete zero-socket-drop observer
Discarded native state: PHY symbols, electrical effects, complete queue state and unmeasured retransmissions
Native contract: IEEE 802.3-2022 Ethernet; chosen Wi-Fi edition/amendments require additional normative audit
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit unicast 0/304, broadcast 0/304, otherhost 0/304; validation unicast 0/432, broadcast
0/432, otherhost 0/432; held out unicast 0/376, broadcast 0/376, otherhost 0/376. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S04.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
frame_id[1] type=integer
link_id[1] type=integer
sequence_number[1] type=integer
Interface/obligation edges:
frame_id>link_id:native_interface
link_id>sequence_number:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S04:virtual-ethernet-frames
S04:queues
S04:mac-behavior
S04:separate-ns3-channel-models
A.19 S05 — Internet; forwarding; routing
System area: IP, forwarding, routing.
Native state: FIB/RIB; neighbors; TTL/hop limit; fragment reassembly; BGP session state.
Interface boundary: IP datagrams; route updates; next-hop lookup; ICMP/control events.
Executable GNN query: N028, models/queries/S05_route_unreachability.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s05",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
42
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one fully classified reachability/forwarding probe under a named routing context
Retained observable: probe/route context and classified reachability outcome
One: the declared destination is unreachable under the explicit error/deadline rule
Zero: the declared destination is reached according to the selected check
Discarded native state: complete router state, convergence dynamics and physical link timing
Native contract: IPv6 RFC8200; BGP4 RFC4271 plus relevant updates; IPv4 and ICMP/ARP/NDP need separate profiles
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
45
Active Computeference Bayesian models of the computer stack
T rials, event one over observed: fit 0/72; validation 0/104; held out 0/136. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S05.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
packet_id[1] type=integer
route_id[1] type=integer
hop_limit[1] type=integer
Interface/obligation edges:
packet_id>route_id:native_interface
route_id>hop_limit:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S05:ipv6-namespaces
S05:frr-bgp-policy
S05:forwarding
S05:convergence
A.20 S06 — TCP and UDP transport
System area: TCP, UDP.
Native state: TCP connection/sequence/window state; retransmission queues; UDP datagrams.
Interface boundary: Socket calls; packets; acknowledgements; timers.
Executable GNN query: N044, models/queries/contextual/S06_retransmission.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s06",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
43
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one completed fresh native client TCP connection, from just before connect through exact payload send, SHUT_WR
and response read EOF to the TCP_INFO receipt
Retained observable: transfer identity, completion and attributed retransmission occurrence
One: the client-direction cumulative tcpi_total_retrans counter is nonzero at the receipt instant
Zero: the completed exact-byte connection has a confirmed zero client-direction cumulative retransmission counter
Discarded native state: congestion-control internal state, exact RTT path and unrelated flows
Native contract: TCP RFC9293; UDP RFC768 with IP-version-dependent requirements
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 400/576; validation 406/576; held out 419/576. No selected trial was unresolved.
Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S06.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
connection_id[1] type=integer
sequence_number[1] type=integer
ack_number[1] type=integer
Interface/obligation edges:
connection_id>sequence_number:native_interface
sequence_number>ack_number:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S06:named-linux-transport-configuration
S06:packetdrill
S06:byte-stream
S06:loss-reordering
S06:timer-cases
46
Active Computeference Bayesian models of the computer stack
A.21 S07 — QUIC transport
System area: QUIC.
Native state: Connection IDs; packet-number spaces; stream flow control; encryption levels; loss recovery.
Interface boundary: UDP packets; QUIC frames; streams; connection migration.
Executable GNN query: N061, models/queries/contextual/S07_quic_stream_failure.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s07",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 4,
"rate_indices": [
44,
45,
46,
47
],
"alpha": [
1.0,
1.0,
1.0,
1.0
],
"beta": [
1.0,
1.0,
1.0,
1.0
]
}
Ordered contexts: baseline, migration, loss, migration-loss
T rial:one server-observed QUIC-v1/H3 request stream after session admission, within its own prespecified 4 s request-to-
exact-byte-observation deadline
Retained observable: stream identity, exact-byte completion and classified stream error
One: retained native bytes differ from expected bytes, a selected native stream reset/error occurs, or the admitted stream
has not completed exact bytes by its absolute deadline
Zero: the complete received body equals the submitted reference bytes and this exact-byte observation occurred by the
stream deadline
Discarded native state: full congestion/crypto state, other streams and physical network timing
Native contract: QUIC v1 RFC9000; TLS integration RFC9001; recovery RFC9002
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit baseline 0/256, migration 0/256, loss 0/256, migration-loss 0/256; validation baseline
0/256, migration 0/256, loss 0/256, migration-loss 0/256; held out baseline 0/256, migration 0/256, loss 0/256, migration-loss
0/256. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S07.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
connection_id[1] type=integer
packet_number[1] type=integer
stream_id[1] type=integer
Interface/obligation edges:
connection_id>packet_number:native_interface
packet_number>stream_id:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S07:quic-v1-quiche-aioquic-interoperability
S07:qlog
S07:migration
S07:streams
S07:recovery
A.22 S08 — Naming and time services
System area: DNS, time services.
Native state: TTL caches; resolver state; clock offset/drift; stratum.
Interface boundary: DNS queries/responses; cache lookup; time synchronization messages.
Executable GNN query: N062, models/queries/contextual/S08_dns_cache_hit.gnn.md.
Source family: contextual_beta_bernoulli.
47
Active Computeference Bayesian models of the computer stack
{
"component_id": "stack.s08",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
48,
49
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: warm, cold
T rial: one completed independently counted native resolver A/IN query with the exact controlled answer, positive native
answer TTL, and origin monotonic age strictly below its retained TTL
Retained observable: query identity, freshness check and native cache-hit/miss evidence
One: the admitted fresh resolver answer causes zero upstream queries
Zero: the admitted fresh resolver answer causes exactly one upstream query
Discarded native state: full cache contents, unrelated DNS traﬀic and trust assumptions outside the selected resolver
Native contract: DNS RFC1035 plus update set; NTPv4 RFC5905 plus chosen security/profile
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit warm 256/256, cold 0/256; validation warm 256/256, cold 0/256; held out warm
256/256, cold 0/256. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S08.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
query_id[1] type=integer
record_id[1] type=integer
clock_uncertainty_ns[1] type=integer
Interface/obligation edges:
query_id>record_id:native_interface
record_id>clock_uncertainty_ns:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S08:controlled-dns
S08:controlled-ntp
S08:cache-expiry
S08:retries
S08:offset-uncertainty
S08:clock-perturbation
A.23 S09 — TLS and identity/security
System area: TLS, identity.
Native state: Handshake state; policy; trust roots; key epochs; revocation/cache state.
Interface boundary: Handshake records; certificate verification; authorization request.
Executable GNN query: N032, models/queries/S09_invalid_credential_accept.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s09",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
50
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one protected operation using a credential independently classified invalid for the selected identity contract
Retained observable: negative credential-trial identity, independent invalidity and actual refusal/acceptance
48
Active Computeference Bayesian models of the computer stack
One: the protected operation succeeds despite the invalid credential
Zero: the target refuses authentication/authorization as declared
Discarded native state: complete cryptographic/session state and guarantees outside the pinned trust policy
Native contract: TLS1.3 RFC8446; OAuth2 security BCP RFC9700; specific authorization policy
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/256; validation 0/256; held out 0/256. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S09.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
session_id[1] type=integer
identity_id[1] type=integer
authentication_outcome[1] type=integer
Interface/obligation edges:
session_id>identity_id:native_interface
identity_id>authentication_outcome:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S09:tls13-test-pki
S09:authorization-policy
S09:expiration
S09:replay
S09:negative-credentials
A.24 S10 — HTTP and service APIs
System area: HTTP, service APIs.
Native state: Sessions; handlers; retries; deadlines; idempotency keys; stream state.
Interface boundary: Methods; URI; headers; response codes; request/response bodies; streaming RPC.
Executable GNN query: N033, models/queries/S10_api_error.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s10",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
51
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one correlated request under a declared API operation/response contract
Retained observable: request/response correlation and selected error predicate
One: the response has the selected error result or violates the independently checked response contract
Zero: the request satisfies its specified successful response contract
Discarded native state: full service state, downstream causes and unmeasured latency
Native contract: HTTP semantics RFC9110; HTTP2 RFC9113; HTTP3 RFC9114; chosen OpenAPI and gRPC contracts
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 70/256; validation 59/256; held out 77/256. No selected trial was unresolved.
Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S10.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
request_id[1] type=integer
response_status[1] type=integer
idempotency_key_id[1] type=integer
Interface/obligation edges:
request_id>response_status:native_interface
response_status>idempotency_key_id:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
49
Active Computeference Bayesian models of the computer stack
S10:http-openapi-contracts
S10:grpc-contracts
S10:schemathesis
S10:k6
S10:idempotency
S10:cancellation
A.25 S11 — Relational databases; query execution
System area: relational database, query execution.
Native state: Rows/indexes; MVCC versions; locks; snapshots; buffers; log sequence.
Interface boundary: SQL statements; transactions; query plans; commit/rollback; WAL.
Executable GNN query: N045, models/queries/contextual/S11_transaction_abort.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s11",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
52
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial: one native SERIALIZABLE unique-key transaction attempt observed through terminal COMMIT or ROLLBACK
and its native SQLSTATE/command tag
Retained observable: attempt identity, native commit/abort evidence and selected abort class
One: the transaction terminally aborts with selected 23505 unique_violation or 40001 serialization_failure
Zero: the terminal COMMIT succeeds with SQLSTATE 00000 and native COMMIT command tag
Discarded native state: complete query/lock/log state, crash durability and later retry outcome
Native contract: Selected SQL dialect; PostgreSQL17 documented isolation as implementation-specific example
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 63/256; validation 67/256; held out 56/256. No selected trial was unresolved.
Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S11.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
transaction_id[1] type=integer
snapshot_id[1] type=integer
commit_sequence[1] type=integer
Interface/obligation edges:
transaction_id>snapshot_id:native_interface
snapshot_id>commit_sequence:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S11:postgresql-query
S11:isolation
S11:independent-result-checks
S11:independent-history-checks
S11:crash-recovery
A.26 S12 — Key-value storage and caches
System area: key-value storage, caches.
Native state: Keys/versions; TTLs; cache admission/eviction; LSM levels; compaction queues.
Interface boundary: Get/put/delete; scan; cache lookup; batch.
Executable GNN query: N063, models/queries/contextual/S12_cache_hit.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s12",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
53,
50
Active Computeference Bayesian models of the computer stack
54
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: warm, cold
T rial:one native RocksDB 8.9 Get with successful status and the exact independently submitted version bytes, followed by
one unambiguous data-block HIT/MISS counter delta
Retained observable: read identity, value-version validity and native cache-hit/miss evidence
One: the admitted Get increments BLOCK_CACHE_DATA_HIT by 1 and BLOCK_CACHE_DATA_MISS by 0
Zero: the admitted Get increments BLOCK_CACHE_DATA_HIT by 0 and BLOCK_CACHE_DATA_MISS by 1
Discarded native state: complete cache state, eviction cause and unrelated storage performance
Native contract: Chosen store API and consistency/durability promises; RocksDB trace semantics implementation-specific
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit warm 256/256, cold 0/256; validation warm 256/256, cold 0/256; held out warm
256/256, cold 0/256. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S12.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
key_id[1] type=integer
version_id[1] type=integer
eviction_epoch[1] type=integer
Interface/obligation edges:
key_id>version_id:native_interface
version_id>eviction_epoch:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S12:rocksdb-operations
S12:cache
S12:durability
S12:ycsb-stimuli
S12:trace-replay
A.27 S13 — Consensus and distributed consistency
System area: distributed consensus, consistency.
Native state: Term; leader; persistent log; commit/apply indices; membership; pending operations.
Interface boundary: Proposals; votes; log replication; read/write responses.
Executable GNN query: N046, models/queries/contextual/S13_leader_failover_failure.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s13",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
55
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one fresh three-member native etcd cluster epoch beginning at an actual elected-leader SIGKILL and ending at the
absolute 15 s deadline or verified new-leader quorum progress
Retained observable: failure epoch, leader transition and independently verified post-fault progress
One: a complete admitted observer reaches the absolute deadline without both a distinct consistent elected leader and
acknowledged/read-back register progress
Zero: a distinct consistent elected leader, positive acknowledged write revision and exact read-back on both surviving
members are all observed by that same deadline
Discarded native state: all replicated state, arbitrary network partitions and complete consensus proof
51
Active Computeference Bayesian models of the computer stack
Native contract: Selected Raft variant and implementation; explicit consistency model, not generic distributed correctness
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/16; validation 0/16; held out 0/16. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S13.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
term_id[1] type=integer
log_index[1] type=integer
replica_id[1] type=integer
Interface/obligation edges:
term_id>log_index:native_interface
log_index>replica_id:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S13:three-member-etcd-raft
S13:controlled-faults
S13:independent-history-checking
A.28 S14 — Observability and measurement
System area: telemetry, observation.
Native state: Trace/span IDs; sampling state; clock mappings; collector queues; dropped records.
Interface boundary: Spans; metrics; logs; context propagation; export batches.
Executable GNN query: N064, models/queries/contextual/S14_known_span_missing.gnn.md.
Source family: contextual_beta_bernoulli.
{
"component_id": "stack.s14",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 2,
"rate_indices": [
56,
57
],
"alpha": [
1.0,
1.0
],
"beta": [
1.0,
1.0
]
}
Ordered contexts: client, server
T rial:one independently known-created ALWAYS_ON native span in its declared client or server role, inspected after the
synchronous exporter is drained
Retained observable: expected/exported IDs and missing-span classification
One: the known span identity is absent from the complete drained export set
Zero: the known span identity appears exactly once in the complete drained export set
Discarded native state: unknown production spans, full collector state and complete distributed causality
Native contract: W3C Trace Context; OpenTelemetry signal and semantic-convention contracts
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit client 71/256, server 73/256; validation client 63/256, server 78/256; held out client
52/256, server 55/256. No selected trial was unresolved. Attempts made before selection are not in the retained records.
Operational GNN contract view: models/layers/S14.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
event_id[1] type=integer
local_sequence[1] type=integer
dropped_events[1] type=integer
Interface/obligation edges:
event_id>local_sequence:native_interface
local_sequence>dropped_events:causal_obligation
Retained mathematical validation: 6 independently checked completed cases; 7 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S14:opentelemetry-w3c-propagation
S14:known-event-accounting
52
Active Computeference Bayesian models of the computer stack
S14:sampling
S14:loss
S14:clocks
S14:overhead
A.29 S15 — Virtual machines and hypervisors
System area: hypervisor, virtual machine.
Native state: Guest registers/memory; vCPU state; host mappings; virtual-device queues.
Interface boundary: KVM ioctls; vCPU run/exits; virtual interrupt/device; migration/checkpoint.
Executable GNN query: N047, models/queries/contextual/S15_vm_exit_failure.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s15",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
58
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:One trial is one actually admitted KVM guest operation, not an admission probe or TCG migration. A lossless uint96
tuple retains actual guest uint32 recurrence state,actual QEMU exitcode (32-bit two’s-complement representation),and actual
handled-completion UART marker count.
Retained observable: losslessactualguest-state/exit-status/completion-counttuplewithactualKVMadmissionandnative
UART/transport custody
One: the operation produces a classified unexpected exit, failed handling or guest/VMM failure
Zero: the operation yields the expected handled outcome and verified guest result
Discarded native state: full hypervisor state, migration behavior, isolation proofs and physical timing
Native contract: Linux KVM API with capability negotiation plus selected architecture/device standards
Earlier assessed target: emulated target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/16; validation 0/16; held out 0/16. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S15.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
guest_id[1] type=integer
exit_reason[1] type=integer
protection_domain[1] type=integer
Interface/obligation edges:
guest_id>exit_reason:native_interface
exit_reason>protection_domain:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S15:outer-vm-identity
S15:inner-qemu-kvm
S15:capability-admission
S15:guest-state
S15:migration-checkpoint-scope
A.30 S16 — Containers and orchestration
System area: container, orchestration.
Native state: Container lifecycle; desired/observed state; resourceVersion; placement; queues; quotas.
Interface boundary: OCI lifecycle; Kubernetes resources; watch/reconcile; scheduling; resource controls.
Executable GNN query: N048, models/queries/contextual/S16_reconciliation_failure.gnn.md.
Source family: beta_bernoulli.
{
"component_id": "stack.s16",
"kind": "ComputingStackComponentModel",
"probability_view": "IndependentBetaBernoulliRates",
"rates": 1,
"rate_indices": [
53
Active Computeference Bayesian models of the computer stack
59
],
"alpha": [
1.0
],
"beta": [
1.0
]
}
Ordered contexts: No context axis; one scalar rate.
T rial:one admitted actual Deployment template revision/spec-generation change, observed until its 10 s absolute deadline
including a 500 ms continuously agreeing observation window
Retained observable: desired/observed generation identities and independently checked reconciliation result
One: a complete admitted observer reaches the deadline without observedGeneration covering the requested generation and
fresh ready UID/full desired updated, ready and total replicas maintained for 500 ms
Zero: the changed desired generation is observed with a fresh correctly labeled ready pod and exactly the desired updated,
ready and total replicas maintained 500 ms by the deadline
Discarded native state: complete control-plane/scheduler state, arbitrary production deployments and physical resource
isolation
Native contract: OCI Runtime Specification and selected Kubernetes API/resource versions; Linux isolation mechanisms
separately
Earlier assessed target: virtual target on the dedicated VM; native conformance passed, reference calibration passed,
empirical calibration passed, negative controls passed.
T rials, event one over observed: fit 0/15; validation 0/15; held out 0/19. No selected trial was unresolved. Attempts
made before selection are not in the retained records.
Operational GNN contract view: models/layers/S16.gnn.md
No probability kernel is asserted by this view.
Declared native event fields:
container_id[1] type=integer
namespace_id[1] type=integer
resource_limit_bytes[1] type=integer
Interface/obligation edges:
container_id>namespace_id:native_interface
namespace_id>resource_limit_bytes:causal_obligation
Retained mathematical validation: 5 independently checked completed cases; 6 total retained controls. Complete inputs,
response/oracle identities and factor posteriors remain in the machine-readable component record.
Required selected capabilities:
S16:k3s-containerd-oci-lifecycle
S16:watches
S16:reconciliation
S16:resource-controls
S16:failure-recovery
B Required Native Composition Obligations
The following source-declared obligations do not acquire completion from a local inference result. The component registry
supplies no additional native composition assessment.
B.1 Storage
storage:runtime
storage:syscall
storage:ext4
storage:block-device
storage:crash
storage:recovered-state
B.2 Request
request:naming
request:tls
request:service
request:transport
request:kernel
request:virtual-network
request:correlated-response
B.3 Dma
dma:cpu-memory-ordering
dma:faults
dma:privilege
dma:interrupts
dma:abi-transfer
dma:concurrent-dma
54
Active Computeference Bayesian models of the computer stack
B.4 Boot
boot:firmware-topology
boot:memory-ownership
boot:os-handoff
B.5 Retry
retry:retries
retry:backpressure
retry:cancellation
retry:reset-races
retry:gc-pauses
retry:database-aborts
retry:contention
retry:uncertain-clocks
C Derived Two-Slice Matrix Register
The register follows Equation (2.8). It distinguishes materialized rational arrays from symbolic and factorized objects. All
dimensions concern the authored selected-query law, not the cardinality of a physical native machine.
Object Shape Meaning
Unique rate vector 60 Static continuous source rate
coordinates in profile/context order
Fixed prior shapes 60 each Source alpha and beta entries, all one
Selectors P0, P1 60 by 60 each Both equal identity for the full-factor
supplied schedule
Bernoulli likelihood rows 60 by 2 Symbolic rows [1-theta,theta]; not a
physical emission table
Persistence map 60 by 60 Identity/Dirac equality of the
duplicated static rate vector
Binary joint J 2 by 2 Rows y0, columns y1: [1/3,1/6;1/6,1/3]
Pair conditional T 2 by 2 [2/3,1/3;1/3,2/3], specific to this
two-observation prior law
Unique prior covariance 60 by 60 Identity divided by 12
Duplicated covariance 120 by 120 Four identity blocks divided by 12,
with rank 60
Unique posterior covariance 60 by 60 Identity divided by 20 after zero then
one
Full observation conditional 2^60 by 2^60 Tensor-product representation; not
densely materialized
The finite register indexes 32,408 rational cells across 8 materialized matrices. The symbolic likelihood rows and the full expo-
nential conditional have separate factored representations. The coordinate register retains every numerator and denominator.
The 60 static rates determine the latent dimension even when the display repeats the same vector at two indices.
C.1 Source coordinates and exact predictive rows
The rows below give the entire 60 by 2 predictive likelihood at each of three belief states. The two columns within each
ordered pair are outcomes zero and one. The symbolic likelihood in the generative law is[1 − 𝜃 𝑗, 𝜃𝑗]. These rational rows
integrate it under the prior, the posterior after observing zero, and the posterior after the supplied pair. The array at index
0 is 060 and the array at index 1 is160.
j Profile / GNN Context Prior After 0 After 0,1
0 H01 / N010 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
1 H02 / N050 aarch64 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
2 H02 / N050 x86_64 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
3 H03 / N051 o3-classic [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
4 H03 / N051 o3-ruby [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
5 H04 / N013 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
6 H05 / N040 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
7 H06 / N052 normal-descriptor [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
8 H06 / N052 malformed-head [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
9 H06 / N052 queue-overflow [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
10 H07 / N053 translated-write [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
11 H07 / N053 read-only-write [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
55
Active Computeference Bayesian models of the computer stack
j Profile / GNN Context Prior After 0 After 0,1
12 H07 / N053 revoked-write [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
13 H07 / N053 remapped-write [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
14 H08 / N017 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
15 H09 / N054 valid_pipe_read [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
16 H09 / N054 invalid_descriptor_read [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
17 H10 / N041 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
18 H11 / N055 permitted_read [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
19 H11 / N055 write_to_readonly [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
20 H12 / N042 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
21 H13 / N056 flush [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
22 H13 / N056 invalid_admin_opcode [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
23 H14 / N043 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
24 S01 / N057 gcc_gcc_O0 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
25 S01 / N057 gcc_gcc_O2 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
26 S01 / N057 clang_clang_O0 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
27 S01 / N057 clang_clang_O2 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
28 S01 / N057 gcc_clang_O0 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
29 S01 / N057 gcc_clang_O2 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
30 S01 / N057 clang_gcc_O0 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
31 S01 / N057 clang_gcc_O2 [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
32 S02 / N058 G1_32m [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
33 S02 / N058 Serial_64m [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
34 S03 / N059 i32_add [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
35 S03 / N059 i32_mul [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
36 S03 / N059 i32_xor [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
37 S03 / N059 i32_div_u_nonzero [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
38 S03 / N059 i32_div_u_zero [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
39 S04 / N060 unicast [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
40 S04 / N060 broadcast [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
41 S04 / N060 otherhost [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
42 S05 / N028 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
43 S06 / N044 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
44 S07 / N061 baseline [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
45 S07 / N061 migration [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
46 S07 / N061 loss [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
47 S07 / N061 migration-loss [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
48 S08 / N062 warm [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
49 S08 / N062 cold [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
50 S09 / N032 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
51 S10 / N033 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
52 S11 / N045 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
53 S12 / N063 warm [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
54 S12 / N063 cold [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
55 S13 / N046 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
56 S14 / N064 client [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
57 S14 / N064 server [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
58 S15 / N047 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
59 S16 / N048 scalar [1/2, 1/2] [2/3, 1/3] [1/2, 1/2]
Model atlas index
Follow a model identifier to the exact values in the companion PDF. AppendixD records the numerical models and Appendix
E records the joint models. Keep the two PDFs in the same directory.
N001 N002 N003 N004 N005 N006 N007 N008 N009 N010 N011 N012 N013 N014 N015 N016 N017
N018 N019 N020 N021 N022 N023 N024 N025 N026 N027 N028 N029 N030 N031 N032 N033 N034
N035 N036 N037 N038 N039 N040 N041 N042 N043 N044 N045 N046 N047 N048 N049 N050 N051
N052 N053 N054 N055 N056 N057 N058 N059 N060 N061 N062 N063 N064 N065 N066 N067 N068
N069 N070 N071 N072 N073 N074 N075 N076 N077
References
Martín Abadi and Leslie Lamport. The existence of refinement mappings. Theoretical Computer Science , 82(2):253–284,
1991. doi: 10.1016/0304-3975(91)90224-P. URL https://lamport.azurewebsites.net/pubs/abadi-existence.pdf.
56
Active Computeference Bayesian models of the computer stack
Tarek F. Abdelzaher, Kang G. Shin, and Nina Bhatti. Performance Guarantees for Web Server End-Systems: A Control-
Theoretical Approach. IEEE Transactions on Parallel and Distributed Systems , 13(1):80–96, 2002. doi: 10.1109/71.980028.
URL https://experts.illinois.edu/en/publications/performance-guarantees-for-web-server-end-systems-a-control-theor/ .
Active Inference Institute. Generalized Notation Notation v6.0.0, 2026. URL https://github.com/ActiveInference
Institute/Generalized_Notation_Notation/releases/tag/v6.0.0 . Apache-2.0 Markdown parser subset at commit
574a43ed25670d52e1e6c0a8418ab25cb2f47041. Earlier snapshots retain their GNN v4.1.0 pin.
Jade Alglave, Luc Maranget, and Michael Tautschnig. Herding Cats: Modelling, Simulation, Testing, and Data Mining for
Weak Memory.ACM Transactions on Programming Languages and Systems, 36(2):1–74, 2014. doi: 10.1145/2627752. URL
https://doi.org/10.1145/2627752.
Peter Alvaro, Joshua Rosen, and Joseph M. Hellerstein. Lineage-driven fault injection. InProceedings of the 2015 ACM
SIGMOD International Conference on Management of Data , pages 331–346, 2015. doi: 10.1145/2723372.2723711. URL
https://people.ucsc.edu/~palvaro/molly.pdf.
Carolyn Jane Anderson, Nate Foster, Arjun Guha, Jean-Baptiste Jeannin, Dexter Kozen, Cole Schlesinger, and David
Walker. NetKAT: Semantic Foundations for Networks. InProceedings of the 41st ACM SIGPLAN-SIGACT Symposium
on Principles of Programming Languages , pages 113–126. ACM, 2014. doi: 10.1145/2535838.2535862. URL https:
//www.cs.cornell.edu/~kozen/Papers/NetKAT.pdf.
Alasdair Armstrong, Thomas Bauereiss, Brian Campbell, Alastair Reid, Kathryn E. Gray, Robert M. Norton, Prashanth
Mundkur, Mark Wassell, Jon French, Christopher Pulte, Shaked Flur, Ian Stark, Neel Krishnaswami, and Peter Sewell.
ISA Semantics for ARMv8-A, RISC-V, and CHERI-MIPS.Proceedings of the ACM on Programming Languages, 3(POPL):
71:1–71:31, 2019. doi: 10.1145/3290384. URLhttps://alastairreid.github.io/papers/popl19-isasemantics.pdf.
Association for Computing Machinery. Artifact Review and Badging, Version 1.1, 2020. URLhttps://prod-www.acm.bloo
mreach.cloud/publications/policies/artifact-review-and-badging-current . No badge or public archival availability claimed
for this project.
A. Avizienis, J.-C. Laprie, B. Randell, and C. Landwehr. Basic concepts and taxonomy of dependable and secure computing.
IEEE Transactions on Dependable and Secure Computing , 1(1):11–33, 2004. doi: 10.1109/tdsc.2004.2. URL https:
//doi.org/10.1109/tdsc.2004.2.
Dmitry Bagaev and Bert de Vries. Reactive Message Passing for Scalable Bayesian Inference, 2021. URLhttps://arxiv.org/
abs/2112.13251. Primary author preprint, not described here as a peer-reviewed publication.
Dmitry Bagaev and Bert de Vries. Reactive Message Passing for Scalable Bayesian Inference.Scientific Programming, 2023:
6601690, 2023. doi: 10.1155/2023/6601690. URLhttps://doi.org/10.1155/2023/6601690.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia Package for Reactive Real-Time Bayesian Inference.
Journal of Open Source Software , 8(84):5161, 2023. doi: 10.21105/joss.05161. URLhttps://doi.org/10.21105/joss.05161.
Paul Barham, Austin Donnelly, Rebecca Isaacs, and Richard Mortier. Using Magpie for Request Extraction and Workload
Modelling. In 6th Symposium on Operating Systems Design and Implementation (OSDI 04) , pages 259–272. USENIX
Association, 2004. URL https://www.usenix.org/conference/osdi-04/using-magpie-request-extraction-and-workload-
modelling.
Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, and Shin Yoo. The Oracle Problem in Software Testing:
A Survey. IEEE Transactions on Software Engineering , 41(5):507–525, 2015. doi: 10.1109/tse.2014.2372785. URL
https://doi.org/10.1109/tse.2014.2372785.
Sander Beckers and Joseph Y. Halpern. Abstracting Causal Models. InProceedings of the AAAI Conference on Artificial
Intelligence, volume 33, pages 2678–2685, 2019. doi: 10.1609/aaai.v33i01.33012678. URLhttps://ojs.aaai.org/index.php
/AAAI/article/view/4117.
R. Bellman and K. J. Åström. On structural identifiability.Mathematical Biosciences, 7(3–4):329–339, 1970. doi: 10.1016/
0025-5564(70)90132-X. URL https://lup.lub.lu.se/search/publication/8867202.
David Blackwell and James B. MacQueen. Ferguson Distributions via Pólya Urn Schemes.The Annals of Statistics , 1(2):
353–355, 1973. doi: 10.1214/aos/1176342372. URLhttps://doi.org/10.1214/aos/1176342372.
Pierre Blanchard, Desmond J. Higham, and Nicholas J. Higham. Accurately Computing the Log-Sum-Exp and Softmax
Functions. IMA Journal of Numerical Analysis , 41(4):2311–2330, 2021. doi: 10.1093/imanum/draa038. URL https:
//academic.oup.com/imajna/article/41/4/2311/5893596. Published online 2020; volume/issue publication 2021.
A. Bobbio, L. Portinale, M. Minichino, and E. Ciancamerla. Improving the analysis of dependable systems by mapping
fault trees into Bayesian networks. Reliability Engineering & System Safety , 71(3):249–260, 2001. doi: 10.1016/s0951-
8320(00)00077-6. URL https://doi.org/10.1016/s0951-8320(00)00077-6.
Iavor Bojinov, David Simchi-Levi, and Jinglong Zhao. Design and analysis of switchback experiments.Management Science,
69(7):3759–3777, 2023. doi: 10.1287/mnsc.2022.4583. URLhttps://arxiv.org/abs/2009.00148.
57
Active Computeference Bayesian models of the computer stack
Craig Boutilier, Thomas Dean, and Steve Hanks. Decision-theoretic planning: Structural assumptions and computational
leverage. Journal of Artificial Intelligence Research , 11:1–94, 1999. doi: 10.1613/jair.575. URLhttps://cs.brown.edu/peo
ple/tdean/publications/archive/BoutilieretalJAIR-99.pdf.
Craig Boutilier, Richard Dearden, and Moisés Goldszmidt. Stochastic dynamic programming with factored representations.
Artificial Intelligence, 121(1–2):49–107, 2000. doi: 10.1016/S0004-3702(00)00033-3. URLhttps://www.cs.toronto.edu/~c
ebly/Papers/sdp.pdf.
Xavier Boyen and Daphne Koller. Tractable inference for complex stochastic processes. InProceedings of the Fourteenth
Conference on Uncertainty in Artificial Intelligence , pages 33–42. Morgan Kaufmann, 1998. URLhttps://ai.stanford.edu/
~xb/uai98/index.html.
Peter Buchholz. Exact and ordinary lumpability in finite Markov chains.Journal of Applied Probability , 31(1):59–75, 1994.
doi: 10.2307/3215235. URLhttps://doi.org/10.2307/3215235.
Gavin C. Cawley and Nicola L. C. Talbot. On Over-fitting in Model Selection and Subsequent Selection Bias in Performance
Evaluation. Journal of Machine Learning Research , 11(70):2079–2107, 2010. URLhttps://jmlr.org/papers/v11/cawley10
a.html.
Haogang Chen, Daniel Ziegler, Tej Chajed, Adam Chlipala, M. Frans Kaashoek, and Nickolai Zeldovich. Using Crash Hoare
Logic for Certifying the FSCQ File System. InProceedings of the 25th Symposium on Operating Systems Principles , pages
18–37. ACM, 2015. doi: 10.1145/2815400.2815402. URL https://dspace.mit.edu/entities/publication/0aa2b42b-3078-
4bd5-93d3-4bc406534381.
Bob Coecke, Mehrnoosh Sadrzadeh, and Stephen Clark. Mathematical Foundations for a Compositional Distributional Model
of Meaning. Linguistic Analysis, 36(1–4):345–384, 2010. doi: 10.48550/arXiv.1003.4394. URLhttps://arxiv.org/abs/1003
.4394.
Ira Cohen, Jeffrey S. Chase, Moises Goldszmidt, Terence Kelly, and Julie Symons. Correlating Instrumentation Data to
System States: A Building Block for Automated Diagnosis and Control. In6th Symposium on Operating Systems Design
and Implementation (OSDI 04) , pages 231–244. USENIX Association, 2004. URLhttps://www.usenix.org/legacy/public
ations/library/proceedings/osdi04/tech/cohen.html.
Samantha R. Cook, Andrew Gelman, and Donald B. Rubin. Validation of software for bayesian models using posterior
quantiles. Journal of Computational and Graphical Statistics , 15(3):675–692, 2006. doi: 10.1198/106186006X136976. URL
https://sites.stat.columbia.edu/gelman/research/published/Cook_Software_Validation.pdf.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston. Active inference on
discrete state-spaces: A synthesis.Journal of Mathematical Psychology , 99:102447, 2020. doi: 10.1016/j.jmp.2020.102447.
URL https://doi.org/10.1016/j.jmp.2020.102447.
Thomas Dean and Keiji Kanazawa. A model for reasoning about persistence and causation.Computational Intelligence, 5(2):
142–150, 1989. doi: 10.1111/j.1467-8640.1989.tb00324.x. URL https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-
8640.1989.tb00324.x.
Timo Dimitriadis, Tilmann Gneiting, and Alexander I. Jordan. Stable reliability diagrams for probabilistic classifiers.
Proceedings of the National Academy of Sciences , 118(8):e2016191118, 2021. doi: 10.1073/pnas.2016191118. URL
https://publikationen.bibliothek.kit.edu/1000130510/106591216.
Saikat Dutta, Owolabi Legunsen, Zixin Huang, and Sasa Misailovic. Testing probabilistic programming systems. In
Proceedings of the 26th ACM Joint Meeting on European Software Engineering Conference and Symposium on the
Foundations of Software Engineering , pages 574–586. ACM, 2018. doi: 10.1145/3236024.3236057. URL https:
//doi.org/10.1145/3236024.3236057.
Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth. Generalization in adaptive
data analysis and holdout reuse. InAdvances in Neural Information Processing Systems, volume 28, pages 2350–2358, 2015.
URL https://proceedings.neurips.cc/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html.
W. Eddy. Transmission Control Protocol (TCP), 2022. URLhttps://www.rfc-editor.org/rfc/rfc9293.html. RFC 9293, STD
7; edited by W. Eddy. Transport acknowledgment semantics do not establish an application commit or project observation.
Laurent Fousse, Guillaume Hanrot, Vincent Lefèvre, Patrick Pélissier, and Paul Zimmermann. MPFR: A Multiple-Precision
Binary Floating-Point Library with Correct Rounding.ACM Transactions on Mathematical Software , 33(2):13, 2007. doi:
10.1145/1236463.1236468. URL https://doi.org/10.1145/1236463.1236468.
Daniel Ari Friedman. Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit
Method, 2026a. URL https://github.com/ActiveInferenceInstitute/active_inference_language_model/tree/7800dcf
fca26dddfad0876ea416d4964d7586774 . Source documentation for the discrete language hierarchy and its typed channels
between levels.
Daniel Ari Friedman. A template/ approach to Reproducible Generative Research: Architecture and Ergonomics from
Configuration through Publication, 2026b. URL https://zenodo.org/records/19139090 . March 20, 2026 version v1.
Rendering-method background; separate from the current main checkout and its actual render receipt. No peer-review,
test, coverage or scientific claim is inherited.
58
Active Computeference Bayesian models of the computer stack
TobiasFritz. AsyntheticapproachtoMarkovkernels, conditionalindependenceandtheoremsonsuﬀicientstatistics. Advances
in Mathematics, 370:107239, 2020. doi: 10.1016/j.aim.2020.107239. URLhttps://doi.org/10.1016/j.aim.2020.107239.
Andrew Gelman, Xiao-Li Meng, and Hal Stern. Posterior predictive assessment of model fitness via realized discrepancies.
Statistica Sinica, 6(4):733–760, 1996. URLhttps://www3.stat.sinica.edu.tw/statistica/j6n4/j6n41/j6n41.htm. Main article
pages 733–760; the publisher landing page and bundled author PDF include discussion through page 807. No DOI verified.
Andrew Gelman, Aki Vehtari, Daniel Simpson, Charles C. Margossian, Bob Carpenter, Yuling Yao, Lauren Kennedy, Jonah
Gabry, Paul-Christian Bürkner, and Martin Modrák. Bayesian Workflow, 2020. URLhttps://arxiv.org/abs/2011.01808.
Zoubin Ghahramani and Michael I. Jordan. Factorial Hidden Markov Models.Machine Learning, 29:245–273, 1997. doi:
10.1023/A:1007425814087. URL https://mlg.eng.cam.ac.uk/pub/pdf/GhaJor97a.pdf . Primary author-hosted published
paper. Used to distinguish an explicitly coupled joint generative model from an inventory of independent model instances;
no such stack-wide factorial model is claimed here.
Robert Givan, Thomas Dean, and Matthew Greig. Equivalence notions and model minimization in markov decision processes.
Artificial Intelligence, 147(1-2):163–223, 2003. doi: 10.1016/S0004-3702(02)00376-4. URLhttps://www.sciencedirect.com/
science/article/pii/S0004370202003764.
Tilmann Gneiting and Adrian E. Raftery. Strictly Proper Scoring Rules, Prediction, and Estimation.Journal of the American
Statistical Association, 102(477):359–378, 2007. doi: 10.1198/016214506000001437. URLhttps://doi.org/10.1198/016214
506000001437.
Tilmann Gneiting, Fadoua Balabdaoui, and Adrian E. Raftery. Probabilistic Forecasts, Calibration and Sharpness.Journal of
the Royal Statistical Society: Series B (Statistical Methodology), 69(2):243–268, 2007. doi: 10.1111/j.1467-9868.2007.00587.x.
URL https://academic.oup.com/jrsssb/article/69/2/243/7109375.
David Goldberg. What every computer scientist should know about floating-point arithmetic.ACM Computing Surveys , 23
(1):5–48, 1991. doi: 10.1145/103162.103163. URLhttps://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html.
LEO A. Goodman. Exploratory latent structure analysis using both identifiable and unidentifiable models.Biometrika, 61
(2):215–231, 1974. doi: 10.1093/biomet/61.2.215. URLhttps://doi.org/10.1093/biomet/61.2.215.
Thomas R. Gruber. A translation approach to portable ontology specifications.Knowledge Acquisition, 5(2):199–220, 1993.
doi: 10.1006/knac.1993.1008. URLhttps://tomgruber.org/writing/ontolingua-kaj-1993.pdf.
Ronghui Gu, Zhong Shao, Hao Chen, Xiongnan (Newman) Wu, Jieung Kim, Vilhelm Sjöberg, and David Costanzo. CertiKOS:
An Extensible Architecture for Building Certified Concurrent OS Kernels. In 12th USENIX Symposium on Operating
Systems Design and Implementation (OSDI 16) , pages 653–669. USENIX Association, 2016. URLhttps://www.usenix.o
rg/conference/osdi16/technical-sessions/presentation/gu.
Conor Heins, Beren Millidge, Daphne Demekas, Brennan Klein, Karl Friston, Iain D. Couzin, and Alexander Tschantz.
pymdp: A Python library for active inference in discrete state spaces.Journal of Open Source Software , 7(73):4098, 2022.
doi: 10.21105/joss.04098. URLhttps://joss.theoj.org/papers/10.21105/joss.04098.
Daniel F. Heitjan and Donald B. Rubin. Ignorability and Coarse Data.The Annals of Statistics , 19(4):2244–2253, 1991. doi:
10.1214/aos/1176348396. URL https://doi.org/10.1214/aos/1176348396.
Joseph L. Hellerstein, Yixin Diao, Sujay Parekh, and Dawn M. Tilbury.Feedback Control of Computing Systems. John Wiley
& Sons, 2004. ISBN 9780471266372. doi: 10.1002/047166880X. URLhttps://onlinelibrary.wiley.com/doi/book/10.1002
/047166880X.
Thomas A. Henzinger. The theory of hybrid automata. InProceedings of the 11th Annual IEEE Symposium on Logic in
Computer Science, pages 278–292. IEEE, 1996. doi: 10.1109/LICS.1996.561342. URLhttps://www2.eecs.berkeley.edu/P
ubs/TechRpts/1996/3019.html.
MauriceP.HerlihyandJeannetteM.Wing. Linearizability: Acorrectnessconditionforconcurrentobjects. ACM Transactions
on Programming Languages and Systems , 12(3):463–492, 1990. doi: 10.1145/78969.78972. URLhttps://www.cs.columbia.
edu/~wing/publications/HerlihyWing90.pdf.
Nicholas J. Higham. Accuracy and Stability of Numerical Algorithms . Society for Industrial and Applied Mathematics, 2
edition, 2002. ISBN 9780898715217. doi: 10.1137/1.9780898718027. URLhttps://epubs.siam.org/doi/book/10.1137/1.97
80898718027.
Torsten Hoefler and Roberto Belli. Scientific benchmarking of parallel computing systems. InProceedings of the International
Conference for High Performance Computing, Networking, Storage and Analysis , pages 73:1–73:12, 2015. doi: 10.1145/28
07591.2807644. URL https://spcl.inf.ethz.ch/Teaching/2015-dphpc/hoefler-scientific-benchmarking.pdf.
Jennifer A. Hoeting, David Madigan, Adrian E. Raftery, and Chris T. Volinsky. Bayesian model averaging: A tutorial.
Statistical Science, 14(4):382–417, 1999. doi: 10.1214/ss/1009212519. URLhttps://sites.stat.washington.edu/www/resear
ch/online/hoeting1999.pdf. Corrected author-hosted reprint; journal range includes discussion.
Joel L. Horowitz and Charles F. Manski. Censoring of outcomes and regressors due to survey nonresponse: Identification and
estimation using weights and imputations.Journal of Econometrics, 84(1):37–58, 1998. doi: 10.1016/S0304-4076(97)00077-
8. URL https://doi.org/10.1016/S0304-4076(97)00077-8.
59
Active Computeference Bayesian models of the computer stack
David Howells, Paul E. McKenney, Will Deacon, and Peter Zijlstra. Linux kernel memory barriers, 2024. URL https:
//docs.kernel.org/6.12/core-api/wrappers/memory-barriers.html. Linux 6.12 documentation. Its disclaimer identifies it as
an incomplete programming guide, not a hardware specification.
Stuart H. Hurlbert. Pseudoreplication and the design of ecological field experiments.Ecological Monographs, 54(2):187–211,
1984. doi: 10.2307/1942661. URLhttps://doi.org/10.2307/1942661.
IEEE. IEEE Standard for Floating-Point Arithmetic. Technical Report IEEE Std 754-2019, IEEE, 2019. URL https:
//doi.org/10.1109/ieeestd.2019.8766229.
Laura Inozemtseva and Reid Holmes. Coverage is not strongly correlated with test suite effectiveness. InProceedings of the
36th International Conference on Software Engineering , pages 435–445. ACM, 2014. doi: 10.1145/2568225.2568271. URL
https://doi.org/10.1145/2568225.2568271.
James R. Jackson. Networks of waiting lines. Operations Research, 5(4):518–521, 1957. doi: 10.1287/opre.5.4.518. URL
https://pubsonline.informs.org/doi/10.1287/opre.5.4.518.
Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra. Planning and acting in partially observable stochastic
domains. Artificial Intelligence, 101(1-2):99–134, 1998. doi: 10.1016/s0004-3702(98)00023-x. URLhttps://doi.org/10.101
6/s0004-3702(98)00023-x.
Tomas Kalibera and Richard E. Jones. Rigorous Benchmarking in Reasonable Time. InProceedings of the 2013 International
Symposium on Memory Management , pages 63–74. Association for Computing Machinery, 2013. doi: 10.1145/2464157.24
64160. URL https://doi.org/10.1145/2464157.2464160.
R. E. Kalman. A New Approach to Linear Filtering and Prediction Problems.Journal of Basic Engineering , 82(1):35–45,
1960. doi: 10.1115/1.3662552. URLhttps://people.math.harvard.edu/archive/116_fall_03/handouts/Kalman1960.pdf.
R. E. Kalman. Mathematical description of linear dynamical systems. Journal of the Society for Industrial and Applied
Mathematics, Series A: Control , 1(2):152–192, 1963. doi: 10.1137/0301010. URLhttps://epubs.siam.org/doi/10.1137/030
1010.
Michael G. Kapteyn, Jacob V. R. Pretorius, and Karen E. Willcox. A probabilistic graphical model foundation for enabling
predictive digital twins at scale. Nature Computational Science , 1(5):337–347, 2021. doi: 10.1038/s43588-021-00069-0.
URL https://doi.org/10.1038/s43588-021-00069-0.
Daphne Koller and Nir Friedman.Probabilistic Graphical Models: Principles and Techniques . The MIT Press, 2009. ISBN
9780262013192. URL https://mitpress.mit.edu/9780262013192/probabilistic-graphical-models/.
Frank R. Kschischang, Brendan J. Frey, and Hans-Andrea Loeliger. Factor Graphs and the Sum-Product Algorithm.IEEE
Transactions on Information Theory , 47(2):498–519, 2001. doi: 10.1109/18.910572. URLhttps://doi.org/10.1109/18.910
572.
Marta Kwiatkowska, Gethin Norman, David Parker, and Hongyang Qu. Assume-guarantee verification for probabilistic
systems. In Tools and Algorithms for the Construction and Analysis of Systems , volume 6015 ofLecture Notes in Computer
Science, pages 23–37. Springer, 2010. doi: 10.1007/978-3-642-12002-2_3. URLhttps://www.prismmodelchecker.org/bibi
tem.php?key=KNPQ10.
Leslie Lamport. Time, clocks, and the ordering of events in a distributed system. Communications of the ACM , 21(7):
558–565, 1978. doi: 10.1145/359545.359563. URLhttps://doi.org/10.1145/359545.359563.
Leslie Lamport. The temporal logic of actions.ACM Transactions on Programming Languages and Systems , 16(3):872–923,
1994. doi: 10.1145/177492.177726. URL https://www.microsoft.com/en-us/research/publication/the-temporal-logic-of-
actions/.
Bob Lantz, Brandon Heller, and Nick McKeown. A network in a laptop: Rapid prototyping for software-defined networks. In
Proceedings of the 9th ACM SIGCOMM Workshop on Hot Topics in Networks , pages 19:1–19:6. Association for Computing
Machinery, 2010. doi: 10.1145/1868447.1868466. URL https://conferences.sigcomm.org/hotnets/2010/papers/a19-
lantz.pdf.
D. Lawrence, W. Kumari, and P. Sood. Serving Stale Data to Improve DNS Resiliency. Technical Report RFC 8767, RFC
Editor, 2020. URLhttps://doi.org/10.17487/rfc8767.
Stanley E. Lazic. The problem of pseudoreplication in neuroscientific studies: Is it affecting your analysis?BMC Neuroscience,
11:5, 2010. doi: 10.1186/1471-2202-11-5. URLhttps://link.springer.com/article/10.1186/1471-2202-11-5.
Edward A. Lee. Cyber physical systems: Design challenges. In 2008 11th IEEE International Symposium on Object and
Component-Oriented Real-Time Distributed Computing (ISORC), pages 363–369. IEEE, 2008. doi: 10.1109/ISORC.2008.25.
URL https://doi.org/10.1109/ISORC.2008.25.
Lennart Ljung. System Identification: Theory for the User . Prentice Hall PTR, 2 edition, 1999. ISBN 9780136566953. URL
https://rt.isy.liu.se/books/sysid/.
Nancy Lynch, Roberto Segala, and Frits Vaandrager. Observing Branching Structure through Probabilistic Contexts.SIAM
Journal on Computing , 37(4):977–1013, 2007. doi: 10.1137/s0097539704446487. URLhttps://doi.org/10.1137/s009753970
4446487.
60
Active Computeference Bayesian models of the computer stack
Nancy A. Lynch and Mark R. Tuttle. An introduction to input/output automata.CWI Quarterly, 2(3):219–246, 1989. URL
https://ir.cwi.nl/pub/18164.
Jonathan Mace, Ryan Roelke, and Rodrigo Fonseca. Pivot tracing: Dynamic causal monitoring for distributed systems. In
Proceedings of the 25th Symposium on Operating Systems Principles , pages 378–393. Association for Computing Machinery,
2015. doi: 10.1145/2815400.2815415. URLhttps://doi.org/10.1145/2815400.2815415.
Matt Mathis, John Heffner, and Rajiv Raghunarayan. TCP Extended Statistics MIB. RFC 4898, RFC Editor, May 2007.
URL https://www.rfc-editor.org/info/rfc4898/.
Edgar C. Merkle, Daniel Furr, and Sophia Rabe-Hesketh. Bayesian Comparison of Latent Variable Models: Conditional
Versus Marginal Likelihoods. Psychometrika, 84(3):802–829, 2019. doi: 10.1007/s11336-019-09679-0. URL https:
//doi.org/10.1007/s11336-019-09679-0.
David S. Miller, Richard Henderson, and Jakub Jelinek. Dynamic DMA mapping Guide, 2024. URLhttps://docs.kernel.org/
6.12/core-api/dma-api-howto.html. Linux 6.12 documentation; CPU/DMA addresses and mapping types. This versioned
guide is not evidence that a retained native run used Linux 6.12.
Beren Millidge, Alexander Tschantz, and Christopher L. Buckley. Whence the Expected Free Energy?Neural Computation,
33(2):447–482, 2021. doi: 10.1162/neco_a_01354. URLhttps://doi.org/10.1162/neco_a_01354.
Paul Mockapetris. Domain names - implementation and specification. Technical Report RFC 1035, RFC Editor, November
1987. URL https://www.rfc-editor.org/rfc/rfc1035.html.
Martin Modrák, Angie H. Moon, Shinyoung Kim, Paul Bürkner, Niko Huurre, Kateřina Faltejsková, Andrew Gelman, and Aki
Vehtari. Simulation-based calibration checking for bayesian computation: The choice of test quantities shapes sensitivity.
Bayesian Analysis, 20(2):461–488, 2025. doi: 10.1214/23-BA1404. URL https://arxiv.org/abs/2211.02383v3 . Journal
issue 2025; first published online 23 November 2023. Author preprint v3 is linked.
Jayashree Mohan, Ashlie Martinez, Soujanya Ponnapalli, Pandian Raju, and Vijay Chidambaram. Finding Crash-Consistency
bugswithboundedBlack-Boxcrashtesting. In 13th USENIX Symposium on Operating Systems Design and Implementation ,
pages 33–50. USENIX Association, 2018. URLhttps://www.usenix.org/conference/osdi18/presentation/mohan.
Geert Molenberghs, Caroline Beunckens, Cristina Sotto, and Michael G. Kenward. Every Missingness not at Random Model
Has a Missingness at Random Counterpart with Equal Fit.Journal of the Royal Statistical Society Series B: Statistical
Methodology, 70(2):371–388, 2008. doi: 10.1111/j.1467-9868.2007.00640.x. URL https://doi.org/10.1111/j.1467-
9868.2007.00640.x.
Allan H. Murphy. A new vector partition of the probability score.Journal of Applied Meteorology, 12(4):595–600, 1973. doi:
10.1175/1520-0450(1973)012<0595:ANVPOT>2.0.CO;2. URL https://journals.ametsoc.org/view/journals/apme/12/4/1
520-0450_1973_012_0595_anvpot_2_0_co_2.xml.
National Academies of Sciences, Engineering, and Medicine. Reproducibility and Replicability in Science . The National
Academies Press, Washington, DC, 2019. doi: 10.17226/25303. URLhttps://doi.org/10.17226/25303.
National Aeronautics and Space Administration. Standard for models and simulations. Technical Report NASA-STD-7009B,
National Aeronautics and Space Administration, 2024. URLhttps://standards.nasa.gov/standard/NASA/NASA-STD-
7009.
OASIS Virtual I/O Device (VIRTIO) Technical Committee. Virtual I/O Device (VIRTIO) Version 1.2. Technical Report
Committee Specification 01, OASIS, 2022. URLhttps://docs.oasis-open.org/virtio/virtio/v1.2/cs01/virtio-v1.2-cs01.html.
William L. Oberkampf and Matthew F. Barone. Measures of agreement between computation and experiment: Validation
metrics. Journal of Computational Physics , 217(1):5–36, 2006. doi: 10.1016/j.jcp.2006.03.037. URLhttps://doi.org/10.1
016/j.jcp.2006.03.037.
Diego Ongaro and John Ousterhout. In Search of an Understandable Consensus Algorithm. In 2014 USENIX Annual
Technical Conference (USENIX ATC 14) , pages 305–319. USENIX Association, 2014. URLhttps://www.usenix.org/con
ference/atc14/technical-sessions/presentation/ongaro.
Yaniv Ovadia, Emily Fertig, Jie Ren, Zachary Nado, D Sculley, Sebastian Nowozin, Joshua V. Dillon, Balaji Lakshmi-
narayanan, and Jasper Snoek. Can You Trust Your Model’s Uncertainty? Evaluating Predictive Uncertainty Under
Dataset Shift. In Advances in Neural Information Processing Systems , volume 32, 2019. URLhttps://proceedings.neurip
s.cc/paper/2019/file/8558cb408c1d76621371888657d2eb1d-Paper.pdf. Author preprint: https://arxiv.org/abs/1906.02530
(10.48550/arXiv.1906.02530); the DOI identifies that preprint, not a separate conference DOI.
Jitendra Padhye, Victor Firoiu, Don Towsley, and Jim Kurose. Modeling TCP throughput: A simple model and its empirical
validation. InProceedings of the ACM SIGCOMM Conference, pages 303–314. Association for Computing Machinery, 1998.
doi: 10.1145/285237.285291. URLhttps://conferences.sigcomm.org/sigcomm/1998/tp/paper25.pdf.
Jia Pan, Haoze Wu, Tanakorn Leesatapornwongsa, Suman Nath, and Peng Huang. Eﬀicient reproduction of fault-induced
failuresindistributedsystemswithfeedback-drivenfaultinjection. In Proceedings of the 30th ACM Symposium on Operating
Systems Principles, pages 46–62, 2024. doi: 10.1145/3694715.3695979. URLhttps://web.eecs.umich.edu/~ryanph/paper/
anduril-sosp24.pdf.
61
Active Computeference Bayesian models of the computer stack
David Lorge Parnas. On the criteria to be used in decomposing systems into modules.Communications of the ACM , 15(12):
1053–1058, 1972. doi: 10.1145/361598.361623. URLhttps://doi.org/10.1145/361598.361623.
Thomas Parr, Giovanni Pezzulo, and Karl J. Friston.Active Inference: The Free Energy Principle in Mind, Brain, and
Behavior. MIT Press, Cambridge, MA, 2022. ISBN 9780262045353. doi: 10.7551/mitpress/12441.001.0001. URL
https://mitpress.mit.edu/9780262045353/active-inference/.
Fabio Pasqualetti, Florian Dörfler, and Francesco Bullo. Attack detection and identification in cyber-physical systems.
IEEE Transactions on Automatic Control , 58(11):2715–2729, 2013. doi: 10.1109/TAC.2013.2266831. URL https:
//www.fabiopas.com/publications/.
Judea Pearl. Causal diagrams for empirical research.Biometrika, 82(4):669–688, 1995. doi: 10.1093/biomet/82.4.669. URL
https://academic.oup.com/biomet/article-abstract/82/4/669/251647.
Roger D. Peng. Reproducible Research in Computational Science.Science, 334(6060):1226–1227, 2011. doi: 10.1126/scienc
e.1213847. URL https://doi.org/10.1126/science.1213847.
Du Phan, Neeraj Pradhan, and Martin Jankowiak. Composable Effects for Flexible and Accelerated Probabilistic Program-
ming in NumPyro. InNeurIPS Program Transformations for Machine Learning Workshop , 2019. doi: 10.48550/arXiv.191
2.11554. URL https://arxiv.org/abs/1912.11554.
Thanumalayan Sankaranarayana Pillai, Vijay Chidambaram, Ramnatthan Alagappan, Samer Al-Kiswany, Andrea C. Arpaci-
Dusseau, and Remzi H. Arpaci-Dusseau. All file systems are not created equal: On the complexity of crafting Crash-
Consistent applications. In 11th USENIX Symposium on Operating Systems Design and Implementation , pages 433–448.
USENIX Association, 2014. URLhttps://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai.
Joelle Pineau, Philippe Vincent-Lamarre, Koustuv Sinha, Vincent Larivière, Alina Beygelzimer, Florence d’Alché Buc, Emily
Fox, and Hugo Larochelle. Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019
Reproducibility Program). Journal of Machine Learning Research , 22(164):1–20, 2021. URLhttps://jmlr.org/papers/v2
2/20-303.html.
Christopher Pulte, Shaked Flur, Will Deacon, Jon French, Susmit Sarkar, and Peter Sewell. Simplifying ARM Concurrency:
Multicopy-Atomic Axiomatic and Operational Models for ARMv8.Proceedings of the ACM on Programming Languages ,
2(POPL):19:1–19:29, 2018. doi: 10.1145/3158107. URL https://www.cl.cam.ac.uk/~pes20/armv8-mca/armv8-mca-
draft.pdf.
L. R. Rabiner. A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition.Proceedings of the
IEEE, 77(2):257–286, 1989. doi: 10.1109/5.18626. URLhttps://doi.org/10.1109/5.18626.
H. E. Rauch, F. Tung, and C. T. Striebel. Maximum likelihood estimates of linear dynamic systems.AIAA Journal, 3(8):
1445–1450, 1965. doi: 10.2514/3.3166. URLhttps://doi.org/10.2514/3.3166.
ReactiveBayes. Model Specification, 2026a. URL https://docs.rxinfer.com/stable/manuals/model-specification/ . Rolling
oﬀicial documentation; method/interface context, not a substitute for retained runtime or native execution receipts.
ReactiveBayes. Static Inference, 2026b. URLhttps://docs.rxinfer.com/stable/manuals/inference/static/ . Rolling oﬀicial
documentation; method/interface context, not a substitute for retained runtime or native execution receipts.
David R. Roberts, Volker Bahn, Simone Ciuti, Mark S. Boyce, Jane Elith, Gurutzeta Guillera-Arroita, Severin Hauenstein,
José J. Lahoz-Monfort, Boris Schröder, Wilfried Thuiller, David I. Warton, Brendan A. Wintle, Florian Hartig, and
Carsten F. Dormann. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure.
Ecography, 40(8):913–929, 2017. doi: 10.1111/ecog.02881. URLhttps://nsojournals.onlinelibrary.wiley.com/doi/10.1111/
ecog.02881.
J.A. Rolia and K.C. Sevcik. The Method of Layers.IEEE Transactions on Software Engineering , 21(8):689–700, 1995. doi:
10.1109/32.403785. URL https://doi.org/10.1109/32.403785.
Donald B. Rubin. Inference and missing data. Biometrika, 63(3):581–592, 1976. doi: 10.1093/biomet/63.3.581. URL
https://doi.org/10.1093/biomet/63.3.581.
Jerome H. Saltzer, David P. Reed, and David D. Clark. End-to-end arguments in system design.ACM Transactions on
Computer Systems, 2(4):277–288, 1984. doi: 10.1145/357401.357402. URLhttps://web.mit.edu/saltzer/www/publicatio
ns/endtoend/endtoend.pdf.
Geir Kjetil Sandve, Anton Nekrutenko, James Taylor, and Eivind Hovig. Ten Simple Rules for Reproducible Computational
Research. PLoS Computational Biology , 9(10):e1003285, 2013. doi: 10.1371/journal.pcbi.1003285. URLhttps://journals
.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003285.
Boris Sedlak, Victor Casamayor Pujol, Praveen Kumar Donta, and Schahram Dustdar. Equilibrium in the Computing
Continuum through Active Inference.Future Generation Computer Systems, 160:92–108, 2024. doi: 10.1016/j.future.2024.
05.056. URL https://doi.org/10.1016/j.future.2024.05.056.
Boris Sedlak, Victor Casamayor Pujol, Andrea Morichetta, Praveen Kumar Donta, and Schahram Dustdar. Adaptive stream
processing on edge devices through active inference.Evolving Systems, 16(4):130, 2025. doi: 10.1007/s12530-025-09753-2.
URL https://doi.org/10.1007/s12530-025-09753-2.
62
Active Computeference Bayesian models of the computer stack
Peter Sewell, Susmit Sarkar, Scott Owens, Francesco Zappa Nardelli, and Magnus O. Myreen. x86-TSO: A Rigorous and
Usable Programmer’s Model for x86 Multiprocessors.Communications of the ACM , 53(7):89–97, 2010. doi: 10.1145/1785
414.1785443. URL https://www.cl.cam.ac.uk/~pes20/weakmemory/cacm.pdf.
Cosma Rohilla Shalizi. Dynamics of bayesian updating with dependent data and misspecified models.Electronic Journal
of Statistics, 3:1039–1074, 2009. doi: 10.1214/09-EJS485. URL https://arxiv.org/abs/0901.1342v5 . Author preprint v5
states that it matches the journal version apart from formatting.
Benjamin H. Sigelman, Luiz André Barroso, Mike Burrows, Pat Stephenson, Manoj Plakal, Donald Beaver, Saul Jaspan,
and Chandan Shanbhag. Dapper, a large-scale distributed systems tracing infrastructure. Technical Report dapper-2010-1,
Google, Inc., 2010. URLhttps://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/ .
Ben Simner, Alasdair Armstrong, Jean Pichon-Pharabod, Christopher Pulte, Richard Grisenthwaite, and Peter Sewell. Re-
laxed virtual memory in Armv8-A. InProgramming Languages and Systems (ESOP 2022) , volume 13240, pages 143–173.
Springer, 2022. doi: 10.1007/978-3-030-99336-8_6. URL https://link.springer.com/chapter/10.1007/978-3-030-99336-
8_6.
Bruno Sinopoli, Luca Schenato, Massimo Franceschetti, KameshwarPoolla, MichaelI. Jordan, and Shankar S. Sastry. Kalman
filtering with intermittent observations.IEEE Transactions on Automatic Control , 49(9):1453–1464, 2004. doi: 10.1109/
TAC.2004.834121. URL https://web.eng.ucsd.edu/~massimo/Papers_files/Kalman.pdf.
J. G. Skellam. A Probability Distribution Derived from the Binomial Distribution by Regarding the Probability of Success
as Variable between the Sets of Trials.Journal of the Royal Statistical Society Series B: Statistical Methodology , 10(2):
257–261, 1948. doi: 10.1111/j.2517-6161.1948.tb00014.x. URLhttps://doi.org/10.1111/j.2517-6161.1948.tb00014.x.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. Software citation
principles. PeerJ Computer Science, 2:e86, 2016. doi: 10.7717/peerj-cs.86. URLhttps://doi.org/10.7717/peerj-cs.86.
Jakub Smékal and Daniel Ari Friedman. Generalized Notation Notation for Active Inference Models.Active Inference Journal,
2023. doi: 10.5281/ZENODO.7803328. URLhttps://doi.org/10.5281/ZENODO.7803328.
Simo Särkkä and Lennart Svensson.Bayesian Filtering and Smoothing . Cambridge University Press, 2 edition, 2023. ISBN
9781108926645. doi: 10.1017/9781108917407. URL https://www.cambridge.org/core/books/bayesian-filtering-and-
smoothing/F88740E8D25010CF3119A5CA379FA37A.
Sean Talts, Michael Betancourt, Daniel Simpson, Aki Vehtari, and Andrew Gelman. Validating Bayesian Inference Algorithms
with Simulation-Based Calibration, 2018. URLhttps://arxiv.org/abs/1804.06788. 2018 initial submission; method cited
as future validation work, not an experiment completed by this project.
The Linux Kernel development community. Overview of the Linux Virtual File System, 2024a. URL https://docs.ker
nel.org/6.12/filesystems/vfs.html . Linux 6.12 documentation; VFS objects and page-cache interfaces. Implementation
documentation is not a project filesystem proof or a new persistence observation.
The Linux Kernel development community. Explicit volatile write back cache control, 2024b. URLhttps://www.kernel.org
/doc/html/v6.12/block/writeback_cache_control.html . Linux 6.12 documentation; REQ_PREFLUSH and REQ_FUA
contracts. Hardware/driver conformance and recovery evidence remain separate requirements.
Martin Thomson and Sean Turner. Using TLS to Secure QUIC. Technical Report RFC 9001, RFC Editor, 2021. URL
https://doi.org/10.17487/rfc9001.
JanTretmans. TestGenerationwithInputs, OutputsandRepetitiveQuiescence. Software: Concepts and Tools, 17(3):103–120,
1996. URL https://research.utwente.nl/en/publications/test-generation-with-inputs-outputs-and-repetitive-quiescence/ .
Juozas Vaicenavicius, David Widmann, Carl Andersson, Fredrik Lindsten, Jacob Roll, and Thomas Schön. Evaluating model
calibration in classification. In Proceedings of the Twenty-Second International Conference on Artificial Intelligence and
Statistics, volume 89, pages 3459–3467. Proceedings of Machine Learning Research, 2019. URLhttps://proceedings.mlr.pr
ess/v89/vaicenavicius19a.html.
Aki Vehtari, Andrew Gelman, Daniel Simpson, Bob Carpenter, and Paul-Christian Bürkner. Rank-Normalization, Folding,
and Localization: An Improved R-hat for Assessing Convergence of MCMC (with Discussion).Bayesian Analysis, 16(2):
667–718, 2021. doi: 10.1214/20-ba1221. URLhttps://doi.org/10.1214/20-ba1221.
W3C Distributed Tracing Working Group. Trace context. W3c recommendation, World Wide Web Consortium, November
2021. URL https://www.w3.org/TR/2021/REC-trace-context-1-20211123/.
Zihang Wang, Boris Sedlak, and Schahram Dustdar. Active Inference-Based Adaptive Routing for Heterogeneous Edge AI
Services. Technical Report arXiv:2604.17373, arXiv, 2026. URLhttps://doi.org/10.48550/ARXIV.2604.17373.
D. A. Williams. Extra-binomial variation in logistic linear models.Journal of the Royal Statistical Society Series C: Applied
Statistics, 31(2):144–148, 1982. doi: 10.2307/2347977. URLhttps://doi.org/10.2307/2347977.
World Wide Web Consortium. Skos simple knowledge organization system reference, 2009. URLhttps://www.w3.org/TR/
2009/REC-skos-reference-20090818/. W3C Recommendation; editors Alistair Miles and Sean Bechhofer.
World Wide Web Consortium. Prov-dm: The prov data model, 2013a. URLhttps://www.w3.org/TR/2013/REC-prov-dm-
20130430/. W3C Recommendation; editors Luc Moreau and Paolo Missier.
63
Active Computeference Bayesian models of the computer stack
World Wide Web Consortium. Prov-o: The prov ontology, 2013b. URL https://www.w3.org/TR/2013/REC-prov-o-
20130430/. W3C Recommendation; editors Timothy Lebo, Satya Sahoo and Deborah McGuinness.
Yuling Yao, Aki Vehtari, Daniel Simpson, and Andrew Gelman. Using stacking to average bayesian predictive distributions
(with discussion). Bayesian Analysis, 13(3):917–1003, 2018. doi: 10.1214/17-BA1091. URLhttps://sites.stat.columbia.ed
u/gelman/research/published/stacking_paper_discussion_rejoinder.pdf.
Jaroslav Ševčík, Viktor Vafeiadis, Francesco Zappa Nardelli, Suresh Jagannathan, and Peter Sewell. CompCertTSO: A
Verified Compiler for Relaxed-Memory Concurrency.Journal of the ACM , 60(3):22:1–22:50, 2013. doi: 10.1145/2487241.
2487248. URL https://www.cl.cam.ac.uk/~pes20/papers/topic.CompCertTSO_bib.html.
64