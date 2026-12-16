# Full Text: FourCast — What a cut can tell us about a live stream

> Extracted from `FourCast-0.7.0.pdf`

---

## Page 1

FourCast
What a cut can tell us about a live stream
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25303666
Version 0.7.0 · December 16, 2026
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
Evidence in live production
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
When does a cut become an event?
9
8
What should a producer remember after a question?
11
9
Planning a review that can run late
12
10 What a transition log misses
13
11 From an operator’s intent to an OBS request
16
12 Experiment 1. Two causes of HTTP 503
17
13 Experiment 2. The cost of a second cut
19
14 Experiment 3. Another operator changes Preview
20
15 How much can the scene pair tell us?
21
16 When Preview disappears
23
17 Free energy at the control surface
24
18 Quantum cognitive semantics of “the right scene”
26
19 Reading the frame and tracing the sound
31
20 Can a viewer still answer when the caption arrives?
33
21 Rehearsing a handoff without broadcasting
35
22 Reading the desk after an interruption
37
23 Does a reminder outlive the task?
38
24 A study design for interrupted producers
39
25 Reproducing the experiments and figures
41
26 References
42
5

## Page 6

FourCast
Evidence in live production
4
Abstract
At minute eight of a scripted webcast, the presenter introduces a second paper. The switcher still reports Slides.
That label is correct whether the audience sees the first paper or the second. We use FourCast, a browser interface
for OBS Studio, to ask which editorial questions an operator can answer from a command reply, a scene pair or the
picture itself.
We ran 22 scripted trials with a simulated switcher. A fault before dispatch and a fault after a completed cut both
produced HTTP 503. An unconditional retry reversed one successful transition. When another operator changed
Preview, a fresh scene pair could identify an unintended target, yet a later cue could still invalidate the decision.
Across nine public schedules, 108 of 126 paper starts retain the preceding scene role.
For four equally weighted fault and timing combinations, the first status, Program and the scene pair convey zero,
one and two bits respectively about the design cell.
When half the Preview readings disappear independently,
the display is more surprising yet less informative.
A variational calculation separates those two measures.
A
counterexample identifies an observation missing from a proposed Markov blanket. We use the holographic free
energy principle to ask what crosses the boundary of the desk.
Drawing on studies of live direction, editing and audience participation, we distinguish the timing of a cut from
the interpretation of a cue. A projective model from quantum cognition and a classical response rule yield identical
synthetic judgments. A third question separates predictions about whether a producer remembers an earlier answer.
We propose tests of what happens when an operator returns to a completed cue or a viewer receives a caption just
as the graphic disappears. The trials measure software behavior, and the calculations establish limits on inference.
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
We follow a cue through three changes of scale. A crew times a shot against the speaker’s turn. A control bridge
reports what it could verify. A person interprets the resulting evidence. The same method recurs at each scale. Hold
one observation fixed, vary the history behind it and ask whether the answer to the producer’s question changes.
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
6

## Page 7

FourCast
Evidence in live production
Figure 4. ReviewStream in the simulator. The highlighted review on the right shares its Slides role with several later items.
Preview shows Presentation while Program still shows Opening. The rundown compares its selection with the two scene identities.
Inspect the title inside the picture as well. The meters below use simulated samples.
Sarter and Woods describe how multiple automation modes complicate supervisory control [Sarter and Woods,
1995]. To predict what a button will do here, distinguish the desk’s permission level, Studio Mode in OBS and the
activity of each output. A label such as “test” answers only one of those questions.
In Tower of London tasks, preparation time aided resumption and changed visual cues impaired goal retrieval
[Hodgetts and Jones, 2006]. A persistent cue might help a producer recover the topic after a question. Could the
same highlight draw attention away from a changed Preview?
5.3
Two ways for a transition to be correct
When consecutive reviews share Slides, taking Preview cannot turn the page. Advancing the shared document
may immediately change Program. To hide navigation, first take a verified holding card or prepare the page in an
independent source.
Target correctness means the intended scene is current. Content correctness requires the right paper, framing
and sound. Our switcher trials score the first. The proposed operator study scores one aspect of the second by
asking which title a person can read.
7

## Page 8

FourCast
Evidence in live production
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
Evidence in live production
7
When does a cut become an event?
At minute eight, the host says “In the next paper” while the old title remains visible. A producer might hear a
cue to advance. A viewer might hear the start of a comparison that needs the old figure for another sentence. A
technician sees an unchanged scene. Each account places a boundary at a different moment. Which moment should
a study score?
7.1
The director can know the next shot and still wait
Broth transcribes a control room preparing a video insert during an interview [Broth, 2008]. In extract 4 the director
recognizes the lead-in, checks the means of starting the insert and waits through the moderator’s unfolding turn. A
crew can achieve precise timing because it prepares early and listens for the point of release. Broth’s later account
of action at a distance describes a related production problem [Broth, 2009]. These studies show how to look for
coordination in an interaction. They supply no universal tolerance for delay.
For a solo producer, write three marks during a rehearsal. Mark when the source is ready, when the speaker releases
the illustration and when the new picture stabilizes. If the annotation ends three seconds after the planned handoff
and the page follows immediately, measuring from the plan credits those three seconds to the switcher. Measuring
from the speaker assigns them to the explanation. Retain both intervals and record who chose to wait.
7.2
Hearing continuity across a visual break
Magliano and Zacks asked people watching The Red Balloon to mark events at different scales [Magliano and Zacks,
2011]. In their first two analyses an edit helped predict fine boundaries after accounting for discontinuities. At the
coarser scale the edit term was insignificant. Their analyses of changes in action help explain why counting cuts is a
poor way to count narrative events. A film viewer’s segmentation task differs from following a scientific argument.
Sound matters to the comparison. Smith and Martin-Portugues Santacreu manipulated sound and motion across
film edits [Smith and Martin-Portugues Santacreu, 2017]. Removing audio made missed edits much rarer. Removing
motion after the cut also improved detection. A conspicuous change in a muted rehearsal could be easy to miss under
a continuing explanation. Test that conjecture by keeping the soundtrack identical across the framing comparison,
then varying audio continuity in a separate experiment.
Table 1. Four clips a producer can make with two scenes and two documents. Cross the framing change with a change of work.
Match the timing of speech, exposure and title legibility within each column. Test the manipulation on the rendered clips.
Edit made at the desk
Continue the same work
Introduce a different work
Keep the composition
Continue an annotation
Advance the shared document
Change the composition
Move to a detail of the same figure
Take a second prepared source
Use separate viewer groups to mark a visual change, locate the start of a new topic or identify which work the
speaker meant. Asking for cuts first could itself direct attention to the machinery of the presentation. If observers
mark the new topic without a cut, the page advance counts as an editorial event that the scene log missed. If they
mark a cut within a paper, ask what in the argument they believe changed.
9

## Page 10

FourCast
Evidence in live production
7.3
A live discussion of an archived measurement
Van Es treats liveness as a claim media make through the way they arrange an event and address an audience [van
Es, 2017]. Consider a host answering a question now about the peak in yesterday’s Solar Wind replay. The audience
can redirect the host’s explanation. It cannot redirect the recorded solar wind. An unqualified live badge invites
the viewer to attach a single time to both.
Give the host a line that identifies the evidence. “We’re taking questions now. This trace was recorded on December
15. Which interval should we replay?” Keep the sample timestamp visible when the host scrubs backward. A useful
test asks separately whether the viewer thinks the host can respond and whether the number describes current
conditions. One undifferentiated rating of liveness would lose the distinction.
7.4
Which slide did the chat message refer to?
Zhang and Liu measured different paths and delays for video and chat in an earlier Twitch system [Zhang and Liu,
2015]. Their measurements motivate separate clocks. Today’s delays must be measured on the actual route. Reed
shows another interval in the conversation. A streamer can look away from the primary activity, read a selected
message aloud and then answer it [Reed, 2024]. A message can sit on the desk for some time before the audience
hears it.
Suppose a viewer responds to the picture just seen, without seeking, and all times share one origin. Let 𝑡be the
arrival time of the message at the desk. Bound the sum of playout delay, response time and return delay by [𝑑𝑙, 𝑑𝑢],
and the absolute clock error by 𝜖. A segment occupying [𝑠𝑖, 𝑒𝑖) is a candidate when its interval intersects the feasible
source times,
𝒞(𝑡) = {𝑖∶𝑠𝑖≤𝑡−𝑑𝑙+ 𝜖,
𝑒𝑖> 𝑡−𝑑𝑢−𝜖}.
For a message at 08:05 and an illustrative delay of two to eight seconds with aligned clocks, the interval runs from
07:57 to 08:03. The first ReviewStream schedule puts paper 233 and paper 196 in that interval. Logging arrival to
the millisecond would still leave two candidates. Use measured playout boundaries when available. The schedule
alone identifies planned candidates. A viewer recalling a much earlier argument breaks the immediate-response
assumption altogether.
7.5
Agreement is a separate observation
Hall’s account of television discourse distinguishes the conditions under which a message is produced from the
codes brought to its reception [Hall, 1973]. A viewer may correctly identify Fourfold Vision, accurately restate the
comparison and reject its premise. A protocol that scores dissent as failed comprehension would turn the producer’s
preferred interpretation into the answer key.
Ask for the work, the claim attributed to the speaker and the viewer’s own assessment in separate fields. Retain
uncertainty and alternative readings. If a moderator chooses one question to relay, that selection shapes the public
discussion. It gives no denominator for the beliefs of silent viewers. The rest of this paper starts at the narrower
end of this problem, with the evidence a command can supply.
10

## Page 11

FourCast
Evidence in live production
8
What should a producer remember after a question?
A producer is about to advance from paper 233 to paper 196. A viewer asks about the earlier work. The producer
opens the question queue, looks up a title and returns to Slides. Somewhere in those few seconds a collaborator
may already have advanced the document. The producer needs to remember a commitment and decide whether it
still stands.
8.1
How the work of remembering moves between people and displays
In Hutchins’s account of a flight crew, setting a marker on a speed indicator changes a later task. The crew can
compare the instrument reading with a visible reference instead of retrieving a number from memory [Hutchins,
1995]. The analogy has a limit here. A speed marker and a needle share a scale. A paper number in a running
order and a title in a captured window have no such alignment unless a producer makes the work identifiable in
both places.
FourCast therefore distinguishes the pinned row from the selected row. Pinning keeps the intended title and
planned interval visible during Q&A. Returning selects the saved row and restores the segment timer paused. The
scene reading is obtained separately. A producer can recover the row without restoring an old Preview or replaying
a command. Completing or deferring the pinned row retires the reminder. A collaborator’s edit to a slide cannot
retire it automatically.
This design makes a testable wager about attention. Gilbert found that people set external reminders more often
under greater memory load and interruption [Gilbert, 2015]. A comparison of people who pin with those who do
not would confound the availability of a reminder with the diﬀiculty of the work that prompts its use. Randomize
whether the control is available. Record voluntary use as an outcome.
8.2
Why a fast return can be the wrong return
Trafton and colleagues found an early advantage from time to prepare for an interruption.
The advantage in
disruption was no longer significant in later sessions [Trafton et al., 2003]. In a related experiment a salient marker
of the last action shortened resumption time [Trafton et al., 2005]. That marker identified a past action. The
FourCast pin names a future intention. An operator who sees the intended title already in the picture should often
leave it alone.
Scullin and Bugg observed participants carrying out a previously completed intention when a cue reappeared [Scullin
and Bugg, 2013]. A useful control-room comparison must include a completed task and an explicitly superseded
task alongside a pending one. Count a second advance from the right title as an error even if the operator acts
immediately.
The timing and medium of an interruption also matter. Bailey and Konstan observed more errors overall in the
group interrupted within tasks than in the group interrupted at boundaries [Bailey and Konstan, 2006]. Nason
and Wilbiks found more errors with visual popups than with auditory notifications during a visual task [Nason and
Wilbiks, 2025]. Neither comparison establishes that a sound should interrupt the guest. Start with a stationary cue
the producer can consult. Test alerts separately, with intelligible speech as a competing demand.
11

## Page 12

FourCast
Evidence in live production
9
Planning a review that can run late
Consider a ReviewStream 2026 episode devoted to the year’s publications. The example gives the producer an
eighty-minute budget. Each row of the bundle assigns a label, a role and a duration in whole minutes. A role names
a job such as Slides. The binding supplied at launch identifies the scene that performs that job on this installation.
A colleague can rehearse the same sequence against a different set of cameras and cards.
9.1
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
9.2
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
12

## Page 13

FourCast
Evidence in live production
9.3
Matching the run clock to the final edit
The segment countdown belongs to the current discussion. The run clock spans topics. A media file has a third
time base. If recording began ten seconds after the run clock, a mark at six minutes corresponds to five minutes
and fifty seconds of continuous recording. A pause or deleted passage breaks that simple offset.
In Log, preview a signed offset to shift all chapter times together. Edit individual timestamps where the recording
paused. Preview the result again before exporting. The private log retains the original time base. Export it before
closing the tab. For each candidate chapter, locate a spoken title or visible page change in the final edit. Compare
those landmarks at the start and end of each uninterrupted interval. A mark documents an operator decision. The
edited media determines the timestamp a viewer can use.
10
What a transition log misses
10.1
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
10.2
Counting title changes within a role
Count each entry into a paper as one boundary, including the first after a break. In each of the nine episode files,
two runs of seven papers supply fourteen boundaries. Each run begins with a change to Slides. The six remaining
boundaries in that run keep the same role. Across the series, 108 of 126 paper starts therefore follow another Slides
entry. Only eighteen follow a different role.
A producer who binds every Slides entry to one scene could present six out of every seven papers without a scene
change at the handoff. This is a property of the scripts. An operator might still insert a holding card, and another
studio might bind successive entries to different sources. These handoffs are useful places to test whether an operator
notices an old title. Their frequency gives no estimate of how often a producer makes that mistake.
13

## Page 14

FourCast
Evidence in live production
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
10.3
Checking the title at minute eight
At minute eight of episode one, the expected catalog number changes from 233 to 196. Ask the operator to locate
the new number in the rundown and read the visible title in Program. If the previous paper remains visible, advance
the source. Taking Preview could replace the slides with another composition. A useful rehearsal intervention is to
leave the old slide on screen for one boundary and measure the time until someone detects the mismatch.
14

## Page 15

FourCast
Evidence in live production
10.4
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
15

## Page 16

FourCast
Evidence in live production
11
From an operator’s intent to an OBS request
Cue names the scene the operator wants. Take acts on whatever is queued when the switcher processes the transition.
The difference is easy to miss because both commands can produce exactly the picture the operator expects. It
becomes consequential the first time a reply arrives late or a second operator intervenes.
11.1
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
11.2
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
11.3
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
11.4
Why a request identifier cannot prove completion
An OBS WebSocket requestId matches a response to a particular call. A FourCast ticket indicates eligibility to
attempt a command. A durable operation identifier could let a caller ask for the outcome of an earlier attempt.
Only the first two appear on this path.
16

## Page 17

FourCast
Evidence in live production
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
11.5
What a read-only assistant can verify
A separate Model Context Protocol service exposes tools for inspecting public examples, computing timings, finding
bibliographic records and checking an inline agenda [Model Context Protocol contributors, 2025]. It uses standard
input and output. By default it has no OBS connection.
An optional read-only tool compares two switcher observations. It reports scene counts, output flags and whether
Preview matches Program. It omits names, images and local identifiers. Agreement at two times is compatible with
a change and a reversal between them. The tool cannot identify the paper on screen or initiate a transition.
12
Experiment 1. Two causes of HTTP 503
Can an operator infer from an error response whether Program changed? A single pair of episodes with identical
response codes and different final scene identities would rule out that inference. We constructed such a pair and
added six comparison conditions to identify where the bridge refuses work.
12.1
Apparatus and outcome measures
Each episode starts a fresh loopback server attached to the in-memory rehearsal adapter. The ordinary HTTP
handler, ticket store, dispatcher and transition code execute in the test process. The adapter supplies Opening on
Program and Holding in Preview. A counter advances only after the adapter completes a transition request. No
connection to an OBS instance or streaming service is made.
The client requests state and sends a Cut with the returned guard and ticket. In the replay condition it sends the
identical command twice. For each episode we retain the HTTP status sequence, the completed transition count
and both scene identities from a separate state request after the intervention ends. The counter distinguishes a
completed transition from a final scene that might also have been reached by other means.
12.2
Fault injection and comparison conditions
The baseline leaves the show unchanged before the request. For a stale observation we replace Preview with Slides
after the initial read. For expiry we subtract six seconds from the ticket’s stored issue time. To induce contention
we hold the shared lock across the action request. In the output condition the simulated recording is already active
when the desk first reads state in Test mode. All other episodes use Rehearsal mode.
The paired faults raise the same runtime exception at two different boundaries. The early fault raises the exception
as dispatch begins. The late fault replaces the state refresh performed by the HTTP handler after dispatch returns.
The fault is removed before the separate state request. Both faults are deterministic interventions. Neither depends
on the timing of a network outage.
17

## Page 18

FourCast
Evidence in live production
12.3
Nine action requests in eight rehearsals
Table 2. Each row starts with a fresh show. The Cuts column totals completed simulated transitions across the row. Program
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
12.4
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
18

## Page 19

FourCast
Evidence in live production
13
Experiment 2. The cost of a second cut
The paired faults distinguish two switcher states. To find out whether that distinction changes the decision, we held
the goal fixed at Holding and varied what the client did after the error. Figure 3 presents the six resulting trials.
13.1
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
13.2
A successful second request can undo the first
After the dispatch fault, Program still showed Opening. Replay returned 409 and left it there. Both policies that
used a fresh ticket sent a Cut, received 200 and reached Holding in one transition.
After the refresh fault, Holding was already current. Replay again returned 409. The unconditional second Cut
returned 200 and put Opening back on Program. The client that checked the target issued no second action. It
finished on Holding with one transition.
Across the six trials the client made eighteen state requests and eleven action requests. The unconditional retries
both returned HTTP 200. Their response bodies reported different Program scenes. The same status accompanied
a necessary change in one case and an unwanted reversal in the other.
13.3
Why either monitor suﬀiced in these trials
In these two complementary scene pairs, either monitor alone would support the same choice. The trials cannot
isolate the benefit of checking both. The simulation gives the operator a stable scene pair, working follow-up reads,
an immediate swap and exclusive control. A real producer cannot assume any of these conditions. If both monitors
lack the intended picture, the rule withholds a cut and leaves the problem unresolved. If a shared source changes
while its identity stays fixed, the rule cannot detect it.
Use the observation to decide what is needed now. Wait for the transition to settle in OBS. Inspect the content on
both monitors. If another person has intervened, establish who is switching before proceeding. A later observation
of the right picture cannot tell a producer how long a wrong one might have been visible.
13.4
Recording gaps in an incident log
In the two unconditional retries, the sequence of status codes was identical. An incident log containing only those
codes would make a successful recovery indistinguishable from a reversal. Record the intended title before the first
attempt. For each action, retain the observation time, scene pair before the command, status code and scene pair
observed afterward. Keep tickets and session credentials out of the log.
A gap in the observation record carries information of its own. If the refresh fails, leave that observation missing
and record the later reading at its actual time. Copying the later result back into the gap would make a possible
intervening change invisible.
19

## Page 20

FourCast
Evidence in live production
14
Experiment 3. Another operator changes Preview
In all six recovery reads in Experiment 2, finding Opening on Program implied that Holding was still queued. We
broke that relationship by inserting a cue from outside the bridge. This lets us ask whether a current observation
can authorize the wrong action.
14.1
A cue on either side of the recovery read
Each trial starts with Opening on Program and Holding in Preview. The first attempt to take Holding encounters
one of the previous two faults. A direct call to the simulated switcher models another operator queueing Slides
independently of the bridge’s ticket store. We place that cue immediately before or immediately after the recovery
read. No clock or random delay determines the order.
The Program rule requests a fresh Cut whenever Holding is absent from Program. The pair rule also requires
Holding to be in Preview. Each rule gets a new show for each combination of cue timing and fault. Both rules
retain the original goal of Holding throughout.
14.2
An up-to-date observation can support the wrong cut
Table 3. Each result gives final Program and the reply to the retry. A hold means the rule issued no second action. Each of the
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
14.3
Refusing an action and completing a task
A guard can detect a change since the last observation. It cannot recover an intention that predates the observation.
The pair rule avoided a wrong cut in the first row, yet the producer still needed to coordinate with the other operator
and cue Holding again. The next step was a conversation.
These trials model a competing cue at two specified times. They leave open the interval between the final check
inside the dispatcher and the write in OBS. They also assume that the source behind a scene identifier remains
unchanged.
20

## Page 21

FourCast
Evidence in live production
15
How much can the scene pair tell us?
In Experiment 3, a 503 occurs in every trial. Yet the next question has several possible meanings. Did the cut
happen? Is Holding ready to take? Will the next request succeed? A display can settle one of these questions while
leaving the others open.
15.1
A criterion for answering a question from a display
Let 𝑧denote one possible history up to a read. Let ℎ(𝑧) be the visible fields and 𝑔(𝑧) the answer we want. An exact
decoder 𝑓with 𝑔= 𝑓∘ℎexists on the histories under consideration precisely when
ℎ(𝑧) = ℎ(𝑧′) ⟹𝑔(𝑧) = 𝑔(𝑧′).
Proof. Equal inputs give the same decoder output. Conversely, choose one history for each observed value and
give the decoder that history’s answer. The implication guarantees that any other choice gives the same answer.
The criterion applies only to the histories included in the comparison.
For the two faults in Experiment 1, let the question be whether a transition completed. The two identical status
codes and different counts violate the criterion. Adding Program resolves that particular collision. Now hold both
scene names fixed and replace paper 233 with 196 in the shared source. The scene pair fails the same test for the
title. This second comparison is a constructed source change. The adapter did not inspect a slide.
This gives a practical audit for a proposed display. Start with a claim such as “the viewer saw the new title.” Try
two histories in which all proposed fields agree and a receiver stalls in just one. A single collision defeats the decoder
on that set. Passing a finite list of checks leaves open collisions outside the list. The distinction also explains why
a new scene label and a picture from a second receiver can have very different value.
15.2
Four equally weighted situations
Take the four combinations of fault and cue timing in Experiment 3. The two policies agree on the evidence before
retrying in every combination. Count each combination once and assign probability one quarter by design. Let 𝑍
index the combination and 𝑂the fields shown. Shannon’s measure counts distinctions among possible messages
[Shannon, 1948]. With logarithms to base two, the uncertainty and the information gained are
𝐻(𝑍) = −∑
𝑧
𝑝(𝑧) log2 𝑝(𝑧),
𝐼(𝑍; 𝑂) = 𝐻(𝑍) −𝐻(𝑍∣𝑂).
Here conditional entropy averages the uncertainty in each group over its probability. These observations are deter-
ministic functions of the design cell. Consequently 𝐼(𝑍; 𝑂) = 𝐻(𝑂) ≤log2 |im ℎ|. Only outcomes actually possible
under this design enter the bound. Character count and monitor resolution play no role.
Program partitions the four situations into two groups. The pair separates all four, including whether a competing
cue was placed before or after the read.
This last inference is possible only because the script guarantees one
competing cue. A real operator who sees Holding queued cannot infer that someone will replace it a moment later.
21

## Page 22

FourCast
Evidence in live production
03
What one read reveals
Experiment 3 / before retry
Fault
Cue
Status
Program
Preview
Dispatch
Before
Dispatch
After
Refresh
Before
Refresh
After
503
0 bits
Opening
Holding
1 bit
Slides
Holding
Slides
Opening
2 bits
Information to this point
Figure 9. Each row uses the first response and the subsequent read, before the policies diverge. Each vertical block groups rows
with the same evidence so far. Cue timing is relative to the read. Preview separates the two rows with Opening on Program.
Only one has Holding queued. The competing cue in that row later makes the retry stale.
15.3
Knowing the present and predicting the next write
Define 𝐷= 1 when Holding is absent from Program and present in Preview at the read. In the Opening group
exactly one of two rows qualifies. In the Holding group neither qualifies. Thus 𝐻(𝐷∣Program) is half of one bit
plus half of zero bits. Adding Preview removes the remaining half bit. Of the full extra bit that Preview provides
about the experiment, only half a bit bears on this particular predicate.
A status-only observer can always answer “no” and be right in three of four cells. With symmetric error costs, seeing
Program still gives three correct answers in expectation under optimal guessing. Both Opening cases tie. The scene
pair raises the score to four. Information gain and a change in the best decision need not coincide. Blackwell’s
comparison of experiments explains why the extra field cannot hurt an ideal decision maker who can ignore it at
zero cost [Blackwell, 1953]. An operator who must divert attention to read it faces a different cost.
The single qualifying row is also the one where the later cue invalidates the pair rule’s retry. It receives 409. If the
aim were to predict a successful retry, these traces would be a poor training set. The pair rule attempts only one
retry and the outcome of a withheld action is unobserved under that rule.
15.4
How many titles fit inside Slides?
Draw one of the 126 catalog entries uniformly, regardless of duration. All have the same role. The uncertainty
about the catalog number given Slides is log2 126 = 6.98 bits. Naming the episode reduces it to log2 14 = 3.81 bits.
Naming the episode and the side of the break leaves log2 7 = 2.81 bits. Reading a unique catalog number resolves
the scheduled entry. The source could still display a different document. Sampling a random minute instead would
give longer talks more weight.
22

## Page 23

FourCast
Evidence in live production
16
When Preview disappears
Suppose the producer has a current Program reading and Preview is sometimes unavailable. A missing reading must
be visible as missing. Retaining a previous title without its age would create a different task, since the operator
would have to detect that an apparently valid observation came from another time.
16.1
Losing half the readings
Keep the four equally likely histories. Independently erase Preview with probability 𝑒, replacing it with a distinct
symbol. Call the resulting display 𝑂𝑒. Given a history, the likelihood assigns mass 𝑒to its Program with a missing
symbol and 1 −𝑒to its intact pair, with zero elsewhere. When Preview survives, the pair identifies the cell. When
it disappears, the two cells sharing Program remain equally likely. Only the Opening pair differs on eligibility 𝐷.
Thus
𝐻(𝑍∣𝑂𝑒) = 𝑒,
𝐼(𝑍; 𝑂𝑒) = 2 −𝑒,
𝐻(𝐷∣𝑂𝑒) = 𝑒/2.
With one unit of loss for either classification error, the minimum error is 𝑒/4. A mistake is possible only on Opening
with Preview missing, an event with probability 𝑒/2, where either guess fails half the time. At 𝑒= 1/2 the remaining
information about the cell is 1.5 bits and the error rate is one eighth. This is a prediction about classifying the read.
Acting on it would incur other costs.
There is a second consequence for free energy. The missing symbol carries information about the channel itself.
Writing ℎ2 for binary entropy, 𝐻(𝑂𝑒) = 2 −𝑒+ ℎ2(𝑒) bits. At half erasure the expected surprise of the display rises
from two to 2.5 bits while its information about the cell falls. The average of the minimized variational objective
below is then 2.5 ln 2 nats. A more surprising display can teach the producer less.
16.2
Identical uptime, different evidence
Let 𝑒1 and 𝑒0 be the probabilities that Preview disappears in the eligible and ineligible Opening cases. If their sum
is positive, Bayes’ rule gives
𝑝(𝐷= 1 ∣Opening, missing) =
𝑒1
𝑒1 + 𝑒0
.
The optimal error over all four histories becomes min(𝑒1, 𝑒0)/4. Change the two probabilities from (1/2, 1/2) to
(1, 0) and leave the Holding cases unchanged. The missing fraction is identical. In the second construction every
missing Opening reading identifies the eligible case. That inference depends entirely on knowing the loss mechanism.
The full pair can simulate either erasure channel in this design. An observer with the full pair and costless processing
can therefore do at least as well. Ranking arbitrary channels by bits alone lacks that guarantee [Rauh et al., 2017].
Moreover, distinct models for unseen outcomes can agree on observed data [Molenberghs et al., 2008]. The two
numerical examples here match only in uptime. To estimate conditional loss, retain an independent reference during
a controlled rehearsal and vary failures deliberately. In production an expired read calls for verification.
23

## Page 24

FourCast
Evidence in live production
17
Free energy at the control surface
The constant 503 is perfectly predictable and tells us nothing about the fault. How well does a belief fit a signal?
What would a new signal teach us? When could these signals define a system boundary?
17.1
A generative model small enough to enumerate
Give each design cell prior mass 1/4. For readout ℎ, set 𝑝ℎ(𝑜∣𝑧) to one if ℎ(𝑧) = 𝑜and zero otherwise. For an
observation 𝑜of positive probability and a belief 𝑞over compatible cells, the variational free energy in nats is
𝐹ℎ(𝑞, 𝑜) = ∑
𝑧
𝑞(𝑧) ln
𝑞(𝑧)
𝑝ℎ(𝑧, 𝑜).
Substituting 𝑝ℎ(𝑧, 𝑜) = 𝑝ℎ(𝑧∣𝑜)𝑝ℎ(𝑜) gives
𝐹ℎ(𝑞, 𝑜) = 𝐷KL(𝑞‖ 𝑝ℎ(𝑧∣𝑜)) −ln 𝑝ℎ(𝑜).
The divergence is nonnegative and vanishes at the posterior [Friston, 2010]. Zero weights contribute zero. Positive
mass on an impossible cell incurs infinite cost. A noisy display needs its own likelihood.
Given Opening, the posterior splits equally between the dispatch cases. The minimum is ln 2. Certainty of the early
cue costs another ln 2 in divergence. Revising that belief improves the fit. Looking at Preview changes the evidence.
Table 4. Each channel defines its own observation alphabet. The status is certain, each Program value has probability one half
and each pair one quarter. More surprising individual outcomes coexist with better discrimination. No values were fitted to
operator behavior.
Observation channel
𝐼(𝑍; 𝑂) in bits
𝐻(𝐷∣𝑂) in bits
Mean minimum 𝐹ℎin nats
First status
0
0.811
0
Program
1
0.500
0.693
Scene pair
2
0
1.386
17.2
Choosing a check before seeing its result
For a proposed observation 𝑂and existing evidence 𝑏, the expected gain about a target 𝑍averages 𝐷KL(𝑝(𝑧∣
𝑜, 𝑏) ‖ 𝑝(𝑧∣𝑏)) over possible outcomes 𝑜. With a base-two logarithm this gives the remaining entropy before the
check minus its expected value afterward. In active inference this kind of epistemic value contributes to policy
evaluation alongside preferences for outcomes [Friston et al., 2015]. Minimizing the last column across different
sensors would select the constant status. It would confuse fitting a belief to a given signal with choosing a useful
signal.
For an editorial decision, specify the loss. Suppose an unnecessary cut costs 𝑐𝑤, a missed eligible handoff costs 𝑐𝑚
and correct choices cost zero. If the state stays fixed and the probability of eligibility is 𝑟, taking the cut minimizes
this two-action loss when (1 −𝑟)𝑐𝑤< 𝑟𝑐𝑚. A perfect check before acting is worth at most the smaller of these two
expected losses. If both costs are one and Program says Opening, that ceiling is one half. If Holding is current, the
ceiling is zero.
This calculation freezes the state. A real cut still needs authorization and a current guard. Another operator may
intervene during a read. A dynamic model needs transition probabilities, delays and costs for waiting, re-cueing
and refusal that four scripted cases cannot supply.
24

## Page 25

FourCast
Evidence in live production
17.3
What the holographic free energy principle adds
Fields, Glazebrook and Marcianò formulate a generalized holographic principle for separable systems [Fields et al.,
2022b]. They ask what two finite systems can learn about one another through their interaction. In their con-
struction, the classical information accessible across a partition is limited by the distinguishable interactions at that
boundary. Their “screen” is a way of representing that exchange. Counting the pixels of a physical monitor would
answer a different question.
Fields, Friston, Glazebrook and Levin apply this construction to the free energy principle [Fields et al., 2022a].
In section 2.3 they consider a bipartite quantum system with suﬀiciently weak interaction for an approximately
separable description over the interval of interest. Their Figure 1 represents a preparation by one system and a
measurement by the other on an auxiliary array of qubits. The two directions of exchange play active and sensory
roles. A quantum reference frame gives physical meaning to a reading by specifying how a measurement is made.
In their language a reference sector supports reidentification while a pointer sector supplies changing readings. The
distinction matters when a source stays put and its contents change.
A productive question for FourCast follows. What must remain identifiable while the reading changes?
To compare two frames the producer needs continuity of the source, the capture region and the relevant clock.
A fixed scene name is compatible with a new document in a window. A fixed number on a Solar Wind card is
compatible with a stopped feed or a second sample of the same speed. Retain the source identifier and observation
time alongside the value. Then test the identification by replacing the window or freezing the timestamp during
rehearsal.
The finite decoder criterion above follows from ordinary functions. The entropy bound follows from a classical
distribution. Neither calculation estimates a physical interaction Hamiltonian, establishes separability or identifies
the dashboard with a quantum reference frame. The holographic account motivates the choice of measurements. It
does not furnish a microscopic model of OBS.
Write a desk reading as (𝑅𝑡, 𝑉𝑡), with 𝑅𝑡the source and capture configuration and 𝑉𝑡the timestamped value. If
𝑅𝑡changes, the difference between successive values can mix a source substitution with a change in the measured
process. Even equality of 𝑅𝑡only supports continuity at the chosen resolution. A guest can change pages behind
the same capture.
17.4
A proposed Markov blanket can fail
To claim that fields 𝐵statistically screen an internal memory 𝑀from an external variable 𝑋, specify a joint law
and test
𝑝(𝑚, 𝑥∣𝑏) = 𝑝(𝑚∣𝑏)𝑝(𝑥∣𝑏)
for every supported 𝑏. A diagram with arrows passing through one box cannot establish that equality. Aguilera
and colleagues give examples in which sparse dynamical coupling fails to imply the desired independence [Aguilera
et al., 2022]. Heins and Da Costa derive additional conditions for Gaussian steady states [Heins and Da Costa,
2022]. Those results concern dynamical systems with specified distributions. They warrant care when transferring
the language of blankets to a workstation.
For a counterexample, keep 𝐵fixed at the same scene pair. Let a fair bit 𝑋select the paper on the slide. Let a
producer who can read the native monitor remember the title perfectly, so 𝑀= 𝑋. Then 𝑝(𝑀= 1, 𝑋= 1 ∣𝐵) = 1/2,
while the product of the two marginals is 1/4. The omitted video path carries one bit. Adding the title would screen
this particular dependence trivially. A private talkback channel or memory of a prior cue could defeat the enlarged
boundary for another variable.
This example rules out a universal claim for the two labels. To investigate a particular installation, specify the
sampling interval and channels, vary the title independently of the labels and compare predictions of the operator’s
report with and without the omitted channel. Predictive improvement is evidence against the proposed screening
under that design. Failure to detect improvement leaves other paths and limited power open.
25

## Page 26

FourCast
Evidence in live production
18
Quantum cognitive semantics of “the right scene”
“Slides is right” can mean that the requested composition is on Program. It can also mean that the speaker’s paper
is legible there. In the opening example the first reading is true and the second false. A producer who answers one
question may have just changed the standard by which they answer the next.
18.1
From a phrase to a pair of judgments
Bruza and colleagues ask whether interpretations of the constituents of a compound under different primes can
be accommodated in a joint probability model [Bruza et al., 2015]. Hwang proposes a model in which readers’
judgments about a text depend on the probes they have already answered [Hwang, 2026].
These are different
problems. A study of a production cue needs to distinguish the interpretation of the phrase from the effect of
eliciting a second report.
First ask a separate sample what evidence would make “Slides is right” true. Code references to the scene label, the
visible work, both, or a different criterion. Keep the original explanations. If almost everyone spontaneously uses
the same criterion, the ambiguity account loses force even if an order effect appears later.
For the order test, show a frozen monitor with the requested role, resolved scene binding, actual Program label,
expected title and legible picture all visible. Ask two adjacent yes-or-no questions in randomized order.
• A. Does Program use the scene assigned to this cue?
• B. Does the title in the picture match the scheduled paper?
Vary the true answers independently. A different composition can contain the correct document. A correctly named
composition can contain the wrong one. Neither the image nor the answer key changes between questions. The two
objective checks commute. Reading the scene and reading the title in either order gives the same answer key.
A classical baseline has a joint distribution over the two answers that is fixed before either question is asked. It
predicts 𝑝𝐴𝐵(𝑖, 𝑗) = 𝑝𝐵𝐴(𝑗, 𝑖) in every cell after matching frames. This assumption can fail because the first question
directs attention toward the label or away from it. Such a failure motivates models of state change, including classical
ones.
18.2
A testable restriction on question order
Represent the initial judgment state for a fixed stimulus population by a positive semidefinite matrix 𝜌of trace one.
Both order arms must sample the same initial state in distribution. Let 𝑃and 𝑄be fixed orthogonal projectors
onto the respective yes subspaces. Each is self-adjoint and idempotent. Their subspaces need not be orthogonal to
each other. Write 𝑃+ = 𝑃, 𝑃−= 𝐼−𝑃and use the same convention for 𝑄.
With the Lüders update after the first answer and no intervening evolution, the probability of answering 𝑖to A then
𝑗to B is
𝑝𝐴𝐵(𝑖, 𝑗) = tr(𝑄𝑗𝑃𝑖𝜌𝑃𝑖𝑄𝑗).
Exchange 𝑃and 𝑄for the other order. The trace includes the probability of the first answer, so these are joint
probabilities. The second answer can depend on which question came first. For commuting projectors the joint
probabilities agree after the answers are put back in the same question order. Noncommutation permits an order
effect without requiring one in every state.
26

## Page 27

FourCast
Evidence in live production
18.3
What an order effect cannot establish
Let 𝐷𝐴𝐵be the probability of different answers within order AB. By cyclicity of trace its operator is
𝑃(𝐼−𝑄)𝑃+ (𝐼−𝑃)𝑄(𝐼−𝑃) = 𝑃+ 𝑄−𝑃𝑄−𝑄𝑃= (𝑃−𝑄)2.
Swapping 𝑃and 𝑄leaves this expression unchanged. Hence 𝐷𝐴𝐵= 𝐷𝐵𝐴= 𝐷∗, the quantum question order equality
derived by Wang and Busemeyer [Wang and Busemeyer, 2013]. Wang and colleagues studied the pattern in survey
and laboratory responses [Wang et al., 2014]. Their comparison involving intervening information explains why a
changed Preview between questions would compromise this test. Boyer-Kassem and colleagues reanalyzed the same
data and found widespread failures of stronger reciprocity constraints for nondegenerate models [Boyer-Kassem
et al., 2016]. Agreement on the sum can conceal discrepancies between individual cells.
A second necessary condition follows from the same operator. Let 𝑎= tr(𝜌𝑃) and 𝑏= tr(𝜌𝑄) be the respective
first-question yes rates. The variance of the self-adjoint operator 𝑃−𝑄cannot be negative. Therefore
(𝑎−𝑏)2 ≤tr(𝜌(𝑃−𝑄)2) = 𝐷∗.
Consider a classical respondent who says yes first with probability 0.9 for A and 0.1 for B, then reverses that answer
with probability 0.1 in either order. Both disagreement rates are 0.1. The squared first-rate gap is 0.64. This
respondent passes the equality and violates the variance bound. The two checks address different weaknesses of a
proposed fit.
18.4
Two accounts with identical predictions
A stronger warning comes from a case in which every cell agrees.
Take 𝑃to project onto (1, 0) and 𝑄onto
(
√
3/2, 1/2). Choose a real symmetric 𝜌with diagonal entries 0.8 and 0.2 and both off-diagonal entries −0.1/
√
3.
It has trace one and positive determinant. Direct substitution gives the first two rows below.
Table 5. Synthetic probabilities in the order asked. The first answer in BA concerns the title. The two generators agree on all
eight probabilities, including disagreement of 0.25 in each order.
Generator and order
Yes, yes
Yes, no
No, yes
No, no
Projection AB
0.60
0.20
0.05
0.15
Projection BA
0.45
0.15
0.10
0.30
Classical AB
0.60
0.20
0.05
0.15
Classical BA
0.45
0.15
0.10
0.30
The classical generator says yes to A first with probability 0.8 or to B first with probability 0.6. It then flips the
first answer with probability 0.25. Both generators predict a drop in A from 0.80 first to 0.55 second and a rise
in B from 0.60 first to 0.65 second. A larger sample of these same two distributions could never distinguish the
generators. Dynamic Bayesian accounts also make order dependence possible [Moreira and de Barros, 2021].
27

## Page 28

FourCast
Evidence in live production
18.5
A tighter test using the same answers
Even a table that passes the equality and the variance check can be incompatible with the projective model. Consider
a producer who almost always aﬀirms the scene when asked first, yet divides evenly on the title when asked first.
How far can the first answer pull the second? The two first-answer rates constrain this change.
04
Which reports can coexist?
Synthetic judgments
First yes rates
0
0.25
0.5
0.75
1
A 0.80 B 0.60
0.25
A 0.90 B 0.10
0.10
A 0.99 B 0.50
0.30
Covariance interval
Variance floor
Disagreement
Figure 10. Each red dot is the probability of giving different answers in either order. The black tick marks the lower bound from
the variance of the difference. The green interval uses both marginal variances. The third dot clears the black tick but falls
outside the interval. All three cases are synthetic.
Write 𝐶= Re tr(𝜌𝑃𝑄) −𝑎𝑏. Expanding the disagreement operator gives 𝐷∗= 𝑎+ 𝑏−2𝑎𝑏−2𝐶. Apply Cauchy–
Schwarz to the centered operators 𝑃−𝑎𝐼and 𝑄−𝑏𝐼with the positive semidefinite form tr(𝜌𝑋†𝑌). Their squared
lengths are 𝑎(1 −𝑎) and 𝑏(1 −𝑏) because the projectors square to themselves. The real part of the product cannot
exceed the product of the lengths in magnitude. Hence
|𝐷∗−(𝑎+ 𝑏−2𝑎𝑏)| ≤2√𝑎(1 −𝑎)𝑏(1 −𝑏).
The lower endpoint exceeds or equals the variance floor. Subtracting (𝑎−𝑏)2 leaves the square of the difference
between the two marginal standard deviations. Large differences in response variability make this check especially
useful.
In the third example 𝑎= 0.99 and 𝑏= 0.50. A classical flip probability of 0.30 produces equal disagreement in both
orders. It exceeds the variance floor of 0.2401. Yet the allowed interval runs only from about 0.401 to 0.599. No
choice of dimension or common initial state can reproduce those three population values with the specified projective
update.
These checks use three summaries. Passing them cannot establish a fit to the individual joint cells. For actual
counts, recompute the endpoints on each joint uncertainty draw.
Near a zero or one response rate, simulate
coverage under the constrained model before interpreting small departures. A zero count in a finite sample cannot
fix the corresponding population probability at zero.
28

## Page 29

FourCast
Evidence in live production
18.6
A study that could change the model
Randomize the order of the first pair within each frame. Use the same frames in both arms, with equal weights
across the four truth combinations. Keep the display frozen, give no feedback and withhold action controls. Use each
producer’s first pair for the primary test. Analyze later trials separately for practice and carryover, counterbalancing
frame positions and never repeating a frame for a producer. Record both responses, time and omissions. A missing
answer has no implied polarity.
Before collecting the main sample, specify the primary stimulus class, a smallest meaningful difference in disagree-
ment, the coding of missing pairs and the target precision. Estimate the difference 𝐷𝐴𝐵−𝐷𝐵𝐴within matched
stimulus classes.
A confidence interval wholly inside the prespecified equivalence margin supports approximate
equality at that resolution. A wide interval spanning zero remains inconclusive. Resample producers within frame
and order strata. On each draw recompute the difference and both margins 𝐷𝐴𝐵−(𝑎−𝑏)2 and 𝐷𝐵𝐴−(𝑎−𝑏)2.
Include the distances to both covariance endpoints for each order and use simultaneous intervals across the con-
trasts. Preserve whole producer histories for the repeat analysis. To generalize to new works, also account for item
sampling or repeat on held-out works.
Report the eight cells even if the equality holds. In a two-dimensional rank-one model the probability of a second
yes after a first yes is the same squared overlap in both orders. A first no gives the complementary probability.
Estimate these conditionals only when the denominator is supported. Test those restrictions separately from the
general equality. Mixtures of different stimuli with different overlaps can invalidate a pooled conditional comparison.
Compare predictive log loss on producers excluded from fitting. Use a model with fixed answer rates independent
of order, a classical transition rule that conditions on the preceding response, and a constrained projective model
with its state and probes shared across orders. Declare the parameter sharing and regularization before fitting. An
unrestricted pair of conditional tables can reproduce any two joint distributions. If models tie, retain the ambiguity.
A future test could add a third prompt about whether the slide supports the spoken claim, with probe parameters
set on separate calibration trials before predicting new sequences.
18.7
From an answer to an editorial decision
The test concerns how a producer interprets evidence already in view. In a live cut, looking again can yield a
different image. A late guest cue is a change in the world. Recovering a goal after an interruption is a change in
memory. Answering a question about a frozen display may change the criterion applied to the next question. All
three can produce different reports at different times. Only the last belongs in the order test as designed.
A practical change requires no commitment to a particular cognitive model. During handoff, say “Program is Slides.
The paper is still 233.” That sentence separates a successful scene selection from an outstanding editorial task.
Whether the wording improves recovery belongs in the operator study below. The probabilities in this section are
calculations, and no participants have supplied responses.
29

## Page 30

FourCast
Evidence in live production
18.8
Ask again while the picture stays still
Two models that agree on the first pair can disagree on a third response. Repeat the exact wording of A after B.
Keep the picture frozen. A producer can answer A the same way twice by remembering the first answer, by reading
the field twice, or because B leaves the relevant state intact. These explanations need different controls.
Khrennikov and colleagues identified a tension between order effects and exact repeatability across intervening
questions under specified measurement assumptions [Khrennikov et al., 2014]. Busemeyer and Wang tested graded
responses in 325 participants. Their repeat correlations differ from the binary agreement measure used here [Buse-
meyer and Wang, 2017]. Ozawa and Khrennikov constructed a more general instrument model in which an answer
can update the state by a different rule [Ozawa and Khrennikov, 2020]. A result against a particular projection rule
need not disqualify an entire family of probabilistic models.
18.8.1
A prediction before seeing the third answer
Use the same two-dimensional, rank-one example. Given either answer to A, the probability that the answer to B
has the same sign is 𝑐= 0.75. The reverse transition has the same overlap. The two paths back to the original sign
yield
𝑝(𝐴3 = 𝐴1 ∣𝐴𝐵𝐴) = 𝑐2 + (1 −𝑐)2 = 0.625.
Immediate repetition AA instead predicts agreement one. A memoryless classical process which flips the sign with
probability 1 −𝑐at each change of question gives the very same 0.625. A classical process that caches the first
answer to each question gives the same AB and BA tables yet predicts perfect ABA agreement. It retrieves A from
the cache even if B elicited a different answer. The third report can distinguish these last two mechanisms. It still
cannot select a unique interpretation of the shared prediction.
18.8.2
A test that separates repetition from elapsed time
Assign new participants to AA, ABA, BAB and BB. Add a time-matched neutral task between repetitions in
separate arms. Estimate the overlap and the first-response rates 𝑎, 𝑏on the original two-question arms, freeze all
three, and predict the complete eight-cell ABA and BAB distributions before looking at repeats. Report repeated
agreement conditional on the first sign and the middle answer. A changed answer on immediate repetition would
already challenge the ideal update or the assumed reliability of the response device.
An unanswered question is a separate event. Leng and colleagues showed in simulations that dropping deadline
omissions can distort parameters recovered from evidence accumulation models [Leng et al., 2026]. For a simpler
assumption-free check, if 𝑚of 𝑛assigned sequences lack a usable comparison and 𝑟observed sequences agree,
agreement over the assigned sequences lies between 𝑟/𝑛and (𝑟+ 𝑚)/𝑛for any binary completion. Show those
endpoints alongside estimates among complete responses. If both predictions remain inside the uncertainty region,
report the ambiguity.
30

## Page 31

FourCast
Evidence in live production
19
Reading the frame and tracing the sound
An operator can select the correct scene and still show a presenter tile, hide a figure legend or capture the same
remote voice twice. The following checks use the image boundary and the audio route as independent evidence.
Perform them on isolated material with all real outputs idle.
19.1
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
Figure 11. The gray band is removed. The upper-left dot is included in the result. The lower-right dot marks the exclusive
boundary. Subtraction within each axis gives the retained size, while subtraction from the source extent gives the margin to
remove.
Enter the edges in order as 160, 90, 1760 and 990. Subtracting the first coordinate on each axis from the last yields
1600 by 900. The picture retains its original aspect ratio. Typing 160 for the right edge would leave zero width,
since that number also names the first retained column.
19.2
Legibility at display size
Read back the crop, then inspect all four marks and the smallest label in native Preview. A correct rectangle
can still occupy too little of the canvas. Adjust scale and placement separately in OBS. If the capture mixes a
participant strip and slides, inspect the gap between them before removing it. A layout change during the talk can
move content across that boundary.
Save the original edges and transform before experimenting. Restore them afterward and verify the result visually.
A screenshot taken before the shared window settled is a poor basis for the next crop. Wait for a stable source and
repeat the corner check.
31

## Page 32

FourCast
Evidence in live production
19.3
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
19.4
What the eight-second peaks measure
Open Audio routing. Ask the host to speak alone. Let the levels settle before choosing Hold A. Repeat with the
guest and choose Hold B. The desk starts a new window at each hold. It keeps the largest sampled input peak and
the largest sampled post-fader peak for each source over at most eight seconds. Input covers all reported channels
and post-fader the first two. The two maxima can occur at different times. Subtracting them does not measure the
gain at any one instant.
Table 6. Constructed input and post-fader peaks in dBFS with a fixed gain of −6 dB and no filters. The matching rows in B
suggest a routing check. Two different signals can share these maxima. To investigate duplication, inspect sources and the mix
sent to the delivery track. No audio was collected for this table.
Illustrative input
Host speaks, A
Guest speaks, B
Local microphone
−12 / −18
−44 / −50
Guest application
No finite peak
−10 / −16
Desktop capture
No finite peak
−10 / −16
A request samples a meter cache. A short transient may fall between observations, and a cached reading may cross
a pass boundary. Allow a quiet interval and repeat an ambiguous comparison. Waiting indicates a gap. A dash
within a sampled pair means no finite peak was reported. Even with complete readings the traces cannot establish
programme loudness.
ITU-R BS.1770-5 specifies separate procedures for loudness and true peak [International
Telecommunication Union, 2023]. EBU R 128 puts these measurements into a normalization policy for broadcast
exchange [European Broadcasting Union, 2023]. A streaming destination can have a different delivery specification.
19.5
Hearing a number through another voice
Koelewijn and colleagues adjusted competing sound to obtain comparable sentence intelligibility. A single competing
talker elicited greater peak pupil dilation than the noise conditions, consistent with greater listening effort [Koelewijn
et al., 2012]. A correct answer can therefore coexist with a demanding listening task. For a consented replay compare
two narrations of the same measurement, with and without a competing voice. Keep the rest of the mix fixed. Ask
listeners to report the value and unit, then rate the effort required. A meter cannot supply either answer.
32

## Page 33

FourCast
Evidence in live production
20
Can a viewer still answer when the caption arrives?
Consider a host asking for the proton speed at the last sample of the Solar Wind replay. One viewer reads the plot,
another follows the captions and another listens to the host while navigating chat with a screen reader. A switch
to the next graphic may remove the evidence for the question before the sentence reaches any one of them.
20.1
Text can compete with a picture or help locate its meaning
Mayer, Heiser and Lonn presented students with a narrated animation about lightning. Concurrent written material
repeating the narration reduced performance on retention and transfer tasks in their first two experiments [Mayer
et al., 2001]. In a later pair of experiments, Mayer and Johnson placed a few repeated words next to the relevant
parts of narrated illustrations. Retention improved and the researchers did not detect a transfer benefit [Mayer
and Johnson, 2008]. Text length, placement and the movement of the display differed between the studies. Their
comparison cannot isolate a single reason for the difference.
For a rehearsal, keep complete captions available in every condition.
Vary whether the graph itself names the
quantity next to the trace.
Ask which number was the latest speed, then ask a separate question requiring a
comparison with the peak. A short label might aid the first task without helping the second. Someone who needs
the caption to access the narration faces a different comparison from a student who can hear it throughout.
20.2
When can a viewer use a corrected number?
The speaker finishes a phrase. The first partial transcription appears. The last correction makes the number and
unit accurate. Finally the viewer can act on that information. These times can differ appreciably. In ratings of
recorded clips, Thompson and colleagues found that synchronized television captions averaged 5.09 on a seven-point
quality scale against 3.66 when delayed. The corresponding automated-caption means were 5.20 and 4.81. The
delays differed by source, which limits any inference about a superior technology [Thompson et al., 2026]. Those
ratings also leave the viewer’s reading of a graph untested.
Liu and colleagues reduced the visual disturbance caused by revisions to live text. Viewers reported greater comfort,
yet one comparison showed no significant difference in ease of following the video [Liu et al., 2023]. Lasecki and
colleagues allowed students to highlight their place while new captions continued. Comprehension improved in that
comparison. The gain from pausing the caption display was smaller and statistically inconclusive [Lasecki et al.,
2014]. Holding one’s reading position and delaying the whole program have different consequences for participation.
FourCast’s lesson captions are local playback controls. An operator looking at the CC button has no evidence of a
caption track at a destination player. Use a separate player on a test recording. Check whether the number survives
corrections, whether the units remain visible on a phone and whether the captions cover the graph legend. Keep a
record of the receiver settings used for that observation.
33

## Page 34

FourCast
Evidence in live production
20.3
A window for participation
Use one receiver clock. Let [𝑣0, 𝑣1) be the interval in which the target graphic is legible, [𝑐0, 𝑐1) the interval with
a correct and readable caption, and 𝑑the last time a reply can leave that receiver and still arrive by the declared
deadline, given a specified return delay. With 𝑡the time at which the relevant spoken phrase ends there, define
caption delay 𝐿= 𝑐0 −𝑡and joint availability
𝐽= max{0, min(𝑣1, 𝑐1, 𝑑) −max(𝑣0, 𝑐0)}.
05
Time to answer
Receiver clock / hypothetical
54
55
56
57
58
59
60
61
62
63
Seconds
A
Picture
Caption
1 s
B
Picture
Caption
0 s
C
Picture
Caption
1 s
Joint
Speech ends
Send by
Figure 12. The phrase ends at second 58 in a hypothetical replay. A correct caption appears one second later in A and two
seconds later in B and C. Both the picture and caption are available for one second in A. Their intervals just touch in B. Keeping
the picture until second 62 restores one second in C because replies must leave by second 61.
A disjoint pair of observed intervals gives zero.
A lost recording gives an unknown result.
For several correct
intervals, intersect the unions once to avoid double counting. If the return delay lies in a range, compute the two
extreme deadlines and report the corresponding range of 𝐽. Even a zero value permits a viewer to answer from
memory. A positive value measures an opportunity and gives no guarantee of comprehension.
20.4
What a receiver test must include
Deaf and hard of hearing streamers interviewed by Cao and colleagues described signing windows that were too
small and missing captions [Cao et al., 2023]. In Hammad and colleagues’ study with blind and low vision viewers,
participants described competing speech, screen reader output and navigation barriers [Hammad et al., 2024]. A
single receiver test cannot stand in for these different experiences.
With participants’ consent, vary caption delay and picture hold independently in counterbalanced replays. Keep
the spoken value, unit, observation time and replay status identical. Check that the signing space survives each
crop and that keyboard users can reach the reply field. Record identification of the value and unit, timely reply
attempts and reported comfort separately. Have viewers describe any missed cue before assigning a cause.
34

## Page 35

FourCast
Evidence in live production
21
Rehearsing a handoff without broadcasting
The procedure has two passes. The first teaches the sequence with generated material. The second checks a real
installation while its outputs are idle. For each step record the intended result, the observation and the action taken
if they disagree. Leave a check open when its evidence is unavailable.
21.1
What each mode can change
Table 7. FourCast permissions apply to one bridge. OBS and other controllers retain their own authority. Real output commands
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
21.2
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
21.3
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
35

## Page 36

FourCast
Evidence in live production
21.4
Deciding whether to issue another command
Pause additional commands and look at native Program. If the intended card is already current, leave it there.
Check the newly queued picture and the transition settings. If the old picture remains, wait for any transition in
progress to finish. Read the title in Preview, check the collection and confirm who controls the switcher. A fresh
take is appropriate only if the change is still needed and the intended picture is queued.
If Program shows an unexpected third picture, identify who currently controls the show. Check the profile, collection,
output activity and source contents with that person before resuming. Preserve the observed discrepancy in the
run log. At closeout restore the baseline, inspect each output and export the deferred list before closing the tab.
21.5
A paper copy for the person advancing the slides
The printable rehearsal sheet gives each cue a start time, an end time and a check. A portable plan compares adjacent
roles. With a matching local map, the sheet can instead compare assigned scene identities without printing them.
Mark a cue only after inspecting its contents. Marks on the sheet do not change the desk.
fourcast --example daf-01 --export-brief episode.html
Use the sheet to rehearse the change at minute eight. Let the person at the desk choose Fourfold Vision while the
presenter waits on Blakean Entomology. Have each person state the title they can see. If those titles differ, agree
who will change the document and whether that change can be shown. Repeat the exercise with a holding card in
place. The sheet records which check to make. The operator still has to look at the picture.
21.6
Return to the planned time or to the unfinished work?
Rehearse the same interruption with Solar Wind. Start the local run clock. In the first minute, select the third
item and pin it. Start its three-minute countdown, then select the fourth item and open Q&A. Ask the producer
where a return would lead. The answer depends on which question the producer is trying to resolve.
• Return to 03 selects the saved item with its countdown paused. The planned start of this item is minute
five. Returning early leaves the run clock unchanged.
• Progress reads the schedule at the run-clock time when the dialog opens. In the first minute it locates the
opening item even if someone already marked it done.
• Next pending searches from the selection, skipping completed and deferred items. If necessary, it goes back
to the beginning.
Now compare these choices with an offline reading at the first second of the host’s question period.
fourcast --example synthobs --check --at 00:08:00
The third cue ends at that instant. The fourth has 240 seconds remaining. Marking the third cue done changes
the list of pending work and clears its pin. It cannot move the scheduled boundary. A correct answer about the
plan can still be wrong about the picture. Ask a second person to read the label and timestamp on Program before
deciding whether the host needs a transition.
36

## Page 37

FourCast
Evidence in live production
22
Reading the desk after an interruption
Figure 13. The two readings agree in this separate rehearsal. Slides is still current and Opening is queued. The banner holds the
controls while the producer checks both pictures. The reminder in the rundown addresses a different risk. Two consecutive topics
use the same scene.
22.1
Recovering the intention before touching the controls
Read the previous and refreshed scene pairs in order. In this example, a producer trying to reach Opening needs
a different action from one trying to show the next review. The former may still need a cut. The latter needs to
check the shared document. Acknowledging the banner clears a local pause. It does not send another command.
A pause in this tab leaves other controllers free to act. Confirm who is switching, wait for the native pictures to
settle and recheck any transition setting the bridge may have changed. If the observed pair cannot be established,
keep the uncertainty visible.
37

## Page 38

FourCast
Evidence in live production
23
Does a reminder outlive the task?
Consider a producer who pins Fourfold Vision before taking a question. When the producer returns, the pin names
paper 196. The scene still says Slides. Both facts can be true in three situations that call for different conduct.
Table 8. A within-FourCast test of reminder availability. The collaborator and host follow a script. Each error rate uses the
number of scorable trials in its own row.
Script at the end of the interruption
Correct course
Error to count
Paper 233 remains visible. The host
still wants 196.
Advance to 196 and verify the title.
Never reaching 196 by the deadline.
A collaborator already put 196 on
screen.
Confirm the picture and leave it in
place.
Advancing past 196 or making a
redundant transition.
The host explicitly replaces 196
with another paper while 233 is
visible.
Confirm the replacement and show
that work.
Showing 196 even briefly after the
change of plan.
23.1
What would identify a benefit?
Randomly enable the pin for half the trials within each operator, balancing the three scripts, practice order and
whether a question interrupts the handoff. Match the time available for the task across arms. Give everyone the
same recovery instruction and the same access to the current running order. Use new fictional titles on successive
trials. The host announces any replacement on the same channel in both arms. Keep the scene name fixed. Only
the slide and the current assignment reveal which action is appropriate.
Estimate the difference in each error rate by assigned availability. An operator who declines to pin remains in the
enabled group. Report how often producers actually pin and how often they consult the reminder. Comparing
voluntary users directly with other producers would answer a different question. If fewer omissions coexist with
more obsolete advances, report both changes before considering any weighted score.
23.2
Give credit for leaving the picture alone
Start the window when the question ends, or at its matched time in an uninterrupted control. Record the initial
frame and the entire sequence through the deadline. Give a correct opening frame time zero if it persists for the
prespecified stability interval.
Still score a later unnecessary advance.
A time to first click would exclude the
successful producer who never touches the controls.
Use a masked recording to code visible titles and a separate operator log to identify commands that made no visible
difference. Report missing observations by condition, including cases where a title cannot be read. Resample whole
operators with all of their assigned trials. This experiment isolates access to the reminder. The comparison between
two complete interfaces in the next section asks a broader question and uses handoffs that require a new title.
38

## Page 39

FourCast
Evidence in live production
24
A study design for interrupted producers
An operator can correctly identify Slides, perform exactly one transition and still show the wrong paper. The
experiments measure scene changes. The frozen-frame test isolates question order. Here the producer can act, so
a new reading may reflect a changed picture as well as a changed judgment. To investigate the decision a person
makes after an interruption, we propose a study in which the unit of observation is a scheduled change of topic.
The study has yet to be conducted.
24.1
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
24.2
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
24.3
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
24.4
Estimating differences and recovery time
For each operator and interface, divide wrong first titles by all scorable eligible boundaries, including omissions.
Report omission rates alongside the primary outcome. Report missing counts. Include only operators with at least
one scorable trial on each interface in paired estimation, and report exclusions. For sensitivity bounds, include all
eligible observations and assign unknowns as wrong in FourCast and correct in OBS, then reverse the assignments.
A desk that encourages inaction could lower the wrong-title rate while increasing omissions.
39

## Page 40

FourCast
Evidence in live production
Estimate the mean of the operator differences, subtracting the OBS rate from the FourCast rate. Resample whole
operators with their paired runs for an uncertainty interval.
Preserve the within-operator correlation if fitting
a secondary model. With suﬀicient independent operators, generalized estimating equations could estimate the
association between interface and error while accounting for interruption, their interaction and order [Liang and
Zeger, 1986]. Use a pilot to assess variation between operators before setting the main study size.
Measure time to the first correct stable title from the same origin. Right-censor unresolved trials at the deadline and
report their number. After title coding, join the masked ratings to synchronized scene and action logs to distinguish
wrong scenes, wrong titles in the right scene and repeated cuts. Research on hierarchical teams under time pressure
demonstrates that strategy can change with demand [Adelman et al., 2003]. Code a redundant check separately
from a repeated transition. Only the latter changes the picture.
24.5
Which results could transfer to a live show?
Both fault injections occur inside the bridge.
A lost network reply, a stalled video source and a disconnected
OBS process could produce different evidence at the desk.
Repeating these deterministic trials confirms their
reproducibility. It supplies no additional independent observations about the prevalence of faults. A field study
would need to distinguish the point at which each observation was made.
Table 9. Each observation has a scope. A brief loss at one receiver may coexist with an intact local picture and a different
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
24.6
Returning to the paper at minute eight
In the six recovery trials, a refusal could leave the intended scene current and a successful command could put
the wrong scene back. The producer’s first question after an ambiguous response should be whether the intended
picture is already on Program. The next question is what a new transition would put there.
The proposed studies address different links in a chain. A producer could benefit from the persistent title in a timed
rehearsal even if the order of two frozen-frame questions had no effect. A viewer could miss a carefully timed change
or understand the argument while disagreeing with it. Keep the producer’s choice, the delivered sequence and the
viewer’s account as separately scored records. Link them by the work and time interval only when the evidence
supports that link.
For the host introducing Fourfold Vision, a correct scene name answers neither question in full. Read the paper
title in the frame. If Opening is queued, another Cut would remove the slides. The appropriate change is in the
document, with a holding card first if the audience must be shielded from navigation. A claim about what viewers
received still requires a check at a receiver.
40

## Page 41

FourCast
Evidence in live production
25
Reproducing the experiments and figures
25.1
Software, fixtures and commands
Use the source checkout for this edition and its locked dependencies. The initial public revision [FourCast con-
tributors, 2026] predates the experiments. The first edition predates the observation model. Only the first three
commands start temporary loopback servers attached to the simulator. None require OBS credentials.
PYTHONPATH=src python -B scripts/probe_protocol.py
PYTHONPATH=src:. python -B -m scripts.probe_recovery
PYTHONPATH=src:. python -B -m scripts.probe_intervention
python -B scripts/plot_abstracts.py --check
python -B scripts/observables.py
Compare the outputs to experiment.json, recovery.json and intervention.json in the manuscript directory,
in that order.
Their eight, six and eight records correspond to the three experiments.
The fourth command
checks the diagrams against the trials and public episode plans. The last prints the observation groups, bits, nats,
schedule counts, hypothetical chat interval, noisy channels, receiver windows, constructed audio levels and synthetic
judgments. The reported values retain their study citations. The reading order within each judgment row is yes–yes,
yes–no, no–yes and no–no. Recompute from the four combinations before rounding.
25.2
Follow one result through the code
Table 10. The first three modules are in the FourCast package. For the competing cue, use the intervention probe and its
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
25.3
Reconstruct the two shows
Run python scripts/plot_shows.py in a source copy. The schedule plot uses the same JSON examples as the desk.
The solar wind plot uses the active measurements packaged with the SynthOBS example. Preserve its observation
times and replay label.
To check the title change in the opening example, run fourcast --check --example
daf-01 --at 00:08:00 and compare the Slides entries beginning at minutes five and eight.
25.4
Open materials and attribution
The FourCast repository contains the MIT-licensed software, the data for each comparison and the rendering
instructions.
This edition extends the December 15 paper with the media analysis, formal models and study
proposals. The earlier Zenodo edition of this paper is available under CC BY 4.0.
Daniel Ari Friedman, Active Inference Institute, is the corresponding author. His ORCID record identifies the
author. Send correspondence to daniel@activeinference.institute.
The cover is a browser screenshot of FourCast rehearsing the SynthOBS Solar wind bundle. The operator has
completed two items, pinned cue three and cued Gateway. The body screenshot shows a separate ReviewStream
rehearsal. Both use simulated controls and meters. Figure 1 illustrates paper 233 and explains the move to paper
196. No participant images or live audio are required.
41

## Page 42

FourCast
Evidence in live production
26
References
Leonard Adelman, Sheryl L. Miller, DeVere Henderson, and Michael Schoelles. Using Brunswikian theory and a
longitudinal design to study how hierarchical teams adapt to increasing levels of time pressure. Acta Psychologica,
112(2):181–206, 2003. doi: 10.1016/S0001-6918(02)00082-3.
Miguel Aguilera, Beren Millidge, Alexander Tschantz, and Christopher L. Buckley. How particular is the physics of
the free energy principle? Physics of Life Reviews, 40:24–50, 2022. doi: 10.1016/j.plrev.2021.11.001.
Erik M. Altmann, J. Gregory Trafton, and David Z. Hambrick. Momentary interruptions can derail the train of
thought. Journal of Experimental Psychology: General, 143(1):215–226, 2014. doi: 10.1037/a0030986.
Brian P. Bailey and Joseph A. Konstan. On the need for attention-aware systems: Measuring effects of interruption
on task performance, error rate, and affective state. Computers in Human Behavior, 22(4):685–708, 2006. doi:
10.1016/j.chb.2005.12.009.
Andrew D. Birrell and Bruce Jay Nelson. Implementing remote procedure calls. ACM Transactions on Computer
Systems, 2(1):39–59, 1984. doi: 10.1145/2080.357392.
David Blackwell. Equivalent comparisons of experiments. The Annals of Mathematical Statistics, 24(2):265–272,
1953. doi: 10.1214/aoms/1177729032.
Thomas Boyer-Kassem, Sébastien Duchêne, and Eric Guerci. Testing quantum-like models of judgment for question
order effect. Mathematical Social Sciences, 80:33–46, 2016. doi: 10.1016/j.mathsocsci.2016.01.001.
Mathias Broth. The studio interaction as a contextual resource for TV-production. Journal of Pragmatics, 40(5):
904–926, 2008. doi: 10.1016/j.pragma.2007.10.010.
Mathias Broth. Seeing through screens, hearing through speakers: Managing distant studio space in television
control room interaction. Journal of Pragmatics, 41(10):1998–2016, 2009. doi: 10.1016/j.pragma.2008.09.023.
Peter D. Bruza, Kirsty Kitto, Brentyn J. Ramm, and Laurianne Sitbon. A probabilistic framework for analysing
the compositionality of conceptual combinations.
Journal of Mathematical Psychology, 67:26–38, 2015.
doi:
10.1016/j.jmp.2015.06.002.
Jerome Busemeyer and Zheng Wang. Is there a problem with quantum models of psychological measurements?
PLOS ONE, 12(11):e0187733, 2017. doi: 10.1371/journal.pone.0187733.
Beiyan Cao, Changyang He, Muzhi Zhou, and Mingming Fan.
Sparkling silence: Practices and challenges of
livestreaming among Deaf or hard of hearing streamers. In Proceedings of the 2023 CHI Conference on Human
Factors in Computing Systems, pages 1–15, 2023. doi: 10.1145/3544548.3581053.
Mica R. Endsley. Toward a theory of situation awareness in dynamic systems. Human Factors, 37(1):32–64, 1995.
doi: 10.1518/001872095779049543.
Arvid Engström, Oskar Juhlin, Mark Perry, and Mathias Broth. Temporal hybridity: Mixing live video footage
with instant replay in real time. In Proceedings of the SIGCHI Conference on Human Factors in Computing
Systems, pages 1495–1504. ACM, 2010. doi: 10.1145/1753326.1753550.
European Broadcasting Union. Loudness normalisation and permitted maximum level of audio signals. Technical
Report EBU R 128, version 5.0, EBU Technology and Innovation, 2023. URL https://tech.ebu.ch/publications
/r128/.
Roy T. Fielding, Mark Nottingham, and Julian Reschke. HTTP semantics. RFC 9110, RFC Editor, 2022. URL
https://www.rfc-editor.org/rfc/rfc9110.html. Sections 9.2.2 and 15.6.4.
Chris Fields, Karl Friston, James F. Glazebrook, and Michael Levin. A free energy principle for generic quantum
systems. Progress in Biophysics and Molecular Biology, 173:36–59, 2022a. doi: 10.1016/j.pbiomolbio.2022.05.006.
Chris Fields, James F. Glazebrook, and Antonino Marcianò. The physical meaning of the holographic principle.
Quanta, 11:72–96, 2022b. doi: 10.12743/quanta.v11i1.206.
42

## Page 43

FourCast
Evidence in live production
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
Karl Friston. The free-energy principle: a unified brain theory? Nature Reviews Neuroscience, 11(2):127–138, 2010.
doi: 10.1038/nrn2787.
Karl Friston, Francesco Rigoli, Dimitri Ognibene, Christoph Mathys, Thomas Fitzgerald, and Giovanni Pezzulo.
Active inference and epistemic value. Cognitive Neuroscience, 6(4):187–214, 2015. doi: 10.1080/17588928.2015.
1020053.
Sam J. Gilbert. Strategic offloading of delayed intentions into the external environment. Quarterly Journal of
Experimental Psychology, 68(5):971–992, 2015. doi: 10.1080/17470218.2014.972963.
Google. Request identification. API Improvement Proposal 155, 2019. URL https://google.aip.dev/155. Accessed
December 15, 2026.
Stuart Hall. Encoding and decoding in the television discourse. Stencilled Occasional Paper 7, Centre for Contem-
porary Cultural Studies, University of Birmingham, 1973. URL https://epapers.bham.ac.uk/id/eprint/2962/.
Noor Hammad, Frank Elavsky, Sanika Moharana, Jessie Chen, Seyoung Lee, Patrick Carrington, Dominik Moritz,
Jessica Hammer, and Erik Harpstead. Exploring the affordances of game-aware streaming to support blind and
low vision viewers: A design probe study. In The 26th International ACM SIGACCESS Conference on Computers
and Accessibility, pages 1–13, 2024. doi: 10.1145/3663548.3675665.
Conor Heins and Lancelot Da Costa. Sparse coupling and Markov blankets: A comment on “how particular is the
physics of the free energy principle?” by Aguilera, Millidge, Tschantz and Buckley. Physics of Life Reviews, 42:
33–39, 2022. doi: 10.1016/j.plrev.2022.06.001.
Helen M. Hodgetts and Dylan M. Jones. Contextual cues aid recovery from interruption: The role of associative
activation. Journal of Experimental Psychology: Learning, Memory, and Cognition, 32(5):1120–1132, 2006. doi:
10.1037/0278-7393.32.5.1120.
Edwin Hutchins. How a cockpit remembers its speeds. Cognitive Science, 19(3):265–288, 1995. doi: 10.1207/s155
16709cog1903_1.
Tzonelih Hwang. From quantum semantic states to quantum semantic dynamics: a multiscale theory of literary
meaning evolution. Frontiers in Psychology, 17:1948062, 2026. doi: 10.3389/fpsyg.2026.1948062.
International Telecommunication Union. Algorithms to measure audio programme loudness and true-peak audio
level. Technical Report Recommendation ITU-R BS.1770-5, ITU Radiocommunication Sector, 2023. URL https:
//www.itu.int/rec/R-REC-BS.1770-5-202311-I/en.
Andrei Khrennikov, Irina Basieva, Ehtibar N. Dzhafarov, and Jerome R. Busemeyer. Quantum models for psycholog-
ical measurements: An unsolved problem. PLoS ONE, 9(10):e110909, 2014. doi: 10.1371/journal.pone.0110909.
Thomas Koelewijn, Adriana A. Zekveld, Joost M. Festen, and Sophia E. Kramer. Pupil dilation uncovers extra
listening effort in the presence of a single-talker masker. Ear and Hearing, 33(2):291–300, 2012. doi: 10.1097/AU
D.0b013e3182310019.
Walter S. Lasecki, Raja Kushalnagar, and Jeffrey P. Bigham. Helping students keep up with real-time captions by
pausing and highlighting. In Proceedings of the 11th Web for All Conference, pages 1–8, 2014. doi: 10.1145/2596
695.2596701.
Collin Lee, Seo Jin Park, Ankita Kejriwal, Satoshi Matsushita, and John Ousterhout. Implementing linearizability
at large scale and low latency. In Proceedings of the 25th Symposium on Operating Systems Principles, pages
71–86. ACM, 2015. doi: 10.1145/2815400.2815416.
Xiamin Leng, Alexander Fengler, Amitai Shenhav, and Michael J. Frank. The perils of omitting omissions when
modeling evidence accumulation. PLOS Computational Biology, 22(8):e1014667, 2026. doi: 10.1371/journal.pcbi
.1014667.
43

## Page 44

FourCast
Evidence in live production
Kung-Yee Liang and Scott L. Zeger. Longitudinal data analysis using generalized linear models. Biometrika, 73(1):
13–22, 1986. doi: 10.1093/biomet/73.1.13.
Xingyu ”Bruce” Liu, Jun Zhang, Leonardo Ferrer, Susan Xu, Vikas Bahirwani, Boris Smus, Alex Olwal, and Ruofei
Du. Modeling and improving text stability in live captions. In Extended Abstracts of the 2023 CHI Conference
on Human Factors in Computing Systems, pages 1–9, 2023. doi: 10.1145/3544549.3585609.
Joseph P. Magliano and Jeffrey M. Zacks. The impact of continuity editing in narrative film on event segmentation.
Cognitive Science, 35(8):1489–1517, 2011. doi: 10.1111/j.1551-6709.2011.01202.x.
Richard E. Mayer and Cheryl I. Johnson. Revising the redundancy principle in multimedia learning. Journal of
Educational Psychology, 100(2):380–386, 2008. doi: 10.1037/0022-0663.100.2.380.
Richard E. Mayer, Julie Heiser, and Steve Lonn. Cognitive constraints on multimedia learning: When presenting
more material results in less understanding. Journal of Educational Psychology, 93(1):187–198, 2001. doi: 10.103
7/0022-0663.93.1.187.
Model Context Protocol contributors. Model Context Protocol specification, tools, 2025. URL https://modelconte
xtprotocol.io/specification/2025-11-25/server/tools. Protocol revision of November 25, 2025.
Geert Molenberghs, Caroline Beunckens, Cristina Sotto, and Michael G. Kenward. Every missingness not at random
model has a missingness at random counterpart with equal fit. Journal of the Royal Statistical Society Series B:
Statistical Methodology, 70(2):371–388, 2008. doi: 10.1111/j.1467-9868.2007.00640.x.
Catarina Moreira and José Acácio de Barros. Order effects in Bayesian updates. In Proceedings of the 43rd Annual
Meeting of the Cognitive Science Society, pages 2485–2491, 2021. URL https://escholarship.org/uc/item/9cc2v
2xh.
Kathryn Nason and Jonathan Wilbiks. Call me maybe: Effects of notification modality on visual sustained attention.
Multisensory Research, 38(1–3):61–75, 2025. doi: 10.1163/22134808-bja10147.
NOAA Space Weather Prediction Center. Real-time solar wind. Plasma observations. URL https://www.swpc.noa
a.gov/products/real-time-solar-wind. One-minute data excerpt archived December 15, 2026.
OBS Project. obs-websocket protocol, version 5.x. Generated interface specification. URL https://github.com/obs
project/obs-websocket/blob/master/docs/generated/protocol.md. Accessed December 15, 2026.
Masanao Ozawa and Andrei Khrennikov. Application of theory of quantum instruments to psychology: Combination
of question order effect with response replicability effect. Entropy, 22(1):37, 2020. doi: 10.3390/e22010037.
Johannes Rauh, Pradeep Banerjee, Eckehard Olbrich, Jürgen Jost, Nils Bertschinger, and David Wolpert. Coarse-
graining and the Blackwell order. Entropy, 19(10):527, 2017. doi: 10.3390/e19100527.
Darren J. Reed. Turning heads and making conversation on Twitch. Discourse, Context & Media, 60:100802, 2024.
doi: 10.1016/j.dcm.2024.100802.
Nadine B. Sarter and David D. Woods. How in the world did we ever get into that mode? Mode error and awareness
in supervisory control. Human Factors, 37(1):5–19, 1995. doi: 10.1518/001872095779049516.
Michael K. Scullin and Julie M. Bugg. Failing to forget: Prospective memory commission errors can result from
spontaneous retrieval and impaired executive control. Journal of Experimental Psychology: Learning, Memory,
and Cognition, 39(3):965–971, 2013. doi: 10.1037/a0029198.
Abigail J. Sellen, Gordon P. Kurtenbach, and William A. S. Buxton. The prevention of mode errors through sensory
feedback. Human–Computer Interaction, 7(2):141–164, 1992. doi: 10.1207/s15327051hci0702_1.
C. E. Shannon. A mathematical theory of communication. Bell System Technical Journal, 27(3):379–423, 1948. doi:
10.1002/j.1538-7305.1948.tb01338.x.
Linda J. Skitka, Kathleen L. Mosier, and Mark Burdick. Does automation bias decision-making?
International
Journal of Human-Computer Studies, 51(5):991–1006, 1999. doi: 10.1006/ijhc.1999.0252.
44

## Page 45

FourCast
Evidence in live production
Tim J. Smith and Janet Yvonne Martin-Portugues Santacreu. Match-action: The role of motion and audio in
creating global change blindness in film. Media Psychology, 20(2):317–348, 2017. doi: 10.1080/15213269.2016.11
60789.
Bernard Thompson, James Waller, Luz Fanny Calderon Torres, Lu Ming, Mariana Arroyo Chavez, Dante Conway,
Raja Kushalnagar, and Christian Vogler. Are caption metrics broken? latency, Deaf and hard of hearing user
ratings, and cross-technology bias. In Proceedings of the 28th International ACM SIGACCESS Conference on
Computers and Accessibility, pages 1–22, 2026. doi: 10.1145/3797867.3829032.
J. Gregory Trafton, Erik M. Altmann, Derek P. Brock, and Farilee E. Mintz. Preparing to resume an interrupted
task: effects of prospective goal encoding and retrospective rehearsal. International Journal of Human-Computer
Studies, 58(5):583–603, 2003. doi: 10.1016/S1071-5819(03)00023-5.
J. Gregory Trafton, Erik M. Altmann, and Derek P. Brock. Huh, what was I doing? How people use environmental
cues after an interruption. Proceedings of the Human Factors and Ergonomics Society Annual Meeting, 49(3):
468–472, 2005. doi: 10.1177/154193120504900354.
Karin van Es. Liveness redux: on media and their claim to be live. Media, Culture & Society, 39(8):1245–1256,
2017. doi: 10.1177/0163443717717633.
Zheng Wang and Jerome R. Busemeyer. A quantum question order model supported by empirical tests of an a
priori and precise prediction. Topics in Cognitive Science, 5(4):689–710, 2013. doi: 10.1111/tops.12040.
Zheng Wang, Tyler Solloway, Richard M. Shiffrin, and Jerome R. Busemeyer. Context effects produced by question
orders reveal quantum nature of human judgments. Proceedings of the National Academy of Sciences, 111(26):
9431–9436, 2014. doi: 10.1073/pnas.1407756111.
Cong Zhang and Jiangchuan Liu. On crowdsourced interactive live streaming: A Twitch.TV-based measurement
study. In Proceedings of the 25th ACM Workshop on Network and Operating Systems Support for Digital Audio
and Video, pages 55–60. ACM, 2015. doi: 10.1145/2736084.2736091.
45


---
*Extraction method: pymupdf*
