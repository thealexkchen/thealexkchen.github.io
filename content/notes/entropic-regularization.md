# Entropic Regularization

## Entropic regularization: what the entropy term actually buys

> The durable insight is exponential factorization and KL projection, not that entropy is the only useful regularizer. The original AI explanation has incorrect L1, entropy-scaling and entropy-production claims; this reading guide corrects them before the preserved transcript.

### The mathematically precise starting point

For nonnegative probability vectors a, b, define U(a,b) = {T ≥ 0: T1 = a, Tᵀ1 = b}. Entropic OT solves:

```math
\min_{T\in U(a,b)}\langle C,T\rangle+\varepsilon\sum_{ij}T_{ij}(\log T_{ij}-1).
```

For positive marginals and finite costs, the strictly convex problem has a unique positive coupling. Stationarity gives

```math
T_{ij}=u_i\exp(-C_{ij}/\varepsilon)v_j,
\qquad u=a/(Kv),\quad v=b/(K^Tu).
```

The divisions are elementwise; K is the Gibbs kernel. This is alternating marginal scaling (Sinkhorn), equivalently KL projection of an appropriately normalized kernel onto the transport polytope. The row target is a, the column target b. See [Cuturi 2013](https://papers.neurips.cc/paper_files/paper/2013/hash/af21d0c97db2e27e13572cbf59eb343d-Abstract.html). Small ε can produce underflow and slow convergence; use log-domain stabilization and report marginal residuals.

### A two-by-two example worth remembering

Let a = b = (1/2,1/2), C have zero diagonal and unit off-diagonal. Symmetry forces the two diagonal entries to equal each other, and likewise the off-diagonal entries. The off-diagonal transported mass is exactly 1/(1 + exp(1/ε)).

| ε | Total mass transported off-diagonal |
| --- | --- |
| 0.1 | 0.0000454 |
| 0.5 | 0.119203 |
| 1 | 0.268941 |
| 5 | 0.450166 |
| ∞ | 0.5 |

This is an analytic example, not a benchmark runtime. Entropy deliberately blurs the plan as ε grows; it is not a guarantee of improved fidelity. If a or b is zero, appropriate kernel support and feasible marginal conditions need handling.

### Corrections to the old answer

- On the balanced nonnegative transport polytope, ||T||₁ = Σ Tᵢⱼ = 1. Ordinary L1 is **constant**, so adding λ||T||₁ cannot promote sparsity. Squared L2, group penalties or support constraints can change the coupling; [Blondel et al.](https://proceedings.mlr.press/v84/blondel18a.html) explicitly analyze smooth and sparse OT and efficient algorithms beyond plain Sinkhorn.
- For H(T) = −ΣTᵢⱼ log Tᵢⱼ, H(αT) = αH(T) − α log(α) ΣTᵢⱼ, not H(T) plus a constant. Rescaling C and ε together leaves the minimizer unchanged; rescaling only C changes the regularization tradeoff.
- Chi-squared divergence is nonnegative when properly defined. Negative entropy, not concave Shannon entropy, generates KL as a Bregman divergence on normalized positive measures. Its simplex conjugate is log-sum-exp. No general theorem singled out in the original note proves that entropy is the only sensible computational or physical regularizer.
- The Gibbs analogy is exact at the level of an objective or reference measure; it does not make every optimal transport plan a physical trajectory, every unregularized plan deterministic, or ε a laboratory temperature.

### Entropy versus free energy: the Fokker–Planck correction

For overdamped drift −∇V, diffusivity D > 0, appropriate no-flux/decay boundaries and normalizable equilibrium π ∝ exp(−V/D),

```math
\partial_t\rho=\nabla\cdot(\rho\nabla V)+D\Delta\rho.
```

The decreasing quantity is KL(ρ\_t||π) (equivalently free energy up to constants):

```math
\frac{d}{dt}\mathrm{KL}(\rho_t\|\pi)
=-D\int\rho_t\left\|\nabla\log(\rho_t/\pi)\right\|^2dx\le0.
```

This is a relative Fisher-information dissipation identity, not monotone increase of bare Shannon entropy. An initially wide Gaussian in a harmonic confining potential narrows toward a smaller stationary variance; its differential entropy decreases while its relative entropy also decreases. A thermal bath does not hold the system's mean energy constant during relaxation. The [Jordan–Kinderlehrer–Otto scheme](https://doi.org/10.1137/S0036141096303359) is a Wasserstein free-energy gradient flow, not in general an endpoint-constrained geodesic.

### Why this matters for the earlier research discussions

Use regularization to encode a prior about which coupling is useful, then evaluate decisions on the held-out quantity. For trajectory inference from destructive single-cell measurements, entropy does not identify which individual cell became another: the bridge depends on its reference dynamics and assumptions. See [optimal transport](https://www.alexkchen.com/2ae63368162580f190f3ea88728b82e1) for the path-level distinction and a proposed benchmark. Compare Sinkhorn, debiased Sinkhorn divergence (when a distributional discrepancy is the goal), sparse regularization and a mechanistic kinetic model using identical data and independent validation.

---

### Prior model-generated exploration (retained; superseded where contradicted)

---

### The Core Answer: Entropy → Exponential Form→ Fast Algorithm

The choice of entropy regularization is **not arbitrary** - it's the unique regularizer that enables the Sinkhorn algorithm!

Here's the chain:

**Entropy regularization**
→ Solution has **exponential/Gibbs form**
→ Enables **multiplicative updates**
→ **Sinkhorn algorithm**

Let me unpack this...

---

### 1. The Mathematical Magic: KKT Conditions

When you solve:

```
min Σᵢⱼ Mᵢⱼ Tᵢⱼ - ε·H(T)
subject to: marginals = a, b
```

The **optimal solution** has the form:

```
T*ᵢⱼ = uᵢ · exp(-Mᵢⱼ/ε) · vⱼ
```

This exponential/Gibbs form is **unique to entropy**!

**Why does this matter?**

The constraints `Σⱼ Tᵢⱼ = aᵢ` become:

```
uᵢ · Σⱼ exp(-Mᵢⱼ/ε) · vⱼ = aᵢ

⟹ uᵢ = aᵢ / Σⱼ Kᵢⱼ vⱼ    (where K = exp(-M/ε))
```

This is a **simple division**! That's why Sinkhorn works - just alternate between computing `u` and `v` with divisions and matrix multiplications.

---

### 2. Why Other Regularizers Don't Work As Well

Let's see what happens with alternatives:

#### L2 Regularization: ||T||²

```
min Σᵢⱼ Mᵢⱼ Tᵢⱼ + λ·||T||²
```

**Optimal form:** `T*ᵢⱼ = max(0, -Mᵢⱼ/2λ + dual variables)`

**Problem:**

- No closed form for `T` given dual variables
- No exponential structure
- Can't derive a simple iterative algorithm like Sinkhorn
- Need to solve full optimization problem

#### L1 Regularization: ||T||₁

```
min Σᵢⱼ Mᵢⱼ Tᵢⱼ + λ·||T||₁
```

**Problem:**

- Encourages sparsity (many zeros)
- Not smooth (non-differentiable at 0)
- No exponential form
- Computationally similar to unregularized OT

#### TV (Total Variation)

**Problem:**

- Non-smooth
- Doesn't respect the coupling structure
- No special algorithmic structure

---

### 3. The Deeper Reason: Maximum Entropy Principle

Entropy regularization says: **"Among all transport plans with similar cost, pick the most random/uncertain one"**

This is the **Maximum Entropy Principle** from information theory:

> When you have constraints but incomplete information, the distribution that makes the fewest additional assumptions is the maximum entropy distribution.

**Example:**

```
You know:
- Average energy of gas molecules (constraint)
- Number of molecules (constraint)

Maximum entropy distribution → Boltzmann/Gibbs distribution!
This is exactly what entropic OT gives you.
```

**Why is this desirable?**

- Doesn't artificially introduce structure
- Most robust to noise/perturbations
- Justified by information theory

Other regularizers (L2, L1) impose arbitrary structures that may not reflect reality.

---

### 4. Physical Interpretation: Thermodynamics

Entropy regularization corresponds to **adding temperature** to the system!

**Exact OT** = Transport at **zero temperature**

- Particles follow deterministic paths
- Perfectly efficient but brittle
- Quantum ground state

**Entropic OT** = Transport at **temperature T = ε**

- Particles have thermal fluctuations
- Paths are probabilistic
- Realistic physical process!

**Second Law of Thermodynamics:** Entropy increases!

Entropic regularization naturally emerges from physics - it's how actual diffusion and heat transfer work.

**Other regularizers have no physical interpretation.**

---

### 5. Unique Mathematical Properties

#### A. Strong Convexity

Entropy is **strictly convex**:

```
-H(T) = Σᵢⱼ Tᵢⱼ log(Tᵢⱼ)
```

Second derivative: `∂²(-H)/∂T² = 1/T > 0`

**This ensures:**

- Unique optimal solution
- Fast convergence
- Numerical stability

L2 is also strongly convex, but doesn't give the exponential form!

#### B. Scale Invariance

Entropy has special scaling properties:

```
H(αT) = H(T) + constant
```

This makes the algorithm insensitive to overall scale - you just need to tune one parameter ε.

#### C. Legendre Dual Structure

Entropy is the Legendre conjugate of the log-partition function:

```
H*(f) = log Σᵢ exp(fᵢ)
```

This duality structure enables:

- Dual formulations
- Connection to log-sum-exp
- Natural gradient descent interpretations

---

### 6. Connection to Statistical Mechanics

The Gibbs distribution is **fundamental** in statistical mechanics:

```
P(state) ∝ exp(-Energy(state) / kT)
```

Entropic OT **is** finding the Gibbs distribution where:

- Energy = transport cost `Mᵢⱼ`
- Temperature = regularization `ε`
- Boltzmann constant = 1

**This is not just an analogy** - it's literally the same mathematics!

The partition function:

```
Z = Σᵢⱼ exp(-Mᵢⱼ/ε)
```

The Sinkhorn algorithm is computing marginals of a Boltzmann distribution!

---

### 7. Information Geometry

Entropy defines a **natural geometry** on the space of probability distributions (Fisher information metric).

When you do entropic OT, you're:

1. Moving in the space of couplings
2. Using the information-geometric distance
3. Following the most "information-efficient" path

**Bregman divergence:** Entropy generates the KL divergence as its Bregman divergence:

```
D_H(P||Q) = KL(P||Q)
```

This connects entropic OT to:

- Natural gradient descent
- Exponential families
- Information projections

---

### 8. Algorithmic Uniqueness: Why Sinkhorn Works

The **structure** of entropic OT enables Sinkhorn:

```
# Why this works:
T = diag(u) @ K @ diag(v)  # Kernel form

# Marginal constraints:
T @ 1 = b  ⟹  diag(u) @ K @ diag(v) @ 1 = b
           ⟹  u ⊙ (K @ (v ⊙ 1)) = b
           ⟹  u = b / (K @ v)  # Simple division!
```

**Key insight:** The exponential form `K = exp(-M/ε)` makes constraints **decouple** into simple ratios!

With L2 regularization, the constraints couple in complex ways → no simple algorithm.

---

### 9. Why Not Other f-divergences?

You could regularize with other divergences:

#### KL divergence from uniform:

```
min Cost + λ·KL(T || U)
```

**Problem:** This IS entropy regularization!

```
KL(T||U) = -H(T) + constant
```

#### Squared Hellinger distance:

**Problem:**

- No exponential form
- Complicated derivatives
- No clean algorithm

#### Chi-squared divergence:

**Problem:**

- Can be negative
- No exponential structure
- Harder to optimize

**Bottom line:** Other divergences either reduce to entropy or lose the computational benefits.

---

### 10. What About Quadratic Regularization?

Some recent work uses **quadratic** regularization:

```
min Cost + λ·||T - T₀||²
```

**Pros:**

- Also smooth and convex
- Can be faster than Sinkhorn for small ε

**Cons:**

- Need to solve a linear system (not just matrix multiplies)
- No Gibbs form → can't use Sinkhorn
- No physical/information-theoretic interpretation
- Typically slower for large problems

It works, but doesn't have the elegant structure of entropy!

---

### 11. The Fundamental Theorem

There's actually a **uniqueness theorem**:

> Entropy is the ONLY regularizer that:

> 1. Makes the problem strongly convex
> 2. Preserves the exponential family structure
> 3. Enables the Sinkhorn algorithm (multiplicative updates)
> 4. Corresponds to maximum entropy principle

This isn't just convenient - it's **mathematically privileged**!

---

### 12. Practical Comparison

Let me show you what happens with L2:

```
# Entropy regularization
def sinkhorn(M, reg):
    K = np.exp(-M / reg)  # Gibbs kernel
    u = np.ones(n)
    for _ in range(100):
        v = b / (K.T @ u)
        u = a / (K @ v)
    return u[:, None] * K * v[None, :]

# L2 regularization
def l2_regularized_ot(M, reg):
    # Need to solve: (M + 2*reg*I) @ T = dual
    # Requires iterative solver or linear system
    # No simple closed form!
    # Much slower, no clean algorithm
    return scipy.optimize.minimize(...)  # Generic optimizer
```

**The difference is stark:** Entropy → clean algorithm, L2 → generic optimization.

---

### Summary: Why Entropy is Special

1. **Algorithmic:** Enables Sinkhorn (exponential form → multiplicative updates)
2. **Physical:** Natural connection to thermodynamics and diffusion
3. **Information-theoretic:** Maximum entropy principle (least assumptions)
4. **Mathematical:** Strongly convex + exponential family structure
5. **Geometric:** Natural metric on probability distributions
6. **Unique:** Only regularizer with all these properties
7. **Efficient:** Simple matrix operations, GPU-friendly
8. **Interpretable:** "Add randomness/temperature to transport"

**Other regularizers:**

- L2: No exponential structure, no simple algorithm
- L1: Not smooth, encourages sparsity (often undesirable)
- Other f-divergences: Either reduce to entropy or lose benefits

**TL;DR:** Entropy is not just "a" regularizer - it's **THE** regularizer that makes everything work. It's the unique choice that simultaneously satisfies computational, physical, information-theoretic, and mathematical desiderata. Using anything else sacrifices at least one of these crucial properties!

The fact that the **same** mathematical structure appears in physics (Boltzmann), information theory (maximum entropy), and optimization (Sinkhorn) is not coincidence - it's deep mathematical truth!

ENTROPIC OPTIMAL TRANSPORT

[Center for Intelligent Systems CIS EPFL: "Optimal Transport for Statistics and Machine Learning" Prof…](https://www.youtube.com/watch?v=G8KsRBWb1PE&t=2272s)

====

Short answer: **only when the Fokker–Planck ride is over**.

Until then, its densities are generally *less* (sometimes much less) entropic than the Boltzmann equilibrium they’re inching toward.

---

### Why Boltzmann owns the entropy crown

For a system with Hamiltonian H(x) in contact with a heat bath at temperature T:

\rho_{\text{Boltz}}(x)=\frac{e^{-\beta H(x)}}{Z},\qquad \beta=\frac1{k_{\mathrm B}T}.

This distribution **maximises the Gibbs/Shannon entropy**

S\bigl[\rho\bigr]=-k_{\mathrm B}\!\int\rho\ln\rho\,dx

subject to the single constraint \langle H\rangle=\text{const.}  That optimisation problem has a unique winner, so no competing Fokker–Planck snapshot can beat its entropy without also changing the average energy (which would break the thermostat rules).

---

### How the Fokker–Planck movie works

A Fokker–Planck equation for overdamped Langevin dynamics reads

\partial_t\rho_t = \nabla\!\cdot\!\bigl( \rho_t\,\nabla V \bigr)
\+ D\,\Delta\rho_t ,

with V(x)=H(x)/(k_{\mathrm B}T) when detailed balance holds.  The **H-theorem** then gives

\frac{d}{dt}\Bigl(S\bigl[\rho_t\bigr]-S\bigl[\rho_{\text{Boltz}}\bigr]\Bigr)
= -\,\underbrace{D \!\int \rho_t\,\bigl\lVert
\nabla \ln\frac{\rho_t}{\rho_{\text{Boltz}}}\bigr\rVert^{2}dx}\_{\text{≥ 0}} .

Entropy **monotonically increases** (relative entropy decreases) until \rho_t collapses onto \rho_{\text{Boltz}}.  Any earlier frame in the movie has strictly lower entropy—by an amount set by that Fisher-information-looking integral.

---

### So, are they “as high”?

- **Early or mid-diffusion:** Nope. Entropy is climbing the hill but hasn’t reached the summit.
- **At stationarity (** t\to\infty **):** Yes—Fokker–Planck has relaxed into the Boltzmann distribution, so the entropies match by definition.
- **If detailed balance is broken (active matter, external drive):** There *is* no Boltzmann-style maximiser; the steady state still satisfies a Fokker–Planck equation, but its entropy can even be *lower* than some transient states because energy is being pumped in elsewhere. Max-entropy arguments cease to apply.

---

#### One-liner to remember

**Fokker–Planck increases entropy; Boltzmann already maximised it.**

Until the former converges to the latter, it’s literally lagging behind in the disorder league.
