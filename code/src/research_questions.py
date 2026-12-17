"""Reviewed answers and the stable routes used by the site, search and JSON-LD."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from docxology_tools.research_connections import normalized
from docxology_tools.software_project_pages import software_project_path

TITLE = "Research Questions and Answers | Daniel Ari Friedman"
DESCRIPTION = (
    "Explore Daniel Ari Friedman’s research on Active Inference, ants, cognitive security, "
    "William Blake and reproducibility. Follow each answer to its sources."
)

# Permanent fragment, display label and relevant reading route.
TOPICS = {
    "inference": ("Active Inference", "active-inference.html"),
    "ants": ("Ant behavior", "computational-entomology.html"),
    "biology": ("Genes and cells", "domain-biomedicine.html"),
    "evidence": ("Independent evidence", "reproducibility.html"),
    "models": ("Simulation studies", "domain-computational.html"),
    "security": ("Cognitive security", "cognitive-security.html"),
    "art": ("Blake and geometry", "blake-pathway.html"),
    "methods": ("Research practice", "cite-verify.html"),
    "learning": ("Talks and teaching", "videos.html"),
}


@dataclass(frozen=True)
class Question:
    topic: str
    slug: str
    title: str
    answer: str
    key: str
    terms: tuple[str, ...]
    repo: str = ""
    resources: tuple[tuple[str, str], ...] = ()

    @property
    def work(self) -> str:
        return f"works/{self.key}.html"

    @property
    def github(self) -> str:
        return f"https://github.com/{self.repo}" if self.repo else ""

    @property
    def project(self) -> str:
        return software_project_path(self.github) if self.repo else ""

    @property
    def href(self) -> str:
        return f"questions.html#{self.slug}"


QUESTIONS = (
    Question(
        "inference",
        "active-inference",
        "How can Active Inference explain an ant’s next move?",
        "An ant has incomplete information about where to find food. In an Active Inference model, it updates its expectations from sensory cues and acts to reach preferred outcomes or learn more. Active Inferants uses simulated foragers to study how those individual choices shape a colony’s behavior.",
        "Friedman2021ActiveInferantsActiveInference075",
        ("Active Inference", "Active Inferants", "computational entomology"),
        "ActiveInferenceInstitute/Active_InferAnts",
        resources=(
            ("Original simulation code", "https://github.com/alec-tschantz/ants"),
        ),
    ),
    Question(
        "inference",
        "gnn",
        "What does GNN mean in these papers?",
        "Here GNN stands for Generalized Notation Notation. It gives researchers a common way to describe a generative model, including its variables and their relationships. Two researchers can compare model specifications even when they use different software to run them.",
        "Friedman2023GeneralizedNotationNotationActive056",
        ("Generalized Notation Notation", "GNN", "generative models"),
        "ActiveInferenceInstitute/Generalized_Notation_Notation",
    ),
    Question(
        "inference",
        "free-energy-principle",
        "What does Lean verify in the Free Energy Principle project?",
        "A Lean proof checks that a conclusion follows from specified assumptions and definitions. In the formalization project, a separate review asks how closely each mathematical statement matches the intended scientific claim. Applying it to a particular organism still requires evidence about that organism.",
        "Friedman2026TowardsLean4Formalization113",
        ("Free Energy Principle", "FEP", "formal verification", "Lean 4"),
        "ActiveInferenceInstitute/fep_formal",
    ),
    Question(
        "inference",
        "ontology",
        "Why map Active Inference terms to a shared ontology?",
        "Different fields can use the same word for different ideas. The alignment study compares selected terms with concepts in the Suggested Upper Merged Ontology (SUMO). It records tentative matches, including cases where one concept is broader than the other.",
        "Friedman2024AligningActiveInferenceOntology029",
        ("ontology", "SUMO", "Active Inference Ontology"),
    ),
    Question(
        "ants",
        "hydration",
        "How does water loss affect foraging in red harvester ants?",
        "Foragers lose water while collecting seeds outside the nest. In a field experiment, hydrated ants made more trips than their unhydrated nestmates. The difference grew as conditions became more drying.",
        "Friedman2019PhysiologyForagerHydrationVariation095",
        ("desiccation", "hydration", "red harvester ants", "foraging"),
    ),
    Question(
        "ants",
        "winter-foraging",
        "Do Argentine ants forage most when they walk fastest?",
        "The two measures peaked under different conditions. Three colonies in Northern California did most of their winter foraging at 10–15 °C, while individual workers walked faster as temperatures rose across the observed 6–24 °C range.",
        "Friedman2018ForagingBehaviorLocomotionInvasive096",
        ("Argentine ants", "locomotion", "Linepithema humile"),
    ),
    Question(
        "ants",
        "pheromone",
        "How many pheromones does it take to explain a trail choice?",
        "A trail lets one ant change the information available to the next. This indirect coordination is called stigmergy. Saund and Friedman reproduced the main Y-maze choice patterns of big-headed ants with one modeled pheromone. The same patterns can arise from different mechanisms, so the ants’ actual chemistry remains an open question.",
        "Friedman2023SinglePheromoneModelAccounts046",
        ("stigmergy", "pheromones", "ant foraging"),
        "docxology/ant-pheromone",
    ),
    Question(
        "biology",
        "foraging-gene",
        "When is the foraging gene active in harvester ants?",
        "Gene expression was high during daylight hours when foragers were most active outside the nest. Over longer periods, expression also varied with worker age, location and task. The time scale matters when comparing workers.",
        "Friedman2016ContextDependentExpressionForaging104",
        ("gene expression", "foraging gene", "task allocation"),
    ),
    Question(
        "biology",
        "colony-variation",
        "How do individual ant brains relate to colony behavior?",
        "Red harvester ant colonies differ in how strongly they adjust foraging to humidity. Some of that variation tracked differences in gene expression in foragers’ brains. The association leaves the direction of causation open.",
        "Friedman2020GeneExpressionVariationBrains086",
        ("collective behavior", "RNA-seq", "humidity"),
    ),
    Question(
        "biology",
        "chromosome-proximity",
        "Why might the shape of a cell nucleus matter after DNA damage?",
        "DNA segments far apart along a chromosome can lie close together inside the nucleus. The paper considers how that proximity could affect which broken ends rejoin after irradiation and which chromosome rearrangements result.",
        "Friedman2016InfluenceNuclearStructureFormation105",
        ("chromosome proximity", "nuclear structure", "DNA damage"),
    ),
    Question(
        "evidence",
        "shared-inputs",
        "Can two reproducible calculations share the same error?",
        "Yes. Both can depend on the same faulty input. In simulated research histories, tracing recorded dependencies caught more errors than checking final records alone. Dependencies missing from the record could still escape detection.",
        "Friedman2026GNNResearch266",
        ("reproducibility", "independent evidence", "provenance"),
        "ActiveInferenceInstitute/gnn-research",
    ),
    Question(
        "evidence",
        "copied-reports",
        "When can a warning about copied reports make a prediction worse?",
        "The benchmark gave a simulated reader a signal that one report might copy another. When the rates of missing reports and signal errors changed, the reader using the old calibration scored worse on average than one who ignored the warning.",
        "Friedman2026GNNBenchmarks267",
        ("calibration", "benchmarks", "missing data"),
        "ActiveInferenceInstitute/gnn-benchmarks",
    ),
    Question(
        "evidence",
        "replication",
        "How can selective reporting change a replication decision?",
        "In a simulation, accounting for unpublished results helped when sites rarely disclosed negative findings. That advantage reversed when reporting improved and the decision model continued to assume the old disclosure rate.",
        "Friedman2026GNNDomainReplicationDesign275",
        ("replication design", "selective disclosure", "cohort overlap"),
        "ActiveInferenceInstitute/gnn-domain-replication-design",
    ),
    Question(
        "evidence",
        "proof-repair",
        "Which proofs need another check after an edit?",
        "A change can invalidate a proof that relies on an intermediate result several steps away. In the dependency simulation, following those indirect connections reduced the combined cost of rerunning checks and retaining invalid proofs.",
        "Friedman2026GNNDomainProofRepair274",
        ("proof repair", "dependency tracking"),
        "ActiveInferenceInstitute/gnn-domain-proof-repair",
    ),
    Question(
        "models",
        "ant-trails",
        "When is it worth checking an obstructed ant trail?",
        "In the simulated colonies, inspecting routes reduced losses when conditions changed. Inspection helped less when old trails faded quickly, because outdated signals stopped influencing choices sooner.",
        "Friedman2026GNNDomainAnts268",
        ("route choice", "ant colonies"),
        "ActiveInferenceInstitute/gnn-domain-ants",
    ),
    Question(
        "models",
        "bee-recruitment",
        "Does a bigger chorus of bees mean more scouts visited the site?",
        "Several recruitment signals can refer to a single inspection. Simulated colonies that counted distinct inspections made more timely nest choices. In a separate foraging model, discounting older reports helped when patches changed value.",
        "Friedman2026GNNDomainBees270",
        ("honeybees", "nest choice", "social evidence"),
        "ActiveInferenceInstitute/gnn-domain-bees",
    ),
    Question(
        "models",
        "telescope",
        "How can telescope scheduling bias a sky survey?",
        "If faint events receive fewer follow-up observations, the classified sample can misrepresent the sky. In the simulated survey, weighting the observed counts by the chance of obtaining a spectrum reduced the error in estimated class frequencies.",
        "Friedman2026GNNDomainAstronomy269",
        ("selective observation", "astronomy"),
        "ActiveInferenceInstitute/gnn-domain-astronomy",
    ),
    Question(
        "models",
        "case-law",
        "Which rule was in effect on a particular date?",
        "The case-law simulation uses fictional opinions with separate publication and effective dates. Following the visible changes in force helped under reporting delays. With some updates hidden and delays removed, the latest publication performed better.",
        "Friedman2026GNNDomainCaseLaw271",
        ("temporal validity", "case law", "information retrieval"),
        "ActiveInferenceInstitute/gnn-domain-case-law",
    ),
    Question(
        "models",
        "causal-discovery",
        "How reliable must an audit be to help distinguish cause from coincidence?",
        "The simulation compared three possible causal structures. At 58% audit accuracy, using the audit slightly increased the estimated classification error. At 94% accuracy, it reduced the error. The comparison leaves the precise threshold open.",
        "Friedman2026GNNDomainCausalDiscovery272",
        ("causal discovery", "confounding"),
        "ActiveInferenceInstitute/gnn-domain-causal-discovery",
    ),
    Question(
        "models",
        "ensemble-timing",
        "How does a delayed cue affect a musician’s next beat?",
        "A message about the beat can already be old when it arrives. A simulated ensemble predicted timing more accurately when it accounted for transmission delay. A second model identified key changes better when it gave less weight to older pitches.",
        "Friedman2026GNNDomainMusic273",
        ("music", "timing", "tonal inference"),
        "ActiveInferenceInstitute/gnn-domain-music",
    ),
    Question(
        "models",
        "inventory",
        "Should a shop wait for a newer demand forecast?",
        "In one simulated setting, waiting until the last useful moment saved a small amount on average even though it lost more often than it won. Under tighter constraints, the two purchasing policies tied in every stressed episode.",
        "Friedman2026GNNDomainSupplyChains276",
        ("inventory control", "supply chains"),
        "ActiveInferenceInstitute/gnn-domain-supply-chains",
    ),
    Question(
        "models",
        "transit",
        "Do evenly spaced buses always save passengers time?",
        "More regular spacing increased total passenger time on the simulated corridor. A separate interchange model found that forecasts helped dispatchers decide when to wait for transferring riders, saving time on average under stress.",
        "Friedman2026GNNDomainTransit277",
        ("headway regulation", "transit", "transfer protection"),
        "ActiveInferenceInstitute/gnn-domain-transit",
    ),
    Question(
        "security",
        "delegation",
        "What happens to trust when one AI agent delegates to another?",
        "Each handoff in the Cognitive Integrity Framework limits how much trust the next agent can inherit. That rule prevents a chain of referrals from amplifying trust within the model. Its effectiveness in a deployed system depends on how the system enforces the rule.",
        "Friedman2026CognitiveIntegrityFrameworkFormal005",
        ("cognitive integrity", "bounded delegation", "trust"),
        "docxology/cognitive_integrity",
    ),
    Question(
        "security",
        "claim-checking",
        "How can an AI agent check the source of a claim?",
        "CogSecSkills gives an agent steps for tracing a claim to its source and weighing competing explanations. Tests of the skill definitions and software interfaces can catch implementation errors. Measuring how often agents reach correct conclusions in practice requires a different evaluation.",
        "Friedman2026CogSecSkillsMultiharnessAgenticSkills174",
        ("cognitive security", "CogSecSkills", "source credibility"),
        "docxology/CogSecSkills",
    ),
    Question(
        "art",
        "blake-ant",
        "Why does William Blake’s lost ant need both light and sound?",
        "In “A Dream,” a glow-worm offers light and a beetle’s hum marks the route home. Friedman reads the offer of help as an example of attending to another creature’s needs. The poem gives each insect a different part in finding the way.",
        "Friedman2026BlakeanEntomologySmallLives233",
        ("William Blake", "literary ecology"),
        "docxology/Blakean_Entomology",
    ),
    Question(
        "art",
        "blake-archive",
        "How much of Blake’s work does the archive cover?",
        "In the November 2026 snapshot, 727 source and copy records represented 69 of the project’s 104 target works. Of those 69, 45 met all the project’s evidence requirements. A single work can have many surviving copies.",
        "Friedman2026MappingWilliamBlakeS179",
        ("digital humanities", "Blake archive"),
        "docxology/blake",
    ),
    Question(
        "art",
        "fourfold-vision",
        "What connects Blake’s fourfold vision with Fuller’s geometry?",
        "From outside a solid tetrahedron you can see at most three faces at once. Changing viewpoints reveals the fourth. Friedman uses this geometry as an analogy for Blake’s plural ways of seeing and makes no claim of historical influence.",
        "Friedman2026FourfoldVisionWilliamBlake196",
        ("fourfold vision", "Buckminster Fuller"),
        "docxology/blake_fourfold_synergetics",
    ),
    Question(
        "art",
        "symergetics",
        "Why use fractions to study polyhedra?",
        "Exact rational arithmetic preserves volume ratios without rounding. In the tetrahedral units used by the Symergetics package, the reference tetrahedron has volume 1, the cube 3 and the octahedron 4.",
        "Friedman2025SymergeticsSymbolicSynergeticsRational020",
        ("synergetics", "Symergetics", "Quadray", "rational arithmetic"),
        "docxology/symergetics",
    ),
    Question(
        "methods",
        "rebuild",
        "How can a reader check how a computational paper was built?",
        "Start with the work record, identify the paper version and find the corresponding repository release. The template project keeps the manuscript, configuration and tests together so a reader can rebuild the outputs and compare them with the published version.",
        "Friedman2026TemplateApproachReproducibleGenerative001",
        ("reproducible research", "open science", "template"),
        "docxology/template",
        resources=(("Reproducibility ledger", "reproducibility.html"),),
    ),
    Question(
        "methods",
        "preregistration",
        "How can a reader tell which analyses were planned?",
        "The registered report example locks the analysis plan before running it. A log records deviations and separates planned tests from exploratory findings. The example uses demonstration data to illustrate the workflow.",
        "Friedman2026RegisteredReportTemplatePreregistration188",
        ("preregistration", "registered report"),
        "docxology/template_registered_report",
    ),
    Question(
        "learning",
        "journal",
        "Where can I watch a discussion of an Active Inference paper?",
        "The Active Inference Journal series includes paper discussions, guest streams and model walkthroughs. Search the video catalog by title and filter by channel. A recording gives context for the discussion, while the paper’s own record identifies the authors and edition to cite.",
        "Friedman2026ActiveInferenceJournal500002",
        ("Active Inference Institute", "Active Inference Journal", "education"),
        resources=(("Browse the video catalog", "videos.html"),),
    ),
    Question(
        "learning",
        "math-art",
        "Where do the art and science conversations meet?",
        "MathArt Stream 8 takes William Blake as a starting point for a discussion of art, mathematics and Active Inference. The Blake reading pathway collects the related papers and distinguishes works about Blake from passing references.",
        "Friedman2024MathArtStream8William038",
        ("MathArt", "art and science"),
        resources=(("William Blake reading pathway", "blake-pathway.html"),),
    ),
)

# Link terms only when the destination discusses them specifically.
_TERM_PATHS = {normalized(term): q.href for q in QUESTIONS for term in q.terms}
_TERM_PATHS.update(
    {
        "markov blanket": "active-inference.html#markov-blanket",
        "expected free energy": "active-inference.html#free-energy",
        "reinforcement learning": "active-inference.html#reinforcement-learning",
        "generative model": "active-inference.html#generative-model",
        "insect cognition": "insect-cognition.html",
        "neurosymbolic ai": "neurosymbolic-ai.html",
        "ageint": "neurosymbolic-ai.html#ageint",
        "collective intelligence": "insect-cognition.html#distributed-physiology",
        "collective behaviour": "questions.html#colony-variation",
    }
)

# Selected entry points keep domain navigation short and intentional.
_DOMAIN_TOPICS = {
    "domain-active-inference.html": ("inference",),
    "domain-aii-ecosystem.html": ("learning", "inference"),
    "domain-entomology.html": ("ants", "biology"),
    "domain-biomedicine.html": ("biology",),
    "domain-computational.html": ("models", "methods", "evidence"),
    "domain-art-synergetics.html": ("art",),
    "domain-cognitive-security.html": ("security", "evidence"),
    "domain-presentations-media.html": ("learning",),
    "synergetics.html": ("art",),
}


def term_url(text: str) -> str:
    """Return a stable local destination or leave an unmatched keyword as text."""
    return _TERM_PATHS.get(normalized(text), "")


_BY_SOURCE = {path: q for q in QUESTIONS for path in (q.work, q.project) if path}


def topic_links(filename: str, *, prefix: str = "") -> str:
    """Offer a short return path from the specific source or subject hub."""
    if q := _BY_SOURCE.get(filename):
        links = [(q.title, q.href)]
    else:
        topics = _DOMAIN_TOPICS.get(filename, ())
        links = [(TOPICS[t][0], f"questions.html#{t}") for t in topics]
    if not links:
        return ""
    anchors = " · ".join(
        f'<a href="{escape(prefix + url)}">{escape(label)}</a>' for label, url in links
    )
    return (
        '<div class="research-questions" role="navigation" aria-label="Related questions">'
        f'<strong><a href="{prefix}questions.html">Research questions</a></strong><div>{anchors}</div></div>'
    )
