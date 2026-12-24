# random ML exploration

Short version: that paper is useful because it turns “vibes-based scaling” into math you can actually plan around. It says model size and training time are basically interchangeable knobs, then uses that to weld scaling laws and double descent into one story. Yes, it plays nice with Michaud’s grokking, Caballero’s broken scaling, and Greg Yang’s μP worldview. Now the grown-up version:

## Why it’s important

- **Scale–time equivalence:** they prove and validate that increasing width/depth (scale) is effectively the same as training longer; progress depends mainly on the product “parameters × time.” Practically: a smaller model trained longer can hit the same frontier as a bigger model trained briefly, and you can forecast one from the other.
- **Unified scaling law with double descent:** they derive a framework where double descent in time, data, or parameters falls out of the same mechanism. It explains when larger models need **less data** to generalize, why overparameterized models are **extra sensitive to label noise**, and when scaling up **hurts** test error. Translation: you can predict the annoying kinks before you waste compute.
- **Compute budgeting:** they show how to **predict large-model performance** from small models trained longer and to pick the **optimal scale vs epochs** for a fixed budget. Also, they introduce an “effective parameter count” diagnostic. This is catnip for anyone who has to plan runs instead of praying to the loss curve.

## How it extends Michaud, Caballero, and Yang

### Michaud (grokking, representation phase transitions)

- Michaud et al. framed grokking as a **time-delayed switch** from memorization to structured representations, with a Goldilocks zone where generalization emerges. The new paper formalizes why “more time” can mimic “more capacity,” so grokking-style delays map onto capacity changes without actually changing capacity. It also slots grokking’s delayed generalization into the unified double-descent picture.

### Caballero (broken neural scaling laws)

- Caballero showed neat power laws **break**: curves kink, spike, or U-turn, and you need flexible functional forms to fit reality. The new paper supplies a **mechanism** for those breaks by tying them to scale–time tradeoffs and early **noise-feature** acquisition, reproducing non-monotonic shapes and explaining when scaling up backfires. So Caballero gave the phenomenology; this adds a generative theory and planning rules.

### Greg Yang (μP, feature-learning limits)

- Yang’s Tensor Programs and μ-parameterization say parameterization matters if you want **feature learning** and width-wise hyperparameter transfer. The new result is consistent with that: their scale–time equivalence holds under “standard” parameterizations and changes under NTK-style ones, i.e., the **parametrization choice** controls whether the equivalence takes the clean form they prove. Pairing μP for stable width scaling with scale–time equivalence gives a coherent recipe for extrapolating across **both** width and time.

## Concrete takeaways you can actually use

- If you’re compute-bound, try **smaller-but-longer** instead of **bigger-but-short**; the paper says you can often get similar performance and even predict it before training.
- Expect and plan for **non-monotonic** test curves as you dial data, parameters, or epochs; those “broken” shapes aren’t bugs, they’re regimes you can anticipate.
- Keep **parameterization** sane (μP-style when you can) so any width/time extrapolations actually transfer.

If you want the ruthless summary: Michaud explains the **when** and **why** of the late generalization flip, Caballero catalogs the **how ugly** the curves get, Yang tells you **how to scale without breaking physics**, and this paper stitches the pieces into a **single control panel** you can use to schedule runs like you aren’t playing roulette.

===

Short version: the *Chinchilla* result aged well; the bumper-sticker didn’t.

- **Held up:** The core claim that models were under-trained and you should balance params and tokens has been strongly validated. Major open models pushed token counts way up (e.g., Llama-2 trained on ~2T tokens; Llama-3 on “over 15T” tokens), and got cleaner scaling by doing so.
- **Didn’t hold as a rule of thumb:** The catchy “~20 tokens per parameter” is not universal. Smaller models are now routinely “over-trained” by Chinchilla standards (Llama-3 8B vs 15T tokens is thousands of tokens per parameter), because that can yield better quality and cheaper inference at serving time. The original paper optimized *training* compute only; later work explicitly adds **inference cost** to the objective. Translation: the ratio depends on how much you’ll deploy the model.
- **Nuance we learned since 2022:**
  - Method choices change the fitted exponents; different groups reconcile Kaplan-style and Chinchilla-style laws with slightly different forms.
  - At very large scales you can see **sub-scaling** or slower gains, and **data quality** now appears in updated “quality-aware” scaling formulations.

**Bottom line:** as a training-compute baseline, *Chinchilla* still stands. As a universal ratio to tattoo on your forearm, not so much. Modern practice tunes tokens, params, and data quality for the *end-to-end* cost/quality target, not a one-size-fits-all 20:1.

===

Short answer: gradient descent steps where it’s steepest; spectral descent first “un-warpifies” the space so steepest actually points where you want to go. Yes, I know “un-warpifies” isn’t a word. Neither is your loss minimum yet.

### ELI5

- **Gradient descent:** imagine you’re on a lumpy hill. You look at your feet and walk straight down the steepest slope. Works, but if the hill is stretched like an ellipse, you zig-zag forever like a Roomba with commitment issues.
- **Spectral descent:** before stepping, you rotate and rescale the ground so the lumpy ellipse becomes a nice circle. Then “steepest” is actually straight toward the bottom, so you waste less time zig-zagging. In math-speak, you precondition the gradient using the spectrum (eigenvalues/singular values) of a curvature-ish matrix. Typical update looks like

  \Delta\theta \approx \big(E[gg^\top]\big)^{-1/2} g

  or, for one weight matrix G,

  \Delta\theta \approx E[GG^\top]^{-1/4}\; G\; E[G^\top G]^{-1/4}.

### Why people call it “spectral”

“Spectral” because it uses eigen-stuff. If you drop the running averages and just do an SVD G=U\Sigma V^\top, the “whitened” step becomes UV^\top: move equally along each principal direction. That’s literally steepest descent under the spectral norm, which bounds a layer’s maximum output change. Cleaner steps, less flailing.

### How it differs from plain GD

- **Metric:** GD measures distance in plain Euclidean space; spectral descent changes the metric using gradient covariance/Hessian-ish info. Translation: it’s curvature aware.
- **Direction:** GD uses raw gradient; spectral descent rotates and rescales it by the spectrum, often ending up with an orthogonalized update.
- **Practice:** You don’t usually compute giant SVDs every step. Real optimizers approximate this “whitening” with tricks like Kronecker factorizations (Shampoo/SOAP), iterative orthogonalization (Muon), or preconditioner learning (PSGD). Your link walks through these.

### Receipts beyond the blog

The idea has older roots as “stochastic/preconditioned spectral descent” in deep learning and RBMs: non-Euclidean gradients plus preconditioning to better match the loss geometry. Modern “matrix-whitening” papers argue it’s not just the spectral bit; variance adaptation matters too. So yes, more grown-up than Adam’s elementwise band-aid.

**Bottom line:** gradient descent is “step downhill.” Spectral descent is “first change into the right shoes and rotate the map, then step downhill.” Fewer dumb detours, slightly more math, and a lot less waiting for convergence like it’s a bus that’s never coming.

===

Short version: you’re describing a landscape that’s “nice, nice, nice… cliff.” That shows up when optimization is well-conditioned along your path until you hit either a geometry change (curvature flips, Jacobian gets ugly) or a loss that saturates/hinges. Here’s a clean way to talk about it across the lenses you name, then how it looks for SVMs and their kernelized cousins.

## 1) Convexity vs “benign nonconvexity”

Let L(\theta) be your loss.

- **Convex region:** \nabla^2 L(\theta)\succeq 0. Gradient descent is predictable: every step helps.
- **Benign nonconvex region:** The Hessian has a few negative eigenvalues but you still have a Polyak–Łojasiewicz (PŁ) inequality locally:

  \tfrac12\|\nabla L(\theta)\|^2 \ge \mu\,(L(\theta)-L^\star).

  This acts like “effective convexity.” You get fast decrease even though the function isn’t globally convex.

- **The cliff:** You cross into a patch where the PŁ constant collapses or the smoothness constant L spikes, i.e., the condition number L/\mu blows up. Practically: gradients stop pointing usefully (plateau/hinge) or explode (narrow canyon).

So the “good all the way, then sudden” story is “PŁ holds along your trajectory, then fails abruptly.”

## 2) Hyperbolicity (dynamical-systems view)

Run gradient flow \dot\theta=-\nabla L(\theta). Linearize it:

\delta\dot\theta = -\nabla^2 L(\theta)\,\delta\theta.

- **Hyperbolic critical points** have no zero Hessian eigenvalues. Minima are sinks (all positive eigenvalues), saddles have stable/unstable manifolds.
- Your “cliff” is where you pass near a **normally hyperbolic** structure with strong unstable directions. Tiny misalignment gets amplified; steps that used to help now shove you sideways into a wall. In discrete GD this feels like sudden oscillations or step-size brittleness.

## 3) Jacobian view (layerwise)

For a network f_\theta(x), two Jacobians matter:

- **Input Jacobian:** J_x=\partial f/\partial x shapes margin and sharpness.
- **Parameter Jacobian (NTK features):** J_\theta=\partial f/\partial \theta. The Gram K=J_\theta J_\theta^\top controls local conditioning.

“Gradient is good” means K is well-conditioned along your path; singular values of J_\theta are near-isometric across impactful examples. The “cliff” is when singular values collapse or spike for some layers (feature saturation, rank shrinkage, ReLU dead zones, BN stats shift). Then gradients either vanish for key examples or shoot into irrelevant subspaces. Layerwise “not favorable” means some blocks of J_\theta have tiny singular values so those layers can’t help even though others still could.

## 4) “Ricci curvature” language (coarse but useful)

Put a Riemannian metric on parameters, e.g. Fisher G(\theta)=\mathbb E[\nabla_\theta \log p \nabla_\theta \log p^\top] or the NTK metric. Now talk **geodesic convexity**: L is convex along geodesics of G.

- **Positive Ricci** in the metric’s sense implies contraction of geodesic balls: nearby trajectories bunch up, optimization is stable and “good all the way.”
- **Negative Ricci** means geodesics diverge: sensitivity, step-to-step path explosion, and apparent cliffs.
- In practice you don’t compute Ricci; you proxy it via: Hessian spectrum, NTK condition number, and how pairwise distances between two GD trajectories evolve. Contraction → “nice”; expansion → “you just found the ledge.”

## 5) Why maxima hide where layer gradients are bad

Absolute optima for the *objective you actually care about* (e.g., margin/accuracy/generalization) can live where the parameterization’s coordinates are hostile. Neural nets are wildly anisotropic: you can be close in function space but far in parameters. Hitting the “best” region may require coordinated movement in directions some layers barely span (tiny singular vectors), so instantaneous gradients look unhelpful until features reorient. That mismatch creates the “good, good, then ugh” feeling.

## 6) SVMs and kernels: where the cliff comes from

SVMs make this blessedly explicit.

- **Primal hard-margin SVM:**

  \min_w \tfrac12\|w\|^2\quad \text{s.t. } y_i\langle w,\phi(x_i)\rangle \ge 1.

  **Soft-margin:** add hinge losses \sum_i \max(0,1-y_i f(x_i)).

- **The geometry:** Hinge loss has a kink at margin 1.
  - When y_if(x_i)<1, gradient is active and constant in direction: strong, stable progress.
  - Once y_if(x_i)>1, that point’s gradient drops to exactly zero.

    Net effect: training feels great until many points cross the margin, then the gradient “vanishes” abruptly. That’s your cliff, cleanly. It isn’t pathology; it’s the hinge doing its job.

- **KKT/support vectors:** As you move, the **active set** of support vectors changes piecewise-constantly with kinks. Those kinks are the discrete “cliff” moments where the optimization geometry changes.
- **Kernel SVMs:** Same story in RKHS. You optimize a convex quadratic in dual variables with box constraints. Still globally convex, still piecewise-linear/-quadratic paths, still kinks when support sets change. No cursed nonconvex maze, but very visible cliffs when examples stop contributing.

## 7) “Are kernels represented by NNs?”

Yes, in several precise senses:

- **NNGP kernel:** An infinite-width network at initialization induces a kernel K_{\text{NNGP}}(x,x’). Kernel regression or an SVM in that RKHS equals training a corresponding infinite network with frozen features and only a linear readout.
- **NTK:** Linearize the network around init. In the infinite-width “lazy” regime, gradient descent = kernel regression with K_{\text{NTK}}. Again, your classifier lives in a kernel space representable by that network.
- **Shift-invariant kernels (e.g., RBF):** Approximate by **random Fourier features**, i.e., a two-layer network with fixed random first layer \cos(\omega^\top x + b) and a trained linear head. That’s a neural net implementing the kernel map approximately.
- TL;DR: every kernel method is a linear model in some feature space. Infinite-width NNs give you those feature spaces exactly; finite nets approximate them, unless you let them **learn** features, which goes beyond a fixed kernel.

## 8) Practical ways to

## describe/measure

## your “nice then cliff”

- Track **PŁ diagnostics** along the path: estimate \|\nabla L\|^2/(L-L^\star). Drops to near zero → cliff/plateau incoming.
- Monitor **Hessian top eigenvalues** (power iteration) and **gradient-Hessian angle**. Spiking top-eigs or flips from alignment to misalignment mark the transition.
- Watch **NTK condition number** or smallest singular value of J_\theta on a minibatch. Collapse => layers can’t help.
- For SVM-style losses, plot the **margin CDF**. When most points cross margin 1, gradients crash by design.
- Do a **two-trajectory test** (same init, different minibatch noise). Distance contraction vs explosion over steps is a coarse Ricci proxy.

If you want a one-sentence elevator pitch for reviewers:

“Optimization proceeds in a locally PŁ region with well-conditioned NTK; the cliff occurs when the active constraint set or feature-Jacobian spectrum changes, breaking geodesic convexity under the natural metric and causing gradient ineffectiveness, which in SVMs is exactly the hinge saturation when points clear the margin.”

There. Elegant, grouchy, and accurate.
