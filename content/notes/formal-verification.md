# formal verification

Below is a compact map of **what kinds of guarantees** engineers usually want (safety, boundedness, convergence, timing, etc.), and **how formal verification (FV)** actually secures each one—what you write, how you prove it, and what evidence (“certificate”) you can ship.

---

### 1) Safety (nothing bad ever happens)

- **What you state:** “Always avoid a bad set.” In temporal logic: `G ¬bad` (globally not bad).
- **Typical math form:** an **inductive invariant** I(x)I(x) such that

  (i) I(x0)I(x_0) holds initially, (ii) I(x)∧step(x,x′)⇒I(x′)I(x)\wedge \text{step}(x,x') \Rightarrow I(x'), and (iii) I(x)⇒¬bad(x)I(x)\Rightarrow \neg bad(x).

- **How you prove:** k‑induction / IC3(PDR) / model checking; abstract interpretation for code; barrier certificates (CBFs) or set‑invariance for dynamics.
- **Certificate you can ship:** the invariant (or barrier function) itself, plus a machine‑checkable proof/UNSAT certificate.
- **Runtime backstop:** a **monitor/shield** that enforces the safety predicate and switches to a fallback controller if it’s about to be violated (Simplex pattern).

---

### 2) Boundedness (state stays within limits)

- **What you state:** “All variables stay bounded.” Equivalent to safety with a **forward‑invariant set** XsafeX_{\text{safe}}.
- **How you prove (software):** numeric invariants via abstract interpretation, interval/polyhedral domains, refinement with SMT.
- **How you prove (control/CPS):** find a **Lyapunov** or **storage** function showing trajectories cannot escape a compact set; or a **CBF** ensuring h(x)≤0h(x)\le 0 remains true.
- **Certificate:** invariant set description (polytope/ellipsoid) or barrier function with derivative condition.

---

### 3) Convergence / Stability (eventually good)

- **What you state:** “Eventually reach a goal” (`F goal`), or “state → equilibrium” (as t→∞t\to\infty).
- **Discrete programs:** **termination** via a **ranking function** into a well‑founded set.
- **Stochastic programs:** **ranking supermartingale** (decreases in expectation).
- **Continuous systems:** **Lyapunov stability** / LaSalle invariance; **contraction** arguments.
- **Certificate:** ranking function / supermartingale; Lyapunov function V(x)V(x) with V>0V>0, V˙≤−α(∥x∥)\dot V \le -\alpha(\|x\|).

> Heuristic: Safety ≈ invariants. Convergence/termination ≈ rankings.

> Safety prevents leaving a set; convergence proves progress toward a set.

---

### 4) Timing/Real‑time (deadlines, throughput)

- **What you state:** bounded‑response properties, e.g., `G (req → F≤T ack)`; schedulability (all deadlines met).
- **How you prove:** timed automata/TCTL model checking; RMA/EDF proofs; **WCET** via abstract interpretation + hardware models.
- **Certificate:** schedule feasibility proof; WCET bound tied to the compiled binary and platform model.
- **Runtime backstop:** deadline watchdogs with safe degradation modes.

---

### 5) Liveness/Availability (something good keeps happening)

- **What you state:** “Requests eventually get service,” “no starvation,” etc.
- **How you prove:** temporal‑logic model checking with **fairness assumptions**; **rely/guarantee** reasoning; linearizability + progress arguments for concurrent objects.
- **Certificate:** fairness conditions + proof trace or theorem prover artifacts.

---

### 6) Probabilistic guarantees (risk bounds)

- **What you state:** “With probability ≥ p, property holds,” or expected‑cost bounds.
- **How you prove:** probabilistic model checking (Markov chains/MDPs; PCTL/CSL); supermartingale‑based proofs for almost‑sure termination; concentration bounds.
- **Certificate:** numeric witness (e.g., scheduler policy + value function) or supermartingale and parameters.
- **Caveat:** ties to a distribution/model—make assumptions explicit.

---

### 7) Robustness (guarantees under disturbances/adversaries)

- **What you state:** “For all dd in a bounded set, safety holds,” or certified robustness of a neural net within a norm ball.
- **How you prove (CPS):** **Input‑to‑State Stability (ISS)** or small‑gain; robust invariant sets.
- **How you prove (ML):** bound propagation (IBP/LiRPA), MILP/branch‑and‑bound, randomized smoothing → lower bounds on margin.
- **Certificate:** Lyapunov/ISS bounds; NN robustness certificates for particular inputs/regions.
- **Scope:** local (around inputs) vs global (over operating envelope)—be explicit.

---

### 8) Information‑flow / Non‑interference (hyperproperties)

- **What you state:** “Untrusted inputs do not influence high‑integrity outputs.”
- **How you prove:** type‑based IFC, HyperLTL model checking, or proof assistants with logical relations.
- **Certificate:** typing derivation / non‑interference proof; hyperproperty witness.

---

### 9) Functional correctness (meets spec)

- **What you state:** pre/post conditions, API contracts, refinement from spec to implementation.
- **How you prove:** Hoare/separation logic; refinement proofs; verified compilers/microkernels for the trusted core.
- **Certificate:** machine‑checked proof terms (Coq/Lean/Isabelle) or solver proof objects (DRAT/LRAT/LFSC).

---

### 10) Resource bounds (time, memory, energy)

- **What you state:** worst‑case cost ≤ budget.
- **How you prove:** cost semantics, amortized resource analysis, WCET, ranking‑to‑cost functions.
- **Certificate:** bound expressions tied to binaries/platforms.

---

#### How this fits together in an engineered system

1. **Write properties at the right abstraction:**
  - Safety/Boundedness → **invariants** (or **barriers**).
  - Convergence/Termination → **rankings/Lyapunov**.
  - Timing → **timed logic** + schedulability proofs.
  - Probabilistic → **PCTL/CSL** or supermartingales.
  - Robustness → **set‑based** (“for all x∈Sx∈S”) with margins.
2. **Pick a prover class to match:**
  - **Finite/discrete:** model checking (BMC → k‑induction → IC3/PDR).
  - **Code:** abstract interpretation + SMT; Hoare/separation logic.
  - **Continuous/hybrid:** reachability, Lyapunov/CBF certificates, δ‑decision tools.
  - **Probabilistic:** PRISM‑style engines; supermartingale synthesis.
  - **Neural nets:** certified bounds (IBP/LiRPA/MILP), monotonicity/Lipschitz proofs.
3. **Produce a checkable artifact:** invariant/barrier/lyapunov/ranking function, solver proof object, or proof assistant term—**hash‑bound to the compiled artifact**.
4. **Add runtime assurance where proofs stop:** monitors, shields/CBFs, deadline watchdogs, OOD detectors, and a **safe fallback** (Simplex). Proofs cover the envelope; monitors contain the rest.

---

### Mini‑cheat sheet (property → proof technique → “evidence”)

- **No overflow / index in bounds:** abstract interpretation + SMT → inductive invariants.
- **No collision (robot):** CBF h(x)h(x) with h˙+κh≤0\dot h + κh \le 0 → certificate hh.
- **Loop terminates:** ranking R ⁣:R\colon state → N\mathbb{N} decreasing → proof term.
- **Almost‑sure termination:** ranking **supermartingale** → parameters witnessing negative drift.
- **Deadline ≤ T:** timed automata proof + WCET bound → schedule certificate.
- **Non‑interference:** type derivation/HyperLTL check → hyperproperty proof.
- **NN robust in ℓ∞ℓ\_\inftyε around xx:** LiRPA/MILP lower bound ≥ margin → per‑input certificate.

---

### Pitfalls to avoid (and how FV addresses them)

- **Vacuous proofs:** run *vacuity/spec‑mutation* checks; at least some mutants must fail.
- **Bounded proofs sold as absolute:** label BMC/k‑induction bounds; escalate to unbounded methods when needed.
- **Model–reality gap:** verify with margins (delays, quantization, tolerances) and enforce with runtime monitors.
- **Composition errors:** use **assume–guarantee contracts** and check interface compatibility.

---

#### Bottom line

- **Safety/Boundedness** are secured via **invariants** (discrete) or **barriers/invariant sets** (continuous).
- **Convergence/Termination** use **ranking/Lyapunov**‑style witnesses.
- **Timing/Probabilistic/Robustness/IFC** each have mature logics and proof patterns.
- You get the strongest assurance by pairing **checkable certificates** (proved offline, bound to artifacts) with **runtime enforcement** that covers what proofs can’t—so your guarantees survive contact with real hardware, timing jitter, and weird inputs.
