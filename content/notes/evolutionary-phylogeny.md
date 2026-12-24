# evolutionary phylogeny

**Short answer:** Yes—this kind of interpretability result is exactly what we’d want if we’re trying to get *mechanistic* intuition about reptile phylogeny (why crocs are closer to birds than to lizards) without relying on naive “percent identity” diffs. A long‑context DNA model like Evo 2 appears to learn a *geometry* of life in its activations; distances along that manifold can reflect evolutionary relatedness even when morphology misleads. That geometry is plausibly driven by higher‑order signals—codon usage, regulatory grammar, repeat landscapes, synteny, and co‑evolving motifs—rather than only raw sequence similarity. Interpreting those signals lets you talk about “complexity multipliers”: small regulatory changes that propagate through gene‑regulatory networks and yield outsized morphological effects (think limb enhancers in snakes or modular enhancers in fish). ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold))

---

### Why birds + crocs, despite the look‑alike lizards?

- **Phylogeny:** Crocodilians and birds are the two surviving archosaur lineages; genomics strongly nests crocs with birds rather than with squamates (lizards/snakes). ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386873/))
- **Rates and modes:** Crocodilian genomes have evolved **exceptionally slowly** (low substitution, TE turnover, synteny breakage), a pattern consistent with their morphological “stasis”; birds show lineage‑specific acceleration—an *autapomorphy*—relative to that slow archosaur background. This rate asymmetry helps explain why birds look so different while crocs still *look* “reptilian.” ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386873/))
- **Regulatory drivers:** Many avian innovations are tied to regulatory DNA rather than coding changes. For example, thousands of **avian‑specific highly conserved elements** are almost entirely non‑coding and enriched for regulatory roles near developmental genes. That’s exactly the substrate where small edits can have large, system‑level consequences. ([Nature](https://www.nature.com/articles/ncomms14229?utm_source=chatgpt.com))

This is the setting where a model’s internal geometry can outperform naive “diffs”: the model can pick up *which* bits of the genome carry phylogenetically informative, function‑shaping signals.

---

### What Evo 2 is learning that helps (beyond raw similarity)

- **A phylogeny‑shaped manifold:** When you average activations over many random windows per species and measure *geodesic* distances along the induced manifold, those distances track branch length on ground‑truth trees—even after controlling for direct sequence similarity. (Goodfire’s case study demonstrates this clearly for bacteria; the same recipe should transfer to eukaryotes.) ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold))
- **Long‑range dependency modeling:** Evo 2 ingests up to ~1 M nucleotides, so it can integrate motifs that are far apart—promoters, enhancers, architectural elements—picking up the *grammar* of regulation and genome organization, not just local k‑mer counts. ([arcinstitute.org](https://arcinstitute.org/news/evo2))
- **Phylogenetic signals that aren’t simple diffs:** Codon‑usage “signatures,” dinucleotide/codon‑pairing, and other compositional features carry deep phylogenetic signal across life and are detectable without alignments; LMs reliably pick these up. ([PubMed](https://pubmed.ncbi.nlm.nih.gov/31805345/?utm_source=chatgpt.com), [Oxford Academic](https://academic.oup.com/mbe/article/36/10/2328/5492082?utm_source=chatgpt.com), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7219770/?utm_source=chatgpt.com))

**Takeaway:** The model’s notion of “closeness” can align crocs with birds because it aggregates many weak but *functionally relevant* cues (regulatory grammar, compositional signatures, synteny patterns), rather than just counting mismatches.

---

### “Complexity multipliers” in biology (and what a model could see)

Your intuition maps well to **regulatory hubs, modular enhancers, pleiotropy, and epistasis** in gene‑regulatory networks (GRNs):

- **Small changes, big effects:** Deleting or altering a single enhancer can rewire a developmental program—e.g., repeated loss of pelvic spines in sticklebacks via deletion of a *Pitx1* pelvic enhancer; identical proteins, different expression programs. ([PubMed](https://pubmed.ncbi.nlm.nih.gov/20007865/?utm_source=chatgpt.com))
- **Reptile‑specific example:** Limb loss in snakes is associated with accumulated changes in the **ZRS** long‑range enhancer of *Shh*; swapping snake ZRS into mice truncates limbs—classic “multiplier” behavior via a regulatory switch. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5484524/?utm_source=chatgpt.com))
- **Network architecture matters:** Heritability and selection concentrate in tissue‑specific regulatory **hubs** and modules—exactly the places where small sequence changes can have amplified, coordinated phenotypic effects. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12362071/))
- **Regulatory conservation despite sequence drift:** Even when enhancer *sequence* diverges across vertebrates, positional/syntenic conservation can preserve function—explaining why “raw diffs” miss what models (and assays) can infer from broader context. ([Nature](https://www.nature.com/articles/s41588-025-02202-5?utm_source=chatgpt.com))

So, **yes**—if Evo 2’s latent space is capturing GRN grammar (motif co‑occurrence, spacing, 3D‑architecture cues, codon/isochore context), it can surface *why* birds underwent larger morphological shifts (many regulatory innovations) while crocs retained ancestral programs, *even though* crocs remain closer to birds than to lizards in the true tree.

---

### A concrete way to use this on “reptilian phylogeny” now

If you wanted to *demonstrate* this with extant genomes:

1. **Species set:** Chicken, zebra finch, emu (birds); alligator, crocodile, gharial (crocodilians); anole (*Anolis*), python/boa (squamates); a turtle (for context).
2. **Windows & layers:** Sample independent 4–10 kb windows genome‑wide (stratify into coding vs non‑coding; include micro/macrochromosomes in birds). Extract per‑species averaged activations from mid‑to‑late Evo 2 layers (where taxon probes peak in Goodfire’s study). ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold))
3. **Geometry:** Build a kNN graph in activation space; compare **geodesic** distances to branch lengths from accepted amniote trees; test whether crocs cluster with birds (Archosauria) rather than with squamates. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386873/))
4. **What** ***drives*** **the geometry?**
  - Recompute using **only non‑coding** windows to weight regulatory sequence; then only **coding** windows to weight codon/modeled protein constraints.
  - Run linear probes for motif families (e.g., ETS, HOX, CTCF) and for **avian‑specific conserved non‑coding elements**; see which directions in latent space correspond to these features. ([Nature](https://www.nature.com/articles/ncomms14229?utm_source=chatgpt.com))
5. **Counterfactuals:** Activation‑patch or sequence edits at known “multipliers” (e.g., swap ZRS variants; edit *Pitx1* enhancer) and quantify shifts in the manifold position. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5484524/?utm_source=chatgpt.com), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20007865/?utm_source=chatgpt.com))
6. **Controls:** GC/isochore‑matched shuffles; repeat‑masked vs unmasked; stratify by microchromosomes (birds) vs macrochromosomes. (To ensure we’re seeing regulatory grammar, not confounds.)

If these analyses behave like the bacterial case, you should recover an **archosaur manifold** that better explains croc–bird relatedness than morphology does, and you’d be able to attribute parts of that geometry to specific regulatory and compositional axes. ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold))

---

### Important caveats

- The published manifold demo is (so far) on **bacteria**; doing this for vertebrates is feasible but still needs to be shown. Evo 2 *was* trained across the three domains of life with million‑nt context, so the capacity is there. ([arcinstitute.org](https://arcinstitute.org/news/evo2), [Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold))
- Results will be sensitive to window sampling, assembly quality, and phylogeny used as “ground truth.”
- Some avian genomes are compact and repeat‑poor; crocs are large and TE‑rich but slow‑evolving—so you’ll want repeat‑aware controls. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4390078/?utm_source=chatgpt.com))

---

#### Bottom line

Models like Evo 2 don’t just “count mismatches.” Their internal geometry can encode *who’s related to whom* and *why*—because they capture the **regulatory and organizational code** that actually drives morphological change. That makes them promising tools for giving intuitive, mechanistic explanations of reptilian phylogeny—like why crocs sit with birds in Archosauria while looking more like other reptiles—*and* for pinpointing the regulatory “complexity multipliers” that made birds so different. ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386873/), [Nature](https://www.nature.com/articles/ncomms14229?utm_source=chatgpt.com))

**Sources:** Goodfire’s Evo 2 interpretability (phylogeny manifold), Arc Institute Evo 2 overview (training/data/long context), crocodilian genome evolution and archosaur context (PNAS/PMC), avian regulatory element evidence (Nat Commun), conservation of regulatory function with diverged sequence (Nat Genet), and classic enhancer “multiplier” examples (stickleback *Pitx1*; snake ZRS). ([Goodfire AI](https://www.goodfire.ai/papers/phylogeny-manifold), [arcinstitute.org](https://arcinstitute.org/news/evo2), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386873/), [Nature](https://www.nature.com/articles/ncomms14229?utm_source=chatgpt.com), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20007865/?utm_source=chatgpt.com))
