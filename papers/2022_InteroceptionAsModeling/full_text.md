# Full Text: Interoception as modeling, allostasis as control

> Extracted from `2022_InteroceptionAsModeling.pdf`

---

## Page 1

Interoception as modeling, allostasis as control
Eli Sennesh, Jordan Theriault, Dana Brooks, Jan-Willem van de Meent,
Lisa Feldman Barrett, Karen S. Quigley
Northeastern University, Boston, Massachusetts, United States
Abstract
The brain regulates the body by anticipating its needs and attempting to
meet them before they arise – a process called allostasis. Allostasis requires
a model of the changing sensory conditions within the body, a process called
interoception.
In this paper, we examine how interoception may provide
performance feedback for allostasis. We suggest studying allostasis in terms
of control theory, reviewing control theory’s applications to related issues
in physiology, motor control, and decision making. We synthesize these by
relating them to the important properties of allostatic regulation as a control
problem. We then sketch a novel formalism for how the brain might perform
allostatic control of the viscera by analogy to skeletomotor control, including
a mathematical view on how interoception acts as performance feedback for
allostasis. Finally, we suggest ways to test implications of our hypotheses.
Keywords:
Interoception, Allostasis, Predictive processing
Contents
1
1
Introduction: the functions of the brain in the body
3
2
2
Interoception: modeling the body, estimating its eﬃciency
6
3
2.1
Regulated resources and controlled processes in physiology . .
6
4
2.2
Predicting and modeling the ranges of regulated and controlled
5
processes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
6
2.3
Modeling the viable ranges of multiple controlled processes to
7
support multi-system regulation and coordinated action . . . .
14
8
2.4
Viable ranges and capacities could obviate a modular “reward
9
system”
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
10
Preprint submitted to Biological Psychology
December 22, 2021

## Page 2

2.5
Summary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
11
3
Control theory: A unifying lens for physiology, motor con-
12
trol, and decision making
20
13
3.1
Control theory for physiology: A reliable body built from un-
14
reliable parts
. . . . . . . . . . . . . . . . . . . . . . . . . . .
20
15
3.2
Moving the body: The referent control hypothesis . . . . . . .
24
16
3.3
Making decisions: constructing future reference trajectories . .
27
17
3.4
Allostatic control: Motivating movements with an interocep-
18
tive model . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
19
3.5
Summary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
20
4
Allostasis as trajectory-tracking stochastic optimal control
35
21
4.1
Transforming capacity curves into objective functions . . . . .
35
22
4.2
Optimal foraging theory suggests a functional form for allo-
23
static control
. . . . . . . . . . . . . . . . . . . . . . . . . . .
40
24
4.3
Feedforward control with generative action concepts . . . . . .
41
25
4.4
Feedback control with generative action concepts
. . . . . . .
45
26
4.5
Summary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
27
5
Discussion: Interoception stabilizes action and constructs al-
28
lostatic references
51
29
5.1
Viewing the brain as an allostatic optimal controller . . . . . .
51
30
5.2
The body and brain through the lens of control theory
. . . .
54
31
5.3
Interoception and capacity curves . . . . . . . . . . . . . . . .
55
32
5.4
Conclusions . . . . . . . . . . . . . . . . . . . . . . . . . . . .
58
33
A
Glossary
83
34
B
How ergodicity interacts with control
86
35
B.1
Ergodicity: whether uncertainty and noise make a diﬀerence
36
over time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
86
37
B.2
Formulating perception and control ergodically leads to the
38
Free Energy Principle (FEP) . . . . . . . . . . . . . . . . . . .
88
39
C
APIC model derivation details
92
40
C.1
A hierarchical generative model with reference distributions
92
41
C.2
Full derivation of optimal value function and transition
42
dynamics
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
94
43
2

## Page 3

1. Introduction: the functions of the brain in the body
44
Imagine that you are learning to play dodgeball as a beginner.
You
45
stand with the other players, divided into two teams, and when the game
46
begins you need to pick up a large inﬂated ball from a pile in the middle
47
and hit a member of the other team with it. As you run, throw, dodge,
48
catch, and reach, your muscle cells require metabolic fuel in the form of
49
molecules such as oxygen and glucose, which must be conveyed to those
50
muscle cells via the blood. Your vascular system must deliver and distribute
51
blood with speed, bringing nutrients and removing metabolites.
Despite
52
rapid muscle movements generating waste heat, your body temperature must
53
remain within a narrow, viable range.
As blood circulates more quickly
54
throughout your body, your lungs must also increase the rate with which
55
they breathe oxygen in and carbon dioxide out.
56
Playing a simple game of dodgeball, then, requires your brain to contin-
57
ually coordinate the systems of your body. At the same time, your body
58
sends sensory information about internal events up the spinal cord and va-
59
gus nerve to the brain. It is standard practice in neuroscience to distinguish
60
the brain’s “physiological sense of the condition of the body” (interoception
61
[1, 2, 3]) from the collection of sensory modalities that inform the brain about
62
the world outside the body (exteroception).
63
Interoception includes, but is not limited to, the brain’s modeling of the
64
sensory signals from innervated visceral organs. Nociception, temperature,
65
and C-tactile aﬀerent-mediated (aﬀective) touch on the skin are also consid-
66
ered interoceptive modalities, by virtue of their conveyance of sensory inputs
67
to the brain via unmyelinated or lightly myelinated ascending ﬁbers in the
68
lamina 1 spinothalamic tract [1, 4, 2]. A broad view of interoception also
69
includes modeling chemosensation from within the body’s interior, such as
70
changes in the endocrine system [5], changes in the immune system [6], and
71
changes in the digestive system and gut [7, 8]. For simplicity’s sake, however,
72
this paper will treat all these systems as “visceral”.
73
Viscerosensory signaling (i.e., the ascending signals from the sensory sur-
74
faces inside the body and the skin) informs the brain of the state of the
75
body in an ever-changing and only partly predictable world. Since sensory
76
signals themselves are ambiguous and noisy, this poses an inverse problem
77
for the brain, one of inferring causes (the state of the body) from eﬀects (the
78
ascending viscerosensory signals). The brain solves this problem by means
79
of an internal model [9]. Psychologists refer to the internal model, including
80
3

## Page 4

interoception, by many terms, including memory [10], belief [11], perceptual
81
inference [12], unconscious inference [13], embodied simulation [14], concepts
82
and categories [15], controlled hallucination [16], and prediction [17, 18]. Re-
83
gardless of what it is called, the brain is hypothesized to construct a dynamic
84
model of its body in the world [19, 20]. In this paper we will use the terms
85
prediction, simulation, and concept.
86
The process of building and reﬁning an internal model based on vis-
87
cerosensory signals does not, in and of itself, accomplish the brain’s most
88
basic task. This task is to maximize the energy eﬃciency of bodily func-
89
tions, to “anticipate changing needs, evaluate priorities, and prepare the
90
organism to satisfy them before they lead to errors” (page 4, Sterling [21]),
91
a process called allostasis (for further discussion on allostasis, see Sterling
92
and Laughlin [22], Schulkin and Sterling [23]). Concurrent evolutionary [24]
93
and neuroanatomical [19, 25, 15] evidence suggests that exteroceptive sen-
94
sory signals, and the internal models anticipating them, contextualize and
95
support motor control [9]. In a similar way, viscerosensory signals provide
96
online feedback for allostasis, and interoceptive internal modeling subserves
97
allostatic visceromotor control [19, 25, 26, 15]. Many lines of evidence suggest
98
the same conclusion: the brain is predictively regulating the body, which is a
99
problem of motor control rather than of perceiving the world. It is a problem
100
of regulating the body along a desired trajectory to achieve eﬃciency.
101
Existing formal models of interoception and body regulation (such as
102
those reviewed by Hulme et al. [27] and Petzschner et al. [28], as well as re-
103
cent recent works such as Unal et al. [29]) have either formulated allostasis as
104
a prospective decision-making problem (without considering how those deci-
105
sions are enacted) or as a motor control problem (without considering where
106
motor commands come from). Additionally, rather than treat metabolic ef-
107
ﬁciency as the objective, they discuss homeostasis, the regulation of bodily
108
variables to ﬁxed set points with ﬁxed tolerances for error. While many in-
109
terpretations allow for regulation to take place preemptively (see Carpenter
110
[30]), homeostasis is still assumed to correct deviations from a ﬁxed set-point
111
[31]. In addition, homeostasis is not well suited to deal with variation in de-
112
mand on bodily systems across contexts and time, variation that has now
113
been well-documented (e.g. [32, 33, 34, 35]).
This paper aims to ﬁll this
114
gap by proposing an initial formal model of allostatic regulation.
In the
115
process, it will connect existing accounts of motor control based on internal
116
models [36, 37, 9] and accounts of brain function based on feedback control
117
[38, 39, 40] to the brain’s regulation of the body’s internal environment.
118
4

## Page 5

This paper’s formal model of allostasis draws from control theory, a dis-
119
cipline widely employed in both systems biology and engineering. Control
120
theory deals with driving dynamical systems to move (approximately) along
121
a certain desired trajectory, despite physical disturbances to those systems
122
that might drive it oﬀthat trajectory. Control theory also makes explicit the
123
question of what the desired trajectory is, how the trajectory might be physi-
124
cally realized, and how one system can drive another to follow a more desired
125
trajectory rather than a less desired one. This paper describes an approach
126
to formally modeling regulation of the body that retains compatibility with
127
previous empirical (e.g. Kleckner et al. [26], Young et al. [41]) and theoreti-
128
cal (e.g. Pezzulo et al. [42], Corcoran and Hohwy [43], Petzschner et al. [28])
129
investigations, while building upon control theory from ﬁrst principles.
130
Four sections in this paper connect interoception to allostasis. Section 2
131
establishes how interoception enables the brain to estimate the physiological
132
eﬃciency of the body in the present moment, which is precisely what it needs
133
to know to evaluate and reﬁne actions. Section 3 then introduces control the-
134
ory and explains its applications in physiology, motor control, and decision
135
making; these provide the conceptual tools for modeling how interoception
136
informs allostasis. Section 4 applies the principles of control theory to de-
137
rive a novel formal model of how the brain might estimate the desirability
138
of physiological trajectories and make prospective regulatory decisions. Fi-
139
nally, Section 5 synthesizes the previous three sections to explore the direct
140
implications of the proposed formalism. Appendix A provides a glossary of
141
terms; Appendix B provides mathematical details related to Section 3; and
142
Appendix C provides mathematical details related to Section 4.
143
5

## Page 6

2. Interoception: modeling the body, estimating its eﬃciency
144
This section takes up the question of how interoception oﬀers performance
145
metrics for visceromotor regulation. Many interoceptive modalities consist
146
of viscerosensory signals whose values must remain within speciﬁc ranges
147
conducive to eﬃcient bodily function and survival (making these signals dif-
148
ferent from exteroceptive sensory signals in this regard). A core assumption
149
is that the brain, as part of allostasis, estimates how eﬃciently physiologi-
150
cal processes can enable or support needed changes in resource levels [23].
151
Towards that end, Section 2.1 diﬀerentiates two types of viscerosensory vari-
152
ables: those that represent quantities of resources (called regulated resources)
153
and those that represent rates 1 at which processes act (called controlled pro-
154
cesses) 2. Section 2.2 applies these concepts to the well-studied controlled
155
process of the carotid baroreﬂex, which the brain must modulate by cen-
156
tral command to meet oncoming demand for the oxygen, glucose, etc. in the
157
blood. This subsection suggests that the brain predicts ongoing ﬂuctuations
158
in physiological eﬃciency. Section 2.3 considers a more complex regulatory
159
setting, in which several physiological processes act on a common metabolic
160
resource in diﬀerent ways, and generalizes the proposed notion of physio-
161
logical eﬃciency estimation to this more common case. Finally, Section 2.4
162
discusses how eﬃciency estimation in interoception could enable the brain to
163
constructively evaluate a rich variety of predicted bodily conditions without
164
requiring a modular, purpose-speciﬁc “reward” system.
165
The discussion of control theory in Section 3 then will use the concepts
166
described here. In Section 4 these concepts will undergird a mathematical
167
formalism for allostatic decision making.
168
2.1. Regulated resources and controlled processes in physiology
169
Regulated resources are kept relatively stable over time. Examples in-
170
clude blood glucose and core body temperature. By contrast, a non-regulated
171
resource such as blood alcohol (ethanol) does not have its level stabilized by
172
the body in most contexts. Insofar as a regulated resource like blood glucose
173
represents a physical quantity3 or a substance (like glucose), its quantity can-
174
1Quantities of change per period of time
2The terminology of regulated resources and controlled processes comes from Kotas
and Medzhitov [35] and Cabanac [33].
3which has physical units independent of time
6

## Page 7

not change instantaneously. Regulation of resources does not have to move
175
levels towards a speciﬁc set point4, and in fact, many can freely vary over a
176
range of possible values without regulatory response. Such a range is called
177
a settling range, since the level of a resource might settle anywhere in the
178
range without provoking a regulatory response.
179
A regulated resource remains (relatively) stable over time thanks to the
180
adaptive change of one or more controlled processes. Controlled process rates
181
are the rates at which physiological processes operate.
These regulatory
182
processes contribute to the relative stability or change in regulated resources
183
over time. Examples of controlled processes include sweating and shivering,
184
while an example of a physiological change that is not a controlled process
185
is when body temperature increases as a result of the body being in direct
186
sunlight. The rates of controlled processes can speed up or slow down within
187
a broad range by altering energy expenditure. Where a controlled process
188
falls within its operating range will determine its eﬀect upon the regulated
189
resource to which it is coupled. Controlled processes do not have to aﬀect
190
the underlying regulated resource directly by a single causal mechanism; they
191
can have their eﬀect via other controlled processes.
192
4A concept proposed by Cannon [44]
7

## Page 8

Illustration by example
Returning to the dodgeball example, the full range of physiological
processes maintaining a person’s ability to play would include the
metabolic necessities and byproducts carried in the blood itself: oxy-
gen, glucose, and carbon dioxide chief among them.
These can be
viewed in terms of the functional categories delineated above. The lev-
els of oxygen, glucose, and carbon dioxide in the blood, at any given
moment, are called regulated resources. The demand for metabolic
inputs by the muscles then can be considered a controlled process. In
the speciﬁc case of the muscles, their metabolic uptake changes the
circulating levels of oxygen, glucose, and carbon dioxide. In addition,
blood pressure is a controlled process which subserves the maintenance
or replenishment of the regulated resources. The heart rate and levels
of autonomic activation (in both branches of the autonomic nervous
system) then also function as controlled processes, modulated to indi-
rectly keep the regulated resources in the desired range.
193
In evolutionary terms, controlled processes contribute to the ﬁtness of
194
the organism by responding to changes in the relevant underlying regulated
195
resource to keep that variable within a viable range. In mathematical terms,
196
changes in controlled process rates can be modeled as functions of regulated
197
resource levels. However, those controlled processes also themselves have lim-
198
ited ranges of possible action. The limited ranges of both regulated resources
199
and controlled processes can be predicted and modeled in terms of capacity
200
curves, which are the topic of the next section.
201
2.2. Predicting and modeling the ranges of regulated and controlled processes
202
Both the heart rate and blood pressure must increase during aerobic exer-
203
cise, as noted in the dodgeball example. If you were to try to play dodgeball
204
at a resting level of blood ﬂow, your muscles quickly would become fatigued
205
and you would be unable to move (for a more detailed discussion, see Ster-
206
ling and Laughlin [22]). Your brain must therefore direct the sympathetic
207
branch of your autonomic nervous system to increase its outﬂow, including
208
increasing blood pressure via vasoconstriction 5. Under resting conditions,
209
the baroreceptor-heart rate reﬂex would normally counter any rise in blood
210
5Typically with a concomitant withdrawal of parasympathetic activity [45, 46].
8

## Page 9

pressure by slowing the heartbeat. However, with exertion, your blood pres-
211
sure and heart rate both must increase to support the needed increase in
212
blood ﬂow required by your exercising muscles. To accomplish this speciﬁc
213
change, your brain modulates the response of your baroreceptor-heart rate
214
reﬂex [47, 48], shifting the entire function relating a change in your blood
215
pressure to a change in your heart rate [49]. The alterations enable redistri-
216
bution of blood to meet the new demand so that you can run to avoid the
217
ball or throw the ball at someone else.
218
However, blood pressure is a controlled process, not a regulated resource.
219
It must shift in order to stabilize the regulated resources of oxygen, glucose,
220
and carbon dioxide concentrations in the blood.
It therefore lacks a set
221
point to which the brain will regulate the baroreceptor-heart rate reﬂex,
222
the heartbeat, or other variables aﬀecting the blood pressure.
Although
223
the controlled process regulating the blood pressure can and does shift its
224
rate with time, that rate can only rise or fall so far before reaching physical
225
limits, after which further modulation of the baroreceptor or the heartbeat
226
will have no additional signiﬁcant eﬀect. The baroreﬂex’s responsive range
227
can be deﬁned as the range between where the controlled process (the blood
228
pressure) eﬀectively cannot decrease further (the threshold value point) and
229
where it cannot increase further (the saturation value point 6.
230
Threshold and saturation points partly deﬁne curves that are derived from
231
functions which physiologists commonly use to model the connection between
232
perturbations and regulatory responses, usually naming them response curves
233
(e.g., Ogoh et al. [51]) or transfer functions. The term capacity curves will be
234
used to emphasize the fact that while such curves can shift over time, in any
235
one instant they represent the current range of limited regulatory resources
236
available to an organism. The terms threshold and saturation will also be
237
used for the levels of the regulatory responses (plotted on the vertical axis)
238
of a capacity curve, rather than the levels of the perturbing stimulus (plotted
239
on the horizontal axis).
240
Figure 1 shows an example capacity curve for aﬀerent activity in human
241
baroreceptors. The left tick marker shows the threshold value, and the right
242
tick marker shows the saturation value. A parameter called the gain speciﬁes
243
the relative slope of the curve throughout its range, determining where the
244
threshold and saturation values will fall. The mean arterial blood pressure
245
6Terminology adapted from McDowall and Dampney [50])
9

## Page 10

0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
0
25
50
75
100
125
150
175
200
Baroreflex Activation (% of Baseline)
Baroreflex afferent response curve
Figure 1: Capacity curve for baroreceptor aﬀerent ﬁring, taken as a pedagogical example
from Heesch [52]. As the curve ﬂattens in either direction, the baroreﬂex can no longer
respond proportionally to changes in blood pressure. The tick markers show the threshold
value (the ﬁfth percentile of response) and the saturation value (the 95th percentile of
response) on the horizontal axis.
(horizontal axis) is a controlled process, and so the baroreﬂex activation (ver-
246
tical axis) is also a controlled process, one which only aﬀects the underlying
247
regulated resources (e.g., blood glucose, blood oxygen, etc.) indirectly.
248
Mathematically, an ideal small change in the blood pressure will lead to a
249
certain ideal small change in baroreﬂex activation 7. The operating point is
250
where this potential response is greatest. For a symmetrical capacity curve
251
such as that of the baroreceptor-heart rate reﬂex above, the operating point
252
will lie in the center of the curve. Figure 2 depicts the operating point with
253
a diamond marker and the potential response around that point as a yellow
254
dotted line. Physiologists often employ the sigmoidal form displayed here
255
for a capacity curve because it provides a good empirical ﬁt to data (see
256
7Mathematically educated readers will recognize this as a derivative.
10

## Page 11

0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
0
25
50
75
100
125
150
175
200
Baroreflex Activation (% of Baseline)
Baroreflex afferent response curve
Figure 2: Capacity curve from Figure 1 above (blue), with the linearized response (orange)
around the operating point (blue diamond marker). The diamond marker denotes the
point of optimal responsiveness, or operating point. Responsiveness is optimal when the
tangent line has maximal slope around the current blood pressure. Regulating to optimal
responsiveness requires either keeping current blood pressure near the operating point,
or relaxing the baroreﬂex’s gain to widen the curve. The latter sacriﬁces performance
(slope) at the operating point but provides greater resilience against uncertainty and
perturbations. Note that the operating point refers to the point on the horizontal axis.
McDowall and Dampney [50], Dampney [53]).
257
The capacity curve in Figure 1 has mathematical form
y(x; µ, k, R, B) =
R
1 + exp (−k(x −µ)) + B,
(1)
and its parameters will take values according to the ﬁgure. These values
include the response range R (from lower to upper asymptote), the lower
boundary B on the response, the operating point x = µ, and the gain k.
The variable x on the ﬁgure’s horizontal axis represents the mean arterial
blood pressure, while the variable y on the ﬁgure’s vertical axis represents
the baroreﬂex activation as a percentage of the resting mean. For the ﬁgure,
11

## Page 12

the parameters have the values
R = 200,
B = 0,
µ = 100,
k = 15.
Equation 1 deﬁned y, the baroreﬂex activation, as a function of x, the mean
arterial blood pressure. Elementary algebra allows the equation to be solved
for x or y as a function of an intermediate quantity u ∈(0, 1) called the
quantile,
u(x; µ, k) =
1
1 + exp (−k(x −µ)),
(2)
y(u; R, B) = Ru + B,
(3)
x(u; µ, k) = µ + 1
k log

u
1 −u

.
(4)
These equations outline the form of a generative model: a procedure for
258
probabilistically predicting observed variables in terms of unobserved vari-
259
ables. µ, k, R, B, u serve as unobserved variables, which are sampled from
260
a prior probability distribution not dependent on data. These variables are
261
plugged into the equations to generate predictions for the observed variables:
262
mean blood pressure x and baroreﬂex aﬀerent activation y. Together, the
263
prior and the likelihood can form a posterior probability distribution, which
264
deﬁnes the probabilities of diﬀerent values for the unobserved variables given
265
the observed ones. In the brain, any internal generative model with similar
266
structure to the above would likely obtain its probability densities for the
267
unobserved variables from its general knowledge of the body in the world,
268
rather than starting with an uninformed prior.
269
The proposal here has an unusual feature: the equations for x (the mean
270
arterial blood pressure) and y (the baroreﬂex activation as a percent of base-
271
line) are in terms of the quantile variable u. The quantile variable uniformly
272
represents the relationship between the blood pressure and the baroreﬂex
273
activation, irrespective of changes in the capacity curve’s operating point µ
274
and gain k. The quantile depends only on the functional form of the capac-
275
ity curve, not on the parameters. The distance u(x) −u(µ) (i.e., the relative
276
distance between the current value of x and the operating point) therefore
277
provides a time-independent performance metric for the regulatory task of
278
the baroreceptor-heart reﬂex. Capacity curves change all the time due to
279
12

## Page 13

variation in their underlying physiological systems (see plot of arterial pres-
280
sure over time in Bevan et al. [54], reprinted in Sterling [21]), but quantiles
281
will retain the same meaning no matter the current parameter values. This
282
supports high regulatory ﬂexibility, a concept often proposed by physiologists
283
as an adjustable set point [33].
284
Any point on any capacity curve can be written in terms of quantiles, be-
285
cause capacity curves represent physical responses with ﬁnite ranges. Insofar
286
as controlled process responses have the bounded form described above, they
287
can potentially be described in terms of capacity curves, with mathemati-
288
cal description similar to that given above (although usually more complex
289
in the details). Insofar as this remains empirically true, interoceptive inter-
290
nal modeling [19] could be described, mathematically, as estimating capacity
291
curves over time. The brain could potentially model those capacity curves in
292
terms of quantiles without loss of generality, and those quantiles would have
293
a clear regulatory interpretation.
294
Overall, if the brain’s internal model were to infer capacity curves as a
295
part of interoception, then a variety of sites in the brain would have to gen-
296
erate predictions, and integrate prediction errors, regarding both regulated
297
resources and controlled processes. These sites would have to receive aﬀerent
298
viscerosensory signals to which to compare eﬀerent predictions. The brain
299
would have to generate eﬀerent predictions for each capacity curve’s key pa-
300
rameters (e.g., operating point, gain, boundary, and range), and combine
301
those parameters with an eﬀerent prediction of the present state’s quantile
302
representation. These would generate interoceptive predictions of viscerosen-
303
sory stimuli: the regulated resources and controlled processes related by ca-
304
pacity curves. Aﬀerent viscerosensory signals would conﬁrm or correct these
305
predictions, and thus correct or conﬁrm the estimated performance metric
306
u(x) −u(µ).
307
The process of correcting and/or conﬁrming predictions will usually entail
308
spending a sizable amount of energy just on neural ﬁring to update the vari-
309
ous predictions [55]. On top of that, the brain also will have to spend energy
310
to reconsider and re-plan current behavior. Imagine an internal chest pain
311
during a game of dodgeball, when you know you haven’t been hit: it could
312
be heartburn, or it could be a heart attack. Whatever the cause, the brain
313
will have a metric of physiological eﬃciency with which to determine how
314
to spend resources on updating predictions and behavior, so as to optimally
315
keep regulated resources within the responsive ranges of their corresponding
316
controlled processes.
317
13

## Page 14

2.3. Modeling the viable ranges of multiple controlled processes to support
318
multi-system regulation and coordinated action
319
Unlike the simple regulatory relationship between blood pressure and
320
heart rate, many regulated resources in the body cannot be tightly con-
321
trolled by a small number of eﬀectors. To return to the dodgeball example,
322
the full range of physiological processes maintaining a person’s ability to
323
play would include the metabolic necessities and byproducts carried in the
324
blood itself: oxygen, glucose, and carbon dioxide are chief among them. In
325
the speciﬁc case of the muscles, their metabolic uptake changes circulating
326
levels of oxygen, glucose, and carbon dioxide, which are regulated resources
327
that must remain within viable ranges. Heart rate, blood pressure, and the
328
level of activation in both branches of the autonomic nervous are controlled
329
processes that the brain modulates in service to the maintenance or replen-
330
ishment of the regulated resources. Next, we focus on blood glucose as a
331
regulated resource, with glucagon as the controlled process enabling secre-
332
tion of glucose into the blood and insulin as the controlled process enabling
333
removal of glucose from the blood.
334
Emerging theoretical [56, 57] and experimental [58] evidence suggests
335
that blood glucose levels are not actively defended at a biologically hard-
336
coded set point any more than heart rate is. Instead, glucagon and insulin
337
activity balance each other’s eﬀects to bring the blood glucose to a point
338
within its settling range (a settling point) with glucose entering the blood
339
after the person ingests food and glucose then crossing from the blood into
340
other bodily tissues to support their function. Recent evidence suggests that
341
when glucagon stimulates insulin production in β-cells in the pancreas, it
342
acts to suppress overshoot of the blood glucose level [59]. This suggests that
343
uptake of glucose into the blood from ingested food could plausibly act as
344
the passive variable of a settling-point regulation model [60]. The rate of
345
glucose uptake into tissues from the blood (which leads to insulin secretion)
346
is plausibly a function of glucose availability in the blood.
347
Settling-point dynamics require either that a controlled process be regu-
348
lated to decline proportionally to the current level of the regulated resource,
349
or that outputs be regulated to increase proportionally to the current level
350
of the regulated resource. Speakman et al. [60] give the example of a water
351
reservoir, with water as the resource and outﬂow from the reservoir as the
352
controlled process. If the depth of the reservoir grows higher due to rain, so
353
will the volume of outﬂow. The depth of the reservoir stabilizes when the in-
354
coming rain and the outgoing outﬂow over a period of time equal each-other.
355
14

## Page 15

In the body, both of these forms of regulation can and do happen: they
356
are the job of the brain [61]. The brain may operate as an additional hi-
357
erarchical level of control, actively balancing and minimizing the necessary
358
metabolic control eﬀort by preemptively regulating intake and uptake of glu-
359
cose through behavior. Thus, uptake of glucose by the muscles during a game
360
of dodgeball results in a fall in blood glucose and a corresponding increase
361
in secretion of glucagon [62]. Glucagon acts to cause the release of glucose
362
into the blood (from liver cells). In the event of glucose overshoot (i.e., ex-
363
cess levels in blood), insulin will be secreted to restore blood glucose into
364
its settling range. The brain also registers a “cost” of the glucagon release
365
because it required energy expenditure (both in synthesis and secretion), an
366
expenditure that could instead have been spent on the dodgeball game, had
367
the glucose level been more actively maintained. The reverse can occur when
368
the blood contains a surfeit of glucose stock, which then must be taken up
369
into other tissues for storage or usage.
370
Mathematical modeling studies suggest that the inﬂection (operating)
371
points on the generalized sigmoidal curves (generalized capacity curves) for
372
glucagon and insulin can be found at 3.01 millimolar (mM) and 8.6 millimolar
373
(mM) respectively, quite close to the lower and upper limits of normal human
374
blood glucose [63]. Figure 3 shows plots of the resulting functions, which can
375
be interpreted as capacity curves. The inﬂection points are shown by the
376
diamond markers, and by deﬁnition, each inﬂection point is a local optimum
377
of regulatory responsiveness.
If glucagon and insulin have their greatest
378
responsiveness at the limits for hypoglycemia and hyperglycemia respectively,
379
then regulation of glucose by behavior will aim to avoid straining either of
380
the two hormones’ capacity curves, eﬀectively keeping blood glucose in the
381
normoglycemic range.
382
Evidence from existing studies [61, 64, 65] suggests that chemo-sensory
383
cells in the circumventricular organs and certain nuclei of the hypothalamus,
384
which detect glucose, may be well-described as predictively modeling such
385
generalized capacity curves. This kind of functionality may extend not only
386
to insulin and glucagon, but to other paired (tandem) controlled processes in
387
the endocrine system, such as leptin and ghrelin [64]. Aﬀerent hypothalamic
388
ﬁring can be interpreted as sending prediction errors to other parts of the
389
forebrain [66, 64] thereby signaling an unanticipated metabolic change, and
390
potentially updating the brain’s internal model as described by these capac-
391
ity curves. Each such capacity curve and the current point upon it could then
392
motivate some mode of behavior: a predictable mixture of glucagon, ghrelin,
393
15

## Page 16

0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Glucose (mM)
0
100
200
300
400
500
600
700
800
Controller hormone (pmol/l)
Response to glucose concentration
Glucagon
Insulin
Figure 3: Capacity curves for glucagon (blue) and insulin (orange) responses to glucose
levels in the blood, measured in millimolars. The diamond markers show the respective
operating points (3.01 mM for glucagon, 8.6 mM for insulin) of the curves, and the space
between those two markers denotes the potential settling range for blood glucose content.
Derived from K¨onig et al. [63].
and other similar signals could be well-described as motivating consumption
394
behaviors (e.g., a shift in autonomic activity towards greater relative sym-
395
pathetic nervous system activation, exploration of the environment, etc.),
396
while a predictable mixture of insulin, leptin, etc. could be well-described as
397
motivating satiety behaviors (e.g., a shift towards relatively greater parasym-
398
pathetic activity, reduced motor activity, etc.).
399
Similar paired controlled processes seem to appear in a variety of regula-
400
tory “modalities” throughout the body, ranging from autonomic activity on
401
the heart [45] to blood glucose [61] (as above) to adiposity [60] (in the form of
402
leptin and ghrelin). Evidence also suggests that the brain can combine these
403
signals when they operate in tandem to regulate common behaviors [67].
404
Allostasis may employ a generalized control motif of having paired periph-
405
eral controlled processes, which sometimes work together to drive regulatory
406
16

## Page 17

behavior in one direction (e.g., a reciprocal mode of sympathetic increase
407
and parasympathetic decrease which both drive the heart rate to increase),
408
but can also “antagonize” each other’s eﬀects (such as when both the sym-
409
pathetic and parasympathetic branches coactivate, producing a heart rate
410
that is the sum of these two countervailing forces, each driving the heart
411
rate in a diﬀerent direction). Interoceptive modeling in the brain also may
412
employ these motifs. Such general motifs in interoceptive processing could
413
provide a domain-general mechanism for quantifying regulatory imperatives
414
in interoceptive internal models. This may provide greater ﬂexibility in both
415
physiological regulation and behavior than a centrally enforced set point can
416
provide, as well as suﬀering less error against challenges in each direction
417
(see [56, 57]).
418
2.4. Viable ranges and capacities could obviate a modular “reward system”
419
Standard accounts of allostatic regulation describe it chieﬂy on the phys-
420
iological level of analysis, attributing allostatic control in the central nervous
421
system to reinforcement learning. As Sterling [21] writes,
422
The central representation of “reward” is a brief burst of spikes in
423
neurons of the ventral midbrain that release a pulse of dopamine
424
to the nucleus accumbens and prefrontal cortex. The precise cor-
425
respondence between a “feeling” and a speciﬁc neuro-transmitter
426
is diﬃcult to establish and is probably oversimpliﬁed, since many
427
chemicals change in concert. Yet, one imagines that the dopamine
428
pulse evokes momentary relief from ﬂagellating anxiety and a brief
429
sense of satisfaction/pleasure – at last, the carrot.
430
The picture of “rewards” painted here suggests a modular “reward center”
431
or “reward system” in the ventral midbrain, one whose specialized role is
432
to perform apples-to-oranges comparisons in service to allostasis. However,
433
insofar as the ventral midbrain would function as a “reward center”, the
434
“reward” signals sent to the rest of the brain would not carry contextual
435
information about the bodily needs to which they refer. More recent evidence
436
shows that there is no unique, localized “reward center” or “reward system”
437
in the brain: broad cortical and subcortical brain networks play various roles
438
in reward as a construct [68] or an abstract concept in experiments.
439
Since there is no single brain site that speciﬁcally encodes appetitive or
440
aversive reinforcement value, it is useful to reframe discrete “reward” and
441
“decision” systems as a domain-general allostatic control system. Abundant
442
17

## Page 18

empirical evidence supports such a reframing [69, 70], particularly analyses
443
of the default-mode network and the salience network and their subcortical
444
connections [19, 26]. Computationally, these networks could implement a
445
formal model similar to what we introduce later in this paper, or they could
446
translate interoceptive information into a teaching signal for a reinforcement
447
learning system, as in Keramati and Gutkin [71]. The domain-generality of
448
interoception provides further theoretical support for the idea that we do not
449
need “mental modules” or “faculty psychology concepts” to understand how
450
a brain works [72, 73].
451
If interoceptive processes operate to estimate parameters analogous to
452
operating points and tolerances, then those processes should be able to con-
453
vey suﬃcient information to the brain for purposes of regulating the body.
454
The ideas of Section 2.2 and Section 2.3 can be usefully combined here
455
when considering controlled processes that regulate the same underlying re-
456
source. From this perspective, interoceptive prediction errors, in the context
457
of decision-making experiments, can be interpreted as learning about “re-
458
wards” via “reward prediction errors”. Movement towards an operating point
459
then can be considered a “reward”, and movement away from an operating
460
point a “cost”. Each such movement can be weighted according to the same
461
capacity curve’s gain or inverse-tolerance; this would convey the (momentary,
462
estimated) relative “worth” of adapting to a load on one innervated organ
463
system versus another. Conceived of in a high-dimensional space, such move-
464
ments can be viewed as “towards” and “away from” trajectories of changing
465
operating points.
466
Within a view of brain function not based on a modular reward system,
467
the neurotransmitters produced by unmyelinated and lightly myelinated in-
468
teroceptive nerve ﬁbers (see Carvalho and Damasio [74]) could play a role in
469
signaling capacity curves. These neurotransmitters, which include dopamine
470
and serotonin, are commonly thought to act as teaching signals for action [75].
471
In support of this suggestion, dopaminergic neurons in the ventral tegmental
472
area in mice [76, 77, 78] have been modeled using a class of mathematical
473
functions that include our capacity curves.
474
A mathematically sound and biologically plausible account of allostatic
475
control does not require a modular or separate “reward system” in the cen-
476
tral nervous system. Rather, it simply requires a brain and a viscerosensory
477
peripheral nervous system to behave as if parameters for capacity curves (de-
478
scribing how adaptable any given state would be to unexpected disturbances)
479
were signaled alongside the location of current physiological states on the
480
18

## Page 19

corresponding capacity curves. Diﬀerent physiological needs (say, core body
481
temperature versus blood glucose levels) could then be added, subtracted,
482
compared, etc. by comparing the distance of the current state from the op-
483
erating point in any given dimension, scaled by the capacity curve’s gain.
484
Our formal model later will make this idea more precise, providing a way to
485
put numbers to such “distances” and “movements”.
486
2.5. Summary
487
This section outlined a proposal for how the nervous system could poten-
488
tially function to coordinate and control organ systems across timescales to
489
provide allostatic regulation of the body. Section 2.2 considered the move-
490
ment of physiological systems’ response curves (such as the example shown
491
in Figure 1) as signifying their capacity to adapt to challenge; the idea of
492
matching actual system loads to operating points (along the lines of Fig-
493
ure 2) provides a foundation for allostatic regulation. Section 2.3 extended
494
the idea of capacity curves to systems based on more behavioral, settling-
495
point regulation; in such systems the brain functions as the top level of
496
a hierarchical control scheme, regulating the lower-level controllers. In Sec-
497
tion 2.4 we then reasoned that movement toward or away from the responsive
498
range of a capacity curve can be treated as “reward” or “cost”, respectively,
499
and suggested that this could potentially obviate the need for a dedicated
500
neural circuit or module that speciﬁcally calculates the behavioral constructs
501
of “reward” and “cost”. Evidence from cognitive neuroscience supports the
502
view that the brain lacks such modules, suggesting that we may gain empiri-
503
cal and theoretical traction by investigating decision-making constructs from
504
an allostatic point of view. Section 3 will build on these ideas by introducing
505
control theory, and consider the use of control theory in physiological regu-
506
lation, motor control, and decision-making, as well as discuss the potential
507
for control theory to unify previously disparate views on bodily regulation.
508
Section 4 will build upon these foundations to propose a formalism for allo-
509
static decision making. Embodied decision making includes all three of the
510
forms of uncertainty to which allostatic regulation is subject: uncertainty
511
about what is physiologically eﬃcient, uncertainty about the consequences
512
of movements, and uncertainty about the external world.
513
19

## Page 20

3. Control theory: A unifying lens for physiology, motor control,
514
and decision making
515
Section 2 hypothesized that allostatic regulation can be understood in
516
terms of controlled processes’ responsiveness to perturbation. It introduced
517
capacity curves, responsive ranges, regulated resources, and controlled pro-
518
cesses as ways to describe aspects of physiological regulation; it also sketched
519
the functional form of a generative model that could infer capacity curves
520
as latent properties of related interoceptive variables. It then suggested that
521
moving actual physiological states towards the operating points of maximum
522
adaptability, with each movement weighted by the relative gain (inverse-
523
tolerance) of the response capacity, can formalize the functional dynamic of
524
allostatic regulation. However, interoception is perception of the innervated
525
body: it can include sensing allostatic responsiveness of present states of
526
the body, as achieved by past actions, but it cannot produce present and
527
future actions in and of itself. The latter is the role of visceromotor control
528
processes. To investigate how the brain accomplishes visceromotor control,
529
some additional theoretical tools are required.
530
This section introduces concepts from engineering control theory, and
531
then reviews its applications in the life sciences. These include physiology
532
(Section 3.1), skeletomotor movement (Section 3.2), and decision making
533
(Section 3.3). Section 3.4 will connect future interoceptive states to present
534
movements, illuminating what makes allostatic regulation more energy eﬃ-
535
cient than homeostatic regulation. The next section will build oﬀthe account
536
of control used in physiology to suggest how interoception supports allostasis.
537
3.1. Control theory for physiology: A reliable body built from unreliable parts
538
Broadly, control theory deals with driving a physical system towards a
539
desired trajectory, even when the system is built from unreliable or unpre-
540
dictable parts. Control theorists call the driven system the plant, and its
541
desired trajectory the reference trajectory8. Generally a plant must be made
542
to conform to its reference trajectory by a driving system called the controller.
543
In controls engineering, these systems are typically thought to be separate
544
8Generally there is assumed to be a collection of possible desirable trajectories, so
that a system can compensate for severe disturbances to its original trajectory by picking
another acceptable trajectory from the collection.
Theorists have labeled this quality
“meta-stability”.
20

## Page 21

Task instructions
State estimator
Controller
Plant
Reference
signals
State
estimates
Controls
Measurements
Predictions
Figure 4: Functional block diagram of a model-based control system. The “plant” (orange)
is the object or system whose motion or other behavior is controlled. The “controller”
(purple) sends signals (“controls”, solid black arrows) that change how the plant moves,
and signals the expected outcome (“predictions”, solid yellow arrow) to the “state estima-
tor” (yellow). The task behavior of the plant is prescribed to the controller by an engineer
or machine operator (transparent box), in the form of the reference signal (solid purple
arrow). Measurements of the plant output (dashed yellow arrow) feed back to the state
estimator to yield updated estimates (dashed purple arrow), which the controller compares
to the reference signal to adjust the controls.
physical entities with connections between them, and along these connections
545
the systems transmit signals to each other. The “reference signal” that spec-
546
iﬁes the reference trajectory goes into the controller, and signals that leave
547
the controller and enter the plant are called controls. Controls aﬀect the
548
state of the plant over time. The reference signal is thought to derive from a
549
source that is external to the system, such as an engineer or a machine oper-
550
ator. Figure 4 shows an example “block diagram” for an engineered control
551
system.
552
A controller functions to steer the plant along its reference trajectory,
553
adapting to external disturbances that would push the plant away from the
554
reference trajectory.
From the standpoint of a brain controlling a body,
555
“disturbances” might be thought of as uncontrolled changes in the workings
556
of the body’s internal systems. There is an important distinction between an
557
unpredictable event and a disturbance: unpredictable events can either push
558
a system away from its reference trajectory or towards it, but a disturbance,
559
which may or may not be surprising, is always an event that pushes the
560
system away from its reference trajectory.
Thus, a disturbance is always
561
relative to the reference trajectory.
562
21

## Page 22

Illustration by example
The dodgeball example illustrates the distinction between an unpre-
dicted event and a disturbance. If a player looks across the ﬁeld and
sees a ball heading straight for her, her brain knows and predicts (by
means of past experience) when and where the ball is likely to arrive.
If she sees another player throw the ball, it will not be surprising (i.e.,
unpredicted) when the ball heads her way and hits her body. It will,
nonetheless, be a disturbance; insofar as her brain estimated the move-
ment of the ball and prepared her body to dodge, if she was unable
to move fast enough, she deviated from her reference trajectory. By
the same token, if a ball hits her from behind as she is standing still,
her brain has made no estimate of its trajectory, nor has it prepared
her body to dodge, but the hit remains a disturbance. For the same
reason, if she positions herself in a way that enables her to catch, by
luck or accident, a ball thrown at her, she has followed her reference
trajectory, even though her brain will only register this after processing
the ensuing prediction errors.
563
The whole point of a control system is to adapt to disturbances, and a
564
system can attain much greater robustness and adaptability by using sensors
565
to measure the plant’s actual behavior over time. Control theorists call these
566
measurements the feedback for the controller, and the use of feedback to
567
adjust control outputs is called feedback control.
Physiologists recognize
568
feedback control as a ubiquitous feature of bodily function [30, 79], with
569
endocrine control of blood glucose being a well-studied example [56, 57].
570
Feedback control is essential because no controller is ever perfect: neither all
571
forms of noise nor all external disturbances can ever be fully accounted for.
572
If the feedback loop (seen in Figure 4 as the arrows ﬂowing from controller
573
to plant, plant to state estimator, and state estimator to controller) is cut,
574
the controller can no longer receive any information from the plant. The
575
control signals calculated under such circumstances are called open-loop or
576
feedforward controls, or even (somewhat idealistically) plans.
577
The concepts of control theory can illuminate the anatomy of the barore-
578
ﬂex, the example physiological system described above. For simplicity’s sake,
579
the baroreﬂex and its components are considered the system in question. Its
580
plant is the organs of the cardiovascular system as innervated by the auto-
581
nomic nervous system (ANS). Its controller is a comparator circuit in the
582
22

## Page 23

midbrain, speciﬁcally in the nucleus tractus solitarius (NTS) [80]. Its refer-
583
ence signal comes from two sources: over the short term, top-down signaling
584
from the cerebral cortex (which is outside the controller itself), and over the
585
long term, midbrain structures rostral to the NTS, based upon (as yet not
586
fully understood) endocrine signals [81]. These are compared to the actual
587
blood pressure measured by the carotid and aortic baroreceptors (feedback
588
state estimator). The baroreﬂex (the controller) adjusts cardiovascular vari-
589
ables to align the measured blood pressure (as sensed by the baroreceptors)
590
with the reference trajectory of operating points (as speciﬁed by short-term
591
signaling from the forebrain or longer-term endocrine signaling), by means
592
of the sympathetic and parasympathetic branches of the autonomic nervous
593
system (as control signals).
594
For a controller to perform well, it must contain some sort of copy or mir-
595
ror of the plant’s expected behavior, which is referred to as an internal model
596
[82, 83]. However, inaccuracies in the internal model limit controller perfor-
597
mance (as does an absence of feedback in open-loop control). Internal models
598
serve a dual purpose: to infer past trajectories 9 (including their control sig-
599
nals) on the basis of present or even counterfactual measurements (such as
600
the reference signal) and to estimate future states and measurements10 in the
601
plant on the basis of control signals. Figure 4 divides these two functions
602
into the components of a control system that they inform: the controller
603
(purple) infers controls from state estimates to track the reference signal11,
604
and the state estimator (yellow) predicts future measurements on the basis of
605
present control signals, reﬁning those state estimates using measurements12.
606
Together, internal models predict the future and infer the past in the plant
607
even when plant behavior is subject to process noise and measurements are
608
subject to measurement noise.
609
Internal models play an important and speciﬁc role in control theory [84,
610
85]. State estimation of future measurements based on present control signals
611
allows the diﬀerence between predicted and actual measurements, which is
612
called the prediction error, to be used to measure the accuracy and precision
613
of online control. The state estimator (yellow) can use prediction errors to
614
send updated state estimates (dashed purple arrow) back to the controller.
615
9As an inverse model
10As a forward model
11Inverse modeling
12Forward modeling
23

## Page 24

Comparing the updated state estimates to the reference signal then yields
616
a quantity called the control error, on the basis of which the controller can
617
reﬁne the control signals. The process of calculating prediction errors and
618
control errors online, and using them to improve control signals, is called
619
feedback control.
Model-based feedback control is widely used and well-
620
known for driving control error to zero over time (a property called stability),
621
particularly when prediction errors are also driven to zero by reﬁning the
622
internal model. This is a property that open-loop planning cannot enjoy,
623
since an open-loop control system does not measure the control error, which
624
amounts to (falsely) assuming it to be zero. An internal model alone only
625
suﬃces for open-loop, feedforward planning, while control requires feedback.
626
Controllers also can couple to each other hierarchically: a higher-level
627
controller can send a control signal to a lower-level controller, which functions
628
as the reference signal for that lower-level controller. In turn, the lower-level
629
controller may send a control error signal up to the higher-level controller.
630
The higher-level and lower-level controller also each may have their own
631
state estimators based on their own internal models. The next subsection
632
will address hierarchical control in human motor control.
633
3.2. Moving the body: The referent control hypothesis
634
The referent control hypothesis [86, 87] describes the skeletomotor system
635
in terms of a hierarchy of controllers, with higher-level controllers in the brain
636
prescribing reference trajectories to the lower-level reﬂexes in the spinal cord.
637
These reﬂexes then compare the actual length of the muscle, as signaled by
638
aﬀerent proprioceptor neurons, to the reference length sent down by the
639
brain, and contracts the muscle to bring the two into agreement [88, 89].
640
Eﬀectively, higher level controllers tell lower ones what trajectory to visit,
641
and the lower ones ﬁgure out how to track it successfully, a phenomenon
642
beginning to be considered in engineered (i.e., non-biological) control systems
643
[90].
644
Cortical regions involved in skeletomotor control (e.g., primary motor
645
cortex, premotor cortices, etc.) also send a copy of the downward-ﬂowing
646
reference signals to somatosensory cortices (called an eﬀerent copy), thereby
647
providing prior predictions to somatosensory regions. These “prior” signals
648
literally change the ﬁring of neurons in somatosensory cortices, preparing
649
them to receive incoming signals from the world based on upcoming skeleto-
650
motor movements. This dynamic takes place across all levels of the neural
651
hierarchy, allowing the nervous system to use somatosensory prediction errors
652
24

## Page 25

as feedback to conﬁrm or correct movement performance; it also allows the
653
nervous system to distinguish reaﬀerent (self-caused) from exaﬀerent (exter-
654
nally caused) sensory signals 13. Through this lens, the brain is considered to
655
act as both a controller (in its visceromotor and skeletomotor functions) and
656
a corresponding state estimator (in its perceptual and simulation functions).
657
Since under the referent control hypothesis, skeletomotor “commands” take
658
the form of descending signals specifying desired lengths and tensions for
659
proprioceptive measurements, the brain’s state estimation machinery in sen-
660
sory areas therefore can simulate the somatosensory consequences of those
661
descending control signals.
662
The brain is hypothesized to exploit its internal model of both the body
663
and the local external environment to predictively construct populations of
664
reference trajectories as embodied simulations [14]. These simulated popula-
665
tions of referent trajectories can also be thought of as action concepts [92, 93]
666
(for similar ideas see also Wolpert et al. [94] and Hickok [95]). In the brain,
667
motor areas are hypothesized to implement feedforward control with action
668
concepts by decompressing low-dimensional referent trajectories from higher
669
in the neural hierarchy into higher-dimensional referent trajectories lower in
670
the neural hierarchy 14. Decompressive prediction by the brain eventually
671
produces referent coordinates in the highest-dimensional, most redundant
672
system of coordinates: references for individual peripheral stretch reﬂexes
673
[86]. Each such stretch reﬂex circuit compares the ascending stimulus from
674
its proprioceptor neuron to its centrally commanded reference, and activates
675
its motoneuron to suppress the diﬀerence between the two. The motor sys-
676
tem thus can be imagined as a hierarchy of controllers, with higher-level
677
controllers specifying the reference signals for lower-level controllers as their
678
output control signals. In addition to converting signals from the concep-
679
tual reference frame of the behavioral task to the concrete reference frames
680
of individual limbs and muscles, this hierarchical structure ﬁnesses neural
681
signaling delays to provide fast, accurate control [98].
682
Figure 5 shows an elegant “outside-in” view15 of the motor control prob-
683
lem, imagined along these lines. Here, an experimenter directs a participant
684
to perform a task, who constructs an action concept from the instructions.
685
13See Straka et al. [91] for a thorough review.
14A ﬁnding discussed commonly in the predictive processing [96] and neuro-robotics [97]
literatures.
15Language taken from Buzs´aki [99].
25

## Page 26

This action concept seeds the construction of sensorimotor prediction popula-
686
tions in the skeletomotor decision controller. The skeletomotor controller fur-
687
ther unpacks the action concept into an actual body posture and its attendant
688
reference coordinates for muscles, as well as predictions for the somatosen-
689
sory state estimator. The movements created by the reference coordinates
690
are themselves are stabilized by fast proprioceptive feedback at the level of
691
the individual stretch reﬂexes in the spinal cord. The hypothesis expressed
692
by the ﬁgure assumes that all systems in the body, both somatomotor and
693
visceromotor pathways, serve an externally driven behavioral task.
694
However, the structure of a motor-control experiment has only limited
695
overlap with the actual structure of motor control as it unfolds in the nat-
696
ural world. An experiment on reaching behaviors involves an experimenter
697
prescribing the reaching task to their participants.
A participant’s brain
698
does not function speciﬁcally to follow instructions from an experimenter,
699
but rather to regulate their own body. The actual organization of the central
700
nervous system accords better with an “inside-out” view16 of motor function:
701
movement of the body (the somatomotor pathways) serves regulation of the
702
body. For example, in a game of dodgeball, if you unexpectedly step hard
703
on a sharp rock, you (usually) do not purposely impale yourself to stabilize
704
your posture. Rather, you recoil in pain, and the unplanned disturbance of
705
any tissue damage requires you to make a decision about what to do next:
706
excuse yourself to nurse your foot, or play through the pain.
707
Terminology
The terms for directions of neural signaling, depending on the implied
origin of the signal, are eﬀerent, aﬀerent, and reaﬀerent. Motor neu-
roscientists refer to eﬀerent signals (ﬂowing from somatomotor cortex
down to somatosensory areas, the midbrain, and the peripheral ner-
vous system) as feedforward signals. They then refer to aﬀerent sig-
nals, particularly reaﬀerent somatosensory signals, as feedback signals.
Since the usage from motor neuroscience agrees with that from control
theory, this paper follows that usage.
708
16Language again taken from Buzs´aki [99].
26

## Page 27

Task instructions
Somatosensory state
estimator
Skeletomotor
decision controller
Distal physiology,
external world
Somatomotor reflex
controllers
Sensory surfaces
Reference
signals
Predictions
State
estimates
Prediction
errors
Controls
Measurements
Figure 5: Functional block diagram for an experimental psychologist’s task-oriented view
of motor control. The diagram shows a formal logical structure here, at a conceptual
level; the boxes and arrows do not map onto the anatomy of the brain or nervous system.
In contrast to Figure 4, this diagram diﬀerentiates between skeletomotor (brain) and
peripheral (stretch reﬂex) controllers and between sensory state estimators (brain) and
peripheral sense organs (sensory surfaces). The diagram shows an engineering perspective
on a psychology experiment, in which the experimenter prescribes a task or behavior to
participants, and a participant’s brain then acts as control system to achieve the prescribed
behavior. Systems that maintain the body therefore serve systems that move the body,
which in turn serve a prescribed behavior.
3.3. Making decisions: constructing future reference trajectories
709
So far control theory has been presented as it applies to physiology and
710
motor neuroscience. These control mechanisms have largely been local, in the
711
sense that they only drive neural outputs to impact a small, narrow domain:
712
blood vessels and baroreceptors modulating autonomic outﬂow to reduce the
713
heart rate; proprioceptors in individual muscle spindles driving the stretch
714
reﬂex. In the stretch reﬂex, the reference is set by top-down signaling from
715
the brain as part of voluntary movement, and therefore varies widely. The
716
baroreﬂex displays a similar structure, receiving parameters for its capacity
717
curve via central command.
718
Reactive control requires reference signals before physiological needs are
719
fully known.
In contrast, the brain controls the body predictively, both
720
viscerally and through overt somatomotor behavior. Predictive neural control
721
of the viscera must take into account biological processes that change the
722
body (such as those occurring with development) and cyclical routines such
723
as the wake-sleep cycle. The brain also must coordinate across a variety of
724
27

## Page 28

physiological demands in the moment, each with its own capacity curve that
725
may change over time. At the same time, the brain is subject to uncertainty
726
from both sensory/measurement noise and process noise in the innervated
727
tissues. Decision making in the brain must therefore operate according to
728
control principles that take into account competing demands over time.
729
A control theory formulation meeting these criteria is stochastic optimal
730
control (SOC). Stochastic optimal control uses probability distributions over
731
states x to model the eﬀects of both process noise and measurement noise.
732
The goal then is to optimize the probabilistic expectation of an objective
733
function J summed over the indeﬁnite future. This expectation of a sum,
734
accounting for both uncertainty and time, is called the value function, and
735
is deﬁned recursively by the Bellman equation. A control strategy is optimal
736
when it maximizes the value function. Since objective functions include terms
737
that quantify the relative tolerance for regulatory error, it supports a wide
738
variety of approximate solution methods to ﬁnd “good enough” controls,
739
which drive the plant close to its reference trajectory even when noise and
740
disturbances prevent exact reference tracking.
741
Objective functions generalize the simple comparators often used in clas-
742
sical control; they compare a reference state with an actual state to generate
743
a real number as output. Generally the output value should be monotonically
744
related to the degree of agreement or disagreement between the reference and
745
the actual state. Objective functions with a ﬁxed notional reference state and
746
a ﬁxed tolerance for deviation from that state can model ﬁxed physiological
747
set-points and tolerances, like those found in homeostatic theories of regula-
748
tion.
749
28

## Page 29

Terminology
Predictive homeostasis is the hypothesized mode of regulation in which
anticipatory decision-making mechanisms maintain regulated resources
at ﬁxed set-points with ﬁxed tolerances. Neurally, a homeostatic regu-
lator would consist of a comparator circuit without an incoming signal
modulating its reference. Since most existing computational models
of visceromotor control and interoception (e.g., [28, 100]) fall into this
camp, we consider them to model allostasis as predictive homeostasis,
designed for settings in which long-run set-points and tolerances deﬁne
the chief control mechanism. This family of models includes certain ac-
tive inference approaches [42, 101, 102] and homeostatic reinforcement
learning [71].
Sometimes in stochastic optimal control, the objective function is not
known a priori, and must be learned from samples. This special case
is called reinforcement learning (abbreviated as RL). Neuroscientists
have studied reinforcement learning [103] as a model of how the brain
might make decisions over time. Modeling midbrain phasic dopamine
signaling with RL has led to a popular approach in computational
neuroscience (the reward prediction error hypothesis [104, 105]), and
continues to yield novel ﬁndings today [106]. Notably, these successes
rely on a speciﬁc way to approximate the value function for behavior
over time by comparing predictions generated in the brain to the actual
sensory eﬀects of behavior.
750
Stochastic optimal control, at ﬁrst glance, might seem unnecessarily com-
751
plex. Taking an expectation of a sum over time seems almost repetitive: why
752
should the brain not just wait until it arrives to a future bodily state, and
753
then compare it to the corresponding reference using the objective function?
754
This is, after all, precisely how reactive control mechanisms work. What
755
problem is allostatic decision-making in the brain solving that a homeostatic
756
reﬂex in the body cannot? Reﬂexive, reactive control under uncertainty car-
757
ries a hidden assumption: that uncertainty in the moment is equivalent to
758
uncertainty over time, and thus if control mechanisms can compensate for er-
759
rors in the moment, they can compensate for all errors in the future. When
760
that assumption holds, predictive and reactive control will be equivalent.
761
When that assumption does not hold, stochastic optimal control can yield
762
vastly better regulation than reactive control.
763
29

## Page 30

That assumption is called ergodicity, and it amounts (very roughly) to
764
modeling time as having no eﬀect on probability distributions. B.1 discusses
765
ergodicity in detail, including its implications for experimental design.
B.2
766
also discusses a paradigm for studying the brain as a whole that does assume
767
ergodicity, allowing it to bridge perceptual processing with decision making
768
and motor control. The following material places more emphasis on situations
769
that are not ergodic, which include those with periodic structure, or with
770
irreversible changes over time. Real life is ﬁlled with non-ergodic situations
771
in which one must make decisions: the cycles of day and night (and circadian
772
rhythms tracking them) are non-ergodic; processes of development (from
773
childhood to adulthood) are non-ergodic; events like injury and death are
774
non-ergodic.
The brain accounts for these non-ergodic realities of life in
775
decision-making processes [107].
776
One ﬁnal alternative way to think of SOC is in terms of what a controller
777
needs to model, and which signals into a controller may be subject to noise or
778
disturbance. In a typical control problem, the control engineer “trusts” that
779
she can provide an exact reference signal, while building the controller to be
780
robust to noise and disturbances in the plant. In SOC and RL, the control
781
engineer may not be able to specify the reference signal exactly, but she
782
can provide the controller with encouragement (rewards) or discouragement
783
(costs) for following observed trajectories. “Rewards” thus count as evidence
784
in favor of the plant’s recent behavior following the reference trajectory, while
785
“costs” count as evidence for behavior deviating from the reference trajectory
786
[108]. This implies that an optimal controller, viewed from the perspective of
787
Figure 4 or Figure 5, has two sources of uncertainty that require two separate
788
state-estimation processes: one for the state of the plant, and another for the
789
reference signal. The next subsection will describe how interoception works
790
alongside somatosensory perception to reduce both of these uncertainties.
791
3.4. Allostatic control: Motivating movements with an interoceptive model
792
The brain allostatically regulates the body.
Accordingly, there ought
793
to be a description of the brain in terms analogous to inferring capacity
794
curves; these can be transformed into objective functions and projected into
795
the future to construct a value function. This value function would allow the
796
brain to take account of the future when deciding what to do now. When the
797
value function successfully predicted instantaneous allostatic capacity curves,
798
it would seem as if the future body prescribed a reference trajectory to the
799
present brain. Since moving the body would predictably change allostatic
800
30

## Page 31

Visceral, somatic
reflex controllers
Skeletomotor
decision controller
Somatosensory,
exteroceptive state
estimators
Sensory surfaces
Distal physiology,
external world
Visceromotor decision
controller
Interoceptive state
estimator
Reference
signals
Predictions
State
estimates
Prediction
errors
Controls
Measurements
Allostatic capacity
estimator
Figure 6: Functional block diagram for a control-theoretic view of allostasis. In contrast
to Figure 5, this diagram shows a closed-loop control system design for autonomous regu-
lation of the body. An experimenter’s desired “task behavior” is replaced by the allostatic
capacity estimator, which sends predictions of capacity curves to the interoceptive state
estimator and receives prediction errors with which to update its estimates. The updated
estimates are issued as a reference signal to the visceromotor controller. This diagram
shows a formal logical structure, at a conceptual level; the hypothesis depicted is con-
strained by the inferred anatomical structures in Barrett [15] but the boxes and arrows do
not map one-to-one onto the anatomy of the brain or nervous system [109].
capacities (i.e., operating points and tolerances) in the future, a “circular
801
causation” of self-organization and autonomy would emerge.
802
Figure 6 diagrams allostatic regulation using the language of control the-
803
ory. This ﬁgure employs the same visual vocabulary of plants (orange), con-
804
trollers (purple), internal models (yellow), feedforward signals (solid arrows),
805
and feedback signals (dashed arrows) as the earlier Figures 4 and 5. Systems
806
that move the body are hypothesized to be in the service of systems that
807
maintain the body (i.e., movement is in service of allostasis).
808
Allostatic regulation contains homeostatic regulation as a special case.
809
Allostasis consists of regulating a system’s state to track a reference trajec-
810
tory, one which fully allows for system states to change over time. Home-
811
ostasis consists of regulating a system’s state towards reference points, inde-
812
pendent of time. Thus, an allostatic controller can implement homeostatic
813
control by prescribing a reference trajectory as a single, unchanging point,
814
while a homeostatic controller cannot implement allostatic control. This is
815
because homeostasis does not really deal with context. The allostatic trajec-
816
31

## Page 32

tory approach allows for the possibility that past behaviors aﬀect the present
817
state and reference. It allows the eﬀect of past perturbations or interoceptive
818
conditions to inﬂuence what happens next.
819
Illustration by example
A return to the dodgeball example will ground these ideas. During a
game of dodgeball, muscles will demand greater amounts of oxygen and
glucose than they had needed during rest. Successfully throwing the
ball at an opposing player will require mobilizing both the skeletomo-
tor musculature (“soma”, plant) as well as the internal bodily systems
such as the cardiovascular system (“viscera”, plant) across a timescale
of tens of seconds to minutes via the visceromotor and somatomotor
controllers (purple). We hypothesize that a functional equivalent to
an allostatic capacity estimator (yellow) anticipates the need, altering
the reference trajectory conveyed as a prediction to the visceromotor
controller (purple). The visceromotor controller must then mobilize
the cardiovascular system to supply those metabolic necessities via the
blood. In this instance, among other adjustments, the visceromotor
controller shifts and ﬂattens the baroreﬂex’s capacity curve [110], al-
lowing both vasoconstriction and an increased heart rate to work in
tandem to supply more blood ﬂow to the muscles.
820
Translating the example into the language of Figure 6, the allostatic ca-
821
pacity estimator (yellow) signals the anticipated demand as a reference tra-
822
jectory (solid purple arrow) to the visceromotor decision controller.
The
823
visceromotor controller decompresses this low-dimensional reference trajec-
824
tory into higher-dimensional reference trajectories (solid purple arrows) for
825
the skeletomotor decision controller (purple) and peripheral reﬂex controllers
826
(purple). Simultaneously, the visceromotor decision controller sends eﬀerent
827
copies (downward solid yellow arrows) to the viscerosensory (“interoceptive”)
828
and somatosensory exteroceptive state estimators (yellow) to generate sen-
829
sory predictions (e.g., predict that the heart rate will be close to the ref-
830
erence). The skeletomotor controller decompresses its own reference trajec-
831
tory into even higher-dimensional reference trajectories (solid purple arrow)
832
for peripheral reﬂex controllers (purple); these convey motor signals about
833
where your hands and feet should be, how bent your knees should be, etc.
834
The skeletomotor controller also emits eﬀerent copies to the somatosensory
835
model, which generates sensory predictions regarding the sense data coming
836
32

## Page 33

from sensory surfaces: the strain of bending the knees, the thump of the heart
837
against the chest, and so on. Finally, the local reﬂex controllers enact motor
838
controls (solid black arrow) that move the body. Basing sensory predictions
839
on the eﬀerence copies enables the resultant measurements at the sensory
840
surfaces (dotted yellow arrow) to generate sensory prediction errors (dotted
841
yellow arrows), which serve as feedback on the timescale of tens or hundreds
842
of milliseconds. This feedback ﬂows through the state estimators to update
843
their state estimates, and these estimates are then signalled to controllers as
844
control feedback. At the far end, updates to interoceptive state estimates
845
generate prediction errors that update the estimated allostatic capacities,
846
thus closing the loop.
847
3.5. Summary
848
This section discussed three applications of control theory to studying
849
the body and brain. Section 3.1 described control theory as a whole and
850
discussed its applications in physiology, providing an example of a control
851
system in Figure 4. Section 3.2 then discussed the study of voluntary motor
852
control in the nervous system.
The construct of reference trajectories in
853
control theory ﬁnds a close analogue in the referent control hypothesis of
854
somatomotor control, and its application in Figure 5 shows an engineer’s view
855
of motor control. Section 3.3 discussed the necessity for allostatic decision-
856
making in the brain to take account of changing bodily conditions over time,
857
constructing references based on physiological capacity curves.
The next
858
section will apply the concepts from this section to describe a formal model
859
of allostatic regulation.
860
Before diving into formal modeling details below, it might be helpful to
861
compare and contrast the approach here with a prominent modeling frame-
862
work: active inference [111, 112]. Like many active inference models, the
863
formal model below takes the form of information-theoretic model-predictive
864
control (similar to work such as Williams et al. [113] and Nasiriany et al. [114]
865
in engineering) with a hierarchically-deﬁned objective (similar to Smith et al.
866
[115], Pezzulo et al. [101]). Insofar as such eﬀorts can be considered “active
867
inference”, the formal model outlined in the next section is also an active
868
inference model. Unlike most active inference models in the literature, how-
869
ever (with the exception of Millidge [116]), the material below considers an
870
indeﬁnite-time or “inﬁnite horizon” control setting. Insofar as the research
871
community prefers for the term “active inference” to refer speciﬁcally to
872
33

## Page 34

formal models derived from the free energy principle (see
B.2 and Kirch-
873
hoﬀet al. [117]), with its ergodic assumptions and its unique expected free
874
energy objective, the formal model below is distinct from these traditional
875
active inference models.
876
34

## Page 35

4. Allostasis as trajectory-tracking stochastic optimal control
877
The previous section overviewed and applied control theory to study phys-
878
iological reﬂexes, voluntary motor movements, and decision making in the
879
brain. The previous section described stochastic optimal control (SOC) the-
880
ory as a mathematical formalism capable of ﬂexibly modeling decision making
881
under uncertainty. This section will describe our formal model of allostatic
882
decision making: the Allostatic Path-Integral Control (APIC) model. APIC
883
has a simple idea at its core: just as perceptual concepts serve as internal
884
models of the body’s sensory surfaces [15, 92, 14], action concepts also serve
885
as internal models of potential behaviors and their predicted outcomes. The
886
brain reﬁnes and selects sensory predictions derived from a concept based on
887
their ﬁt to past and present sensory evidence; we suggest that it likewise re-
888
ﬁnes and selects the motoric reference conﬁgurations derived from an action
889
concept based on their present and future allostatic value.
890
Section 4.1 derives an SOC objective function from the mathematical
891
form by which Section 2.2 represented capacity curves. Section 4.2 marshals
892
behavioral and ecological evidence of how animals balance and meet their
893
needs over time into a long-run mathematical form. Section 4.3 then sketches
894
a formal model of how action concepts ﬁt into SOC. Section 4.4 describes
895
how to exploit action concepts optimally in feedback control. These last two
896
subsections include the motivations for particular modeling choices.
897
4.1. Transforming capacity curves into objective functions
898
Section 3 pointed out that allostatic control poses a decision-making prob-
899
lem: the brain must predict the body’s future needs in the form of a reference
900
trajectory or value function, and move to satisfy those needs before they be-
901
come acute. This subsection presents a mathematical treatment of capacity
902
curves as objective functions. The resulting objective functions have maxima
903
at the operating points, and have slopes away from the maxima correspond-
904
ing to tolerances for error. Since this derivation of objective functions applies
905
to arbitrary capacity curves, it can be applied to model a variety of intero-
906
ceptive modalities.
907
Since any given capacity curve (such as the one in Figure 1 above) reaches
908
a maximum value on the vertical axis, it can be divided by its maximum Y-
909
value to “normalize” it to range between zero and one. Once normalized in
910
this way, it can be interpreted as a cumulative distribution function (CDF)
911
from probability theory. This is in fact precisely what Srinivasan et al. [118]
912
35

## Page 36

0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
0.0000
0.0025
0.0050
0.0075
0.0100
0.0125
0.0150
Probability density
Baroreflex response PDF
Implied PDF
Figure 7: The probability density function (PDF) corresponding to the capacity curve
shown in Figure 1, with the tick-marks delineating threshold (left) and saturation (right)
values. Probability density here corresponds to responsiveness to perturbation, not to an
empirical frequency of events.
did to interpret the ﬁring of retinal neurons in ﬂies as a form of predictive
913
coding (for an excellent example, see their Figure 1). The derivative (instan-
914
taneous slope) of a CDF yields a probability density function (PDF). This
915
is the more familiar way of representing a probability distribution, where
916
height on the vertical axis corresponds to likelihood, but for a PDF derived
917
from a capacity curve, it represents relative responsiveness to perturbation.
918
We will call such a distribution a reference distribution.
919
Figure 7 therefore shows the result of normalizing and diﬀerentiating the
920
capacity curve in Figure 2 to obtain its corresponding PDF. The density func-
921
tion’s graph clearly shows that the baroreﬂex’s capacity to adapt to changes
922
in mean arterial pressure (MAP) degrades the further MAP moves from the
923
peak at 100 mmHg. The rate at which it degrades, and the response elicited,
924
is governed by the baroreﬂex gain. The gain of a capacity curve thereby
925
deﬁnes the relative importance of deviations from the operating point, and
926
36

## Page 37

0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
−9
−8
−7
−6
−5
−4
Log-Density
Baroreflex responsiveness
Implied objective
Figure 8: Logarithm of the probability density shown in Figure 7, with the operating point
shown as a diamond marker and tick-marks delineating threshold (left) and saturation
(right) values. Probability density here corresponds to responsiveness to perturbation.
thus corresponds neatly to precision in predictive coding. The greater the
927
baroreﬂex gain, the more sharply curved the PDF around its operating point,
928
and the greater the response mobilized by any deviation from the operating
929
point.
930
Section 2.3 described how the capacity curves in settling-point physiolog-
931
ical controllers will often have inﬂection points that lie somewhere other than
932
the center, thus being horizontally asymmetrical. This property translates
933
neatly to probability densities: PDF’s need not be horizontally symmetri-
934
cal either. Bodily responses such as inﬂammation or nociception could have
935
highly asymmetrical capacity curves, with the operating point even poten-
936
tially being located near a zero value of the PDF.
937
For analytical convenience, we take the practice from Todorov [119] of
938
using a log-density (the logarithm of a PDF) as an objective function, rather
939
than the PDF itself. The operating point then continues to appear as a lo-
940
cal maximum, while the gain determines the cost of movement away from
941
37

## Page 38

the operating point, or the value of movement towards it. Figure 8 shows
942
the objective function (log-density) corresponding to the original baroreﬂex
943
capacity curve, and the formal model below will use such log-densities as
944
objective functions for optimal control. Figure 9 further clariﬁes the rela-
945
tionship between the various forms of capacity curve by showing all three
946
alongside each-other. Assuming that the brain’s internal model takes the
947
form of a generative model (here with discrete time), the internal states of
948
this generative model can be numbered as xt for natural numbers (that is,
949
discrete counting numbers) t ∈N, with some number L of levels of model
950
hierarchy. We will later deﬁne a speciﬁc graphical model that suits these
951
notations.
952
We deﬁne the PDF corresponding to a physiological capacity curve as
953
the reference distribution for the value on the horizontal axis of the PDF.
954
These reference distributions have parameters, which we name ρ(0:L−1)
t
, and
955
p(xt; ρ(0:L−1)
t
) denotes their PDF’s. log p(xt; ρ(0:L−1)
t
) will denote the corre-
956
sponding log-density objectives.
957
Our allostatic decision-making model focuses on optimizing a construct
958
called the instantaneous capture rate (given informally in Equation 5), which
959
we write as J(xt, xt−1). Since the model here works with discrete time steps,
960
the instantaneous capture rate is deﬁned as a function of the transition be-
961
tween one time-step and another. The instantaneous capture rate consists of
962
a rate of resource intake minus a rate of eﬀort expenditure. We suggest that
963
we can identify the instantaneous capture rate with a rate of movement along
964
capacity curves, which we will write mathematically below in Equation 6.
965
J(xt, xt−1) = Intake(xt, xt−1) −Eﬀort(xt, xt−1).
(5)
The single-step capture rate is formalized as
966
J(xt, xt−1) = log p(xt; ρ(0:L−1)
t
) −log p(xt−1; ρ(0:L−1)
t−1
).
(6)
Equation 6 shows the diﬀerence between the log-density objective across two
967
consecutive time steps. Since the reference distributions deﬁning the log-
968
density terms (at the lowest level, ρ(0)
t ) correspond to physiological capacity
969
curves, movement towards an operating point will contribute positively to
970
this equation, while movement away from an operating point will contribute
971
negatively. Increases in responsiveness of controlled processes that handle
972
38

## Page 39

0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
0
25
50
75
100
125
150
175
200
Baroreflex Activation (% of Baseline)
Baroreflex afferent response curve
(a) The baroreﬂex capacity curve
0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
0.0000
0.0025
0.0050
0.0075
0.0100
0.0125
0.0150
Probability density
Baroreflex response PDF
Implied PDF
(b) Probability density implied by the baroreﬂex ca-
pacity curve
0
25
50
75
100
125
150
175
200
Mean Arterial Pressure (mmHg)
−9
−8
−7
−6
−5
−4
Log-Density
Baroreflex responsiveness
Implied objective
(c) Logarithm of the probability density implied by
the baroreﬂex capacity curve
Figure 9: The complete set of functions employed to model the baroreﬂex response. The
second comes from taking the derivative of the ﬁrst and normalizing it, and the third
comes from taking the logarithm of the second.
39

## Page 40

metabolic inﬂow (such as glucagon) can be interpreted as “intake”, while de-
973
creases in responsiveness of controlled process that handle metabolic outﬂow
974
(such as insulin) can be interpreted as “eﬀort”.
975
Section 4.2 below will present evidence for how the instantaneous capture
976
rate is aggregated over time in foraging behaviors, particularly in feeding
977
behaviors and the energetic eﬀorts undertaken to enact them.
978
4.2. Optimal foraging theory suggests a functional form for allostatic control
979
Mathematically, combining momentary reference signals into a value func-
980
tion requires ﬁrst writing those reference signals as objective functions, and
981
then combining them into a long-run functional form. The subsection above
982
derived a form of objective function that expresses movement towards and
983
away from the operating point of a capacity curve. This subsection will iden-
984
tify a long-run functional form for allostatic decision-making that is based
985
upon experimental ﬁndings.
986
Neural and ecological evidence supports the hypothesis that animals’ in-
987
take and outﬂow optimize a long-run functional form called the global capture
988
rate [120, 121]. Ecologists such as Stephens and Krebs [120] deﬁne the global
989
capture rate ¯J as the sum of all metabolic intake minus all eﬀort expended,
990
over the total time devoted to a behavior. Meanwhile, neuroscientists have
991
used the global capture rate to help relate dopaminergic neuronal signaling
992
[122] and animal behavior [123] to the discounting of rewards in decision-
993
making tasks.
994
This formalism assumes a given behavior has a ﬁnite length in time of T,
and that all intakes and eﬀorts are zero at time t = 0. The global capture
rate is then written
¯J(x1:T) =
PT
t=1 J(xt, xt−1)
T
.
(7)
The global capture rate is thus the average over time of the individual “intake
995
minus eﬀort” instantaneous capture rates of Equation 6 [124].
Since the
996
global capture rate is deﬁned by dividing by time, it exists for any length of
997
time, long or short. In the real world, intakes or rewards often only accrue
998
at the conclusion of a behavioral episode, while eﬀorts or costs necessarily
999
accrue throughout the behavior as energy is spent.
Averaging over time
1000
treats rewards and costs equally whenever they occur during a behavioral
1001
episode. The global capture rate helps make behaviors commensurable, even
1002
40

## Page 41

when they take diﬀerent lengths of time or accumulate rewards at diﬀerent
1003
points in time.
1004
Deﬁning the global capture rate with respect to an internal model p(x1:T |
1005
T) entails generating trajectories of length T, conditioned upon an initial
1006
state x0 as context,
1007
˜J(x0) = lim
T→∞Ep(x1:T |x0)
"
1
T
T
X
t=1
J(xt, xt−1)
#
.
(8)
This is an indeﬁnite-time form of the global capture rate that generalizes
1008
Equation 7 from settings with a known beginning and end to arbitrarily long
1009
time scales.
1010
4.3. Feedforward control with generative action concepts
1011
This subsection will consider a formal model in discrete time, with ar-
1012
bitrary state-spaces and sensory observations. Speciﬁcally, we write sensory
1013
observations as indexed by discrete timesteps, t in ot, and do similarly for
1014
other variables. The formal model here incorporates the hypothesis that the
1015
brain’s internal model stretches across a hierarchy of time-scales [125]. How-
1016
ever, we restrict our description to L = 4 hierarchical “levels” (matching the
1017
sensory surfaces, somatosensory and exteroceptive state estimators, intero-
1018
ceptive state estimators, and allostatic capacity estimators in Figure 6). We
1019
do not hypothesize a one-to-one mapping between functional structure and
1020
neuroanatomy, and so the structure we have given here may not match neu-
1021
roanatomy – but, the graphical model is formulated with an eye to keeping
1022
it consistent with the biological details of allostasis. We consider it a ﬁrst
1023
attempt to build a functionally coherent model that can then be critiqued
1024
and reﬁned to match anatomical and empirical evidence.
1025
The complete state of the generative model at a speciﬁc timestep t is
1026
written symbolically as
1027
xt = (ot, s(1:L)
t
, at, ρ(0:L−1)
t
),
(9)
under the assumption that outcomes ot are observed, latent states s(1:L)
t
track
1028
the unobservable state of the body, and ρ(0:L−1)
t
parameterize reference dis-
1029
tributions used below in Equation 6. ρ(0)
t
(as above) parameterizes a ref-
1030
erence distribution for ot, and at models the closed-loop control action of
1031
41

## Page 42

motor reﬂexes; ρ(1:L−1)
t
parameterize reference distributions for s(1:L)
t
respec-
1032
tively. s(L)
t
, as the highest level latent state, has no reference distribution.
1033
The factorization of control into hierarchical levels ρ(0:L−1)
t
is based upon the
1034
referent-conﬁguration control scheme from Section 3.2, so as to match as
1035
closely as possible what is known about somatomotor control.
1036
A behavioral trajectory is written as contextualized by (conditioned upon)
1037
an initial state x0. This initial state corresponds to the beginning of a behav-
1038
ioral episode, within which interoceptive outcomes will be considered com-
1039
mensurable. The following states from time 1 until time T, sampled from a
1040
generative model pθ with parameters θ, are then written as
1041
x1:T ∼pθ(x1:T | x0),
(10)
¯J ≈1
T
T
X
t=1
J(xt, xt−1),
(11)
along with the corresponding approximate global capture rate. The internal
1042
model simulates a population of potential behavioral trajectories x1:T, and
1043
uses them to estimate the global capture rate ¯J for the simulated behavior.
1044
This quantity will play a role in the feedback control formalism described
1045
later. Figure 10 summarizes the proposed model structure as a probabilistic
1046
graphical model17, with L = 4 for purposes of exposition.
1047
Table 1 summarizes the key notations, including the random-variable
1048
names and time indices. C.1 speciﬁes the various distributions for our graph-
1049
ical model and control problem in detail.
1050
We do not claim that our graphical model accurately captures the anatomy
1051
of the brain (or the function of the entire brain). It captures reference-based
1052
sensorimotor control across a hierarchy of timescales, a single feature shared
1053
with the brain [125]. There can be no one-to-one mapping between computa-
1054
tional theories and neuroanatomical ﬁndings [127, 128]. We instead account
1055
here for what we already know about the brain that goes into our model, with-
1056
out assuming any one-to-one mapping of brain structure and function. In the
1057
actual brain, the hierarchy of timescales is also a hierarchy of dimensionali-
1058
ties: information is more concrete and higher-dimensional at the bottom of
1059
the hierarchy, more abstract and lower-dimensional at the top [129]. Dimen-
1060
17For a primer on graphical models see Koller and Friedman [126].
42

## Page 43

t = 1, …, ∞
Increasing Timescale
Passage of Time
ot
ρ(0)
t
at
s(1)
t
ρ(1)
t
s(2)
t
ρ(2)
t
s(3)
t
s(3)
t + 3
s(2)
t + 2
s(1)
t + 1
Figure 10: A hierarchical generative model capturing multiple timescales and reference
distributions at each level. Without addressing empirical questions about neural hierar-
chies, here we employ a model with L = 4 levels to match Figure 6. For l ∈[1..L −1] each
s(l)
t
node denotes an unobserved latent state, and each ρ(l−1)
t
represents parameters of a
reference distribution for s(l−1)
t
. ot represents observed sensory outcomes, and at repre-
sents the closed-loop control actions generated by motor reﬂexes. Arrows between random
variables denote conditional dependencies. Arrows stretch further to the right when they
denote change over longer time scales.
sionality reduction up the hierarchy entails compression up the hierarchy, so
1061
that state estimates in the higher-level variables have greater precision. Evi-
1062
dence from machine learning shows that learning to control a system in terms
1063
of a low-dimensional compressed representation (also called a “latent space”)
1064
provides greater performance with fewer episodes of experience compared to
1065
controlling the same system in terms of its raw measurements [130, 131, 132].
1066
Since the visceromotor, premotor, and motor cortical areas that implement
1067
action concepts employ low-dimensional, compressed multimodal summaries
1068
43

## Page 44

t
Discrete time-step index
ot
Sensory observations (external and visceral)
s(1:L)
t
Unobserved states constructed by the internal model
ρ(0:L−1)
t
Parameters to a reference distribution
at
Control actions emitted by peripheral reﬂexes
xt
A complete model state for time t
pθ
Feedforward generative model with parameters θ
qφ
Feedback generative model with parameters φ
Table 1: Random variable names used in our APIC model
rather than raw measurements [133], we conjecture that they may beneﬁt
1069
from the sample eﬃciency of latent-space control approaches. Finally, com-
1070
putational modeling has been directly applied in experiments that supported
1071
the presence of hierarchical Bayesian models in interoception [134, 135, 136].
1072
Terminology
The language of generative models in the brain is typically used in the
context of predictive processing approaches to brain function. These
approaches typically label as a “generative” model the processes pro-
ducing eﬀerent signals in sensory areas of the cortex, while suggesting
that the processing of reaﬀerent signaling in those same areas encodes
a “recognition” model [137]. The eﬀerent and reaﬀerent signals them-
selves are typically then labeled “predictions” and “prediction errors”.
We will continue to use “feedforward” for eﬀerent signals (or compu-
tations) and “feedback” for reaﬀerent signals (or computations).
1073
Stochastic optimal control with a generative model requires (by deﬁni-
1074
tion) solving or approximating the recursive optimization problem called the
1075
Bellman equation. For a time-averaged problem, the Bellman equation will
1076
contain a term for the objective function J(xxt, xxt−1) at a particular state, a
1077
term ¯J(x0) for the (estimated) global capture rate of a behavior as a whole,
1078
and a recursive term. It is written as a deﬁnition of the optimal value function
1079
˜V ∗(xt, xt−1) = J(xt, xt−1) −¯J(x0)+
max
pθ Ext+1∼pθ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
.
(12)
44

## Page 45

However, this formalism only describes how to plan optimal behavior or
1080
learn an optimal policy (a mapping from states to actions) through forward
1081
simulation. This equation does not describe how to integrate aﬀerent sensory
1082
information as control feedback; it also imposes the great computational
1083
diﬃculty of ﬁnding exact solutions to a recursive optimization problem. The
1084
following subsection will discuss a way to tackle both of these limitations,
1085
yielding a more neurally plausible form of stochastic optimal control.
1086
4.4. Feedback control with generative action concepts
1087
Standard theories of optimal decision-making ignore the variability of
1088
choice outcomes, while evidence shows that human behavior takes the level
1089
of risk into account [138, 139]. This makes normative sense from the per-
1090
spective of embodied action: the brain has to transform even seemingly clear
1091
and simple decisions (“reach to the left”) into noisy, high-dimensional motor
1092
movements (“change these and those muscle spindles’ referent lengths and
1093
sensitivities”). Risk and uncertainty remain part of a movement even once
1094
the body has actually enacted it, since the distal body and world remain only
1095
partially observable via the sensory surfaces. This subsection will consider
1096
what these facts imply for the combined problem of decision-making and
1097
motor control faced by the brain. After these considerations, this subsec-
1098
tion will give a combined formulation of risk-sensitive decision making and
1099
feedback-stabilized motor control.
1100
Neural ﬁring contains stochastic noise [140], and so ﬁnding an exact max-
1101
imum of a diﬃcult recursive problem quickly seems implausible. Even if the
1102
brain could ﬁnd the exact maximum quickly, noise in the motor system im-
1103
poses its own cost factors into the decision value [141]. Experimentally, hu-
1104
man and animal behavior show meaningful variability [142] across every level
1105
of task behavior, while Equation 12 says that any given task ought to cor-
1106
respond to a unique optimal way to act. Behavior also displays meaningful
1107
variation attributable to predictive uncertainty in people’s internal models,
1108
both about the task goals themselves [143] and about appropriate sensorimo-
1109
tor strategies [144]. A risk-neutral theory can explain neither of these eﬀects,
1110
since the Bellman equation uses expectations to average away model-based
1111
uncertainty.
1112
In fact, when sensory signals carry only partial and ambiguous informa-
1113
tion about the state of the body and environment (as they always do in the
1114
real world), Equation 12 will have to be solved anew every time an xt is
1115
updated based upon sensory feedback. This is because the equation does
1116
45

## Page 46

not take into account the diﬀerence between planning ahead with a forward
1117
model and feedback control based on reaﬀerent sensory signals.
1118
Here we propose instead a feedback-control formalism which takes this
1119
diﬀerence into account. This formalism quantiﬁes the deviation of the closed-
1120
loop, feedback-stabilized behavior from the open-loop, feedforward action
1121
concept. It balances this deviation with the present and future allostatic
1122
value of an online behavior to determine what to do. The formalism begins
1123
by updating the state estimate for each time-step t as the sensory signals ot
1124
become available. A probability model qφ with parameters φ, conditioned
1125
upon the sensory observations and initial state, then acts as a feedback con-
1126
troller18 in updating state estimates and motor references
1127
x1:T ∼qφ(s(1:L)
1:T , ρ(0:L−1)
1:T
| o1:T, x0).
(13)
The updated state estimates, being based upon the observations ot, may
1128
signiﬁcantly diﬀer from the state estimates emitted by the feedforward action
1129
concept. This deviation imposes a penalty term in the objective function,
1130
called an information divergence (speciﬁcally, the Kullback-Leibler or KL
1131
divergence). The resulting function
1132
J (xt, xt−1) = J(xt, xt−1) −DKL (qφ(xt+1 | xt)∥pθ(xt+1 | xt)) ,
(14)
trades oﬀbetween the allostatic responsiveness objective of Equation 6 and
1133
adherance to the “planned” population of predictions given by the feed-
1134
forward action concept.
The ﬁrst term measures success at physiological
1135
regulation, while the second term penalizes the feedback controller qφ for
1136
deviating from the action concept pθ or suﬀering sensory prediction errors.
1137
When movements result in sensory outcomes very close to those predicted
1138
under the feedforward action concept pθ, a low information divergence, that
1139
action concept can be considered robust in the face of sensory feedback.
1140
Readers familiar with predictive processing [18, 145, 146] and active in-
1141
ference [111, 137] will recognize the form of the above equation as a negative
1142
free-energy or a variational lower bound (see Millidge et al. [147] for discus-
1143
sion on the variety of such bounds). Such objectives can typically be written
1144
18Or equivalently within this context, an approximate posterior distribution over actions
46

## Page 47

out and interpreted in several equivalent ways, each of which can come with
1145
its own intuitions.
There are arguments for the computational [148] and
1146
thermodynamic [149] eﬃciency of minimizing this speciﬁc divergence in the
1147
course of neural processing, but to date the available evidence does not rule
1148
out other, more complex information divergences for penalizing feedback cor-
1149
rection of movements.
1150
The long-run value function (Equation 12) for a control problem can be
used to derive an equation for the optimal feedback controller. By treat-
ing the pre-planned action concept as a kind of probabilistic “prior belief”
about the behavioral trajectory and the decision-value of the behavior as a
“likelihood function” linking the action concept to the objective function in
Equation 14, Bayes’ rule (see Appendix C for details) will yield the optimal
feedback controller:
q∗
φ(xt+1 | xt) =
exp

˜V ∗(xt+1, xt)

pθ(xt+1 | xt)
Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i.
(15)
Equation 15 links pre-planned action concepts (the “priors” pθ(xt+1 | xt)) to
1151
online feedback (the “likelihood” exp

˜V ∗(xt+1, xt)

) in a probabilistically
1152
optimal way (by treating them both as densities, multiplying, and normaliz-
1153
ing the result). A system that can represent and simulate from this equation
1154
can (approximately) predict the way that an “optimal agent” (with the as-
1155
sumed objective function) ought to move.
1156
Taking a generative modeling perspective, the controller deﬁned in Equa-
1157
tion 15 treats the original action concept pθ as a prior, and conditions on
1158
the long-run value of the potential future state xt+1 as a selection criterion.
1159
It is therefore risk-sensitive and information-seeking. The term that would
1160
typically correspond to model evidence now corresponds to the expected ex-
1161
ponentiated decision value of the present state xt.
1162
Substituting the augmented objective (J , Equation 14) and the analytical
expression for the optimal feedback controller (above, Equation 15) into the
Bellman equation (Equation 12) will yield
˜V ∗(xt, xt−1) = J (xt, xt−1) −¯J(x0) + Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
.
(16)
Now the intractable recursive term in the equation is Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
.
Finding a way to replace this term will yield a more (computationally)
47

## Page 48

tractable problem. The information divergence term in J provides just such a
way, since it can be written as precisely the diﬀerence between the intractable
“hard” maximum under q∗
φ and the more tractable “smooth maximum” under
the preplanned action concept. In symbols
−DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

= −Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
+ log Epθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
,
(17)
and so the penalty’s ﬁrst term, when substituted into Equation 16, will cancel
the intractable recursion. Only the second term of the penalty will remain,
yielding a smooth maximization problem across whole action trajectories.
The equation can then be solved (once again, see Appendix C for details)
to write the value function without recursion as
˜V ∗(x0) = log Eq∗
φ(x1:T |x0)
"
exp
 T
X
t=1
J (xt, xt−1) −¯J(x0)
!#
,
(18)
= log Epθ(x1:T |x0)
"
exp
 T
X
t=1
J(xt, xt−1) −¯J(x0)
!#
.
(19)
This function contains an exponentiated sum over timesteps, where each
timestep’s addend has the form of an advantage function,
A(xt, xt−1; x0) = J (xt, xt−1) −¯J(x0).
(20)
This measures the relative decision value of transitioning into state xt relative
1163
to an estimated global capture rate ¯J(x0) for the initial context x0. Viewed
1164
another way, it measures how well the ongoing feedback-controlled behavior
1165
has performed, relative to the predicted average for the prior action concept.
1166
Terminology
A sum of a function across timesteps, under a probabilistic expectation,
is often called a “path integral”. Since the value function in APIC can
be expressed in terms of a path integral, APIC falls within the class of
SOC methods known as path-integral control [150].
1167
Jensen’s inequality, commonly employed in predictive processing, allows
moving the logarithm inside the expectation, at the cost of yielding a lower
48

## Page 49

bound to the optimal value function rather than an expression for it. Doing
so cancels the exponential function inside the expectation. The lower bound
is written in terms of an arbitrary feedback controller qφ and the sum of
advantage values obtained over the course of the behavior,
˜V∗
θ,φ = Eqφ(x1:T |x0)
" T
X
t=1
A(xt, xt−1; x0)
#
≤˜V ∗(x0).
(21)
It may seem obvious that any behavioral returns are less than or equal to the
1168
best possible returns. The implication of having a proper lower bound, how-
1169
ever, is that any process for maximizing the value lower bound ˜V∗
θ,φ does in
1170
fact maximize the optimal value function ˜V ∗(x0) by proxy. This includes the
1171
kind of computations19 which predictive processing theorists posit the brain
1172
can in fact perform [151, 146] to incrementally improve its action concepts
1173
pθ and its feedback controllers qφ.
1174
This concludes the description of the Allostatic Path-Integral Control
1175
(APIC) model.
Since APIC employs action concepts and context states
1176
x0, it only requires planning and adjusting behavior in context (e.g. from
1177
timesteps 1 to T), despite optimizing a “global” (indeﬁnite) capture rate
1178
(Equation 8). Since it employs “smooth” maximization rather than a “hard”
1179
recursive maximization, it can accommodate the sensitivity of behavior to
1180
risk. APIC follows in the tradition of modelers such as Belousov et al. [152],
1181
Mitchell et al. [153], and Piray and Daw [154], who consider the speciﬁc
1182
problem of making embodied decisions when sensory feedback contains noise
1183
and a ground-truth model of task dynamics is not available.
1184
Summary. This subsection has detailed a formal model, called the Allo-
1185
static Path-Integral Control (APIC) model, for how the brain can realistically
1186
achieve allostatic regulation of the body in an online setting. APIC assumes
1187
that the brain starts with an action concept describing a potential behavior,
1188
and tries to maximize the allostatic returns on that behavior while keeping
1189
the online (feedback-stabilized) behavior close to the original plan. Incor-
1190
porating an action concept, and penalizing deviation from it, provides an
1191
explicit expression for the optimal feedback controller. The inﬁnite-horizon,
1192
average-objective setting for this stochastic optimal control model captures
1193
the time-averaging behind the global capture rate (i.e. Equation 7). This
1194
19Gradient updates, to be precise.
49

## Page 50

model can take advantage of neural stochasticity to optimize an objective
1195
function deﬁned over a hierarchy of scales of space and time, allowing for
1196
both high-level and low-level behavioral control.
1197
4.5. Summary
1198
This section derived an objective function, formal problem setting, and
1199
formalism for allostatic control based upon the paradigm of path-integral con-
1200
trol. Section 4.1 connected physiology’s ever-shifting capacity curves (such as
1201
Figure 1) to probability density functions (shown in Figure 7), and used that
1202
connection to deﬁne an objective function. Section 4.2 described a problem
1203
setting for decision making that accounts for much available evidence about
1204
how animals make allostatic decisions in ecological settings. Section 4.3 then
1205
sketched the formal deﬁnitions needed to apply path-integral control to a
1206
generative model; gave a generative model (Figure 10) with the hierarchi-
1207
cal structure that the literature suggests is found in the brain; and derived a
1208
stochastic optimal control formalism based on simulations of potential futures
1209
by an internal model. Section 4.4 then shifted the perspective to feedback
1210
control, obtaining a risk-sensitive and tractable formalism.
1211
The next section will conclude the paper by discussing the implications
1212
of applying stochastic optimal control theory to allostatic physiological regu-
1213
lation in general, and the speciﬁc hypotheses for the brain implied by APIC.
1214
50

## Page 51

5. Discussion: Interoception stabilizes action and constructs allo-
1215
static references
1216
If the brain is an allostatic regulator, then its most basic task is to antic-
1217
ipate the body’s physiological needs and prepare to meet them before they
1218
arise. This paper provided a uniﬁed interpretation of allostasis in terms of
1219
brain-body interaction and neural computations. This uniﬁed interpretation
1220
is built around stable circular interactions between the brain and body, and
1221
control theory has provided language with which to describe the mechanisms
1222
stabilizing those interactions.
1223
Each section of this paper addressed a particular circular interaction, and
1224
below we connect each with its implications for psychological investigation.
1225
Section 5.1 will discuss what the Allostatic Path-Integral Control (APIC)
1226
model in Section 4 implies about brain function. Section 5.2 will discuss
1227
what control theory brought to the study of physiology, motor control, and
1228
allostatic decision-making (with reference to Section 3).
Section 5.3 will
1229
discuss interoception and capacity curves in light of Section 2’s overview
1230
of interoception. Each subsection will end with a paragraph giving speciﬁc
1231
predictions made by our view of allostasis in the brain and body.
1232
5.1. Viewing the brain as an allostatic optimal controller
1233
The Allostatic Path-Integral Control (APIC) model in Section 4 implies
1234
a number of speciﬁc hypotheses, beyond those generic to stochastic optimal
1235
control. This subsection will situate those commitments within the broader
1236
literature on formal modeling of motor and decision functions. We will ﬁrst
1237
describe commitments shared with other modeling approaches, then describe
1238
less common commitments, and ﬁnally we will describe several commitments
1239
that are unique to the APIC model.
1240
On the theoretical side, the APIC model shares a number of modeling
1241
choices with active inference models, perhaps enough for APIC to be consid-
1242
ered an active inference model of sorts. APIC employs (normalized) proba-
1243
bility densities as its objective function to provide a “common currency” for
1244
diﬀerent “rewards” and “costs” [155, 64, 156, 157, 147, 158]. As in active
1245
inference models based on the free-energy principle (such as Stephan et al.
1246
[159]), the objective in our APIC model is a function of (among other things)
1247
precision terms, which specify the relative worth of a change in one variable
1248
versus another. APIC and active inference both optimize motor behaviors
1249
via a variational lower bound on a long-run objective, and APIC is likely
1250
51

## Page 52

compatible with the neural process theories [160] that have been forwarded
1251
to ground active inference in the brain. These commitments place APIC
1252
alongside active inference, in contrast to most reinforcement learning models
1253
of decision-making (e.g., Niv [104]).
1254
APIC also shares a number of features common to other predictive pro-
1255
cessing paradigms, beyond active inference.
Most importantly, it uses a
1256
probabilistic, generative internal model. There is a broad family of predic-
1257
tive processing approaches to neural function, and a proposal for a neural
1258
implementation for APIC could depend on the neurocomputational details of
1259
any of them (e.g. Boerlin et al. [161], Spratling [162], Kadmon et al. [163]).
1260
These details are beyond the present scope, but, some important features can
1261
be highlighted. Predictive processing models must construct potential bod-
1262
ily movements from some distribution of possibilities, and neural evidence
1263
[164, 165] suggests that neural representations may not summarize proba-
1264
bility distributions in a small, ﬁxed number of parameters. Therefore, to
1265
understand how movements are constructed, we must understand the entire
1266
distribution, and not just its summary statistics. APIC can accommodate
1267
this, and is therefore compatible with neural process theories of predictive
1268
processing not based on suﬃcient statistics20.
1269
Unlike most work in predictive processing, APIC is designed from ﬁrst
1270
principles to solve a combined problem of both decision making and motor
1271
control, rather than to address perceptual or cognitive problems21. Unlike
1272
other predictive processing models, in APIC the objective is optimized by
1273
making capacity curve precisions small (implying greater resilience to chal-
1274
lenge) rather than large (implying reduced resilience to challenge). The most
1275
elementary of the APIC model’s ﬁrst principles are: the body, when consid-
1276
ered as a set of coordinated systems, can only perform one action at a time,
1277
whereas the brain can imagine many possible actions. The study of embod-
1278
ied decision-making in neuroscience begins from these assumptions [38] and
1279
an emerging body of evidence suggests that the brain controls the body by
1280
keeping many possible actions “in the running” until sensory feedback forces
1281
an irreversible decision [167, 168, 99, 24]. The APIC model works this way
1282
by default, thanks to its roots in path-integral control [150].
1283
20See Sanborn [166] for a review of sampling and variational approaches to approximate
inference in the brain.
21See Ramstead et al. [137] for a counterexample.
52

## Page 53

Finally, the APIC model implies some hypotheses that are (to our knowl-
1284
edge) unique. These derive largely from the APIC model’s combination of
1285
the neuroanatomy of Barrett [15] and the feedback control formalism of Thi-
1286
jssen and Kappen [169]. Active inference modeling typically interprets qφ
1287
as an approximate posterior belief. APIC re-conceptualizes qφ as a feedback
1288
controller. This interpretation comes from the path-integral control (PIC)
1289
literature [169, 170, 171], whereby the same mechanism can both stabilize
1290
movements (keeping qφ close to the original action concept pθ) and maximize
1291
decision value. APIC’s uniﬁcation of inference with feedback control handles
1292
uncertainty about the consequences of movements (optimal feedback control);
1293
uncertainty about the state of the body and the world (predictive processing);
1294
and uncertainty about the reference or objective of action (reinforcement
1295
learning) in a single framework. The ﬁrst term of APIC’s objective func-
1296
tion is physiological: it represents the responsiveness of controlled processes
1297
in the body, as inferred through interoception. The second term of APIC’s
1298
objective function separately quantiﬁes the diﬀerence between planned and
1299
actual movements (including visceromotor movements).
1300
How would an implementation of APIC map onto the brain? We did
1301
not map functional descriptions in control theory terms to speciﬁc anatomic
1302
or functional assemblies in the brain, but nevertheless, research does sug-
1303
gest that brain systems can be described as enacting internal modeling, feed-
1304
back control, and decision making. For example, the hippocampal-entorhinal
1305
complex is often considered to construct a predictive “cognitive map” [172]
1306
out of sequential episodes [10], which helps evaluate a value function for a
1307
control problem [173]. The cerebellum may help exploit reaﬀerent and exaf-
1308
ferent sensory prediction errors as online corrective feedback for movements
1309
[174, 175], although the role of the cerebellum in visceromotor control re-
1310
quires more study to understand the mechanisms involved. Regions in the
1311
brain’s default mode network are thought to help construct state estimates
1312
(e.g., Buckner [176], Barrett [15]) and implement allostatic control [26]. Ev-
1313
idence for common functional gradients across the cerebral cortex, cerebel-
1314
lum, and hippocampus suggests that future empirical studies should apply
1315
common computational paradigms to diﬀerent brain regions [177].
1316
Predictions. The APIC objective function proposes a theory of how behav-
1317
ioral reinforcement and allostatic control interact. This theory has impli-
1318
cations for how a primary (unlearned) reinforcer would arise.
According
1319
to APIC, a primary reinforcer arises when the dynamics of a controlled
1320
53

## Page 54

physiological process align with those of its capacity curve (as a function
1321
of an underlying regulated resource). If a primary reinforcer arose directly
1322
from a regulated resource, then the speciﬁc objective-function formulation we
1323
have suggested would be falsiﬁed; however, this would not necessarily falsify
1324
APIC as a computational uniﬁcation of decision making and motor control
1325
for action concepts.
Likewise, only the objective-function would be falsi-
1326
ﬁed if future work identiﬁed a modular“reward” or reinforcement systems
1327
in the brain—i.e. a reward system that operates separately from decision
1328
making and motor control. Alternatively, empirical tests for controlled vari-
1329
ables [178, 179] could determine which physiological parameters (if any) elicit
1330
global, behavioral responses to disturbance.
1331
5.2. The body and brain through the lens of control theory
1332
Section 3 introduced the concepts of control theory by describing their
1333
applications in peripheral physiology, motor control, and decision-making.
1334
This subsection ﬁrst summarizes the theoretical “point of view” obtained
1335
from control theory, and then reviews several of the key ways in which control
1336
theory can be used to clarify brain-body interactions.
1337
Control theory provides a way to conceptualize how physiological systems
1338
can function reliably as a whole, despite being built from unreliable parts.
1339
The dominant mechanism used by control theorists to ensure such stability is
1340
feedback, in which measurements ﬂow from the underlying system being reg-
1341
ulated (the plant) to the system doing the regulating (the controller). This
1342
constant ﬂow of information from the plant to the controller helps the con-
1343
troller move the plant according to a desired trajectory, expressed physically
1344
as a reference signal. Figure 6 shows the process of allostatic control in the
1345
body using the language of control theory.
1346
Voluntary skeletomotor movements are controlled by central commands
1347
from the brain. The brain signals movements and bodily postures in terms
1348
of proprioceptive referent conﬁgurations, which then constrain the motor re-
1349
ﬂexes to minimize the diﬀerence between the reference and the actual priopri-
1350
oceptive signal. This form of referent control extends all the way up through
1351
the brain, and in the form of posterior state estimates (see Figure 6) provides
1352
an explanation for reaﬀerent connections from sensory to motor areas of the
1353
cerebral cortex. We have hypothesized in this paper that referent control is
1354
shared between skeletomotor and visceromotor modalities 22. Visceromotor
1355
22Note that this does not imply that people will have a sense of agency in controlling
54

## Page 55

reﬂexes, such as the carotid baroreﬂex, are responsible for controlling blood
1356
pressure in response to central commands from the brain. These visceromo-
1357
tor reﬂexes may use feedback control mechanisms that are similar to those
1358
used by skeletomotor movemements. This means that visceromotor reﬂex
1359
circuits, like the baroreﬂex, may only provide a single kind of feedback: the
1360
stabilization of movements, i.e., via the short loop between distal physiol-
1361
ogy, sensory surfaces, and peripheral reﬂex controllers (as in stretch reﬂex
1362
proprioceptors). Figure 6 shows how visceral sense data ascend, in eﬀect, to
1363
become exaﬀerent interoceptive prediction errors, which combine with eﬀer-
1364
ent interoceptive predictions to generate posterior state estimates. From the
1365
posterior interoceptive state estimates, the brain can estimate the allostatic
1366
capacities of the many controlled processes in the body. Optimizing the re-
1367
sponsiveness of these allostatic capacities then ﬁnally “closes the loop” and
1368
provides a reference signal, constraining the central command signals from
1369
the brain to the motor reﬂexes.
1370
Predictions. Above we have hypothesized that the visceral nervous system
1371
(including visceromotor eﬀerents, interoceptive aﬀerents, and the autonomic
1372
nervous system) operates, in its motor operations, via referent control. This
1373
would imply that interoception can be anatomically segregated into motoneuron-
1374
interneuron-interoceptor reﬂexes that stabilize visceral “movements” (as in
1375
somatosensory modalities), and non-motor interoceptive endpoints, which
1376
serve another functional role. Rather than stabilizing a (visceral) “move-
1377
ment” that is constrained from the top down by central command, we suggest
1378
these visceral sense data may instead constrain the central commands them-
1379
selves. Alternatively, empirical tests for controlled variables [178, 179] could
1380
determine which physiological parameters elicit local, reﬂexive responses to
1381
disturbance.
1382
5.3. Interoception and capacity curves
1383
Section 2 introduced much of the physiology fundamental to this paper.
1384
It provided the distinction between regulated resources and controlled pro-
1385
cesses, and then described interoception as the predictive internal modeling of
1386
such variables. The section then described how capacity curves can quantify
1387
both the relations between variables and the objective of allostatic regula-
1388
tion. This subsection ﬁrst clariﬁes the distinction between the actual state
1389
their autonomic nervous systems, as they do in skeletomotor control.
55

## Page 56

of the body and the interoceptive predictions constructed by the brain, and
1390
then elaborates on how that distinction aﬀects the behavioral construct of
1391
“reward” in psychology.
1392
This paper maintained a careful distinction between visceral sense data,
1393
interoceptive predictions, and (re)aﬀerent viscerosensory signals. The dis-
1394
tinction must be carefully navigated, because it is not yet known where,
1395
neurophysiologically, the distinction between raw viscerosensory data and
1396
prediction errors can be made. Most previous work on interoceptive pre-
1397
dictive processing has assumed that peripheral interoceptive neurons ﬁre in
1398
an entirely stimulus-driven way, without any modulation by descending pre-
1399
dictions; this is because, to date, the large majority of research studying
1400
peripheral predictive coding has focused on the retina in certain model or-
1401
ganisms (e.g., Srinivasan et al. [118], Hosoya et al. [180], Liu et al. [181]).
1402
However, some theories and at least one experiment take the other side of
1403
the issue. Theories of peripheral predictive coding [22, 182] reason that a neu-
1404
ron’s most metabolically “cheap” responses should represent the predictable
1405
stimuli, while “expensive” responses are reserved for the most surprising
1406
stimuli. Barrett [15] has suggested that descending visceromotor prediction
1407
signals modulate viscerosensory data as it ascends through the brainstem
1408
and midbrain. Dworkin [183] demonstrated that certain peripheral intero-
1409
ceptors in humans reduced their aﬀerent ﬁring rate to zero under a constant
1410
stimulus; since the stimulus remained the same while neural ﬁring changed,
1411
the interoceptors in that experiment could not be entirely stimulus driven.
1412
We hope that interoception researchers will invest future experimental eﬀort
1413
in interoceptive modalities to diﬀerentiate the eﬀect of repetition suppression
1414
from the function of predictive coding.
1415
The question of where sense data are converted to prediction errors re-
1416
mains open, but it remains very likely that the brain issues interoceptive
1417
predictions, which are constrained and corrected by viscerosensory sense
1418
data. The predictive processes taking place in the brain form a model of
1419
the innervated viscera, but they can only directly aﬀect the viscera through
1420
visceromotor signals. The basic relation between the brain and the world
1421
outside itself applies in the interoceptive realm as it does in exteroceptive
1422
modalities. The brain can constrain (or inﬂuence) the body using motor sig-
1423
nals, and actual bodily sense data constrain (or inﬂuence) the interoceptive
1424
contents of the brain’s internal model.
1425
Assuming that neither noise nor nervous dysfunction prevent the brain
1426
from accurately predicting the visceral sense data, we have hypothesized
1427
56

## Page 57

that the brain’s interoceptive representations contain both state estimates
1428
of the viscera and a functional analogue of allostatic capacity curves. The
1429
movement of estimated states along capacity curves, and the movement of the
1430
capacity curves themselves, then determines the brain’s estimate of allostatic
1431
responsiveness. We have hypothesized that increases in such responsiveness
1432
could function as “rewards”, positively reinforcing behavioral trajectories,
1433
while decreases in responsiveness could function as “costs”, negatively rein-
1434
forcing behavioral trajectories. Such a hypothesis may account for alliesthe-
1435
sia [184] in decision making and behavior, in which the relation between an
1436
exogenous stimulus and the body’s internal state determines whether that
1437
stimulus positively or negatively reinforces skeletomotor and visceromotor
1438
action [185, 15]. This can include actions which alter the capacity curves
1439
themselves, such as relaxing the baroreﬂex gain during exercise to accommo-
1440
date rising heart rate and blood pressure.
1441
Note that rewards are not always experienced as pleasant (e.g., the re-
1442
moval of something unpleasant to strengthen a behavior, called negative rein-
1443
forcement) and not all stressors are experienced as unpleasant (e.g., exercise),
1444
consistent with the suggestion that approach/avoid features of behavior and
1445
pleasant/unpleasant aﬀective features of experience are not always aligned.
1446
The degree to which behavioral and experiential “valences” align with each
1447
other in a given situation, and even the choice of which speciﬁc variables
1448
within behavioral and experiential processes to compare, remain largely open
1449
questions.
1450
Finally, this paper has taken a physiologist’s view of the innervated body,
1451
delineating regulated resources from controlled processes. The “ideal type”
1452
capacity curve treats the action of a controlled process as a function of an
1453
underlying regulated resource, and both variables receive peripheral intero-
1454
ceptive innervation. For example, glucose, glucagon, and insulin levels in the
1455
circulating blood are sensed separately. However, in many cases, the body
1456
employs hierarchies of regulatory mechanisms, making some controlled pro-
1457
cesses act as functions of other controlled processes. The baroreﬂex falls into
1458
this category. Thus, despite being a canonical interoceptive modality for ex-
1459
perimentalists, the carotid baroreﬂex may actually be functionally atypical.
1460
The physiological diﬀerences between the baroreﬂex and chemosensing may
1461
provide some functional hints. The baroreﬂex forms an entire reﬂex circuit,
1462
whose visceromotor function under central command may resemble that of a
1463
somatomotor reﬂex (as suggested in Section 5.2 above).
1464
57

## Page 58

Predictions. Physiological questions about regulated resources versus con-
1465
trolled processes may be amenable to anatomical investigation: where a re-
1466
ﬂexive control circuit is found, it may reﬂect the monitoring of a controlled
1467
process.
Where peripheral interoceptors report “raw” visceral sensations,
1468
without an intervening motor reﬂex circuit, that may reﬂect the sensing of
1469
a regulated resource. The open question then would be how the central ner-
1470
vous system determines which controlled processes act as functions of which
1471
regulated resources.
Speculating somewhat further, if an anatomical dif-
1472
ference existed between viscerosensing of regulated resources and controlled
1473
processes, it would also enable inferences about the constraints provided for
1474
the brain by those respective viscerosensory endpoints. Interoception of reg-
1475
ulated resources in relation to controlled processes would then constrain the
1476
brain’s representations of the allostatic responsiveness of behavior, its refer-
1477
ence signal for movements. Interoception of controlled processes in relation
1478
to signaled top-down references would provide feedback to the brain that is
1479
analogous to what happens in somatosensory modalities: feedback stabiliza-
1480
tion of (visceral) movements.
1481
5.4. Conclusions
1482
Let’s return to our amateur dodgeball player. Under the hypothesis laid
1483
out in this paper, aﬀerent sensory signaling (including viscerosensory aﬀer-
1484
ents) conveys prediction errors, which update a predictive internal model
1485
in the brain of the body on the dodgeball ﬁeld.
Motor processes exploit
1486
the updated model contents to improve the player’s performance. Playing
1487
dodgeball, and improving one’s performance, requires anticipating the phys-
1488
iological and metabolic demands of the game (which capacity curves can
1489
capture) and mobilizing the body’s internal visceromotor systems to meet
1490
those demands before they arise.
1491
Of course, within an allostatic view of the brain, the desire to play dodge-
1492
ball does not arise ex nihilo, any more than a “desire” exists to maintain blood
1493
glucose within certain ranges. These desires (or “motivations”) are thought
1494
to begin as abstract conceptualizations [15] that predict allostatic capacities
1495
and interoceptive states (and can be described with low dimensional features,
1496
such as reward, stress, threat, and so on), monitoring the controlled processes
1497
that constitute the body’s physiology. The APIC model’s regulatory targets
1498
consist of ever-moving capacity curves, and so the hypothetical dodgeball
1499
player’s brain can both predict the accuracy with which their skeletomotor
1500
58

## Page 59

movements aim at other players, and (paraphrasing Klein [186]) be moti-
1501
vated to improve their aim. We posit that this integration of interoception
1502
and allostatic control, played out across nested temporal and spatial scales,
1503
enables the brain to make the decisions and enact the movements that enable
1504
us to score well in dodgeball.
1505
59

## Page 60

Acknowledgements. The authors gratefully acknowledge the support of the
1506
Army Research Institute (grant W911NF-16-1-0191, principal investigator
1507
Quigley), the National Institutes of Health-National Institute of Mental Health
1508
(NIH-NIMH, grant R01MH113234, principal investigators Barrett and Isaa-
1509
cowitz), the National Institutes of Health-National Cancer Institute (NIH-
1510
NCI, grant 1U01CA193632-01A1, principal investigator Barrett), and the
1511
National Science Foundation (NSF-NCS, grant 1835309, principal investiga-
1512
tor van de Meent). The authors would also like to thank Deniz Erdogmus
1513
for elucidating discussions on control theory.
1514
60

## Page 61

References
1515
[1] A.D. Craig,
How do you feel?
Interoception:
the sense of the
1516
physiological condition of the body,
Nature Reviews Neuroscience
1517
3 (2002) 655–666. URL: https://doi.org/10.1038/nrn894http://
1518
10.0.4.14/nrn894.
1519
[2] A. D. Craig, How do you feel?: an interoceptive moment with your
1520
neurobiological self, Princeton University Press, 2015.
1521
[3] K. S. Quigley, S. Kanoski, W. M. Grill, L. F. Barrett, M. Tsakiris,
1522
Functions of Interoception: From Energy Regulation to Experience of
1523
the Self, Trends in Neurosciences 44 (2021) 29–38. URL: https://
1524
doi.org/10.1016/j.tins.2020.09.008. doi:10.1016/j.tins.2020.
1525
09.008.
1526
[4] A. D. Craig,
How do you feel - now?
The anterior insula and
1527
human awareness,
Nature Reviews Neuroscience 10 (2009) 59–70.
1528
doi:10.1038/nrn2555. arXiv:1511.04103.
1529
[5] W. G. Chen, D. Schloesser, A. M. Arensdorf, J. M. Simmons, C. Cui,
1530
R. Valentino, J. W. Gnadt, L. Nielsen, C. S. Hillaire-Clarke, V. Spru-
1531
ance, T. S. Horowitz, Y. F. Vallejo, H. M. Langevin,
The Emerg-
1532
ing Science of Interoception: Sensing, Integrating, Interpreting, and
1533
Regulating Signals within the Self,
Trends in Neurosciences 44
1534
(2021) 3–16. URL: https://doi.org/10.1016/j.tins.2020.10.007.
1535
doi:10.1016/j.tins.2020.10.007.
1536
[6] R. Dantzer,
Neuroimmune interactions: From the brain to the im-
1537
mune system and vice versa, Physiological Reviews 98 (2018) 477–504.
1538
doi:10.1152/physrev.00039.2016.
1539
[7] I. E. de Araujo, M. Schatzker, D. M. Small,
Rethinking Food Re-
1540
ward,
Annual Review of Psychology 71 (2020) 1–26. doi:10.1146/
1541
annurev-psych-122216-011643.
1542
[8] P. A. Muller, F. Matheis, M. Schneeberger, Z. Kerner, V. Jov´e, D. Mu-
1543
cida,
Microbiota-modulated CART+ enteric neurons autonomously
1544
regulate blood glucose,
Science 370 (2020) 314–321. doi:10.1126/
1545
science.abd6176.
1546
61

## Page 62

[9] D. McNamee, D. M. Wolpert,
Internal Models in Biological Con-
1547
trol, Annual Review of Control, Robotics, and Autonomous Systems 2
1548
(2019) 339–364. doi:10.1146/annurev-control-060117-105206.
1549
[10] G. Buzs´aki, D. Tingley,
Space and Time: The Hippocampus as a
1550
Sequence Generator,
Trends in Cognitive Sciences 22 (2018) 853–
1551
869. URL: https://doi.org/10.1016/j.tics.2018.07.006. doi:10.
1552
1016/j.tics.2018.07.006.
1553
[11] P. Schwartenbeck, T. H. FitzGerald, R. Dolan, Neural signals encoding
1554
shifts in beliefs, NeuroImage 125 (2016) 578–586.
1555
[12] N. C. Aggelopoulos, Perceptual inference, Neuroscience and Biobe-
1556
havioral Reviews 55 (2015) 375–392. URL: http://dx.doi.org/10.
1557
1016/j.neubiorev.2015.05.001.
doi:10.1016/j.neubiorev.2015.
1558
05.001.
1559
[13] H. Von Helmholtz, Treatise on physiological optics vol. iii (1867).
1560
[14] L. W. Barsalou, Simulation, situated conceptualization, and prediction,
1561
Philosophical Transactions of the Royal Society B: Biological Sciences
1562
364 (2009) 1281–1289. doi:10.1098/rstb.2008.0319.
1563
[15] L. F. Barrett,
The theory of constructed emotion:
an active in-
1564
ference account of interoception and categorization, Social cognitive
1565
and aﬀective neuroscience 12 (2017) 1–23. doi:10.1093/scan/nsw154.
1566
arXiv:scan/nsw154.
1567
[16] R. Grush,
The emulation theory of representation: Motor control,
1568
imagery, and perception, Behavioral and brain sciences 27 (2004) 377.
1569
[17] M. Bar,
Predictions:
A Universal Principle in the Operation of
1570
the Human Brain,
Philosophical Transactions of the Royal Society
1571
B: Biological Sciences 364 (2009) 1181–1182. doi:10.1093/acprof:
1572
oso/9780195395518.001.0001.
1573
[18] K. Friston, S. Kiebel,
Predictive coding under the free-energy
1574
principle,
Philosophical Transactions of the Royal Society B:
1575
Biological
Sciences
364
(2009)
1211–1221.
URL:
http://rstb.
1576
royalsocietypublishing.org/cgi/doi/10.1098/rstb.2008.0300.
1577
doi:10.1098/rstb.2008.0300.
1578
62

## Page 63

[19] L. F. Barrett, W. K. Simmons,
Interoceptive predictions in the
1579
brain,
Nature Reviews Neuroscience 16 (2015) 419–429. URL:
1580
http://dx.doi.org/10.1038/nrn3950%5Cnhttp://dx.doi.org/10.
1581
1038/nrn3950%5Cnpapers3://publication/doi/10.1038/nrn3950.
1582
doi:10.1038/nrn3950. arXiv:15334406.
1583
[20] J. B. Hutchinson, L. F. Barrett, The Power of Predictions: An Emerg-
1584
ing Paradigm for Psychological Research, Current Directions in Psy-
1585
chological Science (2019). doi:10.1177/0963721419831992.
1586
[21] P. Sterling, Allostasis: A model of predictive regulation, Physiology
1587
and Behavior 106 (2012) 5–15. URL: http://dx.doi.org/10.1016/
1588
j.physbeh.2011.06.004. doi:10.1016/j.physbeh.2011.06.004.
1589
[22] P. Sterling, S. Laughlin, Principles of neural design, MIT Press, 2015.
1590
[23] J. Schulkin, P. Sterling,
Allostasis:
A Brain-Centered, Predictive
1591
Mode of Physiological Regulation, Trends in Neurosciences 42 (2019)
1592
740–752. URL: http://dx.doi.org/10.1016/j.tins.2019.07.010.
1593
doi:10.1016/j.tins.2019.07.010.
1594
[24] P. Cisek,
Resynthesizing behavior through phylogenetic reﬁne-
1595
ment, Attention, Perception, and Psychophysics (2019). doi:10.3758/
1596
s13414-019-01760-1.
1597
[25] L. Chanes, L. F. Barrett, Redeﬁning the Role of Limbic Areas in Cor-
1598
tical Processing, Trends in Cognitive Sciences 20 (2016) 96–106. URL:
1599
http://dx.doi.org/10.1016/j.tics.2015.11.005. doi:10.1016/j.
1600
tics.2015.11.005.
1601
[26] I. R. Kleckner, J. Zhang, A. Touroutoglou, L. Chanes, C. Xia, W. K.
1602
Simmons, K. S. Quigley, B. C. Dickerson, L. Feldman Barrett, Evi-
1603
dence for a large-scale brain system supporting allostasis and intero-
1604
ception in humans, Nature Human Behaviour 1 (2017). doi:10.1038/
1605
s41562-017-0069.
1606
[27] O. J. Hulme, T. Morville, B. Gutkin,
Neurocomputational theo-
1607
ries of homeostatic control,
Physics of Life Reviews 1 (2019) 1–
1608
19. URL: https://doi.org/10.1016/j.plrev.2019.07.005. doi:10.
1609
1016/j.plrev.2019.07.005.
1610
63

## Page 64

[28] F. H. Petzschner, S. N. Garﬁnkel, M. P. Paulus, C. Koch, S. S. Khalsa,
1611
Computational Models of Interoception and Body Regulation, Trends
1612
in Neurosciences 44 (2021) 63–76. URL: https://doi.org/10.1016/
1613
j.tins.2020.09.012. doi:10.1016/j.tins.2020.09.012.
1614
[29] O. Unal, O. C. Eren, G. Alkan, F. H. Petzschner, Y. Yao, K. E.
1615
Stephan,
Inference on homeostatic belief precision,
Biological Psy-
1616
chology 165 (2021) 108190. URL: https://www.sciencedirect.com/
1617
science/article/pii/S0301051121001836.
doi:https://doi.org/
1618
10.1016/j.biopsycho.2021.108190.
1619
[30] R. H. S. Carpenter,
Homeostasis:
a plea for a uniﬁed ap-
1620
proach, AJP: Advances in Physiology Education 28 (2004) 180–187.
1621
URL: http://ajpadvan.physiology.org/cgi/doi/10.1152/advan.
1622
00012.2004. doi:10.1152/advan.00012.2004.
1623
[31] P. Sterling, Homeostasis vs allostasis: implications for brain function
1624
and mental disorders, JAMA psychiatry 71 (2014) 1192–1193.
1625
[32] N. Mrosovsky, Rheostasis: the physiology of change., Oxford University
1626
Press, 1990.
1627
[33] M. Cabanac,
Adjustable set point: To honor Harold T. Hammel,
1628
Journal of Applied Physiology 100 (2006) 1338–1346. doi:10.1152/
1629
japplphysiol.01021.2005.
1630
[34] S. C. Woods, D. S. Ramsay, Homeostasis: Beyond Curt Richter, Ap-
1631
petite 49 (2007) 388–398. doi:10.1016/j.appet.2006.09.015.
1632
[35] M. E. Kotas, R. Medzhitov, Homeostasis, Inﬂammation, and Disease
1633
Susceptibility, Cell 160 (2015) 816–827. URL: http://dx.doi.org/
1634
10.1016/j.cell.2015.02.010. doi:10.1016/j.cell.2015.02.010.
1635
[36] K. P. K¨ording, D. M. Wolpert, Bayesian decision theory in sensorimotor
1636
control, Trends in Cognitive Sciences 10 (2006) 319–326. doi:10.1016/
1637
j.tics.2006.05.003.
1638
[37] R. B. Gillespie, A. H. Ghasemi, J. Freudenberg, Human Motor Control
1639
and the Internal Model Principle, IFAC-PapersOnLine 49 (2016) 114–
1640
119. doi:10.1016/j.ifacol.2016.10.471.
1641
64

## Page 65

[38] G. Pezzulo, P. Cisek, Navigating the Aﬀordance Landscape: Feedback
1642
Control as a Process Model of Behavior and Cognition,
Trends in
1643
Cognitive Sciences 20 (2016) 414–424. URL: http://dx.doi.org/10.
1644
1016/j.tics.2016.03.013. doi:10.1016/j.tics.2016.03.013.
1645
[39] G. Pezzulo, F. Donnarumma, P. Iodice, D. Maisto, I. Stoianov, Model-
1646
based approaches to active perception and control, Entropy 19 (2017).
1647
doi:10.3390/e19060266.
1648
[40] R. S. Maeda, T. Cluﬀ, P. L. Gribble, J. A. Pruszynski, Feedforward
1649
and feedback control share an internal model of the arm’s dynamics,
1650
Journal of Neuroscience 38 (2018) 10505–10514.
1651
[41] H. A. Young, C. M. Gaylor, D. de Kerckhove, H. Watkins, D. Benton,
1652
Interoceptive accuracy moderates the response to a glucose load: a test
1653
of the predictive coding framework, Proceedings of the Royal Society
1654
B 286 (2019) 20190244.
1655
[42] G. Pezzulo, F. Rigoli, K. Friston, Active Inference, homeostatic reg-
1656
ulation and adaptive behavioural control,
Progress in Neurobiology
1657
134 (2015) 17–35. URL: http://dx.doi.org/10.1016/j.pneurobio.
1658
2015.09.001. doi:10.1016/j.pneurobio.2015.09.001.
1659
[43] A. W. Corcoran, J. Hohwy,
Allostasis, interoception , and the free
1660
energy principle : Feeling our way forward, in: Interoceptive basis of
1661
the mind, 2017, pp. 1–16. URL: psyarxiv.com/zbqnx. doi:10.17605/
1662
OSF.IO/ZBQNX.
1663
[44] W. B. Cannon, Organization for physiological homeostasis, Physiolog-
1664
ical reviews 9 (1929) 399–431.
1665
[45] G. G. Berntson, J. T. Cacioppo, K. S. Quigley, Autonomic determin-
1666
ism: The modes of autonomic control, the doctrine of autonomic space,
1667
and the laws of autonomic constraint, Psychological Review 98 (1991)
1668
459–487. doi:10.1037/0033-295X.98.4.459.
1669
[46] L. B. Rowell, D. S. O’Leary, D. L. Kellogg, Integration of Cardiovascu-
1670
lar Control Systems in Dynamic Exercise, Comprehensive Physiology
1671
(1996) 770–838. doi:10.1002/cphy.cp120117.
1672
65

## Page 66

[47] J. T. Potts, X. R. Shi, P. B. Raven, Carotid baroreﬂex responsiveness
1673
during dynamic exercise in humans, American Journal of Physiology -
1674
Heart and Circulatory Physiology 265 (1993). doi:10.1152/ajpheart.
1675
1993.265.6.h1928.
1676
[48] J. T. Potts, X. Shi, P. B. Raven, Cardiopulmonary baroreceptors mod-
1677
ulate carotid baroreﬂex control of heart rate during dynamic exercise
1678
in humans, American Journal of Physiology - Heart and Circulatory
1679
Physiology 268 (1995). doi:10.1152/ajpheart.1995.268.4.h1567.
1680
[49] S. Ogoh, W. L. Wasmund, D. M. Keller, A. O. Yurvati, K. M. Gal-
1681
lagher, J. H. Mitchell, P. B. Raven, Role of central command in carotid
1682
baroreﬂex resetting in humans during static exercise, Journal of Phys-
1683
iology 543 (2002) 349–364. doi:10.1113/jphysiol.2002.019943.
1684
[50] L. M. McDowall, R. A. Dampney, Calculation of threshold and satura-
1685
tion points of sigmoidal baroreﬂex function curves, American Journal of
1686
Physiology - Heart and Circulatory Physiology 291 (2006) 2003–2007.
1687
doi:10.1152/ajpheart.00219.2006.
1688
[51] S. Ogoh, J. P. Fisher, E. A. Dawson, M. J. White, N. H. Secher, P. B.
1689
Raven, Autonomic nervous system inﬂuence on arterial baroreﬂex con-
1690
trol of heart rate during exercise in humans, Journal of Physiology 566
1691
(2005) 599–611. doi:10.1113/jphysiol.2005.084541.
1692
[52] C. M. Heesch, Reﬂexes that control cardiovascular function, American
1693
Journal of Physiology - Advances in Physiology Education 22 (1999)
1694
234–244.
1695
[53] R. A. Dampney, Central neural control of the cardiovascular system:
1696
Current perspectives,
Advances in Physiology Education 40 (2016)
1697
283–296. doi:10.1152/advan.00027.2016.
1698
[54] A. Bevan, A. Honour, F. Stott, Direct arterial pressure recording in
1699
unrestricted man., Clinical Science 36 (1969) 329–344.
1700
[55] J. E. Theriault, L. Young, L. F. Barrett,
The sense of should: A
1701
biologically-based framework for modeling social pressure, Physics of
1702
Life Reviews 36 (2021) 100–136. URL: https://doi.org/10.1016/j.
1703
plrev.2020.01.004. doi:10.1016/j.plrev.2020.01.004.
1704
66

## Page 67

[56] P.
T.
Saunders,
J.
H.
Koeslag,
J.
A.
Wessels,
Integral
1705
Rein
Control
in
Physiology,
Journal
of
Theoretical
Biology
1706
194
(1998)
163–173.
URL:
https://www.sciencedirect.com/
1707
science/article/pii/S0022519398907469?via%3Dihub%0Ahttp:
1708
//linkinghub.elsevier.com/retrieve/pii/S0022519398907469%
1709
5Cnpapers2://publication/doi/10.1006/jtbi.1998.0746.
1710
doi:10.1006/JTBI.1998.0746.
1711
[57] P. T. Saunders, J. H. Koeslag, J. a. Wessels, Integral Rein Control in
1712
Physiology II: A General Model, Journal of Theoretical Biology (2000)
1713
1–13.
1714
[58] J. W. Sohn, W. K. Ho,
Cellular and systemic mechanisms for glu-
1715
cose sensing and homeostasis, Pﬂugers Archiv European Journal of
1716
Physiology 472 (2020) 1547–1561. doi:10.1007/s00424-020-02466-2.
1717
[59] I. Garzilli, S. Itzkovitz, Design principles of the paradoxical feedback
1718
between pancreatic alpha and beta cells, Scientiﬁc Reports 8 (2018)
1719
1–12. doi:10.1038/s41598-018-29084-4.
1720
[60] J. R. Speakman, D. A. Levitsky, D. B. Allison, M. S. Bray, J. M. De
1721
Castro, D. J. Clegg, J. C. Clapham, A. G. Dulloo, L. Gruer, S. Haw,
1722
J. Hebebrand, M. M. Hetherington, S. Higgs, S. A. Jebb, R. J. Loos,
1723
S. Luckman, A. Luke, V. Mohammed-Ali, S. O’Rahilly, M. Pereira,
1724
L. Perusse, T. N. Robinson, B. Rolls, M. E. Symonds, M. S. Westerterp-
1725
Plantenga, Set points, settling points and some alternative models:
1726
Theoretical options to understand how genes and environments com-
1727
bine to regulate body adiposity, DMM Disease Models and Mechanisms
1728
4 (2011) 733–745. doi:10.1242/dmm.008698.
1729
[61] B. M. Filippi, M. A. Abraham, J. T. Yue, T. K. Lam, Insulin and
1730
glucagon signaling in the central nervous system,
Reviews in En-
1731
docrine and Metabolic Disorders 14 (2013) 365–375. doi:10.1007/
1732
s11154-013-9258-4.
1733
[62] J. Hall, M. Hall, Guyton and Hall Textbook of Medical Physiology E-
1734
Book, Guyton Physiology, Elsevier Health Sciences, 2020. URL: https:
1735
//books.google.com/books?id=H1rrDwAAQBAJ.
1736
67

## Page 68

[63] M. K¨onig, S. Bulik, H. G. Holzh¨utter, Quantifying the contribution
1737
of the liver to glucose homeostasis: A detailed kinetic model of human
1738
hepatic glucose metabolism, PLoS Computational Biology 8 (2012).
1739
doi:10.1371/journal.pcbi.1002577.
1740
[64] T. Morville, K. Friston, D. Burdakov, H. R. Siebner, O. J. Hulme, The
1741
homeostatic logic of reward, bioRxiv (2018) 242974.
1742
[65] C. A. Zimmerman, Y. C. Lin, D. E. Leib, L. Guo, E. L. Huey, G. E.
1743
Daly, Y. Chen, Z. A. Knight, Thirst neurons anticipate the homeo-
1744
static consequences of eating and drinking, Nature 537 (2016) 680–
1745
684. URL: http://dx.doi.org/10.1038/nature18950. doi:10.1038/
1746
nature18950.
1747
[66] Y. Chen, Z. A. Knight, Making sense of the sensory regulation of hunger
1748
neurons, BioEssays 38 (2016) 316–324. doi:10.1002/bies.201500167.
1749
[67] C. A. Zimmerman, Z. A. Knight, Layers of signals that regulate ap-
1750
petite, Current opinion in neurobiology 64 (2020) 79–88.
1751
[68] K. C. Berridge, M. L. Kringelbach, Pleasure Systems in the Brain,
1752
Neuron 86 (2015) 646–664. URL: http://dx.doi.org/10.1016/j.
1753
neuron.2015.02.018. doi:10.1016/j.neuron.2015.02.018.
1754
[69] L. F. Barrett, A. B. Satpute, Large-scale brain networks in aﬀective
1755
and social neuroscience: towards an integrative functional architecture
1756
of the brain, Current opinion in neurobiology 23 (2013) 361–372.
1757
[70] L. M. Hackel, G. M. Larson, J. D. Bowen, G. A. Ehrlich, T. C. Mann,
1758
B. Middlewood, I. D. Roberts, J. Eyink, J. C. Fetterolf, F. Gonzalez,
1759
et al., On the neural implausibility of the modular mind: Evidence
1760
for distributed construction dissolves boundaries between perception,
1761
cognition, and emotion, Behavioral and Brain Sciences 39 (2016).
1762
[71] M. Keramati, B. Gutkin, Homeostatic reinforcement learning for in-
1763
tegrating reward collection and physiological stability, eLife 3 (2014).
1764
doi:10.7554/eLife.04811.001.
1765
[72] L. F. Barrett, The future of psychology: Connecting mind to brain,
1766
Perspectives on psychological science 4 (2009) 326–339.
1767
68

## Page 69

[73] K. A. Lindquist, L. F. Barrett, A functional architecture of the hu-
1768
man brain: emerging insights from the science of emotion, Trends in
1769
cognitive sciences 16 (2012) 533–540.
1770
[74] G. B. Carvalho, A. Damasio,
Interoception and the origin of feel-
1771
ings: A new synthesis, BioEssays 43 (2021) 1–11. doi:10.1002/bies.
1772
202000261.
1773
[75] Y. L. Boureau, P. Dayan, Opponency revisited: Competition and coop-
1774
eration between dopamine and serotonin, Neuropsychopharmacology
1775
36 (2011) 74–97. URL: http://dx.doi.org/10.1038/npp.2010.151.
1776
doi:10.1038/npp.2010.151.
1777
[76] W. Dabney, M. Rowland, M. G. Bellemare, R. Munos, Distributional
1778
reinforcement learning with quantile regression,
in: Thirty-Second
1779
AAAI Conference on Artiﬁcial Intelligence, 2018.
1780
[77] W. Dabney, Z. Kurth-Nelson, N. Uchida, C. K. Starkweather, D. Has-
1781
sabis, R. Munos, M. Botvinick,
A distributional code for value in
1782
dopamine-based reinforcement learning, Nature 577 (2020) 671–675.
1783
[78] A. S. Lowet, Q. Zheng, S. Matias, J. Drugowitsch, N. Uchida, Dis-
1784
tributional reinforcement learning in the brain,
Trends in Neuro-
1785
sciences 43 (2020) 980–997. URL: https://www.sciencedirect.com/
1786
science/article/pii/S0166223620301983.
doi:https://doi.org/
1787
10.1016/j.tins.2020.09.004.
1788
[79] C. Cosentino,
D. Bates,
Feedback Control in Systems Biology,
1789
CRC Press, 2011. URL: https://books.google.com/books?id=wk_
1790
RBQAAQBAJ.
1791
[80] B. S. Zanutto, M. E. Valentinuzzi, E. T. Segura,
Neural set point
1792
for the control of arterial pressure: Role of the nucleus tractus soli-
1793
tarius,
BioMedical Engineering Online 9 (2010) 1–13. doi:10.1186/
1794
1475-925X-9-4.
1795
[81] J. W. Osborn, J. D. Foss, Renal nerves and long-term control of arterial
1796
pressure, Comprehensive Physiology 7 (2017) 263–320. doi:10.1002/
1797
cphy.c150047.
1798
69

## Page 70

[82] R. C. Conant, W. R. Ashby, Every good regulator of a system must
1799
be a model of that system, International Journal of Systems Science 1
1800
(1970) 89–97. doi:10.1080/00207727008920220.
1801
[83] B. A. Francis, W. M. Wonham, The internal model principle of control
1802
theory, Automatica 12 (1976) 457–465. doi:10.1016/0005-1098(76)
1803
90006-6.
1804
[84] D. M. Wolpert, M. Kawato, Multiple paired forward and inverse models
1805
for motor control, Neural Networks 11 (1998) 1317–1329. doi:10.1016/
1806
S0893-6080(98)00066-5.
1807
[85] M. Kawato, Internal models for motor control and trajectory plan-
1808
ning, Current Opinion in Neurobiology 9 (1999) 718–727. doi:10.1016/
1809
S0959-4388(99)00028-8.
1810
[86] A. G. Feldman, Referent control of action and perception, 2015. doi:10.
1811
1007/978-1-4939-2736-4.
1812
[87] M. L. Latash, Laws of nature that deﬁne biological action and per-
1813
ception,
Physics of Life Reviews 36 (2021) 47–67. URL: https:
1814
//doi.org/10.1016/j.plrev.2020.07.007.
doi:10.1016/j.plrev.
1815
2020.07.007.
1816
[88] M. L. Latash, Motor synergies and the equilibrium-point hypothesis,
1817
Motor Control 14 (2010) 294–322. doi:10.1123/mcj.14.3.294.
1818
[89] A. G. Feldman, Active sensing without eﬀerence copy: Referent control
1819
of perception, Journal of Neurophysiology 116 (2016) 960–976. doi:10.
1820
1152/jn.00016.2016.
1821
[90] J. Merel, M. Botvinick, G. Wayne,
Hierarchical motor control in
1822
mammals and machines,
Nature Communications 10 (2019) 1–12.
1823
URL: http://dx.doi.org/10.1038/s41467-019-13239-6. doi:10.
1824
1038/s41467-019-13239-6.
1825
[91] H. Straka, J. Simmers, B. P. Chagnaud,
A New Perspective on
1826
Predictive Motor Signaling,
Current Biology 28 (2018) R232–R243.
1827
URL: https://doi.org/10.1016/j.cub.2018.01.033. doi:10.1016/
1828
j.cub.2018.01.033.
1829
70

## Page 71

[92] L. F. Barrett, B. L. Finlay, Concepts, goals and the control of survival-
1830
related behaviors,
Current opinion in behavioral sciences 24 (2018)
1831
172–179.
1832
[93] A. Leshinskaya, M. F. Wurm, A. Caramazza, Concepts of Actions and
1833
their Objects, in: The Cognitive Neurosciences, 2020, pp. 757–765.
1834
[94] D. M. Wolpert, K. G. Pearson, C. P. Ghez,
The Organization and
1835
Planning of Movement, in: Principles of Neuroscience, 5 ed., 2013, pp.
1836
743–767.
1837
[95] G. Hickok, The myth of mirror neurons: The real neuroscience of com-
1838
munication and cognition, WW Norton & Company, 2014.
1839
[96] A. Clark, Surﬁng uncertainty: Prediction, action, and the embodied
1840
mind, Oxford University Press, 2015.
1841
[97] J. W. Barter, H. H. Yin,
Achieving natural behavior in a robot
1842
using neurally inspired hierarchical perceptual control,
iScience
1843
24 (2021) 102948. URL: https://www.sciencedirect.com/science/
1844
article/pii/S2589004221009160.
doi:https://doi.org/10.1016/
1845
j.isci.2021.102948.
1846
[98] Y. Nakahira, Q. Liu, N. Bernat, T. Sejnowski, J. Doyle, Theoretical
1847
foundations for layered architectures and speed-accuracy tradeoﬀs in
1848
sensorimotor control, Proceedings of the American Control Conference
1849
2019-July (2019) 809–814. doi:10.23919/acc.2019.8814897.
1850
[99] G. Buzs´aki, The brain from inside out, Oxford University Press, 2019.
1851
[100] X. Gu, T. FitzGerald,
Interoceptive inference:
homeostasis and
1852
decision-making, Trends Cogn Sci 18 (2014) 269–70.
1853
[101] G. Pezzulo, F. Rigoli, K. J. Friston, Hierarchical Active Inference: A
1854
Theory of Motivated Control, Trends in Cognitive Sciences 22 (2018)
1855
294–306. URL: http://dx.doi.org/10.1016/j.tics.2018.01.009.
1856
doi:10.1016/j.tics.2018.01.009.
1857
[102] A. W. Corcoran, G. Pezzulo, J. Hohwy,
From allostatic agents to
1858
counterfactual cognisers: active inference, biological regulation, and
1859
the origins of cognition, Biology & Philosophy 35 (2020) 1–45.
1860
71

## Page 72

[103] Richard S. Sutton and Andrew G. Barto, Reinforcement Learning, Sec-
1861
ond Edition, 2018.
1862
[104] Y. Niv, Reinforcement learning in the brain, Journal of Mathematical
1863
Psychology 53 (2009) 139–154.
1864
[105] M. Colombo, Deep and beautiful. the reward prediction error hypoth-
1865
esis of dopamine, Studies in history and philosophy of science part C:
1866
Studies in history and philosophy of biological and biomedical sciences
1867
45 (2014) 57–67.
1868
[106] A. S. Lowet, Q. Zheng, S. Matias, J. Drugowitsch, N. Uchida, Distri-
1869
butional reinforcement learning in the brain, Trends in Neurosciences
1870
(2020).
1871
[107] M. Mangalam, D. G. Kelty-Stephen, Point estimates, Simpson’s para-
1872
dox, and nonergodicity in biological sciences, Neuroscience and Biobe-
1873
havioral Reviews 125 (2021) 98–107. URL: https://doi.org/10.
1874
1016/j.neubiorev.2021.02.017.
doi:10.1016/j.neubiorev.2021.
1875
02.017.
1876
[108] K. Friston, R. Adams, R. Montague, What is value-accumulated reward
1877
or evidence?, Frontiers in Neurorobotics 6 (2012) 1–25. doi:10.3389/
1878
fnbot.2012.00011.
1879
[109] K. M. Lee, F. Ferreira-Santos, A. B. Satpute, Predictive processing
1880
models and aﬀective neuroscience,
Neuroscience and Biobehavioral
1881
Reviews 131 (2021) 211–228. URL: https://doi.org/10.1016/j.
1882
neubiorev.2021.09.009. doi:10.1016/j.neubiorev.2021.09.009.
1883
[110] S. E. Dicarlo, V. S. Bishop, Onset of exercise shifts operating point
1884
of arterial baroreﬂex to higher pressures, American Journal of Phys-
1885
iology - Heart and Circulatory Physiology 262 (1992). doi:10.1152/
1886
ajpheart.1992.262.1.h303.
1887
[111] K. J. Friston, J. Daunizeau, J. Kilner, S. J. Kiebel, Action and be-
1888
havior: A free-energy formulation, Biological Cybernetics 102 (2010)
1889
227–260. doi:10.1007/s00422-010-0364-z.
1890
72

## Page 73

[112] K. Friston, S. Samothrakis, R. Montague, Active inference and agency:
1891
Optimal control without cost functions,
Biological Cybernetics 106
1892
(2012) 523–541. doi:10.1007/s00422-012-0512-8.
1893
[113] G. Williams, P. Drews, B. Goldfain, J. M. Rehg, E. A. Theodorou,
1894
Information theoretic model predictive control: Theory and applica-
1895
tions to autonomous driving, IEEE Transactions on Robotics 34 (2018)
1896
1603–1622.
1897
[114] S. Nasiriany, V. H. Pong, A. Nair, A. Khazatsky, G. Berseth,
1898
S. Levine, DisCo RL: Distribution-Conditioned Reinforcement Learn-
1899
ing for General-Purpose Policies, in: IEEE International Conference on
1900
Robotics and Automation, 2021. URL: http://arxiv.org/abs/2104.
1901
11707. arXiv:2104.11707.
1902
[115] R. Smith, J. F. Thayer, S. S. Khalsa, R. D. Lane,
The hierarchi-
1903
cal basis of neurovisceral integration, Neuroscience and Biobehavioral
1904
Reviews 75 (2017) 274–296. URL: http://doi.wiley.com/10.1029/
1905
2003GL019380. doi:10.1016/j.neubiorev.2017.02.003.
1906
[116] B. Millidge,
Deep active inference as variational policy gradients,
1907
Journal of Mathematical Psychology 96 (2020) 102348. URL: https:
1908
//doi.org/10.1016/j.jmp.2020.102348. doi:10.1016/j.jmp.2020.
1909
102348. arXiv:1907.03876.
1910
[117] M. Kirchhoﬀ, T. Parr, E. Palacios, K. Friston, J. Kiverstein,
The
1911
markov blankets of life: Autonomy, active inference and the free energy
1912
principle,
Journal of the Royal Society Interface 15 (2018). doi:10.
1913
1098/rsif.2017.0792.
1914
[118] M. V. Srinivasan, S. B. Laughlin, A. Dubs, Predictive coding: A fresh
1915
view of inhibition in the retina, Proceedings of the Royal Society of
1916
London - Biological Sciences 216 (1982) 427–459. doi:10.1098/rspb.
1917
1982.0085.
1918
[119] E. Todorov,
Optimal control theory,
Bayesian brain: probabilistic
1919
approaches to neural coding (2006) 268–298.
1920
[120] D. W. Stephens, J. R. Krebs, Foraging theory, Princeton University
1921
Press, 2019.
1922
73

## Page 74

[121] R. Shadmehr, A. A. Ahmed, Vigor: Neuroeconomics of Movement Con-
1923
trol, MIT Press, 2020.
1924
[122] S. Kobayashi, W. Schultz,
Inﬂuence of reward delays on responses
1925
of dopamine neurons, Journal of Neuroscience 28 (2008) 7837–7846.
1926
doi:10.1523/JNEUROSCI.1600-08.2008.
1927
[123] N. D. Daw, D. S. Touretzky, Behavioral considerations suggests an
1928
average reward TD model of the dopamine system, Neurocomputing
1929
32-33 (2000) 679–684. doi:10.1016/S0925-2312(00)00232-0.
1930
[124] R. Shadmehr, H. J. Huang, A. A. Ahmed, A representation of eﬀort in
1931
decision-making and motor control, Current biology 26 (2016) 1929–
1932
1934.
1933
[125] S. J. Kiebel, J. Daunizeau, K. J. Friston,
A Hierarchy of Time-
1934
Scales and the Brain,
PLoS Computational Biology 4 (2008)
1935
e1000209. URL: http://dx.doi.org/10.1371%252Fjournal.pcbi.
1936
1000209. doi:10.1371/journal.pcbi.1000209.
1937
[126] D. Koller, N. Friedman, Probabilistic graphical models: principles and
1938
techniques, MIT press, 2009.
1939
[127] G. M. Edelman, J. A. Gally, Degeneracy and complexity in biological
1940
systems, Proceedings of the National Academy of Sciences 98 (2001)
1941
13763–13768. URL: http://www.pnas.org/cgi/doi/10.1073/pnas.
1942
231499798. doi:10.1073/pnas.231499798.
1943
[128] K. J. Friston,
C. J. Price,
Degeneracy and redundancy in
1944
cognitive
anatomy,
Trends
in
Cognitive
Sciences
7
(2003)
1945
151–152.
URL:
https://www.sciencedirect.com/science/
1946
article/pii/S1364661303000548.
doi:https://doi.org/10.1016/
1947
S1364-6613(03)00054-8.
1948
[129] B. L. Finlay, R. Uchiyama,
Developmental mechanisms channel-
1949
ing cortical evolution,
Trends in Neurosciences 38 (2015) 69–
1950
76. URL: https://www.sciencedirect.com/science/article/pii/
1951
S0166223614002124.
doi:https://doi.org/10.1016/j.tins.2014.
1952
11.004.
1953
74

## Page 75

[130] M. Watter, J. T. Springenberg, J. Boedecker, M. Riedmiller, Embed
1954
to Control: a locally linear latent dynamics model for control from raw
1955
images, in: Advances in Neural Information Processing Systems, 2015.
1956
[131] K. Chua, R. Calandra, R. McAllister, S. Levine, Deep Reinforcement
1957
Learning in a Handful of Trials using Probabilistic Dynamics Models,
1958
in: Advances in Neural Information Processing Systems, volume 2018-
1959
Decem, 2018, pp. 4754–4765. arXiv:1805.12114.
1960
[132] P. Becker-Ehmck, M. Karl, J. Peters, P. van der Smagt,
Learning
1961
to Fly via Deep Model-Based Reinforcement Learning,
in: Fourth
1962
Machine Learning in Planning and Control of Robot Motion Workshop
1963
at International Conference on Robotics and Automation, 2020, pp. 1–
1964
14. URL: http://arxiv.org/abs/2003.08876. arXiv:2003.08876.
1965
[133] A. B. Satpute, K. A. Lindquist, The Default Mode Network’s Role
1966
in Discrete Emotion,
Trends in Cognitive Sciences 23 (2019) 851–
1967
864. URL: https://doi.org/10.1016/j.tics.2019.07.003. doi:10.
1968
1016/j.tics.2019.07.003.
1969
[134] R. Smith, R. Kuplicki, J. Feinstein, K. L. Forthman, J. L. Stewart,
1970
M. P. Paulus, T. . Investigators, S. S. Khalsa, A bayesian computa-
1971
tional model reveals a failure to adapt interoceptive precision estimates
1972
across depression, anxiety, eating, and substance use disorders, PLoS
1973
computational biology 16 (2020) e1008484.
1974
[135] R. Smith, R. Kuplicki, A. Teed, V. Upshaw, S. S. Khalsa,
Conﬁr-
1975
matory evidence that healthy individuals can adaptively adjust prior
1976
expectations and interoceptive precision estimates, in: International
1977
Workshop on Active Inference, Springer, 2020, pp. 156–164.
1978
[136] O. K. Harrison, L. Nanz, S. Marino, R. L¨uchinger, F. Hennel, A. J.
1979
Hess, S. K. Fraessle, S. Iglesias, F. Vinckier, F. H. Petzschner, et al.,
1980
Interoception of breathing and its relationship with anxiety, bioRxiv
1981
(2021).
1982
[137] M. J. Ramstead, M. D. Kirchhoﬀ, K. J. Friston, A tale of two densities:
1983
active inference is enactive inference, Adaptive Behavior 28 (2020) 225–
1984
239. doi:10.1177/1059712319862774.
1985
75

## Page 76

[138] D. Braun, A. Nagengast, D. Wolpert,
Risk-sensitivity in sen-
1986
sorimotor control,
Frontiers in Human Neuroscience 5 (2011)
1987
1. URL: https://www.frontiersin.org/article/10.3389/fnhum.
1988
2011.00001. doi:10.3389/fnhum.2011.00001.
1989
[139] Y.
Niv,
J.
A.
Edlund,
P.
Dayan,
J.
P.
O’Doherty,
Neu-
1990
ral
prediction
errors
reveal
a
risk-sensitive
reinforcement-
1991
learning
process
in
the
human
brain,
Journal
of
Neuro-
1992
science
32
(2012)
551–562.
URL:
https://www.jneurosci.
1993
org/content/32/2/551.
doi:10.1523/JNEUROSCI.5498-10.2012.
1994
arXiv:https://www.jneurosci.org/content/32/2/551.full.pdf.
1995
[140] A. A. Faisal, L. P. Selen, D. M. Wolpert, Noise in the nervous system,
1996
Nature reviews neuroscience 9 (2008) 292–303.
1997
[141] S. G. Manohar, T. T.-J. Chong, M. A. Apps, A. Batla, M. Stamelou,
1998
P. R. Jarman, K. P. Bhatia, M. Husain, Reward pays the cost of noise
1999
reduction in motor and cognitive control, Current Biology 25 (2015)
2000
1707–1716.
2001
[142] J. P. Gallivan, C. S. Chapman, D. M. Wolpert, J. R. Flanagan,
2002
Decision-making in sensorimotor control,
Nature Reviews Neu-
2003
roscience 19 (2018) 519–534. URL: http://dx.doi.org/10.1038/
2004
s41583-018-0045-9. doi:10.1038/s41583-018-0045-9.
2005
[143] M. K. McBeath, D. M. Shaﬀer, M. K. Kaiser,
How baseball out-
2006
ﬁelders determine where to run to catch ﬂy balls, Science 268 (1995)
2007
569–573.
URL:
https://science.sciencemag.org/content/268/
2008
5210/569https://science.sciencemag.org/content/268/5210/
2009
569.abstract. doi:10.1126/science.7725104.
2010
[144] J. P. Scholz, G. Sch¨oner, The uncontrolled manifold concept: Identify-
2011
ing control variables for a functional task, Experimental Brain Research
2012
126 (1999) 289–306. doi:10.1007/s002210050738.
2013
[145] A. Clark,
Whatever next?
Predictive brains, situated agents, and
2014
the future of cognitive science,
Behavioral and Brain Sciences
2015
36 (2013) 181–204. URL: http://www.journals.cambridge.org/
2016
abstract_S0140525X12000477.
doi:10.1017/S0140525X12000477.
2017
arXiv:0140-525X.
2018
76

## Page 77

[146] R. Bogacz,
A tutorial on the free-energy framework for modelling
2019
perception and learning,
Journal of Mathematical Psychology 76
2020
(2017) 198–211. URL: http://dx.doi.org/10.1016/j.jmp.2015.11.
2021
003. doi:10.1016/j.jmp.2015.11.003.
2022
[147] B. Millidge,
A. Tschantz,
C. L. Buckley,
Whence the Ex-
2023
pected Free Energy?,
Neural Computation 33 (2021) 447–482.
2024
arXiv:arXiv:2004.08128v3.
2025
[148] S. Chatterjee, P. Diaconis,
The sample size required in importance
2026
sampling, Annals of Applied Probability 28 (2018) 1099–1135. doi:10.
2027
1214/17-AAP1326. arXiv:1511.01437.
2028
[149] S. Still, D. A. Sivak, A. J. Bell, G. E. Crooks, Thermodynamics of
2029
prediction,
Physical Review Letters 109 (2012) 1–5. doi:10.1103/
2030
PhysRevLett.109.120604. arXiv:1203.3271.
2031
[150] H. J. Kappen,
Path integrals and symmetry breaking for optimal
2032
control theory,
Journal of Statistical Mechanics:
Theory and Ex-
2033
periment 11011 (2005) 205–229. doi:10.1088/1742-5468/2005/11/
2034
P11011. arXiv:0505066.
2035
[151] A. M. Bastos, W. M. Usrey, R. A. Adams, G. R. Mangun, P. Fries,
2036
K. J. Friston, Canonical microcircuits for predictive coding., Neuron
2037
76 (2012) 695–711. doi:10.1016/j.neuron.2012.10.038.
2038
[152] B. Belousov, G. Neumann, C. A. Rothkopf, J. Peters, Catching heuris-
2039
tics are optimal control policies, in: Advances in Neural Information
2040
Processing Systems, 2016.
2041
[153] B. A. Mitchell, N. Lauharatanahirun, J. O. Garcia, N. Wymbs,
2042
S. Grafton, J. M. Vettel, L. R. Petzold,
A minimum free energy
2043
model of motor learning, Neural Computation 31 (2019) 1945–1963.
2044
doi:10.1162/neco_a_01219.
2045
[154] P. Piray, N. Daw,
Linear reinforcement learning: Flexible reuse of
2046
computation in planning, grid ﬁelds, and cognitive control (2019).
2047
doi:10.1101/856849.
2048
[155] K. Friston, F. Rigoli, D. Ognibene, C. Mathys, T. Fitzgerald, G. Pez-
2049
zulo, Active inference and epistemic value, Cognitive Neuroscience 6
2050
77

## Page 78

(2015) 187–224. URL: http://dx.doi.org/10.1080/17588928.2015.
2051
1020053. doi:10.1080/17588928.2015.1020053.
2052
[156] M. Allen, A. Levy, T. Parr, K. J. Friston, In the body’s eye: the com-
2053
putational anatomy of interoceptive inference, BioRxiv (2019) 603928.
2054
[157] K. Kobayashi, M. Hsu, Common neural code for reward and infor-
2055
mation value, Proceedings of the National Academy of Sciences 116
2056
(2019) 13061–13066.
2057
[158] A. Tschantz, L. Barca, D. Maisto, C. L. Buckley, A. Seth, G. Pezzulo,
2058
Simulating homeostatic, allostatic and goal-directed forms of intero-
2059
ceptive control using active inference, bioRxiv (2021).
2060
[159] K. E. Stephan, Z. M. Manjaly, C. D. Mathys, L. A. Weber, S. Paliwal,
2061
T. Gard, M. Tittgemeyer, S. M. Fleming, H. Haker, A. K. Seth, et al.,
2062
Allostatic self-eﬃcacy:
a metacognitive theory of dyshomeostasis-
2063
induced fatigue and depression, Frontiers in human neuroscience 10
2064
(2016) 550.
2065
[160] K. Friston, T. Fitzgerald, F. Rigoli, P. Schwartenbeck, G. Pezzulo,
2066
Active Inference: a Process Theory, Neural Computation 29 (2017)
2067
1–49. URL: http://arxiv.org/abs/1206.1275. doi:10.1162/NECO.
2068
arXiv:1206.1275.
2069
[161] M. Boerlin, C. K. Machens, S. Deneve, Predictive Coding of Dynamical
2070
Variables in Balanced Spiking Networks, PLoS Computational Biol-
2071
ogy 9 (2013) 1–16. URL: http://dx.doi.org/10.1371%252Fjournal.
2072
pcbi.1003258. doi:10.1371/journal.pcbi.1003258.
2073
[162] M. W. Spratling, A review of predictive coding algorithms, Brain and
2074
Cognition 112 (2017) 92–97. doi:10.1016/j.bandc.2015.11.003.
2075
[163] J. Kadmon, J. Timcheck, S. Ganguli,
Predictive coding in bal-
2076
anced neural networks with noise, chaos and delays,
in: Advances
2077
in Neural Information Processing Systems, NeurIPS, 2020, pp. 1–12.
2078
arXiv:2006.14178.
2079
[164] J. P. Gallivan, L. Logan, D. M. Wolpert, J. R. Flanagan,
Parallel
2080
speciﬁcation of competing sensorimotor control policies for alternative
2081
78

## Page 79

action options, Nature Neuroscience 19 (2016) 320–326. doi:10.1038/
2082
nn.4214.
2083
[165] L. F. Barrett, K. S. Quigley, P. Hamilton, An active inference theory of
2084
allostasis and interoception in depression, Philosophical Transactions
2085
of the Royal Society B: Biological Sciences 371 (2016). doi:10.1098/
2086
rstb.2016.0011.
2087
[166] A. N. Sanborn,
Types of approximation for probabilistic cogni-
2088
tion:
Sampling and variational,
Brain and Cognition 112 (2017)
2089
98–101. URL: https://www.sciencedirect.com/science/article/
2090
pii/S0278262615300038.
doi:https://doi.org/10.1016/j.bandc.
2091
2015.06.008, perspectives on Human Probabilistic Inferences and the
2092
’Bayesian Brain’.
2093
[167] P. Cisek, Cortical mechanisms of action selection: The aﬀordance com-
2094
petition hypothesis, Philosophical Transactions of the Royal Society
2095
B: Biological Sciences 362 (2007) 1585–1599. doi:10.1098/rstb.2007.
2096
2054.
2097
[168] P. Cisek, J. F. Kalaska,
Neural mechanisms for interacting with a
2098
world full of action choices, Annual Review of Neuroscience 33 (2010)
2099
269–298. doi:10.1146/annurev.neuro.051508.135409.
2100
[169] S. Thijssen, H. J. Kappen, Path integral control and state-dependent
2101
feedback,
Physical Review E - Statistical, Nonlinear, and Soft
2102
Matter Physics 91 (2015) 1–7. doi:10.1103/PhysRevE.91.032104.
2103
arXiv:1406.4026.
2104
[170] H. J. Kappen, H. C. Ruiz, Adaptive Importance Sampling for Control
2105
and Inference,
Journal of Statistical Physics 162 (2016) 1244–1266.
2106
doi:10.1007/s10955-016-1446-7. arXiv:1505.01874.
2107
[171] S. A. Mench´on, H. J. Kappen,
Learning eﬀective state-feedback
2108
controllers through eﬃcient multilevel importance samplers,
Inter-
2109
national Journal of Control 92 (2019) 2776–2783. URL: https://
2110
doi.org/10.1080/00207179.2018.1459857. doi:10.1080/00207179.
2111
2018.1459857.
2112
[172] K. L. Stachenfeld,
M. M. Botvinick,
S. J. Gershman,
Hip-
2113
pocampus as predictive map,
Nature neuroscience 28 (2017)
2114
79

## Page 80

391–397. URL: http://dx.doi.org/10.1038/nn.4650. doi:10.1017/
2115
CBO9781107415324.004. arXiv:arXiv:1011.1669v3.
2116
[173] N. D. Daw, S. J. Gershman, I. Momennejad, E. M. Russek, M. M.
2117
Botvinick, Predictive representations can link model-based reinforce-
2118
ment learning to model-free mechanisms, volume 13, 2017. doi:10.
2119
1371/journal.pcbi.1005768. arXiv:arXiv:1612.00429v2.
2120
[174] D. M. Wolpert, R. C. Miall, M. Kawato, Internal models in the cere-
2121
bellum, Trends in cognitive sciences 2 (1998) 338–347.
2122
[175] C. Hull, Prediction signals in the cerebellum: beyond supervised motor
2123
learning, Elife 9 (2020) e54073.
2124
[176] R. L. Buckner,
The serendipitous discovery of the brain’s default
2125
network,
NeuroImage 62 (2012) 1137–1145. URL: https://www.
2126
sciencedirect.com/science/article/pii/S1053811911011992.
2127
doi:https://doi.org/10.1016/j.neuroimage.2011.10.035,
20
2128
YEARS OF fMRI.
2129
[177] Y. Katsumi, N. Kamona, J. Zhang, J. G. Bunce, J. B. Hutchinson,
2130
M. Yarossi, E. Tunik, K. S. Quigley, B. C. Dickerson, L. F. Barrett,
2131
Functional connectivity gradients as a common neural architecture for
2132
predictive processing in the human brain, BioRxiv (2021).
2133
[178] R. S. Marken, et al., Controlled variables: Psychology as the center
2134
ﬁelder views it, American Journal of Psychology 114 (2001) 259–282.
2135
[179] H. H. Yin, Restoring purpose in behavior, in: Computational and
2136
robotic models of the hierarchical organization of behavior, Springer,
2137
2013, pp. 319–347.
2138
[180] T. Hosoya, S. A. Baccus, M. Meister, Dynamic predictive coding by
2139
the retina, Nature 436 (2005) 71–77. doi:10.1038/nature03689.
2140
[181] B. Liu, A. Hong, F. Rieke, M. B. Manookin,
Predictive en-
2141
coding of motion begins in the primate retina,
Nature Neuro-
2142
science 24 (2021) 1280–1291. URL: http://dx.doi.org/10.1038/
2143
s41593-021-00899-1. doi:10.1038/s41593-021-00899-1.
2144
80

## Page 81

[182] N. Qian, J. Zhang, Neuronal Firing Rate As Code Length: a Hypoth-
2145
esis,
Computational Brain & Behavior (2019) 34–53. doi:10.1007/
2146
s42113-019-00028-z.
2147
[183] B. R. Dworkin, Learning and physiological regulation, University of
2148
Chicago Press, 1993.
2149
[184] M. Cabanac, Physiological Role of Pleasure, Science (1971) 1103–1107.
2150
[185] L. F. Barrett, E. Bliss-Moreau, Aﬀect as a psychological primitive,
2151
Advances in experimental social psychology 41 (2009) 167–218.
2152
[186] C. Klein, What do predictive coders want?, Synthese 195 (2018) 2541–
2153
2557.
2154
[187] O.
Peters,
The
ergodicity
problem
in
economics,
Nature
2155
Physics 15 (2019) 1216–1221. URL: http://dx.doi.org/10.1038/
2156
s41567-019-0732-0. doi:10.1038/s41567-019-0732-0.
2157
[188] K. Friston, The free-energy principle: a uniﬁed brain theory?, Nature
2158
Reviews Neuroscience 11 (2010) 127–138. doi:10.1038/nrn2787.
2159
[189] S. Den`eve, C. K. Machens,
Eﬃcient codes and balanced networks,
2160
Nature Neuroscience 19 (2016) 375–382. doi:10.1038/nn.4243.
2161
[190] Y. Huang, R. P. Rao, Predictive coding, Wiley Interdisciplinary Re-
2162
views: Cognitive Science 2 (2011) 580–593.
2163
[191] J. Zhang, O. Abiose, Y. Katsumi, A. Touroutoglou, B. C. Dicker-
2164
son, L. F. Barrett, Intrinsic Functional Connectivity is Organized as
2165
Three Interdependent Gradients,
Scientiﬁc Reports 9 (2019) 1–14.
2166
URL: http://dx.doi.org/10.1038/s41598-019-51793-7. doi:10.
2167
1038/s41598-019-51793-7.
2168
[192] M. Andrews,
The math is not the territory:
navigating the
2169
free
energy
principle,
Biology
&
Philosophy
36
(2021)
1–
2170
19. URL: https://doi.org/10.1007/s10539-021-09807-0. doi:10.
2171
1007/s10539-021-09807-0.
2172
81

## Page 82

[193] S. H. Yeo, D. W. Franklin, D. M. Wolpert, When Optimal Feedback
2173
Control Is Not Enough: Feedforward Strategies Are Required for Op-
2174
timal Control with Active Sensing, PLoS Computational Biology 12
2175
(2016) 1–22. doi:10.1371/journal.pcbi.1005190.
2176
[194] R. A. Adams, S. Shipp, K. J. Friston,
Predictions not com-
2177
mands:
Active inference in the motor system,
Brain Structure
2178
and Function 218 (2013) 611–643. doi:10.1007/s00429-012-0475-5.
2179
arXiv:arXiv:1011.1669v3.
2180
[195] W. Penny, K. Stephan, A Dynamic Bayesian Model of Homeostatic
2181
Control, Adaptive and Intelligent Systems (2014) 60–69.
2182
[196] W.
James,
The
principles
of
psychology,
se
-
2
vol
ed.,
2183
Henry Holt and Company,
New York,
NY, USA, 1890. URL:
2184
http://link.library.utoronto.ca/eir/EIRdetail.cfm?
2185
Resources__ID=1117305&T=F&Vol=1.
2186
[197] E. Todorov, Finding the most likely trajectories of optimally-controlled
2187
stochastic systems, IFAC Proceedings Volumes (IFAC-PapersOnline)
2188
44 (2011) 4728–4734. doi:10.3182/20110828-6-IT-1002.01704.
2189
82

## Page 83

A. Glossary
2190
advantage function A function quantifying the relative decision value of
2191
visiting a given state, compared to the (estimated) time-average decision
2192
value across the course of a behavior. 48
2193
allostasis Brain-centered predictive regulation in which the brain anticipates
2194
the needs of the body and attempts to meet those needs before they arise. 4
2195
control error The diﬀerence between a measured or actual state and the
2196
reference state. 24
2197
controller A physical system whose behavior transforms signals encoding a
2198
reference trajectory into signals encoding controls to drive a plant. 20
2199
controls A signal or signals that drive the behavior of a plant by changing
2200
its state. 21
2201
control theory The engineering discipline of driving a physical system to-
2202
wards a desired trajectory. 5, 20
2203
disturbance An outside factor that can disrupt the state of a physical sys-
2204
tem. 21
2205
ergodicity A condition of a stochastic system, or a probabilistic model of
2206
a system, in which averaging together a series of measurements taken over
2207
time is equivalent to averaging together the same number of measurements
2208
taken independently at the same time. 30
2209
exaﬀerent Aﬀerent sensory signals arising from causes external to the body
2210
or outside the physiological control of the nervous system. 25
2211
exteroception The set of processes by which the nervous system takes in,
2212
integrates, and infers the causes of signals from outside the body. 3
2213
feedback control The adjustment of controls in real time based on mea-
2214
surements of plant state fed back into the controller. 4, 22, 24, 46
2215
ﬂow A variable in a (physiological) dynamical system that represents the
2216
rate of a process, counted in the ratio of physical units to temporal units.
2217
controlled process A particular ﬂow variable that is manipulated by
2218
homeostatic or allostatic mechanisms to maintain the value of a regulated
2219
variable within a desired range. 7, 8, 14
2220
generative model A probability model of the joint distribution over unob-
2221
served decision variables, and observed variables given the unobserved deci-
2222
sion variables, from which novel instances can be sampled. 12, 38
2223
83

## Page 84

internal model A physical system that partially and approximately en-
2224
codes the dynamical structure of the plant to be controlled, or potentially a
2225
probability distribution over such structures. 3, 4, 23
2226
forward model An internal model that makes predictions forwards in
2227
time, on the basis of a present state. 23, 46
2228
inverse model An internal model that makes predictions backwards in
2229
time, on the basis of an estimated or desired future state. 23
2230
interoception The set of processes by which the nervous system takes in,
2231
integrates, and makes meaning of sensory signals originating within the body.
2232
3
2233
measurement A signal fed back from the plant to inform the controller of
2234
the plant state. 22
2235
noise Randomness or uncertainty intrinsic to physical systems which cannot
2236
be measured or controlled at an inﬁnitely ﬁne scale..
2237
measurement noise Randomness or uncertainty intrinsic to the instru-
2238
ments or sensors that take measurements and transmit them to the con-
2239
troller. 23
2240
process noise Randomness or uncertainty intrinsic to the plant as a phys-
2241
ical system. 23
2242
objective function A function from actual or estimated plant states to
2243
real numbers, in which higher numbers denote better agreement with the
2244
reference trajectory. 28
2245
operating point The point on a response curve at which the response avail-
2246
able to a local perturbation is greatest, often but not necessarily found at
2247
the center parent. 10
2248
plant A physical system to be controlled. 20
2249
prediction error The diﬀerence between a measurement or actual state,
2250
and the predictive estimate of that state. 23
2251
probabilistic graphical model A probability model in which the nodes and
2252
arrows of a graph express the conditional independence structure between
2253
random variables see. 42
2254
reaﬀerent Aﬀerent sensory signals arising from the consequences of move-
2255
ments or self-caused physiological changes. 25
2256
84

## Page 85

reference distribution A probability distribution whose probability mass
2257
or density at each point corresponds to the relative robustness of a physio-
2258
logical controller to perturbations from that point. 36
2259
reference trajectory The desired trajectory of evolution through a state-
2260
space for plant behavior over time. 20
2261
response curve The plotted curve, usually S-shaped, showing a response
2262
to a stimulus as a function of the stimulus quantity or intensity. 9
2263
capacity curve The response curve of a centrally regulated physiologi-
2264
cal variable or reﬂex, which compels a central regulatory response when
2265
dysregulated. 9
2266
generalized capacity curve The capacity curve of a controlled physi-
2267
ological ﬂow, with an inﬂection point not identical to its center. 15
2268
gain The parameter to a response curve determining its slope around the
2269
central point. Greater gain implies a smaller distance to an asymptote and
2270
a narrower adaptive range. 9
2271
saturation value The value of an input variable (such as a regulated vari-
2272
able) for which a process (such as a controlled variable’s underlying process)
2273
can yield no further increase in response. 9
2274
set point Fixed, speciﬁc points in the quantitative state-space of physiolog-
2275
ical variable to which regulatory systems work to return that variable. 4,
2276
7
2277
settling point The point at which a stock-and-ﬂow system’s stock reser-
2278
voir settles for any given level of the passively unregulated inﬂow or outﬂow
2279
variables. 14
2280
settling range A range throughout which a regulated variable can settle
2281
freely under physiologically unregulated (but perhaps behaviorally regulated)
2282
inﬂow and outﬂow, without triggering an active physiological response. see
2283
settling point, 7
2284
stability A property of the coupled dynamics of a controller and a plant,
2285
under which control error will eventually shrink arbitrarily close to zero after
2286
a disturbance.. 24
2287
state A vector of real numbers that determine how plant behavior will evolve
2288
over time. 21
2289
state estimate Estimates of plant state based on measurements, including
2290
measurements accumulated over time. 23
2291
stochastic optimal control A variety of control theory in which we model
2292
all forms of noise and uncertainty using probability distributions, and write
2293
85

## Page 86

the reference trajectory in terms of ﬁnding the maximum of a function of the
2294
estimated plant state. 28
2295
stock A variable in a (physiological) dynamical system that represents a
2296
quantity, counted in physical units.
2297
regulated resource A particular stock variable that is maintained at or
2298
near a stable level by homeostatic or allostatic mechanisms in the body. 6,
2299
8, 14
2300
threshold value The value of an input variable (such as a regulated variable)
2301
for which a process (such as a controlled variable’s underlying process) can
2302
yield no further reduction in response. 9
2303
transfer function The ratio of a system output to its input, written in the
2304
time-independent frequency domain via a mathematical transformation. 9
2305
value function The probabilistic average, over estimated plant states, of
2306
the sum of objective function values into the indeﬁnite future. 28, 35, 53
2307
Bellman equation Equation that deﬁnes the optimal value function re-
2308
cursively over timesteps. 28, 44
2309
viscerosensory signaling Aﬀerent sensory signaling from the innervated
2310
viscera. 3
2311
B. How ergodicity interacts with control
2312
B.1. Ergodicity: whether uncertainty and noise make a diﬀerence over time
2313
The concept of ergodicity formalizes the equivalence between present and
future uncertainty or noise. In an ergodic system, averaging together a series
of measurements taken over time is equivalent to averaging together the same
number of measurements taken simultaneously with separate instruments. If
we were to assume an objective function f(x) under an ergodic probability
model p(xt), we would write that
lim
T→∞Ep
"
1
T
T
X
t=1
f(xt)
#
= Ep(xt) [f(xt)] .
(B.1)
This equation says that taking individual measurements f(xt) over any hy-
2314
pothetical period of time T and averaging them together (the left side of the
2315
equation) will yield the same result as just calculating the average measure-
2316
ment immediately (the right side of the equation).
2317
86

## Page 87

Conceptually, if we would like to know the average speed at which a
2318
particular kind of car travels on a highway, we could either track a single such
2319
vehicle over an extended period of time, or measure the speed of multiple
2320
vehicles (of the same kind) at the same time. In either case, as long as we took
2321
suﬃciently many measurements, we would obtain the same result, whether
2322
we calculate by dividing by time or by the number of vehicles. However,
2323
the very obscurity of this thought experiment should hint to us that many
2324
real-world measurements are not ergodic.
2325
Situations that are not ergodic include those with periodic structure, or
2326
with irreversible changes. Our real lives are, therefore, ﬁlled with non-ergodic
2327
decisions to make: the cycles of day and night are non-ergodic; our develop-
2328
ment and aging processes are non-ergodic; injury and death are non-ergodic.
2329
Insofar as our internal environment has its own cycles (breathing, heartbeat,
2330
eating and drinking, etc.) it too is non-ergodic. The earliest brains con-
2331
tained body-clocks that synchronized bodily cycles to environmental cycles
2332
[23]; they were non-ergodic as well. This is why we invested the extra ef-
2333
fort above of detailing a variety of control theory able to model non-ergodic
2334
decision-making.
2335
In contrast, many typical behavioral experiments involve their partici-
2336
pants in ergodic decision-making problems: we choose as experimenters to
2337
treat averaging within-participant measurements across time as equivalent to
2338
averaging between-participant measurements. In fact, an experimental par-
2339
ticipant can become fatigued, bored, excited, hungry, or thirsty through the
2340
course of the experiment. If given food and drink, they can cycle between
2341
hunger, satiation, and then hunger again. Assuming ergodicity in experi-
2342
mental design implies ignoring all the bodily and environmental factors that
2343
we do not design, and which do not conform to our assumption.
2344
This has practical implications for decision-making processes in the brain,
2345
as well. Only in an ergodic problem can the brain rightfully equate averag-
2346
ing over the history of a real behavior with averaging over some population
2347
of mental simulations. This is why decision-making often involves mental
2348
simulations over the entire course of a possible behavior, allowing the brain
2349
to account for cyclical or irreversible events. In fact, when we give people
2350
non-ergodic decision making problems in experiments, the evidence suggests
2351
subjects may solve them “the right way”, imagining the temporal course of
2352
possible futures [187].
2353
87

## Page 88

B.2. Formulating perception and control ergodically leads to the Free Energy
2354
Principle (FEP)
2355
The brain’s internal model allows it to regulate its body in a world
2356
full of uncertainty by means of visceromotor commands, obtaining feedback
2357
by anticipating the commands’ viscerosensory consequences as interoceptive
2358
predictions. These interoceptive predictions implement “top-down” sensory
2359
simulations, fashioned from past experiences, that are continually compared
2360
against information received from the viscerosensory surfaces about the ac-
2361
tual state of the body in the world.
2362
These hypotheses can be integrated into an emerging theoretical con-
2363
sensus, dubbed predictive processing [17, 188, 145, 189, 20]. “Top down”
2364
sensory predictions continuously anticipate events within the body and out-
2365
side it that are sensed via its sensory surfaces. Sensory prediction signals
2366
cascade across multiple gradients within the brain, including across the cere-
2367
bral cortex [190, 191], cerebellum [174, 175], and hippocampus [10], as well
2368
as across all levels of the neuraxis, involving hypothalamus, basal ganglia,
2369
superior colliculus and various midbrain and brainstem structures [26]. In
2370
fact, it is possible that every sensory neuron, in eﬀect, receives some form
2371
of prediction signalling from some of the neurons projecting to it, and sends
2372
prediction errors23 to other neurons via its own projections [189]. “Bottom-
2373
up” information coming from the sensory surfaces (such as the retina, the
2374
olfactory bulb, and the lamina I spinothalamic tract) acts as sensory pre-
2375
diction error signals and is visualized as the dashed arrows in Figure 6. In
2376
this way, the brain continuously maintains a simulation of the sensory en-
2377
vironment inside the body, as well as the relevant aspects of the sensory
2378
environment outside the body, and updates that running simulation accord-
2379
ing to computed error. The updated simulations constitute approximately
2380
optimal posterior inferences about the likely causes of sensory events.
2381
Among predictive processing hypotheses of brain function, the free-energy
principle (FEP) has enjoyed a particular popularity [188, 111, 192]. Under
the ergodic assumptions of the Free-Energy Principle as formulated by Fris-
ton et al. [111], organisms are hypothesized to minimize the entropy of their
23Formally, score functions, the gradients of a log-likelihood.
88

## Page 89

sensory outcomes
H(o) = lim
T→∞−1
T
Z T
0
dt log p(o(t))
(B.2)
= −log
Z
ds p(o(t), s(t)) ,
(B.3)
where p(o(t), s(t)) is interpreted as a generative model of sensory outcomes
2382
o(t) with hidden variables s(t), evolving in continuous time. Note that the
2383
ﬁrst integral is a time average (denoted by dt) and the second an ensemble
2384
average (denoted by ds). The authors of Friston et al. [111] propose that
2385
organisms carry out this task by minimizing an upper bound to the sen-
2386
sory entropy, called the variational free-energy, which also appears in related
2387
predictive-coding models of perception.
2388
The equivalence of the time-average in Equation B.2 and the sample av-
2389
erage in Equation B.3 is precisely the assumption of ergodicity discussed in
2390
B.1. This assumption renders the time-average equivalent to the instanta-
2391
neous sample-average, making any one moment in time as good as any other
2392
for purposes of optimizing the free energy (or the entropy). Ergodicity also
2393
implies there exists a long-run stationary distribution, with no dependence
2394
on the start state or the particular sequencing of states s(t) across time.
2395
Under such assumptions, we can formulate an extraordinarily elegant
control formalism just by writing the sensory outcomes as functions of action
a(t), yielding an objective function
H(o) = −log
Z
ds p(o(t, a(t)), s(t)) ,
and a variational bound in terms of approximate posterior beliefs q(s(t)) and
their “free energy” F,
−log p(o(t)) ≤F [q(s(t)), a(t)] .
The variational bound can then be used as a proxy for the true objective,
2396
and implies that action should descend the gradient of free energy to min-
2397
imize long-run sensory entropy. As a side-eﬀect of giving action the same
2398
objective functional as sensory prediction, this active inference formulation
2399
under the free-energy principle implies a (partial, contextual) equivalence
2400
between precision and value. Accumulating evidence becomes the only true
2401
89

## Page 90

good, while losing it becomes the only true ill, and precision is the parameter
2402
whose optimization most easily aﬀords increasing evidence. Precision here is
2403
mathematical equivalent (up to some constant factors) to the gain or inverse-
2404
tolerance we described as a parameter to capacity curves in Section 2.2. We
2405
employ the separate terminology to make sure it is understood that precision
2406
measures the conﬁdence of a probabilistic estimate of some quantity, while
2407
the gain or tolerance measures the steepness or shallowness of a regulatory
2408
response.
2409
Within this paradigm, active inference modeling has taken two general
2410
forms. Motor active inference (mActIf) tends to assume (local) ergodicity, so
2411
that local hill-climbing on the steady-state density becomes the best control
2412
strategy. In terms of classical control theory, when the reference signal is a
2413
set-point and disturbances are independently random across time, reactive
2414
behavior and homeostatic reﬂex arcs will suﬃce to maintain optimal regula-
2415
tion of physiology. In contrast, decision active inference (dActInf) maintains
2416
the appearance of ergodic homeostasis within the internal environment by
2417
writing a homeostatic distribution or “prior preferences” p(o | m) (the nota-
2418
tion of conditioning on m to write prior preferences comes from Friston et al.
2419
[112]) and then using predictive decision-making to make internal states con-
2420
form to that distribution.
2421
Under decision active inference, mental simulations “try out” poten-
2422
tial policies, considering their eﬀects over a ﬁnite time horizon, and poli-
2423
cies thereby compete to control action based on their expected free energy.
2424
dActInf thus implements what control engineers would call model-predictive
2425
control with an information-theoretic objective [113]. Similarly, the “prior
2426
preferences” function as what we would call homeostatic set-points and tol-
2427
erances, as addressed in Stephan et al. [159], Corcoran and Hohwy [43],
2428
Pezzulo et al. [101], and many similar works. Under ergodic assumptions,
2429
time-averaging may be invoked to interpret all physiological changes as (sur-
2430
vivable) deviations from ﬁxed homeostatic set-points with ﬁxed tolerances.
2431
Ergodicity yields an especially elegant formulation of control because it
2432
collapses the distinction between information from the past and information
2433
from the future. The precise reason that stochastic optimal control problems
2434
are hard to solve is that computing the true optimal decision require knowl-
2435
edge of the future – not estimates, knowledge. Both mathematically and
2436
intuitively, you cannot really know you have chosen the best course of action
2437
without knowing the course of future events ahead of time. Without that
2438
knowledge, the best that any real controller, or brain, can do is to estimate
2439
90

## Page 91

the necessary quantities using all information available, make corrections as
2440
new information reveals itself, and wait until the notional end of a behavioral
2441
episode to evaluate performance retrospectively. Even small errors or mis-
2442
estimates compound, the further into the future you try to predict, because
2443
they cannot be corrected online by present sense-data.
Unfortunately, a
2444
stochastic optimal control problem of the sort implied by the time-averaging
2445
we discussed in Section 4.2 requires prediction indeﬁnitely far into the future.
2446
Of course, this is what the brain’s internal model is for: reﬁning infor-
2447
mation contained in past sensory signals into the optimal estimate of the
2448
future. The optimal estimate of the future will probably still be oﬀby some
2449
amount, but it nonetheless represents the best possible estimate that can be
2450
made given the information available. The actual brain never makes a truly
2451
optimal estimate, of course: it approximates the optimal estimate, eﬀectively
2452
approximating an approximation of the unavailable future information. Even
2453
so, this approximately optimal estimation enables feedforward, prospective
2454
control that performs drastically better than waiting to react until the body
2455
is actually challenged or harmed [193]. If you are walking on a dark road,
2456
and you see something that looks vaguely like a car careening towards you,
2457
you don’t wish for a more optimal estimate, you get out of the way. It is
2458
only in this sense of “prediction”, prediction without real-time correction,
2459
that predictive processing can be suitable for modeling sequential decision
2460
problems.
2461
This has implications for the low-level motor control strategy employed in
2462
regulating the viscera. Previous motor active inference accounts of viscero-
2463
motor action have noted that visceromotor cortical areas mostly lack inte-
2464
gration of ascending prediction errors, and hypothesized that they “function
2465
more like deterministic models of actions that are to be executed” [19]. They
2466
then extend the analysis of Adams et al. [194] to the visceromotor domain:
2467
they conceptualize visceromotor eﬀerent signaling as specifying visceral refer-
2468
ence coordinates rather than “predictions” to be revised in a Bayesian sense
2469
[25, 115]. Continuing the analogy, they suggest that the uncertainty of vis-
2470
ceromotor predictions speciﬁes physiological tolerances [195, 159]. However,
2471
this account of visceromotor active inference implicitly relied on the ergodic-
2472
ity assumption embedded in motor active inference as a theory. Our model
2473
will relax this ergodicity assumption, while providing an alternative explana-
2474
tion for the anatomical observations motor active inference can explain. In
2475
short, we could consider our model a probabilistic way of encoding hierar-
2476
chical referent control [89] and the ideomotor principle [196]. We gratefully
2477
91

## Page 92

thank investigators such as Corcoran et al. [102] who have considered al-
2478
lostasis explicitly for setting the stage for our work, and emphasize that the
2479
lens of control theory is what enables us to separate the idea of a reference
2480
coordinate from that of a prediction.
2481
C. APIC model derivation details
2482
C.1. A hierarchical generative model with reference distributions
2483
The APIC model assumes a hierarchical generative model designed to
explain sensory outcomes ot using hidden states s(1)
t , . . . , s(L)
t
across some
number L ∈[2, ∞) of levels.
At each level of hierarchy l ∈[1..L], the
variables ρ(0)
t , . . . , ρ(L−1)
t
parameterize a reference distribution, written
p(ot; ρ(0)
t ),
p(s(1)
t ; ρ2
t),
. . .
p(sL−1
t
; ρ(L)
t
).
The parameters for reference distributions themselves come from multiple
levels of policies, distributions π over lower-level goals or actions, conditioned
upon higher-level states and goals:
π(at | ot, ρ(0)
t ),
π(ρ(0)
t
| s(1)
t , ρ2
t),
. . .
π(ρ(L−1)
t
| s(L)
t
).
At the bottom level, a joint likelihood predicts the exteroceptive, interocep-
tive, and somatosensory observations together, based upon the lowest-level
hidden states and reference signals,
pθ(ot | s(1)
t , ρ(0)
t ).
The prior densities for each hierarchical level l ∈[1 . . . L] are written
pθ(s(L)
1 )
pθ(s(l)
1 | s(l+1)
1
),
92

## Page 93

and transition densities for each hierarchical level l ∈[1 . . . L] are written
pθ(s(L)
t
| s(L)
t−1)
pθ(s(l)
t
| s(l)
t−1, ρ(l)
t−1, s(l+1)
t
).
Figure 10 displays the resulting complete graphical model for L = 4.
2484
The above prior densities and likelihood imply that by Bayes’ rule there
exists a posterior distribution
pθ(s(1)
t , ρ(0)
t
| ot) = pθ(ot | s(1)
t , ρ(0)
t )pθ(s(1)
t , ρ(0)
t )
pθ(ot)
,
which APIC allows approximating by more-or-less any means. Since policies
2485
π also took the form of distributions above, Bayesian inference implies a
2486
posterior distribution over reference signals ρ and actions at as well.
2487
The complete state of the generative model can be abbreviated as
s(1:L)
t
= (s(1)
t , . . . , s(L)
t
)
ρ(1:L−1)
t
= (ρ(1)
t , . . . , ρ(L−1)
t
),
xt = (at, ot, s(1:L)
t
, ρ(1:L−1)
t
)
x1:T = (x1, . . . , xT).
The complete reference distribution, across all hierarchical levels, can be
written
p(xt; ρ(1:L−1)
t
) = p(ot; ρ(0)
t )
L−1
Y
l=1
p(s(l)
t ; ρ(l)
t ),
(C.1)
and the complete transition dynamics as
pθ(xt | xt−1) = pθ(ot | s(1)
t , ρ(0)
t )π(at | s(1)
t , ρ(0)
t )pθ(s(L)
t
| s(L)
t−1)π(ρ(L−1)
t
| s(L)
t
)
L−1
Y
l=1
pθ(s(l)
t
| s(l)
t−1, ρ(l)
t−1, s(l+1)
t
)π(ρ(l)
t
| s(l+1)
t
, ρ(l+1)
t
),
where
pθ(s(1:L)
t
| s(1:L)
t−1 , ρ(1:L−1)
t
) = pθ(s(L)
t
| s(L)
t−1)
1
Y
l=L−1
pθ(s(l)
t
| s(l)
t−1, ρ(l)
t−1, s(l+1)
t
).
93

## Page 94

C.2. Full derivation of optimal value function and transition dynamics
2488
The diﬀerential Bellman equation is the deﬁning principle of stochastic
optimal control, an equation for the long-run value function. In the inﬁnite-
time, average-reward setting, assuming a global capture rate of ¯J(x0) for a
whole behavior, it can be written
˜V ∗(xt, xt−1) = J (xt, xt−1) −˜J(x0) +
max
pθ(xt+1|xt) Epθ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
with the maximization taking place with respect to achievable (by vary-
ing the actions) transition distributions. ˜V ∗(xt, xt−1) then denotes the best
achievable value for any transition between individual states.
Combining
that expression with the transition dynamics as a Boltzmann or “softly max-
imizing” distribution will yield a generative model of the optimal transition
dynamics, as seen in Equation 15:
q∗
φ(xt+1 | xt) =
exp

˜V ∗(xt+1, xt)

pθ(xt+1 | xt)
Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i.
This transition distribution optimally trades oﬀbetween probable transitions
2489
and valuable transitions. The optimal transition distribution’s mode, when it
2490
can be calculated or approximated, corresponds to the most likely trajectory
2491
for an optimal agent (with the assumed goals) to follow [197]. Writing it with
2492
a qφ rather than a pθ denotes that it will be used as an observation-driven
2493
feedback controller, or more formally an importance sampling proposal. Just
2494
as the optimal transition distribution provides a generative model of an opti-
2495
mally controlled system, when used as an observation-driven proposal it also
2496
provides the optimal feedback controller.
2497
Substituting the optimal feedback controller back into the diﬀerential
Bellman equation will yield
˜V ∗(xt, xt−1) = J (xt, xt−1) −˜J(x0) + Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
,
which can be further expanded by substituting Equation 14 for J :
˜V ∗(xt, xt−1) = J(xt, xt−1) −DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

−
˜J(x0) + Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
.
94

## Page 95

First, however, the information divergence penalty must be expanded in order
to justify Equation 17. First the divergence is written out in terms of its
deﬁnition
DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

= Eq∗
φ(xt+1|xt)

log q∗
φ(xt+1 | xt)
pθ(xt+1 | xt)

= Eq∗
φ(xt+1|xt)

log q∗
φ(xt+1 | xt)

−Eq∗
φ(xt+1|xt) [log pθ(xt+1 | xt)] ,
and then the deﬁnition of q∗
φ is substituted into the expectation of the loga-
rithm,
Eq∗
φ(xt+1|xt)

log q∗
φ(xt+1 | xt)

=
Eq∗
φ(xt+1|xt)

log
exp

˜V ∗(xt+1, xt)

pθ(xt+1 | xt)
Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i


= Eq∗
φ(xt+1|xt)

log
exp

˜V ∗(xt+1, xt)

pθ(xt+1 | xt)
Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i


= Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt) + log pθ(xt+1 | xt)
i
−log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
Eq∗
φ(xt+1|xt)

log q∗
φ(xt+1 | xt)

= Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
+
Eq∗
φ(xt+1|xt) [log pθ(xt+1 | xt)] −log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
.
This substitutes into the equation for the divergence to imply that
DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

= Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
+
Eq∗
φ(xt+1|xt) [log pθ(xt+1 | xt)] −log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
−
Eq∗
φ(xt+1|xt) [log pθ(xt+1 | xt)] .
95

## Page 96

The second and last terms of this equation are identical, and so cancel. This
leaves a divergence of
DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

= Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
−
log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
,
and therefore a (subtractive) divergence penalty as seen in Equation 17:
−DKL
 q∗
φ(xt+1 | xt)∥pθ(xt+1 | xt)

= −Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
+
log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
.
Substituting the above for the penalty in the diﬀerential Bellman equation
will yield
˜V ∗(xt, xt−1) = J(xt, xt−1) −˜J(x0) + (((((((((((((
Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
−(((((((((((((
Eq∗
φ(xt+1|xt)
h
˜V ∗(xt+1, xt)
i
+
log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
,
˜V ∗(xt, xt−1) = J(xt, xt−1) −˜J(x0) + log Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
,
(C.2)
the smooth diﬀerential Bellman equation. This equation is smoothly maxi-
2498
mizing instead of exactly maximizing, and thus more likely to be compatible
2499
with neural stochasticity.
Its recursive term makes the weak assumption
2500
about the future that the trajectory will continue as planned according to
2501
the generative action concept.
2502
This equation can be shortened by applying the exponential function to
both its sides, obtaining
exp

˜V ∗(xt, xt−1)

= exp

J(xt, xt−1) −˜J(x0)

·
Ext+1∼pθ(xt+1|xt)
h
exp

˜V ∗(xt+1, xt)
i
,
96

## Page 97

and further shortened by deﬁning the exponential of the value function as
the desirability function,
˜Z∗(xt, xt−1) = exp

˜V ∗(xt, xt−1)

,
to ﬁnally obtain
˜Z∗(xt, xt−1) = exp

J(xt, xt−1) −˜J(x0)

Ext+1∼pθ(xt+1|xt)
h
˜Z∗(xt+1, xt)
i
.
In this form, the diﬀerential Bellman equation is linear, allowing its terms to
be expanded recursively. For example, at time step t = 1
˜Z∗(x1, x0) = exp

J(x1, x0) −˜J(x0)

Ex2∼pθ(x2|x1)
h
˜Z∗(x2, x1)
i
˜Z∗(x2, x1) = exp

J(x2, x1) −˜J(x0)

Ex3∼pθ(x3|x2)
h
˜Z∗(x3, x2)
i
˜Z∗(x3, x2) = . . .
and so on. When the expectations are regrouped together and moved to the
outermost level, the equation as a whole can be written over a trajectory of
length T as
˜Z∗(x1:T; x0) = Epθ(x1:T |x0)
"
exp
 T
X
t=1
J(xt, xt−1) −˜J(x0)
!#
.
(C.3)
This path-integral form for the value/desirability function gives its name to
2503
the technique of path-integral control. Equation C.3 also provides exactly the
2504
term required by Equation 15 for computing the optimal feedback controller
2505
or transition distribution.
2506
97


---
*Extraction method: pymupdf*
