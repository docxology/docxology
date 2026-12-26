# Full Text: Generative Models as Models of Coherent Theories: Generalized Notation Notation, functorial schemas, and the FEP_Formal bridge

> Extracted from `gnn-categorical-paper-2026.12.26.pdf`

> 16 figures extracted to `images/`

---

## Page 1

Generative Models as Models of Coherent
Theories
Generalized Notation Notation, functorial schemas, and the FEP_Formal bridge
Daniel Ari Friedman
Active Inference Institute
daniel@activeinference.institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662293

![page1_img1.png](images/page1_img1.png)

## Page 2

1
The coin model
Figure 1: On the grid with halves, 27 of 4096 assignments satisfy the stochastic laws.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
Testing stochastic laws
Figure 2: Exact binary arithmetic admits 7 models. Reading decimals as rationals admits 11.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
Directional Fisher information
Figure 3: In this chain, local information falls from 4 to 1764/2491 as the likelihoods mix the states.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
The formal crosswalk
Figure 4: Of 74 entries, 70 identify Lean declarations and 4 have no Lean counterpart.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
The coin model
1
2
Testing stochastic laws
2
3
Directional Fisher information
3
4
The formal crosswalk
4
Abstract
7
5
Introduction
7
5.1
Contributions and their status . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
6
Coherent theories, schemas and hard coding
9
6.1
Coherent logic and its models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
6.2
Schemas are theories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
6.3
Term-defined morphisms
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
6.4
Hard coding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
12
6.5
Gluing and identifying . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7
Generative models as models
13
7.1
The connection graph is a schema . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7.2
Arithmetic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
7.3
Three theories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
7.4
Prediction is a reduct . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
7.5
Inversion is a translation into a relation
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
17
7.6
Markov kernels and string diagrams . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
8
Results
19
8.1
Models and their schemas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19
8.2
Which authored models are stochastic . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
8.3
Prediction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24
8.4
Composing predictions across named model interfaces . . . . . . . . . . . . . . . . . . .
26
8.5
Instance checks by enumeration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
9
Working with GNN
31
9.1
From a theory back to GNN files . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
9.2
What a numerical pipeline does on load . . . . . . . . . . . . . . . . . . . . . . . . . . . .
32
9.3
Factorized models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
9.4
Tying and structural hypotheses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
36
9.5
Ties and fixes in a GNN file
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
10 The bridge to FEP_Formal
38
10.1 What each side provides . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
10.2 The crosswalk . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
39
10.3 Ontology bindings
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40
11 The Lean library
41
5

## Page 7

12 Discussion
49
12.1 What the logical presentation adds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
12.2 Limits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
12.3 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
13 Software and reproducibility
52
13.1 Availability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
13.2 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
6

## Page 8

Abstract
A generative model in Active Inference is usually given as a handful of probability tensors. This paper
presents such a model as a model of a formal theory, in the sense of categorical logic. The approach
follows Pugh, Grundy, Cirstea and Harris, who present a neural network architecture as a coherent
category whose set-valued models are the networks of that architecture [Pugh et al., 2026]. Here the
same method is applied to discrete generative models written in Generalized Notation Notation (GNN)
[Smékal and Friedman, 2023].
Three theories are built for each model shape over a chosen arithmetic. The architecture theory has
every assignment of tensor entries as a model. The stochastic theory adds coherent sequents saying
that each probability tensor is non-negative with unit columns. The fixed theory identifies each entry
with its authored value. The connection graph of a GNN file is a functorial schema, and prediction is
the reduct of a model along an interpretation of theories.
The constructions are implemented as finite presentations in a tested Python package, and each claim
carries one of six statuses: cited, instance-checked, checked in the Lean library of this repository,
checked in Lean upstream, a proposition proved by hand in the manuscript, or analogy. Applied
to 15 GNN models, the stochastic theory separates exact from approximate normalization and one
axis order from another.
Under exact binary floating point 7 of the 15 authored models satisfy
it, and under exact rational reading of the authored decimals 11 do.
A numerical pipeline that
renormalizes on load cannot make these distinctions. A Lean library proves the satisfaction lemma,
the hard-coding proposition and its corollaries for many-sorted coherent theories, and proves that
the models of the stochastic theory over the rationals are the payloads meeting the stochasticity
conditions of FEP_Formal’s conformance predicate. A crosswalk of 74 entries ties the package to the
Lean declarations of FEP_Formal [Friedman, 2026b], and records the 4 constructions that have no
Lean counterpart yet.
5
Introduction
A discrete generative model for Active Inference is specified by a likelihood 𝐴, a transition tensor 𝐵,
preferences 𝐶, an initial state prior 𝐷and a policy prior 𝐸[Parr et al., 2022, Da Costa et al., 2020, Smith
et al., 2022]. Generalized Notation Notation (GNN) writes such a model as a plain text file with a
state space block, a list of connections between variables, and an initial parameterization [Smékal and
Friedman, 2023]. A GNN file is therefore two things at once: a graph of variables, and a set of numbers
arranged in tensors.
Categorical logic offers a single account of both. A theory in coherent logic has a syntactic category,
and a model of the theory in a category 𝒞is a structure-preserving functor from that syntactic category
to 𝒞[Makkai and Reyes, 1977, Johnstone, 2002, Pitts, 2001]. Spivak’s functorial data model treats a
database schema as a small category and an instance as a functor to sets [Spivak, 2012]. Pugh, Grundy,
Cirstea and Harris combine the two: a functorial schema has a coherent theory with the same models,
data can be hard coded into a theory so that every model contains it, and a dense feed-forward network
architecture over floating point numbers is a coherent category whose set-valued models are exactly the
networks of that architecture [Pugh et al., 2026]. In their account a network architecture is a hypothesis
about data, and prediction is precomposition with a coherent functor.
This paper carries that program from neural networks to generative models. The question is what
theory a GNN file is a model of. The answer has three layers, each a coherent theory extending the last,
and one design decision that the neural network case does not need. Networks are deterministic, so
their theories say nothing about probability. A generative model’s tensors are probability kernels, and
7

## Page 9

the statement that a column sums to one must be written in the logic. Section 7 writes it as a coherent
sequent over the hard-coded arithmetic. This has a consequence that can be measured: whether an
authored model satisfies the sequent depends on the arithmetic, and Section 8 reports where exact
binary floating point, a tolerance, and exact rationals disagree on real GNN files.
The work is connected to FEP_Formal, a Lean formalization of the Free Energy Principle and Active In-
ference [Friedman, 2026b, The mathlib Community, 2020]. FEP_Formal defines finite laws and kernels,
a category of finite stochastic kernels with a predictive functor, a generative model structure, and a de-
notation of GNN documents into that structure. Section 10 gives a declaration-level crosswalk between
those Lean objects and the constructions here, and states which side supplies which evidence.
5.1
Contributions and their status
Every claim in this paper has one of six statuses.
• Cited. A theorem of a cited source, used as stated there.
• Instance-checked. A statement verified here by exhaustive enumeration or exact computation
on specific finite cases. An instance check is evidence about those cases. It is not a proof of the
general statement.
• Lean-checked. A theorem of the Lean library in this repository, proved against Mathlib with no
placeholder and no added axiom, in the scope stated beside it. Where the scope is narrower than
the statement in the text, the text says so.
• Lean-checked upstream. A declaration in FEP_Formal at the pinned revision. This project reads
the Lean sources and does not rebuild them.
• Proposition. A statement proved by hand in the manuscript, with its proof in the text; instance
checks are kept distinct.
• Analogy. A structural correspondence that is argued and not formalized.
With that vocabulary, the contributions are these.
1. A finite presentation of the hard-coding construction, with a proof that its set-valued models
are the structures isomorphic to the given one (Proposition 2), Lean-checked for many-sorted
signatures, both for the four axiom families and for the hard coding written as a coherent theory,
and instance-checked by enumeration.
2. The architecture, stochastic and fixed theories of a discrete generative model (Definition 10), with
the stochastic sequents as the extension beyond the deterministic case.
3. Prediction as the reduct along an interpretation of theories, and the condition under which that
interpretation preserves the law axioms (Proposition 3), Lean-checked on models for the eval-
uation translation over commutative semirings, together with a Lean-checked counterexample
outside them. Bayesian inversion as a translation that sends a posterior relation to Bayes’ rule
with the division cleared; over a finite commutative ring in which every element is non-negative
and unit holds exactly of one, its translated sequents hold in a model exactly when the evidence
of that model is invertible (Proposition 4), which is instance-checked and Lean-checked, on any
carriers with the hard coding included.
4. A software package that reads GNN files through the pinned GNN parser, in the single-factor
layout and in the factorized layout with one tensor for each modality and each state factor (Section
9.3), builds these theories, checks models against them, writes models and whole model classes
back as GNN files, and regenerates every number in this paper from a ledger (Section 9).
5. Tying and fixing of tensor entries as structural hypotheses, with the number of models of a tied
architecture (Proposition 5) and a notation for declaring them in a GNN file (Section 9.5).
6. A Lean library of 9239 lines that proves the lemma, the proposition and the corollaries above
for many-sorted coherent theories and proves that the models of the stochastic theory over the
8

## Page 10

rationals are the payloads meeting the stochasticity fields of FEP_Formal’s conformance predicate
(Section 11), and a crosswalk to FEP_Formal that is verified against the Lean sources at the pinned
revision.
The package constructs presentations and their set-valued models. For a schema whose category is
finite it also builds two parts of the syntactic category of the schema theory: the term category, and
the objects given by equations in contexts of several variables with the morphisms that terms define,
together with a decision of entailment between coherent formulas of the schema theory in all set-valued
models. It does not construct the syntactic category of a coherent theory or the two-dimensional colim-
its of coherent categories. Those are cited [Pugh et al., 2026, Kanalas, 2021], and Section 12.2 lists what
is deferred.
6
Coherent theories, schemas and hard coding
This section fixes notation and recalls the three results of Pugh and colleagues that the rest of the paper
uses. It then gives the finite presentations that the software implements.
6.1
Coherent logic and its models
Definition 1 (Signature and coherent theory). A signature Σ has sorts, operation symbols 𝑓∶𝑋1 ×⋯×
𝑋𝑛→𝑌and predicate symbols 𝑃⊆𝑋1 × ⋯× 𝑋𝑛. Terms are built from sorted variables and operations.
Coherent formulae are built from equations 𝑠= 𝑡, predicates, ⊤and ⊥by finite conjunction, finite
disjunction and existential quantification. A sequent 𝜑⊢⃗𝑥𝜓relates two coherent formulae in a context⃗
𝑥of variables that contains their free variables. A coherent theory is a set of sequents over a signature.
This is the vocabulary of the source paper and of the standard references [Pugh et al., 2026, Definitions
2.5 to 2.13; Johnstone, 2002].
Definition 2 (Structure and model). A Σ-structure 𝑀in sets assigns a set 𝑀(𝑋) to each sort, a function
to each operation and a subset to each predicate. A formula 𝜑in context⃗𝑥has an extension [[𝜑]]𝑀⊆
𝑀(⃗𝑥), defined by recursion on 𝜑. The structure satisfies the sequent 𝜑⊢⃗𝑥𝜓when
[[𝜑]]𝑀⊆[[𝜓]]𝑀.
(1)
A model of a theory 𝕋is a structure that satisfies every sequent of 𝕋. A homomorphism of structures
is a family of functions, one for each sort, that commutes with operations and preserves predicates.
Example 1 (A theory with two models on two points). Let Σ have one sort 𝑋and one operation
𝑡∶𝑋→𝑋, and let 𝕋have the single sequent ⊤⊢𝑥𝑡(𝑡(𝑥)) = 𝑥. A model is a set with an involution.
On a two-element set there are two: the identity and the swap. This theory is the schema theory of the
category with one object and one arrow that is its own inverse, and it is the first case enumerated in
Table 6.
Structures make sense in any coherent category 𝒞, which is a category with finite limits, pullback-stable
image factorizations and pullback-stable finite unions of subobjects. Every coherent theory has a syn-
tactic category Syn(𝕋), and models correspond to coherent functors:
𝕋-Mod(𝒞) ≃Coh(Syn(𝕋), 𝒞).
(2)
This is the classical theorem of Makkai and Reyes in the form used by Pugh and colleagues [Makkai
and Reyes, 1977, Pugh et al., 2026, Theorem 2.30]. Its status here is cited. The software works on the left
9

## Page 11

side of (2) with 𝒞the category of sets, where a model is a concrete table of values and validity (1) can
be decided by enumerating the context. Replacing finite disjunction with disjunction of size less than
a regular cardinal 𝜅gives 𝜅-coherent logic, and allowing all set-indexed disjunctions gives geometric
logic [Mac Lane and Moerdijk, 1994].
Definition 3 (Interpretation and reduct). A translation 𝜄from a signature Σ to a theory 𝕋sends each
sort of Σ to a sort of 𝕋, each operation to a term and each predicate to a coherent formula, with matching
sorts. It extends to terms, formulae and sequents by substitution. An interpretation 𝜄∶𝕊→𝕋is a
translation of the signature of 𝕊that sends every sequent of 𝕊to a consequence of 𝕋. For a structure 𝑀
of the signature of 𝕋, the reduct 𝜄∗𝑀interprets each sort 𝑋by 𝑀(𝜄𝑋) and each symbol by the meaning
of its image:
(𝜄∗𝑀)(𝑓) = [[𝜄(𝑓)]]𝑀,
(𝜄∗𝑀)(𝑃) = [[𝜄(𝑃)]]𝑀.
(3)
An interpretation induces a coherent functor between syntactic categories, and the reduct is precompo-
sition with it. On set-valued models it is a functor 𝜄∗∶𝕋-Mod(Set) →𝕊-Mod(Set).
Lemma 1 (Satisfaction condition). Let 𝜄be a translation from Σ to 𝕋and let 𝑀be a structure of the
signature of 𝕋. For every sequent 𝜎over Σ, the reduct 𝜄∗𝑀satisfies 𝜎if and only if 𝑀satisfies 𝜄(𝜎).
Proof. By induction on terms, the value of 𝜄(𝑡) in 𝑀under an assignment equals the value of 𝑡in 𝜄∗𝑀
under the same assignment, because (3) defines each operation of the reduct as the value of its image.
By induction on formulae, with bound variables renamed where a substitution would capture them,
[[𝜄(𝜑)]]𝑀= [[𝜑]]𝜄∗𝑀. The claim follows from (1). □
This is the satisfaction condition of institution theory for the institution of coherent logic [Goguen and
Burstall, 1992]. It has a consequence that the package relies on. Coherent logic is complete for set-
valued models [Makkai and Reyes, 1977, Johnstone, 2002], so a translation is an interpretation of 𝕊in
𝕋exactly when the reduct of every set-valued model of 𝕋is a model of 𝕊. A model whose reduct fails
a sequent of 𝕊is therefore a witness that the translation is not an interpretation. The implementation is
tested against Lemma 1 on random signatures, structures and translations. Lemma 1 is Lean-checked
for many-sorted coherent sequents and theories, and for translations that send an operation to a defined
term and a predicate to a formula (Section 11).
6.2
Schemas are theories
Definition 4 (Functorial schema and instance). A functorial schema is a small category 𝒟. An in-
stance of 𝒟is a functor 𝒟→Set, and a morphism of instances is a natural transformation.
This is Spivak’s functorial data model [Spivak, 2012]. The first result recalled here says that it is a
fragment of coherent logic.
Theorem 1 (Schemas as theories, cited). For every small category 𝒟there is a coherent theory Sch(𝒟)
with one sort for each object, one unary operation for each arrow, and one sequent ⊤⊢𝑥𝑓(𝑔(𝑥)) = ℎ(𝑥)
for each commuting triangle 𝑓𝑔= ℎ, such that for every coherent category 𝒞the category of functors
𝒟→𝒞is equivalent to Coh(Syn Sch(𝒟), 𝒞) [Pugh et al., 2026, Theorem 3.1].
The package builds Sch(𝒟) from a finite presentation of 𝒟by generating arrows and path equations,
with one sequent per defining equation. A functor out of a presented category is an assignment on gen-
erators that respects the equations, so the models are the same. The correspondence is instance-checked
in both directions: instances are models, and natural transformations are model homomorphisms (Sec-
tion 8.5).
10

## Page 12

6.3
Term-defined morphisms
Fix a schema 𝒟whose category is finite, with its theory Sch(𝒟) (Theorem 1).
Definition 5 (Objects of equations, presented models and term-defined morphisms). Because every
operation of Sch(𝒟) is unary, a term over a context⃗𝑥= (𝑥1, … , 𝑥𝑛) is a variable 𝑥𝑖followed by a path
of 𝒟out of its sort. An object of equations is a context⃗𝑥with a finite conjunction 𝐸(⃗𝑥) of equations
between such terms. Closing the equations of 𝐸under every arrow gives a congruence on the terms
over⃗𝑥, and the quotient is the presented model 𝑀𝐸: a model of Sch(𝒟) in which every element is the
class of some term, two terms being equal exactly when 𝐸, together with the sequents of Sch(𝒟), forces
them equal in every model. The generic assignment of 𝑀𝐸sends each 𝑥𝑖to its own class. A morphism
from 𝐸(⃗𝑥) to an object 𝐸′(⃗𝑦) is a tuple of terms⃗𝑡(⃗𝑥), one for each variable of⃗𝑦, such that 𝐸(⃗𝑥) proves
𝐸′(⃗𝑡(⃗𝑥)); it is term-defined by the formula 𝐸(⃗𝑥) ∧⃗𝑦=⃗𝑡(⃗𝑥).
This is the construction of Section 8.5, stated here for the proof below.
Definition 6 (Provably functional formula). A coherent formula 𝜃(⃗𝑥,⃗𝑦) over Sch(𝒟) is provably func-
tional from 𝐸(⃗𝑥) to 𝐸′(⃗𝑦) when, for a disjoint copy⃗𝑧of⃗𝑦,
𝐸(⃗𝑥) ⊢∃⃗𝑦. 𝜃,
𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦) ⊢𝐸′(⃗𝑦),
𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦) ∧𝜃(⃗𝑥,⃗𝑧) ⊢⃗𝑦=⃗𝑧,
(4)
that is, 𝜃is total on 𝐸, lands in 𝐸′, and is single-valued.
Proposition 1 (A provably functional formula is term-defined). Let 𝐸(⃗𝑥) and 𝐸′(⃗𝑦) be objects of equa-
tions of Sch(𝒟) and let 𝜃(⃗𝑥,⃗𝑦) be provably functional from the first to the second. Then there is a
morphism⃗𝑡(⃗𝑥) from 𝐸to 𝐸′ such that 𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦) and 𝐸(⃗𝑥) ∧⃗𝑦=⃗𝑡(⃗𝑥) entail each other.
Proof. Every coherent formula over a signature with no predicates is provably equivalent to a finite
disjunction of conjunctions of equations, each existentially quantified over the variables it does not
share with its context, by distributing conjunction over disjunction and moving each quantifier to the
front of the disjunct that binds it. Write 𝜃, over the context (⃗𝑥,⃗𝑦), as ⋁𝑖∃⃗𝑧𝑖. 𝜓𝑖(⃗𝑥,⃗𝑦,⃗𝑧𝑖), each disjunct an
object of equations over (⃗𝑥,⃗𝑦,⃗𝑧𝑖), as in Section 8.5.
Consider the presented model 𝑀𝐸at its generic assignment 𝜉. It is a model of Sch(𝒟) at which 𝐸(⃗𝑥)
holds, so totality gives a tuple 𝑏in 𝑀𝐸with 𝜃(𝜉, 𝑏). Every element of 𝑀𝐸is, by construction, the class
of some term over⃗𝑥, so 𝑏is represented by a tuple of terms⃗𝑡(⃗𝑥), one for each variable of⃗𝑦. Since
𝜃(𝜉, 𝑏) holds, some disjunct holds: 𝜓𝑖(𝜉, 𝑏, 𝑐) for a tuple 𝑐in 𝑀𝐸, itself represented by terms⃗𝑢(⃗𝑥) for the
quantified variables⃗𝑧𝑖. Equality in 𝑀𝐸is provable equality from 𝐸(⃗𝑥), so every equation of 𝜓𝑖(𝜉, 𝑏, 𝑐),
read back as an equation of terms in⃗𝑥, is provable from 𝐸(⃗𝑥); hence
𝐸(⃗𝑥) ⊢𝜓𝑖(⃗𝑥,⃗𝑡(⃗𝑥),⃗𝑢(⃗𝑥)),
so
𝐸(⃗𝑥) ⊢∃⃗𝑧𝑖. 𝜓𝑖(⃗𝑥,⃗𝑡(⃗𝑥),⃗𝑧𝑖),
so
𝐸(⃗𝑥) ⊢𝜃(⃗𝑥,⃗𝑡(⃗𝑥)).
(5)
Landing, applied to (5), gives 𝐸(⃗𝑥) ⊢𝐸′(⃗𝑡(⃗𝑥)), so⃗𝑡is a morphism from 𝐸to 𝐸′. Substituting⃗𝑦=⃗𝑡(⃗𝑥)
into (5) gives 𝐸(⃗𝑥) ∧⃗𝑦=⃗𝑡(⃗𝑥) ⊢𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦). For the converse, 𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦) entails 𝐸(⃗𝑥), which
by (5) entails 𝜃(⃗𝑥,⃗𝑡(⃗𝑥)); single-valuedness, instantiated at⃗𝑧∶=⃗𝑡(⃗𝑥), then turns 𝜃(⃗𝑥,⃗𝑦) ∧𝜃(⃗𝑥,⃗𝑡(⃗𝑥)) into⃗
𝑦=⃗𝑡(⃗𝑥), so 𝐸(⃗𝑥) ∧𝜃(⃗𝑥,⃗𝑦) ⊢𝐸(⃗𝑥) ∧⃗𝑦=⃗𝑡(⃗𝑥). □
Nothing in the proof assumes that⃗𝑥or⃗𝑦is a single variable; it uses the context only to carry the generic
assignment and the terms it makes available, so Proposition 1 covers objects of equations in contexts of
any number of variables alike. It fails for an object given by a disjunction of conjunctions of equations
rather than by one conjunction, because such an object presents one generic model for each disjunct
and not one generic model overall: functionality applied disjunct by disjunct, as above, gives a term on
each piece, but nothing forces the terms given by different pieces to agree as a single formula, since each
piece’s presented model has its own congruence on its own terms. Proposition 1 says nothing about a
11

## Page 13

formula between objects given by disjunctions or existential quantifiers, which are not built as objects
here.
6.4
Hard coding
The second result lets a theory contain data. Given a functor 𝐹into a well-pointed coherent category
with small sets of global elements, there is a coherent category 𝛿and a functor 𝜌into it such that every
coherent functor 𝜚out of 𝛿satisfies 𝐹≅𝜚𝜌[Pugh et al., 2026, Theorem 3.7]. Every model of the resulting
theory therefore contains the data of 𝐹. The paper obtains 𝛿as the smallest replete coherent subcategory
containing the image of 𝐹and its global elements.
For set-valued models there is a direct presentation.
Definition 7 (Hard coding of a finite structure). Let 𝑀be a finite Σ-structure. Its hard coding HC(𝑀)
extends Σ with a constant 𝑐𝑎for each element 𝑎of each sort, and has the four families of sequents (6)
below.
⊤⊢𝑥⋁𝑎∈𝑀(𝑋) 𝑥= 𝑐𝑎
for each sort 𝑋
(closure)
𝑐𝑎= 𝑐𝑏⊢⊥
for 𝑎≠𝑏in one sort
(distinctness)
⊤⊢𝑓(𝑐𝑎1, … , 𝑐𝑎𝑛) = 𝑐𝑓𝑀(⃗𝑎)
for each operation and argument tuple
(tables)
⊤⊢𝑃(𝑐⃗𝑎) or 𝑃(𝑐⃗𝑎) ⊢⊥
as⃗𝑎∈𝑃𝑀or not
(predicates)
(6)
Proposition 2 (Models of a hard coding). Let 𝑀be a finite Σ-structure and let 𝑁be a structure for
the signature of HC(𝑀). Then 𝑁is a model of HC(𝑀) if and only if the assignment 𝑎↦𝑐𝑁
𝑎is an
isomorphism from 𝑀to the reduct of 𝑁to Σ.
Proof. Write ℎ(𝑎) = 𝑐𝑁
𝑎. Closure says that ℎis surjective on each sort, and distinctness says that it
is injective. The table sequents say that ℎcommutes with every operation. The predicate sequents say
that⃗𝑎∈𝑃𝑀exactly when ℎ(⃗𝑎) ∈𝑃𝑁, so ℎpreserves and reflects predicates. A bijective homomorphism
that reflects predicates is an isomorphism. Conversely, if ℎis an isomorphism then each sequent of (6)
holds in 𝑁by transport along ℎ. □
The equivalence of Proposition 2 is Lean-checked for many-sorted signatures in two forms. The four
families of (6), read as conditions on a constant assignment, hold exactly when its components form
an isomorphism of structures. When every carrier of 𝑀is finite, a structure for the signature with
constants is a model of HC(𝑀), written as a coherent theory, exactly when its constants are such an
assignment (Section 11).
Corollary 1 (Hard codings are categorical). Any two models of HC(𝑀) are isomorphic, by a unique
isomorphism.
Proof. If 𝑁and 𝑁′ are models with constant assignments ℎand ℎ′, then ℎ′ℎ−1 is an isomorphism by
Proposition 2. Any isomorphism of models preserves constants, so it agrees with ℎ′ℎ−1 on the image
of ℎ, which is everything. □
Corollary 1 is Lean-checked for many-sorted signatures: the reducts of any two models of HC(𝑀) are
related by exactly one isomorphism that preserves the constants (Section 11).
Remark 1 (Why finiteness matters). The closure sequent uses one disjunction per sort, indexed by
the elements of that sort. It is a coherent formula only when the sort is finite. A countably infinite sort
needs a countable disjunction, and its hard coding is a geometric theory, which is the infinitary case the
source paper records separately [Pugh et al., 2026, Corollary 3.8]. This distinction returns in Section
7.2.
12

## Page 14

6.5
Gluing and identifying
The third ingredient is the calculus of colimits. The paper builds architectures as two-dimensional
colimits in the (2, 1)-category of coherent categories, which is complete and cocomplete [Kanalas, 2021,
Johnson and Yau, 2021, Pugh et al., 2026, Theorem 2.24]. Two cases are used. A pushout glues two
theories along a shared one. A coequalizer identifies two global elements 𝑓, 𝑔∶1 →𝑅, and its models
are the models in which 𝑓= 𝑔[Pugh et al., 2026, Theorem 4.14].
On presentations both have a simple form. The pushout of 𝕃and ℝover a shared subtheory is the
union of their symbols and sequents, and its set-valued models are the pairs of models that agree on the
shared part. The coequalizer adds the sequent ⊤⊢𝑓= 𝑔for two closed terms. The package implements
these two operations on presentations. It does not construct the colimits of coherent categories that they
present, and the statement that the syntactic category of the union is the pushout of syntactic categories
is cited, not checked.
7
Generative models as models
7.1
The connection graph is a schema
The Connections section of a GNN file lists directed connections x>y and undirected connections x-y
between variables.
Definition 8 (Connection schema). The connection schema of a GNN model is the category freely
generated by this graph: one object for each variable, one arrow 𝑥→𝑦for each directed connection,
and for each undirected connection a new object with one arrow to each of its two ends. No path
equations are imposed.
An undirected connection is a relation between two variables, and a relation is presented by a span. By
Theorem 1 the connection schema has a coherent theory in the fragment with sorts and unary opera-
tions only.
This schema records which variables depend on which. Its instances are families of sets and functions
of that shape. They are not generative models, because nothing in the schema mentions probability.
The numbers enter through a second theory.
7.2
Arithmetic
Tensor entries are values in a number system, and a theory that speaks about them must contain that
system.
Definition 9 (Arithmetic). The signature of arithmetic has one sort 𝑅, operations + and ⋅, constants 0
and 1, and two predicates: nonneg(𝑟), and unit(𝑟) for the values accepted as a total probability of one.
An arithmetic 𝔸is a structure of this signature.
Pugh and colleagues take 𝑅to be the floating point numbers, because they form a finite set with to-
tal operations and can be hard coded into a coherent theory [Pugh et al., 2026, Lemma 4.1]. Three
arithmetics are used here, and they differ in exactly the respect that Proposition 2 isolates.
13

## Page 15

Table 1: The arithmetics. A finite carrier gives a coherent hard coding and a countable one gives a
geometric hard coding.
Arithmetic
Carrier
Logic of its hard coding
Use
Binary floating point
finite, never listed
coherent
the paper’s choice; rounding
is part of the theory
[Goldberg, 1991]
Decimal rationals
countably infinite
geometric
each authored decimal read
as an exact rational
Grid and modular
finite, listed in full
coherent
exhaustive enumeration of
every model
For the first two rows the hard-coding axioms are not written out. Models are taken over the stated
arithmetic, with each value constant denoting its value. For the third row every axiom of (6) is gener-
ated and checked. Floating point addition is not associative, so a sum must fix its order of evaluation.
Sums are folded from the left in index order, and that order is part of the theory.
7.3
Three theories
Fix a shape: finite index sets 𝑆of hidden states, 𝑂of outcomes and, when there is control, 𝑈of actions,
and a list of tensors with their axes. The conventions follow GNN and the FEP_Formal denotation:
𝐴[𝑜, 𝑠], 𝐵[𝑠′, 𝑠, 𝑢] or 𝐵[𝑠′, 𝑠], 𝐶[𝑜], 𝐷[𝑠] and 𝐸[𝑢]. The tensors 𝐴, 𝐵, 𝐷and 𝐸are probability tensors along
their first axis. The preference tensor 𝐶is on a scale the model chooses and is left unconstrained.
Definition 10 (Architecture, stochastic and fixed theories). Let 𝔸be an arithmetic and fix a shape.
The architecture theory 𝕋arch has sorts 𝑆, 𝑂, 𝑈and 𝑅. It contains the hard coding of the index sets, the
hard coding of 𝔸, and one operation symbol for each tensor, for example 𝐴∶𝑂×𝑆→𝑅, with no further
sequents.
The stochastic theory 𝕋stoch extends it, for each probability tensor, by a non-negativity sequent and a
unit sequent. For the likelihood these are
⊤⊢𝑜,𝑠nonneg(𝐴(𝑜, 𝑠)),
⊤⊢𝑠unit(𝐴(𝑜1, 𝑠) + ⋯+ 𝐴(𝑜𝑛, 𝑠)),
(7)
where 𝑜1, … , 𝑜𝑛are the constants for the outcomes and the sum is folded from the left.
The fixed theory 𝕋fix(𝜃) of a tensor assignment 𝜃extends 𝕋stoch by one sequent ⊤⊢𝐴(𝑜𝑖, 𝑠𝑗) = 𝑐𝜃𝐴(𝑖,𝑗)
for each entry of each tensor.
Example 2 (A two-state coin). Take two states, two outcomes and tensors 𝐴and 𝐷. The architecture
has 6 entries. Over the grid arithmetic with halves, which has 4 elements, every assignment of an
element to each entry is a model of 𝕋arch, and there are 4096 of them. The stochastic theory adds a
non-negativity sequent and a unit sequent for each of 𝐴and 𝐷. Each column of 𝐴, and the vector 𝐷,
must then be one of the laws on two points that the grid can express, and the stochastic theory has 27
models. Fixing every entry leaves one. These counts are computed by enumeration (Section 8.5).
The three theories are nested, and so are their models over 𝔸. The models of 𝕋arch are all assignments
of values to tensor entries, as the models of a dense architecture are all weight assignments [Pugh et al.,
2026, Theorem 4.13]. The models of 𝕋stoch are the assignments whose probability tensors are laws in
the sense of 𝔸. The fixed theory is weight fixing in the sense of the coequalizer construction [Pugh et al.,
2026, Theorem 4.14], applied to every entry, and 𝜃is a model of 𝕋fix(𝜃) exactly when it is a model of
𝕋stoch. When it is, it is the only one. With the three theories written as many-sorted coherent theories
14

## Page 16

over a fixed arithmetic, these descriptions of their models are Lean-checked (Section 11). The Lean
theories take a listing of each index set as a parameter and fold each unit sum from the left in its order,
so the index order is one choice of that parameter. When the index sets and 𝔸are finite and their hard
coding is part of the theory, the descriptions are also Lean-checked for models on arbitrary carriers: the
models of each theory are the structures isomorphic to the structure of one of its assignments, and the
assignment is determined by the model.
Corollary 2 (The fixed theory has one model). Over a fixed arithmetic 𝔸, the theory 𝕋fix(𝜃) has exactly
one model if 𝜃satisfies the law sequents, and none otherwise. When the index sets and 𝔸are finite and
fully hard coded, any two models of 𝕋fix(𝜃) on any carriers are related by exactly one isomorphism.
Proof. The entry sequents determine every tensor operation on the constants, and the closure sequents
make the constants exhaust the index sorts, so at most one assignment satisfies them, namely 𝜃. It is
a model exactly when it satisfies (7). For the second statement the theory contains the hard coding of
the structure that 𝜃defines, so Corollary 1 applies. □
Both statements are Lean-checked (Section 11). For the first, an assignment over a fixed arithmetic is
a model of 𝕋fix(𝜃) exactly when it is 𝜃and 𝜃satisfies the law sequents. For the second, with the hard
coding of the index sets and of a finite arithmetic in the theory, a structure on any carriers is a model of
𝕋fix(𝜃) exactly when 𝜃satisfies the law sequents and the structure is isomorphic to the structure of 𝜃,
and any two models are related by exactly one isomorphism. The general form is Lean-checked as well:
the same two facts hold for the hard coding of any finite many-sorted structure taken together with any
theory over the signature with constants.
The sequents (7) are the step beyond the deterministic case. A network’s weights are unconstrained
reals, so its architecture theory needs no axioms about them. A kernel is constrained, and the constraint
is coherent because it is stated with the hard-coded arithmetic, a free variable for each conditioning
index, and one predicate. Read as in the source paper, 𝕋arch is a hypothesis about the form of a model,
𝕋stoch is the hypothesis that the form is probabilistic, and 𝕋fix(𝜃) is one fully specified model.
Remark 2 (One theory, several notions of normalized). Because unit is a symbol of the arithmetic, one
theory covers both exact and approximate normalization. Over the rationals unit(𝑟) holds when 𝑟= 1.
Over floating point it can be exact equality with one, or membership in a tolerance interval around one.
Each choice is a hard-coded unary predicate, and each gives a coherent sequent.
7.4
Prediction is a reduct
In the source paper the function that sends a network to the input-output data it produces is the action
on objects of precomposition with a coherent functor, there called the inference functor [Pugh et al.,
2026, Theorem 4.13]. The same construction applies here, with one change of name. Sending a gener-
ative model to the outcome distribution it entails is forward evaluation. In Active Inference the word
inference means inverting a model on data, by Bayes’ rule or by minimizing variational free energy
[Parr et al., 2022], which is a different operation. The reduct is therefore called the evaluation reduct,
or prediction.
Definition 11 (Evaluation translation). Let 𝕋law be the theory of a law on outcomes: sorts 𝑂and 𝑅,
their hard coding, one operation 𝑝∶𝑂→𝑅, and the law sequents (7) for 𝑝. The evaluation translation
𝜄from 𝕋law to 𝕋stoch is the identity on the shared symbols and sends the one new symbol to
𝜄(𝑝)(𝑜) = 𝐴(𝑜, 𝑠1) ⋅𝐷(𝑠1) + ⋯+ 𝐴(𝑜, 𝑠𝑚) ⋅𝐷(𝑠𝑚).
(8)
The reduct 𝜄∗𝜃of a model is its evaluation reduct.
15

## Page 17

Proposition 3 (Evaluation reduct). For every model 𝜃of 𝕋arch over 𝔸, the reduct 𝜄∗𝜃interprets 𝑝
as the predicted outcome values 𝑜↦∑𝑠𝐴𝜃(𝑜, 𝑠)𝐷𝜃(𝑠), computed in 𝔸with the left fold. If 𝔸is a
commutative semiring in which unit holds exactly of 1, zero is non-negative, and sums and products of
non-negative elements are non-negative, then 𝜄is an interpretation in the sense of Definition 3: it sends
the law sequents of 𝕋law to consequences of 𝕋stoch, so 𝜄∗restricts to a functor from models of 𝕋stoch to
models of 𝕋law.
Proof. The first statement is the definition (3) applied to (8). For the second, non-negativity of 𝜄(𝑝)(𝑜)
follows from the non-negativity sequents for 𝐴and 𝐷. For the unit sequent, commutativity, associativity
and distributivity give ∑𝑜∑𝑠𝐴(𝑜, 𝑠)𝐷(𝑠) = ∑𝑠𝐷(𝑠) ∑𝑜𝐴(𝑜, 𝑠). The unit sequent for 𝐴makes each
inner sum 1, and the unit sequent for 𝐷makes the result 1. □
The first statement of Proposition 3, and the part of the second that concerns the law sequents in models,
are Lean-checked for the translation of Definition 11 (Section 11). The first holds over every arithmetic.
For the second, under the stated hypothesis the evaluation reduct of every model of 𝕋stoch over 𝔸
is a model of the law sequents, and equivalently every such model satisfies their translations. When
the semiring is finite and hard coded, every model of 𝕋stoch on any carriers satisfies them. That 𝜄∗
acts on homomorphisms is Lean-checked for every translation into defined terms: a homomorphism
of structures is a homomorphism of their reducts, with identities and composites preserved, because
homomorphisms commute with defined terms and preserve coherent formulas. Together with the
statement about models, which needs the hypothesis on 𝔸, this makes the reduct a functor from the
models of 𝕋stoch over 𝔸to the structures that satisfy the law sequents. That 𝜄is an interpretation also
concerns the hard-coding sequents of 𝕋law, which 𝜄sends to hard-coding sequents of 𝕋stoch. For finite
index sets and a finite arithmetic this is Lean-checked as well: every model of 𝕋arch on any carriers
satisfies the translation of every hard-coding sequent of 𝕋law, and under the hypothesis on 𝔸every
model of 𝕋stoch on any carriers satisfies the translation of every sequent of 𝕋law. These Lean statements
are about set-valued models. That the translated sequents are derivable is not stated in Lean.
Remark 3 (The hypothesis is needed). The hypothesis on 𝔸holds for the rationals. It fails for floating
point, where addition is not associative, and for the grid arithmetic, where a product can leave the grid.
For the grid with halves the failure is Lean-checked: multiplication is not associative, distributivity fails,
there is a stochastic pair 𝐴, 𝐷whose every predicted value is the overflow element, and the assignment
built from that pair is a model of 𝕋stoch whose evaluation reduct is not a model of the law sequents. In
those arithmetics 𝜄is a translation that need not be an interpretation. By Lemma 1 the failure is visible
in models: there are models of 𝕋stoch whose evaluation reduct is not a model of 𝕋law. The package
reports the source sequents whose translation fails in a given model and does not assume preservation.
Corollary 3 (A dataset determines a fiber). Let 𝑞be a model of 𝕋law over 𝔸. The models 𝜃of 𝕋stoch with
𝜄∗𝜃= 𝑞are the models of the theory obtained from 𝕋stoch by adding one sequent ⊤⊢𝜄(𝑝)(𝑜𝑖) = 𝑐𝑞(𝑜𝑖)
for each outcome.
Proof. By Lemma 1 a model 𝜃satisfies the added sequent for 𝑜𝑖exactly when 𝜄∗𝜃satisfies ⊤⊢𝑝(𝑜𝑖) =
𝑐𝑞(𝑜𝑖). □
The underlying statement is Lean-checked for many-sorted coherent theories and translations into de-
fined terms: a structure is a model of a theory and its reduct is a model of a source theory exactly when
the structure is a model of the union of the theory with the translated source theory (Section 11).
Two things follow from reading prediction as a reduct. First, the dataset side has its own theory 𝕋law,
and a dataset is a model of it. Second, by Corollary 3, fitting a model to an observed law 𝑞is a search
among the models of a theory: the stochastic theory extended by the observed values. The fiber is itself
a model class of a coherent theory, obtained by the same coequalizer step that fixes a weight. This is
the lifting reading of training in the source paper [Pugh et al., 2026, 2025]. For a small arithmetic the
16

## Page 18

fiber can be listed in full (Section 8.5). Whether the optimal lift is a Kan extension for a suitable choice
of two-cells is left open in the source paper, and it is left open here.
7.5
Inversion is a translation into a relation
Prediction sends a function symbol to a term. The posterior on states given an observed outcome 𝑜
is 𝐴(𝑜, 𝑠)𝐷(𝑠) divided by the evidence 𝑒𝑜= ∑𝑠′ 𝐴(𝑜, 𝑠′)𝐷(𝑠′), and the signature of arithmetic has no
division. Division is partial, so it is not an operation of a coherent theory. The posterior is still definable,
as a relation, by clearing the division.
Definition 12 (Inversion translation). Let 𝕋post be the theory of a posterior on states: sorts 𝑆and 𝑅
with their hard coding, a predicate post(𝑠, 𝑟), and sequents saying that post relates each state to exactly
one value, that the values are non-negative, and that they sum to a unit. The inversion translation 𝜅𝑜
from 𝕋post to 𝕋stoch is the identity on the shared symbols and sends
𝜅𝑜(post)(𝑠, 𝑟) = (𝑟⋅𝑒𝑜= 𝐴(𝑜, 𝑠) ⋅𝐷(𝑠)).
(9)
Totality of post is the sequent ⊤⊢𝑠∃𝑟post(𝑠, 𝑟), which is coherent. So is the hypothesis that the evi-
dence is invertible, ⊤⊢∃𝑟(𝑟⋅𝑒𝑜= 1).
Proposition 4 (Inversion and invertible evidence). Let 𝔸be a finite commutative ring in which every
element is non-negative and unit holds exactly of 1, and let 𝜃be a model of 𝕋stoch over 𝔸. The transla-
tions under 𝜅𝑜of the sequents of 𝕋post all hold in 𝜃exactly when the evidence 𝑒𝑜of 𝜃is invertible, and
the posterior value of each state is then 𝐴(𝑜, 𝑠)𝐷(𝑠) 𝑒−1
𝑜.
Proof. If 𝑒𝑜is invertible, the equation 𝑟⋅𝑒𝑜= 𝐴(𝑜, 𝑠)𝐷(𝑠) has the one solution 𝑟= 𝐴(𝑜, 𝑠)𝐷(𝑠) 𝑒−1
𝑜, and by
distributivity these values sum to 𝑒𝑜𝑒−1
𝑜
= 1. If 𝑒𝑜is not invertible, multiplication by 𝑒𝑜is not injective,
because the ring is finite. An equation 𝑟⋅𝑒𝑜= 𝑐then has no solution or more than one, so post is not
total or not single-valued at any state. This step uses a state. With no states the evidence is the empty
sum, which is zero, and the unit sequent then asks that zero be a unit, which holds exactly when zero
is invertible. □
Over such an arithmetic, inversion is therefore a translation of theories whose translated sequents hold
in every model of the stochastic theory that also satisfies the sequent that the evidence is invertible. The
reduct along it takes such a model to its posterior, as the reduct along 𝜄takes a model to its prediction.
This is a statement about models over 𝔸, and the hard-coding sequents of 𝕋post hold in them because
the shared symbols are sent to themselves. Proposition 4 is instance-checked by listing every stochastic
model of a small shape over the integers modulo three and modulo four (Section 8.5). It is Lean-checked
(Section 11). Over every arithmetic the reduct along the inversion translation interprets post as the
relation (9). The four posterior sequents of 𝕋post are written as Lean syntax, the unit sequent with one
quantifier for each state and the sum folded along a listing, and for a finite commutative ring in which
every element is non-negative, taken as an arithmetic, a tensor assignment satisfies their translations
under 𝜅𝑜exactly when its evidence is a unit. The hard coding of 𝕋post is written as well, with no sequent
about post, and the statement holds on any carriers: a model of the hard-coded architecture theory is a
structure isomorphic to that of one tensor assignment, and it satisfies the translation of every sequent
of 𝕋post exactly when the evidence of that assignment is a unit. These are statements about set-valued
models. Finiteness is needed for the converse, since over the integers an evidence of two is not a unit
and every even joint mass still has exactly one posterior value. Over a field no finiteness is needed,
and it is Lean-checked that the relation of the reduct gives every state exactly one value, with values
summing to one for some choice, exactly when the evidence is not zero, that the value is the joint mass
divided by the evidence, and that the values sum to one. Over an ordered field with non-negativity
17

## Page 19

the order, the rationals among them, a tensor assignment with non-negative joint masses satisfies the
translations of the four sequents exactly when the evidence is not zero. Over the rationals the package
therefore computes the posterior by division and checks each value against the translated formula, and
uniqueness rests on the Lean statement and is not decided by the package.
With several state factors the same construction applies to joint states. For a likelihood 𝐿over an out-
come and a state of each of the factors 1, … , 𝑘with priors 𝐷1, … , 𝐷𝑘, the joint mass of a joint state is
𝐿(𝑜, 𝑠1, … , 𝑠𝑘) 𝐷1(𝑠1) ⋯𝐷𝑘(𝑠𝑘), the evidence is the sum of the joint masses, and the inversion transla-
tion sends a posterior relation on joint states to the same cleared equation. The posterior marginal
of one factor is a relation on the states of that factor, sent to the cleared equation for the joint masses
summed over the other factors. The proof of Proposition 4 uses only that the states form a finite set
and that the masses sum to the evidence, so it applies to joint states and, with the summed masses, to
each marginal; when the evidence is invertible the marginal value of a state is the sum of the joint poste-
rior values over the other factors, by distributivity. This is instance-checked by listing every stochastic
model of a shape with two state factors over the integers modulo two (Section 8.5). The same listing
over the integers modulo three takes some seconds rather than a fraction of one, so the package keeps
it as an opt-in slow tier, run with categorical-gnn check --slow and persisted for the manuscript to
cite by token rather than rerun on every build: models 729; cases 1458; invertible and preserved 972; not
invertible and failed 486; marginals agreeing 1458. The Lean statements about the relation are for any
finite index set and so cover joint states. The Lean statement about the translated sequents is also for a
family of state factors, with the posterior marginal of one factor as a second translation and a theorem
that each marginal posterior value is the sum of the joint values over the other factors, matching this
paragraph’s distributivity argument.
7.6
Markov kernels and string diagrams
A model of 𝕋stoch over the rationals is also a family of morphisms in the category of finite sets and
stochastic matrices: 𝐷∶1 →𝑆, 𝐴∶𝑆→𝑂and 𝐵𝑢∶𝑆→𝑆. That category is a Markov category,
where copying and discarding express joint distributions and marginals, and Bayesian inversion is a
categorical construction [Fritz, 2020, Cho and Jacobs, 2019, Baez and Stay, 2010]. In it the evaluation
reduct is the composite 𝐷; 𝐴, and the package checks that the two computations agree exactly. The
package draws the generative model as a string diagram in DisCoPy [de Felice et al., 2021] and evaluates
the diagram with exact rational matrices.
The two presentations answer different questions. The Markov category composes kernels and has no
place to say that a particular entry equals a particular number, or that two entries are tied. The coherent
theory can say both, and can vary the arithmetic, and says nothing directly about composition. Compo-
sitional accounts of Active Inference build on the Markov side [Smithe, 2022], and categorical accounts
of deep learning build on parametric maps and algebras for monads [Gavranović et al., 2024, Shiebler
et al., 2021]. The theories here are a logical presentation alongside those, and the correspondence be-
tween a model of 𝕋stoch and a diagram in the Markov category is an analogy supported by instance
checks, not a proved equivalence of categories.
18

## Page 20

8
Results
All numbers in this section are read from a ledger that the package computes from the GNN files and
the theories. None is typed into the text.
8.1
Models and their schemas
The repository carries 15 discrete models copied unchanged from the GNN example collection at the
recorded source snapshot 574a43ed2567. Table 2 lists them with the size of their connection schemas.
Every schema theory falls in the fragment with sorts and unary operations only, as Theorem 1 predicts.
Figure 5 draws one schema in full and Figure 6 shows six more.
Table 2: GNN models and their connection schemas. Directed connections become arrows and undi-
rected connections become spans. Entries is the number of tensor entries, the dimension of the archi-
tecture.
Model
File
Variables
Directed
Undirected
Entries
Fragment
Active Inference
POMDP Agent
actinf_pomdp_agent.md
11
8
3
45
schema
Bnlearn Causal
Model
bnlearn_causal_model.md
8
3
0
16
schema
THRML Positive
Categorical
Smoothing
categorical_smoothing.md
8
2
3
31
schema
Curiosity-Driven
Active Inference
Agent
curiosity_driven_agent.md
15
11
4
139
schema
Deep Planning
Horizon POMDP
deep_planning_horizon.md
21
23
9
88
schema
Dynamic Perception
Model
dynamic_perception.md
7
2
5
10
schema
Hidden Markov
Model Baseline
hmm_baseline.md
9
4
8
44
schema
Simple Markov
Chain
markov_chain.md
6
3
3
21
schema
Multi Armed Bandit
Agent
multi_armed_bandit.md
10
7
3
42
schema
POMDP GridWorld
3x3
pomdp_gridworld_3x3.md
11
8
3
509
schema
Precision-Weighted
Active Inference
Agent
precision_weighted.md
15
11
5
45
schema
PyMDP Scaling N4
T100
pymdp_scaling_N4_T100.md
10
5
5
88
schema
Simple MDP Agent
simple_mdp.md
10
7
3
88
schema
Static Perception
Model
static_perception.md
7
3
3
16
schema
Two State Bistable
POMDP
two_state_bistable.md
11
8
3
18
schema
19

## Page 21

Figure 5: The connection schema of the Active Inference POMDP agent. Boxes are GNN variables.
Small pale nodes are the apex objects of spans, one for each undirected connection. The schema has 14
objects and 14 generating arrows and no path equations.
Figure 6: Connection schemas of six further models, drawn with the same conventions. The schema of
a model is the shape of its dependencies and carries no numbers.
20

![page21_img1.png](images/page21_img1.png)

![page21_img2.png](images/page21_img2.png)

## Page 22

The three theories of Definition 10 grow with the model. Figure 7 counts their sequents by family for
three models. The hard coding of the index sets contributes the closure and distinctness families, the
stochastic theory adds one non-negativity and one unit sequent for each probability tensor, and the
fixed theory adds one equation for each tensor entry.
Figure 7: Sequents of the architecture, stochastic and fixed theories of three models over the rationals,
by family. The hard coding of the arithmetic is not written out for this arithmetic and is not counted.
8.2
Which authored models are stochastic
Each authored model is a model of its architecture theory by construction. Whether it is a model of
the stochastic theory depends on the arithmetic. Table 3 gives the result for three arithmetics: exact
binary floating point, floating point with unit widened to a tolerance, and exact rationals read from the
authored decimals. Figure 8 shows the same results as a matrix.
Table 3: Is the authored model a model of the stochastic theory, with tensors read in the order GNN
declares? A failing sequent is named with the indices of its counterexample.
Model
Float, exact
Float, tolerance
Rationals
Active Inference POMDP Agent
no: unit:B at i1=s1, i2=u1;
unit:D; unit:E
no: unit:B at i1=s1, i2=u1;
unit:D; unit:E
no: unit:B at i1=s1, i2=u1;
unit:D; unit:E
Bnlearn Causal Model
yes
yes
yes
THRML Positive Categorical
Smoothing
no: unit:B at i1=s0, i2=u0
yes
yes
Curiosity-Driven Active
Inference Agent
yes
yes
yes
Deep Planning Horizon POMDP
no: unit:B at i1=s0, i2=u0
no: unit:B at i1=s0, i2=u0
no: unit:B at i1=s0, i2=u0
Dynamic Perception Model
yes
yes
yes
Hidden Markov Model Baseline
no: unit:B at i1=s0
yes
yes
21

![page22_img1.png](images/page22_img1.png)

## Page 23

Model
Float, exact
Float, tolerance
Rationals
Simple Markov Chain
no: unit:B at i1=s0
yes
yes
Multi Armed Bandit Agent
no: unit:B at i1=s0, i2=u0;
unit:D
no: unit:B at i1=s0, i2=u0;
unit:D
no: unit:B at i1=s0, i2=u0;
unit:D
POMDP GridWorld 3x3
no: unit:A at i1=s0
yes
yes
Precision-Weighted Active
Inference Agent
no: unit:B at i1=s1, i2=u1
no: unit:B at i1=s1, i2=u1
no: unit:B at i1=s1, i2=u1;
unit:D; unit:E
PyMDP Scaling N4 T100
yes
yes
yes
Simple MDP Agent
yes
yes
yes
Static Perception Model
yes
yes
yes
Two State Bistable POMDP
yes
yes
yes
Figure 8: Satisfaction of the stochastic theory by each authored model, read in the declared order, under
each arithmetic. A check is a model. A cross marks a failing law sequent.
Over the rationals 11 of the 15 models satisfy the stochastic theory as declared. Under exact floating
point 7 do, and with the tolerance 11 do. The models that fail fall into separate kinds, and the theory
tells them apart.
Rounding is visible to the theory. 4 models are stochastic over the rationals and are not models of the
exact floating point theory: THRML Positive Categorical Smoothing, Hidden Markov Model Baseline,
Simple Markov Chain and POMDP GridWorld 3x3. Each has a column that is exactly normalized as
written in decimal and whose left-folded binary sum differs from one in the last place. The source paper
adopts floating point so that hard coding stays coherent. These cases show the price. Over floating point
the exact unit sequent is the wrong axiom for a kernel, and the tolerance has to enter the theory as a
predicate, as Remark 2 allows.
22

![page23_img1.png](images/page23_img1.png)

## Page 24

Axis order is a hypothesis the theory can test. GNN declares the transition tensor as 𝐵[𝑠′, 𝑠, 𝑢]. Some
files write the literal as one matrix per action, which puts the action axis first. When there are as many
actions as states both readings have the same shape, so no shape check distinguishes them. Table 4
re-reads every three-axis transition tensor with the action axis first. 1 models fail the unit sequent for
𝐵as declared and satisfy the whole stochastic theory when re-read: Deep Planning Horizon POMDP.
The stochastic theory settles which reading the authored numbers support without assuming one.
Table 4: The same question for the models whose three-axis transition tensor can be re-read with the
action axis first.
Model
Float, exact
Float, tolerance
Rationals
Active Inference POMDP Agent
no: unit:D; unit:E
no: unit:D; unit:E
no: unit:D; unit:E
Bnlearn Causal Model
yes
yes
yes
Deep Planning Horizon POMDP
no: unit:B at i1=s0, i2=u3
yes
yes
Multi Armed Bandit Agent
no: unit:D
no: unit:D
no: unit:D
Precision-Weighted Active
Inference Agent
yes
yes
no: unit:D; unit:E
PyMDP Scaling N4 T100
no: unit:B at i1=s0, i2=u0
no: unit:B at i1=s0, i2=u0
no: unit:B at i1=s0, i2=u0
Simple MDP Agent
yes
yes
yes
Static Perception Model
yes
yes
yes
Two State Bistable POMDP
yes
yes
yes
Truncated decimals are not laws. 3 models fail the stochastic theory over the rationals in every reading:
Active Inference POMDP Agent, Multi Armed Bandit Agent and Precision-Weighted Active Inference
Agent. The POMDP agent writes a uniform prior over its states as 0.33333 in each entry. The entries
do not sum to one, and the unit sequents for 𝐷and 𝐸fail in all three arithmetics. The file describes a
uniform distribution and specifies a sub-normalized one.
Floating point can accept what the rationals reject. The converse also occurs. Models that satisfy the
exact floating point theory in a reading in which they fail the rational one number 1: Precision-Weighted
Active Inference Agent. There the prior is a third written to the precision of a double. The decimal is
not a third, so the rational sum is not one, and the binary sum rounds to exactly one. Rounding hides
a deficit here, where in the first kind it created one.
Figure 9 puts the three sizes of deviation on one axis. Columns that are exactly normalized in both
arithmetics sit at zero. Rounding moves the floating point sum by about the spacing of doubles near
one and leaves the rational sum at zero. Truncated decimals move both by the size of the truncation,
several orders of magnitude above any rounding and on the far side of the tolerance.
23

## Page 25

Figure 9: Distance of each law column from one, as a left-folded floating point sum and as an exact
rational sum, for the tensors that have a column off one in either arithmetic. Each row is one tensor
of one model with its number of columns. A three-axis transition tensor is taken in the reading the
stochastic theory accepts. All other probability tensors of the repository’s models are exactly one in
both arithmetics.
8.3
Prediction
Table 5 gives the evaluation reduct of each authored model over the rationals: the outcome values
∑𝑠𝐴(𝑜, 𝑠)𝐷(𝑠), with any law sequent of 𝕋law that the result fails over the rationals and over exact float-
ing point. By Proposition 3 no such failure can occur over the rationals for a model of the stochastic
theory. A failure over the rationals therefore marks a model that is not stochastic, and its predicted
values inherit the missing or surplus mass of its tensors.
Table 5: Evaluation reducts of the authored models.
Model
Predicted outcome values (rationals)
Fails, rationals
Fails, float
Active Inference
POMDP Agent
(33333/100000, 33333/100000, 33333/100000)
unit:p
unit:p
Bnlearn Causal Model
(1/2, 1/2)
none
none
THRML Positive
Categorical Smoothing
(37/100, 63/100)
none
none
Curiosity-Driven
Active Inference Agent
(1/5, 1/5, 1/5, 1/5, 1/5)
none
unit:p
24

![page25_img1.png](images/page25_img1.png)

## Page 26

Model
Predicted outcome values (rationals)
Fails, rationals
Fails, float
Deep Planning Horizon
POMDP
(1/4, 1/4, 1/4, 1/4)
none
none
Dynamic Perception
Model
(11/20, 9/20)
none
none
Hidden Markov Model
Baseline
(1/5, 1/5, 1/5, 1/5, 1/10, 1/10)
none
none
Simple Markov Chain
(1/2, 3/10, 1/5)
none
none
Multi Armed Bandit
Agent
(366663/1000000, 33333/100000, 299997/1000000)
unit:p
unit:p
POMDP GridWorld 3x3
(17/20, 3/160, 3/160, 3/160, 3/160, 3/160, 3/160, 3/160,
3/160)
none
unit:p
Precision-Weighted
Active Inference Agent
(3333333333333333/10000000000000000,
3333333333333333/10000000000000000,
3333333333333333/10000000000000000)
unit:p
none
PyMDP Scaling N4
T100
(1/4, 1/4, 1/4, 1/4)
none
none
Simple MDP Agent
(1/4, 1/4, 1/4, 1/4)
none
none
Static Perception Model
(11/20, 9/20)
none
none
Two State Bistable
POMDP
(1/2, 1/2)
none
none
Where the last two columns differ, floating point rounding has changed whether the predicted values
sum to exactly one. Over the rationals the reduct agrees exactly with composition of stochastic matrices,
𝐷; 𝐴, for every model whose tensors are exact laws. Figure 10 shows the generative step as a string
diagram for three shapes.
25

## Page 27

Figure 10: One step of a discrete generative model as a string diagram in the Markov category of finite
stochastic matrices, for three model shapes. The prior 𝐷prepares a state, which is copied. One copy
passes through the likelihood 𝐴to an outcome and the other through the transition 𝐵. In (b) the action
is an open input, and in (c) it is prepared by the policy prior 𝐸.
8.4
Composing predictions across named model interfaces
Can the observation of one model serve as a state of the next? For the sensor and readout example, the
interpretation assigns the sensor outcomes and the readout states the same ordered labels. The reader
verifies the digest of each model and checks the dimensions, nonnegativity, and exact column sums
of each likelihood. Equal dimensions alone would also admit a reversal of the state meanings. The
qualification rejects a reversal of the declared labels before it multiplies the kernels.
The first prior is pushed through the sensor and then the readout. In the outcome order read-left
, read-right, this staged calculation returns [53/100, 47/100]. Applying the composite likelihood
to the same prior returns [53/100, 47/100]. These are exact rational masses. This instance checks
the interpretation recorded by manifest 60f2bd7228c8; the general predictive-composition result has
its own upstream Lean declaration in the crosswalk. An exchange of messages between running agents
would require additional assumptions about time and state updates.
How much of a change in the prior reaches the readout? We perturb the prior in direction [1, -1]
and keep both likelihoods fixed. For mass 𝑝with slope 𝑣we compute directional Fisher information
as ∑𝑥∶𝑝(𝑥)>0 𝑣(𝑥)2/𝑝(𝑥). It falls from 4 at the prior to 196/99 at the sensor and 1764/2491 at the read-
out. The direct and staged slopes agree. The sum of the weighted squared score changes equals the
information loss of 8200/2491 through the composite. This is an instance check for the stated direction.
26

![page27_img1.png](images/page27_img1.png)

## Page 28

8.5
Instance checks by enumeration
The general statements of Section 6 are cited or proved there, and Proposition 4 is proved in Section
7.5. The package also checks each one on small finite cases by listing every structure of a signature and
filtering. Table 6 gives the scope and the outcome of each check. These are instance checks, and their
value is that they exercise the implementation against the statements on cases small enough to exhaust.
Table 6: Exhaustive instance checks. Every count is computed by enumeration.
Check
Statement
Observed
Result
schema_models
For a functorial schema, instances
correspond to models of its theory, and
natural transformations to model
homomorphisms (Theorem 3.1, cited;
instance-checked here).
models per profile [1, 2, 4, 10,
1, 4, 1, 16]; transformations
equal homomorphisms on
395 of 395 pairs;
transformations per profile
[1, 8, 84, 1792, 1, 16, 4, 448]
passed
hard_coding
Every model of the hard coding of a finite
structure has a reduct isomorphic to that
structure (Theorem 3.7, cited;
instance-checked here for the presentation in
hardcode.py).
models by carrier size [0, 32,
0]; reducts isomorphic 32 of
32
passed
coequalizer
Identifying two closed terms keeps the
models in which they denote the same
element (the coequalizer step of Theorem
4.14, presentation only).
structures 243; after a = b 81;
after f(a) = b 81
passed
coequalizer_morphisms
A homomorphism between two models of
the coequalizer presentation is exactly a
homomorphism between them as structures
of the base theory: imposing an equation
adds no symbol, so it is a full subcategory of
the base theory’s models.
homomorphisms between
the 81 models, counted both
ways: 5103
passed
pushout
The pushout presentation has as models the
pairs of models that agree on the shared
theory (amalgamation).
models by carrier size [1, 8,
108]
passed
pushout_morphisms
A homomorphism of two models of the
pushout presentation is a pair of
homomorphisms of their left and right
reducts that agree on the map of the shared
reduct (amalgamation of homomorphisms,
not only of models).
homomorphisms between
the 8 glued models, counted
both ways: 48
passed
pushout_transport
A left model and a right model whose
reducts to the shared theory are only
isomorphic, not equal, still amalgamate into
a model of the pushout after transporting
the right model along that isomorphism.
m is a model of left: True; n is
a model of right: True; m and
n disagree on the shared
reduct: True; the transported
model is isomorphic to n:
True; the transported model
agrees with m on the shared
reduct: True; the amalgam of
m and the transported model
is a model of the pushout:
True
passed
arch_z2
Over Z/2 the models of the architecture
theory are all assignments to the tensor
entries, and the stochastic theory keeps those
whose columns sum to one.
assignments 8; architecture
models 8; stochastic models 2
passed
fixed_unique
The fixed theory of a generative model has
the authored tensors as its only model
among all assignments (weight fixing,
Theorem 4.14, cited; instance-checked here).
assignments 4096; models of
the fixed theory 1; the model
is the authored one
passed
27

## Page 29

Check
Statement
Observed
Result
eval_fiber
The models whose evaluation reduct is a
given outcome law form its fiber; training is
a search for a model in the fiber over the data
(Section 4, analogy).
fiber over (1/1, 0/1) 7; fiber
over (1/2, 1/2) 8; fiber over
(0/1, 1/1) 7; stochastic 27;
valid predicted law 22
passed
factorized_z2
For a shape with two state factors, the
models of the stochastic theory over Z/2 are
the assignments whose columns sum to one,
and the evaluation reduct of each is a law
equal to the sum over joint states written out.
assignments 4096; stochastic
models 64; assignments on
the wrong side 0; reducts
that are laws 64; reducts
equal to the written sum 64
passed
term_category
The functors from the term category of a
schema theory to finite sets are the models of
the theory (Theorem 3.1, cited;
instance-checked here on the part of the
syntactic category with one-variable contexts
and term-defined morphisms).
morphisms and functors 2/4,
3/3, 9/80
passed
finite_limits
For a schema whose category is finite, the
contexts with several variables and the
objects cut out by equations, with
morphisms given by terms, have products,
equalizers and pullbacks, and each model of
the schema theory sends them to sets and
functions compatibly with identities and
composition (instance-checked on a listed
family of objects; that these are all the
morphisms of the syntactic category
between such objects is not checked).
numbers of morphisms 2, 0,
1, 1, 4; 3, 0, 1, 1, 6; 1, 1, 0, 1
passed
coherent_formulas
For a schema whose category is finite,
entailment between coherent formulas of the
schema theory in all set-valued models is
decided at the generic assignments of the
models that the disjuncts of the premise
present; the image of a term-defined
morphism is a formula with the same
denotation; and every functional relation
among a bounded list of candidates is
defined by a term (instance-checked; that
truth in all models is provability is the
completeness theorem, cited).
decisions yes, no, yes, no
passed
inversion
Bayesian inversion is a translation of the
posterior theory into the stochastic theory
that sends the posterior relation to Bayes’
rule with the division cleared. Its translated
sequents hold in a model exactly when the
evidence is invertible, and the posterior is
then the joint mass times the inverse of the
evidence.
Z/3: models 27; invertible 36;
posteriors as computed 36;
Z/4: models 64; invertible 64;
posteriors as computed 64
passed
factorized_inversion
For a likelihood over two state factors, the
inversion translation sends the posterior on
joint states to Bayes’ rule with the division
cleared, and the posterior marginal of each
factor to the same rule for the summed joint
masses. The translated sequents of the joint
theory and of each marginal theory hold in a
model exactly when the evidence is
invertible, and each marginal value is then
the sum of the joint values over the other
factor.
models 64; cases 128;
invertible and preserved 64;
not invertible and failed 64;
marginals agreeing 128
passed
28

## Page 30

Figure 11 summarizes the nesting of the three theories for the smallest case, and Figure 12 places them
beside the theory of outcome laws for the coin of Example 2.
Figure 11: The three theories of the smallest shape over the integers modulo two, with the number of
sequents in each and the number of models found by exhaustive enumeration. Each theory extends the
one before it and has fewer models.
Figure 12: Theories above, model classes below, for the coin over the grid with halves. The evaluation
translation 𝜄runs from the theory of outcome laws into the stochastic theory, and its reduct 𝜄∗runs back
on models. The fixed theory extends the stochastic theory and has one model.
One check lists the fibers of the evaluation reduct. Figure 13 shows them for the coin. Several models
predict the same law, so a dataset of outcome frequencies determines a fiber and not a model, which
is the logical form of non-identifiability (Corollary 3). The fourth fiber collects the stochastic models
whose predicted values leave the grid, the case of Remark 3: over this arithmetic the evaluation trans-
lation is not an interpretation, and these models are the witnesses.
One check concerns a shape with two state factors (Section 9.3). It lists every assignment over the
integers modulo two, decides for each one from its entries alone whether every column sums to one,
compares that with membership in the models of the stochastic theory, and compares each evaluation
reduct with the sum over joint states written out.
29

![page30_img1.png](images/page30_img1.png)

![page30_img2.png](images/page30_img2.png)

## Page 31

One check builds a part of a syntactic category. For a schema whose category is finite it constructs the
term category of the schema theory, whose objects are the sorts and whose morphisms are the terms
in one variable up to provable equality, from the paths of the schema and its equations. It then lists
the functors from that category to finite sets, each as a function for every morphism, and compares
them with the models of the theory. This is Theorem 1 on the contexts with one variable and the
morphisms given by terms. The next check adds contexts of several variables. An object is a context
with a conjunction of equations between terms, and since every operation of a schema theory takes one
argument, a term is a variable followed by a path. The equations of an object generate a congruence
on the terms over its context, and the quotient is a model of the schema theory, the model the object
presents. A morphism from one object to another is a term over the context of the first for each variable
of the second, up to equality in the presented model, such that the equations of the second hold, and
it is written out as a formula. The product of two objects puts their contexts side by side, the equalizer
of two morphisms adds the equations that they agree, a pullback is a product with such equations,
and the empty context is terminal. The check runs over a family of objects for each of three schemas:
for an involution and for a map of order three, the plain object, its fixed points, its square and the
graph of the map, and for a commuting square its four sorts and the object of pairs that agree in the
corner, which is the pullback. It confirms that each presented model is a model of the schema theory,
that on one-variable objects without equations the morphisms and composites are those of the term
category, that identities and associativity hold, and that the products, the equalizers, the terminal object
and the pullbacks of maps between one-variable objects have their universal properties against every
object of the family. In each listed model it confirms that the tuples an object denotes are as many
as the homomorphisms out of its presented model, that identities go to identities and composites to
composites, and that the formula of each morphism is a functional relation. The numbers of morphisms
in Table 6 are compared with counts made by hand. This is the part of the syntactic category on objects
given by equations. Objects given by disjunctions or existential quantifiers are not built, that the term-
defined morphisms are all the morphisms of the syntactic category between these objects is not checked
here (the next check tests it over a bounded list of formulas), and the universal properties are checked
on the family and not proved.
A further check concerns the formulas that objects of equations leave out: disjunctions and existential
quantifiers. Every coherent formula of a schema theory is a disjunction of formulas that quantify ex-
istentially over a conjunction of equations, and each such disjunct presents a model, as an object of
equations does. A premise entails a conclusion in every set-valued model exactly when the conclusion
holds, in the model each disjunct of the premise presents, of the elements that the free variables name
there: an assignment that satisfies a disjunct in any model extends to a homomorphism out of the pre-
sented model, and homomorphisms preserve coherent formulas. The package decides entailment this
way and returns the presented model as a countermodel when it fails. That truth in all models is prov-
ability is the completeness theorem for coherent logic, which is cited [Makkai and Reyes, 1977]. The
check runs over the families of the previous one, with every model on carriers of at most one element
for each sort, the empty model among them, added to the listed models. It confirms that every entail-
ment the decision accepts holds in every listed model, that every one it rejects has a countermodel that
is a model of the schema theory and that the general sequent checker confirms, that the image of each
morphism, written as a formula, denotes in each model the set of values of the function the morphism
denotes, and that a disjunction entails a formula of the pool exactly when both of its parts do. It also
takes a bounded list of candidate relations between one-variable objects (conjunctions of at most two
equations, the same under one quantified variable, and disjunctions of two equations), keeps those
that are functional in every set-valued model, and finds for each a term-defined morphism with an
equivalent formula, and conversely the formula of each morphism between such objects is functional
and matched to that morphism. This is an instance check over the stated candidates, and that every
provably functional formula between objects of equations, in contexts of any number of variables, is
30

## Page 32

term-defined is Proposition 1, proved in Section 6.3 by evaluating the formula at the generic assign-
ment of the presented model it is functional on. The proof does not extend to formulas between objects
given by disjunctions, for the reason given there, and the syntactic category with these formulas as
objects is not built.
The last two checks concern inversion (Section 7.5). The first treats one state factor. It lists every stochas-
tic model of the shape with two states and two outcomes over the integers modulo three and modulo
four. For each model and each outcome it decides from the entries whether the evidence is invertible,
checks that the translated sequents of the posterior theory all hold in exactly those cases, and compares
the posterior the translated relation gives with the joint mass times the inverse of the evidence. Over
the integers modulo three the evidence that is not invertible is zero, and over the integers modulo four
it is also a zero divisor.
The second treats a likelihood over two state factors with two states each, over the integers modulo
two. It lists every stochastic model and each outcome, and confirms that the translated sequents of the
theory of a posterior on joint states hold exactly when the evidence is invertible, that the same is true of
the theory of the posterior marginal of each factor, and that each marginal value is then the sum of the
joint posterior values over the other factor. The expected counts are made by hand: the two evidences
of a model sum to one, so exactly one of them is invertible.
Figure 13: The stochastic models of the coin over the grid with halves, grouped by the outcome values
they predict. Three fibers lie over laws. The fourth holds the models whose predicted values overflow.
9
Working with GNN
The package reads GNN files, and it also writes them and compares its reading with the GNN package’s
own.
9.1
From a theory back to GNN files
A tensor assignment can be written as a complete GNN file with its state space block, connections,
parameterization and ontology annotations. Export retains the stored entries and dimensions of each
transition tensor. It preserves formal axis-order declarations. For a source without one, the export re-
tains its informal axis labels and slice descriptions as comments and leaves the formal order unspecified.
Every one of the 15 repository models was exported and read back: 15 of the exported files pass GNN’s
strict validation and type checker, and 15 read back with tensors equal to the originals entry for entry.
The same route turns a model class into files. The stochastic theory of the coin of Example 2 has 27
models over the grid with halves. Each was written as a GNN file. 27 pass GNN’s validation, and 27
31

![page32_img1.png](images/page32_img1.png)

## Page 33

satisfy the stochastic theory over the rationals when read back. A hypothesis about the form of a model,
written as a theory, is in this way a folder of GNN files, and a GNN file is a point of that folder. Table 7
shows the theory itself.
Table 7: The stochastic theory of the coin over the grid with halves, by family of sequents, as the package
prints it. The closure, distinctness, table and predicate families are the hard coding of the index sets
and of the arithmetic.
family
count
sequents
closure
3
⊤⊢𝑥∶𝑂𝑥= 𝑜0 ∨𝑥= 𝑜1; ⊤⊢𝑥∶𝑆𝑥= 𝑠0 ∨𝑥= 𝑠1; … 1 more (showing 2 of 3)
distinct
8
𝑜0 = 𝑜1 ⊢⊥; 𝑠0 = 𝑠1 ⊢⊥; … 6 more (showing 2 of 8)
table
34
⊤⊢0 + 0 = 0; ⊤⊢0 + 1
2 = 1
2; … 32 more (showing 2 of 34)
holds
4
⊤⊢0 ≥0; ⊤⊢1
2 ≥0; … 2 more (showing 2 of 4)
fails
4
overflow ≥0 ⊢⊥; unit(0) ⊢⊥; … 2 more (showing 2 of 4)
nonneg
2
⊤⊢𝑖0∶𝑂, 𝑖1∶𝑆𝐴(𝑖0, 𝑖1) ≥0; ⊤⊢𝑖0∶𝑆𝐷(𝑖0) ≥0
unit
2
⊤⊢𝑖1∶𝑆unit(𝐴(𝑜0, 𝑖1) + 𝐴(𝑜1, 𝑖1)); ⊤⊢unit(𝐷(𝑠0) + 𝐷(𝑠1))
total
57
9.2
What a numerical pipeline does on load
GNN’s canonical builder prepares a model for numerical back ends. It accepts a probability column
whose total is within 1.0e-04 of one and divides the column by its total. Table 8 sets what that step
does to each repository model beside the exact verdict of the stochastic theory over the rationals.
Table 8: GNN’s canonical builder against the stochastic theory. The second column names the tensors
the builder renormalizes, or says that it refused the file. A tensor set is exact when every probability
tensor satisfies the unit sequents over the rationals, in the order the reading uses.
Model
Renormalized
Largest change
Authored exact
Exact after GNN
Active Inference POMDP
Agent
D, E
3.3e-06
no
no
Bnlearn Causal Model
none
0
yes
yes
THRML Positive Categorical
Smoothing
B
1.1e-16
yes
no
Curiosity-Driven Active
Inference Agent
none
0
yes
yes
Deep Planning Horizon
POMDP
B
1.1e-16
no
no
Dynamic Perception Model
refused
0
yes
yes
Hidden Markov Model
Baseline
refused
1.1e-16
yes
no
Simple Markov Chain
refused
1.1e-16
yes
no
Multi Armed Bandit Agent
D
3.3e-06
no
no
POMDP GridWorld 3x3
none
0
yes
yes
Precision-Weighted Active
Inference Agent
none
0
no
no
PyMDP Scaling N4 T100
none
0
yes
yes
Simple MDP Agent
none
0
yes
yes
Static Perception Model
none
0
yes
yes
Two State Bistable POMDP
none
0
no
yes
Three observations follow from the table and from a constructed pair of files.
Renormalizing merges files that the theory separates. Take Simple MDP Agent and scale every col-
umn of its likelihood by 1.00008, which is inside the builder’s tolerance. The two files have different
32

## Page 34

authored tensors. The builder returns identical canonical tensors for them. The first satisfies the unit
sequent for A and the second does not. Downstream of the builder no computation can tell the two
files apart, and the stochastic theory can.
Renormalizing can remove exactness. 3 models are exact as authored and are not exact after the
builder’s division: THRML Positive Categorical Smoothing, Hidden Markov Model Baseline and Sim-
ple Markov Chain. The division is carried out in floating point on a column whose binary sum is
already off by a rounding error. It moves entries of these models by at most 1.1e-16, and the result
is no longer the authored decimal. Across the repository the largest change the builder makes to any
entry is 3.3e-06, for a truncated decimal prior.
Orientation is often undecidable from the data. GNN’s orientation check labels the transition tensor
of 6 of the 12 three-axis models as ambiguous. A permutation matrix, for example, is stochastic along
both axes, so its entries alone cannot distinguish next from previous states. An explicit order can resolve
that ambiguity. The checker reads the declared order of the static perception model even though its
transition slices are doubly stochastic. The unit sequent for 𝐵is a sharper test in the cases of Table 4,
where the two readings differ in more than a transpose.
None of this is a defect of GNN. A numerical pipeline has to run, and renormalizing is how it makes
a nearly normalized file runnable. The comparison shows what the logical presentation adds to it: a
statement of which files are exactly what they say, made before anything is repaired.
9.3
Factorized models
GNN writes a model with several state factors and several outcome modalities with one tensor for
each: a likelihood for each modality, and a transition tensor and a prior for each factor. The theories
of Definition 10 need no change for such a model, because a shape is any set of index sorts with any
tensors over them. Each factor, each modality and each control factor is an index sort. Each tensor is an
operation whose arguments are the sorts of its axes, and each probability tensor has the law sequents
(7) along its first axis. For a family of state factors and a family of modalities, the descriptions of the
models of the stochastic and fixed theories are Lean-checked as they are for one factor, over a fixed
arithmetic and, with finite index sets and a finite arithmetic hard coded, on any carriers (Section 11).
The Lean statement is about one layout, in which every likelihood takes a state of every factor and every
factor has a control sort and a habit operation. A file fits it in three ways, and the fit is Lean-checked
for the stochastic theory. A likelihood given over some of the factors is read through the restriction of
a joint state to those factors, and it satisfies the law sequents of the layout exactly when it is a law for
each value of the factors it names, provided every factor has a state. A transition tensor without an
action axis has a control sort with one element. A factor without a habit has an unconstrained habit
operation. The binding of a file produces a description: the number and sizes of the state factors, of the
likelihoods’ outcome sorts and of the factors’ controls, which factors each likelihood reads, and which
factors have a habit. That description is a Lean structure, and it is Lean-checked that rational tensors in
its slots, read in the layout, are a model of the stochastic theory exactly when each likelihood, transition
and prior is a law and each habit the file has is a law, preferences being unconstrained, provided every
factor has a state. The package writes the descriptions of the files below into the Lean library from its
own binding, and a test fails if the binding of a file changes without them. What Lean does not check
is that the binding program produces the description from the text of a file, and the entries of the files
are not in Lean, so that a given file is a model remains an instance check.
What a factorized file needs is a rule that says which variable indexes which axis. The package binds
state and outcome axes by name and by the Connections section, and never by size, since two factors
of one size could not be told apart. A likelihood is indexed by the observation variable that shares its
33

## Page 35

suﬀix and then by the state variables joined to it in Connections, in the order the file declares them. A
transition tensor is indexed twice by the state variable that shares its suﬀix. Its third axis is the action
variable joined to it when that variable is declared with the size of the axis. These files often declare
the action taken as a single value beside a tensor with one slice for each action, and the axis then has an
index sort of its own. Every size is then compared with the literal and with the declared dimensions,
and a file that does not fit is refused with the tensor named. A three-axis transition literal is read in the
order the file declares for it, where the single-factor analysis of Section 8 keeps the literal and reports
its readings. Applied to the single-factor models of that section, the rule gives the sizes and, with that
one difference, the tensors used there.
The evaluation translation of Definition 11 has one instance for each modality.
For a likelihood
𝐴𝑚(𝑜, 𝑠1, … , 𝑠𝑘) and the priors 𝐷1, … , 𝐷𝑘of its state axes, it sends the law symbol to
𝜄𝑚(𝑝)(𝑜) =
∑
𝑠1,…,𝑠𝑘
𝐴𝑚(𝑜, 𝑠1, … , 𝑠𝑘) ⋅𝐷1(𝑠1) ⋯𝐷𝑘(𝑠𝑘),
(10)
with the products nested from the left and the sum folded from the left in row-major order. The priors
enter as a product, so this is the prediction of a model whose factors are independent a priori, which is
how these files declare them. Proposition 3 is stated for one state factor, and Section 7.4 says which part
of it is Lean-checked. For the translation (10) in the fixed layout described above, the part about the
law sequents in models over the stated arithmetic is Lean-checked, and so is the same part for a finite
semiring on arbitrary carriers, with the hard coding of the stochastic theory included; the part about
hard-coding sequents of the theory of a law itself is not: over every arithmetic the reduct interprets
the law symbol as these predicted values, and over a commutative semiring under the hypothesis of
Proposition 3 every model of the stochastic theory over the arithmetic, or, for a finite semiring, every
model of the stochastic theory with its hard coding on any carriers, satisfies the translated law sequents
of each modality (Section 11). The Lean translation takes the order of the factors and the order of the
joint states as parameters and does not single out the row-major order. Its likelihood takes a state of
every factor, so its product runs over the priors of all factors, where the package multiplies the priors
of the state axes that a likelihood has. Lean checks the algebra that relates them: over a commutative
semiring in which every prior sums to one, the layout’s prediction equals the semiring sum, over the
states of the factors a likelihood names, of the likelihood entry times the priors of those factors, because
summing out a factor that the likelihood does not name contributes the total of its prior. That sum is
the value the package’s left fold has in a commutative semiring, and the identification of the fold with
the sum is not part of this Lean statement. The reducts below are instance checks on the files.
Table 9: Examples of the GNN repository with one tensor for each factor, modality or agent, copied
unchanged and named by their files. Factors counts state factors. Sequents is the size of the stochastic
theory. The last two columns say whether the authored tensors are a model of that theory over the
rationals and over exact floating point.
Model
Factors
Modalities
Tensors
Entries
Sequents
Rationals
Floats
factorized posterior
2
2
8
95
31
yes
yes
multi agent coordination
2
2
8
144
48
yes
yes
tmaze epistemic
2
2
8
121
40
yes
yes
Table 9 covers 3 files, of which 3 satisfy the stochastic theory over the rationals. They are the files of this
layout in which every parameter is a tensor of these theories. One of them has two agents, each with its
own states, outcomes and actions, which the theories treat as two factors with no tensor between them.
The loader refuses the repository’s hierarchical and time-varying examples with the tensor named, and
34

## Page 36

it binds one further multi-agent file that also defines environment parameters outside these theories,
which is not reported here. Two things in these files repeat what Section 8 found for single-factor files.
A transition literal written as one matrix per action has only one reading when the number of actions
differs from the number of states. The loader moves such a literal into the order that puts the action
axis last and records that it did: B_f0 of factorized_posterior, B_agent1 of multi_agent_coor
dination, B_agent2 of multi_agent_coordination. A cubic literal has two readings. The loader
reads it in the order the file declares, or as it stands when the file declares none, and the stochastic
theory decides between the two: read with the action axis first, these tensors are not models: B_loc of
tmaze_epistemic.
Table 10: The evaluation reduct of each factorized model through each of its likelihood tensors, com-
puted by (10).
Model
Likelihood
Predicted law over the rationals
Model of 𝕋law
factorized_posterior
A_m0
1/4, 1/4, 1/2
yes
factorized_posterior
A_m1
3/10, 7/10
yes
multi_agent_coordination
A_agent1
1/4, 1/4, 1/4, 1/4
yes
multi_agent_coordination
A_agent2
1/4, 1/4, 1/4, 1/4
yes
tmaze_epistemic
A_loc
1, 0, 0, 0
yes
tmaze_epistemic
A_rew
1, 0, 0
yes
Ties and fixes are declared on these tensors in the syntax of Section 9.5, with cells such as B_f1[0,1].
The exporter writes a factorized model back as a GNN file in which every index sort is a declared
variable and every tensor is joined to the variables that index it. Of the 3 files of Table 9 written this
way, 3 pass GNN’s validation and 3 bind again to the same index sorts and the same tensors. Each
prediction is also computed in the Markov category, as in Section 7.6: the priors of the state axes are
boxes side by side, the likelihood is one box from all of their wires to the outcome wire, and the value
of this string diagram is the product of the prior laws pushed through the likelihood read as a kernel
on joint states. For 6 of the 6 predictions of Table 10 the evaluation reduct, the exact Markov mirror
and the string diagram give the same law. The results ledger records these files beside the single-factor
models. One of the enumeration checks of Section 8.5 lists every assignment of a shape with two state
factors over the integers modulo two. One step of each model is also drawn as a single string diagram:
the prior of each factor is copied to every likelihood that reads it and to that factor’s transition tensor,
and a control without a habit is an input wire. For 3 of the 3 diagrams, at every assignment of the input
wires, the marginal on each outcome wire and on each next-state wire equals the sum written out from
the tensors. GNN’s own renderer reads each three-axis transition tensor through the same routine it
uses for single-factor files. Of the 5 such tensors in these files it reads 5 as the loader does. The tensors
it reads differently are: none. Each is a literal with no declared order, which GNN reads with previous
states as rows and the loader with next states as rows, and of these 0 readings by GNN the stochastic
theory accepts 0, so the theory does not decide between the two. The files this package writes back
declare an order for every such tensor, and GNN then reads 5 of the 5 as the loader does. FEP_Formal’s
conformance predicate is about one state space, one outcome space and one policy space (Section 10).
A factorized model meets it through its joint payload, which lives on the product of the state factors, the
product of the modalities and the product of the controls, with each entry the product of the entries of
the factors. FEP_Formal defines this joint payload for a factorized payload with real entries and proves
that each payload field holds of it when the field holds of every component. It is Lean-checked here
that the joint payload of a rational factorized assignment, cast to the reals, is the cast of the products of
the rational entries, and that if the assignment satisfies the law sequents, then its joint payload meets
the likelihood, transition and initial-state fields of that predicate, and the habit field as well when every
factor has a habit, a factor without a control being read as one with a single action. The converse fails,
35

## Page 37

since priors with totals two and one half have a product that is a law. The package forms each field entry
by entry over exact rationals when the file has the tensors the product needs: of the 9 fields formed for
these files, 9 hold, the largest having 2304 entries. The habit field is formed for 0 files because none
declares a habit, and no field is left out for its size, which the package limits. The document fields of
the predicate are about a document in the single-factor layout: that it is well formed, that it declares
variables named A to E with the dimensions of the carriers, and that these are parameterized and bound
to their ontology terms. A factorized file declares one tensor for each modality and each factor under
other names, so those fields do not apply to it. FEP_Formal has a conformance predicate for factorized
documents in which every likelihood is declared with every state factor in one order, every transition
tensor has an action axis, every factor has a habit and the preference vectors are laws. The files here do
not have that form, since a likelihood may read some of the factors and an action axis and a habit are
optional. This paper states a predicate for the description of a bound file in its own Lean library, with
FEP_Formal’s document type and lookups: the document is well formed, it declares each likelihood,
transition tensor, prior and recorded habit with the dimensions that the description of its binding gives
and parameterizes them, and the tensors are laws. It is Lean-checked that the tensors of a conforming
document are a model of the stochastic theory and that their joint payload meets the three payload
fields above. It is also Lean-checked that, under extra hypotheses that supply FEP_Formal’s missing
shape — one order every likelihood reads, an action axis on every transition, a habit for every factor,
and a declared, parameterized, lawful preference vector for every modality — a document meeting the
predicate here meets FEP_Formal’s predicate for the cast tensors; the converse is not proved, since the
predicate here asks strictly less. The predicate requires every named likelihood, transition, prior and
recorded habit tensor to carry a non-empty ontology annotation without fixing term names (leaving
preferences unconstrained). Both multi_agent_coordination.md and tmaze_epistemic.md (whose
likelihood A_rew reads two state factors) are proved to conform in Lean via a decidable Binds certificate
(Section 10); no other document is. For each file the package reports whether the document is well
formed, a Python mirror of FEP_Formal’s own WellFormed predicate, whether each tensor is declared
with the dimensions its binding gives, whether a declared tensor is given a value, and whether the
tensors are laws; the remaining conditions hold by the way a description is built from a binding: of the
18 tensors that the predicate names in these files, 18 are parameterized and 18 are declared with the
expected dimensions, 2 of the 3 files are well formed, and the conditions hold for 2 of the 3 files. The
declarations that differ are: none. The preference field is not reported because the stochastic theory
leaves preferences free. Each likelihood of these files with a prior for every state factor it reads is also
inverted over the rationals (Section 7.5): for each outcome the package divides the joint masses by the
evidence and sums the result over the other factors to get each marginal. Of the 20 pairs of a likelihood
and an outcome, 15 have evidence that is not zero, and in each of those the posterior values satisfy the
translated formula, are non-negative and sum to one, and every marginal value satisfies the translated
formula of its marginal, in which the masses are summed before the division is cleared. The other 5
are outcomes that the priors of a file give probability zero, for which the posterior is not defined. Over
the rationals this zero-evidence case splits in theory into one where single-valuedness fails because
every state has zero mass and one where it holds vacuously because some state does not, the latter only
possible when a mass is negative; in all 5 undefined cases here, 5 fall in the first, expected case and
none in the second, so the files are lawful on this count as well. The rest of the comparison with GNN’s
canonical builder reads the single-factor layout only (Section 12.2).
9.4
Tying and structural hypotheses
The source paper obtains sparse and convolutional networks from dense ones by fixing and tying
weights [Pugh et al., 2026, Theorem 4.14]. The same step applies to tensors.
Definition 13 (Tied and fixed architecture). Let 𝕋be a theory extending 𝕋arch. A tie adds the sequent
36

## Page 38

⊤⊢𝑃(⃗𝑐) = 𝑃′(⃗𝑐′) for two tensor entries. A fix adds ⊤⊢𝑃(⃗𝑐) = 𝑐𝑟for an entry and an element 𝑟of
the arithmetic. The dimension of a theory built from 𝕋arch by ties and fixes is the number of classes of
entries, under the equivalence the ties generate, that contain no fixed entry.
Proposition 5 (Models of a tied architecture). Let 𝔸be a finite arithmetic with 𝑛elements, and let 𝕋
be built from 𝕋arch by ties and fixes, with no class fixed to two different elements. Then 𝕋has exactly
𝑛𝑑models over 𝔸, where 𝑑is its dimension.
Proof. A model over 𝔸is an assignment of elements to entries. The tie sequents hold exactly when the
assignment is constant on each class, and the fix sequents hold exactly when each fixed class takes its
fixed value. The assignments that do both are the choices of one element for each unfixed class. □
Table 11 and Figure 14 check Proposition 5 by enumeration for one shape under four structural hy-
potheses. An action-independent transition tensor ties 𝐵(𝑠′, 𝑠, 𝑢) across actions. A symmetric one ties
𝐵(𝑠′, 𝑠, 𝑢) with 𝐵(𝑠, 𝑠′, 𝑢). A diagonal likelihood fixes the off-diagonal entries of 𝐴to zero.
Table 11: Dimension and number of models of an architecture with two states, two outcomes and two
actions and tensors 𝐴and 𝐵, under structural hypotheses. Each model count is found by listing every
assignment.
Hypothesis
Dimension
Models over the integers modulo two
architecture
12
4096
action-independent B
8
256
symmetric B
10
1024
both
7
128
diagonal A
10
1024
Figure 14: Dimension of the architecture of Table 11 before and after each structural hypothesis, with
the number of models found by enumeration.
A structural hypothesis need not be an equation. That every column of the transition tensor is a point
mass is the coherent sequent
⊤⊢𝑠,𝑢⋁
𝑖
(𝐵(𝑠𝑖, 𝑠, 𝑢) = 1 ∧⋀
𝑗≠𝑖
𝐵(𝑠𝑗, 𝑠, 𝑢) = 0),
(11)
37

![page38_img1.png](images/page38_img1.png)

## Page 39

a finite disjunction of finite conjunctions. It says that the dynamics are deterministic. Among the reposi-
tory models, read in the order the stochastic theory accepts, the models that satisfy it number 3 (Active
Inference POMDP Agent, POMDP GridWorld 3x3 and Precision-Weighted Active Inference Agent),
and the models whose transition tensor does not depend on the action number 1 (Multi Armed Bandit
Agent).
9.5
Ties and fixes in a GNN file
GNN has no notation for a tie or a fix. This package adds one as a section of the file, headed Tying, with
one declaration per line. The line B[0,0,0] = B[0,0,1] ties two entries. A line that ends in a decimal
fixes the entries it names to that value. A line that starts with two hash signs is a heading in GNN and
would end the section, so a comment takes one hash sign and a file whose section is cut short by such a
line is refused. The line point B adds the sequent (11) for a tensor. Entries are named by indices that
count from zero, in the axis order of the shape. The pinned GNN package parses and validates a file
that has the section, keeps its text and gives it no meaning, so the section is an extension of this package
and not a part of GNN.
A GNN file names no arithmetic. The declarations are therefore kept as written until a theory is built,
and each numeral is then read as the chosen arithmetic reads a tensor entry. A numeral that the arith-
metic does not contain is refused, as is one with more digits than a double reads back, since a tensor
entry reaches the arithmetic as a double. A cell outside its tensor is refused, and so are two declarations
that fix one class of entries to different values.
The reader and the writer are inverse on what a declaration can say. Writing the ties, fixes and point
sequents of a theory gives one line for each class of tied or fixed entries. Reading those lines gives a
theory with the same classes, the same fixed values and the same point sequents.
The file tied_transition.md is an example authored in this repository. It has 14 tensor entries and
5 declaration lines, and the number of those lines that end in a value is 1. The declared theory has
dimension 8. The file’s tensors satisfy its declarations over the rationals, over exact floating point and
over the grid with halves. Over the integers modulo two the declared theory has 256 models, found by
listing every assignment, as Proposition 5 requires. Written back by the exporter, the file passes GNN’s
validation and reads back with the same tensors and the same declarations. These are instance checks
on one file and on the hypotheses of Table 11.
10
The bridge to FEP_Formal
FEP_Formal formalizes finite probability, Active Inference and their GNN denotation in Lean against
Mathlib [Friedman, 2026b, The mathlib Community, 2020]. This project depends on its Python distri-
bution at the pinned revision df800b541483, which ships the Lean sources as package data. The bridge
reads those sources. It does not compile them, so every Lean statement cited here has the status Lean-
checked upstream: it is a declaration of FEP_Formal at that revision, and its verification is FEP_Formal’s
own.
10.1
What each side provides
The two projects formalize adjacent layers and overlap in one place.
FEP_Formal provides finite laws and finite kernels as structures with non-negativity and unit-sum
fields, kernel composition with identity and associativity, a category of finite kernels with a functor to
types that sends a kernel to its action on laws, a generative model structure with the five fields 𝐷, 𝐵, 𝐴,
38

## Page 40

𝐶and 𝐸, variational and expected free energy with their bounds and decompositions, and a decidable
well-formedness predicate on GNN documents with a denotation into the generative model structure.
This project provides the layer that FEP_Formal does not have: signatures, coherent theories, their set-
valued models, interpretations and reducts, schemas as theories, hard coding, and the three theories
of Definition 10. FEP_Formal imports no model theory and no coherent or regular category theory
from Mathlib, so it has no object for these constructions to be compared with. The Lean library of this
repository states them (Section 11) and requires FEP_Formal’s Lean package at the pinned revision, so
the two are joined where they overlap.
The overlap is the passage from a GNN file to a generative model. In Lean, the denotation takes a doc-
ument, a table of numbers and a proof of conformance, and returns a generative model. Conformance
requires the document to be well formed, the tensors to be declared with the right dimensions and
bound to the right ontology terms, and the numbers to be stochastic. In this project, a GNN file with
its tensors is a model of the stochastic theory over the rationals exactly when its probability tensors are
non-negative with unit columns. The second condition is the stochasticity half of Lean’s conformance
predicate, stated as satisfaction of sequents instead of as fields of a structure. This correspondence is
a theorem of the Lean library in this repository. With the stochastic theory written as a many-sorted
coherent theory, a tensor assignment with rational entries is a model of it over the rationals exactly
when its entries, read into the reals, meet the likelihood, transition, initial-state and habit fields of the
payload half of DiscreteConforms (model_stochTheory_rat_iff_payload, with stochastic_iff_pa
yload for the law conditions alone). Every rational payload whose cast conforms is therefore a model
of the stochastic theory. The converse needs more than the stochastic theory gives: conformance also
asks that the document be well formed and bound to the ontology, and that the preference tensor be a
law.
10.2
The crosswalk
The package carries a crosswalk of 74 entries. Each entry names a Python object, a Lean declaration
with its file, the relation between them and a status. A test parses the Lean sources in the installed
FEP_Formal distribution and fails if any named declaration is absent or any Python path does not
resolve. The test is written against the whole table, so a renamed declaration upstream is caught
whichever entry it affects.
Table 12: Crosswalk entries by relation.
Relation
Entries
Meaning
corresponds
6
same subject at a different scope
instance-checks
15
tests check a Lean theorem on finite cases
mirrors
49
the Python object restates the Lean definition
no Lean counterpart
4
a construction of this package with nothing to compare against in Lean
39

## Page 41

Figure 15: Crosswalk entries by relation and by kind of Lean declaration. Definitions are mirrored,
theorems are instance-checked, and the coherent-logic layer has no Lean counterpart in FEP_Formal.
Of the entries, 70 point at Lean declarations and 4 are recorded as having no Lean counterpart. The
second group is the coherent-logic layer: the schema theory, hard coding, the coequalizer step and the
evaluation reduct. Recording them in the table keeps the gap in view.
The Python module that mirrors the Lean kernel layer uses exact rational arithmetic, and its tests check
the Lean-proved laws on finite cases: identity and associativity of composition, functoriality of predic-
tion, consistency of Bayesian inversion with the joint distribution, the bound of variational free energy
below by surprisal, and the decomposition of expected free energy into risk and ambiguity under full
support. These are instance checks of statements whose proofs are in Lean. They test that the Python
mirror computes what the Lean definitions say, on the cases tried.
10.3
Ontology bindings
Lean’s conformance predicate also fixes the ontology term bound to each tensor. The bridge reports,
for each GNN file, which of those bindings the file carries. For the POMDP agent the report is: A re-
quires LikelihoodMatrix and is bound to LikelihoodMatrix; B requires TransitionMatrix and is bound
to TransitionMatrix; C requires Preferences and is bound to LogPreferenceVector; D requires PriorOver-
HiddenStates and is bound to PriorOverHiddenStates; E requires Habit and is bound to Habit. A file
can therefore be a model of the stochastic theory in every tensor that the theory constrains and still fall
outside the domain of the Lean denotation, because its preference tensor is annotated on a different
scale. The preference tensor is the one tensor that Definition 10 leaves unconstrained, for the same
reason: GNN files use it for log preferences, and the Lean structure takes it to be a law.
40

![page41_img1.png](images/page41_img1.png)

## Page 42

11
The Lean library
The repository carries a Lean library that proves statements made above, each in the scope listed beside
it. It uses the toolchain leanprover/lean4:v4.36.0 and Mathlib at revision fc4f59e577fe, the same
pins as FEP_Formal, and depends on Mathlib and, for the two bridge files, on FEP_Formal’s Lean
package at the pinned revision [The mathlib Community, 2020, Friedman, 2026b]. It has 27 source files
and 9239 lines, contains no placeholder and declares no axiom, and an audit of 222 declarations reports
no dependency beyond the three standard axioms of Lean’s logic. A build receipt records the digest
of every source file, and the Python test suite fails if a file changes without a new receipt, if a mapped
declaration is renamed, or if a placeholder appears.
Table 13 maps each statement to its Lean declaration and gives the scope in which it is proved. Where
the scope is narrower than the statement in the text, the text’s proof and the instance checks carry the
rest.
Table 13: Statements of this paper proved in the repository’s Lean library.
Statement
Lean declaration
Scope proved
Proposition 3
CategoricalGnn.sum_predict_eq
_one
Any commutative semiring, finite index types, unit meaning
equality with one.
Proposition 3
CategoricalGnn.predict_isLaw
Ordered commutative semiring: a column-stochastic A and a law
D predict a law.
Section 7.6
CategoricalGnn.predict_push
Prediction through a transition and then a likelihood equals
prediction through the composite kernel.
Section 7.6
CategoricalGnn.IsKernel.comp
Composites of column-stochastic kernels are column-stochastic.
Section 7.6
CategoricalGnn.ManySorted.Gen
erative.isLaw_iff_isKernel_un
it
A law is exactly a column-stochastic kernel out of the one-point set:
the bijection, on a single state factor, between a law and a
morphism out of the terminal object of the category of finite sets
and rational stochastic matrices.
Section 7.6
CategoricalGnn.ManySorted.Gen
erative.model_stochTheory_iff
_stochastic
Over the rationals, one state factor: a model of the stochastic
theory is exactly a tuple of morphisms of the category of finite sets
and rational stochastic matrices (a likelihood, an action-indexed
family of transitions, an initial law and a habit), with no
reindexing of its data. The bijection on objects the correspondence
with the Markov category asks for; no CategoryTheory.Category
instance, no symmetric monoidal structure, no copy or discard
morphisms, and no statement that the reduct is a functor. The
factorized (multi-factor) version is not stated.
Section 7.6
CategoricalGnn.ManySorted.Gen
erative.reduct_p_eq_push
The evaluation reduct’s interpretation of the predicted outcome
values is the composite D ; A of the Markov category: the
push-forward of the initial law through the likelihood.
Section 7.6
CategoricalGnn.ManySorted.Gen
erative.predict_push_B
One-step prediction after an action: pushing the initial law
through the action’s transition slice and then through the
likelihood equals predicting through their composite kernel D ; (B
u) ; A.
Remark 3
CategoricalGnn.Grid.exists_st
ochastic_with_overflowing_pre
diction
The four-element grid with halves: a stochastic pair whose every
predicted value overflows.
Remark 3
CategoricalGnn.Grid.left_dist
rib_fails
Distributivity fails in the grid with halves, with an explicit witness.
Proposition 2
CategoricalGnn.Struct1.hardCo
ding_iff
One sort, one unary operation, one unary predicate.
Proposition 2
CategoricalGnn.lHardCoding_if
f
Any single-sorted first-order language in Mathlib’s sense.
Theorem 1
CategoricalGnn.Schema.instanc
eEquivModel
Schemas with no equations, on objects only: instances are the
many-sorted structures.
41

## Page 43

Statement
Lean declaration
Scope proved
Theorem 1
CategoricalGnn.Schema.instanc
eEquivModelWithEquations
Schemas with objects and arrows in Type 0, with a set of equations
between paths sharing a source and target: instances satisfying
every equation correspond to models of the many-sorted theory
those equations generate. Path equations only, not arbitrary
coherent sequents in several variables.
Theorem 1
CategoricalGnn.Schema.instHom
EquivHom
Schemas with objects and arrows in Type 0: homomorphisms of
instances (maps on every carrier making every arrow’s square
commute) correspond, as a bijection on hom-sets, to
homomorphisms of the corresponding many-sorted structures.
The ‘weaker and cheaper target’ the schema theorem’s morphism
half allows; no CategoryTheory.Equivalence of categories and no
free category on the schema modulo its equations.
Lemma 1
CategoricalGnn.satisfaction
Single-sorted languages and language maps that send symbols to
symbols.
Corollary 1
CategoricalGnn.hardCoding_cat
egorical
Single-sorted: two hard codings of one structure are related by
exactly one isomorphism fixing the constants.
Corollary 2
CategoricalGnn.exists_hardCod
ing_model_iff
Single-sorted: some hard coding models a theory exactly when the
coded structure does.
Corollary 3
CategoricalGnn.fiber_model_if
f
Single-sorted languages and symbol-to-symbol language maps.
Lemma 1
CategoricalGnn.ManySorted.Tra
nslation.satisfaction
Many-sorted coherent sequents; translations sending operations to
defined terms and predicates to formulas; set-valued models.
Lemma 1
CategoricalGnn.ManySorted.Tra
nslation.satisfaction_theory
The same, for a theory and its translation.
Proposition 2
CategoricalGnn.ManySorted.har
dCoding_iff
Many-sorted signatures: the four axiom families hold for constants
exactly when they are the components of an isomorphism.
Proposition 2
CategoricalGnn.ManySorted.mod
el_hardCodingTheory_iff
Many-sorted, every carrier finite: models of the hard coding
written as a coherent theory over the signature with constants.
Corollary 1
CategoricalGnn.ManySorted.har
dCodingTheory_categorical
Many-sorted, every carrier finite: the reducts of two models of the
hard coding are related by exactly one isomorphism preserving
the constants.
Corollary 2
CategoricalGnn.ManySorted.exi
sts_hardCoding_model_iff
Many-sorted coherent theories: some hard coding models a theory
exactly when the coded structure does.
Corollary 3
CategoricalGnn.ManySorted.Tra
nslation.fiber_model_iff
Many-sorted coherent theories and translations into defined terms.
Definition 10
CategoricalGnn.ManySorted.Gen
erative.model_stochTheory_iff
One state factor, one modality, one control factor; any arithmetic,
constants denoting themselves, unit sums folded from the left in
the order of a listing of each index set, which is a parameter of the
theory: models of the stochastic theory are the assignments whose
probability tensors are laws.
Corollary 2
CategoricalGnn.ManySorted.Gen
erative.model_fixTheory_iff
The same setting: an assignment models the fixed theory of an
assignment exactly when it is that assignment and it is stochastic.
Corollary 2
CategoricalGnn.ManySorted.Gen
erative.existsUnique_model_fi
xTheory
The same setting: the fixed theory of a stochastic assignment has
exactly one model over the arithmetic. This is the first statement of
the corollary.
Section 10
CategoricalGnn.stochastic_iff
_payload
Rational tensors read into the reals: the law conditions hold
exactly when the cast meets the likelihood, transition, initial-state
and habit payload fields of FEP_Formal’s DiscreteConforms.
Section 10
CategoricalGnn.ManySorted.Gen
erative.model_stochTheory_rat
_iff_payload
The stochastic theory as a coherent theory over the rationals: its
models are the payloads meeting those four fields.
Corollary 2
CategoricalGnn.ManySorted.mod
el_hardCodingTheory_union_iff
Many-sorted, every carrier finite: a structure models the hard
coding together with a theory over the signature with constants
exactly when its constants are a hard coding and the coded
structure, with constants denoting themselves, models the theory.
Corollary 2
CategoricalGnn.ManySorted.har
dCodingTheory_union_categoric
al
The same setting: any two models of the hard coding together
with a theory are related by exactly one isomorphism of structures
with constants.
42

## Page 44

Statement
Lean declaration
Scope proved
Definition 10
CategoricalGnn.ManySorted.Gen
erative.model_archHard_iff
One state factor, one modality, one control factor; finite index sets
and a finite arithmetic, hard coded: a structure on any carriers
models the architecture theory exactly when it is isomorphic to the
structure of a tensor assignment.
Definition 10
CategoricalGnn.ManySorted.Gen
erative.model_stochHard_iff
The same setting: the models of the stochastic theory on any
carriers are the structures isomorphic to the structure of an
assignment whose probability tensors are laws.
Corollary 2
CategoricalGnn.ManySorted.Gen
erative.model_fixHard_iff
The same setting: a structure on any carriers models the fixed
theory of an assignment exactly when the assignment is stochastic
and the structure is isomorphic to its structure.
Corollary 2
CategoricalGnn.ManySorted.Gen
erative.fixHard_categorical
The same setting: any two models of the fixed theory, on any
carriers, are related by exactly one isomorphism. This is the
second statement of the corollary.
Proposition 3
CategoricalGnn.ManySorted.Gen
erative.reduct_p
Any arithmetic, constants denoting themselves: the reduct along
the evaluation translation interprets the law symbol as the
predicted values computed with the left fold. This is the first
statement of the proposition.
Proposition 3
CategoricalGnn.ManySorted.Gen
erative.model_reduct_lawTheor
y_iff
Any arithmetic: the evaluation reduct models the law sequents
exactly when the predicted values are non-negative with a unit
total.
Proposition 3
CategoricalGnn.ManySorted.Gen
erative.model_evalTr_lawTheor
y
A commutative semiring with unit meaning equality with one,
zero non-negative and non-negative elements closed under sums
and products: every model of the stochastic theory over the stated
arithmetic satisfies the translated law sequents. Law sequents and
models only; not the hard-coding sequents of the law theory, not
homomorphisms.
Proposition 3
CategoricalGnn.ManySorted.Gen
erative.model_evalTr_lawTheor
y_of_model_stochHard
The same hypotheses with a finite semiring, hard coded: every
model of the stochastic theory on any carriers satisfies the
translated law sequents.
Remark 3
CategoricalGnn.ManySorted.Gen
erative.grid_model_stochTheor
y_reduct_not_model_lawTheory
The grid with halves: one model of the stochastic theory whose
evaluation reduct is not a model of the law sequents.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.model_stochTheory_iff
One layout: a family of state factors, each with a transition tensor
over a control sort, a prior and a habit operation that is constrained
only where a predicate says the factor has a habit, and a family of
modalities, each with preferences and a likelihood over a state of
every factor. Any arithmetic, constants denoting themselves:
models of the stochastic theory are the assignments whose
probability tensors are laws.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.existsUnique_model_fi
xTheory
The same setting: the fixed theory of a stochastic assignment has
exactly one model over the arithmetic.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.reduct_p
The same layout, any arithmetic: the reduct along the evaluation
translation of a modality interprets the law symbol as the predicted
values, with the product over factors and the sum over joint states
folded from the left in the order of two listings that are parameters.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.model_evalTr_lawTheor
y
The same layout with finitely many factors and finite state sets,
over a commutative semiring with unit meaning equality with one,
zero non-negative and non-negative elements closed under sums
and products: every model of the stochastic theory over the stated
arithmetic satisfies the translated law sequents of each modality.
Law sequents and models only.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.model_evalTr_lawTheor
y_of_model_stochHard
The same hypotheses with finite index sets and a finite semiring,
hard coded: every model of the factorized stochastic theory with
its hard coding, on any carriers, satisfies the translated law
sequents of each modality. Law sequents and models only; not the
hard-coding sequents of the theory of a law itself.
43

## Page 45

Statement
Lean declaration
Scope proved
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.model_stochTheory_lif
tA_iff
A tensor assignment whose likelihoods are given over part of the
state through projections that are onto: it is a model of the layout’s
stochastic theory exactly when each likelihood is a law for each
value of that part and the transitions, priors and present habits are
laws. The restriction to chosen factors is onto when every factor
has a state. About tensor assignments, not about the program that
binds a GNN file.
Proposition 3
CategoricalGnn.ManySorted.Tra
nslation.reductHom
Many-sorted structures and translations into defined terms: a
homomorphism of structures is a homomorphism of their reducts,
and identities and composites are preserved (reductHom_id,
reductHom_comp), so the reduct is a functor on structures. It
restricts to models of the source theory only for a translation that
sends its sequents to consequences of the target theory; for the
evaluation translation under the semiring hypothesis that is
model_evalTr_lawTheory.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.predict_liftA_restric
t
A commutative semiring, finitely many factors with finite state
sets, a likelihood given over some of the factors, every prior
summing to one: the layout’s prediction over all priors equals the
semiring sum over the states of those factors of the likelihood
entry times their priors alone. The right-hand side is a sum in the
semiring, not the package’s fold along a listing.
Proposition 3
CategoricalGnn.ManySorted.Gen
erative.evalTr_interpretation
One factor, finite index sets and a finite commutative semiring
with unit meaning equality with one, zero non-negative and
non-negative elements closed under sums and products: every
model of the hard-coded stochastic theory (the hard coding of the
index sets and the arithmetic together with the stochastic
sequents), on any carriers, satisfies the translation of every sequent
of the theory of a law, its hard-coding sequents
(model_evalTr_lawHard, any finite arithmetic) and its law
sequents. Models only; derivability of the translated sequents in a
proof calculus is not stated.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.model_stochHard_iff
The factorized layout for any families of factors and modalities,
with finite index sets and a finite arithmetic: the models of the
hard-coded stochastic theory, on any carriers, are the structures
isomorphic to the structure of a tensor assignment whose
likelihoods, transitions and priors are laws and whose habits are
laws for the factors a given predicate marks as having one, the
habit of any other factor being unconstrained.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.fixHard_categorical
The same setting: any two models of the hard-coded fixed theory
of a tensor assignment, on any carriers, are related by exactly one
isomorphism of structures with constants (model_fixHard_iff:
there are models exactly when the assignment is stochastic for that
predicate).
Definition 12
CategoricalGnn.ManySorted.Gen
erative.reduct_post
One factor, any arithmetic, constants denoting themselves: the
reduct of a tensor assignment along the inversion translation of an
outcome interprets the posterior predicate as the relation that a
value times the evidence equals the joint mass of the state, with the
evidence folded from the left in the order of a listing.
Proposition 4
CategoricalGnn.ManySorted.Gen
erative.inversion_iff
A finite commutative ring taken as an arithmetic, a finite state set,
any tensor assignment over the stated arithmetic: the evidence of
an outcome is a unit exactly when the relation the reduct gives the
posterior predicate relates every state to exactly one value and
some choice of values sums to one (isUnit_iff_posterior for the
relation alone; when the evidence is a unit the value is the joint
mass times its inverse, posterior_iff_of_isUnit). The conditions are
stated about the relation, with the sum a finite sum in the ring; the
sequents of the posterior theory are not written as syntax, and the
non-negativity sequent, which holds by hypothesis in the
manuscript, is not part of the statement.
44

## Page 46

Statement
Lean declaration
Scope proved
Proposition 4
CategoricalGnn.ManySorted.Gen
erative.inversion_field_iff
Any field taken as an arithmetic, a finite state set, any tensor
assignment over the stated arithmetic, with no finiteness of the
field: the evidence of an outcome is not zero exactly when the
relation the reduct gives the posterior predicate relates every state
to exactly one value and some choice of values sums to one
(ne_zero_iff_posterior and existsUnique_posterior_iff_ne_zero for
the relation alone). The value is then the joint mass divided by the
evidence (posterior_div), and over an ordered field non-negative
joint masses give non-negative values (posterior_nonneg). The
conditions are stated about the relation, not as sequents of the
posterior theory.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.joint_payload_of_isSt
ochastic_abd
Rational tensor assignments in the factorized layout with finitely
many factors and modalities and finite index sets, for any habit
predicate: if the assignment satisfies the law sequents,
FEP_Formal’s joint payload
(FEP.GnnFactorized.FactorizedPayload.joint) of the assignment
cast to the reals meets the likelihood, transition and initial-state
payload fields of FEP_Formal’s DiscreteConforms. That payload is
the cast of the products of the rational entries (toFactorized_joint).
With a habit for every factor the habit field holds too
(joint_payload_of_isStochastic, and
model_stochTheory_joint_payload from a model of the stochastic
theory). One direction only; the proofs apply FEP_Formal’s
theorems about its joint payload to the components; nothing about
the preference field or the document fields.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundDesc.model_paylo
ad_iff
A description of a bound file (the number and sizes of the state
factors, of the likelihoods’ outcome sorts and of the factors’
controls, which factors each likelihood reads, which factors have a
habit) in which every factor has a state, and any rational tensors in
its slots: read in the layout, with a likelihood over some factors
read through the restriction of a joint state, they are a model of the
stochastic theory exactly when each likelihood, transition and
prior is a law and each habit the file has is a law, preferences being
unconstrained. BoundExamples.lean holds the descriptions of the
three example files, written by the package from its binding and
compared by a test, with this statement at each. Starts from the
description: that the binding program produces it from the text of
a file is not stated, and the entries of the files are not in Lean.
Proposition 4
CategoricalGnn.ManySorted.Gen
erative.model_invTr_postTheor
y_iff
The four sequents of the theory of a posterior written as syntax
(single-valued, total, non-negative, and the unit sum with one
quantifier for each state in the order of a listing and the sum folded
from the left). A finite commutative ring in which every element is
non-negative, taken as an arithmetic, a finite state set, any tensor
assignment over the stated arithmetic: it satisfies the translations
of the four sequents under the inversion translation of an outcome
exactly when the evidence of that outcome is a unit. The
hard-coding sequents of the theory of a posterior are not included,
and the statement is not about arbitrary carriers.
Proposition 4
CategoricalGnn.ManySorted.Gen
erative.model_invTr_postTheor
y_field_iff
The same four sequents, over an ordered field taken as an
arithmetic with non-negativity the order, with no finiteness, for a
tensor assignment whose joint masses for the outcome are
non-negative: it satisfies the translations of the four sequents
exactly when the evidence is not zero. The rationals are an
instance.
45

## Page 47

Statement
Lean declaration
Scope proved
Proposition 4
CategoricalGnn.ManySorted.Gen
erative.model_invTr_posterior
_iff
One factor, finite index sets and a finite commutative ring in which
every element is non-negative, taken as an arithmetic. A structure
on any carriers that is isomorphic to the structure of a tensor
assignment, which is what a model of the hard-coded architecture
theory is, satisfies the translation under the inversion translation of
an outcome of every sequent of the theory of a posterior (its hard
coding of the states and the arithmetic, with no row for the
posterior predicate, and its four posterior sequents) exactly when
the evidence of that assignment is a unit. model_invTr_postHard:
the hard-coding part holds in every model of the hard-coded
architecture theory. Set-valued models; derivability is not stated.
Proposition 4
CategoricalGnn.ManySorted.Fac
torized.model_jointInvTr_post
Theory_iff
The four sequents of the theory of a posterior on joint states, for a
family of state factors, written as syntax (single-valued, total,
non-negative, and the unit sum with one quantifier for each joint
state in the order of a listing and the sum folded from the left). A
finite commutative ring in which every element is non-negative,
taken as an arithmetic, finite index sets, any tensor assignment
over the stated arithmetic: it satisfies the translations of the four
sequents under the joint inversion translation of an outcome
exactly when the evidence, summed over the joint states, is a unit.
model_jointInvTr_postTheory_field_iff gives the ordered-field
version, with no finiteness, exactly when the evidence is not zero;
the rationals are an instance
(categorical_gnn.inversion.rational_joint_posterior). The
hard-coding sequents are not included, and the statement is not
about arbitrary carriers.
Proposition 4
CategoricalGnn.ManySorted.Fac
torized.model_margInvTr_postT
heory_iff_evidence
The posterior marginal at one factor of a family, reusing the four
syntactic sequents of PosteriorTheory.lean directly for the
single-factor signature the marginal translation targets. A finite
commutative ring in which every element is non-negative, taken as
an arithmetic, finite index sets, any tensor assignment over the
stated arithmetic: it satisfies the translations of the four sequents
under the marginal inversion translation of an outcome at that
factor exactly when the evidence, summed over the joint states, is a
unit (model_margInvTr_postTheory_iff states the same with the
marginal total at the factor in place of the joint evidence;
sum_margMass_eq_evidence proves the two totals equal).
existsUnique_posterior_marginal_eq_sum_joint: when both the
marginal and the joint sequents are satisfied, the unique marginal
posterior value at a state equals the sum, over joint states agreeing
with it there, of the unique joint posterior values, matching
joint_report’s marginals_are_sums check. A marginal field version
is not stated.
46

## Page 48

Statement
Lean declaration
Scope proved
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundDesc.FactorizedC
onforms.model
A conformance predicate for the description of a bound file, stated
in this project with FEP_Formal’s document type and lookups and
distinct from FEP_Formal’s stricter
FEP.GnnFactorized.FactorizedConforms: the document is well
formed, declares each likelihood, transition tensor and prior and
each recorded habit with the dimensions a description gives, and
parameterizes them, and the rational tensors are lawful. A
conforming document’s tensors, read in the layout, are a model of
the stochastic theory, and FEP_Formal’s joint payload of the
tensors cast to the reals meets the likelihood, transition and
initial-state payload fields of DiscreteConforms
(FactorizedConforms.joint). Under extra hypotheses supplying
FEP_Formal’s missing shape, a conforming document meets
FEP_Formal’s own predicate too (FactorizedConforms.upstream,
below); the converse is not proved. The predicate requires every
tensor it names (A, B, D and any recorded E) to carry a non-empty
ActInfOntologyAnnotation entry (hasOntology), while leaving
preference tensors unconstrained. Both
multi_agent_coordination.md and tmaze_epistemic.md (whose
A_rew reads both s_loc and s_ctx) are proved to conform in
BoundConforms.lean, and factorized.conformance mirrors
declaration dims, parameterization, ontology coverage,
well-formedness and lawfulness in Python.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundDesc.FactorizedC
onforms.upstream
Under extra hypotheses on a conforming bound file’s description
— one order every likelihood reads, an action axis on every
transition, a habit for every factor, and a preference vector for
every modality that is declared, parameterized and a law — this
project’s FactorizedConforms for that file gives FEP_Formal’s own
FEP.GnnFactorized.FactorizedConforms for the tensors cast to the
reals, under the same tensor-to-document naming and the stated
factor order. The derivation reads the stochasticity of the cast
tensors off FactorizedConforms.model through
model_stochTheory_iff and discharges FEP_Formal’s declaration
and parameterization fields from the hypotheses and from
FactorizedConforms’ own fields. The converse (FEP_Formal’s
predicate giving this project’s, or either giving the extra
hypotheses) is not proved; no example file is claimed to satisfy the
extra hypotheses here.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundDesc.Binds.toCon
forms
A decidable BoundDesc.Binds document-to-description certificate
combined with WellFormed doc and t.Lawful yields
BoundDesc.FactorizedConforms.
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundConforms.tmazeEp
istemicConforms
Multi-factor conforming-document witness for
tmaze_epistemic.md (whose likelihood A_rew reads both s_loc
and s_ctx): its parsed GnnDocument literal is WellFormed by
decide, satisfies BoundDesc.Binds, and its exact rational tensors
satisfy BoundDesc.FactorizedConforms.
47

## Page 49

Statement
Lean declaration
Scope proved
Section 9.3
CategoricalGnn.ManySorted.Fac
torized.BoundConforms.multiAg
entCoordinationConforms
multi_agent_coordination.md, parsed into FEP_Formal’s own
GnnDocument AST by this project’s gnn_document.py
independently of the binding, is proved to meet
FactorizedConforms for a Naming and a Tensors this file builds:
every A, B and D tensor is a hand-written rational-valued Lean
function matched on the Fin.mk constructor of its tensor index
(plain Nat-literal patterns, since a numeral pattern or term at the
bound file’s own Fin nM/nF needs an OfNat instance that an
opaque field projection does not supply), proved lawful by
fin_cases and norm_num/simp. bound_conforms renders every
well-formed conforming file in models/factorized/ (both
multi_agent_coordination.md and multi-factor
tmaze_epistemic.md), discharging BoundDesc.Binds (including
ontology coverage) and WellFormed by decide. The document’s
WellFormed is decided, not assumed; C is left unconstrained and
no factor is given a habit, matching the two other example files.
Section 12.2
CategoricalGnn.ManySorted.mod
el_insert_eq_iff
Many-sorted coherent theories, set-valued models: a structure
models a theory together with the coequalizer sequent that
identifies two closed terms of one sort exactly when it models the
theory and the two terms have the same interpretation
(satisfied_eq_iff gives the one-sequent half this reduces to).
Set-models only, not the homomorphism half of the claim; the
terms are closed, matching impose_equation’s own restriction.
Section 12.2
CategoricalGnn.ManySorted.mod
el_union_translated_iff
Many-sorted coherent theories and translations of two signatures
into a common one, set-valued models: a structure for the
common signature models the union of the two translated theories
exactly when both of its reducts model them. Two applications of
fiber_model_iff; pushout_amalgams and
pushout_homomorphisms below construct the pushout signature
and amalgam bijections.
Section 12.2
CategoricalGnn.ManySorted.Sig
Extension.modelPushoutEquiv
Pushout of two signature extensions along a shared base signature
(disjoint union of the new sorts, operations and predicates),
set-valued models: structures for the pushout signature
correspond bijectively to amalgams of structures with equal
reducts to the shared signature (structurePushoutEquiv), and
models of the union of the two translated theories correspond
bijectively to amalgams of models (model_pushout_iff,
modelPushoutEquiv). Covers equal shared reducts directly, not
transport across an isomorphism of shared reducts.
Section 12.2
CategoricalGnn.ManySorted.Sig
Extension.homPushoutEquiv
Homomorphisms between structures for a pushout signature
correspond bijectively to pairs of homomorphisms on their left
and right reducts whose reducts to the shared signature agree.
Covers equal shared reducts directly, not transport across an
isomorphism of shared reducts.
Proposition 5
CategoricalGnn.TyingCounting.
card_isModel_eq
Cells and the carrier as abstract finite types, with ties and fixes as
arbitrary relations and no sequents of the architecture theory
beyond them: under Consistent (no two tie-identified cells fixed to
different values), the models (functions from cells to the carrier
respecting every tie and fix) correspond to functions from the free
tie-classes (those with no fixed cell) to the carrier, so there are
Fintype.card Carrier ^ Fintype.card FreeClasses of them. States the
counting fact behind tying.py’s own dimension; the Lean free-class
count is not related back to that function’s computation of it.
Section 12
CategoricalGnn.surprisal_le_r
ecognitionFreeEnergy
For a rational law D, a rational column-stochastic likelihood A
with non-zero evidence at outcome o, and a rational recognition
law Q, the outcome surprisal lower-bounds recognitionFreeEnergy
(FEP_Formal’s finiteKL plus surprisal, with Q, D, A cast to the
reals). Does not carry policies or preferences.
48

## Page 50

Statement
Lean declaration
Scope proved
Section 12
CategoricalGnn.recognitionFre
eEnergy_eq_surprisal_iff
At a rational law D and rational column-stochastic likelihood A
with non-zero evidence at outcome o, recognitionFreeEnergy
equals the surprisal lower bound exactly when Q cast to the reals
agrees everywhere with the posterior relation’s unique value
(posterior_div). Minimizing posterior-form variational free energy
over rational recognition laws is therefore equivalent to satisfying
the posterior relation.
Section 12
CategoricalGnn.ManySorted.Fac
torized.model_margInvTr_postT
heory_field_iff
Ordered-field marginal posterior theorem paralleling
model_jointInvTr_postTheory_field_iff: for a family of state factors
over an ordered field with non-negative joint masses, the
translated marginal posterior sequents at factor f0 hold exactly
when the joint evidence of the outcome is non-zero.
Section 12.2
CategoricalGnn.ManySorted.coe
qualizerHomEquiv
Homomorphism half of coequalizer presentations: a
homomorphism between models of T union {f = g} is canonically
equivalent to a homomorphism of them as models of T, witnessing
full inclusion of the coequalizer model subcategory.
Section 9
CategoricalGnn.ManySorted.Gen
erative.model_indexed_iff_cur
ry
Exogenous regime or phase currying: over Q, currying an
exogenous index k : K with u : U into the control sort K x U of the
single-factor stochastic theory gives a model iff A, every (k, u)
transition slice, D, and E are stochastic.
Section 9
CategoricalGnn.rollout_predic
t_isLaw
Multi-step non-stationary rollout: over any ordered commutative
semiring, pushing a law D through any finite schedule of
column-stochastic slices B k u (rollout_isLaw,
rollout_eq_push_rolloutKernel) and then through a
column-stochastic likelihood A yields an outcome law.
The grid arithmetic is defined twice, once in Python and once in Lean. A test reads the Lean definition
from its source and compares both operation tables with the Python arithmetic entry by entry, so the
Lean counterexample is about the arithmetic the enumerations use.
12
Discussion
12.1
What the logical presentation adds
A GNN file checked by a numerical library is accepted or rejected by code. Presented as a model of a
theory, the same file is checked against sequents, and each sequent is a statement that can be read, cited,
weakened or strengthened. The results of Section 8 are examples. The choice between exact and tolerant
normalization is a choice of predicate in the arithmetic. The choice of axis order for a transition tensor is
a choice between two structures, of which the stochastic theory accepts one. A truncated decimal prior
fails a named sequent with a named counterexample. None of these needs a new mechanism: they are
all satisfaction of a sequent in a structure.
The presentation also separates three things that a tensor library keeps together. The architecture theory
fixes the form of a model. The stochastic theory fixes what kind of object each tensor is. The fixed theory
fixes the numbers. Tying and fixing of entries, which the source paper uses for sparse and convolutional
networks, apply unchanged (Section 9.4): a transition tensor that does not depend on the action, or a
likelihood with a known zero pattern, is the architecture theory with equations added, and its number
of parameters is read off the equations.
12.2
Limits
The following are not done, and each is stated so that it is not read into the results.
49

## Page 51

Only parts of a syntactic category. The package builds presentations and decides satisfaction in set-
valued structures. For a schema whose category is finite it builds the term category of the schema the-
ory, which is the part of Syn(𝕋) on one-variable contexts and term-defined morphisms, and lists the
functors from it to finite sets. It also builds the objects given by conjunctions of equations in contexts of
several variables, with the morphisms that terms define, and their products and equalizers. For formu-
las with disjunctions and existential quantifiers it decides entailment in all set-valued models, writes
images and unions as formulas and compares them in models, but it does not build the objects and
morphisms of the syntactic category that such formulas give. That every provably functional formula
between the objects that are built is equivalent to one given by terms is Proposition 1 (Section 6.3),
proved for contexts of any number of variables and also checked over a bounded list of candidate for-
mulas between one-variable objects; it does not cover a formula between objects given by disjunctions or
existential quantifiers, for the reason given with the proposition. The universal properties are checked
against a listed family of objects, and each listed model is checked to preserve identities and compos-
ites on that family, while the functors out of this part are not listed. On bounded families of coherent
objects and provably functional coherent formulas over finite schema theories, coherent_category
.py also instance-checks relational composition, subobject distributive lattices, cover-monomorphism
image factorizations, pullback stability of covers and finite unions, and coherent functor and natural
isomorphism matching on small finite carriers. It never constructs the full syntactic category of an
arbitrary coherent theory; completeness, the equivalence (2) and Theorem 1 in general remain cited
theorems.
No two-dimensional colimits. Pushouts and coequalizers are computed on presentations. That the
presented coherent categories are the corresponding colimits is cited.
Bounded chase prover over schema theories and finite-semiring shapes. Whether an interpretation
preserves a sequent is tested semantically in the models examined, while Proposition 3 is proved by
hand for commutative semirings and Lean-checked in EvaluationTranslation.lean. A bounded
chase (chase.py) derives sequents by forward saturation, prioritizing contradictions and determinis-
tic arithmetic table and law rules ahead of value-branching rules, with an independent replay checker
(replay) that re-verifies every recorded step. It agrees with the semantic entailment decision on the
schema-theory formulas of Section 8.5’s coherent-formula check, and derives the evaluation-translated
law sequents from the hard-coded stochastic theory for a two-by-two shape over finite commutative
semirings (Z/2 and Z/3, within a caller-set bound on rounds and elements, and refutes the grid arith-
metic with overflow); past the bound it reports “not found,” never a refutation. Larger shapes and
non-finite arithmetics remain outside the bound.
Enumeration is not proof. The checks of Section 8.5 cover the stated finite cases. They would detect an
implementation that disagreed with the statements on those cases. They do not extend the statements.
Factorized models are read and written, and the analysis layers are single-factor. The three theo-
ries and the evaluation translation are built for any number of state factors, outcome modalities and
control factors, and GNN’s factorized examples are checked against them (Section 9.3). The results
ledger records them beside the single-factor models. Their predictions are checked against the Markov
mirror and a string diagram, and two enumeration checks list every model of a shape with two state
factors, one for the generative construction and one for inversion. Their one-step string diagrams are
checked against sums written out. Their joint payloads, computed as products of rational entries and
Lean-checked to be FEP_Formal’s joint payload of the cast assignment, meet the likelihood, transition
and initial-state payload fields of FEP_Formal’s conformance predicate when the factors are stochastic.
The converse fails, and the preference field and the document fields of that predicate are not covered. A
conformance predicate for the description of a bound file is stated in this paper’s Lean library (Factor
izedConforms.lean), including well-formedness, a decidable document-to-description binding certifi-
50

## Page 52

cate (BoundDesc.Binds), and non-empty ontology annotation coverage on named probability tensors,
discharged by decide in BoundConforms.lean for both multi_agent_coordination.md and multi-
factor tmaze_epistemic.md. FEP_Formal has a stricter predicate for factorized documents, in which
every likelihood reads every state factor and every factor has a habit; a document meeting the pred-
icate of this paper’s library is Lean-checked to meet FEP_Formal’s predicate under extra hypotheses
that supply its missing shape, but the converse is not proved, since the predicate here asks strictly less.
The other enumeration checks, the ontology and document conditions of the bridge to FEP_Formal
and the comparison with GNN’s canonical builder treat one state factor, one modality and at most
one control factor. Indexed transition families (B_regime and B_t) are read in full by indexed.py,
with exogenous currying and finite-horizon non-stationary rollout Lean-checked in IndexedTransit
ions.lean. In the authored work-lamp instance, exact column checking reports 0 defects across its
scheduled power modes. In the warming-sensor counterexample it reports 1 defect: the affected col-
umn has mass 7/8. Tractable algebraic slices for static two-level hierarchical pushout presentations
(hierarchical.py) and parameter-level exact rational linear-Gaussian algebra (continuous.py) are
instance-checked; multi-timescale filtering, aﬀine belief-to-preference maps, Gaussian densities and
continuous-time semigroups remain outside the present theories.
Inversion is a relation, and variational inference is absent.
The evaluation reduct is prediction.
Bayesian inversion is presented as a translation that sends a posterior relation to Bayes’ rule with the
division cleared (Definition 12). Its translated sequents hold in a model over a suitable finite ring only
when the evidence of that model is invertible. The statement is instance-checked over two small finite
rings and Lean-checked for the four posterior sequents and their translations, over finite commutative
rings, where it includes the hard coding and holds on any carriers, and, with non-negative joint masses,
over ordered fields, where it is about tensor assignments over the stated arithmetic. Over the rationals
the package computes the posterior by division when the evidence is not zero; when it is, it classifies
the zero-evidence case by hand from the joint masses, since it cannot enumerate the ring to reuse the
finite check, finding that single-valuedness of the translated relation always fails because every state
has zero mass, and never holds vacuously, the latter only possible with a negative mass. For several
state factors the posterior on joint states and its marginals are translated and checked in the same way,
and the Lean statement about translated sequents covers a family of state factors directly (both over
finite commutative rings and over ordered fields), with the posterior marginal of one factor as a second
translation and a compatibility theorem relating the two. Variational inference needs logarithms and
an order, so variational free energy is not a term of the present signature and is not a reduct along a
translation into it. At the rational overlap with non-zero evidence, VariationalBridge.lean proves
that posterior-form variational free energy is lower-bounded by surprisal and attains that bound
exactly when the recognition law agrees everywhere with the posterior relation’s unique value, while
expected free energy over policies and preferences stays in FEP_Formal’s real-valued kernel layer.
What the Lean library leaves to the text. The library proves Lemma 1, Proposition 2, Corollary 1,
Corollary 3 and Corollary 2, and the model-level part of Proposition 3, which is the law sequents and,
for a finite semiring, the hard-coding sequents of the theory of a law, for many-sorted coherent theories
and their set-valued models, states the theories of Definition 10 as syntactic objects with each unit sum
folded from the left in the order of a listing, determines their models over a fixed arithmetic and, for a
finite arithmetic with its hard coding, on arbitrary carriers, and proves that the models of the stochastic
theory over the rationals are the payloads meeting the stochasticity fields of FEP_Formal’s conformance
predicate (Section 10). It determines the models of the stochastic and fixed theories for families of state
factors and modalities, over a fixed arithmetic and, for a finite arithmetic with its hard coding, on arbi-
trary carriers, with the evaluation translation of each modality over a fixed arithmetic and, for a finite
semiring and its hard coding, on arbitrary carriers for the law sequents, in one layout, and shows how
a tensor assignment in the shape of a file is a model of that layout. Four boundaries remain outside it.
51

## Page 53

Schema.lean proves both the path-equation object equivalence and the hom-set bijection for schemas in
Type, without a packaged CategoryTheory.Equivalence, and ManySorted.lean proves both signature-
extension pushout amalgams and coequalizer homomorphisms for equal shared reducts rather than
transport across isomorphisms. BoundConforms.lean checks decidable BoundDesc.Binds certificates
directly on the parsed documents of two factorized files, while the Python binding program itself is not
verified in Lean. For a factorized model it reaches FEP_Formal through the joint payload and, under
extra hypotheses on the document’s shape, through FEP_Formal’s own document-level predicate, in
both cases only in one direction. And it treats set-valued models throughout, so syntactic categories,
coherent functors and the completeness theorem stay cited.
The open question of the source. The source paper notes that the natural isomorphisms of coherent
functors may be the wrong two-cells for realizing learning as a Kan extension [Pugh et al., 2026, 2025].
Generative models sharpen the question, because their fibers carry a natural order by free energy. This
paper does not address it.
12.3
Conclusion
Generative models written in GNN are models of coherent theories. The connection graph is a schema,
the tensors are operations into a hard-coded arithmetic, stochasticity is a pair of coherent sequents for
each kernel, and prediction is a reduct. Stating the model class this way makes its assumptions in-
spectable one sequent at a time, and on real files it distinguishes exact from approximate normalization
and one axis order from another. The construction is implemented, tested and tied by name to the Lean
formalization of the same objects.
13
Software and reproducibility
The package categorical_gnn is a standalone Python distribution. It parses GNN files with the Gener-
alized Notation Notation package at revision 5f1c4bff16f1 and reads Lean sources from FEP_Formal
2.2.0 at revision df800b541483. Both are pinned by commit in the lock file. This manuscript is rendered
by the docxology template pipeline at a pinned revision [Friedman, 2026c].
Table 14: Modules of the package.
Module
Contents
logic
signatures, coherent formulas, sequents, theories, fragment classification
structures
set-valued structures, validity, homomorphisms, exhaustive enumeration
category, schema
presented categories, instances, natural transformations, schema theories
hardcode
the hard-coding presentation of Proposition 2
morphisms
interpretations, reducts, pushouts and coequalizers of presentations
arithmetic
floating point, decimal rationals, grid and modular arithmetics
generative
the theories of Definition 10 and the evaluation interpretation
gnn_io, gnn_document, gnn_export,
gnn_canonical
reading GNN files, independent AST parsing and WellFormed mirroring,
writing GNN files, and comparing with GNN’s canonical reading
tying, gnn_tying, pretty
ties, fixes and structural hypotheses, their notation in GNN files, and
printing of sequents and theories
factorized, indexed, hierarchical,
continuous
multi-factor models, indexed transition families (B_regime, B_t), static
two-level hierarchical pushouts, and exact rational linear-Gaussian algebra
syntactic, cartesian, coherent, coherent_
category, chase, inversion
the term category of a schema theory; its objects given by equations, with
products and equalizers; entailment between coherent formulas and the
bounded coherent syntactic category; Bayesian inversion as a translation
composition
source-bound likelihood chains, ordered interface labels, and direct and
staged exact predictions
markov, fep_formal_bridge
the exact mirror of the Lean kernel layer and the crosswalk
lean_library
the statement map for the Lean library and the checks on its record
52

## Page 54

Module
Contents
diagrams, figures, plots
string diagrams, schema graphs and the figures of this paper
analysis, findings, ledger, build,
attestation
the results ledger, combined findings, the manuscript variables and local
qualification attestation
The test suite has 1655 tests and uses no mocks: every test computes on real structures and on the
repository’s GNN files. It includes property-based tests of the satisfaction condition for interpretations
and of the hard-coding, pushout and coequalizer statements on random small signatures.
Every number in this manuscript is a variable resolved from the ledger at build time. A scan gate fails
the build if a numeral is typed into the prose. To regenerate the ledger, figures and manuscript from a
clean checkout:
uv sync --locked
uv run --locked pytest
uv run --locked categorical-gnn check
uv run --locked categorical-gnn compose-likelihoods
docs/examples/likelihood-chain.json
uv run --locked categorical-gnn check --slow
uv run --locked python scripts/build.py --output output/build
The composition command reproduces Section 8.4. Its result appears under routed_composition in
the full ledger with both exact predictions, the output labels, the full manifest and model digests, and
the upstream prediction theorem revision. The directional_fisher entry records the chosen prior
direction, stage slopes, scores, information and losses.
The last command needs a prepared checkout of the template at the pinned revision, named by the
environment variable TEMPLATE_ROOT. The repository README gives the commands to prepare it. The
build writes the ledger, the manuscript variables, the figures, the PDF and HTML editions and a render
report with the digest of every input. The --slow flag reruns and commits the package’s opt-in slow tier
of enumeration checks; the build refuses to proceed if the committed result is missing or stale against
the inversion module’s current source.
13.1
Availability
The package, the models, the Lean library and the sources of this paper are in the public repository. Its
tagged releases are archived on Zenodo [Friedman, 2026a]. The repository, including this text and its
figures, is available under the Apache License. The notices file names the source and the license of the
upstream example models. The public history of FEP_Formal was rewritten after this pin was set. The
commit f46e57790cb2 on its current main branch has the same Git tree as the pinned revision, so the
source files are identical.
13.2
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search,
figures and writing. This is a preprint. The computational checks do not constitute independent peer
review.
53

## Page 55

References
J. Baez and M. Stay. Physics, topology, logic and computation: A Rosetta stone. In New Structures for
Physics, Lecture Notes in Physics, pages 95–172. Springer, Berlin, Heidelberg, 2010. doi: 10.1007/978-
3-642-12821-9_2.
Kenta Cho and Bart Jacobs. Disintegration and Bayesian inversion via string diagrams. Mathematical
Structures in Computer Science, 29(7):938–971, 2019. doi: 10.1017/S0960129518000488.
Lancelot Da Costa, Thomas Parr, Noor Sajid, Sebastijan Veselic, Victorita Neacsu, and Karl Friston. Ac-
tive inference on discrete state-spaces: A synthesis. Journal of Mathematical Psychology, 99:102447, 2020.
doi: 10.1016/j.jmp.2020.102447.
Giovanni de Felice, Alexis Toumi, and Bob Coecke. DisCoPy: Monoidal categories in Python. Electronic
Proceedings in Theoretical Computer Science, 333:183–197, 2021. doi: 10.4204/EPTCS.333.13.
Daniel Ari Friedman. Categorical GNN: generative models in Generalized Notation Notation as models
of coherent theories, 2026a. Zenodo. All versions. doi:10.5281/zenodo.25308159.
Daniel Ari Friedman.
Towards Lean 4 formalization of the free energy principle: AI-driven the-
orem sketching and verification for active inference and Bayesian mechanics, 2026b.
Zenodo.
doi:10.5281/zenodo.23607007.
Daniel Ari Friedman. A template/ approach to reproducible generative research: Architecture and
ergonomics from configuration through publication, 2026c. Zenodo. doi:10.5281/zenodo.19139090.
Tobias Fritz. A synthetic approach to Markov kernels, conditional independence and theorems on
suﬀicient statistics. Advances in Mathematics, 370:107239, 2020. doi: 10.1016/j.aim.2020.107239.
Bruno Gavranović, Paul Lessard, Andrew Dudzik, Tamara von Glehn, João G. M. Araújo, and Petar
Veličković.
Position: Categorical deep learning is an algebraic theory of all architectures, 2024.
arXiv:2402.15332.
Joseph A. Goguen and Rod M. Burstall. Institutions: abstract model theory for specification and pro-
gramming. Journal of the ACM, 39(1):95–146, 1992. doi: 10.1145/147508.147524.
David Goldberg. What every computer scientist should know about floating-point arithmetic. ACM
Computing Surveys, 23(1):5–48, 1991. doi: 10.1145/103162.103163.
Niles Johnson and Donald Yau. 2-Dimensional Categories. Oxford University Press, 2021. doi: 10.1093/
oso/9780198871378.001.0001.
Peter T. Johnstone. Sketches of an Elephant: A Topos Theory Compendium. Oxford University Press, 2002.
doi: 10.1093/oso/9780198515982.001.0001.
Kristóf Kanalas. The (2,1)-category of small coherent categories, 2021. arXiv:2104.13239.
Saunders Mac Lane and Ieke Moerdijk. Sheaves in Geometry and Logic: A First Introduction to Topos Theory.
Universitext. Springer, New York, 1994. doi: 10.1007/978-1-4612-0927-0.
Michael Makkai and Gonzalo E. Reyes. First Order Categorical Logic: Model-Theoretical Methods in the
Theory of Topoi and Related Categories. Lecture Notes in Mathematics. Springer, Berlin, Heidelberg,
1977. doi: 10.1007/BFb0066201.
Thomas Parr, Giovanni Pezzulo, and Karl J. Friston. Active Inference: The Free Energy Principle in Mind,
Brain, and Behavior. The MIT Press, 2022. doi: 10.7551/mitpress/12441.001.0001.
54

## Page 56

Andrew M. Pitts. Categorical logic. In Handbook of Logic in Computer Science: Volume 5. Algebraic and
Logical Structures. Oxford University Press, 2001. doi: 10.1093/oso/9780198537816.003.0005.
Matthew Pugh, Jo Grundy, Corina Cirstea, and Nick Harris.
Learning is a Kan extension, 2025.
arXiv:2502.13810.
Matthew Pugh, Jo Grundy, Corina Cirstea, and Nick Harris. Presenting neural networks via coherent
functors, 2026. arXiv:2604.15100.
Dan Shiebler, Bruno Gavranović, and Paul Wilson.
Category theory in machine learning, 2021.
arXiv:2106.07032.
Jakub Smékal and Daniel Ari Friedman. Generalized Notation Notation for Active Inference models,
2023. Zenodo. doi:10.5281/zenodo.7803328.
Ryan Smith, Karl J. Friston, and Christopher J. Whyte. A step-by-step tutorial on active inference and
its application to empirical data. Journal of Mathematical Psychology, 107:102632, 2022. doi: 10.1016/j.
jmp.2021.102632.
Toby St Clere Smithe. Mathematical foundations for a compositional account of the Bayesian brain,
2022. arXiv:2212.12538.
David I. Spivak. Functorial data migration. Information and Computation, 217:31–51, 2012. doi: 10.1016/
j.ic.2012.05.001.
The mathlib Community. The Lean mathematical library. In Proceedings of the 9th ACM SIGPLAN
International Conference on Certified Programs and Proofs, pages 367–381. ACM, 2020. doi: 10.1145/3372
885.3373824.
55


---
*Extraction method: pymupdf*
