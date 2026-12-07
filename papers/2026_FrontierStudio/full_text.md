# Full Text: Frontier Studio

> Extracted from `Frontier_Studio_Architecture-0.1.0.pdf`

---

## Page 1

Frontier Studio
One Simulation, Three Views, and a Reveal That Rewards Exploration
Daniel Ari Friedman1,2 · Pru Mendez1
1FractiAI
2Active Inference Institute · November 30, 2026
doi:10.5281/zenodo.24690125

## Page 2

*[Page 2 appears to be blank or image-only]*

## Page 3

*[Page 3 appears to be blank or image-only]*

## Page 4

*[Page 4 appears to be blank or image-only]*

## Page 5

Contents
Abstract
7
1
Introduction
7
1.1
Contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
1.2
Related work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
1.3
Terms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
1.4
Notation and the statements
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
2
Design goals and constraints
9
3
Architecture
10
3.1
The shape of a frame and a step
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
3.2
Layers and their import rules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
3.3
The three seams
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
3.4
The project format . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
3.5
Games and skeletons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4
The reveal contract
15
4.1
The exploration field . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4.2
Sight . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.3
Deeds and beacons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.4
Stages and thresholds
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
4.5
The reveal function and its curves
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
4.5.1
Tuning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.6
Drawing a color . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
4.6.1
Detail without popping
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
4.6.2
Mist that moves
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4.6.3
Metallic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4.6.4
Smoothing between tiles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4.7
Region palettes and soft borders
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4.8
Things, moments, access and sound . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4.9
Invariants . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
5
The simulation
24
5.1
State, intents and the fixed step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
5.2
Maps, warps and story . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
5.3
Creatures and the rules of play . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
5.4
Growth in play . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
5.5
Saves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
6
Three views and their parity
31
6.1
What the views share
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
6.2
The three views . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
6.3
Parity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
7
The studio
36
7.1
Workshops . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
7.2
The store and the command stack
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
7.3
Validation and the playtest
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
7.4
Agents as authors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37
8
Determinism and verification
38
8.1
A seeded, stepped simulation
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
8.2
Two kinds of digest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
8.3
Recordings
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40

## Page 6

8.4
Golden frames and the reveal table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
8.5
Independent descriptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
8.6
The gate and local continuous integration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
9
Performance
42
9.1
Budget and method
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
9.2
Measured
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42
10 Export, packaging and the public site
43
10.1 Export . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43
10.2 The exported player
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
44
10.3 Provenance and credits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
10.4 A desktop folder
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
10.5 A public static site . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
10.6 A game in its own repository
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
11 Limitations and future work
46
11.1 What the evidence does not cover . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
11.1.1 What the statements leave open
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
11.2 What is unfinished . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
11.3 Future work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
48
12 Availability
48
6

## Page 7

Abstract
Frontier Studio is a workshop and engine for creature-collecting adventure games in which how well a place is known is
how it looks: unexplored ground is coarse, misty and gray, and exploring it brings resolution, clear air, one color, the
whole spectrum and last a metallic sheen. The same world can be played from above in a retro top-down view, from
behind the player in a chase view, and from the ground in a first-person view, and the player may switch at any moment.
This paper states the architecture that keeps two promises checkable: the views never disagree about the world, and every
picture and sound agrees about how known a place is.
The design has three parts. One simulation advances the game in fixed steps and is the only writer of the state. Three
views only read that state. One function, the reveal, turns a single exploration number per tile into the appearance of
every drawn thing and the sound under the player. The paper gives each part as formal statements, 49 in all: definitions
of the state, the step, the views and the reveal, invariants of the reveal, and propositions about layering, determinism,
replay and capture, each tied to the file that enforces it and the test that checks it, with what the test does not show
stated beside it. 12 diagrams drawn from the source show the structure. The source is 228 TypeScript files in 18 layers
whose imports a gate enforces; 12 of the layers run in Node without a browser, so tests draw all three views and compare
them. The studio names no game: a game is a folder, 4 ship with the repository, one of them with no battles, and 3
skeletons start new ones. A game tunes its rules, difficulty presets, frame sizes and look as data, and an exported game,
or the public static site, plays from a link on a phone too, with saved games, a party, bag, index, journal and storage,
settings and a text channel for a screen reader, and offline once loaded.
The evidence is stored beside the code: recordings replayed to state digests, 60 golden frames, a parity test over at least
1000 random states, a slow reference renderer that the fast one must match byte for byte, and a gate of 17 checks that
runs on a clean export of a commit. We also report what the evidence does not show. All three views meet their frame
budget on a fully explored scene and exceed it on a partly explored one, parity and the reveal’s ordering are tested and
sampled, not proved, and determinism rests on arithmetic that the language fixes, tested by swapping the engine’s own
functions for wrong ones but run on only one real engine. Every number in the paper is computed from the repository.
1 Introduction
A creature-collecting adventure is a game about going out and finding things, yet it is usually drawn the same way whether
a place has been found or not, and a separate log records what was seen. Frontier Studio makes a different choice: the
record of where you have been is the look of the world. A player starts on a small patch of known ground; past it is blocky,
pale, colorless shape under mist. Walking toward a shape resolves it, staying gives it one color, the color of its region,
doing something that matters opens the rest of the spectrum, and mastering the place makes it gleam.
Two further requirements make the engineering problem hard. First, the game can be played from above, in the small-sprite,
tile-by-tile style of handheld games of the nineteen-nineties; from behind the player, through a chase camera that keeps
the player’s figure in the picture; and from the ground, through a first-person camera that turns and looks up and down.
A player can switch at any moment, so three renderers must show one world. Second, the software is a studio, not one
game: a creator edits maps, creatures, story and art as plain data in a game folder, watches a live playtest update, and
exports a standalone game or puts every game on a public site that plays from a link. What a creator makes must behave
identically for a person, a test and an agent, in a browser and in Node.
Three promises follow, and a creator can break none of them by editing data. The views agree: a tree to the north from
above is the wall ahead on the ground. The reveal is one ramp: every picture and sound agrees about how known a
place is. A project is reproducible: the same project, seed and intents give the same game, step for step, and the step
uses no arithmetic that two JavaScript engines may round differently (sec. 8.1 says exactly what that covers). The claim
of this paper is that these promises can be held by structure and not by habit, and that the structure can be inspected as
running code and tested against descriptions it does not share.
1.1 Contributions
The paper makes six contributions, each delivered in the section named.
1. A single-writer architecture for three views. The simulation is the only code that writes the state, and the
views are functions from state to pixels (sec. 3; sec. 6). A chase view is the first-person renderer drawn from another
eye, so adding it added a camera and no second renderer.
7

## Page 8

2. A reveal contract. One pure function maps exploration to five appearance parameters, and one color function
applies them in every view, sprite, menu and sound. We give both as definitions with the shipped constants, state
the invariants that every accepted tuning keeps, and say which are proved and which are sampled (sec. 4).
3. Layers enforced as data. A table lists which folder of src/ may import which, a gate fails on any other import,
and the layers that must run without a browser are checked for browser globals. We state what the gate decides and
what it cannot (sec. 3.2).
4. A game as a folder. Rules, story, maps and reveal tuning are validated plain data, and the studio, the command
line, the export and a public site all act on the same folder (sec. 3.4; sec. 7; sec. 10).
5. Verification bound to the code. Determinism is a proposition with a proof sketch and a list of what would
break it; digests, whole-game recordings in each view, golden frames, a parity test and a reference renderer back it,
and a frame-time benchmark records what they cost and where they miss (sec. 8; sec. 9; sec. 11).
6. A formal reading of the whole. Each claim is a numbered statement of a stated kind, with its notation in one
table (sec. 1.4) and its diagram beside it, so that a reader can check a claim against the file and the test it names.
The paper follows the data. The layers and seams come first (sec. 3), then the reveal (sec. 4), the simulation and its rules
(sec. 5) and the views and their parity (sec. 6). The studio and what leaves it follow (sec. 7; sec. 10), then the evidence
(sec. 8; sec. 9) and what it does not yet show (sec. 11).
1.2 Related work
The paper builds on established ideas and claims no new algorithm; its contribution is how they are combined and checked.
Modular decomposition. The layer table applies Parnas’s criterion that a module boundary should hide a decision
likely to change [Parnas, 1972]. Here the decisions hidden are the reveal’s tuning, the rules of battle and the drawing of
a view. Separating state from presentation. Separating a model from the views that show it is the central move
of the model-view-controller paradigm [Krasner and Pope, 1988], and game-programming practice describes the same
split between a stepped simulation and its rendering [Nystrom, 2014]. The difference here is the guarantee: the views
read the state and nothing else, and a separate module that draws nothing describes what each should show (sec. 6.3).
Fixed steps and replay. A simulation that advances in fixed increments is reproducible and can be replayed from its
inputs [Fiedler, 2004]; recordings and digests (sec. 8.3) rest on it. Rendering. The ground views are grid raycasters
that walk a ray cell by cell, in the manner of the grid traversal of Amanatides and Woo [Amanatides and Woo, 1987].
Mixing the two nearest levels of detail (sec. 4.6.1) is the idea of filtering between mip levels [Williams, 1983]. Color is
handled in hue, saturation and lightness [Smith, 1978]; the metallic highlight uses a Blinn-style specular term [Blinn,
1977]; the alternative detail mode uses an ordered dither [Bayer, 1973]. Shadow casting for sight, golden-image tests and a
layered import rule are standard techniques that we use and do not cite individually. Game design vocabulary. In the
terms of Hunicke, LeBlanc and Zubek [Hunicke et al., 2004] the reveal is one mechanic whose dynamic is the pacing of
exploration and whose aesthetic is discovery. A second channel for reading the reveal without color uses a simulation of
color-vision deficiency [Machado et al., 2009].
Many games hide unexplored ground behind darkness or a map overlay. This paper does not compare that treatment
with a reveal that changes detail, mist, saturation, hue and sheen together, and it makes no claim about whether players
prefer one: it describes a mechanism and what can be checked about it.
1.3 Terms
Exploration is the number from zero to one stored for each tile that says how well it is known; within a play it only
rises. Sight raises it to a cap just short of the Spectrum stage, and a deed raises it past the cap. A stage names where
exploration sits: Unseen, Sketch, Mono, Spectrum or Metallic. An intent is what the player wants in one step. A seam
is a small typed interface, with tests, where two large parts meet. A layer is headless when its code never names a
browser global and so runs in Node. A game is a folder under games/ that holds a project and what the project names; a
skeleton is a folder under templates/ that is only ever copied. The view is one of top-down, chase and first person,
named topdown, chase and firstperson in code; they are the three entries of a registry, and a fourth is one more entry.
1.4 Notation and the statements
The claims of the paper are numbered statements, set in the text in one run of numbers for each section. A definition
fixes a term or a function the code computes. A lemma or proposition is a mathematical consequence of definitions,
8

## Page 9

with a proof or a proof sketch. An invariant is a condition that the code checks about every value it accepts. A property
is a claim that tests check on many states but that nothing proves. An algorithm is an ordered procedure the code
follows. A statement is followed by one paragraph that names the file that holds it, the test or gate that checks it, and
what that check does not show; where the code does less than a clean statement would say, the statement says exactly
what holds. The notation is in tbl. 1.
Table 1: The notation, with the statement that defines each symbol.
Symbol
Meaning
Statement
𝐺, 𝐺′
a game state and the state after a step
5.1
𝑎, Δ𝑡
an intent and the time one step advances
5.2
step
the transition from (𝐺, 𝑎, Δ𝑡) to the next state
5.3
𝑉, 𝐹
a view, a function from state to frame, and a frame
6.1
𝑇, 𝐸, 𝑒
the tiles of a map, the exploration field and one value of it
4.1
𝑅, 𝜌, 𝑒cap
sight radius, sight rate and the sight cap
4.3
𝜓(𝑒; 𝑒, 𝑒)
the smoothstep ramp between two exploration values
4.6
𝜃0, … , 𝜃4
the starts of the five stages
4.5
𝜏, 𝜇, 𝜎, 𝜂, 𝑀
texels, mist, saturation, hue span, metallic strength
4.7
ℎ, 𝑠, 𝑙, ℎ𝑠
hue, saturation, lightness and a region’s signature hue
4.9
⪯
the import order on layers
3.1
𝐷
a state digest
8.2
𝑚, 𝑃
the hue multiplier of a hit and the odds of a capture
5.7
A reference to a statement names its kind and its number, and its number is set by the typesetter, so a statement can be
added without renumbering by hand. The numbers of tuning constants, counts and sizes are tokens computed from the
repository, like every number of the paper.
2 Design goals and constraints
This section establishes what the design must achieve, the mechanism that holds each goal, and what each choice costs
(tbl. 2). Later sections state each mechanism as a numbered statement, which the last column of the table names, and the
tests named in the table are the ones that notice a break.
One world, three views. The game is simulated once and every view draws the same state; modes with their own
movement and rules would drift apart and multiply the cost of every feature. One reveal. One pure function maps
exploration to appearance for every view, sprite, menu and sound, so the look is tuned in one place. Color beyond one
hue is earned. Walking brings a place to full detail and its signature color and no further, so the rest of the spectrum
stays meaningful through a whole game. Determinism. Given a project, a seed and a list of intents, the game reaches
the same state. No build step and no runtime dependency. Source is TypeScript restricted to syntax that Node can
strip, the engine imports nothing from outside, and the minimum Node major version is 24. Originality. The genre is
the starting point and everything else is made here, enforced by an allow-list of provenance records and not a scan for
names. The studio names no game. A game is a folder; nothing under src/ names a game, a map or a species, and
no tool defaults to one except through a single setting. Agents are authors. Everything the studio does to a project, a
command-line tool can do too. Fail loudly. No empty handler and no silent fallback; the validator reports every problem
with a path.
Table 2: The goals, the mechanism that holds each, and the tests that notice a break; test names omit the tests/ folder
and the .test.ts ending.
Goal
Mechanism
What notices a break
Stated
One world, three
views
GameState; a view is (state,
frame) => void
the parity and views tests
6.1, 6.2, 6.5
One reveal
reveal() and applyReveal()
the reveal test and the golden
table
4.7, 4.9
9

## Page 10

Goal
Mechanism
What notices a break
Stated
Earned color
the sight cap
checkTuning and the reveal test
4.17
Determinism
a fixed step, seeded generators and
the step’s own sine, cosine and
arctangent
the replay test, the recordings
and the determinism test
8.1
No build step
erasable TypeScript, .ts imports
the gate’s layer and type checks
3.1, 3.4
Originality
provenance records
the gate’s provenance checks
none
The studio names no
game
resolveGame and studio.json in
tools/games.mjs
the games test
none
Agents as authors
commands and a command line over
one project value
the command-line and
commands tests
3.5
Fail loudly
the validator reports every problem
the project test
3.6
Three constraints shape the work, and each has a price. The CPU renderers are the reference, which keeps pictures
testable in Node and fixes their cost: frames stay small and a partly explored scene runs over its budget (sec. 9). Export
is a static folder that plays offline, and a public site is a static folder too, so the exported player carries the playtest’s
interface but none of its tools, and everything it imports ships in every exported game (sec. 10). Continuous integration is
local, so no hosted runner is needed and the gate runs only where someone runs it (sec. 8.6).
3 Architecture
This section establishes how the source is cut and why the cut can be trusted. It gives the path a frame takes, then the
layers as a partial order with an import rule a gate checks, the three seams where new work plugs in, and the project as
validated plain data. Each claim says which file enforces it and what the check does not see.
3.1 The shape of a frame and a step
A project is loaded into a game state. Input becomes an intent. The simulation advances the state in fixed steps and
appends events to a queue. A view draws the state into a pixel frame, passing every color through the reveal. Interface
layers draw over the finished frame, and sound and the stage-change pulses listen to the events. The studio wraps this
loop with editors that change the project, and the loop reboots from the new project value (fig. 1).
Three properties carry the paper. Everything a player changes is plain data, so it can be saved, digested and rebuilt. A
view is a function from that state to a frame, so it cannot reach into the step. And exploration is written only by the
simulation.
3.2 Layers and their import rules
The source under src/ is 228 files, about 39619 lines, in 18 layers, one for each folder. The layers and the imports each
may make are the data of one table, and the claim about structure is a claim about that table (tbl. 3; fig. 2).
Table 3: The layers of src/, their size in files, the layers each may import, and whether each is headless.
Layer
Files
May import
Headless
Holds
core
7
nothing
yes
maths, randomness, color
reveal
8
core
yes
the reveal contract
world
20
core, reveal
yes
tiles, maps, exploration, sight
rules
10
core
yes
creature, battle and growth rules
content
11
core, rules
yes
project and map formats
sim
25
core, reveal, world, rules, content
yes
state, step, scripts, replay
render
30
core, reveal, world, sim
yes
frames, the three views
gl
6
core, reveal, world, sim, render
yes
an opt-in GPU drawing of the top-down
ground
10

## Page 11

Layer
Files
May import
Headless
Holds
ui
20
core, reveal, sim, render
yes
menus, dialogue, battle screen
input
7
sim
no
devices into intents
settings
1
core, content, sim, render, input
yes
the shared settings store
audio
7
core, reveal, world, sim
no
sound as data, an engine
runtime
4
core, reveal, world, rules, content,
sim
yes
booting, saved games
engine
1
core, reveal, world, rules, content,
sim, render, runtime
yes
the surface for outside programs
web
2
core, world, content, runtime
no
loading and codecs
player
7
every layer but studio and app
no
the exported game’s page
studio
56
every layer but player and app
no
the workshops
app
6
every layer but player
no
the studio’s page
The same table is drawn as a diagram, with every arrow that another path already implies removed.
Definition 3.1 (Layers and the import order).  Let 𝐿 be the set of the 18 folders of src/ listed in tools/boundaries.m
js. For a layer ℓ∈𝐿 let imp(ℓ) ⊆𝐿 be the layers it may import; the table has 96 pairs ℓ→𝑘 with 𝑘∈imp(ℓ). A file of
layer ℓ keeps the import rule when each relative import in it names a file of layer ℓ itself or of a layer in imp(ℓ), names the
file with the .ts ending, and no import names a package. Write 𝑘⪯ℓ when 𝑘= ℓ or a chain ℓ→⋯→𝑘 of permitted
imports leads from ℓ to 𝑘: layer 𝑘 lies below layer ℓ.
Proposition 3.2 (The layers are partially ordered).  The relation → has no cycle, so ⪯ is a partial order on 𝐿. The
layer core is its least element. The maximal elements are 3 layers, engine, player and app. The order is not the
relation: → is not transitive, and 20 pairs 𝑘≺ℓ are not direct imports. For example ui may import sim and render but
not world, which lies below it through sim.
Proof sketch. Give each layer a rank 𝑟(ℓ) = 0 when imp(ℓ) is empty and 𝑟(ℓ) = 1 + max𝑘∈imp(ℓ) 𝑟(𝑘) otherwise. The
recursion terminates exactly when → is acyclic, and it does: the ranks take 8 values, core alone has rank zero, and a
layer’s rank exceeds that of every layer it may import. Reflexivity and transitivity of ⪯ hold by construction, antisymmetry
by acyclicity, and every layer reaches core by a chain of imports.
∎
The proposition is a computation over the table and is not itself a check of the gate: the gate tests files against the table,
and a cycle in the table would pass it. The paper’s layer figure ranks layers by this very recursion, so it could not be drawn
from a table with a cycle, and the manuscript test draws it. What the order buys is the sentence that no layer can depend
on a layer above it: the reveal, which decides every picture, lies below the world, the rules, the views and every page, and
cannot come to depend on one. The same order is what keeps the studio out of a shipped game (Proposition 10.2).
Invariant 3.3 (Headless layers name no browser global).  Of the layers, 12 are headless: after comments are removed, no
file of a headless layer names document, window, navigator, localStorage, requestAnimationFrame or a type whose
name begins with HTML and ends in Element. The other 6 layers may touch the page.
The invariant is a lexical property of the files of a layer and not of what the layer imports. The settings layer is headless
and may import the input layer, which is not, because the settings store takes the storage it writes to as an argument.
That a headless layer runs in Node is therefore shown by the tests that load and run it, which are most of the suite, and
not by the invariant alone.
Proposition 3.4 (What the gate decides).  Let 𝑀(𝑓) be the set of specifiers that the gate’s import reader finds in file 𝑓:
every import and re-export, on one line or over many, every import of a module for its effects, and every dynamic import
with a literal specifier. The layers check of tools/check.mjs reports no problem if and only if every file under src/ lies
in a listed layer, no dynamic import has a specifier that is not a literal, every specifier in every 𝑀(𝑓) is relative, ends in
.ts and respects Definition 3.1, and every file of a headless layer satisfies Invariant 3.3.
The statement is exactly as strong as the reader. The gate and the exporter, which follows imports to find the files a game
needs, share one reader, a small tokenizer in tools/imports.mjs that skips comments, strings and templates and does
not mistake a property named import for a statement. The tree has 1231 import and re-export statements, and the gate
reads every one of them wherever its clause falls. Held in tools/boundaries.mjs and tools/imports.mjs. Checked
11

## Page 12

Figure 1: The path of a frame and a step. Each box on the left reads from the one above it; the one writer, the step, has
the orange outline. The boxes on the right are what meets the path: a recording replaces input, events leave the step for
sound and pulses, a project boots the state, the reveal supplies every color, and a frame digest compares pictures.
Figure 2: The layers and the imports each may make, drawn from the rule the gate enforces. An arrow points from a
layer to a layer it may import from, and an arrow that another path already implies is left out. Note that every path
leads down to core, and that the orange layers, which may use the browser, lie on the outer right-hand side.
12

## Page 13

by tests/layers.test.ts, which compares the reader with the imports that TypeScript’s own pre-processor finds in
every file of src/ and tests/, and which shows that a forbidden import, a forbidden re-export, an outside package, a
missing ending and a dynamic import with no literal file each fail the gate, split over lines or not. Not shown: that the
tokenizer is a parser. It would mistake a regular expression it took for division, and the comparison with TypeScript holds
only for the files that exist; and a file read at run time by a computed path, with no import, is outside the reader.
The rule is a decision about what each layer may know, in the sense of Parnas [Parnas, 1972]. The reveal imports only the
base, so the contract that decides every picture cannot depend on a map or a view; the rules layer imports only the base,
so battles are pure functions that cannot read the world. The rule has a visible cost: the content layer may not import
the world, so the limits on wall height that a map file may state are written in both places and a test keeps them equal.
Because the headless layers run in Node, tests can draw all three views and compare pixels. Two layers exist for reuse.
The engine layer is one file of re-exports that nothing under src/ imports: a program of its own boots a game, steps it,
draws it with any of the three views and replays it through that one module, and a test requires every export to be listed
in the composing guide and every example in it to run. The same module can be joined, type-stripped and unminified,
into one importable file with one declaration file, built the same bytes twice, and a generated reference lists every export
with its signature and whether it is stable or experimental; the gate fails when the reference differs from what the module
says. The settings layer is the one store that the studio page and the exported player share; settings are presentation
only, so they never enter the state, a save or a digest, with the single exception of turn speed, which scales the turn in the
intent before the step.
3.3 The three seams
Each seam is a small typed interface with tests, where new work plugs in (tbl. 4).
Table 4: The three seams, where each lives, what it promises and which tests hold it.
Seam
Where
Promise
Held by
Simulation and
view
GameState; View in src/render/fr
ame.ts
A view maps state to frame and
never changes the state.
the parity and views
tests
Exploration and
appearance
reveal() and applyReveal()
One number per tile decides every
look and sound, the same in every
view.
the reveal test and
the golden table
Project and
runtime
validateProject();
bootProject()
A project is plain data, fully
validated before anything runs.
the project test
The first is developed in sec. 6, the second in sec. 4, and the third below. The runtime sees a project value and nothing of
the editor that made it.
3.4 The project format
A game is a project: plain JSON in a game folder (sec. 3.5). It carries a format version, currently 2, an identifier and a
name; the identifier is stored in recordings and the seed of the project’s encounter rolls is a hash of it. The other fields are
these, and fig. 3 shows them as the folder a game is.
• World and maps. Authored, a list of map names with a start tile, or generated, a named generator (one of 4) with
a seed. A map file has its own version, currently 1, with run-length coded layers named ground, objects, collision,
regions and encounters, and entities, warps and optional heights.
• Regions and tilesets. A map file lists its regions, each a name and a signature hue in degrees with an optional
color order, mist tint, sky and music (sec. 4.7). A tileset is tile kinds with flags for solid, wall, roofed and tall,
optionally bound to a drawn atlas.
• Rules, story and reveal. Species, each with an optional sprite, moves, items of 4 kinds, encounter tables and a
starting party (sec. 5); flags, counters, tasks and events with scripts (sec. 5.2); an optional tuning (sec. 4.5.1); and
the languages that have string tables.
• Rules as data, difficulty and presentation. An optional rules block sets any of the 8 rules a game may tune
(how far the player sees and how far a beacon reaches, the odds of an attunement, the level cap, the size of the
party, the experience curve, how hard the foe hits and how much a win gives), each with a validated range, and a
13

## Page 14

list of at most 6 named difficulty presets that change those that are safe to change in the middle of a game. An
optional presentation block sets the frame size of each view, the colors of the menus and the dialogue, and the
view a new game starts in. A game that sets none of it plays and draws as it always did.
Figure 3: A game is a folder. Left, the files of the starter game as they are on disk: the project, its maps, string tables,
art with its provenance record, and recordings. Right, what booting does with them, in order: migrate, validate, check
strings, check the reveal tuning, load the world. Note that the studio, the command line and the export all open the same
folder, and that a problem stops the boot at the stage that found it.
Definition 3.5 (Project and validity).  A project is a JSON value Π together with the map files ℳ that Π lists, each
also a JSON value. A project is valid when validate(Π, ℳ), the function validateProject of src/content/project.ts,
returns the empty list. Its result is always a list of problems, each a path into the file and a sentence; it does not stop at
the first problem. Every field of Π is plain data, with no function or reference to the runtime, so a project can be stored,
compared, digested and rebuilt.
Proposition 3.6 (Booting refuses a project with a problem).  bootProject returns a game only if four stages all succeed
on the value given, in this order: migration to the newest format, validation of the project and its map files, the check of
the string tables (or, for a project with no tables of its own, of its list of languages), and, when the project carries a reveal
tuning, checkTuning on it. A stage that finds problems stops the boot and reports all of its own problems together; the
later stages do not run.
The two statements are what the validator test and the project test pin: that the validator reports the same paths and
messages as before, that the generated schema mirrors its rules and that a stored older project opens as the newest format
with the original left untouched (tests/project.test.ts). They do not show that validateProject returns a list for
every possible JSON value. A value that is not an object gets a problem, and the tests exercise malformed projects of
many shapes, but nothing fuzzes the validator, so totality is a design aim that the tests support and do not establish. A
reader who needs the problems of two stages at once must fix the first and boot again. An older format is migrated as it
is opened. A saved game and a recording each carry a version, currently 1 and 4. The starter project, the one the figures
draw, is 6 maps joined by warps, 9 regions, 12 species and 12 moves.
14

## Page 15

3.5 Games and skeletons
A game is a folder, games/<id>/, that is complete and operates on its own: it holds the project, its maps, the art the
project binds with a provenance record for each file, a table of strings for each other language, recordings that frontier
test replays against their digests, and a README. A game that is generated from a description keeps its generator in its
own build/ folder, and a game may declare checks of its own and the plan of a scripted playthrough; the studio never
reads those, and an export carries none of them. The studio opens whichever game the page address names, and the one
default is a setting at the repository root; every tool takes a game as an identifier or a folder, through one resolver. A test
requires that nothing under src/ and no tool names a game.
3 skeletons under templates/, blank, first-route and no-battles, are only ever copied: the command that makes a
game from a skeleton or forks another game writes the new folder only when its project validates. frontier coverag
e reads a game folder and lists the 172 features of the format as used or unused, with where the first use is; the list is
derived from the schema, the step definitions and the runtime enumerations of entity and deed kinds, so it follows the
format without a hand-kept table. The 4 games that ship are chosen to demonstrate different things (tbl. 5).
Table 5: The games that ship, counted from their folders. Languages include the default; features are of the 172 that the
coverage command lists.
 Game
 Maps
 Species
 Tasks
 Languages
 Features
 starter
 6
 12
 8
 2
 122
 saltwrack
 3
 6
 3
 2
 94
 tickwood
 5
 12
 7
 3
 170
 cairnpost
 3
 0
 3
 2
 70
The starter is the long worked example, generated from a description kept beside it, and is the default game. Saltwrack is
the short game written by hand with no build step; it touches each core system once and is the one to fork first. Tickwood
is the feature showcase, with its own tileset art. Cairnpost has no battles: its species and moves are empty lists, it has no
encounter and no challenger, and its verbs are walking, reading, delivering, striking and lighting. It shows that the reveal
and the three views carry a game that is not a creature-collecting adventure, and it needed no change to the engine.
Tickwood is where the three views meet the content: each of its shrines keeps its answer where only one view can read it,
and the game’s own checks hold that claim against the data, for instance that a first-person eye cannot see a rail that the
chase camera sees over. A skeleton or a game is complete when it passes the same tests, whichever it is.
4 The reveal contract
This section establishes the reveal as three functions and the conditions they keep. The first is the exploration field,
the one input, with the rules that raise it. The second is the reveal map, which turns one exploration value into five
appearance parameters. The third is the color function, which applies the parameters to a source color. Every formula is
the arithmetic of the reveal layer and of the view-side sampling in src/render/sample.ts, in the order the code applies
it, with the shipped defaults. Each statement says whether it is proved from the definitions, checked by sampling in the
code, or only tested.
4.1 The exploration field
Definition 4.1 (Exploration field).  Let 𝑇 be the tiles of the map being played, a grid of cells. The exploration field is a
function 𝐸∶𝑇→[0, 1], stored as a flat array of single-precision floats owned by the game state. A value 𝑒= 𝐸(𝑡) is how
well tile 𝑡 is known: zero is never seen, one is mastered. A position outside the map has no tile and reads as zero.
Two things raise the field, sight and deeds, and between them they are the only writes the step makes to it.
Proposition 4.2 (The field rises along the step).  Let 𝐺0 be a state just booted, restored or restarted, and let 𝐺1, 𝐺2, …
follow it by calls of step with Δ𝑡≥0 and with every deed amount and radius non-negative. Then for every tile 𝑡 the values
𝐸𝑛(𝑡) do not decrease with 𝑛, and none exceeds one.
15

## Page 16

Proof sketch. The step writes the field in two ways. Sight (Definition 4.3) replaces a value 𝑒 by min(𝑒cap, 𝑒+ 𝑔) only where
𝑒< 𝑒cap, with a gain 𝑔≥0; since 𝑒< 𝑒cap the result is at least 𝑒. A deed (Definition 4.4) either sets every tile of a region
to one, which is at least any value, or raises a tile by a non-negative gain with the same rule and the cap one. A value
that already meets its cap is left alone. The field stores single-precision numbers, rounding is monotone, and a stored
value is representable, so rounding the new value cannot take it below the old.
∎
The proposition is scoped, and the scope matters. Held in src/world/exploration.ts and src/world/deeds.ts;
checked by the test that exploration never decreases (tests/world.test.ts), by the sight and deed tests (tests/sigh
t.test.ts, tests/deeds.test.ts) and by every recording replay. Not shown: the field is replaced wholesale at four
places that are not the step. A boot starts it at zero. A restart sets it from a fresh game. A saved game keeps one byte
for each tile, rounded down, so a loaded value can be up to one part in two hundred and fifty-five below the value saved.
A switch of map re-points to the other map’s field. Outside the step, the studio’s playtest tools can set a tile or fill the
field to a chosen value, which can lower it, and they are refused while a recording is being made. Tests and the figure code
write the field directly to set a scene. The sentence that the simulation is the only writer is therefore exact for the play of
a game between a boot or a load and the next restart or load.
4.2 Sight
On every step the simulation raises the tiles around the player. A tile at distance 𝑑 from the player, measured to its
center and inside the radius 𝑅, gains exploration at a rate that falls in a straight line from 𝜌 at the player to nothing at
the radius, and is never raised above the sight cap 𝑒cap (eq. 1):
𝑒′ = min(𝑒cap, 𝑒+ 𝜌Δ𝑡(1 −𝑑
𝑅))
(𝑑< 𝑅, 𝑒< 𝑒cap)
(1)
with 𝜌 equal to 0.55 per second, 𝑅 equal to 4.5 tiles and Δ𝑡 one step. The cap lies just short of the Spectrum start 𝜃3
(0.6),
𝑒cap = 𝜃3 −𝜀
(2)
with 𝜀 equal to one over 512, so 𝑒cap is about 0.598. A tile lifted by sight alone is in the Mono stage: sharp, clear and one
color.
Definition 4.3 (Sight).  Let 𝑝 be the player’s position and 𝑆(𝑝) ⊆𝑇 the eye-wide sight set of the tile that holds 𝑝, out
to ⌈𝑅⌉+ 1 tiles. Sight is the update (1) applied at one step to every tile 𝑡∈𝑆(𝑝) whose center is nearer than 𝑅 to 𝑝 and
whose value is below the cap (2), with 𝑑 the distance from 𝑝 itself, not from its tile, to the center of 𝑡. The set 𝑆(𝑝) is
taken from the player’s tile and never from a camera.
Sight is taken from the player’s tile and never from a camera, so the chase view may look at ground the player has not
seen; such ground draws as its own exploration says.
The eye-wide set is a sampled bound and not an exact field of view. It starts from the tiles visible by symmetric shadow
casting from the player’s tile, with slopes as exact fractions, and widens them by rays from 9 eye positions across the tile,
because the first-person eye can stand anywhere in it. Walls are in the set, because they are seen, but nothing behind them
is. On a map with heights a tile stops sight when its top is above the eye, which stands 0.5 tiles above the ground the
player stands on, so a low fence is seen over. Held in src/world/sight.ts and src/world/exploration.ts; checked
by tests/sight.test.ts, which tests the falloff, the cap, the wall, the symmetry of visibility and the determinism of
the set. Not shown: that the ray fan finds every tile an eye could see; the rays are fine enough for a tile a few tiles wide
at the edge of the range and no finer.
4.3 Deeds and beacons
Definition 4.4 (Deed).  A deed is a record of plain data: a kind, a center, a region, a radius, an amount, a flag that says
whether the amount is a rate, a flag that says whether it fills a region, and optionally the map it opens. Applied for a
step of Δ𝑡 seconds, a filling deed sets every tile of its region to one; any other deed adds 𝑔(1 −𝑑/𝑟) to each tile within
distance 𝑑< 𝑟 of its center, up to one, with 𝑔 equal to the amount times Δ𝑡 when the amount is a rate and to the amount
16

## Page 17

otherwise. A deed is not occluded by walls and never lowers a tile. There are three kinds: a beacon, a first capture and a
finished task.
One function, applyDeed in src/world/deeds.ts, is the only code that writes the field for a deed, and rules code never
touches the field; it asks the deed system through requestDeed in src/sim/deeds.ts, which the step applies at one
place. Deeds reach past the sight cap up to one.
• A beacon. While the player stands on a beacon tile, a circle of radius 8 tiles gains exploration at 0.6 per second at
its center, falling in a straight line to nothing at the edge. The first time also lights the beacon and sets a flag that
scripts can test.
• A first capture. The first capture of a species opens a circle of radius 3 tiles around the player by 0.25 at the
center, once.
• A finished task. A deed step in the task’s script sets every tile of the region to one; completing a task fills nothing
by itself.
A stage change is announced as an event for tiles within 9 tiles of the player.
4.4 Stages and thresholds
The stage is a name for where 𝑒 sits. It labels interfaces, picks the stage marks and the number of music voices, and does
not drive the picture; the five parameters below do (tbl. 6; fig. 4; fig. 5). The names are those of REVEAL_STAGES in src/r
eveal/reveal.ts, written with a capital in prose.
Definition 4.5 (Stage partition).  A tuning fixes four numbers 0 = 𝜃0 < 𝜃1 < 𝜃2 < 𝜃3 < 𝜃4 < 1, the starts of Sketch,
Mono, Spectrum and Metallic, with the start of Unseen at zero. The stage of a value 𝑒 is the one with the largest start
not above 𝑒: the intervals [𝜃𝑘, 𝜃𝑘+1) for the first four stages and [𝜃4, 1] for the last partition [0, 1], and a value outside it is
first brought into it. A tile is Unseen, Sketch, Mono, Spectrum or Metallic by where 𝐸(𝑡) falls.
Figure 4: The stage partition of exploration, with where sight stops and the five ramps of the reveal map drawn from
reveal() itself on the same axis. Note that the sight cap lies just short of the Spectrum start, that the detail ramp finishes
before saturation starts, and that no hue opens before saturation is full.
17

## Page 18

Table 6: The five stages, the exploration value at which each starts under the default tuning, and what the player sees.
Stage
Starts at
What is seen
How it is reached
Unseen
0
coarse blocks, heavy mist, gray
the starting condition
Sketch
0.15
sharper and clearing, still gray until late
sight
Mono
0.4
full detail, nearly clear air, the region’s one color
sight, up to the cap
Spectrum
0.6
hues open outward from the signature
a deed
Metallic
0.85
full color with a moving sheen
a deed, such as a finished task
The next figure draws the five stages in the real top-down and first-person views.
Figure 5: The five stages, left to right, each drawn by the real top-down view (upper row) and the real first-person view
(lower row) at the same place in the starter project. Each frame fills every tile with one exploration value: the middle of
the stage, and for the last stage full exploration. Note that the second column is sharper but still gray, and that color first
appears in the third.
4.5 The reveal function and its curves
The function reveal(e) returns the stage and five parameters, each following a smoothstep (eq. 3) between two exploration
values:
𝜓(𝑒; 𝑒, 𝑒) = 𝑡2(3 −2𝑡),
𝑡= clamp(𝑒−𝑒
𝑒−𝑒, 0, 1)
(3)
Lemma 4.6 (The ramp).  For 𝑒< 𝑒 the function 𝜓(⋅; 𝑒, 𝑒) is continuous and non-decreasing, equals zero for 𝑒≤𝑒
and one for 𝑒≥𝑒, and joins both ends with zero slope: on (𝑒, 𝑒) its derivative is 6𝑡(1 −𝑡)/(𝑒−𝑒), which is positive and
vanishes at 𝑡= 0 and 𝑡= 1.
Proof. On (𝑒, 𝑒) write 𝜓= 3𝑡2 −2𝑡3 with 𝑡= (𝑒−𝑒)/(𝑒−𝑒), so 𝑑𝜓/𝑑𝑒= 6𝑡(1 −𝑡)/(𝑒−𝑒), and 0 < 𝑡< 1 makes it positive.
The clamp makes the two outer pieces constant, and 𝜓(0) = 0, 𝜓(1) = 1 make the pieces meet.
∎
Writing 𝜓𝑥 for the ramp of parameter 𝑥 with its own ends, the parameters are
𝜏(𝑒) = 2round(1+3 𝜓𝜏(𝑒))
texels along a tile edge
𝜇(𝑒) = 1 −𝜓𝜇(𝑒)
mist
𝜎(𝑒) = 𝜓𝜎(𝑒)
saturation
𝜂(𝑒) = 360 𝜓𝜂(𝑒)
open hue span, in degrees
𝑀(𝑒) = 𝜓𝑀(𝑒)
metallic strength
(4)
18

## Page 19

Definition 4.7 (Reveal map).  Given a tuning, the reveal map sends 𝑒∈[0, 1] (a value outside is first clamped into it)
to the stage of Definition 4.5 and the five parameters of (4): a texel count 𝜏, a mist 𝜇, a saturation 𝜎, a hue span 𝜂 in
degrees and a metallic strength 𝑀, each from its own ramp 𝜓𝑥(⋅; 𝑒𝑥, 𝑒𝑥) with ends 𝑒𝑥< 𝑒𝑥 in [0, 1]. It is the function
reveal of src/reveal/reveal.ts, and it is pure.
The ends are in tbl. 7. The texel count takes the powers of two from 2 to 16, stepping where 1 + 3𝜓𝜏 crosses a half. The
curves are drawn from reveal() itself (fig. 6).
Figure 6: The reveal curves, drawn from reveal() itself. Each parameter is scaled to run from zero to one and the stage
starts are marked. The texel count steps because it is a power of two. Note that the other curves are smooth, and that
hue span and metallic strength start only after saturation has finished rising.
Table 7: The five ramps of the default tuning. A parameter is at its first value at and below the start and at its last value
at and above the end.
Parameter
Runs from
Ramp starts at
Ramp ends at
detail
2 texels
0
0.4
mist
full veil
0
0.45
saturation
gray
0.3
0.55
hue span
one hue
0.6
0.85
metallic
matte
0.85
1
Proposition 4.8 (The ends and the direction).  Let every ramp of a tuning have ends 0 ≤𝑒𝑥< 𝑒𝑥≤1. Then 𝜏, 𝜎, 𝜂
and 𝑀 do not decrease and 𝜇 does not increase as 𝑒 grows; the reveal map sends 0 to the least texel count, full mist, gray,
one hue and matte, and sends 1 to the greatest texel count, no mist, full saturation, the whole wheel and full sheen; and 𝜏
takes only powers of two.
Proof. By Lemma 4.6 each 𝜓𝑥 is non-decreasing with 𝜓𝑥(0) = 0 and 𝜓𝑥(1) = 1, because 𝑒𝑥≥0 and 𝑒𝑥≤1. Then 𝜎, 𝜂
and 𝑀 are non-decreasing images of 𝜓𝑥, 𝜇= 1 −𝜓𝜇 is non-increasing, and 𝜏 is a non-decreasing function of 𝜓𝜏 because
rounding and 𝑥↦2𝑥 are.
∎
The proposition is the reason the first two invariants of sec. 4.9 are cheap to keep: they follow from the shape of the
ramps, and checkTuning tests the shape first. The order of the ramps relative to one another is not a consequence of the
19

## Page 20

definition and is the content of the remaining invariants. Held in src/reveal/reveal.ts; checked by tests/reveal.
test.ts (the ramp moves one way, the ends are fixed) and by the golden table of reveal() at 101 points. Not shown:
that the stored table is the right look; it pins the look the paper describes and fails when it moves.
4.5.1 Tuning
The numbers that shape the curves are one plain value, RevealTuning, which a project may replace; the views, the sight
cap, the stage events and sound read it from the game state. A tuning is accepted when checkTuning returns no sentence
for it, and booting refuses a project whose tuning is not accepted (sec. 3.4).
4.6 Drawing a color
The function applyReveal takes the color a thing would have when mastered, in hue ℎ, saturation 𝑠 and lightness 𝑙
[Smith, 1978], and returns the color to draw. Its inputs are the region’s signature hue ℎ𝑠, the open span 𝜂, saturation 𝜎,
metallic strength 𝑀 and mist 𝜇 from eq. 4, a highlight term 𝑞 between zero and one, and the view’s own extra veil 𝑥. The
result is an RGB color u′ (eq. 5), where u is the color that the first three lines give in hue, saturation and lightness:
ℎ′ = ℎ𝑠+ clamp(Δ(ℎ, ℎ𝑠), −𝜂
2, 𝜂
2)
𝑠′ = max(𝑠, 𝑓) 𝜎,
𝑓= 0.3(1 −
𝜂
360)
𝑙′ = clamp( 1
2 + (𝑙−1
2)(1 + 0.35 𝑀) + 0.22 𝑀𝑞2, 0, 1)
u′ = u + (g −u) clamp(0.82 𝜇+ 𝑥, 0, 1)
(5)
where Δ is the signed short-way difference of two hues and g is the mist color, a gray of 0.79 in each channel. The first
line, for a region with the default order, pulls a source hue toward the signature until it is within half the span: at span
zero every color is the signature hue, at the maximum nothing moves. The floor 𝑓 tints grays with the signature hue while
few hues are open, so the single color reads on stone as well as grass. The third line only adds light. A view snaps texture
coordinates to the texel count, quantize(𝑢, 𝜏) = (⌊𝑢𝜏⌋+ 1
2)/𝜏. The steps are drawn in order (fig. 7).
Definition 4.9 (Color function).  The color function is apply(c, 𝑝, ℎ𝑠, 𝑞, 𝑥) ↦u′, with c a source color in red, green and
blue, 𝑝 the parameters of Definition 4.7 and ℎ𝑠, 𝑞 and 𝑥 as above. It converts c to hue, saturation and lightness (ℎ, 𝑠, 𝑙),
forms u from ℎ′, 𝑠′ and 𝑙′ of (5), and mixes u toward the mist color by the weight in the last line. A region may carry a
color order and a mist tint; the order replaces the symmetric window of the first line, and the tint moves the mist color
toward a hue by an amount proportional to 𝜎 ([@sec:regions]). It is the function applyReveal, with its allocation-free
form applyRevealInto, which is the one copy of the arithmetic.
Proposition 4.10 (Zero saturation gives gray).  If 𝜎= 0 then for every source color, signature hue, highlight, veil and
region palette the color function returns a color whose red, green and blue are equal.
Proof. With 𝜎= 0 the saturation 𝑠′ = max(𝑠, 𝑓) 𝜎 is zero, so the chroma of the conversion to red, green and blue is zero
and the three channels are all the lightness 𝑙′. The mist color is a gray, and a region’s tint is scaled by 𝜎, so it is zero as
well; mixing a gray toward a gray leaves the three channels equal.
∎
The proposition is what makes the cheapest picture honest: ground at or below the saturation ramp’s start is gray
whatever was painted on it. Held in src/reveal/reveal.ts (applyRevealInto); checked by the test that unexplored
ground is exactly gray whatever the source color (tests/reveal.test.ts), and, on drawn frames, by the tests that a
world with no exploration draws without a colored pixel in each of the three views (tests/views.test.ts, tests/chase
.test.ts). Not shown: that every pixel of a frame goes through the color function. The frame tests show it for the
worlds they draw, but nothing prevents a new drawing path from bypassing it, and that, not the arithmetic, is the part a
review has to watch.
Algorithm 4.11 (Drawing one pixel through the reveal).  For a ground or wall pixel of a view that reads the world
through a tile:
1. Find the world point the pixel shows and the tile 𝑡 that holds it, by the view’s own geometry.
20

## Page 21

Figure 7: What happens to one pixel between a texture sample and the frame, in the order the source applies it, with the
parameter or view input that each step takes. Note that the five parameters of the reveal map are the only things that
depend on how well the place is known, and that the mist step comes last.
2. Read exploration: the stored value 𝐸(𝑡), or, when a neighbor differs, the value interpolated from the four nearest
tile centers and rounded to one part in 1024; take the parameters 𝑝 of the reveal map for that value, keeping the
texel count of tile 𝑡 so blocks stay on the grid.
3. Apply the region of 𝑡: its color order and mist tint join 𝑝.
4. Snap the texture coordinates to 𝜏 and sample the tile’s texture; while the detail level is not whole, sample the two
nearest levels and mix them by the fractional part (or dither between them).
5. From the view’s highlight band 𝛽 form 𝑞 by (7) when 𝑀> 0, and form the extra veil 𝑥 from distance haze and, if
drawn, the drifting mist.
6. Evaluate the color function and, if the stage marks are on, lay the mark of the stage over the result.
7. Write the pixel.
The steps of Algorithm 4.11 are the one loop body that src/render/firstperson.ts runs for each ground pixel, with
the top-down and chase views using the same functions. Checked by tests/field.test.ts (smoothing is exact at a
tile center and continuous across an edge), tests/detail.test.ts and the golden frames. Not shown: the order of its
steps is a description of the code and not a thing a type enforces.
4.6.1 Detail without popping
Left alone, the texel count changes picture in a single frame. A module of the reveal layer, src/reveal/detail.ts, keeps
the level 𝐿(𝑒) = 1 + 3 𝜓𝜏(𝑒) continuous across its 4 whole levels and draws a tile from the two neighboring powers of
two, weighted by the fractional part 𝑤 of 𝐿. By default the colors u𝑎 and u𝑏 of the two quantized samples are mixed,
(1 −𝑤) u𝑎+ 𝑤u𝑏; in the alternative mode an ordered dither [Bayer, 1973] takes the finer sample where 𝑤 exceeds the
threshold at that pixel.
21

## Page 22

4.6.2 Mist that moves
The extra veil 𝑥 may carry drifting noise: 3 layers of value noise over world position and the clock, the same in every view.
With noise 𝑛 between zero and one (eq. 6),
𝑥= 𝜇(𝑛−1
2) 0.7 𝜉
(6)
where 𝜉 is a body factor that grows with distance and is neutral from above. The veil is proportional to the tile’s own
mist 𝜇, so a clear tile gets exactly nothing, and it swings around its mean. First person adds a distance haze, heavier on
unknown ground.
4.6.3 Metallic
Each view supplies a band 𝛽 for the highlight, which only adds light, and only from the Metallic stage. From above, a
glint sweeps diagonally across the ground, one sweep taking 8 seconds; on the ground, from the first-person or chase eye,
the band is a Blinn-style term [Blinn, 1977] that depends on the viewing direction. The highlight 𝑞 that the color function
takes scales the band by what the ground takes (eq. 7),
𝑞= 𝛾𝑘(𝐵+ (1 −𝐵) 𝛽)
(7)
where 𝛽 is between zero and one, 𝐵 is a base of 0.15 and 𝛾𝑘 is a gain for the tile kind: water, beacons and rock take the
most, the grasses the least, and a kind the table does not know takes 0.3.
4.6.4 Smoothing between tiles
The simulation stores one value per tile. The views read it smoothly: the value at a point is the bilinear interpolation of
the four nearest tile centers, so mist, saturation and hue fade across a tile edge instead of stepping, and at a tile center it
equals the stored value exactly. The texel count is not smoothed, so blocks stay aligned to the grid, and the sampled
value is rounded to one over 1024.
4.7 Region palettes and soft borders
A region is a name and a signature hue with two optional fields. Its order says in what sequence the other hues open
once the signature shows: evenly both ways, one way round the wheel, or by named arcs. Its mist tint moves the mist
color from gray toward a chosen hue by at most 0.3 of the way and in proportion to saturation, so a gray tile stays gray.
A region’s own hue shows exactly from 2 tiles away from any other region, and closer in it moves toward each neighbor’s
hue by a smoothstep of the distance, halfway on the border.
4.8 Things, moments, access and sound
Four more consumers read the same exploration value and the same tuning: creatures and other things on the map, the
pulse that marks a stage change, a gray-only channel for players who cannot rely on color, and the music.
Things. A creature has knowledge 𝑘 between zero and one, kept for each species, and goes through the same two functions
as a tile; there is no second ramp. A thing on the map is drawn with the lower of what is known of it and how explored
its tile is (eq. 8),
𝑒∗= min(𝑘, 𝑒)
(8)
so a mastered creature in unseen ground is still a gray shape, and an unmet one stays gray on mastered ground. A sprite
and a figure are drawn through the same blend between two levels of detail and in the color order and tinted mist of the
region they stand in, so a thing opens as the ground does and not in steps. A species may carry its own sprite, a front
and a back; one that has none is drawn as a shape grown from its identifier.
22

## Page 23

Moments. When a place changes stage, a short pulse spreads from it. It is a glow of white, so gray ground stays gray,
and it takes the region’s hue only over tiles that are themselves in the Mono stage or later. A pulse lasts 1.2 seconds and
reaches 3.5 tiles, or 9 for a beacon or task.
Reveal without color vision. A second channel works in gray and is off by default. Stage marks lay a pattern over
each tile on a grid of 8 by 8 cells, a different one for each stage: Sketch marks 8 of 64 cells as dots, Mono 16 as bars,
Spectrum 21 as diagonals and Metallic 24 as a crosshatch, moving a pixel 0.92 of the way to ink or paper, so they are
carried by luminance and not hue. A thinner mist multiplies the veil by 0.45. The studio warns when touching regions
have hues closer than 25 in CIE76 color difference under simulated color-vision deficiency [Machado et al., 2009].
Sound. Sound follows the same value under the same tuning. The cutoff of a low-pass filter on the music runs from 600
hertz in unknown ground to 18000 hertz, geometrically in a smoothstep of exploration up to the Mono start 𝜃2 (eq. 9),
𝜈(𝑒) = 𝜈fog(𝜈open
𝜈fog
)
𝜓(𝑒; 0, 𝜃2)
(9)
so fog is muffled (𝜈fog and 𝜈open are the two cutoffs). Music voices grow with the stage to 8 from Spectrum, and a shimmer
joins at Metallic. A region may carry a tune of its own as data, voices of notes in beats with a tempo and a scale, which a
validator checks; a region without one plays the built-in tune, and both pass through the same cutoff and the same voices.
4.9 Invariants
The invariants hold for every tuning that boot accepts and for every view. Three kinds of evidence back them. Those that
follow from the shape of the ramps are proved (Proposition 4.8). The order of the ramps is checked by checkTuning,
which samples a grid of 2001 points together with a hair either side of every ramp end, stage start and the sight cap,
within a tolerance of 10−9; because every parameter is monotone, a violation of an order condition is an interval that
begins at a ramp end, so sampling just past each end finds any overlap wider than the hair and no narrower one. And the
picture is held by tests on drawn frames. Each invariant below says which.
Invariant 4.12 (The ends are fixed).  At 𝑒= 0 the reveal map gives the least texel count, full mist, gray, one hue and
matte; at 𝑒= 1 it gives the greatest texel count, no mist, full color, the whole wheel and full sheen.
Invariant 4.13 (The tuning is well formed).  Each ramp runs from a smaller number to a larger one inside [0, 1]; the
stage starts rise strictly inside (0, 1); and the sight cap offset is not negative.
Invariant 4.14 (Every parameter moves one way).  As 𝑒 grows 𝜏, 𝜎, 𝜂 and 𝑀 do not fall and 𝜇 does not rise.
Invariant 4.15 (The ramps are ordered).  At every 𝑒: if 𝜎> 0 then 𝜏≥8 (detail comes before color); if 𝜂> 0 then
𝜎= 1 (no hue opens before saturation is full) and 𝜇= 0 (clear air comes before more hues); if 𝑀> 0 then 𝜂 is the whole
wheel (no metal before every hue).
Invariant 4.16 (Gray to the first stage, one hue to the third).  If 𝑒≤𝜃1 then 𝜎= 0, so by Proposition 4.10 the tile is
exactly gray, whatever its source color. If 𝑒< 𝜃3 then 𝜂= 0: below the Spectrum start every colored pixel carries the
region’s signature hue.
Invariant 4.17 (Sight alone ends at one full color).  The sight cap lies between zero and the Spectrum start, and at the
cap 𝜎= 1 and 𝜂= 0.
Held in checkTuning of src/reveal/reveal.ts, which returns one sentence naming each invariant it finds broken.
Checked by tests/reveal.test.ts: the default tuning keeps every invariant, a tuning that breaks each one is rejected
with its name, a thin overlap between saturation and hue is found by sampling, and a tuning that keeps them but changes
the picture still passes. Not shown: Invariant 4.12, Invariant 4.13 and Invariant 4.14 are proved for a well-formed tuning,
and the rest are decided by sampling. The default tuning has 𝜃3 −𝑒cap positive, but a tuning with an offset of zero is
accepted, and then the sight cap sits at the Spectrum start; Invariant 4.17 is the general form, and the sentence that sight
alone stays in Mono holds for the default tuning and any whose offset is positive.
The same conditions on drawn frames are two properties that tests check on the real views and that nothing proves.
Property 4.18 (An unexplored world has no colored pixel).  Drawn with every tile at zero, each of the three views
produces a frame in which every pixel has equal red, green and blue.
23

## Page 24

Property 4.19 (Sight alone shows one color).  Drawn with every tile at the sight cap, each of the three views produces
a frame in which every colored pixel carries the signature hue of its region, apart from the mist tint.
Checked by tests/views.test.ts and tests/chase.test.ts, on the starter project. Not shown: the tests draw
one project and a few scenes; the invariants above, Invariant 4.16 among them, are about the function, and these two
properties are about every code path that draws, which only the golden frames and further scenes could widen.
5 The simulation
This section establishes what the simulation holds and what it does. It defines the state and the intent, the step as a
transition with an ordered procedure, and the story and the battle as data and as a state machine. The simulation is the
one place where a fact of the world lives; it knows which view is active only to interpret the controls.
5.1 State, intents and the fixed step
Definition 5.1 (Game state).  A game state 𝐺 is one record of plain data. Its components are the map being played
and its exploration field (Definition 4.1); the player, a position and a facing, with the walk memory the top-down view
needs; the active view, one of topdown, chase and firstperson; the clock, in simulated seconds; the lit beacons; the
deeds requested and not yet applied (Definition 4.4); the things on the map; the event queue; the bookkeeping that tells a
crossing from a position held; the reveal tuning; the encounter tables with the generator that rolls them; the party, the
storage and the book of what is known of each species; the story, which is fixed when the world is loaded, and its progress
(flags, inventory, tasks done and the script that runs); the maps of the world with the state of each; the battle in progress,
or none; the species and moves a battle reads, from the project; the rules in force, the project’s own and, once one is
chosen, the difficulty preset over them; what a script has staged, how dark the picture is and the place the camera points
at; and, once set, the place the player last rested.
The components and the module that writes each are drawn in fig. 8.
Definition 5.2 (Intent).  An intent 𝑎 is what the player wants in one step: two movement axes and a turn, each in
[−1, 1]; a request to step through the views and, optionally, a direct choice of one; optionally a mouse-look angle, a sprint,
an interaction and a confirmation that a dialogue box or a finished battle was closed; optionally a battle choice; optionally
a look up or down, which only the first-person view uses and only the view reads; and, optionally, a change made in the
pause menu, to the party, the bag or the difficulty. The idle intent has every axis zero and every request false. From
above the axes are compass directions; in the chase and first-person views they are strafe and forward, and that is the
only thing about the active view that the step reads for movement.
The toggle steps through the views in a fixed order, top-down, chase, first person, and back to the start; the direct choice
names one. Both go through one function that the step and the battle step call, so a switch means the same during a
battle. A state is plain data: a walk over the object graph of a freshly booted game of each shipped game, made for this
paper, finds no function-valued component and no handle to the browser. The sight cache of the field is derived from the
map and rebuilt on demand, so it is not part of what a state means.
Definition 5.3 (Step).  The step is the transition 𝐺′ = step(𝐺, 𝑎, Δ𝑡) from a state, an intent and a duration to the next
state, together with the events it appends to the queue of 𝐺′. While a battle is on, only the battle step runs: it reads the
view switch, the battle choice and the confirmation, and neither the clock nor the world advances. Otherwise the phases
of Algorithm 5.4 run in order and the clock advances by Δ𝑡. The step never removes an event from the queue.
The step is step(state, intent, dt) in src/sim/step.ts, and the time it advances is an argument. The fixed step is
the convention of its callers, the playtest, the player and the replay, which all advance by the same time, 60 steps per
second. The code mutates the state it is given and returns nothing; the transition of Definition 5.3 is the map from the
state before the call to the state after it, and where this paper writes 𝐺′ it means the state after the call.
Algorithm 5.4 (The step).  For a state 𝐺, an intent 𝑎 and a duration Δ𝑡, when no battle is on:
1. Apply the change 𝑎 carries from the pause menu, if any; a change that is refused changes nothing, so a replay agrees
with the live game.
2. If a script is running, set the movement part of 𝑎 to nothing: the player stands still, and the view may still be
switched.
24

## Page 25

Figure 8: The game state as a structure. Each box is a component of the state and its color says which module writes it;
the components that are fixed once the game is built are gray. Note that every component is written from the simulation
layer, and that the event queue is the one component another layer, the presentation, empties.
3. Switch the view if 𝑎 asks, and queue a view-changed event.
4. Move the player: from above by the tile-walk rule, on the ground by turning and then moving along the facing and
the strafe, trying each axis on its own against solid tiles, blocking things (a door that opens blocks only while it is
shut) and the step of the ground, so that walls are slid along.
5. Raise exploration by sight (Definition 4.3).
6. If the player’s tile is a beacon, light it once and set its flag; request the beacon deed.
7. Apply every requested deed (Definition 4.4), and if any was a one-shot deed ask the growth rule.
8. Compare the player’s tile, region and the stages of the tiles near the player with the bookkeeping, and queue the
crossing events: a tile entered, a region entered, a stage reached.
9. Roll the encounter table of a zone just entered, drawing from the game’s generator.
10. If a stage was reached in this step, ask the growth rule.
11. If the tile changed, start the scripts of the tile entered and take a warp that was walked onto.
12. If 𝑎 asks, interact with the target.
13. Run the running script for Δ𝑡 and let challengers notice the player.
14. Advance the clock by Δ𝑡.
15. Begin a battle that an encounter or a script asked for in this step.
The same order is drawn as a numbered flow in fig. 9.
25

## Page 26

Figure 9: The step in order, drawn from the order of the calls in src/sim/step.ts. A step that finds a battle on takes
only the first branch. Note that exploration is written in two phases only, sight and deeds, and that a battle that is asked
for begins in the same step.
The procedure is the body of step read from top to bottom; the order of the calls is checked when the diagram is drawn,
which stops if the calls in the file change order, and recordings pin the behavior, because any change to a phase changes a
digest (sec. 8.3). Held in src/sim/step.ts, src/sim/view.ts, src/sim/walk.ts and src/sim/battles.ts. Checked
by tests/replay.test.ts, tests/walk.test.ts, tests/triple-view.test.ts and tests/battles.test.ts. Not
shown: that a phase touches nothing outside its own components; the single-writer claim of sec. 6 is about layers, not
about phases within one.
Tile steps from above, free movement on the ground. Positions are continuous in every view. From above, the
rule that turns a press into a walk to the next tile center lives in the simulation, so a recording replays the same walk; a
press toward a direction the player is not facing only turns, until 0.12 seconds of holding it start the walk. The player
walks at 4.2 tiles per second, 1.6 times that when sprinting, with a body of radius 0.3 tiles; on the ground, in the chase
and first-person views, the turn rate is 2.6 radians per second and each axis is tried on its own so walls are slid along. A
solid tile or a blocking entity is refused; a step up of at most 1 level and a step down of at most 2 levels are allowed, and a
higher climb is refused.
Target and events. What the player points at is one function of the state, the nearest interactable thing along the
facing within 1.5 tiles, or, when nothing is faced, an item that does not block on the player’s own tile, so the interaction,
reticle and prompt cannot disagree. Events are facts the presentation may react to, queued by the step and drained once a
frame; the handler type has one handler for each event type, so adding a type breaks every place that handles all of them.
5.2 Maps, warps and story
A game is several maps joined by warps, taken by walking onto a warp tile or by a script’s warp step. Each map keeps its
own exploration, beacons, entities and scripts in a slot, and the state’s current-map fields are the same objects as the
slot’s, so a view never needs to know there are others.
26

## Page 27

Story is data. A project declares flags, which are true or false, and counters, which are whole numbers; the game adds
read-only names for a lit beacon, a finished task and an item count. A script is a list of at most 64 steps drawn from 18
kinds, among them saying text, setting flags, giving items, warping, resting, starting a battle and opening a deed. Scripts
live on entities, in events with a trigger, and in tasks, which finish once when their condition first holds. A script speaks
of one map at a time. A task and an event may name the map they speak of, a warp step and a deed step may name the
map they act on, and a condition on a beacon may name the map it asks about. A task with a map acts on that map
when it finishes, even while the player is elsewhere, and a deed step can open ground on another map; the rule is in the
scripts reference, and a test holds it to the validator and the step. One script runs at a time, and a line of dialogue waits
for the confirmation intent, so a recording that carries intents carries the script as well.
Definition 5.5 (Story).  A story is the data of a world’s scripts and the state they change. A flag is true or false and
a counter is a whole number; the game adds read-only names for a lit beacon, a finished task and an item count. A
condition is a comparison of one of these names with a value, or a conjunction, a disjunction or a negation of conditions.
A script is a list of steps, each of a fixed set of kinds and each optionally guarded by a condition. A trigger starts a script:
the game beginning, an interaction with a named thing, a tile entered, or a flag taking a value. A task is a name, an
optional region and map, and a condition; the first time its condition holds it is done once, a task-completed event is
raised and its own script runs. A beacon is a tile that lights once when the player stands on it and then holds a deed
(Definition 4.4). Progress is the values of flags and counters, the inventory, the tasks done and the one script that runs,
with where it has reached and what it waits for.
The model is drawn in fig. 10.
Figure 10: The model of scripts, tasks, deeds and beacons. Triggers start scripts; a script’s steps set flags, give items,
warp, start a battle or request a deed; flags and beacons feed the conditions of tasks; a finished task runs its own script,
and a deed raises the exploration field. Note that the field is raised only by deeds and sight, never by a script directly.
One script runs at a time and the others a trigger starts meanwhile queue behind it. Three kinds of step stage a moment:
one walks a person to a tile at a speed, one fades the picture to black or back over some seconds, and one points the
camera at a place or a person; the script waits until each is done. What a fade and a look leave is simulation state, held in
a component that is absent until a script uses it, so a recording replays them, a save keeps them and a game that stages
nothing digests as it always did; the views only honor it. A script runs one step after another until a step waits: a line of
dialogue waits for the confirmation intent, a battle with a wait flag waits until the battle ends, and a pause counts down
simulated time. Because the progress of a script is part of the state and the dialogue box only raises the confirmation, a
27

## Page 28

recording that carries intents carries the script as well. A step that would start more than 64 scripts, or a task chain that
runs more than that many rounds, fails with a sentence naming the script, which is how two events that set each other
off are caught. Held in src/sim/script.ts, src/sim/flags.ts and src/content/script.ts. Checked by tests/
script.test.ts, tests/script-maps.test.ts and the playthrough tests, which replay whole games (sec. 8.3). Not
shown: that a script cannot loop for ever in a way the limit does not catch; the limit counts scripts started and rounds of
tasks, not the steps of one script, which the length bound of a script limits instead.
5.3 Creatures and the rules of play
The rules are pure functions in a layer that imports only the base. Creatures carry a hue instead of a named element, so
the combat chart is the color wheel itself (fig. 11). An attack of hue ℎ𝑎 against a defender of hue ℎ𝑑, in degrees, is scaled
by a multiplier 𝑚 (eq. 10),
𝑚(ℎ𝑎, ℎ𝑑) = 1 + 1
2 sin(ℎ𝑎−ℎ𝑑)
(10)
which ranges from 0.5 to 1.5. An attack is strongest against a hue a quarter of the wheel behind its own and weakest
against one a quarter ahead, and an achromatic creature or move is always even. The chart a player learns is the wheel
the world is painted with.
Lemma 5.6 (The chart is balanced).  For hues ℎ𝑎 and ℎ𝑑 the multiplier 𝑚 lies between 0.5 and 1.5, and the two
directions of a pairing sum to two: 𝑚(ℎ𝑎, ℎ𝑑) + 𝑚(ℎ𝑑, ℎ𝑎) = 2. When either hue is missing the multiplier is one, and the
sum is two too.
Proof. sin is odd, so sin(ℎ𝑎−ℎ𝑑) + sin(ℎ𝑑−ℎ𝑎) = 0 and the sum is 2 + 1
2 ⋅0; and |sin| ≤1 bounds 𝑚 between one half
and three halves.
∎
The lemma is the balance of the chart: what one side gains by hue the other loses. Held in src/rules/elements.ts;
checked by tests/battle.test.ts (hue advantage multiplies damage, and the two directions of a pairing sum to two).
A creature is a species, a level up to 50, experience, vigor, at most 4 known moves, the moves it has been offered and has
no room for, and a variation of 4 small flat bonuses; a party holds up to 6 creatures and storage 60. Knowledge of a
species feeds the reveal for things (sec. 4.8): seen starts at 0.2 and rises to 0.45, captured is 0.5, and mastered, reached at
a creature of level 20, is 1.
Battles. A battle is plain data with its seeded generator inside, and the resolver takes both sides’ actions for a turn and
returns the next battle and the events that happened, without changing the battle it was given. A side is a party of up to
6 creatures with one in play. An action is a move, a scramble when no move has uses left, a switch, a run in a wild battle,
a capture (attunement, in the interface), or a bag item. Actions that are not moves come first; among equals the higher
staged pace goes first, and a tie is one seeded draw. Stats take stages from minus to plus 6. A hit does the damage given
by eq. 11,
𝑏= ⌊𝑝(𝑛+ 9) 𝐴
𝐾⋅36
⌋,
damage = max (1, ⌊𝑏𝑟𝑚⌋)
(11)
where 𝑝 is the move’s power, 𝑛 the user’s level, 𝐴 the user’s staged force or pace, 𝐾 the target’s staged guard, 𝑚 the hue
multiplier (Lemma 5.6) rounded to hundredths and 𝑟 a spread drawn once from 90 to 100 percent, written as a fraction;
the damage never exceeds the target’s remaining vigor. The scramble has power 30, no hue and a recoil of 25 percent of
the damage dealt. A run gains 15 percentage points for each earlier failure.
Definition 5.7 (Battle and resolver).  A battle is a record of plain data: its kind, wild or trainer; the number of the turn
about to be chosen; a phase, one of choose, replace and ended; the sides that owe a switch; an outcome, won, lost, fled
or captured, or none; two sides, each a party with the creature in play, the stat stages of that creature and the failed
attempts to run; the positions that have fought the creature in play; the lens shift a bag item has added; and its generator
as a seed and a count of draws. The resolver is the function choose of src/rules/battle.ts: from a battle, one action
for each side and the project’s species and moves, it returns the next battle and the list of events that happened.
28

## Page 29

Figure 11: The hue wheel with the starter project’s species and region signature hues placed on it. Achromatic species sit
in the center. Note that the species are spread all the way round the wheel.
Proposition 5.8 (The battle is a state machine).  Let 𝐵 be a battle whose phase is not ended, and let (𝐵′, 𝜀) be the
resolver’s result for legal actions. From choose, 𝐵′ is ended with an outcome, or replace with the sides whose creature
fell and the turn advanced by one, or choose with the turn advanced by one. From replace, 𝐵′ is choose with the same
turn. The phase ended has no successor: the resolver refuses it. The result is a function of 𝐵, the actions and the data,
and 𝐵 itself is not changed.
Proof sketch. The resolver builds a working copy of 𝐵 and replays the generator from its seed by the number of draws
already made, so every draw it takes is the next one of the sequence 𝐵 names; it returns a new record carrying the
generator’s new count. The three exits from choose are the three ways the code finishes a turn, and the exit from replace
is the only one it has.
∎
The two layers of the machine are drawn in fig. 12.
In the simulation the battle is one more component of the state. It begins when an encounter or a script asks and the
project has battle data, a creature able to act and a valid opponent; the opponent’s choice is a seeded function of the
battle’s own seed and where it stands, so the same battle always gets the same choice; a replacement the opponent alone
owes is made at once; and a finished battle stays in the state until a confirmation leaves it. Held in src/rules/bat
tle.ts and src/sim/battles.ts. Checked by tests/battle.test.ts, which holds that the same seed and choices
give the same battle event for event, that the input is never changed, and that many seeded random battles between the
starter’s species terminate without reaching an illegal state; and by tests/battles.test.ts for the simulation’s side.
Not shown: that every battle terminates. The test samples seeded battles, and the uses of moves and the recoil of the
scramble make a stalemate unlikely, but no argument is given for all.
Capture. Attuning the lens to a creature in a wild battle comes before moves, so a failed attempt costs the turn. The
odds 𝑃 are a plain function of what is known (eq. 12):
𝜃= 0.5 𝜔+ 0.3 𝛼+ 0.2 𝜙,
𝑃= min (𝑃max, 𝑃min + (𝑃max −𝑃min) 𝜃+ 𝛿)
(12)
29

## Page 30

Figure 12: The battle as a state machine, in two layers. Inside, the resolver’s phases: choose, replace and ended, with
what moves a battle between them. Outside, what the simulation adds: a battle begins from an encounter or a script, the
world stands still while it is on, and a confirmation after it has ended hands the party back. Note that ended is left only
by the confirmation, and never by another turn.
where 𝜔= 1−𝑣/𝑣max is the share of vigor lost (𝑣 is the target’s current vigor and 𝑣max its greatest), 𝛼= 1
2(1+cos(ℎl −ℎc))
is how near the lens hue ℎl, the signature hue of the region the player stands in, is to the creature’s hue ℎc (0.5 when
either is missing), 𝜙 is the species’ knowledge, 𝛿 is the shift of a lens filter, at most 50 percentage points, 𝑃min is 0.05 and
𝑃max is 0.95, by default: no attempt is hopeless and none is certain. The code also reads each of 𝜔, 𝛼 and 𝜙 and the shift
as a share clamped to zero and one, treats a number that is not finite as zero, and rounds the result to hundredths.
Proposition 5.9 (Capture odds).  For every input the odds 𝑃 of (12), as the code computes them, are a multiple of one
hundredth between 𝑃min and 𝑃max. They do not fall as the share of vigor lost grows, as the two hues come nearer, as
the species is better known or as the lens shift grows. One attempt draws one number 𝜉 from the battle’s generator and
succeeds exactly when 𝜉< 𝑃.
Proof. The three weights sum to one and each share is in [0, 1], so 𝜃∈[0, 1] and the lifted value lies between 𝑃min and
𝑃min +(𝑃max −𝑃min)+𝛿; the cap at 𝑃max and then the floor 𝑃min bring it inside, and both are multiples of one hundredth,
so rounding to hundredths keeps it inside. Each share is a non-decreasing function of the quantity named, and minimum,
sum and rounding preserve that.
∎
Held in src/rules/capture.ts; checked by tests/capture.test.ts (odds rise with weakness, accord and familiarity;
they stay within the floor and the ceiling at every end and survive bad numbers; the same seed gives the same outcome).
Not shown: the draw is uniform only if the generator is; the generator’s distribution is not tested, and the odds describe
the draw and not any rate of success a player will see.
Opponents and rest. A challenger is a map entity that battles with its whole party, at one of 3 skills, with randomness
that is a function of the battle, so a recorded session replays exactly. A script’s rest step heals the party and sets the one
rest point a lost battle returns the player to.
Rules as data. The numbers of this section are defaults. A project’s optional rules block sets any of 8 rules, with a
validated range for each: how far the player sees and how far a beacon reaches, the floor, the ceiling and the three weights
30

## Page 31

of the capture odds (which must sum to one), the level cap, the size of the party, the experience curve, the percentage
of its damage a foe’s hit deals and the percentage of the experience a won fight gives. Up to 6 named difficulty presets
change those that are safe to change in the middle of a game, which leaves out the level cap, the party size and the curve,
because they shape a saved party. The rules in force are components of the state, and the chosen preset is a menu change,
so a replay starts with the standard rules and a recording that chose a preset carries its first step as a change of difficulty;
a save keeps it. A game that sets none of this plays as it always did. Held in src/rules/ruleset.ts, whose ranges the
validator and the JSON schema share. Checked by tests/rules.test.ts (that the defaults are the constants of the
files that own them, that a block overrides only what it names, that a value out of range is refused with its path, that a
preset may not change what shapes a saved party, that each rule changes play, and that a game with rules and a game
with a chosen difficulty replay to the digest they recorded). Not shown: that any tuned game is balanced, or that the
capture odds keep their order under a tuned weight, since Proposition 5.9 is stated for the default weights.
5.4 Growth in play
A species may name a form it becomes. A creature is ready to change when it has reached the level that form asks for, if
one is given, and the player is attuned to a region of the creature’s own hue: at least a stated share of that region’s tiles
are at a stated stage or later, where a region counts as of the creature’s hue within 30 degrees. Growth is therefore tied to
exploration, the game’s one subject, and a creature changes because the player has come to know the place it belongs to.
The rule is a pure function in the rules layer, and the simulation asks it at the three moments something that feeds it can
have changed: when a battle is left, because a level may have been gained; in a step in which a tile reached a new stage,
because a region’s attunement may have risen; and when a one-shot deed has been applied, because a finished task, a
capture or a script’s deed can open a whole region, or another map, with no tile near the player reaching a stage. It reads
every region of every map of the game. A creature that is ready is replaced in its place, in the party first and then in
storage, and a creature-changed event is raised; a form that is itself ready changes again in the same pass. A move that a
level or a change of form would teach to a creature that knows its full set is not lost and not dropped: it waits on the
creature as an offer, oldest first, until the player settles it from the party screen by forgetting a known move or letting the
offer go, and that choice is a menu change like any other. The change draws no random number and lives in the party and
storage, so it is the same in every view, in a recording and in a save. The interface says it in the active language through
the box a script’s lines use, but never over one: the line waits in a queue until no box is open, no script is running and no
battle is on.
5.5 Saves
A save turns a state into a versioned plain object and back. The storage layer keeps 4 slots for each project, one of them
the autosave, written every 30 seconds, and refuses to overwrite a save it cannot read. Recordings, which store intents
rather than state, are in sec. 8.3.
6 Three views and their parity
This section establishes the views as functions of the state, the property that only the simulation writes the state, the
three renderers and the camera of the chase view, and the parity property that says they present one world, with exactly
what its test does and does not show.
Definition 6.1 (View).  A frame 𝐹 is a width, a height and red, green, blue and alpha bytes in a buffer shaped like the
browser’s image data. A view is a function 𝑉 that, given a game state 𝐺, a frame and optional presentation options,
writes pixels into the frame: 𝐹′ = 𝑉(𝐺, 𝐹, opts). The options are presentation only: a field of view, a horizon, a mist, the
stage marks. The three views are drawTopDown, drawChase and drawFirstPerson, and they are plain CPU code, the
reference that any faster renderer must match.
Property 6.2 (Only the simulation writes the state).  During the play of a game, between a boot or a load and the next
restart or load, every change to a component of the state is made by code of the simulation layer, called from the step or
from the few operations that the simulation offers (switching a map, beginning or ending a battle, applying a capture or a
growth). A view reads the state and writes only its frame; a layer that listens to events or collects input does not assign
to the state.
31

## Page 32

The property is a property of the whole tree and not of one function, and the types do not enforce it: the render layer
may import the simulation, and the state’s fields are not read-only. It is held by structure and tested by a state that
cannot be written. Held in the layer rule of sec. 3.2, which makes the render, interface, audio, input and settings layers
import the simulation and never the other way, and in the convention that the step is the one caller of the operations
that change the state. Checked by tests/single-writer.test.ts, which draws everything that is drawn from a state
(each view, the prompt, every overlay, the heads-up display, the pulses, the moves between views, the world map, the
battle flat and staged, the pause menu with each of its screens opened and walked, the dialogue box and the pictures of
the reveal workshop) from a read-only view of the state, built from proxies, that throws on a write at any depth, whether
to a field, a typed-array element, a set, an array or a delete. It does so for every shipped game, in each of the three views,
in three states: just begun, played for a while and scattered with exploration, and in a battle. A fixture view that writes
in each of six ways makes the helper throw, so a silent helper cannot pass. The tests that drawing does not change the
game (tests/views.test.ts, tests/chase.test.ts) remain and compare values before and after. Not shown: that
the test draws what it lists and no more, in those three states; a write that only a state it does not build would reach
would not be seen. The exceptions are named and are not violations of the property as stated: the pause menu’s changes
to the party, the bag and the difficulty are menu actions that the simulation applies, and a recording carries them; the
studio’s playtest tools can set a tile or place the player, and are refused while a recording is made; a new game begins in
the view the settings name, set once on the state before the first step; a restart, a load and a boot replace the whole state;
and the presentation empties the event queue once a frame. The views keep derived caches of their own, a memo of the
player’s sight set for the chase view and a memo of the attunement the heads-up display shows, outside the state and
keyed by the map or the field, and they keep what they need to remember (a pulse list, a menu stack, a transition) in
presentation state of their own.
The consequence is the first promise of the paper: a tree to the north from above is the wall ahead on the ground, and no
fact of the world depends on which view is showing (fig. 13).
Figure 13: One scene in the three views, drawn by the real renderers from the same game state at one exploration value.
Each frame is drawn at its shipped size and all are enlarged by the same factor. Note that the road and the signpost
appear in all three: only the camera differs.
The three are named topdown, chase and firstperson, and they are the first entries of a registry whose list, VIEW_ORDER,
orders them from far to near (3 in all). An entry has two halves: the facts that the simulation and the devices need (a
name, a label, how it is steered, its family and nearness, the number a recording stores for it, the number its digest holds,
and the pad button that chooses it), in src/sim/view.ts, and the drawing and the frame size, in src/render/views.ts,
where one call registers both. The player, the playtest, the transition between views, the recorder and the tools ask the
registry and name no view, so a fourth view is one registration, which tests/view-registry.test.ts makes from a test
file and finds in the cycle, the number keys, the recorder and the transition without a change to a shipped file. Nothing in
the simulation depends on which is showing except how the player is steered: from above a press walks to the next tile,
and in the other two the axes are strafe and forward and the turn is free. All three are reached through the same intent,
so no view has behavior of its own (tbl. 8).
Table 8: What each view draws and how it is steered.
Top-down
Chase
First person
Drawn by
drawTopDown
drawChase
drawFirstPerson
32

## Page 33

Top-down
Chase
First person
Camera
follows the player,
whole-pixel origin
behind and above the player, a
function of position and facing
the player’s own eye
Shipped frame
240 by 160
320 by 200
320 by 200
Steered by
tile steps
turn and walk, strafe
turn and walk, strafe
The player
a sprite
one more board, thinned when
near
not drawn
Battle
the flat screen
staged from the chase camera
staged from the player’s eyes
Switching. One step along the order moves one view closer in and wraps from first person to top-down; the key V, a tap
of the gamepad’s view button and a tap of the touch Switch view button all do it. The keys one, two and three choose a
view directly; so does the view button of a pad held with the button the registry gives that view, and so does a hold
of the touch button, which opens a button for each view that a sliding finger can pick. The exported player starts in
the view its address names. Choosing the view already showing does nothing and raises no event. Those keys and V are
reserved, so none can be bound to an action, and every switch raises one view-changed event that carries the view it came
from as well as the one it went to.
6.1 What the views share
Every view takes the color of a tile through one function, so none can disagree about what a tile looks like. The two
properties of sec. 4.9, Property 4.18 and Property 4.19, test this sharing. Every view reads exploration smoothly (sec. 4.6.4),
color through applyReveal() (sec. 4.6), blend between levels of detail (sec. 4.6.1), apply region order, tint, borders and
mist (secs. 4.7, 4.6.2) and, from the Metallic stage, the view’s highlight (sec. 4.6.3). All are plain CPU code and are the
reference: the decision log allows a faster renderer only if it matches them within a stated tolerance (sec. 11).
6.2 The three views
The top-down view draws 16 pixels to a tile; a shipped frame is 240 by 160 pixels. The camera follows the player but
stops at the map’s edges and keeps its origin on a whole pixel so the world does not shimmer.
The first-person view is a grid raycaster. One ray for each screen column finds the wall after crossing at most 64 cells, and
each ground pixel is traced back to the tile it lands on. The camera plane has a half-length of 0.66, which comfort settings
may widen or narrow between 50 and 100 degrees of horizontal field of view. Walls stand at their height, every low fence
a ray crosses is drawn as a strip, the farthest first, and above the horizon a pixel is the region’s sky or a ceiling over a
roofed tile. Entities are boards stood on the ground, clipped against each column’s wall depth and, behind a low fence,
against the depth of the strips, so that a fence covers the feet of a person and not the head. A door that opens is one such
entity: a leaf across its tile that narrows to a sliver at its hinge as it swings, with whether it is open held in the state and
how far it has swung held by the views alone. A shipped frame is 320 by 200 pixels, and a game may set the frame of
each view in its presentation block. The camera turns, and looks up and down without tilting: the rays stay level, so the
geometry is a grid, and looking moves the horizon by the tangent of the angle times the frame’s height, within a limit,
with everything drawn from the horizon (the ground, the walls at their heights, the strips of the low fences, the boards
and the stage pulse) moving with it. What blocks the view is the same at any angle, and the angle is view state, as the
walk cycle is: the step adds the intent’s pitch to the player’s and nothing in the simulation reads it, so no recording, save
or digest holds it. A fixed horizon keeps the horizon still. The walk of one ray over that grid is drawn in fig. 14.
The chase view is the same raycaster drawn from another eye. A function draws the world from an eye, a position, a
facing and a height above the ground; the first-person view is that function with the player’s own eye, and the chase view
is it with the camera’s eye and the player’s figure added. At the player’s own eye height every operand is the one first
person always used, so first person is the picture it always was, and its golden frames hold that.
The camera sits 2.2 tiles behind the player and 0.9 tiles above the ground, on a boom that a wall or a blocking entity
shortens, and tips the horizon down a little so the player stands in the lower middle of the picture. The player is one more
board, whole from 1.6 tiles out, thinned between 1 tile and that distance, and not drawn closer. The camera is a pure
function of the player’s position and facing, with no state of its own, so a replay and a live game draw the same picture.
The boom is the clearance along the line behind the player, found exactly over the grid and eased by a fan of neighboring
33

## Page 34

Figure 14: The raycaster’s grid traversal. Left, in plan: a ray leaves the eye and crosses cells, each step going to the
nearer of the next vertical and horizontal cell edge; it passes two low fences, which it records, and ends at a wall. Right,
in elevation along the ray: the low fences are drawn as strips from the farthest to the nearest over the wall behind them,
because the eye is above them. Note that the search stops at the step limit even if it meets no wall.
lines so that a wall swinging across it as the player turns is met gradually. With the boom shortened to nothing the
frame is first person’s, except for the entities that the chase view cuts to the player’s sight set, and a test draws both and
compares.
What belongs to the eye is the wall search, the ground and ceiling, the boards and the haze. What stays the player’s,
because it is a fact about where the player stands, is the sky and everything about exploration and sight: an entity is
drawn only inside the player’s sight set, out to 24 tiles. A shipped frame is the size of a first-person frame.
Definition 6.3 (Chase camera).  Let (𝑥, 𝑦, 𝜑) be the player’s position and facing. The chase camera is the function
chaseCamera of the player’s pose, the map, the blocking things in the player’s sight set, two presentation preferences
(reduced motion and a fixed horizon) and the frame height. It returns an eye at (𝑥, 𝑦) −𝛽(cos 𝜑, sin 𝜑) looking along 𝜑,
at a height that runs from the player’s own eye height at 𝛽= 0 to the camera height at full boom; a tilt that runs from
none to the chase pitch over the same range, unless a preference holds both fixed; and a share of the player’s figure to
draw, zero at the hide distance and one from the show distance out. The boom 𝛽 is the least of the full boom and the
eased clearance of the line behind the player, less a margin and not below zero, where the eased clearance is the least, over
a fan of lines either side of the straight one, of the clearance of that line plus an allowance for each radian it lies from the
straight line.
Proposition 6.4 (The camera is a function and stays out of walls).  The camera depends on nothing but the arguments
of Definition 6.3: the same pose in the same map gives the same camera whatever came before. The boom satisfies
0 ≤𝛽≤𝐵 with 𝐵 the full boom, and 𝛽 never exceeds the larger of zero and the clearance of the straight line behind the
player less the margin, so the eye lies before the first tile on that line that stops it, or at the player when the clearance is
smaller than the margin: a wall of any height, a solid tile, ground at another level, the edge of the map, or a blocking
thing in the sight set. With the boom shortened to nothing the eye is the player’s own and the frame is first person’s.
Proof sketch. The fan contains the straight line with no allowance, so the eased clearance is at most the clearance of the
straight line, and the boom is that less the margin, clipped at zero and at 𝐵. The eye height, tilt and figure share are
functions of 𝛽 and the two preferences. Nothing is stored between calls.
∎
The camera and its two neighbors are drawn together in fig. 15.
34

## Page 35

Figure 15: The three cameras in plan and in elevation, for one player and one wall. Left, in plan: the top-down camera
sits above the player and looks straight down; the chase camera sits on a boom behind the player, which a wall shortens;
the first-person eye is the player’s own. Right, in elevation: the same player, the wall, and the three heights of eye, with
the field of view that each sees. Note that the boom stops short of the wall by the margin and that the wall hides what is
behind it from both ground cameras.
Held in src/render/chase.ts (chaseCamera, boomClearance, eased). Checked by tests/chase.test.ts: the
camera is a function of the player alone; over random states it never enters a wall, never leaves the map and is only pulled
in by something; it eases as the player turns; and a camera at the player is the first-person view byte for byte, bar the
figure that is not drawn. Not shown: the random states are the starter’s, generated worlds and random worlds with
heights; and the equality with first person is for the picture, and holds except for the entities the chase view cuts to the
player’s sight set.
A battle is the same battle in every view; from the ground views it is staged where the player stands, reading the state
and changing none of it.
6.3 Parity
The guarantee that the views never disagree about the world is held by a separate module that draws nothing. For a state
it says what each view should show. For the top-down view it lists the tiles whose area meets the frame and the entities
on them. For the first-person view it works from the same rays and lists, for each column, the wall tile it ends on, the
floor tiles the ground pixels land on, and the entities whose board has a column nearer than the wall, each with its reveal
stage. For the chase view it gives the same description from the chase eye, with the entities cut to the player’s sight set.
The module does not read which view is active and shares no drawing code with the views, only the geometry, and a test
keeps the constants it mirrors equal to the views’ own.
Property 6.5 (The views show one world).  Let 𝑆𝑣(𝐺) be the description of what view 𝑣 should show for state 𝐺,
computed by the module src/render/visible.ts, and let Γ be the states of the parity test. For every 𝐺∈Γ: (i)
what first person shows lies in the sight set of the player’s tile; (ii) every entity the chase view shows, from the eye of
Definition 6.3, lies in that set, while the walls and floors it shows may lie outside it; (iii) whatever the views list has one
reveal stage, which the real pixels of every frame agree with; (iv) first person and the chase view show nothing that a large
enough top-down frame leaves out; and (v) collision, targeting and the digest do not depend on the view: a neighboring
35

## Page 36

tile can be walked onto from above exactly when it can on the ground, the target is the same in every view, and three
presses of the switch leave the digest as it was apart from three view-changed events.
The parity test holds the real frames to that description. It runs over seeded random states of the starter project and of
generated worlds, 7 worlds with 150 states each, with mixed exploration, and asserts a floor of 1000 states visited, so Γ
has at least that many members. It also asserts that the states produced floors, walls, entities and both gray and colored
tiles in large numbers, so a pass cannot hide an empty run.
It is a property and not a proposition, for three reasons. The quantifier ranges over every state of every project, and Γ is
a sample of the starter and a few generated worlds. The description and the views share the geometry they are meant to
check: the grid traversal, the camera plane and the boom (Proposition 6.4) are the same code or mirrored constants, so a
wrong geometry would be wrong in both and pass. And parity is about pictures, which the golden frames, not this test,
pin (sec. 8). Held in src/render/visible.ts and the three views. Checked by tests/parity.test.ts and, for the
digest, tests/triple-view.test.ts: a recorded walk in chase and in first person reaches the same simulation digest
apart from the view bits, and the digest tells the three views apart by exactly that bit. Not shown: anything about
projects other than the ones drawn, and anything the shared geometry gets wrong in both places.
7 The studio
This section establishes how the studio edits a project without owning one. The studio is a shell around one open project.
It names no game: the page address picks a game among the folders under games/, a picker in the header lists them, and
the default is the one setting at the repository root. A game is a project, and the studio is a set of 11 workshops around a
live playtest that updates as the project is edited, with a guide card beside them that leads a new creator through a first
route. A panel in the game list makes a new game from a skeleton or a fork, writing the folder only when its project
validates.
7.1 Workshops
A workshop is a value with an identifier, a title, a status of live or planned, and a function that mounts it into a page and
returns the function that takes it out again. The registry is one list, and each of its 11 entries is live (tbl. 9); a workshop
that is planned is one line that mounts a placeholder naming the backlog entry that builds it.
Table 9: The workshops.
Workshop
Edits
Playtest
nothing: it runs the open project
Maps
tiles, collision, regions, encounter zones, the start, and the heights of walls and
ground; a map’s terrain can be replaced from a seeded generator as one undo step
Regions and reveal
regions (hue, color order, mist tint, sky) and the reveal tuning
Creatures
species, and each species’ sprite: its front and back, two frames each, and the image’s
provenance fields
Moves
moves and their effects
Dialogue and events
flags, tasks with their hints, events and entity scripts, in an editor and as a graph of
the names each sets and reads
Encounters
encounter tables
Art
tile art and its provenance records
Sound
a region’s music as data: its notes as text, a piano roll, the cues, and a render to a
WAV file
Rules and Look
the rules block, the difficulty presets and the presentation block
Export
nothing: it asks the local server to check the game, size its export and write it
Every workshop that edits keeps its edits in a headless model and its page in a separate file, so tests drive every edit in
Node.
36

## Page 37

7.2 The store and the command stack
The store holds the open project value, its map files, art and validation problems, and an unsaved-changes flag. An update
takes the current value and returns the next, and revalidates. A project that fails validation still opens, its problems are
listed in the header, and the playtest shows a message instead of a game.
Definition 7.1 (Command and stack).  A command is a label and a pair of pure functions, apply and revert, each
taking the target value and returning the next; the target is the project, one map file, one art image or one provenance
record. A stack runs commands on the store, groups several into one undo step, keeps at most 200 steps, drops the oldest
first, clears the redo history when a new command runs, and forgets everything when another project is opened.
Property 7.2 (Undo restores).  For commands (Definition 7.1) whose revert inverts apply, running any sequence of
commands, grouped or not, and then undoing every step restores the start value exactly, and redoing every step restores
the end.
Held in src/studio/commands.ts. Checked by tests/commands.test.ts, which runs random commands and
compares the start and end values, and which tests the builders (set, insert, remove) that make the commands the
workshops use. Not shown: the stack does not check that a command’s revert inverts its apply, so a hand-written
command that does not would break Property 7.2 without failing anything in the stack itself; the property is for the
builders and the tested commands.
7.3 Validation and the playtest
A validation panel lists errors, which stop a game from booting, and warnings, which do not: a species no one can meet, a
map no warp reaches, touching regions whose hues are too close under common color-vision deficiencies (sec. 4.8), text a
declared language lacks, and what the story doctor finds. Every problem and every warning carries a code of the form
area and rule, one sentence on how to fix it and the document that describes the part; the two lists of areas and of kinds
are closed, and a test holds each kind to a remedy and a link that resolves. Each row of the panel is a button that opens
the workshop at the field its path names.
The doctor answers whether a game can be finished without playing it. It grows to a fixed point what a player could ever
reach: the tiles walkable from the start, with one-way drops and blocking things, the warps and warp steps, the scripts
that can run, the flags, counters and items they can change, the tasks that can be done and the beacons that can be lit.
Each round only adds. It returns an order that lights every beacon and finishes every task, or each task, event, beacon
and map that can never happen, with what is missing named, and the same findings mark the Story workshop’s graph.
The doctor over-reads the player: a task, event, beacon or map that it calls unreachable cannot happen in any play of the
game, while one that it calls reachable may still need a fight or a puzzle it does not judge. Held in src/studio/doctor.
ts, which frontier doctor prints and which exits non-zero when something can never happen. Checked by tests/do
ctor.test.ts, which takes a key out of a shipped game’s giver and requires the doctor to name what that locks, and by
the recordings, which show that every shipped game is won. Not shown: that a game is easy or balanced, or that every
condition the doctor reads as satisfiable is satisfiable together with the others; a clean report says that no blocker was
found.
The playtest owns the canvas, the loop, input, a reveal inspector, the pause menu, saves and sound. Its pause menu
holds the party, bag, index, journal, storage and settings screens that the exported player has (sec. 10.2); its world map
and Save entries are notes, because the playtest saves itself and keeps no list of saves. The playtest’s session is kept, so
switching workshops and back shows the same game; a new project value boots a new game that keeps the player’s place
when it can. Its tools add overlays, a time scale, a second view of the same game beside the first in any of the three,
recording and story and battle tools; because they change the game in ways a recording could not repeat, they are refused
while one is recording.
7.4 Agents as authors
A command-line tool does without a browser what the studio does with one: it validates a project exactly as booting
does, renders a frame of any of the three views to an image, replays a recording to its digest, films a recording as an
animated picture and a strip of stills, runs the doctor, and makes, exports and packages a game. Every command can
print one JSON object, and every problem exits non-zero with all problems listed. The same tool lists the games, reports
which features of the format a game uses, makes a game from a skeleton or forks one, plays a whole game from the plan
37

## Page 38

the game supplies and records it (sec. 8.3), and builds the public site (sec. 10.5). An agent can therefore author a game
with the same checks a person has.
8 Determinism and verification
This section establishes what evidence backs the claims of the earlier sections, and how strong each piece is. It states
determinism as a proposition with a proof sketch and a list of what would break it, defines the two digests and the
recording, and then describes the stored evidence, the independent descriptions and the gate that runs them. The evidence
forms a pyramid (fig. 16): cheap checks at its base that run on every change, and expensive stored artifacts above it that
pin the look and the behavior. A claim is only as strong as the layer that backs it, and the sections above say which layer
that is.
Figure 16: The verification pyramid, with the counts read from disk. At the base, the checks that run on every change;
above them the stored artifacts that pin the look and the behavior; at the top, what the evidence does not cover. Note
that each layer is stronger on one kind of claim and silent on others, and that benchmarks are outside the gate.
8.1 A seeded, stepped simulation
Proposition 8.1 (Determinism).  Let Π be a valid project with its map files (Definition 3.5), let 𝑎1, … , 𝑎𝑛 be intents,
and let every step advance by the same Δ𝑡. Let 𝐺0 be the game that newGame builds from Π and 𝐺𝑖= step(𝐺𝑖−1, 𝑎𝑖, Δ𝑡).
On every implementation of JavaScript that gives addition, subtraction, multiplication, division, square root and rounding
the results the language fixes, the states 𝐺1, … , 𝐺𝑛, and so the digests 𝐷(𝐺𝑖) of Definition 8.2, are the same on every run,
whatever views are drawn between the steps and however the calls are scheduled.
Proof sketch. By induction on 𝑖. The step reads only the state, the intent, the duration and constants of the source
(Definition 5.3). Every random choice comes from a generator carried in the state, the encounter generator and the battle
generator, each a seeded function of plain data; the seed of the encounter generator is a hash of the project identifier, a
starting creature’s variation is seeded by its place in the list, and a battle’s seed is drawn from the encounter generator.
The source of the step, the world, the rules, the reveal and the content layers names no clock and no unseeded random
38

## Page 39

function, and the layers that decide what happens, core, sim, world and rules, call no function that the language leaves
to the engine: their sine, cosine, arctangent and length are those of src/core/trig.ts, built from the operations the
language fixes. The state is plain data, including the progress of the story (Definition 5.5), so a copy of it at any moment
is the same state, and the resolver of a battle is a function of the battle and its generator (Proposition 5.8), as is a capture
attempt (Proposition 5.9). A view that only reads does not change it (Property 6.2). So 𝐺𝑖 is a function of 𝐺𝑖−1, 𝑎𝑖 and
Δ𝑡, and 𝐺0 is a function of Π.
∎
The proof is a sketch because four of its premises are checked and not proved. That no clock and no unseeded random
function is named is a search of the source, which finds none in the layers the step reaches; no gate check enforces it. That
a view does not write the state is the property above. That no function the language leaves to the engine is called is a
check of the source, described below. And that an engine rounds the operations the language fixes as the language says is
assumed: one Node version has run every recording. Held in src/core/rng.ts (the generator, mulberry32), src/core
/trig.ts, src/sim/replay.ts and the step. Checked by tests/replay.test.ts: two replays give equal digests at
every 100th step, a replayed checkpoint matches a live session stepped by hand, and a changed step is caught by a stored
digest; by the whole-game recordings below; and by tests/determinism.test.ts, which states the error of each of the
four functions of trig.ts against the engine’s own and checks it on random angles, fails on any call of a Math function
outside a short list of exact ones, or of a power whose exponent is not a whole-number literal, in the four layers, and
replays every whole-game recording of every game with the engine’s own functions swapped for ones that are wrong in the
ninth digit, requiring each to reach its stored digest. The swap shows that no digest of a recording of format 4 depends on
the built-in functions, and every whole-game recording of every game is of that format; it is not a second engine. The
source check covers four layers, and the step also reaches two small functions of the reveal layer and the checks of the
content layer, which a search made for this paper finds free of such calls and which nothing holds.
What would break it, and what notices:
• A clock or an unseeded random function in the step. Nothing in the gate looks for one; a recording fails on
the run that uses it.
• Iteration whose order is not fixed. The digest sorts the lit beacons and the keys of the story; a new unordered
structure in the state would not be sorted by anything but a review, and a recording would notice only if the order
changed.
• A view or a presentation that writes the state (Property 6.2). A test draws every view and screen from a
state that throws on any write, and notices it.
• A function the language leaves to the engine, called in the step. Math.sin, Math.cos, Math.atan2 and
Math.hypot are allowed to differ in the last bit between engines, and a digest hashes the bits of the player’s position.
A new call of one in core, sim, world or rules fails the test of the source above; a call in a view does not, because
a view’s picture is not compared across engines to the last bit, which means that the stored frame digests may differ
on another engine.
• An engine that rounds a fixed operation differently. Nothing checks that: every recording in the repository
was made and replayed on one Node version, and no second engine has replayed one. A recording of format one or
two was made with the engine’s own functions and the shorter digest, replays with them (withBuiltinMath), and
carries no promise for another engine.
• A change to the step. It changes digests on purpose or by accident, and the recordings fail until they are
regenerated, which is how an accident is found.
The step takes its time as an argument, and every caller advances it by the same fixed amount (60 steps per second).
Every random choice comes from a seeded generator, mulberry32 in src/core/rng.ts, whose state is part of the game
state; a battle carries its seed and the number of draws it has made, and the encounter generator starts from a hash of the
project identifier. Text is translated only when shown.
8.2 Two kinds of digest
Definition 8.2 (State digest and frame digest).  The state digest 𝐷(𝐺) is a hash in the style of FNV, computed in
two lanes over the bytes of these parts in this order: the player’s position and facing, the clock and the view bit; the
exploration field; the lit beacons, sorted; the encounter generator, when the project has tables or it has moved; the pending
deeds, when there are any; the story, once it has moved off its start; the other maps, once one has changed or the player
stands on another; the battle, while one is on; from format 4 on, the party, the storage, the book of what is known of each
species and the rest point, in an order that does not depend on how their keys were written; what a script’s fade and
39

## Page 40

look-at left, while something is staged; and, from format 4 on, the difficulty, when one is chosen. It is not cryptographic.
The frame digest of a frame is a cryptographic hash over its size and bytes.
The state digest compares simulation states and covers a stated subset of the state, so equal digests are necessary and not
sufficient for equal states: the party, the storage, the book of knowledge and the rest point are inside it for a recording of
format 4, so a change in battles or growth that moves only them is seen, but presentation state (the camera’s pitch, how
far a door has swung) is outside it by design; from format 4 the digest also holds which doors of the map being played
stand open. The parts that are joined only when present are what keeps a game that never uses them digesting as it
always did, and a recording of an older format digests without the parts that format 4 added. The frame digest, a SHA-256
of the size and the bytes, compares pictures. Held in src/sim/replay.ts, src/sim/script.ts (storyDigest) and src
/sim/worldsave.ts (worldDigest). Checked by the test that the digest sees the player, the view, the field and the lit
beacons (tests/replay.test.ts) and the tests of the other joined parts. Not shown: that the digest sees every part
that matters; that is why the digest is paired with the golden frames and the playthroughs, which look at other things.
8.3 Recordings
Definition 8.3 (Recording).  A recording is a record of the project identifier; the seed of a generated world or the name
of the start map of an authored one; the intents in run-length form, each run a count and the fields of an intent, among
them a change made in the pause menu, expanded to exactly one intent per step; the format version, currently 4; and the
state digest after the last step.
Algorithm 8.4 (Replaying a recording).  Given a project and a recording:
1. Refuse a recording (Definition 8.3) that is not well formed: a format other than the current or the oldest that still
replays, a run with the wrong number of fields or a field out of its range, or a battle or view choice that no code
stands for.
2. Refuse a recording made in another project, with another world seed, or from another start map.
3. Build the game from the project and its map files.
4. For each run and each of its steps, step the game by the fixed duration with the run’s intent; after every 100th step,
record the state digest as a checkpoint.
5. Return the final digest and the checkpoints; the caller compares them with the stored ones.
The loop of recording, replaying and comparing is drawn in fig. 17.
Corollary 8.5 (A replay reproduces a recording).  On the engine that made it, replaying a recording of a valid project
reproduces the stored digest, and the digest at every 100th step that a replay reports is the same on every replay. A
recording that does not fit its project or its format is refused with a sentence.
Proof. By Proposition 8.1 the states of two replays of the same intents are equal step for step, so are their digests; the
recording’s own digest was taken from the game that made it, with the intents that Algorithm 8.4 feeds back.
∎
The tests require that the committed recordings replay to their stored digests, that two replays and a live game stepped
by hand agree at every checkpoint, and that a recording that does not fit its project or format is refused (tests/replay.
test.ts). The view toggle of format 4 cycles the three views; the older formats still replay: format one with the toggle as
the old flip between top-down and first person, and formats one and two with the engine’s own functions and the shorter
digest. A deliberate change to the simulation makes the recordings fail, and a tool re-stamps their digests while keeping
their inputs. Not shown: that a recording says anything about play that it does not contain: it carries the changes the
pause menu makes to the party, the bag and the difficulty, but it omits the playtest’s tools and the camera’s pitch, which
is view state, and one made with a turn speed other than the default stores the scaled turns.
A recording of a whole game is made differently. A scripted player plays a game from a plan that the game supplies, a list
of goals such as talking to a person, beating a challenger, resting and walking to a tile, and it can play in any of the three
views; a test plays a small plan in each and requires the recording to replay to its digest in the view it was made in. The
repository holds 12 such recordings, one in each of the three views for each of its 4 games (4 from above, 4 in the chase
view and 4 on the ground). The gate’s check of a game replays every recording of it and plays the plan again to require
the stored recordings byte for byte, so a rule change that makes the recorded choices stop winning fails there and the
recordings are regenerated, not re-stamped. What a whole-game recording shows is that the scripted player plays the
40

## Page 41

Figure 17: The replay loop. A live game is recorded, as a file of the project identifier, the seed or start map, the run-length
intents and a digest; the file is replayed against the project to a digest and checkpoints; and the two digests are compared.
Note that a mismatch is placed by the checkpoint it first appears at, and that a deliberate change to the step is answered
by regenerating, not by re-stamping, the whole-game recordings.
game from its start to its ending and replays exactly; it does not show that the game is balanced, and the starter’s plan
loses many of its battles on the way (sec. 11.2).
8.4 Golden frames and the reveal table
Stored frames catch what property tests cannot: a wall in the wrong place, a changed texture, a moved curve. There are
60 golden scenes: every combination of a view, one of 5 exploration levels spread across the stages, and one of 3 places on
the starter’s road, with 3 further chase scenes for its boom, its framing of a person and its held horizon, and 4 small fixed
worlds, each drawn in every view (12 scenes), for what a uniform field never shows: a ragged edge between known and
unknown ground, two regions with a color order and a tinted mist side by side, wall heights and ground levels with a
person behind a low fence, and the stage marks switched on. The ground views are drawn at 160 by 100 and the clock is
fixed at 12.5 hours; each scene is set by explicit inputs, so nothing depends on how sight or the simulation behaves. The
test compares each frame digest with the stored one and the stored image with it. The scenes of the grid use a uniform
field and the default drawing options, and the fixed worlds carry what they do not; no golden frame shows the heads-up
display, a battle, a view tipped up or down, a door standing open or a script’s fade (sec. 11.1).
The reveal has its own stored table: reveal() at 101 points, the sight cap, and applyReveal on 256 fixed combinations
of color, level, hue, highlight and extra mist. The test requires the code to match it, and that nudging any one constant of
the default tuning breaks the match.
8.5 Independent descriptions
Some tests hold the code to something it does not share with itself. The parity test (sec. 6.3) holds every view to a
description that draws nothing. The render-reference test keeps the slow, obvious code that the fast paths replaced and
requires the real code to give the same results on random inputs and the same bytes for whole frames. The layer test
holds the gate’s reader of imports to the imports that TypeScript’s own pre-processor finds in every file of the source and
41

## Page 42

the tests, and the determinism test holds the step to the engine’s own functions made slightly wrong. The reveal also
checks itself: for each invariant a test supplies a tuning that breaks it and requires a sentence that names it.
8.6 The gate and local continuous integration
One command runs the gate, 17 checks, and prints one line for each: the toolchain files, the index of the tests, the layer
rule, the provenance of assets and of each game’s art, the backlog, the project schema, the string tables, the manuscripts,
the links between documents, the generated API reference, the skeletons, every game, the test suite, the static build, the
export and the type check. The checks that do not depend on each other run at the same time, the slow ones each in
a process of its own, and the lines come out in a fixed order. The check of the games runs the command-line test on
each folder under games/, and the export check exports every game and every skeleton twice and requires the two to be
identical and to hold no studio code. A check that cannot run prints a skip, and a skip is never a pass. The suite declares
1675 tests in 143 files, a static count of declarations; the runner’s count is higher.
Continuous integration is local, a recorded decision. A second command exports the committed tree of one revision into a
temporary folder, runs the gate there and prints a verdict bound to that commit and tree, refusing a skip; a push hook
runs it for each ref pushed. The manuscripts are inside the same discipline: a typed number, an unknown token, an
uncited entry or an undrawn figure fails the gate, and a separate command reports whether a rendered PDF is older than
its sources.
9 Performance
This section establishes what a frame costs against a budget, how that was measured, and where the budget is missed.
Every pixel of the three views passes through applyReveal, so the cost of a frame is the cost of the CPU renderer.
9.1 Budget and method
The budget is a design target, not a derived limit: a frame may cost 8 milliseconds at a shipped size, about half of the
16.7 milliseconds of one step at 60 steps per second, which leaves the rest for the step, the interface and the upload. A
frame twice as wide and tall has four times the pixels, so its budget is 32 milliseconds. The benchmark fails when the
median frame exceeds its budget by a factor of 1.5, which is 12 milliseconds at the shipped size and 48 at double. The
scene is the starter project at its spawn point with every tile fully explored; each case draws 20 frames to warm up, then
times 100 and reports the median. The benchmark is not part of the gate, because timing depends on the machine.
Definition 9.1 (Budget and verdict).  At a shipped frame size the budget is 𝑏= 8 milliseconds, and 4𝑏 at twice the
width and height. A case meets its budget when the median of its timed frames is at most the budget; the benchmark
fails a case when the median exceeds 𝜙𝑏 with 𝜙= 1.5.
The definition separates two statements that are easy to run together: a case can miss its budget and still not fail the
benchmark, and the verdict of the benchmark, which the gate does not run, says nothing about a scene the benchmark
does not contain. Held in tools/bench.mjs. Not shown: the budget is a design target, not a derived limit, and the
factor is a tolerance for the machine, not a measured spread.
9.2 Measured
Frame times on Apple M4 Pro, darwin 27.2.0 with Node v26.13.1, measured on 2026-11-25, are in tbl. 10; the chase view
draws at the first-person size and has its budget. Each cell is the lowest and highest of the medians of 3 consecutive
runs of the benchmark. tools/manuscripts/measure.mjs records them in a data file that the paper’s tokens read, and
nothing is timed while the paper is built. The range shows run-to-run spread on one machine, with one Node version; it is
not a confidence interval, and the times are those of drawing a frame, with no step, interface or upload.
42

## Page 43

Table 10: Median milliseconds per frame. The third column is the benchmark’s fully explored scene; the fourth is the
same scene with exploration rising from none at one edge of the map to full at the other.
View
Frame
Full exploration, ms
Gradient, ms
Budget, ms
top-down
240 by 160
3.3 to 3.4
9.4 to 9.4
8
first person
320 by 200
4.8 to 4.9
10.1 to 10.2
8
chase
320 by 200
5.0 to 5.0
10.6 to 10.6
8
top-down, double
twice each side
16.9 to 17.0
not measured
32
first person, double
twice each side
18.3 to 18.4
not measured
32
chase, double
twice each side
18.9 to 19.0
not measured
32
Every case meets its budget, in the sense of Definition 9.1, on the fully explored scene, at the shipped sizes and at twice
that. That scene is the cheapest field the views meet: with every tile at one value the mist is exactly zero, every tile
is at a whole level of detail so nothing blends, and no pixel samples the field; the marks and pulses are off. A field in
which exploration varies engages mist, blending and smoothing at once, and the gradient column shows the result: at the
shipped sizes all three views are over the budget of 8 milliseconds and under the line of 12 at which the benchmark would
fail. Real play in partly explored ground can therefore exceed the budget while the benchmark passes. The benchmark
has no such case, so the gradient measurement is this paper’s and not part of the gate, and it was not taken at double size
(sec. 11.1). The consequence for the design is that the CPU reference is within budget on the cheapest scene and over it
on a ragged one, and a faster renderer would have to match it (sec. 11.2).
10 Export, packaging and the public site
This section establishes what leaves the studio, why none of the studio does, and how each form is checked. A game made
in the studio ships without the studio. The decision log records a static web export first: a folder of plain files that any
web server can host and that plays offline once loaded. No browser engine is bundled. Three things are built from the
same export: the folder itself, a desktop folder that opens by double-click, and a public site that lists every game and
plays each from a link (fig. 18).
10.1 Export
Exporting is done from the command line, and from the studio’s Export workshop, which asks the studio’s local server
for the same checks and the same export and shows the answer (sec. 7.1); a studio with no such server behind it, as the
public site’s, says so in one sentence, and nothing in the workshop builds a byte of an export. The exporter writes the
page an exported game runs and only the engine modules reachable from the player’s entry point, found by following the
imports of the type-stripped code. Because the player layer may not import the studio or the app (sec. 3.2), nothing from
either can be reached: the layer rule is what keeps the studio out of a shipped game. The project file is copied byte for
byte, with the folders the game needs: maps, art, string tables and any other folder the project names. Recordings stay
behind, as does the game’s own build folder. The license and notice of the repository travel with every export and are
named in its credits. Nothing records a time and the walks are sorted, so two exports of the same project are byte for
byte identical, which the gate checks for every game and every skeleton by exporting each twice.
Definition 10.1 (Export).  The export of a project is a folder of plain files: the page the player runs, the modules of
src/ that are reachable from the player’s entry point by following imports of the type-stripped code, the project file
copied byte for byte, the folders the project names (maps, art, string tables), the license and notice, and the credits
written from the provenance records. Recordings and the game’s own build folder stay behind. The files are written sorted
and no time is recorded.
Proposition 10.2 (The studio is not in an export).  The set of source files an export writes is the import closure of src
/player/main.ts, and it holds no file of the layers studio and app, nor of engine. Two exports of the same project are
byte for byte identical.
Proof sketch. By Definition 3.1 the layer of the entry point, player, may not import studio or app. The layers it may
import are those of its row of the table, and none of them may import studio, app or engine: the only layer that lists
studio is app, and no layer lists app or engine (Proposition 3.2). A chain of imports from the entry would have to pass
43

## Page 44

through a layer that may import one of them, and there is none. Determinism of the output is the sorted walk and the
absence of any time.
∎
The first half holds of the files the gate’s reader sees (Proposition 3.4); the exporter follows imports with that same reader,
and it stops with a sentence on any import it cannot resolve. Held in tools/export.mjs. Checked by the gate’s
export check, which exports every game and every skeleton twice and requires the two to be identical and to hold no
studio code, and by tests/export.test.ts. Not shown: that an export plays in a real browser (sec. 11.1).
Figure 18: What a game export, a desktop folder and the public site contain. Left, an export: the page, the modules of
the layers the player reaches, the project and its folders, the license and the credits, and no studio. Middle, a desktop
folder made from an export: one page, the credits, three launchers and a small server. Right, the public site: a landing
page, each game’s export under its own path, the studio built statically with its own copy of the games, and the license.
Note that no export carries any of the studio, and that the site is the only one of the three that holds the studio, built as
a separate page.
10.2 The exported player
The player of an export (Definition 10.1) runs the fixed-step loop with the same three views, battles, dialogue and stage
pulses as the studio’s playtest, and starts in the view its address names or its own settings name. Keyboard, pointer look,
gamepad and touch are merged into one intent, and the browser’s reduced-motion preference is honored. It carries the
playtest’s interface and none of its tools: the heads-up display, the interaction prompt, the party, bag, index, journal and
storage screens, saved games and the settings are all there, and the workshops, the overlays, the recorder and the reveal
inspector are not. Everything it imports ships in every exported game, so what it carries is measured and stated in the
export document, and a change to it changes that size.
A failure is shown in the page and not left as a blank screen. A project that does not boot reports its problems, and a file
of the game that does not arrive, which leaves none of the game’s own code running to say so, is caught by a small guard
in the page that tells the player to check the connection and reload; this matters on a host that is still spreading a fresh
publish.
It is made to be played from a phone by link alone. The page forbids zoom and scrolling, so a drag belongs to the game;
the canvas is scaled by a whole number of device pixels per game pixel, so every game pixel stays square; and on a touch
44

## Page 45

screen the whole stage is the touch surface, the left half steering and the right half looking. Buttons for confirming, going
back, opening the menu and switching view sit over the canvas and answer any pointer, a finger, a pen or a mouse on a
touch-screen laptop; the steering and looking zones answer touches only. The game waits behind a start card for a first
tap or key, so that the first gesture is never lost to a browser that wants one before it will lock the pointer, and it waits
again, with the same card, when its page was hidden. Those decisions are in one module that runs in Node.
Tab or P, a gamepad’s start button, or the touch menu button opens a pause menu with the party, the bag, the index, the
journal of tasks, the storage screen, the Save screen, Settings and Resume. The party screen settles a move a creature has
been offered while knowing four, by forgetting one or skipping the offer, and the storage screen withdraws and deposits;
each change is one menu action that the simulation applies, and a recording can carry it (sec. 8.3). Settings holds the view
the game starts in, the comfort values, the stage marks, high contrast, the interaction prompt and the ground display, the
first-minute hints, the key list with a way to rebind a key, the difficulty when the project has presets, the language when
it has more than one, and the volume and mute. The choices take effect at once and are kept in the browser’s storage
under a key of the game’s own, from the shared settings layer (sec. 3.2), so two games on one origin do not share them
and the studio’s settings are not touched. A touch screen or a pad can choose a view directly: a hold of the switch button
on a touch screen opens a button for each view, and on a pad the view button held with a bumper or the right trigger
chooses one, which the view registry gives each view (sec. 6). When the browser has Web Audio the game has sound,
which follows the reveal (sec. 4.8) and starts on the first gesture; without it the game plays in silence and says so once.
A game played from a link keeps one saved game of its own. The start card offers to continue it or to start over, and
starting over asks twice before it erases anything. The game autosaves while it is played and when its page is hidden,
never before the player has chosen on the card, and the Save screen saves at once or clears the save, again asking twice,
after which the autosave stays off until the player saves. The saves live under a prefix of the player’s own, apart from the
studio’s saves of the same game. A save the player cannot use, from a newer format or a damaged file or another version
of the game, is named on the card and is replaced only by an explicit choice. The first minute teaches itself with 4 hints,
each shown once, in the terms of the device used last, and shown again from Settings.
Everything the player draws as pixels is also said as text. A live region of the page receives, a line at a time, the dialogue,
the screen of the pause menu and its rows, the battle’s choices, the prompt for what the player faces and the hint on show,
so that a screen reader hears the game; each new line of interface text needs a line in both built-in languages and, if it is
drawn, a line for the region. The decisions of the page are in modules that run in Node: the gate of the start card, the
pause menu, the saves, the language choice, the settings, the key list and the names of the buttons.
10.3 Provenance and credits
Originality is enforced by what is allowed in. Every folder of assets that a game ships needs, for each file, a record of its
origin, author and terms, each non-empty; when a record is missing or incomplete, or names a missing file, the export
prints one problem per line and writes nothing, and the credits are written from those records and nothing else. The
check cannot read what a record says, so it rests on people to record generated art as such.
10.4 A desktop folder
A second tool turns an export into a folder a player can keep and open by double-click. Browsers will not load module
files from a local file, so the packager joins the exported modules into one classic script inside one page and answers the
player’s requests for project, maps, strings and art from a table in the page. The folder holds that page, the credits, the
license and notice, one launcher for each of three operating-system families and a small static server in plain Node. It is
not an installer or a signed application; its launchers have not been run, and the packaged page has run only in Node
against stand-ins for the browser (sec. 11).
10.5 A public static site
One command builds the whole workshop as plain static files that any web host serves, so that people can play from a
link with nothing to install. The site has a landing page that lists every game under games/ with a picture, a paragraph
and what it shows, read from the game’s own folder, and says how to play; each game’s export under its own path, with
its license, notice and credits, and a strip that links back to all games; the studio, built statically with its own copy of the
games so the game picker works; and the license in a paragraph. The landing page and the credits pages are plain HTML
45

## Page 46

with inline styles and no script, font or outside request, and every link and fetched address is relative, so the site works
from the root of a host and from a sub-path. Two builds are byte for byte the same.
Each game’s folder also holds what lets it be kept and played offline: a web manifest that starts the game inside its folder
full screen, two icons drawn from the game’s own explored picture, and a service worker. The worker keeps exactly the
files the build wrote, no more and no fewer, in a cache named for the game and versioned by a digest of those files, so a
changed build is a new version and no game’s cache touches another’s. The page registers it once it has loaded, where
the browser has service workers, and says in the console, and changes nothing else, when registering fails. A phone can
therefore put a game on its home screen and, after one visit, start it with no connection.
Its check builds the site twice, requires the two to be identical, requires every link and address to resolve inside the folder
with nothing absolute or external and no script that reaches for the network, and boots each game’s entry page in Node
against stand-ins for the browser at a sub-path address: every address it fetches is recorded, it must draw a first frame
behind the start card and draw again after the start. The check also holds each worker’s file list to the files of its folder,
its version to their digest, and the manifest and the icons to the sizes they say. No real browser is involved, and the
studio’s page code is not run, only its data checked.
Publishing is an ordinary push. The tool contacts nothing; with an option it lays the site out as it should appear at the
root of a gh-pages branch and prints the commands a person runs from a fresh clone, which add one commit to that
branch and push it without force, so each publish is one more commit and the working copy is never touched. The site
of this repository is published that way at https://docxology.github.io/Frontier_Studio/. A site on a Pages host is
public even when the repository is private, as this one is, so the pages, the credits and any source link are checked before
publishing. The checks above ran in Node. In one desktop browser the worker was seen to register, to cache the game’s
files, to start the game with the server stopped, and, when asked to look for an update, to replace an older build’s cache
with a newer one’s; a phone, an installed game and other browsers are still to be looked at (sec. 11.1).
10.6 A game in its own repository
A game need not live in this repository. A folder under games/ may be a git submodule, read from the repository’s list of
submodules without running git; such a game is called incubated. When its files are present the studio lists it, opens it
and runs every command on it. The gate, the manuscripts’ counts and the public site take only the games tracked here,
so they give the same result whether the submodule is fetched or not, and a test holds both states with a fixture root.
One command presses an incubated game out: the export dressed as the site dresses a game, the desktop folder beside it,
and an index naming the game’s version, the studio commit and a digest of every file, the same bytes twice. Pushed as
the pages branch of the game’s own repository, that folder is the game played from a link with nothing of the studio in
it. Held in tools/games.mjs and tools/press.mjs. Checked by tests/games.test.ts and tests/press.test.ts.
Not shown: a pressed game served from a real host.
11 Limitations and future work
This section states what the evidence does not show and what is unfinished, as the repository records it now. The
next-actions list in TODO.md and the backlog in docs/BACKLOG.md hold the open work, each entry with what it owns and
how to tell it is done; the gaps below are what is still true, grouped by what they limit.
11.1 What the evidence does not cover
Frame cost in partly explored ground. Every view is over its budget on the gradient scene of sec. 9.2, which the
benchmark does not contain and the gate does not run. Looks that nothing pins. Golden frames show a ragged edge, a
region with its own order and mist, heights and the stage marks, but no golden frame shows the heads-up display, a battle,
a view tipped up or down, a door standing open or a script’s fade (sec. 8.4). What recordings carry. Recordings carry
the changes the pause menu makes, and omit the playtest’s tools and the camera’s pitch, which is view state (Corollary 8.5
holds of what they contain), and one made with a turn speed other than the default stores the scaled turns. Balance.
The whole-game recordings show that a scripted player reaches each game’s ending and replays exactly (sec. 8.3), not that
the game is well balanced: the starter’s scripted playthrough loses many battles because its party begins at a low level.
46

## Page 47

What has run in a browser. Everything headless is exercised in Node, but the browser-facing work has only Node
tests. Sound has not been heard, and pointer lock, the gamepad, touch on a phone, the file pickers, comfort settings,
stage marks, the metallic glint and the desktop folder have not been exercised in a real browser. The exported player’s
start card, saved games, pause menu, hints, touch layout and text channel for a screen reader, and the public site with
its manifests and workers, have been checked in Node against stand-ins for the browser. A written look in one desktop
browser now exists, in the testing guide: the studio’s workshops and guide open, the site’s worker registers, caches a game
and starts it with the server stopped, an older build is replaced by a newer one, and the player’s start card, pause menu,
saved game and Settings rows were read through its text channel. No screen reader has spoken the player’s page, and no
phone has installed a game or played one with the network off. The staged battles are held by tests that measure where
the creatures stand against the message box, and have not been looked at by eye.
The toolchain. The minimum Node version, 24, is the version that the clean-export run of the gate requires, exactly,
and that run stops with a sentence under any other; day-to-day runs use a newer major version, and no other version of
Node is tried.
Method. Parity is tested, not proved (Property 6.5), and originality is an allow-list whose records the gate cannot read
(sec. 10.3). The figures fill a view with one exploration value for each stage, so they show stages and not the ragged edge
of a frontier. The paper’s numbers move with the games, so a rendered paper goes stale until it is rendered again, and the
frame times of sec. 9.2 are those of the version on the date they were taken.
11.1.1 What the statements leave open
Each statement of the paper carries its own “not shown” clause. Gathered, they say five things. Determinism is argued
for every engine and run on one. The step uses no function that the language leaves to the engine, a test of the source
holds that, and every whole-game recording replays with the engine’s own functions made wrong; but every recording was
made and replayed on one Node version, so an engine that rounds a fixed operation differently would not be noticed,
and the frame digests of the golden scenes, whose views keep the built-in functions, are not claimed for another engine
(Proposition 8.1). The gate decides the import rule for the imports its reader finds. The reader is a tokenizer
held to TypeScript’s own on every file, and a file read at run time by a computed path is outside it (Proposition 3.4).
The simulation is the only writer of the state in play, not in every function. The pause menu’s changes, the
studio’s playtest tools, the load and restart paths and the exported player’s choice of a starting view are writers outside
the step, named and bounded, and the property is held by structure and by a test that draws every view and screen from
a state that throws on a write, in three situations (Property 6.2, Proposition 4.2). The reveal’s ordering is sampled.
The proved part is the shape of the ramps; the order of the ramps relative to one another is checked on a grid with a
hair either side of every edge, and a tuning whose overlap is narrower than that hair would pass (Invariant 4.15). The
validator is not shown to be total. It returns a list and the tests exercise malformed projects, but nothing fuzzes it
(Proposition 3.6).
11.2 What is unfinished
Heights are partial. Walls draw at their height, low fences are seen over and cover the feet of what stands behind them,
the player looks up and down in first person, sight and walking use ground levels (a step up of one level, a step down of
more), and the map workshop paints heights. But the eye moves to a new level at once rather than gliding. The playtest
overlays mark ground levels and wall heights, and a challenger’s sight stops where the player’s would.
The reveal does not reach everything. A region’s color order and tinted mist reach tiles, sprites and figures; the
studio previews use the plain symmetric window and the plain mist.
Authoring gaps. The engine’s own words are built in for English and Spanish only: a game that offers a third language
brings those words in its own table, as one game does for French, and without one it shows English menus. The pause
menu’s world map is a note.
Balance. The starter tunes the damage of the opposing side down in its own rules, and its recorded playthroughs now
lose almost no battles; the other games’ balance rests on their own playthroughs and nothing more.
The GPU drawing is partial and unseen. An opt-in drawing of the top-down ground in WebGL matches the
reference frames within the stated tolerance when its shader is evaluated in Node, and falls back to the CPU view for
stage marks, a region’s color order and tinted mist. A Settings row turns it on in the exported player and the Playtest,
47

## Page 48

and the row says why when the CPU view draws instead. The chase and first-person views have no GPU drawing, and it
has not run on a GPU.
11.3 Future work
The next-actions list orders the open entries by how much each improves a game someone forks. What remains is evidence:
a written look at the player and the studio in real browsers and on real devices, with sound, touch, a screen reader,
installing a game and playing it with no connection among them. After that, the GPU drawing of the two ground views,
and the comparison of all three against the reference on a real GPU.
12 Availability
This paper describes version 0.1.0 of Frontier Studio. It is archived at https://doi.org/10.5281/zenodo.24690126, and
https://doi.org/10.5281/zenodo.24690125 always leads to its newest version. Its companion, The Frontier Handbook, tells
the same games to the person holding the controls, and is archived at https://doi.org/10.5281/zenodo.24690127. The
games are playable in a browser, with nothing to install, at https://docxology.github.io/Frontier_Studio/: the page
lists every game and each plays from its link on a computer or a phone. The source repository is private; the source is
available from the author. All of it is under the Apache License 2.0: the studio, the engine, the tools, the documents, and
the games, art, text and data under games/ and templates/. The license text is in LICENSE and the notice in NOTICE at
the root, and every export, desktop folder and site carries both. The license was chosen because it allows forks, including
proprietary ones, grants patent rights explicitly, and asks only that the license and notice travel with what is passed on.
A game made with the studio belongs to its maker; only the engine files it ships carry these terms.
A person with the source can check the claims directly. Every statement of the paper names the file that holds it and the
test or gate that checks it. Installing the development packages once and running the gate runs every check of sec. 8.6; a
development server serves the studio on the loopback address; and the command-line tool validates a game, reports which
features it uses, draws a frame of any view, replays a recording to its digest, plays a whole game and records it, exports
a game and builds the public site (sec. 10.5). The paper’s numbers are computed from the source by one tool, and a
separate command reports a rendered PDF that is older than its sources.
48

## Page 49

References
John Amanatides and Andrew Woo.  A fast voxel traversal algorithm for ray tracing.  In Proceedings of Eurographics ’87,
pages 3–10, 1987.
Bryce E. Bayer.  An optimum method for two-level rendition of continuous-tone pictures.  In IEEE International Conference
on Communications, 1973.
James F. Blinn.  Models of light reflection for computer synthesized pictures.  ACM SIGGRAPH Computer Graphics, 11
(2):192–198, 1977.  doi: 10.1145/965141.563893.
Glenn Fiedler.  Fix your timestep!  Gaffer On Games, https://gafferongames.com/post/fix_your_timestep/, 2004.
Robin Hunicke, Marc LeBlanc, and Robert Zubek.  MDA: A formal approach to game design and game research.  In
Proceedings of the AAAI Workshop on Challenges in Game AI, 2004.
Glenn E. Krasner and Stephen T. Pope.  A cookbook for using the model-view controller user interface paradigm in
Smalltalk-80.  Journal of Object-Oriented Programming, 1(3):26–49, 1988.
G. M. Machado, M. M. Oliveira, and L. Fernandes.  A physiologically-based model for simulation of color vision deficiency.
IEEE Transactions on Visualization and Computer Graphics, 15(6):1291–1298, 2009.  doi: 10.1109/TVCG.2009.113.
Robert Nystrom.  Game Programming Patterns.  Genever Benning, 2014.
D. L. Parnas.  On the criteria to be used in decomposing systems into modules.  Communications of the ACM, 15(12):
1053–1058, 1972.  doi: 10.1145/361598.361623.
Alvy Ray Smith.  Color gamut transform pairs.  ACM SIGGRAPH Computer Graphics, 12(3):12–19, 1978.  doi:
10.1145/965139.807361.
Lance Williams.  Pyramidal parametrics.  Computer Graphics (SIGGRAPH ’83 Proceedings), 17(3):1–11, 1983.
49


---
*Extraction method: pymupdf*
