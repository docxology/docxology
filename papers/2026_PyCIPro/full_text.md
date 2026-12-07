# Full Text: py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds

> Extracted from `py-CIPro-manuscript.pdf`

---

## Page 1

py-CIPro: Exact geometry of
complete-intersection Calabi–Yau threefolds
Daniel Friedman
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.24352380
2026-11-18
Same Hodge numbers, different index gcds
The Riemann–Roch line-bundle index separates two matched CICY threefold records.
Shared Hodge numbers (h1, 1, h2, 1)
(3, 47)
Euler characteristic
−88
Cubic and Chern gcds
(2, 2, 2, 4)
CICY3 record 7626
Configuration degrees
ℙ1
0
0
1
1
ℙ3
1
1
1
1
ℙ3
1
1
1
1
Indices on H1, H2, H3
2
4
4
Index gcd dχ = 2
All ambient line-bundle indices are even
CICY3 record 7635
Configuration degrees
ℙ1
1
1
0
0
0
ℙ3
1
0
2
1
0
ℙ4
0
1
1
1
2
Indices on H1, H2, H3
2
4
5
Index gcd dχ = 1
Odd index at H3 · χ(X, X(H3)) = 5
Signatures across 7,868 non-product records
36
Cubic and Chern
50
+ repeated and diagonal
51
+ the index gcd
→
→
138 records with dχ > 1
dχ
Records
2
120
3
13
4
2
5
2
8
1
CIPro v1.0 CICY3 archive · Exact Python audit of the ambient divisor lattices

## Page 2

Contents
Abstract
2
1
Introduction
2
1.1
What a configuration determines . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
2
1.2
Why equations and counting units matter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
2
1.3
Reproducing the comparisons with py-CIPro
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
1.4
From configuration data to a backend result . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
1.5
Notation and method concordance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
1.6
Replaying an archive record and a method preset . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
2
Exact geometry from configuration data
5
2.1
Adjunction and ambient coeﬀicient extraction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
2.2
The quintic and bicubic as exact reference cases . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
2.3
Recovering the Euler characteristic from the cubic power sum . . . . . . . . . . . . . . . . . . . . . . .
7
2.4
Polarized Chern pairings and the Hilbert polynomial . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
2.5
The regular-sequence Hilbert series . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
3
An atlas of archived CICY presentations
9
3.1
Catalogue records, Hodge pairs, and product entries
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
3.2
Euler frequencies and concentration across Hodge pairs . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
3.3
Configuration shape and the archived favorability flag
. . . . . . . . . . . . . . . . . . . . . . . . . . .
9
3.4
How the weights change the archive summaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
4
Integral content of cubic and Chern pairings
13
4.1
Cubic and Chern divisibility across the archive
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
4.2
Repeated and diagonal evaluations of the cubic form . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4.3
Fixed divisor of the ambient line-bundle index . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
4.4
Full-lattice comparison of two rank-one threefolds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16
5
Exact line-bundle experiments
17
5.1
Restriction sequences and multiplication-map ranks . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
5.2
Quintic reference values and native bicubic coverage
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
5.3
Exact cohomology of a specified smooth bicubic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
5.4
Rank drops and paired cohomology jumps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
5.5
Free quotients and enumerative scope
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6
Evidence and reproduction
20
6.1
Verification by input and mathematical claim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
6.2
Release identity and reproducible entry points . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
6.3
Requirements for extending the comparisons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
7
Scope in the literature
22
7.1
Catalogue lineage and the unit of enumeration
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
7.2
Integral topology and the choice of polarization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
7.3
Rank strata, fixed charges, and generic cohomology . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
7.4
Index filters and spectrum tests in line-bundle searches . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
7.5
Research software and reproducible inputs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
Bibliography
26

## Page 3

py-CIPro
Complete-intersection geometry
Abstract
Two complete-intersection Calabi–Yau threefolds in the CIPro archive have the same Hodge numbers and four cubic
and Chern divisibilities. All ambient line-bundle indices on one are even, and a hyperplane bundle on the other has
index 5. We obtain the gcd over the entire ambient lattice by finite differences of the Riemann–Roch polynomial.
It refines the 50 earlier joint signatures to 51 across 7,868 non-product configurations. For two other threefolds of
Picard rank one, a difference in the cubic on primitive generators rules out a homeomorphism. We reproduce the
Euler characteristics and 51,606 second Chern pairings for the pinned catalogue of 7,890 presentations.
The relative frequency of a Hodge pair in that catalogue depends on the number of times it is presented. Giving each
non-product Hodge pair equal total weight shifts the median Euler characteristic from -40 to -62. We also compute
all four line-bundle cohomology dimensions on a specified smooth bicubic by rational multiplication-map ranks. At
48 of 289 charges, the dimensions differ from the generic benchmark while the index agrees. These examples identify
when a comparison requires the archive weights, the divisor lattice, or the defining equation. py-CIPro supplies the
native calculations, source records, and figure generators.
1
Introduction
Every ambient line-bundle index on CIPro record 7626 is even. On record 7635, the restricted hyperplane bundle
𝒪𝑋(0, 0, 1) has index 5.
The records share Hodge numbers (3, 47), Euler characteristic −88, and the same four
divisibilities of the cubic intersection and second Chern forms. For a line bundle pulled back through a free quotient,
its index upstairs equals the degree of the cover times its index downstairs. The index-5 bundle therefore fails the
necessary divisibility test for any even-degree free quotient of that threefold. Evenness on the first record leaves the
existence of a free action and the equivariance of a proposed bundle to be checked separately. [JamesGray-Physics,
2026, Anderson et al., 2014]
1.1
What a configuration determines
A complete-intersection Calabi–Yau (CICY) threefold is presented here by a matrix of equation degrees in a product
of projective spaces. Candelas and collaborators enumerated such presentations, and Green, Hübsch, and Lütken
computed their Hodge numbers. He and Candelas then asked how many of the matrices could be separated by
integral topology and used cubic cup products and Pontryagin pairings to distinguish manifolds that share Hodge
numbers. We follow that line of inquiry on the pinned CIPro archive. The degree matrix determines the intersection
tensor and second Chern pairings on the restricted hyperplane classes. Riemann–Roch combines the cubic and linear
terms into the line-bundle index. Finite differences give its fixed divisor, the gcd of its values on the entire lattice
generated by those restrictions. The differing gcds rule out an integral isomorphism of the two ambient lattices that
preserves both forms [Candelas et al., 1988, Green et al., 1989, He and Candelas, 1990, He et al., 2026, Hirzebruch,
1954]. The full audit appears in sec. 4.
For a comparison of the underlying manifolds, the ambient classes must be related to the full integral lattice. The
smooth complete intersections of degrees (3, 3) in P5 and (3, 2, 2) in P6 share Hodge pair (1, 73). In these two
cases integral weak Lefschetz makes the hyperplane class a primitive generator. Its cube evaluates to 9 and 12,
respectively. A homeomorphism would preserve the absolute value of that evaluation, so these two threefolds cannot
be homeomorphic. When ambient divisors miss classes or generate a subgroup of finite index, the same computation
gives a comparison of the supplied sublattices [Lefschetz, 1924, Wall, 1966, JamesGray-Physics, 2026]. The rank-one
contractions are given in Example 4.
1.2
Why equations and counting units matter
Giving every presentation equal weight yields a median Euler characteristic of −40 in the non-product archive. Giving
every recorded Hodge pair equal total weight shifts the median to −62. The first measure describes the result of
drawing a presentation uniformly, and the second describes drawing a Hodge pair uniformly. For an embedding-
sensitive quantity, such as the degree of a selected ample class, the choice of presentation also fixes which class is
selected. A published ineffective split produces a different all-ones Hilbert polynomial for the same deformation type
[Anderson et al., 2017]. The census and the split calculation appear in sec. 3 and sec. 7, respectively.
A degree matrix can also hide a jump when the equations vary. For 𝒪𝑋(3, −3) on the bicubic, the line-bundle index
is zero throughout the smooth family. The middle Koszul map has rank ten on the generic smooth member and rank
2

## Page 4

py-CIPro
Complete-intersection geometry
three on the specific smooth equation used here. Its kernel and cokernel give ℎ1 = ℎ2 = 7 on that member, whereas
both dimensions vanish generically. Individual dimensions are required in heterotic line-bundle searches that use the
index to screen net chirality and then test whether particular multiplets are present. The native rank experiment
gives exact dimensions for one specified bicubic and charge grid. In higher codimension the Koszul computation may
also require higher differentials [Constantin and Lukas, 2019, Wang, 2026, Anderson et al., 2014]. Example 7 gives
the exact example.
1.3
Reproducing the comparisons with py-CIPro
CIPro supplies the published Wolfram Language functions and pinned data. This study adds a Python interface,
native implementations on documented domains, and an independent integer audit that reconstructs quantities from
degree matrices. The manuscript links each aggregate to its defining population and each equation-specific result
to its coeﬀicients and charge. The dashboard exposes source records and replays the selected native computations.
sec. 6 records the upstream archive and the independent checks [Anderson et al., 2026, JamesGray-Physics, 2026].
Table 1: Execution paths in py-CIPro. The browser starts in Python mode. Direct construction of CIPro() defaults to
Wolfram. Set the library backend explicitly to reproduce a native run.
Selection
Execution and prerequisites
Python
Runs the documented native domain, including the text archive. Reports a typed
unsupported-domain error when applicable.
Wolfram
Loads the pinned release in an activated local Wolfram kernel. The Python API preserves kernel
output, messages, and WXF.
Auto
Tries the native implementation and retries the original request through Wolfram on a native
unsupported-domain outcome. Argument and computation errors propagate directly.
1.4
From configuration data to a backend result
A geometry is a mapping containing ambient dimensions and configuration degrees. Defining equations, line-bundle
sums, and symmetry generators can be added as needed. In the original API, CIProp requests properties and their
prerequisites, while CIMod constructs modified objects or operation-specific results. In Python these correspond to
property and modify. The call and call_result methods address public functions by name. Full property results
can include both the input and additional fields [Anderson et al., 2026, JamesGray-Physics, 2026]. To recompute an
invariant independently of the archive, construct a fresh association from DimPs and Conf. A populated association
can reuse its precomputed keys.
The Python path uses native integers and SymPy for exact algebra [Meurer et al., 2017]. Keyword options retain
the spelling of the exported interface. For the Wolfram path, mappings become associations, lists become lists, and
keyword names become string-keyed options. Wolfram Expression Format (WXF) preserves symbolic heads and
exact rationals across transport. The diagnostic result includes messages and printed output, which can be material
when reproducing a failed or partially evaluated symbolic computation [Wolfram Research, a].
The released catalog contains 162 entries across public functions, keys for properties, and keys for modifications.
Python registers 148 of these in supported domains. Several keys call shared operations. tbl. 2 counts the registered
entries, and the language guides define their mathematical domains.
Table 2: Method concordance measured from the pinned release and the native dispatch registries. One released name or
dispatch key contributes one entry. The 14 remaining entries use the Wolfram library.
Interface
CIPro v1.0
Native Python
Wolfram-only
Public functions
100
88
12
Property keys
50
48
2
Modification keys
12
12
0
1.5
Notation and method concordance
The notation in tbl. 3 follows the mathematical inputs. tbl. 4 identifies the corresponding release calls and Python
replay paths. In the table, g is an association that contains the required inputs, and ci is a CIPro(backend="pyth
3

## Page 5

py-CIPro
Complete-intersection geometry
on") client. Use fresh associations when checking a calculation against a stored field.
Table 3: Geometric notation used in the computations. The CIPro key Mu gives the integrating polynomial ∏𝑎𝐷𝑎. The
trilinear 𝜇in this manuscript evaluates three divisor classes.
Notation
Mathematical meaning and input
𝐴, 𝑋, (𝑛𝑖), 𝑄= (𝑞𝑖𝑎)
Ambient product, complete intersection, factor
dimensions, and configuration matrix. Rows index
factors and columns index equations. See eq. 1.
𝐻𝑖, 𝐷𝑎, 𝐹
Restricted hyperplane class, ambient degree class of
equation 𝑎, and a specified defining polynomial when
there is one equation.
𝜇, 𝑑𝑖𝑗𝑘, 𝜆, 𝑇𝑖
Trilinear cup product, its evaluations on the 𝐻𝑖, second
Chern functional, and its evaluations on the 𝐻𝑖. See
eq. 14.
𝜌𝑋, 𝐿𝑋
First Pontryagin evaluation on the full integral second
cohomology. For 𝑐1(𝑇𝑋) = 0, 𝜌𝑋= −2𝜆on the ambient
lattice. See eq. 34.
𝐿, 𝑆, (𝑔3, 𝑔2)
Integral image of ambient classes, its saturation in the
free second cohomology, and the cubic and second
Chern content. See eq. 17.
𝑑1, 𝑑2, 𝑑3, 𝑑𝑝
Contents of all cubic evaluations, repeated-argument
evaluations, diagonal evaluations, and second Chern
evaluations. Here 𝑑1 = 𝑔3 and 𝑑𝑝= 𝑔2. See eq. 19.
𝑑𝜒
Fixed divisor of the line-bundle index over the supplied
integral lattice. See eq. 20.
ℒ, ℓ, 𝑉, 𝑇
All-ones line bundle, its first Chern class, its cubic
degree, and its second Chern pairing. See eq. 7.
𝐿k, ℎ𝑞, 𝜒(𝑋, 𝐿k)
Ambient line bundle restricted to 𝑋, its degree-𝑞
cohomology dimension, and its index. In the API one
charge vector is one column of LBS. See eq. 24.
𝑀(𝑎,𝑏)(𝐹), 𝑟2, 𝛿(𝑎, 𝑏)
Middle Koszul multiplication map at the bicubic charge,
its rank, and the paired dimension excess over the
generic member. See eq. 29 and eq. 32.
Table 4: Concordance for the calculations in this manuscript. Each displayed call uses the spelling in the pinned CIPro release.
Python research calculations derive additional quantities from the inputs alongside the native method dispatch. [Anderson
et al., 2026, JamesGray-Physics, 2026]
Quantity or formula
Released CIPro call
Python route and evidence
Configuration and Hodge pair
Data["Cicy3", id]
ci.Data("Cicy3", id) reads the
released fields. The atlas uses the
original row IDs and filters in sec. 3.
Dimension and canonical class, eq. 1
CIProp[g, {"CIDim", "CY",
"K"}]
ci.property with the same keys.
Use DimPs and Conf as defining
inputs.
Chern classes and Euler, eq. 5 and
eq. 6
CIProp[g, {"CPoly", "C",
"Euler"}]
ci.property with the same keys.
The independent ring audit
compares the stored Euler scalar
and ordered second Chern pairings.
Intersection tensor and content,
eq. 15
CIProp[g, "ISec"] supplies the
tensor
ci.property(g, "ISec") gives the
tensor. The content audit pairs it
with the Chern evaluations via a
separate integer calculation.
4

## Page 6

py-CIPro
Complete-intersection geometry
Quantity or formula
Released CIPro call
Python route and evidence
Multigraded quotient series, eq. 10
HilbertSeries[g]
ci.HilbertSeries(g) evaluates the
rational expression and supports
documented coeﬀicient requests.
Line-bundle index, eq. 24
CIProp[g, "IndLBS"]
ci.property(g, "IndLBS")
computes the index in the supported
domain. The cohomology sweeps
compare it with the index formula.
Individual dimensions, eq. 29
CIMod[g, "CohLBS"]
ci.modify(g, "CohLBS") covers
documented native cases. The
specified bicubic study
independently computes rational
map ranks.
Archive weights and content cells,
eq. 11 and fig. 6
Data supplies records
The dashboard research replays
derive exact rational weights or
integer divisibilities from those
records.
1.6
Replaying an archive record and a method preset
Start py-cipro-dashboard and open the loopback address printed by the launcher. Select archive record 7890 and
compute CIDim, CY, and Euler from the configuration association. For this quintic the results are 3, true, and −200.
The record inspector identifies which values were computed and which were read from the archive. In the method lab,
load and edit a preset, run the method, and inspect scalar, numeric matrix, or symbolic results. Symbolic arguments
use a constrained JSON representation for symbols, indices, rationals, and arithmetic. The result identifies the actual
backend, including when Auto resolves in Python. Procedural details and individual supported domains are in the
repository’s dashboard guide and Python/Wolfram concordance.
The computation below also records the backend without a browser. The association contains only the defining data.
from py_cipro import CIPro
quintic = {"DimPs": [4], "Conf": [[5]]}
with CIPro(backend="python") as ci:
result = ci.call_result(
"CIProp", quintic, ["CIDim", "CY", "Euler"]
)
assert result.backend == "python"
assert (result.value["CIDim"], result.value["CY"],
result.value["Euler"]) == (3, True, -200)
2
Exact geometry from configuration data
Definition 1 (Regular projective configuration). Let 𝐴= ∏
𝑚
𝑖=1 ℙ𝑛𝑖over ℂand let 𝐻𝑖denote the ambient
hyperplane classes. A configuration 𝑄= (𝑞𝑖𝑎) with nonnegative integer entries specifies 𝑟equations: column 𝑎gives
a section of 𝒪𝐴(𝑞1𝑎, … , 𝑞𝑚𝑎) with divisor class 𝐷𝑎= ∑𝑖𝑞𝑖𝑎𝐻𝑖. A regular configuration in this paper means a choice
of such sections cutting out a complete intersection 𝑋of codimension 𝑟, with smoothness stated when required.
The Python association encodes the 𝑛𝑖in DimPs and the 𝑞𝑖𝑎in Conf. Dimensions computed from CIDim therefore
express an expected dimension until the codimension condition is established. Degenerate sections, singular members,
and generalized complete intersections defined in stages require separate geometric arguments [Anderson et al., 2026,
2016].
5

## Page 7

py-CIPro
Complete-intersection geometry
2.1
Adjunction and ambient coeﬀicient extraction
Proposition 1 (Adjunction and normal bundle). For smooth 𝑋as in Definition 1, the normal bundle splits as
⨁
𝑟
𝑎=1 𝒪𝐴(𝐷𝑎)|𝑋. Its canonical bundle and total Chern class are
𝐾𝑋≃𝒪𝐴((∑
𝑎
𝑞𝑖𝑎−𝑛𝑖−1)
𝑚
𝑖=1
) ∣𝑋,
𝑐(𝑇𝑋) = ∏𝑖(1 + 𝐻𝑖)𝑛𝑖+1
∏𝑎(1 + 𝐷𝑎)
∣
𝑋
.
(1)
To derive eq. 1, the Euler sequence gives the numerator for each projective factor. The tangent-normal sequence
divides this total Chern class by that of the split normal bundle. Taking determinants of the dual sequence gives
the canonical bundle [Fulton, 1998, Anderson et al., 2026]. If ∑𝑎𝑞𝑖𝑎= 𝑛𝑖+ 1 for every row, 𝐾𝑋is trivial. The CY
result tests this row equality. It cannot determine whether a specified set of equations is smooth, connected, or of
expected codimension.
Proposition 2 (Ambient integration). With the Chow grading deg 𝐻𝑖= 1 and 𝑑= dimℂ𝑋, a homogeneous
class 𝑝of degree 𝑑in the ambient-induced classes satisfies
∫
𝑋
𝑝|𝑋= [𝐻𝑛1
1 ⋯𝐻𝑛𝑚
𝑚] 𝑝(𝐻1, … , 𝐻𝑚)
𝑟
∏
𝑎=1
𝐷𝑎.
(2)
Each regular equation contributes its divisor class to the fundamental cycle. Pushing the restricted integrand into
𝐴multiplies it by [𝑋] = ∏𝑎𝐷𝑎. The ring ℤ[𝐻1, … , 𝐻𝑚]/(𝐻𝑛𝑖+1
𝑖
) has a single normalized top monomial, which
proves eq. 2 and gives a sparse integer algorithm for contractions [Fulton, 1998]. In the implementation, each factor
(1+𝐷𝑎)−1 in eq. 1 only needs powers through degree 𝑑. Applying Proposition 2 to 𝑐𝑑(𝑇𝑋) gives the topological Euler
characteristic by Chern–Gauss–Bonnet. Applying it to a degree-𝑑product of hyperplane classes gives intersection
numbers. For a threefold, these contractions give 𝑑𝑖𝑗𝑘= ∫𝑋𝐻𝑖𝐻𝑗𝐻𝑘and 𝑐2,𝑖= ∫𝑋𝑐2(𝑇𝑋)𝐻𝑖.
Lemma 1 (Euler characteristic for the threefold Hodge diamond).
For a smooth connected projective
threefold with trivial canonical bundle and ℎ1,0 = ℎ2,0 = 0, Hodge symmetry and Serre duality give
𝜒(𝑋) = 2(ℎ1,1 −ℎ2,1).
(3)
Indeed, ℎ3,0 = ℎ0,3 = 1 implies 𝑏3 = 2 + 2ℎ2,1. The even Betti numbers are 𝑏0 = 𝑏6 = 1 and 𝑏2 = 𝑏4 = ℎ1,1, and
𝑏1 = 𝑏5 = 0. Their alternating sum proves Lemma 1. The assumptions hold for the smooth ample hypersurfaces used
below by weak Lefschetz and adjunction. Product geometries can have different vanishings, as discussed in sec. 3
[Green et al., 1989, Lazarsfeld, 2004].
2.2
The quintic and bicubic as exact reference cases
Example 1 (The quintic in projective four-space). For 𝑄= (5), dim 𝑋= 4 −1 = 3 and eq. 1 expands to
1 + 10𝐻2 −40𝐻3 through degree three. By eq. 2, ∫𝑋𝐻3 = 5. Hence ∫𝑋𝑐2𝐻= 50 and 𝜒(𝑋) = −200. Weak Lefschetz
gives ℎ1,1 = 1, so eq. 3 gives ℎ2,1 = 101.
Example 2 (The bicubic in a product of projective planes).
For 𝑄= (3, 3)T in ℙ2 × ℙ2, the nonzero
ambient-induced triples are ∫𝑋𝐻2
1𝐻2 = ∫𝑋𝐻1𝐻2
2 = 3. In the ambient quotient ring,
𝑐2(𝑇𝑋) = 3𝐻2
1 + 9𝐻1𝐻2 + 3𝐻2
2,
𝑐3(𝑇𝑋) = −27(𝐻2
1𝐻2 + 𝐻1𝐻2
2).
(4)
The classes in eq. 4 give 𝑐2,1 = 𝑐2,2 = 36 and 𝜒(𝑋) = −162. Weak Lefschetz gives ℎ1,1 = 2, and eq. 3 gives ℎ2,1 = 83.
6

## Page 8

py-CIPro
Complete-intersection geometry
Table 5:
Reference data checked by an independent integer-polynomial calculation for the quintic and bicubic.
Hodge
numbers use weak Lefschetz and eq. 3. The calculated Hodge numbers and Euler characteristics agree with the archived fields.
Fixture
Record
(ℎ1,1, ℎ2,1)
𝜒(𝑋)
∫𝑋𝑐2𝐻𝑖
Triples
Quintic
7890
(1, 101)
-200
50
𝑑111 = 5
Bicubic
7884
(2, 83)
-162
36, 36
𝑑112 = 3,
𝑑122 = 3
The integer-ring computation in scripts/check_intersections.py checks tbl. 5 without invoking the native
characteristic-class routines. It asserts agreement with the released Hodge and Euler fields for the two chosen rows.
These checks exercise Chern and intersection signs and normalizations before extending the Euler calculation to the
complete archive.
2.3
Recovering the Euler characteristic from the cubic power sum
Corollary 1 (Cubic power sums for a threefold). Suppose 𝑋has complex dimension three and 𝑐1(𝑇𝑋) = 0.
Then eq. 2 gives
3𝜒(𝑋) = [𝐻𝑛1
1 ⋯𝐻𝑛𝑚
𝑚] (∑
𝑖
(𝑛𝑖+ 1)𝐻3
𝑖−∑
𝑎
𝐷3
𝑎)
𝑟
∏
𝑎=1
𝐷𝑎.
(5)
For formal Chern roots 𝛼𝑗, Newton’s identity reads 𝑝3 = ∑𝑗𝛼3
𝑗= 𝑐3
1 −3𝑐1𝑐2 + 3𝑐3. The power sum is additive
for exact sequences, including the ambient Euler sequences and the tangent-normal sequence in Proposition 1. It
therefore gives the cubic in eq. 5 when 𝑐1(𝑇𝑋) = 0. The computation multiplies sparse integer polynomials, discards
terms outside the ambient exponent bounds, and checks that the final coeﬀicient is divisible by three. The released
Hodge and Euler fields are withheld as inputs to this calculation. Agreement with the archive is checked by record
ID after each computation [Fulton, 1998].
2.4
Polarized Chern pairings and the Hilbert polynomial
Proposition 3 (Ambient Chern pairings). For the regular Calabi–Yau threefold in Proposition 1, let 𝑇𝑖=
∫𝑋𝑐2(𝑇𝑋)𝐻𝑖. Then
2𝑇𝑖= [𝐻𝑛1
1 ⋯𝐻𝑛𝑚
𝑚] 𝐻𝑖(∑
𝑎
𝐷2
𝑎−∑
𝑗
(𝑛𝑗+ 1)𝐻2
𝑗) ∏
𝑎
𝐷𝑎.
(6)
The second power sum is 𝑝2 = 𝑐2
1 −2𝑐2. Apply the ambient Euler sequences and subtract the normal-bundle terms.
Since 𝑐1(𝑇𝑋) = 0, the resulting expression is −2𝑐2(𝑇𝑋). The coeﬀicient formula follows from eq. 2. [Fulton, 1998,
Anderson et al., 2026]
Definition 2 (The all-ones polarization). Let ℒ= 𝒪𝐴(1, … , 1)|𝑋and write ℓ= 𝑐1(ℒ). Its degree and second
Chern pairing are
𝑉= ∫
𝑋
ℓ3,
𝑇= ∫
𝑋
𝑐2(𝑇𝑋)ℓ= ∑
𝑖
𝑇𝑖.
(7)
The line bundle ℒis very ample. It is the restriction of the hyperplane line bundle for the Segre embedding of the
ambient product.
Corollary 2 (Hilbert polynomial at the chosen polarization). For a smooth threefold with trivial canonical
bundle, Riemann–Roch and Kodaira vanishing give
ℎ0(𝑋, ℒ⊗𝑡) = 𝜒(𝑋, ℒ⊗𝑡) = 2𝑡3𝑉+ 𝑡𝑇
12
(𝑡∈ℤ>0).
(8)
The degree-three term of ch(ℒ⊗𝑡) Td(𝑇𝑋) gives the polynomial. Ampleness eliminates the higher cohomology at
positive powers. See Proposition 9 for the unrestricted index. Each 𝐻𝑖also passes the corresponding integral index
congruence, 2 ∫𝑋𝐻3
𝑖+ 𝑇𝑖≡0 (mod 12). [Hirzebruch, 1954, Lazarsfeld, 2004]
7

## Page 9

py-CIPro
Complete-intersection geometry
Corollary 3 (Euler invariants of a smooth polarized divisor). For a smooth member 𝑌of the linear system
|ℒ|, its topological Euler characteristic and holomorphic Euler characteristic are
𝜒top(𝑌) = 𝑉+ 𝑇,
𝜒(𝑌, 𝒪𝑌) = 2𝑉+ 𝑇
12
.
(9)
Adjunction gives 𝑐1(𝑇𝑌) = −ℓ|𝑌and 𝑐2(𝑇𝑌) = (𝑐2(𝑇𝑋) + ℓ2)|𝑌. Integration over 𝑌gives the first identity, and
the Todd genus of the surface gives the second. A general member is smooth by very ampleness and Bertini. Carta,
Mininno, and Shukla use the same two contractions on coordinate and ample divisor classes to study divisor Hodge
data. The pairing (𝑉, 𝑇) in this audit refers to the single all-ones class. [Hirzebruch, 1954, Lazarsfeld, 2004, Carta
et al., 2022]
The quadratic audit reconstructs the ordered Chern pairing vector for each configuration using eq. 6. The script
first multiplies the defining divisor classes in the truncated ambient ring. It then reads the exponent complement
needed for each cubic contraction. Only after finding the pairings does it compare them with the released second
Chern component. All 7,890 configurations match, for 51,606 ordered pairings. The row-level receipt also records
𝑉, 𝑇, and the exact index at 𝑡= 1 for every configuration. The audit’s comparison is with the pinned release data.
[JamesGray-Physics, 2026]
Example 3 (One Hodge pair with different polarized Hilbert data). The 354 non-product archive records
at the modal Hodge pair (9, 21) give 185 distinct (𝑉, 𝑇) values under Definition 2. For example, record 1258 has
𝑉= 270, 𝑇= 144, and 𝜒(𝑋, ℒ) = 57. Record 1203 gives 𝑉= 2088, 𝑇= 288, and 𝜒(𝑋, ℒ) = 372. This is a
comparison of selected polarizations, which depend on the presentations.
Figure 1:
Polarized degrees and Chern pairings from the exact archive audit.
(A) Hexagons group 7,868 non-product
presentations by the degree 𝑉and pairing 𝑇defined in eq. 7. The degree axis and color count are logarithmic. (B) One point
per distinct (𝑉, 𝑇) within the modal Hodge pair. Marker area and color increase with the number of represented records. The
highlighted IDs attain the minimum and maximum index at the chosen polarization in that Hodge group.
fig. 1 conditions on a Hodge pair to hold fixed the Euler characteristic while comparing the chosen polarizations across
records. An isomorphism carrying one chosen polarization to another preserves the Hilbert polynomial in eq. 8. Its
cubic and linear coeﬀicients recover the pair (𝑉, 𝑇), so each of the 185 observed pairs corresponds to a distinct Hilbert
polynomial. The oriented classification statement for the underlying six-manifold appears in Proposition 11.
8

## Page 10

py-CIPro
Complete-intersection geometry
2.5
The regular-sequence Hilbert series
When the defining polynomials form a regular sequence in the multigraded ambient polynomial ring, the Koszul
resolution gives the Hilbert series of its quotient:
Hilb(t) = ∏𝑎(1 −t𝑄𝑎)
∏𝑖(1 −𝑡𝑖)𝑛𝑖+1 ,
t𝑄𝑎= ∏
𝑖
𝑡𝑞𝑖𝑎
𝑖
.
(10)
This follows by adding alternating series of the graded free modules in the resolution. The denominator counts
ambient monomials.
The numerator implements the degree shifts of the relations.
For example, eq. 10 on the
quintic becomes (1 −𝑡5)/(1 −𝑡)5. A Hilbert-series coeﬀicient in the specified quotient and the dimension of a sheaf
cohomology group answer different questions in general multidegrees. The Koszul terms give a way to compare them
under vanishing hypotheses [Anderson et al., 2026, Constantin and Lukas, 2019].
3
An atlas of archived CICY presentations
3.1
Catalogue records, Hodge pairs, and product entries
The archive is the textual CIProData/Cicy3 member of CIPro v1.0. The loader checks both the release ZIP and
member digests and parses the data without evaluating Wolfram source code. It validates the ID sequence, matrix
shape, inferred ambient dimensions, and the stored Euler relation.
The archive carries one row per published
presentation, with the matrix and IDs alongside H11, H21, Euler, Favour, and IsProduct [JamesGray-Physics, 2026,
Candelas et al., 1988]. Its display dimensions 𝑛𝑖= ∑𝑎𝑞𝑖𝑎−1 are inferred by the Calabi–Yau row equation in
Proposition 1. This makes a row-sum equality calculated on those inferred dimensions an internal consistency check.
A general user-supplied configuration needs its ambient dimensions as separate input.
Definition 3 (Units counted by the atlas). A presentation count weights every released configuration ID
once. A non-product Hodge-pair count weights every distinct stored pair (ℎ1,1, ℎ2,1) once after omitting the
rows flagged IsProduct. A pair’s multiplicity is the number of non-product IDs with that pair.
There are 7,890 released rows. The 22 product rows carry the stored placeholder (0, 0) and contribute 𝜒= 0 to the
presentation-level Euler distribution. The remaining 7,868 rows contribute 265 distinct Hodge pairs. The historical
classification and Hodge computation give the lineage of the records. The Oxford distribution and CIPro release are
separate data sources, and the present denominators bind to the latter [Candelas et al., 1988, Green et al., 1989,
University of Oxford, Theoretical Physics, JamesGray-Physics, 2026].
An individual Hodge pair fixes the Calabi–Yau threefold Euler number under the hypotheses of Lemma 1. Comparing
diffeomorphism types of six-manifolds requires additional information, including integral cubic and Pontryagin data
under the relevant classification hypotheses. A multidegree matrix also specifies a presentation, which matters when
selecting an ambient basis. The census keeps distinct row IDs even when they share a Hodge pair [Wall, 1966, He
and Candelas, 1990].
3.2
Euler frequencies and concentration across Hodge pairs
fig. 2 plots the distinct non-product Hodge pairs with their frequencies and displays the Euler counts for the whole
archive. The archive has 70 distinct Euler values, from −200 to 0. The median is −40, and the mode −32 appears
in 613 records. Of the 52 zero records, 30 are non-products. The stored fields satisfy eq. 3 arithmetically on all 7,890
records, including the placeholder rows. The degree matrices independently give 7,890 exact scalar Euler matches
by eq. 5.
42 of the non-product pairs appear exactly once. The ten largest pair counts cover 2,419 presentations, and 21 pairs
suﬀice to account for at least half the records when ordered by decreasing count. fig. 3 shows the concentration and
the distribution of pair sizes. These sizes determine the weights in eq. 11.
3.3
Configuration shape and the archived favorability flag
Write matrix shape as (𝑚, 𝑟), with one row per ambient factor and one column per equation. fig. 4 compares this
two-dimensional shape distribution with the frequency of the archive’s Favour flag by ambient factor count. The
9

## Page 11

py-CIPro
Complete-intersection geometry
Figure 2: Hodge coordinates and the discrete Euler distribution. (A) Each point is one of 265 recorded pairs among 7,868
non-product presentations. Color and marker area give the record multiplicity on a logarithmic scale. The bicubic and quintic
identify the independently computed fixtures in tbl. 5. (B) Each bar counts one exact stored Euler value across all 7,890
presentations. The dashed line marks the median. Products contribute only to the zero bar. The archive is treated as a finite
census, so the counts have no sampling error bars.
Figure 3: Concentration of recorded Hodge pairs in the non-product catalog. The cumulative curve ranks pairs by decreasing
presentation multiplicity and shows the resulting share of 7,868 records against a dashed equal-weight reference. The distri-
bution panel bins the 265 pairs by how many times they occur. Each pair contributes once to that histogram. The figure
excludes the product placeholder and uses exact finite-catalog counts.
10

## Page 12

py-CIPro
Complete-intersection geometry
modal shape is (7, 8) with 647 records. The archive marks 4,874 rows favorable, accounting for 61.9% of the non-
product records. The fractions in the figure use the entire non-product subset in each group, including the flagged
and unflagged presentations.
Favorability concerns whether ambient divisor classes generate the divisor classes of 𝑋in the given presentation. A
geometry can admit multiple presentations, and the positive span of the inherited divisors is a separate Kähler-cone
question. The comparisons use the released flag as stored for each row [Anderson et al., 2017, Gray and Wang, 2022].
Figure 4: Configuration shape and released favorability flags. The shape panel counts all 7,890 presentations by number of
ambient factors and number of defining equations. Color shows the cell count on a logarithmic scale. The flag panel groups
7,868 non-product presentations by ambient factor count and displays the fraction flagged favorable in each group. The group
counts give the denominators. Light gray shape cells denote absence from this release.
3.4
How the weights change the archive summaries
Definition 4 (Two measures on the same archive). Let 𝑁count the non-product rows, 𝐾count their distinct
Hodge pairs, and 𝑛𝑝be the multiplicity of pair 𝑝. A non-product row 𝑖with pair 𝑝(𝑖) receives one of two probability
weights.
𝜋pres(𝑖) = 1
𝑁,
𝜋pair(𝑖) =
1
𝐾𝑛𝑝(𝑖)
.
(11)
The first measure selects a presentation uniformly. The second selects a pair uniformly and then chooses one of its
presentations uniformly. This gives each pair total mass 1/𝐾and retains every row’s geometry and flags. Euler
characteristic is a function of the Hodge pair, so its cumulative share under equal pair weights is the fraction of pairs
at or below the threshold. The pooled favorability share under those weights instead averages the flag fraction within
each pair. For either measure, let 𝐺𝜋(𝑥) be the cumulative Euler share and let 𝑞𝜋be the lower median.
𝐺𝜋(𝑥) = ∑
𝑖∶𝜒𝑖≤𝑥
𝜋(𝑖),
𝑞𝜋= min{𝑥∈{𝜒𝑖} ∶𝐺𝜋(𝑥) ≥1
2}.
(12)
The non-product median shifts from −40 to −62 when pairs get equal weight. At 𝜒= −58, the cumulative shares
11

## Page 13

py-CIPro
Complete-intersection geometry
are 19.27% for presentations and 55.09% for pairs. The largest absolute gap is 35.83 percentage points, computed
before rounding either share. Panel A in fig. 5 shows the full discrete distributions.
The flag also changes across records of the same pair. The archive contains 130 uniformly flagged pairs, 57 uniformly
unflagged pairs, and 78 pairs with both flag values. The mixed pairs account for 29.43% of distinct non-product
pairs. The most common pair, (9, 21), has 168 flagged presentations among 354 and spans 5–9 ambient factors.
Proposition 4 (Decomposing the pooled flag difference).
For 𝑠= pres, pair, let 𝑤𝑠
𝑚be the probability
mass at 𝑚ambient factors and let 𝑓𝑠
𝑚be the flagged share conditional on 𝑚.
Set̄ 𝑓𝑚= (𝑓pres
𝑚
+ 𝑓pair
𝑚
)/2 and̄
𝑤𝑚= (𝑤pres
𝑚
+ 𝑤pair
𝑚)/2. Then
∑
𝑚
𝑤pair
𝑚𝑓pair
𝑚
−∑
𝑚
𝑤pres
𝑚𝑓pres
𝑚
= ∑
𝑚
(𝑤pair
𝑚
−𝑤pres
𝑚)̄𝑓𝑚
+ ∑
𝑚̄
𝑤𝑚(𝑓pair
𝑚
−𝑓pres
𝑚
).
(13)
Expansion within each 𝑚cancels the two cross products.
The identity assigns the difference to ambient-factor
composition and within-group rates symmetrically [Kitagawa, 1955].
Under equal pair weights the pooled flagged share rises from 61.95% to 64.74%, a change of +2.79 percentage points.
The conditional share falls at ambient factor counts 4, 5, 6, 7, 8, 9, 10, 11. The change in weights gives +11.50 points,
and the change in within-group rates gives -8.71 points through eq. 13. The different composition accounts for the
direction of the pooled change. These are exact comparisons of two measures on the same finite archive. The last
ambient-factor group has 3 rows, which helps explain the limits of comparisons at the edge of the record distribution.
In the dashboard, a selected record exposes its degree matrix, dimensions, and flags, linking aggregate atlas marks
to inputs for another calculation. The weighted summaries above use the non-product rows of the released threefold
census. The upstream distribution also includes fourfolds, alternative presentations, symmetry actions, and model-
building data [Anderson et al., 2026, Gray et al., 2013, 2014b,a, Candelas et al., 2018].
12

## Page 14

py-CIPro
Complete-intersection geometry
Figure 5: Sensitivity of the non-product archive to the unit of counting. (A) Cumulative Euler shares under the two measures.
The bracket marks the largest absolute difference on the archived Euler support. (B) Share of total weight at each ambient
factor count. (C) Flagged share conditional on ambient factor count under either measure. (D) Ambient composition, within-
group, and net changes in the pooled flagged share in percentage points. The complete group denominators and rational
weights are preserved in the analysis data.
4
Integral content of cubic and Chern pairings
The intersection form and the second Chern functional in Proposition 11 contain more information than the Hodge
pair.
He and Candelas compared these forms for complete-intersection threefolds.
He, Yao, and Yau use four
divisibility invariants to compare intersection data. The census evaluates these invariants on the integral image
supplied by each CIPro configuration, with fig. 6 displaying the joint distribution of tensor and Chern content. [He
and Candelas, 1990, He et al., 2026, JamesGray-Physics, 2026]
Definition 5 (Content of the ambient cubic and Chern functional). Let 𝐿be the image of 𝐻2(𝐴, ℤ) in
𝐻2(𝑋, ℤ)/torsion, with generators the restrictions of the ambient hyperplane classes 𝐻𝑖. For the symmetric trilinear
cup product 𝜇(𝑥, 𝑦, 𝑧) = ∫𝑋𝑥𝑦𝑧and linear functional 𝜆(𝑥) = ∫𝑋𝑐2(𝑇𝑋)𝑥, define 𝑔3 and 𝑔2 as the nonnegative
generators of the ideals
𝑔3ℤ= ⟨𝜇(𝑥, 𝑦, 𝑧) ∶𝑥, 𝑦, 𝑧∈𝐿⟩,
𝑔2ℤ= ⟨𝜆(𝑥) ∶𝑥∈𝐿⟩.
(14)
These are the ambient-lattice analogues of 𝑑1 and 𝑑𝑝in He, Yao, and Yau, equation (2.11) of the published edition.
For 𝑐1(𝑇𝑋) = 0, ch2(𝑇𝑋) = −𝑐2(𝑇𝑋), so the second Chern character has the same evaluation ideal. [He et al., 2026]
Proposition 5 (Generators and integral changes of basis). Set 𝑑𝑖𝑗𝑘= 𝜇(𝐻𝑖, 𝐻𝑗, 𝐻𝑘) and 𝑇𝑖= 𝜆(𝐻𝑖). Then
𝑔3 = gcd
𝑖≤𝑗≤𝑘
|𝑑𝑖𝑗𝑘|,
𝑔2 = gcd
𝑖
|𝑇𝑖|.
(15)
13

## Page 15

py-CIPro
Complete-intersection geometry
Every integral combination of the 𝐻𝑖gives a contraction in the indicated ideal by multilinearity, and each displayed
entry itself occurs as a contraction. In integral bases related by 𝐻′
𝑖= ∑𝑎𝑈𝑎𝑖𝐻𝑎with 𝑈∈GL(𝐿), the entries
transform as
𝑑′
𝑖𝑗𝑘= ∑
𝑎,𝑏,𝑐
𝑈𝑎𝑖𝑈𝑏𝑗𝑈𝑐𝑘𝑑𝑎𝑏𝑐,
𝑇′
𝑖= ∑
𝑎
𝑈𝑎𝑖𝑇𝑎.
(16)
The new entries generate subideals of the old ones. Applying the same argument to 𝑈−1 gives the reverse inclusions.
The generating-set argument still applies to dependent ambient restrictions. Reversing the choice of orientation
negates every evaluation and preserves both nonnegative generators.
Proposition 6 (Effect of finite-index restriction). Let 𝑆be the saturation of 𝐿in the free second cohomology.
This is the intersection of its rational span with 𝐻2(𝑋; ℤ)/torsion. Let 𝑒be the exponent of the finite quotient 𝑆/𝐿,
with 𝑒= 1 when 𝑆= 𝐿. For the forms of Definition 5, the content ideals satisfy
𝑒3𝑔3(𝑆)ℤ⊆𝑔3(𝐿)ℤ⊆𝑔3(𝑆)ℤ,
𝑒𝑔2(𝑆)ℤ⊆𝑔2(𝐿)ℤ⊆𝑔2(𝑆)ℤ.
(17)
The right-hand inclusions follow from 𝐿⊆𝑆. For the left-hand inclusions, multiply every input in 𝑆by 𝑒to put it
in 𝐿. Trilinearity and linearity supply the respective factors 𝑒3 and 𝑒. In rank one, replacing a primitive generator
𝐻by 𝑒𝐻gives these factors exactly. Thus even a full-rank ambient image needs a primitivity check before one reads
its content as that of the full lattice.
Corollary 4 (Index congruences for the lattice). For 𝑥∈𝐿and a line bundle with first Chern class represented
by 𝑥, Riemann–Roch in Proposition 9 gives 2𝜇(𝑥, 𝑥, 𝑥) + 𝜆(𝑥) ≡0 (mod 12). Consequently
gcd(2𝑔3, 12) ∣𝑔2,
2𝑑𝑖𝑖𝑖+ 𝑇𝑖≡0
(mod 12),
𝑑𝑖𝑖𝑗+ 𝑑𝑖𝑗𝑗≡0
(mod 2)
(𝑖< 𝑗).
(18)
The first divisibility follows because 2𝑔3 divides the cubic term for every 𝑥. The pairwise congruence follows by
taking 𝐻𝑖+ 𝐻𝑗and subtracting the two single-generator congruences. Conversely, the single-generator and pairwise
congruences imply integrality for every integral combination of the 𝐻𝑖. For 𝑥= ∑𝑖𝑚𝑖𝐻𝑖, the diagonal contribution
reduces using 𝑚3
𝑖≡𝑚𝑖(mod 6). Each pair contributes 6𝑚𝑖𝑚𝑗(𝑚𝑖𝑑𝑖𝑖𝑗+ 𝑚𝑗𝑑𝑖𝑗𝑗) and is divisible by twelve, and the
terms with three distinct indices already carry a factor of twelve. [Hirzebruch, 1954]
4.1
Cubic and Chern divisibility across the archive
The calculation multiplies [𝑋] = ∏𝑎𝐷𝑎in the integral ambient ring in Proposition 2. Taking exponent complements
gives the mixed cubic entries in eq. 15, with one complement for each unordered triple of hyperplane indices. The
second Chern evaluations are recomputed by eq. 6. All 51,529 computed 𝑇𝑖agree with the released values and
satisfy the single-generator congruence. All 152,917 pairs satisfy the parity congruence. The joint census in fig. 6
groups the 7,868 non-product records by their exact integer pair, with 10 cubic values and 16 Chern values present.
[JamesGray-Physics, 2026]
Of 265 distinct Hodge groups, 191 contain more than one joint content pair. Of 70 distinct Euler groups, 61 split
in this way. The largest Hodge group, (9, 21), contributes 354 records in 4 joint cells. These counts concern archive
presentations and their supplied integral lattices. A comparison of the underlying integral cohomology rings uses the
full lattice, as in the example below.
In the dashboard’s Manuscript view, open Integral lattice divisibility and select a census scope. A Hodge pair
or Euler characteristic restricts the population, and an occupied cell selects the exact (𝑔3, 𝑔2) cohort. Open source
records opens that cohort in the archive. Select a record by ID to inspect its dimensions, degree matrix, and ordered
second Chern pairings. Rerun in Python rebuilds the content values and congruence checks for that record from
its configuration. The shared figure link retains the scope, cell, and record for replay.
Use Compare the rank-one witnesses to select their common Hodge group, then choose each archive ID in the
comparison panel. Each record reruns on its own defining degrees. The calculation verifies the integer contractions
and the link to each archive ID. The weak Lefschetz argument in Example 4 identifies those particular ambient
generators with the full integral lattices.
14

## Page 16

py-CIPro
Complete-intersection geometry
Figure 6: Cubic and second Chern content in the released CIPro archive. (A) Occupied cells show exact counts for the
36 observed pairs among 7,868 non-product configurations. Color represents the count on a logarithmic scale, and blank
cells contain zero records. The solid and dashed outlines identify the two records detailed in panel B. (B) The rank-one
complete intersections share their Hodge pair and Euler characteristic. Their cubic and Chern contents on full integral second
cohomology differ. The degrees and record IDs identify the source configurations.
4.2
Repeated and diagonal evaluations of the cubic form
Proposition 7 (Contents of repeated and diagonal cubic evaluations). The two remaining divisibilities in
He, Yao, and Yau’s equation (2.11) are the nonnegative generators of the respective evaluation ideals on 𝐿. Write
𝑃(𝑥) = 𝜇(𝑥, 𝑥, 𝑥). The finite formulas in terms of the ambient generators are
𝑑2ℤ= ⟨𝜇(𝑥, 𝑥, 𝑦) ∶𝑥, 𝑦∈𝐿⟩
= ⟨𝑑𝑖𝑖𝑘, 2𝑑𝑖𝑗𝑘(𝑖< 𝑗)⟩,
𝑑3ℤ= ⟨𝑃(𝑥) ∶𝑥∈𝐿⟩
= ⟨𝑑𝑖𝑖𝑖, 3(𝑑𝑖𝑖𝑗± 𝑑𝑖𝑗𝑗) (𝑖< 𝑗), 6𝑑𝑖𝑗𝑘(𝑖< 𝑗< 𝑘)⟩.
(19)
For 𝑑2, expand 𝜇(𝑥, 𝑥, 𝑦) in the 𝐻𝑖.
Evaluating at 𝑥= 𝐻𝑖, 𝑦= 𝐻𝑘gives 𝑑𝑖𝑖𝑘, and subtracting the two pure
evaluations from the evaluation at 𝑥= 𝐻𝑖+ 𝐻𝑗gives 2𝑑𝑖𝑗𝑘. For 𝑑3, expand 𝑃(∑𝑖𝑎𝑖𝐻𝑖). The pair 𝑖, 𝑗contributes
3𝑎2
𝑖𝑎𝑗𝑑𝑖𝑖𝑗+ 3𝑎𝑖𝑎2
𝑗𝑑𝑖𝑗𝑗. The coeﬀicients 𝑎2
𝑖𝑎𝑗and 𝑎𝑖𝑎2
𝑗have equal parity, so this term is an integer combination of the
two signed pair generators. Conversely, 𝑃(𝐻𝑖±𝐻𝑗)−𝑃(𝐻𝑖)∓𝑃(𝐻𝑗) recovers the signed pair combinations up to sign,
and the alternating three-variable difference of 𝑃gives 6𝑑𝑖𝑗𝑘. Diagonal entries are themselves evaluations. These
arguments work for any integral generating set of 𝐿, including dependent restrictions. [He et al., 2026, Chandra
et al., 2024]
The inclusions of evaluation sets give 𝑑1 ∣𝑑2 ∣𝑑3, where 𝑑1 = 𝑔3.
The diagonal evaluation ideal sharpens the
Riemann–Roch check to gcd(2𝑑3, 12) ∣𝑑𝑝, with 𝑑𝑝= 𝑔2. Every non-product record passes both checks. Replacing
(𝑑1, 𝑑𝑝) with (𝑑1, 𝑑2, 𝑑3, 𝑑𝑝) increases the number of signatures across 7,868 rows from 36 to 50. The number of Hodge
groups with more than one signature rises from 191 to 206 out of 265. In all, 113 Hodge groups gain signatures,
including groups the pair already distinguished.
Records 7702 and 7741 share Hodge pair (5, 53), Euler characteristic −96, ambient dimensions, and the archived
favorable flag. Their entire Hodge group has one original content pair, (1, 4). Their four-part signatures are (1, 1, 2, 4)
and (1, 2, 2, 4), separated by 𝑑2.
The Hodge pair (4, 32) supplies a separate 𝑑3 comparison.
Records 6177 and
6232 share (𝑑1, 𝑑2, 𝑑𝑝) = (2, 2, 4) and have 𝑑3 = 2 and 4, respectively.
Both comparisons concern the supplied
15

## Page 17

py-CIPro
Complete-intersection geometry
ambient lattices. The full-lattice obstruction below uses rank-one lattices, for which all three cubic divisibilities
equal |𝜇(𝐻, 𝐻, 𝐻)| at a primitive generator 𝐻.
4.3
Fixed divisor of the ambient line-bundle index
Proposition 8 (A finite formula for the index fixed divisor). Let 𝑄(𝑥) = (2𝜇(𝑥, 𝑥, 𝑥) + 𝜆(𝑥))/12 for 𝑥∈𝐿,
the line-bundle index in eq. 24. Its fixed divisor 𝑑𝜒is the nonnegative generator of the ideal of all its integer values.
On the ambient lattice,
𝑑𝜒= gcd(𝑑1, {𝑄(𝐻𝑖)}𝑖, {𝑑𝑖𝑖𝑗+ 𝑑𝑖𝑗𝑗
2
}
𝑖<𝑗
) .
(20)
Write 𝑥= ∑𝑖𝑘𝑖𝐻𝑖. In the product binomial basis, each coeﬀicient of 𝑄is a forward difference at the origin. It
is therefore an integer combination of index values. Each index value is in turn an integer combination of those
coeﬀicients because (𝑘𝑖
𝑎) is integral at every integer 𝑘𝑖. Expanding 𝑘2
𝑖= 𝑘𝑖+ 2(𝑘𝑖
2 ) and 𝑘3
𝑖= 𝑘𝑖+ 6(𝑘𝑖
2 ) + 6(𝑘𝑖
3 ) gives
the linear coeﬀicients 𝑄(𝐻𝑖) and the mixed quadratic coeﬀicients (𝑑𝑖𝑖𝑗+ 𝑑𝑖𝑗𝑗)/2. The remaining coeﬀicients are the
cubic tensor entries, with 𝑑𝑖𝑖𝑖occurring also in degree two. Their joint gcd is 𝑑1. [Hirzebruch, 1954, Watt, 2008]
The signed evaluations of 𝑄at 𝐻𝑖, 2𝐻𝑖, 𝐻𝑖± 𝐻𝑗, and 𝐻𝑖+ 𝐻𝑗+ 𝐻𝑘give an independent arithmetic check. The first
two yield 𝑄(𝐻𝑖) and 𝑑𝑖𝑖𝑖by subtraction. The two signed pair evaluations, after subtracting their pure terms, give
the mixed quadratic coeﬀicient and recover 𝑑𝑖𝑖𝑗, 𝑑𝑖𝑗𝑗by addition and subtraction. The alternating third difference on
three distinct generators gives 𝑑𝑖𝑗𝑘. The code compares the gcd of these evaluations with eq. 20 on every non-product
record.
The formula gives 𝑑𝜒∣𝑑1. The index identity then gives 𝑑𝜒∣𝑑𝑝. At a prime greater than three, 12 is invertible
modulo every prime power. Consequently 𝑑𝜒and gcd(𝑑1, 𝑑𝑝) have the same prime powers away from 2 and 3. The
distinction at these two primes can depend on how the cubic and Chern evaluations combine in the index.
The fixed divisor exceeds one on 138 of 7,868 rows. Appending it increases the number of joint signatures from 50 to
51. It adds distinctions within 4 Hodge groups that already had multiple signatures. For example, IDs 7626 and 7635
share Hodge pair (3, 47), Euler characteristic −88, the archived favorable flag, and (𝑑1, 𝑑2, 𝑑3, 𝑑𝑝) = (2, 2, 2, 4). Their
fixed divisors are 2 and 1. The second record has an odd hyperplane index of 5. The first has only even coeﬀicients
in eq. 20. This is a comparison of the supplied ambient images.
4.4
Full-lattice comparison of two rank-one threefolds
Example 4 (Equal Hodge numbers and different integral cup products). Records 7878 and 7879 are the
configurations (3, 3) in P5 and (3, 2, 2) in P6. Their Hodge pair is (1, 73) and their Euler characteristic is −144.
Choose smooth representatives with smooth successive ample cuts. Integral weak Lefschetz gives the isomorphism in
degree two at each cut, including the cut from complex dimension four to three. Hence 𝐻2(𝑋, ℤ) = ℤ𝐻, generated
by the restricted hyperplane class. The contractions in eq. 2 and eq. 6 become
𝑔3 = ∫
𝑋
𝐻3 = ∏
𝑎
𝑑𝑎,
𝑔2 = ∫
𝑋
𝑐2(𝑇𝑋)𝐻= ∑𝑎𝑑2
𝑎−(𝑛+ 1)
2
∏
𝑎
𝑑𝑎
(21)
for these configurations, with positive values for both evaluations. They give (9, 54) and (12, 60). A graded integral
cohomology ring isomorphism would carry a primitive degree-two generator to a primitive generator up to sign, and
likewise for the normalized top-degree generator. The absolute cubic evaluations would then agree. The differing
cubic contents therefore rule out such a ring isomorphism and a homeomorphism between the smooth threefolds.
[Lefschetz, 1924, JamesGray-Physics, 2026]
Garbagnati and van Geemen identify both families among examples with Hodge pair (1, 73) in their study of periods
and monodromy. The calculation above uses their shared Hodge pair to select the archive records and tests the full
cubic lattice directly. [Garbagnati and van Geemen, 2010]
16

## Page 18

py-CIPro
Complete-intersection geometry
5
Exact line-bundle experiments
Definition 6 (Ambient-induced line bundle and index). For k ∈ℤ𝑚, write 𝐿k = 𝒪𝐴(k)|𝑋with first Chern
class ℓ= ∑𝑖𝑘𝑖𝐻𝑖|𝑋. The sheaf cohomology dimensions are ℎ𝑞(𝑋, 𝐿k) = dimℂ𝐻𝑞(𝑋, 𝐿k). Their alternating sum is
the holomorphic Euler characteristic 𝜒(𝑋, 𝐿k).
The single-column charge k fits into the LBS matrix, where each additional column denotes another line-bundle
summand. Direct sums add dimensions and indices. Tensor products add charges for each pair of summands, and
exterior powers add charges across distinct summands.
These operations combine integer charge vectors before
evaluating any cohomology [Anderson et al., 2026].
5.1
Restriction sequences and multiplication-map ranks
For a regular hypersurface of divisor class 𝐷, restriction of a bundle fits into the sequence
0 ⟶𝒪𝐴(k −q)
⋅𝑝
−−→𝒪𝐴(k) ⟶𝑖∗𝐿k ⟶0,
q = (𝑞𝑖),
(22)
where 𝑖∶𝑋↪𝐴and 𝑝is the defining equation. If there are several regular equations, the sequence is replaced
by the Koszul resolution with terms 𝒪𝐴(k) ⊗∧𝑗𝑁∨, where 𝑁= ⨁𝑎𝒪𝐴(𝐷𝑎) on 𝐴. By projective-space line-bundle
cohomology and Künneth, the dimensions of the ambient terms are calculated from
ℎ𝑞(ℙ𝑛, 𝒪(𝑠)) =
⎧
{
⎨
{
⎩
(𝑠+𝑛
𝑛)
𝑞= 0, 𝑠≥0,
(−𝑠−1
𝑛)
𝑞= 𝑛, 𝑠≤−𝑛−1,
0
otherwise,
𝑛≥1.
(23)
When nonzero terms occupy compatible columns and degrees, the resulting maps determine the dimensions on 𝑋. The
ranks can depend on the coeﬀicients of the defining equations. A vanishing argument or explicit map calculation can
be necessary in addition to the dimensions in eq. 23. The native dimension dispatch certifies specific cases, including
regular complete intersections in one projective space and multiprojective twists whose relevant ambient terms, or
their duals, are acyclic above degree zero. The Python library also supports exact map and basis calculations for
prepared inputs in a documented domain. Published cohomology formulas on selected CICYs give complementary
information [Hartshorne, 1977, Bott, 1957, Constantin and Lukas, 2019, Anderson et al., 2026].
Proposition 9 (Threefold line-bundle index). For a smooth Calabi–Yau threefold as in Lemma 1 and the line
bundle of Definition 6, Hirzebruch–Riemann–Roch gives
𝜒(𝑋, 𝐿k) = 1
6 ∫
𝑋
ℓ3 + 1
12 ∫
𝑋
𝑐2(𝑇𝑋)ℓ= 1
6 ∑
𝑖,𝑗,𝑘
𝑑𝑖𝑗𝑘𝑘𝑖𝑘𝑗𝑘𝑘+ 1
12 ∑
𝑖
𝑐2,𝑖𝑘𝑖.
(24)
The degree-three part of ch(𝐿) Td(𝑇𝑋) is ℓ3/6 + 𝑐2(𝑇𝑋)ℓ/12 when 𝑐1(𝑇𝑋) = 0. Substitution of Proposition 2
yields eq. 24. The index is an independent invariant of the bundle class. Individual cohomology dimensions contain
additional information. On a threefold, Serre duality for 𝐾𝑋≃𝒪𝑋gives ℎ𝑞(𝑋, 𝐿k) = ℎ3−𝑞(𝑋, 𝐿−k) and reverses the
sign of the index [Fulton, 1998, Anderson et al., 2026].
5.2
Quintic reference values and native bicubic coverage
Example 5 (Independent dimensions on the quintic). Define 𝐵(𝑠) = (𝑠+4
4 ) for 𝑠≥0 and 𝐵(𝑠) = 0 otherwise.
On the quintic, eq. 22 and ambient vanishing give
ℎ0(𝑋, 𝐿𝑘) = 𝐵(𝑘) −𝐵(𝑘−5),
ℎ1 = ℎ2 = 0,
ℎ3(𝑋, 𝐿𝑘) = ℎ0(𝑋, 𝐿−𝑘).
(25)
By Example 1 and eq. 24, the index is (5𝑘3 + 25𝑘)/6. At 𝑘= 0 both ℎ0 and ℎ3 equal one, so the index is zero.
Example 6 (Index on the bicubic and an acyclic twist). By Example 2, the integer index at charges (𝑎, 𝑏) is
𝜒(𝑋, 𝐿(𝑎,𝑏)) = 3
2(𝑎2𝑏+ 𝑎𝑏2) + 3(𝑎+ 𝑏).
(26)
At (1, 0) the first bundle of eq. 22 is 𝒪𝐴(−2, −3), which is acyclic by eq. 23, and the second term is 𝒪𝐴(1, 0) with
three sections. Thus (ℎ0, ℎ1, ℎ2, ℎ3) = (3, 0, 0, 0). At (1, −1) both ambient terms are acyclic and all four groups
vanish.
17

## Page 19

py-CIPro
Complete-intersection geometry
The analysis in fig. 7 compares 21 fresh native CohLBS calls on the quintic to eq. 25 and checks the alternating sum
against eq. 24. For the bicubic it checks native IndLBS against eq. 26 across the entire 289-point grid, together with
Serre duality and index consistency for the supported dimension results. There are 144 native dimension outcomes:
68 with 𝐻0 only, 68 with 𝐻3 only, and 8 acyclic. The 145 remaining charges are reported as unsupported, with
no inferred dimension. The origin illustrates the difference between implementation scope and theorem scope. The
dispatcher reports it as unsupported in this grid, even though smoothness, connectedness, weak Lefschetz, and Serre
duality determine (1, 0, 0, 1) for the structure sheaf.
Figure 7: Independent line-bundle tests and native cohomology domains. The quintic panel plots ℎ0 and −ℎ3 on a symmetric
logarithmic scale for |𝑘| ≤10. They agree with independent binomial counts, with the two intermediate dimensions zero
throughout and the index shown by the dashed curve.
The bicubic panel classifies native results for integer pairs with
|𝑎|, |𝑏| ≤8. Circles and triangles indicate 𝐻0 and 𝐻3 only, and grow with the dimension on a log scale. Squares mark acyclic
results and crosses mark unsupported inputs. The separately computed index is verified on the entire grid.
5.3
Exact cohomology of a specified smooth bicubic
The dimension experiment specifies a defining polynomial and evaluates the maps in the hypersurface cohomology
sequence. It uses the published dimensions for a generic bicubic as a separate benchmark. Constantin and Lukas
give chamber formulas on the charge lattice. Wang connects those generic formulas to maximal rank of the mixed
Koszul maps. Rank drops for special defining equations are part of a broader dependence of line-bundle cohomology
on complex structure [Constantin and Lukas, 2019, Wang, 2026, Anderson et al., 2011].
Definition 7 (Bicubic equation with pure cubes). Use coordinates 𝑥0, 𝑥1, 𝑥2 and 𝑦0, 𝑦1, 𝑦2 on the two projective
factors. For the finite computation let 𝑋𝐴= 𝑉(𝐹𝐴) ⊂ℙ2 × ℙ2 with
𝐹𝐴(𝑥, 𝑦) =
2
∑
𝑖,𝑗=0
𝐴𝑖𝑗𝑥3
𝑖𝑦3
𝑗,
𝐴= ⎛
⎜
⎝
1
1
1
1
2
4
1
3
9
⎞
⎟
⎠
.
(27)
Lemma 2 (Smoothness from the support submatrices). If all square minors of 𝐴are nonzero, 𝑋𝐴in eq. 27
is smooth over ℂ.
Proof. For a point ([𝑥], [𝑦]) write 𝐼= {𝑖∶𝑥𝑖≠0} and 𝐽= {𝑗∶𝑦𝑗≠0}. Both supports are nonempty. Set 𝑢= (𝑥3
𝑖)𝑖∈𝐼
18

## Page 20

py-CIPro
Complete-intersection geometry
and 𝑣= (𝑦3
𝑗)𝑗∈𝐽. At a singular point the homogeneous partial derivatives vanish, so
𝐴𝐼,𝐽𝑣= 0,
𝐴T
𝐼,𝐽𝑢= 0.
(28)
The submatrix has rank min(|𝐼|, |𝐽|) by the hypothesis. A full-rank rectangular matrix has a trivial kernel on at
least one side, which contradicts 𝑢≠0 and 𝑣≠0. The supplied matrix has nine nonzero entries, nine nonzero minors
of size two, and determinant two. The exact analysis records these determinants.
Proposition 10 (Computing dimensions by ranks). For 𝐿(𝑎,𝑏) on 𝑋𝐴, let 𝑆𝑞= 𝐻𝑞(ℙ2 × ℙ2, 𝒪(𝑎−3, 𝑏−3))
and 𝑇𝑞= 𝐻𝑞(ℙ2 × ℙ2, 𝒪(𝑎, 𝑏)). Let 𝑟𝑞be the rank of multiplication by 𝐹𝐴from 𝑆𝑞to 𝑇𝑞. The long exact sequence
from eq. 22 gives
ℎ𝑞(𝑋𝐴, 𝐿(𝑎,𝑏)) = dim 𝑇𝑞−𝑟𝑞+ dim 𝑆𝑞+1 −𝑟𝑞+1,
0 ≤𝑞≤3.
(29)
All odd ambient groups are zero by eq. 23 and Künneth. The map in degree zero is injective because multiplication
by a nonzero polynomial is injective. The map in degree four is surjective by duality on the ambient fourfold. Thus
𝑟2 is the sole rank to determine computationally. [Hartshorne, 1977, Constantin and Lukas, 2019]
To construct the map in degree two, use the monomial basis for 𝐻0(ℙ2, 𝒪(𝑎−3)) and the basis of 𝐻2(ℙ2, 𝒪(𝑏−3))
dual to monomials of degree −𝑏. Index basis terms by pairs of nonnegative exponent triples (𝛼, 𝛽) with |𝛼| = 𝑎−3
and |𝛽| = −𝑏. Multiplication in the first factor raises the exponent. Multiplication in the second factor is the dual
of raising it. With 𝑒𝑖the 𝑖-th unit vector, this summand of the map is
(𝛼, 𝛽) ⟼
∑
0≤𝑖,𝑗≤2
𝛽𝑗≥3
𝐴𝑖𝑗(𝛼+ 3𝑒𝑖, 𝛽−3𝑒𝑗).
(30)
The other Künneth summand exchanges the projective factors and transposes 𝐴. The map in eq. 30 preserves the
six exponents modulo three. Grouping source and target by these residues gives independent blocks whose ranks
add. The analysis evaluates integer matrices over ℚ, which gives the same ranks over ℂ. It records both ambient
dimensions and the exact rank at each charge. [Constantin and Lukas, 2019, Wang, 2026]
Example 7 (A smooth member at a cohomology jump). At (𝑎, 𝑏) = (3, −3), 𝑆2 and 𝑇2 each have dimension
ten. Only the three pure-cube dual monomials in 𝑆2 survive multiplication by 𝐹𝐴. Their images are the three columns
of 𝐴in the pure-cube subspace of 𝑇2, so 𝑟2 = 3. For a polynomial 𝐹with arbitrary coeﬀicients the same map is the
coeﬀicient matrix of the order-three monomials in each factor. The polynomial ∑|𝛼|=3 𝑥𝛼𝑦𝛼gives the identity matrix
and witnesses a nonzero determinant polynomial in those coeﬀicients. The full-rank locus and the smooth locus are
nonempty Zariski-open subsets of the irreducible projective space of bicubic sections. Their intersection gives the
generic smooth value in this charge. Hence
(ℎ0, ℎ1, ℎ2, ℎ3)(𝑋𝐴, 𝐿(3,−3)) = (0, 7, 7, 0),
(ℎ0, ℎ1, ℎ2, ℎ3)(𝑋gen, 𝐿(3,−3)) = (0, 0, 0, 0).
(31)
Both indices equal zero by eq. 26.
5.4
Rank drops and paired cohomology jumps
The calculation gives exact dimensions on 𝑋𝐴at all 289 charges in the square from fig. 7. It resolves 145 charges
outside the native dimension dispatch, agrees with all 144 supported native vectors, and independently recovers
289 native index values by taking the alternating sum of its dimensions. The smooth member has nonzero middle
cohomology at 120 strictly mixed-sign charges.
Definition 8 (Paired excess over the generic dimensions). Let 𝛿(𝑎, 𝑏) be ℎ1(𝑋𝐴, 𝐿(𝑎,𝑏)) −ℎ1(𝑋gen, 𝐿(𝑎,𝑏)),
with the generic benchmark from Constantin and Lukas. The groups in degrees zero and three agree across these
two cases by Proposition 10. The common index then gives
𝛿(𝑎, 𝑏) = ℎ1(𝑋𝐴, 𝐿(𝑎,𝑏)) −ℎ1(𝑋gen, 𝐿(𝑎,𝑏)) = ℎ2(𝑋𝐴, 𝐿(𝑎,𝑏)) −ℎ2(𝑋gen, 𝐿(𝑎,𝑏)).
(32)
Equivalently 𝛿is the generic rank 𝑟2 minus the rank for 𝑋𝐴. The generic rank is maximal, so 𝛿is nonnegative.
[Constantin and Lukas, 2019, Wang, 2026]
There are 48 charges with positive paired excess in the tested square. At the largest jump both middle degrees
gain 54 classes. The equality of the gains explains the cancellation along the zero-index slice in fig. 8. In particular,
Example 7 gives an explicit pair of distinct cohomology vectors at the same configuration degree and index. The
result depends on the polynomial in eq. 27. The analysis receipt preserves that equation and the rank at each charge
so the finite experiment can be reproduced.
19

## Page 21

py-CIPro
Complete-intersection geometry
Figure 8: Paired cohomology jumps on the smooth bicubic of Definition 7. Panel A maps the excess in each of 𝐻1 and 𝐻2
over the generic dimensions from eq. 32. The nonlinear color scale is inverse-hyperbolic-sine, with its ticks in dimension units.
The dashed line is the zero-index slice 𝑏= −𝑎, and the ring marks the rank witness in Example 7. Panel B shows the two
signed middle-degree contributions to the index along the positive-𝑎half of the slice. On this slice ℎ0 = ℎ3 = 0, so the two
bars cancel at every charge.
5.5
Free quotients and enumerative scope
Given a finite group acting freely on a smooth compact variety, the quotient is covered by the original variety with
degree |𝐺|. Thus 𝜒(𝑋/𝐺) = 𝜒(𝑋)/|𝐺|. For Example 2, a verified free action of order nine on a smooth invariant
bicubic gives 𝜒(𝑋/𝐺) = −18. A projective generator description and an invariant polynomial supply the inputs to a
freeness test, which checks fixed loci against the chosen smooth member. The linear and projective group orders can
differ because scalar matrices act trivially in projective coordinates. To deduce a trivial canonical bundle by descent,
one also verifies that the action preserves the holomorphic volume form. Braun’s classification and the subsequent
quotient Hodge computations supply these geometric and representation-theoretic data for the corresponding quotient
cases [Braun, 2011, Constantin et al., 2017, Gray and Wang, 2022].
The released CIPro package includes mirror-map computations of Gopakumar–Vafa invariants and utilities for the
associated Gromov–Witten series [Anderson et al., 2026, Hosono et al., 1995]. A reproducible enumerative calcu-
lation preserves the chosen Kähler basis, degree bounds, series truncation, and exact options. The tests in sec. 6
establish characteristic-class and line-bundle results on their stated inputs. Tests of enumerative series or equivariant
dimensions need corresponding independent reference values.
6
Evidence and reproduction
6.1
Verification by input and mathematical claim
Byte integrity binds the analyses to a specific release asset and text member. Internal consistency tests compare
fields in that member, while mathematical recomputation starts from geometry inputs such as matrix degrees or
equation coeﬀicients. The two independent integer-ring fixtures in tbl. 5 reconstruct Chern contractions and Euler
values from ambient dimensions and degrees. Calculating the native line-bundle dimensions and index from fresh
associations checks code against the independent derivations in Example 5 and Example 6. The installed-dashboard
suite exercises every native preset through the HTTP request decoder, method dispatch, and result serializer. Each
preset tests one valid entry-point execution. tbl. 6 records the evidence at each level.
20

## Page 22

py-CIPro
Complete-intersection geometry
Table 6: Verification layers in this release. The tests give evidence for their stated fixtures, populations, and interfaces. Live
native-versus-Wolfram comparisons require an activated kernel.
Evidence
Input
Check and scope
Release provenance
Oﬀicial ZIP and Cicy3 member
Digest checks and raw catalog
binding.
Archive census
Stored IDs, fields, shapes, and flags
Record-level frequency, consistency,
and population checks.
Exact geometric fixtures
Two independently characterized
regular hypersurfaces
Chern contractions and threefold
Hodge/Euler comparisons with the
released fields.
Euler recomputation
Every released matrix
Exact integration of the cubic in
eq. 5 gives 7,890 scalar Euler
matches.
Quadratic Chern audit
Every released matrix and its
ordered ambient generators
51,606 second Chern pairings
recovered independently from eq. 6.
Weighting sensitivity
All 7,868 non-product records with
the original flag encodings
Exact empirical distributions and
symmetric decomposition under the
two weights.
Integral lattice divisibility
All 7,868 non-product records and
two smooth rank-one configurations
Exact cubic and second Chern
content, with Riemann–Roch
congruences and a full-lattice
comparison in sec. 4.
Fixed divisor of the line-bundle
index
The same non-product archive and
its four-part cubic signatures
The coeﬀicient formula in eq. 20
agrees with signed index evaluations
on every row.
Exact charge sweeps
Quintic charges and a bounded
bicubic grid with an explicit smooth
equation
Independent quintic dimensions,
rational map ranks on the specified
bicubic, and exact index throughout
both domains.
Local HTTP dispatch
One preset for each of the 148
native registry entries
Browser API inputs, Python
execution and typed results for
every preset, with separate checks
for Auto routing.
Several limitations matter for use. The atlas summarizes one released list of configurations with inherited fields and
flags. Its frequency distributions describe those records and should retain their denominators. Configuration-level
Chern calculations assume the relevant regular smooth geometry. Particular equations, different field characteristics,
and singular strata can require explicit checks. A line-bundle index can agree when the underlying dimensions differ.
Across runtimes an exact basis can change while still spanning the same space, so dimension, rank, or equality of spans
is often the correct comparison. Native features with symbolic growth bounds are documented in the concordance.
Wolfram-only methods and the other bundled data formats require the original execution path [Anderson et al., 2026,
JamesGray-Physics, 2026, Wolfram Research, b].
6.2
Release identity and reproducible entry points
The package is py-CIPro 0.9.3, with Python requirement >=3.10 and license GPL-3.0-only.
The manuscript
source revision is 1d3dcf4bb295. The upstream CIPro tag v1.0 resolves to 1533b83cf87c. The separate GitHub
release asset used for the calculations has SHA-256 beginning 39223db76889, and the Cicy3 member hash begins
e6e61888281e. The machine-readable data give the full digests and analysis counts. The build injects the software
identity, registry counts, and numerical summaries at render time. [JamesGray-Physics, 2026, docxology]
21

## Page 23

py-CIPro
Complete-intersection geometry
Table 7: Reproduction entry points from the project source and package metadata. The manuscript build guide gives the
pinned environment, artifact paths, and complete rendering procedure.
Workflow
Reproduction entry point
py-cipro-dashboard
py_cipro.dashboard:main
py-cipro-qualify
py_cipro.qualify:main
Exact intersection audit
scripts/check_intersections.py
Atlas and charge-grid figures
scripts/render_figures.py
Chern and polarized index audit
scripts/chern_audit.py
Archive weighting comparisons
scripts/atlas_comparison.py
Exact bicubic cohomology
scripts/bicubic_exact.py
Integral divisor-lattice audit
scripts/integral_invariants.py
Repeated and diagonal cubic content
scripts/cubic_refinement.py
Line-bundle index fixed divisor
scripts/index_divisibility.py
Cover graphical abstract
scripts/render_graphical_abstract.py
Manuscript hydration
scripts/z_generate_manuscript_variables.py
docxology/template 5.0.2 assembles the manuscript from the section sources, bibliography, and generated figures.
Its formalism filter numbers the definitions, propositions, examples, and lemmas through stable labels. The linkable
figure and equation references reuse those source identifiers across reordering. The build records source and rendered
artifact hashes for checking the final PDF against the inputs [docxology].
For a calculation needed in subsequent work, retain the package and release revisions, backend, runtime, original
inputs and options, actual result, and messages. When using an archive row, include its ID, dataset digest, and
subset filters. Random equations require their concrete coeﬀicients or a seed together with the generator and version.
Preserve WXF and Wolfram version for kernel-native symbolic results. These records allow the same case to be
replayed even when later versions extend native dispatch or change the representations of intermediate values.
The versioned GitHub release provides the software and the corresponding archived research files. The source revision
above identifies this render. Compare index divisibility on the dashboard cover opens the two configurations
shown in the graphical abstract. Figure 6 displays the counts for all observed index gcds and can open each witness
configuration or recompute its full ambient fixed divisor and its individual hyperplane indices in Python.
6.3
Requirements for extending the comparisons
The archive audits can extend to additional catalogues by retaining the grouping keys, class conventions, and denom-
inators used in each calculation. The charge-grid experiment can extend to other specified equations by replacing the
multiplication map and checking smoothness and rank over the new coeﬀicient field. A cross-backend comparison
requires an identified Wolfram kernel and corresponding native fixtures. [Anderson et al., 2026, JamesGray-Physics,
2026]
7
Scope in the literature
7.1
Catalogue lineage and the unit of enumeration
Candelas, Dale, Lütken, and Schimmrigk enumerated complete-intersection presentations in products of projective
spaces. Green, Hübsch, and Lütken supplied Hodge data. The Oxford distribution makes that lineage accessible in
text and Mathematica formats, and Gagnon and Ho-Kim published a separate enumeration. The statistics in sec. 3
count the IDs and use the field encodings of the released CIPro text member. Repeating the census on a different
catalogue requires matching its records and checking how it encodes products. [Candelas et al., 1988, Green et al.,
1989, University of Oxford, Theoretical Physics, Gagnon and Ho-Kim, 1994, JamesGray-Physics, 2026]
A single smooth threefold can admit several complete-intersection descriptions.
Anderson, Gao, Gray, and Lee
construct new favorable descriptions in 2,946 cases by changing the embedding. Their procedure uses ineffective
splittings. A column is replaced by several columns and an extra projective factor, and the two descriptions have a
common smooth determinantal locus in complex-structure moduli. Identification of the deformation types relies on
this smooth common locus and the specified splitting. They use the new embeddings to find descended divisor bases.
22

## Page 24

py-CIPro
Complete-intersection geometry
Their Kähler-favorability criterion also asks whether the whole Kähler cone descends, a further requirement in the
use of ambient divisors to classify fibrations and flops. [Anderson et al., 2017, Brodie et al., 2023]
Their Section 2.1.2 gives an explicit ℙ1 split for Hodge pair (6, 51). In the two matrices, the left column lists ambient
dimensions and the remaining columns give the degrees used in Proposition 1.
⎡⎢
⎣
2
2
0
1
1
1
1
0
3
0
1
3
⎤⎥
⎦
⟶
⎡
⎢⎢
⎣
1
1
1
0
0
2
1
1
0
1
1
1
0
1
0
3
0
0
1
3
⎤
⎥⎥
⎦
.
(33)
Evaluating eq. 7 on eq. 33 gives degree 74 and Chern pairing 104 before the split and degree 122 and pairing 128
afterwards. Both have Euler characteristic -90. The chosen ample class has 21 sections before the split and 31
afterwards by eq. 8. Here the same deformation type acquires two different selected Hilbert polynomials. The new
factor contributes its hyperplane class to the all-ones convention. [Anderson et al., 2017]
7.2
Integral topology and the choice of polarization
Proposition 11 (Integral data for oriented six-manifold comparison). For an oriented closed smooth six-
manifold 𝑋, let 𝐿𝑋= 𝐻2(𝑋; ℤ) and use the oriented fundamental class [𝑋] to define
𝜇𝑋(𝑢, 𝑣, 𝑤) = ⟨𝑢⌣𝑣⌣𝑤, [𝑋]⟩,
𝜌𝑋(𝑢) = ⟨𝑝1(𝑇𝑋) ⌣𝑢, [𝑋]⟩.
(34)
For simply connected spin six-manifolds with torsion-free homology, Wall’s classification identifies the oriented dif-
feomorphism type from 𝑏3 and the pair (𝜇, 𝜌) on 𝐿. Thus, besides equality of 𝑏3, it requires one integral isomorphism
𝜙∶𝐿𝑋→𝐿𝑌satisfying 𝜇𝑋(𝑢, 𝑣, 𝑤) = 𝜇𝑌(𝜙𝑢, 𝜙𝑣, 𝜙𝑤) and 𝜌𝑋(𝑢) = 𝜌𝑌(𝜙𝑢) for all 𝑢, 𝑣, 𝑤. Jupp extends the classifi-
cation beyond the spin case for closed, oriented, simply connected six-manifolds with torsion-free homology. [Wall,
1966, Jupp, 1973]
He and Candelas used integral intersection and Pontryagin data to distinguish configurations sharing Hodge numbers.
Examining embeddings in fewer than six projective spaces gave a lower bound of 2,590 distinct manifolds. He, Yao,
and Yau use four divisibility invariants of two forms. The three cubic invariants take progressively more restricted
evaluations, and 𝑑𝑝uses evaluations of the second Chern class. Their explicit tensor algorithm assumes favorable
geometry, and their prediction experiment compares learned estimates against computed labels. The exact census
in sec. 4 uses the ambient image furnished by the archive, including presentations where that image misses divisor
directions. The full-lattice analogues require both full rank and primitivity of the image. [He and Candelas, 1990,
He et al., 2026]
Fixed-divisor theory gives a separate arithmetic comparison. Bhargava expresses the ideal generated by the values
of a univariate polynomial on a subset of a Dedekind domain using generalized factorials. Rajkumar, Reddy, and
Semwal extend finite-value formulas and coeﬀicient descriptions to several variables. Here the lattice charges range
over ℤ𝑟and Riemann–Roch produces a rational cubic with integer values. The product binomial basis in Proposition
8 turns its value ideal into a coeﬀicient gcd. The symmetric cubic and the Chern term leave a short list of coeﬀicients
to check. The resulting gcd records a joint congruence of the two forms, which can persist even when their separate
contents agree across two records. [Bhargava, 1998, Rajkumar et al., 2018, Watt, 2008]
On a Calabi–Yau threefold, 𝑝1(𝑇𝑋) = 𝑐1(𝑇𝑋)2 −2𝑐2(𝑇𝑋) = −2𝑐2(𝑇𝑋). The quantities in eq. 7 then give 𝜇𝑋(ℓ, ℓ, ℓ)
and −𝜌𝑋(ℓ)/2 at the chosen ambient class ℓ. This identifies the part of the integral forms that the polarized audit
measures. A different embedding can choose a different class on the same manifold, and ambient combinations may
span only part of the integral lattice. Comparing full lattices calls for integral generators, including the classes
beyond the ambient image where applicable. [Wall, 1966, He and Candelas, 1990, Anderson et al., 2017]
Chandra and collaborators quantify the gap between arithmetic tests and decisions of integral equivalence for hy-
persurfaces from the Kreuzer–Skarke list. At Picard number three their polynomial invariants and Hodge numbers
separate 150 classes. Adding greatest-common-divisor invariants raises that lower bound to 171, while solving the
integral basis equations gives 183 classes in the stated sample. They also constrain candidate basis changes by pre-
serving the cubic and linear contributions to the line-bundle index. These are the same two contributions in eq. 24,
23

## Page 25

py-CIPro
Complete-intersection geometry
now evaluated on many lattice vectors and tested under one basis change. The ambient cell census measures sepa-
ration among presentations. The full-lattice witness in Example 4 supplies a ring obstruction because the rank-one
generators are primitive. [Chandra et al., 2024]
7.3
Rank strata, fixed charges, and generic cohomology
The index in eq. 24 depends on characteristic classes. The dimensions in the long exact sequence can also depend on
the defining coeﬀicients through the rank of a multiplication map. A nonzero minor evaluated at a specified equation
supplies a rank lower bound there and over the generic coeﬀicient field. An exact rank certificate needs a matching
upper bound, supplied by matrix dimensions, vanishing larger minors, or exact row reduction. At charge (3, −3)
the middle map is a square coeﬀicient matrix of size ten, so its determinant cuts out the rank-drop locus within the
smooth parameter space. On that locus the two middle dimensions both equal the rank deficiency by Proposition
10. [Constantin and Lukas, 2019, Anderson et al., 2011, Wang, 2026]
Proposition 12 (Simultaneous generic ranks on a finite charge grid). Let 𝑈be the nonempty smooth locus
in the projective parameter space of complex bicubic equations. For each charge 𝑞in a finite grid 𝐺, let 𝑀𝑞(𝐹)
be the relevant multiplication map of Proposition 10 and 𝑟𝑞its maximum rank on 𝑈. All these ranks are attained
together on the nonempty Zariski-open subset
𝑈𝐺= ⋂
𝑞∈𝐺
{[𝐹] ∈𝑈∶rank 𝑀𝑞(𝐹) = 𝑟𝑞}.
(35)
The entries of each map are linear in the defining coeﬀicients. The complement of the maximum-rank locus is cut
out by the 𝑟𝑞-minors for 𝑟𝑞> 0. A zero maximum rank imposes no condition. Each maximum-rank locus is dense in
the irreducible space 𝑈, so their finite intersection is nonempty. [Wang, 2026]
Constantin and Lukas infer generic chamber polynomials from explicit Koszul calculations and report checking the
bicubic formulas across a bounded charge box. Their Section 2.2 places the anti-diagonal on the boundary of the
chambers. Wang proves the generic bicubic rank statement by evaluating a critical determinant at the singular
section (∑𝑖𝑥𝑖𝑦𝑖)3. After a monomial rescaling the associated operator is the cube of an 𝔰𝔩2 lowering operator, which
is invertible between the weight 3 and weight −3 spaces. Nonvanishing transfers to a nonempty open set meeting
the smooth locus. Thus the singular section certifies a generic rank, and the smooth pure-cube section in Lemma 2
certifies a rank drop at a particular member. Passing from a finite charge grid to the whole charge lattice makes the
intersection in eq. 35 countable, giving a very general condition over ℂ. [Constantin and Lukas, 2019, Wang, 2026]
Higher codimension calls for different certificates. Larfors and Schneider classify polynomial regions from explicit
cohomology calculations on selected Picard-rank-two CICYs. In Wang’s codimension-two example of degrees (1, 2)
and (1, 3) in ℙ1 × ℙ4, the middle Koszul column for charge (0, 𝑏) is acyclic for 𝑏≥5.
The next differential is
multiplication by the determinant of the two equations’ ℙ1 coeﬀicient matrix. For a nonzero determinant this map
subtracts the dimension of the degree-(𝑏−5) polynomial space from the section count. Extending the single-map
bicubic replay in sec. 5 to higher codimension therefore requires tracking the higher differentials.
[Larfors and
Schneider, 2019, Wang, 2026]
7.4
Index filters and spectrum tests in line-bundle searches
In their scan of heterotic 𝑆𝑈(5) models, Anderson and collaborators first use ind(𝑉) = −3|Γ| to select an upstairs
line-bundle sum 𝑉with the net chirality needed for three families after a free quotient by Γ. Their subsequent tests
impose ℎ2(𝑋, 𝑉) = 0 for the absence of anti-families and ℎ2(𝑋, ⋀
2 𝑉) > 0 for at least one Higgs pair. The latter
two tests involve individual cohomology dimensions, which can vary with the equations. Their Equations (4.7)–(4.9)
and Table 1 give a concrete case in which the separate cohomology calculations refine the candidates selected by the
index. Section 4.4 applies divisibility to each line-bundle product when the summands are individually equivariant,
and to the corresponding blocks when the equivariant structure mixes summands. [Anderson et al., 2014]
The CIPro manual illustrates this dependence in Section 3.2 using a codimension-two CICY. The cohomology di-
mensions of the sum 𝒪𝑋(1, −1) ⊕𝒪𝑋(−5, 2) are (0, 3, 4, 0) with generated equations and (0, 4, 5, 0) with the specified
smooth equations. Both give index 1. The authors trace the jump to the second summand. The bicubic in Example
7 realizes the same mechanism in a hypersurface, with a larger jump for a single line bundle. Computing a spectrum
24

## Page 26

py-CIPro
Complete-intersection geometry
after a free quotient would additionally require the group action on cohomology. The model calculations of Ander-
son and collaborators use those representations to extract the multiplets that survive the quotient and Wilson line.
[Anderson et al., 2026, 2012]
7.5
Research software and reproducible inputs
Replaying a census requires the release member and grouping rules. Replaying a rank calculation requires the defining
equations, field, and charge. Replaying a backend comparison also requires the executable identity. sec. 6 records
the inputs for these comparisons.
Table 8: Research software considered here and the inputs on which the cited computations operate.
Work
Computation and input
Evidence relevant here
CIPro [Anderson et al., 2026,
JamesGray-Physics, 2026]
Wolfram Language package for
products of projective spaces,
configuration associations, defining
equations, line bundles, and several
bundled archives.
The pinned release supplies the data
and an upstream implementation for
separate kernel-based comparisons.
cohomCalg [Blumenhagen et al.,
2010]
Combinatorial line-bundle
cohomology on a toric ambient
variety.
Ambient cohomology supplies terms
in a restriction calculation, which
can still require equation-dependent
maps.
CYTools [Demirtas et al., 2022]
Topological computations for
Calabi–Yau hypersurfaces in toric
varieties, with polytope and
triangulation input.
A complementary computational
setting for characteristic classes and
intersection data.
py-CIPro
Python dispatch for a documented
subset, a callable Wolfram path, and
a dashboard backed by the bundled
text archive.
Reproducible checks cover specific
inputs and the source data behind
the figures.
25

## Page 27

py-CIPro
Complete-intersection geometry
Bibliography
Lara B. Anderson, James Gray, Andre Lukas, and Burt Ovrut.
The Atiyah class and complex structure stabilization in
heterotic Calabi–Yau compactifications. Journal of High Energy Physics, 10:032, 2011. doi: 10.1007/JHEP10(2011)032.
URL https://arxiv.org/abs/1107.5076v1.
Lara B. Anderson, James Gray, Andre Lukas, and Eran Palti. Heterotic line bundle standard models. Journal of High Energy
Physics, 06:113, 2012. doi: 10.1007/JHEP06(2012)113. URL https://arxiv.org/abs/1202.1757.
Lara B. Anderson, Andrei Constantin, James Gray, Andre Lukas, and Eran Palti.
A comprehensive scan for heterotic
SU(5) GUT models.
Journal of High Energy Physics, 01:047, 2014.
doi: 10.1007/JHEP01(2014)047.
URL https:
//arxiv.org/abs/1307.4787.
Lara B. Anderson, Fabio Apruzzi, Xin Gao, James Gray, and Seung-Joo Lee. A new construction of Calabi–Yau manifolds:
Generalized CICYs. Nuclear Physics B, 906:441–496, 2016. doi: 10.1016/j.nuclphysb.2016.03.016. URL https://arxiv.org/
abs/1507.03235.
Lara B. Anderson, Xin Gao, James Gray, and Seung-Joo Lee. Fibrations in CICY threefolds. Journal of High Energy Physics,
10:077, 2017. doi: 10.1007/JHEP10(2017)077. URL https://arxiv.org/abs/1708.07907.
Lara B. Anderson, Andrei Constantin, James Gray, Yang-Hui He, Seung-Joo Lee, and Andre Lukas. CIPro package: Complete
intersections in products of projective spaces and line bundles. arXiv:2606.27588v1, 2026. URL https://arxiv.org/abs/26
06.27588v1.
Manjul Bhargava. Generalized factorials and fixed divisors over subsets of a Dedekind domain. Journal of Number Theory, 72
(1):67–75, 1998. doi: 10.1006/jnth.1998.2220.
Ralph Blumenhagen, Benjamin Jurke, Thorsten Rahn, and Helmut Roschy. Cohomology of line bundles: A computational
algorithm. Journal of Mathematical Physics, 51(10):103525, 2010. doi: 10.1063/1.3501132. URL https://arxiv.org/abs/10
03.5217v3.
Raoul Bott. Homogeneous vector bundles. Annals of Mathematics, 66(2):203–248, 1957. doi: 10.2307/1969996.
Volker Braun. On free quotients of complete intersection Calabi–Yau manifolds. Journal of High Energy Physics, 04:005, 2011.
doi: 10.1007/JHEP04(2011)005. URL https://arxiv.org/abs/1003.3235.
Callum Brodie, Andrei Constantin, Andre Lukas, and Fabian Ruehle. Flops for complete intersection Calabi–Yau threefolds.
Journal of Geometry and Physics, 186:104767, 2023. doi: 10.1016/j.geomphys.2023.104767. URL https://arxiv.org/abs/21
12.12106v2.
Philip Candelas, A. M. Dale, C. A. Lütken, and Rolf Schimmrigk. Complete intersection Calabi–Yau manifolds. Nuclear
Physics B, 298:493–525, 1988. doi: 10.1016/0550-3213(88)90352-5.
Philip Candelas, Andrei Constantin, and Challenger Mishra. Calabi–Yau threefolds with small Hodge numbers. Fortschritte
der Physik, 66:1800029, 2018. doi: 10.1002/prop.201800029. URL https://arxiv.org/abs/1602.06303.
Federico Carta, Alessandro Mininno, and Pramod Shukla.
Divisor topologies of CICY 3-folds and their applications to
phenomenology. Journal of High Energy Physics, 05:101, 2022. doi: 10.1007/JHEP05(2022)101. URL https://arxiv.org/ab
s/2201.02165.
Aditi Chandra, Andrei Constantin, Cristofero S. Fraser-Taliente, Thomas R. Harvey, and Andre Lukas. Enumerating Calabi–
Yau manifolds: Placing bounds on the number of diffeomorphism classes in the Kreuzer–Skarke list. Fortschritte der Physik,
72(5):2300264, 2024. doi: 10.1002/prop.202300264. URL https://arxiv.org/abs/2310.05909.
Andrei Constantin and Andre Lukas. Formulae for line bundle cohomology on Calabi–Yau threefolds. Fortschritte der Physik,
67:1900084, 2019. doi: 10.1002/prop.201900084. URL https://arxiv.org/abs/1808.09992.
Andrei Constantin, James Gray, and Andre Lukas. Hodge numbers for all CICY quotients. Journal of High Energy Physics,
01:001, 2017. doi: 10.1007/JHEP01(2017)001. URL https://arxiv.org/abs/1607.01830.
Mehmet Demirtas, Andres Rios-Tascon, and Liam McAllister.
CYTools: A software package for analyzing Calabi–Yau
manifolds, 2022. URL https://arxiv.org/abs/2211.03823.
docxology. template v5.0.2. URL https://github.com/docxology/template/releases/tag/v5.0.2.
William Fulton. Intersection Theory. Springer, 2 edition, 1998. doi: 10.1007/978-1-4612-1700-8.
Marianne Gagnon and Quang Ho-Kim. An exhaustive list of complete intersection Calabi–Yau manifolds. Modern Physics
Letters A, 9:2235–2243, 1994. doi: 10.1142/S0217732394002094.
Alice Garbagnati and Bert van Geemen. Examples of Calabi–Yau threefolds parametrised by Shimura varieties. Rendiconti
del Seminario Matematico, Università e Politecnico di Torino, 68(3):271–287, 2010. URL https://arxiv.org/abs/1005.0478.
James Gray and Juntao Wang. Free quotients of favorable Calabi–Yau manifolds. Journal of High Energy Physics, 07:116,
2022. doi: 10.1007/JHEP07(2022)116. URL https://arxiv.org/abs/2112.12683.
James Gray, Alexander S. Haupt, and Andre Lukas. All complete intersection Calabi–Yau four-folds. Journal of High Energy
Physics, 07:070, 2013. doi: 10.1007/JHEP07(2013)070. URL https://arxiv.org/abs/1303.1832.
26

## Page 28

py-CIPro
Complete-intersection geometry
James Gray, Alexander S. Haupt, and Andre Lukas. Topological invariants and fibration structure of complete intersection
Calabi–Yau four-folds. Journal of High Energy Physics, 09:093, 2014a. doi: 10.1007/JHEP09(2014)093. URL https:
//arxiv.org/abs/1405.2073.
James Gray, Alexander S. Haupt, and Andre Lukas. Calabi–Yau fourfolds in products of projective space. In String-Math
2013, volume 88 of Proceedings of Symposia in Pure Mathematics, pages 281–290. American Mathematical Society, 2014b.
doi: 10.1090/pspum/088/01470.
Paul S. Green, Tristan Hübsch, and Carsten A. Lütken. All the Hodge numbers for all Calabi–Yau complete intersections.
Classical and Quantum Gravity, 6:105–124, 1989. doi: 10.1088/0264-9381/6/2/006.
Robin Hartshorne. Algebraic Geometry, volume 52 of Graduate Texts in Mathematics. Springer, 1977. doi: 10.1007/978-1-
4757-3849-0.
Anming He and Philip Candelas. On the number of complete intersection Calabi–Yau manifolds. Communications in Mathe-
matical Physics, 135(1):193–199, 1990. doi: 10.1007/BF02097661.
Yang-Hui He, Zhi-Gang Yao, and Shing-Tung Yau. Distinguishing Calabi–Yau topology using machine learning. Harvard Data
Science Review, 8(1), 2026. doi: 10.1162/99608f92.b56a4380. URL https://hdsr.mitpress.mit.edu/pub/gp2772c2/release/1.
Friedrich Hirzebruch. Arithmetic genera and the theorem of Riemann–Roch for algebraic varieties. Proceedings of the National
Academy of Sciences, 40(2):110–114, 1954. doi: 10.1073/pnas.40.2.110.
Shinobu Hosono, Albrecht Klemm, Stefan Theisen, and Shing-Tung Yau. Mirror symmetry, mirror map and applications to
complete intersection Calabi–Yau spaces. Nuclear Physics B, 433:501–554, 1995. doi: 10.1016/0550-3213(94)00440-P.
JamesGray-Physics. CIPro release v1.0, 2026. URL https://github.com/JamesGray-Physics/CIPro/releases/tag/v1.0.
P. E. Jupp. Classification of certain 6-manifolds. Mathematical Proceedings of the Cambridge Philosophical Society, 73(2):
293–300, 1973. doi: 10.1017/S0305004100076854.
Evelyn M. Kitagawa. Components of a difference between two rates. Journal of the American Statistical Association, 50(272):
1168–1194, 1955. doi: 10.1080/01621459.1955.10501299.
Magdalena Larfors and Robin Schneider. Line bundle cohomologies on CICYs with Picard number two. Fortschritte der
Physik, 67(12):1900083, 2019. doi: 10.1002/prop.201900083. URL https://arxiv.org/abs/1906.00392.
Robert Lazarsfeld. Positivity in Algebraic Geometry I: Classical Setting: Line Bundles and Linear Series. Springer, 2004. doi:
10.1007/978-3-642-18808-4.
Solomon Lefschetz. L’Analysis situs et la géométrie algébrique. Gauthier-Villars, Paris, 1924. URL https://books.google.com
/books?id=1HRtAAAAMAAJ.
Aaron Meurer, Christopher P. Smith, Mateusz Paprocki, Ondřej Čertík, Sergey B. Kirpichev, Matthew Rocklin, AMiT Kumar,
Sergiu Ivanov, Jason K. Moore, Sartaj Singh, Thilina Rathnayake, Sean Vig, Brian E. Granger, Richard P. Muller, Francesco
Bonazzi, Harsh Gupta, Shivam Vats, Fredrik Johansson, Fabian Pedregosa, Matthew J. Curry, Andy R. Terrel, Štěpán
Roučka, Ashutosh Saboo, Isuru Fernando, Sumith Kulal, Robert Cimrman, and Anthony Scopatz.
SymPy: symbolic
computing in Python. PeerJ Computer Science, 3:e103, 2017. doi: 10.7717/peerj-cs.103.
Krishnan Rajkumar, Arikatla Satyanarayana Reddy, and Devendra Prasad Semwal. Fixed divisor of a multivariate polynomial
and generalized factorials in several variables. Journal of the Korean Mathematical Society, 55(6):1305–1320, 2018. doi:
10.4134/JKMS.j170684. URL https://arxiv.org/abs/1803.05780.
University of Oxford, Theoretical Physics. The list of complete intersection Calabi–Yau three-folds. URL https://www-
thphys.physics.ox.ac.uk/projects/CalabiYau/cicylist/.
C. T. C. Wall. Classification problems in differential topology. V. on certain 6-manifolds. Inventiones Mathematicae, 1(4):
355–374, 1966. doi: 10.1007/BF01389738. Corrigendum in volume 2, page 306 (1967).
Juntao Wang. Hilbert functions and line bundle cohomology on CICY threefolds. arXiv:2606.22275v1, 2026. URL https:
//arxiv.org/abs/2606.22275v1.
Stephen M. Watt. Functional decomposition of symbolic polynomials. In International Conference on Computational Sciences
and Its Applications, pages 353–362. IEEE Computer Society, 2008. doi: 10.1109/ICCSA.2008.23. URL https://cs.uwaterl
oo.ca/~smwatt/pub/reprints/2008-casa-symdecomp.pdf.
Wolfram Research. Wolfram client library for python, a. URL https://reference.wolfram.com/language/WolframClientForP
ython/.
Wolfram Research. DumpSave: Wolfram language documentation, b. URL https://reference.wolfram.com/language/ref/D
umpSave.html.
27


---
*Extraction method: pymupdf*
