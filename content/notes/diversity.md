# diversity

## Diversity of observations versus diversity of validated mechanisms

The original note's strong intuition is that sampling varied examples can improve coverage across directions, instead of repeatedly learning one overwhelmingly common mode. The mathematical caveat: diverse examples need not reduce the top Hessian/Fisher eigenvalue or improve conditioning.

For gradients g, the second moment M = E[ggᵀ] decomposes as Cov(g) + E[g]E[g]ᵀ. The SGD gradient noise covariance is the first term, not M itself except at zero mean (and batch sampling changes the scaling). Model-implied Fisher, empirical gradient second moment and Hessian should be defined separately. [Kunstner et al.](https://arxiv.org/abs/1905.12558).

A simple two-dimensional illustration: all examples with gradient (1,0) give diag(1,0). Equally sampling (1,0) and (0,1) gives diag(1/2,1/2), which improves coverage. But replacing the second with (0,10) gives diag(1/2,50), increasing the top eigenvalue and creating strong anisotropy. The actual sample magnitudes, not just variety, control the spectrum.

### Connect to diversity selection and experimental design

The earlier Flagship project compared learned descriptors and direct judge feedback in cost-aware diversity selection ([team review](https://github.com/fsp-pi/Hackathon-Scientific-Discovery/blob/5d52dad9bd919b00f413bb3909aba1b0794a743e/ui/public/reviews/round-3.html#L538-L939)). The adaptive perturbation idea makes another distinction: differences between possible experiments matter only if they help predict a withheld regime or discriminate mechanisms. Which representation makes meaningful distinctions visible is itself a hypothesis.

A useful benchmark compares random, balanced, gradient/descriptor diversity, novelty and target-directed disagreement selection at equal sample cost. Track participation ratio (tr M)²/tr(M²), held-out predictive score, uncertainty/calibration, useful distinct findings and acquisition rounds. A flatter spectrum is a diagnostic, not the objective. [Lehman & Stanley](https://doi.org/10.1162/EVCO_a_00025) is a motivation for exploring behavioral novelty, not evidence that it universally maximizes downstream utility.

See [Sparsity](https://www.alexkchen.com/24063368162580aaabb4e7d59ff06a31) and [curvature](https://www.alexkchen.com/2a36336816258033b610c912bec045fb). A large latent repertoire, sparse activation and meaningful diversity can coexist.

---

### Original exploratory note (retained)

Short version: sampling diverse data tends to **flatten the loss in the “spiky” directions** and **spread curvature more evenly**. You trade a huge top eigenvalue or two for a broader, healthier spectrum. Like replacing one screaming smoke alarm with several sensible CO₂ sensors.

Here’s the mechanics without the hand-waving:

- **Curvature = Hessian/Fisher.** For cross-entropy-ish setups, the Fisher F=\mathbb E[g\,g^\top] tracks curvature. Diversity sampling changes the data distribution inside that expectation, so it changes the spectrum of F.
- **Less colinearity, more isotropy.** When batches cover varied modes/classes/views, per-example gradients are **less aligned**. Averaging outer products reduces one or two dominant directions and **shrinks** \lambda_{\max}, while lifting smaller eigenvalues. Net effect: **better-conditioned** F (lower \kappa=\lambda_{\max}/\lambda_{\min}), more isotropic curvature.
- **Flatter sharp bits, sturdier shared bits.** Diversity reduces overemphasis on a narrow slice of the data, which:
  - **Flattens** the “memorization” directions that used to spike the landscape around specific samples.
  - **Concentrates curvature** in directions corresponding to features shared across modes (mid/high spectrum), improving generalization.
- **Trace can go either way.** \mathrm{tr}(F)=\mathbb E[\|g\|^2] may **decrease** if diversity prevents overfitting spikes, but it can **increase** if you add genuinely harder examples. The important change isn’t the scalar trace; it’s the **shape** of the spectrum.
- **Noise geometry improves.** SGD noise covariance mirrors F. More diverse mini-batches make the noise **more isotropic**, which empirically helps escape razor-sharp minima and stabilizes steps at the same learning rate.
- **Regularization by sampling.** Diversity acts like an **implicit regularizer**: it smooths the empirical risk by forcing the model to satisfy many heterogeneous constraints at once, which discourages narrow, high-curvature pits.

Practical knobs if you’re not just philosophizing:

- Use **stratified** or **class-balanced** sampling; add **uncertainty + diversity** selection (k-center, DPPs, coreset/herding, gradient-matching).
- Track curvature proxies before/after: top Hessian/Fisher eigenvalues (Lanczos), **condition number**, and an **isotropy score** like participation ratio

  \mathrm{PR} = (\mathrm{tr}F)^2 / \mathrm{tr}(F^2). If PR goes up and \lambda_{\max} goes down, you flattened the spikes without killing signal.

Bottom line: diversity sampling doesn’t magically “lower curvature” everywhere. It **redistributes** it: fewer knife-edge directions, more evenly spread, which is exactly what you want unless your brand is memorizing trivia like a goldfish with a spreadsheet.
