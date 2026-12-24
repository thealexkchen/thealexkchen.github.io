# curvature

## Curvature, memorization and what changes with parameterization

**Research question:** can a model disentangle generalizable structure from idiosyncratic memorized examples by analyzing or perturbing directions in parameter space? The earlier dialogue proposes a Fisher-spectrum explanation; the hypothesis needs an identifiable perturbation test.

For regular likelihood models under the model-implied distribution, Fisher F = E[s sᵀ] = −E[∇² log pθ(y|x)], where s = ∇ log pθ(y|x). This is not an equality between every per-example gradient outer product, observed-data Hessian and empirical Fisher. The empirical Fisher uses observed labels and is a separate approximation; [Kunstner et al.](https://arxiv.org/abs/1905.12558) discuss its failure modes. K-FAC adds further factorization assumptions.

One important counterexample: rescaling two layers of a positively homogeneous neural net inversely can preserve its function while changing Euclidean Hessian sharpness. [Dinh et al.](https://proceedings.mlr.press/v70/dinh17b.html) show why sharpness itself is not an invariant measure of generalization.

### What to actually test

- Fit a synthetic dataset containing common mechanistic rules plus injected one-off memorized exceptions.
- Estimate leading and trailing curvature directions under the same fixed parameterization. Separately measure local loss curvature, gradient covariance and functional output changes.
- Perturb matched-norm directions in low/high/random eigenspaces while controlling Fisher/KL distance. Test generalization on unseen rule combinations, memorized-example retrieval, calibration and damage to unrelated tasks.
- Compare parameter coordinates with function-space distances; avoid calling small eigenvalues “memory” and large eigenvalues “reasoning” without causal evidence.

The related question about OOD epistasis is structurally similar: a local derivative can miss the finite contrast or tail behavior. A rank-one or low-rank model earns compression only if it preserves held-out interaction reversals and distributions.

Related: [diversity](https://www.alexkchen.com/2a363368162580e5a2d7ecd3c085b50c) · [Surprisal/Fisher Information/Curvature](https://www.alexkchen.com/2a263368162580939fbae50f1652b33d). Physical membrane curvature, statistical manifold curvature and loss Hessians are not interchangeable.

---

### Original AI explanation (retained)

The older answer's linked paper could not be identified from the page alone; its universal assertions about the Fisher spectrum should not be treated as verified results.

Short answer: you mixed two levels. Per-example memorization is sharp and brittle; the *aggregate* weight directions that store lots of memorized junk are low-curvature.

Here’s the tidy version without hand-waving:

- **Per-example view (around a single memorized sample):**

  If a model has essentially memorized a point, the loss landscape near the parameters that fit that point is **high curvature** (sharp). Tiny parameter nudges spike the loss, which is why it’s brittle: the model clings to that datapoint like a raccoon to a trash can. Multiple papers report this sharpness signal for memorized or mislabeled points.

- **Population/weight-space view (averaged over many points):**

  When you average curvature across data to get a spectrum over weight directions (e.g., via K-FAC/Fisher bases), the **consistent, shared mechanisms** (generalization) stack coherently and live in **higher-curvature** directions. The idiosyncratic stuff that supports recitation points in lots of different directions, cancels in the average, and sinks into the **low-curvature** tail. Editing out those low-curvature components suppresses untargeted recitation while mostly keeping reasoning intact. That’s the central result of the paper you linked.

What this says about **Fisher information**:

- For models trained with cross-entropy, the Fisher Information Matrix (FIM) equals the expected Hessian of the negative log-likelihood, so “curvature” and “Fisher” are talking about the same beast in different outfits:

  F = \mathbb{E}[\nabla_\theta \log p_\theta(y|x)\nabla_\theta \log p_\theta(y|x)^\top] = \mathbb{E}[\nabla^2_\theta(-\log p_\theta(y|x))].

  The paper explicitly uses a K-FAC approximation to analyze this spectrum.

- **Per-example:** memorized samples tend to have **large local Fisher/curvature** along the directions that overfit them. That’s the brittleness signal.
- **Aggregate spectrum:** the **low-eigenvalue (low-Fisher) directions** of the weight-space curvature basis disproportionately carry memorized, narrow features; the **high-eigenvalue (high-Fisher) directions** encode broadly useful structure. Prune the former, keep the latter.

So your slogan, cleaned up:

- **Memorization is brittle because it’s sharp per sample,** not because it’s globally high-curvature in the model’s weight basis.
- **In the Fisher/curvature spectrum averaged over data, memorization mostly inhabits low-curvature, low-Fisher directions;** generalization occupies higher-curvature, higher-Fisher ones. Edit there accordingly.

If only human memory came with a K-FAC slider. You’d finally forget that one horrible ninth-grade presentation and keep the useful parts like, you know, reading.
