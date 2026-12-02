<!-- page 1 -->

Cascadian Synergetics
Synergetic Geometry, Shown and Checked, in Two Browser Games
Daniel Ari Friedman
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24508082
November 24, 2026

<!-- page 2 -->

Contents
Abstract
2
1
Introduction
3
2
Background
4
2.1
Synergetics and its units . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.2
Quadray coordinates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.3
Lattices and closest packing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.4
The jitterbug, the A modules and tensegrity . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.5
Play, explanation and learning
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
2.6
Reproducible and executable documents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
3
Two patrols
6
3.1
The field station
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3.2
The storybook
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.3
What both games share
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
4
One body of code
8
5
The geometry in the grove
9
5.1
Tetravolumes and quadrays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.2
The isotropic vector matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5.3
Counting tetravolumes exactly
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.4
Why every count is whole . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5.5
The cube
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
5.6
The jitterbug and the Ring’s gauge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
5.7
A modules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
6
What the grove borrows
16
6.1
Pinned bytes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
6.2
QuadMath’s answers, not ours
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
6.3
Three conventions, two bridges
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
7
The grove’s Cascadia
18
8
How the claims are kept true
19
8.1
One source for every number
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
8.2
Local checks, no hosted service . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
8.3
The rendered paper . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
8.4
What is not checked here
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
9
Discussion
21
10 Availability
22

<!-- page 3 -->

Abstract
Buckminster Fuller’s synergetics measures space in tetrahedra, and its geometry usually reaches a reader as
text, diagrams and tables of volumes [Fuller and Applewhite, 1975, Edmondson, 1987]. Cascadian Synergetics
puts that geometry into two browser games set in a fog-bound Cascadian redwood grove, a first-person
field station built on three.js [three.js authors, 2021] and an illustrated storybook patrol drawn on a flat
canvas, and holds what a player sees to the code that draws it. Neither game explains anything. Both run
QuadCraft’s quadray coordinates byte for byte [Friedman, 2026a] and a JavaScript port of QuadMath’s exact
tetravolume [Friedman, 2025], held to QuadMath’s own answers on 245 tetrahedra.
Three results follow from that code, each stated formally and each tested. Any four nodes of the isotropic
vector matrix span a whole number of tetravolumes, and the lattice ensures it, not integer coordinates: 73 of
120 tetrahedra with arbitrary integer quadrays come out fractional. The jitterbug’s volume runs from 20 at
the vector equilibrium through 5
√
2 𝜑2 ≈18.512 at the icosahedron to 4 at the octahedron, yet on leaving the
vector equilibrium the convex hull of its vertices first swells to 20.44. Fuller’s A modules divide the regular
tetrahedron into 24 pieces of exactly 1
24, 12 of each hand.
The paper is built the same way. Every number in it is computed by the games’ code and injected as it
renders, its figures are drawn from the same computations, and the repository’s local checks fail when a
number, an imported file or this PDF drifts from its source.
• Play both games: https://docxology.github.io/Cascadian_Synergetics/
• The field station: https://docxology.github.io/Cascadian_Synergetics/field-station/
• The storybook: https://docxology.github.io/Cascadian_Synergetics/storybook/
• Source code, tests and this paper: https://github.com/docxology/Cascadian_Synergetics
• QuadCraft, imported: https://github.com/docxology/QuadCraft
• QuadMath, imported: https://github.com/docxology/QuadMath
• Archived on Zenodo: https://doi.org/10.5281/zenodo.24508082
2

<!-- page 4 -->

1 Introduction
Synergetics measures space in tetrahedra. Fuller took the regular tetrahedron as the unit of volume, the
closest packing of equal spheres as the frame of reference, and the vector equilibrium, a cuboctahedron, as
the shape that closest packing makes around one sphere with its 12 neighbours [Fuller and Applewhite, 1975].
Its claims are concrete and checkable: whole-number volumes for the octahedron, the cube and the vector
equilibrium; a continuous motion, the jitterbug, that carries the vector equilibrium through the icosahedron to
the octahedron; and a sliver, the A module, from which the tetrahedron is assembled [Fuller and Applewhite,
1975, Edmondson, 1987]. They usually reach a reader on the page.
This project puts them in a place instead: a grove of coast redwoods where an Office of Synergetics Services
keeps space from growing square, after the gallery of that name [Math4Wisdom, n.d.]. The games keep one
rule: show, do not tell. There is no briefing screen. The isotropic vector matrix appears around a ranger who
stands still; a brass counter clicks out the volume of a tetrahedron the player marks; a dial at the Cathedral
Ring follows the jitterbug as it breathes. Nobody explains any of it.
That rule brings a second one with it. A game that shows a whole-number count or a volume without saying
why has to have the count and the volume right, and the only way to know is to compute them with the code
the game runs and to test that code against a source that did not come from the same hands. This paper
reports what that discipline produced:
• two games that show synergetic geometry without explaining it, drawn from one body of geometry
code (secs. 3, 4);
• imports held to their sources: QuadCraft’s quadray code copied byte for byte and pinned by Git blob
identifiers, and QuadMath’s exact tetravolume ported and held to QuadMath’s own answers (sec. 6);
• three results, stated as numbered definitions and propositions and checked by the repository’s tests:
whole counts on the lattice (Proposition 3), the stations and the swelling hull of the jitterbug’s gauge
(Proposition 6, Proposition 7), and the equal A modules (Proposition 8);
• a paper whose numbers, figures and PDF are bound to the code by checks that fail on drift (sec. 8).
The work these build on, from synergetics and lattices to games and reproducible documents, is reviewed in
sec. 2. The real places and events behind the grove are in sec. 7; sec. 9 weighs what showing demands and
where the games stop; and sec. 10 says where to play, read and cite the work.
3

<!-- page 5 -->

2 Background
2.1 Synergetics and its units
Fuller’s synergetics takes the regular tetrahedron, not the cube, as the unit of volume, and the isotropic
vector matrix, his name for the closest packing of equal spheres seen as a frame of struts, as the frame of
reference [Fuller and Applewhite, 1975]. Measured this way the octahedron holds 4, the cube built on the
tetrahedron’s edges 3 and the vector equilibrium 20. Edmondson’s book explains the system’s geometry
[Edmondson, 1987]. QuadCraft carries the classic volume ratios among its self-checks [Friedman, 2026a], and
tbl. 1 collects every volume the games use.
2.2 Quadray coordinates
Quadrays address a point by four non-negative numbers along rays from the centre of a regular tetrahedron
to its corners. Urner’s introduction presents them as the four primitive directions of a turtle, in the spirit of
Papert’s Logo, written so that at least one of the four is zero [Urner, 1997, Papert, 1980]. Ace’s formulas
treat them as tetrahedral, or simplicial, coordinates: adding the same amount to all four leaves the point
where it is, and fixing their sum instead gives barycentric coordinates [Ace, n.d.]. QuadCraft and QuadMath,
the two projects this repository imports, implement quadrays for games and for exact computation [Friedman,
2026a, 2025]; Definition 2 gives them as the games use them.
2.3 Lattices and closest packing
The isotropic vector matrix is the face-centred cubic lattice, in which every sphere touches 12 others [Conway
and Sloane, 1999]. Kepler conjectured that no packing of equal spheres is denser, and Hales proved it [Hales,
2005]. Conway and Sloane’s treatment of lattices, their bases and their determinants [Conway and Sloane,
1999] is the setting for the argument of Proposition 3, which turns on the determinant of a lattice that the
neighbour moves generate.
2.4 The jitterbug, the A modules and tensegrity
Fuller’s jitterbug joins the vector equilibrium’s eight triangles at their corners and lets them turn, so that the
square gaps close and the shape passes through the icosahedron to the octahedron [Fuller and Applewhite,
1975]. Verheyen classified the whole family of such jitterbug transformers and analysed their motion [Verheyen,
1989]. This paper measures one quantity along one of those motions, the volume the games’ gauge reads, and
finds that it is not monotone (Proposition 7). Fuller also cut the tetrahedron into identical slivers, the A
quanta modules [Fuller and Applewhite, 1975, Edmondson, 1987], and Proposition 8 shows why they are
equal. The games’ tensegrity masts, struts held apart by continuous tension, follow the structural principle
Fuller named, since developed into an engineering theory of tensegrity systems [Fuller and Applewhite, 1975,
Skelton and de Oliveira, 2009].
2.5 Play, explanation and learning
Papert proposed that children could learn mathematics by exploring a microworld, such as the world of a
Logo turtle, in which ideas can be tried out [Papert, 1980]. Gee drew principles of learning out of good
video games [Gee, 2003], and Devlin argued for video games as a medium for learning mathematics [Devlin,
2011]. Victor’s reactive documents let a reader play with an author’s assumptions and analyses and see the
consequences [Victor, 2011]. The games here borrow that stance, but they make no claim about learning:
they have not been tested with players, and sec. 9 leaves that open.
4

<!-- page 6 -->

2.6 Reproducible and executable documents
Knuth’s literate programming wove a program and its explanation into one document [Knuth, 1984]. Claerbout
and Karrenbach proposed electronic documents whose results a reader can reproduce from the files behind
them [Claerbout and Karrenbach, 1992]; Peng put reproducibility forward as a minimum standard for judging
computational claims [Peng, 2011], and Sandve and colleagues condensed the practice into rules [Sandve
et al., 2013]. Software is cited and versioned as a research output in its own right [Smith et al., 2016], and
Git’s content addressing, which names every file by a hash of its bytes [Chacon and Straub, 2014], lets a copy
be checked against its source exactly. This paper is rendered by the docxology/template pipeline [Friedman,
2026b]; the repository adds a gate that refuses any number in the paper that the games’ own code did not
compute (sec. 8).
5

<!-- page 7 -->

3 Two patrols
Patrol Trine is the player and two rangers, Sitka and Madrone. In both games the patrol has the same work.
Incursions, humming cubes that lay a square grid over the moss, have to be folded away. Slack tensegrity
masts have to be plucked taut. Banana slugs have to be surveyed without hurrying them, and insignia from
the gallery found on the forest floor. At the centre of the grove stands the Cathedral Ring, where a vector
equilibrium floats with its square gaps glitching; each finished task lets it breathe further through its jitterbug,
and when the grove is whole it breathes all the way and the view lifts into the canopy. Both games run in a
browser from the repository’s own site (sec. 10).
The grove keeps one visible rule: nothing grows square. Trunks taper and lean, the interface is circles and
soft blobs, and the edge of the screen dissolves into mist. The incursions are the only squares in the world,
and resolving one shows the cube giving way to the tetrahedron on its face diagonals while its corner pieces
flutter off (Proposition 5).
3.1 The field station
The field station is a first-person game in three dimensions, drawn with three.js release r128 [three.js authors,
2021]. A player walks the grove, looks around with the mouse or a thumb, and acts on what is in front of
them. Beyond the patrol’s work, the station holds things that are never named: ash drifting down in tiny
vector equilibria, an ant crew building a tetrahedron out of Fuller’s A modules, a mailbox whose resident
tetrahedron eats letters, elk in the fog, and from the top of Lookout Rise a mountain standing up out of
the cloud (fig. 1). A brass rail by the station door carries one bead for each of QuadCraft’s 8 geometric
self-checks [Friedman, 2026a], lit when the check passes as the station loads.
Figure 1: The field station from the top of Lookout Rise: a mountain stands up out of the fog under a
lenticular cloud, the stays of a tensegrity mast cross the view, and a lantern glows in the foreground. A frame
of the game, captured by script through its test hook (sec. 8.4).
6

<!-- page 8 -->

3.2 The storybook
The storybook tells the same patrol as an illustrated walk along a looping trail, drawn in perspective on a
flat canvas. Its world is a loop of 480 m, so its lattice is cut to fit: with a strut of 2.42 m, exactly 140 lattice
periods close around the loop, and the addresses never break where it joins. In the storybook a player taps a
node to mark it (fig. 2).
Figure 2: The storybook at the Cathedral Ring. The stillness lattice glows around Patrol Trine, four marked
nodes span a tetrahedron, and the brass counter reads the tetravolume of Proposition 2; Sitka calls it whole.
The lattice’s strut, 2.42 m, closes 140 periods around the 480 m loop. A frame of the game, captured by
script through its test hook (sec. 8.4).
3.3 What both games share
Stand still for a few seconds and the isotropic vector matrix appears around the ranger, fixed to the world
rather than to the view. Every node carries a whole quadray address counted out from the foot of the Ring
(Proposition 1), and the action button shows the address of the node the player would mark. Mark four
nodes and the tetrahedron between them lights while the counter clicks once for each tetravolume, or stays
silent when the four lie in one plane. The notebook keeps the counts. At the Ring a brass dial follows the
jitterbug’s volume, with dots at its named stations and no scale words.
7

<!-- page 9 -->

4 One body of code
Everything the games show is computed by a small body of shared code, and everything this paper states
is computed by the same code again (fig. 3). Two projects upstream supply the instruments: QuadCraft’s
quadray class and its geometric self-checks, copied byte for byte, and QuadMath’s exact tetravolume, ported
to JavaScript [Friedman, 2026a, 2025]. Two files of the repository’s own hold the rest: the port, and the
grove’s shared geometry, which builds the jitterbug, the isotropic vector matrix and its addresses, the ash
and the A modules.
Each game is a single HTML page with one inline script, so that it can be published as it is to any static
host. A build step therefore splices the copied and shared files into both pages between marked comments,
and writes the standalone copies the site serves from the same sources, with their links to each other made
relative. The local checks fail if a spliced block differs by one byte from its file, so the file is the one place to
edit. Both pages expose a small test hook in the browser that reports what the page has computed: the
lattice, the marks and their count, the gauge’s reading and the self-checks.
The paper is a third consumer of the same files. A module, tools/facts.mjs, splices them as the games do,
runs them, and prints the numbers this paper states and the data its figures plot; the docxology/template
pipeline [Friedman, 2026b] then hydrates the manuscript with those numbers and renders it. Beneath all of it
the local checks run on a clean export of each commit, comparing the copies with their upstream, the port
with QuadMath’s answers, the spliced blocks with their files, the geometry with the statements of sec. 5,
every number with the code, and the PDF with its sources (sec. 8).
Figure 3: How the repository is built. Upstream projects (left) are copied byte for byte or ported; the copies,
the port and the grove’s own geometry are spliced into both games and run again by tools/facts.mjs,
whose numbers and series become this paper’s tokens and figures. The local checks (bottom) compare each
stage with its source. The commit identifiers are the pinned upstream commits, read from the vendor lock.
8

<!-- page 10 -->

5 The geometry in the grove
Everything in this section is drawn from the code both games run. Definitions fix the terms. Each proposition
states a result that the repository’s tests check, followed by the reason it holds where the reason is short;
Proposition 7 is a measurement, and its reason is the measurement itself. The volumes are collected in tbl. 1,
and the check behind each statement is named in tbl. 3.
Table 1: The volumes in the grove, in tetravolumes, each computed by the games’ code.
Solid
Tetravolume
In the grove
Stated in
regular tetrahedron
1
the unit of every count
Definition 1
unit lattice tetrahedron
1
the tally’s smallest count
Proposition 2
QuadMath’s primitive
tetrahedron
1
4
off the lattice
Proposition 4
tetrahedron of frequency two
8
QuadMath’s fixture
sec. 6.2
A module
1
24
the ants’ slivers
Proposition 8
cube on the tetrahedron’s
edges
3
the incursions
Proposition 5
octahedron
4
the jitterbug closed
Proposition 6
icosahedron
5
√
2 𝜑2 ≈18.512
the jitterbug at 𝑎/𝑏= 1/𝜑
Proposition 6
vector equilibrium
20
the jitterbug open; the ash
Proposition 6
largest hull on the way
20.44
the dial’s full scale
Proposition 7
5.1 Tetravolumes and quadrays
Definition 1 (Tetravolume). The tetravolume of a solid 𝐾 is its volume measured in regular tetrahedra
whose edge 𝐸 is the unit of length:
𝑉△(𝐾) =
vol(𝐾)
𝐸3/(6
√
2)
= 6
√
2
𝐸3
vol(𝐾).
(1)
The regular tetrahedron of edge 𝐸 holds 1.
Definition 2 (Quadray coordinates). Let 𝑞0, … , 𝑞3 be unit vectors from the centre of a regular tetrahedron
to its corners, so that ∑𝑖𝑞𝑖= 0 and 𝑞𝑖⋅𝑞𝑗= −1
3 for 𝑖≠𝑗. The quadray of a point 𝑃 is the non-negative
quadruple
𝛼𝑖= 3
4 (𝑃⋅𝑞𝑖) −min
𝑗
3
4 (𝑃⋅𝑞𝑗),
𝑃= ∑
𝑖
𝛼𝑖𝑞𝑖,
(2)
whose least entry is zero. Adding the same amount to all four entries leaves 𝑃 where it is, because the rays
sum to zero.
The field station’s compass shows the player’s position relative to the Ring this way. The lattice uses
QuadCraft’s convention instead, whose basis rays point at alternate corners of a cube and are √3/2 long
(fig. 4a) [Friedman, 2026a]; Proposition 9 relates the two.
5.2 The isotropic vector matrix
Definition 3 (Isotropic vector matrix). With strut length 𝐸 and 𝑠= 𝐸/
√
2, the isotropic vector matrix
is the face-centred cubic set
9

<!-- page 11 -->

Λ = { 𝑠(𝑖, 𝑗, 𝑘) ∶𝑖, 𝑗, 𝑘∈ℤ, 𝑖+ 𝑗+ 𝑘≡0
(mod 2) },
(3)
each point joined by a strut to its 12 nearest neighbours, all at distance 𝐸.
The isotropic vector matrix fills space with tetrahedra and octahedra together, the octet truss [Fuller and
Applewhite, 1975]. The field station’s stillness lattice is a ball of it 11 m in radius with struts 2.4 m long: 603
nodes and 3048 struts. It snaps to its own period, so it stays fixed in the world while the player turns.
Definition 4 (Lattice address). The address of a node 𝑥∈Λ is QuadCraft’s quadray of the scaled point
2
𝐸𝑥, so that one strut is two units long and the foot of the Cathedral Ring is (0, 0, 0, 0).
Proposition 1 (Whole addresses). Every node’s address is a quadruple of integers, and the addresses
of two neighbouring nodes differ, once normalised, by one of QuadMath’s 12 neighbour moves, the distinct
permutations of (2, 1, 1, 0).
On the scaled lattice every coordinate is
√
2 times an integer, and QuadCraft’s map adds the positive parts
of the coordinates in fixed combinations and divides by
√
2, so every entry of an address is an integer. A
strut along 𝑠(1, 1, 0) maps to (2, 0, 1, 1), and the others follow by symmetry. The tests confirm both claims
across the whole stillness lattice, and again after shifting it by whole periods as it is when it appears around
a ranger (fig. 4b).
Figure 4: Quadray coordinates as the lattice uses them. (a) QuadCraft’s four basis rays run from the centre
to alternate corners of a cube (dashed), and their tips are the corners of a regular tetrahedron. (b) From any
node of the isotropic vector matrix, the 12 neighbour moves of Proposition 1 reach the corners of a vector
equilibrium; each neighbour is labelled with its address 𝑎𝑏𝑐𝑑. Drawn down a three-fold axis, where no two
neighbours overlap. Coordinates computed by QuadCraft’s own code as the games run it.
5.3 Counting tetravolumes exactly
Proposition 2 (Tom Ace's determinant). If 𝑝𝑘= (𝑎𝑘, 𝑏𝑘, 𝑐𝑘, 𝑑𝑘), 𝑘= 0, … , 3, are the addresses of four
nodes, the tetravolume of the tetrahedron they span, with the strut as the unit edge, is
10

<!-- page 12 -->

𝑉= 1
4 |det 𝑀| ,
𝑀=
⎛
⎜
⎜
⎜
⎜
⎜
⎜
⎝
𝑎0
𝑏0
𝑐0
𝑑0
1
𝑎1
𝑏1
𝑐1
𝑑1
1
𝑎2
𝑏2
𝑐2
𝑑2
1
𝑎3
𝑏3
𝑐3
𝑑3
1
1
1
1
1
0
⎞
⎟
⎟
⎟
⎟
⎟
⎟
⎠
.
(4)
QuadMath attributes the formula to Tom Ace and implements it exactly [Friedman, 2025]. For integer
quadrays the games compute det 𝑀 by Bareiss’s fraction-free elimination [Bareiss, 1968] in arbitrary-precision
integers and return 𝑉 as a reduced fraction. The unit tetrahedron of the lattice, the origin and three neighbour
moves, holds 1. The tests hold the port to QuadMath’s own answers on 245 tetrahedra (sec. 6.2) and confirm,
on 400 random sets of four nodes, that 𝑉 agrees with eq. 1 applied to the tetrahedron’s ordinary volume.
5.4 Why every count is whole
Proposition 3 (Whole counts). For any four nodes of the isotropic vector matrix, the tetravolume of
eq. 4 is a non-negative integer.
Subtract the fourth column of 𝑀 from the first three and expand along the last row; then subtract the first
row from the other three and expand along the last column. Up to sign, det 𝑀 is the 3 × 3 determinant of
the edge vectors 𝑝𝑘−𝑝0 under the projection 𝜋,
𝜋(𝑎, 𝑏, 𝑐, 𝑑) = (𝑎−𝑑, 𝑏−𝑑, 𝑐−𝑑),
det 𝑀= ± det(𝜋(𝑝1 −𝑝0), 𝜋(𝑝2 −𝑝0), 𝜋(𝑝3 −𝑝0)).
(5)
Every step between nodes is a sum of neighbour moves (Proposition 1), and under 𝜋 the moves generate
exactly the lattice whose basis is the rows of
𝐵= ⎛
⎜
⎝
1
−1
0
1
0
−1
2
1
1
⎞
⎟
⎠
,
det 𝐵= 4.
(6)
Each projected edge vector is therefore 𝑛𝐵 for some row 𝑛 of integers, the determinant in eq. 5 is det 𝐵 times
an integer, and since det 𝐵 is exactly the divisor in eq. 4, 𝑉 is whole. The tests confirm that the projected
moves generate exactly this lattice, and that all 400 random marks on the stillness lattice count whole.
Proposition 4 (Integer coordinates are not enough). Whole counts come from the lattice, not from
integer coordinates. QuadMath’s primitive tetrahedron, the origin and three of the basis tips, holds 1
4. Among
120 tetrahedra with arbitrary integer quadrays in QuadMath’s fixture, 73 come out fractional, against 0 of
120 built from lattice moves (fig. 5).
5.5 The cube
Proposition 5 (The cube holds three). The cube whose face diagonals are the edges of a regular
tetrahedron holds 3 tetravolumes: the tetrahedron itself, and 4 trirectangular corner pieces of 1
2 each,
3 = 1 + 4 × 1
2.
(7)
A cube of edge 𝑐 has volume 𝑐3. Each corner piece is a right tetrahedron with three legs of length 𝑐, of volume
𝑐3/6, and the tetrahedron is what remains, 𝑐3 −4 𝑐3/6 = 𝑐3/3. Each corner is therefore half the tetrahedron,
and the cube three times it. The tests measure this twice, once from ordinary volumes and once with eq. 4 on
QuadCraft quadrays (fig. 6). When an incursion resolves in either game, the cube’s edges fade, the inscribed
11

<!-- page 13 -->

Figure 5: Denominators of the tetravolumes in QuadMath’s fixture. Left, tetrahedra with arbitrary integer
quadrays come out whole, in halves or in quarters. Right, tetrahedra whose corners are lattice nodes always
come out whole, as Proposition 3 requires. Computed by the vendored QuadMath and reproduced exactly by
the games’ port.
tetrahedron stays, and the corner pieces fly off. Their edges meet at right angles, so the right angles leave the
grove with them.
5.6 The jitterbug and the Ring’s gauge
Definition 5 (The jitterbug). For 𝑟= 𝑎/𝑏∈[0, 1], the jitterbug 𝐽(𝑟) has the vertices
𝐸
𝑒(𝑟) 𝜎(0, ±𝑟, ±1),
𝑒(𝑟) = √𝑟2 + 1 + (𝑟−1)2,
(8)
where 𝜎 runs over the cyclic permutations of the three coordinates. They are joined into eight equilateral
triangles of edge 𝐸 and six four-sided gaps.
At 𝑟= 1 the jitterbug is the vector equilibrium; at 𝑟= 1/𝜑≈0.618 it is the icosahedron, each gap closed
into a pair of triangles; and at 𝑟= 0 it is the octahedron, its vertices meeting in pairs [Fuller and Applewhite,
1975]. The tests confirm that the triangles stay equilateral with edge 𝐸 across the motion and that the three
named shapes are what they should be.
Definition 6 (The Ring's gauge). The gauge reads
𝐺(𝑟) = ∑
𝑇
𝑉△(𝑂, 𝑇) + ∑
𝑆
(𝑉△(𝑂, 𝑆+) + 𝑉△(𝑂, 𝑆−)),
(9)
where 𝑂 is the centre, 𝑇 runs over the eight triangles, each gap 𝑆 is folded on its shorter diagonal into the
triangles 𝑆+ and 𝑆−, and each cone from 𝑂 is counted by eq. 4 on QuadCraft quadrays.
Proposition 6 (The stations). At the named stations the gauge reads the tetravolumes of the vector
equilibrium, the icosahedron and the octahedron:
𝐺(1) = 20,
𝐺(1/𝜑) = 5
√
2 𝜑2 ≈18.512,
𝐺(0) = 4.
(10)
12

<!-- page 14 -->

Figure 6: Proposition 5, drawn by the games’ code. (a) The regular tetrahedron whose edges are the
face diagonals of a cube. (b) The rest of the cube is 4 trirectangular corner pieces, drawn away from the
tetrahedron; each holds 1
2, so the cube holds 3. These are the pieces an incursion sheds when it resolves.
The icosahedron of edge 𝐸 has volume 5
6 𝜑2𝐸3, and eq. 1 multiplies it by 6
√
2/𝐸3. The vector equilibrium
and the octahedron follow the same way from their volumes, 5
3
√
2 𝐸3 and 1
3
√
2 𝐸3. The tests read the gauge
at the three stations.
Proposition 7 (The hull swells, measured). Between the stations the folded gaps make 𝐺(𝑟) the volume
of the convex hull of 𝐽(𝑟), which the tests confirm against an independent hull computation. Measured at
1001 evenly spaced values of 𝑟, 𝐺 is not monotone: leaving the vector equilibrium it first rises, to 20.44 near
𝑟= 0.86, and only then falls through the icosahedron to the octahedron (fig. 7).
The named stations step down in volume; the path between them, measured this way, does not. The dial’s
full scale is taken from the same sweep. The reading belongs to this parametrization and this measurement:
between the stations the gaps are skew, their diagonals do not meet, and folding them on the longer diagonal
instead would read differently, as the tests confirm. The ash that drifts over the field station falls in tiny
vector equilibria built from the jitterbug at 𝑟= 1, eight triangles and six squares closing 20 tetravolumes,
which the tests rebuild and measure.
5.7 A modules
Definition 7 (A quanta module). In a regular tetrahedron with centre 𝑂, choose a face 𝐹, a corner 𝐶 of
𝐹 and an edge 𝑒 of 𝐹 at 𝐶. The A module of that choice is the tetrahedron with corners 𝑂, 𝐶, the midpoint
of 𝑒 and the centre of 𝐹. There is one for each choice,
𝑁𝐴= 4 × 3 × 2 = 24.
(11)
Proposition 8 (Equal A modules). Each A module holds exactly 1
24 of the tetrahedron, and the modules
come in mirror pairs, 12 of each hand.
Each choice of a corner on an edge on a face is a flag of the tetrahedron, and the A modules are the cells of
its barycentric subdivision. The tetrahedron’s symmetries, rotations and reflections together, carry any flag
to any other in exactly one way, so the modules are congruent and share the volume equally. The rotations
13

<!-- page 15 -->

Figure 7: The Ring’s gauge across the jitterbug (Definition 6). Below, the reading at 1001 evenly spaced
values of 𝑎/𝑏, from the octahedron at 𝑎/𝑏= 0 to the vector equilibrium at 𝑎/𝑏= 1; circles mark the stations
of Proposition 6, and the diamond the largest hull of Proposition 7. Above, the shape the gauge reads at
each marked point: brass triangles keep their edge, cyan outlines are the gaps, and dotted lines are the folds
the gauge uses. Computed by the games’ own code.
14

<!-- page 16 -->

alone carry each module only to modules of its own hand, and a reflection exchanges the hands. The tests
place the corners on quadrays scaled so that every centre and midpoint is a whole quadray, and confirm with
eq. 4 that each module holds exactly 1
24 and that the hands split evenly (fig. 8). At Public Works in the field
station, the ants build a tetrahedron from the modules one sliver at a time, then let it go and start again.
Figure 8: Fuller’s A modules, made by the games’ own code (Definition 7). (a) One module and the four
points that define it: the centre, a corner, the midpoint of an edge at that corner, and the centre of a face
holding both. (b) The tetrahedron assembled; its nearest face shows the modules that meet it. (c) All 24
drawn apart, face by face. The two colours are the two hands of Proposition 8.
15

<!-- page 17 -->

6 What the grove borrows
The coordinates, the self-checks and the counting in both games come from two sibling projects in the same
synergetics suite, QuadCraft [Friedman, 2026a] and QuadMath [Friedman, 2025]. They arrive in two ways
(tbl. 2). QuadCraft’s JavaScript is copied byte for byte. A small piece of QuadMath’s Python is ported to
JavaScript and held to QuadMath’s own answers.
Table 2: Where each piece of the games’ geometry comes from.
In the grove
Comes from
Arrives as
Lattice addresses; the gauge’s
coordinates
QuadCraft quadray.js
a verbatim copy
The beads on the instrument rail
QuadCraft synergetics.js
a verbatim copy
The tally’s count; the gauge’s
volume
QuadMath quadray.py and linalg_utils.py
a JavaScript port,
tested against
QuadMath
The jitterbug, the lattice, the ash,
the A modules
this repository’s lib/grove-geometry.js
shared by both games
6.1 Pinned bytes
Definition 8 (Git blob identifier). Git names the bytes 𝑓 of a file by the hash
id(𝑓) = SHA-1( blob ⟨|𝑓|⟩NUL 𝑓),
(12)
where ⟨|𝑓|⟩ is the length of 𝑓 in bytes written in decimal, NUL is a zero byte and the parts are concatenated
[Chacon and Straub, 2014].
A lock file names the upstream commit of each project, 6b5e65f for QuadCraft and 6e1f004 for QuadMath,
and gives each copied file its blob identifier. A copy matches upstream exactly when eq. 12 of the file here
equals the identifier that the locked commit lists for its path there. The tests check every copy against the
lock offline. When clones of both projects sit beside the repository, the local CI also asks those clones whether
the locked commits hold exactly those blobs, and records the answer as verified, failed or skipped; a skip is
never written as a pass. The copies are spliced into both games as sec. 4 describes.
6.2 QuadMath’s answers, not ours
The port covers QuadMath’s exact integer determinant, its 5 × 5 tetravolume (Proposition 2) and its list
of neighbour moves. To keep the port honest, the vendored Python itself is run to record its answers in a
fixture: 5 named tetrahedra, 120 with arbitrary integer quadrays, 120 built from lattice moves, and 60 integer
determinants of order up to 6. The fixture records the blob identifiers it was computed from, and the tests
refuse it if they no longer match the lock. The JavaScript port must reproduce every answer exactly, as
reduced fractions, and QuadMath’s own two volume methods, eq. 4 and the projected determinant of eq. 5,
must agree on every case. Among the named tetrahedra, the unit lattice tetrahedron holds 1, the primitive
one 1
4, and the tetrahedron of frequency two 8.
6.3 Three conventions, two bridges
Three ways of writing quadrays meet in the repository: QuadCraft’s, QuadMath’s default embedding, and
the field station’s compass of Definition 2. The tests pin down how they relate.
16

<!-- page 18 -->

Proposition 9 (Two bridges). Write 𝑥QC for QuadCraft’s map from quadrays to points, 𝑥QM for
QuadMath’s default embedding, 𝑞QC for QuadCraft’s quadray of a point and 𝛼 for the compass quadray of
eq. 2. Then
𝑥QM(𝑎, 𝑏, 𝑐, 𝑑) =
√
2 𝑥QC(𝑎, 𝑐, 𝑏, 𝑑),
𝛼(𝑃) = √3/2 𝑞QC(𝑅𝑃),
(13)
for one fixed proper rotation 𝑅, with the labels of the four rays unchanged.
QuadCraft’s map sends its basis quadrays to alternate corners of a cube, scaled so that each basis vector is
√3/2 long and each neighbour move is 2 long, one sphere diameter. Volumes do not feel the first bridge,
because eq. 4 reads the quadrays alone and exchanging two labels only flips the determinant’s sign. The tests
find the rotation of the second bridge and confirm the identity on random points.
The lattice needs no bridge. Built axis-aligned, it is in QuadCraft’s own frame, and scaling world lengths
by two over the strut makes every node’s QuadCraft quadray whole (Proposition 1). QuadCraft’s own 8
self-checks (basis lengths, the tetrahedral angle, the origin, round trips, distance symmetry, the triangle
inequality, the synergetics constant and the classic volume ratios) pass in the tests and again in the field
station as it loads.
17

<!-- page 19 -->

7 The grove’s Cascadia
The grove is invented; most of what lives in it is not. The field station and the storybook take their weather,
their animals and their unease from the Pacific Northwest coast, and pieces of the real region shape what the
games do.
Fog. Coast redwoods comb water out of the summer fog. The drip that falls beneath them is a measurable
input of water to the forest and to the plants that grow under it [Dawson, 1998], and the trees also take fog
water in through their leaves, which keeps them from drying out [Burgess and Dawson, 2004]. Both games
keep the fog: the field station hides its distances in it, and the storybook lets drops fall through it.
Tremor. Beneath the Cascadia margin the subducting plate slips slowly, again and again, in episodes that
come with a faint seismic tremor [Rogers and Dragert, 2003]. In the field station the ground hums every so
often: masts that have been re-tensioned ring their chords, slack ones rattle, and the radio reports in.
The great earthquake. In January 1700 a great Cascadia earthquake sent a tsunami across the Pacific to
Japan, where its arrival was written down, and those records date the earthquake and bound its size [Satake
et al., 1996]. The coast dropped, tidewater drowned the forests standing on it, and the dead trunks of some
still stand in the marshes [Atwater et al., 2005]. The turbidites that great earthquakes shook down the
continental slope record a long series of such ruptures along the margin through the Holocene [Goldfinger
et al., 2012]. The field station’s ghost forest is one of the drowned stands, with a tensegrity mast among its
flooded roots.
Light and life. From the field station’s summit, with the sun at the player’s back, the patrol’s shadows fall
on the fog below and a glory rings one head only, the player’s own: a glory is light scattered back by small
droplets around the point opposite the sun, so each observer sees it around the shadow of their own head
[Laven, 2005]. Foxfire glows on the fallen logs, the light of fungi that, in at least one species, keep their
glow on a daily clock [Oliveira et al., 2015]. A rough-skinned newt crosses the trail and arches to show its
orange underside. The newts are defended by tetrodotoxin, and the garter snakes that eat them have evolved
resistance to it unevenly across the newts’ range [Brodie et al., 2002].
18

<!-- page 20 -->

8 How the claims are kept true
8.1 One source for every number
A single module, tools/facts.mjs, runs the games’ spliced geometry and the vendored code and computes
every number this paper and the repository’s notes state. The notes carry each number between invisible
markers that the module rewrites; this paper carries each as a token that the docxology/template renderer
replaces when it hydrates the manuscript [Friedman, 2026b]. The module also prints the data the figures
plot, so a figure and the sentence beside it come from the same computation, and the addresses the paper
prints, read from the repository’s citation file and its vendor lock.
A gate enforces the arrangement. In the paper no digit may be typed in prose; inside mathematics a single
digit is notation, as in
√
2 or the 1
4 of eq. 4, but a number of two or more digits, or a decimal, is a result and
must be a token. A fact the repository cannot compute, such as the date of the Cascadia earthquake, is a
token too, bound to its citation, and the gate fails if the paragraph that uses it does not cite that source.
Every citation must have a bibliography entry and every entry must be cited. Every display equation must
carry a label, so that it is numbered, and every cross-reference must name a label that is declared once: a
section, figure, table or equation, numbered by pandoc-crossref, or a definition or proposition, numbered by
the template’s formalism filter.
8.2 Local checks, no hosted service
The repository has no hosted workflow; nothing runs on a remote service and nothing is billed. Its checks
run on the author’s machine with Node and no packages to install. They confirm that both pages parse and
keep the rules of a single-page game, that the standalone pages and the spliced blocks match a fresh build,
that every copied file matches its lock, that the port reproduces the fixture, and each statement of sec. 5 and
sec. 6, as tbl. 3 lists.
Table 3: Each formal statement and the checks that hold the games’ code to it.
Statement
What the checks do
Definition 2
four unit rays that sum to zero and meet at the tetrahedral angle; random points
convert to quadrays with one zero and back exactly
Proposition 1
every node of the stillness lattice has a whole address, also after shifting by whole
periods; every strut steps by a neighbour move
Proposition 2
the port equals QuadMath on all 245 fixture tetrahedra and Bareiss’s determinant on
60 matrices; counts agree with eq. 1 on 400 random marks
Proposition 3
the projected moves generate the lattice of eq. 6; every lattice tetrahedron in the
fixture and every random mark counts whole
Proposition 4
QuadMath’s primitive tetrahedron, and the fractional counts among arbitrary integer
quadrays in its fixture against none among lattice tetrahedra
Proposition 5
the cube measured from ordinary volumes and again with eq. 4
Proposition 6
the gauge at the three stations; the triangles equilateral through the motion; the
shapes at the stations
Proposition 7
the gauge against an independent convex hull; the peak between the icosahedron and
the vector equilibrium; every gap skew between the stations, and the other fold
reading differently
Proposition 8
24 modules, each exactly 1
24 by eq. 4, 12 of each hand
Proposition 9
QuadMath’s embedding and the compass against QuadCraft on random points
A local CI script runs the same checks on a clean export of one commit, so uncommitted edits can neither
help nor hurt the verdict, and writes a receipt named for that commit outside the checkout. A pre-push hook
19

<!-- page 21 -->

runs it before every push. The records the checks read and write are listed in tbl. 4; the vendor lock is vendo
r/vendor.lock.json, the fixture tests/fixtures/quadmath.json, and the stamp sits beside the PDF in
output/pdf/.
Table 4: The records the checks rely on.
Record
Written by
Holds
Checked by
the vendor lock
the vendor script
each upstream commit, and each
copied file’s path and blob identifier
the tests, offline; the
CI, against upstream
clones
QuadMath’s fixture
the vendored
QuadMath
named, random and lattice
tetrahedra and integer determinants,
with the blob identifiers they came
from
the tests, against the
lock and the port
the PDF’s stamp
the build script
the PDF’s digest, its sources’ digest
and the template commit
the tests, by
recomputing the
sources’ digest
the screenshot
record
the capture script
each frame’s digest, the page it shows
and that page’s digest, the viewport
and what the scene reported
the tests, against the
images
the CI receipt
the CI script
commit, tree, verdict, checks passed
and failed, and the upstream check
kept outside the
checkout, one per
commit
8.3 The rendered paper
The paper is rendered by the docxology/template pipeline, which this repository joins as an external project
lane [Friedman, 2026b]. A build script draws the figures from the module’s data, writes the tokens and
hydrates the manuscript with the template’s own routine, runs the template’s render stage, and then reads
the render back out of the PDF: the title, no unresolved token or reference, every placed figure embedded,
sections and formal statements numbered in order, no missing glyph or undefined citation in the LaTeX log,
and every bibliography entry printed. It fails on a token left unresolved, which the template alone only warns
about.
The local checks cannot render, so the build ends by recording two digests beside the PDF: the PDF’s own,
and one over every source it was rendered from, the manuscript, the figure script, the screenshots, the tokens
and the figure data. The local checks recompute the second and compare both. A change to any of those
sources without a fresh render therefore fails the checks instead of leaving a stale PDF in place.
8.4 What is not checked here
The checks run without a browser. What only a browser shows, the drawing, the sound and the feel of the
controls, is exercised by hand through the test hooks each page exposes, which report the lattice, the marks
and the count, the gauge’s reading and the self-checks, among other things. The two frames of the games
in figs. 1, 2 are taken by a script, scripts/capture_screenshots.mjs, which opens each page in headless
Chrome at a fixed size, seeds the page’s random numbers and stops its animation loop before any of its code
runs, sets the scene through the page’s test hook in fixed time steps, and records each image’s digest beside
the digest of the page it shows. The checks hold the images to that record, but they cannot take the frames
again, which needs a browser and the network; and a frame is the same from run to run without always being
the same byte for byte. The copies of the games hosted as Claude artifacts are published by hand from the
same source files. No check, and no study, says what a player learns.
20

<!-- page 22 -->

9 Discussion
Showing instead of telling moves the burden of proof from the text to the code. A lesson can hedge; a brass
counter cannot. When the counter clicks out a volume, the only honest support for it is the computation
behind it, run where it can be inspected and tested against a source that did not come from the same hands.
Here that source is QuadMath’s own Python, run once to record its answers, and QuadCraft’s own bytes,
pinned by the hash Git gives them. The same discipline reaches the page: the paper states no number that
the games’ code did not compute, which is literate programming’s promise [Knuth, 1984] and the reproducible
paper’s [Claerbout and Karrenbach, 1992, Peng, 2011] applied to a game.
Two of the three results are known. That four lattice nodes always span a whole number of tetravolumes
(Proposition 3) is a fact of the lattice that QuadMath also records [Friedman, 2025], and the equal A modules
of Proposition 8 are Fuller’s [Fuller and Applewhite, 1975]; what the repository adds is a check that the games’
code agrees with them, and a short reason for each. The third, Proposition 7, is a property of a measurement.
The gauge reads the convex hull of the jitterbug’s vertices, and under the games’ parametrization that hull
grows on leaving the vector equilibrium before it shrinks. It says nothing about Fuller’s account of the
jitterbug [Fuller and Applewhite, 1975] or Verheyen’s analysis of its motion [Verheyen, 1989] beyond the
named stations they share; it says what the dial in the field station shows, and why the dial’s scale runs past
the vector equilibrium’s volume.
The games stop short in places. The jitterbug’s breathing ends at the octahedron rather than going on to
the tetrahedron. Nothing in the grove counts in A modules beyond the ants’ tetrahedron, and the lattice
is the only structure a player can measure. The two frames of the games in this paper are captured by
a script rather than drawn from the series the other figures plot, so the checks hold them to the script’s
record but cannot take them again without a browser. And the games have not been played by anyone under
study: whatever they teach, in the sense that Papert, Gee or Devlin would ask about [Papert, 1980, Gee,
2003, Devlin, 2011], is not known. Each of these is a place where the same discipline could reach further: a
measurement the player can make, computed by code the tests already hold to its source, or a question put
to players with the same care.
This paper describes release 0.5.1 of the repository, archived with its source on Zenodo (sec. 10).
21

<!-- page 23 -->

10 Availability
The games, their source, this paper and its build are public.
Table 5: Where to play, read and cite the work.
What
Where
Both games, in a browser
https://docxology.github.io/Cascadian_Synergetics/
The field station, which needs
WebGL
https://docxology.github.io/Cascadian_Synergetics/field-station/
The storybook
https://docxology.github.io/Cascadian_Synergetics/storybook/
Source code, tests, notes and
this manuscript
https://github.com/docxology/Cascadian_Synergetics
Release 0.5.1 with its paper
and source, on Zenodo
https://doi.org/10.5281/zenodo.24511763
The latest archived release
https://doi.org/10.5281/zenodo.24508082
QuadCraft
https://github.com/docxology/QuadCraft
QuadMath
https://github.com/docxology/QuadMath
QuadMath’s software and
manuscript, archived
https://doi.org/10.5281/zenodo.16887791
The rendering pipeline,
docxology/template [Friedman,
2026b]
https://github.com/docxology/template
To rebuild this paper, clone the repository beside a checkout of the template; the manuscript’s own README.md
lists what the build needs. From the repository’s root, the first command renders the paper and the second
runs the local checks:
python3 scripts/build.py
node tests/check.mjs
The repository, its games and this paper are under the MIT licence; the copied QuadCraft and QuadMath
files keep their Apache licence, whose text travels with them.
22

<!-- page 24 -->

References
Tom Ace.  Quadray formulas. http://www.minortriad.com/quadray.html, n.d.  Accessed 24 November 2026.
Brian F. Atwater, Satoko Musumi-Rokkaku, Kenji Satake, Yoshinobu Tsuji, Kazue Ueda, and David K.
Yamaguchi.  The Orphan Tsunami of 1700: Japanese Clues to a Parent Earthquake in North America.
Number 1707 in Professional Paper. U.S. Geological Survey, 2005.  doi: 10.3133/pp1707.
Erwin H. Bareiss.  Sylvester’s identity and multistep integer-preserving Gaussian elimination.  Mathematics of
Computation, 22(103):565–578, 1968.  doi: 10.1090/S0025-5718-1968-0226829-0.
Edmund D. Brodie, B. J. Ridenhour, and E. D. Brodie.  The evolutionary response of predators to dangerous
prey: hotspots and coldspots in the geographic mosaic of coevolution between garter snakes and newts.
Evolution, 56(10):2067–2082, 2002.  doi: 10.1111/j.0014-3820.2002.tb00132.x.
S. S. O. Burgess and T. E. Dawson.  The contribution of fog to the water relations of Sequoia sempervirens
(D. Don): foliar uptake and prevention of dehydration.  Plant, Cell & Environment, 27(8):1023–1034, 2004.
doi: 10.1111/j.1365-3040.2004.01207.x.
Scott Chacon and Ben Straub.  Pro Git.  Apress, Berkeley, CA, 2014.  doi: 10.1007/978-1-4842-0076-6.
Jon F. Claerbout and Martin Karrenbach.  Electronic documents give reproducible research a new meaning.  In
International Meeting for Applied Geoscience & Energy, pages 601–604. Society of Exploration Geophysicists,
1992.  doi: 10.1190/1.1822162.
J. H. Conway and N. J. A. Sloane.  Sphere Packings, Lattices and Groups.  Grundlehren der mathematischen
Wissenschaften. Springer New York, New York, 1999.  doi: 10.1007/978-1-4757-6568-7.
Todd E. Dawson.  Fog in the California redwood forest: ecosystem inputs and use by plants.  Oecologia, 117
(4):476–485, 1998.  doi: 10.1007/s004420050683.
Keith Devlin.  Mathematics Education for a New Era: Video Games as a Medium for Learning.  A K
Peters/CRC Press, 2011.  doi: 10.1201/b10816.
Amy C. Edmondson.  A Fuller Explanation.  Birkhäuser Boston, Boston, 1987.  doi: 10.1007/978-1-4684-7485-5.
Daniel Ari Friedman.  docxology/QuadMath: 0.1.  Zenodo, 2025.  URL https://doi.org/10.5281/zenodo.16887
791.  Software and manuscript, Apache-2.0.
Daniel Ari Friedman.  QuadCraft.  Git repository, https://github.com/docxology/QuadCraft, 2026a.  Software,
Apache-2.0.
Daniel Ari Friedman.  A template/ approach to reproducible generative research: Architecture and ergonomics
from configuration through publication.  Zenodo, 2026b.  URL https://doi.org/10.5281/zenodo.19139090.
Software and manuscript, v1; the render here used the template at its version 5.2.0.
R. Buckminster Fuller and E. J. Applewhite.  Synergetics: Explorations in the Geometry of Thinking.
Macmillan, New York, 1975.
James Paul Gee.  What video games have to teach us about learning and literacy.  Computers in Entertainment,
1(1):20, 2003.  doi: 10.1145/950566.950595.
Chris Goldfinger, C. Hans Nelson, Ann E. Morey, Joel E. Johnson, Jason R. Patton, Eugene B. Karabanov,
Julia Gutierrez-Pastor, Andrew T. Eriksson, Eulalia Gracia, Gita Dunhill, Randolph J. Enkin, Audrey
Dallimore, and Tracy Vallier.  Turbidite event history: Methods and implications for Holocene paleoseismicity
of the Cascadia subduction zone.  Professional Paper 1661-F, US Geological Survey, 2012.
Thomas Hales.  A proof of the Kepler conjecture.  Annals of Mathematics, 162(3):1065–1185, 2005.  doi:
10.4007/annals.2005.162.1065.
D. E. Knuth.  Literate programming.  The Computer Journal, 27(2):97–111, 1984.  doi: 10.1093/comjnl/27.2.97.
23

<!-- page 25 -->

Philip Laven.  How are glories formed?  Applied Optics, 44(27):5675, 2005.  doi: 10.1364/AO.44.005675.
Math4Wisdom.  Office of Synergetics Services.  Gallery, https://docs.superhuman.com/d/Math4Wisdom_d0
SvdI3KSto/Office-of-Synergetics-Services_suFScEwl, n.d.  Accessed 23 November 2026.
Anderson G. Oliveira, Cassius V. Stevani, Hans E. Waldenmaier, Vadim Viviani, Jillian M. Emerson,
Jennifer J. Loros, and Jay C. Dunlap.  Circadian control sheds light on fungal bioluminescence.  Current
Biology, 25(7):964–968, 2015.  doi: 10.1016/j.cub.2015.02.021.
Seymour Papert.  Mindstorms: Children, Computers, and Powerful Ideas.  Basic Books, New York, 1980.
Roger D. Peng.  Reproducible research in computational science.  Science, 334(6060):1226–1227, 2011.  doi:
10.1126/science.1213847.
Garry Rogers and Herb Dragert.  Episodic tremor and slip on the Cascadia subduction zone: The chatter of
silent slip.  Science, 300(5627):1942–1943, 2003.  doi: 10.1126/science.1084783.
Geir Kjetil Sandve, Anton Nekrutenko, James Taylor, and Eivind Hovig.  Ten simple rules for reproducible
computational research.  PLoS Computational Biology, 9(10):e1003285, 2013.  doi: 10.1371/journal.pcbi.10
03285.
Kenji Satake, Kunihiko Shimazaki, Yoshinobu Tsuji, and Kazue Ueda.  Time and size of a giant earthquake
in Cascadia inferred from Japanese tsunami records of January 1700.  Nature, 379(6562):246–249, 1996.
doi: 10.1038/379246a0.
Robert E. Skelton and Mauricio C. de Oliveira.  Tensegrity Systems.  Springer US, Boston, 2009.  doi:
10.1007/978-0-387-74242-7.
Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group.
Software citation principles.  PeerJ Computer Science, 2:e86, 2016.  doi: 10.7717/peerj-cs.86.
three.js authors.  three.js: JavaScript 3D library.  Git repository, https://github.com/mrdoob/three.js, 2021.
Software, MIT licence.
Kirby Urner.  An introduction to quadrays. http://www.grunch.net/synergetics/quadintro.html, 1997.  First
posted 7 October 1997, last updated 25 March 2000; accessed 24 November 2026.
H. F. Verheyen.  The complete set of Jitterbug transformers and the analysis of their motion.  Computers &
Mathematics with Applications, 17(1–3):203–250, 1989.  doi: 10.1016/0898-1221(89)90160-0.
Bret Victor.  Explorable explanations. https://worrydream.com/ExplorableExplanations/, 2011.  Dated 10
March 2011; accessed 24 November 2026.
24
