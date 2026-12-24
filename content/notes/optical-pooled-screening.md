# optical pooled screening

CUZ DAVID FELDMAN REALLY IS A BIG DEAL

It’s a big deal because Feldman basically removed a really stupid trade-off biologists were stuck with:

> Before:

> • You could screen

> *tons*

> • Or you could get gorgeous, information-dense images… but only for a tiny panel of perturbations because arrayed imaging is slow, expensive, and batch-gross.

**Optical pooled screening** is “have your cake and eat the 10⁶-perturbation library too.”

---

### 1. What optical pooled screening actually is

Very roughly:

1. You do a **pooled CRISPR / perturbation screen**:

  A big lentiviral library of perturbations (sgRNAs, barcodes, etc.) gets delivered into a large population of cells.

2. You perform **high-content imaging** first:

  You live-image or fix & stain the cells and grab rich phenotypes:

  - cell morphology
  - organelle localization
  - dynamic behaviors (mitosis timing, migration, trafficking, whatever)
3. Only *after* imaging, you do **in situ genotyping**:

  Feldman et al. use targeted **in situ sequencing / FISH-like readout** inside the same cells to read the barcode / sgRNA identity directly in the imaged cells.

So for each *single* cell, you get:

> image features + perturbation ID

at **pooled scale** (millions of cells, up to >10⁶ distinct perturbations per experiment).

That’s the core trick: *image now, sequence later, link per cell*.

---

### 2. Why this was such a big conceptual / practical jump

#### a) It closes the gap between “bulk pooled” and “arrayed imaging”

**Old world:**

- **Pooled CRISPR screens:**

  Super scalable, but readout is “how abundant is this sgRNA in bin A vs bin B.” Bins are defined by selection or FACS gate. You’re blind to subtle, complex phenotypes.

- **Arrayed imaging screens:**

  You seed each guide/gene in separate wells, then image each well. You get beautiful phenotypes, but: cost, time, robot hell, batch effects, and a tiny perturbation space.

**Feldman’s optical pooled screens:**

- Pooled like classic CRISPR (cheap, scalable).
- But with **image-based, high-content phenotypes at single-cell resolution** like arrayed imaging.

So you can do things like:

> “Show me all perturbations that produce this weird Golgi fractal phenotype across 10⁶ perturbations,”

instead of

> “Which genes make cells die a bit more?”

For biology that actually cares about **shape, subcellular localization, dynamics, cell–cell interactions**, this is game-changing.

---

#### b) It’s ridiculously scalable & cheap per cell

The protocol & follow-ups emphasize:

- **Single-cell resolution** of genotype–phenotype mapping.
- **Scalability to millions of cells** in a single experiment, and barcoding schemes that can distinguish **>10⁶ perturbations**.
- Estimated **cost on the order of ~$5×10⁻⁴ per cell** for human-cell OPS screens.

So instead of baby-sized imaging datasets that AI models laugh at, you can realistically create **massive image + perturbation datasets** suitable for modern ML.

---

#### c) It’s inherently causal and high-content

You’re not just collecting random pretty images:

- Each cell’s phenotype is **linked to an engineered genetic perturbation**, so you get **causal structure**, not just correlation.
- You can:
  - screen for **new phenotypes** via unsupervised clustering in image space,
  - then ask which perturbations enrich those phenotypes.
- Because the assays are imaging, you automatically get:
  - spatial info (subcellular, cell–cell, tissue context),
  - time-resolved dynamics (for live imaging),
  - cell-non-autonomous effects.

In other words, it’s tailor-made for **“what does this gene actually do to cell behavior?”**, not just “does it kill the cell.”

---

#### d) It plays very nicely with AI

This is the bit that connects to the CZI “AI-scale, interoperable biological data” roadmap you linked. That document explicitly calls out **optical pooled screens** as a key resource to model the link between molecular perturbations and cell phenotypes.

Why AI people drool over this:

- **Huge, structured datasets:** millions of cells × thousands of perturbations × rich imaging features.
- **Multimodal:** image data + genotype + sometimes transcriptomic / proteomic context.
- **Causal labels:** each perturbation acts like a mini randomized experiment.
- Fits nicely into “Virtual Cell Models” / VCMs where you want to predict:

  state + perturbation → new state / phenotype.

Compared to standard scRNA-seq perturbation data (Perturb-seq etc.), OPS gives:

- direct visual phenotypes,
- subcellular localization,
- and dynamic processes (vesicle trafficking, cell division, migration) that RNA alone doesn’t capture.

So if you want AI models that **actually understand cell morphology, dynamics, and spatial organization**, you need something like Feldman’s toolbox.

---

### 3. Why

### Feldman’s

### version in particular is so central

Plenty of people played with optical pooled concepts, but Feldman et al.:

- Delivered a **clean, reproducible system**:
  - CRISPR pooled library
  - barcoded constructs
  - targeted in situ sequencing to read the guides in fixed cells
- Showed **proof of principle in human cells** with real biological questions, not just toy reporters.
- Released code + analysis tooling that others could actually use.
- Inspired **scaled-up versions**, including genome-wide OPS screens that go far beyond the initial 2019 work.

This is why that 2019 *Cell* paper is now heavily cited and why the Wikipedia and later protocol papers treat “optical pooled screening” almost as **a named class of methods** rather than a one-off trick.

---

### 4. Concrete “this changes what’s possible” bullets

Stuff you can realistically do now that was either impossible or miserable before:

- **Screen for subtle morphological phenotypes** (organelle size/position, nuclear texture, cytoskeleton patterns) at genome scale.
- **Map genetic regulators of dynamic processes** like:
  - endocytosis & trafficking
  - cell cycle progression timing
  - migration paths
- **Study cell–cell and cell–environment interactions** in more native contexts, because imaging preserves spatial relationships.
- Create training sets for models that predict:
  - phenotype from perturbation,
  - perturbation from phenotype,
  - and even hypothetical phenotypes under counterfactual perturbations (the VCM fantasy).

In AI terms: Feldman gave the field a way to generate **large, causal, multimodal, high-entropy datasets of cell behavior**, not just yet another giant matrix of “gene × count.”

---

So yes, optical pooled screening is a big deal. It’s the moment biology stopped choosing between “huge N, dumb readout” and “tiny N, rich readout,” which is exactly what you need if you want serious AI-scale models instead of vibes and cell cartoons.
