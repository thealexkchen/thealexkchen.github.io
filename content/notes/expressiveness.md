# Expressiveness

**Heterophilic Graph Learning**

temporal hetereophilic graph convolutional network (THEGCN)

Ternary logic

multi-valued logic

tensors (pedro)..

You’re basically asking for a single pictographic spellbook that can talk to cells, controllers, and neural nets without losing meaning. The closest thing is a **typed, colored, operadic hypergraph** that fuses five mathematical dialects: symmetry, information geometry, optimal transport, categorical compositionality, and non-Euclidean message passing. Think “one graph to rule them all,” but with taste.

## The proposal: a Polychrome Operadic Hypergraph (POH)

**Nodes (typed objects)**

- **State manifolds** X (geometry of configurations), **distribution objects** \mathcal P(X), **policies/controllers** \Pi, **energies/free energies** \mathcal F, **observations/sensors** Y, **symmetry groups** G, and **relational domains** \mathcal G (graphs/meshes/tissues).

**Hyperedges (relations with semantics)**

1. **Equivariance edges** *(Cohen, Bronstein)*

  Type: G \circlearrowright (X,\Phi). Constraint: f(g\!\cdot\!x)=\rho(g)f(x).

  Role: bakes in invariances so structure transfers across viewpoints, modalities, or species.

2. **Information-geometric edges** *(Nielsen)*

  Type: (\mathcal P(X), g_{\text{Fisher}}, D). Dynamics: natural gradient flows \dot\theta = -g^{-1}\nabla_\theta \mathbb{E}[\ell].

  Role: gives a metric and divergence so “learning” and “homeostasis” are the same geometric move.

3. **Transport edges** *(Peyré)*

  Type: couplings \gamma \in \Pi(\mu,\nu) with cost c(x,y) and optional entropic regularization.

  Role: aligns distributions across domains (tissue → organoid, simulation → robot) in a principled way.

4. **Compositional (operadic) edges** *(Spivak)*

  Type: operad/monoidal wiring diagrams; functors between typed diagrams.

  Role: lets you assemble subsystems (ion channels → cells → tissues → organisms; sensors → estimators → controllers) with guaranteed interface consistency.

5. **Sheaf/message-passing edges** *(Bronstein et al.)*

  Type: local sections with consistency maps; GDL on graphs/manifolds.

  Role: lifts local laws to global behavior on non-Euclidean domains (embryos, connectomes, supply chains).

**Color legend (semantics, not aesthetics)**

- **Blue** = symmetry/Equivariance (Cohen/Bronstein)
- **Red** = metric/divergence/Information geometry (Nielsen)
- **Green** = coupling/Optimal transport (Peyré)
- **Purple** = composition/functors/Operads (Spivak)
- **Gold** = control/free-energy/thermo objectives (bridges biology ↔ cybernetics)
- **Graph-gray** = substrate topology (meshes, tissues, circuits)

## Why this helps transfer learning across bio/cybernetics/intelligence

- **Equivariance** lowers sample complexity when environments change but symmetries persist.
- **Information geometry** makes adaptation coordinate-free; your updates don’t break when you reparameterize biology or swap model families.
- **Optimal transport** provides a canonical map between distributions, so knowledge moves with a minimal distortion certificate.
- **Operadic compositionality** preserves interfaces: swap a biochemical module for a learned controller and the wiring diagram still type-checks.
- **Sheaf/GDL** keeps locality honest: laws that are true in patches stay consistent when glued on complex domains.

## Tiny cross-domain sketch

- **Biology:** nodes for cell states X, fate distributions \mathcal P(X), morphogen flows; green edges align wild-type vs. perturbed tissues; red edges do natural-gradient adaptation of GRN parameters; blue edges enforce rotational/scale symmetries in morphodynamics; purple edges compose cell→tissue→organ modules.
- **Cybernetics:** observations Y, belief q(\theta), controller \pi; gold objective is free energy or control cost; red edges give natural-gradient policy improvement; purple edges wire estimator→controller→plant.
- **AI:** graph domain for scenes or molecules; blue edges impose SE(2/3) or permutation equivariance; green edges align simulation and real data; red edges for curvature-aware optimization on the parameter manifold.

## Where each person fits on the hypergraph

- **Taco Cohen:** blue edges (group actions, equivariance priors).
- **Michael Bronstein:** blue + gray + sheaf/message passing on non-Euclidean domains.
- **Frank Nielsen:** red edges (Fisher metrics, divergences, natural gradients).
- **Gabriel Peyré:** green edges (OT couplings, barycenters, domain alignment).
- **David Spivak:** purple edges (operads, functors, wiring diagrams, compositional semantics).
- **Geometric Information Theory:** the red-and-gold spine that turns “learning,” “inference,” and “homeostasis” into the same geometric story.

## Minimal formal spec you can implement

A **POH** is \mathcal H=(V,E,\tau,\chi,\mathcal C) with

- V: typed nodes (state manifolds, distributions, controllers, groups, graphs),
- E: hyperedges carrying one of the five semantics above,
- \tau: typing for nodes/edges (operadic signatures),
- \chi: color map giving invariants/metrics/costs,
- \mathcal C: coherence laws (equivariance commutation, sheaf consistency, functoriality, metric compatibility).

You get transfer by choosing a **functor** F:\mathcal H_{\text{source}}\to\mathcal H_{\text{target}} that preserves colors and types (pushforward measures via OT, pushforward symmetries via group homomorphisms, pullback metrics via information geometry). If F is structure-preserving, your learned modules move with proofs instead of vibes.

**Bottom line:** the “most colorful hypergraph” is a **typed, operadic, information-geometric hypergraph with equivariant constraints and optimal-transport couplings**. It’s not cute; it’s compressive. If you insist on a name, call it the **GIFT Hypergraph**: **G**eometric **I**nformation, **F**unctorial, **T**ransport. It speaks biology, cybernetics, and intelligence without dumbing any of them down.

Alright, let’s bolt it on. “Polychromic Objectives for RL” gives you a principled way to keep multiple winning behaviors alive instead of collapsing into one boring trick. Here’s how it slots into the **Polychrome Operadic Hypergraph (POH)** we sketched.

## Add this layer: Polychromic Set-Objective

**What the paper does in one breath:** optimizes over a **set of trajectories** (set-RL) with an objective that jointly rewards success and **diversity**, implemented via a PPO variant with vine sampling. Net effect: higher pass@ coverage, less entropy collapse, better robustness under perturbations.

### New node and edge types

- **Node:** S = Set[τ]

  A typed node representing a set of independently sampled trajectories from a policy.

- **Edge (Gold-Polychrome):** Φ\_polychrome : S → [0,1]

  The **set objective** J(S)=\text{Reward}(S)+\lambda\,\text{Diversity}(S) that backpropagates a **shared advantage** to encourage exploration even when some members aren’t yet high-reward. This mirrors the paper’s definition and training trick.

- **Edge (Green-OT kernel for diversity):** define diversity via an **OT or barycenter distance** between trajectory distributions inside S, optionally entropic-regularized so it’s stable and cheap. This plugs Gabriel Peyré straight into the diversity term.
- **Edge (Red-Info-Geo):** measure trajectory dissimilarity with **f-divergences** or **Fisher-Rao** distances over policy-induced path measures. Natural gradients keep updates coordinate-free and stop “mode evaporation.”
- **Edge (Blue-Equivariance constraints):** require **coverage across group orbits**. Diversity isn’t just noise; it must span transformations you care about (SE(2/3), permutations, etc.), so transfer survives viewpoint/task shifts.
- **Edge (Purple-Operadic wiring):** treat S as an object in a **monoidal category of sets-of-runs**. Your system diagram now composes “sample-k, score-set, update policy” as a typed subcircuit, reusable across biology, cybernetics, and AI.
- **Edge (Gray-Sheaf/message passing):** the paper’s **vine sampling** corresponds to a branching rollout tree; represent it as a sheaf on the trajectory tree so local rollout scores glue into a global set score consistently.

### Compatibility with the rest of the stack

- **Cohen/Bronstein (symmetry):** bake group actions into the sampler and the diversity term so you preserve multiple **symmetry-distinct** strategies, not just jittery token-level entropy. This directly counters RLFT **entropy collapse** at the semantic/trajectory level the paper complains about.
- **Nielsen (information geometry):** pick the red metric for the diversity kernel; optimize with natural gradients over the policy manifold to keep multi-modal support intact.
- **Peyré (OT):** map pretrained vs fine-tuned **set distributions** with Wasserstein couplings; regularize the polychrome objective toward **mode coverage** rather than mode chasing.
- **Spivak (operads):** the “polychrome PPO” block is just an **operadic component** you can plug into any larger wiring diagram (cell → tissue controller; estimator → controller → plant), with typed interfaces.
- **GIT spine:** free-energy or control objectives sit alongside the polychrome set objective; your gold layer now supports both **stability** and **exploration-coverage** in one grammar.

### How this helps transfer across domains

- **Biology:** keep multiple morphogenetic strategies alive during policy tuning for regeneration or cell-fate control; evaluate success at the **set level** so rare but crucial trajectories survive.
- **Cybernetics/control:** optimize for **best-of-n deployment** behavior explicitly (what the paper calls pass@-style improvements), which is how real robots and controllers often get used.
- **Intelligence/LLMs:** prevents fine-tuning from sanding off reasoning modes; improves **coverage under multiple attempts**, exactly the empirical claim in the paper.

### Minimal patch to the POH spec

- Extend the color map with **Gold-Polychrome** for set objectives.
- Add functor F that pushes a **pretrained policy hypernode** to a **set-RL hypernode**: it preserves blue symmetries, transports distributions (green), and measures diversity on the red manifold.
- Training loop = an operadic rewrite rule: replace PPO with Polychrome-PPO subgraph; sampling edge becomes **vine sampling**; advantage edge becomes **shared set-advantage**.

Short version: your hypergraph now has a first-class object for **sets of solutions** and a multicolor objective that **pays for diversity** on purpose. It’s exactly the missing piece to keep transfer alive when you fine-tune smart systems instead of turning them into single-trick ponies.

===

You picked a good one. This paper is basically:

> “Your beloved GNN expressivity theorems are mostly vibes once you leave the Platonic realm and touch an actual optimizer.”

I’ll walk through the main pieces so you don’t have to parse 37 pages of theorem-stare.

---

### 1. What the paper is doing in one sentence

They replace **binary “can/can’t” expressivity** with a **continuous “how hard is this task for this architecture?”** measure called **Message Passing Complexity (MPC)**, built from a *probabilistic*, lossy variant of the Weisfeiler–Leman test (lossyWL). That measure:

- Recovers all the usual impossibility results (like WL expressivity),
- But also explains over-squashing, under-reaching, virtual nodes, cycle-aware architectures, etc.,

  in a way the classic theory doesn’t.

---

### 2. Setup: what objects they care about

They formalize everything in a neat little universe:

- Graph G = (V_G, E_G, X) with node features X_v.
- Node-level tasks f_v(G)\in\mathbb{R}^k (e.g. classify node, output source feature, count something near v).
- Standard MPNNs: hidden states h^l_v, messages from neighbors, aggregate (sum/mean) and update with MLPs.

  They distinguish:

  - An **architecture** M: who talks to whom.
  - A **model** M \in \mathcal M: that + actual parameters / functions.

They also define the **influence matrix** I, the normalized adjacency with self-loops, and its powers I^L. Entry (I^L)\_{vu} is the random walk probability of reaching u from v in L steps, and they note this is tied to gradient flow and over-squashing.

---

### 3. Their beef with classic iso-expressivity

“Iso expressivity” = the usual WL-style question:

> Given an architecture and an iso test α (like 1-WL), can it distinguish at least all graph pairs that α can?

Formally:

- “At least as expressive as α” means:

  if the model separates two graphs, α must also separate them.

- “At most as expressive” means the opposite implication.

They argue this framework has two fatal issues:

1. **Binary, idealized world**
  - Proofs assume:
    - Injective MLPs
    - Unbounded depth
    - Lossless message passing so every node can “see” the whole graph.
  - Real GNNs: finite depth, over-squashing, over-smoothing, under-reaching, and SGD that would like to go lie down.
2. **Task-agnostic, worst-case orientation**
  - Iso expressivity cares about “distinguish *all* non-isomorphic graphs.” That’s basically the *hardest* possible task.
  - But most real tasks are “aggregate local things” or “detect some motif,” and 1-WL is already enough for almost all graphs in standard benchmarks like ZINC.

So expressivity gives:

- Upper bounds (“this architecture can’t possibly solve X”) that are sometimes relevant.
- Almost no guidance about:
  - Why two architectures with the *same* expressivity perform very differently.
  - Why more expressive ones sometimes do worse.
  - How hard a task is *relative* to another.

---

### 4. Step 1: a WL-based but still binary “complexity” (WLC)

They start by defining when one function’s output is “enough information” to deduce another:

> α(x) ⊨ β(x) if whenever α(x) = α(x′), then β(x) = β(x′).

> i.e. from α(x) you can uniquely recover β(x).

Then they define **WLC**, a WL-based complexity:

- For a task f_v on a graph G, and an L-layer MPNN architecture:
  - If the WL color WL^L_v(G) does *not* contain enough information to deduce f_v(G), complexity is ∞.
  - Otherwise, complexity is 0.

So WLC is:

- 0 if the task is *theoretically solvable* via WL-style information after L rounds;
- ∞ if not.

Useful to connect with classical expressivity, but still fully **binary** and still assumes **lossless WL** propagation. No gradient death, no bottlenecks, nothing.

---

### 5. Step 2: making WL lossy (lossyWL)

This is the main trick.

They build a **probabilistic WL**, called **lossyWL**, that explicitly encodes the idea that messages may get lost, especially through bottlenecks / long distances.

Mechanism:

- They use that random-walk probability (I^L)\_{vu} as a hardness proxy: low probability = hard to get info from u to v.
- In lossyWL:
  - Each message from u to v at iteration l is

    m^l_{u\to v} = Z^l_{uv} \cdot \text{lossyWL}^{l-1}\_u

    where Z^l_{uv} \sim \text{Bernoulli}(I_{vu}).

  - So it’s randomly dropped with probability 1 - I_{vu}.
- The node’s color at step l is

  \text{lossyWL}^l_v = \text{HASH}\big(m^l_{v\to v}, \{m^l_{u\to v} : u\in N(v)\}\big).

So the WL color becomes a **random variable** depending on which messages survived.

This is a stylized model of real GNNs where:

- Messages over long distances / through high-degree bottlenecks have smaller effective impact,
- Gradients from far-away nodes vanish,
- Over-squashing can be framed in terms of tiny random-walk probabilities.

---

### 6. Step 3: define Message Passing Complexity (MPC)

Now they extend the “α(x) ⊨ β(x)” idea to **probabilistic** α:

- α is now lossyWL with randomness over seeds s.
- They define the probability that from α(x) you can deduce β(x) *uniquely*, over all seeds and all x′ that might collide.

Finally, they define:

\text{MPC}\_M(f_v, G) = -\log P[\text{lossyWL}^L_v(G) \;\vDash\; f_v(G)].

Interpretation:

- If with high probability the lossyWL colors at v still contain enough info to deduce the task output, MPC is **small**.
- If with low probability they do, MPC is **large**.
- If it is *impossible* to deduce f_v from any model in the architecture family, MPC is **∞**.

So MPC is a **continuous hardness measure**:

- Low MPC: “this architecture can reliably get the needed information to v even with lossy passing.”
- High MPC: “needs lots of low-probability messages over bottlenecks; training will suffer.”
- ∞ MPC: “even in magical ideal conditions, this architecture can’t represent the task at all”

  (same as classical expressivity impossibility).

That’s the core definition.

---

### 7. Theoretical properties: why MPC isn’t just vibes

They prove a bunch of things to show MPC is sensible and strictly stronger than old expressivity.

#### 7.1. MPC recovers all iso-expressivity impossibilities

- Theorem 4.6 & Lemma 4.7:

  MPC is **∞ if and only if** the architecture cannot represent the function at all (no model in the family can get it right everywhere).

- By choosing the **iso test itself as the task** (e.g. WL colors), you recover all the usual “this architecture is less expressive than WL / subgraph-WL / whatever” results.

So MPC **subsumes** iso-expressivity: where old theory gives impossible, MPC gives ∞; elsewhere, it gives a *number*.

#### 7.2. MPC respects “harder task ≥ easier task”

If f is more fine-grained than g (f refines g; from f you can deduce g), then

\text{MPC}\_M(f_v, G) \ge \text{MPC}\_M(g_v, G).

Makes sense: exact cycle count ≥ “is there any cycle”.

#### 7.3. MPC is compositional

If you solve f and g jointly (concatenate outputs), complexity is at most the sum:

\text{MPC}\_M(f_v \Vert g_v, G) \le \text{MPC}\_M(f_v, G) + \text{MPC}\_M(g_v, G).

So multi-task can be cheaper than separate training if tasks share information.

#### 7.4. MPC lower bounds via random-walk probability (over-squashing)

They tie MPC directly to the random-walk probability:

- If the task output at v **depends on** information from some node u, they show (informally)

  \text{MPC}\_M(f_v, G) \;\ge\; -\log (I^L)\_{vu}.

So:

- If random-walk probability from v to u in L steps is tiny, MPC is large.
- Which formally captures the intuition:
  - Low random-walk probability → v receives little gradient from u → over-squashing.

They also get standard “under-reaching” as a corollary: if the graph distance from u to v exceeds the number of layers, MPC is ∞ because the architecture literally cannot get messages that far.

---

### 8. Experiments: three canonical tasks where MPC beats iso-expressivity

They set up three categories of tasks, measure their theoretical / simulated MPC, and compare that to actual performance of different architectures (GCN, GIN, GraphSAGE, CIN, FragNet, GSN, GCN with virtual node, etc.).

#### 8.1. Task 1: retain initial node features (test over-smoothing)

Task: f_v(G) = X_v.

- This is the trivial “remember your own input” task.
- Over-smoothing makes this unexpectedly hard in deep GNNs.

Findings:

- The WL-based WLC complexity is always 0 for this task:
  - WL can in principle distinguish nodes and remember their initial tags for any depth.
- MPC grows at least linearly with depth L for random r-regular graphs.
- Empirically:
  - As you increase layers, test accuracy drops,
  - MPC increases,
  - Spearman correlation between MPC and performance is −1 for most architectures.
- CIN & GraphSAGE with strong residuals stay fine; their implementations defeat over-smoothing.

So iso-expressivity says “fully solvable, 0 vs ∞,” while MPC mirrors the actual “deeper = harder” curve.

#### 8.2. Task 2: propagate from a source node u to a target v at distance D

Task: f_v(G) = X_u, u is a marked source D hops away.

This isolates **long-range dependencies, over-squashing, under-reaching**.

They prove:

- For standard MPNNs, MPC grows at least like D·log(r) on random r-regular graphs.
- For a **GCN with a virtual node** (GCN-VN), MPC is only O(\log n).

Interpretation:

- Standard message passing must push info along paths of length D; bottlenecks kill probability → high MPC.
- A virtual node makes everyone connect through a central hub so distances collapse and complexity scaling changes from O(D) to O(log n).

Empirically (L = 5 layers):

- As D increases, accuracy tanks; MPC rises; negative correlation again.
- All models except GCN-VN basically fail for D = 5, *before* theoretical impossibility (D > L) kicks in.
- The same trends carry over to real long-range graph benchmarks.

Again, classical expressivity sees GCN and GCN-VN as equally expressive relative to WL. MPC explains why the virtual node version crushes long-range tasks in practice.

#### 8.3. Task 3: cycle / ring detection & molecular graphs

They build a synthetic “ring” task:

- r-regular graphs with a single cycle of size s through node v.
- Task: output labels of all nodes on that cycle (detect and propagate around the ring).

They prove:

- CIN & FragNet: MPC O(\log(sr)).
- GSN: MPC at most \lceil s/2 \rceil \log(r+1).
- Standard MPNNs (GCN, GIN, etc.): MPC at least s \log r.

So classic MPNNs have complexity that **grows linearly** with ring size; higher-order / fragment / cycle-aware models only grow **logarithmically** or sublinearly.

Empirically:

- MPC correlates negatively with average precision in the synthetic ring task.
- Higher-order / cycle-aware ones win exactly where MPC predicts.

Then they port this to **ZINC molecular regression**:

- Molecular rings are obviously important.
- They show architectures with lower ring MPC systematically do better on ZINC.
- Crucially: almost all ZINC graphs are already 1-WL distinguishable, so **iso-expressivity is identical** across models, yet performance differs.

Their summary line (that you quoted earlier):

> The superior performance of higher-order MPNNs like GSN, FragNet or CIN cannot be explained by their greater iso expressivity […] but by their cycle-oriented inductive biases that reduce the complexity of learning molecular structures.

---

### 9. What they conclude / what you should mentally update

1. **Expressivity as “can / can’t” is not enough.**

  Most tasks live in the “can” region already (WL is enough), yet architectures vary wildly.

2. **MPC: same impossibility info, but with difficulty attached.**
  - ∞ MPC ↔ classical “architecture fundamentally cannot do it.”
  - Finite but large MPC ↔ “theoretically solvable but practically painful.”
3. **Over-squashing and under-reaching aren’t just empirical annoyances; they’re complexity phenomena.**

  MPC lower bounds via random-walk probabilities cleanly unify these with theory.

4. **Architectures don’t have a global ranking.**

  No single model is “the best”:

  - Virtual-node GCN wins on long-range,
  - Cycle-aware models win on ring-heavy / molecular tasks,
  - Simple ones can be fine for local stuff.
5. **The design objective should shift:**

  Stop fetishizing “stronger than k-WL.”

  Start thinking about:

> “What MP graph & inductive bias

> *minimize MPC*

Which is a polite, mathematically formal way of saying: stop obsessing over expressivity as if more is always better. It isn’t.

You want *alignment* between architecture and task, in the sense of lower message-passing complexity, not just a bigger hammer.

[Temporal Graph Learning: The Heterophilic Graph Learning Handbook](https://www.youtube.com/watch?v=c60o4_WaMqM&t=2435s)
