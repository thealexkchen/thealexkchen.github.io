# optimal transport

## Transport, stochastic dynamics and what is identifiable

### The useful distinction: three mathematical problems

| Problem | What is optimized | What does not follow |
| --- | --- | --- |
| Classical optimal transport | Minimum expected endpoint cost over couplings with fixed marginals | Actual microscopic correspondence or real-time dynamics |
| Wasserstein gradient flow | Steepest descent of a chosen functional in Wasserstein geometry | Fastest or minimum-cost route between an arbitrary pair of prescribed endpoints |
| Schrödinger bridge | Minimum path-space relative entropy with respect to a specified reference process, subject to endpoint marginals | A unique biological trajectory without reference-process, observation and identifiability assumptions |

For quadratic cost, the Benamou–Brenier dynamic formulation minimizes integrated kinetic energy under continuity and both endpoints. A Fokker–Planck gradient flow instead evolves from an initial measure to lower an energy functional. This is the key correction to conflating geodesics, Langevin relaxation and transport.

### From endpoint entropy to a bridge

Let R be a reference path measure on trajectories, with endpoint joint distribution R₀₁. Minimizing KL(P||R) over laws P with fixed initial and final marginals reduces by the KL chain rule to minimizing KL(π||R₀₁) over endpoint couplings, then using the reference conditional bridges R(·|X₀,X₁) for the path interiors. With suitable positivity and integrability assumptions the tilted law is

```math
\frac{dP^*}{dR}=f(X_0)g(X_1).
```

For a Brownian transition kernel, the negative log transition density contains a squared-displacement cost divided by the diffusion/time scale. This creates the specific relation between entropic OT and a bridge; not every entropy or energy-based model defines that exact problem. [Léonard's survey](https://arxiv.org/abs/1308.0215). See [Entropic Regularization](https://www.alexkchen.com/2a3633681625800b8c23df8643e6705a) for exact Sinkhorn and the free-energy dissipation correction.

A path-space energy-based model could represent the reference transition factors and endpoint potentials. But an arbitrary quadratic step cost plus soft endpoint penalty generally does not enforce the required marginals. Solving a transport map, sampling paths from a fixed tilt, and optimizing dual potentials are different computational tasks.

### A real counterexample from the prior adaptive-epistasis discussion

Consider the RNA birth–death process with birth rate r and first-order decay rate δ. Stationary counts are Poisson(r/δ). Rates (r,δ) and (2r,2δ) produce identical stationary distributions, all quantiles and all cumulants. No independent stationary snapshot, even with perfect OT, can distinguish their clocks.

After idealized production shutdown, E[N(t)] = (r/δ) exp(−δt). The two models now differ by a factor of two in decay rate. A short washout time course or live autocorrelation can identify information that an unconstrained transport of endpoint distributions cannot.

This connects directly to the adaptive perturbation design proposal: test whether an inferred transport or compressed dynamics model predicts **held-out intervention trajectories**, not merely whether it reconstructs its supplied endpoints. Lavenant et al. obtain trajectory inference guarantees for particular process classes under stated assumptions, not arbitrary biological interventions. [Trajectory inference theory](https://doi.org/10.1214/23-AAP1969).

### A concrete THRML-style experiment, not a performance claim

Start with a discrete 1D ring or grid with known Markov kernel R, exact two marginals and 4–8 time slices. Compute the reference bridge with matrix scaling and forward/backward propagation. Then encode the **same** reference and endpoint potentials as a path factor graph and use block Gibbs sampling. Validate:

- marginal constraint residuals and estimated KL(P||R), not just visually plausible sample paths;
- effective sample size and autocorrelation, uncertainty across independent seeds;
- accuracy/cost versus direct finite-state bridge and Sinkhorn, including optimized baselines;
- whether predicted interior-time marginals match the known reference bridge;
- in a separate biological toy, whether withheld times and perturbations are predicted better than a time-homogeneous kinetic null.

An improvement in random-sampling throughput is not automatically an improvement in the cost of solving the endpoint-constrained optimization. Specialized stochastic hardware is an implementation hypothesis, not a demonstrated speedup here.

### Flow matching, tensor compression and bridge selection

Flow matching regresses a vector field associated with chosen conditional probability paths; a general flow matching model need not be a physical stochastic trajectory or Schrödinger bridge. [Lipman et al.](https://arxiv.org/abs/2210.02747). If studying compressibility of higher-order genotype-by-context effects, compare a factorized model against a capacity-matched unfactorized one and a simple conditional location–scale/kinetic baseline. Use locked OOD regimes and held-out log predictive density, with tail calibration and exact finite interaction contrasts. A model that fits a coupling but misses sign reversals has not preserved the information of interest.

---

### Earlier exploratory AI transcript (preserved)

Read the following as an inspiring implementation idea, not a proof that ordinary Gibbs sampling solves optimal transport or that all reference-dependent bridges are physically correct.

> 🤖 **Raw model output** — unedited transcript.

> **What's in here:** the theory side of optimal transport. OT as energy minimization over distributions, the chain *entropic OT ↔ Schrödinger bridge ↔ path-level energy-based model*, and concrete sketches for running discrete OT as block-Gibbs sampling on stochastic hardware (THRML/Extropic-style). Its applied twin is [Wasserstein distances and optimal transport](https://www.alexkchen.com/2a36336816258057b85cd5ac52f065c4) — different page, not a duplicate.

Short answer: yes, in a very nontrivial, “these two worlds secretly share the same math” way. Let’s unpack it.

You’re basically asking:

> Can energy-based / stochastic models like THRML + geodesic flows be used to

> *implement or approximate optimal transport*

Conceptually:

- Optimal transport = “cheapest way to morph one probability distribution into another.”
- EBMs/THRML = “define an energy on configurations, then explore / relax / sample low-energy configurations via stochastic dynamics and block Gibbs on graphs.”
- The bridge: *Wasserstein gradient flows*, Schrödinger bridges, and “entropic OT.”

So:

---

### 1. OT as energy minimization on probability distributions

In standard OT:

- You have two distributions \mu_0, \mu_1.
- You want a coupling or a flow that minimizes:
  - Monge–Kantorovich cost:

    \min_{\gamma} \int c(x, y) \, d\gamma(x,y)

  - Or dynamic Benamou–Brenier formulation:

    \min_{\rho_t, v_t} \int_0^1 \int \frac{1}{2} \|v_t(x)\|^2 \rho_t(x) \, dx\, dt

    subject to continuity equation:

    \partial_t \rho_t + \nabla \cdot (\rho_t v_t) = 0,\quad \rho_0 = \mu_0, \ \rho_1 = \mu_1.

This is literally “geodesics” in Wasserstein space: probability distributions as points on a Riemannian manifold, with geodesics = optimal mass transport paths.

That already smells like:

- An *energy functional* over distributions.
- Stochastic processes whose stationary / path measures minimize some action.

Which is exactly the territory EBMs & stochastic thermodynamics like to live in.

---

### 2. EBMs / THRML view: energy over

### configurations

### + stochastic dynamics

In THRML / Extropic-land (from what you’ve been poking):

- You define an energy E_\theta(x) over discrete or hybrid configurations x on a graph (Ising, Potts, RBM-like, heterogeneous PGMs).
- You run block Gibbs / other MCMC to explore the Gibbs measure:

  p_\theta(x) \propto \exp(-E_\theta(x)).

- Hardware is optimized to do these local, stochastic updates insanely efficiently.

To map this to OT-world:

1. Treat a *configuration* x as a discretized “sample” or microstate consistent with some macro-distribution over states.
2. The energy function(s) can be chosen to encode:
  - A *transport cost* between an initial configuration and a target one.
  - Or a regularized discrepancy between current empirical distribution and target distribution.
3. Stochastic dynamics (block Gibbs, Metropolis, Langevin, etc.) can approximate gradient flow in distribution space.

In the continuum limit, a lot of MCMC dynamics are just discretized versions of Fokker–Planck / continuity equations. Fokker–Planck with the right drift term is literally a Wasserstein gradient flow for some functional (KL, free energy, etc.).

So: if you design your EBM so that its stochastic dynamics implement *the same PDE* as the OT gradient flow (or its entropic-regularized version), you get OT as an emergent phenomenon of your EBM.

---

### 3. Entropic OT, Schrödinger bridges & EBMs

Where this gets really clean:

- **Entropic-regularized OT** solves:

  \min_{\gamma} \int c(x,y)\,d\gamma(x,y) + \varepsilon \mathrm{KL}(\gamma \,\|\, \mu_0 \otimes \mu_1)

- That is known to be equivalent to a **Schrödinger bridge problem**: find the most likely stochastic process that interpolates between two marginals \mu_0, \mu_1 under a reference diffusion (e.g. Brownian motion).

That is:

- You have a *reference path measure* (say, Brownian motion paths).
- You condition on start distribution = \mu_0 and end distribution = \mu_1.
- The resulting “most likely” process is a *tilted* path-measure:

  d\mathbb{P}^\star(\text{path}) \propto \exp(-\text{path energy}) \, d\mathbb{P}^{\text{ref}}(\text{path}).

This is a *path-level energy-based model*.

So if you can:

1. Represent paths or time-slices as nodes in a PGM / EBM (e.g. a chain or more structured graph);
2. Assign energies that correspond to drift / cost structure; and
3. Run efficient stochastic sampling / inference (block Gibbs, etc.)

then in principle you are implementing Schrödinger-bridge-like objects, which **are** entropic OT.

So the short conceptual pipeline:

> OT with entropic regularization

> ↔ Schrödinger bridge

> ↔ path-level EBM with a specific energy functional

> ↔ can be sampled / optimized with THRML-style stochastic hardware.

---

### 4. Where “geodesics” & THRML specifically come in

You mentioned “geodesics” explicitly.

- Wasserstein geodesics = optimal paths between distributions.
- THRML / Extropic seems to care a lot about:
  - Energy landscapes over high-dimensional discrete states;
  - Stochastic dynamics that approximately follow energy gradients or do structured sampling;
  - Potentially interpreting trajectories as geodesics in some effective information geometry.

So you could do something like:

1. **Discretize the state space** of your OT problem (e.g., neurons, lattice sites, simplicial complex vertices, etc.).
2. **Define energy** on joint configurations (x_0, x_1, \dots, x_T) that encodes:
  - Local step cost approximating kinetic energy (like \|x_{t+1} - x_t\|^2);
  - Boundary terms enforcing match to initial and final distributions;
  - Optional entropy-like regularization.
3. **Run block Gibbs / MCMC** over this spatio-temporal factor graph:
  - Each “time slice” is a layer in the PGM.
  - Local factors encode transport cost between slices.
  - Sampling the joint configuration corresponds to drawing transport paths.
4. The MAP or typical samples under this energy correspond to approximate discrete OT geodesics.

On hardware like Extropic’s, where local random updates are cheap, this could be extremely natural: OT as “physically relaxing” a field (the transport plan) to minimal energy.

---

### 5. Relation to elonlit-style OT & information geometry

The elonlit-type stuff leans into:

- Information geometry, geodesics in statistical manifolds.
- OT as a nice geometry for distributions.
- Sometimes linking OT to thermodynamics, free energy, KL, etc.

EBMs + stochastic thermodynamics are already sitting in:

- Free-energy minimization.
- Information-theoretic functionals (KL, cross-entropy).
- Energy landscapes with stochastic dynamics approximating gradient flows.

So bridging:

- View OT as *just another functional* over distributions (cost + entropy).
- View THRML/EBMs as giving you:
  - A way to *parameterize* distributions and their transitions.
  - A way to *simulate gradient flows* in those spaces via stochastic dynamics.

Is it *exact* OT? In practice, no:

- You’ll be discretizing the space,
- Using approximate dynamics (finite time steps, finite temperatures),
- And living in some weird hybrid of Wasserstein-ish & KL-ish geometry.

But conceptually it’s very much in the same family:

> “Let energy + noise + local interactions do the work of finding transport plans.”

---

### 6. Concrete ways you could actually do this

If you wanted to make this a THRML hack project instead of a vibe:

1. **Discrete OT on a graph via EBM:**
  - Nodes: locations (or features) where mass lives.
  - Variables: mass assignments / occupation variables over time steps.
  - Energy:
    - Quadratic cost between neighboring times,
    - Penalty for deviating from initial/target marginals,
    - Maybe an entropy term.
  - Use THRML’s block Gibbs to sample paths / flows.
  - Compare resulting flow with classical OT solvers on small problems.
2. **Schrödinger bridge with THRML:**
  - Implement a discrete-time Markov chain as factors,
  - Condition on start/end marginals via energy terms,
  - Use block sampling to approximate bridge dynamics.
  - This *is* entropic OT on a finite state space.
3. **Information-geometric angle:**
  - Define an EBM family p_\theta.
  - Define an energy-based “metric” in parameter space via Fisher or Hessian of log Z.
  - Try to see whether geodesics in parameter space correspond to approximate OT paths in sample space for specific problems.
  - This connects “geodesics = natural gradient / Wasserstein gradient” viewpoint.

---

### 7. So: is the answer “yes”?

Summing it without the fluff:

- Optimal transport is an energy minimization problem *on distributions* with a particular geometric structure (Wasserstein).
- EBMs / THRML give you:
  - Explicit energy functionals,
  - Stochastic dynamics that implement approximate gradient flows / sampling.
- Using entropic OT / Schrödinger-bridge formulations, OT *is* a particular energy-based stochastic process problem.
- So **yes**, Extropic-style stochastic modeling (especially path- or graph-based EBMs sampled via geodesics/gradient flows) can be used to *implement, approximate, or simulate* OT.

You don’t get OT “for free,” but with the right energy & factorization, OT becomes a special case of “energy minimization via stochastic sampling,” which is exactly what THRML is designed to play with.
