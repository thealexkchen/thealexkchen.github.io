# A Calculus of Morphogenetic Possibility: Koller, Pearl, Petri, Spivak, Edelman & Levin

## Core thesis

Pearl gives us a calculus of interventions. Petri gives us a calculus of possible processes. Spivak gives us a calculus of how those processes are organized and reorganized. Combining them opens up something richer: a calculus of interventions upon the space of possible future interventions.

Koller and Friedman emphasize probabilistic information propagation; Pearl distinguishes conditioning from causal intervention; Petri nets formalize resource-dependent executable processes; Spivak's applied category theory formalizes composition and state-dependent interfaces. These are complementary semantics, not interchangeable graph types.

This is a synthesized research framework, not an established unified theory or an official taxonomy of any author. Biological interpretations below distinguish experimental findings from modeling proposals.

## I. Koller and Pearl: atlas of causal and probabilistic pathways

### Elementary trails

- Forward chain X → M → Y: causal mediation; conditioning on M blocks the trail.
- Reverse chain X ← M ← Y: diagnostic inference can travel against causal direction.
- Fork X ← C → Y: common cause; conditioning on C blocks it.
- Collider X → C ← Y: blocked unless C or a descendant is conditioned on; explaining away and selection bias. An unshielded collider has nonadjacent endpoints.
- Descendant-activated collider: X → C ← Y, C → D; observing D opens the trail.
- Intercausal reasoning: independent causes become associated upon observing a shared effect. Koller’s student example: intelligence and course difficulty affect grade; grade affects recommendation letter; intelligence affects SAT.
- Multiple colliders X → A ← B → C ← Y: both colliders must be activated and the intervening noncollider remain unconditioned.
- d-separation: all trails blocked; d-connection permits dependence, but cancellation may defeat faithfulness.

### Identification

- Back-door: X ← Z → Y with X → Y. Adjust for a valid set that blocks back-door paths; classical criterion excludes descendants of exposure. P(y|do(x)) = sum_z P(y|x,z)P(z).
- Front-door: X → M → Y with hidden X–Y confounding. M intercepts all directed paths; no open X–M back-door paths; X blocks M–Y back-door paths. P(y|do(x)) = sum_m P(m|x) sum_x' P(y|m,x')P(x').
- Instrument: Z → X → Y with independent hidden confounding of X and Y; exclusion and relevance. Linear model coefficient = Cov(Z,Y)/Cov(Z,X); heterogeneous effects require additional assumptions.
- Do-calculus: insertion/deletion of observations; action-observation exchange; insertion/deletion of actions. Intervention overrides a structural mechanism, not merely conditioning.

### Bias and counterintuitive structure

- M-bias: X ← U1 → C ← U2 → Y; adjustment for C creates bias.
- Butterfly bias: C is simultaneously a confounder and collider; adjustment closes some paths and opens others.
- Z-bias: controlling for an independent instrument amplifies hidden-confounding bias in a linear additive model by 1/(1-R²) under standard assumptions.
- Near-instrument: small direct outcome effect creates tradeoff between confounding removal and amplification.
- Berkson selection: X → S ← Y, selection on S induces associations.
- Index-event and survivorship bias: X → S ← U → Y.
- Simpson's paradox: aggregate and stratum-specific associations can reverse. Illustrative A/B success: easy 90%/80%, difficult 30%/20%, aggregate 36%/74% with A mostly difficult cases and B mostly easy cases. Causal structure determines appropriate estimand.
- Path cancellation: linear direct c and indirect ab give total c+ab; zero total can coexist with functioning pathways. Near-cancellation is relevant to homeostasis.

### Mediation

Direct, indirect, serial, parallel, competitive and inconsistent mediation; confounded mediation; exposure-induced mediator–outcome confounding; moderated mediation; path-specific effects.

- Total: E[Y1−Y0].
- Controlled direct: E[Y(1,m)−Y(0,m)].
- Pure natural direct: E[Y(1,M0)−Y(0,M0)].
- Total natural indirect: E[Y(1,M1)−Y(1,M0)].
- Recanting witness: X → M → Y and X → M → Z → Y. Trying to enable only the first path requires incompatible values of M on its outgoing branches. The relevant path-specific counterfactual may be nonidentifiable without further assumptions.
- Recanting district: latent-confounded variables collectively create a corresponding obstruction.
- These are identifiability limitations, not proofs that physical separation of mechanisms is impossible. Selective edge interventions or separable inputs may change the experimental question.

### Other graphical structures

| Structure | Meaning |
| --- | --- |
| Trek | Collider-free path; common-source covariance contributions |
| Bidirected path | Latent confounding connections in an ADMG |
| Bow | Direct edge plus latent confounding between same variables |
| District/C-component | Bidirected-connected set |
| C-forest | Directed/confounded structure in identification theory |
| Hedge | Formal obstruction to nonparametric causal identification |
| Inducing path | Can explain adjacency in marginal ancestral graphs |
| Discriminating path | Helps orient colliders in ancestral graphs |
| Shielded/unshielded collider | Endpoints adjacent/not adjacent |
| Markov blanket | Parents, children and co-parents screen a BN node |
| Moralization | Connect co-parents and drop arrows |
| Context-specific independence | Dependency changes with value of another variable |
| Causal independence | Separable contributions, e.g. noisy-OR |
| Selection diagram | Mechanism differences between populations |
| Dynamic feedback | Influence across successive time steps |

## II. Spivak: compositional graphical calculus

Sequential composition g∘f; parallel tensor f⊗g; identity; swap/braiding; trace (feedback in a suitable category); hierarchical operadic nesting.
Special commutative Frobenius structures: multiplication/merge, comultiplication/split, unit, counit, and spider fusion. Connected spiders can fuse under the algebraic laws. Their semantics depend on the category; neither resource copying nor causal synchronization follows from the drawing alone.
Cups and caps (duality); spans (shared correspondence); cospans (shared interface); pushouts (gluing); pullbacks (compatibility); decorated and structured cospans (open systems); operads (nesting); lenses (readout and backward input/update); profunctors (generalized relations); graph rewriting (changing architecture); polynomial functors (mode-specific interfaces).

A polynomial interface p(y)=Σ_i y^(E_i) describes positions i and available directions E_i. In a mode-dependent dynamical system, changing modes may change communication patterns: conditional activation, rewiring, feedback-dependent connectivity, adaptive interfaces, dynamic nesting, structural learning. Not every mode switch physically rewires a graph: a fixed supergraph with gated edges may suffice.

## III. Petri nets: resource-dependent dynamics

Places, transitions, arcs, tokens, marking; a firing consumes inputs and produces outputs. AND-split produces parallel resources; AND-join synchronizes prerequisites; shared single-token place creates XOR-like resource conflict; catalytic loop consumes and regenerates a catalyst.

| Motif | Interpretation |
| --- | --- |
| Conflict | Competing transitions consume a common resource |
| Concurrency | Independent events can occur in either order |
| Confusion | Concurrent events modify other events' conflicts |
| Free choice | Competing transitions sharing inputs have the same input places in standard free-choice nets |
| Asymmetric choice | Alternative events have different prerequisite sets |
| Mutual exclusion | Limited resource restricts simultaneous access |
| Rendezvous | Joint synchronization |
| Deadlock | No enabled transition |
| Livelock | Activity without desired progress |
| Starvation | A process repeatedly loses access to needed resources |
| Siphon | Once empty, a set remains empty |
| Trap | Once marked, a set remains marked |
| P-invariant | Conserved weighted marking |
| T-invariant | Firing vector with zero net marking change (not necessarily executable) |
| Home marking | Reachable from all reachable markings |
| Reversibility | Initial marking reachable from all reachable markings |
| Unboundedness | Arbitrarily large markings possible |
| Persistence | Firing one enabled transition does not disable another |

Confusion example: P and Q each contain one token; A consumes P, C consumes Q, B consumes both. A and C are concurrent, but firing either destroys B's joint opportunity.
Siphon S: every transition producing into S consumes from S. Trap: every transition consuming from S produces into S. Autocatalysis A+B→2B illustrates a seed-dependent siphon {B}; from B=0, growth cannot start without a bypass.
Extensions: read/test arcs, inhibitor arcs (absence enables), reset, transfer, weighted arcs, colored tokens, guarded, timed, stochastic, continuous, hybrid, hierarchical, reconfigurable, occurrence nets (event-level histories), open nets (explicit boundaries).
Open Petri nets: Baez and Master compose systems along shared boundary places using structured cospans. Operational semantics tracks processes, reachability semantics abstracts to achievable outputs. Reachability is lax under composition because repeated boundary crossings can create behaviors missed by independent summaries.
Guarded Petri nets: Genovese and Spivak develop categorical semantics for internalizing guards in their chosen setting.

## IV. Topobiology and Levin's morphogenesis

Gerald Edelman's Topobiology (1988) emphasizes place-dependent cell-surface interactions, adhesion, cell movement and induction. A cell's local behavior changes tissue geometry; geometry changes which cells communicate and what inputs they receive. The pattern is both consequence and cause of local interactions. [Edelman, 1984](https://pmc.ncbi.nlm.nih.gov/articles/PMC344856/); [Topobiology, 1989](https://pubmed.ncbi.nlm.nih.gov/2717916/).

Levin extends the problem toward anatomical homeostasis: cells collectively construct, repair and sometimes change anatomical outcomes. Bioelectric signaling is one important component, not the only mechanism. Chemical, mechanical, genetic and geometric feedback also matter. [Levin 2023](https://journals.sagepub.com/doi/full/10.1177/26339137231168355); [collective intelligence review](https://www.nature.com/articles/s42003-024-06037-4).

### Experimental anchors

- Planaria: Durant et al. (2017) reported a transient bioelectric perturbation producing persistent altered regenerative responses. Some outwardly normal worms later regenerated normal or double-headed forms after recutting; bioelectric resetting restored normal regenerative outcomes. This supports hidden physiological pattern memory; it does not establish a particular mathematical architecture. [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5443973/).
- Xenopus eyes: manipulation of cellular membrane voltage induced ectopic organized eyes in embryonic non-eye tissue; this is evidence that voltage can instruct organogenesis rather than merely report it. [Pai et al. 2012](https://pubmed.ncbi.nlm.nih.gov/22159581/).
- Craniofacial repair: tadpoles with perturbed facial anatomy can normalize aspects of organ position and shape through atypical trajectories. [Vandenberg et al. 2012](https://pubmed.ncbi.nlm.nih.gov/22411736/).
- Adult Xenopus limb: a 24-hour local multidrug intervention induced sustained regrowth, tissue remodeling and functional recovery over 18 months. Not a fully normal regenerated limb; cannot infer the exact memory mechanism. [Murugan et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8791464/).
- Direct established use of Petri nets: single-cell reprogramming trajectories used to reconstruct genotype-dependent developmental routes, reversible steps, metastability, commitment and irreversible transitions. [2020 paper](https://pubmed.ncbi.nlm.nih.gov/31917281/).
- Siphons are already mathematically studied in chemical reaction networks, including boundary steady states and persistence. [Shiu & Sturmfels 2010](https://pubmed.ncbi.nlm.nih.gov/20091352/).

### Five motifs and specific biological hypotheses

1. Mode-dependent wiring: voltage, adhesion, differentiation, contact and junction permeability gate different communication channels. A gap junction change can modify effective coupling. Distinguish a change in voltage state from a change in connectivity; measure both independently. State-dependent graph G(x) is not necessarily physical rewiring.
2. Confusion: suppose A consumes a progenitor pool, C consumes a permissive niche resource, B requires both to initiate a coordinated organizer. A and C can happen independently, but either can eliminate B. This is a hypothetical mechanism for timing-dependent developmental competence. Test pulse order, matched cumulative perturbations, resource replenishment, and rescue.
3. Siphons and traps: let O be an organizer state, P a competent progenitor. O+P→2O, O→D (differentiated/cleared). If O is depleted and no O-independent production exists, regeneration cannot reinitiate. A rescue adding an O-independent transition changes the reachable set. A trap represents persistence of a marked lineage or program, not guaranteed correct geometry. Real organisms have alternative pathways; prove structural criteria before asserting a biological siphon.
4. Recanting districts: suppose voltage affects a shared intermediate M that drives both proliferation and polarity changes. Isolating the voltage effect through proliferation while holding polarity at untreated levels may require incompatible counterfactuals, especially when latent factors couple downstream intermediates. Use downstream selective perturbation, factorial experiments, and interventional effects instead of claiming natural pathway effects from regression.
5. Operadic nesting: cells compose into epithelial patches, patches into organizers, organizers into organs and body plans. Define typed interfaces (voltage, adhesion, mechanical traction, chemical flux, boundary geometry). Test whether modules preserve their response under transplantation or recombination. Composition is powerful only when interface definitions retain the relevant feedback and spatial context.

## V. A calculus of future interventions

Represent a state as z=(x,g,q), with x biochemical/electrical variables, g spatial/contact graph, q cell competence or regulatory mode. Dynamics x'=F(x,g,q,u), g'=H(x,g,q,u), q'=K(x,g,q,u). These maps are conceptual and can be continuous-time or discrete-time.
An intervention u changes the current state; a persistent change in q or g can change the response to a later intervention v. A conventional SCM on the augmented time-indexed state can represent this; the categorical/Petri-net layer supplies modular structure and explicit resource/reachability semantics rather than replacing causality.
Define the future response kernel K_u(y|v)=P(Y_future=y|do(u now),do(v later)). Two animals can have same observed morphology yet distinct response kernels. A counterfactual phenotype is this profile of possible responses, not just a static image.
Reachability R_H(z) = outcomes reachable within horizon H under permitted actions and resource constraints. A higher-order intervention may enlarge, shrink, or reshape R_H. To distinguish a transient displacement from lasting reprogramming, allow washout and recovery, match observable phenotype, challenge with a standardized second perturbation, and compare response kernels.
Order-sensitive interventions: compare AB and BA with matched dose and interval, controlling for baseline and timing. Noncommutativity can arise from ordinary nonlinear dynamics, so it is not by itself proof of rewiring.
Anatomical homeostasis may be modeled as robust return to a set of morphologies, not necessarily a literal stored target or a centralized controller. Distinguish attractor dynamics, feedback error correction, distributed reaction-diffusion and adaptive rewiring with perturbations and out-of-distribution tests.

### Proposed experimental/computational program

- Use planaria as benchmark because cryptic regenerative memory already provides a stringent test.
- Compare fixed-network ODE/reaction-diffusion, state-dependent gated network, and spatial hybrid Petri-net models with identical measurements and comparable parameter budgets.
- State layers: cell identity/competence, membrane potential, gap-junction conductance, position/contact geometry, polarity markers, proliferation and resources. Separate continuous quantities from discrete events.
- Learn from longitudinal spatial data and intervention trajectories; fit on single interventions, hold out paired sequential perturbations and second injuries.
- Enumerate reachability, minimal cut sets, potential siphons and traps; identify timing-sensitive confusion motifs; use causal graphs to diagnose confounding and path-specific nonidentifiability.
- Test prediction of regenerative outcome, voltage patterns, response distributions, hysteresis, recovery time, novel injury geometry, and interventions with equal current anatomy but unequal future outcomes.
- Falsification: if fixed topology predicts held-out responses as well as adaptive rewiring, reject unnecessary added complexity; if replenishment fails to rescue a proposed depleted resource, revise the siphon; if ordering effects vanish after timing controls, reject the confusion hypothesis.
- Tooling: [AlgebraicPetri.jl](https://algebraicjulia.github.io/AlgebraicPetri.jl/dev/) for compositional nets; Catlab for wiring; spatial cell simulation or finite-volume models for geometry; SCM/causal identification tools for effect estimation. A complete integration is a research proposal, not an existing turnkey anatomical compiler.

### Most valuable conceptual distinction

A local perturbation can change the current phenotype, the policy of repair, or the ability to change that policy later. The aim is to find minimal, reversible interventions that change future attainable anatomical outcomes without requiring micromanagement of every cell. More accessible outcomes are not always better: normal development depends on excluding harmful possibilities too. Both restoration and restriction must be measured.

## VI. Reading map

- Koller & Friedman, Probabilistic Graphical Models (2009), active trails, d-separation, structured CPDs, causality.
- Pearl, Causality (2nd ed.), identification, structural models, counterfactuals and mediation.
- [Pearl 2013: Linear Models: A Useful Microscope for Causal Analysis](https://doi.org/10.1515/jci-2013-0003).
- [Avin, Shpitser & Pearl: Identifiability of Path-Specific Effects](https://escholarship.org/uc/item/45x689gq).
- [Shpitser: Identification in Causal Models with Hidden Variables](https://pmc.ncbi.nlm.nih.gov/articles/PMC7685307/).
- [Fong & Spivak: Seven Sketches in Compositionality](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/pages/lecture-videos-and-readings/).
- [Spivak: The Operad of Wiring Diagrams](https://arxiv.org/abs/1305.0297).
- [Algebras of Open Dynamical Systems](https://arxiv.org/abs/1408.1598).
- [Nesting of dynamical systems and mode-dependent networks](https://academic.oup.com/comnet/article-abstract/5/3/389/2555381).
- [Poly: An abundant categorical setting for mode-dependent dynamics](https://arxiv.org/abs/2005.01894).
- [Niu & Spivak: Polynomial Functors](https://arxiv.org/abs/2312.00990).
- [Baez & Master: Open Petri Nets](https://arxiv.org/abs/1808.05415).
- [Fong: Causal Theories](https://arxiv.org/abs/1301.6201).
- [Genovese & Spivak: A Categorical Semantics for Guarded Petri Nets](https://pmc.ncbi.nlm.nih.gov/articles/PMC7314712/).
- [Levin Lab research overview](https://drmichaellevin.org/research/).
- [Levin: Multiscale Wisdom of the Body](https://pmc.ncbi.nlm.nih.gov/articles/PMC11848127/).

Note: This page consolidates the substantive content from the preceding conversation into a reference document; interactive diagrams and sliders are represented by their underlying structures and equations rather than copied as widgets.

## VII. Geometric morphogenetic intelligence: Bronstein, over-squashing and biological coordination

### Core extension

Over-squashing is the missing candidate bridge between geometric deep learning, categorical composition, executable biological processes and collective anatomical problem-solving. A causal pathway can exist and remain active but be inadequate for a particular task because too much task-relevant information must pass through a narrow interface.

Alon and Yahav introduced the GNN bottleneck problem in 2020–2021; Topping, Bronstein, Di Giovanni and collaborators connected over-squashing to graph geometry, curvature, topology and sensitivity. In message-passing neural networks, a rapidly expanding receptive field is compressed into fixed-dimensional node representations; distant input-output sensitivities can become small. This is not synonymous with resource competition or slow signaling. Those are related but distinct bottlenecks, and the biological extensions below are hypotheses.

A branching tree is a useful schematic: many leaves send messages through progressively fewer intermediary nodes to a root. Alternative channels can improve communication, but adding edges may impose metabolic costs, reduce compartmentalization or worsen over-smoothing.

### Petri nets reveal invisible functional bottlenecks

A graph can have excellent geometric connectivity and still be unable to execute the relevant process. Consider three transitions each requiring a token from a common resource place. They compete even if the signals controlling them are well connected. An AND-join requires all inputs concurrently; a siphon can make an entire class of transitions unreachable; confusion makes concurrent events alter other events' opportunities.

| Bottleneck | Mathematical language |
| --- | --- |
| Geometric constriction | Graph curvature |
| Long-range attenuation | Effective resistance and Jacobian sensitivity |
| Limited signal dimensionality | Information theory |
| Resource competition | Petri-net conflict |
| Joint prerequisites | Synchronization |
| Disappearing opportunities | Confusion |
| Irreversible depletion under specified rules | Siphons |
| Nonidentifiable causal branch separation | Recanting witness/district |
| Narrow module interface | Operads and wiring diagrams |
| Context-dependent communication | Polynomial functors |
| Multiway interactions | Hypergraphs and simplicial complexes |
| Incompatible local information | Cellular sheaves |

Petri nets are useful in biological signaling and metabolic network analysis even when detailed kinetic parameters are unavailable. Ordinary nets identify structural constraints, invariants and reachable markings; timed/stochastic/hybrid nets can quantify rate and delay constraints. To test true information bottlenecks rather than mere structural constraints, attach signaling dynamics and observations to the model.

### Eight candidate biological analogues

| Type | Example |
| --- | --- |
| Spatial | Distant tissue regions fail to communicate effectively |
| Temporal | Signals arrive after developmental competence expires |
| Dimensional | Distinct injuries produce indistinguishable regulatory outputs |
| Resource | Pathways compete for a limited cofactor |
| Synchronization | Required signals fail to coincide |
| Hierarchical | Tissue summaries discard crucial cell-level information |
| Semantic | Receiving cell's regulatory context cannot distinguish or interpret signals |
| Adaptive | Tissue loses capacity to reconfigure communication under stress |

These are proposed extensions of over-squashing language, not eight established forms of mathematical GNN over-squashing. Specify the information source, receiver, representation, task, timescale and dynamics before testing any of them.

### Over-squashing versus over-smoothing

Weak intercellular coupling may impair global coordination; indiscriminately strong diffusive coupling can erase spatial distinctions. A differentiated organism needs both global cooperation and local identities. More connectivity is not necessarily better, and excessive coupling is not generally sufficient to prove over-smoothing: gradients can persist under forcing, nonlinear dynamics and heterogeneous cell types.
Hypothesis: selective, task-dependent coupling can preserve positional information while enabling long-range coordination. A schematic coupling slider in the chat illustrates fragmentation at low coupling, coordinated differentiation at intermediate coupling, and homogenization at high coupling; its thresholds were illustrative, not measured or fitted.

### Operadic nesting and productive compression

A million-cell organism need not transmit each individual cell's entire internal state to every other cell. Cells can compose into tissue modules, tissues into organs, organs into organism-wide regulatory systems. An interface may preserve task-relevant summaries such as boundary integrity, polarity, size, repair completion and resource availability.
Productive compression preserves sufficient information for downstream decisions; destructive compression erases distinctions that demand different corrective actions. Hierarchies may alleviate coordination burden or themselves create bottlenecks. Category theory formalizes interface composition; it does not automatically ensure information preservation. Test the sufficiency of each proposed abstraction against held-out injury contexts and interventions.

### Cellular sheaves: heterogeneous local states and compatibility

Neural Sheaf Diffusion (Bodnar et al., including Bronstein, 2022) uses sheaf structure to model heterogeneous information spaces and transformations, with relevance to heterophily and over-smoothing.
A cellular sheaf can assign different vector spaces to different cells or tissues and restriction maps to a shared interface. For neighboring cells with states x and y, compatibility can be written as ρ₁(x)=ρ₂(y). Local states need not be identical to agree on their shared boundary.
Possible topobiological applications: local-to-global consistency, preserving heterogeneous cell identities, contextual signal interpretation, incompatible locally plausible states, and spatial pattern assembly. A sheaf Laplacian measures disagreement under specified restriction maps; cohomology detects certain global obstructions for an appropriately constructed sheaf. These are formal diagnostics, not established biomarkers of developmental failure.

### Levin connection and experimental anchors

[Blattner & Levin, Long Range Communication via Gap Junctions and Stress in Planarian Morphogenesis: A Computational Study (2023)](https://journals.sagepub.com/doi/10.1089/bioe.2023.0032) models long-range cell communication and stress/homeostatic dynamics, reproducing several regenerative phenomena. Earlier bioelectric work explicitly addresses gap junctions and physiological connectivity. The proposed extension is to apply geometric bottleneck metrics to such models and test them against observed regenerative outcomes, not assume that over-squashing has already been established in planaria.
The strongest link to the preceding discussion is cryptic regenerative memory: visually similar organisms can differ in their response to a subsequent injury. Two communication architectures could have the same current morphology but differ in their ability to transmit injury-specific information or execute coordinated repair.

### Diagnostic metrics

| Metric | Candidate use |
| --- | --- |
| Balanced Forman curvature | Local geometric bottlenecks |
| Effective resistance | Long-range connectivity difficulty in an appropriate weighted undirected network |
| Minimum cut | Vulnerable communication interfaces |
| Spectral gap | Mixing timescale for diffusion-like dynamics |
| Input-output Jacobian | Actual remote perturbation sensitivity |
| Mutual information | Retention of task-relevant signals |
| Sheaf Laplacian | Compatibility of heterogeneous states |
| Petri-net reachability | Feasibility of coordinated repair |

These metrics need not agree. A geometrically well-connected tissue may be resource-limited; a highly curved graph may still perform its particular task well; a low-resistance graph may homogenize relevant distinctions. Disagreement between metrics motivates mechanism-specific experiments.

### Proposed experiment: morphogenetic bottleneck mapping

1. Map a spatial planarian model, including voltage, cell-contact graph, gap-junction conductance, signaling, mechanical stress and developmental competence. Locate negatively curved edges, high-resistance pairs, small cuts and low-dimensional interfaces.
2. Perturb selected coupling edges, comparing bottleneck-targeted interventions with random and spatially matched controls. Match total gap-junction conductance across architectures, and where feasible match local degree or baseline physiological state. This separates quantity from spatial organization of coupling.
3. Challenge each network with held-out injuries varying in location, size and geometry, including second injuries after apparent recovery.
4. Measure regenerative accuracy, injury-specific signal distinguishability, remote sensitivity, information retention, recovery time and reachable anatomical outcomes. Evaluate whether curvature predicts these outcomes beyond distance, degree and simpler controls.
5. Rescue: restore candidate communication routes or resource availability separately. Compare whether communication rewiring, replenishment, or both restores competence. Include controls for nonspecific effects of coupling perturbations.
6. Contrast fixed-topology dynamics, adaptive/gated connectivity, hybrid Petri-net resources, and sheaf-based interfaces using matched model complexity and held-out prediction. Reject added machinery if simpler models predict equally well.

Analogy to the matched-stiffness collagen experiments: systems can share bulk properties yet differ in internal architecture and resilience. Here match aggregate communication conductance while varying its spatial arrangement. This is a methodological analogy, not evidence that the two systems share a mechanism.

### Synthesis: seven layers of morphogenetic failure

| Framework | Failure under examination |
| --- | --- |
| Koller | Statistical information inaccessible or lost |
| Pearl | Causal influence blocked or effect unidentifiable |
| Petri | Required process cannot execute |
| Spivak | Interface or compositional architecture inadequate |
| Bronstein | Task-relevant information lost during network integration |
| Sheaf theory | Local states cannot assemble into global consistency |
| Levin | Collective anatomical problem-solving fails |

Hypothesis: developmental and regenerative failure (and potentially some aging phenomena) can occur even when many constituent molecular mechanisms remain functional, if their collective coordination across space and time deteriorates. This is a research hypothesis, not an established general explanation of disease or aging.
The opposite design requirement is equally important: biological systems must sometimes deliberately restrict information flow to maintain boundaries and specialized identities. The goal is not maximum information propagation, but the right task-relevant information reaching the right module at the right time, with sufficient resources to act.

### Research direction: geometric morphogenetic intelligence

Bronstein asks how information traverses a network without destructive compression. Petri asks whether the processes needed to act on it remain executable. Spivak asks how communicating and acting systems compose and reorganize. Pearl asks which interventions actually change outcomes. Levin asks how the collective builds and maintains anatomy.

Combine geometry, signaling capacity, resource constraints, causal identifiability, compositional interfaces and reachability into an atlas of the anatomical problems that a cellular network is capable of solving. This is an original proposed synthesis of existing tools, not an established unified theory.

### Additional reading

- [Alon & Yahav: On the Bottleneck of Graph Neural Networks and its Practical Implications](https://arxiv.org/abs/2006.05205).
- [Topping et al.: Understanding over-squashing and bottlenecks on graphs via curvature](https://arxiv.org/abs/2111.14522).
- [Di Giovanni et al.: On over-squashing in message passing neural networks: the impact of width, depth, and topology](https://arxiv.org/abs/2302.02941).
- [Bodnar et al.: Neural Sheaf Diffusion: A Topological Perspective on Heterophily and Oversmoothing in GNNs](https://papers.neurips.cc/paper_files/paper/2022/hash/75c45fca2aa416ada062b26cc4fb7641-Abstract-Conference.html).
- [Blattner & Levin: Long Range Communication via Gap Junctions and Stress in Planarian Morphogenesis](https://journals.sagepub.com/doi/10.1089/bioe.2023.0032).
- [AlgebraicPetri.jl](https://algebraicjulia.github.io/AlgebraicPetri.jl/dev/) for compositional reaction networks.

Revision note: appended the substantive Bronstein discussion to the existing atlas, preserving all earlier material. Interactive network and coupling figures are captured in descriptive form; this section is not a new empirical result.

## VIII. Geometric intelligence as the overarching research framework

The preceding discussion is fundamentally about geometric intelligence. Over-squashing is one manifestation of a larger phenomenon: intelligence as a property of the arrangement, connectivity, constraints and reorganization of interacting components, not exclusively of individual components.

### Working definition

**Geometric intelligence is the capacity of a system to exploit, navigate and transform the relational structure of its state, information and action spaces to accomplish objectives.**

This is a proposed interdisciplinary definition, broader than geometric deep learning, not an established formal definition or a claim of priority over existing uses of the term. Geometry here encompasses physical, relational, informational and state-space structure; the specific mathematical geometry must be identified in each application.

| Framework | Dimension of geometric intelligence |
| --- | --- |
| Koller | Geometry of statistical dependencies |
| Pearl | Geometry of causal influence and intervention |
| Petri | Geometry of reachable states and executable processes |
| Spivak | Geometry of composition and adaptive interfaces |
| Bronstein | Geometry of information propagation and compression |
| Edelman | Geometry of place-dependent cellular interactions |
| Levin | Geometry of collective problem-solving in anatomical space |
| Sheaf theory | Geometry of local-to-global consistency |
| Waddington | Geometry of developmental possibilities |

### Five levels of geometric intelligence

| Level | Capacity |
| --- | --- |
| 1. Propagational | Transmit and integrate information |
| 2. Navigational | Find viable trajectories through state spaces |
| 3. Compositional | Assemble smaller problem-solving systems into larger ones |
| 4. Adaptive | Reconfigure one's own connectivity and interfaces |
| 5. Metageometric | Change the geometry of future possibilities and problems that can be solved |

These are proposed analytical distinctions, not a validated hierarchy or a universal intelligence scale. Bronstein's geometric deep learning directly motivates information propagation and architecture; Levin's research motivates questions spanning the levels, particularly anatomical navigation and adaptive physiological organization.

### Geometry is not merely where intelligence happens

Identical components arranged in different network architectures can support different collective capabilities. Compare a regular spatial lattice, which favors local communication and continuity, with a modular architecture, which can support specialization and hierarchical communication. Neither is inherently more intelligent: performance depends on the task, dynamics, interface capacity and constraints.

This is methodologically analogous to the matched-stiffness collagen network experiments discussed previously: equal bulk mechanical properties need not imply equal internal architecture or response to perturbations. In a morphogenetic model, compare matched aggregate conductance but different spatial distributions of communication. The analogy does not establish that collagen networks exhibit intelligence.

### The reverse direction: intelligence constructs geometry

Geometry constrains what a system can do; the system's actions can also change the geometry that constrains its future actions.

- Neurons remodel synaptic connections.
- Cells construct tissues that alter their subsequent signaling environment.
- Organisms modify ecological niches.
- Scientific communities build institutions that reorganize collective cognition.
- AI agents construct tools and workflows that expand their future action spaces.

In each case distinguish genuine adaptive improvement from merely changing structure. Reorganization may reduce future competence, introduce bottlenecks or destroy useful specialization. The appropriate test is performance on future tasks under matched resources, not connectivity alone.

### Morphogenetic intelligence as a special case

Under the proposed definition, morphogenetic intelligence concerns the navigation and transformation of relational and physical state spaces to build, maintain and repair embodiment. Metageometric intelligence concerns changes to the structure of problems that can subsequently be solved.

This brings the earlier idea of a calculus of interventions upon possible future interventions under a broader umbrella. Pearl supplies intervention semantics; Petri supplies feasibility and reachability; Spivak supplies composition and mode-dependent interfaces; Bronstein supplies geometric diagnostics of information flow; Edelman and Levin supply biological questions and experimental anchors.

**Unifying research question:** how can systems use geometry to solve problems, and how can their problem-solving processes construct geometries that make previously inaccessible solutions possible?

Revision note: this section synthesizes the latest discussion as the conceptual umbrella for the existing atlas. Earlier chapters remain intact; the illustrative regular-versus-modular network diagram and five-level hierarchy are preserved in textual form.
