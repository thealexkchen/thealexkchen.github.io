# adductomics

### Original questions driving this notebook

**Through-line:** Identify what chemical modification actually formed, how it accumulates or is cleared, and whether a measurement can discriminate among thousands of plausible rare events. The questions move from comparative species exposure to specific proteins and eventually to interventions or analytical ontology.

### Working synthesis and discriminating next steps

An adductome is always operational: target/site, sample, chemistry, instrument, mass window and detection limit. [Grigoryan et al.'s Cys34 albumin pipeline](https://pmc.ncbi.nlm.nih.gov/articles/PMC5555296/) illustrates the difference between annotated adduct features, exact structure assignments and target-specific relative quantitation. Histone PTMs (enzymatic and nonenzymatic) need site localization and standards; do not count all histone marks as reactive-exposure adducts. Animal pollutant burdens and species diets do not establish a comparative adductome ranking. Rare reaction probability is conditional on concentration, time, local chemistry and competing sinks; a Gaussian "sigma" label does not give molecular reaction flux without a reference distribution.

For protein-damage targeting, distinguish solvent-exposed accessible epitopes, covalent structure, proteostasis/clearance routes and native-protein cross-reactivity. For plastic interfaces, a protein corona is adsorption; it is not evidence of a covalent polymer–protein adduct. Weathered polymers and leachates may generate reactive electrophiles, but require actual product assignments, blank controls, isotope or orthogonal structure evidence. The dopamine project supplies a directly relevant analogy: NAC may trap dopamine-o-quinone but an adduct can still oxidize. [Original adduct study](https://doi.org/10.1006/bioo.1996.0011) · [Dopamine redox evidence map](https://inquilinekea.github.io/dopamine-redox-chemistry/).

**Next useful dataset:** a small typed inventory of precursor → target residue → product structure → measured abundance → assay confidence → competing fate. Compare directly measured adducts to theoretical candidates and avoid labeling a hypothetical structure as detected. Link physical kinetics only when rate, residence time and turnover can be measured.

---

### Original notebook content (preserved)

You’re asking like there’s a neat “species adductome inventory” you can flip through. There isn’t. **Most seabird work measures contaminant burden (PFAS, PCBs, Hg, etc.), not the full covalent “adductome.”** So what I *can* do is map the **most plausible, best-supported adduct “signature”** you’d expect in an **albatross** (pelagic, long-lived) versus a **seagull/gull** (coastal, omnivorous, landfill/urban-adjacent), based on what we know about their exposures and biology.

### What both will have (baseline bird adductome)

No matter how majestic the wingspan, metabolism is metabolism:

- **Oxidative-stress adducts** on proteins and lipids (think reactive aldehydes from lipid peroxidation, e.g., MDA/HNE-type chemistry).
- **Glycation / carbonyl-stress adducts** (AGE-like modifications).
- **Reactive nitrogen species products** (nitrosation/nitration-type modifications).

  These rise when birds are stressed by pollution, inflammation, malnutrition, disease, etc.

### Albatross adductome “tilt” (open-ocean, long-lived, high bioaccumulation)

What pushes albatrosses into a different chemical lane:

- **More “slow-burn” bioaccumulated toxicant pressure**: pelagic food webs + long lifespans = more time to accumulate nasties (classic: **PFAS** and **persistent organics** in tissues). PFOS/PFOA have been reported in Southern Ocean albatross livers.
- **More mercury-driven thiol chemistry (indirectly “adduct-y”)**: mercury isn’t “one clean covalent adduct” story the way an epoxide is, but Hg exposure is strongly tied to biological stress and damage in seabirds, which tends to inflate downstream oxidative/carbonyl adducts.
- **Plastic ingestion effects that look like systemic dysfunction**: recent seabird work shows plastic ingestion can come with major proteomic disruptions (cell lysis signals, organ dysfunction signatures), which is exactly the kind of internal chaos that breeds secondary reactive-adduct chemistry.
- Net expectation: **higher “age + accumulation” signature** (more long-term oxidative/carbonyl modifications; more chronic-exposure fingerprints), especially in adults.

### Seagull (gull) adductome “tilt” (coastal/urban, opportunistic diet, landfill life choices)

Gulls are basically the ultimate “anthropogenic interface layer,” so you expect:

- **More complex contaminant mixtures with strong near-human sources**: gulls are widely used as contaminant indicators (PFAS and other legacy + emerging compounds) because they sit right in the runoff/industry/landfill zone.
- **More combustion/urban chemistry opportunities**: coastal cities, ports, roads, waste sites → more PAH-rich and mixed exposures that are well-known to produce classic reactive metabolites (the kind that *do* form DNA/protein adducts in many organisms).
- **Plastic-additive exposure more directly linked to human trash streams**: plastic can carry or leach additives (phthalates, etc.) and other chemicals; seabird ingestion has experimental and review-level support for chemical transfer concerns.
- Net expectation: **more “spiky, mixed-source” signature** (more varied exposure classes, potentially more xenobiotic-metabolite–driven adduct candidates), especially in gulls that feed heavily at landfills/urban coasts.

### The punchline comparison

- **Albatross:** fewer, more *global* sources; more time to accumulate; “chronic ocean pollutant + aging biology” vibe.
- **Seagull/gull:** more *local* and chaotic sources; more mixture complexity; “everything bagel of human chemicals” vibe.

If you want to turn this from “educated mapping” into “real adductome,” you’d do targeted adductomics on **blood/feather proteins + liver** and look for: carbonylated peptides, lipid-peroxidation adducts, and xenobiotic-metabolite adduct panels, then correlate with PFAS/PCB/Hg burdens and plastic load. Humans love making hard problems even harder, but it would actually work.

---

Category theory can map adductomics the same way it maps any messy “things + transformations + observations” domain: **you stop pretending it’s a flat table**, and you model it as composable structure. The adductome is basically a zoo of entities (molecules, sites, adduct types) plus processes (reactions, fragmentation, sample prep) plus noisy observations (MS1/MS2, retention time, ion mobility). That screams “categories.”

Here are the most useful categorical moves, with adductomics-flavored meanings.

### 1) A reaction/pathway category: adduct formation as morphisms

Define a category **Chem**:

- **Objects**: chemical states you care about (a molecule with a specific modification state, e.g. Albumin-Cys34, Albumin-Cys34+HNE, DNA-dG, DNA-dG+BPDE).
- **Morphisms**: transformations (adduction, oxidation, hydrolysis, repair, enzymatic conjugation, etc.).
- **Composition**: chaining transformations (formation → rearrangement → repair product).

Why this helps:

- You can encode *multi-step* adduct formation cleanly (composition).
- You can compare pathways via commuting diagrams (“these two routes should yield the same product distribution if our assumptions hold”).

### 2) Monoidal structure: “mixtures combine, processes parallelize”

Adductomics is rarely one molecule at a time. Use a **symmetric monoidal category**:

- Tensor ⊗ = “in the same sample / mixture / jointly present.”
- Morphisms respect parallel chemistry: (A→A') ⊗ (B→B') is “both happen in parallel.”

This lets you reason about:

- Co-exposures (microplastics + PFAS + lipid peroxidation products).
- Additivity vs interaction as *structure*, not vibes.

### 3) A measurement functor: chemistry → spectra

Define a functor **F : Chem → Spec** where:

- **Spec objects** are “predicted observation bundles” (precursor m/z, fragments, RT, CCS, isotopic pattern).
- **F** maps a chemical state to its expected measurements.
- **F(f)** maps a transformation to how measurements change.

Then you can formalize annotation like:

- “This peak could be explained by these chemical objects” = inverse image / candidate fiber under F.

This is the cleanest “bridge” between molecular reality and instrument reality.

### 4) Identification as a profunctor/bicategory: ambiguous matching is not a function

Real life: one spectrum matches many structures; one structure yields many spectra (adduct isomers, charge states, in-source junk).

Use a **profunctor** (a.k.a. distributor):

- **P : Chemᵒᵖ × Spec → Set (or → [0,1])**
- P(c, s) = the set of explanations, or a score/probability that chemical state c explains spectrum s.

Composition of profunctors corresponds to chaining uncertain mappings (chemistry → latent features → spectra). In practice this gives you a principled way to compose:

- library matching
- in silico fragmentation
- retention-time predictors
- ion mobility models

…without pretending any of them are deterministic.

### 5) Enriched categories: uncertainty lives in the hom-objects

Instead of Hom(a,b) being just a set of morphisms, make it a **metric / probability / information object**:

- **V-enriched category** with V = ([0,∞], ≥, +, 0) for costs, or V = ([0,1], ≤, ×, 1) for probabilities.
- Then “distance between states” or “likelihood of transformation” is built into the category.

Good for:

- “Adduct X plausibly forms from Y under condition K” as weighted edges.
- Doing shortest-path / most-plausible-explanation reasoning as categorical structure.

### 6) Operads (or props): a grammar for reaction patterns

Adduct formation has recurring motifs:

- electrophile + nucleophile → covalent adduct
- radical chain reactions
- Michael addition to Cys/His/Lys
- epoxide opening on DNA bases

An **operad** encodes “operations with multiple inputs and one output”:

- Inputs: reactants + context (pH, ROS level, enzyme presence)
- Output: product state
- Composition: plugging outputs into inputs (build complex mechanisms)

This is ideal for:

- learning a reusable “mechanism library”
- generative models of plausible adducts (chemistry as syntax)

### 7) Sheaves: local data across tissues/time that must agree on overlaps

Adductomics is spatial and temporal:

- tissue regions, cell types, compartments
- timepoints, exposures, diets

Model your experimental domain (tissue map / time axis) as a space X and build a **sheaf**:

- Assign to each region/time window U ⊆ X the set (or distribution) of adduct calls measured there.
- Restriction maps: zooming in should be consistent with the larger region (up to noise).

Sheaves are great for:

- integrating multi-omics and multi-site measurements
- detecting inconsistency (batch effects, contamination, mislabeled samples) as “failed gluing”

### 8) Limits/colimits: “merge evidence” and “coarse-grain”

You constantly do:

- merge multiple spectra into one identification
- merge identifications into a site-level call
- merge sites into a protein-level adduct burden
- merge compounds into pathway-level burden

These are literally **colimits** (gluing, union-like) and **limits** (intersection/constraint-like) in a well-chosen category:

- Colimit: combine evidence streams.
- Limit: enforce shared constraints (same RT window, same isotopic envelope, same site localization).

### 9) Lenses: provenance and metadata without losing your mind

Adductomics pipelines are “data + metadata + transforms + backtracking.” Lenses model bidirectional access:

- Focus on a part (e.g., one adduct call) while retaining the whole (sample, instrument settings, QC metrics).
- Update the part and propagate changes consistently.

Useful for provenance, reproducibility, and “why did we call this adduct?”

---

## A practical blueprint (if you actually want to use this)

If you want something implementable, do this:

1. **Chem category**: objects = (molecule, site, adduct_type, stereochem?)

  morphisms = (reaction_rule, conditions).

2. **Spec category**: objects = (MS1 features, MS2 fragments, RT, CCS)

  morphisms = feature transforms (alignment, deconvolution, recalibration).

3. **Scored profunctor** P(Chem, Spec) → [0,1]: your matching model.
4. Use **monoidal product** for mixtures and co-exposures.
5. Use **colimits** to “fuse” multiple supporting spectra into one call.
6. Wrap it all in a **sheaf** over (tissue × time × individual) if you’re integrating across contexts.

This buys you: composability, explicit uncertainty, consistent integration, and fewer fragile one-off scripts that silently disagree with each other.

Which, in adductomics, is basically a miracle.

If you want code, the closest “off-the-shelf” stack is: graph/category objects + probabilistic scoring + rewrite rules (for operad-like chemistry) + a provenance layer. The math part is easy; the hard part is still the same as always: your data are a chaotic trash fire and the instrument is a poet.

---

---

-

Sort of. **Category theory becomes “more appropriate” when your problem stops being “store some rows” and becomes “compose lots of incompatible-yet-related stuff without lying to yourself.”** Adductomics is absolutely that kind of problem, because it’s not one tidy universe. It’s a mashup of chemistry classes, targets, contexts, and measurement artifacts that all half-agree.

#### Why the “weird classes” push you toward category theory

Adductomics isn’t just “adducts.” It’s *many kinds of things that relate in different ways*:

- **Targets are different species of objects**: proteins (sites), DNA/RNA (bases), lipids (positions), small molecules, polymers.
- **Transformations differ by regime**: enzymatic vs non-enzymatic, reversible vs irreversible, multi-step cascades, repair/turnover.
- **Observations are not the objects**: spectra/RT/CCS are noisy views of chemistry, not chemistry itself.
- **Ambiguity is structural**: one spectrum → many plausible adduct structures; one structure → many spectra (isomers, charge states, in-source fragments).

Category theory is good when you want to represent:

- **heterogeneous objects**
- **typed transformations**
- **composability**
- **multiple “views” linked by functors**
- **uncertainty as part of the mapping (enriched/profunctor-ish ideas)**

So yes: the “weird classes” are a *signal* you might need a higher-level formalism.

#### The real reason it helps: not “many classes,” but “many

#### relationships that must compose

#### ”

The value is less “I can classify adducts” (ontologies already do that) and more:

- you can express **“chemistry → measurement → inference → reporting”** as composable maps
- you can keep **multiple incompatible models** (different adduct families, different fragmentation models) without forcing them into one false schema
- you can **glue evidence** from multiple experiments in a principled way (limits/colimits vibe)
- you can enforce consistency constraints (“these two routes should agree,” “these two datasets should reconcile on overlap”)

#### When category theory is

#### not

#### the right hammer

If your main pain is:

- “we need standard names and fields”
- “we need searchable storage”
- “we need controlled vocabulary and provenance”

  then **ontology + graph DB + good schema discipline** is usually the win. Category theory won’t magically fix missing metadata, batch effects, or garbage annotations. It’ll just give your garbage a very elegant hat.

#### A useful rule of thumb

- **Ontology/knowledge graph**: best for *what exists* (entities, types, relations, provenance).
- **Category-ish layer**: best for *what happens and how reasoning composes* (pipelines, transformations, multi-step mechanisms, measurement models, evidence fusion).

In adductomics, the sweet spot is often: **knowledge graph for content + categorical semantics for pipelines/inference**.

#### What I’d do in practice

Keep it practical and non-religious:

1. Build a typed graph/ontology for entities (molecule, site, adduct type, sample context, instrument run).
2. Model the pipeline as composable morphisms (sample prep → LC → MS → processing → scoring → reporting).
3. Treat identification as an “ambiguous mapping” (scores/weights), not a function.
4. Use “gluing” ideas for multi-evidence calls (replicates, adduct localization, orthogonal assays).

So: **category theory is more appropriate when the complexity is in the composition and translation between regimes**, not merely because there are lots of adduct classes. Adductomics has both, which is why it’s a tempting playground for it.
