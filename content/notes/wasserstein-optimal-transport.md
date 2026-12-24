# Wasserstein distances and optimal transport

> 🤖 **Raw model output** — unedited transcript.

> **What's in here:** the applied side of optimal transport, for single-cell data. Core practical rule: never compute Wasserstein distances in UMAP/t-SNE space — use PCA or k-NN graph geodesics, which are consistent across visualizations. Then a velocity-aware cost function that folds RNA velocity into the transport metric, so you measure "how far apart *and* moving the right way." Theory twin: [optimal transport](https://www.alexkchen.com/2ae63368162580f190f3ea88728b82e1).

YES! This is actually a **perfect** use case for Wasserstein, and it solves a major problem in single-cell analysis!

**The problem you're highlighting:**

UMAP and t-SNE are **non-linear** projections that distort distances:

- t-SNE preserves local structure but destroys global distances
- UMAP is better but still compresses/expands regions non-uniformly
- Same cells can look very different in different embeddings!
- Comparing cell types directly in these spaces is unreliable

**The Wasserstein solution:**

**Don't compute Wasserstein in the visualization space!** Instead:

### Option 1: Compute in the original high-dimensional space

```
# Cell type A and B as distributions in gene expression space
# Each cell is a point in ~20,000 dimensional gene space

cell_type_A = adata[adata.obs['cell_type'] == 'A'].X  # n_cells × n_genes
cell_type_B = adata[adata.obs['cell_type'] == 'B'].X

# Wasserstein distance in original space
W_dist = ot.wasserstein_distance(cell_type_A, cell_type_B)
```

**Pros:** True biological distance, invariant to visualization
**Cons:** Curse of dimensionality, noisy genes matter

### Option 2: Use PCA space (better!)

```
# PCA preserves global structure linearly
pca_embeddings = adata.obsm['X_pca']  # e.g., 50 dimensions

A_pca = pca_embeddings[adata.obs['cell_type'] == 'A']
B_pca = pca_embeddings[adata.obs['cell_type'] == 'B']

W_dist = ot.wasserstein_distance(A_pca, B_pca)
```

**Pros:** Denoised, consistent across visualizations, computationally tractable
**Cons:** Linear assumption

### Option 3: Graph-based geodesic distances (most robust!)

This is really clever:

```
# Build a k-NN graph in gene expression space
# Compute geodesic (shortest path) distances on the graph
# Use these as the ground metric for Wasserstein

import scanpy as sc

# Build neighbor graph
sc.pp.neighbors(adata, use_rep='X_pca')

# For Wasserstein, use graph distances as the metric
# This respects the manifold structure!
```

**Why this is brilliant:**

- Graph distances approximate geodesics on the cell state manifold
- Invariant to how you visualize it
- Respects biological transitions (connected cells are "close")

---

### Adding RNA velocity: Directional Wasserstein!

Now here's where it gets REALLY cool with RNA velocity:

**Standard Wasserstein:** Just measures "How far apart are these distributions?"

**Velocity-aware Wasserstein:** Measures "How far apart, AND are they moving in the right direction?"

```
# Modify the transport cost based on velocity alignment

def velocity_aware_cost(x_i, x_j, v_i, v_j):
    """
    x_i, x_j: positions of cells in PCA/embedding space
    v_i, v_j: velocity vectors for those cells
    """
    spatial_cost = ||x_i - x_j||^2  # Euclidean distance

    # Velocity alignment: are they moving in same direction?
    velocity_alignment = 1 - cosine_similarity(v_i, v_j)

    # Combined cost
    return spatial_cost + λ * velocity_alignment

# Now compute Wasserstein with this custom cost
```

**What this captures:**

- Cell type A → Cell type B transition
- Not just "how different" but "are they on the right trajectory?"
- Penalizes mismatched velocity directions

---

### Making it robust across ALL embeddings:

Here's the key insight: **Compute Wasserstein once in a consistent space, then visualize however you want**

```
# 1. Compute distances in PCA or graph space (invariant)
distances_dict = {}

for typeA, typeB in cell_type_pairs:
    # Always use PCA space for distance
    W_dist = compute_wasserstein(
        adata[adata.obs['type'] == typeA].obsm['X_pca'],
        adata[adata.obs['type'] == typeB].obsm['X_pca']
    )
    distances_dict[(typeA, typeB)] = W_dist

# 2. Now visualize in UMAP, t-SNE, whatever
#    The distances remain consistent!

sc.pl.umap(adata, color='cell_type')  # Visual only
sc.pl.tsne(adata, color='cell_type')  # Visual only

# Your Wasserstein distances don't change!
```

---

### Practical implementation for single-cell:

```
import ot
import scanpy as sc
import numpy as np

def robust_cell_type_distance(adata, typeA, typeB, use_velocity=False):
    """
    Compute Wasserstein distance between cell types
    Robust across different visualizations
    """

    # Get cells of each type
    maskA = adata.obs['cell_type'] == typeA
    maskB = adata.obs['cell_type'] == typeB

    # Use PCA space (or diffusion map, or harmony, etc.)
    # Key: use a consistent, biologically meaningful space
    embA = adata[maskA].obsm['X_pca'][:, :30]  # First 30 PCs
    embB = adata[maskB].obsm['X_pca'][:, :30]

    if not use_velocity:
        # Standard Wasserstein
        M = ot.dist(embA, embB)  # Cost matrix
        a = np.ones(len(embA)) / len(embA)  # Uniform weights
        b = np.ones(len(embB)) / len(embB)

        W_dist = ot.emd2(a, b, M)  # Exact Wasserstein
        # or ot.sinkhorn2(a, b, M, reg=0.1)  # Sinkhorn approximation

    else:
        # Velocity-aware version
        velA = adata[maskA].layers['velocity']
        velB = adata[maskB].layers['velocity']

        # Project velocities to PCA space
        velA_pca = velA @ adata.varm['PCs'][:, :30]
        velB_pca = velB @ adata.varm['PCs'][:, :30]

        # Custom cost matrix incorporating velocity
        M = compute_velocity_aware_cost(embA, embB, velA_pca, velB_pca)

        W_dist = ot.emd2(a, b, M)

    return W_dist
```

---

### Why this is superior to alternatives:

**vs. Average distance between centroids:**

- Wasserstein captures full distribution shape
- Robust to outliers
- Handles multimodal distributions

**vs. Overlap metrics:**

- Wasserstein gives you a meaningful distance scale
- Can compare across different pairs
- Respects geometry of the space

**vs. KL divergence:**

- Wasserstein respects the metric structure (close cells matter)
- KL doesn't know that nearby cells are similar
- Wasserstein is symmetric

**vs. Computing in UMAP/t-SNE directly:**

- Those spaces have arbitrary, distorted metrics
- PCA/graph distances are biologically interpretable
- Results are reproducible

---

### Advanced: Optimal transport maps for differentiation

You can even use the transport plan itself:

```
# Compute optimal transport plan
transport_plan = ot.emd(a, b, M)

# This tells you which cells in type A
# correspond to which cells in type B
# -> Infer differentiation trajectories!
```

This is being used in tools like **Waddington-OT** for trajectory inference!

---

**TL;DR:** Yes! Compute Wasserstein in a consistent biological space (PCA, graph, harmony), not in visualization space. Add RNA velocity to the cost function for directional awareness. This gives you a single, robust metric that doesn't change when you switch between UMAP/t-SNE/whatever for visualization!
