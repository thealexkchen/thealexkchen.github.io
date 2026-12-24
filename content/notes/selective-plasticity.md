# Selective Plasticity Under Multiscale Invariants: TTC, Emergence, Alignment & Material Computation

> **Thesis:** Test-time computation is better treated as an **adaptive collective geometry** than a scalar token/FLOP budget. Intelligence can scale by changing states, operators, communication topology, higher-order interactions, memory, coarse-graining, goals, and physical substrate.

**Adaptive-diversification extension:** selective plasticity also acts on the collective’s distinctions: the hypotheses, ontologies, representations, operator families, and typed interfaces through which it searches. The design target is consequential diversity that can be tested, selectively recombined, and consolidated.

**Status:** research framework and proposed comparisons. Cross-domain correspondences below are hypotheses unless tied to a specific model or cited result.

**Reading route:** §§1–3A define computation and diversity; §§4–6A develop emergence and communication; §§7–10 explore operators and materials; §§11–12 state the synthesis and open tests.

Editorial cleanup: October 18, 2026. Related worked proposal: Computational Matter Zoo — Modal Biodiversity, Programmable Coupling & Agentic Discovery. Orchestration comparisons: [AI-scientist loops — orchestration questions & QD readiness](https://thealexkchen.github.io/#read/ai-scientist-loops).

### 1. From test-time scaling to collective computation

Use the abstract system:

$`\mathfrak A=(X_i,F_i,G_i,K_t,\Gamma,M,E,\Pi)`$

with local states $`X_i`$, dynamics $`F_i`$, goals $`G_i`$, changing interaction structure $`K_t`$, higher-order interactions $`\Gamma`$, memory $`M`$, environment $`E`$, and routing/control $`\Pi`$.

Test-time computation has several distinct axes:

- **Depth:** longer serial reasoning.
- **Width:** more independent samples.
- **Search:** branching and selection.
- **Coordination:** processes exchange information.
- **Reorganization:** computation changes its own decomposition, routing, topology, operators, or scale.

The deepest form is **meta-computation:** spending compute to decide how computation itself should be organized.

### 2. Mathematical tools and motivating questions

- **Ghrist / Papillon / Petri / Battiston:** topology, sheaves, higher-order interaction. When do heterogeneous local states glue into a coherent global state?
- **Topping / Di Giovanni / Bronstein:** graph curvature, communication bottlenecks, and structure-aware rewiring. Where does information lose influence, and which changes preserve the required invariants?
- **Peyré / Solomon / Cuturi / Mémoli / Gromov:** geometry and transport. How should different reasoning spaces be compared when coordinates or components do not correspond?
- **Amari / Nielsen / Ay / Jost:** information geometry. What is the geometry of uncertainty and interacting distributions?
- **Rosas / Mediano / Lizier:** redundancy, uniqueness, synergy. When is collective computation irreducibly collective?
- **Crutchfield / Shalizi:** computational mechanics. What minimal predictive macrostates does the collective implement?
- **Spivak / Baez / Fong:** compositionality. Which constructions remain meaningful under composition?
- **Koopman / Mezić / Brunton:** operators, observables, spectra, invariant modes.
- **Mori / Zwanzig:** what memory and noise reappear after hidden variables are coarse-grained away?
- **Kadanoff / Wilson / Sethna / Koch-Janusz / Ringel:** which variables remain relevant across scale?
- **Anderson / Haken / Levin:** when does a new macro-level acquire useful autonomous laws and goals?
- **Bullo / Leonard / Slotine:** controllability, observability, stability, contraction.
- **Lamport / Lynch / Milner / Hoare:** asynchrony, partial ordering, failures, consensus, deadlock.
- **Mora / Walczak / Bialek / Couzin:** data-driven statistical mechanics of real adaptive collectives.

The initial omission of transformer/RL ontology is intentional: first seek **substrate-independent laws**, then use transformers and RL as adversarial empirical tests.

### 3. Diversity is a vector, not a count

$`\mathbf D=(D_{representation},D_{factorization},D_{interaction},D_{geometry},D_{trajectory},D_{timescale},D_{objective},D_{memory},D_{operator},D_{substrate})`$

#### PGM diversity: dependency geometry

A probabilistic graphical model factorizes:

$`p(x_1,\ldots,x_n)=\frac{1}{Z}\prod_{a\in\mathcal F}\psi_a(x_a)`$

Diversity can lie in graph topology, factorization, factor order, latent structure, conditional independences, inference algorithm, or message algebra.

Two swarms with identical communication graphs can perform radically different computations because they propagate probabilities, constraints, proofs, counterexamples, utilities, gradients, or possible worlds.

**Key TTC problem:** find the decomposition that minimizes inference cost while preserving dependencies that matter. Discovering the right factorization may dominate simply adding tokens.

#### OT diversity: diversity depends on geometry

There is no geometry-free diversity:

$`D=D(\mu;\mathcal G)`$

Agents may be close semantically but far mechanistically, causally, functionally, or topologically.

Relevant families include Wasserstein, entropic OT, Gromov-Wasserstein, fused GW, unbalanced OT, Hellinger-Kantorovich/Wasserstein-Fisher-Rao, and causal/nested OT.

Gromov-Wasserstein is especially important for comparing systems with no natural component correspondence: LLM swarm ↔ neural population ↔ cell collective ↔ animal group.

#### Schrödinger bridges: trajectory geometry

Instead of only comparing endpoints:

$`Q^*=\arg\min_Q D_{KL}(Q\Vert R),\qquad Q_0=\mu_0,\ Q_T=\mu_T`$

The reference process $`R`$ defines what counts as a dynamically natural history. This yields **trajectory diversity** and **dynamical-prior diversity**.

A useful decomposition:

- **PGM:** dependency geometry.
- **OT:** state-space geometry.
- **Schrödinger bridge:** trajectory geometry.
- **Sheaves:** compatibility geometry.
- **Higher-order topology:** interaction geometry.
- **RG:** scale geometry.

### 3A. Active diversification: invent the distinctions the swarm is missing

**Proposed extension from the supplied swarm-diversification text.** Diversity becomes a controllable search process: detect consequential differences absent from the current collective, instantiate lineages that explore them, and maintain selective interfaces through which discoveries can recombine.

The upstream question is: **What kinds of difference are missing from the candidate population itself?** This extends the diversity vector beyond evaluating existing candidates to changing hypotheses, ontologies, representations, operators, scales, and interaction structures. A **Diversity Architect** is a proposed human or computational role in this loop, not a claim that its effectiveness has already been established.

#### Six levels of intervention

- **Hypothesis:** competing explanations, mechanisms, predictions, and counterexamples.
- **Ontology:** which entities, variables, relations, and objectives constitute the problem; introduce or revise these when the existing vocabulary hides relevant behavior.
- **Representation:** graphs, fields, operators, programs, topology, geometry, and causal models, with explicit translations and known information loss.
- **Search operator:** gradient search, evolution, novelty search, counterexample generation, and inverse design.
- **Scale:** atom → motif → lattice → material → device → environment; retain the dependencies required when moving between levels.
- **Interaction topology:** who communicates, when, in which direction, through which artifact, and with what admission and memory rules.

These intervention levels overlap the coordinates of Section 3; they are not independent scalar quantities to add into a universal diversity score.

#### Materials example: diversify the scientific question

Twenty agents with different prompts, models, temperatures, or personas may still share one pipeline: structure → simulation → scalar score. Proposed alternative lineages ask different questions of the same system:

- geometry → mode shapes and localization;
- topology → candidate protected responses, with protection tested under stated perturbations;
- dynamical operator → pseudospectrum and transient amplification;
- forcing and readout → resolvent-based input–output response;
- local defect → global susceptibility;
- interaction complex → higher-order modes and joint constraints;
- manufacturing process → the set of reachable structures.

A geometry-rich archive may still omit hysteretic, non-normal, topologically protected, defect-mediated, or history-dependent stress transmission. These are hypotheses and search branches to test, rather than labels that prove functional diversity.

**Operator boundary.** For a specified linearized dynamics, eigenvalues, eigenvectors, transient response, and the resolvent answer different questions. Non-normal dynamics can make eigenvalue-only analysis misleading; use a declared state-space norm and the actual forcing/readout. A symmetric conservative stiffness Hessian does not become non-normal merely by changing the description. This extends the susceptibility construction in Section 6A to suitable driven systems. [Embree and Trefethen, Pseudospectra Gateway](https://www.cs.ox.ac.uk/pseudospectra/) Section 6A pairs frequency-resolved resolvent response with finite-horizon controllability: diversify the intervention channels as well as the endogenous operator, because identical eigenvalues need not imply identical access.

#### Search ecologies and selective recombination

Maintain several communication regimes: tightly connected convergent groups, isolated explorers, counterexample-triggered exchanges, slow lineages preserving long-running hypotheses, and groups receiving artifacts from other scientific domains. Allow occasional recombination to produce new search ecologies.

The object being diversified is now the **search process and its social/computational organization**, not just its outputs. Interface contracts should record artifact type, assumptions, units, provenance, validation state, and permitted memory updates. A promising branch can share a tested mechanism without forcing every lineage to adopt its ontology or answer. Isolation also has costs: delayed correction, duplicated work, and incompatible conclusions.

#### Recursive diversification loop

**Search → detect redundancy → invent a missing distinction → branch → test → selectively recombine → consolidate → search again.**

1. Probe the existing swarm with common tasks, perturbations, and counterexamples; look for shared failures and near-identical response profiles.
2. Propose a missing variable, representation, mechanism, operator, timescale, or interaction structure. State what observation could distinguish it from the current approach.
3. Allocate a bounded exploratory budget and instantiate a lineage with genuinely different information, state, tools, or transformations.
4. Validate its predictions on held-out tests; preserve useful alternatives, revise failed assumptions, and retire or archive unproductive branches without erasing their provenance.
5. Recombine validated artifacts through selective interfaces, retaining minority alternatives where uncertainty remains. Consolidate results while leaving other degrees of freedom available.

A human can act as a **novelty operator**, asking “What distinction is missing?” For example: geometry-only search → stress-transmission mechanisms → resolvent and pseudospectrum branches → higher-order coupling. The intervention must produce a testable branch; renaming a persona is insufficient.

#### Consequential diversity: blind spots × sensitivity

**Diversity is a search instrument for discovering consequential distinctions that the current collective cannot yet express.** The goal is not maximal disagreement or maximal type count.

Operationalize this with a response profile for each lineage: changes in validated predictions, behavior, and failure modes under a common probe suite. Measure overlap, incremental behavior coverage, correlated errors, and improvement beyond the existing portfolio. Probe choice limits what can be inferred: identical responses on this suite do not prove global redundancy.

The attachment’s “impoverished Jacobian” is a useful metaphor. A literal Jacobian requires defined continuous coordinates, an observable, and a differentiable mapping. For discrete ontology changes, use matched interventions or finite comparisons instead. A candidate direction deserves exploration when it combines missing coverage with plausible scientific consequence, uncertainty reduction, or access to a new mechanism; raw sensitivity alone can reward instability or noise. Keep a small exploration allowance for distinctions whose importance cannot yet be estimated.

Susceptibility and observability identify hidden response directions; permeability identifies blocked evidence; curvature identifies candidate routing bottlenecks; higher-order structure tests missing joint constraints; typed operators test whether the collective can express and combine different kinds of computation.

#### Minimal experiment: active diversification versus more agents

Use one materials task family, a common initial information set, a frozen validation procedure, and the same total resource budget.

- **A. Independent sampling:** ordinary additional agents or candidates.
- **B. Persona diversity:** different roles and prompts with otherwise comparable capabilities.
- **C. Fixed-descriptor QD:** maintain high-quality candidates in predefined behavioral niches.
- **D. Adaptive diversification:** detect redundancy, propose a new ontology/representation/operator or search ecology, instantiate it, and retain branches that produce validated, experimentally distinct behavior.

MAP-Elites is a concrete anchor for the fixed-descriptor comparator: it maps high-performing solutions across user-chosen dimensions. This comparator does not imply that all quality-diversity research fixes descriptors or merely evaluates diversity after the fact. [Mouret and Clune, 2015](https://arxiv.org/abs/1504.04909)

**Primary endpoint:** unique, validated discoveries per total compute. Define discovery equivalence and validation thresholds before running; distinguish simulation-validated predictions from experimentally confirmed discoveries. Also report coverage of a fixed, externally assessed behavior space, task quality, robustness, failure rate, and time to first validated result. An adaptive method must not win by redefining its own evaluation niches.

Charge coordination, redundancy detection, branching, tools, simulations, and validation to the budget. Report tokens/FLOPs, wall time, monetary cost, and human time separately where they are not interchangeable. Give each arm equal validation access, repeat across seeds/tasks, and report uncertainty. If D receives human interventions, match human time across arms or report human-assisted and autonomous variants separately.

Ablate redundancy detection, ontology changes, operator changes, topology changes, and selective recombination. Useful controls include random branching, a frozen ontology, and type-label shuffling. Reject the hypothesis if the benefit vanishes at matched budgets, consists only of linguistic novelty, reflects validation leakage, or violates protected constraints.

**Proposed ScienceClaw/Buehler positioning:** “I diversify scientific swarms: identify dimensions that current representations and searches systematically miss, instantiate alternatives, and design selective interfaces that let validated discoveries recombine without prematurely collapsing the diversity that generated them.” This is a candidate role statement and experiment, not a commitment or a result.

### 4. A stricter theory of emergence

Require more than an interesting collective pattern.

**Coarse-grained autonomy:** there exists $`Z=R(X_1,\ldots,X_n)`$ with approximately closed dynamics:

$`R\circ F_{micro}\approx F_{macro}\circ R`$

**Predictive sufficiency:** $`Z`$ preserves substantial information needed for future prediction.

**Synergy:** the collective has predictive/computational information unavailable from components separately.

**Interventional robustness:** the macro-description survives meaningful microscopic perturbations.

Candidate:

$`\boxed{Emergence = compression + autonomy + synergy + interventional\ robustness}`$

Mori-Zwanzig supplies the warning:

$`\dot z(t)=f(z(t))+\int_0^t K(t-s)z(s)ds+\eta(t)`$

Hidden microscopic computation does not disappear merely because a coordinator summarizes it.

### 5. Alignment is multiscale

For collectives, alignment asks:

> **Do safe goals and constraints compose correctly across scales?**

If $`R:X_{micro}\to X_{macro}`$, safe microscopic evolution should map to safe macroscopic evolution without macro-safety concealing catastrophic microdynamics.

Failure modes include aligned individuals → misaligned collective; safe collective → unsafe subgroup; consensus → suppressed minority information; safe coarse model → dangerous hidden memory; and **synergistic intelligence → synergistic failure**.

Control theory contributes viable sets, observability, controllability, robustness and control energy. Distributed systems contributes asynchrony and partial failure. Game theory contributes heterogeneous objectives, coalitions, signaling and collusion.

### 6. Statistical mechanics of collective intelligence

The desired regime is not trivial particles:

$`N\to\infty,\quad \dim X_i\approx1`$

but:

$`N\text{ large},\quad \dim X_i\text{ huge},\quad F_i\text{ adaptive},\quad K_t\text{ adaptive},\quad G_i\text{ heterogeneous}`$

This is **many-body physics of many-body objects**.

A universality program should run common measurements across LLM swarms, animal/robot collectives, cellular collectives, neural populations, and adaptive game/economic agents: interaction order, synergy, predictive-state complexity, spectra, memory kernels, susceptibility, effective dimension, coarse-graining stability, control energy, and information propagation.

The prize is a **dimensionless phase diagram across substrates**, not another bespoke swarm benchmark.

### 6A. Five operational features of selective plasticity

These features turn the phase-diagram program into measurements: **susceptibility** asks what changes under a perturbation; **permeability** asks what crosses an interface; **graph curvature** describes a chosen communication geometry; **higher-order message passing** specifies which collective relations carry state and computation; **typed heterogeneous message passing** specifies the kinds of entities, relations, and transformations that can interact. They are coupled, but not interchangeable.

**Status:** the cited physical and mathematical constructions are established in their stated settings. Their use as a joint design language for TTC, agent ecologies, and multiscale alignment is a **proposed research program**, not an established substrate-independent law.

#### Susceptibility: which modes can be excited?

**Feature and role.** Susceptibility is an observable-specific response to a specified perturbation. In linear response, a frequency-dependent matrix can separate amplification, cross-talk, and delayed response:

$`\delta\langle z_a(\omega)\rangle=\sum_b\chi_{ab}(\omega)\,\delta u_b(\omega).`$

Here $`z_a`$ can be a local state, collective order parameter, task output, or protected invariant; $`u_b`$ is a calibrated intervention. Units are output units per input unit, not universally dimensionless. Equilibrium fluctuation–response relations require their physical assumptions; spontaneous variance alone is not a susceptibility measurement for an adaptive, driven agent system. [Kubo, 1957](https://doi.org/10.1143/JPSJ.12.570)

**Operational measurement.**

- Apply small positive and negative probes around the same baseline, repeat across seeds or trials, and estimate the response slope and uncertainty. Sweep amplitude to test linearity and frequency or delay to expose timescales.
- Resolve the input–output matrix across agents, modules, and coarse-grained levels. Normalize inputs and outputs with declared reference scales before comparing substrates.
- Measure the response during the probe and the residual change after it is removed. Reversible excitability, persistent plasticity, and memory retention are separate observables.

**Connection to spectral doping.** For constrained, stable quadratic mechanics, with force injection $`B`$ and readout $`C`$, the static response is $`\chi(0)=CH_c^{-1}B`$, where $`H_c`$ is the stiffness restricted to admissible nonzero modes. A soft mode matters only if the input excites it and the readout sees it. A Hessian alone cannot characterize arbitrary driven or non-normal dynamics.

**Resolvent and controllability Gramian: frequency versus finite-time access.** For a finite-dimensional continuous-time LTI model (or a validated local linearization held fixed during the probe), write

$`\begin{aligned} \dot x&=Ax+Bu,\qquad z=Cx+Du,\\ R_B(\omega)&=(i\omega I-A)^{-1}B,\qquad \chi(\omega)=CR_B(\omega)+D. \end{aligned}`$

Here $`A`$ generates endogenous dynamics, $`B`$ specifies intervention channels, $`C`$ specifies the readout, and $`D`$ is optional direct feedthrough. The input-to-state response $`R_B(\omega)`$ describes how interventions at each frequency are transmitted through the dynamics. The inverse exists when $`i\omega\notin\sigma(A)`$. Interpreting it as an attracting steady sinusoidal response for arbitrary initial states assumes $`A`$ is Hurwitz (all eigenvalues have negative real part); algebraic existence of the resolvent alone does not imply that stability.

By contrast, the **finite-horizon controllability Gramian** accumulates intervention access across a time interval:

$`W_c(T)=\int_0^T e^{At}BB^*e^{A^*t}\,dt,\qquad T>0.`$

The star denotes conjugate transpose (ordinary transpose for real matrices). No Hurwitz assumption is needed for finite $`T`$. For $`x(0)=0`$ and unconstrained square-integrable inputs, the states reachable at time $`T`$ with $`\int_0^T\|u(t)\|^2dt\le1`$ form an ellipsoid, possibly degenerate. Since $`W_c(T)`$ is positive semidefinite, the minimum input energy to reach $`x_f\in\operatorname{range}W_c(T)`$ is $`x_f^*W_c(T)^\dagger x_f`$. The pseudoinverse applies only on that reachable subspace; targets outside it are unreachable. For nonzero initial state, replace $`x_f`$ by $`x_f-e^{AT}x(0)`$. [Boyd, Controllability and state transfer](https://ee263.stanford.edu/archive/contr.pdf)

The infinite-horizon integral $`W_c(\infty)`$ converges when $`A`$ is Hurwitz; do not silently substitute it for a finite-horizon measurement. **Both the resolvent response and the controllability Gramian depend jointly on endogenous dynamics and input channels; neither is determined by the eigenvalues of** $`A`$ **alone.** Eigenvector geometry, non-normal amplification, and alignment with $`B`$ matter. Observable response also depends on $`C`$: observability is a separate question about which internal states can be distinguished from outputs, not the intervention-access question answered by $`W_c`$.

**Connection to selective plasticity.** Spectral doping can change $`A`$ and its accessible directions; opening an interface can change effective $`B`$ and, when internal coupling changes, $`A`$ too. Compare frequency-resolved gains, finite-time reachable directions, and protected-output response to distinguish these effects. This refines the susceptibility/permeability connection without equating message arrival with control. Declare the horizon, state/input/output scales, norms, and input-cost weighting: raw Gramian eigenvalues and resolvent gains depend on these choices, and quadratic input “energy” is not automatically physical work or compute cost. For nonlinear or adapting agents, validate the local model and re-estimate it across regimes; these LTI results are not universal laws of agent plasticity.

**Proposed intervention.** Tune prestress, coupling, damping, or computational update gates to increase response in a writable subspace while keeping protected outputs insensitive. Re-measure after consolidation: the desired change is selective accessibility, not indiscriminate gain.

**Limits.** Large response can indicate useful responsiveness, instability, or critical slowing down. It does not by itself establish learning, intelligence, criticality, or safety.

#### Permeability: what crosses which boundary?

**Feature and role.** Specify the transported quantity, boundary, direction, and driving condition. For low-speed fluid transport through a fixed porous medium, Darcy permeability is a material tensor:

$`\mathbf q=-\frac{\mathbf k}{\eta}\nabla p.`$

Here $`\mathbf q`$ is volume flux per area, $`\eta`$ dynamic viscosity, and $`\mathbf k`$ intrinsic permeability with units of length squared. Boundary conditions and averaging scale matter. Membrane solute permeability and magnetic permeability are different constitutive quantities, not alternative units of the same feature. [Lang et al., 2014](https://doi.org/10.1002/2014JB011027)

**Proposed computational analogue.** An agent/module interface has class-dependent admission, transmission, and retention rules. Define an operational passage fraction for a fixed probe class $`c`$ and horizon $`T`$:

$`\mathcal P^{(c)}_{B\leftarrow A}(T)= \frac{N^{(c)}_{A\to B}(T)}{N^{(c)}_A},\qquad N^{(c)}_A>0.`$

Count distinct injected probes in the denominator and those observed in the destination by the horizon in the numerator. This dimensionless fraction is a protocol-defined diagnostic, not a physical transport law. Separately record latency, throughput, directionality, provenance, and retention. A delivered message may never alter inference; estimate its causal effect on downstream outputs with paired interventions rather than equating arrival with influence.

**Operational measurement.** Inject tagged evidence, constraints, or counterexamples at one boundary under matched load; track unique arrivals and losses at subsequent boundaries. Test evidence and noise separately, measure both directions, and distinguish transmission into working state from admission to persistent memory.

**Proposed intervention.** Open selected interfaces during exploration, use validation or provenance-sensitive gates before consolidation, and keep unrelated invariant-bearing modules insulated. This connects permeability to routing/control $`\Pi`$, environment-mediated couplings, and the write/hold cycle.

**Limits.** Greater permeability can spread useful evidence, correlated errors, or destructive cross-talk. Signals may be copied or transformed, so there is no assumed conservation law for “information flux.” In physical soft media, the drive can deform the pores and change permeability itself; fixed-coefficient Darcy behavior can fail. [Rosti et al., 2020](https://arxiv.org/abs/1902.02505)

#### Graph curvature: where does communication become geometrically constrained?

**Literature anchor.** “Bronstein” here refers to the work of **Jake Topping, Francesco Di Giovanni, Benjamin Chamberlain, Xiaowen Dong, and Michael Bronstein** on bottlenecks and oversquashing. Their Balanced Forman curvature links sufficiently negative edge curvature to bounds on message sensitivity under specified MPNN and graph assumptions, and motivates curvature-guided rewiring. [Topping et al., ICLR 2022](https://arxiv.org/abs/2111.14522)

**Feature and observable.** There is no single universal graph curvature. For example, Ollivier–Ricci curvature compares local transition measures by optimal transport:

$`\kappa(i,j)=1-\frac{W_1(m_i,m_j)}{d(i,j)}.`$

The distance $`d`$, neighborhood measures $`m_i`$, weights, and any random-walk idleness must be specified. This normalized coefficient differs from Forman and Balanced Forman constructions; its numerical value cannot be transferred between definitions without analysis. It also differs from curvature of an embedding, a loss landscape, or a Fisher metric. [Ollivier, 2009](https://arxiv.org/abs/math/0701886)

**Operational measurement.** Report the curvature distribution and its location relative to task-relevant source–target routes, then test actual influence: Jacobian blocks $`\partial h_v^{(L)}/\partial h_u^{(0)}`$ in differentiable models, or controlled probe effects in an agent ecology. Pair this with cut capacity, latency, bandwidth, and task performance; a negative edge is a candidate bottleneck, not a complete diagnosis.

**Proposed intervention.** Compare fixed topology with reweighted routing and budget-matched rewiring. Add alternate routes around confirmed bottlenecks or change aggregation where compression occurs. Keep the **data/physical graph** separate from a learned **communication graph**: a computational shortcut need not assert a new physical interaction.

**Limits and invariants.** Preserve forbidden links, causal order, locality, resource budgets, and protected module boundaries. Oversquashing is loss of influence through compression; oversmoothing is loss of distinction between representations. Maximizing curvature is not a universal remedy for either. The cited graph results do not automatically extend to asynchronous LLM agents, directed weighted networks, or higher-order complexes; those require their own definitions and tests.

#### Higher-order message passing: make collective relations computational objects

**Literature anchor.** The relevant reference is **Mathilde Papillon**. Papillon et al.’s survey organizes message-passing topological neural networks; her **TopoTune / Generalized Combinatorial Complex Neural Networks (GCCNs)** work provides a concrete architecture framework. [Papillon et al., survey](https://arxiv.org/abs/2304.10031) · [Papillon et al., TopoTune](https://arxiv.org/abs/2410.06530)

**Feature and role.** Distinguish a joint relation among three or more entities from several independent pairwise links. A group constraint $`\psi_a(x_a)`$ from the PGM section can be retained as a factor/hyperedge with its own state and update. For topological domains, choose the representation deliberately:

- **Hypergraph:** arbitrary group membership.
- **Simplicial complex:** a simplex includes all its faces; this closure is an assumption.
- **Cell complex:** cells attach along boundaries, including structures such as polygonal faces.
- **Combinatorial complex:** sets equipped with an order-preserving rank, without requiring simplicial closure. Rank is not generally group size minus one.

These are different inductive biases, not interchangeable names for a dense graph. [Papillon et al., survey](https://arxiv.org/abs/2304.10031)

**Message architecture.** Place features on the relevant nodes, edges, groups, or cells; select incidence/adjacency neighborhoods; compute messages within each neighborhood; aggregate across neighborhood types and update the cell state. TopoTune allows neighborhood-specific processing on graph expansions while preserving the higher-order entities and neighborhood structure. Thus higher-order computation can be implemented through a suitable incidence/Hasse graph; a bare clique projection that discards group identity is not equivalent. [Papillon et al., TopoTune](https://arxiv.org/abs/2410.06530)

**Operational measurement.** Record the interaction-order/rank distribution, number of active cells, incidence sparsity, message dimensions, and compute cost. Ablate group states or high-order factors; compare against pairwise, clique-projected, and incidence-encoded baselines at matched budgets. Use tasks whose joint constraints matter, not only graph classification scores.

**Proposed intervention.** Let TTC selectively activate a joint factor or temporary coalition when pairwise coordination fails, then consolidate useful group-level memory. Test joint perturbations and predictive synergy, while checking whether simpler pairwise dynamics plus latent state explain the same effect.

**Limits.** Higher-order representation does not prove irreducible causal interaction or superior reasoning. Nonadditive responses can arise from nonlinear pairwise systems. Lifting every clique into a cell can explode cost or impose unjustified interactions. Factor order, cell rank, number of message-passing hops, and the algebra of messages are separate design choices.

#### Typed heterogeneous message passing: what kinds of computation can interact?

**Feature and role.** Extend polychromicity into an operational fifth axis: assign semantic node types, relation types, and type-conditioned transformations. A color is consequential only when it changes accessible state, information, operators, or interface behavior.

**Literature anchor.** Heterogeneous Graph Transformer (HGT) is by **Ziniu Hu, Yuxiao Dong, Kuansan Wang, and Yizhou Sun**. It factors attention and propagation using source-node type, edge type, and target-node type, enabling typed representations with parameter sharing. It is a concrete architectural precedent, not evidence that role-labeled LLM swarms automatically gain the same benefits. [Hu et al., WWW 2020](https://arxiv.org/abs/2003.01332)

**Schematic proposed abstraction, not the exact HGT equations:**

$`m_{u\to v}^{(\ell)}= \phi_{\tau(u),\,\rho(u,v),\,\tau(v)} \big(h_u^{(\ell)},h_v^{(\ell)},e_{uv}\big),\qquad h_v^{(\ell+1)}= \psi_{\tau(v)} \big(h_v^{(\ell)},\operatorname{AGG}_{u\in N(v)}m_{u\to v}^{(\ell)}\big).`$

Here τ identifies node types and ρ relation types. The representation, aggregation, and update must respect each interface’s data and validity requirements.

**Do not conflate uses of color.** Semantic entity/role types differ from Weisfeiler–Leman refinement colors, random identifiers used for symmetry breaking, and heterophily (a relation between connected nodes’ labels or attributes). None alone establishes functional diversity.

**Petar Veličković reference boundary.** Sterner, Su, and Veličković’s *Commute-Time-Optimised Graphs for GNNs* uses prior-aware rewiring, including same-color Cayley clusters. It supports selective communication between privileged node pairs; it is distinct from HGT’s type-conditioned operators. It remains a plausible candidate for the earlier “colored” reference, not a confirmed identification of the intended paper. [Sterner et al., 2024](https://proceedings.mlr.press/v251/sterner24a.html)

**Proposed agent ecology.** Give generators candidate-producing operators; catalysts translation/recombination operators; discriminators validation and counterexample operators; tools executable interfaces; and memory nodes provenance-aware read/write rules. Hypotheses, datasets, models, simulations, and constraints can themselves be typed objects. Distinct names or personas do not guarantee distinct computation; verify interventions and response profiles.

**Ontology plasticity.** Fixed types organize a known problem. Active diversification can propose a new type, split or merge an existing one, or revise a relation/interface when a missing distinction becomes testable. Version the schema, preserve provenance and protected invariants, and revalidate translations. This extension is a hypothesis, not a feature established by the cited HGT result.

**Operational measurement and controls.** Compare a shared-operator baseline, type labels with shared operators, genuinely type-conditioned operators, and shuffled-type controls, with matched parameter/compute/message budgets and information access. Measure held-out task utility, behavior coverage, transfer, interference, type-specific susceptibility, and class-dependent passage fractions. Test whether improvements survive removing persona labels and whether a branch adds a new causal response rather than prose variation.

**Connection to the other axes.** Types specify what may interact and how; permeability controls admission; curvature describes route geometry; higher-order structure preserves joint entities and constraints; susceptibility measures the resulting response. A heterogeneous graph can remain pairwise, while a higher-order complex can carry typed cells. More message-passing hops are not higher-order interaction.

#### Joint protocol: open, route, reorganize, consolidate

**Proposed feature record:** at each scale and phase, store the normalized response matrix, class-specific passage fractions, a fully specified curvature map, higher-order architecture/ablation statistics, and the typed schema with type-conditioned operator/control results. Track ontology versions and lineage response profiles. Keep spectra, memory retention, task performance, cost, and invariant violations alongside them. These form a profile rather than a single intelligence score.

1. **Baseline:** name writable degrees of freedom and protected invariants at micro-, meso-, and macro-scales; record topology, state, and probe conditions.
2. **Open:** adjust susceptibility and interface permeability while holding topology fixed, to distinguish changed dynamics from changed structure.
3. **Route and reorganize:** test rewiring, higher-order activation, and typed operators separately and jointly, with matched communication/compute budgets. If existing distinctions cannot express the relevant response, invoke the diversification loop in Section 3A and test a new ontology or operator family.
4. **Consolidate:** remove the drive, close selected gates, and measure retention, recovery, interference with old tasks, and cross-scale invariant drift.
5. **Falsify:** reject a claimed benefit if it disappears under matched-budget controls, depends on unmeasured leakage, or improves a macro-score by violating protected microscopic constraints.

The research question is whether these jointly measured features predict **where useful plasticity can occur without destroying invariant structure**, and whether that prediction survives changes of scale and substrate.

### 7. Operator versus operand scaling

- **Operand scaling:** generate more candidate states.
- **Operator scaling:** deploy better transformations of states.
- **Meta-operator scaling:** change which transformations are composed, routed, or activated.

Best-of-N is mostly operand scaling. Reflection introduces operator scaling. Tool selection, topology rewiring, decomposition discovery, and strategy selection approach meta-operator scaling.

**Ontology/search-space scaling:** introduce or revise the entities, relations, observables, and distinctions over which operators act. Active diversification can alter the candidate space as well as the search rule. This is a proposed further design axis; it earns its cost only when it yields validated capabilities unavailable from more sampling within the old formulation.

### 8. Substrate diversity

A PCB shows why an abstract communication graph is insufficient. It simultaneously has netlist topology, geometric embedding, electromagnetic coupling, thermal coupling, mechanical/material structure, and manufacturing constraints.

Distinguish:

$`D_{algorithmic}\qquad D_{substrate}`$

plus **latent interaction diversity**: coupling through fields, heat, shared resources, timing, caches, ground, memory, or environment without explicit message edges.

The Andersonian lesson: substrate couplings can create effective computations absent from the abstract algorithm.

### 9. Materials as writable computation

The materials-science endpoint is not "maximize soft modes." Engineer:

$`\boxed{soft\ writable\ modes\;|\;spectral\ guard\ band\;|\;stiff\ load\!\text{-}\!bearing\ modes}`$

For tangent stiffness/Hessian:

$`Hv_k=\lambda_kv_k`$

and force $`f`$:

$`\delta x=H^{-1}f=\sum_k\frac{v_k^Tf}{\lambda_k}v_k`$

Small-$`\lambda`$ modes are highly excitable. The objective is **selective softness**, not global floppiness.

#### Six principles

1. **Soft adaptive subspace:** inputs overlap strongly with selected quasi-localized writable modes.
2. **Stiff backbone:** a spectral gap protects load-bearing structure.
3. **States of self-stress:** carry tension without consuming writable degrees of freedom.
4. **Nonlinear barriers:** plasticity, bistability, or rest-length changes create stable learned basins.
5. **Anneal to learn, quench to remember:** permit remodeling during training, then freeze it.
6. **Consolidation:** previously writable modes stiffen while new modes become accessible.

Desired behavior:

$`\lambda_a^{write}\ll\lambda_a^{stored}`$

#### Prestress as addressing

$`H_{eff}=H_{elastic}+H_{geometric}(\sigma)`$

Changing stress can rotate eigenvectors and shift eigenvalues:

$`\sigma_1:\ v_3\text{ soft}\to\text{write A}`$

then

$`\sigma_2:\ v_3\text{ stiff},\ v_7\text{ soft}\to\text{write B without erasing A}`$

This is **stress-controlled spectral addressing**, almost a mechanical memory bus.

Frustration supplies many metastable basins and can encode sequence:

$`A\to B\neq B\to A`$

### 10. Spectral doping

> **Do not train the final deformation. Train the material's modal accessibility landscape.**

Inputs change which modes are accessible; relaxation explores them; annealing modifies the energy landscape; consolidation closes them again.

Quality-diversity search can maintain niches for localized-soft-mode memory, self-stress memory, frustration memory, kink/soliton memory, topologically protected memory, and plastic-rest-length memory.

A schematic objective:

$`J=\alpha C_{write}+\beta C_{memory}+\gamma R_{robustness}+\delta D_{modes}-\eta C_{crosstalk}-\zeta P_{failure}`$

### 11. Unifying principle

Across agent swarms, PGMs, Schrödinger bridges, sheaves, RG, control systems and mechanical lattices, the same meta-question appears:

> **How can a complex system remain plastic enough to absorb new information while preserving enough invariant structure that learning does not destroy computation already encoded?**

This motivates a working conjecture, rather than a definition or measured identity:

$`\boxed{Intelligence\approx selective\ plasticity\ under\ multiscale\ invariants}`$

An interesting system can:

1. expose the right degrees of freedom to perturbation,
2. route information into them,
3. reorganize internal structure,
4. consolidate useful changes,
5. preserve previously valuable organization,
6. reopen different degrees of freedom when the environment changes,
7. invent and test new distinctions when the existing representation cannot expose those degrees of freedom.

### 12. Research questions

- Can **modal accessibility** be abstracted across mechanical lattices, neural dynamics, and agent swarms?
- Is catastrophic forgetting analogous to losing a mechanical spectral guard band?
- Can alignment be preservation of a viable macro-manifold under learning and coarse-graining?
- Can synergy predict when higher-order agent interactions outperform pairwise message passing?
- Can susceptibility, interface permeability, graph curvature, higher-order activation, and typed operators jointly predict useful plasticity better than spectra or compute budget alone?
- Does adaptive diversification produce more unique, validated discoveries per total compute than independent sampling, persona diversity, and fixed-descriptor QD?
- Which missing distinctions deserve a new lineage, and can consequential blind spots be identified without rewarding noise or merely renaming existing behavior?
- When should a collective revise its type system or ontology, and which interface contracts preserve meaningful recombination across incompatible representations?
- What benefit remains when human novelty interventions, validation access, and coordination costs are matched across experimental arms?
- Which response and transport features survive coarse-graining, and which must be re-estimated because the effective dynamics acquire memory?
- Can Mori-Zwanzig memory quantify what coordinators lose when compressing agent trajectories?
- Can GW reveal structural equivalence across biological and artificial collectives?
- Can Schrödinger bridges preserve diverse solution paths without premature consensus?
- Can quality-diversity search discover qualitatively different **computational phases** rather than merely optimize score?
- Is there an RG notion of a **relevant reasoning variable**?
- Can prestress-like control variables dynamically expose and close computational modes in artificial agents?
- What is the agent-ecology analogue of a **state of self-stress**?
- Which dimensionless quantities place fish, tissues, neural populations, metamaterials, and LLM swarms on a common phase diagram?

> **North star:** Build a substrate-independent theory of systems that can repeatedly open degrees of freedom for learning, route novelty into them, and then consolidate the result without destroying the invariants that keep the larger computation coherent.
