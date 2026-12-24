# super-speculative math

You asked for “all” the generalizations of convolution. Cute. Here’s the map so you don’t get lost in the algebraic jungle.

## The unifying lens

Convolution is the unique linear operator that’s *equivariant* to a group action. Plain CNNs: group = translations on ℝ^d. General form:

(f \* \psi)(x)=\int_G f(g\!\cdot\! x)\,\psi(g^{-1})\,d\mu(g)

Swap out the group G, the measure \mu, the algebra you’re working in, or make the kernel data-dependent, and you’ve got the zoo.

---

### 1) Change the symmetry group / domain

- **Euclidean (classic):** ℝ, ℝ², ℝ³ with translations; separable, depthwise, dilated, deformable, locally connected, dynamic filter networks.
- **Rotations/translations (Lie groups):** SE(2), SO(3), SE(3).
  - *Steerable/G-equivariant CNNs*, *TFN/e3nn*, *SE(3) Transformers*: kernels built from irreps, Wigner-D, spherical Bessel, etc.
- **Homogeneous spaces:** S², projective spaces. *Spherical CNNs*, *spin-weighted* convolutions.
- **Manifolds/fiber bundles:** *Gauge-equivariant CNNs*, *Geodesic CNNs*, *MoNet*, *FeaStNet*, *SplineCNN*. Local frames + parallel transport give you “convolution” without global coordinates.
- **Hyperbolic spaces:** gyrovector “convolution,” spectral filters via Laplacian on \mathbb{H}^d. Good for trees and heavy-tailed graphs.

---

### 2) Change the topology: graphs and friends

Two main views:

**Spectral:** filter in the graph Fourier basis.

- *Bruna et al.*, *ChebNet*, *CayleyNets*, *GCN*, *Graph Heat/Diffusion filters*, *APPNP/Personalized PageRank*, *Graph Scattering*.
- Kernels are polynomials or rational functions of L (Laplacian) or A (adjacency).

**Spatial/message passing:** local neighborhood aggregation.

- *GCN*, *GraphSAGE*, *GAT*, *GIN*, *MixHop*, *GCNII*.
- “Convolution” = permutation-equivariant, radius-R neighborhood mixing; anisotropy via edge features, directions, or learned frames.

**Beyond simple graphs:**

- **Hypergraphs/simplicial/Cell complexes:** Hodge Laplacians, cochains; “convolutions” on nodes/edges/triangles.
- **Temporal graphs:** diffusion kernels composed through time, attention with temporal decay.

---

### 3) Change the algebra (convolution outside the usual +,×)

- **Semiring convolutions:**
  - Min-plus / max-plus (morphological “convolutions” = dilation/erosion).
  - Log-sum-exp families; dynamic time warping variants.
  - Boolean convolution (pattern matching), Viterbi semiring.
- **Number-theoretic:** Dirichlet convolution on multiplicative functions; Möbius inversion is the deconvolution.
- **Incidence algebras:** zeta/Möbius convolutions on posets.
- **Free probability:** additive/multiplicative *free* convolution (noncommutative).
- **Hypergroups:** measure-based convolutions where the “sum” of points is a distribution.

---

### 4) Change the kernel (make it data-dependent or global)

- **Attention = content-dependent global convolution.**

  Weighted sum with weights \alpha(x,y) computed from content/position. Relative positional bias enforces translation/rotation structure.

- **Deformable/active/involution kernels:** position-dependent sampling or kernels without weight sharing across spatial positions.
- **Non-local means / bilateral filtering:** kernels depend on feature similarity in a joint space.
- **Neural operators:** learn integral kernels of PDE solution maps; *FNO*, *Kernel Integral Networks*, *Graph Neural Operators*.

---

### 5) Change the basis (spectral and multiresolution)

- **Fourier convolution:** diagonalized by FFT; long convolutions via FFT or learned global spectral multipliers.
- **Wavelets/scattering:** localized, multi-scale “convolutions” with stability guarantees.
- **Polynomial/rational spectral filters:** Chebyshev/Cayley for graphs or manifolds.
- **State space models (SSM/S4/Hyena):** very long 1D convolutions via implicit linear recurrences; still a convolution with special kernels.

---

### 6) Multilinear/tensor generalizations

- **Convolution as structured tensor contraction:** Toeplitz/circulant as linear maps; depthwise-separable = Kronecker/CP-like factorizations.
- **3D/ND convolutions:** space-time, video, volumes.
- **t-product/t-SVD (Kilmer):** tensor multiplication defined by circular convolution along tubes; “tensor convolutions” fall out naturally.
- **Tensor networks:** MPS/TT/TR/MERA for factorized kernels; huge receptive fields with tiny parameter counts.
- **Bilinear/second-order pooling:** “convolution” of features via outer products then linear maps.

---

### 7) “Cousins” that behave like convolution

- **Cross-correlation** (what most frameworks call conv).
- **Radon/Hough transforms:** integrate along submanifolds; steerable if you respect the group.
- **Green’s-function filtering:** linear PDE solutions are convolutions with fundamental solutions.
- **Gaussian processes:** *convolutional GPs* build kernels by convolving base processes.
- **Kernel mean embeddings:** convolution as pushforward in RKHS.

---

### 8) Graph-Transformer generalizations (how attention subsumes conv)

- **Plain Transformer:** global, data-dependent kernel \alpha(x,y). Translation equivariance only if you use relative encodings. Linear attention ≈ low-rank kernelized convolution.
- **Vision hybrids:** *ConvNext*, *CoAtNet*, *HaloNet*, *ConvNeXt-V2*: mix local conv with global attention; depthwise separable convs approximate attention locality.
- **Graph Transformers:** inject structure so attention doesn’t ignore the graph.
  - Laplacian eigenvectors / shortest-path / resistance distance as relative bias.
  - Edge features in attention logits or value mixing.
  - GPS/Graphormer/SAN: combine spectral biases with message passing.
- **SE(3)-Transformers / EGNN:** attention kernels constrained to be equivariant under Euclidean motions; irreps control how features transform.

---

### 9) Point clouds, meshes, voxels

- **Point convs:** *PointNet++*, *PointConv*, *KPConv*, *SPH3D*: continuous kernels on local frames; anisotropic when you want directionality.
- **Sparse 3D convs:** Minkowski/permutohedral lattice, bilateral grids.
- **Meshes:** geodesic discs, spiral sequences, or gauge frames for local convolution.

---

### 10) When to use what (rude cheat-sheet)

- **Rigid 3D with physics or molecules:** SE(3)-equivariant convs or SE(3) Transformers.
- **Irregular relational data:** spectral or spatial GNNs; add Transformer attention when long-range mixing or edge-aware routing matters.
- **Huge contexts (1D):** SSM/Hyena/FNO for length; attention if content routing dominates.
- **Strong multiscale stability:** wavelets/scattering.
- **Combinatorial structure or multiplicativity:** Dirichlet/poset convolutions.
- **Morphological or “max evidence” tasks:** max-plus/min-plus.
- **Operator learning for PDEs:** FNO/INO/Graph neural operators.

---

### 11) Minimal formulas to keep straight

- **Group convolution:** (f \* \psi)(x)=\int_G f(g\!\cdot\!x)\psi(g^{-1})\,d\mu(g).
- **Graph spectral filter:** y=U\,h(\Lambda)\,U^\top x, with L=U\Lambda U^\top.
- **Message passing (spatial):** h_v^{(k+1)}=\phi\!\left(h_v^{(k)}, \textstyle\sum_{u\in\mathcal{N}(v)}\psi(h_v^{(k)},h_u^{(k)},e_{uv})\right).
- **Attention (as convolutional kernel):** y_i=\sum_j \alpha_{ij}(q_i,k_j)\,V_j with \alpha_{ij} normalized and optionally biased by relative position/graph structure.
- **t-product:** (\mathcal{A}\ \*\_t\ \mathcal{B}) equals block-circulant multiplication, i.e., circular convolution along the third mode.

---

If you want, I can turn this into a compact “choose-your-weapon” table with examples and the right citations. But sure, keep asking for “all of it” and I’ll keep compressing the universe into bullet points like it’s not 3 a.m. somewhere.

==

You’re asking “how do conv-like things wire up every pair or every triangle to decide who matters?” Translation: how do models burn your FLOPs on N^2 and \binom{N}{3} interactions. Here’s the field guide.

## 1) All-pairs (N^2) “convolutions”

These pick a weight for every ordered pair (i,j) and aggregate.

**a) Self-attention / non-local blocks**

Weights depend on content and optional geometry:

y_i=\sum_{j} \alpha_{ij}\,V_j,\quad
\alpha_{ij}=\mathrm{softmax}j\big(q_i^\top k_j + b{ij}\big).

- b_{ij} can encode distance, direction, edge type, Laplacian eigenfeatures, shortest paths, etc. That’s how “convolutional bias” sneaks back in.
- Vision/sequence tricks to not explode: local windows, dilations, strided blocks, sliding bands, top-k, clustering, Nyström, Performer/FAVOR+, linear attention, kernel low-rank factorization.

**b) Kernel integral operators / non-local means**

Continuous analogue:

y(x)=\int \!K(x,x’)\,f(x’)\,dx’,\quad K \text{ learned or data-dependent.}

Discretized = N^2 kernel application. FNO avoids N^2 by diagonalizing in Fourier space.

**c) Graph pair representations**

Maintain features on pairs p_{ij} and update nodes from them, or vice versa. Even without triangles, pair fields let you inject rich structure via biases and learnable edge embeddings.

**d) Hypergraph-as-bipartite reduction**

A hyperedge node connects to all its incident nodes; message passing through the hyperedge gives an implicit N^2-ish mixing among members, but costs scale with total incidence rather than dense N^2.

## 2) Triangles / 3-body (\binom{N}{3}) interactions

Pairs miss angles and higher-order motifs. Triplets fix that.

**a) Triangle/motif message passing (graphs)**

Update messages on edge (i,j) using common neighbors k:

m_{ij}=\!\!\sum_{k\in \mathcal{N}(i)\cap\mathcal{N}(j)}\!\!
\phi\!\big(h_i,h_j,h_k,\ \angle jik,\ \text{edge feats}\big).

Used by DimeNet/SphereNet (angles), triangle-biased Graph Transformers, motif convs. Complexity is \sum_i \deg(i)^2 when restricted to local neighborhoods.

**b) Triangle updates on pair fields (AlphaFold-style)**

Keep pair reps p_{ij}. Update via “triangle” ops that sum over intermediates:

p’{ij} \leftarrow \sum_k A{ik}\,p_{kj}\quad\text{and}\quad
p’{ij} \leftarrow \sum_k p{ik}\,B_{kj},

plus multiplicative variants. Captures path/angle constraints. Vanilla is O(N^3); made tractable by cropping, masks, and chunking.

**c) 3-body equivariant interactions (molecules/3D)**

Messages depend on distances and angles:

m_{i\leftarrow j}=\!\!\sum_{k\in \mathcal{N}(i)\setminus\{j\}}\!\!
\psi\!\big(r_{ij},r_{ik},\angle jik\big)\,W(h_j),

often expanded in spherical harmonics/Bessel bases (TFN/e3nn, NequIP, MACE). Body-order controls expressivity: 2-body for distances, 3-body for angles, 4-body for dihedrals.

**d) Simplicial/Cell complex convolutions**

Operate on 2-simplices (triangles) with Hodge Laplacians L_2. Messages flow among triangles sharing edges or vertices, capturing circulation/flux patterns graphs can’t express.

**e) k-tuple GNNs / k-WL**

Maintain features for all k-node tuples; k=3 matches triangles exactly. Extremely expressive, brutally expensive O(N^k). Practically sampled on small subgraphs.

## 3) How models “choose who to connect”

**Scoring functions** decide attention/aggregation structure:

- **Content-only:** s_{ij}=q_i^\top k_j. Generic, learns routing but ignores geometry unless you add…
- **Geometry/structure bias:** b_{ij}=g(\text{pos}\_i-\text{pos}j,\ \text{edge type},\ d{ij},\ \text{angle bins},\ \text{SP distance}). Enforces convolutional priors.
- **Gated neighborhoods:** hard masks from k-NN/radius graphs, grids/windows, or top-k by learned scores to prune to O(Nk).
- **Higher-order gates:** triplet score s_{ijk}=u^\top \phi(h_i,h_j,h_k,\text{angles}); aggregate over k in a local set.
- **Motif libraries:** precompute motifs (triangles, wedges, squares), then learn motif-specific weights.

## 4) Complexity control in practice

Because you like your GPUs alive:

- **Locality:** k-NN or radius graphs make triangles cost \sum_i \deg(i)^2 instead of N^3. In 2D/3D with bounded density, that’s near-linear.
- **Block sparsity:** windows, stripes, pyramids; mix local conv with occasional global tokens.
- **Low-rank factorization:** kernelized attention, Nyström, landmark nodes.
- **Basis decompositions:** spherical harmonics and Clebsch–Gordan reduce explicit triplets to structured tensor products.
- **Hypergraph factorization:** node–hyperedge bipartite messages scale with total incidence.
- **Caching geometry:** reuse distances/angles across layers; prebin angle features.

## 5) Minimal recipes

**Pairwise graph attention with geometric bias (sane** O(Nk)**)**

```
# neighbors[i] is k-NN list; pos[i] optional
for i in nodes:
  for j in neighbors[i]:
    s_ij = q[i] @ k[j] + g(pos[i]-pos[j], edge_feat[i,j])
  α = softmax_over_neighbors(s_ij for j in neighbors[i])
  y[i] = ∑_{j in neighbors[i]} α_ij * V[j]
```

**Triangle message on edges (DimeNet-ish)**

```
for i in nodes:
  for j in neighbors[i]:
    m_ij = 0
    for k in neighbors[i]:
      if k == j: continue
      ang = angle(pos[j]-pos[i], pos[k]-pos[i])
      m_ij += φ(h[i], h[j], h[k], r_ij, r_ik, ang)
    h_edge[i,j] = ψ(h_edge[i,j], m_ij)
```

**AlphaFold-style triangle update on pair reps**

```
# p[i,j] is pair embedding
for i in nodes:
  for j in nodes:
    tmp = 0
    for k in nodes:
      tmp += A[i,k] * p[k,j]   # “triangle outgoing”
    p[i,j] = combine(p[i,j], tmp)
```

## 6) When to use which

- **Images/text with long dependencies:** attention with local windows + periodic global tokens.
- **Relational/graph data:** message passing with pairwise attention plus distance/edge biases; add triangle terms if motifs or angles matter.
- **3D physics/chemistry:** SE(3)-equivariant with explicit 3-body terms.
- **Higher-order combinatorics (motifs, coauthorship cliques):** hypergraph/simplicial or k-tuple GNNs on sampled subgraphs.

If you want, I can sketch a tiny benchmark plan that toggles: pairwise only → +triangle motifs → +global attention, and shows exactly where accuracy jumps versus how fast your VRAM cries.

===

Short version: SE(3)-equivariant nets are models whose outputs transform exactly like the inputs under any 3D rigid motion (rotation + translation). If you rotate/translate your molecule or protein, the model’s prediction rotates/translates with it rather than relearning the same physics eight million times. Formally, for a transformation g=(R,t)\in \mathrm{SE}(3),

\Phi(\rho_X(g)\,x)=\rho_Y(g)\,\Phi(x)

where \rho are the group representations. Scalars stay invariant, vectors/tensors rotate, everyone behaves. This is baked in using spherical harmonics + tensor products (Clebsch–Gordan) or simplified E(3)/EGNN-style updates that operate on distances and relative directions. Why you care: better data efficiency, correct tensor predictions (forces, dipoles), and saner generalization.

How it’s built in practice, minus the graduate-level suffering:

- Messages depend on relative geometry: m_{i\leftarrow j}=\sum_{\ell m} \underbrace{R_\ell(\|r_{ij}\|)}{\text{radial}}\ Y{\ell m}\!\Big(\frac{r_{ij}}{\|r_{ij}\|}\Big)\ \otimes\ h_j. Stack irreps (types 0,1,2,…) so outputs rotate correctly. EGNN-style variants avoid explicit harmonics but keep equivariance.

What Hannes Stärk does with it (applied, fast, and annoyingly effective):

- **EquiBind**: an SE(3)-equivariant GNN that predicts the binding site and the bound pose in one shot. No exhaustive search, big speedups over classical docking. The paper spells out “SE(3)-equivariant” in the abstract, so there’s no guessing.
- **DiffDock**: reframes docking as diffusion over pose DOFs (translate, rotate, torsions). It operates on the rigid-motion manifold; not every layer is a textbook spherical-harmonic block, but the geometry is front and center and it crushed prior SOTA on PDBBind. There’s a readable project page and press write-up if you like victory laps.
- **ET-Flow (2024)**: equivariant flow-matching for conformer generation. Again, puts SE(3)-consistency into the generative backbone to get simple, scalable all-atom modeling. Stärk is on the author list.

What Alán Aspuru-Guzik’s camp does with it:

- **SE3-Transformer policy for conformer search** (NeurIPS AI4Mat ’22): train an SE(3)-equivariant network via imitation learning to produce 3D conformers from 2D formulas (QM9). It’s literally titled “Conformer Search Using SE3-Transformers,” so yes, this is on-label equivariance.

Where these shine (so you don’t overkill your GPU for sport):

- **Docking/pose prediction**: EquiBind/DiffDock, sometimes combined with a physics refinement step.
- **Conformer generation & molecular dynamics surrogates**: ET-Flow, SE3-Transformer conformer policies; also broader equivariant GNN literature in chem/materials.

If you want internals, the design knobs are:

- Choice of irreps (how many tensor orders you keep), radial basis, and whether you update coordinates (EGNN-style) or just features.
- Whether you enforce SE(3) strictly or allow E(3) (add reflections). The former is rotation+translation; the latter also accounts for mirror symmetry.

Bottom line: SE(3)-equivariant models are “don’t fight physics” networks. Stärk used them to jump docking from “guess and check” to “direct shot” and to make generative pose models behave; Aspuru-Guzik’s crew used them to spit out chemically plausible conformers with a policy that respects 3D symmetry from the start. Less data, fewer hacks, more science.

===

Jacob Steinhardt, an assistant professor at Stanford focusing on reliable and trustworthy machine learning, integrates Chernoff-style bounds (a class of concentration inequalities) into his work on robustness and verification to provide rigorous, probabilistic guarantees against uncertainties like outliers, adversarial perturbations, or noisy data. These bounds are particularly valuable because they offer exponentially decaying tail probabilities, making them sharper for high-probability error control compared to looser alternatives like Chebyshev's inequality. Below, I'll break down the "why" behind his usage in the contexts of robustness, verification, outlier detection, and point-wise error bounds, drawing from his key contributions like his PhD thesis on robust learning and related papers.

#### Role in Robustness to Adversarial or Corrupted Data

Robustness in ML often means ensuring models perform well even when inputs are corrupted (e.g., by a fraction ε of outliers or adversarial examples). Steinhardt's algorithms, such as those for robust mean estimation, rely on Chernoff-style bounds to quantify how much the empirical statistics (e.g., sample mean or covariance) deviate from the true population parameters. For instance:

- In high-dimensional settings, where traditional estimators break down due to the curse of dimensionality, he uses these bounds to show that a "resilient core" of the data (a large subset unaffected by outliers) can be isolated with high probability.
- Consider his FilterL2 algorithm: It iteratively detects outliers by projecting data onto the direction of maximum variance (e.g., the top eigenvector of the empirical covariance matrix). Chernoff-style inequalities (often via variants like Bernstein's or Hoeffding's) bound the deviation between the true mean μ and the empirical mean of the clean subset, yielding error rates like O(σ √ε), where σ is the standard deviation of the good data. This ensures the algorithm converges to a robust estimate efficiently, even when up to a constant fraction of points are arbitrarily corrupted.
- Why important? Without such tight concentration, robustness guarantees would be probabilistic but weak (e.g., only holding with polynomial probability), making them impractical for safety-critical ML applications like autonomous driving or medical diagnostics.

This extends to broader robust optimization, where he applies similar bounds to gradient estimates in stochastic gradient descent, ensuring minimizers are close to the true optimum despite noisy or adversarial gradients.

#### Application to Outlier Detection

Outliers—data points that deviate significantly from the underlying distribution—can skew ML models. Steinhardt employs Chernoff-style bounds to formalize outlier detection as a statistical filtering process:

- In resilient estimation frameworks, he defines "resilience" as a property where removing a small fraction of points doesn't drastically shift the mean or variance. Concentration inequalities prove that, with high probability (e.g., 1 - δ where δ decays exponentially), a large subset of samples satisfies this property, allowing algorithms to prune outliers iteratively.
- For example, in graph-based models like the stochastic block model (used for community detection), he uses Bernstein's inequality (a Chernoff variant) to bound edge probabilities and recover "good" vertices amid adversarial noise. This detects outliers by identifying vertices with anomalous connections, achieving near-optimal recovery thresholds.
- In Gaussian mixture models (GMMs), work building on his contributions (e.g., robust GMM learning) applies Chernoff bounds directly to show that the mean of a (1 - ε)-fraction of samples is within O(ε log(1/ε)) of the true mean, enabling outlier-robust clustering.
- Why this tool? Chernoff bounds handle the stochastic nature of data sampling, providing the exponential confidence needed to distinguish true outliers from natural variance without over-pruning clean data.

#### Point-Wise Error Bounds and Verification

Verification in ML involves proving properties about a model's behavior, often probabilistically (e.g., "with 99% probability, the model is correct on this input"). Steinhardt uses Chernoff-style bounds for point-wise (per-instance) guarantees, which are finer-grained than global averages:

- In certified robustness, these bounds help verify that for a specific input point, the model's output remains stable under bounded perturbations. For instance, by analyzing projections onto unit vectors, he derives bounds like ‖μ - ˆμ‖ ≤ O(σ √ε) for each estimated parameter, ensuring low error per data point.
- This is crucial in adversarial settings: Concentration inequalities bound the probability that an adversary can flip a prediction, often via randomized smoothing techniques (which he has surveyed and built upon). Here, Chernoff helps in tail bounds for smoothed classifiers, verifying robustness radii point-wise.
- In higher-moment estimation (e.g., using sum-of-squares relaxations), he leverages these bounds to control deviations in moments beyond mean/variance, yielding tighter point-wise errors like O(σ (log(1/α)/α)^{1/(2t)}) for t-th moments.
- Why Chernoff specifically? It excels at bounding sums of independent (or weakly dependent) variables, common in ML data, enabling high-probability, instance-level verification that's computationally tractable—key for scaling to deep nets.

Overall, Steinhardt's reliance on these bounds stems from their ability to bridge theory and practice: They turn information-theoretic limits into efficient algorithms with provable guarantees, advancing reliable ML in noisy, real-world scenarios. If you're interested in a specific paper or application (e.g., in diffusion RL), I can dive deeper!

===

Short answer: yes, but he’s not collecting exotic divergences like rare trading cards. Steinhardt mostly leans on distances that buy clean guarantees and scalable algorithms, plus assumptions that tolerate heavy tails.

- **Beyond Chernoff: distances/divergences he actually uses.**

  In work on *generalized resilience*, Steinhardt (with Zhu & Jiao) analyzes robustness under **total variation** corruption and under **Wasserstein** W_1 corruption, and even introduces weakened TV-style projections (e.g., **TV_f, TV_{fH}**) to get finite-sample bounds and efficient procedures. That’s divergence-ish enough to count, without getting gimmicky.

- **Heavy tails: explicitly accommodated.**

  That same line of work proves guarantees when the true distribution only satisfies **moment or hypercontractive conditions** (read: heavy-tail friendly). His lecture notes also cover techniques when MGFs don’t exist and point out cases where estimators like the Tukey median remain robust even for heavy-tailed data. In other words, the theory is built to not panic when the tails refuse to be sub-Gaussian.

- **What his thesis/teaching emphasize.**

  The thesis and notes hammer on **resilience** and **minimum-distance style projections**, with guarantees derived under bounded moments (not thin tails), and derive concentration via tools as basic as Chebyshev when needed. It’s a robustness framework that naturally tolerates fat tails rather than a special-purpose “Pareto-only” gadget.

- **What you won’t see much of from him.**

  You’ll find others using **f-divergences** directly for things like randomized smoothing certificates; that’s a neighboring thread, not his signature move.

If you want the quick label set: **TV, weakened-TV projections, Wasserstein** W_1**, moment/hypercontractivity assumptions, resilience/list-decoding**. That cocktail covers outliers and fat tails without getting lost in esoterica.
