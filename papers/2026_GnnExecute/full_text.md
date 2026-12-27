# Full Text: Verifying native categorical inference across Generalized Notation Notation model boundaries

> Extracted from `gnn-execute-paper-2026.12.26.pdf`

> 6 figures extracted to `images/`

---

## Page 1

Verifying native categorical inference across
Generalized Notation Notation model
boundaries
Daniel Ari Friedman
Active Inference Institute
ORCID: 0000-0001-6232-9096
DOI: 10.5281/zenodo.25662378

![page1_img1.png](images/page1_img1.png)

## Page 2

1
Likelihood orientation
Figure 1: Three possible readings occupy the rows of a two-state likelihood. Each column is normalized.

![page2_img1.png](images/page2_img1.png)

## Page 3

2
From filtering to prediction
Figure 2: After reading zero, transition slices predict state zero with probabilities eleven fifteenths and eleven
thirtieths.
2

![page3_img1.png](images/page3_img1.png)

## Page 4

3
A common second reading
Figure 3: Reading two favors state one in both branches. The probability of state zero remains higher under control
zero.
3

![page4_img1.png](images/page4_img1.png)

## Page 5

4
Native engine agreement
Figure 4: Ten measurements pass. Each engine also has a recorded refusal for the unsupported factorized model.
4

![page5_img1.png](images/page5_img1.png)

## Page 6

Contents
1
Likelihood orientation
1
2
From filtering to prediction
2
3
A common second reading
3
4
Native engine agreement
4
5
Abstract
6
6
A one-observation experiment for model execution
6
7
Source binding, admitted model class and rational reference
6
8
Independent engine calls and receipt qualification
7
9
Agreement on noisy, fully observable and asymmetric observation models
7
10 Interpretation, threats to validity and wider model classes
8
10.1 When do the controls agree? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
9
11 Reproducing the comparisons
9
12 Conclusion
10
13 Availability
10
13.1 Authorship and AI assistance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5

## Page 7

5
Abstract
A single categorical observation is enough to test whether an execution adapter preserves a model’s likelihood
orientation and prior. We describe a Linux runner that accepts a Generalized Notation Notation model record,
checks its link to the source and dispatches the admitted numeric problem to a native inference library.
An
independent rational calculation supplies the expected posterior. The experiments use a noisy two-state model
and a fully observable four-state model drawn from a versioned catalog. A rectangular, asymmetric model tests
orientation and handling of a nonuniform prior. Both native engines matched all three reference posteriors within
the declared absolute tolerance of 10−8. The two-factor model was refused at admission. Each receipt ties the
operation, inputs, worker implementation and reported environment to an inspectable numerical result. A second
experiment fixes two readings and varies the intervening action. The resulting probabilities of state zero are 11/39
and 11/144. Both engines recover both histories. These experiments test filtering with a supplied action. They
leave policy selection and large-model performance open.
6
A one-observation experiment for model execution
A model specification describes probability distributions and conditional dependencies. Executing that specification
adds choices about array orientation, observation encoding, precision and backend algorithms. A parser can validate
dimension declarations while an execution adapter still supplies a transposed square array or interprets an outcome
index as a state. Success at process exit does little to expose such errors.
Generalized Notation Notation provides a structured description of active inference models and a pipeline for parsing
and extracting their parameters [Smékal and Friedman, 2023, Friedman, 2026]. The portability question considered
here is narrow. Given an initial discrete state prior, one observation modality and the same likelihood, does a
backend return the categorical posterior implied by the source-bound record? This experiment fixes the operation
before introducing an engine. The observation update has an exact reference for arbitrary finite dimensions, and
does not require training, policy search or a simulation seed. That reference serves as the test oracle, the procedure
that separates correct from incorrect behavior and that is often missing in automated testing [Barr et al., 2015].
The runner places the scientific program outside its own environment.
PyMDP exposes state inference using
discrete generative models [Heins et al., 2022].
RxInfer expresses conditional dependencies in a factor graph
and computes beliefs by message passing [Bagaev et al., 2023]. In the one-step graph, sum–product propagation
passes the likelihood for the observed outcome to the state and combines it with the prior [Kschischang et al.,
2001]. Comparing the two implementations tests whether the adapter preserves this conditioning operation. The
measurements below concern particular package versions and specified inputs.
7
Source binding, admitted model class and rational reference
The catalog supplies two independently named byte sequences for each case. One is the Markdown model. The
other is the JSON record produced by the core extractor. The runner hashes each sequence, verifies the record’s
source digest and optionally checks that the pair occurs exactly once in the supplied catalog. A successful lookup
associates the operation with a model identifier and a core Git revision. These checks protect a caller using a
trusted catalog against accidental substitution and stale cached records.
For a hidden state 𝑠, an observed outcome 𝑜, initial prior 𝐷𝑠and matrix 𝐴𝑜,𝑠= 𝑃(𝑜∣𝑠), the reference posterior is
𝑞(𝑠∣𝑜) =
𝐴𝑜,𝑠𝐷𝑠
∑𝑗𝐴𝑜,𝑗𝐷𝑗
.
(1)
To evaluate eq. 1, the implementation converts each admitted binary float’s shortest decimal representation to a
rational number before multiplication and summation. Division uses rational arithmetic and converts the final
6

## Page 8

result to binary64 for comparison. This calculation gives the rational reference for those interpreted decimal values.
Values that were already rounded by the upstream JSON-to-float conversion inherit that rounding. Refusal checks
cover out-of-range indices, zero predictive mass, nonfinite probabilities, dimension mismatches and probability axes
that fail absolute normalization tolerance 10−9.
The test system uses a three-outcome, two-state asymmetric model alongside the catalog models. With a prior
of (0.25, 0.75) and an observation-zero likelihood row (0.6, 0.1), the posterior is (2/3, 1/3).
This probe detects
orientation and prior-handling mistakes that could go unnoticed for a square symmetric matrix. The local fixture
is written in GNN. The tagged v6.0.0 reader typechecks its declarations and exports the record consumed by the
test.
In the controlled extension we first filter reading zero, select one action 𝑢, and predict the next state with its
conditional transition probabilities. We then condition on reading two. For states 𝑥(previous) and 𝑦(next) the
second update is proportional to 𝐴2𝑦∑𝑥𝐵𝑦𝑥𝑢𝑞0(𝑥). The first posterior only conditions on the first reading. The
independent rational reference enumerates the latent paths, with the transition axes declared as next state, previous
state and action.
8
Independent engine calls and receipt qualification
The host admits a single discrete state factor and a single observation modality with explicit source parameters.
The PyMDP worker passes the full likelihood tensor, a one-hot observation, a single-factor dependency map and
the prior to its one-step exact inference method. JAX executes on CPU with 64-bit floating point. The Julia
implementation declares a categorical latent state, a DiscreteTransition observation factor parameterized by the
likelihood, and supplies the observation as one-hot evidence to RxInfer’s inference engine.
An admitted run passes when the returned native vector has the expected length, consists of finite probabilities,
sums to one within tolerance and differs from the rational reference by at most 10−8 in any component. The
threshold is the same for every admitted case. The deterministic acceptance threshold allows for rounding and
small numerical transformations in the two inference systems.
For each native result we record the worker’s content digest, model and record digests, engine versions, posterior
vector, reference vector and maximum absolute error. The serialized output digest binds the returned posterior to
the runtime metadata. The CLI distinguishes native agreement, input refusal, unavailability and execution failure.
An offline verifier repeats the arithmetic and digest checks.
An independent observer interested in execution
provenance can rerun the measured configuration and compare results.
9
Agreement on noisy, fully observable and asymmetric observation models
Both native engines passed all three comparisons on Linux at the declared absolute tolerance of 10−8. The PyMDP
worker reported PyMDP 1.0.5, JAX 0.12.1 and Python 3.14.10 on CPU. The Julia graph reported RxInfer 6.1.0
and Julia 1.13.2. The first two cases use the pinned core catalog. The asymmetric model is the local orientation
and prior-handling probe.
Model
Observation
Reference posterior
PyMDP error
RxInfer error
Noisy binary state
0
(4/5, 1/5)
2.78e-17
0
Fully observable state
2
(0, 0, 1, 0)
6.66e-16
1.2e-11
Rectangular likelihood
0
(2/3, 1/3)
1.11e-16
1.11e-16
For the noisy binary readout, PyMDP returned (0.8, 0.20000000000000004) and RxInfer returned (0.8, 0.2). For
the perfectly observed outcome, PyMDP assigned the identified state probability 0.9999999999999993. RxInfer
assigned it 0.999999999988 and assigned each of the other states approximately 4 × 10−12. The table reports the
7

## Page 9

largest absolute component difference from the rational reference. The figure uses the original probability scale, on
which these numerical differences are too small to resolve visually.
Figure 5: Initial posterior probabilities for every state in the two catalog measurements. Marker shape identifies
the rational reference, PyMDP or RxInfer. Vertical offsets separate overlapping probabilities. Horizontal position
encodes the inferred probability. State and observation numbering begins at zero.
The factorized catalog model contains two state factors and two observation modalities. Both backend requests
were refused by the same admission rule. Each refusal records the input digests and the reason for the decision.
The native worker starts only for an admitted case.
The controlled extension tested two actions with the same readings (zero followed by two). Both native engines
returned the first posterior (2/3, 1/3) within the stated tolerance. The second posterior was (11/39, 28/39) for
action zero and (11/144, 133/144) for action one. Across the four engine-action runs the maximum absolute error
was at most 1.12 × 10−16. PyMDP used native transition prediction and exact categorical updates. RxInfer passed
the first filtered posterior to a second graph with a transition and the second observation.
10
Interpretation, threats to validity and wider model classes
The two catalog cases isolate different properties. Perfectly observable outcomes should concentrate probability
on one state. The noisy binary case should preserve uncertainty even after conditioning. Passing both measures
input-to-output behavior under these selected likelihoods and priors. The controlled experiment adds a transition-
sensitive comparison. The two predictions for state zero are 11/15 and 11/30. After reading two, subtracting the
second posterior probability from the first gives 385/1872, or about 20.57 percentage points. The observations are
fixed, so this difference concerns conditional inference and carries no ranking of action value.
The reference and workers share admission and its interpretation of the record. A systematic extraction error
could agree across all three paths. The source digest identifies the original bytes. Checking the fidelity of the
extraction requires comparing the declared parameters and dependencies with the resulting record. The hand-
specified analytical expectations and the asymmetric probe provide an independent check on a portion of that risk.
Confidence for additional graph structures requires independently derived expectations and cases where an axis
swap would change the answer.
The refusal on the multi-factor record matters scientifically. Collapsing multiple latent factors into a flat vector
changes the mathematical model unless the joint distribution and all dependencies are derived explicitly. A factor-
ized adapter would need an explicit factor-to-modality map, a declared reference for the joint or marginal posterior
8

![page9_img1.png](images/page9_img1.png)

## Page 10

and separate agreement measurements. The controlled experiment exercises one explicitly indexed transition and
two readings. Its receipt identifies both filtered posteriors and the action between them. Multi-step outcomes,
smoothing, and policy selection require their own experiments.
10.1
When do the controls agree?
Vary the initial probability 𝑝of state zero. Reading zero gives 𝑞= 6𝑝/(1 + 5𝑝). The two predicted probabilities of
state zero are 𝑟0 = 0.4 + 0.5𝑞and 𝑟1 = 0.7 −0.5𝑞. Their difference vanishes exactly at 𝑞= 0.3, hence at 𝑝= 1/15.
For a subsequent likelihood row (𝑎, 𝑏) with positive entries, write ℎ(𝑟) = 𝑎𝑟/(𝑎𝑟+ 𝑏(1 −𝑟)). Subtraction gives the
exact contrast
ℎ(𝑟0) −ℎ(𝑟1) =
𝑎𝑏(𝑟0 −𝑟1)
[𝑎𝑟0 + 𝑏(1 −𝑟0)][𝑎𝑟1 + 𝑏(1 −𝑟1)].
(2)
Every row in this instrument is positive. The sign of the contrast in eq. 2 is therefore the same for all three possible
second readings, although their magnitudes differ. In particular, an agreement test run only at the crossing would
fail to distinguish the two actions. This derivation complements the fixed-prior engine measurements. The prior
sweep is an analytical check and introduces no additional runtime receipts.
11
Reproducing the comparisons
The repository’s native runtime guide describes Linux provisioning. Install the runner and check out the sibling
gnn-models catalog. Pass the data directory containing the unchanged catalog, source models and extracted records
to the replication script. Each invocation runs two supported cases, verifies their receipts offline and requires an
explicit refusal for the two-factor case.
Run these commands from the checkout root with gnn-execute importable by the chosen interpreter:
set
PYTHONPATH=src in a clean checkout (the block exports the absolute $PWD/src), or run the script with the Python
from a uv tool install environment. The script launches sys.executable -m gnn_execute for each case, so
the child uses the same interpreter.
export PYTHONPATH="$PWD/src"
data=../gnn-models/src/gnn_models/data
python examples/qualify.py "$data" --backend pymdp \
--runtime /path/to/pymdp/python --out results
python examples/qualify.py "$data" --backend rxinfer \
--runtime /path/to/julia --out results
The asymmetric probe is available without a catalog checkout. Run it against the upstream-generated record and
the original source.
gnn-execute run examples/asymmetric_observation.record.json \
--source examples/asymmetric_observation.gnn.md \
--backend pymdp --observation 0 \
--runtime /path/to/pymdp/python \
--receipt results/pymdp-asymmetric-observation.json
For the Julia measurement of the same probe, use --backend rxinfer, supply the Julia executable and select a
separate receipt path. The scientific Python and Julia installations may live outside the host environment. The
Julia manifest records all resolved package versions. The Python receipt identifies the Python, PyMDP and JAX
versions observed by the worker. The test suite includes an asymmetric native probe enabled by environment
variables and a fast host-only suite. Changing the scientific packages, source bytes or extraction version produces
a distinct qualification experiment.
9

## Page 11

The controlled study uses the checked source and record in the examples directory. To reproduce either backend,
use the controlled observation command from the project guide and select action zero or action one. The evidence
directory documents the four native receipts and the wheel hashes needed to verify the archived initial-observation
receipts.
The new PyMDP study retains the exact Linux CPU dependency closure and compares the installed files with the
corresponding oﬀicial wheel records. The native interpreter used Python 3.14.10. The Julia project and manifest
identify the RxInfer study environment.
The receipts name the core revisions that were current when they were recorded.
The public history of the
core repository was rewritten on 24 December 2026. Revision ea5132424026 is now f3645690ecc6, and revision
574a43ed2567 is now fe5f9cc0d717. Each pair has the same Git tree, so the source files are identical.
12
Conclusion
One observation, a rectangular likelihood and a nonuniform prior are enough to expose a transposed matrix or a
dropped prior. Both native engines reproduced the exact posterior for every admitted case, within the declared
tolerance. The two-factor model was refused, and the receipt gives the reason. The controlled case adds a test
of the transition axes, because the two actions lead to different posteriors after identical readings. The derivation
shows where such a test loses its power. At a prior of 1/15 the two actions agree. The same method can extend
to several factors, longer histories and policy selection, provided each new case starts from an expectation derived
independently of the engine.
13
Availability
The runner, the receipts and the figure sources are in the public repository. Version 2026.12.16 of the software is
archived on Zenodo [Active Inference Institute, 2026a], as is the catalog that supplies the reference models [Active
Inference Institute, 2026b]. The repository, including this text and its figures, is available under the Apache License
2.0.
13.1
Authorship and AI assistance
Daniel Ari Friedman is the named author. AI tools assisted with numerical checks, literature search, figures and
writing. This is a preprint. The computational checks do not constitute independent peer review.
10

## Page 12

References
Active Inference Institute. gnn-execute, version 2026.12.16, 2026a. URL https://doi.org/10.5281/zenodo.25308240.
Active Inference Institute. gnn-models, version 2026.12.16, 2026b. URL https://doi.org/10.5281/zenodo.25308245.
Dmitry Bagaev, Albert Podusenko, and Bert de Vries. RxInfer: A Julia package for reactive real-time Bayesian
inference. Journal of Open Source Software, 8(84):5161, 2023. doi: 10.21105/joss.05161.
Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, and Shin Yoo. The oracle problem in software
testing: A survey. IEEE Transactions on Software Engineering, 41(5):507–525, 2015. doi: 10.1109/TSE.2014.2
372785.
Daniel Ari Friedman. Generalized Notation Notation (GNN), 2026. URL https://doi.org/10.5281/zenodo.7803313.
Project DOI for all versions.
Conor Heins, Beren Millidge, Daphne Demekas, Brennan Klein, Karl Friston, Iain D. Couzin, and Alexander
Tschantz.
pymdp: A Python library for active inference in discrete state spaces.
Journal of Open Source
Software, 7(73):4098, 2022. doi: 10.21105/joss.04098.
Frank R. Kschischang, Brendan J. Frey, and Hans-Andrea Loeliger. Factor graphs and the sum-product algorithm.
IEEE Transactions on Information Theory, 47(2):498–519, 2001. doi: 10.1109/18.910572.
Jakub Smékal and Daniel Ari Friedman.
Generalized Notation Notation for Active Inference models.
Active
Inference Journal, 2023. doi: 10.5281/zenodo.7803328.
11


---
*Extraction method: pymupdf*
