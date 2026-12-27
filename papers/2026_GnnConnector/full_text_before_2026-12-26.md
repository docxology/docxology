# Full Text: Testing structural fidelity and information loss in Generalized Notation Notation connectors

> Extracted from `gnn-connector-paper.pdf`

> 6 figures extracted to `images/`

---

## Page 1

Testing structural fidelity and information
loss in Generalized Notation Notation
connectors
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25644622

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Comparing the directed graphs
Figure 1: The GraphML round trip preserves the declared structure even though the native file digests
differ.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Locating the DOT losses
Figure 2: The first import reports eight layout attributes and the reimport reports rank direction alone.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Applying the resource policy
Figure 3: An estimate of three nodes exceeds the limit of one. The exporter returns no artifacts.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Checking the target formats
Figure 4: The vehicle export changes state and transition counts while repeated database writes retain a
single graph.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Comparing the directed graphs
1
2
Locating the DOT losses
2
3
Applying the resource policy
3
4
Checking the target formats
4
5
Abstract
6
6
What a native round trip measures
6
7
Structural agreement, recorded information loss, and refused output
6
7.1
What independent target readers recovered
. . . . . . . . . . . . . . . . . . . . . . . . . .
7
8
Reproducing and interpreting the claims
8
9
Conclusion
8
10 Availability
8
10.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
5

## Page 7

5
Abstract
A converter can preserve a model’s graph while discarding how the source displayed it. We test how
a connector for Generalized Notation Notation (GNN) lets a reader distinguish these outcomes. Two
native documents enter a canonical intermediate representation, are exported, and are read again. A
GraphML fixture retained its declared structural projection with 0 recorded loss items. A Graphviz DOT
fixture retained its projection while the first import recorded discarded layout and style attributes. A
third case exposed the same model to a resource-constrained export. The exporter refused the request
before producing an artifact. Stage-by-stage reports separate information lost when a source first enters
the model from differences introduced by later transformations. The claims apply to the named fixtures,
projections, and resource policy.
6
What a native round trip measures
Exchanging graphs across tools requires deciding which properties should survive translation. General-
ized Notation Notation (GNN) describes active inference models as text [Smékal and Friedman, 2023,
Friedman, 2026], and other communities keep related models in formats of their own. Systems biology
met a similar need with a shared exchange language for biochemical networks [Hucka et al., 2003]. In
bidirectional transformations, stating a round-trip law makes the choice of preserved properties testable
[Foster et al., 2007]. Two formats seldom hold exactly the same information, so useful transformations
need not be bijections [Stevens, 2010]. A comparison therefore has to name the differences it ignores.
Our unit of comparison is the connector’s declared projection of a canonical intermediate representation
(CIR). Each connector interprets values from its native document and selects the CIR components its
fidelity level compares. Such a test is useful for model exchange whenever the downstream reader needs
those components.
We supplied two files held in the repository’s conformance corpus. The first is an independently authored
GraphML fixture in the style emitted by NetworkX. GraphML defines a graph interchange vocabulary
with extensible data keys [Brandes et al., 2002]. The second file was produced by Graphviz from the
repository’s own Appendix E graph. It includes the positions and dimensions the layout tool computed.
The experiment reads those frozen inputs and requires only the Python connector package.
For each native file the public API runs import, export, and reimport. It compares the first CIR graph
with the last under the connector’s claimed structural projection. It retains each stage’s loss items and
the content hashes of the native input and exported artifact. The result therefore answers two questions
independently. Did the projected CIR graphs agree? Which information did any individual stage report
discarding?
We also evaluated admission independently of representation fidelity. Starting from the GraphML fixture’s
CIR graph, we invoked the public DOT export operation with a maximum node count of 1. All three
cases use the built-in connectors and the default configuration, except for this single changed resource
limit.
7
Structural agreement, recorded information loss, and refused output
Both fixtures passed their declared structural comparison. The stage receipts identify where the two
conversions differ.
6

## Page 8

Figure 5: The first import creates the reference graph for the fidelity comparison. Loss recorded on that
arrow can coexist with equality between the reference and reimported projections.
For the GraphML fixture, the authored variables and connections supported the connector’s declared
structural comparison. The evidence records the input and exported graph by digest so a reader can
repeat the comparison even though the exported serialization has its own identity.
For DOT, the first import recorded LOSS-DOT-ATTRIBUTES for layout and style attributes including
the bounding box, positions, and dimensions. The export and reimport still agreed with the structural
projection of the graph after that first import. Inspecting only the difference list would hide the point
at which the original diagram’s appearance was lost. The final import also recorded a rank-direction
attribute on the exported graph. These are distinct observations about different input bytes.
Input
Level
Differences
Initial loss
GraphML
L1
0
None recorded
DOT
L1
0
Layout and style
The constrained DOT export estimated 3 nodes against the limit of 1, returned refused, and produced
0 artifacts. A refused request has no translated model on which to assess fidelity. The receipt retains
the estimate and reason, allowing a downstream caller to distinguish a policy decision from a conversion
error.
7.1
What independent target readers recovered
The SysML v2 Pilot 0.63.1 parsed six named states and eight transitions in the original vehicle model. Its
parse of the Connector export recovered four top-level states and 28 transitions. The conversion expands
transitions across the actions of the selected factor, so source and export have different state structures.
Removing a closing brace caused the reference parser to reject the document.
7

![page8_img1.png](images/page8_img1.png)

## Page 9

Neo4j Community 5.26.0 executed the GraphML-derived Cypher twice in the same database.
The
database returned the same graph identifier, three typed vertices and two directed relationships after
the second execution. A separate query with an undefined variable failed.
8
Reproducing and interpreting the claims
From the repository root, run ./run.sh setup and ./run.sh paper-evidence. The second command
executes the public interfaces against the committed fixtures, rebuilds the result records in memory, and
compares them with the committed evidence and manuscript variables. An input change, a different
projection result, or different reported loss invalidates that comparison. The same command regenerates
the opening figures in memory and compares their SVG bytes. The independent reader panel uses the
recorded Java results. Its checks include the two input digests and the direction of each recovered edge.
The manuscript README gives the source paths, rendering command, and link to fixture provenance.
These examples establish agreement at one declared fidelity level for two input documents. The mea-
surements do not cover all inputs accepted by these connectors. A producer can omit a property before
serialization, a connector can fail to detect an unsupported construct, and an application may depend
on visual attributes that the selected projection omits. A broader interoperability study would therefore
need independently labeled cases for the properties that application consumes and execution against its
target readers. Here the archived Graphviz output is consumed as data. The experiment makes no timing
or live-tool portability claim.
The independent reference-reader experiment uses pinned Java distributions, an original vehicle model
and the same GraphML fixture. The companion software guide identifies the distributions and commands.
The machine-readable reference receipt records the engine checksums, exported artifact digests, observed
states and directed edges. These comparisons establish grammar acceptance and graph recovery under the
named engines. Full behavioral equivalence and arbitrary Cypher semantics require separate experiments.
9
Conclusion
Two native documents kept their declared structure through import, export and reimport. The GraphML
case recorded no loss. The DOT case lost layout and style at the first import, and a comparison of the
final graphs alone would have missed it. A third request was refused before any artifact existed. A reader
who wants to know what a conversion preserved needs three facts: the projection that was compared, the
loss recorded at each stage, and whether the request was admitted. The receipts record all three for the
named inputs. Extending the claim to other tools requires cases labeled by people who use those tools,
and runs against the readers they depend on.
10
Availability
The source, both fixtures, the evidence receipts and the scripts that regenerate the opening figures are in
the public repository. Version 2026.12.16 of the software is archived on Zenodo [Active Inference Institute,
2026]. The software is available under the Apache License 2.0. The text and original figures of this paper
are available under the Creative Commons Attribution 4.0 International license.
8

## Page 10

10.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search,
figures and writing. This is a preprint. The computational checks do not constitute independent peer
review.
9

## Page 11

References
Active Inference Institute. Gnn-connector: typed connectors for Generalized Notation Notation, version
2026.12.16, 2026. URL https://doi.org/10.5281/zenodo.25308176.
Ulrik Brandes, Markus Eiglsperger, Ivan Herman, Michael Himsolt, and M. Scott Marshall. GraphML
progress report: Structural layer proposal. In Graph Drawing, pages 501–512. Springer, 2002. doi:
10.1007/3-540-45848-4_59.
J. Nathan Foster, Michael B. Greenwald, Jonathan T. Moore, Benjamin C. Pierce, and Alan Schmitt.
Combinators for bidirectional tree transformations: A linguistic approach to the view-update problem.
ACM Transactions on Programming Languages and Systems, 29(3):17, 2007. doi: 10.1145/1232420.12
32424.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zeno
do.7803313. Project DOI for all versions.
M. Hucka, A. Finney, H. M. Sauro, H. Bolouri, J. C. Doyle, H. Kitano, et al. The systems biology
markup language (SBML): a medium for representation and exchange of biochemical network models.
Bioinformatics, 19(4):524–531, 2003. doi: 10.1093/bioinformatics/btg015.
Jakub Smékal and Daniel Ari Friedman. Generalized Notation Notation for Active Inference models.
Active Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
Perdita Stevens. Bidirectional model transformations in QVT: semantic issues and open questions. Soft-
ware and Systems Modeling, 9(1):7–20, 2010. doi: 10.1007/s10270-008-0109-9.
10


---
*Extraction method: pymupdf*
