# Full Text: Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation

> Extracted from `2026_RecognizingMindWandering.pdf`

> 4 figures extracted to `images/`

---

## Page 1

Recognizing Mind Wandering: A Computational Phenomenology
of Focused-Attention Meditation
P. C. Kavi1,∗, D. A. Friedman2, G. Patow1,3
1Universitat de Girona, Girona 17003, Spain
2Active Inference Institute, CA 95531, USA
3Universitat Pompeu Fabra, Barcelona 08002, Spain
∗Correspondence: Prakash Chandra Kavi, prakash.kavi@gmail.com
Abstract
Mind wandering often continues without recognition, raising a question about the rela-
tionship between attention and consciousness. How can a distraction be experienced before
it is recognized as an attentional lapse, and what does recognition change? We address it for
mind wandering, a form of spontaneous thought, during focused-attention meditation on the
breath, through a computational phenomenology informed by Buddhist analyses of mind
and meditation neuroscience. In an active-inference-inspired three-layer architecture, mental
contents, termed thoughtseeds, are inferred from simulated large-scale brain network activity
and compete for a capacity-limited global workspace, whose selection parallels Bengio’s
consciousness prior, while a separate graded monitor supports discrete recognition of lapses.
Within a specified cycle of Breath Focus, Mind Wandering, Meta Awareness and Redirect
Attention, recognition could begin while a distraction still held the workspace, an overlap that
was usually brief. Stochastic monitoring checks also allowed intermittent recognition during
ongoing wandering, with long intervals unrecognized. Recognition releases stabilization of
the current regime and modulates the return policy in Meta Awareness, while return remains
possible without it. Breath re-entry, recognition and redirection need not coincide. The
model thus separates access to distracting content, monitoring of attention and recognition of
a lapse, and shows how awareness of wandering can change its regulation without immediately
ending it. This framework could be adapted to other meditation practices, to practice-related
differences between novice and expert meditators, and to modeling subjective experience in
other cognitive tasks.
Keywords: spontaneous thought, computational phenomenology, conscious access, global neu-
ronal workspace, active inference, meta-awareness, mind wandering, focused-attention meditation,
Buddhist psychology, thoughtseeds
1
Introduction
Experiencing a distraction and recognizing it as an attentional lapse are distinct. An account
of attentional regulation must therefore distinguish the content currently experienced, the
recognition that attention has drifted from its object, and the ongoing monitoring that supports
such recognition (Schooler, 2002; Schooler et al., 2011; Dunne et al., 2019). We use access in
Block’s sense, in which content is available for reasoning, report and the guidance of action
(Block, 1995). Content that has gained access is termed experienced content, and a distraction
that has gained access an experienced distraction. Theories of conscious access describe how
content becomes globally available for report and flexible use (Dehaene and Changeux, 2011;
Mashour et al., 2020), whereas accounts of meta-awareness address how ongoing experience itself
becomes available to monitoring and control (Schooler et al., 2011; Dunne et al., 2019). These
1
arXiv:2607.14833v2  [q-bio.NC]  11 Nov 2026

## Page 2

perspectives motivate a question about their interaction. How does an experienced distraction
come to be recognized as a lapse, and what does recognition change?
Meditation practices differ in their cognitive aims and strategies (Dahl et al., 2015) and can
be described along dimensions that include attentional stability and meta-awareness (Lutz et al.,
2008, 2015; Laukkonen and Slagter, 2021). Breath-directed Focused Attention (FA) practice
(¯an¯ap¯anasati) offers a direct setting for this question, because it involves sustaining attention on
the breath, recognizing distraction, and repeatedly returning to the breath (Lutz et al., 2008;
An¯alayo, 2018). Mind wandering is one form of spontaneous thought (Christoff et al., 2016), and
in FA practice it arises against an explicit intention to attend to the breath.
We adopt the four-phase canonical cycle of FA practice (Fig. 1) as a working description
(Hasenkamp et al., 2012; Lutz et al., 2008). Two things change from phase to phase. One is what
attention is on. The other is whether the lapse, the departure of attention from its object, is
known. In this canonical sequence, the lapse becomes known in Meta Awareness (MA), before
attention returns to the breath during Redirect Attention. Knowing the lapse and returning to
the breath are therefore distinct. Mind wandering with and without meta-awareness recruits
overlapping neural systems to different degrees, supporting the distinction between distracting
content and awareness of that content (Christoff et al., 2009). The aim of practice is sustained
awareness of the natural breath (Hart, 1988; An¯alayo, 2018). Early in training this requires
repeated recognition and deliberate return. As practice develops, these regulative skills are
needed less often, and sustaining focus is described as becoming progressively effortless (Lutz
et al., 2008).
Relating such first-person distinctions to neural dynamics calls for explicit links to computa-
tional mechanisms (Lutz et al., 2025). Computational phenomenology provides such links by
relating descriptions of lived experience to models of the processes that organize them (Ramstead
et al., 2022; Sandved-Smith et al., 2021, 2025), extending Varela’s program of bringing cognitive
science and human experience together (Varela et al., 2017). In the model, each phase becomes a
discrete regime. The four-regime organization is specified, while access, monitoring and control
shape the realized sequence. We treat expertise as graded. The novice and the expert pass
through the same cycle, with different dwell times, transition tables and network attractors.
Predictive-processing accounts have interpreted focused-attention meditation in terms of
precision weighting and the regulation of habitual responses, motivating explicit computational
simulations (Lutz et al., 2019). Existing computational models address complementary aspects
of lapse recognition and attentional regulation. A deep parametric active inference model of
attentional control and meta-awareness uses nested inference over cognitive states and their
precision, and simulates focus, unrecognized distraction, recognition and refocusing (Sandved-
Smith et al., 2021). The predictive global neuronal workspace connects active inference with
ignition and report in visual consciousness (Whyte and Smith, 2021). Recurrent-network models
have also examined autonomous shifts between focus and mind wandering through prediction-
error-based regulation of predictive processing (Oyama et al., 2025), and meta-attentional control
of present-centered interoception and internally simulated activity within an allostatic framework
(Idei et al., 2026). Neither of these recurrent-network models represents the recognition of a lapse as
a separate event. Models developed for focused-attention meditation separate attentional control
from stochastic metacognitive sampling (Christian and Agrawal, 2022), or model competition
among task-related and mind-wandering processes, with a meta-task memory supporting a
return to focus (Moye and van Vugt, 2021). We examine a complementary formulation in
which identifiable mental contents compete for a capacity-limited workspace, while a separate
graded monitor, termed monitoring clarity, is driven by the inferred thoughtseed activations.
This formulation distinguishes content access, ongoing monitoring and detection, so that their
interaction can be examined within a specified focused-attention cycle. The question posed above
then divides into three parts, (i) how mental content is represented, (ii) how it gains access, and
(iii) how recognition arises and what it changes.
2

## Page 3

Breath Focus (BF)
sustained attention on the breath
Mind Wandering (MW)
attention involuntarily drifts
Meta Awareness (MA)
recognition of the lapse develops
Redirect Attention (RA)
attention returns to the breath
Attention
drifts
Recognition
begins
Disengage
from distraction
Return focus
to the breath
Figure 1: The Canonical Cycle of Focused-Attention Meditation. The cycle is conceptual-
ized as four distinct phases, following Hasenkamp et al. (2012). (1) Breath Focus (BF) is sustained
attention on the breath (Lutz et al., 2008; MacLean et al., 2010), associated with dorsolateral
prefrontal activity (Hasenkamp et al., 2012). (2) In Mind Wandering (MW), attention drifts
from the breath to thoughts or other distractions, with the lapse not yet known in this canonical
sequence, associated with default mode network (DMN) activity (Christoff et al., 2016; Fox et al.,
2015). (3) Meta Awareness (MA) is the interval in which the lapse can be recognized, engaging
salience-network regions (Hasenkamp et al., 2012; Schooler et al., 2011; Seeley et al., 2007). (4)
Redirect Attention (RA) disengages from distracting content and returns attention to the breath,
engaging frontoparietal executive regions (Hasenkamp et al., 2012; Lutz et al., 2008). Breathing
continues in every phase. The cycle is a canonical idealization. In practice the order can vary,
for example when the mind wanders again before attention is redirected.
Alt text: Four labeled boxes arranged in a loop, Breath Focus, Mind Wandering, Meta Awareness and
Redirect Attention, joined by curved arrows in the canonical order of the focused-attention cycle, with a
short label on each arrow naming the transition.
Representing content. Mental content is represented as thoughtseeds, latent causes of
simulated large-scale network activity. The construct draws on the Neuronal Packet Hypothesis,
which proposes that neuronal packets, self-organizing ensembles of neurons, can form superordinate
ensembles supporting cognitive functions (Yufik, 2019; Ramstead et al., 2021). Yufik et al. (2026)
have since written that “neuronal packets are ‘molecules of meaning’ (or ‘thoughtseeds’ [Kavi et al.,
2024, 2025]), coordinated packet complexes integrate non-contiguous groupings and thus impute
meaning to indefinite stretches in the stimuli streams (unrelated bundles can have values but no
meaning).” How such ensembles map onto large-scale brain dynamics remains open, and the
model treats thoughtseeds as latent causes without committing to a neural implementation. Most
thoughtseeds are first-order contents, what attention can be on, and these compete for workspace
access. Others are monitoring thoughtseeds, which do not enter the workspace and instead
contribute to monitoring. The model implements one, related to recognizing a lapse. Conceptually,
thoughtseeds form a larger dormant inventory of which a small, context-relevant subset is active
at any time. The seed metaphor also draws on Yog¯ac¯ara accounts of ¯alaya-vijñ¯ana (storehouse
consciousness), in which mental seeds (b¯ıja) condition subsequent experience (Waldron, 2003),
and the emphasis on explicitly specified conditions offers a descriptive analogy with dependent
arising (prat¯ıtyasamutp¯ada) (An¯alayo, 2021). Both are conceptual correspondences, and the
four-phase transition structure is specified independently of either. Supplementary Section S5
3

## Page 4

details the contemplative motivations and their limits.
Gaining access. Content representation is distinct from access to that content. Global
Neuronal Workspace (GNW) theory emphasizes the amplification and broadcast that make
selected content available for conscious access (Mashour et al., 2020; Dehaene and Changeux,
2011). Selection into the workspace parallels Bengio’s consciousness prior, in which attention
extracts a low-dimensional conscious state from a high-dimensional representation (Bengio, 2017),
and limits on immediate memory offer a behavioral parallel for capacity constraints (Miller,
1956). Abhidhamma analyses, in which each moment of consciousness (citta) takes a single
object, offer a contemplative parallel for single-content access (Bodhi, 2000). In the model, a
capacity-limited workspace selects among the active thoughtseeds. Access is content-specific, and
accessed content supplies evidence for lapse recognition and contributes to control. The model
addresses functional access and meta-awareness, not phenomenal consciousness.
Recognizing a lapse. Workspace access addresses the selection problem but leaves open the
regulation problem, because an experienced distraction need not be recognized as an attentional
lapse. Recognizing a lapse depends on monitoring, which is distinct from the attention regulation
it supports (Lutz et al., 2008). Meta-awareness can be sustained and need not be propositional
(Dunne et al., 2019; Schooler et al., 2011). In the canonical cycle, awareness of wandering
precedes redirection (Hasenkamp et al., 2012). Yet several alternations between focus and off-task
thought can occur before a lapse is noticed (Zukosky and Wang, 2021). Distracting content that
holds attention can also sustain wandering, consistent with the persistence of task-unrelated
thought (Levinson et al., 2012). The dynamic framework of spontaneous thought describes such
persistence in terms of automatic constraints, which hold attention on salient content outside
cognitive control, as distinct from deliberate constraints exercised through it (Christoff et al.,
2016). Computational accounts of meta-awareness and self-monitoring motivate distinguishing
monitoring from the content it monitors (Sandved-Smith et al., 2021; Dehaene et al., 2017;
Fleming, 2020). In the model, the experienced content represents what attention is on, while a
separate belief tracks whether sustained breath focus is established. Detection marks the onset
of a known lapse, and the lapse stays known while that belief and monitoring support it. A
known lapse can shape subsequent regulation without immediately displacing the distraction or
guaranteeing return to the breath (Section 2.3).
The motivations above converge in a three-layer architecture (Fig. 2). L1 is a physiological
generative process, L2 infers thoughtseeds as latent causes of network activity, and L3 is a capacity-
limited workspace with monitoring and control. L1 simulates large-scale brain networks because
research on meditation and mind wandering has linked attentional regulation to interactions
among them (Brandmeyer and Delorme, 2021; Tang et al., 2015; Fox et al., 2016). The Free
Energy Principle and active inference provide a framework for the inference and control in the
architecture by relating perception, learning, and action to generative models and variational free-
energy minimization (Friston, 2010; Friston et al., 2017a; Ramstead et al., 2020). This connects
inference about mental content with regulation of the physiological activity that supports it. The
simulation is a restricted, active-inference-inspired implementation of this framework (Sections 2.2
and 2.3), and it abstracts from exteroceptive input to examine an internal physiological generative
process, motivated by interoceptive predictive accounts (Barrett and Simmons, 2015). In paired
novice and expert simulations, we examine how content access, monitoring and recognition
interact to shape distraction and return to the breath.
4

## Page 5

Layer 3: Metacognition
Global workspace
content-specific
Accessed thoughtseed
Monitoring clarity
graded
Return policy
exit timing and return
Lapse belief and detection
belief, event, known lapse
Accessed
content
Access prior
learned
Modulates access
Thoughtseed
activity
capacity-limited access
Layer 2: Low-dimensional
latent causes
Thoughtseed repertoire
small active subset (cf. consciousness prior)
Context-active
thoughtseeds
Dormant
thoughtseeds
Forwarded
control
accessed content
known lapse
return policy
Candidate contents
Layer 1: High-dimensional brain networks
Neuronal substrate
Network activation
profiles
seven large-scale
networks
Regime
transitions
dwell-time
distributions and
transition table
Superordinate
ensembles
of neuronal packets
conceptual
motivation
Internal states of the agent
Markov blanket
of the agent
Sensory states
Active states
External
states
(environment)
Ascending evidence (perception)
Descending control (action)
Simulated
Conceptual, not simulated
Figure 2: Conceptual architecture. An illustrative representation of a meditating agent,
focusing on its internal states. Layer 1 (High-dimensional brain networks) is the neuronal
substrate, simulated as network activation profiles. Superordinate ensembles of neuronal packets
(dashed) motivate the hierarchy (Yufik, 2019; Ramstead et al., 2021; Hipólito et al., 2021; Yufik
et al., 2026). Layer 1 also holds the configured regime transitions, a dwell-time distribution
for each regime and a transition table. Layer 2 (Low-dimensional latent causes) holds
the thoughtseed repertoire, of which the context-active thoughtseeds are a small subset, and
relays the control formed in Layer 3 to Layer 1. Circles mark the contents that can enter the
workspace, with the accessed one in orange, and the diamond marks the recognition cue, which
does not enter it. Layer 3 (Metacognition) contains the global workspace (Dehaene and
Changeux, 2011; Mashour et al., 2020) with its learned access prior. Capacity-limited access
(funnel) straddles the L2–L3 boundary and passes candidate contents from L2 to the workspace.
The accessed content is the evidence for the lapse belief and detection, and it is forwarded for
regulation. Monitoring clarity (graded) rises and falls with the inferred thoughtseed activations,
whereas detection is a discrete event that marks the onset of an interval in which the lapse is
known. Ascending evidence (red, perception) and descending control (blue, action) couple the
layers (Friston et al., 2017b). The Markov blanket of the agent (sensory and active states) and
the external states (environment) are shown for context. The nested outlines indicate conceptual
organization, not established conditional-independence boundaries. Solid component boxes are
simulated and dashed boxes give conceptual context. The implemented model is shown in Fig. 3.
Alt text: Schematic of a meditating agent as three nested layers, with brain networks at the bottom, a
thoughtseed repertoire in the middle, and a global workspace with monitoring, lapse belief, detection and
return policy at the top. Red arrows carry ascending evidence and blue arrows descending control.
5

## Page 6

2
Materials and Methods
2.1
Model Scope, Generative Process and Simulation Design
The simulation takes the four-phase cycle of Fig. 1 as a specification, with each phase a regime
st (BF, MW, MA or RA). Regimes are mutually exclusive, while network and thoughtseed
activations are continuous. MA is a configured interval that favors conditions for recognition,
and L1’s transition process determines when it is entered. Recognition itself is the L3 detection
event. It does not trigger entry into MA and can also occur outside MA (Section 2.3). Novice
and expert phenotypes run the same model. They differ only in their dwell-time distributions,
transition tables and network attractors, and share all other settings, including the thoughtseed
priors and the learning rate.
L1 is the generative process for L2 and L3, the simulated physiological dynamics that they
infer and regulate through interfaces between adjacent layers, modeled on Markov blankets
(Kirchhoff et al., 2018) (Fig. 3). This follows hierarchical accounts in which each level treats
the level below as its generative process (Hipólito et al., 2021). The regime is a controlled
explicit-duration semi-Markov process (Yu, 2010). A phenotype- and regime-specific Gamma
dwell-time distribution with mean Ts gives a baseline exit probability hs(a) that depends on
the time already spent in the regime, and on exit the successor is drawn from the phenotype’s
transition table. Broadcast stabilization lowers this probability, and in MA the return policy
also modulates exit timing and supplies the successor (Section 2.3).
A switching multivariate Ornstein–Uhlenbeck (OU) process evolves seven network activations
xt (Gilson et al., 2016; Yeo et al., 2011), namely default mode (DMN), ventral attention (VAN),
dorsal attention (DAN), frontoparietal (FPN), visual (VIS), somatomotor (SOM), and limbic
(LIM). VAN includes the anterior insular and dorsal anterior cingulate territory associated with
salience processing (Seeley et al., 2007). Activity relaxes toward a regime-specific attractor
(Friston et al., 2014),
dxt = −Θ(st)
 xt −µx(st)

dt + σx dWt,
(1)
where Θ(st) is a regime-specific coupling matrix, stable by construction, and µx(st) is the
attractor of the current regime. The attractors are configured profiles rather than measured
signatures. Default-mode activity is not a unique marker of mind wandering (Kucyi et al., 2016;
Groot et al., 2021). Supplementary Section S1.2 gives the coupling matrices, the discretization
and the duration model.
The model implements five context-active thoughtseeds (Kavi et al., 2025, 2026), named
for experiences described in accounts of breath-directed FA practice (Hart, 1988; An¯alayo,
2018). Four are first-order contents, what attention can be on, namely the meditation object
breath_sensation, the distractors pain_discomfort and pending_tasks, and intention_to_return.
The two distractors represent bodily discomfort and self-generated thought, which the Mind
Wandering regime groups together despite their distinct phenomenological character. The fifth,
recognition_cue, is a monitoring thoughtseed, a graded L2 activation. It adds a separate term
to the drive of monitoring clarity and does not hold the workspace. Each thoughtseed has a
configured prior mean activation in every regime, collected in µz(s). MA has the priors of MW
for the four first-order contents, which allows distracting content to remain active in MA, and
only recognition_cue differs, with its highest prior in MA. Supplementary Section S5 gives fuller
descriptions and their contemplative correspondences.
Table 1 lists the main symbols by layer and kind. Agreement with configured quantities
verifies the implementation, whereas emergent quantities such as workspace access, monitoring
clarity and detection are the outcomes the model examines (Section 4.1). Supplementary Table S6
gives the phenomenological interpretation of each quantity and its limit.
6

## Page 7

Table 1: Symbol glossary. Main symbols of Sections 2.1 to 2.3, Fig. 3 and Algorithm 1. The third
column gives the kind of each quantity. Configured and derived quantities are fixed (grey in Fig. 3),
and derived ones are computed once from configured settings. Learned quantities, and those computed
from learned counts, change during training only (yellow). Computed quantities are evaluated during the
simulation (white). Supplementary Section S2 gives the values.
Layer 1: Physiological Generative Process
st
Regime (BF, MW, MA or RA)
computed
xt
Network activations (DMN, VAN, DAN, FPN, VIS, SOM, LIM)
computed
µx(s)
Network attractor for regime s
configured
Ts
Mean dwell time of regime s
configured
hs(a)
Baseline exit probability of regime s on its a-th step, from the
Gamma dwell-time distribution with mean Ts
derived
St
Broadcast stabilization
computed
˜ht
Stabilized exit probability
computed
Layer 2: Thoughtseed Inference and Control
z∗
t
Corrected activations of the five thoughtseeds, passed to L3
computed
ρt(s)
L2’s belief over the regime
computed
W, b
Linear decoder from thoughtseed activations to network activity
learned
Πx
Observation precision
learned
Layer 3: Workspace Access, Monitoring, Detection and Return Policy
ot
Accessed thoughtseed, one of the four first-order thoughtseeds, or
empty slot ∅
computed
β
Access prior over the four first-order thoughtseeds
learned
mt
Monitoring clarity
computed
mrest
Resting monitoring clarity, the target of mt at zero contrast
from learned
counts
et
Check-interval indicator, 1 for τm from a monitoring check
computed
qt
Lapse belief, the estimated probability that sustained breath focus
is not established
computed
Rt
Departure-evidence flag, set when a distractor holds the workspace
computed
ψ(m, q)
Detection condition, m > mrest and q ≥1
2
computed
Dt, ∆t
Recognition indicator, and the detection event at its onset (recog-
nition onset)
computed
E
Return habit over the MA successors, returning (RA) and not
returning (MW)
learned
γt, P(π), Λt
Policy precision, return policy and MA exit-odds factor
computed
Shared Configuration and Derived Quantities
µz(s)
Thoughtseed prior means for regime s
configured
di(s)
Diagnosticity, the share of the prior of thoughtseed i that falls in
regime s
derived
c(i), wi
On-task contrast, the log ratio of the mean prior of i outside MW
to its prior in MW, and on-task weight wi = tanh[c(i)/2]
derived
λ(o)
Lapse evidence, the log ratio of the mean prior of o over MW,
MA and RA to its prior in BF, with λ(∅) = 0
derived
pk
Probability of a monitoring check per step while a distractor holds
the workspace
configured
ck
Check contrast, the recognition_cue term of ¯ct at the cue’s MA
prior
derived
G(π)
Policy score of the regime entered by π
derived
Each phenotype is trained for 12,000 steps and then runs a 4,000-step frozen rollout, which
keeps the learned quantities and resets transient states. Figures and outcome measures use the
evaluation window, the final 2,000 rollout steps. Five paired runs with different random seeds
provide a qualitative robustness check. Specification, parameters and outcome definitions are in
7

## Page 8

Algorithm 1 One simulation step. Lines 1–5 carry the circled numbers of Fig. 3, and the
unnumbered final line runs in training only. The quantities forwarded in line 5 are applied in
line 1 of the next step.
1: Network dynamics and regime (L1). Test for a regime exit with the stabilized exit
probability ˜ht−1 (Eq. (7)), whose odds are multiplied in MA by Λt−1 (Supplementary
Section S1.4). On exit, draw the successor from the transition table, or in MA from the
return policy formed at t −1. Advance xt toward the attractor of st (Eq. (1))
2: Content inference (L2). Predict the regime belief and each regime’s thoughtseed activa-
tions, update ρt from xt, correct each prediction and combine the corrections into z∗
t , which
passes to L3 (Supplementary Section S1.3)
3: Access (L3). Select ot from z∗
t , β and mt−1 (Eq. (2))
4: Monitoring, lapse belief, detection and return policy (L3). Draw a monitoring check
if ot is a distractor, and update mt (Eq. (3)). Update qt from ot at precision mt−1 (Eq. (4))
and then Rt. Evaluate Dt from ψ(mt, qt), Rt and Dt−1, and its onset ∆t (Eq. (5)). Form
P(π) and Λt with γt = Dt mtqt (Eq. (6))
5: Descending control (L3→L2→L1). L2 sends ot, Dt, P(π) and Λt to L1, which forms St
from ot and Dt (Eq. (7)) at its next update
Learning (L2 and L3, training only). Update the decoder and Πx, the access prior β
and the access counts, and if ∆t = 1 add P(π) to the counts of the habit E (Supplementary
Section S1.6)
Supplementary Sections S1–S3.
2.2
Inference, Access and Monitoring
L2 and L3 infer and regulate the L1 process of Section 2.1. Each timestep of dt = 0.2 s runs
the recurrent loop of Fig. 3 in the order of Algorithm 1. No layer receives the regime from
another. L2 infers it from the network activity, and L3 receives only the corrected thoughtseed
activations (Supplementary Section S1.5). Step 1 is the L1 update of Section 2.1, which applies
the descending control of step 5 of the previous timestep. The paragraphs below and in Section 2.3
follow steps 2 to 5.
Step 2, content inference (L2). L2 updates its regime belief ρt(s) and the thoughtseed
activations z∗
t with a switching Kalman filter (Ghahramani and Hinton, 2000). The belief
is predicted with a transition model built from the phenotype’s configured dwell means and
transition table. Each regime predicts the thoughtseed activations from the preceding estimate
and its configured content priors µz(s). The decoder maps each prediction to expected network
activity. Its mismatch with xt, weighted by the observation precision Πx, updates the regime
belief and corrects the predictions, which are combined into z∗
t (Supplementary Section S1.3).
The decoder starts from configured network signatures, the affine map that sends each regime’s
thoughtseed prior means to its network attractor, and is then learned. The corrected activations
stay close to the priors of the inferred regime, while the network evidence can still change access.
Step 3, access (L3). L3 selects which content is experienced. Its single-slot workspace
holds at most one of the four first-order thoughtseeds, and recognition_cue is not a candidate.
Each candidate i has an access drive
ui,t = z∗
i,t + βi + (mt−1 −mrest) wi + ξi,t.
(2)
The drive adds to the inferred activation the learned access prior, a monitoring bias and an
access-history term. The on-task weight wi is positive for on-task content and negative for
the two distractors, so monitoring clarity above its resting value biases the competition toward
on-task content (Desimone and Duncan, 1995). The history term ξi,t favors the current content
8

## Page 9

Layer 3: Metacognition
Layer 2: Low-dimensional latent causes
Layer 1: High-dimensional brain networks
Network activity xt
characteristic activation profiles
Network
dynamics
µx(s)
configured
Regime st
exit lowered by broadcast stabilization St
in MA, exit weighted by Λt, successor from P(π)
configured dwell-time distributions and transition table
Regime belief
ρt
configured
transition model
Thoughtseed repertoire
switching Kalman filter
Context-active
thoughtseeds
z∗
t
decoder, Πx
Content
priors µz(s)
configured
Descending control
ot, Dt, P(π), Λt
Access
prior β
learned
Global workspace
ot
accessed thoughtseed
Monitoring clarity
mt
check interval et
access counts, mrest
Lapse belief
and detection
belief qt, evidence Rt
indicator Dt, onset ∆t
Return policy
P(π), Λt
precision γt = Dt mtqt
learned habit E
mt−1
mt−1
for qt
mt
for Dt
mt
qt
Dt
xt
z∗
t
z∗
t
derived from
the priors, fixed
ot
Dt
P(π), Λt
applied at
the next step
1
1
2
2
3
4
4
4
5
Configured
Learned
Computed during the simulation
Within layer or configured
Ascending evidence (perception)
Descending control (action)
n
Update order
Figure 3: Implemented model and update order. Conventions follow Fig. 2, with ascending
evidence in red, descending control in blue, the accessed thoughtseed as an orange dot, the
recognition cue, which does not hold the workspace, as a green diamond, and lapse belief and
detection as a tint. L2 is not given the regime and infers it from the network activity, scored
with the learned decoder and observation precision. Per step, L3 receives only the corrected
thoughtseed activations, and the quantities derived from the configured content priors (grey
arrow) are fixed. Circled numbers are the lines of Algorithm 1, which gives the order and timing
within one step. Training-only updates are not drawn. Grey boxes are configured, yellow boxes
are learned, and white boxes are computed during the simulation. The realized regime and
L2’s regime belief are computed, so their boxes are white. Their grey insets are the configured
dwell-time distributions and transition table, and the transition model that L2 builds from them.
The layers of Fig. 2 are drawn as stacked lanes rather than nested shells, to show the signals
exchanged between adjacent layers and their order within one step.
Alt text: Three horizontal lanes for Layers 1 to 3 show the signals exchanged in one timestep. Network
activity rises from Layer 1 to Layer 2, which infers the regime from it, corrected thoughtseed activations
rise to the Layer 3 workspace, which holds the learned access prior, and the accessed content, the
recognition indicator and the return policy’s successor probabilities and exit-odds factor descend to Layer
1, which applies them at the next step and forms the broadcast stabilization. Circled numbers 1 to 5
mark the update order. In the thoughtseed box, four circles are the workspace candidates, one orange for
the accessed content, and a diamond set apart marks the recognition cue. Grey boxes are configured,
yellow boxes learned and white boxes computed.
9

## Page 10

through reverberation and progressively weakens it through adaptation, as in competition models
of perceptual bistability (Shpiro et al., 2009). The candidate with the highest drive becomes
ot if its drive reaches the access threshold, and otherwise the slot is empty.
Thresholding
and reverberation give GNW-inspired all-or-none access (Dehaene et al., 1998; Dehaene and
Changeux, 2011; Mashour et al., 2020), and sustained access is repeated selection of the same
content. Supplementary Section S1.4 gives the history term and the adaptation update, and
Supplementary Table S1 the parameter values.
Step 4, monitoring (L3). Monitoring clarity mt is an operational, task-aligned signal. It
integrates, with a delay, how strongly the inferred activations favor on-task content, so it does
not itself measure whether a lapse is recognized. It relaxes toward a bounded target,
mt = mt−1 + dt
τm
 σ[¯ct + cket + logit mrest] −mt−1

,
(3)
where σ is logistic and τm = 2 s. The contrast ¯ct has two parts. The first is the activation-weighted
mean of the on-task contrast c(i) over the four first-order thoughtseeds. The second is a separate
term for recognition_cue, proportional to its activation above its MW prior (Supplementary
Section S1.4). At zero contrast the target is the resting clarity mrest, which is also the reference
for the access bias, detection and the access credit. The term cket lets monitoring re-engage
during ongoing distraction, not only through the recognition_cue term in MA. A monitoring
check is a stochastic, unscheduled event. It can occur at any step at which a distractor holds the
workspace, with a configured probability pk per step shared by both phenotypes, and it does not
depend on the regime, monitoring clarity or the lapse belief. The model specifies when checks
are eligible and their probability, but not why a particular check occurs. Each check sets et to 1
for one monitor time constant (Supplementary Section S1.4). A check can affect access from the
next step, through monitoring clarity.
Step 4, lapse belief (L3). Access to a distractor does not by itself amount to recognizing
the lapse (Schooler et al., 2011; Levinson et al., 2012), so L3 holds a belief qt about the attentional
state, adapted from the attentional level of Sandved-Smith et al. (2021). Here qt is the estimated
probability that sustained breath focus is not established, with the established state approximated
by BF and the other by MW, MA and RA. Each step, the predicted belief is updated in log-odds
by the lapse evidence of the accessed content,
logit qt = logit q−
t + mt−1
dt
τdyn
λ(ot),
(4)
where q−
t
is the belief predicted from qt−1 with dwell-based approximations of the per-step
probabilities that sustained breath focus ends and that it is re-established (Supplementary
Section S1.4), and τdyn = 1 s is the time constant of the thoughtseed dynamics. The lapse
evidence λ(o) is positive for the two distractors and negative for the breath sensation and, more
weakly, for the intention to return. Monitoring clarity sets the precision of this evidence.
2.3
Recognition, Return and Outcome Measures
Recognition and the return policy complete step 4 of Algorithm 1, and step 5 carries them
to L1 as descending control. Each is followed by its outcome measures. Recognition has an
onset, marked by the detection event, and an interval during which the lapse remains recognized.
Return is measured at two levels, breath re-entry into the workspace and the regime exit from
MA to RA. Each run gives one summary per measure over the evaluation window, and Table 2
reports their median and range across the five runs. Supplementary Section S3 gives eligibility
and the treatment of episodes cut by the window, and Supplementary Table S5 the event counts.
Step 4, detection (L3). Detection operationalizes recognition of the lapse. This oper-
ationalization is a mechanistic proposal, and its correspondence with subjective recognition
10

## Page 11

is not assumed (Section 4.2). It uses the condition ψ(m, q) = ⊮[m > mrest] ⊮[q ≥1
2] and a
departure-evidence flag Rt, set when a distractor holds the workspace and cleared when the belief
is below 1
2 without a distractor present. The binary recognition indicator Dt represents whether
a lapse remains recognized in the model. Both Dt and its onset, the detection event ∆t, follow
Dt = ψ(mt, qt) max(Dt−1, Rt),
∆t = Dt (1 −Dt−1).
(5)
The lapse belief alone therefore cannot start detection. Onset also requires the departure-evidence
flag, which only a distractor in the workspace sets. The event marks recognition onset. The
recognition interval follows while the indicator remains 1, and it ends at recognition offset, the
first later step with Dt = 0, when clarity has reached its resting level or the belief has fallen
below 1
2. The indicator controls policy modulation and the release of stabilization, while its onset
triggers habit learning. Supplementary Section S1.4 gives the update of Rt. Detection does not
displace the accessed content. In MA, the recognition_cue term of ¯ct can support monitoring
clarity while distractor evidence supports a high lapse belief, allowing recognition to begin while
a distractor still holds the workspace. During Mind Wandering, the check term of Eq. (3) can
provide such support. The rule permits this overlap by construction, while its frequency and
duration are outcomes.
Recognition measures. Each detection event in the window is followed until the window
ends. Breath re-entry is the first later step at which the breath sensation regains the workspace.
The breath re-entry proportion is the share of all events, including those with the breath already
present, followed by breath re-entry before or at recognition offset, and the recognition-to-breath
latency is the time from the event to that re-entry. Same-distractor overlap runs from an
event with a distractor in the workspace until recognition offset or until that distractor leaves.
Recognition during established Mind Wandering counts detection events at least 3 s after MW
entry, which excludes the early onsets supported by clarity carried over from the preceding regime.
It is reported per minute of such time and, over complete MW episodes longer than 3 s within
the window, as the share of episodes without a recognition onset after that point and the longest
stretch of each episode without recognition.
Step 4, return policy (L3). For MA exits, L3 scores the two exits, returning (π = RA)
and not returning (π = MW), against a learned habit E with precision γt = Dt mtqt, monitoring
clarity weighted by the lapse belief while the lapse is recognized,
P(π) = softmaxπ
 ln E(π) −γt G(π)

.
(6)
Here G(π) is a one-step, active-inference-inspired score of the regime sπ entered by π (Friston
et al., 2017a). It is the cross-entropy of a proxy content forecast built from the entered regime’s
configured priors against a preference for contents diagnostic of BF (Supplementary Section S1.4).
Eq. (6) has the standard form of a prior over policies, in which the precision γt weights the score
G relative to the habit (Smith et al., 2022). Here it is computed at each step, without a separate
precision update. The score is lower for returning, so as γt rises the choice shifts from the habit
toward returning. At γt = 0, including whenever Dt = 0, the policy equals the learned habit E,
consistent with habitual policy selection at low precision (Hesp et al., 2021). The policy selects
the successor regime and does not hold the workspace, and the experienced intention to return is
the separate content intention_to_return.
Step 5, descending control (L3→L2→L1). Layers exchange signals only with adjacent
layers, so L3 influences L1 through L2. L2 forwards the accessed content, the recognition
indicator, the return policy and the exit-odds factor Λt. At its next update, L1 uses them to set
stabilization, exit timing and the successor regime. From the content and the indicator it forms
the broadcast stabilization St, which lowers the exit probability,
St = (1 −Dt) dot(st),
˜ht = hst(at + 1) (1 −St),
(7)
11

## Page 12

where at is the number of steps already spent in the regime and d∅≡0 for an empty slot.
First-order content holding the workspace stabilizes the current regime in proportion to its
diagnosticity for that regime, so a distractor holding the workspace in MW stabilizes MW. An
empty workspace provides no stabilization. Recognition releases stabilization without forcing
redirection. In MA, Λt scales the odds of ˜ht, using the same scores as the successor policy.
Supplementary Section S1.4 gives the resulting exit probability and how it changes with precision.
Return measures. Return effort is read out at an MA exit at step t as DKL[Pt−1(π) ∥E],
the divergence of the applied policy, formed at t −1, from the habit (Parr et al., 2023). It does
not act on the dynamics, and its window value averages all MA exits, with or without a detection
event. An MA episode that begins in the window and contains a detection event is qualifying. Its
recognition-to-RA latency runs from its first detection event to RA entry when it exits directly
to RA, and the within-run summary is the median, as for the recognition-to-breath latency.
Learning. Five quantities are learned during training, namely the decoder, the observation
precision, the access prior, the access counts and the return habit. The decoder takes one
gradient step per timestep on the reconstruction error, and the observation precision follows
a variational-Laplace update (Friston et al., 2007). The other three are counts in Dirichlet
priors, as in active-inference learning (Friston et al., 2017a). The breath-access prior gains an
access credit based on monitoring clarity above its resting level at re-entry, awarded after the
required uninterrupted hold, so practice raises it through returns supported by monitoring, a
proposed mechanism of practice learning, with its contemplative motivation in Supplementary
Section S5. The access counts record which content holds the workspace and set resting clarity.
The return habit starts from the phenotype’s MA row of the transition table and adds the return
act formed at each detection event (Friston et al., 2016). The frozen rollout omits these updates
(Supplementary Section S1.6).
3
Simulation Results
Figures 4–6 show one illustrative run per phenotype, training seed 103, chosen by inspection of
the five runs as the one whose window shows the lapse, recognition and return sequence of both
phenotypes most clearly. It is not a representative run, and its expert-novice differences need not
follow every five-run median direction. Unless otherwise stated, summaries use the evaluation
window (Section 2.1), and Fig. 6 shows a shorter interval around selected events. Table 2
summarizes recognition and return across the five runs, and Supplementary Table S4 gives paired
expert-minus-novice differences for these and other measures. These five-run summaries are
the context for phenotype comparisons, and they describe stochastic variability, not population
effects. Supplementary Fig. S1 gives training and rollout diagnostics.
3.1
Configured Dynamics, Workspace Access and Monitoring
Fig. 4 summarizes regime-conditional profiles. The configured regime attractors set targets, and
the plotted profiles are time averages of the realized stochastic trajectory. Over the evaluation
window, the most probable regime under L2’s belief ρt matched the regime drawn by L1 on
99.9% (expert) and 100.0% (novice) of steps.
Network activation profiles. In Breath Focus, the realized expert and novice means are
0.348 and 0.495 for DMN, 0.652 and 0.583 for DAN, and 0.700 and 0.600 for FPN. The configured
phenotype contrast represents reduced self-referential processing and sustained attention directed
toward the breath (Brewer et al., 2011; Hasenkamp et al., 2012; MacLean et al., 2010). During
Mind Wandering, DMN means are 0.695 (expert) and 0.815 (novice). During MA, VAN means
are 0.818 and 0.827. VAN elevation reflects the configured MA attractor, not detection, which
also occurs in other regimes (Section 3.2).
Regime durations and transitions. Realized mean Breath Focus dwells were longer
12

## Page 13

(A)
DMN
VAN
DAN
FPN
VIS
SOM
LIM
0.2
0.4
0.6
0.8
1.0
Breath Focus
DMN
VAN
DAN
FPN
VIS
SOM
LIM
0.2
0.4
0.6
0.8
1.0
Mind Wandering
DMN
VAN
DAN
FPN
VIS
SOM
LIM
0.2
0.4
0.6
0.8
1.0
Meta Awareness
DMN
VAN
DAN
FPN
VIS
SOM
LIM
0.2
0.4
0.6
0.8
1.0
Redirect Attention
Regime-Conditional Network Activation Profiles
Expert
Novice
(B)
Breath
Focus
Mind
Wandering
Meta
Awareness
Redirect
Attention
To Regime
Breath Focus
Mind Wandering
Meta Awareness
Redirect Attention
From Regime
0.86
0.14
0.78
0.22
0.22
0.78
0.89
0.11
Observed exits: Breath Focus=7, Mind Wandering=9, Meta Awareness=9, Redirect Attention=9
Novice Transition Dynamics
Breath
Focus
Mind
Wandering
Meta
Awareness
Redirect
Attention
To Regime
Breath Focus
Mind Wandering
Meta Awareness
Redirect Attention
From Regime
0.88
0.12
0.78
0.22
1.00
0.80
0.20
Observed exits: Breath Focus=8, Mind Wandering=9, Meta Awareness=7, Redirect Attention=10
Expert Transition Dynamics
0.0
0.2
0.4
0.6
0.8
1.0
Probability
0.0
0.2
0.4
0.6
0.8
1.0
Probability
Regime Transition Dynamics
Figure 4: Regime-conditional profiles and transitions. Values are descriptive summaries
over the evaluation window of one seed-103 run per phenotype. (A) Network activation
profiles. Regime-conditional average activations. (B) Transition dynamics. Conditional
transition proportions, excluding self-transitions. Observed exit counts by source regime are
printed below each panel.
Alt text: Panel A shows four radar charts of seven network activations, one per regime, with the expert
as a solid line and the novice dashed. The expert has lower default mode and higher attention-network
activation in Breath Focus. Panel B shows two heat maps of observed transition proportions between
regimes for novice and expert, with exit counts printed beneath.
and Mind Wandering dwells shorter in the expert, as configured. Supplementary Table S2 sets
the realized mean dwells of all four regimes beside the configured means Ts. Fig. 4B gives the
observed transition proportions, which are descriptive and rest on small exit counts, printed
beneath each panel. In this run RA→BF was lower in the expert, as in the five-run median,
and the MW→MA and RA→BF differences both varied in direction across runs (Supplementary
Table S4).
Workspace access, monitoring and recognition. Fig. 5 places the three layers on one
timeline over the evaluation window. In the illustrated runs, regime changes in the network
activations (L1) were accompanied by changes in the inferred thoughtseed activations (L2) and
in workspace content (L3), and monitoring clarity followed with a delay. Clarity was typically
high during Breath Focus, lower during Mind Wandering, and rose in Meta Awareness, where
the recognition_cue activation was high. The breath sensation held the workspace on 53.8%
13

![page13_img1.png](images/page13_img1.png)

![page13_img2.png](images/page13_img2.png)

![page13_img3.png](images/page13_img3.png)

![page13_img4.png](images/page13_img4.png)

## Page 14

of steps in the expert run and 43.5% in the novice run, with mean breath-access runs of 4.3
and 3.4 s. During Mind Wandering, distractor content held the workspace on 80.9% and 80.5%
of steps. Mean monitoring clarity within Breath Focus was 0.79 (expert) and 0.73 (novice).
These differences arise under shared access and monitoring rules, from the configured phenotype
dynamics and what each phenotype learned under them. Recognition onsets and recognition
intervals are marked above the clarity trace and are examined in Section 3.2.
3.2
Distraction, Recognition and Return
Recognition and continued distraction.
Fig. 5 shows recognition onsets outside MA,
including brief recognitions early in Mind Wandering, while clarity carried over from Breath
Focus was still above its resting level, and recognitions later in Mind Wandering. Across the
five evaluation windows, most recognition onsets in Mind Wandering ended before any breath
re-entry, as monitoring clarity declined. In Meta Awareness, most onsets were followed by
breath re-entry before recognition offset, and a smaller number occurred with the breath already
present. Supplementary Table S5 gives the onset outcomes by regime. Recognition and the same
distraction overlapped briefly in both phenotypes, with medians under a second (Table 2). The
proportion of distraction time with recognition was lower in the expert in the median paired
difference, which varied in direction across runs (Supplementary Table S4). Pooled over the five
runs, a distractor held the workspace at 29 of 36 expert and 21 of 37 novice recognition onsets in
MA.
Recognition during established wandering. With monitoring checks, recognition also
began well after MW entry. Pooled over the five evaluation windows, recognition onsets during
established Mind Wandering occurred at 1.9 (expert) and 2.3 (novice) per minute of such time.
Recognition remained intermittent. The share of complete episodes with no recognition onset
after the first 3 s was 0.59 and 0.44, and the 90th percentile of the longest stretch without
recognition was 19.2 and 31.4 s (counts in Supplementary Section S4). The lower novice share at
comparable rates is consistent with the longer configured novice Mind Wandering dwell, which
gives episodes more opportunities for a check at the same per-step probability. It reflects the
configured dwell difference and is not evidence about novice practitioners. A distractor held the
workspace at 0.73 (expert) and 0.53 (novice) of these onsets. A check requires a distractor at the
check step, but recognition can begin on a later step, after the breath sensation has entered the
workspace.
Selected trajectories. Fig. 6 shows two selected events per phenotype. Panel A shows
recognition in Meta Awareness while the same distractor remains in the workspace, in a lapse
selected because it ran from Mind Wandering through Meta Awareness and Redirect Attention to
Breath Focus. In both examples recognition began while the distractor still held the workspace,
so recognition did not displace it. After the distractor left, the breath sensation regained the
workspace while the regime was still Meta Awareness, and Redirect Attention and Breath Focus
followed. Recognition continued beyond the breath re-entry and ended early in Breath Focus,
when the lapse belief fell below 1
2. It lasted longer in the novice example, in which a distractor
re-entered once after the breath first returned. Panel B shows the first recognition onset during
established Mind Wandering within a check interval, with nothing after the onset selected. In
both examples a check occurred while a distractor held the workspace, the breath sensation then
entered the workspace, and a brief recognition began while the regime was still Mind Wandering.
Recognition ended as clarity fell after the check interval, and Mind Wandering continued until
the configured exit to Meta Awareness, where a new recognition began. In the expert example, a
second check was followed by another brief recognition. Breath re-entry and recognition offset
provide separate endpoints for the measures summarized across runs in Table 2.
Return and recognition offset. The median observed breath re-entry proportion was
higher in the expert (Table 2). Among eligible re-entries, the across-run median of within-run
median recognition-to-breath latencies was lower in the expert, but the paired difference varied
14

## Page 15

0.0
0.2
0.4
0.6
0.8
1.0
Monitoring clarity mt
Layer 3: workspace content and recognition (band above the clarity axis), monitoring clarity mt (trace)
0.0
0.2
0.4
0.6
0.8
1.0
Thoughtseed Activation
Layer 2: Thoughtseed Trajectories
breath_sensation
pain_discomfort
pending_tasks
recognition_cue
intention_to_return
0
50
100
150
200
250
300
350
400
Time (s)
0.0
0.2
0.4
0.6
0.8
1.0
Network Activation
Layer 1: Network Dynamics
DMN
VAN
DAN
FPN
VIS
SOM
LIM
Hierarchical Dynamics (Novice)
breath_sensation
pain_discomfort
pending_tasks
recognition_cue
intention_to_return
Detection event Δt
Lapse known, Dt = 1
regime BF: Breath Focus
regime MW: Mind Wandering
regime MA: Meta Awareness
regime RA: Redirect Attention
(A) Novice
0.0
0.2
0.4
0.6
0.8
1.0
Monitoring clarity mt
Layer 3: workspace content and recognition (band above the clarity axis), monitoring clarity mt (trace)
0.0
0.2
0.4
0.6
0.8
1.0
Thoughtseed Activation
Layer 2: Thoughtseed Trajectories
breath_sensation
pain_discomfort
pending_tasks
recognition_cue
intention_to_return
0
50
100
150
200
250
300
350
400
Time (s)
0.0
0.2
0.4
0.6
0.8
1.0
Network Activation
Layer 1: Network Dynamics
DMN
VAN
DAN
FPN
VIS
SOM
LIM
Hierarchical Dynamics (Expert)
breath_sensation
pain_discomfort
pending_tasks
recognition_cue
intention_to_return
Detection event Δt
Lapse known, Dt = 1
regime BF: Breath Focus
regime MW: Mind Wandering
regime MA: Meta Awareness
regime RA: Redirect Attention
(B) Expert
Figure 5: Hierarchical dynamics with continuous thoughtseed trajectories. One run per
phenotype over the evaluation window, novice in (A) and expert in (B). The top row (L3) shows
monitoring clarity mt with the accessed workspace content as a colored strip, with triangles
at recognition onsets and bars where the lapse is known, the middle row (L2) shows the five
continuous thoughtseed activations, and the bottom row (L1) shows the seven Yeo-network
activations. The concurrent regime is shaded behind all three rows. Time is measured from the
start of each run’s evaluation window. All traces are on the activation scale [0, 1], and the L2
and L1 traces are smoothed for legibility by exponential moving averages (α = 0.2 and 0.3).
Alt text: Two stacked panels, novice above and expert below, each with three rows. The rows show
monitoring clarity with a colored strip of workspace content, recognition-onset triangles and
recognition-interval bars, then five thoughtseed and seven network activation traces. Pale bands mark the
regime. The expert spends more of the window in Breath Focus with higher monitoring clarity.
15

## Page 16

Regime (L1)
Novice
MW
MA
RA
BF
Expert
MW
MA
RA
BF
Workspace (L3)
Same-distractor overlap 0.4 s
Same-distractor overlap 0.6 s
Lapse known (L3)
10.0 s
4.6 s
0.5
1.0
Monitoring clarity
mt (L3)
mrest
mrest
−8
−4
0
4
8
12
16
Time from recognition onset (s)
0.0
0.5
1.0
Lapse belief
qt (L3)
1/2
−8
−4
0
4
8
12
16
Time from recognition onset (s)
1/2
Regime (L1)
Novice
MW
MA RA
BF
Expert
MW
MA
RA
BF
Workspace (L3)
Lapse known (L3)
0.8 s
1.0 s
−10
0
10
20
30
Time from recognition onset (s)
0.0
0.5
1.0
Monitoring clarity
mt (L3)
mrest
−10
0
10
20
30
Time from recognition onset (s)
mrest
A
B
breath_sensation
pain_discomfort
pending_tasks
intention_to_return
Recognition onset
First breath re-entry
Recognition offset
Monitoring check
Check interval
Figure 6: Selected recognition events. Each panel shows one selected event per phenotype,
novice left and expert right, aligned on recognition onset (0 s), from the illustrative run (seed 103,
chosen by inspection of the five runs). The events are selected illustrations, not representative
episodes. (A) The first recognition onset in MA in the window at which the same distractor
holds the workspace from the step before onset to the step after it, selected for a lapse that
runs from Mind Wandering through Meta Awareness and Redirect Attention to Breath Focus.
Vertical lines mark recognition onset, the first breath re-entry and recognition offset, and the
short black marker shows the same-distractor overlap. (B) The first recognition onset at least
3 s after MW entry within a check interval, with nothing after the onset selected. Gold ticks
mark monitoring checks, and gold bars mark the ten steps from each check, one monitor time
constant, during which the check adds drive to monitoring clarity. Black bars mark intervals in
which the lapse is recognized. A check interval beside an onset shows their timing, not that the
check caused the onset. Panel B omits the lapse-belief track. The regime is L1’s state, and the
other tracks are computed in L3 without access to the regime.
Alt text: Two panels of novice and expert columns aligned on a recognition onset at time zero, with
tracks for regime, workspace content, lapse known and monitoring clarity, and in panel A also lapse
belief. In panel A, recognition begins in Meta Awareness while a distractor holds the workspace, the
breath sensation re-enters, and Redirect Attention and Breath Focus follow. In panel B, a check occurs
during Mind Wandering, the breath sensation enters the workspace, a brief recognition follows, and Mind
Wandering continues before Meta Awareness, Redirect Attention and Breath Focus.
16

## Page 17

Table 2: Recognition and return across the five runs. Each cell is the median of five
within-run summaries, one per training seed 100–104 over the evaluation window, with the range
across runs in parentheses. The proportion is a median of per-run proportions, not a pooled
proportion. The two latency rows both start at a detection event and measure return at different
levels, breath re-entry into the workspace and RA entry. They are conditional on different eligible
cases, named in each row. A summary without eligible cases is unavailable. Definitions are in
Section 2.3, eligibility in Supplementary Section S3, paired differences in Supplementary Table S4
and event counts in Supplementary Table S5.
Measure
Within-run
summary
Expert
Novice
Recognition onsets with breath re-entry
before or at recognition offset
proportion of all
onsets
0.38 (0.31–0.56)
0.35 (0.25–0.44)
Recognition-to-breath latency (s), among
those re-entries
median
1.5 (1.2–2.2)
2.4 (1.0–2.7)
Recognition-to-RA latency (s), qualifying
MA episodes with a direct RA exit
median
1.8 (0.5–2.3)
2.8 (2.3–5.9)
Same-distractor recognition overlap (s),
onsets with a distractor in the workspace
median
0.6 (0.4–1.0)
0.6 (0.5–0.8)
in direction. Regime-level return is a different endpoint. Over qualifying MA episodes with a
direct exit to Redirect Attention, the across-run median recognition-to-RA latency was also lower
in the expert, and the paired difference was negative in all five runs (Supplementary Table S4).
Among events with breath re-entry before or at recognition offset, recognition usually continued
beyond that re-entry. Supplementary Section S4 gives the time from the first breath re-entry to
recognition offset and how often a distractor recurred in that interval.
3.3
Learning and Practice
Breath access. Training raised the breath-access prior from a uniform initial prior to 0.53 and
0.49, and the learned access counts set resting clarity at 0.57 and 0.49. Over training, the mean
breath-access run lengthened in 5/5 expert and 2/5 novice robustness runs, and the five-run
median lengthened only in the expert (Supplementary Fig. S2).
Return policy. In the illustrative runs, by the end of training the habit’s probability of
returning had reached 0.975 for the expert and 0.838 for the novice, from configured priors of 0.95
and 0.70. Over all MA exits in the window, the mean return effort in these runs was 0.003 nats
for the expert and 0.016 nats for the novice. The expert-minus-novice return-effort difference was
negative in all five paired runs (Supplementary Table S4). The expert’s habit assigns a higher
probability to returning, so a return-favoring policy can remain closer to it. Between the first
and last training blocks of 2,000 steps, the mean return effort at MA exits fell from 0.006 to
0.003 nats for the expert and from 0.025 to 0.017 nats for the novice, and it fell in 5/5 expert and
5/5 novice robustness runs (Supplementary Fig. S2).
4
Discussion
The central result is a proposed mechanism that dissociates experiencing a distraction from
recognizing it. Detection is a separate L3 event that leaves the accessed content in place. In
Meta Awareness, recognition can begin while a distractor still holds the workspace, and the
distractor can then leave while the lapse remains recognized (Fig. 6). Same-distractor overlap
ended either when clarity fell to its resting level or when the distractor left the workspace.
Sustained recognition during ongoing, uninterrupted distraction remains transient in these runs,
typically resolving in under a second (Table 2). Recognition usually continued beyond breath
17

## Page 18

re-entry (Section 3.2). In the model, the breath becoming experienced again and sustained breath
focus being judged re-established are distinct events. Their temporal separation has not been
tested against experience.
Monitoring checks extend recognition into established Mind Wandering. Because a check is
unscheduled and recognition follows only when the detection conditions hold, recognition came
and went within established wandering while long stretches remained unrecognized (Section 3.2),
consistent with accounts in which meta-awareness of mind wandering is intermittent and wandering
often continues unnoticed (Schooler, 2002; Schooler et al., 2011). Checks during established
wandering are therefore unscheduled occasions for recognition, although a random check is not
claimed to share the phenomenology of spontaneous thought. Recognition during wandering was
brief and did not by itself bring return.
Recognition changes regime persistence and the choice made on an MA exit. An accessed
distractor stabilizes Mind Wandering, while the learned habit supplies the default return choice
(Wood and Rünger, 2016). These offer limited analogies with automatic constraints on thought
and action in the dynamic framework of spontaneous thought (Christoff et al., 2016). Recognition
releases stabilization and lets the MA policy depart from habit, a limited analogue of deliberate
constraint. That departure was small because the habit already favored returning. Recognition
does not force return, and return effort excludes its effect on exit timing. The fall of return
effort over training (Section 3.3) does not establish effortless focus (Lutz et al., 2008). This is an
interpretive correspondence. The model does not measure spontaneity, and Mind Wandering
onset is configured.
The results differ in how directly they follow from the configuration. The four-regime cycle
and the phenotype dwell times, transition probabilities and network attractors are configured.
L2 infers the regime with network signatures configured from the L1 attractors, and its belief
matched the generated regime on nearly every step (Section 3.1). Thoughtseeds therefore largely
follow their regime-conditioned priors, and regime-level quantities, such as how often the breath
holds the workspace, are strongly shaped by the configured regime structure. The timing of
access and monitoring events is not fixed in advance but arises from the configured rules and
each run’s stochastic history. Monitoring checks occur with a configured probability, but whether
and when recognition follows a check depends on clarity, the lapse belief and the workspace
content. Where recognition begins, whether the breath re-enters before Redirect Attention, and
how long same-distractor overlap lasts are outcomes. Detection itself requires that a distraction
has been experienced in the current lapse, with clarity above its resting level and a lapse belief
of at least one half, so the rule was designed to produce recognition-like events. Their occurrence
is therefore not independent evidence that the model explains conscious recognition.
The expert-novice differences are consequences of the assumed phenotype settings. The
two phenotypes share their update rules and every constant outside the phenotype tables.
L2’s starting decoder and transition model, L3’s lapse-belief transitions and the habit prior
are derived from those tables, and learned values diverge with training. Longer breath-access
runs, higher monitoring clarity and lower return effort in the expert held in every paired run
(Supplementary Table S4). They are outcomes of the model under these assumptions, not
independently established characteristics of meditation expertise. Other measures, such as the
recognition-to-breath latency and some transition proportions, varied in direction across runs.
The present study advances the computational phenomenology of mental action in focused-
attention meditation (Ramstead et al., 2022; Sandved-Smith et al., 2025) by relating first-person
descriptions of meditative states to simulated network dynamics. The three-layer hierarchy
(networks, thoughtseeds, metacognition) formalizes nested control over attentional contents, con-
sistent with predictive-processing accounts (Laukkonen and Slagter, 2021), classical descriptions
of meditation (An¯alayo, 2018) and accounts of self-organizing modes of brain function (Safron,
2020). By grounding L1 in the organization of large-scale brain networks (Yeo et al., 2011) and
motivating the hierarchy by the Neuronal Packet Hypothesis (Ramstead et al., 2021; Yufik, 2019),
18

## Page 19

the model offers a biologically motivated implementation of competitive interactions among latent
states. The hierarchy also orders timescales (Kiebel et al., 2008), though not strictly by layer
(Section 4.2). That monitoring integrates more slowly than access selects is a modeling choice,
motivated by dissociations between experience and awareness of that experience (Schooler, 2002;
Dehaene et al., 2017).
The hierarchy also separates automatic inference from monitoring-dependent regulation. L2
infers all candidate contents in the Helmholtzian sense of unconscious inference, which contributes
to belief updating without the inferred content being accessed (Hohwy, 2013; Parr et al., 2022).
Only the content selected into the L3 workspace is accessed, and monitoring bears on that
content. This boundary offers a functional analogy with dual-process accounts, which contrast
autonomous processes that generate default responses (System 1) with processing that draws on
working memory to revise them (System 2) (Evans and Stanovich, 2013; Kahneman, 2011). L2’s
content inference is System-1-like, and regulation that depends on monitoring is System-2-like in
its control function.
The deep parametric model of Sandved-Smith et al. (2021), from which the lapse belief is
adapted, uses a meta-awareness level to set the precision of evidence about the attentional state.
Here a monitoring check transiently adds drive to monitoring clarity, which weights evidence
about the attentional state, but checks occur with a configured probability and are not selected for
their epistemic value. The present model addresses a different question, how identifiable contents
compete for workspace access and how a distinct recognition event relates to the experienced
content. In recurrent-network models, shifts between focus and mind wandering arise within the
networks’ own dynamics (Oyama et al., 2025; Idei et al., 2026). Here the four-regime organization
is specified instead.
4.1
Empirical Correspondences and Measurement Relations
Table 3 sets each simulated signature against an empirical parallel and marks it as configured
or emergent. A mechanism can be enabled by construction while its frequency, timing, and
phenotype contrast remain outcomes to test.
Table 3: Empirical correspondences. For each simulated signature, the mechanism that
generates it, the empirical finding it parallels, and its epistemic status. Configured signatures
were built into the phenotype parameters or the shared rules and do not independently validate
those assumptions. Emergent signatures are outcomes not directly specified.
Simulated signature
Generating mechanism
Empirical parallel
Epistemic
status
Longer Breath Focus and
shorter Mind Wandering
dwells in experts
(Supplementary Tables S2
and S4)
Phenotype dwell priors
Sustained-attention gains with
training (MacLean et al., 2010).
Reduced mind wandering with
practice (Brandmeyer and Delorme,
2021; Tang et al., 2015)
Configured
Lower expert DMN,
higher DAN/FPN during
focus (Fig. 4A)
Phenotype network
attractors µx(s)
Reduced DMN engagement in
experienced meditators (Brewer et al.,
2011). Greater attention-related
activation in long-term practitioners
than in novices, with an inverted-U
across practice hours
(Brefczynski-Lewis et al., 2007)
Configured
VAN elevation in Meta
Awareness (Fig. 4A)
MA attractor profile
Salience-network activity at
awareness of mind wandering,
approximated here by the VAN
variable (Hasenkamp et al., 2012;
Seeley et al., 2007)
Configured
19

## Page 20

Simulated signature
Generating mechanism
Empirical parallel
Epistemic
status
Transitions favor the
MW→MA→RA→BF
route (realized
proportions in Fig. 4B)
Configured dwell-time
distributions and transition
table. Stabilization changes
exit timing, and in MA the
return policy changes exit
timing and successor choice
Four-phase cycle structure
(Hasenkamp et al., 2012). Attentional
regulation (Brandmeyer and Delorme,
2021)
Configured
Recognition onset while a
distractor holds the
workspace, in MA and in
other regimes (Fig. 6,
Section 3.2), with brief
same-distractor overlap
(Table 2)
Detection rule of Eq. (5),
which leaves the accessed
content in place
Self-caught reports of mind wandering
(Schooler et al., 2011). Reported
awareness of mind wandering during
breath focus (Hasenkamp et al., 2012)
Overlap
permitted
by con-
struction.
Observed
frequency
and
duration
emergent
Longer breath-access runs
in the expert (Fig. 5,
Supplementary Table S4
and Fig. S2)
Configured phenotype dwells,
capacity-limited access with
reverberation and
adaptation, and shared
access learning
GNW access and sustained broadcast
(Mashour et al., 2020; Dehaene and
Changeux, 2011). Improved sustained
attention with training (MacLean
et al., 2010)
Emergent
Higher monitoring clarity
during Breath Focus in
the expert (Fig. 5,
Supplementary Table S4)
Slow monitor driven by
inferred first-order
activations and the
recognition cue, with resting
level learned from
accessed-content counts
Experts report more accurate
introspection (Fox et al., 2012) and
greater meta-awareness (Levinson
et al., 2014). How these measures
map onto mt remains open
Emergent
Intermittent recognition
during established Mind
Wandering, with long
unrecognized stretches
(Section 3.2)
Checks are eligible while a
distractor holds the
workspace. A check
transiently adds drive to
monitoring clarity, and
detection follows only when
its conditions hold
Intermittent meta-awareness during
mind wandering, which often
continues unnoticed (Schooler, 2002;
Schooler et al., 2011)
Check
probability
configured.
Recogni-
tion timing
and
frequency
emergent
Distractor access without
detection
Access has no monitoring
threshold, and distractors
lower the monitor’s drive
Experience without
meta-consciousness (Schooler, 2002).
Mind wandering and working memory
(Levinson et al., 2012)
Configured
Three distinctions shape comparison with experience. First, recognition onset need not
coincide with departure from Breath Focus or entry into MA (Schooler et al., 2011; Hasenkamp
et al., 2012). Second, return to the breath and entry into the Redirect Attention regime describe
different aspects of recovery and need not occur together (Table 2), and faster regime-level
return did not mean uniformly faster return to the breath (Section 3.2). Third, the proportion
of distraction time with recognition is not an expertise scale. Its median paired difference was
negative but varied in direction across runs, and its numerator and denominator both differ
between the phenotypes, for example through the expert’s higher breath access, so its mechanism
remains unresolved.
The expert’s higher monitoring clarity arises here through phenotype-dependent inferred
activations and learned access counts, with shared monitor parameters. Empirical work suggests
that expertise also improves monitoring while on task (Fox et al., 2012; Levinson et al., 2014;
Baird et al., 2014), although these measures index introspective accuracy and reported meta-
awareness rather than monitoring clarity as defined here. The model is therefore a baseline in
which expertise acts on monitoring only through these routes.
The quantities in Table 2 are model-generated comparisons, and their experimental coun-
terparts are proposed measurement relations, not equivalents. Self-caught reports or button
20

## Page 21

presses mark reports of noticing (Hasenkamp et al., 2012), but comparison with detection and
later regime transitions requires procedures that identify recognition and redirection boundaries
(Hasenkamp et al., 2012; Lutz et al., 2025). Thought probes can compare accessed content with
reported breath-related or distracting content, and can ask whether distraction was accompa-
nied by awareness of mind wandering (Schooler et al., 2011), which parallels the proportion of
distraction time with recognition (Supplementary Table S4). Resumed breath-related report
or breath counting (Levinson et al., 2014) could time the return to the breath after reported
recognition, although breath counting does not measure the belief threshold. Same-distractor
overlap and the recognition interval have no validated measurement counterpart (Supplementary
Table S6). At the network level, state-space models such as GLHMMs (Vidaurre et al., 2025)
fitted to meditation fMRI can estimate network-state occupancy and transitions, and neural
markers of conscious access offer a candidate comparison for workspace events (Mashour et al.,
2020). Neither uniform expert superiority nor a fixed order of recognition, intention and return is
required for these comparisons to be informative. These mappings require an observation model
linking simulation variables to measurements, and the present runs remain descriptive.
4.2
Limitations and Future Directions
The workspace is a deliberately reduced form of GNW, a discrete-time, thresholded winner-
take-one rule with reverberation and adaptation in place of a network of spiking populations.
It is also functional. Network analyses identify a workspace with a functional rich club of hub
regions that integrates perceptual, memory, evaluative and attentional information (Deco et al.,
2021), whereas the model treats access as a property of the workspace slot, independent of any
particular L1 network. Report, episodic memory, and elaboration of accessed content lie outside
the model.
Network evidence, weighted by the learned observation precision, changes the corrected
activations entering access competition, but workspace content still tracks the L1-generated
regime closely. How much of access reflects reverberation, adaptation and learning rather than
the regime structure remains to be separated in controlled runs. The access-credit rule rewards
only the breath sensation, and other learned access biases, such as habitual rumination, lie
outside the model. Relatedly, the five thoughtseeds modeled here are a fixed context-active
subset of a larger dormant inventory. The present implementation represents only the active
subset, so the restriction to five is imposed by construction.
The four-phase organization follows Hasenkamp et al. (2012), whereas the dwell-time distribu-
tion and transition table are configured here, and entry into MA follows the transition table. L3’s
lapse belief does not cause that entry, and letting it do so is left to future work. Entry into Mind
Wandering follows the configured dwell and transition process. In the saved runs, distractors
reached the workspace after that entry, so accessed distracting content did not initiate these
lapses. The MA priors, equal to those of MW except for recognition_cue, and the cue’s term in
the monitoring drive are specified rather than learned.
Detection is a discrete event computed in L3, and an explicit experiential report of recognition
is not modeled. Whether detection events correspond to recognition in experience is untested.
This uncertainty also applies to the brief recognitions early in Mind Wandering and to those
during established Mind Wandering that followed monitoring checks. The belief’s target, whether
sustained breath focus is established, is approximated by the Breath Focus regime, and its transi-
tion probabilities by summed dwell means, which are not shown to aggregate the regime process
accurately. The modeled timing relationships among breath access, experienced intention and
the belief that sustained focus is established remain unvalidated against experience. The release
of stabilization during recognition is a modeling assumption that awaits empirical calibration.
Monitoring checks are configured opportunities for monitoring. Their probability is shared
by both phenotypes, calibrated for illustration and not learned with practice. The ten-step
check interval is anchored at one monitor time constant. Recognition during established Mind
21

## Page 22

Wandering is an internal event and is not equivalent to a self-caught report. Recognition begun
during Mind Wandering can last until the configured exit, but the return policy acts only in MA,
so the model does not represent deliberate return from Mind Wandering.
The architecture is motivated by active inference and composed of separate rules for inference,
access, monitoring and control. An active-inference-inspired one-step score affects MA successor
choice and exit odds. Staying is scored by the regime it continues, recognition acts only through
the precision, and the stabilization remains a rule. L2’s network signatures are configured
because, in exploratory fits from a random start, its decoder separated the regimes but did
not identify which was which. Its transition model assumes geometric dwells and omits the
Gamma dwell-time distribution and the descending control. L2 learns a single, state-independent
observation precision. State-dependent precision, epistemic value, long-horizon planning and
deeper hierarchical structure are left to future work. Descending control is limited to stabilization
and the forwarded return policy and exit-odds factor, without a descending prediction of network
activity. L1 is the generative process for L2 and L3 by construction, and the model does not
establish that large-scale network activity is separated from content inference by a Markov
blanket in the brain (Hipólito et al., 2021).
Parameter choices (e.g., dwell distributions), while theoretically motivated, should be cal-
ibrated against empirical measures (e.g., breath-count accuracy, experience sampling) within
neurophenomenological paradigms (Varela et al., 2017; Lutz et al., 2025), as a recent review
of active-inference models of meditation also urges (Tal et al., 2026). The layer separation is
one configured factor of two (L1’s slowest relaxation mode at most 0.5 s, L2 1 s, L3 2 s), modest
beside the roughly order-of-magnitude separation in the illustrative hierarchy of Kiebel et al.
(2008), so the layers overlap in time. The sensitivity of the reported dynamics to this factor
remains untested.
A next phase could extend the model toward fully autonomous, interacting thoughtseeds, each
with its own generative dynamics and precision control. This would enable emergent coordination
via multi-agent interactions and dynamic Markov-blanket detection (Beck and Ramstead, 2025).
A dose–response analysis, varying practice exposure with configured phenotype settings held
fixed, would examine how training duration changes workspace dynamics. A further extension
would let expertise act on the monitor itself while on task, for example through a model in which
checking is selected for its expected information gain and practice changes that selection. Finally,
L2’s transition model could be learned and extended to represent elapsed regime duration and
descending control, with the four-phase organization retained as a structural prior.
5
Conclusions
We have described a three-layer architecture that realizes the lapse-and-recognition dynamics of
the four-phase canonical cycle of focused attention. Mental content, represented by thoughtseeds
(latent causes with configured priors and a learned mapping to network activity), gains functional
access through a capacity-limited workspace in which one content is held at a time. A slower
graded monitor biases access, enters detection, weights the evidence about the attentional state
and, while the lapse is recognized, sets the precision of the return policy in MA. The architecture
draws selected commitments from active inference, global workspace theory, dual-process accounts
of cognition and Buddhist analyses of mind, with explicit interfaces between adjacent layers.
The architecture’s central distinction is between ongoing distraction and its recognition.
Recognition is represented by an indicator in L3, separate from entry into Meta Awareness. In
the simulations, recognition could begin while the same distractor remained in the workspace,
and this overlap was usually brief. With monitoring checks, recognition also began intermittently
during established Mind Wandering, while long stretches of wandering remained unrecognized.
Recognition releases the stabilization that prolongs the current regime and lets the MA return
policy depart from its learned habit, a limited analogy with automatic and deliberate constraints
22

## Page 23

on thought. Retaining the four-regime organization preserves comparability with the level at
which the cycle is reported empirically, and adding the graded monitor and detection preserves a
distinction that the regimes alone would lose.
Throughout, we have separated what was configured, including entry into Mind Wandering,
from what the coupled mechanisms produced (Table 3). Among the outcomes is the expert’s
higher monitoring clarity, which arises through phenotype-dependent inferred activations and
learned access counts, with shared monitor parameters.
The workspace models functional access, leaving phenomenal consciousness outside its scope.
Within that bound, the architecture provides a tractable account of how experienced content,
the detection of distraction and sustained monitoring can play distinct and separable roles
in regulating attention, and makes their relationships explicit for simulation and empirical
comparison. Because access, monitoring, detection and return are shared mechanisms, while the
regimes, contents, transition tables and network attractors are configured, the architecture could
be reconfigured for practices with other objects, including those of other contemplative traditions,
and for lapses of attention in everyday tasks. Such models would bring first-person descriptions
from different practices and tasks into one computational framework, and so contribute to the
study of conscious access and metacognition.
Conflict of Interest Statement
The authors declare that the research was conducted in the absence of any commercial or financial
relationships that could be construed as a potential conflict of interest.
Author Contributions
Conceptualization and methodology: P.C.K.; software: P.C.K., D.A.F.; writing (original draft):
P.C.K.; writing (review and editing): P.C.K., D.A.F., G.P.; supervision: G.P.; funding acquisition:
G.P. All authors have read and agreed to the current version of the manuscript.
Funding
This research was partially funded by grant PID2021-122136OB-C22 from MICIU/AEI/10.13039/
501100011033 and by ERDF “A way of making Europe”, and by the AGAUR research support
grant 2021 SGR 01035 from the Department of Research and Universities of the Generalitat de
Catalunya (G.P.).
Acknowledgments
We thank the organizers and participants of IWAI 2025 (6th International Workshop on Active
Inference), where an earlier stage of this work was presented (Kavi et al., 2026). Their feedback
helped develop it from an initial rules-based approach into the present model, improving both
the conceptual architecture and the mathematical model.
Ethics Statement
This study reports a computational simulation model and did not involve human participants,
human data, or animal subjects. No ethical approval was required.
23

## Page 24

Supplementary Material
The Supplementary Material contains the model specification (Section S1), parameter tables
(Section S2), outcome-measure definitions (Section S3), training diagnostics, practice curves
and five-run summaries (Section S4), and the contemplative foundations of the architecture
(Section S5).
Data Availability Statement
All simulation code, configuration files, and reference parameters used in this study are openly
available at https://github.com/prakash-kavi/thoughtseeds_model.
References
An¯alayo B. Satipat.t.h¯ana meditation: a practice guide. Cambridge, UK: Windhorse Publications; 2018.
An¯alayo B. Dependent arising and interdependence. Mindfulness. 2021;12:1094-1102. doi:10.1007/s12671-
020-01544-x
Baird B, Mrazek MD, Phillips DT, Schooler JW. Domain-specific enhancement of metacognitive ability
following meditation training. J Exp Psychol Gen. 2014;143:1972-1979. doi:10.1037/a0036882
Barrett LF, Simmons WK. Interoceptive predictions in the brain. Nat Rev Neurosci. 2015;16:419-429.
doi:10.1038/nrn3950
Beck J, Ramstead MJD. Dynamic Markov blanket detection for macroscopic physics discovery. arXiv
[Preprint]. 2025. arXiv:2502.21217. doi:10.48550/arXiv.2502.21217
Bengio Y. The consciousness prior. arXiv [Preprint]. 2017. doi:10.48550/arXiv.1709.08568
Block N. On a confusion about a function of consciousness. Behav Brain Sci. 1995;18:227-247.
doi:10.1017/S0140525X00038188
Bodhi B, editor. A Comprehensive Manual of Abhidhamma: The Abhidhammattha Sangaha of ¯Ac¯ariya
Anuruddha. Seattle, WA: BPS Pariyatti Editions; 2000.
Brandmeyer T, Delorme A. Meditation and the wandering mind: a theoretical framework of underlying
neurocognitive mechanisms. Perspect Psychol Sci. 2021;16:39-66. doi:10.1177/1745691620917340
Brefczynski-Lewis JA, Lutz A, Schaefer HS, Levinson DB, Davidson RJ. Neural correlates of attentional
expertise in long-term meditation practitioners. Proc Natl Acad Sci U S A. 2007;104:11483-11488.
doi:10.1073/pnas.0606552104
Brewer JA, Worhunsky PD, Gray JR, Tang Y-Y, Weber J, Kober H. Meditation experience is associated
with differences in default mode network activity and connectivity. Proc Natl Acad Sci U S A.
2011;108:20254-20259. doi:10.1073/pnas.1112029108
Christian I, Agrawal M. A computational model of unintentional mind wandering in focused attention
meditation. Proc Annu Meet Cogn Sci Soc. 2022;44:274-281. escholarship.org/uc/item/7hr0852n
Christoff K, Gordon AM, Smallwood J, Smith R, Schooler JW. Experience sampling during fMRI reveals
default network and executive system contributions to mind wandering. Proc Natl Acad Sci U S A.
2009;106:8719-8724. doi:10.1073/pnas.0900234106
Christoff K, Irving ZC, Fox KCR, Spreng RN, Andrews-Hanna JR. Mind-wandering as spontaneous
thought: a dynamic framework. Nat Rev Neurosci. 2016;17:718-731. doi:10.1038/nrn.2016.113
Dahl CJ, Lutz A, Davidson RJ. Reconstructing and deconstructing the self: cognitive mechanisms in
meditation practice. Trends Cogn Sci. 2015;19:515-523. doi:10.1016/j.tics.2015.07.001
24

## Page 25

Deco G, Vidaurre D, Kringelbach ML. Revisiting the global workspace orchestrating the hierarchical
organization of the human brain. Nat Hum Behav. 2021;5:497-511. doi:10.1038/s41562-020-01003-6
Dehaene S, Changeux J-P. Experimental and theoretical approaches to conscious processing. Neuron.
2011;70:200-227. doi:10.1016/j.neuron.2011.03.018
Dehaene S, Kerszberg M, Changeux J-P. A neuronal model of a global workspace in effortful cognitive
tasks. Proc Natl Acad Sci U S A. 1998;95:14529-14534. doi:10.1073/pnas.95.24.14529
Dehaene S, Lau H, Kouider S. What is consciousness, and could machines have it? Science. 2017;358:486-
492. doi:10.1126/science.aan8871
Desimone R, Duncan J. Neural mechanisms of selective visual attention. Annu Rev Neurosci. 1995;18:193-
222. doi:10.1146/annurev.ne.18.030195.001205
Dunne JD, Thompson E, Schooler J. Mindful meta-awareness: sustained and non-propositional. Curr
Opin Psychol. 2019;28:307-311. doi:10.1016/j.copsyc.2019.07.003
Evans JStBT, Stanovich KE. Dual-process theories of higher cognition: advancing the debate. Perspect
Psychol Sci. 2013;8:223-241. doi:10.1177/1745691612460685
Fleming SM. Awareness as inference in a higher-order state space. Neurosci Conscious. 2020;2020:niz020.
doi:10.1093/nc/niz020
Fox KCR, Zakarauskas P, Dixon M, Ellamil M, Thompson E, Christoff K. Meditation experience predicts
introspective accuracy. PLoS One. 2012;7:e45370. doi:10.1371/journal.pone.0045370
Fox KCR, Spreng RN, Ellamil M, Andrews-Hanna JR, Christoff K. The wandering brain: meta-analysis
of functional neuroimaging studies of mind-wandering and related spontaneous thought processes.
Neuroimage. 2015;111:611-621. doi:10.1016/j.neuroimage.2015.02.039
Fox KCR, Dixon ML, Nijeboer S, Girn M, Floman JL, Lifshitz M, et al. Functional neuroanatomy of
meditation: a review and meta-analysis of 78 functional neuroimaging investigations. Neurosci Biobehav
Rev. 2016;65:208-228. doi:10.1016/j.neubiorev.2016.03.021
Friston K. The free-energy principle: a unified brain theory?
Nat Rev Neurosci. 2010;11:127-138.
doi:10.1038/nrn2787
Friston K, Mattout J, Trujillo-Barreto N, Ashburner J, Penny W. Variational free energy and the Laplace
approximation. NeuroImage. 2007;34:220-234. doi:10.1016/j.neuroimage.2006.08.035
Friston K, Sengupta B, Auletta G. Cognitive dynamics: from attractors to active inference. Proc IEEE.
2014;102:427-445. doi:10.1109/JPROC.2014.2306251
Friston K, FitzGerald T, Rigoli F, Schwartenbeck P, O’Doherty J, Pezzulo G. Active inference and
learning. Neurosci Biobehav Rev. 2016;68:862-879. doi:10.1016/j.neubiorev.2016.06.022
Friston KJ, FitzGerald T, Rigoli F, Schwartenbeck P, Pezzulo G. Active inference: a process theory.
Neural Comput. 2017;29:1-49. doi:10.1162/NECO_a_00912
Friston KJ, Parr T, de Vries B. The graphical brain: belief propagation and active inference. Netw
Neurosci. 2017;1:381-414. doi:10.1162/NETN_a_00018
Ghahramani Z, Hinton GE. Variational learning for switching state-space models. Neural Comput.
2000;12:831-864. doi:10.1162/089976600300015619
Gilson M, Moreno-Bote R, Ponce-Alvarez A, Ritter P, Deco G. Estimation of directed effective connectivity
from fMRI functional connectivity hints at asymmetries of cortical connectome. PLoS Comput Biol.
2016;12:e1004762. doi:10.1371/journal.pcbi.1004762
Groot JM, Boayue NM, Csifcsák G, Boekel W, Huster R, Forstmann BU, Mittner M. Probing the
neural signature of mind wandering with simultaneous fMRI-EEG and pupillometry. NeuroImage.
2021;224:117412. doi:10.1016/j.neuroimage.2020.117412
25

## Page 26

Hart W. The art of living: Vipassana meditation as taught by S. N. Goenka. Igatpuri, India: Vipassana
Research Institute; 1988.
Hasenkamp W, Wilson-Mendenhall CD, Duncan E, Barsalou LW. Mind wandering and attention during
focused meditation: a fine-grained temporal analysis of fluctuating cognitive states. Neuroimage.
2012;59:750-760. doi:10.1016/j.neuroimage.2011.07.008
Hesp C, Smith R, Parr T, Allen M, Friston KJ, Ramstead MJD. Deeply felt affect: the emergence of
valence in deep active inference. Neural Comput. 2021;33:398-446. doi:10.1162/neco_a_01341
Hipólito I, Ramstead MJD, Convertino L, Bhat A, Friston K, Parr T. Markov blankets in the brain.
Neurosci Biobehav Rev. 2021;125:88-97. doi:10.1016/j.neubiorev.2021.02.003
Hohwy
J.
The
Predictive
Mind.
Oxford,
UK:
Oxford
University
Press;
2013.
doi:10.1093/acprof:oso/9780199682737.001.0001
Idei H, Suzuki K, Yamashita Y. Awareness of being: a computational neurophenomenological model of
mindfulness, mind-wandering, and meta-attentional control. Neurosci Conscious. 2026;2026:niag046.
doi:10.1093/nc/niag046
Kahneman D. Thinking, Fast and Slow. New York, NY: Farrar, Straus and Giroux; 2011.
Kavi PC, Zamora-López G, Friedman DA. From neuronal packets to thoughtseeds: a hierarchical
model of embodied cognition in the global workspace. arXiv [Preprint]. 2024. arXiv:2408.15982.
doi:10.48550/arXiv.2408.15982
Kavi PC, Zamora-López G, Friedman DA, Patow G. Thoughtseeds: a hierarchical and agentic framework
for investigating thought dynamics in meditative states. Entropy. 2025;27:459. doi:10.3390/e27050459
Kavi PC, Friedman DA, Patow G. Dynamic attentional agents in focused attention meditation: hierarchical
computational modeling of expert-novice differences. In: Active Inference: 6th International Workshop,
IWAI 2025, Montreal, QC, Canada, October 15–17, 2025, Revised Selected Papers. Communications in
Computer and Information Science, vol. 2857. Cham: Springer Nature; 2026. p. 182. doi:10.1007/978-3-
032-16955-6_11
Kiebel SJ, Daunizeau J, Friston KJ. A hierarchy of time-scales and the brain. PLoS Comput Biol.
2008;4:e1000209. doi:10.1371/journal.pcbi.1000209
Kirchhoff M, Parr T, Palacios E, Friston K, Kiverstein J. The Markov blankets of life: autonomy, active
inference and the free energy principle. J R Soc Interface. 2018;15:20170792. doi:10.1098/rsif.2017.0792
Kucyi A, Esterman M, Riley CS, Valera EM. Spontaneous default network activity reflects behav-
ioral variability independent of mind-wandering. Proc Natl Acad Sci U S A. 2016;113:13899-13904.
doi:10.1073/pnas.1611743113
Laukkonen RE, Slagter HA. From many to (n)one: meditation and the plasticity of the predictive mind.
Neurosci Biobehav Rev. 2021;128:199-217. doi:10.1016/j.neubiorev.2021.06.021
Levinson DB, Smallwood J, Davidson RJ. The persistence of thought:
evidence for a role of
working memory in the maintenance of task-unrelated thinking. Psychol Sci. 2012;23:375-380.
doi:10.1177/0956797611431465
Levinson DB, Stoll EL, Kindy SD, Merry HL, Davidson RJ. A mind you can count on:
val-
idating breath counting as a behavioral measure of mindfulness. Front Psychol. 2014;5:1202.
doi:10.3389/fpsyg.2014.01202
Lutz A, Slagter HA, Dunne JD, Davidson RJ. Attention regulation and monitoring in meditation. Trends
Cogn Sci. 2008;12:163-169. doi:10.1016/j.tics.2008.01.005
Lutz A, Jha AP, Dunne JD, Saron CD. Investigating the phenomenological matrix of mindfulness-related
practices from a neurocognitive perspective. Am Psychol. 2015;70:632-658. doi:10.1037/a0039585
26

## Page 27

Lutz A, Mattout J, Pagnoni G. The epistemic and pragmatic value of non-action: a predictive coding
perspective on meditation. Curr Opin Psychol. 2019;28:166-171. doi:10.1016/j.copsyc.2018.12.019
Lutz A, Abdoun O, Dor-Ziderman Y, Trautwein FM, Berkovich-Ohana A. An overview of neurophe-
nomenological approaches to meditation and their relevance to clinical research. Biol Psychiatry Cogn
Neurosci Neuroimaging. 2025;10:411-424. doi:10.1016/j.bpsc.2024.11.008
MacLean KA, Ferrer E, Aichele SR, Bridwell DA, Zanesco AP, Jacobs TL, et al. Intensive meditation
training improves perceptual discrimination and sustained attention. Psychol Sci. 2010;21:829-839.
doi:10.1177/0956797610371339
Mashour GA, Roelfsema PR, Changeux J-P, Dehaene S. Conscious processing and the global neuronal
workspace hypothesis. Neuron. 2020;105:776-798. doi:10.1016/j.neuron.2020.01.026
Miller GA. The magical number seven, plus or minus two: some limits on our capacity for processing
information. Psychol Rev. 1956;63:81-97. doi:10.1037/h0043158
Moye AJ, van Vugt MK. A computational model of focused attention meditation and its transfer to a sus-
tained attention task. IEEE Trans Affect Comput. 2021;12:329-339. doi:10.1109/TAFFC.2019.2908172
Oyama H, Matsumoto T, Tani J. Modeling autonomous shifts between focus state and mind-wandering
using a predictive-coding-inspired variational recurrent neural network. Front Comput Neurosci.
2025;19:1578135. doi:10.3389/fncom.2025.1578135
Parr T, Pezzulo G, Friston KJ. Active Inference: The Free Energy Principle in Mind, Brain, and Behavior.
Cambridge, MA: MIT Press; 2022. doi:10.7551/mitpress/12441.001.0001
Parr T, Holmes E, Friston KJ, Pezzulo G. Cognitive effort and active inference. Neuropsychologia.
2023;184:108562. doi:10.1016/j.neuropsychologia.2023.108562
Ramstead MJD, Kirchhoff MD, Friston KJ. A tale of two densities: active inference is enactive inference.
Adapt Behav. 2020;28:225-239. doi:10.1177/1059712319862774
Ramstead MJD, Hesp C, Tschantz A, Smith R, Constant A, Friston KJ. Neural and pheno-
typic representation under the free-energy principle. Neurosci Biobehav Rev. 2021;120:109-122.
doi:10.1016/j.neubiorev.2020.11.024
Ramstead MJD, Seth AK, Hesp C, Sandved-Smith L, Mago J, Lifshitz M, et al. From generative models
to generative passages: a computational approach to (neuro)phenomenology. Rev Philos Psychol.
2022;13:829-857. doi:10.1007/s13164-021-00604-y
Safron A. An integrated world modeling theory (IWMT) of consciousness: combining integrated infor-
mation and global neuronal workspace theories with the free energy principle and active inference
framework; toward solving the hard problem and characterizing agentic causation. Front Artif Intell.
2020;3:30. doi:10.3389/frai.2020.00030
Sandved-Smith L, Hesp C, Mattout J, Friston K, Lutz A, Ramstead MJD. Towards a computational phe-
nomenology of mental action: modelling meta-awareness and attentional control with deep parametric
active inference. Neurosci Conscious. 2021;2021:niab018. doi:10.1093/nc/niab018
Sandved-Smith L, Bogotá JD, Hohwy J, Kiverstein J, Lutz A. Deep computational neurophenomenology: a
methodological framework for investigating the how of experience. Neurosci Conscious. 2025;2025:niaf016.
doi:10.1093/nc/niaf016
Schooler JW. Re-representing consciousness: dissociations between experience and meta-consciousness.
Trends Cogn Sci. 2002;6:339-344. doi:10.1016/S1364-6613(02)01949-6
Schooler JW, Smallwood J, Christoff K, Handy TC, Reichle ED, Sayette MA. Meta-awareness, perceptual
decoupling and the wandering mind. Trends Cogn Sci. 2011;15:319-326. doi:10.1016/j.tics.2011.05.006
Seeley WW, Menon V, Schatzberg AF, Keller J, Glover GH, Kenna H, et al. Dissociable intrinsic
connectivity networks for salience processing and executive control. J Neurosci. 2007;27:2349-2356.
doi:10.1523/JNEUROSCI.5587-06.2007
27

## Page 28

Shpiro A, Moreno-Bote R, Rubin N, Rinzel J. Balance between noise and adaptation in competition
models of perceptual bistability. J Comput Neurosci. 2009;27:37-54. doi:10.1007/s10827-008-0125-3
Smith R, Friston KJ, Whyte CJ. A step-by-step tutorial on active inference and its application to empirical
data. J Math Psychol. 2022;107:102632. doi:10.1016/j.jmp.2021.102632
Tal H, Wright M, Prest S, Sandved-Smith L, Sacchet MD. Active inference, computational phenomenology,
and advanced meditation: toward the formalization of the experience of meditation. Neurosci Biobehav
Rev. 2026;182:106539. doi:10.1016/j.neubiorev.2025.106539
Tang YY, Hölzel BK, Posner MI. The neuroscience of mindfulness meditation. Nat Rev Neurosci.
2015;16:213-225. doi:10.1038/nrn3916
Varela FJ, Thompson E, Rosch E. The Embodied Mind: Cognitive Science and Human Experience.
Cambridge, MA: MIT Press; 2017. doi:10.7551/mitpress/9780262529365.001.0001
Vidaurre D, Masaracchia L, Larsen NY, Ruijters LRPT, Alonso S, Ahrends C, Woolrich MW. The
Gaussian-linear hidden Markov model: a Python package. Imaging Neurosci. 2025;3:imag_a_00460.
doi:10.1162/imag_a_00460
Waldron WS. The Buddhist Unconscious: The ¯Alaya-vijñ¯ana in the Context of Indian Buddhist Thought.
London, UK: RoutledgeCurzon; 2003.
Whyte CJ, Smith R. The predictive global neuronal workspace: a formal active inference model of visual
consciousness. Prog Neurobiol. 2021;199:101918. doi:10.1016/j.pneurobio.2020.101918
Wood W, Rünger D. Psychology of habit. Annu Rev Psychol. 2016;67:289-314. doi:10.1146/annurev-
psych-122414-033417
Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, et al. The organization of
the human cerebral cortex estimated by intrinsic functional connectivity. J Neurophysiol. 2011;106:1125-
1165. doi:10.1152/jn.00338.2011
Yu S-Z. Hidden semi-Markov models. Artif Intell. 2010;174:215-243. doi:10.1016/j.artint.2009.11.011
Yufik YM. The understanding capacity and information dynamics in the human brain. Entropy. 2019;21:308.
doi:10.3390/e21030308
Yufik Y, Kozma R, Kroger J. Editorial: Neurobiological foundations of cognition and progress toward
artificial general intelligence. Front Syst Neurosci. 2026;20:1967487. doi:10.3389/fnsys.2026.1967487
Zukosky M, Wang RF. Spontaneous state alternations in the time course of mind wandering. Cognition.
2021;212:104689. doi:10.1016/j.cognition.2021.104689
28

## Page 29

Supplementary Material
Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation
This supplement provides the model specification, parameter tables, outcome-measure definitions,
supplementary results and the contemplative foundations of the architecture.
S1
Model Specification
S1.1
Initialization and Numerical Conventions
Symbols follow Table 1 of the main text, and main-text equations are cited by their numbers.
The frozen rollout keeps the five learned quantities and resets to BF with zero dwell age, network
activations at 0.5, latent activations at the clipped BF prior, an empty workspace, resting
monitoring clarity, and cleared adaptation, detection, departure evidence and pending credit.
The belief qt starts at its no-evidence stationary value εon/(εon + εoff) (Eq. (S1.4.2)), and L2’s
regime belief ρt starts in BF. xt ∈R7 and zt ∈R5 are clipped element-wise to [0.05, 0.9] (xt after
each Euler substep), and mt, rt ∈[0, 1].
S1.2
Step 1, Network Dynamics and Regime (L1)
Switching multivariate OU.
L1 is the switching multivariate OU process of Eq. 1 in the main
text, with Wt a 7D Wiener process and diffusion covariance σ2
xI, integrated by Euler–Maruyama
with two substeps per step. The attractor µx(s) is the configured network profile of regime s
(NETWORK_PROFILES in config/profiles.py).
Baseline duration model (L1).
The baseline duration model uses the elapsed dwell time at
and a discrete Gamma dwell-time distribution (Yu, 2010) with phenotype- and regime-specific
mean Ts and shared coefficient of variation cv = 0.6 (Table S2). Unlike the geometric dwells
of a time-homogeneous hidden Markov model (Bastian and Sackur, 2013), the baseline exit
probability depends on elapsed dwell time. In steps, shape is k = c−2
v
and scale is (Ts/dt)/k.
Integer-age masses fs(a) are proportional to the Gamma density and normalized over a finite tail.
The baseline exit probability at dwell age a is hs(a) = fs(a)/ P
j≥a fs(j), the probability that
the regime ends at its a-th step given that it has lasted a −1 steps. L1 evaluates it at a = at + 1
on the update after step t.
Drift/coupling matrix.
Θ(s) has a shared regime-specific off-diagonal template, with
34 nonzero entries given in THETA_BASE in config/defaults.py.
Each diagonal en-
try is the sum of the absolute off-diagonal entries in its row plus the settling margin
θset = max[3/ min Ts, ksep/τdyn], with the minimum over BF, MW and MA in both phenotypes
(Table S1). By the Gershgorin circle theorem (Horn and Johnson, 2012), every eigenvalue then
has real part at least θset, so the process is mean-reverting even for asymmetric coupling (Gilson
et al., 2016).
Timescale ordering.
Across all three layers, one-step workspace selection is fastest. The
relaxation of L1, L2 and L3 follows, with L1’s slowest mode at most 0.5 s, τdyn = 1 s and τm = 2 s,
then content adaptation and the baseline regime dwells, in no fixed order between them, and
learning of the access prior is slowest. The settling margin above enforces the separation of layer
relaxation by the configured factor ksep.
1

## Page 30

S1.3
Step 2, Content Inference (L2)
Decoder start.
The decoder Wz + b starts from configured network signatures, the minimum-
norm affine map (W0, b0) with W0µz(s) + b0 = µx(s) for every regime, obtained with the
pseudoinverse of the mean-centred regime priors (Table S3) and network attractors of the
phenotype. This start supplies the regime labels, and the decoder is then learned (§S1.6). With
this initialization, L2’s most probable regime matched the regime generated by L1 on nearly
every step of the evaluation window (Section 3.1 of the main text). This demonstrates regime
recovery under configured network signatures. It does not establish that the intended regime
labels can be learned without that initialization.
Prediction and correction.
For each regime s, L2 predicts the five thoughtseed activations
by one Euler step of an OU process toward µz(s) with time constant τdyn and the L1 diffusion
variance rate σ2
x,
z−
t,s = z∗
t−1 + dt
τdyn
 µz(s) −z∗
t−1

,
P −
t = ϕ2Pt−1 + Q I,
ϕ = 1 −dt/τdyn,
Q = σ2
x dt,
ρ−
t (s) = P
s′ B(s | s′) ρt−1(s′).
(S1.3.1)
The transition model has B(s′ | s′) = 1 −dt/Ts′, with Ts′ the configured dwell mean (Table S2),
and splits the exit probability dt/Ts′ over successors by the transition table (Table S2). This
geometric-dwell approximation omits L1’s Gamma dwell-time distribution and descending control.
The belief is updated by how well each regime’s prediction explains the network activity,
ρt(s) ∝ρ−
t (s) N
 xt; Wz−
t,s + b, WP −
t W ⊤+ Π−1
x I

.
(S1.3.2)
The negative log of its normalizer is L2’s surprisal, shown in Supplementary Fig. S1. Each
regime’s prediction is then corrected by minimizing over the activations z the objective
Ft,s(z) = Πx∥xt −(Wz + b)∥2
|
{z
}
reconstruction error
+ (z −z−
t,s)⊤Πz,t(z −z−
t,s)
|
{z
}
prior deviation
,
(S1.3.3)
where Πz,t = (P −
t )−1 is the prior precision. Each unconstrained minimizer is a Kalman measure-
ment update, with posterior covariance Pt = (ΠxW ⊤W + Πz,t)−1. L2 combines the corrected
estimates by a first-order generalized pseudo-Bayesian (GPB1) collapse (Bar-Shalom et al.,
2001). The implemented estimate z∗
t is the belief-weighted mean of the corrected estimates,
clipped componentwise to [0.05, 0.9]. By moment matching, the carried covariance combines the
within-regime covariance with the between-regime spread around the unclipped mean. Clipping
changes the mean without adjusting that covariance. The carried covariance starts, and restarts
in the frozen rollout, at the no-evidence fixed point Q/(1 −ϕ2) I. Neither L2 precision has
monitoring clarity as a direct input.
S1.4
Steps 3 to 5, Access, Monitoring, Detection and Descending Control
Content quantities.
The quantities below are computed from the configured thoughtseed
priors µz,i(s), and their values are in the lower block of Table S3. The diagnosticity of thoughtseed
i for regime s is its prior normalized across regimes, di(s) = µz,i(s)/ P
s′ µz,i(s′). The on-task
contrast c(i) compares a content’s prior in MW, treated as off-task for this contrast, with its
mean over the other three regimes, and the lapse evidence λ(o) of a first-order content compares
2

## Page 31

its mean prior over MW, MA and RA with its prior in BF,
c(i) = ln
1
3
P
s̸=MW µz,i(s)
µz,i(MW)
,
λ(o) = ln
1
3[µz,o(MW) + µz,o(MA) + µz,o(RA)]
µz,o(BF)
.
The on-task weight wi = tanh[c(i)/2] ∈[−1, 1] grades the access bias. An empty slot has
λ(∅) = 0, and recognition_cue supplies no lapse evidence.
Step 3, access history (L3).
The access-history term of Eq. 2 of the main text is ξi,t =
κ δi,ot−1 −wa ri,t−1, the reverberation bonus of the incumbent ot−1, with δ the Kronecker delta,
minus the adaptation of content i. Adaptation follows occupancy, ri,t = ri,t−1 + (dt/τa)(δi,ot −
ri,t−1). With wa = zmax + κ, where zmax is the upper activation bound, saturated adaptation
cancels the largest activation and the reverberation bonus.
Step 4, monitoring contrast (L3).
The contrast in Eq. 3 of the main text is
¯ct =
P
i∈A z∗
i,t c(i)
P
i∈A z∗
i,t
+ c(rc)
 z∗
rc,t −µz,rc(MW)

,
(S1.4.1)
where A is the set of the four first-order thoughtseeds and rc denotes recognition_cue. The
first term is the activation-weighted mean on-task contrast, and the second is the cue’s activation
above its MW prior, weighted by its own on-task contrast c(rc).
Step 4, monitoring checks (L3).
After access, a monitoring check occurs with probability
pk ⊮[λ(ot) > 0], drawn from a random-number stream of its own, seeded with the run. The
check-interval indicator of Eq. 3 of the main text is et = ⊮[t −tk < τm/dt], where tk is the most
recent check step, with et = 0 before the first check. Each interval therefore covers ten steps
including the check step, and a new check restarts it. A check reaches access only from the next
step, through mt. The check contrast is the second term of Eq. (S1.4.1) at the cue’s MA prior,
ck = c(rc)
 µz,rc(MA) −µz,rc(MW)

≈0.715. The interval length of one monitor time constant is
a design anchor, not a derivation. With dt/τm = 0.1, ten steps close about two thirds of the gap
between mt and a fixed target. The probability pk is configured. It was calibrated to the check
count of an alternative illustrative mechanism, in which checks followed distractor offsets, and
it is not fitted to data. While a distractor remains accessed, it gives on average one check per
about 19 s of accumulated distractor access. This is not the mean time between checks across a
run, which also depends on how often distractors hold the workspace.
Step 4, lapse belief and detection (L3).
The predicted belief of Eq. 4 of the main text is
q−
t = (1−εoff) qt−1 +εon(1−qt−1),
εon = dt/TBF,
εoff = dt/(TMW +TMA +TRA), (S1.4.2)
where εon and εoff are dwell-based approximations of the per-step probabilities that sustained
breath focus ends and that it is re-established. Grouping RA with MW and MA is an operational
approximation, since breath focus can begin during RA and distractors can hold the workspace
during BF. The dwell-based εoff assumes one passage through MW, MA and RA, and λ(o)
weights the three regimes equally, so both are approximations. For two states, Eq. 4 of the main
text is the attentional-state update of Sandved-Smith et al. (2021, Eq. 1) without its ascending
term, written in log-odds, with mt−1 dt/τdyn in the role of the likelihood precision, which a
discrete higher-level state sets in that model.
The departure-evidence flag of Eq. 5 of the main text is updated as Rt = max
 ⊮[λ(ot) >
0], Rt−1 ⊮[qt ≥1
2]

, with D0 = R0 = 0 after reset. Content accessed at step t can support an
event at step t.
3

## Page 32

Step 4, return-policy score (L3).
The score G(π) of Eq. 6 of the main text, for the regime
sπ entered by π, is the outcome-risk-plus-ambiguity form of expected free energy (Da Costa
et al., 2020),
G(π) = DKL
 bP(· | sπ) ∥C

+ H
 bP(· | sπ)

= −P
o bP(o | sπ) ln C(o),
(S1.4.3)
which reduces to cross-entropy under the one-step approximation that each candidate selects a
definite successor regime with a fixed content forecast, so that ambiguity equals forecast entropy.
The forecast bP(o | sπ) = µz,o(sπ)/ P
o′ µz,o′(sπ) and the preference C(o) = do(BF)/ P
i di(BF)
are normalized over the four first-order contents, the outcomes that can hold the workspace. Here
γt is computed rather than inferred. The one-step policy provides no policy-specific observation
before the exit choice, so there is no evidence that would update it.
Exit timing in MA.
P(π) is the conditional, given an exit, of one distribution over staying
in MA and the two exits. With the stabilized exit probability ˜ht of Eq. 7 of the main text at
st = MA, its prior is p0(stay) = 1 −˜ht and p0(π) = ˜ht E(π), and
P(a) ∝p0(a) e−γtG(a),
Pr(st+1̸ = MA | st = MA, at, St, γt) = 1 −P(stay) =
˜htΛt
1 + ˜ht(Λt −1)
,
Λt =
X
π
E(π) e−γt[G(π)−G(MA)],
(S1.4.4)
where staying is scored for one step by G(MA), which equals G(MW) because MA and MW
have the same priors for the first-order contents. Given an exit, the successor probabilities are
P(π) of Eq. 6 of the main text, and at γt = 0, Λt = 1 and the exit probability is ˜ht. With the
configured scores and habits, higher precision increases the MA exit probability at fixed dwell
age and stabilization when 0 < ˜ht < 1, and the endpoints remain zero and one. Return effort
(Section 2.3 of the main text) is the divergence of the successor policy P(π) from the habit E, so
it excludes the change in exit timing.
S1.5
Adjacent-Layer Interfaces
Adjacent layers exchange only the signals below, an implementation motivated by Markov-blanket
formulations (Kirchhoff et al., 2018; Ramstead et al., 2021). In this interface interpretation,
ascending signals play the role of sensory states and descending signals that of active states. L1
sends xt to L2, and L2 sends z∗
t to L3. L3 returns ot, Dt, P(π) and Λt, which L2 forwards to L1
in the same step as descending control, for use at L1’s next update. L2’s regime belief ρt stays
internal to L2, and qt, Rt and the detection event stay internal to L3.
S1.6
Learning
Learning follows inference and control during training, subject to the update conditions below
(Algorithm 1 of the main text). All five learned quantities are frozen in the rollout. Learning
rates and the initial concentration α0 are in Table S1.
Learned decoder.
With z∗
t held fixed, the decoder (W, b) takes one stochastic gradient descent
(SGD) step, with the gradient norm clipped, on the reconstruction error Lt = ∥xt −(Wz∗
t + b)∥2.
The loss is not weighted by Πx.
4

## Page 33

Learned observation precision.
In the same step, the observation variance v = Π−1
x
moves
toward the squared error per network expected under the Gaussian posterior,
v ←v + η

Lt + tr(WPtW ⊤)

/Dx −v

,
(S1.6.1)
with learning rate η, Dx = 7 networks, Lt evaluated at z∗
t , and Pt the collapsed posterior
covariance, which includes the spread of the regime-specific estimates. When clipping leaves
the mean unchanged, the fixed point minimizes over Πx the posterior expectation of Πx∥xt −
(Wz + b)∥2 −Dx ln Πx, the precision update of variational Laplace (Friston et al., 2007). When
clipping changes the mean, the update approximates the posterior expected reconstruction error.
Eq. (S1.3.3) omits −Dx ln Πx because it does not affect inference over z. The variance starts at
the mean squared prediction error of the first step.
Learned access prior.
L3 keeps Dirichlet counts αacc over the four first-order thoughtseeds,
initialized uniformly to α0, with β = αacc/1⊤αacc ∈[0, 1]4. Only the count of breath_sensation
is updated. It gains max(0, mt0 −mrest) when breath_sensation enters the workspace at step
t0 (ot0 = breath_sensation̸ = ot0−1) and then holds it without interruption for τdyn/dt steps.
Clarity mt0 and the resting clarity mrest (Eq. (S1.6.2)) are both taken at the re-entry step t0,
and the credit is added once the hold is complete.
Learned access counts and tonic contrast.
L3 keeps access counts αton over the four first-
order thoughtseeds, also initialized uniformly to α0. At each training step the count of the content
holding the workspace increases by one, and an empty slot adds none. With pi = αton
i
/ P
j αton
j
,
the tonic contrast applies the transform that gives c(i) from 1 −di(MW) to the count-weighted
mean of 1 −di(MW),
g = ln
π
1 −π −ln 3,
π =
X
i
pi

1 −di(MW)

.
(S1.6.2)
Since bm is the value of g for uniform counts (Table S1), mrest = 1
2 before training, and the
learned counts set where the monitor rests. Both phenotypes use the same rule, initial counts and
training exposure, so differences in β and g arise through their trajectories under the configured
dynamics.
Learned return habit.
L3 keeps habit counts αhab over the two MA successors, returning
(RA) and not returning (MW), with E = αhab/1⊤αhab. The prior counts are the phenotype’s
MA transition row times α0 (Table S1). At each training step with a detection event (∆t = 1), the
return act P(π) of that step is added to αhab, one count per detection event, as in active-inference
habit learning from the policies an agent forms (Friston et al., 2016). Because the configured
scores favor RA, these updates raise the habit’s probability of returning.
S2
Parameters
Numerical settings are configured, derived or learned within the simulation, and none is fitted to
empirical data.
5

## Page 34

Table S1: Shared settings and learned values. Learned values are from the illustrative
run (training seed 103) after training and are frozen during the rollout. Configured settings are
modeling choices, and derived ones are computed from other settings or tables. Times are in
seconds unless given in steps.
Parameter
Value
Kind
Simulation and timescales
Time step dt
0.2
Configured
Training phase
12,000 steps per
phenotype
Configured
Frozen rollout
4,000 steps, evaluation
window the final 2,000
Configured
Layer timescale separation ksep
2.0
Configured, sets the L1
settling-margin bound
ksep/τdyn and τm = ksepτdyn
L2 time constant τdyn
1.0
Configured
Monitoring-clarity time constant
τm
2.0
Derived, ksepτdyn
L1 and L2
Diffusion variance rate σ2
x
0.002
Configured
Dwell coefficient of variation cv
0.6
Configured
Learning rate η, decoder and
observation precision
0.01
Configured
Observation precision Πx
1984 (expert), 2045
(novice)
Learned (Eq. (S1.6.1))
L3 access and monitoring
Access threshold
0.5
Configured, low enough that
distracting content can stay in
the workspace while the lapse
is recognized
Access reverberation κ
0.25
Configured
Access adaptation weight wa
1.15
Derived, zmax + κ
Access adaptation time constant τa
5.0
Configured
Initial concentration α0
20
Configured, for the access prior,
the access counts and the habit
Access-credit hold
5 steps (1 s)
Derived, τdyn/dt
Breath access prior βb
0.53 (expert), 0.49
(novice)
Learned (§S1.6)
Monitor bias bm
+0.04
Derived, g for uniform access
counts
Recognition-cue monitor term
gain c(rc) = 1.02, centre
µz,rc(MW) = 0.15
Derived from Table S3
Monitoring-check probability pk
0.0106 per distractor
step
Configured, calibrated for
illustration (§S1.4)
Check interval
10 steps (2 s)
Derived, τm/dt
Check contrast ck
0.715
Derived,
c(rc)[µz,rc(MA) −µz,rc(MW)]
Resting clarity mrest = σ(g −bm)
0.57 (expert), 0.49
(novice)
From learned counts
(Eq. (S1.6.2))
Return policy
Scores G(RA), G(MA), G(MW)
1.20, 2.32, 2.32
Derived (Eqs. (S1.4.3)
and (S1.4.4))
Habit E(RA)
0.975 (expert), 0.838
(novice), from 0.95 and
0.70
Learned (§S1.6), prior counts
the MA row of Table S2 times
α0
6

## Page 35

Table S2: Configured dwell means and transition probabilities by phenotype, with
realized mean dwells. The configured mean Ts and the shared coefficient of variation cv = 0.6
define each regime’s baseline dwell-time distribution. The realized column is the mean over
fully observed episodes in the evaluation window of the illustrative run, and Table S4 gives
paired expert-minus-novice dwell differences across five runs. Realized durations also depend on
broadcast stabilization and, in MA, on the return policy, so Ts is not an expected realized mean.
The successor columns give the configured P(s′ | s), with self-transitions omitted (–). Outside
MA, L1 draws successors from these rows. The MA row initializes the learned habit E (§S1.6),
and MA’s successors are drawn from the return policy P(π), which favors returning more than
E when γt > 0 (Eq. (S1.4.3)).
Mean dwell (s)
Successor s′
Phenotype
Regime s
Ts
Realized
BF
MW
MA
RA
Expert
BF
20.0
24.0
–
0.60
0.20
0.20
Expert
MW
14.0
16.0
0.05
–
0.80
0.15
Expert
MA
4.5
3.5
0.00
0.05
–
0.95
Expert
RA
3.0
5.0
0.70
0.10
0.20
–
Novice
BF
14.0
17.7
–
0.80
0.10
0.10
Novice
MW
20.0
18.4
0.10
–
0.75
0.15
Novice
MA
7.5
5.2
0.00
0.30
–
0.70
Novice
RA
5.0
6.0
0.60
0.25
0.15
–
Table S3: Thoughtseed prior means µz(s), also the L2 attractors. Configured and shared
by both phenotypes. The lower block gives the content quantities computed from these entries
(§S1.4), rounded to two decimals. The preference C is normalized over the four first-order
contents, and dashes mark quantities not used for recognition_cue, a monitoring thoughtseed,
which does not hold the workspace. MA has the MW priors for the four first-order thoughtseeds
and a higher recognition_cue prior.
Regime
breath_
sensation
pain_
discomfort
pending_
tasks
recognition_
cue
intention_to_
return
Breath Focus (BF)
0.85
0.20
0.05
0.15
0.45
Mind Wandering (MW)
0.15
0.65
0.60
0.15
0.10
Meta Awareness (MA)
0.15
0.65
0.60
0.85
0.10
Redirect Attention (RA)
0.70
0.15
0.15
0.25
0.85
Computed from the priors above (§S1.4)
Diagnosticity di(BF)
0.46
0.12
0.04
0.11
0.30
Diagnosticity di(MW)
0.08
0.39
0.43
0.11
0.07
Diagnosticity di(MA)
0.08
0.39
0.43
0.61
0.07
On-task contrast c(i)
+1.33
−0.67
−0.81
+1.02
+1.54
On-task weight wi
+0.58
−0.32
−0.38
–
+0.65
Lapse evidence λ(i)
−0.94
+0.88
+2.20
–
−0.25
Preference C(i)
0.50
0.13
0.04
–
0.33
7

## Page 36

S3
Outcome Measures
Unless stated otherwise, summaries use the evaluation window of the main text, the final 2,000
frozen-rollout steps. A regime run, a workspace-content run or a recognition interval is left-cut if
it began before the window and open if it is still running at the final step. Durations are numbers
of steps times dt. Detection events, the recognition interval, its overlap with the same distractor,
breath re-entry into the workspace and the regime return from MA to RA are measured separately
and need not coincide.
Regime and access measures.
• Regime dwell. Means over episodes that are neither left-cut nor open.
• Transitions. Exits within the window to each destination, divided by the source regime’s
exit count in the window, with self-transitions excluded.
• Workspace access. Entries of a content into the slot within the window, so a left-cut run
is not an entry. Mean breath-access run length averages the portions of breath-access runs
observed within the window, including left-cut and open runs, unlike regime dwell.
• Occupancy and monitoring. Breath-access percentage is the percentage of window
steps with breath_sensation in the slot. Distractor access during MW is the fraction of
MW steps occupied by either distractor. Mean BF monitoring averages mt over BF steps.
• Return effort. Defined in Section 2.3 of the main text and averaged over MA exits within
the window, left-cut MA episodes included. Training-block values use the habit that formed
each applied policy, replayed from the saved detection events.
Recognition measures.
The recognition-anchored measures follow each detection event in
the evaluation window, in any regime, to the recording end. Each event has one of four outcomes,
the breath already in the workspace at the event, breath re-entry before or at recognition offset,
recognition ending first, or the recognition interval remaining open at the window end without
breath re-entry. All four enter the denominator of the breath re-entry proportion, and only
the second enters its numerator and the recognition-to-breath latency. Recognition ends at the
first step at which ψ(mt, qt) fails, and the ending is attributed to the belief (qt < 1
2), to clarity
(mt ≤mrest), or to both when both hold at that step. Completed same-distractor overlaps are
included even when the recognition interval is still open at the window end, and overlaps still
open at the window end are excluded from duration summaries. Table 2 of the main text gives
medians and ranges of per-run summaries, Table S5 pools event counts over the five runs, and
Table S4 gives paired expert-minus-novice differences.
The proportion of distraction time with recognition counts steps rather than events. It is the
share of window steps with a distractor in the workspace at which Dt = 1, over all regimes and
within Mind Wandering and Meta Awareness, and it is unavailable without such steps.
Recognition-to-RA latency uses MA episodes that begin in the window and contain a detection
event (Section 2.3 of the main text). Detections outside MA do not enter it, and an MA episode
entered with the lapse already recognized contains no event unless recognition ends and a new
event occurs. Only observed direct exits to RA are timed, from the episode’s first event.
Recognition during established Mind Wandering counts detection events in MW at least 3 s
after MW entry, with the entry taken from the full recording. Its rate divides their number by
the time in established MW within the window. Episode measures use MW episodes that begin
and end within the window and last longer than 3 s. An episode counts as without a recognition
onset after 3 s when no detection event occurs after that point, so recognition carried across it
without a new event does not count as an onset. Its longest stretch without recognition is the
longest run of steps with Dt = 0 over the whole episode. Five-run values are pooled over the
windows.
8

## Page 37

S4
Supplementary Results
Supplementary Fig. S1 gives training and rollout diagnostics, Tables S4 and S5 outcomes across
the five runs, and Supplementary Fig. S2 practice-related changes over training. The illustrative
Figs. 4–6 of the main text use training seed 103, chosen by inspection of the five runs as the one
whose plot window shows the lapse, recognition and return sequence of both phenotypes most
clearly. It is an illustration, not a representative run, and its differences need not follow every
median direction. The five-run summaries describe stochastic variability, not hypothesis tests or
population-level effect sizes.
Table S4: Five-run qualitative robustness check. Paired expert-minus-novice differences over
the final 2,000 steps, given as the median (minimum–maximum) across training seeds 100–104.
Positive dwell differences indicate longer expert mean dwell durations. Direction counts runs
whose difference has the same sign as the median. When the median is zero, it counts zero
differences. The latency and overlap rows compare within-run medians over each run’s eligible
events, with eligibility as in Table 2 of the main text and §S3.
Measure
Paired difference
Direction
Access, monitoring and regime dynamics
Breath Focus dwell (s)
+6.3 (−0.1–+8.5)
4/5
Mind Wandering dwell (s)
−10.2 (−14.4–−2.4)
5/5
RA→BF transition
−0.089 (−0.214–+0.400)
4/5
MW→MA transition
+0.000 (−0.167–+0.286)
3/5
Breath access run (s)
+1.65 (+0.27–+1.83)
5/5
Mean mt over the window
+0.139 (+0.103–+0.179)
5/5
Mean mt in Breath Focus
+0.076 (+0.055–+0.093)
5/5
Recognition and return
Recognition-to-RA latency, within-run median (s)
−2.30 (−3.60–−0.60)
5/5
Return effort at MA exit (nats)
−0.015 (−0.016–−0.014)
5/5
Onsets with breath re-entry
+0.06 (−0.11–+0.28)
4/5
Recognition-to-breath latency, within-run median (s)
−0.9 (−1.5–+0.5)
3/5
Same-distractor overlap, within-run median (s)
−0.1 (−0.2–+0.4)
3/5
Distraction time with recognition
−0.06 (−0.09–+0.03)
3/5
in Mind Wandering
−0.00 (−0.05–+0.04)
3/5
in Meta Awareness
−0.24 (−0.31–−0.06)
5/5
Recognition offset after breath re-entry.
Over the five runs, 35 expert and 34 novice
recognition onsets had breath re-entry before or at recognition offset, and the offset was observed
by the window end in 35 and 33 of them. The median of per-run median times from the first
breath re-entry to recognition offset was 3.2 s (1.9–3.5) in the expert and 4.6 s (3.8–5.2) in the
novice, so recognition usually continued beyond re-entry. A distractor recurred in the workspace
between the first breath re-entry and recognition offset in 5 of 35 expert and 11 of 33 novice
completed intervals.
Recognition during established Mind Wandering.
Pooled over the five evaluation windows,
28 expert and 46 novice monitoring checks occurred. There were 15 expert and 30 novice
recognition onsets during established Mind Wandering, present in 5/5 and 5/5 runs. The episode
measures use 32 expert and 32 novice complete episodes (Section S3).
Monitoring-check probability.
As a sensitivity check, workspace access and monitoring were
replayed open-loop over the saved rollouts of the preceding model version, which was trained
and run without monitoring checks, with the regime sequence held fixed. A phenotype-specific
probability equal to εoff of Eq. (S1.4.2) replaced the shared pk. In this replay, recognition
9

## Page 38

Table S5: Recognition onsets by outcome. Final 2,000 steps of training seeds 100–104, with
counts summed over the five runs. Every recognition onset is counted by the regime at its step
and its outcome in the definition of the breath re-entry proportion (Section 2.3 of the main text).
The breath sensation was already in the workspace at onset, the breath re-entered before or
at recognition offset, recognition ended first, or the recognition interval remained open at the
window end without breath re-entry. The outcomes are exclusive and sum to the onsets K. Of
the onsets that ended first, 70 ended through clarity, 1 through the belief and 0 through both.
Re-entries over K give a pooled proportion, which differs from the median of per-run proportions
in Table 2 of the main text. The counts depend on the time spent in each regime and are not
detection rates.
Regime
Present
Re-entry
Ended first
Open, no re-entry
K
Expert
BF
1
0
0
0
1
MW
2
5
31
0
38
MA
7
29
0
0
36
RA
6
1
1
0
8
all
16
35
32
0
83
Novice
BF
1
0
0
0
1
MW
12
8
38
0
58
MA
13
23
1
0
37
RA
2
3
0
0
5
all
28
34
39
0
101
during established Mind Wandering occurred in every run, most established episodes still had no
recognition onset after 3 s, and the share of onsets with a distractor in the workspace changed
little. The coupled probability produced fewer onsets per minute of established Mind Wandering
in the novice than in the expert, whereas the shared probability gave similar rates. The coupling
imposes the phenotype ordering of the check probability itself. Because the regimes were fixed,
the replay does not show effects on regime exits or learning.
10

## Page 39

−30
−20
−10
0
10
20
30
40
50
Surprisal (nats)
Full run: L2 surprisal of network activity
Surprisal (raw)
Rolling mean (w=25)
Frozen evaluation window
Frozen plot window
0
2000
4000
6000
8000
10000
12000
14000
16000
Timestep
0.0
0.2
0.4
0.6
0.8
1.0
Cumulative fraction
Full run: Cumulative state occupancy
BF
MW
MA
RA
Frozen evaluation window
Frozen plot window
Training and rollout diagnostics (Expert)
(A) Expert. Training, frozen evaluation and frozen plot window
−20
0
20
40
60
Surprisal (nats)
Full run: L2 surprisal of network activity
Surprisal (raw)
Rolling mean (w=25)
Frozen evaluation window
Frozen plot window
0
2000
4000
6000
8000
10000
12000
14000
16000
Timestep
0.0
0.2
0.4
0.6
0.8
1.0
Cumulative fraction
Full run: Cumulative state occupancy
BF
MW
MA
RA
Frozen evaluation window
Frozen plot window
Training and rollout diagnostics (Novice)
(B) Novice. Training, frozen evaluation and frozen plot window
Figure S1: Training, evaluation and plot diagnostics. L2 surprisal of network activity
and cumulative regime occupancy during training (12,000 expert, 12,000 novice steps) and an
independent 4,000-step frozen rollout, expert in (A) and novice in (B). Panels show one illustrative
training run and its frozen rollout per phenotype, with training seed 103. The surprisal is the
negative log predictive density of the network activity under L2’s model (§S1.3), in nats, and is
negative where the density exceeds one. It falls early in training and then fluctuates around a
stable level, with its largest values at regime switches. Blue marks the first 2,000 rollout steps
and orange the final 2,000 steps used by Figs. 4–6 of the main text. The trace break marks the
start of the frozen rollout.
Alt text: Two panels, expert above and novice below. Each shows the L2 surprisal of network activity
and cumulative regime occupancy across training and the frozen rollout, with a trace break at the rollout
start, a blue span for the first evaluation steps and an orange span for the plot window.
11

## Page 40

1
2
3
4
5
6
Rollout
window
2.5
3.0
3.5
4.0
4.5
5.0
5.5
Mean breath-access run (s)
A
Expert
Novice
1
2
3
4
5
6
Rollout
window
20
30
40
50
60
70
Breath-access occupancy (%)
B
Prior
1
2
3
4
5
6
Rollout
window
Training block (400 s each)
0.70
0.75
0.80
0.85
0.90
0.95
Return habit E(RA)
C
1
2
3
4
5
6
Rollout
window
Training block (400 s each)
0.005
0.010
0.015
0.020
0.025
0.030
Return effort at MA exits (nats)
D
Workspace access
Return policy
Figure S2: Practice curves over the five runs. (A) Mean breath-access run length and (B)
breath-access occupancy within each block, with runs cut by the block boundaries included. (C)
The return habit’s probability of returning E(RA) at the end of each block, with the configured
priors as open markers left of block 1. (D) Mean return effort at the block’s MA exits (§S3). The
blocks are the six training blocks of 2,000 steps, followed by the frozen-rollout window right of
the dotted line. Lines and markers are medians across training seeds 100–104, and bands and
whiskers are the range across runs. Solid black is the expert and dashed grey the novice. The
configured dwell-time distributions stay fixed during training, and the mechanisms behind the
lengthening of the expert’s breath-access runs were not isolated.
Alt text: Four panels of lines over six training blocks with a separate rollout point at the right,
workspace access in the upper row and the return policy in the lower row. Breath-access occupancy rises
over training for both phenotypes, breath-access run length rises clearly only for the expert, and the
expert’s values stay above the novice’s. The return habit rises slowly from its configured prior, marked
by an open symbol, for both phenotypes and the expert’s is higher. Return effort falls for both and the
expert’s is lower.
12

## Page 41

S5
Contemplative Foundations of the Architecture
S5.1
Scope and Interpretation
The practice setting is breath-directed focused-attention (FA) meditation, motivated by the
first tetrad of MN 118. The four-phase cycle of the main text (Fig. 1) supplies the simulation’s
organization, and the three layers and their update rules are computational choices. The model
represents a restricted lapse-and-recognition process within this setting, rather than the full
sixteen-step practice or its soteriological aims.
Early Buddhist discourses, Therav¯ada commentarial accounts, modern practice descriptions
and Yog¯ac¯ara seed imagery are treated as distinct sources rather than a single doctrinal account,
and J. Krishnamurti’s account of attention is a further source outside these traditions. We
distinguish motivating correspondences, which informed a design choice, from descriptive analogies,
which help interpret a model element. These labels state the role of a source in our account, not
the strength of empirical evidence. Neither category makes a computational rule a consequence
of the source. Buddhist terms retain broader meanings than the modeled variables, and the
dynamics and timescales are specified in §§S1–S2.
S5.2
Contents, Qualities, Acts and Phases
The architecture keeps four kinds of description apart.
Contents are what is experienced,
and at most one content holds the workspace.
They are the thoughtseeds.
Qualities and
conditions describe how the mind is doing. They are read from the dynamics and are not
additional thoughtseeds. Acts are what the practitioner does. The only modeled act is the return
policy with recognition-gated modulation, which in MA weights exit timing and selects Redirect
Attention or Mind Wandering (§S1.4). Phases are the four regimes, which set the context for
which contents are likely.
The qualities are readouts of quantities already in the model. Clarity is monitoring clarity
mt, and regime stabilization is the broadcast stabilization (Eq. 7 of the main text). Distraction
is a distractor holding the workspace, the experienced distraction of the main text. Dullness
has no separate variable, although breath access with mt−1 < mrest and an empty workspace
can both occur. Effort is read out only as return effort at MA exits (Table S6), and equanimity,
which practice descriptions also name, is not represented.
The breath appears at all three layers. In L1, somatomotor (SOM) network activity is a
network-level representation associated with the practice, and its configured attractor is highest
in Breath Focus. The model does not simulate respiration. In L2, the breath_sensation latent
has a nonzero prior in every regime, so breath content is represented continuously. In L3, breath
content holds the workspace only intermittently. Only workspace access corresponds to the
breath as experienced.
Table S6: Phenomenological interpretation of model quantities. How each quantity is
interpreted, and the limit of that interpretation. Definitions are in Table 1 of the main text, and
Table S7 lists the contemplative sources.
Model quantity
Interpreted as
Limit of the interpretation
Workspace content ot
The currently experienced
content
Access is functional. Report, vividness and
memory of the content are not modeled. An
empty slot means that no first-order content
is accessed.
Distractor holding the
workspace
Experienced distraction
It does not by itself start recognition (Eq. 5
of the main text).
13

## Page 42

Model quantity
Interpreted as
Limit of the interpretation
Activations z∗
t of
contents not in the
workspace
Inferred latent activity
without workspace access
The activations shape access and
monitoring, but their magnitudes are not
measures of reported salience.
recognition_cue
activation
Recognition-related latent
activity
Does not enter the workspace and is not a
report of recognition. It contributes
positively to monitoring drive when its
activation exceeds its MW prior.
Monitoring clarity mt
Graded, task-aligned clarity
of monitoring
An operational signal driven by latent
content contrast and the recognition-cue
term, responding with a delay. Experiential
vividness is not modeled, and its magnitude
does not itself measure whether a lapse is
recognized.
Monitoring check and
check interval et
An unscheduled occasion on
which monitoring re-engages
during experienced
distraction
A configured stochastic event with a shared
probability. The model specifies when
checks are eligible but not why a particular
check occurs. A check is not a report or a
deliberate act, and whether recognition
follows depends on clarity and the lapse
belief.
Lapse belief qt
The estimate that sustained
breath focus is not
established
Its target is approximated by the Breath
Focus regime and its transition probabilities
by dwell means.
Meta Awareness
regime
Configured interval that
favors conditions for
recognition
Recognition itself is the detection event. L3
does not observe the regime.
Detection event ∆t
Recognition of the lapse
A discrete operationalization that can occur
outside Meta Awareness. An explicit
experiential report is not modeled, and its
correspondence with recognition in
experience remains to be validated.
Recognition indicator
Dt
The lapse remaining
recognized
The duration of the recognition interval is
not validated against experience, and a
nonzero duration does not establish
sustained awareness.
intention_to_return
in the workspace
Experienced intention to
return
Its lapse evidence is weakly negative
(Table S3). Its access does not reset the
recognition indicator, but its evidence can
contribute to ending recognition. It is
distinct from the return policy.
Return policy P(π), Λt
Probabilities of leaving MA
and, on leaving, of returning
or continuing to wander
Modulation requires recognition at the
preceding step, and otherwise the habit
applies. Its forecast is a proxy built from
configured priors, and staying is scored for
one step. It does not hold the workspace
and is not the completed act of returning.
Return effort
Departure of the successor
distribution from the learned
habit
A readout that does not act on the
dynamics. Its training trajectory depends
on the habit and on the policy precision. It
is zero at MA exits for which Dt−1 = 0. It
excludes the change in exit timing, and
effort in sustaining Breath Focus is not
represented.
14

## Page 43

Model quantity
Interpreted as
Limit of the interpretation
Access prior β
Practice-acquired readiness
of the breath to be accessed
Credit goes to the breath sensation alone,
and other learned access biases are outside
the model.
S5.3
The Cycle Phase by Phase
The paragraphs below follow the four regimes, which are the model’s organizing categories.
Grouping contemplative sources under them is an interpretive presentation. It does not claim
that these sources prescribe the four-phase computational cycle. Table S7 separates source
concepts from their roles in the model, and the regime priors of the contents are in Table S3.
Table S7: Correspondences between model elements and contemplative sources. Roles,
motivating or descriptive, are defined in §S5.1. Sutta references follow the Majjhima Nik¯aya
numbering (Ñ¯an.amoli and Bodhi, 1995), commentarial references are to the Visuddhimagga (Bud-
dhaghosa, 1991), and practice-oriented readings follow An¯alayo (2018). Bengio’s consciousness
prior is included as a complementary computational parallel.
Model element
Term
Source
Role
MA and detection ∆t
knowing a distracted mind
as distracted
MN 10,
contemplation of
mind
Motivating
Mind Wandering regime
vikkhitta (distracted)
MN 10
Descriptive
Monitor mt
sampajañña (clear
comprehension)
MN 10
Motivating
Redirect Attention regime
attending to another,
skillful theme
MN 20
Motivating
Single-slot workspace
each citta (moment of
consciousness) takes a
single ¯aramman. a (object)
Bodhi (2000)
Descriptive
Serial access by repeated
selection
seriality of cognitive
moments
Visuddhimagga
XIV.115–118
Motivating
Access prior βi
cultivation through
repeated practice
MN 118
Motivating
Conditioning of activation
and access
sam. sk¯ara (Pali sa˙nkh¯ara),
volitional formations,
intentional activity
conditioning later
experience
(Bodhi, 1999)
Motivating
Selective workspace access
consciousness prior, a small
conscious state selected
from a richer
representation
(Bengio, 2017)
Descriptive
Dormant inventory
anusaya (underlying
tendencies)
An¯alayo (2018)
Descriptive
breath_sensation
¯an¯ap¯ana, the breath as
¯aramman. a (practice
object)
MN 118 and (Hart,
1988, chap. 6)
Descriptive
pain_discomfort
dukkha vedan¯a (unpleasant
feeling), itself an object of
vedan¯anupassan¯a
MN 10
Descriptive
pending_tasks
loose analogy with
uddhacca-kukkucca
(restlessness and worry),
one of the five hindrances
MN 10, hindrances
Descriptive
15

## Page 44

Model element
Term
Source
Role
recognition_cue
monitoring thoughtseed
contributing to monitoring
clarity, which does not
hold the workspace
MN 10 (see MA
and detection)
Descriptive
Detection ∆t and
recognition indicator Dt
awareness of inattention
Krishnamurti
(1969)
Descriptive
intention_to_return
returning attention to the
breath, as in
breath-meditation
instructions
(Hart, 1988,
chap. 6) and
An¯alayo (2018)
Descriptive
Thoughtseed as seed
b¯ıja (seed) in ¯alaya-vijñ¯ana
(Waldron, 2003)
Descriptive
Specified conditioning
relations
dependent arising (prat¯ıtya
samutp¯ada)
(An¯alayo, 2021)
Descriptive
Sustained breath access
continuity of attention to
the breath
Visuddhimagga
VIII.195–196
Descriptive
Breath Focus.
In the early texts the breath is the object (¯aramman. a) of the first tetrad of MN
118, and practice descriptions place attention on the natural sensation of the in- and out-breath
and return it there repeatedly (Hart, 1988, chap. 6; An¯alayo, 2018). Commentarial accounts of
cognitive moments and their objects (Buddhaghosa, 1991, XIV.115–118) motivate serial access,
which the single-slot workspace realizes as repeated selection of the same content at a numerically
chosen update interval. Descriptions of sustained breath attention (Buddhaghosa, 1991, VIII.195–
196) offer a descriptive parallel. MN 118 also emphasizes developing and cultivating mindfulness
of breathing. The learned access prior is our proposed representation of this practice-dependent
tendency. Its breath-only credit rule (§S1.6) privileges the practice object, so practice also lowers
the access prior of intention_to_return. This motivates the hypothesis, untested here, that
cultivation may shift experience from repeated focal intentions to more direct engagement with
the breath.
Mind Wandering.
The Mind Wandering regime corresponds descriptively to the distracted
mind (vikkhitta, MN 10). Its two distractor contents are distractors only relative to the breath
task.
pain_discomfort is the unpleasant bodily sensation that arises as sitting continues.
Because unpleasant feeling (dukkha vedan¯a) is itself an object of contemplation (vedan¯anupassan¯a,
MN 10), its distractor status holds only because it occupies the slot instead of breath content.
pending_tasks is the planning of unfinished obligations. It is content, whereas restlessness and
worry (uddhacca-kukkucca) is a quality of mind, so the correspondence with that hindrance (MN
10) is a loose descriptive analogy.
Meta Awareness and recognition.
Knowing a distracted mind as distracted (MN 10)
motivates the distinction between experiencing a distraction and recognizing it as a lapse. The
verb paj¯an¯ati describes knowing or discerning, and its use here motivates recognition without
specifying a discrete computational event. Detection (§S1.4) is our implementation of recognition.
Giving Meta Awareness the Mind Wandering priors for the first-order contents, with a raised
recognition_cue, lets recognition begin while the distractor remains in the workspace. This
coexistence is a modeling choice, not a dynamical claim made by the source, which motivates
only the distinction. The recognition indicator operationalizes maintained recognition, and
its brief overlap with the same distractor (Table 2 of the main text) gives limited coverage of
sustained recognition during ongoing distraction. Meta Awareness can end without detection.
Clear comprehension (sampajañña, MN 10) is our conceptual motivation for monitoring clarity.
Its graded, content-driven dynamics are a modeling choice, it can be high during sustained
breath access with no lapse to detect, and identifying mt with an empirical measure of clear
16

## Page 45

comprehension would require a separate measurement relation. J. Krishnamurti’s statement that
the awareness of inattention is attention (Krishnamurti, 1969) offers a descriptive parallel to
recognition of the lapse. The parallel is partial, because Krishnamurti describes this awareness as
choiceless and as attention itself, whereas the model keeps recognition distinct from the return,
which a separate policy selects.
Redirect Attention and return.
The first method in MN 20 directs attention to another,
skillful theme when unskillful thoughts arise, which motivates supporting alternative content.
Our Redirect Attention regime supplies priors favoring breath content and the intention to return,
while competition determines the workspace occupant. Its application to the breath task is a
modeling analogy, and the source’s ethical classification of thoughts is distinct from our on-task
versus off-task distinction. Breath-meditation instructions describe returning attention to the
breath (Hart, 1988, chap. 6; An¯alayo, 2018). The content intention_to_return represents
the experienced intention to return, our representation rather than a distinct latent intention
identified in those sources. It is a first-order content that concerns attention itself, and it is
distinct from the return policy and from the realized transition to Redirect Attention (Table S6).
Reading the policy’s recognition-gated modulation as the return that follows noticing a lapse is a
bounded modeling interpretation, which the sources do not specify, and the habit route without
recognition is likewise a modeling choice.
S5.4
Formations, Seeds and the Dormant Inventory
Sam. sk¯ara (Pali sa˙nkh¯ara) denotes volitional formations, intentional activity that conditions
later experience (Bodhi, 1999). We read meditation as learned in this way, through repeated
volitional practice that shapes what later arises and what is attended to. This reading motivates
the thoughtseed framework, which distinguishes a dormant repertoire of potential contents, a
context-active subset engaged in ongoing processing, and the content selected for workspace
access. In the implementation, the practice-learning analogy concerns the access prior (§S1.6).
The correspondence is interpretive, since formations motivate the conditioning of activation
and access, while thoughtseeds remain the model’s content variables. The simulation fixes the
context-active repertoire, and recruitment from the dormant inventory remains conceptual.
The dormant inventory offers a limited analogy with underlying tendencies (anusaya; An¯alayo,
2018). The limitation matters, because anusaya denotes unwholesome tendencies, whereas the
proposed inventory also includes cultivated dispositions. We retain “dormant inventory” as the
architectural term. The seed metaphor (b¯ıja in ¯alaya-vijñ¯ana; Waldron, 2003) and the analogy
with dependent arising (prat¯ıtyasamutp¯ada; An¯alayo, 2021) supply imagery for dispositions
conditioning later experience and for specified conditioning relations, not an implemented
storehouse or a taxonomy of latent variables.
S5.5
Limits of Interpretation
The empty workspace as failed access, and the release of broadcast stabilization during recognition,
are operational definitions. The simulation addresses functional access, monitoring and regulation,
whereas doctrinal accounts of life-continuum, liberation, absorption and the detailed cognitive
series lie outside its scope.
Specialist review may refine the interpretation of knowing distraction, the relationship between
clear comprehension (sampajañña) and mindfulness (sati), and the limited use of latent-tendency
imagery.
17

## Page 46

S6
Supplementary References
References
An¯alayo B. Satipat.t.h¯ana meditation: a practice guide. Cambridge, UK: Windhorse Publications;
2018.
An¯alayo
B.
Dependent
arising
and
interdependence.
Mindfulness.
2021;12:1094-1102.
doi:10.1007/s12671-020-01544-x
Bar-Shalom Y, Li XR, Kirubarajan T. Estimation with Applications to Tracking and Navigation.
New York, NY: Wiley; 2001. doi:10.1002/0471221279
Bastian M, Sackur J. Mind wandering at the fingertips: automatic parsing of subjective states
based on response time variability. Front Psychol. 2013;4:573. doi:10.3389/fpsyg.2013.00573
Bengio Y. The consciousness prior. arXiv [Preprint]. 2017. doi:10.48550/arXiv.1709.08568
Bodhi B. Anicca vata sankhara. Buddhist Publication Society Newsletter. 1999;43. Access to
Insight edition.
Bodhi B, editor. A Comprehensive Manual of Abhidhamma: The Abhidhammattha Sangaha of
¯Ac¯ariya Anuruddha. Seattle, WA: BPS Pariyatti Editions; 2000.
Buddhaghosa. The path of purification: Visuddhimagga. Ñ¯an.amoli B, translator. 5th ed. Kandy,
Sri Lanka: Buddhist Publication Society; 1991.
Da Costa L, Parr T, Sajid N, Veselic S, Neacsu V, Friston K. Active inference on discrete
state-spaces: a synthesis. J Math Psychol. 2020;99:102447. doi:10.1016/j.jmp.2020.102447
Friston K, Mattout J, Trujillo-Barreto N, Ashburner J, Penny W. Variational free energy and the
Laplace approximation. NeuroImage. 2007;34:220-234. doi:10.1016/j.neuroimage.2006.08.035
Friston K, FitzGerald T, Rigoli F, Schwartenbeck P, O’Doherty J, Pezzulo G. Active inference
and learning. Neurosci Biobehav Rev. 2016;68:862-879. doi:10.1016/j.neubiorev.2016.06.022
Gilson M, Moreno-Bote R, Ponce-Alvarez A, Ritter P, Deco G. Estimation of directed effective
connectivity from fMRI functional connectivity hints at asymmetries of cortical connectome.
PLoS Comput Biol. 2016;12:e1004762. doi:10.1371/journal.pcbi.1004762
Hart W. The art of living: Vipassana meditation as taught by S. N. Goenka. Igatpuri, India:
Vipassana Research Institute; 1988.
Horn RA, Johnson CR. Matrix Analysis. 2nd ed. Cambridge, UK: Cambridge University Press;
2012.
Kirchhoff M, Parr T, Palacios E, Friston K, Kiverstein J. The Markov blankets of life: au-
tonomy, active inference and the free energy principle. J R Soc Interface. 2018;15:20170792.
doi:10.1098/rsif.2017.0792
Krishnamurti J. Meditations 1969. Available from:
https://www.krishnamurti-nz.org/on-
meditation/-meditations-1969 [accessed 2026 Oct 22].
Ñ¯an.amoli B, Bodhi B, translators. The middle length discourses of the Buddha: a translation of
the Majjhima Nik¯aya. Boston: Wisdom Publications; 1995.
18

## Page 47

Ramstead MJD, Hesp C, Tschantz A, Smith R, Constant A, Friston KJ. Neural and phenotypic
representation under the free-energy principle. Neurosci Biobehav Rev. 2021;120:109-122.
doi:10.1016/j.neubiorev.2020.11.024
Sandved-Smith L, Hesp C, Mattout J, Friston K, Lutz A, Ramstead MJD. Towards a
computational phenomenology of mental action:
modelling meta-awareness and atten-
tional control with deep parametric active inference. Neurosci Conscious. 2021;2021:niab018.
doi:10.1093/nc/niab018
Waldron WS. The Buddhist Unconscious: The ¯Alaya-vijñ¯ana in the Context of Indian Buddhist
Thought. London, UK: RoutledgeCurzon; 2003.
Yu
S-Z.
Hidden
semi-Markov
models.
Artif
Intell.
2010;174:215-243.
doi:10.1016/j.artint.2009.11.011
19


---
*Extraction method: pymupdf*
