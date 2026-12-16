# Full Text: FourCast — Recovering from an uncertain cut in OBS Studio

> Extracted from `FourCast.pdf`

---

## Page 1

FourCast
Recovering from an uncertain cut in OBS Studio
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25259003
SynthOBS in rehearsal Solar wind on Program, Gateway in Preview
Working paper • CC BY 4.0 • github.com/docxology/fourcast

## Page 2

1
Three decisions before the first paper
01
ReviewStream
Studio Mode / simulated swap
OPERATOR
PREVIEW
PROGRAM
Select
Highlight paper 233.
Both scenes stay put.
Stand by
Holding
Review
2026
Opening
Cue
Queue Slides.
Read the title.
Paper 233
Blakean Entomology
Slides
Review
2026
Opening
Take
Cut once.
Check both pictures.
Review
2026
Opening
Paper 233
Blakean Entomology
Slides
Next paper, same scene
To move from 233 to 196, advance the document. A second cut
would bring Opening back. Inspect the title inside the frame.
Figure 1. Read across each row, then down. The miniature cards illustrate a review with scene swapping enabled. Selecting a
topic changes the plan. Cue changes Preview. Cut changes Program. The next paper uses the same scene, so the operator must
change the document itself.

## Page 3

2
How a Cut reaches OBS Studio
02
A successful cut
Selected calls / time runs down
Browser
Operator
Bridge
Python
OBS
Studio Mode
POST /state
GetSceneList
Opening / Holding
Guard + ticket
POST /action · cue
SetCurrentPreviewScene
Preview reads Slides
Updated guard + ticket
POST /action · take
TriggerStudioModeTransition
Program reads Slides
Refreshed scene pair
Audio samples follow another path
Browser
Meter cache
OBS
/meters
InputVolumeMeters
Figure 2. Read down from Opening on Program and Holding in Preview. In the sequence diagram, solid arrows show requests.
Dashed arrows summarize results, including checks after a write. The inset follows audio samples back to the browser on a
separate path.

## Page 4

3
When a second Cut undoes the first
03
After HTTP 503
Six trials / target scene: Holding
Program starts on Opening. Holding waits in Preview.
Each column follows the same Cut request through a different fault.
Dispatch fails
No cut
HTTP 503
Opening
Holding
Opening
0 cuts / 409
Holding
1 cut / 200
Holding
1 cut / 200
Refresh fails
One cut
HTTP 503
Holding
Opening
Holding
1 cut / 409
Opening
2 cuts / 200
Holding
1 cut / No retry
FAULT
First attempt
Reply
Program
Preview
NEXT DECISION
FINAL PROGRAM / TOTAL CUTS / SECOND REPLY
Replay
Reuse old ticket
Cut again
Use fresh ticket
Check first
Cut only if needed
Only the last row ends on Holding with one cut in both cases.
Figure 3. Each colored cell represents a separate rehearsal. Read across a row to compare faults. Counts include every completed
cut. In the lower right trial, the state read confirmed Holding, so the operator needed no second action.

## Page 5

FourCast
Recovering from an uncertain cut
Contents
1
Three decisions before the first paper
2
2
How a Cut reaches OBS Studio
3
3
When a second Cut undoes the first
4
4
Abstract
6
5
The right scene can show the wrong paper
6
6
What the control room teaches a solo producer
8
7
Planning a review that can run late
9
8
What a transition log misses
10
9
From an operator’s intent to an OBS request
13
10 Experiment 1. Two causes of HTTP 503
14
11 Experiment 2. The cost of a second cut
16
12 Experiment 3. Another operator changes Preview
17
13 Reading the frame and tracing the sound
18
14 Rehearsing a handoff without broadcasting
19
15 Reading the desk after an interruption
21
16 A study design for interrupted producers
22
17 Reproducing the experiments and figures
24
18 References
25
5

## Page 6

FourCast
Recovering from an uncertain cut
4
Abstract
When a video switcher reports an error, the operator must decide whether another cut would complete the intended
change or reverse it. We used FourCast, a browser interface for OBS Studio, to examine what an operator can infer
from the command response, the current scene on Program and the scene queued in Preview.
We ran three deterministic experiments against the HTTP bridge with a simulated switcher. In eight initial re-
hearsals, a fault before dispatch and a fault during the final state refresh each returned HTTP 503. Only the
latter followed a completed cut. In six recovery trials, an unconditional retry with a fresh ticket reversed that cut.
Checking the scene pair first reached the target in both fault conditions with one transition each.
Eight further trials introduced a competing cue. When it preceded the recovery read, checking Program alone
permitted a cut to the wrong scene. Checking Preview as well prevented that cut but left the original goal unresolved.
When the cue followed the read, the bridge rejected both stale retries.
A scene check also has a content limit. In nine example schedules, 108 of 126 paper starts reuse the preceding scene
role. The experiments establish how the bridge handles selected command sequences. A proposed operator study
tests whether preserving the intended title alongside the observed scenes helps people detect the wrong material.
5
The right scene can show the wrong paper
Consider a rehearsal.
At minute eight, the host introduces Fourfold Vision.
The running order highlights the
right title. OBS Studio reports that Slides is on Program. A viewer looking at the picture can still read Blakean
Entomology. To discover the error, someone must read inside the frame.
A delayed confirmation creates a second risk. An operator may repeat a transition that already succeeded. In
one case the picture should change while its scene identifier stays fixed. In the other, changing the identifier again
would discard the intended picture. This paper uses FourCast, a browser interface for OBS Studio, to study how a
producer can tell those situations apart.
5.1
Four places to look after a handoff
The rundown is the ordered list of topics, durations and intended scene roles. The operator can select the closing
card during a rehearsal or skip ahead during a discussion. That choice records intent. Preview is the composition
queued in OBS Studio Mode. Program is the current composition in OBS. A destination is an independently
observed receiver, such as a player monitoring a delivered stream.
Only the first three are visible from the desk. In an offline rehearsal, mark the destination unobserved. An advancing
timer or a moving local meter cannot tell the operator what arrived downstream.
5.2
What the operator must remember
Endsley distinguishes perceiving relevant cues, understanding their significance and anticipating what happens next
[Endsley, 1995]. The distinction suggests a useful question for an observer watching a rehearsal. Can the producer
identify the current picture, explain why the next title is selected and predict the result of pressing Cut? Counting
visible labels would miss the difference between reading a scene name and recognizing the wrong paper.
Mode awareness adds a second diﬀiculty. Sarter and Woods describe the monitoring demands imposed by multiple
automation modes in supervisory control [Sarter and Woods, 1995]. On this desk, a single word such as “test” can
hide three independent facts. FourCast has a permission level. OBS has a Studio Mode setting. Each output has
its own activity state. An operator needs all three facts to predict whether an action is available and where it could
be seen.
6

## Page 7

FourCast
Recovering from an uncertain cut
Figure 4. ReviewStream in the simulator. The highlighted review on the right shares its Slides role with several later items.
Preview shows Presentation while Program still shows Opening. The rundown compares its selection with the two scene identities.
Inspect the title inside the picture as well. The meters below use simulated samples.
A cue that helps a producer remember a goal can also outlive the conditions under which it was chosen.
In
experiments with Tower of London problems, Hodgetts and Jones found that time to prepare for an interruption
aided resumption and that changing visual cues impaired goal retrieval [Hodgetts and Jones, 2006]. The distinction
suggests two tests for this desk. Can the producer recover the chosen topic after a question? Can the same producer
detect a changed Preview while that topic remains highlighted?
5.3
Two ways for a transition to be correct
Consider two consecutive reviews that use Slides. The next topic differs, yet Slides is already on Program. A second
take cannot advance the document. Changing the page in the shared source may update Program immediately. If
the next paper must remain hidden, first take a verified holding card or prepare an independent source that cannot
affect the current composition.
This example distinguishes two kinds of correctness.
Target correctness means the requested scene became
current. Content correctness means the intended paper, framing and sound were present. A scene query can
help establish the former. The latter requires inspection of the material. Our switcher experiments score target
correctness. The proposed operator study scores the title a person can actually read.
7

## Page 8

FourCast
Recovering from an uncertain cut
6
What the control room teaches a solo producer
A director can keep the current shot for good editorial reasons. A technician can change what a viewer sees without
touching the switcher. Both practices complicate a simple account of success in which the operator selects the next
scene and takes it as quickly as possible.
6.1
When holding the shot is the right decision
Broth’s analysis of a television interview follows a director coordinating a studio through monitors and talkback
[Broth, 2009]. In one exchange the moderator resumes speaking while the interviewee remains on screen. The
director evaluates the available angle and requests another shot. The interval between the change of speaker and
the cut contains work that a transition log would omit.
A lecturer waiting for a guest to finish annotating a figure faces a similar choice. Keeping the old slide visible might
be the intended decision. A protocol that scores every late change as a failure would misclassify some of the most
careful work. A useful record pairs the scheduled handoff with an observation of what prompted the hold.
6.2
Who controls the image inside the scene?
In observations of ice hockey broadcasts, Engström and colleagues describe the coordination required to insert
instant replay into a live sequence [Engström et al., 2010]. The mixer can select the replay feed while the replay
operator chooses which moment to show and how the clip unfolds. A single selection at one desk can contain several
edits made at another.
Replace the replay device with a guest’s shared window. The producer can decide when that window appears on
Program, while the guest decides which page it shows. The rehearsal should identify both people. Ask who will
advance the next page and how the other person will know the change has happened. In a solo production the same
person may perform both jobs with different controls.
6.3
Why a more prominent signal can still mislead
In a text editing experiment, Sellen and colleagues found that visual feedback reduced mode errors overall, with
no significant corresponding effect on resumption time in the first experiment [Sellen et al., 1992]. That separation
matters for evaluating a switcher. A producer might identify the right action more reliably while taking just as long
to resume.
Skitka and colleagues found omissions and inappropriate responses to an imperfect automated aid in a flight simu-
lation [Skitka et al., 1999]. FourCast poses a subtler problem. A scene label can be fully accurate while the title in
that scene is wrong. A producer who checks the label has verified a real fact, but one with limited relevance to the
current question.
These observations motivate three choices in the study proposed below. Record intentional holds, vary the contents
of a scene independently of its identity and measure time separately from accuracy. The broadcast studies describe
crews.
The laboratory studies isolate specific mechanisms.
Whether these distinctions improve a solo webcast
remains an empirical question.
8

## Page 9

FourCast
Recovering from an uncertain cut
7
Planning a review that can run late
Consider a ReviewStream 2026 episode devoted to the year’s publications. The example gives the producer an
eighty-minute budget. Each row of the bundle assigns a label, a role and a duration in whole minutes. A role names
a job such as Slides. The binding supplied at launch identifies the scene that performs that job on this installation.
A colleague can rehearse the same sequence against a different set of cameras and cards.
7.1
Matching an agenda to a studio
Load the portable plan with --bundle. Use --bindings for the local profile, collection and scene identifiers. Check
the first and last card and the cards adjacent to the break. A list shifted by one row may contain entirely valid
identifiers. Reading the paper title on both sides of the break tests the correspondence that a successful lookup
cannot establish.
The shipped example groups twelve short reviews into two sets of six. Each set takes eighteen minutes at three
minutes per paper. A twelve-minute discussion brings each block to thirty minutes. Between them the operator has
five minutes for a break. The remaining time covers the opening, questions and close.
PLANNED
Elapsed minutes
Intro
Reviews
Focus
II
Reviews
Focus
Q&A
0
5
23
35
40
58
70
78
First block runs over
Defer one short review
Intro
Reviews
Focus
II
Reviews
Focus
Q&A
0
5
23
38
43
58
70
78
REVISED
Both plans close at minute 80.
Figure 5. Each bar spans the same eighty minutes. Dark sections pair short reviews with a longer discussion. The pause symbol
marks a full break, and the narrow red segment marks the close. The lower bar restores the original start of the second discussion
by deferring one paper.
7.2
Recovering three minutes by deferring one paper
The first discussion should end at minute thirty-five. Suppose it reaches minute thirty-eight. Shortening the break
would remove time reserved for checking the next source. Instead, keep the full break and begin the second group
at minute forty-three. Five short reviews then fill fifteen minutes. The longer discussion still begins at minute
fifty-eight. Questions start at seventy and closing begins at seventy-eight.
The arithmetic depends on the granularity of the plan. The eight-row example has one completion decision per
group of short reviews. Deferring that row would defer all six papers. To track individual works, split both grouped
rows into six entries each before starting. This produces eighteen entries with the same total duration. Give each
entry a distinct title. Regenerate the bindings after editing the bundle. The loader checks its digest and expects a
scene identifier for every row.
Use Defer on the paper that moves, then Progress and Next pending to select the next topic. Deferring changes
a status. The desk keeps the original planned offsets, so the lower bar is the producer’s revised schedule. During a
grouped run, leave a note naming the omitted work.
9

## Page 10

FourCast
Recovering from an uncertain cut
7.3
Matching the run clock to the final edit
The segment countdown belongs to the current discussion. The run clock spans topics. A media file has a third
time base. If recording began ten seconds after the run clock, a mark at six minutes corresponds to five minutes
and fifty seconds of continuous recording. A pause or deleted passage breaks that simple offset.
In Log, preview a signed offset to shift all chapter times together. Edit individual timestamps where the recording
paused. Preview the result again before exporting. The private log retains the original time base. Export it before
closing the tab. For each candidate chapter, locate a spoken title or visible page change in the final edit. Compare
those landmarks at the start and end of each uninterrupted interval. A mark documents an operator decision. The
edited media determines the timestamp a viewer can use.
8
What a transition log misses
8.1
One slide source for fourteen works
A running order encodes decisions at the scale of a topic. A video switcher encodes decisions at the scale of a
composition. The distinction becomes measurable in the DAF ReviewStream 2026 series. The first three entries
after the opening card are Blakean Entomology, Fourfold Vision and The Doors of Perception are the Threshold of
Prediction. The operator must change the displayed work twice. A log of scene transitions could miss both changes.
01
DAF ReviewStream
Catalog numbers / two blocks
After opening
233
196
7
3
4
115
179
After break
234
109
126
183
191
258
125
First Slides cue in block
Slides follows Slides
Figure 6. Each box represents one scheduled work, regardless of duration. The first paper after the opening card and the first
after intermission require a change of role. The remaining twelve begin while the preceding paper’s role is still selected.
8.2
Counting title changes within a role
Count each entry into a paper as one boundary, including the first after a break. In each of the nine episode files,
two runs of seven papers supply fourteen boundaries. Each run begins with a change to Slides. The six remaining
boundaries in that run keep the same role. Across the series, 108 of 126 paper starts therefore follow another Slides
entry. Only eighteen follow a different role.
A producer who binds every Slides entry to one scene could present six out of every seven papers without a scene
change at the handoff. This is a property of the scripts. An operator might still insert a holding card, and another
studio might bind successive entries to different sources. These handoffs are useful places to test whether an operator
notices an old title. Their frequency gives no estimate of how often a producer makes that mistake.
10

## Page 11

FourCast
Recovering from an uncertain cut
02 / RUNNING ORDERS
ELAPSED MINUTES
Same time budget, different cue counts
0
20
40
60
80
Lightning talk
5 m / 3 cues
Product demo
10 m / 4 cues
Solar wind
18 m / 7 cues
Workshop
20 m / 5 cues
Roundtable
37 m / 5 cues
Interview
39 m / 5 cues
Grouped review
80 m / 8 cues
DAF episode 01
80 m / 18 cues
Each boundary marks a planned cue. Repeated scene roles keep their own time slots.
Figure 7. The widths encode whole minutes on a common scale. Alternating fills separate adjacent cues, including cues with
identical roles. The two bottom rows allocate the same eighty minutes. Splitting each six-paper block into individual reviews adds
ten places to mark progress.
For the nine episodes we assigned each of the 126 records dated 2026 in the December 15 catalog snapshot to one
episode by citation key [Friedman, 2026]. Each episode allocates twelve short reviews and two deep dives. The
resulting 720 scheduled minutes include breaks and questions. Neither the number of unique research contributions
nor the number of completed presentations follows from this assignment. A catalog can contain versions of the same
work, and the snapshot precedes year end.
8.3
Checking the title at minute eight
At minute eight of episode one, the expected catalog number changes from 233 to 196. Ask the operator to locate
the new number in the rundown and read the visible title in Program. If the previous paper remains visible, advance
the source. Taking Preview could replace the slides with another composition. A useful rehearsal intervention is to
leave the old slide on screen for one boundary and measure the time until someone detects the mismatch.
11

## Page 12

FourCast
Recovering from an uncertain cut
8.4
Distinguishing a replay from a current measurement
Solar wind provides a second case. Two visually similar cards can display observations collected hours apart. The
observation timestamp identifies the measurement. The local polling clock identifies the last retrieval attempt. The
show clock determines when the presenter plans to discuss it. All three can advance independently.
01 / ARCHIVED OBSERVATIONS
15 DEC 2026 · UTC
Solar wind proton speed
km/s
410
420
430
440
450
18:43
18:53
19:03
19:13
19:23
19:33
19:43
Peak 444.7 / 18:52
Median 428.1
Last 416.7 / 19:43
Figure 8. The archived NOAA series contains 61 samples spanning sixty one-minute intervals on December 15, 2026. The trace
joins adjacent observations. The dashed reference marks the median. The final value, 416.7 km/s, is the figure printed on the
replay card.
The NOAA product supplies the proton speed measurements [NOAA Space Weather Prediction Center].
The
accompanying file retains observation time, active status and speed. The maximum of 444.7 km/s occurs at 18:52
UTC. The median is 428.1 km/s. Subtracting the first observation from the last gives a change of 3.8 km/s, even
though the range within the hour is 31.8 km/s. A presenter who reads only the endpoints overlooks most of the
variation.
SynthOBS computes phase and lock from the measured speed. These quantities describe its model. The operator
can reproduce the replay from the archived values without a network connection. For current conditions, verify that
the UTC stamp advances and that the reader still reports a fresh sample. A failed retrieval can leave a coherent curve
on screen while the reader holds its last accepted value. Keep the independent standby slate available throughout
the discussion.
12

## Page 13

FourCast
Recovering from an uncertain cut
9
From an operator’s intent to an OBS request
Cue names the scene the operator wants. Take acts on whatever is queued when the switcher processes the transition.
The difference is easy to miss because both commands can produce exactly the picture the operator expects. It
becomes consequential the first time a reply arrives late or a second operator intervenes.
9.1
The path from the browser to OBS
The browser sends JSON to a Python server on the loopback interface. This bridge checks the host, origin and
session key. It keeps the OBS credential on the server. The launch link, bindings and screenshots can reveal local
details, so the operator keeps them private.
The browser reads the show plan through /launch. Three other routes share a lock. The /state route reads the
switcher, /snapshot retrieves a monitor image and /action submits a command. The bridge allows 550 milliseconds
to acquire the lock. If a screenshot occupies it for longer than the waiting request can tolerate, the bridge returns
HTTP 429 before it looks up an action ticket. The bound applies to waiting for entry. A request that has entered
can take longer to finish.
Meter events arrive on a separate connection. The browser can read recent samples from /meters while the command
path is busy. A moving meter beside a stalled picture therefore tells the producer little about the last transition.
9.2
The state a ticket authorizes
A guard is a fingerprint of selected observations.
These include the connection generation, profile, collection,
scene identities and order, Preview items and monitored output state. The bridge obtains Program and Preview
identities from one scene list. It tracks output restarts through changes in activity and decreases in elapsed duration.
Advancing clocks and pixels within a shared window fall outside the fingerprint.
A ticket allows one attempt with a particular guard. At the ticket check the bridge removes the supplied ticket and
checks its pairing and age. Tickets older than five seconds fail this check. Acceptance clears the remaining tickets.
Polling replenishes them, so a producer may spend longer than five seconds examining a slide.
The dispatcher checks the current context again before acting. A second controller can still intervene after the last
check. The guard also remains unchanged when a guest advances a page inside an otherwise unchanged capture.
The operator must read the actual slide.
9.3
A cue has an explicit destination
The first request below asks the simulator to queue Slides. In a real collection the scene field carries the scene’s
unique identifier. G and T stand for values returned together by the bridge. Both examples omit the session header.
{"action": "cue", "scene": "Slides", "guard": "G", "ticket": "T"}
The bridge calls SetCurrentPreviewScene, then checks Preview. After inspecting the result, the operator can
request a cut with a fresh pair of values.
{"action": "take", "style": "cut", "guard": "G2", "ticket": "T2"}
The second body contains no destination. The bridge checks the transition, considers scene overrides where sup-
ported and temporarily changes settings if needed. The OBS request TriggerStudioModeTransition acts on the
queued scene [OBS Project]. The bridge waits for Program to match the reviewed Preview and allows the swap
to settle. An intervening settings change can prevent restoration of a temporary transition. Inspect the current
picture and the selected transition separately.
13

## Page 14

FourCast
Recovering from an uncertain cut
9.4
Why a request identifier cannot prove completion
An OBS WebSocket requestId matches a response to a particular call. A FourCast ticket indicates eligibility to
attempt a command. A durable operation identifier could let a caller ask for the outcome of an earlier attempt.
Only the first two appear on this path.
The distinction matters even across processes on one machine. In Birrell and Nelson’s remote procedure call system,
an exception could leave a caller uncertain whether the callee ran once or never ran [Birrell and Nelson, 1984]. Their
guarantee applies to that protocol. A FourCast action can issue several OBS requests, including a transition change,
the cut itself and an attempt to restore prior settings.
HTTP defines idempotence in terms of the intended effect of repetition. Its guidance on retrying a request depends
on that effect and on evidence about the original attempt [Fielding et al., 2022]. A second Cut after a scene swap
can restore the old picture. A third composition cued in the meantime can produce a third outcome.
Google’s request identification guidance recommends returning a previous successful result for a recognized duplicate
where possible [Google, 2019]. RIFL pairs a stable identifier with a completion record stored atomically with the
mutation and locates that record on retry [Lee et al., 2015]. FourCast cannot commit a local record atomically with
an OBS transition. A consumed ticket can prevent replay while leaving the original outcome unknown.
9.5
What a read-only assistant can verify
A separate Model Context Protocol service exposes tools for inspecting public examples, computing timings, finding
bibliographic records and checking an inline agenda [Model Context Protocol contributors, 2025]. It uses standard
input and output. By default it has no OBS connection.
An optional read-only tool compares two switcher observations. It reports scene counts, output flags and whether
Preview matches Program. It omits names, images and local identifiers. Agreement at two times is compatible with
a change and a reversal between them. The tool cannot identify the paper on screen or initiate a transition.
10
Experiment 1. Two causes of HTTP 503
Can an operator infer from an error response whether Program changed? A single pair of episodes with identical
response codes and different final scene identities would rule out that inference. We constructed such a pair and
added six comparison conditions to identify where the bridge refuses work.
10.1
Apparatus and outcome measures
Each episode starts a fresh loopback server attached to the in-memory rehearsal adapter. The ordinary HTTP
handler, ticket store, dispatcher and transition code execute in the test process. The adapter supplies Opening on
Program and Holding in Preview. A counter advances only after the adapter completes a transition request. No
connection to an OBS instance or streaming service is made.
The client requests state and sends a Cut with the returned guard and ticket. In the replay condition it sends the
identical command twice. For each episode we retain the HTTP status sequence, the completed transition count
and both scene identities from a separate state request after the intervention ends. The counter distinguishes a
completed transition from a final scene that might also have been reached by other means.
10.2
Fault injection and comparison conditions
The baseline leaves the show unchanged before the request. For a stale observation we replace Preview with Slides
after the initial read. For expiry we subtract six seconds from the ticket’s stored issue time. To induce contention
we hold the shared lock across the action request. In the output condition the simulated recording is already active
when the desk first reads state in Test mode. All other episodes use Rehearsal mode.
The paired faults raise the same runtime exception at two different boundaries. The early fault raises the exception
as dispatch begins. The late fault replaces the state refresh performed by the HTTP handler after dispatch returns.
14

## Page 15

FourCast
Recovering from an uncertain cut
The fault is removed before the separate state request. Both faults are deterministic interventions. Neither depends
on the timing of a network outage.
10.3
Nine action requests in eight rehearsals
Table 1. Each row starts with a fresh show. The Cuts column totals completed simulated transitions across the row. Program
and Preview come from the final state read.
Intervention
HTTP status
Cuts
Program
Preview
Baseline
200
1
Holding
Opening
Preview changed
409
0
Opening
Slides
Ticket replayed
200 then 409
1
Holding
Opening
Ticket expired
409
0
Opening
Holding
Lock held
429
0
Opening
Holding
Recording active
409
0
Opening
Holding
Dispatch failed
503
0
Opening
Holding
Refresh failed
503
1
Holding
Opening
Each episode also included two state reads. The first action in the replay episode completed a cut. The subsequent
refusal left the count at one. That result alone cannot isolate ticket enforcement because the first cut also changed
the guard. The handler checks the consumed ticket first. The two fault episodes produced the same status and
different transition counts. Reading Program distinguished the outcomes because the initial scenes differed and the
simulation excluded competing writers.
10.4
The limits of a status code
In this handler a refusal before an attempted write produces 409. Once a write has been attempted, a refusal during
verification or restoration produces 503. The 409 in the replay row belongs to the second request. The first had
already returned 200. A 503 here is FourCast’s way of reporting uncertainty. HTTP alone supplies no execution
history. If the show changes, the bridge can also skip restoring transition settings and attach an advisory to a 200
response. Read the advisory even after a successful cut. These selected cases cannot estimate a production failure
rate.
On a real desk, another client could change Program between a take and the check. Two changes could even restore
the original picture. A fresh observation supports the next decision about what is needed now. Reconstructing the
exact history would require additional evidence, such as a time-aligned event trace and a recording of the rendered
output.
15

## Page 16

FourCast
Recovering from an uncertain cut
11
Experiment 2. The cost of a second cut
The paired faults distinguish two switcher states. To find out whether that distinction changes the decision, we held
the goal fixed at Holding and varied what the client did after the error. Figure 3 presents the six resulting trials.
11.1
Three responses to an unconfirmed cut
Each combination of fault and policy starts a fresh show. We inject the fault only during the first action, remove
it, then request state in every trial. All three policies see the same scene pair for a given fault. The policies differ
in how they use that observation.
1. Replay sends the original action unchanged, including the consumed ticket.
2. Cut again sends a Cut with the fresh guard and ticket regardless of which scene is current.
3. Check first sends a fresh Cut only if Holding is absent from Program and present in Preview. Otherwise it
issues no action.
A separate final state request determines whether Program matches the target. The adapter counts transitions
across the entire trial. We require both the intended final scene and exactly one completed transition. An even
number of swaps could conceal an excursion through another scene.
11.2
A successful second request can undo the first
After the dispatch fault, Program still showed Opening. Replay returned 409 and left it there. Both policies that
used a fresh ticket sent a Cut, received 200 and reached Holding in one transition.
After the refresh fault, Holding was already current. Replay again returned 409. The unconditional second Cut
returned 200 and put Opening back on Program. The client that checked the target issued no second action. It
finished on Holding with one transition.
Across the six trials the client made eighteen state requests and eleven action requests. The unconditional retries
both returned HTTP 200. Their response bodies reported different Program scenes. The same status accompanied
a necessary change in one case and an unwanted reversal in the other.
11.3
Why either monitor suﬀiced in these trials
In these two complementary scene pairs, either monitor alone would support the same choice. The trials cannot
isolate the benefit of checking both. The simulation gives the operator a stable scene pair, working follow-up reads,
an immediate swap and exclusive control. A real producer cannot assume any of these conditions. If both monitors
lack the intended picture, the rule withholds a cut and leaves the problem unresolved. If a shared source changes
while its identity stays fixed, the rule cannot detect it.
Use the observation to decide what is needed now. Wait for the transition to settle in OBS. Inspect the content on
both monitors. If another person has intervened, establish who is switching before proceeding. A later observation
of the right picture cannot tell a producer how long a wrong one might have been visible.
11.4
Recording gaps in an incident log
In the two unconditional retries, the sequence of status codes was identical. An incident log containing only those
codes would make a successful recovery indistinguishable from a reversal. Record the intended title before the first
attempt. For each action, retain the observation time, scene pair before the command, status code and scene pair
observed afterward. Keep tickets and session credentials out of the log.
A gap in the observation record carries information of its own. If the refresh fails, leave that observation missing
and record the later reading at its actual time. Copying the later result back into the gap would make a possible
intervening change invisible.
16

## Page 17

FourCast
Recovering from an uncertain cut
12
Experiment 3. Another operator changes Preview
In all six recovery reads in Experiment 2, finding Opening on Program implied that Holding was still queued. We
broke that relationship by inserting a cue from outside the bridge. This lets us ask whether a current observation
can authorize the wrong action.
12.1
A cue on either side of the recovery read
Each trial starts with Opening on Program and Holding in Preview. The first attempt to take Holding encounters
one of the previous two faults. A direct call to the simulated switcher models another operator queueing Slides
independently of the bridge’s ticket store. We place that cue immediately before or immediately after the recovery
read. No clock or random delay determines the order.
The Program rule requests a fresh Cut whenever Holding is absent from Program. The pair rule also requires
Holding to be in Preview. Each rule gets a new show for each combination of cue timing and fault. Both rules
retain the original goal of Holding throughout.
12.2
An up-to-date observation can support the wrong cut
Table 2. Each result gives final Program and the reply to the retry. A hold means the rule issued no second action. Each of the
eight trials began with HTTP 503. Holding is the target scene. Opening leaves the original goal unresolved.
First fault
Cue relative to read
Program rule
Pair rule
Dispatch
Before
Slides (200)
Opening (hold)
Dispatch
After
Opening (409)
Opening (409)
Refresh
Before
Holding (hold)
Holding (hold)
Refresh
After
Holding (hold)
Holding (hold)
After a dispatch failure and an early cue, the bridge correctly reported Opening and Slides. A fresh ticket covered
exactly that scene pair. The Program rule took Slides. The pair rule left Opening current. The bridge had no
reason to refuse the first decision because the observed context was still current. Only the client knew that the
intended destination was Holding.
Moving the competing cue to the other side of the read changed the result. Both rules now saw Holding queued
and attempted a cut. The test confirmed that each request passed ticket admission and reached the dispatcher.
The changed context produced 409 before either retry changed Program. In all four refresh trials the first cut had
already reached Holding, and both rules left it there.
12.3
Refusing an action and completing a task
A guard can detect a change since the last observation. It cannot recover an intention that predates the observation.
The pair rule avoided a wrong cut in the first row, yet the producer still needed to coordinate with the other operator
and cue Holding again. The next step was a conversation.
These trials model a competing cue at two specified times. They leave open the interval between the final check
inside the dispatcher and the write in OBS. They also assume that the source behind a scene identifier remains
unchanged.
17

## Page 18

FourCast
Recovering from an uncertain cut
13
Reading the frame and tracing the sound
An operator can select the correct scene and still show a presenter tile, hide a figure legend or capture the same
remote voice twice. The following checks use the image boundary and the audio route as independent evidence.
Perform them on isolated material with all real outputs idle.
13.1
Crop coordinates and retained pixels
Use a test slide with visible corner marks, a title and a small label near the bottom edge. Choose a visible, unlocked
item in Preview. Confirm that Program does not include the same scene through nesting. Check the current capture
again if a meeting window changes size or adds a participant strip. An old rectangle can remain valid in pixels while
cutting through the new page.
The crop editor takes four coordinates in native source pixels.
The first retained pixel is at the left and top
coordinates. The right and bottom coordinates point just beyond the retained region. A source of 1920 by 1080
pixels with an inset of one twelfth on each edge gives the following construction.
(0, 0)
(1920, 1080)
(160, 90)
(1760, 990)
1600 × 900
RETAINED SIZE
1760 − 160 = 1600
990 − 90 = 900
FAR EDGES REMOVED
1920 − 1760 = 160
1080 − 990 = 90
Figure 9. The gray band is removed. The upper-left dot is included in the result. The lower-right dot marks the exclusive
boundary. Subtraction within each axis gives the retained size, while subtraction from the source extent gives the margin to
remove.
Enter the edges in order as 160, 90, 1760 and 990. Subtracting the first coordinate on each axis from the last yields
1600 by 900. The picture retains its original aspect ratio. Typing 160 for the right edge would leave zero width,
since that number also names the first retained column.
13.2
Legibility at display size
Read back the crop, then inspect all four marks and the smallest label in native Preview. A correct rectangle
can still occupy too little of the canvas. Adjust scale and placement separately in OBS. If the capture mixes a
participant strip and slides, inspect the gap between them before removing it. A layout change during the talk can
move content across that boundary.
Save the original edges and transform before experimenting. Restore them afterward and verify the result visually.
A screenshot taken before the shared window settled is a poor basis for the next crop. Wait for a stable source and
repeat the corner check.
18

## Page 19

FourCast
Recovering from an uncertain cut
13.3
Separating the microphone and the remote voice
Ask the local speaker to say a short phrase while the remote speaker is quiet. Reverse the roles with a different
phrase. Hover over the meter to compare the input peak and post-fader readings. The two bars show left and
right post-fader levels. The short gray and red traces follow the input and strongest post-fader peaks respectively.
Observe which other channels respond. A moving microphone meter while the guest speaks may indicate acoustic
pickup. A second application channel moving in step suggests overlapping capture paths.
If input activity is present but the post-fader peak is low, inspect mute and gain. If both respond, check the track
assignments and monitoring route. Shared inputs can affect Program even during a Preview edit. A missing meter
sample calls for a fresh observation. Silence during a pause is inconclusive.
Restore the mixer settings and record which path was actually checked. The offline exercise can test whether the
intended local channels responded independently. Determining what a listener heard requires a separate observation
downstream.
14
Rehearsing a handoff without broadcasting
The procedure has two passes. The first teaches the sequence with generated material. The second checks a real
installation while its outputs are idle. For each step record the intended result, the observation and the action taken
if they disagree. Leave a check open when its evidence is unavailable.
14.1
What each mode can change
Table 3. FourCast permissions apply to one bridge. OBS and other controllers retain their own authority. Real output commands
additionally require the explicit output option in Control.
Session
Source of observations
Changes available through the desk
Rehearsal
Simulated show
In-memory scenes, mixer and
outputs
Monitor
Real OBS
Observation only
Test
Real OBS
Scene and mixer edits subject to
output checks
Control
Real OBS
Production changes, including
during an active show
Start with fourcast for Rehearsal. Use fourcast --mode monitor to inspect an installation before considering
writes. For the second pass, fourcast --mode test can change real scenes, sources and audio. Leave Control and
its optional output controls out of this exercise.
14.2
A simulated review with reversible decisions
1. Load the annual review. Read Opening on Program and Holding in Preview. Select the first review block.
Check that the two scene identities remain unchanged.
2. Cue Slides. Inspect the new picture. Start the run clock and mark the segment. Press Cut once, read Program
and identify the scene now in Preview.
3. Cue Holding explicitly and use Fade to take the break. Verify Holding on Program and Slides in Preview.
The simulator swaps scene identities immediately. Mark one topic complete and defer another. Confirm the
two decisions in Progress.
4. Add a private note with an invented phrase. Export the run log and chapter text. Check that the phrase
appears only in the log. Review chapter labels for sensitive details before sharing them.
5. In the simulator only, cancel a pending recording start. Then confirm a simulated start and stop. Observe
each state change. The adapter creates no media file.
19

## Page 20

FourCast
Recovering from an uncertain cut
14.3
An offline check with isolated OBS scenes
Use a dedicated collection with unmistakably different cards. Record the profile, collection, Studio Mode setting,
both scene identities, transition and duration, input gains and mutes. Check streaming, recording, replay buffer,
virtual camera and any additional outputs in OBS. If an output is active or its state is unclear, stay in Monitor.
Compare every Preflight row against OBS. Once the checks are complete, open Test with the prepared bundle and
bindings. Cue the second card. Compare the title in native Preview with the selected agenda entry. Apply and
restore a small crop on an isolated item. Take the second card and verify Program. Recheck the transition and all
output indicators.
To practice recovery from an interruption, select a topic and cue its card. Change Preview directly in OBS. Return
to the desk and name the newly queued picture before touching Cut. Wait for the dashboard to update. Reconcile
the mismatch, then deliberately cue the intended card again. Record whether the discrepancy was noticed before
any action.
14.4
Deciding whether to issue another command
Pause additional commands and look at native Program. If the intended card is already current, leave it there.
Check the newly queued picture and the transition settings. If the old picture remains, wait for any transition in
progress to finish. Read the title in Preview, check the collection and confirm who controls the switcher. A fresh
take is appropriate only if the change is still needed and the intended picture is queued.
If Program shows an unexpected third picture, identify who currently controls the show. Check the profile, collection,
output activity and source contents with that person before resuming. Preserve the observed discrepancy in the
run log. At closeout restore the baseline, inspect each output and export the deferred list before closing the tab.
14.5
A paper copy for the person advancing the slides
The printable rehearsal sheet gives each cue a start time, an end time and a check. A portable plan compares adjacent
roles. With a matching local map, the sheet can instead compare assigned scene identities without printing them.
Mark a cue only after inspecting its contents. Marks on the sheet do not change the desk.
fourcast --example daf-01 --export-brief episode.html
Use the sheet to rehearse the change at minute eight. Let the person at the desk choose Fourfold Vision while the
presenter waits on Blakean Entomology. Have each person state the title they can see. If those titles differ, agree
who will change the document and whether that change can be shown. Repeat the exercise with a holding card in
place. The sheet records which check to make. The operator still has to look at the picture.
20

## Page 21

FourCast
Recovering from an uncertain cut
15
Reading the desk after an interruption
Figure 10. The two readings agree in this separate rehearsal. Slides is still current and Opening is queued. The banner holds the
controls while the producer checks both pictures. The reminder in the rundown addresses a different risk. Two consecutive topics
use the same scene.
15.1
Recovering the intention before touching the controls
Read the previous and refreshed scene pairs in order. In this example, a producer trying to reach Opening needs
a different action from one trying to show the next review. The former may still need a cut. The latter needs to
check the shared document. Acknowledging the banner clears a local pause. It does not send another command.
A pause in this tab leaves other controllers free to act. Confirm who is switching, wait for the native pictures to
settle and recheck any transition setting the bridge may have changed. If the observed pair cannot be established,
keep the uncertainty visible.
21

## Page 22

FourCast
Recovering from an uncertain cut
16
A study design for interrupted producers
An operator can correctly identify Slides, perform exactly one transition and still show the wrong paper. The
experiments measure scene changes. To investigate the decision a person makes after an interruption, we propose a
study in which the unit of observation is a scheduled change of topic. The study has yet to be conducted.
16.1
Two competing predictions
Brief interruptions can selectively impair a person’s ability to maintain a sequence. In a laboratory task, Altmann
and colleagues found that interruptions averaging 2.8 seconds doubled the rate of sequence errors on resumption.
Interruptions averaging 4.4 seconds tripled it. Errors unrelated to sequence showed a different pattern [Altmann
et al., 2014]. Those ratios describe that task. They supply neither an expected effect size nor a timing threshold
for a webcast.
If the selected title helps a producer retrieve the suspended goal, keeping the title beside Preview should reduce
skipped topics after an interruption. If the same highlight encourages the producer to trust the selection without
reading the picture, it could increase wrong titles when a slide changes within the expected scene. Pooling the two
kinds of error would obscure this distinction.
16.2
Comparing two desks with the same operators
Each participant would use both FourCast and OBS Studio Mode with a separate running order. Match training and
script diﬀiculty, counterbalance interface order and use different fictional titles on the two runs. Keep the outputs
idle. Collect a local research record of the Program monitor with participant consent. Crop the clips to conceal
the interface from coders. This comparison estimates the combined effect of the desk. Isolating the persistent title
would require a separate comparison within FourCast, changing only its visibility.
Assign matched boundaries to uninterrupted trials, interruptions after selection and interruptions after cueing.
Within each timing condition, leave the queued material intact, substitute another scene or replace only the title
within the correct scene. Include consecutive papers that require a page advance without a scene change. Prespecify
comparisons of omissions by interruption timing and wrong titles by substitution type. On intact trials, count
unnecessary cues and measure any delay.
16.3
Distinguishing errors, omissions and editorial holds
List eligible paper boundaries before each run. Exclude scripted breaks and expressly authorized holds in advance.
Start the observation window at the scripted handoff or, for an interrupted handoff, when the interruption ends.
In a pilot, test a ten-second window and require a title to be continuously legible for half a second. Freeze both
thresholds before the main study. A title still visible from the preceding topic counts as an omission if the producer
never moves on.
Two reviewers would independently identify the first stable new title. Code a correct first title, a wrong first title
or an omission at the deadline. After blinded scoring, flag holds that the operator declared in the session log. This
distinguishes a deliberate pause from a missed cue. Adjudicate disagreements against the original clip and report
their frequency before adjudication. Treat missing or unreadable recordings as unknown outcomes.
16.4
Estimating differences and recovery time
For each operator and interface, divide wrong first titles by all scorable eligible boundaries, including omissions.
Report omission rates alongside the primary outcome. Report missing counts. Include only operators with at least
one scorable trial on each interface in paired estimation, and report exclusions. For sensitivity bounds, include all
eligible observations and assign unknowns as wrong in FourCast and correct in OBS, then reverse the assignments.
A desk that encourages inaction could lower the wrong-title rate while increasing omissions.
Estimate the mean of the operator differences, subtracting the OBS rate from the FourCast rate. Resample whole
operators with their paired runs for an uncertainty interval.
Preserve the within-operator correlation if fitting
a secondary model. With suﬀicient independent operators, generalized estimating equations could estimate the
22

## Page 23

FourCast
Recovering from an uncertain cut
association between interface and error while accounting for interruption, their interaction and order [Liang and
Zeger, 1986]. Use a pilot to assess variation between operators before setting the main study size.
Measure time to the first correct stable title from the same origin. Right-censor unresolved trials at the deadline and
report their number. After title coding, join the masked ratings to synchronized scene and action logs to distinguish
wrong scenes, wrong titles in the right scene and repeated cuts. Research on hierarchical teams under time pressure
demonstrates that strategy can change with demand [Adelman et al., 2003]. Code a redundant check separately
from a repeated transition. Only the latter changes the picture.
16.5
Which results could transfer to a live show?
Both fault injections occur inside the bridge.
A lost network reply, a stalled video source and a disconnected
OBS process could produce different evidence at the desk.
Repeating these deterministic trials confirms their
reproducibility. It supplies no additional independent observations about the prevalence of faults. A field study
would need to distinguish the point at which each observation was made.
Table 4. Each observation has a scope. A brief loss at one receiver may coexist with an intact local picture and a different
experience at another receiver.
Observation
What it can establish
What still needs checking
HTTP status
How the bridge classified a request
Which writes took effect
Fresh scene pair
Which scenes OBS reports now
What happened between reads
Native Program picture
Which title appears locally
What a receiver displayed
Independent receiver
What arrived there at that time
Whether other viewers saw the
same thing
Experiment 3 imposes a known order on an outside cue and a bridge read. In a real installation the producer would
have to reconstruct that order. Pair a recording of a dedicated test monitor with time-stamped bridge and controller
logs. First identify intervals where clocks disagree or observations are absent. Within such an interval, an apparent
sequence in the combined log may be an artifact of clock alignment.
16.6
Returning to the paper at minute eight
In the six recovery trials, a refusal could leave the intended scene current and a successful command could put
the wrong scene back. The producer’s first question after an ambiguous response should be whether the intended
picture is already on Program. The next question is what a new transition would put there.
For the host introducing Fourfold Vision, a correct scene name answers neither question in full. Read the paper
title in the frame. If Opening is queued, another Cut would remove the slides. The appropriate change is in the
document, with a holding card first if the audience must be shielded from navigation. A claim about what viewers
received still requires a check at a receiver.
23

## Page 24

FourCast
Recovering from an uncertain cut
17
Reproducing the experiments and figures
17.1
Software, fixtures and commands
Use a prepared FourCast 0.6.0 source tree with its runtime dependencies. The initial public revision [FourCast
contributors, 2026] predates these experiments. The following commands start temporary loopback servers attached
to the simulator. They require no OBS credentials.
PYTHONPATH=src python -B scripts/probe_protocol.py
PYTHONPATH=src:. python -B -m scripts.probe_recovery
PYTHONPATH=src:. python -B -m scripts.probe_intervention
python -B scripts/plot_abstracts.py --check
Compare the outputs to experiment.json, recovery.json and intervention.json in the manuscript directory,
in that order. Their eight, six and eight records correspond to the three experiments. The final command checks
the diagrams against the recovery trials and the public episode plans.
17.2
Follow one result through the code
Table 5. The first three modules are in the FourCast package. For the competing cue, use the intervention probe and its
corresponding test. The tests compare fresh observations with the saved traces.
Question
Where to look
When is the ticket consumed?
HTTP handler in server.py
When does the bridge check Program?
Take procedure in console.py
What swaps the scenes?
Simulated transition in rehearsal.py
Which faults are injected?
scripts/probe_protocol.py and scripts/probe_
recovery.py
Which results must agree?
tests/test_probe.py and tests/test_recovery.py
17.3
Reconstruct the two shows
Run python scripts/plot_shows.py in a source copy. The schedule plot uses the same JSON examples as the desk.
The solar wind plot uses the active measurements packaged with the SynthOBS example. Preserve its observation
times and replay label.
To check the title change in the opening example, run fourcast --check --example
daf-01 and compare the Slides entries beginning at minutes five and eight.
17.4
Open materials and attribution
The FourCast repository contains the MIT-licensed software, the data for each comparison and the rendering
instructions. The Zenodo edition of this paper is available under CC BY 4.0.
Daniel Ari Friedman, Active Inference Institute, is the corresponding author. His ORCID record identifies the
author. Send correspondence to daniel@activeinference.institute.
The cover is a browser screenshot of FourCast rehearsing the SynthOBS Solar wind bundle. The operator has
completed two items and cued Gateway. The body screenshot shows a separate ReviewStream rehearsal. Both use
simulated controls and meters. Figure 1 illustrates paper 233 and explains the move to paper 196. No participant
images or live audio are required.
24

## Page 25

FourCast
Recovering from an uncertain cut
18
References
Leonard Adelman, Sheryl L. Miller, DeVere Henderson, and Michael Schoelles. Using Brunswikian theory and a
longitudinal design to study how hierarchical teams adapt to increasing levels of time pressure. Acta Psychologica,
112(2):181–206, 2003. doi: 10.1016/S0001-6918(02)00082-3.
Erik M. Altmann, J. Gregory Trafton, and David Z. Hambrick. Momentary interruptions can derail the train of
thought. Journal of Experimental Psychology: General, 143(1):215–226, 2014. doi: 10.1037/a0030986.
Andrew D. Birrell and Bruce Jay Nelson. Implementing remote procedure calls. ACM Transactions on Computer
Systems, 2(1):39–59, 1984. doi: 10.1145/2080.357392.
Mathias Broth. Seeing through screens, hearing through speakers: Managing distant studio space in television
control room interaction. Journal of Pragmatics, 41(10):1998–2016, 2009. doi: 10.1016/j.pragma.2008.09.023.
Mica R. Endsley. Toward a theory of situation awareness in dynamic systems. Human Factors, 37(1):32–64, 1995.
doi: 10.1518/001872095779049543.
Arvid Engström, Oskar Juhlin, Mark Perry, and Mathias Broth. Temporal hybridity: Mixing live video footage
with instant replay in real time. In Proceedings of the SIGCHI Conference on Human Factors in Computing
Systems, pages 1495–1504. ACM, 2010. doi: 10.1145/1753326.1753550.
Roy T. Fielding, Mark Nottingham, and Julian Reschke. HTTP semantics. RFC 9110, RFC Editor, 2022. URL
https://www.rfc-editor.org/rfc/rfc9110.html. Sections 9.2.2 and 15.6.4.
FourCast contributors.
FourCast for OBS Studio.
Software, initial public revision f48a5cc, 2026.
URL https:
//github.com/docxology/fourcast/tree/f48a5cc9f0d8d917702d94f74bb8838343ba3a49.
Daniel Ari Friedman.
docxology works catalog.
December 15 snapshot, revision 0634510, 2026.
URL https:
//github.com/docxology/docxology/blob/0634510316beade2889ca0b0e0ed4f587b8fd070/data/works.json.
Google. Request identification. API Improvement Proposal 155, 2019. URL https://google.aip.dev/155. Accessed
December 15, 2026.
Helen M. Hodgetts and Dylan M. Jones. Contextual cues aid recovery from interruption: The role of associative
activation. Journal of Experimental Psychology: Learning, Memory, and Cognition, 32(5):1120–1132, 2006. doi:
10.1037/0278-7393.32.5.1120.
Collin Lee, Seo Jin Park, Ankita Kejriwal, Satoshi Matsushita, and John Ousterhout. Implementing linearizability
at large scale and low latency. In Proceedings of the 25th Symposium on Operating Systems Principles, pages
71–86. ACM, 2015. doi: 10.1145/2815400.2815416.
Kung-Yee Liang and Scott L. Zeger. Longitudinal data analysis using generalized linear models. Biometrika, 73(1):
13–22, 1986. doi: 10.1093/biomet/73.1.13.
Model Context Protocol contributors. Model Context Protocol specification, tools, 2025. URL https://modelconte
xtprotocol.io/specification/2025-11-25/server/tools. Protocol revision of November 25, 2025.
NOAA Space Weather Prediction Center. Real-time solar wind. Plasma observations. URL https://www.swpc.noa
a.gov/products/real-time-solar-wind. One-minute data excerpt archived December 15, 2026.
OBS Project. obs-websocket protocol, version 5.x. Generated interface specification. URL https://github.com/obs
project/obs-websocket/blob/master/docs/generated/protocol.md. Accessed December 15, 2026.
Nadine B. Sarter and David D. Woods. How in the world did we ever get into that mode? Mode error and awareness
in supervisory control. Human Factors, 37(1):5–19, 1995. doi: 10.1518/001872095779049516.
Abigail J. Sellen, Gordon P. Kurtenbach, and William A. S. Buxton. The prevention of mode errors through sensory
feedback. Human–Computer Interaction, 7(2):141–164, 1992. doi: 10.1207/s15327051hci0702_1.
Linda J. Skitka, Kathleen L. Mosier, and Mark Burdick. Does automation bias decision-making?
International
Journal of Human-Computer Studies, 51(5):991–1006, 1999. doi: 10.1006/ijhc.1999.0252.
25


---
*Extraction method: pymupdf*
