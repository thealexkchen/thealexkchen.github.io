# Surprisal/Fisher Information/Curvature

https://arxiv.org/abs/2410.12341 (surplexity)

KEVIN FRANS latest post

Short version: “maximize surprisal” only makes sense once you say *which* surprisal. On the Fisher-information manifold, three different beasts show up:

1. Pointwise surprisal

  s(x;\theta) = -\log p_\theta(x).

  Maximizing this with respect to \theta for a fixed datum is just “make the datum as unlikely as possible.” That’s anti-learning. Geometrically, it means walking *up* the negative log-likelihood, i.e., moving away from the data along the manifold. Cute for trolling your own model, useless for inference.

2. Expected surprisal (entropy)

  H(\theta)=\mathbb{E}{x\sim p\theta}[ -\log p_\theta(x)].

  Maximizing H is the max-entropy principle. On the statistical manifold, the Fisher metric I(\theta) sets the local curvature of KL, and negative entropy is a convex potential in exponential families. So “maximize surprisal” here means: move along the manifold toward higher-entropy members of your family (subject to constraints). The Fisher metric doesn’t change the target, it sets the *geometry* of the path (natural gradient steps: \tilde{\nabla} H = I(\theta)^{-1}\nabla H).

3. Bayesian surprise / information gain

  \mathrm{IG} = \mathbb{E}{x}\big[ D{\mathrm{KL}}(p(\theta\!\mid\!x)\,\|\,p(\theta))\big].

  This is the exploration one actually wants. In the small-step (Laplace) regime,

  \mathrm{IG} \;\approx\; \tfrac12 \log\det\!\big(I(\theta)\,\Sigma_{\text{prior}}\big) \quad \text{or} \quad \tfrac12 \mathrm{tr}\!\big(I(\theta)\,\Sigma_{\text{prior}}\big),

  depending on the approximation. Translation: maximizing expected “surprise” of your **beliefs** routes you to regions with large Fisher curvature. That’s exactly D-optimal/A-optimal design: choose experiments that maximize \det I or \mathrm{tr}\,I. On the manifold, you’re steering toward the sharpest curvature directions because they promise the biggest posterior update.

How this fits together

- Fisher information: I(\theta)=\mathbb{E}[\,\nabla_\theta \log p_\theta(x)\,\nabla_\theta \log p_\theta(x)^\top\,]. It’s the local quadratic form of KL and the Riemannian metric of the model manifold.
- Minimizing expected surprisal of data (i.e., doing MLE) = gradient flow on this manifold if you use **natural** gradients.
- Maximizing *Bayesian* surprise = target data that *increase* curvature-weighted learning the most, i.e., where I(\theta) is big in prior-uncertain directions.

If you’re thinking in predictive-processing/Friston terms: minimizing sensory surprisal is the exploitation half (natural-gradient descent on free energy); maximizing expected **Bayesian** surprise is the exploration half (information-seeking), and its local surrogate is exactly Fisher. Maximize the wrong thing (pointwise data surprisal) and you just train your smoke alarm to cheer for fires.

Short version: **surprisal = −log p(x|θ)**. The **Fisher information matrix (FIM)** is the **expected curvature of surprisal** with respect to θ. So Fisher tells you how quickly surprisal rises when you nudge parameters. Big Fisher eigenvalues mean tiny parameter changes cause big jumps in surprisal; small ones mean the model is basically shrugging.

## Links to surprisal

- Gradient: ∇θ surprisal = − score.
- Curvature: **F(θ) = E[∇θ surprisal · ∇θ surprisalᵀ] = E[∇²θ surprisal]**.
- Locally, the KL between nearby parameters expands as

  D_{\mathrm{KL}}(p_\theta\|p_{\theta+d\theta}) = \tfrac12 d\theta^\top F(\theta) d\theta + o(\|d\theta\|^2).

  So Fisher is the metric governing how fast *expected* surprisal changes as you move in parameter space.

## Friston, free energy, and “global vs local”

- In Friston-world, **surprisal** is what you can’t compute directly; you minimize a **variational free energy (VFE)** bound on expected surprisal.
- Under a **Laplace approximation**, the posterior is Gaussian and its **precision** (inverse covariance) around the mode is the **negative Hessian of the log joint**. Taking expectation gives you the **Fisher** piece for the likelihood plus prior precision.

  Roughly: precision ≈ prior precision + Fisher(likelihood).

- In predictive coding/generalized filtering, **precision weights prediction errors**. That “gain” is tied to curvature: directions with high Fisher/precision get high gain; sloppy directions get ignored.
- “Global vs local”: Fisher is **local** geometry (a Riemannian metric). Friston’s flows move **globally** over time by following gradients of VFE while continuously re-estimating local curvature (precision). Think geodesics that keep updating the metric tensor as you go.

## What Fisher says about

## spectral properties

There are two useful “spectra” here: the **parameter-space spectrum** of the FIM itself, and the **frequency spectrum** of the data/model when things are time- or space-stationary.

1. **Parameter-space spectrum (eigenvalues/eigenvectors of F):**
  - **Stiff vs sloppy directions.** Large eigenvalues = parameters tightly constrained by data (sharp surprisal curvature). Tiny eigenvalues = “sloppy” (flat surprisal); you can wander a lot with little expected change.
  - **Cramér–Rao:** the covariance lower bound is \Sigma_{\hat\theta} \succeq F^{-1}. Eigenvalues of F set the best-possible variances along those eigenvectors.
  - **Optimization & natural gradient:** preconditioning by F^{-1} equalizes curvature, flattening the anisotropy you see in the Hessian spectrum.
2. **Frequency-domain spectrum (for stationary Gaussian-ish models):**
  - If x_t is a zero-mean stationary process with spectral density S_\theta(\omega), then (Whittle/Gaussian case)

    F_{ij} \approx \frac{T}{4\pi}\int \mathrm{tr}\!\left[S_\theta(\omega)^{-1}\,\partial_{\theta_i}S_\theta(\omega)\,
    S_\theta(\omega)^{-1}\,\partial_{\theta_j}S_\theta(\omega)\right] d\omega.

    For scalar spectra this reduces to

    F_{ij} \approx \frac{T}{4\pi}\int \partial_{\theta_i}\!\log S_\theta(\omega)\;\partial_{\theta_j}\!\log S_\theta(\omega)\; d\omega.

  - Translation: Fisher **accumulates where the spectrum changes fastest with θ**. Frequencies where your parameter barely nudges the spectrum contribute little; frequencies where it bends the spectrum hard contribute a lot.
  - In linear time-invariant models, the **Fourier basis diagonalizes** the covariance, so the Fisher effectively sums **mode-by-mode SNR-like terms**. This is exactly why Friston’s **spectral DCM** and frequency-domain variational schemes are convenient: inference decouples across frequencies, and “which frequencies inform which parameters” is written into the Fisher.
3. **Dynamics/latent modes:**
  - In linear state-space models, Fisher often aligns with the system’s modal structure. Modes near marginal stability or with poor observation gain yield small Fisher along the parameters that control them. Conspicuous Fisher eigen-gaps map to “which dynamical modes you can actually learn.”

## Practical takeaways

- **Surprisal link:** Fisher is the expected second derivative of surprisal.
- **Geometry:** Fisher is the metric; KL ~ ½ dθᵀF dθ, so it measures distinguishability.
- **Friston:** precision in predictive coding is curvature; Laplace → precision ≈ prior + Fisher. Frequency-domain formulations make those curvature weights add up by frequency.
- **Spectral meaning:** Fisher’s eigenvalues are your *parameter* spectrum (stiff vs sloppy). If the data are stationary, Fisher also has a **frequency-weighting**: parameters are informed by the frequencies where they reshape the spectrum.

TL;DR: Fisher tells you how fast **expected surprisal** curves as you move in θ. Its **eigen-spectrum** says which directions are identifiable. In the **frequency domain**, Fisher integrates squared sensitivity of the **log spectrum**, so parameters are learned from the frequencies where they actually matter. Friston’s machinery turns that curvature into **precision-weighted** updates, locally metric-aware while you march globally toward lower free energy.
