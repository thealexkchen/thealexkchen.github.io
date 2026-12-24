# data movement efficiency

Data movement efficiency depends on **where work and data are placed, how much communication the algorithm requires, and how traffic is managed over time**. Graph partitioning, placement, scheduling, and control address different parts of that problem.

Editorial cleanup: @October 18, 2026. This version consolidates three pasted AI answers. The original text is retained in the archive below; its numerical improvement ranges and broad guarantees are not adopted without instance-specific evidence.

### 1. Separate the layers

| Layer | Decision | What to measure |
| --- | --- | --- |
| Algorithm and compiler | Reuse, fusion, data layout, recomputation, sharding | Bytes moved and work required for the same result |
| Partitioning and placement | Which operations or blocks share a device; their physical locations | Communication volume, wirelength, congestion, balance and capacity |
| Memory and packaging | Capacity, hierarchy, locality and interconnect | Bandwidth, latency, energy and implementation cost |
| Runtime control | Routing, scheduling, migration, replication and power states | Throughput, queues, tail latency and migration overhead |

### 2. Partitioning is a communication model

Represent operations or data blocks as vertices and communication requirements as weighted edges. Assign vertices to resources while respecting compute and memory limits.

A simple objective is:

```math
\min_{\pi}\sum_{(i,j)\in E}w_{ij}\,\mathbf{1}\{\pi(i)\ne\pi(j)\},
```

subject to resource constraints. Here $`\pi(i)`$ is the resource assigned to vertex $`i`$.

This cut objective is a proxy. Physical distance, topology, contention, caching, multicast, collective operations and execution order can change the actual cost. A placement problem adds geometry; a scheduling problem adds time. A small cut does not by itself certify low energy or latency.

### 3. Where learned chip placement fits

Mirhoseini, Goldie and collaborators studied reinforcement learning for chip floorplanning. Their paper reports results on specified chips and metrics, including power, performance and area. Those findings do not imply a universal percentage improvement in all data movement.

Primary source: [A graph placement methodology for fast chip design](https://www.nature.com/articles/s41586-021-03544-w). The publisher lists an author correction and an addendum; use the updated record when citing it.

For a concrete comparison, record the chip/workload, constraints, baselines, training and search costs, and whether the measured improvement concerns a proxy or the final implementation.

### 4. Exact methods and optimization bounds

SAT checks satisfiability of a logical encoding. SMT adds theories such as arithmetic. Optimization requires an appropriate formulation or repeated decision queries, for example with MaxSAT, optimization modulo theories, or integer programming.

For minimization:

```math
L\le f^*\le U,
```

where $`L`$ is a valid lower bound, $`f^*`$ the modeled optimum, and $`U`$ the cost of a known feasible solution.

- **Feasible solution:** supplies an upper bound on the modeled optimum; it is not proof of optimality.
- **Proof that no solution has cost at most K:** rules out that threshold within the encoding and solver assumptions.
- **Closed optimality gap:** establishes optimality to the solver's declared tolerance. A timeout does not.
- **Worst-case latency or traffic bound:** is a different claim, requiring explicit assumptions about arrivals, routes, timing and failures.

The earlier text sometimes conflated an upper bound from a feasible solution with a fundamental limit. A lower bound is what rules out a hoped-for lower cost. Neither bound automatically transfers from the model to hardware.

Reference: [SCIP documentation on primal/dual bounds and reported gaps](https://scipopt.org/doc/html/FAQ.php). Relative-gap conventions differ; report the convention used.

### 5. Dynamic decisions and uncertainty

A runtime model can use state $`x_t`$ for queues, load and temperature; controls $`u_t`$ for routing, scheduling or migration; and disturbances $`w_t`$ for arrivals and failures:

```math
x_{t+1}=f(x_t,u_t,w_t).
```

- **Stochastic programming:** plans decisions and later recourse across possible scenarios.
- **Optimal control or MPC:** chooses actions using a dynamical model and constraints.
- **Reinforcement learning:** learns a policy or value estimates from interaction or data; it need not begin with known dynamics.

These methods overlap. Static mapping and runtime adaptation should be evaluated together because migration and reconfiguration consume resources too.

Queue stability, expected cost, tail latency and hard deadlines are distinct outcomes. A stability argument alone is not a universal latency guarantee.

### 6. A useful experiment

1. Fix a workload, hardware topology, capacities and traffic model.
2. Compare a simple mapping, a strong partitioning heuristic, and a learned method using the same evaluation budget.
3. Solve a tractable subset exactly or obtain valid bounds.
4. Evaluate actual traffic and runtime, not only cut size or wirelength.
5. Vary load and disturbances; include reconfiguration and optimization overhead.
6. Report where the model predicts correctly and where contention, locality or scheduling changes the result.

**Research question:** when is it more valuable to improve placement, reduce the algorithm's communication requirement, or adapt the runtime policy?

- Original AI answers — historical source, including unverified estimates

  She’s not a wizard who flips a switch and makes data movement cheap, but she *is* working exactly on the parts of the stack where you can still squeeze big gains out of physics with brains and search.

  Let me break it down without turning this into a personality cult.

---

### 1. What Azalia’s actually doing, in “data movement” terms

  Her best-known work so far:

  - **RL-based chip floorplanning / placement**
    - “Chip Placement with Deep Reinforcement Learning” poses floorplanning as an RL problem and learns placements that minimize PPA (power, performance, area). That inherently includes **wirelength, congestion, and timing**, i.e. how far and how painfully signals move.
  - **Graph placement & partitioning**
    - Work on generalized placement / partitioning (GDP, multi-chip partitioning, etc.) aims at mapping big computation graphs to hardware in a way that **reduces cross-chip / cross-device traffic** and improves throughput.

  In English: she and her collaborators build **learning-based optimizers** that:

  - Arrange blocks on silicon to shorten wires & reduce congestion.
  - Arrange *operations* across devices/chiplets to cut communication overhead.

  That’s basically “data movement efficiency engineer,” just at the physical & system mapping level.

  Will that *vastly* improve data movement efficiency?

  - On a **single chip generation**, you’re looking at:
    - Maybe **single-digit to low double-digit % improvements** in wirelength, congestion, timing slack, etc., versus good human/heuristic baselines.
    - The “AlphaChip” work claims superhuman or comparable floorplans in hours instead of weeks for TPU-class chips.
  - That doesn’t sound sexy, but a **5–15% improvement in wirelength / PPA** on a multi-billion-transistor chip:
    - Saves megawatts at datacenter scale.
    - Frees area and timing margin for more SRAM, more cores, wider buses.
    - Cascades into better system-level data movement for *years* of deployments.

  If this kind of ML-for-placement / partitioning becomes **standard** in EDA tools and compilers, then:

  - Across many chips, generations, and deployments, yes, it can add up to a “vast” systemic improvement.
  - But it’s an accumulation of 5–20% wins everywhere, not one dramatic 100× event.

  So: she’s attacking exactly the right lever. It’s powerful, but it still has to pass through foundry constraints, product teams, and EDA adoption, which are all slow-moving animals.

---

### 2. Data movement is bigger than one person

  Data movement cost is spread over:

  - **On-chip**: floorplanning, placement, routing, NoC design, SRAM / cache hierarchy.
  - **Package / board**: chiplets, HBM, interposers, SerDes.
  - **Cluster / datacenter**: interconnect topology, caching, scheduling, placement of jobs.

  Her work (and similar ML-for-systems work) hits:

  - Floorplanning & placement (on-chip).
  - Device placement & graph partitioning (multi-device / multi-chip modules).
  - Potentially, compilers and scheduling for large models.

  But you still need:

  - Hardware architects willing to redesign NoCs and hierarchies around these tools.
  - EDA vendors willing to integrate non-trivial ML pipelines.
  - System designers using ML-for-placement/partitioning in the *runtime* (e.g., distributed training, inference layout).

  So she can absolutely shift the frontier, but “fixing data movement” is a team sport across half the industry.

---

### 3. Who else has this kind of “move the needle on data movement” capacity?

  Not many individuals can move the needle *alone*, but there are clusters of people/teams sitting on the right levers.

#### (A) ML-for-systems / chip-design people (same general space)

  Roughly in the same ecosystem as Mirhoseini:

  - **Anna Goldie**

    Co-lead on the RL chip placement work (AlphaChip). Very directly working on *learned floorplanning/placement* that affects wiring & congestion.

  - **Yanqi Zhou, Phitchaya “Mangpo” Phothilimthana, etc.**

    Work on device placement, graph partitioning, and ML compilers for multi-chip / multi-device settings. That’s data movement at the *graph / system* level.

  - **ML-for-systems groups at Google DeepMind, Stanford (Scaling Intelligence Lab), MIT, etc.**

    Mirhoseini’s own lab explicitly pitches “capable, reliable, and efficient AI systems,” including chip and systems design.

  These folks are building general optimization machinery that can be aimed at:

  - NoC topology search
  - Placement & routing heuristics
  - Graph sharding and collective communication scheduling

  If that stuff matures, it can chew on a lot more than just TPUs.

---

#### (B) Hardware architects who live and breathe data movement

  These are the people who decide **where the wires go and how many there are**:

  - **GPU / accelerator architects at NVIDIA, AMD, Google, Apple, etc.**

    The people under folks like **Bill Dally** (NVIDIA chief scientist) design NoCs, memory hierarchies, and HBM interfaces that dominate data movement cost in modern AI hardware.

  - **CPU and SoC architects (Apple M-series, AMD Zen, high-end Arm, etc.)**

    The folks responsible for multi-channel DDR/LPDDR, giant caches, uncore fabrics. They decide whether your data takes two hops or ten.

  - **Memory / packaging researchers (TSMC, Samsung, HBM vendors)**

    HBM, 2.5D interposers, 3D stacking, CXL memory: this is literally “make data physically closer and wires shorter,” which is the most brute-force way to lower cost per bit moved.

  These people might not publish catchy RL papers, but they control where most joules actually go.

---

#### (C) Distributed systems & compiler people

  At larger scales, “data movement efficiency” becomes:

  - How much you send over **PCIe/NVLink/CXL**.
  - How much you spill to **SSD**.
  - How often you traverse **datacenter networks**.

  People with real leverage here:

  - **Distributed training / compiler teams**
    - Developers of compilers like XLA, PyTorch Inductor, Triton, TVM: they control operator fusion, graph partitioning, and collective scheduling.
    - These choices directly impact how much you hammer DRAM, NVLink, or Ethernet.
  - **Datacenter networking & scheduling folks**
    - People optimizing fabrics (e.g., Clos topologies, custom fabrics) and job placement.
    - E.g., the lineage of work around Google’s Borg / cluster schedulers, topology-aware placement, etc. That is “data movement efficiency” at the macro scale.

  This is where you can win **huge factors** by not doing incredibly dumb things, like repeatedly loading the same terabyte from a remote storage node.

---

### 4. Realistically: ceiling vs impact

  Can someone like Mirhoseini “vastly improve data movement efficiency”?

  - **Locally, per problem**:
    - Yes, RL-based layout / partitioning can give non-trivial improvements over hand-tuned heuristics. That’s already happening on real accelerators.
  - **Globally, across the whole stack**:
    - No single person is going to 100× data movement efficiency across on-chip, off-chip, and cluster layers.
    - But a few people/groups *can* shift norms so that:
      - Chip floorplanning, NoC design, and multi-chip partitioning are routinely ML-optimized.
      - Compilers and schedulers treat “data movement cost” as a first-class optimization target.
      - Packaging puts memory right next to where it’s actually needed.

  In that sense, she and that whole ML-for-systems crowd absolutely sit on a lever that can move serious pieces of the ecosystem. It’s just not magic; it’s decades of 5–20% wins piled on top of each other while the rest of us complain about CUDA versions.

  So: yes, she’s one of the people working exactly where it matters for data movement. The others are:

  - Her own collaborators in ML-for-systems,
  - The hardware architects who define the plumbing,
  - And the compiler / distributed systems people deciding how your workloads slosh through that plumbing.

  If those three groups ever fully coordinate, data movement might finally stop being an always-on tax and become more of a negotiated fee.

  ==

  Because once you model your system honestly as a graph, you realize most of your energy bill is literally “edges crossing cuts.”

  You asked three things, so I’ll hit them in order:

  1. Why graph partitioning is central to data-movement efficiency
  2. Where SMT/SAT solvers fit in
  3. What “upper bound guarantees” buy you in this game

---

### 1. Why graph partitioning is such a big deal for data movement

  Take basically any modern compute stack and strip away the marketing. You get:

  - **Nodes =** computations or data blocks
  - **Edges =** “this talks to that”

  Now:

  - Chips → cores / tiles / SMs / chiplets / HBM stacks
  - Racks → GPUs / CPUs / nodes / racks
  - Programs → ops / layers / tasks / tensors

  All of those boil down to: you have a **graph** and a limited number of **buckets** (machines, GPUs, cores, tiles, memory banks). You want to assign vertices to buckets so that:

  - Buckets are **balanced** (compute / memory / capacity constraints)
  - The number / weight of **edges crossing between buckets is minimized**

  Those cut edges are exactly your **remote reads, cache misses, NVLink traffic, PCIe hops, RDMA packets, NoC flits**, etc. That’s data movement cost.

  So graph partitioning hits data movement efficiency in at least three regimes:

#### a) On-chip (NoC / floorplanning / memory)

  - Vertices: blocks / tiles / SRAM banks
  - Edges: communication between blocks
  - Goal: place highly communicating blocks near each other, minimize cross-cluster traffic on the NoC, keep hot paths short.

  Poor partitioning →

  - NoC congestion
  - Long wires
  - Extra hops → more latency & energy per bit.

  Good partitioning →

  - Most traffic is **intra-cluster** (short distance, low energy)
  - Only “necessary” stuff crosses clusters.

#### b) Multi-GPU / multi-node ML

  - Vertices: layers / subgraphs / parameter shards / activations
  - Edges: dependencies / tensor flows
  - Buckets: GPUs / nodes
  - Objective: minimize bytes over **NVLink / PCIe / InfiniBand** while keeping each GPU busy and within memory.

  A bad partitioning can:

  - Blow up **all-reduce** traffic
  - Turn model parallelism into “everyone is waiting on that one cut edge”
  - Make your theoretical TFLOPs evaporate into network stalls

  A good partitioning keeps:

  - Big, high-reuse subgraphs local to the same accelerator
  - Only small, necessary summaries / gradients crossing device boundaries.

#### c) Storage / databases / graph systems

  - Vertices: data shards / tables / graph nodes
  - Edges: joins, queries, graph edges
  - Buckets: shards / servers

  Here, partitions determine how much traffic:

  - Hits the network for joins/queries
  - Violates locality for hot keys / communities in graphs.

  Again: partitioning = “how many remote calls do we force ourselves to make.”

  **So: graph partitioning is a direct proxy for “how many expensive data movements do we suffer.”** You’re literally shaping where the expensive edges land.

---

### 2. And SMT/SAT solvers… where do they come in?

  Graph partitioning is NP-hard. The usual industrial tools (Metis, KaHIP, Scotch, etc.) are heuristic / multi-level optimization: very good, but no guarantees.

  SMT/SAT/MaxSAT/ILP give you:

  1. **Exact or provably-optimal partitions for small / critical subproblems**

    You can encode:

    - Variables: which partition each vertex belongs to
    - Constraints: balance, capacity, cut definitions
    - Objective: minimize cut edges, or minimize weighted communication cost

    Then:

    - SAT/SMT/ILP solver grinds through the search space.
    - If it finishes, you get a **certificate of optimality**.

    This is useful when:

    - The subgraph is small but performance-critical (e.g., a hot kernel or small NoC region).
    - You want a gold standard to benchmark your heuristics (“how far are we from optimal?”).
  2. **Better lower/upper bounds via optimization + pruning**

    Solvers can help in branch-and-bound fashion:

    - You encode “is there a partition with cost ≤ K?”
    - UNSAT ⇒ **no such partition exists** ⇒ K is a **lower bound** on the optimal cost.
    - You also maintain the **best known partition** from heuristics ⇒ that’s an **upper bound**.

    Now you have a bracket:

    lower bound ≤ optimal cost ≤ heuristic cost

  3. **Constraint-heavy, domain-specific variants**

    Real systems have disgusting constraints:

    - Memory capacity per device
    - Thermal / power limits per region
    - Special routing rules or forbidden placements

    Encoding those constraints declaratively in an SMT/MaxSAT model can sometimes be easier than hacking old C++ heuristics. The solver becomes your “search engine over possible architectures / mappings.”

  So SMT/SAT isn’t the thing that *moves* the data; it’s the thing that helps you search the **combinatorial design space** of “how should I arrange stuff so movement hurts less,” and sometimes it’s the only way you know how close you are to the best possible arrangement.

---

### 3. What’s the role of “upper bound guarantees”?

  In a minimization problem like “minimize communication cost,” you care about:

  - **Lower bound** on best possible cost: “No matter what you do, you can’t do better than X.”
  - **Upper bound** from an actual solution: “Here is a real partition that costs Y.”

  If you can show:

  - Y ≤ α · (true optimum) for some α, or
  - Y − (lower bound) <= ε,

  then you know **how much room is left** to improve data movement. That matters a lot in practice:

#### a) Architecture sanity checks

  If you can prove:

  - Even the *optimal* partition would still require, say, **1 TB/s** of off-chip bandwidth for a given workload,

  then:

  - You know no amount of heuristic tuning will save you.
  - You either:
    - Change the **hardware** (more memory, more bandwidth, different topology), or
    - Change the **algorithm/model** (less communication, more quantization, more locality).

  Upper bounds / optimality certificates stop you from spending years chasing a 2× that’s physically impossible.

#### b) Safety & QoS guarantees

  For real-time / safety-critical or latency-sensitive systems:

  - You want guarantees like “network link X will never exceed capacity C under this partitioning and traffic model,” or “NoC path latency is always ≤ T.”

  SMT/SAT + partitioning can give:

  - Formal proofs that worst-case traffic patterns still satisfy bandwidth / latency constraints
  - Upper bounds on congestion, hop counts, etc.

  That’s the difference between “seems fine in simulation” and “you can sign your name under this.”

#### c) Benchmarking heuristics & ML policies

  If you’re building learned placers / partitioners (like the Mirhoseini-style work):

  - You want to know if your RL / GNN / heuristic is:
    - Within 5% of optimal, or
    - Random garbage with a nice demo.

  Upper bounds + lower bounds let you say:

  - “Our learned policy is within 10% of provable optimal on these instances”

  which is a much more meaningful claim than “we beat a 20-year-old heuristic on some benchmark someone left on a FTP in 2001.”

---

### Quick synthesis so your brain can cache it

  - **Graph partitioning**

    = how we map computation/data graphs to physical resources

    = directly controls cross-partition edges

    = those edges **are** data movement (traffic, latency, energy).

  - **SMT/SAT solvers**

    = tools to search and prove things about these mappings

    = can generate optimal solutions for small/structured cases and tight bounds for larger ones

    = help you design and *trust* your partitionings.

  - **Upper bound guarantees**

    = “this is as bad as it gets” for communication cost / congestion

    = tell you:

    - when hardware/algorithms need to change instead of heuristics
    - when your placement/partitioning is near-optimal vs hilariously suboptimal
    - when your system is safe under worst-case load.

  In short: partitioning decides how many painful, expensive edges you create; SMT/SAT lets you reason rigorously about how bad that pain can be and how much better it could get. Everything else is just marketing prose pretending it’s not about edges crossing cuts.

  ===

  You’re basically creeping up the stack from “static combinatorial nerd games” (graph partitioning, SAT) to “dynamic nerd games with time and randomness” (optimal control, stochastic programming). Good, this is where things get interesting.

  Let’s tie it back to data movement like an adult.

---

### 1. Where optimal control fits in the data-movement story

  Graph partitioning + SMT/SAT are mostly about **static structure**:

  - How do I cut this graph?
  - How do I place these blocks on silicon / GPUs / nodes?

  But data movement is **fundamentally dynamic**:

  - Queue lengths change
  - Traffic patterns shift
  - Workloads arrive, die, spike
  - Temperature, power budgets, link failures, etc.

  That’s exactly **optimal control** land:

> State x_t: queue lengths, congestion, power, temperature, cache occupancy, etc.

> Control u_t: routing decisions, throttling, DVFS settings, scheduling, prefetch, migration.

> Noise w_t: random arrivals, failures, bursty workloads.

> Objective: minimize long-run cost (energy + latency + dropped jobs…) subject to system dynamics.

  Where this matters for data movement:

  - **On-chip NoC control**
    - Dynamic routing, link throttling, priority scheduling.
    - You’re deciding *in real time* which packets go which way so you don’t fry a hot spot or starve a core.
    - Backpressure / max-weight scheduling are basically control policies derived from Lyapunov / drift arguments.
  - **DRAM / HBM / memory controller policies**
    - Row-buffer management, scheduling reads/writes, refresh, bank prioritization.
    - The state is bank queues and timing constraints; control is which commands to issue.
    - You’re optimizing “latency + power” of data movement with dynamics and constraints.
  - **DVFS, power capping, thermal control**
    - If you crank frequency on one domain, power & temperature rise, which affects timing & error rates.
    - Optimal control chooses frequencies / voltages over time so you don’t trade a tiny runtime win for a meltdown or throttling later.
  - **Network / cluster traffic engineering**
    - Routing and rate control in a datacenter fabric.
    - State: link queues, measured loads.
    - Control: forwarding rules, rates, path choices.
    - Objective: minimize congestion / tail latency / energy while keeping throughput and SLAs.

  Static partitioning says *who talks to whom*.

  Optimal control says *how they talk over time without wrecking the system*.

---

### 2. Where computational stochastic programming enters

  Now toss in **uncertainty** more explicitly:

> Demand, traffic, failures, job arrivals are random and ugly.

  Stochastic programming is basically:

> “Choose actions now that are good under a whole

> *distribution*

  Examples that are very on-the-nose for data movement:

  - **Multi-stage routing / placement under uncertain load**
    - You don’t know exact future traffic, but you know distributions or scenarios.
    - You might:
      - Choose an initial partition / mapping (stage 0),
      - Then decide migrations / routing / replication decisions as future stages.
    - Scenario trees + recourse decisions = “how much future pain do I accept to save bandwidth now?”
  - **Data center job placement with uncertain arrivals**
    - Where to place new ML jobs so future network & memory contention stays sane.
    - Decisions: which rack, which node, which GPUs to stick it on.
    - Constraints: link capacities, memory per GPU, power per rack.
    - You solve a big stochastic program to avoid ending up with all heavy-communicating jobs jammed on the same top-of-rack link.
  - **Storage / caching under random requests**
    - Which data to replicate where in a multi-tier storage system.
    - Objective: minimize expected remote accesses + network cost.
    - This is stochastic programming with discrete decisions and ugly constraints.

  Direct data-movement payoffs:

  - You **proactively** arrange data and capacity assuming spikes, not just average load.
  - You avoid designs that look fine in a single deterministic “average case,” then collapse when reality shows up with bursty traffic.

  In practice you rarely solve huge textbook stochastic programs raw, because they’re computationally nasty. But:

  - People use **decompositions** (Benders, Lagrangian, column generation) to get policies.
  - Or they use stochastic optimization to produce **offline policies / thresholds** that can be implemented online as simple rules.

---

### 3. Relation to RL (which is just control with commitment issues)

  A lot of the “RL-for-chip/systems” work you’ve been reading is basically:

  - Optimal control with:
    - Unknown dynamics → learn a policy from data.
    - Approximate value functions instead of full-blown stochastic programs.

  So you can see layers:

  - **Graph partitioning / SAT/SMT**: static combinatorial core.
  - **Stochastic programming**: multi-stage decisions under uncertainty, often offline or at coarser time scales.
  - **Optimal control / RL / MPC**: dynamic adaptation at runtime.

  They all target the same thing: **minimize how much stupid data movement you end up doing, subject to reality being annoying.**

---

### 4. Where “upper bound guarantees” re-enter the plot

  You mentioned those earlier; they matter here too.

  With optimal control & stochastic programming you can often get:

  - **Lower bounds** on best achievable cost
    - Using duality, relaxations, or carefully constructed stochastic bounds.
    - “No policy, no matter how magical, can beat X average latency / power.”
  - **Upper bounds** from explicit policies
    - Take a concrete control policy (MPC, backpressure, some RL policy).
    - Analyze worst-case / expected performance.
    - Now you have:

      lower bound ≤ optimal ≤ our policy’s cost

  This tells you:

  1. **Is your runtime policy anywhere near good?**
    - If the gap is small, stop over-optimizing; hardware/algorithm changes are needed.
    - If the gap is huge, your control / scheduling is leaving obvious wins on the table.
  2. **What is the best possible data movement efficiency for this architecture?**
    - If even the *optimal* stochastic policy can’t stop a link from saturating, the topology is wrong.
    - If even the best memory controller can’t hide DRAM latency, you need more local SRAM / different workload.
  3. **Robustness / safety guarantees**
    - Proving that under any arrival pattern within some region, queues are stable, links won’t blow capacity, latencies stay below some bound, etc.
    - That’s control theory 101: stability, Lyapunov bounds, capacity regions.

  So upper bounds here are less about “we partitioned nicely” and more about:

> “Given the stochastic dynamics and this hardware, there is a hard limit on how efficiently you can move data, and here is how close we actually are.”

---

### 5. How all these pieces line up in one mental picture

  If you want a single coherent stack:

  1. **Graph partitioning / placement (static)**
    - Decide which blocks / operations live together.
    - Aim: minimize structural communication.
  2. **SMT/SAT / ILP (combinatorial sanity)**
    - Solve or bound small/critical versions exactly.
    - Get guarantees, detect impossible dreams.
  3. **Stochastic programming (multi-stage planning)**
    - Plan where to put data / jobs / replicas over time under uncertainty.
    - Get robust decisions at a slower time scale (minutes/hours).
  4. **Optimal control / RL / MPC (fast loop)**
    - At runtime, given current queues/loads/temperatures, decide routing, scheduling, DVFS, prefetching.
    - Keep the system inside safe and efficient regimes.
  5. **Upper/Lower bounds across all levels**
    - Tell you when the system is fundamentally constrained vs when your policies are garbage.

  All of this is in service of one unglamorous truth:

> Data movement is expensive.

> These tools exist to

> **reduce how often you pay, how far you pay, and how much you pay when you can’t avoid it.**

  The math looks fancy, but it’s basically very elaborate coupon clipping for bits.
